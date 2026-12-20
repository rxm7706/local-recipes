"""Story 100.13 (steward) — bmad_suite_metapackage.py takes its moves from the lock.

Four behaviours, each on a fixture repo (most hold a small ``pixi.lock``):

1. ``--lock-diff <git ref>``: a member whose locked version differs between
   ``git show <ref>:pixi.lock`` and the working tree's ``pixi.lock`` moves to
   the version locked now; the journal mode's floor rule then applies, so a
   member that did not move keeps its floor, or rises to its own member
   recipe's version when that is higher. No network.
2. The upstream mode (neither ``--journal`` nor ``--lock-diff``): a member
   ``docs/governance/pin-policy.yaml`` holds keeps the higher of its suite
   floor and its locked version, and is never raised to an upstream release.
3. The upstream mode, with and without ``--offline``, never writes a floor
   below the member's current suite floor: a floor only ever rises.
4. In every mode, a member the pin policy holds is never floored past the
   higher of its suite floor and its locked version (its suite floor alone
   when the lock does not hold it).
5. A pin policy or a lock that is present but unreadable or of the wrong
   shape stops the run with the script's own message; it never reads as
   "nothing is held".

No test reads the real ``pixi.lock`` or reaches the network.
"""

from __future__ import annotations

import io
import json
import os
import subprocess
import sys
from contextlib import redirect_stdout
from pathlib import Path

import pytest
import yaml

SCRIPT = "bmad_suite_metapackage.py"
CHANNEL = "https://conda.example.invalid/chan"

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
    - bmad-method >=6.12.2
    - bmad-loop >=0.12.0
    - bmad-module-skill-forge >=3.0.0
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
"""

# The two real hold rows of 2026-12-06, cut to the keys the generator reads.
POLICY_CAPS = [
    {"package": "bmad-method", "hold": "cap", "cap": "<7", "features": ["python"]},
    {"package": "bmad-module-skill-forge", "hold": "cap", "cap": "<13", "features": ["x"]},
    {"package": "nodejs", "hold": "never-move", "features": "*"},
]

JOURNAL_ROW_KEYS = {
    "name", "registry", "recipe_version", "moved_to",
    "floor_before", "floor", "source", "fallback",
}


@pytest.fixture(autouse=True)
def _hermetic_git(monkeypatch):
    """The fixture repos, and the script's own git calls, see no outer git state.

    A hook-driven run exports ``GIT_DIR`` and friends; with them set, a
    ``git -C <fixture>`` would act on the real repository.
    """
    for key in [k for k in os.environ if k.startswith("GIT_")]:
        monkeypatch.delenv(key)
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", os.devnull)
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    for who in ("AUTHOR", "COMMITTER"):
        monkeypatch.setenv(f"GIT_{who}_NAME", "t")
        monkeypatch.setenv(f"GIT_{who}_EMAIL", "t@example.invalid")


def _git(repo: Path, *args: str) -> str:
    done = subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, text=True, check=True
    )
    return done.stdout.strip()


def _conda(name: str, version: str, *, build: str = "h0000000_0",
           subdir: str = "noarch", ext: str = ".conda") -> dict[str, str]:
    return {"conda": f"{CHANNEL}/{subdir}/{name}-{version}-{build}{ext}"}


def _lock(envs: dict[str, object]) -> str:
    """A ``pixi.lock`` with the one part the generator reads: environments.

    ``envs`` maps an environment to a list of entries (placed under
    ``linux-64``) or to a ``{platform: [entries]}`` mapping.
    """
    environments = {}
    for env, packages in envs.items():
        if not isinstance(packages, dict):
            packages = {"linux-64": packages}
        environments[env] = {"channels": [{"url": f"{CHANNEL}/"}], "packages": packages}
    return yaml.safe_dump(
        {"version": 7, "environments": environments, "packages": []}, sort_keys=False
    )


def _member_recipe(name: str, version: str, registry: str) -> str:
    upstream = f"org/{name}" if registry == "github" else name
    return f"""\
schema_version: 1
context:
  name: {name}
  version: "{version}"
extra:
  cfe-upstream-registry: {registry}
  cfe-upstream-name: {upstream}
build:
  number: 0
"""


def _root(
    tmp_path: Path,
    *,
    now: str | None,
    before: str | None = None,
    commit: bool = False,
    holds: list[dict] | None = None,
    suite: str = SUITE_RECIPE,
    versions: dict[str, str] | None = None,
) -> Path:
    """A fixture repo root. ``before`` is committed as ``pixi.lock`` (HEAD);
    ``now`` is then written over it in the working tree. ``commit`` makes a
    HEAD commit even when there is no ``before`` lock. ``versions`` overrides
    a member recipe's ``context.version``."""
    root = tmp_path / "repo"
    suite_dir = root / "recipes" / "bmad-suite"
    suite_dir.mkdir(parents=True)
    (suite_dir / "suite-members.yaml").write_text(MANIFEST, encoding="utf-8")
    (suite_dir / "recipe.yaml").write_text(suite, encoding="utf-8")
    for name, ver, reg in (
        ("bmad-method", "6.12.1", "npm"),
        ("bmad-loop", "0.12.0", "github"),
        ("bmad-module-skill-forge", "2.2.0", "npm"),
    ):
        d = root / "recipes" / name
        d.mkdir(parents=True)
        ver = (versions or {}).get(name, ver)
        (d / "recipe.yaml").write_text(_member_recipe(name, ver, reg), encoding="utf-8")
    if holds is not None:
        gov = root / "docs" / "governance"
        gov.mkdir(parents=True)
        (gov / "pin-policy.yaml").write_text(
            yaml.safe_dump({"version": 1, "holds": holds}, sort_keys=False), encoding="utf-8"
        )
    lock = root / "pixi.lock"
    if before is not None or commit:
        if before is not None:
            lock.write_text(before, encoding="utf-8")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-qm", "base")
        if before is not None:
            lock.unlink()
    if now is not None:
        lock.write_text(now, encoding="utf-8")
    return root


