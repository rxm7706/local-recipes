---
title: '72.2: team memory matches the CI merge gate'
type: feature
ticket: 2
created: '2026-12-31'
status: in-review
story: 72-2-team-memory-matches-the-ci-merge-gate
spec: spec-pyforge-scribe
difficulty: low
interactive: false
review: none
baseline_revision: c15cca2fd05ea0ada6a4fed26cfde9eb36154e80
flag:
  key: pyforge.scribe.gate.team_memory
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "the team-memory check runs"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
surface:
  - .agents/memory/**
  - .cursor/rules/team-memory-index.mdc
  - src/shared/packages/pyforge-scribe/tests/**
  - src/platform/config/flags.json
  - src/platform/config/flag-overlays.json
context:
  - docs/dreams/pyforge-scribe.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-instructions-name-the-ci-merge-gate/tickets/story-team-memory-matches-the-ci-merge-gate.md
---

## Intent

Team memory states that CI holds the merge gate, that no session hook denies a skipped local preflight, and that GitHub auto-merge is on. Dated rulings stay as written; each amendment is a new record that supersedes the old one.

## Approach

1. Write the failing flag test and the live team-memory currency test.
2. Register `pyforge.scribe.gate.team_memory`.
3. Capture the new records with `scribe capture`, supersede stale live records, and regenerate the Cursor index if `MEMORY.md` changes.

## Verification

- `src/shared/packages/pyforge-scribe/tests/unit/test_team_memory_flag.py`
- `src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_matches_the_ci_merge_gate.py`
- `src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_currency.py`

## Verification & AC Proof

| ID | Implementation | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| SCRIBE-CAP-52 skip | `.agents/memory/hubs/preflight-gates.md` | live read-through test | hub states no session hook denies a skipped local preflight |
| SCRIBE-CAP-52 auto | `.agents/memory/hubs/landing-ledger.md` | live read-through against `gh api repos/rxm7706/local-recipes` | `allow_auto_merge` true; hub states auto-merge is on |
| SCRIBE-CAP-52 rulings | `.agents/memory/hubs/project.md` | live read-through test | D2 and D3 amendments of 2026-12-29 recorded; dated rulings stay |
| SCRIBE-CAP-52 stale | live team-memory records | search of current records | no current record requires a full preflight before a push |
| SCRIBE-CAP-52 decisions | `.agents/memory/hubs/project.md` | live read-through test | 12 decisions of 2026-12-29 recorded |
| SCRIBE-CAP-52 amendments | `.agents/memory/hubs/project.md` | live read-through test | eight decisions of 2026-12-30 recorded |
| SCRIBE-CAP-52 mason answer | `.agents/memory/hubs/project.md` | live read-through test | only MASON-REQ-45 removed from MASON-CAP-7 |
| SCRIBE-CAP-52 ledger answer | `.agents/memory/hubs/project.md` | live read-through test | later-phase capabilities stay pending until Stories are minted |
| SCRIBE-CAP-52 exemption answer | `.agents/memory/hubs/project.md` | live read-through test | three exemptions retired for new Stories |
| SCRIBE-CAP-52 flag states | `src/platform/config/flags.json` | `src/shared/packages/pyforge-scribe/tests/unit/test_team_memory_flag.py` | ON and OFF both run; live key default on |

Commands: `pixi run -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_matches_the_ci_merge_gate.py src/shared/packages/pyforge-scribe/tests/unit/test_team_memory_flag.py -q` exit 0 (12 passed). Review FAIL heal: leftover live records superseded; the stale-record test now catches `run the full preflight, push`, `never push between`, `Detectors receipt check refuses`, and `Detectors job … waits`.
