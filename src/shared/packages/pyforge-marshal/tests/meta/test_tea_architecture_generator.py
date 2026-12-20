"""Story 19.1 — one generator produces every station's test-architecture.md.

Locks FR-129 / FR-132 / CAP-2:
* fleet smoke — all eight stations render without TBD
* fixture station — TBD hard-fail, idempotence, tests-moved delta

Marshal Story 139.16 (TEST-CAP-2, amended 2026-12-06 and 2026-12-07): the generator is
``scripts/bmad_tea_playwright.py``; it reads a station's tickets from its initiative through
``pyforge.core.ticket_tree``, each ticket's declared surface from its story file and else from its plan, and writes
``test-architecture.md`` into the initiative folder. Every fixture store is built with the testing kit's
``ticket_store`` (TEST-CAP-8); a frontmatter form the kit does not write (a block list) is
read from text the case writes itself.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest
from pyforge.core import planning_store, ticket_tree
from pyforge.testing_kit.ticket_store import Entry, Epic, Initiative, Plan, build_store

# Story 116.2 (MARSHL-CAP-305): this module reads the repository outside this package, so it runs in
# the live-tree half; it finds the repository root when a test runs, never at import, so the module imports off
# the tree (the package half collects it before the marker deselects it).
pytestmark = pytest.mark.live_tree


def _repo_root() -> Path:
    # meta → tests → package → packages → shared → src → repo
    return Path(__file__).resolve().parents[6]


STATIONS = (
    "herald",
    "marshal",
    "atlas",
    "warden",
    "mason",
    "doctor",
    "scribe",
    "steward",
)

SURFACED = "src/shared/packages/pyforge-scribe/tests/unit/test_capture.py"
PLANNED = "src/shared/packages/pyforge-scribe/tests/unit/test_wiring_paths.py"


def _load_generator():
    spec = importlib.util.spec_from_file_location(
        "bmad_tea_playwright", _repo_root() / "scripts" / "bmad_tea_playwright.py"
    )
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def tea():
    return _load_generator()


def _initiative(slug: str) -> Initiative:
    return Initiative(
        slug,
        epics=(
            Epic(
                1,
                "Capture",
                entries=(
                    Entry(1, "Package scaffold", v6_key="1-1-package-scaffold", plan=Plan("done")),
                    Entry(2, "Wiring", v6_key="1-2-wiring", story={}),
                ),
            ),
        ),
    )


def _station_tree(tmp_path: Path, *, slug: str = "scribe", initiatives: tuple[Initiative, ...] | None = None) -> Path:
    """A kit-built store holding ``slug``'s initiative (or ``initiatives``) and the guild's, and the station's tests."""
    build_store(tmp_path, initiatives if initiatives is not None else (_initiative(slug), Initiative("guild")))
    tests = tmp_path / "src" / "shared" / "packages" / f"pyforge-{slug}" / "tests" / "unit"
    tests.mkdir(parents=True)
    (tests / "test_capture.py").write_text("def test_ok():\n    assert True\n", encoding="utf-8")
    (tests / "test_1_1_scaffold.py").write_text("def test_scaffold():\n    assert True\n", encoding="utf-8")
    return tmp_path


def _matrix(text: str) -> dict[str, str]:
    """The Story Coverage Matrix's rows: reference -> linked-files cell."""
    section = text.split("## Story Coverage Matrix", 1)[1].split("\n## ", 1)[0]
    rows = [line.split("|") for line in section.splitlines() if line.startswith("|")][2:]
    return {cells[1].strip(): cells[3].strip() for cells in rows}


def test_fixture_station_generates_without_tbd(tea, tmp_path: Path):
    root = _station_tree(tmp_path)
    result = tea.generate_station(root, "pyforge-scribe")
    text = result.output_path.read_text(encoding="utf-8")
    assert "TBD" not in text
    assert result.story_count == 2
    assert result.test_file_count == 2
    assert "generator: bmad_tea_playwright.py" in text
    assert "1.1" in text and "1.2" in text


