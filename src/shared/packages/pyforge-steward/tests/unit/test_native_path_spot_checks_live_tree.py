"""Steward Story 173.3 (STEWRD-REQ-84, STEWRD-CAP-24): each native-path spot check runs a command this tree holds.

``test_upgrade_native_path_spot_checks.py`` reads the catalog and runs it with a runner of its own, so an entry whose
command left the tree passed there. This module starts each entry's command as ``steward upgrade prove-landed`` does,
with ``PATH`` holding the Guild environment and the system's folders, and no other folder of the machine: a copy of a
command the operator installed by hand does not stand in for one the environment lacks.
"""

from __future__ import annotations

import os
from pathlib import Path

import pytest

from pyforge.steward.upgrade import NATIVE_PATH_SPOT_CHECK_CATALOG, run_native_path_spot_checks

pytestmark = pytest.mark.live_tree

# tests/unit -> tests -> pyforge-steward -> packages -> shared -> src -> repo root
REPO_ROOT = Path(__file__).resolve().parents[6]
GUILD_ENV = REPO_ROOT / ".pixi" / "envs" / "pyforge-guild"
_STARTED = [entry for entry in NATIVE_PATH_SPOT_CHECK_CATALOG if entry.argv]


@pytest.mark.parametrize("entry", _STARTED, ids=[entry.class_id for entry in _STARTED])
def test_each_spot_check_command_runs_on_this_tree(entry, monkeypatch: pytest.MonkeyPatch) -> None:
    if not (GUILD_ENV / "conda-meta").is_dir():
        pytest.skip("the pyforge-guild environment, which holds these commands, is not installed in this checkout")
    monkeypatch.setenv("PATH", os.pathsep.join([str(GUILD_ENV / "bin"), os.defpath]))

    (result,) = run_native_path_spot_checks(REPO_ROOT, catalog=[entry])

    assert (result.status, result.exit_code) == ("ok", 0), result.detail
