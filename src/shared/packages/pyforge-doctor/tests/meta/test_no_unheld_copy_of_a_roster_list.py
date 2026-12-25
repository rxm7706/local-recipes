"""Doctor Stories 89.1 and 89.5 (GLDCHR-CAP-3): a hand-typed copy of a list ``docs/governance/guild-roster.json``
fixes is a finding. Two scans, one for Python and one for code and configuration that is not.

The first scan reads every tracked ``*.py`` file, tests included, for a literal that holds exactly the names of one roster
list, in any order, each name bare or as ``pyforge-<name>``: a tuple, a list, a set (so ``frozenset({...})`` too), the
keys of a dict, or one string whose words are the names (``"a b c"``, ``"a,b,c"``, ``"a|b|c"``). The lists are the
roster's own top-level lists of two or more strings, so a list added there is scanned for with no edit here.

``KEPT`` names the copies that stay, by file and list. The two are compared both ways, which is what holds a kept copy
to the roster: a copy that gains, loses or renames a name no longer holds the list's names, so its row fails, and so do
the rows of a list whose names the roster changes.

A string's words are its runs of letters, digits, ``_`` and ``-``. A pattern is therefore read when the names are all
of its runs, as in ``(a|b|c)/`` or ``^(?:a|b|c)$``, and is not read when it holds one more: an escape (``\\d``,
``\\b``, ``\\s``), a group name, a flag letter, a word such as ``pyforge-``, or a hyphen standing alone
(``-(a|b|c)``).

Not read by the first scan: a literal with a name missing or one more beside the list's, a list joined with ``+``,
``dict(name=...)`` keywords, a list of pairs and the members of a class.

The second scan reads the tracked files under ``TEXT_FOLDERS``, eight folders that hold most of the guild's own code
and configuration, whose names match ``TEXT_FILES``: YAML, TOML, JSON, JavaScript and TypeScript, shell, templates and
Containerfiles. It takes a file's words in order, comments included, and reports each unbroken run of station names,
bare or as ``pyforge-<name>``, that holds exactly the names of the roster's ``stations`` list, in any order.
Punctuation, quotes, brackets, line ends and a YAML ``-`` are not words, so a block list, a flow list, a JSON array
and a shell ``for`` loop read alike.

A copy that stays has a row in ``TEXT_KEPT``: the word before it and the word after it. The row holds while the run
between those two words is the roster's stations, each once. A station the roster gains or drops fails every row. A name
put beside the copy fails its row, unless the neighbouring word is typed there first or, in the chart's ``values.yaml``,
the name stands below the comment after the list. An edit of a neighbouring word, a comment's included, fails it too.

It leaves out the files in ``LEFT_OUT``, lock files, documents and Python by their suffix, and symbolic links. It
does not read:

- a file outside ``TEXT_FOLDERS``: the root of the repository, ``recipes/``, the harness folders such as
  ``.claude/``, ``_bmad-output/`` and ``archive/`` (records), and ``presentations/`` (live deck sources and builds);
- a run that another word breaks: a key per item (``- name: ...``), a value beside each key, a comment between two
  items, the folders of a path, an option before each name (``--cli ...``);
- a run with a name missing, or a name in another case;
- the roster's other lists, which the first scan reads in Python alone;
- a file whose name matches no ``TEXT_FILES`` pattern: Markdown, ``.txt``, an ignore file, ``.ini``, ``.cfg``,
  ``.sql``, ``.css``, a script with no suffix.

A list that holds the eight and more is reported where the other names stand before or after the eight; one that
stands between two stations breaks the run. Two whole lists with no other word between them count as one.
``docs/governance/estate-skills.toml`` also names each station in its ``personas``, which the scan does not count.
"""

from __future__ import annotations

import ast
import json
import re
import tomllib
from collections import Counter, defaultdict
from collections.abc import Callable, Hashable, Iterator, Mapping
from fnmatch import fnmatchcase
from itertools import groupby
from pathlib import Path

import pytest
import yaml

from pyforge.doctor.cli_bridge import run_git

pytestmark = pytest.mark.live_tree

_PKG = "src/shared/packages"

