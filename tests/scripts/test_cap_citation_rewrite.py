"""Steward Story 165.13 (STEWRD-CAP-195): the script that rewrites every live capability citation to its prefixed id.

Every fixture is a scratch git repository under ``tmp_path`` with a small capability id map; the planted texts cite
capabilities in the forms of before the move on purpose, so the list sets this file aside (``[kept]``).
"""

from __future__ import annotations

import json
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

yaml = pytest.importorskip("yaml")

REPO_ROOT = Path(__file__).resolve().parents[2]
_SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

import ad_citation_check
import cap_citation_rewrite as m

#: The prefix the real map gives each station's own Spec: the station's name in capitals, except the two whose name is
#: longer than a prefix may be. The stations are the roster's.
_SHORTENED = {"marshal": "MARSHL", "steward": "STEWRD"}
STATIONS = {
    name: _SHORTENED.get(name, name.upper())
    for name in json.loads((REPO_ROOT / "docs/governance/guild-roster.json").read_text(encoding="utf-8"))["stations"]
}


def _table_row(prefix: str, spec: str, initiative: str) -> str:
    """One row of the prefix table for a Spec's own numbers."""
    return (
        f'  - prefix: "{prefix}"\n    spec: "{spec}"\n    space: "CAP"\n    initiative: "{initiative}"\n'
        f'    companions: "{spec}"\n    cited_by: ["spec-{spec}", "{spec}"]\n    ledger_prefix: "{spec}"\n'
    )


MAP = """\
schema: "pyforge.capability-id-map/v1"
prefixes:
  - prefix: "STEWRD"
    spec: "pyforge-steward"
    space: "CAP"
    initiative: "initiative-pyforge-steward"
    companions: "pyforge-steward"
    cited_by: ["spec-pyforge-steward", "pyforge-steward"]
    ledger_prefix: "pyforge-steward"
  - prefix: "CUTOVR"
    spec: "python-foundry-cutover"
    space: "CAP"
    initiative: "initiative-pyforge-steward"
    companions: "python-foundry-cutover"
    cited_by: ["spec-python-foundry-cutover", "python-foundry-cutover", "fnd"]
    ledger_prefix: "fnd"
  - prefix: "PLTFRM"
    spec: "pyforge-unifying-strategy"
    space: "pap"
    initiative: "initiative-pyforge-steward"
    companions: "pyforge-unifying-strategy"
    cited_by: ["pap"]
    ledger_prefix: "pap"
  - prefix: "UNIFY"
    spec: "pyforge-unifying-strategy"
    space: "CAP"
    initiative: "initiative-pyforge-steward"
    companions: "pyforge-unifying-strategy"
    cited_by: ["spec-pyforge-unifying-strategy", "pyforge-unifying-strategy"]
    ledger_prefix: "pyforge-unifying-strategy"
  - prefix: "FTFLAG"
    spec: "feature-flag-governance"
    space: "CAP"
    initiative: "initiative-pyforge-steward"
    companions: "feature-flag-governance"
    cited_by: ["spec-feature-flag-governance", "feature-flag-governance"]
    ledger_prefix: "feature-flag-governance"
"""
MAP += "".join(
    _table_row(prefix, f"pyforge-{name}", f"initiative-pyforge-{name}")
    for name, prefix in STATIONS.items()
    if name != "steward"
)
MAP += _table_row("CORE", "pyforge-core", "initiative-pyforge-marshal")
MAP += """\
dated_forms:
  - form: "pap:CAP-7"
    id: "UNIFY-CAP-7"
    source: "remode.md:1"
capabilities:
"""


def _row(cap_id: str, *forms: str) -> str:
    return f'  - id: "{cap_id}"\n    cited_as: [{", ".join(f"{f!r}".replace(chr(39), chr(34)) for f in forms)}]\n'


ROWS = "".join(
    (
        _row(
            "STEWRD-CAP-7",
            "spec-pyforge-steward CAP-7",
            "spec-pyforge-steward:CAP-7",
            "pyforge-steward:CAP-7",
        ),
        _row(
            "STEWRD-CAP-6",
            "spec-pyforge-steward CAP-6",
            "spec-pyforge-steward:CAP-6",
            "pyforge-steward:CAP-6",
        ),
        _row(
            "STEWRD-CAP-195",
            "spec-pyforge-steward CAP-195",
            "spec-pyforge-steward:CAP-195",
            "pyforge-steward:CAP-195",
        ),
        _row(
            "STEWRD-CAP-197",
            "spec-pyforge-steward CAP-197",
            "spec-pyforge-steward:CAP-197",
            "pyforge-steward:CAP-197",
        ),
        _row(
            "CUTOVR-CAP-12",
            "spec-python-foundry-cutover CAP-12",
            "spec-python-foundry-cutover:CAP-12",
            "fnd:CAP-12",
        ),
        _row(
            "FTFLAG-CAP-6",
            "spec-feature-flag-governance CAP-6",
            "spec-feature-flag-governance:CAP-6",
        ),
        _row(
            "FTFLAG-CAP-7",
            "spec-feature-flag-governance CAP-7",
            "spec-feature-flag-governance:CAP-7",
        ),
        _row("PLTFRM-CAP-1", "pap:CAP-1"),
        _row(
            "UNIFY-CAP-7",
            "spec-pyforge-unifying-strategy CAP-7",
            "spec-pyforge-unifying-strategy:CAP-7",
        ),
        _row("CORE-CAP-7", "spec-pyforge-core CAP-7", "pyforge-core:CAP-7"),
        *(
            _row(
                f"{prefix}-CAP-93",
                f"spec-pyforge-{name} CAP-93",
                f"spec-pyforge-{name}:CAP-93",
                f"pyforge-{name}:CAP-93",
            )
            for name, prefix in STATIONS.items()
        ),
    )
)