def test_tbd_in_document_is_hard_fail(tea):
    with pytest.raises(ValueError, match="TBD"):
        tea.assert_no_tbd("Target Stories: TBD\n", project="pyforge-scribe")


def test_idempotent_on_unchanged_tree(tea, tmp_path: Path):
    root = _station_tree(tmp_path)
    first = tea.generate_station(root, "pyforge-scribe")
    a = first.output_path.read_bytes()
    second = tea.generate_station(root, "pyforge-scribe")
    b = second.output_path.read_bytes()
    assert a == b


def test_document_changes_when_tests_moved(tea, tmp_path: Path):
    root = _station_tree(tmp_path)
    before = tea.generate_station(root, "pyforge-scribe").output_path.read_bytes()
    new_test = root / "src" / "shared" / "packages" / "pyforge-scribe" / "tests" / "unit" / "test_1_2_wiring.py"
    new_test.write_text("def test_wiring():\n    assert True\n", encoding="utf-8")
    after = tea.generate_station(root, "pyforge-scribe").output_path.read_bytes()
    assert before != after
    assert b"test_1_2_wiring.py" in after


def test_fleet_smoke_all_eight_paths_exist_without_tbd(tea):
    """Live-tree smoke: every station's initiative renders without TBD.

    Prefers reading committed outputs after a real run; also validates the
    generator can dry-run each station without TBD.
    """
    for slug in STATIONS:
        project = f"pyforge-{slug}"
        result = tea.generate_station(_repo_root(), project, dry_run=True)
        assert result.story_count >= 1
        # dry-run still builds the document internally via generate_station —
        # re-render to inspect
        station = tea.load_station(_repo_root(), project)
        doc = tea.render_document(station, _repo_root())
        tea.assert_no_tbd(doc, project=project)
        out = tea.output_path(_repo_root(), project)
        # A committed document may predate the last run; either way no TBD allowed
        # once generated content is present with our generator marker.
        if out.is_file():
            text = out.read_text(encoding="utf-8")
            if "generator: bmad_tea_playwright.py" in text:
                assert "TBD" not in text


def test_story_links_keep_the_bounded_token_rule(tea):
    """Marshal Story 127.1 (TEST-CAP-2): story links are matched on whole ``_``-separated
    parts of the stem, not by one compiled pattern per story and file (342,612 for marshal, 95% of its render).
    Every case gives what the old bounded regex gave."""
    import itertools
    import re

    stories = [tea.Story(id=sid, title="t") for sid in ("1.1", "1.2", "11.1", "19.1", "2", "117.25", "3.4a")]
    stems = [
        "test_1_2_wiring",
        "test_story_19_1_scope",
        "test_11_1_only",
        "test_x_1_1",
        "test_1_1",
        "test-1-2-hyphens",
        "test_2",
        "test_21_x",
        "test_117_25_durations",
        "test_1_17_25",
        "test_3_4a_letter",
        "test__1_1__double",
        "conftest",
    ]

    def old_rule(stem: str) -> list[str]:
        stem = stem.lower().replace("-", "_")
        return [
            s.id
            for s in stories
            if re.search(rf"(?:^|_)(?:story_)?{re.escape(s.id.lower().replace('.', '_'))}(?:_|$)", stem)
        ]

    for stem in stems:
        assert tea._stories_linked_to_test(Path(f"{stem}.py"), stories) == old_rule(stem), stem
    assert tea._stories_linked_to_test(Path("test_11_1_only.py"), stories) == ["11.1"]
    assert list(itertools.chain.from_iterable(old_rule(s) for s in stems))  # the table links something


def test_stations_constant_is_the_eight_smiths(tea):
    assert tea.STATIONS == STATIONS


# -- marshal Story 139.16: the initiative is the source ------------------------------------------------------------


