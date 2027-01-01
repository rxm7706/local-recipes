"""Story 100.15 (steward) — bmad_suite_metapackage.py writes a held member's cap.

``docs/governance/pin-policy.yaml`` caps ``bmad-method`` below 7, and the
generator wrote a bare floor, so a fresh install of the suite took BMAD core 7
(``DW-steward-100-9-2``). The behaviours here, each on a fixture repo:

1. In every mode, an active member the pin policy holds with ``hold: cap`` is
   written ``<name> >=<floor>,<cap>``; no other member gains a ceiling.
2. A capped line is read back as its floor, so a second run changes nothing.
3. A cap that appears, changes or goes moves the version stamp, as a floor does.
4. A cap row the generator cannot use stops the run: no cap on a ``hold: cap``
   row, two different caps for one member, a cap that is not an upper bound,
   or a floor at or above its cap.
5. The summary names each cap it writes.

Every test goes through ``generate`` or ``main``, and first asserts that the
entry point did not crash. No test reads the real pin policy or lock, and none
reaches the network.
"""

from __future__ import annotations

import io
import json
import os
import subprocess
import sys
import traceback
from contextlib import redirect_stdout
from pathlib import Path

import pytest
import yaml

SCRIPT = "bmad_suite_metapackage.py"
CHANNEL = "https://conda.example.invalid/chan"
STAMP = "2099.1.1"

SUITE_RECIPE = """\
schema_version: 1
context:
  name: bmad-suite
  version: "2026.10.1"
package:
  name: ${{ name }}
  version: ${{ version }}
build:
  number: 0
requirements:
  # GENERATED-BEGIN: suite-run-requirements (bmad_suite_metapackage.py — do not edit by hand)
  run:
    - bmad-method >=6.12.4
    - bmad-loop >=0.13.2
    - bmad-module-skill-forge >=12.0.0
    - if: linux or osx
      then:
        - mybmad-dashboard >=0.1.0.dev0
  # GENERATED-END: suite-run-requirements
tests:
  - script:
      - echo ok
"""

MANIFEST = """\
members:
  - name: bmad-method
  - name: bmad-loop
  - name: bmad-module-skill-forge
  - name: mybmad-dashboard
"""

# Each member recipe sits at its suite floor, so no floor moves in any test.
VERSIONS = {
    "bmad-method": "6.12.4",
    "bmad-loop": "0.13.2",
    "bmad-module-skill-forge": "12.0.0",
    "mybmad-dashboard": "0.1.0.dev0",
}

# The two real cap rows of 2026-12-06, cut to the keys the generator reads.
CAPS = [
    {"package": "bmad-method", "hold": "cap", "cap": "<7", "features": ["python"]},
    {"package": "bmad-module-skill-forge", "hold": "cap", "cap": "<13", "features": ["x"]},
]

JOURNAL_ROW_KEYS = {
    "name", "registry", "recipe_version", "moved_to",
    "floor_before", "floor", "source", "fallback",
}


def _member_recipe(name: str, version: str) -> str:
    return f"""\
schema_version: 1
context:
  name: {name}
  version: "{version}"
extra:
  cfe-upstream-registry: npm
  cfe-upstream-name: {name}
build:
  number: 0
"""


def _policy(root: Path, holds: list[dict] | None) -> None:
    path = root / "docs" / "governance" / "pin-policy.yaml"
    if holds is None:
        path.unlink(missing_ok=True)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump({"version": 1, "holds": holds}), encoding="utf-8")


def _root(tmp_path: Path, *, holds: list[dict] | None = None, suite: str = SUITE_RECIPE) -> Path:
    root = tmp_path / "repo"
    (root / "recipes" / "bmad-suite").mkdir(parents=True)
    (root / "recipes" / "bmad-suite" / "suite-members.yaml").write_text(MANIFEST, encoding="utf-8")
    (root / "recipes" / "bmad-suite" / "recipe.yaml").write_text(suite, encoding="utf-8")
    for name, version in VERSIONS.items():
        (root / "recipes" / name).mkdir()
        (root / "recipes" / name / "recipe.yaml").write_text(_member_recipe(name, version), encoding="utf-8")
    _policy(root, holds)
    return root


