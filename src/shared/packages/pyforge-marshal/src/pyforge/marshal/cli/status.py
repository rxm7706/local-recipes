"""``marshal status`` (Story 5.1, FR-36/AD-5) -- a NEW top-level command,
sibling to ``homes``/``deploy``/``land``/``retire``: one row per loop home
across the whole fleet, reporting RUNTIME state (idle/running/paused-on-
escalation/stopped/unsupervised), the current story, elapsed time, and
budget consumed -- derived ENTIRELY from journals and run state, never from
any hand-maintained file (AD-5). ``marshal homes`` (Story 1.6) already
enumerates every home and verifies its Tier-3 ISOLATION; this command is a
DIFFERENT, sibling concern -- runtime state, not structural correctness --
and coexists with it rather than replacing it.

**Fleet enumeration mirrors ``marshal homes``/``marshal retire`` exactly**
(``VcsPort.list_worktrees`` against the repo root resolved from
``Path.cwd()``, every entry whose ``.branch`` starts with ``"loop/"`` names
one project's slug). ``--project SLUG`` scopes the report to one project
(the SAME precedent ``marshal retire`` already establishes) -- a slug
naming no currently-attached loop home reports a clean, empty
``data.homes: []``, never a finding (the spec's own I/O matrix: "a typo/
torn-down project").

**Per-home evidence gathering reuses ``cli/loop_run.py``'s own established read
sequence** (``_latest_run_dir``, imported locally to avoid the documented
``cli.deploy``/``cli.init`` load-order cycle, mirrored here for the
identical reason ``cli/retire.py``'s own local import already documents):
the most recent Marshal run directory for a project supplies its own
journal, folded via ``core.journal.fold`` (the SAME read mechanism
``cli/loop_run.py::_resolve_harness_run_id_for_resume`` already established --
never a second, independent journal-reading mechanism) to recover the
supervisor's own self-journaled pid (``cli/loop_run.py``'s own loop-launch
outcome payload, ``{"pid": launch_result.pid, "harness_run_id": ...}``) and,
best-effort, the last ``"budget-usage"`` observation's ``cost_estimate``
(Story 3.6's own supervisor-journaled quantity -- reported, never
recomputed live, per NFR-14). When that payload's own ``harness_run_id``
was journaled ``null`` (a launch-time poll timeout, ``MRS-LOOP-004``) and
``_resolve_harness_run_id_for_resume`` can't recover it either (it re-reads
the SAME poisoned field), ``_discover_harness_run_id_by_filesystem``
(2026-08-15) recovers it by listing ``<home>/.bmad-loop/runs/`` directly --
see that function's own docstring. ``HarnessPort.run_status_snapshot`` (keyed by
the SAME recovered ``harness_run_id``) supplies bmad-loop's own
``paused_stage``/``finished``/``tasks``. ``core.status.derive_home_state``
(Story 5.1's own new pure function) turns those facts into one of the
closed 5-value state vocabulary, with ``ProcessPort.is_alive(pid)``
(Story 3.4's own supervisor-liveness primitive) overriding every other
derived state for a dead supervisor on a run that has not itself finished
-- UNLESS the SAME probe, applied to the engine's own already-recovered
launch pid, confirms the engine itself is still alive (Story 5.8: a dead
supervisor sidecar does not by itself prove the run is dead; see
``core.status.derive_home_state``'s own docstring for the one-directional
softening rule).

**A malformed/unreadable journal for one home never aborts the sweep**
(mirrors ``marshal retire``'s own "one project's bad data never blocks the
rest of the fleet" precedent): that row alone degrades to an ``"unknown"``-
shaped state with one ``MRS-STATUS-002`` WARN naming the home; every other
home's row is unaffected. The SAME code also covers the coarser failure of
``VcsPort.list_worktrees`` itself raising (the fleet cannot even be
enumerated) -- reported as one WARN over an otherwise-empty report, never a
crash.

No ``sprint-status.yaml``, ledger, or any other hand-maintained feed of
STORY STATE is ever read for the fleet summary or ``--run`` detail views
above (AD-5's own explicit prohibition) -- see ``core/status.py``'s own
module-level docstring section for the pure derivation core this module
feeds.

One narrow, deliberate qualification (Story 4.14, correction 2026-08-10):
the fleet summary DOES now read a hand-maintained tracked file -- each
patch-carrying home's own ``marshal-policy.toml`` -- via
``_merged_keys_for_slug``. That is CONFIGURATION (the project's
``merge_subject_template``), never a claim about any story's state, so
AD-5's prohibition is untouched: the durability answer still comes only
from git. Stated explicitly because the unqualified sentence above was
false for one release and a maintainer reading top-down would otherwise
hit it 1,300 lines before the code that contradicts it.

**Story 5.4's ``--reconcile-ledger`` view is the ONE deliberate exception**
(FR-39/FR-40): it reads the station's TRACKED plans through the ticket tree
(marshal Story 139.18; it read the v6 ``sprint-status-ledger.yaml`` twin
before) -- never the gitignored Tier-3 feed AD-5 forbids everywhere else in
this module -- explicitly to compare the plans that read ``done`` against
git's own durably-merged story keys and report any disagreement by name. It
writes nothing. See ``_reconcile_ledger``'s own docstring below.

**Story 139.18 shows each station's tickets** (CAP-60, CAP-312): the fleet
summary carries ``data.tickets``, one board per station whose initiative the
checkout holds (only ``--project``'s when given), read through
``pyforge.core.ticket_tree`` and shown through the status table's one board
view (``core.status.ticket_board_view``): a ``built`` ticket as awaiting
landing, a ``blocked`` one with its ``blocked_reason``, and a ``done`` one as
landed only with its merge on ``main`` (the same landing history the
failed-patch fold reads, at most once). See ``station_ticket_board``.

**Story 5.5 adds durability as a reported fleet-status DIMENSION**
(FR-62/AD-48): the fleet-summary path runs the EXISTING, already-shipped
``scripts/unpushed_work_check.py --json --branches-only`` detector ONCE
per invocation and folds its own ``unpushed-branch`` findings onto each
home's own row by matching ``ref == f"loop/{slug}"`` -- never a second,
independently-maintained branch-vs-remote diff. See
``_gather_unpushed_work_findings``'s own docstring below.

**Story 4.14 adds a SIBLING durability signal, failed-story patches**
(FR-176): for every home, a bare ``Path.glob`` finds every
``.bmad-loop/runs/*/failed/*/changes.patch`` -- bmad-loop's own on-disk
shape for a session-timeout-killed story's preserved diff, previously read
by nothing in this repo. Each found patch is classified by whether its
story has since landed, via the SAME ``core.promotion.merged_story_keys``
sequence ``_reconcile_ledger`` already establishes (AD-33: git's durable
merge history is the sole authority, never the harness's own
journal/``state.json``) -- the landing history's own commit-subject read
(``origin/main`` plus ``main``, as ``cli/deploy.py`` reads them, Story 82.8)
is cached ONCE for the whole sweep (mirrors
``_gather_unpushed_work_findings``'s own "one shared detector run"
precedent). Because that classifier's NEGATIVE
direction is a known-unreliable signal (``core/status.py``'s own
``CONFIDENCE_UNCONFIRMED`` block), a patch reported as not-landed is
reported as UNCONFIRMED, never as an established fact -- see
``_gather_failed_patches``'s and ``_MRS_STATUS_010``'s own docstrings below.
A history that is non-empty yet shows no conforming merge subject at all
cannot say what landed, so it reports ``MRS-STATUS-014`` (with the examined
and matched counts) in place of one ``MRS-STATUS-010`` per patch. ``--escalations``
filters the findings with the rows: sweep-wide ones stay, a per-home one stays
only while its home is listed.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, field, replace
from datetime import datetime
from pathlib import Path
from typing import TYPE_CHECKING

from pyforge.core import planning_store, ticket_tree
from pyforge.core import preserve_refs as core_preserve_refs
from pyforge.core.flags import kill_switch_on
from pyforge.core.process import PosixProcess, ProcessError, ProcessPort
from pyforge.core.roster import STATIONS, long_form

from ..adapters.clock_system import SystemClock
from ..adapters.fs_local import FsError, LocalFs
from ..adapters.harness_bmadloop import resolve_loop_runner
from ..adapters.vcs_git import GitVcs, VcsCommandError
from ..core import challenge as challenge_core
from ..core import dispatch as dispatch_core
from ..core import (
    dispatch_fleet,
    dispatch_harness_done,
    dispatch_landing,
    layer_savings_sources,
    promotion,
    ticket_status,
)
from ..core import policy as policy_core
from ..core import status as status_core
from ..core.dispatch_completion import merge_subject_ref
from ..core.identity import MalformedStoryKeyError, StoryKey, normalize
from ..core.journal import Phase, fold
from ..core.model import Finding, Severity, build_envelope
from ..core.refs import ORIGIN_MAIN, local_branch_ref
from ..core.verdict import Verdict, classify, compute_verdict, exit_code_for
from ..ports.clock import ClockPort
from ..ports.fs import FsPort
from ..ports.harness import HarnessPort
from ..ports.vcs import VcsPort
from .config import (
    PolicyIOError,
    _read_project_policy,
    _suppress_downstream_pipe_close,
    conventional_project_policy_path,
    repo_root,
)

if TYPE_CHECKING:
    # Story 5.6 (FR-65/AD-50): `run_status`'s `context` parameter below is
    # type-only -- this module's own internal logic is NOT retrofitted to
    # CONSUME it in this pass (see cli/main.py's own module docstring and
    # the spec's Design Notes); a real (non-TYPE_CHECKING) import would add
    # a runtime dependency this module doesn't otherwise need.
    from ..core.context import MarshalContext

# This module's own local copy of `cli/loop_run.py`'s journal-shape constants --
# `cli/retire.py` establishes the identical "each module owns its own copy
# of these small literals" precedent (its own `_DONE_PHASE`/
# `_RETIRE_JOURNAL_FILENAME`) rather than importing loop_run.py's PRIVATE
# `_JOURNAL_FILENAME`/`_LAUNCH_KIND`/`_RESUME_KIND` attributes.
# CAP-4: loop-home FILE read -- marshal's own file: the journal marshal writes in its own run dir, not bmad-loop run state
_JOURNAL_FILENAME = "journal.jsonl"
_LAUNCH_KIND = "run-launch"
_RESUME_KIND = "run-resume"

# Code review (2026-08-07, Blind Hunter, the single most severe finding
# against this story): `run-launch`/`run-resume`'s own journaled `"pid"`
# field is the DETACHED HARNESS PROCESS's pid (`cli/loop_run.py`'s own
# `launch_result.pid`, what that module itself calls `watched_pid` two lines
# later) -- NOT Marshal's own supervisor sidecar, a SEPARATE process
# (`python -m pyforge.marshal.supervisor`) that journals ITS OWN pid under
# `supervisor/__main__.py`'s own `"supervisor-attach"`/`"supervisor-
# heartbeat"` kinds (payload `{"pid": ..., "watched_pid": ...}`). Probing
# the harness's own pid for liveness silently defeats this story's own
# headline safety guarantee: if the SUPERVISOR crashes while the watched
# harness process keeps running (a fully realistic, independent-process
# failure), the harness pid is still alive, so the original code fed
# `supervisor_alive=True` into `derive_home_state` and a truly dead
# supervisor was reported as a healthy state. These two kinds are the
# supervisor's OWN self-journaled liveness evidence -- the most recent one
# (by timestamp, across both kinds) names the pid this module's own
# `ProcessPort.is_alive` probe must actually check.
_SUPERVISOR_ATTACH_KIND = "supervisor-attach"
_SUPERVISOR_HEARTBEAT_KIND = "supervisor-heartbeat"

# Story 3.6's own supervisor-journaled kind (`supervisor/__main__.py::
# _BUDGET_USAGE_KIND`) -- the ONE journaled quantity this command reads for
# "budget consumed" (the spec's own Design Notes: reported, never computed
# live). Reused as a literal for the identical reason `_DONE_PHASE` is.
_BUDGET_USAGE_KIND = "budget-usage"

_MRS_STATUS_002 = "MRS-STATUS-002"


# Story 110.23 (FTFLAG-CAP-7): the kill switch for CAP-259, spelled literally.
DISPATCH_ONLY_FLEET_ROWS_FLAG_KEY = "pyforge.marshal.dispatch_only_fleet_rows"


def dispatch_only_fleet_rows_enabled() -> bool:
    """Whether a dispatch-only station gets a placeholder fleet row (CAP-259's kill switch, ON by default)."""
    return kill_switch_on(DISPATCH_ONLY_FLEET_ROWS_FLAG_KEY)


def _format_dollar_estimate(amount: float | None) -> str:
    """Format an advisory USD estimate for status display (Story 28.10, CAP-11)."""
    if amount is None:
        return ""
    return f" ~${amount:.2f} est"


def _format_savings_summary(layer_savings: dict[str, object]) -> str:
    """Format per-layer savings into a compact summary string for status display.

    Story 28.4: Formats savings telemetry (CAP-7) into a readable summary.
    Returns empty string when no savings data is available.
    """
    if not layer_savings:
        return ""

    parts = []

    # Layer 0: Output compression savings
    if "output_compression_saved" in layer_savings:
        bytes_saved = layer_savings["output_compression_saved"]
        if isinstance(bytes_saved, str):
            parts.append(f"output:{bytes_saved}")
        elif isinstance(bytes_saved, (int, float)) and bytes_saved >= 0:
            parts.append(f"output:{_format_bytes(bytes_saved)}")

    # Layer 1: Wire compression savings
    if "wire_compression_saved" in layer_savings:
        bytes_saved = layer_savings["wire_compression_saved"]
        if isinstance(bytes_saved, str):
            parts.append(f"wire:{bytes_saved}")
        elif isinstance(bytes_saved, (int, float)) and bytes_saved >= 0:
            parts.append(f"wire:{_format_bytes(bytes_saved)}")

    # Layer 2: Graph hits vs file reads
    graph_stats = layer_savings.get("graph_hits_vs_file_reads")
    if isinstance(graph_stats, str):
        parts.append(f"graph:{graph_stats}")
    elif "graph_hits" in layer_savings and "file_reads" in layer_savings:
        hits = layer_savings["graph_hits"]
        reads = layer_savings["file_reads"]
        if isinstance(hits, int) and isinstance(reads, int) and hits >= 0 and reads >= 0:
            total = hits + reads
            if total > 0:
                hit_rate = (hits / total) * 100
                parts.append(f"graph:{hits}/{total}({hit_rate:.0f}%)")
            else:
                parts.append("graph:0/0")

    # Layer 3: Derived context cache hits
    if "derived_context_cache_hits" in layer_savings:
        cache_hits = layer_savings["derived_context_cache_hits"]
        if isinstance(cache_hits, str):
            parts.append(f"context:{cache_hits}")
        elif isinstance(cache_hits, int) and cache_hits >= 0:
            parts.append(f"context:{cache_hits}hits")

    # Layer 4: Planning graph tokens saved
    if "planning_graph_tokens_saved" in layer_savings:
        tokens_saved = layer_savings["planning_graph_tokens_saved"]
        if isinstance(tokens_saved, str):
            parts.append(f"planning:{tokens_saved}")
        elif isinstance(tokens_saved, (int, float)) and tokens_saved >= 0:
            parts.append(f"planning:{tokens_saved}tok")

    return ",".join(parts)


def _format_bytes(byte_count: int | float) -> str:
    """Format byte count into human-readable units (KB, MB, GB)."""
    if byte_count < 1024:
        return f"{int(byte_count)}B"
    elif byte_count < 1024 * 1024:
        return f"{byte_count / 1024:.1f}KB"
    elif byte_count < 1024 * 1024 * 1024:
        return f"{byte_count / (1024 * 1024):.1f}MB"
    else:
        return f"{byte_count / (1024 * 1024 * 1024):.1f}GB"


_BYTE_VALUED_LAYER_KEYS = ("output_compression_saved", "wire_compression_saved")


def _format_layer_values(layer_key: str, values: object) -> str:
    """Humanize one layer key's accumulated value list -- never a raw
    Python list/tuple ``repr()`` (see ``_format_rollup_by_harness``).
    Byte-valued keys reuse ``_format_bytes`` per element;
    ``graph_hits_vs_file_reads`` renders each ``(hits, reads)`` tuple as
    ``hits/reads`` and passes any string element (a combined error/
    unavailable reason) through as-is; everything else joins plain."""
    if not isinstance(values, list):
        return str(values)
    pieces = []
    for value in values:
        if layer_key in _BYTE_VALUED_LAYER_KEYS and isinstance(value, (int, float)):
            pieces.append(_format_bytes(value))
        elif layer_key == "graph_hits_vs_file_reads" and isinstance(value, tuple):
            hits, reads = value
            pieces.append(f"{hits}/{reads}")
        else:
            pieces.append(str(value))
    return ", ".join(pieces)


def _format_rollup_by_harness(rollup: Mapping[str, object]) -> str:
    """Format ``layer_savings_sources.read_rollup_by_harness``'s envelope
    into one line per harness (Story 46.5, CAP-193), sibling of
    ``_format_savings_summary``: each layer key renders as ``key=value``
    joined by ``", "`` -- never a raw Python ``repr()`` of the per-harness
    dict -- and each harness's own ``currency`` string is named inline, so
    no line anywhere sums savings across harnesses (a Cursor-first station's
    quota-burn number is never folded into a Claude station's USD one).

    Returns ``""`` when there is nothing to show (empty rollup, or a
    ``"no-dispatch-journals"``/``"no-savings-samples"`` status)."""
    if not rollup:
        return ""
    status = rollup.get("status")
    if status in ("no-dispatch-journals", "no-savings-samples"):
        return ""
    harnesses = rollup.get("harnesses")
    if not isinstance(harnesses, Mapping) or not harnesses:
        return ""
    lines = []
    for profile_name in sorted(harnesses):
        harness_bucket = harnesses[profile_name]
        if not isinstance(harness_bucket, Mapping):
            continue
        currency = harness_bucket.get("currency", "unknown")
        runs = harness_bucket.get("runs", 0)
        parts = []
        for layer_kind in ("silent", "configured"):
            layers = harness_bucket.get(layer_kind)
            if not isinstance(layers, Mapping) or not layers:
                continue
            layer_text = ", ".join(
                f"{layer_key}={_format_layer_values(layer_key, values)}" for layer_key, values in layers.items()
            )
            parts.append(f"{layer_kind}: {layer_text}")
        body = "; ".join(parts)
        lines.append(f"  {profile_name} (currency={currency}, runs={runs}): {body}")
    return "\n".join(lines)


# Story 5.2 (per-run detail, FR-37/NFR-12): `--run <run_id>` requires
# `--project <slug>` alongside it -- a run id alone does not name which
# project's Tier-3 store to look under (run directories nest per-project).
# Checked BEFORE any I/O, the same pre-I/O shape-gate precedent every
# sibling command's own `MRS-INIT-001`/`MRS-LOOP-001`/`MRS-TEARDOWN-001`
# already establishes.
_MRS_STATUS_003 = "MRS-STATUS-003"

# Story 5.4 (ledger-vs-git reconciliation, FR-39/FR-40): three more codes
# in this same MRS-STATUS-* area. `_MRS_STATUS_005` names a tracked
# `sprint-status-ledger.yaml` that could not be read (missing entirely, or
# a parse failure) -- reported, `data.discrepancies` stays empty, never
# fabricated. `_MRS_STATUS_006` is the `--reconcile-ledger` counterpart to
# `_MRS_STATUS_003`'s `--run` precedent: given without `--project`,
# refused before any I/O. `_MRS_STATUS_007` names a `main` commit-history
# read failure while gathering `core.promotion.merged_story_keys`'s
# durability evidence -- mirrors `cli/deploy.py::_MRS_DEPLOY_003`'s
# identical "a REQUIRED read, not a per-row degradation" rationale.
_MRS_STATUS_005 = "MRS-STATUS-005"
_MRS_STATUS_006 = "MRS-STATUS-006"
_MRS_STATUS_007 = "MRS-STATUS-007"

# Story 5.5 (durability as a reported fleet-status dimension, FR-62/AD-48):
# two more codes for the fleet-summary path's own `scripts/
# unpushed_work_check.py --json --branches-only` fold (AD-48: read from the
# existing detector, never re-derive against git independently).
# `_MRS_STATUS_008` names ONE home's own station branch with local-only
# content the detector confirmed is not on origin -- reported per matching
# home, never silently absorbed into a "clean" verdict.
# `_MRS_STATUS_009` names the detector itself could not be consulted this
# run at all (missing script, launch failure, the documented `UNKNOWN`/
# exit-2 case which prints plain text even with `--json`, or malformed
# JSON) -- ONE WARN for the whole sweep, with every row's `unpushed_work`
# reporting `null` (unknown), never fabricated as "nothing to report" (the
# exact false-green the detector's own docstring names as the 2026-07-31
# incident's root cause).
_MRS_STATUS_008 = "MRS-STATUS-008"
_MRS_STATUS_009 = "MRS-STATUS-009"

# Story 4.14 (the failed-story safety net is reported, FR-176): two more
# codes in this same area, sourced from a bare `Path.glob` over every
# currently-attached home's own `.bmad-loop/runs/*/failed/*/changes.patch`
# files.
#
# `_MRS_STATUS_010` names ONE such patch whose story is NOT CONFIRMED
# durably merged into `main` (per `core.promotion.merged_story_keys`) --
# reported per matching patch, never silently absorbed. It deliberately
# states an UNCONFIRMED direction and WHY, never "has not landed" as an
# established fact: an ABSENCE of a `merged_story_keys` match is exactly
# the direction `core/status.py`'s own `CONFIDENCE_UNCONFIRMED` block
# documents as proving nothing (a GitHub squash-merge's subject is
# free-form prose, and a `land/<station>-<epic>-<seq>` merge subject puts a
# station token where `normalize` anchors at position 0 -- 22 such merges
# exist on this repo's own `main`). Measured 2026-08-10 against the real
# 12-patch fleet: of 3 WARNs the first implementation emitted, 2 were
# false (`pyforge-marshal` 1.6, `pyforge-steward` 8.1 -- both genuinely
# landed). Each reported entry carries the matching
# `core.status.CONFIDENCE_*` value so a consumer can weight it correctly.
#
# `_MRS_STATUS_011` names that a patch's landed-status could not be
# determined AT ALL, from EITHER of two distinct causes:
#   1. `main`'s own commit history could not be read -- ONE WARN for the
#      whole sweep (the read is attempted at most once, lazily, on first
#      need), with EVERY patch found this run reporting `done: null`.
#   2. ONE project slug's own merge-subject policy could not be resolved
#      (a malformed project-policy TOML -- an ERROR-severity
#      `MRS-POLICY-004` from `_merged_keys_for_slug`). This arm is
#      PER-SLUG: it can fire once per affected home, and degrades only
#      THAT project's patches. It exists because a raw `MRS-POLICY-004`
#      would flip this command's exit code to 4 over a best-effort
#      durability read, which this story's own Boundaries forbid.
# Either way the affected patches report `done: null`, never fabricated as
# landed or unlanded.
_MRS_STATUS_010 = "MRS-STATUS-010"
_MRS_STATUS_011 = "MRS-STATUS-011"

# Story 82.8 (DW-FU-4-14-10): `_MRS_STATUS_014` names a home whose history
# read SUCCEEDED and is non-empty, yet not one subject conforms to any
# merge-subject pattern `core.promotion.merged_story_keys` reads (a shallow
# `--depth` clone, a grafted or truncated history, one predating the
# convention). Such a history cannot show what landed, so it replaces the
# per-patch `MRS-STATUS-010`s -- which would each read "unlanded" off a
# history that proves nothing -- with ONE per-home finding carrying the
# examined and matched counts `marshal deploy promote` reports as
# `subjects_examined`/`subjects_matched`. Its patches report `done: null`.
# An EMPTY history is not this case (nothing was examined) and keeps the
# `done: false` reading.
_MRS_STATUS_014 = "MRS-STATUS-014"

# Story 87.9 (FR-62/AD-48 as amended 2026-10-04, MARSHL-CAP-287): an unpushed
# ref no row accounts for is reported fleet-wide, never dropped (`_MRS_STATUS_015`); and each
# row carries its preserve debt under a registered code -- local-only `preserve/` tags
# (`_MRS_STATUS_016`), engine scratch refs no preserve tag holds (`_MRS_STATUS_017`) and
# failed-story patches with no tag (`_MRS_STATUS_018`). All WARN, the tier of `_MRS_STATUS_008`:
# a home with debt is never reported clean. A read that cannot be made reuses `_MRS_STATUS_009`.
_MRS_STATUS_015 = status_core.UNMATCHED_UNPUSHED_REF_CODE
_MRS_STATUS_016 = status_core.LOCAL_ONLY_PRESERVE_TAG_CODE
_MRS_STATUS_017 = status_core.UNPROMOTED_SCRATCH_REF_CODE
_MRS_STATUS_018 = status_core.PATCH_WITHOUT_TAG_CODE

# How many names a debt finding spells out before it counts the rest.
_DEBT_NAMES_SHOWN = 5

# The base branch git's own durable-merge evidence reads against -- the
# SAME hardcoded `"main"` every other `merged_story_keys` caller in this
# package uses (see `core/status.py`'s own module docstring, `cli/deploy.py`
# `_MERGE_BASE_BRANCH`'s identical precedent).
_MERGE_BASE_BRANCH = "main"


def add_status_subparser(subparsers: argparse._SubParsersAction) -> None:
    """Register the ``status`` subcommand on ``main.py``'s subparser tree --
    a NEW top-level command, sibling to ``deploy``/``land``/``retire`` (the
    story's own Code Map). No required positional argument -- it reports the
    WHOLE fleet by default."""
    parser = subparsers.add_parser(
        "status",
        help="Fleet-wide runtime status: one row per loop home (FR-36/AD-5).",
        description=(
            "For every project with a currently-attached loop-home worktree "
            "(or just --project SLUG), reports runtime state (idle/running/"
            "paused-on-escalation/stopped/unsupervised), the current story, "
            "elapsed time, and budget consumed -- derived entirely from "
            "journals and run state, never a hand-maintained file (AD-5). "
            "UNSUPERVISED means no Marshal supervisor sidecar (supervision "
            "state, not engine liveness) -- verify with "
            "`bmad-loop status <run_id> --json` + `bmad-loop list --json` "
            "in the loop home before relaunching (see "
            ".agents/memory/reference/fleet-landing-pass-liveness.md)."
        ),
    )
    parser.add_argument(
        "--project",
        default=None,
        metavar="SLUG",
        help="Scope the report to one project slug (default: the whole fleet).",
    )
    parser.add_argument(
        "--run",
        default=None,
        metavar="RUN_ID",
        help=(
            "Show per-run detail for RUN_ID instead of the fleet summary "
            "(Story 5.2, FR-37/NFR-12) -- requires --project SLUG alongside it."
        ),
    )
    parser.add_argument(
        "--escalations",
        action="store_true",
        help=(
            "Fleet-summary only (ignored with --run): filter data.homes to "
            "rows currently paused-on-escalation (Story 5.3, FR-38), and the "
            "findings with them -- sweep-wide findings stay, a per-home "
            "finding stays only while its home is listed."
        ),
    )
    parser.add_argument(
        "--reconcile-ledger",
        action="store_true",
        help=(
            "Compare the story keys of the station's plans that read done "
            "(its ticket tree) against git's own durably-merged story keys, "
            "reporting any disagreement by name and writing nothing (Story "
            "5.4, FR-39/FR-40; Story 139.18) -- requires --project SLUG "
            "alongside it. An opt-in extra "
            "read: this whole reconciliation report is "
            "never folded into the default fleet/run-detail views (Story "
            "4.14 does fold the git-side `main` commit-subject walk into "
            "the default fleet sweep, for its own failed-story-patch "
            "classification)."
        ),
    )
    parser.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="Output format (default: text).",
    )
    parser.set_defaults(handler=run_status)


