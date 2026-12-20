"""Story 43.5 (HERALD-CAP-61): the measurer becomes a producer.

``docs-site/scripts/verify_claims.py --emit`` (Story 43.7 moved it beside the generator and retired its typed-value
compare with the ``site-verify`` advisory) writes what ``measure()`` counts for every ``check:`` key the dossier uses
(AC6), refusing an unknown key or a missing package by name. Story 51.1 (CAP-46 amended 2026-11-10) adds the closed
keys that leave no dossier figure typed -- ``stories_epics`` from a station's sprint ledger, the hero's
``fleet_test_lines``, ``fleet_stories_epics`` and ``stations``, and ``rows`` for a table carrying ``check:
src_lines`` -- each refusal naming what it refuses. Story 74.2 (CAP-46 and CAP-60 amended 2026-12-06 and 2026-12-07)
counts them from each initiative's plan statuses: ``stories_built`` is a figure of its own, a ``built`` story is neither
done nor open, a ``dropped`` one is in no figure, a closed epic is one whose own file reads ``done``, and the hero's
fleet figure is summed over every initiative the program holds. Every case measures a fixture tree with known counts,
never this repository."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
import yaml
from pyforge.core import planning_store
from pyforge.testing_kit import ticket_store as kit

# Story 52.1 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

REPO_ROOT = Path(__file__).resolve().parents[6]
VERIFY = REPO_ROOT / "docs-site" / "scripts" / "verify_claims.py"

#: station -> (source lines, source files, test lines, Python floor) of its fixture package
COUNTS = {"atlas": (41234, 3, 400, "3.13"), "mason": (52345, 2, 7000, "3.14")}


def _tree(tmp_path: Path, *, atlas_check: str = "src_lines", measured: bool = True) -> tuple[Path, Path]:
    """A fixture tree with two station packages and a dossier whose typed values are stale on purpose."""
    root = tmp_path / "tree"
    for station, (src, files, tests, floor) in COUNTS.items():
        pkg = root / "src" / "shared" / "packages" / f"pyforge-{station}"
        for n in range(files):
            path = pkg / "src" / station / f"m{n}.py"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("x = 1\n" * (src - files + 1 if n == 0 else 1), encoding="utf-8")
        (pkg / "tests").mkdir(parents=True)
        (pkg / "tests" / "test_m.py").write_text("y = 2\n" * tests, encoding="utf-8")
        (pkg / "pyproject.toml").write_text(f'[project]\nrequires-python = ">={floor}"\n', encoding="utf-8")

    def section(sid: str, stats: list[dict]) -> dict:
        out = {"id": sid, "kind": "station", "blocks": [{"type": "stats", "stats": stats}]}
        return {**out, "measured": "2026-10-14"} if measured else out

    doc = {
        "title": "Fixture dossier",
        "stats": [
            {"value": "~1K", "label": "Lines of source", "check": "fleet_src_lines"},
            {"value": "8", "label": "Stations"},
        ],
        "sections": [
            section(
                "atlas",
                [
                    {"value": "999", "label": "Lines · 9 files", "check": atlas_check},
                    {"value": "8 / 11", "label": "Pipelines"},
                ],
            ),
            section(
                "mason",
                [
                    {"value": "1", "label": "Source lines · 1 files", "check": "src_lines"},
                    {"value": "2", "label": "Test lines", "check": "test_lines"},
                    {"value": "py3.14", "label": "Floor", "check": "python_floor"},
                ],
            ),
            section("synthesis", [{"value": "17", "label": "Claims"}]),
        ],
    }
    content = tmp_path / "dossier.yml"
    content.write_text(yaml.safe_dump(doc, sort_keys=False, allow_unicode=True), encoding="utf-8")
    return root, content


def _run(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run([sys.executable, str(VERIFY), *args], capture_output=True, text=True, check=False)


def test_43_5_ac6_emit_writes_one_key_per_check_key_with_the_measured_values(tmp_path: Path) -> None:
    root, content = _tree(tmp_path)
    out = tmp_path / "measured.json"
    done = _run("--emit", str(out), "--root", str(root), "--content", str(content))
    assert done.returncode == 0, done.stderr
    measured = json.loads(out.read_text(encoding="utf-8"))
    assert set(measured) == {"src_lines", "test_lines", "python_floor", "fleet_src_lines"}
    assert measured["src_lines"] == {
        "atlas": {"value": "41,234", "files": 3},
        "mason": {"value": "52,345", "files": 2},
    }
    assert measured["test_lines"] == {"mason": {"value": "7,000"}}
    assert measured["python_floor"] == {"mason": {"value": "py3.14"}}
    assert measured["fleet_src_lines"] == {"fleet": {"value": "~94K"}}  # 41,234 + 52,345: the station sections' sum
    stdout = _run("--emit", "-", "--root", str(root), "--content", str(content))
    assert stdout.returncode == 0 and json.loads(stdout.stdout) == measured


@pytest.mark.parametrize(
    ("atlas_check", "named"),
    [("moons", "unknown check 'moons' in section 'atlas'"), ("src_lines", "section 'mason': no package")],
)
def test_43_5_ac6_an_unknown_key_or_a_missing_package_fails_naming_it(
    tmp_path: Path, atlas_check: str, named: str
) -> None:
    root, content = _tree(tmp_path, atlas_check=atlas_check)
    if atlas_check == "src_lines":
        for path in sorted((root / "src" / "shared" / "packages" / "pyforge-mason").rglob("*"), reverse=True):
            path.unlink() if path.is_file() else path.rmdir()
        (root / "src" / "shared" / "packages" / "pyforge-mason").rmdir()
    done = _run("--emit", "-", "--root", str(root), "--content", str(content))
    assert done.returncode == 2 and done.stdout == ""
    assert named in done.stderr


def test_43_7_emit_is_the_one_mode_and_a_bare_run_says_so() -> None:
    done = _run()
    assert done.returncode == 2 and "--emit" in done.stderr
    assert "def check(" not in VERIFY.read_text(encoding="utf-8")  # the typed-value compare retired with site-verify


# --- Story 51.1 (CAP-46 amended 2026-11-10): no dossier figure is typed --------------------------------------------

# Steward Story 165.11 (STEWRD-CAP-197): a station's counts come from its initiative's ticket tree, built here by the
# testing kit. Three stories and one epic done, beside what never counts as done: a backlog and a blocked story in an
# epic still open.
LEDGER = {
    1: [("first story", "done"), ("second story", "done"), ("third story", "done")],
    2: [("open story", "backlog"), ("held story", "blocked")],
}
#: Story 74.2: each fixture epic's own status, the one the ticket tree's script reports; an epic not named is open.
EPICS = {1: "done"}


def _entry(n: int, title: str, status: str) -> kit.Entry:
    """A ticket the conversion would write: a ``backlog`` one is a story file with no status, a ``planned`` one an
    entry with neither a story file nor a plan, any other a plan."""
    if status == "backlog":
        return kit.Entry(id=n, title=title, story={})
    if status == "planned":
        return kit.Entry(id=n, title=title)
    return kit.Entry(id=n, title=title, plan=kit.Plan(status=status))


def _epics(held: dict[int, list[tuple[str, str]]], statuses: dict[int, str]) -> tuple[kit.Epic, ...]:
    return tuple(
        kit.Epic(
            id=epic,
            title=f"Epic {epic}",
            entries=tuple(_entry(n, t, st) for n, (t, st) in enumerate(rows, 1)),
            frontmatter={"status": statuses.get(epic, "in-progress")},
        )
        for epic, rows in held.items()
    )


def _store(
    root: Path,
    ledger: dict[int, list[tuple[str, str]]] | None = None,
    epics: dict[int, str] | None = None,
    *,
    guild: dict[int, list[tuple[str, str]]] | None = None,
) -> None:
    """Each fixture station's initiative holds ``ledger`` (default ``LEDGER``) under the epic statuses ``epics``
    (default ``EPICS``); ``guild`` plants the program's ninth initiative, which no dossier section names."""
    held, statuses = (LEDGER if ledger is None else ledger), (EPICS if epics is None else epics)
    initiatives = [kit.Initiative(name=station, epics=_epics(held, statuses)) for station in COUNTS]
    if guild is not None:
        initiatives.append(kit.Initiative(name="guild", epics=_epics(guild, statuses)))
    kit.build_store(root, initiatives)


