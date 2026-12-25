"""Story 10.8 — every entry of atlas's catalog that keeps a stale marker gives its reason through the read tools.

A degraded refresh or read leaves a marker beside the data (AD-13). A reader who is told only that no provenance is
available cannot know it is there, so this walks atlas's own catalog, puts a marker beside every entry whose class can
write one, and reads the answer the MCP read tools give. It lives here because this folder's ``conftest.py`` seeds the
stub credentials a real catalog needs.
"""

from __future__ import annotations

import json
from collections.abc import Iterator
from pathlib import Path
from typing import Any

import pandas as pd
import pytest
from kedro.framework.session import KedroSession
from kedro.framework.startup import bootstrap_project

from pyforge.atlas import provenance
from pyforge.atlas.datasets.refresh import ExternalRefreshDataset, _ParquetRefreshStore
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


@pytest.fixture
def catalog(tmp_path, monkeypatch: pytest.MonkeyPatch) -> Iterator[Any]:
    monkeypatch.setenv("PYFORGE_ATLAS_DATA_ROOT", str(tmp_path))
    bootstrap_project(D.PROJECT_PATH)
    with KedroSession.create(project_path=D.PROJECT_PATH, env=D.DEFAULT_ENV) as session:
        yield session.load_context().catalog


def _datasets(catalog: Any) -> Iterator[tuple[str, Any]]:
    for name in catalog.keys():
        yield name, getattr(catalog[name], "source", catalog[name])


def test_no_entry_of_the_catalog_hides_the_marker_it_keeps(catalog, tmp_path):
    checked, hidden = [], {}
    for name, dataset in _datasets(catalog):
        # Every class that keeps a marker names it somewhere: a constant, a path, a writer or the reader.
        if not any("staleness" in attribute.lower() for attribute in dir(type(dataset))):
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

    known = {"vcs_gitlab_api_raw", "vulnerability_vdb_store", "seed_cwe_categories", "repo_dependency_history"}
    assert known | {"core_cf_graph_raw"} <= set(checked), "the walk missed entries that keep a marker"
    assert hidden == {}, f"{len(hidden)} of {len(checked)} entries keep a stale marker and do not show it"


def _store_file(dataset: Any) -> Path:
    return Path(dataset._cache_path if hasattr(type(dataset), "_cache_path") else dataset._store_path)


def _put_a_good_store(dataset: Any) -> None:
    path = _store_file(dataset)
    if path.suffix == ".parquet":
        pd.DataFrame({"name": ["x"]}).to_parquet(path)
    else:
        path.write_text("{}" if hasattr(type(dataset), "_cache_path") else "[]", encoding="utf-8")


def test_a_good_read_of_a_refresh_store_removes_what_a_degraded_read_said_and_nothing_else(catalog, tmp_path):
    """A read that finds no store, or one it cannot read, marks it. The read tools show that marker, so it must go when
    a read finds the store there: an operator who copies a store in would read "store absent" beside its rows. What a
    refresh said stays until a refresh answers it."""
    checked, wrong = set(), {}
    for name, dataset in _datasets(catalog):
        if not isinstance(dataset, (ExternalRefreshDataset, _ParquetRefreshStore)):
            continue
        checked.add(type(dataset).__name__)
        # A ``conf/local`` of the operator's can name a real store: never write over one.
        assert tmp_path in _store_file(dataset).absolute().parents, f"{name}: refusing to write outside {tmp_path}"
        dataset.load()
        absent = dataset.staleness()
        _put_a_good_store(dataset)
        dataset.load()
        back = dataset.staleness()
        _store_file(dataset).write_bytes(b"\x00 not a store")
        dataset.load()
        unreadable = dataset.staleness()
        _put_a_good_store(dataset)
        dataset.load()
        mended = dataset.staleness()
        dataset._mark_stale(_REASON)
        dataset.load()
        kept = dataset.staleness()
        if not (absent and back is None and unreadable and mended is None and kept and kept.reason == _REASON):
            wrong[name] = [absent, back, unreadable, mended, kept]

    assert {"GitHubRequestDataset", "VDBStoreDataset", "BasiliskPackagesDataset", "OTBoardDataset"} <= checked
    assert wrong == {}, f"{len(wrong)} refresh stores answer a good read with a marker that is not true"
