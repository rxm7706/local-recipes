"""``pypi_intelligence`` pipeline nodes — PyPI-side intelligence (Story B2, § 5.2 / AD-3).

PURE ``DataFrame -> DataFrame`` transforms (the A2 ``test_no_inline_io.py`` denylist now
scans this module). Every fetch is DATASET-owned: the per-project ``/pypi/<name>/json``
fan-out (Phases H/R) lives in ``datasets/request_datasets.py::PyPIJsonRequestDataset``
(scheduler-gated, DW-B1-2); the Phase P BigQuery job + its two-layer cost gate live in
``datasets/request_datasets.py::BigQueryDownloadsDataset``. A node receives already-
fetched frames and only transforms them (THE CRUX).

Single-write-path (AC-2): ``phase_r_upsert_one`` (CFA:8198) + ``apply_readiness_scores``
(CFA:8484) are the shared helpers Phase R/S AND the S6 ``add-handoff`` CLI re-score
through — factored as module-level pure functions so a one-package re-score flows
through the SAME code the pipeline uses.

``# legacy: Phase <ID>`` provenance per node; ``CFA`` = ``conda_forge_atlas.py`` @ b18cbb5.
"""

from __future__ import annotations

import logging
import re
import time
from typing import Any, TypeGuard

import pandas as pd

from pyforge.atlas.datasets.refresh import RefreshRequest

logger = logging.getLogger(__name__)

# The mapping provenance tiers that must NEVER be clobbered by a later, weaker match
# (Phase C/C.5 no-clobber rule; the g10_spelling tier MUST survive as a valid
# match_source — spec:209-216, MG:79-81). The `mapping-gap` writeback itself is a B6
# node; B2 only preserves the tiers here in the Phase C mapping stage.
_PROTECTED_MATCH_SOURCES = ("parselmouth", "recipe_source_url", "g10_spelling")

# Phase H 30-day safety re-check window (seconds) — eligibility condition 3.
_PHASE_H_SAFETY_RECHECK_SECONDS = 30 * 24 * 3600

# Phase Q channels whose bulk repodata yields the per-channel `in_<channel>` BOOLs.
# Story 21.4 (Tier 1): + selfexplainml — the 5th `_CROSS_CHANNEL_SPECS` tuple in
# datasets/core_sources.py drives a 5th `in_selfexplainml` column here automatically.
_CROSS_CHANNELS = ("bioconda", "pytorch", "nvidia", "robostack", "selfexplainml")

# Tier 3 OS-distro bulk indexes (Story 23.1) — sibling to Phase Q, NOT an extension
# of ``_CROSS_CHANNELS`` (conda-channel repodata vs OS bulk indexes).
_TIER3_CHANNELS = ("homebrew", "nixpkgs", "spack", "debian", "fedora")
_PEP503_RUN_RE = re.compile(r"[-_.]+")


def _is_missing(v) -> bool:
    """Scalar-safe missing check (review-hardening): ``True`` for ``None`` / NaN,
    ``False`` for a real value INCLUDING a list/array/dict cell — ``pd.isna`` on a
    non-scalar returns an array whose truth value is ambiguous (raises ``ValueError``),
    so non-scalars are treated as present rather than crashing the node."""
    if v is None:
        return True
    if isinstance(v, (list, tuple, dict, set)):
        return False
    try:
        return bool(pd.isna(v))
    except ValueError, TypeError:
        return False


# ---------------------------------------------------------------------------
# Phase C — parselmouth conda<->PyPI mapping join
# ---------------------------------------------------------------------------


# Story 34.11: ``conda_forge_atlas.py``'s PyPI source-URL name (``_PYPI_NAME_RE``, CFA:2050), lower-cased as
# that script stores it (CFA:2089). files.pythonhosted.org serves the same /packages/source/ path;
# the script counts that host as PyPI (``_SRC_REGEX_PATTERNS``) but its name pattern omits it, so
# it is read here too (161 more rows on 2026-10-18).
_RECIPE_SOURCE_PYPI = re.compile(r"(?:pypi\.io|pypi\.org|files\.pythonhosted\.org)/packages/source/[^/]/([^/]+)/")


def recipe_source_pypi_name(url: object) -> str | None:
    """The PyPI project a recipe's source URL downloads, or ``None``."""
    m = _RECIPE_SOURCE_PYPI.search(url) if isinstance(url, str) else None
    return m.group(1).lower() if m else None


def _has(frame: pd.DataFrame | None, columns: set[str]) -> TypeGuard[pd.DataFrame]:
    return frame is not None and not frame.empty and columns <= set(frame.columns)


def _recipe_source_names(graph: pd.DataFrame | None, attribution: pd.DataFrame | None) -> dict[str, str]:
    """``conda_name -> PyPI project`` its feedstock's recipe downloads.

    Legacy Phase E maps every output Phase B.5 attributes to the feedstock (``feedstock_to_conda``,
    CFA:2283-2287); ``core_feedstock_attribution`` is that attribution. A package attribution
    has no row for falls back to the frame's anchor rows: the first whose URL names a PyPI project
    (legacy has no fallback)."""
    if not _has(graph, {"conda_name", "source_url"}):
        if graph is not None and not graph.empty:  # a last-good frame from before Story 34.11
            logger.warning("core_cf_graph_raw has no source_url column: the recipe-source tier is skipped")
        return {}
    anchors = graph.loc[graph["source_url"].notna()]
    names: dict[str, str] = {}
    attributed: set[str] = set()
    if "feedstock_name" in anchors.columns and _has(attribution, {"conda_name", "feedstock_name"}):
        by_feedstock: dict[str, str | None] = {}
        for feedstock, url in zip(anchors["feedstock_name"], anchors["source_url"], strict=True):
            by_feedstock.setdefault(feedstock, recipe_source_pypi_name(url))
        for conda, feedstock in zip(attribution["conda_name"], attribution["feedstock_name"], strict=True):
            if isinstance(conda, str) and (name := by_feedstock.get(feedstock)):
                names.setdefault(conda, name)
        attributed = set(attribution["conda_name"].dropna())
    for conda, url in zip(anchors["conda_name"], anchors["source_url"], strict=True):
        if isinstance(conda, str) and conda not in attributed and conda not in names:
            if name := recipe_source_pypi_name(url):
                names[conda] = name
    return names