#: ``pyforge-core``'s fixture package: (source lines, source files)
CORE = (4321, 2)


def _core(root: Path) -> None:
    src, files = CORE
    for n in range(files):
        path = root / "src" / "shared" / "packages" / "pyforge-core" / "src" / "core" / f"m{n}.py"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("z = 3\n" * (src - files + 1 if n == 0 else 1), encoding="utf-8")


def _counted(tmp_path: Path, *, hero: list[str], atlas: list[str], table: dict | None = None) -> tuple[Path, Path]:
    """The 43.5 fixture tree with both stations' ledgers and ``pyforge-core`` planted, and a dossier whose hero carries
    the ``hero`` keys, whose atlas band carries the ``atlas`` keys, and whose synthesis section holds ``table``."""
    root, content = _tree(tmp_path)
    _store(root)
    _core(root)
    doc = yaml.safe_load(content.read_text(encoding="utf-8"))
    doc["stats"] = [{"value": "0", "label": f"hero {kind}", "check": kind} for kind in hero]
    sections = {section["id"]: section for section in doc["sections"]}
    sections["atlas"]["blocks"][0]["stats"] = [{"value": "0", "label": kind, "check": kind} for kind in atlas]
    sections["synthesis"]["blocks"] = [table] if table else []
    content.write_text(yaml.safe_dump(doc, sort_keys=False, allow_unicode=True), encoding="utf-8")
    return root, content