@dataclass(frozen=True)
class _RunJournalFacts:
    """Already-extracted facts from one run's own ``journal.jsonl`` (a
    single fold, a single file read). ``launch_pid``/``launched_at`` come
    from the run-launch/run-resume OUTCOME entry ``cli/loop_run.py`` itself
    journals (``{"pid": ..., "harness_run_id": ...}``) -- this is the
    DETACHED HARNESS process's own pid, used ONLY for ``launched_at`` (an
    elapsed-time reference point) and as this module's own "journal
    readable at all" signal; it is NEVER the supervisor-liveness probe's
    own input (see ``_SUPERVISOR_ATTACH_KIND``'s own module-level comment
    for why conflating the two was this story's own most severe review
    finding). ``supervisor_pid`` is the SEPARATE pid the supervisor sidecar
    itself journals under ``"supervisor-attach"``/``"supervisor-
    heartbeat"`` -- the most recent such entry, by timestamp, across both
    kinds; ``None`` when the supervisor never attached at all (treated by
    the caller identically to a confirmed-dead supervisor, the safe
    direction). ``budget_consumed`` is the last ``"budget-usage"``
    observation's ``cost_estimate``, if any, for THIS run_id only.
    ``launch_pid is None`` is this module's own single "could not recover
    enough to report a real state" signal -- a missing/unreadable journal
    file and a journal that never records a usable launch pid degrade
    identically.

    Story 5.2 (per-run detail, FR-37/NFR-12) adds two more fields off the
    SAME fold this dataclass already carries -- never a second fold of the
    same run's journal (Story 5.1's own adversarial review already flagged
    a double-fold as a real, if low-severity, issue). ``budget_by_story``
    is EVERY ``"budget-usage"`` entry's own ``cost_estimate``, grouped by
    ``payload["story_key"]`` (already rendered in Marshal's own dot form
    by ``supervisor/__main__.py::_feed_key_form`` at journal-write time),
    taking each key's own LATEST entry (fold's own chronological
    ``(ts, id)`` order makes ``by_kind``'s own iteration order
    chronological, so "last write wins" here) -- a genuinely different
    aggregation than ``budget_consumed``'s own single "latest overall"
    value, per the spec's own Design Notes. ``open_intents`` is
    ``core.journal.fold``'s own ``FoldResult.open_intents``, already
    rendered to plain JSON-dicts (``JournalEntry.to_json_dict()``) here at
    the CLI boundary -- ``core/status.py`` stays pure and never imports
    ``JournalEntry`` itself."""

    launch_pid: int | None
    launched_at: datetime | None
    supervisor_pid: int | None
    budget_consumed: int | float | None
    budget_by_story: dict[str, int | float] = field(default_factory=dict)
    open_intents: tuple[dict[str, object], ...] = ()
    # Code review (2026-08-07, Blind Hunter, the single most severe finding
    # against Story 5.2): the SAME launch/resume OUTCOME entry this
    # dataclass already scans for `pid` also carries `harness_run_id` --
    # captured here so callers (`_gather_home_facts`/`_run_detail`) never
    # need `cli/loop_run.py::_resolve_harness_run_id_for_resume`'s OWN
    # independent read+fold of the identical journal file. The original
    # version of this story called that helper anyway, reintroducing the
    # exact double-fold this dataclass's own docstring already claimed
    # (falsely, in that version) was avoided.
    harness_run_id: str | None = None
    # Story 28.4: Add per-layer savings telemetry (CAP-7)
    layer_savings: dict[str, object] = field(default_factory=dict)
    savings_by_story: dict[str, dict[str, object]] = field(default_factory=dict)
    # Story 28.10 (CAP-11): advisory dollar estimates when catalog declared
    budget_consumed_usd: float | None = None
    budget_by_story_usd: dict[str, float] = field(default_factory=dict)
    layer_savings_usd: dict[str, float] = field(default_factory=dict)
    savings_usd_by_story: dict[str, dict[str, float]] = field(default_factory=dict)
    #: ``True`` when ``journal.jsonl`` was read successfully, even when no
    #: ``run-launch``/``run-resume`` outcome supplies a launch pid (Story
    #: 5.11): distinguishes a readable marshal journal that simply never
    #: recorded a marshal launch from a genuinely unreadable one.
    journal_readable: bool = False


def _gather_run_journal_facts(fs: FsPort, run_dir: Path, run_id: str) -> _RunJournalFacts:
    """Read+fold ``run_dir``'s own journal ONCE (mirrors ``cli/loop_run.py::
    _resolve_harness_run_id_for_resume``'s identical read sequence, applied
    to several different payload fields/kinds off the SAME already-folded
    result -- never a second file read). Never raises: any read failure
    (``FsError``, a missing file) or a journal that never records a usable
    launch pid for this run_id reports ``launch_pid=None``, the caller's
    own "journal unreadable" signal."""
    empty = _RunJournalFacts(
        launch_pid=None,
        launched_at=None,
        supervisor_pid=None,
        budget_consumed=None,
        layer_savings={},
        savings_by_story={},
        budget_consumed_usd=None,
        budget_by_story_usd={},
        layer_savings_usd={},
        savings_usd_by_story={},
    )
    try:
        text = fs.read_text(run_dir / _JOURNAL_FILENAME)
    except FsError:
        return empty
    if text is None:
        return empty

    lines = text.split("\n")
    fold_result = fold(lines)

    # Code review (2026-08-12, Blind Hunter, Story 5.8): the MOST RECENT
    # OUTCOME entry, by timestamp, across BOTH kinds -- mirrors
    # `supervisor_pid`'s own identical pattern just below. The previous
    # version preferred the FIRST `_LAUNCH_KIND` match and never even
    # looked at `_RESUME_KIND` once one was found, so `launch_pid` stayed
    # pinned to a run's ORIGINAL launch pid forever, across any later
    # `bmad-loop resume` -- silently stale for Story 5.8's own
    # `engine_alive` probe, which needs the CURRENTLY watched process's
    # pid, not the first one this run ever had.
    launch_pid: int | None = None
    launched_at: datetime | None = None
    harness_run_id: str | None = None
    launch_pid_ts: str | None = None
    for kind in (_LAUNCH_KIND, _RESUME_KIND):
        for entry in fold_result.by_kind(kind):
            if entry.run_id != run_id or entry.phase is not Phase.OUTCOME:
                continue
            candidate = entry.payload.get("pid")
            if not (isinstance(candidate, int) and not isinstance(candidate, bool) and candidate > 0):
                continue
            if launch_pid_ts is None or entry.ts > launch_pid_ts:
                launch_pid = candidate
                launch_pid_ts = entry.ts
                try:
                    launched_at = datetime.fromisoformat(entry.ts)
                except ValueError:
                    launched_at = None
                candidate_run_id = entry.payload.get("harness_run_id")
                if isinstance(candidate_run_id, str) and candidate_run_id:
                    harness_run_id = candidate_run_id

    # The supervisor's OWN self-journaled liveness evidence -- the most
    # recent entry, by timestamp, across BOTH kinds (a heartbeat refreshes
    # over the run's lifetime; a run with only the initial attach and no
    # heartbeat yet is still valid evidence).
    supervisor_pid: int | None = None
    supervisor_pid_ts: str | None = None
    for kind in (_SUPERVISOR_ATTACH_KIND, _SUPERVISOR_HEARTBEAT_KIND):
        for entry in fold_result.by_kind(kind):
            if entry.run_id != run_id:
                continue
            candidate = entry.payload.get("pid")
            if not (isinstance(candidate, int) and not isinstance(candidate, bool) and candidate > 0):
                continue
            if supervisor_pid_ts is None or entry.ts > supervisor_pid_ts:
                supervisor_pid = candidate
                supervisor_pid_ts = entry.ts

    budget_consumed: int | float | None = None
    budget_consumed_usd: float | None = None
    # Story 28.4: Add savings telemetry extraction (CAP-7)
    layer_savings: dict[str, object] = {}
    layer_savings_usd: dict[str, float] = {}
    savings_by_story: dict[str, dict[str, object]] = {}
    savings_usd_by_story: dict[str, dict[str, float]] = {}
    budget_by_story: dict[str, int | float] = {}
    budget_by_story_usd: dict[str, float] = {}
    usage_entries = [entry for entry in fold_result.by_kind(_BUDGET_USAGE_KIND) if entry.run_id == run_id]
    if usage_entries:
        candidate_cost = usage_entries[-1].payload.get("cost_estimate")
        if isinstance(candidate_cost, (int, float)) and not isinstance(candidate_cost, bool):
            budget_consumed = candidate_cost
        candidate_usd = usage_entries[-1].payload.get("cost_estimate_usd")
        if isinstance(candidate_usd, (int, float)) and not isinstance(candidate_usd, bool):
            budget_consumed_usd = float(candidate_usd)
        latest_entry_savings = usage_entries[-1].payload.get("layer_savings")
        if isinstance(latest_entry_savings, dict):
            layer_savings = latest_entry_savings.copy()
        latest_entry_savings_usd = usage_entries[-1].payload.get("layer_savings_usd")
        if isinstance(latest_entry_savings_usd, dict):
            layer_savings_usd = {
                key: float(value)
                for key, value in latest_entry_savings_usd.items()
                if isinstance(value, (int, float)) and not isinstance(value, bool)
            }
    # Story 5.2: the SAME `usage_entries`, grouped by `story_key` instead of
    # collapsed to a single overall latest -- `by_kind`'s own chronological
    # order (fold's `(ts, id)` sort) means iterating in order and
    # overwriting per key naturally keeps each key's own LATEST entry.
    for entry in usage_entries:
        story_key = entry.payload.get("story_key")
        cost = entry.payload.get("cost_estimate")
        if isinstance(story_key, str) and story_key and isinstance(cost, (int, float)) and not isinstance(cost, bool):
            budget_by_story[story_key] = cost
        if isinstance(story_key, str) and story_key:
            entry_usd = entry.payload.get("cost_estimate_usd")
            if isinstance(entry_usd, (int, float)) and not isinstance(entry_usd, bool):
                budget_by_story_usd[story_key] = float(entry_usd)
        # Story 28.4: Extract per-story savings data (CAP-7)
        if isinstance(story_key, str) and story_key:
            entry_savings = entry.payload.get("layer_savings")
            if isinstance(entry_savings, dict):
                savings_by_story[story_key] = entry_savings.copy()
            entry_savings_usd = entry.payload.get("layer_savings_usd")
            if isinstance(entry_savings_usd, dict):
                savings_usd_by_story[story_key] = {
                    key: float(value)
                    for key, value in entry_savings_usd.items()
                    if isinstance(value, (int, float)) and not isinstance(value, bool)
                }

    # Story 5.2: `core.journal.fold`'s own `FoldResult.open_intents` for
    # THIS run_id only, rendered to plain JSON-dicts here (never inside
    # `core/status.py`, which stays pure and never imports `JournalEntry`).
    open_intents = tuple(entry.to_json_dict() for entry in fold_result.open_intents if entry.run_id == run_id)

    return _RunJournalFacts(
        launch_pid=launch_pid,
        launched_at=launched_at,
        supervisor_pid=supervisor_pid,
        budget_consumed=budget_consumed,
        budget_by_story=budget_by_story,
        open_intents=open_intents,
        harness_run_id=harness_run_id,
        layer_savings=layer_savings,
        savings_by_story=savings_by_story,
        budget_consumed_usd=budget_consumed_usd,
        budget_by_story_usd=budget_by_story_usd,
        layer_savings_usd=layer_savings_usd,
        savings_usd_by_story=savings_usd_by_story,
        journal_readable=True,
    )