#: file -> roster list -> the number of copies it keeps.
KEPT: dict[str, dict[str, int]] = {
    # The one recorded copy, for station code that must not read a file to name its siblings.
    f"{_PKG}/pyforge-core/src/pyforge/core/roster.py": {"stations": 1},
    # django-pyforge declares no dependency on pyforge-core, and the mcp-host image copies its source without core's.
    f"{_PKG}/django-pyforge/src/django_pyforge/events/constants.py": {"stations": 1},
    # What Doctor's chain sources read when the roster itself cannot be read.
    f"{_PKG}/pyforge-doctor/src/pyforge/doctor/sources/chain.py": {
        "guild_dreams": 1,
        "spec_statuses_ready_or_beyond": 1,
    },
    # The tools that moved the planning store from BMAD v6 to v7, and the check of that move.
    "scripts/bmad_v7_convert.py": {"stations": 1},
    "scripts/bmad_v7_fold.py": {"stations": 2},
    "scripts/bmad_v7_verify.py": {"stations": 1},
    # Tests: an expected value the test states for itself, or a roster written into a made-up tree.
    "src/platform/tests/test_station_portal_shells.py": {"stations": 1},
    f"{_PKG}/pyforge-core/tests/unit/test_dispatch.py": {"stations": 1},
    f"{_PKG}/pyforge-doctor/tests/meta/test_coverage_gate_stays_outside_every_station.py": {"stations": 1},
    f"{_PKG}/pyforge-doctor/tests/meta/test_flag_gate_stays_outside_every_station.py": {"stations": 1},
    f"{_PKG}/pyforge-doctor/tests/unit/test_live_sources_one_chain.py": {"fold_exemptions": 1},
    f"{_PKG}/pyforge-doctor/tests/unit/test_sources_chain.py": {
        "dream_statuses": 1,
        "dream_types": 1,
        "stations": 1,
    },
    f"{_PKG}/pyforge-doctor/tests/unit/test_sources_chain_dream_chain.py": {
        "dream_statuses": 1,
        "dream_types": 1,
        "stations": 1,
    },
    f"{_PKG}/pyforge-doctor/tests/unit/test_sources_chain_dreams_hygiene.py": {
        "dream_statuses": 2,
        "dream_types": 2,
        "spec_statuses_ready_or_beyond": 1,
        "stations": 2,
    },
    f"{_PKG}/pyforge-doctor/tests/unit/test_sources_factory.py": {"dream_statuses": 1, "dream_types": 1},
    f"{_PKG}/pyforge-doctor/tests/unit/test_sources_one_chain.py": {"stations": 1},
    f"{_PKG}/pyforge-doctor/tests/unit/test_sources_status_body_consistency.py": {
        "spec_statuses_ended_acts": 1,
        "spec_statuses_terminal": 1,
    },
    f"{_PKG}/pyforge-doctor/tests/unit/test_sources_status_body_promissory.py": {
        "spec_statuses_ended_acts": 1,
        "spec_statuses_terminal": 1,
    },
    f"{_PKG}/pyforge-herald/tests/meta/pages_astro.py": {"stations": 1},
    f"{_PKG}/pyforge-herald/tests/unit/test_dossier_structure.py": {"stations": 1},
    f"{_PKG}/pyforge-herald/tests/unit/test_status_pages_flag_states.py": {"stations": 1},
    f"{_PKG}/pyforge-marshal/tests/meta/test_tea_architecture_generator.py": {"stations": 1},
    f"{_PKG}/pyforge-marshal/tests/unit/test_dispatch_fleet.py": {"stations": 1},
    f"{_PKG}/pyforge-marshal/tests/unit/test_dispatch_retry.py": {"stations": 1},
    f"{_PKG}/pyforge-scribe/tests/meta/test_instruction_surface_parity.py": {"stations": 1},
    f"{_PKG}/pyforge-steward/tests/meta/test_adoption_register.py": {"stations": 1},
    f"{_PKG}/pyforge-steward/tests/meta/test_five_tier_check.py": {"stations": 1},
    f"{_PKG}/pyforge-steward/tests/meta/test_guild_covers_name_enforcing_work.py": {"stations": 1},
    f"{_PKG}/pyforge-steward/tests/meta/test_station_tests_trigger_map.py": {"stations": 1},
    f"{_PKG}/pyforge-steward/tests/meta/test_steward_persona.py": {"stations": 1},
    f"{_PKG}/pyforge-steward/tests/unit/test_bmad_v7_fold_guild.py": {"guild_dreams": 1},
    f"{_PKG}/pyforge-steward/tests/unit/test_preflight_selection.py": {"stations": 1},
    "tests/packaging/test_containerfile_gates_present.py": {"stations": 1},
    "tests/packaging/test_dependency_completeness.py": {"stations": 1},
    "tests/scripts/test_bmad_cross_walk_is_declared.py": {"dream_statuses": 1},
    "tests/scripts/test_flag_inventory.py": {"spec_statuses_ended_acts": 1},
    "tests/scripts/test_flag_rule.py": {"flag_exemptions": 1},
    "tests/scripts/test_spec_ladder_is_declared.py": {"spec_statuses": 1, "spec_statuses_ended_acts": 1},
    "tests/scripts/test_v6_planning_path_check.py": {"stations": 1},
}

