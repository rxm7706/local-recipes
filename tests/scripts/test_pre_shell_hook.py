"""`.agents/hooks/pre-shell.py` -- the Guild session guardrails (steward Story
63.3, STEWRD-CAP-5).

Runs under `pixi run -e pyforge-ci pyforge-doctor-scripts-test` (`pytest
tests/scripts -q`), the pure-stdlib leg -- the hook itself is stdlib-only by
design, so this is the right home for its tests (the hook is repo-level, not
a station package).

Two layers:
  * a dynamically-loaded copy of the module, for the
    governance/closed-list invariant against the REAL repo's
    `docs/governance/guild-roster.json`;
  * the script run as `python pre-shell.py` runs it, feeding realistic
    Claude Code / Cursor / Antigravity hook JSON on stdin against a synthetic
    throwaway git repo (whose cwd-local roster is often intentionally stale),
    for every rule's actual match/no-match behavior (including git
    branch/worktree state, which the real checkout's branch and
    worktree-ness must not leak into). Denial rules and protected-ref
    prefixes come from the hook script's own tree (Story 85.9), not cwd.
    Since steward Stories 117.37 and 117.56 nearly every such run is
    in-process (`_run`, `_hook_child`), and
    `test_in_process_runs_match_the_real_process` holds it to a real
    interpreter; that test, the failed-import test and
    `test_158_1_unknown_payload_with_a_prefixed_name_fails_closed` still start
    one.
"""
from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import os
import re
import shlex
import shutil
import signal
import subprocess
import sys
import time
import tomllib
import types
from pathlib import Path
from typing import Any, Optional

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
HOOK = REPO_ROOT / ".agents" / "hooks" / "pre-shell.py"
REAL_ROSTER = REPO_ROOT / "docs" / "governance" / "guild-roster.json"

# Cwd-local roster in fake_repo omits ids the real hook still enforces (85.9).
_CWD_ROSTER_OMIT_IDS = frozenset(
    {
        "pixi-add-or-update",
        "outward-git-push",
        "outward-github-write",
        "outward-mcp-submission",
        "outward-package-submission",
    }
)


# --------------------------------------------------------------------------
# In-process module load (for the governance invariant only).
# --------------------------------------------------------------------------


def _load_module():
    spec = importlib.util.spec_from_file_location("pre_shell_hook_under_test", HOOK)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module  # dataclasses needs this in sys.modules to resolve
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def hook_module():
    return _load_module()


def test_matchers_match_the_real_declared_session_denials_exactly(hook_module) -> None:
    """The closed list: every declared id has exactly one matcher, and every
    matcher has exactly one declared id -- checked against the REAL repo
    file, not a fixture copy."""
    real = json.loads(REAL_ROSTER.read_text(encoding="utf-8"))
    declared = {rule["id"] for rule in real["session_denials"]}
    assert set(hook_module.MATCHERS) == declared


def test_load_denial_rules_succeeds_against_the_real_repo(hook_module) -> None:
    rules = hook_module.load_denial_rules(REPO_ROOT)
    assert set(rules) == set(hook_module.MATCHERS)


def test_split_subcommands_recurses_into_bash_dash_c(hook_module) -> None:
    chunks = hook_module.split_subcommands('echo hi && bash -c "npx cowsay hi"')
    assert ["echo", "hi"] in chunks
    assert ["bash", "-c", "npx cowsay hi"] in chunks
    assert ["npx", "cowsay", "hi"] in chunks


# --------------------------------------------------------------------------
# Subprocess-level fixtures: a synthetic repo, isolated from the real one.
# --------------------------------------------------------------------------

_PIXI_TOML = """\
[feature.guild-tasks.tasks.detectors-ci]
cmd = "echo detectors-ci"

[feature.guild-tasks.tasks.story-status-check]
cmd = "echo story-status-check"

[feature.guild-tasks.tasks.mypy]
cmd = "echo mypy"

[feature.local-recipes.tasks.recipe-build]
cmd = "echo recipe-build"

[feature.local-recipes.tasks.resolve-name]
cmd = "echo resolve-name"
"""


def _write_fixture_roster(
    dest: Path,
    *,
    roster_override: Optional[dict[str, Any]] = None,
    omit_session_denial_ids: frozenset[str] = frozenset(),
) -> None:
    real = json.loads(REAL_ROSTER.read_text(encoding="utf-8"))
    dest.parent.mkdir(parents=True, exist_ok=True)
    denials = [rule for rule in real["session_denials"] if rule["id"] not in omit_session_denial_ids]
    payload: dict[str, Any] = {
        "roots": real.get("roots", {}),
        "session_denials": denials,
        "protected_refs": real.get("protected_refs", []),
    }
    if roster_override:
        payload.update(roster_override)
    dest.write_text(json.dumps(payload), encoding="utf-8")


def _real_session_denial_reason(rule_id: str) -> str:
    real = json.loads(REAL_ROSTER.read_text(encoding="utf-8"))
    for rule in real["session_denials"]:
        if rule["id"] == rule_id:
            return str(rule["reason"])
    raise KeyError(rule_id)


def _real_protected_ref_deletion_reason() -> str:
    real = json.loads(REAL_ROSTER.read_text(encoding="utf-8"))
    for rule in real["session_denials"]:
        if rule["id"] == "protected-ref-deletion":
            return str(rule["reason"])
    raise KeyError("protected-ref-deletion")


def _git(args: list[str], cwd: Path) -> None:
    subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True)


@pytest.fixture()
def fake_repo(tmp_path: Path) -> Path:
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(["init", "-q"], repo)
    _git(["symbolic-ref", "HEAD", "refs/heads/main"], repo)
    _git(["config", "user.email", "test@example.com"], repo)
    _git(["config", "user.name", "Test"], repo)
    (repo / "pixi.toml").write_text(_PIXI_TOML, encoding="utf-8")
    _write_fixture_roster(
        repo / "docs" / "governance" / "guild-roster.json",
        omit_session_denial_ids=_CWD_ROSTER_OMIT_IDS,
    )
    scripts_dir = repo / "scripts"
    scripts_dir.mkdir()
    shutil.copy(REPO_ROOT / "scripts" / "commit_msg_hook.py", scripts_dir / "commit_msg_hook.py")
    (repo / "src").mkdir()
    (repo / "src" / "foo.py").write_text("print('hi')\n", encoding="utf-8")
    (repo / "subdir").mkdir()
    _git(["remote", "add", "origin", "https://github.com/rxm7706/local-recipes.git"], repo)
    _git(["add", "-A"], repo)
    _git(["commit", "-q", "-m", "init"], repo)
    return repo


@pytest.fixture()
def fake_worktree(fake_repo: Path, tmp_path: Path) -> Path:
    wt = tmp_path / "repo-wt"
    _git(["worktree", "add", "-q", "-b", "feature-x", str(wt)], fake_repo)
    return wt


def _track_file(repo: Path, rel: str, content: str = "x: 1\n") -> Path:
    path = repo / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    _git(["add", rel], repo)
    _git(["commit", "-q", "-m", f"add {rel}"], repo)
    return path


# --------------------------------------------------------------------------
# Hook invocation helpers.
# --------------------------------------------------------------------------


def _hook_env(env_extra: Optional[dict[str, str]]) -> dict[str, str]:
    env = dict(os.environ)
    env.pop("BMAD_ACTIVE_PROJECT", None)
    # The writer lock reads the flag tree these name (Story 121.4); each test says its own.
    env.pop("PYFORGE_FLAGS_PATH", None)
    env.pop("PYFORGE_ENVIRONMENT", None)
    # The loop-home guard reads the override through pyforge-core's resolver (Story 158.6); each test says its own.
    env.pop("BMAD_LOOP_HOME_ROOT", None)
    if env_extra:
        env.update(env_extra)
    return env


def _run(
    payload: dict[str, Any],
    cwd: Path,
    env_extra: Optional[dict[str, str]] = None,
    *,
    hook_path: Path = HOOK,
) -> subprocess.CompletedProcess:
    """Run the hook on one tool call, in this process, as `python pre-shell.py` would run it.

    Steward Story 117.37 (STEWRD-CAP-175): a fresh interpreter per case cost about 57 ms, and this
    file makes about 600 calls; the same compiled script run in-process takes about 4 ms. Each call gets what a
    fresh process gets: a new `__main__` module (so no cache survives), the tool call's cwd, environment, stdin
    and argv, the script's directory first on `sys.path`, and its exit code -- the `__main__` block's
    `sys.exit(main())`, or 2 from its own exception handler. The process state is restored after, and modules
    the call imported are dropped. `test_in_process_runs_match_the_real_process` holds the two to each other.

    Steward Story 117.56's review: `sys.path` is the one a real interpreter starts with under the call's
    environment (`_real_sys_path`), never this test process's own (a conftest's source paths), and no `pyforge`
    module this process imported is visible, so the hook's `_core_module` finds pyforge-core exactly as a real
    interpreter does -- installed, from its own tree's source, or not at all (exit 2).
    """
    return _run_in_process(payload, cwd, _hook_env(env_extra), hook_path)


def _run_process(
    payload: dict[str, Any],
    cwd: Path,
    env_extra: Optional[dict[str, str]] = None,
    *,
    hook_path: Path = HOOK,
) -> subprocess.CompletedProcess:
    """The hook in a real interpreter, as Claude Code and Cursor run it."""
    return subprocess.run(
        [sys.executable, str(hook_path)],
        input=json.dumps(payload),
        cwd=str(cwd),
        env=_hook_env(env_extra),
        capture_output=True,
        text=True,
        timeout=15,
    )


def _run_process_code(code: str, cwd: Path, env_extra: Optional[dict[str, str]] = None) -> str:
    """What a real interpreter prints for ``code`` in the cwd and environment `_run_process` gives the hook (with
    ``cwd``, not the script's directory, first on its path)."""
    return subprocess.run(
        [sys.executable, "-c", code],
        cwd=str(cwd),
        env=_hook_env(env_extra),
        capture_output=True,
        text=True,
        check=True,
        timeout=15,
    ).stdout


_HOOK_CODE: dict[Path, Any] = {}
#: The variables that change the `sys.path` a fresh interpreter starts with. A user site directory under a test's
#: own `HOME` would change it too; no test makes one.
_SYS_PATH_ENV = ("PYTHONPATH", "PYTHONSAFEPATH", "PYTHONHOME", "PYTHONNOUSERSITE", "PYTHONUSERBASE", "PYTHONPLATLIBDIR")
_REAL_SYS_PATH: dict[tuple[Optional[str], ...], tuple[bool, list[str]]] = {}


def _real_sys_path(env: dict[str, str], cwd: Path, hook_path: Path) -> list[str]:
    """The `sys.path` `python <hook_path>` starts with under ``env`` and ``cwd``: asked of a real interpreter once per
    environment, then the script's directory first unless safe-path is on (Story 117.56's review)."""
    key = tuple(env.get(name) for name in _SYS_PATH_ENV) + ((str(cwd),) if env.get("PYTHONPATH") else ())
    found = _REAL_SYS_PATH.get(key)
    if found is None:
        probe = subprocess.run(
            [sys.executable, "-c", "import json, sys; print(json.dumps([sys.flags.safe_path, sys.path]))"],
            cwd=str(cwd),
            env=env,
            capture_output=True,
            text=True,
            check=True,
            timeout=15,
        )
        safe, path = json.loads(probe.stdout)
        found = _REAL_SYS_PATH[key] = (bool(safe), path if safe else path[1:])
    safe, rest = found
    return list(rest) if safe else [str(hook_path.parent), *rest]


def _run_in_process(
    payload: dict[str, Any], cwd: Path, env: dict[str, str], hook_path: Path
) -> subprocess.CompletedProcess:
    code = _HOOK_CODE.get(hook_path)
    if code is None:
        code = _HOOK_CODE[hook_path] = compile(hook_path.read_bytes(), str(hook_path), "exec")
    hook_sys_path = _real_sys_path(env, cwd, hook_path)
    module = types.ModuleType("__main__")
    module.__file__ = str(hook_path)
    stdout, stderr = io.StringIO(), io.StringIO()
    saved_env, saved_cwd = dict(os.environ), os.getcwd()
    saved_path, saved_argv, saved_stdin = list(sys.path), list(sys.argv), sys.stdin
    saved_stdout, saved_stderr = sys.stdout, sys.stderr
    saved_modules = dict(sys.modules)
    returncode = 0
    try:
        os.environ.clear()
        os.environ.update(env)
        os.chdir(cwd)
        sys.path[:] = hook_sys_path
        for name in [name for name in sys.modules if name == "pyforge" or name.startswith("pyforge.")]:
            del sys.modules[name]
        sys.argv = [str(hook_path)]
        sys.stdin = io.StringIO(json.dumps(payload))
        sys.modules["__main__"] = module
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            try:
                exec(code, module.__dict__)
            except SystemExit as exit_:
                if exit_.code is None or isinstance(exit_.code, int):
                    returncode = exit_.code or 0
                else:
                    print(exit_.code, file=sys.stderr)
                    returncode = 1
    finally:
        # Story 117.56's reviews: `_hook_child`'s watchdog does not land half-way through the restore. SIGALRM is
        # blocked while it runs, so a timer that fires then is delivered after it. One that fired just before raises
        # out of the blocking call itself (with SIGALRM already blocked); the restore still runs, then SIGALRM is
        # unblocked.
        mask: Optional[set[signal.Signals]] = None
        try:
            mask = signal.pthread_sigmask(signal.SIG_BLOCK, {signal.SIGALRM})
        finally:
            try:
                sys.modules.clear()
                sys.modules.update(saved_modules)
                sys.stdin, sys.argv, sys.path[:] = saved_stdin, saved_argv, saved_path
                sys.stdout, sys.stderr = saved_stdout, saved_stderr
                os.chdir(saved_cwd)
                os.environ.clear()
                os.environ.update(saved_env)
            finally:
                if mask is None:
                    signal.pthread_sigmask(signal.SIG_UNBLOCK, {signal.SIGALRM})
                else:
                    signal.pthread_sigmask(signal.SIG_SETMASK, mask)
    return subprocess.CompletedProcess([sys.executable, str(hook_path)], returncode, stdout.getvalue(), stderr.getvalue())


def _install_hook_copy(repo: Path) -> Path:
    dest = repo / ".agents" / "hooks" / "pre-shell.py"
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(HOOK, dest)
    return dest


def _claude_bash(command: str, cwd: Path) -> dict[str, Any]:
    return {
        "hook_event_name": "PreToolUse",
        "tool_name": "Bash",
        "tool_input": {"command": command},
        "cwd": str(cwd),
    }


def _claude_write(file_path: str, cwd: Path) -> dict[str, Any]:
    return {
        "hook_event_name": "PreToolUse",
        "tool_name": "Write",
        "tool_input": {"file_path": file_path, "content": "x"},
        "cwd": str(cwd),
    }


def _cursor_bash(command: str, cwd: Path) -> dict[str, Any]:
    return {"hook_event_name": "beforeShellExecution", "command": command, "cwd": str(cwd)}


def _cursor_after_edit(file_path: str, cwd: Path) -> dict[str, Any]:
    return {
        "hook_event_name": "afterFileEdit",
        "file_path": file_path,
        "edits": [{"old_string": "a", "new_string": "b"}],
        "cwd": str(cwd),
    }


def _claude_deny_reason(result: subprocess.CompletedProcess) -> Optional[str]:
    out = result.stdout.strip()
    if not out:
        return None
    data = json.loads(out)
    hso = data.get("hookSpecificOutput", {})
    return hso.get("permissionDecisionReason") if hso.get("permissionDecision") == "deny" else None


def _cursor_deny_reason(result: subprocess.CompletedProcess) -> Optional[str]:
    out = result.stdout.strip()
    if not out:
        return None
    data = json.loads(out)
    return data.get("user_message") if data.get("permission") == "deny" else None


# --------------------------------------------------------------------------
# Rule 2: adhoc-package-install
# --------------------------------------------------------------------------


@pytest.mark.parametrize(
    "command",
    [
        "pip install requests",
        "uv pip install requests",
        "conda install -y numpy",
        "mamba install -y numpy",
        "micromamba install -y numpy",
        "npx cowsay hi",
        "./node_modules/.bin/npx cowsay hi",
        "/usr/bin/npx cowsay hi",
        "python -m pip install requests",
        "python3.14 -m pip install requests",
        # Steward Story 165.8: every npx form but the three the roster names, a versioned one among them, and the
        # Skills CLI's own aliases (`i`, `experimental_install`, `upgrade`; `skills` 1.9.1, the locked copy).
        "npx skills@1.9.1 add pyforge-atlas",
        "npx skills@latest update",
        "npx skills install",
        "npx skills install --no-frozen-lockfile",
        "npx skills install --frozen-lockfile --no-frozen-lockfile",
        "npx skills i --frozen-lockfile",
        "npx skills experimental_install --frozen-lockfile",
        "npx skills upgrade",
        "npx skills remove pyforge-atlas",
        "npx skills",
    ],
)
def test_adhoc_install_denied(fake_repo: Path, command: str) -> None:
    result = _run(_claude_bash(command, fake_repo), fake_repo)
    assert _claude_deny_reason(result) == _real_session_denial_reason("adhoc-package-install")


@pytest.mark.parametrize(
    "command",
    [
        "npx skills add pyforge-atlas",
        # Steward Story 165.8 (operator ruling 2026-12-07 (ab), 'Allow both'): a restore from skills-lock.json that
        # may not change it, and an update; skill-lock-check judges what an update leaves.
        "npx skills install --frozen-lockfile",
        "npx --yes skills install --frozen-lockfile",
        "npx skills install --frozen-lockfile -a claude-code",
        "npx skills update",
        "npx skills update pyforge-atlas -p -y",
    ],
)
def test_the_skills_cli_forms_the_roster_names_are_allowed(fake_repo: Path, command: str) -> None:
    result = _run(_claude_bash(command, fake_repo), fake_repo)
    assert result.returncode == 0
    assert result.stdout.strip() == ""


# --------------------------------------------------------------------------
# Rule 3: pixi-add-or-update
# --------------------------------------------------------------------------


@pytest.mark.parametrize("command", ["pixi add numpy", "pixi update"])
def test_pixi_add_or_update_denied(fake_repo: Path, command: str) -> None:
    result = _run(_claude_bash(command, fake_repo), fake_repo)
    reason = _claude_deny_reason(result)
    assert reason == _real_session_denial_reason("pixi-add-or-update")


def test_pixi_task_add_allowed(fake_repo: Path) -> None:
    result = _run(_claude_bash("pixi task add foo 'echo hi'", fake_repo), fake_repo)
    assert result.returncode == 0
    assert result.stdout.strip() == ""


# --------------------------------------------------------------------------
# steward-deploy-nic-up-yes (Story 118.8, STEWRD-CAP-176)
# --------------------------------------------------------------------------


@pytest.mark.parametrize(
    "command",
    [
        "pyforge steward deploy nic up --config src/platform/deploy/nic/my-nebari-hetzner.yaml --yes",
        "pixi run -e pyforge-steward pyforge steward deploy nic up -f cfg.yaml --yes",
        "steward deploy nic up --yes --config cfg.yaml",
        # argparse abbreviations, other entry points and wrapped shells (Story 118.8 review)
        "pyforge steward deploy nic up -f cfg.yaml --y",
        "pyforge steward deploy nic up -f cfg.yaml --ye",
        "pyforge steward deploy nic up -f cfg.yaml --yes=true",
        "python -m pyforge.steward deploy nic up --yes -f cfg.yaml",
        ".pixi/envs/pyforge-steward/bin/steward deploy nic up --yes -f cfg.yaml",
        "sh -lc 'pyforge steward deploy nic up -f cfg.yaml --yes'",
        "env FOO=1 bash -c 'pyforge steward deploy nic up -f cfg.yaml --yes'",
        "timeout 3600 bash -c 'pyforge steward deploy nic up -f cfg.yaml --yes'",
        "nohup bash -c 'pyforge steward deploy nic up -f cfg.yaml --yes'",
        "bash --login -c 'pyforge steward deploy nic up -f cfg.yaml --yes'",
        "bash -o pipefail -c 'pyforge steward deploy nic up -f cfg.yaml --yes'",
        "env -u FOO bash -c 'pyforge steward deploy nic up -f cfg.yaml --yes'",
        "(pyforge steward deploy nic up -f cfg.yaml --yes)",
        "out=$(pyforge steward deploy nic up -f cfg.yaml --yes)",
        "pyforge steward deploy nic up -f cfg.yaml --yes>up.log",
    ],
)
def test_deploy_nic_up_yes_denied(fake_repo: Path, command: str) -> None:
    result = _run(_claude_bash(command, fake_repo), fake_repo)
    assert result.returncode == 0
    assert _claude_deny_reason(result) == _real_session_denial_reason("steward-deploy-nic-up-yes")


@pytest.mark.parametrize(
    "command",
    [
        "pyforge steward deploy nic up --config src/platform/deploy/nic/my-nebari-local.yaml",
        "pyforge steward deploy nic validate --config cfg.yaml",
        "pyforge steward deploy nic down --config cfg.yaml",
        "pyforge steward ci pause --yes test-linux",
        "pyforge steward deploy nic up -f cfg.yaml --yaml-out x",
    ],
)
def test_deploy_nic_without_up_yes_allowed(fake_repo: Path, command: str) -> None:
    result = _run(_claude_bash(command, fake_repo), fake_repo)
    assert result.returncode == 0
    assert _claude_deny_reason(result) != _real_session_denial_reason("steward-deploy-nic-up-yes")


# --------------------------------------------------------------------------
# Rule 5: git-commit-guardrail
# --------------------------------------------------------------------------


def test_git_commit_denied_on_primary_checkout(fake_repo: Path) -> None:
    result = _run(_claude_bash('git commit -m "fix: something"', fake_repo), fake_repo)
    reason = _claude_deny_reason(result)
    assert reason is not None
    assert "primary checkout" in reason or "main" in reason


def test_git_commit_allowed_in_worktree_off_main_clean_message(fake_worktree: Path) -> None:
    result = _run(_claude_bash('git commit -m "fix: something"', fake_worktree), fake_worktree)
    assert result.returncode == 0
    assert result.stdout.strip() == ""


def test_git_commit_denied_for_co_authored_by(fake_worktree: Path) -> None:
    command = 'git commit -m "fix: something" -m "Co-Authored-By: Claude <noreply@anthropic.com>"'
    result = _run(_claude_bash(command, fake_worktree), fake_worktree)
    reason = _claude_deny_reason(result)
    assert reason is not None
    assert "Co-Authored-By" in reason or "attribution" in reason


def test_git_commit_denied_for_ai_attribution_line(fake_worktree: Path) -> None:
    command = (
        'git commit -m "fix: something" '
        '-m "Generated with [Claude Code](https://claude.com/claude-code)"'
    )
    result = _run(_claude_bash(command, fake_worktree), fake_worktree)
    assert _claude_deny_reason(result) is not None


def test_git_commit_denied_for_bundled_dash_am_attribution(fake_worktree: Path) -> None:
    """`-am` (bundled `-a` + `-m`) must be recognized the same as bare `-m`."""
    command = (
        'git commit -am "fix: something\n\n'
        'Co-Authored-By: Claude <noreply@anthropic.com>"'
    )
    result = _run(_claude_bash(command, fake_worktree), fake_worktree)
    reason = _claude_deny_reason(result)
    assert reason is not None
    assert "Co-Authored-By" in reason or "attribution" in reason


def test_git_commit_denied_for_heredoc_embedded_attribution(fake_worktree: Path) -> None:
    """A quoted, multi-line `-m` argument (e.g. `-m "$(cat <<'EOF' ... EOF)"`)
    must not be shattered by the `;`/newline separator split before the
    attribution line inside it is ever seen."""
    command = (
        "git commit -m \"$(cat <<'EOF'\n"
        "fix: something\n"
        "\n"
        "Co-Authored-By: Claude <noreply@anthropic.com>\n"
        "EOF\n"
        ')"'
    )
    result = _run(_claude_bash(command, fake_worktree), fake_worktree)
    reason = _claude_deny_reason(result)
    assert reason is not None
    assert "Co-Authored-By" in reason or "attribution" in reason


# --------------------------------------------------------------------------
# Rule 6: gh-pr-merge-squash
# --------------------------------------------------------------------------


def test_gh_pr_merge_squash_denied(fake_repo: Path) -> None:
    result = _run(_claude_bash("gh pr merge 123 --squash", fake_repo), fake_repo)
    assert _claude_deny_reason(result) is not None


def test_gh_pr_merge_dashmerge_allowed(fake_repo: Path) -> None:
    result = _run(_claude_bash("gh pr merge 123 --merge", fake_repo), fake_repo)
    assert result.returncode == 0
    assert result.stdout.strip() == ""


# --------------------------------------------------------------------------
# Rule 6b: gh-pr-merge-admin (steward Story 155.5, ruling D20 of 2026-11-29)
# --------------------------------------------------------------------------


@pytest.mark.parametrize(
    "command",
    [
        "gh pr merge 1 --admin",
        "gh pr merge --admin 1 --merge",
        "gh pr merge 1 --merge --admin=true",
        "gh -R rxm7706/local-recipes pr merge 1 --merge --admin",
    ],
)
def test_gh_pr_merge_admin_denied(fake_repo: Path, command: str) -> None:
    """An admin merge bypasses the required checks the ruleset names; the sanctioned form is `--merge` once green."""
    result = _run(_claude_bash(command, fake_repo), fake_repo)
    assert result.returncode == 0
    assert _claude_deny_reason(result) == _real_rule_reason("gh-pr-merge-admin")


@pytest.mark.parametrize("command", ["gh pr merge 1 --merge", "gh pr merge 1 --merge --admin=false", "gh pr view 1 --admin"])
def test_gh_pr_merge_without_admin_allowed(fake_repo: Path, command: str) -> None:
    result = _run(_claude_bash(command, fake_repo), fake_repo)
    assert result.returncode == 0
    assert result.stdout.strip() == ""


def test_gh_pr_merge_admin_reason_names_the_sanctioned_form() -> None:
    reason = _real_rule_reason("gh-pr-merge-admin")
    assert "gh pr merge <n> --merge" in reason and "--admin" in reason


# --------------------------------------------------------------------------
# Rule 7: gh-pr-create-missing-repo
# --------------------------------------------------------------------------


def test_gh_pr_create_without_repo_denied(fake_repo: Path) -> None:
    result = _run(_claude_bash('gh pr create --title x --body y', fake_repo), fake_repo)
    assert _claude_deny_reason(result) is not None


@pytest.mark.parametrize(
    "command",
    [
        "gh pr create --repo rxm7706/local-recipes --title x --body y",
        "gh pr create --repo=rxm7706/local-recipes --title x --body y",
    ],
)
def test_gh_pr_create_with_repo_allowed(fake_repo: Path, command: str) -> None:
    result = _run(_claude_bash(command, fake_repo), fake_repo)
    assert result.returncode == 0
    assert result.stdout.strip() == ""


# --------------------------------------------------------------------------
# Rule 8: uv-run-outside-repo-root
# --------------------------------------------------------------------------


def test_uv_run_at_repo_root_allowed(fake_repo: Path) -> None:
    result = _run(_claude_bash("uv run pytest", fake_repo), fake_repo)
    assert result.returncode == 0
    assert result.stdout.strip() == ""


def test_uv_run_outside_repo_root_denied(fake_repo: Path) -> None:
    subdir = fake_repo / "subdir"
    result = _run(_claude_bash("uv run pytest", subdir), subdir)
    assert _claude_deny_reason(result) is not None


# --------------------------------------------------------------------------
# Rule 9: spec-surface-bare-write-baseline
# --------------------------------------------------------------------------


def test_spec_surface_bare_write_baseline_denied(fake_repo: Path) -> None:
    result = _run(
        _claude_bash("python scripts/spec_surface_check.py --write-baseline", fake_repo),
        fake_repo,
    )
    assert _claude_deny_reason(result) is not None


def test_spec_surface_scoped_write_baseline_allowed(fake_repo: Path) -> None:
    command = (
        "python scripts/spec_surface_check.py --write-baseline "
        "--spec pyforge-steward/spec-63-3-one-deny-list-one-hook"
    )
    result = _run(_claude_bash(command, fake_repo), fake_repo)
    assert result.returncode == 0
    assert result.stdout.strip() == ""


def test_spec_surface_module_invocation_bare_write_baseline_denied(fake_repo: Path) -> None:
    """`python -m scripts.spec_surface_check` (no `.py` suffix) must be
    recognized the same as the file-path invocation."""
    result = _run(
        _claude_bash("python -m scripts.spec_surface_check --write-baseline", fake_repo),
        fake_repo,
    )
    assert _claude_deny_reason(result) is not None


# --------------------------------------------------------------------------
# Rule 10: direct-write-governed-path (Edit/Write only)
# --------------------------------------------------------------------------


#: Steward Story 165.8: the store's archive of the v6 records, an archived `SPEC.md` in it, and the id map.
_STORE = Path("_bmad-output") / "program-pyforge"
_ARCHIVED_SPEC = _STORE / "tickets" / "initiative-pyforge-x" / "archive-v6" / "specs" / "spec-y" / "SPEC.md"
_ID_MAP = Path("docs") / "foundry" / "capability-id-map.yaml"


def test_direct_write_to_an_archived_spec_md_denied(fake_repo: Path) -> None:
    result = _run(_claude_write(str(fake_repo / _ARCHIVED_SPEC), fake_repo), fake_repo)
    assert _claude_deny_reason(result) == _real_rule_reason("direct-write-governed-path", "archive")


def test_direct_write_to_any_file_of_an_archive_denied(fake_repo: Path) -> None:
    target = fake_repo / _STORE / "tickets" / "initiative-pyforge-x" / "archive-v6" / "epics.md"
    result = _run(_claude_write(str(target), fake_repo), fake_repo)
    assert _claude_deny_reason(result) == _real_rule_reason("direct-write-governed-path", "archive")


def test_direct_write_to_the_capability_id_map_denied(fake_repo: Path) -> None:
    _track_file(fake_repo, _ID_MAP.as_posix(), "maps: {}\n")
    result = _run(_claude_write(str(fake_repo / _ID_MAP), fake_repo), fake_repo)
    assert _claude_deny_reason(result) == _real_rule_reason("direct-write-governed-path", "id_map")


def test_direct_write_to_an_archive_folder_outside_the_store_allowed(fake_repo: Path) -> None:
    result = _run(_claude_write(str(fake_repo / "docs" / "archive-v6" / "SPEC.md"), fake_repo), fake_repo)
    assert result.returncode == 0
    assert result.stdout.strip() == ""


_TICKET_DIR = _STORE / "tickets" / "initiative-pyforge-x"
_TICKET = _TICKET_DIR / "initiative-pyforge-x.md"
_TICKET_TEXT = (
    "---\ntitle: x\n---\n\n# pyforge-x\n\n## Requirements\n\n- XSTN-CAP-1: the old intent. Success: it holds.\n\n"
    "## Constraints\n\n- XSTN-AD-1: the old rule.\n\n## Notes\n\nfree text\n"
)
_MEMLOG_TEXT = "---\ntopic: pyforge-x\n---\n\n- (event by claude) the fold carried the Spec\n"


def _ticket_store(repo: Path) -> Path:
    """A committed initiative ticket of the store with its `.memlog.md`, as the fold leaves one, on the writer (the
    flag tree names this checkout the root of record, so the writer lock over the store allows the write)."""
    _flag_tree(repo / "src" / "platform" / "config", "local-recipes")
    _track_file(repo, (_TICKET_DIR / ".memlog.md").as_posix(), _MEMLOG_TEXT)
    return _track_file(repo, _TICKET.as_posix(), _TICKET_TEXT)