def _latest_bmad_loop_run_id(home: Path) -> str | None:
    """The most recent bmad-loop run directory under ``<home>/.bmad-loop/runs/``
    that still carries a ``state.json`` (Story 5.11, FR-196): used ONLY when
    Marshal's own journal read fine but never recorded a launch pid -- a run
    bmad-loop started directly, without ``marshal factory loop``. Retired
    entries (``.retired-*``) and plain files are skipped. A plain
    ``Path.iterdir`` read, no ``FsPort`` routing (NFR-14; mirrors
    ``_discover_harness_run_id_by_filesystem``'s own precedent)."""
    # CAP-4: loop-home FILE read -- recover harness_run_id from bmad-loop run dirs
    runs_dir = home / ".bmad-loop" / "runs"
    try:
        candidates = sorted(
            path.name
            for path in runs_dir.iterdir()
            # CAP-4: loop-home FILE read -- names a run bmad-loop started directly, which marshal never published
            if path.is_dir() and not path.name.startswith(".retired") and (path / "state.json").is_file()
        )
    except OSError:
        return None
    return candidates[-1] if candidates else None


# Correlation window for `_discover_harness_run_id_by_filesystem` -- TIGHT
# (5 minutes) once the local/UTC conversion below is applied correctly.
# Deliberately narrow: a real loop home's `.bmad-loop/runs/` accumulates
# many historical entries over weeks (observed live, 2026-08-15 review:
# 15 in one home, 9 in another, none archived) -- a wide window would
# routinely match the WRONG sibling run. The poisoning scenario this
# helper recovers from (a launch-time poll timeout) means the correct
# run's own directory is created within seconds of `launched_at`, so 5
# minutes is generous headroom for real scheduling/clock jitter while
# still rejecting every other same-day run in a busy loop home.
_HARNESS_RUN_ID_DISCOVERY_WINDOW_SECONDS = 5 * 60


def _discover_harness_run_id_by_filesystem(home: Path, launched_at: datetime | None) -> str | None:
    """Third fallback for a POISONED ``harness_run_id`` (2026-08-15,
    ``spec-marshal-status-harness-run-id-poisoning``): when
    ``cli/loop_run.py``'s own launch-time poll to confirm bmad-loop's
    self-minted run id times out (``MRS-LOOP-004``), the launch OUTCOME
    entry journals ``harness_run_id: null`` PERMANENTLY -- nothing ever
    corrects it later, and ``_resolve_harness_run_id_for_resume`` (the
    only fallback before this one) re-reads that SAME poisoned field, so
    it can never recover either. Reproduced live: a real, healthy run
    (``pyforge-doctor`` story 9.1, 2026-08-15) reported ``unknown`` for its
    entire ~40-minute life despite ``<home>/.bmad-loop/runs/<id>/
    state.json`` being real, readable, and correctly updating throughout.

    This is NOT ``cli/loop_run.py::_latest_run_dir`` reused -- that function
    globs a DIFFERENT filesystem location entirely (Marshal's own Tier-3
    run store, ``<tier3>/runs/<slug>-*``), unrelated to where bmad-loop
    itself keeps state. ``HarnessPort.run_status_snapshot`` (see
    ``adapters/harness_bmadloop.py``) keys directly on
    ``<home>/.bmad-loop/runs/<run_id>/`` -- this helper lists THAT
    directory.

    **Correlated by embedded creation timestamp, converted to local time,
    within a tight window -- never a bare lexicographic-latest pick**
    (adversarial review, 2026-08-15, second pass: both Blind Hunter and
    Edge Case Hunter independently flagged the first draft's "latest by
    name" heuristic as HIGH-severity -- live evidence from that review
    shows a loop home's ``.bmad-loop/runs/`` routinely holds a DOZEN OR
    MORE historical entries, never garbage-collected by Marshal, so
    "latest" is frequently wrong, not an edge case). Blindly trusting the
    wrong entry silently blends a DIFFERENT run's ``paused_stage``/
    ``tasks``/``finished`` facts into this home's row -- strictly worse
    than the honest ``unknown`` this function exists to avoid. Directory
    ``mtime`` was considered and rejected as the correlation signal: it
    drifts forward across a long run's own life (new ``tasks/``/
    ``worktrees/`` subdirectories keep touching the parent dir's mtime),
    so a still-young, low-activity run can spuriously sort "more recent"
    than the actually-correct, longer-running one.

    The run id's OWN embedded ``YYYYMMDD-HHMMSS`` prefix is immutable from
    creation, so it is compared against ``launched_at`` (the SAME
    launch-OUTCOME timestamp ``_gather_run_journal_facts`` already
    recovered) instead. The prefix is bmad-loop's own LOCAL wall-clock
    time, while ``launched_at`` is parsed as UTC-aware
    (``_gather_run_journal_facts``'s own ``datetime.fromisoformat``) --
    comparing them naively (stripping tzinfo, never converting) would
    leave a residual offset equal to the system's real UTC offset, large
    enough to swamp any tight window. ``launched_at.astimezone()`` (no
    argument -- converts to the SAME system's local timezone, the one
    that minted the run id in the first place, since both run in the same
    process's environment) removes that offset properly, which is what
    makes a genuinely tight window (5 minutes, not 24 hours) both correct
    and safe. The candidate closest to that converted target, within
    ``_HARNESS_RUN_ID_DISCOVERY_WINDOW_SECONDS``, wins; ``None`` if
    nothing qualifies (CAP-2: an honest ``unknown`` beats a wrong guess).
    A candidate whose name does not parse as that prefix (unexpected
    shape) is skipped, never guessed at. A candidate directory with no
    ``state.json`` inside is also skipped -- mirrors bmad-loop's own
    ``runs.py::list_run_dirs``/``latest_run_dir`` reference
    implementation's identical filter, cheap precision this fallback
    should not skip just because ``run_status_snapshot``'s own broad
    exception guard would otherwise degrade safely anyway.

    A plain ``Path.iterdir`` read, no ``FsPort`` routing (NFR-14; mirrors
    ``_latest_run_dir``'s own disproportionate-primitive precedent) --
    ``Path.is_dir()`` degrades every ``OSError`` (including a permission
    failure) to ``False`` internally (verified directly against CPython's
    own ``genericpath.isdir`` source, contra an initial adversarial-review
    claim that it propagates) -- never raises past this function's own
    ``except OSError``, which guards only ``runs_dir`` itself being
    absent/unreadable."""
    if launched_at is None:
        return None
    # CAP-4: loop-home FILE read -- correlate harness_run_id from bmad-loop run dirs
    runs_dir = home / ".bmad-loop" / "runs"
    try:
        # CAP-4: loop-home FILE read -- recovers a poisoned journal's harness_run_id (run identity, not run state)
        candidates = [p.name for p in runs_dir.iterdir() if p.is_dir() and (p / "state.json").is_file()]
    except OSError:
        return None
    target = launched_at.astimezone().replace(tzinfo=None)
    best_name: str | None = None
    best_delta: float | None = None
    for name in candidates:
        try:
            candidate_time = datetime.strptime(name[:15], "%Y%m%d-%H%M%S")
        except ValueError:
            continue
        delta = abs((candidate_time - target).total_seconds())
        if delta > _HARNESS_RUN_ID_DISCOVERY_WINDOW_SECONDS:
            continue
        if best_delta is None or delta < best_delta:
            best_delta = delta
            best_name = name
    return best_name


def list_live_dispatch_stories(
    *,
    fs: FsPort,
    vcs: VcsPort,
    process: ProcessPort,
    repo_root: Path,
    slug: str,
    effective_policy,
) -> tuple[str, ...]:
    """Every LIVE factory-dispatch story key on ``slug`` (Story 28.16)."""
    from .dispatch import _live_dispatch_story_keys

    return _live_dispatch_story_keys(
        fs=fs,
        vcs=vcs,
        process=process,
        repo_root=repo_root,
        slug=slug,
        effective_policy=effective_policy,
    )


def latest_dispatch_wave_id(repo_root: Path, slug: str) -> str | None:
    """Most recent ``dispatch-wave`` journal id for ``slug``, if any."""
    from ..core import dispatch as dispatch_core

    waves_dir = dispatch_core.dispatch_runs_dir(repo_root, slug) / "waves"
    if not waves_dir.is_dir():
        return None
    candidates = sorted(p for p in waves_dir.iterdir() if p.is_dir())
    if not candidates:
        return None
    return candidates[-1].name


def _merge_dispatch_overlay(
    *,
    fs: FsPort,
    process: ProcessPort,
    clock: ClockPort,
    vcs: VcsPort,
    repo_root: Path,
    slug: str,
    facts: status_core.FleetHomeFacts,
) -> status_core.FleetHomeFacts:
    """Story 22.1/22.2: overlay ``marshal factory dispatch`` session facts."""
    from ..core.dispatch_stale import dispatch_run_is_stale
    from .dispatch import (
        _compose_policy,
        _is_dispatch_session_alive,
        gather_dispatch_journal_facts,
        latest_dispatch_run_dir,
        resolve_dispatch_session_verdict,
    )

    run_dir = latest_dispatch_run_dir(repo_root, slug)
    if run_dir is None:
        return facts
    journal = gather_dispatch_journal_facts(fs, run_dir, run_dir.name)
    if journal.session_pid is None and journal.completion_verdict is None and journal.story_key is None:
        return facts
    effective_policy = _compose_policy(slug)
    in_flight = list_live_dispatch_stories(
        fs=fs,
        vcs=vcs,
        process=process,
        repo_root=repo_root,
        slug=slug,
        effective_policy=effective_policy,
    )
    # Story 92.1 (CAP-5): a latest run whose worktree is gone is stale, never the station's live dispatch -- no
    # overlay, so the row never reads `running` (or `building`/`verifying`) because of it. `run_status` lists it
    # under `dispatch_stale_runs` instead. An earlier live parallel run (Story 28.16) still reaches the row
    # through `dispatch_in_flight_stories` (review iteration 2, I1).
    if dispatch_run_is_stale(fs=fs, journal=journal):
        return replace(facts, dispatch_in_flight_stories=in_flight) if in_flight else facts
    alive = _is_dispatch_session_alive(process, journal, repo_root=repo_root)
    supervisor_alive = journal.supervisor_pid is not None and process.is_alive(journal.supervisor_pid)
    elapsed: float | None = None
    if journal.launched_at is not None:
        elapsed = (clock.now() - journal.launched_at).total_seconds()
    verdict = resolve_dispatch_session_verdict(
        fs=fs,
        vcs=vcs,
        process=process,
        repo_root=repo_root,
        slug=slug,
        journal=journal,
        effective_policy=effective_policy,
    )
    completion_verdict = verdict.value if verdict is not None else journal.completion_verdict
    wave_id = latest_dispatch_wave_id(repo_root, slug)
    return replace(
        facts,
        dispatch_story=journal.story_key,
        dispatch_engine_alive=alive,
        dispatch_elapsed_seconds=elapsed,
        dispatch_run_id=run_dir.name,
        dispatch_completion_verdict=completion_verdict,
        dispatch_verification_verdict=journal.verification_verdict,
        dispatch_verification_failed_gate=journal.verification_failed_gate,
        dispatch_verification_scope_advisories=journal.verification_scope_advisories,
        dispatch_landing_findings=journal.landing_findings,
        dispatch_followup_review=journal.followup_review,
        dispatch_supervisor_alive=supervisor_alive,
        dispatch_story_started_at=journal.story_started_at,
        dispatch_story_ended_at=journal.story_ended_at,
        dispatch_baseline_revision=journal.baseline_revision,
        dispatch_final_revision=journal.final_revision,
        dispatch_preserve_ref=journal.preserve_ref,
        dispatch_preserve_tag=journal.preserve_tag,
        dispatch_landing_verdict=journal.landing_verdict,
        dispatch_wave_id=wave_id,
        dispatch_in_flight_stories=in_flight,
        dispatch_session_liveness_error=journal.session_liveness_error,
        dispatch_readiness_challenge=journal.readiness_challenge,
    )


def _gather_home_facts(
    *,
    fs: FsPort,
    harness: HarnessPort,
    process: ProcessPort,
    clock: ClockPort,
    home: Path,
    slug: str,
    branch: str,
    latest_run_dir,
    resolve_harness_run_id,
) -> status_core.FleetHomeFacts:
    """Gathers ONE home's ``FleetHomeFacts`` (Story 5.1) -- every read stays
    local file I/O plus one ``ProcessPort.is_alive`` probe (NFR-14: no
    network, no per-home subprocess call). ``latest_run_dir``/
    ``resolve_harness_run_id`` are ``cli/loop_run.py``'s own
    ``_latest_run_dir``/``_resolve_harness_run_id_for_resume``, passed in by
    the caller (which imports both locally to avoid the documented
    load-order cycle) -- the SAME read sequence ``cli/retire.py`` already
    established, reused rather than reimplemented."""
    run_dir = latest_run_dir(home, slug)
    if run_dir is None:
        return status_core.FleetHomeFacts(slug=slug, branch=branch, has_run=False)

    run_id = run_dir.name
    journal_facts = _gather_run_journal_facts(fs, run_dir, run_id)
    if journal_facts.launch_pid is None:
        if journal_facts.journal_readable:
            # CAP-4: loop-home FILE read -- bmad-loop run id when journal lacks launch pid
            harness_run_id = _latest_bmad_loop_run_id(home)
            if harness_run_id is not None:
                verdict = harness.run_terminal_verdict(home, harness_run_id)
                if verdict == "terminal":
                    snapshot = harness.run_status_snapshot(home, harness_run_id)
                    if snapshot is not None:
                        return status_core.FleetHomeFacts(
                            slug=slug,
                            branch=branch,
                            has_run=True,
                            harness_native_terminal=True,
                            finished=snapshot.finished,
                            paused_stage=snapshot.paused_stage,
                            tasks=snapshot.tasks,
                            supervisor_alive=False,
                            engine_alive=False,
                            budget_consumed=journal_facts.budget_consumed,
                            budget_consumed_usd=journal_facts.budget_consumed_usd,
                            layer_savings=journal_facts.layer_savings,
                            layer_savings_usd=journal_facts.layer_savings_usd,
                            paused_reason=snapshot.paused_reason,
                            escalated_spec_file=snapshot.escalated_spec_file,
                            escalated_task_phase=snapshot.escalated_task_phase,
                            escalated_preserve_ref=snapshot.escalated_preserve_ref,
                        )
        return status_core.FleetHomeFacts(slug=slug, branch=branch, has_run=True, journal_unreadable=True)

    # Prefer `journal_facts.harness_run_id` (captured off the SAME fold
    # this function already paid for above) over a second, independent
    # read+fold of the identical journal via the injected
    # `resolve_harness_run_id` -- only falls back to that call if the
    # journal's own launch/resume entry never recorded one (should not
    # happen in practice, but the injected seam stays available rather
    # than silently reporting "no run state" for a recoverable gap).
    # A THIRD fallback, `_discover_harness_run_id_by_filesystem`, engages
    # only when BOTH of those return nothing -- a poisoned journal whose
    # poll timed out at launch (2026-08-15, see that helper's own
    # docstring) -- and never overrides either already-trusted source.
    harness_run_id = (
        journal_facts.harness_run_id
        or resolve_harness_run_id(fs, run_dir, run_id)
        # CAP-4: loop-home FILE read -- poisoned-journal harness_run_id recovery
        or _discover_harness_run_id_by_filesystem(home, journal_facts.launched_at)
    )
    snapshot = harness.run_status_snapshot(home, harness_run_id) if harness_run_id else None
    if snapshot is None:
        # TWO different causes, and they must not be conflated (this
        # distinction is the whole of DW-STATUS-2026-09-08-1's fix):
        #
        #   * `harness_run_id` RESOLVED, but its snapshot is gone -- the run
        #     existed and its state was cleaned up (`.bmad-loop/runs/
        #     .retired-*`). The run is OVER, so the home is free: report it
        #     retired, and `build_fleet_row` says `idle` with a WARN.
        #   * `harness_run_id` could not be resolved AT ALL -- a poisoned
        #     journal whose launch poll timed out, or one whose only sibling
        #     runs fall outside the correlation window (the 2026-08-15
        #     incident). Nothing is known and the run may still be LIVE, so
        #     `unknown` stays correct. Reporting THAT as `idle` would be the
        #     precise false-green the CAP-2 fallback guard exists to prevent.
        if harness_run_id is not None:
            return status_core.FleetHomeFacts(slug=slug, branch=branch, has_run=True, run_state_retired=True)
        return status_core.FleetHomeFacts(slug=slug, branch=branch, has_run=True, journal_unreadable=True)

    # `journal_facts.supervisor_pid` (never `launch_pid`, which names the
    # DETACHED HARNESS process, a different process entirely -- see this
    # module's own `_SUPERVISOR_ATTACH_KIND` comment). `None` (the
    # supervisor never attached at all) is treated identically to a
    # confirmed-dead supervisor -- the safe direction, never silently
    # "alive".
    supervisor_alive = (
        process.is_alive(journal_facts.supervisor_pid) if journal_facts.supervisor_pid is not None else False
    )

    # Story 5.8 (a dead supervisor sidecar must not hide a live engine,
    # FR-36/AD-5): `journal_facts.launch_pid` -- the DETACHED HARNESS
    # process's own pid, already recovered above (guaranteed non-`None`
    # here; the `launch_pid is None` branch already returned) -- probed
    # with the SAME `ProcessPort.is_alive` call used for the supervisor
    # just above. No new file read, no new subprocess, no new pid to
    # recover (AD-5): this pid was already in hand, at the cost of one
    # extra `is_alive` liveness check (a bare pid-existence probe) per
    # home. `derive_home_state` only softens its "supervisor dead"
    # trigger when this reads `True`.
    engine_alive = process.is_alive(journal_facts.launch_pid)

    elapsed_seconds: float | None = None
    if journal_facts.launched_at is not None:
        elapsed_seconds = (clock.now() - journal_facts.launched_at).total_seconds()

    return status_core.FleetHomeFacts(
        slug=slug,
        branch=branch,
        has_run=True,
        finished=snapshot.finished,
        paused_stage=snapshot.paused_stage,
        tasks=snapshot.tasks,
        supervisor_alive=supervisor_alive,
        engine_alive=engine_alive,
        elapsed_seconds=elapsed_seconds,
        budget_consumed=journal_facts.budget_consumed,
        budget_consumed_usd=journal_facts.budget_consumed_usd,
        layer_savings=journal_facts.layer_savings,
        layer_savings_usd=journal_facts.layer_savings_usd,
        paused_reason=snapshot.paused_reason,
        escalated_spec_file=snapshot.escalated_spec_file,
        escalated_task_phase=snapshot.escalated_task_phase,
        # Story 25.5 (CAP-5): threaded from the SAME snapshot read the
        # three fields above already paid for -- never a second read.
        escalated_preserve_ref=snapshot.escalated_preserve_ref,
    )


