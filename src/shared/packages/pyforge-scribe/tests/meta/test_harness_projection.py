"""Story 43.3 / spec-pyforge-scribe CAP-27 (rulings D11, D33, D39) -- the curated skills reach every harness.

Antigravity and Codex read skills only from ``.agents/skills/<name>/SKILL.md``; Claude Code reads only depth 1
of ``.claude/skills``. ``scripts/harness_projection.py`` writes one tracked relative link per curated skill under
``.agents/skills/`` (force-added under the unchanged ``/.agents/`` ignore rule) and one tracked ``SKILL.md`` file
link per station skill at ``.claude/skills/pyforge-<s>/SKILL.md``. This module holds that shape from git's own
listing and the filesystem, never from the generator's check alone: it imports only the generator's tuple, so the
curated set is stated once. Story 43.2 adds the one file the generator renders: the Cursor rule, the invariants
card's body under ``alwaysApply: true``.

The generator is imported lazily, inside each test, so a missing name reds that test instead of erroring at
collection. The module reads the repository outside the package, so it is marked ``live_tree``; planted fixture
trees (a ``git init`` under ``tmp_path``) prove each finder fires.
"""

from __future__ import annotations

import importlib.util
import os
import re
import subprocess
import sys
from pathlib import Path
from types import ModuleType

import pytest

pytestmark = pytest.mark.live_tree

AGENTS = ".agents/skills"
CLAUDE = ".claude/skills"
_NAME = re.compile(r"^name:\s*['\"]?([^'\"\s]+)['\"]?\s*$", re.M)


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".claude" / "skills").is_dir():
            return candidate
    raise AssertionError("could not locate repo root (pixi.toml + .claude/skills)")


def _generator(root: Path) -> ModuleType:
    script = root / "scripts" / "harness_projection.py"
    spec = importlib.util.spec_from_file_location("harness_projection", script)
    assert spec is not None and spec.loader is not None, f"cannot load {script}"
    module = importlib.util.module_from_spec(spec)
    sys.modules.setdefault("harness_projection", module)
    spec.loader.exec_module(module)
    return module


def _tracked(root: Path, *paths: str) -> dict[str, str]:
    """Tracked paths under ``paths`` and their git modes."""
    out = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-s", "-z", "--", *paths], capture_output=True, text=True, check=True
    ).stdout
    tracked: dict[str, str] = {}
    for record in out.split("\0"):
        if record:
            meta, _, path = record.partition("\t")
            tracked[path] = meta.split(" ", 1)[0]
    return tracked


def _skill_name(skill_md: Path) -> str | None:
    if not skill_md.is_file():
        return None
    match = _NAME.search(skill_md.read_text(encoding="utf-8"))
    return match.group(1) if match else None


def agents_findings(root: Path, curated: tuple[str, ...]) -> list[str]:
    """Every way the tracked ``.agents/skills`` entries differ from the curated set, one line each."""
    tracked = _tracked(root, AGENTS)
    entries: dict[str, list[tuple[str, str]]] = {}
    for path, mode in tracked.items():
        name = path[len(AGENTS) + 1 :].split("/", 1)[0]
        entries.setdefault(name, []).append((path, mode))
    findings = [f"missing: {name}" for name in curated if name not in entries]
    findings += [f"extra: {name}" for name in sorted(entries) if name not in curated]
    for name in curated:
        if name not in entries:
            continue
        if entries[name] != [(f"{AGENTS}/{name}", "120000")]:
            findings.append(f"not a link: {name} ({', '.join(f'{p} mode {m}' for p, m in entries[name])})")
            continue
        found = _skill_name(root / AGENTS / name / "SKILL.md")
        if found is None:
            findings.append(f"dangling: {name} resolves to no SKILL.md with a name")
        elif found != name:
            findings.append(f"misnamed: {name} resolves to a SKILL.md named {found}")
    return findings


def depth_one_findings(root: Path, stations: tuple[str, ...]) -> list[str]:
    """Each station skill whose depth-1 ``SKILL.md`` is not a tracked link to its ``active`` copy."""
    tracked = _tracked(root, *(f"{CLAUDE}/{name}/SKILL.md" for name in stations))
    findings: list[str] = []
    for name in stations:
        link = root / CLAUDE / name / "SKILL.md"
        source = root / CLAUDE / name / "active" / name / "SKILL.md"
        if tracked.get(f"{CLAUDE}/{name}/SKILL.md") != "120000" or not link.is_symlink():
            findings.append(f"{name}: no tracked link at {CLAUDE}/{name}/SKILL.md")
        elif os.path.realpath(link) != os.path.realpath(source):
            findings.append(f"{name}: {CLAUDE}/{name}/SKILL.md resolves to {os.path.realpath(link)}, not active/")
        elif _skill_name(link) != name:
            findings.append(f"{name}: {CLAUDE}/{name}/SKILL.md is named {_skill_name(link)}")
    return findings


