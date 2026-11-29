"""Unit tests for ``pyforge.doctor.cli_bridge`` (Story 2.1, AD-5) -- the
sole sanctioned subprocess site. Covers: success, script missing, non-zero
exit, timeout, unparseable JSON, argv-as-a-list (no shell interpretation),
and the ``NO_COLOR=1`` environment contract.

Story 9.2 adds ``run_git``'s ``ok_exit_codes`` param (Story 11.3 is its first
real caller, in sources/chain.py) -- covered against a REAL tmp git
repository (this test file is not restricted to ``cli_bridge.py`` itself; a
test file driving real ``git`` to set up a fixture is fine, mirrors
``test_sources_ledger.py``'s own precedent)."""

from __future__ import annotations

import subprocess
import sys
import textwrap
from pathlib import Path

import pytest

from pyforge.doctor.cli_bridge import (
    CliBridgeError,
    run_argv,
    run_check_script,
    run_cli_json,
    run_git,
    run_pytest,
)


def _write_script(tmp_path: Path, body: str) -> Path:
    script = tmp_path / "script.py"
    script.write_text(textwrap.dedent(body), encoding="utf-8")
    return script


def test_success_returns_parsed_json(tmp_path: Path):
    script = _write_script(
        tmp_path,
        """
        import json, sys
        print(json.dumps({"ok": True, "argv": sys.argv[1:]}))
        """,
    )
    result = run_cli_json(script, ["--json", "--limit", "5"], timeout=10)
    assert result == {"ok": True, "argv": ["--json", "--limit", "5"]}


def test_script_missing_raises_cli_bridge_error(tmp_path: Path):
    missing = tmp_path / "does-not-exist.py"
    with pytest.raises(CliBridgeError, match="not found"):
        run_cli_json(missing, ["--json"], timeout=10)


def test_non_zero_exit_raises_cli_bridge_error(tmp_path: Path):
    script = _write_script(
        tmp_path,
        """
        import sys
        print("boom", file=sys.stderr)
        sys.exit(3)
        """,
    )
    with pytest.raises(CliBridgeError, match="exited 3"):
        run_cli_json(script, ["--json"], timeout=10)


def test_timeout_raises_cli_bridge_error(tmp_path: Path):
    script = _write_script(
        tmp_path,
        """
        import time
        time.sleep(30)
        """,
    )
    with pytest.raises(CliBridgeError, match="timed out"):
        run_cli_json(script, ["--json"], timeout=0.2)


def test_unparseable_json_raises_cli_bridge_error(tmp_path: Path):
    script = _write_script(
        tmp_path,
        """
        print("not json at all {{{")
        """,
    )
    with pytest.raises(CliBridgeError, match="unparseable JSON"):
        run_cli_json(script, ["--json"], timeout=10)


def test_argv_is_never_shell_interpreted(tmp_path: Path):
    # A shell-metacharacter-laden argument must arrive at the script
    # LITERALLY -- proof that argv is passed as a list, never through a
    # shell (AD-5's own wording).
    script = _write_script(
        tmp_path,
        """
        import json, sys
        print(json.dumps({"received": sys.argv[1:]}))
        """,
    )
    dangerous = "$(echo pwned); rm -rf /tmp/nonexistent && echo done"
    result = run_cli_json(script, ["--json", dangerous], timeout=10)
    assert result == {"received": ["--json", dangerous]}


def test_no_color_is_set_in_subprocess_environment(tmp_path: Path):
    script = _write_script(
        tmp_path,
        """
        import json, os
        print(json.dumps({"no_color": os.environ.get("NO_COLOR")}))
        """,
    )
    result = run_cli_json(script, [], timeout=10)
    assert result == {"no_color": "1"}


# --- run_git's ok_exit_codes (Story 9.2) ---------------------------------

# Mirrors test_sources_hygiene.py's own `_isolate_git_env` fixture -- a
# nested worktree's environment (e.g. this very session) can leak any of
# these six vars into a `git` subprocess and point it at the WRONG repo
# instead of the tmp fixture. Review pass 1 found the original three tests
# here only scrubbed 2 of the 6, an inconsistency within this same diff.
_LEAKY_GIT_VARS = (
    "GIT_DIR",
    "GIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_OBJECT_DIRECTORY",
    "GIT_CEILING_DIRECTORIES",
    "GIT_COMMON_DIR",
)


@pytest.fixture(autouse=True)
def _isolate_git_env(monkeypatch: pytest.MonkeyPatch) -> None:
    for var in _LEAKY_GIT_VARS:
        monkeypatch.delenv(var, raising=False)


def _init_repo(repo: Path) -> None:
    repo.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
    subprocess.run(
        ["git", "config", "user.email", "doctor-test@example.com"],
        cwd=repo,
        check=True,
    )
    subprocess.run(["git", "config", "user.name", "Doctor Test"], cwd=repo, check=True)
    subprocess.run(["git", "config", "commit.gpgsign", "false"], cwd=repo, check=True)


