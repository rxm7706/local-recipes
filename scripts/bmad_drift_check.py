#!/usr/bin/env python3
"""Mutation-only residual: ground-truth facts, `--fix`, and `--write-baseline`
for the local-recipes BMAD project docs.

Story 6.9 ("the `scripts/` shims retire") ported this script's own
read-only VERDICT — the 18 finding kinds across pin currency, archive
hygiene, spec/deferred-work staleness, count/phase-list staleness, stale
rule content, sync-baseline drift, project coverage, Tier-1/Tier-3
alignment, spec indexing, and Dream vocabulary/ownership — into
`pyforge.doctor.sources.factory::gather`
(`python -m pyforge.doctor.sources bmad-drift`). That port is the one
place the verdict lives now; this file is NOT a detector any more (no
`DETECTOR = {...}` marker, and `scripts/detectors.py`'s AST scan correctly
no longer discovers it).

What survives here, and why it could not simply move with the rest: Doctor
sources are deliberately READ-ONLY gathers (Charter §6 — the producing
station keeps the operational guard; only Doctor holds the verdict), so
`factory.gather` never got a `--fix`/`--write-baseline` mutation path or
the `--json` reporting mode, and nothing else in the repo has them either.
All three are live and depended on today — marshal's `SYNC-RUNBOOK.md` and the
`pixi run -e pyforge-guild bmad-drift-check -- --fix`/`-- --write-baseline`
workflow instruct real, working commands. So they stay here:

  --json / --groundtruth   print live ground-truth facts (unchanged)
  --fix                    apply the safe mechanical remediations (archive
                            moves, stray-file removal) (unchanged)
  --write-baseline         stamp .sync-baseline.json to the current state,
                            for `run_checks()`'s successor
                            (`factory.gather`) to compare against next time
                            (unchanged)

`classify()` (the filing-convention classifier) and the `TRACKED`
doc-category table are also carried over verbatim, even though nothing in
THIS reduced file still calls them: `sources/factory.py` ported an
identical copy for its own coverage/pin checks, and SYNC-RUNBOOK.md's
extension pointers (a new artifact shape needs a new `classify()` rule)
name this file as the reference copy. Kept in sync by hand; the one check
that the two agree is tests/scripts/test_bmad_drift_check_tier3_classify.py
(Story 43.1), and it compares a sample set of paths, not every rule.

Usage (plain `python`, no pixi task -- the `bmad-drift-check`/`bmad-groundtruth`
pixi tasks invoke the dispatcher below instead, which does not understand any of
these flags):
  python scripts/bmad_drift_check.py --fix
  python scripts/bmad_drift_check.py --write-baseline
  python scripts/bmad_drift_check.py --json    # or --groundtruth, same output
Verdict (the 18 finding kinds, unchanged behavior):
  pixi run -e pyforge-guild bmad-drift-check
  python -m pyforge.doctor.sources bmad-drift

Where it reads (marshal Story 139.15, the move to BMAD v7): marshal's living factory documents
sit in its initiative folder, which `pyforge.core.planning_store.initiative_dir` names, and
`SYNC-RUNBOOK.md`, the full re-sync procedure, sits beside them; the sync baseline stays in the
station's project folder beside the Tier-3 folder `planning_store.execution_dir` names (operator
ruling 2026-12-07 (ae): Tier 3 stays where it is), where Doctor's `check_baseline` reads it; the
conda-forge-expert skill is read under `.agents/skills/` (ruling 2026-12-07 (bd)). Every path is
built at call time from `REPO_ROOT`, so a test points the script at a store the testing kit
builds by setting that one name. The classification rows below are the ticket tree's (doctor Story
83.8): a Tier-3 row is relative to the Tier-3 folder, a ticket-tree row to an initiative folder.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tomllib
import argparse
from pathlib import Path

# Explicit opt-out: this file still matches detectors.py's `*_check.py` glob
# by name (kept for doc/CLI continuity), but Story 6.9 reduced it to a
# mutation-only residual -- it is not a detector and must not trip the
# registry's "looks like one but declares nothing" gap.
DETECTOR = None

REPO_ROOT = Path(__file__).resolve().parent.parent

# The planning store's one resolver lives in pyforge-core, which imports only the standard
# library, so it is imported by path, as scripts/bmad_loop_baseline_drift_check.py does: plain
# `python` with no installed package runs this script.
_CORE_SRC = REPO_ROOT / "src" / "shared" / "packages" / "pyforge-core" / "src"
if str(_CORE_SRC) not in sys.path:
    sys.path.insert(0, str(_CORE_SRC))

from pyforge.core import planning_store  # noqa: E402  (sys.path must be set up first)

# The factory document set moved local-recipes -> pyforge-marshal on 2026-07-28: the
# placeholder project dissolved under Charter §5, and this doc set IS the factory rebuild
# spec, owned by Marshal via the regenerable-factory practice. Since the move to BMAD v7 it
# sits in marshal's initiative folder (marshal Story 139.15; see the module docstring).
STATION = "marshal"
BASELINE_NAME = ".sync-baseline.json"  # records the repo state artifacts were last reconciled against


def skill_dir() -> Path:
    """The conda-forge-expert skill, a real folder under `.agents/skills/` (ruling (bd))."""
    return REPO_ROOT / ".agents" / "skills" / "conda-forge-expert"


def project_dir() -> Path:
    """Marshal's initiative folder: its living documents and `SYNC-RUNBOOK.md`. TRACKED and
    `classify()` give paths relative to it (doctor Story 83.8 moves their rows to the v7 shapes)."""
    return planning_store.initiative_dir(REPO_ROOT, STATION)


def tier3_dir() -> Path:
    """Marshal's gitignored Tier-3 folder; it may be absent, as on a fresh clone (ruling (ae))."""
    return planning_store.execution_dir(REPO_ROOT, STATION)


