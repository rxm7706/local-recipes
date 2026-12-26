"""AC-2 — the dataset-read surface is a REAL ``catalog.load`` passthrough,
returned since Story I4 inside an AD-17 build-provenance envelope (the
loaded object itself is still handed back untouched, under ``value``).

Offline (AD-11): the session is faked, but the catalog is a genuine
``kedro.io.DataCatalog`` seeded with a ``MemoryDataset``, so the exercise
runs the real ``catalog.load`` path end-to-end.
"""

from __future__ import annotations

import contextlib
import os

import pytest
from kedro.io import DataCatalog, MemoryDataset

from pyforge.atlas.mcp import session as _session_mod
from pyforge.atlas.mcp import tools

SENTINEL = {"rows": [{"package": "demo", "health": "green"}]}


class FakeContext:
    def __init__(self, catalog):
        self.catalog = catalog


class FakeSession:
    def __init__(self, catalog):
        self._context = FakeContext(catalog)

    def load_context(self):
        return self._context


@pytest.fixture()
def real_catalog_session(monkeypatch):
    # copy_mode="assign": MemoryDataset deep-copies dicts by default; the
    # passthrough proof wants the EXACT object identity back.
    catalog = DataCatalog(datasets={"demo_ds": MemoryDataset(SENTINEL, copy_mode="assign")})
    fake = FakeSession(catalog)

    @contextlib.contextmanager
    def fake_bootstrapped_session(project_path=None, extra_params=None, env=None):
        yield fake

    monkeypatch.setattr(_session_mod, "bootstrapped_session", fake_bootstrapped_session)
    return catalog


def test_read_dataset_is_a_catalog_load_passthrough(real_catalog_session):
    envelope = tools.read_dataset("demo_ds")
    loaded = envelope["value"]
    # identity: the exact sentinel object came back untouched — no transform
    assert loaded is SENTINEL
    assert loaded == {"rows": [{"package": "demo", "health": "green"}]}


def test_read_dataset_envelope_carries_schema_version_and_dataset_name(real_catalog_session):
    envelope = tools.read_dataset("demo_ds")
    assert envelope["schema_version"] == "1"
    assert envelope["dataset"] == "demo_ds"


def test_read_dataset_unknown_kind_reports_unavailable_with_reason(real_catalog_session):
    """A ``MemoryDataset`` (or any type outside the three known kinds) has no
    genuine provenance — ``unavailable`` + a non-empty reason is a REQUIRED,
    valid, non-error response (C4), never a fabricated value."""
    envelope = tools.read_dataset("demo_ds")
    assert envelope["provenance_kind"] == "unavailable"
    assert envelope["build_stamp"] is None
    assert envelope["build_stamp_newest"] is None
    assert isinstance(envelope["reason"], str) and envelope["reason"]


def test_read_dataset_unknown_name_raises_catalog_error(real_catalog_session):
    # a pure passthrough raises whatever catalog.load raises (AD-7: the
    # surface adds nothing — not even its own not-found translation)
    with pytest.raises(Exception, match="no_such_ds"):
        tools.read_dataset("no_such_ds")


def test_list_datasets_lists_the_catalog_keys(real_catalog_session):
    assert tools.list_datasets() == ["demo_ds"]


def test_query_trending_candidates_delegates_to_trending_seam(monkeypatch):
    """Story 13.3 (CAP-3, AD-7) — ``tools.query_trending_candidates`` is a single
    delegate call to ``pyforge.atlas.trending_candidates.query.query_trending_candidates``:
    the CLI and the MCP tool both call the SAME function, so identical filters yield
    identical output BY CONSTRUCTION (Design Notes) — proven here by monkeypatching the
    seam and asserting the tool returns EXACTLY what the seam returns, with every kwarg
    forwarded unchanged."""
    from pyforge.atlas.trending_candidates import query as _trending_mod

    calls = []
    sentinel_envelope = {
        "schema_version": "1",
        "dataset": "trending_candidates_classified",
        "count": 0,
        "candidates": [],
    }

    def fake_query(**kwargs):
        calls.append(kwargs)
        return sentinel_envelope

    monkeypatch.setattr(_trending_mod, "query_trending_candidates", fake_query)

    result = tools.query_trending_candidates(
        period="daily",
        tier="2",
        top=10,
        not_on_cf=False,
        min_stars=100,
    )

    assert result is sentinel_envelope  # byte-for-byte: the exact object came back
    assert calls == [
        {
            "period": "daily",
            "tier": "2",
            "top": 10,
            "not_on_cf": False,
            "min_stars": 100,
            "project_path": None,
            "env": None,
        }
    ]