def _real_table(name: str) -> dict[str, str]:
    """The glob rules of one table of the real list (the fixtures are judged by the rules this Story lands; a path
    the real list names is no file of a fixture tree)."""
    table = tomllib.loads((REPO_ROOT / m.LIST_REL).read_text(encoding="utf-8")).get(
        name, {}
    )
    return {key: value for key, value in table.items() if m._is_glob(key)}


def _real_dated() -> dict[str, str]:
    """The real list's dated-record rules."""
    return _real_table("dated")


def _table(name: str, entries: dict[str, str]) -> list[str]:
    return [f"[{name}]", *(f"{_q(k)} = {_q(v)}" for k, v in entries.items())]


def _q(text: str) -> str:
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


def _list(
    dated: dict[str, str] | None = None, kept: dict[str, str] | None = None
) -> str:
    """A fixture list: the real list's dated-record rules, any planted dated entry, and the map and the list set aside."""
    kept = {m.MAP_REL: "the map", m.LIST_REL: "the list", **(kept or {})}
    return (
        "\n".join(
            [
                *_table("live", _real_table("live")),
                *_table("dated", {**_real_dated(), **(dated or {})}),
                *_table("kept", kept),
            ]
        )
        + "\n"
    )


def _git(root: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, text=True, check=True
    ).stdout


def _repo(
    tmp_path: Path,
    files: dict[str, str],
    dated: dict[str, str] | None = None,
    kept: dict[str, str] | None = None,
) -> Path:
    root = tmp_path / "repo"
    root.mkdir(parents=True)
    _git(root, "init", "-q")
    for rel, text in {
        **files,
        m.MAP_REL: MAP + ROWS,
        m.LIST_REL: _list(dated, kept),
    }.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    _git(root, "add", "-A")
    return root


def _forms(tmp_path: Path) -> m.Forms:
    return m.load_forms(_repo(tmp_path, {}))


def _rewrite(tmp_path: Path, text: str, rel: str = "docs/how-to/page.md") -> m.Plan:
    return m.plan_text(rel, text, _forms(tmp_path))


@pytest.mark.parametrize(
    ("before", "after"),
    [
        ("Story 1.1 (spec-pyforge-steward CAP-195).", "Story 1.1 (STEWRD-CAP-195)."),
        ("Story 1.1 (spec-pyforge-steward:CAP-195).", "Story 1.1 (STEWRD-CAP-195)."),
        ("the pin holds fnd:CAP-12 here", "the pin holds CUTOVR-CAP-12 here"),
        ("the ledger row pyforge-steward:CAP-7", "the ledger row STEWRD-CAP-7"),
        ("works with `spec-pyforge-steward` CAP-195", "works with STEWRD-CAP-195"),
        ("works with **spec-pyforge-steward** CAP-195", "works with STEWRD-CAP-195"),
        ("works with spec-pyforge-steward's CAP-195", "works with STEWRD-CAP-195"),
        ("`spec-pyforge-steward CAP-195`", "`STEWRD-CAP-195`"),
        (
            "spec-pyforge-steward CAP-195, CAP-197 and CAP-7",
            "STEWRD-CAP-195, STEWRD-CAP-197 and STEWRD-CAP-7",
        ),
        (
            "spec-pyforge-steward CAP-195 (as amended, with CAP-7)",
            "STEWRD-CAP-195 (as amended, with STEWRD-CAP-7)",
        ),
        (
            "the Spec spec-pyforge-steward (CAP-195)",
            "the Spec spec-pyforge-steward (STEWRD-CAP-195)",
        ),
        (
            "the steward Spec (`spec-pyforge-steward`), CAP-7",
            "the steward Spec (`spec-pyforge-steward`), STEWRD-CAP-7",
        ),
        ("STEWRD-CAP-195 and CAP-197", "STEWRD-CAP-195 and STEWRD-CAP-197"),
        (
            "the host pap:CAP-1 and the old pap:CAP-7",
            "the host PLTFRM-CAP-1 and the old UNIFY-CAP-7",
        ),
    ],
)
def test_each_form_of_before_the_move_takes_the_id_the_map_gives(
    tmp_path: Path, before: str, after: str
) -> None:
    plan = _rewrite(tmp_path, before)
    assert plan.text == after
    assert not plan.unplaced


@pytest.mark.parametrize(
    ("text", "counted"),
    [
        ("a bare CAP-7 names no Spec", 0),
        ("an absorbed spec-marshal-token-economy CAP-22 is no form of the map's", 0),
        ("a hub:CAP-3 is no form of the map's", 0),
        ("already STEWRD-CAP-195", 0),
        ("spec-pyforge-steward CAP-999 has no row", 1),
        ("spec-pyforge-steward CAP-195, then doctor CAP-7", 1),
        ("spec-pyforge-steward CAP-195, then unifying CAP-7", 1),
        (
            "spec-pyforge-steward CAP-195 beside spec-python-foundry-cutover CAP-12, then CAP-7 alone",
            1,
        ),
    ],
)
def test_what_it_cannot_place_stays_as_written(
    tmp_path: Path, text: str, counted: int
) -> None:
    plan = _rewrite(tmp_path, text)
    placed = len(plan.changes)
    assert len(plan.unplaced) == counted, plan.unplaced
    assert all(u.reason for u in plan.unplaced)
    for u in plan.unplaced:
        assert u.form in text  # stays as written
    if counted and not placed:
        assert plan.text == text


