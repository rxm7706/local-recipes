"""Steward Story 168.5 (STEWRD-CAP-206): the cross-tool scripts and the session guard live in ``.agents/``, not ``.claude/``.

The 64 conda-forge-expert command-line wrappers every harness calls moved from ``.claude/scripts/conda-forge-expert/`` to
``.agents/scripts/conda-forge-expert/`` (the first half), and the session guard from ``.claude/hooks/pre-shell.py`` to
``.agents/hooks/pre-shell.py`` (the second half; the operator's patch landed it, so no case skips). The second half holds
each harness's registration to the new path by the ``command`` of every guard hook, resolved against the folder the harness
runs it from: a typo in one command, or in one matcher's entry, fails here, whatever else the file still names. Both halves
read tracked paths and file text; nothing is imported or changed.
"""

from __future__ import annotations

import json
import os
import re
import shlex
import subprocess
import tomllib
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]
WRAPPERS = ".agents/scripts/conda-forge-expert/"
OLD_WRAPPERS = ".claude/scripts"
GUARD = ".agents/hooks/pre-shell.py"
OLD_GUARD = ".claude/hooks/pre-shell.py"
#: Each harness's registration: the events that run the guard, how many guard commands they hold, and the folder the
#: harness runs a command from (Antigravity runs from ``.agents/``, hence its ``../.agents/hooks/pre-shell.py``).
REGISTRATIONS = {
    ".claude/settings.json": (("PreToolUse",), 3, "."),  # the Bash, Edit|Write|NotebookEdit and mcp__.* matchers
    ".cursor/hooks.json": (("beforeShellExecution", "preToolUse"), 2, "."),
    ".agents/hooks.json": (("PreToolUse",), 1, ".agents"),
}
WRAPPER_PATH = re.compile(r"\.agents/scripts/conda-forge-expert/[A-Za-z0-9_.\-]+")


def _tracked(*pathspecs: str) -> list[str]:
    out = subprocess.run(
        ["git", "-C", str(REPO), "ls-files", "-z", "--", *pathspecs], capture_output=True, check=True
    ).stdout.decode()
    return [line for line in out.split("\0") if line]


def test_no_wrapper_is_tracked_under_the_claude_folder() -> None:
    assert _tracked(OLD_WRAPPERS) == []


def test_the_wrappers_are_tracked_under_the_neutral_folder() -> None:
    tracked = _tracked(WRAPPERS)
    assert WRAPPERS + "README.md" in tracked
    assert WRAPPERS + "native-build.sh" in tracked
    assert sum(1 for path in tracked if path.endswith(".py")) >= 55, tracked


def test_the_ignore_file_tracks_the_neutral_script_and_hook_folders() -> None:
    probes = [WRAPPERS + "a_new_wrapper.py", ".agents/hooks/a_new_guard.py"]
    result = subprocess.run(
        ["git", "-C", str(REPO), "check-ignore", "--no-index", *probes], capture_output=True, text=True, check=False
    )
    assert result.returncode == 1 and result.stdout == "", result.stdout


def test_every_pixi_task_that_runs_a_wrapper_names_a_tracked_one() -> None:
    text = (REPO / "pixi.toml").read_text(encoding="utf-8")
    assert OLD_WRAPPERS not in text
    tasks: list[str] = []

    def walk(node: object) -> None:
        if isinstance(node, dict):
            cmd = node.get("cmd")
            if isinstance(cmd, str):
                tasks.append(cmd)
            for value in node.values():
                walk(value)

    walk(tomllib.loads(text))
    named = {path for cmd in tasks for path in WRAPPER_PATH.findall(cmd)}
    assert len(named) >= 20, named
    assert sorted(path for path in named if path not in set(_tracked(WRAPPERS))) == []


def test_no_workflow_filters_the_old_wrapper_folder() -> None:
    offenders = [
        str(path.relative_to(REPO))
        for path in sorted((REPO / ".github" / "workflows").glob("*.y*ml"))
        if OLD_WRAPPERS in path.read_text(encoding="utf-8")
    ]
    assert offenders == []


def test_the_claude_folder_holds_no_guard_wrapper_or_server() -> None:
    kept = _tracked(".claude")
    assert OLD_GUARD not in kept
    assert [path for path in kept if path.startswith((".claude/scripts/", ".claude/tools/"))] == []
    assert [path for path in kept if path.startswith(".claude/hooks/")] == [".claude/hooks/session-start.sh"]


def _commands(node: object) -> list[str]:
    """Every ``command`` string at or under ``node``."""
    if isinstance(node, dict):
        found = [node["command"]] if isinstance(node.get("command"), str) else []
        return found + [command for value in node.values() for command in _commands(value)]
    if isinstance(node, list):
        return [command for item in node for command in _commands(item)]
    return []


def _under(node: object, event: str) -> list[object]:
    """What each ``event`` key holds, wherever it sits (Antigravity nests its events under a group name)."""
    if isinstance(node, dict):
        return [node[event]] if event in node else [found for value in node.values() for found in _under(value, event)]
    return []


def _script_of(command: str, run_from: str) -> Path:
    """The script a ``python3 <script>`` hook command runs, resolved from the folder its harness runs it in."""
    words = shlex.split(command.replace("$CLAUDE_PROJECT_DIR", str(REPO)))
    assert words[0] == "python3" and len(words) == 2, command
    return Path(os.path.normpath((REPO / run_from / words[1])))


@pytest.mark.parametrize("registration", REGISTRATIONS)
def test_each_harness_registers_the_guard_at_the_neutral_path(registration: str) -> None:
    events, count, run_from = REGISTRATIONS[registration]
    text = (REPO / registration).read_text(encoding="utf-8")
    registered = json.loads(text)
    commands = [command for event in events for command in _commands(_under(registered, event))]
    assert len(commands) == count, (registration, commands)
    assert [str(_script_of(command, run_from)) for command in commands] == [str(REPO / GUARD)] * count, commands
    assert (REPO / GUARD).is_file()
    assert OLD_GUARD not in text
