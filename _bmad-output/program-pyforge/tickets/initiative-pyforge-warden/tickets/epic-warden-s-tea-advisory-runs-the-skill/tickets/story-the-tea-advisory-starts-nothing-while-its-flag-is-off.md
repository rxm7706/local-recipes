---
id: 2
type: story
title: "the TEA advisory starts nothing while its flag is off"
parent: epic-warden-s-tea-advisory-runs-the-skill
covers: [WARDEN-REQ-52, WARDEN-CAP-23]
after: [1]
refined: false
hitl: false
risk: medium
flag:
  key: pyforge.warden.tea_test_review
  provider: openfeature-file
  default: {production: off, staging: off, dev: off}
  scope: global
  fallback: "an enabled tea-test-review scanner starts no runner, and the report's advisory section holds one skip record that names the flag"
  cleanup: 90 days after ON in every environment (Q4)
---

# the TEA advisory starts nothing while its flag is off

## Description

The flag `pyforge.warden.tea_test_review` joins the one flags tree, off by default. While it is off, a scan whose operator enabled `tea-test-review` and named a runner starts no runner, and the advisory section holds one skip record that names the flag. With the flag on the scanner behaves as Story 40.1 built it. `warden scan --self-check` and the how-to say how an operator turns the flag on.

## Requirements

Verify: a test with a stand-in runner that records its start fails while the flag is not read and passes after: with the flag off the runner is not started, the report holds one skip record that names the flag, and the verdict, the rungs and the exit code are those of the same scan without the scanner; with the flag on the runner starts and Story 40.1's tests pass; the flag's key is in the flags tree with the metadata its neighbours carry and flag-gate-check exits 0 with the flag block in the Story files of 40.1 and 40.2; self-check and the how-to name the flag; no test starts a harness session; warden's two suites exit 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-warden-s-tea-advisory-runs-the-skill/epic-warden-s-tea-advisory-runs-the-skill.md
