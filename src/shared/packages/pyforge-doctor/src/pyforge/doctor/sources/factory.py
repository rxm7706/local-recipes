"""The BMAD-project-drift gather filter -- Doctor's verdict on the
``pyforge-marshal`` project docs' own currency (Story 6.8, FR-15, the tenth
and last of Epic 6's Charter §6 sweep).

**Why this module exists, and why it is HERE rather than in ``pyforge.marshal``.**

Charter §6, ratified 2026-07-28: *"the Doctor holds the verdict on the Marshal's
own conformance -- the one station that would otherwise grade itself."* Ported
from ``scripts/bmad_drift_check.py``: 13 check functions covering 18 distinct
finding kinds -- a tracked doc's missing/behind ``source_pin``, a misfiled
archive artifact or stray file, a stale spec status, a stale deferred-work
reconciliation stamp, a stale count or atlas-phase list, stale rule content, a
drifted sync baseline, an uncovered project file, a Tier-2/Tier-3 filing
misalignment, and Dream vocabulary/ownership drift.

**Single-``Source`` naming** (mirrors ``sources/ledger.py``, not
``sources/chain.py``/``sources/board.py``): ``bmad_drift_check.py`` is one
cohesive script/detector, unlike ``chain.py``'s three or ``board.py``'s three
originally-separate scripts, so this module registers exactly one new
``Source`` member (``BMAD_DRIFT``) and exports only ``gather`` -- no
per-check ``gather_<name>`` suffix (``__all__ = ("gather",)``).

**Severity -> status mapping (the one real design decision left open by the
spec).** The origin script's own three-value severity (``HARD``/``DRIFT``/
``INFO``) maps directly onto Doctor's three-value ``DoctorStatus``
(``FAIL``/``WARN``/``OK``): ``HARD`` (breaks the drift contract outright -- a
missing pin, a misfiled archive artifact, an uncovered file) -> ``FAIL``;
``DRIFT`` (the doc is stale but the contract still holds -- a stale spec
status, a stale rule, a drifted baseline) -> ``WARN``; ``INFO`` (non-gating
review-only findings -- a snapshot doc pinned behind the live skill, a stale
count worth a second look, the one-time bootstrap note that no baseline
exists yet) -> ``OK``. This mirrors
the origin script's OWN gating logic exactly: ``cmd_check`` only fails the
exit code on ``HARD``/``DRIFT`` findings, never on ``INFO`` ones -- so ``OK``
(Doctor's own "nothing here needs action" status) is the correct home for a
severity that never gated the origin script's own exit code either. The raw
severity string survives losslessly in ``evidence["severity"]`` for a
consumer that wants the original three-way distinction back; the origin's own
``target``/``fixable`` fields survive in ``evidence["subject"]``/
``evidence["fixable"]`` (``"subject"``, not ``"target"``, to avoid colliding
with this module's own ``target: Path`` repo-root parameter -- mirrors
``sources/chain.py``'s own ``evidence["subject"]`` convention for the same
concept).

**Per-check isolation, not per-file** (mirrors ``sources/chain.py``'s Design
Notes, structured in from the first draft here rather than converged on
through review passes): the origin script's ``run_checks()`` is already
decomposed into 13 independent functions, each taking only a repo root and
returning its own list with no shared mutable state -- the natural isolation
boundary is the check function itself. ``_gather`` runs each of the 13 by
NAME, looked up in this module's own globals AT CALL TIME rather than
captured into a closure at import time, so a test can
``monkeypatch.setattr(factory, "check_pins", ...)`` and have ``_gather`` pick
up the stub -- inside its own try/except, appending one
``bmad-drift-unevaluable`` WARN naming the failed check on any exception and
continuing. One check's malformed input never discards another's real
findings.

**Git access.** The origin script's ``git_head()``/``git_tracked()`` called
``subprocess.run(["git", ...])`` directly; both route through
``cli_bridge.run_git`` here (AD-5, the sole subprocess site). Both already
degrade to ``None``/``[]`` on any failure, matching the original's own broad
``except Exception``. ``check_tier_alignment`` is the one check whose
FINDINGS would go silently, confidently clean on a ``[]`` from a git failure
-- the same false-clean-on-cannot-evaluate class ``sources/chain.py``'s own
``_listdir``/``_tracked_files`` guard against -- so it degrades to a named
``bmad-drift-unevaluable`` WARN for that half instead when git is
unavailable, while its non-git docs/specs half still runs. ``check_baseline``
also reaches ``git_head()`` (via ``_fingerprint``), but never reads the LIVE
value it returns: ``FINGERPRINT_KEYS`` excludes ``"git_head"`` from the
comparison, and the finding message echoes the BASELINE FILE's own persisted
``git_head`` (a historical snapshot written by a prior ``--write-baseline``
run), never the live one. A live git failure there is therefore silently
harmless, matching the original's own behavior exactly -- verified by tracing
the original's own logic, not merely assumed.

**``docs/governance/guild-roster.json``, read as the original does, never
restated** (Part 1 of this story, merged in ``607007caa1``/PR #360):
``stations``/``guild_dreams``/``dream_statuses``/``dream_types`` are read
fresh, per call, from ``target / "docs" / "governance" / "guild-roster.json"``
inside ``check_dream_vocab``/``check_dream_owners`` -- never at module import
time, unlike the original's own module-level ``_ROSTER`` load, because a
library's ``target`` is a runtime parameter, unknown at import time. A
missing/malformed roster degrades to that one check's own
``bmad-drift-unevaluable`` WARN via the per-check isolation above, never a
crash.

**The independence rule, which is the entire point of this module:**

    This module reads the DURABLE ARTIFACTS -- tracked project docs, the sync
    baseline, ``git ls-files``, and the governance roster -- and never
    imports ``pyforge.marshal`` (or any other station package).

Mirrors ``sources/ledger.py``'s and ``sources/chain.py``'s own independence
rationale exactly: a drift verdict assembled from Marshal's own code would be
Marshal's self-report wearing Doctor's badge, and would fail in exactly the
case that matters -- when Marshal's own machinery is what broke.
``tests/unit/test_sources_factory_independence.py`` pins it.

**Degrades, never crashes** -- the house rule for every Doctor source.
``gather`` wraps ``_gather`` in ``sources.degrade_on_exception`` as an outer
safety net, on top of the per-check isolation described above: an exception
this module's own authors did not anticipate degrades to one WARN naming it,
rather than propagating.

**"Cannot evaluate" is never "clean"** -- the corollary, and the thing two
review passes were spent closing. Every stdlib primitive this module used to
answer "is this here?" or "what is in here?" (``Path.is_dir``/``is_file``,
``Path.glob``/``rglob``) swallows ``OSError`` and answers ``False``/nothing,
so an unreadable input is indistinguishable from an absent one -- and absent
reads as clean. All of them are replaced here by raising counterparts ported
from ``sources/chain.py``, which converged on the same trio through its own
review passes: ``_probe``/``_is_dir``/``_is_file`` for the existence gates,
``_listdir``/``_listdir_match`` for one directory, ``_walk`` for a recursive
one, and ``_read`` for a file's CONTENT -- the last of these being the origin
script's own blanket ``except OSError: return ""``, which survived two review
passes here because it hides in every check rather than at any one gate, and
which fabricated FALSE ``pin-missing`` HARD findings as readily as it hid real
ones. Each raise lands in ``_gather``'s per-check try/except and surfaces as
that ONE check's ``bmad-drift-unevaluable`` WARN -- except where the check
ITERATES over many files, where that boundary is too coarse: one unreadable
doc would take its readable siblings' real findings down with it, so the
seven looping checks read through ``_read_item``, which narrows the blast
radius to the one file and names it in the WARN. Likewise for GROUND TRUTH:
``_live_version`` and ``_max_single_phase`` raise when the live skill version
or the atlas phase registry cannot be read, rather than substituting the
origin CLI's own ``(0, 0, 0)``/``"N"`` placeholders -- those were safe only
because that CLI printed them in a report header an operator could see, and a
library ``gather()`` has no header. Each individual case is recorded, with
its reproduction, on the helper that closes it.

**Project dir absent is an honest WARN, not a confident empty-OK** (mirrors
``sources/chain.py``'s own "not a monorepo root" guard): the original
script's own ``main()`` treats a missing ``pyforge-marshal`` project as
"nothing to check" (a silent exit 0). A library ``gather()`` takes whatever
``target`` it is handed and cannot assume it names a real BMAD-project-hosting
repo, so a missing project tree degrades to a named WARN here instead --
claiming "every tracked doc is in sync" about a project that is not there
would be a clean bill of health for a question that was never actually asked.

**Not in this module's surface** (Boundaries: Never): ``do_fix()``/``--fix``
and ``--write-baseline`` are the origin script's own MUTATION paths -- Doctor
sources are read-only gathers, mirroring ``sources/chain.py``'s own
precedent for ``spec_surface_check.py``'s ``--write-baseline``.
"""

from __future__ import annotations

import contextvars
import fnmatch
import importlib.util
import json
import os
import re
import stat
import sys
import tomllib
from collections import Counter
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

import yaml

from ..cli_bridge import CliBridgeError, run_git
from ..models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Finding, Source
from ..skill_tree import SKILLS_ROOT
from . import degrade_on_exception, locate_checkout_script, store

__all__ = ("gather", "ground_truth")

Ver = tuple[int, int, int]

HARD, DRIFT, INFO = "HARD", "DRIFT", "INFO"


@dataclass(frozen=True)
class _GatherState:
    gt: dict
    live: Ver | None
    live_error: str | None


_gather_state: contextvars.ContextVar[_GatherState | None] = contextvars.ContextVar("_gather_state", default=None)


def _gather_ground_truth(target: Path) -> dict:
    st = _gather_state.get()
    if st is not None:
        return st.gt
    return _ground_truth(target)


def _gather_live_version(target: Path) -> Ver:
    st = _gather_state.get()
    if st is not None:
        if st.live_error is not None:
            raise ValueError(st.live_error)
        if st.live is not None:
            return st.live
    return _live_version(target)


def _ground_truth_for_gather(target: Path) -> _GatherState:
    gt: dict = {}
    for key, fn in (
        ("skill_version", lambda: _skill_version(target)),
        ("schema_version", lambda: _schema_version(target)),
        ("mcp_tools", lambda: _mcp_tool_count(target)),
        ("atlas_phases", lambda: _phase_count(target)),
        ("gotcha_max", lambda: _gotcha_max(target)),
        ("pixi_envs", lambda: _env_count(target)),
    ):
        try:
            gt[key] = fn()
        except OSError:
            gt[key] = None
    live: Ver | None = None
    live_error: str | None = None
    try:
        live = _live_version(target)
    except (ValueError, OSError) as exc:
        live_error = str(exc)
    return _GatherState(gt=gt, live=live, live_error=live_error)


_SEVERITY_TO_STATUS: dict[str, DoctorStatus] = {
    HARD: DoctorStatus.FAIL,
    DRIFT: DoctorStatus.WARN,
    INFO: DoctorStatus.OK,
}

#: The station whose factory documents this detector judges, deliberately one: never a per-project walk like
#: ``sources/chain.py``'s ``dream_chain``/``deferred_work``. The document set moved to marshal on 2026-07-28 and,
#: with the move to BMAD v7, into marshal's initiative folder (marshal Story 139.15).
_STATION = "marshal"

#: The four path constants (doctor Story 83.8): each comes from the store adapter, which wraps the core resolver, and
#: none is spelled here. ``PROJ_REL`` is the station's project folder, which keeps the sync baseline, the runbook and
#: the Tier-3 folder ``IMPL_REL`` (operator ruling 2026-12-07 (ae): Tier 3 stays where it is); ``PLAN_REL`` is the
#: station's initiative folder, which holds its living documents and its ticket tree.
IMPL_REL = store.tier3_folder(Path(), _STATION).as_posix()
PROJ_REL = PurePosixPath(IMPL_REL).parent.as_posix()
PLAN_REL = store.initiative_rel(_STATION)


