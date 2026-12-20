---
title: '83.13: A memlog question closes only on a decision that names it'
type: fix
ticket: 13
created: '2026-12-16'
status: done
story: 83-13-a-memlog-question-closes-only-on-a-decision-that-names-it
spec: spec-pyforge-doctor
difficulty: 'medium'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/status_body_consistency.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_open_questions.py", "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_status_body_open_questions.py", "src/shared/packages/pyforge-doctor/tests/fixtures/status_body/"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md
  - docs/dreams/pyforge-doctor.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py
warnings:
  - >-
    Built on doctor's lane `v7-w2-doctor-i`, cut from the wave tip `9c5ec7258a`. Doctor's lane `v7-w2-doctor-h`
    builds Stories 83.8 and 83.11 at the same time; neither touches `sources/status_body_consistency.py`.
deferred:
  - summary: >-
      124 of the 125 `(question)` and `(open)` entries in the nine initiative memlogs have no decision that names them,
      so each of the nine initiatives now carries one `status-body-open-questions` WARN (none of the nine tickets
      declares `open_questions`). Each question is closed by a decision that names it, or declared in its ticket's
      `open_questions`, through `bmad-agent-po` (ruling (n)), by the station that owns the Spec; the Story closes none.
    evidence: >-
      `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/status_body_consistency.py` as built here, run on
      the real tree: atlas 6, doctor 8 entries (14 questions counting items), guild 13, herald 11, marshal 33, mason
      17 (19), scribe 11 (12), steward 22, warden 3. The lines are listed under Result; the opening words that name
      each one are in the lane's scratch folder, `t83-13/reopened.md`. The check exits 0 (a WARN moves no exit code).
    location: _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md:59
    severity: low
  - summary: >-
      The how-to page for the detectors does not tell an operator how a decision closes a memlog question: by quoting
      the question's opening words (its first six, lengthened while another question opens with them), and item by
      item for a numbered entry.
    evidence: >-
      `docs/how-to/run-and-understand-detectors.md` is on Story 83.12's Surface and says nothing of the rule;
      without it a decision written as before (`KEEP guild`) leaves its question open and the WARN stands.
    location: docs/how-to/run-and-understand-detectors.md:1
    severity: low
  - summary: >-
      A decision that quotes the opening of an entry which itself starts with an item marker can close that item: the
      marker is searched outside the quoted name, and an entry that starts with its own marker has none outside it
    evidence: >-
      2026-12-12, the narrow re-review of the three fixes of Story 83.13. `_outside_name` in
      `status_body_consistency.py` (line 501) strips the quoted name before the marker is searched; the re-review
      found no such entry among the 133 unclosed questions of the nine real memlogs (0 of 133). The builder of the fixes
      named the same case as unhandled. No owner is named.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/status_body_consistency.py:501
    severity: low
---

<intent-contract>

## Intent

**Problem:** `status-body-open-questions` keeps the last `(question)` or `(open)` entry of a memlog and clears it on
any later `(decision)` entry. An unrelated decision therefore silences every question before it, and one entry is
all the finding can name. After the fold one initiative memlog holds the entries of every Spec the initiative took
(five on steward's, four on the guild's), so the rule reports almost nothing there.

**Approach:** judge each entry on its own. A `(question)` or `(open)` entry is closed by a later `(decision)` entry
that names it; the source reports every entry left, each with its line.

### Readings this Story makes (the rule is this plan's reading of the defect, not a ruling)

- **An entry.** A line that starts `- (<tag>` and the lines that follow it up to the next entry, a blank line, a
  heading or a fence. The reader joins them, so an entry that wraps still reads as one text.
- **A name.** The entry's opening words: the first six words after its tag (`(question by claude)` is one tag),
  lower-cased, each stripped of the punctuation on its ends; the name is lengthened by one word at a time while
  another `(question)` or `(open)` entry of the same memlog opens with the same words. Six is the shortest that
  leaves no two entries of a memlog sharing a name but one set: of the 125 `(question)` and `(open)` entries in the
  nine memlogs, four entries share a four-word opening in two pairs, five words leave eight entries sharing, and at
  six words only the six `Open question 2026-12-06 (the move to BMAD v7; ...` entries of marshal's memlog share one
  (they share twelve), which the lengthening tells apart. An entry shorter than its name is its whole text.
