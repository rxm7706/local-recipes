---
title: "139.5: a dependency on another station's story holds a ticket back"
type: chore
ticket: 5
created: '2026-12-12'
status: done
story: 139-5-a-dependency-on-another-station-s-story-holds-a-ticket-back
spec: spec-pyforge-marshal
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/spec_deps.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_fleet.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/drain_plan.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/findings.py", "src/shared/packages/pyforge-marshal/tests/unit/", "src/shared/packages/pyforge-marshal/tests/meta/", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/contract.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/story-the-story-feed-and-the-story-key-come-from-the-t-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/story-a-landing-marks-the-plan-done-and-reads-no-feed-plan.md
  - _bmad/method/scripts/tickets.py
  - docs/dreams/pyforge-marshal.md
  - docs/dreams/pyforge-steward.md
warnings: []
deferred:
  - summary: >-
      The drain's v6 ledger fallback stays: `_parse_sprint_ledger_statuses` is parked in `cli/land.py` only for
      `cli/dispatch.py`'s import, and this Story's Then does not reach it.
    evidence: |-
      cli/dispatch.py:202 imports `_parse_sprint_ledger_statuses` from `cli/land.py`; `_station_ledger_statuses`
      and `plan_station_cycle`'s else-branch read the v6 ledger when a station has no initiative. Story 139.6's
      decision 3 named Story 139.5 the owner, but 139.5's Then (a `needs:` line holds a ticket) does not name the
      fallback. 23 marshal test files name the v6 ledger (1,906 test functions at most), so its removal is a Story
      of its own.
      At the close, 2026-12-12 (the lead session): a marshal Story in Epic 139, after Story 139.18, retires the
      fallback with `_parse_sprint_ledger_statuses` in `cli/land.py`; it is minted on the execution branch at the
      wave's close. The import was on line 200 when this entry was written and is on line 202 at the close.
    location: >-
      src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py:202
    severity: low
  - summary: >-
      `pyforge.core.ticket_tree.TicketRow` carries no `notes`, so marshal reads each entry's notes itself.
    evidence: |-
      TicketRow (ticket_tree.py:66) is ref, title, type, v6_key, status, story, plan; the script's `status` and
      `next` rows carry no notes either, and `find` costs about 10 s a ticket. `ticket_notes` in cli/dispatch.py
      reads the breakdown files the script reads. A `notes` field on TicketRow would let both readers share one
      parse; core is outside this Story's Surface.
      At the close, 2026-12-12 (the lead session): a core Story that gives `TicketRow` its `notes` is queued for
      the execution branch, so that marshal's `ticket_notes` can go.
    location: >-
      src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py:66
    severity: low
  - summary: >-
      The strip of a note's surrounding whitespace in `is_needs_line` has no test: no case plants a `needs:` line
      with spaces before it.
    evidence: |-
      2026-12-12, the separate review of Story 139.5. `core/spec_deps.py:229` reads
      `note.strip().startswith(NEEDS_PREFIX)`; a mutant of the review that removed the strip survived, the only
      survivor of its 20 mutants. A unit case that plants a note with leading spaces closes it.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/spec_deps.py:229
    severity: low
---

<intent-contract>

## Intent

**Problem:** an entry's `after` names tickets of its own initiative only; v7 has no form for a ticket of another
initiative, so `tickets.py next` lists as ready a ticket that waits on another station's story, and the drain's
narrowing (Story 139.4) reads `after` alone. The store conversion (steward Story 164.3) wrote each foreign id of a
story's v6 `**Deps:**` field as one note line `needs: <station>:<epic>.<entry>` in the entry's `notes`, a key the
script accepts and never interprets, so today such a dependency orders nothing.

**Approach:** one grammar for the note line in `core/spec_deps.py`; the drain's ticket feed reads each ready ticket's
`needs:` lines and the target initiative's statuses (`pyforge.core.ticket_tree.read_statuses`, no process) and holds a
ticket whose target is not `done`, naming the target and its status; a single dispatch refuses such a ticket before
any worktree; a line that names no ticket is a registered finding and holds its ticket. Tests first, red.

Ledger key: `139-5-a-dependency-on-another-station-s-story-holds-a-ticket-back`. Type / Effort / Deps: chore / M /
S-139.4 (done), steward:S-164.3 (built; the conversion wrote the lines). Flag: none (a chore).

### Readings this Story makes

