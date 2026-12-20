---
title: "Story 8.7: The promoter learns to copy already-identified-but-untracked entries too"
type: feature
ticket: 7
created: "2026-08-28"
status: done
recovery_tier: 3
recovery_source: "epics.md"
recovery_date: "2026-09-18"
---

<!-- MINTED 2026-09-18 from epics.md Intent + ACs (Story 8.7). No Tier-3 draft was
     present under planning-artifacts/specs/ as spec-<ledger-key>.md. -->

## Intent

Close the gap Story 8.6 named as future work: an entry that already carries a real `DW-*`
id in Tier-3 but has no tracked twin was never touched by any tool —
`deferred_work_promote.py`'s `orphans = [e for e in entries if e.id is None]` filter
excluded it by design (Stories 8.1–8.4 scope).

Two live bugs surface before the real run: (a) `Tier3Shape.IDENTIFIED_PLAIN` entries
(bmad-loop harvest-damping and follow-up-review-budget) carry no `summary:` field — the
blank-summary guard hard-aborts the whole project batch on just one (would have blocked
5 of 8 projects). Fix: exclude on blank/whitespace-only summary, regardless of origin.
(b) untracked-membership used a loose `DW-` token harvest over raw tracked text, so a
prose mention classified an id as already tracked and permanently skipped. Fix: check
real `### DW-*:` headers.

**FR/AD:** FR-15 (`spec-deferred-work-visibility`, DOCTOR-CAP-47)
**Deps:** S-8.6
**Surface:** `scripts/deferred_work_promote.py` (`_promote_project`, `_format_promoted_entry`,
`_describe_counts`), `tests/scripts/test_deferred_work_promote.py`

## Acceptance Criteria

- **Given** an already-identified Tier-3 entry whose id is not yet a real `### DW-*:`
  header anywhere in the tracked ledger, **When** `--fix` runs, **Then** it promotes
  verbatim under its own id (no minting), folded into the same batch/validate/write
  pipeline orphans already use — one combined message, one combined atomic write.
- **Given** the fixed tool run for real, **When** it processes the live fleet, **Then**
  blank-summary entries are excluded (not whole-batch abort) and membership is decided
  by real `### DW-*:` headers, not a loose `DW-` token harvest.

## Delivery Record

From `epics.md` Outcome (2026-08-28). Two-round adversarial review (isolated `tmp_path`
fixtures). Fleet-wide `--fix`, all 8 projects, zero `ABORTED`, zero duplicate ids:
atlas +5, doctor +25, marshal +12, mason +12, steward +11 (65 total);
herald/scribe/warden clean no-ops. Baseline correctly untouched (0 orphans freshly
promoted — restamp trigger stays "at least one orphan actually landed in `to_write`").

