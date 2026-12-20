---
title: "139.22: marshal planning chain-regenerate retires with its modules and their tests"
type: chore
ticket: 22
created: '2026-12-12'
status: done
story: 139-22-marshal-planning-chain-regenerate-refuses-by-name-on-the-ticket-tree
spec: spec-pyforge-marshal
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/planning.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/chain_regen.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/ports/skill_invoke.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/skill_invoke_harness.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/main.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/mcp/parity.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/egress.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/findings.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/verdict.py", "src/shared/packages/pyforge-marshal/pyproject.toml", "src/shared/packages/pyforge-marshal/README.md", "src/shared/packages/pyforge-marshal/tests/unit/test_planning_cli.py", "src/shared/packages/pyforge-marshal/tests/unit/test_chain_regen.py", "src/shared/packages/pyforge-marshal/tests/unit/test_chain_regen_live_tree.py", "src/shared/packages/pyforge-marshal/tests/unit/_chain_regen_support.py", "src/shared/packages/pyforge-marshal/tests/unit/test_cursor_launch_config.py", "src/shared/packages/pyforge-marshal/tests/unit/test_egress.py", "src/shared/packages/pyforge-marshal/tests/meta/test_ad34_egress_registry_completeness.py", "src/shared/packages/pyforge-core/tests/meta/test_process_sole_ownership.py", "src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/contract.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md", "docs/explanation/pyforge-estate-overview.md", "tests/durations/pyforge-marshal.json", "tests/durations/pyforge-marshal-live.json", "src/shared/packages/pyforge-marshal/tests/unit/test_planning_verb_is_gone.py", "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_land_heal.py", "src/shared/packages/pyforge-marshal/tests/meta/test_ticket_status_literals_stay_in_the_table.py", "src/shared/packages/pyforge-marshal/tests/meta/test_landing_path_names_no_feed_or_ledger.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/story-a-landing-marks-the-plan-done-and-reads-no-feed-plan.md
  - docs/dreams/pyforge-marshal.md
  - docs/dreams/pyforge-steward.md
