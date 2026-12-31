"""Story 19.1 / SCRIBE-CAP-27 -- the session contract reaches every harness from one file.

`AGENTS.md` is the only place the estate's cross-tool contract is written. Every harness
loads it natively or through a one-line pointer, and the per-tool files carry tool-specific
addenda only. Copies are the failure mode: the Copilot cloud agent and Devin's Knowledge
ingest `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` and every `.mdc` together, so a mirrored
section loads two or three times and contradicts on the next edit. This test is the gate
CAP-27 names -- a missing pointer, a duplicated section, an oversized per-tool file or a
dangling team-memory path reds the scribe suite. Research (every harness's live docs,
2026-09-19): `planning-artifacts/research/multi-harness-instruction-surface-2026-09-19.md`.
"""

from __future__ import annotations

import functools
import importlib.util
import json
import os
import re
import shlex
import stat
import subprocess
import sys
import tomllib
from collections.abc import Callable, Iterable, Mapping
from pathlib import Path
from types import ModuleType

import pytest

# Story 33.1 (SCRIBE-CAP-31, relay of STEWRD-CAP-175): the module reads the repository
# outside this package, so it runs in the live-tree half. It resolves the root lazily: with the package copied alone
# the module still imports (and is deselected); a test run there fails on the missing root, never skips.
pytestmark = pytest.mark.live_tree


@functools.cache
def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".agents" / "skills").is_dir():
            return candidate
    raise AssertionError("could not locate repo root (pixi.toml + .agents/skills)")


@functools.cache
def _projection() -> ModuleType:
    """`scripts/harness_projection.py` loaded from its file: the one source of the harness table of Story 46.4."""
    path = _repo_root() / "scripts" / "harness_projection.py"
    spec = importlib.util.spec_from_file_location("harness_projection_parity", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def _index_row(harness: str):  # noqa: ANN202 -- the generator's row type, a NamedTuple of the loaded module
    rows = {row.harness: row for row in getattr(_projection(), "INDEX_ROWS", ())}
    assert harness in rows, f"scripts/harness_projection.py INDEX_ROWS has no row for {harness}"
    return rows[harness]


def _agents_md() -> Path:
    return _repo_root() / "AGENTS.md"


def _cursor_rules() -> list[str]:
    """Every Cursor rule, for the duplicate guard's parametrization; none outside the repository."""
    try:
        root = _repo_root()
    except AssertionError:
        return []
    return sorted(p.relative_to(root).as_posix() for p in (root / ".cursor" / "rules").glob("*.mdc"))


# The per-tool entry files: each is an addendum for one harness and points at AGENTS.md.
POINTER_FILES = (
    "GEMINI.md",
    ".github/copilot-instructions.md",
    ".cursor/rules/specs.mdc",
    # Story 42.4 (CAP-27 amended 2026-11-29, ruling D12): Cursor's legacy rules file is a pointer of a few lines.
    ".cursorrules",
)
# Every Cursor rule is loaded beside AGENTS.md, so none may repeat one of its sections.
CURSOR_RULES = _cursor_rules()
POINTER_MAX_LINES = 60

_H2 = re.compile(r"^## +(.+?)\s*$", re.M)
_MEMORY_PATH = re.compile(r"`?(\.agents/memory/[A-Za-z0-9_./-]+\.md)`?")


#: Story 19.3 (CAP-29): H2s are compared after normalisation -- casefold, a
#: trailing parenthetical dropped, non-letters removed, and the British/American
#: spellings this repo mixes folded together. The pre-19.3 guard compared raw
#: casefolded text, so CLAUDE.md "## Behavioral Guidelines" and AGENTS.md
#: "## Behavioural guidelines (every harness)" -- the same five principles --
#: never read as a duplicate.
_PARENTHETICAL = re.compile(r"\s*\([^)]*\)\s*$")
_NON_LETTER = re.compile(r"[^a-z]+")
_SPELLING = (
    ("behavioural", "behavioral"),
    ("optimis", "optimiz"),
    ("normalis", "normaliz"),
    ("organis", "organiz"),
    ("colour", "color"),
    ("catalogue", "catalog"),
)


def _normalise_heading(heading: str) -> str:
    h = _PARENTHETICAL.sub("", heading.strip().casefold())
    h = _NON_LETTER.sub("", h)
    for british, american in _SPELLING:
        h = h.replace(british, american)
    return h


def _h2_headings(text: str) -> set[str]:
    return {_normalise_heading(h) for h in _H2.findall(text)}


def _strip_jsonc(text: str) -> str:
    """`.vscode/settings.json` carries `//` comments; drop whole-line comments before parsing."""
    return "\n".join(line for line in text.splitlines() if not line.lstrip().startswith("//"))


def _lines_outside_fences(text: str) -> list[str]:
    out, fenced = [], False
    for line in text.splitlines():
        if line.startswith("```"):
            fenced = not fenced
            continue
        if not fenced:
            out.append(line)
    return out


def test_claude_md_imports_agents_md_as_a_bare_line() -> None:
    """The import is the floor on every runtime: below Claude Code 2.1.277, on Bedrock / Vertex /
    Foundry, and in the built-in agents-md mod's default mode (which stays out of any project that
    has a CLAUDE.md), AGENTS.md reaches Claude Code only through this `@AGENTS.md` import (Story 19.3
    / CAP-29 pins `claude-md-and-agents-md` on top, which dedupes the import by path). A backticked
    `@AGENTS.md` is an inert code span, not an import."""
    lines = _lines_outside_fences((_repo_root() / "CLAUDE.md").read_text(encoding="utf-8"))
    assert "@AGENTS.md" in [line.strip() for line in lines], (
        "CLAUDE.md must carry a bare `@AGENTS.md` line -- without it the verified bmad:context "
        "block never loads in a Claude Code session"
    )


def test_claude_md_imports_the_team_memory_index_as_a_bare_line() -> None:
    """DW-1-2-4: the team-memory import is a real line, and the file it names exists. Story 46.4: the line and the
    folder are the generator's table's, so the move of team memory (Story 46.5) re-points one constant."""
    root = _repo_root()
    row = _index_row("claude-code")
    lines = _lines_outside_fences((root / "CLAUDE.md").read_text(encoding="utf-8"))
    assert row.line in [line.strip() for line in lines]
    assert (root / _projection().TEAM_MEMORY_INDEX).is_file()


BMAD_ESTATE_CATALOG = "docs/reference/bmad-estate-llms-full.md"


def _read_on_trigger_rows(agents_text: str) -> list[str]:
    """The table rows between the `## Read on trigger` heading and the next `## ` heading.

    The catalog path also appears in other AGENTS.md sections, so a bare substring test passes
    with the row deleted; only a row inside this section is the pointer."""
    lines = agents_text.splitlines()
    try:
        start = lines.index("## Read on trigger") + 1
    except ValueError:
        return []
    end = next((i for i in range(start, len(lines)) if lines[i].startswith("## ")), len(lines))
    return [line for line in lines[start:end] if line.startswith("|")]


def test_agents_md_read_on_trigger_names_the_bmad_estate_catalog() -> None:
    """DW-scribe-egm-2026-11-05-1: deleting the catalog's Read-on-trigger row fails."""
    text = (_repo_root() / "AGENTS.md").read_text(encoding="utf-8")
    rows = [row for row in _read_on_trigger_rows(text) if BMAD_ESTATE_CATALOG in row]
    assert rows, f"AGENTS.md `## Read on trigger` table must carry a row that names {BMAD_ESTATE_CATALOG}"


def test_the_read_on_trigger_check_fails_when_only_the_row_is_removed() -> None:
    """The row guard reads the section: the catalog path elsewhere in AGENTS.md does not stand in for the row."""
    text = (_repo_root() / "AGENTS.md").read_text(encoding="utf-8")
    kept = text.splitlines()
    without_row = "\n".join(line for line in kept if not (line.startswith("|") and BMAD_ESTATE_CATALOG in line))
    assert len(without_row.splitlines()) < len(kept), "the live Read-on-trigger row is the one this test removes"
    assert BMAD_ESTATE_CATALOG in without_row, "the path must still appear outside the table for this test to bite"
    assert not [row for row in _read_on_trigger_rows(without_row) if BMAD_ESTATE_CATALOG in row]
    assert not _read_on_trigger_rows("## Elsewhere\n| a | b |\n")


def test_gemini_settings_name_agents_md_first() -> None:
    """Gemini CLI reads AGENTS.md only when `context.fileName` names it (default: GEMINI.md only)."""
    settings = json.loads((_repo_root() / ".gemini" / "settings.json").read_text(encoding="utf-8"))
    names = settings["context"]["fileName"]
    if isinstance(names, str):
        names = [names]
    assert names[0] == "AGENTS.md", f".gemini/settings.json context.fileName must start with AGENTS.md, got {names}"
    assert "GEMINI.md" in names, "GEMINI.md stays the Gemini-only addendum and must remain listed"


def test_vscode_chat_loads_agents_md() -> None:
    """VS Code Copilot chat reads AGENTS.md only with `chat.useAgentsMdFile` (off by default)."""
    settings = json.loads(_strip_jsonc((_repo_root() / ".vscode" / "settings.json").read_text(encoding="utf-8")))
    assert settings.get("chat.useAgentsMdFile") is True


def pointer_breaks(rel: str, text: str, index_text: str | None = None) -> list[str]:
    """How a per-tool file misses CAP-27's pointer shape: it names no `AGENTS.md`, or it passes 60 lines.

    Story 46.4: the one file the generator renders a block into (a `rendered-block` row of its table, today the Copilot
    instructions) is counted by its hand-written lines plus any block line past the render's own length, so the
    index (bounded by its 60 lines, SCRIBE-CAP-36) rides in the block and nothing else does. Every other file is
    counted whole: a pair of marker comments hides nothing there."""
    projection = _projection()
    problems = [] if "AGENTS.md" in text else [f"{rel} must point at AGENTS.md"]
    n = len(text.splitlines())
    if rel in {row.surface for row in projection.INDEX_ROWS if row.kind == "rendered-block"}:
        allowed = len(projection.render_index_block(_index_text() if index_text is None else index_text).splitlines())
        n = len(projection.strip_generated_blocks(text).splitlines()) + max(
            0, projection.generated_block_lines(text) - allowed
        )
    if n > POINTER_MAX_LINES:
        problems.append(f"{rel} is {n} lines; a per-tool file is an addendum (<= {POINTER_MAX_LINES})")
    return problems


def _marker_block(lines: int) -> str:
    """A block between the generator's markers, as the generator lays one down, but of any length."""
    projection = _projection()
    return f"\n{projection.BLOCK_BEGIN}\n" + "an index line\n" * lines + f"{projection.BLOCK_END}\n"


_SMALL_INDEX = "# Team Memory Index\n\n## Feedback\n\n" + "- [A hub](hubs/a.md) — when it fires\n" * 10


@pytest.mark.parametrize("rel", POINTER_FILES)
def test_pointer_file_points_at_agents_md_and_stays_thin(rel: str) -> None:
    assert pointer_breaks(rel, (_repo_root() / rel).read_text(encoding="utf-8")) == []


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Read `AGENTS.md`.\n" * POINTER_MAX_LINES, []),
        ("Read `AGENTS.md`.\n" * (POINTER_MAX_LINES + 1), ["F.md is 61 lines; a per-tool file is an addendum (<= 60)"]),
        ("Read the root.\n", ["F.md must point at AGENTS.md"]),
    ],
    ids=["sixty-lines", "sixty-one-lines", "no-pointer"],
)
def test_pointer_guard_names_each_break(text: str, expected: list[str]) -> None:
    """Story 44.6 (SCRIBE-CAP-27): the pointer guard exits 1 on a file past 60 lines, not only on the live files."""
    assert pointer_breaks("F.md", text) == expected


@pytest.mark.parametrize("rel", ["GEMINI.md", ".cursor/rules/specs.mdc", ".cursorrules", "F.md"])
def test_a_marker_block_hides_no_line_in_a_file_the_generator_does_not_render_into(rel: str) -> None:
    """Story 46.4 review M1: a pair of marker comments is no exemption from the 60 lines. A 300-line block planted in
    each other pointer file (the live `GEMINI.md` among them) is counted whole."""
    live = (_repo_root() / rel).read_text(encoding="utf-8") if (_repo_root() / rel).is_file() else "Read `AGENTS.md`.\n"
    assert pointer_breaks(rel, live) == []
    planted = pointer_breaks(rel, live + _marker_block(300))
    assert len(planted) == 1 and "lines; a per-tool file is an addendum" in planted[0], planted


@pytest.mark.parametrize(
    ("hand_written", "block_lines", "expected"),
    [
        (POINTER_MAX_LINES, 0, []),
        (POINTER_MAX_LINES + 1, 0, ["is 61 lines"]),
        (3, 0, []),
        (3, 300, ["lines; a per-tool file is an addendum"]),
    ],
    ids=["sixty-hand-written-lines", "sixty-one-hand-written-lines", "no-block", "a-block-past-the-render"],
)
def test_the_rendered_block_of_the_copilot_file_is_bounded_at_the_render(
    hand_written: int, block_lines: int, expected: list[str]
) -> None:
    """Story 46.4 (review M1): in the file the generator renders a block into, the block is exempt only up to the length
    of the render of the index (a fixture index here), and a hand-written line past 60 still reds."""
    projection = _projection()
    rel = _index_row("github-copilot").surface
    hand = "Read `AGENTS.md`.\n" * hand_written
    block = projection.render_index_block(_SMALL_INDEX) if block_lines == 0 else _marker_block(block_lines)
    text = f"{hand}\n{block}" if hand_written >= 1 else block
    breaks = pointer_breaks(rel, text, _SMALL_INDEX)
    if not expected:
        assert breaks == []
    else:
        assert len(breaks) == 1 and expected[0] in breaks[0], breaks


def test_the_rendered_block_up_to_the_render_is_not_counted() -> None:
    """The exemption is real: a render of the index longer than the 60 lines costs the file no hand-written line."""
    projection = _projection()
    big_index = "# Team Memory Index\n\n" + "- [A hub](hubs/a.md) — when it fires\n" * 80
    text = "Read `AGENTS.md`.\n" * 20 + "\n" + projection.render_index_block(big_index)
    assert len(text.splitlines()) > POINTER_MAX_LINES
    assert pointer_breaks(_index_row("github-copilot").surface, text, big_index) == []


#: Story 23.2 (CAP-29): the duplicate guard also reads CLAUDE.md, the file whose
#: duplicate motivated CAP-29. CLAUDE.md stays out of POINTER_FILES: the 60-line
#: thin rule is CAP-27's for the per-tool addenda, not for CLAUDE.md.
DUPLICATE_GUARD_FILES = tuple(dict.fromkeys(POINTER_FILES + tuple(CURSOR_RULES) + ("CLAUDE.md",)))


def _duplicate_h2(agents_text: str, tool_text: str) -> list[str]:
    """The normalised H2s a per-tool file shares with AGENTS.md."""
    return sorted(_h2_headings(agents_text) & _h2_headings(tool_text))


@pytest.mark.parametrize("rel", DUPLICATE_GUARD_FILES)
def test_per_tool_file_repeats_no_agents_md_section(rel: str) -> None:
    """The duplication guard: a per-tool file may not carry an H2 that AGENTS.md also carries."""
    dup = _duplicate_h2(_agents_md().read_text(encoding="utf-8"), (_repo_root() / rel).read_text(encoding="utf-8"))
    assert not dup, f"{rel} repeats AGENTS.md section(s) {dup}; move the content to AGENTS.md and point at it"


def test_duplicate_guard_reports_a_planted_normalised_duplicate_in_claude_md() -> None:
    """Story 23.2: the guard path itself, not only the normaliser, flags the CAP-29 duplicate."""
    agents = _agents_md().read_text(encoding="utf-8")
    assert "## Behavioural guidelines (every harness)" in agents
    claude = (_repo_root() / "CLAUDE.md").read_text(encoding="utf-8")
    assert _duplicate_h2(agents, claude) == []
    planted = claude + "\n## Behavioral Guidelines\n\n1. Think before coding.\n"
    assert _duplicate_h2(agents, planted) == [_normalise_heading("Behavioural guidelines (every harness)")]
    assert "CLAUDE.md" in DUPLICATE_GUARD_FILES and "CLAUDE.md" not in POINTER_FILES


def test_agents_md_names_the_team_memory_boot_read_and_the_way_in() -> None:
    text = _agents_md().read_text(encoding="utf-8")
    assert ".agents/memory/MEMORY.md" in text, "AGENTS.md must name the session-boot read"
    assert "scribe capture" in text, "AGENTS.md must name `scribe capture` as the way into team memory"
    assert "~/.claude/projects" in text, (
        "AGENTS.md must say the per-user auto-memory is outside the repo, so nobody cites it"
    )


def test_agents_md_states_the_session_close_ritual_with_hygiene() -> None:
    """Story 46.3 / MARSHL-CAP-192: the close ritual is named once, in
    AGENTS.md, with capture hygiene stated alongside it -- not left implicit in the
    conditional bullets around it."""
    text = _agents_md().read_text(encoding="utf-8")
    assert "session-close ritual" in text.casefold(), "AGENTS.md must name the session-close ritual"
    assert "no secrets, decision-grade facts only" in text, "AGENTS.md must state capture hygiene"


@pytest.mark.parametrize(
    "rel",
    (
        "CLAUDE.md",
        "GEMINI.md",
        ".github/copilot-instructions.md",
        ".cursor/rules/trunk-worktree-pr.mdc",
        ".agents/skills/pyforge-marshal/active/pyforge-marshal/SKILL.md",
        ".agents/skills/pyforge-scribe/active/pyforge-scribe/SKILL.md",
    ),
)
def test_harness_profile_points_at_the_session_close_ritual(rel: str) -> None:
    """Each harness profile / station skill note carries a one-line pointer to the ritual,
    never a restatement."""
    text = (_repo_root() / rel).read_text(encoding="utf-8")
    assert "scribe capture" in text and "session-close ritual" in text.casefold(), (
        f"{rel} must point at the AGENTS.md session-close ritual"
    )


def test_every_team_memory_path_agents_md_cites_exists() -> None:
    """PR #1513 cited five memory files that lived only in one operator's home directory."""
    text = _agents_md().read_text(encoding="utf-8")
    cited = sorted(set(_MEMORY_PATH.findall(text)))
    assert cited, "AGENTS.md should cite at least the MEMORY.md index"
    missing = [c for c in cited if not (_repo_root() / c).is_file()]
    assert not missing, f"AGENTS.md cites team-memory paths that do not exist in the repo: {missing}"


def test_agents_md_documents_every_pointer_mechanism() -> None:
    """The harness table must name the exact mechanism this test enforces for each harness."""
    text = _agents_md().read_text(encoding="utf-8")
    for token in ("@AGENTS.md", "context.fileName", "chat.useAgentsMdFile", "copilot-setup-steps.yml"):
        assert token in text, f"AGENTS.md's harness table must name {token}"


def test_bmad_context_block_is_intact() -> None:
    """CAP-27 edits only the prose outside bmad-project-context's managed block."""
    text = _agents_md().read_text(encoding="utf-8")
    assert text.count("<!-- bmad:context -->") == 1 and text.count("<!-- /bmad:context -->") == 1
    assert text.index("<!-- bmad:context -->") < text.index("<!-- /bmad:context -->")


# --- Story 19.3 (SCRIBE-CAP-29): Claude Code's built-in agents-md mod ---


def test_heading_normalisation_folds_the_spelling_and_parenthetical_the_old_guard_missed() -> None:
    assert _normalise_heading("Behavioral Guidelines") == _normalise_heading("Behavioural guidelines (every harness)")
    assert _normalise_heading("Team memory — read at session start, every harness") != _normalise_heading(
        "Team Memory Index"
    )


def test_agents_md_claude_code_row_states_the_mod_version_and_the_pinned_mode() -> None:
    """The mod's default mode stays out of a project that has a CLAUDE.md; the
    row must say which version, which pinned mode, and that the import is the
    floor -- so nobody deletes CLAUDE.md to \"default to AGENTS.md\". Story 43.1 moved the
    harness table to the on-trigger page, and this test with it."""
    text = (_repo_root() / "docs" / "reference" / "agents-md-on-trigger.md").read_text(encoding="utf-8")
    row = next((line for line in text.splitlines() if line.startswith("| Claude Code |")), "")
    assert row, "the on-trigger page's harness table has no Claude Code row"
    for needle in ("@AGENTS.md", "2.1.277", "agents-md", "claude-md-and-agents-md", "claude_instruction_mode_check.py"):
        assert needle in row, f"the Claude Code row must name {needle!r}"


def test_claude_md_does_not_restate_the_behavioural_guidelines() -> None:
    """CAP-29 collapsed the duplicate: CLAUDE.md points at AGENTS.md's section."""
    text = (_repo_root() / "CLAUDE.md").read_text(encoding="utf-8")
    assert "Think Before Coding** —" not in text, "CLAUDE.md restates the five principles; point at AGENTS.md instead"
    assert "Behavioural guidelines (every harness)" in text