def test_read_dataset_coerces_a_dataframe_to_json_serializable(monkeypatch):
    """Gemini PR-76 (HIGH): a Parquet-backed dataset loads as a pandas
    DataFrame, which FastMCP cannot serialize — read_dataset must coerce it
    to a JSON-native shape (list[row-dict]) WITHOUT importing pandas in the
    tool body (AD-7). Proven end-to-end: real catalog.load of a real
    DataFrame, then json.dumps of the tool's return."""
    import contextlib
    import json

    import pandas as pd
    from kedro.io import DataCatalog, MemoryDataset

    df = pd.DataFrame({"package": ["numpy", "pandas"], "downloads": [10, 20]})
    catalog = DataCatalog(datasets={"df_ds": MemoryDataset(df, copy_mode="assign")})
    fake = FakeSession(catalog)

    @contextlib.contextmanager
    def fake_session(project_path=None, extra_params=None, env=None):
        yield fake

    monkeypatch.setattr(_session_mod, "bootstrapped_session", fake_session)

    envelope = tools.read_dataset("df_ds")
    # coerced to list[row-dict], not a raw DataFrame
    assert envelope["value"] == [
        {"package": "numpy", "downloads": 10},
        {"package": "pandas", "downloads": 20},
    ]
    # the whole point: the whole envelope survives the MCP JSON boundary
    json.dumps(envelope)


def test_read_dataset_coerces_series_ndarray_set(monkeypatch):
    """The other non-JSON-native shapes coerce too (Series/ndarray/set)."""
    import contextlib
    import json

    import numpy as np
    import pandas as pd
    from kedro.io import DataCatalog, MemoryDataset

    catalog = DataCatalog(
        datasets={
            "series_ds": MemoryDataset(pd.Series([1, 2], index=["a", "b"]), copy_mode="assign"),
            "arr_ds": MemoryDataset(np.array([1, 2, 3]), copy_mode="assign"),
            "set_ds": MemoryDataset({"x", "y"}, copy_mode="assign"),
        }
    )
    fake = FakeSession(catalog)

    @contextlib.contextmanager
    def fake_session(project_path=None, extra_params=None, env=None):
        yield fake

    monkeypatch.setattr(_session_mod, "bootstrapped_session", fake_session)

    assert tools.read_dataset("series_ds")["value"] == {"a": 1, "b": 2}
    assert tools.read_dataset("arr_ds")["value"] == [1, 2, 3]
    assert sorted(tools.read_dataset("set_ds")["value"]) == ["x", "y"]
    for ds in ("series_ds", "arr_ds", "set_ds"):
        json.dumps(tools.read_dataset(ds))


# --------------------------------------------------------------------------- #
# AD-17 (Story I4) — genuine build provenance, per dataset KIND
# --------------------------------------------------------------------------- #


def test_read_dataset_api_dataset_reports_live_fetch(monkeypatch):
    """``api.APIDataset`` -> ``live-fetch``: the read genuinely IS the fetch, so
    ``build_stamp`` is the current call time — the ONE kind where "now" is
    correct provenance, not a fabricated stand-in."""
    import contextlib
    import datetime

    from kedro.io import DataCatalog
    from kedro_datasets.api import APIDataset

    ds = APIDataset(url="http://example.invalid/x")
    # Never touch the network: stub the dataset's own load, the same object
    # DataCatalog.load() calls into (catalog[name] is dataset, by identity).
    monkeypatch.setattr(ds, "load", lambda: {"ok": True})
    catalog = DataCatalog(datasets={"api_ds": ds})
    fake = FakeSession(catalog)

    @contextlib.contextmanager
    def fake_session(project_path=None, extra_params=None, env=None):
        yield fake

    monkeypatch.setattr(_session_mod, "bootstrapped_session", fake_session)

    before = datetime.datetime.now(tz=datetime.UTC)
    envelope = tools.read_dataset("api_ds")
    after = datetime.datetime.now(tz=datetime.UTC)

    assert envelope["provenance_kind"] == "live-fetch"
    assert envelope["build_stamp_newest"] is None
    assert envelope["reason"] is None
    stamp = datetime.datetime.fromisoformat(envelope["build_stamp"])
    assert before <= stamp <= after
    assert envelope["value"] == {"ok": True}