def _proj(target: Path) -> Path:
    return store.tier3_folder(target, _STATION).parent


def _plan(target: Path) -> Path:
    return target / store.initiative_rel(_STATION)


def _impl(target: Path) -> Path:
    return store.tier3_folder(target, _STATION)


def _skill(target: Path) -> Path:
    return target / SKILLS_ROOT / "conda-forge-expert"


# Tracked pinned docs and their sync category, relative to the station's initiative folder (doctor Story 83.8: the
# conversion gave each document a name in the v7 layout; an architecture or readiness document sits in a folder of
# its name). Categories: ``living`` docs are re-grounded on each sync, ``plan`` docs record what was planned, and
# ``snapshot`` docs are dated gate output, regenerated, never pinned. "context" retired with Story 30.2 (2026-09-06).
TRACKED: list[tuple[str, str]] = [
    ("index.md", "living"),
    ("architecture-pyforge-marshal/architecture-pyforge-marshal.md", "living"),
    ("architecture-conda-forge-atlas/architecture-conda-forge-atlas.md", "living"),
    ("architecture-conda-forge-expert/architecture-conda-forge-expert.md", "living"),
    ("architecture-mcp-server/architecture-mcp-server.md", "living"),
    ("architecture-bmad-infra/architecture-bmad-infra.md", "living"),
    ("integration-architecture.md", "living"),
    ("development-guide.md", "living"),
    ("deployment-guide.md", "living"),
    ("source-tree-analysis.md", "living"),
    ("project-overview.md", "living"),
    ("project-parts.json", "living"),
    ("PRD.md", "plan"),
    ("epics-regenerable-factory.md", "plan"),
    ("implementation-readiness-report/implementation-readiness-report.md", "snapshot"),
    ("validation-report-PRD.md", "snapshot"),
]
TRACKED_CAT = dict(TRACKED)
TRACKED_REL = set(TRACKED_CAT)
CONFIG_FILES = {".bmad-config.toml", ".bmad-config.user.toml"}
IGNORE_PARTS = {"__pycache__"}

# Known-stale CONTENT patterns -- verbatim from the original's own
# STALE_RULE_PATTERNS.
STALE_RULE_PATTERNS: list[tuple[str, str]] = [
    (r"<recipe-name>-<version>", "stale branch-naming rule — CFE convention is add-recipe-<name> (auto-memory)"),
]

STRAY_SUFFIXES = {".patch", ".diff", ".bak", ".orig", ".tmp", ".rej"}


@dataclass(frozen=True)
class Tier3RunArtifactRule:
    """One declared shape (Story 43.1; doctor Story 83.8): a pattern over a path relative to the folder its table
    names (the station's Tier-3 folder, or an initiative folder), the class it gives, and the writer that writes or
    names the shape."""

    pattern: re.Pattern[str]
    classification: str
    writer: str


def _tier3_run_rule(pattern: str, classification: str, writer: str) -> Tier3RunArtifactRule:
    return Tier3RunArtifactRule(re.compile(pattern), classification, writer)


_MARSHAL_SRC_REL = "src/shared/packages/pyforge-marshal/src/pyforge/marshal"

#: Declared Tier-3 run-artifact shapes marshal (or its dispatched session) writes, one row
#: per shape: ``(pattern, classification, writer)``, each pattern relative to the station's
#: Tier-3 folder, which the store adapter names (doctor Story 83.8: the rules keep their home,
#: under ruling (ae) of 2026-12-07, and take it from the adapter). ``writer`` is the repo-relative
#: ``file::symbol`` (or skill file, or story spec) that writes -- or, for a session-written file, names --
#: the shape. ``classify()`` consults this list, first match wins; the meta-test in
#: ``tests/meta/`` keeps it aligned with marshal's own path builders (read as text/ast,
#: never imported). Six rows moved here from ``classify()`` unchanged, comments included
#: (Story 43.1): ``runs/``, ``dispatch-runs/``, ``fleet-drain-runs/``, epic context,
#: sprint feed and sweep verdicts. A row for a file inside another row's directory is
#: listed before that row.
TIER3_RUN_ARTIFACTS: tuple[Tier3RunArtifactRule, ...] = (
    # bmad-loop run records (journal.jsonl et al) — Tier-3, gitignored, written by
    # the engine per run. Never hand-edited and never pin-gated.
    _tier3_run_rule(
        r"^runs/[A-Za-z0-9._-]+/.*",
        "local:run-journal",
        f"{_MARSHAL_SRC_REL}/cli/init.py::_journal_abandonments",
    ),
    # A failed attempt's preserved uncommitted diff inside its dispatch run record,
    # `dispatch-runs/<run>/failed/<story>/changes.patch` (Story 43.1, review iteration 2):
    # the only copy of that attempt, so it is kept like the attempted-change patch below.
    # The dispatch supervisor writes it (`dispatch_supervisor/__main__.py`
    # `_journal_dispatch_preserve`) at the path `failed_patch_path` builds; the
    # look-alike `supervisor/intent_gap_preserve.py::_write_failed_patch` writes the loop
    # home's `.bmad-loop/runs/`, never Tier-3. Listed before the `dispatch-runs/` row,
    # which would otherwise claim it.
    _tier3_run_rule(
        r"^dispatch-runs/[A-Za-z0-9._-]+/failed/[A-Za-z0-9._-]+/changes\.patch",
        "local:failed-attempt",
        f"{_MARSHAL_SRC_REL}/core/dispatch_preserve.py::failed_patch_path",
    ),
    # Marshal single-story dispatch run records (session.log,
    # dispatch-supervisor.log, journal.jsonl) — Story 22.x's sibling to the
    # bmad-loop `runs/` shape above, at a different directory name
    # (`dispatch-runs/`) the existing rule doesn't match. Same Tier-3,
    # gitignored, engine-written, never hand-edited, never pin-gated shape.
    _tier3_run_rule(
        r"^dispatch-runs/[A-Za-z0-9._-]+/.*",
        "local:run-journal",
        f"{_MARSHAL_SRC_REL}/core/dispatch.py::dispatch_runs_dir",
    ),
    # Marshal `factory drain` campaign records (fleet-drain-supervisor.log,
    # journal.jsonl) — a third sibling of the `runs/`/`dispatch-runs/` shapes
    # above, at yet another directory name the existing rules don't match.
    # Same Tier-3, gitignored, engine-written, never hand-edited, never
    # pin-gated shape.
    _tier3_run_rule(
        r"^fleet-drain-runs/[A-Za-z0-9._-]+/.*",
        "local:run-journal",
        f"{_MARSHAL_SRC_REL}/core/dispatch_fleet.py::fleet_runs_dir",
    ),
    # The fleet-wide `factory drain` cycle lock beside those records (Story 43.1, review
    # iteration 3): `fleet_cycle_lock_path` names `fleet-drain-runs/campaign`, and
    # `FsPort.acquire_advisory_lock` (`adapters/fs_local.py`) locks its `.lock` sibling.
    # Exactly that one file at the directory's root; the row above needs a subdirectory.
    _tier3_run_rule(
        r"^fleet-drain-runs/campaign\.lock$",
        "local:run-journal",
        f"{_MARSHAL_SRC_REL}/core/dispatch_fleet.py::fleet_cycle_lock_path",
    ),
    # Tier-3 story context, gitignored.
    _tier3_run_rule(
        r"^epic-\d+-context\.md",
        "local:sprint-feed",
        f"{_MARSHAL_SRC_REL}/core/derived_context.py::epic_context_output_relpath",
    ),
    # Tier-3 sprint feed (gitignored, local-only) — the program console's
    # dashboard-gen reads it; no pin gating.
    _tier3_run_rule(
        r"^sprint-status(-[a-z0-9-]+)?\.yaml",
        "local:sprint-feed",
        # doctor Story 83.8: the landing no longer promotes a feed row (marshal Epic 139); the
        # adapter-smoke scaffold still writes the file, and the loop's init still reads it.
        f"{_MARSHAL_SRC_REL}/cli/adapters.py::_materialize_smoke_scaffold",
    ),
    # The sweep-verdicts shape (2026-09-05): the fifth instance of the spike-report
    # lesson. `scripts/worktree_sweep.py --format json` is the repeatable worktree-
    # hygiene tool (settled in the 2026-09-05 shutdown sweep; marshal-native home
    # `marshal retire`, tracked ledger DW-HYGIENE-2026-09-05-1); the operator saves
    # its per-worktree verdict table as a dated JSON record at marshal's
    # implementation-artifacts root (`worktree-verdicts-<date>.json`), and the first
    # such file fell through to UNKNOWN and tripped `uncovered`. Generalized over the
    # date so every later sweep's record stays covered. Tier-3, gitignored,
    # machine-written, never hand-edited, never pin-gated.
    _tier3_run_rule(
        r"^worktree-verdicts-\d{4}-\d{2}-\d{2}\.json",
        "local:sweep-verdicts",
        # The writer is the operator's redirect of `--format json` that the module
        # docstring prescribes; no code names the file.
        "scripts/worktree_sweep.py::__doc__",
    ),
    # --- added by Story 43.1 (2026-10-12): shapes a marshal dispatch worktree's Tier-3
    # store holds that fell through to UNKNOWN and tripped `uncovered` there, while CI's
    # fresh clone (no Tier-3 files) stayed green. Same Tier-3, gitignored,
    # machine-written, never hand-edited, never pin-gated shape as the rows above.
    # The recall-feedback cache a dispatch writes (Stories 47.1/47.2/93.1) ...
    _tier3_run_rule(
        r"^recall-feedback__[^/]+__[^/]+\.md",
        "local:recall-feedback",
        f"{_MARSHAL_SRC_REL}/core/recall_feedback.py::recall_feedback_output_relpath",
    ),
    # ... and its sibling marker proving the recall query already ran.
    _tier3_run_rule(
        r"^recall-feedback__[^/]+__[^/]+\.md\.query-ran",
        "local:recall-feedback",
        f"{_MARSHAL_SRC_REL}/adapters/harness_bmadloop.py::_recall_query_marker_path",
    ),
    # The previous-story continuity extract, beside the epic-context distill (written
    # only while the continuity layer is on).
    _tier3_run_rule(
        r"^epic-\d+-continuity\.md",
        "local:sprint-feed",
        f"{_MARSHAL_SRC_REL}/core/derived_context.py::continuity_output_relpath",
    ),
    # `marshal context advisory` run records (the session-close ritual).
    _tier3_run_rule(
        r"^session-advisories/[A-Za-z0-9._-]+/.*",
        "local:run-journal",
        f"{_MARSHAL_SRC_REL}/cli/context.py::_session_advisory_runs_dir",
    ),
    # `marshal gate evaluate` without `--run-id`: the gate record lands in a freshly minted
    # session namespace, `sessions/<id>/gate-records/<story>/gate-record.json`, the
    # run-less sibling of `runs/<run>/gate-records/` (Story 43.1, review iteration 2).
    _tier3_run_rule(
        r"^sessions/[A-Za-z0-9._-]+/.*",
        "local:run-journal",
        f"{_MARSHAL_SRC_REL}/cli/gate.py::_write_gate_record",
    ),
    # Stale dispatch runs the operator moves aside, as marshal's stale-run remedy names.
    _tier3_run_rule(
        r"^dispatch-runs-quarantine/(README[^/]*|[^/]+/.+)",
        "local:run-journal",
        f"{_MARSHAL_SRC_REL}/core/dispatch_stale.py::_dispatch_stale_quarantine_remedy",
    ),
    # The EGM challenger's run records, reports and audit summaries (marshal Story 113.1,
    # MARSHL-CAP-298): `implementation-artifacts/egm/<run>/` (journal.jsonl,
    # report.json, session.log), `egm/audit-<date>/`, `egm/drift/`. Tier-3, never tracked.
    _tier3_run_rule(
        r"^egm/.*",
        "local:run-journal",
        f"{_MARSHAL_SRC_REL}/cli/challenge.py::__doc__",
    ),
    # `marshal benchmark` default artifact paths.
    _tier3_run_rule(
        r"^token-economy-benchmark-(?!per-layer-)[A-Za-z0-9._-]+\.json",
        "local:benchmark",
        f"{_MARSHAL_SRC_REL}/cli/benchmark.py::default_artifact_path",
    ),
    _tier3_run_rule(
        r"^token-economy-benchmark-per-layer-[A-Za-z0-9._-]+\.json",
        "local:benchmark",
        f"{_MARSHAL_SRC_REL}/cli/benchmark.py::_default_per_layer_artifact_path",
    ),
    # A blocked session's attempted-change patch at the Tier-3 root: the only copy,
    # which the dispatch supervisor deliberately leaves there (it commits only the
    # copies outside Tier-3). Kept by `check_archive_hygiene` and by `--fix`
    # (``TIER3_KEPT_CLASSES``).
    _tier3_run_rule(
        r"^[^/]*attempted-change[^/]*\.patch$",
        "local:attempted-change",
        f"{_MARSHAL_SRC_REL}/dispatch_supervisor/__main__.py::_attempted_change_patch_paths",
    ),
    # The attended-smoke record shape (2026-12-03, DOCTOR-CAP-11/DOCTOR-CAP-12): the
    # operator ran `agy` by hand ahead of marshal Story 136.2, saved the observation at
    # marshal's implementation-artifacts root (`agy-smoke-<story>-<date>.md`) and copied it
    # into that story's spec; the file fell through to UNKNOWN and tripped `uncovered` on
    # any machine that holds it, while CI's fresh clone (no Tier-3 files) stayed green.
    # Tier-3, gitignored, written by hand, never pin-gated. The date is required, so a
    # look-alike without one still HARD-fails, and the shape is agy-only on purpose: another
    # harness's smoke record is its own shape and earns its own row. The cited writer is the
    # plan that names the shape, cited as ``<station>:<epic>.<story>`` (doctor Story 83.8: the
    # plan sits in the ticket tree, whose paths only the store adapter spells).
    _tier3_run_rule(
        r"^agy-smoke-[a-z0-9-]+-\d{4}-\d{2}-\d{2}\.md$",
        "local:smoke-record",
        "marshal:136.2",
    ),
)