def map_pypi_conda(
    pypi_parselmouth_mapping_raw: pd.DataFrame,
    core_packages_enumerated: pd.DataFrame,
    core_cf_graph_raw: pd.DataFrame | None = None,
    pypi_universe: pd.DataFrame | None = None,
    core_feedstock_attribution: pd.DataFrame | None = None,
) -> pd.DataFrame:
    # legacy: Phase C  (phase_c_parselmouth_join CFA:1744)
    """Join the parselmouth ``pypi_name -> conda_name`` mapping against the conda
    packages the core pipeline enumerated (cross-pipeline by catalog name, AD-3).

    The ``g10_spelling`` provenance tier MUST survive as a valid ``match_source`` (a
    later, weaker match may not clobber it — no-clobber rule, spec:209-216). Input
    ``pypi_parselmouth_mapping_raw``: ``pypi_name``, ``conda_name``, optional
    ``match_source`` (default ``parselmouth``). ``core_packages_enumerated`` restricts
    the mapping to REAL conda packages (``conda_name``). Output (intermediate, fed to
    Phase C.5): ``pypi_name``, ``conda_name``, ``match_source``.

    Story 34.11: ``conda_forge_atlas.py`` fills two more tiers, in its own phase order:

    1. ``name_coincidence`` -- Phase D (``_phase_d_update_working_set``, CFA:1837-1895): a PyPI
       project whose lower-cased name equals the name of a conda package with no PyPI name yet
       (``pypi_universe``). That phase checks the PyPI side first: a project already mapped to
       another conda package never matches by name (GNU ``flex`` is not PyPI ``flex``).
    2. ``recipe_source_url`` -- Phase C.5, folded into Phase E (CFA:2434-2446): every output
       attributed to a feedstock whose recipe downloads from PyPI
       (``.../packages/source/<l>/<name>/``) maps to that project
       (:func:`_recipe_source_names`). As legacy's ``COALESCE``, a name coincidence keeps its
       name and takes this label; a parselmouth row is never touched.

    These matches join the candidates Phase H fetches (Story 34.10) and the purls the vdb scan
    queries (Story 34.7).
    """
    cols = ["pypi_name", "conda_name", "match_source"]
    m = pypi_parselmouth_mapping_raw
    if m is None or m.empty or not {"pypi_name", "conda_name"} <= set(m.columns):
        m = pd.DataFrame(columns=cols)
    out = m.copy()
    if "match_source" not in out.columns:
        out["match_source"] = "parselmouth"
    else:
        # a missing per-row match_source defaults to parselmouth; a provided tier
        # (incl. g10_spelling) is preserved verbatim.
        out["match_source"] = out["match_source"].fillna("parselmouth")
    enumerated = (
        list(dict.fromkeys(c for c in core_packages_enumerated["conda_name"].dropna() if isinstance(c, str)))
        if _has(core_packages_enumerated, {"conda_name"})
        else []
    )
    recipe = _recipe_source_names(core_cf_graph_raw, core_feedstock_attribution)
    mapped = set(out["conda_name"].dropna())
    coincident: dict[str, str] = {}
    if _has(pypi_universe, {"pypi_name"}):
        projects = {str(p).lower() for p in pypi_universe["pypi_name"].dropna()}
        taken = {_PEP503_RUN_RE.sub("-", str(p)).lower() for p in out["pypi_name"].dropna()}
        for conda in enumerated:
            name = conda.lower()
            key = _PEP503_RUN_RE.sub("-", name)
            if conda in mapped or name not in projects or key in taken:
                continue
            coincident[conda] = name
            taken.add(key)
    rows = [
        {
            "pypi_name": name,
            "conda_name": conda,
            "match_source": "recipe_source_url" if conda in recipe else "name_coincidence",
        }
        for conda, name in coincident.items()
    ]
    mapped |= set(coincident)
    rows += [
        {"pypi_name": recipe[conda], "conda_name": conda, "match_source": "recipe_source_url"}
        for conda in enumerated
        if conda in recipe and conda not in mapped
    ]
    if rows:
        out = pd.concat([out, pd.DataFrame(rows, columns=cols)], ignore_index=True)
    if out.empty:
        return pd.DataFrame(columns=cols)
    # restrict to conda_names the core pipeline actually enumerated (real feedstocks)
    enum = core_packages_enumerated
    if enum is not None and not enum.empty and "conda_name" in enum.columns:
        valid = set(enum["conda_name"].dropna())
        out = out[out["conda_name"].isin(valid)]
    out = out.drop_duplicates(subset=["pypi_name", "conda_name"])
    return out[cols].reset_index(drop=True)


# ---------------------------------------------------------------------------
# Phase C.5 — source-URL-derived matches (extends the Phase C mapping)
# ---------------------------------------------------------------------------


def match_source_urls(
    pypi_conda_mapping_base: pd.DataFrame,
    pypi_json_raw: pd.DataFrame,
    core_packages_enumerated: pd.DataFrame,
) -> pd.DataFrame:
    # legacy: Phase C.5  (phase_c5_source_url_match CFA:1802)
    """Extend the Phase C mapping with source-URL-derived matches, honouring the
    **no-clobber** discipline: a ``recipe_source_url`` candidate is added ONLY for a
    ``pypi_name`` not already carried by a protected tier (``parselmouth`` /
    ``recipe_source_url`` / ``g10_spelling``). This is the node that WRITES the final
    ``pypi_conda_mapping``.

    ``pypi_json_raw`` supplies the PyPI-side source URLs; rows carrying a resolved
    ``conda_name`` (a source-URL match) become ``match_source='recipe_source_url'``
    candidates. Output: ``pypi_name``, ``conda_name``, ``match_source``.
    """
    cols = ["pypi_name", "conda_name", "match_source"]
    base = pypi_conda_mapping_base
    if base is None or base.empty:
        base = pd.DataFrame(columns=cols)
    base = base[[c for c in cols if c in base.columns]].copy()

    # already-mapped pypi_names under a protected tier — never clobber these.
    protected = (
        set(base.loc[base["match_source"].isin(_PROTECTED_MATCH_SOURCES), "pypi_name"])
        if "match_source" in base.columns
        else set(base.get("pypi_name", pd.Series(dtype=object)))
    )

    allowed_conda: set[str] = set()
    if (
        core_packages_enumerated is not None
        and not core_packages_enumerated.empty
        and "conda_name" in core_packages_enumerated.columns
    ):
        allowed_conda = {
            str(n) for n in core_packages_enumerated["conda_name"] if isinstance(n, str) and n and not _is_missing(n)
        }
    cand = pypi_json_raw
    new_rows = []
    if cand is not None and not cand.empty and {"pypi_name", "conda_name"} <= set(cand.columns):
        for pypi_name, conda_name in zip(cand["pypi_name"], cand["conda_name"]):
            if pypi_name in protected:
                continue  # no-clobber
            # skip missing OR non-string conda_name (a list/array cell is malformed —
            # scalar-safe: no pd.isna-on-array ValueError, no unhashable-key crash).
            if _is_missing(conda_name) or not isinstance(conda_name, str):
                continue
            if allowed_conda and conda_name not in allowed_conda:
                continue
            new_rows.append((pypi_name, conda_name, "recipe_source_url"))
    extra = pd.DataFrame(new_rows, columns=cols)
    out = pd.concat([base, extra], ignore_index=True)
    out = out.drop_duplicates(subset=["pypi_name", "conda_name"])
    return out[cols].reset_index(drop=True)


# ---------------------------------------------------------------------------
# Phase D — PyPI universe enumeration
# ---------------------------------------------------------------------------