def test_the_matrix_lists_every_ticket_of_the_initiative_and_lands_in_its_folder(tea, tmp_path: Path):
    """The tickets come from the initiative's tree, the document lands in the initiative folder, and an entry with
    neither a story file nor a plan (``planned``) is a row too."""
    root = tmp_path
    scribe = Initiative(
        "scribe",
        epics=(
            Epic(1, "Capture", entries=(Entry(1, "Package scaffold", plan=Plan("done")), Entry(2, "Wiring"))),
            Epic(7, "Recall", entries=(Entry(3, "Recall by topic", story={}),)),
        ),
    )
    _station_tree(root, initiatives=(scribe, Initiative("guild")))
    result = tea.generate_station(root, "pyforge-scribe")
    assert result.output_path == planning_store.initiative_dir(root, "scribe") / "test-architecture.md"
    assert sorted(_matrix(result.output_path.read_text(encoding="utf-8"))) == ["1.1", "1.2", "7.3"]
    assert result.story_count == 3


def test_a_story_file_surface_links_its_test_files_before_the_plan_s(tea, tmp_path: Path):
    """Operator ruling 2026-12-07 (ag): an unstarted ticket declares its surface in its story file's frontmatter, so
    the generator reads it there first; the plan's surface is read only where the story file declares none."""
    root = tmp_path
    scribe = Initiative(
        "scribe",
        epics=(
            Epic(
                1,
                "Capture",
                entries=(
                    Entry(
                        1,
                        "Declared twice",
                        story={"surface": [SURFACED]},
                        plan=Plan("in-progress", {"surface": [PLANNED]}),
                    ),
                    Entry(2, "Declared in the plan only", story={}, plan=Plan("done", {"surface": [PLANNED]})),
                    Entry(3, "Finished before the move", plan=Plan("done", {"surface": [SURFACED, "src/x.py"]})),
                    Entry(4, "Declares nothing", story={}),
                ),
            ),
        ),
    )
    _station_tree(root, initiatives=(scribe, Initiative("guild")))
    (root / PLANNED).write_text("def test_paths():\n    assert True\n", encoding="utf-8")
    matrix = _matrix(tea.generate_station(root, "pyforge-scribe").output_path.read_text(encoding="utf-8"))
    # 1.1 is also linked by name (test_1_1_scaffold.py); the surface adds its file and the plan's adds nothing.
    assert f"`{SURFACED}`" in matrix["1.1"] and PLANNED not in matrix["1.1"]
    assert matrix["1.2"] == f"`{PLANNED}`"
    assert matrix["1.3"] == f"`{SURFACED}`"  # src/x.py is no test file of the inventory
    assert matrix["1.4"] == "none observed"


def test_the_surface_feeds_the_fingerprint(tea, tmp_path: Path):
    root = _station_tree(tmp_path)
    before = tea.load_station(root, "pyforge-scribe").fingerprint
    (root / PLANNED).write_text("def test_paths():\n    assert True\n", encoding="utf-8")
    moved = tea.load_station(root, "pyforge-scribe").fingerprint
    assert moved != before  # a new test file
    plan = next(root.rglob("story-package-scaffold-plan.md"))
    plan.write_text(
        plan.read_text(encoding="utf-8").replace('status: "done"', f'status: "done"\nsurface: ["{PLANNED}"]'),
        encoding="utf-8",
    )
    assert tea.load_station(root, "pyforge-scribe").fingerprint != moved


@pytest.mark.parametrize(
    ("block", "expected"),
    [
        ('surface: ["a/b.py", "c/d.py"]\n', ("a/b.py", "c/d.py")),
        ("surface: ['a/b.py', c/d.py]\n", ("a/b.py", "c/d.py")),
        ("surface:\n  - 'a/b.py'\n  - c/d.py   # a comment\ncontext: []\n", ("a/b.py", "c/d.py")),
        ('surface:\n- "a/b.py"\n\ncontext:\n  - e.md\n', ("a/b.py",)),
        ("surface: []\n", ()),
        ("context:\n  - e.md\n", ()),
    ],
)
def test_the_surface_is_read_as_a_flow_or_a_block_list(tea, tmp_path: Path, block: str, expected: tuple[str, ...]):
    """The kit writes flow lists; the plans the conversion carried hold block lists too (437 of 468 that declare one,
    counted 2026-12-12), with quoted and bare items and trailing comments."""
    path = tmp_path / "story-x-plan.md"
    path.write_text(f"---\ntitle: 'x'\ntype: chore\nticket: 1\n{block}status: done\n---\n\nbody\n", encoding="utf-8")
    scalars, surface = tea.read_frontmatter(path)
    assert surface == expected
    assert scalars["ticket"] == "1" and scalars["status"] == "done"


