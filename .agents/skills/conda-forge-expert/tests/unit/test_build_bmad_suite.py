"""Story 100.15 (steward) — build_bmad_suite.py skips only what is really built.

The first build of ``bmad-suite 2026.12.6`` (2026-12-06) showed three ways
``--skip-existing`` skipped a build it should have run, and one check the chain
did not make:

1. rattler-build moves a package whose test failed to ``broken/``; the old
   glob found it there, so a second run skipped all fourteen and printed the
   chain as complete.
2. The glob for ``bmad-method`` matched
   ``bmad-method-test-architecture-enterprise-*.conda``.
3. An artifact of another version, or another build number, than the member
   recipe's counted as built.
4. A member recipe below its suite floor was built anyway; its artifact then
   shadowed the published one under strict channel priority and the
   metapackage's test environment did not solve.

Every test drives ``main`` on a fixture tree with the build step stubbed, and
asserts on which recipes the chain would build. No test runs rattler-build.
"""

from __future__ import annotations

from pathlib import Path

import pytest

SCRIPT = "build_bmad_suite.py"

MANIFEST = """\
members:
  - name: bmad-method
  - name: bmad-loop
  - name: bmad-method-test-architecture-enterprise
  - name: mybmad-dashboard
  - name: bmad-autopilot
    deprecated: true
"""

SUITE_RECIPE = """\
schema_version: 1
context:
  name: bmad-suite
  version: "2026.12.6"
package:
  name: ${{ name }}
  version: ${{ version }}
build:
  number: 0
  noarch: generic
requirements:
  # GENERATED-BEGIN: suite-run-requirements (bmad_suite_metapackage.py — do not edit by hand)
  run:
    - bmad-method >=6.12.4,<7        # a capped floor
    - bmad-loop >=0.13.2             # a bare floor
    - bmad-method-test-architecture-enterprise >=1.27.2
    - if: linux or osx
      then:
        - mybmad-dashboard >=0.1.0.dev0
  # GENERATED-END: suite-run-requirements
tests:
  - script:
      - echo ok
"""

MEMBER_RECIPE = """\
schema_version: 1
context:
  version: "{version}"
package:
  name: {name}
  version: ${{{{ version }}}}
build:
  number: {number}
"""

# (version, build number) of each member recipe, all at or above their floors.
MEMBERS: dict[str, tuple[str, int]] = {
    "bmad-method": ("6.12.4", 1),
    "bmad-loop": ("0.13.2", 0),
    "bmad-method-test-architecture-enterprise": ("1.27.2", 0),
    "mybmad-dashboard": ("0.1.0.dev0", 1),
}

# One real-shaped artifact per member, as rattler-build names them.
ARTIFACTS: dict[str, str] = {
    "bmad-method": "noarch/bmad-method-6.12.4-h98f672e_1.conda",
    "bmad-loop": "noarch/bmad-loop-0.13.2-pyh15c2a9a_0.conda",
    "bmad-method-test-architecture-enterprise": (
        "noarch/bmad-method-test-architecture-enterprise-1.27.2-ha7a566d_0.conda"
    ),
    "mybmad-dashboard": "linux-64/mybmad-dashboard-0.1.0.dev0-py311h7371cdb_1.conda",
}
SUITE_ARTIFACT = "noarch/bmad-suite-2026.12.6-h76f217f_0.conda"
ALL = [*MEMBERS, "bmad-suite"]


def _write(path: Path, text: str = "") -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _put(root: Path, *relative: str) -> None:
    """Create empty artifacts under ``build_artifacts/linux64/``."""
    for rel in relative:
        _write(root / "build_artifacts" / "linux64" / rel)


def _set_member(root: Path, name: str, version: str, number: int) -> None:
    _write(
        root / "recipes" / name / "recipe.yaml",
        MEMBER_RECIPE.format(name=name, version=version, number=number),
    )


