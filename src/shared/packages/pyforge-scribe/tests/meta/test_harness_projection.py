"""Story 43.2 / SCRIBE-CAP-27 (rulings D6 and D42) -- the Cursor rule is rendered from the invariants card.
Story 46.4 / SCRIBE-CAP-42 (ruling (ek), principle P1) -- the team-memory index reaches every harness's always-on
surface from the same script.

``scripts/harness_projection.py`` renders ``.cursor/rules/invariants-card.mdc``: the card's body byte for byte under
``alwaysApply: true``, from ``.agents/rules/invariants-card.md``, and checks that the rule on disk still matches the
card. Since Story 46.4 it also renders the team-memory index into ``.cursor/rules/team-memory-index.mdc`` and into a
generated block of ``.github/copilot-instructions.md``, and checks that ``CLAUDE.md`` and ``GEMINI.md`` carry the
bare ``@`` import lines the table names. Story 44.7 retired its other half, the links it projected for 18 curated skills and the depth-1 station links
(rulings D11, D33 and D39): since steward Story 164.9 every skill is a real folder under the one real tree and each
harness folder holds the Skills CLI's links (operator rulings 2026-12-07 (x), 'Several harnesses'; (aa), 'All seven';
(bd), 'One real tree for everything'), and the parity module's skill guard reads that tree.

The module runs the script against the live tree and against planted fixture trees (exit 0 clean, 1 drift, 2 could
not run), so it is marked ``live_tree``.
"""

from __future__ import annotations

import importlib.util
import os
import re
import subprocess
import sys
from collections.abc import Callable
from pathlib import Path
from types import ModuleType

import pytest

pytestmark = pytest.mark.live_tree

CARD = ".agents/rules/invariants-card.md"
RULE = ".cursor/rules/invariants-card.mdc"
INDEX_RULE = ".cursor/rules/team-memory-index.mdc"
COPILOT = ".github/copilot-instructions.md"
#: A skills folder some harness scans; the script names none since Story 44.7.
_SKILLS_FOLDER = re.compile(r"\.(?:agents|claude|devin|cursor|github|codex|gemini)/skills\b")


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".agents" / "rules").is_dir():
            return candidate
    raise AssertionError("could not locate repo root (pixi.toml + .agents/rules)")


def _script() -> Path:
    return _repo_root() / "scripts" / "harness_projection.py"


def _run_generator(root: Path, *args: str, script: Path | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(script or _script()), "--root", str(root), *args],
        capture_output=True,
        text=True,
        check=False,
    )


def _projection(script: Path | None = None) -> ModuleType:
    """The generator's module, loaded from its file (from another copy of it when ``script`` is given)."""
    path = script or _script()
    name = f"harness_projection_under_test_{abs(hash(str(path)))}"
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


# ---------------------------------------------------------------- the live tree


def test_generator_check_is_clean() -> None:
    root = _repo_root()
    result = _run_generator(root)
    assert result.returncode == 0, (
        f"harness_projection.py check exit {result.returncode}:\n{result.stdout}{result.stderr}"
    )


def test_the_script_names_no_skills_folder() -> None:
    lines = _script().read_text(encoding="utf-8").splitlines()
    named = [f"line {n}: {line.strip()}" for n, line in enumerate(lines, start=1) if _SKILLS_FOLDER.search(line)]
    assert not named, "scripts/harness_projection.py names a skills folder:\n" + "\n".join(named)


# ---------------------------------------------------------------- fixture trees

_CARD_TEXT = """---
trigger: always_on
description: Fixture card.
---

# Fixture card

1. One rule; a second clause.
"""

#: A team-memory index shaped like the live one: relative hub links, a relative link to the folder's README, and a
#: line naming the folder in a code span.
_INDEX_TEXT = """# Team Memory Index

Checked-in team memory (`.agents/memory/`). Open `hubs/<name>.md` when its trigger fires.

## Feedback

- [Topic](hubs/topic.md) — when its trigger fires
- [Schema](README.md) — how records are written
"""
_CLAUDE_TEXT = "# Claude\n\n@AGENTS.md\n\n"
_GEMINI_TEXT = "# Gemini\n\nGemini-specific:\n- A hand-written line.\n\n"
_COPILOT_TEXT = "# GitHub Copilot — read AGENTS.md\n\nCopilot-specific:\n- A hand-written line.\n"


