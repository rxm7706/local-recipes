"""Story 245.1: tests/scripts skips when station_suites is off on origin/main.

Detectors CI runs this tree. Station conftest files already consult the switch;
this conftest did not.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
CONFTEST = ROOT / "tests" / "scripts" / "conftest.py"
_LEAKY_GIT_VARS = (
    "GIT_DIR",
    "GIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_OBJECT_DIRECTORY",
    "GIT_CEILING_DIRECTORIES",
    "GIT_COMMON_DIR",
)


def _git_env() -> dict[str, str]:
    env = {
        key: value
        for key, value in os.environ.items()
        if key not in _LEAKY_GIT_VARS and not key.startswith("GIT_") and not key.startswith("PYTEST_")
    }
    env.pop("PYTHONPATH", None)
    return env


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True, env=_git_env()).stdout


def test_scripts_conftest_skips_the_session_when_station_suites_is_off(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    repo = tmp_path / "repo"
    repo.mkdir()
    (repo / "scripts").mkdir()
    (repo / "scripts" / "gate_flags.toml").write_text(
        '[[gate]]\nname = "station_suites"\nkey = "pyforge.guild.gate.station_suites"\nprotected = true\n',
        encoding="utf-8",
    )
    flags = repo / "src" / "platform" / "config" / "flags.json"
    flags.parent.mkdir(parents=True)
    flags.write_text(
        json.dumps(
            {
                "flags": {
                    "pyforge.steward.gate_flags": {
                        "state": "ENABLED",
                        "variants": {"on": True, "off": False},
                        "defaultVariant": "on",
                    },
                    "pyforge.guild.gate.station_suites": {
                        "state": "ENABLED",
                        "variants": {"on": True, "off": False},
                        "defaultVariant": "off",
                    },
                }
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    scripts_tests = repo / "tests" / "scripts"
    scripts_tests.mkdir(parents=True)
    probe = scripts_tests / "test_probe.py"
    probe.write_text("def test_probe() -> None:\n    raise AssertionError('suite ran')\n", encoding="utf-8")
    (scripts_tests / "conftest.py").write_text(CONFTEST.read_text(encoding="utf-8"), encoding="utf-8")
    _git(repo, "init", "-q", "--initial-branch=main")
    _git(repo, "config", "user.email", "scripts-test@example.com")
    _git(repo, "config", "user.name", "Scripts Test")
    _git(repo, "config", "commit.gpgsign", "false")
    _git(repo, "config", "core.hooksPath", "/dev/null")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "fixture holds station_suites off")
    sha = _git(repo, "rev-parse", "HEAD").strip()
    _git(repo, "update-ref", "refs/remotes/origin/main", sha)
    env = _git_env()
    env["PYTHONPATH"] = str(ROOT / "src" / "shared" / "packages" / "pyforge-core" / "src")
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", "tests/scripts/test_probe.py", "-q", "-p", "no:cacheprovider"],
        cwd=repo,
        capture_output=True,
        text=True,
        check=False,
        env=env,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "skipped station_suites: switch off" in proc.stdout + proc.stderr
    assert "suite ran" not in proc.stdout + proc.stderr