_PRINCIPLE = re.compile(r"^\d+\. \*\*(.+?)\*\*", re.M)


def _agents_md_principles(agents_text: str) -> list[str]:
    """The bolded principle names in AGENTS.md § Behavioural guidelines (every harness)."""
    section = agents_text.split("## Behavioural guidelines (every harness)", 1)[1].split("\n## ", 1)[0]
    return _PRINCIPLE.findall(section)


def test_project_settings_custom_instructions_point_at_agents_md() -> None:
    """Story 23.2 (operator ruling 2026-11-01): one sentence pointing at the AGENTS.md
    section, never a list of its principles -- a list goes stale (it named five of eight)."""
    settings = json.loads((_repo_root() / ".claude" / "settings.json").read_text(encoding="utf-8"))
    entries = settings.get("customInstructions", [])
    joined = " ".join(entries)
    assert "AGENTS.md" in joined and "CLAUDE.md" not in joined
    assert len(entries) == 1, f"customInstructions is one pointer sentence, got {len(entries)} entries"
    sentence = entries[0].strip()
    assert "AGENTS.md § Behavioural guidelines (every harness)" in sentence
    assert len(re.findall(r"[.!?](?:\s|$)", sentence)) == 1 and ":" not in sentence, (
        f"customInstructions must be one sentence with no list: {sentence!r}"
    )
    principles = _agents_md_principles(_agents_md().read_text(encoding="utf-8"))
    assert len(principles) >= 8, principles
    listed = [p for p in principles if p.casefold() in sentence.casefold()]
    assert not listed, f"customInstructions restates AGENTS.md principles {listed}; point at the section instead"


def test_project_settings_switch_claude_code_attribution_off() -> None:
    """AGENTS.md § Policy forbids a `Co-Authored-By` line and any AI attribution in a commit message, and the commit-msg
    hook refuses one, yet Claude Code adds its own trailer and pull-request line unless a settings file says not to. The
    checked-in settings switch both off (operator ruling 2026-12-19 (eq), steward Story 168.2), in the object form of
    Claude Code's documented `attribution` setting: the form `false` needs Claude Code 2.1.281, and an older release
    skips a whole settings file that holds a value it rejects, hooks and permissions included."""
    settings = json.loads((_repo_root() / ".claude" / "settings.json").read_text(encoding="utf-8"))
    attribution = settings.get("attribution")
    assert isinstance(attribution, dict), f"`attribution` must be the object form, got {attribution!r}"
    assert attribution.get("commit") == "" and attribution.get("pr") == "", attribution
    assert attribution.get("sessionUrl") is False, attribution


def _mode_check_script() -> Path:
    return _repo_root() / "scripts" / "claude_instruction_mode_check.py"


_PINNED_SETTINGS = {
    "pluginConfigs": {"agents-md@builtin": {"options": {"instructionFiles": "claude-md-and-agents-md"}}}
}


def _run_mode_check(path_dir: Path, settings: Path, *extra: str) -> subprocess.CompletedProcess[str]:
    """Run the check with PATH holding only ``path_dir``, so ``shutil.which`` sees a stub or nothing."""
    env = {**os.environ, "PATH": str(path_dir)}
    return subprocess.run(
        [sys.executable, str(_mode_check_script()), "--settings", str(settings), *extra],
        capture_output=True,
        text=True,
        env=env,
        timeout=60,
    )


def _stub_claude(bin_dir: Path, version: str) -> None:
    bin_dir.mkdir(parents=True, exist_ok=True)
    stub = bin_dir / "claude"
    stub.write_text(f"#!{sys.executable}\nprint({version + ' (Claude Code)'!r})\n", encoding="utf-8")
    stub.chmod(stub.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)


def test_runtime_mode_check_is_registered() -> None:
    """The currency signal for the operator's own runtime: a runtime-scope
    detector with a pixi task."""
    import importlib.util as _ilu

    script = _mode_check_script()
    assert script.is_file()
    assert "[feature.guild-tasks.tasks.claude-instruction-mode-check]" in (_repo_root() / "pixi.toml").read_text(
        encoding="utf-8"
    )
    spec = _ilu.spec_from_file_location("claude_instruction_mode_check", script)
    mod = _ilu.module_from_spec(spec)
    spec.loader.exec_module(mod)  # type: ignore[union-attr]
    assert mod.DETECTOR == {"scope": "runtime"}
    assert mod.PINNED_MODE == "claude-md-and-agents-md" and mod.MIN_VERSION == (2, 1, 277)
    assert (
        mod.configured_mode(
            {"pluginConfigs": {"agents-md@builtin": {"options": {"instructionFiles": "claude-md-and-agents-md"}}}}
        )
        == "claude-md-and-agents-md"
    )
    assert mod.configured_mode({"projectInstructions": "both"}) == "claude-md-and-agents-md"
    assert mod.configured_mode({}) is None


@pytest.mark.skipif(sys.platform == "win32", reason="the stub claude is a shebang script")
def test_runtime_mode_check_is_silent_without_claude_on_path(tmp_path: Path) -> None:
    """Story 23.2 (CAP-29): the no-binary branch -- exit 0, empty stdout."""
    empty = tmp_path / "empty-bin"
    empty.mkdir()
    absent = _run_mode_check(empty, tmp_path / "none.json")
    assert absent.returncode == 0, absent.stdout + absent.stderr
    assert absent.stdout == "", f"the no-claude branch must stay silent, printed {absent.stdout!r}"


@pytest.mark.skipif(sys.platform == "win32", reason="the stub claude is a shebang script")
@pytest.mark.parametrize(
    ("version", "pinned", "expected_rc", "needle"),
    (
        ("2.1.276", True, 1, "predates the built-in agents-md mod"),
        ("2.1.300", False, 1, "pins instructionFiles=default"),
        ("2.1.300", True, 0, "ok -- Claude Code 2.1.300 with instructionFiles=claude-md-and-agents-md"),
    ),
    ids=("old-runtime-warns", "unpinned-mode-warns", "pinned-current-ok"),
)
def test_runtime_mode_check_branches_with_a_stub_claude(
    tmp_path: Path, version: str, pinned: bool, expected_rc: int, needle: str
) -> None:
    """Story 23.2 (CAP-29): both warn branches and the ok branch, end to end."""
    bin_dir = tmp_path / "bin"
    _stub_claude(bin_dir, version)
    settings = tmp_path / "settings.json"
    settings.write_text(json.dumps(_PINNED_SETTINGS if pinned else {}), encoding="utf-8")
    run = _run_mode_check(bin_dir, settings)
    assert run.returncode == expected_rc, run.stdout + run.stderr
    assert needle in run.stdout, run.stdout


def test_runtime_mode_check_could_not_run_on_a_missing_claude_path(tmp_path: Path) -> None:
    """An explicit ``--claude`` that does not exist is the could-not-run branch (exit 2)."""
    run = _run_mode_check(tmp_path, tmp_path / "none.json", "--claude", str(tmp_path / "no-such-claude"))
    assert run.returncode == 2 and "could-not-run" in run.stdout, run.stdout + run.stderr


# --- Story 20.1 (SCRIBE-CAP-30): the managed block carries no aspiration ---
#
# Two `TODO:` lines stood inside AGENTS.md's bmad:context block from 2026-09-04 to
# 2026-09-20 with no Story behind them, so nothing ever scheduled them -- exactly the
# "aspirational state" bmad-project-context's own best-practices exclude. The block
# states present truth; an intent that has no Story goes to a Dream entry instead.
# Scope is the text BETWEEN the markers only.

_ASPIRATION = re.compile(r"\bTODO\b\s*:|\bFIXME\b\s*:|\bnot (?:yet )?landed\b", re.I)


def _managed_block(text: str) -> str:
    start = text.index("<!-- bmad:context -->")
    end = text.index("<!-- /bmad:context -->")
    return text[start:end]


def _aspiration_lines(text: str) -> list[str]:
    return [line.strip() for line in _managed_block(text).splitlines() if _ASPIRATION.search(line)]


def test_managed_block_carries_no_todo_or_not_yet_landed_line() -> None:
    hits = _aspiration_lines(_agents_md().read_text(encoding="utf-8"))
    assert not hits, (
        "AGENTS.md's bmad:context block states present truth; a decision without a Story is a "
        "Dream entry, never a TODO line every session pays for (spec-pyforge-scribe CAP-30):\n  " + "\n  ".join(hits)
    )


def test_aspiration_guard_reads_only_between_the_markers() -> None:
    planted = (
        "# x\n<!-- bmad:context -->\n## Policy\n- Do the thing. TODO: wire the hook later.\n"
        "- Fine line.\n<!-- /bmad:context -->\n\nTODO: text outside the block is not in scope.\n"
    )
    assert _aspiration_lines(planted) == ["- Do the thing. TODO: wire the hook later."]
    clean = planted.replace(" TODO: wire the hook later.", "")
    assert _aspiration_lines(clean) == []


@pytest.mark.parametrize(
    "line",
    (
        "- The hook. FIXME: wire it later.",
        "- The relay is not yet landed.",
        "- The relay is not landed.",
    ),
    ids=("fixme", "not-yet-landed", "not-landed"),
)
def test_aspiration_guard_reports_every_branch_inside_and_ignores_it_outside(line: str) -> None:
    """Story 23.2 (CAP-30): each regex branch has a planted case, so dropping one reds."""
    inside = f"# x\n<!-- bmad:context -->\n## Policy\n{line}\n- Fine line.\n<!-- /bmad:context -->\n"
    assert _aspiration_lines(inside) == [line]
    outside = f"# x\n<!-- bmad:context -->\n## Policy\n- Fine line.\n<!-- /bmad:context -->\n\n{line}\n"
    assert _aspiration_lines(outside) == []


# --- Story 23.2 (SCRIBE-CAP-32): the managed block types no derived count ---
#
# The estate catalog (docs/reference/bmad-estate-llms-full.md) derives the suite-member and
# skill-family counts; a count typed into the bmad:context block ("13 members", "16 skf ones")
# goes stale on the next roster move. The block points at the catalog instead.

_TYPED_COUNT = re.compile(
    r"\b\d+\s+(?:(?:active|adopted|installed|bmad-suite|suite|bmad|skf)\s+)*"
    r"(?:members?|ones|skills?|skill[- ]famil(?:y|ies))\b",
    re.I,
)


def _typed_counts(text: str) -> list[str]:
    return [line.strip() for line in _managed_block(text).splitlines() if _TYPED_COUNT.search(line)]


def test_managed_block_types_no_suite_member_or_skill_family_count() -> None:
    hits = _typed_counts(_agents_md().read_text(encoding="utf-8"))
    assert not hits, (
        "AGENTS.md's bmad:context block types a count the estate catalog derives; point at "
        "docs/reference/bmad-estate-llms-full.md instead (spec-pyforge-scribe CAP-32):\n  " + "\n  ".join(hits)
    )


@pytest.mark.parametrize(
    "line",
    (
        "- bmad-suite member wiring (which of the 13 members is adopted, its wielding station).",
        "- It removes every skill dir, not the 16 skf ones.",
    ),
    ids=("13-members", "16-skf-ones"),
)
def test_typed_count_guard_reports_a_planted_count_inside_the_block(line: str) -> None:
    inside = f"# x\n<!-- bmad:context -->\n## Where things are\n{line}\n<!-- /bmad:context -->\n"
    assert _typed_counts(inside) == [line]
    outside = f"# x\n<!-- bmad:context -->\n## Where things are\n<!-- /bmad:context -->\n\n{line}\n"
    assert _typed_counts(outside) == []


# --- Story 23.2 (SCRIBE-CAP-27): the 2026-09-26 end state holds ---
#
# The SKF managed block lives in AGENTS.md only (scribe Story 23.1): CLAUDE.md carries none,
# skf exports to `other` only, and AGENTS.md says which runners carry governance-currency.
# Skill Forge's own default is `claude-code`, which would put the block back into CLAUDE.md; the
# pin is `[modules.skf]` `ides` of _bmad/custom/config.toml (steward Story 173.1), and this test
# reds a change of it. That AGENTS.md carries the block is mason's assert
# (tests/meta/test_persona_consults_cfe.py), not repeated here.


def _skf_config() -> Path:
    return _repo_root() / "_bmad" / "custom" / "config.toml"


def _governance_currency_bullet(agents_text: str) -> str:
    """The Pre-PR item 10 bullet that says where governance-currency runs, continuation lines joined."""
    lines = agents_text.splitlines()
    for i, line in enumerate(lines):
        if line.lstrip().startswith("- `governance-currency` reds"):
            indent = len(line) - len(line.lstrip())
            out = [line.strip()]
            for nxt in lines[i + 1 :]:
                stripped = nxt.lstrip()
                if not stripped or len(nxt) - len(stripped) <= indent or stripped.startswith("- "):
                    break
                out.append(stripped)
            return " ".join(out)
    return ""


def _skf_end_state_breaks(claude_md: str, skf_ides: object, agents_md: str) -> list[str]:
    breaks = []
    if "<!-- SKF:BEGIN" in claude_md:
        breaks.append("CLAUDE.md carries an SKF managed block (<!-- SKF:BEGIN); it lives in AGENTS.md only")
    if skf_ides != ["other"]:
        breaks.append(
            f"_bmad/custom/config.toml [modules.skf] ides is {skf_ides!r}, not ['other']; claude-code puts the block "
            "in CLAUDE.md"
        )
    bullet = _governance_currency_bullet(agents_md)
    for runner in ("`detectors-ci`", "`pr-preflight`"):
        if runner not in bullet:
            breaks.append(f"AGENTS.md's governance-currency line (Pre-PR item 10) does not name {runner} as a runner")
    return breaks


def _live_skf_end_state() -> tuple[str, object, str]:
    modules = tomllib.loads(_skf_config().read_text(encoding="utf-8"))["modules"]
    ides = modules.get("skf", {}).get("ides")
    return (_repo_root() / "CLAUDE.md").read_text(encoding="utf-8"), ides, _agents_md().read_text(encoding="utf-8")


def test_the_2026_09_26_skf_end_state_holds() -> None:
    breaks = _skf_end_state_breaks(*_live_skf_end_state())
    assert not breaks, "CAP-27's 2026-09-26 end state regressed:\n  " + "\n  ".join(breaks)


@pytest.mark.parametrize(
    ("mutate", "clause"),
    (
        (lambda c, i, a: (c + "\n<!-- SKF:BEGIN updated:2026-11-01 -->\n<!-- SKF:END -->\n", i, a), "CLAUDE.md"),
        (lambda c, i, a: (c, ["other", "claude-code"], a), "ides"),
        (lambda c, i, a: (c, i, a.replace("so `detectors-ci` and", "so")), "`detectors-ci`"),
        (lambda c, i, a: (c, i, a.replace("and a full-scope `pr-preflight` run", "runs")), "`pr-preflight`"),
    ),
    ids=("claude-md-skf-block", "ides-claude-code", "drops-detectors-ci", "drops-pr-preflight"),
)
def test_skf_end_state_guard_names_each_broken_clause(mutate, clause: str) -> None:
    """AC9 mutation: break one clause on the live inputs; exactly that clause is reported."""
    live = _live_skf_end_state()
    mutated = mutate(*live)
    assert mutated != live, "the mutation did not change its input; the planted text drifted"
    breaks = _skf_end_state_breaks(*mutated)
    assert len(breaks) == 1 and clause in breaks[0], breaks


#: Story 42.4 (CAP-27 amended 2026-11-29, ruling D12): the legacy instruction files that contradicted AGENTS.md, and
#: the export debris, are retired. `.windsurfrules` said to read CLAUDE.md first and `.junie/guidelines.md` pointed at a
#: missing file; `.cursor/pyforge-fleet-drain/` and the SKF export results are per-run output.
RETIRED_PATHS = (".windsurfrules", ".junie", ".cursor/pyforge-fleet-drain", ".claude/skills/export-skill-result")
#: `.cursorrules` stays as a pointer: at most this many lines, naming AGENTS.md and nothing else of the contract.
CURSORRULES_MAX_LINES = 8


def _tracked(prefix: str) -> list[str]:
    import subprocess  # noqa: PLC0415 -- only the retirement checks read the index

    done = subprocess.run(
        ["git", "ls-files", "--", f"{prefix}*"], cwd=_repo_root(), capture_output=True, text=True, check=True
    )
    return done.stdout.split()


@pytest.mark.parametrize("prefix", RETIRED_PATHS)
def test_retired_legacy_instruction_files_and_export_debris_are_not_tracked(prefix: str) -> None:
    assert _tracked(prefix) == [], f"{prefix} is retired (Story 42.4) and still tracked"


def test_cursorrules_is_a_pointer_of_a_few_lines_to_agents_md() -> None:
    text = (_repo_root() / ".cursorrules").read_text(encoding="utf-8")

    assert "AGENTS.md" in text
    assert len(text.splitlines()) <= CURSORRULES_MAX_LINES, text
    assert "CLAUDE.md" not in text, ".cursorrules names AGENTS.md only"


#: Story 42.3 (CAP-27 amended 2026-11-29: the first 16 KiB holds the non-negotiable rules; ruling D6): Devin reads the
#: first 16 KiB of AGENTS.md, Antigravity 24,000 bytes and Codex 32 KiB, so the rules every harness must not lose sit
#: inside the smallest of those cuts.
FIRST_READ_BYTES = 16 * 1024
FIRST_READ_CLAUSES = (
    "## Policy",
    "## Dream-first workflow",
    "green required CI checks",
    "PYFORGE_PREFLIGHT=off|touched|full",
)


def first_read_gaps(raw: bytes) -> list[str]:
    """The clauses missing from the first ``FIRST_READ_BYTES`` bytes of an AGENTS.md text."""
    head = raw[:FIRST_READ_BYTES].decode("utf-8", "ignore")
    return [clause for clause in FIRST_READ_CLAUSES if clause not in head]


def test_agents_md_first_16_kib_holds_policy_dream_first_and_the_merge_bar() -> None:
    gaps = first_read_gaps(_agents_md().read_bytes())

    assert gaps == [], f"AGENTS.md's first {FIRST_READ_BYTES} bytes lack: {gaps}"


@pytest.mark.parametrize("clause", FIRST_READ_CLAUSES)
def test_first_read_guard_names_each_clause_pushed_past_the_cut(clause: str) -> None:
    """Mutation: move one clause past the cut; exactly that clause is reported.

    Story 43.1 (review B9): the root now fits inside the first 16 KiB, so the end of the file is no longer past the
    cut. The clause is removed, ``FIRST_READ_BYTES`` bytes of filler are appended, then the clause, so it sits past
    the cut whatever the file's size."""
    text = _agents_md().read_text(encoding="utf-8")
    assert clause in text, f"{clause!r} must appear in AGENTS.md"
    mutated = (text.replace(clause, "") + "\n" + "x" * FIRST_READ_BYTES + "\n" + clause + "\n").encode("utf-8")

    assert first_read_gaps(mutated) == [clause]


# ---------------------------------------------------------------- Story 43.2: the invariants card
# Story 43.2 (SCRIBE-CAP-27 as amended 2026-11-30 under rulings D42 and D47; rulings D6, D31, D37):
# one invariants card of at most 2,048 bytes, re-read after compaction. Claude Code prints it from a
# `SessionStart` hook matched on `compact` (documented, and observed once before `done`); Cursor and Antigravity
# carry it as always-on rules, unverified after compaction. The card is the one per-tool restatement scribe's
# Constraint *Managed block and per-tool files* allows (the D42 memlog decision): it adds no rule of its own, and
# CARD_ANCHORS maps each clause to the AGENTS.md section that states it.

INVARIANTS_CARD = ".agents/rules/invariants-card.md"
CURSOR_INVARIANTS_RULE = ".cursor/rules/invariants-card.mdc"
CARD_MAX_BYTES = 2048
CARD_HOOK_COMMAND = 'cat "$CLAUDE_PROJECT_DIR"/.agents/rules/invariants-card.md'
_CARD_MISSING = f"the invariants card {INVARIANTS_CARD} is missing"
_FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)
_CARD_ITEM = re.compile(r"^\d+\. (.+)$", re.M)

