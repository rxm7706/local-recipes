"""``scripts/fleet_scan.py`` reads the ticket tree and dates the chain's stages from it (marshal Story 139.14).

MARSHL-CAP-60 (amended 2026-12-06 and 2026-12-07): ``_stage_globs`` finds each stage of a chain in its
station's initiative, through ``pyforge.core.planning_store``; a station's stories and their statuses come from
``pyforge.core.ticket_tree`` and are counted through marshal's one status table (Story 139.11), so ``built`` is a
count of its own and in no ``done`` total (operator ruling 2026-12-07 (aw): 'Its own count, never done
(Recommended)'); the scan derives which stages are files of their own and reports a stage that shares its files with
an earlier one as merged, never as missing (ruling (al): 'Only where both ends are files (Recommended)'); and it reads
every initiative ``planning_store.initiatives()`` names, the guild's among them (ruling (ai): 'A ninth initiative
(Recommended)').

The stores are built with the testing kit (``pyforge.testing_kit.ticket_store``) under ``tmp_path``, the scan pointed
at them the way Doctor's chain-layers audit points it (``REPO_ROOT`` and the two Dream folders); one test reads the
converted tree itself. The script is loaded the way ``test_fleet_scan_archive.py`` loads it.
"""

from __future__ import annotations

import importlib.util
import itertools
import sys
from pathlib import Path
from types import ModuleType

import pytest
from pyforge.core import planning_store
from pyforge.testing_kit import ticket_store as kit

_REPO_ROOT = Path(__file__).resolve().parents[2]
_SCAN = _REPO_ROOT / "scripts" / "fleet_scan.py"
_NAMES = itertools.count()

pytestmark = pytest.mark.skipif(not _SCAN.is_file(), reason="scripts/fleet_scan.py required")

#: The stages the store holds for a station, each dated by the fixture below (created, updated).
_PLANTED = {
    "spec": ("2026-03-01", "2026-03-02"),
    "research": ("2026-01-05", "2026-01-05"),
    "brief": ("2026-01-10", "2026-01-10"),
    "prd": ("2026-01-20", "2026-01-20"),
    "arch": ("2026-02-01", "2026-02-01"),
    "epics": ("2026-02-10", "2026-02-11"),
    "retro": ("2026-04-01", "2026-04-01"),
}
_REQUIREMENTS = "## Requirements\n\n- R1 (FR-1): the scan reads the store\n"


def _load(monkeypatch: pytest.MonkeyPatch) -> ModuleType:
    name = f"_fleet_scan_ticket_tree_{next(_NAMES)}"
    spec = importlib.util.spec_from_file_location(name, _SCAN)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    # The script prepends its own scripts/ dir to sys.path at import time.
    monkeypatch.setattr(sys, "path", list(sys.path))
    monkeypatch.setitem(sys.modules, name, module)
    spec.loader.exec_module(module)
    return module


def _rows(monkeypatch: pytest.MonkeyPatch, root: Path) -> dict[str, dict]:
    """``scan_fleet``'s rows by chain slug, the scan pointed at ``root``, which holds atlas's Dream."""
    dream = root / "docs" / "dreams" / "pyforge-atlas.md"
    dream.parent.mkdir(parents=True, exist_ok=True)
    dream.write_text("---\ntitle: atlas\ntype: dream\nowner: atlas\nstatus: realized\n---\n", encoding="utf-8")
    fs = _load(monkeypatch)
    monkeypatch.setattr(fs, "REPO_ROOT", root)
    monkeypatch.setattr(fs, "DREAMS_DIR", root / "docs" / "dreams")
    monkeypatch.setattr(fs, "ARCHIVE_DREAMS_DIR", root / "archive" / "docs" / "dreams")
    return {row["slug"]: row for row in fs.scan_fleet({}, None)["rows"]}


def _dated(created: str, updated: str, text: str = "") -> str:
    return f"---\ncreated: {created}\nupdated: {updated}\n---\n\n{text}"


def _epic(*statuses: str) -> kit.Epic:
    created, updated = _PLANTED["epics"]
    entries = [kit.Entry(n, f"story {n}", plan=kit.Plan(status)) for n, status in enumerate(statuses, start=1)]
    return kit.Epic(1, "First", entries=entries, frontmatter={"created": created, "updated": updated})


def _station(*, spec_folder: bool = True, prd: bool = True, requirements: bool = True) -> kit.Initiative:
    """Atlas's initiative with each store stage but the gates dated as ``_PLANTED`` says."""
    files = {
        "domain-x-research-2026-01-05/domain-x-research-2026-01-05.md": "# research\n",
        "brief-pyforge-atlas-2026-01-10/brief-pyforge-atlas-2026-01-10.md": "# brief\n",
        "architecture-pyforge-atlas-2026-02-01/architecture-pyforge-atlas-2026-02-01.md": "# spine\n",
        "retros/epic-1-retro-2026-04-01.md": "# retro\n",
    }
    if prd:
        files["prd-pyforge-atlas-2026-01-20/prd-pyforge-atlas-2026-01-20.md"] = "# prd\n"
    if spec_folder:
        files["spec-pyforge-atlas/SPEC.md"] = _dated(*_PLANTED["spec"])
        files["spec-pyforge-atlas/.memlog.md"] = _dated(*_PLANTED["spec"], "- (decision) a contract line\n")
    created, updated = _PLANTED["spec"]
    return kit.Initiative(
        "atlas",
        epics=[_epic("done", "built", "in-progress")],
        frontmatter={"created": created, "updated": updated},
        body=_REQUIREMENTS if requirements else "",
        files=files,
    )


