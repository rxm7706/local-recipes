---
epic: epic-atlas-environments-lock-newest-kedro-and-vizro
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: steward Epic 180, atlas's environments lock the newest Kedro and Vizro

## Epic summary

- Tickets: two Stories, 180.1 and 180.2, both `done` (`tickets.py status` on the epic folder: total 2, done 2). No `built` row and no pending ticket.
- Criteria: declared, the epic file's `## Requirements` (STEWRD-REQ-88, STEWRD-CAP-167) and `## Done when`.
- Landed in pull request 22, merge `ce7a8767` (commits `9e3221d1` to `530251c6`), on 2026-12-24.
- Sources checked: the epic file and its `.memlog.md`; the two Stories' result files, each with its `## Verification & AC Proof` table and `## Review` section; the steward Dream entry of 2026-12-24; `src/shared/packages/pyforge-steward/tests/meta/test_atlas_environments_lock.py`; `docs/foundry/upstream-todos.yaml` (items `dagster-dg-typer-cap` and `kedro-mcp-fastmcp-4-import`); `git log 1158e2b1..ce7a8767`; the four team-memory records of commit `530251c6`; the building session's transcript, its two review briefs and the reviewers' hand-backs (session files, not tracked).

## Environment improvements

Ranked. Each is proposed unless it says applied; none is applied in this run.