# Story 5.5's own relative path to the EXISTING, already-shipped
# repo-level detector (registered in `scripts/detectors.py`'s own runtime
# registry) -- never a second, independently-maintained copy of its own
# branch-vs-remote diff logic (AD-48).
_UNPUSHED_WORK_SCRIPT_RELPATH = ("scripts", "unpushed_work_check.py")

# A generous but bounded ceiling for the ONE subprocess call the fleet
# summary makes per invocation -- a hung detector must not hang this whole
# command (the same "bounded, never unbounded" rationale `cli/deploy.py::
# _RESYNC_TIMEOUT_S` already establishes for its own single `ProcessPort.
# run` call, though at a different value -- that call's own remedy
# commands can legitimately run longer). Code review (2026-08-07, Edge
# Case Hunter): this value is NOT itself a guarantee of NFR-14's 10-second/
# 7-homes sweep budget -- it is a ceiling against a genuinely hung
# subprocess, not a target the detector is expected to normally approach;
# the detector's own real-world runtime (two git subprocesses per LOCAL
# branch) is the actual determinant of whether NFR-14 holds in practice.
_UNPUSHED_WORK_TIMEOUT_S = 30.0

# The detector's own documented `UNKNOWN` exit code (offline / no remote)
# -- printed as PLAIN TEXT even with `--json` passed (see
# `scripts/unpushed_work_check.py::main`), so it is never JSON-parseable
# and must be special-cased before the JSON parse is even attempted.
_UNPUSHED_WORK_UNKNOWN_EXIT_CODE = 2


def _gather_unpushed_work_findings(
    process: ProcessPort, repo_root: Path
) -> tuple[dict[str, dict[str, object]] | None, Finding | None]:
    """Runs ``scripts/unpushed_work_check.py --json --branches-only`` ONCE
    for the whole fleet sweep (FR-62/AD-48: read from that EXISTING
    detector, never re-derive its branch-vs-remote diff, remote-branch
    enumeration, or shortstat computation a second way). ``--branches-only``
    is always passed -- the detector's own dangling-commit scan (``git
    fsck``) is out of this story's scope (the Design Notes' own NFR-14
    rationale).

    Returns ``(by_ref, None)`` on success: a mapping of branch ref ->
    ``{"files": int, "stat": str, "remedy": str}`` (the detector's own
    ``unpushed-branch`` findings, verbatim -- never a re-derived line
    count), possibly empty when the detector confirms a clean fleet.

    Returns ``(None, finding)`` when the detector could not be consulted
    AT ALL this run: the script could not be launched (missing, permission
    failure), it exited its own documented ``UNKNOWN`` code (offline / no
    remote -- printed as PLAIN TEXT even with ``--json``, so never
    JSON-parseable), or its stdout failed to parse as the expected JSON
    shape. This is never silently treated as "no unpushed work" -- the
    exact false-green the detector's own module docstring names as the
    2026-07-31 incident's root cause; the caller folds the returned
    ``finding`` into the envelope and reports every row's own
    ``unpushed_work`` as ``null`` (unknown, not clean)."""
    script_path = repo_root.joinpath(*_UNPUSHED_WORK_SCRIPT_RELPATH)
    unavailable_finding = Finding(
        code=_MRS_STATUS_009,
        severity=Severity.WARN,
        message=(
            "the unpushed-work detector "
            f"({'/'.join(_UNPUSHED_WORK_SCRIPT_RELPATH)}) could not be "
            "consulted this run -- every home's unpushed_work reports "
            "null (unknown), never fabricated as clean"
        ),
    )

    try:
        result = process.run(
            # Code review (2026-08-07, Edge Case Hunter): `sys.executable`,
            # never a bare `"python3"` -- `cli/loop_run.py`'s own established
            # precedent for spawning a Python child (`spawn_detached([sys.
            # executable, "-m", ...])`) exists precisely so the child runs
            # under the SAME interpreter/environment Marshal itself is
            # running under. A bare `"python3"` resolved off `PATH` can
            # silently be a DIFFERENT interpreter (or absent entirely) in a
            # pixi/conda env whose activated shell doesn't expose that
            # exact name -- degrading every run to MRS-STATUS-009 in
            # exactly the environments most likely to differ from a
            # developer's default shell.
            [sys.executable, str(script_path), "--json", "--branches-only"],
            cwd=repo_root,
            timeout_s=_UNPUSHED_WORK_TIMEOUT_S,
        )
    except ProcessError:
        return None, unavailable_finding

    if result.returncode == _UNPUSHED_WORK_UNKNOWN_EXIT_CODE:
        return None, unavailable_finding

    try:
        payload = json.loads(result.stdout)
    except json.JSONDecodeError, TypeError, ValueError:
        return None, unavailable_finding

    raw_findings = payload.get("findings") if isinstance(payload, dict) else None
    if not isinstance(raw_findings, list):
        return None, unavailable_finding

    # Code review (2026-08-07, Edge Case Hunter): `files`/`stat`/`remedy`
    # are now type-validated, not merely read via a bare `.get()` -- a
    # structurally-valid-but-incomplete entry (a future detector version,
    # a truncated write) previously still counted as "matched," producing
    # a real MRS-STATUS-008 WARN with garbage content (e.g. "carries None
    # file(s)... (None) -- None") instead of degrading. A malformed entry
    # is now SKIPPED (never surfaced with placeholder content) -- the
    # SWEEP still succeeds on every other well-formed entry; only this one
    # bad entry is dropped, never escalated to a whole-sweep MRS-STATUS-009
    # (a single malformed entry is not evidence the whole detector run is
    # untrustworthy).
    by_ref: dict[str, dict[str, object]] = {}
    for entry in raw_findings:
        if not isinstance(entry, dict) or entry.get("kind") != "unpushed-branch":
            continue
        ref = entry.get("ref")
        if not isinstance(ref, str) or not ref:
            continue
        files = entry.get("files")
        stat = entry.get("stat")
        remedy = entry.get("remedy")
        if (
            not isinstance(files, int)
            or isinstance(files, bool)
            or not isinstance(stat, str)
            or not stat
            or not isinstance(remedy, str)
            or not remedy
        ):
            continue
        by_ref[ref] = {"files": files, "stat": stat, "remedy": remedy}
    return by_ref, None


def _home_run_ids(home: Path | None) -> frozenset[str]:
    """Run ids under this home's own ``.bmad-loop/runs`` -- how an engine scratch ref is attributed
    to a row (Story 87.9). A bare ``iterdir``, the precedent ``_gather_failed_patches`` documents;
    an unreadable tree attributes nothing, so its refs surface fleet-wide instead."""
    if home is None:
        return frozenset()
    try:
        return frozenset(child.name for child in (home / ".bmad-loop" / "runs").iterdir() if child.is_dir())
    except OSError:
        return frozenset()


def _debt_list(debt: Mapping[str, object], key: str) -> list[str]:
    value = debt.get(key)
    return [str(item) for item in value] if isinstance(value, (list, tuple)) else []


def _name_refs(names: Sequence[str]) -> str:
    shown = ", ".join(_one_line(name) for name in names[:_DEBT_NAMES_SHOWN])
    extra = len(names) - _DEBT_NAMES_SHOWN
    return f"{shown} (+{extra} more)" if extra > 0 else shown


def _preserve_debt_findings(slug: str | None, debt: Mapping[str, object]) -> list[Finding]:
    """One WARN per kind of preserve debt in ``debt`` (Story 87.9) -- per row with ``slug``, fleet-wide without."""
    where = f"{slug}: " if slug is not None else "fleet-wide, matching no row: "
    path = slug
    findings: list[Finding] = []
    tags = _debt_list(debt, "local_only_tags")
    if tags:
        findings.append(
            Finding(
                code=_MRS_STATUS_016,
                severity=Severity.WARN,
                message=(
                    f"{where}{len(tags)} preserve tag(s) exist only locally -- `git ls-remote` does not list "
                    f"them on origin: {_name_refs(tags)} -- push with `marshal preserve push` once "
                    f"`pyforge.marshal.preserve_refs` is on, or "
                    f"`scripts/legacy_preserve_promote.py --push-reviewed` for a reviewed legacy twin"
                ),
                path=path,
            )
        )
    scratch = _debt_list(debt, "unpromoted_scratch_refs")
    if scratch:
        findings.append(
            Finding(
                code=_MRS_STATUS_017,
                severity=Severity.WARN,
                message=(
                    f"{where}{len(scratch)} engine scratch ref(s) no preserve tag holds: {_name_refs(scratch)} "
                    "-- promote each with `marshal preserve tag` before the engine prunes it"
                ),
                path=path,
            )
        )
    patches = _debt_list(debt, "patches_without_tag")
    if patches:
        findings.append(
            Finding(
                code=_MRS_STATUS_018,
                severity=Severity.WARN,
                message=(
                    f"{where}{len(patches)} failed-story patch(es) with no preserve tag: {_name_refs(patches)} "
                    "-- tag the work with `marshal preserve tag` before discarding the patch"
                ),
                path=path,
            )
        )
    return findings


# Story 4.14's own relative glob for bmad-loop's own on-disk shape (external
# to this repo, defined by bmad-loop itself, never Marshal): a
# session-timeout-killed story's preserved diff, one per failed attempt.
# CAP-4: loop-home FILE read -- failed-story patch glob (durability signal, not run-state truth)
_FAILED_PATCH_GLOB = ".bmad-loop/runs/*/failed/*/changes.patch"


def _dispatch_only_slugs(repo_root: Path) -> tuple[str, ...]:
    """Story 51.12 (MARSHL-CAP-259): every station whose
    Tier-3 under THIS checkout carries at least one dispatch run
    (``_bmad-output/projects/<slug>/implementation-artifacts/dispatch-runs/
    <run>/journal.jsonl``), sorted by slug. A dispatch-only checkout -- one
    station per clone, MRS-DISP-041's pattern -- has no ``loop/<slug>``
    worktree at all, so ``run_status``'s worktree sweep yields no row for
    it and ``_merge_dispatch_overlay`` has nothing to land on: the station
    read as absent and ``marshal watch`` as idle while its dispatch session
    ran (found 2026-09-20 00:47Z in the marshal and steward clones). Read
    through ``cli/dispatch.py``'s own locators, never a second directory
    convention."""
    from ..core import dispatch as dispatch_core
    from .dispatch import latest_dispatch_run_dir

    projects_dir = dispatch_core.canonical_repo_root(repo_root) / "_bmad-output" / "projects"
    if not projects_dir.is_dir():
        return ()
    return tuple(
        sorted(
            child.name
            for child in projects_dir.iterdir()
            if child.is_dir() and latest_dispatch_run_dir(repo_root, child.name) is not None
        )
    )


def _gather_failed_patches(home: Path) -> tuple[tuple[Path, int], ...]:
    """Every REPORTABLE ``.bmad-loop/runs/*/failed/*/changes.patch`` under
    this home (Story 4.14, FR-176), as ``(path, size_bytes)`` pairs --
    bmad-loop's own on-disk shape for a session-timeout-killed story's
    preserved diff. A bare ``Path.glob``, never routed through ``FsPort``
    (no directory-listing primitive exists on that port; adding one for
    this single, read-only caller would be disproportionate -- mirrors
    ``cli/loop_run.py::_latest_run_dir``'s own documented, identical
    precedent). Sorted for a deterministic sweep order; an absent
    ``.bmad-loop`` tree degrades to "none found", the same failure handling
    ``_latest_run_dir`` itself already uses.

    **A permission failure does NOT reach the ``except OSError`` below**
    (review finding, 2026-08-10, pass 5 -- this docstring previously said
    it did, contradicting ``core/status.py::FleetHomeFacts.failed_patches``,
    which states the real behaviour). ``Path.glob`` suppresses the
    ``OSError`` from an unreadable directory mid-traversal and silently
    yields a PARTIAL result: verified on CPython 3.14.6, ``chmod 000`` on
    one ``failed/<story>/`` makes just that patch vanish while its siblings
    are still reported, and ``chmod 000`` on ``failed/`` empties the home
    -- neither raises, so neither is distinguishable here from "clean". The
    ``except OSError`` guards only a failure raised before iteration
    begins. This is a known, recorded limit of this signal, deferred rather
    than reported (closing it honestly needs enumeration-integrity
    reporting under a new finding code); do NOT read ``()`` as proof the
    tree was fully read.

    **EVERY reportability test lives HERE, never at the caller's per-entry
    loop** -- so a non-empty return genuinely means "there is something to
    report", and "nothing reportable" and "nothing found" are the same
    state. Three tests, each of which would otherwise leave the caller's
    ``if patch_paths:`` gate open on a patch it then silently skips --
    paying for the ``main`` commit-subject read and able to emit an
    ORPHANED ``MRS-STATUS-011`` while every row still (correctly) reported
    ``failed_patches: []`` (reproduced live, review pass 3):

    1. ``is_file()`` -- ``Path.glob`` does not distinguish file kind and
       ``.stat()`` on a directory succeeds rather than raising, so a
       directory literally named ``changes.patch`` would be reported as a
       fabricated entry (review pass 2).
    2. ``st_size > 0`` -- a zero-byte patch means the kill landed BEFORE
       any diff was written, so it preserved nothing to recover and
       warning about it would direct an operator at an empty file (review
       pass 2 asked for the skip; pass 3 moved it here, where it belongs).
    3. ``OSError`` on the ``stat()`` itself -- a patch that vanished
       between the glob and the stat is simply not reportable.

    Returning the size alongside the path is what makes 2 and 3 possible
    here at all: the caller must not re-``stat()``, both because that
    would reintroduce the very skip-after-the-gate hole this closes and
    because a second stat could disagree with the first."""
    pairs: list[tuple[Path, int]] = []
    try:
        # CAP-4: loop-home FILE read -- enumerate failed-story patch files
        candidates = sorted(home.glob(_FAILED_PATCH_GLOB))
    except OSError:
        return ()
    for path in candidates:
        try:
            if not path.is_file():
                continue
            size_bytes = path.stat().st_size
        except OSError:
            continue
        if size_bytes == 0:
            continue
        pairs.append((path, size_bytes))
    return tuple(pairs)


# Every C0 control, DEL, and the three non-C0 characters `str.splitlines`
# also breaks on (NEL, LINE SEPARATOR, PARAGRAPH SEPARATOR). See `_one_line`.
_CONTROL_RE = re.compile(r"[\x00-\x1f\x7f\x85\u2028\u2029]+")


def _one_line(value: object) -> str:
    """``value`` as a single-line ``str`` (Story 4.14) -- the SAME
    newline-stripping ``_render_text_status`` already applies to
    ``unpushed.stat``, hoisted so every one of this story's own finding
    messages gets it rather than only some of them.

    Required because a ``failed/<story>/`` directory name is a raw POSIX
    filename, which may legally contain a newline, and BOTH the story key
    (when it does not parse, ``_render_story_key_best_effort`` returns the
    raw name) and the patch path (always, on every entry) are interpolated
    into ``Finding.message``. ``_render_text_status``'s own findings block
    prints one finding per line WITHOUT sanitizing, so an unsanitized
    newline forges a findings line no finding emitted -- reproduced live,
    review finding 2026-08-10 pass 4, and the identical class already fixed
    in ``cli/config.py``. The wider, cross-cutting gap this does NOT close
    (``MRS-STATUS-008``'s own ``remedy``/``stat`` interpolation shares it)
    stays recorded in the deferred-work ledger.

    Every character ``str.splitlines`` treats as a line break is collapsed,
    not only ``\\n``/``\\r`` (review finding, 2026-08-10, pass 5). The
    original pair was too narrow for this function's OWN stated threat
    model: if a ``failed/<story>/`` directory name may legally carry a
    newline then it may equally carry ``\\v``, ``\\f``, ``\\x1c``-``\\x1e``,
    ``\\x85``, ``\\u2028`` or ``\\u2029`` -- all legal in a POSIX/UTF-8
    filename, all split by ``splitlines`` (the very method this story's own
    forged-line test asserts with), and several rendered as a line break by
    a terminal. Also collapses the remaining C0 controls and ``\\x7f``,
    which cannot forge a line but can rewrite one already printed."""
    return _CONTROL_RE.sub(" ", str(value)).strip()


def _name_patches(named: list[tuple[str, dict[str, object]]]) -> str:
    """``named`` -- ``(slug, entry)`` pairs -- rendered as a human-readable,
    deterministic phrase naming each patch (Story 4.14, review finding
    2026-08-10 pass 3). The intent contract's Always bullet requires that a
    patch whose landed-status "could not be determined" raise "exactly one
    WARN naming it" -- so the single ``MRS-STATUS-011`` that degrades a set
    of patches has to name them, not merely count them.

    Each patch is named ``<slug>/<story_key>``, never a bare story key
    (review finding, 2026-08-10 pass 4): the sweep-wide arm names patches
    from EVERY home at once, and story numbers repeat across stations by
    construction -- live, ``pyforge-doctor`` and ``pyforge-warden`` both
    carry a ``6-9-*`` patch, so a bare-key rendering emitted ``6.9, 6.9``
    and named neither. Sorted for determinism and ``_one_line``-sanitized,
    since an entry's key may fall back to a raw POSIX directory name.

    ``@<run_id>`` closes the SAME collision one level down (review finding,
    2026-08-10, pass 5): a home accumulates one ``failed/<story>/`` per
    killed attempt, so repeated attempts at ONE story in ONE home rendered
    identically -- live, ``pyforge-steward`` carries three run dirs, and the
    degenerate case read ``(steward/8.1, steward/8.1, steward/8.1)`` and
    located none of them. This is exactly why ``MRS-STATUS-010`` already
    names ``run_id`` (review finding, pass 2); ``MRS-STATUS-011`` is the
    ONLY report a ``done: null`` patch ever gets, since ``010`` fires solely
    for ``done is False``, so the omission bit harder here."""
    keys = sorted(
        f"{_one_line(slug)}/{_one_line(entry.get('story_key'))}@{_one_line(entry.get('run_id'))}"
        for slug, entry in named
    )
    if not keys:
        return "no patches"
    return f"{len(keys)} patch(es) ({', '.join(keys)})"


def _resolve_merged_keys(
    slug: str,
    main_subjects: tuple[str, ...],
    *,
    spec_status_for: promotion.SpecStatusReader | None = None,
) -> tuple[frozenset[str], tuple[Finding, ...], str]:
    """``_merged_keys_for_slug`` without the count of conforming subjects: ``slug``'s merged keys, the findings raised
    resolving its ``merge_subject_template``, and that template. The board views (Story 139.18) never read the count,
    and it was one more pass over the whole history for each station."""
    findings: list[Finding] = []
    project_data: Mapping[str, object] = {}
    if policy_core.is_valid_project_slug(slug):
        policy_path = conventional_project_policy_path(slug)
        try:
            present = policy_path.is_file()
        except OSError:
            present = True
        if present:
            try:
                project_data = _read_project_policy(policy_path)
            except PolicyIOError as exc:
                findings.append(exc.finding)
    effective, policy_findings = policy_core.compose(project_slug=slug, project=project_data, flags={})
    findings.extend(policy_findings)
    template = str(effective.merge_subject_template.value)
    if spec_status_for is None:
        keys = promotion.merged_story_keys(main_subjects, template, slug)
    else:
        keys = promotion.corroborated_merged_story_keys(main_subjects, template, slug, spec_status_for=spec_status_for)
    return frozenset(str(key) for key in keys), tuple(findings), template


