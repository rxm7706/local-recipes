"""Story 31.1 — class-keyed playbook is the operator path (CAP-27).

Locks seven contracts: `steward provision --help` names the playbook;
the playbook's rows list pixi, cited native wire, and steward surface;
native-wire fragments are citations of install-matrix.md, never invented;
the help names no module the module set does not hold; each steward command
of the register, the playbook and the matrix is one steward takes, and each
installer command of theirs is for another project and names each module it lays
with a ref; the two hazards that delete a reader's work stand on each page that
names their tool; and the module tables of `_bmad/custom/config.toml` name the
command and the skills of their module-set row (Story 173.3).
"""

from __future__ import annotations

import re
import shlex
import tomllib
from pathlib import Path

import pytest
import yaml

from pyforge.steward.cli import INSTALL_CLASS_PLAYBOOK, build_parser
from pyforge.steward.fresh_clone import NATIVE_CMD
from pyforge.steward.provision import _V6_MODULE_NAMES
from pyforge.steward.suite import SUITE_PACKAGES

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

_SIX_PIECES = (
    "bmad-method",
    "bmad-loop",
    "bmad-module-skill-forge",
    "bmad-labs-skills",
    "bmad-dashboard",
    "bmad-module-template",
)

# One matrix-owned native phrase each piece must carry (install-matrix.md).
_REQUIRED_CITATIONS = {
    "bmad-method": "bmad-method install --directory <project> -m core-tools#<ref>,method#<ref>",
    "bmad-loop": 'uv tool install "bmad-loop[tui]',
    "bmad-module-skill-forge": "pyforge steward provision --module skf",
    "bmad-labs-skills": "add bmad-labs/skills/skills#<ref> -s <name>",
    "bmad-dashboard": "pixi run -e cfe recipe-build recipes/bmad-dashboard",
    "bmad-module-template": "Use this template",
}


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for parent in here.parents:
        if (parent / "pixi.toml").is_file() and (parent / "_bmad-output").is_dir():
            return parent
    raise AssertionError("could not locate repository root from test file")


def _playbook_path() -> Path:
    path = _repo_root() / INSTALL_CLASS_PLAYBOOK
    assert path.is_file(), f"missing class-keyed playbook: {INSTALL_CLASS_PLAYBOOK}"
    return path


def _matrix_path() -> Path:
    return _repo_root() / INSTALL_CLASS_PLAYBOOK.replace("install-class-playbook.md", "install-matrix.md")


def _playbook_data_rows(text: str) -> list[list[str]]:
    rows: list[list[str]] = []
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 5:
            continue
        if cells[0].startswith("---") or cells[0] == "Piece":
            continue
        rows.append(cells)
    return rows


def test_provision_help_names_the_class_keyed_playbook(capsys):
    with pytest.raises(SystemExit) as exc:
        build_parser().parse_args(["provision", "--help"])
    assert exc.value.code == 0
    out = capsys.readouterr().out
    assert "install-class-playbook.md" in out
    assert "pyforge-steward/install-class-playbook.md" in out  # the companion's folder (Story 165.5)
    assert INSTALL_CLASS_PLAYBOOK in out
    assert "class-keyed playbook" in out


def test_provision_help_does_not_invent_native_commands(capsys):
    """CLI help is a pointer. Native wire lives in the playbook, cited from the matrix."""
    with pytest.raises(SystemExit):
        build_parser().parse_args(["provision", "--help"])
    out = capsys.readouterr().out
    assert "npx " not in out
    assert "uv tool install" not in out