#: One row per card clause (the text between `; ` separators of an item, its closing full stop dropped), keyed by
#: the clause verbatim: a reworded clause has no row until it is re-anchored (re-review M2). Each row names the
#: AGENTS.md H2 (matched by normalised prefix) and a phrase that section carries once whitespace collapses.
CARD_ANCHORS: dict[str, tuple[tuple[str, str], ...]] = {
    "No code without a Dream entry, its Spec and a numbered Story": (
        ("Dream-first workflow", "No work without a Dream + Spec"),
        ("Dream-first workflow", "Spec → Story before code"),
    ),
    "a standalone `recipes/` change is the one carve-out": (
        ("Behavioural guidelines", "a standalone `recipes/` change is the one carve-out"),
    ),
    "Work in your own worktree and land through a PR": (
        ("Trunk, worktrees, PRs", "works in its own worktree and lands through a PR"),
    ),
    "never commit on the shared checkout": (("Trunk, worktrees, PRs", "Never commit on the shared checkout"),),
    "Write the test first and run it red before the fix": (("Behavioural guidelines", "shown red first"),),
    "a test that passes with its fix reverted proves nothing": (
        ("Behavioural guidelines", "fails with its fix reverted"),
    ),
    "Read every verdict from its exit code, never through a pipe": (
        ("Pre-PR Pre-flight Checklist", "every verdict from the exit code"),
        ("Pre-PR Pre-flight Checklist", "never through a pipe"),
    ),
    "Close a row only on file:line evidence read in this session": (
        ("Behavioural guidelines", "file:line evidence read in this session"),
    ),
    "your own earlier claim is not evidence": (("Behavioural guidelines", "your own earlier claim is not evidence"),),
    "The merge bar is green required CI checks": (("Pre-PR Pre-flight Checklist", "green required CI checks"),),
    "the local preflight switch is `PYFORGE_PREFLIGHT=off|touched|full`": (
        ("Pre-PR Pre-flight Checklist", "PYFORGE_PREFLIGHT=off|touched|full"),
    ),
    "each gate sits behind a binary on/off switch read from `main`": (
        ("Pre-PR Pre-flight Checklist", "Each gate sits behind a binary on/off switch read from `main`"),
    ),
    "Run a station's two suites in its own env (`-e pyforge-<station>`)": (
        ("Pre-PR Pre-flight Checklist", "Run both halves of the station's suite"),
        ("Pre-PR Pre-flight Checklist", "-e pyforge-<station>"),
    ),
    "put `TMPDIR` on disk (`~/.cache/pyforge-preflight-tmp`) before a full preflight": (
        ("Pre-PR Pre-flight Checklist", "~/.cache/pyforge-preflight-tmp"),
    ),
    # Story 44.5 (SCRIBE-CAP-27; operator ruling 2026-12-06 (n)): item 8 states the v7 hand-edit rule, which the Policy
    # line carries once the `bmad:context` block is refreshed through `bmad-project-context`.
    "Never hand-edit a container ticket's requirement or invariant lines or the `bmad:context` block": (
        ("Policy", "Never hand-edit a container ticket's requirement or invariant lines"),
        ("Pre-PR Pre-flight Checklist", "refresh it with the skill, never by hand"),
    ),
    "change a ticket's lines through `bmad-agent-po`, which records the decision in its `.memlog.md` first": (
        ("Policy", "through `bmad-agent-po`, which records the decision in the ticket's `.memlog.md` first"),
    ),
    "Review in a session other than the one that implemented": (
        ("Behavioural guidelines", "never run as one persona in one session"),
    ),
    "a failed review sends the story back": (("Behavioural guidelines", "a failed review sends the story back"),),
    "No `Co-Authored-By` line and no AI attribution in a commit": (
        ("Policy", "no `Co-Authored-By` line and no AI attribution"),
    ),
    "No feedstock, staged-recipes or upstream PR without an explicit ask": (
        ("Policy", "feedstock, staged-recipes or upstream PR without an explicit ask"),
    ),
    "no ledger `blocked` key flip without the operator": (("Policy", "Never flip a ledger `blocked` key"),),
    "Before the session ends, `scribe capture` each decision made": (
        ("Team memory", "The session-close ritual, in every harness, is `scribe capture`"),
    ),
    "decision-grade facts only, no secrets": (("Team memory", "no secrets, decision-grade facts only"),),
}


def _card_text() -> str:
    path = _repo_root() / INVARIANTS_CARD
    if not path.is_file():
        raise AssertionError(_CARD_MISSING)
    return path.read_text(encoding="utf-8")


def _frontmatter(text: str) -> tuple[dict[str, str], str] | None:
    """The `key: value` frontmatter of a rule file and the body after it; None when it opens with none."""
    match = _FRONTMATTER.match(text)
    if match is None:
        return None
    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        key, sep, value = line.partition(":")
        if not sep or not key.strip():
            return None
        fields[key.strip()] = value.strip()
    return fields, text[match.end() :]


def _card_breaks(card: str) -> list[str]:
    """The card's size and frontmatter: Antigravity silently discards a rule whose frontmatter is missing."""
    breaks: list[str] = []
    size = len(card.encode("utf-8"))
    if size > CARD_MAX_BYTES:
        breaks.append(f"the invariants card is {size} bytes, past {CARD_MAX_BYTES}; cut a line")
    parsed = _frontmatter(card)
    if parsed is None:
        return [*breaks, "the invariants card has no frontmatter; Antigravity discards such a rule silently"]
    fields, _ = parsed
    if fields.get("trigger") != "always_on":
        breaks.append(f"the invariants card's trigger is {fields.get('trigger')!r}, not 'always_on'")
    if not fields.get("description"):
        breaks.append("the invariants card's frontmatter has no description")
    return breaks


def _cursor_rule_breaks(card: str, rule: str) -> list[str]:
    """The Cursor rule is the card's body byte for byte under `alwaysApply: true`."""
    parsed = _frontmatter(rule)
    if parsed is None:
        return [f"{CURSOR_INVARIANTS_RULE} has no frontmatter; run scripts/harness_projection.py --write"]
    fields, body = parsed
    breaks: list[str] = []
    if fields.get("alwaysApply") != "true":
        breaks.append(f"{CURSOR_INVARIANTS_RULE} does not set alwaysApply: true")
    card_parsed = _frontmatter(card)
    if card_parsed is None or body != card_parsed[1]:
        breaks.append(
            f"{CURSOR_INVARIANTS_RULE}'s body differs from the card; run scripts/harness_projection.py --write"
        )
    return breaks


def _compact_hook_breaks(settings: dict[str, object], root: Path, card: str) -> list[str]:
    """A `SessionStart` entry matched on `compact` whose command prints the card and exits 0."""
    hooks = settings.get("hooks")
    entries = hooks.get("SessionStart", []) if isinstance(hooks, dict) else []
    commands = [
        hook["command"]
        for entry in entries
        if isinstance(entry, dict) and entry.get("matcher") == "compact"
        for hook in entry.get("hooks", [])
        if isinstance(hook, dict) and hook.get("type") == "command" and isinstance(hook.get("command"), str)
    ]
    if not commands:
        return [".claude/settings.json has no SessionStart hook with matcher 'compact'"]
    env = {**os.environ, "CLAUDE_PROJECT_DIR": str(root)}
    for command in commands:
        run = subprocess.run(["sh", "-c", command], capture_output=True, text=True, env=env, check=False)
        if run.returncode == 0 and run.stdout == card:
            return []
    return [f"no SessionStart 'compact' hook prints the invariants card and exits 0 (commands: {commands})"]


def _card_clauses(card: str) -> list[str]:
    return [clause.rstrip(".") for item in _CARD_ITEM.findall(card) for clause in item.split("; ")]


def _agents_sections(agents_text: str) -> dict[str, str]:
    """Each AGENTS.md H2 and its section's text, whitespace collapsed to one space."""
    parts = re.split(r"^## +", agents_text, flags=re.M)
    sections: dict[str, str] = {}
    for part in parts[1:]:
        heading, _, body = part.partition("\n")
        sections[heading.strip()] = " ".join(body.split())
    return sections


def _anchor_breaks(card: str, agents_text: str, anchors: dict[str, tuple[tuple[str, str], ...]]) -> list[str]:
    """A card clause with no row, a row whose H2 is not one AGENTS.md section, a phrase its section lacks."""
    sections = _agents_sections(agents_text)
    breaks: list[str] = []
    for clause in _card_clauses(card):
        if clause not in anchors:
            breaks.append(f"card clause {clause!r} has no CARD_ANCHORS row; anchor it in AGENTS.md or cut it")
            continue
        for heading, phrase in anchors[clause]:
            hits = [h for h in sections if _normalise_heading(h).startswith(_normalise_heading(heading))]
            if len(hits) != 1:
                breaks.append(f"card clause {clause!r}: AGENTS.md H2 {heading!r} matches {hits}, not one section")
            elif " ".join(phrase.split()) not in sections[hits[0]]:
                breaks.append(f"card clause {clause!r}: AGENTS.md § {hits[0]!r} no longer carries {phrase!r}")
    return breaks


def _agents_md_card_line_breaks(agents_text: str) -> list[str]:
    outside = agents_text.replace(_managed_block(agents_text), "")
    if INVARIANTS_CARD not in outside:
        return [f"AGENTS.md no longer names the invariants card {INVARIANTS_CARD} outside the bmad:context block"]
    return []


def test_invariants_card_fits_with_always_on_frontmatter() -> None:
    breaks = _card_breaks(_card_text())
    assert not breaks, "; ".join(breaks)


@pytest.mark.parametrize(
    ("mutation", "expected"),
    [
        (lambda card: card + "x" * CARD_MAX_BYTES, "past 2048"),
        (lambda card: card.split("---\n", 2)[2], "no frontmatter"),
        (lambda card: card.replace("trigger: always_on", "trigger: manual"), "not 'always_on'"),
        (lambda card: re.sub(r"^description:.*\n", "", card, flags=re.M), "no description"),
    ],
    ids=["oversized", "no-frontmatter", "wrong-trigger", "no-description"],
)
def test_card_check_reds_each_planted_break(mutation: Callable[[str], str], expected: str) -> None:
    card = _card_text()
    assert _card_breaks(card) == []
    assert any(expected in b for b in _card_breaks(mutation(card))), _card_breaks(mutation(card))


def test_cursor_invariants_rule_is_the_card_with_always_apply() -> None:
    card = _card_text()
    rule = _repo_root() / CURSOR_INVARIANTS_RULE
    assert rule.is_file(), f"{CURSOR_INVARIANTS_RULE} is missing; run scripts/harness_projection.py --write"
    breaks = _cursor_rule_breaks(card, rule.read_text(encoding="utf-8"))
    assert not breaks, "; ".join(breaks)


@pytest.mark.parametrize(
    ("mutation", "expected"),
    [
        (lambda rule: rule.replace("alwaysApply: true", "alwaysApply: false"), "alwaysApply: true"),
        (lambda rule: rule + "13. A rule the card lacks.\n", "body differs"),
        (lambda rule: rule.split("---\n", 2)[2], "no frontmatter"),
    ],
    ids=["always-apply-off", "body-drift", "no-frontmatter"],
)
def test_cursor_rule_check_reds_each_planted_break(mutation: Callable[[str], str], expected: str) -> None:
    card = _card_text()
    rule = (_repo_root() / CURSOR_INVARIANTS_RULE).read_text(encoding="utf-8")
    assert _cursor_rule_breaks(card, rule) == []
    assert any(expected in b for b in _cursor_rule_breaks(card, mutation(rule)))


@pytest.mark.skipif(sys.platform == "win32", reason="the hook command runs under sh")
def test_claude_compact_hook_prints_the_invariants_card() -> None:
    card = _card_text()
    settings = json.loads((_repo_root() / ".claude" / "settings.json").read_text(encoding="utf-8"))
    breaks = _compact_hook_breaks(settings, _repo_root(), card)
    assert not breaks, "; ".join(breaks)


@pytest.mark.skipif(sys.platform == "win32", reason="the hook command runs under sh")
@pytest.mark.parametrize(
    ("command", "matcher", "expected"),
    [
        (CARD_HOOK_COMMAND, "startup", "no SessionStart hook"),
        ("echo not the card", "compact", "prints the invariants card"),
        (f"{CARD_HOOK_COMMAND}; false", "compact", "exits 0"),
    ],
    ids=["no-compact-matcher", "wrong-output", "non-zero-exit"],
)
def test_compact_hook_check_reds_each_planted_break(tmp_path: Path, command: str, matcher: str, expected: str) -> None:
    card = _card_text()
    (tmp_path / ".agents" / "rules").mkdir(parents=True)
    (tmp_path / INVARIANTS_CARD).write_text(card, encoding="utf-8")

    def settings(matcher: str, command: str) -> dict[str, object]:
        return {"hooks": {"SessionStart": [{"matcher": matcher, "hooks": [{"type": "command", "command": command}]}]}}

    assert _compact_hook_breaks(settings("compact", CARD_HOOK_COMMAND), tmp_path, card) == []
    bad = settings(matcher, command)
    assert any(expected in b for b in _compact_hook_breaks(bad, tmp_path, card))


def test_invariants_card_repeats_no_agents_md_heading() -> None:
    dup = _duplicate_h2(_agents_md().read_text(encoding="utf-8"), _card_text())
    assert not dup, f"{INVARIANTS_CARD} repeats AGENTS.md section(s) {dup}; the card restates rules, never sections"


def test_card_heading_guard_reports_a_planted_agents_md_heading() -> None:
    agents = _agents_md().read_text(encoding="utf-8")
    assert _duplicate_h2(agents, _card_text() + "\n## Policy\n") == ["policy"]


def test_every_invariants_card_clause_maps_to_an_agents_md_anchor() -> None:
    breaks = _anchor_breaks(_card_text(), _agents_md().read_text(encoding="utf-8"), CARD_ANCHORS)
    assert not breaks, "\n".join(breaks)


def test_anchor_check_reds_an_unanchored_clause_and_a_dropped_phrase() -> None:
    card, agents = _card_text(), _agents_md().read_text(encoding="utf-8")
    assert _anchor_breaks(card, agents, CARD_ANCHORS) == []
    planted = card.replace("never through a pipe.", "never through a pipe; trust a green CI tick.")
    assert any(
        "'trust a green CI tick' has no CARD_ANCHORS row" in b for b in _anchor_breaks(planted, agents, CARD_ANCHORS)
    )
    dropped = agents.replace("fails with its fix reverted", "fails without its fix")
    assert any(
        "no longer carries 'fails with its fix reverted'" in b for b in _anchor_breaks(card, dropped, CARD_ANCHORS)
    )


def test_agents_md_names_the_invariants_card() -> None:
    breaks = _agents_md_card_line_breaks(_agents_md().read_text(encoding="utf-8"))
    assert not breaks, "; ".join(breaks)


def test_card_line_check_reds_when_agents_md_drops_the_line() -> None:
    agents = _agents_md().read_text(encoding="utf-8")
    assert _agents_md_card_line_breaks(agents) == []
    dropped = "\n".join(line for line in agents.splitlines() if INVARIANTS_CARD not in line)
    assert _agents_md_card_line_breaks(dropped) != []


# ---------------------------------------------------------------- Story 43.1: the root fits every harness's window
# Story 43.1 (SCRIBE-CAP-27 and SCRIBE-CAP-29 as amended 2026-11-30; rulings D6, D32, D48 worded by D52): the
# root AGENTS.md is at most 16,384 bytes and under 200 lines (D6; Devin reads 16 KiB, Antigravity 24,000 bytes, Codex
# 32 KiB), and what left it is read on trigger from one page, behind one pointer row beside the nine kept rows.
D6_MAX_BYTES = 16384
D6_MAX_LINES = 199
ON_TRIGGER_PAGE = "docs/reference/agents-md-on-trigger.md"
_ON_TRIGGER_MISSING = f"{ON_TRIGGER_PAGE} is missing"


def d6_breaks(raw: bytes) -> list[str]:
    """The D6 limits an AGENTS.md text passes: ``bytes`` past 16,384, ``lines`` past 199."""
    return [
        name for name, over in (("bytes", len(raw) > D6_MAX_BYTES), ("lines", raw.count(b"\n") > D6_MAX_LINES)) if over
    ]


def test_agents_md_root_fits_the_d6_cap() -> None:
    raw = _agents_md().read_bytes()
    assert d6_breaks(raw) == [], (
        f"AGENTS.md is {len(raw)} bytes and {raw.count(b'\n')} lines; "
        "ruling D6 caps the root at 16384 bytes and 199 lines"
    )


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        (b"x" * D6_MAX_BYTES, []),
        (b"x" * (D6_MAX_BYTES + 1), ["bytes"]),
        (b"\n" * D6_MAX_LINES, []),
        (b"\n" * (D6_MAX_LINES + 1), ["lines"]),
        (b"x\n" * (D6_MAX_BYTES // 2 + 1), ["bytes", "lines"]),
    ],
)
def test_d6_guard_names_each_broken_limit(raw: bytes, expected: list[str]) -> None:
    assert d6_breaks(raw) == expected


#: Story 44.5 (SCRIBE-CAP-27; operator rulings 2026-12-07 (bd), 'One real tree for everything', and the move's removal
#: of the v6 planning skills): the two kept `When` cells reworded once each, old text -> new text. A kept cell counts as
#: kept when the root carries it unchanged or as recorded here; any other wording is a dropped row.
KEPT_WHEN_REWORDINGS: dict[str, str] = {
    "Adding a script under `.claude/skills/conda-forge-expert/scripts/` (the three-place rule: script, CLI wrapper, "
    "pixi task + meta-test entry)": "Adding a script under `.agents/skills/conda-forge-expert/scripts/` (the three-place "
    "rule: script, CLI wrapper, pixi task + meta-test entry)",
    "Scoping or planning a conda-forge story (`bmad-prd`, `bmad-create-epics-and-stories`, persona planning)": (
        "Scoping or planning a conda-forge story (`bmad-agent-po`, persona planning)"
    ),
}


def _when(row: str) -> str:
    return row.split("|")[1].strip()


def _table_rows(section: str) -> list[str]:
    """A section's table data rows: every ``|`` line after the header and its separator."""
    return [line for line in section.splitlines() if line.startswith("|")][2:]


def _section(text: str, heading: str) -> str | None:
    marker = f"\n## {heading}\n"
    if marker not in f"\n{text}":
        return None
    return f"\n{text}".split(marker, 1)[1].split("\n## ", 1)[0].split("<!-- SKF:BEGIN", 1)[0]


def on_trigger_breaks(agents_text: str, kept_when: list[str], page_text: str | None) -> list[str]:
    """Every way the root's Read-on-trigger table and the on-trigger page's index miss ruling D48's shape."""
    if page_text is None:
        return [_ON_TRIGGER_MISSING]
    problems: list[str] = []
    rows = _table_rows(_section(agents_text, "Read on trigger") or "")
    pointers = [row for row in rows if ON_TRIGGER_PAGE in row]
    if len(rows) != len(kept_when) + 1:
        problems.append(f"the Read-on-trigger table has {len(rows)} rows, not {len(kept_when)} kept plus one pointer")
    if len(pointers) != 1:
        problems.append(f"{len(pointers)} Read-on-trigger rows name {ON_TRIGGER_PAGE}, not exactly one")
    have = [_when(row) for row in rows if row not in pointers]
    problems += [
        f"kept row dropped or reworded: {cell}"
        for cell in kept_when
        if cell not in have and KEPT_WHEN_REWORDINGS.get(cell) not in have
    ]
    index = _section(page_text, "Index")
    if index is None:
        return [*problems, f"{ON_TRIGGER_PAGE} has no `## Index`"]
    for heading in re.findall(r"^## (.+)$", page_text, re.M):
        if heading != "Index" and heading.strip() not in index:
            problems.append(f"index has no row for § {heading.strip()}")
    pitfalls = _section(page_text, "Known pitfalls") or ""
    for heading in re.findall(r"^### (.+)$", pitfalls, re.M):
        if heading.strip() not in index:
            problems.append(f"index has no row for the pitfall {heading.strip()}")
    # Story 44.6 (SCRIBE-CAP-27): the other direction -- each index row names a section or a pitfall the page holds.
    sections = {h.strip() for h in re.findall(r"^## (.+)$", page_text, re.M)}
    pitfall_names = {h.strip() for h in re.findall(r"^### (.+)$", pitfalls, re.M)}
    for row in _table_rows(index):
        target = row.split("|")[2].strip().removeprefix("§ ").strip() if row.count("|") >= 3 else ""
        if target.startswith(_PITFALL_CELL):
            name = target.removeprefix(_PITFALL_CELL).strip()
            if name not in pitfall_names:
                problems.append(f"index row names the pitfall {name}, which the page does not hold")
        elif target not in sections:
            problems.append(f"index row names § {target}, which the page does not hold")
    return problems


_PITFALL_CELL = "Known pitfalls, "


ORIGIN_MAIN = "refs/remotes/origin/main"


def _kept_when_cells() -> list[str]:
    """The nine ``When`` cells of the root's Read-on-trigger table at the branch's merge-base with ``origin/main``.

    ``origin/main`` is read by its full refname, so a stray local branch of that name never stands in for it (marshal
    Story 62.1). A checkout without it skips loudly, as the testing kit's branch-diff guards do: CI checks a pull
    request out as its merge commit at depth 2, with no ``origin/main`` ref, and the local full preflight runs this."""
    root = _repo_root()
    have = subprocess.run(
        ["git", "-C", str(root), "rev-parse", "--verify", "--quiet", f"{ORIGIN_MAIN}^{{commit}}"],
        capture_output=True,
        text=True,
    )
    if have.returncode != 0:
        pytest.skip(f"{ORIGIN_MAIN} is not in this checkout; the kept rows are read at its merge-base with HEAD")
    base = subprocess.run(
        ["git", "-C", str(root), "merge-base", ORIGIN_MAIN, "HEAD"], capture_output=True, text=True, check=True
    ).stdout.strip()
    text = subprocess.run(
        ["git", "-C", str(root), "show", f"{base}:AGENTS.md"], capture_output=True, text=True, check=True
    ).stdout
    return [_when(row) for row in _table_rows(_section(text, "Read on trigger") or "") if ON_TRIGGER_PAGE not in row]


