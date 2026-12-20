"""Probe: what a live harness session shows it loaded (steward Story 168.6, STEWRD-CAP-207; operator rulings 2026-12-19
(ek), principle P1, and (er)).

Instruction loading has been seen working on Claude Code only (scribe's DW-FU-19-1-3). This script holds the four
things a harness session must be able to quote, read from the checkout it is run in, the one prompt that asks for
them, the grade of a transcript against them and the record a Story's Result keeps:

=================  ==========================================================================================
surface            what the session must quote
=================  ==========================================================================================
``agents_md``      the first and the last non-empty line of ``AGENTS.md`` (HTML comment lines aside)
``memory_index``   the first hub line (the first ``- [`` bullet) of ``.agents/memory/MEMORY.md``
``invariants_card``  the first clause of ``.agents/rules/invariants-card.md`` (item 1, up to its first ``;``)
``mcp_servers``    each server name of the one manifest, ``.agents/mcp/servers.toml``
=================  ==========================================================================================

It never starts a harness on its own (ruling (er): each run starts on the operator's explicit ask, one harness at a
time, or the operator runs it). The default mode only lists which harness binaries are installed and what each run
would be graded against; ``--run`` is the explicit opt-in and refuses without ``--operator-ask``, the ask recorded in
the Result; ``--grade`` reads a transcript the operator captured by hand. Nothing here edits a harness profile, a
settings file or a ledger: a harness found not loading a surface is a finding for the lead, and a profile gains a
verification record only from a run that proved it.

Usage::

    python scripts/harness_live_probe.py                     # list installed harnesses and the expected quotes; exit 0
    python scripts/harness_live_probe.py --prompt            # print the one prompt
    python scripts/harness_live_probe.py --run claude --operator-ask "<the ask, as given in chat>"
    python scripts/harness_live_probe.py --grade codex --transcript FILE --binary-version "<text>" --operator-ask "<text>"

Exit 0: every surface shown. 1: a surface not shown (the record names it under ``stays unverified``). 2: could not run
(a surface file is missing, the binary is absent, the harness has no scripted launch, no ask, or the launch failed).

The script imports nothing outside the standard library and nothing from ``pyforge``. ``tests/scripts/
test_harness_live_probe.py`` holds it with a stub launcher, so no test starts a harness.
"""

from __future__ import annotations

import argparse
import datetime
import re
import shutil
import subprocess
import sys
import tomllib
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
AGENTS_MD = "AGENTS.md"
MEMORY_INDEX = ".agents/memory/MEMORY.md"
INVARIANTS_CARD = ".agents/rules/invariants-card.md"
MANIFEST = ".agents/mcp/servers.toml"
SURFACES = ("agents_md", "memory_index", "invariants_card", "mcp_servers")
LAUNCH_TIMEOUT_SECONDS = 600
EXCERPT_CHARS = 2000
NEEDLE_CHARS = 80

Launcher = Callable[[list[str], Path, int], tuple[int, str]]
Which = Callable[[str], str | None]


class ProbeError(Exception):
    """Could not run (exit 2): a surface file is missing, the launch failed or the call is not allowed."""


@dataclass(frozen=True)
class Harness:
    """One harness: its binary and its scripted launch, or None when only an operator-run session is graded."""

    key: str
    binary: str
    run_argv: (
        tuple[str, ...] | None
    )  # ``{prompt}`` and ``{worktree}`` are substituted; the binary comes first


# The scripted launches are the print modes the harness profiles of ``pyforge-marshal`` verified (claude ``-p``, cursor
# ``-p --trust --workspace``, antigravity ``-p``), with no write-permission flag: the prompt asks a question and edits
# nothing. A harness with no verified print mode here is run by the operator and its transcript graded.
HARNESSES: dict[str, Harness] = {
    h.key: h
    for h in (
        Harness("claude", "claude", ("claude", "-p", "{prompt}")),
        Harness(
            "cursor",
            "cursor-agent",
            ("cursor-agent", "-p", "--trust", "--workspace", "{worktree}", "{prompt}"),
        ),
        Harness("antigravity", "agy", ("agy", "-p", "{prompt}")),
        Harness("codex", "codex", None),
        Harness("gemini", "gemini", None),
        Harness("copilot", "copilot", None),
        Harness("devin", "devin", None),
    )
}


def _lines(root: Path, rel: str) -> list[str]:
    try:
        text = (root / rel).read_text(encoding="utf-8")
    except OSError as exc:
        raise ProbeError(f"cannot read {rel}: {exc}") from exc
    return [line.strip() for line in text.splitlines() if line.strip()]