@pytest.mark.parametrize(
    ("cited", "after"),
    [
        ("Story 1.1 ({name} CAP-93).", "Story 1.1 ({cap})."),
        ("{title} CAP-93 opens the line", "{cap} opens the line"),
        ("{upper} CAP-93 in capitals", "{cap} in capitals"),
        ("works with `{name}` CAP-93", "works with {cap}"),
        ("the station {name} (CAP-93)", "the station {name} ({cap})"),
    ],
)
@pytest.mark.parametrize("name", STATIONS)
def test_a_bare_id_right_after_a_stations_name_is_that_stations_own(
    tmp_path: Path, name: str, cited: str, after: str
) -> None:
    """Steward bug 164.21, the reading of judgment G03: one kind, one id."""
    words = {
        "name": name,
        "title": name.title(),
        "upper": name.upper(),
        "cap": f"{STATIONS[name]}-CAP-93",
    }
    plan = _rewrite(tmp_path, cited.format(**words))
    assert plan.text == after.format(**words)
    assert [(c.kind, c.id) for c in plan.changes] == [("qualified", words["cap"])]
    assert not plan.unplaced


@pytest.mark.parametrize(
    ("before", "after"),
    [
        (
            "steward CAP-195, CAP-197 and CAP-7",
            "STEWRD-CAP-195, STEWRD-CAP-197 and STEWRD-CAP-7",
        ),
        (
            "the next were steward CAP-197 and marshal CAP-93",
            "the next were STEWRD-CAP-197 and MARSHL-CAP-93",
        ),
        (  # another Spec's name earlier on the line does not make the id that Spec's
            "spec-pyforge-steward CAP-195, then doctor CAP-93",
            "STEWRD-CAP-195, then DOCTOR-CAP-93",
        ),
        (  # a later bare id on the line is read as the one Spec the line names
            "it amends steward CAP-195, not CAP-7",
            "it amends STEWRD-CAP-195, not STEWRD-CAP-7",
        ),
    ],
)
def test_a_stations_name_begins_a_list_and_names_a_spec_as_a_specs_name_does(
    tmp_path: Path, before: str, after: str
) -> None:
    plan = _rewrite(tmp_path, before)
    assert plan.text == after
    assert not plan.unplaced


@pytest.mark.parametrize(
    ("text", "forms"),
    [
        ("Story 1.1 (doctor CAP-999)", ["doctor CAP-999"]),
        ("doctor's CAP-999 asks", ["doctor's CAP-999"]),
        ("doctor CAP-93 and CAP-999", ["doctor CAP-93", "CAP-999"]),
    ],
)
def test_a_number_the_stations_spec_does_not_have_is_named_and_stays(
    tmp_path: Path, text: str, forms: list[str]
) -> None:
    plan = _rewrite(tmp_path, text)
    assert plan.text == text and not plan.changes
    assert [u.form for u in plan.unplaced] == forms


@pytest.mark.parametrize(
    "cited",
    [
        "{name}'s CAP-93",
        "{name}\u2019s CAP-93",
        "{title}'s CAP-93",
        "{upper}'S CAP-93",
        "`{name}`'s CAP-93",
        "{name}'s (CAP-93",
    ],
)
@pytest.mark.parametrize("name", STATIONS)
def test_a_stations_possessive_stays_as_written_and_is_named_with_its_own_id(
    tmp_path: Path, name: str, cited: str
) -> None:
    """Steward bug 164.21: `doctor's CAP-2` meant doctor's part of a guild Spec's capability, so a person writes the id."""
    form = cited.format(name=name, title=name.title(), upper=name.upper())
    text = f"works with {form} here)"
    plan = _rewrite(tmp_path, text)
    assert plan.text == text and not plan.changes
    assert [(u.form, u.kind) for u in plan.unplaced] == [(form, "possessive")]
    assert f"{STATIONS[name]}-CAP-93 is one reading" in plan.unplaced[0].reason
    assert "by hand" in plan.unplaced[0].reason


@pytest.mark.parametrize(
    ("text", "after", "unplaced"),
    [
        (  # a list it begins stays whole
            "steward's CAP-195, CAP-197 and CAP-7",
            "steward's CAP-195, CAP-197 and CAP-7",
            [
                ("steward's CAP-195", "possessive"),
                ("CAP-197", "list"),
                ("CAP-7", "list"),
            ],
        ),
        (  # a later bare id on the line is not read as the station's own
            "it amends steward's CAP-195, not CAP-7",
            "it amends steward's CAP-195, not CAP-7",
            [("steward's CAP-195", "possessive")],
        ),
        (  # nor as the one Spec the line names beside it
            "spec-pyforge-steward CAP-195 and mason's CAP-93, then CAP-7 alone",
            "STEWRD-CAP-195 and mason's CAP-93, then CAP-7 alone",
            [("mason's CAP-93", "possessive"), ("CAP-7", "named")],
        ),
        (  # the possessive of a Spec's name says which Spec
            "spec-pyforge-steward's CAP-195 and doctor's CAP-93",
            "STEWRD-CAP-195 and doctor's CAP-93",
            [("doctor's CAP-93", "possessive")],
        ),
        (  # a name that ends in `s` takes the apostrophe alone
            "as atlas' CAP-93 and atlas\u2019 CAP-93 ask",
            "as atlas' CAP-93 and atlas\u2019 CAP-93 ask",
            [("atlas' CAP-93", "possessive"), ("atlas\u2019 CAP-93", "possessive")],
        ),
    ],
)
def test_what_stands_beside_a_stations_possessive(
    tmp_path: Path, text: str, after: str, unplaced: list[tuple[str, str]]
) -> None:
    plan = _rewrite(tmp_path, text)
    assert plan.text == after
    assert [(u.form, u.kind) for u in plan.unplaced] == unplaced
    assert plan.before == len(plan.changes) + len(plan.unplaced)