- **Closing.** A later entry tagged `(decision` names an entry when its words hold the entry's name in order.
  Nothing else closes one: a `(correction)`, a `(change)` or an `(event)` does not.
- **Items.** An entry that numbers its items (`(1) ... (2) ...`, or `(a) ... (b) ...`, from the first marker in
  sequence, two items or more) is closed item by item: a decision closes item `k` when it names the entry and holds
  the marker `(k)`. A decision that names a numbered entry and no item closes none of it. The doctor memlog already
  writes its decisions in this form (`closes question (1) ... of the question entry that opens 'Epic 83 (2026-12-06),
  each the operator's'`).
- **What is reported.** One finding per initiative ticket, as before, its check code unchanged and its status WARN.
  It stays when the ticket's `open_questions` lists fewer questions than the memlog leaves open (an unnumbered entry
  counts one, a numbered entry one for each item left); evidence lists every one with its line, its text and, for a
  numbered entry, its item.
- **Where the memlog is.** Through `store.initiative_memlog`, not beside the ticket by a literal name. This Story
  does not extend the adapter.

## Boundaries & Constraints

**Always:** show each new or restated test red first; read every verdict from its exit code; keep the finding a WARN
and its check code; list, for each of the nine initiatives, every question the new rule re-opens.

**Never:** edit a `.memlog.md`, a `SPEC.md`, an initiative ticket, a ledger, a Dream or a `tickets.toml`; close a
question in this Story (the station that owns the Spec does, through `bmad-agent-po`, ruling (n)); add a source that
reaches around the store adapter.

## Acceptance Criteria

The Story's Given / When / Then / And, as `archive-v6/epics.md` § Story 83.13 holds them.

## Binding

- Capability: spec-pyforge-doctor DOCTOR-CAP-73 (amended 2026-12-06 and 2026-12-07); no AD moves.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', as the converted tree's build rules read it.

## Verification

**Commands:** the Story's unit tests; the check on the real tree; doctor's two halves, `tests/scripts` in
`pyforge-ci` and the two cross-station ratchets compared by failing test id with the start commit (`9c5ec7258a`);
`lint-types`; the planning-store guard; the retired-path guard.

## Result