#: Where the second scan reads. Steward's trigger map declares the same folders for this module
#: (``ROOT_HANDOFF_INPUTS``), and the workflow names them, so a change to a file the scan reads starts Doctor's live
#: suite.
TEXT_FOLDERS = (".agents/", ".github/", "_bmad/", "docs/", "docs-site/", "scripts/", "src/", "tests/")

#: What the second scan reads there, by file name: code and configuration that is not Python.
TEXT_FILES = (
    "*.yaml",
    "*.yml",
    "*.toml",
    "*.json",
    # JavaScript and TypeScript, JSX among them
    "*.js",
    "*.jsx",
    "*.mjs",
    "*.cjs",
    "*.ts",
    "*.tsx",
    "*.mts",
    # shell
    "*.sh",
    "*.bash",
    "*.bat",
    "*.ps1",
    # templates
    "*.j2",
    "*.tpl",
    "*.tmpl",
    "*.template",
    "*.html",
    "*.astro",
    # Containerfiles
    "*Containerfile*",
    "*Dockerfile*",
)

#: Files the second scan leaves out by name.
LEFT_OUT = (
    # The roster: it declares the list.
    "docs/governance/guild-roster.json",
    # Written by scripts/fr_baseline.py, which keys its maps by station.
    "docs/governance/fr-baseline.json",
)

#: A lock file, which a tool writes: ``package-lock.json``, ``skills-lock.json``, ``pnpm-lock.yaml``.
_LOCK_FILE = re.compile(r"[-.]lock\.(?:json|toml|ya?ml)$")

_WORD = re.compile(r"[\w-]*\w[\w-]*")

#: file -> (the word before a copy, the word after it) -> the number of such copies it keeps, outside Python; the
#: second scan's ``KEPT``.
TEXT_KEPT: dict[str, dict[tuple[str, str], int]] = {
    # The `changes` step's shell loop. That job checks out `.github/` alone, so the step does not read the roster;
    # a wider checkout would give it the file, which nobody has tried (DW-doctor-89-5-1).
    ".github/workflows/pyforge-station-tests.yml": {("in", "do"): 1},
    # The estate's declared list of station skill folders. TOML is data and reads no other file.
    "docs/governance/estate-skills.toml": {("stations", "The"): 1},
    # The general worker's `-Q` queues. A mount could give the compose command the roster; the command is not
    # rewritten to read it.
    "src/platform/compose/compose.yml": {("default", "environment"): 1},
    # The tokens a consumer may name, checked at render time. A Helm template reads no file outside its chart.
    "src/platform/deploy/charts/platform/templates/consume-events-deployment.yaml": {("list", "uniq"): 1},
    # The worker's queues as static Helm values. src/platform/tests/test_celery_hardening_and_builds_pool.py also
    # holds them to WORKER_QUEUES.
    "src/platform/deploy/charts/platform/values.yaml": {("default", "Drain"): 1},
    # The station menu, in the order it shows them. The code runs in a browser, which has no roster file to read.
    f"{_PKG}/pyforge-herald/web/src/components/Sidebar.jsx": {("STATIONS", "export"): 1},
    # A test fixture: the retired coverage-gates.yml, which test_preflight_selection.py reads. It never runs.
    f"{_PKG}/pyforge-steward/tests/fixtures/workflows/coverage-gates-matrix.yml": {("in", "do"): 1},
}