def _scale(*rows: dict, check: str = "src_lines") -> dict:
    return {
        "type": "table",
        "check": check,
        "headers": ["Station", "Source lines", "Files", "Shape"],
        "rows": list(rows),
    }


def _row(name: str, section: str | None) -> dict:
    return {"cells": [name, "1", "1", "typed shape"], **({"section": section} if section else {})}


def _emitted(root: Path, content: Path) -> dict:
    done = _run("--emit", "-", "--root", str(root), "--content", str(content))
    assert done.returncode == 0, done.stderr
    return json.loads(done.stdout)


def test_51_1_stories_epics_counts_done_stories_over_done_epics_and_nothing_else(tmp_path: Path) -> None:
    root, content = _counted(tmp_path, hero=[], atlas=["stories_epics"])
    assert _emitted(root, content)["stories_epics"] == {"atlas": {"value": "3 / 1"}}


def test_55_1_stories_open_counts_open_over_blocked_stories_and_nothing_else(tmp_path: Path) -> None:
    """Story 55.1 (CAP-46 amended 2026-11-26): the fixture ledger holds one backlog and one blocked story beside three
    done stories, an open epic and two retrospective keys. Only the two stories count, each under its own side."""
    root, content = _counted(tmp_path, hero=[], atlas=["stories_open"])
    assert _emitted(root, content)["stories_open"] == {"atlas": {"value": "1 / 1"}}


def test_74_2_stories_open_counts_neither_a_built_nor_a_dropped_story(tmp_path: Path) -> None:
    """Story 74.2 (ruling (aw), "Its own count, never done"; ruling (af), "To `dropped`"): a ``built`` story is a figure
    of its own and a ``dropped`` one is in no figure, so neither is open; an entry with no plan is open."""
    root, content = _counted(tmp_path, hero=[], atlas=["stories_open"])
    more = [("being built", "in-progress"), ("in review", "in-review"), ("second held", "blocked")]
    more += [("built, never done", "built"), ("dropped", "dropped"), ("no plan yet", "planned")]
    _store(root, {**LEDGER, 3: more})
    # open: the backlog, the in-progress, the in-review and the planned story; blocked: the two held ones
    assert _emitted(root, content)["stories_open"] == {"atlas": {"value": "4 / 2"}}


def test_74_2_stories_epics_counts_no_built_or_dropped_story_and_an_epic_closed_by_its_own_file(tmp_path: Path) -> None:
    """A ``built`` or ``dropped`` story is never done; a closed epic is one whose own file reads ``done`` (epic 4),
    never one whose tickets are all done or dropped while its file reads otherwise (epic 5)."""
    root, content = _counted(tmp_path, hero=[], atlas=["stories_epics"])
    more = {3: [("built", "built"), ("dropped", "dropped")], 4: [("done", "done"), ("dropped", "dropped")]}
    more[5] = [("done too", "done"), ("dropped too", "dropped")]
    _store(root, {**LEDGER, **more}, {1: "done", 4: "done", 5: "in-progress"})
    assert _emitted(root, content)["stories_epics"] == {"atlas": {"value": "5 / 2"}}


def test_74_2_stories_built_counts_the_stories_at_built_and_nothing_else(tmp_path: Path) -> None:
    root, content = _counted(tmp_path, hero=[], atlas=["stories_built", "stories_open"])
    more = [("built one", "built"), ("built two", "built"), ("in review", "in-review"), ("dropped", "dropped")]
    _store(root, {**LEDGER, 3: more})
    measured = _emitted(root, content)
    assert measured["stories_built"] == {"atlas": {"value": "2"}}
    assert measured["stories_open"] == {"atlas": {"value": "2 / 1"}}  # the backlog and the in-review story


def test_74_2_stories_built_on_a_station_with_no_initiative_exits_2_naming_the_section(tmp_path: Path) -> None:
    root, content = _counted(tmp_path, hero=[], atlas=["stories_built"])
    shutil.rmtree(planning_store.initiative_dir(root, "atlas"))
    done = _run("--emit", "-", "--root", str(root), "--content", str(content))
    assert done.returncode == 2 and done.stdout == ""
    assert "check 'stories_built' in section 'atlas': no initiative" in done.stderr