def enumerate_pypi_universe(pypi_simple_index_raw: pd.DataFrame) -> pd.DataFrame:
    # legacy: Phase D  (phase_d_pypi_enumeration CFA:1947)
    """Normalize the PyPI simple index into the ``pypi_universe`` frame (7 d TTL upsert
    at the dataset level). The universe upsert is **skippable** (consumer profile /
    ``PHASE_D_UNIVERSE_DISABLED=1``, AD-6 job config) — when disabled the dataset
    yields nothing and this node degrades cleanly to an empty columned frame (AD-13).
    Input: ``pypi_name`` (+ optional ``last_serial``). Output: ``pypi_name``,
    ``last_serial``."""
    cols = ["pypi_name", "last_serial"]
    idx = pypi_simple_index_raw
    if idx is None or idx.empty or "pypi_name" not in getattr(idx, "columns", []):
        return pd.DataFrame(columns=cols)
    out = idx.copy()
    if "last_serial" not in out.columns:
        out["last_serial"] = pd.NA
    out = out.drop_duplicates(subset=["pypi_name"])
    return out[cols].reset_index(drop=True)


# ---------------------------------------------------------------------------
# Phase H — current-version fetch (serial-gated)  [AC-5]
# ---------------------------------------------------------------------------

# The 3 serial-gate conditions as SHARED predicates (review-hardening: the node AND the
# stats split now derive from ONE source of truth — no silent drift, CFA:4177-4189).


def _never_fetched(serial_at_fetch) -> bool:
    return _is_missing(serial_at_fetch)


def _serial_moved(serial_at_fetch, last_serial) -> bool:
    # NULL-safe inequality: a NULL serial_at_fetch is caught by never-fetched; a NULL
    # current serial must NOT spuriously flag moved (`!=` on NaN is always True).
    if _is_missing(serial_at_fetch) or _is_missing(last_serial):
        return False
    # Coerce both sides before comparison (matches _safety_recheck): a Parquet/JSON
    # round-trip can stringify a serial ("5"), and a raw `"5" != 5` would spuriously
    # flag "moved" → a needless full re-fetch at atlas scale (B2 follow-up review).
    saf = pd.to_numeric(serial_at_fetch, errors="coerce")
    last = pd.to_numeric(last_serial, errors="coerce")
    if pd.isna(saf) or pd.isna(last):
        # An uncoercible serial can't be proven equal → fail safe (re-fetch), the
        # pre-coercion behavior for non-numeric values.
        return True
    return last != saf


def _safety_recheck(fetched_at, now: int) -> bool:
    # 30-day safety re-check. A missing OR unparseable fetched_at means no proof of
    # freshness -> re-fetch (fail-safe toward re-fetch; never crash on a bad stamp).
    fetched_num = pd.to_numeric(fetched_at, errors="coerce")
    if pd.isna(fetched_num):
        return True
    # strictly older than 30 days, as legacy's `pypi_version_fetched_at < now - 30d` (CFA:4229)
    return (now - int(fetched_num)) > _PHASE_H_SAFETY_RECHECK_SECONDS


def phase_h_eligibility_stats(pypi_json_raw: pd.DataFrame, now: int | None = None) -> dict:
    """Split the eligible set into its three branches (legacy ``_phase_h_eligibility_stats``
    CFA:4135): ``eligible_never_fetched`` / ``eligible_serial_moved`` /
    ``eligible_safety_recheck`` (+ ``total`` / ``eligible``): the 3-condition serial gate
    (CFA:4177-4189, NULL-safe CFA:4223-4231) over a frame's rows. Story 34.10: not on the run
    path; the fan-out's own ``_eligible`` chooses what it fetches. A row can satisfy more than one branch;
    branch counts use first-match precedence (never-fetched > serial-moved >
    safety-recheck) so they sum to ``eligible``."""
    if now is None:
        now = int(time.time())
    df = pypi_json_raw
    stats = {
        "total": 0,
        "eligible": 0,
        "eligible_never_fetched": 0,
        "eligible_serial_moved": 0,
        "eligible_safety_recheck": 0,
    }
    if df is None or df.empty or "pypi_name" not in getattr(df, "columns", []):
        return stats
    stats["total"] = len(df)
    for _, r in df.iterrows():
        saf = r.get("pypi_version_serial_at_fetch")
        last = r.get("pypi_last_serial")
        fetched = r.get("fetched_at")
        never = _never_fetched(saf)
        moved = _serial_moved(saf, last)
        recheck = _safety_recheck(fetched, now)
        if not (never or moved or recheck):
            continue
        stats["eligible"] += 1
        if never:
            stats["eligible_never_fetched"] += 1
        elif moved:
            stats["eligible_serial_moved"] += 1
        else:
            stats["eligible_safety_recheck"] += 1
    return stats


def fetch_pypi_current_versions(
    pypi_json_raw: pd.DataFrame,
    pypi_universe: pd.DataFrame,
    now: int | None = None,
) -> pd.DataFrame:
    # legacy: Phase H  (phase_h_pypi_versions CFA:4517; _phase_h_eligible_pypi_names CFA:4174)
    """The current version of every fetched project (Phase H's output).

    Story 34.10: the serial gate decides what the fan-out FETCHES
    (``PyPIJsonFanOutDataset._eligible``), as legacy's decides what Phase H fetches; legacy
    then keeps every project's version. This node therefore emits every fetched row. It used
    to re-apply the gate and emit the eligible rows only, which a run that stamps the serial at
    fetch would shrink to the few projects whose serial moved; ``pypi_current_versions`` is
    overwritten each run, never merged.

    **AC-5 — the denominator.** ``pypi_json_raw`` is the already-fetched, ACTIONABLE
    slice (the fan-out is bounded at dataset level to ``v_actionable_packages WHERE
    pypi_name IS NOT NULL``); this node NEVER iterates ``pypi_universe`` (where the
    pypi-only rows live post-v20) — it only LEFT-JOINs it for the authoritative current
    ``pypi_last_serial``. That structural choice is the denominator discipline
    (CFA:4224-4225): pypi-only rows are never re-included (the pre-v7.9.0 6-hour cold-run
    bug the gate must not reintroduce).

    ``pypi_version_serial_at_fetch`` is the serial the row was fetched at; a row fetched
    before stamps existed takes the current ``pypi_last_serial`` (CFA:4293/4321/4476). **RETAIN
    ``upload_time_iso_8601``** per the current release — B9/FR-20 (``release_lag_hours``)
    consumes it downstream with NO new fetch (spec:680).

    Input ``pypi_json_raw``: ``pypi_name``, ``version``, optional ``pypi_last_serial``,
    ``pypi_version_serial_at_fetch`` (prior), ``fetched_at`` (prior), ``upload_time_iso_8601``.
    ``pypi_universe``: ``pypi_name``, ``last_serial``. Output ``pypi_current_versions``:
    ``pypi_name``, ``version``, ``pypi_last_serial``, ``pypi_version_serial_at_fetch``,
    ``upload_time_iso_8601``.
    """
    if now is None:
        now = int(time.time())
    cols = [
        "pypi_name",
        "version",
        "pypi_last_serial",
        "pypi_version_serial_at_fetch",
        "upload_time_iso_8601",
    ]
    df = pypi_json_raw
    # scope: iterate ONLY the actionable pypi_json_raw slice (never pypi_universe) —
    # pypi-only rows live in pypi_universe and MUST NOT re-enter the denominator (AC-5,
    # CFA:4224-4225). pypi_universe is joined for the current serial only.
    if df is None or df.empty or "pypi_name" not in getattr(df, "columns", []):
        return pd.DataFrame(columns=cols)
    work = df.copy()
    for c in ("version", "pypi_last_serial", "pypi_version_serial_at_fetch", "upload_time_iso_8601", "fetched_at"):
        if c not in work.columns:
            work[c] = pd.NA

    # authoritative current serial from the universe (left-join; the universe never
    # widens the row set — validate=many_to_one keeps it a pure lookup).
    uni = pypi_universe
    if uni is not None and not uni.empty and {"pypi_name", "last_serial"} <= set(uni.columns):
        # Story 34.10: matched under PEP 503, and never below the serial the row was fetched at
        # (the weekly universe can lag the same run's snapshot the fan-out stamps)
        serial_map = {
            _normalize_pypi_name(n): s
            for n, s in zip(uni["pypi_name"], uni["last_serial"], strict=True)
            if isinstance(n, str)
        }

        def _current(name: object, stored: object) -> object:
            known = [
                v
                for v in (
                    pd.to_numeric(serial_map.get(_normalize_pypi_name(str(name))), errors="coerce"),
                    pd.to_numeric(stored, errors="coerce"),
                )
                if pd.notna(v)
            ]
            return int(max(known)) if known else pd.NA

        work["pypi_last_serial"] = [
            _current(n, s) for n, s in zip(work["pypi_name"], work["pypi_last_serial"], strict=True)
        ]

    rows = []
    for _, r in work.iterrows():
        stamped = r.get("pypi_version_serial_at_fetch")
        rows.append(
            {
                "pypi_name": r["pypi_name"],
                "version": r.get("version"),
                "pypi_last_serial": r.get("pypi_last_serial"),
                # the serial it was fetched at; an unstamped row takes the current (CFA:4293)
                "pypi_version_serial_at_fetch": r.get("pypi_last_serial") if pd.isna(stamped) else stamped,
                # RETAIN upload_time_iso_8601 for B9 (do NOT discard after info.version).
                "upload_time_iso_8601": r.get("upload_time_iso_8601"),
            }
        )
    return pd.DataFrame(rows, columns=cols).reset_index(drop=True)


