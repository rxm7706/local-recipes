"""Meta-test: fleet_picture.py reaches marshal's drain queue and the Tier-3 folder through the store's resolver (doctor
Story 83.12, DOCTOR-CAP-104).

The v7 move put marshal's ``fleet-drain-queue.yaml`` in its initiative folder; read at its v6 path the queue was
absent, so the picture ran with no order overrides and said nothing. The quarantine hint names the Tier-3 folder by
the name ``pyforge.core.planning_store.execution_dir`` gives it, never a spelling of its own.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

# pyforge-ci is stdlib-only (steward Story 103.3), so this file skips there and runs in scripts-lib-test.
pytest.importorskip("yaml")

REPO_ROOT = Path(__file__).resolve().parents[2]
FLEET_PICTURE = REPO_ROOT / "scripts" / "fleet_picture.py"


def _load_fleet_picture():
    spec = importlib.util.spec_from_file_location(
        "fleet_picture_store_paths_under_test", FLEET_PICTURE
    )
    mod = importlib.util.module_from_spec(spec)
    sys.modules["fleet_picture_store_paths_under_test"] = mod
    spec.loader.exec_module(mod)
    return mod


def test_the_drain_queue_is_read_from_marshals_initiative_folder() -> None:
    fp = _load_fleet_picture()
    from pyforge.core import planning_store

    assert (
        fp.DRAIN_QUEUE_PATH
        == planning_store.initiative_dir(fp.REPO, "marshal") / "fleet-drain-queue.yaml"
    )


def test_the_quarantine_hint_names_the_tier3_folder_the_resolver_names() -> None:
    fp = _load_fleet_picture()
    from pyforge.core import planning_store

    (line,) = fp._dispatch_stale_runs_watch_lines(
        slug="pyforge-marshal", live_row={"dispatch_stale_runs": ["r1"]}
    )
    tier3 = planning_store.execution_dir(fp.REPO, "marshal").name
    assert (
        f"quarantine under {tier3}/dispatch-runs-quarantine/ and list in its README.md"
        in line
    )
