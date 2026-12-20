---
title: "134.2: the burn-down's quick fixes"
type: bugfix
ticket: 2
created: '2026-11-29'
status: done
difficulty: 'medium'
story: 134-2-the-burn-down-s-quick-fixes
spec: spec-pyforge-marshal
surface:
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/deferred-work-ledger.md
  - src/shared/packages/pyforge-core/src/pyforge/core/
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/
  - src/shared/packages/pyforge-core/tests/unit/
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/
  - src/shared/packages/pyforge-marshal/tests/unit/
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land_finalize/
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/verbs/
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/prds/prd-pyforge-marshal-2026-07-25/
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/
  - scripts/
  - tests/scripts/
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/
  - src/shared/packages/pyforge-core/tests/meta/
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/ports/
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/mcp/
  - docs/reference/
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/schemas/
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_supervisor/
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/apply/
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/detect/
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/plan/
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/supervisor/
  - src/shared/packages/pyforge-marshal/tests/integration/
  - src/shared/packages/pyforge-marshal/tests/
  - src/shared/packages/pyforge-marshal/tests/meta/
  - src/shared/packages/pyforge-steward/src/pyforge/steward/
  - src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/
  - tests/packaging/
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-134-2-the-burn-down-s-quick-fixes.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - docs/dreams/pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** The 2026-11-29 triage lists 118 marshal deferred-work rows as quick fixes, sorted with the worst first. They are still open. Each is a fix under the capability its row already names.

**Approach:** Re-read each row and confirm it is still real. Make the smallest change that fixes it, and add or extend a test that fails before the change when the fix is code. Mark the row `resolved` with a resolution line dated 2026-11-29. A fix bigger than about 30 lines, or one that needs a ruling, a governance file, a Spec text change or an outward act, stays open and is named in this spec's Spec Change Log.

Ledger key: `134-2-the-burn-down-s-quick-fixes`. Type / Effort / Deps: fix / medium / none.

### Living CAP citations

- Each row's own capability, realized with no text change. This story mints no capability.
- No flag: under `spec-feature-flag-governance` Q1 a `fix` needs none.

## Boundaries & Constraints

**Always:** confirm a closure against the evidence the row names; keep `location:` byte-identical; read a verdict from the command's exit code.

**Never:** hand-edit `SPEC.md` or `sprint-status-ledger.yaml`; close a row the evidence does not support; take on a fix that needs a ruling, a governance file, a Spec text change or an outward act.

</intent-contract>

## Acceptance Criteria

- **AC1 — each fix is still real, or it stays open.** A row the tree no longer shows is named in the Spec Change Log and is not rewritten to look fixed.
- **AC2 — a code fix has a test that failed first.** The test covers the row's evidence and passes after the change.
- **AC3 — the ledger says so.** A fixed row is `resolved` with `resolution: 2026-11-29 — fixed: <what> (deferral burn-down, Story 134.2)`, and its `location:` is unchanged.
- **AC4 — the station is green.** `pixi run -e pyforge-marshal pyforge-marshal-test`, `pyforge-marshal-live-test` and `pixi run -e pyforge-guild lint-types` exit 0. A change under `src/platform/` also runs `platform-ci-local -- --test`.

## Verification

**Commands:**
- `pixi run -e pyforge-marshal pyforge-marshal-test` -- expected: exit 0.
- `pixi run -e pyforge-marshal pyforge-marshal-live-test` -- expected: exit 0.
- `pixi run -e pyforge-guild lint-types` -- expected: exit 0.

## Spec Change Log

