"""Story 93.2 (STEWRD-CAP-153): the lint gate covers the repository's own scripts in ``_bmad/scripts/``.

Since steward Story 164.2 (STEWRD-CAP-192), ``scripts/lint_types.py``'s ruff verbs check the scripts
``docs/governance/bmad-estate-scripts.toml`` lists (today the TEA generator, ``bmad_tea_playwright.py``), with
``pyforge-marshal``'s ``[tool.ruff]``. v7 setup's own scripts stay out: each carries the name of a file in the
``bmad`` skill's ``scripts/``, which setup copies in and rewrites. Until then the 6.x installer's
installer's manifest told them apart; the v7 cleanup removed it. The Lint and types workflow fires on a change to
``_bmad/scripts`` and to the estate's list (steward Story 165.11).
"""

from __future__ import annotations

import importlib.util
import sys
import tomllib
from pathlib import Path

import pytest

# This module reads the live tree outside its package (_bmad/, scripts/, the workflow), so it runs in the station's
# live-tree half (pyforge-steward-live-test) and fires on what it reads (Story 117.4).
pytestmark = pytest.mark.live_tree

ROOT = Path(__file__).resolve().parents[6]
ESTATE_LIST = "docs/governance/bmad-estate-scripts.toml"
# The scripts v7 setup copies into _bmad/scripts/ (the `bmad` skill's setup.py SHARED_SCRIPTS at bmad-method 7.2.1).
SETUP_SCRIPTS = {
    "bmod_utils.py",
    "config_utils.py",
    "detect_env.py",
    "frontmatter.py",
    "knowledge.py",
    "list_templates.py",
    "render_skill.py",
    "resolve_config.py",
    "resolve_customization.py",
    "roster.py",
    "setup_check.py",
}


def _lint_types():
    name = "_lint_types_bmad_scripts"
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / "lint_types.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)  # type: ignore[union-attr]
    return mod


def _bmad_tree(tmp_path: Path, listed: list[str], scripts: list[str], setups: list[str]) -> Path:
    root = tmp_path / "repo"
    (root / "_bmad" / "scripts").mkdir(parents=True)
    for name in scripts:
        (root / "_bmad" / "scripts" / name).write_text("x = 1\n", encoding="utf-8")
    skill = root / ".agents" / "skills" / "bmad"
    (skill / "scripts").mkdir(parents=True)
    (skill / "SKILL.md").write_text("---\nname: bmad\n---\n", encoding="utf-8")
    for name in setups:
        (skill / "scripts" / name).write_text("x = 1\n", encoding="utf-8")
    # DW-steward-164-2-8: setup's own names are its `SHARED_SCRIPTS`, read from its setup.py.
    (skill / "scripts" / "setup.py").write_text(
        f"SHARED_SCRIPTS = frozenset({set(setups) or 'set()'})\n", encoding="utf-8"
    )
    (root / "docs" / "governance").mkdir(parents=True)
    rows = "".join(f'[[script]]\npath = "_bmad/scripts/{n}"\nowner = "a Story"\n\n' for n in listed)
    (root / ESTATE_LIST).write_text(rows, encoding="utf-8")
    return root


def test_the_repository_s_own_scripts_are_linted_and_setup_s_are_not() -> None:
    names = {p.name for p in _lint_types().bmad_scripts()}
    assert not (ROOT / "_bmad" / "scripts" / "bmad_tea_playwright.py").exists()  # marshal Story 139.16: in scripts/
    assert not names & SETUP_SCRIPTS
    on_disk = {p.name for p in (ROOT / "_bmad" / "scripts").glob("*.py")}
    assert names == on_disk - SETUP_SCRIPTS, (
        f"a new estate script needs its row in {ESTATE_LIST}; a new setup script, this set"
    )


def test_a_script_the_estate_list_does_not_name_is_left_out(tmp_path: Path) -> None:
    root = _bmad_tree(
        tmp_path, ["ours.py", "also_ours.py"], ["installer.py", "ours.py", "also_ours.py"], ["installer.py"]
    )
    assert [p.name for p in _lint_types().bmad_scripts(root)] == ["also_ours.py", "ours.py"]


def test_a_missing_estate_list_raises_so_the_gate_cannot_skip_silently(tmp_path: Path) -> None:
    root = _bmad_tree(tmp_path, ["ours.py"], ["ours.py"], [])
    (root / ESTATE_LIST).unlink()
    with pytest.raises(OSError, match="bmad-estate-scripts.toml"):
        _lint_types().bmad_scripts(root)


def test_the_scripts_are_checked_with_the_shared_pyforge_rules() -> None:
    mod = _lint_types()
    assert mod.BMAD_SCRIPTS_RUFF_CONFIG == ROOT / "src" / "shared" / "packages" / "pyforge-marshal" / "pyproject.toml"
    tables = {
        p.parent.name: tomllib.loads(p.read_text(encoding="utf-8"))["tool"]["ruff"]
        for p in (ROOT / "src" / "shared" / "packages").glob("pyforge-*/pyproject.toml")
    }
    assert len(tables) == 10

    def rules(table: dict) -> tuple:
        # What a file outside any package is judged by: the target, the line length, and the selected and ignored
        # rules. Per-file ignores name package paths (tests/, __init__.py), which these scripts are not.
        lint = table["lint"]
        return table["target-version"], table["line-length"], lint["select"], lint["ignore"]

    marshal = rules(tables["pyforge-marshal"])
    assert marshal == ("py314", 120, ["E", "F", "W", "I"], ["E501"])
    assert all(rules(table) == marshal for table in tables.values()), "the pyforge-* packages no longer share rules"


def test_the_lint_and_types_workflow_fires_on_the_scripts_and_the_estate_list() -> None:
    """Steward Story 165.11: the workflow fires on the estate-owned list Story 164.2 gives lint-types, never on the
    installer manifest the v7 cleanup removed."""
    pathspecs = _lint_types_changes_pathspecs(ROOT)
    assert "_bmad/scripts" in pathspecs
    assert ESTATE_LIST in pathspecs
    assert not [spec for spec in pathspecs if spec.endswith("files-manifest.csv")]
    assert not (ROOT / "_bmad" / "_config").exists() or not list((ROOT / "_bmad" / "_config").glob("files-manifest*"))


def _lint_types_changes_pathspecs(root: Path) -> list[str]:
    """steward Story 155.5: lint-types.yml reports on every pull request; its `changes` job carries the paths the lint
    gate reads, as the git pathspecs of one `git diff --quiet` (the list `on.pull_request.paths` held before)."""
    import yaml  # noqa: PLC0415

    workflow = yaml.safe_load((root / ".github" / "workflows" / "lint-types.yml").read_text(encoding="utf-8"))
    run = next(step["run"] for step in workflow["jobs"]["changes"]["steps"] if "run" in step)
    return run.replace("\\\n", " ").split()
