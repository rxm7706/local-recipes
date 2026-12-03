"""Story 19.1 / spec-pyforge-scribe CAP-27 -- the session contract reaches every harness from one file.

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
import json
import os
import re
import stat
import subprocess
import sys
from collections.abc import Callable
from pathlib import Path

import pytest

# Story 33.1 (spec-pyforge-scribe CAP-31, relay of spec-pyforge-steward:CAP-175): the module reads the repository
# outside this package, so it runs in the live-tree half. It resolves the root lazily: with the package copied alone
# the module still imports (and is deselected); a test run there fails on the missing root, never skips.
pytestmark = pytest.mark.live_tree


@functools.cache
def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".claude" / "skills").is_dir():
            return candidate
    raise AssertionError("could not locate repo root (pixi.toml + .claude/skills)")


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
_MEMORY_PATH = re.compile(r"`?(\.claude/memory/[A-Za-z0-9_./-]+\.md)`?")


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
    """DW-1-2-4: the team-memory import is a real line, and the file it names exists."""
    root = _repo_root()
    lines = _lines_outside_fences((root / "CLAUDE.md").read_text(encoding="utf-8"))
    assert "@.claude/memory/MEMORY.md" in [line.strip() for line in lines]
    assert (root / ".claude" / "memory" / "MEMORY.md").is_file()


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


@pytest.mark.parametrize("rel", POINTER_FILES)
def test_pointer_file_points_at_agents_md_and_stays_thin(rel: str) -> None:
    text = (_repo_root() / rel).read_text(encoding="utf-8")
    assert "AGENTS.md" in text, f"{rel} must point at AGENTS.md"
    n = len(text.splitlines())
    assert n <= POINTER_MAX_LINES, f"{rel} is {n} lines; a per-tool file is an addendum (<= {POINTER_MAX_LINES})"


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
    assert ".claude/memory/MEMORY.md" in text, "AGENTS.md must name the session-boot read"
    assert "scribe capture" in text, "AGENTS.md must name `scribe capture` as the way into team memory"
    assert "~/.claude/projects" in text, (
        "AGENTS.md must say the per-user auto-memory is outside the repo, so nobody cites it"
    )


def test_agents_md_states_the_session_close_ritual_with_hygiene() -> None:
    """Story 46.3 / spec-pyforge-marshal CAP-192: the close ritual is named once, in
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
        ".claude/skills/pyforge-marshal/0.1.3/pyforge-marshal/SKILL.md",
        ".claude/skills/pyforge-scribe/active/pyforge-scribe/SKILL.md",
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


# --- Story 19.3 (spec-pyforge-scribe CAP-29): Claude Code's built-in agents-md mod ---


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


# --- Story 20.1 (spec-pyforge-scribe CAP-30): the managed block carries no aspiration ---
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


# --- Story 23.2 (spec-pyforge-scribe CAP-32): the managed block types no derived count ---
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


# --- Story 23.2 (spec-pyforge-scribe CAP-27): the 2026-09-26 end state holds ---
#
# The SKF managed block lives in AGENTS.md only (scribe Story 23.1): CLAUDE.md carries none,
# skf exports to `other` only, and AGENTS.md says which runners carry governance-currency.
# skf 3.0 still lists `claude-code` in its platform codes, so a hand reinstall would put the
# block back into CLAUDE.md; steward's upgrade restores _bmad/skf/config.yaml, and this test
# reds the regression either way. That AGENTS.md carries the block is mason's assert
# (tests/meta/test_persona_consults_cfe.py), not repeated here.


def _skf_config() -> Path:
    return _repo_root() / "_bmad" / "skf" / "config.yaml"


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
            f"_bmad/skf/config.yaml ides is {skf_ides!r}, not ['other']; claude-code puts the block in CLAUDE.md"
        )
    bullet = _governance_currency_bullet(agents_md)
    for runner in ("`detectors-ci`", "`pr-preflight`"):
        if runner not in bullet:
            breaks.append(f"AGENTS.md's governance-currency line (Pre-PR item 10) does not name {runner} as a runner")
    return breaks