def baseline_path() -> Path:
    """The sync baseline, in the station's project folder beside the Tier-3 folder, where Doctor's
    `check_baseline` reads it."""
    return tier3_dir().parent / BASELINE_NAME


Ver = tuple[int, int, int]

# Tracked pinned docs and their sync category, relative to the station's initiative folder -- kept for
# `classify()` below (doctor Story 83.8: hand-synced with `factory.TRACKED`).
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
IGNORE_PARTS = {"__pycache__"}

STRAY_SUFFIXES = {".patch", ".diff", ".bak", ".orig", ".tmp", ".rej"}

# Hand-synced with ``pyforge.doctor.sources.factory.TIER3_RUN_ARTIFACTS`` (Story 43.1),
# same rows in the same order (first match wins); the writer column lives there only. Each
# pattern is relative to the station's Tier-3 folder (doctor Story 83.8).
# tests/scripts/test_bmad_drift_check_tier3_classify.py checks the two lists are equal and
# that the two classifiers agree on every sample path of the doctor meta-test's shape table
# and on the look-alikes.
_TIER3_RUN_ARTIFACT_PATTERNS: tuple[tuple[str, str], ...] = (
    # bmad-loop run records (journal.jsonl et al) — Tier-3, gitignored, written by
    # the engine per run. Never hand-edited and never pin-gated.
    (r"^runs/[A-Za-z0-9._-]+/.*", "local:run-journal"),
    # A failed attempt's preserved uncommitted diff inside its dispatch run record: the
    # only copy, kept like the attempted-change patch. Before the `dispatch-runs/` row.
    (
        r"^dispatch-runs/[A-Za-z0-9._-]+/failed/[A-Za-z0-9._-]+/changes\.patch",
        "local:failed-attempt",
    ),
    # Marshal single-story dispatch run records (session.log, dispatch-supervisor.log,
    # journal.jsonl) — the `dispatch-runs/` sibling of `runs/`.
    (r"^dispatch-runs/[A-Za-z0-9._-]+/.*", "local:run-journal"),
    # Marshal `factory drain` campaign records — a third sibling.
    (r"^fleet-drain-runs/[A-Za-z0-9._-]+/.*", "local:run-journal"),
    # The fleet-wide `factory drain` cycle lock, `fleet-drain-runs/campaign.lock`.
    (r"^fleet-drain-runs/campaign\.lock$", "local:run-journal"),
    # Tier-3 story context, gitignored.
    (r"^epic-\d+-context\.md", "local:sprint-feed"),
    # Tier-3 sprint feed (gitignored, local-only) — the program console's
    # dashboard-gen reads it; no pin gating.
    (r"^sprint-status(-[a-z0-9-]+)?\.yaml", "local:sprint-feed"),
    # The dated `scripts/worktree_sweep.py --format json` record the operator saves
    # (2026-09-05, the sweep-verdicts shape).
    (r"^worktree-verdicts-\d{4}-\d{2}-\d{2}\.json", "local:sweep-verdicts"),
    # --- added by Story 43.1: what a marshal dispatch worktree's Tier-3 store holds.
    (r"^recall-feedback__[^/]+__[^/]+\.md", "local:recall-feedback"),
    (r"^recall-feedback__[^/]+__[^/]+\.md\.query-ran", "local:recall-feedback"),
    (r"^epic-\d+-continuity\.md", "local:sprint-feed"),
    (r"^session-advisories/[A-Za-z0-9._-]+/.*", "local:run-journal"),
    # `marshal gate evaluate` without `--run-id`: sessions/<id>/gate-records/<story>/.
    (r"^sessions/[A-Za-z0-9._-]+/.*", "local:run-journal"),
    (
        r"^dispatch-runs-quarantine/(README[^/]*|[^/]+/.+)",
        "local:run-journal",
    ),
    # marshal Epic 113 (MARSHL-CAP-298): the EGM challenger's runs, reports and audits.
    (r"^egm/.*", "local:run-journal"),
    (
        r"^token-economy-benchmark-(?!per-layer-)[A-Za-z0-9._-]+\.json",
        "local:benchmark",
    ),
    (
        r"^token-economy-benchmark-per-layer-[A-Za-z0-9._-]+\.json",
        "local:benchmark",
    ),
    # A blocked session's Tier-3-root attempted-change patch: the only copy, kept by --fix.
    (r"^[^/]*attempted-change[^/]*\.patch$", "local:attempted-change"),
    # The operator's attended-smoke record, `agy-smoke-<story>-<date>.md` (2026-12-03, doctor Story 82.1).
    (r"^agy-smoke-[a-z0-9-]+-\d{4}-\d{2}-\d{2}\.md$", "local:smoke-record"),
)
_TIER3_RUN_ARTIFACT_RULES = tuple((re.compile(p), c) for p, c in _TIER3_RUN_ARTIFACT_PATTERNS)