def _merged_keys_for_slug(
    slug: str,
    main_subjects: tuple[str, ...],
    *,
    spec_status_for: promotion.SpecStatusReader | None = None,
) -> tuple[frozenset[str], tuple[Finding, ...], int]:
    """``slug``'s own durably-merged story keys, as canonical dot-form
    ``str``s, plus every ``Finding`` raised while resolving ``slug``'s own
    ``merge_subject_template`` (Story 4.14), plus how many of
    ``main_subjects`` conform to any merge-subject pattern (Story 82.8, the
    raw ``promotion.count_conforming_subjects`` count ``cli/deploy.py``
    reports as ``subjects_matched``) -- the ONE policy-read-then-
    ``promotion.merged_story_keys`` sequence, shared by both
    ``_reconcile_ledger`` below (an explicit ``--project`` diagnostic view,
    which surfaces every returned finding, including a policy ERROR, at
    face value) and the failed-story-patch fold in ``run_status``'s fleet
    sweep (which must NOT let an unrelated policy misconfiguration for one
    project promote a best-effort durability check into an ERROR-severity,
    exit-code-changing result on the DEFAULT view -- see that call site's
    own handling of the returned findings). A single independently
    -maintained copy of this sequence would violate this codebase's own
    "one owner for the merge-subject form" rule; review finding, 2026-08-10:
    the first version of this story duplicated it instead of sharing it.

    Note the POSITIVE/NEGATIVE asymmetry of the returned set, which every
    caller must respect (``core/status.py``'s own ``CONFIDENCE_CONFIRMED``/
    ``CONFIDENCE_UNCONFIRMED`` block carries the full rationale): a key
    PRESENT here is the STRONGER direction, while a key ABSENT proves
    nothing -- ``promotion.merged_story_keys`` (Story 20.10 / FR-191 CAP-3:
    ``pyforge.core.landing_evidence``) still cannot parse a story key out of
    a GitHub squash-merge's free-form prose subject.

    "Stronger", not "proof" (review finding, 2026-08-10, pass 4). The
    positive direction previously carried a known, VERIFIED contamination
    of its own: ``extract_story_key_from_github_merge_subject`` took no
    ``project_slug`` at all -- unlike the bmad-loop pattern, scoped after a
    live collision -- so in this repo's single shared ``git log`` one
    station's ``<epic>.<seq>`` could be "merged" on the sole evidence of a
    DIFFERENT station's PR-merge subject. Measured 2026-08-10 against
    ``main``'s 2,353 subjects, ``pyforge-mason``, ``pyforge-doctor`` and
    ``pyforge-scribe`` each returned ~30 keys, most of them another
    station's. CLOSED 2026-08-15: grammar scoping now threads through
    automatically here via the ``slug`` already passed to
    ``merged_story_keys`` below. So the honest reading now: ABSENT still
    proves nothing (the squash-merge blind spot below remains real), but
    PRESENT is no longer cross-project blind.

    ``spec_status_for`` (Story 56.1, CAP-266): when given, the keys come from
    ``promotion.corroborated_merged_story_keys`` -- the form ``dispatch
    land`` uses for ALREADY_LANDED, where a station-branch PR merge counts
    only if the key's tracked spec reads ``done`` on ``origin/main`` (Story
    51.7/CAP-255). Omitted, the uncorroborated form is unchanged.

    The count is what tells "``main_subjects`` examined, none conformed" (a
    shallow or grafted history) from "nothing has merged": a caller whose
    history is non-empty and whose count is ``0`` holds a history that
    cannot show what landed, and an empty ``merged`` set from it proves
    nothing."""
    merged, findings, template = _resolve_merged_keys(slug, main_subjects, spec_status_for=spec_status_for)
    conforming = promotion.count_conforming_subjects(main_subjects, template, slug)
    return merged, findings, conforming


def _read_landing_subjects(vcs: VcsPort, root: Path) -> tuple[str, ...]:
    """The commit subjects every "did this story land" question in this
    module is judged from (Story 82.8, DW-FU-4-14-9): ``origin/main`` then
    local ``main``, concatenated exactly as the retired ``_scan_promotions``
    of ``cli/deploy.py`` built its ``combined_subjects`` for the same
    ``core.promotion.merged_story_keys`` owner. A story whose merge reached
    ``origin/main`` but whose local ``main`` has not fast-forwarded yet --
    live and recurring, 20-35 minutes at a time -- is durable to ``deploy
    promote`` and must be durable here too.

    ``origin/main`` is best-effort: a missing or unfetched one is the
    ordinary "no push route available" case ``deploy`` already tolerates.
    Local ``main`` is REQUIRED -- its ``VcsCommandError`` propagates, so no
    caller ever reads a silently-empty history as "nothing merged". Reads
    only the refs the checkout already holds; never fetches (AD-5)."""
    try:
        origin_subjects = vcs.commit_subjects(root, ORIGIN_MAIN)
    except VcsCommandError:
        origin_subjects = ()
    main_subjects = vcs.commit_subjects(root, local_branch_ref(_MERGE_BASE_BRANCH))
    return tuple(origin_subjects) + tuple(main_subjects)


@dataclass
class _MainSubjects:
    """The landing history (``origin/main`` plus ``main``,
    ``_read_landing_subjects``), read at most once per status sweep and
    shared by every consumer in it: Story 4.14's failed-patch check and
    Story 56.1's landing-superseded check. ``subjects`` is ``None`` until a
    read succeeds; ``error`` keeps a failed read's cause for the caller that
    reports it (the failed-patch check's ``MRS-STATUS-011``)."""

    attempted: bool = False
    subjects: tuple[str, ...] | None = None
    error: VcsCommandError | None = None

    def read(self, vcs: VcsPort, root: Path) -> tuple[str, ...] | None:
        if not self.attempted:
            self.attempted = True
            try:
                self.subjects = _read_landing_subjects(vcs, root)
            except VcsCommandError as exc:
                self.error = exc
        return self.subjects


# =============================================================================
# Marshal Story 139.18 (MARSHL-CAP-60, MARSHL-CAP-312): a station's tickets, read through the ticket tree and
# shown through the status table's one board view, for `marshal status` and `marshal watch` alike.
# =============================================================================


def read_station_tickets(repo_root: Path, slug: str) -> tuple[list[ticket_tree.TicketRow] | None, tuple[Finding, ...]]:
    """``slug``'s tickets as ``pyforge.core.ticket_tree.read_statuses`` reads them, in build order.

    ``None`` and no finding when ``slug`` names no station's initiative or the checkout holds no such folder (there is
    nothing to show); ``None`` and one ``MRS-STATUS-005`` (WARN) when the folder is there but cannot be read."""
    try:
        folder = planning_store.initiative_dir(repo_root, slug)
    except planning_store.PlanningStoreError:
        return None, ()
    if not folder.is_dir():
        return None, ()
    try:
        return ticket_tree.read_statuses(repo_root, slug), ()
    except (ticket_tree.TicketTreeError, OSError) as exc:
        return None, (
            Finding(
                code=_MRS_STATUS_005,
                severity=Severity.WARN,
                message=f"project {slug!r}: cannot read its ticket tree at {folder}: {_one_line(exc)}",
                path=str(folder),
            ),
        )


def _blocked_reasons(tickets: Sequence[ticket_tree.TicketRow]) -> dict[str, str]:
    """Each ``blocked`` ticket's ``blocked_reason``, as its plan states it (``tickets.py mark --blocked`` writes it)."""
    reasons: dict[str, str] = {}
    for ticket in tickets:
        found = ticket_status.row(ticket.status)
        if found is None or found.count is not ticket_status.Count.BLOCKED or ticket.plan is None:
            continue
        try:
            reason = dispatch_harness_done.parse_blocking_condition(ticket.plan.read_text("utf-8"), path=ticket.plan)
        except OSError:
            continue
        if reason:
            reasons[ticket.ref] = reason
    return reasons


def _merged_refs(tickets: Sequence[ticket_tree.TicketRow], merged_keys: frozenset[str]) -> frozenset[str]:
    """The refs whose story key is among ``merged_keys`` (canonical dot-form keys); a ref that is no story key is never
    merged."""
    refs: set[str] = set()
    for ticket in tickets:
        try:
            key = str(normalize(ticket.ref))
        except MalformedStoryKeyError:
            continue
        if key in merged_keys:
            refs.add(ticket.ref)
    return frozenset(refs)


def _merged_keys_or_none(slug: str, subjects: tuple[str, ...]) -> frozenset[str]:
    """``slug``'s merged keys from ``subjects``; a project policy that cannot be read leaves the set empty here, so a
    board never turns a policy fault into an exit code (the failed-patch fold's rule)."""
    keys, policy_findings, _template = _resolve_merged_keys(slug, subjects)
    return frozenset() if policy_findings else keys


def _done_keys(tickets: Sequence[ticket_tree.TicketRow]) -> frozenset[str]:
    """The canonical dot-form story keys of the tickets that read ``done`` through the status table; a ref that is no
    story key, and a status the table lacks, are skipped (the latter is the board view's ``MRS-STATUS-019``)."""
    keys: set[str] = set()
    for ticket in tickets:
        found = ticket_status.row(ticket.status)
        if found is None or found.count is not ticket_status.Count.DONE:
            continue
        try:
            keys.add(str(normalize(ticket.ref)))
        except MalformedStoryKeyError:
            continue
    return frozenset(keys)


class _StationReads:
    """Each station's tickets as ``read_station_tickets`` gives them, read at most once per call: a station's board
    and the test of whether another station holds a key (``_bare_form_keys``) read the same trees."""

    def __init__(self, repo_root: Path) -> None:
        self._root = repo_root
        self._seen: dict[str, tuple[list[ticket_tree.TicketRow] | None, tuple[Finding, ...]]] = {}

    def of(self, slug: str) -> tuple[list[ticket_tree.TicketRow] | None, tuple[Finding, ...]]:
        if slug not in self._seen:
            self._seen[slug] = read_station_tickets(self._root, slug)
        return self._seen[slug]


def _keys_held_elsewhere(slug: str, reads: _StationReads) -> frozenset[str] | None:
    """Every story key a station other than ``slug`` holds; ``None`` when one of those trees exists and cannot be
    read, since whether it holds a key is then not known."""
    keys: set[str] = set()
    for station in planning_store.initiatives():  # the guild's too, by its own name (DW-marshal-139-18-9)
        other = long_form(station) if station in STATIONS else station
        if other == slug:
            continue
        tickets, findings = reads.of(other)
        if tickets is None:
            if findings:
                return None
            continue
        for ticket in tickets:
            try:
                keys.add(str(normalize(ticket.ref)))
            except MalformedStoryKeyError:
                continue
    return frozenset(keys)


def _bare_form_keys(
    slug: str,
    subjects: tuple[str, ...],
    unmerged_done_keys: frozenset[str],
    reads: _StationReads,
) -> frozenset[str]:
    """Of ``unmerged_done_keys`` (``slug``'s ``done`` tickets with no merge seen), the keys the loop's merge before the
    ``{slug}`` template names (``Merge 28-10 into main``; ``promotion.legacy_merged_story_keys``) and no other station
    holds: the subject carries no station, so a key two stations hold lands neither. Fails closed: a sibling station
    whose tree cannot be read credits nothing. The stations' trees are read only when a bare subject names one of the
    keys."""
    if not unmerged_done_keys:
        return frozenset()
    named = promotion.legacy_merged_story_keys(
        subjects, slug, claimed=frozenset(normalize(key) for key in unmerged_done_keys)
    )
    if not named:
        return frozenset()
    elsewhere = _keys_held_elsewhere(slug, reads)
    if elsewhere is None:
        return frozenset()
    return frozenset(str(key) for key in named) - elsewhere


def station_ticket_board(
    repo_root: Path,
    slug: str,
    *,
    subjects: Callable[[], tuple[str, ...] | None],
    reads: _StationReads | None = None,
    list_landed: bool = True,
) -> tuple[dict[str, object] | None, tuple[Finding, ...]]:
    """``slug``'s board as ``marshal status`` and ``marshal watch`` print it (Story 139.18): the status table's one
    board view (``core.status.ticket_board_view``) over the ticket tree, with each ``blocked`` plan's reason and the
    merges ``subjects()`` (the landing history) shows: the policy's template, then the loop's merge before the
    ``{slug}`` template for a key no other station holds. The history is asked for only when a ticket reads ``done``.
    ``list_landed=False`` leaves the ``done`` tickets whose merge is seen out of ``rows`` (counted in the board's
    ``done_with_merge``). ``None`` when ``read_station_tickets`` gives no tickets. The findings are the read's and the
    view's (``MRS-STATUS-019`` for a status the table lacks)."""
    reads = reads if reads is not None else _StationReads(repo_root)
    tickets, findings = reads.of(slug)
    if tickets is None:
        return None, findings
    done_keys = _done_keys(tickets)
    merged_keys: frozenset[str] = frozenset()
    history = subjects() if done_keys else None
    if history:
        merged_keys = _merged_keys_or_none(slug, history)
        merged_keys |= _bare_form_keys(slug, history, done_keys - merged_keys, reads)
    view = status_core.ticket_board_view(
        tickets, merged_refs=_merged_refs(tickets, merged_keys), blocked_reasons=_blocked_reasons(tickets)
    )
    return view.to_payload(list_landed=list_landed), (*findings, *view.findings)


def gather_ticket_boards(
    repo_root: Path,
    project: str | None,
    *,
    subjects: Callable[[], tuple[str, ...] | None],
) -> tuple[dict[str, dict[str, object]], list[Finding]]:
    """Every station's board keyed by its ``pyforge-<station>`` slug, or only ``project``'s when given. The fleet's
    boards leave the ``done`` tickets whose merge is seen out of ``rows``; one station's lists every ticket."""
    slugs = (project,) if project is not None else tuple(long_form(station) for station in STATIONS)
    reads = _StationReads(repo_root)
    boards: dict[str, dict[str, object]] = {}
    findings: list[Finding] = []
    for slug in slugs:
        board, board_findings = station_ticket_board(
            repo_root, slug, subjects=subjects, reads=reads, list_landed=project is not None
        )
        findings.extend(board_findings)
        if board is not None:
            boards[slug] = board
    return boards, findings


def ticket_board_lines(slug: str, board: Mapping[str, object]) -> list[str]:
    """The text form of one board: the totals, then each ticket the operator acts on -- awaiting landing or blocked
    (with its reason) -- by ref and label, then one line counting the ``done`` tickets with no merge seen (the JSON
    form lists each)."""
    totals = board.get("totals")
    rows = board.get("rows")
    counts = totals.items() if isinstance(totals, Mapping) else ()
    lines = [f"tickets {slug}: " + " ".join(f"{name}={count}" for name, count in counts)]
    attention = {ticket_status.Count.BUILT.value, ticket_status.Count.BLOCKED.value}
    for row in rows if isinstance(rows, list) else ():
        if not isinstance(row, Mapping):
            continue
        if row.get("count") in attention:
            reason = f" ({_one_line(row['blocked_reason'])})" if row.get("blocked_reason") else ""
            lines.append(f"  {row['ref']} {row['shows_as']}{reason}: {_one_line(row['title'])}")
    unmerged = board.get("done_without_merge")
    if isinstance(unmerged, int) and unmerged > 0:
        lines.append(f"  {unmerged} done ticket{'' if unmerged == 1 else 's'} with no merge seen on main")
    return lines


def _landing_superseded(
    facts: status_core.FleetHomeFacts,
    *,
    slug: str,
    main: _MainSubjects,
    vcs: VcsPort,
    repo_root: Path,
) -> bool:
    """Story 56.1 (CAP-266): is this row's refused dispatch landing's story
    on ``main``?

    A git fact only. It does not say the landing's post-merge finalize ran
    -- a finalize (promote + ledger) failure journals the same
    ``MRS-DISP-020`` after the merge -- so whether anything is still owed
    needs the tracked ledger too, which this summary must not read (AD-5)
    and ``fleet-picture`` does.

    Reads the landing history (``origin/main`` plus ``main``) only for a row
    that carries a refusal. Fails closed: an
    unparseable story key, an unreadable ``main``, or a policy finding that
    would change the exit code all answer ``False``, so the refusal stays
    actionable rather than being hidden on a guess. The spec-status reader
    answers only for this row's own key -- the one membership asked about --
    so other keys' station-branch merges cost nothing; it runs one ``git
    show`` per station-branch merge that names this key.

    Story 73.1 (CAP-281): a row whose latest run was a follow-up review
    (``facts.dispatch_followup_review``) reviews a story that is on ``main``
    from its FIRST landing, so that merge says nothing about the refused
    review landing. It reads only the subjects that reached ``origin/main``
    after the run's launch tip (``merge_subject_ref``) -- the run's own merge
    -- and answers ``False`` when it has no tip or the range cannot be read.
    A normal run's row reads the shared whole-``main`` history, as before."""
    if not facts.dispatch_story or not dispatch_landing.landing_was_refused(facts.dispatch_landing_findings):
        return False
    try:
        story_key = str(normalize(facts.dispatch_story))
    except MalformedStoryKeyError:
        return False
    if facts.dispatch_followup_review is None:
        subjects = main.read(vcs, repo_root)
    else:
        subject_ref = merge_subject_ref(ORIGIN_MAIN, followup_review=facts.dispatch_followup_review)
        if subject_ref is None:
            return False
        try:
            subjects = vcs.commit_subjects(repo_root, subject_ref)
        except VcsCommandError:
            return False
    if subjects is None:
        return False

    def _spec_status_for(candidate_key: StoryKey) -> str | None:
        if str(candidate_key) != story_key:
            return None
        try:
            spec_text = dispatch_core.spec_text_at_ref(vcs, repo_root, slug, story_key)
        except VcsCommandError:
            return None
        return promotion.read_spec_status(spec_text)

    merged, keys_findings, _ = _merged_keys_for_slug(slug, subjects, spec_status_for=_spec_status_for)
    if any(classify(f.code) not in (Verdict.CLEAN, Verdict.WARN) for f in keys_findings):
        return False
    return dispatch_landing.landing_refusal_superseded(
        facts.dispatch_landing_findings, story_merged_on_main=story_key in merged
    )