def _repo_root() -> Path:
    """Computed per call, never at import: the package half imports this module too (steward Story 117.4)."""
    return Path(__file__).resolve().parents[6]


def roster_lists() -> dict[str, frozenset[str]]:
    roster = json.loads((_repo_root() / "docs" / "governance" / "guild-roster.json").read_text(encoding="utf-8"))
    return {
        key: frozenset(value)
        for key, value in roster.items()
        if not key.startswith("$")
        and isinstance(value, list)
        and len(value) > 1
        and all(isinstance(item, str) for item in value)
    }


def _names(node: ast.AST) -> frozenset[str]:
    """The names a literal holds; empty for anything else."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return frozenset(re.findall(r"[\w-]+", node.value))
    if isinstance(node, ast.Dict):
        items: list[ast.expr | None] = list(node.keys)
    elif isinstance(node, ast.Tuple | ast.List | ast.Set):
        items = list(node.elts)
    else:
        return frozenset()
    names = [item.value for item in items if isinstance(item, ast.Constant) and isinstance(item.value, str)]
    return frozenset(names) if len(names) == len(items) else frozenset()


def copies(text: str, lists: Mapping[str, frozenset[str]]) -> Iterator[tuple[int, str]]:
    """The line and the roster list of each copy in one file's source."""
    possible = {key: names for key, names in lists.items() if all(name in text for name in names)}
    if not possible:
        return
    for node in ast.walk(ast.parse(text)):
        if names := _names(node):
            bare = frozenset(name.removeprefix("pyforge-") for name in names)
            yield from ((node.lineno, key) for key, listed in possible.items() if listed in (names, bare))


def _runs(text: str, names: frozenset[str]) -> Iterator[list[re.Match[str]]]:
    """Each unbroken run of words of ``text``, bare or ``pyforge-``, that holds exactly ``names``."""
    for listed, words in groupby(_WORD.finditer(text), key=lambda word: word[0].removeprefix("pyforge-") in names):
        if listed:
            run = list(words)
            if {word[0].removeprefix("pyforge-") for word in run} == names:
                yield run


def text_copies(text: str, lists: Mapping[str, frozenset[str]]) -> Iterator[tuple[int, tuple[str, ...]]]:
    """The line of each copy of the station list in the words of one file that is not Python, with the word before it
    and the word after it (``""`` where the file has none). A run that types a station twice carries a third mark, so
    no ``TEXT_KEPT`` row is that copy."""
    names = lists["stations"]
    if not all(name in text for name in names):
        return
    for run in _runs(text, names):
        before = _WORD.findall(text, 0, run[0].start())
        after = _WORD.search(text, run[-1].end())
        copy = (before[-1] if before else "", after[0] if after else "")
        if len(run) != len(names):
            copy = (*copy, "a station typed twice")
        yield text.count("\n", 0, run[0].start()) + 1, copy


def _is_read(path: str) -> bool:
    name = path.rsplit("/", 1)[-1]
    return (
        path.startswith(TEXT_FOLDERS)
        and any(fnmatchcase(name, pattern) for pattern in TEXT_FILES)
        and not name.endswith((".md", ".py"))  # a ``*Containerfile*`` name can be a document or Python
        and path not in LEFT_OUT
        and not _LOCK_FILE.search(name)
    )


def text_sources(root: Path) -> dict[str, str]:
    """The tracked files of ``root`` the second scan reads. It follows no link: the file a link points to is read at
    its own path, where that path is tracked and read."""
    tracked = run_git(root, ["ls-files", "-z"]).split("\0")
    return {
        path: (root / path).read_text(encoding="utf-8", errors="replace")
        for path in tracked
        if _is_read(path) and (root / path).is_file() and not (root / path).is_symlink()
    }


def _named(copy: str | tuple[str, ...]) -> str:
    """How a finding names a copy: the roster list, or the station list and the words beside this copy of it."""
    if isinstance(copy, str):
        return f"`{copy}`"
    before, after, *marks = copy
    return " with ".join([f"`stations` between {before!r} and {after!r}", *marks])