@pytest.mark.parametrize(
    "text",
    [
        "core CAP-7 names no station",  # a Spec of marshal's initiative, not a station's own
        "guild CAP-7 names no station",
        "unifying CAP-7 names no station",
        "a doctor:CAP-93 is a qualifier the table does not list",
        "doctor Story 1.1, CAP-93 does not stand right after the name",
        "pre-doctor CAP-93 is another word",
        "doctors CAP-93 is another word",
        "pyforge.doctor CAP-93 is a module's name",
        "packages/doctor CAP-93 is a path",
        "'doctor' CAP-93 is a quoted word",
    ],
)
def test_no_other_word_is_read_as_a_station(tmp_path: Path, text: str) -> None:
    plan = _rewrite(tmp_path, text)
    assert plan.text == text and not plan.changes and not plan.unplaced


def test_the_real_map_gives_the_eight_stations_and_each_ones_prefix() -> None:
    forms = m.load_forms(REPO_ROOT)
    assert {
        name: forms.qualifier_prefix[spec] for name, spec in forms.stations.items()
    } == STATIONS
    # a station's name is read, not listed
    assert not m.OWNER_WORDS & set(forms.stations)


FLAG_LINE = "# Story 114.2 (spec-feature-flag-governance CAP-7): the kill switch for CAP-6 (c), spelled literally."


def test_a_bare_id_the_file_cites_under_another_prefix_with_its_item_marker_is_left_unresolved(
    tmp_path: Path,
) -> None:
    """Steward's frames.py: the kill switch for the steward Spec's CAP-6 (c), which the same file cites twice as
    `spec-pyforge-steward CAP-6 (c)`; the named reading made it the line's Spec's, FTFLAG-CAP-6."""
    text = (
        "``--upstream-check`` (Story 64.1, spec-pyforge-steward CAP-6 (c)) fetches\n"
        f"{FLAG_LINE}\n"
        "        # Story 114.2 (spec-feature-flag-governance CAP-7; spec-pyforge-steward CAP-6 (c)): the kill switch\n"
    )
    plan = _rewrite(tmp_path, text)
    assert plan.text.split("\n") == [
        "``--upstream-check`` (Story 64.1, STEWRD-CAP-6 (c)) fetches",
        "# Story 114.2 (FTFLAG-CAP-7): the kill switch for CAP-6 (c), spelled literally.",
        "        # Story 114.2 (FTFLAG-CAP-7; STEWRD-CAP-6 (c)): the kill switch",
        "",
    ]
    assert [(u.line, u.form, u.kind) for u in plan.unplaced] == [(2, "CAP-6", "named")]
    assert "STEWRD-CAP-6 (c)" in plan.unplaced[0].reason


def test_a_citation_by_a_stations_name_guards_its_item_as_a_specs_name_does(
    tmp_path: Path,
) -> None:
    """The line's bare CAP-6 (c) is not the flag Spec's when the file cites steward CAP-6 (c) (steward bug 164.21)."""
    plan = _rewrite(tmp_path, f"(Story 64.1, steward CAP-6 (c)) fetches\n{FLAG_LINE}\n")
    assert plan.text.split("\n")[:2] == [
        "(Story 64.1, STEWRD-CAP-6 (c)) fetches",
        "# Story 114.2 (FTFLAG-CAP-7): the kill switch for CAP-6 (c), spelled literally.",
    ]
    assert [(u.line, u.form, u.kind) for u in plan.unplaced] == [(2, "CAP-6", "named")]


def test_a_citation_split_over_two_lines_guards_its_item_too(tmp_path: Path) -> None:
    text = f"# (Story 64.1, spec-pyforge-steward\n# CAP-6 (c)) fetches\n{FLAG_LINE}\n"
    plan = _rewrite(tmp_path, text)
    assert plan.text == text.replace("spec-feature-flag-governance CAP", "FTFLAG-CAP")
    assert [(u.line, u.form, u.kind) for u in plan.unplaced] == [
        (2, "spec-pyforge-steward CAP-6", "split"),
        (3, "CAP-6", "named"),
    ]


@pytest.mark.parametrize(
    ("text", "form", "cap_id"),
    [
        (
            "# (Story 1.1, spec-pyforge-steward\n# CAP-195)",
            "spec-pyforge-steward CAP-195",
            "STEWRD-CAP-195",
        ),
        (  # cut at its hyphen, before a station's name
            "(Story 1.1, spec-pyforge-\n    marshal CAP-93)",
            "spec-pyforge-marshal CAP-93",
            "MARSHL-CAP-93",
        ),
        (  # cut at its hyphen: no line holds the whole name
            "// (spec-feature-flag-\n// governance CAP-7)",
            "spec-feature-flag-governance CAP-7",
            "FTFLAG-CAP-7",
        ),
        (
            " * the `spec-pyforge-steward`\n * CAP-195",
            "`spec-pyforge-steward` CAP-195",
            "STEWRD-CAP-195",
        ),
        (
            "#: as spec-pyforge-steward's\n#: CAP-195",
            "spec-pyforge-steward's CAP-195",
            "STEWRD-CAP-195",
        ),
        ("> as the Doctor\n> CAP-93 asks", "Doctor CAP-93", "DOCTOR-CAP-93"),
        ("# the pin fnd:\n# CAP-12", "fnd:CAP-12", "CUTOVR-CAP-12"),
        (  # the Spec's name left before the prefixed id, whole and cut
            "the Spec spec-pyforge-steward\nSTEWRD-CAP-195",
            "spec-pyforge-steward STEWRD-CAP-195",
            "STEWRD-CAP-195",
        ),
        (
            "(Story 46.2, spec-pyforge-\nMARSHL-CAP-93)",
            "spec-pyforge-MARSHL-CAP-93",
            "MARSHL-CAP-93",
        ),
    ],
)
def test_a_citation_split_over_two_lines_stays_as_written_and_is_named(
    tmp_path: Path, text: str, form: str, cap_id: str
) -> None:
    """Review of steward bug 164.21: `spec-pyforge-` and `marshal CAP-192` on the next line became a dangling
    `spec-pyforge-` before `MARSHL-CAP-192`; a person writes the id over two lines."""
    plan = _rewrite(tmp_path, text)
    assert plan.text == text and not plan.changes
    assert [(u.line, u.form, u.kind) for u in plan.unplaced] == [(2, form, "split")]
    assert f"write {cap_id} by hand" in plan.unplaced[0].reason