def _write_policy(root: Path, content: str | bytes) -> Path:
    """Write ``docs/governance/pin-policy.yaml`` as given, well-formed or not."""
    path = root / "docs" / "governance" / "pin-policy.yaml"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(content if isinstance(content, bytes) else content.encode("utf-8"))
    return path


def _journal(tmp_path: Path, moves: list[dict]) -> Path:
    path = tmp_path / "journal.json"
    path.write_text(json.dumps({"moves": moves}), encoding="utf-8")
    return path


def _arm_network_raises(mod, monkeypatch) -> None:
    def boom(*_a, **_k):
        raise RuntimeError("network forbidden in this test")

    monkeypatch.setattr(mod, "urlopen", boom)
    monkeypatch.setattr(mod, "_fetch_json", boom)
    monkeypatch.setattr(mod, "_fetch_pypi_latest", boom)
    monkeypatch.setattr(mod, "_fetch_npm_latest", boom)
    monkeypatch.setattr(mod, "_fetch_github_latest", boom)
    if mod.get_latest_github_release is not None:
        monkeypatch.setattr(mod, "get_latest_github_release", boom)


def _report(mod, root: Path, **kwargs) -> tuple[dict[str, dict], dict]:
    """Run ``generate`` as a dry run with ``--json``; return rows by name and the report."""
    buf = io.StringIO()
    with redirect_stdout(buf):
        mod.generate(root, as_json=True, dry_run=True, **kwargs)
    report = json.loads(buf.getvalue())
    return {row["name"]: row for row in report["members"]}, report


def _pins(mod, root: Path, **kwargs) -> dict:
    """``generate``'s returned pins by member name (a dry run; the summary is discarded)."""
    with redirect_stdout(io.StringIO()):
        pins, _deprecated, _json_report = mod.generate(root, dry_run=True, **kwargs)
    return {pin.name: pin for pin in pins}


def _summary(mod, root: Path, **kwargs) -> str:
    buf = io.StringIO()
    with redirect_stdout(buf):
        mod.generate(root, dry_run=True, **kwargs)
    return buf.getvalue()


def _line(summary: str, name: str) -> str:
    return next(ln for ln in summary.splitlines() if ln.strip().startswith(f"{name} "))


# --- the lock mode ------------------------------------------------------------


def test_lock_diff_moves_the_members_whose_locked_version_changed(
    load_module, tmp_path, monkeypatch
):
    """The live case of 2026-12-06: two members moved by a reviewed edit."""
    mod = load_module(SCRIPT)
    root = _root(
        tmp_path,
        before=_lock({"guild": [
            _conda("bmad-method", "6.12.2"),
            _conda("bmad-loop", "0.12.0"),
            _conda("bmad-module-skill-forge", "3.0.0", subdir="linux-64"),
        ]}),
        now=_lock({"guild": [
            _conda("bmad-method", "6.12.4"),
            _conda("bmad-loop", "0.12.0"),
            _conda("bmad-module-skill-forge", "12.0.0", subdir="linux-64"),
        ]}),
    )
    recipe = root / "recipes" / "bmad-suite" / "recipe.yaml"
    before_bytes = recipe.read_bytes()
    _arm_network_raises(mod, monkeypatch)

    rows, report = _report(mod, root, lock_diff="HEAD")

    assert rows["bmad-method"]["floor"] == "6.12.4"
    assert rows["bmad-method"]["moved_to"] == "6.12.4"
    assert rows["bmad-method"]["source"] == "lock-move"
    assert rows["bmad-module-skill-forge"]["floor"] == "12.0.0"
    assert rows["bmad-module-skill-forge"]["source"] == "lock-move"
    # The member that did not move keeps its suite floor.
    assert rows["bmad-loop"]["floor"] == "0.12.0"
    assert rows["bmad-loop"]["moved_to"] is None
    assert rows["bmad-loop"]["source"] == "suite-floor"
    assert all(row["fallback"] is False for row in rows.values())
    # Both lock readings are in the row, beside every key the journal mode has.
    assert set(rows["bmad-method"]) == JOURNAL_ROW_KEYS | {"locked", "locked_before"}
    assert rows["bmad-method"]["locked_before"] == "6.12.2"
    assert rows["bmad-method"]["locked"] == "6.12.4"
    # A dry run writes nothing.
    assert report["written"] is False
    assert recipe.read_bytes() == before_bytes


def test_lock_diff_reads_the_highest_version_any_environment_holds(
    load_module, tmp_path, monkeypatch
):
    mod = load_module(SCRIPT)
    root = _root(
        tmp_path,
        before=_lock({
            "a": [_conda("bmad-loop", "0.12.0"), _conda("bmad-method", "6.12.2"),
                  _conda("bmad-module-skill-forge", "3.0.0")],
            "b": [_conda("bmad-loop", "0.13.2")],
        }),
        now=_lock({
            # bmad-loop rose in one environment only, to a version another already held.
            "a": [_conda("bmad-loop", "0.13.2"), _conda("bmad-method", "6.12.2"),
                  _conda("bmad-module-skill-forge", "9.0.0")],
            "b": [_conda("bmad-loop", "0.13.2")],
            # bmad-method's newer build is on another platform of another environment.
            "c": {"win-64": [_conda("bmad-method", "6.12.4"),
                             _conda("bmad-module-skill-forge", "12.0.0")]},
        }),
    )
    _arm_network_raises(mod, monkeypatch)

    rows, _ = _report(mod, root, lock_diff="HEAD")

    assert rows["bmad-loop"]["locked_before"] == rows["bmad-loop"]["locked"] == "0.13.2"
    assert rows["bmad-loop"]["moved_to"] is None
    assert rows["bmad-loop"]["floor"] == "0.12.0"
    assert rows["bmad-method"]["moved_to"] == "6.12.4"
    assert rows["bmad-method"]["floor"] == "6.12.4"
    # 12.0.0 is higher than 9.0.0 as a version, though lower as a string.
    assert rows["bmad-module-skill-forge"]["locked"] == "12.0.0"
    assert rows["bmad-module-skill-forge"]["floor"] == "12.0.0"


