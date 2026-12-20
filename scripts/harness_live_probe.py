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
``mcp_servers``    each server name of the one manifest, ``.agents/mcp/servers.toml``, that lists a target the
                   harness reads
=================  ==========================================================================================

Where a surface reaches a harness. A harness does not load every surface the same way, so each cell of ``APPLICABILITY``
(and of the MCP targets) says how: ``at start`` (a fresh session carries it, so it is graded), ``after compact`` (the
surface is printed only after a compaction, which a fresh print-mode session never reaches, so it is not graded),
``told to read`` (the harness has no surface for it and ``AGENTS.md`` tells it to read the file, so there is nothing to
load) or ``n/a`` (nothing in the repository gives the harness this surface, or the per-clone file that would is absent).
The record lists those apart from ``not shown``, which is a finding; the three are never findings.

Loaded, not just quoted. A print-mode session returns only its final answer, and the harnesses' print modes can read
files, so a session that read ``AGENTS.md`` and then quoted it would grade like one that was handed it. Each scripted
launch therefore asks for the harness's structured stream (``--output-format stream-json``); a quote counts ``shown``
only when no tool call precedes the answer in that stream. Claude Code's launch also disallows its read, search, shell,
edit and web tools; Cursor's and Antigravity's launches have no flag that disables their read tools, so the stream is
the only check. A transcript that is not a stream (a hand-run harness: none of codex, gemini, copilot or devin has a
structured-output reader recorded here) cannot exclude a tool call, so its best level is ``quoted``, and the record says
so. ``quoted`` and ``not shown`` both stay under ``stays unverified``.

It never starts a harness on its own (ruling (er): each run starts on the operator's explicit ask, one harness at a
time, or the operator runs it). The default mode only lists which harness binaries are installed and what each run
would be graded against; ``--run`` is the explicit opt-in and refuses without ``--operator-ask``, the ask recorded in
the Result; ``--grade`` reads a transcript the operator captured by hand. Nothing here edits a harness profile, a
settings file or a ledger: a harness found not loading a surface is a finding for the lead, and a profile gains a
verification record only from a run that proved it.

Usage::

    python scripts/harness_live_probe.py                     # list installed harnesses, how each gets each surface, the expected quotes; exit 0
    python scripts/harness_live_probe.py --prompt            # print the one prompt
    python scripts/harness_live_probe.py --run claude --operator-ask "<the ask, as given in chat>"
    python scripts/harness_live_probe.py --grade codex --transcript FILE --binary-version "<text>" --operator-ask "<text>"

Exit 0: every graded surface ``shown``. 1: a graded surface ``not shown`` or only ``quoted`` (the record names it under
``stays unverified``). 2: could not run (a surface file is missing, the binary is absent, the harness has no scripted
launch, no ask, the launch failed, or the transcript holds no label at all: a trust or sign-in refusal exits 0 with no
answer, and that is not a harness failing to load).

The script imports nothing outside the standard library and nothing from ``pyforge``. ``tests/scripts/
test_harness_live_probe.py`` holds it with a stub launcher and the recorded session streams of
``tests/scripts/fixtures``, so no test starts a harness.
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import tomllib
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parents[1]
AGENTS_MD = "AGENTS.md"
MEMORY_INDEX = ".agents/memory/MEMORY.md"
INVARIANTS_CARD = ".agents/rules/invariants-card.md"
MANIFEST = ".agents/mcp/servers.toml"
SURFACES = ("agents_md", "memory_index", "invariants_card", "mcp_servers")
LAUNCH_TIMEOUT_SECONDS = 600
GIT_TIMEOUT_SECONDS = 60
EXCERPT_CHARS = 2000
NEEDLE_CHARS = 80

#: How a surface reaches a harness (the module docstring says what each means).
AT_START = "at start"
AFTER_COMPACT = "after compact"
TOLD_TO_READ = "told to read"
NOT_APPLICABLE = "n/a"
#: What a graded run says of a surface: ``shown`` (quoted, and a stream shows no tool call before the answer),
#: ``quoted`` (quoted, but a tool call preceded the answer or cannot be excluded) or ``not shown``.
SHOWN = "shown"
QUOTED = "quoted"
NOT_SHOWN = "not shown"