def _classify_tier3_run_artifact(rel: str) -> str | None:
    for rule in TIER3_RUN_ARTIFACTS:
        if rule.pattern.fullmatch(rel):
            return rule.classification
    return None


#: Tier-3 classes whose files are the only copy of a session's work: a stray suffix
#: (``.patch``) on one of them is kept, never reported ``stray-file`` and never removed by
#: ``scripts/bmad_drift_check.py --fix``. The exemption follows the table rows: a file is
#: kept exactly when ``TIER3_RUN_ARTIFACTS`` gives it one of these classes (Story 43.1).
TIER3_KEPT_CLASSES = frozenset({"local:attempted-change", "local:failed-attempt"})


#: Every class whose file is kept although its suffix is a stray one: the Tier-3 classes above and a plan's saved
#: attempted change in the ticket tree (doctor Story 83.8).
KEPT_CLASSES = TIER3_KEPT_CLASSES | frozenset({"tracked:attempted-change"})


def _is_kept_tier3_artifact(rel: str) -> bool:
    return _classify_tier3_run_artifact(rel) in TIER3_KEPT_CLASSES


NONTERMINAL_STATUS = re.compile(r"\b(in[-\s]?flight|in[-\s]?progress|wip|pending|draft)\b", re.I)
TERMINAL_STATUS = re.compile(r"\b(done|shipped|complete|completed|cancelled|canceled|merged)\b", re.I)

# Two-phase pin parsing (Story 25-7 follow-up): a single backtracking regex
# for "the version after an optional conda-forge-expert prefix" cannot
# safely support a COMPOUND pin like `'BMAD 6.11.0 / conda-forge-expert
# v8.84.0'` (architecture-bmad-infra.md's own new, deliberate format) --
# making `conda-forge-expert` optional in front of the version capture means
# a lazy `.*?` skip-prefix would happily stop at the FIRST version-shaped
# text it finds, which is `6.11.0` (BMAD's own version, appearing earlier in
# the string), silently returning the wrong number instead of ever reaching
# `conda-forge-expert v8.84.0`. Splitting into "find the key's value text"
# then "find `conda-forge-expert` in it and read the version right after"
# (falling back to a bare version only when `conda-forge-expert` is absent
# entirely) cannot make that mistake: the anchor is a literal substring
# search, not backtracking priority.
_PIN_KEY_RE = re.compile(r"(?:source_pin|last_synced_skill_version)[\"']?\s*:\s*(.+)")
_PIN_VER_AFTER_CFE_RE = re.compile(r"conda-forge-expert\s+v?(\d+)\.(\d+)\.(\d+)")
_PIN_BARE_VER_RE = re.compile(r"^['\"]?v?(\d+)\.(\d+)\.(\d+)")
_VER_RE = re.compile(r"\*\*v(\d+)\.(\d+)\.(\d+)\*\*")
_SKILL_DECLARED_VER_RE = re.compile(r"^version:\s*(\d+)\.(\d+)\.(\d+)", re.M)

FINGERPRINT_KEYS = (
    "skill_version",
    "schema_version",
    "mcp_tools",
    "atlas_phases",
    "gotcha_max",
    "pixi_envs",
    "phase_ids",
)


def _probe(p: Path) -> os.stat_result | None:
    """``p.stat()``, or ``None`` when ``p`` genuinely does not exist --
    RAISING when the answer cannot be determined (mirrors
    ``sources/chain.py``'s own ``_probe``, review-patched into this module
    too, Story 6.8 follow-up). ``Path.is_dir()`` swallows every ``OSError``
    and answers ``False``, so an unreadable ANCESTOR directory reads as
    absent -- and absent reads as clean, the same false-clean-on-cannot-
    evaluate class this module's per-check isolation exists to turn into an
    honest WARN, but only if the probe raises instead of lying first."""
    try:
        return p.stat()
    except FileNotFoundError, NotADirectoryError:
        return None


def _is_dir(p: Path) -> bool:
    """``p.is_dir()`` that raises rather than lying -- see ``_probe``. Every
    check's own top-level "does my input tree exist" gate reads through
    this, not the bare stdlib method, so an unreadable ancestor surfaces as
    that ONE check's ``bmad-drift-unevaluable`` WARN (via ``_gather``'s
    per-check isolation) instead of a silently empty, confidently clean
    result."""
    st = _probe(p)
    return st is not None and stat.S_ISDIR(st.st_mode)


def _is_file(p: Path) -> bool:
    """``p.is_file()`` that raises rather than lying -- see ``_probe``, and
    ``sources/chain.py``'s own ``_is_file``, whose port this is.

    The first review pass brought over ``_probe``/``_is_dir`` but not this
    third member of the same trio, leaving ``check_deferred_work``'s and
    ``check_baseline``'s own existence gates on the bare stdlib method.
    Reproduced by the follow-up pass: ``chmod 000`` on a project's
    ``implementation-artifacts/`` turned a real ``deferred-stale`` WARN into
    NO finding at all while three sibling checks WARNed -- an operator saw
    "3 checks unevaluable" with no way to learn deferred-work was a fourth."""
    st = _probe(p)
    return st is not None and stat.S_ISREG(st.st_mode)


def _listdir(d: Path) -> list[Path]:
    """A directory's entries, sorted, RAISING on an unreadable directory --
    verbatim in intent from ``sources/chain.py``'s own ``_listdir``.

    ``Path.glob``/``Path.iterdir`` swallow ``OSError`` mid-traversal and
    simply yield nothing, so an unreadable directory is indistinguishable
    from an empty one -- and "empty" reads as clean, i.e. a confident OK for
    a question that could not actually be asked. Sorting is not incidental:
    the raw ``glob`` order this replaces is ``readdir`` order, so the same
    repo state produced a different finding ORDER on different clones."""
    return sorted(d.iterdir())


def _listdir_match(d: Path, pattern: str) -> list[Path]:
    """``d.glob(pattern)`` for a NON-recursive pattern, routed through
    ``_listdir`` so an unreadable ``d`` raises instead of yielding nothing.
    Every call site keeps the origin script's own glob pattern verbatim;
    ``fnmatchcase`` is what ``pathlib`` itself matches names with, dotfiles
    included."""
    return [p for p in _listdir(d) if fnmatch.fnmatchcase(p.name, pattern)]


def _walk(d: Path) -> list[Path]:
    """Every path under ``d``, recursively -- the raising counterpart to
    ``Path.rglob("*")``, built on ``_listdir`` so an unreadable directory
    ANYWHERE in the tree raises rather than silently truncating the walk.

    ``rglob``'s swallow is the deeper half of the class ``_probe``/``_is_dir``
    close at the top level only: reproduced by the follow-up review pass,
    ``chmod 000`` on one nested ``planning-artifacts/specs/`` erased a real
    ``stale-rule`` WARN and two real ``uncovered`` HARD findings from the
    run with no WARN of any kind. Symlinked directories are not descended
    into, matching ``rglob``'s own default."""
    out: list[Path] = []
    for entry in _listdir(d):
        out.append(entry)
        if not entry.is_symlink() and _is_dir(entry):
            out.extend(_walk(entry))
    return out


def _read(path: Path) -> str:
    """The file's text, or ``""`` when it GENUINELY does not exist --
    RAISING when it exists but could not be read. The file-CONTENT member of
    the ``_probe``/``_is_dir``/``_is_file``/``_listdir``/``_walk`` family
    above; the origin script's own ``_read``, widened for two cases, each
    reproduced live.

    *Non-UTF-8 bytes.* The origin caught ``OSError`` only, so a single
    non-UTF-8 byte in a tracked doc raised ``UnicodeDecodeError`` (a
    ``ValueError``) and killed the whole script. Here that exception would
    instead be caught by ``_gather``'s per-check net, which is honest but
    discards every OTHER real finding the same check had already computed --
    reproduced by the first follow-up review pass: one stray latin-1 byte in
    one project ``.md`` erased that check's real ``stale-rule`` finding for a
    different, wholly readable file. Decoding the undecodable bytes with
    U+FFFD keeps the file's readable content scannable, so neither the file
    nor its siblings go silently unexamined -- strictly better than
    ``chain.py``'s own ``return set()`` degradation, which would read the
    file as empty and therefore clean.

    *Unreadable file.* The origin's blanket ``except OSError: return ""``
    survived two review passes here, leaving this module's headline
    invariant -- "cannot evaluate" is never "clean" -- true of every
    EXISTENCE and LISTING primitive but false of the one that answers *what
    is in this file*, which every check ultimately reads through. It failed
    BOTH ways, both reproduced by the second follow-up pass: ``chmod 000`` on
    one project ``.md`` erased its real ``stale-rule`` WARN and left a
    confident aggregate OK, while ``chmod 000`` on ``planning-artifacts/``
    manufactured FOURTEEN FALSE ``pin-missing`` HARD findings about docs
    whose pins were perfectly intact -- ``_doc_pin`` reads ``""`` as "this
    doc states no pin", so an unreadable doc is not merely lost, it is
    actively slandered. Only the genuinely-absent cases still answer ``""``:
    ``FileNotFoundError`` (an absent tracked doc or ground-truth file, which
    every caller already treats as "nothing stated here") and
    ``IsADirectoryError``/``NotADirectoryError`` (a directory named
    ``*.md``, which ``check_stale_rules`` reaches by suffix alone, and which
    the origin also read as empty). Everything else lands in ``_gather``'s
    per-check net as that ONE check's named ``bmad-drift-unevaluable``
    WARN."""
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return path.read_bytes().decode("utf-8", errors="replace")
    except FileNotFoundError, IsADirectoryError, NotADirectoryError:
        return ""


