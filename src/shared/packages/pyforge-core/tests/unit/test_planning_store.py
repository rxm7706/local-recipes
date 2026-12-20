"""``pyforge.core.planning_store``: the one resolver of the planning store (marshal Story 139.1, CORE-CAP-16).

Package half: nothing here reads the repository, so the module runs from a copy of the package alone.
"""

from __future__ import annotations

import ast
from pathlib import Path

import pytest

from pyforge.core import planning_store
from pyforge.core.errors import PyforgeError
from pyforge.core.planning_store import PlanningStoreError
from pyforge.core.roster import STATIONS

ROOT = Path("/checkout")
STORE = ROOT / "_bmad-output" / "program-pyforge"


# -- store_root and tickets_script ---------------------------------------------------------------------------------


def test_store_root_is_the_program_folder_under_the_output_folder():
    assert planning_store.store_root(ROOT) == STORE


def test_tickets_script_is_the_script_v7_lays_under_bmad():
    assert planning_store.tickets_script(ROOT) == ROOT / "_bmad" / "method" / "scripts" / "tickets.py"


# -- initiative_dir ------------------------------------------------------------------------------------------------


@pytest.mark.parametrize("station", STATIONS)
def test_initiative_dir_answers_each_station_in_its_short_form(station):
    assert planning_store.initiative_dir(ROOT, station) == STORE / "tickets" / f"initiative-pyforge-{station}"


@pytest.mark.parametrize("station", STATIONS)
def test_initiative_dir_answers_each_station_in_its_pyforge_form(station):
    assert planning_store.initiative_dir(ROOT, f"pyforge-{station}") == planning_store.initiative_dir(ROOT, station)


def test_initiative_dir_answers_the_guild_initiative():
    assert planning_store.initiative_dir(ROOT, "guild") == STORE / "tickets" / "initiative-pyforge-guild"


@pytest.mark.parametrize("name", ["", "core", "pyforge-core", "Marshal", " marshal", "pyforge-guild", "warden-x"])
def test_initiative_dir_refuses_a_name_that_is_no_initiative(name):
    with pytest.raises(PlanningStoreError, match="names no initiative"):
        planning_store.initiative_dir(ROOT, name)


def test_the_refusal_is_a_pyforge_error():
    assert issubclass(PlanningStoreError, PyforgeError)


def test_initiative_dir_opens_nothing_and_creates_nothing(tmp_path):
    folder = planning_store.initiative_dir(tmp_path, "marshal")
    assert not folder.exists()
    assert list(tmp_path.iterdir()) == []


# -- initiatives ---------------------------------------------------------------------------------------------------


def test_initiatives_are_the_eight_stations_in_roster_order_then_guild():
    assert planning_store.initiatives() == (*STATIONS, "guild")
    assert len(planning_store.initiatives()) == 9


def test_every_initiative_has_a_folder_and_the_folders_differ():
    folders = {planning_store.initiative_dir(ROOT, name) for name in planning_store.initiatives()}
    assert len(folders) == 9


def test_the_roster_stays_at_eight():
    assert len(STATIONS) == 8 and "guild" not in STATIONS


# -- active_station ------------------------------------------------------------------------------------------------


@pytest.mark.parametrize("station", STATIONS)
@pytest.mark.parametrize("form", ["{s}", "pyforge-{s}", "  pyforge-{s}\n"])
def test_active_station_answers_the_station_the_variable_names(station, form):
    assert planning_store.active_station({"BMAD_ACTIVE_PROJECT": form.format(s=station)}) == station


@pytest.mark.parametrize("environ", [{}, {"BMAD_ACTIVE_PROJECT": ""}, {"BMAD_ACTIVE_PROJECT": "  "}])
def test_active_station_is_none_when_the_variable_is_unset_or_empty(environ):
    assert planning_store.active_station(environ) is None


@pytest.mark.parametrize("value", ["guild", "pyforge-guild", "pyforge-core", "nobody", "pyforge-"])
def test_active_station_refuses_a_value_that_names_no_station(value):
    with pytest.raises(PlanningStoreError, match="names no station"):
        planning_store.active_station({"BMAD_ACTIVE_PROJECT": value})


