"""A skill is read from ``.agents/skills``, never through a harness's link folder.

``.agents/skills/`` is the one real skill tree. A harness's skill folder (``.claude/skills/``, ``.devin/skills/``)
holds one relative link for each skill and nothing else: ``scripts/skill_lock_check.py`` declares the folders
(``LINKED``) and holds that layout, and this guard takes them from it. git tracks nothing below a link, and ``rglob``,
``os.walk`` and a ``**`` glob do not enter one, so a program that reads a skill by a harness folder finds nothing on a
checkout where the link is absent, and passes.

The guard reads every tracked program (``git grep`` over the tracked files, so no list of them is kept): each station
package, the platform, every script, hook and tool. It reds one that spells a skill path under a harness folder:

* a Python file (``*.py``, or a file with no extension whose first line is a ``#!`` naming ``python``) is read with
  ``ast``: a string constant, the text of an f-string, and what a ``/`` or ``+`` chain, ``Path(...)``,
  ``os.path.join``, ``.joinpath``, a ``"/".join`` or a tuple or list builds from constants. A docstring, a bare string
  and a comment read nothing, so they are not judged; a part held in a name is not read. A Python file that does not
  parse is read by line;
* a shell or JavaScript-family file (``LINE_READ``), and any other file whose first line is a ``#!``, is read by
  line, comments included, since the guard does not parse it.

What it does not read, each by a rule:

* a test, any file under a ``tests/`` folder: a test plants a harness folder to prove a writer or a check;
* a recipe, any file under ``recipes/``: its scripts lay files in the prefix of the package it builds, another tree;
* what an installer writes: a skill folder ``skills-lock.json`` names, and ``_bmad/`` but the scripts
  ``docs/governance/bmad-estate-scripts.toml`` lists. The lock check holds their bytes, and no edit here moves them;
* the lock check itself, which declares the folders and judges the links;
* prose and data (Markdown, YAML, TOML, JSON): a page may say where a harness finds a skill. The path filters of the
  workflows, the initiatives and the marshal policies are held by steward's ``tests/meta/test_skill_path_filters.py``.

One kind of program must spell a harness folder and no rule can tell it from a reader, since both spell the same path:
one that keeps a link, lays it, or names it as a tracked path. Each is in ``PINS`` with its reason. A pin whose file no
longer spells a harness folder is stale and reds too, so the pins only shrink.

Stdlib only: it runs in ``-e pyforge-ci`` with the rest of ``tests/scripts``, on every pull request.
"""

from __future__ import annotations

import ast
import itertools
import json
import re
import subprocess
import sys
import tomllib
from collections.abc import Collection, Iterable, Mapping
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
_SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

import skill_lock_check

#: The folders of links and the real tree, as the lock check declares them.
LINK_FOLDERS: tuple[str, ...] = skill_lock_check.LINKED
REAL_TREE: str = skill_lock_check.CANONICAL
DECLARED_IN = "scripts/skill_lock_check.py"
ESTATE_SCRIPTS = "docs/governance/bmad-estate-scripts.toml"

#: The suffixes of the programs read by line. Python is read with ``ast``.
LINE_READ = frozenset(
    {
        ".sh",
        ".bash",
        ".zsh",
        ".js",
        ".mjs",
        ".cjs",
        ".jsx",
        ".ts",
        ".mts",
        ".cts",
        ".tsx",
        ".astro",
    }
)

#: The programs that keep, lay or name a link, each with its reason. Pins only shrink.
PINS: Mapping[str, str] = {
    "scripts/skill_tree_move.py": (
        "lays the tree: it moves a real entry out of a harness folder to the real tree and writes the link in its "
        "place"
    ),
    "src/shared/packages/pyforge-steward/src/pyforge/steward/skill_tree.py": (
        "keeps the links: it names the folders steward's skill writers write a link in, and its own package reads "
        "them from it alone"
    ),
    "src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/cfe_surface.py": (
        "names the conda-forge-expert skill's two links as tracked paths of its surface, and the folder a commit "
        "older than the links names the skill's files in; it matches path names git gives and opens no file"
    ),
    "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_cfe_commit.py": (
        "marshal's mirror of the testing kit's conda-forge-expert surface: the same two links and the same older "
        "folder, matched against path names git gives"
    ),
    "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/model/kit.py": (
        "names the caveman skill's link, which the kit writes and checks beside the skill's real folder; never a "
        "path below it"
    ),
}