def _read_item(path: Path, check_name: str, target: Path, out: list[Finding]) -> str | None:
    """``_read`` for one file among MANY in the same check -- appending one
    WARN that names THAT FILE and returning ``None``, instead of letting the
    raise escape and take the whole check with it.

    ``_read`` raises on an unreadable file precisely so "cannot evaluate" is
    never reported as "clean" -- but ``_gather``'s isolation boundary is the
    CHECK, so inside a loop that raise costs every readable SIBLING's real
    finding too. Reproduced by the third review pass: three project docs
    each carrying a stale branch-naming rule produced three ``stale-rule``
    findings; ``chmod 000`` on the middle one produced ZERO, and one WARN in
    their place. That is the same argument ``_read``'s own U+FFFD decode
    rests on ("discards every OTHER real finding the same check had already
    computed"), applied at the granularity these checks actually iterate at.

    Single-input checks (``check_deferred_work``, ``check_baseline``) deliberately keep the bare
    ``_read``: there is no sibling to save, so the whole check genuinely is
    unevaluable and ``_gather``'s per-check net is the right boundary."""
    try:
        return _read(path)
    except OSError as exc:
        out.append(_unevaluable(check_name, f"{_rel(path, target)}: {exc.__class__.__name__}", target))
        return None


def _rel(path: Path, target: Path) -> str:
    for base in (_proj(target), target):
        try:
            return path.relative_to(base).as_posix()
        except ValueError:
            continue
    return str(path)


def _parse_ver(s: str | None) -> Ver:
    m = re.search(r"(\d+)\.(\d+)\.(\d+)", s or "")
    return (int(m.group(1)), int(m.group(2)), int(m.group(3))) if m else (0, 0, 0)


# ---------------------------------------------------------------- ground truth
def _skill_version(target: Path) -> str | None:
    """The live conda-forge-expert version — derived from ``SKILL.md`` frontmatter
    ``version:`` (Story 33.10), never from a stamped doc pin or CHANGELOG."""
    text = _read(_skill(target) / "SKILL.md")
    fm = re.match(r"^---\n(.*?)\n---", text, re.S)
    if not fm:
        return None
    m = _SKILL_DECLARED_VER_RE.search(fm.group(1))
    return f"{m.group(1)}.{m.group(2)}.{m.group(3)}" if m else None


def _schema_version(target: Path) -> int | None:
    m = re.search(r"SCHEMA_VERSION\s*=\s*(\d+)", _read(_skill(target) / "scripts" / "conda_forge_atlas.py"))
    return int(m.group(1)) if m else None


def _mcp_tool_count(target: Path) -> int:
    return _read(target / ".agents" / "mcp" / "conda_forge_server.py").count("@mcp.tool")


def _phase_ids(target: Path) -> list[str]:
    """Top-level + sub phase IDs from the PHASES registry -- verbatim."""
    text = _read(_skill(target) / "scripts" / "conda_forge_atlas.py")
    m = re.search(r"PHASES\s*[:=].*?\[(.*?)\n\]", text, re.S)
    return re.findall(r'\(\s*"([^"]+)"', m.group(1)) if m else []


def _phase_count(target: Path) -> int:
    return len(_phase_ids(target))


def _max_single_phase(target: Path) -> str:
    """The highest single-letter atlas phase ID, RAISING when the phase
    registry could not be read.

    The origin returned a hardcoded ``"N"`` here, which was safe in a CLI
    that printed ``0 phases`` in its own report header right next to the
    finding. This module has no header, so that fallback fabricated a
    specific, actionable-looking verdict out of ground truth that was never
    read -- reproduced by the follow-up review pass: deleting
    ``conda_forge_atlas.py`` made a clean phase list acquire
    ``phase-list-stale: … omits phases through N``. Raising routes it to
    ``check_phase_lists``'s own ``bmad-drift-unevaluable`` WARN instead."""
    ids = _phase_ids(target)
    singles = [p for p in ids if re.fullmatch(r"[A-Z]", p)]
    if not singles:
        raise ValueError(
            "no single-letter atlas phase IDs in "
            f"{_rel(_skill(target) / 'scripts' / 'conda_forge_atlas.py', target)} "
            "— the PHASES registry is missing or unreadable, so no phase list "
            "can be judged stale"
        )
    return max(singles)


def _gotcha_max(target: Path) -> int | None:
    nums = [int(n) for n in re.findall(r"^###\s+G(\d+)", _read(_skill(target) / "SKILL.md"), re.M)]
    return max(nums) if nums else None


def _env_count(target: Path) -> int | None:
    """The number of environments ``pixi.toml`` declares, read with ``tomllib``.

    Story 6.12: the origin's line scan stopped at the first header after ``[environments]``,
    so an environment declared as its own ``[environments.<name>]`` table was never counted
    (``python-agent-platform``: 35 counted, 36 declared). A manifest that does not parse
    returns ``None``, the "could not be read" value every other fact uses, instead of raising
    ``TOMLDecodeError`` past the per-fact ``except OSError``. A missing file still counts 0,
    and an unreadable one still raises ``OSError`` through ``_read``."""
    try:
        data = tomllib.loads(_read(target / "pixi.toml"))
    except tomllib.TOMLDecodeError:
        return None
    envs = data.get("environments", {})
    return len(envs) if isinstance(envs, dict) else None


def _ground_truth(target: Path) -> dict:
    # No `recipes_churny` key (unlike the original's own `ground_truth()`):
    # that value only ever fed the original's human-readable `_print_report`
    # -- a full `recipes/` directory scan (`iterdir()` + two `glob()` passes
    # over a directory this repo's own docs describe as holding hundreds of
    # feedstocks) for a value no check in this library module reads. Review
    # pass (Story 6.8) found it computed on every `_ground_truth()` call --
    # up to four times per `gather()` -- for nothing; cut rather than carried
    # forward, since this module has no printer to feed.
    return {
        "skill_version": _skill_version(target),
        "schema_version": _schema_version(target),
        "mcp_tools": _mcp_tool_count(target),
        "atlas_phases": _phase_count(target),
        "gotcha_max": _gotcha_max(target),
        "pixi_envs": _env_count(target),
    }


def ground_truth(target: Path) -> dict:
    """Public export of ``_ground_truth`` -- Story 6.9's ``bmad-groundtruth``
    pixi task (the ``--groundtruth`` flag on ``python -m
    pyforge.doctor.sources bmad-drift``) needs a non-private entrypoint to
    print the same six live-fact keys the origin script's own
    ``--json``/``--groundtruth`` printed (``scripts/fleet_scan.py``'s
    baseline-delta compare reads five of them: ``skill_version``,
    ``pixi_envs``, ``mcp_tools``, ``atlas_phases``, ``schema_version``; the
    sixth, ``gotcha_max``, is carried too since the origin's own output did
    and an extra key is harmless to that consumer's ``dict.get`` reads).
    Every check in this module keeps calling the private ``_ground_truth``
    directly -- this is purely a CLI-facing export, not a rename."""
    return _ground_truth(target)


def _live_version(target: Path) -> Ver:
    """The live skill version every pin is compared against, RAISING when it
    could not be read.

    ``_skill_version`` returns ``None`` for an absent/unreadable/unparseable
    ``SKILL.md`` frontmatter ``version:``, and the origin's own
    ``_parse_ver(None)`` turns that into ``(0, 0, 0)`` -- a live version no
    real pin can ever be behind. Raising routes it to ``check_pins``'/
    ``check_deferred_work``'s own ``bmad-drift-unevaluable`` WARN instead --
    the honest answer for a comparison whose right-hand side is unknown.

    Reads ``_skill_version`` DIRECTLY rather than through ``_ground_truth``:
    that dict eagerly computes all six surface facts, so routing the live
    version through it coupled every pin comparison to five files it does
    not need. Once ``_read`` was narrowed to raise on an unreadable file
    (second follow-up pass), that coupling became a live regression --
    reproduced by the third pass: ``chmod 000`` on ``pixi.toml``, which only
    ``_env_count`` reads, raised ``PermissionError`` past ``check_pins``'
    ``except ValueError`` and erased a real ``pin-missing`` HARD finding,
    the exact outcome that check's own docstring promises cannot happen."""
    version = _skill_version(target)
    if version is None:
        raise ValueError(
            "no live conda-forge-expert version in "
            f"{_rel(_skill(target) / 'SKILL.md', target)} frontmatter "
            "— nothing to compare the tracked docs' pins against"
        )
    return _parse_ver(version)


# -------------------------------------------------------------- sync baseline
def _git_head(target: Path) -> str | None:
    """The short HEAD sha, or ``None`` on any git failure -- routed through
    ``cli_bridge.run_git`` (AD-5) instead of the original's own direct
    ``subprocess.run`` call, but degrading identically. See this module's
    own docstring for why a git failure here never changes an observable
    ``check_baseline`` finding (the value is computed but never read)."""
    try:
        out = run_git(target, ["rev-parse", "--short", "HEAD"])
    except CliBridgeError, UnicodeDecodeError:
        return None
    return out.strip() or None


def _git_tracked(target: Path, relpath: str) -> list[str] | None:
    """``git ls-files`` output for ``relpath``, or ``None`` when git is
    unavailable/``target`` is not a repository -- routed through
    ``cli_bridge.run_git`` (AD-5), unlike the original's own direct
    ``subprocess.run`` call, which swallowed every exception into an EMPTY
    list. An empty list here is indistinguishable from "nothing is tracked
    under this path," so silently returning it on a git FAILURE would let
    ``check_tier_alignment`` report a confident, clean "no tracked-impl-
    artifact" for a state that was never actually checked. ``None`` means
    "cannot evaluate"; the caller must surface that honestly."""
    try:
        out = run_git(target, ["ls-files", "--", relpath])
    except CliBridgeError, UnicodeDecodeError:
        return None
    return [ln for ln in out.splitlines() if ln.strip()]


def _fingerprint(target: Path) -> dict:
    gt = _gather_ground_truth(target)
    fp = {k: gt[k] for k in FINGERPRINT_KEYS if k in gt}
    fp["phase_ids"] = _phase_ids(target)
    fp["git_head"] = _git_head(target)
    return fp


# ----------------------------------------------------------------- doc parsing
def _doc_pin(path: Path, text: str) -> Ver | None:
    """Return (major, minor, patch) from the frontmatter pin, or ``None`` if
    absent/corrupt -- adapted from the original's own ``doc_pin`` (the caller
    supplies the already-read text: an unreadable doc must reach
    ``check_pins``' own per-file WARN rather than being read here as ``""``
    i.e. "this doc states no pin" and slandered as ``pin-missing``), extended
    to a two-phase parse (see ``_PIN_KEY_RE``'s own comment) so a compound pin
    naming BOTH a BMAD-core version and the skill version -- e.g.
    ``'BMAD 6.11.0 / conda-forge-expert v8.84.0'`` -- reads the skill version
    that actually follows ``conda-forge-expert``, never an earlier, unrelated
    version number in the same value."""
    if not text:
        return None
    if path.suffix == ".json":
        scope = text
    else:
        from pyforge.doctor.sources.chain import _frontmatter_parse_text

        fields, unparseable = _frontmatter_parse_text(text)
        if unparseable or not fields:
            scope = text[:1500]
        else:
            scope = yaml.safe_dump(fields, sort_keys=False)
    key_match = _PIN_KEY_RE.search(scope)
    if key_match is None:
        return None
    value = key_match.group(1)
    m = _PIN_VER_AFTER_CFE_RE.search(value) or _PIN_BARE_VER_RE.match(value)
    return (int(m.group(1)), int(m.group(2)), int(m.group(3))) if m else None


