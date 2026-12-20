---
id: 5
type: story
title: "steward's open deferral rows from the move's Epics are triaged"
parent: epic-steward-s-converted-history-and-the-guild-initia
covers: [STEWRD-CAP-200]
okrs: []
invariants: []
created: '2026-12-18'
spec: spec-pyforge-steward
difficulty: 'heavy'
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-s-converted-history-and-the-guild-initia/tickets/story-steward-s-open-deferral-rows-from-the-move-s-epics-are-triag.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-s-converted-history-and-the-guild-initia/tickets/story-steward-s-open-deferral-rows-from-the-move-s-epics-are-triag-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-s-converted-history-and-the-guild-initia/tickets/tickets.toml", "scripts/pin_policy_lib.py", "scripts/lint_types.py", "scripts/skill_lock_check.py", "scripts/memlog_fidelity_check.py", "scripts/v6_planning_path_check.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/skill_tree.py", "src/shared/packages/pyforge-steward/tests/meta/test_skill_path_filters.py", "src/shared/packages/pyforge-steward/tests/meta/test_lint_types_bmad_scripts.py", "src/shared/packages/pyforge-steward/tests/unit/test_deferral_flatten.py", "src/shared/packages/pyforge-steward/tests/unit/test_provision_module.py", "src/shared/packages/pyforge-steward/tests/unit/test_provision_module_installers.py", "src/shared/packages/pyforge-steward/tests/unit/test_skill_forge_beside_v7.py", "src/shared/packages/pyforge-steward/tests/unit/test_skill_writers_keep_one_tree.py", "src/shared/packages/pyforge-steward/tests/unit/test_suite_pipeline_truth.py", "tests/scripts/scripts-lib-test.txt", "tests/scripts/test_bmad_override_check.py", "tests/scripts/test_guild_image_planning_store_scan_clean.py", "tests/scripts/test_lint_types_gate.py", "tests/scripts/test_pin_policy_check.py", "tests/scripts/test_planning_store_untracked_parts_are_ignored.py", "tests/scripts/test_skill_lock_check.py", "docs/foundry/frames/browse.yaml", "docs/governance/realization-register.yaml", "src/shared/packages/pyforge-steward/catalog/.claude-plugin/marketplace.json", "src/shared/packages/pyforge-steward/src/pyforge/steward/catalog.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/estate_realize.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/provision.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/skill_forge.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py", "src/shared/packages/pyforge-steward/tests/unit/test_catalog.py", "src/shared/packages/pyforge-steward/tests/unit/test_cutover.py", "src/shared/packages/pyforge-steward/tests/unit/test_cutover_ledger_check.py", "src/shared/packages/pyforge-steward/tests/unit/test_estate.py", "src/shared/packages/pyforge-steward/tests/unit/test_estate_realize.py", "src/shared/packages/pyforge-steward/tests/unit/test_session.py", "src/shared/packages/pyforge-steward/tests/unit/test_sprint_ledger_query.py", "src/shared/packages/pyforge-steward/tests/unit/test_upgrade_apply.py", "src/shared/packages/pyforge-steward/tests/unit/test_upgrade_preflight.py", "src/shared/packages/pyforge-steward/tests/unit/test_upgrade_prove_landed.py", "src/shared/packages/pyforge-steward/tests/unit/test_workspace_delete_tier3.py", "docs/explanation/airgap-distribution-contract.md", "docs/explanation/enterprise-deployment.md", "docs/how-to/bootstrap-a-machine-with-steward.md", "docs/how-to/manticore-studio.md", "docs/how-to/move-vendor-extracts-through-the-corridor.md", "docs/how-to/read-steward-registers.md", "docs/how-to/refresh-the-estate.md", "docs/how-to/station-cli-operations.md", "docs/how-to/upgrade-bmad-core.md", "docs/how-to/air-gapped-mirror-setup.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-s-converted-history-and-the-guild-initia/epic-steward-s-converted-history-and-the-guild-initia.md
  - src/shared/packages/pyforge-steward/src/pyforge/steward/prove_row.py
  - scripts/deferred_work_check.py
  - docs/dreams/pyforge-steward.md
after: []
refined: true
hitl: false
risk: medium
---

# steward's open deferral rows from the move's Epics are triaged

## Description

Every row of steward's deferred-work ledger that the BMAD v7 move's Epics 164 and 165 left open is triaged: fixed, closed as obsolete or retired on file:line evidence, or kept open with a written reason. Rows whose location sits under the planning store wait for the rewrite Stories and are listed for after them.

## Requirements

- **STEWRD-CAP-200 — Every row ends:** WHEN the Story is done, each open Epic 164 or 165 row of steward's ledger shall read resolved or carry a dated written reason.
- **STEWRD-CAP-200 — Fix with its line:** WHEN the build session fixes a row, the fix commit shall carry the row's `fixed:` resolution line naming its test node.
- **STEWRD-CAP-200 — Red first:** WHEN the build session fixes code for a row, the build session shall run the row's new test red without the fix first.
- **STEWRD-CAP-200 — Hunks pinned:** WHEN a fix commit lands, `prove-rows --per-hunk` shall exit 0 on the branch.
- **STEWRD-CAP-200 — Closed on evidence:** WHEN the build session closes a row as obsolete or retired, the resolution line shall cite file:line evidence read in this Story.
- **STEWRD-CAP-200 — Kept with a reason:** WHEN the build session keeps a row open, the row shall carry a `verified:` line citing a path:line or a command with its exit code.
- **STEWRD-CAP-200 — Shared files proposed:** IF a row's fix needs a shared file, THEN the build session shall keep the row open and list the change for the lead.
- **STEWRD-CAP-200 — Planning rows wait:** IF a row's location sits under the planning store, THEN the build session shall leave that row unchanged.
- **STEWRD-CAP-200 — Start count:** WHEN the build starts, the build session shall record the open count by Epic and severity in the plan.
- **STEWRD-CAP-200 — Suites pass:** WHEN the Story is done, each of `pyforge-steward-test` and `pyforge-steward-live-test` shall exit 0 in the `pyforge-steward` environment.

## Invariants & Boundaries

- Must not change: a Dream entry, an archive copy, another station's code, a shared file the lane brief lists, or any other plan's status.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| Every row ends | the ledger's Epic 164 and 165 rows | none open without a dated `verified:` reason | read the ledger; `pixi run -e pyforge-guild deferred-work-check` |
| Hunks pinned | the branch's fixed rows | each proved, no hunk unpinned | `pixi run -e pyforge-guild pyforge steward preflight prove-rows --per-hunk` exits 0 |
| Red first | each code fix | a recorded red run | read the plan |
| Suites pass | steward's two suites | exit 0 | `pixi run -e pyforge-steward pyforge-steward-test` and `pixi run -e pyforge-steward pyforge-steward-live-test` |

Verify: `pixi run -e pyforge-guild pyforge steward preflight prove-rows --per-hunk` exits 0, and no Epic 164 or 165 row reads `status: open` without a dated reason.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-s-converted-history-and-the-guild-initia/epic-steward-s-converted-history-and-the-guild-initia.md, section Requirements
- initiative — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Capabilities (STEWRD-CAP-200)
- rulings — docs/dreams/pyforge-steward.md, entry "2026-12-18 — The operator rules that one pull request carries the released Stories and the move's open deferrals"

## Notes

- ruling (dh): one triage Story per station, under its rewrite Epic
- ruling (di): every row, low ones included
- Counted 2026-12-18 at `f8cc31fc9f`: 196 open rows (Epic 164: 1 high, 27 medium, 80 low; Epic 165: 19 medium, 69 low).