# ---------------------------------------------------------------------------
# Phase O — serial snapshots (90-day rolling; activity band from deltas)
# ---------------------------------------------------------------------------


def snapshot_pypi_serials(pypi_simple_index_raw: pd.DataFrame) -> pd.DataFrame:
    # legacy: Phase O  (phase_o_serial_snapshots CFA:7051)
    """Classify per-project activity from serial-snapshot deltas (NO HTTP in the node
    — the snapshot history is dataset-owned, 90-day rolling). Input: ``pypi_name``,
    ``last_serial``, ``prev_serial`` (the prior snapshot's serial, may be NULL for a
    first observation). Output: ``pypi_name``, ``last_serial``, ``serial_delta``,
    ``activity_band`` (``high`` / ``medium`` / ``low`` / ``dormant``)."""
    cols = ["pypi_name", "last_serial", "serial_delta", "activity_band"]
    idx = pypi_simple_index_raw
    if idx is None or idx.empty or "pypi_name" not in getattr(idx, "columns", []):
        return pd.DataFrame(columns=cols)
    out = idx.copy()
    if "last_serial" not in out.columns:
        out["last_serial"] = pd.NA
    if "prev_serial" not in out.columns:
        out["prev_serial"] = pd.NA

    def _delta(last, prev):
        # numeric-coerce so a non-numeric serial degrades to NA (dormant) instead of
        # crashing int() (review-hardening).
        last_n = pd.to_numeric(last, errors="coerce")
        prev_n = pd.to_numeric(prev, errors="coerce")
        if pd.isna(last_n) or pd.isna(prev_n):
            return pd.NA
        return int(last_n) - int(prev_n)

    def _band(delta):
        if delta is pd.NA or pd.isna(delta):
            return "dormant"
        d = int(delta)
        if d >= 100:
            return "high"
        if d >= 10:
            return "medium"
        if d >= 1:
            return "low"
        return "dormant"

    out["serial_delta"] = [_delta(last, prev) for last, prev in zip(out["last_serial"], out["prev_serial"])]
    out["activity_band"] = [_band(d) for d in out["serial_delta"]]
    out = out.drop_duplicates(subset=["pypi_name"])
    return out[cols].reset_index(drop=True)


# ---------------------------------------------------------------------------
# Phase P — monthly download counts (ClickHouse by default, BigQuery when an
#           attended run supplies it; every fetch is DATASET-owned, this node
#           stays PURE)  [AC-4]
# ---------------------------------------------------------------------------

_PHASE_P_COLUMNS = ["pypi_name", "month", "downloads", "downloads_source"]


def _has_downloads(df: Any) -> bool:
    return df is not None and not getattr(df, "empty", True) and "pypi_name" in getattr(df, "columns", [])


def fetch_pypi_downloads(
    pypi_clickhouse_downloads_raw: pd.DataFrame,
    pypi_bigquery_downloads_raw: pd.DataFrame,
) -> pd.DataFrame:
    # legacy: Phase P  (phase_p_pypi_downloads CFA:7352; source dispatch CFA:7387)
    """Select the Phase P source and normalize its monthly-download frame. **The node stays
    PURE**: each source's fetch lives in its DATASET.

    Story 34.9 (CAP-64): BigQuery rows win when present -- the attended, credentialed path
    covers every project (its two-layer cost gate is ``BigQueryDownloadsDataset``'s, and the
    default catalog load yields none, AD-6). Otherwise the ClickHouse public mirror's rows
    stand: the top projects by 90-day downloads, legacy's default source. ``downloads_source``
    names the source on every row, with legacy's labels: ``clickhouse-clickpy`` and
    ``bigquery-incremental`` (CFA:7543, CFA:7803). Neither
    source has rows: the node no-ops (mode-machine ``_phase_p_skip`` CFA:7342).

    ``INSERT OR IGNORE`` idempotency → drop duplicate ``(pypi_name, month)`` rows.
    Input: ``pypi_name``, ``month``, ``downloads``. Output ``pypi_downloads_monthly``:
    those columns plus ``downloads_source``, deduped."""
    if _has_downloads(pypi_bigquery_downloads_raw):
        df, source = pypi_bigquery_downloads_raw, "bigquery-incremental"
    elif _has_downloads(pypi_clickhouse_downloads_raw):
        df, source = pypi_clickhouse_downloads_raw, "clickhouse-clickpy"
    else:
        return pd.DataFrame(columns=_PHASE_P_COLUMNS)
    out = df.copy()
    for c in ("month", "downloads"):
        if c not in out.columns:
            out[c] = pd.NA
    out["downloads_source"] = source
    # INSERT OR IGNORE idempotency (CFA): first write per (pypi_name, month) wins.
    out = out.drop_duplicates(subset=["pypi_name", "month"], keep="first")
    return out[_PHASE_P_COLUMNS].reset_index(drop=True)


# ---------------------------------------------------------------------------
# Phase Q — cross-channel flags
# ---------------------------------------------------------------------------