def _top_level_list(text: str, key: str) -> list[str] | None:
    """The block or flow list under a top-level ``key:`` of a flat YAML file, read with the stdlib (Story 23.2
    review follow-up: PyYAML is not a declared scribe dependency). ``None`` when the key is absent."""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if not line.startswith(f"{key}:"):
            continue
        rest = line[len(key) + 1 :].split("#", 1)[0].strip()
        if rest.startswith("[") and rest.endswith("]"):
            return [item.strip().strip("'\"") for item in rest[1:-1].split(",") if item.strip()]
        items: list[str] = []
        for follow in lines[i + 1 :]:
            stripped = follow.strip()
            if not stripped or stripped.startswith("#"):
                continue
            if not follow.startswith((" ", "\t")):
                break
            if stripped.startswith("- "):
                items.append(stripped[2:].split("#", 1)[0].strip().strip("'\""))
        return items
    return None


def _live_skf_end_state() -> tuple[str, object, str]:
    ides = _top_level_list(_skf_config().read_text(encoding="utf-8"), "ides")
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
FIRST_READ_CLAUSES = ("## Policy", "## Dream-first workflow", "The merge bar is a local")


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
    assert text.count(clause) == 1, f"{clause!r} must appear once in AGENTS.md"
    mutated = (text.replace(clause, "", 1) + "\n" + "x" * FIRST_READ_BYTES + "\n" + clause + "\n").encode("utf-8")

    assert first_read_gaps(mutated) == [clause]


# ---------------------------------------------------------------- Story 43.2: the invariants card
# Story 43.2 (spec-pyforge-scribe CAP-27 as amended 2026-11-30 under rulings D42 and D47; rulings D6, D31, D37):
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
    "Before any push, run the full local `pr-preflight` (`PYFORGE_PREFLIGHT_SCOPE=full`) to exit 0": (
        ("Pre-PR Pre-flight Checklist", "before any push"),
        ("Pre-PR Pre-flight Checklist", "PYFORGE_PREFLIGHT_SCOPE=full"),
    ),
    "Run a station's two suites in its own env (`-e pyforge-<station>`)": (
        ("Pre-PR Pre-flight Checklist", "Run both halves of the station's suite"),
        ("Pre-PR Pre-flight Checklist", "-e pyforge-<station>"),
    ),
    "put `TMPDIR` on disk (`~/.cache/pyforge-preflight-tmp`) before a full preflight": (
        ("Pre-PR Pre-flight Checklist", "~/.cache/pyforge-preflight-tmp"),
    ),
    "Never hand-edit `SPEC.md`, `sprint-status-ledger.yaml` or the `bmad:context` block": (
        ("Policy", "Never hand-edit a `SPEC.md`"),
        ("Policy", "Never hand-edit `sprint-status-ledger.yaml`"),
        ("Pre-PR Pre-flight Checklist", "refresh it with the skill, never by hand"),
    ),
    "append a memlog line and re-derive": (("Policy", "re-derive with `bmad-spec`"),),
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
# Story 43.1 (spec-pyforge-scribe CAP-27 and CAP-29 as amended 2026-11-30; rulings D6, D32, D48 worded by D52): the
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
        f"ruling D6 caps the root at {D6_MAX_BYTES} bytes and {D6_MAX_LINES} lines"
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
    problems += [f"kept row dropped or reworded: {cell}" for cell in kept_when if cell not in have]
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
    return problems


def _kept_when_cells() -> list[str]:
    """The nine ``When`` cells of the root's Read-on-trigger table at the branch's merge-base with ``origin/main``."""
    root = _repo_root()
    base = subprocess.run(
        ["git", "-C", str(root), "merge-base", "origin/main", "HEAD"], capture_output=True, text=True, check=True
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
    "## Index\n\n| When | Read |\n|---|---|\n| t | § S |\n| k | § Known pitfalls |\n| p | Pit one |\n\n"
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
        (_ROT, _PAGE.replace("| p | Pit one |\n", ""), ["index has no row for the pitfall Pit one"]),
    ],
    ids=[
        "clean",
        "no-page",
        "kept-row-dropped",
        "kept-row-reworded",
        "second-pointer",
        "section-unindexed",
        "pitfall-unindexed",
    ],
)
def test_on_trigger_guard_names_each_break(agents: str, page: str | None, expected: list[str]) -> None:
    assert on_trigger_breaks(agents, ["a", "b"], page) == expected
