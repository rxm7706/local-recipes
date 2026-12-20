"""Steward Story 168.5 (STEWRD-CAP-206): the cross-tool scripts and the session guard live in ``.agents/``, not ``.claude/``.

The 64 conda-forge-expert command-line wrappers every harness calls moved from ``.claude/scripts/conda-forge-expert/`` to
``.agents/scripts/conda-forge-expert/`` (the first half; it holds on the branch). The session guard moved from
``.claude/hooks/pre-shell.py`` to ``.agents/hooks/pre-shell.py`` by the operator's patch, because the session hook denies any
session edit to the guard and to the files that register it (the second half; it skips until the patch has moved the guard,
then holds each harness's registration to the new path). Both halves read tracked paths and file text; nothing is imported or
changed.
"""

from __future__ import annotations

import json
import re
import subprocess
import tomllib
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]
WRAPPERS = ".agents/scripts/conda-forge-expert/"
OLD_WRAPPERS = ".claude/scripts"
GUARD = ".agents/hooks/pre-shell.py"
OLD_GUARD = ".claude/hooks/pre-shell.py"
GUARD_MOVED = (REPO / GUARD).is_file()
GUARD_PENDING = "the operator's patch has not yet moved the session guard to .agents/hooks/ (Story 168.5)"
REGISTRATIONS = (".claude/settings.json", ".cursor/hooks.json", ".agents/hooks.json")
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


@pytest.mark.skipif(not GUARD_MOVED, reason=GUARD_PENDING)
def test_the_claude_folder_holds_no_guard_wrapper_or_server() -> None:
    kept = [
        path
        for path in _tracked(".claude")
        if not path.startswith((".claude/skills/", ".claude/memory/", ".claude/docs/"))
    ]
    assert OLD_GUARD not in kept
    assert [path for path in kept if path.startswith((".claude/scripts/", ".claude/tools/"))] == []
    assert [path for path in kept if path.startswith(".claude/hooks/")] == [".claude/hooks/session-start.sh"]


@pytest.mark.skipif(not GUARD_MOVED, reason=GUARD_PENDING)
@pytest.mark.parametrize("registration", REGISTRATIONS)
def test_each_harness_registers_the_guard_at_the_neutral_path(registration: str) -> None:
    text = (REPO / registration).read_text(encoding="utf-8")
    json.loads(text)
    assert GUARD in text
    assert OLD_GUARD not in text