def _import_lines(module: ModuleType, surface: str) -> str:
    """The bare lines the generator's table names for one hand-written file, one per line."""
    return "".join(f"{row.line}\n" for row in module.INDEX_ROWS if row.kind == "import" and row.surface == surface)


def _memory_tree(root: Path, module: ModuleType) -> None:
    """The team-memory index and the three hand-written files the generator reads or extends, the two import files
    already carrying the lines the table names."""
    index = root / module.TEAM_MEMORY_INDEX
    index.parent.mkdir(parents=True, exist_ok=True)
    index.write_text(_INDEX_TEXT, encoding="utf-8")
    (root / "CLAUDE.md").write_text(_CLAUDE_TEXT + _import_lines(module, "CLAUDE.md"), encoding="utf-8")
    (root / "GEMINI.md").write_text(_GEMINI_TEXT + _import_lines(module, "GEMINI.md"), encoding="utf-8")
    (root / COPILOT).parent.mkdir(parents=True, exist_ok=True)
    (root / COPILOT).write_text(_COPILOT_TEXT, encoding="utf-8")


def _card_tree(
    root: Path, *, card: str | None = _CARD_TEXT, memory: bool = True, module: ModuleType | None = None
) -> Path:
    """A tree holding the invariants card (none when ``card`` is None), the team-memory index and its hand-written
    harness files (none when ``memory`` is false) and, like the live tree, real skill folders and links to them that
    the script must leave alone."""
    real = root / ".agents" / "skills" / "plain"
    real.mkdir(parents=True)
    (real / "SKILL.md").write_text("---\nname: plain\n---\n", encoding="utf-8")
    (root / ".claude" / "skills").mkdir(parents=True)
    os.symlink("../../.agents/skills/plain", root / ".claude" / "skills" / "plain")
    if card is not None:
        (root / CARD).parent.mkdir(parents=True, exist_ok=True)
        (root / CARD).write_text(card, encoding="utf-8")
    if memory:
        _memory_tree(root, module or _projection())
    return root


def _git(root: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, check=True)


def _written(result: subprocess.CompletedProcess[str]) -> list[str]:
    return [line.removeprefix("wrote: ") for line in result.stdout.splitlines() if line.startswith("wrote: ")]


def test_the_generator_renders_the_cursor_rule_from_the_card(tmp_path: Path) -> None:
    """The rule is missing (exit 1), then rendered (exit 0), then drifts with the card (exit 1), then re-rendered."""
    root = _card_tree(tmp_path / "card")
    missing = _run_generator(root)
    assert missing.returncode == 1 and f"{RULE}: missing" in missing.stdout, missing.stdout + missing.stderr
    write = _run_generator(root, "--write")
    assert write.returncode == 0, write.stdout + write.stderr
    rule = root / RULE
    assert rule.read_text(encoding="utf-8") == (
        "---\ndescription: Fixture card.\nalwaysApply: true\n---\n\n# Fixture card\n\n1. One rule; a second clause.\n"
    )
    assert _run_generator(root).returncode == 0
    (root / CARD).write_text(_CARD_TEXT + "2. Another rule.\n", encoding="utf-8")
    drifted = _run_generator(root)
    assert drifted.returncode == 1, drifted.stdout + drifted.stderr
    assert f"{RULE}: differs from {CARD}" in drifted.stdout
    assert _run_generator(root, "--write").returncode == 0
    assert rule.read_text(encoding="utf-8").endswith("2. Another rule.\n")