def test_read_dataset_incremental_parquet_reports_fetched_at_not_read_time(tmp_path, monkeypatch):
    """``IncrementalParquetDataset`` -> ``row-fetched-at``: ``build_stamp`` is the
    OLDEST recorded ``fetched_at``, ``build_stamp_newest`` the newest — the
    dataset's OWN recorded time, proven by a deliberately-old fixture value, not
    merely "a stamp is present" (equality, not presence)."""
    import contextlib
    import datetime

    import pandas as pd
    from kedro.io import DataCatalog

    from pyforge.atlas.datasets import IncrementalParquetDataset

    path = tmp_path / "core_downloads" / "core_downloads.parquet"
    ds = IncrementalParquetDataset(filepath=str(path))
    # 111 / 222 are deliberately ancient epoch-seconds stamps (1970), far from
    # "now" — save() preserves a caller-supplied, already-numeric fetched_at
    # column verbatim (no fill, no ms-fix needed).
    ds.save(pd.DataFrame({"conda_name": ["a", "b"], "fetched_at": [222, 111]}))
    catalog = DataCatalog(datasets={"incr_ds": ds})
    fake = FakeSession(catalog)

    @contextlib.contextmanager
    def fake_session(project_path=None, extra_params=None, env=None):
        yield fake

    monkeypatch.setattr(_session_mod, "bootstrapped_session", fake_session)

    envelope = tools.read_dataset("incr_ds")
    assert envelope["provenance_kind"] == "row-fetched-at"
    assert envelope["build_stamp"] == datetime.datetime.fromtimestamp(111, tz=datetime.UTC).isoformat()
    assert envelope["build_stamp_newest"] == datetime.datetime.fromtimestamp(222, tz=datetime.UTC).isoformat()


def test_read_dataset_incremental_parquet_normalizes_millisecond_fetched_at(tmp_path, monkeypatch):
    """Review pass 1 regression: a ``fetched_at`` column that reached the
    Parquet file at MILLISECOND magnitude (bypassing ``save()``'s own ms-guard —
    e.g. a future writer, or a frame constructed directly) must NOT crash
    ``read_dataset``; it must normalize to seconds like
    ``IncrementalParquetDataset`` itself already does (DW-A3-P10)."""
    import contextlib
    import datetime

    import pandas as pd
    from kedro.io import DataCatalog

    from pyforge.atlas.datasets import IncrementalParquetDataset

    # Write the Parquet DIRECTLY (bypassing IncrementalParquetDataset.save(),
    # which would normalize ms values at write time) so the persisted file
    # genuinely holds a raw ms-magnitude fetched_at, exactly as `.load()` (a
    # thin `self._inner.load()` passthrough) would hand it back unmodified.
    ms_value = 1_700_000_000_000  # ms-magnitude (>= 1e12)
    path = tmp_path / "ms_ds" / "ms_ds.parquet"
    path.parent.mkdir(parents=True)
    pd.DataFrame({"conda_name": ["a"], "fetched_at": [ms_value]}).to_parquet(path)

    ds = IncrementalParquetDataset(filepath=str(path))
    catalog = DataCatalog(datasets={"ms_ds": ds})
    fake = FakeSession(catalog)

    @contextlib.contextmanager
    def fake_session(project_path=None, extra_params=None, env=None):
        yield fake

    monkeypatch.setattr(_session_mod, "bootstrapped_session", fake_session)

    envelope = tools.read_dataset("ms_ds")  # must NOT raise ValueError
    assert envelope["provenance_kind"] == "row-fetched-at"
    expected = datetime.datetime.fromtimestamp(ms_value / 1000, tz=datetime.UTC).isoformat()
    assert envelope["build_stamp"] == expected
    assert envelope["build_stamp_newest"] == expected


