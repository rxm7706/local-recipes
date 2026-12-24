"""Steward Story 165.1 (CAP-11 as amended): what a BMAD move may not change.

The 6.x reconcile restored ``_bmad/custom/`` and the estate's resolver from ``.bak`` files and snapshots, because the
6.x installer overwrote them. v7 writes neither: setup moves a renamed skill's override to the new name and rebuilds
``_bmad/scripts/``, from which ``bmad-setup`` restores the scripts ``docs/governance/bmad-estate-scripts.toml`` lists,
the estate's multi-project layers among them. So after an apply ``_bmad/custom/**`` may differ only by a rename the
pre-flight named, with its bytes kept; the listed scripts keep their bytes; and any other change of the two fails the
apply, by name (STEWRD-CAP-196). A module's own scripts under ``_bmad/<code>/scripts/`` are setup's to write, Skill
Forge's among them (Story 173.1). Every program the apply runs is ``upgrade_testkit.FakeTools``.

It reads ``scripts/skill_lock_check.py`` outside steward's package, so it runs in steward's live-tree half.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from upgrade_testkit import ESTATE_SCRIPT, TARGET_REF, FakeTools, isolate_git, target_tree, v7_repo

from pyforge.steward import upgrade

pytestmark = pytest.mark.live_tree


@pytest.fixture(autouse=True)
def _isolated_git(monkeypatch: pytest.MonkeyPatch) -> None:
    isolate_git(monkeypatch)


def _apply(tmp_path: Path, **tools) -> upgrade.ApplyReport:
    repo = v7_repo(tmp_path / "repo")
    target = target_tree(tmp_path / "target")
    tools.setdefault("setup_moves", {"bmad-beta": "bmad-gamma"})
    fake = FakeTools(repo, target=target, **tools)
    return upgrade.apply_bmad_core_upgrade(
        repo=repo, target_ref=TARGET_REF, target_tree=target, runner=fake, skills_cli=Path("/fake/cli.mjs")
    )


def test_a_rename_the_preflight_named_is_the_one_custom_change_allowed() -> None:
    before = {"_bmad/custom/bmad-beta.toml": "aa", "_bmad/custom/bmad-alpha.toml": "bb"}
    after = {"_bmad/custom/bmad-gamma.toml": "aa", "_bmad/custom/bmad-alpha.toml": "bb"}

    changes, notes = upgrade._custom_changes(before, after, {"bmad-beta": "bmad-gamma"})

    assert changes == ()
    assert notes == (
        "setup moved _bmad/custom/bmad-beta.toml to _bmad/custom/bmad-gamma.toml for the renamed skill, bytes kept",
    )


@pytest.mark.parametrize(
    ("after", "renames", "expected"),
    [
        (
            {"_bmad/custom/bmad-gamma.toml": "changed", "_bmad/custom/bmad-alpha.toml": "bb"},
            {"bmad-beta": "bmad-gamma"},
            ("_bmad/custom/bmad-beta.toml (removed)", "_bmad/custom/bmad-gamma.toml (added)"),
        ),
        (
            {"_bmad/custom/bmad-gamma.toml": "aa", "_bmad/custom/bmad-alpha.toml": "bb"},
            {},
            ("_bmad/custom/bmad-beta.toml (removed)", "_bmad/custom/bmad-gamma.toml (added)"),
        ),
        (
            {"_bmad/custom/bmad-beta.toml": "aa", "_bmad/custom/bmad-alpha.toml": "edited"},
            {"bmad-beta": "bmad-gamma"},
            ("_bmad/custom/bmad-alpha.toml (content changed)",),
        ),
    ],
)
def test_any_other_custom_change_is_named(after: dict, renames: dict, expected: tuple) -> None:
    before = {"_bmad/custom/bmad-beta.toml": "aa", "_bmad/custom/bmad-alpha.toml": "bb"}

    changes, _notes = upgrade._custom_changes(before, after, renames)

    assert changes == expected


def test_an_override_setup_rewrote_fails_the_apply(tmp_path: Path) -> None:
    report = _apply(tmp_path, setup_writes={"_bmad/custom/bmad-alpha.toml": "[agent]\npersona = 'rewritten'\n"})

    assert report.custom_changes == ("_bmad/custom/bmad-alpha.toml (content changed)",)
    assert not report.ok
    assert "_bmad/custom: _bmad/custom/bmad-alpha.toml (content changed)" in upgrade.format_apply(report, as_json=False)


def test_a_rename_the_preflight_did_not_name_fails_the_apply(tmp_path: Path) -> None:
    report = _apply(tmp_path, setup_moves={"bmad-beta": "bmad-gamma", "bmad-alpha": "bmad-zeta"})

    assert report.custom_changes == (
        "_bmad/custom/bmad-alpha.toml (removed)",
        "_bmad/custom/bmad-zeta.toml (added)",
    )
    assert not report.ok


def test_an_estate_script_setup_rewrote_fails_the_apply(tmp_path: Path) -> None:
    report = _apply(tmp_path, setup_writes={ESTATE_SCRIPT: "# setup's own copy, without the estate's layers\n"})

    assert report.estate_scripts_changed == (ESTATE_SCRIPT,)
    assert not report.ok
    assert f"estate scripts: {ESTATE_SCRIPT}" in upgrade.format_apply(report, as_json=False)


def test_the_scripts_setup_writes_for_skill_forge_do_not_fail_the_apply(tmp_path: Path) -> None:
    """Story 173.1: Skill Forge is a row of the module set, so setup writes ``_bmad/skf/scripts/`` from its record; the
    apply held ``_bmad/skf/**`` to its bytes while Skill Forge was laid from a conda package."""
    report = _apply(tmp_path, setup_writes={"_bmad/skf/scripts/skf-preflight.py": "# from the record\n"})

    assert report.ok, upgrade.format_apply(report, as_json=False)
    assert (tmp_path / "repo" / "_bmad/skf/scripts/skf-preflight.py").is_file()


def test_a_clean_move_changes_neither(tmp_path: Path) -> None:
    report = _apply(tmp_path)

    assert (report.custom_changes, report.estate_scripts_changed) == ((), ())
    assert report.ok