def _classify_tier3_run_artifact(rel: str) -> str | None:
    for pattern, classification in _TIER3_RUN_ARTIFACT_RULES:
        if pattern.fullmatch(rel):
            return classification
    return None


# Hand-synced with ``factory.TIER3_KEPT_CLASSES``: a stray suffix on a file of one of
# these classes is the only copy of a session's work, so --fix keeps it.
_TIER3_KEPT_CLASSES = frozenset({"local:attempted-change", "local:failed-attempt"})


def _is_kept_tier3_artifact(rel: str) -> bool:
    return _classify_tier3_run_artifact(rel) in _TIER3_KEPT_CLASSES


def _row(pattern: str, classification: str, _writer: str) -> tuple[str, str]:
    """One shape row as factory's tables write it; the writer column lives there only."""
    return pattern, classification


# Hand-synced with ``factory.KEPT_CLASSES`` (doctor Story 83.8): a plan's saved attempted change is kept too.
_KEPT_CLASSES = _TIER3_KEPT_CLASSES | frozenset({"tracked:attempted-change"})

# Doctor Story 83.8: the ticket tree's shapes, the program's, the carried v6 rules and the two folder tables,
# hand-synced with ``factory.TICKET_TREE_SHAPES``, ``PROGRAM_SHAPES``, ``_CARRIED_INITIATIVE_RULES``,
# ``_PROJECT_FOLDER_FILES`` and ``_TIER3_RULES``, same rows in the same order.
_TICKETS_SCRIPT = planning_store.tickets_script(Path()).as_posix()
_FOLD = "scripts/bmad_v7_fold.py"
_LEAF = r"(?:story|spike|bug)-[a-z0-9-]+"
TICKET_TREE_SHAPES: tuple[tuple[str, str], ...] = (
    # The initiative ticket, named for its folder: requirement lines and frontmatter.
    _row(r"^{folder}\.md$", "tracked:ticket", _TICKETS_SCRIPT),
    # The initiative's breakdown, one `[[epic]]` table for each epic.
    _row(r"^tickets/tickets\.toml$", "tracked:ticket", _TICKETS_SCRIPT),
    # An epic folder's ticket, named for its folder.
    _row(r"^tickets/(epic-[a-z0-9-]+)/\1\.md$", "tracked:ticket", _TICKETS_SCRIPT),
    # An epic's breakdown, one `[[entry]]` table for each story.
    _row(r"^tickets/epic-[a-z0-9-]+/tickets/tickets\.toml$", "tracked:ticket", _TICKETS_SCRIPT),
    # A ticket's plan, `<leaf stem>-plan.md` beside its story file: `bmad-agent-dev` writes its spec to the plan a
    # ticket already has, and `tickets.py mark` writes its status.
    _row(
        rf"^tickets/epic-[a-z0-9-]+/tickets/{_LEAF}-plan\.md$",
        "tracked:plan",
        ".agents/skills/bmad-agent-dev/references/factory-contract.md",
    ),
    # The attempted change a review saved beside the plan, named after it with `.patch` for `.md`: the only copy of
    # that change, so it is kept (``KEPT_CLASSES``), never reported `stray-file`. No installed skill writes one since
    # steward Story 170.5 (the two Build skills left the estate); the ticket-store kit's README still lays one.
    _row(
        rf"^tickets/epic-[a-z0-9-]+/tickets/{_LEAF}-plan\.patch$",
        "tracked:attempted-change",
        "src/shared/packages/pyforge-testing-kit/README.md",
    ),
    # A ticket-tree build's result, ``story-<slug>-result.md`` beside its story file (BMAD v7.3.0): listed before
    # the story leaf, whose pattern would otherwise claim it.
    _row(
        rf"^tickets/epic-[a-z0-9-]+/tickets/{_LEAF}-result\.md$",
        "tracked:run-result",
        ".agents/skills/bmad-agent-dev/references/finalize.md",
    ),
    # Per-Story bookkeeping, ``story-<slug>-bookkeeping.md`` beside the story file (doctor Story 95.1):
    # listed before the story leaf, whose pattern would otherwise claim it.
    _row(
        rf"^tickets/epic-[a-z0-9-]+/tickets/{_LEAF}-bookkeeping\.md$",
        "tracked:spec",
        "scripts/memlog.py",
    ),
    # A story leaf: a ticket's story file.
    _row(rf"^tickets/epic-[a-z0-9-]+/tickets/{_LEAF}\.md$", "tracked:ticket", _TICKETS_SCRIPT),
    # An epic's retrospective, `<epic folder>-retrospective.md` in the epic folder.
    _row(
        r"^tickets/(epic-[a-z0-9-]+)/\1-retrospective\.md$",
        "archive:retros",
        ".agents/skills/bmad-retrospective/workflow.md",
    ),
    # The v6 records the conversion archived beside the ticket: read by no source, never pin-gated.
    _row(r"^archive-v6/.+$", "archive:v6", ".agents/skills/pyforge-scribe/active/pyforge-scribe/references/full-cli-contracts.md"),
    # An epic's memlog: the decisions behind a change of that epic's requirement lines.
    _row(r"^tickets/epic-[a-z0-9-]+/\.memlog\.md$", "tracked:spec", ".agents/skills/bmad-agent-po/workflow.md"),
    # The initiative's memlog, which every Spec of the initiative shares.
    _row(r"^\.memlog\.md$", "tracked:spec", _FOLD),
    # The tracked deferred-work ledger beside the ticket, and the file v7's build and review steps append to.
    _row(r"^deferred-work-ledger\.md$", "tracked:deferred", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land_finalize/__main__.py"),
    _row(r"^deferred-work\.md$", "tracked:deferred", ".agents/skills/bmad-agent-dev/references/follow-ups.md"),
    # A `bmad-agent-dev` build's result when its input sits outside the initiative folder: `<slug>-result.md` beside
    # the initiative ticket (BMAD v7.3.0; a ticket's own result sits beside the ticket, as its plan does).
    _row(
        r"^[A-Za-z0-9][A-Za-z0-9._-]*-result\.md$",
        "tracked:run-result",
        ".agents/skills/bmad-agent-dev/references/finalize.md",
    ),
    # An orchestrated epic build's result, `epic-<slug>-result.md` beside the epic's ticket and outside its `tickets/`.
    _row(
        r"^tickets/(epic-[a-z0-9-]+)/\1-result\.md$",
        "tracked:run-result",
        ".agents/skills/bmad-agent-dev/references/build-orchestrated.md",
    ),
    # The spec of a build that has no ticket, `spec-<slug>.md` beside the initiative ticket.
    _row(
        r"^spec-[a-z0-9][a-z0-9._-]*\.md$",
        "tracked:plan",
        ".agents/skills/bmad-agent-dev/references/factory-contract.md",
    ),
    # The companion run folders the conversion lays, each named for its document: `<name>/<name>.md`. A bmad-prd or
    # bmad-architecture run folder also keeps its memlog and its reviews.
    _row(r"^(sprint-change-proposal-[a-z0-9.-]+)/\1\.md$", "archive:change-history", ".agents/skills/bmod-method/help/v6-to-v7.md"),
    _row(r"^(implementation-readiness-report(?:-\d{4}-\d{2}-\d{2})?)/\1\.md$", "tracked:snapshot", ".agents/skills/bmad-agent-architect/SKILL.md"),
    _row(r"^([a-z0-9-]*research[a-z0-9-]*)/\1\.md$", "archive:research", ".agents/skills/bmad-deep-recon/scripts/recon_kit.py"),
    _row(r"^(prfaq-[a-z0-9-]+)/\1(?:-distillate)?\.md$", "archive:prfaq", ".agents/skills/bmod-method/doc-templates/template-prfaq.md"),
    _row(r"^(spike-\d+-[a-z0-9-]+-report)/\1\.md$", "archive:spike-report", ".agents/skills/bmad-agent-po/references/ticket.md"),
    _row(
        r"^((?:prd|architecture|brief)-[a-z0-9-]+-\d{4}-\d{2}-\d{2})/(?:\.memlog\.md|reviews/[A-Za-z0-9._-]+\.md)$",
        "tracked:plan",
        ".agents/skills/bmad-agent-architect/SKILL.md",
    ),
    _row(r"^((?:prd|architecture|brief)-[a-z0-9-]+)/\1\.md$", "tracked:plan", ".agents/skills/bmad-agent-pm/SKILL.md"),
    _row(r"^([a-z][a-z0-9.-]*)/\1\.md$", "tracked:document", ".agents/skills/bmad/references/initiative.md"),
)

#: Program-level shapes, relative to the store's own folder (doctor Story 83.8): the program ticket, its breakdown
#: and the conversion's migration record.
PROGRAM_SHAPES: tuple[tuple[str, str], ...] = (
    _row(r"^{folder}\.md$", "tracked:ticket", _TICKETS_SCRIPT),
    _row(r"^tickets/tickets\.toml$", "tracked:ticket", _TICKETS_SCRIPT),
    _row(r"^migration-v6-v7/.+$", "archive:migration", _FOLD),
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


def _match(rules: tuple[tuple[str, str], ...], rel: str, folder: str) -> str | None:
    for pattern, classification in rules:
        if re.fullmatch(pattern.replace("{folder}", re.escape(folder)), rel):
            return classification
    return None


def _has_result_sibling(path: Path) -> bool:
    """True when ``path`` is a ``<ticket>-result.md`` run-result file — i.e. the
    sibling ticket file ``<ticket>.md`` exists in the same directory.

    Hand-synced with ``factory._has_result_sibling`` (Story 93.1 fix)."""
    stem = path.stem  # e.g. "story-canary-result"
    if not stem.endswith("-result"):
        return False
    return (path.parent / (stem[: -len("-result")] + ".md")).is_file()


def _under(path: Path, folder: Path) -> str | None:
    try:
        return path.relative_to(folder).as_posix()
    except ValueError:
        return None


_VER_RE = re.compile(r"\*\*v(\d+)\.(\d+)\.(\d+)\*\*")


def _read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError:
        return ""


def _rel(path: Path) -> str:
    # The station's project folder (the Tier-3 folder's parent) is a base too: the baseline's path is
    # printed relative to it.
    for base in (project_dir(), tier3_dir().parent, REPO_ROOT):
        try:
            return path.relative_to(base).as_posix()
        except ValueError:
            continue
    return str(path)


# ---------------------------------------------------------------- ground truth
def skill_version() -> str | None:
    m = _VER_RE.search(_read(skill_dir() / "CHANGELOG.md"))
    return f"{m.group(1)}.{m.group(2)}.{m.group(3)}" if m else None


def schema_version() -> int | None:
    m = re.search(r"SCHEMA_VERSION\s*=\s*(\d+)", _read(skill_dir() / "scripts" / "conda_forge_atlas.py"))
    return int(m.group(1)) if m else None


def mcp_tool_count() -> int:
    return _read(REPO_ROOT / ".agents" / "mcp" / "conda_forge_server.py").count("@mcp.tool")


def phase_ids() -> list[str]:
    """Top-level + sub phase IDs from the PHASES registry, e.g. ['B','B.5',...,'O','P',...]."""
    text = _read(skill_dir() / "scripts" / "conda_forge_atlas.py")
    m = re.search(r"PHASES\s*[:=].*?\[(.*?)\n\]", text, re.S)
    return re.findall(r'\(\s*"([^"]+)"', m.group(1)) if m else []


def phase_count() -> int:
    """Executable pipeline phases — from the PHASES registry, the authoritative list."""
    return len(phase_ids())


def max_single_phase() -> str:
    singles = [p for p in phase_ids() if re.fullmatch(r"[A-Z]", p)]
    return max(singles) if singles else "N"


def gotcha_max() -> int | None:
    nums = [int(n) for n in re.findall(r"^###\s+G(\d+)", _read(skill_dir() / "SKILL.md"), re.M)]
    return max(nums) if nums else None


def env_count() -> int:
    # Doctor Story 6.12: count the `environments` table's keys with tomllib, so an environment declared as its own
    # `[environments.<name>]` table counts too (the old line scan stopped at the first header after `[environments]`).
    # Kept in step with Doctor's `_env_count`: this script writes the baseline Doctor compares against. A manifest
    # that does not parse, or whose `environments` is not a table, raises here (Doctor reads both as unknown), so
    # `--write-baseline` never stamps a count it could not parse. An unreadable file still reads as "" (`_read`), as
    # it did before this story.
    envs = tomllib.loads(_read(REPO_ROOT / "pixi.toml")).get("environments", {})
    if not isinstance(envs, dict):
        raise ValueError(f"pixi.toml: `environments` is a {type(envs).__name__}, not a table")
    return len(envs)


def recipe_split() -> dict[str, int]:
    # Churny: changes constantly during the v0->v1 migration. Informational only, never gated.
    recipes = REPO_ROOT / "recipes"
    if not recipes.is_dir():
        return {"dirs": 0, "recipe_yaml": 0, "meta_yaml": 0}
    return {
        "dirs": len([p for p in recipes.iterdir() if p.is_dir()]),
        "recipe_yaml": len(list(recipes.glob("*/recipe.yaml"))),
        "meta_yaml": len(list(recipes.glob("*/meta.yaml"))),
    }


def ground_truth() -> dict:
    return {
        "skill_version": skill_version(),
        "schema_version": schema_version(),
        "mcp_tools": mcp_tool_count(),
        "atlas_phases": phase_count(),
        "gotcha_max": gotcha_max(),
        "pixi_envs": env_count(),
        "recipes_churny": recipe_split(),
    }


# -------------------------------------------------------------- sync baseline
# The baseline is the closed-loop anchor: it records the source-of-truth SURFACE the artifacts
# were last reconciled against, so the detector (now `factory.gather`) trips on ANY
# out-of-band change (BMAD or not), not just the specific counts the checks hardcode.
FINGERPRINT_KEYS = (
    "skill_version",
    "schema_version",
    "mcp_tools",
    "atlas_phases",
    "gotcha_max",
    "pixi_envs",
    "phase_ids",
)


def git_head() -> str | None:
    try:
        r = subprocess.run(
            ["git", "-C", str(REPO_ROOT), "rev-parse", "--short", "HEAD"], capture_output=True, text=True, timeout=10
        )
        return r.stdout.strip() or None
    except Exception:
        return None


def fingerprint() -> dict:
    gt = ground_truth()
    fp = {k: gt[k] for k in FINGERPRINT_KEYS if k in gt}
    fp["phase_ids"] = phase_ids()
    fp["git_head"] = git_head()
    return fp


# ----------------------------------------------------------------- doc parsing
def classify(path: Path, spec_companions: frozenset[Path] = frozenset()) -> str:
    """Filing-convention classifier -- hand-synced with ``factory.classify``, uncalled within this reduced file
    (its sole caller, `check_coverage`, moved to `sources/factory.py`). See the module docstring. A Spec's
    companion folder is read from the capability id map by factory's store adapter, which this standard-library
    script does not parse: a caller passes those folders as ``spec_companions``."""
    path = path if path.is_absolute() else REPO_ROOT / path
    if any(part in IGNORE_PARTS for part in path.parts):
        return "ignored"
    rel = _under(path, tier3_dir())
    if rel is not None:
        for pattern, cls in _TIER3_RULES:
            if pattern.fullmatch(rel):
                return cls
        return _classify_tier3_run_artifact(rel) or "UNKNOWN"
    rel = _under(path, tier3_dir().parent)
    if rel is not None:
        return _PROJECT_FOLDER_FILES.get(rel, "UNKNOWN")
    for name in planning_store.initiatives():
        folder = planning_store.initiative_dir(REPO_ROOT, name)
        rel = _under(path, folder)
        if rel is None:
            continue
        if name == STATION and rel in TRACKED_REL:
            return f"tracked:{TRACKED_CAT[rel]}"
        if path.parent in spec_companions and path.suffix == ".md":
            return "tracked:spec"
        # Ticket-tree match with sibling guard: hand-synced with ``factory.classify``
        # (Story 93.1 fix). A ``tracked:run-result`` file inside ``tickets/<epic>/tickets/``
        # is a run result only when its sibling ticket (stem without ``-result``) exists.
        _in_ticket_sub = bool(re.match(r"^tickets/[^/]+/tickets/", rel))
        for _pat, _cls in TICKET_TREE_SHAPES:
            if re.fullmatch(_pat.replace("{folder}", re.escape(folder.name)), rel):
                if _cls == "tracked:run-result" and _in_ticket_sub and not _has_result_sibling(path):
                    continue  # leaf slug ends in -result; fall through to the story-leaf row
                return _cls
        return next(
            (
                cls
                for pattern, cls in _CARRIED_INITIATIVE_RULES
                if pattern.fullmatch(rel)
            ),
            "UNKNOWN",
        )
    program = planning_store.store_root(REPO_ROOT)
    rel = _under(path, program)
    if rel is not None:
        return _match(PROGRAM_SHAPES, rel, program.name) or "UNKNOWN"
    return "UNKNOWN"


# ----------------------------------------------------------------------- fix
def _remaining_after_fix() -> list | None:
    """Re-gather the verdict install-free, for `--fix` to report what it
    couldn't auto-remediate. Returns `None` if `pyforge.doctor` can't be
    reached (never a silent 0 or a raw traceback)."""
    try:
        doctor_src = REPO_ROOT / "src" / "shared" / "packages" / "pyforge-doctor" / "src"
        if str(doctor_src) not in sys.path:
            sys.path.insert(0, str(doctor_src))
        from pyforge.doctor.models import DoctorStatus
        from pyforge.doctor.sources.factory import gather
    except ImportError:
        return None
    return [f for f in gather(REPO_ROOT) if f.status is DoctorStatus.FAIL]


def do_fix() -> list[str]:
    actions = []
    plan, impl = project_dir(), tier3_dir()
    if plan.is_dir():
        misplaced = list(plan.glob("sprint-change-proposal-*.md"))
        if misplaced:
            (plan / "change-history").mkdir(exist_ok=True)
            for p in misplaced:
                p.rename(plan / "change-history" / p.name)
                actions.append(f"moved {p.name} -> change-history/")
    if impl.is_dir():
        retros = list(impl.glob("retro-*.md"))
        if retros:
            (impl / "retros").mkdir(exist_ok=True)
            for p in retros:
                p.rename(impl / "retros" / p.name)
                actions.append(f"moved {p.name} -> retros/")
        for p in list(impl.iterdir()):
            if p.is_file() and p.suffix in STRAY_SUFFIXES:
                if _is_kept_tier3_artifact(p.relative_to(impl).as_posix()):
                    continue
                p.unlink()
                actions.append(f"removed stray {p.name}")
    return actions


# --------------------------------------------------------------------- output
def cmd_json() -> int:
    print(json.dumps(ground_truth(), indent=2))
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    g = ap.add_mutually_exclusive_group()
    g.add_argument(
        "--json", "--groundtruth", action="store_true", dest="json", help="print live ground-truth facts as JSON"
    )
    ap.add_argument(
        "--fix", action="store_true", help="apply safe mechanical remediations (archive moves, stray-file removal)"
    )
    ap.add_argument(
        "--write-baseline",
        action="store_true",
        help="stamp .sync-baseline.json to the current state (run after a reconciliation)",
    )
    args = ap.parse_args(argv)
    proj = project_dir()
    if not proj.is_dir():
        print(f"BMAD project not found at {proj} — nothing to do.", file=sys.stderr)
        return 0
    if args.json:
        return cmd_json()
    if args.write_baseline:
        baseline = baseline_path()
        baseline.parent.mkdir(parents=True, exist_ok=True)
        baseline.write_text(json.dumps(fingerprint(), indent=2) + "\n", encoding="utf-8")
        fp = fingerprint()
        print(f"baseline written: {_rel(baseline)} @ git {fp.get('git_head')} / skill v{fp.get('skill_version')}")
        return 0
    if args.fix:
        actions = do_fix()
        print("FIX applied:" if actions else "FIX: nothing to remediate.")
        for a in actions:
            print(f"  - {a}")
        # do_fix() only remediates the mechanical classes (archive moves,
        # stray-file removal) -- pin drift, coverage gaps, etc. still need
        # human/spec action. Re-check afterward instead of unconditionally
        # returning 0, matching the pre-Story-6.9 behavior of `cmd_check`.
        remaining = _remaining_after_fix()
        if remaining is None:
            print(
                "\ncould not re-check after fix (pyforge.doctor unavailable); "
                "run `python -m pyforge.doctor.sources bmad-drift` separately.",
                file=sys.stderr,
            )
            return 2
        if remaining:
            print(f"\n{len(remaining)} finding(s) remain after fix — not auto-fixable. See SYNC-RUNBOOK.md.")
            for f in remaining:
                print(f"  - [{f.check}] {f.message}")
            return 1
        print("\nOK: no findings remain after fix.")
        return 0
    print(
        "this script no longer computes the drift verdict -- run "
        "`python -m pyforge.doctor.sources bmad-drift` for that. Pass --json/"
        "--groundtruth, --fix, or --write-baseline for this script's "
        "remaining mutation/reporting surface.",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
