---
title: '117.46: The golden-path promotion runs beside the container smokes, and a gate publishes its record once they pass'
type: chore
ticket: 46
created: '2026-11-28'
status: done
story: 117-46-the-golden-path-promotion-runs-beside-the-container-smokes-and-a-gate-publishes-its-record-once-they-pass
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - '.github/workflows/platform-ci.yml'
  - 'docs/governance/ci-surfaces.yaml'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - docs/dreams/pyforge-steward.md
  - .github/workflows/platform-deploy.yml
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** on a push to `main`, Platform CI's `golden-path-promotion` declares `needs: container`, so it waits for both `container` legs. On the push of `b6572a4655` (run 46146997140) it started at +320 s, when `container (podman)` ended, then built its three images for 359 s, and ended the 713 s run; every other job had ended by +318 s. The dependency is a gate, not an input: the promotion builds and scans its own images. What must wait for the smokes is its record, the `golden-path-promotion` artifact that the operator's `platform-deploy` run downloads by run id.

**Approach:**
- `golden-path-promotion` drops `needs: container` and runs beside it. It keeps every step it has (the builds, the warden environment, the OSV database, the optional push, the record), and uploads its record as `golden-path-promotion-candidate`, kept one day.
- Its condition gains `vars.PAUSE_PLATFORM_CONTAINER_BUILDS != 'true'` on a push, as `container-dbgpt`'s has, so pausing the container builds still stops its builds; before, the skipped `container` skipped it.
- A new `golden-path-gate` job needs `container` and `golden-path-promotion`. It downloads the candidate and uploads it as `golden-path-promotion`, kept 30 days, the name `platform-deploy` reads. It has its own registry row (`trigger: main`), and `container`'s row names it as its transitive dependent.
- With `PLATFORM_CI_PUSH_REGISTRY` on (off today), the images are pushed before the smokes end. Nothing deploys them without the gated record, and `platform-deploy` refuses a digest the record does not name.

Ledger key: `117-46-the-golden-path-promotion-runs-beside-the-container-smokes-and-a-gate-publishes-its-record-once-they-pass`.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-175 / FR-49 (realized, no text change).
- No AD moves.

## Boundaries & Constraints

**Always:**
- `golden-path-promotion`, the artifact `platform-deploy` reads, exists only on a run whose `container` smokes passed.
- The promotion's steps, images, image IDs and record are unchanged.

**Never:**
- Never let the deploy read the candidate.

## Acceptance Criteria

**Given** a push to `main` or a dispatch with `jobs: all`
**When** Platform CI runs
**Then** `golden-path-promotion` starts with the other jobs, and `golden-path-gate` uploads `golden-path-promotion` after both `container` legs and the promotion pass
**And** a failed `container` leg leaves the run with no `golden-path-promotion` artifact

- **AC1 — The rule.** `ci_surface_gates.py --check` exits 0, and the promotion's tests (`test_golden_path_promotion_osv_db.py`, `test_platform_promotion_digest.py`, `test_pull_request_exempt_surfaces.py`) pass.
- **AC2 — A dispatched run.** Platform CI on this branch: the promotion starts within seconds of the run, the gate uploads `golden-path-promotion`, and the run ends well under 713 s.

</intent-contract>

## Criteria from v6 epics.md (Story 117.46)

As the operator waiting for `main` to go green after a merge,
I want the golden-path promotion to build and scan while the `container` smokes run, not after them,
So that a push to `main` stops waiting 320 s before the promotion starts.

**Type:** chore • **Effort:** S • **Deps:** 117.44 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-175 / FR-49 (realized, no text change); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `.github/workflows/platform-ci.yml` (`golden-path-promotion` loses `needs: container` and uploads a candidate; new `golden-path-gate`), `docs/governance/ci-surfaces.yaml` (the gate's row; `container`'s transitive dependent), `docs/reference/github-workflows.md` and the authored docs that cite the workflow (re-verified)
**Spec:** `planning-artifacts/specs/spec-117-46-the-golden-path-promotion-runs-beside-the-container-smokes-and-a-gate-publishes-its-record-once-they-pass.md`
**Given** `golden-path-promotion` needs `container`, so on the push of `b6572a4655` it started at +320 s and ended the 713 s run, though it builds its own images and only its record should wait for the smokes
**When** it runs beside `container`, honours `PAUSE_PLATFORM_CONTAINER_BUILDS` itself, and uploads its record as `golden-path-promotion-candidate`, and a new `golden-path-gate` job (needs `container` and `golden-path-promotion`) downloads it and uploads it as `golden-path-promotion`
**Then** the deploy's artifact still exists only on a run whose smokes passed, and the promotion's builds overlap the smokes
**And** `ci_surface_gates.py --check` exits 0, the registry carries the gate's row, and every test of the promotion job still passes
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-48` (FR-49). Restored on the evidence of `archive-v6/epics.md` line 8572, the archived Story 117.46's `**FR/AD:**` field: spec-pyforge-steward CAP-175 / FR-49 (realized, no text change); no AD moves
