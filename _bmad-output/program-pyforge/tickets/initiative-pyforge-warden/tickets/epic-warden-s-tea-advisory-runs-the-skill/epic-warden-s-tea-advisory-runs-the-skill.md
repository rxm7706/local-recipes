---
type: epic
title: "Warden's TEA advisory runs the skill (WARDEN-REQ-51)"
parent: initiative-pyforge-warden
covers: [WARDEN-REQ-51, WARDEN-REQ-52, WARDEN-CAP-23]
sources: [docs/dreams/pyforge-warden.md]
companions: []
after: []
status: done
risk: medium
refined: true
---

# Warden's TEA advisory runs the skill (WARDEN-REQ-51)

## Description

Minted 2026-12-24 from the station Dream's entry of that date, "Warden's TEA advisory runs the skill, by the operator's ruling". Warden's optional scanner `tea-test-review` runs a command from TEA's command-line package, which the operator ruled out of the lock on 2026-12-24. Asked what should happen to the advisory, the operator chose "Run it through the skill". Story 40.2 was added on the same date from the entry "The TEA advisory gets its flag".

## Outcome

With the flag on, the scanner enabled and a runner named by the operator, warden's scan reports TEA's review of the diff as an advisory, produced by the skill `bmad-tea-test-review`. With the flag off or no runner named, an enabled scanner's scan says the advisory did not run and why, and nothing else changes.

## Requirements

- WARDEN-REQ-51 (FR-51): WHEN the TEA advisory is enabled, Warden shall run the skill `bmad-tea-test-review` through the runner the operator names, never the removed command ← WARDEN-CAP-23
- WARDEN-REQ-52 (FR-52): WHILE the flag `pyforge.warden.tea_test_review` is off, Warden shall start no TEA review and report that the flag is off ← WARDEN-CAP-23
- WARDEN-CAP-23: WHEN its flag is on and `WARDEN_OPTIONAL_SCANNERS` enables `tea-test-review`, warden shall run BMAD TEA's test review against the diff, reporting its result as an advisory.

## Done when

- Stories 40.1 and 40.2 are done.
- With `WARDEN_OPTIONAL_SCANNERS` naming `tea-test-review` and a runner named, a test with a stand-in runner shows the skill's result reported as an advisory that moves no rung, status or exit code.
- With no runner named, the scanner reports that it did not run and names what is missing; no test and no default bundle starts a harness session.
- With the flag `pyforge.warden.tea_test_review` off, a named runner is not started, and the report says that the flag is off.
- No code path of the scanner runs the command `tea-test-review`.

## Boundaries

- A harness session starts only when the flag is on and the operator has enabled the scanner and named the runner; the estate's tests use a stand-in and start none.
- The advisory never gates: the fail-open contract of the scanner stands as it is.
- Non-goal: the `tea-test-review` review lens, which Story 173.2 moved to the skill; TEA's other command-line tools.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md
- dream — docs/dreams/pyforge-warden.md, the entries of 2026-12-24, "Warden's TEA advisory runs the skill, by the operator's ruling" and "The TEA advisory gets its flag"
