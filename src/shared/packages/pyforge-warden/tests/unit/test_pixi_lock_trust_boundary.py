"""EGM S56 (spec-pyforge-warden:CAP-29's trust boundary): ``pixi lock`` on a copied manifest.

The fix-target solver's probe and a fix's re-solve both lock a copy of a manifest warden
did not write (a fleet clone's, under CAP-29). Both pixi calls run with
``engines.scrubbed_environment`` -- no variable that carries a credential -- and the lock
passes ``--no-install``, so pixi builds no source distribution. Offline: ``subprocess.run``
is a fake that records each call's argv and environment.
"""

from __future__ import annotations

import subprocess
import types
from pathlib import Path

import pytest

from pyforge.warden import engines
from pyforge.warden.engines import run_pixi_lock, scrubbed_environment
from pyforge.warden.fix_solver import default_pixi_lock_solver

_CREDENTIALS = {
    "GITHUB_TOKEN": "ghp-fixture",
    "GH_TOKEN": "gho-fixture",
    "GH_ENTERPRISE_TOKEN": "ghe-fixture",
    "GITHUB_ENTERPRISE_TOKEN": "ghe-fixture-2",
    "AWS_SECRET_ACCESS_KEY": "aws-fixture",
    "AWS_ACCESS_KEY_ID": "aws-id-fixture",
    "DJANGO_SECRET_KEY": "django-fixture",
    "PYPI_PASSWORD": "pypi-fixture",
    "ANTHROPIC_API_KEY": "api-fixture",
    "my_lowercase_token": "lower-fixture",
    "SSH_AUTH_SOCK": "/tmp/fixture-agent.sock",
    "GIT_ASKPASS": "/usr/bin/fixture-askpass",
    "DATABASE_URL": "postgres://user:fixture-password@db:5432/platform",
    "HTTPS_PROXY": "http://user:fixture-password@proxy:3128",
}
_KEPT = {
    "PATH": "/usr/bin:/bin",
    "HOME": "/home/fixture",
    "PIXI_CACHE_DIR": "/var/cache/pixi",
    "SSL_CERT_FILE": "/etc/ssl/cert.pem",
    "NO_PROXY": "localhost",
    "CONDA_CHANNEL_URL": "https://conda.anaconda.org/conda-forge",
}


def test_scrubbed_environment_drops_every_credential_and_keeps_the_rest():
    scrubbed = scrubbed_environment({**_CREDENTIALS, **_KEPT})
    assert scrubbed == _KEPT


def test_scrubbed_environment_returns_a_copy():
    source = dict(_KEPT)
    scrubbed = scrubbed_environment(source)
    scrubbed["PATH"] = "changed"
    assert source["PATH"] == _KEPT["PATH"]


def _recording_pixi(calls: list[tuple[list[str], dict[str, str]]]):
    def fake_run(argv, **kwargs):
        calls.append((list(argv), dict(kwargs["env"])))
        if list(argv[:2]) == ["pixi", "--version"]:
            return types.SimpleNamespace(returncode=0, stdout=b"pixi 0.85.0\n", stderr=b"")
        return types.SimpleNamespace(returncode=0, stdout=b"", stderr=b"")

    return fake_run


@pytest.fixture
def credential_env(monkeypatch: pytest.MonkeyPatch) -> None:
    for name, value in {**_CREDENTIALS, **_KEPT}.items():
        monkeypatch.setenv(name, value)


def _assert_scrubbed(env: dict[str, str]) -> None:
    for name in _CREDENTIALS:
        assert name not in env, name
    for value in _CREDENTIALS.values():
        assert value not in env.values(), value
    for name, value in _KEPT.items():
        assert env[name] == value
    assert env["NO_COLOR"] == "1"


@pytest.mark.usefixtures("credential_env")
def test_run_pixi_lock_runs_both_pixi_calls_scrubbed_and_without_an_install(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
):
    calls: list[tuple[list[str], dict[str, str]]] = []
    monkeypatch.setattr(subprocess, "run", _recording_pixi(calls))

    assert run_pixi_lock(cwd=tmp_path) == (None, 0)

    argvs = [argv for argv, _env in calls]
    assert argvs == [["pixi", "--version"], ["pixi", "lock", "--no-install", "--manifest-path", str(tmp_path)]]
    for _argv, env in calls:
        _assert_scrubbed(env)


@pytest.mark.usefixtures("credential_env")
def test_the_fix_solver_runs_pixi_scrubbed(monkeypatch: pytest.MonkeyPatch, tmp_path: Path):
    scan = tmp_path / "scan"
    scan.mkdir()
    (scan / "pixi.toml").write_text('[dependencies]\nleftpad = ">=1.0"\n', encoding="utf-8")
    calls: list[tuple[list[str], dict[str, str]]] = []
    monkeypatch.setattr(subprocess, "run", _recording_pixi(calls))

    assert default_pixi_lock_solver(scan_target=scan, package="leftpad", floor_version="1.3.0") == "accepted"

    (lock_argv,) = [argv for argv, _env in calls if argv[:2] == ["pixi", "lock"]]
    assert "--no-install" in lock_argv
    assert len(calls) == 2
    for _argv, env in calls:
        _assert_scrubbed(env)


@pytest.mark.usefixtures("credential_env")
def test_an_engine_that_is_not_pixi_keeps_the_parent_environment(monkeypatch: pytest.MonkeyPatch, tmp_path: Path):
    """The scrub is pixi's alone: an engine like ``tea-test-review`` needs the agent's credentials."""
    seen: list[dict[str, str]] = []

    def fake_run(argv, **kwargs):
        seen.append(dict(kwargs["env"]))
        return types.SimpleNamespace(returncode=0, stdout=b"", stderr=b"")

    monkeypatch.setattr(subprocess, "run", fake_run)
    engines._engine_env(lambda output: ["engine", "-o", output], owner="engine", cwd=tmp_path)

    (env,) = seen
    assert env["GITHUB_TOKEN"] == _CREDENTIALS["GITHUB_TOKEN"]
