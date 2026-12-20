"""Story 139.8, on the tracked tree: `marshal config --project <station>` reads each of the eight station policies
from its initiative folder and prints every key with its winning layer, and `marshal upstream` reads the tracked
register where the conversion left it."""

from __future__ import annotations

import argparse
import json
import tomllib

import pytest
from pyforge.core.planning_store import initiative_dir
from pyforge.core.roster import STATIONS, long_form

from pyforge.marshal.cli import config as config_module
from pyforge.marshal.cli import upstream as upstream_cli
from pyforge.marshal.cli.main import main

pytestmark = pytest.mark.live_tree


@pytest.mark.parametrize("station", STATIONS)
def test_config_reads_each_station_policy_from_its_initiative_folder(station, capsys, monkeypatch):
    monkeypatch.delenv("BMAD_ACTIVE_PROJECT", raising=False)
    policy_path = config_module.conventional_project_policy_path(long_form(station))
    assert policy_path == initiative_dir(config_module.repo_root(), station) / "marshal-policy.toml"
    declared = tomllib.loads(policy_path.read_text(encoding="utf-8"))

    main(["config", "--project", long_form(station), "--format", "json"])
    fields = json.loads(capsys.readouterr().out)["data"]["policy"]

    project_keys = {key for key, field in fields.items() if field["layer"] == "project"}
    assert project_keys, f"{station}: no key's winning layer is the project layer"
    assert project_keys == {key for key in declared if key in fields}


@pytest.mark.parametrize("station", STATIONS)
def test_config_text_prints_each_key_with_its_winning_layer(station, capsys, monkeypatch):
    monkeypatch.delenv("BMAD_ACTIVE_PROJECT", raising=False)
    main(["config", "--project", long_form(station)])
    out = capsys.readouterr().out
    for key in config_module._FIELD_ORDER:
        assert f"  {key}: " in out and "(layer=" in out.split(f"  {key}: ", 1)[1].splitlines()[0], key
    assert "(layer=project)" in out


def test_upstream_reads_the_tracked_register_from_marshals_initiative_folder(capsys):
    upstream_cli.run_upstream(argparse.Namespace(format="json"))
    payload = json.loads(capsys.readouterr().out)
    expected = initiative_dir(config_module.repo_root(), "marshal") / "upstream-register.json"
    assert expected.is_file()
    assert payload["data"]["path"] == str(expected)
    assert payload["data"]["entries"], payload["findings"]
