---
type: epic
title: "The gates bind every machine and every PR (spec-pyforge-steward CAP-154, CAP-159, CAP-165 and CAP-183, amended)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-154, STEWRD-CAP-159, STEWRD-CAP-165, STEWRD-CAP-183, STEWRD-CAP-186]
sources: []
companions: []
after: []
status: done
risk: low
---

# The gates bind every machine and every PR (spec-pyforge-steward STEWRD-CAP-154, STEWRD-CAP-159, STEWRD-CAP-165 and STEWRD-CAP-183, amended)

## Description

Minted 2026-11-29 from the station Dream's entry of the same date, "the gates bind every machine and every PR, and the Cursor pilot runs under them", on the operator's rulings D1, D8, D14, D18, D19 and D20 of 2026-11-29 (the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`, sections 1, 2, 5 and 6). The burn-down of PR #2460 skipped the preflight on 60 of 72 pushes from one tmpfs `TMPDIR`; CI's detectors sweep is advisory; cloud sessions install no git hooks; the session hook stops silently on an old interpreter. Phase 1 of the harness-parity effort, one PR with doctor Epic 77, steward Epic 156, scribe Epic 42 and marshal Epic 135.

**HARD boundaries:**
- The detectors sweep stays advisory (spec-pyforge-marshal:MARSHL-CAP-97); only the two new steps block, each re-running its source after the sweep with its exit code standing.
- `steward init` still installs nothing and writes nothing; a new requirement is a row, and only a new kind of probe is code.
- Adding `gh-pr-merge-admin` to `session_denials` is a governance act landed with its PR; the hook still asserts its matchers equal the list.
- The operator applies the ruleset on GitHub; an agent never does.
- No `pixi add` and no `pixi update`; no hand edit of `SPEC.md` or `sprint-status-ledger.yaml`.

## Outcome

Minted 2026-11-29 from the station Dream's entry of the same date, "the gates bind every machine and every PR, and the Cursor pilot runs under them", on the operator's rulings D1, D8, D14, D18, D19 and D20 of 2026-11-29 (the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`, sections 1, 2, 5 and 6).

## Requirements

- STEWRD-CAP-154: the pre-commit set: attribution lines and un-preflighted pushes are refused by hooks, not prose
- STEWRD-CAP-159: the preflight answers in under a minute
- STEWRD-CAP-165: the protected refs are declared once, the live rulesets are proven to match, and no session deletes what would orphan commits
- STEWRD-CAP-183: one read-only verb says whether this machine can do desktop, container or pod work, from a tracked list of checks
- STEWRD-CAP-186: a fixed row's test is proved to fail without its fix
- DOCTOR-CAP-102: a resolved row's fix survives the branch, and a test-only row touches only tests
- DOCTOR-CAP-29: evidence-grounded verdict recording, four verdicts
- DOCTOR-CAP-84: documentation currency: every mapped page is generated, authored-and-verified, or a pointer, and the change that invalidates a page reds the PR that made it
- MARSHL-CAP-97: detector trigger, advisory
- SCRIBE-CAP-27: The session contract reaches every harness from one file

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-154, STEWRD-CAP-159, STEWRD-CAP-165, STEWRD-CAP-183, STEWRD-CAP-186 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 155` (ledger key `epic-155`: done).