def flag_cross_channel(pypi_cross_channel_repodata_raw: pd.DataFrame) -> pd.DataFrame:
    # legacy: Phase Q  (phase_q_cross_channel CFA:7847)
    """Pivot bulk cross-channel repodata into per-channel ``in_<channel>`` BOOLs.

    **Gap G-2(B2) decision**: the multi-channel fan-out is DATASET-owned (one
    runtime-parameterized entry + a dataset-owned loop over the channels), so the node
    receives ONE already-combined frame carrying a ``channel`` column and stays pure —
    no factory/partitioned dataset needed. Input: ``conda_name``, ``channel`` (one of
    bioconda/pytorch/nvidia/robostack/selfexplainml). Output: ``conda_name`` +
    ``in_bioconda`` / ``in_pytorch`` / ``in_nvidia`` / ``in_robostack`` /
    ``in_selfexplainml`` BOOLs (one row per conda_name)."""
    out_cols = ["conda_name"] + [f"in_{c}" for c in _CROSS_CHANNELS]
    df = pypi_cross_channel_repodata_raw
    if df is None or df.empty or not {"conda_name", "channel"} <= set(df.columns):
        return pd.DataFrame(columns=out_cols)
    rows = {}
    for conda_name, channel in zip(df["conda_name"], df["channel"]):
        # skip missing OR non-string conda_name (a list/array cell is malformed — no
        # pd.isna-on-array ValueError, no unhashable-dict-key crash).
        if _is_missing(conda_name) or not isinstance(conda_name, str):
            continue
        flags = rows.setdefault(conda_name, {f"in_{c}": False for c in _CROSS_CHANNELS})
        if channel in _CROSS_CHANNELS:
            flags[f"in_{channel}"] = True
    records = [{"conda_name": name, **flags} for name, flags in rows.items()]
    out = pd.DataFrame(records, columns=out_cols)
    return out.reset_index(drop=True)


# ---------------------------------------------------------------------------
# Tier 3 — OS-distro bulk-index channel flags (Story 23.1)
# ---------------------------------------------------------------------------


def _normalize_pypi_name(name: str) -> str:
    """PEP 503 name normalization — mirrors artifactory/identity_join.py."""
    return _PEP503_RUN_RE.sub("-", name).lower()


def flag_tier3_channels(
    discovery_homebrew_packages_raw: pd.DataFrame,
    discovery_nixpkgs_packages_raw: pd.DataFrame,
    discovery_spack_packages_raw: pd.DataFrame,
    discovery_debian_packages_raw: pd.DataFrame,
    discovery_fedora_packages_raw: pd.DataFrame,
) -> pd.DataFrame:
    """Pivot five Tier 3 bulk-index frames into per-source ``in_<source>`` BOOLs.

    Each input carries a ``name`` column (the source's raw reported name, verbatim —
    no prefix-stripping heuristics in v1). Output is keyed by PEP-503-normalized
    ``pypi_name`` plus ``in_homebrew`` / ``in_nixpkgs`` / ``in_spack`` /
    ``in_debian`` / ``in_fedora`` BOOLs (one row per distinct normalized name)."""
    out_cols = ["pypi_name"] + [f"in_{c}" for c in _TIER3_CHANNELS]
    sources = (
        ("homebrew", discovery_homebrew_packages_raw),
        ("nixpkgs", discovery_nixpkgs_packages_raw),
        ("spack", discovery_spack_packages_raw),
        ("debian", discovery_debian_packages_raw),
        ("fedora", discovery_fedora_packages_raw),
    )
    flags: dict[str, dict[str, bool]] = {}
    for channel, df in sources:
        if df is None or df.empty or "name" not in getattr(df, "columns", []):
            continue
        for name in df["name"]:
            if _is_missing(name) or not isinstance(name, str):
                continue
            key = _normalize_pypi_name(name)
            row = flags.setdefault(key, {f"in_{c}": False for c in _TIER3_CHANNELS})
            row[f"in_{channel}"] = True
    records = [{"pypi_name": key, **vals} for key, vals in flags.items()]
    return pd.DataFrame(records, columns=out_cols).reset_index(drop=True)


# ---------------------------------------------------------------------------
# Phase R — enrichment (single-write-path helpers shared with add-handoff)
# ---------------------------------------------------------------------------


def _classify_packaging_shape(row) -> str:
    """Deterministic packaging-shape classification (pure; CFA:8330 Phase R). Reads
    already-fetched hints on the row (``has_ext_modules`` / ``wheel_tags`` / ``rust``)
    — no IO."""
    tags = row.get("wheel_tags")
    tag_str = " ".join(tags) if isinstance(tags, (list, tuple)) else str(tags or "")
    if row.get("rust") or "pyo3" in tag_str.lower():
        return "rust-pyo3"
    if "none-any" in tag_str or row.get("pure_python") is True:
        return "pure-python"
    if row.get("cython"):
        return "cython"
    if row.get("has_ext_modules"):
        return "c-extension"
    if "none-any" in tag_str:
        return "pure-python"
    return "unknown"


def phase_r_fetch_one(row: dict) -> dict:
    """The per-package enrichment worker (legacy ``_phase_r_fetch_one`` CFA:8146) —
    the shared read/normalize step Phase R AND the S6 ``add-handoff`` CLI both call.
    Pure: transforms one already-fetched PyPI-JSON record into the enriched shape."""
    r = dict(row)
    out = {
        "pypi_name": r.get("pypi_name"),
        "packaging_shape": _classify_packaging_shape(r),
        "license_spdx": r.get("license_spdx"),
        "license_raw": r.get("license_raw"),
        # notes are an operator-override column — carried through verbatim (never
        # synthesised here); Phase S merges them across re-runs (AC-5).
        "notes": r.get("notes"),
    }
    return out


def phase_r_upsert_one(existing: pd.DataFrame, new_row: dict) -> pd.DataFrame:
    """**Single-write-path** (AC-2): upsert ONE enriched package into the frame
    (legacy ``phase_r_upsert_one`` CFA:8198). Phase R maps this over the candidate
    slice; the S6 ``add-handoff`` CLI re-scoring path calls the SAME helper for a
    single package — so a one-package re-score flows through identical code. Replaces
    the existing row for ``pypi_name`` (keeping the new enrichment) and appends a new
    one otherwise."""
    cols = ["pypi_name", "packaging_shape", "license_spdx", "license_raw", "notes"]
    base = existing if existing is not None and not existing.empty else pd.DataFrame(columns=cols)
    base = base[[c for c in cols if c in base.columns]].copy()
    for c in cols:
        if c not in base.columns:
            base[c] = pd.NA
    name = new_row.get("pypi_name")
    # replace-by-key; when the key itself is missing, drop any prior missing-key row so
    # a None/NaN pypi_name replaces (never duplicates) — `!= None` would keep it.
    if _is_missing(name):
        base = base[~base["pypi_name"].apply(_is_missing)]
    else:
        base = base[base["pypi_name"] != name]
    row = {c: new_row.get(c) for c in cols}
    out = pd.concat([base, pd.DataFrame([row], columns=cols)], ignore_index=True)
    return out[cols]