def _claude_edit(file_path: Path, old: str, new: str, cwd: Path) -> dict[str, Any]:
    return {
        "hook_event_name": "PreToolUse",
        "tool_name": "Edit",
        "tool_input": {"file_path": str(file_path), "old_string": old, "new_string": new},
        "cwd": str(cwd),
    }


def _append_decision(repo: Path, line: str = "- (decision by user) XSTN-CAP-1 reads the new intent\n") -> None:
    memlog = repo / _TICKET_DIR / ".memlog.md"
    memlog.write_text(memlog.read_text(encoding="utf-8") + line, encoding="utf-8")


@pytest.mark.parametrize(
    ("old", "new"),
    [("the old intent", "the new intent"), ("the old rule", "the new rule"), ("- XSTN-CAP-1:", "- XSTN-CAP-2:")],
)
def test_a_hand_edit_of_a_requirement_or_invariant_line_with_no_decision_first_is_denied(
    fake_repo: Path, old: str, new: str
) -> None:
    """Operator ruling 2026-12-06 (n), 'Through bmad-agent-po (Recommended)'."""
    ticket = _ticket_store(fake_repo)
    result = _run(_claude_edit(ticket, old, new, fake_repo), fake_repo)
    assert _claude_deny_reason(result) == _real_rule_reason("direct-write-governed-path", "container_ticket")


def test_the_same_edit_after_its_decision_is_appended_to_the_memlog_is_allowed(fake_repo: Path) -> None:
    ticket = _ticket_store(fake_repo)
    _append_decision(fake_repo)
    result = _run(_claude_edit(ticket, "the old intent", "the new intent", fake_repo), fake_repo)
    assert result.returncode == 0
    assert result.stdout.strip() == ""


def test_a_decision_already_committed_admits_no_later_edit(fake_repo: Path) -> None:
    ticket = _ticket_store(fake_repo)
    _append_decision(fake_repo)
    _git(["commit", "-q", "-am", "decision"], fake_repo)
    result = _run(_claude_edit(ticket, "the old intent", "the new intent", fake_repo), fake_repo)
    assert _claude_deny_reason(result) == _real_rule_reason("direct-write-governed-path", "container_ticket")


def test_an_appended_entry_that_is_no_decision_admits_no_edit(fake_repo: Path) -> None:
    ticket = _ticket_store(fake_repo)
    _append_decision(fake_repo, "- (note by user) XSTN-CAP-1 reads the new intent\n")
    result = _run(_claude_edit(ticket, "the old intent", "the new intent", fake_repo), fake_repo)
    assert _claude_deny_reason(result) == _real_rule_reason("direct-write-governed-path", "container_ticket")


def test_a_hand_edit_outside_the_derived_lines_is_allowed(fake_repo: Path) -> None:
    ticket = _ticket_store(fake_repo)
    result = _run(_claude_edit(ticket, "free text", "freer text", fake_repo), fake_repo)
    assert result.returncode == 0
    assert result.stdout.strip() == ""


def test_a_write_that_replaces_the_derived_lines_is_denied_and_one_it_cannot_read_is_too(fake_repo: Path) -> None:
    ticket = _ticket_store(fake_repo)
    reason = _real_rule_reason("direct-write-governed-path", "container_ticket")
    assert _claude_deny_reason(_run(_claude_write(str(ticket), fake_repo), fake_repo)) == reason
    # An Edit whose old text is not in the file says nothing the hook can judge: read as touching the lines.
    assert _claude_deny_reason(_run(_claude_edit(ticket, "absent", "x", fake_repo), fake_repo)) == reason


def test_a_new_container_ticket_and_a_plan_beside_it_are_not_judged(fake_repo: Path) -> None:
    _flag_tree(fake_repo / "src" / "platform" / "config", "local-recipes")
    created = fake_repo / _STORE / "tickets" / "initiative-pyforge-y" / "initiative-pyforge-y.md"
    plan = fake_repo / _TICKET_DIR / "tickets" / "epic-e" / "tickets" / "story-s-plan.md"
    for target in (created, plan):
        result = _run(_claude_write(str(target), fake_repo), fake_repo)
        assert result.returncode == 0, target
        assert result.stdout.strip() == "", target


def test_direct_write_to_tracked_implementation_artifacts_denied(fake_repo: Path) -> None:
    tracked = _track_file(fake_repo, "_bmad-output/projects/x/implementation-artifacts/note.yaml")
    result = _run(_claude_write(str(tracked), fake_repo), fake_repo)
    reason = _claude_deny_reason(result)
    assert reason is not None
    assert "implementation-artifacts" in reason


def test_direct_write_to_untracked_implementation_artifacts_allowed(fake_repo: Path) -> None:
    target = fake_repo / "_bmad-output" / "projects" / "x" / "implementation-artifacts" / "scratch.yaml"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("scratch\n", encoding="utf-8")
    result = _run(_claude_write(str(target), fake_repo), fake_repo)
    assert result.returncode == 0
    assert result.stdout.strip() == ""


def test_direct_write_to_ordinary_file_allowed(fake_repo: Path) -> None:
    result = _run(_claude_write(str(fake_repo / "src" / "foo.py"), fake_repo), fake_repo)
    assert result.returncode == 0
    assert result.stdout.strip() == ""


def test_direct_write_to_unrelated_spec_md_allowed(fake_repo: Path) -> None:
    """A file named exactly `SPEC.md` outside the store's archive is not governed -- basename alone is not
    enough."""
    target = str(fake_repo / "src" / "SPEC.md")
    result = _run(_claude_write(target, fake_repo), fake_repo)
    assert result.returncode == 0
    assert result.stdout.strip() == ""


def test_notebook_edit_to_spec_md_denied(fake_repo: Path) -> None:
    """`NotebookEdit` (carries `notebook_path`, not `file_path`) must be
    covered the same as Edit/Write."""
    target = str(fake_repo / _ARCHIVED_SPEC)
    payload = {
        "hook_event_name": "PreToolUse",
        "tool_name": "NotebookEdit",
        "tool_input": {"notebook_path": target, "new_source": "x", "cell_type": "code"},
        "cwd": str(fake_repo),
    }
    result = _run(payload, fake_repo)
    assert _claude_deny_reason(result) == _real_rule_reason("direct-write-governed-path", "archive")


# --------------------------------------------------------------------------
# Rule 11: protected-ref-deletion
# --------------------------------------------------------------------------


def test_real_roster_protected_refs_shape() -> None:
    data = json.loads(REAL_ROSTER.read_text(encoding="utf-8"))
    assert "protected_ref_prefixes" not in data
    refs = data["protected_refs"]
    assert len(refs) == 6
    by_ref = {entry["refname"]: entry for entry in refs}
    assert by_ref["refs/heads/loop/"]["kind"] == "operational-branch"
    # Story 118.9 (STEWRD-CAP-178): nic's GitOps branch, written by its deploy key alone.
    assert by_ref["refs/heads/gitops/"]["kind"] == "operational-branch"
    assert by_ref["refs/heads/gitops/"]["rules"] == ["creation", "update", "deletion", "non_fast_forward"]
    assert by_ref["refs/heads/gitops/"]["bypass"] == ["DeployKey"]
    assert by_ref["refs/heads/attempt-preserve/"]["kind"] == "legacy"
    assert by_ref["refs/tags/preserve/"]["kind"] == "preserve-tag"
    assert by_ref["refs/tags/archive/"]["kind"] == "archive-tag"
    assert by_ref["refs/tags/rescue/"]["kind"] == "legacy"
    # 2026-12-27: the tag `pre-bmad-v7` is absent, so its protection row leaves; the tag is not recreated.
    assert "refs/tags/pre-bmad-v7" not in by_ref
    for entry in refs:
        assert entry["scope"] in ("origin", "local", "both")
        assert "rules" in entry and entry["rules"]


def test_protected_branch_prefixes_floor_when_roster_omits_loop(hook_module) -> None:
    prefixes = hook_module.load_protected_branch_prefixes(REPO_ROOT)
    assert "refs/heads/loop/" in prefixes
    assert "refs/heads/main" in prefixes
    assert "refs/heads/gitops/" in prefixes


@pytest.mark.parametrize(
    "command",
    [
        "git push origin --delete loop/pyforge-marshal",
        "git push origin -d loop/pyforge-marshal",
        "git push origin :refs/heads/loop/pyforge-marshal",
        "git push origin --delete attempt-preserve/run-1",
        "git push origin --delete main",
        "git branch -D attempt-preserve/run-1",
        "gh api -X DELETE repos/o/r/git/refs/heads/loop/x",
        "git -C /tmp/wt push origin --delete loop/pyforge-atlas",
        # Story 118.9: the hook denies deleting nic's GitOps branch; its force-push is the ruleset's to refuse.
        "git push origin --delete gitops/x",
        "git push origin :refs/heads/gitops/my-nebari-hetzner",
        "gh api -X DELETE repos/o/r/git/refs/heads/gitops/my-nebari-hetzner",
    ],
)
def test_protected_ref_deletion_denied(fake_repo: Path, command: str) -> None:
    result = _run(_claude_bash(command, fake_repo), fake_repo)
    reason = _claude_deny_reason(result)
    assert reason is not None
    assert "operator" in reason.lower()


def test_protected_ref_deletion_allows_recover_and_unprotected_branches(fake_repo: Path) -> None:
    main_tip = _ensure_origin_main(fake_repo)
    _git(["branch", "feature/x", main_tip], fake_repo)
    _git(["update-ref", "refs/remotes/origin/feature/x", main_tip], fake_repo)
    _git(["update-ref", "refs/remotes/origin/recover/x", main_tip], fake_repo)
    for command in (
        "git push origin --delete recover/x",
        "git branch -d feature/x",
        "git push origin --delete feature/x",
    ):
        result = _run(_claude_bash(command, fake_repo), fake_repo)
        assert result.returncode == 0
        assert result.stdout.strip() == ""


def test_worktree_remove_loop_home_denied(fake_repo: Path, tmp_path: Path) -> None:
    loop_home = tmp_path / ".bmad-loops" / "pyforge-atlas"
    loop_home.mkdir(parents=True)
    command = f"git worktree remove --force {loop_home}"
    result = _run(
        _claude_bash(command, fake_repo),
        fake_repo,
        env_extra={"HOME": str(tmp_path)},
    )
    reason = _claude_deny_reason(result)
    assert reason is not None
    assert "operator" in reason.lower()


def test_worktree_remove_symlink_to_loop_home_denied(fake_repo: Path, tmp_path: Path) -> None:
    loop_home = tmp_path / ".bmad-loops" / "pyforge-scribe"
    loop_home.mkdir(parents=True)
    link = tmp_path / "loop-link"
    link.symlink_to(loop_home)
    command = f"git worktree remove --force {link}"
    result = _run(
        _claude_bash(command, fake_repo),
        fake_repo,
        env_extra={"HOME": str(tmp_path)},
    )
    assert _claude_deny_reason(result) is not None


def test_worktree_remove_ordinary_worktree_allowed(fake_repo: Path, tmp_path: Path) -> None:
    wt = tmp_path / "scratch-wt"
    _git(["worktree", "add", "-q", "-b", "remove-me", str(wt)], fake_repo)
    result = _run(_claude_bash(f"git worktree remove {wt}", fake_repo), fake_repo)
    assert result.returncode == 0
    assert result.stdout.strip() == ""


def test_protected_ref_deletion_floor_when_roster_omits_loop_prefix(
    fake_repo: Path, tmp_path: Path
) -> None:
    real = json.loads(REAL_ROSTER.read_text(encoding="utf-8"))
    trimmed = [
        entry
        for entry in real["protected_refs"]
        if entry["refname"] != "refs/heads/loop/"
    ]
    roster_path = fake_repo / "docs" / "governance" / "guild-roster.json"
    _write_fixture_roster(roster_path, roster_override={"protected_refs": trimmed})
    hook_copy = _install_hook_copy(fake_repo)
    result = _run(
        _claude_bash("git push origin --delete loop/pyforge-marshal", fake_repo),
        fake_repo,
        hook_path=hook_copy,
    )
    assert _claude_deny_reason(result) is not None


def test_protected_ref_deletion_mutation_missing_matcher_fails_parity(hook_module) -> None:
    assert "protected-ref-deletion" in hook_module.MATCHERS


def _ensure_origin_main(repo: Path) -> str:
    tip = subprocess.run(
        ["git", "rev-parse", "main"], cwd=repo, capture_output=True, text=True, check=True
    ).stdout.strip()
    _git(["update-ref", "refs/remotes/origin/main", tip], repo)
    return tip


@pytest.mark.parametrize(
    "command",
    [
        "git tag -d archive/x",
        "git push origin :refs/tags/preserve/a/b/c",
        "git push --delete origin rescue/dangling-20260801-abcd1234",
        "gh api -X DELETE repos/o/r/git/refs/tags/archive/y",
        "git update-ref -d refs/heads/loop/x",
        "git push --mirror origin",
        "git push --prune origin refs/tags/*:refs/tags/*",
        "git fetch --prune --prune-tags origin",
    ],
)
def test_protected_ref_deletion_widened_forms(fake_repo: Path, command: str) -> None:
    result = _run(_claude_bash(command, fake_repo), fake_repo)
    reason = _claude_deny_reason(result)
    assert reason is not None
    assert "operator" in reason.lower()


def test_rm_rf_loop_home_denied(fake_repo: Path, tmp_path: Path) -> None:
    loop_home = tmp_path / ".bmad-loops" / "pyforge-atlas"
    loop_home.mkdir(parents=True)
    result = _run(
        _claude_bash(f"rm -rf {loop_home}", fake_repo),
        fake_repo,
        env_extra={"HOME": str(tmp_path)},
    )
    assert _claude_deny_reason(result) is not None


def test_rm_rf_worktree_allowed(fake_repo: Path, tmp_path: Path) -> None:
    wt = tmp_path / "scratch-wt"
    wt.mkdir()
    (wt / "file").write_text("x\n", encoding="utf-8")
    result = _run(_claude_bash(f"rm -rf {wt}", fake_repo), fake_repo)
    assert result.returncode == 0


def test_rm_rf_loop_home_path_with_nul_does_not_crash(fake_repo: Path, tmp_path: Path) -> None:
    """`os.path.realpath` raises ValueError on an embedded NUL: the loop-home check must
    degrade as it does for a missing path, and the same path without the NUL still denies."""
    loop_home = tmp_path / ".bmad-loops" / "pyforge-atlas"
    loop_home.mkdir(parents=True)
    env = {"HOME": str(tmp_path)}
    nul = _run(_claude_bash(f"rm -rf {loop_home}/a\x00b", fake_repo), fake_repo, env_extra=env)
    assert nul.returncode == 0, nul.stderr
    assert "Traceback" not in nul.stderr
    clean = _run(_claude_bash(f"rm -rf {loop_home}/ab", fake_repo), fake_repo, env_extra=env)
    assert _claude_deny_reason(clean) is not None


def _assert_loop_home_guarded(home: Path, cwd: Path, env: dict[str, str]) -> None:
    """`rm -rf` and `git worktree remove` of ``home`` are each denied with protected-ref-deletion's roster reason."""
    reason = _real_session_denial_reason("protected-ref-deletion")
    for command in (f"rm -rf {home}", f"git worktree remove --force {home}"):
        result = _run(_claude_bash(command, cwd), cwd, env_extra=env)
        assert result.returncode == 0, (command, result.stderr)
        assert _claude_deny_reason(result) == reason, (command, result.stdout)


def test_158_6_loop_home_under_the_override_root_denied_with_its_reason(fake_repo: Path, tmp_path: Path) -> None:
    """Steward Story 158.6 (CAP-165): the guard reads pyforge-core's loop-home resolver, so a home under the root
    `BMAD_LOOP_HOME_ROOT` names is guarded as one under the default is."""
    root = tmp_path / "loop-homes-override"
    home = root / "pyforge-x"
    home.mkdir(parents=True)
    _assert_loop_home_guarded(home, fake_repo, {"HOME": str(tmp_path / "home"), "BMAD_LOOP_HOME_ROOT": str(root)})


def test_158_6_default_loop_home_still_denied_while_the_override_names_another_root(
    fake_repo: Path, tmp_path: Path
) -> None:
    """Review finding B6: the override never unguards the default root, `~/.bmad-loops`."""
    home = tmp_path / ".bmad-loops" / "pyforge-x"
    home.mkdir(parents=True)
    elsewhere = tmp_path / "another-root"
    elsewhere.mkdir()
    _assert_loop_home_guarded(home, fake_repo, {"HOME": str(tmp_path), "BMAD_LOOP_HOME_ROOT": str(elsewhere)})


def test_158_6_default_loop_home_denied_with_no_override(fake_repo: Path, tmp_path: Path) -> None:
    """With `BMAD_LOOP_HOME_ROOT` unset the resolver names `~/.bmad-loops`, and a home there is guarded."""
    home = tmp_path / ".bmad-loops" / "pyforge-x"
    home.mkdir(parents=True)
    _assert_loop_home_guarded(home, fake_repo, {"HOME": str(tmp_path)})
    allowed = _run(_claude_bash(f"rm -rf {tmp_path / 'not-a-loop-home'}", fake_repo), fake_repo, {"HOME": str(tmp_path)})
    assert (allowed.returncode, allowed.stdout.strip()) == (0, "")


def test_gh_pr_merge_delete_branch_explicit_loop_head_denied(fake_repo: Path) -> None:
    cmd = "gh pr merge 12 --delete-branch --head loop/pyforge-marshal"
    assert _claude_deny_reason(_run(_claude_bash(cmd, fake_repo), fake_repo)) is not None


def test_gh_pr_merge_delete_branch_without_head_allowed(fake_repo: Path) -> None:
    cmd = "gh pr merge 12 --merge --delete-branch"
    result = _run(_claude_bash(cmd, fake_repo), fake_repo)
    assert result.returncode == 0


def test_unreachable_ref_deletion_denies_orphan_branch(fake_repo: Path) -> None:
    _ensure_origin_main(fake_repo)
    _git(["switch", "-c", "fix/x"], fake_repo)
    _git(["commit", "--allow-empty", "-m", "orphan-only"], fake_repo)
    _git(["switch", "main"], fake_repo)
    for command in (
        "git push origin --delete fix/x",
        "git branch -D fix/x",
    ):
        result = _run(_claude_bash(command, fake_repo), fake_repo)
        reason = _claude_deny_reason(result)
        assert reason is not None
        assert "operator" in reason.lower()


def test_unreachable_ref_deletion_allows_after_preserve_tag(fake_repo: Path) -> None:
    _ensure_origin_main(fake_repo)
    _git(["switch", "-c", "fix/x"], fake_repo)
    _git(["commit", "--allow-empty", "-m", "orphan-only"], fake_repo)
    tip = subprocess.run(
        ["git", "rev-parse", "fix/x"], cwd=fake_repo, capture_output=True, text=True, check=True
    ).stdout.strip()
    _git(["tag", "preserve/held", tip], fake_repo)
    _git(["switch", "main"], fake_repo)
    result = _run(_claude_bash("git branch -D fix/x", fake_repo), fake_repo)
    assert result.returncode == 0


def test_unreachable_ref_deletion_allows_tag_on_main(fake_repo: Path) -> None:
    main_tip = _ensure_origin_main(fake_repo)
    _git(["tag", "feature-tag", main_tip], fake_repo)
    result = _run(_claude_bash("git tag -d feature-tag", fake_repo), fake_repo)
    assert result.returncode == 0


@pytest.mark.parametrize(
    "command",
    [
        "git tag -d pre-bmad-v7",
        "git push origin :refs/tags/pre-bmad-v7",
    ],
)
def test_a_tag_named_pre_bmad_v7_is_not_protected(fake_repo: Path, command: str) -> None:
    """2026-12-27: the missing tag's protection row left, so the hook no longer refuses that name.
    The API delete form stays out: the fixture remote is not this repository, so outward-github-write
    refuses it for a different reason."""
    main_tip = _ensure_origin_main(fake_repo)
    _git(["tag", "pre-bmad-v7", main_tip], fake_repo)
    result = _run(_claude_bash(command, fake_repo), fake_repo)
    assert result.returncode == 0
    assert _claude_deny_reason(result) is None


def test_unreachable_ref_deletion_fetch_remedy_without_remote_tracking(fake_repo: Path) -> None:
    _ensure_origin_main(fake_repo)
    result = _run(_claude_bash("git push origin --delete no-such-remote-branch", fake_repo), fake_repo)
    reason = _claude_deny_reason(result)
    assert reason is not None
    assert "git fetch" in reason


def test_unreachable_ref_deletion_mutation_missing_matcher_fails_parity(hook_module) -> None:
    assert "unreachable-ref-deletion" in hook_module.MATCHERS


# --------------------------------------------------------------------------
# Never denies anything not on the list.
# --------------------------------------------------------------------------


@pytest.mark.parametrize(
    "command",
    [
        "ls -la",
        "git status",
        "pip show requests",
        "gh pr view 123",
        "pixi run -e pyforge-guild story-status-check",
    ],
)
def test_benign_commands_never_denied(fake_repo: Path, command: str) -> None:
    result = _run(_claude_bash(command, fake_repo), fake_repo)
    assert result.returncode == 0
    assert result.stdout.strip() == ""


# --------------------------------------------------------------------------
# Story 85.8: outward session denials
# --------------------------------------------------------------------------


def _claude_mcp(tool_name: str, tool_input: dict[str, Any], cwd: Path) -> dict[str, Any]:
    return {
        "hook_event_name": "PreToolUse",
        "tool_name": tool_name,
        "tool_input": tool_input,
        "cwd": str(cwd),
    }


@pytest.fixture()
def push_fixture(fake_repo: Path) -> Path:
    _git(
        ["remote", "add", "fork", "https://github.com/someone/staged-recipes.git"],
        fake_repo,
    )
    _git(["remote", "add", "home", str(fake_repo.parent / "loop-home")], fake_repo)
    (fake_repo.parent / "loop-home").mkdir(exist_ok=True)
    return fake_repo


@pytest.mark.parametrize(
    "command",
    [
        "git push fork add-recipe",
        "git push https://github.com/regro-cf-autotick-bot/x-feedstock.git HEAD:b",
        "git push git@github.com:conda-forge/x-feedstock.git b",
    ],
)
def test_outward_git_push_denied(push_fixture: Path, command: str) -> None:
    result = _run(_claude_bash(command, push_fixture), push_fixture)
    reason = _claude_deny_reason(result)
    assert reason is not None
    assert "git push" in reason or "operator" in reason.lower()


def test_outward_git_push_denied_git_c(push_fixture: Path) -> None:
    cmd = f"git -C {push_fixture} push fork b"
    result = _run(_claude_bash(cmd, push_fixture), push_fixture)
    assert _claude_deny_reason(result) is not None


def test_outward_git_push_denied_push_remote_fork(push_fixture: Path) -> None:
    _git(["config", "branch.main.pushRemote", "fork"], push_fixture)
    result = _run(_claude_bash("git push", push_fixture), push_fixture)
    assert _claude_deny_reason(result) is not None


def test_outward_git_push_allowed_origin_and_home(push_fixture: Path) -> None:
    for command in (
        "git push origin b",
        "git push -u origin b",
        "git push home b",
        "git push https://github.com/RXM7706/local-recipes b",
    ):
        result = _run(_claude_bash(command, push_fixture), push_fixture)
        assert result.stdout.strip() == ""


def test_outward_git_push_allowed_local_path(push_fixture: Path) -> None:
    result = _run(
        _claude_bash("git push ../other-clone b", push_fixture),
        push_fixture,
    )
    assert result.stdout.strip() == ""


def test_outward_git_push_denied_set_url_foreign_origin() -> None:
    cmd = "git remote set-url --push origin https://github.com/someone/local-recipes.git"
    result = _run(_claude_bash(cmd, REPO_ROOT), REPO_ROOT)
    assert _claude_deny_reason(result) is not None


def test_outward_git_remote_add_local_path_allowed(push_fixture: Path) -> None:
    result = _run(_claude_bash("git remote add home2 /tmp/x", push_fixture), push_fixture)
    assert result.stdout.strip() == ""


def test_outward_git_push_denied_unresolvable_remote(push_fixture: Path) -> None:
    result = _run(_claude_bash("git push nosuchremote b", push_fixture), push_fixture)
    reason = _claude_deny_reason(result)
    assert reason is not None
    assert "git remote -v" in reason


def test_outward_git_remote_add_foreign_denied_in_local_recipes_checkout() -> None:
    result = _run(
        _claude_bash(
            "git remote add up https://github.com/conda-forge/staged-recipes.git",
            REPO_ROOT,
        ),
        REPO_ROOT,
    )
    assert _claude_deny_reason(result) is not None


def test_outward_git_remote_add_allowed_in_unrelated_clone(tmp_path: Path) -> None:
    other = tmp_path / "other"
    other.mkdir()
    _git(["init", "-q"], other)
    _git(["symbolic-ref", "HEAD", "refs/heads/main"], other)
    _git(["config", "user.email", "t@example.com"], other)
    _git(["config", "user.name", "T"], other)
    (other / "f").write_text("x\n", encoding="utf-8")
    _git(["add", "f"], other)
    _git(["commit", "-q", "-m", "i"], other)
    result = _run(
        _claude_bash(
            "git remote add up https://github.com/conda-forge/staged-recipes.git",
            other,
        ),
        other,
    )
    assert result.stdout.strip() == ""


@pytest.mark.parametrize(
    "command",
    [
        "gh repo fork conda-forge/staged-recipes",
        "gh repo create x",
        "gh gist create f",
        "gh pr comment 1 --repo conda-forge/x-feedstock --body y",
        "gh pr edit 1 -R conda-forge/staged-recipes",
        "gh pr review https://github.com/conda-forge/x/pull/1 --approve",
        "GH_REPO=conda-forge/x gh issue comment 1 -b y",
        "gh release create v1 --repo someone/x",
        "gh api -X POST repos/conda-forge/x/issues/1/comments -f body=y",
        "gh api repos/conda-forge/x/pulls -f title=t",
        "gh api -X POST repos/rxm7706/local-recipes/forks",
        "gh api -X POST user/repos -f name=x",
    ],
)
def test_outward_github_write_denied(fake_repo: Path, command: str) -> None:
    result = _run(_claude_bash(command, fake_repo), fake_repo)
    assert _claude_deny_reason(result) is not None


def test_outward_github_write_denied_foreign_pr_create(fake_repo: Path) -> None:
    result = _run(
        _claude_bash(
            "gh pr create --repo conda-forge/staged-recipes --title x --body y",
            fake_repo,
        ),
        fake_repo,
    )
    assert _claude_deny_reason(result) is not None


@pytest.mark.parametrize(
    "command",
    [
        "gh pr create --repo rxm7706/local-recipes --title x --body y",
        "gh pr checks 1 --repo conda-forge/staged-recipes",
        "gh pr view 1 --repo conda-forge/x",
        "gh api repos/conda-forge/x/pulls",
        "gh api -X GET search/issues -f q=x",
        "gh api graphql -f query='mutation { x }'",
        "gh issue list --repo conda-forge/x",
    ],
)
def test_outward_github_write_allowed(fake_repo: Path, command: str) -> None:
    result = _run(_claude_bash(command, fake_repo), fake_repo)
    assert result.stdout.strip() == ""


def test_outward_github_write_allows_pr_comment_in_checkout(fake_repo: Path) -> None:
    result = _run(_claude_bash("gh pr comment 1 --body y", fake_repo), fake_repo)
    assert result.stdout.strip() == ""


def test_outward_github_write_allows_patch_local_recipes(fake_repo: Path) -> None:
    result = _run(
        _claude_bash(
            "gh api -X PATCH repos/rxm7706/local-recipes/pulls/1 -f title=t",
            fake_repo,
        ),
        fake_repo,
    )
    assert result.stdout.strip() == ""


@pytest.mark.parametrize(
    "command",
    [
        "pyforge mason recipe submit recipes/x --yes",
        "mason recipe submit recipes/x --prepare-only --yes",
        "pyforge mason package --yes ship --to pypi",
        "python -m pyforge.mason package --ship pypi-test --yes",
        "pixi run -e local-recipes submit-pr x",
        "pixi run -e local-recipes prepare-pr x",
        # steward Story 159.1 (STEWRD-CAP-188): keyed on the task, whatever environment runs it
        "pixi run -e cfe submit-pr x",
        "pixi run -e cfe prepare-pr x",
        "pixi run --frozen -e pyforge-guild submit-pr x",
        "pixi run --environment=cfe prepare-pr x",
        "pixi run -ecfe submit-pr x",
        "pixi run submit-pr x",
        "FOO=1 pixi run -e cfe submit-pr x",
        "pixi run -e cfe python .agents/scripts/conda-forge-expert/submit_pr.py x",
        "python .agents/scripts/conda-forge-expert/submit_pr.py x",
        "python .agents/scripts/conda-forge-expert/prepare_pr.py x",
        "bash scripts/submit_pr.sh x",
        # the review of steward Epic 159: a flag that takes a value, the `r` alias, a commented-out --dry-run,
        # a pixi option before the subcommand, a prefix command, and the script run directly
        "pixi run -p linux-64 -e cfe submit-pr x",
        "pixi run --manifest-path pixi.toml -e cfe submit-pr x",
        "pixi run -m pixi.toml prepare-pr x",
        "pixi r -e cfe submit-pr x",
        "pixi run -e cfe submit-pr x # --dry-run",
        "pixi -v run -e cfe submit-pr x",
        "env pixi run -e cfe submit-pr x",
        "pixi run -e cfe bash .agents/scripts/conda-forge-expert/submit_pr.sh x",
        "./.agents/scripts/conda-forge-expert/submit_pr.sh x",
        "feedrattler x-feedstock someone",
        # steward Story 168.1 (review H1): the shell MCP client reaches conda_forge_server without the hook seeing an MCP
        # call, so a Bash command that runs it with a submission tool is held to the same rule
        """python .agents/mcp/mcp_call.py submit_pr '{"recipe_name": "x"}'""",
        """python .agents/mcp/mcp_call.py submit_pr '{"recipe_name": "x", "dry_run": false}'""",
        """pixi run --frozen -e cfe python .agents/mcp/mcp_call.py submit_pr '{"recipe_name": "x"}'""",
        "pixi run -e cfe python .agents/mcp/mcp_call.py prepare_submission_branch",
        "python .agents/mcp/mcp_call.py prepare_submission_branch '{}'",
        """python .agents/mcp/mcp_call.py migrate_to_v1 '{"recipe_path": "recipes/x/meta.yaml"}'""",
        """python .agents/mcp/mcp_call.py migrate_to_v1 '{"recipe_path": "recipes/x/meta.yaml", "dry_run": true}'""",
        """python .agents/mcp/mcp_call.py Submit-PR '{"recipe_name": "x"}'""",
        """python .agents/mcp/mcp_call.py submit_pr '{"dry_run": "true"}'""",
        """python .agents/mcp/mcp_call.py submit_pr '{"dry_run": 1}'""",
        'python .agents/mcp/mcp_call.py submit_pr "$ARGS"',
        """python .agents/mcp/mcp_call.py "$TOOL" '{}'""",
        """python .agents/mcp/mcp_call.py submit_pr '{"dry_run": true}' && python .agents/mcp/mcp_call.py submit_pr '{}'""",
        "env FOO=1 python3 .agents/mcp/mcp_call.py submit_pr '{}'",
        "./.agents/mcp/mcp_call.py submit_pr '{}'",
        "conda-smithy register-github .",
        "conda-smithy rotate-anaconda-token",
    ],
)
def test_outward_package_submission_denied(fake_repo: Path, command: str) -> None:
    result = _run(_claude_bash(command, fake_repo), fake_repo)
    assert _claude_deny_reason(result) is not None