def run_status(
    args: argparse.Namespace,
    *,
    vcs: VcsPort | None = None,
    fs: FsPort | None = None,
    harness: HarnessPort | None = None,
    process: ProcessPort | None = None,
    clock: ClockPort | None = None,
    context: MarshalContext | None = None,
) -> int:
    # Story 5.6 (FR-65/AD-50): `context`, if `cli/main.py`'s dispatch
    # resolved one, is accepted but deliberately UNUSED here -- proving the
    # "resolved once at the front door" plumbing reaches this handler
    # without retrofitting its own internal policy/home-path derivation
    # (see this story's own Design Notes; `cli/main.py`'s module docstring
    # names the exact three already-shipped commands this applies to).
    del context
    # Local import -- `cli/init.py` imports `from . import deploy`, and
    # `cli/retire.py`'s own `run_retire` documents the identical `cli.deploy`/
    # `cli.init` load-order-cycle rationale for why `cli/loop_run.py` is never imported at
    # module level from a sibling module; mirrored here for the same reason.
    from .loop_run import _latest_run_dir, _resolve_harness_run_id_for_resume

    vcs = vcs if vcs is not None else GitVcs()
    fs = fs if fs is not None else LocalFs()
    harness = harness if harness is not None else resolve_loop_runner()
    process = process if process is not None else PosixProcess()
    clock = clock if clock is not None else SystemClock()

    run_id = getattr(args, "run", None)
    reconcile_ledger = getattr(args, "reconcile_ledger", False)

    # Story 5.2's own Always bullet: `--run` requires `--project` alongside
    # it -- checked FIRST, before any I/O (the same pre-I/O precedence
    # `cli/deploy.py::run_land_story`'s own `--justification` check
    # establishes for `_MRS_DEPLOY_006`).
    if run_id is not None and args.project is None:
        finding = Finding(
            code=_MRS_STATUS_003,
            severity=Severity.ERROR,
            message=(
                "--run requires --project SLUG alongside it -- a run id "
                "alone does not name which project's Tier-3 store to look "
                "under"
            ),
        )
        data = {"project": None, "run": run_id}
        return _emit(args, data, [finding])

    # Story 5.4's own Always bullet: `--reconcile-ledger` requires
    # `--project` alongside it -- the SAME pre-I/O precedence `--run` above
    # already establishes for this command; a fleet-wide reconciliation
    # sweep is out of this story's own scope.
    if reconcile_ledger and args.project is None:
        finding = Finding(
            code=_MRS_STATUS_006,
            severity=Severity.ERROR,
            message=(
                "--reconcile-ledger requires --project SLUG alongside it "
                "-- a fleet-wide reconciliation sweep is out of this "
                "command's scope"
            ),
        )
        # Code review (2026-08-07, Edge Case Hunter): `discrepancies` is a
        # REQUIRED field in `schemas/status.json`'s own data_version-3
        # shape -- every other data_version-3 return path already includes
        # it; this refusal path was the one exception, so a `--format json`
        # caller of this exact invocation got a payload that failed its
        # own published schema.
        data = {"project": None, "discrepancies": []}
        return _emit(args, data, [finding], _render_text_reconcile, data_version=3)

    # Code review (2026-08-07, Edge Case Hunter): `--run` and
    # `--reconcile-ledger` are mutually exclusive view SELECTORS (fleet
    # summary / run detail / ledger reconciliation are three distinct
    # reports); giving both silently let `--reconcile-ledger` win with no
    # signal that `--run` was ignored -- inconsistent with this module's
    # own "reported, never a silent partial" convention (see the module
    # docstring). Refused before any I/O, same tier as the two precondition
    # checks above.
    if reconcile_ledger and run_id is not None:
        finding = Finding(
            code=_MRS_STATUS_006,
            severity=Severity.ERROR,
            message=(
                "--run and --reconcile-ledger are mutually exclusive -- each selects a different report; pass only one"
            ),
        )
        data = {"project": args.project, "discrepancies": []}
        return _emit(args, data, [finding], _render_text_reconcile, data_version=3)

    if reconcile_ledger:
        return _reconcile_ledger(args, vcs=vcs, harness=harness)

    if run_id is not None:
        return _run_detail(args, run_id=run_id, vcs=vcs, fs=fs, harness=harness)

    findings: list[Finding] = []
    data: dict[str, object] = {"project": args.project, "homes": []}

    try:
        git_repo_root = vcs.repo_common_root(Path.cwd())
        worktrees = vcs.list_worktrees(git_repo_root)
    except VcsCommandError as exc:
        findings.append(
            Finding(
                code=_MRS_STATUS_002,
                severity=Severity.WARN,
                message=f"cannot enumerate the fleet's loop-home worktrees: {exc}",
            )
        )
        return _emit(args, data, findings)

    fleet: list[tuple[str, Path | None]] = []
    for entry in worktrees:
        if entry.branch is None or not entry.branch.startswith("loop/"):
            continue
        slug = entry.branch.removeprefix("loop/")
        if args.project is not None and slug != args.project:
            continue
        fleet.append((slug, entry.path))
    # Story 51.12 (CAP-259): a station with dispatch runs in this checkout's
    # Tier-3 but no loop home here still gets a row -- a placeholder "home
    # with no run yet" (`home=None`) that `_merge_dispatch_overlay` fills
    # from the run journal exactly as it does for a loop-home row.
    seen_slugs = {slug for slug, _ in fleet}
    # Story 110.23 (spec-feature-flag-governance CAP-7; CAP-259): the kill
    # switch. OFF lists loop homes only, as before Story 51.12.
    dispatch_only = _dispatch_only_slugs(git_repo_root) if dispatch_only_fleet_rows_enabled() else ()
    for slug in dispatch_only:
        if slug in seen_slugs:
            continue
        if args.project is not None and slug != args.project:
            continue
        fleet.append((slug, None))

    # Story 5.5 (FR-62/AD-48): the fleet's own unpushed-work evidence,
    # gathered ONCE for the whole sweep (never per-home -- the detector's
    # own read already covers every branch in the ONE physical repo every
    # loop home shares; see this module's own `_gather_unpushed_work_
    # findings` docstring). Skipped entirely when the fleet is empty --
    # nothing to fold it onto. `by_ref is None` means the detector could
    # not be consulted at all this run; every row below then reports
    # `unpushed_work: null` (unknown), never a silent "clean".
    unpushed_by_ref: dict[str, dict[str, object]] | None = {}
    if fleet:
        unpushed_by_ref, unpushed_unavailable_finding = _gather_unpushed_work_findings(process, git_repo_root)
        if unpushed_unavailable_finding is not None:
            findings.append(unpushed_unavailable_finding)

    # Story 87.9: the repository's preserve debt, read ONCE for the sweep and attributed to rows
    # below. Skipped when the unpushed-work detector could not be consulted: every row then reads
    # could-not-observe (the sweep already carries MRS-STATUS-009), never an empty "no debt".
    preserve_observation: core_preserve_refs.PreserveObservation | None = None
    if fleet and unpushed_by_ref is not None:
        preserve_observation = core_preserve_refs.observe_preserve_debt(git_repo_root, process=process)
        if preserve_observation is None:
            findings.append(
                Finding(
                    code=_MRS_STATUS_009,
                    severity=Severity.WARN,
                    message=(
                        "the preserve-debt read (local preserve tags against `git ls-remote` origin, engine "
                        "scratch refs) could not be completed this run -- every home's preserve_debt reports "
                        "could_not_observe, never fabricated as clean"
                    ),
                )
            )
    preserve_unobserved = bool(fleet) and preserve_observation is None
    matched_unpushed_refs: set[str] = set()
    claimed_debt_tags: set[str] = set()
    claimed_debt_scratch: set[str] = set()

    from .dispatch import (
        gather_fleet_finalize_escalations,
        gather_fleet_missing_spec_escalations,
    )

    missing_spec_escalations = gather_fleet_missing_spec_escalations(
        fs=fs,
        harness=harness,
        vcs=vcs,
        repo_root=git_repo_root,
    )
    finalize_escalations = gather_fleet_finalize_escalations(
        fs=fs,
        repo_root=git_repo_root,
    )

    # Story 4.14 (FR-176): the landing history -- `_read_landing_subjects`
    # (Story 82.8: `origin/main` best-effort plus local `main` required, as
    # `deploy` reads them) -- read at most
    # ONCE and reused for every home in the sweep -- a `git log`-scale walk
    # is the heavier read `--reconcile-ledger`'s own docs cite as its reason
    # for being opt-in, so reading it once keeps THAT cost paid a single
    # time no matter how many homes carry patches (mirrors
    # `_gather_unpushed_work_findings`'s own "one shared detector run for
    # the whole sweep" precedent). Only the git read is shared: each
    # patch-carrying home still composes its OWN project policy inside the
    # loop, since `merge_subject_template` is per-project by definition
    # (review finding, 2026-08-10, pass 3 -- this comment used to claim the
    # policy compose was cached too). It is resolved LAZILY, on first need,
    # purely so a fleet with genuinely zero failed patches never pays for
    # it at all -- that is a degenerate-case optimization, NOT the common
    # path: measured 2026-08-10, 7 of 8 live loop homes carry at least one
    # patch, so a real sweep performs this read essentially always. Story
    # 56.1 (CAP-266) shares the same single read for its landing-superseded
    # check, through `_MainSubjects`.
    main = _MainSubjects()
    # `_MRS_STATUS_011`'s cause 1 is recorded here and reported ONCE after
    # the whole per-home loop, so the single sweep-wide WARN can NAME every
    # patch it degraded (the intent contract's Always bullet) -- it cannot
    # be emitted at the point of failure, since the homes scanned later in
    # the sweep are not yet known there.
    main_read_error: VcsCommandError | None = None
    main_unavailable: list[tuple[str, dict[str, object]]] = []
    # Story 82.8 (DW-FU-4-14-12): every finding the per-home loop raises is
    # kept with the slug of the home it is about, so `--escalations` can
    # filter findings with the rows it filters. `findings` itself holds only
    # the sweep-wide ones raised before the loop (`MRS-STATUS-009`); the
    # per-home ones join it, in order, once the rows are final.
    home_findings: list[tuple[str, Finding]] = []

    rows: list[dict[str, object]] = []
    for slug, home in fleet:
        if home is None:
            # Story 51.12 (CAP-259): dispatch-only station -- the spec's own
            # "a home with no run yet" row shape (`has_run=False`, every
            # other field a placeholder); the overlay below is its content.
            facts = status_core.FleetHomeFacts(slug=slug, branch=f"loop/{slug}")
        else:
            facts = _gather_home_facts(
                fs=fs,
                harness=harness,
                process=process,
                clock=clock,
                home=home,
                slug=slug,
                branch=f"loop/{slug}",
                latest_run_dir=_latest_run_dir,
                resolve_harness_run_id=_resolve_harness_run_id_for_resume,
            )
        facts = _merge_dispatch_overlay(
            fs=fs,
            process=process,
            clock=clock,
            vcs=vcs,
            repo_root=git_repo_root,
            slug=slug,
            facts=facts,
        )
        escalation = missing_spec_escalations.get(slug)
        if escalation is None:
            escalation = missing_spec_escalations.get(dispatch_fleet.normalize_station_slug(slug))
        if escalation is not None:
            facts = replace(
                facts,
                missing_spec_escalation_story=escalation.story,
                missing_spec_escalation_glob=escalation.expected_spec_glob,
            )
        fin_esc = finalize_escalations.get(slug)
        if fin_esc is None:
            fin_esc = finalize_escalations.get(dispatch_fleet.normalize_station_slug(slug))
        if fin_esc is not None:
            facts = replace(
                facts,
                finalize_escalation_story=fin_esc.story,
                finalize_escalation_worktree=fin_esc.worktree_path,
            )
        if unpushed_by_ref:
            matched = unpushed_by_ref.get(facts.branch)
            if matched is not None:
                facts = replace(facts, unpushed_work=matched)
        stranded = status_core.derive_dispatch_stranded_work(facts, unpushed_by_ref=unpushed_by_ref)
        if stranded is not None:
            facts = replace(facts, dispatch_stranded_work=stranded)
        from ..core.dispatch_stale import stale_dispatch_run, stale_dispatch_run_payload
        from .dispatch import gather_dispatch_journal_facts, iter_dispatch_run_dirs

        stale_payloads: list[dict[str, object]] = []
        for run_dir in reversed(iter_dispatch_run_dirs(git_repo_root, slug)):
            journal = gather_dispatch_journal_facts(fs, run_dir, run_dir.name)
            stale = stale_dispatch_run(fs=fs, journal=journal, run_id=run_dir.name, slug=slug)
            if stale is not None:
                stale_payloads.append(stale_dispatch_run_payload(stale))
        if stale_payloads:
            facts = replace(facts, dispatch_stale_runs=tuple(stale_payloads))
        matched_unpushed_refs |= status_core.unpushed_refs_matched_to_row(facts, unpushed_by_ref)
        # Story 56.1 (CAP-266): a refused landing whose story is on `main`
        # carries that git fact beside its unchanged findings -- never
        # deleted, never a gate.
        if _landing_superseded(facts, slug=slug, main=main, vcs=vcs, repo_root=git_repo_root):
            facts = replace(facts, dispatch_landing_superseded=True)

        # Story 4.14 (FR-176): the failed-story patch safety net -- a
        # session-timeout-killed story's preserved diff, glob'd off this
        # home's own `.bmad-loop/runs/*/failed/*/changes.patch`. Already
        # filtered to real FILES by `_gather_failed_patches` itself, so a
        # non-empty tuple genuinely means "there is something to report"
        # and this gate never opens for a directory named `changes.patch`.
        patch_paths = _gather_failed_patches(home) if home is not None else ()
        if patch_paths:
            main_subjects = main.read(vcs, git_repo_root)
            if main_subjects is None and main_read_error is None:
                # `_MRS_STATUS_011`'s cause 1: an unreadable `main`.
                # Recorded here, REPORTED once after the whole sweep --
                # see the emission site below the per-home loop. The
                # read itself is still attempted at most once.
                main_read_error = main.error

            merged_keys: frozenset[str] = frozenset()
            conforming_subjects = 0
            keys_available = main_subjects is not None
            withheld_codes: tuple[str, ...] = ()
            if main_subjects is not None:
                merged_keys, keys_findings, conforming_subjects = _merged_keys_for_slug(slug, main_subjects)
                # `_MRS_STATUS_011`'s cause 2 (review finding, 2026-08-10,
                # Blind Hunter): a malformed project-policy file for `slug`
                # -- entirely unrelated to this durability check -- used to
                # inject `_merged_keys_for_slug`'s raw `PolicyIOError`
                # finding (`MRS-POLICY-004`, `Verdict.ERROR`) straight into
                # this DEFAULT `marshal status` sweep, changing its exit
                # code over a patch this story's own Boundaries say must be
                # WARN-tier at worst ("never blocks or changes marshal
                # status's exit code"). `_reconcile_ledger` (an explicit
                # `--project` diagnostic view) still surfaces such findings
                # verbatim; here, an ERROR-severity result instead degrades
                # THIS slug's own patches to `done: null` (unknown),
                # reported once at this module's own established
                # `_MRS_STATUS_011` WARN tier -- never fabricated as landed
                # OR unlanded. This arm is PER-SLUG, so unlike the
                # unreadable-`main` arm above it can fire once per affected
                # home, and its message is scoped to this project's own
                # patches, never to the whole sweep's.
                # The guard tests the finding's own VERDICT class, not its
                # severity (review finding, 2026-08-10, pass 3). The
                # Boundary being defended is about this command's EXIT
                # CODE, which `core/verdict.py`'s own `_CLASSIFY_TABLE`
                # decides -- severity is merely correlated with it today
                # (every `Verdict.UNEVALUABLE` policy code happens to be
                # constructed at `Severity.ERROR`). Testing `classify`
                # directly means a future policy code registered as
                # UNEVALUABLE-but-WARN cannot silently slip through and
                # change `marshal status`'s exit code.
                blocking = [
                    f
                    for f in keys_findings
                    if classify(f.code) is not Verdict.CLEAN and classify(f.code) is not Verdict.WARN
                ]
                if blocking:
                    keys_available = False
                    # The withheld codes are carried to the `MRS-STATUS-011`
                    # message below rather than dropped (review finding,
                    # 2026-08-10, pass 4). Withholding the finding keeps the
                    # exit code honest, but withholding its NAME too left
                    # the operator of the default view unable to tell WHICH
                    # policy problem degraded the home -- the real
                    # diagnostic was invisible in the only view most sweeps
                    # ever run.
                    withheld_codes = tuple(dict.fromkeys(f.code for f in blocking))
                    # Any NON-blocking policy finding is still reported
                    # verbatim -- only the exit-code-changing ones are
                    # withheld (review finding, 2026-08-10, pass 3: the
                    # branch used to discard `keys_findings` wholesale, so
                    # an unrelated WARN accompanying an ERROR vanished).
                    home_findings.extend((slug, f) for f in keys_findings if f not in blocking)
                else:
                    home_findings.extend((slug, f) for f in keys_findings)

            # Story 82.8 (DW-FU-4-14-10): a history that was read, is
            # non-empty, and has no subject conforming to any merge-subject
            # pattern cannot show what landed -- every patch of this home
            # then reads `done: null` and ONE `MRS-STATUS-014` carrying the
            # counts replaces the per-patch `MRS-STATUS-010`s. Only when the
            # comparison itself is available: a withheld policy already
            # degraded this home through `MRS-STATUS-011`, and its template
            # is not one the count may be taken against. An EMPTY history
            # examined nothing and keeps its `done: false` reading.
            history_shows_nothing = keys_available and bool(main_subjects) and conforming_subjects == 0
            if history_shows_nothing:
                keys_available = False

            failed_patches: list[dict[str, object]] = []
            for patch, size_bytes in patch_paths:
                # `core/status.py`'s OWN best-effort renderer, never a
                # fourth inline copy of the same try/except (review
                # finding, 2026-08-10, pass 3 -- the same "one owner" class
                # as pass 1's `_merged_keys_for_slug` finding). `cli` may
                # import `core`; it is only the reverse direction AD-3/AD-4
                # forbid, which is why that helper's own docstring explains
                # it cannot import `cli/loop_run.py`'s twin.
                story_key = status_core._render_story_key_best_effort(patch.parent.name)
                done: bool | None = story_key in merged_keys if keys_available else None
                # `confidence` is `core/status.py`'s OWN already-established
                # vocabulary for this EXACT evidence source, never a third
                # one: a POSITIVE `merged_story_keys` match is the stronger
                # direction (`CONFIDENCE_CONFIRMED`); an absence of a match,
                # and an unavailable comparison, both prove nothing
                # (`CONFIDENCE_UNCONFIRMED`). `CONFIDENCE_CONFIRMED` is this
                # vocabulary's own name for the stronger direction and is
                # reused verbatim rather than qualified with a third value
                # -- but it is NOT unqualified proof, and this module must
                # not read it as such: the positive direction is
                # cross-project blind (an open `core/promotion.py` deferral,
                # verified live), so a `done: true` here can in principle be
                # another station's merge. See `_merged_keys_for_slug`'s own
                # docstring above for the measurement.

                confidence = status_core.CONFIDENCE_CONFIRMED if done is True else status_core.CONFIDENCE_UNCONFIRMED
                failed_patches.append(
                    {
                        "story_key": story_key,
                        "run_id": patch.parent.parent.parent.name,
                        "path": str(patch),
                        "size_bytes": size_bytes,
                        "done": done,
                        "confidence": confidence,
                    }
                )
            facts = replace(facts, failed_patches=tuple(failed_patches))

            # `_MRS_STATUS_011`'s cause 2, reported HERE -- after this
            # home's own entries exist, so the WARN can NAME the patches it
            # degraded. The intent contract's Always bullet requires that a
            # patch "whose landed-status could not be determined" raise
            # "exactly one WARN naming it"; a WARN that named nothing left
            # an operator with a count and no story keys (review finding,
            # 2026-08-10, pass 3). PER-SLUG, so unlike the
            # unreadable-`main` arm it can fire once per affected home, and
            # it is scoped to this project's own patches, never the sweep's.
            if withheld_codes:
                # The message states WHAT HAPPENED, never a specific cause
                # it has not established (review finding, 2026-08-10, pass
                # 4). The earlier wording -- "cannot resolve this project's
                # own merge-subject policy" -- is false for most of the
                # codes that reach this branch: `MRS-POLICY-001` (an
                # unrecognized key) is `Verdict.UNEVALUABLE` and so blocks,
                # yet `compose` still returns a perfectly good
                # `merge_subject_template`. Degrading anyway is the
                # deliberate conservative choice (this read cannot tell a
                # template that came from the project's own file from one
                # that fell back to the default), but asserting the wrong
                # reason for it is not. Naming the withheld codes is what
                # makes the suppressed diagnostic findable at all.
                home_findings.append(
                    (
                        slug,
                        Finding(
                            code=_MRS_STATUS_011,
                            severity=Severity.WARN,
                            message=(
                                f"{slug}: this project's own merge-subject "
                                "policy did not resolve cleanly "
                                f"({', '.join(withheld_codes)}, withheld here so "
                                "a policy problem cannot change this command's "
                                "exit code -- `marshal status --project "
                                f"{slug} --reconcile-ledger` surfaces the "
                                "finding itself, once that project has a "
                                "readable tracked ledger), so its failed-story "
                                "patches cannot be "
                                "classified against a trusted template: "
                                f"{_name_patches([(slug, e) for e in failed_patches])} "
                                "report done: null (landed-status unknown)"
                            ),
                            path=slug,
                        ),
                    ),
                )
            # Story 82.8 (DW-FU-4-14-10): the one per-home finding that
            # replaces this home's per-patch `MRS-STATUS-010`s (their
            # `done` is `None` above, so none fires) when its history was
            # read but shows nothing. `examined` is the concatenated read's
            # length -- the same figure `marshal deploy promote` reports as
            # `subjects_examined` -- and `matched` the raw conforming count.
            if history_shows_nothing:
                home_findings.append(
                    (
                        slug,
                        Finding(
                            code=_MRS_STATUS_014,
                            severity=Severity.WARN,
                            message=(
                                f"{slug}: the commit history read from {ORIGIN_MAIN!r} and "
                                f"{_MERGE_BASE_BRANCH!r} cannot show what landed -- examined "
                                f"{len(main_subjects or ())}, matched {conforming_subjects} against any "
                                "merge-subject pattern (a shallow or grafted clone, a history "
                                "that predates the merge-subject convention, or a project with no "
                                "merge on it yet), so this project's "
                                "failed-story patches cannot be classified: "
                                f"{_name_patches([(slug, e) for e in failed_patches])} "
                                "report done: null (landed-status unknown)"
                            ),
                            path=slug,
                        ),
                    )
                )
            if main_read_error is not None:
                main_unavailable.extend((slug, entry) for entry in failed_patches)

        # Story 87.9: this home's preserve debt (failed patches are final by here).
        if preserve_unobserved:
            facts = replace(facts, preserve_debt=status_core.preserve_debt_could_not_observe())
        elif preserve_observation is not None:
            debt = status_core.derive_preserve_debt(
                slug=slug,
                local_only_tags=[(t.refname, t.project_slug) for t in preserve_observation.local_only_tags],
                unpromoted_scratch=preserve_observation.unpromoted_scratch,
                run_ids=_home_run_ids(home),
                tagged_stories=[(t.project_slug, t.story_key) for t in preserve_observation.tags],
                failed_patches=facts.failed_patches,
            )
            if debt is not None:
                claimed_debt_tags.update(_debt_list(debt, "local_only_tags"))
                claimed_debt_scratch.update(_debt_list(debt, "unpromoted_scratch_refs"))
                home_findings.extend((slug, f) for f in _preserve_debt_findings(slug, debt))
            facts = replace(facts, preserve_debt=debt)

        row, finding = status_core.build_fleet_row(facts)
        rows.append(row)
        if finding is not None:
            home_findings.append((slug, finding))
        # Story 5.5's own Always bullet: a home with unpushed work is
        # NEVER reported clean -- gated on the RESULTING row (never on
        # `matched` directly), since `build_fleet_row` itself hardcodes
        # `unpushed_work: None` for a degraded (`journal_unreadable`/
        # `has_run=False`) row, mirroring every other fact-derived field's
        # identical precedent (`budget_consumed`, `escalation_reason`).
        if row.get("unpushed_work") is not None:
            unpushed = row["unpushed_work"]
            home_findings.append(
                (
                    slug,
                    Finding(
                        code=_MRS_STATUS_008,
                        severity=Severity.WARN,
                        message=(
                            f"{slug}: branch {facts.branch!r} carries "
                            f"{unpushed.get('files')} file(s) not on origin "
                            f"({unpushed.get('stat')}) -- {unpushed.get('remedy')}"
                        ),
                        path=facts.branch,
                    ),
                )
            )
        # Story 4.14's own Always bullet: ONE `MRS-STATUS-010` WARN per
        # failed-story patch this row's own `failed_patches` reports as
        # `done is False` (no confirming durable merge, or a story-dir name
        # that does not even parse as a story key) -- mirrors the
        # `unpushed_work` block immediately above. `done is None` (the
        # landed comparison could not be made at all) never fires this
        # per-patch WARN; that case is already named by `_MRS_STATUS_011`
        # above, once per sweep or once per affected slug depending on which
        # of its two causes fired -- or, when the history was read but shows
        # nothing (Story 82.8), by the one per-home `_MRS_STATUS_014`.
        #
        # The message states the UNCONFIRMED direction and WHY, never "has
        # not landed" as an established fact (review finding, 2026-08-10,
        # pass 2 -- the finding that reverted this story's first
        # implementation): Story 20.10 widened the classifier via
        # ``pyforge.core.landing_evidence``, but a GitHub squash-merge's
        # free-form prose subject remains unreadable, and a story-dir name
        # that does not parse as a story key can never match at all. It
        # also names `run_id` alongside the story key -- repeated failed
        # attempts at ONE story across runs are otherwise distinguishable
        # only by a long absolute path (live: `pyforge-steward` carries
        # three run dirs).
        for entry in row.get("failed_patches") or ():
            if entry.get("done") is False:
                # Story 86.4 (DW-FU-4-14-8): a patch for the story this row is
                # actively re-driving is expected -- skip the per-patch WARN,
                # keep the patch listed on the row.
                patch_key = entry.get("story_key")
                current = row.get("current_story")
                if patch_key is not None and current is not None and str(patch_key) == str(current):
                    continue
                home_findings.append(
                    (
                        slug,
                        Finding(
                            code=_MRS_STATUS_010,
                            severity=Severity.WARN,
                            message=(
                                f"{slug}: failed-story patch for story "
                                f"{_one_line(entry.get('story_key'))} (run "
                                f"{_one_line(entry.get('run_id'))}) at "
                                f"{_one_line(entry.get('path'))} "
                                f"({entry.get('size_bytes')} bytes) has no "
                                "confirming durable merge on "
                                f"{_MERGE_BASE_BRANCH!r} -- UNCONFIRMED, not "
                                "proof it never landed: the merge-subject "
                                "classifier still cannot read GitHub squash-merge "
                                "prose, and a story-dir name that does not "
                                "parse as a story key can never match at all, "
                                "so verify before recovering or discarding "
                                "this patch"
                            ),
                            path=str(entry.get("path")),
                        ),
                    ),
                )

    # Story 5.3 (FR-38): escalated rows sort first, stable otherwise --
    # ALWAYS applied to the fleet summary (never gated on --escalations,
    # which only additionally FILTERS the same already-sorted list).
    rows = status_core.sort_fleet_rows(rows)
    escalations_only = bool(getattr(args, "escalations", False))
    if escalations_only:
        rows = [row for row in rows if row.get("state") == "paused-on-escalation"]

    # Story 82.8 (DW-FU-4-14-12): findings follow the rows. Under
    # `--escalations` an operator asking "what needs me right now?" gets the
    # sweep-wide findings and the findings of the homes still listed -- never
    # an empty table beside alarms naming homes it filtered out. Without the
    # flag every home is kept, so the output is exactly what the loop raised.
    kept_slugs = {str(row["slug"]) for row in rows}
    # Story 87.9: what no row accounts for is reported fleet-wide, never dropped -- but only when
    # the sweep covered every row (`--project` leaves other stations' refs unmatched by design).
    if args.project is None:
        unmatched = status_core.unmatched_unpushed_refs(unpushed_by_ref, matched_unpushed_refs)
        if unmatched:
            data["unmatched_unpushed_refs"] = unmatched
            names = [str(entry["ref"]) for entry in unmatched]
            findings.append(
                Finding(
                    code=_MRS_STATUS_015,
                    severity=Severity.WARN,
                    message=(
                        f"{len(unmatched)} unpushed branch(es) match no home row: {_name_refs(names)} "
                        "-- push or preserve each before its worktree or branch is removed"
                    ),
                )
            )
        if preserve_observation is not None:
            stray_tags = [t.refname for t in preserve_observation.local_only_tags if t.refname not in claimed_debt_tags]
            stray_scratch = [ref for ref in preserve_observation.unpromoted_scratch if ref not in claimed_debt_scratch]
            if stray_tags or stray_scratch:
                stray = {"local_only_tags": stray_tags, "unpromoted_scratch_refs": stray_scratch}
                data["preserve_debt_unattributed"] = stray
                findings.extend(_preserve_debt_findings(None, stray))
    findings.extend(finding for slug, finding in home_findings if not escalations_only or slug in kept_slugs)
    unavailable = [(slug, entry) for slug, entry in main_unavailable if not escalations_only or slug in kept_slugs]

    # Story 4.14: `_MRS_STATUS_011`'s cause 1 (an unreadable `main`), the
    # ONE WARN for the WHOLE sweep its own I/O matrix row specifies (Story
    # 82.8: it names the patches of the homes this view lists, and is omitted
    # when `--escalations` left none) --
    # emitted here, after every home has been scanned, so it can NAME every
    # patch it degraded to `done: null` rather than leaving an operator with
    # a bare count (the intent contract's Always bullet: a patch whose
    # landed-status "could not be determined" raises "exactly one WARN
    # naming it"). The git read itself was still attempted at most once,
    # lazily, on the first home found to carry a reportable patch.
    if main_read_error is not None and unavailable:
        findings.append(
            Finding(
                code=_MRS_STATUS_011,
                severity=Severity.WARN,
                message=(
                    f"cannot read {_MERGE_BASE_BRANCH!r}'s commit history to "
                    "classify failed-story patches: "
                    # `_one_line` HERE too, not only on the story key and
                    # path (review finding, 2026-08-10, pass 5). This
                    # interpolates git's own stderr, which is routinely
                    # MULTI-LINE -- a missing local `main` yields three
                    # lines ("fatal: ambiguous argument 'main'...", "Use
                    # '--' to separate paths...", "'git <command> ...'").
                    # `_render_text_status`'s findings block prints one
                    # finding per line without escaping, so the unsanitized
                    # form split ONE WARN across three output lines, two of
                    # them starting with git-controlled text and no
                    # `MRS-...` prefix. Pass 4 closed this class for
                    # `MRS-STATUS-010`'s operands and left the arm whose
                    # trigger is the ordinary, non-adversarial one open.
                    f"{_one_line(main_read_error)} -- "
                    f"{_name_patches(unavailable)} found this sweep "
                    "report done: null (landed-status unknown)"
                ),
            )
        )

    data["homes"] = rows
    # Marshal Story 139.18 (CAP-60, CAP-312): each station's tickets through the status table, a `done` one landed only
    # with its merge -- from the same landing history the failed-patch fold reads, at most once per sweep.
    boards, board_findings = gather_ticket_boards(
        git_repo_root, args.project, subjects=lambda: main.read(vcs, git_repo_root)
    )
    if boards:
        data["tickets"] = boards
    findings.extend(board_findings)
    # Story 46.5 (CAP-193): the per-harness savings rollup -- scoped-project
    # views only (whole-fleet `--project`-less status does not compute a
    # cross-project rollup; each project's dispatch-runs are scoped to that
    # project alone).
    if args.project is not None:
        data["savings_rollup_by_harness"] = layer_savings_sources.read_rollup_by_harness(
            git_repo_root, project_slug=args.project
        )
    return _emit(args, data, findings)