@pytest.fixture
def chain(load_module, tmp_path, monkeypatch):
    """A fixture repo and a runner: ``run(*argv) -> (exit code, recipes built)``."""
    mod = load_module(SCRIPT)
    root = tmp_path / "repo"
    _write(root / "recipes" / "bmad-suite" / "suite-members.yaml", MANIFEST)
    _write(root / "recipes" / "bmad-suite" / "recipe.yaml", SUITE_RECIPE)
    for name, (version, number) in MEMBERS.items():
        _set_member(root, name, version, number)
    _write(root / ".agents" / "scripts" / "conda-forge-expert" / "native-build.sh", "#!/bin/sh\n")

    built: list[str] = []

    def fake_build(repo_root: Path, recipe_rel: str, *, dry_run: bool) -> int:
        if not dry_run:
            built.append(recipe_rel.removeprefix("recipes/"))
        return 0

    monkeypatch.setattr(mod, "_run_build", fake_build)

    def run(*argv: str) -> tuple[int, list[str]]:
        built.clear()
        code = mod.main(["--repo-root", str(root), *argv])
        return code, list(built)

    run.root = root  # type: ignore[attr-defined]
    return run


# --- what --skip-existing skips -------------------------------------------


def test_nothing_built_yet_builds_every_member_then_the_metapackage(chain):
    code, built = chain("--skip-existing")
    assert code == 0
    assert sorted(built) == sorted(ALL)
    assert built[-1] == "bmad-suite"


def test_every_artifact_present_at_the_recipes_version_and_build_skips_all(chain):
    """The guard: a real artifact of the recipe's own version and build is skipped."""
    _put(chain.root, *ARTIFACTS.values(), SUITE_ARTIFACT)
    code, built = chain("--skip-existing")
    assert code == 0
    assert built == []


def test_a_metapackage_left_in_broken_is_built_again(chain):
    """rattler-build moves a package whose test failed to broken/: it is not built."""
    _put(chain.root, *ARTIFACTS.values(), "broken/bmad-suite-2026.12.6-h76f217f_0.conda")
    code, built = chain("--skip-existing")
    assert code == 0
    assert built == ["bmad-suite"]


def test_a_member_left_in_broken_is_built_again(chain):
    present = [rel for name, rel in ARTIFACTS.items() if name != "bmad-loop"]
    _put(chain.root, *present, SUITE_ARTIFACT, "broken/bmad-loop-0.13.2-pyh15c2a9a_0.conda")
    _code, built = chain("--skip-existing")
    assert built == ["bmad-loop"]


def test_a_longer_package_name_does_not_stand_in_for_a_member(chain):
    """bmad-method-test-architecture-enterprise-*.conda is not a bmad-method artifact."""
    present = [rel for name, rel in ARTIFACTS.items() if name != "bmad-method"]
    _put(chain.root, *present, SUITE_ARTIFACT)
    _code, built = chain("--skip-existing")
    assert built == ["bmad-method"]


@pytest.mark.parametrize(
    ("stale", "why"),
    [
        ("noarch/bmad-loop-0.12.0-pyhb2a4193_1.conda", "an older version"),
        ("noarch/bmad-loop-0.13.2-pyh15c2a9a_1.conda", "another build number"),
        ("noarch/bmad-loop-0.13.20-pyh15c2a9a_0.conda", "a version the recipe's is a prefix of"),
        ("noarch/bmad-loop-0.13.2-pyh15c2a9a_10.conda", "a build number the recipe's is a suffix of"),
    ],
)
def test_an_artifact_of_another_version_or_build_is_not_the_recipes(chain, stale, why):
    present = [rel for name, rel in ARTIFACTS.items() if name != "bmad-loop"]
    _put(chain.root, *present, SUITE_ARTIFACT, stale)
    _code, built = chain("--skip-existing")
    assert built == ["bmad-loop"], why


