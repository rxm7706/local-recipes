"""spec-39-4-optional-pixi-feature-bundle-cap-4: the opt-in `bmad-suite-full`
pixi feature (CAP-4 of spec-bmad-suite-metapackage).

Structural (tomllib) checks: the feature exists with the right channel + floor,
`local-recipes` does not compose it, `local-recipes`'s own explicit `bmad-*`
member pins are untouched, and `feature.bmad-ui` (dashboards) is unaffected.
Plus an optional live-solver guard (`pixi lock --check`) that skips cleanly
when `pixi` is not on PATH -- never a false failure in a pixi-less CI shard.
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import tomllib
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]

# The explicit bmad-* member pins carried under
# [feature.local-recipes.dependencies] (baseline_revision
# a35b7d5e59b731ef6bc7b9c42bb96c148cc57521; bmad-method-wds-expansion left the set
# 2026-09-05 when upstream deprecated it and bmad-eval-quality took its suite seat).
# No story may remove or replace any of them -- the factory default keeps every
# explicit pin for pipeline-truth / doctor drift granularity.
#
# bmad-eval-quality JOINED this set 2026-09-09 (mason Story 14.1). It had been
# parked in the linux-64/osx-arm64 target tables for exactly one reason -- the
# channel carried only the `__unix` noarch variant, so a win-64 solve could not
# resolve it. Both variants of 1.3.0 are published now, so the platform split was
# retired and the pin became platform-agnostic; `test_eval_quality_pin_lives_in_
# the_shared_table` below asserts the new placement.
#
# (Two more active suite members, bmad-module-skill-forge and mybmad-dashboard,
# live in [feature.local-recipes.target.linux-64.dependencies] and
# [feature.bmad-ui.dependencies] respectively -- out of this AC's scope.)
BASELINE_LOCAL_RECIPES_BMAD_PINS = {
    "bmad-method",
    "bmad-builder",
    "bmad-creative-intelligence-suite",
    "bmad-dashboard",
    "bmad-eval-quality",
    "bmad-loop",
    "bmad-method-test-architecture-enterprise",
    "bmad-module-template",
    "bmad-utility-skills",
    "bmad-labs-skills",
    "bmad-manticore",
}

# feature.bmad-ui's dependency table, byte-identical to the baseline this
# story must not touch (spec's own AC). Steward Story 67.1 (2026-09-26) added
# the postgresql pin: mybmad-dashboard's `postgresql >=14` floated to 18, and
# the estate holds PostgreSQL 17 in every environment (CUTOVR-CAP-12).
BASELINE_BMAD_UI_DEPENDENCIES = {
    "bmad-dashboard": ">=1.2.2.dev0",
    "mybmad-dashboard": ">=0.1.0.dev0",
    "postgresql": ">=17.11,<18",
}


def _data() -> dict:
    return tomllib.loads((REPO / "pixi.toml").read_text(encoding="utf-8"))


def test_bmad_suite_full_feature_declares_selfexplainml_and_a_calver_floor() -> None:
    feat = _data()["feature"]["bmad-suite-full"]
    assert "SelfExplainML" in feat["channels"]
    assert "conda-forge" in feat["channels"]

    deps = feat["dependencies"]
    # A calver FLOOR (">=YYYY.M.D"), never a pinned literal: the floor moves on
    # every upgrade sweep (2026.9.5 on 2026-09-05, 2026.9.9 on 2026-09-12) and
    # a pinned string here turned marshal's second verify command red on
    # `main` for six days without anyone touching this feature.
    assert re.fullmatch(r">=2026\.\d{1,2}\.\d{1,2}", deps["bmad-suite"]), deps["bmad-suite"]


def test_bmad_suite_full_feature_is_linux_64_only_and_does_not_duplicate_member_pins() -> None:
    """Platform-selectors matrix row: the feature scopes itself to linux-64
    (bmad-module-skill-forge's SelfExplainML build is linux-64-only) instead
    of duplicating that skip per member -- so bmad-suite-full's own
    dependency table must carry only the metapackage + its python floor,
    never an individual bmad-* member pin.
    """
    feat = _data()["feature"]["bmad-suite-full"]
    assert feat["platforms"] == ["linux-64"]

    deps = feat["dependencies"]
    member_pins = {k for k in deps if k.startswith("bmad") and k != "bmad-suite"}
    assert not member_pins, f"bmad-suite-full duplicates per-member pin(s): {member_pins}"


def test_install_matrix_documents_the_greenfield_one_pin_path() -> None:
    """Greenfield-docs matrix row: install-matrix.md must name the feature
    and show a one-pin install example, or the section counts as absent.

    The fold moved the Spec's companions from ``planning-artifacts/specs/spec-pyforge-steward/`` into the
    ``pyforge-steward/`` folder of steward's initiative in the v7 planning store. The path is written out, not asked
    of ``pyforge.core.planning_store``: this suite runs in ``pyforge-ci``, which has no ``pyforge.core`` installed.
    """
    text = (REPO / "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward"
            "/pyforge-steward/install-matrix.md").read_text(encoding="utf-8")
    assert "Greenfield one-pin" in text
    assert "bmad-suite-full" in text
    assert "pixi install -e bmad-suite-full" in text or "pixi add --feature bmad-suite-full" in text


def test_local_recipes_env_does_not_compose_bmad_suite_full() -> None:
    data = _data()
    assert "bmad-suite-full" not in data["environments"]["local-recipes"]


def test_local_recipes_bmad_member_pins_are_unchanged() -> None:
    deps = _data()["feature"]["local-recipes"]["dependencies"]
    present_bmad_keys = {k for k in deps if k.startswith("bmad")}

    missing = BASELINE_LOCAL_RECIPES_BMAD_PINS - present_bmad_keys
    assert not missing, f"pre-existing bmad-* pin(s) removed from local-recipes: {missing}"
    # No new bmad-* pin was slipped in here either -- this story only adds the
    # opt-in bmad-suite-full feature, never a new explicit member pin.
    assert present_bmad_keys == BASELINE_LOCAL_RECIPES_BMAD_PINS


def test_bmad_ui_feature_is_untouched() -> None:
    feat = _data()["feature"]["bmad-ui"]
    assert feat["dependencies"] == BASELINE_BMAD_UI_DEPENDENCIES
    assert "bmad-suite" not in feat["dependencies"]


def test_bmad_suite_full_environment_composes_only_its_own_feature() -> None:
    env = _data()["environments"]["bmad-suite-full"]
    # steward Story 148.1: every environment composes the one Python declaration first; Story 149.2: an
    # environment that carries nodejs composes the one nodejs declaration next.
    assert env["features"] == ["interpreter", "node", "bmad-suite-full"]
    assert env.get("no-default-feature") is True


@pytest.mark.skipif(shutil.which("pixi") is None, reason="pixi not on PATH")
@pytest.mark.skipif(
    os.environ.get("PIXI_ENVIRONMENT_NAME") == "pyforge-ci",
    reason="pyforge-ci's pyforge-deps-test sweep is documented pure-stdlib/no-network "
    "(see test_ot_handoffs.py's module docstring); pixi is on PATH there too "
    "(feature.python pins it), so the shutil.which guard alone would not skip",
)
def test_pixi_lock_check_resolves_the_bmad_suite_full_environment() -> None:
    """Live solver proof (CI-capable hardware only): the lean bmad-suite-full
    environment actually resolves. `pixi lock` in this workspace's pinned
    pixi (0.78.0) has no per-environment `-e` selector, so this locks/verifies
    the whole workspace lock file rather than only the new environment --
    `--check` still fails loudly if bmad-suite-full (or anything else) can't
    solve against the committed pixi.lock.
    """
    proc = subprocess.run(
        ["pixi", "lock", "--check"],
        cwd=REPO,
        capture_output=True,
        text=True,
        timeout=300,
        check=False,
    )
    assert proc.returncode == 0, (
        f"pixi lock --check failed (stdout={proc.stdout!r} stderr={proc.stderr!r})"
    )


def test_eval_quality_pin_lives_in_the_shared_table() -> None:
    """Mason Story 14.1 (2026-09-09) reverses Story 45.1's platform split.

    45.1 put this pin in the linux-64 / osx-arm64 target tables for one reason:
    the channel carried only the ``__unix`` noarch variant, so a win-64 solve of
    the local-recipes feature could not resolve it. Both variants of 1.3.0 are
    now published (``__unix`` heeef243_0 and ``__win`` h2fd06db_0, confirmed in
    the SERVED repodata), which was the story's own stated precondition for the
    pin "leaving the target tables" -- so the split has no reason to exist and
    the pin is platform-agnostic again.

    The floor tracks the newest PUBLISHED build, never the newest the recipe
    builds -- a floor above what the channel serves reds every solve. 1.4.1 was
    published (both ``__unix`` and ``__win``) in the same change that raised
    this floor, so the two moved together. The bmad-suite advance (PR #1607,
    2026-09-26) moved it to 4.3.0 by the same rule, once the ``__win`` 4.3.0
    build was on the channel.
    The estate refresh of 2026-12-21 moved it to 10.3.0; the lock solves that
    version on all three platforms.
    """
    feat = _data()["feature"]["local-recipes"]
    assert feat["dependencies"]["bmad-eval-quality"] == ">=10.3.0"
    assert "bmad-method-wds-expansion" not in feat["dependencies"]
    for plat in ("linux-64", "osx-arm64", "win-64"):
        deps = feat["target"].get(plat, {}).get("dependencies", {})
        assert "bmad-eval-quality" not in deps, plat


# --- steward Story 164.6: the metapackage's run block follows the manifest ------------------------------------------
#
# The manifest (`recipes/bmad-suite/suite-members.yaml`) is the one roster; the generator writes the metapackage's run
# block from it. These tests hold the two together and hold the Guild environment's member pins to it. They read both
# files with the standard library, since `pyforge-ci` (where `pyforge-deps-test` runs this directory) carries no YAML
# parser; where PyYAML is importable, a further test proves the standard-library reading equals the real parser's.

_MANIFEST = REPO / "recipes" / "bmad-suite" / "suite-members.yaml"
_SUITE_RECIPE = REPO / "recipes" / "bmad-suite" / "recipe.yaml"
_RUN_BEGIN = "# GENERATED-BEGIN: suite-run-requirements"
_RUN_END = "# GENERATED-END: suite-run-requirements"
_MEMBER_LINE = re.compile(r"^  - name:\s*(\S+)\s*$")
_DEPRECATED_LINE = re.compile(r"^    deprecated:\s*true\s*$")
_RUN_ITEM = re.compile(r"^\s+-\s+([a-z0-9][a-z0-9._-]*)(?:\s|$)")


def _manifest_members(text: str) -> dict[str, bool]:
    """``{name: deprecated}`` for every member row of the manifest, in order."""
    members: dict[str, bool] = {}
    current: str | None = None
    for line in text.splitlines():
        hit = _MEMBER_LINE.match(line)
        if hit:
            current = hit.group(1)
            members[current] = False
        elif current is not None and _DEPRECATED_LINE.match(line):
            members[current] = True
    return members


def _run_block_names(text: str) -> list[str]:
    """The package names of the metapackage's generated run block, selector-guarded entries included."""
    begin, end = text.index(_RUN_BEGIN), text.index(_RUN_END)
    names: list[str] = []
    for line in text[begin:end].splitlines()[1:]:
        hit = _RUN_ITEM.match(line)
        if hit and hit.group(1) not in {"if", "then", "else"}:
            names.append(hit.group(1))
    return names


def _suite_member_findings(manifest_text: str, recipe_text: str) -> list[str]:
    """Each active manifest member absent from the run block, and each deprecated or unknown one present in it."""
    members = _manifest_members(manifest_text)
    run = _run_block_names(recipe_text)
    findings = [f"active member {name} is absent from requirements.run" for name, dep in members.items() if not dep and name not in run]
    findings += [f"deprecated member {name} is in requirements.run" for name in run if members.get(name) is True]
    findings += [f"{name} is in requirements.run but not in the manifest" for name in run if name not in members]
    return findings


def test_metapackage_run_block_names_exactly_the_manifest_active_members() -> None:
    findings = _suite_member_findings(_MANIFEST.read_text(encoding="utf-8"), _SUITE_RECIPE.read_text(encoding="utf-8"))
    assert not findings, "\n".join(findings)


_FIXTURE_MANIFEST = """members:
  - name: alpha
    description: a
  - name: beta
    urls:
      - https://example.invalid/beta
  - name: gamma
    deprecated: true
    notes: left
"""


def _fixture_recipe(*run_lines: str) -> str:
    body = "\n".join(f"    - {line}" for line in run_lines)
    return f"requirements:\n  {_RUN_BEGIN}\n  run:\n{body}\n  {_RUN_END}\n"


def test_suite_member_check_fails_on_a_missing_active_or_a_present_deprecated_member() -> None:
    """The check is not vacuous: each of the three shapes it exists for is a finding, and the agreeing shape is not."""
    assert _suite_member_findings(_FIXTURE_MANIFEST, _fixture_recipe("alpha >=1", "beta >=2  # b")) == []
    assert _suite_member_findings(_FIXTURE_MANIFEST, _fixture_recipe("alpha >=1")) == [
        "active member beta is absent from requirements.run"
    ]
    assert _suite_member_findings(_FIXTURE_MANIFEST, _fixture_recipe("alpha >=1", "beta >=2", "gamma >=3")) == [
        "deprecated member gamma is in requirements.run"
    ]
    guarded = (
        f"requirements:\n  {_RUN_BEGIN}\n  run:\n    - alpha >=1\n    - if: linux\n      then:\n"
        f"        - beta >=2\n        - delta >=4\n  {_RUN_END}\n"
    )
    assert _suite_member_findings(_FIXTURE_MANIFEST, guarded) == ["delta is in requirements.run but not in the manifest"]


def test_the_standard_library_reading_equals_the_yaml_parser() -> None:
    yaml = pytest.importorskip("yaml")
    manifest = yaml.safe_load(_MANIFEST.read_text(encoding="utf-8"))["members"]
    assert _manifest_members(_MANIFEST.read_text(encoding="utf-8")) == {m["name"]: bool(m.get("deprecated")) for m in manifest}

    run: list[str] = []
    for item in yaml.safe_load(_SUITE_RECIPE.read_text(encoding="utf-8"))["requirements"]["run"]:
        for spec in item["then"] if isinstance(item, dict) else [item]:
            run.append(spec.split()[0])
    assert _run_block_names(_SUITE_RECIPE.read_text(encoding="utf-8")) == run


def test_guild_pins_no_member_that_left_the_suite() -> None:
    """The Guild environment's bmad-* member pins follow the manifest: none names a deprecated member."""
    members = _manifest_members(_MANIFEST.read_text(encoding="utf-8"))
    feat = _data()["feature"]["pyforge-guild"]
    tables = [feat.get("dependencies", {})] + [t.get("dependencies", {}) for t in feat.get("target", {}).values()]
    pinned = {name for table in tables for name in table if name in members}
    departed = sorted(name for name in pinned if members[name])
    assert not departed, f"pyforge-guild still pins members that left the suite: {departed}"
