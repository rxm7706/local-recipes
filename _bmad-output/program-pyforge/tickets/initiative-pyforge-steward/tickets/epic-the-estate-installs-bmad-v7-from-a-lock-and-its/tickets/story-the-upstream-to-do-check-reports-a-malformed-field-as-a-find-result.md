---
title: "the upstream to-do check reports a malformed field as a finding, and its rule covers an item either fix would clear"
ticket: 19
status: in-progress
---

# 164.19 result

## Verification & AC Proof

The Story is not done: two things its `verify` line asks are not met, and the Story stays `in-progress`.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| a list in `state`, `decided_by` or `target.kind` gives a finding | `scripts/upstream_todos_check.py:29`, `:31`, `:32`: the three sets of allowed values are tuples; read at `:144`, `:149`, `:185` | `tests/scripts/test_upstream_todos_check.py:154`, a list and a mapping in each of the three fields; `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_upstream_todos_check.py -q -p no:cacheprovider` | with the script unchanged, exit 1, `6 failed, 40 passed`, each failure a `TypeError` (`cannot use 'list' as a set element`, or `'dict'`). With the change, exit 0, `46 passed` |
| "and exit 2": NOT met | `scripts/upstream_todos_check.py:279` returns 1 for findings; `:270` and `:273` return 2 when the check could not run; `:5` says so | `scripts/upstream_todos_check.py --registry` on a scratch registry with `state: bogus`, script unchanged; then one with `state: [word]`, script changed | both exit 1. A finding of this check exits 1, not 2, as `docs/reference/judgement-vocabulary.md` has it for script detectors, so the line's two halves ("a finding and exit 2") cannot both hold without a second exit code for this one finding. None was added |
| each of the three untested findings has a test that fails with it removed | `scripts/upstream_todos_check.py:112`, `:124`, `:128`; tests at `tests/scripts/test_upstream_todos_check.py:173`, `:178`, `:185` | each `findings.append` line replaced by `pass` on a scratch copy, then the three tests run | unchanged, `7 passed`. Without the `items` finding, `3 failed`; without the mapping finding, `1 failed`; without the id finding, `3 failed` |
| the how-to says which `fix_kind` an item takes when either fix would clear it, and the two named items follow it: NOT met | `docs/how-to/track-upstream-todos.md:26` and `docs/foundry/upstream-todos.yaml` are unchanged | none | the rule is a judgement between readings, which the build brief says to hand to the lead. `node26-pymupdf-macos` already reads `feedstock` (`docs/foundry/upstream-todos.yaml:267`); only `refresh-langchainhub-packaging` reads `source` (`:336`) |
| `upstream-todos-check` exits 0 | `pixi.toml:1878` | `pixi run --frozen -e pyforge-guild upstream-todos-check` | exit 0, `OK: upstream-todos.yaml matches sbom-gaps upstream rows and draft rules` |
| the other checks | `pixi.toml:1537`, `:935` | each with `pixi run --frozen` in its environment | `scripts-lib-test` exit 0, 1767 passed, 3 skipped. `pyforge-doctor-scripts-test` exit 0, 2637 passed, 134 skipped. `lint-types` exit 0. Steward's trigger-map test, 69 passed. `pyforge-steward-test` exit 0, 3093 passed, 3 skipped, and 33 passed. `pyforge-steward-live-test` exit 1, 1 failed, 2655 passed, 4 skipped: `test_the_guild_covers_name_their_enforcing_work` names three guild epic entries, in files this Story does not change |

`tests/scripts/test_upstream_todos_check.py` skips whole in `pyforge-ci`, which has no PyYAML; it runs in
`pyforge-guild`, through `scripts-lib-test`. Not run: the full `pr-preflight` and `spec_surface_check.py`.

## Review
