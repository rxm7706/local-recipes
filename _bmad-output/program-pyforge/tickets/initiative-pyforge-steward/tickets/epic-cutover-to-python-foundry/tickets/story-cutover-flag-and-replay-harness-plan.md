---
title: 'Cutover flag and replay harness'
type: feature
ticket: 12
created: '2026-09-13'
status: done
difficulty: medium
story: 44.12
spec: python-foundry-cutover
surface: ["src/shared/packages/pyforge-steward/**", "src/shared/packages/pyforge-core/**", "src/platform/config/flags.json", "src/platform/tests/test_openfeature_file_flags.py"]
context: []
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** Foundry exists, but there is no flag reader and no replayable
cutover plan. Every later fold/move would be a hand copy that cannot be
re-run after `local-recipes` keeps moving.

**Approach:** Land `pyforge.cutover_root` on the local-recipes flag tree
(same shape as foundry's epoch file). Host reads it in-process; CLIs read
it through a `pyforge-core` reader. Add `steward cutover plan
--regenerate|--append` and `steward cutover apply --phase <n>` that
preserve `moved` rows and are idempotent. A flip while any Marshal loop is
running is refused and, when allowed, is recorded in the Dream Realization
log. Do not flip the default to `foundry` in this Story.

## Boundaries & Constraints

**Always:**
- Default variant stays `local-recipes` (`fnd:AD-17`).
- `--regenerate` and `--append` preserve `moved` rows (test on status).
- `apply --phase` is idempotent when re-run against the same foundry tree.
- 44.1 stays `blocked`: this harness does not claim 100% of tracked paths
  or the scored capability ledger. Regenerated rows cover the trees later
  phases apply (packages, estate, factory island), plus identity/secret
  kinds when the rule matches.

**Never:**
- Never flip `pyforge.cutover_root` to `foundry`.
- Never dispatch 44.8 / 44.9 / 44.10 / 44.11 / 44.15.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.
- Never commit on the shared primary checkout.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| CLI reads flag | `flags.json` default | `local-recipes` | Missing file / unknown variant is a named fail |
| Host reads flag | in-process OpenFeature tree | same default | same |
| plan --regenerate twice | existing `moved` rows | those rows kept | n/a |
| plan --append | new paths since `source_sha` | delta folded; `moved` kept | n/a |
| apply --phase twice | same foundry dest | second run no-ops | n/a |
| flip while loop running | live marshal session | refuse | named fail, no write |
| flip when idle | operator-attended (later) | Realization log stamp | n/a |

</intent-contract>

## Code Map

- `src/platform/config/flags.json` — add `pyforge.cutover_root`.
- `src/shared/packages/pyforge-core/` — flag reader used by CLIs.
- `src/shared/packages/pyforge-steward/` — `cutover` duty (`plan` / `apply`).
- Foundry dest default: sibling `python-foundry` or `CUTOVER_FOUNDRY_ROOT`.

## Acceptance Criteria

1. Host and `pyforge-core` reader agree on `pyforge.cutover_root`; default `local-recipes`.
2. `steward cutover plan --regenerate` and `--append` preserve `moved` rows (unit test).
3. `steward cutover apply --phase <n>` is idempotent (unit test).
4. Flip is refused while any loop is running.
5. Ledger key `44-12-cutover-flag-and-replay-harness` is the only 44.x key this Story may mark `done`.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** landed on `main` as `08613ac92f` (2026-09-13, "Merge pull request #1339 from rxm7706/steward-44-12-cutover-harness"). Ledger row `44-12-cutover-flag-and-replay-harness: done`.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/sprint-status-ledger.yaml`, `src/platform/config/flags.json`, `src/shared/packages/django-pyforge/src/django_pyforge/flags.py`, `src/shared/packages/pyforge-core/src/pyforge/core/cutover_root.py`, `src/shared/packages/pyforge-core/tests/unit/test_cutover_root.py`, `src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py`, `src/shared/packages/pyforge-steward/src/pyforge/steward/cutover.py`, `src/shared/packages/pyforge-steward/tests/unit/test_cli.py`, `src/shared/packages/pyforge-steward/tests/unit/test_cutover.py`, `src/shared/packages/pyforge-steward/tests/unit/test_restore_duty.py`
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- frontmatter `status` `backlog` → `done` (ledger row `44-12-cutover-flag-and-replay-harness: done`).
- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 44.12)

> **Amended 2026-11-10 — stays `done`; its consumer clause is carried by later Stories.** Operator ruling 2
> of 2026-11-10 (`docs/dreams/pyforge-unifying-strategy.md` § Realization log): `pyforge.cutover_root` is the
> writer lock and the root of record, and the audit found it had no consumer beyond its own reader and the
> summary line `flip` prints. This story's flag, its `pyforge-core` reader and the flip refusal stand. The
> clause that the value alone decides the ledger of record, Mason's targets and the loop-home remotes is
> carried by Story 121.4 (the chain-write guard, in session), doctor Story 56.5 (the same guard on the
> branch, reading the flag at the merge base) and marshal Story 115.4 (marshal's default forge remote), each
> through `pyforge.core.cutover_root.root_of_record()` (marshal Story 117.2); Mason's ship and submit root
> follows with Story 44.8. The `plan --regenerate` / `--append` and `apply --phase` clause is history: Story
> 121.2 retires `apply` and the manifest. Routing per capability is the ledger row, never the flag.

As a platform operator,
I want one flag that names the root of record and a harness that regenerates, appends and replays the cutover plan,
So that `local-recipes` keeps evolving until the flip and foundry never falls behind it.

**Type:** feature • **Effort:** M • **Deps:** none • **FR/AD:** fnd:CUTOVR-CAP-8 • fnd:AD-2, fnd:AD-17, fnd:AD-18 • canopy:AD-11
**Given** `src/platform/config/flags.json` **When** `pyforge.cutover_root` is read **Then** the host reads it in-process and the CLIs read it through a `pyforge-core` reader; its value alone decides the ledger of record, Mason's targets and the loop-home remotes, and flipping it back restores them
**And** `steward cutover plan --regenerate` and `--append` both preserve `moved` rows (a test proves idempotence over status), and `steward cutover apply --phase <n>` is idempotent when re-run
**And** a flip is refused while any loop is running and is recorded in the Dream's Realization log
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `CUTOVR-CAP-8`. Restored on the evidence of `archive-v6/epics.md` line 2936, the archived Story 44.12's `**FR/AD:**` field: fnd:CAP-8 • fnd:AD-2, fnd:AD-17, fnd:AD-18 • canopy:AD-11