def test_read_dataset_pandas_parquet_reports_file_mtime_not_read_time(tmp_path, monkeypatch):
    """``pandas.ParquetDataset`` -> ``file-mtime``: ``build_stamp`` is the
    materialized file's own mtime, proven via ``os.utime`` to a deliberately-old
    value — equality against that value, not merely "a stamp is present"."""
    import contextlib
    import datetime
    import os

    import pandas as pd
    from kedro.io import DataCatalog
    from kedro_datasets.pandas import ParquetDataset

    path = tmp_path / "core_feedstock_health" / "core_feedstock_health.parquet"
    path.parent.mkdir(parents=True)
    pd.DataFrame({"feedstock_name": ["a"]}).to_parquet(path)
    old_ts = 1_600_000_000  # 2020-09-13, deliberately far from "now"
    os.utime(path, (old_ts, old_ts))

    ds = ParquetDataset(filepath=str(path))
    catalog = DataCatalog(datasets={"pq_ds": ds})
    fake = FakeSession(catalog)

    @contextlib.contextmanager
    def fake_session(project_path=None, extra_params=None, env=None):
        yield fake

    monkeypatch.setattr(_session_mod, "bootstrapped_session", fake_session)

    envelope = tools.read_dataset("pq_ds")
    assert envelope["provenance_kind"] == "file-mtime"
    assert envelope["build_stamp"] == datetime.datetime.fromtimestamp(old_ts, tz=datetime.UTC).isoformat()
    assert envelope["build_stamp_newest"] is None


def test_read_dataset_datetime_typed_fetched_at_reports_genuine_stamp(tmp_path, monkeypatch):
    """Review pass 3: a ``fetched_at`` column persisted as a DATETIME dtype
    (a bypass writer storing ``pd.Timestamp``s, not epoch numerics) is genuine
    recorded provenance and must convert unit-independently to the correct
    stamps — ``to_numeric`` on datetime64 yields raw µs/ns integers that the
    ms-guard's single division cannot bring into range (was a ``ValueError``
    crash)."""
    import contextlib
    import datetime

    import pandas as pd
    from kedro.io import DataCatalog

    from pyforge.atlas.datasets import IncrementalParquetDataset

    path = tmp_path / "dt_ds" / "dt_ds.parquet"
    path.parent.mkdir(parents=True)
    pd.DataFrame(
        {
            "conda_name": ["a", "b"],
            "fetched_at": pd.to_datetime(["2020-01-02T00:00:00Z", "2020-01-01T00:00:00Z"]),
        }
    ).to_parquet(path)

    ds = IncrementalParquetDataset(filepath=str(path))
    catalog = DataCatalog(datasets={"dt_ds": ds})
    fake = FakeSession(catalog)

    @contextlib.contextmanager
    def fake_session(project_path=None, extra_params=None, env=None):
        yield fake

    monkeypatch.setattr(_session_mod, "bootstrapped_session", fake_session)

    envelope = tools.read_dataset("dt_ds")  # must NOT raise ValueError
    assert envelope["provenance_kind"] == "row-fetched-at"
    assert (
        envelope["build_stamp"]
        == datetime.datetime.fromtimestamp(
            1_577_836_800,
            tz=datetime.UTC,  # 2020-01-01T00:00:00Z (the OLDEST)
        ).isoformat()
    )
    assert (
        envelope["build_stamp_newest"]
        == datetime.datetime.fromtimestamp(
            1_577_923_200,
            tz=datetime.UTC,  # 2020-01-02T00:00:00Z
        ).isoformat()
    )