# =============================================================================
# Story 5.2: per-run detail (``marshal status --run <run_id> --project
# <slug>``, FR-37/NFR-12) -- switches this SAME command from the fleet
# summary above to a single-run drill-down. ``run_status`` has already
# confirmed ``args.project`` is present before ever calling this.
# =============================================================================


def _run_detail(
    args: argparse.Namespace,
    *,
    run_id: str,
    vcs: VcsPort,
    fs: FsPort,
    harness: HarnessPort,
) -> int:
    """One run's full detail view (Story 5.2): the FULL story sequence
    (``RunStatusSnapshot.tasks``, in ``state.json``'s own order), each
    story's own gate verdict (``cli/deploy.py::_gather_gate_verdicts``,
    reused verbatim -- the SAME helper ``run_batch_pr`` already calls).
    That verdict is project-scoped: every Tier-3 run of this slug, not the
    one run this view is showing. The text line says ``gate_verdict=`` and
    the JSON field is ``gate_verdict``; both are that project-scoped value.
    escalation/deferral state (``RunStatusSnapshot``'s own already-shipped
    fields), per-story consumption (``_gather_run_journal_facts``'s own
    Story 5.2 ``budget_by_story`` field, off the SAME fold Story 5.1's own
    ``budget_consumed`` already reads -- never a second fold), and open
    ``intent``-phase journal entries (the SAME fold's own
    ``FoldResult.open_intents``, rendered to plain dicts). ``core/
    status.py::build_run_detail`` (AD-4) does the actual assembly; this
    function only gathers already-shaped facts via ``VcsPort``/``FsPort``/
    ``HarnessPort``, mirroring ``run_status``'s own fleet-summary gather."""
    # Local imports -- `cli/init.py` imports `from . import deploy`, and
    # `cli/retire.py`'s own `run_retire` documents the identical `cli.deploy`/
    # `cli.init` load-order-cycle rationale for why `cli/loop_run.py`/`cli/deploy.py` are
    # never imported at module level from a sibling module; mirrored here
    # for the same reason `run_status`'s own local import already is.
    from .deploy import _gather_gate_verdicts
    from .loop_run import _resolve_harness_run_id_for_resume

    slug = args.project
    findings: list[Finding] = []

    try:
        git_repo_root = vcs.repo_common_root(Path.cwd())
    except VcsCommandError as exc:
        # Code review (2026-08-07, Edge Case Hunter): a `VcsCommandError`
        # here means the repo root could not even be RESOLVED -- the
        # filesystem was never consulted, so whether the run exists is
        # genuinely UNKNOWN, not confirmed absent. The original version
        # still built a `found=False` row (via `RunDetailFacts`), which
        # fabricated a second `MRS-STATUS-004` "no run directory found"
        # finding whose own message explicitly (and, in this branch,
        # falsely) claims "reported, never fabricated." Mirrors
        # `run_status`'s own identical `VcsCommandError` handling for the
        # fleet-summary path, which reports the ONE finding and stops --
        # never synthesizes a second, unverified claim.
        findings.append(
            Finding(
                code=_MRS_STATUS_002,
                severity=Severity.WARN,
                message=f"cannot resolve the repo root: {exc}",
            )
        )
        return _emit(
            args,
            {"project": slug, "run": run_id},
            findings,
            _render_text_run_detail,
        )

    run_dir = git_repo_root / "_bmad-output" / "projects" / slug / "implementation-artifacts" / "runs" / run_id
    project_dir = run_dir.parents[2]
    if not fs.is_dir(run_dir):
        row, not_found_finding = status_core.build_run_detail(
            status_core.RunDetailFacts(
                project=slug,
                run_id=run_id,
                found=False,
                project_missing=not fs.is_dir(project_dir),
            )
        )
        if not_found_finding is not None:
            findings.append(not_found_finding)
        return _emit(args, row, findings, _render_text_run_detail)

    journal_facts = _gather_run_journal_facts(fs, run_dir, run_id)
    gate_verdicts = _gather_gate_verdicts(fs, git_repo_root, slug)

    # The loop home currently attached for `slug`, if any -- needed to read
    # bmad-loop's own live `state.json` (`HarnessPort.run_status_snapshot`).
    # A read failure here is never fatal to the whole detail view: the
    # journal-sourced fields (gate verdicts, consumption, open intents)
    # stay populated regardless (mirrors `run_status`'s own "one bad
    # enumeration never aborts the report" posture).
    try:
        worktrees = vcs.list_worktrees(git_repo_root)
    except VcsCommandError:
        worktrees = ()

    home: Path | None = None
    for entry in worktrees:
        if entry.branch == f"loop/{slug}":
            home = entry.path
            break

    # Code review (2026-08-07, Blind Hunter, the single most severe finding
    # against this story): `journal_facts.harness_run_id` is already
    # captured off the SAME fold `_gather_run_journal_facts` just
    # performed above -- calling `_resolve_harness_run_id_for_resume` here
    # would independently re-read+re-fold the identical `journal.jsonl`,
    # exactly the double-fold this module's own docstrings already claim
    # (elsewhere, correctly) is avoided. Falls back to the resolver only
    # if the journal's own entry never recorded one.
    snapshot = None
    if home is not None:
        harness_run_id = journal_facts.harness_run_id or _resolve_harness_run_id_for_resume(fs, run_dir, run_id)
        if harness_run_id:
            snapshot = harness.run_status_snapshot(home, harness_run_id)

    facts = status_core.RunDetailFacts(
        project=slug,
        run_id=run_id,
        found=True,
        state_readable=snapshot is not None,
        finished=snapshot.finished if snapshot is not None else False,
        paused_stage=snapshot.paused_stage if snapshot is not None else None,
        paused_story_key=(snapshot.paused_story_key if snapshot is not None else None),
        paused_reason=snapshot.paused_reason if snapshot is not None else None,
        escalated_spec_file=(snapshot.escalated_spec_file if snapshot is not None else None),
        escalated_task_phase=(snapshot.escalated_task_phase if snapshot is not None else None),
        tasks=snapshot.tasks if snapshot is not None else (),
        deferred=snapshot.deferred if snapshot is not None else (),
        gate_verdicts=gate_verdicts,
        budget_by_story=journal_facts.budget_by_story,
        savings_by_story=journal_facts.savings_by_story,
        budget_by_story_usd=journal_facts.budget_by_story_usd,
        savings_usd_by_story=journal_facts.savings_usd_by_story,
        open_intents=journal_facts.open_intents,
        # Story 25.5 (CAP-5): `None` when there is no snapshot (run state
        # unreadable) -- never fabricated as `{}`-clean.
        sweeps_refused=(snapshot.sweeps_refused if snapshot is not None else None),
    )
    row, finding = status_core.build_run_detail(facts)
    if finding is not None:
        findings.append(finding)
    return _emit(args, row, findings, _render_text_run_detail)


# =============================================================================
# Story 5.4: ledger-vs-git reconciliation (``marshal status --reconcile-
# ledger --project <slug>``, FR-39/FR-40) -- a THIRD switch on this SAME
# command, alongside the fleet summary and ``--run`` detail above.
# ``run_status`` has already confirmed ``args.project`` is present before
# ever calling this. Opt-in only: this REPORT (and its tracked-ledger YAML
# read, which AD-5 forbids the default views from performing at all) is
# never folded into the default view -- a YAML parse plus a `git log`-scale
# walk over `main`'s full history is a genuinely heavier read than either
# sibling switch, per the spec's own Design Notes.
#
# Story 4.14 correction: the GIT half of that read IS now folded into the
# default fleet sweep -- `run_status` performs the same
# `_read_landing_subjects` walk (`origin/main` best-effort plus local
# `main` required) to classify failed-story
# patches. It is still read at most ONCE per invocation and reused for
# every home, which is what keeps that cost bounded; the earlier "most
# homes carry no failed patches" rationale for making it lazy is
# measurably false (7 of 8 live homes carry at least one patch as of
# 2026-08-10), so laziness is only a degenerate-case optimization for a
# genuinely patch-free fleet, never the common path.
# =============================================================================