def enrich_pypi_intelligence(pypi_json_raw: pd.DataFrame) -> pd.DataFrame:
    # legacy: Phase R  (phase_r_pypi_json_enrich CFA:8330)
    """Enrich the top-N candidate slice (bounded at dataset level) through the shared
    single-write-path helpers (``phase_r_fetch_one`` + ``phase_r_upsert_one``, CFA:8146/8198).
    Input ``pypi_json_raw`` (candidate slice). Output ``pypi_intelligence_enriched``:
    ``pypi_name``, ``packaging_shape``, ``license_spdx``, ``license_raw``, ``notes``."""
    cols = ["pypi_name", "packaging_shape", "license_spdx", "license_raw", "notes"]
    df = pypi_json_raw
    if df is None or df.empty or "pypi_name" not in getattr(df, "columns", []):
        return pd.DataFrame(columns=cols)
    out = pd.DataFrame(columns=cols)
    for _, r in df.iterrows():
        enriched = phase_r_fetch_one(r.to_dict())
        out = phase_r_upsert_one(out, enriched)
    return out.reset_index(drop=True)


# ---------------------------------------------------------------------------
# Phase S — readiness scoring (single-write-path; notes survive re-runs)
# ---------------------------------------------------------------------------

_TEMPLATE_BY_SHAPE = {
    "pure-python": "python/noarch-recipe.yaml",
    "c-extension": "python/compiled-recipe.yaml",
    "cython": "python/compiled-recipe.yaml",
    "rust-pyo3": "python/maturin-recipe.yaml",
    "unknown": "python/noarch-recipe.yaml",
}


def _readiness_score(shape: str, license_spdx) -> int:
    """Composite ``conda_forge_readiness`` (0-100). Pure; a licensed pure-python
    package scores highest, an unknown/unlicensed one lowest."""
    score = 40
    if shape == "pure-python":
        score += 40
    elif shape in ("c-extension", "cython", "rust-pyo3"):
        score += 20
    if (
        license_spdx is not None
        and not (isinstance(license_spdx, float) and pd.isna(license_spdx))
        and str(license_spdx).strip()
    ):
        score += 20
    return max(0, min(100, score))


def apply_readiness_scores(enriched: pd.DataFrame, prior_scored: pd.DataFrame | None = None) -> pd.DataFrame:
    """**Single-write-path** (AC-2): the shared scorer Phase S AND the S6 ``add-handoff``
    CLI re-score through (legacy ``apply_readiness_scores`` CFA:8484/8489). Computes
    ``conda_forge_readiness`` (0-100) + ``recommended_template`` per row.

    **notes operator overrides survive re-runs** (AC-5): a re-score MERGES the notes
    column from ``prior_scored`` (and from the enriched frame) — it NEVER clobbers an
    operator override. Enriched-frame notes take precedence when present; otherwise the
    prior score's notes are preserved."""
    cols = ["pypi_name", "packaging_shape", "conda_forge_readiness", "recommended_template", "notes"]
    df = enriched
    if df is None or df.empty or "pypi_name" not in getattr(df, "columns", []):
        return pd.DataFrame(columns=cols)
    prior_notes = {}
    if prior_scored is not None and not prior_scored.empty and {"pypi_name", "notes"} <= set(prior_scored.columns):
        prior_notes = dict(zip(prior_scored["pypi_name"], prior_scored["notes"]))

    records = []
    for _, r in df.iterrows():
        shape = r.get("packaging_shape")
        # NaN is truthy, so `shape or "unknown"` would leak NaN into the output +
        # score/template lookup — coerce missing/empty to "unknown" explicitly.
        if _is_missing(shape) or not shape:
            shape = "unknown"
        name = r.get("pypi_name")
        enriched_note = r.get("notes")
        # notes merge: enriched override wins; else preserve prior operator note.
        note = enriched_note
        if note is None or (isinstance(note, float) and pd.isna(note)):
            note = prior_notes.get(name)
        records.append(
            {
                "pypi_name": name,
                "packaging_shape": shape,
                "conda_forge_readiness": _readiness_score(shape, r.get("license_spdx")),
                "recommended_template": _TEMPLATE_BY_SHAPE.get(shape, _TEMPLATE_BY_SHAPE["unknown"]),
                "notes": note,
            }
        )
    return pd.DataFrame(records, columns=cols).reset_index(drop=True)


def score_pypi_readiness(pypi_intelligence_enriched: pd.DataFrame) -> pd.DataFrame:
    # legacy: Phase S  (phase_s_computed_scores CFA:8546)
    """Score the enriched frame via the shared ``apply_readiness_scores`` single-write-
    path (CFA:8484). Emits ``conda_forge_readiness`` (0-100) + ``recommended_template``;
    ``notes`` operator overrides survive re-runs. Output ``pypi_intelligence_scored``."""
    return apply_readiness_scores(pypi_intelligence_enriched)


# ---------------------------------------------------------------------------
# View contracts (query-time-correct read surfaces — documented view-equivalents)
# ---------------------------------------------------------------------------


def v_pypi_intelligence_valid(pypi_intelligence_scored: pd.DataFrame) -> pd.DataFrame:
    """``v_pypi_intelligence_valid`` (CFA:615) — the query-time-correct read surface
    for scored PyPI intelligence. Consumers read the VIEW, never the raw scored table
    (AC-2). Validity filter: a package with a known packaging shape and a computed
    readiness score. Kept as a documented view-equivalent transform (not a pipeline
    node) so B2 preserves the discipline without minting an extra output."""
    df = pypi_intelligence_scored
    if df is None or df.empty:
        return pd.DataFrame(columns=getattr(df, "columns", []))
    # a frame missing the scored columns has no valid rows to surface (guard against a
    # KeyError on a mis-shaped non-empty frame — review-hardening).
    if not {"packaging_shape", "conda_forge_readiness"} <= set(df.columns):
        return df.iloc[0:0].reset_index(drop=True)
    valid = df["packaging_shape"].notna() & (df["packaging_shape"] != "unknown") & df["conda_forge_readiness"].notna()
    return df[valid].reset_index(drop=True)


# ---------------------------------------------------------------------------
# update-mapping-cache — the Q6 flat-cache EXPORT shim (§ 3.4, Story B5)
# ---------------------------------------------------------------------------

# Provenance precedence for the flat-cache collapse (no-clobber): a protected tier
# (the g10_spelling writeback + parselmouth/recipe_source_url) always wins over a
# weaker/unknown match; g10_spelling is ranked highest so it provably SURVIVES a
# collision (AC-4). Non-protected/unknown match_source -> rank 1.
_MAP_PROVENANCE_RANK = {"g10_spelling": 3, "parselmouth": 2, "recipe_source_url": 2}


