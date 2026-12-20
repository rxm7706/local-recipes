---
title: '44.4: the memlog and contract tests follow the store and the ruled rule'
type: chore
ticket: 4
created: '2026-12-12'
status: done
story: 44-4-the-memlog-and-contract-tests-follow-the-store-and-the-ruled-rule
spec: spec-pyforge-scribe
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py", "src/shared/packages/pyforge-scribe/tests/meta/data/spec_behind_memlog_known.json", "src/shared/packages/pyforge-scribe/tests/meta/test_public_contract.py", "src/shared/packages/pyforge-scribe/tests/meta/test_live_tree_split.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/archive-v6/epics.md
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py
  - scripts/fleet_scan.py
  - _bmad/method/scripts/tickets.py
  - src/shared/packages/pyforge-scribe/tests/meta/test_no_store_path_literals.py
warnings: []
deferred:
  - summary: >-
      The memlog test carries its own reading of a container ticket's requirement and invariant sections
      (`ticket_lines`), a near copy of `section_lines` in v7's ticket script, because that script is a `uv` script
      that needs PyYAML and `pyforge.core` holds no reader of a container's lines; the two can drift (a fence whose
      info string holds a backtick is one case they read differently).
    evidence: |-
      2026-12-12, the build of Story 44.4. `src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py`
      reads the sections named by `LINE_SECTIONS`; the script's header declares `dependencies = ["pyyaml>=6.0.2,<7"]`
      and its `_container_invariants` and `declared_spec_items` read the same sections through `section_lines`.
      Closes when `pyforge.core` (marshal) offers a reader of a container's requirement and invariant lines and
      the test imports it.
    location: src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py:122
    severity: low
  - summary: >-
      The shape checks of `load_known` (an object of initiative to rows, each row with the four keys and an
      initiative owner) have no test that plants a known-rows file of a wrong shape.
    evidence: |-
      2026-12-12, the separate review of Story 44.4. Its mutants R21 and R22, which weaken those checks, survived;
      the checks are older than this Story. The asserts are on lines 214 to 221 of
      `tests/meta/test_spec_not_behind_memlog.py`, and the known-rows file holds `{}`, so no live case reaches them.
      A case that writes a wrong-shaped file to a scratch path and calls `load_known` closes it.
    location: src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py:214
    severity: low
---

<intent-contract>

## Intent

**Problem:** after the conversion and the fold, scribe's two tests that read a Spec, a memlog or the contract companion read paths that no longer exist. `test_spec_not_behind_memlog.py` globs `SPEC.md` under the v6 Spec folders and the governance folder under `docs/`, finds none, and so passes its live case with nothing judged, while its scribe case fails; `test_public_contract.py` reads `contract.md` from the v6 Spec folder and errors in all seven of its contract cases. Ruling (n), "Through bmad-agent-po (Recommended)", moved the rule the memlog test holds from a Spec folder to a container ticket's requirement and invariant lines.

**Approach:** the memlog test's live subjects become the initiative tickets the resolver (`pyforge.core.planning_store`) names, the guild's among them, each judged against its own `.memlog.md`: an entry added since the commit that last changed the ticket's requirement or invariant lines, and not bookkeeping, means the ticket is behind. The test fails naming the path it looked for when a ticket is missing, and naming the initiative when the program holds one it did not collect. Bookkeeping stays `scripts/fleet_scan.py`'s definition, imported. Fixture stores are written with the testing kit's builder (`pyforge.testing_kit.ticket_store`) and committed in a scratch git repository. The contract test finds `contract.md` in scribe's initiative through the resolver and names the path it looked for when it is missing. A guard in the memlog test's module fails when either test module holds a string constant that names the v6 planning folder or the governance folder under `docs/`.

Ledger key: `44-4-the-memlog-and-contract-tests-follow-the-store-and-the-ruled-rule`. Type / Effort / Deps: chore / M / S-44.1 (done), marshal:S-139.1, 139.3, 139.14 and steward:S-164.4, 164.10 (each landed on the start commit). Flag: none (`type: chore`).