def test_lock_diff_a_member_absent_from_either_lock_is_not_a_move(
    load_module, tmp_path, monkeypatch
):
    mod = load_module(SCRIPT)
    root = _root(
        tmp_path,
        # At the ref: no bmad-loop. Now: no bmad-module-skill-forge.
        before=_lock({"a": [_conda("bmad-method", "6.12.2"),
                            _conda("bmad-module-skill-forge", "12.0.0")]}),
        now=_lock({"a": [_conda("bmad-method", "6.12.2"), _conda("bmad-loop", "0.13.2")]}),
    )
    _arm_network_raises(mod, monkeypatch)

    rows, _ = _report(mod, root, lock_diff="HEAD")

    assert rows["bmad-loop"]["locked_before"] is None
    assert rows["bmad-loop"]["locked"] == "0.13.2"
    assert rows["bmad-loop"]["moved_to"] is None
    assert (rows["bmad-loop"]["floor"], rows["bmad-loop"]["source"]) == ("0.12.0", "suite-floor")
    forge = rows["bmad-module-skill-forge"]
    assert forge["locked_before"] == "12.0.0"
    assert forge["locked"] is None
    assert forge["moved_to"] is None
    assert (forge["floor"], forge["source"]) == ("3.0.0", "suite-floor")
    assert rows["bmad-method"]["moved_to"] is None


def test_lock_diff_never_lowers_a_floor_when_the_lock_goes_down(
    load_module, tmp_path, monkeypatch
):
    """The journal mode's rule, unchanged: a move never takes a floor below the suite's."""
    mod = load_module(SCRIPT)
    root = _root(
        tmp_path,
        before=_lock({"a": [_conda("bmad-method", "6.12.4")]}),
        now=_lock({"a": [_conda("bmad-method", "6.12.0")]}),
    )
    _arm_network_raises(mod, monkeypatch)

    rows, _ = _report(mod, root, lock_diff="HEAD")

    assert rows["bmad-method"]["moved_to"] == "6.12.0"
    assert rows["bmad-method"]["floor"] == "6.12.2"


def test_lock_diff_cli_writes_once_and_a_second_run_changes_nothing(
    load_module, tmp_path, monkeypatch, capsys
):
    mod = load_module(SCRIPT)
    root = _root(
        tmp_path,
        before=_lock({"a": [_conda("bmad-method", "6.12.2"),
                            _conda("bmad-module-skill-forge", "3.0.0")]}),
        now=_lock({"a": [_conda("bmad-method", "6.12.4"),
                         _conda("bmad-module-skill-forge", "12.0.0")]}),
    )
    recipe = root / "recipes" / "bmad-suite" / "recipe.yaml"
    _arm_network_raises(mod, monkeypatch)
    monkeypatch.setattr(mod, "_calver_stamp", lambda when=None: "2026.12.6")
    monkeypatch.setattr(
        sys, "argv", [SCRIPT, "--repo-root", str(root), "--lock-diff", "HEAD"]
    )

    mod.main()
    first_out = capsys.readouterr().out
    written = recipe.read_text(encoding="utf-8")
    assert yaml.safe_load(written)["requirements"]["run"] == [
        "bmad-method >=6.12.4",
        "bmad-loop >=0.12.0",
        "bmad-module-skill-forge >=12.0.0",
    ]
    assert 'version: "2026.12.6"' in written
    assert "[lock-move] *" in _line(first_out, "bmad-method")
    assert "[suite-floor]" in _line(first_out, "bmad-loop")
    assert not _line(first_out, "bmad-loop").endswith("*")

    mod.main()
    second_out = capsys.readouterr().out
    assert recipe.read_text(encoding="utf-8") == written
    assert "No changes." in second_out


@pytest.mark.parametrize("extra", (["--offline"], ["--journal", "JOURNAL"]))
def test_lock_diff_refuses_a_journal_or_the_offline_switch(
    load_module, tmp_path, monkeypatch, extra
):
    mod = load_module(SCRIPT)
    root = _root(
        tmp_path,
        before=_lock({"a": [_conda("bmad-method", "6.12.2")]}),
        now=_lock({"a": [_conda("bmad-method", "6.12.4")]}),
    )
    journal = tmp_path / "journal.json"
    journal.write_text(json.dumps({"moves": []}), encoding="utf-8")
    recipe = root / "recipes" / "bmad-suite" / "recipe.yaml"
    before_bytes = recipe.read_bytes()
    argv = [str(journal) if a == "JOURNAL" else a for a in extra]
    monkeypatch.setattr(
        sys, "argv", [SCRIPT, "--repo-root", str(root), "--lock-diff", "HEAD", *argv]
    )

    with pytest.raises(SystemExit) as refused:
        mod.main()

    # A message of the script's own that names both switches, not argparse's exit 2.
    message = str(refused.value.code)
    assert "--lock-diff" in message
    assert extra[0] in message
    assert recipe.read_bytes() == before_bytes


def test_lock_diff_names_a_ref_that_is_not_a_commit(load_module, tmp_path, monkeypatch):
    mod = load_module(SCRIPT)
    root = _root(
        tmp_path,
        before=_lock({"a": [_conda("bmad-method", "6.12.2")]}),
        now=_lock({"a": [_conda("bmad-method", "6.12.4")]}),
    )
    _arm_network_raises(mod, monkeypatch)

    with pytest.raises(SystemExit) as refused:
        mod.generate(root, lock_diff="no-such-ref", dry_run=True)

    assert "no-such-ref" in str(refused.value.code)


def test_lock_diff_refuses_a_ref_that_holds_no_lock(load_module, tmp_path, monkeypatch):
    mod = load_module(SCRIPT)
    root = _root(tmp_path, commit=True, now=_lock({"a": [_conda("bmad-method", "6.12.4")]}))
    _arm_network_raises(mod, monkeypatch)

    with pytest.raises(SystemExit) as refused:
        mod.generate(root, lock_diff="HEAD", dry_run=True)

    assert "pixi.lock" in str(refused.value.code)


def test_lock_diff_refuses_a_tree_with_no_lock(load_module, tmp_path, monkeypatch):
    mod = load_module(SCRIPT)
    root = _root(tmp_path, before=_lock({"a": [_conda("bmad-method", "6.12.2")]}), now=None)
    _arm_network_raises(mod, monkeypatch)

    with pytest.raises(SystemExit) as refused:
        mod.generate(root, lock_diff="HEAD", dry_run=True)

    assert "pixi.lock" in str(refused.value.code)