def export_pypi_conda_map(pypi_conda_mapping: pd.DataFrame) -> dict:
    # legacy: update-mapping-cache  (mapping_manager.py; Q6-consolidated onto Phase C)
    """Q6 consolidation shim: export the migrated Phase C mapping (``pypi_conda_mapping``)
    to the flat ``pypi_conda_map.json`` cache (``pypi_conda_map_store``). This REPLACES the
    legacy ``update-mapping-cache`` fetch (regro/cf-graph + conda-forge-metadata API) with a
    read of the already-built LOCAL Phase C dataset — so the mapping refresh is offline-safe
    by construction (Q6 benefit; AD-13 trivially satisfied for the mapping store).

    Single writer of ``pypi_conda_map_store``. **Preserves ``g10_spelling`` provenance +
    no-clobber (AD-10):** collapsing to one ``conda_name`` per ``pypi_name``, the winning row
    is the highest-provenance match — a protected tier (g10_spelling / parselmouth /
    recipe_source_url) is NEVER clobbered by a weaker one, and g10_spelling survives a tie.

    The re-point of ``name_resolver.py`` / ``recipe-generator.py`` at Phase C directly is a
    read-only ``.claude/**`` follow-up (DW-B5-1); until then this flat file is the retained
    compatibility shim, in the ``{pypi_name: conda_name}`` format those two parse. The MERGE onto the
    last-good cache (Phase C wins; old-only keys retained) + the keep-last-good-on-empty
    discipline (AD-13) live in ``MappingCacheDataset.save`` — this node returns the export.
    """
    df = pypi_conda_mapping
    if df is None or df.empty or not {"pypi_name", "conda_name"} <= set(df.columns):
        return {}
    has_source = "match_source" in df.columns
    out: dict[str, str] = {}
    ranks: dict[str, int] = {}
    for row in df.itertuples(index=False):
        pypi_name = getattr(row, "pypi_name", None)
        conda_name = getattr(row, "conda_name", None)
        if _is_missing(pypi_name) or _is_missing(conda_name) or not isinstance(conda_name, str):
            continue
        pypi_name = str(pypi_name)
        match_source = getattr(row, "match_source", None) if has_source else None
        # match_source may be a non-string / unhashable cell (malformed) — default rank 1.
        rank = _MAP_PROVENANCE_RANK.get(match_source, 1) if isinstance(match_source, str) else 1
        # no-clobber: replace on STRICTLY higher provenance; on an EQUAL-tier collision with
        # a different conda_name, keep the lexicographically smaller name — a deterministic
        # tie-break so the export is reproducible regardless of Phase C row order.
        if (
            pypi_name not in out
            or rank > ranks[pypi_name]
            or (rank == ranks[pypi_name] and conda_name < out[pypi_name])
        ):
            out[pypi_name] = conda_name
            ranks[pypi_name] = rank
    return out


# ---------------------------------------------------------------------------
# External-refresh trigger node (Story 21.2 review fix #6) — mirrors
# ``refresh_vcs_github_store`` (``pipelines/vcs_health/nodes.py``) exactly: a PURE
# ``RefreshRequest`` producer; the real per-project ``/pypi/<name>/json`` fan-out over
# the ``pypi_conda_map_store`` candidate universe is DATASET-owned
# (``PyPIJsonFanOutDataset.fetch_candidates()``). Single writer of ``pypi_json_raw`` —
# without this trigger, ``load()`` would stay empty on every normal ``kedro run``
# (the same "dormant load()" bug the GitHub/GitLab/Codeberg/registry trigger nodes
# fixed). Gated by the existing ``params:ttls`` Phase H cadence
# (``pypi_current_versions``) rather than growing the exact-3-pinned
# ``params:refresh_cadences``.
# ---------------------------------------------------------------------------


def _ttl_cadence(ttls: dict, key: str) -> int:
    """Read a cadence (seconds) from ``params:ttls``; clamp zero/negative (Story 27.2)."""
    from pyforge.atlas.datasets.refresh import clamp_ttl_cadence

    return clamp_ttl_cadence((ttls or {}).get(key), key=key, log=logger)


def refresh_pypi_json_store(
    ttls: dict,
    pypi_conda_mapping_base: pd.DataFrame | None = None,
    pypi_universe_serial_snapshots: pd.DataFrame | None = None,
) -> RefreshRequest:
    # Story 21.2 review fix #6: single writer of pypi_json_raw (PyPIJsonFanOutDataset).
    # Story 34.2: the same run's Phase C pairs ride the request, so a fresh data root
    # (no flat pypi_conda_map_store yet) still has a candidate universe.
    """External-refresh trigger for the PyPI-JSON per-project fan-out store. PURE:
    emits the ``RefreshRequest`` ``PyPIJsonFanOutDataset.save()`` honors (cadence/
    force), which invokes the dataset-owned ``fetch_candidates()`` for the actual IO
    (KEEP that method as-is — do not duplicate fetch logic here). Cadence == the
    Phase H TTL (``pypi_current_versions``, weekly).

    Story 34.10: each candidate's current PyPI serial rides the request too, from the
    same run's Phase D snapshot (matched under PEP 503), so the fan-out can re-fetch a
    project whose serial moved -- legacy Phase H's serial gate (CFA:4174)."""
    pairs: tuple[tuple[str, str], ...] = ()
    m = pypi_conda_mapping_base
    if m is not None and not m.empty and {"pypi_name", "conda_name"} <= set(m.columns):
        pairs = tuple(
            sorted(
                {
                    (p, c)
                    for p, c in zip(m["pypi_name"], m["conda_name"], strict=True)
                    if isinstance(p, str) and p and isinstance(c, str) and c
                }
            )
        )
    serials: tuple[tuple[str, int], ...] = ()
    snap = pypi_universe_serial_snapshots
    if pairs and snap is not None and not snap.empty and {"pypi_name", "last_serial"} <= set(snap.columns):
        wanted = {_normalize_pypi_name(p): p for p, _ in pairs}
        found: dict[str, int] = {}
        for name, serial in zip(snap["pypi_name"], pd.to_numeric(snap["last_serial"], errors="coerce"), strict=True):
            if isinstance(name, str) and pd.notna(serial):
                original = wanted.get(_normalize_pypi_name(name))
                if original is not None:
                    found[_normalize_pypi_name(original)] = int(serial)  # the fan-out keys by PEP 503
        serials = tuple(sorted(found.items()))
    return RefreshRequest(
        store="pypi_json_raw",
        cadence_seconds=_ttl_cadence(ttls, "pypi_current_versions"),
        pypi_pairs=pairs,
        pypi_serials=serials,
    )


def _tier3_refresh_request(ttls: dict, store: str) -> RefreshRequest:
    """Shared trigger helper for the five Tier 3 external-refresh stores (Story 23.1)."""
    return RefreshRequest(store=store, cadence_seconds=_ttl_cadence(ttls, store))


def refresh_discovery_homebrew_store(ttls: dict) -> RefreshRequest:
    return _tier3_refresh_request(ttls, "discovery_homebrew_packages_raw")


def refresh_discovery_nixpkgs_store(ttls: dict) -> RefreshRequest:
    return _tier3_refresh_request(ttls, "discovery_nixpkgs_packages_raw")


def refresh_discovery_spack_store(ttls: dict) -> RefreshRequest:
    return _tier3_refresh_request(ttls, "discovery_spack_packages_raw")


def refresh_discovery_debian_store(ttls: dict) -> RefreshRequest:
    return _tier3_refresh_request(ttls, "discovery_debian_packages_raw")


def refresh_discovery_fedora_store(ttls: dict) -> RefreshRequest:
    return _tier3_refresh_request(ttls, "discovery_fedora_packages_raw")