_WRITTEN = re.compile(
    "(?:" + "|".join(re.escape(folder) for folder in LINK_FOLDERS) + r")(?![\w.-])"
)
_PAIRS = frozenset(tuple(folder.split("/")) for folder in LINK_FOLDERS)
#: The calls that join their string arguments into one path, as ``/`` does.
_JOIN_CALLS = frozenset(
    {"Path", "PurePath", "PurePosixPath", "PosixPath", "join", "joinpath"}
)


def _parts(node: ast.AST) -> list[str]:
    """The path parts an expression builds, in order: a constant or an f-string as text, ``a / b``, a join call and a
    tuple or list part by part, ``a + b`` as the two run together, anything else a placeholder."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return [node.value]
    if isinstance(node, ast.JoinedStr):
        return [
            "".join(
                v.value
                if isinstance(v, ast.Constant) and isinstance(v.value, str)
                else "{}"
                for v in node.values
            )
        ]
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
        return [*_parts(node.left), *_parts(node.right)]
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        return ["/".join(_parts(node.left)) + "/".join(_parts(node.right))]
    if isinstance(node, ast.Tuple | ast.List):
        return [part for element in node.elts for part in _parts(element)]
    if isinstance(node, ast.Call):
        func = node.func
        name = (
            func.attr
            if isinstance(func, ast.Attribute)
            else func.id
            if isinstance(func, ast.Name)
            else ""
        )
        if name in _JOIN_CALLS:
            receiver = (
                _parts(func.value)
                if name == "joinpath" and isinstance(func, ast.Attribute)
                else []
            )
            return [*receiver, *(part for arg in node.args for part in _parts(arg))]
    return ["{}"]


def _written(node: ast.AST) -> bool:
    """True for a string constant or an f-string whose text holds the path whole."""
    return isinstance(node, ast.Constant | ast.JoinedStr) and bool(
        _WRITTEN.search(_parts(node)[0])
    )


def _built(node: ast.AST) -> bool:
    """True for an expression that builds the path from parts, none of which holds it whole (such a part is named
    where it stands)."""
    parts = _parts(node)
    pairs = itertools.pairwise(part.strip("/") for part in parts)
    if not _WRITTEN.search("/".join(parts)) and not any(
        pair in _PAIRS for pair in pairs
    ):
        return False
    return not any(_written(inner) for inner in ast.walk(node))


def line_read(text: str) -> list[int]:
    """The lines of ``text`` that hold a skill path under a harness folder, written out."""
    return [
        number
        for number, line in enumerate(text.splitlines(), start=1)
        if _WRITTEN.search(line)
    ]


def python_read(text: str) -> list[int]:
    """The lines of the Python source ``text`` that spell a skill path under a harness folder."""
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return line_read(text)
    prose = {  # a docstring or a bare string: it reads nothing
        id(node.value)
        for node in ast.walk(tree)
        if isinstance(node, ast.Expr)
        and isinstance(node.value, ast.Constant | ast.JoinedStr)
    }
    return sorted(
        {
            node.lineno
            for node in ast.walk(tree)
            if isinstance(node, ast.expr)
            and id(node) not in prose
            and (_written(node) or _built(node))
        }
    )


def _shebang(path: Path) -> bytes:
    try:
        with path.open("rb") as handle:
            first = handle.readline()
    except OSError:
        return b""
    return first if first.startswith(b"#!") else b""


def kind(path: Path) -> str:
    """``python``, ``line`` or, for a file that is no program, the empty string."""
    if path.suffix == ".py":
        return "python"
    first = _shebang(path)
    if b"python" in first and not path.suffix:
        return "python"
    return "line" if first or path.suffix in LINE_READ else ""


def reads(rel: str, locked: Collection[str], estate_scripts: Collection[str]) -> bool:
    """True for a tracked path the guard reads: not a test, a recipe, an installer's file or the lock check."""
    parts = rel.split("/")
    if "tests" in parts[:-1] or parts[0] == "recipes" or rel == DECLARED_IN:
        return False
    if parts[0] == "_bmad":
        return rel in estate_scripts
    return not (rel.startswith(REAL_TREE + "/") and parts[2] in locked)


