---
title: "the upstream to-do check reports a malformed field as a finding, and its rule covers an item either fix would clear"
ticket: 19
status: done
---

# 164.19 result

## Verification & AC Proof

The entry covers `STEWRD-CAP-167`. All runs below are of 2026-12-24. A finding of this check exits 1, and exit 2 means
the check could not run (`scripts/upstream_todos_check.py:285`, `:288`, `:294`). An independent review sent the Story
back on one sentence of the how-to, which said that the check reports an item that breaks its rule for a `feedstock`
target; the check reads the form of the target's name. The rows below are of the round that answers that review.

`runs.py` and `probe_page.py` are in this round's scratch folder. `mutate.py`, `mutate_base.py` and `probe_fields.py`
are the first builder's, and `list_items.py` and `lock_users.py` the finishing builder's; this round ran the five again.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| V1: a list in `state`, `decided_by` or `target.kind` gives a finding and exit 1, by a test that fails on the check as it stood | `scripts/upstream_todos_check.py:29`, `:31`, `:32` are tuples, compared at `:144`, `:149`, `:185` | `tests/scripts/test_upstream_todos_check.py:154`, which asserts exit 1 at `:168`. Red: `runs.py`, the test file of this tree with the script as at `d0845972`. Green: `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_upstream_todos_check.py -q -p no:cacheprovider` | red: exit 1, `13 failed, 44 passed`. Six of the failures are this test's six cases, with six `TypeError: cannot use` lines. The other seven are the five cases of `test_a_feedstock_item_whose_target_is_no_conda_forge_recipe_home` and the two of `test_a_pr_close_target_that_is_not_ours`, under the heading on agreement below. Green: exit 0, `57 passed` |
| V2: each of the three untested findings has a test that fails with the finding removed | `scripts/upstream_todos_check.py:112`, `:124`, `:128`; tests at `tests/scripts/test_upstream_todos_check.py:173`, `:178`, `:185` | `mutate.py` on this tree: it replaces one `findings.append` with `pass` on a copy and runs the three tests | `7 passed, 50 deselected` with the script as written; `3 failed`, `1 failed` and `3 failed` with the findings at `:112`, `:124` and `:128` removed |
| V2, before the three tests | the same three findings | `mutate_base.py` takes both the test file and the script from `d0845972`; `runs.py` takes the test file from `d0845972` and the script from this tree | `mutate_base.py`: `33 passed` as written and with each of the three removed. `runs.py`: `1 failed, 32 passed` as written and with each of the three removed; the failing case is `test_known_fix_kinds_pass[feedstock]`, which aims a `feedstock` item at `org/repo` |
| V3: the how-to states the rule the operator chose on 2026-12-24 for an item whose cap or dependency either fix would clear, and says that it gives no rule for a code fault a recipe could patch round | `docs/how-to/track-upstream-todos.md:26`-`:39` | `sed -n 26,39p docs/how-to/track-upstream-todos.md` | `:26`, when a change in the project and one to a recipe would both work, name the one that has to come first. `:28`-`:32`, the operator's three cases ("Copied cap = source", `docs/dreams/pyforge-steward.md:13299`). `:34`-`:36`, the page's own reading, marked as not the operator's words. `:38`-`:39`, no rule for a fault in a project's code that a recipe could patch round, which the line asks the page to say |
| V4: the item the review of Story 164.18 named that read `source` follows the rule | `docs/foundry/upstream-todos.yaml:333`-`:336` | `git diff aa0687f5 -- docs/foundry/upstream-todos.yaml` | `refresh-langchainhub-packaging` reads `fix_kind: feedstock`, targets the langflow feedstock in place of the langchainhub feedstock, and carries `verified: 2026-12-24`. The diff's changed lines are those three |
| V5: `upstream-todos-check` exits 0 | `pixi.toml:1862` | `pixi run --frozen -e pyforge-guild upstream-todos-check` | exit 0, `OK: upstream-todos.yaml matches sbom-gaps upstream rows and draft rules` |

