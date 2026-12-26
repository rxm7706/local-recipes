---
title: "the closed list of flag exemptions holds a value for a product that stands alone"
ticket: 8
status: done
---
## Verification & AC Proof

The commands ran in the worktree of branch `pyforge-pipeline-workbench-closeout`, base `a844e402`, on 2026-12-25, with the change not
committed. "The test command" below is
`pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_flag_rule.py tests/scripts/test_flag_gate_check.py -q -p no:cacheprovider`.
"Old roster" is the roster of the base commit. A "scratch tree" is a copy of the two test files, `scripts/*.py` and one
variant of the roster, in a scratch folder outside the tree; the tracked roster was not touched for it.
The runs there used
`-k "two_added_in_order or names_a_change_a_governance_act or neither_added_exemption or standalone_products_story" -vv`.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| `test_flag_rule.py` is red on the roster as it stood and green after: the list holds the seven in order | `docs/governance/guild-roster.json:134`, `:141` | The test command; `tests/scripts/test_flag_rule.py:88` | Red on the old roster: exit 1, `Right contains one more item: 'standalone-product'`. Green: exit 0 |
| The comment gives each value its meaning | `docs/governance/guild-roster.json:118`, `:128` to `:132` | The test command; `tests/scripts/test_flag_rule.py:97` | Green: exit 0. This test passes on the old roster, which holds no seventh value. In a scratch tree whose comment gives the seventh no meaning it is red: exit 1, `assert ['standalone-product'] == []` |
| Neither the sixth nor the seventh covers a capability in the flag inventory | `docs/governance/guild-roster.json:154`, not changed | The test command; `tests/scripts/test_flag_rule.py:108` | Green: exit 0. This test passes on the old roster too. In a scratch tree whose cover list holds `no-new-user-surface` it is red: exit 1, `assert ['no-new-user-surface'] == []`; with `standalone-product`, exit 1, `assert ['standalone-product'] == []` |
| The gate's `--spec`, with the repository's own list, passes a Story file that carries `flag-exempt: standalone-product` | `docs/governance/guild-roster.json:141` | The test command; `tests/scripts/test_flag_gate_check.py:3174` | Red before: exit 1, `{'standalone-product': (1, 'red', ['flag-exempt-unknown'])} != {'standalone-product': (0, 'pass', [])}`. Green after: exit 0 |
| The same run refuses a Story file that carries an unknown value, before and after | no change to a script | `tests/scripts/test_flag_gate_check.py:3174`, the second Story file | Before: the old-roster run shows the identical item `{'someday': (1, 'red', ['flag-exempt-unknown'])}`. After: the test asserts the same three fields and passes |
| `flag-gate-check` exits 0 on the live tree | | `pixi run --frozen -e pyforge-guild flag-gate-check` | Exit 0: `2423 story spec(s) judged (rule date 2026-09-28): 0 fail, 0 warn` |
| The page on the block no longer says that an exempt Story adds nothing a flag could switch | `docs/reference/story-spec-flag-block.md:126`, `:11` | `grep -n "adds nothing a flag could switch" docs/reference/story-spec-flag-block.md`, on the base through `git show` and on the tree | Before: line 126, exit 0. After: no line, exit 1. Line 126 now reads "adds nothing that a flag of the estate's tree could switch" |
| A search of the tracked files finds no text that lists the values and leaves out the seventh, but for dated records | `docs/governance/guild-roster.json:118`, `:128`; `tests/scripts/test_flag_rule.py:37` | A scratch script that lists each tracked text file naming three or more of the seven values; `git grep -n "no-new-user-surface"` | Before the change the roster and `test_flag_rule.py` were on the list with no seventh. After, neither is. What is left with no seventh: initiative memlogs, `archive-v6` files, `archive/`, the done epic of doctor's flag rule with its done plan, a done doctor plan of the flag inventory, the result file of doctor Story 89.2, a done steward plan and steward's PRD of 2026-07-25 |
| Each docs page that lists a changed file as a source has been read again and dated | `docs/how-to/cut-over-to-bmad-v7.md:11`, `docs/how-to/one-chain-station-ops.md:11` | `git grep -l -E "^\s*-\s*docs/governance/guild-roster\.json\s*$" -- 'docs/**/*.md'`, then the `verified:` line of each | Nine pages, each `verified: 2026-12-25`. Two were dated here; no word of either is false under the changed roster. The other seven already held that date, and a search of them finds no statement on the flag exemptions. No docs page lists the reference page or a test file as a source |

