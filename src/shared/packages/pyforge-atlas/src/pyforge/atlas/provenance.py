"""Dataset build-provenance resolution (Story I4, AD-17, AUD-ATLAS-043/044).

A payload's provenance is the data's OWN recorded build time, never a
read-time clock stand-in (a read-time stamp cannot distinguish fresh data
from a month-old dataset that simply got read "now" — the bad_spec pass 1
of this story was rejected for exactly that fabrication). This module derives
the real provenance by dataset KIND, dispatched via ``isinstance`` on the
catalog's own dataset object — never a hardcoded name list:

- ``IncrementalParquetDataset`` -> its own ``fetched_at`` column (oldest +
  newest recorded row timestamp).
- ``kedro_datasets.pandas.ParquetDataset`` -> the materialized file's mtime.
- a ``SnapshotHistoryDataset`` store, read by path (``resolve_for_snapshot_history``, Story 37.13) -> its latest
  ``snapshot_at`` (``snapshot-at``), with its AD-13 marker's reason while it carries one.
- the GitHub and PyPI JSON stores a refresh node fills -> their file's mtime, with the AD-13 marker's reason while
  they carry one. Each composes an ``APIDataset``, but its read is no fetch.
- ``kedro_datasets.api.APIDataset`` -> ``now`` (the read genuinely IS the
  fetch for a live API source).
- anything else -> ``null`` + a stated reason (a REQUIRED, valid, non-error
  response — never a fabricated value), with its AD-13 marker's reason while it keeps one (Story 10.8).

Lives OUTSIDE ``mcp/`` on purpose: ``mcp/tools.py``'s AD-7 AST gate
(``tests/unit/mcp/test_no_business_logic_in_tool_bodies.py``) denies importing
pandas/numpy/duckdb/sqlite3/sqlalchemy/ibis/pyarrow in the gated MCP files
and pins every call in a tool body to an allowlisted seam root, so this is
the one place both the MCP read surface AND the dashboard route their
catalog/dataset introspection through (a single seam call each), free to use
pandas/kedro_datasets.

Provenance is ADVISORY: resolution failure must never abort a read that
already succeeded — every resolver degrades to ``unavailable`` + a reason,
and ``load_with_provenance`` backstops the whole dispatch.
"""

from __future__ import annotations

import datetime
import os
import re
import stat
import warnings
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pandas as pd
import pyarrow.parquet as pq
from kedro_datasets.pandas import ParquetDataset

from pyforge.atlas.datasets import (
    AnacondaDownloadsDataset,
    CfGraphTarballDataset,
    GitHubRequestDataset,
    IncrementalParquetDataset,
    JSONSourceDataset,
    LastGoodFrameDataset,
    PyPIClickHouseDownloadsDataset,
    PyPIJsonFanOutDataset,
    RepodataUploadsDataset,
    S3DownloadStatsDataset,
    VulnerabilityFeedDataset,
)
from pyforge.atlas.datasets.snapshot_history import read_staleness

SCHEMA_VERSION = "1"

#: the ``user:password@`` of a URL, which a marker's reason can quote from an error's text
_USERINFO = re.compile(r"(?<=://)[^/\s@]+@")


@dataclass(frozen=True)
class ProvenanceInfo:
    """The provenance verdict for one dataset read: a KIND + timestamp(s), or
    an honest ``unavailable`` + reason. Never a computed staleness VERDICT —
    the consumer judges staleness from the timestamp(s) itself."""

    kind: str
    build_stamp: str | None
    build_stamp_newest: str | None = None
    reason: str | None = None

    def __post_init__(self) -> None:
        """Story 10.8: no reason leaves here with a credential a mirror's URL carried."""
        if self.reason is not None:
            object.__setattr__(self, "reason", _USERINFO.sub("", self.reason))


def _iso(epoch_seconds: float) -> str:
    """Epoch seconds -> ISO-8601 (UTC)."""
    return datetime.datetime.fromtimestamp(epoch_seconds, tz=datetime.UTC).isoformat()


def _api_dataset_cls() -> type | None:
    """``kedro_datasets.api.APIDataset``, imported lazily: that module hard-
    imports ``requests`` (a kedro-datasets extra the member manifests do not
    declare), so a module-level import here would make ``requests`` an
    undeclared import-time dependency of the whole MCP surface + dashboard —
    the AUD-ATLAS-010 failure class. The catalog machinery imports it anyway
    the moment an ``api.APIDataset`` catalog entry is instantiated, so the
    lazy import only ever pays what the read already required."""
    try:
        from kedro_datasets.api import APIDataset
    except ImportError:
        return None
    return APIDataset