def test_the_generator_writes_only_the_rendered_copies(tmp_path: Path) -> None:
    """Story 46.4: the three files it renders (the card's rule, the index's rule, the Copilot file) and nothing else;
    the two import files, the index and the skill folders are left as they were."""
    root = _card_tree(tmp_path / "only")
    before = {rel: (root / rel).read_bytes() for rel in ("CLAUDE.md", "GEMINI.md", _projection().TEAM_MEMORY_INDEX)}
    write = _run_generator(root, "--write")
    assert write.returncode == 0, write.stdout + write.stderr
    assert sorted(_written(write)) == sorted([RULE, INDEX_RULE, COPILOT])
    assert {rel: (root / rel).read_bytes() for rel in before} == before
    assert sorted(p.name for p in (root / ".agents" / "skills").iterdir()) == ["plain"]
    assert os.readlink(root / ".claude" / "skills" / "plain") == "../../.agents/skills/plain"


@pytest.mark.parametrize(
    ("card", "expected"),
    [(None, "is missing"), ("---\ntrigger: always_on\n---\n\n1. A rule.\n", "has no description")],
    ids=["no-card", "no-description"],
)
def test_the_generator_cannot_run_without_a_renderable_card(tmp_path: Path, card: str | None, expected: str) -> None:
    root = _card_tree(tmp_path / "nocard", card=card)
    for args in ((), ("--write",)):
        result = _run_generator(root, *args)
        assert result.returncode == 2, result.stdout + result.stderr
        assert expected in result.stderr
    assert not (root / RULE).exists()


def test_the_generator_refuses_a_link_where_the_cursor_rule_belongs(tmp_path: Path) -> None:
    root = _card_tree(tmp_path / "rulelink")
    (root / RULE).parent.mkdir(parents=True)
    os.symlink("elsewhere.mdc", root / RULE)
    assert _run_generator(root, "--write").returncode == 2
    assert _run_generator(root).returncode == 2
    assert os.readlink(root / RULE) == "elsewhere.mdc"


def _track_everything(root: Path) -> None:
    _git(root, "init", "-q")
    _git(root, "add", "-f", "-A")


def test_an_untracked_rule_or_card_in_a_work_tree_is_drift(tmp_path: Path) -> None:
    root = _card_tree(tmp_path / "repo")
    assert _run_generator(root, "--write").returncode == 0
    _git(root, "init", "-q")
    untracked = _run_generator(root)
    assert untracked.returncode == 1, untracked.stdout + untracked.stderr
    assert f"{RULE}: not tracked as a file" in untracked.stdout
    assert f"{CARD}: not tracked as a file" in untracked.stdout
    _git(root, "add", "-f", "-A")
    assert _run_generator(root).returncode == 0


# ---------------------------------------------------------------- Story 46.4: the team-memory index


def _links(text: str) -> list[str]:
    return re.findall(r"\]\(([^)\s]+)\)", text)


def test_the_generator_renders_the_index_into_the_cursor_rule_and_the_copilot_file(tmp_path: Path) -> None:
    """Both copies are missing (exit 1), then rendered (exit 0): the Cursor rule is always-apply, each carries the
    index with its folder-relative links rewritten to repository-root paths, and the Copilot file keeps its
    hand-written text byte for byte ahead of the generated block."""
    module = _projection()
    folder = module.TEAM_MEMORY_DIR
    root = _card_tree(tmp_path / "index")
    missing = _run_generator(root)
    assert missing.returncode == 1, missing.stdout + missing.stderr
    assert f"{INDEX_RULE}: missing" in missing.stdout and f"{COPILOT}: no generated block" in missing.stdout
    write = _run_generator(root, "--write")
    assert write.returncode == 0, write.stdout + write.stderr
    rule = (root / INDEX_RULE).read_text(encoding="utf-8")
    head, _, body = rule.removeprefix("---\n").partition("\n---\n")
    assert "alwaysApply: true" in head.splitlines() and any(
        line.startswith("description: ") for line in head.splitlines()
    )
    copilot = (root / COPILOT).read_text(encoding="utf-8")
    assert copilot.startswith(_COPILOT_TEXT)
    assert copilot.count(module.BLOCK_BEGIN) == 1 and copilot.count(module.BLOCK_END) == 1
    for text in (body, copilot):
        assert "# Team Memory Index" in text and "Checked-in team memory" in text
        assert _links(text.removeprefix(_COPILOT_TEXT)) == [f"{folder}/hubs/topic.md", f"{folder}/README.md"]
    assert _run_generator(root).returncode == 0
    again = _run_generator(root, "--write")
    assert again.returncode == 0 and _written(again) == []


