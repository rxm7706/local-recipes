"""One resolver holds the loop-home root (marshal Story 136.1, spec-pyforge-core:CAP-15, AD-67).

Where bmad-loop homes live is answered by ``pyforge.core.loop_home`` alone. This guard reds any other tracked file that
holds the name: in a Python file, a string constant that holds ``.bmad-loops`` with no whitespace (a path, not prose),
or that equals ``BMAD_LOOP_HOME_ROOT``; in a ``scripts/*.sh`` file, a line outside a comment that holds
``.bmad-loops``. A Python file is a ``*.py`` file, or a file with no extension whose first line is a ``#!`` naming
``python`` (the pinned ``scripts/bmad-loop-worktree`` is one). Nothing under a ``tests/`` directory is scanned.

Four files hold the name where the leaf cannot reach. Each is pinned with its reason, and a pin whose file no longer
holds the name is stale and reds too, so the pins only shrink (the Story 117.6 pattern). Stdlib only: it runs in
``-e pyforge-ci``, in the Detectors workflow's scripts-suite step, on every pull request.
"""

from __future__ import annotations

import ast
import re
import subprocess
from collections.abc import Iterable, Mapping
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

RESOLVER = "src/shared/packages/pyforge-core/src/pyforge/core/loop_home.py"
NAME = ".bmad-loops"
VARIABLE = "BMAD_LOOP_HOME_ROOT"

#: The files that hold the name where the leaf cannot reach, each with its reason. Pins only shrink.
PINS: Mapping[str, str] = {
    "scripts/bmad-loop-worktree": (
        "a copied-managed seed artifact (pyforge-marshal/src/pyforge/marshal/seed/templates/manifest.yaml) that "
        "runs in adopting repositories, which have no pyforge-core"
    ),
    "scripts/fleet-poll-hourly.sh": "a shell script, which cannot import the leaf",
    "scripts/guild_image_ci.sh": (
        "the Guild image's own mount point inside the container (/root/.bmad-loops), not a host resolution"
    ),
    ".claude/hooks/pre-shell.py": (
        "steward's session hook: its loop-home guard is a session_denials trigger whose text names ~/.bmad-loops/ "
        "(docs/governance/guild-roster.json), so moving it is a governance act; steward Story 158.6 moves it to the "
        "resolver and removes this pin"
    ),
}

_WHITESPACE = re.compile(r"\s")


def is_python(path: Path) -> bool:
    """A ``*.py`` file, or an extensionless file whose first line is a ``#!`` naming ``python``."""
    if path.suffix == ".py":
        return True
    if path.suffix:
        return False
    try:
        with path.open("rb") as handle:
            first = handle.readline()
    except OSError:
        return False
    return first.startswith(b"#!") and b"python" in first


def python_lines(text: str) -> list[int]:
    """The lines of each string constant that holds the name with no whitespace, or equals the variable."""
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return []
    lines: list[int] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            value = node.value
            if (NAME in value and not _WHITESPACE.search(value)) or value == VARIABLE:
                lines.append(node.lineno)
    return sorted(lines)


def shell_lines(text: str) -> list[int]:
    """The lines outside a comment that hold the name."""
    return [
        number
        for number, line in enumerate(text.splitlines(), start=1)
        if NAME in line and not line.lstrip().startswith("#")
    ]


def scanned(rel: str) -> bool:
    """Nothing under a ``tests/`` directory is scanned."""
    return "tests" not in rel.split("/")[:-1]


def scan(root: Path, rels: Iterable[str]) -> dict[str, list[int]]:
    """Each scanned file under ``root`` that holds the name, with its lines."""
    hits: dict[str, list[int]] = {}
    for rel in rels:
        if not rel or not scanned(rel):
            continue
        path = root / rel
        if not path.is_file() or path.is_symlink():
            continue
        if is_python(path):
            lines = python_lines(path.read_text(encoding="utf-8", errors="replace"))
        elif rel.startswith("scripts/") and path.suffix == ".sh":
            lines = shell_lines(path.read_text(encoding="utf-8", errors="replace"))
        else:
            continue
        if lines:
            hits[rel] = lines
    return hits