def _recipe(root: Path) -> str:
    return (root / "recipes" / "bmad-suite" / "recipe.yaml").read_text(encoding="utf-8")


def _run_block(root: Path) -> list[str]:
    """The stripped lines between the GENERATED markers, trailing comments cut."""
    text = _recipe(root)
    block = text[text.index("# GENERATED-BEGIN") : text.index("# GENERATED-END")]
    return [line.split("#", 1)[0].strip() for line in block.splitlines()[1:] if line.strip()]


def _version(root: Path) -> str:
    return str(yaml.safe_load(_recipe(root))["context"]["version"])


@pytest.fixture
def mod(load_module, monkeypatch):
    module = load_module(SCRIPT)
    monkeypatch.setattr(module, "_calver_stamp", lambda when=None: STAMP)
    # No real member sits under a selector since 2027-01-01 (steward Story 249.1); this suite keeps one that does.
    monkeypatch.setattr(module, "_PLATFORM_SELECTORS", {"mybmad-dashboard": "linux or osx"})
    return module


def _generate(mod, root: Path, **kwargs) -> tuple[str, SystemExit | None]:
    """``generate`` with its output captured: ``(stdout, the exit it raised or None)``.

    Any other exception becomes ``AssertionError("crash: <its exception line>")``,
    so a test never reads a crash as the refusal it expects.
    """
    out = io.StringIO()
    kwargs.setdefault("offline", "journal" not in kwargs and "lock_diff" not in kwargs)
    try:
        with redirect_stdout(out):
            mod.generate(root, **kwargs)
    except SystemExit as stop:
        return out.getvalue(), stop
    except Exception as exc:  # noqa: BLE001 - every crash is reported the same way
        raise AssertionError(f"crash: {traceback.format_exception_only(exc)[0].strip()}") from None
    return out.getvalue(), None


def _ok(mod, root: Path, **kwargs) -> str:
    out, stop = _generate(mod, root, **kwargs)
    assert stop is None, f"the generator stopped: {stop}"
    return out


# --- 1. the cap is written beside the floor --------------------------------


def test_a_capped_member_is_written_with_its_cap_beside_its_floor(mod, tmp_path):
    root = _root(tmp_path, holds=CAPS)
    _ok(mod, root)
    block = _run_block(root)
    assert "- bmad-method >=6.12.4,<7" in block
    assert "- bmad-module-skill-forge >=12.0.0,<13" in block
    assert "- bmad-loop >=0.13.2" in block
    assert "- mybmad-dashboard >=0.1.0.dev0" in block


def test_a_member_under_a_selector_is_written_with_its_cap(mod, tmp_path):
    holds = [{"package": "mybmad-dashboard", "hold": "cap", "cap": "<1", "features": ["x"]}]
    root = _root(tmp_path, holds=holds)
    _ok(mod, root)
    assert "        - mybmad-dashboard >=0.1.0.dev0,<1" in _recipe(root).splitlines()


def test_the_written_recipe_parses_with_one_run_key_and_the_capped_spec(mod, tmp_path):
    root = _root(tmp_path, holds=CAPS)
    _ok(mod, root)
    text = _recipe(root)
    assert text.count("\n  run:\n") == 1
    run = yaml.safe_load(text)["requirements"]["run"]
    assert run[0] == "bmad-method >=6.12.4,<7"
    assert run[2] == "bmad-module-skill-forge >=12.0.0,<13"


def test_main_writes_the_cap(mod, tmp_path, monkeypatch):
    root = _root(tmp_path, holds=CAPS)
    monkeypatch.setattr(sys, "argv", [SCRIPT, "--repo-root", str(root), "--offline"])
    out = io.StringIO()
    try:
        with redirect_stdout(out):
            mod.main()
    except Exception as exc:  # noqa: BLE001
        raise AssertionError(f"crash: {traceback.format_exception_only(exc)[0].strip()}") from None
    assert "- bmad-method >=6.12.4,<7" in _run_block(root)