@pytest.mark.parametrize(
    ("text", "unplaced"),
    [
        (  # a list it begins stays whole, and a later bare id is not read as its Spec's
            "# spec-pyforge-steward\n# CAP-195 and CAP-197, not CAP-7",
            [("spec-pyforge-steward CAP-195", "split"), ("CAP-197", "list")],
        ),
        ("as doctor's\nCAP-93 asks", [("doctor's CAP-93", "possessive")]),
        (
            "spec-pyforge-steward\nCAP-999",
            [("spec-pyforge-steward CAP-999", "qualified")],
        ),
        # no citation over two lines
        ("spec-pyforge-steward\n(STEWRD-CAP-195), as the fold wrote it", []),
        ("spec-pyforge-steward\n\nCAP-195", []),
        ("the works of steward.\nCAP-93", []),
        # no form of the map's: the whole name is one the table does not list
        ("(spec-marshal-token-\neconomy CAP-20)", []),
        ("(spec-bmad-\nmarshal CAP-93)", []),
        ("the scope is -\nMARSHL-CAP-93", []),
    ],
)
def test_what_stands_beside_a_split_citation(
    tmp_path: Path, text: str, unplaced: list[tuple[str, str]]
) -> None:
    plan = _rewrite(tmp_path, text)
    assert plan.text == text and not plan.changes
    assert [(u.form, u.kind) for u in plan.unplaced] == unplaced
    assert plan.before == len(plan.unplaced)


def test_a_line_of_code_begins_no_split_citation(tmp_path: Path) -> None:
    text = "owner = doctor\n# CAP-93 is another's\n# as doctor\n# CAP-93 asks\n"
    plan = _rewrite(tmp_path, text, "src/pkg/mod.py")
    assert plan.text == text
    assert [(u.line, u.form) for u in plan.unplaced] == [(4, "doctor CAP-93")]


@pytest.mark.parametrize(
    "other",
    [
        "spec-pyforge-steward CAP-6 (d) is another item of it",  # not the same item marker
        "spec-pyforge-steward CAP-6 is the whole capability",  # no item marker
        "spec-pyforge-steward CAP-7 (c) is another capability",  # not the same number
        "spec-feature-flag-governance CAP-6 (c) is the line's own Spec",  # the same owner
    ],
)
def test_the_wrong_owner_guard_fires_only_on_the_same_number_and_item_marker_under_another_prefix(
    tmp_path: Path, other: str
) -> None:
    plan = _rewrite(tmp_path, f"{other}\n{FLAG_LINE}\n")
    assert plan.text.split("\n")[1] == (
        "# Story 114.2 (FTFLAG-CAP-7): the kill switch for FTFLAG-CAP-6 (c), spelled literally."
    )
    assert not plan.unplaced


def test_a_bare_id_with_no_item_marker_is_still_read_as_the_lines_spec(
    tmp_path: Path,
) -> None:
    """The guard needs the item: the file cites CAP-6 (c) of the steward Spec, the line's bare CAP-6 names none."""
    text = (
        "spec-pyforge-steward CAP-6 (c) is one item\n"
        "(spec-feature-flag-governance CAP-7): the kill switch for CAP-6, spelled literally.\n"
    )
    plan = _rewrite(tmp_path, text)
    assert plan.text.split("\n")[1] == (
        "(FTFLAG-CAP-7): the kill switch for FTFLAG-CAP-6, spelled literally."
    )
    assert not plan.unplaced


@pytest.mark.parametrize(
    ("text", "forms", "after"),
    [
        (
            "Story 110.31 (spec-feature-flag-governance CAP-7; CAP-282): the kill\n",
            ["spec-feature-flag-governance CAP-7", "CAP-282"],
            "Story 110.31 (spec-feature-flag-governance CAP-7; CAP-282): the kill\n",
        ),
        (
            "Story 110.31 (spec-feature-flag-governance CAP-7, CAP-6 and CAP-282): the kill\n",
            ["spec-feature-flag-governance CAP-7", "CAP-6", "CAP-282"],
            "Story 110.31 (spec-feature-flag-governance CAP-7, CAP-6 and CAP-282): the kill\n",
        ),
        (
            "Story 110.31 (FTFLAG-CAP-7, CAP-6 and CAP-282): the kill\n",
            ["CAP-6", "CAP-282"],
            "Story 110.31 (FTFLAG-CAP-7, CAP-6 and CAP-282): the kill\n",
        ),
        (  # the guard of the wrong owner holds a list too; the third citation is no member of it
            "spec-feature-flag-governance CAP-7, CAP-6 (c) beside spec-pyforge-steward CAP-6 (c)\n",
            ["spec-feature-flag-governance CAP-7", "CAP-6"],
            "spec-feature-flag-governance CAP-7, CAP-6 (c) beside STEWRD-CAP-6 (c)\n",
        ),
    ],
)
def test_a_list_with_an_id_that_has_no_owner_stays_whole_as_written(
    tmp_path: Path, text: str, forms: list[str], after: str
) -> None:
    """One member the map cannot place keeps the whole list in the form it had: the line never reads half in the
    prefixed form (marshal's `(FTFLAG-CAP-7; CAP-282)`, which reads as if CAP-282 were the flag Spec's)."""
    plan = _rewrite(tmp_path, text)
    assert plan.text == after
    assert [u.form for u in plan.unplaced] == forms
    assert all(u.reason for u in plan.unplaced)
    assert plan.before == len(plan.changes) + len(plan.unplaced)