1. **Automated check: a member package's floor below what the lock holds, or below the newest.** The cause of this epic: `pyforge steward estate refresh` moves the floors the root `pixi.toml` declares, and a member's own floors are not among them, so three days after a refresh the four environments still locked `kedro` 1.6.0 under the member's floor `>=1.5.0` (the Dream entry of 2026-12-24, its second finding). The new test holds three libraries of one member (`test_atlas_environments_lock.py:38`). The same Dream entry lists nine more libraries atlas floors that `pyforge-atlas` locks below conda-forge's newest on linux-64, and the other members were not measured. Proposed: the estate refresh, or a check it runs, reports each member-declared floor that sits below the version the lock holds.
2. **Automated check: the oracle map in the fast lane.** Story 180.1's new test module was named by no row of `oracle-map.md`, and nothing said so until steward's live half ran (the 180.1 result file, the row "lint, detectors and steward's suites": exit 1 on `test_oracle_map.py::test_every_steward_test_module_is_named`; fixed in `41dd43db`). The team record `pre-run-slow-to-find-lanes-before-a-full-preflight.md` already tells a builder to add the row; the rule was known and still missed. Proposed: the pre-commit hook runs `test_oracle_map.py` when a staged file is a new module under `src/shared/packages/pyforge-steward/tests/`.
3. **Automated check: a citation baseline that follows a line number.** A requirement line added to steward's ticket moved one `file:line` of `scripts/.cap-citation-baseline.json`, twice: at `93eab9f9` and again at the merge of main, `f1ab82ed`. The retrospective of Epic 171 proposed matching a citation by its text (its item 4); this epic met the same failure. Proposed: as there.
4. **Tool economy: `estate reconcile` hides why its stamp failed and rewrites a recipe.** Run after the manifest edits, it printed one line, "scoped stamp failed for doctor/pyforge-doctor (exit 1)", and not the stamp's own list of paths; it also rewrote `recipes/bmad-suite/recipe.yaml` from a generator that asks the network for the newest member versions (the 180.1 result file, its Notes). Proposed: reconcile passes the stamp's output through, and does not run the suite generator unless a suite member's floor moved.
5. **Reviewer guidance: a statement about the lock names the environment and the platform it was read on.** "The estate locks typer 0.27.2" stood in three records and was true of two platforms; osx-arm64-min locks 0.29.2 (the 180.1 result file, `## Review`, first review's note). No `REVIEW.md` exists at the repository root. Proposed: one line in `docs/reference/agent-brief-template.md`, the page a brief is built from.
6. **Navigation: what makes a locked record move.** Four places said a later lock would take a newer `dagster` once upstream lifts its cap, although the same Dream entry says a lock keeps a record its spec allows (the first review's fourth finding; corrected in `01c91e41`). Applied in `530251c6`: the team record `a-member-package-s-floors-in-src-shared-packages-pyforge-sta.md`, listed on the hub `pixi-envs`, ends with that rule.
7. **Navigation: a Spec that holds another change's drift.** `spec-surface-check` exited 0 on the change's branch with 689 presumed-drift findings, counted before the change's paths were named, and a scoped stamp of each governing Spec refused on paths this change did not touch (the 180.1 result file, the row "the Spec surface"). Applied in `530251c6`: the team record `a-scoped-spec-surface-stamp-refuses-the-whole-stamp-exit-1-w.md`, on the hub `spec-surface`.
8. **Tool economy: one full gate at a time is kept by messages.** Three sessions shared the machine; each gate and whole suite was asked for and answered by hand, and one builder's two suites still ran through a whole gate because they had started before the hold (the sessions' messages of 2026-12-24, session files). The gate passed. Proposed: `pr-preflight` and the station suite tasks take one machine-wide advisory lock, so a second run waits and says what it waits for.

No line of `AGENTS.md` was found stale by this epic's work, and none is proposed for it.

## Optional code follow-ups

- `local-recipes`, the operator's lab environment, locks `kedro-telemetry` 0.8.0 beside `kedro` 1.9.0: the floor of Story 180.1 sits in the atlas feature, which the lab does not compose (read in `pixi.lock` and `pixi.toml` at `ce7a8767`). The lab also locks `dagster` 1.13.28, which it declares itself, beside `typer` 0.27.3, which the newer `dagster-dg` packages do not accept (item `dagster-dg-typer-cap`).
- `test_atlas_environments_lock.py` holds `KNOWN_ENVIRONMENTS` as a floor on the derived set; an environment that drops the atlas feature on purpose needs the constant edited.

## Verdict

`accepted-with-open-items`. Each `## Done when` clause holds on `ce7a8767`: both Stories are `done`; the lock holds `kedro` 1.9.0, `vizro` 1.0.1 and `kedro-telemetry` 0.9.0 in the four environments on each platform they lock, and the test that says so failed on the lock as it stood (6 failed, 1 passed) and passes now; `pixi lock --check` exited 0 under pixi 0.85.0, the lock installed with `--locked` in a clean clone and `environment.yaml` equals its export; the lock's diff against `1158e2b1` holds the four named records and the atlas source records and no other mover; `upstream-todos-check` and `llms-full-check` exit 0. Two full local gates exited 0, on `a44c7b6e` and on `530251c6`, 53 of 53 lanes each.

What stays open past the close:

- `dagster` is at 1.13.28, not conda-forge's 1.13.35, until its command-line packages accept the estate's `typer` (item `dagster-dg-typer-cap`).
- `kedro-mcp` 0.1.2 does not import beside `fastmcp` 4 and stays declared in the lab feature (item `kedro-mcp-fastmcp-4-import`); removing it is the operator's call.
- Closed before the epic did, and listed here because the epic handed it over: the four knowledge bases' lines on atlas's versions. The pyforge-pipeline-workbench planning change corrected them, by agreement recorded in the 180.2 result file, and merged as `f41c55f5`; the lines read right against the lock.
- Nine libraries atlas floors are below conda-forge's newest in `pyforge-atlas` on linux-64; the Dream entry names them for the operator to rule on.

## Assumptions

- The scope is the epic alone; atlas Epic 59, which landed in the same pull request, has its own retrospective.
- The operator's word to close both epics ("Close both epics", 2026-12-24) came before this retrospective was written; the product owner's rule puts the retrospective first, and the closure check runs after it, by a session that did not build the Stories.
- The reviewers' hand-backs and the sessions' messages are session files; what they found is restated in the result files' `## Review` sections, which are tracked.
- Items 6 and 7 are counted as applied because their team-memory records landed in the epic's own pull request.