def _append(path: Path, text: str) -> None:
    path.write_text(path.read_text(encoding="utf-8") + text, encoding="utf-8")


def _edit(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    assert old in text, f"{old!r} is not in {path}"
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


def _first_line(module: ModuleType, surface: str, nth: int = 0) -> str:
    return [row.line for row in module.INDEX_ROWS if row.kind == "import" and row.surface == surface][nth]


_DRIFT: dict[str, tuple[Callable[[Path, ModuleType], None], str]] = {
    "rule-missing": (lambda r, m: (r / INDEX_RULE).unlink(), f"{INDEX_RULE}: missing"),
    "rule-edited": (lambda r, m: _append(r / INDEX_RULE, "An extra line.\n"), f"{INDEX_RULE}: differs from"),
    "index-edited": (
        lambda r, m: _append(r / m.TEAM_MEMORY_INDEX, "- [Another](hubs/another.md) — x\n"),
        f"{INDEX_RULE}: differs from",
    ),
    "copilot-block-removed": (
        lambda r, m: (r / COPILOT).write_text(_COPILOT_TEXT, encoding="utf-8"),
        f"{COPILOT}: no generated block",
    ),
    "copilot-block-edited": (
        lambda r, m: _edit(r / COPILOT, "Open `hubs/<name>.md`", "Open nothing"),
        f"{COPILOT}: its generated block differs from",
    ),
    "claude-import-missing": (
        lambda r, m: _edit(r / "CLAUDE.md", _first_line(m, "CLAUDE.md"), ""),
        "CLAUDE.md: does not carry the bare line",
    ),
    "claude-import-backticked": (
        lambda r, m: _edit(r / "CLAUDE.md", _first_line(m, "CLAUDE.md"), f"`{_first_line(m, 'CLAUDE.md')}`"),
        "CLAUDE.md: does not carry the bare line",
    ),
    "claude-import-fenced": (
        lambda r, m: _edit(r / "CLAUDE.md", _first_line(m, "CLAUDE.md"), f"```\n{_first_line(m, 'CLAUDE.md')}\n```"),
        "CLAUDE.md: does not carry the bare line",
    ),
    "gemini-import-missing": (
        lambda r, m: _edit(r / "GEMINI.md", _first_line(m, "GEMINI.md", 0) + "\n", ""),
        "GEMINI.md: does not carry the bare line",
    ),
    "antigravity-include-missing": (
        lambda r, m: _edit(r / "GEMINI.md", _first_line(m, "GEMINI.md", 1) + "\n", ""),
        "GEMINI.md: does not carry the bare line",
    ),
    "gemini-import-in-a-code-region": (
        lambda r, m: (
            _edit(r / "GEMINI.md", "- A hand-written line.", "- A hand-written ` line."),
            _append(r / "GEMINI.md", "\nA later `code span`.\n"),
        ),
        "GEMINI.md: does not carry the bare line",
    ),
}


@pytest.mark.parametrize("case", list(_DRIFT))
def test_the_generator_reds_a_copy_that_is_missing_or_differs_from_a_fresh_render(tmp_path: Path, case: str) -> None:
    """Each copy the table names is judged against a fresh render of the index (the two rendered ones) or against the
    bare line the table names (the import files); a copy that is missing, edited, or a line that is backticked or
    fenced (an inert code span, not an import) exits 1 and names the path."""
    module = _projection()
    root = _card_tree(tmp_path / case)
    assert _run_generator(root, "--write").returncode == 0, "the write ends with a clean check"
    mutate, expected = _DRIFT[case]
    mutate(root, module)
    result = _run_generator(root)
    assert result.returncode == 1, result.stdout + result.stderr
    assert expected in result.stdout, result.stdout
    fixed = _run_generator(root, "--write")
    if case.startswith(("rule", "index", "copilot")):
        assert fixed.returncode == 0, fixed.stdout + fixed.stderr
    else:
        assert fixed.returncode == 1 and expected in fixed.stdout, "an import file is judged, never rewritten"


@pytest.mark.parametrize(
    "rel", [INDEX_RULE, COPILOT, "CLAUDE.md", "GEMINI.md", ".agents/memory/MEMORY.md"], ids=lambda rel: rel
)
def test_an_untracked_index_copy_is_drift(tmp_path: Path, rel: str) -> None:
    """The `.cursor/` folder is ignored, so each rendered copy is force-added; an untracked copy, or an untracked
    import file or index, is drift whether or not its text is right."""
    root = _card_tree(tmp_path / "untracked")
    assert _run_generator(root, "--write").returncode == 0
    _track_everything(root)
    assert _run_generator(root).returncode == 0
    _git(root, "rm", "--cached", "-q", rel)
    result = _run_generator(root)
    assert result.returncode == 1, result.stdout + result.stderr
    assert f"{rel}: not tracked as a file" in result.stdout


def test_the_generator_cannot_run_without_the_index(tmp_path: Path) -> None:
    root = _card_tree(tmp_path / "noindex")
    (root / _projection().TEAM_MEMORY_INDEX).unlink()
    for args in ((), ("--write",)):
        result = _run_generator(root, *args)
        assert result.returncode == 2, result.stdout + result.stderr
        assert "MEMORY.md is missing" in result.stderr
    assert not (root / INDEX_RULE).exists()


def test_the_generator_refuses_a_link_where_the_index_copies_belong(tmp_path: Path) -> None:
    for rel in (INDEX_RULE, COPILOT):
        root = _card_tree(tmp_path / rel.replace("/", "_"))
        (root / rel).unlink(missing_ok=True)
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        os.symlink("elsewhere", root / rel)
        assert _run_generator(root, "--write").returncode == 2, rel
        assert _run_generator(root).returncode == 2, rel
        assert os.readlink(root / rel) == "elsewhere"


def test_the_generator_cannot_run_on_a_copilot_file_with_two_generated_blocks(tmp_path: Path) -> None:
    module = _projection()
    root = _card_tree(tmp_path / "twoblocks")
    assert _run_generator(root, "--write").returncode == 0
    _append(root / COPILOT, f"\n{module.BLOCK_BEGIN}\nstray\n{module.BLOCK_END}\n")
    for args in ((), ("--write",)):
        result = _run_generator(root, *args)
        assert result.returncode == 2, result.stdout + result.stderr
        assert COPILOT in result.stderr


def test_the_generator_replaces_the_copilot_block_in_place_and_keeps_the_hand_written_text(tmp_path: Path) -> None:
    """A change to the index re-renders the block between its markers; the text before and after it is not touched."""
    module = _projection()
    root = _card_tree(tmp_path / "inplace")
    assert _run_generator(root, "--write").returncode == 0
    after = "\n## A later hand-written section\n\nKept as written.\n"
    _append(root / COPILOT, after)
    _append(root / module.TEAM_MEMORY_INDEX, "- [Another](hubs/another.md) — a new hub\n")
    write = _run_generator(root, "--write")
    assert write.returncode == 0, write.stdout + write.stderr
    assert sorted(_written(write)) == sorted([INDEX_RULE, COPILOT])
    text = (root / COPILOT).read_text(encoding="utf-8")
    assert text.startswith(_COPILOT_TEXT) and text.endswith(after)
    assert f"({module.TEAM_MEMORY_DIR}/hubs/another.md)" in text
    assert _run_generator(root).returncode == 0


#: A folder no live file names: the one the re-pointed copy of the script must carry every rendered link and import
#: line to. Substituting the live value would prove nothing, since the copy would be the script itself.
_OTHER_HOME = ".agents/team-memory"


def test_one_constant_re_points_every_copy(tmp_path: Path) -> None:
    """Story 46.5 moved team memory to a neutral home: changing the one folder constant in a copy of the script is the
    whole of the generator's change. The copy, given a different folder from the live one, then renders its links, and
    names its import lines, under that folder, and judges a tree laid out there; no link, import line or table row of
    it still names the live folder."""
    live = _projection().TEAM_MEMORY_DIR
    assert live != _OTHER_HOME
    source = _script().read_text(encoding="utf-8")
    old = f'TEAM_MEMORY_DIR = "{live}"'
    assert source.count(old) == 1, "the folder is named by one assignment"
    moved = tmp_path / "moved_projection.py"
    moved.write_text(source.replace(old, f'TEAM_MEMORY_DIR = "{_OTHER_HOME}"'), encoding="utf-8")
    module = _projection(moved)
    assert module.TEAM_MEMORY_DIR == _OTHER_HOME
    assert module.TEAM_MEMORY_INDEX == f"{_OTHER_HOME}/MEMORY.md"
    assert {row.line for row in module.INDEX_ROWS if row.kind == "import"}, "the table names import lines"
    for row in module.INDEX_ROWS:
        assert live not in row.line, row
    root = _card_tree(tmp_path / "moved", module=module)
    assert (root / module.TEAM_MEMORY_INDEX).is_file() and not (root / live).exists()
    assert _run_generator(root, script=moved).returncode == 1, "the copies are not rendered yet"
    assert _run_generator(root, "--write", script=moved).returncode == 0
    assert _run_generator(root, script=moved).returncode == 0
    for rel in (INDEX_RULE, COPILOT):
        links = _links((root / rel).read_text(encoding="utf-8").removeprefix(_COPILOT_TEXT))
        assert links == [f"{_OTHER_HOME}/hubs/topic.md", f"{_OTHER_HOME}/README.md"], rel
    for rel in ("CLAUDE.md", "GEMINI.md"):
        text = (root / rel).read_text(encoding="utf-8")
        assert f"{_OTHER_HOME}/MEMORY.md" in text, rel
        assert f"{live}/" not in text, rel
    # The live script, run on the same tree, no longer finds the copies where it looks for them.
    assert _run_generator(root).returncode != 0


_LINE = "@./memory/MEMORY.md"


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        (f"Intro.\n\n{_LINE}\n", True),
        (f"  {_LINE}\n", True),
        (f"Use `a` and `b`.\n\n{_LINE}\n", True),
        (f"``a ` b``\n{_LINE}\n", True),
        (f"A stray ` tick.\n\n{_LINE}\n", True),
        (f"```\n{_LINE}\n```\n", False),
        (f"`{_LINE}`\n", False),
        (f"{_LINE} and more\n", False),
        (f"A stray ` tick.\n\n{_LINE}\n\nLater `code` here.\n", False),
        (f"An odd ` above.\n\n{_LINE}\n\n```\nfenced\n```\n", False),
    ],
    ids=[
        "bare",
        "indented",
        "balanced-spans-above",
        "double-backtick-span-above",
        "stray-backtick-with-no-closer",
        "fenced",
        "in-a-span",
        "not-the-whole-line",
        "stray-backtick-pairs-with-a-later-span",
        "stray-backtick-pairs-with-a-later-fence",
    ],
)
def test_the_import_judge_models_the_gemini_cli_code_regions(text: str, expected: bool) -> None:
    """Story 46.4 review L4: Gemini CLI pairs every run of backticks in a file with the next run of the same length and
    skips an import inside the pair, so one odd backtick above the import line, with another run after it, turns the line
    into text. The judge reads the file the same way (the pairing a lone backtick with no closer does not form)."""
    assert _projection().import_present(text, _LINE) is expected