def test_agents_md_points_once_at_the_on_trigger_index() -> None:
    page = _repo_root() / ON_TRIGGER_PAGE
    page_text = page.read_text(encoding="utf-8") if page.is_file() else None
    kept = _kept_when_cells()
    assert len(kept) == 9, f"the merge-base's Read-on-trigger table holds {len(kept)} rows, not nine"
    problems = on_trigger_breaks(_agents_md().read_text(encoding="utf-8"), kept, page_text)
    assert problems == [], "\n".join(problems)


_ROT = (
    "## Read on trigger\n\nintro\n\n| When | Read |\n|---|---|\n| a | x |\n| b | y |\n"
    f"| index | `{ON_TRIGGER_PAGE}` |\n\n## Next\n"
)
_PAGE = (
    "## Index\n\n| When | Read |\n|---|---|\n| t | § S |\n| k | § Known pitfalls |\n| p | § Known pitfalls, Pit one |\n\n"
    "## S\n\nx\n\n## Known pitfalls\n\n### Pit one\n\nx\n"
)


@pytest.mark.parametrize(
    ("agents", "page", "expected"),
    [
        (_ROT, _PAGE, []),
        (_ROT, None, [_ON_TRIGGER_MISSING]),
        (
            _ROT.replace("| b | y |\n", ""),
            _PAGE,
            ["the Read-on-trigger table has 2 rows, not 2 kept plus one pointer", "kept row dropped or reworded: b"],
        ),
        (_ROT.replace("| b | y |", "| b, reworded | y |"), _PAGE, ["kept row dropped or reworded: b"]),
        (
            _ROT.replace("| a | x |", f"| a | `{ON_TRIGGER_PAGE}` too |"),
            _PAGE,
            [f"2 Read-on-trigger rows name {ON_TRIGGER_PAGE}, not exactly one", "kept row dropped or reworded: a"],
        ),
        (_ROT, _PAGE.replace("| t | § S |\n", ""), ["index has no row for § S"]),
        (_ROT, _PAGE.replace("| p | § Known pitfalls, Pit one |\n", ""), ["index has no row for the pitfall Pit one"]),
        # Story 44.6 (SCRIBE-CAP-27): an index row that names a section or a pitfall the page does not hold.
        (
            _ROT,
            _PAGE.replace("| t | § S |\n", "| t | § S |\n| g | § Gone |\n"),
            ["index row names § Gone, which the page does not hold"],
        ),
        (
            _ROT,
            _PAGE.replace(
                "| p | § Known pitfalls, Pit one |\n",
                "| p | § Known pitfalls, Pit one |\n| q | § Known pitfalls, Pit two |\n",
            ),
            ["index row names the pitfall Pit two, which the page does not hold"],
        ),
        (
            _ROT,
            _PAGE.replace("### Pit one\n", "### Pit one, renamed\n"),
            [
                "index has no row for the pitfall Pit one, renamed",
                "index row names the pitfall Pit one, which the page does not hold",
            ],
        ),
    ],
    ids=[
        "clean",
        "no-page",
        "kept-row-dropped",
        "kept-row-reworded",
        "second-pointer",
        "section-unindexed",
        "pitfall-unindexed",
        "index-row-names-a-missing-section",
        "index-row-names-a-missing-pitfall",
        "index-row-outlives-its-renamed-pitfall",
    ],
)
def test_on_trigger_guard_names_each_break(agents: str, page: str | None, expected: list[str]) -> None:
    assert on_trigger_breaks(agents, ["a", "b"], page) == expected


def index_stray_lines(page_text: str) -> list[str]:
    """Each line of the page's `## Index` (to the next `## ` heading) that is neither blank nor a table row."""
    index = _section(page_text, "Index") or ""
    return [
        f"index holds a line that is not a table row: {line.strip()}"
        for line in index.splitlines()
        if line.strip() and not line.startswith("|")
    ]


def test_the_on_trigger_index_holds_only_table_rows() -> None:
    """Story 44.6 fix after review: a stray `NEW` line sat inside the Index table and no guard saw it."""
    page = (_repo_root() / ON_TRIGGER_PAGE).read_text(encoding="utf-8")
    assert index_stray_lines(page) == []


@pytest.mark.parametrize(
    ("page", "expected"),
    [
        (_PAGE, []),
        (_PAGE.replace("| t | § S |\n", "NEW\n| t | § S |\n"), ["index holds a line that is not a table row: NEW"]),
        (
            _PAGE.replace("| k | § Known pitfalls |\n", "| k | § Known pitfalls |\nNEW\n"),
            ["index holds a line that is not a table row: NEW"],
        ),
        (
            _PAGE.replace("| When | Read |\n", "an intro line\n\n| When | Read |\n"),
            ["index holds a line that is not a table row: an intro line"],
        ),
        (_PAGE.replace("## S\n\nx\n", "## S\n\nNEW\n"), []),
    ],
    ids=[
        "clean",
        "stray-line-in-the-table",
        "stray-line-after-a-row",
        "stray-line-above-the-table",
        "line-below-the-index-is-not-judged",
    ],
)
def test_index_stray_line_guard_names_each_break(page: str, expected: list[str]) -> None:
    assert index_stray_lines(page) == expected


def pitfall_stray_lines(page_text: str) -> list[str]:
    """Each line of the page's `## Known pitfalls` (to the next `## ` heading) that is none of a blank line, a `### `
    pitfall heading and a `- ` bullet, the pitfall's text: a stray line such as the six `NEW` lines the review of
    Story 44.6 found before the pitfall headings."""
    pitfalls = _section(page_text, "Known pitfalls") or ""
    return [
        f"known pitfalls hold a line that is no heading and no bullet: {line.strip()}"
        for line in pitfalls.splitlines()
        if line.strip() and not line.startswith(("### ", "- ", "  "))
    ]


def test_the_on_trigger_known_pitfalls_hold_only_headings_and_bullets() -> None:
    """Story 44.6's narrow re-review: the fix deleted the stray lines before the pitfall headings; this guard holds it."""
    page = (_repo_root() / ON_TRIGGER_PAGE).read_text(encoding="utf-8")
    assert "### " in (_section(page, "Known pitfalls") or ""), "the guard reads the section"
    assert pitfall_stray_lines(page) == []


@pytest.mark.parametrize(
    ("page", "expected"),
    [
        ("## Known pitfalls\n\n### One\n\n- A bullet.\n  Its wrapped line.\n\n## Next\n\nNEW\n", []),
        (
            "## Known pitfalls\n\nNEW\n### One\n\n- A bullet.\n",
            ["known pitfalls hold a line that is no heading and no bullet: NEW"],
        ),
        (
            "## Known pitfalls\n\n### One\n\n- A bullet.\nNEW\n\n### Two\n\n- B.\n",
            ["known pitfalls hold a line that is no heading and no bullet: NEW"],
        ),
        (
            "## Known pitfalls\n\n### One\n\nA paragraph, not a bullet.\n",
            ["known pitfalls hold a line that is no heading and no bullet: A paragraph, not a bullet."],
        ),
        ("## Index\n\nNEW\n", []),
    ],
    ids=[
        "clean",
        "stray-line-before-a-heading",
        "stray-line-after-a-bullet",
        "paragraph-instead-of-a-bullet",
        "no-section",
    ],
)
def test_pitfall_stray_line_guard_names_each_break(page: str, expected: list[str]) -> None:
    assert pitfall_stray_lines(page) == expected


# ---------------------------------------------------------------- Story 44.6: the pages and rule files follow the root
# Story 44.6 (SCRIBE-CAP-27 as amended 2026-12-06 and 2026-12-07; rulings (aj), (be) and (bd)): a live line of the
# on-trigger page, of a notes-page section a pointer names, or of a per-harness file names no skill by a
# `.claude/skills/` path and cites no capability in a colon or slug form; and each numbered rule of the root keeps its
# phrase on the on-trigger page. A line between `governance-currency:ignore-start` and `-end` is kept as written
# because it is historical (a dated incident note, an absorbed Spec's old number): the estate's one explicit marker
# for such text, so no heuristic decides what is dated.

NOTES_PAGE = "docs/reference/agent-instruction-notes.md"
PER_HARNESS_FILES = tuple(dict.fromkeys(POINTER_FILES + tuple(CURSOR_RULES)))
_SKILL_PATH = re.compile(r"\.claude/skills/")
#: `fnd:CAP-12`, `spec-pyforge-steward:CAP-175`, `pyforge-steward:CAP-1`: the colon form.
_CAP_COLON = re.compile(r"\b[a-z][a-z0-9-]*:CAP-\d+")
#: `spec-pyforge-scribe CAP-27`, with or without backticks: the slug form.
_CAP_SLUG = re.compile(r"\bspec-[a-z0-9][a-z0-9-]*`? +CAP-\d+")
_IGNORE_START = re.compile(r"<!--\s*governance-currency:ignore-start")
_IGNORE_END = re.compile(r"<!--\s*governance-currency:ignore-end")
_NOTES_POINTER = re.compile(r"agent-instruction-notes\.md`?\s*§\s*\*([^*]+)\*")
_HEADING = re.compile(r"^(#{1,6}) +(.+?)\s*$")
#: Story 44.5 (SCRIBE-CAP-27; rulings (aj) and (be)): the prefix table of steward Story 164.4, the map's `prefixes`
#: list, is the one place a Spec is given its prefix. It is read as text (each row's `- prefix: "<P>"` line before the
#: `capabilities:` list), so the module needs no YAML parser the package does not declare.
ID_MAP = "docs/foundry/capability-id-map.yaml"
_MAP_PREFIX = re.compile(r'^  - prefix: "([A-Z][A-Z0-9]*)"$', re.M)
_CAP_PREFIXED = re.compile(r"\b([A-Z][A-Z0-9]*)-CAP-\d+")


def map_prefixes(map_text: str) -> frozenset[str]:
    """The prefixes the id map's `prefixes` list gives, read before its `capabilities` list."""
    return frozenset(_MAP_PREFIX.findall(map_text.split("\ncapabilities:", 1)[0]))


def live_lines(text: str) -> list[tuple[int, str]]:
    """Each line a reader takes as current, numbered as in the file: not the frontmatter, not a fenced-off region."""
    lines = text.splitlines()
    start = 0
    if lines and lines[0] == "---":
        start = next((i + 1 for i in range(1, len(lines)) if lines[i] == "---"), 0)
    out: list[tuple[int, str]] = []
    historical = False
    for n, line in enumerate(lines[start:], start=start + 1):
        if _IGNORE_START.search(line):
            historical = True
        elif _IGNORE_END.search(line):
            historical = False
        elif not historical:
            out.append((n, line))
    return out


def notes_live_sections(pointing_texts: Iterable[str], notes_text: str) -> tuple[list[tuple[int, int]], list[str]]:
    """The line spans (first, last; 1-based) of each notes-page section a pointer names, and each name it lacks."""
    names = sorted({name.strip() for text in pointing_texts for name in _NOTES_POINTER.findall(text)})
    lines = notes_text.splitlines()
    headings: list[tuple[int, int, str]] = []
    fenced = False
    for i, line in enumerate(lines):
        if line.startswith("```"):
            fenced = not fenced
        elif not fenced and (m := _HEADING.match(line)):
            headings.append((i, len(m.group(1)), m.group(2)))
    spans: list[tuple[int, int]] = []
    missing: list[str] = []
    for name in names:
        hit = next(((i, level) for i, level, title in headings if title.startswith(name)), None)
        if hit is None:
            missing.append(f"{NOTES_PAGE} has no section {name}, which a pointer names")
            continue
        i, level = hit
        end = next((j for j, lvl, _ in headings if j > i and lvl <= level), len(lines))
        spans.append((i + 1, end))
    return spans, missing


def live_line_breaks(
    rel: str, numbered: Iterable[tuple[int, str]], prefixes: frozenset[str] | None = None
) -> list[str]:
    """Each live line that names a skill by a `.claude/skills/` path or cites a capability in a colon or slug form, or
    (given the id map's ``prefixes``; Story 44.5) as `<PREFIX>-CAP-<n>` with a prefix the map does not hold."""
    problems: list[str] = []
    for n, line in numbered:
        if _SKILL_PATH.search(line):
            problems.append(f"{rel}:{n}: names a skill by a .claude/skills/ path")
        for m in (*_CAP_COLON.finditer(line), *_CAP_SLUG.finditer(line)):
            problems.append(
                f"{rel}:{n}: cites {m.group(0).replace('`', '')} in a colon or slug form, not <PREFIX>-CAP-<n>"
            )
        if prefixes is not None:
            problems += [
                f"{rel}:{n}: cites {m.group(0)} with a prefix {ID_MAP} does not hold"
                for m in _CAP_PREFIXED.finditer(line)
                if m.group(1) not in prefixes
            ]
    return problems


def instruction_line_breaks(
    agents_text: str,
    page_text: str,
    notes_text: str,
    harness: Mapping[str, str],
    prefixes: frozenset[str] | None = None,
) -> list[str]:
    """The live-line guard over the on-trigger page, the notes page's pointed sections and each per-harness file."""
    problems = live_line_breaks(ON_TRIGGER_PAGE, live_lines(page_text), prefixes)
    spans, missing = notes_live_sections((agents_text, page_text), notes_text)
    problems += missing
    notes = [(n, line) for n, line in live_lines(notes_text) if any(a <= n <= b for a, b in spans)]
    problems += live_line_breaks(NOTES_PAGE, notes, prefixes)
    for rel, text in harness.items():
        problems += live_line_breaks(rel, live_lines(text), prefixes)
    return problems


def test_no_live_instruction_line_names_a_skill_path_or_an_unprefixed_capability() -> None:
    root = _repo_root()
    problems = instruction_line_breaks(
        _agents_md().read_text(encoding="utf-8"),
        (root / ON_TRIGGER_PAGE).read_text(encoding="utf-8"),
        (root / NOTES_PAGE).read_text(encoding="utf-8"),
        {rel: (root / rel).read_text(encoding="utf-8") for rel in PER_HARNESS_FILES},
        map_prefixes((root / ID_MAP).read_text(encoding="utf-8")),
    )
    assert problems == [], "\n".join(problems)


_LIVE_AGENTS = "| When | Read |\n|---|---|\n| w | `docs/reference/agent-instruction-notes.md` § *Live part* |\n"
_LIVE_NOTES = (
    "---\nsources:\n  - .claude/skills/x/SKILL.md\n---\n\n# Notes\n\n## Live part\n\nclean line\n\n"
    "<!-- governance-currency:ignore-start (dated) -->\n2026-09-01: `fnd:CAP-1` at `.claude/skills/x/`\n"
    "<!-- governance-currency:ignore-end -->\n\n### Under it\n\nstill live\n\n## Elsewhere\n\nfnd:CAP-2 is not pointed at\n"
)


@pytest.mark.parametrize(
    ("where", "line", "expected"),
    [
        (
            "page",
            "read `.claude/skills/pyforge-scribe/SKILL.md`",
            [f"{ON_TRIGGER_PAGE}:3: names a skill by a .claude/skills/ path"],
        ),
        (
            "page",
            "a rule (fnd:CAP-12)",
            [f"{ON_TRIGGER_PAGE}:3: cites fnd:CAP-12 in a colon or slug form, not <PREFIX>-CAP-<n>"],
        ),
        (
            "page",
            "a rule (`spec-pyforge-scribe` CAP-27)",
            [f"{ON_TRIGGER_PAGE}:3: cites spec-pyforge-scribe CAP-27 in a colon or slug form, not <PREFIX>-CAP-<n>"],
        ),
        (
            "page",
            "see spec-pyforge-steward:CAP-175",
            [f"{ON_TRIGGER_PAGE}:3: cites spec-pyforge-steward:CAP-175 in a colon or slug form, not <PREFIX>-CAP-<n>"],
        ),
        ("page", "a rule (SCRIBE-CAP-27; `.agents/skills/pyforge-scribe/`)", []),
        (
            "notes",
            "clean line -> fnd:CAP-9",
            [f"{NOTES_PAGE}:10: cites fnd:CAP-9 in a colon or slug form, not <PREFIX>-CAP-<n>"],
        ),
        ("notes", "still live -> `.claude/skills/y/`", [f"{NOTES_PAGE}:18: names a skill by a .claude/skills/ path"]),
        (
            "harness",
            "pass `spec-pyforge-scribe` CAP-27",
            ["GEMINI.md:2: cites spec-pyforge-scribe CAP-27 in a colon or slug form, not <PREFIX>-CAP-<n>"],
        ),
        ("harness", "skills live at `.claude/skills/`", ["GEMINI.md:2: names a skill by a .claude/skills/ path"]),
        ("notes-pointer", "", [f"{NOTES_PAGE} has no section Gone part, which a pointer names"]),
    ],
    ids=[
        "page-skill-path",
        "page-colon-cap",
        "page-slug-cap",
        "page-spec-colon-cap",
        "page-clean",
        "notes-live-cap",
        "notes-live-subsection-skill-path",
        "harness-slug-cap",
        "harness-skill-path",
        "notes-pointer-dangles",
    ],
)
def test_live_line_guard_names_each_break(where: str, line: str, expected: list[str]) -> None:
    page, notes, harness, agents = (
        "# Page\n\nclean\n",
        _LIVE_NOTES,
        {"GEMINI.md": "Read AGENTS.md.\nclean\n"},
        _LIVE_AGENTS,
    )
    if where == "page":
        page = page.replace("clean", line)
    elif where == "notes":
        old = line.split(" -> ")[0]
        notes = notes.replace(old, line.split(" -> ")[1])
    elif where == "harness":
        harness = {"GEMINI.md": harness["GEMINI.md"].replace("clean", line)}
    else:
        agents = agents.replace("Live part", "Gone part")
    assert instruction_line_breaks(agents, page, notes, harness) == expected


def test_live_line_guard_skips_the_frontmatter_a_fenced_dated_note_and_an_unpointed_section() -> None:
    """The fixture's frontmatter, its fenced dated note and its unpointed section each hold a break; none is named."""
    assert _SKILL_PATH.search(_LIVE_NOTES.split("---")[1]) and "fnd:CAP-1" in _LIVE_NOTES and "fnd:CAP-2" in _LIVE_NOTES
    assert instruction_line_breaks(_LIVE_AGENTS, "# Page\n", _LIVE_NOTES, {}) == []
    # The on-trigger page and a per-harness file are read whole, so only there can the frontmatter skip be seen: a
    # `.claude/skills/` path in a `sources:` list is no finding, and the same two lines without their fences are.
    front = "---\nsources:\n  - .claude/skills/x/SKILL.md\n---\n\n"
    assert _SKILL_PATH.search(front)
    assert (
        instruction_line_breaks(_LIVE_AGENTS, f"{front}# Page\n", _LIVE_NOTES, {"GEMINI.md": f"{front}clean\n"}) == []
    )
    bare = front.replace("---\n", "")
    assert instruction_line_breaks(_LIVE_AGENTS, f"{bare}# Page\n", _LIVE_NOTES, {"GEMINI.md": f"{bare}clean\n"}) == [
        f"{ON_TRIGGER_PAGE}:2: names a skill by a .claude/skills/ path",
        "GEMINI.md:2: names a skill by a .claude/skills/ path",
    ]
    unfenced = _LIVE_NOTES.replace("<!-- governance-currency:ignore-start (dated) -->\n", "")
    assert instruction_line_breaks(_LIVE_AGENTS, "# Page\n", unfenced, {}) == [
        f"{NOTES_PAGE}:12: names a skill by a .claude/skills/ path",
        f"{NOTES_PAGE}:12: cites fnd:CAP-1 in a colon or slug form, not <PREFIX>-CAP-<n>",
    ]
    fenced_heading = _LIVE_NOTES.replace("still live", "```bash\n# a comment, not a heading\n```\nfnd:CAP-3")
    assert instruction_line_breaks(_LIVE_AGENTS, "# Page\n", fenced_heading, {}) == [
        f"{NOTES_PAGE}:21: cites fnd:CAP-3 in a colon or slug form, not <PREFIX>-CAP-<n>",
    ]


#: The root's numbered rule sections; the page's section of the same name carries each item's bold label.
RULE_SECTIONS = ("Dream-first workflow", "Behavioural guidelines", "Pre-PR Pre-flight Checklist")
_ROOT_LABEL = re.compile(r"^(\d+)\. \*\*(.+?)\*\*", re.M)
_PAGE_ITEM = re.compile(r"^(\d+)\. (.+)$", re.M)