def test_playbook_cites_install_matrix_and_lists_six_classes():
    playbook = _playbook_path().read_text(encoding="utf-8")
    matrix = _matrix_path().read_text(encoding="utf-8")
    assert "install-matrix.md" in playbook
    rows = _playbook_data_rows(playbook)
    found = " ".join(row[0] for row in rows)
    for piece in _SIX_PIECES:
        assert piece in found, f"playbook missing piece {piece}"
        matching = [row for row in rows if piece in row[0]]
        assert matching, f"no table row for {piece}"
        row = matching[0]
        pixi, native, steward = row[2], row[3], row[4]
        assert pixi, f"{piece}: empty pixi/PATH cell"
        assert native, f"{piece}: empty native-wire cell"
        assert steward, f"{piece}: empty steward-surface cell"
        required = _REQUIRED_CITATIONS[piece]
        assert required in native, f"{piece}: native-wire missing matrix citation {required!r}"
        assert required in matrix, f"{piece}: required citation missing from install-matrix.md"
        for fragment in NATIVE_CMD.findall(native):
            assert fragment in matrix, f"{piece}: invented native fragment {fragment!r} is not in install-matrix.md"


def _module_set() -> dict[str, dict]:
    """`{row name: the row}` of the module set."""
    document = tomllib.loads((_repo_root() / "docs/governance/bmad-module-set.toml").read_text(encoding="utf-8"))
    return {row["name"]: row for row in document["source"]}


def _module_refs() -> dict[str, str]:
    return {name: row["ref"] for name, row in _module_set().items()}


def _module_rows() -> set[str]:
    return set(_module_set())


def test_the_module_help_names_only_rows_the_module_set_holds(capsys):
    """A module is its row in the module set (Story 165.3), so the help names the file, and a suite piece or a module
    name it does write is a row (Story 173.3)."""
    with pytest.raises(SystemExit):
        build_parser().parse_args(["provision", "--help"])
    help_text = " ".join(capsys.readouterr().out.split())
    assert "by the name of its row in docs/governance/bmad-module-set.toml" in help_text

    codes = {code for pkg in SUITE_PACKAGES for code in (pkg.module_code, *pkg.wire_bmad_config_keys) if code}
    pieces = {pkg.name for pkg in SUITE_PACKAGES} | codes | set(_V6_MODULE_NAMES)
    short = {name.removeprefix(prefix) for name in pieces for prefix in ("bmad-", "bmad-module-")}
    pieces |= {name for name in short if "-" in name}  # "skill-forge"; a bare "loop" or "template" is a common word
    named = pieces & set(re.findall(r"[a-z][a-z0-9-]*[a-z0-9]", help_text))
    assert named <= _module_rows(), f"the help names {sorted(named - _module_rows())}, which no row holds"


#: Row 11 of the register says that this command is not for the template, so it stands there without a name.
_BAN_WITHOUT_A_NAME = "steward provision --module"
_REGISTER, _PLAYBOOK, _MATRIX = _PAGES = ("adoption-register.md", "install-class-playbook.md", "install-matrix.md")


def _page_text(page: str) -> str:
    return (_repo_root() / INSTALL_CLASS_PLAYBOOK).with_name(page).read_text(encoding="utf-8")


def _code_spans(text: str) -> list[str]:
    """Each code span of the text, its whitespace collapsed."""
    return [" ".join(span.split()) for span in re.findall(r"`([^`]+)`", text)]


def _steward_commands(page: str) -> list[str]:
    """Each code span of the page that starts with steward's command line."""
    spans = _code_spans(_page_text(page))
    return [span for span in spans if re.match(r"(?:pyforge )?steward [a-z]", span) and span != _BAN_WITHOUT_A_NAME]


