"""The pre-push hook runs the full preflight scope for every push (steward Story 165.11, STEWRD-CAP-197; DW-steward-165-9-2).

The BMAD v7 move merged into ``main`` on 2026-12-18 (``abee5b826d``), and with it the hook lost its two cases for the
execution branch: a push of ``refs/heads/bmad-v7-execution-2026-12-11`` ran the ``touched`` scope (Story 165.11), and a
push of a branch bound for it (``git config branch.<name>.pyforge-base``, or its open pull request's base) exported
``PYFORGE_PREFLIGHT_BASE`` (Story 71.15). Now every push runs the ``full`` scope, the local gate ``AGENTS.md`` names
before any push, and the hook neither sets nor drops ``PYFORGE_PREFLIGHT_BASE``. A scope the pusher sets is kept, and one
below ``full`` is journaled the way ``PYFORGE_PREFLIGHT_SKIP`` is, in ``.steward/preflight-skips.log``. A fake ``pixi``
records the scope and the base each run gets, so no preflight runs here; each push is planted in both forms the hook
reads (git's stdin lines and pre-commit's ``PRE_COMMIT_*`` variables).
"""

from __future__ import annotations

import os
import shutil
import subprocess
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
HOOK = REPO_ROOT / "scripts" / "pre_push_preflight.sh"
# Story 241.4: with the pre-push gate on, an unset PYFORGE_PREFLIGHT runs touched.
# The branch the move was built on; the hook has no case for it any more, so it is data here.
EXECUTION = "refs/heads/bmad-v7-execution-2026-12-11"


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
    bases = tmp_path / "pixi-bases.txt"
    (fakebin / "pixi").write_text(
        f'#!/usr/bin/env bash\necho "${{PYFORGE_PREFLIGHT_SCOPE:-unset}} $*" >> "{calls}"\n'
        f'echo "${{PYFORGE_PREFLIGHT_BASE:-unset}} $*" >> "{bases}"\nexit 0\n',
        encoding="utf-8",
    )
    (fakebin / "pixi").chmod(0o755)
    # Story 71.15: a fake `gh` that records each call and answers an open pull request's base from FAKE_GH_PR_BASE
    # (unset: no pull request, as offline), so no test asks GitHub.
    gh_calls = tmp_path / "gh-calls.txt"
    (fakebin / "gh").write_text(
        f'#!/usr/bin/env bash\necho "$*" >> "{gh_calls}"\n'
        'if [ -n "${FAKE_GH_PR_BASE:-}" ]; then echo "$FAKE_GH_PR_BASE"; exit 0; fi\nexit 1\n',
        encoding="utf-8",
    )
    (fakebin / "gh").chmod(0o755)
    env["PATH"] = f"{fakebin}{os.pathsep}{env['PATH']}"
    return env


def _repo(tmp_path: Path, env: dict[str, str]) -> tuple[Path, str]:
    repo = tmp_path / "repo"
    subprocess.run(["git", "init", "-q", "-b", "main", str(repo)], check=True, env=env)
    subprocess.run(
        ["git", "-C", str(repo), "commit", "-q", "--allow-empty", "-m", "base"],
        check=True,
        env=env,
    )
    head = subprocess.run(
        ["git", "-C", str(repo), "rev-parse", "HEAD"],
        check=True,
        capture_output=True,
        text=True,
        env=env,
    ).stdout.strip()
    return repo, head


def _push(
    tmp_path: Path, remote_refs: list[str], *, form: str, scope: str | None = None
) -> tuple[str, list[str], str]:
    """Push ``remote_refs`` through the hook in ``form`` (``stdin`` or ``pre-commit``).

    Returns the scope pr-preflight got, the lines of the hook's journal and the pushed sha."""
    env = _env(tmp_path)
    repo, head = _repo(tmp_path, env)
    if scope is not None:
        env["PYFORGE_PREFLIGHT_SCOPE"] = scope
    stdin = ""
    if form == "stdin":
        stdin = "".join(f"{ref} {head} {ref} {'0' * 40}\n" for ref in remote_refs)
    else:
        env["PRE_COMMIT_REMOTE_BRANCH"] = remote_refs[0]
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
    assert proc.returncode == 0, proc.stderr
    runs = (tmp_path / "pixi-calls.txt").read_text(encoding="utf-8").splitlines()
    preflight = [line for line in runs if line.endswith(" pr-preflight")]
    assert len(preflight) == 1, runs
    journal = repo / ".steward" / "preflight-skips.log"
    lines = journal.read_text(encoding="utf-8").splitlines() if journal.exists() else []
    return preflight[0].split(" ", 1)[0], lines, head