def resolve_for_file(path: str | os.PathLike[str]) -> ProvenanceInfo:
    """``file-mtime`` provenance: the materialized file's own mtime, or
    ``unavailable`` when the file does not (yet) exist — a missing backing
    file is an honest, non-error state (e.g. the composed store not yet
    populated), never a crash. A single ``stat()`` call (no separate
    ``exists()`` check) avoids a TOCTOU race where the file disappears
    between the check and the read; a non-ENOENT failure (permissions, a
    symlink loop) states what actually happened instead of a false
    "not found". A non-regular path (a directory) has an mtime too, but it
    is the mtime of the CONTAINER, not of the data — reporting it would be
    exactly the plausible-but-wrong stamp this module exists to refuse."""
    p = Path(path)
    try:
        st = p.stat()
    except FileNotFoundError:
        return ProvenanceInfo(
            kind="unavailable",
            build_stamp=None,
            reason=f"backing file not found: {p}",
        )
    except OSError as exc:
        return ProvenanceInfo(
            kind="unavailable",
            build_stamp=None,
            reason=f"backing file not readable: {p} ({type(exc).__name__})",
        )
    if not stat.S_ISREG(st.st_mode):
        return ProvenanceInfo(
            kind="unavailable",
            build_stamp=None,
            reason=f"backing path is not a regular file: {p}",
        )
    try:
        return ProvenanceInfo(kind="file-mtime", build_stamp=_iso(st.st_mtime))
    except ValueError, OverflowError, OSError:
        # Same backstop `_resolve_row_fetched_at` already applies to its own
        # `_iso` calls. It matters MORE here: `build_dashboard` calls this
        # outside `load_with_provenance`'s advisory-failure guard, so an
        # unconvertible mtime would take down the whole dashboard build.
        return ProvenanceInfo(
            kind="unavailable",
            build_stamp=None,
            reason=f"backing file mtime out of convertible range: {p} ({st.st_mtime!r})",
        )


def resolve_for_snapshot_history(path: str | os.PathLike[str], column: str = "snapshot_at") -> ProvenanceInfo:
    """``snapshot-at`` provenance for a ``SnapshotHistoryDataset`` (Story 37.13): the latest snapshot's own recorded
    time, never the store file's mtime, or ``unavailable`` + a reason when the store is absent, unreadable or holds no
    snapshot time. While the store carries its AD-13 marker (its last save appended no snapshot), the reason says
    ``stale: <the marker's reason>``; a marker that cannot be read says so and reads as stale too."""
    p = Path(path)
    marker = read_staleness(p)
    stale = None
    if marker is not None and marker.stale:
        stale = f"stale: {marker.reason}"
        if marker.marked_at > 0:
            try:
                stale += f" (marked {_iso(marker.marked_at)})"
            except ValueError, OverflowError, OSError:
                pass

    def _gap(reason: str) -> ProvenanceInfo:
        """``unavailable``, keeping the marker's reason beside the store's."""
        return ProvenanceInfo(
            kind="unavailable", build_stamp=None, reason=reason if stale is None else f"{reason}; {stale}"
        )

    found = resolve_for_file(p)
    if found.kind == "unavailable":
        return _gap(str(found.reason))
    try:
        if column not in pq.read_schema(p).names:
            return _gap(f"no {column!r} column in {p}")
        values = pd.read_parquet(p, columns=[column])[column]
    except Exception as exc:  # a truncated write: advisory, never a crash
        return _gap(f"snapshot store unreadable: {p} ({type(exc).__name__})")
    seconds = pd.to_numeric(values, errors="coerce").dropna()
    if seconds.empty:
        return _gap(f"no {column!r} recorded in {p}")
    try:
        stamp = _iso(float(seconds.max()))
    except ValueError, OverflowError, OSError:
        return _gap(f"latest {column!r} out of convertible range: {p} ({seconds.max()!r})")
    return ProvenanceInfo(kind="snapshot-at", build_stamp=stamp, reason=stale)


def _datetime_to_epoch_seconds(col: Any) -> Any:
    """Datetime-typed column -> epoch seconds via unit-aware arithmetic
    (datetime64[ns]/[us]/[s], tz-aware or naive-as-UTC all collapse
    correctly). NOT ``to_numeric``, which on datetime64 yields raw µs/ns
    integers the ms-guard's single division cannot bring into range."""
    return (pd.to_datetime(col, utc=True) - pd.Timestamp("1970-01-01", tz="UTC")).dt.total_seconds()