@pytest.mark.parametrize(
    ("before", "after"),
    [
        (
            "flag (spec-python-foundry-cutover fnd:CAP-12, fnd:CAP-12)",
            "flag (CUTOVR-CAP-12, CUTOVR-CAP-12)",
        ),
        (
            "Story 67.2 (spec-python-foundry-cutover fnd:CAP-12): gate",
            "Story 67.2 (CUTOVR-CAP-12): gate",
        ),
        ("`spec-python-foundry-cutover` fnd:CAP-12", "CUTOVR-CAP-12"),
        ("**spec-python-foundry-cutover** fnd:CAP-12", "CUTOVR-CAP-12"),
        # a Spec of another prefix is no qualifier of this citation: it stays
        (
            "(spec-pyforge-steward fnd:CAP-12)",
            "(spec-pyforge-steward CUTOVR-CAP-12)",
        ),
    ],
)
def test_a_spec_name_before_an_alias_goes_with_the_alias(
    tmp_path: Path, before: str, after: str
) -> None:
    plan = _rewrite(tmp_path, before)
    assert plan.text == after
    assert [c.kind for c in plan.changes] == ["qualified"] * len(plan.changes)
    assert not plan.unplaced


@pytest.mark.parametrize(
    ("before", "after", "form", "cap_id"),
    [
        (
            "Doctor Story 83.10 (spec-pyforge-steward:STEWRD-CAP-195): the fixture",
            "Doctor Story 83.10 (STEWRD-CAP-195): the fixture",
            "spec-pyforge-steward:STEWRD-CAP-195",
            "STEWRD-CAP-195",
        ),
        (
            "(spec-python-foundry-cutover CUTOVR-CAP-12, CUTOVR-CAP-12)",
            "(CUTOVR-CAP-12, CUTOVR-CAP-12)",
            "spec-python-foundry-cutover CUTOVR-CAP-12",
            "CUTOVR-CAP-12",
        ),
        (
            "`spec-pyforge-steward` STEWRD-CAP-195",
            "STEWRD-CAP-195",
            "`spec-pyforge-steward` STEWRD-CAP-195",
            "STEWRD-CAP-195",
        ),
        (
            "pyforge-steward:STEWRD-CAP-195",
            "STEWRD-CAP-195",
            "pyforge-steward:STEWRD-CAP-195",
            "STEWRD-CAP-195",
        ),
    ],
)
def test_a_spec_name_left_before_its_own_prefixed_id_is_dropped(
    tmp_path: Path, before: str, after: str, form: str, cap_id: str
) -> None:
    plan = _rewrite(tmp_path, before)
    assert plan.text == after
    assert [(c.kind, c.id, c.form) for c in plan.changes] == [
        ("qualifier", cap_id, form)
    ]
    assert not plan.unplaced


@pytest.mark.parametrize(
    "text",
    [
        "the Spec spec-pyforge-steward (STEWRD-CAP-195) as the fold wrote it",  # a bracket stands between
        "spec-pyforge-steward CUTOVR-CAP-12",  # the Spec of another prefix
        "STEWRD-CAP-195 and CUTOVR-CAP-12",
    ],
)
def test_a_prefixed_id_with_no_qualifier_of_its_own_is_left_alone(
    tmp_path: Path, text: str
) -> None:
    plan = _rewrite(tmp_path, text)
    assert plan.text == text and not plan.changes and not plan.unplaced


def test_a_python_file_is_rewritten_in_its_comments_and_docstrings_only(
    tmp_path: Path,
) -> None:
    source = (
        '"""Story 1.1 (spec-pyforge-steward CAP-195)."""\n'
        'HELP = "the duty of spec-pyforge-steward CAP-195"  # see spec-pyforge-steward:CAP-7\n'
        "def f():\n"
        '    """Read fnd:CAP-12."""\n'
        '    return "fnd:CAP-12"\n'
    )
    plan = _rewrite(tmp_path, source, "src/pkg/mod.py")
    assert plan.text == (
        '"""Story 1.1 (STEWRD-CAP-195)."""\n'
        'HELP = "the duty of spec-pyforge-steward CAP-195"  # see STEWRD-CAP-7\n'
        "def f():\n"
        '    """Read CUTOVR-CAP-12."""\n'
        '    return "fnd:CAP-12"\n'
    )


