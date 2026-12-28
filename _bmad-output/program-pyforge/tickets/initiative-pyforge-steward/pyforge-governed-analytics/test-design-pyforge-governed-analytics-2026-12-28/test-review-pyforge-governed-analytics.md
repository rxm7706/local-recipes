---
type: test-review
producing-skill: bmad-tea-test-review (headless, spec-level)
run_key: suite-pyforge-governed-analytics-acceptance-specs
date: 2026-12-28
---

# Test review — acceptance specifications of pyforge-governed-analytics

Review set: the 21 feature files (155 scenarios) and 13 Playwright spec files under the test design. Context: the 42 Story files and the test design. No executable test exists yet, so the criteria that read code (fixtures, network interception, imports, try/catch, shared state) are carried into the framework's rules (`test-framework.md`) and re-checked when Story 227.1 lands; this run checks what a specification can show.

## Criteria checked

| Criterion | Rule |
| --- | --- |
| Test IDs | every scenario name starts with a unique id (`PRT-01`) |
| Priority | every scenario has one of `@P0`–`@P3` |
| Level | every scenario has a level tag |
| Assertions | every scenario has a Then |
| Focus | at most one When per scenario, at most eight steps |
| Determinism | no fixed wait; no unobservable assertion (should, maybe, appropriate) |
| Isolation | a mutating scenario is limited to a target |
| Dual state | a flag Story has an ON and an OFF scenario |
| Negative paths | a high-risk Story has a negative scenario |
| Selectors | a Playwright spec names `data-testid` or role selectors |

## Result: 100/100 (0 finding(s): high 0, medium 0, low 0)

No finding.

Unique scenario ids: 155 of 155.

## Carried to Story 227.1

- Fixtures compose (`page`, `as_user`, `flag_state`, `target`); no fixture reaches into another's state.
- Network-first: a Playwright spec registers its routes before `goto`.
- Data factories create each scenario's data with a unique suffix and remove it; no scenario depends on another's data.
- No `waitForTimeout`; waits are on a locator, a response or a `role=status` banner.
- An `if` around an assertion is a finding.