def _spec_status(text: str) -> str | None:
    m = re.search(r"^status\s*:\s*(.+)$", text[:2000], re.M | re.I)
    if not m:
        m = re.search(r"\*\*status\*\*\s*:?\s*(.+)$", text[:2000], re.M | re.I)
    return m.group(1).strip() if m else None


def _slug(name: str) -> str:
    s = re.sub(r"\.md$", "", name)
    s = re.sub(r"^(spec|retro)-", "", s)
    s = re.sub(r"-v?\d+\.\d+\.\d+", "", s)
    s = re.sub(r"-\d{4}-\d{2}-\d{2}", "", s)
    return s.strip("-")


def _finding(severity: str, kind: str, subject: str, detail: str, *, fixable: bool = False) -> Finding:
    """Build one ``Source.BMAD_DRIFT`` Finding from the origin's own
    ``(severity, kind, target, detail, fixable)`` shape -- see this module's
    own docstring for the severity -> status mapping rationale."""
    return Finding(
        source=Source.BMAD_DRIFT,
        check=kind,
        status=_SEVERITY_TO_STATUS[severity],
        # doctor Story 83.8: the subject leads the finding line, so a drift names its path where it is printed
        # (`python -m pyforge.doctor.sources bmad-drift`), not only in the evidence.
        message=f"{subject}: {detail}",
        evidence={"subject": subject, "fixable": fixable, "severity": severity},
    )


def _unevaluable(check_name: str, detail: str, target: Path) -> Finding:
    """The WARN item for one ported check that raised, or degraded past its
    own internal handling -- the per-check isolation boundary this module's
    own docstring describes.

    ``target`` is carried on EVERY ``bmad-drift-unevaluable`` finding, this
    one and ``_gather``'s own missing-project variant alike, so a consumer
    reading ``evidence["check"]`` or ``evidence["target"]`` cannot
    ``KeyError`` depending on which of the two fired -- the rule
    ``sources/ledger.py`` states explicitly for its own pair of
    cannot-evaluate WARNs."""
    return Finding(
        source=Source.BMAD_DRIFT,
        check="bmad-drift-unevaluable",
        status=DoctorStatus.WARN,
        message=f"{check_name} could not be evaluated — {detail}",
        evidence={"check": check_name, "target": str(target), UNEVALUABLE_EVIDENCE_KEY: True},
    )


# --------------------------------------------------------------------- checks
def check_pins(target: Path) -> list[Finding]:
    """Every tracked doc must carry a ``source_pin``.

    For ``living`` and ``plan`` docs, ``source_pin`` records the skill version
    the doc was last re-grounded against (Story 33.10) — a historical fact,
    not a currency claim — so ``pin-behind`` is suppressed for those
    categories. Snapshot docs still compare against the live ``SKILL.md``
    ``version:`` at INFO severity. Genuine living-doc staleness is reported
    by ``count-stale``, ``phase-list-stale``, and ``stale-rule``, not here.

    When the LIVE version cannot be read, only the behind-ness half is
    unanswerable -- a doc with no pin at all is still definitively broken.
    So that half degrades to one honest ``bmad-drift-unevaluable`` WARN and
    the ``pin-missing`` half still runs, mirroring ``check_tier_alignment``'s
    own git-unavailable shape one screen down rather than discarding a real
    HARD finding over an unrelated missing file.

    Catching ``OSError`` beside ``ValueError`` is what makes that promise
    true rather than merely stated: ``_live_version`` reads ``CHANGELOG.md``
    through ``_read``, which raises ``PermissionError`` on an unreadable
    one, and the bare ``except ValueError`` let it past (third review pass,
    reproduced). Each tracked doc is likewise read through ``_read_item``,
    so ONE unreadable doc costs that doc's verdict only, not the other
    seventeen's."""
    plan = _plan(target)
    out: list[Finding] = []
    try:
        live: Ver | None = _gather_live_version(target)
    except (ValueError, OSError) as exc:
        live = None
        out.append(_unevaluable("check_pins", str(exc), target))
    for rel, cat in TRACKED:
        doc = plan / rel
        text = _read_item(doc, "check_pins", target, out)
        if text is None:
            continue
        pin = _doc_pin(doc, text)
        if pin is None:
            if cat != "snapshot":
                out.append(
                    _finding(
                        HARD, "pin-missing", _rel(doc, target), "missing/corrupt source_pin — breaks the drift contract"
                    )
                )
        elif cat == "snapshot" and live is not None and (pin[0], pin[1]) < (live[0], live[1]):
            out.append(
                _finding(
                    INFO,
                    "pin-behind",
                    _rel(doc, target),
                    f"pinned v{pin[0]}.{pin[1]}.{pin[2]} < live v{live[0]}.{live[1]}.{live[2]} [{cat}]",
                )
            )
    return out


def check_archive_hygiene(target: Path) -> list[Finding]:
    """Misfiled archive artifacts and throwaway strays, across the project's
    two artifact trees.

    The two trees are INDEPENDENT inputs, so each is scanned in its own
    try/except -- the split shape ``check_pins`` and ``check_tier_alignment``
    already use for their own independent halves, and the one this check was
    missing. Reproduced by the second follow-up review pass: ``chmod 000`` on
    ``planning-artifacts/`` erased two real HARD findings (a ``stray-file``
    and an ``archive-misplaced``) from a wholly READABLE
    ``implementation-artifacts/``, leaving a single WARN in their place and
    no way for an operator to learn that a readable tree had gone unvisited.

    ``OSError`` is exactly the cannot-evaluate class this module's raising
    primitives (``_is_dir``/``_listdir``/``_listdir_match``/``_is_file``)
    signal with; anything else is a real bug and still propagates to
    ``_gather``'s own coarser per-check net."""
    out: list[Finding] = []
    try:
        plan = _plan(target)
        if _is_dir(plan):
            for p in _listdir_match(plan, "sprint-change-proposal-*.md"):
                out.append(
                    _finding(
                        HARD,
                        "archive-misplaced",
                        _rel(p, target),
                        "sprint-change-proposal belongs in a folder of its own name beside the ticket",
                        fixable=True,
                    )
                )
    except OSError as exc:
        out.append(_unevaluable("check_archive_hygiene", f"{exc.__class__.__name__}: {exc}", target))
    try:
        impl = _impl(target)
        if _is_dir(impl):
            retros_dir = impl / "retros"
            for p in _walk(impl):
                if not _is_file(p):
                    continue
                rel = _rel(p, target)
                if p.suffix in STRAY_SUFFIXES:
                    if _is_kept_tier3_artifact(p.relative_to(impl).as_posix()):
                        continue
                    out.append(
                        _finding(
                            HARD,
                            "stray-file",
                            rel,
                            "throwaway artifact (already in git history) — remove",
                            fixable=True,
                        )
                    )
                    continue
                if p.name.startswith("retro-") and p.suffix == ".md":
                    try:
                        p.relative_to(retros_dir)
                    except ValueError:
                        out.append(
                            _finding(
                                HARD,
                                "archive-misplaced",
                                rel,
                                "retro belongs in retros/",
                                fixable=True,
                            )
                        )
    except OSError as exc:
        out.append(_unevaluable("check_archive_hygiene", f"{exc.__class__.__name__}: {exc}", target))
    try:
        plan = _plan(target)
        if _is_dir(plan):
            for p in _walk(plan):
                if (
                    _is_file(p)
                    and p.suffix in STRAY_SUFFIXES
                    and classify(p, target, spec_companions=frozenset()) not in KEPT_CLASSES
                ):
                    out.append(
                        _finding(
                            HARD,
                            "stray-file",
                            _rel(p, target),
                            "throwaway artifact (already in git history) — remove",
                            fixable=True,
                        )
                    )
    except OSError as exc:
        out.append(_unevaluable("check_archive_hygiene", f"{exc.__class__.__name__}: {exc}", target))
    return out


def check_spec_status(target: Path) -> list[Finding]:
    out: list[Finding] = []
    impl = _impl(target)
    if not _is_dir(impl):
        return out
    retro_slugs = []
    retros_dir = impl / "retros"
    if _is_dir(retros_dir):
        retro_slugs = [slug for p in _listdir_match(retros_dir, "retro-*.md") if (slug := _slug(p.name))]
    for spec in _listdir_match(impl, "spec-*.md"):
        text = _read_item(spec, "check_spec_status", target, out)
        if text is None:
            continue
        status = _spec_status(text)
        if not status or TERMINAL_STATUS.search(status):
            continue
        sslug = _slug(spec.name)
        shipped = any(sslug and (sslug in rs or rs in sslug) for rs in retro_slugs)
        if shipped:
            out.append(
                _finding(
                    DRIFT,
                    "spec-status-stale",
                    _rel(spec, target),
                    f"status '{status}' but a matching retro exists — it shipped",
                )
            )
    return out


def check_deferred_work(target: Path) -> list[Finding]:
    # `_live_version` is resolved HERE, not at the top: it is needed only for
    # the final staleness comparison, so a repo with no deferred-work.md (or
    # one with no reconciliation stamp at all) reaches its verdict without
    # depending on -- or degrading over -- the live skill version. Also spares
    # the common no-file case a whole `_ground_truth` computation.
    df = _impl(target) / "deferred-work.md"
    if not _is_file(df):
        return []
    text = _read(df)
    m = re.search(r"last\s+reconciled[^\n]*?v(\d+)\.(\d+)\.(\d+)", text, re.I)
    if not m:
        return [
            _finding(
                DRIFT,
                "deferred-stale",
                _rel(df, target),
                "no 'Last reconciled: ... vX.Y.Z' stamp — cannot tell if it is current",
            )
        ]
    live = _gather_live_version(target)
    pin = (int(m.group(1)), int(m.group(2)), int(m.group(3)))
    if (pin[0], pin[1]) < (live[0], live[1]):
        return [
            _finding(
                DRIFT,
                "deferred-stale",
                _rel(df, target),
                f"reconciled at v{pin[0]}.{pin[1]}.{pin[2]} < live v{live[0]}.{live[1]}.{live[2]}",
            )
        ]
    return []


def check_counts(target: Path) -> list[Finding]:
    gt = _gather_ground_truth(target)
    plan = _plan(target)
    out: list[Finding] = []
    probes = [
        (r"schema v(\d+)\b", gt.get("schema_version"), "schema"),
        (r"(\d+)\s+MCP tools", gt.get("mcp_tools"), "MCP tools"),
        (r"G1[–-]G(\d+)", gt.get("gotcha_max"), "gotcha range"),
        (r"(\d+)\s+pixi envs", gt.get("pixi_envs"), "pixi envs"),
    ]
    for pat, live_val, label in probes:
        if live_val is None:
            out.append(
                _finding(
                    INFO,
                    "count-source-unreadable",
                    label,
                    f"live {label} count could not be read from the factory ground-truth sources",
                )
            )
    for rel, cat in TRACKED:
        if cat != "living":
            continue
        text = _read_item(plan / rel, "check_counts", target, out)
        if text is None:
            continue
        for pat, live_val, label in probes:
            if live_val is None:
                continue
            for mm in re.finditer(pat, text):
                if int(mm.group(1)) < live_val:
                    out.append(
                        _finding(
                            INFO,
                            "count-stale",
                            _rel(plan / rel, target),
                            f"states {label} {mm.group(1)} < live {live_val} (review in context)",
                        )
                    )
                    break
    return out


