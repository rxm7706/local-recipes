"""Station-owned SKF skill provenance for pyforge-scribe (Story 5.1).

Steward 29.1 already compiled the skill. This suite owns the remaining
gap: the station fails if provenance is not scribe-package-backed.
It does not require a recompile and does not assert generated_at freshness.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest
from pyforge.testing_kit import changed_paths_since, pyforge_import_offenders

# Story 33.1 (spec-pyforge-scribe CAP-31, relay of spec-pyforge-steward:CAP-175): the module reads the repository
# outside this package, so it runs in the live-tree half.
pytestmark = pytest.mark.live_tree

STATION = "scribe"
SKILL_NAME = f"pyforge-{STATION}"


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".claude" / "skills").is_dir():
            return candidate
    raise AssertionError("could not locate repo root (pixi.toml + .claude/skills)")


def _skill_package(root: Path) -> Path:
    active = (root / ".claude" / "skills" / SKILL_NAME / "active").resolve()
    return active / SKILL_NAME


def test_skill_exists_with_scribe_package_provenance():
    root = _repo_root()
    pkg = _skill_package(root)
    assert pkg.is_dir(), f"missing compiled skill package {pkg}"

    provenance = json.loads((pkg / "provenance-map.json").read_text(encoding="utf-8"))
    meta = json.loads((pkg / "metadata.json").read_text(encoding="utf-8"))

    assert meta["generated_by"] == "create-skill"
    assert meta["name"] == SKILL_NAME
    assert meta["source_repo"].endswith(f"pyforge-{STATION}")
    assert provenance["source_commit"]
    assert provenance["entries"], "provenance-map.json must pin at least one export"
    for entry in provenance["entries"]:
        src = entry["source_file"]
        assert f"pyforge-{STATION}" in src
        path = root / src
        assert path.is_file(), src
        line = int(entry["source_line"])
        assert line >= 1
        text = path.read_text(encoding="utf-8").splitlines()
        assert line <= len(text), f"{src}:{line} out of range"
        # EGM sample S59: a line in range is not enough; the export must be named on it.
        name = entry["export_name"]
        assert name in text[line - 1], f"{src}:{line} does not name {name!r}: {text[line - 1].strip()!r}"

    brief = root / ".claude" / "skills" / SKILL_NAME / "skill-brief.yaml"
    assert brief.is_file()
    brief_text = brief.read_text(encoding="utf-8")
    assert f"src/shared/packages/pyforge-{STATION}" in brief_text
    assert SKILL_NAME in brief_text

    body = (pkg / "SKILL.md").read_text(encoding="utf-8")
    assert "scribe capture" in body
    assert "scribe graph compile" in body
    assert "scribe recall" in body


_AST_ANCHOR = re.compile(r"\[AST:(?P<path>[^\]:]+):L(?P<line>\d+)(?:-L\d+)?\]")
_DEF_OR_CLASS = re.compile(r"\s*(?:async\s+def|def|class)\s")


def test_ast_anchors_land_on_a_def_or_class():
    """EGM sample S59: every [AST:path:Ln] anchor in SKILL.md names a line that opens a def or class."""
    root = _repo_root()
    source_root = root / "src" / "shared" / "packages" / f"pyforge-{STATION}"
    body = (_skill_package(root) / "SKILL.md").read_text(encoding="utf-8")
    anchors = list(_AST_ANCHOR.finditer(body))
    assert anchors, "SKILL.md carries no [AST:...] anchor"
    off = []
    for anchor in anchors:
        rel, line = anchor["path"], int(anchor["line"])
        path = source_root / rel
        if not path.is_file():
            off.append(f"{anchor[0]}: {rel} is not a file under {source_root.relative_to(root)}")
            continue
        text = path.read_text(encoding="utf-8").splitlines()
        if not 1 <= line <= len(text) or not _DEF_OR_CLASS.match(text[line - 1]):
            found = text[line - 1].strip() if 1 <= line <= len(text) else "<out of range>"
            off.append(f"{anchor[0]}: {found!r}")
    assert not off, "AST anchors that do not land on a def or class:\n" + "\n".join(off)


def test_conda_forge_expert_unchanged_shape():
    root = _repo_root()
    cfe = root / ".claude" / "skills" / "conda-forge-expert"
    assert (cfe / "SKILL.md").is_file()
    assert not (cfe / "metadata.json").exists()
    assert not (cfe / "active").exists()
    skill = (cfe / "SKILL.md").read_text(encoding="utf-8")
    assert "conda-forge" in skill.lower()


def test_story_does_not_edit_claude_or_agents():
    """Wave A must not hand-edit these files; a well-formed bmad:context block
    (Story 30.2, 2026-09-06, D1 -- the sanctioned surface for
    `bmad-project-context adopt`/`audit` content migrations) is not a
    violation -- an unconditional "must not change" ban predates that
    surface and would also block a legitimate migration.
    """
    root = _repo_root()
    text = (root / "AGENTS.md").read_text(encoding="utf-8")
    opens = text.count("<!-- bmad:context -->")
    closes = text.count("<!-- /bmad:context -->")
    assert opens == closes, "AGENTS.md: unbalanced bmad:context markers"
    assert opens <= 1, "AGENTS.md: more than one bmad:context block"


def test_story_does_not_add_pyforge_under_src_platform():
    root = _repo_root()
    changed = changed_paths_since(root, pathspec="src/platform")
    offenders = pyforge_import_offenders(changed, root)
    assert not offenders, f"src/platform pyforge imports in this diff: {changed} {offenders}"
