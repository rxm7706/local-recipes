---
id: 59
type: story
title: "a performance kit measures the preflight on each machine"
parent: epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas
covers: [STEWRD-CAP-175]
after: []
refined: true
hitl: false
risk: low
flag:
  key: pyforge.steward.parallel_perf_kit
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "the kit stops before it clones or runs anything"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
context: ["docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas/epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md"]
surface: ["evals/parallel-perf/**", "scripts/parallel_perf_switch.py", "tests/scripts/test_parallel_perf_kit.py", "scripts/spec_surface_allowlist.txt", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "src/shared/packages/pyforge-core/tests/unit/test_flags.py", "src/platform/tests/test_openfeature_file_flags.py", "docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "scripts/.spec-surface-baseline.json"]
---

# a performance kit measures the preflight on each machine

## Description

An operator runs one kit on any Linux machine. It times the local preflight, alone and with up to four at once.

- **Why:** some fixes for a slow preflight are code or process, and some are hardware. The kit keeps them apart. Two machines at the same commits show the hardware. One machine at two commits shows the code.
- **What it holds:** the frozen commits, the run scripts, a comparison, the prompt for an agent that runs it, and one results folder per machine and date.
- **First results:** the Framework 16 run of 2026-12-31, with its report.

It measures and never gates, so a wrong number costs a wrong priority and nothing else. That is low risk.

## Requirements

- **STEWRD-CAP-175 — record:** WHEN an operator runs the kit with a label, the kit shall write that machine's facts to `results/<label>/<date>/`.
- **STEWRD-CAP-175 — results:** WHEN a run ends, the kit shall write its wall time, CPU seconds, peak memory and lane results to that folder.
- **STEWRD-CAP-175 — refuse:** IF two result folders differ in both the machine and the commits, THEN the comparison shall refuse and print no table.
- **STEWRD-CAP-175 — private:** The kit's result files shall hold no home path, user name or host name.
- **STEWRD-CAP-175 — frozen:** The kit shall name every commit it measures by its full hash.
- **STEWRD-CAP-175 — quiet:** IF another preflight, test suite or environment install runs, THEN the kit shall start no run.
- **STEWRD-CAP-175 — dead run:** IF a run ends without a journal row of its own, THEN the kit shall write no result for it.
- **STEWRD-CAP-175 — fit:** IF two or three runs fit in memory at once, THEN the kit shall run that many.
- **STEWRD-CAP-175 — one fits:** IF only one run fits in memory, THEN the kit shall skip the parallel runs and say so.
- **STEWRD-CAP-175 — tag:** The comparison shall never set a smaller parallel run beside a run of four.
- **STEWRD-CAP-175 — platform:** IF the machine has no systemd, THEN the kit's run script shall stop with a message that names the reason.
- **STEWRD-CAP-175 — separate:** WHEN the kit runs a second time or under a second label, the kit shall leave earlier results unchanged.
- **STEWRD-CAP-175 — flag:** WHILE `pyforge.steward.parallel_perf_kit` is off, the kit shall stop before it clones or runs anything.

## Invariants & Boundaries

- Must not change: `pr-preflight`, its lanes, its journal and its budgets.
- Must not change: any system setting, the power mode included.
- Not in this Story: a macOS version of the run scripts, and every fix that the first report proposes.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| STEWRD-CAP-175 refuse | two result folders with another machine and other commits | a refusal and no table | unit test, `tests/scripts/test_parallel_perf_kit.py` |
| STEWRD-CAP-175 private | raw files that hold a home path, a user name and a host name | no result file holds them | unit test, `tests/scripts/test_parallel_perf_kit.py` |
| STEWRD-CAP-175 frozen | the tracked inputs file | every commit is a 40-character hash | unit test, `tests/scripts/test_parallel_perf_kit.py` |
| STEWRD-CAP-175 quiet | another preflight, test suite or install runs | exit 3 and no run starts | unit test, `tests/scripts/test_parallel_perf_kit.py` |
| STEWRD-CAP-175 dead run | a run that dies, and an older journal row | no result for that run | unit test, `tests/scripts/test_parallel_perf_kit.py` |
| STEWRD-CAP-175 fit | memory for two full runs | two runs under their own tag | unit test, `tests/scripts/test_parallel_perf_kit.py` |
| STEWRD-CAP-175 one fits | memory for one run | no parallel run, and a message that says so | unit test, `tests/scripts/test_parallel_perf_kit.py` |
| STEWRD-CAP-175 platform | a machine without systemd | the run script stops and names the reason | unit test, `tests/scripts/test_parallel_perf_kit.py` |
| STEWRD-CAP-175 separate | a second run and a second label | the earlier results are unchanged | unit test, `tests/scripts/test_parallel_perf_kit.py` |
| STEWRD-CAP-175 flag states | `pyforge.steward.parallel_perf_kit` in each of its states | on runs, off stops before a clone | unit test, `tests/scripts/test_parallel_perf_kit.py` |
| STEWRD-CAP-175 record | one real `touched` run of one pull request on a quiet machine | one result row with wall time, CPU seconds, peak memory and lanes | attended run |

Verify: `python3 evals/parallel-perf/kit/compare.py` on the tracked Framework 16 folder against itself prints ratio 1.00 in every row and exits 0.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas/epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas.md
- dream — docs/dreams/pyforge-steward.md, 2026-12-31, A performance kit measures the local preflight on each machine
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-175

## Notes

- Decision: 2026-12-31 — operator: "Folder, then PR", chosen for "I build it in a local folder now and open a PR for it after this report".
- Decision: 2026-12-31 — the lead session, not the operator: no new capability, no macOS version in this Story, and a permanent flag, because the kit has no rollout that ends. STEWRD-CAP-175 already states the wall times the preflight must meet, and this kit measures them on a named machine.