def test_74_2_the_hero_fleet_figure_counts_a_story_in_the_ninth_initiative(tmp_path: Path) -> None:
    """Rulings (ai) and (bf): the program holds nine initiatives, the guild's among them, and the hero's fleet figure
    is summed over every one; the hero's count of stations stays the count of station sections."""
    root, content = _counted(tmp_path, hero=["fleet_stories_epics", "stations"], atlas=["stories_epics"])
    _store(root, guild={7: [("a guild story", "done")]}, epics={**EPICS, 7: "done"})
    measured = _emitted(root, content)
    assert measured["fleet_stories_epics"] == {"fleet": {"value": "7 / 3"}}  # each station's 3 / 1, the guild's 1 / 1
    assert measured["stations"] == {"fleet": {"value": "2"}}


def test_55_1_stories_open_on_a_station_with_no_ledger_exits_2_naming_the_section(tmp_path: Path) -> None:
    root, content = _counted(tmp_path, hero=[], atlas=["stories_open"])
    shutil.rmtree(planning_store.initiative_dir(root, "atlas"))
    done = _run("--emit", "-", "--root", str(root), "--content", str(content))
    assert done.returncode == 2
    assert "check 'stories_open' in section 'atlas': no initiative" in done.stderr


def test_51_1_a_station_with_no_ledger_exits_2_naming_the_section(tmp_path: Path) -> None:
    root, content = _counted(tmp_path, hero=[], atlas=["stories_epics"])
    shutil.rmtree(planning_store.initiative_dir(root, "atlas"))
    done = _run("--emit", "-", "--root", str(root), "--content", str(content))
    assert done.returncode == 2 and done.stdout == ""
    assert "check 'stories_epics' in section 'atlas': no initiative" in done.stderr


def test_51_1_the_hero_keys_are_emitted_under_fleet(tmp_path: Path) -> None:
    hero = ["stations", "fleet_src_lines", "fleet_test_lines", "fleet_stories_epics"]
    root, content = _counted(tmp_path, hero=hero, atlas=["src_lines", "test_lines", "stories_epics", "python_floor"])
    measured = _emitted(root, content)
    assert measured["stations"] == {"fleet": {"value": "2"}}  # the dossier's two station sections, each measured
    assert measured["fleet_src_lines"] == {"fleet": {"value": "~94K"}}  # 41,234 + 52,345
    assert measured["fleet_test_lines"] == {"fleet": {"value": "~7K"}}  # 400 + 7,000
    assert measured["fleet_stories_epics"] == {"fleet": {"value": "6 / 2"}}  # each station's 3 / 1
    assert measured["python_floor"] == {"atlas": {"value": "py3.13"}, "mason": {"value": "py3.14"}}


def test_51_1_a_checked_table_is_emitted_under_rows_and_core_resolves_to_pyforge_core(tmp_path: Path) -> None:
    table = _scale(_row("Mason", "mason"), _row("Atlas", "atlas"), _row("pyforge-core", "core"))
    root, content = _counted(tmp_path, hero=[], atlas=["src_lines"], table=table)
    rows = _emitted(root, content)["rows"]
    assert rows == {
        "mason": {"value": "52,345", "files": 2},
        "atlas": {"value": "41,234", "files": 3},
        "core": {"value": "4,321", "files": 2},  # pyforge-core's package, the one non-station row
    }


@pytest.mark.parametrize(
    ("table", "named"),
    [
        (_scale(_row("Atlas", "atlas"), _row("Warden", None)), "in section 'synthesis': row 'Warden' has no section:"),
        (_scale(_row("Atlas", "atlas"), check="moons"), "unknown check 'moons' on a table in section 'synthesis'"),
        (_scale(_row("Moon", "moon")), "table row section 'moon' in section 'synthesis': no package"),
    ],
    ids=["row-with-no-section", "unknown-table-key", "unknown-row-section"],
)
def test_51_1_a_checked_table_row_with_no_section_or_an_unknown_key_exits_2_naming_it(
    tmp_path: Path, table: dict, named: str
) -> None:
    root, content = _counted(tmp_path, hero=[], atlas=["src_lines"], table=table)
    done = _run("--emit", "-", "--root", str(root), "--content", str(content))
    assert done.returncode == 2 and done.stdout == ""
    assert named in done.stderr


def test_51_1_an_unknown_hero_key_exits_2_naming_it(tmp_path: Path) -> None:
    root, content = _counted(tmp_path, hero=["moons"], atlas=["src_lines"])
    done = _run("--emit", "-", "--root", str(root), "--content", str(content))
    assert done.returncode == 2 and "unknown check 'moons' in the hero stats" in done.stderr