def _reconcile_ledger(
    args: argparse.Namespace,
    *,
    vcs: VcsPort,
    harness: HarnessPort,
) -> int:
    """Compares the story keys of the station's plans that read ``done``
    against git's own durably-merged story keys (Story 5.4; marshal Story
    139.18 moved it from the v6 ledger twin to the ticket tree): reads the
    plans through ``pyforge.core.ticket_tree.read_statuses`` and each status
    through the status table (``core/ticket_status.py``), gathers git's own
    durable-merge evidence via ``VcsPort.commit_subjects``/``core.promotion.
    merged_story_keys`` (Story 4.1's own already-shipped machinery, the SAME
    reuse ``cli/deploy.py``/``cli/retire.py``/``cli/land.py`` already
    establish), and delegates the actual comparison to ``core.status.
    reconcile_plans_vs_git`` (AD-4). Neither source is ever rewritten
    (AD-33) -- purely diagnostic; a plan is never marked. ``data_version=3``:
    the plans' report (``schemas/status.json`` v2), with the exit codes of
    the ledger's (``data_version=2``) unchanged. ``harness`` is no longer
    read; the signature is the one ``run_status`` calls."""
    del harness
    slug = args.project
    findings: list[Finding] = []
    root = repo_root()

    reads = _StationReads(root)
    tickets, read_findings = reads.of(slug)
    if tickets is None:
        findings.extend(read_findings)
        if not read_findings:
            findings.append(
                Finding(
                    code=_MRS_STATUS_005,
                    severity=Severity.WARN,
                    message=f"project {slug!r}: no ticket tree to read -- the checkout holds no initiative for it",
                )
            )
        data: dict[str, object] = {"project": slug, "discrepancies": []}
        return _emit(args, data, findings, _render_text_reconcile, data_version=3)

    # A ref that is no story key is skipped, never a crash -- mirrors every
    # other Epic 5 story's established convention (the spec's own I/O
    # matrix: "an entry with a malformed key"). A status the table lacks is
    # no `done` (its `MRS-STATUS-019` belongs to the board views).
    done_plan_keys = _done_keys(tickets)

    # Git's own durable-merge evidence is REQUIRED, not best-effort (the
    # "cannot honestly determine ANY story's durability this run" rationale
    # the retired `cli/deploy.py::_scan_promotions` gave for its own
    # `_MRS_DEPLOY_003`) -- a read failure here is a hard, run-wide finding,
    # never a silently-empty `merged_keys` (which would read as "nothing
    # merged yet" and report every `done` plan as a false positive).
    # Story 82.8: the read is `_read_landing_subjects` -- the SAME
    # `origin/main` + `main` history the fleet sweep and `deploy` read, so
    # this view never disagrees with them; only local `main` is required.
    main_subjects: tuple[str, ...] = ()
    git_error: VcsCommandError | None = None
    try:
        main_subjects = _read_landing_subjects(vcs, root)
    except VcsCommandError as exc:
        git_error = exc

    # `_merged_keys_for_slug` is the ONE policy-read-then-`merged_story_keys`
    # sequence (Story 4.14 review finding). This view surfaces every returned
    # finding at FACE VALUE (including an ERROR-severity `MRS-POLICY-004`),
    # and BEFORE the git failure is reported (review finding, 2026-08-10,
    # pass 2): on that path `main_subjects` is empty, so the returned
    # `merged_keys` is deliberately unused.
    merged_keys, keys_findings, _ = _merged_keys_for_slug(slug, main_subjects)
    findings.extend(keys_findings)

    if git_error is not None:
        findings.append(
            Finding(
                code=_MRS_STATUS_007,
                severity=Severity.ERROR,
                message=(
                    f"cannot read {_MERGE_BASE_BRANCH!r}'s commit history to determine story durability: {git_error}"
                ),
            )
        )
        data = {"project": slug, "discrepancies": []}
        return _emit(args, data, findings, _render_text_reconcile, data_version=3)

    # The loop's merge before the `{slug}` template names a key alone: it counts for a done plan no other station
    # holds, as on the board (`_bare_form_keys`), so the two views never disagree on what landed.
    merged_keys |= _bare_form_keys(slug, main_subjects, done_plan_keys - merged_keys, reads)
    discrepancies = status_core.reconcile_plans_vs_git(done_plan_keys, merged_keys)
    data = {"project": slug, "discrepancies": list(discrepancies)}
    return _emit(args, data, findings, _render_text_reconcile, data_version=3)


def _render_text_reconcile(data: Mapping[str, object], findings: tuple[Finding, ...]) -> str:
    """A pure projection of the SAME envelope ``data``/``findings`` the
    ``--format json`` path prints (AD-14/NFR-12), matching every other view
    this command's own ``_render_text*`` convention already establishes."""
    project = data.get("project")
    discrepancies = data.get("discrepancies") or []
    lines = [
        f"status --project {project!r} --reconcile-ledger",
        f"discrepancies: {len(discrepancies)}",
    ]
    for discrepancy in discrepancies:
        lines.append(
            f"  {discrepancy['story_key']} {discrepancy['kind']} [{discrepancy.get('confidence', 'unconfirmed')}]"
        )

    if findings:
        lines.append("findings:")
        for finding in findings:
            lines.append(f"  {finding.code} [{finding.severity.value}] {finding.message}")
    return "\n".join(lines)


def _render_text_status(data: Mapping[str, object], findings: tuple[Finding, ...]) -> str:
    """A pure projection of the SAME envelope ``data``/``findings`` the
    ``--format json`` path prints (AD-14), matching every other command's
    own ``_render_text*`` convention."""
    project = data.get("project") or "(whole fleet)"
    homes = data.get("homes") or []
    lines = [f"status: {project!r}", f"homes: {len(homes)}"]
    for home in homes:
        # Story 5.3 (FR-38): a `[ESCALATED]` prefix visually distinguishes a
        # paused-on-escalation row from every other state, and names its
        # own reason/artifact inline -- `--format json` output is
        # unaffected (same fields either way, NFR-12).
        escalated = home["state"] == "paused-on-escalation"
        if escalated:
            prefix = "[ESCALATED] "
        elif home["state"] == "unknown":
            prefix = "[UNKNOWN] "
        else:
            prefix = ""
        # Story 25.5 (CAP-5): the machine field keeps the bare token
        # `"awaiting-operator"`; the remedy suffix is the HUMAN projection
        # of that same field (`status_core.AWAITING_OPERATOR_REMEDY`, the
        # one spelling) -- a parked run is named, never "stalled"/"dead"/
        # "unsupervised"/"running".
        state_text = home["state"]
        if state_text == "awaiting-operator":
            remedy = home.get("awaiting_operator_remedy") or status_core.AWAITING_OPERATOR_REMEDY
            state_text = f"awaiting-operator ({remedy})"
        # Marshal Story 139.18: the text form shows a parked home as parked -- a pure projection of the SAME
        # `home_state` field the JSON row carries from Story 139.7, beside the run state, which it never replaces.
        if home.get("home_state") == status_core.HOME_STATE_PARKED:
            state_text = f"{state_text} [home {status_core.HOME_STATE_PARKED}]"
        # Story 28.4: Add savings display alongside budget consumption (CAP-7)
        savings_summary = _format_savings_summary(home.get("layer_savings", {}))
        savings_text = f" savings={savings_summary}" if savings_summary else ""
        budget_usd_text = _format_dollar_estimate(home.get("budget_consumed_usd"))

        line = f"  {prefix}{home['slug']} ({home['branch']}): {state_text} story={home['current_story']} "
        if home.get("dispatch_phase") is not None:
            line += f"dispatch_phase={home['dispatch_phase']} "
        line += (
            f"elapsed_seconds={home['elapsed_seconds']} "
            f"budget_consumed={home['budget_consumed']}{budget_usd_text}{savings_text}"
        )
        if escalated:
            line += f" reason={home.get('escalation_reason')!r} artifact={home.get('escalation_artifact')!r}"
            # Story 25.5 (CAP-5): the recovery pointer, appended only when
            # present -- a pure projection of the SAME
            # `escalation_preserve_ref` JSON field (NFR-12).
            if home.get("escalation_preserve_ref") is not None:
                line += f" preserve_ref={home.get('escalation_preserve_ref')}"
        # Story 25.5 (CAP-5): the parked stories the operator owes a
        # `bmad-loop confirm` for -- a pure projection of the SAME
        # `parked_stories` JSON field, rendered whenever non-empty (a park
        # never blocks siblings, so even a `running` row can carry them).
        parked = home.get("parked_stories") or ()
        if parked:
            line += f" parked={','.join(parked)}"
        # Story 5.5 (FR-62/AD-48): the SAME `unpushed_work` dict the
        # `--format json` payload carries -- a pure projection, never a
        # second/independently-derived summary (NFR-12).
        unpushed = home.get("unpushed_work")
        if unpushed is not None:
            # Code review (2026-08-07, Edge Case Hunter): the detector's
            # own `stat` text is sanitized to a single line before
            # interpolation -- an embedded newline would otherwise break
            # this renderer's own "one line per row" contract every other
            # text-format consumer of this output relies on.
            stat_text = str(unpushed.get("stat")).replace("\n", " ").strip()
            line += f" UNPUSHED files={unpushed.get('files')} ({stat_text})"
        # Story 87.9: the SAME `preserve_debt` dict the JSON payload carries.
        debt = home.get("preserve_debt")
        if isinstance(debt, Mapping):
            if debt.get("could_not_observe"):
                line += " PRESERVE_DEBT could-not-observe"
            else:
                line += (
                    f" PRESERVE_DEBT tags={len(debt.get('local_only_tags') or ())}"
                    f" scratch={len(debt.get('unpromoted_scratch_refs') or ())}"
                    f" patches={len(debt.get('patches_without_tag') or ())}"
                )
        # Story 4.14 (FR-176): the SAME `failed_patches` list the
        # `--format json` payload carries -- a pure projection (NFR-12).
        # Only a COUNT here, mirroring `unpushed`'s own single-line
        # convention -- each patch's own story key/path/size/run is already
        # named in its own `MRS-STATUS-010` finding line below when pending,
        # and in the JSON payload always.
        #
        # The `done` TRI-STATE is rendered in full, never collapsed to two
        # states (review finding, 2026-08-10, pass 2): counting only
        # `pending` made an all-`null` sweep -- one where `main` could not
        # be read at all, so nothing was classified -- render
        # `FAILED_PATCHES n=3 pending=0`, byte-identical to all-landed. That
        # fabricates unknown as clean, exactly what this module's own rule
        # for the sibling `unpushed_work` signal forbids ("never fabricated
        # as 'nothing to report'").
        failed = home.get("failed_patches") or ()
        if failed:
            pending = sum(1 for entry in failed if entry.get("done") is False)
            unknown = sum(1 for entry in failed if entry.get("done") is None)
            line += f" FAILED_PATCHES n={len(failed)} pending={pending} unknown={unknown}"
        # Story 28.15 (CAP-17): the SAME `dispatch_verification_scope_
        # advisories` list the `--format json` payload carries -- a pure
        # projection (NFR-12), mirroring `failed`/`unpushed`'s own
        # single-line-count convention. A `warn`-mode violation must be
        # visible here, not journal-only (AC4).
        scope_advisories = home.get("dispatch_verification_scope_advisories") or ()
        if scope_advisories:
            # Deduped (`dict.fromkeys`) so several violations sharing one code
            # render once, not repeated -- `n=` above stays the true total,
            # unaffected by the dedup. No isinstance guard needed here (unlike
            # `scripts/fleet_picture.py`'s equivalent line): each entry is
            # already filtered to a `dict` by `gather_dispatch_journal_facts`
            # before it ever reaches `DispatchJournalFacts.verification_scope_
            # advisories`.
            codes = ",".join(dict.fromkeys(entry.get("code", "?") for entry in scope_advisories))
            line += f" SCOPE_ADVISORY n={len(scope_advisories)} codes={codes}"
        # Story 92.1 (AC3): the SAME `dispatch_session_liveness_error` the JSON row carries -- the supervisor's
        # failed process-group read, judged on the identity-checked leader instead.
        liveness_error = home.get("dispatch_session_liveness_error")
        if liveness_error:
            line += f" LIVENESS_ERROR={' '.join(str(liveness_error).split())!r}"
        # Story 113.8 (CAP-300): the SAME `dispatch_readiness_challenge` view the JSON row carries -- the EGM
        # readiness review's report and whether it is red (`MRS-DISP-067`); absent, the line is unchanged.
        readiness = home.get("dispatch_readiness_challenge")
        if isinstance(readiness, Mapping):
            line += f" READINESS={challenge_core.readiness_text(readiness)!r}"
        # Story 92.1 (AC9): the SAME `dispatch_stale_runs` list the JSON row carries -- each run whose worktree
        # is gone, with its story and missing worktree, and the operator's quarantine remedy (one per station).
        stale_runs = home.get("dispatch_stale_runs") or ()
        if stale_runs:
            listed = ", ".join(
                f"{entry.get('run_id')} story={entry.get('story_key')} worktree={entry.get('worktree_path')}"
                for entry in stale_runs
            )
            line += f" STALE_RUNS n={len(stale_runs)} [{listed}] remedy: {stale_runs[0].get('remedy')}"
        lines.append(line)

    # Story 46.5 (CAP-193): the per-harness rollup -- its own line(s),
    # never folded into any per-home `savings_text` above (no cross-harness
    # summed total anywhere in this output).
    rollup = data.get("savings_rollup_by_harness")
    if isinstance(rollup, Mapping):
        rollup_text = _format_rollup_by_harness(rollup)
        if rollup_text:
            lines.append("savings rollup by harness:")
            lines.append(rollup_text)

    # Marshal Story 139.18: each station's board, a pure projection of the SAME `data.tickets` the JSON form carries.
    boards = data.get("tickets")
    if isinstance(boards, Mapping):
        for slug, board in boards.items():
            if isinstance(board, Mapping):
                lines.extend(ticket_board_lines(str(slug), board))

    if findings:
        lines.append("findings:")
        for finding in findings:
            lines.append(f"  {finding.code} [{finding.severity.value}] {finding.message}")
    return "\n".join(lines)


def _render_text_run_detail(data: Mapping[str, object], findings: tuple[Finding, ...]) -> str:
    """A pure projection of the SAME envelope ``data``/``findings`` the
    ``--format json`` path prints (Story 5.2, NFR-12) -- every field this
    prints has an identical machine-readable counterpart in ``data``, never
    a human-only fact. Handles both this command's own ``found: False``
    shape (``build_run_detail``'s "not found" row) and the precondition
    refusal's own bare ``{"project", "run"}`` shape (``run_status``'s own
    ``--run`` without ``--project`` gate, which never reaches
    ``build_run_detail`` at all) via ``Mapping.get``."""
    project = data.get("project")
    run_id = data.get("run") or data.get("run_id")
    lines = [f"status --project {project!r} --run {run_id!r}"]

    if data.get("found") is False:
        lines.append("found: false")
    elif "found" in data:
        lines.append(f"found: {data.get('found')}")
        lines.append(f"state_readable: {data.get('state_readable')}")
        lines.append(f"finished: {data.get('finished')}")
        lines.append(
            f"paused_stage={data.get('paused_stage')} "
            f"paused_story_key={data.get('paused_story_key')} "
            f"paused_reason={data.get('paused_reason')}"
        )
        lines.append(
            f"escalated_spec_file={data.get('escalated_spec_file')} "
            f"escalated_task_phase={data.get('escalated_task_phase')}"
        )

        # Story 25.5 (CAP-5): a pure projection of the SAME
        # `sweeps_refused` JSON field (NFR-12). Non-empty renders each
        # `trigger (reason)` plus the untouched-deferred-work hint
        # (mirroring bmad-loop's own status text); `{}` is the ordinary
        # none-refused answer; `None` (run state unreadable) prints
        # verbatim like the sibling nulled fields above -- never dressed
        # up as clean.
        sweeps = data.get("sweeps_refused")
        if sweeps:
            detail = ", ".join(f"{trigger} ({reason})" for trigger, reason in sweeps.items())
            lines.append(
                f"sweeps_refused: {detail} -- deferred work is untouched; run `bmad-loop sweep` with a clean worktree"
            )
        elif sweeps is not None:
            lines.append("sweeps_refused: (none)")
        else:
            lines.append("sweeps_refused: None")

        stories = data.get("stories") or []
        lines.append(f"stories: {len(stories)}")
        for story in stories:
            # Story 28.4: Add per-story savings display (CAP-7)
            story_savings_summary = _format_savings_summary(story.get("layer_savings", {}))
            story_savings_text = f" savings={story_savings_summary}" if story_savings_summary else ""
            story_budget_usd_text = _format_dollar_estimate(story.get("budget_consumed_usd"))

            line = (
                f"  {story['story_key']} phase={story['phase']} "
                f"commit_sha={story['commit_sha']} branch={story['branch']!r} "
                f"gate_verdict={story['gate_verdict']} (project-scoped) "
                f"budget_consumed={story['budget_consumed']}{story_budget_usd_text}{story_savings_text}"
            )
            # Story 25.5: the recovery pointer, appended only when set --
            # the fleet's standing non-destructive policy, now
            # upstream-native.
            if story.get("preserve_ref") is not None:
                line += f" preserve_ref={story.get('preserve_ref')}"
            lines.append(line)

        deferred = data.get("deferred") or []
        lines.append(f"deferred: {len(deferred)}")
        for deferred_story in deferred:
            line = (
                f"  {deferred_story['story_key']} "
                f"attempt={deferred_story['attempt']} "
                f"reason={deferred_story['reason']!r} "
                f"branch={deferred_story['branch']!r}"
            )
            if deferred_story.get("preserve_ref") is not None:
                line += f" preserve_ref={deferred_story.get('preserve_ref')}"
            lines.append(line)

        open_intents = data.get("open_intents") or []
        lines.append(f"open_intents: {len(open_intents)}")
        for intent in open_intents:
            lines.append(f"  {intent.get('kind')} id={intent.get('id')} payload={intent.get('payload')}")

    if findings:
        lines.append("findings:")
        for finding in findings:
            lines.append(f"  {finding.code} [{finding.severity.value}] {finding.message}")
    return "\n".join(lines)


def _emit(
    args: argparse.Namespace,
    data: dict[str, object],
    findings: list[Finding],
    render: Callable[[Mapping[str, object], tuple[Finding, ...]], str] = _render_text_status,
    *,
    data_version: int = 1,
) -> int:
    """The envelope-build-then-print tail every ``cli/*.py`` command shares
    (AD-14: one envelope shape per command). ``render`` defaults to
    ``_render_text_status``'s own fleet-summary projection; Story 5.2's
    ``_run_detail`` passes ``_render_text_run_detail`` instead -- the SAME
    "value-returning core, distinct text-render callable per data shape"
    convention ``cli/deploy.py``'s own ``_emit`` (``land-story`` vs.
    ``batch-pr``) already established. ``data_version`` defaults to ``1``
    (every payload shape this command shipped before Story 5.4); Story
    5.4's ``--reconcile-ledger`` view passes ``2`` -- a genuinely NEW
    payload shape (AD-39), never additive fields on an already-shipped
    one, which would leave the version unchanged instead."""
    verdict_value = compute_verdict(findings)
    envelope = build_envelope(
        command="status",
        verdict=verdict_value,
        data=data,
        data_version=data_version,
        findings=tuple(findings),
    )

    if args.format == "json":
        rendered = json.dumps(envelope.to_json_dict(), indent=2, sort_keys=True)
    else:
        rendered = render(envelope.data, envelope.findings)

    try:
        print(rendered, flush=True)
    except OSError:
        _suppress_downstream_pipe_close()

    return exit_code_for(envelope.verdict)