def test_each_stage_of_the_store_is_dated_and_a_stage_with_no_file_is_named(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    kit.build_store(tmp_path, [_station()])
    row = _rows(monkeypatch, tmp_path)["pyforge-atlas"]
    assert {st: (row["stages"][st], row["updatedAt"][st]) for st in _PLANTED} == _PLANTED
    # No readiness report or PRD validation in the fixture: the gates stage has no file and is a gap.
    assert row["stages"]["gates"] == ""
    assert "gates" in row["gaps"]
    # The sprint ledger is gone: the ticket tree's own breakdowns hold the statuses, one stage with the epics.
    assert row.get("merged") == {"sprint": "epics"}
    assert "sprint" not in row["gaps"]
    assert (row["stages"]["sprint"], row["updatedAt"]["sprint"]) == _PLANTED["epics"]


def test_a_built_story_is_counted_as_built_and_in_no_done_count(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    kit.build_store(tmp_path, [_station()])
    row = _rows(monkeypatch, tmp_path)["pyforge-atlas"]
    assert row["progress"] == "1/3"
    stories = row.get("stories") or {}
    assert [stories.get(k) for k in ("total", "done", "built", "inFlight")] == [3, 1, 1, 1]


def test_one_ticket_holding_the_spec_and_the_prd_is_one_stage_reported_merged(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """After the fold the Spec is the initiative ticket; with no PRD file of its own, the ticket holds the PRD too."""
    kit.build_store(tmp_path, [_station(spec_folder=False, prd=False)])
    row = _rows(monkeypatch, tmp_path)["pyforge-atlas"]
    assert row.get("merged") == {"prd": "spec", "sprint": "epics"}
    assert "prd" not in row["gaps"]
    assert row["stages"]["prd"] == row["stages"]["spec"] == _PLANTED["spec"][0]


def test_a_ticket_with_no_requirement_lines_leaves_the_prd_a_gap(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    kit.build_store(tmp_path, [_station(spec_folder=False, prd=False, requirements=False)])
    row = _rows(monkeypatch, tmp_path)["pyforge-atlas"]
    assert "prd" in row["gaps"]
    assert row.get("merged") == {"sprint": "epics"}


def test_every_initiative_the_store_names_is_a_row_the_guild_with_what_it_holds(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    created, updated = _PLANTED["spec"]
    guild = kit.Initiative("guild", frontmatter={"created": created, "updated": updated})
    others = [kit.Initiative(name) for name in planning_store.initiatives() if name not in {"atlas", "guild"}]
    kit.build_store(tmp_path, [_station(), *others, guild])
    rows = _rows(monkeypatch, tmp_path)
    stations = {f"pyforge-{name}" for name in planning_store.initiatives() if name != "guild"}
    assert stations | {"guild"} <= set(rows)
    row = rows["guild"]
    assert (row["project"], row["owner"]) == ("guild", "guild")
    # The guild initiative holds its ticket and no tickets: its Spec stage is dated, and it counts no stories.
    assert (row["stages"]["spec"], row["updatedAt"]["spec"]) == _PLANTED["spec"]
    assert all(row["stages"][st] == "" for st in ("research", "brief", "prd", "arch", "epics", "retro"))
    assert row["progress"] == ""


def test_the_converted_tree_dates_every_stage_with_files_for_each_initiative(monkeypatch: pytest.MonkeyPatch) -> None:
    """The real store: a row for each of the eight stations and the guild, each stage that has files dated."""
    fs = _load(monkeypatch)
    rows = {row["slug"]: row for row in fs.scan_fleet({}, None)["rows"]}
    # A station's row is its `pyforge-<station>` chain; the guild's is named as `planning_store` names it.
    expected = [name if name == "guild" else f"pyforge-{name}" for name in planning_store.initiatives()]
    assert set(expected) <= set(rows)
    undated = {}
    for project in expected:
        row = rows[project]
        globs = fs._stage_globs(project, project, True)
        holding = [st for st in fs.FLEET_STAGES if st != "verify" and fs._resolve(globs[st])]
        # A stage dated by what its files say (`_CONTENT_DATED`) has no update date when only a root commit touched
        # them: a root commit holds the tree and dates nothing (the repository was reset to one commit on 2026-12-20).
        # It is still reached, which is what a stage with files must be.
        undated[project] = [
            st
            for st in holding
            if not row["stages"][st] or (not row["updatedAt"][st] and st not in fs._CONTENT_DATED)
        ]
        assert row["stages"]["spec"], f"{project}: the Spec stage has no file"
    assert undated == dict.fromkeys(expected, [])