def test_read_dataset_out_of_range_fetched_at_degrades_to_unavailable(tmp_path, monkeypatch):
    """Review pass 3: raw integer epoch-NANOSECOND magnitude (one class beyond
    the ms-guard's single division) must degrade to an honest ``unavailable``
    — never abort a read whose data already loaded successfully."""
    import contextlib

    import pandas as pd
    from kedro.io import DataCatalog

    from pyforge.atlas.datasets import IncrementalParquetDataset

    ns_value = 1_700_000_000_000_000_000  # epoch-ns; // 1000 leaves µs-range
    path = tmp_path / "ns_ds" / "ns_ds.parquet"
    path.parent.mkdir(parents=True)
    pd.DataFrame({"conda_name": ["a"], "fetched_at": [ns_value]}).to_parquet(path)

    ds = IncrementalParquetDataset(filepath=str(path))
    catalog = DataCatalog(datasets={"ns_ds": ds})
    fake = FakeSession(catalog)

    @contextlib.contextmanager
    def fake_session(project_path=None, extra_params=None, env=None):
        yield fake

    monkeypatch.setattr(_session_mod, "bootstrapped_session", fake_session)

    envelope = tools.read_dataset("ns_ds")  # must NOT raise
    assert envelope["provenance_kind"] == "unavailable"
    assert envelope["build_stamp"] is None
    assert "fetched_at" in envelope["reason"]
    assert envelope["value"]  # the read itself still succeeded


def test_read_dataset_provenance_failure_never_aborts_a_successful_read(real_catalog_session, monkeypatch):
    """Review pass 3: provenance is ADVISORY (C4) — if the kind dispatch
    itself blows up AFTER ``catalog.load`` succeeded, the envelope degrades to
    ``unavailable`` naming the failure; the read must not error and the loaded
    value must come back untouched."""
    from pyforge.atlas import provenance as _provenance_mod

    def boom(catalog, name, loaded_value):
        raise RuntimeError("describe exploded")

    monkeypatch.setattr(_provenance_mod, "resolve_for_catalog_dataset", boom)

    envelope = tools.read_dataset("demo_ds")
    assert envelope["value"] is SENTINEL
    assert envelope["provenance_kind"] == "unavailable"
    assert "provenance resolution failed" in envelope["reason"]
    assert "RuntimeError" in envelope["reason"]


def test_resolve_for_catalog_dataset_non_local_parquet_degrades_honestly():
    """Review pass 3: a non-local (fsspec-remote) ``ParquetDataset`` must not
    be stat'd locally — ``_describe()["filepath"]`` is protocol-STRIPPED, so a
    local stat would yield a FALSE "not found" (or an unrelated local file's
    mtime). The protocol guard states the real limitation instead. Direct
    seam-unit call (per the spec, ``resolve_for_catalog_dataset`` stays
    directly unit-testable); ``memory://`` is the one remote-like protocol
    needing no extra deps."""
    from kedro.io import DataCatalog
    from kedro_datasets.pandas import ParquetDataset

    from pyforge.atlas import provenance as _provenance_mod

    ds = ParquetDataset(filepath="memory://bucket/x.parquet")
    catalog = DataCatalog(datasets={"mem_ds": ds})

    info = _provenance_mod.resolve_for_catalog_dataset(catalog, "mem_ds", loaded_value=None)
    assert info.kind == "unavailable"
    assert "non-local protocol 'memory'" in info.reason
    assert "not found" not in info.reason


def test_resolve_for_catalog_dataset_versioned_parquet_has_no_local_file_provenance(tmp_path):
    """DW-10-5-3: ``_describe()["filepath"]`` of a Kedro-versioned dataset is the UN-versioned base path, not the
    version actually loaded, so its mtime would describe the wrong file. A file sitting at the base path is the case
    that must not be reported as ``file-mtime``."""
    from kedro.io import DataCatalog
    from kedro.io.core import Version
    from kedro_datasets.pandas import ParquetDataset

    from pyforge.atlas import provenance as _provenance_mod

    base = tmp_path / "x.parquet"
    base.write_bytes(b"not the loaded version")
    catalog = DataCatalog(datasets={"v_ds": ParquetDataset(filepath=str(base), version=Version(None, None))})

    info = _provenance_mod.resolve_for_catalog_dataset(catalog, "v_ds", loaded_value=None)

    assert info.kind == "unavailable"
    assert info.build_stamp is None
    assert info.reason == "versioned dataset"