def test_locked_versions_reads_conda_file_names_and_nothing_else(load_module):
    mod = load_module(SCRIPT)
    text = _lock({
        "a": [
            # A longer name that starts with a member's name is another package.
            _conda("bmad-method-test-architecture-enterprise", "1.27.2", build="hc364b38_0"),
            _conda("bmad-method", "6.12.4", build="h98f672e_1"),
            _conda("bmad-loop", "0.12.0", build="py311_0", ext=".tar.bz2"),
            # Entries of another kind, each named as a conda archive would be:
            # only the ``conda:`` key is read.
            {"conda_source": f"{CHANNEL}/noarch/bmad-loop-9.9.9-py_0.conda"},
            {"pypi": f"{CHANNEL}/noarch/bmad-loop-9.9.9-py_0.tar.bz2"},
            _conda("unrelated", "1.0"),
        ],
        "b": {"osx-arm64": [_conda("bmad-loop", "0.1.0.dev0")]},
    })
    names = {
        "bmad-method", "bmad-method-test-architecture-enterprise",
        "bmad-loop", "bmad-builder",
    }

    assert mod._locked_versions(text, names) == {
        "bmad-method": "6.12.4",
        "bmad-method-test-architecture-enterprise": "1.27.2",
        "bmad-loop": "0.12.0",
    }


@pytest.mark.parametrize(
    "lock",
    (
        {"environments": [{"packages": {"linux-64": []}}]},
        {"environments": {"a": [{"packages": {"linux-64": []}}]}},
        {"environments": {"a": {"packages": [{"conda": "x"}]}}},
        {"environments": {"a": {"packages": {"linux-64": {"conda": "x"}}}}},
    ),
    ids=("environments-a-list", "an-environment-a-list", "packages-a-list", "entries-a-mapping"),
)
def test_locked_versions_exits_on_a_lock_of_the_wrong_shape(load_module, lock):
    """The script's own message and exit, as for a lock that is not a mapping."""
    mod = load_module(SCRIPT)

    with pytest.raises(SystemExit) as refused:
        mod._locked_versions(
            yaml.safe_dump({"version": 7, **lock}), {"bmad-method"}, origin="pixi.lock at HEAD"
        )

    assert "pixi.lock at HEAD" in str(refused.value.code)


@pytest.mark.parametrize(
    "lock",
    (
        {},
        {"environments": None},
        {"environments": {"a": None}},
        {"environments": {"a": {"packages": None}}},
        {"environments": {"a": {"packages": {"linux-64": None}}}},
    ),
    ids=("no-environments", "null-environments", "null-environment", "null-packages", "null-entries"),
)
def test_locked_versions_reads_an_empty_lock_as_holding_nothing(load_module, lock):
    """A guard, green before and after: an absent or null level is empty, not an error."""
    mod = load_module(SCRIPT)

    assert mod._locked_versions(yaml.safe_dump({"version": 7, **lock}), {"bmad-method"}) == {}


@pytest.mark.parametrize("above", ("another-lock", "no-lock"))
def test_lock_diff_reads_the_ref_s_lock_beside_the_repo_root_not_the_git_toplevel(
    load_module, tmp_path, monkeypatch, above
):
    """``--repo-root`` may sit below the git toplevel, which has a lock of its own or none."""
    mod = load_module(SCRIPT)
    root = _root(tmp_path, now=_lock({"a": [_conda("bmad-method", "6.12.2")]}))
    assert root.parent == tmp_path
    if above == "another-lock":
        (tmp_path / "pixi.lock").write_text(
            _lock({"a": [_conda("bmad-method", "9.9.9")]}), encoding="utf-8"
        )
    _git(tmp_path, "init", "-q", "-b", "main")
    _git(tmp_path, "add", "-A")
    _git(tmp_path, "commit", "-qm", "base")
    (root / "pixi.lock").write_text(
        _lock({"a": [_conda("bmad-method", "6.12.4")]}), encoding="utf-8"
    )
    _arm_network_raises(mod, monkeypatch)

    rows, _ = _report(mod, root, lock_diff="HEAD")

    method = rows["bmad-method"]
    assert method["locked_before"] == "6.12.2"
    assert (method["moved_to"], method["floor"]) == ("6.12.4", "6.12.4")


# --- a held member is never floored past the lock, in any mode ----------------------

# The reviewer's probe: the suite floor and the lock both at 6.12.4, the cap <7,
# and recipes/bmad-method already at 7.2.0.
METHOD_FLOORED_AT_6_12_4 = SUITE_RECIPE.replace("bmad-method >=6.12.2", "bmad-method >=6.12.4")
ONLY_FORGE_HELD = [{"package": "bmad-module-skill-forge", "hold": "cap", "cap": "<13"}]


def test_lock_diff_never_floors_a_held_member_past_the_lock(load_module, tmp_path, monkeypatch):
    mod = load_module(SCRIPT)
    lock = _lock({"a": [_conda("bmad-method", "6.12.4"), _conda("bmad-loop", "0.12.0")]})
    root = _root(
        tmp_path,
        holds=POLICY_CAPS,
        suite=METHOD_FLOORED_AT_6_12_4,
        versions={"bmad-method": "7.2.0"},
        before=lock,
        now=lock,
    )
    _arm_network_raises(mod, monkeypatch)

    rows, _ = _report(mod, root, lock_diff="HEAD")

    method = rows["bmad-method"]
    assert method["floor"] == "6.12.4"  # not the member recipe's 7.2.0
    assert method["source"] == "held"
    assert method["moved_to"] is None
    assert set(method) == JOURNAL_ROW_KEYS | {"locked", "locked_before"}
    assert _pins(mod, root, lock_diff="HEAD")["bmad-method"].upstream is None
    out = _summary(mod, root, lock_diff="HEAD")
    assert _line(out, "bmad-method").endswith("[held]")
    assert "held by docs/governance/pin-policy.yaml" in out


