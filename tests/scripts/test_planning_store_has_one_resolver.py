"""One resolver holds where the planning store is (marshal Story 139.1, CORE-CAP-16 and CORE-CAP-17).

Where the BMAD v7 program store lives is answered by ``pyforge.core.planning_store`` alone, and the ticket tree's
script is run by ``pyforge.core.ticket_tree`` alone. This guard reds any other Python file under
``src/shared/packages/*/src/``, ``scripts/`` or ``.agents/hooks/`` that holds, in any string constant (a docstring
and each literal piece of an f-string among them), the program's folder name ``program-pyforge``, the initiative
prefix ``initiative-pyforge-`` or the script's relative path ``method/scripts/tickets.py``. A Python file is a
``*.py`` file, or a file with no extension whose first line is a ``#!`` naming ``python``. Nothing under a ``tests/``
directory is scanned.

Two kinds of file may hold a name, each with its reason:

* ``PINS``: a file where the leaf cannot reach (a shell-adjacent script, a seeded script, the session hook). A pin
  whose file no longer holds a name is stale and reds too, so the pins only shrink (the Story 117.6 pattern). There
  is none today.
* ``NAMED_EXEMPTIONS``: the store's conversion script and its verifier, which hold the store's path constants
  themselves because steward Story 164.3 converts the store before any reader exists (that Story's And names them
  exemptions of this guard). Their homes are that Story's to name; an exemption does not go stale while its Story
  has not landed the file.

Stdlib only: it runs in ``-e pyforge-ci``, in the Detectors workflow's scripts-suite step, on every pull request.
"""

from __future__ import annotations

import ast
import subprocess
from collections.abc import Iterable, Mapping
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

RESOLVER = "src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py"
READER = "src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py"
NAMES = ("program-pyforge", "initiative-pyforge-", "method/scripts/tickets.py")
SCAN_ROOTS = ("src/shared/packages/", "scripts/", ".agents/hooks/")

#: The files that hold a name where the leaf cannot reach, each with its reason. Pins only shrink.
PINS: Mapping[str, str] = {}

#: The store conversion of steward Story 164.3 (its script and its verifier, at the homes that Story's spec names) and
#: the fold of steward Stories 164.4 and 164.10 (its script, its check and its guild step), each with its reason.
#: Exempt whether or not the file exists yet.
NAMED_EXEMPTIONS: Mapping[str, str] = {
    "scripts/bmad_v7_convert.py": (
        "steward Story 164.3's conversion script holds the store's path constants itself: it writes the store "
        "before any reader exists, and marshal Story 139.1 depends on that Story, not the other way"
    ),
    "scripts/bmad_v7_verify.py": "steward Story 164.3's verifier, for the same reason as its conversion script",
    "scripts/bmad_v7_fold.py": (
        "steward Story 164.4's fold rewrites the converted store's layout itself (it moves the Spec folders the "
        "resolver's homes are derived from) and its repair rewrites paths into the folded homes"
    ),
    "scripts/bmad_v7_fold_check.py": "steward Story 164.4's fold check, for the same reason as the fold",
    "scripts/bmad_v7_fold_guild.py": "steward Story 164.10's guild step of the fold, for the same reason as the fold",
}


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
    """The line of each string constant that holds one of the names."""
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return []
    return sorted(
        {
            node.lineno
            for node in ast.walk(tree)
            if isinstance(node, ast.Constant)
            and isinstance(node.value, str)
            and any(name in node.value for name in NAMES)
        }
    )


def scanned(rel: str) -> bool:
    """A file under a scan root (a station package's ``src/`` alone), and under no ``tests/`` directory."""
    parts = rel.split("/")
    if "tests" in parts[:-1]:
        return False
    if rel.startswith("src/shared/packages/"):
        return len(parts) > 4 and parts[4] == "src"
    return rel.startswith(SCAN_ROOTS[1:])


def scan(root: Path, rels: Iterable[str]) -> dict[str, list[int]]:
    """Each scanned Python file under ``root`` that holds a name, with its lines."""
    hits: dict[str, list[int]] = {}
    for rel in rels:
        if not rel or not scanned(rel):
            continue
        path = root / rel
        if not path.is_file() or path.is_symlink() or not is_python(path):
            continue
        lines = python_lines(path.read_text(encoding="utf-8", errors="replace"))
        if lines:
            hits[rel] = lines
    return hits


def violations(
    hits: Mapping[str, list[int]],
    pins: Mapping[str, str] = PINS,
    exemptions: Mapping[str, str] = NAMED_EXEMPTIONS,
) -> list[str]:
    """Each file outside the resolver, the reader, the pins and the named exemptions that holds a name, then each
    stale pin."""
    owners = {RESOLVER, READER, *pins, *exemptions}
    found = [
        f"{rel}:{','.join(str(n) for n in lines)} holds {' or '.join(repr(n) for n in NAMES)}: find the store "
        f"through pyforge.core.planning_store ({RESOLVER}) and run its script through pyforge.core.ticket_tree "
        f"({READER})"
        for rel, lines in sorted(hits.items())
        if rel not in owners
    ]
    found += [
        f"{rel}: stale pin, the file no longer holds a name; remove it from PINS (pins only shrink)"
        for rel in sorted(pins)
        if rel not in hits
    ]
    return found


def tracked(root: Path) -> list[str]:
    out = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z"],
        capture_output=True,
        text=True,
        check=True,
        timeout=120,
    ).stdout
    return [rel for rel in out.split("\0") if rel]