def _section_named(text: str, prefix: str) -> str | None:
    """The body of the first `## ` section whose heading starts with ``prefix``, to the next `## ` heading."""
    match = re.search(rf"^## {re.escape(prefix)}.*$", text, re.M)
    if match is None:
        return None
    return text[match.end() :].split("\n## ", 1)[0]


def phrase_breaks(agents_text: str, page_text: str) -> list[str]:
    """Each numbered rule of the root whose bold label the on-trigger page's item of the same number does not carry."""
    problems: list[str] = []
    for name in RULE_SECTIONS:
        root, page = _section_named(agents_text, name), _section_named(page_text, name)
        if root is None or page is None:
            problems.append(f"§ {name} is missing from {'AGENTS.md' if root is None else ON_TRIGGER_PAGE}")
            continue
        items: dict[str, str] = {}
        for number, first_line in _PAGE_ITEM.findall(page):
            items.setdefault(number, first_line)
        for number, label in _ROOT_LABEL.findall(root):
            if label.casefold() not in items.get(number, "").casefold():
                problems.append(
                    f"§ {name} item {number} on {ON_TRIGGER_PAGE} does not carry the root's phrase: {label}"
                )
    return problems


def test_each_on_trigger_rule_carries_its_root_phrase() -> None:
    page = (_repo_root() / ON_TRIGGER_PAGE).read_text(encoding="utf-8")
    assert phrase_breaks(_agents_md().read_text(encoding="utf-8"), page) == []


_PHRASE_ROOT = (
    "## Dream-first workflow (MANDATORY)\n\n1. **Keep status current**: a line.\n2. **Spec before code**: a line.\n\n"
    "## Behavioural guidelines (every harness)\n\n1. **Think before coding**: a line.\n\n"
    "## Pre-PR Pre-flight Checklist & Station Invariants\n\n1. **Station suites**: a line.\n"
)
_PHRASE_PAGE = (
    "## Index\n\n## Dream-first workflow\n\n1. **Keep status current, whoever does the work.** More.\n"
    "   2. nested, not an item\n2. **Spec before code.** More.\n\n"
    "## Behavioural guidelines\n\n1. **Think before coding** — more.\n\n"
    "## Pre-PR Pre-flight Checklist\n\n1. **Station suites — every station's two halves**:\n"
)


@pytest.mark.parametrize(
    ("page", "expected"),
    [
        (_PHRASE_PAGE, []),
        (
            _PHRASE_PAGE.replace("**Spec before code.**", "**Story before code.**"),
            [f"§ Dream-first workflow item 2 on {ON_TRIGGER_PAGE} does not carry the root's phrase: Spec before code"],
        ),
        (
            _PHRASE_PAGE.replace("1. **Station suites — every station's two halves**:\n", ""),
            [
                f"§ Pre-PR Pre-flight Checklist item 1 on {ON_TRIGGER_PAGE} does not carry the root's phrase: Station suites"
            ],
        ),
        (
            _PHRASE_PAGE.replace("## Behavioural guidelines\n", "## Guidelines\n"),
            [f"§ Behavioural guidelines is missing from {ON_TRIGGER_PAGE}"],
        ),
        (
            _PHRASE_PAGE.replace("**Think before coding**", "**THINK BEFORE CODING**"),
            [],
        ),
    ],
    ids=["clean", "label-reworded", "item-dropped", "section-renamed", "case-folded"],
)
def test_phrase_guard_names_each_break(page: str, expected: list[str]) -> None:
    assert phrase_breaks(_PHRASE_ROOT, page) == expected


# Story 44.10 (SCRIBE-CAP-38 amended 2026-12-07; operator ruling (ax), 'Retire both (Recommended)'): the two files
# that described the 6.x line leave the tree, and no live instruction line or hub line names either.
RETIRED_6X_FILES = ("bmad-method-llms-full.txt", "bmad-skill-customization-mechanics.md")
RETIRED_6X_DIR = ".claude/docs/"
INSTRUCTION_FILES = ("AGENTS.md", "CLAUDE.md", INVARIANTS_CARD)


def retired_file_breaks(tracked: Iterable[str], texts: Mapping[str, Iterable[tuple[int, str]]]) -> list[str]:
    """Each retired 6.x file still tracked, and each live line that names one."""
    problems = [
        f"{RETIRED_6X_DIR}{name} is still tracked" for name in RETIRED_6X_FILES if RETIRED_6X_DIR + name in set(tracked)
    ]
    for rel, numbered in texts.items():
        problems += [
            f"{rel}:{n}: names the retired {name}" for n, line in numbered for name in RETIRED_6X_FILES if name in line
        ]
    return problems


def _numbered(text: str) -> list[tuple[int, str]]:
    return list(enumerate(text.splitlines(), start=1))


#: The team memory's three record folders (`.agents/memory/README.md` § Schema).
MEMORY_RECORD_FOLDERS = ("feedback", "project", "reference")


def memory_texts(root: Path) -> dict[str, list[tuple[int, str]]]:
    """Every line of the team memory's index, each hub and each record, keyed by its path from ``root``.

    A record's rule line is a live line: Story 44.10 fix after review, when `reference/bmad-skill-customization-
    mechanics-verified-live-2026-09-10.md` kept pointing at the retired 6.x note and no guard read a record."""
    memory = root / ".agents" / "memory"
    files = [memory / "MEMORY.md", *sorted((memory / "hubs").glob("*.md"))]
    for folder in MEMORY_RECORD_FOLDERS:
        files += sorted((memory / folder).glob("*.md"))
    return {f.relative_to(root).as_posix(): _numbered(f.read_text(encoding="utf-8")) for f in files if f.is_file()}


def test_memory_texts_reads_the_index_the_hubs_and_every_record(tmp_path: Path) -> None:
    memory = tmp_path / ".agents" / "memory"
    for rel in ("MEMORY.md", "hubs/h.md", "feedback/f.md", "project/p.md", "reference/r.md", "reference/skip.txt"):
        (memory / rel).parent.mkdir(parents=True, exist_ok=True)
        (memory / rel).write_text(f"---\nname: x\n---\nsee .claude/docs/{RETIRED_6X_FILES[1]}\n", encoding="utf-8")
    texts = memory_texts(tmp_path)
    assert sorted(texts) == [
        ".agents/memory/MEMORY.md",
        ".agents/memory/feedback/f.md",
        ".agents/memory/hubs/h.md",
        ".agents/memory/project/p.md",
        ".agents/memory/reference/r.md",
    ]
    assert sorted(retired_file_breaks((), texts)) == [
        f"{rel}:4: names the retired {RETIRED_6X_FILES[1]}" for rel in sorted(texts)
    ]


def test_neither_retired_6x_file_is_tracked_or_named_by_a_live_line() -> None:
    root = _repo_root()
    agents, page = _agents_md().read_text(encoding="utf-8"), (root / ON_TRIGGER_PAGE).read_text(encoding="utf-8")
    notes = (root / NOTES_PAGE).read_text(encoding="utf-8")
    spans, _ = notes_live_sections((agents, page), notes)
    texts: dict[str, list[tuple[int, str]]] = {
        rel: _numbered((root / rel).read_text(encoding="utf-8")) for rel in INSTRUCTION_FILES
    }
    texts[ON_TRIGGER_PAGE] = live_lines(page)
    texts[NOTES_PAGE] = [(n, line) for n, line in live_lines(notes) if any(a <= n <= b for a, b in spans)]
    texts |= {rel: live_lines((root / rel).read_text(encoding="utf-8")) for rel in PER_HARNESS_FILES}
    texts |= memory_texts(root)
    assert retired_file_breaks(_tracked_paths(), texts) == []


@pytest.mark.parametrize(
    ("tracked", "texts", "expected"),
    [
        ((), {"H.md": [(1, "see the snapshot's addendum")]}, []),
        ((".claude/docs/bmad-method-llms-full.txt",), {}, [".claude/docs/bmad-method-llms-full.txt is still tracked"]),
        (
            (),
            {"H.md": [(3, "the mechanics: `.claude/docs/bmad-skill-customization-mechanics.md`")]},
            ["H.md:3: names the retired bmad-skill-customization-mechanics.md"],
        ),
        ((), {"H.md": [(2, "[a record](../reference/bmad-skill-customization-mechanics-verified-live.md)")]}, []),
    ],
    ids=["clean", "still-tracked", "live-line-names-one", "a-record-slug-is-not-the-file"],
)
def test_retired_file_guard_names_each_break(
    tracked: tuple[str, ...], texts: dict[str, list[tuple[int, str]]], expected: list[str]
) -> None:
    assert retired_file_breaks(tracked, texts) == expected


# ---------------------------------------------------------------- Story 43.4: each harness's window, skills and hooks
# Story 43.4 (SCRIBE-CAP-27 as amended 2026-11-30 under rulings D42 and D46; rulings D6, D8, D9, D39): four
# pure guards over a file map, each with fixture trees and one live assertion. The vendor numbers below were read on
# 2026-11-29 from each vendor's live documentation, cited per row.

#: Per-file and chain windows, in bytes.
#: Devin reads up to 16 KiB (16,384 bytes) of each AGENTS.md: https://docs.devin.ai/onboard-devin/agents-md (read 2026-11-29).
DEVIN_FILE_BYTES = 16384
#: Antigravity truncates each rule file at 24,000 bytes: https://antigravity.google/docs/rules (read 2026-11-29).
ANTIGRAVITY_FILE_BYTES = 24000
#: Codex stops adding AGENTS.md files at project_doc_max_bytes, 32 KiB by default, for the root-to-cwd chain:
#: https://learn.chatgpt.com/docs/agent-configuration/agents-md (read 2026-11-29).
CODEX_CHAIN_BYTES = 32768
_OUT_OF_SCOPE = ("archive/", "tests/fixtures/")


def _in_scope(path: str) -> bool:
    return not any(path.startswith(prefix) or f"/{prefix}" in path for prefix in _OUT_OF_SCOPE)


def harness_window_breaks(files: Mapping[str, bytes]) -> list[str]:
    """The window rows a file map breaks: ``d6``, ``devin``, ``antigravity``, ``codex``.

    ``files`` maps each tracked repository-relative path the rows read to its bytes."""
    broken: list[str] = []
    root = files.get("AGENTS.md", b"")
    if d6_breaks(root):
        broken.append("d6")
    agents = sorted(p for p in files if (p == "AGENTS.md" or p.endswith("/AGENTS.md")) and _in_scope(p))
    if any(len(files[p]) > DEVIN_FILE_BYTES for p in agents):
        broken.append("devin")
    antigravity = ["AGENTS.md", "GEMINI.md"] + sorted(
        p for p in files if p.startswith(".agents/rules/") and p.endswith(".md")
    )
    if any(len(files.get(p, b"")) > ANTIGRAVITY_FILE_BYTES for p in antigravity):
        broken.append("antigravity")
    for path in agents:
        parts = path.split("/")[:-1]
        chain = ["AGENTS.md"] + ["/".join(parts[: i + 1]) + "/AGENTS.md" for i in range(len(parts))]
        if sum(len(files.get(p, b"")) for p in chain) > CODEX_CHAIN_BYTES:
            broken.append("codex")
            break
    return broken


#: The seven harnesses the module set names (operator rulings 2026-12-07 (x), 'Several harnesses', and (aa), 'All
#: seven'), each with the one folder it scans for project skills, as `docs/governance/bmad-module-set.toml` records
#: them: Claude Code reads `.claude/skills`, Devin `.devin/skills`, and the other five `.agents/skills`, the one real
#: tree (ruling (bd), 'One real tree for everything'). The Skills CLI is given three ids for those three folders,
#: `claude-code`, `devin` and `universal`, and no id for each harness (STEWRD-CAP-213). Every skill is a real folder
#: under `.agents/skills`; the other two folders hold one relative link for each (steward Story 164.9). Scribe Story
#: 44.7.
SKILL_DIRS: Mapping[str, str] = {
    "claude-code": ".claude/skills",
    "devin": ".devin/skills",
    "cursor": ".agents/skills",
    "antigravity": ".agents/skills",
    "codex": ".agents/skills",
    "github-copilot": ".agents/skills",
    "gemini-cli": ".agents/skills",
}
REAL_SKILL_DIR = ".agents/skills"
#: Trees some harness scans that hold no skill of the estate's: a skill there would be a third copy.
FOREIGN_SKILL_DIRS = (".github/skills", ".cursor/skills", ".codex/skills")
#: The eight station skills: Skill Forge groups whose depth-1 `SKILL.md` is a tracked link into their own `active`
#: link (ruling D39), which a version bump moves and no generator rewrites.
STATION_SKILLS = (
    "pyforge-atlas",
    "pyforge-doctor",
    "pyforge-herald",
    "pyforge-marshal",
    "pyforge-mason",
    "pyforge-scribe",
    "pyforge-steward",
    "pyforge-warden",
)


def real_tree_skills(tracked: Iterable[str]) -> tuple[str, ...]:
    """Every skill of the one real tree: each git-listed `.agents/skills/<name>/SKILL.md`."""
    prefix = f"{REAL_SKILL_DIR}/"
    return tuple(
        sorted(
            {p.split("/")[2] for p in tracked if p.startswith(prefix) and p.count("/") == 3 and p.endswith("/SKILL.md")}
        )
    )


def _reach_finding(root: Path, name: str, harness: str, folder: str) -> str | None:
    """How ``harness`` fails to reach the skill ``name`` from its one file, or ``None``."""
    real = root / REAL_SKILL_DIR / name
    entry = root / folder / name
    where = f"{name} for {harness}"
    if folder != REAL_SKILL_DIR:
        if not entry.is_symlink() and not entry.exists():
            return f"no link: {where}: {folder}/{name} is missing"
        if entry.is_symlink() and os.path.realpath(entry) != os.path.realpath(real):
            return f"elsewhere: {where}: {folder}/{name} resolves to {os.path.realpath(entry)}, not {REAL_SKILL_DIR}/{name}"
    skill_md = entry / "SKILL.md"
    if not skill_md.is_file():
        return f"no SKILL.md: {where}: {folder}/{name}/SKILL.md resolves to no file"
    if not Path(os.path.realpath(skill_md)).is_relative_to(os.path.realpath(real)):
        return f"second SKILL.md: {where}: {folder}/{name}/SKILL.md is {os.path.realpath(skill_md)}, outside {REAL_SKILL_DIR}/{name}"
    found = _skill_md_name(skill_md)
    if found != name:
        return f"names another directory: {where}: {folder}/{name}/SKILL.md is named {found}"
    return None


def skill_discovery_findings(root: Path, skills: Iterable[str], tracked: Iterable[str]) -> list[str]:
    """One line per skill a harness cannot reach from its one file, naming the clause, the skill and the harness; and
    one per skill a tracked foreign tree holds."""
    findings: list[str] = []
    for name in skills:
        for harness, folder in SKILL_DIRS.items():
            finding = _reach_finding(root, name, harness, folder)
            if finding is not None:
                findings.append(finding)
    foreign = sorted(
        {(d, p[len(d) + 1 :].split("/", 1)[0]) for p in tracked for d in FOREIGN_SKILL_DIRS if p.startswith(f"{d}/")}
    )
    findings += [f"foreign: {name} in {d}: a tracked tree other than the three holds a skill" for d, name in foreign]
    return findings


def station_depth_one_findings(root: Path, stations: Iterable[str], tracked: Iterable[str]) -> list[str]:
    """Each station skill whose depth-1 `SKILL.md` is not a tracked link through `active`, or that a harness reaches
    through another file."""
    listed = set(tracked)
    findings: list[str] = []
    for name in stations:
        rel = f"{REAL_SKILL_DIR}/{name}/SKILL.md"
        link = root / rel
        if rel not in listed or not link.is_symlink():
            findings.append(f"{name}: {rel} is not a tracked link")
            continue
        if os.readlink(link) != f"active/{name}/SKILL.md":
            findings.append(f"{name}: {rel} points at {os.readlink(link)}, not active/{name}/SKILL.md")
            continue
        if not (root / REAL_SKILL_DIR / name / "active").is_symlink():
            findings.append(f"{name}: {REAL_SKILL_DIR}/{name}/active is not a link")
            continue
        source = os.path.realpath(root / REAL_SKILL_DIR / name / "active" / name / "SKILL.md")
        for harness, folder in SKILL_DIRS.items():
            reached = os.path.realpath(root / folder / name / "SKILL.md")
            if reached != source:
                findings.append(f"{name}: {harness} reaches {reached} through {folder}/{name}/SKILL.md, not active/")
    return findings


def _skill_md_name(path: Path) -> str | None:
    match = re.search(r"^name:\s*['\"]?([^'\"\s]+)['\"]?\s*$", path.read_text(encoding="utf-8"), re.M)
    return match.group(1) if match else None


#: Each harness's own hook file and the pre-tool deny events that must register `.agents/hooks/pre-shell.py`.
#: claude: https://code.claude.com/docs/en/hooks; cursor: https://cursor.com/docs/agent/hooks;
#: antigravity: https://antigravity.google/docs/hooks; codex: https://learn.chatgpt.com/docs/agent-configuration/hooks;
#: copilot: https://docs.github.com/en/copilot/how-tos/use-copilot-agents/coding-agent/use-hooks;
#: devin: https://docs.devin.ai/cli/extensibility/hooks; gemini: https://geminicli.com/docs/hooks/. All read 2026-11-29.
HOOK_FILES: Mapping[str, tuple[str, tuple[str, ...]]] = {
    "claude": (".claude/settings.json", ("PreToolUse",)),
    "cursor": (".cursor/hooks.json", ("preToolUse", "beforeShellExecution")),
    "antigravity": (".agents/hooks.json", ("PreToolUse",)),
    "codex": (".codex/hooks.json", ("PreToolUse",)),
    "copilot": (".github/hooks/*.json", ("preToolUse",)),
    "devin": (".devin/hooks.v1.json", ("PreToolUse",)),
    "gemini": (".gemini/settings.json", ("BeforeTool",)),
}
_SESSION_HOOK = ".agents/hooks/pre-shell.py"
#: The folder a harness runs its hook commands from, where it is not the repository root: Antigravity runs them from the
#: folder that holds its hooks file (captured with agy 1.5.22, steward Story 158.2).
_HOOK_RUN_FROM: Mapping[str, str] = {"antigravity": ".agents"}


def _runs_session_hook(command: str, run_from: str) -> bool:
    """Whether a word of ``command``, read from the folder the harness runs it in, is the session hook's path."""
    root = "$CLAUDE_PROJECT_DIR/"
    return any(
        os.path.normpath(word.removeprefix(root) if word.startswith(root) else os.path.join(run_from, word))
        == _SESSION_HOOK
        for word in shlex.split(command)
    )


def _event_commands(data: object, event: str) -> list[str]:
    """Every hook command registered on ``event`` anywhere in a parsed hook file."""
    found: list[str] = []
    if isinstance(data, dict):
        for key, value in data.items():
            if key == event and isinstance(value, list):
                found += [c for entry in value for c in _commands(entry)]
            else:
                found += _event_commands(value, event)
    elif isinstance(data, list):
        for item in data:
            found += _event_commands(item, event)
    return found


def _commands(entry: object) -> list[str]:
    if isinstance(entry, dict):
        out = [entry["command"]] if isinstance(entry.get("command"), str) else []
        for value in entry.values():
            if isinstance(value, list):
                out += [c for item in value for c in _commands(item)]
        return out
    return []


def hook_registration_breaks(root: Path, verified: Iterable[str]) -> list[str]:
    """The live-verified harnesses whose own file does not register the session hook on each deny event."""
    broken: list[str] = []
    for harness in verified:
        row = HOOK_FILES.get(harness)
        if row is None:
            broken.append(harness)
            continue
        pattern, events = row
        files = sorted(root.glob(pattern))
        datas = []
        for path in files:
            try:
                datas.append(json.loads(_strip_jsonc(path.read_text(encoding="utf-8"))))
            except OSError, ValueError:
                pass
        if not datas or not all(
            any(_runs_session_hook(c, _HOOK_RUN_FROM.get(harness, "")) for d in datas for c in _event_commands(d, ev))
            for ev in events
        ):
            broken.append(harness)
    return broken


#: Files that shadow AGENTS.md: Codex prefers AGENTS.override.md in a directory
#: (https://learn.chatgpt.com/docs/agent-configuration/agents-md); Devin CLI reads AGENTS.local.md, AGENT.md and
#: .windsurf/rules (https://docs.devin.ai/cli/extensibility/rules); Antigravity reads .agents/AGENTS.md and
#: .agents/GEMINI.md (https://antigravity.google/docs/rules). All read 2026-11-29.
_SHADOW_NAMES = ("AGENTS.override.md", "AGENT.md", "AGENTS.local.md")
_SHADOW_PATHS = (".agents/AGENTS.md", ".agents/GEMINI.md")


def shadow_file_breaks(tracked: Iterable[str]) -> list[str]:
    """Each tracked file that shadows AGENTS.md, outside ``archive/`` and test fixtures."""
    out: list[str] = []
    for path in sorted(tracked):
        if not _in_scope(path):
            continue
        name = path.rsplit("/", 1)[-1]
        if name in _SHADOW_NAMES or path in _SHADOW_PATHS or path.startswith(".windsurf/") or "/.windsurf/" in path:
            out.append(path)
    return out