def _preflight_scope(
    tmp_path: Path, remote_refs: list[str], *, form: str, scope: str | None = None
) -> str:
    """The scope pr-preflight got for a push of ``remote_refs`` through the hook in ``form``."""
    return _push(tmp_path, remote_refs, form=form, scope=scope)[0]


@pytest.mark.parametrize("form", ["stdin", "pre-commit"])
def test_a_push_of_the_old_execution_branch_runs_the_full_scope(
    tmp_path: Path, form: str
) -> None:
    assert _preflight_scope(tmp_path, [EXECUTION], form=form) == "touched"


@pytest.mark.parametrize("form", ["stdin", "pre-commit"])
def test_a_push_of_another_branch_runs_the_full_scope(
    tmp_path: Path, form: str
) -> None:
    assert (
        _preflight_scope(tmp_path, ["refs/heads/v7-w2-steward-i"], form=form) == "touched"
    )


def test_a_push_of_the_old_execution_branch_with_another_branch_runs_the_full_scope(
    tmp_path: Path,
) -> None:
    refs = [EXECUTION, "refs/heads/main"]
    assert _preflight_scope(tmp_path, refs, form="stdin") == "touched"


def test_a_scope_the_pusher_set_is_kept(tmp_path: Path) -> None:
    refs = ["refs/heads/v7-w2-steward-i"]
    env = _env(tmp_path)
    repo, head = _repo(tmp_path, env)
    env["PYFORGE_PREFLIGHT"] = "full"
    proc = subprocess.run(
        ["bash", str(HOOK)],
        check=False,
        cwd=repo,
        input=f"{refs[0]} {head} {refs[0]} {'0' * 40}\n",
        capture_output=True,
        text=True,
        env=env,
    )
    assert proc.returncode == 0, proc.stderr
    runs = (tmp_path / "pixi-calls.txt").read_text(encoding="utf-8").splitlines()
    preflight = [line for line in runs if line.endswith(" pr-preflight")]
    assert preflight[0].split(" ", 1)[0] == "full"


@pytest.mark.parametrize("form", ["stdin", "pre-commit"])
@pytest.mark.parametrize("ref", ["refs/heads/v7-w2-steward-i", EXECUTION])
def test_a_pusher_scope_below_full_is_kept_and_journaled(
    tmp_path: Path, form: str, ref: str
) -> None:
    scope, journal, _head = _push(tmp_path, [ref], form=form, scope="touched")
    assert scope == "touched"
    assert journal == []


def test_a_pusher_scope_below_full_on_a_mixed_push_is_journaled(
    tmp_path: Path,
) -> None:
    refs = [EXECUTION, "refs/heads/main"]
    scope, journal, _head = _push(tmp_path, refs, form="stdin", scope="touched")
    assert scope == "touched"
    assert journal == []


@pytest.mark.parametrize(
    ("refs", "scope"),
    [
        (["refs/heads/v7-w2-steward-i"], None),
        (["refs/heads/v7-w2-steward-i"], "touched"),
        ([EXECUTION], None),
        ([EXECUTION], "touched"),
    ],
)
def test_a_scope_that_lowers_nothing_leaves_no_journal_line(
    tmp_path: Path, refs: list[str], scope: str | None
) -> None:
    assert _push(tmp_path, refs, form="stdin", scope=scope)[1] == []


# --- the base a push's preflight reads its diff against: the hook leaves it alone (steward Story 71.15 until 2026-12-18) ---

EXECUTION_BASE = EXECUTION.removeprefix("refs/heads/")
BRANCH = "v7-build-steward-71-15"