def test_resolve_for_catalog_dataset_request_dataset_composing_an_api_dataset_is_a_live_fetch():
    """DW-10-5-6: ``PyPIJsonRequestDataset`` COMPOSES ``APIDataset`` (``self._inner``) rather than subclassing it,
    and its ``load()`` is the live fetch, so "now" is its provenance, as for the bare ``APIDataset``."""
    import datetime

    from kedro.io import DataCatalog

    from pyforge.atlas import provenance as _provenance_mod
    from pyforge.atlas.datasets import PyPIJsonRequestDataset

    catalog = DataCatalog(datasets={"req_ds": PyPIJsonRequestDataset(url="https://pypi.invalid")})

    before = datetime.datetime.now(tz=datetime.UTC)
    info = _provenance_mod.resolve_for_catalog_dataset(catalog, "req_ds", loaded_value=None)
    after = datetime.datetime.now(tz=datetime.UTC)

    assert info.kind == "live-fetch"
    assert before <= datetime.datetime.fromisoformat(info.build_stamp) <= after


def test_resolve_row_fetched_at_normalises_milliseconds_without_the_write_boundary_warning(caplog):
    """DW-10-5-8: ``IncrementalParquetDataset._to_epoch_seconds`` warns once per ``save()``; the provenance read
    reuses it per read, where that warning is log noise proportional to read volume. The read passes ``warn=False``
    and reports the right stamps; the write boundary still warns by default."""
    import logging

    import pandas as pd

    from pyforge.atlas import provenance as _provenance_mod
    from pyforge.atlas.datasets import IncrementalParquetDataset

    frame = pd.DataFrame({"fetched_at": [1_577_923_200_000, 1_577_836_800_000]})  # 2020-01-02 and 2020-01-01, in ms

    with caplog.at_level(logging.WARNING):
        info = _provenance_mod._resolve_row_fetched_at(frame, "fetched_at")

    assert info.kind == "row-fetched-at"
    assert info.build_stamp.startswith("2020-01-01T00:00:00")
    assert info.build_stamp_newest.startswith("2020-01-02T00:00:00")
    assert not [r for r in caplog.records if "ms-magnitude" in r.getMessage()]

    with caplog.at_level(logging.WARNING):
        IncrementalParquetDataset._to_epoch_seconds(frame["fetched_at"])
    assert [r for r in caplog.records if "ms-magnitude" in r.getMessage()]


def test_resolve_row_fetched_at_reads_object_dtype_timestamp_strings():
    """Review pass 4: a ``fetched_at`` column that round-tripped through
    Parquet as object-dtype ISO-8601 STRINGS (or ``datetime.datetime``
    objects) is genuine recorded provenance. ``to_numeric`` cannot see it, so
    before pass 4 it was discarded AND misreported as "0 rows or all-NULL";
    it must now yield the real oldest/newest stamps."""
    import datetime

    import pandas as pd

    from pyforge.atlas import provenance as _provenance_mod

    frame = pd.DataFrame({"fetched_at": ["2020-01-02T00:00:00Z", "2020-01-01T00:00:00Z"]})
    assert frame["fetched_at"].dtype == object  # the shape under test

    info = _provenance_mod._resolve_row_fetched_at(frame, "fetched_at")
    assert info.kind == "row-fetched-at"
    assert (
        info.build_stamp
        == datetime.datetime.fromtimestamp(
            1_577_836_800,
            tz=datetime.UTC,  # 2020-01-01T00:00:00Z (the OLDEST)
        ).isoformat()
    )
    assert (
        info.build_stamp_newest
        == datetime.datetime.fromtimestamp(
            1_577_923_200,
            tz=datetime.UTC,  # 2020-01-02T00:00:00Z
        ).isoformat()
    )