def _tracked_paths() -> list[str]:
    out = subprocess.run(
        ["git", "-C", str(_repo_root()), "ls-files", "-z"], capture_output=True, text=True, check=True
    ).stdout
    return [p for p in out.split("\0") if p]


def _window_files(root: Path, tracked: Iterable[str]) -> dict[str, bytes]:
    wanted = [
        p
        for p in tracked
        if p in ("AGENTS.md", "GEMINI.md")
        or p.endswith("/AGENTS.md")
        or (p.startswith(".agents/rules/") and p.endswith(".md"))
    ]
    return {p: (root / p).read_bytes() for p in wanted if (root / p).is_file()}


@pytest.mark.parametrize(
    ("files", "expected"),
    [
        ({"AGENTS.md": b"x" * 1000, "GEMINI.md": b"g"}, []),
        ({"AGENTS.md": b"\n" * (D6_MAX_LINES + 1)}, ["d6"]),
        ({"AGENTS.md": b"x", "src/pkg/AGENTS.md": b"x" * (DEVIN_FILE_BYTES + 1)}, ["devin"]),
        ({"AGENTS.md": b"x", ".agents/rules/card.md": b"x" * (ANTIGRAVITY_FILE_BYTES + 1)}, ["antigravity"]),
        ({"AGENTS.md": b"x" * 16000, "a/AGENTS.md": b"x" * 16000, "a/b/AGENTS.md": b"x" * 16000}, ["codex"]),
        ({"AGENTS.md": b"x", "archive/old/AGENTS.md": b"x" * 40000}, []),
    ],
    ids=["clean", "d6", "devin", "antigravity", "codex", "archive-out-of-scope"],
)
def test_harness_window_guard_names_each_broken_row(files: dict[str, bytes], expected: list[str]) -> None:
    assert harness_window_breaks(files) == expected


def test_agents_md_fits_every_harness_window() -> None:
    root = _repo_root()
    files = _window_files(root, _tracked_paths())
    assert "AGENTS.md" in files
    assert harness_window_breaks(files) == [], f"windows broken: {harness_window_breaks(files)}"


def _skill_tree(tmp_path: Path) -> Path:
    """The one real tree: one station skill behind ``active`` with its depth-1 link, and one plain skill, each a real
    folder under ``.agents/skills`` with one relative link in each harness folder."""
    root = tmp_path / "repo"
    real = root / ".agents" / "skills"
    station = real / "pyforge-alpha"
    (station / "0.1.0" / "pyforge-alpha").mkdir(parents=True)
    (station / "0.1.0" / "pyforge-alpha" / "SKILL.md").write_text("---\nname: pyforge-alpha\n---\n", encoding="utf-8")
    os.symlink("0.1.0", station / "active")
    os.symlink("active/pyforge-alpha/SKILL.md", station / "SKILL.md")
    (real / "plain").mkdir(parents=True)
    (real / "plain" / "SKILL.md").write_text("---\nname: plain\n---\n", encoding="utf-8")
    for folder in sorted(set(SKILL_DIRS.values()) - {REAL_SKILL_DIR}):
        (root / folder).mkdir(parents=True)
        for name in ("pyforge-alpha", "plain"):
            os.symlink(f"../../.agents/skills/{name}", root / folder / name)
    return root


_FIXTURE_TRACKED = (".agents/skills/pyforge-alpha/SKILL.md", ".agents/skills/plain/SKILL.md")
_CLAUDE_CODE = [h for h, d in SKILL_DIRS.items() if d.startswith(".claude/")]
_DEVIN = [h for h, d in SKILL_DIRS.items() if d.startswith(".devin/")]
_ALL = list(SKILL_DIRS)


def _drop_devin_link(root: Path) -> None:
    (root / ".devin" / "skills" / "plain").unlink()


def _link_elsewhere(root: Path) -> None:
    (root / "elsewhere" / "plain").mkdir(parents=True)
    (root / "elsewhere" / "plain" / "SKILL.md").write_text("---\nname: plain\n---\n", encoding="utf-8")
    link = root / ".claude" / "skills" / "plain"
    link.unlink()
    os.symlink("../../elsewhere/plain", link)


def _real_copy_in_a_harness_folder(root: Path) -> None:
    link = root / ".claude" / "skills" / "plain"
    link.unlink()
    link.mkdir()
    (link / "SKILL.md").write_text("---\nname: plain\n---\n", encoding="utf-8")


def _skill_md_outside_its_folder(root: Path) -> None:
    (root / "copy").mkdir()
    (root / "copy" / "SKILL.md").write_text("---\nname: plain\n---\n", encoding="utf-8")
    skill_md = root / ".agents" / "skills" / "plain" / "SKILL.md"
    skill_md.unlink()
    os.symlink("../../../copy/SKILL.md", skill_md)


def _names_another_directory(root: Path) -> None:
    (root / ".agents" / "skills" / "plain" / "SKILL.md").write_text("---\nname: other\n---\n", encoding="utf-8")


def _dangling_skill_md(root: Path) -> None:
    (root / ".agents" / "skills" / "pyforge-alpha" / "active").unlink()
    os.symlink("9.9.9", root / ".agents" / "skills" / "pyforge-alpha" / "active")


@pytest.mark.parametrize(
    ("mutate", "tracked", "clause", "skill", "harnesses"),
    [
        (None, (), None, None, []),
        (_drop_devin_link, (), "no link", "plain", _DEVIN),
        (_link_elsewhere, (), "elsewhere", "plain", _CLAUDE_CODE),
        (_real_copy_in_a_harness_folder, (), "second SKILL.md", "plain", _CLAUDE_CODE),
        (_skill_md_outside_its_folder, (), "second SKILL.md", "plain", _ALL),
        (_names_another_directory, (), "names another directory", "plain", _ALL),
        (_dangling_skill_md, (), "no SKILL.md", "pyforge-alpha", _ALL),
        (None, (".devin/skills/plain",), None, None, []),
    ],
    ids=[
        "clean",
        "no-link",
        "a-link-that-resolves-elsewhere",
        "a-real-copy-in-a-harness-folder",
        "a-skill-md-outside-its-folder",
        "a-skill-md-that-names-another-directory",
        "a-skill-md-that-resolves-to-no-file",
        "devin-is-not-a-foreign-tree",
    ],
)
def test_skill_discovery_guard_names_each_broken_clause(
    tmp_path: Path,
    mutate: Callable[[Path], None] | None,
    tracked: tuple[str, ...],
    clause: str | None,
    skill: str | None,
    harnesses: list[str],
) -> None:
    root = _skill_tree(tmp_path)
    if mutate is not None:
        mutate(root)
    findings = skill_discovery_findings(root, ("pyforge-alpha", "plain"), (*_FIXTURE_TRACKED, *tracked))
    named = [": ".join(finding.split(": ", 2)[:2]) for finding in findings]
    assert named == [f"{clause}: {skill} for {harness}" for harness in harnesses], findings


def test_a_tracked_foreign_tree_is_named(tmp_path: Path) -> None:
    root = _skill_tree(tmp_path)
    tracked = (*_FIXTURE_TRACKED, ".github/skills/plain/SKILL.md", ".github/skills/plain/notes.md")
    assert skill_discovery_findings(root, ("pyforge-alpha", "plain"), tracked) == [
        "foreign: plain in .github/skills: a tracked tree other than the three holds a skill"
    ]


def test_the_real_tree_skills_are_the_git_listed_skill_files() -> None:
    tracked = (
        ".agents/skills/plain/SKILL.md",
        ".agents/skills/plain/references/SKILL.md",
        ".agents/skills/shared/notes.md",
        ".claude/skills/plain",
        ".agents/skills/pyforge-alpha/SKILL.md",
    )
    assert real_tree_skills(tracked) == ("plain", "pyforge-alpha")


def _depth_one_copy(root: Path) -> None:
    link = root / ".agents" / "skills" / "pyforge-alpha" / "SKILL.md"
    link.unlink()
    link.write_text("---\nname: pyforge-alpha\n---\n", encoding="utf-8")


def _depth_one_past_active(root: Path) -> None:
    link = root / ".agents" / "skills" / "pyforge-alpha" / "SKILL.md"
    link.unlink()
    os.symlink("0.1.0/pyforge-alpha/SKILL.md", link)


def _active_not_a_link(root: Path) -> None:
    station = root / ".agents" / "skills" / "pyforge-alpha"
    (station / "active").unlink()
    (station / "active" / "pyforge-alpha").mkdir(parents=True)
    (station / "active" / "pyforge-alpha" / "SKILL.md").write_text("---\nname: pyforge-alpha\n---\n", encoding="utf-8")


def _harness_holds_a_copy(root: Path) -> None:
    link = root / ".devin" / "skills" / "pyforge-alpha"
    link.unlink()
    link.mkdir()
    (link / "SKILL.md").write_text("---\nname: pyforge-alpha\n---\n", encoding="utf-8")


@pytest.mark.parametrize(
    ("mutate", "tracked", "expected"),
    [
        (None, _FIXTURE_TRACKED, []),
        (
            None,
            (".agents/skills/plain/SKILL.md",),
            ["pyforge-alpha: .agents/skills/pyforge-alpha/SKILL.md is not a tracked link"],
        ),
        (
            _depth_one_copy,
            _FIXTURE_TRACKED,
            ["pyforge-alpha: .agents/skills/pyforge-alpha/SKILL.md is not a tracked link"],
        ),
        (
            _depth_one_past_active,
            _FIXTURE_TRACKED,
            [
                "pyforge-alpha: .agents/skills/pyforge-alpha/SKILL.md points at 0.1.0/pyforge-alpha/SKILL.md, not active/"
            ],
        ),
        (_active_not_a_link, _FIXTURE_TRACKED, ["pyforge-alpha: .agents/skills/pyforge-alpha/active is not a link"]),
        (_harness_holds_a_copy, _FIXTURE_TRACKED, ["pyforge-alpha: devin reaches "]),
    ],
    ids=["clean", "untracked", "a-real-file", "past-active", "active-not-a-link", "a-harness-holds-a-copy"],
)
def test_station_depth_one_guard_names_each_break(
    tmp_path: Path, mutate: Callable[[Path], None] | None, tracked: tuple[str, ...], expected: list[str]
) -> None:
    root = _skill_tree(tmp_path)
    if mutate is not None:
        mutate(root)
    findings = station_depth_one_findings(root, ("pyforge-alpha",), tracked)
    assert len(findings) == len(expected), findings
    for line, prefix in zip(findings, expected, strict=True):
        assert line.startswith(prefix), findings


def test_every_skill_of_the_real_tree_reaches_every_harness_from_one_file() -> None:
    root = _repo_root()
    tracked = _tracked_paths()
    skills = real_tree_skills(tracked)
    assert skills, f"no git-listed {REAL_SKILL_DIR}/*/SKILL.md"
    findings = skill_discovery_findings(root, skills, tracked)
    assert findings == [], "a skill does not reach a harness from one file:\n" + "\n".join(findings)


def test_each_station_skill_reaches_every_harness_through_its_depth_one_link() -> None:
    findings = station_depth_one_findings(_repo_root(), STATION_SKILLS, _tracked_paths())
    assert findings == [], "a station skill's depth-1 link is broken:\n" + "\n".join(findings)


def test_the_skill_table_names_the_harnesses_the_module_set_installs_for() -> None:
    module_set = tomllib.loads(
        (_repo_root() / "docs" / "governance" / "bmad-module-set.toml").read_text(encoding="utf-8")
    )
    assert sorted(SKILL_DIRS) == sorted(module_set["harnesses"])


_GOOD_HOOK = {"type": "command", "command": 'python3 "$CLAUDE_PROJECT_DIR"/.agents/hooks/pre-shell.py'}


def _hook_tree(tmp_path: Path) -> Path:
    root = tmp_path / "hooks"
    (root / ".claude").mkdir(parents=True)
    (root / ".cursor").mkdir()
    (root / ".agents").mkdir()
    (root / ".claude" / "settings.json").write_text(
        json.dumps({"hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [_GOOD_HOOK]}]}}), encoding="utf-8"
    )
    (root / ".cursor" / "hooks.json").write_text(
        json.dumps({"version": 1, "hooks": {"preToolUse": [_GOOD_HOOK], "beforeShellExecution": [_GOOD_HOOK]}}),
        encoding="utf-8",
    )
    (root / ".agents" / "hooks.json").write_text(
        json.dumps({"guard": {"PreToolUse": [{"matcher": "run_command", "hooks": [_GOOD_HOOK]}]}}), encoding="utf-8"
    )
    return root


def _cursor_drops_shell(root: Path) -> None:
    path = root / ".cursor" / "hooks.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    del data["hooks"]["beforeShellExecution"]
    path.write_text(json.dumps(data), encoding="utf-8")


def _antigravity_file_gone(root: Path) -> None:
    (root / ".agents" / "hooks.json").unlink()


def _antigravity_command(command: str) -> Callable[[Path], None]:
    def mutate(root: Path) -> None:
        hook = {"type": "command", "command": command}
        (root / ".agents" / "hooks.json").write_text(
            json.dumps({"guard": {"PreToolUse": [{"matcher": "run_command", "hooks": [hook]}]}}), encoding="utf-8"
        )

    return mutate


def _claude_points_elsewhere(root: Path) -> None:
    path = root / ".claude" / "settings.json"
    path.write_text(path.read_text(encoding="utf-8").replace("pre-shell.py", "other.py"), encoding="utf-8")


@pytest.mark.parametrize(
    ("mutate", "verified", "expected"),
    [
        (None, ("claude", "cursor", "antigravity"), []),
        (_cursor_drops_shell, ("claude", "cursor", "antigravity"), ["cursor"]),
        (_antigravity_file_gone, ("claude", "cursor", "antigravity"), ["antigravity"]),
        (_antigravity_command("python3 hooks/pre-shell.py"), ("antigravity",), []),
        (_antigravity_command("python3 .agents/hooks/pre-shell.py"), ("antigravity",), ["antigravity"]),
        (_claude_points_elsewhere, ("claude", "cursor", "antigravity"), ["claude"]),
        (None, ("claude", "a-new-harness"), ["a-new-harness"]),
        (None, ("codex",), ["codex"]),
    ],
    ids=[
        "clean",
        "cursor-no-shell-event",
        "antigravity-no-file",
        "antigravity-path-from-its-run-folder",
        "antigravity-path-from-the-root",
        "claude-other-script",
        "no-table-row",
        "codex-no-file",
    ],
)
def test_hook_registration_guard_names_each_broken_harness(
    tmp_path: Path, mutate: Callable[[Path], None] | None, verified: tuple[str, ...], expected: list[str]
) -> None:
    root = _hook_tree(tmp_path)
    if mutate is not None:
        mutate(root)
    assert hook_registration_breaks(root, verified) == expected


def _live_verified_harnesses(root: Path) -> list[str]:
    """Each packaged marshal profile with ``hook_live_verified`` set (only a live denial writes it, ruling D9)."""
    profiles = root / "src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles"
    out = []
    for path in sorted(profiles.glob("*.toml")):
        data = tomllib.loads(path.read_text(encoding="utf-8"))
        if data.get("hook_live_verified"):
            out.append(str(data.get("name", path.stem)))
    return out


def test_every_live_verified_harness_registers_the_hook() -> None:
    root = _repo_root()
    verified = _live_verified_harnesses(root)
    assert "claude" in verified, "claude's profile is live-verified; the profile scan went blind"
    broken = hook_registration_breaks(root, verified)
    assert broken == [], f"live-verified harnesses that do not register {_SESSION_HOOK}: {broken}"


@pytest.mark.parametrize(
    ("tracked", "expected"),
    [
        (("AGENTS.md", "src/pkg/AGENTS.md", ".agents/hooks.json"), []),
        (("src/pkg/AGENTS.override.md",), ["src/pkg/AGENTS.override.md"]),
        (("AGENT.md",), ["AGENT.md"]),
        (("docs/AGENTS.local.md",), ["docs/AGENTS.local.md"]),
        ((".agents/AGENTS.md",), [".agents/AGENTS.md"]),
        ((".agents/GEMINI.md",), [".agents/GEMINI.md"]),
        ((".windsurf/rules/x.md",), [".windsurf/rules/x.md"]),
        (("archive/old/AGENTS.override.md", "tests/fixtures/AGENT.md"), []),
    ],
    ids=["clean", "override", "agent-md", "local", "agents-agents", "agents-gemini", "windsurf", "out-of-scope"],
)
def test_shadow_file_guard_names_each_shadow(tracked: tuple[str, ...], expected: list[str]) -> None:
    assert shadow_file_breaks(tracked) == expected


def test_no_tracked_file_shadows_agents_md() -> None:
    assert shadow_file_breaks(_tracked_paths()) == []


# ---------------------------------------------------------------- Story 44.5: the root states the ticket-tree chain
# Story 44.5 (SCRIBE-CAP-27 as amended 2026-12-06 and 2026-12-07; operator rulings 2026-12-06 (b) and (n), 2026-12-07
# (aj), (ak), (ao), (as), (bd) and (be)): the root, `CLAUDE.md` and the invariants card state the v7 chain. Guideline 6
# ends `in-review → built → done`; the card's item 8 names `bmad-agent-po` and no v6 file; and no live line of the
# three (the root's SKF block aside: its `root:` lines move only through `skf-export-skill`) names a skill by a
# `.claude/skills/` path, a repo-root `scripts/` path the tree does not track, a capability in a colon or slug form or
# with a prefix the id map lacks, or a v6 planning step. The retired launcher ruling (ao) removed is caught as an
# untracked `scripts/` path: the module never spells its name, which the session hook refuses.

ROOT_FILES = ("AGENTS.md", "CLAUDE.md", INVARIANTS_CARD)
_SKF_BEGIN = re.compile(r"^<!-- SKF:BEGIN\b")
_SKF_END = re.compile(r"^<!-- SKF:END -->")
#: A repo-root `scripts/` path: not one inside another folder (`.agents/scripts/…`, `_bmad/method/scripts/…`).
_ROOT_SCRIPT = re.compile(r"(?<![\w./-])scripts/([A-Za-z0-9_.-]+)")
#: The v6 planning steps the move retired; a live line of the three names none of them (SCRIBE-CAP-27).
RETIRED_STEPS = (
    "bmad-spec",
    "bmad-create-epics-and-stories",
    "bmad-sprint-planning",
    "epics.md",
    "sprint-status-ledger.yaml",
    "sprint-ledger-sync",
    "Tier-3 feed",
)
LADDER_TAIL = re.compile(r"in-review\s*→\s*built\s*→\s*done")


def root_live_lines(text: str) -> list[tuple[int, str]]:
    """The live lines of a root file: `live_lines`, less the SKF block, whose lines only `skf-export-skill` moves."""
    out: list[tuple[int, str]] = []
    skf = False
    for n, line in live_lines(text):
        if _SKF_BEGIN.match(line):
            skf = True
        elif _SKF_END.match(line):
            skf = False
        elif not skf:
            out.append((n, line))
    return out


def _is_tracked(path: str, tracked: frozenset[str]) -> bool:
    return path in tracked or any(p.startswith(f"{path}/") for p in tracked)


def root_line_breaks(texts: Mapping[str, str], prefixes: frozenset[str], tracked: Iterable[str]) -> list[str]:
    """Each live line of the root, the card or `CLAUDE.md` that the v7 chain rules out, named by file and line."""
    known = frozenset(tracked)
    problems: list[str] = []
    for rel, text in texts.items():
        numbered = root_live_lines(text)
        problems += live_line_breaks(rel, numbered, prefixes)
        for n, line in numbered:
            for m in _ROOT_SCRIPT.finditer(line):
                path = f"scripts/{m.group(1).rstrip('.')}"
                if not _is_tracked(path, known):
                    problems.append(f"{rel}:{n}: names {path}, which the tree does not track")
            problems += [f"{rel}:{n}: names the retired {name}" for name in RETIRED_STEPS if name in line]
    return problems


def test_no_live_root_line_names_a_retired_path_step_or_capability_form() -> None:
    root = _repo_root()
    problems = root_line_breaks(
        {rel: (root / rel).read_text(encoding="utf-8") for rel in ROOT_FILES},
        map_prefixes((root / ID_MAP).read_text(encoding="utf-8")),
        _tracked_paths(),
    )
    assert problems == [], "\n".join(problems)


_ROOT_FIXTURE = (
    "# AGENTS.md\n\nclean\n\n<!-- SKF:BEGIN updated:2026-12-03 -->\n"
    "|[pyforge-x v0.1.0]|root: .claude/skills/pyforge-x/\n<!-- SKF:END -->\n"
)
_FIXTURE_PREFIXES = frozenset({"SCRIBE", "CUTOVR"})
_FIXTURE_TRACKED = ("scripts/kept_tool.py", "scripts/kept_dir/helper.py")


@pytest.mark.parametrize(
    ("rel", "line", "expected"),
    [
        ("AGENTS.md", "a rule (SCRIBE-CAP-27; `scripts/kept_tool.py`; `scripts/kept_dir/`; `.agents/skills/x/`)", []),
        (
            "AGENTS.md",
            "read `.claude/skills/pyforge-x/SKILL.md`",
            ["AGENTS.md:3: names a skill by a .claude/skills/ path"],
        ),
        (
            "CLAUDE.md",
            "set the project, then run `scripts/retired-launcher`",
            ["CLAUDE.md:3: names scripts/retired-launcher, which the tree does not track"],
        ),
        ("AGENTS.md", "the CFE wrappers sit in `.agents/scripts/conda-forge-expert/`", []),
        (
            "AGENTS.md",
            "a pin (fnd:CAP-12)",
            ["AGENTS.md:3: cites fnd:CAP-12 in a colon or slug form, not <PREFIX>-CAP-<n>"],
        ),
        (
            "CLAUDE.md",
            "keep this line bare (`spec-pyforge-scribe` CAP-27)",
            ["CLAUDE.md:3: cites spec-pyforge-scribe CAP-27 in a colon or slug form, not <PREFIX>-CAP-<n>"],
        ),
        (
            INVARIANTS_CARD,
            "a rule (spec-pyforge-steward:CAP-175)",
            [f"{INVARIANTS_CARD}:3: cites spec-pyforge-steward:CAP-175 in a colon or slug form, not <PREFIX>-CAP-<n>"],
        ),
        (
            "AGENTS.md",
            "a rule (FOO-CAP-3)",
            [f"AGENTS.md:3: cites FOO-CAP-3 with a prefix {ID_MAP} does not hold"],
        ),
        (
            "AGENTS.md",
            "distilled by `bmad-spec` into `epics.md`",
            ["AGENTS.md:3: names the retired bmad-spec", "AGENTS.md:3: names the retired epics.md"],
        ),
        (
            "CLAUDE.md",
            "write the Tier-3 feed, then run `sprint-ledger-sync` over `sprint-status-ledger.yaml`",
            [
                "CLAUDE.md:3: names the retired sprint-status-ledger.yaml",
                "CLAUDE.md:3: names the retired sprint-ledger-sync",
                "CLAUDE.md:3: names the retired Tier-3 feed",
            ],
        ),
        (
            INVARIANTS_CARD,
            "plan with `bmad-create-epics-and-stories` and `bmad-sprint-planning`",
            [
                f"{INVARIANTS_CARD}:3: names the retired bmad-create-epics-and-stories",
                f"{INVARIANTS_CARD}:3: names the retired bmad-sprint-planning",
            ],
        ),
    ],
    ids=[
        "clean",
        "skill-path",
        "untracked-script",
        "nested-scripts-folder-is-not-root",
        "colon-cap",
        "slug-cap",
        "spec-colon-cap",
        "unknown-prefix",
        "retired-skill-and-file",
        "retired-ledger-steps",
        "retired-planning-skills",
    ],
)
def test_root_line_guard_names_each_break(rel: str, line: str, expected: list[str]) -> None:
    """One planted line in one root file; the SKF block's `root:` line is never named."""
    texts = {name: _ROOT_FIXTURE for name in ROOT_FILES}
    texts[rel] = _ROOT_FIXTURE.replace("clean", line)
    assert root_line_breaks(texts, _FIXTURE_PREFIXES, _FIXTURE_TRACKED) == expected


def test_root_line_guard_reads_the_skf_block_as_moved_only_by_its_exporter() -> None:
    """The fixture's SKF block names a `.claude/skills/` path; outside the block the same line is named."""
    assert root_line_breaks({"AGENTS.md": _ROOT_FIXTURE}, _FIXTURE_PREFIXES, ()) == []
    bare = _ROOT_FIXTURE.replace("<!-- SKF:BEGIN updated:2026-12-03 -->\n", "")
    assert root_line_breaks({"AGENTS.md": bare}, _FIXTURE_PREFIXES, ()) == [
        "AGENTS.md:5: names a skill by a .claude/skills/ path"
    ]


def test_the_id_map_prefixes_are_read_from_its_prefix_table() -> None:
    text = (_repo_root() / ID_MAP).read_text(encoding="utf-8")
    prefixes = map_prefixes(text)
    assert {"SCRIBE", "MARSHL", "CUTOVR", "STEWRD"} <= prefixes, prefixes
    assert len(prefixes) == text.split("\ncapabilities:", 1)[0].count("\n  - prefix: ")
    assert map_prefixes('prefixes:\n  - prefix: "ONE"\ncapabilities:\n  - prefix: "TWO"\n') == {"ONE"}


def test_the_page_line_guard_names_a_prefix_the_id_map_lacks() -> None:
    """The prefix clause runs over the 44.6 files too (SCRIBE-CAP-27 tags it for Stories 44.5 and 44.6)."""
    assert instruction_line_breaks(_LIVE_AGENTS, "# Page\n\nSCRIBE-CAP-27\n", _LIVE_NOTES, {}, _FIXTURE_PREFIXES) == []
    assert instruction_line_breaks(_LIVE_AGENTS, "# Page\n\nFOO-CAP-1\n", _LIVE_NOTES, {}, _FIXTURE_PREFIXES) == [
        f"{ON_TRIGGER_PAGE}:3: cites FOO-CAP-1 with a prefix {ID_MAP} does not hold"
    ]


def ladder_breaks(agents_text: str) -> list[str]:
    """Guideline 6's ladder, as marshal's one status table states it: `built` sits between `in-review` and `done`."""
    section = _section_named(agents_text, "Behavioural guidelines")
    item = next((line for line in (section or "").splitlines() if line.startswith("6. ")), None)
    if item is None:
        return ["§ Behavioural guidelines has no item 6"]
    if not LADDER_TAIL.search(item):
        return ["guideline 6's ladder lacks `built` between `in-review` and `done`"]
    return []


def test_guideline_six_ends_at_built_then_done() -> None:
    assert ladder_breaks(_agents_md().read_text(encoding="utf-8")) == []


_GUIDELINES = (
    "## Behavioural guidelines (every harness)\n\n5. **Dream to code**: a line.\n"
    "6. **State over action**: `draft → ready-for-dev → in-progress → in-review → built → done`.\n"
    "7. **Ledgers**: a line.\n"
)


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        (_GUIDELINES, []),
        (
            _GUIDELINES.replace(" → built", ""),
            ["guideline 6's ladder lacks `built` between `in-review` and `done`"],
        ),
        (
            _GUIDELINES.replace("in-review → built → done", "in-review → done → built"),
            ["guideline 6's ladder lacks `built` between `in-review` and `done`"],
        ),
        (_GUIDELINES.replace("6. **State", "8. **State"), ["§ Behavioural guidelines has no item 6"]),
    ],
    ids=["clean", "built-dropped", "built-after-done", "no-item-6"],
)
def test_ladder_guard_names_each_break(text: str, expected: list[str]) -> None:
    assert ladder_breaks(text) == expected