def _resolve_row_fetched_at(loaded_value: Any, column: str) -> ProvenanceInfo:
    """``row-fetched-at`` provenance: the OLDEST/newest ``fetched_at`` values
    actually recorded in the loaded frame. A datetime-typed column (a bypass
    writer persisting ``pd.Timestamp``s) converts unit-independently first.
    Numeric millisecond-magnitude values are then normalized to seconds via
    ``IncrementalParquetDataset``'s OWN documented ms-guard (DW-A3-P10) —
    reused directly (not reimplemented) so the two stay in lockstep by
    construction. A column that coerces to NOTHING numerically and is not
    numeric to begin with gets one more chance as a datetime (the object-dtype
    ISO-string / ``datetime.datetime`` shapes a bypass writer round-trips
    through Parquet are genuine recorded provenance ``to_numeric`` simply
    cannot see) — tried only AFTER the numeric path so a numeric column is
    never re-interpreted as a date. Anything still outside
    ``datetime.fromtimestamp``'s range (e.g. raw epoch-µs/ns integers)
    degrades to ``unavailable`` — never a crash — as does an empty frame or
    an all-NULL column."""
    if column not in loaded_value.columns:
        return ProvenanceInfo(
            kind="unavailable",
            build_stamp=None,
            reason=f"no {column!r} column in the loaded frame",
        )
    col = loaded_value[column]
    if pd.api.types.is_datetime64_any_dtype(col):
        col = _datetime_to_epoch_seconds(col)
    seconds = IncrementalParquetDataset._to_epoch_seconds(col, warn=False).dropna()
    if seconds.empty and not pd.api.types.is_numeric_dtype(col):
        with warnings.catch_warnings():
            # This parse is a SPECULATIVE probe on a column we already know is
            # not numeric — pandas' "could not infer format" UserWarning is
            # about our guess, not about the operator's data, and leaking it
            # would read as a data defect on a path that degrades quietly.
            warnings.simplefilter("ignore", UserWarning)
            parsed = pd.to_datetime(col, utc=True, errors="coerce")
        if parsed.notna().any():
            seconds = _datetime_to_epoch_seconds(parsed).dropna()
    if seconds.empty:
        return ProvenanceInfo(
            kind="unavailable",
            build_stamp=None,
            # Say which of the two it actually is: claiming "0 rows or
            # all-NULL" about a column that is FULL of unparseable values is
            # a false reason, and an honest reason is the whole contract on
            # the unavailable path (C4).
            reason=(
                f"no {column!r} values recorded (0 rows or all-NULL)"
                if col.isna().all()
                else f"no parseable {column!r} values (dtype {col.dtype})"
            ),
        )
    try:
        return ProvenanceInfo(
            kind="row-fetched-at",
            build_stamp=_iso(float(seconds.min())),
            build_stamp_newest=_iso(float(seconds.max())),
        )
    except ValueError, OverflowError, OSError:
        return ProvenanceInfo(
            kind="unavailable",
            build_stamp=None,
            reason=(f"{column!r} values out of convertible range (min {seconds.min()!r}, max {seconds.max()!r})"),
        )