def test_a_team_memory_record_keeps_its_why_and_rewrites_its_rule_and_how_to_apply(
    tmp_path: Path,
) -> None:
    record = (
        '---\nname: x\ndescription: "Hold the pin (fnd:CAP-12)"\n---\n\n'
        "The rule names fnd:CAP-12.\n\n"
        "**Why:** PR #1 wrote fnd:CAP-12 into the wrong place.\n"
        "More of why: spec-pyforge-steward CAP-7.\n\n"
        "**How to apply:** read spec-pyforge-steward CAP-7 first.\n"
    )
    plan = _rewrite(tmp_path, record, ".agents/memory/feedback/x.md")
    assert plan.text == (
        '---\nname: x\ndescription: "Hold the pin (CUTOVR-CAP-12)"\n---\n\n'
        "The rule names CUTOVR-CAP-12.\n\n"
        "**Why:** PR #1 wrote fnd:CAP-12 into the wrong place.\n"
        "More of why: spec-pyforge-steward CAP-7.\n\n"
        "**How to apply:** read STEWRD-CAP-7 first.\n"
    )


def test_a_kept_line_stays_and_the_rest_of_the_file_is_live(tmp_path: Path) -> None:
    judgment = m.Judgment("live", "the subject", ("example: `fnd:CAP-12`",))
    text = "example: `fnd:CAP-12` is the colon form\nthis cites fnd:CAP-12\n"
    plan = m.plan_text("scripts/x.md", text, _forms(tmp_path), judgment)
    assert (
        plan.text
        == "example: `fnd:CAP-12` is the colon form\nthis cites CUTOVR-CAP-12\n"
    )


def test_an_id_that_is_no_row_of_the_map_is_never_written(tmp_path: Path) -> None:
    forms = _forms(tmp_path)
    # a form the map would answer with an id that has no row: the planted fault the guard holds
    broken = m.Forms(
        {**forms.by_form, "spec-pyforge-steward CAP-8": "STEWRD-CAP-8"},
        forms.ids,
        forms.qualifier_prefix,
        forms.prefixes,
    )
    plan = m.plan_text(
        "docs/how-to/page.md",
        "spec-pyforge-steward CAP-8 and STEWRD-CAP-7, CAP-8\n",
        broken,
    )
    assert plan.text == "spec-pyforge-steward CAP-8 and STEWRD-CAP-7, CAP-8\n"
    assert [u.form for u in plan.unplaced] == ["spec-pyforge-steward CAP-8", "CAP-8"]


PLANTED = {
    "docs/how-to/page.md": "Story 1.1 (spec-pyforge-steward CAP-195; fnd:CAP-12).\nThe steward Spec (`spec-pyforge-steward`), CAP-7.\n",
    "docs/how-to/old.md": "A page the list calls dated: spec-pyforge-steward CAP-195.\n",
    "docs/dreams/pyforge-steward.md": "## 2026-12-07 — entry\n\nspec-pyforge-steward CAP-195 and fnd:CAP-12.\n",
    "x/.memlog.md": "- 2026-12-07: spec-pyforge-steward CAP-195\n",
    "y/retros/r.md": "fnd:CAP-12\n",
    "archive/z.md": "spec-pyforge-steward CAP-7\n",
    "src/pkg/mod.py": '"""Story 1.1 (spec-pyforge-steward CAP-195)."""\nX = "fnd:CAP-12"\n',
    "docs/how-to/broken.md": "spec-pyforge-steward CAP-999 has no row.\nA bare CAP-7 names no Spec.\n",
}


def _main(
    root: Path, capsys: pytest.CaptureFixture[str], *args: str
) -> tuple[int, list[str]]:
    code = m.main(["--root", str(root), *args])
    return code, capsys.readouterr().out.splitlines()


def _tree(tmp_path: Path) -> Path:
    return _repo(
        tmp_path,
        PLANTED,
        dated={"docs/how-to/old.md": "a planted page the list calls a dated record"},
    )


