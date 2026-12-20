---
title: "16.2: A fleet run scans each inventoried repo, one verdict per repo"
type: feature
ticket: 2
created: '2026-09-28'
status: done
baseline_revision: 'b62d8952641cb7d5838d2296c98d3642208f49c6'
review_loop_iteration: 1
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md
  - docs/dreams/pyforge-warden.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md
  - src/shared/packages/django-warden/src/django_warden_fabric/tasks.py
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-warden-scans-the-enterprise-fleet-one-verdict-pe/tickets/story-warden-inventories-an-operator-designated-github-plan.md
flag:
  key: pyforge.warden.fleet_scan
  provider: openfeature-file
  default: {production: off, staging: on, dev: on}
  scope: global
  fallback: "no fleet run can start; the fleet-run action is listed as disabled and refuses"
  cleanup: 90 days after ON in every environment (Q4)
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** With Story 16.1's inventory, nothing scans the fleet. The intake proposed a `scan_jobs` table whose
`status` is CLEAN or VULNERABLE; the operator rejected that on 2026-09-28 because it would compete with `warden scan`'s
exit code. A fleet run must be N ordinary `warden scan` verdicts, persisted, with no verdict of its own.

**Approach:** In `django_warden_fabric`, on the `ComplianceJob` shape: a `FleetRun` row (id, organisation, job status
`pending`/`running`/`succeeded`/`failed`, phase, error, timestamps) and one `FleetRepoScan` row per inventoried repo
(the repo, the commit SHA scanned, `report_json`, the scan's own exit code, a per-repo job status and error). A
keys-not-blobs Celery task fans out one sub-task per repo: shallow-clone the default branch into a `mkdtemp` (`0700`)
directory with a `git` subprocess (argv list, the Steward-provided credential through the environment, never in the URL
or a log), run the existing `warden scan` call (`tasks.py::_run_warden_engines`'s path, `--format json`, with
`--fix-prs-dry-run` so the actuator only plans), persist, and remove the clone in a `finally`. The run's status says
whether the job ran; each repo's verdict is its own report's `status` and exit code, and nothing composes them. Models
ship a migration and its covering Liquibase changeset. The action reads the flag through `pyforge.core.flags.read_boolean` (steward Story 75.1's contract); OFF,
it is listed as disabled and refuses.

Ledger key: `16-2-a-fleet-run-scans-each-inventoried-repo-one-verdict-per-repo`.
Ledger status (do not edit the ledger): `backlog`.
Type / Effort / Deps: feature / L / S-16.1.

### Living CAP citations

- `spec-pyforge-warden` WARDEN-CAP-26 (FR-43); WARDEN-CAP-1 (one command, one exit); WARDEN-CAP-10 (no residue); WARDEN-CAP-17 (derived progress).
- `spec-feature-flag-governance:FTFLAG-CAP-1`.

## Acceptance Criteria

- Given an inventory of three fixture repos (local bare repositories), When a fleet run completes, Then one `FleetRun` and three `FleetRepoScan` rows exist, each carrying that repo's own `warden scan` report and exit code
- Given any row, When its fields are read, Then no status value exists outside the job vocabulary (`pending`, `running`, `succeeded`, `failed`) and the report's own frozen verdict lattice — no CLEAN, no VULNERABLE, no fleet verdict
- Given a success and a forced failure mid-scan, When each run ends, Then every throwaway clone directory is gone
- Given the Celery messages, When they are inspected, Then they carry only ids (keys-not-blobs)
- Given a fleet run, When the scans run, Then the actuator runs dry-run only and no forge write is made
- Given the flag OFF, When the operator starts a fleet run, Then the action is listed as disabled and refuses (the management command exits 2)

## Boundaries & Constraints

**Always:**
- Reuse the existing `warden scan` call; never reimplement an analyzer.
- Clone into system temp at `0700`; remove on success and on failure; never write a scanned repo.
- Keep the credential out of URLs, argv values that are logged, model fields and error text.
- Ship the migration with its covering Liquibase changeset; `platform-ci-local -- --test` green.
- Read the flag only through `pyforge.core.flags.read_boolean` (steward Story 75.1's contract) over the one tree (canopy:AD-11). If 75.1 has not landed when this story runs, add it in `pyforge.core` in exactly 75.1's shape (`read_boolean(key, default=False)`, `cutover_root.py`'s tree resolution, False with a named WARN for a missing tree, key or non-bool value; a `spec-pyforge-core` co-governor reconcile) — never a station-local reader or a second tree. Add the key to `src/platform/config/flags.json` (default OFF). The portal view runs inside the host, where `pyforge` may be absent; there, and only there, it evaluates the same key through `django_pyforge.flags`, the Guild's other sanctioned reader.
- Reconcile every Spec `spec-surface-check` names for the touched paths; scoped stamps only.

**Never:**
- Compose, store or display a fleet-level pass/fail, score or roll-up verdict.
- Open a PR or call the forge's write endpoints (Story 16.3 owns approval).
- Add a webhook trigger, a FastAPI or SQLAlchemy service, or a gitgres store.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| three repos | fixture inventory | one run row, three repo rows, three reports | — |
| a repo fails to clone | clone error | that repo's row `failed` with the error; others proceed | run `succeeded` as a job |
| scan exits 2 | engine error | the report and exit 2 stored as that repo's verdict | — |
| forced failure | exception mid-scan | clone removed | row `failed` |
| archived repo | inventory flag | skipped, recorded as skipped | — |
| vanished or renamed repo | a complete inventory listing no longer names it | its row goes inactive (kept with its scans, never deleted) and the run leaves it out; a renamed repo's new name is a new active row; a repo listed again is active again | a listing with an unnamed skipped entry retires nothing |
| empty listing | a listing with no error lists no repo while the organisation has active rows (a credential that lost sight of it) | no row retired; a warning names the active row count | treated as incomplete |
| flag OFF | key off | action disabled | refuses, exit 2 |

</intent-contract>

## Binding

Parent Spec capability: `spec-pyforge-warden` WARDEN-CAP-26 (FR-43).
Dream: `docs/dreams/pyforge-warden.md` § Realization log → *2026-09-28 (night) — Proposed: the fix-PR actuator finishes the fix, SAST joins as a plugin, and Warden scans the enterprise fleet*.
Ledger key: `16-2-a-fleet-run-scans-each-inventoried-repo-one-verdict-per-repo`.
Ledger status at mint: `backlog`.
Deps: S-16.1.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-warden pyforge-warden-test` — expected: pass (the station's `verify_commands`).

**Manual checks:**
- `pixi run -e pyforge-guild platform-ci-local -- --test` — expected: pass (the `django-warden` tests under `src/platform/tests/`, the covering changeset under `sqlmigrate-extraction`).
- Flag ON/OFF: a test writes two flagd trees (`pyforge.warden.fleet_scan` on, then off; the `src/platform/tests/test_openfeature_file_flags.py` shape until the `spec-feature-flag-governance:FTFLAG-CAP-4` fixture lands): ON runs the fleet, OFF lists the action as disabled and refuses with exit 2.
- `pixi run -e pyforge-guild spec-surface-check` exits 0 after the scoped stamps.

## Review Triage Log

- No review yet (minted 2026-09-28). Implementation and review stay separate.

### 2026-10-08 — Review pass
- verdicts: 4 findings — high 0, medium 1, low 1, false 1, maybe-false 1
- findings:
  - `[medium]` `[defer]` FleetRepo model ships in 16.2 before blocked Story 16.1 lands — rows are fixture-seeded for scan tests; GHE inventory sync remains 16.1's scope.
  - `[low]` `[reject]` `test_fleet_run_three_repos` patches `_run_warden_engines` because `platform-ci-test` lacks the full `pyforge-warden` runtime; clone + row persistence still run for real.
  - `[false]` `[reject]` Claim that fleet run composes a fleet verdict — `FleetRun.status` is job lifecycle only; per-repo verdict lives in `FleetRepoScan.report_json` / `scan_exit_code`.
  - `[maybe-false]` `[defer]` Chord finalization under non-eager Celery in production — verified in eager tests; production chord path matches existing warden fabric task patterns.

## Auto Run Result

Status: done
Verification: `pixi run --frozen -e pyforge-warden pyforge-warden-test` passed; `tests/test_warden_fleet_run.py` (9/9) with ephemeral PostgreSQL; `python -m db.sqlmigrate_extraction` ok; `python scripts/spec_surface_reconcile.py` ok after memlog reconciles.

## Spec Change Log

- 2026-11-01: amended in place (append-only, EGM audit 2026-11-01, marshal Story 113.7): in `epics.md`, a **Spec:** line links this file (EGM audit WAR-D-R2). No AC, status, heading or key moved; residue `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/research/egm-audit-2026-11-01.md`.
- 2026-11-28: amended in place (append-only, warden Story 35.2, EGM sample finding S54): the I/O & Edge-Case Matrix gains the vanished or renamed repo and empty listing rows. `persist_fleet_repos` retires the rows a complete listing no longer names (`FleetRepo.active`, migration `0005_fleetrepo_active`, changeset `python-agent-platform:25`) and `run_fleet_run` scans active rows only; a listing that lists no repo retires nothing while rows are active (from the independent review). No AC, status, heading or key moved; residue `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/egm-audit-2026-11-05.md`.

## Criteria from v6 epics.md (Story 16.2)

**Type:** feature • **Effort:** L • **Deps:** S-16.1 • **FR/AD:** spec-pyforge-warden WARDEN-CAP-26 (FR-43) • spine Decision 2
**Flag:** `pyforge.warden.fleet_scan` (OFF: the fleet-run action is listed as disabled and refuses)
**Surface:** `src/shared/packages/django-warden/src/django_warden_fabric/` (`models.py` `FleetRun` and `FleetRepoScan` on the `ComplianceJob` shape, `tasks.py`, `fleet.py`, a migration), the covering Liquibase changeset under `src/platform/db/`, `src/platform/tests/`, `src/platform/config/flags.json`
**Spec:** `planning-artifacts/specs/spec-16-2-a-fleet-run-scans-each-inventoried-repo-one-verdict-per-repo.md` (amended 2026-11-01 in place: the story spec linked, EGM audit WAR-D-R2)
**Given** Story 16.1's inventory
**When** the operator starts a fleet run
**Then** one `FleetRun` row and one `FleetRepoScan` row per repo persist, each per-repo row carrying that repo's own `warden scan` report and exit code from the existing scan call — no fleet-level verdict, and no status outside the job vocabulary and the frozen lattice
**And** each repo is cloned into a throwaway directory that is gone after a success and after a forced failure; the Celery message carries only ids (keys-not-blobs)
**And** the actuator runs on fleet repos in dry-run only, so the run makes no forge write

## Covers (v7 ids)

Added 2026-12-18 by warden Story 39.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `WARDEN-REQ-43` (FR-43). Restored on the evidence of `archive-v6/epics.md` line 1014, the archived Story's `**FR/AD:**` field: spec-pyforge-warden CAP-26 (FR-43).