def one_source_findings(root: Path, curated: tuple[str, ...]) -> list[str]:
    """Each curated name whose two trees resolve to different ``SKILL.md`` files (or to none)."""
    findings: list[str] = []
    for name in curated:
        a = root / AGENTS / name / "SKILL.md"
        c = root / CLAUDE / name / "SKILL.md"
        if not a.is_file() or not c.is_file():
            findings.append(
                f"{name}: {'' if a.is_file() else AGENTS + '/' + name + '/SKILL.md '}"
                f"{'' if c.is_file() else CLAUDE + '/' + name + '/SKILL.md '}does not resolve"
            )
        elif os.path.realpath(a) != os.path.realpath(c):
            findings.append(f"{name}: {os.path.realpath(a)} != {os.path.realpath(c)}")
    return findings


# ---------------------------------------------------------------- the live tree


def test_tracked_agents_skills_equal_the_curated_set() -> None:
    root = _repo_root()
    findings = agents_findings(root, _generator(root).CURATED_SKILLS)
    assert not findings, "tracked .agents/skills entries differ from the curated set:\n" + "\n".join(findings)


def test_station_skills_reach_claude_code_at_depth_one() -> None:
    root = _repo_root()
    findings = depth_one_findings(root, _generator(root).STATION_SKILLS)
    assert not findings, "station skill links missing at depth 1:\n" + "\n".join(findings)


def test_each_curated_skill_is_one_source_file() -> None:
    root = _repo_root()
    findings = one_source_findings(root, _generator(root).CURATED_SKILLS)
    assert not findings, "a curated skill reaches two harnesses through different files:\n" + "\n".join(findings)


