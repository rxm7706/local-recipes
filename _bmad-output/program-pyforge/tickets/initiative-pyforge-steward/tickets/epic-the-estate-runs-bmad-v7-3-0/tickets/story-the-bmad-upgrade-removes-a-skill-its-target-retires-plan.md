---
title: "170.1: the BMAD upgrade removes a skill its target retires"
type: chore
ticket: 1
created: '2026-12-22'
status: done
story: 170-1-the-bmad-upgrade-removes-a-skill-its-target-retires
spec: spec-pyforge-steward
difficulty: medium
covers: [STEWRD-CAP-209, STEWRD-REQ-76]
surface: ["src/shared/packages/pyforge-steward/src/pyforge/steward/**", "src/shared/packages/pyforge-steward/tests/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/**", "docs/dreams/pyforge-steward.md", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
---

# 170.1 plan

## Intent

Close the gap the rehearsal of 2026-12-22 found: the v7.3.0 apply stopped at its lock check because the Skills CLI's remove took only the harness links of the two retired skills.

## Tasks

1. Write a test that plants a retired skill (folder, two links, lock row) and runs the apply's remove step; run it red.
2. After the Skills CLI's remove, delete each retired skill's folder, links and lock row, and name each in the report.
3. Prove a kept skill is untouched and the lock check passes on the planted tree.
4. Run both halves of the steward suite in `-e pyforge-steward`.

## Verification

- `pixi run -e pyforge-steward pyforge-steward-test`
- `pixi run -e pyforge-steward pyforge-steward-live-test`

## Result

- `upgrade.py`: `_remove_retired_skill` takes away the folder, the harness links and the lock row the Skills CLI's `remove` leaves of a retired skill; the add form calls it for each retired name the lock held, and adds one note for each (`retired skill <name> is removed`, with what the CLI left).
- The silent no-op refusal holds: `zero_diff` leaves out what only this removal changed, so an apply whose CLI wrote nothing is still a refusal (`test_an_add_whose_cli_writes_nothing_is_a_refusal_and_stops_at_the_lock_check`).
- Red first: `test_the_apply_removes_what_the_skills_cli_leaves_of_a_retired_skill` stopped at `lock-check` with the rehearsal's findings before the fix; `upgrade_testkit.FakeTools(remove_takes_links_only=True)` stands in for the Skills CLI 1.9.1.
- `oracle-map.md` carries rows for STEWRD-CAP-209 and STEWRD-CAP-210.
- `pyforge-steward-test` exit 0 (3084 passed); `pyforge-steward-live-test` exit 0 after the oracle-map rows.

## Review

Reviewed on 2026-12-23 by an independent session (pull request 12): pass, with one gap closed there, a test that fails without the harness-link removal (`tests/unit/test_upgrade_apply.py`). Left as found: a retired skill with no lock row is not reached when the apply stops at its lock check. Marked `done` through `tickets.py mark` on 2026-12-23, after the landing (merge `506a2822a9`).