def test_the_guild_gets_no_matrix_while_it_holds_no_story(tea, tmp_path: Path, monkeypatch, capsys):
    root = _station_tree(tmp_path)
    monkeypatch.setattr(tea, "STATIONS", ("scribe",))
    assert tea.main(["--repo-root", str(root), "--all"]) == 0
    out = capsys.readouterr().out
    assert "skipped guild" in out
    assert not tea.output_path(root, "guild").exists()
    assert tea.output_path(root, "pyforge-scribe").is_file()
    assert tea.main(["--repo-root", str(root), "--all", "--check"]) == 0
    assert "OK guild: holds no story" in capsys.readouterr().out


def test_the_guild_gets_a_matrix_once_it_holds_a_story(tea, tmp_path: Path, monkeypatch):
    root = _station_tree(
        tmp_path,
        initiatives=(
            _initiative("scribe"),
            Initiative("guild", epics=(Epic(1, "Governance", entries=(Entry(1, "Fold a Spec", story={}),)),)),
        ),
    )
    monkeypatch.setattr(tea, "STATIONS", ("scribe",))
    assert tea.main(["--repo-root", str(root), "--all"]) == 0
    assert "| 1.1 |" in tea.output_path(root, "guild").read_text(encoding="utf-8")


def test_a_station_whose_initiative_holds_no_ticket_is_refused(tea, tmp_path: Path):
    build_store(tmp_path, (Initiative("scribe"), Initiative("guild")))
    with pytest.raises(ValueError, match="refusing to emit a placeholder"):
        tea.generate_station(tmp_path, "pyforge-scribe")


# -- marshal Story 139.16, sent back by its review (2026-12-12): four rules no case held ---------------------------


def _risk_lines(text: str) -> dict[str, list[str]]:
    """The Risk Assessment's items by level: ``high``, ``medium``, ``low`` -> the ``- `` lines under each heading."""
    section = text.split("## Risk Assessment", 1)[1].split("\n## ", 1)[0]
    levels: dict[str, list[str]] = {}
    for block in section.split("### ")[1:]:
        heading, _, body = block.partition("\n")
        levels[heading.split("-", 1)[0].lower()] = [line for line in body.splitlines() if line.startswith("- ")]
    return levels


def test_the_document_names_each_epic_by_the_title_its_table_gives(tea, tmp_path: Path):
    """The reader's rows carry no epic title, so the generator reads each from the initiative's ``[[epic]]`` table;
    the document names every epic by its number and that title, and the title places the epic's risk."""
    scribe = Initiative(
        "scribe",
        epics=(
            Epic(1, "Capture", entries=(Entry(1, "Package scaffold", story={}),)),
            Epic(12, "Security review of recall", entries=(Entry(1, "Read the store", story={}),)),
        ),
    )
    root = _station_tree(tmp_path, initiatives=(scribe, Initiative("guild")))
    risk = _risk_lines(tea.generate_station(root, "pyforge-scribe").output_path.read_text(encoding="utf-8"))
    assert risk["high"] == ["- Epic 12: Security review of recall"]
    assert risk["medium"] == ["- Epic 1: Capture"]


def test_the_matrix_rows_sort_by_number_not_as_text(tea, tmp_path: Path):
    """The rows follow the tickets' numbers, whatever the table's order: epic 9 before epic 10, entry 9.2 before
    9.10. Read as text, 10.1 and 9.10 would come first."""
    scribe = Initiative(
        "scribe",
        epics=(
            Epic(10, "Later", entries=(Entry(1, "Ten one", story={}),)),
            Epic(9, "Earlier", entries=(Entry(10, "Nine ten", story={}), Entry(2, "Nine two", story={}))),
        ),
    )
    root = _station_tree(tmp_path, initiatives=(scribe, Initiative("guild")))
    text = tea.generate_station(root, "pyforge-scribe").output_path.read_text(encoding="utf-8")
    assert list(_matrix(text)) == ["9.2", "9.10", "10.1"]