def scan(
    root: Path,
    rels: Iterable[str],
    locked: Collection[str] = (),
    estate_scripts: Collection[str] = (),
) -> dict[str, list[int]]:
    """Each program among ``rels`` that spells a skill path under a harness folder, with its lines."""
    hits: dict[str, list[int]] = {}
    for rel in rels:
        if not rel or not reads(rel, locked, estate_scripts):
            continue
        path = root / rel
        if path.is_symlink() or not path.is_file():
            continue
        how = kind(path)
        if not how:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        lines = python_read(text) if how == "python" else line_read(text)
        if lines:
            hits[rel] = lines
    return hits


def violations(
    hits: Mapping[str, list[int]], pins: Mapping[str, str] = PINS
) -> list[str]:
    """Each program outside the pins that spells such a path, by line, then each stale pin."""
    found = [
        f"{rel}:{line}: spells a skill path under a harness folder, which holds only links; read the skill from "
        f"{REAL_TREE}"
        for rel, lines in sorted(hits.items())
        if rel not in pins
        for line in lines
    ]
    found += [
        f"{rel}: stale pin, the file no longer spells a harness folder; remove it from PINS (pins only shrink)"
        for rel in sorted(pins)
        if rel not in hits
    ]
    return found


def candidates(root: Path) -> list[str]:
    """Every tracked file whose text holds a harness folder's name (``git grep`` leaves out binary files)."""
    argv = ["git", "-C", str(root), "grep", "-l", "-z", "-I", "-F"]
    for needle in sorted({folder.split("/")[0] for folder in LINK_FOLDERS}):
        argv += ["-e", needle]
    done = subprocess.run(
        argv, capture_output=True, text=True, check=False, timeout=120
    )
    assert done.returncode in (0, 1), done.stderr  # 1: no file holds a name
    return [rel for rel in done.stdout.split("\0") if rel]


def locked_skills(root: Path) -> frozenset[str]:
    """The names of the skills the lock holds: the Skills CLI writes their folders."""
    lock = json.loads((root / skill_lock_check.LOCK).read_text(encoding="utf-8"))
    return frozenset(lock["skills"])


def estate_scripts(root: Path) -> frozenset[str]:
    """The scripts under ``_bmad/`` that the estate writes."""
    listed = tomllib.loads((root / ESTATE_SCRIPTS).read_text(encoding="utf-8"))
    return frozenset(row["path"] for row in listed.get("script", []))


def live_hits() -> dict[str, list[int]]:
    return scan(
        REPO_ROOT,
        candidates(REPO_ROOT),
        locked_skills(REPO_ROOT),
        estate_scripts(REPO_ROOT),
    )


# --- the live tree --------------------------------------------------------------------------------------------------


def test_no_program_reads_a_skill_through_a_harness_folder():
    problems = violations(live_hits())
    assert not problems, "\n".join(
        [
            *problems,
            "a program that keeps, lays or names a link has a pin with its reason (PINS)",
        ]
    )


def test_the_folders_are_the_ones_the_lock_check_holds_links_in():
    assert LINK_FOLDERS and REAL_TREE not in LINK_FOLDERS
    declared = (REPO_ROOT / DECLARED_IN).read_text(encoding="utf-8")
    assert python_read(declared), (
        f"{DECLARED_IN} no longer spells the folders it declares"
    )
    assert not reads(DECLARED_IN, (), ())


def test_the_guard_reads_every_package_the_platform_and_the_scripts():
    """Nothing lists the files: under each folder below, every tracked Python file that is not a test is read from
    the day it is tracked. The lock check, which declares the folders, is the one file left out."""
    tracked = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "ls-files", "-z", "--", "*.py"],
        capture_output=True,
        text=True,
        check=True,
        timeout=120,
    ).stdout.split("\0")
    locked, ours = locked_skills(REPO_ROOT), estate_scripts(REPO_ROOT)
    for folder in (
        "src/shared/packages/",
        "src/platform/",
        "scripts/",
        ".agents/hooks/",
        ".agents/scripts/",
    ):
        programs = [
            rel
            for rel in tracked
            if rel.startswith(folder)
            and "tests" not in rel.split("/")[:-1]
            and rel != DECLARED_IN
        ]
        unread = [rel for rel in programs if not reads(rel, locked, ours)]
        assert programs and not unread, (folder, unread[:5])


