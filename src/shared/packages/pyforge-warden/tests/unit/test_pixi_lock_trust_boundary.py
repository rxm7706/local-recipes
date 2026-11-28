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
from pyforge.warden.actuator import run_actuator
from pyforge.warden.engines import (
    PixiSourceBuildRefusedError,
    pixi_build_refusal,
    run_pixi_lock,
    scrubbed_environment,
)
from pyforge.warden.fix_solver import default_pixi_lock_solver
from pyforge.warden.models import Finding, Severity, SeverityTier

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


# --- pixi-build: a copy whose manifest would build a source package never locks ---

_WORKSPACE = '[workspace]\nname = "fixture"\nchannels = ["conda-forge"]\nplatforms = ["linux-64"]\n'
_PYPROJECT = (
    '[project]\nname = "fixture"\nversion = "0.1.0"\n\n'
    '[tool.pixi.workspace]\nchannels = ["conda-forge"]\nplatforms = ["linux-64"]\n'
)

_REFUSED = {
    "package-section": ("pixi.toml", _WORKSPACE + '\n[package]\nname = "bar"\nversion = "0.1.0"\n', "[package]"),
    "pyproject-package": ("pyproject.toml", _PYPROJECT + '\n[tool.pixi.package]\nname = "bar"\n', "[package]"),
    "path-dependency": ("pixi.toml", _WORKSPACE + '\n[dependencies]\nbar = { path = "bar" }\n', "'bar'"),
    "git-dependency": (
        "pixi.toml",
        _WORKSPACE + '\n[dependencies]\nbar = { git = "https://example.invalid/bar.git" }\n',
        "'bar'",
    ),
    "source-url-dependency": (
        "pixi.toml",
        _WORKSPACE + '\n[dependencies]\nbar = { url = "https://example.invalid/bar-1.0.tar.gz" }\n',
        "'bar'",
    ),
    "feature-source-dependency": (
        "pixi.toml",
        _WORKSPACE + '\n[feature.extra.dependencies]\nbar = { path = "bar" }\n',
        "[feature.extra.dependencies]",
    ),
    "target-source-dependency": (
        "pixi.toml",
        _WORKSPACE + '\n[target.linux-64.host-dependencies]\nbar = { git = "https://example.invalid/bar.git" }\n',
        "[target.linux-64.host-dependencies]",
    ),
    "feature-target-source-dependency": (
        "pixi.toml",
        _WORKSPACE + '\n[feature.extra.target.linux-64.dependencies]\nbar = { path = "bar" }\n',
        "[feature.extra.target.linux-64.dependencies]",
    ),
    "pyproject-source-dependency": (
        "pyproject.toml",
        _PYPROJECT + '\n[tool.pixi.dependencies]\nbar = { path = "bar" }\n',
        "[tool.pixi]",
    ),
    "pixi-build-preview": (
        "pixi.toml",
        _WORKSPACE.replace("[workspace]\n", '[workspace]\npreview = ["pixi-build"]\n'),
        "preview",
    ),
    "pyproject-pixi-build-preview": (
        "pyproject.toml",
        _PYPROJECT.replace("[tool.pixi.workspace]\n", '[tool.pixi.workspace]\npreview = ["pixi-build"]\n'),
        "preview",
    ),
    "unreadable-manifest": ("pixi.toml", "[workspace\n", "not readable TOML"),
}

_LOCKED = {
    "plain": ("pixi.toml", _WORKSPACE + '\n[dependencies]\nleftpad = ">=1.0"\n'),
    "binary-url": (
        "pixi.toml",
        _WORKSPACE + '\n[dependencies]\nbar = { url = "https://example.invalid/bar-1.0-0.conda?x=1" }\n',
    ),
    "pypi-path": ("pixi.toml", _WORKSPACE + '\n[pypi-dependencies]\nlocal = { path = "./local", editable = true }\n'),
    "pyproject-without-pixi": ("pyproject.toml", '[project]\nname = "fixture"\nversion = "0.1.0"\n'),
    "other-preview": ("pixi.toml", _WORKSPACE.replace("[workspace]\n", '[workspace]\npreview = ["other"]\n')),
}


@pytest.mark.parametrize(("file_name", "text", "named"), _REFUSED.values(), ids=list(_REFUSED))
def test_run_pixi_lock_refuses_a_pixi_build_manifest_before_any_pixi_call(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, file_name: str, text: str, named: str
):
    (tmp_path / file_name).write_text(text, encoding="utf-8")
    calls: list[tuple[list[str], dict[str, str]]] = []
    monkeypatch.setattr(subprocess, "run", _recording_pixi(calls))

    with pytest.raises(PixiSourceBuildRefusedError) as refused:
        run_pixi_lock(cwd=tmp_path)

    assert calls == []
    assert file_name in str(refused.value)
    assert named in str(refused.value)
    assert pixi_build_refusal(tmp_path) is not None


@pytest.mark.parametrize(("file_name", "text"), _LOCKED.values(), ids=list(_LOCKED))
def test_run_pixi_lock_still_locks_a_manifest_that_builds_nothing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, file_name: str, text: str
):
    (tmp_path / file_name).write_text(text, encoding="utf-8")
    calls: list[tuple[list[str], dict[str, str]]] = []
    monkeypatch.setattr(subprocess, "run", _recording_pixi(calls))

    assert pixi_build_refusal(tmp_path) is None
    assert run_pixi_lock(cwd=tmp_path) == (None, 0)
    assert [argv[:2] for argv, _env in calls] == [["pixi", "--version"], ["pixi", "lock"]]


def test_a_refused_solve_is_the_run_record_s_named_failure(monkeypatch: pytest.MonkeyPatch, tmp_path: Path):
    """The default solver lets the refusal propagate: the actuator records one failed
    outcome naming it, no pixi process starts and no proposal is tried."""
    (tmp_path / "pixi.toml").write_text(
        _WORKSPACE + '\n[dependencies]\nleftpad = ">=1.0"\nbar = { path = "bar" }\n', encoding="utf-8"
    )
    calls: list[tuple[list[str], dict[str, str]]] = []
    monkeypatch.setattr(subprocess, "run", _recording_pixi(calls))
    finding = Finding(
        id="vuln:PDOS-FIXTURE-0001:leftpad@1.0.0",
        axis="vulnerability",
        message="leftpad: PDOS-FIXTURE-0001",
        subject="leftpad",
        severity=Severity(tier=SeverityTier.CRITICAL, raw="fixture"),
    )

    class _NoForge:
        def existing_open_pr(self, finding_id: str) -> str | None:
            raise AssertionError(finding_id)

        def open_pull_request(self, proposal: object, **_kwargs: object) -> str:
            raise AssertionError(proposal)

    actuation = run_actuator(
        [finding],
        dry_run=False,
        client=_NoForge(),
        fixed_version_candidates={finding.id: ("1.3.0",)},
        scan_target=tmp_path,
        fix_target_resolution_enabled=True,
    )

    (outcome,) = actuation.outcomes
    assert (outcome.status, outcome.finding_id) == ("failed", "")
    assert "PixiSourceBuildRefusedError" in (outcome.detail or "")
    assert "conda source dependency 'bar' in [dependencies]" in (outcome.detail or "")
    assert calls == []