def problems(
    sources: Mapping[str, str],
    kept: Mapping[str, Mapping[str, int]] | Mapping[str, Mapping[tuple[str, str], int]],
    reader: Callable[[str, Mapping[str, frozenset[str]]], Iterator[tuple[int, Hashable]]] = copies,
    lists: Mapping[str, frozenset[str]] | None = None,
) -> list[str]:
    lists = lists or roster_lists()
    if reader is copies:
        table, fix = "KEPT", "import pyforge.core.roster, or read docs/governance/guild-roster.json"
    else:
        table, fix = "TEXT_KEPT", "read docs/governance/guild-roster.json, or give it a TEXT_KEPT row that says why"
    found: defaultdict[tuple[str, str], list[int]] = defaultdict(list)
    for path, text in sources.items():
        for line, key in reader(text, lists):
            found[path, key].append(line)
    rows = Counter({(path, key): count for path, keys in kept.items() for key, count in keys.items()})
    out = []
    for path, key in sorted(found.keys() | rows.keys()):
        lines = found.get((path, key), [])
        if len(lines) > rows[path, key]:
            out.append(
                f"{path}:{','.join(map(str, lines))}: a hand-typed copy of the roster's {_named(key)} "
                f"({rows[path, key]} kept): {fix}"
            )
        elif len(lines) < rows[path, key]:
            out.append(
                f"{path}: {table} names {rows[path, key]} of the roster's {_named(key)} and the file holds {len(lines)}: "
                "bring the copy to the roster, or drop the row"
            )
    return out


def test_every_copy_of_a_roster_list_in_tracked_python_is_a_kept_one() -> None:
    root = _repo_root()
    tracked = run_git(root, ["ls-files", "-z", "--", "*.py"]).split("\0")
    sources = {path: (root / path).read_text(encoding="utf-8") for path in tracked if (root / path).is_file()}
    found = problems(sources, KEPT)
    assert not found, "\n" + "\n".join(found)


_READ: dict[str, Callable[[list[str]], str]] = {
    "tuple": lambda names: repr(tuple(names)),
    "list": lambda names: repr(names),
    "set": lambda names: repr(set(names)),
    "frozenset": lambda names: repr(frozenset(names)),
    "dict keys": lambda names: repr(dict.fromkeys(names, 1)),
    "words split at run time": lambda names: repr(" ".join(names)) + ".split()",
    "commas split at run time": lambda names: repr(", ".join(names)) + ".split(',')",
    "regex alternation": lambda names: repr("|".join(names)),
    "pattern, a group before a slash": lambda names: repr(f"({'|'.join(names)})/"),
    "pattern, a group between anchors": lambda names: repr(f"^(?:{'|'.join(names)})$"),
    "package names": lambda names: repr(tuple(f"pyforge-{name}" for name in names)),
    "the whole list, then more": lambda names: repr(tuple(names)) + " + ('core',)",
}
_NOT_READ: dict[str, Callable[[list[str]], str]] = {
    "a name missing": lambda names: repr(tuple(names[1:])),
    "one name more": lambda names: repr((*names, "core")),
    "two halves joined": lambda names: f"{tuple(names[:4])!r} + {tuple(names[4:])!r}",
    "dict keywords": lambda names: f"dict({', '.join(f'{name}=1' for name in names)})",
    "pairs": lambda names: repr([(name, 1) for name in names]),
    "pattern, a hyphen standing alone": lambda names: repr(f"-({'|'.join(names)})"),
    "pattern, a word boundary": lambda names: repr(rf"\b(?:{'|'.join(names)})\b"),
    "pattern, a named group": lambda names: repr(f"(?P<station>{'|'.join(names)})"),
    "pattern, a word before the group": lambda names: repr(f"dispatch/pyforge-({'|'.join(names)})/"),
    "pattern, workspace.py's branch form": lambda names: repr(rf"-({'|'.join(names)})-(\d+)-(\d+)"),
    "class members": lambda names: "class S:\n" + "\n".join(f"    {name.upper()} = {name!r}" for name in names),
}


@pytest.mark.parametrize("shape", [*_READ, *_NOT_READ])
def test_which_shapes_of_copy_the_scan_reads(shape: str) -> None:
    source = (_READ | _NOT_READ)[shape](sorted(roster_lists()["stations"], reverse=True))
    assert len(problems({"new.py": source}, {})) == (shape in _READ), source


