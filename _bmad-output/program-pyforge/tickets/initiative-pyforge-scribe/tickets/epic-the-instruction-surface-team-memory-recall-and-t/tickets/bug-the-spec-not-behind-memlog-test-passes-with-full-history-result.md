---
title: "the spec-not-behind-memlog test passes with full history"
ticket: 13
status: built
interactive: false
review: none
baseline_revision: "b1120abb14dbbd451e3f28a8b2701a0bdaaa10b1"
---

# 44.13 result

The entry covers `SCRIBE-CAP-35`. Status is `built`. Independent review is a later session.

BUG-03 holds: the test already passes with full history on this worktree. No code, known-row, ticket, or memlog change was made.

## Verification & AC Proof

Runs of 2026-12-31 on branch `w4-44-13` at `b1120abb14dbbd451e3f28a8b2701a0bdaaa10b1`. The clone is not shallow: `git rev-parse --is-shallow-repository` printed `false`. `git rev-list --count HEAD` is 1580, so the judgment has full history.

`judge` sets `full_history = not is_shallow(root)` at `src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py:248`. `is_shallow` reads `git rev-parse --is-shallow-repository` at `:125-126`. The live-tree test is `test_live_tree_no_initiative_ticket_is_behind_its_memlog` at `:281-289`. The known-rows file `src/shared/packages/pyforge-scribe/tests/meta/data/spec_behind_memlog_known.json` is `{}`.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| BUG-01 full history | no code change; tree at `b1120abb14dbbd451e3f28a8b2701a0bdaaa10b1` | `pixi run -e pyforge-scribe pytest src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py` | exit 0; 35 passed in 4.91s, then 35 passed in 4.68s |
| BUG-01 clone | `test_spec_not_behind_memlog.py:125-126`, `:248` | `git rev-parse --is-shallow-repository` | printed `false`; exit 0 |
| BUG-02 live | `test_spec_not_behind_memlog.py:281-289`; `data/spec_behind_memlog_known.json` is `{}` | `pixi run -e pyforge-scribe python ~/.cache/pyforge-preflight-tmp/w4-44-13/confirm_live_full_history.py` | exit 0; `is_shallow=False`; `full_history=True`; `problem_count=0`; initiatives herald, marshal, atlas, warden, mason, doctor, scribe, steward, guild |
| BUG-03 no-change proof | this result file; the ticket was not edited | re-read of the runs above | the test already passed with full history; no code change |

### Recorded module run

```
pixi run -e pyforge-scribe pytest src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py
...
============================== 35 passed in 4.68s ==============================
TEST_EXIT=0
```

### Live-tree confirmation

```
repo_root=/home/rxm7706/UserLocal/Projects/Github/rxm7706/local-recipes-wt-w4-44-13
is_shallow=False
full_history=True
initiatives=herald,marshal,atlas,warden,mason,doctor,scribe,steward,guild
problem_count=0
CONFIRM_EXIT=0
```

## Not run or not verified

- Scribe's two full suites and steward's trigger-map test: no test was added.
- `detectors-ci`, `pr-preflight`, and a spec-surface stamp.
- A shallow CI clone of this SHA: BUG-01 and BUG-02 ask for full history.

## Follow-ups

None from this build.