**Bounded:** combined detector count drops from 70 to 5 (atlas `DW-6`, scribe `DW-1..4`)
— spec-frontmatter fingerprint drift. Reconciling a stale-fingerprint Tier-3 reference
against its already-promoted twin is future work, not claimed here.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` — expected: pass (station verify
  suite; contract mint, no new per-story claim).

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** landed on `main` as `754b21ea86` (2026-08-28, "fix(doctor 8.7): promoter learns to copy already-identified-but-untracked entries"); also `4abc3e0e68` (2026-08-26, "Record Story 8.7 as done in the tracked epics and spec."). Ledger row `8-7-the-promoter-learns-to-copy-already-identified-but-untracked-entries-too: done`.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/deferred-work-ledger.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/deferred-work-ledger.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/specs/spec-deferred-work-visibility/SPEC.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/sprint-status-ledger.yaml`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/deferred-work-ledger.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/deferred-work-ledger.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md`, `scripts/deferred_work_promote.py`, `tests/scripts/test_deferred_work_promote.py`
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 8.7)

**Type:** feature • **Effort:** M • **Deps:** S-8.6 • **FR/AD:** FR-15 (spec-deferred-work-visibility, DOCTOR-CAP-47)
**Surface:** `scripts/deferred_work_promote.py` (`_promote_project`, `_format_promoted_entry`,
`_describe_counts`), `tests/scripts/test_deferred_work_promote.py`
**Note:** closes the gap Story 8.6's own closing note named as future work: an entry that
already carries a real `DW-*` id in Tier-3 but has no tracked twin was never touched by any
tool — `deferred_work_promote.py`'s `orphans = [e for e in entries if e.id is None]` filter
excluded it by design (Story 8.1-8.4's own stated scope).
**Given** an already-identified Tier-3 entry whose id is not yet a real `### DW-*:` header
anywhere in the tracked ledger **When** `--fix` runs **Then** it promotes verbatim under its own
id (no minting), folded into the SAME batch/validate/write pipeline orphans already use — one
combined message, one combined atomic write.
**Given** the fixed tool run for real **When** it processes the live fleet **Then** two real
bugs surface before the run ever touches real data, both caught by this story's own adversarial
review: (a) `Tier3Shape.IDENTIFIED_PLAIN` entries (bmad-loop's harvest-damping AND
follow-up-review-budget outputs, two independently-emitted shapes) carry no `summary:` field —
the pre-existing blank-summary guard hard-aborts the WHOLE project batch on just one, not merely
excludes it; live-confirmed this would have blocked 5 of 8 projects' entire batches (not just the
2 the first review pass found — a follow-up dry check across all 8 projects, run AFTER the first
review's fix landed, found the SAME bug under a second, independently-emitted origin value on 3
more projects). Fixed by generalizing the exclusion from "origin starts with spec-deferred" to
"blank/whitespace-only summary", regardless of origin. (b) the untracked-membership check used a
LOOSE `DW-`-shaped token harvest over the tracked ledger's raw text (matching a bare prose
mention, not just a real header) — reproduced live: an id merely referenced in someone else's
text was silently classified "already tracked" and permanently skipped, no warning, the exact
"silently never promoted" failure class this story exists to close. Fixed by checking real
`### DW-*:` headers instead.
**Status:** done

**Outcome (2026-08-28).** Two rounds of 2-agent adversarial review (round 1: general correctness
+ live fleet-safety, both isolated to `tmp_path` fixtures per explicit instruction, no repeat of
Story 8.6's own concurrent-writer incident; round 2: not re-reviewed, self-verified via a direct
read-only dry simulation against all 8 real projects after generalizing the blank-summary fix,
confirming zero remaining blank summaries and zero in-batch duplicate summaries anywhere before
running `--fix` for real) found and fixed one HIGH (independently reproduced by both round-1
reviewers) and one MEDIUM, both above, plus a real gap the round-1 reviews did not catch (the
`review-budget-followup` origin, found only by a broader post-fix fleet-wide dry check). Real
fleet-wide `--fix` run, all 8 projects, one clean pass, zero `ABORTED` outputs, zero duplicate
ids (heading-count-added matches promotion-count exactly per project): atlas +5, doctor +25,
marshal +12, mason +12, steward +11 already-identified entries promoted (65 total);
herald/scribe/warden clean no-ops (everything already tracked). Baseline correctly untouched
(0 orphans freshly promoted this run — the trigger stays scoped to "at least one orphan actually
landed in `to_write`", unchanged from Story 8.4's own intent, confirmed by a round-1 reviewer).
**Explicitly bounded:** `deferred-work-check`'s combined `tier3-only-deferral`/
`tier3-entry-unidentified` count drops from 70 to **5** (atlas `DW-6`, scribe `DW-1..4`) — traced
to spec-frontmatter fingerprint drift (the underlying finding was edited after the original
Tier-3 harvest, so the LIVE spec now derives a different fingerprint for the byte-identical
summary text than the one embedded in the stale Tier-3 bullet; `deferred_work_intake.py`
confirms it already promoted the current version under the new fingerprint). Reconciling a
stale-fingerprint Tier-3 reference against its own already-promoted twin is a fingerprint-
algorithm or fuzzy-matching design question — named as a future capability, not claimed resolved
by this story.
