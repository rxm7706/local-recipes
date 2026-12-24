---
title: "48.1: every harness finds current conda-forge facts"
type: docs
ticket: 1
created: '2026-12-23'
status: built
story: 48-1-every-harness-finds-current-conda-forge-facts
spec: spec-pyforge-scribe
difficulty: easy
flag-exempt: docs-only
covers: [SCRIBE-CAP-45, SCRIBE-REQ-28]
surface: [".claude/docs/cfe-upstream-knowledge-base.md", "docs/reference/cfe-upstream-agent-card.md", "docs/reference/agents-md-on-trigger.md", "docs/reference/roadmap.md", "docs/map.yaml", "docs/MAP.md", ".agents/memory/**", "docs/dreams/pyforge-scribe.md", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml"]
---

# 48.1 plan

## Intent

Close the conda-forge knowledge-reach gap named in the 2026-12-23 Dream seed.

## Tasks

1. Land the audit's draft as the dated snapshot, with its versions in the frontmatter.
2. Correct each fact the five verification lanes corrected, and put the 145 findings in one table.
3. Write the harness-neutral card. It points at the skill and restates no rule.
4. Add the on-trigger entry, the `docs/map.yaml` row and the team-memory reference record.
5. Render `docs/MAP.md`, the roadmap and the TEA matrix with their own generators.

## Verification

- `pixi run -e pyforge-guild docs-map-hygiene-check`
- `pixi run -e pyforge-guild docs-currency-check`
- scribe's `tests/meta`, the team-memory cases

## Result

Built 2026-12-23. Each row was read or run in the building session.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| snapshot | `.claude/docs/cfe-upstream-knowledge-base.md:2` `verified-against:` | read by Story 48.2's test | pass |
| corrections | `.claude/docs/cfe-upstream-knowledge-base.md:228` (`recipe:`), `:238` (string methods), `:241` (`context.python_min`), `:316` and `:371` (the configuration files), `:428` (R1-004) | rattler-build 0.81.0 renders of scratch recipes for the string methods, the suffix variables, `context.python_min` and `downstream:`; `build -v` for the configuration search path | each as the snapshot states |
| findings | `.claude/docs/cfe-upstream-knowledge-base.md:513` to `:657` | a script over the table and the five verdict files | 145 rows, each id once: 132 `HOLDS`, 10 `FIXED`, 2 `DOES-NOT-HOLD`, 1 `OPERATOR-DECISION` |
| card | `docs/reference/cfe-upstream-agent-card.md:15` the skill first; `:58` and `:68` the checks | the card's render command on `recipes/acres`, with both variant files and with the platform file only | exit 0; exit 1, `undefined value` |
| pointers | `docs/reference/agents-md-on-trigger.md:30` and `:194` | read | pass |
| map | `docs/map.yaml:317`, `docs/MAP.md:260` | `docs-map-hygiene`; `docs-currency` | ok; no finding on a page of this Story |
| record | `.agents/memory/hubs/skills-tooling.md:32` | scribe `tests/meta`, whole | 721 passed, 1 skipped |

The lanes' verdict files give 129 `HOLDS` and 7 fixed, and leave 6 findings to the lead. Those 6 were read on the branch at `d18cf922`: 3 are fixed and 3 still hold, which is where the table's counts come from.

Left for the lead: the spec-surface stamp, and the status column of the snapshot's section 6 as other lanes land. This build did not mark `done`.
