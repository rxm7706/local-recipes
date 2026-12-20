---
title: "25.2: A poll-cursor sensor refreshes the history over Warden's fleet inventory"
type: feature
ticket: 2
created: '2026-09-28'
status: done
baseline_revision: '1bba74171d0967232532fd86e1e1f383f0b8e00c'
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md
  - docs/dreams/pyforge-atlas.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md
  - src/shared/packages/pyforge-atlas/AGENTS.md
  - src/shared/packages/pyforge-atlas/src/pyforge/atlas/orchestration/event_source.py
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-keeps-each-scanned-repo-s-dependency-histo/tickets/story-a-per-repo-dependency-history-dataset-from-git-p-plan.md
flag:
  key: pyforge.atlas.dependency_history_sensor
  provider: openfeature-file
  default: {production: off, staging: on, dev: on}
  scope: global
  fallback: "the sensor skips every tick with a flag-off reason; the history refreshes only when its job is run by hand"
  cleanup: 90 days after ON in every environment (Q4)
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** Story 25.1 builds each repo's history when its job runs, but nothing notices that a repo moved. Webhooks
were rejected as Atlas's default trigger (`orchestration/event_source.py:17-18`: an inbound webhook needs a public
ingress and cannot be exercised offline), and the operator ruled on 2026-09-28 that a poll cursor drives this refresh,
over the repos Warden inventories (`spec-pyforge-warden:WARDEN-CAP-26`).

