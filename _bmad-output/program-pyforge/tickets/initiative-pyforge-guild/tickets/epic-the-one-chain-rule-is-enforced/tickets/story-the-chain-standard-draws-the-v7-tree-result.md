---
title: "the chain standard draws the v7 tree"
ticket: 15
status: in-review
---

# 4.15 result: the chain standard draws the v7 tree

## What was built

This Story covers CHNSTN-CAP-9. Section 1 of `CHAIN-STANDARD.md` draws the program tree. Sections 0 to 7, 9, 11 and 12 name the v7 ticket, memlog,
epic, Story, plan and result file beside the v6 names they replaced. A capability is cited by its prefixed id. Section 4
states the station status that CHNSTN-CAP-6 has stated since 2026-12-24. Sections 8 and 10 were not edited (the sha1 of
each section's text is the same at `d0845972` and on this branch).

Section 6 said the topic-word deferred-work families re-key through the fold map. It now also says they were not re-keyed
and names `DW-doctor-2026-12-24-6`.

`test_live_sources_one_chain_standard.py` reads the words of the page's code spans and fenced blocks. It fails on a
path, a script or a `bmad-`, `bmod-` or `skf-` skill that does not resolve in the checkout, and on a line of the section
1 drawing that matches nothing. Five names stay on the page as history; `_HISTORY` in the module lists them with their
sections. Steward's trigger map declares the module in `ROOT_HANDOFF_INPUTS`.

Cases the test does not check, read from its code: a name written outside a code span or a fenced block; a pixi task, an
environment or a Python identifier; and a bare file name that resolves in a folder other than the one the sentence means.

## The deferred-work row was written by hand

The estate's intake script, `scripts/deferred_work_intake.py`, takes `--fix` and `--project`, and no id or target
ledger. It derives the id from the Story and writes to that Story's initiative. For this Story it would mint
`DW-guild-4-15` into a new guild ledger (read from `mint_id_for_entry` and `deferred_work_homes` on this tree; the
script itself was not run). The lane brief allows the ids `DW-doctor-2026-12-24-6` and `-7` in doctor's ledger, so
`DW-doctor-2026-12-24-6` was appended to that ledger by hand, in the shape of the date-numbered row above it. `-7` was
not used.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| A test fails on a path, skill or script the standard names that does not exist, and passes after | `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_one_chain_standard.py:115` | `pixi run --frozen -e pyforge-doctor python -m pytest <module> -q -p no:randomly`, with the page as at `d0845972` and then as on this branch | Base page: exit 1, `3 failed`; 26 names resolve to nothing, among them `scripts/bmad-switch` and `_bmad/custom/bmad-prd.toml`. Branch page: exit 0, `3 passed` |
| The drawing matches `_bmad-output/program-pyforge/` | `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md:70` to `:98` | `test_the_drawn_planning_tree_is_the_tree_the_repository_holds`, at `test_live_sources_one_chain_standard.py:126` | Exit 0 on the branch page: each drawn line matches at least one path, and the twelve kinds of file the test lists are drawn |
| The page names no `bmad-spec`, `scripts/bmad-switch` or `_bmad/custom/bmad-prd.toml` | the same page | `grep -c -E "bmad-spec\|bmad-switch\|bmad-prd"` on the page | `0`, exit 1 (the base page: `6`) |
| The deferred-work row for the topic-word families exists | `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/deferred-work-ledger.md:5067` | `grep -n "^### DW-doctor-2026-12-24-6"` on the ledger; `detectors-ci` | Line 5067; the `deferred-work` detector passes with the row in place |
| `detectors-ci` shows no new finding for the page | the same page | `pixi run --frozen -e pyforge-guild detectors-ci`; `python -m pyforge.doctor.sources docs-currency --json` at `d0845972` and at `3ff574c3` | 0 `docs-currency` findings have the standard as their page. It is a stale source of four pages, listed under Checks, so this ask is met for the page and not for the pages that cite it |

## Checks

Red first. "First commits" means the two commits that were recommitted with new messages before the hand-back.

| Check | Commit | Exit | What it printed |
| --- | --- | --- | --- |
| `pyforge-doctor-live-test` | `072e9307` | 1 | 1 failed, 1657 passed: the ticket-store lock again |
| `pyforge-doctor-live-test`, one of three runs in a row | `072e9307` | 1 | 1658 passed; then the speed budget test failed, median 5.34 s of CPU |
| `detectors-ci` | `072e9307` | 1 | `docs-currency` is the one with findings |
| `detectors-ci` | `0328a5fd` | 1 | `docs-currency`, and `home-path-citations`: this file cited a path under a home folder. Fixed in the next commit |
| `detectors-ci` | `42a8b0ab` | 1 | 59 detectors selected; `docs-currency` is the one with findings; `platform-policy-suite` measured nothing |
| `detectors-ci` | `5696fdee` | 1 | `docs-currency`, and `ticket-trace`: this file did not name `CHNSTN-CAP-9`. Fixed in `42a8b0ab` |
| `detectors-ci` | `3ff574c3` | 1 | `docs-currency`; this file was not tracked yet |
| `pyforge-doctor-live-test` | `5696fdee` | 1 | 1658 passed; then 1 failed, 3 passed: the speed budget test, median 7.92 s of CPU against 5.0 s |
| `pyforge-doctor-live-test` | `3ff574c3` | 1 | 1 failed, 1657 passed: `test_live_sources_ticket_trace.py`, `timed out waiting for ticket store` |
| `pyforge-doctor-live-test` | first commits | 1 | 1 failed, 1657 passed: the same test and message |
| steward trigger map | before `0857934f` | 1 | 3 failed, 66 passed: the new module was not in `ROOT_HANDOFF_INPUTS` |
| `test_check_speed_budget.py` alone | `42a8b0ab` | 0 | 4 passed |
| `pyforge-doctor-live-test`, the other two of those three runs | `072e9307` | 0 | 1658 passed, then 4 passed, in each |
| `pyforge-doctor-live-test`, three runs in a row | `d0845972`, the base | 0 | each of the three exit 0 |
| `pyforge-doctor-test` | `072e9307` | 0 | 3514 passed |
| `pyforge-doctor-live-test` | `3ff574c3` | 0 | 1658 passed, then 4 passed |
| `pyforge-doctor-live-test` | first commits | 0 | 1658 passed, then 4 passed |
| `test_live_sources_ticket_trace.py` alone | first commits | 0 | 1 passed |
| `pyforge-doctor-test` | `3ff574c3` | 0 | 3514 passed |
| steward trigger map | `0857934f` | 0 | 69 passed; `git diff 0857934f 3ff574c3 --stat` names the standard and nothing else |
| steward `test_cap_citations.py` | `3ff574c3` | 0 | 23 passed |
| `lint-types` | `3ff574c3` | 0 | the `[lint-types]` ruff, ruff-format and mypy lines read `ok`; `[target-version] ok`; `[precommit-config] ok` |
| `deferred-work-check` | before the row's title was reworded | 0 | `every Tier-3 deferral has a tracked twin` |
| `ticket-trace` | the tree of `42a8b0ab` | 0 | `guild: 30 requirement ids declared` and no gap |

The ticket store lock waits 30 seconds (`_bmad/method/scripts/tickets.py:3152`). Counting the nine full live runs on
this branch, three were red on the lock timeout and two on the speed budget test. Both tests passed when their module ran alone,
and the three runs at `d0845972` passed. The lock timeout also happens without this change: doctor Story 88.2's lane logs
the same test and message (`gate-doctor-live.txt` in that lane's scratch folder), and `git log --all`
lists the new module on this branch alone. `test_live_sources_one_chain_standard.py` starts `git check-ignore` and no
`tickets.py`. I did not show whether three more tests in the suite change how often `tickets.py` callers overlap.

`doctor check` CPU, one warm-up and five runs a side, alternating (`ab_check.py` in the lane's scratch folder): median
3.84 s and 4.37 s on this branch, 3.96 s and 4.33 s at `d0845972`. The budget is 5.0 s.

`docs-currency` pages at `3ff574c3` against `d0845972` (6 red at the base, 9 on the branch):

- New through this change: `docs/how-to/one-chain-station-ops.md` and `docs/how-to/run-and-understand-detectors.md`
  (both list the standard as a source), and `docs/reference/roadmap.md` (its generator counts 89 open doctor entries
  where the page says 88).
- Red at the base, with the standard added as a stale source: `docs/explanation/one-chain-lock-and-mop.md` and
  `docs/explanation/the-tier-model-and-data-flow.md`.

I stopped one `lint-types` and `detectors-ci` run before it finished, to correct a sentence in section 2, so it has no
verdict. Not run: `spec_surface_check.py` by itself, the roadmap regeneration and the full `pr-preflight`, which the brief leaves
to the lead. The `spec-surface` detector inside `detectors-ci` passed.

## Review