### What was read before the item moved

- `lock_users.py` over `pixi.lock`: one locked record names `langchainhub` in its dependencies, `langflow-base` 1.14.1.
- In the locally cached packages, the `METADATA` of `langflow`, `langflow-base` and `lfx` 1.14.1 holds 29, 238 and 72
  `Requires-Dist` lines, none naming `langchainhub`. The recipe inside the `langflow-base` package asks for
  `langchainhub >=0.1.15,<0.2.0` (`info/recipe/recipe.yaml:350`), and its `about.json` names the `langflow` feedstock.
  The `METADATA` of `langchainhub` 0.1.21 requires `packaging >=23.2,<25`.
- The finishing builder recorded a read-only `gh api` GET of the langflow feedstock repository as reading
  `has_issues: true` and `archived: false`. That is the check a `verified` date records (the field table in Story 67.4's
  plan). This round made no network request and did not repeat it.

The first text of this Story said that two items read `source`. One did: `node26-pymupdf-macos` already read
`feedstock` at `d0845972` (`git show d0845972:docs/foundry/upstream-todos.yaml`). Commit `eaeb3424` on
`bmad-7-3-waves-4-6` corrects the Story file and its entry to one item; this branch's copy of the two still says two.

### A target and its `fix_kind` agree

The `verify` line does not ask for this. The finishing round's brief asked that an item's `fix_kind` and its
`target.kind` agree; the rule on `target.repo` is the finishing builder's addition. The check reports two disagreements
(`scripts/upstream_todos_check.py:187`-`:201`, and the how-to says both at `:45`-`:53`):

- a `feedstock` item whose `target.repo` is neither named like a conda-forge feedstock nor conda-forge's
  staged-recipes repository;
- a `pr-close` target on an item that reads `source` or `feedstock`.

The tests are at `tests/scripts/test_upstream_todos_check.py:224`, `:235` and `:253`. Red before the rule, from
`runs.py` with the script as at `aa0687f5`: exit 1, `7 failed, 50 passed`. `test_live_registry_passes` (`:91`) holds
the live registry to the check. `list_items.py` lists its 16 items: 8 `source`, 7 `feedstock`, 1 `ours`.

As first written (commit `56f10f16`), the check refused a `feedstock` item whose target was staged-recipes, so an item
about a package that conda-forge does not hold yet had no kind it could truthfully carry. Commit `c845a508` accepts that
target. Red first: with the case `feedstock-for-a-new-package` added and the script not yet changed, the test file gave
exit 1, `1 failed, 55 passed`, on the finding for `'conda-forge/staged-recipes'`. Green: exit 0, `57 passed`.

The check does not hold the ruling for a given item, or that a target is the right recipe. `probe_page.py` ran the check
on altered copies of the registry, each a change to the moved item:

- exit 0: set back to `source`; aimed at the marp-cli feedstock; aimed at the langchainhub feedstock; aimed at
  conda-forge's staged-recipes repository;
- exit 1, with a finding that names the item: aimed at another owner's staged-recipes; aimed at the project's own
  repository; given a `pr-close` target.

`git grep langchainhub -- tests/scripts` finds no test that names the item's dependency.

### Not covered

- The how-to gives no rule for a fault in a project's code that a recipe could patch round (`:38`); the operator's
  ruling names caps and dependencies. The `verify` line was narrowed to that on 2026-12-24, after this round's runs.
  Whether such a rule is wanted is the operator's to say.
- The page's reading at `:34`-`:36` is not the operator's wording.
- `probe_fields.py` puts a list, then a mapping, in each of 17 fields of one item (two of them inside `target`) and in the registry's
  `schema_version`, with `state` `proposed`, `tracking`
  or `retired`, and calls the check: `108 runs, 0 raised` on this tree. It does not try `drafted`, `filed` or
  `resolved`, or a value nested inside `evidence` or `history`.
- The blockers of the other 15 items were not re-read upstream.

### Gates