@pytest.mark.parametrize("project", ["pyforge-scribe", "scribe"])
def test_project_writes_that_station_s_matrix_and_no_other(tea, tmp_path: Path, capsys, project: str):
    """The write form the team memory documents, ``--project pyforge-<station>`` without ``--check`` (and the short
    name), writes the named station's matrix into its initiative folder and no other initiative's."""
    root = _station_tree(tmp_path, initiatives=(_initiative("herald"), _initiative("scribe"), Initiative("guild")))
    assert tea.main(["--repo-root", str(root), "--project", project]) == 0
    written = tea.output_path(root, "pyforge-scribe")
    assert sorted(path.relative_to(root) for path in root.rglob("test-architecture.md")) == [written.relative_to(root)]
    assert f"wrote {written} (2 stories, 2 test files" in capsys.readouterr().out
    text = written.read_text(encoding="utf-8")
    assert "station: scribe" in text and "src/shared/packages/pyforge-scribe/tests/unit/test_capture.py" in text


def test_a_plan_that_names_its_story_file_by_stem_gives_that_ticket_its_surface(tea, tmp_path: Path):
    """A plan's ``ticket`` may name its story file's stem in place of the entry id; ``tickets.py`` and the reader
    join it so, and the generator joins it the same way and reads the plan's surface where the story file declares
    none."""
    scribe = Initiative(
        "scribe",
        epics=(
            Epic(
                1,
                "Capture",
                entries=(
                    Entry(1, "Package scaffold", story={}),
                    Entry(2, "Wiring", story={}, plan=Plan("done", {"ticket": "story-wiring", "surface": [PLANNED]})),
                ),
            ),
        ),
    )
    root = _station_tree(tmp_path, initiatives=(scribe, Initiative("guild")))
    (root / PLANNED).write_text("def test_paths():\n    assert True\n", encoding="utf-8")
    plan = next(root.rglob("story-wiring-plan.md"))
    assert 'ticket: "story-wiring"' in plan.read_text(encoding="utf-8")  # the stem, not the entry id
    assert {row.ref: row.status for row in ticket_tree.read_statuses(root, "scribe")}["1.2"] == "done"
    matrix = _matrix(tea.generate_station(root, "pyforge-scribe").output_path.read_text(encoding="utf-8"))
    assert matrix["1.2"] == f"`{PLANNED}`"


# -- the capability ids a title cites: the prefixed id the move uses (operator ruling (ch)) -------------------------

ID_MAP = """\
schema: "pyforge.capability-id-map/v1"
prefixes:
  - prefix: "SCRIBE"
    spec: "pyforge-scribe"
dated_forms:
capabilities:
  - id: "SCRIBE-CAP-12"
    spec: "pyforge-scribe"
    cited_as: ["spec-pyforge-scribe CAP-12", "spec-pyforge-scribe:CAP-12", "pyforge-scribe:CAP-12"]
  - id: "SCRIBE-CAP-13"
    spec: "pyforge-scribe"
    cited_as: ["spec-pyforge-scribe CAP-13", "spec-pyforge-scribe:CAP-13", "pyforge-scribe:CAP-13"]
  - id: "CUTOVR-CAP-11"
    spec: "python-foundry-cutover"
    cited_as: ["spec-python-foundry-cutover CAP-11", "spec-python-foundry-cutover:CAP-11", "fnd:CAP-11"]
"""