**Approach:** A raw catalog dataset, `warden_fleet_inventory`, reads Warden's JSON inventory export from a configured
path (AD-2; no import of `pyforge.warden` or `django_warden_fabric`). A dagster-free decision module beside
`event_source.py` compares each inventoried repo's default-branch head SHA with the cursor (a JSON map of repo → last
processed head), coalesces every moved head of one tick into one run decision for the Story 25.1 job with a stable
`run_key`, and returns the advanced cursor; unchanged heads skip with a reason. The production source is injectable and
defaults offline (`[]`), the way `offline_event_source` does; the attended live wiring reads the real export once
Warden's Story 16.1 lands. Only `orchestration/definitions.py` wraps the decision in a Dagster sensor (AD-1), and
`dagster-dryrun` still loads the definitions. The flag is read through `pyforge.core.flags.read_boolean` (steward Story 75.1's contract); OFF, every tick
skips with a `flag off` reason.

Ledger key: `25-2-a-poll-cursor-sensor-refreshes-the-history-over-warden-s-fleet-inventory`.
Ledger status (do not edit the ledger): `backlog`.
Type / Effort / Deps: feature / M / S-25.1.

### Living CAP citations

- `spec-pyforge-atlas` ATLAS-CAP-61 (FR-69); AD-1, AD-2, AD-6 (one sensor, coalesced run requests).
- `spec-pyforge-warden:WARDEN-CAP-26` (the export's producer); `spec-feature-flag-governance:FTFLAG-CAP-1`.

## Acceptance Criteria

- Given a fixture inventory export of three repos and a cursor naming their current heads, When the sensor decides, Then it skips with a reason and the cursor is unchanged
- Given two of those heads moved, When the sensor decides, Then it returns one run decision naming both repos, a stable `run_key`, and the advanced cursor
- Given a repo newly added to the inventory, When the sensor decides, Then it is treated as moved
- Given the default production source, When the sensor ticks, Then it sees no events and opens no network connection
- Given `orchestration/`, When `kedro-catalog-check`'s AD-1 meta-test runs, Then only `definitions.py` imports Dagster, and nothing imports `pyforge.warden` or `django_warden_fabric`
- Given the flag OFF, When the sensor ticks, Then it skips with a `flag off` reason

## Boundaries & Constraints

**Always:**
- Keep the decision a pure function over (inventory snapshot, cursor), testable offline with fixtures (AD-11).
- Read the inventory as a catalog dataset (AD-2); the only cross-station contract is the export's JSON shape.
- Read the flag only through `pyforge.core.flags.read_boolean` (steward Story 75.1's contract) over the one tree (canopy:AD-11). If 75.1 has not landed when this story runs, add it in `pyforge.core` in exactly 75.1's shape (`read_boolean(key, default=False)`, `cutover_root.py`'s tree resolution, False with a named WARN for a missing tree, key or non-bool value; a `spec-pyforge-core` co-governor reconcile) — never a station-local reader or a second tree. Add the key to `src/platform/config/flags.json` (default OFF).
- Reconcile `spec-pyforge-atlas` and every co-governor `spec-surface-check` names; scoped stamps only.

**Never:**
- Add a webhook, an inbound endpoint or a daemon.
- Re-fetch anything in the sensor; the job's dataset owns incrementality (AD-5).
- Import `pyforge.warden` or `django_warden_fabric`.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| nothing moved | heads equal the cursor | skip with a reason | cursor unchanged |
| two moved | two heads differ | one run decision, both repos | cursor advanced |
| new repo | not in the cursor | treated as moved | — |
| repo removed | in the cursor, not the inventory | dropped from the cursor | no run |
| unreadable export | malformed JSON | skip with a reason | cursor unchanged |
| flag OFF | key off | skip, `flag off` | — |

</intent-contract>

## Binding

Parent Spec capability: `spec-pyforge-atlas` ATLAS-CAP-61 (FR-69).
Dream: `docs/dreams/pyforge-atlas.md` § Realization log → *2026-09-28 (night) — Proposed: Atlas keeps each scanned repo's dependency history, so a fix knows when a dependency arrived and which other repos carry it*.
Ledger key: `25-2-a-poll-cursor-sensor-refreshes-the-history-over-warden-s-fleet-inventory`.
Ledger status at mint: `backlog`.
Deps: S-25.1.

## Verification

**Commands:**
- `pixi run -e pyforge-atlas kedro-test` — expected: pass (the station's `verify_commands`).
- `pixi run -e pyforge-atlas kedro-catalog-check` — expected: pass (the station's `verify_commands`; the AD-1 import-direction meta-test).

**Manual checks:**
- Flag ON/OFF: a test writes two flagd trees (`pyforge.atlas.dependency_history_sensor` on, then off; the `src/platform/tests/test_openfeature_file_flags.py` shape until the `spec-feature-flag-governance:FTFLAG-CAP-4` fixture lands): ON decides over the fixture export, OFF skips with `flag off`.
- `pixi run -e pyforge-atlas dagster-dryrun` — expected: pass (the definitions load with the new sensor).
- `pixi run -e pyforge-guild spec-surface-check` exits 0 after the scoped stamps.

## Review Triage Log

- No review yet (minted 2026-09-28). Implementation and review stay separate.

### 2026-10-05 — Review pass
- verdicts: 0 findings — high 0, medium 0, low 0, false 0, maybe-false 0
- findings: (self-review against acceptance criteria and matrix test audit; no subagent findings)

## Auto Run Result

Status: done

Summary: Added dagster-free fleet inventory poll-cursor logic, wired `dependency_history_fleet_sensor` to the Story 25.1 job (`vcs_repo_dependency_history` / `build_repo_dependency_history` placeholder op), catalog dataset `warden_fleet_inventory`, flag `pyforge.atlas.dependency_history_sensor`, and offline-default inventory source.

Files changed:
- `orchestration/fleet_inventory_sensor.py` — pure head-SHA cursor decision + offline source
- `orchestration/definitions.py` — sensor, job, flag gate via `read_boolean`
- `pipelines/vcs_health/` — placeholder `build_repo_dependency_history` node for sensor job target
- `conf/base/catalog.yml`, `conf/base/globals.yml` — `warden_fleet_inventory`, `repo_dependency_history`
- `src/platform/config/flags.json` — sensor flag (default off)
- Tests: `test_fleet_inventory_sensor.py`, dryrun/dag/catalog/parity pin updates

Review: 0 patches, 0 deferrals.

Verification:
- `pixi run -e pyforge-atlas kedro-test` — pass (2145 passed, 20 skipped)
- `pixi run -e pyforge-atlas kedro-catalog-check` — pass (69 passed)
- `python scripts/spec_surface_reconcile.py` — pass (memlog reconcile on `spec-pyforge-atlas` and `spec-feature-flag-governance`)

Governed paths reconciled in memlogs:
- Owning spec `spec-pyforge-atlas`: all atlas package paths above
- Co-governor `spec-feature-flag-governance`: `src/platform/config/flags.json`

Residual risk: Story 25.1 still replaces the placeholder `build_repo_dependency_history` body; live Warden export wiring follows Story 16.1.

## Criteria from v6 epics.md (Story 25.2)

**Type:** feature • **Effort:** M • **Deps:** S-25.1 • **FR/AD:** spec-pyforge-atlas ATLAS-CAP-61 (FR-69) • AD-1, AD-6
**Flag:** `pyforge.atlas.dependency_history_sensor` (OFF: the sensor skips every tick with a `flag off` reason)
**Surface:** `src/shared/packages/pyforge-atlas/src/pyforge/atlas/orchestration/` (a dagster-free decision module in `event_source.py`'s shape, wired only in `definitions.py`), `conf/base/catalog.yml` (`warden_fleet_inventory`, a raw JSON dataset over Warden's export path), `tests/unit/orchestration/` (`test_definitions_dryrun.py` and a new decision test), `src/platform/config/flags.json`
**Given** Warden's fleet inventory export as a raw catalog dataset and the per-repo cursor (each repo's default-branch head SHA)
**When** the sensor ticks
**Then** unchanged heads skip with a reason, and moved heads coalesce into one run request for the Story 25.1 job and advance the cursor; the default production source is offline (`[]`) like `offline_event_source`, and no webhook exists
**And** the decision half imports no Dagster (AD-1) and nothing from `pyforge.warden` or `django_warden_fabric`; only `orchestration/definitions.py` wraps it
**Cross-station note** *(prose, deliberately NOT a `Deps:` token)*: the live inventory is Warden's Story 16.1 export (`spec-pyforge-warden:WARDEN-CAP-26`). This story is built and gated on a fixture export, so it does not wait for it; the attended live wiring follows 16.1.

## Covers (v7 ids)

Added 2026-12-18 by atlas Story 58.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `ATLAS-REQ-69` (FR-69). Restored on the evidence of `archive-v6/epics.md` line 2103: spec-pyforge-atlas CAP-61 (FR-69).
