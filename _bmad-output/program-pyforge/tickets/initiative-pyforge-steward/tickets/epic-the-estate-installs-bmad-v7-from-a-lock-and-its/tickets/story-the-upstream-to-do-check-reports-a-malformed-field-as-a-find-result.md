---
title: "the upstream to-do check reports a malformed field as a finding, and its rule covers an item either fix would clear"
ticket: 19
status: in-review
---

# 164.19 result

## Verification & AC Proof

The entry covers `STEWRD-CAP-167`. All runs below are of 2026-12-24. A finding of this check exits 1, and exit 2 means
the check could not run (`scripts/upstream_todos_check.py:281`, `:284`, `:290`).

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| V1: a list in `state`, `decided_by` or `target.kind` gives a finding and exit 1, by a test that fails on the check as it stood | `scripts/upstream_todos_check.py:29`, `:31`, `:32` are tuples, compared at `:144`, `:149`, `:185` | `tests/scripts/test_upstream_todos_check.py:154`, which asserts exit 1 at `:168`. Red: the current test file on a scratch copy with the script as at `d0845972`. Green: `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_upstream_todos_check.py -q -p no:cacheprovider` | red: exit 1, `12 failed, 43 passed`. Six of the failures are this test's six cases, on six `TypeError: cannot use` lines. The other six are the agreement cases below. Green: exit 0, `55 passed` |
| V2: each of the three untested findings has a test that fails with the finding removed | `scripts/upstream_todos_check.py:112`, `:124`, `:128`; tests at `tests/scripts/test_upstream_todos_check.py:173`, `:178`, `:185` | `mutate.py` from the first builder's scratch folder, run on this tree: it replaces one `findings.append` with `pass` on a copy and runs the three tests | `7 passed` with the script as written; `3 failed`, `1 failed` and `3 failed` with the findings at `:112`, `:124` and `:128` removed. `mutate_base.py` runs the test file as at `d0845972` the same way: `33 passed` with each one removed |
| V3: the how-to says which `fix_kind` an item takes when either fix would clear it | `docs/how-to/track-upstream-todos.md:26`-`:31` | `grep -n "" docs/how-to/track-upstream-todos.md \| sed -n 26,36p` | a cap copied from the project is `source`; a dependency or cap that a recipe adds on its own is `feedstock`, also when a release of another project would clear the item; `ours` is for an item that no release and no recipe change would clear. This is the operator's ruling of 2026-12-24, "Copied cap = source" (`docs/dreams/pyforge-steward.md:13295`) |
| V4: the item the review named that read `source` follows the rule | `docs/foundry/upstream-todos.yaml:333`-`:336` | `git diff aa0687f5 -- docs/foundry/upstream-todos.yaml` | `refresh-langchainhub-packaging` now reads `fix_kind: feedstock`, targets the langflow feedstock in place of the langchainhub feedstock, and carries `verified: 2026-12-24`. `state`, `decided_by`, `date` and `history` are not in the diff |
| V5: `upstream-todos-check` exits 0 | `pixi.toml:1862` | `pixi run --frozen -e pyforge-guild upstream-todos-check` | exit 0, `OK: upstream-todos.yaml matches sbom-gaps upstream rows and draft rules` |

### What was read before the item moved

- `lock_users.py` (in this run's scratch folder) over `pixi.lock`: one locked record names `langchainhub` in its
  dependencies, `langflow-base` 1.14.1.
- In the locally cached packages, the `METADATA` of `langflow`, `langflow-base` and `lfx` 1.14.1 holds 29, 238 and 72
  `Requires-Dist` lines, none naming `langchainhub`. The recipe inside the `langflow-base` package asks for
  `langchainhub >=0.1.15,<0.2.0` (`info/recipe/recipe.yaml:350`), and its `about.json` names the `langflow` feedstock.
  The `METADATA` of `langchainhub` 0.1.21 requires `packaging >=23.2,<25`.
- A read-only `gh api` GET of the langflow feedstock repository read `has_issues: true` and `archived: false`. That is
  the check a `verified` date records (the field table in Story 67.4's plan).

The first text of this Story said that two items read `source`. One did: `node26-pymupdf-macos` already read
`feedstock` at `d0845972` (`git show d0845972:docs/foundry/upstream-todos.yaml`). Commit `eaeb3424` on
`bmad-7-3-waves-4-6` corrects the Story file and its entry to one item; this branch's copy of the two still says two.

### A target and its `fix_kind` agree

The `verify` line does not ask for this; the lane brief does. The check now reports two disagreements:

- a `feedstock` item whose `target.repo` is not a conda-forge feedstock;
- a `pr-close` target on an item that reads `source` or `feedstock`.

The code is `scripts/upstream_todos_check.py:187`-`:197`, the how-to says both at `:35`-`:36`, and the tests are at
`tests/scripts/test_upstream_todos_check.py:224`, `:233` and `:250`. Red before the change: exit 1,
`6 failed, 49 passed`. Green: exit 0, `55 passed`. `test_live_registry_passes` (`:91`) holds the live registry to the
rule. `list_items.py` lists its 16 items: 8 `source`, 7 `feedstock`, 1 `ours`.

The rule does not hold the ruling for a given item. `limits.py` ran the check on two altered copies of the registry:
the moved item set back to `source`, and the moved item reading `feedstock` with the langchainhub feedstock as target.
Both runs exit 0. `git grep langchainhub -- tests/scripts` finds no test that names the item's dependency.

### Not covered

- The ruling names caps and dependencies. It does not name a fault in a project's code that a recipe could patch round.
  The how-to's table rows (`:22`, `:23`) are what a reader has for that case, and no rule was written for it.
- `probe_fields.py` puts a list, then a mapping, in each of 18 fields of one item, with `state` `proposed`, `tracking`
  or `retired`, and calls the check: `108 runs, 0 raised` on this tree. It does not try `drafted`, `filed` or
  `resolved`, or a value nested inside `evidence` or `history`.
- The blockers of the other 15 items were not re-read upstream.

### Gates

## Review
