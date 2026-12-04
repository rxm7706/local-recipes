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
All three are live and depended on today —
`_bmad-output/projects/pyforge-marshal/SYNC-RUNBOOK.md` and the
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
See _bmad-output/projects/pyforge-marshal/SYNC-RUNBOOK.md for the full re-sync procedure.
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
SKILL = REPO_ROOT / ".claude" / "skills" / "conda-forge-expert"
# The factory document set moved local-recipes -> pyforge-marshal on 2026-07-28: the
# placeholder project dissolved under Charter §5, and this doc set IS the factory rebuild
# spec, owned by Marshal via the regenerable-factory practice. TRACKED below uses paths
# RELATIVE to PROJ, so retargeting this one constant carried all of them (16
# today; was 17 before Story 30.2, 2026-09-06, retired the `project-context.md`
# row -- see `factory.py`'s mirrored `TRACKED`, this file's sync-of-record).
PROJ = REPO_ROOT / "_bmad-output" / "projects" / "pyforge-marshal"
PLAN = PROJ / "planning-artifacts"
IMPL = PROJ / "implementation-artifacts"
BASELINE = PROJ / ".sync-baseline.json"  # records the repo state artifacts were last reconciled against

Ver = tuple[int, int, int]

# Tracked pinned docs and their sync category -- kept for `classify()` below (its own
# `tracked:<category>` branch), not read by anything else in this reduced file.
TRACKED: list[tuple[str, str]] = [
    ("planning-artifacts/index.md", "living"),
    ("planning-artifacts/architecture.md", "living"),
    ("planning-artifacts/architecture-cf-atlas.md", "living"),
    ("planning-artifacts/architecture-conda-forge-expert.md", "living"),
    ("planning-artifacts/architecture-mcp-server.md", "living"),
    ("planning-artifacts/architecture-bmad-infra.md", "living"),
    ("planning-artifacts/integration-architecture.md", "living"),
    ("planning-artifacts/development-guide.md", "living"),
    ("planning-artifacts/deployment-guide.md", "living"),
    ("planning-artifacts/source-tree-analysis.md", "living"),
    ("planning-artifacts/project-overview.md", "living"),
    ("planning-artifacts/project-parts.json", "living"),
    ("planning-artifacts/PRD.md", "plan"),
    ("planning-artifacts/epics-regenerable-factory.md", "plan"),  # renamed on the move: marshal keeps its own epics.md
    ("planning-artifacts/implementation-readiness-report.md", "snapshot"),  # dated gate output, regenerated not pinned
    ("planning-artifacts/validation-report-PRD.md", "snapshot"),
]
TRACKED_CAT = dict(TRACKED)
TRACKED_REL = set(TRACKED_CAT)
CONFIG_FILES = {
    ".bmad-config.toml",  # config, not pin-synced — but must be accounted-for
    ".bmad-config.user.toml",
}  # layer 6 of the config merge; gitignored, per-user
IGNORE_PARTS = {"__pycache__"}

STRAY_SUFFIXES = {".patch", ".diff", ".bak", ".orig", ".tmp", ".rej"}