@pytest.mark.parametrize(
    ("suite_floor", "locked", "floor"),
    (("6.12.4", "6.12.4", "6.12.4"), ("6.12.4", "6.12.2", "6.12.4"), ("6.12.2", "6.12.4", "6.12.4")),
    ids=("floor-at-the-lock", "floor-above-the-lock", "lock-above-the-floor"),
)
def test_journal_never_floors_a_held_member_past_the_lock(
    load_module, tmp_path, monkeypatch, suite_floor, locked, floor
):
    """A member recipe above the suite floor, and a journal that does not name the member."""
    mod = load_module(SCRIPT)
    root = _root(
        tmp_path,
        holds=POLICY_CAPS,
        suite=SUITE_RECIPE.replace("bmad-method >=6.12.2", f"bmad-method >={suite_floor}"),
        versions={"bmad-method": "7.2.0"},
        now=_lock({"a": [_conda("bmad-method", locked)]}),
    )
    _arm_network_raises(mod, monkeypatch)

    rows, report = _report(mod, root, journal=_journal(tmp_path, []))

    method = rows["bmad-method"]
    assert method["floor"] == floor  # the higher of the suite floor and the lock, not 7.2.0
    assert method["source"] == "held"
    # The report the estate reconcile journals keeps its keys.
    assert set(report) == {"version_before", "version", "written", "members"}
    assert all(set(row) == JOURNAL_ROW_KEYS for row in rows.values())


def test_journal_never_follows_a_move_of_a_held_member_past_the_lock(
    load_module, tmp_path, monkeypatch
):
    mod = load_module(SCRIPT)
    root = _root(
        tmp_path,
        holds=POLICY_CAPS,
        suite=METHOD_FLOORED_AT_6_12_4,
        now=_lock({"a": [_conda("bmad-method", "6.12.4")]}),
    )
    journal = _journal(tmp_path, [{"package": "bmad-method", "from": "6.12.4", "to": "7.2.0"}])
    _arm_network_raises(mod, monkeypatch)

    rows, _ = _report(mod, root, journal=journal)

    method = rows["bmad-method"]
    assert method["floor"] == "6.12.4"  # the lock still holds 6.12.4
    assert (method["source"], method["moved_to"]) == ("held", "7.2.0")
    assert set(method) == JOURNAL_ROW_KEYS
    out = _summary(mod, root, journal=journal)
    assert _line(out, "bmad-method").endswith("[held]")
    assert "held by docs/governance/pin-policy.yaml" in out


@pytest.mark.parametrize("mode", ("journal", "lock-diff"))
def test_an_unheld_member_in_the_same_shape_still_follows_the_batch_rule(
    load_module, tmp_path, monkeypatch, mode
):
    """A guard, green before and after: the hold is the only thing the rule reads."""
    mod = load_module(SCRIPT)
    lock = _lock({"a": [_conda("bmad-method", "6.12.4"), _conda("bmad-loop", "0.12.0")]})
    root = _root(
        tmp_path,
        holds=ONLY_FORGE_HELD,
        suite=METHOD_FLOORED_AT_6_12_4,
        versions={"bmad-method": "7.2.0"},
        before=lock,
        now=lock,
    )
    _arm_network_raises(mod, monkeypatch)
    moves = [{"package": "bmad-loop", "from": "0.12.0", "to": "0.14.0"}]
    kwargs = {"journal": _journal(tmp_path, moves)} if mode == "journal" else {"lock_diff": "HEAD"}

    rows, _ = _report(mod, root, **kwargs)

    # The member recipe is above the suite floor: _batch_floor takes it, lock or no lock.
    assert (rows["bmad-method"]["floor"], rows["bmad-method"]["source"]) == ("7.2.0", "member-recipe")
    if mode == "journal":
        # A journal move past the lock is followed too.
        assert (rows["bmad-loop"]["floor"], rows["bmad-loop"]["source"]) == ("0.14.0", "batch-move")
    assert "held by" not in _summary(mod, root, **kwargs)


@pytest.mark.parametrize("lock", ("absent-member", "no-lock-file"))
@pytest.mark.parametrize("moved", (False, True), ids=("recipe-above", "journal-move"))
def test_journal_holds_a_held_member_the_lock_does_not_hold_at_its_suite_floor(
    load_module, tmp_path, monkeypatch, lock, moved
):
    """With no locked version the suite floor alone is the ceiling, as in the upstream mode."""
    mod = load_module(SCRIPT)
    now = _lock({"a": [_conda("bmad-loop", "0.12.0")]}) if lock == "absent-member" else None
    root = _root(
        tmp_path,
        holds=POLICY_CAPS,
        suite=METHOD_FLOORED_AT_6_12_4,
        versions={} if moved else {"bmad-method": "7.2.0"},
        now=now,
    )
    moves = [{"package": "bmad-method", "from": "6.12.4", "to": "7.2.0"}] if moved else []
    _arm_network_raises(mod, monkeypatch)

    rows, _ = _report(mod, root, journal=_journal(tmp_path, moves))

    method = rows["bmad-method"]
    assert method["floor"] == "6.12.4"  # its suite floor, not 7.2.0
    assert method["source"] == "held"
    assert set(method) == JOURNAL_ROW_KEYS


def test_lock_diff_holds_a_held_member_the_lock_does_not_hold_at_its_suite_floor(
    load_module, tmp_path, monkeypatch
):
    mod = load_module(SCRIPT)
    lock = _lock({"a": [_conda("bmad-loop", "0.12.0")]})
    root = _root(
        tmp_path,
        holds=POLICY_CAPS,
        suite=METHOD_FLOORED_AT_6_12_4,
        versions={"bmad-method": "7.2.0"},
        before=lock,
        now=lock,
    )
    _arm_network_raises(mod, monkeypatch)

    rows, _ = _report(mod, root, lock_diff="HEAD")

    method = rows["bmad-method"]
    assert method["floor"] == "6.12.4"  # its suite floor, not the member recipe's 7.2.0
    assert method["source"] == "held"
    assert (method["locked"], method["locked_before"]) == (None, None)


