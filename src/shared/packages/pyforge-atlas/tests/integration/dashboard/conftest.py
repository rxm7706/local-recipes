"""Fixtures for the `dashboard-dryrun` gate (Story D2).

Offline by construction: fixture Parquet written to tmp dirs (round-tripped through DuckDB,
mirroring the D1 semantic conftest) + a BMAD ticket tree written by the testing kit. The network is never
touched and no Vizro server is ever launched — the gate builds the Dashboard OBJECT and
exercises the (lazy) data functions directly.
"""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import pytest
from pyforge.testing_kit import ticket_store as kit

MEMBER_DIR = Path(__file__).resolve().parents[3]
SRC_DIR = MEMBER_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

NOW = 1_700_000_000
STAMP = "2024-11-14T22:13:20Z"


@pytest.fixture()
def dashboard():
    from pyforge.atlas.dashboard import app

    return app.build_dashboard(build_stamp=STAMP, data_root="/nonexistent-data-root", now=NOW)


@pytest.fixture()
def write_parquet(tmp_path):
    """Write a pandas frame to a Parquet file and return its path (str)."""
    counter = {"n": 0}

    def _make(df: pd.DataFrame, name: str) -> str:
        counter["n"] += 1
        path = tmp_path / f"{name}_{counter['n']}.parquet"
        df.to_parquet(path)
        return str(path)

    return _make


@pytest.fixture()
def feedstock_health_parquet(write_parquet) -> str:
    return write_parquet(
        pd.DataFrame(
            {
                "feedstock_name": ["alpha", "beta", "gamma"],
                "ci_status": ["failure", "success", "error"],
                "open_prs": pd.array([0, 3, 1], dtype="Int64"),
                "open_issues": pd.array([2, 0, 0], dtype="Int64"),
            }
        ),
        "core_feedstock_health",
    )


@pytest.fixture()
def package_maintainers_parquet(write_parquet) -> str:
    return write_parquet(
        pd.DataFrame(
            {
                "conda_name": ["a", "a", "b", "c"],
                "maintainer": ["alice", "bob", "alice", "carol"],
            }
        ),
        "vcs_package_maintainers",
    )


@pytest.fixture()
def packages_parquet(write_parquet) -> str:
    """The composed per-package frame build_packages_model binds to (the store gap the
    bsl-shell pages light up on once it lands)."""
    return write_parquet(
        pd.DataFrame(
            {
                "conda_name": ["a", "b", "c"],
                "latest_status": ["active", "active", "inactive"],
                "feedstock_archived": pd.array([0, 0, 0], dtype="Int64"),
                "latest_conda_upload": pd.array([NOW - 86400, NOW - 8 * 86400, NOW], dtype="Int64"),
                "downloads_total": pd.array([100, 200, 300], dtype="Int64"),
                "downloads_30d": pd.array([1, 2, 3], dtype="Int64"),
                "latest_upload_age_days": pd.array([1, 8, 0], dtype="Int64"),
                "releases_30d": pd.array([0, 1, 0], dtype="Int64"),
                "total_versions": pd.array([2, 5, 1], dtype="Int64"),
            }
        ),
        "semantic_packages",
    )


@pytest.fixture()
def bmad_fixture(tmp_path) -> dict:
    """A minimal, well-formed BMAD ticket tree for the factory-status page: one ``atlas`` initiative (status
    ``in-progress``) and one epic (5) whose two stories are ``done`` (5.1) and ``in-progress`` (5.2), written by
    the testing kit under ``<tmp_path>/planning``. ``planning_root`` is the repository root to read it from."""
    root = tmp_path / "planning"
    kit.build_store(
        root,
        [
            kit.Initiative(
                name="atlas",
                frontmatter={"status": "in-progress"},
                epics=[
                    kit.Epic(
                        id=5,
                        title="The Vizro dashboard",
                        entries=[
                            kit.Entry(
                                id=1,
                                title="Define the boring semantic layer BSL models",
                                plan=kit.Plan(status="done"),
                            ),
                            kit.Entry(
                                id=2,
                                title="Build the Vizro dashboard port the 28 CLIs to pages",
                                plan=kit.Plan(status="in-progress"),
                            ),
                        ],
                    )
                ],
            )
        ],
    )
    return {"planning_root": str(root)}