def test_the_journal_mode_writes_the_cap_and_keeps_its_eight_keys(mod, tmp_path):
    root = _root(tmp_path, holds=CAPS)
    journal = tmp_path / "refresh.json"
    journal.write_text(
        json.dumps({"moves": [{"package": "bmad-loop", "from": "0.13.2", "to": "0.13.3"}]}),
        encoding="utf-8",
    )
    out = _ok(mod, root, journal=journal, as_json=True)
    block = _run_block(root)
    assert "- bmad-method >=6.12.4,<7" in block
    assert "- bmad-loop >=0.13.3" in block
    assert all(set(row) == JOURNAL_ROW_KEYS for row in json.loads(out)["members"])


@pytest.fixture
def hermetic_git(monkeypatch):
    """A fixture repo's git calls see no outer git state (a hook-driven run exports ``GIT_DIR``)."""
    for key in [k for k in os.environ if k.startswith("GIT_")]:
        monkeypatch.delenv(key)
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", os.devnull)
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    for who in ("AUTHOR", "COMMITTER"):
        monkeypatch.setenv(f"GIT_{who}_NAME", "t")
        monkeypatch.setenv(f"GIT_{who}_EMAIL", "t@example.invalid")


def _lock(versions: dict[str, str]) -> str:
    packages = [{"conda": f"{CHANNEL}/noarch/{n}-{v}-h0000000_0.conda"} for n, v in versions.items()]
    env = {"channels": [{"url": f"{CHANNEL}/"}], "packages": {"linux-64": packages}}
    return yaml.safe_dump({"version": 7, "environments": {"default": env}, "packages": []}, sort_keys=False)


def test_the_lock_mode_writes_the_cap(mod, tmp_path, hermetic_git):
    root = _root(tmp_path, holds=CAPS)
    (root / "pixi.lock").write_text(_lock(VERSIONS), encoding="utf-8")
    for args in (["init", "-q"], ["add", "-A"], ["commit", "-q", "-m", "base"]):
        subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True)
    _ok(mod, root, lock_diff="HEAD")
    block = _run_block(root)
    assert "- bmad-method >=6.12.4,<7" in block
    assert "- bmad-loop >=0.13.2" in block


# --- 2. a capped line is read back as its floor ----------------------------


def test_a_capped_line_is_read_back_as_its_floor(mod, tmp_path):
    root = _root(tmp_path, holds=CAPS)
    _ok(mod, root)
    assert "- bmad-method >=6.12.4,<7" in _run_block(root)
    report = json.loads(_ok(mod, root, as_json=True))
    rows = {row["name"]: row for row in report["members"]}
    assert rows["bmad-method"]["floor_before"] == "6.12.4"
    assert rows["bmad-method"]["floor"] == "6.12.4"
    assert rows["bmad-module-skill-forge"]["floor_before"] == "12.0.0"


def test_a_second_run_changes_nothing(mod, tmp_path, monkeypatch):
    root = _root(tmp_path, holds=CAPS)
    _ok(mod, root)
    first = _recipe(root)
    assert "- bmad-method >=6.12.4,<7" in _run_block(root)
    monkeypatch.setattr(mod, "_calver_stamp", lambda when=None: "2099.2.2")
    report = json.loads(_ok(mod, root, as_json=True))
    assert _recipe(root) == first
    assert report["written"] is False
    assert report["version"] == STAMP


# --- 3. a cap that appears, changes or goes moves the version stamp --------


def test_a_cap_that_appears_moves_the_version_stamp(mod, tmp_path):
    root = _root(tmp_path, holds=CAPS)
    assert _version(root) == "2026.10.1"
    _ok(mod, root)
    assert _version(root) == STAMP