### Red runs

- The test command with the new tests and the old roster, before the roster was changed: exit 1,
  `2 failed, 462 passed, 1 skipped`. The two:
  `test_roster_flag_exemptions_are_the_five_of_q2_and_the_two_added_in_order` and
  `test_spec_mode_passes_a_standalone_products_story_by_the_repositorys_own_list`.

```text
test_roster_flag_exemptions_are_the_five_of_q2_and_the_two_added_in_order
E       AssertionError: assert ['flag-infras...user-surface'] == ['flag-infras...surface', ...]
E         Right contains one more item: 'standalone-product'

test_spec_mode_passes_a_standalone_products_story_by_the_repositorys_own_list
E       AssertionError: assert {'standalone-...pt-unknown'])} == {'standalone-...pt-unknown'])}
E         Omitting 1 identical items, use -vv to show
E         Differing items:
E         {'standalone-product': (1, 'red', ['flag-exempt-unknown'])} != {'standalone-product': (0, 'pass', [])}
```

- The same two tests in their final form, in a scratch tree with the old roster: exit 1, `2 failed, 2 passed`.
- Three scratch trees, one change to the new roster each (the seventh with no meaning; the sixth in the cover list; the
  seventh in the cover list): exit 1 each, `1 failed, 3 passed`.

### Green runs

- The test command: exit 0, `465 passed, 1 skipped`.
- A scratch tree with the new roster: exit 0, `4 passed`.
- `tests/scripts/test_flag_inventory.py` and doctor's `tests/meta/test_no_unheld_copy_of_a_roster_list.py` and
  `test_flag_gate_stays_outside_every_station.py`, in `pyforge-guild`: exit 0, `852 passed`.

### Lint

- `pixi run --frozen -e pyforge-guild ruff check <the two test files>` and `ruff format --check`: exit 2 each, and
  nothing was linted. `ruff` is a pixi task in this environment, and it refuses the arguments.
- The binary, with `pixi run --frozen -x`: `ruff check` exit 1 with 10 findings, `ruff format --check` exit 1. The files of
  the base commit give the same findings and the same format changes. This change adds none.

### Gates

- `flag-gate-check`: exit 0, as above.
- `docs-currency-check`: exit 2, one finding, `docs/reference/roadmap.md` stale against its generator. It showed before
  the change, with a second finding on `docs/reference/story-spec-flag-block.md` that is gone now.
- `spec-lint-check`, `ticket-trace-check`, `v6-planning-path-check`, `home-path-citations-check`, `story-status-check`,
  `deferred-work-check`, `cap-citation-check`, `governance-currency`: exit 0 each, with this file in place.
- `git diff --check`: exit 0.

### Not run or not verified

- `pr-preflight`, `detectors-ci`, the spec surface check and its stamp.
- The whole suite of any station.
- Marshal's dispatch refusal was not run with the new value. Its source calls the gate's `--spec`
  (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_flag_gate.py:4`).

### What still lists six

Two dated records list six values and say so with their date: the block of FTFLAG-CAP-1 in the guild's capabilities
companion, and the flag Dream's entry of 2026-12-24. Each has a dated paragraph or entry beside it for the seventh.

## Review

Independent review, 2026-12-25, by a session that did not build the Story: pass, no Blocker or Major, four Minor,
all taken. On the roster of `a844e402` the list test and the new gate test fail, and each of three faults (the seventh
value missing, misplaced, or added to the cover list) fails at least one test. With the change the test command
(465 passed, 1 skipped) and `flag-gate-check` exit 0. After the review the roster's comment gained the words "which
chose the lead's recommendation"; the test command was run again and exits 0.