def _archive(target: Path) -> Path:
    """The v6 records the conversion archived beside the initiative ticket, which no check reads (doctor Story 83.8)."""
    return _plan(target) / "archive-v6"


def _roots(target: Path) -> list[Path]:
    """The trees the coverage and content checks walk (doctor Story 83.8): the station's project folder, which holds
    its Tier-3 folder, and its initiative folder; each that is there."""
    return [root for root in (_proj(target), _plan(target)) if _is_dir(root)]


def check_stale_rules(target: Path) -> list[Finding]:
    out: list[Finding] = []
    archive = _archive(target)
    for path in [p for root in _roots(target) for p in _walk(root)]:
        if path.suffix != ".md" or path.is_relative_to(archive):
            continue
        if any(p in IGNORE_PARTS for p in path.parts):
            continue
        text = _read_item(path, "check_stale_rules", target, out)
        if text is None:
            continue
        for pat, why in STALE_RULE_PATTERNS:
            if re.search(pat, text):
                out.append(_finding(DRIFT, "stale-rule", _rel(path, target), why))
    return out


def check_phase_lists(target: Path) -> list[Finding]:
    out: list[Finding] = []
    # `hi` is resolved LAZILY, on the first doc that actually contains a
    # judgeable phase list. `_max_single_phase` raises when the atlas PHASES
    # registry cannot be read, and this check should degrade to a
    # `bmad-drift-unevaluable` WARN only when there was in fact something to
    # judge -- a repo with no phase lists anywhere has nothing to say about a
    # registry it never needed.
    hi: str | None = None
    plan = _plan(target)
    for rel, cat in TRACKED:
        if cat == "snapshot":
            continue
        text = _read_item(plan / rel, "check_phase_lists", target, out)
        if text is None:
            continue
        for m in re.finditer(r"\bB(?:/[A-Z](?:\.\d)?'?){4,}", text):
            seg = m.group(0)
            if "/C/" not in seg or "/D" not in seg:
                continue
            if hi is None:
                hi = _max_single_phase(target)
            if f"/{hi}" not in seg and not seg.endswith(hi):
                out.append(
                    _finding(
                        DRIFT,
                        "phase-list-stale",
                        _rel(plan / rel, target),
                        f"atlas-phase list '{seg[:32]}…' omits phases through {hi}",
                    )
                )
                break
    return out


def check_baseline(target: Path) -> list[Finding]:
    """Port of the original's own ``check_baseline()``. ``_fingerprint``'s
    own ``git_head`` field is computed via ``_git_head`` (routed through
    ``cli_bridge.run_git``, AD-5) but -- exactly as in the original -- never
    READ here: ``FINGERPRINT_KEYS`` excludes ``"git_head"`` from the
    comparison loop below, and the finding message echoes the BASELINE
    FILE's own persisted ``git_head`` (a historical snapshot), never the
    live value. A live git failure therefore never changes an observable
    finding for this check."""
    baseline = _proj(target) / ".sync-baseline.json"
    if not _is_file(baseline):
        return [
            _finding(
                INFO,
                "no-baseline",
                ".sync-baseline.json",
                "no reconciliation baseline — run `bmad-drift-check -- --write-baseline` after a sync",
            )
        ]
    # `_read` is deliberately OUTSIDE the try: it now raises on a file that
    # exists but cannot be read, and the origin's blanket `except OSError`
    # here turned that into a `baseline-corrupt` HARD accusation against a
    # byte-for-byte VALID baseline (third review pass, reproduced live with
    # `chmod 000`). "I could not read it" is not "it is corrupt"; the raise
    # belongs in `_gather`'s per-check net as an honest WARN. Only a genuine
    # parse failure -- `ValueError` from `json.loads` -- is corruption.
    text = _read(baseline)
    try:
        base = json.loads(text)
    except ValueError:
        return [_finding(HARD, "baseline-corrupt", ".sync-baseline.json", "cannot parse baseline JSON")]
    if not isinstance(base, dict):
        # Syntactically valid JSON that isn't an object (`[]`, `"oops"`, `42`)
        # doesn't raise above, so without this guard it falls through to
        # `base.get(k)` and raises AttributeError -- caught only by the
        # coarse per-check safety net in `_gather`, losing the precise
        # `baseline-corrupt` HARD finding this case is supposed to produce.
        # `sources/chain.py` already established this exact guard for the
        # identical "valid JSON, wrong shape" class one module over (Story
        # 6.8 review pass).
        return [_finding(HARD, "baseline-corrupt", ".sync-baseline.json", "baseline JSON is not an object")]
    live, out = _fingerprint(target), []
    for k in FINGERPRINT_KEYS:
        if base.get(k) != live.get(k):
            out.append(
                _finding(
                    DRIFT,
                    "surface-changed",
                    k,
                    f"baseline {base.get(k)} -> live {live.get(k)} "
                    f"(out-of-band change since git {base.get('git_head')})",
                )
            )
    return out


#: The ticket tree's shapes (doctor Story 83.8, 2026-12-16), one row per shape: ``(pattern, classification,
#: writer)``, each pattern relative to an initiative folder, any of the nine (the guild's is classified by the same
#: rules as a station's). ``{folder}`` in a pattern stands for the initiative folder's own name. ``writer`` is the
#: script or skill file that writes the shape, as ``TIER3_RUN_ARTIFACTS`` names its writers. First match wins; a plan
#: is listed before the story leaf, whose pattern would otherwise claim it.
_TICKETS_SCRIPT = store.tickets_script_rel()
_FOLD = "scripts/bmad_v7_fold.py"
_LEAF = r"(?:story|spike|bug)-[a-z0-9-]+"
TICKET_TREE_SHAPES: tuple[Tier3RunArtifactRule, ...] = (
    # The initiative ticket, named for its folder: requirement lines and frontmatter.
    _tier3_run_rule(r"^{folder}\.md$", "tracked:ticket", _TICKETS_SCRIPT),
    # The initiative's breakdown, one `[[epic]]` table for each epic.
    _tier3_run_rule(r"^tickets/tickets\.toml$", "tracked:ticket", _TICKETS_SCRIPT),
    # An epic folder's ticket, named for its folder.
    _tier3_run_rule(r"^tickets/(epic-[a-z0-9-]+)/\1\.md$", "tracked:ticket", _TICKETS_SCRIPT),
    # An epic's breakdown, one `[[entry]]` table for each story.
    _tier3_run_rule(r"^tickets/epic-[a-z0-9-]+/tickets/tickets\.toml$", "tracked:ticket", _TICKETS_SCRIPT),
    # A ticket's plan, `<leaf stem>-plan.md` beside its story file: `bmad-agent-dev` writes its spec to the plan a
    # ticket already has, and `tickets.py mark` writes its status.
    _tier3_run_rule(
        rf"^tickets/epic-[a-z0-9-]+/tickets/{_LEAF}-plan\.md$",
        "tracked:plan",
        ".agents/skills/bmad-agent-dev/references/factory-contract.md",
    ),
    # The attempted change a review saved beside the plan, named after it with `.patch` for `.md`: the only copy of
    # that change, so it is kept (``KEPT_CLASSES``), never reported `stray-file`. No installed skill writes one since
    # steward Story 170.5 (the two Build skills left the estate); the ticket-store kit's README still lays one.
    _tier3_run_rule(
        rf"^tickets/epic-[a-z0-9-]+/tickets/{_LEAF}-plan\.patch$",
        "tracked:attempted-change",
        "src/shared/packages/pyforge-testing-kit/README.md",
    ),
    # A ticket-tree build's result, ``story-<slug>-result.md`` beside its story file (BMAD v7.3.0): listed before
    # the story leaf, whose pattern would otherwise claim it.
    _tier3_run_rule(
        rf"^tickets/epic-[a-z0-9-]+/tickets/{_LEAF}-result\.md$",
        "tracked:run-result",
        ".agents/skills/bmad-agent-dev/references/finalize.md",
    ),
    # Per-Story bookkeeping, ``story-<slug>-bookkeeping.md`` beside the story file (doctor Story 95.1):
    # listed before the story leaf, whose pattern would otherwise claim it.
    _tier3_run_rule(
        rf"^tickets/epic-[a-z0-9-]+/tickets/{_LEAF}-bookkeeping\.md$",
        "tracked:spec",
        "scripts/memlog.py",
    ),
    # A story leaf: a ticket's story file.
    _tier3_run_rule(rf"^tickets/epic-[a-z0-9-]+/tickets/{_LEAF}\.md$", "tracked:ticket", _TICKETS_SCRIPT),
    # An epic's retrospective, `<epic folder>-retrospective.md` in the epic folder.
    _tier3_run_rule(
        r"^tickets/(epic-[a-z0-9-]+)/\1-retrospective\.md$",
        "archive:retros",
        ".agents/skills/bmad-retrospective/workflow.md",
    ),
    # The v6 records the conversion archived beside the ticket: read by no source, never pin-gated.
    _tier3_run_rule(
        r"^archive-v6/.+$",
        "archive:v6",
        ".agents/skills/pyforge-scribe/active/pyforge-scribe/references/full-cli-contracts.md",
    ),
    # An epic's memlog: the decisions behind a change of that epic's requirement lines.
    _tier3_run_rule(
        r"^tickets/epic-[a-z0-9-]+/\.memlog\.md$", "tracked:spec", ".agents/skills/bmad-agent-po/workflow.md"
    ),
    # The initiative's memlog, which every Spec of the initiative shares.
    _tier3_run_rule(r"^\.memlog\.md$", "tracked:spec", _FOLD),
    # The tracked deferred-work ledger beside the ticket, and the file v7's build and review steps append to.
    _tier3_run_rule(
        r"^deferred-work-ledger\.md$",
        "tracked:deferred",
        "src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land_finalize/__main__.py",
    ),
    _tier3_run_rule(
        r"^deferred-work\.md$", "tracked:deferred", ".agents/skills/bmad-agent-dev/references/follow-ups.md"
    ),
    # A `bmad-agent-dev` build's result when its input sits outside the initiative folder: `<slug>-result.md` beside
    # the initiative ticket (BMAD v7.3.0; a ticket's own result sits beside the ticket, as its plan does).
    _tier3_run_rule(
        r"^[A-Za-z0-9][A-Za-z0-9._-]*-result\.md$",
        "tracked:run-result",
        ".agents/skills/bmad-agent-dev/references/finalize.md",
    ),
    # An orchestrated epic build's result, `epic-<slug>-result.md` beside the epic's ticket and outside its `tickets/`.
    _tier3_run_rule(
        r"^tickets/(epic-[a-z0-9-]+)/\1-result\.md$",
        "tracked:run-result",
        ".agents/skills/bmad-agent-dev/references/build-orchestrated.md",
    ),
    # The spec of a build that has no ticket, `spec-<slug>.md` beside the initiative ticket.
    _tier3_run_rule(
        r"^spec-[a-z0-9][a-z0-9._-]*\.md$",
        "tracked:plan",
        ".agents/skills/bmad-agent-dev/references/factory-contract.md",
    ),
    # The companion run folders the conversion lays, each named for its document: `<name>/<name>.md`. A bmad-prd or
    # bmad-architecture run folder also keeps its memlog and its reviews.
    _tier3_run_rule(
        r"^(sprint-change-proposal-[a-z0-9.-]+)/\1\.md$",
        "archive:change-history",
        ".agents/skills/bmod-method/help/v6-to-v7.md",
    ),
    _tier3_run_rule(
        r"^(implementation-readiness-report(?:-\d{4}-\d{2}-\d{2})?)/\1\.md$",
        "tracked:snapshot",
        ".agents/skills/bmad-agent-architect/SKILL.md",
    ),
    _tier3_run_rule(
        r"^([a-z0-9-]*research[a-z0-9-]*)/\1\.md$",
        "archive:research",
        ".agents/skills/bmad-deep-recon/scripts/recon_kit.py",
    ),
    _tier3_run_rule(
        r"^(prfaq-[a-z0-9-]+)/\1(?:-distillate)?\.md$",
        "archive:prfaq",
        ".agents/skills/bmod-method/doc-templates/template-prfaq.md",
    ),
    _tier3_run_rule(
        r"^(spike-\d+-[a-z0-9-]+-report)/\1\.md$",
        "archive:spike-report",
        ".agents/skills/bmad-agent-po/references/ticket.md",
    ),
    _tier3_run_rule(
        r"^((?:prd|architecture|brief)-[a-z0-9-]+-\d{4}-\d{2}-\d{2})/(?:\.memlog\.md|reviews/[A-Za-z0-9._-]+\.md)$",
        "tracked:plan",
        ".agents/skills/bmad-agent-architect/SKILL.md",
    ),
    _tier3_run_rule(
        r"^((?:prd|architecture|brief)-[a-z0-9-]+)/\1\.md$", "tracked:plan", ".agents/skills/bmad-agent-pm/SKILL.md"
    ),
    _tier3_run_rule(r"^([a-z][a-z0-9.-]*)/\1\.md$", "tracked:document", ".agents/skills/bmad/references/initiative.md"),
)