# ---------------------------------------------------------------------------
# Mapping gap — why an enumerated package has no PyPI name (Story 37.9)
# ---------------------------------------------------------------------------

MAPPING_GAP_COLUMNS = [
    "conda_name",
    "classification",
    "match_source",
    "match_confidence",
    "candidate",
    "transform",
]
#: legacy mapping_gap's three buckets (the S2 contract)
MAPPING_GAP_CLASSES = ("python_track", "non_python_with_identity", "non_python_no_identity")
#: the source legacy writes a recovered name with (``mapping_gap.py`` RECOVER_SQL)
MAPPING_GAP_SOURCE = "g10_spelling"


def _fold(name: str) -> str:
    """legacy ``mapping_gap.fold_name``: PEP 503's fold, for membership only."""
    return _PEP503_RUN_RE.sub("-", name.lower())


def _spelling_candidates(conda_name: str) -> dict[str, str]:
    """legacy ``spelling_candidates``: up to four inverse-G10 transforms, transform name to candidate."""
    candidates = {"bare": conda_name}
    if conda_name.endswith("-py"):
        candidates["strip-py"] = conda_name[: -len("-py")]
    if conda_name.endswith("-python"):
        candidates["strip-python"] = conda_name[: -len("-python")]
    if conda_name.startswith("python-"):
        candidates["strip-python-prefix"] = conda_name[len("python-") :]
    return candidates


def _empty_mapping_gap() -> pd.DataFrame:
    return pd.DataFrame({column: pd.Series(dtype="string") for column in MAPPING_GAP_COLUMNS})


def classify_mapping_gap(
    core_packages_enumerated: pd.DataFrame | None,
    pypi_conda_mapping: pd.DataFrame | None,
    core_dependencies: pd.DataFrame | None,
    vcs_upstream_versions: pd.DataFrame | None,
    vcs_registry_versions: pd.DataFrame | None,
    pypi_universe: pd.DataFrame | None,
) -> pd.DataFrame:
    # legacy: mapping_gap.py classify + recover  (read-only; --write stays CLI-only)
    """The mapping-gap board's table: one row per enumerated package with no PyPI name, and why.

    ``classification`` is legacy's: ``python_track`` when the package has a ``run`` dependency on python or a
    PyPI upstream, ``non_python_with_identity`` when it has any other upstream (a VCS host or a registry), else
    ``non_python_no_identity``. For a python-track package the offline recovery looks its name up in the PyPI
    universe under legacy's four spellings (bare, and without a ``-py``, ``-python`` or ``python-`` affix), PEP 503
    folded:

    - one hit under the bare spelling that no mapped package claims: ``match_source`` ``g10_spelling``,
      ``match_confidence`` ``likely`` and the ``candidate``;
    - several hits: ``ambiguous``; a hit another package's PyPI name already folds to: ``collision``; a hit only
      under an affix transform: ``uncorroborated`` (legacy's tvm-py trap: a transform can land on another
      project); no hit: ``unrecovered``.

    Legacy also corroborates with the grayskull cache and the purl-associator bundle and then writes ``verified``;
    atlas holds neither keyed by conda name, so nothing here is ``verified``, and nothing is written back. A
    non-python package has no ``match_*`` value."""
    enumerated = core_packages_enumerated
    if enumerated is None or enumerated.empty or "conda_name" not in enumerated.columns:
        return _empty_mapping_gap()
    mapping = pypi_conda_mapping if pypi_conda_mapping is not None else pd.DataFrame()
    mapped: set[str] = set()
    claimed: dict[str, str] = {}
    if {"conda_name", "pypi_name"} <= set(mapping.columns):
        rows = mapping.dropna(subset=["conda_name", "pypi_name"])
        rows = rows[rows["pypi_name"].astype(str) != ""].sort_values("conda_name", kind="stable")
        mapped = set(rows["conda_name"].astype(str))
        for pypi_name, conda_name in zip(rows["pypi_name"].astype(str), rows["conda_name"].astype(str), strict=True):
            claimed.setdefault(_fold(pypi_name), conda_name)
    working = sorted(set(enumerated["conda_name"].dropna().astype(str)) - mapped)
    if not working:
        return _empty_mapping_gap()

    python_dep: set[str] = set()
    deps = core_dependencies
    if deps is not None and {"conda_name", "depends_on", "dep_type"} <= set(deps.columns):
        run_python = deps[(deps["depends_on"] == "python") & (deps["dep_type"] == "run")]
        python_dep = set(run_python["conda_name"].dropna().astype(str))
    # Legacy's sources include 'pypi' (Phase H's mirror rows); atlas's hosts are github/gitlab/codeberg and its
    # registries npm/cran/cpan/luarocks/crates/rubygems/maven/nuget, so the 'pypi' test below is dormant until a
    # producer emits one -- python-track then rests on the run dependency on python (as it does in practice)
    sources: dict[str, set[str]] = {}
    for frame, column in ((vcs_upstream_versions, "host"), (vcs_registry_versions, "registry")):
        if frame is not None and {"conda_name", column} <= set(frame.columns):
            known = frame.dropna(subset=["conda_name", column])
            for name, source in zip(known["conda_name"].astype(str), known[column].astype(str), strict=True):
                sources.setdefault(name, set()).add(source.lower())

    universe: dict[str, set[str]] = {}
    if pypi_universe is not None and "pypi_name" in pypi_universe.columns:
        for name in pypi_universe["pypi_name"].dropna().astype(str):
            universe.setdefault(_fold(name), set()).add(name)

    records = []
    for conda_name in working:
        upstream = sources.get(conda_name, set())
        if conda_name in python_dep or "pypi" in upstream:
            classification = "python_track"
        elif upstream:
            records.append({"conda_name": conda_name, "classification": "non_python_with_identity"})
            continue
        else:
            records.append({"conda_name": conda_name, "classification": "non_python_no_identity"})
            continue
        hits: dict[str, str] = {}
        for transform, candidate in _spelling_candidates(conda_name).items():
            for stored in sorted(universe.get(_fold(candidate), ())):
                hits.setdefault(stored, transform)
        row: dict[str, Any] = {"conda_name": conda_name, "classification": classification}
        if not hits:
            row["match_confidence"] = "unrecovered"
        elif len(hits) > 1:
            row["match_confidence"] = "ambiguous"
        else:
            chosen, transform = next(iter(hits.items()))
            row.update({"candidate": chosen, "transform": transform})
            claimant = claimed.get(_fold(chosen))
            if claimant and claimant != conda_name:
                row["match_confidence"] = "collision"
            elif transform != "bare":
                row["match_confidence"] = "uncorroborated"
            else:
                claimed[_fold(chosen)] = conda_name  # legacy's intra-run claim
                row.update({"match_source": MAPPING_GAP_SOURCE, "match_confidence": "likely"})
        records.append(row)
    out = pd.DataFrame.from_records(records)
    for column in MAPPING_GAP_COLUMNS:
        if column not in out.columns:
            out[column] = pd.NA
    return out[MAPPING_GAP_COLUMNS].astype("string").reset_index(drop=True)
