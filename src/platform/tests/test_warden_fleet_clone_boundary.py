"""EGM S56 (spec-pyforge-warden:CAP-29's trust boundary) for the fleet clone.

A fleet clone runs no code the cloned repo controls. Every fleet ``git`` call runs
with hooks off (``-c core.hooksPath=/dev/null``) and ``GIT_LFS_SKIP_SMUDGE=1``; the
clone passes ``--no-recurse-submodules``; the clone sees only an allowlist of the
worker's environment plus the forge credentials (``_GIT_CREDENTIAL_ENV_KEYS``), never
in argv, and the ``rev-parse`` that reads the clone's tip runs without them. Offline:
the argv and environment tests fake ``subprocess.run``; the hook test clones a local
bare repository.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import types
from typing import TYPE_CHECKING
from typing import Any

import pytest
from django_warden_fabric import fleet

if TYPE_CHECKING:
    from pathlib import Path

Calls = list[tuple[list[str], dict[str, str]]]

_CREDENTIALS = {
    "GITHUB_TOKEN": "ghp-fixture",
    "GH_TOKEN": "gho-fixture",
    "GH_ENTERPRISE_TOKEN": "ghe-fixture",
    "GITHUB_ENTERPRISE_TOKEN": "ghe-fixture-2",
}
# Secret-shaped worker variables no fleet ``git`` call needs.
_WORKER_SECRETS = {
    "DJANGO_SECRET_KEY": "django-fixture",
    "DATABASE_URL": "postgres://platform:fixture-password@db:5432/platform",
    "AWS_SECRET_ACCESS_KEY": "aws-fixture",
    "AWS_ACCESS_KEY_ID": "aws-id-fixture",
    "CELERY_BROKER_URL": "redis://:fixture-password@redis:6379/0",
}
_HOOKS_OFF = ["-c", "core.hooksPath=/dev/null"]
_URL = "https://github.com/example-org/repo.git"
_SHA = "0123456789abcdef0123456789abcdef01234567"


def _recording_git(calls: Calls) -> Any:
    def fake_run(argv: list[str], **kwargs: Any) -> types.SimpleNamespace:
        calls.append((list(argv), dict(kwargs["env"])))
        return types.SimpleNamespace(returncode=0, stdout=f"{_SHA}\n", stderr="")

    return fake_run


@pytest.fixture
def git_calls(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> Calls:
    for name, value in {**_CREDENTIALS, **_WORKER_SECRETS}.items():
        monkeypatch.setenv(name, value)
    monkeypatch.setenv("SSH_AUTH_SOCK", "fixture-agent-socket")
    calls: Calls = []
    monkeypatch.setattr(subprocess, "run", _recording_git(calls))
    sha = fleet.shallow_clone(clone_url=_URL, branch="main", dest=tmp_path / "clone")
    assert sha == _SHA
    return calls


def test_every_fleet_git_call_runs_with_hooks_off(git_calls: Calls) -> None:
    assert [argv[:4] for argv, _env in git_calls] == [
        ["git", *_HOOKS_OFF, "clone"],
        ["git", *_HOOKS_OFF, "-C"],
    ]


def test_the_clone_never_recurses_into_a_submodule(git_calls: Calls) -> None:
    clone_argv, _env = git_calls[0]
    assert "--no-recurse-submodules" in clone_argv
    assert not [arg for arg in clone_argv if arg.startswith("--recurse-submodules")]


def test_every_fleet_git_call_skips_the_lfs_smudge(git_calls: Calls) -> None:
    assert [env.get("GIT_LFS_SKIP_SMUDGE") for _argv, env in git_calls] == ["1", "1"]


def test_only_the_clone_carries_the_forge_credentials(git_calls: Calls) -> None:
    (clone_argv, clone_env), (rev_argv, rev_env) = git_calls
    assert {name: clone_env.get(name) for name in _CREDENTIALS} == _CREDENTIALS
    assert not set(_CREDENTIALS) & set(rev_env)
    assert clone_env["SSH_AUTH_SOCK"] == "fixture-agent-socket"
    assert "SSH_AUTH_SOCK" not in rev_env
    assert rev_argv[-2:] == ["rev-parse", "HEAD"]
    for value in _CREDENTIALS.values():
        assert value not in " ".join(clone_argv + rev_argv)


def test_no_fleet_git_call_sees_a_worker_secret(git_calls: Calls) -> None:
    """The clone gets an allowlist, not the worker's environment (EGM S56)."""
    (_argv, clone_env), (_rev_argv, rev_env) = git_calls
    for env in (clone_env, rev_env):
        assert not set(_WORKER_SECRETS) & set(env)
        for value in _WORKER_SECRETS.values():
            assert value not in env.values()
    assert clone_env["GITHUB_TOKEN"] == _CREDENTIALS["GITHUB_TOKEN"]


def test_the_clone_keeps_what_its_credential_helper_reads(git_calls: Calls) -> None:
    """A private clone authenticates through the worker's git config.

    Its credential helper (``gh auth git-credential``) is found through ``HOME``
    on ``PATH`` and reads the token variables or gh's keyring, so those pass.
    """
    (_argv, clone_env), _rev = git_calls
    assert clone_env["HOME"] == os.environ["HOME"]
    assert clone_env["PATH"] == os.environ["PATH"]
    assert {name: clone_env[name] for name in _CREDENTIALS} == _CREDENTIALS


def _git(*args: str, cwd: Path) -> None:
    subprocess.run(  # noqa: S603
        ["git", *args],  # noqa: S607 -- git from PATH
        cwd=cwd,
        check=True,
        capture_output=True,
    )


@pytest.mark.skipif(shutil.which("git") is None, reason="needs git on PATH")
def test_a_hook_the_worker_config_names_never_runs_on_a_fleet_clone(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    """A ``post-checkout`` hook on ``core.hooksPath`` fires for a plain clone only."""
    work = tmp_path / "work"
    work.mkdir()
    (work / "README").write_text("fixture\n", encoding="utf-8")
    _git("init", "-q", "-b", "main", cwd=work)
    _git("add", "README", cwd=work)
    identity = ("-c", "user.email=fleet@test.local", "-c", "user.name=fleet")
    _git(*identity, "commit", "-q", "-m", "init", cwd=work)
    bare = tmp_path / "repo.git"
    _git("clone", "-q", "--bare", str(work), str(bare), cwd=tmp_path)

    hooks = tmp_path / "hooks"
    hooks.mkdir()
    marker = tmp_path / "hook-ran"
    hook = hooks / "post-checkout"
    hook.write_text(f"#!/bin/sh\necho ran >> '{marker}'\n", encoding="utf-8")
    hook.chmod(0o755)
    gitconfig = tmp_path / "gitconfig"
    gitconfig.write_text(f"[core]\n\thooksPath = {hooks}\n", encoding="utf-8")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(gitconfig))
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")

    _git("clone", "-q", f"file://{bare}", str(tmp_path / "plain"), cwd=tmp_path)
    assert marker.is_file(), "the fixture hook must fire for a plain clone"
    marker.unlink()

    dest = tmp_path / "fleet-clone"
    sha = fleet.shallow_clone(clone_url=f"file://{bare}", branch="main", dest=dest)

    assert len(sha) == len(_SHA)
    assert (dest / "README").is_file()
    assert not marker.exists()