#: Program-level shapes, relative to the store's own folder (doctor Story 83.8): the program ticket, its breakdown
#: and the conversion's migration record.
PROGRAM_SHAPES: tuple[Tier3RunArtifactRule, ...] = (
    _tier3_run_rule(r"^{folder}\.md$", "tracked:ticket", _TICKETS_SCRIPT),
    _tier3_run_rule(r"^tickets/tickets\.toml$", "tracked:ticket", _TICKETS_SCRIPT),
    _tier3_run_rule(r"^migration-v6-v7/.+$", "archive:migration", _FOLD),
)

#: The v6 rules of the station's planning folder, carried to the initiative folder the documents moved to (doctor
#: Story 83.8): the same shapes, without their old parent. Each was added for a file that landed `uncovered`; the
#: dates are the incidents' (2026-07-28 the sharded station shape, 2026-08-08 the eleven standing findings, 2026-08-11
#: the spike report, 2026-08-21 the readiness assessment, 2026-09-07 tracked retros, 2026-09-12 benchmarks and flat
#: spec memlogs, 2026-09-16 the re-key map, 2026-10-09 preserve manifests).
#: The last two rows were not carried (marshal bug 139.31, 2026-12-25): marshal's `adapters matrix` and
#: `adapters models --write` write in the initiative folder, and pyforge-marshal:AD-37 keeps the matrix a tracked file, so
#: without a rule the file of either was `uncovered`. Marshal names the matrix `<platform.node()>.md`, the host's name
#: as the system gives it, and a snapshot `model-list-<ISO date>.json`.
_CARRIED_INITIATIVE_RULES: tuple[tuple[re.Pattern[str], str], ...] = tuple(
    (re.compile(pattern), cls)
    for pattern, cls in (
        (r"change-history/.+", "archive:change-history"),
        (r"epics-[a-z0-9-]+\.md", "tracked:plan"),
        (r"product-brief-[a-z0-9-]+\.md", "tracked:plan"),
        (r"research/[A-Za-z0-9._-]+\.md", "archive:research"),
        (r"upstream-report-[a-z0-9-]+\.md", "archive:change-history"),
        (r"implementation-readiness-report-\d{4}-\d{2}-\d{2}\.md", "tracked:snapshot"),
        (r"README\.md", "tracked:living"),
        # marshal Story 139.15: the full re-sync procedure moves beside the documents it re-syncs.
        (r"SYNC-RUNBOOK\.md", "runbook"),
        (r"specs/README\.md", "tracked:living"),
        (r"test-architecture\.md", "tracked:plan"),
        (r"test-design-architecture\.md|test-design-qa\.md|test-design/[A-Za-z0-9._-]+-handoff\.md", "tracked:plan"),
        (r"test-design-progress-system\.md", "tracked:snapshot"),
        (r"reviews/[A-Za-z0-9._-]+\.md", "tracked:plan"),
        (r"upstream-register\.json", "tracked:register"),
        (r"prfaq-[a-z0-9-]+(-distillate)?\.md", "archive:prfaq"),
        (r"campaign-[a-z0-9-]+-\d{4}-\d{2}-\d{2}\.md", "archive:campaign"),
        (r"specs/(spec-[a-z0-9_-]+)(?:/[A-Za-z0-9._-]+|\.memlog)?\.md", "tracked:spec"),
        (r"retros/.+", "archive:retros"),
        (r"rekey-\d{4}-\d{2}-\d{2}\.md", "tracked:plan"),
        (r"marshal-policy\.toml", "tracked:marshal-policy"),
        (r"fleet-drain-queue\.yaml", "tracked:marshal-queue"),
        (r"spike-\d+-[a-z0-9-]+-report\.md", "archive:spike-report"),
        (r"[a-z0-9-]+-readiness-assessment\.md", "archive:readiness-assessment"),
        (r"benchmarks/[a-z0-9-]+\.json", "archive:benchmark"),
        (r"preserve-manifests/(README\.md|[a-z0-9-]+-\d{4}-\d{2}-\d{2}\.json)", "archive:preserve-manifest"),
        (r"conformance/matrix/[A-Za-z0-9][A-Za-z0-9._-]*\.md", "tracked:conformance-matrix"),
        (r"model-lists/model-list-\d{4}-\d{2}-\d{2}\.json", "tracked:model-list"),
    )
)

#: The files of the station's project folder beside Tier 3 (doctor Story 83.8): its config, the sync baseline and
#: the runbook this detector's verdict and ``scripts/bmad_drift_check.py`` keep, and its README.
_PROJECT_FOLDER_FILES = {
    ".bmad-config.toml": "config",
    ".bmad-config.user.toml": "config",
    ".sync-baseline.json": "baseline",
    "SYNC-RUNBOOK.md": "runbook",
    "README.md": "tracked:living",
}

#: Tier-3 shapes that are not run artifacts: the retros, intake specs and deferred-work file the v6 loop left there.
_TIER3_RULES: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"epic-\d+-retro-\d{4}-\d{2}-\d{2}\.md"), "archive:retros"),
    (re.compile(r"retros/.+"), "archive:retros"),
    (re.compile(r"deferred-work\.md"), "tracked:deferred"),
    (re.compile(r"spec-.*\.md"), "tracked:spec"),
)


def _match(rules: tuple[Tier3RunArtifactRule, ...], rel: str, folder: str) -> str | None:
    for rule in rules:
        pattern = rule.pattern.pattern.replace("{folder}", re.escape(folder))
        if re.fullmatch(pattern, rel):
            return rule.classification
    return None


def _has_result_sibling(path: Path) -> bool:
    """True when ``path`` is a ``<ticket>-result.md`` run-result file — i.e. the
    sibling ticket file ``<ticket>.md`` exists in the same directory.

    ``story-canary-result.md`` has sibling ``story-canary.md`` → True.
    A story ticket whose slug ends in ``-result`` (e.g. ``story-read-a-result.md``)
    has no sibling ``story-read-a.md`` → False, so it falls through to the
    story-leaf row and stays ``tracked:ticket`` (Story 93.1 fix)."""
    stem = path.stem  # e.g. "story-canary-result"
    if not stem.endswith("-result"):
        return False
    return (path.parent / (stem[: -len("-result")] + ".md")).is_file()


def _under(path: Path, folder: Path) -> str | None:
    try:
        return path.relative_to(folder).as_posix()
    except ValueError:
        return None


def _spec_companion_folders(target: Path) -> frozenset[Path]:
    """Where each Spec keeps its companions in a folder of its own (``pyforge-marshal/`` in marshal's initiative,
    ``one-chain-per-station/`` in the guild's), as the store adapter reads the id map; none when the map cannot be
    read, so a companion in such a folder is then ``UNKNOWN``, never covered by a guess."""
    try:
        rows = store.capability_map(target).prefixes
        return frozenset(store.companion_folder(target, row) for row in rows if row.companions not in ("", "."))
    except store.StoreUnavailable:
        return frozenset()


def classify(path: Path, target: Path, *, spec_companions: frozenset[Path] | None = None) -> str:
    """Filing-convention classifier for one file (doctor Story 83.8): the station's Tier-3 folder by
    ``TIER3_RUN_ARTIFACTS`` and the rules beside it, the station's project folder by its fixed names, any initiative
    folder by ``TRACKED``, ``TICKET_TREE_SHAPES``, a Spec's companion folder and the carried v6 rules, and the store's
    own folder by ``PROGRAM_SHAPES``. A relative ``path`` is read relative to ``target``. Anything else is
    ``UNKNOWN``, which ``check_coverage`` reports as `uncovered`: an unclassified file is a hole, not a pass.
    ``spec_companions`` is the set ``_spec_companion_folders`` gives, passed by a caller that classifies many files."""
    path = path if path.is_absolute() else target / path
    if any(part in IGNORE_PARTS for part in path.parts):
        return "ignored"
    rel = _under(path, _impl(target))
    if rel is not None:
        for pattern, cls in _TIER3_RULES:
            if pattern.fullmatch(rel):
                return cls
        return _classify_tier3_run_artifact(rel) or "UNKNOWN"
    rel = _under(path, _proj(target))
    if rel is not None:
        return _PROJECT_FOLDER_FILES.get(rel, "UNKNOWN")
    for name in store.initiative_names():
        folder = target / store.initiative_rel(name)
        rel = _under(path, folder)
        if rel is None:
            continue
        if name == _STATION and rel in TRACKED_REL:
            return f"tracked:{TRACKED_CAT[rel]}"
        companions = _spec_companion_folders(target) if spec_companions is None else spec_companions
        if any(path.parent == companion for companion in companions) and path.suffix == ".md":
            return "tracked:spec"
        # Ticket-tree match with sibling guard: a ``tracked:run-result`` file inside the
        # ``tickets/<epic>/tickets/`` subtree is classified as a run result only when its
        # sibling ticket (the filename without the ``-result`` suffix) exists in the same
        # directory.  A story ticket whose slug ends in ``-result`` has no such sibling and
        # falls through to the story-leaf row, staying ``tracked:ticket`` (Story 93.1 fix).
        _in_ticket_sub = bool(re.match(r"^tickets/[^/]+/tickets/", rel))
        for _rule in TICKET_TREE_SHAPES:
            _pat = _rule.pattern.pattern.replace("{folder}", re.escape(folder.name))
            if re.fullmatch(_pat, rel):
                if _rule.classification == "tracked:run-result" and _in_ticket_sub and not _has_result_sibling(path):
                    continue  # leaf slug ends in -result; fall through to the story-leaf row
                return _rule.classification
        return next((found for pattern, found in _CARRIED_INITIATIVE_RULES if pattern.fullmatch(rel)), "UNKNOWN")
    program = target / store.store_rel()
    rel = _under(path, program)
    if rel is not None:
        return _match(PROGRAM_SHAPES, rel, program.name) or "UNKNOWN"
    return "UNKNOWN"