def test_ladder_guard_reads_only_item_six() -> None:
    """Item 7 carrying the full ladder does not stand in for item 6."""
    moved = _GUIDELINES.replace(" → built", "").replace(
        "7. **Ledgers**: a line.", "7. **Ledgers**: in-review → built → done."
    )
    assert ladder_breaks(moved) == ["guideline 6's ladder lacks `built` between `in-review` and `done`"]


#: The v6 files the card's item 8 no longer names as not to hand-edit (SCRIBE-CAP-27; ruling (n)).
CARD_ITEM_EIGHT_RETIRED = ("SPEC.md", "sprint-status-ledger.yaml")


def card_item_eight_breaks(card: str) -> list[str]:
    """The card's item 8 names `bmad-agent-po` and neither v6 file."""
    item = next((text for number, text in re.findall(r"^(\d+)\. (.+)$", card, re.M) if number == "8"), None)
    if item is None:
        return ["the invariants card has no item 8"]
    breaks = [] if "`bmad-agent-po`" in item else ["the card's item 8 does not name `bmad-agent-po`"]
    return breaks + [
        f"the card's item 8 names `{name}` as a file not to hand-edit"
        for name in CARD_ITEM_EIGHT_RETIRED
        if name in item
    ]


def test_card_item_eight_names_bmad_agent_po_and_no_v6_file() -> None:
    assert card_item_eight_breaks(_card_text()) == []


_ITEM_EIGHT = (
    "7. Run a suite.\n8. Never hand-edit a container ticket's requirement or invariant lines or the `bmad:context` "
    "block; change a ticket's lines through `bmad-agent-po`, which records the decision in its `.memlog.md` first.\n"
    "9. Review elsewhere.\n"
)


@pytest.mark.parametrize(
    ("card", "expected"),
    [
        (_ITEM_EIGHT, []),
        (
            _ITEM_EIGHT.replace("`bmad-agent-po`", "the product owner"),
            ["the card's item 8 does not name `bmad-agent-po`"],
        ),
        (
            _ITEM_EIGHT.replace("a container ticket's", "`SPEC.md`, a container ticket's"),
            ["the card's item 8 names `SPEC.md` as a file not to hand-edit"],
        ),
        (
            _ITEM_EIGHT.replace("or the `bmad:context`", "or `sprint-status-ledger.yaml` or the `bmad:context`"),
            ["the card's item 8 names `sprint-status-ledger.yaml` as a file not to hand-edit"],
        ),
        (_ITEM_EIGHT.replace("8. Never", "8 Never"), ["the invariants card has no item 8"]),
    ],
    ids=["clean", "no-bmad-agent-po", "names-spec-md", "names-the-sprint-ledger", "no-item-8"],
)
def test_card_item_eight_guard_names_each_break(card: str, expected: list[str]) -> None:
    assert card_item_eight_breaks(card) == expected


_KEPT_ROT = "## Read on trigger\n\n| When | Read |\n|---|---|\n| {cell} | x |\n| index | `{page}` |\n\n## Next\n"


@pytest.mark.parametrize(
    ("old", "new"), list(KEPT_WHEN_REWORDINGS.items()), ids=["cfe-scripts", "conda-forge-planning"]
)
def test_a_kept_cell_moves_only_by_its_recorded_rewording(old: str, new: str) -> None:
    """Unchanged or as recorded, a kept cell is kept; any other wording, the other cell's among them, is named."""
    other = next(v for k, v in KEPT_WHEN_REWORDINGS.items() if k != old)
    for cell, expected in (
        (old, []),
        (new, []),
        (f"{new}, reworded again", [f"kept row dropped or reworded: {old}"]),
        (other, [f"kept row dropped or reworded: {old}"]),
    ):
        assert on_trigger_breaks(_KEPT_ROT.format(cell=cell, page=ON_TRIGGER_PAGE), [old], _PAGE) == expected, cell


def test_each_recorded_rewording_rewords_a_kept_cell_once() -> None:
    """Two rewordings, each of a different cell, neither the identity: the Story's two recorded moves."""
    assert len(KEPT_WHEN_REWORDINGS) == 2
    assert all(old != new for old, new in KEPT_WHEN_REWORDINGS.items())
    assert len(set(KEPT_WHEN_REWORDINGS.values())) == 2


# ---------------------------------------------------------------- Story 46.4: the team-memory index in every harness
# Story 46.4 (SCRIBE-CAP-42; operator ruling 2026-12-19 (ek), principle P1): the team-memory index reaches each
# harness through the surface that harness loads without being asked. `scripts/harness_projection.py` holds one row
# for each of the seven harnesses the module set names (SKILL_DIRS; the Skills CLI is given three ids for them,
# STEWRD-CAP-213), each naming its surface and the vendor behaviour it rests on, with the level the repository can
# claim, or the reason it has none (Codex). The generator's own check exits 1 on a copy that is missing, differs from a
# fresh render or is untracked; these cases hold the table's shape and hold each copy to the same render, so a row with
# neither a surface nor a reason, or a copy that drifted, reds the scribe suite as well as the generator.

INDEX_KINDS = ("import", "rendered-file", "rendered-block", "none")
INDEX_LEVELS = ("documented", "live-verified")
_RENDERED_KINDS = ("rendered-file", "rendered-block")
_MD_LINK = re.compile(r"\]\(([^)\s]+)\)")


def harness_row_breaks(row) -> list[str]:  # noqa: ANN001 -- the generator's row type, loaded from its file
    """How a row of the generator's table misses its shape: a kind it does not know, neither a surface nor a reason
    (or a surface on a row of kind `none`, or no surface on a row that renders), an import row whose line is not a bare
    `@` line, no vendor behaviour, no documentation address, or a level that is not one of `INDEX_LEVELS`."""
    who = row.harness
    breaks: list[str] = []
    if row.kind not in INDEX_KINDS:
        breaks.append(f"{who}: kind {row.kind!r} is not one of {INDEX_KINDS}")
    if not row.surface and not row.reason:
        breaks.append(f"{who}: names neither a surface nor a reason")
    elif row.kind == "none" and (row.surface or not row.reason):
        breaks.append(f"{who}: a row of kind none names a reason and no surface")
    elif row.kind in ("import", *_RENDERED_KINDS) and not row.surface:
        breaks.append(f"{who}: a row of kind {row.kind} names a surface")
    if row.kind == "import" and not row.line.startswith("@"):
        breaks.append(f"{who}: an import row names the bare `@` line it needs")
    if not row.basis.strip():
        breaks.append(f"{who}: names no vendor behaviour")
    if not row.source.startswith("https://"):
        breaks.append(f"{who}: names no documentation address")
    if row.level not in INDEX_LEVELS:
        breaks.append(f"{who}: level {row.level!r} is not one of {INDEX_LEVELS}")
    return breaks


def index_copy_breaks(row, copy_text: str | None, index_text: str, tracked: Iterable[str]) -> list[str]:  # noqa: ANN001
    """How a harness's copy of the index misses its row: the surface is not tracked, is missing, an import file lacks
    the bare line, or a rendered copy differs from a fresh render of the index."""
    if row.kind == "none":
        return []
    who = f"{row.harness}: {row.surface}"
    breaks = [] if row.surface in set(tracked) else [f"{who} is not tracked"]
    if copy_text is None:
        return [*breaks, f"{who} is missing"]
    projection = _projection()
    if row.kind == "import":
        if not projection.import_present(copy_text, row.line):
            breaks.append(f"{who} does not carry the bare line {row.line}")
    elif projection.render_copy(row, copy_text, index_text) != copy_text:
        breaks.append(f"{who} differs from a fresh render of the index")
    return breaks


def dangling_links(text: str, root: Path) -> list[str]:
    """The markdown link targets of a rendered copy that do not resolve from the repository root."""
    targets = [t.split("#", 1)[0] for t in _MD_LINK.findall(text) if not re.match(r"[a-z][a-z0-9+.-]*:|#", t)]
    return [t for t in targets if t and not (root / t).exists()]


def _index_text() -> str:
    return (_repo_root() / _projection().TEAM_MEMORY_INDEX).read_text(encoding="utf-8")


def _copy_text(rel: str) -> str | None:
    path = _repo_root() / rel
    return path.read_text(encoding="utf-8") if path.is_file() else None


def test_the_generator_table_holds_a_row_for_each_harness_the_skills_cli_installs_for() -> None:
    rows = list(getattr(_projection(), "INDEX_ROWS", ()))
    names = [row.harness for row in rows]
    assert sorted(names) == sorted(SKILL_DIRS), f"INDEX_ROWS names {sorted(names)}, not the seven of SKILL_DIRS"


@pytest.mark.parametrize("harness", list(SKILL_DIRS))
def test_each_harness_row_names_a_surface_or_a_reason(harness: str) -> None:
    breaks = harness_row_breaks(_index_row(harness))
    assert not breaks, "; ".join(breaks)


@pytest.mark.parametrize(
    ("harness", "mutation", "expected"),
    [
        ("cursor", lambda row: row._replace(surface="", reason=""), "names neither a surface nor a reason"),
        ("codex", lambda row: row._replace(reason=""), "names neither a surface nor a reason"),
        ("codex", lambda row: row._replace(surface=".cursor/rules/x.mdc"), "names a reason and no surface"),
        ("cursor", lambda row: row._replace(surface="", reason="no surface"), "names a surface"),
        ("cursor", lambda row: row._replace(kind="bogus"), "is not one of"),
        ("claude-code", lambda row: row._replace(line="MEMORY.md"), "bare `@` line"),
        ("cursor", lambda row: row._replace(basis=""), "names no vendor behaviour"),
        ("cursor", lambda row: row._replace(source="docs"), "names no documentation address"),
        ("cursor", lambda row: row._replace(level="claimed"), "level 'claimed'"),
    ],
    ids=[
        "neither",
        "codex-without-a-reason",
        "none-with-a-surface",
        "render-without-a-surface",
        "unknown-kind",
        "import-without-at",
        "no-basis",
        "no-address",
        "unknown-level",
    ],
)
def test_the_row_guard_reds_each_planted_break(harness: str, mutation: Callable, expected: str) -> None:  # type: ignore[type-arg]
    row = _index_row(harness)
    assert harness_row_breaks(row) == []
    assert any(expected in b for b in harness_row_breaks(mutation(row))), harness_row_breaks(mutation(row))


@pytest.mark.parametrize("harness", list(SKILL_DIRS))
def test_each_harness_copy_is_tracked_and_matches_a_fresh_render_of_the_index(harness: str) -> None:
    row = _index_row(harness)
    breaks = index_copy_breaks(row, _copy_text(row.surface) if row.surface else None, _index_text(), _tracked_paths())
    assert not breaks, "; ".join(breaks)


def test_the_shared_cursor_copy_serves_cursor_and_devin() -> None:
    """Devin's command-line agent reads `.cursor/rules/*.mdc` (an `alwaysApply: true` rule is always active), so its
    row names the one copy Cursor's row names rather than a second file."""
    assert _index_row("devin").surface == _index_row("cursor").surface == ".cursor/rules/team-memory-index.mdc"


@pytest.mark.parametrize("harness", ["cursor", "devin", "github-copilot"])
def test_a_rendered_copy_links_resolve_from_the_repository_root(harness: str) -> None:
    row = _index_row(harness)
    text = _copy_text(row.surface) or ""
    assert _MD_LINK.findall(text), f"{row.surface} carries no link; the index's hub links are what the copy is for"
    assert dangling_links(text, _repo_root()) == []


def test_the_link_guard_reds_a_link_that_does_not_resolve_from_the_root() -> None:
    root = _repo_root()
    text = _copy_text(_index_row("cursor").surface) or ""
    assert dangling_links(text, root) == []
    assert dangling_links(text + "\n- [Gone](hubs/not-a-hub.md)\n", root) == ["hubs/not-a-hub.md"]
    assert dangling_links(text + "\n- [Site](https://example.com/a.md) [Top](#top)\n", root) == []


@pytest.mark.parametrize(
    ("harness", "mutation", "tracked_drop", "expected"),
    [
        ("cursor", lambda text, row: text + "An extra line.\n", False, "differs from a fresh render of the index"),
        (
            "cursor",
            lambda text, row: text.replace("alwaysApply: true", "alwaysApply: false"),
            False,
            "differs from a fresh render of the index",
        ),
        ("devin", lambda text, row: text + "An extra line.\n", False, "differs from a fresh render of the index"),
        (
            "github-copilot",
            lambda text, row: text.replace(_projection().BLOCK_END, "An extra line.\n" + _projection().BLOCK_END),
            False,
            "differs from a fresh render of the index",
        ),
        (
            "github-copilot",
            lambda text, row: text.split(_projection().BLOCK_BEGIN)[0],
            False,
            "differs from a fresh render of the index",
        ),
        ("claude-code", lambda text, row: text.replace(row.line, ""), False, "does not carry the bare line"),
        ("gemini-cli", lambda text, row: text.replace(row.line, ""), False, "does not carry the bare line"),
        ("antigravity", lambda text, row: text.replace(row.line, ""), False, "does not carry the bare line"),
        ("cursor", lambda text, row: text, True, "is not tracked"),
        ("github-copilot", lambda text, row: text, True, "is not tracked"),
        ("gemini-cli", lambda text, row: text, True, "is not tracked"),
    ],
    ids=[
        "cursor-extra-line",
        "cursor-always-apply-off",
        "devin-extra-line",
        "copilot-block-edited",
        "copilot-block-gone",
        "claude-import-gone",
        "gemini-import-gone",
        "antigravity-include-gone",
        "cursor-untracked",
        "copilot-untracked",
        "gemini-untracked",
    ],
)
def test_the_copy_guard_reds_each_planted_break(
    harness: str,
    mutation: Callable,
    tracked_drop: bool,
    expected: str,  # type: ignore[type-arg]
) -> None:
    """A copy that differs from a fresh render of the index, an import file missing its bare line and a surface git
    does not track each red the guard, the live copy being clean."""
    row = _index_row(harness)
    text = _copy_text(row.surface) or ""
    tracked = _tracked_paths()
    assert index_copy_breaks(row, text, _index_text(), tracked) == []
    kept = [p for p in tracked if p != row.surface] if tracked_drop else tracked
    breaks = index_copy_breaks(row, mutation(text, row), _index_text(), kept)
    assert any(expected in b for b in breaks), breaks
    assert index_copy_breaks(row, None, _index_text(), tracked)[-1].endswith("is missing")