def test_generator_check_is_clean() -> None:
    root = _repo_root()
    result = subprocess.run(
        [sys.executable, str(root / "scripts" / "harness_projection.py"), "--root", str(root)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, (
        f"harness_projection.py check exit {result.returncode}:\n{result.stdout}{result.stderr}"
    )


# ---------------------------------------------------------------- fixture trees

_FIXTURE_CURATED = ("pyforge-alpha", "plain-skill")
_FIXTURE_STATIONS = ("pyforge-alpha",)


def _git(root: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, check=True)


def _skill(path: Path, name: str) -> None:
    path.mkdir(parents=True, exist_ok=True)
    (path / "SKILL.md").write_text(f"---\nname: {name}\ndescription: fixture\n---\n", encoding="utf-8")


def _fixture(tmp_path: Path) -> Path:
    """A clean tree: one station skill behind ``active``, one plain skill, every link tracked."""
    root = tmp_path / "repo"
    _skill(root / CLAUDE / "pyforge-alpha" / "0.1.0" / "pyforge-alpha", "pyforge-alpha")
    os.symlink("0.1.0", root / CLAUDE / "pyforge-alpha" / "active")
    os.symlink("active/pyforge-alpha/SKILL.md", root / CLAUDE / "pyforge-alpha" / "SKILL.md")
    _skill(root / CLAUDE / "plain-skill", "plain-skill")
    (root / AGENTS).mkdir(parents=True)
    os.symlink("../../.claude/skills/pyforge-alpha/active/pyforge-alpha", root / AGENTS / "pyforge-alpha")
    os.symlink("../../.claude/skills/plain-skill", root / AGENTS / "plain-skill")
    (root / ".gitignore").write_text("/.agents/\n", encoding="utf-8")
    _git(root, "init", "-q")
    _git(root, "add", ".gitignore", CLAUDE)
    _git(root, "add", "-f", AGENTS)
    return root


def _all(root: Path) -> list[str]:
    return (
        agents_findings(root, _FIXTURE_CURATED)
        + depth_one_findings(root, _FIXTURE_STATIONS)
        + one_source_findings(root, _FIXTURE_CURATED)
    )


def test_a_clean_fixture_has_no_finding(tmp_path: Path) -> None:
    assert _all(_fixture(tmp_path)) == []


def test_a_missing_link_is_found(tmp_path: Path) -> None:
    root = _fixture(tmp_path)
    _git(root, "rm", "-q", "--cached", f"{AGENTS}/plain-skill")
    assert "missing: plain-skill" in agents_findings(root, _FIXTURE_CURATED)


def test_an_extra_link_is_found(tmp_path: Path) -> None:
    root = _fixture(tmp_path)
    os.symlink("../../.claude/skills/plain-skill", root / AGENTS / "stray")
    _git(root, "add", "-f", f"{AGENTS}/stray")
    assert "extra: stray" in agents_findings(root, _FIXTURE_CURATED)


def test_an_untracked_entry_is_not_judged(tmp_path: Path) -> None:
    root = _fixture(tmp_path)
    os.symlink("../../.claude/skills/plain-skill", root / AGENTS / "projected-by-marshal")
    assert agents_findings(root, _FIXTURE_CURATED) == []


def test_a_dangling_link_is_found(tmp_path: Path) -> None:
    root = _fixture(tmp_path)
    (root / AGENTS / "plain-skill").unlink()
    os.symlink("../../.claude/skills/gone", root / AGENTS / "plain-skill")
    _git(root, "add", "-f", f"{AGENTS}/plain-skill")
    assert any(f.startswith("dangling: plain-skill") for f in agents_findings(root, _FIXTURE_CURATED))


def test_a_misnamed_link_is_found(tmp_path: Path) -> None:
    root = _fixture(tmp_path)
    _skill(root / CLAUDE / "other", "other")
    (root / AGENTS / "plain-skill").unlink()
    os.symlink("../../.claude/skills/other", root / AGENTS / "plain-skill")
    _git(root, "add", "-f", f"{AGENTS}/plain-skill", f"{CLAUDE}/other")
    assert "misnamed: plain-skill resolves to a SKILL.md named other" in agents_findings(root, _FIXTURE_CURATED)


def test_a_tracked_entry_that_is_not_a_link_is_found(tmp_path: Path) -> None:
    root = _fixture(tmp_path)
    (root / AGENTS / "plain-skill").unlink()
    _skill(root / AGENTS / "plain-skill", "plain-skill")
    _git(root, "add", "-f", f"{AGENTS}/plain-skill")
    assert any(f.startswith("not a link: plain-skill") for f in agents_findings(root, _FIXTURE_CURATED))


def test_a_missing_depth_one_link_is_found(tmp_path: Path) -> None:
    root = _fixture(tmp_path)
    _git(root, "rm", "-q", "-f", f"{CLAUDE}/pyforge-alpha/SKILL.md")
    assert depth_one_findings(root, _FIXTURE_STATIONS) == [
        f"pyforge-alpha: no tracked link at {CLAUDE}/pyforge-alpha/SKILL.md"
    ]


def test_two_trees_resolving_to_different_files_are_found(tmp_path: Path) -> None:
    root = _fixture(tmp_path)
    (root / CLAUDE / "plain-skill" / "SKILL.md").unlink()
    _skill(root / CLAUDE / "copy-of-plain", "plain-skill")
    os.symlink("../copy-of-plain/SKILL.md", root / CLAUDE / "plain-skill" / "SKILL.md")
    (root / AGENTS / "plain-skill").unlink()
    _skill(root / "elsewhere" / "plain-skill", "plain-skill")
    os.symlink("../../elsewhere/plain-skill", root / AGENTS / "plain-skill")
    assert any(f.startswith("plain-skill: ") and "!=" in f for f in one_source_findings(root, _FIXTURE_CURATED))


_CARD = """---
trigger: always_on
description: Fixture card.
---

# Fixture card

1. One rule; a second clause.
"""


def _live_tree(root: Path, *, card: bool = True) -> ModuleType:
    """Every curated source the live tuple names, and the invariants card unless ``card`` is false."""
    gen = _generator(_repo_root())
    for name in gen.CURATED_SKILLS:
        if name in gen.STATION_SKILLS:
            _skill(root / CLAUDE / name / "0.1.0" / name, name)
            os.symlink("0.1.0", root / CLAUDE / name / "active")
        else:
            _skill(root / CLAUDE / name, name)
    if card:
        (root / gen.INVARIANTS_CARD).parent.mkdir(parents=True, exist_ok=True)
        (root / gen.INVARIANTS_CARD).write_text(_CARD, encoding="utf-8")
    return gen


def _run_generator(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(_repo_root() / "scripts" / "harness_projection.py"), "--root", str(root), *args],
        capture_output=True,
        text=True,
        check=False,
    )


def test_the_generator_check_exits_one_naming_a_drifted_path(tmp_path: Path) -> None:
    """The live tuple against a fixture with none of its links: exit 1, each drifted path named."""
    root = tmp_path / "bare"
    _live_tree(root)
    result = _run_generator(root)
    assert result.returncode == 1, result.stdout + result.stderr
    assert f"{AGENTS}/bmad-spec: missing" in result.stdout
    assert f"{CLAUDE}/pyforge-scribe/SKILL.md: missing" in result.stdout
    write = _run_generator(root, "--write")
    assert write.returncode == 0, write.stdout + write.stderr
    assert _run_generator(root).returncode == 0
    assert os.readlink(root / AGENTS / "pyforge-scribe") == "../../.claude/skills/pyforge-scribe/active/pyforge-scribe"
    assert os.readlink(root / CLAUDE / "pyforge-scribe" / "SKILL.md") == "active/pyforge-scribe/SKILL.md"


def test_the_generator_refuses_a_real_file_where_a_link_belongs(tmp_path: Path) -> None:
    root = tmp_path / "blocked"
    _live_tree(root)
    _skill(root / AGENTS / "bmad-spec", "bmad-spec")
    assert _run_generator(root, "--write").returncode == 2
    assert not (root / AGENTS / "bmad-build").exists(), "--write must refuse before any write"
    assert _run_generator(root).returncode == 2


def test_the_generator_renders_the_cursor_rule_from_the_card(tmp_path: Path) -> None:
    """Story 43.2: the rule is missing, then rendered, then drifts with the card, then re-rendered."""
    root = tmp_path / "card"
    gen = _live_tree(root)
    assert _run_generator(root, "--write").returncode == 0
    rule = root / gen.CURSOR_INVARIANTS_RULE
    assert rule.read_text(encoding="utf-8") == (
        "---\ndescription: Fixture card.\nalwaysApply: true\n---\n\n# Fixture card\n\n1. One rule; a second clause.\n"
    )
    assert _run_generator(root).returncode == 0
    (root / gen.INVARIANTS_CARD).write_text(_CARD + "2. Another rule.\n", encoding="utf-8")
    drifted = _run_generator(root)
    assert drifted.returncode == 1, drifted.stdout + drifted.stderr
    assert f"{gen.CURSOR_INVARIANTS_RULE}: differs from {gen.INVARIANTS_CARD}" in drifted.stdout
    rule.unlink()
    missing = _run_generator(root)
    assert missing.returncode == 1 and f"{gen.CURSOR_INVARIANTS_RULE}: missing" in missing.stdout
    assert _run_generator(root, "--write").returncode == 0
    assert rule.read_text(encoding="utf-8").endswith("2. Another rule.\n")


@pytest.mark.parametrize(
    ("card", "expected"),
    [(None, "is missing"), ("---\ntrigger: always_on\n---\n\n1. A rule.\n", "has no description")],
    ids=["no-card", "no-description"],
)
def test_the_generator_cannot_run_without_a_renderable_card(tmp_path: Path, card: str | None, expected: str) -> None:
    root = tmp_path / "nocard"
    gen = _live_tree(root, card=False)
    if card is not None:
        (root / gen.INVARIANTS_CARD).parent.mkdir(parents=True)
        (root / gen.INVARIANTS_CARD).write_text(card, encoding="utf-8")
    for args in ((), ("--write",)):
        result = _run_generator(root, *args)
        assert result.returncode == 2, result.stdout + result.stderr
        assert expected in result.stderr
    assert not (root / gen.CURSOR_INVARIANTS_RULE).exists()


def test_the_generator_refuses_a_link_where_the_cursor_rule_belongs(tmp_path: Path) -> None:
    root = tmp_path / "rulelink"
    gen = _live_tree(root)
    (root / gen.CURSOR_INVARIANTS_RULE).parent.mkdir(parents=True)
    os.symlink("elsewhere.mdc", root / gen.CURSOR_INVARIANTS_RULE)
    assert _run_generator(root, "--write").returncode == 2
    assert not (root / AGENTS / "bmad-build").exists(), "--write must refuse before any write"
    assert os.readlink(root / gen.CURSOR_INVARIANTS_RULE) == "elsewhere.mdc"