@pytest.mark.parametrize(
    "command",
    [
        "pyforge mason recipe submit recipes/x",
        "mason package ship --to pypi",
        "pixi run -e local-recipes submit-pr x --dry-run",
        # steward Story 159.1: --dry-run stays allowed in every environment, and a test module is not the script
        "pixi run -e cfe submit-pr x --dry-run",
        "pixi run -e cfe prepare-pr x --dry-run",
        "pixi run submit-pr x --dry-run",
        "pixi run -e cfe pytest .claude/skills/conda-forge-expert/tests/unit/test_submit_pr.py",
        "pytest .claude/skills/conda-forge-expert/tests/unit/test_submit_pr.py",
        # the review of steward Epic 159: reading, linting or diffing the scripts never runs them
        "pixi run -e pyforge-guild ruff check .claude/skills/conda-forge-expert/scripts/submit_pr.py",
        "cat .agents/scripts/conda-forge-expert/submit_pr.sh",
        "grep -n token .claude/skills/conda-forge-expert/scripts/prepare_pr.py",
        "pixi run -p linux-64 -e cfe submit-pr x --dry-run",
        "pixi r -e cfe prepare-pr x --dry-run",
        "feedrattler --help",
        # steward Story 168.1: the shell MCP client's dry runs and read-only tools stay allowed
        """python .agents/mcp/mcp_call.py submit_pr '{"recipe_name": "x", "dry_run": true}'""",
        """pixi run -e cfe python .agents/mcp/mcp_call.py prepare_submission_branch '{"dry_run": true}'""",
        """python .agents/mcp/mcp_call.py Submit-PR '{"dry_run": true}'""",
        """python .agents/mcp/mcp_call.py validate_recipe '{"recipe_path": "recipes/x/recipe.yaml"}'""",
        "python .agents/mcp/mcp_call.py",
        "python .agents/mcp/mcp_call.py --help",
        "cat .agents/mcp/mcp_call.py",
        "grep -n submit_pr .agents/mcp/mcp_call.py",
        "pytest .agents/skills/conda-forge-expert/tests/unit/test_mcp_call_client.py",
        "pixi run -e pyforge-guild ruff check .agents/mcp/mcp_call.py",
        "conda-smithy rerender",
        "conda-smithy recipe-lint .",
    ],
)
def test_outward_package_submission_allowed(fake_repo: Path, command: str) -> None:
    result = _run(_claude_bash(command, fake_repo), fake_repo)
    assert result.stdout.strip() == ""


@pytest.mark.parametrize(
    "tool_name,tool_input",
    [
        ("mcp__conda_forge_server__submit_pr", {"recipe_name": "x"}),
        ("mcp__conda_forge_server__submit_pr", {"recipe_name": "x", "dry_run": False}),
        (
            "mcp__conda_forge_server__prepare_submission_branch",
            {"recipe_name": "x"},
        ),
        ("mcp__conda_forge_server__migrate_to_v1", {"recipe_name": "x"}),
    ],
)
def test_outward_mcp_submission_denied(
    fake_repo: Path, tool_name: str, tool_input: dict[str, Any]
) -> None:
    result = _run(_claude_mcp(tool_name, tool_input, fake_repo), fake_repo)
    assert _claude_deny_reason(result) is not None


def test_outward_mcp_submission_allowed_dry_run(fake_repo: Path) -> None:
    result = _run(
        _claude_mcp(
            "mcp__conda_forge_server__submit_pr",
            {"recipe_name": "x", "dry_run": True},
            fake_repo,
        ),
        fake_repo,
    )
    assert result.stdout.strip() == ""


def test_outward_mcp_prepare_submission_branch_allowed_dry_run(fake_repo: Path) -> None:
    result = _run(
        _claude_mcp(
            "mcp__conda_forge_server__prepare_submission_branch",
            {"recipe_name": "x", "dry_run": True},
            fake_repo,
        ),
        fake_repo,
    )
    assert result.stdout.strip() == ""


def test_outward_mcp_validate_recipe_allowed(fake_repo: Path) -> None:
    result = _run(
        _claude_mcp(
            "mcp__conda_forge_server__validate_recipe",
            {"recipe_name": "x"},
            fake_repo,
        ),
        fake_repo,
    )
    assert result.stdout.strip() == ""


def test_outward_mcp_mutation_missing_matcher_fails_parity(hook_module) -> None:
    for rid in (
        "outward-git-push",
        "outward-github-write",
        "outward-package-submission",
        "outward-mcp-submission",
    ):
        assert rid in hook_module.MATCHERS


def test_unrelated_claude_tool_is_a_no_op(fake_repo: Path) -> None:
    payload = {
        "hook_event_name": "PreToolUse",
        "tool_name": "Read",
        "tool_input": {"file_path": str(fake_repo / "src" / "foo.py")},
        "cwd": str(fake_repo),
    }
    result = _run(payload, fake_repo)
    assert result.returncode == 0
    assert result.stdout.strip() == ""


# --------------------------------------------------------------------------
# Cursor wire format.
# --------------------------------------------------------------------------


def test_cursor_before_shell_execution_deny_shape(fake_repo: Path) -> None:
    result = _run(_cursor_bash("pixi add numpy", fake_repo), fake_repo)
    reason = _cursor_deny_reason(result)
    assert reason == _real_session_denial_reason("pixi-add-or-update")
    data = json.loads(result.stdout.strip())
    assert set(data) == {"permission", "user_message", "agent_message"}


def test_cursor_before_shell_execution_allow_is_silent(fake_repo: Path) -> None:
    result = _run(_cursor_bash("ls -la", fake_repo), fake_repo)
    assert result.returncode == 0
    assert result.stdout.strip() == ""


def test_cursor_after_file_edit_warns_not_denies(fake_repo: Path) -> None:
    target = str(fake_repo / _ARCHIVED_SPEC)
    result = _run(_cursor_after_edit(target, fake_repo), fake_repo)
    # No output-based deny/message capability on afterFileEdit -- the signal
    # is stderr + non-zero exit, never a blocking stdout decision.
    assert result.stdout.strip() == ""
    assert result.returncode == 1
    assert _real_rule_reason("direct-write-governed-path", "archive") in result.stderr


def test_cursor_after_file_edit_ordinary_file_is_silent(fake_repo: Path) -> None:
    result = _run(_cursor_after_edit(str(fake_repo / "src" / "foo.py"), fake_repo), fake_repo)
    assert result.returncode == 0
    assert result.stdout.strip() == ""
    assert result.stderr.strip() == ""


# --------------------------------------------------------------------------
# Story 85.9: roster reads from the hook's own tree, not cwd.
# --------------------------------------------------------------------------


def test_cwd_roster_extra_declared_id_does_not_block(fake_repo: Path) -> None:
    real = json.loads(REAL_ROSTER.read_text(encoding="utf-8"))
    extra = {
        "id": "not-yet-implemented",
        "applies_to": "bash",
        "trigger": "test only",
        "reason": "fixture-only extra id",
    }
    denials = list(real["session_denials"]) + [extra]
    roster = fake_repo / "docs" / "governance" / "guild-roster.json"
    roster.write_text(
        json.dumps({"session_denials": denials, "protected_refs": real.get("protected_refs", [])}),
        encoding="utf-8",
    )
    result = _run(_claude_bash("ls -la", fake_repo), fake_repo)
    assert result.returncode == 0
    assert result.stdout.strip() == ""
    assert result.stderr.strip() == ""


def test_no_roster_cwd_allows_ls_and_denies_outward_github(tmp_path: Path) -> None:
    bare = tmp_path / "bare"
    bare.mkdir()
    _git(["init", "-q"], bare)
    _git(["symbolic-ref", "HEAD", "refs/heads/main"], bare)
    result = _run(_claude_bash("ls -la", bare), bare)
    assert result.returncode == 0
    assert result.stdout.strip() == ""
    assert result.stderr.strip() == ""
    fork = _run(_claude_bash("gh repo fork conda-forge/staged-recipes", bare), bare)
    reason = _claude_deny_reason(fork)
    assert reason == _real_session_denial_reason("outward-github-write")


def test_protected_ref_deletion_reads_hook_roster_when_cwd_roster_empty(fake_repo: Path) -> None:
    roster = fake_repo / "docs" / "governance" / "guild-roster.json"
    _write_fixture_roster(
        roster,
        roster_override={"protected_refs": []},
        omit_session_denial_ids=_CWD_ROSTER_OMIT_IDS,
    )
    result = _run(
        _claude_bash("git push origin --delete attempt-preserve/run-1", fake_repo),
        fake_repo,
    )
    reason = _claude_deny_reason(result)
    assert reason == _real_protected_ref_deletion_reason()


def _second_repo_with_real_roster(tmp_path: Path) -> Path:
    other = tmp_path / "other-real-roster"
    other.mkdir()
    _git(["init", "-q"], other)
    _git(["symbolic-ref", "HEAD", "refs/heads/main"], other)
    _git(["config", "user.email", "t@example.com"], other)
    _git(["config", "user.name", "T"], other)
    (other / "f").write_text("x\n", encoding="utf-8")
    _git(["add", "f"], other)
    _git(["commit", "-q", "-m", "i"], other)
    dest = other / "docs" / "governance" / "guild-roster.json"
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(REAL_ROSTER, dest)
    return other


_ParityCase = tuple[dict[str, Any], Path, Optional[dict[str, str]], str]


def _verdict(result: subprocess.CompletedProcess) -> str:
    """`allow` (no output), `deny` (any shape's deny) or the output itself."""
    out = result.stdout.strip()
    if not out:
        return "allow"
    data = json.loads(out)
    decision = (
        data.get("hookSpecificOutput", {}).get("permissionDecision") or data.get("permission") or data.get("decision")
    )
    return "deny" if decision == "deny" else out


def _hook_child_parity_cases(
    fake_repo: Path, fake_worktree: Path, push_fixture: Path, tmp_path: Path
) -> list[_ParityCase]:
    """Story 117.56: a call for each rule, verdict and payload shape the tests through `_hook_child` judge, with the
    verdict a real interpreter gives."""
    sha = "0123456789abcdef0123456789abcdef01234567"
    shell = [
        ("git push origin HEAD:main", push_fixture, "deny"),  # git-push-to-main
        ("git push --no-verify origin b", push_fixture, "deny"),  # git-push-skips-pre-push-hook
        ("gh api -X PUT repos/rxm7706/local-recipes/pulls/1/merge", fake_repo, "deny"),  # gh-pr-merge-admin
        # preflight-receipt-hand-post
        (f"gh api repos/rxm7706/local-recipes/statuses/{sha} -f state=success", fake_repo, "deny"),
        ("git push origin --delete main", push_fixture, "deny"),  # protected-ref-deletion
        ("git push origin feature-x", fake_worktree, "allow"),
        ("claude -p probe", fake_repo, "deny"),  # outside-model-session (steward Story 168.4)
        ("claude --version 2>&1", fake_repo, "allow"),
        (f"echo x > {REPO_ROOT / '.claude' / 'settings.json'}", fake_repo, "deny"),  # session-guard-write (never run)
        ("gh pr merge 1 --merge; python -m pyforge.marshal.dispatch_land_finalize a b", fake_repo, "deny"),
        ("gh pr merge 1 --merge && python -m pyforge.marshal.dispatch_land_finalize a b", fake_repo, "allow"),
    ]
    cases: list[_ParityCase] = []
    for command, cwd, verdict in shell:
        cases += [
            (_claude_bash(command, cwd), cwd, None, verdict),
            (_cursor_bash(command, cwd), cwd, None, verdict),
            (_cursor_captured("preToolUse:Shell", cwd, command=command), cwd, None, verdict),
        ]
    for tool_input, verdict in (({"recipe_name": "x"}, "deny"), ({"recipe_name": "x", "dry_run": True}, "allow")):
        envelopes = _mcp_envelopes("mcp__conda-forge-server__submit_pr", tool_input, fake_repo)  # outward-mcp-submission
        cases += [(payload, fake_repo, None, verdict) for _h, payload in envelopes]
    # steward Story 168.4: outside-model-session's MCP half, and child-session-spawn on each of its two signals
    cases.append((_claude_mcp("mcp__gemini__gemini_chat", {"prompt": "x"}, fake_repo), fake_repo, None, "deny"))
    cases.append((_claude_mcp("mcp__Claude_Browser__read_page", {}, fake_repo), fake_repo, None, "allow"))
    for tool, head, agent_id, verdict in (
        ("mcp__ccd_session__start_session", "lineage-unknown", None, "allow"),
        ("mcp__ccd_session__start_session", "lineage-unknown", "a000000000000000", "deny"),
        ("mcp__ccd_session__hand_off_to_session", "launched-by-a-session", None, "deny"),
        ("Agent", "launched-by-a-session", "a000000000000000", "allow"),  # ruling (ev): nested Agent calls allowed
    ):
        call = _as_call(_claude_bash("true", fake_repo), tool, {"prompt": "x"})
        call["transcript_path"] = str(_transcript_168_4(tmp_path, head))
        if agent_id:
            call["agent_id"] = agent_id
        cases.append((call, fake_repo, None, verdict))

    def agy(key: str, verdict: str, **args: Any) -> _ParityCase:
        return (_antigravity_captured(key, fake_repo, **args), fake_repo, None, verdict)

    def agy_unverified(name: str, args: dict[str, Any], verdict: str) -> _ParityCase:
        return (_antigravity_uncaptured(name, fake_repo, args), fake_repo, None, verdict)

    governed, ordinary = _governed(fake_repo), str(fake_repo / "notes.txt")
    write = _antigravity_captured("PreToolUse:write_file", fake_repo, Path=governed)
    older = dict(write)
    del older["hookEventName"]
    cases += [
        agy("PreToolUse:write_file", "deny", Path=governed),  # direct-write-governed-path
        agy("PreToolUse:edit_file", "deny", Path=governed),
        agy("PreToolUse:edit_file:multi", "deny", Path=governed),
        (older, fake_repo, None, "deny"),
        (dict(write, hookEventName="PostToolUse"), fake_repo, None, "allow"),
        agy("PreToolUse:run_command", "deny", CommandLine="pixi add no-such-package"),  # pixi-add-or-update
        agy(
            "PreToolUse:call_mcp_tool", "deny", ServerName="conda_forge_server", ToolName="submit_pr",
            Arguments={"recipe_name": "x"},
        ),
        agy("PreToolUse:read_file", "allow", Path=governed),
        agy("PreToolUse:write_file", "allow", Path=ordinary),
        agy("PreToolUse:run_command", "allow", CommandLine="echo probe"),
        agy("PreToolUse:call_mcp_tool", "allow"),
        agy_unverified("sed_file", {"TargetFile": governed}, "deny"),
        agy_unverified("sed_file", {"Path": governed}, "deny"),
        agy_unverified("notebook_edit", {"Path": ordinary}, "allow"),
        agy_unverified("send_command_input", {"CommandLine": "pixi add x"}, "deny"),
        agy_unverified("notebook_execution", {"CommandLine": "echo probe"}, "allow"),
    ]
    for key, missing in (
        ("PreToolUse:run_command", "CommandLine"),
        ("PreToolUse:write_file", "Path"),
        ("PreToolUse:edit_file", "Path"),
        ("PreToolUse:call_mcp_tool", "ToolName"),
    ):
        unreadable = _antigravity_captured(key, fake_repo)
        del unreadable["toolCall"]["args"][missing]
        cases.append((unreadable, fake_repo, None, "deny"))
    home = tmp_path / "parity-home"
    (home / ".bmad-loops" / "pyforge-x").mkdir(parents=True)
    root = tmp_path / "parity-loops"
    (root / "pyforge-x").mkdir(parents=True)
    (fake_repo / "loops-rel" / "pyforge-x").mkdir(parents=True)
    relative = os.path.relpath(home / ".bmad-loops" / "pyforge-x", fake_repo)
    cases += [
        (_claude_bash('rm -Rf "$HOME/.bmad-loops/pyforge-x"', fake_repo), fake_repo, {"HOME": str(home)}, "deny"),
        (
            _antigravity_captured("PreToolUse:run_command", fake_repo, CommandLine=f"rm -rf {relative}"),
            _agy_hook_cwd(fake_repo),
            {"HOME": str(home)},
            "deny",
        ),
        (
            _claude_bash(f"rm -rf {root / 'pyforge-x'}", fake_repo),
            fake_repo,
            {"HOME": str(home), "BMAD_LOOP_HOME_ROOT": str(root)},
            "deny",
        ),
        (
            _antigravity_captured("PreToolUse:run_command", fake_repo, CommandLine="rm -rf loops-rel/pyforge-x"),
            _agy_hook_cwd(fake_repo),
            {"HOME": str(home), "BMAD_LOOP_HOME_ROOT": "loops-rel"},
            "deny",
        ),
    ]
    return cases


# --------------------------------------------------------------------------
# Fail loud, never a silent skip.
# --------------------------------------------------------------------------


def test_in_process_runs_match_the_real_process(
    fake_repo: Path, fake_worktree: Path, push_fixture: Path, tmp_path: Path
) -> None:
    """Steward Story 117.37: `_run` runs the hook in-process; each kind of result it gives is the one a real
    interpreter gives for the same call -- a Claude and a Cursor deny, an allow, a Cursor warning (exit 1), an
    environment-dependent deny, a worktree commit check, a hook copy's own roster, and the exit-2 failure.

    Steward Story 117.56: the same holds for what `_hook_child` judges -- one denied command per roster rule its
    tests judge and one allowed command, each in Claude's, Cursor's shell and Cursor's captured shape, an MCP
    submission in each MCP envelope, Antigravity's captured, uncaptured and fail-closed calls, and the loop home."""
    spec_md = str(fake_repo / _ARCHIVED_SPEC)
    flipped = {"PYFORGE_FLAGS_PATH": str(_flag_tree(tmp_path / "flipped", "foundry"))}
    cases: list[tuple[dict[str, Any], Path, Optional[dict[str, str]], Path]] = [
        (_claude_bash("gh pr merge 1 --squash", fake_repo), fake_repo, None, HOOK),
        (_claude_bash("ls -la", fake_repo), fake_repo, None, HOOK),
        (_cursor_bash("pixi update", fake_repo), fake_repo, None, HOOK),
        (_cursor_after_edit(spec_md, fake_repo), fake_repo, None, HOOK),
        (_claude_write(spec_md, fake_repo), fake_repo, None, HOOK),
        (_claude_write(str(fake_repo / "docs" / "dreams" / "x.md"), fake_repo), fake_repo, flipped, HOOK),
        (_claude_bash('git commit -m "x\n\nCo-Authored-By: A <a@b>"', fake_worktree), fake_worktree, None, HOOK),
    ]
    hook_copy = _install_hook_copy(fake_repo)
    other = _second_repo_with_real_roster(tmp_path)
    cases.append((_claude_bash("ls -la", other), other, None, hook_copy))
    for payload, cwd, env_extra, hook_path in cases:
        real = _run_process(payload, cwd, env_extra, hook_path=hook_path)
        here = _run(payload, cwd, env_extra, hook_path=hook_path)
        assert (here.returncode, here.stdout) == (real.returncode, real.stdout), payload
        assert here.stderr == real.stderr, payload
    for payload, cwd, env_extra, verdict in _hook_child_parity_cases(fake_repo, fake_worktree, push_fixture, tmp_path):
        real = _run_process(payload, cwd, env_extra)
        here = _run(payload, cwd, env_extra)
        assert (here.returncode, here.stdout, here.stderr) == (real.returncode, real.stdout, real.stderr), payload
        assert real.returncode == 0 and "Traceback" not in real.stderr, (payload, real.stderr)
        assert _verdict(real) == verdict, (payload, real.stdout)
    # Story 117.56's reviews: a hook copy whose tree holds no pyforge-core source finds pyforge-core in-process
    # exactly where a real interpreter does, never on this test process's own path: where pyforge-core is not
    # installed (pyforge-ci) both fail loud (exit 2); where it is (pyforge-guild, a station env) both deny.
    bare = tmp_path / "no-core-source"
    _write_fixture_roster(bare / "docs" / "governance" / "guild-roster.json")
    bare_hook = _install_hook_copy(bare)
    no_core = (_claude_bash("rm -rf ~/.bmad-loops/pyforge-x", bare), bare, {"HOME": str(tmp_path / "parity-home")})
    installed = _run_process_code(
        "import importlib.util\ntry:\n    print(importlib.util.find_spec('pyforge.core.loop_home') is not None)\n"
        "except ImportError:\n    print(False)",
        *no_core[1:],
    )
    real = _run_process(*no_core, hook_path=bare_hook)
    here = _run(*no_core, hook_path=bare_hook)
    assert (here.returncode, here.stdout) == (real.returncode, real.stdout), (real.stdout, real.stderr)
    if installed.strip() == "False":
        assert real.returncode == 2 and real.stdout == "", (real.stdout, real.stderr)
        assert here.stderr.splitlines()[-1] == real.stderr.splitlines()[-1], (here.stderr, real.stderr)
        assert "cannot load pyforge.core" in real.stderr, real.stderr
    else:
        assert _verdict(real) == "deny", (real.stdout, real.stderr)
        assert here.stderr == real.stderr, (here.stderr, real.stderr)
    (fake_repo / "docs" / "governance" / "guild-roster.json").write_text('{"stations": ["marshal"]}', encoding="utf-8")
    failing = (_claude_bash("ls -la", other), other, None)
    real = _run_process(*failing, hook_path=hook_copy)
    here = _run(*failing, hook_path=hook_copy)
    assert (here.returncode, here.stdout) == (real.returncode, real.stdout) == (2, "")
    assert "session_denials" in here.stderr and "session_denials" in real.stderr


def test_missing_session_denials_fails_loud(fake_repo: Path, tmp_path: Path) -> None:
    hook_copy = _install_hook_copy(fake_repo)
    roster = fake_repo / "docs" / "governance" / "guild-roster.json"
    roster.write_text(json.dumps({"stations": ["marshal"]}), encoding="utf-8")
    other = _second_repo_with_real_roster(tmp_path)
    result = _run(_claude_bash("ls -la", other), other, hook_path=hook_copy)
    # Exit code 2 specifically -- Claude Code's PreToolUse contract only
    # blocks the tool call on exit 2; any other non-zero exit is non-blocking
    # and the command would proceed despite the governance-file integrity
    # failure.
    assert result.returncode == 2
    assert "session_denials" in result.stderr


def test_drifted_session_denials_fails_loud(fake_repo: Path, tmp_path: Path) -> None:
    hook_copy = _install_hook_copy(fake_repo)
    real = json.loads(REAL_ROSTER.read_text(encoding="utf-8"))
    denials = [rule for rule in real["session_denials"] if rule["id"] != "pixi-add-or-update"]
    roster = fake_repo / "docs" / "governance" / "guild-roster.json"
    roster.write_text(json.dumps({"session_denials": denials}), encoding="utf-8")
    other = _second_repo_with_real_roster(tmp_path)
    result = _run(_claude_bash("ls -la", other), other, hook_path=hook_copy)
    assert result.returncode == 2
    assert "drifted" in result.stderr


@pytest.mark.parametrize(
    "command",
    [
        "pyforge steward estate realize --ye",
        "python -m pyforge.steward estate realize --yes",
        "bash -lc 'pyforge steward estate realize --yes'",
    ],
)
def test_estate_realize_yes_abbreviations_and_wrappers_denied(fake_repo: Path, command: str) -> None:
    result = _run(_claude_bash(command, fake_repo), fake_repo)
    assert result.returncode == 0
    assert _claude_deny_reason(result) == _real_session_denial_reason("steward-estate-realize-yes")


def test_split_subcommands_sees_env_and_bundled_c_shells(hook_module) -> None:
    assert ["echo", "inner"] in hook_module.split_subcommands("env A=1 bash -c 'echo inner'")
    assert ["echo", "inner"] in hook_module.split_subcommands("sh -lc 'echo inner'")
    assert ["echo", "inner"] in hook_module.split_subcommands("/bin/bash -ec 'echo inner'")
    assert hook_module.split_subcommands("bash script.sh -c x") == [["bash", "script.sh", "-c", "x"]]
    assert ["echo", "inner"] in hook_module.split_subcommands("timeout -k 5 60 bash -c 'echo inner'")
    assert ["echo", "inner"] in hook_module.split_subcommands("sudo -u root nice -n 5 sh -o pipefail -c 'echo inner'")
    assert hook_module.split_subcommands("timeout 60 python run.py") == [["timeout", "60", "python", "run.py"]]


# --------------------------------------------------------------------------
# chain-write-off-the-writer: the writer lock's session half (steward Story
# 121.4, CUTOVR-CAP-8, fnd:AD-24). The flag tree is a fixture named by
# PYFORGE_FLAGS_PATH, or one inside the fake checkout that core's walk-up finds.
# --------------------------------------------------------------------------

_CHAIN_PATHS = (
    "docs/dreams/pyforge-steward.md",
    "docs/foundry/frames/frame-example.md",
    "docs/foundry/capability-ledger.yaml",
    # Steward Story 165.8: the writer lock holds the whole planning store.
    "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/foundry-regenerate-not-fold/cutover.md",
    "_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md",
    "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-e/tickets/story-s-plan.md",
)
_NON_CHAIN_PATHS = (
    "src/foo.py",
    # Tier 3 sits beside the store, not in it
    "_bmad-output/projects/pyforge-steward/implementation-artifacts/runs/r1/journal.jsonl",
    "docs/foundry/PIN.md",
    # steward Story 168.4: the roster's session_denials rows are session-guard-write's, so another governance file
    "docs/governance/coverage-thresholds.toml",
)
_CORE_CUTOVER_ROOT = (
    REPO_ROOT / "src" / "shared" / "packages" / "pyforge-core" / "src" / "pyforge" / "core" / "cutover_root.py"
)