def test_a_cap_that_goes_moves_the_version_stamp(mod, tmp_path, monkeypatch):
    root = _root(tmp_path, holds=CAPS)
    _ok(mod, root)
    assert "- bmad-method >=6.12.4,<7" in _run_block(root)
    _policy(root, [])
    monkeypatch.setattr(mod, "_calver_stamp", lambda when=None: "2099.2.2")
    _ok(mod, root)
    assert "- bmad-method >=6.12.4" in _run_block(root)
    assert _version(root) == "2099.2.2"


def test_a_cap_that_changes_moves_the_version_stamp(mod, tmp_path, monkeypatch):
    root = _root(tmp_path, holds=CAPS)
    _ok(mod, root)
    assert "- bmad-method >=6.12.4,<7" in _run_block(root)
    _policy(root, [{**CAPS[0], "cap": "<8"}, CAPS[1]])
    monkeypatch.setattr(mod, "_calver_stamp", lambda when=None: "2099.2.2")
    _ok(mod, root)
    assert "- bmad-method >=6.12.4,<8" in _run_block(root)
    assert _version(root) == "2099.2.2"


# --- guards: what gains no ceiling ------------------------------------------


@pytest.mark.parametrize(
    "holds",
    [
        None,
        [],
        [{"package": "bmad-method", "hold": "never-move", "features": "*"}],
        [{"package": "bmad-method", "hold": "exact", "exact": "6.12.4.*", "features": ["x"]}],
        [{"package": "django", "hold": "cap", "cap": "<6", "features": ["a"]}],
        [
            {"package": "django", "hold": "cap", "cap": "<6", "features": ["a"]},
            {"package": "django", "hold": "cap", "cap": "<6.0", "features": ["b"]},
        ],
    ],
    ids=["no-policy", "no-holds", "never-move", "exact", "not-a-member", "not-a-member-twice"],
)
def test_no_cap_hold_on_a_member_leaves_the_recipe_as_it_was(mod, tmp_path, holds):
    root = _root(tmp_path, holds=holds)
    out = _ok(mod, root)
    assert _recipe(root) == SUITE_RECIPE
    assert "capped by" not in out


def test_the_same_cap_twice_for_one_member_is_one_cap(mod, tmp_path):
    root = _root(tmp_path, holds=[CAPS[0], {**CAPS[0], "features": ["other"]}])
    _ok(mod, root)
    assert "- bmad-method >=6.12.4,<7" in _run_block(root)


def test_a_floor_equal_to_an_inclusive_cap_is_written(mod, tmp_path):
    root = _root(tmp_path, holds=[{**CAPS[0], "cap": "<=6.12.4"}])
    _ok(mod, root)
    assert "- bmad-method >=6.12.4,<=6.12.4" in _run_block(root)


# --- 4. a cap row the generator cannot use stops the run -------------------


def _stopped(mod, root: Path, **kwargs) -> str:
    """The message of the exit the generator raised; the recipe must be untouched."""
    _out, stop = _generate(mod, root, **kwargs)
    assert stop is not None, "the generator wrote a recipe from a cap it cannot use"
    assert stop.code not in (0, None)
    assert _recipe(root) == SUITE_RECIPE
    return str(stop.code)


@pytest.mark.parametrize(
    "row",
    [
        {"package": "bmad-method", "hold": "cap", "features": ["x"]},
        {"package": "bmad-method", "hold": "cap", "cap": "", "features": ["x"]},
        {"package": "bmad-method", "hold": "cap", "cap": "  ", "features": ["x"]},
        {"package": "bmad-method", "hold": "cap", "cap": 7, "features": ["x"]},
    ],
    ids=["absent", "empty", "blank", "not-a-string"],
)
def test_a_cap_hold_that_names_no_cap_stops_the_run(mod, tmp_path, row):
    message = _stopped(mod, _root(tmp_path, holds=[row]))
    assert "bmad-method" in message
    assert "cap" in message