@pytest.mark.parametrize("page", _PAGES)
def test_each_steward_command_of_a_page_is_one_the_tree_takes(page: str, capsys):
    """Story 173.3 (STEWRD-REQ-84): steward's own parser takes each, the row it names is in the module set, none is the
    retired ``--runner``, and a move carries ``--apply``, without which it moves nothing. Nothing is run."""
    commands = _steward_commands(page)
    assert commands, f"{page} names no steward command"
    refused = []
    for command in commands:
        argv = shlex.split(command.partition("steward ")[2])
        try:
            ns = build_parser().parse_args(argv)
        except SystemExit as stop:
            if stop.code:
                refused.append(f"{command}: {capsys.readouterr().err.strip().splitlines()[-1]}")
            continue
        for row in (getattr(ns, "module", None), getattr(ns, "plugin", None)):
            if row is not None and row != "<row>" and row not in _module_rows():
                refused.append(f"{command}: the module set holds no row {row!r}")
        if getattr(ns, "runner", None):
            refused.append(f"{command}: --runner is retired")
        if getattr(ns, "upgrade_verb", None) == "bmad-core" and not ns.apply:
            refused.append(f"{command}: without --apply it prints a report and moves nothing")
    assert not refused, f"{page} names command(s) this tree does not take: {refused}"


#: What `bmad-method install` lays beside the modules it is given: `core-tools` each time, and `method` with these two.
#: The keys `always` and `requires` of the locked package's `modules.yaml` say it; a test below compares.
_ALWAYS_LAID = frozenset({"core-tools"})
_LAID_WITH = {"tea": {"method"}, "bmad-loop": {"method"}}


def _installer_commands(text: str) -> list[str]:
    """Each `bmad-method install` of the text that names modules, in a code span or on a line of its own."""
    flat = re.sub(r"`[^`]+`", lambda span: " ".join(span[0].split()), text)
    found = re.findall(r"bmad-method install[^`\n]*", flat)
    return [command.strip() for command in found if re.search(r"\s(?:-m|--modules)\s", command)]


def _installer_fault(command: str, refs: dict[str, str]) -> str | None:
    """Why a reader must not copy the command, or None. It is for another project, and a module it lays without a ref
    comes from its default branch (Story 173.3's review: ``-m tea#<ref>`` alone laid two modules that way)."""
    argv = shlex.split(command)
    given = dict(zip(argv, argv[1:], strict=False))
    picked = {
        code: ref for code, _, ref in (m.partition("#") for m in given.get("-m", given.get("--modules")).split(","))
    }
    laid = _ALWAYS_LAID.union(picked, *(_LAID_WITH.get(code, set()) for code in picked))
    if "--directory" not in given:
        return "it names no other project (--directory)"
    if bare := sorted(code for code in laid if not picked.get(code)):
        return f"it lays {', '.join(bare)} without a ref"
    if moved := sorted(code for code, ref in picked.items() if ref not in ("<ref>", refs.get(code))):
        return f"the module set holds another ref for {', '.join(moved)}"
    return None


@pytest.mark.parametrize("page", _PAGES)
def test_each_installer_command_of_a_page_lays_each_module_from_a_ref(page: str):
    commands = _installer_commands(_page_text(page))
    assert commands, f"{page} names no installer command"
    faults = [f"{command}: {fault}" for command in commands if (fault := _installer_fault(command, _module_refs()))]
    assert not faults, f"{page} names installer command(s) a reader must not copy: {faults}"


def test_the_studio_remedy_lays_core_tools_from_the_module_sets_ref():
    """The remedy `steward init` prints for Herald's studio is copied as it stands, so its ref is typed there."""
    rows = yaml.safe_load((_repo_root() / "docs/governance/machine-readiness.yaml").read_text(encoding="utf-8"))
    commands = _installer_commands(yaml.safe_dump(rows, width=10_000))
    assert len(commands) == 1, commands
    assert _installer_fault(commands[0], _module_refs()) is None


@pytest.mark.parametrize(
    ("command", "fault"),
    [
        ("bmad-method install --directory x -m tea#v4 -t y", "it lays core-tools, method without a ref"),
        ("bmad-method install --directory x -m core-tools#<ref>,bmad-loop#<ref>", "it lays method without a ref"),
        ("bmad-method install --directory x --modules core-tools --yes", "it lays core-tools without a ref"),
        ("bmad-method install -m core-tools#<ref>,method#<ref> -y", "it names no other project (--directory)"),
        ("bmad-method install --directory x -m core-tools#v6", "the module set holds another ref for core-tools"),
        ("bmad-method install --directory x -m core-tools#v7,method#<ref>,tea#v4", None),
    ],
)
def test_an_installer_command_a_reader_must_not_copy_is_named(command: str, fault: str | None):
    assert _installer_fault(command, {"core-tools": "v7", "tea": "v4"}) == fault