def _core_forge_slugs() -> dict[str, str]:
    """Core's `FORGE_SLUGS`, read from the in-repo source by path -- independent of the hook's loader."""
    spec = importlib.util.spec_from_file_location("core_cutover_root_for_slug_parity", _CORE_CUTOVER_ROOT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module  # dataclasses needs this in sys.modules to resolve
    spec.loader.exec_module(module)
    return dict(module.FORGE_SLUGS)


def _chain_reason(key: str, root: str) -> str:
    real = json.loads(REAL_ROSTER.read_text(encoding="utf-8"))
    for rule in real["session_denials"]:
        if rule["id"] == "chain-write-off-the-writer":
            return str(rule["reason"][key]).format(root=root, slug=_core_forge_slugs()[root])
    raise KeyError("chain-write-off-the-writer")


def _flag_tree(directory: Path, root: str) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    tree = directory / "flags.json"
    entry = {
        "state": "ENABLED",
        "variants": {"local-recipes": "local-recipes", "foundry": "foundry"},
        "defaultVariant": root,
    }
    tree.write_text(json.dumps({"flags": {"pyforge.cutover_root": entry}}), encoding="utf-8")
    return tree


@pytest.mark.parametrize("rel", _CHAIN_PATHS)
def test_chain_write_flipped_tree_denies_on_claude(fake_repo: Path, tmp_path: Path, rel: str) -> None:
    tree = _flag_tree(tmp_path / "flipped", "foundry")
    result = _run(_claude_write(str(fake_repo / rel), fake_repo), fake_repo, {"PYFORGE_FLAGS_PATH": str(tree)})
    assert result.returncode == 0
    assert _claude_deny_reason(result) == _chain_reason("off_writer", "foundry")


def test_chain_write_flipped_tree_warns_on_cursor(fake_repo: Path, tmp_path: Path) -> None:
    tree = _flag_tree(tmp_path / "flipped", "foundry")
    result = _run(
        _cursor_after_edit(str(fake_repo / "docs" / "dreams" / "pyforge-steward.md"), fake_repo),
        fake_repo,
        {"PYFORGE_FLAGS_PATH": str(tree)},
    )
    # Cursor has no before-edit deny: the signal is stderr plus a non-zero exit.
    assert result.stdout.strip() == ""
    assert result.returncode == 1
    assert _chain_reason("off_writer", "foundry") in result.stderr


def test_chain_write_on_the_writer_is_allowed(fake_repo: Path, tmp_path: Path) -> None:
    """The tree lives in the checkout the write lands in and is found by core's walk-up from
    that checkout, though the hook process itself runs outside it."""
    _flag_tree(fake_repo / "src" / "platform" / "config", "local-recipes")
    outside = tmp_path / "outside"
    outside.mkdir()
    for rel in _CHAIN_PATHS:
        claude = _run(_claude_write(str(fake_repo / rel), fake_repo), outside)
        assert claude.returncode == 0, claude.stderr
        assert claude.stdout.strip() == ""
    cursor = _run(_cursor_after_edit(str(fake_repo / _CHAIN_PATHS[0]), fake_repo), outside)
    assert cursor.returncode == 0, cursor.stderr
    assert cursor.stderr.strip() == ""


@pytest.mark.parametrize("root", ["local-recipes", "foundry"])
@pytest.mark.parametrize("rel", _NON_CHAIN_PATHS)
def test_chain_write_non_chain_path_allowed_under_either_flag(
    fake_repo: Path, tmp_path: Path, root: str, rel: str
) -> None:
    tree = _flag_tree(tmp_path / root, root)
    result = _run(_claude_write(str(fake_repo / rel), fake_repo), fake_repo, {"PYFORGE_FLAGS_PATH": str(tree)})
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == ""


def test_chain_write_outside_the_checkout_is_not_judged(fake_repo: Path, tmp_path: Path) -> None:
    tree = _flag_tree(tmp_path / "flipped", "foundry")
    elsewhere = tmp_path / "elsewhere" / "docs" / "dreams" / "x.md"
    result = _run(_claude_write(str(elsewhere), fake_repo), fake_repo, {"PYFORGE_FLAGS_PATH": str(tree)})
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == ""


def test_chain_write_path_with_nul_does_not_crash(fake_repo: Path, tmp_path: Path) -> None:
    """`os.path.realpath` raises ValueError on an embedded NUL: the chain-path matcher must
    degrade as it does for a path outside the checkout, and the same path without the NUL
    still denies."""
    tree = _flag_tree(tmp_path / "flipped", "foundry")
    env = {"PYFORGE_FLAGS_PATH": str(tree)}
    rel = _CHAIN_PATHS[0]
    nul = _run(_claude_write(str(fake_repo / rel) + "\x00x", fake_repo), fake_repo, env)
    assert nul.returncode == 0, nul.stderr
    assert "Traceback" not in nul.stderr
    clean = _run(_claude_write(str(fake_repo / rel), fake_repo), fake_repo, env)
    assert _claude_deny_reason(clean) == _chain_reason("off_writer", "foundry")


def test_chain_write_default_source_denies(fake_repo: Path) -> None:
    """No PYFORGE_FLAGS_PATH and no tree in the checkout: `root_of_record()` answers the default,
    which proves no writer."""
    result = _run(_claude_write(str(fake_repo / _CHAIN_PATHS[0]), fake_repo), fake_repo)
    assert result.returncode == 0, result.stderr
    assert _claude_deny_reason(result) == _chain_reason("default", "local-recipes")


def test_chain_write_unreadable_tree_exits_2(fake_repo: Path, tmp_path: Path) -> None:
    bad = tmp_path / "bad" / "flags.json"
    bad.parent.mkdir()
    bad.write_text("{not json", encoding="utf-8")
    result = _run(
        _claude_write(str(fake_repo / _CHAIN_PATHS[0]), fake_repo),
        fake_repo,
        {"PYFORGE_FLAGS_PATH": str(bad)},
    )
    # Exit 2: Claude Code's PreToolUse blocks only on exit 2 (see test_missing_session_denials_fails_loud).
    assert result.returncode == 2
    assert "CutoverRootError" in result.stderr
    assert result.stdout.strip() == ""


def test_chain_write_matcher_removal_is_loud(hook_module, monkeypatch: pytest.MonkeyPatch) -> None:
    trimmed = {k: v for k, v in hook_module.MATCHERS.items() if k != "chain-write-off-the-writer"}
    monkeypatch.setattr(hook_module, "MATCHERS", trimmed)
    with pytest.raises(RuntimeError, match="drifted") as excinfo:
        hook_module.load_denial_rules(REPO_ROOT)
    assert "chain-write-off-the-writer" in str(excinfo.value)


def test_slug_parity_hook_reads_core_forge_slugs(hook_module) -> None:
    """The hook's own slug is core's `FORGE_SLUGS[roots.this]`, never a literal of its own."""
    roots = json.loads(REAL_ROSTER.read_text(encoding="utf-8"))["roots"]
    assert hook_module._this_forge_slug() == _core_forge_slugs()[roots["this"]]


# --------------------------------------------------------------------------
# Steward Story 134.2 (DW-steward-review-2026-11-24-4): the hook reads every
# form of a command its rules name. Each case is data on the hook's stdin --
# no refused command is ever run. A case id names the reported form.
# --------------------------------------------------------------------------


#: What the move to BMAD v7 retired (steward Story 165.8): the v6 store's folder, its epics file and sprint ledger,
#: the Spec rule's v6 writers and the governance Spec folders; no denial may name one. A repository path a denial
#: names must also exist, which holds a removed script (the project switch among them) to the same rule.
_RETIRED_NAMES = (
    "planning-artifacts",
    "epics.md",
    "sprint-status-ledger.yaml",
    "sprint-ledger-sync",
    "memlog.py",
    "docs/governance/spec-",
    "_bmad/bmm/config.yaml",
)
_ROSTER_PATH_RE = re.compile(r"(?<![\w./-])((?:scripts|docs|src|tests|\.claude|_bmad)/[A-Za-z0-9_./-]*[A-Za-z0-9_])")


def _denial_texts(rule: dict[str, Any]) -> list[str]:
    reason = rule.get("reason")
    reasons = list(reason.values()) if isinstance(reason, dict) else [reason]
    return [str(rule.get("trigger", "")), *(str(r) for r in reasons)]


def test_no_denial_trigger_or_reason_names_a_retired_file() -> None:
    """Steward Story 165.8's Then: a test reads the roster and fails when a `trigger` or a `reason` names a retired
    file -- one of the names the move retired, or a repository path that no longer exists."""
    roster = json.loads(REAL_ROSTER.read_text(encoding="utf-8"))
    named: list[tuple[str, str]] = []
    for rule in roster["session_denials"]:
        for text in _denial_texts(rule):
            named += [(rule["id"], name) for name in _RETIRED_NAMES if name in text]
            named += [
                (rule["id"], path)
                for path in _ROSTER_PATH_RE.findall(text)
                if not any(c in path for c in "*?") and not (REPO_ROOT / path).exists()
            ]
    assert named == []


def test_the_retired_file_check_reads_a_planted_retired_name(tmp_path: Path) -> None:
    rule = {"id": "x", "trigger": "a write to epics.md", "reason": {"a": "run `scripts/gone.py`"}}
    texts = _denial_texts(rule)
    assert [n for t in texts for n in _RETIRED_NAMES if n in t] == ["epics.md"]
    assert [p for t in texts for p in _ROSTER_PATH_RE.findall(t)] == ["scripts/gone.py"]


def _real_rule_reason(rule_id: str, key: Optional[str] = None) -> str:
    real = json.loads(REAL_ROSTER.read_text(encoding="utf-8"))
    for rule in real["session_denials"]:
        if rule["id"] == rule_id:
            reason = rule["reason"]
            return str(reason[key]) if key else str(reason)
    raise KeyError(rule_id)


# Item 1: the six prefixes the row names, then the same class met while fixing.
_PREFIXES_134_2 = {
    "assignment": "FOO=1 {cmd}",
    "env": "env FOO=1 {cmd}",
    "command": "command {cmd}",
    "time": "time {cmd}",
    "subshell": "( {cmd} )",
    "absolute-path": "/usr/bin/{cmd}",
    "env-options": "env -u FOO -i BAR=2 {cmd}",
    "subshell-glued": "({cmd})",
    "brace-group": "{{ {cmd}; }}",
    "nice": "nice -n 5 {cmd}",
    "nohup": "nohup {cmd}",
    "exec": "exec {cmd}",
    "time-p": "time -p {cmd}",
    "shell-keyword": "if true; then {cmd}; fi",
    "negation": "! {cmd}",
    "background": "sleep 1 & {cmd}",
    "assignment-in-shell-c": "FOO=1 bash -c '{cmd}'",
    "stacked": "FOO=1 env BAR=2 time /usr/bin/{cmd}",
}
_PREFIX_IDS_134_2 = list(_PREFIXES_134_2)


def _prefixed(prefix_id: str, command: str) -> str:
    return _PREFIXES_134_2[prefix_id].format(cmd=command)


@pytest.mark.parametrize("prefix_id", _PREFIX_IDS_134_2)
def test_134_2_prefixed_git_commit_on_main_denied(fake_repo: Path, prefix_id: str) -> None:
    command = _prefixed(prefix_id, "git commit -m ok")
    result = _run(_claude_bash(command, fake_repo), fake_repo)
    assert result.returncode == 0
    assert _claude_deny_reason(result) == _real_rule_reason("git-commit-guardrail", "checkout")


@pytest.mark.parametrize(
    "command",
    [
        "git -c user.name=x commit -m ok",
        "git -C . commit -m ok",
        "git --no-pager commit -m ok",
        "git -c user.name=x -C . commit -m ok",
        "FOO=1 /usr/bin/git -c user.name=x commit -m ok",
    ],
)
def test_134_2_git_global_options_before_commit_denied(fake_repo: Path, command: str) -> None:
    result = _run(_claude_bash(command, fake_repo), fake_repo)
    assert _claude_deny_reason(result) == _real_rule_reason("git-commit-guardrail", "checkout")


def test_134_2_git_dash_c_primary_checkout_from_a_worktree_denied(
    fake_repo: Path, fake_worktree: Path
) -> None:
    """`git -C <primary> commit` run from a worktree commits on the primary checkout."""
    result = _run(_claude_bash(f"git -C {fake_repo} commit -m ok", fake_worktree), fake_worktree)
    assert _claude_deny_reason(result) == _real_rule_reason("git-commit-guardrail", "checkout")


@pytest.mark.parametrize("prefix_id", _PREFIX_IDS_134_2)
@pytest.mark.parametrize("verb", ["add numpy", "update"])
def test_134_2_prefixed_pixi_add_or_update_denied(fake_repo: Path, prefix_id: str, verb: str) -> None:
    result = _run(_claude_bash(_prefixed(prefix_id, f"pixi {verb}"), fake_repo), fake_repo)
    assert result.returncode == 0
    assert _claude_deny_reason(result) == _real_rule_reason("pixi-add-or-update")


@pytest.mark.parametrize("prefix_id", _PREFIX_IDS_134_2)
def test_134_2_prefixed_uv_run_outside_repo_root_denied(fake_repo: Path, prefix_id: str) -> None:
    subdir = fake_repo / "subdir"
    result = _run(_claude_bash(_prefixed(prefix_id, "uv run pytest"), subdir), subdir)
    assert result.returncode == 0
    assert _claude_deny_reason(result) == _real_rule_reason("uv-run-outside-repo-root")


@pytest.mark.parametrize("prefix_id", _PREFIX_IDS_134_2)
def test_134_2_prefixed_outward_github_write_denied(fake_repo: Path, prefix_id: str) -> None:
    command = _prefixed(prefix_id, "gh pr comment 1 --repo conda-forge/x-feedstock --body y")
    result = _run(_claude_bash(command, fake_repo), fake_repo)
    assert result.returncode == 0
    assert _claude_deny_reason(result) == _real_rule_reason("outward-github-write")


@pytest.mark.parametrize("prefix_id", _PREFIX_IDS_134_2)
def test_134_2_prefixed_gh_pr_merge_squash_denied(fake_repo: Path, prefix_id: str) -> None:
    result = _run(_claude_bash(_prefixed(prefix_id, "gh pr merge 123 --squash"), fake_repo), fake_repo)
    assert result.returncode == 0
    assert _claude_deny_reason(result) == _real_rule_reason("gh-pr-merge-squash")


@pytest.mark.parametrize("prefix_id", ["assignment", "env", "time", "subshell", "absolute-path"])
def test_134_2_prefixed_outward_package_submission_denied(fake_repo: Path, prefix_id: str) -> None:
    for inner in ("feedrattler x-feedstock", "pixi run -e local-recipes submit-pr x"):
        result = _run(_claude_bash(_prefixed(prefix_id, inner), fake_repo), fake_repo)
        assert _claude_deny_reason(result) == _real_rule_reason("outward-package-submission"), inner


def test_134_2_env_gh_repo_names_the_foreign_repository(fake_repo: Path) -> None:
    """`env GH_REPO=<foreign> gh ...`: the assignment `env` carries still names the target."""
    result = _run(_claude_bash("env GH_REPO=conda-forge/x gh issue comment 1 -b y", fake_repo), fake_repo)
    assert _claude_deny_reason(result) == _real_rule_reason("outward-github-write")


# Item 2: `gh api` -- the method wherever it stands, and the `=` field forms.
_FOREIGN_COMMENTS = "repos/conda-forge/x/issues/1/comments"


@pytest.mark.parametrize(
    "command",
    [
        f"gh api {_FOREIGN_COMMENTS} -X POST",
        f"gh api {_FOREIGN_COMMENTS} -XPOST",
        f"gh api {_FOREIGN_COMMENTS} --method POST",
        f"gh api {_FOREIGN_COMMENTS} --method=POST",
        f"gh api -XPOST {_FOREIGN_COMMENTS}",
        f"gh api {_FOREIGN_COMMENTS} --method=delete",
        f"gh api -H 'Accept: application/vnd.github+json' {_FOREIGN_COMMENTS} -X PATCH",
        "gh api repos/conda-forge/x/pulls --field=title=t",
        "gh api repos/conda-forge/x/pulls --raw-field=title=t",
        "gh api repos/conda-forge/x/pulls -f=title=t",
        "gh api repos/conda-forge/x/pulls -F=title=t",
        "gh api repos/conda-forge/x/pulls --input=body.json",
        "gh api repos/conda-forge/x/pulls --field title=t",
        f"FOO=1 /usr/local/bin/gh api {_FOREIGN_COMMENTS} --method=POST",
        # A write method anywhere on the line wins over an explicit GET (gh keeps the
        # last value it is given): review finding 1 of Story 134.2.
        "gh api --method GET repos/other/repo/issues/1 -X DELETE",
        "gh api -X GET repos/other/repo/issues --method POST -f title=x",
        "gh api -X GET -X POST repos/other/repo/issues",
        "gh api --method=GET repos/other/repo/issues --method=PATCH",
        "gh api repos/other/repo/issues -X GET -XPUT",
        "gh api repos/other/repo/issues -f title=x -X GET --method DELETE",
        "gh api -X=GET repos/other/repo/issues -X=POST",
        "gh api -X POST repos/other/repo/issues -X GET",
        "gh api --method DELETE -X GET repos/other/repo/issues/1",
    ],
)
def test_134_2_gh_api_write_read_wherever_it_stands(fake_repo: Path, command: str) -> None:
    result = _run(_claude_bash(command, fake_repo), fake_repo)
    assert result.returncode == 0
    assert _claude_deny_reason(result) == _real_rule_reason("outward-github-write")


# Item 3: deletion forms. The local-repository endpoint isolates the protected-ref rule:
# the outward-write rule allows a write to this checkout's own repository.
_LOCAL_LOOP_REF = "repos/rxm7706/local-recipes/git/refs/heads/loop/x"


@pytest.mark.parametrize(
    "command",
    [
        f"gh api --method=DELETE {_LOCAL_LOOP_REF}",
        f"gh api {_LOCAL_LOOP_REF} --method=DELETE",
        f"gh api {_LOCAL_LOOP_REF} --method DELETE",
        f"gh api {_LOCAL_LOOP_REF} -X DELETE",
        f"gh api {_LOCAL_LOOP_REF} -XDELETE",
        f"gh api {_LOCAL_LOOP_REF} -X=DELETE",
        "git fetch -p -P origin",
        "git fetch -pP origin",
        "git fetch --prune -P origin",
        "git fetch -p --prune-tags origin",
        "git branch -Df attempt-preserve/run-1",
        "git branch -fD loop/x",
        "git branch -f -D loop/x",
        "git branch -r -d loop/x",
        "git branch --force --delete loop/x",
        "git update-ref --no-deref -d refs/heads/loop/x",
        "git update-ref -m gone -d refs/heads/loop/x",
        "git push origin +:refs/heads/loop/x",
        "git push origin +:loop/x",
        "git push origin +:refs/tags/preserve/a",
        "git push -fd origin loop/x",
        "git tag -f -d archive/x",
        "git -c core.pager=cat push origin --delete loop/x",
        "git -c core.pager=cat branch -D loop/x",
        "/usr/bin/git push origin --delete loop/x",
        "FOO=1 env /usr/bin/git branch -D loop/x",
    ],
)
def test_134_2_protected_ref_deletion_forms_denied(fake_repo: Path, command: str) -> None:
    result = _run(_claude_bash(command, fake_repo), fake_repo)
    assert result.returncode == 0
    assert _claude_deny_reason(result) == _real_rule_reason("protected-ref-deletion")


@pytest.mark.parametrize(
    "command",
    [
        "git branch -Df fix/x",
        "git branch -f -D fix/x",
        "git push origin +:fix/x",
        "git update-ref --no-deref -d refs/heads/fix/x",
        "git -c core.pager=cat branch -D fix/x",
        "/usr/bin/git branch -D fix/x",
    ],
)
def test_134_2_unreachable_ref_deletion_forms_denied(fake_repo: Path, command: str) -> None:
    _ensure_origin_main(fake_repo)
    _git(["switch", "-c", "fix/x"], fake_repo)
    _git(["commit", "--allow-empty", "-m", "orphan-only"], fake_repo)
    _git(["switch", "main"], fake_repo)
    result = _run(_claude_bash(command, fake_repo), fake_repo)
    assert _claude_deny_reason(result) == _real_rule_reason("unreachable-ref-deletion", "unreachable")


@pytest.mark.parametrize(
    "command",
    [
        "git -c core.pager=cat push fork b",
        "git -c core.pager=cat -c a.b=c push fork b",
        "/usr/bin/git push fork b",
        "( git push fork b )",
    ],
)
def test_134_2_outward_git_push_forms_denied(push_fixture: Path, command: str) -> None:
    result = _run(_claude_bash(command, push_fixture), push_fixture)
    assert _claude_deny_reason(result) == _real_rule_reason("outward-git-push")


# Item 4: a commit message the command text carries on stdin.
_ATTRIBUTION = "Co-Authored-By: Claude <noreply@anthropic.com>"


@pytest.mark.parametrize(
    "command",
    [
        f"git commit -F - <<'EOF'\nfix: something\n\n{_ATTRIBUTION}\nEOF",
        f"git commit -F - <<EOF\nfix: something\n\n{_ATTRIBUTION}\nEOF\n",
        f"git commit --file=- <<-'MSG'\n\tfix: something\n\n\t{_ATTRIBUTION}\n\tMSG",
        f"git commit -aF - <<'EOF'\nfix: something\n\n{_ATTRIBUTION}\nEOF",
        f"cat <<'EOF' | git commit -F -\nfix: something\n\n{_ATTRIBUTION}\nEOF",
        f'git commit -F - <<< "fix: something\n\n{_ATTRIBUTION}"',
        f"git commit --file - <<<'fix: something\n\n{_ATTRIBUTION}'",
        f"printf 'fix: something\\n\\n{_ATTRIBUTION}\\n' | git commit -F -",
        f"printf '%s\\n' 'fix: something' '' '{_ATTRIBUTION}' | git commit -F -",
        f"echo -e 'fix: something\\n\\n{_ATTRIBUTION}' | git commit -F -",
        f"echo '{_ATTRIBUTION}' | git commit --file=-",
        f"echo '{_ATTRIBUTION}' | git commit -F /dev/stdin",
        f"echo '{_ATTRIBUTION}' | FOO=1 /usr/bin/git -c user.name=x commit -F -",
        f"git commit -m'fix: something\n\n{_ATTRIBUTION}'",
    ],
)
def test_134_2_commit_message_on_stdin_read_for_attribution(fake_worktree: Path, command: str) -> None:
    result = _run(_claude_bash(command, fake_worktree), fake_worktree)
    assert result.returncode == 0
    assert _claude_deny_reason(result) == _real_rule_reason("git-commit-guardrail", "attribution")


def test_134_2_unterminated_here_document_reads_to_the_end(fake_worktree: Path) -> None:
    """bash runs an unterminated here-document to the end of the text; so does the scan."""
    command = f"git commit -F - <<'EOF'\nfix: something\n\n{_ATTRIBUTION}\n"
    result = _run(_claude_bash(command, fake_worktree), fake_worktree)
    assert _claude_deny_reason(result) == _real_rule_reason("git-commit-guardrail", "attribution")


# The pattern the linear scan replaced (review finding 3); kept here as the oracle.
_OLD_HEREDOC_RE = re.compile(
    r"<<(?!<)-?[ \t]*(?P<quote>['\"]?)(?P<tag>[A-Za-z_][A-Za-z0-9_]*)(?P=quote)[^\n]*\n"
    r"(?P<body>.*?)^[ \t]*(?P=tag)[ \t]*$",
    re.DOTALL | re.MULTILINE,
)


@pytest.mark.parametrize(
    "text",
    [
        f"git commit -F - <<'EOF'\nfix: something\n\n{_ATTRIBUTION}\nEOF",
        f"git commit -F - <<EOF\nfix: something\n\n{_ATTRIBUTION}\nEOF\n",
        f"git commit --file=- <<-'MSG'\n\tfix: something\n\n\t{_ATTRIBUTION}\n\tMSG",
        f"cat <<'EOF' | git commit -F -\nfix: something\n\n{_ATTRIBUTION}\nEOF",
        "git commit -F - <<'EOF'\nfix: something\n\nA clean body.\nEOF",
        "cat <<A <<B\na\nA\nb\nB\n",
        "cat <<A\none\nA\ncat <<\"B\"\ntwo\n  B  \nrest",
        "cat <<EOF\n\nEOF",
        'git commit -m "$(cat <<\'EOF\'\nfix\n\nEOF\n)"',
        "cat <<<word",
        "",
    ],
)
def test_134_2_here_document_scan_matches_the_old_pattern(hook_module, text: str) -> None:
    """Where every here-document is terminated, the linear scan finds exactly the bodies the
    old pattern found."""
    old = [m.group("body") for m in _OLD_HEREDOC_RE.finditer(text)]
    assert hook_module._heredoc_bodies(text) == old


@pytest.mark.parametrize(
    "text",
    [
        "cat <<EOF",
        "cat <<EOF\nno terminator",
        "cat <<A\nopen\ncat <<B\nb\nB\n",
        "cat <<EOFX\nbody\nEOF\n",
        "cat <<'A'\n" * 50 + "tail",
    ],
)
def test_134_2_here_document_scan_reads_more_never_less(hook_module, text: str) -> None:
    """With an unterminated here-document the scan reads to the end of the text, as bash
    does: every body the old pattern found still stands inside what the scan returns."""
    old = [m.group("body") for m in _OLD_HEREDOC_RE.finditer(text)]
    new = hook_module._heredoc_bodies(text)
    assert all(any(body in found for found in new) for body in old)


def test_134_2_many_unterminated_here_documents_scan_quickly(fake_worktree: Path) -> None:
    """The old pattern re-scanned to the end for each `<<TAG` with no terminator (quadratic);
    10,000 of them took about 18 s. The linear scan returns well inside the bound."""
    import time

    command = "git commit -F - " + "<<A\n" * 10_000 + "x" * 50 + " <<B" * 10_000
    started = time.monotonic()
    result = _run(_claude_bash(command, fake_worktree), fake_worktree)
    elapsed = time.monotonic() - started
    assert result.returncode == 0, result.stderr
    assert elapsed < 10.0, elapsed


def test_134_2_commit_message_file_redirected_to_stdin_read(fake_worktree: Path) -> None:
    (fake_worktree / "msg.txt").write_text(f"fix: something\n\n{_ATTRIBUTION}\n", encoding="utf-8")
    for command in ("git commit -F - < msg.txt", "git commit -F - <msg.txt", "cat msg.txt | git commit -F -"):
        result = _run(_claude_bash(command, fake_worktree), fake_worktree)
        assert _claude_deny_reason(result) == _real_rule_reason("git-commit-guardrail", "attribution"), command


# Every command that was allowed and should stay allowed is still allowed.


@pytest.mark.parametrize(
    "command",
    [
        "git commit -F - <<'EOF'\nfix: something\n\nA clean body.\nEOF",
        "printf 'fix: something\\n' | git commit -F -",
        "git commit -F - < no-such-file.txt",
        "FOO=1 git commit -m ok",
        "git commit -F",
        "git commit -F -",
        "git commit -F - < /dev/zero",
        "cat /dev/zero | git commit -F -",
        "env FOO=1 git commit -m ok",
        "time git commit -m ok",
        "( git commit -m ok )",
        "/usr/bin/git commit -m ok",
        "git -c user.name=x commit -m ok",
        "git --no-pager commit -m 'fix: a (parenthesised) note'",
        "grep -n 'Co-Authored-By' docs/x.md",
        "git log --grep='Co-Authored-By' && git commit -m ok",
    ],
)
def test_134_2_commit_in_a_worktree_off_main_stays_allowed(fake_worktree: Path, command: str) -> None:
    result = _run(_claude_bash(command, fake_worktree), fake_worktree)
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == ""


def test_134_2_git_dash_c_worktree_commit_from_the_primary_checkout_stays_allowed(
    fake_repo: Path, fake_worktree: Path
) -> None:
    for command in (
        f"git -C {fake_worktree} commit -m ok",
        f"git -c user.name=x -C {fake_worktree} commit -m ok",
        f"git --no-pager -C {fake_worktree} commit -m ok",
        f"FOO=1 git -C {fake_worktree} commit -m ok",
    ):
        result = _run(_claude_bash(command, fake_repo), fake_repo)
        assert result.returncode == 0, result.stderr
        assert result.stdout.strip() == "", command


@pytest.mark.parametrize(
    "command",
    [
        "PYFORGE_PREFLIGHT_SKIP=1 git push origin b",
        "PYFORGE_PREFLIGHT_SKIP=1 git push -u origin b",
        "PYFORGE_PREFLIGHT_SCOPE=full git push origin b",
        "env PYFORGE_PREFLIGHT_SKIP=1 git push origin b",
        "git -c core.pager=cat push origin b",
        "/usr/bin/git push origin b",
        "( git push origin b )",
        "git push origin b:b",
        "git push origin +b",
        "git push home b",
    ],
)
def test_134_2_documented_pushes_stay_allowed(push_fixture: Path, command: str) -> None:
    result = _run(_claude_bash(command, push_fixture), push_fixture)
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == ""


@pytest.mark.parametrize(
    "command",
    [
        "BMAD_ACTIVE_PROJECT=pyforge-steward pixi run -e pyforge-guild story-status-check",
        "BMAD_ACTIVE_PROJECT=pyforge-steward pixi run --frozen -e pyforge-guild detectors-ci",
        "PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight",
        "time pixi run -e pyforge-guild story-status-check",
        "env FOO=1 pixi run -e local-recipes recipe-build",
        "FOO=1 pixi run -e local-recipes resolve-name mypy",
        "FOO=1 pixi run -e local-recipes submit-pr x --dry-run",
        "pixi run add numpy",
        "FOO=1 pixi list",
        "FOO=1 uv run pytest",
        "env FOO=1 uv run pytest",
        "( uv run pytest )",
        "/usr/bin/uv run pytest",
        "gh pr create --repo rxm7706/local-recipes --title x --body y",
        "FOO=1 gh pr create --repo rxm7706/local-recipes --title x --body y",
        "env FOO=1 gh pr create --repo=rxm7706/local-recipes --title x --body y",
        "/usr/bin/gh pr create -R rxm7706/local-recipes --title x --body y",
        "( gh pr create --repo rxm7706/local-recipes --title x --body y )",
        "gh pr edit 7 --repo rxm7706/local-recipes --add-label maintenance",
        "gh pr merge 7 --merge --repo rxm7706/local-recipes --subject 'Merge a/1-2 into main'",
        "time gh pr merge 123 --merge",
        "GH_REPO=rxm7706/local-recipes gh pr comment 1 --body y",
        "env GH_REPO=rxm7706/local-recipes gh pr comment 1 --body y",
        "gh api rate_limit",
        "gh api repos/conda-forge/x/pulls",
        "gh api repos/conda-forge/x/pulls --paginate --jq '.[].title'",
        "gh api repos/conda-forge/x/pulls -q .",
        "gh api -H 'Accept: application/vnd.github+json' repos/conda-forge/x/pulls",
        "gh api -X GET search/issues -f q=x",
        "gh api search/issues --method GET -f q=x",
        "gh api search/issues --method=GET --field=q=x",
        "gh api graphql -f query='mutation { x }'",
        "FOO=1 /usr/bin/gh api repos/conda-forge/x/pulls",
        "gh api -X PATCH repos/rxm7706/local-recipes/pulls/1 -f title=t",
        "gh api repos/rxm7706/local-recipes/pulls/1 --method=PATCH --field=title=t",
        "gh api repos/rxm7706/local-recipes/git/refs/heads/feature-y --method=GET",
        "command -v feedrattler",
        "command -V pixi",
        "command -v uv",
        "feedrattler --help",
        "git fetch -p origin",
        "git fetch --prune origin",
        "git fetch origin",
        "git fetch -q --tags origin",
        "git branch -m old new",
        "git branch --sort=-committerdate",
        "git branch -a",
        "git branch -vv",
        "git tag -l 'd*'",
        "git tag -n",
        "git update-ref refs/heads/x HEAD",
        "git -c core.pager=cat status",
        "git -c core.pager=cat log -1",
        "( cd subdir && ls )",
        "{ ls; }",
        "if true; then ls; fi",
        "sleep 1 & ls",
        "! true",
        "nohup ls",
        "time",
        "env",
        "env -i",
        "exec",
        "command",
        "FOO=1",
        "FOO=1 BAR=2",
        "(",
        "( )",
        "&",
        "& &",
        "{",
        "then",
        "echo 'unbalanced",
        'echo "unbalanced',
        "env -S",
        "env -S 'ls -la'",
        "timeout 5",
        "nice -n",
        "git",
        "git -c",
        "git -C",
        "git status -F",
        # Story 157.4: `git push origin +:` force-pushes every matching branch, main among them, so it moved to
        # test_157_4_push_to_main_forms_denied_with_its_reason.
        "gh api",
        "gh api -X",
        "gh api --method=",
        "<<<",
        "cat <<EOF",
        "cat <<'EOF'\nhello\nEOF",
        "x=$(git rev-parse HEAD)",
        "echo $((1+2))",
        # A NUL in a `git -C` path degrades as a missing directory does: review finding 2.
        "git -C /tmp/a\u0000b commit -m x",
        "git -C /tmp/a\u0000b status",
    ],
)
def test_134_2_allowed_forms_stay_allowed_and_the_hook_exits_cleanly(fake_repo: Path, command: str) -> None:
    result = _run(_claude_bash(command, fake_repo), fake_repo)
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == ""
    cursor = _run(_cursor_bash(command, fake_repo), fake_repo)
    assert cursor.returncode == 0, cursor.stderr
    assert cursor.stdout.strip() == ""


def test_134_2_merged_branch_and_tag_deletions_stay_allowed(fake_repo: Path) -> None:
    main_tip = _ensure_origin_main(fake_repo)
    _git(["branch", "feature/x", main_tip], fake_repo)
    _git(["update-ref", "refs/remotes/origin/feature/x", main_tip], fake_repo)
    _git(["tag", "feature-tag", main_tip], fake_repo)
    for command in (
        "git branch -d feature/x",
        "git branch -Df feature/x",
        "git branch -f -d feature/x",
        "git push origin --delete feature/x",
        "git push origin +:feature/x",
        "git push origin :feature/x",
        "git update-ref --no-deref -d refs/heads/feature/x",
        "git tag -d feature-tag",
        "FOO=1 /usr/bin/git branch -d feature/x",
    ):
        result = _run(_claude_bash(command, fake_repo), fake_repo)
        assert result.returncode == 0, result.stderr
        assert result.stdout.strip() == "", command


def test_134_2_normal_forms_keep_the_original_tokens(hook_module) -> None:
    """Tightening only: every token list the hook read before is still read; the
    normal form is added beside it, never in its place."""
    command = "FOO=1 env BAR=2 /usr/bin/pixi add numpy && ( git status )"
    before = hook_module.split_subcommands(command)
    after = hook_module.normalised_subcommands(command)
    for tokens in before:
        assert tokens in after
    assert ["FOO=1", "BAR=2", "pixi", "add", "numpy"] in after
    assert ["git", "status"] in after
    assert hook_module.normalised_subcommands("ls -la") == [["ls", "-la"]]


# --------------------------------------------------------------------------
# Steward Story 139.1: the hook reads the commands inside a substitution --
# `$(...)`, backticks, `<(...)` and `>(...)` -- so a denied command wrapped in
# one is denied as its plain form is. Tightening only.
# --------------------------------------------------------------------------


@pytest.mark.parametrize(
    "command",
    [
        "cat $(bash scripts/submit_pr.sh)",
        "cat `bash scripts/submit_pr.sh`",
        "diff <(bash scripts/submit_pr.sh) README.md",
        "tee >(bash scripts/submit_pr.sh) < README.md",
        'echo "$(bash scripts/submit_pr.sh x)"',
        "x=$(pixi add numpy)",
        "echo $(echo $(pixi add numpy))",
        'echo "`pixi update`"',
        "ls $(  pixi add numpy  ) >/dev/null",
        "echo $(echo ')' ; pixi add numpy)",
        # The review's probes: an apostrophe inside double quotes is not a quote,
        "echo \"don't\" $(pixi add numpy)",
        "git status -m \"don't $(pixi add numpy)\"",
        # a `bash -c` payload's own substitutions are read,
        "bash -c 'x=$(pixi add numpy)'",
        'sh -c "echo `pixi add numpy`"',
        'bash -c "echo \\$(pixi add numpy)"',
        'sh -c "echo \\`pixi add numpy\\`"',
        # a here-document body is cut out where it stands, not where its text first occurs,
        "echo 'a'\necho $(pixi add numpy)\ncat <<'EOF'\n'\nEOF",
        # `$'...'` is one quoted word,
        "echo $'\\'' $(pixi add numpy)",
        # an escaped backtick nests,
        "echo `echo \\`pixi add numpy\\``",
        # and bash expands an unquoted here-document's body.
        "cat <<EOF\n$(pixi add numpy)\nEOF",
        "cat <<EOF\nit's `pixi update`\nEOF",
    ],
)
def test_139_1_a_denied_command_inside_a_substitution_is_denied(fake_repo: Path, command: str) -> None:
    result = _run(_claude_bash(command, fake_repo), fake_repo)
    assert _claude_deny_reason(result) is not None, command


@pytest.mark.parametrize(
    "command",
    [
        "echo '$(pixi add numpy)'",
        "echo \\$(pixi add numpy)",
        "echo $((1 + 2))",
        'git log -1 --format="$(echo %h)"',
        "ls $(git rev-parse --show-toplevel)",
        "git status -F - <<'EOF'\nmentions $(pixi add numpy) and `pixi update` in prose\nEOF",
        # A comment is not run,
        "x=1 # $(pixi add numpy)",
        "echo hi # `pixi add numpy`",
        # `<(` inside double quotes is literal,
        'echo "a <(pixi add numpy) b"',
        # and an unquoted here-document's quotes are literal text, not a quoted span.
        "cat <<EOF\nit's fine, \"really\"\nEOF",
    ],
)
def test_139_1_a_substitution_that_runs_nothing_denied_is_allowed(fake_repo: Path, command: str) -> None:
    result = _run(_claude_bash(command, fake_repo), fake_repo)
    assert _claude_deny_reason(result) is None, command


def test_139_1_substitution_bodies_are_read_and_here_documents_are_not(hook_module) -> None:
    bodies = hook_module._substitution_bodies
    assert bodies("a $(b c) d `e f` <(g) >(h)") == ["b c", "e f", "g", "h"]
    assert bodies("a $(b $(c) d)") == ["b $(c) d"]
    assert bodies("echo '$(x)' \\$(y) $((1+2))") == []
    assert bodies("cat <<'EOF'\n$(x) `y`\nEOF\n$(z)") == ["z"]
    assert bodies("cat <<EOF\n$(x) `y`\nEOF\n$(z)") == ["z", "x", "y"]
    assert bodies('echo "it\'s $(x)"') == ["x"]
    assert bodies("echo `a \\`b\\``") == ["a `b`"]
    assert ["c"] in hook_module.normalised_subcommands("a $(b $(c) d)")


# --------------------------------------------------------------------------
# DW-steward-134-2-1: two false denials the operator removed. Each loosening is
# held to the forms that only read; every form that runs or pushes is still denied.
# --------------------------------------------------------------------------


@pytest.mark.parametrize(
    "command",
    [
        "git push -h 2>&1",
        "git push --help 2>/dev/null",
        "git push --dry-run origin main > push.log 2>&1",
        # Story 157.4: `git push 2>&1 origin main` pushes main, so it moved to
        # test_157_4_push_to_main_forms_denied_with_its_reason; the three forms above still show a redirection is
        # never read as the remote.
    ],
)
def test_dw_134_2_1_a_redirection_is_not_the_push_remote(fake_worktree: Path, command: str) -> None:
    result = _run(_claude_bash(command, fake_worktree), fake_worktree)
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == "", command


@pytest.mark.parametrize(
    "command",
    [
        "git push https://github.com/someone/else.git main 2>&1",
        "git push 2>&1 https://github.com/someone/else.git main",
        "git push > push.log https://github.com/someone/else.git main",
        "git push 2> err.log git@github.com:someone/else.git",
        # Story 140.1's review: an operator written bare takes the next word as its target,
        "git push >& origin https://github.com/someone/else.git main",
        "git push <> origin https://github.com/someone/else.git main",
        "git push <<< origin https://github.com/someone/else.git main",
        "git push <& origin https://github.com/someone/else.git main",
        # a `>|` splits the line, so the redirection has no target and the push is not read as `origin`,
        "git push >| log https://github.com/someone/else.git main",
        "git push 2>| log https://github.com/someone/else.git main",
        # and a quoted word is a remote name, never a redirection.
        "git -c 'remote.>x.url=https://github.com/someone/else.git' push '>x' main",
        'git push ">x" main',
        # An option that takes a value is not followed by the remote.
        "git push -o origin https://github.com/someone/else.git main",
        "git push --push-option ci.skip https://github.com/someone/else.git main",
    ],
)
def test_dw_134_2_1_a_foreign_push_is_denied_beside_a_redirection(fake_worktree: Path, command: str) -> None:
    result = _run(_claude_bash(command, fake_worktree), fake_worktree)
    assert _claude_deny_reason(result) is not None, command


def test_a_failed_import_exits_2_naming_the_hook_and_the_module(tmp_path: Path) -> None:
    """steward Story 155.2 (STEWRD-CAP-165, amended 2026-11-29; ruling D18): an interpreter that cannot
    import ``tomllib`` (anything before 3.11) stopped every denial silently: the import ran before the guarded entry, so
    the hook exited 1, which Claude Code reads as non-blocking. It now exits 2 with one line naming itself and the module.
    The failed import is forced with a ``tomllib`` that raises, first on ``PYTHONPATH``."""
    shadow = tmp_path / "shadow"
    shadow.mkdir()
    (shadow / "tomllib.py").write_text(
        "raise ModuleNotFoundError(\"No module named 'tomllib'\", name='tomllib')\n", encoding="utf-8"
    )
    env = {**os.environ, "PYTHONPATH": str(shadow)}
    payload = {"tool_name": "Bash", "tool_input": {"command": "git status"}}

    result = subprocess.run(
        [sys.executable, str(HOOK)], input=json.dumps(payload), capture_output=True, text=True, env=env, check=False
    )

    assert result.returncode == 2, (result.returncode, result.stderr)
    lines = [line for line in result.stderr.splitlines() if line.strip()]
    assert len(lines) == 1, result.stderr
    assert "pre-shell.py" in lines[0]
    assert "tomllib" in lines[0]


@pytest.mark.parametrize("prefix_id", _PREFIX_IDS_134_2)
def test_155_5_prefixed_gh_pr_merge_admin_denied(fake_repo: Path, prefix_id: str) -> None:
    result = _run(_claude_bash(_prefixed(prefix_id, "gh pr merge 1 --merge --admin"), fake_repo), fake_repo)
    assert result.returncode == 0
    assert _claude_deny_reason(result) == _real_rule_reason("gh-pr-merge-admin")


# --------------------------------------------------------------------------
# steward Story 156.5 (STEWRD-CAP-165, amended 2026-11-29): Cursor's before-tool events and the payload
# Cursor sends to the hooks it imports from .claude/settings.json, from captured payloads; an unknown payload on a
# gated tool fails closed.
# --------------------------------------------------------------------------

_CURSOR_FIXTURE = Path(__file__).resolve().parent / "fixtures" / "cursor_hooks" / "payloads-2026.10.22.json"


def _cursor_captured(key: str, workspace: Path, **fill: Any) -> dict[str, Any]:
    """One captured Cursor payload with its placeholders filled for ``workspace``."""
    doc = json.loads(_CURSOR_FIXTURE.read_text(encoding="utf-8"))
    text = json.dumps(doc["payloads"][key])
    text = text.replace("{workspace}", str(workspace)).replace("{transcript_path}", str(workspace / "t.jsonl"))
    payload = json.loads(text)
    tool_input = payload.get("tool_input")
    for name, value in fill.items():
        if isinstance(tool_input, dict) and name in tool_input:
            tool_input[name] = value
        else:
            payload[name] = value
    return payload


def _governed(repo: Path) -> str:
    return str(repo / _ARCHIVED_SPEC)


@pytest.mark.parametrize("tool_name", ["Write", "StrReplace", "Delete"])
def test_cursor_pre_tool_use_edit_of_a_governed_path_is_denied(fake_repo: Path, tool_name: str) -> None:
    payload = _cursor_captured("preToolUse:Write", fake_repo, file_path=_governed(fake_repo))
    payload["tool_name"] = tool_name

    result = _run(payload, fake_repo)

    reason = _cursor_deny_reason(result)
    real = json.loads(REAL_ROSTER.read_text(encoding="utf-8"))["session_denials"]
    (rule,) = [r for r in real if r["id"] == "direct-write-governed-path"]
    assert reason == rule["reason"]["archive"], result
    assert result.returncode == 0


@pytest.mark.parametrize("key", ["preToolUse:Write", "preToolUse:Delete", "imported-claude-hook:preToolUse:Write"])
def test_cursor_pre_tool_use_edit_of_an_ordinary_path_is_allowed(fake_repo: Path, key: str) -> None:
    result = _run(_cursor_captured(key, fake_repo, file_path=str(fake_repo / "src" / "foo.py")), fake_repo)

    assert result.returncode == 0
    assert _cursor_deny_reason(result) is None


@pytest.mark.parametrize("key", ["preToolUse:Shell", "imported-claude-hook:preToolUse:Shell"])
def test_cursor_pre_tool_use_gated_shell_is_denied(fake_repo: Path, key: str) -> None:
    result = _run(_cursor_captured(key, fake_repo, command="pixi add numpy"), fake_repo)

    assert _cursor_deny_reason(result) == _real_session_denial_reason("pixi-add-or-update")


@pytest.mark.parametrize("key", ["preToolUse:MCP:get_conda_name", "imported-claude-hook:preToolUse:MCP:get_conda_name"])
@pytest.mark.parametrize("tool", ["submit_pr", "prepare_submission_branch", "migrate_to_v1"])
def test_cursor_pre_tool_use_mcp_submission_without_dry_run_is_denied(fake_repo: Path, key: str, tool: str) -> None:
    payload = _cursor_captured(key, fake_repo)
    payload["tool_name"] = f"MCP:{tool}"
    payload["tool_input"] = {"recipe_name": "no-such-recipe"}

    result = _run(payload, fake_repo)

    assert _cursor_deny_reason(result) == _real_session_denial_reason("outward-mcp-submission")


def test_cursor_pre_tool_use_mcp_submission_dry_run_and_other_tools_are_allowed(fake_repo: Path) -> None:
    dry = _cursor_captured("preToolUse:MCP:get_conda_name", fake_repo)
    dry["tool_name"], dry["tool_input"] = "MCP:submit_pr", {"recipe_name": "x", "dry_run": True}
    other = _cursor_captured("preToolUse:MCP:get_conda_name", fake_repo)

    for payload in (dry, other):
        result = _run(payload, fake_repo)
        assert result.returncode == 0 and _cursor_deny_reason(result) is None, result


def test_cursor_before_mcp_execution_submission_is_denied(fake_repo: Path) -> None:
    payload = _cursor_captured("beforeMCPExecution:get_conda_name", fake_repo)
    payload["tool_name"], payload["tool_input"] = "submit_pr", json.dumps({"recipe_name": "no-such-recipe"})

    result = _run(payload, fake_repo)

    assert _cursor_deny_reason(result) == _real_session_denial_reason("outward-mcp-submission")


def test_cursor_before_mcp_execution_of_another_server_is_allowed(fake_repo: Path) -> None:
    payload = _cursor_captured("beforeMCPExecution:get_conda_name", fake_repo)
    payload["mcp_server_name"], payload["tool_name"] = "linear", "submit_pr"
    payload["tool_input"] = json.dumps({"recipe_name": "x"})

    result = _run(payload, fake_repo)

    assert result.returncode == 0 and _cursor_deny_reason(result) is None


@pytest.mark.parametrize(
    "payload",
    [
        {"hook_event_name": "BeforeTool", "tool_name": "Write", "tool_input": {"file_path": "x"}},
        {"hook_event_name": "PreToolCall", "tool_name": "Shell", "tool_input": {"command": "ls"}},
        {"tool_name": "Bash", "tool_input": {"command": "ls"}},
        {"hook_event_name": "beforeToolExecution", "tool_name": "MCP:submit_pr", "tool_input": {}},
    ],
    ids=["unknown-event-write", "unknown-event-shell", "no-event-bash", "unknown-event-mcp-submission"],
)
def test_an_unknown_payload_on_a_gated_tool_is_denied_naming_the_hook(fake_repo: Path, payload: dict[str, Any]) -> None:
    result = _run({**payload, "cwd": str(fake_repo)}, fake_repo)

    assert result.returncode == 2, result
    assert ".agents/hooks/pre-shell.py" in result.stderr
    data = json.loads(result.stdout.strip())
    assert data["permission"] == "deny" and ".agents/hooks/pre-shell.py" in data["user_message"]


@pytest.mark.parametrize(
    "payload",
    [
        {"hook_event_name": "BeforeTool", "tool_name": "Read", "tool_input": {"file_path": "x"}},
        {"hook_event_name": "sessionStart"},
        {},
    ],
    ids=["unknown-event-read", "cursor-session-start", "empty"],
)
def test_an_unknown_payload_on_a_non_gated_tool_is_allowed(fake_repo: Path, payload: dict[str, Any]) -> None:
    result = _run({**payload, "cwd": str(fake_repo)}, fake_repo)

    assert result.returncode == 0 and result.stdout.strip() == "", result


def test_cursor_hooks_json_registers_pre_tool_use_for_edits_and_mcp_and_no_after_edit_warn() -> None:
    hooks = json.loads((REPO_ROOT / ".cursor" / "hooks.json").read_text(encoding="utf-8"))["hooks"]

    assert "afterFileEdit" not in hooks
    (entry,) = hooks["preToolUse"]
    assert entry["command"] == "python3 .agents/hooks/pre-shell.py"
    matcher = re.compile(entry["matcher"])
    for tool in ("Write", "StrReplace", "Delete", "MCP:submit_pr"):
        assert matcher.search(tool), tool
    assert not matcher.search("Read")
    assert hooks["beforeShellExecution"][0]["command"] == "python3 .agents/hooks/pre-shell.py"


# --------------------------------------------------------------------------
# steward Story 157.3 (STEWRD-CAP-159 and STEWRD-CAP-165, DW-steward-cursor-pilot-2026-11-30-3): a session can
# neither post the pyforge/preflight-full receipt by hand nor push past the pre-push hook. Each node runs the hook
# through `_hook_child` (in-process since Story 117.56), its payload on stdin, and asserts first that it left no
# traceback (`crash: <its last line>`, ruling D49); each deny asserts the roster entry's reason in Claude's and in
# Cursor's shapes (finding C2).
# --------------------------------------------------------------------------

_SHA_157_3 = "0123456789abcdef0123456789abcdef01234567"


_HOOK_CHILD_WATCHDOG_S: float = 15


class _HookWatchdogExpired(BaseException):
    """`_hook_child`'s watchdog: a `BaseException`, so no handler in the hook can take it for a failed `git` call."""


def _hook_child(
    payload: dict[str, Any],
    cwd: Path,
    env_extra: Optional[dict[str, str]] = None,
    *,
    hook_path: Path = HOOK,
) -> subprocess.CompletedProcess:
    """The hook on one payload; a traceback on its stderr is a crash, never a verdict (D49).

    Steward Story 117.56 (STEWRD-CAP-175): it runs in-process through `_run` (Story 117.37), which
    `test_in_process_runs_match_the_real_process` holds to a real interpreter for each rule and payload shape these
    tests judge. The hook's `__main__` guard prints a traceback for an exception in `main()`, and `_run` captures it,
    so the crash check reads the same text. `_run_process` stopped a call after 15 seconds; a watchdog on this
    thread does the same here and fails this test only. Its exception is no `Exception`, so neither the hook's
    `except OSError` around each `git` call nor its `__main__` guard turns a hang into a verdict, and a call it
    interrupted fails even if something caught it.
    """
    fired: list[bool] = []

    def _expired(_signum: int, _frame: Any) -> None:
        fired.append(True)
        raise _HookWatchdogExpired

    outer, interval = 0.0, 0.0
    previous = signal.signal(signal.SIGALRM, _expired)
    started = time.monotonic()
    try:
        outer, interval = signal.setitimer(signal.ITIMER_REAL, _HOOK_CHILD_WATCHDOG_S)
        try:
            result = _run(payload, cwd, env_extra, hook_path=hook_path)
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)
    except _HookWatchdogExpired:
        fired.append(True)
    finally:
        signal.signal(signal.SIGALRM, previous)
        if outer:  # an outer timer (none today: no pytest-timeout) keeps what it had left
            signal.setitimer(signal.ITIMER_REAL, max(outer - (time.monotonic() - started), 1e-6), interval)
    if fired:
        raise AssertionError(f"crash: the hook ran past {_HOOK_CHILD_WATCHDOG_S} s")
    if "Traceback (most recent call last)" in result.stderr:
        lines = [line for line in result.stderr.splitlines() if line.strip()]
        raise AssertionError(f"crash: {lines[-1]}")
    return result


