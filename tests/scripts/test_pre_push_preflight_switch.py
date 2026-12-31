"""Story 241.4 (STEWRD-CAP-218): the pre-push hook honors PYFORGE_PREFLIGHT.

When ``pyforge.steward.gate.pre_push`` is on (the default, and a missing switch),
the hook runs ``pr-preflight`` as ``PYFORGE_PREFLIGHT`` sets it: unset is
``touched``, ``full`` is ``full``, ``off`` lets the push through and journals the
opt-out. ``PYFORGE_PREFLIGHT_SKIP=1`` is an alias of ``off``. Any other value
refuses the push and names the three values. A red run refuses the push.

A fake ``pixi`` records the scope each run gets, so no real preflight runs here.
The hook is invoked from this checkout so it can read the gate helper.
"""

from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
HOOK = REPO_ROOT / "scripts" / "pre_push_preflight.sh"
_FLAG = "pyforge.steward.gate.pre_push"
_VALUES = ("off", "touched", "full")


def _git(repo: Path, *args: str, env: dict[str, str]) -> str:
    return subprocess.run(
        ["git", *args], cwd=repo, check=True, capture_output=True, text=True, env=env
    ).stdout


def _env(tmp_path: Path) -> dict[str, str]:
    env = {
        k: v
        for k, v in os.environ.items()
        if not k.startswith(("PRE_COMMIT_", "GIT_", "PYFORGE_PREFLIGHT"))
    }
    env.update(
        {
            "GIT_AUTHOR_NAME": "t",
            "GIT_AUTHOR_EMAIL": "t@x",
            "GIT_COMMITTER_NAME": "t",
            "GIT_COMMITTER_EMAIL": "t@x",
            "GIT_CONFIG_GLOBAL": os.devnull,
            "GIT_CONFIG_NOSYSTEM": "1",
        }
    )
    fakebin = tmp_path / "bin"
    fakebin.mkdir()
    calls = tmp_path / "pixi-calls.txt"
    (fakebin / "pixi").write_text(
        "#!/usr/bin/env bash\n"
        f'echo "${{PYFORGE_PREFLIGHT_SCOPE:-unset}} $*" >> "{calls}"\n'
        'if [ "${FAKE_PREFLIGHT_EXIT:-0}" != "0" ] && [ "${*: -1}" = "pr-preflight" ]; then\n'
        '  exit "$FAKE_PREFLIGHT_EXIT"\n'
        "fi\n"
        "exit 0\n",
        encoding="utf-8",
    )
    (fakebin / "pixi").chmod(0o755)
    env["PATH"] = f"{fakebin}{os.pathsep}{env['PATH']}"
    return env


def _write_flags(repo: Path, variant: str) -> None:
    flags = repo / "src" / "platform" / "config" / "flags.json"
    flags.parent.mkdir(parents=True, exist_ok=True)
    flags.write_text(
        json.dumps(
            {
                "flags": {
                    _FLAG: {
                        "state": "ENABLED",
                        "variants": {"on": True, "off": False},
                        "defaultVariant": variant,
                    }
                }
            }
        ),
        encoding="utf-8",
    )


def _repo(
    tmp_path: Path, env: dict[str, str], *, flag: str | None = "on"
) -> tuple[Path, str]:
    repo = tmp_path / "repo"
    subprocess.run(["git", "init", "-q", "-b", "main", str(repo)], check=True, env=env)
    if flag is not None:
        _write_flags(repo, flag)
        _git(repo, "add", "-A", env=env)
    _git(repo, "commit", "-q", "--allow-empty", "-m", "base", env=env)
    _git(repo, "update-ref", "refs/remotes/origin/main", "HEAD", env=env)
    _git(repo, "checkout", "-q", "-b", "work", env=env)
    _git(repo, "commit", "-q", "--allow-empty", "-m", "work", env=env)
    head = _git(repo, "rev-parse", "HEAD", env=env).strip()
    return repo, head