def test_an_installer_command_is_read_from_a_wrapped_span_and_from_a_line():
    text = "a `bmad-method install\n  -m a#1`, `bmad-method install --help`\n  command: x bmad-method install --modules b#2 -y\n"
    assert _installer_commands(text) == ["bmad-method install -m a#1", "bmad-method install --modules b#2 -y"]


def test_the_installer_lays_what_the_locked_package_says():
    """`_ALWAYS_LAID` and `_LAID_WITH` are the locked package's own answer, wherever the Guild environment is installed."""
    package = _repo_root() / ".pixi/envs/pyforge-guild/lib/node_modules/bmad-method/modules.yaml"
    if not package.is_file():
        pytest.skip("the pyforge-guild environment, which holds bmad-method, is not installed in this checkout")
    modules = yaml.safe_load(package.read_text(encoding="utf-8"))["modules"]
    assert {m["code"] for m in modules if m.get("always")} == _ALWAYS_LAID
    assert {m["code"]: set(m["requires"]) for m in modules if m.get("requires")} == _LAID_WITH


@pytest.mark.parametrize("page", [_PLAYBOOK, _MATRIX])
def test_an_npm_install_of_a_page_is_the_global_form(page: str):
    """A local install writes a `package.json` into the folder it runs in and puts no command on `PATH`."""
    installs = [span for span in _code_spans(_page_text(page)) if span.startswith("npm install ")]
    assert installs == ["npm install -g eval-quality"]


#: Two tools can delete a reader's work, and this tree shows neither: its row on each page keeps the warning, with the
#: version, the date and the place where it was read (the lead's rule of 2026-12-24, after Story 173.3's review).
_DELETES = {
    "bmad-module-skill-forge": ("`uninstall`", "2.1.0", "2026-09-06"),
    "bmad-manticore": ("`_bmad-output/`", "3.0"),
}


@pytest.mark.parametrize("page", _PAGES)
@pytest.mark.parametrize("piece", _DELETES)
def test_the_row_of_a_tool_that_deletes_work_says_so(page: str, piece: str):
    rows = [line for line in _page_text(page).splitlines() if re.match(rf"\|(?: \d+ \|)? [`*]*{piece}[`* |]", line)]
    assert len(rows) == 1, rows
    missing = [word for word in _DELETES[piece] if word not in rows[0]]
    assert not missing, f"{page}: the {piece} row no longer says {missing}"


#: Each table of `_bmad/custom/config.toml` that says how its module arrived, with its module-set row and the command
#: that lays the row. Labs' skills come one at a time, by consent, so its command takes a skill.
_PROVISIONED_TABLES = {
    "utility-skills": ("utility", "steward provision --module utility"),
    "tea": ("tea", "steward provision --module tea"),
    "labs": ("labs", "steward provision --plugin labs --skill <name>"),
}


def test_the_config_tables_name_the_command_and_the_skills_of_their_row():
    """No program reads `installer` or `skills` of these tables; a person does, so they are held to the module set."""
    text = (_repo_root() / "_bmad/custom/config.toml").read_text(encoding="utf-8")
    tables = {name: table for name, table in tomllib.loads(text)["modules"].items() if "installer" in table}
    rows = _module_set()

    assert {name: (table["installer"], table["skills"]) for name, table in tables.items()} == {
        name: (command, rows[row]["skills"]) for name, (row, command) in _PROVISIONED_TABLES.items()
    }
    for table in tables.values():
        build_parser().parse_args(shlex.split(table["installer"])[1:])
