---
title: '156.4: platform-ci-local reclaims a Postgres left by an older preflight scratch'
type: 'fix'
created: '2026-11-29'
status: 'ready-for-dev'
story: 156-4-platform-ci-local-reclaims-a-postgres-left-by-an-older-preflight-scratch
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'scripts/platform-ci-local.sh'
  - 'src/shared/packages/pyforge-steward/tests/unit/test_platform_ci_local_killed_holder.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-156-4-platform-ci-local-reclaims-a-postgres-left-by-an-older-preflight-scratch.md'
context:
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md
  - docs/dreams/pyforge-steward.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** The port step half-exists (gap analysis section 3, item 5): Story 125.1 refuses a busy port, and the gap is a leftover from an older `pyforge-preflight-*` scratch dir. Widen the predicate; never kill by port alone.

**Approach:** In `_is_our_postgres`, accept a `-D` under `${TMPDIR:-/tmp}/pyforge-preflight-*` or `~/.cache/pyforge-preflight-tmp/pyforge-preflight-*` (the roots Story 155.2 leaves), owned by the current user, when no live preflight's lock names that directory. Extend the existing killed-holder test, failing first.

Ledger key: `156-4-platform-ci-local-reclaims-a-postgres-left-by-an-older-preflight-scratch`. Type / Effort / Deps: fix / S / —. Flag: none (`type: fix`, `spec-feature-flag-governance` Q1).

### Living CAP citations

- spec-pyforge-steward CAP-175 (the preflight answers; Story 125.1's port refusal, which this widens), realized with no text change; no AD moves.

## Boundaries & Constraints

**Always:**
- Kill only a Postgres whose data directory is a preflight scratch of this user.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never kill by port alone.
- Never touch a Postgres on port 5433 (scribe's shared cluster).
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** `_is_our_postgres` (`scripts/platform-ci-local.sh:297`) reclaims only a Postgres whose `-D` is this run's `WORK`, and `_refuse_port_in_use` (`:288`) refuses a busy port, so a Postgres left under an older `pyforge-preflight-*` scratch dir blocks every later run
**When** the predicate also recognises a Postgres whose `-D` lies under any `pyforge-preflight-*` scratch dir (the prefix at `preflight.py:62`) of this user, whose directory is no longer held by a live preflight
**Then** a unit test with a planted leftover under an older scratch dir shows it reclaimed and the run started, and one whose `-D` lies elsewhere is still refused
**And** a process is never killed by its port alone, and steward's suites pass

- **AC1 — The leftover is reclaimed, a stranger is not.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit -q -k platform_ci_local
  ```

- **AC2 — Steward's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-test
  ```

- **AC3 — Steward's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-live-test
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward CAP-175 (realized, no text change); no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-29 entry "the gates bind every machine and every PR, and the Cursor pilot runs under them".
- Rulings: the operator's rulings of 2026-11-29, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (its section 6 names this item and its done-criteria).
- Epic: Epic 156, minted with this story.
- Ledger key: `156-4-platform-ci-local-reclaims-a-postgres-left-by-an-older-preflight-scratch`.
- Landing: branch `harness-parity-gates`, one PR for Phases 1 and 2 (rulings D5 and D25); one writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-29: minted in the planning commit of branch `harness-parity-gates` from the station Dream's entry of that date and the operator's rulings it names. Status `draft` until the operator's planning review (ruling D4, Step 2) approves the chain; nothing is implemented.
- 2026-11-29: Step 2 planning review (a session that did not plan; the operator's word "Fix all 19" in that session; ruling D29 for the Cursor MCP config): the binding moves from CAP-152 (no station code assumes the `local-recipes` environment) to CAP-175, the capability under which Story 125.1 added the port refusal this widens.
- 2026-11-29: the operator approved the chain at the Step 2 planning review ("Chain approved", after the review fixes of commit c271e119fb); status `ready-for-dev`. The ledger key stays `backlog`: the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4).