- 2026-11-29: minted from the station Dream's entry "the deferral burn-down closes what is done and fixes what is small" and the operator ruling of the same date ("closures + all 327"). No row is closed and no fix is made in the chain commit.
- 2026-11-29: DW-5-8-2's pid guard landed; start-time corroboration on the status path stays open. The rest of the 118 stay open.
- 2026-11-29: landed the landing-base scope diff, the missing-cwd process error, the file-vs-directory create message, the negative lock timeout, and the epics/doctor wording rows named in this batch. The rest stay open.
- 2026-11-29: the resolver guard uses the posix path, Story 28.15's title and warning match the shipped default, and architecture-bmad-infra records the refusal to retire FR-129 and FR-132. The rest stay open.
- 2026-11-29: fleet-scan progress from the board goes to stderr. The rest stay open.
- 2026-11-29: a failed promotion commit does not count the key as promoted, so the tracked-spec step still runs. The rest stay open.
- 2026-11-29: a merge-subject template without exactly one {key} falls back to the default in both doctor readers. The rest stay open.
- 2026-11-29: a branch shape matches its station and dispatch prefix in any case. The rest stay open.
- 2026-11-29: a failed fsync after an append is FsSyncError, and the line stays written. The rest stay open.
- 2026-11-29: whitespace-only commands are rejected, writer ids are at most 64 characters, a leading BOM still parses, and the stale egress and supervisor wording is corrected. The rest stay open.
- 2026-11-29: a repeated JSON key quarantines, an unknown home is prefixed [UNKNOWN], and the text gate report lists the spec binding. The rest stay open.
- 2026-11-29: a non-canonical journal story quarantines, and the max_parallel citation says bmad_loop through 0.12. The rest stay open.
- 2026-11-29: Infinity and NaN are refused on the journal read and write paths. The rest stay open.
- 2026-11-29: a missing project directory is named, an unmeasured detector has its own warning, the detector arguments are explicit, and a failed commit unstages its paths. The rest stay open.
- 2026-11-29: a bad dispatch slug returns before any command, the scope check carries the policy surface, MARSHAL_REPO_ROOT names the checkout, and the supervisor log path is documented. The rest stay open.
- 2026-11-29: the supervisor still asks whether it should exit, and both answers leave with status 0. The rest stay open.
- 2026-11-29: the index and the architecture listing say the project-context rulebooks are retired. The rest stay open.
- 2026-11-29: the planning help text takes its defaults from cap5_defaults. The rest stay open.
- 2026-11-29: an interrupt during restore names the paths already unrestorable, the coverage-gate slugs match the script, a nudge fits in one tick, and a squash subject yields no story key. The rest stay open.
- 2026-11-29: an import of build counts as the python-build engine. The rest stay open.
- 2026-11-29: the wire-store ignore paths come from the packaged claude wrapper. The rest stay open.
- 2026-11-29: a negative clock advance is refused, and creating a mock worktree clears a prior delete. A shared push id stays out because nothing reads it. The rest stay open.
- 2026-11-29: the cutover ledger reads HEAD through pyforge.core.process. The rest stay open.
- 2026-11-29: the four _Unevaluable classes subclass PyforgeError and leave the shrink pin. The rest stay open.
- 2026-11-29: a policy serialization failure raises HarnessPolicyWriteError, a rebase merge omits the subject, and top_level_verbs is the parser registry. The rest stay open.
- 2026-11-29: a gate verdict is named project-scoped, and a dot-form journal key shares its sid with the hyphen form. The rest stay open.
- 2026-11-29: FoldResult gains no line count. Nothing reads one. The rest stay open.
- 2026-11-29: a non-positive pid is already refused. Start-time corroboration on the status path stays a follow-up on this story. The rest stay open.
- 2026-11-29: issue 701 is closed in the upstream note, and the register stays open so the FR-189 workaround is not flagged for removal. The rest stay open.
- 2026-11-29: a fold view must be the same entry object, a quarantine finding is capped, and the supervisor test home is under the system temp dir. The rest stay open.
- 2026-11-29: abandonment journals retry a colliding run id, the batch-pr warning drops the idempotence reassurance, reconciliation notes are named constants, and the dead verify-refusal assignment in the live branch is gone. The rest stay open.
- 2026-11-29: kit paths stay outside the manifest never-write globs, and a two-state flag failure names the test shape. The rest stay open.
- 2026-11-29: archived dreams are dated, a wire journal names its wrapper, a first-seen verify refusal clears once, a retirement proposal carries its evidence, and both spellings of a ledger key advance. The rest stay open.
- 2026-11-29: an already-landed wave whose open PR targets another base says so. The rest stay open.
- 2026-11-29: kit apply locks the home, a later dispatch clears a refused block, a cycle outcome records its findings, resume refuses a live engine, a bad follow-up source_spec is counted, the project-slug check is public and computed once, and a duplicated ledger line is rewritten too. The rest stay open.
- 2026-11-29: a configured origin notes a skipped push route, compose findings stay on the context, the inert stuck-land disjunct is gone, a verification head must match before and after, a non-claude output adapter is reported, and an escaping fingerprint path is not read. The rest stay open.
- 2026-11-29: a redacted record is durable, a label that does not apply is its own warning, a stale pack is reported, an unpushed branch is named, and a rolled-back apply removes the directories it created. The rest stay open.
- 2026-11-29: the feed rolls a finished epic, an opted-out hybrid that will not parse is skipped, policy.toml and _bmad/skf/** match the shipped manifest, and the real-git, run_update, budget, landing, and sweep tests the remaining rows named are in place. The marshal quick-fix list from this burn-down is closed.
- 2026-11-29: status done. The station's quick-fix list is closed.
- 2026-11-29: final state after an independent audit of the branch. Reopened: DW-FU-53-3 (the supervisor's two identical return arms are main's again; collapsing them made the tick spin) and DW-FU-28-3-14 (the adapter now reaches `kit_checks` through `run_preflight`, but that adapter is always the template's `claude`, so the finding cannot fire yet). Fixed again: DW-FU-28-18-3 (a refused story's block cleared on a BLOCKED row and flapped; only DISPATCHED or DRAINED clear it), DW-FU-28-3-10 (a lock timeout is a FAILED KitResult, never a raise), DW-FU-4-1-5 (fixed here, not a duplicate of DW-5-9-4), DW-marshal-82-13-3 (MarkerError is caught too). DW-FU-3-2-9 and DW-FU-3-2-10 have tests that fail on the earlier reader. DW-marshal-87-14 is test-only again: `scripts/worktree_sweep.py` is main's and never deletes a squash-merged branch. DW-FU-46-1-2's three deleted gh-argv assertions are restored. DW-5-8-2's start-time half is DW-FU-5-1, still open.

## Criteria from v6 epics.md (Story 134.2)

As an operator clearing marshal's small deferred rows,
I want each quick fix made and proved by a test,
So that the row can close without a new capability.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** the CAP named on each fixed row (realized, no text change); no AD moves
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1)
**Surface:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/deferred-work-ledger.md`, `src/shared/packages/pyforge-core/src/pyforge/core/`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/`, `src/shared/packages/pyforge-core/tests/unit/`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/`, `src/shared/packages/pyforge-marshal/tests/unit/`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land_finalize/`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/verbs/`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/prd-pyforge-marshal-2026-07-25/`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/specs/`, `scripts/`, `tests/scripts/`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/`, `src/shared/packages/pyforge-core/tests/meta/`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/ports/`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/mcp/`, `docs/reference/`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/schemas/`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_supervisor/`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/apply/`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/detect/`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/plan/`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/supervisor/`, `src/shared/packages/pyforge-marshal/tests/integration/`, `src/shared/packages/pyforge-marshal/tests/`, `src/shared/packages/pyforge-marshal/tests/meta/`, `src/shared/packages/pyforge-steward/src/pyforge/steward/`, `src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/`, `tests/packaging/`
**Spec:** `planning-artifacts/specs/spec-134-2-the-burn-down-s-quick-fixes.md`
**Given** the triage lists 118 marshal quick fixes, sorted with the worst first, each still to be re-read against the tree
**When** each row that is still real gets the smallest change that fixes it, and a test that fails before the change when the fix is code
**Then** the row is `resolved` with a resolution line dated 2026-11-29, and `marshal`'s package suite, live-tree suite and `lint-types` exit 0
**And** a fix bigger than about 30 lines, or one that needs a ruling, a governance file, a Spec text change or an outward act, stays `open` and is named in the story spec's Spec Change Log
**Status:** done