def test_any_variant_of_the_recipes_version_and_build_counts(chain):
    """A member with several variants is built when none exists, skipped when one does."""
    present = [rel for name, rel in ARTIFACTS.items() if name != "mybmad-dashboard"]
    _put(
        chain.root,
        *present,
        SUITE_ARTIFACT,
        "linux-64/mybmad-dashboard-0.1.0.dev0-py314h7b2e4f6_1.conda",
    )
    _code, built = chain("--skip-existing")
    assert built == []


def test_an_artifact_outside_a_channel_subdir_is_not_built(chain):
    """Only <config>/<subdir>/ holds built packages; a stray copy elsewhere does not count."""
    present = [rel for name, rel in ARTIFACTS.items() if name != "bmad-loop"]
    _put(chain.root, *present, SUITE_ARTIFACT, "bld/work/bmad-loop-0.13.2-pyh15c2a9a_0.conda")
    _code, built = chain("--skip-existing")
    assert built == ["bmad-loop"]


def test_a_recipe_whose_version_is_not_a_literal_is_built(chain):
    """With no version to compare, the chain builds rather than trust an artifact."""
    _write(
        chain.root / "recipes" / "bmad-loop" / "recipe.yaml",
        "schema_version: 1\npackage:\n  name: bmad-loop\n  version: ${{ version }}\nbuild:\n  number: 0\n",
    )
    _put(chain.root, *ARTIFACTS.values(), SUITE_ARTIFACT)
    _code, built = chain("--skip-existing")
    assert built == ["bmad-loop"]


def test_without_skip_existing_everything_is_built(chain):
    _put(chain.root, *ARTIFACTS.values(), SUITE_ARTIFACT)
    code, built = chain()
    assert code == 0
    assert sorted(built) == sorted(ALL)


# --- a member recipe below its suite floor --------------------------------


def test_a_member_below_its_floor_stops_the_chain_before_any_build(chain, capsys):
    _set_member(chain.root, "bmad-loop", "0.12.0", 1)
    code, built = chain()
    out = capsys.readouterr().out
    assert code == 1
    assert built == []
    assert "bmad-loop" in out and "0.12.0" in out and "0.13.2" in out


def test_a_capped_floor_is_read_as_its_lower_bound(chain, capsys):
    _set_member(chain.root, "bmad-method", "6.12.1", 0)
    code, built = chain()
    out = capsys.readouterr().out
    assert code == 1
    assert built == []
    assert "bmad-method" in out and "6.12.1" in out and "6.12.4" in out
    tea = "bmad-method-test-architecture-enterprise"
    assert not any(tea in line and "below" in line for line in out.splitlines())


def test_a_member_under_a_selector_is_checked_too(chain, capsys):
    _set_member(chain.root, "mybmad-dashboard", "0.0.9", 0)
    code, built = chain()
    assert code == 1
    assert built == []
    assert "mybmad-dashboard" in capsys.readouterr().out


def test_every_member_below_its_floor_is_named_at_once(chain, capsys):
    _set_member(chain.root, "bmad-method", "6.12.1", 0)
    _set_member(chain.root, "bmad-loop", "0.12.0", 1)
    code, _built = chain()
    out = capsys.readouterr().out
    assert code == 1
    assert "bmad-method" in out and "bmad-loop" in out


def test_the_dry_run_reports_a_member_below_its_floor(chain, capsys):
    _set_member(chain.root, "bmad-loop", "0.12.0", 1)
    code, built = chain("--dry-run")
    assert code == 1
    assert built == []
    assert "0.13.2" in capsys.readouterr().out


def test_members_only_builds_a_member_below_its_floor_and_says_so(chain, capsys):
    """Without the metapackage there is no solve to break: the chain builds and notes it."""
    _set_member(chain.root, "bmad-loop", "0.12.0", 1)
    code, built = chain("--members-only")
    out = capsys.readouterr().out
    assert code == 0
    assert sorted(built) == sorted(MEMBERS)
    assert "bmad-loop" in out and "0.12.0" in out and "0.13.2" in out