1. **The grammar.** A note is a `needs:` line when it starts with `needs:`; the rest is one
   `<station>:<epic>.<entry>`, the station read by `identity.station_name` (its short or `pyforge-` form) and the
   reference by `identity.normalize`. `<station>:<epic>.*` is read as every ticket of that epic: the conversion wrote
   it from a whole-epic v6 Deps id (`S-139.*`, which marshal's Deps grammar already reads as a whole epic), and it is
   met only when every ticket of the epic is `done`. Any other text after `needs:` is a line that names no ticket.
2. **Where the lines are read.** The script's `status` and `next` rows carry no `notes` (measured on the tracked
   store: the row keys of both payloads), and `find` carries them at about ten seconds a ticket. The drain reads each
   ready ticket's entry from the breakdown file the script reads, `tickets/tickets.toml` of the epic folder the
   script's row names, with the standard library's TOML reader; `pyforge.core.ticket_tree.TicketRow` carries no
   `notes` (a deferral below).
3. **The target's status** is `pyforge.core.ticket_tree.read_statuses` of the target's initiative (no process): the
   plan's status, else the story file's, else `backlog` or `planned`. Only `done` meets it (operator ruling
   2026-12-07 (aw), Epic 139's HARD boundary), so `in-review` and `built` hold. A station that is not one of
   `planning_store.initiatives()`, an initiative the reader cannot read, or a reference its rows lack is unresolved:
   one `MRS-IDENT-001` finding (AD-38's "unresolved story reference") naming the ticket and the line, and the ticket
   held with the status `unresolved`, never a pass.
4. **The dispatch refusal** is the registered `MRS-DISP-070` (ERROR, already in `contract.md`), refused before any
   worktree, its message naming each target and its status. A new code would need `core/verdict.py`'s table, which
   the Surface does not name; MARSHL-CAP-308 asks for a registered `MRS-DISP` code and no new exit code.
5. **`drain --plan`.** A held ticket's `tickets.held` row keeps `story` and `waiting_on` (each target written
   `<target> (<status>)`) and gains `needs`, one `{target, status}` per unmet line; the text form gains one `held`
   line per held ticket.
6. **The v6 ledger fallback** (Story 139.6's decision 3 named this Story its owner): not retired here. The Then does
   not name it, and retiring it rebuilds the drain tests that build a v6 ledger fixture. `_parse_sprint_ledger_statuses`
   stays parked in `cli/land.py`, imported by `cli/dispatch.py`; a deferral below with the count.
7. **Story 139.9's deferral 2** (carried here by the lead): the drain's `followup_pass_ran` wiring
   (`cli/drain_plan.py`) gains a test, red with the wiring removed.

### Living CAP citations

- spec-pyforge-marshal:MARSHL-CAP-308 (ready 2026-12-06, re-derived 2026-12-07): the `needs:` line, the hold, the refusal,
  the finding and the live-tree check.
- spec-pyforge-marshal:MARSHL-CAP-152 and MARSHL-CAP-187 (realized): the drain's order and queue. No AD moves.

## Boundaries & Constraints

**Always:**
- Write each test first and show it red; read every verdict from its exit code.
- Reach the store only through `pyforge.core.planning_store` and `pyforge.core.ticket_tree`; build fixture stores
  with `pyforge.testing_kit.ticket_store`.

**Never:**
- Never commit under `_bmad-output/` except this plan; never edit a `tickets.toml`, `SPEC.md`, memlog, ledger or Dream.
- Never run the script's `mark`, or a real `marshal factory dispatch`, `drain`, `land`, `spin`, `refresh` or `preflight`.
- Never touch Story 139.18's files (`cli/status.py`, `cli/watch.py`, `scripts/fleet_picture.py`,
  `scripts/worktree_sweep.py`, `core/layer_savings_sources.py`).

## Acceptance Criteria

**Given** an entry's `after` takes a sibling's id or `<epic id>.<entry id>` of its own initiative, and no form for
another initiative; marshal's Deps grammar reads a `station:` qualifier and skips the id; the entry key `notes` is a
list of strings the script accepts and does not interpret
**When** a dependency on another station's ticket is one note line `needs: <station>:<epic>.<entry>`, parsed by the
one grammar in `core/spec_deps.py`; a drain holds, and a single dispatch refuses, a ticket with a `needs:` line whose
target is not `done` in its own initiative
**Then** unit tests on a kit-built store of two initiatives: a ticket whose target is `in-review` or `built` is held and
named, with the target and its status, in `marshal factory drain --plan`, and starts once the target is `done`;
`marshal factory dispatch` of a held ticket refuses with a registered `MRS-DISP` code before any worktree is
provisioned; a line naming an unknown station or reference is a registered finding, never a pass
**And** a live-tree test holds that every `needs:` line in every initiative of the program resolves (nine initiatives,
ruling (ai)); `contract.md` lists the code; both marshal suites and `lint-types` exit 0 (the one bar, ruling (p))

## Binding

- Capability: spec-pyforge-marshal:MARSHL-CAP-308; FR-258; MARSHL-CAP-152 and MARSHL-CAP-187 realized. No AD moves.
- Dream: `docs/dreams/pyforge-marshal.md`, "Marshal runs on the ticket tree" (2026-12-06); `docs/dreams/pyforge-steward.md`,
  rulings (e), (ai), (aw), (cb) and (ce).
- Epic: Epic 139, wave 2 of the execution branch; lane `v7-w2-marshal-o`, cut from the wave 2 tip `c811f4e934`,
  building Stories 139.5 and 139.22 in turn.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)'.