def test_a_held_member_with_no_suite_floor_and_no_locked_version_follows_the_mode(
    load_module, tmp_path, monkeypatch
):
    """A guard, green before and after: there is nothing to hold it at.

    The move stays under the policy's cap (Story 100.15 refuses a floor the cap
    excludes; ``test_bmad_suite_metapackage_cap.py`` pins that refusal).
    """
    mod = load_module(SCRIPT)
    root = _root(
        tmp_path,
        holds=POLICY_CAPS,
        suite=SUITE_RECIPE.replace("    - bmad-method >=6.12.2\n", ""),  # new to the suite
        now=_lock({"a": [_conda("bmad-loop", "0.12.0")]}),
    )
    journal = _journal(tmp_path, [{"package": "bmad-method", "from": "6.12.1", "to": "6.13.0"}])
    _arm_network_raises(mod, monkeypatch)

    rows, _ = _report(mod, root, journal=journal)

    method = rows["bmad-method"]
    assert method["floor_before"] is None
    assert (method["floor"], method["source"]) == ("6.13.0", "batch-move")


def test_lock_diff_a_held_member_that_moved_in_the_lock_still_reads_lock_move(
    load_module, tmp_path, monkeypatch
):
    """A guard, green before and after: the live case. The rule renames a row only when it lowers it."""
    mod = load_module(SCRIPT)
    root = _root(
        tmp_path,
        holds=POLICY_CAPS,
        before=_lock({"a": [_conda("bmad-method", "6.12.2")]}),
        now=_lock({"a": [_conda("bmad-method", "6.12.4")]}),
    )
    _arm_network_raises(mod, monkeypatch)

    rows, _ = _report(mod, root, lock_diff="HEAD")

    assert (rows["bmad-method"]["floor"], rows["bmad-method"]["source"]) == ("6.12.4", "lock-move")
    assert "held by" not in _summary(mod, root, lock_diff="HEAD")


# --- the pin policy and the lock are read fail-closed -------------------------------

BAD_POLICIES = {
    "holds-a-mapping": "version: 1\nholds:\n  bmad-method:\n    hold: cap\n    cap: <7\n",
    "holds-a-string": "version: 1\nholds: bmad-method\n",
    "holds-a-number": "version: 1\nholds: 7\n",
    "a-row-a-string": "version: 1\nholds:\n- bmad-method\n",
    "a-row-without-a-package": "version: 1\nholds:\n- hold: cap\n  cap: <7\n",
    "a-row-with-a-null-package": "version: 1\nholds:\n- package:\n  hold: cap\n",
    "a-row-with-a-blank-package": "version: 1\nholds:\n- package: '  '\n  hold: cap\n",
    "a-row-with-a-number-for-a-package": "version: 1\nholds:\n- package: 7\n  hold: cap\n",
    "the-document-a-list": "- package: bmad-method\n  hold: cap\n",
    "an-empty-file": "",
}
NOT_UTF8 = "é".encode("latin-1")  # one byte, 0xE9: not valid UTF-8 on its own


@pytest.mark.parametrize("policy", BAD_POLICIES.values(), ids=BAD_POLICIES.keys())
def test_held_packages_exits_on_a_policy_of_the_wrong_shape(load_module, tmp_path, policy):
    """Each of these read as "nothing is held"."""
    mod = load_module(SCRIPT)
    root = _root(tmp_path, now=None)
    _write_policy(root, policy)

    with pytest.raises(SystemExit) as refused:
        mod._held_packages(root)

    assert "pin-policy.yaml" in str(refused.value.code)


@pytest.mark.parametrize("unreadable", ("not-utf-8", "a-directory"))
def test_held_packages_exits_on_a_policy_it_cannot_read(load_module, tmp_path, unreadable):
    mod = load_module(SCRIPT)
    root = _root(tmp_path, now=None)
    if unreadable == "not-utf-8":
        _write_policy(root, b"holds:\n- package: bmad-m" + NOT_UTF8 + b"thod\n  hold: cap\n")
    else:
        (root / "docs" / "governance" / "pin-policy.yaml").mkdir(parents=True)

    with pytest.raises(SystemExit) as refused:
        mod._held_packages(root)

    assert "pin-policy.yaml" in str(refused.value.code)


@pytest.mark.parametrize(
    "policy",
    (None, "version: 1\n", "version: 1\nholds:\n", "version: 1\nholds: []\n"),
    ids=("no-file", "no-holds-key", "null-holds", "empty-holds"),
)
def test_held_packages_reads_an_absent_policy_or_one_with_no_rows_as_holding_nothing(
    load_module, tmp_path, policy
):
    """A guard, green before and after: only a present file that is unreadable or misshapen stops the run."""
    mod = load_module(SCRIPT)
    root = _root(tmp_path, now=None)
    if policy is not None:
        _write_policy(root, policy)

    assert mod._held_packages(root) == set()


@pytest.mark.parametrize("mode", ("journal", "lock-diff", "upstream"))
def test_a_policy_of_the_wrong_shape_stops_every_mode(load_module, tmp_path, monkeypatch, mode):
    """The reviewer's probe: ``holds`` as a mapping held nothing, and the journal mode
    followed a move of bmad-method to 7.2.0 as ``batch-move``."""
    mod = load_module(SCRIPT)
    lock = _lock({"a": [_conda("bmad-method", "6.12.4")]})
    root = _root(tmp_path, suite=METHOD_FLOORED_AT_6_12_4, before=lock, now=lock)
    _write_policy(root, BAD_POLICIES["holds-a-mapping"])
    recipe = root / "recipes" / "bmad-suite" / "recipe.yaml"
    before_bytes = recipe.read_bytes()
    _upstream_fakes(mod, monkeypatch)
    moves = [{"package": "bmad-method", "from": "6.12.4", "to": "7.2.0"}]
    kwargs = {
        "journal": {"journal": _journal(tmp_path, moves)},
        "lock-diff": {"lock_diff": "HEAD"},
        "upstream": {},
    }[mode]

    with pytest.raises(SystemExit) as refused, redirect_stdout(io.StringIO()):
        mod.generate(root, **kwargs)  # not a dry run: nothing may be written either

    assert "pin-policy.yaml" in str(refused.value.code)
    assert recipe.read_bytes() == before_bytes