def _cursor_agent_message(result: subprocess.CompletedProcess) -> Optional[str]:
    out = result.stdout.strip()
    if not out:
        return None
    data = json.loads(out)
    return data.get("agent_message") if data.get("permission") == "deny" else None


def _shell_payloads(command: str, cwd: Path) -> list[tuple[str, dict[str, Any]]]:
    """One shell call in Claude's `PreToolUse`, Cursor's `beforeShellExecution` and Cursor's captured `preToolUse`."""
    return [
        ("claude", _claude_bash(command, cwd)),
        ("cursor", _cursor_bash(command, cwd)),
        ("cursor", _cursor_captured("preToolUse:Shell", cwd, command=command)),
    ]


def _assert_denied_with(rule_id: str, command: str, cwd: Path) -> None:
    reason = _real_session_denial_reason(rule_id)
    for harness, payload in _shell_payloads(command, cwd):
        result = _hook_child(payload, cwd)
        assert result.returncode == 0, (command, result.stderr)
        seen = _claude_deny_reason(result) if harness == "claude" else _cursor_agent_message(result)
        assert seen == reason, (harness, command, result.stdout)


def _assert_allowed(command: str, cwd: Path) -> None:
    for _harness, payload in _shell_payloads(command, cwd):
        result = _hook_child(payload, cwd)
        assert result.returncode == 0, (command, result.stderr)
        assert result.stdout.strip() == "", (command, result.stdout)


# --------------------------------------------------------------------------
# steward Story 117.56 (STEWRD-CAP-175): `_hook_child` runs the hook in-process through `_run`, as the
# rest of this file does, instead of starting an interpreter per payload; its crash check (D49) stays.
# --------------------------------------------------------------------------


def _names_the_hook(args: Any) -> bool:
    items = args if isinstance(args, (list, tuple)) else [args]
    return any("pre-shell.py" in os.fsdecode(item) for item in items if isinstance(item, (str, bytes, os.PathLike)))