def _push(
    tmp_path: Path,
    *,
    extra: dict[str, str] | None = None,
    flag: str | None = "on",
    form: str = "stdin",
) -> tuple[int, str, list[str], list[str], str]:
    env = _env(tmp_path)
    repo, head = _repo(tmp_path, env, flag=flag)
    env.update(extra or {})
    stdin = ""
    if form == "stdin":
        stdin = f"refs/heads/work {head} refs/heads/work {'0' * 40}\n"
    else:
        env["PRE_COMMIT_REMOTE_BRANCH"] = "refs/heads/work"
        env["PRE_COMMIT_TO_REF"] = head
    proc = subprocess.run(
        ["bash", str(HOOK)],
        check=False,
        cwd=repo,
        input=stdin,
        capture_output=True,
        text=True,
        env=env,
    )
    calls_path = tmp_path / "pixi-calls.txt"
    runs = (
        calls_path.read_text(encoding="utf-8").splitlines()
        if calls_path.exists()
        else []
    )
    preflight = [line for line in runs if line.endswith(" pr-preflight")]
    journal_path = repo / ".steward" / "preflight-skips.log"
    journal = (
        journal_path.read_text(encoding="utf-8").splitlines()
        if journal_path.exists()
        else []
    )
    return proc.returncode, proc.stderr, preflight, journal, head


@pytest.mark.parametrize("form", ["stdin", "pre-commit"])
def test_an_unset_switch_runs_the_touched_scope(tmp_path: Path, form: str) -> None:
    code, stderr, preflight, journal, _head = _push(tmp_path, form=form)
    assert code == 0, stderr
    assert len(preflight) == 1, preflight
    assert preflight[0].split(" ", 1)[0] == "touched"
    assert journal == []


def test_off_lets_the_push_through_without_a_preflight(tmp_path: Path) -> None:
    code, stderr, preflight, _journal, _head = _push(
        tmp_path, extra={"PYFORGE_PREFLIGHT": "off"}
    )
    assert code == 0, stderr
    assert preflight == []


def test_off_journals_the_opt_out_with_its_reason(tmp_path: Path) -> None:
    code, stderr, preflight, journal, head = _push(
        tmp_path,
        extra={
            "PYFORGE_PREFLIGHT": "off",
            "PYFORGE_PREFLIGHT_SKIP_REASON": "agent choice",
        },
    )
    assert code == 0, stderr
    assert preflight == []
    assert len(journal) == 1, journal
    _stamp, refs, shas, reason = journal[0].split("\t")
    assert refs == "refs/heads/work"
    assert shas == head[:10]
    assert reason == "agent choice"


def test_full_runs_the_full_scope(tmp_path: Path) -> None:
    code, stderr, preflight, journal, _head = _push(
        tmp_path, extra={"PYFORGE_PREFLIGHT": "full"}
    )
    assert code == 0, stderr
    assert len(preflight) == 1, preflight
    assert preflight[0].split(" ", 1)[0] == "full"
    assert journal == []


def test_skip_alias_acts_as_off(tmp_path: Path) -> None:
    code, stderr, preflight, journal, _head = _push(
        tmp_path,
        extra={
            "PYFORGE_PREFLIGHT_SKIP": "1",
            "PYFORGE_PREFLIGHT_SKIP_REASON": "marshal",
        },
    )
    assert code == 0, stderr
    assert preflight == []
    assert len(journal) == 1, journal
    assert journal[0].split("\t")[3] == "marshal"


def test_an_unknown_value_refuses_the_push_and_names_the_three_values(
    tmp_path: Path,
) -> None:
    code, stderr, preflight, _journal, _head = _push(
        tmp_path, extra={"PYFORGE_PREFLIGHT": "sometimes"}
    )
    assert code != 0
    assert preflight == []
    for value in _VALUES:
        assert value in stderr


def test_a_red_touched_run_refuses_the_push(tmp_path: Path) -> None:
    code, stderr, preflight, _journal, _head = _push(
        tmp_path, extra={"FAKE_PREFLIGHT_EXIT": "1"}
    )
    assert code != 0
    assert len(preflight) == 1, preflight
    assert preflight[0].split(" ", 1)[0] == "touched"
    assert "red" in stderr.lower() or "refused" in stderr.lower()


def test_the_gate_off_keeps_the_full_scope_default(tmp_path: Path) -> None:
    """Fallback: with the gate off, the hook runs as before (full unless SCOPE is set)."""
    code, stderr, preflight, _journal, _head = _push(tmp_path, flag="off")
    assert code == 0, stderr
    assert len(preflight) == 1, preflight
    assert preflight[0].split(" ", 1)[0] == "full"