@pytest.mark.parametrize("where", ("in-the-tree", "at-the-ref"))
def test_a_lock_that_is_not_utf8_is_the_script_s_own_exit(load_module, tmp_path, monkeypatch, where):
    mod = load_module(SCRIPT)
    good = _lock({"a": [_conda("bmad-method", "6.12.4")]})
    bad = good.encode("utf-8") + b"# " + NOT_UTF8 + b"\n"
    root = _root(tmp_path, holds=POLICY_CAPS, now=None)
    lock = root / "pixi.lock"
    if where == "at-the-ref":
        lock.write_bytes(bad)
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-qm", "base")
        lock.write_text(good, encoding="utf-8")
        kwargs = {"lock_diff": "HEAD"}
    else:
        lock.write_bytes(bad)
        kwargs = {"offline": True}
    _arm_network_raises(mod, monkeypatch)

    with pytest.raises(SystemExit) as refused, redirect_stdout(io.StringIO()):
        mod.generate(root, dry_run=True, **kwargs)

    assert "pixi.lock" in str(refused.value.code)


# --- the upstream mode and a held member ----------------------------------------


def _upstream_fakes(mod, monkeypatch) -> list[str]:
    """Registries that answer with a release above every cap; returns the names asked for."""
    asked: list[str] = []

    def npm(package):
        asked.append(package)
        return {"bmad-method": "7.2.0", "bmad-module-skill-forge": "13.1.0"}.get(package)

    def github(owner_repo):
        asked.append(owner_repo)
        return {"org/bmad-loop": "0.13.2"}.get(owner_repo)

    monkeypatch.setattr(mod, "_fetch_npm_latest", npm)
    monkeypatch.setattr(mod, "_fetch_github_latest", github)
    monkeypatch.setattr(mod, "_fetch_pypi_latest", lambda _p: None)
    return asked


def test_upstream_never_raises_a_held_member_past_the_lock(load_module, tmp_path, monkeypatch):
    mod = load_module(SCRIPT)
    root = _root(
        tmp_path,
        holds=POLICY_CAPS,
        now=_lock({"a": [
            _conda("bmad-method", "6.12.4"),
            _conda("bmad-loop", "0.12.0"),
            _conda("bmad-module-skill-forge", "12.0.0"),
        ]}),
    )
    asked = _upstream_fakes(mod, monkeypatch)

    rows, _ = _report(mod, root)

    method = rows["bmad-method"]
    assert method["floor"] == "6.12.4"  # the lock's version, not npm's 7.2.0
    assert method["source"] == "held"
    assert method["held"] is True
    assert method["locked"] == "6.12.4"
    assert method["fallback"] is False
    forge = rows["bmad-module-skill-forge"]
    assert (forge["floor"], forge["source"], forge["held"]) == ("12.0.0", "held", True)
    # A member the policy does not hold still takes its upstream release.
    loop = rows["bmad-loop"]
    assert (loop["floor"], loop["source"], loop["held"]) == ("0.13.2", "github", False)
    assert loop["locked"] == "0.12.0"
    # No registry is asked about a held member.
    assert asked == ["org/bmad-loop"]
    assert set(method) == JOURNAL_ROW_KEYS | {"held", "locked"}


def test_upstream_held_member_keeps_a_suite_floor_above_the_lock(
    load_module, tmp_path, monkeypatch
):
    mod = load_module(SCRIPT)
    root = _root(
        tmp_path,
        holds=POLICY_CAPS,
        suite=SUITE_RECIPE.replace("bmad-method >=6.12.2", "bmad-method >=6.12.4"),
        now=_lock({"a": [_conda("bmad-method", "6.12.2")]}),
    )
    _upstream_fakes(mod, monkeypatch)

    rows, _ = _report(mod, root)

    assert rows["bmad-method"]["floor"] == "6.12.4"
    assert rows["bmad-method"]["locked"] == "6.12.2"
    assert rows["bmad-method"]["source"] == "held"


@pytest.mark.parametrize("lock", ("absent-member", "no-lock-file"))
def test_upstream_held_member_missing_from_the_lock_keeps_its_suite_floor(
    load_module, tmp_path, monkeypatch, lock
):
    mod = load_module(SCRIPT)
    now = _lock({"a": [_conda("bmad-loop", "0.12.0")]}) if lock == "absent-member" else None
    root = _root(tmp_path, holds=POLICY_CAPS, now=now)
    _upstream_fakes(mod, monkeypatch)

    rows, _ = _report(mod, root)

    method = rows["bmad-method"]
    assert method["floor"] == "6.12.2"  # the suite floor, not npm's 7.2.0
    assert (method["source"], method["held"]) == ("held", True)
    assert method["locked"] is None


@pytest.mark.parametrize(
    "row",
    (
        {"hold": "cap", "cap": "<7"},
        {"hold": "never-move"},
        {"hold": "exact", "exact": "6.12.4.*"},
        {"hold": "channel", "channel": "conda-forge"},
    ),
    ids=lambda row: row["hold"],
)
def test_upstream_any_hold_row_holds_the_member(load_module, tmp_path, monkeypatch, row):
    mod = load_module(SCRIPT)
    root = _root(
        tmp_path,
        holds=[{"package": "bmad-method", "features": "*", **row}],
        now=_lock({"a": [_conda("bmad-method", "6.12.4")]}),
    )
    _upstream_fakes(mod, monkeypatch)

    rows, _ = _report(mod, root)

    assert rows["bmad-method"]["floor"] == "6.12.4"
    assert rows["bmad-method"]["held"] is True
    # The unheld member beside it is still raised.
    forge = rows["bmad-module-skill-forge"]
    assert (forge["floor"], forge["held"]) == ("13.1.0", False)


def test_upstream_offline_keeps_a_held_member_at_the_lock(load_module, tmp_path, monkeypatch):
    """``--offline`` is the upstream mode without the network: a hold counts there too."""
    mod = load_module(SCRIPT)
    root = _root(
        tmp_path, holds=POLICY_CAPS, now=_lock({"a": [_conda("bmad-method", "6.12.4")]})
    )
    _arm_network_raises(mod, monkeypatch)

    rows, _ = _report(mod, root, offline=True)

    assert (rows["bmad-method"]["floor"], rows["bmad-method"]["source"]) == ("6.12.4", "held")
    assert (rows["bmad-loop"]["floor"], rows["bmad-loop"]["source"]) == ("0.12.0", "offline")