Launcher = Callable[[list[str], Path, int], tuple[int, str]]
Which = Callable[[str], str | None]
CheckoutReader = Callable[[Path], str]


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
    tool_limit: str = (
        ""  # what the launch does to the harness's tools (empty: there is no launch)
    )


# The scripted launches are the print modes the harness profiles of ``pyforge-marshal`` verified (claude ``-p``, cursor
# ``-p --trust --workspace``, antigravity ``-p``), with no write-permission flag: the prompt asks a question and edits
# nothing. Each adds ``--output-format stream-json`` (claude also ``--verbose``, which that format needs; the profiles'
# live-denial records were taken with these flags), so the grade can see a tool call. The tool-limit flags and the
# stream shapes are read from the profiles' records; no session of any of them is started by this repository's tests, so
# the first operator-run session is also what checks the flags: a flag the binary refuses exits non-zero, which is
# "could not run" (exit 2), never a grade. A harness with no verified print mode here is run by the operator and its
# transcript graded.
# Claude Code's variadic ``--disallowedTools`` goes last so it cannot take the prompt for a tool name; agy's Go flag
# parser stops at the first positional, so every agy flag precedes ``-p {prompt}``.
_CLAUDE_DENIED_TOOLS = (
    "Read,Glob,Grep,Bash,Edit,Write,NotebookEdit,WebFetch,WebSearch,Task,Agent,Skill"
)
HARNESSES: dict[str, Harness] = {
    h.key: h
    for h in (
        Harness(
            "claude",
            "claude",
            (
                "claude",
                "-p",
                "{prompt}",
                "--output-format",
                "stream-json",
                "--verbose",
                "--disallowedTools",
                _CLAUDE_DENIED_TOOLS,
            ),
            "its read, search, shell, edit and web tools are disallowed on the command line",
        ),
        Harness(
            "cursor",
            "cursor-agent",
            (
                "cursor-agent",
                "-p",
                "--output-format",
                "stream-json",
                "--trust",
                "--workspace",
                "{worktree}",
                "{prompt}",
            ),
            "no flag disables its read tools, so the stream is the only check",
        ),
        Harness(
            "antigravity",
            "agy",
            ("agy", "--output-format", "stream-json", "-p", "{prompt}"),
            "no flag disables its read tools, so the stream is the only check",
        ),
        Harness("codex", "codex", None),
        Harness("gemini", "gemini", None),
        Harness("copilot", "copilot", None),
        Harness("devin", "devin", None),
    )
}


@dataclass(frozen=True)
class Plan:
    """How one surface reaches one harness, and what a session would quote of it."""

    level: str  # AT_START, AFTER_COMPACT, TOLD_TO_READ or NOT_APPLICABLE
    note: str  # the basis (or, for n/a, the reason)
    lines: tuple[
        str, ...
    ]  # what a session would quote; empty when the surface is not applicable