def test_active_station_reads_the_process_environment_by_default(monkeypatch):
    monkeypatch.setenv("BMAD_ACTIVE_PROJECT", "pyforge-doctor")
    assert planning_store.active_station() == "doctor"
    monkeypatch.delenv("BMAD_ACTIVE_PROJECT")
    assert planning_store.active_station() is None


def test_an_empty_environ_asks_the_mapping_alone(monkeypatch):
    monkeypatch.setenv("BMAD_ACTIVE_PROJECT", "pyforge-doctor")
    assert planning_store.active_station({}) is None


def test_a_personal_file_naming_another_initiative_changes_no_answer(tmp_path, monkeypatch):
    """v7's ``core.active_initiative`` lives in a gitignored personal file; the resolver never reads it."""
    personal = tmp_path / "_bmad" / "custom" / "config.user.toml"
    personal.parent.mkdir(parents=True)
    personal.write_text('[core]\nactive_initiative = "initiative-pyforge-doctor"\n', encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    assert planning_store.active_station({"BMAD_ACTIVE_PROJECT": "pyforge-marshal"}) == "marshal"
    assert planning_store.active_station({}) is None
    expected = tmp_path / "_bmad-output" / "program-pyforge" / "tickets" / "initiative-pyforge-marshal"
    assert planning_store.initiative_dir(tmp_path, "marshal") == expected
    assert planning_store.store_root(tmp_path) == tmp_path / "_bmad-output" / "program-pyforge"


# -- execution_dir -------------------------------------------------------------------------------------------------


@pytest.mark.parametrize("station", STATIONS)
def test_execution_dir_answers_each_stations_tier3_folder_in_either_form(station):
    expected = ROOT / "_bmad-output" / "projects" / f"pyforge-{station}" / "implementation-artifacts"
    assert planning_store.execution_dir(ROOT, station) == expected
    assert planning_store.execution_dir(ROOT, f"pyforge-{station}") == expected


def test_execution_dir_answers_a_folder_that_does_not_exist_and_creates_none(tmp_path):
    folder = planning_store.execution_dir(tmp_path, "marshal")
    assert folder == tmp_path / "_bmad-output" / "projects" / "pyforge-marshal" / "implementation-artifacts"
    assert not folder.exists()
    assert list(tmp_path.iterdir()) == []


@pytest.mark.parametrize("name", ["guild", "pyforge-guild", "nobody", ""])
def test_execution_dir_refuses_guild_and_any_name_that_is_no_station(name):
    with pytest.raises(PlanningStoreError, match="no station with a Tier-3 folder"):
        planning_store.execution_dir(ROOT, name)


# -- the module's shape --------------------------------------------------------------------------------------------


def test_the_public_names_are_the_six_functions_and_the_refusal():
    source = Path(planning_store.__file__).read_text(encoding="utf-8")
    tree = ast.parse(source)
    public = set()
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            public.add(node.name)
        elif isinstance(node, ast.Assign):
            public.update(t.id for t in node.targets if isinstance(t, ast.Name))
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            public.add(node.target.id)
    public = {name for name in public if not name.startswith("_")}
    assert public == {
        "store_root",
        "initiative_dir",
        "initiatives",
        "active_station",
        "tickets_script",
        "execution_dir",
        "PlanningStoreError",
    }


def test_the_module_opens_no_file():
    """No ``open``, ``read_text``, ``read_bytes`` or ``tomllib``: the answers come from the arguments alone."""
    source = Path(planning_store.__file__).read_text(encoding="utf-8")
    tree = ast.parse(source)
    called = {
        node.func.attr if isinstance(node.func, ast.Attribute) else getattr(node.func, "id", "")
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
    }
    assert not called & {"open", "read_text", "read_bytes", "iterdir", "glob", "exists", "mkdir", "is_dir"}
    imported = {alias.name for node in ast.walk(tree) if isinstance(node, ast.Import) for alias in node.names} | {
        node.module for node in ast.walk(tree) if isinstance(node, ast.ImportFrom)
    }
    assert "tomllib" not in imported
