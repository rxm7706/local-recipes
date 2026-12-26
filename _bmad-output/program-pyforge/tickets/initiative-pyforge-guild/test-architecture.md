---
title: "Test Architecture — guild"
type: test-architecture
generator: bmad_tea_playwright.py
generator_version: 3.0.0
status: generated
station: guild
source_fingerprint: d007c071150fadde
story_count: 37
test_file_count: 0
coverage_target_unit: ">=80%"
coverage_target_integration: ">=70%"
---

# Test Architecture — PyForge Guild

This document is **machine-generated** by `bmad_tea_playwright.py` (v3.0.0). Do not hand-edit; re-run the generator after tickets or tests change.

## Executive Summary

- **Station:** `guild`
- **Source:** the initiative's ticket tree (`pyforge.core.ticket_tree`), and each ticket's declared surface
- **Stories parsed:** 37
- **Epics parsed:** 4
- **Test files inventoried:** 0 under `src/shared/packages/pyforge-guild/tests/`
- **Frameworks:** pytest (unit/integration/meta) + Playwright where present
- **Coverage targets:** unit ≥80%, integration ≥70% (gated by Story 19.3)
- **Source fingerprint:** `d007c071150fadde`

## Risk Assessment

### High-risk epics

- none observed

### Medium-risk epics

- none observed

### Low-risk epics

- Epic 1: The Charter's constants have one home, and doctor reads it from there
- Epic 2: The coverage-gate independence rule is enforced by the stations' work
- Epic 3: The feature-flag rule is enforced by the stations' work
- Epic 4: The one-chain-per-station rule is enforced by the stations' work

## Test Inventory

| Relative path | Level | Linked stories |
|---------------|-------|----------------|
| none observed | — | — |

## Story Coverage Matrix

| Story | Title | Linked test files |
|-------|-------|-------------------|
| 1.1 | doctor Story 21.4: `CONSTITUTIVE` is derived from the roster, not hardcoded b... | none observed |
| 1.2 | doctor Story 89.1: No reader keeps a hand-typed copy of a value the Charter f... | none observed |
| 1.3 | doctor Story 89.5: the roster-copy scan reads files that are not Python | none observed |
| 2.1 | doctor Story 24.1: The evaluator and the thresholds move out of marshal's pac... | none observed |
| 2.2 | doctor Story 24.2: An import-linter contract catches the class structurally | none observed |
| 2.3 | doctor Story 32.1: The gate's base normalizer names the remote-tracking ref | none observed |
| 2.4 | marshal Story 63.1: The station-tests lane picks suites from the remote-track... | none observed |
| 3.1 | doctor Story 34.1: The flag rule has a closed exemption list, a rule-date bas... | none observed |
| 3.2 | doctor Story 34.2: The flag gate ships in scripts, outside every station, and... | none observed |
| 3.3 | doctor Story 34.3: The flag gate reads the tree metadata — per-environment de... | none observed |
| 3.4 | doctor Story 34.6: A flag key shared by several done stories is judged agains... | none observed |
| 3.5 | doctor Story 34.7: A retired flag leaves the tree only by its owner, and neve... | none observed |
| 3.6 | doctor Story 34.4: Each station has a checked-in flag inventory of its runtim... | none observed |
| 3.7 | doctor Story 34.5: The flag gate reds a landed flagged story whose test does ... | none observed |
| 3.8 | marshal Story 74.1: The testing kit runs a story in both flag states through ... | none observed |
| 3.9 | marshal Story 74.2: Dispatch refuses a story the flag gate would red, before ... | none observed |
| 3.10 | marshal Story 74.3: bmad-agent-po, bmad-agent-dev and bmad-tea carry the flag mandate... | none observed |
| 3.11 | steward Story 76.1: The one flag tree carries per-environment values, so off ... | none observed |
| 3.12 | steward Story 76.2: Every flag in the tree carries its owner, story and clean... | none observed |
| 3.13 | steward Story 76.3: The ledger query's flags fold into the one tree and evalu... | none observed |
| 3.14 | doctor Story 89.2: A Story built under BMAD v7 is in the flag gate's scope | none observed |
| 3.15 | doctor Story 89.8: The closed list of flag exemptions holds a value for a pro... | none observed |
| 4.1 | doctor Story 25.1: A new Dream or Spec folder without a declared exemption is... | none observed |
| 4.2 | doctor Story 25.2: A product requirement minted after the rule date names its... | none observed |
| 4.3 | doctor Story 50.1: fr-without-cap resolves every arrow against a defined capa... | none observed |
| 4.4 | doctor Story 25.3: The ledger-regression verdict reads a re-key map, so a reb... | none observed |
| 4.5 | steward Story 111.1: The steward Spec's fold-cut capability text is restored,... | none observed |
| 4.6 | marshal Story 105.1: Every marshal PRD FR arrow names the Spec capability tha... | none observed |
| 4.7 | marshal Story 106.2: FR-144..FR-147 trace to the capabilities the fold dropped | none observed |
| 4.8 | marshal Story 114.1: Every marshal capability carries a marker that matches t... | none observed |
| 4.9 | marshal Story 114.2: No marshal capability or Constraint names a file, flag, ... | none observed |
| 4.10 | doctor Story 64.1: Doctor's source cites marshal's and the cutover's decision... | none observed |
| 4.11 | steward Story 120.3: Epic 44, the epic bindings and the chain standard say wh... | none observed |
| 4.12 | doctor Story 36.1: A fold-complete check proves each archived Dream's body is... | none observed |
| 4.13 | doctor Story 36.2: The sibling-drift check reads acknowledged Dreams under th... | none observed |
| 4.14 | doctor Story 37.1: docs/specs and docs/intake empty, and the legacy tier's in... | none observed |
| 4.15 | doctor Story 89.3: The chain standard draws the v7 tree | none observed |

## Quality Gates

| Gate | Target | Enforcement |
|------|--------|-------------|
| Unit coverage | ≥80% | Story 19.3 CI gate |
| Integration coverage | ≥70% | Story 19.3 CI gate |
| Forbidden placeholder token | zero occurrences | this generator (hard fail) |
| Idempotent regen | byte-identical on unchanged tree | FR-132 |
| Story-id coverage drift | every ticket of the initiative in matrix | `--check` (CAP-5 / Story 19.4) |

## Regeneration

```bash
python scripts/bmad_tea_playwright.py --project guild
python scripts/bmad_tea_playwright.py --all
python scripts/bmad_tea_playwright.py --project guild --check
python scripts/bmad_tea_playwright.py --all --check
```