def violations(hits: Mapping[str, list[int]], pins: Mapping[str, str] = PINS) -> list[str]:
    """Each file outside the resolver and the pins that holds the name, then each stale pin."""
    found = [
        f"{rel}:{','.join(str(n) for n in lines)} holds {NAME!r} or {VARIABLE!r}: resolve the root through "
        f"pyforge.core.loop_home ({RESOLVER})"
        for rel, lines in sorted(hits.items())
        if rel != RESOLVER and rel not in pins
    ]
    found += [
        f"{rel}: stale pin, the file no longer holds the name; remove it from PINS (pins only shrink)"
        for rel in sorted(pins)
        if rel not in hits
    ]
    return found


def tracked(root: Path) -> list[str]:
    out = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z"], capture_output=True, text=True, check=True, timeout=120
    ).stdout
    return [rel for rel in out.split("\0") if rel]


# --- the live tree --------------------------------------------------------------------------------------------------


def test_only_the_resolver_and_the_pins_hold_the_loop_home_root():
    problems = violations(scan(REPO_ROOT, tracked(REPO_ROOT)))
    assert not problems, "\n".join(problems)


def test_the_resolver_holds_the_name():
    hits = scan(REPO_ROOT, [RESOLVER])
    assert RESOLVER in hits, f"{RESOLVER} no longer holds {NAME!r} and {VARIABLE!r}"


# --- fires ----------------------------------------------------------------------------------------------------------


def _write(root: Path, rel: str, text: str) -> str:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return rel


def test_fires_on_a_loop_home_path_in_a_station_src_file(tmp_path):
    rel = _write(
        tmp_path,
        "src/shared/packages/pyforge-x/src/pyforge/x/homes.py",
        'from pathlib import Path\nROOT = Path.home() / ".bmad-loops"\n',
    )
    problems = violations(scan(tmp_path, [rel]), pins={})
    assert problems == [problems[0]] and problems[0].startswith(f"{rel}:2 ")


def test_fires_on_the_variable_in_a_script(tmp_path):
    rel = _write(tmp_path, "scripts/homes.py", 'import os\nroot = os.environ.get("BMAD_LOOP_HOME_ROOT")\n')
    problems = violations(scan(tmp_path, [rel]), pins={})
    assert len(problems) == 1 and problems[0].startswith(f"{rel}:2 ")


def test_fires_on_a_stale_pin(tmp_path):
    rel = _write(tmp_path, "scripts/old.sh", "#!/bin/sh\necho no loop homes here\n")
    problems = violations(scan(tmp_path, [rel]), pins={rel: "once held the name"})
    assert problems == [f"{rel}: stale pin, the file no longer holds the name; remove it from PINS (pins only shrink)"]


def test_fires_on_a_loop_home_line_in_a_shell_script(tmp_path):
    rel = _write(tmp_path, "scripts/poll.sh", '#!/bin/sh\n# ~/.bmad-loops in a comment\nls "$HOME/.bmad-loops"\n')
    assert scan(tmp_path, [rel]) == {rel: [3]}


# --- scope ----------------------------------------------------------------------------------------------------------


def test_prose_with_spaces_is_not_flagged(tmp_path):
    rel = _write(
        tmp_path,
        "scripts/help.py",
        '"""Loop homes live under ~/.bmad-loops by default."""\nHELP = "reads every home under ~/.bmad-loops now"\n',
    )
    assert scan(tmp_path, [rel]) == {}


def test_nothing_under_a_tests_directory_is_scanned(tmp_path):
    rel = _write(tmp_path, "src/shared/packages/pyforge-x/tests/unit/test_homes.py", 'ROOT = "~/.bmad-loops"\n')
    assert scan(tmp_path, [rel]) == {}


def test_an_extensionless_python_script_is_scanned_and_another_interpreter_is_not(tmp_path):
    python = _write(tmp_path, "scripts/tool", '#!/usr/bin/env python3\nROOT = "~/.bmad-loops"\n')
    shell = _write(tmp_path, "scripts/other", '#!/bin/bash\nROOT="~/.bmad-loops"\n')
    assert scan(tmp_path, [python, shell]) == {python: [2]}
