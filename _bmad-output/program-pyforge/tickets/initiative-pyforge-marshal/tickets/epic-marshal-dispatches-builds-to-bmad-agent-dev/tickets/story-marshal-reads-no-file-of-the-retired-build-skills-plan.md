---
title: "141.3: marshal reads no file of the retired build skills"
type: chore
ticket: 3
created: '2026-12-23'
status: in-progress
story: 141-3-marshal-reads-no-file-of-the-retired-build-skills
spec: spec-pyforge-marshal
difficulty: medium
covers: [MARSHL-CAP-44, MARSHL-CAP-159, MARSHL-CAP-309, MARSHL-CAP-310, MARSHL-REQ-260]
surface: ["src/shared/packages/pyforge-marshal/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/**", "docs/dreams/pyforge-marshal.md", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
---

# 141.3 plan

## Intent

The estate carries neither `bmad-build` nor `bmad-build-auto` (steward Story 170.5). Marshal's park says so,
and nothing of marshal's reads a file of the two skills.

## Tasks

1. Write a test that holds the park's reason to both causes and to the release that un-parks; run it red.
2. Name the second cause, a build skill the estate no longer carries, and `bmad-agent-dev` as the skill the
   un-parking release drives, in `PARKED_REASON`.
3. Point the flag-mandate tests at `_bmad/custom/bmad-agent-dev.toml`, the file that carries the builder
   mandate and the flag-mandate lens since steward Story 170.3.
4. Drop the two skills' paths from the surfaces of `marshal-policy.toml` and from the tests that name them.
5. Run both halves of the marshal suite in `-e pyforge-marshal`.

## Verification

- `pixi run -e pyforge-marshal pyforge-marshal-test`
- `pixi run -e pyforge-marshal pyforge-marshal-live-test`
- `pixi run -e pyforge-guild detectors-ci`