# Hand-synced with ``pyforge.doctor.sources.factory.TIER3_RUN_ARTIFACTS`` (Story 43.1),
# same rows in the same order (first match wins); the writer column lives there only.
# tests/scripts/test_bmad_drift_check_tier3_classify.py checks the two lists are equal and
# that the two classifiers agree on every sample path of the doctor meta-test's shape table
# and on the look-alikes.
_TIER3_RUN_ARTIFACT_PATTERNS: tuple[tuple[str, str], ...] = (
    # bmad-loop run records (journal.jsonl et al) — Tier-3, gitignored, written by
    # the engine per run. Never hand-edited and never pin-gated.
    (r"^implementation-artifacts/runs/[A-Za-z0-9._-]+/.*", "local:run-journal"),
    # A failed attempt's preserved uncommitted diff inside its dispatch run record: the
    # only copy, kept like the attempted-change patch. Before the `dispatch-runs/` row.
    (
        r"^implementation-artifacts/dispatch-runs/[A-Za-z0-9._-]+/failed/[A-Za-z0-9._-]+/changes\.patch",
        "local:failed-attempt",
    ),
    # Marshal single-story dispatch run records (session.log, dispatch-supervisor.log,
    # journal.jsonl) — the `dispatch-runs/` sibling of `runs/`.
    (r"^implementation-artifacts/dispatch-runs/[A-Za-z0-9._-]+/.*", "local:run-journal"),
    # Marshal `factory drain` campaign records — a third sibling.
    (r"^implementation-artifacts/fleet-drain-runs/[A-Za-z0-9._-]+/.*", "local:run-journal"),
    # The fleet-wide `factory drain` cycle lock, `fleet-drain-runs/campaign.lock`.
    (r"^implementation-artifacts/fleet-drain-runs/campaign\.lock$", "local:run-journal"),
    # Tier-3 story context, gitignored.
    (r"^implementation-artifacts/epic-\d+-context\.md", "local:sprint-feed"),
    # Tier-3 sprint feed (gitignored, local-only) — the program console's
    # dashboard-gen reads it; no pin gating.
    (r"^implementation-artifacts/sprint-status(-[a-z0-9-]+)?\.yaml", "local:sprint-feed"),
    # The dated `scripts/worktree_sweep.py --format json` record the operator saves
    # (2026-09-05, the sweep-verdicts shape).
    (r"^implementation-artifacts/worktree-verdicts-\d{4}-\d{2}-\d{2}\.json", "local:sweep-verdicts"),
    # --- added by Story 43.1: what a marshal dispatch worktree's Tier-3 store holds.
    (r"^implementation-artifacts/recall-feedback__[^/]+__[^/]+\.md", "local:recall-feedback"),
    (r"^implementation-artifacts/recall-feedback__[^/]+__[^/]+\.md\.query-ran", "local:recall-feedback"),
    (r"^implementation-artifacts/epic-\d+-continuity\.md", "local:sprint-feed"),
    (r"^implementation-artifacts/session-advisories/[A-Za-z0-9._-]+/.*", "local:run-journal"),
    # `marshal gate evaluate` without `--run-id`: sessions/<id>/gate-records/<story>/.
    (r"^implementation-artifacts/sessions/[A-Za-z0-9._-]+/.*", "local:run-journal"),
    (
        r"^implementation-artifacts/dispatch-runs-quarantine/(README[^/]*|[^/]+/.+)",
        "local:run-journal",
    ),
    # marshal Epic 113 (spec-pyforge-marshal:CAP-298): the EGM challenger's runs, reports and audits.
    (r"^implementation-artifacts/egm/.*", "local:run-journal"),
    (
        r"^implementation-artifacts/token-economy-benchmark-(?!per-layer-)[A-Za-z0-9._-]+\.json",
        "local:benchmark",
    ),
    (
        r"^implementation-artifacts/token-economy-benchmark-per-layer-[A-Za-z0-9._-]+\.json",
        "local:benchmark",
    ),
    # `bmad-build-auto-result-<slug-or-timestamp>.md` (a timestamp carries `T`/`Z`).
    (r"^implementation-artifacts/bmad-build-auto-result-[A-Za-z0-9._-]+\.md", "local:run-result"),
    # A blocked session's Tier-3-root attempted-change patch: the only copy, kept by --fix.
    (r"^implementation-artifacts/[^/]*attempted-change[^/]*\.patch$", "local:attempted-change"),
    # The operator's attended-smoke record, `agy-smoke-<story>-<date>.md` (2026-12-03, doctor Story 82.1).
    (r"^implementation-artifacts/agy-smoke-[a-z0-9-]+-\d{4}-\d{2}-\d{2}\.md$", "local:smoke-record"),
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


_VER_RE = re.compile(r"\*\*v(\d+)\.(\d+)\.(\d+)\*\*")


def _read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError:
        return ""


def _rel(path: Path) -> str:
    for base in (PROJ, REPO_ROOT):
        try:
            return path.relative_to(base).as_posix()
        except ValueError:
            continue
    return str(path)


# ---------------------------------------------------------------- ground truth
def skill_version() -> str | None:
    m = _VER_RE.search(_read(SKILL / "CHANGELOG.md"))
    return f"{m.group(1)}.{m.group(2)}.{m.group(3)}" if m else None


def schema_version() -> int | None:
    m = re.search(r"SCHEMA_VERSION\s*=\s*(\d+)", _read(SKILL / "scripts" / "conda_forge_atlas.py"))
    return int(m.group(1)) if m else None


def mcp_tool_count() -> int:
    return _read(REPO_ROOT / ".claude" / "tools" / "conda_forge_server.py").count("@mcp.tool")


def phase_ids() -> list[str]:
    """Top-level + sub phase IDs from the PHASES registry, e.g. ['B','B.5',...,'O','P',...]."""
    text = _read(SKILL / "scripts" / "conda_forge_atlas.py")
    m = re.search(r"PHASES\s*[:=].*?\[(.*?)\n\]", text, re.S)
    return re.findall(r'\(\s*"([^"]+)"', m.group(1)) if m else []


def phase_count() -> int:
    """Executable pipeline phases — from the PHASES registry, the authoritative list."""
    return len(phase_ids())


def max_single_phase() -> str:
    singles = [p for p in phase_ids() if re.fullmatch(r"[A-Z]", p)]
    return max(singles) if singles else "N"


def gotcha_max() -> int | None:
    nums = [int(n) for n in re.findall(r"^###\s+G(\d+)", _read(SKILL / "SKILL.md"), re.M)]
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
def classify(path: Path) -> str:
    """Filing-convention classifier -- carried verbatim, uncalled within
    this reduced file (its sole caller, `check_coverage`, moved to
    `sources/factory.py`). See the module docstring."""
    rel = _rel(path)
    if any(part in IGNORE_PARTS for part in path.parts):
        return "ignored"
    if rel in CONFIG_FILES:
        return "config"
    if rel == ".sync-baseline.json":
        return "baseline"
    if rel == "SYNC-RUNBOOK.md":
        return "runbook"
    if rel in TRACKED_REL:
        return f"tracked:{TRACKED_CAT[rel]}"
    if rel.startswith("planning-artifacts/change-history/"):
        return "archive:change-history"
    # --- the 6.10 sharded station shape -------------------------------------
    # Added 2026-07-28 when this detector was retargeted from the dissolved
    # `local-recipes` placeholder onto `pyforge-marshal`. It had only ever seen one
    # project's shape; a station carries its OWN chain artifacts too — sharded PRD and
    # architecture run folders, per-chain epics, briefs, upstream reports. Fourteen files
    # landed as `uncovered` on the first run, which is the coverage rule working: an
    # unclassified file is a hole, not a pass.
    if re.fullmatch(r"planning-artifacts/prds/prd-[a-z0-9-]+-\d{4}-\d{2}-\d{2}/[A-Za-z0-9._-]+", rel):
        return "tracked:plan"  # bmad-prd run folder: prd.md + memlog + reviews
    if re.fullmatch(r"planning-artifacts/architecture/architecture-[a-z0-9-]+-\d{4}-\d{2}-\d{2}/.*", rel):
        return "tracked:plan"  # bmad-architecture run folder (incl. reviews/)
    if re.fullmatch(r"planning-artifacts/briefs/brief-[a-z0-9-]+-\d{4}-\d{2}-\d{2}/[A-Za-z0-9._-]+", rel):
        return "tracked:plan"
    if re.fullmatch(r"planning-artifacts/epics(-[a-z0-9-]+)?\.md", rel):
        # The station's own epics.md, plus chain-scoped epics-<slug>.md for chains that
        # moved in under Charter §5 (the destination keeps its own epics.md).
        return "tracked:plan"
    if re.fullmatch(r"planning-artifacts/product-brief-[a-z0-9-]+\.md", rel):
        return "tracked:plan"
    if re.fullmatch(r"planning-artifacts/research/[A-Za-z0-9._-]+\.md", rel):
        return "archive:research"  # undated research + briefs filed under research/
    if re.fullmatch(r"planning-artifacts/upstream-report-[a-z0-9-]+\.md", rel):
        return "archive:change-history"  # frozen upstream defect report
    if re.fullmatch(r"planning-artifacts/implementation-readiness-report-\d{4}-\d{2}-\d{2}\.md", rel):
        # A dated re-run of the readiness gate alongside the undated TRACKED one (line ~84).
        # Not pin-gated by this rule, same as sharded prd/arch/epics — a future re-run needs
        # no new TRACKED entry to stay covered.
        return "tracked:snapshot"
    if rel == "planning-artifacts/README.md":
        return "tracked:living"
    # --- shapes that landed as `uncovered` on 2026-08-08 ----------------------
    # Same lesson as the 6.10 sharding block above: an unclassified file is a hole,
    # not a pass. These eleven were the standing HARD findings that made
    # test_bmad_artifacts_integrity red.
    if rel == "README.md":
        # The station's own README (`# PyForge Station: <slug>`) — hand-maintained
        # orientation for the project dir, sibling of planning-artifacts/README.md.
        return "tracked:living"
    if rel == "planning-artifacts/specs/README.md":
        # The story-spec index that documents the tracked/durable spec convention
        # (specs survive worktree teardown). Hand-authored prose, not pin-gated.
        return "tracked:living"
    if rel == "planning-artifacts/test-architecture.md":
        # bmad test-architecture output — a chain artifact alongside prd/architecture,
        # so it classifies with them rather than earning its own category.
        return "tracked:plan"
    if rel == "planning-artifacts/upstream-register.json":
        # Marshal's hand-curated register of upstream bmad-loop gaps + workarounds
        # (FR-58/AD-2), read by `marshal upstream`. Curated data, so git review — not
        # a version pin — decides content changes.
        return "tracked:register"
    if re.fullmatch(r"implementation-artifacts/epic-\d+-retro-\d{4}-\d{2}-\d{2}\.md", rel):
        # Dated per-epic retros written at the implementation-artifacts ROOT. The
        # pre-existing rule only matched the retros/ subdir, so these fell through.
        return "archive:retros"
    if re.fullmatch(r"planning-artifacts/prfaq-[a-z0-9-]+(-distillate)?\.md", rel):
        # PRFAQ kill-test records + distillates (bmad-prfaq): frozen stress-test
        # outputs — no pin gating.
        return "archive:prfaq"
    if re.fullmatch(r"planning-artifacts/campaign-[a-z0-9-]+-\d{4}-\d{2}-\d{2}\.md", rel):
        # Campaign records (a dated, program-scale effort across many projects —
        # e.g. the 2026-07-25 spec-completion campaign): frozen after the campaign
        # closes, like a retro. Historical account, so no pin gating.
        return "archive:campaign"
    if re.fullmatch(r"planning-artifacts/research/[a-z0-9-]+-research-\d{4}-\d{2}-\d{2}\.md", rel):
        # Research reports (bmad-domain/market/technical-research skills, plus
        # backfilled distillations): dated point-in-time snapshots — never
        # re-grounded, so no pin gating.
        return "archive:research"
    if re.fullmatch(r"planning-artifacts/specs/spec-[a-z0-9-]+/[A-Za-z0-9._-]+\.md", rel):
        # bmad-spec output folders: SPEC.md (the Spec) + append-only .memlog.md
        # + companions. The memlog is the decision-of-record and SPEC.md re-derives
        # from it (never hand-patched), so no pin gating here.
        return "tracked:spec"
    if re.fullmatch(r"planning-artifacts/specs/spec-[a-z0-9-]+\.md", rel):
        # FLAT spec files directly under specs/ — the rule above only matched spec
        # FOLDERS, so a flat one fell through to UNKNOWN and failed coverage. Two
        # real shapes live here: per-story specs (the durable Tier-2 home) and
        # standalone effort specs such as the 2026-07-26 code-audit remediation
        # record. Both are tracked, hand-authored, and not pin-gated.
        return "tracked:spec"
    if rel.startswith("implementation-artifacts/retros/"):
        return "archive:retros"
    if rel.startswith("planning-artifacts/retros/"):
        # The TRACKED home for retrospectives, and where all seven other stations
        # already kept theirs. Added 2026-09-07 (Story 32.3): marshal's four epic
        # retros lived in gitignored implementation-artifacts/, so they were absent
        # from every clone and one worktree teardown from the loss that cost
        # pyforge-warden 13 story specs. Promoting them surfaced the gap -- this
        # detector only ever scanned pyforge-marshal, which was the one station
        # that had no planning-artifacts/retros/ directory to classify.
        return "archive:retros"
    if rel == "implementation-artifacts/deferred-work.md":
        return "tracked:deferred"
    if re.fullmatch(r"planning-artifacts/rekey-\d{4}-\d{2}-\d{2}\.md", rel):
        # A fold PR's re-key map (doctor Story 25.3, spec-one-chain-per-station CAP-3(g)):
        # `old-key -> new-key` lines that sprint-ledger-sync --rekey and the ledger-regression /
        # story-status verdicts read so a renumbered `done` row moves as `done`. Dated in its
        # filename (AGENTS.md § Dates), hand-authored once per fold, never pin-gated. Found
        # 2026-09-16 on the marshal pilot (PR #1389): the first re-key map ever written reddened
        # bmad-drift `uncovered` because 25.3 shipped the readers but no classification rule.
        return "tracked:plan"
    if rel == "planning-artifacts/deferred-work-ledger.md":
        # The DURABLE twin of the Tier-3 ledger above, promoted 2026-07-29 because
        # bmad-loop's follow-up-review damping refiles into the gitignored one. Hand-authored
        # and not pin-gated: entries are dated in their own bodies, and the file is
        # deliberately a copy whose curation lags — a version pin would report drift on
        # every skill bump for a document that tracks stories, not the skill surface.
        return "tracked:deferred"
    if rel == "planning-artifacts/marshal-policy.toml":
        # Marshal's PROJECT-POLICY layer -- the middle tier of AD-16's
        # defaults -> project -> flags chain, added 2026-07-30. Tracked on
        # purpose: it is the governed SOURCE the gitignored, derived
        # `.bmad-loop/policy.toml` is rendered from (AD-12/AD-35), so a fresh
        # clone or a newly provisioned loop home can reproduce its harness
        # policy. Hand-authored and not pin-gated -- it carries a station's
        # verify command and gate posture, which track that project's own
        # surface rather than the skill's.
        return "tracked:marshal-policy"
    if rel == "planning-artifacts/fleet-drain-queue.yaml":
        # Marshal's OPTIONAL fleet-drain order-override / skip-policy file
        # (pyforge.marshal.core.dispatch_fleet.QUEUE_CONFIG_FILENAME), added
        # 2026-08-30 by the atlas workbook-retirement course correction. Tracked
        # on purpose: it is the one place a station's cross-story dependency
        # order is made explicit to `marshal factory drain`, which otherwise
        # walks the tracked ledger in story-key order. Hand-authored and not
        # pin-gated -- it tracks a station's backlog, not the skill surface.
        return "tracked:marshal-queue"
    if rel == "planning-artifacts/sprint-status-ledger.yaml":
        # The DURABLE twin of the Tier-3 sprint feed above, promoted 2026-07-30 for
        # the same reason as deferred-work-ledger.md: implementation-artifacts/ is
        # gitignored wholesale, so the only record that a story finished was
        # invisible to CI, which is why the console's deploy-time render had to
        # reconstruct DONE from commit subjects — and why it broke when squash
        # merging left a bmad-loop merge subject unreachable from main.
        # GENERATED by scripts/promote_sprint_status.py (`sprint-ledger-sync`) and
        # read by pyforge.doctor.sources.fleet_scan:apply_tracked_ledger; freshness is
        # enforced against the Tier-3 feed by the drift verdict, not by a version
        # pin — it tracks stories, not the skill surface.
        return "tracked:sprint-ledger"
    if re.fullmatch(r"implementation-artifacts/spec-.*\.md", rel):
        return "tracked:spec"
    tier3_cls = _classify_tier3_run_artifact(rel)
    if tier3_cls is not None:
        return tier3_cls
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
    if PLAN.is_dir():
        misplaced = list(PLAN.glob("sprint-change-proposal-*.md"))
        if misplaced:
            (PLAN / "change-history").mkdir(exist_ok=True)
            for p in misplaced:
                p.rename(PLAN / "change-history" / p.name)
                actions.append(f"moved {p.name} -> change-history/")
    if IMPL.is_dir():
        retros = list(IMPL.glob("retro-*.md"))
        if retros:
            (IMPL / "retros").mkdir(exist_ok=True)
            for p in retros:
                p.rename(IMPL / "retros" / p.name)
                actions.append(f"moved {p.name} -> retros/")
        for p in list(IMPL.iterdir()):
            if p.is_file() and p.suffix in STRAY_SUFFIXES:
                rel = _rel(p)
                if _is_kept_tier3_artifact(rel):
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
    if not PROJ.is_dir():
        print(f"BMAD project not found at {PROJ} — nothing to do.", file=sys.stderr)
        return 0
    if args.json:
        return cmd_json()
    if args.write_baseline:
        BASELINE.write_text(json.dumps(fingerprint(), indent=2) + "\n", encoding="utf-8")
        fp = fingerprint()
        print(f"baseline written: {_rel(BASELINE)} @ git {fp.get('git_head')} / skill v{fp.get('skill_version')}")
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