Red, from the finishing round, on the code before this round's change to the check and its tests. This round did not run
these two; its brief leaves their findings to the lead. The figures are read from that round's logs and record.

- `detectors-ci` (`pyforge-guild`), exit 1 on `777beb7b`: of 59 selected detectors, `spec-surface`, `docs-currency` and
  `ticket-trace` report findings and `platform-policy-suite` measured nothing.
  - `spec-surface`: five `drift: fail` lines, one for mason and four for warden, each naming a file under `src/`.
    `git diff --stat aa0687f5 HEAD -- src` prints nothing at `1170a822`.
  - `docs-currency`: 39 `docs-currency-authored-stale: fail` lines.
  - `ticket-trace`: `ticket-trace-plan-missing-id` for `173.1 STEWRD-CAP-15`. `git diff --stat aa0687f5 HEAD` over that
    Story's epic folder prints nothing at `1170a822`.
- `scripts-lib-test` (`pyforge-guild`), exit 1 on the code of `2c3b8bb7`: 1 failed, 1775 passed, 3 skipped. The failure
  is `test_detectors_blocking_step_is_green_on_this_branch[ticket-trace]`, on the `173.1` finding above and on
  `timed out waiting for ticket store` for `pyforge-atlas`. A re-run of that case alone failed with the `173.1` finding
  and the timeout for three initiatives.

This round, on `1170a822`, each exit 0:

- `pytest tests/scripts/test_upstream_todos_check.py` (`pyforge-guild`): 57 passed.
- `upstream-todos-check` (`pyforge-guild`).
- `lint-types` (`pyforge-guild`).
- `test_station_tests_trigger_map.py` (`pyforge-steward`): 69 passed.

From the finishing round, exit 0 and not run again: `pyforge-doctor-scripts-test` (`pyforge-ci`), 2637 passed, 134
skipped. The check's test file skips there (`could not import 'yaml'`).

`docs-currency` page this Story made stale: `docs/how-to/track-upstream-todos.md`, which lists
`docs/foundry/upstream-todos.yaml` and `scripts/upstream_todos_check.py` under `sources:`. Its `verified:` date was not
moved. Not run in this round: `detectors-ci`, `scripts-lib-test`, `pyforge-doctor-scripts-test`, the full
`pr-preflight`, `spec_surface_check.py` on its own, `pyforge-steward-test` and `pyforge-steward-live-test`. The first
builder's runs of the last two are in this file as committed at `842f0c21`.

## Review

First independent review, 2026-12-24, by a session that had not built the Story, read-only, on `f5c37de0`: FAIL, on one major finding. The how-to said the check reports an item that breaks either rule of its section, and the check tests only the form of a `feedstock` target's name: the review aimed one item at another package's feedstock and the check passed. Its minor findings: the refusal the finishing builder added also refused a `feedstock` item about a package conda-forge does not hold yet; the page promised a rule for more cases than the operator ruled on; and one sentence stood under the operator's name that was not the operator's. It found the code and the tests sound: every finding and refusal held by a test, and all 16 items of the registry passing for the right reason.

Verdict: FAIL

Second independent review, 2026-12-24, by another session, read-only, on `2d97f2d9`: PASS, with five minor findings. Four are sentences, corrected in `9e2e7f34`: the how-to called a `feedstock` item's target the feedstock that has to change; this file said the finishing round's brief asked for both agreement rules, called seven red cases agreement cases, and counted the registry's `schema_version` among the fields of one item. The fifth is the message of commit `c845a508`, which says the check left an item about a package conda-forge does not hold with no `fix_kind` it could carry; the check accepted `source` and `ours` for such an item, so the message lacks the word "truthfully". A commit's message is not rewritten here. The review found the page's section true of the check and of the operator's ruling, the loosened refusal doing what is said (one test red first, four altered copies of the check each failing a test), and the first review's six findings answered.

The `verify` line was narrowed between the two reviews to what the operator ruled, and the second review judged the page against the narrowed line.

Verdict: PASS