def test_upstream_summary_marks_a_held_member(load_module, tmp_path, monkeypatch):
    mod = load_module(SCRIPT)
    root = _root(
        tmp_path,
        holds=POLICY_CAPS,
        now=_lock({"a": [_conda("bmad-method", "6.12.4"), _conda("bmad-loop", "0.12.0")]}),
    )
    _upstream_fakes(mod, monkeypatch)

    out = _summary(mod, root)

    assert "[held]" in _line(out, "bmad-method")
    assert "6.12.4" in _line(out, "bmad-method")
    assert "7.2.0" not in out
    assert "[github]" in _line(out, "bmad-loop")
    assert "docs/governance/pin-policy.yaml" in out


def test_upstream_without_a_pin_policy_holds_nothing(load_module, tmp_path, monkeypatch):
    mod = load_module(SCRIPT)
    root = _root(tmp_path, now=_lock({"a": [_conda("bmad-method", "6.12.4")]}))
    _upstream_fakes(mod, monkeypatch)

    rows, _ = _report(mod, root)

    method = rows["bmad-method"]
    assert (method["floor"], method["source"], method["held"]) == ("7.2.0", "npm", False)
    assert method["locked"] == "6.12.4"


# --- the upstream mode never lowers a floor -----------------------------------------

# The live floor of 2026-12-06: bmad-loop is floored at 0.13.2, its member recipe builds 0.12.0.
LOOP_FLOORED_AT_0_13_2 = SUITE_RECIPE.replace("bmad-loop >=0.12.0", "bmad-loop >=0.13.2")


def test_upstream_offline_keeps_a_suite_floor_above_the_member_recipe(
    load_module, tmp_path, monkeypatch
):
    """The dry run that showed it: ``--offline`` offered ``bmad-loop 0.13.2 -> 0.12.0``."""
    mod = load_module(SCRIPT)
    root = _root(tmp_path, now=None, suite=LOOP_FLOORED_AT_0_13_2)
    _arm_network_raises(mod, monkeypatch)

    rows, report = _report(mod, root, offline=True)

    loop = rows["bmad-loop"]
    assert loop["floor"] == "0.13.2"  # the suite floor, not the member recipe's 0.12.0
    assert (loop["source"], loop["fallback"], loop["held"]) == ("suite-floor", False, False)
    # The other two member recipes are below their suite floors as well.
    assert rows["bmad-method"]["floor"] == "6.12.2"
    assert rows["bmad-module-skill-forge"]["floor"] == "3.0.0"
    # No floor moved, so the metapackage version does not either.
    assert report["version"] == report["version_before"]
    assert _pins(mod, root, offline=True)["bmad-loop"].upstream is None
    assert _line(_summary(mod, root, offline=True), "bmad-loop").endswith("[suite-floor]")


@pytest.mark.parametrize(
    ("answer", "fallback"),
    (("0.13.0", False), ("0.11.0", False), (None, True)),
    ids=("below-the-suite-floor", "below-the-member-recipe", "no-answer"),
)
def test_upstream_keeps_a_suite_floor_above_the_registry_answer(
    load_module, tmp_path, monkeypatch, answer, fallback
):
    mod = load_module(SCRIPT)
    root = _root(tmp_path, now=None, suite=LOOP_FLOORED_AT_0_13_2)
    _upstream_fakes(mod, monkeypatch)
    monkeypatch.setattr(mod, "_fetch_github_latest", lambda _owner_repo: answer)

    rows, _ = _report(mod, root)

    loop = rows["bmad-loop"]
    assert loop["floor"] == "0.13.2"
    assert loop["source"] == "suite-floor"
    assert loop["fallback"] is fallback  # still says whether the registry answered
    assert _pins(mod, root)["bmad-loop"].upstream is None
    # A member whose release is above its suite floor is raised as before.
    assert (rows["bmad-method"]["floor"], rows["bmad-method"]["source"]) == ("7.2.0", "npm")


@pytest.mark.parametrize("answer", ("0.14.0", "0.13.2"), ids=("above", "equal"))
def test_upstream_still_takes_a_release_at_or_above_the_suite_floor(
    load_module, tmp_path, monkeypatch, answer
):
    """A guard, green before and after: the rule only stops a floor going down."""
    mod = load_module(SCRIPT)
    root = _root(tmp_path, now=None, suite=LOOP_FLOORED_AT_0_13_2)
    _upstream_fakes(mod, monkeypatch)
    monkeypatch.setattr(mod, "_fetch_github_latest", lambda _owner_repo: answer)

    rows, _ = _report(mod, root)

    loop = rows["bmad-loop"]
    assert (loop["floor"], loop["source"], loop["fallback"]) == (answer, "github", False)
    assert _pins(mod, root)["bmad-loop"].upstream == answer


# --- the journal mode below the lock is as it was -----------------------------------


def test_journal_mode_takes_a_held_member_s_move_below_the_lock_and_keeps_its_keys(
    load_module, tmp_path, monkeypatch
):
    """A guard, green before and after Story 100.13: in batch mode a held member
    takes a journal move that stays within the lock (6.12.3 here, under the
    lock's 6.12.4) under the journal's own label, and the report keeps its keys."""
    mod = load_module(SCRIPT)
    root = _root(
        tmp_path, holds=POLICY_CAPS, now=_lock({"a": [_conda("bmad-method", "6.12.4")]})
    )
    journal = _journal(tmp_path, [{"package": "bmad-method", "from": "6.12.2", "to": "6.12.3"}])
    _arm_network_raises(mod, monkeypatch)

    rows, report = _report(mod, root, journal=journal)

    assert set(report) == {"version_before", "version", "written", "members"}
    assert all(set(row) == JOURNAL_ROW_KEYS for row in rows.values())
    assert (rows["bmad-method"]["floor"], rows["bmad-method"]["source"]) == ("6.12.3", "batch-move")
    assert rows["bmad-module-skill-forge"]["source"] == "suite-floor"