def _push_base(
    tmp_path: Path,
    remote_refs: list[str],
    *,
    form: str,
    pr_base: str | None = None,
    config_base: str | None = None,
    inherited: str | None = None,
) -> tuple[str, list[str], str]:
    """Push ``remote_refs`` through the hook; returns the ``PYFORGE_PREFLIGHT_BASE`` pr-preflight got (``unset`` when
    none), the fake ``gh``'s calls and the hook's stderr. ``pr_base`` is the base of the branch's open pull request as
    the fake ``gh`` answers it, ``config_base`` the repository's ``branch.<name>.pyforge-base`` for the first ref's
    branch, ``inherited`` a base the pusher's environment carries."""
    env = _env(tmp_path)
    repo, head = _repo(tmp_path, env)
    if pr_base is not None:
        env["FAKE_GH_PR_BASE"] = pr_base
    if inherited is not None:
        env["PYFORGE_PREFLIGHT_BASE"] = inherited
    if config_base is not None:
        name = remote_refs[0].removeprefix("refs/heads/")
        subprocess.run(
            [
                "git",
                "-C",
                str(repo),
                "config",
                f"branch.{name}.pyforge-base",
                config_base,
            ],
            check=True,
            env=env,
        )
    stdin = ""
    if form == "stdin":
        stdin = "".join(f"{ref} {head} {ref} {'0' * 40}\n" for ref in remote_refs)
    else:
        env["PRE_COMMIT_REMOTE_BRANCH"] = remote_refs[0]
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
    assert proc.returncode == 0, proc.stderr
    runs = (tmp_path / "pixi-bases.txt").read_text(encoding="utf-8").splitlines()
    preflight = [line for line in runs if line.endswith(" pr-preflight")]
    assert len(preflight) == 1, runs
    gh_log = tmp_path / "gh-calls.txt"
    gh_calls = (
        gh_log.read_text(encoding="utf-8").splitlines() if gh_log.exists() else []
    )
    return preflight[0].split(" ", 1)[0], gh_calls, proc.stderr


@pytest.mark.parametrize("form", ["stdin", "pre-commit"])
@pytest.mark.parametrize(
    ("pr_base", "config_base"),
    [
        (None, None),  # no pull request, or GitHub cannot be asked
        ("main", None),  # a pull request into main
        (EXECUTION_BASE, None),  # a pull request into the old execution branch
        (None, EXECUTION_BASE),  # a branch whose config names the old execution branch
        (EXECUTION_BASE, EXECUTION_BASE),
        (EXECUTION_BASE, "main"),
    ],
)
def test_a_branch_bound_for_the_old_execution_branch_runs_against_main_and_asks_nobody(
    tmp_path: Path, form: str, pr_base: str | None, config_base: str | None
) -> None:
    base, gh_calls, stderr = _push_base(
        tmp_path,
        [f"refs/heads/{BRANCH}"],
        form=form,
        pr_base=pr_base,
        config_base=config_base,
    )
    assert base == "unset"
    assert gh_calls == []
    assert "is bound for" not in stderr


def test_a_push_of_two_branches_sets_no_base(tmp_path: Path) -> None:
    refs = [f"refs/heads/{BRANCH}", "refs/heads/other"]
    base, gh_calls, _stderr = _push_base(
        tmp_path, refs, form="stdin", pr_base=EXECUTION_BASE, config_base=EXECUTION_BASE
    )
    assert base == "unset"
    assert gh_calls == []


@pytest.mark.parametrize("form", ["stdin", "pre-commit"])
@pytest.mark.parametrize("ref", ["refs/heads/main", EXECUTION, f"refs/heads/{BRANCH}"])
@pytest.mark.parametrize("inherited", ["main", EXECUTION_BASE])
def test_a_base_the_pusher_set_is_kept_on_every_push(
    tmp_path: Path, form: str, ref: str, inherited: str
) -> None:
    base, gh_calls, stderr = _push_base(
        tmp_path, [ref], form=form, config_base=EXECUTION_BASE, inherited=inherited
    )
    assert base == inherited
    assert gh_calls == []
    assert "dropped" not in stderr