def test_a_kept_copy_that_changes_fails() -> None:
    for key, listed in roster_lists().items():
        names = sorted(listed)
        kept = {"kept.py": {key: 1}}
        assert problems({"kept.py": repr(names)}, kept) == []
        (found,) = problems({"kept.py": repr([*names[1:], "renamed"])}, kept)
        assert found.startswith(f"kept.py: KEPT names 1 of the roster's `{key}`")


def test_every_copy_of_the_station_list_outside_python_is_a_kept_one() -> None:
    found = problems(text_sources(_repo_root()), TEXT_KEPT, text_copies)
    assert not found, "\n" + "\n".join(found)


def test_the_workflow_starts_doctors_live_suite_for_each_folder_the_text_scan_reads() -> None:
    """A copy added under ``TEXT_FOLDERS`` is judged before its merge only when the change starts this suite, so
    ``pyforge-station-tests.yml`` names each folder in ``doctor_live_paths`` and in both ``paths`` lists, with ``*.py``
    for a Python file at the root. That a named path fires its job is steward's trigger-map test."""
    workflow = (_repo_root() / ".github" / "workflows" / "pyforge-station-tests.yml").read_text(encoding="utf-8")
    array = re.search(r"^ *doctor_live_paths=\(\n(.*?)^ *\)$", workflow, re.M | re.S)
    folders = {folder.rstrip("/") for folder in TEXT_FOLDERS}
    assert not folders - set(array[1].split()), sorted(folders - set(array[1].split()))
    triggers = yaml.safe_load(workflow)[True]  # YAML reads the key `on` as true
    for event in ("pull_request", "push"):
        missing = ({f"{folder}/**" for folder in folders} | {"*.py"}) - set(triggers[event]["paths"])
        assert not missing, (event, sorted(missing))


_TEXT_READ: dict[str, Callable[[list[str]], str]] = {
    "YAML block list": lambda names: "stations:\n" + "".join(f"  - {name}\n" for name in names),
    "YAML flow list": lambda names: f"stations: [{', '.join(names)}]\n",
    "JavaScript array": lambda names: "const STATIONS = [\n" + "".join(f"  '{name}',\n" for name in names) + "];\n",
    "shell loop": lambda names: f'for s in {" ".join(names)}; do\n  echo "$s"\ndone\n',
    "JSON array": lambda names: json.dumps({"stations": names}),
    "TOML array of package names": lambda names: (
        "stations = [\n" + "".join(f'  "pyforge-{name}",\n' for name in names) + "]\n"
    ),
    "a comment": lambda names: f"# stations: {', '.join(names)}\n",
    "one command-line value": lambda names: f"celery worker -Q default,{','.join(names)}\n",
    "the whole list, then more": lambda names: f"[{', '.join([*names, 'core'])}]\n",
    "two whole lists, nothing between": lambda names: " ".join([*names, *names]) + "\n",
}
_TEXT_NOT_READ: dict[str, Callable[[list[str]], str]] = {
    "a name missing": lambda names: f"[{', '.join(names[1:])}]\n",
    "a key per item": lambda names: "".join(f"- name: {name}\n" for name in names),
    "a value per key": lambda names: json.dumps(dict.fromkeys(names, 1)),
    "a comment between two items": lambda names: (
        "".join(f"- {name}\n" for name in names[:4]) + "# more\n" + "".join(f"- {name}\n" for name in names[4:])
    ),
    "a path per item": lambda names: "".join(f"- packages/pyforge-{name}\n" for name in names),
    "upper case": lambda names: f"[{', '.join(name.upper() for name in names)}]\n",
    "an option before each name": lambda names: " ".join(f"--cli {name}" for name in names) + "\n",
    "another roster list": lambda _: f"[{', '.join(sorted(roster_lists()['guild_dreams']))}]\n",
}


@pytest.mark.parametrize("shape", [*_TEXT_READ, *_TEXT_NOT_READ])
def test_which_shapes_of_copy_the_text_scan_reads(shape: str) -> None:
    source = (_TEXT_READ | _TEXT_NOT_READ)[shape](sorted(roster_lists()["stations"], reverse=True))
    assert len(list(text_copies(source, roster_lists()))) == (shape in _TEXT_READ), source


