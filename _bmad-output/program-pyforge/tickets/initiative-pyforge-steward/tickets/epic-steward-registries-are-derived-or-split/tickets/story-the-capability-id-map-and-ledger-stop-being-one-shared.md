---
id: 1
type: story
title: "the capability id map and ledger stop being one shared rewrite"
parent: epic-steward-registries-are-derived-or-split
covers: [STEWRD-CAP-220]
after: []
refined: true
hitl: false
risk: high
flag:
  key: pyforge.steward.derived_registries
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "the id map and ledger stay one shared file each"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
context: ["docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-registries-are-derived-or-split/epic-steward-registries-are-derived-or-split.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md"]
surface: ["src/shared/packages/pyforge-steward/**", "scripts/bmad_v7_fold.py", "docs/foundry/**", "docs/governance/**", "_bmad-output/program-pyforge/tickets/**/initiative-*.md", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/test-architecture.md"]
---

# the capability id map and ledger stop being one shared rewrite

## Description

Finishing a Story needs no id-map edit, and two capability mints touch different ledger files. Status changes stop committing one shared registry.

A derived map that drops a live capability hides work from the ledger, so this is high risk.

## Requirements

- **STEWRD-CAP-220 — map:** The capability id map shall be derived from the initiative tickets.
- **STEWRD-CAP-220 — finish:** WHEN a Story finishes, the change shall need no hand edit of the capability id map.
- **STEWRD-CAP-220 — ledger:** Steward shall store each capability-ledger decision in its own file.
- **STEWRD-CAP-220 — mint:** WHEN two branches mint unrelated capabilities, they shall touch different ledger files.
- **STEWRD-CAP-220 — header:** The per-capability ledger files shall carry no `updated` or `source_sha` header.
- **STEWRD-CAP-220 — landing:** Derived capability-ledger rows shall stay on the landing path.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`.
- Not in this Story: the oracle map, pixi-derived pages and CI configuration, which Story 243.2 carries.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| STEWRD-CAP-220 map | the initiative tickets | the id map matches the derived rows | generator check |
| STEWRD-CAP-220 finish | a finished Story | no id-map edit is required | meta-test |
| STEWRD-CAP-220 ledger | two capability decisions | each decision is its own file | meta-test |
| STEWRD-CAP-220 mint | two unrelated capability mints | they touch different ledger files | unit test |
| STEWRD-CAP-220 header | a per-capability ledger file | it has no updated or source_sha header | meta-test |
| STEWRD-CAP-220 landing | a landing that ships a capability | the derived row is written on the landing path | unit test |
| STEWRD-CAP-220 flag states | `pyforge.steward.derived_registries` in each of its states | each state behaves as declared | `src/shared/packages/pyforge-steward/tests/unit/test_derived_registries_flag.py` |

Verify:

- STEWRD-CAP-220 map: given the initiative tickets, the id map matches the derived rows (generator check).
- STEWRD-CAP-220 finish: given a finished Story, no id-map edit is required (meta-test).
- STEWRD-CAP-220 ledger: given two capability decisions, each decision is its own file (meta-test).
- STEWRD-CAP-220 mint: given two unrelated capability mints, they touch different ledger files (unit test).
- STEWRD-CAP-220 header: given a per-capability ledger file, it has no updated or source_sha header (meta-test).
- STEWRD-CAP-220 landing: given a landing that ships a capability, the derived row is written on the landing path (unit test).
- STEWRD-CAP-220 flag states: `src/shared/packages/pyforge-steward/tests/unit/test_derived_registries_flag.py` runs `pyforge.steward.derived_registries` in each of its states.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-registries-are-derived-or-split/epic-steward-registries-are-derived-or-split.md, Outcome
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-220
- dream — docs/dreams/pyforge-steward.md, 2026-12-30

## Notes

- This Story does not wait on Epic 241.
- Hand-decided ledger fields stay per capability.