**Built** (commits on `v7-w2-doctor-i`; the plan's own commits are `bcb4867f0e` and `eecb4b20f0`):

- `23daf7a44a`: `sources/status_body_consistency.py` reads each entry of a memlog (`_memlog_entries`), names it
  (`_question_name`), reads its items (`_numbered_items`) and `unclosed_memlog_questions` replaces
  `last_unclosed_memlog_question` (a public name of the module, used nowhere else in the tree);
  `gather_open_questions_reconcile` reaches each memlog through `store.initiative_memlog` and reports one finding per
  initiative with every unclosed entry in its evidence (`unclosed`, `unclosed_count`; the older keys stay, `memlog_line`
  naming the first). The check code and the WARN do not change. The adapter is not extended. The three unit tests of the
  old function are restated to the new one, and the fixture `spec-charter-closed/.memlog.md` now closes its question the
  way the rule asks (its old decision, `KEEP guild`, named nothing).
- `82eb6ac866`: the live test `test_gather_live_charter_case` asserted over a path that ended `spec-pyforge-charter/SPEC.md`
  (no finding can carry it since the fold) and so held nothing; it now holds, over the nine real memlogs, that the finding
  is there exactly when a ticket lists fewer questions than its memlog leaves open and that it names every one.

**Each Then, with its test** (all in `tests/unit/test_sources_status_body_open_questions.py`; red log
`lane-doctor-i/t83-13/red.log`: 20 failed, 7 passed on the start commit's reader, the seven being the old tests of the
frontmatter count and the fixture runs the change leaves true):

- A question followed by an unrelated decision is still reported: `test_a_question_followed_by_an_unrelated_decision_is_still_reported`.
- The same question followed by a decision that quotes its opening words is not:
  `test_the_same_question_followed_by_a_decision_that_quotes_its_opening_words_is_not_reported` (a second question stays,
  so the old reader, which a decision clears whole, fails it).
- A question of six numbered items with decisions that name five of them reports the sixth:
  `test_a_question_of_six_numbered_items_with_five_named_reports_the_sixth`; also item by item
  (`test_every_item_left_is_reported_with_its_item`), lettered items, a decision that names the entry and no item, and one
  that holds a marker and names no entry.
- Two unclosed questions are two entries of the finding's evidence: `test_two_unclosed_questions_are_two_entries_of_the_findings_evidence`.
- A ticket whose `open_questions` lists as many questions as its memlog leaves open is silent:
  `test_a_ticket_that_lists_as_many_questions_as_its_memlog_leaves_open_is_silent` (and an item counts as one question).
- More, from the readings above: a decision before the question or tagged otherwise closes nothing; `(open)` counts;
  a name is lengthened; a wrapped entry is one text; a short entry is named by its whole text; case, edge punctuation and
  item markers do not break a quote.

**Mutants** (each planted in the new reader, 28 tests run; logs `t83-13/mutant1..4.log`): any later decision closes: 10
fail; last entry only: 8 fail; items ignored: 6 fail; name never lengthened: 1 fails.

**The bar** (start commit `9c5ec7258a`; failing and erroring test ids by junit; logs in `lane-doctor-i/start` and
`final-83-13b`, run on `b62b3ee5ca`, the last commit that changes more than this plan): doctor unit and meta 0 failing at start and at the end (3111 and 3129 passed); doctor live 101 and 101,
new 0, repaired 0 (13 failed, 88 errors, all of them public-contract reads of the contract's v6 place, Story 83.12's);
the five-second speed-budget test failed at the start and at the end (1 and 1) and passed in a run between them: it
times a run of `doctor check` and the lane shares its machine; `tests/scripts` in `pyforge-ci` 3 and 3;
`scripts-lib-test` 13 and 13; the docs generators 0 and 0; the aggregate scripts 0 and 0; core's ratchet 0 and 0; steward's
trigger-map test 7 and 7, with no failure line naming a file of this Story; the planning-store guard 0 and 0.
`lint-types` exit 0; `ad_citation_check.py` exit 0; `v6_planning_path_check.py` exit 0. The check on the real tree
(`pixi run -e pyforge-guild status-body-consistency-check`) exits 0 and prints nine `status-body-open-questions` WARNs,
one for each initiative; the start commit's reader printed none.

**Every question the new rule re-opens, by initiative** (memlog lines; `[n]` an item of a numbered entry). Each is left to
the station that owns the Spec (a `deferred:` entry above); this Story closes none:

  - atlas: 6 question entries, 6 left open (6 questions counting items); memlog lines 693, 695, 786, 843, 844, 1114.
  - doctor: 9 question entries, 8 left open (14 questions counting items); memlog lines 37, 38, 749, 775[1,2,3], 915, 1066[1,2], 1077[1,2], 1346[a,b,c].
  - guild: 13 question entries, 13 left open (13 questions counting items); memlog lines 10, 11, 13, 82, 83, 84, 85, 86, 87, 88, 175, 176, 177.
  - herald: 11 question entries, 11 left open (11 questions counting items); memlog lines 46, 47, 48, 49, 62, 258, 453, 584, 898, 899, 900.
  - marshal: 33 question entries, 33 left open (33 questions counting items); memlog lines 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 171, 172, 173, 184, 2011, 2198, 2651, 2652, 2653, 2654, 2655, 2656, 2657, 2682, 3579, 3580, 3581.
  - mason: 17 question entries, 17 left open (19 questions counting items); memlog lines 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 105, 106, 107, 922[a,b,c].
  - scribe: 11 question entries, 11 left open (12 questions counting items); memlog lines 38, 39, 40, 139, 468, 469, 470, 471, 472, 473, 495[1,2].
  - steward: 22 question entries, 22 left open (22 questions counting items); memlog lines 587, 601, 676, 880, 1042, 1434, 1435, 1453, 1564, 1565, 1566, 1567, 1568, 1609, 1613, 1704, 1705, 1706, 1707, 1708, 2501, 2557.
  - warden: 3 question entries, 3 left open (3 questions counting items); memlog lines 96, 97, 98.

**Decisions for the lead**

1. The rule's readings (six words, lengthening, items by `(k)`, decision-only, a decision naming a numbered entry and no
   item closes none) are this plan's, as the Story says. Recommendation: keep them; they hold the one real memlog
   (doctor's) that already writes its decisions in this form.
2. The finding now WARNs on all nine initiatives. Recommendation: accept the nine WARNs until each station records its
   closures; no exit code moves.
3. DOCTOR-CAP-73's text after this Story: see the texts below.

**Texts for the lead** (`_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md`,
the line of DOCTOR-CAP-73):

- Current: "A question is closed only by a later `(decision)` entry that names it, by quoting the question entry's opening
  words, and every unclosed entry is reported, not the last alone. The reader as shipped lets any later `(decision)`
  entry close every earlier question, so the warning on marshal's Spec went silent on 2026-12-07 with five questions
  open, and a memlog that holds several Specs' entries would report almost none (unbuilt; Story 83.13)."
- Proposed: "A question is closed only by a later `(decision)` entry that names it, by quoting the question entry's opening
  words (its first six, lengthened while another question of the memlog opens with them), and an entry that numbers its
  items is closed item by item, by a decision that names the entry and the item; every unclosed entry or item is
  reported with its line, not the last alone (built 2026-12-16; Story 83.13). The reader as shipped let any later
  `(decision)` entry close every earlier question, so the warning on marshal's Spec went silent on 2026-12-07 with five
  questions open, and a memlog that holds several Specs' entries would have reported almost none."
- Surface reconcile line for `spec-pyforge-doctor`, paths that moved:
  `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/status_body_consistency.py`,
  `src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_open_questions.py`,
  `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_status_body_open_questions.py`,
  `src/shared/packages/pyforge-doctor/tests/fixtures/status_body/spec-charter-closed/.memlog.md`.
- Contract: no row moves (the check codes and the function the contract names are unchanged).

**Not verified:** a depth-2 clone run (no test of this Story reads git history); the review is a separate session's.

## Review fixes

The review (2026-12-16) passed the Story with three findings, fixed in doctor's lane `v7-w2-doctor-j`:

- **The six-word name was unpinned** (`sources/status_body_consistency.py`, `_NAME_WORDS`; changing it to 3 left every test
  green). `test_a_name_is_the_first_six_words_of_a_long_question` quotes one to twelve opening words of a twelve-word
  question: five or fewer close nothing, six or more close it. Run with `_NAME_WORDS` set to 3, 4, 5 and 7 it fails 3, 2, 1
  and 1 of its twelve cases; at 6 it passes.
- **A marker in the quoted opening closed its own item.** A decision that quoted the opening of an entry whose
  opening held the marker (1), and closed item (2), also closed item (1), because the item marker was searched in the whole decision. The marker is now
  searched only outside the stretch that quotes the entry's name (`_outside_name`). `test_a_marker_inside_the_quoted_opening_does_not_close_that_item`
  was red on the reader before the fix (no finding at all) and holds item (1) unclosed after it; a decision that names both
  items, or quotes the opening and then answers item (1), still closes what it names.
- **The live test judged wiring, not the verdict.** It compared the finding with the function it was built from, so a reader
  that kept only the last entry passed. `test_gather_live_charter_case` now also reads each real memlog by the entry's
  tag alone: every entry the finding names is a question line of the memlog, its text is that line, every question line
  no decision follows is named, and some initiative leaves two or more. A reader that keeps the last entry only passes the
  old test and fails the new one on the last assertion. The floor of two holds while any initiative leaves two questions;
  the Story that closes the last of them drops it.

The nine real memlogs leave the same questions as before the fixes: atlas 6, doctor 14 (8 entries), guild 13, herald 11,
marshal 33, mason 19 (17), scribe 12 (11), steward 22, warden 3. The red and green logs are in the lane's scratch folder,
`lane-doctor-j/red/`.

### Reviews and `done`, 2026-12-12 (the lead session)

Two review rounds, both by one reviewer (`a8cf20cd3387cb665`), and no send-back. The first, on lane `v7-w2-doctor-i`
(`9c5ec7258a..d1ddce213f`, this Story and Story 83.14 together), passed the Story with three deferrals (one medium); the fix
session (`ab42e0a52cbcb0b75`, lane `v7-w2-doctor-j`, `6a5100fda4..30a9eb696d`, four commits) fixed all three; the narrow
re-review of the fixes passed them with one low deferral. So `review_loop_iteration` is 2.

Measures, as the reviewer took them. First round: on the real tree the check prints nine WARNs, the unclosed questions being atlas
6, doctor 14, guild 13, herald 11, marshal 33, mason 19, scribe 12, steward 22 and warden 3 (133 in all); `status-body-consistency`
exits 0; doctor's six-item entry at memlog line 1311 is closed item by item; the only callers of the removed function were its
module and tests. Of 12 mutants 11 were killed, and the one survivor (the name cut to 3 words) is the first deferral. The new tests
are red on the start reader (21 of 28). Suites on `d1ddce213f`: doctor package and meta 3,144 passed; the live half's 13 failures and
88 errors are the start's set, with none new; the catalog test 14 passed; the core ratchet 18; the steward ratchet 7 = 7. Re-review:
the 3-word mutant now dies; the marker case leaves item (1) open; a reader that keeps only the last entry fails the live test's
floor; each new test dies to one mutant; the real tree gives the same 133 (line, item) pairs at both commits; doctor package and
meta 3,173 passed; live half 91 failing ids, the same ids. The review notes that `fleet_picture.py` (line 1421) turns each WARN into
an ATTENTION line, so `fleet-picture` carries nine more lines.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The rule's readings are kept (the first six words, lengthened while another question opens with them; items closed one by
   one; a decision closes, never a later entry of another kind), and the nine WARNs are accepted until each station records its
   closures through `bmad-agent-po`; no exit code moves.