# --- fires ----------------------------------------------------------------------------------------------------------


def _write(root: Path, rel: str, text: str) -> str:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return rel


_READER = (
    'from pathlib import Path\n\nSKILLS = Path(".claude") / "skills"\n'
    'FOUND = sorted(SKILLS.glob("*/SKILL.md"))\n'
)


@pytest.mark.parametrize(
    "rel",
    [
        "src/shared/packages/pyforge-atlas/src/pyforge/atlas/reader.py",
        "src/shared/packages/pyforge-core/src/pyforge/core/reader.py",
        "src/shared/packages/pyforge-doctor/src/pyforge/doctor/reader.py",
        "src/shared/packages/pyforge-herald/src/pyforge/herald/reader.py",
        "src/shared/packages/pyforge-marshal/src/pyforge/marshal/reader.py",
        "src/shared/packages/pyforge-mason/src/pyforge/mason/reader.py",
        "src/shared/packages/pyforge-scribe/src/pyforge/scribe/reader.py",
        "src/shared/packages/pyforge-steward/src/pyforge/steward/reader.py",
        "src/shared/packages/pyforge-warden/src/pyforge/warden/reader.py",
        "src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/reader.py",
        "src/shared/packages/pyforge-marshal/scripts/reader.py",
        "src/platform/platformapp/front_door/reader.py",
        "scripts/reader.py",
        ".agents/hooks/reader.py",
        ".agents/scripts/conda-forge-expert/reader.py",
        ".agents/skills/conda-forge-expert/scripts/reader.py",
        "_bmad/scripts/ours.py",
        "docs-site/scripts/reader.py",
    ],
)
def test_a_planted_reader_fires_wherever_the_estate_keeps_a_program(tmp_path, rel):
    _write(tmp_path, rel, _READER)
    hits = scan(
        tmp_path, [rel], locked={"bmad"}, estate_scripts={"_bmad/scripts/ours.py"}
    )
    problems = violations(hits, pins={})
    assert len(problems) == 1 and problems[0].startswith(f"{rel}:3: "), problems


@pytest.mark.parametrize("folder", LINK_FOLDERS)
@pytest.mark.parametrize(
    "line",
    [
        'P = "{folder}"',
        'P = "{folder}/x/SKILL.md"',
        'P = f"{folder}/{{name}}/SKILL.md"',
        'P = Path("{head}") / "{tail}"',
        'P = root / "{head}" / "{tail}" / name',
        'P = Path("{head}").joinpath("{tail}", "x")',
        'P = root.joinpath("{head}").joinpath("{tail}")',
        'P = os.path.join("{head}", "{tail}")',
        'P = "{head}" + "/{tail}/x"',
        'P = "/".join(("{head}", "{tail}", name))',
        'P = ("{head}", "{tail}", "x")',
        'P = ["{head}", "{tail}"]',
    ],
)
def test_fires_on_each_way_to_spell_the_path(folder, line):
    head, tail = folder.split("/")
    planted = line.format(folder=folder, head=head, tail=tail)
    assert python_read(f"import os\n\n{planted}\n") == [3], planted


@pytest.mark.parametrize(
    "text",
    [
        'P = ".agents/skills/x"\n',
        'P = root / ".agents" / "skills" / name\n',
        'P = Path(".claude") / "settings.json"\n',
        'P = Path(".claude").joinpath("hooks")\nQ = Path(".agents").joinpath("skills")\n',
        'A = ".claude"\nB = ", ".join(["a", "skills"])\nC = "skills"\n',
        'P = ".claude/skills-lock.json"\n',
        '"""Reads .claude/skills/x through a link."""\n\n\ndef f():\n    """.devin/skills/x."""\n',
        "x = 1  # .claude/skills/x\n",
    ],
)
def test_the_real_tree_another_harness_file_and_prose_are_not_named(text):
    assert python_read(text) == []