def test_write_rewrites_the_live_files_and_no_dated_record(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _tree(tmp_path)
    code, out = _main(root, capsys, "--write")
    assert code == 0, out
    assert (root / "docs/how-to/page.md").read_text() == (
        "Story 1.1 (STEWRD-CAP-195; CUTOVR-CAP-12).\nThe steward Spec (`spec-pyforge-steward`), STEWRD-CAP-7.\n"
    )
    assert (
        root / "src/pkg/mod.py"
    ).read_text() == '"""Story 1.1 (STEWRD-CAP-195)."""\nX = "fnd:CAP-12"\n'
    for rel in (
        "docs/how-to/old.md",
        "docs/dreams/pyforge-steward.md",
        "x/.memlog.md",
        "y/retros/r.md",
        "archive/z.md",
        "docs/how-to/broken.md",
    ):
        assert (root / rel).read_text() == PLANTED[rel], rel


def test_every_prefixed_id_written_is_a_row_of_the_map(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _tree(tmp_path)
    forms = m.load_forms(root)
    run = m.survey(root, forms, m.load_judgments(root))
    written = {c.id for plan in run.plans.values() for c in plan.changes}
    assert written == {"STEWRD-CAP-195", "STEWRD-CAP-7", "CUTOVR-CAP-12"}
    assert written <= forms.ids
    rows = {str(r["id"]) for r in ad_citation_check._read_id_map(root)["capabilities"]}
    assert written <= rows


def test_a_second_run_changes_nothing(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _tree(tmp_path)
    assert _main(root, capsys, "--write")[0] == 0
    before = {rel: (root / rel).read_bytes() for rel in PLANTED}
    code, out = _main(root, capsys, "--write")
    assert code == 0
    assert out[-3].startswith("[cap-citation-rewrite] 0 file(s) rewritten"), out
    assert {rel: (root / rel).read_bytes() for rel in PLANTED} == before


def test_the_count_before_is_the_count_written_plus_the_count_not_resolved(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _tree(tmp_path)
    run = m.survey(root, m.load_forms(root), m.load_judgments(root))
    assert (run.before, run.written, len(run.unplaced)) == (5, 4, 1)
    assert [(rel, u.form) for rel, u in run.unplaced] == [
        ("docs/how-to/broken.md", "spec-pyforge-steward CAP-999")
    ]
    assert all(u.reason for _rel, u in run.unplaced)
    code, out = _main(root, capsys)
    assert code == 0
    assert (
        "[cap-citation-rewrite] not resolved: docs/how-to/broken.md:1: `spec-pyforge-steward CAP-999`: the map has no row for spec-pyforge-steward:CAP-999"
        in out
    )
    assert (
        out[-1]
        == "[cap-citation-rewrite] citations before: 5 = written 4 + not resolved 1; 6 file(s) the list sets aside"
    )


def test_list_prints_each_file_with_its_judgment(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    code, out = _main(_tree(tmp_path), capsys, "--list")
    assert code == 0
    assert "live\t3\tdocs/how-to/page.md" in out
    assert (
        "dated\t1\tdocs/how-to/old.md\ta planted page the list calls a dated record"
        in out
    )
    assert any(
        line.startswith("dated\t2\tdocs/dreams/pyforge-steward.md\t") for line in out
    )


def test_the_dated_rules_cover_a_dream_a_memlog_a_retro_an_archive_and_a_dated_name(
    tmp_path: Path,
) -> None:
    judgments = m.load_judgments(_repo(tmp_path, {}))
    for rel in (
        "docs/dreams/pyforge-steward.md",
        "a/b/.memlog.md",
        ".memlog.md",
        "x/retros/r.md",
        "archive/a/b.md",
        "_bmad-output/x/archive-v6/plan.md",
        "CHANGELOG.md",
        "pkg/CHANGELOG.md",
        ".steward/estate-refresh/2026-10-14.json",
        "docs/2026-10-14-note.md",
        "notes-2026-10-14/x.md",
    ):
        assert judgments.of(rel).judged == "dated", rel
    for rel in (
        "docs/how-to/page.md",
        "src/pkg/retro_notes.py",
        ".agents/memory/feedback/x.md",
    ):
        assert judgments.of(rel).judged == "live", rel


MEMORY_RECORDS = (
    ".agents/memory/project/2026-09-29-operator-ruling-a-test-only-cfe-fix-that-was-alre.md",
    ".agents/memory/project/2026-11-06-operator-rulings-on-wiring-the-seven-start-tools.md",
)
COPIED_FIXTURE = "src/shared/packages/pyforge-doctor/tests/fixtures/chain/resolution-lines-7782858300.txt"


def test_a_team_memory_record_whose_name_holds_a_date_is_live(tmp_path: Path) -> None:
    """A date in a record's slug names the day of its ruling, not a dated record: the record is live memory."""
    judgments = m.load_judgments(_repo(tmp_path, {}))
    for rel in (*MEMORY_RECORDS, ".agents/memory/feedback/since-epic-2026-12-03-x.md"):
        assert judgments.of(rel).judged == "live", rel
    for rel in (
        "docs/2026-10-14-note.md",
        "archive/.claude/memory/project/2026-09-25-x.md",
    ):
        assert judgments.of(rel).judged == "dated", rel


def test_the_real_list_judges_the_two_dated_memory_records_live_and_the_copied_fixture_dated() -> (
    None
):
    judgments = m.load_judgments(REPO_ROOT)
    for rel in MEMORY_RECORDS:
        assert judgments.of(rel).judged == "live", rel
    assert judgments.of(COPIED_FIXTURE).judged == "dated"
    assert (REPO_ROOT / COPIED_FIXTURE).is_file()


def test_an_exact_dated_entry_wins_over_the_live_glob() -> None:
    judgments = m.Judgments(
        dated={".agents/memory/project/2026-01-01-x.md": "a dated one"},
        elsewhere={},
        kept={},
        live={".agents/memory/**/*.md": "team memory"},
    )
    assert judgments.of(".agents/memory/project/2026-01-01-x.md").judged == "dated"
    assert judgments.of(".agents/memory/project/2026-01-02-y.md").judged == "live"


def test_a_list_entry_without_a_reason_cannot_run(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _repo(tmp_path, {"docs/a.md": "x\n"}, kept={"docs/a.md": " "})
    code = m.main(["--root", str(root)])
    assert code == 2
    assert "carries no reason" in capsys.readouterr().err


def test_it_reads_every_qualified_form_marshal_s_citation_check_reads(
    tmp_path: Path,
) -> None:
    """The rewrite agrees with marshal Story 139.19's check: each qualified citation that check's pattern finds, with a
    qualifier the table lists, is one the rewrite writes or lists."""
    forms = _forms(tmp_path)
    text = (
        "a spec-pyforge-steward:CAP-7 b spec-pyforge-steward CAP-195 c fnd:CAP-12 d pyforge-steward:CAP-197 "
        "e pap:CAP-1 f spec-python-foundry-cutover CAP-12 g spec-pyforge-steward CAP-999 h hub:CAP-3 i fnd CAP-12"
    )
    expected = [
        f"{q}{sep}CAP-{n}"
        for q, sep, n in ad_citation_check._CAP_QUALIFIED_CITE.findall(text)
        if q in forms.qualifier_prefix
        and not (sep == " " and not q.startswith("spec-"))
    ]
    plan = m.plan_text("docs/a.md", text, forms)
    read = [c.form for c in plan.changes if c.kind == "qualified"] + [
        u.form for u in plan.unplaced if u.kind == "qualified"
    ]
    assert len(expected) == 7
    assert read == expected
