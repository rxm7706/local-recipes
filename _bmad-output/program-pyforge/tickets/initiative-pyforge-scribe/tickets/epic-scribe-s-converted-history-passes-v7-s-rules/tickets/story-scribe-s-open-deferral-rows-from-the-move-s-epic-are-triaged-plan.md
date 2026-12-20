---
title: "scribe's open deferral rows from the move's Epic are triaged"
type: chore
ticket: 3
status: done
created: '2026-12-19'
spec: spec-pyforge-scribe
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-s-converted-history-passes-v7-s-rules/epic-scribe-s-converted-history-passes-v7-s-rules.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/deferred-work-ledger.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/marshal-policy.toml
  - docs/dreams/pyforge-steward.md
---

# Plan: scribe's open deferral rows from the move's Epic are triaged (Story 45.3, STEWRD-CAP-200)

## Intent

**Problem:** scribe's Epic 44, the move to the BMAD v7 ticket tree, left 41 rows of
`_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/deferred-work-ledger.md` reading `status: open`
(heading `### DW-scribe-44-...`; 8 medium, 33 low, none high; counted on `main` at `7978755c61` and again here). Many
name line numbers of code the Epic's own Story 44.12 rewrote, or a page the merge of 2026-12-18 changed, so each has to
be read against the files as they are now.

**Approach:** operator rulings (dh) and (di) of 2026-12-18: every row, low ones included, ends one of four ways. The
ledger's `status` and `resolution` / `verified` lines are the only text this plan changes in a row.

- *Fixed:* a code change with a new test, shown red without the fix, in the same commit as the row's `resolved` line
  (`resolution: 2026-12-19 -- fixed: ...`); `prove-rows --per-hunk` right after. A row whose remedy is only a missing
  test reads `pinned:`, one whose remedy is only text `corrected:`.
- *Obsolete* or *retired:* `resolution:` cites the `path:line` read in this Story.
- *Kept open:* a `verified: 2026-12-19 -- still-open -- <reason>` line citing a `path:line` or a command with its exit
  code; a file this lane may not edit goes to the proposals file too.
- A row whose `location` is under `_bmad-output/program-pyforge/` waits for the rewrite (listed under Result).

**Order:** medium rows first, then low. One commit for each fixed row; the closed rows go in batches of about ten.

## Boundaries & Constraints

**Always:** a resolution line cites `path:line` and dates and no commit SHA (the hunk-survival check takes a row's fix
commit from any SHA a line of the branch ever held); a fix in `compile.py` keeps every line before `source_committed_after`
in place (the compiled skill anchors `[AST:...compile.py:L1184]`).

**Never:** `pixi.toml`, `pixi.lock`, `environment.yaml`, `AGENTS.md`, `CLAUDE.md`, `.github/**`, `.claude/**`,
`.agents/**`, `docs/governance/**`, `_bmad/**`, another station's code, a file under `_bmad-output/program-pyforge/`
other than the ledger and this Story's own files; a row's `summary`, `evidence`, `location` or `severity`.

## Acceptance Criteria