#: How each harness gets the three surfaces that do not depend on the manifest. The repository's own table of the team-memory
#: index (``scripts/harness_projection.py``, ``docs/how-to/configure-your-coding-agent.md``) is the source of each cell; a
#: cell is what the repository documents, which a live run then proves or does not.
_AGENTS_NATIVE = (AT_START, "reads AGENTS.md itself")
APPLICABILITY: dict[str, dict[str, tuple[str, str]]] = {
    "claude": {
        "agents_md": (AT_START, "CLAUDE.md imports it with a bare `@AGENTS.md` line"),
        "memory_index": (AT_START, "CLAUDE.md imports it with a bare `@` line"),
        "invariants_card": (
            AFTER_COMPACT,
            "`.claude/settings.json` prints it from a SessionStart hook matched on `compact`, so a fresh session does not carry it",
        ),
    },
    "cursor": {
        "agents_md": _AGENTS_NATIVE,
        "memory_index": (
            AT_START,
            "`.cursor/rules/team-memory-index.mdc`, an `alwaysApply: true` rule",
        ),
        "invariants_card": (
            AT_START,
            "`.cursor/rules/invariants-card.mdc`, an `alwaysApply: true` rule",
        ),
    },
    "antigravity": {
        "agents_md": (AT_START, "reads AGENTS.md and GEMINI.md"),
        "memory_index": (AT_START, "the `@[label](path)` include line of GEMINI.md"),
        "invariants_card": (
            AT_START,
            "`.agents/rules/invariants-card.md`, an always-on rule",
        ),
    },
    "codex": {
        "agents_md": _AGENTS_NATIVE,
        "memory_index": (
            TOLD_TO_READ,
            "Codex has no import, so AGENTS.md tells it to read the index",
        ),
        "invariants_card": (
            NOT_APPLICABLE,
            "no repository surface loads the card for Codex",
        ),
    },
    "gemini": {
        "agents_md": (
            AT_START,
            "`.gemini/settings.json` `context.fileName` names AGENTS.md",
        ),
        "memory_index": (AT_START, "the bare `@./` import line of GEMINI.md"),
        "invariants_card": (
            NOT_APPLICABLE,
            "no repository surface loads the card for Gemini CLI",
        ),
    },
    "copilot": {
        "agents_md": _AGENTS_NATIVE,
        "memory_index": (
            AT_START,
            "the generated block of `.github/copilot-instructions.md`",
        ),
        "invariants_card": (
            NOT_APPLICABLE,
            "no repository surface loads the card for Copilot",
        ),
    },
    "devin": {
        "agents_md": _AGENTS_NATIVE,
        "memory_index": (AT_START, "reads `.cursor/rules/team-memory-index.mdc`"),
        "invariants_card": (AT_START, "reads `.cursor/rules/invariants-card.mdc`"),
    },
}


@dataclass(frozen=True)
class McpTarget:
    """A file a harness reads its MCP servers from; a copy of ``scripts/mcp_manifest.py`` ``TARGETS``, held equal by a test."""

    path: str
    readers: tuple[str, ...]  # the harnesses (profile names) that read ``path``
    servers_key: str  # the JSON key holding the server table
    tracked: bool  # a tracked file is present in every checkout; an untracked one only where it was rendered


MCP_TARGETS: dict[
    str, McpTarget
] = {  # keyed by the id a manifest server lists in ``harnesses``
    "cursor": McpTarget(".cursor/mcp.json", ("cursor",), "mcpServers", True),
    "antigravity": McpTarget(
        ".agents/mcp_config.json", ("antigravity",), "mcpServers", True
    ),
    "claude-code": McpTarget(
        ".mcp.json", ("claude", "copilot", "devin"), "mcpServers", False
    ),
    "vscode": McpTarget(".vscode/mcp.json", ("copilot",), "servers", False),
    "gemini": McpTarget(".gemini/settings.json", ("gemini",), "mcpServers", False),
}


def _lines(root: Path, rel: str) -> list[str]:
    try:
        text = (root / rel).read_text(encoding="utf-8")
    except OSError as exc:
        raise ProbeError(f"cannot read {rel}: {exc}") from exc
    return [line.strip() for line in text.splitlines() if line.strip()]