def test_a_member_above_its_cap_stops_the_chain_before_any_build(chain, capsys):
    """The twin of the floor check (review S1): a local 7.2.0 would shadow the published 6.12.4 under ``<7``."""
    _set_member(chain.root, "bmad-method", "7.2.0", 0)
    code, built = chain()
    out = capsys.readouterr().out
    assert code == 1
    assert built == []
    assert any("bmad-method" in line and "7.2.0" in line and "<7" in line for line in out.splitlines())


@pytest.mark.parametrize(("cap", "version", "stops"), [
    ("<7", "6.99.0", False),
    ("<7", "7.0.0.dev0", False),
    ("<7", "7", True),
    ("<=7", "7.0", False),
    ("<=7", "7.0.1", True),
])
def test_a_cap_excludes_what_its_operator_says(chain, cap, version, stops):
    recipe = chain.root / "recipes" / "bmad-suite" / "recipe.yaml"
    recipe.write_text(recipe.read_text(encoding="utf-8").replace(">=6.12.4,<7", f">=6.12.4,{cap}"), encoding="utf-8")
    _set_member(chain.root, "bmad-method", version, 0)
    code, built = chain()
    assert (code, built == []) == ((1, True) if stops else (0, False))


@pytest.mark.parametrize(("member", "spec", "version"), [
    ("bmad-loop", "bmad-loop >=0.13.2,!=0.13.5", "0.12.0"),
    ("bmad-method", "bmad-method >=6.12.4,<7,!=6.13.0", "7.2.0"),
    ("bmad-method", "bmad-method >=6.12.4,!=6.13.0,<7", "7.2.0"),
    ("bmad-method", "bmad-method >=6.12.4, <7", "7.2.0"),
])
def test_a_spec_with_more_than_a_cap_after_its_floor_is_still_checked(chain, capsys, member, spec, version):
    """A clause the generator does not write must not drop the member out of the check (review R3)."""
    recipe = chain.root / "recipes" / "bmad-suite" / "recipe.yaml"
    text = recipe.read_text(encoding="utf-8")
    old = next(line for line in text.splitlines() if line.strip().startswith(f"- {member} >="))
    indent = old[: len(old) - len(old.lstrip())]
    recipe.write_text(text.replace(old, f"{indent}- {spec}"), encoding="utf-8")
    _set_member(chain.root, member, version, 0)
    code, built = chain()
    assert code == 1
    assert built == []
    assert any(member in line and version in line for line in capsys.readouterr().out.splitlines())


def test_members_only_builds_a_member_above_its_cap_and_says_so(chain, capsys):
    _set_member(chain.root, "bmad-method", "7.2.0", 0)
    code, built = chain("--members-only")
    out = capsys.readouterr().out
    assert code == 0
    assert sorted(built) == sorted(MEMBERS)
    assert "7.2.0" in out and "<7" in out


@pytest.mark.parametrize("version", ["0.13.2", "0.13.3", "0.14.0", "1.0.0.dev0"])
def test_a_member_at_or_above_its_floor_passes(chain, version):
    _set_member(chain.root, "bmad-loop", version, 0)
    code, built = chain()
    assert code == 0
    assert sorted(built) == sorted(ALL)


def test_a_member_the_suite_recipe_does_not_floor_passes(chain):
    """A member new to the manifest has no floor yet; that is not a finding."""
    recipe = chain.root / "recipes" / "bmad-suite" / "recipe.yaml"
    recipe.write_text(
        recipe.read_text(encoding="utf-8").replace("    - bmad-loop >=0.13.2             # a bare floor\n", ""),
        encoding="utf-8",
    )
    _set_member(chain.root, "bmad-loop", "0.0.1", 0)
    code, built = chain()
    assert code == 0
    assert "bmad-loop" in built
