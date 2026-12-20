---
title: "Chain-completeness accepts the ids a Parked or Dropped line names"
ticket: 7
status: done
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-converted-history-passes-v7-s-rules-and/epic-doctor-s-converted-history-passes-v7-s-rules-and.md
  - docs/dreams/pyforge-doctor.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py
  - _bmad/method/scripts/tickets.py
  - src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_completeness.py
---

# Plan: chain-completeness accepts the ids a Parked or Dropped line names (Story 84.7, DOCTOR-CAP-108)

## Intent

`chain-completeness` (INV-A) read an id on an initiative ticket's `Parked:` or `Dropped:` Notes line as uncovered, where
`tickets.py trace` and `ticket-trace` accept it. The Story makes INV-A read those lines through `tickets.py`'s own
`_parked_ids`, from Doctor's checkout copy, once per initiative, and then retires the source's advisory entry under
operator ruling (ci) of 2026-12-17, which kept the source advisory until its count of FAIL findings is zero. No id is
parked or dropped by this Story.

## Scope

The Story's first scope was `board.py`, its test file, `scripts/detectors.py` and the two how-to pages named in its
`surface`. Ruling (ci) names the Story that brings the count to zero as the one that finishes the flip, so review round 1
(2026-12-19) added what the flip leaves behind, all of it this Story's:

- `tests/scripts/test_detectors_doctor_sources.py`: the tests of the advisory mechanism put their own entry in
  `_ADVISORY_SOURCES` with `monkeypatch.setitem`, and a test pins the set empty.
- `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py` and `tests/unit/test_preflight_scope.py`:
  `chain-completeness-check` is back in `FAST_CORE_TASKS` (five tasks), as the comment above that tuple promised.
- `pixi.toml` (the `chain-completeness-check` description), the generated `docs/how-to/pixi-tasks.md`,
  `docs/how-to/run-and-read-pr-preflight.md` and `docs/reference/judgement-vocabulary.md`: none calls the source advisory
  or outside the fast core any more.

## Red first

Run from the repo root with `--frozen`, `origin/main`'s `board.py` (`git show be640d0003:<path>`) loaded in place of the
module on a scratch runner, since the tests import it by name:
`pixi run --frozen -e pyforge-doctor python <scratch runner> src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_completeness.py -q`
exited 1, 3 failed (the Parked case, the Dropped case and the several-ids case), 36 passed (the own-initiative-only guard
among them). With this branch's `board.py`, `pixi run --frozen -e pyforge-doctor python -m pytest <the same file> -q`
exited 0, 39 passed.

## Result

Count of FAIL findings of `chain-completeness` on the live tree, `python -m pyforge.doctor.sources chain-completeness`,
exit code read:

| Tree | Exit | FAIL findings |
| --- | --- | --- |
| `origin/main` `board.py` (before) | 2 | 3: `MARSHL` 24 ids, `GLDCHR-CAP-1`, `-2`, `-4` to `-8` (7 ids), `CHNSTN-CAP-4` |
| this branch (after) | 0 | 0: "every capability line is covered and entries and plans agree" |

The after run is `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources chain-completeness`; the before run
is the same command with `origin/main`'s `board.py` on the scratch runner. The three findings were the 32 ids the
operator's rulings (dt), (du), (ea) and (dy) park or drop on the marshal and guild initiatives' Notes lines; none is
parked or dropped by this Story.

Review round 1's gates, each exit code read from WT's root:
`pixi run --frozen -e pyforge-doctor pyforge-doctor-aggregate-scripts-test` 0 (82 passed),
`pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test` 0, `pixi run --frozen -e pyforge-steward pyforge-steward-test` 0.
