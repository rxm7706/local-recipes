"""Story 211.10 (STEWRD-CAP-217, STEWRD-REQ-90): checkout-portability-check refuses a tracked path
whose part holds a colon, exits 0 when none remain, and exits 2 when git's index cannot be read.

The check is standard library only. The switch ``pyforge.steward.gate.checkout_portability_check``
is read from origin/main. Flag-gate reads this file as text for the two-state helper.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

pytest.importorskip("openfeature")
from pyforge.testing_kit.flags import flag_states

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "checkout_portability_check.py"
_FLAG = "pyforge.steward.gate.checkout_portability_check"
_GATE = "checkout_portability_check"

OLD_NAMES = (
    "spec-feature-flag-governance:FTFLAG-CAP-5.yaml",
    "spec-feature-flag-governance:FTFLAG-CAP-7.yaml",
    "spec-foundry-capability-ledger:CAPBLT-CAP-1.yaml",
    "spec-foundry-capability-ledger:CAPBLT-CAP-2.yaml",
    "spec-foundry-regenerate-not-fold:REGEN-CAP-1.yaml",
    "spec-pyforge-core:CORE-CAP-15.yaml",
    "spec-pyforge-doctor:DOCTOR-CAP-102.yaml",
    "spec-pyforge-doctor:DOCTOR-CAP-29.yaml",
    "spec-pyforge-unifying-strategy:UNIFY-CAP-15.yaml",
    "spec-pyforge-unifying-strategy:UNIFY-CAP-16.yaml",
    "spec-pyforge-unifying-strategy:UNIFY-CAP-18.yaml",
    "spec-pyforge-unifying-strategy:UNIFY-CAP-3.yaml",
    "spec-pyforge-unifying-strategy:UNIFY-CAP-4.yaml",
    "spec-pyforge-unifying-strategy:UNIFY-CAP-5.yaml",
    "spec-pyforge-unifying-strategy:UNIFY-CAP-6.yaml",
    "spec-pyforge-unifying-strategy:UNIFY-CAP-8.yaml",
    "spec-python-foundry-cutover:CUTOVR-CAP-8.yaml",
    "spec-python-foundry-cutover:CUTOVR-CAP-9.yaml",
)
ORACLE_MAP = Path(
    "_bmad-output",
    "program-pyforge",
    "tickets",
    "initiative-pyforge-steward",
    "pyforge-steward",
    "oracle-map",
)


def _git(repo: Path, *args: str) -> str:
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    return subprocess.run(
        ["git", *args],
        cwd=repo,
        capture_output=True,
        text=True,
        check=True,
        env=env,
    ).stdout


def _run_check(cwd: Path) -> subprocess.CompletedProcess[str]:
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    return subprocess.run(
        [sys.executable, str(SCRIPT)],
        cwd=cwd,
        capture_output=True,
        text=True,
        check=False,
        env=env,
    )


def _seed_flags(repo: Path, variant: str) -> None:
    flags = repo / "src" / "platform" / "config" / "flags.json"
    flags.parent.mkdir(parents=True, exist_ok=True)
    flags.write_text(
        json.dumps(
            {
                "flags": {
                    "pyforge.steward.gate_flags": {
                        "state": "ENABLED",
                        "variants": {"on": True, "off": False},
                        "defaultVariant": "on",
                    },
                    _FLAG: {
                        "state": "ENABLED",
                        "variants": {"on": True, "off": False},
                        "defaultVariant": variant,
                    },
                }
            }
        ),
        encoding="utf-8",
    )
    overlays = repo / "src" / "platform" / "config" / "flag-overlays.json"
    overlays.write_text(
        json.dumps({"dev": {_FLAG: variant}, "staging": {_FLAG: variant}, "production": {_FLAG: variant}}),
        encoding="utf-8",
    )
    registry = repo / "scripts" / "gate_flags.toml"
    registry.parent.mkdir(parents=True, exist_ok=True)
    registry.write_text(
        "[[gate]]\n"
        f'name = "{_GATE}"\n'
        f'key = "{_FLAG}"\n'
        "protected = false\n",
        encoding="utf-8",
    )


def _repo_with_origin_main_switch(tmp_path: Path, variant: str) -> Path:
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "--initial-branch=main")
    for key, value in (("user.email", "t@example.com"), ("user.name", "T"), ("commit.gpgsign", "false")):
        _git(repo, "config", key, value)
    _git(repo, "config", "core.hooksPath", "/dev/null")
    _seed_flags(repo, variant)
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "seed flags")
    _git(repo, "update-ref", "refs/remotes/origin/main", _git(repo, "rev-parse", "HEAD").strip())
    _git(repo, "checkout", "-q", "-b", "work")
    return repo


def _plant_colon_name(repo: Path, name: str = "planted:COLON.yaml") -> str:
    folder = repo / "oracle-map"
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / name
    path.write_text("id: planted:COLON\n", encoding="utf-8")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "plant colon name")
    return path.relative_to(repo).as_posix()


def test_the_eighteen_old_names_are_refused_and_named(tmp_path: Path) -> None:
    repo = _repo_with_origin_main_switch(tmp_path, "on")
    folder = repo / ORACLE_MAP
    folder.mkdir(parents=True)
    planted: list[str] = []
    for name in OLD_NAMES:
        path = folder / name
        path.write_text(f"id: {name.removesuffix('.yaml')}\n", encoding="utf-8")
        planted.append(path.relative_to(repo).as_posix())
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "plant eighteen colon names")
    done = _run_check(repo)
    assert done.returncode == 1, done.stdout + done.stderr
    output = done.stdout + done.stderr
    missing = [path for path in planted if path not in output]
    assert missing == [], f"unnamed colon paths: {missing}\n{output}"


def test_the_renamed_oracle_map_keeps_colon_ids_and_holds_no_colon_name() -> None:
    listed = _git(ROOT, "ls-files", "--", ORACLE_MAP.as_posix()).splitlines()
    colon_names = [path for path in listed if ":" in Path(path).name]
    assert colon_names == [], f"oracle-map still tracks colon names: {colon_names}"
    missing_ids: list[str] = []
    for old in OLD_NAMES:
        renamed = ROOT / ORACLE_MAP / old.replace(":", "__")
        assert renamed.is_file(), f"renamed file missing: {renamed.relative_to(ROOT)}"
        text = renamed.read_text(encoding="utf-8")
        cap_id = old.removesuffix(".yaml")
        if f"id: {cap_id}" not in text:
            missing_ids.append(cap_id)
    assert missing_ids == [], f"renamed files lost the colon id: {missing_ids}"


def test_the_live_tree_exits_0_when_no_tracked_part_holds_a_colon() -> None:
    listed = _git(ROOT, "ls-files").splitlines()
    colon_paths = [path for path in listed if any(":" in part for part in path.split("/"))]
    if colon_paths:
        pytest.fail("tracked colon names remain; the clean-tree case runs after the rename: " + ", ".join(colon_paths))
    done = _run_check(ROOT)
    assert done.returncode == 0, done.stdout + done.stderr


def test_no_repository_exits_2(tmp_path: Path) -> None:
    assert SCRIPT.is_file(), f"check script missing: {SCRIPT}"
    done = _run_check(tmp_path)
    assert done.returncode == 2, done.stdout + done.stderr
    assert "cannot judge" in (done.stdout + done.stderr)


@flag_states("pyforge.steward.gate.checkout_portability_check")
def test_flag_on_a_planted_colon_name_exits_1(flag_provider: dict[str, bool], tmp_path: Path) -> None:
    flag_on = flag_provider["pyforge.steward.gate.checkout_portability_check"]
    assert _FLAG == "pyforge.steward.gate.checkout_portability_check"
    repo = _repo_with_origin_main_switch(tmp_path, "on" if flag_on else "off")
    planted = _plant_colon_name(repo)
    done = _run_check(repo)
    output = done.stdout + done.stderr
    if flag_on:
        assert done.returncode == 1, output
        assert planted in output
    else:
        assert done.returncode == 0, output
        assert "skipped checkout_portability_check: switch off" in output