### Readings this Story makes

1. **Requirement and invariant lines.** v7's own reading in `_bmad/method/scripts/tickets.py` (`declared_spec_items`, `_container_invariants`, `section_lines`): the lines under a `## Requirements`, `## Capabilities` or `## Capabilities Matrix` heading (requirement lines) and under a `## Invariants` or `## Constraints` heading (invariant lines), each section running to the next heading of level one or two, a heading inside a code fence not counting. The test compares the non-blank lines of those sections, in order; a change to any other section, or to the frontmatter, is not a change of the lines.
2. **The commit C.** The ticket's commits are walked newest first; C is the newest commit whose requirement and invariant lines differ from those of the ticket's commit before it (or the commit that added the ticket). A working-tree change of those lines, or a ticket git does not track, counts as a change, as an uncommitted `SPEC.md` change counted as a render. In a shallow clone the boundary commit stands as the one that added the ticket, so C collapses to the base tip or the head and the same rule judges the change under test; the shrink rule needs full history, as before.
3. **The ticket and its memlog.** The ticket is `<initiative folder>/<folder name>.md` (v7's container rule, as `tickets.py` reads a container), the memlog `.memlog.md` beside it; the folder is `initiative_dir(root, name)` for each name of `initiatives()`. A ticket with no memlog has no entry behind, as a Spec folder with none had none.
4. **The initiatives the program holds.** Every folder beside the resolver's initiative folders (the parent of `initiative_dir`), so a tenth folder that the resolver does not name is a finding naming it.
5. **Bookkeeping.** Marshal Story 139.14 left the definition in `scripts/fleet_scan.py` (`_memlog_entry_is_bookkeeping`, with `_parse_memlog_body`; measured on the start commit, `scripts/fleet_scan.py:1486`): an `event` whose text starts `Surface reconcile` or `Story N.M landed`. It is imported, as before; on an initiative memlog it reads the same (ruling (ak)).
6. **Known rows.** Keyed by initiative name (`scribe`, `guild`), never a path, so the data file names no store path; each row's owner is an initiative name. The file holds `{}` on the start commit and still does: it only shrinks.
7. **The string-constant guard.** Every `str` constant of the two modules, docstrings included, and each literal part of an f-string, is checked for the v6 planning folder's name and the governance folder's path under `docs/`; the guard spells both in pieces.
8. **The stop conditions of the Story's And.** Measured on the start commit: `contract.md` and `glossary.md` sit in scribe's initiative folder, the guild's initiative is in the store with its ticket and memlog, and the definition of bookkeeping is in `scripts/fleet_scan.py`; none stops the Story.

### Living CAP citations

- SCRIBE-CAP-35 (v6 spec-pyforge-scribe SCRIBE-CAP-35, amended on ruling (n) of 2026-12-06 and on rulings (ah), (ai), (ak), (al) and (bf) of 2026-12-07; the clauses tagged for this Story) and SCRIBE-CAP-4 (realized, no text change); FR-53 (amended with SCRIBE-CAP-35), FR-54; no AD moves.

## Boundaries & Constraints

**Always:**
- Write each test first and show it red: the live case on the untouched tree, each fixture case against the untouched module or a stub that finds nothing.
- Build every fixture ticket tree with the testing kit's builder; reach the store only through `pyforge.core.planning_store`.
- Read every verdict from its exit code, never through a pipe; assert on the check's own finding line, never on a traceback.

**Never:**
- Never edit a ticket's requirement lines, a memlog, an archived `SPEC.md`, the id map, a ledger, a Dream or the steward trigger map.
- Never change a hook (the session hook's denial of a hand-write of a ticket's lines is steward Story 165.8's).
- Never add a known row.

## Acceptance Criteria

**Given** the memlog test finds live Spec folders by their `SPEC.md` (station Specs, declared seams and the Guild Specs) and compares each `.memlog.md` with its state at the commit that last changed `SPEC.md`; the contract test reads `contract.md` from the v6 Spec folder; the conversion and the fold moved each Spec into its initiative (the guild's holding the four Guild Specs) and ruling (n) has a container ticket's requirement and invariant lines change only through `bmad-agent-po`, which records the decision in the ticket's `.memlog.md` first
**When** the memlog test's live subjects are every initiative ticket the resolver names, the guild's among them, each judged against its own `.memlog.md` so that an entry added since the commit that last changed the ticket's requirement or invariant lines, and not bookkeeping, means the ticket is behind; bookkeeping is `scripts/fleet_scan.py`'s definition, imported; and the contract test finds `contract.md` through `pyforge.core.planning_store`
**Then** `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py src/shared/packages/pyforge-scribe/tests/meta/test_public_contract.py` exits 0 with `skipped == 0`; each test collects at least one live subject, and one that finds no ticket, or no contract, fails and names the path it looked for; the memlog test fails, naming the initiative, when the program holds an initiative it did not collect; kit-built fixture stores plant a ticket whose memlog holds a decision entry its requirement lines have not followed, a ticket whose memlog holds only a bookkeeping entry since its last change, and the clean twin of each, and the test names the ticket and the entry on the first and nothing on the others
**And** a unit test fails when either test file holds a string constant that names the v6 planning folder or the governance folder under `docs/`; Story 44.1's `test_no_store_path_literals.py` finds no store path literal in either test or its data; the known-rows file still only shrinks; `test_live_tree_split.py` passes; no hook is changed

**Commands (each verdict read from its exit code):**

- `PYTHONPATH=src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py src/shared/packages/pyforge-scribe/tests/meta/test_public_contract.py src/shared/packages/pyforge-scribe/tests/meta/test_no_store_path_literals.py src/shared/packages/pyforge-scribe/tests/meta/test_live_tree_split.py -rs` exits 0, no test skipped.
- Both halves of scribe's suite (`pyforge-scribe-test`, `pyforge-scribe-live-test`): no failing or erroring id that was not failing at the start; the eight start ids this Story repairs pass.

</intent-contract>

## Binding

- Capability: SCRIBE-CAP-35, SCRIBE-CAP-4; FR-53, FR-54; no AD moves.
- Dream: `docs/dreams/pyforge-scribe.md`, the entries of 2026-12-06 and 2026-12-07 on the move; `docs/dreams/pyforge-steward.md`, rulings (n), (ah), (ai), (ak), (al) and (bf).
- Epic: Epic 44, wave 2 of the execution branch; this Story's branch is `v7-w2-scribe-e`, cut from the folded wave tip `789b56a144`.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', as the lead session reads it for converted lanes: no failing id that was not failing at the start, the Then's tests pass, the ids this Story repairs pass, `lint-types` exits 0.
- Spec surface, ledger key, `epics.md` Status line and `done`: the lead session's, for the wave.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

**Built and committed; ready for review.** The build commit is `1c3d80ef27`; the commit that writes this section moves the status to `in-review`.

- **Measured at the start (`789b56a144`), against the Story's Given.** Neither glob of the old memlog test matched a `SPEC.md`, so its live case passed with nothing judged; its scribe case failed (the v6 scribe Spec folder is gone) and the contract test's seven contract cases errored (`contract.md` missing at the v6 path). Scribe's package half: exit 0, 572 passed, 5 skipped; live half: exit 1, 342 passed, 1 skipped, 1 failed, 7 errors, those eight ids this Story's. With the new reading the nine initiative tickets each have C at the fold (seven at `1030de6cba`; marshal and doctor at the fold's repair `99f034b36b`; the guild at `604a43de16`) and no entry behind. The known-rows file holds `{}`. `contract.md`, `glossary.md`, the guild's initiative and the bookkeeping definition (`scripts/fleet_scan.py:1486`) are all present, so no stop condition fires.
- **Red first.** (a) The string-constant guard on the start commit's two modules: exit 1, nine constants named (eight in the memlog test, one in the contract test). (b) Nine mutants of the committed modules, each applied alone and restored with git, each killed: the memlog finder finding nothing (10 cases red), any ticket change taken for a change of the lines (6), bookkeeping ignored (2), the collection check finding nothing (2), an uncommitted change ignored (1), no shrink rule (2), the guard finding nothing (6), the contract never missing (1), a folder the resolver does not name ignored (1). (c) The live cases on a disk clone of the lane's head with planted inputs (a decision appended to scribe's memlog and committed, a tenth initiative folder, the guild's ticket and scribe's `contract.md` moved away): the live memlog case named all three by initiative and path, the scribe case named the entry, and the seven contract cases errored naming the path looked for. The clone was deleted.
- **Green.** The Then's command, run bare as written (`pixi run --frozen -e pyforge-scribe python -m pytest test_spec_not_behind_memlog.py test_public_contract.py`): exit 0, 35 passed, 0 skipped. With Story 44.1's `test_no_store_path_literals.py` and `test_live_tree_split.py` beside them: exit 0, 78 passed.
- **Scribe's suite on `1c3d80ef27`.** Package half: exit 0, 572 passed, 5 skipped (the five listed plane sites). Live half: exit 0, 367 passed, 1 skipped (the listed portal site). Failing or erroring ids: 8 at the start, 0 at the end, none new, the 8 repaired (`test_public_contract.py`: `test_contract_records_every_item_the_code_serves` and the six `test_checker_names_a_missing_item` cases; the scribe case of the memlog test, now `test_scribe_ticket_is_judged_with_no_known_row`).
- **Other checks on `1c3d80ef27`.** `pixi run --frozen -e pyforge-guild lint-types`: exit 0. Core's `test_station_exclusions_only_shrink.py`: exit 0, 18 passed, start and end. Steward's `test_station_tests_trigger_map.py`: exit 1 at the start and at the end, the same eight failing tests; its root-handoff check gains one line that names this Story's file, `scribe_live: test_public_contract.py hands the repo root to the code under test and is not in ROOT_HANDOFF_INPUTS` (the test now reaches `contract.md` through the resolver, as the Story's When requires), and the inputs it declares for `test_spec_not_behind_memlog.py` (the v6 Spec glob) match nothing tracked, as at the start. Both are the lead's declaration to write; this Story does not edit that file.
- **Decisions made in the build.** The Then's command carries no `PYTHONPATH`, so the memlog module puts the checkout's `scripts/` on the import path itself (an autouse `monkeypatch.syspath_prepend`) to import the definition of bookkeeping. A known row's owner is an initiative name, since the rows are keyed by initiative.
- **Outside the minted Surface.** None. `data/spec_behind_memlog_known.json` and `test_live_tree_split.py` did not change.

### Reviews and `done`, 2026-12-12 (the lead session)

One review round, so `review_loop_iteration` is 1. The separate review (reviewer `aac11db934a93e4df`, lane
`v7-w2-scribe-e`, `789b56a144..bf3515562b`) sent the Story back narrowly on one finding: the scope of the string-constant
guard was not pinned in `tests/meta/test_spec_not_behind_memlog.py`, so dropping `docs/governance` from `RETIRED_PLACES`
(its mutant R11) or `test_public_contract.py` from `GUARDED` (R18) left every test green, both exiting 0. The review's
smallest fix, which it verified red on each mutant, is two asserts at the top of
`test_neither_test_module_holds_a_v6_planning_path`. The lead session applied them verbatim at the landing, in
`8b4a4c66de` (lines 589 and 590 now), and showed R11 and R18 red after (exit 1; exit 0 before); its note reads 7 passed.
No re-review ran, since the fix is the reviewer's own two lines.

Measures, as the reviewer took them: 20 mutants, 16 red; the four that were not are R11 and R18, which the two asserts
kill, and R21 and R22, the shape checks of `load_known` (the deferral added above). The package half had the same 577 ids
at the start and at the head. The live half's eight start ids are repaired (the seven cases of `test_public_contract.py`
and the scribe case of the memlog test, which was `test_scribe_spec_is_judged_with_no_known_row` at the start and is
`test_scribe_ticket_is_judged_with_no_known_row` now) and none is new; the ratchets are the same.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The review agreed the build's four decisions: the two root handoffs; the autouse `syspath_prepend` that puts the
   checkout's `scripts/` on the import path for `fleet_scan`; known rows keyed by initiative; and the requirement and
   invariant lines read as the sections Requirements, Capabilities, Capabilities Matrix, Invariants and Constraints.
2. The send-back is applied at the landing with no re-review (above).
3. The root handoffs the steward trigger map does not yet declare are the wave 2 integration change's:
   `test_public_contract.py` hands `initiative-pyforge-scribe/contract.md`; `test_spec_not_behind_memlog.py` hands the
   initiative tickets (`_bmad-output/program-pyforge/tickets/*/initiative-pyforge-*.md`), the memlogs
   (`_bmad-output/program-pyforge/tickets/*/.memlog.md`) and `scripts/fleet_scan.py`, replacing its v6 globs; and the
   workflow's `scribe_live_paths` gains the three program-tree globs. The one red of the planning-store guard on the wave
   after the fold, which named only the fold's three scripts, was the lead session's own fix (`aede6f8050`).
4. The guard judges every memlog entry newer than the last change of an initiative ticket's requirement or invariant
   lines, except bookkeeping: an `event` that starts `Surface reconcile` or `Story N.M landed`. When this Story landed it
   named four entries of steward's earlier close (two build events not in that form, two no-change decisions); the lead
   session wrote them in the bookkeeping form (`6a319043df`) and the test passed (35). So a close writes one `event` that
   starts `Story N.M landed` for a build record, and a `decision` line only in the commit that renders the words it
   names. This close follows that form.
5. The four tags `(unbuilt; Story 44.4)` of SCRIBE-CAP-35, each naming only this Story, read
   `(built 2026-12-12; Story 44.4)` now that it is `done`. SCRIBE-REQ-20 reads "an initiative ticket" where it read "a
   Spec", on the three conditions of the close rule: the builder's hand-back gives the two phrases for line 49, the
   review names the same pair in its close texts and does not dispute it, and the current sentence occurs once in the
   ticket. The memlog holds the decision line.
6. Not changed by this close and left for the lead session: `scripts/memlog_fidelity_check.py` line 12 still says
   "(a Spec behind its memlog)", and the spec-surface baseline's entries for the two test files
   (`scripts/.spec-surface-baseline.json` lines 4042, 4045, 5967 and 5970) are stale blobs for the scoped stamp. No
   surface path of the ticket moves.

Landed on the wave's branch by cherry-pick: lane `v7-w2-scribe-e`, 4 picks, `fecf578755` (the plan) to `073ff8f56d` (the
Result), with the lead session's `8b4a4c66de` (the two asserts) and the repair `cc71e5ff47` after them.

Stays open: two deferral entries in this plan, both low (`ticket_lines`, a near copy of v7's `section_lines`; the shape
checks of `load_known`); the wave 2 integration change of decision 3; the lead session's items of decision 6. No
operator-run proof is owed.

## Spec Change Log

- 2026-12-12: minted on branch `v7-w2-scribe-e` from the Story's text in the archived `epics.md`, released by ruling (cb), 'Release all 75 (Recommended)'. Status `draft`, then `ready-for-dev` with the readings above.
- 2026-12-12: `in-progress`; the tests are written red first.
- 2026-12-12: `in-review`. Built and committed (`1c3d80ef27`); the Result holds the evidence, and one `deferred:` entry is added.
- 2026-12-12: `done`, closed by the lead session after one separate review that sent it back narrowly on the guard's
  unpinned scope; the lead session applied the reviewer's two asserts at the landing without a re-review
  (`review_loop_iteration` is 1). The Result's last part holds the review, the lead session's decisions and what
  stays open; one `deferred:` entry is added.