## Verification

**Commands (each verdict read from its exit code):**

- `PYTHONPATH=src/shared/packages/pyforge-marshal/src pixi run --frozen -e pyforge-marshal pytest src/shared/packages/pyforge-marshal/tests/unit/test_spec_deps.py src/shared/packages/pyforge-marshal/tests/unit/test_ticket_feed.py -q`
- `PYTHONPATH=src/shared/packages/pyforge-marshal/src:scripts pixi run --frozen -e pyforge-marshal pytest src/shared/packages/pyforge-marshal/tests/unit/test_needs_holds_a_ticket.py -q -m live_tree`
- both marshal halves: no failing id the start commit lacked.
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_planning_store_has_one_resolver.py -q`
- `pixi run --frozen -e pyforge-guild lint-types`

</intent-contract>

## Result

**Built** (commits `6510f9a872`, `e304b64416`, `e85b80cbcd`; the plan `e40df63a29`, `f138bf0830` and this one), on
lane `v7-w2-marshal-o` from the wave 2 tip `c811f4e934`:

- `core/spec_deps.py`: the one grammar of the note line (`Need`, `is_needs_line`, `parse_needs_line`,
  `ticket_needs`), the target's status (`need_status`, `UNRESOLVED_STATUS`) and the unmet set (`unmet_needs`, met
  only by `ticket_status.meets_prerequisite`).
- `core/dispatch_fleet.py`: `build_ticket_feed` takes each ready ticket's notes and the named initiatives' statuses;
  a ready ticket whose `needs:` target is not `done` is held (`held`, its target written `<target> (<status>)`, and
  `TicketFeed.needs_held`); a line that names no ticket is one `MRS-IDENT-001` and holds its ticket.
- `cli/dispatch.py`: `ticket_notes` (each entry's `notes` from the breakdown files the script reads, keyed by the
  reference `identity` renders), `needs_target_statuses` (`read_statuses` of each named initiative of the program),
  both wired into `read_station_ticket_feed`; `_not_startable_reason` names the `needs:` targets and their statuses
  in the `MRS-DISP-070` refusal.
- `cli/drain_plan.py`: a held ticket's row gains `needs` (`{target, status}`); the text form prints one `held` line
  per held ticket.
- `core/findings.py`: `MRS-DISP-070`'s registry comment names the hold. No new code, no new exit code.
- `.agents/skills/pyforge-marshal/0.1.4/pyforge-marshal/SKILL.md` and `provenance-map.json` (outside the Surface):
  their line anchors into `cli/dispatch.py` moved past the new reader (`test_skf_domain_skill.py`, red without it);
  no text of the skill changes, the precedent of `d6b8da4126`.

**Each Then, its test and its red run** (logs under the lane's scratch folder `red/`):

| Then | Test | Red |
|---|---|---|
| a ticket whose target is `in-review` or `built` is held and named, with the target and its status, in `drain --plan`, and starts once the target is `done` | `tests/unit/test_needs_holds_a_ticket.py::test_a_ticket_whose_target_is_not_done_is_held_and_named_with_the_target_and_its_status_then_starts_once_done` (both statuses), `::test_the_text_plan_names_each_held_ticket_with_its_target_and_status`; package half `test_ticket_feed.py` (three cases), `test_spec_deps.py` (four) | `139-5-live-red.log`, `139-5-pkg-red.log` (untouched source: `AttributeError`/`TypeError`, the held row missing) |
| `marshal factory dispatch` of a held ticket refuses with a registered `MRS-DISP` code before any worktree | `::test_a_dispatch_of_a_held_ticket_refuses_with_a_registered_code_before_any_worktree` (`MRS-DISP-070`, no worktree added, no launch) | `139-5-live-red.log` |
| a line naming an unknown station or reference is a registered finding, never a pass | `::test_a_line_naming_an_unknown_station_or_reference_is_a_registered_finding_never_a_pass` (unknown station, unknown reference, a line that names no ticket: each `MRS-IDENT-001`, held `unresolved`) | `139-5-live-red.log` |
| And: every `needs:` line of the nine initiatives resolves | `::test_every_needs_line_of_the_tracked_store_resolves[<initiative>]` (nine) and `::test_the_tracked_store_holds_needs_lines_to_judge` (291 lines read; at least 250) | `139-5-live-red.log` |
| Story 139.9's deferral 2: the drain plan's `followup_pass_ran` | `::test_the_drain_plan_lands_a_built_plan_only_once_its_follow_up_review_ran` | `139-9-defer2-followup-red-wiring-removed.log` (passes on the untouched source; red with the wiring replaced by `False`) |

**The bar** (ruling (p); start `c811f4e934`, final `e85b80cbcd`; each exit code read from its file):
| Run | Start `c811f4e934` | Final `e85b80cbcd` |
|---|---|---|
| marshal package half, unit and meta (`-e pyforge-marshal`) | exit 1: 7 failed, 14148 passed | exit 1: 7 failed, 14163 passed (the same 7 ids, all `test_dispatch_cfe_commit`) |
| marshal package half, second segment | exit 0: 32 passed | exit 0: 32 passed |
| marshal live half | exit 1: 24 failed, 31 errors (55 ids), 549 passed | exit 1: the same 55 ids, 567 passed |
| `pyforge-core` ratchets (`test_station_exclusions_only_shrink.py`, `test_process_sole_ownership.py`) | exit 0: 402 passed | exit 0: 402 passed |
| steward trigger map (`-e pyforge-steward`) | exit 1: 8 failed | exit 1: the same 8 ids |
| `lint-types` | exit 0 | exit 0 |
| resolver guard | exit 0 | exit 0 |

New failing ids: none. Repaired ids: none. `git status --porcelain`: empty. A first final run on `6510f9a872` found
two new ids, both fixed before this one: `test_ad23_inline_key_format_guard.py[cli/dispatch.py]` (the reader formatted
a reference inline; `e304b64416` renders it through `core/identity`) and `test_skf_domain_skill.py`'s two anchor tests
(`e85b80cbcd`). One line of the steward ratchet names a file of this Story, inside the already-red
`test_root_handoffs_are_declared_exactly`: "marshal_live: `src/shared/packages/pyforge-marshal/tests/unit/test_needs_holds_a_ticket.py`
hands the repo root to the code under test and is not in ROOT_HANDOFF_INPUTS" (a root handoff for the lead, below).

**Not built:** the drain's v6 ledger fallback stays (reading 6; first deferral). `contract.md` needs no change: it
lists `MRS-DISP-070`, the code this Story's refusal carries.

### For the lead

- MARSHL-CAP-308's marker moves when this Story lands; its text reads true except that the build also reads
  `<station>:<epic>.*` (reading 1). Proposed amendment of the intent's sentence "A dependency on another station's
  ticket is one line `needs: <station>:<epic>.<entry>` in the entry's `notes`, a key the script accepts and never
  interprets;" to "A dependency on another station's ticket is one line `needs: <station>:<epic>.<entry>` in the
  entry's `notes` (or `needs: <station>:<epic>.*`, every ticket of that epic, met when each is `done`), a key the
  script accepts and never interprets;".
- Surface reconcile (spec-pyforge-marshal): `src/shared/packages/pyforge-marshal/tests/unit/test_needs_holds_a_ticket.py`
  (new, under the Surface's `tests/unit/`); `.agents/skills/pyforge-marshal/0.1.4/pyforge-marshal/SKILL.md` and
  `provenance-map.json` (line anchors only).
- Root handoffs: `tests/unit/test_needs_holds_a_ticket.py` installs the checkout's `_bmad/method/scripts/tickets.py`
  into a kit-built store (as `test_drain_reads_the_ticket_tree.py` does) and its last two cases read the tracked store
  (`_bmad-output/program-pyforge/tickets/initiative-pyforge-*/tickets/**/tickets.toml` and the plans and story files
  `read_statuses` joins); it is marked `live_tree`.

- Decisions (each with this build's recommendation):
  1. Does the whole-epic form `<station>:<epic>.*` (five lines on one herald entry) count as every ticket of that
     epic, met when each is `done`? Recommended: yes; it is what the conversion wrote, and the build reads it so.
  2. Does the refusal reuse `MRS-DISP-070` rather than mint a code? Recommended: reuse; a new code needs
     `core/verdict.py`'s table, outside the Surface, and 070 already means "this ticket is not startable".
  3. Who owns the v6 ledger fallback's retirement (first deferral)? Recommended: a Story of its own in Epic 139,
     after 139.18, since it rebuilds the drain tests' v6 fixtures.
  4. Should `pyforge.core.ticket_tree.TicketRow` carry `notes` (second deferral)? Recommended: yes, in a core Story,
     so marshal's `ticket_notes` can go.

### Reviews and `done`, 2026-12-12 (the lead session)

One review round, so `review_loop_iteration` is 1. The separate review (reviewer `aa5762f7fdef6b19b`, lane
`v7-w2-marshal-o`, `c811f4e934..5aa1a2aabc`, which covers this Story and Story 139.22) passed this Story with no
send-back.

Measures, as the reviewer took them: 20 mutants, 19 killed; the one survivor is the strip in `is_needs_line`
(`core/spec_deps.py:229`, the low deferral added above). The 291 `needs:` lines of the tracked store are in the
canonical form, and the real tree's feed reads 0 findings and 15 holds. Suites: no new failing id (the marshal package
half 7 failing ids at the start and at the head, the same ones; the live half 55 at the start and 54 at the head, the
one repaired id belonging to Story 139.22); the cross-station ratchets the same; the `lint-types` legs exit 0.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The review agreed all six decisions the two builds recommended, four of them for this Story, and they stand as
   built: the whole-epic form `<station>:<epic>.*` counts as every ticket of that epic and is met when each is `done`;
   the refusal reuses `MRS-DISP-070` and no code is minted.
2. The drain's v6 ledger fallback is not retired here (the first deferral). A marshal Story in Epic 139, after Story
   139.18, retires it with `_parse_sprint_ledger_statuses` in `cli/land.py`; it is minted on the execution branch at
   the wave's close.
3. `TicketRow` carries no `notes` (the second deferral). A core Story for it is queued the same way, so that marshal's
   `ticket_notes` can go.
4. Story 139.9's second deferral, the drain's `followup_pass_ran` test, is met by the case in the table above: it
   passes on the untouched source and is red with the wiring replaced by `False`.
5. No status tag moves at this close: no requirement line of the initiative ticket carries an unbuilt tag that names
   Story 139.5. The amendment the build proposes for the sentence of MARSHL-CAP-308 (the second form
   `<station>:<epic>.*`, quoted under "For the lead" above) is not rendered: the review names no capability sentence
   and agrees only the builder's decision on the whole-epic form. It is left for the lead session's spec-text pass.
   `contract.md` needs no change, since it lists `MRS-DISP-070` and `MRS-IDENT-001`. The capability ledger's note for
   `pyforge-marshal:MARSHL-CAP-308` reads built, and the note for `pyforge-marshal:MARSHL-CAP-307` no longer names this Story as
   the one that retires the fallback.

Landed on the wave's branch by cherry-pick: lane `v7-w2-marshal-o`, 13 picks for the two Stories, this Story's
`f18af51377` to `9e4d643890`, with the repair `dc251e3b5f` after them. The lane's anchor commit for the compiled skill
(`e85b80cbcd`) conflicted with the wave's, and the lead session resolved it by moving the wave's anchors by name (the
lead's note counts 43 + 41). On the wave's branch the test files of the two Stories and the skill's meta tests: 837 passed; the landing-path
meta test was red only from Story 139.18's landing (three pins above their counts, which the lead session lowered in
`7f0af690d7`; 3 passed), and one skill-forge test was red before the landing.

Stays open: three deferral entries in this plan, all low (the v6 ledger fallback, `TicketRow` without `notes`, the
strip in `is_needs_line`); the MARSHL-CAP-308 sentence (the lead session's spec-text pass); the two queued Stories
(marshal and core). No operator-run proof is owed.

## Spec Change Log

- 2026-12-12: written on branch `v7-w2-marshal-o` from the Story's text in the archived `epics.md`, released by
  ruling (cb), built with Story 139.22 in one session under ruling (ce). `draft`, then `ready-for-dev`, then
  `in-progress` as the tests were written red; `in-review` once the bar held on `e85b80cbcd`.
- 2026-12-12: `done`, closed by the lead session after one separate review that passed it with no send-back
  (`review_loop_iteration` is 1). The Result's last part holds the review, the lead session's decisions and what
  stays open; one deferral is added and two gain the close's note, and the first one's line is corrected.

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-258` (FR-258). Restored: `MARSHL-REQ-258` from `archive-v6/epics.md` line 12871 (Story 139.5's `**FR/AD:**` line: `FR-258`).
