"""Fixture builders shared by the machine-baseline tests (Story 168.2, STEWRD-CAP-203).

A fixture checkout is a real ``git init`` folder holding the hook files and a small policy; a fixture home folder is a
plain folder under ``tmp_path``. Nothing here reads the running user's files.
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

from pyforge.steward import machine_baseline

_POLICY = """
version = 1

[[file]]
harness = "claude-code"
name = "Claude Code"
layer = "user"
path = ".claude/settings.json"
format = "claude-settings"

[[file]]
harness = "claude-code"
name = "Claude Code"
layer = "project"
path = ".claude/settings.json"
format = "claude-settings"

[[file]]
harness = "claude-code"
name = "Claude Code"
layer = "local"
path = ".claude/settings.local.json"
format = "claude-settings"

[[file]]
harness = "antigravity"
name = "Antigravity"
layer = "user"
path = ".gemini/antigravity-cli/settings.json"
format = "agy-settings"

[[file]]
harness = "cursor"
name = "Cursor"
layer = "user"
path = ".cursor/cli-config.json"
format = "cursor-cli-config"

[[file]]
harness = "codex"
name = "Codex"
layer = "user"
path = ".codex/rules/default.rules"
format = "codex-rules"

[[forbidden_allow]]
id = "git-push-main"
command = "git push origin main"
source = "session-denial:git-push-to-main"
why = "a push that moves main skips the pull request"

[[forbidden_allow]]
id = "git-push-force-short"
command = "git push -f"
source = "settings-deny:Bash(git push -f)"
why = "the checked-in settings deny a force push"

[[forbidden_allow]]
id = "kill-by-name"
command = "pkill"
source = "team-memory:stop-only-the-processes-you-started"
why = "stop only a process you started, by its process id"

[[forbidden_allow]]
id = "retired-launcher"
command = "scripts/bmad-switch"
match = "word"
source = "agents-md:Address BMAD projects deliberately"
why = "the retired launcher moves shared state"

[[guard]]
id = "git-hooks"

[[guard]]
id = "folder-trust"
harness = "claude-code"
name = "Claude Code"
path = ".claude.json"
format = "claude-projects"
operator_step = "start Claude Code here and accept its trust prompt"

[[guard]]
id = "folder-trust"
harness = "antigravity"
name = "Antigravity"
path = ".gemini/antigravity-cli/settings.json"
format = "trusted-workspaces"
operator_step = "trust the workspace in Antigravity"

[[guard]]
id = "attribution-off"
harness = "claude-code"
name = "Claude Code"
path = ".claude/settings.json"
format = "claude-attribution"
install = true
create = true
doc = "the Claude Code settings reference"
operator_step = "set attribution.commit and attribution.pr to empty strings"

[[guard]]
id = "attribution-off"
harness = "cursor"
name = "Cursor"
path = ".cursor/cli-config.json"
format = "cursor-attribution"
install = false
operator_step = "set both attribution keys to false in Cursor's CLI configuration"
"""

_HOOKS = ("pre-commit", "commit-msg", "pre-push")


def _json(path: Path, data: object, *, indent: int | str | None = 2) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=indent) + "\n", encoding="utf-8")
    return path


def _checkout(
    parent: Path, name: str = "repo", *, hooks: tuple[str, ...] = _HOOKS, policy: str | None = _POLICY
) -> Path:
    root = parent / name
    subprocess.run(["git", "init", "-q", str(root)], check=True, capture_output=True)
    hooks_dir = root / ".git" / "hooks"
    for sample in hooks_dir.glob("*.sample"):
        sample.unlink()
    for kind in hooks:
        (hooks_dir / kind).write_text("#!/bin/sh\n", encoding="utf-8")
    if policy is not None:
        (root / "docs" / "governance").mkdir(parents=True)
        (root / "docs" / "governance" / "machine-baseline.toml").write_text(policy, encoding="utf-8")
    return root


def _worktree(root: Path, parent: Path, name: str = "wt") -> Path:
    """A real ``git worktree add`` of the fixture checkout, holding its own copy of the policy file."""
    subprocess.run(
        [
            "git",
            "-C",
            str(root),
            "-c",
            "user.name=t",
            "-c",
            "user.email=t@example.com",
            "commit",
            "--allow-empty",
            "-qm",
            "x",
        ],
        check=True,
        capture_output=True,
    )
    worktree = parent / name
    subprocess.run(
        ["git", "-C", str(root), "worktree", "add", "-q", "--detach", str(worktree)], check=True, capture_output=True
    )
    (worktree / "docs" / "governance").mkdir(parents=True)
    (worktree / "docs" / "governance" / "machine-baseline.toml").write_text(_POLICY, encoding="utf-8")
    return worktree


def _trust(home: Path, root: Path, *, trusted: bool = True) -> None:
    _json(home / ".claude.json", {"projects": {str(root): {"hasTrustDialogAccepted": trusted}}})


def _dirty_home(home: Path, root: Path) -> None:
    """A machine that departs from the policy in each way the check names."""
    _json(
        home / ".claude" / "settings.json",
        {
            "env": {"NOT_PRINTED": "value-that-must-never-reach-a-report"},
            "permissions": {"allow": ["Bash(git push origin main)", "EnterWorktree"], "deny": ["Bash(rm -rf /)"]},
            "autoMode": {"soft_deny": ["$defaults", "destructive kubectl writes in the platform namespaces"]},
        },
    )
    _json(
        root / ".claude" / "settings.local.json",
        {"permissions": {"allow": ['Bash(pkill -f "tail -f")', "Bash(scripts/bmad-switch pyforge-herald *)"]}},
    )
    _json(
        home / ".gemini" / "antigravity-cli" / "settings.json",
        {"permissions": {"allow": ["command(ls)", "command(git push origin main)"]}, "trustedWorkspaces": []},
    )
    _json(home / ".cursor" / "cli-config.json", {"attribution": {"attributeCommitsToAgent": True}})
    _trust(home, root, trusted=False)


def _clean_home(home: Path, root: Path) -> None:
    """A machine that holds the baseline: nothing forbidden is allowed, every guard is in place."""
    _json(
        home / ".claude" / "settings.json",
        {
            "permissions": {"allow": ["Bash(git push *)", "Bash(pixi run *)", "WebFetch(domain:github.com)"]},
            "attribution": {"commit": "", "pr": "", "sessionUrl": False},
        },
    )
    _json(
        home / ".gemini" / "antigravity-cli" / "settings.json",
        {"permissions": {"allow": ["command(ls)", "command(git diff)"]}, "trustedWorkspaces": [str(root.parent)]},
    )
    _json(
        home / ".cursor" / "cli-config.json",
        {"attribution": {"attributeCommitsToAgent": False, "attributePRsToAgent": False}},
    )
    (home / ".codex" / "rules").mkdir(parents=True)
    (home / ".codex" / "rules" / "default.rules").write_text(
        'prefix_rule(pattern=["git", "switch", "-c"], decision="allow")\n', encoding="utf-8"
    )
    _trust(home, root)


def _snapshot(folder: Path) -> dict[str, bytes]:
    return {str(p.relative_to(folder)): p.read_bytes() for p in sorted(folder.rglob("*")) if p.is_file()}


def _rows(root: Path, home: Path) -> dict[str, machine_baseline.BaselineRow]:
    return {row.name: row for row in machine_baseline.baseline_rows(root, home)}


def _claude_attribution(home: Path) -> object:
    return json.loads((home / ".claude" / "settings.json").read_text(encoding="utf-8")).get("attribution")
