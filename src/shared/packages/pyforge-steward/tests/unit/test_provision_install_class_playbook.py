"""Story 31.1 — class-keyed playbook is the operator path (CAP-27).

Locks five contracts: `steward provision --help` names the playbook;
the playbook's rows list pixi, cited native wire, and steward surface;
native-wire fragments are citations of install-matrix.md, never invented;
the help names no module the module set does not hold, and each steward command
of the register, the playbook and the matrix is one steward takes (Story 173.3).
"""

from __future__ import annotations

import re
import shlex
import tomllib
from pathlib import Path

import pytest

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
    "bmad-method": "bmad-method install -m core-tools#<ref>,<code>#<ref>",
    "bmad-loop": 'uv tool install "bmad-loop[tui]',
    "bmad-module-skill-forge": "pyforge steward provision --module skf",
    "bmad-labs-skills": "add bmad-labs/skills/skills#<ref> -s <name>",
    "bmad-dashboard": "corepack prepare pnpm@10.26.2",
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


def _module_rows() -> set[str]:
    document = tomllib.loads((_repo_root() / "docs/governance/bmad-module-set.toml").read_text(encoding="utf-8"))
    return {row["name"] for row in document["source"]}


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


def _steward_commands(page: str) -> list[str]:
    """Each code span of the page that starts with steward's command line, its whitespace collapsed."""
    text = (_repo_root() / INSTALL_CLASS_PLAYBOOK).with_name(page).read_text(encoding="utf-8")
    spans = (" ".join(span.split()) for span in re.findall(r"`([^`]+)`", text))
    return [span for span in spans if re.match(r"(?:pyforge )?steward [a-z]", span) and span != _BAN_WITHOUT_A_NAME]


@pytest.mark.parametrize("page", ["adoption-register.md", "install-class-playbook.md", "install-matrix.md"])
def test_each_steward_command_of_a_page_is_one_the_tree_takes(page: str, capsys):
    """Story 173.3 (STEWRD-REQ-84): steward's own parser takes each, the row it names is in the module set, and none is
    the retired ``--runner``. Nothing is run."""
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
    assert not refused, f"{page} names command(s) this tree does not take: {refused}"