def test_a_python_file_that_does_not_parse_is_read_by_line(tmp_path):
    rel = _write(
        tmp_path, "scripts/broken.py", 'def f(:\n    return ".claude/skills"\n'
    )
    assert scan(tmp_path, [rel]) == {rel: [2]}


@pytest.mark.parametrize(
    ("rel", "text"),
    [
        ("scripts/reader.sh", "#!/usr/bin/env bash\nls .claude/skills/*/SKILL.md\n"),
        ("scripts/reader", "#!/bin/sh\nls .devin/skills/*/SKILL.md\n"),
        (
            "docs-site/scripts/reader.mjs",
            '// the catalog\nconst root = ".claude/skills";\n',
        ),
        (
            "docs-site/src/pages/skills.astro",
            "---\nconst root = '.claude/skills';\n---\n",
        ),
        ("scripts/reader.tmpl", "#!/bin/sh\nls .claude/skills/*/SKILL.md\n"),
        ("scripts/reader", '#!/usr/bin/env python3\nROOT = ".claude/skills"\n'),
    ],
)
def test_a_shell_a_javascript_and_a_shebang_program_fire(tmp_path, rel, text):
    _write(tmp_path, rel, text)
    assert scan(tmp_path, [rel]) == {rel: [2]}


# --- the rules for what is not read ---------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "rel",
    [
        "tests/scripts/test_reader.py",
        "src/shared/packages/pyforge-steward/tests/unit/test_reader.py",
        "src/platform/tests/test_reader.py",
        ".agents/skills/conda-forge-expert/tests/meta/test_reader.py",
        "recipes/bmad-method-skills/bmad_method_skills_install.py",
        ".agents/skills/bmad/scripts/config_utils.py",
        "_bmad/scripts/config_utils.py",
        "_bmad/skf/scripts/rebuild.py",
        "docs/reference/skills.md",
        ".github/workflows/reader.yml",
        "pixi.toml",
    ],
)
def test_a_test_a_recipe_an_installers_file_and_prose_are_not_read(tmp_path, rel):
    _write(tmp_path, rel, _READER)
    assert (
        scan(tmp_path, [rel], locked={"bmad"}, estate_scripts={"_bmad/scripts/ours.py"})
        == {}
    )


def test_a_skill_the_lock_does_not_hold_is_the_estates_and_is_read(tmp_path):
    rel = _write(tmp_path, ".agents/skills/bmad-agent-x/scripts/reader.py", _READER)
    assert scan(tmp_path, [rel], locked={"bmad"}) == {rel: [3]}


def test_a_link_is_not_read(tmp_path):
    _write(tmp_path, "scripts/reader.py", _READER)
    (tmp_path / "scripts" / "link.py").symlink_to("reader.py")
    assert scan(tmp_path, ["scripts/link.py"]) == {}


# --- pins -----------------------------------------------------------------------------------------------------------


def test_a_pinned_file_passes_and_a_stale_pin_reds(tmp_path):
    rel = _write(tmp_path, "scripts/keeps_links.py", _READER)
    pins = {rel: "keeps the links", "scripts/gone.py": "kept them once"}
    problems = violations(scan(tmp_path, [rel]), pins=pins)
    assert len(problems) == 1 and problems[0].startswith(
        "scripts/gone.py: stale pin"
    ), problems


def test_every_pin_carries_its_reason():
    assert all(reason.strip() for reason in PINS.values())
    assert DECLARED_IN not in PINS


# --- the tracked files ----------------------------------------------------------------------------------------------


def test_the_files_come_from_git_so_an_untracked_file_is_not_read(tmp_path):
    def git(*args: str) -> None:
        subprocess.run(
            ["git", "-C", str(tmp_path), *args], check=True, capture_output=True
        )

    git("init", "-q")
    tracked = _write(tmp_path, "scripts/tracked.py", _READER)
    _write(tmp_path, "scripts/clean.py", "X = 1\n")
    git("add", "-A")
    _write(tmp_path, "scripts/untracked.py", _READER)
    assert candidates(tmp_path) == [tracked]
    assert scan(tmp_path, candidates(tmp_path)) == {tracked: [3]}
