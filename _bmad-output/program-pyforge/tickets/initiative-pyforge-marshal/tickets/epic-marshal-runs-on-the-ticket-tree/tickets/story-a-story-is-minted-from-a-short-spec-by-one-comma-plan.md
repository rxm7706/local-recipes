---
title: '139.30: a Story is minted from a short spec by one command that adds the entry and appends its Dream lines'
type: chore
ticket: 30
created: '2026-12-17'
status: done
spec: spec-pyforge-marshal
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["scripts/mint_story.py", "scripts/mint_story_template.yaml", "src/shared/packages/pyforge-marshal/tests/unit/test_mint_story.py", "docs/how-to/one-chain-station-ops.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/tickets.toml
  - docs/dreams/pyforge-marshal.md
  - docs/how-to/one-chain-station-ops.md
warnings: []
deferred:
  - summary: >-
      `pyforge.core.ticket_tree` has a function for each of the script's reads and for `mark`, and none for `add`, so a
      caller that mints repeats the argv the reader builds and runs the script's stdin through `PosixProcess.run_bytes`.
    evidence: |-
      2026-12-17, building Story 139.30. `scripts/mint_story.py` (`add_entry`) builds `uv run <tickets.py>
      --project-root <root> add <folder>` itself, the form `ticket_tree._run` builds for every other verb, because
      `_run` passes no standard input and `ticket_tree.py` is another lane's file in this wave. A `ticket_tree.add(repo_root,
      station, epic_folder, entry, runner=...)` that sends the entry on stdin would leave one builder of that argv.
    location: src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py:338
    severity: low
  - summary: >-
      A `needs: <other station>:<ref>` that names a ticket an earlier spec of the same run mints in that other station
      is refused, because only the spec's own station sees the run's minted refs.
    evidence: |-
      2026-12-17, the separate review of Story 139.30 (its second deferral); the owner is a marshal follow-up of the
      mint command. The other stations' statuses come from the store alone; the refusal comes before any write, so it
      is conservative; confirmed on a kit store.
    location: scripts/mint_story.py:487
    severity: low
  - summary: >-
      The epic folder is built as the initiative folder, `tickets` and the epic's folder name, a layout literal beside
      `planning_store` and `ticket_tree`; the resolver guard flags only the program and initiative names, so it passes.
    evidence: |-
      2026-12-17, the separate review of Story 139.30 (its third deferral); the owner is the deferral above on
      `ticket_tree`'s missing `add`, which can take it. `_TICKETS` is `scripts/mint_story.py:67`.
    location: scripts/mint_story.py:557
    severity: low
  - summary: >-
      An `after` item naming a ticket of an earlier epic that the epic does not declare is minted and then reported as
      a new `tickets.py status` problem (exit 1), rather than refused before the write.
    evidence: |-
      2026-12-17, the separate review of Story 139.30 (its sixth deferral); the owner is a marshal follow-up of the
      mint command. The same class as the accepted case of a later epic's `done` ticket; confirmed on a kit store.
    location: scripts/mint_story.py:623
    severity: low
  - summary: >-
      `docs/reference/station-cheat-sheet.md` reads stale against `scripts/docs_station_cli.py` in some environments,
      so `docs-currency` names it there; no station CLI this Story touched derives it.
    evidence: |-
      2026-12-17, the separate review of Story 139.30 (its seventh deferral, unrelated to the Story and older than it);
      the owner is whoever regenerates the page. The finding follows the environment the generator runs in.
    location: docs/reference/station-cheat-sheet.md:1
    severity: low
---

<intent-contract>

## Intent

**Problem:** On 2026-12-17 three mint sessions spent 911k tokens to mint ten Stories, about 91k a Story: each re-read the
store, the entry form and the detectors, while the lead session minted four Stories with one script and `tickets.py
add` the same day. Minting a Story on the v7 store has no command of its own, so each session writes the entry by hand
(`tickets.py add` with a JSON object), checks its ref and its covers by eye, appends the station Dream by hand and runs
the store's checks and doctor's forward-dependency source itself.

**Approach:** one script, `scripts/mint_story.py`, takes one YAML spec per Story (`scripts/mint_story_template.yaml`
lists the keys) and does the whole mint. It checks every spec before it writes anything (refusing, with exit 2 and one
JSON object on stderr that names each problem), then adds each entry with `tickets.py add` in the converted-entry form,
checks the printed ref against the spec's `expect`, appends one Dream entry per station and runs `tickets.py status` and
`trace` and doctor's forward-dependency source, reporting each problem that is new (exit 1). It reaches the store only
through `pyforge.core.planning_store` and `pyforge.core.ticket_tree` and starts every process through
`pyforge.core.process`. The tests are in marshal's live half and run the checkout's own `tickets.py` on a store the kit
builds.

Ledger key: none (Story 139.30 is an entry of the v7 store, ref `139.30`). Type / Effort / Deps: chore / M / none.
Flag: none (a chore).

### Readings this Story makes

1. **Where it lives.** A plain script, `python scripts/mint_story.py`, with no pixi task and no marshal verb: a new
   pixi task changes `pixi.toml`, which other lanes may also touch, and a verb would change the contract's tables and
   the CLI parity matrix for a command the operator runs from the repository. The Story's Surface offered either.
2. **How a spec names its epic.** By `epic:`, the epic's id in the initiative's `tickets.toml` or its slug, not by
   folder: the guard `tests/scripts/test_planning_store_has_one_resolver.py` reds a store-path literal in `scripts/`, so
   the folder comes from `tickets.py status`'s own `epics` rows (`folder`, `slug`, `id`, `next_id`).
3. **What "undeclared cover" means.** A `covers` id that the epic's `trace` row does not list under `declared_ids`,
   with a sub-id (`MARSHL-CAP-307.2`) resolved to its parent as `tickets.py` resolves it (`_resolve_declared_id`, `SUB_ID_RE`).
   An epic that declares nothing makes every cover undeclared: no data is not a pass.
4. **What "forward wait" means.** Doctor's rule (`sources/deps.py`, `_forward_waits`), applied to the entry the command is
   about to add, which goes last in its epic: an `after` item that names a ticket of an epic listed later, or such an
   epic, and is not `done`. An `after` item that names nothing in the tree is refused too, as doctor's `partial` warns of it.
   `test_the_waits_it_refuses_are_the_ones_doctors_source_fails` plants the same `after` as a listed entry and runs
   doctor's source for real: it fails exactly the waits the command refuses.
5. **A wait on a later ticket that is `done`.** Doctor does not judge it, so it is minted; `tickets.py status` flags
   every wait on a later epic (`undeclared_after`, `order_conflict`), so the command reports those two as new problems
   after the write (exit 1) and does not refuse. A test holds that split.
6. **What "a `needs:` note that names no ticket" means.** One that `pyforge.marshal.core.spec_deps.ticket_needs` cannot
   parse as `needs: <station>:<epic>.<entry>` (or `.*`), and one that parses and answers no ticket of that station's
   initiative (`need_status` is `unresolved`). A note on a gate that is no ticket starts `gated:`; the refusal says so.
7. **A batch.** Many specs on one command line are checked in order against the store as each earlier spec leaves it
   (the next ref, the sibling ids and the `needs:` targets it adds), and all are checked before the first is written. A
   `tickets.py add` that fails part-way (a refusal the checks did not foresee) appends the Dream lines of the Stories
   already minted, so the record matches the store, and exits 1.
8. **No status, no mark.** `tickets.py add` has no status key; the command refuses a spec that gives `status`,
   `blocked`, `id`, `ledger_key`, `hitl`, `plan` or `mark`, and never runs `tickets.py mark`: a new entry reads `planned`
   until the lead marks it.
9. **The test double.** The tests run `uv run <tickets.py>` with the test interpreter, as `test_drain_reads_the_ticket_tree.py`
   does, through a `PosixProcess` subclass; the production default is `PosixProcess` itself.

## Boundaries & Constraints

**Always:**
- Reach the store through `pyforge.core.planning_store` and `pyforge.core.ticket_tree`; start every process through
  `pyforge.core.process`; build the fixture stores with `pyforge.testing_kit.ticket_store`.
- Write each test first and show it red (here: the script absent, then a mutation of each check); read every verdict from its exit code.

**Never:**
- Never write a `blocked` status or mark a ticket from the command; never edit `ticket_tree.py`, `cli/dispatch.py`,
  `cli/gate.py`, `cli/deploy.py`, `adapters/vcs_git.py`, a doctor file or a steward file (other lanes own them).
- Never edit an initiative ticket, a memlog, a Dream, a `tickets.toml`, a generated page or `pixi.toml`.

## Acceptance Criteria

**Given** the three mint sessions of 2026-12-17 spent 911k tokens for ten Stories, each re-reading the store, the entry
form and the detectors, and the lead session minted four Stories with one script and `tickets.py add`
**When** one command reads a YAML spec per Story (epic, title, summary, story lines, effort, FR/AD, surface,
Given/When/Then/And, covers, after, risk, notes), builds the entry's description in the converted-entry form, runs
`tickets.py add`, checks the printed ref against an expected id, appends one Dream entry per station, and runs
`tickets.py status` and `trace` and the forward-dependency source
**Then** minting a planted spec into a kit-built store adds the entry with the expected ref and form and appends the Dream
lines (a test); a spec with an undeclared cover, a forward wait or a `needs:` note that does not name a ticket is refused
before anything is written (a test each)
**And** the command never writes a `blocked` status and never marks a ticket

## Binding

- Capability: spec-pyforge-marshal:MARSHL-CAP-307 (the story feed is the ticket tree); no capability text moves.
- Dream: `docs/dreams/pyforge-marshal.md`, the entry of 2026-12-17 that mints Story 139.30 (operator ruling (cn), 'Full 50% set').
- Epic: Epic 139, wave 3 of the execution branch; lane `v7-w3-marshal-mint`, cut from `6211c987f1`.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)'.

## Verification

**Commands (each verdict read from its exit code):**

- `pytest src/shared/packages/pyforge-marshal/tests/unit/test_mint_story.py` in `-e pyforge-marshal`: 36 tests, each Then
  among them.
- both marshal halves: no failing id the start commit lacked.
- `pyforge-core`'s `tests/meta/test_station_exclusions_only_shrink.py` (core env) and steward's
  `tests/meta/test_station_tests_trigger_map.py` (steward env).
- `tests/scripts/test_planning_store_has_one_resolver.py`.
- `ruff check` and `ruff format --check` on the two Python files, with marshal's `pyproject.toml`; `mypy` on both.
- Dry run on the real store: `python scripts/mint_story.py --dry-run <spec>` reads 139.31 as the next ref, finds
  `MARSHL-CAP-307` declared, and a planted bad spec is refused for its undeclared cover, its forward wait on 140.1 and
  its `needs: the operator` note.

</intent-contract>

## Result

**Built** (commit `b660738056`, then this plan), on lane `v7-w3-marshal-mint`:

- `scripts/mint_story.py`: `parse_spec` / `load_spec` (the spec's shape), `build_description` / `build_entry` (the
  converted-entry form), `build_dream_entry`, `plan_mint` (every check, all before a write), `add_entry` (`tickets.py
  add` on stdin), `run_checks` and `forward_dependency_problems` (after the writes), `mint` and `main` (exit 0, 1 or 2).
- `scripts/mint_story_template.yaml`: the spec's keys, each with its meaning; a test reads it as a spec.
- `src/shared/packages/pyforge-marshal/tests/unit/test_mint_story.py`: 36 tests in marshal's live half (the module reads
  `scripts/`, the template, `docs/dreams` and the installed `tickets.py`, which the live job's trigger paths already hold).
- `docs/how-to/one-chain-station-ops.md`: one paragraph after the numbered steps of the section on the living chain, and
  the two new files in its `sources:`.

**Red first.** Run before the script existed, all 30 tests of the first draft of the module errored with `FileNotFoundError`
on `scripts/mint_story.py` (`w3-marshal-mint/red-1-script-absent.log`). Each check was then mutated in place and the
module re-run (`mutation-M1` to `mutation-M9` logs): the undeclared cover accepted, the forward wait ignored, the
`needs:` note unchecked, the `And` line dropped, the Dream append skipped, a `status` key allowed through, the expected
ref unchecked, a `status` written into the entry, and `tickets.py mark` run after an add. Each mutation reds the test or
tests of its own Then and the module is green on the restored script.

**Then, test by test.**

- *A planted spec mints with the expected ref and form and appends the Dream lines:*
  `test_a_planted_spec_mints_with_the_expected_ref_and_form_and_appends_the_dream_lines` (the whole entry table, the
  description against a golden of the converted form, and the Dream file byte for byte), with
  `test_a_batch_mints_in_order_with_one_dream_entry_for_each_station` and
  `test_an_add_that_fails_part_way_leaves_the_dream_lines_of_what_was_minted`.
- *An undeclared cover is refused before anything is written:*
  `test_a_spec_with_an_undeclared_cover_is_refused_before_anything_is_written`; *a forward wait:*
  `test_a_spec_with_a_forward_wait_is_refused_before_anything_is_written` (four forms) and
  `test_the_waits_it_refuses_are_the_ones_doctors_source_fails` (six cases against doctor's source run for real); *a
  `needs:` note that names no ticket:*
  `test_a_needs_note_that_names_no_ticket_is_refused_before_anything_is_written` (five notes). Each holds every file
  under `_bmad-output` and `docs` byte for byte and counts no `add` call.
- *And, no `blocked` and no mark:* `test_a_minted_entry_has_no_status_and_no_plan_and_the_command_never_marks` and
  `test_a_spec_that_gives_a_status_or_a_blocked_key_is_refused`.

**Suites** (start commit `6211c987f1`, lane code on `PYTHONPATH`): the package half read 14149 passed, 17 skipped and
the live half 639 passed, before the change, with no failing id in either; the end counts are in the hand-back.

**For the lead** (decisions and what the lane could not do):

1. Steward's `tests/meta/test_station_tests_trigger_map.py` reds three tests on the new live test, because it hands the
   repo root to `install_tickets_script` as `test_needs_holds_a_ticket.py` does. The declaration is one line in
   `ROOT_HANDOFF_INPUTS["marshal_live"]`, which this lane does not own (`w3-marshal-mint/steward-handoff-declaration.patch`):
   `"src/shared/packages/pyforge-marshal/tests/unit/test_mint_story.py": _H["TICKET_STORE_AND_SCRIPT"],` before
   `test_model_cost_live_tree.py`. With it applied transiently in the lane, the file passed (69 passed); reverted.
2. The two new files are in no Spec's surface; `scripts/mint_story.py` and `scripts/mint_story_template.yaml` belong to
   marshal's initiative surface or `scripts/spec_surface_allowlist.txt`, and the how-to page's `sources:` moved.
3. No capability text moves: MARSHL-CAP-307 reads which stories exist; this command writes them and cites it as the
   Story's own `FR/AD` says.

### Reviews and `done`, 2026-12-17 (the lead session)

- One full review, by a separate session (operator ruling (bx)): PASS, no send-back, seven low deferrals. As the
  reviewer measured: `test_mint_story.py` 36 passed; marshal's package half 14149 passed, 17 skipped, as the build's;
  the core ratchet 18 passed, and the steward ratchet's three reds named only the root handoff the lead declares; a
  real-store `--dry-run` from the how-to's invocation would mint `139.31`; on a scratch clone of the real store, each
  bad spec is refused with only its problem and nothing written, and a good pair mints with one Dream entry; the forward
  rule agrees with doctor's `forward-dependency` source on 20 of 21 shapes of the real tree (the script right on the
  21st) and on 72 of 72 on a kit store; the description of the four entries the lead minted that day rebuilds byte for
  byte; 20 mutants, all killed.
- Released by operator ruling (cr), "release the four churn Stories and build 71.15 first".
- Decisions of the lead session (under the operator's standing word 'Pre-approve, keep final gate (Recommended)'; not
  the operator's words): the builder's five decisions stand. Three of the review's deferrals were fixed at integration
  rather than deferred (`7c83a9e954`): a forward-dependency finding matches a minted Story by station as well as ref,
  `--date` must read `YYYY-MM-DD`, and the story-line message says "starts with". Steward's `ROOT_HANDOFF_INPUTS`
  declares the new test's root handoff (`66b5c18249`); the two new scripts join a surface in the lead's spec-surface
  reconcile.
- Landed on the wave-3 integration branch `bmad-v7-wave-3-2026-12-17` by the merge `df2ee84c7b` (lane commits
  `b660738056` and `03f5fe8b33`), then `7c83a9e954` and `66b5c18249`.
- Open: five low deferrals (above): `ticket_tree` has no `add`, a cross-station `needs` on a same-run mint, the epic
  folder literal, an undeclared earlier-epic `after` found after the write, and the cheat sheet's environment-bound
  staleness.

## Spec Change Log