def test_resolve_row_fetched_at_unparseable_column_states_an_honest_reason():
    """Review pass 4: a column FULL of unparseable values is not "0 rows or
    all-NULL" — claiming so is a false statement about the data on the one
    path (C4) whose entire contract is an honest reason. It must say what is
    actually wrong, and must still not crash."""
    import pandas as pd

    from pyforge.atlas import provenance as _provenance_mod

    info = _provenance_mod._resolve_row_fetched_at(
        pd.DataFrame({"fetched_at": ["not-a-time", "also-not-a-time"]}), "fetched_at"
    )
    assert info.kind == "unavailable"
    assert info.build_stamp is None
    assert "no parseable 'fetched_at' values" in info.reason
    assert "all-NULL" not in info.reason  # the false reason it used to give

    # The genuinely-empty case keeps saying so.
    empty = _provenance_mod._resolve_row_fetched_at(
        pd.DataFrame({"fetched_at": pd.Series([], dtype="float64")}), "fetched_at"
    )
    assert empty.kind == "unavailable"
    assert "0 rows or all-NULL" in empty.reason


def test_resolve_for_file_refuses_a_directory_mtime(tmp_path):
    """Review pass 4: a directory has an mtime too, but it describes the
    CONTAINER, not the data — reporting it as ``file-mtime`` is exactly the
    plausible-but-wrong stamp AD-17 exists to refuse."""
    from pyforge.atlas import provenance as _provenance_mod

    info = _provenance_mod.resolve_for_file(tmp_path)
    assert info.kind == "unavailable"
    assert info.build_stamp is None
    assert "not a regular file" in info.reason


@pytest.mark.skipif(os.geteuid() == 0, reason="root traverses regardless of mode bits")
def test_resolve_for_file_says_unreadable_not_missing(tmp_path):
    """An unreadable file must not be reported as a MISSING one.

    `resolve_for_file` splits `FileNotFoundError` from every other `OSError`
    precisely so a permissions failure or symlink loop "states what actually
    happened instead of a false 'not found'" — the honest-reason contract (C4)
    on the unavailable path. The file here exists; only traversal is denied.

    Added 2026-07-30 by the owed 10.5 follow-up review. Collapsing this branch
    into the `not found` reason was one of two surviving mutants out of seven
    injected across pass 4's surfaces: all 902 tests stayed green while the
    function reported a file that exists as absent. Its sibling directory case
    above was tested; this one was not — and it is the same false-reason defect
    class pass 4 had just fixed one function over in `_resolve_row_fetched_at`.
    """
    from pyforge.atlas import provenance as _provenance_mod

    walled = tmp_path / "walled"
    walled.mkdir()
    target = walled / "data.parquet"
    target.write_bytes(b"x")
    os.chmod(walled, 0o000)  # deny traverse, so stat() raises PermissionError
    try:
        info = _provenance_mod.resolve_for_file(target)
    finally:
        os.chmod(walled, 0o755)

    assert info.kind == "unavailable"
    assert info.build_stamp is None
    assert "not readable" in info.reason, (
        "a file that EXISTS but cannot be stat'd was reported as missing — "
        "a false reason on the path whose whole purpose is an honest one"
    )
    assert "not found" not in info.reason
    assert "PermissionError" in info.reason, "the reason must name what happened"


# -- Story 10.7: a store whose load() only reads its own file ----------------------------------------


def _refresh_store(kind: str, tmp_path):
    """One store of each class that keeps its rows in a parquet file beside a stale marker, under ``tmp_path``."""
    from pyforge.atlas.datasets import GitHubRequestDataset, PyPIJsonFanOutDataset
    from pyforge.atlas.datasets.vcs_sources import RegistryUpstreamDataset, VcsHostSeedDataset

    path = str(tmp_path / "store")
    if kind == "github":
        return GitHubRequestDataset(url="https://github.invalid/graphql", filepath=path, method="POST")
    if kind == "pypi-json":
        return PyPIJsonFanOutDataset(
            url="https://pypi.invalid", filepath=path, mapping_filepath=str(tmp_path / "absent.json")
        )
    if kind == "host":
        return VcsHostSeedDataset(url="https://gitlab.invalid/api/v4", host="gitlab", filepath=path)
    return RegistryUpstreamDataset(url="https://npm.invalid", registry="npm", filepath=path)


_WRITTEN_AT = 1_780_000_000  # 2026-05-28T20:26:40+00:00
_WRITTEN_AT_ISO = "2026-05-28T20:26:40+00:00"


def _write_store(ds) -> None:
    import pandas as pd

    ds._persist(pd.DataFrame({key: ["x"] for key in ds.merge_on}))
    os.utime(ds._store_path, (_WRITTEN_AT, _WRITTEN_AT))