def check_coverage(target: Path) -> list[Finding]:
    """Walk the whole project; HARD-fail any file no rule classifies -- so
    coverage can't lapse. Walks through ``_walk``, not ``Path.rglob``: the
    latter swallows ``OSError`` mid-traversal and simply yields nothing for
    an unreadable directory, which this check would then read as full
    coverage. The story's Design Notes left that question to the review
    pass, which reproduced it (see ``_walk``) and closed it here."""
    findings: list[Finding] = []
    roots = _roots(target)
    if not roots:
        return findings
    companions = _spec_companion_folders(target)
    buckets: Counter[str] = Counter()
    for path in sorted(p for root in roots for p in _walk(root)):
        if not _is_file(path):
            continue
        cls = classify(path, target, spec_companions=companions)
        buckets[cls] += 1
        if cls == "ignored":
            continue
        if cls == "UNKNOWN" and path.suffix not in STRAY_SUFFIXES:
            findings.append(
                _finding(
                    HARD, "uncovered", _rel(path, target), "not covered by drift-check — add a classification rule"
                )
            )
    findings.append(
        Finding(
            source=Source.BMAD_DRIFT,
            check="coverage-summary",
            status=DoctorStatus.OK,
            message="classification bucket counts for the project folder and the initiative folder",
            evidence={"subject": PLAN_REL, "classification": dict(sorted(buckets.items()))},
        )
    )
    return findings


def check_tier_alignment(target: Path) -> list[Finding]:
    """Enforce the BMAD-method tier model: Tier-3 execution output lives in
    ``implementation-artifacts/`` (gitignored, local-only). A git-tracked
    file under ``implementation-artifacts/`` is misfiled.

    Unlike the original's own ``check_tier_alignment()``, a git failure while
    listing tracked implementation-artifact files degrades to an honest
    ``bmad-drift-unevaluable`` WARN for that half of the check, rather than
    silently reporting a clean "nothing tracked" -- see this module's own
    docstring."""
    out: list[Finding] = []
    tracked = _git_tracked(target, IMPL_REL)
    if tracked is None:
        out.append(
            _unevaluable(
                "check_tier_alignment",
                f"git ls-files -- {IMPL_REL} failed; git may be unavailable or {target} is not a repository",
                target,
            )
        )
    else:
        for f in tracked:
            name = f.rsplit("/", 1)[-1]
            remedy = (
                "intake spec -> a plan beside its ticket in the initiative's ticket tree"
                if name.startswith("spec-")
                else "Tier-3 output -> keep local (git rm --cached)"
            )
            out.append(
                _finding(
                    HARD,
                    "tracked-impl-artifact",
                    f,
                    f"the Tier-3 folder is gitignored/local-only; this file is git-tracked ({remedy})",
                )
            )
    return out


def _roster(target: Path) -> dict:
    """The Guild's own vocabulary, read fresh from
    ``docs/governance/guild-roster.json`` -- Part 1 of this story (merged
    ahead of this branch) consolidated ``stations``/``guild_dreams``/
    ``dream_statuses``/``dream_types`` into this one file; this module reads
    it exactly as the original does, never restating the values. Read per
    call (not cached at import time) because ``target`` is a runtime
    parameter -- see this module's own docstring."""
    return json.loads((target / "docs" / "governance" / "guild-roster.json").read_text(encoding="utf-8"))


def check_dream_vocab(target: Path) -> list[Finding]:
    """Dream ``status:``/``type:`` must use the canonical vocabulary --
    verbatim from the original's own ``check_dream_vocab()``."""
    out: list[Finding] = []
    dreams_dir = target / "docs" / "dreams"
    if not _is_dir(dreams_dir):
        return out
    roster = _roster(target)
    dream_statuses = tuple(roster["dream_statuses"])
    dream_types = tuple(roster["dream_types"])
    for f in _listdir_match(dreams_dir, "*.md"):
        if f.name == "README.md":
            continue
        text = _read_item(f, "check_dream_vocab", target, out)
        if text is None:
            continue
        # A trailing `# comment` after the value is ordinary YAML (26 Dreams carry
        # one -- "absorbed into X on <date>" style notes); it must not read as
        # "no status:" (2026-09-05).
        m = re.search(r"^status:\s*(\S+)\s*(?:#.*)?$", text, re.M)
        if not m:
            out.append(_finding(DRIFT, "dream-vocab", _rel(f, target), "no status: in frontmatter"))
        elif m.group(1) not in dream_statuses:
            out.append(
                _finding(
                    DRIFT,
                    "dream-vocab",
                    _rel(f, target),
                    f"status {m.group(1)!r} is not one of {'/'.join(dream_statuses)}",
                )
            )
        m = re.search(r"^type:\s*(\S+)\s*(?:#.*)?$", text, re.M)
        if m and m.group(1) not in dream_types:
            out.append(
                _finding(
                    DRIFT, "dream-vocab", _rel(f, target), f"type {m.group(1)!r} is not one of {'/'.join(dream_types)}"
                )
            )
    return out


def check_dream_owners(target: Path) -> list[Finding]:
    """Every Dream must name the station accountable for carrying it to code
    -- verbatim from the original's own ``check_dream_owners()``."""
    out: list[Finding] = []
    dreams_dir = target / "docs" / "dreams"
    if not _is_dir(dreams_dir):
        return out
    roster = _roster(target)
    stations = tuple(roster["stations"])
    guild_dreams = tuple(roster["guild_dreams"])
    for f in _listdir_match(dreams_dir, "*.md"):
        if f.name == "README.md":
            continue
        text = _read_item(f, "check_dream_owners", target, out)
        if text is None:
            continue
        m = re.search(r"^owner:\s*(\S+)\s*$", text, re.M)
        owner = m.group(1) if m else ""
        if not owner:
            out.append(
                _finding(
                    DRIFT,
                    "dream-unowned",
                    _rel(f, target),
                    f"no owner: in frontmatter — name one of {', '.join(stations)}",
                )
            )
        elif owner == "guild" and f.stem not in guild_dreams:
            out.append(
                _finding(
                    DRIFT,
                    "dream-unowned",
                    _rel(f, target),
                    f"owner 'guild' is reserved for {'/'.join(guild_dreams)} — assign a station",
                )
            )
        elif owner not in stations and owner != "guild":
            station_names = ", ".join(stations)
            out.append(
                _finding(
                    DRIFT,
                    "dream-unowned",
                    _rel(f, target),
                    f"owner {owner!r} is not one of {station_names}",
                )
            )
    return out


def _load_pixi_env_matrix_module():
    """``exec_module`` the checkout's ``scripts/pixi_env_matrix.py``.

    The code is the CHECKOUT Doctor lives in (``locate_checkout_script``), never
    the judged ``target``'s: a judged tree's ``scripts/*.py`` is data, and
    resolving the code from it ran that tree's Python with Doctor's privileges
    (DW-FU-6-5-9, Story 40.1). ``check_pixi_env_matrix`` hands the script
    ``target``'s Dream and lock as arguments, so ``target`` still supplies every
    byte the check judges. With no checkout above Doctor this raises
    ``FileNotFoundError`` (an ``OSError``), which the caller reports as unevaluable.

    Two of ``board._load_foreign_module``'s guards apply here: ``sys.path`` is
    snapshotted and restored, and a half-initialised module is not left in
    ``sys.modules`` when ``exec_module`` raises. Its third, the ``SystemExit`` to
    ``RuntimeError`` conversion, is not applied.
    """
    script = locate_checkout_script("pixi_env_matrix.py")
    mod_name = "pixi_env_matrix_doctor"
    spec = importlib.util.spec_from_file_location(mod_name, script)
    if spec is None or spec.loader is None:
        raise OSError(f"cannot load {script}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[mod_name] = mod
    saved_path = list(sys.path)
    try:
        spec.loader.exec_module(mod)
    except BaseException:
        sys.modules.pop(mod_name, None)
        raise
    finally:
        sys.path[:] = saved_path
    return mod


def check_pixi_env_matrix(target: Path) -> list[Finding]:
    """Dream measured matrix must track ``pixi.lock`` (Story 43.5 / canopy AD-23)."""
    out: list[Finding] = []
    dream = target / "docs" / "dreams" / "pyforge-unifying-strategy.md"
    lock = target / "pixi.lock"
    if not dream.is_file() or not lock.is_file():
        return out
    try:
        mod = _load_pixi_env_matrix_module()
        if mod.matrix_is_stale(dream, lock):
            out.append(
                _finding(
                    DRIFT,
                    "pixi-env-matrix-stale",
                    _rel(dream, target),
                    "measured Pixi environment matrix is older than pixi.lock — "
                    "run `python scripts/pixi_env_matrix.py --update --dream "
                    "docs/dreams/pyforge-unifying-strategy.md`",
                )
            )
    except OSError as exc:
        out.append(_unevaluable("check_pixi_env_matrix", str(exc), target))
    return out


# ------------------------------------------------------------------- gather
#: The 13 ported checks, by NAME -- looked up in this module's own globals at
#: call time inside ``_gather`` (never captured into a tuple of function
#: objects at import time), so a test can ``monkeypatch.setattr(factory,
#: "check_pins", stub)`` and have ``_gather`` observe the stub. Order matches
#: the original's own ``run_checks()`` concatenation order exactly --
#: ``check_coverage`` last (the original computes it first but concatenates
#: it last), ``check_dream_owners`` before ``check_dream_vocab``. Findings
#: are unordered, so this is a fidelity choice, not a behavioral one.
_CHECK_NAMES: tuple[str, ...] = (
    "check_pins",
    "check_archive_hygiene",
    "check_spec_status",
    "check_deferred_work",
    "check_counts",
    "check_stale_rules",
    "check_phase_lists",
    "check_baseline",
    "check_tier_alignment",
    "check_dream_owners",
    "check_dream_vocab",
    "check_pixi_env_matrix",
    "check_coverage",
)


def gather(target: Path) -> tuple[Finding, ...]:
    """Judge whether the tracked ``pyforge-marshal`` project docs are in
    sync with the live factory -- the library form of
    ``scripts/bmad_drift_check.py``'s own ``run_checks()``, minus the
    print/exit CLI surface (and minus ``do_fix()``/``--fix``/
    ``--write-baseline``, Doctor sources being read-only gathers)."""
    return degrade_on_exception(Source.BMAD_DRIFT, "bmad-drift", lambda: _gather(target))


def _gather(target: Path) -> tuple[Finding, ...]:
    if not _is_dir(_plan(target)):
        return (
            Finding(
                source=Source.BMAD_DRIFT,
                check="bmad-drift-unevaluable",
                status=DoctorStatus.WARN,
                message=(f"no {PLAN_REL}/ under {target} — the BMAD project drift check cannot be evaluated here"),
                evidence={"check": "bmad-drift", "target": str(target), UNEVALUABLE_EVIDENCE_KEY: True},
            ),
        )

    gather_state = _ground_truth_for_gather(target)
    token = _gather_state.set(gather_state)
    findings: list[Finding] = []
    try:
        for name in _CHECK_NAMES:
            try:
                fn = globals()[name]
                findings.extend(fn(target))
            except Exception as exc:  # noqa: BLE001 -- the per-check isolation
                # boundary itself: one check's malformed input -- or, degenerately,
                # a future edit desyncing _CHECK_NAMES from an actual function
                # name (KeyError) -- must not discard the other checks' already-
                # computed findings. The lookup lives INSIDE this try on purpose:
                # review pass (Story 6.8) found it outside, where a KeyError would
                # have escaped this loop entirely and been caught only by
                # gather()'s own outer degrade_on_exception, discarding every
                # finding already accumulated from checks that ran successfully
                # earlier in this same pass.
                findings.append(_unevaluable(name, f"{exc.__class__.__name__}: {exc}", target))
    finally:
        _gather_state.reset(token)

    summaries = [f for f in findings if f.check == "coverage-summary"]
    substantive = [f for f in findings if f.check != "coverage-summary"]
    if not substantive:
        evidence: dict = {"target": str(target)}
        if summaries:
            evidence["classification"] = summaries[-1].evidence.get("classification", {})
        return (
            Finding(
                source=Source.BMAD_DRIFT,
                check="bmad-drift",
                status=DoctorStatus.OK,
                message=(f"all tracked BMAD project docs under {PLAN_REL}/ are in sync with the live factory"),
                evidence=evidence,
            ),
        )
    return tuple(substantive)