def resolve_for_catalog_dataset(catalog: Any, name: str, loaded_value: Any) -> ProvenanceInfo:
    """Dispatch on ``catalog[name]``'s actual TYPE (never an enumerated/
    hardcoded name list) to derive ``loaded_value``'s genuine provenance."""
    dataset = catalog[name]
    if isinstance(dataset, IncrementalParquetDataset):
        column = dataset._describe()["fetched_at_column"]
        return _resolve_row_fetched_at(loaded_value, column)
    if isinstance(dataset, ParquetDataset):
        described = dataset._describe()
        protocol = described.get("protocol")
        if protocol not in (None, "", "file", "local"):
            return ProvenanceInfo(
                kind="unavailable",
                build_stamp=None,
                reason=f"non-local protocol {protocol!r}: cannot stat the backing file locally",
            )
        if described.get("version"):
            return ProvenanceInfo(kind="unavailable", build_stamp=None, reason="versioned dataset")
        return resolve_for_file(described["filepath"])
    marked = (
        JSONSourceDataset,
        CfGraphTarballDataset,
        S3DownloadStatsDataset,
        PyPIClickHouseDownloadsDataset,
        RepodataUploadsDataset,
        VulnerabilityFeedDataset,
        LastGoodFrameDataset,
        GitHubRequestDataset,
        PyPIJsonFanOutDataset,
    )
    source = dataset if isinstance(dataset, marked) else getattr(dataset, "source", None)
    if isinstance(source, marked):
        # Story 34.1: a fresh fetch is "now"; a load that served last-good (or nothing) says
        # so, with the copy's own mtime and the AD-13 marker's reason -- never "now".
        # Story 34.2: a dataset that composes one (ParselmouthMappingDataset) reports it.
        # Story 34.3: CfGraphTarballDataset keeps the same marker beside its parquet copy.
        # Story 34.4: S3DownloadStatsDataset's copy is its month cache, dated by its manifest;
        # a load that fetched nothing (its flag off) served that copy as it stood.
        # Story 34.9: PyPIClickHouseDownloadsDataset keeps the same marker beside its last-good.
        # Story 37.6: RepodataUploadsDataset's copy is its subdir cache, dated by its manifest.
        # Story 34.12: the KEV, EPSS and CWE feeds keep last-good beside the same marker.
        # Story 34.15: the feedstock-outputs, repodata and PyPI simple-index sources keep it the same way.
        # Story 10.7: a read of the GitHub or PyPI JSON store opens its file and fetches nothing. The host and registry
        # stores are left out: a run that got nothing rewrites their file, so its time is not their rows' (DW-atlas-10-7).
        marker = source.staleness()
        last_good = source.last_good_path
        fetched = bool(getattr(source, "refreshed", True))
        if last_good is None or (marker is None and fetched):
            return ProvenanceInfo(
                kind="live-fetch",
                build_stamp=datetime.datetime.now(tz=datetime.UTC).isoformat(),
            )
        copy = resolve_for_file(last_good)
        if marker is not None:
            reason = f"stale: {marker.reason}"
        elif copy.kind == "unavailable":
            reason = f"not fetched this load, and no copy: {copy.reason}"
        else:
            reason = "not fetched this load: the copy as last fetched"
        return ProvenanceInfo(kind=copy.kind, build_stamp=copy.build_stamp, reason=reason)
    api_dataset = _api_dataset_cls()
    inner = getattr(dataset, "_inner", None)
    # Story 10.8: AnacondaDownloadsDataset holds an APIDataset too, but its load() returns an empty frame and asks nothing.
    fetches = not isinstance(dataset, AnacondaDownloadsDataset)
    if api_dataset is not None and fetches and (isinstance(dataset, api_dataset) or isinstance(inner, api_dataset)):
        # The read IS the fetch — "now" is the genuine provenance, not a
        # fabricated stand-in (the one kind where wall-clock-now is correct).
        return ProvenanceInfo(
            kind="live-fetch",
            build_stamp=datetime.datetime.now(tz=datetime.UTC).isoformat(),
        )
    reason = f"no provenance available for dataset type {type(dataset).__name__}"
    # Story 10.8: a store that keeps an AD-13 marker shows it. No time goes with it: some of these files are written by
    # a run that fetched nothing (a host's or a registry's, to record what it asked), so a file's time is not its rows'.
    staleness = getattr(dataset, "staleness", None)
    marker = staleness() if callable(staleness) else None
    if marker is not None and marker.stale:
        reason = f"{reason}; stale: {marker.reason}"
    return ProvenanceInfo(kind="unavailable", build_stamp=None, reason=reason)


def load_with_provenance(catalog: Any, name: str) -> tuple[Any, ProvenanceInfo]:
    """Load ``name`` from ``catalog`` AND resolve its provenance in ONE
    function — the ``.load(name)`` call itself lives HERE (not in
    ``mcp/tools.py``) so a caller under the AD-7 AST gate only touches the
    session seam (``_session.loaded_catalog(s)``) ONCE per read, instead of
    binding ``catalog`` and then calling ``catalog.load(name)`` a second time
    (each ``loaded_catalog(s)`` access rebuilds a fresh ``DataCatalog`` from
    ``catalog.yml`` — kedro's ``KedroContext.catalog`` is an uncached
    property). An unknown ``name`` still raises here and propagates up
    unchanged — the envelope wraps only the success path. Provenance itself
    is ADVISORY: once the load has succeeded, ANY resolution failure degrades
    to ``unavailable`` + a reason instead of aborting the read (C4)."""
    value = catalog.load(name)
    try:
        info = resolve_for_catalog_dataset(catalog, name, value)
    except Exception as exc:  # the whole point: never abort a succeeded read
        info = ProvenanceInfo(
            kind="unavailable",
            build_stamp=None,
            reason=f"provenance resolution failed ({type(exc).__name__}: {exc})",
        )
    return value, info