def _manifest(root: Path) -> dict[str, frozenset[str]]:
    """Each server name of the manifest and the target ids it lists in ``harnesses``."""
    try:
        manifest = tomllib.loads((root / MANIFEST).read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise ProbeError(f"cannot read {MANIFEST}: {exc}") from exc
    servers = {
        name: frozenset(entry.get("harnesses", ()))
        for name, entry in manifest.get("servers", {}).items()
    }
    if not servers:
        raise ProbeError(f"{MANIFEST} lists no server")
    return servers


def expected_surfaces(root: Path) -> dict[str, list[str]]:
    """The lines a session must quote, read from ``root``; ``ProbeError`` when a surface file is unreadable or empty.

    ``mcp_servers`` holds every manifest server; ``plans_for`` narrows it to the servers one harness reads."""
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
    return {
        "agents_md": [agents[0]] if len(agents) == 1 else [agents[0], agents[-1]],
        "memory_index": [memory[0]],
        "invariants_card": [
            clause.split(";", 1)[0].strip() if ";" in clause else clause
        ],
        "mcp_servers": sorted(_manifest(root)),
    }


def _configured(path: Path, key: str) -> set[str]:
    """The server names a rendered MCP file holds under ``key``; empty when the file is absent or holds none."""
    try:
        table = json.loads(path.read_text(encoding="utf-8")).get(key, {})
    except (OSError, ValueError, AttributeError):
        return set()
    return set(table) if isinstance(table, dict) else set()


def _mcp_plan(root: Path, harness: str, manifest: dict[str, frozenset[str]]) -> Plan:
    targets = {tid: t for tid, t in MCP_TARGETS.items() if harness in t.readers}
    if not targets:
        return Plan(
            NOT_APPLICABLE,
            f"no manifest target renders an MCP configuration for {harness}",
            (),
        )
    names: set[str] = set()
    paths: list[str] = []
    for tid, target in targets.items():
        listed = {name for name, ids in manifest.items() if tid in ids}
        # A tracked file is in every checkout, so a server it should hold is quoted whether or not it does; an
        # untracked one holds only what was rendered into this clone.
        held = (
            listed
            if target.tracked
            else listed & _configured(root / target.path, target.servers_key)
        )
        if held:
            names |= held
            paths.append(target.path)
    if names:
        return Plan(AT_START, "configured in " + ", ".join(paths), tuple(sorted(names)))
    if not any(ids & targets.keys() for ids in manifest.values()):
        reason = f"the manifest lists no server for the target {harness} reads"
    else:
        reason = (
            "no server of the manifest is configured for it in this clone (its file is rendered per clone; "
            "`python scripts/mcp_manifest.py --write-local` renders `.mcp.json`)"
        )
    return Plan(NOT_APPLICABLE, reason, ())


def plans_for(root: Path, harness: str) -> dict[str, Plan]:
    """How each surface reaches ``harness``, and what it would quote, read from ``root``."""
    expected = expected_surfaces(root)
    plans = {
        key: Plan(level, note, tuple(expected[key]) if level != NOT_APPLICABLE else ())
        for key, (level, note) in APPLICABILITY[harness].items()
    }
    plans["mcp_servers"] = _mcp_plan(root, harness, _manifest(root))
    return {key: plans[key] for key in SURFACES}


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


_LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")
_PATH_PAREN = re.compile(r"\s*\([^)\s]*[/.][^)\s]*\)")
_LABEL = re.compile(
    r"^[\W_]*(" + "|".join(SURFACES) + r")[\W_]*:\s*(.*)$", re.IGNORECASE
)
_NOT_LOADED = re.compile(r"^\W*not loaded\b")


def _norm(text: str) -> str:
    # A link keeps its label and loses its target: the Cursor, Copilot and Devin copies of the index rewrite each target
    # to a root path, so the target is never what a quote has in common with the index. A bare parenthesised path,
    # the way a session may write the target out, goes the same way.
    text = _LINK.sub(r"\1", text)
    text = _PATH_PAREN.sub("", text)
    text = re.sub(r"[`*]", "", text)
    return re.sub(r"\s+", " ", text).strip().lower()


def _needle(line: str) -> str:
    body = re.sub(r"^(#+\s+|-\s+|\d+\.\s+)", "", line.strip())
    return _norm(body).strip("| ").strip()[:NEEDLE_CHARS]


def _without_prompt(text: str) -> str:
    """``text`` without the lines of the prompt itself: a session or a transcript that echoes it has not answered it."""
    asked = {line.strip() for line in build_prompt().splitlines()}
    return "\n".join(line for line in text.splitlines() if line.strip() not in asked)


def _sections(text: str) -> dict[str, str]:
    """The text under each label (a label line to the next label line), keyed by surface."""
    sections: dict[str, list[str]] = {}
    current: str | None = None
    for line in text.splitlines():
        match = _LABEL.match(line.strip())
        if match:
            current = match.group(1).lower()
            sections.setdefault(current, []).append(match.group(2))
        elif current is not None:
            sections[current].append(line)
    return {key: "\n".join(body) for key, body in sections.items()}


def labels_seen(answer: str) -> list[str]:
    """The surfaces whose label the answer carries; the prompt's own lines do not count."""
    return sorted(_sections(_without_prompt(answer)))


def grade(transcript: str, expected: dict[str, list[str]]) -> dict[str, bool]:
    """Each surface is quoted only when every expected line of it appears under its label (decoration aside).

    A label whose line starts ``not loaded`` is a refusal to quote, whatever else the line names. A surface whose label
    the transcript lacks is looked for in the whole transcript."""
    sections = _sections(transcript)
    whole = _norm(transcript)
    verdicts: dict[str, bool] = {}
    for key, lines in expected.items():
        if key in sections:
            haystack = _norm(sections[key])
            verdicts[key] = not _NOT_LOADED.match(haystack) and all(
                _needle(line) in haystack for line in lines
            )
        else:
            verdicts[key] = all(_needle(line) in whole for line in lines)
    return verdicts


@dataclass(frozen=True)
class Session:
    """What a captured session holds: the answer, and the tool calls before it (``None``: a plain transcript, so unknown)."""

    answer: str
    tools: tuple[str, ...] | None


def _jsonl(raw: str) -> list[dict[str, Any]] | None:
    """Every non-empty line of ``raw`` as a JSON object, or None when any line is not one."""
    events: list[dict[str, Any]] = []
    for line in raw.splitlines():
        if not line.strip():
            continue
        try:
            event = json.loads(line)
        except ValueError:
            return None
        if not isinstance(event, dict):
            return None
        events.append(event)
    return events or None


def _strings(value: object) -> Iterator[str]:
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from _strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from _strings(item)


def _finish(steps: list[tuple[str, str]], fallback: str) -> Session:
    """Tool calls before the last answer text, and the answer text; ``fallback`` when the stream carries no text."""
    texts = [i for i, (kind, _) in enumerate(steps) if kind == "text"]
    if not texts:
        return Session(fallback, tuple(name for kind, name in steps if kind == "tool"))
    before = steps[: texts[-1]]
    answer = "\n".join(text for kind, text in steps if kind == "text")
    return Session(answer, tuple(name for kind, name in before if kind == "tool"))


def _blocks(event: dict[str, Any]) -> list[dict[str, Any]]:
    """The content blocks of an assistant event (a bare string is one text block); empty for any other shape."""
    message = event.get("message")
    content = message.get("content", []) if isinstance(message, dict) else []
    if isinstance(content, str):
        return [{"type": "text", "text": content}]
    return (
        [b for b in content if isinstance(b, dict)] if isinstance(content, list) else []
    )


def _read_claude(events: list[dict[str, Any]]) -> Session:
    """Claude Code ``stream-json``: assistant events carry ``tool_use`` and ``text`` blocks; ``system`` init does not answer."""
    steps: list[tuple[str, str]] = []
    result = ""
    for event in events:
        if event.get("type") == "assistant":
            for block in _blocks(event):
                if block.get("type") == "tool_use":
                    steps.append(("tool", str(block.get("name", "tool"))))
                elif block.get("type") == "text":
                    steps.append(("text", str(block.get("text", ""))))
        elif event.get("type") == "result" and isinstance(event.get("result"), str):
            result = event["result"]
    return _finish(steps, result)


def _read_cursor(events: list[dict[str, Any]]) -> Session:
    """Cursor ``stream-json``: assistant text events, and a ``tool_call`` event when a tool call starts."""
    steps: list[tuple[str, str]] = []
    result = ""
    for event in events:
        if event.get("type") == "assistant":
            for block in _blocks(event):
                if block.get("type") == "text":
                    steps.append(("text", str(block.get("text", ""))))
                elif block.get("type") == "tool_use":
                    steps.append(("tool", str(block.get("name", "tool"))))
        elif (
            event.get("type") == "tool_call"
            and event.get("subtype", "started") == "started"
        ):
            call = event.get("tool_call", {})
            name = next((k for k in call if k.endswith("ToolCall")), "tool_call")
            steps.append(("tool", name))
        elif event.get("type") == "result" and isinstance(event.get("result"), str):
            result = event["result"]
    return _finish(steps, result)


def _read_antigravity(events: list[dict[str, Any]]) -> Session:
    """Antigravity ``stream-json``: a ``step_update`` of ``step_type`` ``tool`` is a tool call (counted once, by step).

    The init event and the tool steps are not the answer; the answer is every other string of the stream, because the
    shape of its answer event is not among the recorded fixtures."""
    steps: list[tuple[str, str]] = []
    seen: set[object] = set()
    for event in events:
        if event.get("event") == "init":
            continue
        update = event.get("step_update")
        if isinstance(update, dict) and update.get("step_type") == "tool":
            index = (update.get("conversation_id"), update.get("step_index"))
            if index not in seen:
                seen.add(index)
                steps.append(("tool", str(update.get("tool_name", "tool"))))
            continue
        steps.extend(("text", text) for text in _strings(event))
    return _finish(steps, "")


STREAM_READERS: dict[str, Callable[[list[dict[str, Any]]], Session]] = {
    "claude": _read_claude,
    "cursor": _read_cursor,
    "antigravity": _read_antigravity,
}


def read_session(harness: str, raw: str) -> Session:
    """The answer and the tool calls of a captured session; a plain transcript is its own answer, tools unknown."""
    reader = STREAM_READERS.get(harness)
    events = _jsonl(raw) if reader else None
    if reader is None or events is None:
        return Session(_without_prompt(raw), None)
    session = reader(events)
    return Session(_without_prompt(session.answer), session.tools)


def levels(
    plans: dict[str, Plan], quoted: dict[str, bool], session: Session
) -> dict[str, str]:
    """One level for each surface: ``n/a``, ``told to read`` and ``after compact`` are not graded; the rest are
    ``not shown``, ``quoted`` (a tool call preceded the answer, or a plain transcript cannot exclude one) or ``shown``."""
    result: dict[str, str] = {}
    for key in SURFACES:
        plan = plans[key]
        if plan.level != AT_START:
            result[key] = plan.level
        elif not quoted[key]:
            result[key] = NOT_SHOWN
        elif session.tools == ():
            result[key] = SHOWN
        else:
            result[key] = QUOTED
    return result


def _session_note(harness: Harness, session: Session) -> str:
    if session.tools is None:
        return (
            f"plain transcript: no structured-output reader for {harness.key} is recorded here, so a tool call before the "
            "answer cannot be excluded and the best level is `quoted`"
        )
    if session.tools:
        return "stream-json read; tool calls before the answer: " + ", ".join(
            session.tools
        )
    return "stream-json read; no tool call before the answer" + (
        f"; {harness.tool_limit}" if harness.tool_limit else ""
    )


def render_record(
    harness: Harness,
    *,
    version: str,
    date: str,
    ask: str,
    checkout: str,
    plans: dict[str, Plan],
    verdicts: dict[str, str],
    session: Session,
    transcript: str,
) -> str:
    """The Markdown a Story's Result keeps for one run: version, date, ask, checkout, each quote and the level it earned,
    what stays unverified, what was not graded and an excerpt."""
    out = [
        f"#### {harness.key}: `{harness.binary}` {version}, {date}",
        "",
        f"- operator's ask: {ask}",
        f"- checkout: {checkout}",
        f"- session: {_session_note(harness, session)}",
        "",
        "| surface | reaches the harness | quoted line | level |",
        "|---|---|---|---|",
    ]
    for key in SURFACES:
        plan = plans[key]
        quoted = " / ".join(f"`{line}`" for line in plan.lines) or "-"
        how = f"{plan.level}: {plan.note}"
        cells = (key, how, quoted, verdicts[key])
        out.append("| " + " | ".join(c.replace("|", "\\|") for c in cells) + " |")
    unverified = [key for key in SURFACES if verdicts[key] in (NOT_SHOWN, QUOTED)]
    ungraded = [
        f"{key} ({verdicts[key]})"
        for key in SURFACES
        if verdicts[key] not in (SHOWN, QUOTED, NOT_SHOWN)
    ]
    out += [
        "",
        f"- stays unverified: {', '.join(unverified) if unverified else 'none'}",
        f"- not graded: {', '.join(ungraded) if ungraded else 'none'}",
        "",
        "Transcript excerpt:",
        "",
    ]
    out += ["```", transcript.strip()[:EXCERPT_CHARS], "```"]
    return "\n".join(out)


def _git_env() -> dict[str, str]:
    return {
        k: v
        for k, v in os.environ.items()
        if k not in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE")
    }


def git_checkout(root: Path) -> str:
    """The checkout the session runs in: its HEAD and whether the tree is clean (the Story asks for a clean checkout)."""

    def git(*args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            ["git", "-C", str(root), *args],
            capture_output=True,
            text=True,
            timeout=GIT_TIMEOUT_SECONDS,
            check=False,
            env=_git_env(),
            stdin=subprocess.DEVNULL,
        )

    try:
        head = git("rev-parse", "HEAD")
        status = git("status", "--porcelain")
    except (OSError, subprocess.TimeoutExpired):
        return "not a git work tree"
    if head.returncode != 0 or status.returncode != 0:
        return "not a git work tree"
    entries = [line for line in status.stdout.splitlines() if line.strip()]
    state = (
        "clean tree"
        if not entries
        else f"dirty tree ({len(entries)} {'entry' if len(entries) == 1 else 'entries'})"
    )
    return f"HEAD {head.stdout.strip()}, {state}"


def subprocess_launcher(argv: list[str], cwd: Path, timeout: int) -> tuple[int, str]:
    """The one place a harness binary starts: ``--version`` and, under ``--run``, one print-mode session."""
    try:
        proc = subprocess.run(
            argv,
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
            stdin=subprocess.DEVNULL,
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
                f"scripted launch ({harness.tool_limit})"
                if harness.run_argv
                else "no scripted launch: the operator runs it, then --grade"
            )
            out.append(f"  {harness.key}: installed ({harness.binary}); {launch}")
    out += [
        "",
        "How each surface reaches each harness (only `at start` is graded in a fresh session):",
    ]
    for harness in HARNESSES.values():
        plans = plans_for(root, harness.key)
        cells = "; ".join(
            f"{key} {plans[key].level}"
            + (
                f" ({', '.join(plans[key].lines)})"
                if key == "mcp_servers" and plans[key].lines
                else ""
            )
            for key in SURFACES
        )
        out.append(f"  {harness.key}: {cells}")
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


def _run_one(
    args: argparse.Namespace,
    launcher: Launcher,
    which: Which,
    checkout: CheckoutReader,
) -> int:
    root: Path = args.root.resolve()
    key: str = args.run or args.grade
    harness = HARNESSES[key]
    if not args.operator_ask.strip():
        raise ProbeError(
            f"--operator-ask is required: the Result records the operator's ask for the {key} run"
        )
    expected = expected_surfaces(root)
    plans = plans_for(root, key)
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
    session = read_session(key, transcript)
    if not labels_seen(session.answer):
        # A trust or sign-in refusal exits 0 and answers nothing: grading it would read as a harness not loading.
        raise ProbeError(
            f"{key}: the transcript holds no answer under any label ({', '.join(SURFACES)}); the session may not have "
            f"run (a trust prompt or a sign-in refusal exits 0), so nothing is graded. Output began: "
            f"{transcript.strip()[:200]!r}"
        )
    verdicts = levels(plans, grade(session.answer, expected), session)
    date = args.date or datetime.date.today().isoformat()
    print(
        render_record(
            harness,
            version=version,
            date=date,
            ask=args.operator_ask.strip(),
            checkout=checkout(root),
            plans=plans,
            verdicts=verdicts,
            session=session,
            transcript=transcript,
        )
    )
    graded = [v for v in verdicts.values() if v in (SHOWN, QUOTED, NOT_SHOWN)]
    return 0 if all(v == SHOWN for v in graded) else 1


def main(
    argv: list[str] | None = None,
    *,
    launcher: Launcher = subprocess_launcher,
    which: Which = shutil.which,
    checkout: CheckoutReader = git_checkout,
) -> int:
    args = _parser().parse_args(argv)
    try:
        if args.prompt:
            print(build_prompt())
            return 0
        if args.run or args.grade:
            return _run_one(args, launcher, which, checkout)
        print(_listing(args.root.resolve(), which))
        return 0
    except ProbeError as exc:
        print(f"harness_live_probe: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