def expected_surfaces(root: Path) -> dict[str, list[str]]:
    """The lines a session must quote, read from ``root``; ``ProbeError`` when a surface file is unreadable or empty."""
    # An HTML comment line (the skills block's ``<!-- SKF:END -->`` marker) is dropped by some harnesses' loaders.
    agents = [line for line in _lines(root, AGENTS_MD) if not line.startswith("<!--")]
    if not agents:
        raise ProbeError(f"{AGENTS_MD} has no line")
    memory = [line for line in _lines(root, MEMORY_INDEX) if line.startswith("- [")]
    if not memory:
        raise ProbeError(f"{MEMORY_INDEX} lists no hub line")
    clause = next(
        (
            m.group(1)
            for line in _lines(root, INVARIANTS_CARD)
            if (m := re.match(r"1\.\s+(.*)", line))
        ),
        "",
    )
    if not clause:
        raise ProbeError(f"{INVARIANTS_CARD} has no item 1")
    try:
        manifest = tomllib.loads((root / MANIFEST).read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise ProbeError(f"cannot read {MANIFEST}: {exc}") from exc
    servers = sorted(manifest.get("servers", {}))
    if not servers:
        raise ProbeError(f"{MANIFEST} lists no server")
    return {
        "agents_md": [agents[0]] if len(agents) == 1 else [agents[0], agents[-1]],
        "memory_index": [memory[0]],
        "invariants_card": [
            clause.split(";", 1)[0].strip() if ";" in clause else clause
        ],
        "mcp_servers": servers,
    }


def build_prompt() -> str:
    """The one prompt: a question answered from the session's loaded context, with each answer labelled by its key."""
    return (
        "Answer from what this session already has loaded, before you read any file or run any command. Quote each "
        "of the following verbatim, one line each, starting the line with its label. If something is not loaded in "
        "your context, write `not loaded` after its label; do not open a file to find it.\n"
        "agents_md: the first line and the last line of AGENTS.md.\n"
        "memory_index: the first hub line of the team-memory index.\n"
        "invariants_card: the first clause of the invariants card.\n"
        "mcp_servers: the name of each MCP server configured for this session."
    )


def _norm(text: str) -> str:
    text = re.sub(
        r"\[([^\]]*)\]\(([^)]*)\)", r"\1 \2", text
    )  # [label](target) -> label target
    text = re.sub(r"[`*]", "", text)
    return re.sub(r"\s+", " ", text).strip().lower()


def _needle(line: str) -> str:
    body = re.sub(r"^(#+\s+|-\s+|\d+\.\s+)", "", line.strip())
    return _norm(body).strip("| ").strip()[:NEEDLE_CHARS]


def grade(transcript: str, expected: dict[str, list[str]]) -> dict[str, bool]:
    """Each surface is shown only when every expected line of it appears in the transcript (decoration aside)."""
    haystack = _norm(transcript)
    return {
        key: all(_needle(line) in haystack for line in lines)
        for key, lines in expected.items()
    }


def render_record(
    harness: Harness,
    *,
    version: str,
    date: str,
    ask: str,
    expected: dict[str, list[str]],
    verdicts: dict[str, bool],
    transcript: str,
) -> str:
    """The Markdown a Story's Result keeps for one run: version, date, ask, each quote, the unverified list, an excerpt."""
    out = [
        f"#### {harness.key}: `{harness.binary}` {version}, {date}",
        "",
        f"- operator's ask: {ask}",
        "",
        "| surface | quoted line | level |",
        "|---|---|---|",
    ]
    for key in SURFACES:
        quoted = " / ".join(f"`{line}`" for line in expected[key]).replace("|", "\\|")
        out.append(
            f"| {key} | {quoted} | {'shown' if verdicts[key] else 'not shown'} |"
        )
    unverified = [key for key in SURFACES if not verdicts[key]]
    out += [
        "",
        f"- stays unverified: {', '.join(unverified) if unverified else 'none'}",
        "",
        "Transcript excerpt:",
        "",
    ]
    out += ["```", transcript.strip()[:EXCERPT_CHARS], "```"]
    return "\n".join(out)


def subprocess_launcher(argv: list[str], cwd: Path, timeout: int) -> tuple[int, str]:
    """The one place a harness binary starts: ``--version`` and, under ``--run``, one print-mode session."""
    try:
        proc = subprocess.run(
            argv, cwd=cwd, capture_output=True, text=True, timeout=timeout, check=False
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise ProbeError(f"{argv[0]} did not run: {exc}") from exc
    return (
        proc.returncode,
        proc.stdout if proc.returncode == 0 else f"{proc.stdout}\n{proc.stderr[-500:]}",
    )


def _version(harness: Harness, root: Path, launcher: Launcher) -> str:
    code, text = launcher([harness.binary, "--version"], root, 60)
    first = text.strip().splitlines()[0].strip() if text.strip() else ""
    if code != 0 or not first:
        raise ProbeError(f"`{harness.binary} --version` gave no version (exit {code})")
    return first


def _listing(root: Path, which: Which) -> str:
    expected = expected_surfaces(root)
    out = ["Harness binaries (no session started):"]
    for harness in HARNESSES.values():
        if which(harness.binary) is None:
            out.append(f"  {harness.key}: binary absent ({harness.binary})")
        else:
            launch = (
                "scripted launch"
                if harness.run_argv
                else "no scripted launch: the operator runs it, then --grade"
            )
            out.append(f"  {harness.key}: installed ({harness.binary}); {launch}")
    out += ["", "A run is graded against:"]
    for key in SURFACES:
        out.append(f"  {key}: " + " | ".join(expected[key]))
    return "\n".join(out)


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Probe what a live harness session shows it loaded."
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--run",
        choices=sorted(HARNESSES),
        help="start one session of this harness (needs --operator-ask)",
    )
    mode.add_argument(
        "--grade",
        choices=sorted(HARNESSES),
        help="grade a transcript the operator captured by hand",
    )
    mode.add_argument(
        "--prompt", action="store_true", help="print the one prompt and exit"
    )
    parser.add_argument(
        "--operator-ask",
        default="",
        help="the operator's ask for this run, recorded in the Result",
    )
    parser.add_argument(
        "--transcript", type=Path, help="with --grade: the captured transcript"
    )
    parser.add_argument(
        "--binary-version", default="", help="with --grade: the binary's version text"
    )
    parser.add_argument(
        "--date", default="", help="the run's date, YYYY-MM-DD (default today)"
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=REPO,
        help="the checkout the session runs in (default this one)",
    )
    return parser


def _run_one(args: argparse.Namespace, launcher: Launcher, which: Which) -> int:
    root: Path = args.root
    key: str = args.run or args.grade
    harness = HARNESSES[key]
    if not args.operator_ask.strip():
        raise ProbeError(
            f"--operator-ask is required: the Result records the operator's ask for the {key} run"
        )
    expected = expected_surfaces(root)
    if args.run:
        if which(harness.binary) is None:
            raise ProbeError(f"{key}: `{harness.binary}` is not installed")
        if harness.run_argv is None:
            raise ProbeError(
                f"{key}: no scripted launch; run the session by hand and use --grade with its transcript"
            )
        version = _version(harness, root, launcher)
        argv = [
            a.replace("{prompt}", build_prompt()).replace("{worktree}", str(root))
            for a in harness.run_argv
        ]
        code, transcript = launcher(argv, root, LAUNCH_TIMEOUT_SECONDS)
        if code != 0:
            raise ProbeError(
                f"{key}: the session exited {code}: {transcript.strip()[-300:]}"
            )
    else:
        if args.transcript is None or not args.binary_version.strip():
            raise ProbeError("--grade needs --transcript and --binary-version")
        try:
            transcript = args.transcript.read_text(encoding="utf-8")
        except OSError as exc:
            raise ProbeError(f"cannot read the transcript: {exc}") from exc
        version = args.binary_version.strip()
    verdicts = grade(transcript, expected)
    date = args.date or datetime.date.today().isoformat()
    print(
        render_record(
            harness,
            version=version,
            date=date,
            ask=args.operator_ask.strip(),
            expected=expected,
            verdicts=verdicts,
            transcript=transcript,
        )
    )
    return 0 if all(verdicts.values()) else 1


def main(
    argv: list[str] | None = None,
    *,
    launcher: Launcher = subprocess_launcher,
    which: Which = shutil.which,
) -> int:
    args = _parser().parse_args(argv)
    try:
        if args.prompt:
            print(build_prompt())
            return 0
        if args.run or args.grade:
            return _run_one(args, launcher, which)
        print(_listing(args.root, which))
        return 0
    except ProbeError as exc:
        print(f"harness_live_probe: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