@pytest.mark.parametrize(("first", "second"), [("<7", "<7.0"), ("<7.0", "<7"), ("<=7", "<= 7.0.0")])
def test_two_spellings_of_one_cap_are_one_cap(mod, tmp_path, first, second):
    """The policy holds ``django`` as ``<6`` and ``<6.0`` in two rows: one bound, spelled twice (review N3)."""
    root = _root(tmp_path, holds=[{**CAPS[0], "cap": first}, {**CAPS[0], "cap": second, "features": ["other"]}])
    _ok(mod, root)
    assert f"- bmad-method >=6.12.4,{first}" in _run_block(root)


@pytest.mark.parametrize("second", ["<8", "<=7", "<6.99"])
def test_two_different_caps_for_one_member_stop_the_run(mod, tmp_path, second):
    message = _stopped(mod, _root(tmp_path, holds=[CAPS[0], {**CAPS[0], "cap": second}]))
    assert "bmad-method" in message
    assert "<7" in message and second in message


@pytest.mark.parametrize("cap", [">=7", "7", "==6.*", "<7,<8", "< 7 || >9", "<"])
def test_a_cap_that_is_not_one_upper_bound_stops_the_run(mod, tmp_path, cap):
    message = _stopped(mod, _root(tmp_path, holds=[{**CAPS[0], "cap": cap}]))
    assert "bmad-method" in message
    assert "upper bound" in message


@pytest.mark.parametrize("cap", ["<6.12.4", "<6", "<=6.12.3"])
def test_a_floor_at_or_above_its_cap_stops_the_run(mod, tmp_path, cap):
    message = _stopped(mod, _root(tmp_path, holds=[{**CAPS[0], "cap": cap}]))
    assert "bmad-method" in message
    assert "6.12.4" in message and cap in message


def test_a_journal_move_past_the_cap_stops_the_run(mod, tmp_path):
    """A held member new to the suite has nothing to hold it at, so the journal's move stands: over the cap, it stops."""
    root = _root(tmp_path, holds=CAPS, suite=SUITE_RECIPE.replace("    - bmad-method >=6.12.4\n", ""))
    journal = tmp_path / "refresh.json"
    journal.write_text(
        json.dumps({"moves": [{"package": "bmad-method", "from": "6.12.4", "to": "7.2.0"}]}),
        encoding="utf-8",
    )
    _out, stop = _generate(mod, root, journal=journal)
    assert stop is not None, "the generator wrote a floor its cap excludes"
    assert "bmad-method" in str(stop.code) and "7.2.0" in str(stop.code) and "<7" in str(stop.code)
    assert "bmad-method" not in _recipe(root).split("# GENERATED-BEGIN")[1].split("# GENERATED-END")[0]


def test_a_cap_the_generator_cannot_use_stops_the_dry_run_too(mod, tmp_path):
    message = _stopped(mod, _root(tmp_path, holds=[{**CAPS[0], "cap": "<6"}]), dry_run=True)
    assert "bmad-method" in message


# --- 5. the summary names each cap ------------------------------------------


def test_the_summary_names_each_cap_it_writes(mod, tmp_path):
    root = _root(tmp_path, holds=CAPS)
    out = _ok(mod, root, dry_run=True)
    assert _recipe(root) == SUITE_RECIPE
    assert "capped by docs/governance/pin-policy.yaml" in out
    capped = out[out.index("capped by") :].splitlines()[1:3]
    assert [line.split() for line in capped] == [
        ["bmad-method", "<7", "*"],
        ["bmad-module-skill-forge", "<13", "*"],
    ]


def test_the_summary_marks_only_a_cap_the_recipe_does_not_already_carry(mod, tmp_path):
    root = _root(tmp_path, holds=CAPS)
    _ok(mod, root)
    out = _ok(mod, root)
    assert "capped by docs/governance/pin-policy.yaml" in out
    capped = out[out.index("capped by") :].splitlines()[1:3]
    assert [line.split() for line in capped] == [["bmad-method", "<7"], ["bmad-module-skill-forge", "<13"]]
