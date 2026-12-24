---
id: 1
type: story
title: "the TEA advisory runs the skill through a runner the operator names"
parent: epic-warden-s-tea-advisory-runs-the-skill
covers: [WARDEN-REQ-51, WARDEN-CAP-23]
after: []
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

# the TEA advisory runs the skill through a runner the operator names

## Description

The scanner stops looking for the command `tea-test-review`. When the operator has enabled it and named a runner (a command that runs the skill `bmad-tea-test-review` headless against the diff and returns its score and findings), the scanner runs that runner and reports the result as an advisory, with the fail-open contract it has today. With no runner named it reports that it did not run and what is missing. The Story states the runner's contract, and the how-to says how an operator names one.

## Requirements

Verify: a test with a stand-in runner fails while the scanner looks for the removed command and passes after, the advisory reported with its score and findings; a test with no runner named shows the did-not-run report naming the missing setting; a failing, slow or malformed runner degrades as the removed command's failures did; no test starts a harness session; the row that records the gap in steward's ledger is resolved with a line that cites path:line; warden's two suites exit 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-warden-s-tea-advisory-runs-the-skill/epic-warden-s-tea-advisory-runs-the-skill.md