2. The three review deferrals were fixed now (the six-word name pinned, the marker searched outside the quoted name, the live test
   judging the verdict from the memlog text), not entered; the re-review's one deferral is the entry added above.
3. DOCTOR-CAP-73 takes the builder's amended text, by the decision line of this close on the doctor memlog, which quotes the
   current and the proposed sentence; the tag's date reads 2026-12-12 as every built tag of the ticket reads, in place of the
   builder's 2026-12-16 (the date of the build). The Story moves no contract row.

Landed on the wave's branch by cherry-pick: lane `v7-w2-doctor-i`, this Story's commits `3674e4820b` (the plan, ready for dev) to
`86c9dc9302` (the final bar's commit named), eight picks; then lane `v7-w2-doctor-j`, 4 picks, `2266351e9e` to `5818668ecf`.

Stays open: three deferral entries (all low): the nine initiatives' closures of the 124 questions the rule re-opens (the stations',
through `bmad-agent-po`), the detectors page's lines on how a decision closes a question (Story 83.12's), and the re-review's
marker case. No operator-run proof is owed.

## Spec Change Log

- 2026-12-16: written at ready-for-dev by the build session.
- 2026-12-16: moved to in-progress by the build session.
- 2026-12-16: built and moved to in-review by the build session; the readings are recorded under Intent and the closing of the
  re-opened questions is left to each station (a `deferred:` entry).
- 2026-12-16: three review findings fixed in lane `v7-w2-doctor-j` (see Review fixes); the plan stays in-review for the re-review.
- 2026-12-12: `done`, closed by the lead session after two review rounds (a pass with three deferrals, and the narrow re-review
  of their fixes, which passed with one low deferral; `review_loop_iteration` is 2). One entry is added, and the Result's last
  part holds the reviews, the lead session's decisions and what stays open.

</intent-contract>