def test_the_text_scan_reads_code_and_configuration_in_its_folders_alone(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    for var in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
        monkeypatch.delenv(var, raising=False)
    names = sorted(roster_lists()["stations"])
    # One file in each folder the scan reads, with the line the copy starts on.
    planted = {
        ".agents/planted.json": (_TEXT_READ["JSON array"](names), 1),
        ".github/workflows/ci.yml": (_TEXT_READ["shell loop"](names), 1),
        "_bmad/planted.toml": (_TEXT_READ["TOML array of package names"](names), 2),
        "docs/stations.yaml": (_TEXT_READ["YAML block list"](names), 2),
        "docs-site/menu.ts": (_TEXT_READ["JavaScript array"](names), 2),
        "scripts/run.sh": (_TEXT_READ["shell loop"](names), 1),
        "src/web/Sidebar.jsx": (_TEXT_READ["JavaScript array"](names), 2),
        "tests/images/Containerfile": (f'ARG STATIONS="{" ".join(names)}"\n', 1),
    }
    unread = (
        # Outside the folders: the root of the repository, recipes, records, deck sources and a harness folder.
        "values.yaml",
        "Containerfile",
        "recipes/zz/recipe.yaml",
        "_bmad-output/policy.toml",
        "archive/old.yaml",
        "presentations/deck/facts.yaml",
        ".claude/planted.json",
        "tools/run.sh",
        # In a folder the scan reads: not code or configuration by its name.
        "docs/stations.md",
        "docs/notes.txt",
        "src/.dockerignore",
        "src/app.ini",
        "src/setup.cfg",
        "src/db/seed.sql",
        "src/web/site.css",
        "scripts/bin/run",
        "src/images/Containerfile.md",
        # Left out by name, and a lock file.
        "docs/governance/guild-roster.json",
        "docs/governance/fr-baseline.json",
        "src/web/package-lock.json",
    )
    for path, source in {**{path: source for path, (source, _) in planted.items()}, **dict.fromkeys(unread)}.items():
        (tmp_path / path).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / path).write_text(source or _TEXT_READ["JSON array"](names), encoding="utf-8")
    (tmp_path / "src" / "link.yaml").symlink_to("web/Sidebar.jsx")
    (tmp_path / "src" / "untracked.yaml").write_text(_TEXT_READ["YAML flow list"](names), encoding="utf-8")
    run_git(tmp_path, ["init", "-q"])
    run_git(tmp_path, ["add", "-f", "--", *planted, *unread, "src/link.yaml"])

    found = problems(text_sources(tmp_path), {}, text_copies)

    named = sorted(message.split(": ")[0] for message in found)
    assert named == sorted(f"{path}:{line}" for path, (_, line) in planted.items())


@pytest.mark.parametrize("path", sorted(TEXT_KEPT))
def test_a_kept_copy_outside_python_is_held_to_the_roster(path: str) -> None:
    stations = roster_lists()["stations"]
    text = (_repo_root() / path).read_text(encoding="utf-8")
    kept = {path: TEXT_KEPT[path]}
    assert problems({path: text}, kept, text_copies) == []

    (run,) = _runs(text, stations)
    shorter = text[: run[0].start()] + text[run[0].end() :]
    (found,) = problems({path: shorter}, kept, text_copies)
    assert found.startswith(f"{path}: TEXT_KEPT names 1 of the roster's `stations` between "), found
    assert "and the file holds 0" in found

    (found,) = problems({path: text}, kept, text_copies, {"stations": stations | {"ninth"}})
    assert found.startswith(f"{path}: TEXT_KEPT names 1 of the roster's `stations` between "), found
    assert "and the file holds 0" in found


#: What must turn a kept copy's row red at the copy's two ends, and among its words.
_END_CHANGES = (
    "a name before",
    "a name after",
    "a station typed twice",
    "the roster drops the first station",
    "the roster drops the last station",
)