warnings: []
deferred:
  - summary: >-
      Doctor's live-half durations file keeps six keys for the three marshal modules this Story removed.
    evidence: |-
      tests/durations/pyforge-doctor-live.json holds six ids of
      test_coverage_gate_stays_outside_every_station.py and test_flag_gate_stays_outside_every_station.py
      parametrized by adapters/skill_invoke_harness.py, core/chain_regen.py and ports/skill_invoke.py; the
      parameters no longer exist, so the keys only cost a stale entry. The file is doctor's, outside this
      Story's Surface; the Story's grep names it. Read at the close, 2026-12-12: the six keys sit at lines 286,
      319, 425, 931, 964 and 1070; the location is the first.
    location: >-
      tests/durations/pyforge-doctor-live.json:286
    severity: low
  - summary: >-
      Steward's trigger map still names test_chain_regen_live_tree.py, which this Story deletes.
    evidence: |-
      test_station_tests_trigger_map.py:1887 maps the deleted file to _H["MARSHAL_CODE_LINKAGE"]; the converted
      brief keeps the trigger map and its ROOT_HANDOFF_INPUTS with the lead, so the row is handed back with
      steward's Surface reconcile memlog line.
    location: >-
      src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py:1887
    severity: low
  - summary: >-
      `stage_index_paths` in marshal's git adapter has no caller left in `src`: only its two tests use it.
    evidence: |-
      2026-12-12, the separate review of Story 139.22. `adapters/vcs_git.py` defines `stage_index_paths`; a
      search of `src` for the name finds the definition and `tests/unit/test_vcs_git.py:1678-1698`, nothing else.
      Owner: the wave 2 integration change (the lead session's note of 2026-12-12), which removes it with its two
      tests or names its caller.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/vcs_git.py:2207
    severity: low
  - summary: >-
      The `.gitignore` rule for the chain-regenerate run journals ignores a path that nothing writes now.
    evidence: |-
      2026-12-12, the separate review of Story 139.22. Line 850 reads "Story 21.2 chain-regen run journals + orphan
      manifests (local scratch)." and line 851 is the rule `_bmad-output/projects/*/planning-artifacts/.chain-regen/`;
      the module that wrote those journals left with this Story. The comment on lines 852 to 857 that follows
      describes the symlink form of the implementation-artifacts rule (the rules at lines 6 and 12) and no rule line
      follows it, so read it before deleting lines 850-851. Owner: the wave 2 integration change.
    location: ./.gitignore:851
    severity: low
  - summary: >-
      Marshal's `tests/meta/test_public_contract.py` still reads the contract at the v6 Spec path, so its 31 tests
      error at the start commit and at the head.
    evidence: |-
      2026-12-12, the separate review of Story 139.22: 31 tests error at both ends of its measure, so this Story
      neither adds nor repairs one. `_CONTRACT_RELPATH` in the test names the v6 folder
      `planning-artifacts/specs/spec-pyforge-marshal/contract.md`, which the fold removed; the contract is at
      `initiative-pyforge-marshal/pyforge-marshal/contract.md`. Owner: the wave 2 integration change (the lead
      session's note of 2026-12-12).
    location: src/shared/packages/pyforge-marshal/tests/meta/test_public_contract.py:44
    severity: low
---

<intent-contract>

## Intent

**Problem:** `marshal planning chain-regenerate`, the one verb of the `planning` group, runs a station's planning
chain through six v6 skills, five of which BMAD v7 removes, builds its folder from the v6 pattern
`_bmad-output/projects/<project>/planning-artifacts`, reads `epics.md` and guards a write of the v6 ledger; after the
move none of that exists. Its module, its skill-invocation port and adapter, and four test modules are kept true for
nothing (operator ruling 2026-12-10 (bg): 'Retire it (Recommended)').

**Approach:** delete the verb, the group and the three modules behind it with their four test modules and every row
that names them (the MCP parity table's CLI-only set, the egress registry, the three mypy overrides that name a removed module, the adapter's tests and
exemptions); the five `MRS-CHAIN` codes stay registered and classified, emitted by nothing. One new package-half test
holds that the verb and its group are refused as any unknown verb is and that `marshal --help` lists no `planning`;
that none of its modules ships is the `git ls-files` measure of the Then, kept out of the test so that the Story's
grep finds no live file naming them; red first on the tree before the deletion.

Ledger key: `139-22-marshal-planning-chain-regenerate-refuses-by-name-on-the-ticket-tree`. Type / Effort / Deps:
chore / M / S-139.6 (landed on this lane's start), steward:S-164.1 and S-164.3 (done). Flag: none (a chore).

### Readings this Story makes

1. **What leaves.** `cli/planning.py`, `core/chain_regen.py`, `ports/skill_invoke.py`,
   `adapters/skill_invoke_harness.py`; `test_planning_cli.py`, `test_chain_regen.py`, `_chain_regen_support.py`,
   `test_chain_regen_live_tree.py` (whole: no test of it outlives the module); the two tests of the adapter in
   `test_cursor_launch_config.py`; the port's rows in `core/egress.py`, `test_egress.py` and
   `test_ad34_egress_registry_completeness.py`; `planning` in `mcp/parity.py`'s CLI-only set; the three mypy overrides that name a removed module (the build
   removed two and the lead session the third, for `pyforge.marshal.cli.planning`: see Result);
   the adapter's exemption and its test in `pyforge-core`'s `test_process_sole_ownership.py`; the verb in marshal's
   README and the estate overview; the removed tests' keys in the two durations files.
2. **Beside the Surface, the same removal.** `tests/unit/test_dispatch_land_heal.py` keeps one test of
   `core/chain_regen.render_ledger_statuses` and its import: deleted with the code it tested.
   `tests/meta/test_ticket_status_literals_stay_in_the_table.py` pins `cli/planning.py` (1) and `core/chain_regen.py`
   (9), and a pin whose module is gone reds: both pins leave. `tests/meta/test_landing_path_names_no_feed_or_ledger.py`
   allows `core/chain_regen.py`: the allowance leaves (the list only shrinks). The marshal skill's line anchors into
   `cli/main.py` and `core/verdict.py` move with the lines (no text of the skill changes).
3. **Steward's trigger map row** (`test_station_tests_trigger_map.py`, the row of `test_chain_regen_live_tree.py`):
   by the lead's rule for this wave (the ratchet section of the converted brief), not edited here; the exact row is
   handed back.
4. **The codes stay.** `MRS-CHAIN-001` to `MRS-CHAIN-005` stay registered (`core/findings.py`) and classified
   (`core/verdict.py`), each comment gaining this Story's line: a code is never reused.
5. **Files under `_bmad-output/`** (`contract.md`'s two verb rows, `SPEC.md`'s four headings and two `surface:`
   lines), `scripts/.spec-surface-baseline.json` and `docs/governance/flag-inventory/pyforge-marshal.md` are not
   written on this lane (the converted brief); the exact texts and paths are handed back.

### Living CAP citations

- spec-pyforge-marshal:MARSHL-CAP-102, MARSHL-CAP-103, MARSHL-CAP-105 and MARSHL-CAP-106 retire through this Story; MARSHL-CAP-104 stays, one sentence
  amended (handed back). FR-148, FR-149, FR-151 and FR-152 follow; FR-150 stays; FR-192 says which half is left.

## Boundaries & Constraints

**Always:**
- Write the new test first and show it red; read every verdict from its exit code.

**Never:**
- Never commit under `_bmad-output/` except this plan; never edit a `tickets.toml`, `SPEC.md`, memlog, ledger, Dream,
  `scripts/.spec-surface-baseline.json` or steward's trigger map.
- Never leave a stub, a refusing verb or a parked seam in the verb's place.
- Never touch herald's dossier row or deck sources (named for herald in the hand-back).

## Acceptance Criteria

**Given** `marshal planning chain-regenerate` is the one verb of the `planning` group and drives skills v7 removes,
through a folder the conversion retires; its port and adapter have no other caller; the landing's two imports of its
module left in Story 139.6
**When** the verb and the group leave the command line, the three modules and the four test modules are deleted with
every row that names them, the five `MRS-CHAIN` codes stay registered and emitted by nothing, and no stub is left
**Then** `marshal planning chain-regenerate` and `marshal planning` are refused as any unknown verb is, with marshal's
usage exit code, and `marshal --help` lists no `planning`; `git ls-files` names none of the eight files; `git grep -n -e
chain_regen -e skill_invoke -e chain-regenerate` names only dated records, history and herald's three files, each
listed; `contract.md` lists neither verb row and keeps the five codes, and `tests/meta/test_public_contract.py` and `tests/meta/test_cli_tool_parity.py` exit 0; `test_egress.py` and
`test_ad34_egress_registry_completeness.py` exit 0 with no `SkillInvokePort` row; `pyforge-core`'s
`test_process_sole_ownership.py` exits 0; the README and the estate overview name no `planning chain-regenerate`; both
marshal suites and `lint-types` exit 0 (the one bar)
**And** ruling (bg); MARSHL-CAP-102, MARSHL-CAP-103, MARSHL-CAP-105 and MARSHL-CAP-106 retire and MARSHL-CAP-104 stays; the eleven `scripts/bmad-switch`
lines leave with the modules; the removed files leave the spec-surface baseline and the flag inventory through their
tools (handed back); steward's deferred-work row `DW-steward-phase3-review-2026-11-30-1` has no object (handed back)

## Binding

- Capability: spec-pyforge-marshal:MARSHL-CAP-102, MARSHL-CAP-103, MARSHL-CAP-105, MARSHL-CAP-106 (retire); MARSHL-CAP-104 (stays, amended).
- Dream: `docs/dreams/pyforge-marshal.md` (the memlog decision of 2026-12-10); `docs/dreams/pyforge-steward.md`, rulings
  (bg), (cb) and (ce).
- Epic: Epic 139, wave 2 of the execution branch; lane `v7-w2-marshal-o`, cut from `c811f4e934`, after Story 139.5.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)'.

## Verification

**Commands (each verdict read from its exit code):**

- `PYTHONPATH=src/shared/packages/pyforge-marshal/src pixi run --frozen -e pyforge-marshal pytest src/shared/packages/pyforge-marshal/tests/unit/test_planning_verb_is_gone.py src/shared/packages/pyforge-marshal/tests/unit/test_egress.py src/shared/packages/pyforge-marshal/tests/meta/test_ad34_egress_registry_completeness.py src/shared/packages/pyforge-marshal/tests/meta/test_cli_tool_parity.py -q`
- `pixi run --frozen -e pyforge-core pytest src/shared/packages/pyforge-core/tests/meta/test_process_sole_ownership.py -q`
- both marshal halves: no failing id the start commit lacked.
- `pixi run --frozen -e pyforge-guild lint-types`

</intent-contract>

## Result

**Built** (commits `a2599e20b7`, `5475cbd592`, `e8c80ed9ba`, `ba05ce9a9f`; the plan `225ccedf7c`, `3d9880c7fd` and this one), on lane
`v7-w2-marshal-o` after Story 139.5:

- Deleted: `cli/planning.py`, `core/chain_regen.py`, `ports/skill_invoke.py`, `adapters/skill_invoke_harness.py`,
  `tests/unit/test_planning_cli.py`, `test_chain_regen.py`, `test_chain_regen_live_tree.py` (red at the start; it
  leaves whole) and `_chain_regen_support.py`.
- Rows removed: the import and `add_planning_subparser` call in `cli/main.py`; `planning` in `mcp/parity.py`'s
  `CLI_ONLY_VERBS`; `SkillInvokePort` in `core/egress.py`, `test_egress.py` and
  `test_ad34_egress_registry_completeness.py`; the two mypy overrides in `pyproject.toml`; the adapter's import and its
  two tests in `test_cursor_launch_config.py`; the adapter's exemption, its test and its two prose mentions in
  `pyforge-core`'s `test_process_sole_ownership.py`; the verb in `README.md`'s verb table and in
  `docs/explanation/pyforge-estate-overview.md`; 95 keys in `tests/durations/pyforge-marshal.json` and 23 in
  `pyforge-marshal-live.json` (every key naming a removed module or test).
- Kept: `MRS-CHAIN-001` to `005`, registered (`core/findings.py`) and classified (`core/verdict.py`); each comment
  gains this Story's line.
- Beside the Surface (reading 2): `tests/unit/test_cli.py::test_help_lists_gate_subcommand` pins the verb list and
  loses `planning` from it (`ba05ce9a9f`; the first final bar found it); `tests/unit/test_dispatch_land_heal.py` loses the test of
  `render_ledger_statuses` and its import; `tests/meta/test_ticket_status_literals_stay_in_the_table.py` loses the pins
  of `cli/planning.py` and `core/chain_regen.py`; `tests/meta/test_landing_path_names_no_feed_or_ledger.py` loses the
  allowance of `core/chain_regen.py`; `.agents/skills/pyforge-marshal/0.1.4/pyforge-marshal/SKILL.md` drops
  `planning` from its verb grammar line and, with `provenance-map.json`, moves its anchors into `cli/main.py`,
  `core/findings.py` and `core/verdict.py` to the new lines.

**Each Then, its test and its red run** (logs under the lane's scratch folder `red/`):

| Then | Test | Red |
|---|---|---|
| `marshal planning chain-regenerate` and `marshal planning` are refused as any unknown verb is, with marshal's usage exit code | `tests/unit/test_planning_verb_is_gone.py::test_the_verb_and_its_group_are_refused_as_any_unknown_verb_is` (both) | `139-22-red.log` on `3d9880c7fd` (7 failed, a first form with a module test); the final form re-run red on that commit's package (`139-22-red-final-test.log`, 3 failed) |
| `marshal --help` lists no `planning` | `::test_marshal_help_lists_no_planning` (the verb choices and the verb lines) | the same two logs |
| `git ls-files` names none of the four modules and none of the four test modules | measured at `e8c80ed9ba`: 0 tracked paths (a test of the module names was written red, then dropped in `e8c80ed9ba` so that the Story's grep finds no live file naming them) | `139-22-red.log` |
| `test_egress.py`, `test_ad34_egress_registry_completeness.py`, `test_cli_tool_parity.py` exit 0 with no `SkillInvokePort` row | those modules, in the package half | (existing tests, edited) |
| `pyforge-core`'s `test_process_sole_ownership.py` exits 0 | 380 passed in `-e pyforge-core` | (existing, edited) |

**The `git grep -n -e chain_regen -e skill_invoke -e chain-regenerate` evidence** at `e8c80ed9ba`: 256 matches in 57
files, and no other file:
- dated records and history: `docs/dreams/pyforge-marshal.md`, `docs/dreams/pyforge-steward.md` and four memlogs;
  42 files under `_bmad-output/` (the planning store's entries, plans,
  story specs, `SPEC.md` and `contract.md`, which are the lead's); `archive/_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-fleet-consistency-standard/coverage-baseline-2026-09-07.md`;
  `docs/governance/flag-rule-baseline.json` (paths of the plans of the epic folder
  `epic-the-planning-chain-regenerates-itself-and-audits`);
- the two code comments the Then names: `core/findings.py` (the `MRS-CHAIN` block) and `core/verdict.py:1044`;
- this Story's own test, `tests/unit/test_planning_verb_is_gone.py:21`: the verb's name is the argument its refusal is
  tested with (decision 1);
- herald's three files: `docs-site/src/content/dossier/dossier.yml:1049` and the two deck sources under
  `presentations/pyforge-marshal/project/`;
- written by tools or owned elsewhere, handed back below: `scripts/.spec-surface-baseline.json` (nine lines),
  `docs/governance/flag-inventory/pyforge-marshal.md:342`, steward's `test_station_tests_trigger_map.py:1887`, and six
  keys in `tests/durations/pyforge-doctor-live.json` (doctor's two exclusion meta tests, parametrized by marshal's
  file list).

**The bar** (ruling (p); start `c811f4e934`, final `ba05ce9a9f`; each exit code read from its file):
| Run | Start `c811f4e934` | Final `ba05ce9a9f` |
|---|---|---|
| marshal package half, unit and meta (`-e pyforge-marshal`) | exit 1: 7 failed, 14148 passed | exit 1: the same 7 ids (`test_dispatch_cfe_commit`), 14040 passed (the removed tests and their module parameters leave) |
| marshal package half, second segment | exit 0: 32 passed | exit 0: 32 passed |
| marshal live half | exit 1: 24 failed, 31 errors (55 ids), 549 passed | exit 1: 23 failed, 31 errors (54 ids), 545 passed |
| `pyforge-core` ratchets | exit 0: 402 passed | exit 0: 398 passed (the adapter's exemption test and its module parameters leave) |
| steward trigger map (`-e pyforge-steward`) | exit 1: 8 failed | exit 1: the same 8 ids |
| `lint-types` | exit 0 | exit 0 |
| resolver guard | exit 0 | exit 0 |

New failing ids: none. Repaired: `tests/unit/test_chain_regen_live_tree.py::test_code_linkage_on_the_live_tree_names_only_story_spec_ids_and_completes`
(red at the start; it leaves with its module). `git status --porcelain`: empty. A first final run on `e8c80ed9ba`
found one new id, `tests/unit/test_cli.py::test_help_lists_gate_subcommand` (its pinned verb list named `planning`),
fixed in `ba05ce9a9f`. One line of the steward ratchet names a file of this Story, inside the already-red
`test_root_handoffs_are_declared_exactly`: "ROOT_HANDOFF_INPUTS names `src/shared/packages/pyforge-marshal/tests/unit/test_chain_regen_live_tree.py`,
which hands no repo root to anything" (the row handed back below).

**Not built:** the rows the converted brief keeps from this lane: `contract.md`, `SPEC.md`, the spec-surface baseline,
the flag inventory, steward's trigger map and doctor's durations file, each handed back below.

### For the lead

- `contract.md` (`_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/contract.md`):
  delete line 81, "| `marshal planning` | — |", and line 82, the row that opens "| `marshal planning chain-regenerate` |";
  the five `MRS-CHAIN` rows stay.
- `SPEC.md` (same folder), by this Story's render at landing: the four headings at lines 531, 534, 540 and 543
  (MARSHL-CAP-102, MARSHL-CAP-103, MARSHL-CAP-105, MARSHL-CAP-106) take "retired <landing day>: `marshal planning chain-regenerate` and its modules
  were removed, marshal Story 139.22" in MARSHL-CAP-82's form; the two `surface:` lines at 110-111
  (`.../cli/planning.py`, `.../core/chain_regen.py`) leave; MARSHL-CAP-104 stays shipped; its annotation "(… Story 139.22,
  blocked)" reads "(… Story 139.22)".
- Steward's trigger map, `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py:1887`:
  delete the row `"src/shared/packages/pyforge-marshal/tests/unit/test_chain_regen_live_tree.py": _H["MARSHAL_CODE_LINKAGE"],`
  (the file is gone), with steward's `Surface reconcile` memlog line.
- Through their tools, never by hand: `scripts/.spec-surface-baseline.json` (the nine entries of the eight removed
  files) by the scoped stamp; `docs/governance/flag-inventory/pyforge-marshal.md` by `flag-inventory`.
- `docs/reference/station-cheat-sheet.md:93` and `:98` print `marshal --help`'s verb list with `planning`: the page is
  generated (`pixi run -e pyforge-guild docs-station-cli`), so it is regenerated, not edited here.
- Doctor's `tests/durations/pyforge-doctor-live.json`: six keys name the three removed modules; regenerate or drop
  them with doctor's next durations write.
- Herald (notes for herald, not changed here): `docs-site/src/content/dossier/dossier.yml:1049` (`- planning
  chain-regenerate`) and the two deck sources under `presentations/pyforge-marshal/project/`.
- Steward's deferred-work row `DW-steward-phase3-review-2026-11-30-1` (owner marshal, the adapter's Cursor launch) has
  no object now: resolve it through the ledger's own route.
- Surface reconcile (spec-pyforge-marshal): `src/shared/packages/pyforge-marshal/tests/unit/test_planning_verb_is_gone.py`
  (new); the eight deleted files leave the Surface; `.agents/skills/pyforge-marshal/0.1.4/pyforge-marshal/SKILL.md` and
  `provenance-map.json`; `tests/unit/test_cli.py`, `tests/unit/test_dispatch_land_heal.py`,
  `tests/meta/test_ticket_status_literals_stay_in_the_table.py`, `tests/meta/test_landing_path_names_no_feed_or_ledger.py`.
- The two mypy overrides leave `pyproject.toml`, which dates marshal's code stage: chain currency then asks for the
  station retro the Story budgets.
- Root handoffs: none new (the new test runs `main` in process and reads no file).
- Decisions (each with this build's recommendation):
  1. May the refusal test name `chain-regenerate` as its argument, one grep match outside the Then's list?
     Recommended: yes; a test of the refusal must name what is refused, and the line says so.
  2. Does the skill's verb-grammar line change (`planning` dropped) belong here or in a regeneration through
     `skf-update-skill`? Recommended: here; the line was false once the verb went, and only that word changed.

### Reviews and `done`, 2026-12-12 (the lead session)

One review round, so `review_loop_iteration` is 1. The separate review (reviewer `aa5762f7fdef6b19b`, lane
`v7-w2-marshal-o`, `c811f4e934..5aa1a2aabc`, which covers this Story and Story 139.5) sent this Story back narrowly on
one finding: the package's `pyproject.toml` kept a mypy override for `pyforge.marshal.cli.planning`, the module this
Story removed, and mypy prints an unused-section note for it. Three mypy overrides named removed modules, not two: the
build removed those of `pyforge.marshal.adapters.skill_invoke_harness` and `pyforge.marshal.core.chain_regen`
(`ff6ea0cf9b` on the wave's branch) and left the third. The review's smallest fix was to delete the override's three
lines, and it said that applying it at the lead's close was as safe as a fix session. The lead session applied it at the
landing, in `4349a66ada`, with the reviewer's check: mypy prints no unused-section note and `git grep 'cli\.planning' --
src` finds nothing (read again at this close: no hit). No re-review ran, since the fix is the review's own and is
mechanical.

Measures, as the reviewer took them: no new failing id (the marshal package half 7 failing ids at the start and at the
head, the same ones; the live half 55 at the start and 54 at the head, the one repaired id being
`test_chain_regen_live_tree.py::test_code_linkage`, which left with its module); the cross-station ratchets the same;
the `lint-types` legs exit 0.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The review agreed the two decisions this build recommended (the refusal test may name `chain-regenerate` as the
   argument it refuses; the skill's verb-grammar line loses `planning` here and not in a regeneration), among the six
   it agreed for the two Stories. The final test holds that the verb and its group are refused as any unknown verb is
   and that `marshal --help` lists no `planning`; that none of the modules ships is the `git ls-files` measure, so the
   plan's Approach is corrected above.
2. The send-back is applied at the landing without a re-review (above). The dead `.gitignore` rule the review also
   named stays and is a low deferral for the wave 2 integration change.
3. `contract.md` loses, at this close, the two rows of the removed verb (`marshal planning` and `marshal planning
   chain-regenerate`) and the row of the environment variable `MARSHAL_SKILL_TIMEOUT`, which the review named; a search
   of `src`, `scripts`, `tests`, `.agents`, `.claude` and `pixi.toml` for the variable finds no reader. The five
   `MRS-CHAIN` rows stay, as the Story says.
4. No status tag moves and no capability text is rendered at this close. The retirement of MARSHL-CAP-102,
   MARSHL-CAP-103, MARSHL-CAP-105 and MARSHL-CAP-106 (each heading takes the retired marker in the form of
   MARSHL-CAP-82) and the word "blocked" in the annotation of MARSHL-CAP-104 are left for the lead session's spec-text
   pass: no kept file gives their current sentences and their proposed ones word for word.
5. The rows "For the lead" above that are not in this close stay the lead session's: steward's trigger-map row, the nine
   entries of the spec-surface baseline (the scoped stamp), the flag inventory, the regenerated station cheat sheet
   (lines 93, 98 and 125 print the verb list with `planning`), doctor's six durations keys, herald's three files, and
   the deferred-work row `DW-steward-phase3-review-2026-11-30-1`, which has no object now.

Landed on the wave's branch by cherry-pick: lane `v7-w2-marshal-o`, this Story's commits `020ee304e3` (the plan) to
`6b0ef91777` (the plan, in-review), seven picks, with the lead session's `4349a66ada` and the repair `dc251e3b5f`
after them. The test files of the two Stories and the skill's meta tests: 837 passed on the wave's branch; the
landing-path meta test was red only from Story 139.18's landing, which the lead session fixed in `7f0af690d7` by lowering
three pins to their counts.

Stays open: five deferral entries in this plan, all low (doctor's six durations keys, steward's trigger-map row,
`stage_index_paths`, the dead `.gitignore` rule, the v6 path of marshal's contract test); the capability text above; the
rows of decision 5. No operator-run proof is owed.

## Spec Change Log

- 2026-12-12: written on branch `v7-w2-marshal-o` from the Story's text in the archived `epics.md`, released by
  ruling (cb), built after Story 139.5 in one session under ruling (ce). `ready-for-dev`, then `in-progress` as
  the test was written red; `in-review` once the bar held on `ba05ce9a9f`.
- 2026-12-12: `done`, closed by the lead session after one separate review that sent it back narrowly on a third
  mypy override; the lead session applied the fix at the landing without a re-review (`review_loop_iteration` is
  1). The Result's last part holds the review, the lead session's decisions and what stays open; three deferrals
  are added, one location is corrected, and the Approach and Reading 1 now say three mypy overrides and what the
  final test holds.

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-170` (FR-148), `MARSHL-REQ-171` (FR-149), `MARSHL-REQ-172` (FR-150), `MARSHL-REQ-173` (FR-151), `MARSHL-REQ-174` (FR-152) and `MARSHL-REQ-192` (FR-192). Restored: `MARSHL-REQ-170` from `archive-v6/epics.md` line 13126 (Story 139.22's `**FR/AD:**` line: `FR-148`); `MARSHL-REQ-171` from `archive-v6/epics.md` line 13126 (Story 139.22's `**FR/AD:**` line: `FR-149`); `MARSHL-REQ-172` from `archive-v6/epics.md` line 13126 (Story 139.22's `**FR/AD:**` line: `FR-150`); `MARSHL-REQ-173` from `archive-v6/epics.md` line 13126 (Story 139.22's `**FR/AD:**` line: `FR-151`); `MARSHL-REQ-174` from `archive-v6/epics.md` line 13126 (Story 139.22's `**FR/AD:**` line: `FR-152`); `MARSHL-REQ-192` from `archive-v6/epics.md` line 13126 (Story 139.22's `**FR/AD:**` line: `FR-192`).