# --- the live tree --------------------------------------------------------------------------------------------------


def test_only_the_resolver_the_reader_and_the_named_files_hold_the_store_names():
    problems = violations(scan(REPO_ROOT, tracked(REPO_ROOT)))
    assert not problems, "\n".join(problems)


def test_the_resolver_holds_each_name():
    text = (REPO_ROOT / RESOLVER).read_text(encoding="utf-8")
    tree = ast.parse(text)
    constants = [
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, str)
    ]
    for name in NAMES:
        assert any(name in value for value in constants), (
            f"{RESOLVER} no longer holds {name!r}"
        )


def test_the_named_exemptions_are_scripts_under_scripts():
    for rel in NAMED_EXEMPTIONS:
        assert rel.startswith("scripts/") and rel.endswith(".py") and scanned(rel), rel


# --- fires ----------------------------------------------------------------------------------------------------------


def _write(root: Path, rel: str, text: str) -> str:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return rel


def test_fires_on_the_program_folder_in_a_station_src_file(tmp_path):
    rel = _write(
        tmp_path,
        "src/shared/packages/pyforge-x/src/pyforge/x/store.py",
        'from pathlib import Path\nSTORE = Path("_bmad-output") / "program-pyforge"\n',
    )
    problems = violations(scan(tmp_path, [rel]), pins={}, exemptions={})
    assert len(problems) == 1 and problems[0].startswith(f"{rel}:2 holds ")


def test_fires_on_the_initiative_prefix_in_an_f_string_in_a_script(tmp_path):
    rel = _write(
        tmp_path,
        "scripts/feed.py",
        'def folder(s):\n    return f"tickets/initiative-pyforge-{s}"\n',
    )
    problems = violations(scan(tmp_path, [rel]), pins={}, exemptions={})
    assert len(problems) == 1 and problems[0].startswith(f"{rel}:2 holds ")


def test_fires_on_the_script_path_in_the_session_hook(tmp_path):
    rel = _write(
        tmp_path,
        ".agents/hooks/pre-shell.py",
        'SCRIPT = "_bmad/method/scripts/tickets.py"\n',
    )
    problems = violations(scan(tmp_path, [rel]), pins={}, exemptions={})
    assert len(problems) == 1 and problems[0].startswith(f"{rel}:1 holds ")


def test_fires_on_a_name_in_a_docstring(tmp_path):
    rel = _write(
        tmp_path,
        "scripts/doc.py",
        '"""Reads _bmad-output/program-pyforge/tickets."""\n',
    )
    assert scan(tmp_path, [rel]) == {rel: [1]}


def test_fires_on_an_extensionless_python_script(tmp_path):
    python = _write(
        tmp_path, "scripts/tool", '#!/usr/bin/env python3\nROOT = "program-pyforge"\n'
    )
    shell = _write(tmp_path, "scripts/other", '#!/bin/bash\nROOT="program-pyforge"\n')
    assert scan(tmp_path, [python, shell]) == {python: [2]}


def test_fires_on_a_stale_pin(tmp_path):
    rel = _write(tmp_path, "scripts/old.py", "print('no store here')\n")
    problems = violations(
        scan(tmp_path, [rel]), pins={rel: "once held a name"}, exemptions={}
    )
    assert problems == [
        f"{rel}: stale pin, the file no longer holds a name; remove it from PINS (pins only shrink)"
    ]


def test_a_pinned_file_that_holds_a_name_passes(tmp_path):
    rel = _write(tmp_path, "scripts/seeded.py", 'STORE = "program-pyforge"\n')
    assert (
        violations(scan(tmp_path, [rel]), pins={rel: "a seeded script"}, exemptions={})
        == []
    )


def test_a_named_exemption_passes_and_never_goes_stale(tmp_path):
    rel = _write(tmp_path, "scripts/bmad_v7_convert.py", 'STORE = "program-pyforge"\n')
    assert violations(scan(tmp_path, [rel]), pins={}) == []
    assert violations({}, pins={}) == []


def test_the_resolver_and_the_reader_are_owners(tmp_path):
    rels = [
        _write(tmp_path, rel, 'X = "program-pyforge"\n') for rel in (RESOLVER, READER)
    ]
    assert violations(scan(tmp_path, rels), pins={}, exemptions={}) == []


# --- scope ----------------------------------------------------------------------------------------------------------


def test_nothing_under_a_tests_directory_is_scanned(tmp_path):
    rels = [
        _write(
            tmp_path,
            "src/shared/packages/pyforge-x/tests/unit/test_store.py",
            'X = "program-pyforge"\n',
        ),
        _write(tmp_path, "scripts/tests/test_store.py", 'X = "program-pyforge"\n'),
    ]
    assert scan(tmp_path, rels) == {}


def test_a_package_file_outside_src_and_a_file_outside_the_roots_are_not_scanned(
    tmp_path,
):
    rels = [
        _write(
            tmp_path,
            "src/shared/packages/pyforge-x/build.py",
            'X = "program-pyforge"\n',
        ),
        _write(tmp_path, "src/platform/store.py", 'X = "program-pyforge"\n'),
        _write(tmp_path, ".claude/tools/store.py", 'X = "program-pyforge"\n'),
    ]
    assert scan(tmp_path, rels) == {}


def test_a_comment_is_not_a_string_constant(tmp_path):
    rel = _write(tmp_path, "scripts/note.py", "# the program-pyforge store\nX = 1\n")
    assert scan(tmp_path, [rel]) == {}