The story file's eleven EARS clauses
(`story-scribe-s-open-deferral-rows-from-the-move-s-epic-are-triaged.md`, section Requirements) are the criteria; this
plan does not restate them. Each is checked under Verification and its evidence is in Result.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` -- expected: exit 0

**Manual checks:**

- `pixi run --frozen -e pyforge-guild pyforge steward preflight prove-rows --per-hunk` exits 0 after each fixed row.
- `pixi run --frozen -e pyforge-guild hunk-survival-check` exits 0.
- `pixi run --frozen -e pyforge-guild lint-types` exits 0.
- `pixi run --frozen -e pyforge-guild deferred-work-check` (warns only): its line for scribe.
- `pixi run --frozen -e pyforge-scribe pyforge-scribe-live-test` exits 0.
- `uv run --no-cache _bmad/method/scripts/spec_lint.py --fail-on-findings` on the Story file exits 0.

## Result

**Starting count, read 2026-12-19 on branch `v7c-scribe`:** 41 open rows with a `DW-scribe-44-` heading: 0 high, 8
medium, 33 low. (The ledger's other 57 rows, from earlier Epics, are not this Story's.)

**Ending count, read 2026-12-19 at the lane head:** 41 rows triaged: 23 closed (8 medium and 33 low before: 5 medium and 18
low closed) and 18 still `open` (3 medium, 15 low), of which 17 carry a `verified:` line and 1 waits for the rewrite.

| Outcome | Medium | Low | Total |
| --- | --- | --- | --- |
| fixed (`prove-rows --per-hunk` exit 0) | 0 | 2 | 2 |
| pinned (a test, shown red against a planted mutant or before its check) | 0 | 6 | 6 |
| corrected (text) | 0 | 3 | 3 |
| obsolete (the condition no longer holds, on `path:line` or a command's exit read today) | 5 | 6 | 11 |
| not a defect | 0 | 1 | 1 |
| kept open with a `verified:` line | 3 | 14 | 17 |
| waits for the rewrite (location under `_bmad-output/program-pyforge/`, unchanged) | 0 | 1 | 1 |
| Total | 8 | 33 | 41 |

(The commit that kept the open rows says "eighteen ... with a written reason each"; the count is 17 with a reason and 1
waiting, and a commit message is not rewritten.)

**Each row**, medium first (the note is the start of the row's own resolution or `verified:` line):

| Row | Severity | Outcome | Note |
| --- | --- | --- | --- |
| `DW-scribe-44-1-4` | medium | obsolete | the ticket index is no longer cut at the pointer bound; past it the index is the numbered parts of one pointer, each within the bound and each ... |
| `DW-scribe-44-1-5` | medium | obsolete | the compile reads the ticket index under `except (tomllib.TOMLDecodeError, UnicodeDecodeError, OSError)` and the ticket rows under `except ... |
| `DW-scribe-44-3` | medium | kept open | the register moved and its cells still read as the row says: ... |
| `DW-scribe-44-5` | medium | kept open | marshal's seed templates still name `bmad-spec`: ... |
| `DW-scribe-44-6` | medium | obsolete | none of the five pages links the chain standard at its old place; docs/how-to/one-chain-station-ops.md:3 names the moved standard, ... |
| `DW-scribe-44-6-2` | medium | obsolete | `python scripts/governance_currency_check.py` exits 0 (every skill, script and path named in 14 governed documents resolves, read 2026-12-19), and ... |
| `DW-scribe-44-6-3` | medium | obsolete | AGENTS.md no longer states the v6 chain in the lines the row names; AGENTS.md:5 opens the Dream-first workflow and AGENTS.md:12 states the v7 form ... |
| `DW-scribe-44-7` | medium | kept open | the code half is done, `CANONICAL_SKILL_TREE_REL` now reads `.agents/skills` ... |
| `DW-scribe-44-1` | low | corrected | the page's list of what the compile reads now names the planning store read as the BMAD v7 ticket tree (open initiative tickets and their ... |
| `DW-scribe-44-1-2` | low | corrected | the page now says the compile rebuilds the graph from `.claude/memory/`, git history, CHANGELOGs and the planning store read as the BMAD v7 ticket ... |
| `DW-scribe-44-1-3` | low | obsolete | the compile no longer finds a plan by a rule of its own; `_in_flight_plans` and `_LEAF_TICKET_TYPES` are gone and each in-flight plan is read from ... |
| `DW-scribe-44-1-6` | low | pinned | the package scan now reads the package's README.md and `ops/` folder as well as `src/` and `tests/` ... |
| `DW-scribe-44-10` | low | waits (rewrite) | location under `_bmad-output/program-pyforge/`; untouched |
| `DW-scribe-44-11` | low | kept open | _bmad/skf/config.yaml:27 still sets `snippet_skill_root_override: .claude/skills/`, so the managed section still names ... |
| `DW-scribe-44-11-2` | low | obsolete | the row's premise, 50 rows of scribe's group with no reason, no longer holds; the group is 49 rows and each carries a written reason ... |
| `DW-scribe-44-11-3` | low | kept open | the generated phrase still reads "T1 by ast-grep, with `GraphSchemaMissing` read by eye at T1-low" at ... |
| `DW-scribe-44-11-4` | low | pinned | `cli_text_problems` (src/shared/packages/pyforge-scribe/tests/meta/test_skill_follows_the_v7_store.py:150) holds each verb row and contract ... |
| `DW-scribe-44-11-5` | low | kept open | a reliable rule needs the cited symbol and not the sentence's words: a token-overlap check of each of the 70 `[SRC:...]` citations of the active ... |
| `DW-scribe-44-12` | low | kept open | pyforge-core's reader still reads each file strictly, `read_text(encoding="utf-8-sig")` at ... |
| `DW-scribe-44-12-2` | low | kept open | the other file reads still catch nothing: `_node_from_text_file` reads at src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py:833 and ... |
| `DW-scribe-44-12-3` | low | corrected | the package README now says the ticket index is the numbered parts of one pointer (`part:<n>/<total>`) once its titles pass the pointer bound, and ... |
| `DW-scribe-44-12-4` | low | kept open | the fix is written and tested (the head line cuts the title at 120 characters, patch kept in the lane's scratch folder) but `pixi run --frozen -e ... |
| `DW-scribe-44-2` | low | fixed | a scoped recall resolves the scope's prefix once and passes it to the per-node scope test, not once for each node ... |
| `DW-scribe-44-3-2` | low | fixed | the module table's skill count is of the listed names the tree holds, as upstream filters them, so a name with no folder is not counted and ... |
| `DW-scribe-44-3-3` | low | kept open | three edges, one row: the byte-order mark is a one-word change at src/shared/packages/pyforge-scribe/src/pyforge/scribe/catalog.py:456, but the ... |
| `DW-scribe-44-3-4` | low | pinned | the guard that keeps a skill outside a module out of the phase table (`skill.kind != KIND_MODULE` in ... |
| `DW-scribe-44-4` | low | kept open | `pyforge.core` still holds no reader of a container's requirement and invariant lines (a search of src/shared/packages/pyforge-core/src for one ... |
| `DW-scribe-44-4-2` | low | pinned | `src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py::test_load_known_refuses_a_file_of_the_wrong_shape` plants a ... |
| `DW-scribe-44-5-2` | low | kept open | AGENTS.md:36 still reads "Never flip a ledger `blocked` key" and .agents/rules/invariants-card.md:18 still says "no ledger `blocked` key flip"; ... |
| `DW-scribe-44-5-3` | low | not a defect | the line now states the v7 form, to set `BMAD_ACTIVE_PROJECT=pyforge-<station>` and write the initiative by its physical path ... |
| `DW-scribe-44-6-4` | low | obsolete | docs/reference/agents-md-on-trigger.md:81 now reads `UNIFY-CAP-17`, a prefixed id, where the row found a bare `CAP-17` |
| `DW-scribe-44-6-5` | low | kept open | the row has two halves and the second is not scribe's: `_strip_ignored` of scripts/governance_currency_check.py:115 still blanks every line after ... |
| `DW-scribe-44-6-6` | low | obsolete | .github/workflows/pyforge-station-tests.yml:506 lists docs/reference/agent-instruction-notes.md inside `scribe_live_paths` (opened at :472), so ... |
| `DW-scribe-44-6-7` | low | pinned | `pitfall_stray_lines` (src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py:1282) holds the `## Known pitfalls` body ... |
| `DW-scribe-44-7-2` | low | kept open | steward's trigger map still declares `.agents/skills/**` and `.claude/skills/*/SKILL.md` as reads of scribe's test_harness_projection.py ... |
| `DW-scribe-44-8` | low | obsolete | the bound follows the list; `KEPT_ROW_LIMIT` is 7 (src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py:47) and the ... |
| `DW-scribe-44-8-2` | low | obsolete | the live test asserts a floor on what it read; `HUB_FLOOR` is 10 and `RECORD_FLOOR` is 200 ... |
| `DW-scribe-44-9` | low | kept open | the twenty records are team memory under `.claude/memory/` (for instance .claude/memory/feedback/parallel-mint-agents-brief.md:8), a shared path ... |
| `DW-scribe-44-9-2` | low | kept open | the Tier-3 feed has not retired: the task `sprint-ledger-sync` is still at pixi.toml:1914 and scripts/promote_sprint_status.py still exists, so ... |
| `DW-scribe-44-9-3` | low | kept open | a watch with nothing seen: no classifier refusal of a write to a ticket's requirement lines has shown up in this lane's Stories (read 2026-12-19), ... |
| `DW-scribe-44-9-4` | low | pinned | the index test now judges each hub entry's text against its record's description (`_hub_line_findings`, ... |

**Fixed rows, with their red-first records.**

| Row | Commit | New test | Red without the fix |
| --- | --- | --- | --- |
| `DW-scribe-44-3-2` | `01ed55cc83` | `test_catalog_bmad_estate.py::test_a_modules_skill_count_is_of_the_names_the_tree_holds` | `PYTHONPATH=src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe pytest .../test_catalog_bmad_estate.py -k "count_is_of_the_names or outside_every_module"`: exit 1, `assert '3' == '2'` (the guard test beside it passed, as it should) |
| `DW-scribe-44-2` | `78f688ac0a` | `test_recall.py::test_a_scoped_recall_resolves_the_scope_prefix_once_and_not_for_each_node` | the same pytest form on `test_recall.py -k "only_begins_like or resolves_the_scope_prefix_once"`: exit 1, the resolver was called 40 times and the test wants once; the trailing-slash test passed and is a pin (below) |

`pixi run --frozen -e pyforge-guild pyforge steward preflight prove-rows --per-hunk` at the lane head: exit 0, "2 fixed row(s)
... exit 0, not-judged hunks: 0": both rows proved. `hunk-survival-check` exit 0 ("every fix of the 2 row(s) ... still stands; every
citation of the 23 resolution line(s) ... exists"; 1 reopened row, `DW-scribe-44-12-4`).

**`DW-scribe-44-12-4`, fixed and then held back.** The fix (`title[:120]` in the ticket index's head line of `compile.py`, two new tests that
failed before it: a title of 4,200 characters gave a part of 4,441 characters, and an empty index gave no node) was committed (`64c2ca742f`) and
`prove-rows --per-hunk` then exited 1: Story 45.4's commit (`984771402a`), a window commit that touches `compile.py`, has a hunk that is not a pure add
(`_read_spec_surface`), which rule 6 of `prove_row.py` (line 1580) judges unpinned for any `fixed:` row in that file. The fix was reverted (`1c66a83da4`,
history not rewritten), its patch kept at `scribe-2/DW-scribe-44-12-4-fix.patch`, and the row left open with that reason. It applies as it is once 45.4 is on `origin/main`.

**Pinned rows and their evidence** (each test also passes on the live tree):

- `DW-scribe-44-3-4`: guard `skill.kind != KIND_MODULE` removed from `read_help`: the new case fails (exit 1).
- `DW-scribe-44-4-2`: five planted mutants of `load_known`'s shape checks (not an object, a key naming no initiative, empty rows, a fifth key, an unknown owner) each fail the new test (exit 1).
- `DW-scribe-44-9-4`: before the check existed, the planted hub line gave `assert 0 == 1` (exit 1); the live team memory has no differing line.
- `DW-scribe-44-6-7`: a guard that finds nothing fails 3 of the 5 planted cases (exit 1).
- `DW-scribe-44-11-4`: two planted mutants (flags unchecked, verbs unchecked) each fail 3 cases (exit 1); the live skill's verbs and flags (SKILL.md and `references/full-cli-contracts.md`) all hold.
- `DW-scribe-44-1-6`: before the change, the README, ops-folder and split-literal cases failed (exit 1, 6 failed, one of them the live scan, which caught a name this Story's own recall test docstring held); three planted mutants each fail 1 to 4 cases (exit 1); the recall v6 check failed 2 new cases before it folded sums (exit 1). The scan module is now its own one pin.

**Companion edits for Story 45.4** (commit `74754b6577`): `compile.py`'s module docstring names the capability sections (line-neutral: the compiled skill anchors
`compile.py:L1184`), and the three pages that said what the compile reads (nightly how-to, memory lifecycle page, package README) are corrected with their rows. The lifecycle page's `verified:` date moves to
2026-12-19: Story 45.4's change to `compile.py` had made the docs-currency check red it. `docs-currency-check` now reads only `docs/reference/roadmap.md` stale against its generator (the lead's regeneration).

**Skill anchors.** `compile.py`, `recall.py` and `catalog.py` are anchored by the compiled skill (`[AST:...:Ln]`, held by `test_ast_anchors_land_on_a_def_or_class` in the live half). Every
change in them here is line-neutral before the last anchored def (`recall.py:162` onward, `catalog.py:1189`, `compile.py:1184`) or sits after it; two rows (44-12-2, 44-3-3) need added lines and are held for that reason.

**Shared-file and other-station proposals:** `/home/rxm7706/.cache/pyforge-wave2-work/completion/scribe-2/shared-file-proposals.md` (10 headings, then the rows that wait). **Rows for after the rewrite:** `DW-scribe-44-10`
(`marshal-policy.toml`: the file no longer holds `bmad-method-llms-full`, count 0, so it looks obsolete) and `DW-scribe-44-3` (the register's rows 15, 36-38 and 44 at the steward initiative's `pyforge-steward/adoption-register.md`).

**Checks at the lane head (exit codes read directly):**

| Check | Exit |
| --- | --- |
| `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` | 0 (601 passed, 5 skipped) |
| `pixi run --frozen -e pyforge-scribe pyforge-scribe-live-test` | 0 (482 passed, 1 skipped; PostgreSQL on 127.0.0.1:5433 was already listening) |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 |
| `pixi run --frozen -e pyforge-guild pyforge steward preflight prove-rows --per-hunk` | 0 |
| `pixi run --frozen -e pyforge-guild hunk-survival-check` | 0 |
| `pixi run --frozen -e pyforge-guild deferred-work-check` | 0 (ok; warns only) |
| `spec_lint.py --fail-on-findings` on both new story files; `spec-lint-check` | 0; 0 (pyforge-scribe: no lint finding in 8 ticket files) |
| `chain-currency-sweep-check -- --project pyforge-scribe`; `memlog-fidelity-check`; `v6-planning-path-check` | 0; 0; 0 |
| `tickets.py trace` on the initiative; `ticket-trace-check` | clean, 64 declared ids; 0 |

**Review revision (2026-12-19, the separate review's CHANGES; new commits, no history rewritten).**

- Medium: `docs/how-to/configure-your-coding-agent.md` lists `tests/meta/test_instruction_surface_parity.py` as a source, which this Story changed, so
  `docs-currency-check` read the page stale. I re-read the page: its one claim about that module (line 103: the parity meta-tests run in `pyforge-scribe-live-test`,
  the live-tree half, and keep the pointers, settings and harness table honest) holds (the module is `live_tree`, line 31, and the half exits 0). Its `verified:` moved to 2026-12-19 (line 15).
  The page is in the Story's `surface`.
- Low L2: the citation `compile.py:610` in `DW-scribe-44-12-4`'s `verified:` line and in the proposals file named a blank line; the hunks of Story 45.4's `_read_spec_surface` change
  are at `compile.py:613` (the docstring's second line) and `:618` (`nodes.extend`). Both now say `:613 and :618`.
- Low L5: the comment above `PINS` in `tests/meta/test_no_store_path_literals.py` now says what the one pin is (this module, which spells the names it searches for) and that a stale pin fails.
- Low L6: the story file's `surface:` lists each file this Story changed (the ledger, `tickets.toml`, `catalog.py`, `recall.py`, `compile.py`'s docstring, eight test files, the README and three docs pages).
- Left as they are, by the lead's call: **L3** (`recall.py`: for a slug the resolver does not know the prefix is resolved for each node, as before the fix; the row's resolution says once, which holds for a slug it knows),
  **L4** (`catalog.py:954` counts by name presence and rebuilds the set for each name; the planted case of the row is fixed), **L7** (`DW-scribe-44-3-3`'s byte-order-mark edge and `DW-scribe-44-6-5`'s scribe half
  are held so that one change closes each row; a follow-up). L8 (the commit message's "eighteen") is recorded above; a message is not rewritten.