@pytest.mark.parametrize("surface", ["CLAUDE.md", "GEMINI.md"])
def test_the_antigravity_include_is_written_only_as_the_include_line(surface: str) -> None:
    """Story 46.4 review L3: the `@[label](path)` form is Antigravity's include, and its documentation says nothing of
    code spans, so prose in an import file that writes the sequence (even in a code span) may be taken for an include of a
    file named `path`. The sequence `@[` appears on the row's own line and on no other line of either file."""
    text = (_repo_root() / surface).read_text(encoding="utf-8")
    own = [row.line for row in getattr(_projection(), "INDEX_ROWS", ()) if row.surface == surface and "@[" in row.line]
    assert [line.strip() for line in text.splitlines() if "@[" in line] == own


def test_codex_has_no_copy_and_names_why() -> None:
    """Codex reads one file for each directory and `AGENTS.md` has no room, so its row is a reason, not a copy."""
    row = _index_row("codex")
    assert row.kind == "none" and not row.surface and "AGENTS.md" in row.reason
    assert index_copy_breaks(row, None, _index_text(), []) == []


def test_the_index_text_is_in_neither_agents_md_nor_the_invariants_card() -> None:
    """Story 46.4 adds nothing to AGENTS.md past its 16,384-byte budget or to the card past its 2,048: the index is
    delivered through the surfaces above, and each of its hub lines appears in neither file."""
    hub_lines = [line.strip() for line in _index_text().splitlines() if line.startswith("- [")]
    assert hub_lines, "the index has no hub line to look for"
    for rel in ("AGENTS.md", INVARIANTS_CARD):
        text = (_repo_root() / rel).read_text(encoding="utf-8")
        assert [line for line in hub_lines if line in text] == [], rel
    assert len((_repo_root() / "AGENTS.md").read_bytes()) <= DEVIN_FILE_BYTES
    assert len((_repo_root() / INVARIANTS_CARD).read_bytes()) <= CARD_MAX_BYTES


# ---------------------------------------------------------------- Story 49.1: where a status sits, and `loop` parked
# Story 49.1 (SCRIBE-REQ-29, SCRIBE-CAP-27; operator ruling 2026-12-24, 'Reword both (Recommended)'): a build may
# record a Story's status in its result file, and `marshal factory loop` refuses while marshal's loop homes are parked
# (MARSHL-CAP-309). So no live instruction line says a status is the plan's alone without naming the result file, and
# none names the `loop` verb without saying that the verb is parked. The package READMEs and the team memory are held
# to the first rule too. No how-to or explanation page is: this module's CI job does not fire on them. A sentence wraps
# over lines on the on-trigger page and in `CLAUDE.md`, so each list item, table row or paragraph is read whole. The
# Story that un-parks the loop homes removes the `loop` rule.

PLAN_FILE_NAME = "story-<slug>-plan.md"
RESULT_FILE_NAME = "story-<slug>-result.md"
_ONLY_STATUS = re.compile(r"\bonly status\b", re.I)
_NAMES_RESULT_FILE = re.compile(r"-result\.md|\bresult file\b", re.I)
#: The other ways a line has said a status is the plan's alone: "a Story's status is its plan's", "... is the `status:`
#: of its plan", "... kept in its plan", "it moves on the plan". Story 49.1's review found seven live lines like these.
_STATUS_IS_THE_PLANS = re.compile(
    r"\b(?:stor(?:y|ies)|ticket)(?:'s|s')?\s+(?:status|state)\s+(?:is\s+kept\s+in|is|kept\s+in|sits\s+in|lives\s+in)\s+"
    r"(?:the\s+`status:?`?\s+(?:of|in)\s+)?(?:its|the|a)\s+plan\b"
    r"|\bit\s+moves\s+on\s+(?:its|the)\s+plan\b",
    re.I,
)
_LOOP_VERB = re.compile(r"\bfactory loop\b|`loop`")
#: "parked" said of the verb itself: right after it (an aside, a "which is" clause or one appositive may stand between),
#: or "parked with" it. A "parked" that is only near, about another tool or another clause, does not count.
_LOOP_SAID_PARKED = re.compile(
    r"(?:\bfactory loop\b|`loop\b)`?"
    r"(?:\s*\([^()]*\))?"
    r"(?:,?\s+which\s+(?:is|stays|remains)\s+parked\b|(?:,[^,;.]*,)?\s+(?:is|stays|remains)\s+parked\b)"
    r"|\bparked\s+with\s+`?(?:marshal\s+)?(?:factory\s+)?loop\b",
    re.I,
)
_BLOCK_OPENER = re.compile(r"^\s*(?:[-*+] |\d+\. |#|\|)")


def _blocks(numbered: Iterable[tuple[int, str]]) -> list[tuple[int, str]]:
    """Each list item, table row or paragraph as one line of text, with the number of its first line."""
    blocks: list[tuple[int, list[str]]] = []
    last = None
    for n, line in numbered:
        if line.strip():
            # A gap in the numbering is a fenced-off region or the frontmatter: it ends the block too.
            if last is None or n != last + 1 or _BLOCK_OPENER.match(line):
                blocks.append((n, []))
            blocks[-1][1].append(line.strip())
            last = n
        else:
            last = None
    return [(n, " ".join(lines)) for n, lines in blocks]


def status_breaks(rel: str, numbered: Iterable[tuple[int, str]]) -> list[str]:
    """Each block that says where a status sits, the plan alone, and does not name the result file."""
    problems: list[str] = []
    for n, block in _blocks(numbered):
        if _NAMES_RESULT_FILE.search(block):
            continue
        if _ONLY_STATUS.search(block):
            problems.append(f'{rel}:{n}: says "only status" and does not name the result file')
        if _STATUS_IS_THE_PLANS.search(block):
            problems.append(f"{rel}:{n}: says a status is its plan's and does not name the result file")
    return problems


def status_and_loop_breaks(rel: str, numbered: Iterable[tuple[int, str]]) -> list[str]:
    """`status_breaks`, then each block that names the `loop` verb and does not say it is parked."""
    lines = list(numbered)
    problems = status_breaks(rel, lines)
    for n, block in _blocks(lines):
        if _LOOP_VERB.search(block) and not _LOOP_SAID_PARKED.search(block):
            problems.append(f"{rel}:{n}: names the loop verb and does not say it is parked")
    return problems


def status_texts(root: Path) -> dict[str, list[tuple[int, str]]]:
    """The live files outside the instruction surfaces that say where a status sits and that this module's CI job
    fires on: each package's README and the team memory."""
    readmes = sorted((root / "src" / "shared" / "packages").glob("pyforge-*/README.md"))
    texts = {readme.relative_to(root).as_posix(): live_lines(readme.read_text(encoding="utf-8")) for readme in readmes}
    return texts | memory_texts(root)


def test_no_readme_or_memory_record_says_a_status_is_only_its_plans() -> None:
    texts = status_texts(_repo_root())
    for prefix in ("src/shared/packages/", ".agents/memory/feedback/"):
        assert any(rel.startswith(prefix) for rel in texts), prefix
    problems = [problem for rel, numbered in texts.items() for problem in status_breaks(rel, numbered)]
    assert problems == [], "\n".join(problems)


def test_no_live_instruction_line_names_an_old_status_holder_or_offers_loop() -> None:
    root = _repo_root()
    surfaces = dict.fromkeys((*INSTRUCTION_FILES, *PER_HARNESS_FILES, ON_TRIGGER_PAGE, NOTES_PAGE))
    problems = [
        problem
        for rel in surfaces
        for problem in status_and_loop_breaks(rel, live_lines((root / rel).read_text(encoding="utf-8")))
    ]
    assert problems == [], "\n".join(problems)


def test_dream_first_items_name_the_result_file_and_say_loop_is_parked() -> None:
    section = _section_named(_agents_md().read_text(encoding="utf-8"), "Dream-first workflow")
    assert section is not None, "AGENTS.md has no Dream-first workflow section"
    items = dict(_PAGE_ITEM.findall(section))
    assert PLAN_FILE_NAME in items["2"] and RESULT_FILE_NAME in items["2"], items["2"]
    assert _LOOP_SAID_PARKED.search(items["3"]), items["3"]


_NO_RESULT = 'says "only status" and does not name the result file'
_NOT_PARKED = "names the loop verb and does not say it is parked"
_PLANS_STATUS = "says a status is its plan's and does not name the result file"


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("2. A Story's plan, `story-<slug>-plan.md`, holds its only status.", [f"f:1: {_NO_RESULT}"]),
        ("  the Story, whose plan's own `status` is the only\n  status.", [f"f:1: {_NO_RESULT}"]),
        ("3. Run a story with `marshal factory dispatch` or `loop`.", [f"f:1: {_NOT_PARKED}"]),
        ("`marshal factory loop` drives a whole epic.", [f"f:1: {_NOT_PARKED}"]),
        ("- `marshal factory loop` is\n  parked.", []),
        ("1. Use `loop`.\n2. The loop homes are parked.", [f"f:1: {_NOT_PARKED}"]),
        ("Use `loop`.\n\nThe loop homes are parked.", [f"f:1: {_NOT_PARKED}"]),
        ("`marshal factory loop` also works; `bmad-loop` is parked.", [f"f:1: {_NOT_PARKED}"]),
        ("`marshal factory loop` is not parked.", [f"f:1: {_NOT_PARKED}"]),
        ("`marshal factory loop`, unlike `bmad-loop`, which is parked, works.", [f"f:1: {_NOT_PARKED}"]),
        ("Run `marshal factory loop`, the multi-story path, is parked.", []),
        ("`bmad-loop` drains an epic. Parked with `factory loop`.", []),
        ("Its only status sits in its plan, or in `story-<slug>-result.md`.", []),
        ("A Story's status is the `status:` of its plan, under the station's folder.", [f"f:1: {_PLANS_STATUS}"]),
        ("a story's status is its plan's `status:` in the tree.", [f"f:1: {_PLANS_STATUS}"]),
        ("a ticket's status is its plan's frontmatter in the\nprogram tree.", [f"f:1: {_PLANS_STATUS}"]),
        ("A Story's status is never written there: it moves on the plan in Tier 2.", [f"f:1: {_PLANS_STATUS}"]),
        ("each story's state is its plan's `status` in the store.", [f"f:1: {_PLANS_STATUS}"]),
        ("The work is specified, and each story's status kept in its plan.", [f"f:1: {_PLANS_STATUS}"]),
        ("A Story's status is its plan's, or its result file's where it has no plan.", []),
    ],
    ids=[
        "plan-only",
        "wrapped-only-status",
        "loop-offered",
        "factory-loop-offered",
        "wrapped-parked",
        "parked-in-the-next-item",
        "parked-in-the-next-paragraph",
        "parked-said-of-another-thing",
        "not-parked",
        "parked-said-of-another-verb",
        "parked-after-an-appositive",
        "parked-with-loop",
        "result-file-named",
        "status-of-its-plan",
        "status-is-its-plans",
        "wrapped-tickets-status",
        "moves-on-the-plan",
        "state-is-its-plans",
        "status-kept-in-its-plan",
        "plans-or-result-files",
    ],
)
def test_status_and_loop_guard_names_each_break(text: str, expected: list[str]) -> None:
    assert status_and_loop_breaks("f", _numbered(text)) == expected


# Guidelines 6 and 7 say which file a harness run writes. Operator ruling 2026-12-24, 'Reword it too (Recommended)':
# guideline 6 says the status moves in the Story's plan or result file, in the words item 2 of the Dream-first workflow
# uses, and guideline 7 follows where it says "change the plan". So each of the two, on `AGENTS.md` and in its longer
# form, names the result file.
STATUS_GUIDELINES = ("6", "7")


def guideline_status_breaks(rel: str, text: str) -> list[str]:
    """Each of guidelines 6 and 7 that is missing, or that does not name the result file."""
    section = _section_named(text, "Behavioural guidelines")
    items = {block.split(".", 1)[0]: block for _, block in _blocks(_numbered(section or ""))}
    problems: list[str] = []
    for number in STATUS_GUIDELINES:
        if number not in items:
            problems.append(f"{rel}: § Behavioural guidelines has no item {number}")
        elif not _NAMES_RESULT_FILE.search(items[number]):
            problems.append(f"{rel}: guideline {number} does not name the result file")
    return problems


def test_guidelines_six_and_seven_name_the_result_file() -> None:
    surfaces = {"AGENTS.md": _agents_md(), ON_TRIGGER_PAGE: _repo_root() / ON_TRIGGER_PAGE}
    problems = [
        problem
        for rel, path in surfaces.items()
        for problem in guideline_status_breaks(rel, path.read_text(encoding="utf-8"))
    ]
    assert problems == [], "\n".join(problems)


_SIX_PLAN_ONLY = "6. **State over action**: a harness run reports by moving its plan's `status`."
_SIX_BOTH = (
    "6. **State over action**: a harness run reports by moving the Story's `status`, in its plan where it has one, "
    "else in its result file."
)
_SEVEN_PLAN_ONLY = "7. **Harness-owned ledgers are read-only**: inside a run, change the plan, never what it writes."
_SEVEN_BOTH = (
    "7. **Harness-owned ledgers are read-only**: inside a run, change the Story's plan where it has one, else its "
    "result file, never what it writes."
)
_SIX_PLAN_ONLY_WRAPPED = (
    "6. **State over action** — when a harness drives, report progress by moving the plan's\n"
    "   frontmatter `status`; not by narrating in chat."
)
_SEVEN_PLAN_ONLY_WRAPPED = (
    "7. **Harness-owned ledgers are read-only** — never write what it writes (a plan's `done`); change the plan\n"
    "   and let the harness reconcile."
)


def _guideline_no_result(number: str) -> str:
    return f"f: guideline {number} does not name the result file"


@pytest.mark.parametrize(
    ("items", "expected"),
    [
        ((_SIX_BOTH, _SEVEN_BOTH), []),
        ((_SIX_PLAN_ONLY, _SEVEN_BOTH), [_guideline_no_result("6")]),
        ((_SIX_BOTH, _SEVEN_PLAN_ONLY), [_guideline_no_result("7")]),
        ((_SIX_PLAN_ONLY_WRAPPED, _SEVEN_BOTH), [_guideline_no_result("6")]),
        ((_SIX_BOTH, _SEVEN_PLAN_ONLY_WRAPPED), [_guideline_no_result("7")]),
        ((_SIX_BOTH,), ["f: § Behavioural guidelines has no item 7"]),
    ],
    ids=["both-named", "six-plan-only", "seven-plan-only", "six-wrapped", "seven-wrapped", "item-dropped"],
)
def test_result_file_guideline_guard_names_each_break(items: tuple[str, ...], expected: list[str]) -> None:
    text = "## Behavioural guidelines (every harness)\n\n" + "\n".join(items) + "\n\n## Next\n\nThe result file.\n"
    assert guideline_status_breaks("f", text) == expected


# ---------------------------------------------------------------- Story 72.1: the CI merge gate
# SCRIBE-CAP-52: AGENTS.md, the invariants card and the preflight how-to pages name green required CI
# checks as the merge bar and PYFORGE_PREFLIGHT=off|touched|full as the local preflight switch. The
# pyforge/preflight-full receipt is optional local evidence. The bmad:context markers stay.

CI_MERGE_BAR = "green required CI checks"
PREFLIGHT_SWITCH = "PYFORGE_PREFLIGHT=off|touched|full"
STALE_MERGE_BAR = "The merge bar is a local"
STALE_CI_TICK = "a green CI tick is not evidence"
OPTIONAL_RECEIPT = "optional"
PREFLIGHT_HOWTO_PAGES = (
    "docs/how-to/run-and-read-pr-preflight.md",
    "docs/how-to/work-from-a-fresh-clone.md",
    "docs/how-to/run-a-deferral-burn-down.md",
)


def test_agents_md_names_green_required_ci_checks_as_the_merge_bar() -> None:
    from pyforge.scribe.gate_flags import instruction_parity_requires_ci_merge_bar

    if not instruction_parity_requires_ci_merge_bar():
        return
    text = _agents_md().read_text(encoding="utf-8")
    assert CI_MERGE_BAR in text, "AGENTS.md must name green required CI checks as the merge bar"
    assert STALE_MERGE_BAR not in text, "AGENTS.md still names a local merge bar"
    assert STALE_CI_TICK not in text, "AGENTS.md still says a green CI tick is not evidence"


def test_agents_md_names_the_local_preflight_switch() -> None:
    from pyforge.scribe.gate_flags import instruction_parity_requires_ci_merge_bar

    if not instruction_parity_requires_ci_merge_bar():
        return
    text = _agents_md().read_text(encoding="utf-8")
    assert PREFLIGHT_SWITCH in text, f"AGENTS.md must name {PREFLIGHT_SWITCH}"


def test_invariants_card_and_projection_name_the_same_bar_and_switch() -> None:
    from pyforge.scribe.gate_flags import instruction_parity_requires_ci_merge_bar

    if not instruction_parity_requires_ci_merge_bar():
        return
    card = _card_text()
    rule = (_repo_root() / CURSOR_INVARIANTS_RULE).read_text(encoding="utf-8")
    for label, text in (("card", card), ("projection", rule)):
        assert CI_MERGE_BAR in text, f"the {label} must name green required CI checks as the merge bar"
        assert PREFLIGHT_SWITCH in text, f"the {label} must name {PREFLIGHT_SWITCH}"
        assert "PYFORGE_PREFLIGHT_SCOPE=full" not in text, (
            f"the {label} still requires a full pr-preflight before a push"
        )


@pytest.mark.parametrize("rel", PREFLIGHT_HOWTO_PAGES)
def test_preflight_howto_pages_describe_the_switch_and_the_optional_receipt(rel: str) -> None:
    from pyforge.scribe.gate_flags import instruction_parity_requires_ci_merge_bar

    if not instruction_parity_requires_ci_merge_bar():
        return
    text = (_repo_root() / rel).read_text(encoding="utf-8")
    assert PREFLIGHT_SWITCH in text, f"{rel} must describe {PREFLIGHT_SWITCH}"
    lowered = text.lower()
    assert OPTIONAL_RECEIPT in lowered and "receipt" in lowered, f"{rel} must describe the optional receipt"


def test_agents_md_keeps_the_bmad_context_markers() -> None:
    text = _agents_md().read_text(encoding="utf-8")
    assert text.count("<!-- bmad:context -->") == 1
    assert text.count("<!-- /bmad:context -->") == 1


# ---------------------------------------------------------------- Story 72.3: the gate switches
# SCRIBE-CAP-52: AGENTS.md names each gate's binary on/off switch read from main, and that GitHub
# workflow triggers decide when work runs. The invariants card and its Cursor projection state the
# same gate-switch rule. The bmad:context markers stay.

GATE_SWITCH_RULE = "each gate sits behind a binary on/off switch read from `main`"
WORKFLOW_TRIGGERS_RULE = "GitHub workflow triggers decide when work runs"


def test_agents_md_names_the_binary_gate_switch() -> None:
    from pyforge.scribe.gate_flags import instruction_parity_requires_ci_merge_bar

    if not instruction_parity_requires_ci_merge_bar():
        return
    text = _agents_md().read_text(encoding="utf-8")
    assert GATE_SWITCH_RULE in text.casefold(), f"AGENTS.md must say that {GATE_SWITCH_RULE}"


def test_agents_md_names_github_workflow_triggers() -> None:
    from pyforge.scribe.gate_flags import instruction_parity_requires_ci_merge_bar

    if not instruction_parity_requires_ci_merge_bar():
        return
    text = _agents_md().read_text(encoding="utf-8")
    assert WORKFLOW_TRIGGERS_RULE in text, f"AGENTS.md must say that {WORKFLOW_TRIGGERS_RULE}"


def test_invariants_card_and_projection_name_the_same_gate_switch_rule() -> None:
    from pyforge.scribe.gate_flags import instruction_parity_requires_ci_merge_bar

    if not instruction_parity_requires_ci_merge_bar():
        return
    card = _card_text()
    rule = (_repo_root() / CURSOR_INVARIANTS_RULE).read_text(encoding="utf-8")
    for label, text in (("card", card), ("projection", rule)):
        assert GATE_SWITCH_RULE in text.casefold(), f"the {label} must state that {GATE_SWITCH_RULE}"


def test_agents_md_keeps_the_bmad_context_markers_for_gate_switches() -> None:
    from pyforge.scribe.gate_flags import instruction_parity_requires_ci_merge_bar

    if not instruction_parity_requires_ci_merge_bar():
        return
    text = _agents_md().read_text(encoding="utf-8")
    assert text.count("<!-- bmad:context -->") == 1
    assert text.count("<!-- /bmad:context -->") == 1
