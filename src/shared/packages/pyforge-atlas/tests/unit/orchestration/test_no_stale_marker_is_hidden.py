"""Story 10.8 — every entry of atlas's catalog that keeps a stale marker gives its reason through the read tools.

A degraded refresh or read leaves a marker beside the data (AD-13). A reader who is told only that no provenance is
available cannot know it is there, so this walks atlas's own catalog, puts a marker beside every entry whose class can
write one, and reads the answer the MCP read tools give. It lives here because this folder's ``conftest.py`` seeds the
stub credentials a real catalog needs.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest
from kedro.framework.session import KedroSession
from kedro.framework.startup import bootstrap_project

from pyforge.atlas import provenance
from pyforge.atlas.datasets.snapshot_history import staleness_path
from pyforge.atlas.orchestration import definitions as D

_REASON = "put here by the test"


def _marker_path(dataset: Any, scratch: Path) -> Path:
    """Where ``dataset`` keeps its marker. A tracked seed lives in the repository, so it is pointed at ``scratch``."""
    if (directory := getattr(dataset, "_dir", None)) is not None:
        return Path(directory) / type(dataset).STALENESS_FILENAME
    path = _own_path(dataset)
    if scratch not in path.absolute().parents:
        dataset._filepath = str(scratch / "seeds" / Path(dataset._filepath).name)
        path = _own_path(dataset)
    return path


def _own_path(dataset: Any) -> Path:
    own = getattr(dataset, "_staleness_path", None)
    return Path(own) if own is not None else staleness_path(dataset._filepath)


def test_no_entry_of_the_catalog_hides_the_marker_it_keeps(tmp_path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("PYFORGE_ATLAS_DATA_ROOT", str(tmp_path))
    bootstrap_project(D.PROJECT_PATH)
    checked, hidden = [], {}
    with KedroSession.create(project_path=D.PROJECT_PATH, env=D.DEFAULT_ENV) as session:
        catalog = session.load_context().catalog
        for name in catalog.keys():
            dataset = getattr(catalog[name], "source", catalog[name])
            if not (hasattr(type(dataset), "_mark_stale") or hasattr(type(dataset), "_write_staleness")):
                continue
            path = _marker_path(dataset, tmp_path)
            assert tmp_path in path.absolute().parents, f"{name}: refusing to write a marker outside {tmp_path}"
            path.parent.mkdir(parents=True, exist_ok=True)
            marker = {"stale": True, "reason": _REASON, "marked_at": 1, "last_good_exists": False}
            path.write_text(json.dumps(marker), encoding="utf-8")
            checked.append(name)
            answer = provenance.resolve_for_catalog_dataset(catalog, name, None)
            if f"stale: {_REASON}" not in (answer.reason or ""):
                hidden[name] = answer.reason

    assert {"vcs_gitlab_api_raw", "vulnerability_vdb_store", "seed_cwe_categories", "repo_dependency_history"} <= set(
        checked
    ), "the walk missed entries that keep a marker"
    assert hidden == {}, f"{len(hidden)} of {len(checked)} entries keep a stale marker and do not show it"
