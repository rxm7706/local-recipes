"""Story 2.4 — each incremental dataset holds its TTL on every plane, read from atlas's own project.

``ProjectHooks.after_catalog_created`` hands each ``IncrementalParquetDataset`` the TTL ``params:ttls`` gives it. Kedro
fires that hook whenever a context builds its catalog, and every plane builds one: a session's context, a session
run, the MCP face's session factory, and ``kedro-dagster``'s translator, which wraps each dataset of that catalog in an
IO manager. Until this Story the hook's arguments had default values, which pluggy never passes, and it read a key
Kedro does not use, so none of the incremental entries held a TTL on any of them (``DW-atlas-6-3-2``). The hook's unit
tests passed, because they called the method directly with a shape of their own.

So these tests build the real thing and read the TTL where each plane holds it. They live beside the orchestration
tests because this folder's ``conftest.py`` seeds the stub credentials a real catalog needs.
"""

from __future__ import annotations

from typing import Any

import dagster as dg
import pytest
from kedro.framework.session import KedroSession
from kedro.framework.startup import bootstrap_project
from kedro.runner import AbstractRunner

from pyforge.atlas.mcp import session as mcp_session
from pyforge.atlas.orchestration import definitions as D

_INCREMENTAL = "IncrementalParquetDataset"


@pytest.fixture(scope="module")
def expected_ttls() -> dict[str, int]:
    """The TTL ``conf/base/parameters.yml`` gives each incremental entry of ``conf/base/catalog.yml``, read through
    the project's own config loader. Reading the two does not build a catalog, so it does not fire the hook."""
    bootstrap_project(D.PROJECT_PATH)
    with KedroSession.create(project_path=D.PROJECT_PATH, env=D.DEFAULT_ENV) as session:
        context = session.load_context()
        entries = context.config_loader["catalog"]
        ttls = context.params["ttls"]
    names = sorted(
        name
        for name, entry in entries.items()
        if isinstance(entry, dict) and str(entry.get("type", "")).endswith(_INCREMENTAL)
    )
    assert "core_downloads" in names, "the catalog names no incremental entry, so the tests below would hold nothing"
    return {name: ttls[name] for name in names}


def _held(catalog: Any, names: Any) -> dict[str, int | None]:
    return {name: catalog[name].ttl_seconds for name in names}


def test_kedro_keys_the_ttls_params_ttls(expected_ttls):
    """The fact the hook rests on, read from Kedro itself: ``_get_parameters`` builds the ``parameters`` argument
    of ``after_catalog_created`` (``kedro/framework/context/context.py``), and it holds the TTLs under
    ``params:ttls``, the whole dictionary under ``parameters``, and no bare ``ttls`` key. If a Kedro release keys
    them otherwise, this fails and says which key the hook must read."""
    with KedroSession.create(project_path=D.PROJECT_PATH, env=D.DEFAULT_ENV) as session:
        context = session.load_context()
        passed = context._get_parameters()
        ttls = context.params["ttls"]

    assert "ttls" not in passed
    assert passed["params:ttls"] == ttls
    assert passed["parameters"]["ttls"] == ttls
    assert {name: passed[f"params:ttls.{name}"] for name in expected_ttls} == expected_ttls


def test_a_session_s_catalog_holds_the_ttl_of_every_incremental_entry(expected_ttls):
    """The catalog a session's context builds: what ``kedro catalog`` and every reader of ``context.catalog`` get."""
    with KedroSession.create(project_path=D.PROJECT_PATH, env=D.DEFAULT_ENV) as session:
        catalog = session.load_context().catalog

        assert _held(catalog, expected_ttls) == expected_ttls


class _ReadsWhatItIsHanded(AbstractRunner):
    """A runner that runs no node and keeps the TTLs of the catalog ``KedroSession.run`` hands it."""

    def __init__(self, names: Any) -> None:
        super().__init__(is_async=False)
        self._names = names
        self.held: dict[str, int | None] | None = None

    def run(self, pipeline, catalog, hook_manager=None, run_id=None, only_missing_outputs=False):  # type: ignore[no-untyped-def]
        self.held = _held(catalog, self._names)
        return {}

    def _get_executor(self, max_workers):  # type: ignore[no-untyped-def]
        return None

    def _run(self, *args: Any, **kwargs: Any) -> None:
        return None


def test_a_session_run_hands_its_runner_datasets_that_hold_their_ttl(expected_ttls, tmp_path, monkeypatch):
    """``KedroSession.run``, the path ``kedro run`` and the MCP face's triggers take: it builds its own catalog and
    hands it to the runner. The run is real up to the runner, so run admission takes its locks; they go to a scratch
    lock root."""
    monkeypatch.setenv("PYFORGE_ATLAS_LOCK_ROOT", str(tmp_path / "locks"))
    runner = _ReadsWhatItIsHanded(expected_ttls)

    with KedroSession.create(project_path=D.PROJECT_PATH, env=D.DEFAULT_ENV) as session:
        session.run(runner=runner)

    assert runner.held == expected_ttls


def test_the_mcp_face_s_catalog_holds_them(expected_ttls):
    """The MCP face reads and triggers through its one session factory, ``bootstrapped_session``."""
    with mcp_session.bootstrapped_session() as session:
        catalog = mcp_session.loaded_catalog(session)

        assert _held(catalog, expected_ttls) == expected_ttls


def test_each_dagster_io_manager_of_an_incremental_entry_holds_its_ttl(expected_ttls):
    """The Dagster plane: ``kedro-dagster`` wraps each dataset of the catalog it translated in an IO manager whose
    fields are the dataset's own description, and atlas's ``Definitions`` hold those IO managers. A Dagster run loads
    and saves through them."""
    resources = D.defs.resources or {}
    held: dict[str, Any] = {}
    for name in expected_ttls:
        keys = [key for key in resources if key.endswith(f"__{name}_io_manager")]
        assert len(keys) == 1, f"expected one IO manager for `{name}`, found {keys}"
        with dg.build_resources({"io_manager": resources[keys[0]]}) as built:
            held[name] = built.io_manager.ttl_seconds

    assert held == expected_ttls