@pytest.mark.parametrize("change", _END_CHANGES)
@pytest.mark.parametrize("path", sorted(TEXT_KEPT))
def test_a_kept_copy_outside_python_is_held_at_both_ends(path: str, change: str) -> None:
    stations = roster_lists()["stations"]
    text = (_repo_root() / path).read_text(encoding="utf-8")
    (run,) = _runs(text, stations)
    start, end = run[0].start(), run[-1].end()
    first, last = (word[0].removeprefix("pyforge-") for word in (run[0], run[-1]))
    changed, listed = {
        "a name before": (f"{text[:start]}ninth {text[start:]}", stations),
        "a name after": (f"{text[:end]} ninth{text[end:]}", stations),
        "a station typed twice": (f"{text[:start]}{first} {text[start:]}", stations),
        "the roster drops the first station": (text, stations - {first}),
        "the roster drops the last station": (text, stations - {last}),
    }[change]
    found = problems({path: changed}, {path: TEXT_KEPT[path]}, text_copies, {"stations": listed})
    assert any(message.startswith(f"{path}: TEXT_KEPT names 1 of the roster's `stations`") for message in found), found


#: The lists of ``pixi.toml`` that hold every station: the entries a list holds for each one, and the others it keeps.
#: Neither scan reads that file, and a manifest can read no other. An entry of a task list is ``task@environment``.
_SHARED = frozenset({"pyforge-guild", "pyforge-core", "pyforge-testing-kit"})
PIXI_LISTS: dict[str, tuple[tuple[str, ...], frozenset[str]]] = {
    "environments.pyforge-container": (("pyforge-{0}",), frozenset()),
    "environments.pyforge-foundry-full": (("pyforge-{0}",), _SHARED),
    "environments.pyforge-foundry-full-stack": (("pyforge-{0}",), _SHARED),
    "tasks.pyforge-station-tests": (
        ("pyforge-{0}-test@pyforge-{0}", "pyforge-{0}-live-test@pyforge-{0}"),
        frozenset({"pyforge-core-test@pyforge-core", "pyforge-testing-kit-test@pyforge-testing-kit"}),
    ),
    "tasks.pyforge-station-coverage-gates": (("pyforge-{0}-coverage-gate@pyforge-{0}",), frozenset()),
}


def _pixi_lists() -> dict[str, list[str]]:
    pixi = tomllib.loads((_repo_root() / "pixi.toml").read_text(encoding="utf-8"))
    tasks = pixi["feature"]["guild-tasks"]["tasks"]
    held: dict[str, list[str]] = {}
    for name in PIXI_LISTS:
        table, _, key = name.partition(".")
        if table == "environments":
            held[name] = [item for item in pixi["environments"][key]["features"] if item.startswith("pyforge-")]
        else:
            held[name] = [f"{leg['task']}@{leg['environment']}" for leg in tasks[key]["depends-on"]]
    return held


def pixi_problems(held: Mapping[str, list[str]], stations: frozenset[str]) -> list[str]:
    """Each entry a list lacks, holds twice or holds for a name that is no station."""
    found: list[str] = []
    for name, (forms, others) in PIXI_LISTS.items():
        want = Counter({form.format(station): 1 for form in forms for station in stations} | dict.fromkeys(others, 1))
        have = Counter(held[name])
        found += [f"pixi.toml {name} lacks {item}" for item in sorted(want - have)]
        found += [f"pixi.toml {name} holds {item} beyond the roster" for item in sorted(have - want)]
    return found


def test_each_pixi_list_of_the_stations_holds_the_roster_s() -> None:
    assert pixi_problems(_pixi_lists(), roster_lists()["stations"]) == []


@pytest.mark.parametrize("name", sorted(PIXI_LISTS))
def test_a_pixi_list_that_leaves_the_roster_is_reported(name: str) -> None:
    held, stations = _pixi_lists(), roster_lists()["stations"]
    forms = PIXI_LISTS[name][0]
    wanted = {f"pixi.toml {name} lacks {form.format('ninth')}" for form in forms}
    assert wanted <= set(pixi_problems(held, stations | {"ninth"}))

    entry = forms[-1].format("warden")
    assert entry in held[name]
    fewer = {**held, name: [item for item in held[name] if item != entry]}
    assert pixi_problems(fewer, stations) == [f"pixi.toml {name} lacks {entry}"]
    assert pixi_problems({**held, name: [*held[name], entry]}, stations) == [
        f"pixi.toml {name} holds {entry} beyond the roster"
    ]
    assert f"pixi.toml {name} holds {entry} beyond the roster" in pixi_problems(held, stations - {"warden"})
