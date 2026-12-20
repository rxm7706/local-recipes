---
title: "44.12: the compile joins plans through core's ticket rows, keeps every entry title in the ticket index, and degrades on a file it cannot read"
type: fix
ticket: 12
created: '2026-12-12'
status: done
story: 44-12-the-compile-joins-plans-through-core-s-ticket-rows-keeps-every-entry-title-in-the-ticket-index-and-degrades-on-a-file-it-cannot-read
spec: spec-pyforge-scribe
difficulty: 'medium'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py", "src/shared/packages/pyforge-scribe/tests/unit/test_compile.py", ".agents/skills/pyforge-scribe/0.1.3/pyforge-scribe/SKILL.md", ".agents/skills/pyforge-scribe/0.1.3/pyforge-scribe/provenance-map.json"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-compile-reads-the-planning-store-as-the-tick-plan.md
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py
  - src/shared/packages/pyforge-testing-kit/README.md
  - src/shared/packages/pyforge-scribe/tests/unit/scribe_ticket_tree_fixture.py
  - src/shared/packages/pyforge-scribe/src/pyforge/scribe/recall.py
warnings: []
deferred:
  - summary: >-
      `pyforge.core.ticket_tree` reads each story file and plan strictly (`read_text(encoding="utf-8-sig")`), so an
      invalid byte raises a bare `UnicodeDecodeError` that names no file, and it reads an initiative whole, so one bad
      file fails `read_statuses` for every ticket of that initiative. The compile now degrades that initiative's
      ticket index and in-flight plans to one warning naming the file; a finer cost, only the bad file's own ticket,
      needs the reader to raise `TicketTreeError` naming the file, or to skip or replace the one bad file.
    evidence: |-
      2026-12-12, `src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py` lines 122 (`_frontmatter`) and
      146 (`_breakdown`) on `f12de1779b`; `compile.py` `_unreadable_ticket_files` (line 503 on `52b675d794`) finds
      the file the error does not name. `pyforge-core` is marshal's (Story 139.1), outside this Story's Surface. The separate review of Story 44.12 kept it
      low; owner: the core `ticket_tree` owner (marshal Epic 139), with no Story minted (the lead session's decision of
      2026-12-12).
    location: src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py:122
    severity: low
  - summary: >-
      The compile's other file reads (memlogs, retrospectives, epic and initiative tickets, companion run folders,
      named docs) go through `_node_from_text_file` or `_node_from_planning_pointer`, which read with
      `errors="replace"`, so an invalid byte never aborts them, but a file that cannot be opened (a permission error)
      still aborts the whole compile. The Story's When names story files and plans only.
    evidence: |-
      2026-12-12, `src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py` on `52b675d794`:
      `_node_from_text_file` at line 831 reads at line 833 and `_node_from_planning_pointer` at line 691 reads at
      line 693, neither catching `OSError`; their callers catch nothing either, but the plan read this Story added
      (line 640). It stays a low deferral with no owner named (the lead session's decision of 2026-12-12).
    location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py:833
    severity: low
  - summary: >-
      The package README says the compile reads "one pointer each for the ticket index"; past the pointer bound the
      index is now the numbered parts of one pointer (`part:<n>/<total>`), which the README does not say.
    evidence: |-
      2026-12-12, `src/shared/packages/pyforge-scribe/README.md` lines 60 to 64 on `52b675d794`; the README is
      outside this Story's Surface. It joins the two docs deferrals of Story 44.1 (the lead session's decision of
      2026-12-12).
    location: src/shared/packages/pyforge-scribe/README.md:63
    severity: low
  - summary: >-
      `_pointer_parts` leaves each part the room the bound leaves after the head, so a head over about 3,900
      characters (the path and the initiative ticket's title) gives parts over the 4,000-character bound, and an index
      with no epic or ticket line whose head alone is over the bound gives no part, so no node and no warning. The
      head is a repository-relative path and a title, far short of that in any real tree.
    evidence: |-
      2026-12-12, `src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py` line 1337 on `0805116039`
      (`room = _MAX_POINTER_TEXT_CHARS - len("\n".join(head)) - ...`), measured by calling `_pointer_parts`: a head of
      3,954 characters with 39 lines of about 66 gives 39 parts, the longest 4,042; a head of 4,040 characters with
      empty sections gives 0 parts. The reviewer of this Story found it, and the re-review's caveat on the capability
      text is this line: "each part at most 4,000 characters" holds for a head under about 3,900 characters.
    location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py:1337
    severity: low
---

<intent-contract>

## Intent

**Problem:** Story 44.1's separate review passed with three deferrals, each in `compile.py`: the compile finds a ticket's plan by its own rule, so it compiles an in-flight plan that joins no ticket where core's reader skips it; the initiative's ticket index is one pointer cut at the 4,000-character pointer bound, so entry titles are dropped; and the ticket-tree reads catch only `tomllib.TOMLDecodeError` and `TicketTreeError`, so a story file or plan with an invalid UTF-8 byte, or one that cannot be opened, aborts the whole compile (the CLI exits 2).

**Approach:** The compile reads each initiative's rows once through `pyforge.core.ticket_tree.read_statuses` and takes each in-flight plan from `TicketRow.plan` while the row's status (the plan's own, as the reader reads it) is in flight; its own plan rule (`_in_flight_plans`, `_LEAF_TICKET_TYPES`, `_frontmatter_fields`) goes. The ticket index stays one pointer while its titles fit the pointer bound; past it, it is emitted as numbered parts of one pointer (`part:<n>/<total>`), each within the bound and each cited at the initiative's `tickets/tickets.toml`, so every epic and entry title is in a ticket-index node, in order. An initiative whose ticket tree the reader cannot read (a `tickets.toml` that does not parse, a story file or plan that is not UTF-8 or cannot be opened) yields one warning that names each file it could not read; that initiative's ticket index and in-flight plans are skipped and every other node compiles, and the CLI exits 0.

Ledger key: `44-12-the-compile-joins-plans-through-core-s-ticket-rows-keeps-every-entry-title-in-the-ticket-index-and-degrades-on-a-file-it-cannot-read`. Type / Effort / Deps: fix / M / S-44.1 and marshal:S-139.1 (both landed on this lane's start, `f12de1779b`). Flag: none (`type: fix`).

### The three deferrals, read again at the start commit `f12de1779b`

1. `_in_flight_plans` at `compile.py:1241`, its plan rule at line 1251 (`"ticket" not in fields or fields.get("type") in _LEAF_TICKET_TYPES`), `_LEAF_TICKET_TYPES` at line 453, called from `_read_story_spec_surface` at line 612. As reviewed.
2. The pointer cut at `compile.py:1297` (`"\n".join(lines)[:_MAX_POINTER_TEXT_CHARS]`), the bound `_MAX_POINTER_TEXT_CHARS = 4_000` at line 169. As reviewed.
3. The `except (tomllib.TOMLDecodeError, ticket_tree.TicketTreeError)` at `compile.py:1284` (its `try` at 1281 to 1283). As reviewed. `pyforge.core.ticket_tree` reads a story file or plan with `read_text(encoding="utf-8-sig")` (`ticket_tree.py:122`), so an invalid byte raises a bare `UnicodeDecodeError` naming no file, and `cli.py` turns it, a `ValueError`, into exit 2.

### Measured at the start, against the Story's Given

The CLI compile of the real tree (`pixi run --frozen -e pyforge-scribe scribe graph compile` from the lane root, the flat-file store under the gitignored `.claude/data/`) exits 0: 1,280 nodes (commit 100, doc 807, memlog 44, memory 329), `graph.json` 3,336,555 bytes; 8 ticket-index nodes, each cut at 4,000 characters. The Given says entry titles are dropped "for seven of eight initiatives (entry counts 103 to 660)"; read again, all eight drop entry titles: warden's index holds 9 of its 103 entry titles and the seven others none; epic titles are cut too in six of the eight (herald 50 of 75, marshal 54 of 138, atlas 46 of 57, mason 43 of 52, doctor 44 of 84, steward 62 of 166). Entry counts now run 103 (warden) to 661 (steward); scribe's is 104 with this Story's entry. The guild's initiative has no `tickets/tickets.toml` and no index node.

### Readings this Story makes

1. **Which plans are in flight.** A plan compiles when `TicketRow.plan` names it and the row's `status` is `ready-for-dev`, `in-progress`, `in-review` or `built`. The reader sets that status from the plan's own `status` (an unknown one reads `blocked`), so the oracle is still the plan's status (SCRIBE-CAP-10) and the join is the reader's.
2. **One read per initiative.** `read_statuses` runs once per initiative and per compile, and its rows feed both the in-flight surface and the ticket index, so a tree the reader cannot read is warned about once.
3. **The design of the index: parts under the pointer bound, not one node per epic.** Chosen because each part stays within SCRIBE-CAP-20's pointer bound (no pointer grows past 4,000 characters), the index stays one pointer cited at the initiative's `tickets/tickets.toml` as Story 44.1 built it, the compile need not regroup core's rows by epic (a `TicketRow` carries no epic; only its `ref` prefix would say), and it adds the fewest nodes (an index of `n` characters becomes about `n / 4,000` parts; one node per epic would add about 655). An index that fits keeps its one node and its text byte for byte as Story 44.1 wrote it. The first part keeps the id `doc:<path>`; part `n` is `doc:<path>#part-<nnn>`, so the store's id order is the part order.
4. **What a file the reader cannot read costs.** The reader reads an initiative whole and raises on one bad file, so the compile cannot keep that initiative's other rows without a change to `pyforge-core` (marshal's, outside this Surface). It degrades that initiative's ticket index and in-flight plans to one warning that names each file of the ticket tree that does not read (it probes the reader's own files, each `tickets/tickets.toml` and `tickets/*.md` of the initiative and its epic folders, since a `UnicodeDecodeError` names no file); every other node, of that initiative and of every other, compiles. A finer cost needs the reader to skip or replace one bad file: handed to the lead as a deferral.
5. **The scope of "cannot be read".** The Story names story files and plans. The compile's other reads (memlogs, retrospectives, epic and initiative tickets, run folders, docs) read with `errors="replace"`, so an invalid byte never aborts them; an unreadable one (a permission error) still does, through `_node_from_text_file`. That is outside the Story's When: a deferral.

### Living CAP citations

- spec-pyforge-scribe SCRIBE-CAP-10 and SCRIBE-CAP-20 (each amended 2026-12-06; the clauses tagged for Story 44.1, which this Story completes); FR-58; no AD moves.

## Boundaries & Constraints

**Always:**
- Reach the program and every initiative only through `pyforge.core.planning_store`, and every ticket, title, status and plan only through `pyforge.core.ticket_tree`.
- Build every fixture ticket tree with the testing kit; change a built file only after the build, as its README allows.
- Write each new test red first, its log in the lane's scratch folder, and show each red again with its fix reverted.

**Never:**
- Never change `pyforge-core` or `pyforge-testing-kit`; never edit a `tickets.toml`, a `SPEC.md`, a memlog, a ledger or a Dream.
- Never run a compile that writes a tracked file or the shared Postgres cluster.

## Acceptance Criteria

**Given** Story 44.1's three deferrals, read again at `f12de1779b` as above
**When** the compile takes each in-flight plan from `TicketRow.plan`, emits the ticket index in parts under the pointer bound, and degrades an unreadable story file or plan to a warning that names it
**Then** on a kit-built store: a plan that joins no ticket yields no node (`test_a_plan_that_joins_no_ticket_yields_no_node`); every entry title of an initiative with more entries than one pointer holds is in a ticket-index node, in order, each part within the bound (`test_every_entry_title_of_a_large_initiative_is_in_a_ticket_index_node_in_order`); a planted plan or story file with an invalid byte, and a plan that cannot be opened, yield a warning naming the file while every other node compiles and `scribe graph compile` exits 0 (`test_a_story_file_or_plan_that_cannot_be_read_costs_a_warning_naming_it_and_the_compile_exits_0`, three cases); each test fails with its fix reverted
**And** the evidence says at which line each deferral now sits; both halves of scribe's suite meet the lane's bar; the compile of the real tree exits 0 before and after, with its node count and bytes

**Commands (each verdict read from its exit code):**

- `PYTHONPATH=src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/unit/test_compile.py -rs` exits 0, `skipped == 0` in its JUnit report.
- `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` and `pyforge-scribe-live-test`: no failing id beyond the start commit's.
- `pixi run --frozen -e pyforge-scribe scribe graph compile` on the real tree exits 0.
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_planning_store_has_one_resolver.py -q` exits 0.
- `pixi run --frozen -e pyforge-guild lint-types` exits 0.

</intent-contract>

## Binding

- Capability: spec-pyforge-scribe SCRIBE-CAP-10 and SCRIBE-CAP-20; FR-58; no AD moves.
- Epic: Epic 44, wave 2 of the execution branch; this Story's branch is `v7-w2-scribe-d`, cut from `f12de1779b` (the wave branch after the conversion of the planning store, with Stories 44.1, 44.2, marshal 139.1 and 139.3 landed).
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', as the lead session reads it for a converted tree.
- Spec surface, ledger, `done`: the lead session's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

**Built and committed; ready for review.** Commits on `v7-w2-scribe-d`, from `f12de1779b`: `fa356a929c` (this plan, `in-progress`), `e11be2c8f5` (plans joined through core's rows), `f574f43719` (the ticket index in parts), `806161be04` (the degrade on a file the reader cannot read), `752ab5cdce` (the test of the two guards for a file that changes after the reader read it), `c1fb6b7656` (the compiled skill's two moved line numbers, re-anchored), `52b675d794` (a type declaration in `_pointer_parts`). The commit that writes this section moves the status to `in-review`. Logs are in the lane's scratch folder, `lane-scribe-d/`.

- **Where the three deferrals sit now** (`compile.py` at `52b675d794`). (1) The plan rule is gone (`_in_flight_plans`, `_LEAF_TICKET_TYPES`, `_frontmatter_fields`): the rows are read once by `_read_ticket_rows` (line 485, called at 270) and a plan compiles in `_read_story_spec_surface` (625) on the test at line 636, `row.plan is None or row.status not in _IN_FLIGHT_PLAN_STATUSES`. (2) The cut at the old line 1297 is gone: `_ticket_index_nodes` (1285) hands the head and the two sections to `_pointer_parts` (1328), which keeps one text while it fits (1333) and otherwise fills parts within the room the bound leaves (1337); the bound itself stays `_MAX_POINTER_TEXT_CHARS` at line 169. (3) The `except` at the old line 1284 is now the reader's call in `_read_ticket_rows`, `except (ticket_tree.TicketTreeError, UnicodeDecodeError, OSError)` at line 495, its warning naming the files `_unreadable_ticket_files` (503) finds; the plan node's read catches `OSError` at line 640, and the index's own read catches `UnicodeDecodeError` and `OSError` at line 1299.
- **Red first.** The new tests on the untouched `compile.py` (`f12de1779b`'s, with this Story's tests): exit 1, 5 failed (`red/red_untouched.log`): the plan no ticket answers compiled; one index node of 4,000 characters; `UnicodeDecodeError` out of `compile_graph` for the plan and for the story file; `PermissionError` for the unreadable plan. With the start's `compile.py`, `scribe graph compile` on a planted plan exits 2 with `'utf-8' codec can't decode byte 0xff in position 70: invalid start byte`, naming no file (`red/cli_exit_start.log`).
- **Each test red with its fix reverted**, each on a scratch copy of scribe's `src` with one fix undone (`red/mutant-*.log`): the plan rule restored, `test_a_plan_that_joins_no_ticket_yields_no_node` fails (and the unreadable case, as the old rule reads the file itself); the index cut at the bound again, the large-initiative test fails; the reader's call catching `TicketTreeError` only, all three cases of the cannot-be-read test fail. The guards for a file that changes after the reader read it: the plan node's `OSError` catch removed, the `plan-gone` case fails on `FileNotFoundError`; the index's catch narrowed to `TOMLDecodeError`, the `index-invalid-byte` case fails on `UnicodeDecodeError`.
- **Green.** `test_compile.py`: exit 0, 84 passed, JUnit `skipped="0"` (`final/test_compile.xml`). The warnings read, for a planted plan, `ticket tree <initiative> unreadable -- its ticket index and in-flight plans skipped: <plan path>: 'utf-8' codec can't decode byte 0xff in position 70: invalid start byte`, and for an unreadable plan `...: <plan path>: Permission denied` (`green/warnings_peek.log`).
- **The real tree** (`pixi run --frozen -e pyforge-scribe scribe graph compile` from the lane root; its only warning both times is the missing transcript root of this worktree's path). Before, on `f12de1779b`: exit 0, 1,280 nodes (commit 100, doc 807, memlog 44, memory 329), `graph.json` 3,336,555 bytes; 8 ticket-index nodes, 32,000 characters of text, 36,695 bytes of the graph. After, on `c1fb6b7656`: exit 0, 1,331 nodes (doc 858), 3,564,686 bytes (+228,131, +6.8 %); 58 ticket-index nodes (herald 5, marshal 15, atlas 5, warden 3, mason 4, doctor 7, scribe 3, steward 16; the guild has no index), 217,615 characters, 251,276 bytes, the longest part 3,992 characters; every epic and entry title of every initiative is in its index's parts, in order (2,276 entries, 655 epics). The 51 new nodes are the 50 extra parts and this Story's own plan, in flight; no node of the start's graph is gone but the six commits this branch replaced in the last 100. One node per epic would have added about 655 nodes.
- **The bar** at `52b675d794` against `f12de1779b`, id for id from JUnit (`start/`, `final/`). `pyforge-scribe-test`: exit 0 at both, 554 then 561 passed, the same 5 skips, no failing id at either end. `pyforge-scribe-live-test`: exit 1 at both, the same 8 failing ids at both ends, none new and none repaired: the 7 errors of `test_public_contract` (`test_contract_records_every_item_the_code_serves` and the 6 cases of `test_checker_names_a_missing_item`) read the v6 path `_bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-pyforge-scribe/contract.md`, and `test_spec_not_behind_memlog::test_scribe_spec_is_judged_with_no_known_row` reads the v6 Spec path; Story 44.4 repairs them. The store guard `tests/scripts/test_planning_store_has_one_resolver.py`: exit 0, 15 passed. `lint-types`: exit 0. The compiled skill's ownership test (`tests/meta/test_skf_skill_ownership.py`): 5 passed after the re-anchor.
- **The two cross-station ratchets**, at `f12de1779b` (a scratch clone) and at `52b675d794`: core's `test_station_exclusions_only_shrink.py` exits 1 at both with the same 2 failures, each naming steward files only (`skill_forge.py`, `skill_tree.py`); steward's `test_station_tests_trigger_map.py` exits 1 at both with the same 8 failures and the same assertion lines, naming marshal's and herald's tests and steward's and core's declarations only. No failure line at either end names a file of this Story. Its tests hand no repository root to code under test (each builds its store under `tmp_path`), and it adds no live test, so it reads no real-tree path.

**Fix after review, 2026-12-12.** The review of `0805116039` sent the Story back test-only: `compile.py` is right (a 1,452-case sweep of `_pointer_parts` found no violation, the fitting case is byte-identical to `f12de1779b`, the real tree compiles with every title in order), but 11 of 24 mutants of its changed lines survived the package half. This part changes no production code; it is commit `696c779691` on `v7-w2-scribe-d`.

- **Tests added**, all in `tests/unit/test_compile.py` (11 ids): `test_the_parts_of_a_pointer_hold_every_line_in_order_within_the_bound_at_each_line_length` (`_pointer_parts` over line lengths 40 to 139: more than one part, each at most 4,000 characters, head then `part:<n>/<total>`, every epic and ticket line in order under its label); `test_an_index_of_the_bound_or_less_is_one_text_and_one_char_more_is_parts` (a whole of 3,999, 4,000 and 4,001 characters: one text with no `part:` line, one text, parts); `test_an_index_that_fits_is_one_node_with_the_plain_id_and_no_part_line` (the fixture's index is one node, `doc:<path>`); `test_the_ids_of_a_large_index_are_the_plain_id_then_three_digit_parts_in_the_stores_order` (20 parts: `doc:<path>`, then `#part-002` and on, in the store's iteration order); `test_each_part_of_a_large_index_opens_with_the_label_of_the_section_it_runs_into` (one label opens each run, none repeats, a continuing part opens with it); `test_a_tickets_toml_that_cannot_be_read_costs_one_warning_naming_it_and_that_initiatives_ticket_index_and_plans` (4 ids: a syntax error or an invalid byte, in the initiative's or in an epic's `tickets.toml`: exactly one store warning naming the file, that initiative's ticket index and in-flight plans absent, every other node kept). The unreadable-plan case no longer fails as root: `_plant_unreadable` skips as root and on Windows, like the unreadable-root test beside it, and `SKIP_SITES` in `tests/meta/test_live_tree_split.py` names that one site (the closed list reds an unlisted skip).
- **Each new test can fail** (the review's mutants, one at a time, on a scratch copy of scribe's `src` ahead of the lane's on `PYTHONPATH`, the lane's file untouched; logs in `lane-scribe-d-fix/mutfinal/` and, over the whole `test_compile.py`, `mutfull/`): m06 (`TicketTreeError` dropped from the reader's `except`) killed by the toml test, syntax-error cases (2); m09 (the probe skips `tickets.toml`) by the toml test, invalid-byte cases (2); m20 (`<=` to `<` at the bound) by the wholes test at the bound; m21 (never fits) by the wholes test (2 cases) and the fits test; m22 (no part-line allowance) by the sweep; m28 (label before every line) by the label test; m29 (a new part has no label) by the sweep, the wholes test over the bound and the label test; m33 (`#part-<n>` unpadded) by the ids test; m34 (the first part `#part-001`) by the fits test and the ids test. m25 and m15 are equivalent (accepted by the review). Over the whole file seven mutants of the thirty-seven in the review's script survive: m15 and m25, and m12, m16, m17, m24 and m26, which are outside the review's list (m12 words the fallback reason, m16 and m17 change the index's own read after the reader read it whole, m24 only tightens a cut, and m26 overshoots inside the part-line allowance's slack).
- **Suites** at `696c779691`. `pyforge-scribe-test`: exit 0, 572 passed, 5 skipped, JUnit 577 tests (561 passed and the same 5 skipped at `0805116039`: the 11 new ids and none other). `pyforge-scribe-live-test`: exit 1, the same 8 failing ids as at the start (the 7 errors of `test_public_contract` and `test_spec_not_behind_memlog`, Story 44.4's), none new. `pixi run --frozen -e pyforge-guild lint-types`: exit 0.
- **Deferrals**: the three above move from `minor` to `low`; a fourth is added, `compile.py:1337` (a head over about 3,900 characters breaks the bound, and an index with no lines gives no part), the reviewer's, low.

### Reviews and `done`, 2026-12-12 (the lead session)

Two rounds of separate review, by one reviewer (`a9d818b3c244f046d`) in a session apart from the build, so
`review_loop_iteration` is 2.

Round 1 (the lane's `f12de1779b..0805116039`) sent the Story back on its tests alone. The reviewer took `compile.py` to
be right on every measure: a 1,452-case sweep of `_pointer_parts` found no violation of the bound, the order, the part
line or the fit; the fitting case is byte-identical to `f12de1779b` on the kit fixture; six planted unreadable files each
gave one warning naming the file, exit 0, with the other initiatives intact; the compile of the real tree exits 0 with
1,331 nodes, all 655 epic and 2,276 entry titles in order across the parts of the eight indexes (5, 15, 5, 3, 4, 7, 3
and 16 parts, the longest 3,992 characters); the suites equal the start plus seven new ids; the ratchets name no file of
the Story. Finding F1: 11 of 24 mutants survived the whole package half (the part-line allowance, the bound's
comparison, the fits test, the unpadded part number, the first part's id, `TicketTreeError` dropped from the reader's
`except`, the part section label and the probe of `tickets.toml`; two were equivalent). The reviewer's three deferrals
were `compile.py:1337`, core's `ticket_tree.py:122` and the `pytest.fail` of `_plant_unreadable` in
`test_compile.py`; the plan's own deferrals were accurate, with `minor` read as `low`.

Round 2 (the narrow re-review of `0805116039..f8675468d8`) passed it: the nine mutants of the fix list were killed, no
line under `src` changed, the `SKIP_SITES` entry in `tests/meta/test_live_tree_split.py` is minimal, and the package
half reads 572 passed, which is 561 plus the 11 new ids. The reviewer found the SCRIBE-CAP-10 and SCRIBE-CAP-20 texts the fix session
proposed true, with two caveats: "each part at most 4,000 characters" holds for a head under about 3,900 characters (the
deferral at `compile.py:1337`), and the warning names a bad `tickets.toml` in the reader's form
`<folder>/tickets/tickets.toml`.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The ticket index as the numbered parts of one pointer is accepted over one node for each epic: each part stays within
   SCRIBE-CAP-20's pointer bound, and the index stays one pointer cited at the initiative's `tickets/tickets.toml`.
2. The send-back is answered by one small fix session (tests only, no change under `src`), accepted after a narrow
   re-review by the same reviewer; the `_plant_unreadable` helper now skips as root and on Windows, as the helper at
   line 620 does.
3. No new Story is minted: the deferral on core's reader stays low, its owner the core `ticket_tree` owner (marshal
   Epic 139). The README line joins the two docs deferrals of Story 44.1, and the unreadable-file read at
   `compile.py:833` stays a low deferral.
4. SCRIBE-CAP-20 keeps its heading and gains the clause. The SCRIBE-CAP-10 and SCRIBE-CAP-20 texts are not rendered at this close: the kept
   hand-back gives them as proposals with parts elided and no current sentence beside them, so they are carried in the
   memlog's decision line (with the `(a head under about 3,900 characters)` caveat) for the lead session's spec-text
   pass.
5. The surface reconcile adds `tests/meta/test_live_tree_split.py`, whose closed skip list needed one `SKIP_SITES`
   entry, outside this plan's Surface.

Landed on the wave's branch by cherry-pick: lane `v7-w2-scribe-d`, 10 commits, `af6d8dd03e` (the plan, in progress) to
`31404c7504` (the plan's fix record). The lead session found the lane's files equal to the wave's tip there, and
`test_compile.py` with `test_live_tree_split.py` passed (125).

Stays open: the four deferral entries in this plan; the three entries in Story 44.1's plan that name this Story as owner
(the plan rule, the index cut and the unreadable-file crash) are met by this Story's tests, and the lead session decides
whether they are dropped there; the spec-text pass. No operator-run proof is owed.

## Spec Change Log

- 2026-12-12: minted on branch `v7-w2-scribe-d` from the Story's text in `archive-v6/epics.md` (the lead session's mint under ruling (cd)); `draft`, then `ready-for-dev` with the readings above, then `in-progress` once the three tests ran red on the untouched `compile.py`.
- 2026-12-12: built on `v7-w2-scribe-d` (`e11be2c8f5` to `52b675d794`); status `in-review`; three `deferred:` entries.
- 2026-12-12: separate review sent it back on its tests alone; the fix session added 11 tests (`696c779691`) and the
  fourth deferral; the narrow re-review passed it; closed `done` by the lead session (see "Reviews and `done`" in
  Result).

## Criteria from v6 epics.md (Story 44.12)

See `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/archive-v6/epics.md`, `### Story 44.12: the compile joins plans through core's ticket rows, keeps every entry title in the ticket index, and degrades on a file it cannot read`.

## Covers (v7 ids)

Added 2026-12-18 by scribe Story 45.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `SCRIBE-REQ-25` (FR-58). Restored on the evidence of `archive-v6/epics.md` line 2142, the archived Story's `**FR/AD:**` field: spec-pyforge-scribe CAP-10 and CAP-20 (each amended 2026-12-06; the clauses tagged for Story 44.1, which this Story completes); FR-58; no AD moves.