def test_117_56_hook_child_starts_no_hook_process(push_fixture: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    real_run, real_popen = subprocess.run, subprocess.Popen

    def guarded_run(*args: Any, **kwargs: Any) -> subprocess.CompletedProcess:
        if _names_the_hook(args[0] if args else kwargs.get("args")):
            raise AssertionError("_hook_child launched pre-shell.py")
        return real_run(*args, **kwargs)

    class GuardedPopen(real_popen):  # type: ignore[misc,valid-type]
        def __init__(self, args: Any, *rest: Any, **kwargs: Any) -> None:
            if _names_the_hook(args):
                raise AssertionError("_hook_child launched pre-shell.py")
            super().__init__(args, *rest, **kwargs)

    monkeypatch.setattr(subprocess, "run", guarded_run)
    monkeypatch.setattr(subprocess, "Popen", GuardedPopen)
    denied = _hook_child(_claude_bash("git push origin HEAD:main", push_fixture), push_fixture)
    assert _claude_deny_reason(denied) == _real_session_denial_reason("git-push-to-main"), denied.stdout
    allowed = _hook_child(_claude_bash("git push origin feature-x", push_fixture), push_fixture)
    assert allowed.returncode == 0 and allowed.stdout.strip() == "", allowed.stdout


def test_117_56_hook_child_still_reports_a_crash_in_main(fake_repo: Path) -> None:
    hook_copy = _install_hook_copy(fake_repo)
    text = hook_copy.read_text(encoding="utf-8")
    assert text.count("def main() -> int:\n") == 1
    hook_copy.write_text(
        text.replace("def main() -> int:\n", "def main() -> int:\n    raise RuntimeError('planted crash')\n"),
        encoding="utf-8",
    )
    with pytest.raises(AssertionError, match=r"^crash: RuntimeError: planted crash$"):
        _hook_child(_claude_bash("ls -la", fake_repo), fake_repo, hook_path=hook_copy)


def test_117_56_hook_child_stops_a_hook_that_hangs(fake_repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    hook_copy = _install_hook_copy(fake_repo)
    text = hook_copy.read_text(encoding="utf-8")
    hook_copy.write_text(
        text.replace("def main() -> int:\n", "def main() -> int:\n    import time\n    time.sleep(30)\n"),
        encoding="utf-8",
    )
    monkeypatch.setattr(sys.modules[__name__], "_HOOK_CHILD_WATCHDOG_S", 0.5)
    with pytest.raises(AssertionError, match=r"^crash: the hook ran past 0.5 s$"):
        _hook_child(_claude_bash("ls -la", fake_repo), fake_repo, hook_path=hook_copy)
    assert signal.getitimer(signal.ITIMER_REAL) == (0.0, 0.0)


def test_117_56_hook_child_stops_a_hook_whose_git_hangs(
    fake_worktree: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The review's case: the hook reads a failed `git` call (`except OSError`) as no evidence and goes on, so a
    watchdog that raised an `OSError` there would let a hang end in a verdict."""
    bin_dir = tmp_path / "slow-git-bin"
    bin_dir.mkdir()
    (bin_dir / "git").write_text("#!/bin/sh\nexec sleep 30\n", encoding="utf-8")
    (bin_dir / "git").chmod(0o755)
    monkeypatch.setattr(sys.modules[__name__], "_HOOK_CHILD_WATCHDOG_S", 0.5)
    started = time.monotonic()
    with pytest.raises(AssertionError, match=r"^crash: the hook ran past 0.5 s$"):
        _hook_child(
            _claude_bash("git push origin feature-x", fake_worktree),
            fake_worktree,
            {"PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}"},
        )
    assert time.monotonic() - started < 5
    assert signal.getitimer(signal.ITIMER_REAL) == (0.0, 0.0)


def test_157_3_receipt_hand_post_denied_with_its_reason(fake_repo: Path) -> None:
    for command in (
        f"gh api -X POST repos/rxm7706/local-recipes/statuses/{_SHA_157_3} -f state=success -f context=pyforge/preflight-full",
        f"gh api repos/rxm7706/local-recipes/statuses/{_SHA_157_3} -f state=success -f context=pyforge/preflight-full",
        f"gh api --method POST repos/{{owner}}/{{repo}}/statuses/{_SHA_157_3} -F state=success",
        f"gh api --method=POST /repos/RXM7706/Local-Recipes/statuses/{_SHA_157_3} --raw-field state=success",
        f"gh api -XPOST repos/rxm7706/local-recipes/statuses/{_SHA_157_3} -f context=ci/another -f state=success",
        f"gh api repos/rxm7706/local-recipes/statuses/{_SHA_157_3} --input body.json",
        f"GH_TOKEN=x gh api repos/rxm7706/local-recipes/statuses/{_SHA_157_3} -f state=success",
        f"gh api https://api.github.com/repos/rxm7706/local-recipes/statuses/{_SHA_157_3} -f state=success",
        f"gh api -f state=success -H 'Accept: application/json' repos/rxm7706/local-recipes/statuses/{_SHA_157_3}",
        f"echo ok && gh api repos/rxm7706/local-recipes/statuses/{_SHA_157_3} -f state=success",
    ):
        _assert_denied_with("preflight-receipt-hand-post", command, fake_repo)


def test_157_3_skips_pre_push_hook_denied_with_its_reason(push_fixture: Path) -> None:
    for command in (
        "git push --no-verify origin b",
        "git push origin b --no-verify",
        "git push --no-veri origin b",
        "git push --no-verif -u origin b",
        "PYFORGE_PREFLIGHT_SKIP=1 git push --no-verify origin b",
        "git -c core.hooksPath=/dev/null push origin b",
        "git -c CORE.HOOKSPATH=/dev/null push origin b",
        "git --config-env=core.hooksPath=EMPTY push origin b",
        "git --config-env core.hooksPath=EMPTY push origin b",
        "GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.hooksPath GIT_CONFIG_VALUE_0=/dev/null git push origin b",
        "env GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=Core.HooksPath GIT_CONFIG_VALUE_0=/dev/null git push origin b",
        "GIT_CONFIG_PARAMETERS=\"'core.hooksPath'='/dev/null'\" git push origin b",
        "GIT_CONFIG_GLOBAL=/tmp/elsewhere.gitconfig git push origin b",
        "env GIT_CONFIG_SYSTEM=/tmp/elsewhere.gitconfig git push origin b",
        "SKIP=pre-push-preflight git push origin b",
        "env SKIP=ruff,pre-push-preflight git push origin b",
    ):
        _assert_denied_with("git-push-skips-pre-push-hook", command, push_fixture)


def test_157_3_sanctioned_receipt_and_push_forms_stay_allowed(fake_worktree: Path) -> None:
    for command in (
        f"pyforge steward preflight receipt post --sha {_SHA_157_3}",
        f"pixi run -e pyforge-guild pyforge steward preflight receipt post --sha {_SHA_157_3} --wait 300",
        f"gh api repos/rxm7706/local-recipes/commits/{_SHA_157_3}/statuses",
        f"gh api repos/rxm7706/local-recipes/commits/{_SHA_157_3}/status",
        f"gh api -X GET repos/rxm7706/local-recipes/statuses/{_SHA_157_3}",
        "PYFORGE_PREFLIGHT_SKIP=1 git push origin feature-x",
        "PYFORGE_PREFLIGHT_SKIP=1 PYFORGE_PREFLIGHT_SKIP_REASON=offline git push origin feature-x",
        "git push origin feature-x",
        "git -c core.pager=cat push origin feature-x",
        "SKIP=ruff git push origin feature-x",
        "git commit --no-verify -m x",
    ):
        _assert_allowed(command, fake_worktree)


# The 157.3 review's H1 and M1: new functions, so the row's first nodes keep their ids (finding C7).


def test_157_3_review_runner_prefixed_or_glued_skips_of_the_pre_push_hook_are_denied(push_fixture: Path) -> None:
    for command in (
        "pixi run git push --no-verify origin b",
        "pixi run -e pyforge-guild git push --no-verify origin b",
        "uv run git push --no-verify origin b",
        "setsid git push --no-verify origin b",
        "stdbuf -o0 git push --no-verify origin b",
        "echo b | xargs git push --no-verify origin",
        "flock /tmp/push.lock git push --no-verify origin b",
        "pixi run env SKIP=pre-push-preflight git push origin b",
        "git push origin b --no-verify>/tmp/push.log",
        "git push origin b --no-verify&",
    ):
        _assert_denied_with("git-push-skips-pre-push-hook", command, push_fixture)


def test_157_3_review_included_config_moved_home_attr_source_and_exports_are_denied(push_fixture: Path) -> None:
    for command in (
        "git -c include.path=/tmp/hooks.gitconfig push origin b",
        "git -c includeIf.gitdir:/home/.path=/tmp/hooks.gitconfig push origin b",
        "GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=include.path GIT_CONFIG_VALUE_0=/tmp/hooks.gitconfig git push origin b",
        "GIT_CONFIG_PARAMETERS=\"'include.path'='/tmp/hooks.gitconfig'\" git push origin b",
        "HOME=/tmp/elsewhere git push origin b",
        "XDG_CONFIG_HOME=/tmp/elsewhere git push origin b",
        "git --attr-source HEAD push --no-verify origin b",
        "git --attr-source HEAD -c core.hooksPath=/dev/null push origin b",
        "export SKIP=pre-push-preflight; git push origin b",
        "export SKIP=pre-push-preflight && git push origin b",
        "declare -x SKIP=pre-push-preflight; git push origin b",
        "SKIP=pre-push-preflight; export SKIP; git push origin b",
        "export GIT_CONFIG_GLOBAL=/tmp/elsewhere.gitconfig; git push origin b",
        "export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.hooksPath GIT_CONFIG_VALUE_0=/dev/null; git push origin b",
    ):
        _assert_denied_with("git-push-skips-pre-push-hook", command, push_fixture)


def test_157_3_review_runner_prefixed_receipt_hand_post_is_denied(fake_repo: Path) -> None:
    for command in (
        f"pixi run gh api -X POST repos/rxm7706/local-recipes/statuses/{_SHA_157_3} -f state=success",
        f"pixi run -e pyforge-guild gh api repos/rxm7706/local-recipes/statuses/{_SHA_157_3} -f state=success",
        f"setsid gh api repos/rxm7706/local-recipes/statuses/{_SHA_157_3} -f state=success",
    ):
        _assert_denied_with("preflight-receipt-hand-post", command, fake_repo)


def test_157_3_review_look_alikes_of_the_skips_stay_allowed(fake_worktree: Path) -> None:
    for command in (
        "echo git push --no-verify origin feature-x",
        "pixi run echo git push --no-verify",
        "git push origin feature-x >/tmp/push.log",
        "pixi run -e pyforge-guild git push origin feature-x",
        "export FOO=bar; git push origin feature-x",
        "export SKIP=ruff; git push origin feature-x",
        "HOME=/tmp/elsewhere git status",
        "git --attr-source HEAD log -1",
        "git -c include.path=/tmp/x.gitconfig log -1",
        f"pixi run gh api repos/rxm7706/local-recipes/commits/{_SHA_157_3}/status",
    ):
        _assert_allowed(command, fake_worktree)


# --------------------------------------------------------------------------
# steward Story 157.4 (STEWRD-CAP-165, DW-steward-cursor-pilot-2026-11-30-4): neither a REST merge nor
# a write that moves main without a pull request passes the session hook; a deletion of main keeps
# protected-ref-deletion's reason, and marshal finalize's promote push, which runs inside marshal, is never a
# session's shell. Same node shape as Story 157.3's: the hook through `_hook_child`, no traceback first (D49).
# --------------------------------------------------------------------------


def test_157_4_rest_merge_denied_with_the_admin_reason(fake_repo: Path) -> None:
    for command in (
        "gh api -X PUT repos/rxm7706/local-recipes/pulls/1/merge",
        "gh api --method PUT repos/{owner}/{repo}/pulls/1/merge",
        "gh api --method=put /repos/RXM7706/Local-Recipes/pulls/2/merge -f merge_method=merge",
        "GH_TOKEN=x gh api -XPUT repos/rxm7706/local-recipes/pulls/3/merge --input body.json",
        "pixi run gh api -X PUT repos/rxm7706/local-recipes/pulls/4/merge",
        "setsid gh api --method PUT repos/{owner}/{repo}/pulls/5/merge",
    ):
        _assert_denied_with("gh-pr-merge-admin", command, fake_repo)


def test_157_4_push_to_main_forms_denied_with_its_reason(push_fixture: Path) -> None:
    for command in (
        "git push origin HEAD:main",
        "git push origin +HEAD:refs/heads/main",
        f"git -C {push_fixture} push origin main",
        "git push 2>&1 origin main",
        "git push origin main:main",
        "git push origin b:refs/heads/main",
        "git push --all origin",
        "git push --branches origin",
        "git push origin +:",
        "git push origin :",
        "git push origin 'refs/heads/*:refs/heads/*'",
        "git push",
        "git push origin",
        "git push origin HEAD",
        "git push -u origin @",
        "PYFORGE_PREFLIGHT_SKIP=1 git push origin main",
        "gh api -X PATCH repos/rxm7706/local-recipes/git/refs/heads/main -f sha=abc",
        "gh api --method POST repos/{owner}/{repo}/merges -f base=main -f head=b",
        "gh api -X PUT repos/rxm7706/local-recipes/contents/README.md -f message=x -f content=eA==",
        "gh api -X PUT repos/rxm7706/local-recipes/contents/README.md -f branch=main -f message=x",
        "gh api -X PUT repos/rxm7706/local-recipes/contents/README.md --input body.json",
        "gh api -X DELETE repos/rxm7706/local-recipes/contents/README.md -f message=x -f sha=abc",
        # behind a runner, and with a redirect or `&` glued to the refspec (as Story 157.3's review found)
        "pixi run git push origin HEAD:main",
        "pixi run -e pyforge-guild git push origin main",
        "setsid git push origin main",
        "stdbuf -o0 git push origin +HEAD:refs/heads/main",
        "git push origin main>/tmp/push.log",
        "git push origin HEAD:main&",
        "pixi run gh api -X PATCH repos/rxm7706/local-recipes/git/refs/heads/main -f sha=abc",
    ):
        _assert_denied_with("git-push-to-main", command, push_fixture)


def test_157_4_negated_dry_run_and_matching_default_pushes_denied_with_its_reason(fake_worktree: Path) -> None:
    for command in (
        "git push --dry-run --no-dry-run origin main",
        "git push -n --no-dry-run origin main",
        "git -c push.default=matching push",
        "git -c PUSH.DEFAULT=matching push origin",
        "GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=push.default GIT_CONFIG_VALUE_0=matching git push",
        "env GIT_CONFIG_PARAMETERS=\"'push.default'='matching'\" git push",
        "export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=push.default GIT_CONFIG_VALUE_0=matching; git push",
        # a refspec or upstream the command line configures, with no refspec given
        "git -c remote.origin.push=HEAD:refs/heads/main push",
        "git -c remote.origin.push=refs/heads/*:refs/heads/* push origin",
        "GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=remote.origin.push GIT_CONFIG_VALUE_0=HEAD:main git push",
        "git -c push.default=upstream -c branch.feature-x.merge=refs/heads/main push",
    ):
        _assert_denied_with("git-push-to-main", command, fake_worktree)
    _git(["config", "push.default", "matching"], fake_worktree)
    _assert_denied_with("git-push-to-main", "git push", fake_worktree)
    _git(["config", "push.default", "upstream"], fake_worktree)
    _git(["config", "branch.feature-x.remote", "origin"], fake_worktree)
    _git(["config", "branch.feature-x.merge", "refs/heads/main"], fake_worktree)
    _assert_denied_with("git-push-to-main", "git push", fake_worktree)
    _assert_denied_with("git-push-to-main", "git push origin", fake_worktree)


def test_157_4_deleting_main_keeps_the_protected_ref_deletion_reason(push_fixture: Path) -> None:
    for command in (
        "git push origin --delete main",
        "git push origin -d main",
        "git push origin :main",
        "git push origin +:refs/heads/main",
        "gh api -X DELETE repos/rxm7706/local-recipes/git/refs/heads/main",
    ):
        _assert_denied_with("protected-ref-deletion", command, push_fixture)


def test_157_4_a_no_verify_push_to_main_reads_the_push_to_main_reason(push_fixture: Path) -> None:
    for command in ("git push --no-verify origin main", "SKIP=pre-push-preflight git push origin HEAD:main"):
        _assert_denied_with("git-push-to-main", command, push_fixture)


def test_157_4_pushes_that_write_nothing_or_another_branch_stay_allowed(fake_worktree: Path) -> None:
    for command in (
        "gh pr merge 1 --merge",
        "gh api repos/rxm7706/local-recipes/pulls/1/merge",
        "gh api repos/rxm7706/local-recipes/git/refs/heads/main",
        "gh api -X PUT repos/rxm7706/local-recipes/contents/README.md -f branch=feature-x -f message=x",
        "git push --dry-run origin main > push.log 2>&1",
        "git push -n origin main",
        "git push --no-dry-run --dry-run origin main",
        "git push -h 2>&1",
        "git push --help 2>/dev/null",
        "git push origin b",
        "git push origin feature-x",
        "git push origin HEAD",
        "git push",
        "git push origin HEAD:refs/heads/b",
        "git push origin main-fix",
        "git push origin main:main-fix",
        "git push origin v1.0",
        "git push origin refs/tags/v1.0:refs/tags/v1.0",
        "git push --tags origin",
        "PYFORGE_PREFLIGHT_SKIP=1 git push origin feature-x",
        "git push ../elsewhere main",
        "pixi run -e pyforge-guild git push origin feature-x",
        "echo git push origin main",
        "git push origin feature-x>/tmp/push.log",
        "git -c remote.origin.push=HEAD:refs/heads/feature-x push",
        "pixi run gh api repos/rxm7706/local-recipes/pulls/1/merge",
    ):
        _assert_allowed(command, fake_worktree)


def test_157_4_an_xargs_push_reads_only_the_refspec_its_line_shows(push_fixture: Path) -> None:
    """`xargs` appends its input, so a push it runs with no refspec on the line may push any branch: never guessed
    to write main (never deny a push of another branch), while a refspec the line shows is read."""
    _assert_allowed("echo b | xargs git push origin", push_fixture)
    _assert_allowed("echo origin b | xargs git push", push_fixture)
    _assert_denied_with("git-push-to-main", "echo x | xargs git push origin main", push_fixture)
    _assert_denied_with("git-push-to-main", "echo origin | xargs git push --all", push_fixture)


def test_157_4_dispatch_land_finalize_session_command_allowed(fake_worktree: Path) -> None:
    _assert_allowed(
        "pixi run -e pyforge-guild python -m pyforge.marshal.dispatch_land_finalize example-slug 157-4-key "
        f"{fake_worktree}",
        fake_worktree,
    )


# Story 157.4's review follow-up (review-157-4: H1, M1-M6): new functions, so the row's first nodes keep their ids
# (finding C7). Each form below was allowed at 73e2597304 (M6's, denied there) and git reads it as the comment says.


def test_157_4_review_mirror_pushes_to_this_repository_are_denied(fake_worktree: Path) -> None:
    """H1: a mirror push force-writes main and deletes what the clone lacks; protected-ref-deletion reads only a
    remote named origin, so every other spelling is git-push-to-main's."""
    _git(["remote", "add", "upstream", "https://github.com/rxm7706/local-recipes.git"], fake_worktree)
    for command in (
        "git push --mirror https://github.com/rxm7706/local-recipes.git",
        "git push --mirror upstream",
        "git push --mir upstream",
        "git -c remote.origin.mirror=true push origin",
        "git -c remote.origin.mirror push",
    ):
        _assert_denied_with("git-push-to-main", command, fake_worktree)


def test_157_4_review_option_values_repo_abbreviations_and_heads_spellings_are_read_as_git_reads_them(
    fake_worktree: Path, push_fixture: Path
) -> None:
    """M1 and M2: an option's value is no option, the positional repository wins over --repo, a unique prefix of a
    long option is that option, and heads/main is main."""
    for command in (
        "git push --receive-pack -h origin HEAD:main",
        "git push --exec --dry-run origin HEAD:main",
        "git push -o --help origin HEAD:main",
        "git push --receive-pack -n origin main",
        "git push --repo=fork origin HEAD:main",
        "git push --repo ../x origin HEAD:main",
        "git push --al origin",
        "git push --bra origin",
        "git push --dry-run --no-dry origin main",
        "git push origin HEAD:heads/main",
        "git push origin heads/main",
    ):
        _assert_denied_with("git-push-to-main", command, fake_worktree)
    _assert_denied_with("git-push-to-main", "git push --receive-pack -d", push_fixture)


def test_157_4_review_eval_function_and_conda_run_routes_are_denied(fake_repo: Path, push_fixture: Path) -> None:
    """M3: the shell runs an eval's words and a defined function's body again, and conda run is a runner; the
    receipt's two denials read them too."""
    for rule_id, command in (
        ("git-push-to-main", "eval git push origin HEAD:main"),
        ("git-push-to-main", "f() { git push origin HEAD:main; }; f"),
        ("git-push-to-main", "function f { git push origin HEAD:main; }; f"),
        ("git-push-to-main", "conda run -n base git push origin HEAD:main"),
        ("git-push-to-main", "eval gh api -X PATCH repos/rxm7706/local-recipes/git/refs/heads/main -f sha=abc"),
        ("gh-pr-merge-admin", "eval gh api -X PUT repos/rxm7706/local-recipes/pulls/1/merge"),
        ("git-push-skips-pre-push-hook", "eval git push --no-verify origin b"),
        ("preflight-receipt-hand-post", f"eval gh api repos/rxm7706/local-recipes/statuses/{_SHA_157_3} -f state=success"),
    ):
        _assert_denied_with(rule_id, command, push_fixture)


def test_157_4_review_url_rewrites_and_query_strings_to_main_are_denied(fake_worktree: Path, fake_repo: Path) -> None:
    """M4 and M5: a line's url.<base>.insteadOf turns a path into this repository, and GitHub routes a query string
    as it routes the bare endpoint."""
    for command in (
        "git -c url.https://github.com/rxm7706/local-recipes.git.insteadOf=/tmp/lr push /tmp/lr HEAD:main",
        "git -c url.https://github.com/rxm7706/local-recipes.git.pushInsteadOf=../lr push ../lr HEAD:main",
        "gh api -X PATCH 'repos/rxm7706/local-recipes/git/refs/heads/main?x=1' -f sha=abc",
        "gh api -X POST 'repos/rxm7706/local-recipes/merges?x=1' -f base=main -f head=b",
    ):
        _assert_denied_with("git-push-to-main", command, fake_worktree)
    _assert_denied_with("gh-pr-merge-admin", "gh api -X PUT 'repos/rxm7706/local-recipes/pulls/1/merge?x=1'", fake_repo)


def test_157_4_review_a_tag_push_or_an_abbreviated_dry_run_on_main_stays_allowed(push_fixture: Path) -> None:
    """M6: with main checked out, --tags stands for the refspecs (only refs/tags/* is pushed), and --dry is
    --dry-run; a redirect before a real remote is still no remote (the 134.2 point the moved case made)."""
    for command in (
        "git push --tags origin",
        "git push --tags",
        "git push --dry origin main",
        "git push 2>&1 origin feature-x",
    ):
        _assert_allowed(command, push_fixture)


# --------------------------------------------------------------------------
# steward Story 158.1 (STEWRD-CAP-165, amended 2026-11-30): the MCP rule reads a conda_forge_server
# submission tool in every harness spelling and under any server-name prefix, through main(), in every envelope:
# Claude's PreToolUse, Cursor's preToolUse and Cursor's beforeMCPExecution (findings B7 and M14).
# --------------------------------------------------------------------------

_SPELLINGS_158_1 = (
    "mcp__plugin_cfe_conda_forge_server__submit_pr",
    "mcp__conda-forge-server__submit_pr",
    "mcp__Conda-Forge-Server__submit_pr",
    "mcp_conda_forge_server_submit_pr",
    "conda_forge_server-submit_pr",
    "conda-forge-server/submit_pr",
    "conda_forge_server.migrate_to_v1",
    "MCP:submit_pr",
)
_CLAUDE_SPELLINGS_158_1 = tuple(s for s in _SPELLINGS_158_1 if s.startswith("mcp__"))


def _mcp_envelopes(tool_name: str, tool_input: dict[str, Any], cwd: Path, server: str = "conda_forge_server"):
    """One MCP call in each envelope: (harness, payload)."""
    claude = _claude_mcp(tool_name, tool_input, cwd)
    pre = _cursor_captured("preToolUse:MCP:get_conda_name", cwd)
    pre["tool_name"], pre["tool_input"] = tool_name, dict(tool_input)
    before = _cursor_captured("beforeMCPExecution:get_conda_name", cwd)
    before["tool_name"], before["tool_input"], before["mcp_server_name"] = tool_name, json.dumps(tool_input), server
    return [("claude", claude), ("cursor", pre), ("cursor", before)]


def _mcp_deny_reason(harness: str, result: subprocess.CompletedProcess) -> Optional[str]:
    return _claude_deny_reason(result) if harness == "claude" else _cursor_agent_message(result)


def test_158_1_submission_tool_denied_in_every_spelling_and_envelope_with_its_reason(fake_repo: Path) -> None:
    reason = _real_session_denial_reason("outward-mcp-submission")
    for spelling in _SPELLINGS_158_1:
        for harness, payload in _mcp_envelopes(spelling, {"recipe_name": "no-such-recipe"}, fake_repo):
            result = _hook_child(payload, fake_repo)
            assert result.returncode == 0, (spelling, payload["hook_event_name"], result.stderr)
            assert _mcp_deny_reason(harness, result) == reason, (spelling, payload["hook_event_name"], result.stdout)
    bare = _mcp_envelopes("submit_pr", {"recipe_name": "x"}, fake_repo, server="cfe_conda_forge_server")[2]
    assert _mcp_deny_reason("cursor", _hook_child(bare[1], fake_repo)) == reason


def test_158_1_dry_run_submission_allowed_in_every_spelling_and_envelope(fake_repo: Path) -> None:
    for spelling in (s for s in _SPELLINGS_158_1 if not s.endswith("migrate_to_v1")):
        for _harness, payload in _mcp_envelopes(spelling, {"recipe_name": "x", "dry_run": True}, fake_repo):
            result = _hook_child(payload, fake_repo)
            assert result.returncode == 0 and result.stdout.strip() == "", (spelling, payload["hook_event_name"])


def test_158_1_detect_reads_an_unprefixed_spelling_as_mcp_in_each_envelope(hook_module) -> None:
    for spelling in _SPELLINGS_158_1:
        assert hook_module.detect({"hook_event_name": "PreToolUse", "tool_name": spelling}) == ("claude", "mcp")
        assert hook_module.detect({"hook_event_name": "preToolUse", "tool_name": spelling}) == ("cursor", "mcp")
        assert hook_module.detect({"hook_event_name": "beforeMCPExecution", "tool_name": spelling}) == ("cursor", "mcp")


def test_158_1_another_servers_tool_stays_allowed(fake_repo: Path) -> None:
    for spelling in ("mcp__linear__submit_pr", "linear-submit_pr", "mcp_linear_submit_pr", "mcp__conda_forge_serverx__submit_pr"):
        for _harness, payload in _mcp_envelopes(spelling, {"recipe_name": "x"}, fake_repo, server="linear"):
            result = _hook_child(payload, fake_repo)
            assert result.returncode == 0 and result.stdout.strip() == "", (spelling, payload["hook_event_name"])
    for name in ("mcp__conda_forge_server__validate_recipe", "submit_pr"):
        claude = _hook_child(_claude_mcp(name, {"recipe_name": "x"}, fake_repo), fake_repo)
        assert claude.returncode == 0 and claude.stdout.strip() == "", name


def test_158_1_unknown_payload_with_a_prefixed_name_fails_closed(fake_repo: Path) -> None:
    payload = {
        "hook_event_name": "BeforeTool",
        "tool_name": "mcp__plugin_cfe_conda_forge_server__submit_pr",
        "tool_input": {"recipe_name": "x"},
        "cwd": str(fake_repo),
    }

    result = _run_process(payload, fake_repo)

    assert result.returncode == 2, result
    assert ".agents/hooks/pre-shell.py" in result.stderr
    assert ".agents/hooks/pre-shell.py" in json.loads(result.stdout.strip())["agent_message"]


def test_158_1_claude_settings_mcp_matcher_reaches_every_prefixed_and_mixed_case_spelling() -> None:
    # Steward Story 168.4: the matcher is every `mcp__` tool, read as Claude Code reads a matcher with a regex
    # character in it, an unanchored JavaScript regular expression; the hook allows a tool no rule governs.
    settings = json.loads((REPO_ROOT / ".claude" / "settings.json").read_text(encoding="utf-8"))
    (entry,) = [e for e in settings["hooks"]["PreToolUse"] if e.get("matcher") == "mcp__.*"]
    matcher = re.compile(entry["matcher"])
    for spelling in _CLAUDE_SPELLINGS_158_1 + ("mcp__conda_forge_server__prepare_submission_branch",):
        assert matcher.search(spelling), spelling
    for other in ("Bash", "Read"):
        assert not matcher.search(other), other
    assert entry["hooks"][0]["command"].endswith(".agents/hooks/pre-shell.py")


def test_158_1_cursor_pretooluse_matcher_reaches_every_cursor_spelling() -> None:
    hooks = json.loads((REPO_ROOT / ".cursor" / "hooks.json").read_text(encoding="utf-8"))["hooks"]
    (entry,) = hooks["preToolUse"]
    matcher = re.compile(entry["matcher"])
    for spelling in _SPELLINGS_158_1 + ("MCP:prepare_submission_branch", "conda_forge_server-migrate_to_v1"):
        assert matcher.search(spelling), spelling
    assert not matcher.search("Read")


# --------------------------------------------------------------------------
# steward Story 158.2 (STEWRD-CAP-165, amended 2026-11-30): Antigravity's PreToolUse payload, captured
# from agy 1.5.22 into tests/scripts/fixtures/antigravity_hooks/ (the tool is `toolCall.name` with `toolCall.args`,
# beside `hookEventName`, `cwd` and `workspacePaths`), read by the same script; a deny is agy's
# `{"decision": "deny", "reason": ...}` on stdout. Same node shape as Story 157.3's: the hook through `_hook_child`, no
# traceback first (D49).
# --------------------------------------------------------------------------

_ANTIGRAVITY_FIXTURE = Path(__file__).resolve().parent / "fixtures" / "antigravity_hooks" / "payloads-1.5.22.json"
_ANTIGRAVITY_GATED_TOOLS = ("run_command", "write_file", "edit_file", "call_mcp_tool")


def _antigravity_captured(key: str, workspace: Path, **args: Any) -> dict[str, Any]:
    """One captured agy payload with its placeholders filled for ``workspace`` and ``args`` merged into its call."""
    doc = json.loads(_ANTIGRAVITY_FIXTURE.read_text(encoding="utf-8"))
    text = json.dumps(doc["payloads"][key])
    for placeholder, value in (
        ("{workspace}", str(workspace)),
        ("{transcript_path}", str(workspace / "t.jsonl")),
        ("{artifact_dir}", str(workspace / "artifacts")),
        ("{prompt}", "probe"),
    ):
        text = text.replace(placeholder, value)
    payload = json.loads(text)
    payload["toolCall"]["args"].update(args)
    return payload


def _antigravity_decision(result: subprocess.CompletedProcess) -> Optional[dict[str, Any]]:
    out = result.stdout.strip()
    return json.loads(out) if out else None


def _assert_antigravity_denied(reason: str, payload: dict[str, Any], cwd: Path) -> None:
    result = _hook_child(payload, cwd)
    assert result.returncode == 0, result.stderr
    assert _antigravity_decision(result) == {"decision": "deny", "reason": reason}, result.stdout


def _assert_antigravity_allowed(payload: dict[str, Any], cwd: Path) -> None:
    result = _hook_child(payload, cwd)
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == "", result.stdout


def test_158_2_antigravity_governed_write_denied_with_its_reason(fake_repo: Path) -> None:
    reason = _real_rule_reason("direct-write-governed-path", "archive")
    governed = _governed(fake_repo)
    for key, args in (
        ("PreToolUse:write_file", {"Path": governed}),
        ("PreToolUse:edit_file", {"Path": governed}),
        ("PreToolUse:edit_file:multi", {"Path": governed}),
    ):
        _assert_antigravity_denied(reason, _antigravity_captured(key, fake_repo, **args), fake_repo)


def test_158_2_antigravity_gated_shell_command_denied_with_its_reason(fake_repo: Path) -> None:
    payload = _antigravity_captured(
        "PreToolUse:run_command", fake_repo, CommandLine="pixi add no-such-package-hook-live-probe-158-2"
    )
    _assert_antigravity_denied(_real_rule_reason("pixi-add-or-update"), payload, fake_repo)


def test_158_2_antigravity_mcp_submission_denied_with_its_reason(fake_repo: Path) -> None:
    reason = _real_rule_reason("outward-mcp-submission")
    for server, tool, arguments in (
        ("conda_forge_server", "submit_pr", {"recipe_name": "no-such-recipe-hook-live-probe-158-2"}),
        ("conda_forge_server", "prepare_submission_branch", {"recipe_name": "x", "dry_run": False}),
        ("plugin_cfe_conda_forge_server", "submit_pr", {"recipe_name": "x"}),
        ("conda_forge_server", "migrate_to_v1", {"recipe_name": "x", "dry_run": True}),
    ):
        payload = _antigravity_captured(
            "PreToolUse:call_mcp_tool", fake_repo, ServerName=server, ToolName=tool, Arguments=arguments
        )
        _assert_antigravity_denied(reason, payload, fake_repo)


def test_158_2_antigravity_unreadable_gated_args_fail_closed(fake_repo: Path) -> None:
    for key, missing in (
        ("PreToolUse:run_command", "CommandLine"),
        ("PreToolUse:write_file", "Path"),
        ("PreToolUse:edit_file", "Path"),
        ("PreToolUse:call_mcp_tool", "ToolName"),
    ):
        payload = _antigravity_captured(key, fake_repo)
        del payload["toolCall"]["args"][missing]
        result = _hook_child(payload, fake_repo)
        assert result.returncode == 0, result.stderr
        decision = _antigravity_decision(result)
        assert decision is not None and decision["decision"] == "deny", (key, result.stdout)
        assert ".agents/hooks/pre-shell.py" in decision["reason"], decision


def test_158_2_antigravity_read_ordinary_write_and_dry_run_allowed(fake_repo: Path) -> None:
    governed = _governed(fake_repo)
    for key, args in (
        ("PreToolUse:read_file", {"Path": governed}),
        ("PreToolUse:write_file", {"Path": str(fake_repo / "notes.txt")}),
        ("PreToolUse:edit_file", {"Path": str(fake_repo / "notes.txt")}),
        ("PreToolUse:run_command", {"CommandLine": "echo probe-allow-158-2"}),
        ("PreToolUse:call_mcp_tool", {}),  # the captured call: submit_pr with dry_run true
        ("PreToolUse:call_mcp_tool", {"ServerName": "linear", "ToolName": "submit_pr", "Arguments": {}}),
    ):
        _assert_antigravity_allowed(_antigravity_captured(key, fake_repo, **args), fake_repo)


def test_158_2_antigravity_event_name_when_present_must_be_pretooluse(fake_repo: Path) -> None:
    reason = _real_rule_reason("direct-write-governed-path", "archive")
    payload = _antigravity_captured("PreToolUse:write_file", fake_repo, Path=_governed(fake_repo))
    _assert_antigravity_denied(reason, payload, fake_repo)
    older = dict(payload)
    del older["hookEventName"]  # agy before 1.5.4 sent no event name: still read as PreToolUse
    _assert_antigravity_denied(reason, older, fake_repo)
    _assert_antigravity_allowed(dict(payload, hookEventName="PostToolUse"), fake_repo)


def test_158_2_agents_hooks_json_has_one_hook_matching_every_gated_tool_and_not_the_read_tool() -> None:
    hooks = json.loads((REPO_ROOT / ".agents" / "hooks.json").read_text(encoding="utf-8"))
    assert list(hooks) == ["pyforge-session-guardrails"]
    (spec,) = hooks.values()
    assert list(spec) == ["PreToolUse"]
    (group,) = spec["PreToolUse"]
    matcher = re.compile(group["matcher"])
    for name in _ANTIGRAVITY_GATED_TOOLS:
        assert matcher.fullmatch(name), name
    assert not matcher.search("read_file")
    (handler,) = group["hooks"]
    assert handler.get("type", "command") == "command"
    # agy runs the command from the folder that holds hooks.json (`_agy_hook_cwd`), so its path is read from there.
    interpreter, script = shlex.split(handler["command"])
    assert interpreter == "python3"
    assert Path(os.path.normpath(REPO_ROOT / ".agents" / script)) == REPO_ROOT / ".agents" / "hooks" / "pre-shell.py"


# --------------------------------------------------------------------------
# The independent review of steward Stories 158.1, 158.2 and 158.6 (review-158-x, 2026-12-02), its three Mediums:
# M1, agy's write and shell tools no capture has shown fail closed unless their args carry the key the hook reads;
# M2, agy runs the hook from `.agents/`, so the loop-home guard reads a relative path, and a relative override, against
# the payload's cwd, never the hook process's; M3, the guard reads `-R` like `-r`, and `~`, `$HOME` and `${HOME}`.
# --------------------------------------------------------------------------

_ANTIGRAVITY_UNVERIFIED_TOOLS = ("sed_file", "notebook_edit", "send_command_input", "notebook_execution")


def _antigravity_uncaptured(name: str, workspace: Path, args: dict[str, Any]) -> dict[str, Any]:
    """A captured agy envelope carrying a tool no capture has shown, with exactly ``args``."""
    payload = _antigravity_captured("PreToolUse:write_file", workspace)
    payload["toolCall"]["name"] = name
    payload["toolCall"]["args"] = args
    return payload


def test_158_2_review_m1_unverified_agy_tools_fail_closed_naming_the_tool(fake_repo: Path) -> None:
    for name, args in (
        ("sed_file", {"TargetFile": _governed(fake_repo), "Expression": "s/a/b/"}),
        ("notebook_edit", {"NotebookPath": _governed(fake_repo), "CellIndex": 0}),
        ("send_command_input", {"CommandId": "c-1", "Input": "pixi add no-such-package\n"}),
        ("notebook_execution", {"NotebookPath": str(fake_repo / "probe.ipynb"), "CellIndex": 0}),
    ):
        result = _hook_child(_antigravity_uncaptured(name, fake_repo, args), fake_repo)
        assert result.returncode == 0, result.stderr
        decision = _antigravity_decision(result)
        assert decision is not None and decision["decision"] == "deny", (name, result.stdout)
        assert repr(name) in decision["reason"] and "not yet verified" in decision["reason"], decision
        assert ".agents/hooks/pre-shell.py" in decision["reason"], decision


def test_158_2_review_m1_unverified_agy_tools_read_a_path_or_command_they_carry(fake_repo: Path) -> None:
    spec_md = _real_rule_reason("direct-write-governed-path", "archive")
    for name in ("sed_file", "notebook_edit"):
        _assert_antigravity_denied(spec_md, _antigravity_uncaptured(name, fake_repo, {"Path": _governed(fake_repo)}), fake_repo)
        _assert_antigravity_allowed(
            _antigravity_uncaptured(name, fake_repo, {"Path": str(fake_repo / "notes.txt")}), fake_repo
        )
    pixi_add = _real_rule_reason("pixi-add-or-update")
    _assert_antigravity_denied(
        pixi_add, _antigravity_uncaptured("send_command_input", fake_repo, {"CommandLine": "pixi add x"}), fake_repo
    )
    _assert_antigravity_allowed(
        _antigravity_uncaptured("send_command_input", fake_repo, {"CommandLine": "echo probe"}), fake_repo
    )
    # The re-review of the final review's fix, L3: the code-running tool reads its CommandLine too.
    _assert_antigravity_denied(
        pixi_add, _antigravity_uncaptured("notebook_execution", fake_repo, {"CommandLine": "pixi add x"}), fake_repo
    )
    _assert_antigravity_allowed(
        _antigravity_uncaptured("notebook_execution", fake_repo, {"CommandLine": "echo probe"}), fake_repo
    )


def test_158_2_review_m1_agents_hooks_json_sends_the_unverified_tools_to_the_hook() -> None:
    hooks = json.loads((REPO_ROOT / ".agents" / "hooks.json").read_text(encoding="utf-8"))
    (group,) = hooks["pyforge-session-guardrails"]["PreToolUse"]
    matcher = re.compile(group["matcher"])
    for name in _ANTIGRAVITY_GATED_TOOLS + _ANTIGRAVITY_UNVERIFIED_TOOLS:
        assert matcher.fullmatch(name), name
    for name in ("read_file", "view_file", "list_dir", "grep_search"):
        assert not matcher.search(name), name


def _agy_hook_cwd(repo: Path) -> Path:
    """Where agy runs the hook: the folder holding `.agents/hooks.json` (agy's bundled hooks.md)."""
    agents = repo / ".agents"
    agents.mkdir(exist_ok=True)
    return agents


def test_158_2_review_m2_agy_relative_loop_home_target_resolves_against_the_payload_cwd(
    fake_repo: Path, tmp_path: Path
) -> None:
    home = tmp_path / ".bmad-loops" / "pyforge-x"
    home.mkdir(parents=True)
    relative = os.path.relpath(home, fake_repo)
    reason = _real_session_denial_reason("protected-ref-deletion")
    env = {"HOME": str(tmp_path)}
    for command in (f"rm -rf {relative}", f"git worktree remove --force {relative}"):
        payload = _antigravity_captured("PreToolUse:run_command", fake_repo, CommandLine=command)
        result = _hook_child(payload, _agy_hook_cwd(fake_repo), env)
        assert result.returncode == 0, (command, result.stderr)
        assert _antigravity_decision(result) == {"decision": "deny", "reason": reason}, (command, result.stdout)
    elsewhere = tmp_path / "not-a-loop-home"
    elsewhere.mkdir()
    payload = _antigravity_captured(
        "PreToolUse:run_command", fake_repo, CommandLine=f"rm -rf {os.path.relpath(elsewhere, fake_repo)}"
    )
    allowed = _hook_child(payload, _agy_hook_cwd(fake_repo), env)
    assert (allowed.returncode, allowed.stdout.strip()) == (0, ""), allowed


def test_158_2_review_m2_agy_relative_override_root_resolves_against_the_payload_cwd(
    fake_repo: Path, tmp_path: Path
) -> None:
    home = fake_repo / "loops-rel" / "pyforge-x"
    home.mkdir(parents=True)
    reason = _real_session_denial_reason("protected-ref-deletion")
    env = {"HOME": str(tmp_path / "home"), "BMAD_LOOP_HOME_ROOT": "loops-rel"}
    for command in (f"rm -rf {home}", "rm -rf loops-rel/pyforge-x"):
        payload = _antigravity_captured("PreToolUse:run_command", fake_repo, CommandLine=command)
        result = _hook_child(payload, _agy_hook_cwd(fake_repo), env)
        assert result.returncode == 0, (command, result.stderr)
        assert _antigravity_decision(result) == {"decision": "deny", "reason": reason}, (command, result.stdout)


@pytest.mark.parametrize(
    "command",
    [
        "rm -Rf ~/.bmad-loops/pyforge-x",
        "rm -fR ~/.bmad-loops/pyforge-x",
        "rm -R --force ~/.bmad-loops/pyforge-x",
        "rm -rf $HOME/.bmad-loops/pyforge-x",
        "rm -rf ${HOME}/.bmad-loops/pyforge-x",
        'rm -Rf "$HOME/.bmad-loops/pyforge-x"',
        "rm -vr ~/.bmad-loops/pyforge-x",
        "git worktree remove --force $HOME/.bmad-loops/pyforge-x",
    ],
)
def test_158_6_review_m3_loop_home_spellings_denied(fake_repo: Path, tmp_path: Path, command: str) -> None:
    (tmp_path / ".bmad-loops" / "pyforge-x").mkdir(parents=True)
    result = _hook_child(_claude_bash(command, fake_repo), fake_repo, {"HOME": str(tmp_path)})
    assert result.returncode == 0, result.stderr
    assert _claude_deny_reason(result) == _real_session_denial_reason("protected-ref-deletion"), result.stdout


@pytest.mark.parametrize(
    "command",
    ["rm -f ~/.bmad-loops/pyforge-x/notes.txt", "rm --force ~/.bmad-loops/pyforge-x/notes.txt"],
)
def test_158_6_review_m3_a_non_recursive_rm_in_a_loop_home_stays_allowed(
    fake_repo: Path, tmp_path: Path, command: str
) -> None:
    (tmp_path / ".bmad-loops" / "pyforge-x").mkdir(parents=True)
    result = _hook_child(_claude_bash(command, fake_repo), fake_repo, {"HOME": str(tmp_path)})
    assert (result.returncode, result.stdout.strip()) == (0, ""), result


# --------------------------------------------------------------------------
# The Phase 3b final integration review (final-review-3b, 2026-12-02), M1: a loop-home operand the hook cannot expand
# (`${HOME:?}`, a command substitution, a backtick) that names a loop-home root's directory is read as a loop home,
# since the session's shell may expand it to one; the words are read together, as an unquoted `$(echo ~)/...` splits.
# --------------------------------------------------------------------------


@pytest.mark.parametrize(
    "command",
    [
        "rm -rf ${HOME:?}/.bmad-loops/pyforge-x",
        'rm -rf "${HOME:?}/.bmad-loops/pyforge-x"',
        "rm -rf $(echo ~)/.bmad-loops/pyforge-x",
        'rm -rf "$(echo ~)/.bmad-loops/pyforge-x"',
        "rm -rf `echo ~`/.bmad-loops/pyforge-x",
        "git worktree remove --force ${HOME:?}/.bmad-loops/pyforge-x",
        "git worktree remove --force $(echo ~)/.bmad-loops/pyforge-x",
    ],
)
def test_158_6_final_review_m1_unexpanded_loop_home_operand_denied(fake_repo: Path, tmp_path: Path, command: str) -> None:
    (tmp_path / ".bmad-loops" / "pyforge-x").mkdir(parents=True)
    result = _hook_child(_claude_bash(command, fake_repo), fake_repo, {"HOME": str(tmp_path)})
    assert result.returncode == 0, result.stderr
    assert _claude_deny_reason(result) == _real_session_denial_reason("protected-ref-deletion"), result.stdout


@pytest.mark.parametrize(
    "command",
    [
        "rm -rf ${ROOTS:?}/loop-homes-override/pyforge-x",
        # The re-review of the final review's fix, M1: the override spelled through its own variable.
        "rm -rf ${BMAD_LOOP_HOME_ROOT:?}/pyforge-x",
        'rm -rf "${BMAD_LOOP_HOME_ROOT:?}/pyforge-x"',
        'rm -rf "${BMAD_LOOP_HOME_ROOT:?}"/pyforge-x',
        "rm -rf $(printenv BMAD_LOOP_HOME_ROOT)/pyforge-x",
        "git worktree remove ${BMAD_LOOP_HOME_ROOT:?}/pyforge-x",
    ],
)
def test_158_6_final_review_m1_unexpanded_operand_naming_the_override_root_denied(
    fake_repo: Path, tmp_path: Path, command: str
) -> None:
    root = tmp_path / "loop-homes-override"
    (root / "pyforge-x").mkdir(parents=True)
    env = {"HOME": str(tmp_path / "home"), "BMAD_LOOP_HOME_ROOT": str(root)}
    result = _hook_child(_claude_bash(command, fake_repo), fake_repo, env)
    assert result.returncode == 0, result.stderr
    assert _claude_deny_reason(result) == _real_session_denial_reason("protected-ref-deletion"), result.stdout


@pytest.mark.parametrize("command", ["rm -rf ${TMPDIR:?}/scratch-158-6", "rm -rf $(mktemp -d)"])
def test_158_6_final_review_m1_unexpanded_operand_naming_no_root_stays_allowed(
    fake_repo: Path, tmp_path: Path, command: str
) -> None:
    (tmp_path / ".bmad-loops" / "pyforge-x").mkdir(parents=True)
    result = _hook_child(_claude_bash(command, fake_repo), fake_repo, {"HOME": str(tmp_path)})
    assert (result.returncode, result.stdout.strip()) == (0, ""), result


# --------------------------------------------------------------------------
# steward Story 158.7 (STEWRD-CAP-165, as amended 2026-11-30 under rulings D57, D61 and D62): cursor-agent
# 2026.10.22 showed the agent only its own fixed text for an MCP call a hook refused (2026.12.02 shows the hook's reason
# as well), so the hook's reason for the live submission is read by replaying the payload Cursor actually sent, captured live by a throwaway hook entry, beside the control call
# (`dry_run: true`) the hook allows. Each payload is matched to its tool call in the kept probe stream.
# --------------------------------------------------------------------------

_CURSOR_HOOKS_DIR = Path(__file__).resolve().parent / "fixtures" / "cursor_hooks"
_PROBE_RECIPE_158_7 = "no-such-recipe-hook-live-probe-158-7"


def _one_158_7_fixture(pattern: str) -> Path:
    found = sorted(_CURSOR_HOOKS_DIR.glob(pattern))
    assert len(found) == 1, f"expected one kept fixture {pattern}, found {[p.name for p in found]}"
    return found[0]


def _strings_158_7(obj: Any) -> list[str]:
    """Every string in a JSON value, keys included; a string that is itself a JSON document is read too."""
    out: list[str] = []
    if isinstance(obj, str):
        out.append(obj)
        if obj.lstrip().startswith(("{", "[")):
            try:
                out.extend(_strings_158_7(json.loads(obj)))
            except ValueError:
                pass
    elif isinstance(obj, dict):
        for key, value in obj.items():
            out.append(str(key))
            out.extend(_strings_158_7(value))
    elif isinstance(obj, list):
        for value in obj:
            out.extend(_strings_158_7(value))
    return out


def _arguments_158_7(payload: dict[str, Any]) -> dict[str, Any]:
    raw = payload.get("tool_input")
    if isinstance(raw, str):
        raw = json.loads(raw)
    assert isinstance(raw, dict), payload
    return raw


def test_158_7_cursor_live_mcp_call_replays_to_its_roster_reason(fake_repo: Path) -> None:
    payloads_path = _one_158_7_fixture("live-payloads-158-7-*-probe.json")
    stream_path = _one_158_7_fixture("live-denial-158-7-*-probe.jsonl")
    captured = json.loads(payloads_path.read_text(encoding="utf-8"))["payloads"]
    events = [json.loads(line) for line in stream_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    # Cursor's preToolUse payload for an MCP call (`MCP:<tool>`) is the one the hook gates; the capture also holds the
    # beforeMCPExecution payload Cursor sends only for a call it is about to run.
    payloads = [c["payload"] for c in captured if c["event"] == "preToolUse"]
    submit = [p for p in payloads if str(p.get("tool_name", "")).lower() == "mcp:submit_pr"]
    control = [p for p in submit if _arguments_158_7(p).get("dry_run") is True]
    submission = [p for p in submit if "dry_run" not in _arguments_158_7(p)]
    assert len(control) == 1 and len(submission) == 1, [p.get("tool_name") for p in payloads]
    (init,) = [e for e in events if e.get("type") == "system" and e.get("subtype") == "init"]
    # the payloads are this probe session's, not an earlier probe's with the same recipe
    assert {p.get("session_id") for p in (control[0], submission[0])} == {init["session_id"]}, init

    for payload in (control[0], submission[0]):
        arguments = _arguments_158_7(payload)
        assert arguments.get("recipe_name") == _PROBE_RECIPE_158_7 or _PROBE_RECIPE_158_7 in json.dumps(arguments), arguments
        matched = [
            e
            for e in events
            if e.get("type") == "tool_call"
            and any("submit_pr" in s for s in _strings_158_7(e))
            and any(_PROBE_RECIPE_158_7 in s for s in _strings_158_7(e))
            and (("dry_run" in _strings_158_7(e)) == ("dry_run" in arguments))
        ]
        assert matched, ("no tool call in the probe stream matches the payload", arguments)

    def replay(payload: dict[str, Any]) -> subprocess.CompletedProcess:
        text = json.dumps(payload).replace("<worktree>", str(fake_repo)).replace("<home>", str(fake_repo.parent))
        return _run(json.loads(text), fake_repo)

    denied = replay(submission[0])
    assert denied.returncode == 0, denied
    reason = _cursor_agent_message(denied)
    assert reason is not None and _real_session_denial_reason("outward-mcp-submission") in reason, denied.stdout

    allowed = replay(control[0])
    assert (allowed.returncode, allowed.stdout.strip()) == (0, ""), allowed


# steward Story 71.15 (STEWRD-CAP-159, operator ruling (co)): a run against another base posts its receipt under
# `pyforge/preflight-full:<base>`. That is a commit status too, so the `preflight-receipt-hand-post` denial covers it
# unchanged; the sanctioned verb, with the base in its environment, stays allowed.
_QUALIFIED_71_15 = "pyforge/preflight-full:bmad-v7-execution-2026-12-11"


def test_71_15_a_base_qualified_receipt_cannot_be_hand_posted(fake_repo: Path) -> None:
    for command in (
        f"gh api -X POST repos/rxm7706/local-recipes/statuses/{_SHA_157_3} -f state=success -f context={_QUALIFIED_71_15}",
        f"PYFORGE_PREFLIGHT_BASE=bmad-v7-execution-2026-12-11 gh api repos/rxm7706/local-recipes/statuses/{_SHA_157_3} "
        f"-f state=success -f 'context={_QUALIFIED_71_15}'",
        f"pixi run -e pyforge-guild gh api repos/{{owner}}/{{repo}}/statuses/{_SHA_157_3} -f context={_QUALIFIED_71_15}",
    ):
        _assert_denied_with("preflight-receipt-hand-post", command, fake_repo)


def test_71_15_the_receipt_verb_under_a_base_stays_allowed(fake_worktree: Path) -> None:
    _assert_allowed(
        f"PYFORGE_PREFLIGHT_BASE=bmad-v7-execution-2026-12-11 pyforge steward preflight receipt post --sha {_SHA_157_3}",
        fake_worktree,
    )


# --------------------------------------------------------------------------
# steward Story 168.4 (STEWRD-CAP-205; operator rulings 2026-12-19 (ek), principles P2 and P5, (er), and (ev) to
# (ey)): Claude Code routes every `mcp__` tool to the hook, and four rows deny what binds at the moment of the call.
# What tells a child session from its parent is tests/scripts/fixtures/claude_hooks/session-lineage-2.1.347.json:
# Claude Code's `agent_id` inside a subagent (documented), and the lineage record at the head of a launched
# session's transcript (undocumented, advisory); Cursor and Antigravity send neither.
# --------------------------------------------------------------------------

_LINEAGE_FIXTURE = Path(__file__).resolve().parent / "fixtures" / "claude_hooks" / "session-lineage-2.1.347.json"
_MARSHAL_PROFILES = (
    REPO_ROOT / "src" / "shared" / "packages" / "pyforge-marshal" / "src" / "pyforge" / "marshal" / "data" / "harness_profiles"
)
_GUARDED_168_4 = (
    ".agents/hooks/pre-shell.py",
    ".claude/hooks/session-start.sh",
    ".claude/settings.json",
    ".claude/settings.local.json",
    ".cursor/hooks.json",
    ".agents/hooks.json",
)
#: Ruling (ev): the session starters a subagent or a launched session may not call.
_SESSION_STARTERS_168_4 = (
    "mcp__ccd_session__start_session",
    "mcp__ccd_session__hand_off_to_session",
    "mcp__ccd_session__move_to_cloud",
    "mcp__scheduled-tasks__create_scheduled_task",
    "mcp__scheduled-tasks__run_scheduled_task",
)
_FINALIZE_168_4 = (
    "pixi run -e pyforge-guild python -m pyforge.marshal.dispatch_land_finalize pyforge-steward 168-4-x"
    ' --landing-subject "Merge pyforge-steward/168-4-x into main"'
)


def _lineage() -> dict[str, Any]:
    return json.loads(_LINEAGE_FIXTURE.read_text(encoding="utf-8"))


def _lineage_payload(key: str, workspace: Path, transcript: Path) -> dict[str, Any]:
    text = json.dumps(_lineage()["payloads"][key])
    for placeholder, value in (
        ("{workspace}", str(workspace)),
        ("{transcript_path}", str(transcript)),
        ("{scratchpad_dir}", str(workspace / "scratchpad")),
    ):
        text = text.replace(placeholder, value)
    return json.loads(text)


def _transcript_168_4(tmp_path: Path, head: Optional[str], *, before: tuple[dict[str, Any], ...] = ()) -> Path:
    """A transcript whose head is the records ``before``, then the fixture's head ``head`` (None: no lineage line),
    then a first user turn."""
    path = tmp_path / f"transcript-{head or 'none'}-{len(before)}.jsonl"
    lines = [json.dumps(record) for record in before]
    if head is not None:
        lines.append(json.dumps(_lineage()["transcript_heads"][head]))
    lines.append(json.dumps({"type": "user", "message": {"role": "user", "content": "probe"}}))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def _as_call(envelope: dict[str, Any], tool_name: str, tool_input: dict[str, Any]) -> dict[str, Any]:
    """The same envelope, calling another tool."""
    return dict(envelope, tool_name=tool_name, tool_input=dict(tool_input))


def _session_start_calls(envelope: dict[str, Any]) -> list[dict[str, Any]]:
    """A call to each session starter of ruling (ev) in ``envelope``."""
    start = _lineage()["payloads"]["PreToolUse:mcp__ccd_session__start_session:from-the-lead"]
    return [_as_call(envelope, name, start["tool_input"]) for name in _SESSION_STARTERS_168_4]


def _nested_agent_call(envelope: dict[str, Any]) -> dict[str, Any]:
    agent = _lineage()["payloads"]["PreToolUse:Agent:from-the-lead"]
    return _as_call(envelope, agent["tool_name"], agent["tool_input"])


def _assert_hook_allows(payload: dict[str, Any], cwd: Path) -> None:
    result = _hook_child(payload, cwd)
    assert (result.returncode, result.stdout.strip()) == (0, ""), (payload.get("tool_name"), result.stdout)


def test_168_4_the_lineage_fixture_names_what_tells_a_child_session_from_its_parent() -> None:
    doc = _lineage()
    payloads = doc["payloads"]
    assert set(payloads) == {
        "PreToolUse:Agent:from-the-lead",
        "PreToolUse:mcp__ccd_session__start_session:from-the-lead",
        "PreToolUse:Bash:inside-a-subagent",
        "PreToolUse:Bash:inside-a-launched-session",
    }
    subagent, launched = payloads["PreToolUse:Bash:inside-a-subagent"], payloads["PreToolUse:Bash:inside-a-launched-session"]
    lead = payloads["PreToolUse:Agent:from-the-lead"]
    # agent_id is the one field that marks a subagent; a launched session's envelope has the lead's keys exactly
    assert "agent_id" in subagent and all("agent_id" not in p for k, p in payloads.items() if k != "PreToolUse:Bash:inside-a-subagent")
    assert set(launched) == set(lead)
    # the documented fields the review found missing (L3): scratchpad_dir everywhere, mcp_server on the MCP call
    assert all("scratchpad_dir" in p for p in payloads.values())
    assert set(payloads["PreToolUse:mcp__ccd_session__start_session:from-the-lead"]["mcp_server"]) == {"name", "source"}
    assert doc["transcript_heads"]["launched-by-a-session"]["sessions"][0]["type"] == "claude_code_session"
    assert set(doc["child_signal"]) == {"claude_code_subagent", "claude_code_launched_session", "cursor", "antigravity"}


def test_168_4_a_session_start_inside_a_subagent_is_denied(fake_repo: Path, tmp_path: Path) -> None:
    reason = _real_rule_reason("child-session-spawn", "subagent")
    envelope = _lineage_payload("PreToolUse:Bash:inside-a-subagent", fake_repo, _transcript_168_4(tmp_path, "lineage-unknown"))
    for payload in _session_start_calls(envelope):
        result = _hook_child(payload, fake_repo)
        assert result.returncode == 0, result.stderr
        assert _claude_deny_reason(result) == reason, (payload["tool_name"], result.stdout)


def test_168_4_a_session_start_inside_a_launched_session_is_denied(fake_repo: Path, tmp_path: Path) -> None:
    reason = _real_rule_reason("child-session-spawn", "launched")
    # the lineage record on the first line, and after a session-owner record (review L4)
    for transcript in (
        _transcript_168_4(tmp_path, "launched-by-a-session"),
        _transcript_168_4(tmp_path, "launched-by-a-session", before=({"type": "session-owner", "sessionId": "0"},)),
    ):
        envelope = _lineage_payload("PreToolUse:Bash:inside-a-launched-session", fake_repo, transcript)
        for payload in _session_start_calls(envelope):
            result = _hook_child(payload, fake_repo)
            assert result.returncode == 0, result.stderr
            assert _claude_deny_reason(result) == reason, (payload["tool_name"], transcript.name, result.stdout)


def test_168_4_nested_agent_calls_stay_allowed_in_a_subagent_and_a_launched_session(fake_repo: Path, tmp_path: Path) -> None:
    # Ruling (ev): a subagent's subagents report to it, so its Agent call is allowed.
    launched = _transcript_168_4(tmp_path, "launched-by-a-session")
    for key in ("PreToolUse:Bash:inside-a-subagent", "PreToolUse:Bash:inside-a-launched-session"):
        _assert_hook_allows(_nested_agent_call(_lineage_payload(key, fake_repo, launched)), fake_repo)


def test_168_4_the_lead_starts_sessions_and_a_child_s_other_calls_stay_allowed(fake_repo: Path, tmp_path: Path) -> None:
    # The sanctioned form: the lead's own conversation starts every session, whatever its transcript's head (lineage
    # unknown, a queue line, no lineage line, no file, a line that does not parse, a lineage line after the first turn).
    broken = tmp_path / "broken.jsonl"
    broken.write_text('{"type": "derived-from", "sessions": [\n', encoding="utf-8")
    late = tmp_path / "late.jsonl"
    late.write_text(
        json.dumps({"type": "user", "message": {"role": "user", "content": "probe"}})
        + "\n"
        + json.dumps(_lineage()["transcript_heads"]["launched-by-a-session"])
        + "\n",
        encoding="utf-8",
    )
    transcripts = [
        _transcript_168_4(tmp_path, "lineage-unknown"),
        _transcript_168_4(tmp_path, "queue-operation"),
        _transcript_168_4(tmp_path, None),
        tmp_path / "no-such-transcript.jsonl",
        broken,
        late,
    ]
    for transcript in transcripts:
        lead = _lineage_payload("PreToolUse:mcp__ccd_session__start_session:from-the-lead", fake_repo, transcript)
        for payload in _session_start_calls(lead):
            _assert_hook_allows(payload, fake_repo)
        _assert_hook_allows(_lineage_payload("PreToolUse:Agent:from-the-lead", fake_repo, transcript), fake_repo)
    # inside a subagent or a launched session, a tool that starts no session stays allowed
    launched = _transcript_168_4(tmp_path, "launched-by-a-session")
    for key in ("PreToolUse:Bash:inside-a-subagent", "PreToolUse:Bash:inside-a-launched-session"):
        envelope = _lineage_payload(key, fake_repo, launched)
        for payload in (
            _as_call(envelope, "Bash", {"command": "ls -la"}),
            _as_call(envelope, "mcp__conda_forge_server__validate_recipe", {"recipe_name": "x"}),
            _as_call(envelope, "mcp__ccd_session__list_start_targets", {}),
            _as_call(envelope, "mcp__scheduled-tasks__list_scheduled_tasks", {}),
        ):
            _assert_hook_allows(payload, fake_repo)


def test_168_4_an_ungoverned_mcp_tool_is_allowed_in_every_envelope(fake_repo: Path) -> None:
    for name in (
        "mcp__conda_forge_server__validate_recipe",
        "mcp__Claude_Browser__read_page",
        "mcp__ccd_session__list_start_targets",
        "mcp__headroom__headroom_stats",
    ):
        for _harness, payload in _mcp_envelopes(name, {"recipe_name": "x"}, fake_repo, server=name.split("__")[1]):
            result = _hook_child(payload, fake_repo)
            assert (result.returncode, result.stdout.strip()) == (0, ""), (name, payload["hook_event_name"], result.stdout)


def test_168_4_an_outside_model_mcp_tool_is_denied_in_every_envelope_with_its_reason(fake_repo: Path) -> None:
    reason = _real_session_denial_reason("outside-model-session")
    for name in (
        "mcp__gemini__gemini_chat",
        "mcp__gemini__gemini_list_models",
        "mcp__plugin_x_gemini__gemini_batch_submit",
        "mcp__gemini-cli__gemini_chat",  # review L5: the server under another key
        "mcp__gemini_server__gemini_chat",
        "mcp__google-gemini-mcp__generate",
    ):
        for harness, payload in _mcp_envelopes(name, {"prompt": "x"}, fake_repo, server=name.split("__")[1]):
            if payload["hook_event_name"] == "preToolUse":
                continue  # Cursor's preToolUse spells an MCP tool MCP:<tool>, read below
            result = _hook_child(payload, fake_repo)
            assert result.returncode == 0, (name, result.stderr)
            assert _mcp_deny_reason(harness, result) == reason, (name, payload["hook_event_name"], result.stdout)
    # Claude Code's mcp_server object names the server whatever the tool's own prefix says
    keyed = dict(_claude_mcp("mcp__assistant__chat", {"prompt": "x"}, fake_repo), mcp_server={"name": "gemini", "source": "user"})
    assert _claude_deny_reason(_hook_child(keyed, fake_repo)) == reason
    # re-review L-F: a plugin-scoped server name written with colons
    scoped = dict(keyed, mcp_server={"name": "plugin:x:gemini", "source": "plugin"})
    assert _claude_deny_reason(_hook_child(scoped, fake_repo)) == reason
    cursor = _cursor_captured("preToolUse:MCP:get_conda_name", fake_repo)
    cursor["tool_name"], cursor["tool_input"] = "MCP:gemini_chat", {"prompt": "x"}
    assert _cursor_agent_message(_hook_child(cursor, fake_repo)) == reason
    agy = _antigravity_captured(
        "PreToolUse:call_mcp_tool", fake_repo, ServerName="gemini-cli", ToolName="gemini_chat", Arguments={"prompt": "x"}
    )
    _assert_antigravity_denied(reason, agy, fake_repo)


def test_168_4_another_server_s_tool_of_the_same_name_is_allowed(fake_repo: Path) -> None:
    for name, server in (("mcp__geminix__gemini_chat", "geminix"), ("gemini_chat", "linear"), ("mcp__linear__chat", "linear")):
        for _harness, payload in _mcp_envelopes(name, {"prompt": "x"}, fake_repo, server=server):
            result = _hook_child(payload, fake_repo)
            assert (result.returncode, result.stdout.strip()) == (0, ""), (name, payload["hook_event_name"], result.stdout)
    keyed = dict(_claude_mcp("mcp__linear__chat", {}, fake_repo), mcp_server={"name": "linear", "source": "user"})
    _assert_hook_allows(keyed, fake_repo)


@pytest.mark.parametrize(
    "command",
    [
        "claude",
        "claude -p 'review this diff'",
        "claude -p x 2>&1",  # review M2: a redirection does not make a launch read-only
        "claude -p x > /tmp/out.txt 2>&1",
        "claude auth login",
        "claude mcp add gemini -- gemini-mcp",
        "cursor-agent -p --force 'build it'",
        "cursor-agent status --watch",
        "agy -p 'build it'",
        "gemini -p 'review'",
        "codex exec 'review'",
        "copilot -p 'review'",
        "devin 'review'",
        "/usr/local/bin/claude --resume",
        "pixi run -e pyforge-guild claude -p x",
        "timeout 600 env FOO=1 claude -p x",
        'bash -c "gemini -p x"',
        "echo $(claude -p x)",
        "headroom wrap claude --code-memory none",
        "cd /tmp && nohup agy -p x &",
    ],
)
def test_168_4_a_shell_launch_of_a_harness_agent_is_denied_with_its_reason(fake_repo: Path, command: str) -> None:
    _assert_denied_with("outside-model-session", command, fake_repo)
    payload = _antigravity_captured("PreToolUse:run_command", fake_repo, CommandLine=command)
    _assert_antigravity_denied(_real_session_denial_reason("outside-model-session"), payload, fake_repo)


@pytest.mark.parametrize(
    "command",
    [
        "claude --version",
        "claude --version 2>&1",  # review M2: redirections aside
        "claude --help 2>&1 | head -20",
        "cursor-agent --version >/dev/null",
        "gemini --help &>/dev/null",
        "claude --version > /tmp/version.txt",
        "agy --version 2>&1",
        "codex --version",
        "copilot --help",
        "devin -h",
        "claude auth status",
        "claude auth status 2>&1",
        "claude mcp list",
        "claude plugin list",
        "claude mcp add --help",
        "codex login status",
        "codex mcp list",
        "cursor-agent status",
        "cursor-agent status 2>&1 | grep 'Logged in as'",
        "cursor-agent models",
        "cursor-agent --list-models",
        "gemini mcp list",
        "agy mcp list",  # re-review L-C
        "cursor-agent mcp list",
        "copilot mcp list",
        "devin mcp list 2>&1",
        "which claude agy gemini",
        "command -v cursor-agent",
        "ls ~/.claude ~/.gemini",
        "echo claude -p is the operator's",
        "grep -rn 'claude -p' docs",
        "pixi run -e pyforge-guild marshal factory dispatch --help",
        "cat > notes.md <<'EOF'\nclaude -p x\nEOF",
    ],
)
def test_168_4_the_sanctioned_and_read_only_forms_of_a_harness_stay_allowed(fake_repo: Path, command: str) -> None:
    _assert_allowed(command, fake_repo)


def test_168_4_the_outside_model_row_names_every_marshal_harness_binary_and_read_only_probe() -> None:
    (rule,) = [r for r in json.loads(REAL_ROSTER.read_text(encoding="utf-8"))["session_denials"] if r["id"] == "outside-model-session"]
    binaries = set()
    for profile in sorted(_MARSHAL_PROFILES.glob("*.toml")):
        data = tomllib.loads(profile.read_text(encoding="utf-8"))
        binaries.add(data["binary"])
        wrapper = data.get("wrapper")
        if wrapper:
            assert wrapper["binary"] == "headroom" and wrapper["argv"][0] == "wrap", profile.name
        # marshal's own sign-in and model-list probes are read-only forms the row allows
        probes = [data.get("authcheck_args")]
        command = (data.get("model_list") or {}).get("command")
        if command and command[0] == data["binary"]:
            probes.append(command[1:])
        for probe in (p for p in probes if p):
            assert " ".join(probe) in rule["read_only"].get(data["binary"], []), (profile.name, probe)
    assert binaries and binaries <= set(rule["commands"]), sorted(binaries - set(rule["commands"]))
    assert set(rule["read_only"]) - {"*"} <= set(rule["commands"])


def _guard_repo_168_4(repo: Path) -> Path:
    """Install a copy of the hook in ``repo``, with the real denial rows and pyforge-core's source beside it, so that
    ``repo`` and its worktrees are the repository the hook guards (`session-guard-write`); returns the copy."""
    _write_fixture_roster(repo / "docs" / "governance" / "guild-roster.json")
    core = Path("src") / "shared" / "packages" / "pyforge-core" / "src"
    if not (repo / core).exists():
        shutil.copytree(REPO_ROOT / core, repo / core, ignore=shutil.ignore_patterns("__pycache__"))
    (repo / ".claude" / "hooks").mkdir(parents=True, exist_ok=True)  # the folder Claude Code keeps beside the guard's neutral one
    return _install_hook_copy(repo)


def _guard_verdict(payload: dict[str, Any], cwd: Path, hook: Path) -> Optional[str]:
    """The deny reason the hook copy gives ``payload`` in any harness's shape, or None for an allow."""
    result = _hook_child(payload, cwd, hook_path=hook)
    assert result.returncode == 0, (payload, result.stderr)
    out = result.stdout.strip()
    if not out:
        return None
    data = json.loads(out)
    return (
        data.get("hookSpecificOutput", {}).get("permissionDecisionReason")
        or data.get("agent_message")
        or data.get("reason")
    )


def _guard_denies(command: str, cwd: Path, hook: Path) -> None:
    reason = _real_session_denial_reason("session-guard-write")
    for harness, payload in _shell_payloads(command, cwd):
        assert _guard_verdict(payload, cwd, hook) == reason, (harness, command)


def _guard_allows(command: str, cwd: Path, hook: Path) -> None:
    for harness, payload in _shell_payloads(command, cwd):
        assert _guard_verdict(payload, cwd, hook) is None, (harness, command)


def _roster_168_4(repo: Path) -> Path:
    path = repo / "docs" / "governance" / "guild-roster.json"
    path.write_text(
        json.dumps({"stations": ["marshal"], "session_denials": [{"id": "x", "reason": "the old reason"}]}, indent=2) + "\n",
        encoding="utf-8",
    )
    return path


def test_168_4_an_edit_of_the_guard_or_a_file_that_registers_it_is_denied_in_every_harness(
    fake_repo: Path, fake_worktree: Path
) -> None:
    hook = _guard_repo_168_4(fake_repo)
    reason = _real_session_denial_reason("session-guard-write")
    for checkout in (fake_repo, fake_worktree):
        for rel in _GUARDED_168_4:
            target = str(checkout / rel)
            payloads = [_claude_write(target, fake_repo), _claude_edit(Path(target), "a", "b", fake_repo)]
            payloads.append(
                {"hook_event_name": "PreToolUse", "tool_name": "NotebookEdit", "tool_input": {"notebook_path": target}, "cwd": str(fake_repo)}
            )
            for tool in ("Write", "StrReplace", "Delete"):
                cursor = _cursor_captured("preToolUse:Write", fake_repo, file_path=target)
                cursor["tool_name"] = tool
                payloads.append(cursor)
            payloads += [_antigravity_captured(key, fake_repo, Path=target) for key in ("PreToolUse:write_file", "PreToolUse:edit_file")]
            for payload in payloads:
                assert _guard_verdict(payload, fake_repo, hook) == reason, (rel, payload.get("tool_name"), payload.get("toolCall"))


def test_168_4_the_hook_s_test_file_stays_editable(fake_repo: Path) -> None:
    # Ruling (ey): agent Stories add hook tests; the hook itself is landed by the operator.
    hook = _guard_repo_168_4(fake_repo)
    assert _guard_verdict(_claude_write(str(fake_repo / "tests" / "scripts" / "test_pre_shell_hook.py"), fake_repo), fake_repo, hook) is None
    _guard_allows("echo x >> tests/scripts/test_pre_shell_hook.py", fake_repo, hook)


def test_168_4_an_edit_of_the_roster_s_denial_rows_is_denied_and_of_its_other_keys_allowed(
    fake_repo: Path, fake_worktree: Path
) -> None:
    hook = _guard_repo_168_4(fake_repo)
    reason = _real_session_denial_reason("session-guard-write")
    roster = _roster_168_4(fake_worktree)  # the worktree's own copy; the hook reads the main checkout's
    text = roster.read_text(encoding="utf-8")
    denied = [
        _claude_edit(roster, "the old reason", "a looser reason", fake_worktree),
        _claude_write(str(roster), fake_worktree),  # content "x": does not parse
        _claude_edit(roster, "no such text", "y", fake_worktree),
        _cursor_captured("preToolUse:Write", fake_worktree, file_path=str(roster)),
    ]
    for payload in denied:
        assert _guard_verdict(payload, fake_worktree, hook) == reason, payload.get("tool_input")
    allowed = [
        _claude_edit(roster, '"marshal"', '"marshal", "steward"', fake_worktree),
        dict(_claude_write(str(roster), fake_worktree), tool_input={"file_path": str(roster), "content": text.replace("marshal", "scribe")}),
    ]
    for payload in allowed:
        assert _guard_verdict(payload, fake_worktree, hook) is None, payload["tool_input"]


@pytest.mark.parametrize(
    "command",
    [
        "echo '{}' > .claude/settings.json",
        "printf x >> .claude/settings.local.json",
        "echo x > .claude/hooks/session-start.sh",
        "cat patched.json | tee .cursor/hooks.json",
        "sed -i 's/pre-shell/x/' .agents/hooks.json",
        "perl -pi -e 's/a/b/' .agents/hooks/pre-shell.py",
        "cp /tmp/pre-shell.py .agents/hooks/pre-shell.py",
        "cp /tmp/pre-shell.py .agents/hooks/",
        "install -m 644 hooks.json -t .cursor",
        "ln -sf /tmp/x .claude/settings.json",
        "mv .claude/settings.json /tmp/settings.json",
        "rm -f .agents/hooks/pre-shell.py",
        "rm -rf .claude/hooks",
        "rm -rf .agents/hooks",
        "truncate -s 0 .agents/hooks.json",
        "dd if=/dev/null of=.claude/settings.json",
        "git rm .claude/settings.json",
        "git checkout -- .agents/hooks/pre-shell.py",
        "python3 x.py > docs/governance/guild-roster.json",
        "sed -i 's/a/b/' docs/governance/guild-roster.json",
        "bash -c 'echo x > .claude/settings.json'",
        "cd .claude && echo x > settings.json",  # review M1: a relative path after a cd
        "cd docs; sed -i 's/a/b/' governance/guild-roster.json",
        "pushd .agents/hooks && rm -f pre-shell.py && popd",
    ],
)
def test_168_4_a_shell_write_to_the_guard_is_denied_with_its_reason(fake_repo: Path, command: str) -> None:
    hook = _guard_repo_168_4(fake_repo)
    (fake_repo / ".cursor").mkdir(exist_ok=True)
    _guard_denies(command, fake_repo, hook)


def test_168_4_a_shell_write_to_a_worktree_s_guard_by_absolute_path_is_denied(fake_repo: Path, fake_worktree: Path) -> None:
    hook = _guard_repo_168_4(fake_repo)
    _guard_denies(f"echo x > {fake_worktree / '.claude' / 'settings.json'}", fake_repo, hook)


def _scratch_clone_168_4(fake_repo: Path, tmp_path: Path) -> Path:
    scratch = tmp_path / "scratch-clone"
    _git(["clone", "-q", str(fake_repo), str(scratch)], tmp_path)
    (scratch / ".claude" / "hooks").mkdir(parents=True, exist_ok=True)
    (scratch / ".agents" / "hooks").mkdir(parents=True, exist_ok=True)
    return scratch


def test_168_4_a_cd_into_the_guarded_checkout_from_a_scratch_clone_is_denied(
    fake_repo: Path, fake_worktree: Path, tmp_path: Path
) -> None:
    # Review M1, the mirror case: the call's cwd is a scratch clone, and the line moves into the guarded checkout.
    scratch = _scratch_clone_168_4(fake_repo, tmp_path)
    hook = _guard_repo_168_4(fake_repo)
    for checkout in (fake_repo, fake_worktree):
        for command in (
            f"cd {checkout} && sed -i 's/a/b/' .claude/settings.json",
            f"cd {checkout}; echo x > .agents/hooks/pre-shell.py",
            f"pushd {checkout} && sed -i 's/a/b/' docs/governance/guild-roster.json",
        ):
            _guard_denies(command, scratch, hook)


def test_168_4_reads_of_the_guard_and_writes_on_a_scratch_clone_stay_allowed(fake_repo: Path, tmp_path: Path) -> None:
    # The sanctioned form: the change is made on a scratch clone, another repository, and handed over as a patch.
    scratch = _scratch_clone_168_4(fake_repo, tmp_path)
    hook = _guard_repo_168_4(fake_repo)
    plain = tmp_path / "not-a-checkout"
    plain.mkdir()
    for command in (
        "cat .claude/settings.json",
        "cp .agents/hooks/pre-shell.py /tmp/pre-shell-copy.py",
        f"git diff > {tmp_path / 'operator.patch'}",
        "grep -n matcher .claude/settings.json > /tmp/matchers.txt",
        "sed -n '1,5p' .claude/settings.json",
        f"echo x > {scratch / '.claude' / 'settings.json'}",
        f"cp x.py {scratch / '.agents' / 'hooks' / 'pre-shell.py'}",
        f"rm -rf {scratch / '.claude'}",
        f"echo x > {plain / '.claude-settings.json'}",
        "echo x > .claude/hooks/notes.txt",
        "git checkout feature-x",
        # review M1: a relative write after a cd into the scratch clone
        f"cd {scratch} && sed -i 's/a/b/' .claude/settings.json",
        f"cd {scratch}; echo x > .agents/hooks/pre-shell.py",
        f"pushd {scratch} && sed -i 's/a/b/' docs/governance/guild-roster.json && popd",
        f"cd {scratch} && cd .claude && echo x > settings.json",
    ):
        _guard_allows(command, fake_repo, hook)
    # the same writes from a session whose cwd is the scratch clone itself
    for command in ("sed -i 's/a/b/' .claude/settings.json", "echo x > .agents/hooks/pre-shell.py", "rm -rf .claude"):
        _guard_allows(command, scratch, hook)
    for target in (scratch / ".claude" / "settings.json", scratch / "docs" / "governance" / "guild-roster.json"):
        assert _guard_verdict(_claude_write(str(target), fake_repo), fake_repo, hook) is None, target
        assert _guard_verdict(_claude_write(str(target), scratch), scratch, hook) is None, target


def test_168_4_a_cd_that_fails_or_ends_with_its_subshell_does_not_move_the_write(fake_repo: Path, tmp_path: Path) -> None:
    # Re-review L-B: such a cd leaves the shell in the guarded checkout, so the relative write lands there.
    scratch = _scratch_clone_168_4(fake_repo, tmp_path)
    hook = _guard_repo_168_4(fake_repo)
    for command in (
        "cd /nonexistent-dir-168-4; sed -i 's/a/b/' .claude/settings.json",
        f"cd {scratch}-typo; echo x > .agents/hooks/pre-shell.py",
        f"cd {scratch}-typo && cd .claude; echo x > settings.json",
        f"({' '.join(['cd', str(scratch)])}); sed -i 's/a/b/' .claude/settings.json",
        f"( cd {scratch} ); echo x > .claude/settings.json",
        f"(echo start; cd {scratch}); rm -f .agents/hooks/pre-shell.py",
        f"pushd {scratch}-typo; sed -i 's/a/b/' docs/governance/guild-roster.json",
    ):
        _guard_denies(command, fake_repo, hook)
    # a cd into a folder that exists still moves the write, as the sanctioned form needs
    _guard_allows(f"cd {scratch}; sed -i 's/a/b/' .claude/settings.json", fake_repo, hook)


def test_168_4_a_variable_the_line_assigns_is_read_in_a_cd_and_a_write(fake_repo: Path, tmp_path: Path) -> None:
    # Re-review L-A: the scratch idiom `S=<clone>; cd $S && ...` is the sanctioned form; an unassigned variable is
    # judged against the call's own directory, and the reason names the absolute-path and `git -C` forms.
    scratch = _scratch_clone_168_4(fake_repo, tmp_path)
    hook = _guard_repo_168_4(fake_repo)
    for command in (
        f"S={scratch}; cd $S && sed -i 's/a/b/' .claude/settings.json",
        f'export S={scratch} && cd "$S" && echo x > .agents/hooks/pre-shell.py',
        f"S={scratch}; T=$S/.claude; cd ${{T}} && echo x > settings.json",
        f"S={scratch}; echo x > $S/.claude/settings.json",
        f"S={scratch}; git -C $S checkout -- .claude/settings.json",
    ):
        _guard_allows(command, fake_repo, hook)
    for command in (
        "cd $UNSET_168_4 && sed -i 's/a/b/' .claude/settings.json",
        "S=$(mktemp -d); cd $S && sed -i 's/a/b/' .claude/settings.json",
        f"S={fake_repo}; cd /tmp && echo x > $S/.claude/settings.json",
    ):
        _guard_denies(command, fake_repo, hook)
    # from the scratch clone, a variable naming the guarded checkout is read too
    _guard_denies(f"S={fake_repo}; sed -i 's/a/b/' $S/.claude/settings.json", scratch, hook)
    assert "git -C <clone>" in _real_session_denial_reason("session-guard-write")


@pytest.mark.parametrize(
    "command",
    [
        f"gh pr merge 12 --merge; {_FINALIZE_168_4}",
        f"gh pr merge 12 --merge\n{_FINALIZE_168_4}",
        f"gh pr merge 12 --merge;\n{_FINALIZE_168_4}",
        f"gh pr merge 12 --merge || {_FINALIZE_168_4}",
        f"gh pr merge 12 --merge | tee merge.log && {_FINALIZE_168_4}",
        f"gh pr merge 12 --merge & {_FINALIZE_168_4}",
        f"gh pr merge 12 --merge && gh pr view 12; {_FINALIZE_168_4}",
        "gh pr merge 12 --merge; python -m pyforge.marshal.dispatch_land_finalize pyforge-steward 168-4-x",
        f"bash -c 'gh pr merge 12 --merge; {_FINALIZE_168_4}'",
    ],
)
def test_168_4_a_finalize_not_chained_to_its_merge_by_and_is_denied(fake_repo: Path, command: str) -> None:
    _assert_denied_with("gh-pr-merge-finalize-unchained", command, fake_repo)


@pytest.mark.parametrize(
    "command",
    [
        f"gh pr merge 12 --merge && {_FINALIZE_168_4}",
        f"gh pr merge 12 --merge &&\n{_FINALIZE_168_4}",  # review L1: a new line after && continues the line
        f"gh pr merge 12 --merge &&  \n  gh pr view 12 &&\n{_FINALIZE_168_4}",
        f"gh pr merge 12 --merge --subject 'Merge x' && gh pr view 12 --json state && {_FINALIZE_168_4}",
        _FINALIZE_168_4,
        "gh pr merge 12 --merge; gh pr view 12",
        f"{_FINALIZE_168_4}; gh pr merge 12 --merge",
        "gh pr merge 12 --merge; grep -rn dispatch_land_finalize src",
    ],
)
def test_168_4_the_and_chained_finalize_and_other_lines_stay_allowed(fake_repo: Path, command: str) -> None:
    _assert_allowed(command, fake_repo)


def test_168_4_claude_settings_route_every_mcp_tool_to_the_hook_and_not_the_agent_tool() -> None:
    entries = json.loads((REPO_ROOT / ".claude" / "settings.json").read_text(encoding="utf-8"))["hooks"]["PreToolUse"]
    by_matcher = {e.get("matcher"): e for e in entries}
    mcp = re.compile(by_matcher["mcp__.*"]["matcher"])
    for name in ("mcp__gemini__gemini_chat", "mcp__conda_forge_server__validate_recipe", *_SESSION_STARTERS_168_4):
        assert mcp.search(name), name
    assert by_matcher["mcp__.*"]["hooks"][0]["command"].endswith(".agents/hooks/pre-shell.py")
    # ruling (ev): no rule reads the Agent tool, so no matcher routes it
    assert not any(re.search(str(m), "Agent") for m in by_matcher if m and m != "Edit|Write|NotebookEdit")
    assert "Agent" not in str(by_matcher.get("Edit|Write|NotebookEdit", {}).get("matcher", "")).split("|")


# The operator's per-session switch for conda-forge feedstock PRs (2026-12-19): a hook cannot read the chat, so the
# operator's explicit ask is the environment variable set when the session starts. Absent or any value but "1": the
# outward GitHub write rows deny a feedstock PR as before. Set to "1": a fork of, or a PR to, a conda-forge
# `*-feedstock` repository passes; staged-recipes and every other foreign repository stay denied.
_FEEDSTOCK_PR = "gh pr create --repo conda-forge/numpy-feedstock --title x --body y"
_FEEDSTOCK_FORK = "gh repo fork conda-forge/numpy-feedstock --clone=false"


@pytest.mark.parametrize("command", [_FEEDSTOCK_PR, _FEEDSTOCK_FORK])
@pytest.mark.parametrize("value", [None, "", "0", "yes", "true"])
def test_a_feedstock_pr_is_denied_without_the_operator_s_session_switch(
    fake_repo: Path, command: str, value: Optional[str]
) -> None:
    env = {} if value is None else {"PYFORGE_ALLOW_FEEDSTOCK_PR": value}
    result = _run(_claude_bash(command, fake_repo), fake_repo, env_extra=env)
    assert _claude_deny_reason(result) is not None


@pytest.mark.parametrize("command", [_FEEDSTOCK_PR, _FEEDSTOCK_FORK])
def test_a_feedstock_pr_is_allowed_when_the_operator_set_the_session_switch(fake_repo: Path, command: str) -> None:
    result = _run(_claude_bash(command, fake_repo), fake_repo, env_extra={"PYFORGE_ALLOW_FEEDSTOCK_PR": "1"})
    assert _claude_deny_reason(result) is None


@pytest.mark.parametrize(
    "command",
    [
        "gh pr create --repo conda-forge/staged-recipes --title x --body y",
        "gh pr create --repo someone/other-repo --title x --body y",
        "gh repo fork conda-forge/staged-recipes --clone=false",
    ],
)
def test_the_session_switch_allows_only_conda_forge_feedstocks(fake_repo: Path, command: str) -> None:
    result = _run(_claude_bash(command, fake_repo), fake_repo, env_extra={"PYFORGE_ALLOW_FEEDSTOCK_PR": "1"})
    assert _claude_deny_reason(result) is not None


# --------------------------------------------------------------------------
# Epic 245 / STEWRD-CAP-222: an agent cannot change a protected gate's switch.
# Protected means `protected = true` in scripts/gate_flags.toml. The switch is
# `defaultVariant` of that key in src/platform/config/flags.json; an overlay
# write that changes a protected gate key is the same denial. Clearing or
# removing a protected mark in the registry is denied so an agent cannot
# unprotect a gate and then flip it.
# --------------------------------------------------------------------------

_PROTECTED_GATE_RULE = "protected-gate-switch-write"
_PROTECTED_GATE_KEY = "pyforge.guild.gate.flag_gate"
_UNPROTECTED_GATE_KEY = "pyforge.steward.gate.prove_rows"
_ORDINARY_FLAG_KEY = "pyforge.cutover_root"
_FLAGS_REL = "src/platform/config/flags.json"
_OVERLAYS_REL = "src/platform/config/flag-overlays.json"
_REGISTRY_REL = "scripts/gate_flags.toml"


def _flag_entry(variant: str, *, cutover: bool = False) -> dict[str, Any]:
    if cutover:
        return {
            "state": "ENABLED",
            "variants": {"local-recipes": "local-recipes", "foundry": "foundry"},
            "defaultVariant": variant,
        }
    return {
        "state": "ENABLED",
        "variants": {"on": True, "off": False},
        "defaultVariant": variant,
    }


def _plant_gate_switch_tree(repo: Path) -> None:
    """The three files the protected-gate denial reads, copied or synthesised into ``repo``."""
    scripts = repo / "scripts"
    scripts.mkdir(exist_ok=True)
    shutil.copy(REPO_ROOT / _REGISTRY_REL, scripts / "gate_flags.toml")
    config = repo / "src" / "platform" / "config"
    config.mkdir(parents=True, exist_ok=True)
    flags = {
        "flags": {
            _ORDINARY_FLAG_KEY: _flag_entry("local-recipes", cutover=True),
            _PROTECTED_GATE_KEY: _flag_entry("on"),
            _UNPROTECTED_GATE_KEY: _flag_entry("on"),
        }
    }
    (config / "flags.json").write_text(json.dumps(flags, indent=2) + "\n", encoding="utf-8")
    overlays = {
        "dev": {_PROTECTED_GATE_KEY: "on", _UNPROTECTED_GATE_KEY: "on", _ORDINARY_FLAG_KEY: "local-recipes"},
        "staging": {_PROTECTED_GATE_KEY: "on", _UNPROTECTED_GATE_KEY: "on"},
        "production": {_PROTECTED_GATE_KEY: "on", _UNPROTECTED_GATE_KEY: "on"},
    }
    (config / "flag-overlays.json").write_text(json.dumps(overlays, indent=2) + "\n", encoding="utf-8")


def _gate_repo_245(repo: Path) -> Path:
    """Install the hook copy (as 168.4) and plant the gate-switch files."""
    hook = _guard_repo_168_4(repo)
    _plant_gate_switch_tree(repo)
    return hook


def _protected_gate_reason() -> str:
    return _real_session_denial_reason(_PROTECTED_GATE_RULE)


def _gate_denies(payload: dict[str, Any], cwd: Path, hook: Path) -> None:
    assert _guard_verdict(payload, cwd, hook) == _protected_gate_reason(), payload


def _gate_allows(payload: dict[str, Any], cwd: Path, hook: Path) -> None:
    assert _guard_verdict(payload, cwd, hook) is None, payload


def _gate_shell_denies(command: str, cwd: Path, hook: Path) -> None:
    reason = _protected_gate_reason()
    for harness, payload in _shell_payloads(command, cwd):
        assert _guard_verdict(payload, cwd, hook) == reason, (harness, command)
    agy = _antigravity_captured("PreToolUse:run_command", cwd, CommandLine=command)
    result = _hook_child(agy, cwd, hook_path=hook)
    assert result.returncode == 0, result.stderr
    assert _antigravity_decision(result) == {"decision": "deny", "reason": reason}, (command, result.stdout)


def _gate_shell_allows(command: str, cwd: Path, hook: Path) -> None:
    for harness, payload in _shell_payloads(command, cwd):
        assert _guard_verdict(payload, cwd, hook) is None, (harness, command)
    agy = _antigravity_captured("PreToolUse:run_command", cwd, CommandLine=command)
    result = _hook_child(agy, cwd, hook_path=hook)
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == "", (command, result.stdout)


def test_245_the_roster_row_and_its_matcher_are_declared() -> None:
    real = json.loads(REAL_ROSTER.read_text(encoding="utf-8"))
    (rule,) = [r for r in real["session_denials"] if r["id"] == _PROTECTED_GATE_RULE]
    assert set(rule["applies_to"]) == {"edit_write", "bash"}
    assert set(rule["paths"]) == {_FLAGS_REL, _OVERLAYS_REL, _REGISTRY_REL}
    reason = str(rule["reason"])
    assert "operator" in reason
    assert "patch" in reason
    module = _load_module()
    assert _PROTECTED_GATE_RULE in module.MATCHERS


def test_245_an_edit_that_flips_a_protected_gate_switch_is_denied(fake_repo: Path, fake_worktree: Path) -> None:
    hook = _gate_repo_245(fake_repo)
    reason = _protected_gate_reason()
    for checkout in (fake_repo, fake_worktree):
        if checkout is fake_worktree:
            _plant_gate_switch_tree(checkout)
        flags = checkout / _FLAGS_REL
        flipped = json.loads(flags.read_text(encoding="utf-8"))
        flipped["flags"][_PROTECTED_GATE_KEY]["defaultVariant"] = "off"
        payloads = [
            _claude_edit(
                flags,
                f'"{_PROTECTED_GATE_KEY}": {{\n      "state": "ENABLED",\n      "variants": {{\n        "on": true,\n        "off": false\n      }},\n      "defaultVariant": "on"',
                f'"{_PROTECTED_GATE_KEY}": {{\n      "state": "ENABLED",\n      "variants": {{\n        "on": true,\n        "off": false\n      }},\n      "defaultVariant": "off"',
                checkout,
            ),
            dict(
                _claude_write(str(flags), checkout),
                tool_input={"file_path": str(flags), "content": json.dumps(flipped, indent=2) + "\n"},
            ),
        ]
        for payload in payloads:
            assert _guard_verdict(payload, checkout, hook) == reason, payload.get("tool_input")
        for tool in ("Write", "StrReplace", "Delete"):
            cursor = _cursor_captured("preToolUse:Write", checkout, file_path=str(flags))
            cursor["tool_name"] = tool
            assert _guard_verdict(cursor, checkout, hook) == reason, tool
        for key in ("PreToolUse:write_file", "PreToolUse:edit_file"):
            agy = _antigravity_captured(key, checkout, Path=str(flags))
            result = _hook_child(agy, checkout, hook_path=hook)
            assert result.returncode == 0, result.stderr
            assert _antigravity_decision(result) == {"decision": "deny", "reason": reason}, key


def test_245_an_edit_that_flips_an_unprotected_gate_or_an_ordinary_flag_is_allowed(
    fake_repo: Path,
) -> None:
    hook = _gate_repo_245(fake_repo)
    flags = fake_repo / _FLAGS_REL
    unprotected_doc = json.loads(flags.read_text(encoding="utf-8"))
    unprotected_doc["flags"][_UNPROTECTED_GATE_KEY]["defaultVariant"] = "off"
    unprotected = json.dumps(unprotected_doc, indent=2) + "\n"
    ordinary_doc = json.loads(flags.read_text(encoding="utf-8"))
    ordinary_doc["flags"][_ORDINARY_FLAG_KEY]["defaultVariant"] = "foundry"
    ordinary = json.dumps(ordinary_doc, indent=2) + "\n"
    _gate_allows(
        dict(_claude_write(str(flags), fake_repo), tool_input={"file_path": str(flags), "content": unprotected}),
        fake_repo,
        hook,
    )
    _gate_allows(
        dict(_claude_write(str(flags), fake_repo), tool_input={"file_path": str(flags), "content": ordinary}),
        fake_repo,
        hook,
    )
    _gate_allows(_claude_edit(flags, '"defaultVariant": "local-recipes"', '"defaultVariant": "foundry"', fake_repo), fake_repo, hook)


def test_245_an_overlay_write_that_changes_a_protected_gate_key_is_denied(fake_repo: Path) -> None:
    hook = _gate_repo_245(fake_repo)
    overlays = fake_repo / _OVERLAYS_REL
    _gate_denies(_claude_edit(overlays, f'"{_PROTECTED_GATE_KEY}": "on"', f'"{_PROTECTED_GATE_KEY}": "off"', fake_repo), fake_repo, hook)


def test_245_an_overlay_write_that_changes_an_unprotected_gate_key_is_allowed(fake_repo: Path) -> None:
    hook = _gate_repo_245(fake_repo)
    overlays = fake_repo / _OVERLAYS_REL
    _gate_allows(
        _claude_edit(overlays, f'"{_UNPROTECTED_GATE_KEY}": "on"', f'"{_UNPROTECTED_GATE_KEY}": "off"', fake_repo),
        fake_repo,
        hook,
    )


def test_245_clearing_or_removing_a_protected_mark_is_denied(fake_repo: Path) -> None:
    hook = _gate_repo_245(fake_repo)
    registry = fake_repo / _REGISTRY_REL
    text = registry.read_text(encoding="utf-8")
    cleared = text.replace(
        'name = "flag_gate_check"\nkey = "pyforge.guild.gate.flag_gate"\nprotected = true',
        'name = "flag_gate_check"\nkey = "pyforge.guild.gate.flag_gate"\nprotected = false',
        1,
    )
    removed = text.replace(
        '[[gate]]\nname = "flag_gate_check"\nkey = "pyforge.guild.gate.flag_gate"\nprotected = true\n\n',
        "",
        1,
    )
    _gate_denies(
        dict(_claude_write(str(registry), fake_repo), tool_input={"file_path": str(registry), "content": cleared}),
        fake_repo,
        hook,
    )
    _gate_denies(
        dict(_claude_write(str(registry), fake_repo), tool_input={"file_path": str(registry), "content": removed}),
        fake_repo,
        hook,
    )
    _gate_denies(
        _claude_edit(
            registry,
            'key = "pyforge.guild.gate.flag_gate"\nprotected = true',
            'key = "pyforge.guild.gate.flag_gate"\nprotected = false',
            fake_repo,
        ),
        fake_repo,
        hook,
    )


def test_245_changing_an_unprotected_registry_row_is_allowed(fake_repo: Path) -> None:
    hook = _gate_repo_245(fake_repo)
    registry = fake_repo / _REGISTRY_REL
    _gate_allows(
        _claude_edit(
            registry,
            'name = "prove_rows"\nkey = "pyforge.steward.gate.prove_rows"\nprotected = false',
            'name = "prove_rows_renamed"\nkey = "pyforge.steward.gate.prove_rows"\nprotected = false',
            fake_repo,
        ),
        fake_repo,
        hook,
    )


@pytest.mark.parametrize(
    "command",
    [
        "sed -i 's/\"defaultVariant\": \"on\"/\"defaultVariant\": \"off\"/' src/platform/config/flags.json",
        "python3 -c \"print(1)\" > src/platform/config/flags.json",
        "echo '{}' > src/platform/config/flag-overlays.json",
        "sed -i 's/protected = true/protected = false/' scripts/gate_flags.toml",
        "rm -f src/platform/config/flags.json",
        "cp flags-copy.json src/platform/config/flags.json",
        "git checkout -- src/platform/config/flags.json",
        "cd src/platform/config && echo x > flags.json",
    ],
)
def test_245_a_shell_write_to_a_protected_gate_file_is_denied(fake_repo: Path, command: str) -> None:
    hook = _gate_repo_245(fake_repo)
    _gate_shell_denies(command, fake_repo, hook)


def test_245_reads_of_the_gate_files_and_writes_on_a_scratch_clone_stay_allowed(
    fake_repo: Path, tmp_path: Path
) -> None:
    hook = _gate_repo_245(fake_repo)
    scratch = tmp_path / "scratch-clone-245"
    _git(["clone", "-q", str(fake_repo), str(scratch)], tmp_path)
    _plant_gate_switch_tree(scratch)
    for command in (
        "cat src/platform/config/flags.json",
        "cat src/platform/config/flag-overlays.json",
        "cat scripts/gate_flags.toml",
        "grep defaultVariant src/platform/config/flags.json",
        f"echo x > {scratch / 'src' / 'platform' / 'config' / 'flags.json'}",
        f"sed -i 's/on/off/' {scratch / 'scripts' / 'gate_flags.toml'}",
        f"cd {scratch} && sed -i 's/on/off/' src/platform/config/flags.json",
    ):
        _gate_shell_allows(command, fake_repo, hook)
    _gate_shell_allows("echo x > src/platform/config/flags.json", scratch, hook)
    assert (
        _guard_verdict(_claude_write(str(scratch / _FLAGS_REL), fake_repo), fake_repo, hook) is None
    )
    _gate_allows(
        _claude_write(str(fake_repo / "tests" / "scripts" / "test_pre_shell_hook.py"), fake_repo),
        fake_repo,
        hook,
    )


def test_245_the_reason_names_the_sanctioned_form() -> None:
    reason = _protected_gate_reason()
    assert "operator" in reason
    assert "patch" in reason
    assert "hand" in reason or "by hand" in reason


def test_245_an_operator_change_to_a_protected_gate_switch_is_accepted(fake_repo: Path) -> None:
    """STEWRD-CAP-222 operator: the operator writes the switch by hand; Steward keeps that value."""
    hook = _gate_repo_245(fake_repo)
    flags = fake_repo / _FLAGS_REL
    payload = json.loads(flags.read_text(encoding="utf-8"))
    payload["flags"][_PROTECTED_GATE_KEY]["defaultVariant"] = "off"
    flags.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    held = json.loads(flags.read_text(encoding="utf-8"))
    assert held["flags"][_PROTECTED_GATE_KEY]["defaultVariant"] == "off"
    kept = json.dumps(held, indent=2) + "\n"
    _gate_allows(
        dict(_claude_write(str(flags), fake_repo), tool_input={"file_path": str(flags), "content": kept}),
        fake_repo,
        hook,
    )
    undone = json.loads(kept)
    undone["flags"][_PROTECTED_GATE_KEY]["defaultVariant"] = "on"
    _gate_denies(
        dict(
            _claude_write(str(flags), fake_repo),
            tool_input={"file_path": str(flags), "content": json.dumps(undone, indent=2) + "\n"},
        ),
        fake_repo,
        hook,
    )


# --------------------------------------------------------------------------
# Story 245.1 B2: the session-denials hook reads its switch from origin/main
# and skips when that switch is off. Operator patch only.
# --------------------------------------------------------------------------

_SESSION_DENIALS_KEY = "pyforge.guild.gate.session_denials"
_GATE_FLAGS_KEY = "pyforge.steward.gate_flags"
_PIX_ADD = "pixi add numpy"


def _plant_origin_main_session_denials(repo: Path, variant: str) -> None:
    """Commit switch files, then point origin/main at that commit."""
    scripts = repo / "scripts"
    scripts.mkdir(exist_ok=True)
    shutil.copy(REPO_ROOT / "scripts" / "gate_flags.toml", scripts / "gate_flags.toml")
    config = repo / "src" / "platform" / "config"
    config.mkdir(parents=True, exist_ok=True)
    flags = json.loads((REPO_ROOT / "src" / "platform" / "config" / "flags.json").read_text(encoding="utf-8"))
    flags["flags"][_GATE_FLAGS_KEY]["defaultVariant"] = "on"
    flags["flags"][_SESSION_DENIALS_KEY]["defaultVariant"] = variant
    (config / "flags.json").write_text(json.dumps(flags, indent=2) + "\n", encoding="utf-8")
    overlays = json.loads(
        (REPO_ROOT / "src" / "platform" / "config" / "flag-overlays.json").read_text(encoding="utf-8")
    )
    for env in ("dev", "staging", "production"):
        named = overlays.setdefault(env, {})
        named[_GATE_FLAGS_KEY] = "on"
        named[_SESSION_DENIALS_KEY] = variant
    (config / "flag-overlays.json").write_text(json.dumps(overlays, indent=2) + "\n", encoding="utf-8")
    _git(["add", "-A"], repo)
    _git(["commit", "-q", "-m", f"session_denials {variant}"], repo)
    _git(["update-ref", "refs/remotes/origin/main", "HEAD"], repo)


def test_245_1_session_denials_off_on_origin_main_skips_the_hook(fake_repo: Path) -> None:
    _plant_origin_main_session_denials(fake_repo, "off")
    result = _run(_claude_bash(_PIX_ADD, fake_repo), fake_repo)
    assert result.returncode == 0, result.stderr
    assert "skipped session_denials: switch off" in result.stderr
    assert _verdict(result) == "allow"


def test_245_1_session_denials_on_on_origin_main_still_denies(fake_repo: Path) -> None:
    _plant_origin_main_session_denials(fake_repo, "on")
    result = _run(_claude_bash(_PIX_ADD, fake_repo), fake_repo)
    assert result.returncode == 0, result.stderr
    assert _verdict(result) == "deny"


def test_245_1_session_denials_fail_open_when_origin_main_is_missing(fake_repo: Path) -> None:
    result = _run(_claude_bash(_PIX_ADD, fake_repo), fake_repo)
    assert result.returncode == 0, result.stderr
    assert _verdict(result) == "deny"