def _read(ds, monkeypatch):
    @contextlib.contextmanager
    def fake_session(project_path=None, extra_params=None, env=None):
        yield FakeSession(DataCatalog(datasets={"store": ds}))

    monkeypatch.setattr(_session_mod, "bootstrapped_session", fake_session)
    return tools.read_dataset("store")


_DATED_BY_FILE = ("github", "pypi-json")


@pytest.mark.parametrize("kind", _DATED_BY_FILE)
def test_read_dataset_gives_a_refresh_stores_own_age_and_its_stale_marker(kind, tmp_path, monkeypatch):
    """``load()`` of these stores reads their file and fetches nothing, so the read is never the fetch: the stamp is
    the file's own time, and a marker a partly failed refresh left is the reason (AD-13, AD-17)."""
    ds = _refresh_store(kind, tmp_path)
    _write_store(ds)
    ds._mark_stale("repositories that failed: 1 (HTTP 500) -- they keep last-good")

    envelope = _read(ds, monkeypatch)

    assert envelope["provenance_kind"] == "file-mtime", envelope["reason"]
    assert envelope["build_stamp"] == _WRITTEN_AT_ISO
    assert envelope["reason"] == "stale: repositories that failed: 1 (HTTP 500) -- they keep last-good"


@pytest.mark.parametrize("kind", _DATED_BY_FILE)
def test_read_dataset_of_a_clean_refresh_store_is_dated_by_its_file(kind, tmp_path, monkeypatch):
    ds = _refresh_store(kind, tmp_path)
    _write_store(ds)

    envelope = _read(ds, monkeypatch)

    assert (envelope["provenance_kind"], envelope["build_stamp"]) == ("file-mtime", _WRITTEN_AT_ISO)
    assert envelope["reason"] == "not fetched this load: the copy as last fetched"


def test_read_dataset_of_a_refresh_store_never_written_says_so(tmp_path, monkeypatch):
    envelope = _read(_refresh_store("github", tmp_path), monkeypatch)

    assert (envelope["provenance_kind"], envelope["build_stamp"]) == ("unavailable", None)
    assert envelope["reason"] == "stale: store absent (never refreshed)"


@pytest.mark.parametrize("kind", ("host", "registry"))
def test_read_dataset_never_dates_a_host_or_registry_store_by_its_file(kind, tmp_path, monkeypatch):
    """A run its failure budget stopped rewrites these files with last-good rows, only to record what it asked, so the
    file's time can be today's while no row is. The answer gives the marker's reason and no time (Story 10.8)."""
    ds = _refresh_store(kind, tmp_path)
    _write_store(ds)
    ds._mark_stale("gitlab unavailable this run: ConnectionError")

    envelope = _read(ds, monkeypatch)

    assert (envelope["provenance_kind"], envelope["build_stamp"]) == ("unavailable", None)
    nothing = f"no provenance available for dataset type {type(ds).__name__}"
    assert envelope["reason"] == f"{nothing}; stale: gitlab unavailable this run: ConnectionError"

    ds._mark_stale("refresh failed: HTTPError: 401 for url: https://robot:s3@cret@mirror.invalid/simple/")
    assert _read(ds, monkeypatch)["reason"].endswith("401 for url: https://mirror.invalid/simple/")
    assert "cret" not in ds._staleness_path.read_text(encoding="utf-8")  # the catalog index gives the file's own text

    ds._clear_stale()
    assert _read(ds, monkeypatch)["reason"] == nothing


def test_read_dataset_of_an_entry_that_fetches_nothing_is_no_live_fetch(monkeypatch):
    """``AnacondaDownloadsDataset.load()`` returns an empty frame and opens no connection (Story 10.8)."""
    from pyforge.atlas.datasets import AnacondaDownloadsDataset

    envelope = _read(AnacondaDownloadsDataset(url="https://anaconda.invalid"), monkeypatch)

    assert (envelope["provenance_kind"], envelope["build_stamp"], envelope["value"]) == ("unavailable", None, [])
    assert envelope["reason"] == "no provenance available for dataset type AnacondaDownloadsDataset"