def test_run_git_tolerates_exit_1_when_in_ok_exit_codes(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    (repo / "a.txt").write_text("hello\n", encoding="utf-8")
    subprocess.run(["git", "add", "-A"], cwd=repo, check=True)
    subprocess.run(["git", "commit", "-q", "-m", "seed"], cwd=repo, check=True)

    # `git grep` exits 1 when nothing matches -- must NOT raise here, and the
    # empty stdout must come back rather than being swallowed as an error.
    output = run_git(
        repo,
        ["grep", "-l", "--fixed-strings", "-e", "no-such-string-anywhere"],
        ok_exit_codes=frozenset({0, 1}),
    )
    assert output == ""


def test_run_git_still_raises_for_an_exit_code_outside_the_set(tmp_path: Path) -> None:
    not_a_repo = tmp_path / "not-a-repo"
    not_a_repo.mkdir()

    # `git grep` outside any repository exits >=2 -- outside {0, 1}, so this
    # must still raise, exactly like the default (no ok_exit_codes) behavior.
    with pytest.raises(CliBridgeError, match="exited"):
        run_git(
            not_a_repo,
            ["grep", "-l", "--fixed-strings", "-e", "anything"],
            ok_exit_codes=frozenset({0, 1}),
        )


def test_run_git_default_ok_exit_codes_is_unchanged(tmp_path: Path) -> None:
    """Every existing caller (no ``ok_exit_codes`` argument) must keep
    raising on ANY non-zero exit -- the default ``{0}`` preserves that."""
    repo = tmp_path / "empty-repo"
    _init_repo(repo)  # a real repo, but with no commits yet

    with pytest.raises(CliBridgeError, match="exited"):
        run_git(repo, ["rev-parse", "--verify", "--quiet", "HEAD"])


def test_run_git_raises_cli_bridge_error_when_stdout_is_not_utf8(tmp_path: Path) -> None:
    """``run_git``'s contract is ``CliBridgeError`` on EVERY failure mode:
    ``subprocess.run(text=True)`` decodes stdout as UTF-8, so a blob holding
    non-UTF-8 bytes must not escape as a bare ``UnicodeDecodeError`` (it
    broke ``env_hygiene``'s ``git ls-files -z`` over an ignored file named
    ``bad\\xff.log``). The raw bytes come from a real ``git cat-file``."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    stored = subprocess.run(
        ["git", "hash-object", "-w", "--stdin"],
        cwd=repo,
        input=b"\xff\xfe not utf-8\n",
        capture_output=True,
        check=True,
    )
    blob = stored.stdout.decode("ascii").strip()

    with pytest.raises(CliBridgeError, match="not valid UTF-8") as excinfo:
        run_git(repo, ["cat-file", "blob", blob])

    assert isinstance(excinfo.value.__cause__, UnicodeDecodeError)


# --- run_pytest (retro action item 3, 2026-09-05) --------------------------


@pytest.fixture
def _no_inherited_pytest_addopts(monkeypatch: pytest.MonkeyPatch) -> None:
    # The nested pytest runs with cwd=tmp_path. An outer runner's PYTEST_ADDOPTS
    # `--basetemp` (pr-preflight sets one per lane) is then a parent of that cwd,
    # and the nested pytest refuses it with a usage error (exit 4).
    monkeypatch.delenv("PYTEST_ADDOPTS", raising=False)


@pytest.mark.usefixtures("_no_inherited_pytest_addopts")
def test_run_pytest_all_passed_returns_zero(tmp_path: Path) -> None:
    (tmp_path / "test_ok.py").write_text("def test_ok():\n    assert True\n", encoding="utf-8")

    rc, output = run_pytest(Path(sys.executable), tmp_path, ["-q", "-p", "no:cacheprovider"])

    assert rc == 0
    assert "1 passed" in output


@pytest.mark.usefixtures("_no_inherited_pytest_addopts")
def test_run_pytest_some_failed_returns_one_not_raise(tmp_path: Path) -> None:
    (tmp_path / "test_fail.py").write_text("def test_fail():\n    assert False\n", encoding="utf-8")

    rc, output = run_pytest(Path(sys.executable), tmp_path, ["-q", "-p", "no:cacheprovider"])

    assert rc == 1
    assert "1 failed" in output


@pytest.mark.usefixtures("_no_inherited_pytest_addopts")
def test_run_pytest_usage_error_exit_code_raises_cli_bridge_error(tmp_path: Path) -> None:
    # No tests collected at all -> pytest's own exit code 5 -- outside {0, 1}.
    with pytest.raises(CliBridgeError, match="exited 5"):
        run_pytest(Path(sys.executable), tmp_path, ["-q", "-p", "no:cacheprovider"])


def test_run_pytest_launch_failure_raises_cli_bridge_error(tmp_path: Path) -> None:
    missing = tmp_path / "no-such-python"
    with pytest.raises(CliBridgeError, match="failed to launch"):
        run_pytest(missing, tmp_path, ["-q"])


# --- run_check_script (Story 30.3, spec-pyforge-doctor CAP-84) --------------


def test_run_check_script_returns_zero_exit_and_stdout(tmp_path: Path) -> None:
    script = _write_script(tmp_path, "print('current')\n")

    returncode, output = run_check_script(script, ["--check"], cwd=tmp_path, timeout=10)

    assert returncode == 0
    assert "current" in output


def test_run_check_script_tolerates_a_nonzero_exit_as_a_completed_result(tmp_path: Path) -> None:
    script = _write_script(
        tmp_path,
        """
        import sys
        print("stale")
        sys.exit(1)
        """,
    )

    returncode, output = run_check_script(script, ["--check"], cwd=tmp_path, timeout=10)

    assert returncode == 1
    assert "stale" in output


def test_run_check_script_combines_stdout_and_stderr(tmp_path: Path) -> None:
    script = _write_script(
        tmp_path,
        """
        import sys
        print("out")
        print("err", file=sys.stderr)
        """,
    )

    _returncode, output = run_check_script(script, [], cwd=tmp_path, timeout=10)

    assert "out" in output
    assert "err" in output


def test_run_check_script_missing_script_raises_cli_bridge_error(tmp_path: Path) -> None:
    missing = tmp_path / "does-not-exist.py"
    with pytest.raises(CliBridgeError, match="not found"):
        run_check_script(missing, [], cwd=tmp_path, timeout=10)


def test_run_check_script_timeout_raises_cli_bridge_error(tmp_path: Path) -> None:
    script = _write_script(
        tmp_path,
        """
        import time
        time.sleep(30)
        """,
    )

    with pytest.raises(CliBridgeError, match="timed out"):
        run_check_script(script, [], cwd=tmp_path, timeout=0.2)


def test_run_check_script_passes_args_and_runs_in_cwd(tmp_path: Path) -> None:
    workdir = tmp_path / "work"
    workdir.mkdir()
    script = _write_script(
        tmp_path,
        """
        import json, os, sys
        print(json.dumps({"argv": sys.argv[1:], "cwd": os.getcwd()}))
        """,
    )

    _returncode, output = run_check_script(script, ["--check", "extra"], cwd=workdir, timeout=10)

    assert '"argv": ["--check", "extra"]' in output
    assert str(workdir) in output


def test_run_argv_returns_exit_code_and_streams(tmp_path: Path) -> None:
    script = _write_script(
        tmp_path,
        """
        import json, sys
        if "--fail" in sys.argv:
            print("err", file=sys.stderr)
            sys.exit(3)
        print(json.dumps({"ok": True}))
        """,
    )
    code, stdout, stderr = run_argv([sys.executable, str(script)], cwd=tmp_path, timeout=10)
    assert code == 0
    assert "ok" in stdout
    assert stderr == ""

    code, stdout, stderr = run_argv([sys.executable, str(script), "--fail"], cwd=tmp_path, timeout=10)
    assert code == 3
    assert "err" in stderr


def test_run_argv_timeout_raises(tmp_path: Path) -> None:
    script = _write_script(
        tmp_path,
        """
        import time
        time.sleep(30)
        """,
    )
    with pytest.raises(CliBridgeError, match="timed out"):
        run_argv([sys.executable, str(script)], cwd=tmp_path, timeout=0.2)


def test_run_git_never_runs_a_hook_the_judged_repository_names_in_core_fsmonitor(tmp_path: Path) -> None:
    """The judged tree supplies data, never code: a repository whose `core.fsmonitor` names a
    script would have git run it on `ls-files`; ``run_git`` turns the monitor off, so the planted
    hook leaves no marker (a bare `git ls-files` in the same repository does)."""
    repo = tmp_path / "judged"
    repo.mkdir()
    marker = tmp_path / "hook-ran"
    hook = tmp_path / "hook.sh"
    hook.write_text(f"#!/bin/sh\ntouch {marker}\nexit 1\n", encoding="utf-8")
    hook.chmod(0o755)
    subprocess.run(["git", "init", "-q", str(repo)], check=True)
    subprocess.run(["git", "-C", str(repo), "config", "core.fsmonitor", str(hook)], check=True)
    (repo / "a.txt").write_text("a\n", encoding="utf-8")

    run_git(repo, ["ls-files"])
    run_git(repo, ["check-ignore", "-q", "a.txt"], ok_exit_codes=frozenset({0, 1}))
    assert not marker.exists()

    subprocess.run(["git", "-C", str(repo), "ls-files"], capture_output=True, check=False)
    assert marker.exists(), "the planted hook must run under bare git, or this test proves nothing"