def _cited_store(tmp_path: Path, *, id_map: str | None = ID_MAP) -> Path:
    """A kit-built scribe store whose epic and ticket titles cite capabilities in each form a v6 title took, and the
    id map at the repository's path for it when ``id_map`` is given."""
    scribe = Initiative(
        "scribe",
        epics=(
            Epic(
                1,
                "Recall (spec-pyforge-scribe CAP-12 and CAP-13; fnd:CAP-11)",
                entries=(
                    Entry(1, "Read under spec-pyforge-scribe CAP-12", story={}),
                    Entry(2, "Bare CAP-12; SCRIBE-CAP-12; spec-nobody CAP-12; spec-pyforge-scribe CAP-99", story={}),
                ),
            ),
        ),
    )
    root = _station_tree(tmp_path, initiatives=(scribe, Initiative("guild")))
    if id_map is not None:
        (root / "docs" / "foundry").mkdir(parents=True)
        (root / "docs" / "foundry" / "capability-id-map.yaml").write_text(id_map, encoding="utf-8")
    return root


def test_a_title_cites_each_capability_by_its_prefixed_id(tea, tmp_path: Path):
    """The epic table and the tickets carry the v6 titles, whose ``spec-<slug> CAP-n`` and ``<qualifier>:CAP-n``
    citations the move wrote as ``<PREFIX>-CAP-n`` (the id map's ``cited_as``); the generator writes the document's
    titles the same way, qualifier kept, a continued id (``and CAP-13``) read through its head, so regenerating a
    matrix does not turn the prefixed ids back to bare ones."""
    text = tea.generate_station(_cited_store(tmp_path), "pyforge-scribe").output_path.read_text(encoding="utf-8")
    assert "- Epic 1: Recall (spec-pyforge-scribe SCRIBE-CAP-12 and SCRIBE-CAP-13; fnd:CUTOVR-CAP-11)" in text
    assert "| 1.1 | Read under spec-pyforge-scribe SCRIBE-CAP-12 |" in text


def test_a_citation_the_map_cannot_place_stays_as_written(tea, tmp_path: Path):
    """A bare id (its Spec unknowable from the title: epic 34's ``CAP-19`` is the unifying Spec's, not the station's),
    an id already prefixed, a qualifier the map does not know and a number its Spec does not define are all left."""
    text = tea.generate_station(_cited_store(tmp_path), "pyforge-scribe").output_path.read_text(encoding="utf-8")
    assert "| 1.2 | Bare CAP-12; SCRIBE-CAP-12; spec-nobody CAP-12; spec-pyforge-scribe CAP-99 |" in text
    assert "SCRIBE-SCRIBE" not in text


def test_a_tree_with_no_id_map_keeps_its_titles_as_written(tea, tmp_path: Path):
    text = tea.generate_station(_cited_store(tmp_path, id_map=None), "pyforge-scribe").output_path.read_text(
        encoding="utf-8"
    )
    assert "- Epic 1: Recall (spec-pyforge-scribe CAP-12 and CAP-13; fnd:CAP-11)" in text


def test_an_id_map_that_cannot_be_read_stops_the_run(tea, tmp_path: Path):
    """A map whose ``cited_as`` is no list (or holds no row) is a failed run, never a document with bare ids."""
    root = _cited_store(
        tmp_path, id_map=ID_MAP.replace('cited_as: ["spec-pyforge-scribe CAP-12"', "cited_as: [spec-pyforge-scribe")
    )
    with pytest.raises(ValueError, match="capability-id-map.yaml"):
        tea.generate_station(root, "pyforge-scribe")
    empty = tmp_path / "empty"
    empty.mkdir()
    root = _cited_store(empty, id_map='schema: "x"\ncapabilities:\n')
    with pytest.raises(ValueError, match="capability-id-map.yaml"):
        tea.generate_station(root, "pyforge-scribe")


def test_the_steward_matrix_cites_by_prefixed_id(tea):
    """Live tree: steward's epic table still carries v6 titles such as ``(STEWRD-CAP-159)``; the document
    the generator renders names the capability ``STEWRD-CAP-159``, as the matrix the move committed did."""
    station = tea.load_station(_repo_root(), "pyforge-steward")
    doc = tea.render_document(station, _repo_root())
    assert "(spec-pyforge-steward STEWRD-CAP-159)" in doc
    assert "spec-pyforge-steward CAP-" not in doc
