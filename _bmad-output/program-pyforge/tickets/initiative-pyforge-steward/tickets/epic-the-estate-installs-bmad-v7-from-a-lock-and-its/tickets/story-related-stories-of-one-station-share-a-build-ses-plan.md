---
title: "164.15: Related Stories of one station share a build session and a review, and the page says so"
type: chore
ticket: 15
created: '2026-12-12'
status: done
story: 164-15-related-stories-of-one-station-share-a-build-session-and-a-review-and-the-page-says-so
spec: spec-pyforge-steward
difficulty: 'low'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md", "tests/scripts/test_bmad_v7_execution_branch_page.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md
  - AGENTS.md
warnings: []
deferred:
  - summary: >-
      The page test's guard against the one-Story clause holds three literal sentences gone. A sentence that gives
      every Story its own worktree and its own session in other words passes.
    evidence: |-
      2026-12-12. Found by the one full review of Story 164.15 (operator ruling (bx)), on the lane at `5d3e3a1544`.
      `test_the_page_no_longer_gives_every_story_its_own_worktree` searches the page for three patterns, the
      sentences Story 164.14 wrote. The review appended three paraphrases to a copy of the page ("Every Story of the
      wave has its own worktree and its own session.", "Every Story is built in its own worktree by one session.",
      "Each Story is built in its own worktree, by its own session."): `missing_parts` stayed empty and none of the
      three patterns hit. It is the class of gap `DW-steward-164-14-4` records for Story 164.14's test. Closes when
      the test fails on a sentence that holds "own worktree" or one session to every Story of a wave in any wording,
      shown red first, or when the page's statements are held by a form that a paraphrase cannot pass.
    location: tests/scripts/test_bmad_v7_execution_branch_page.py:590
    severity: low
  - summary: >-
      The page still says "a Story's branch" where a group of one station's related Stories has one branch for
      several Stories: in step 2 of "Build one Story" and twice in the freeze section; step 2's command also names
      `<story-slug>`.
    evidence: |-
      2026-12-12. Found by the one full review of Story 164.15, on the lane at `5d3e3a1544`, and read again by the
      lead session at `da9063172c`. `docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md:45` and `:88` say
      "A Story's branch never merges `main`", `:116` says "or of a Story's branch", and `:42` reads
      `workspace start <story-slug>`. The sentences are true of a group's branch too and contradict nothing in Story
      164.15's When, which is why the build session kept them and the review deferred them. Closes when the page
      says "a Story's or a group's branch", or names the lane, in each of the four places, and its test holds the
      wording.
    location: docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md:45
    severity: low
  - summary: >-
      The page's line for ruling (m) now carries the group clause, which is ruling (ce)'s, so the line says more than
      (m) ruled.
    evidence: |-
      2026-12-12. Found by the one full review of Story 164.15, on the lane at `5d3e3a1544`.
      `docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md:122` reads, under (m)'s label, "a Story built
      alone has its own worktree and one session, and a group of one station's related Stories has one worktree and
      one build session". The build session changed the line so that the page does not contradict itself, and it
      quotes no ruling text. CAP-199 in steward's `SPEC.md` still gives (m) as each Story in its own worktree, built
      by one session, and gives the group to (ce). Closes when the (m) line says what (m) ruled, with a pointer to
      (ce) for the group, and the (ce) line alone carries the group clause.
    location: docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md:122
    severity: low
---

<intent-contract>

## Intent

**Problem:** Story 164.14's page says each Story of a wave is built in its own worktree, cut from the wave's branch, by one session, and reviewed by a separate session. On 2026-12-12 the operator ruled that related Stories of one station may share a build session and a review session ((ce): 'Group by station (Recommended)'), which changes that one clause of (bz) and no other ruling. The page still states the one-Story clause as true of every Story, and nothing in its test holds the group.

**Approach:** the page's section "A wave of Stories" gains the group: what it is, what it shares, that the session which builds it never reviews it, what each Story of it keeps, the Story of a group that leaves the wave, and that a Story may still be built alone. Two steps of "Build one Story" are amended: the worktree step holds "own worktree" and "by one session" to a Story built alone, and holds the group to one worktree and one build session; the review step adds that a group's review is one full review and one re-review under (bx). The rulings section adds (ce) by its picked label. The page's test is extended first: `REQUIRED_PARTS` gains the new parts and restates the two parts that held "own worktree" and "by one session", `RULING_LABELS` gains (ce), and one test holds that the page no longer states every Story in its own worktree by one session. Each new part is red on the page as Story 164.14 left it.

Ledger key: `164-15-related-stories-of-one-station-share-a-build-session-and-a-review-and-the-page-says-so`.

### Readings this Story makes

- **Which sentences the group amends.** Three sentences of the page say or imply that every Story has its own worktree and its own session: the first paragraph of "A wave of Stories", step 2 of "Build one Story", and the (m) line of "The rulings behind this page" ("each in its own worktree, by one session"). All three are amended, so the page does not state the one-Story clause beside the group, and the test holds that the three old sentences are gone. The (m) line is the plan's description of ruling (m), not the operator's words, so amending it quotes nothing.
- **Where the group sits.** The group is one paragraph of "A wave of Stories", beside the wave it belongs to, so `SECTIONS` does not change. "Build one Story" says how the group is built and reviewed in the steps it already has.
- **What stays as it is.** "Who writes `done`" already says the lead session writes `done` for a Story after that Story's separate review passes, so it already says each Story of a group has its own `done`; it is not amended. Nor is the freeze section, whose "a Story's branch" reads, for a group, as the branch of the group's worktree.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-199 (the cutover has an order; its procedure page), as amended 2026-12-12 for operator ruling (ce). The clause on the group is STEWRD-CAP-199's amended text; this Story builds the page that states it. No capability is minted or amended here and no AD moves.

## Boundaries & Constraints

**Always:**
- Write the test first and show each new part red on the page as Story 164.14 left it.
- Keep every part Story 164.14's test held true, each in its own section; the two parts on "own worktree" and "by one session" hold a Story built alone or a group.
- Quote no ruling's text as the operator's words beyond the picked labels and (by)'s own words.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never change a script, a hook, a check, a roster row or a flag.
- Never edit a `SPEC.md`, a memlog, a ledger, `epics.md`, a Dream, `docs/map.yaml`, `docs/MAP.md` or the spec-surface baseline: the lead session reconciles them.
- Never flip a `blocked` key; never write `done`.

## Acceptance Criteria

**Given** Story 164.14's page states that each Story of a wave is built in its own worktree, cut from the wave's branch, by one session, and reviewed by a separate session; on 2026-12-12 the operator ruled that related Stories of one station may share a build session and a review session ((ce): 'Group by station (Recommended)'), which changes that one clause of (bz) and no other ruling
**When** the page states that a group is one station's related Stories of a wave; that a group is built in sequence in one worktree, cut from the wave's branch, by one build session, and reviewed by one separate session; that the session which builds a group never reviews it; that a group's review is one full review and one re-review under (bx); that each Story of a group keeps its own story spec, its own commits, its own evidence and its own `done`; that a Story of a group whose review has not passed leaves the wave while the group's other Stories join it; and that a Story may still be built alone, in its own worktree by one session
**Then** the page's test fails when the page leaves out the group, what a group shares (the worktree, the build session and the review session), that the session which builds a group never reviews it, what each Story of a group keeps, the Story of a group that leaves the wave, or ruling (ce) by its picked label; each new part is shown red on the page as Story 164.14 left it and green on the amended page; and every part Story 164.14's test held still holds, the two parts that held "own worktree" and "by one session" holding them to a Story built alone or to a group
**And** the page quotes no ruling's text as the operator's words beyond the picked labels and (by)'s own words; no script, hook or check changes here; by ruling (p) the Story is done when both halves of steward's suite pass in `pyforge-steward` and the page's test passes, and it leaves no other lane red

- **AC1 — The page's test passes on the amended page.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_bmad_v7_execution_branch_page.py -q
  ```

- **AC2 — Each new part is red on the page as Story 164.14 left it.** Expected: the extended test, run against `git show 77ed14bd36:docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md`, fails for each new part. The evidence names the failing part for each.
- **AC3 — Steward's suite passes.** Expected: each exits 0.

  ```bash
  pixi run --frozen -e pyforge-steward pyforge-steward-test
  pixi run --frozen -e pyforge-steward pyforge-steward-live-test
  ```

</intent-contract>

## Result

Built 2026-12-12 on the branch `v7-w2-s164-15`, cut from wave 2's branch at `77ed14bd36`, by one build session; the separate review session is still to run. The status is `in-review`.

- **Red first.** The page's test was extended before the page: `REQUIRED_PARTS` gained seven parts (a group is one station's related Stories of a wave, what a group shares, the session that builds a group never reviews it, what each Story of a group keeps, the Story of a group that leaves the wave, a Story may still be built alone, a group's review is one full review and one re-review), the two parts that held "own worktree" and "by one session" were restated to hold them to a Story built alone or to a group, `RULING_LABELS` gained (ce), and one test (`test_the_page_no_longer_gives_every_story_its_own_worktree`) holds that three old sentences are gone. Run on the page as Story 164.14 left it, the extended test exited 1 with 12 failed and 64 passed; a one-off read of `missing_parts` on that page named exactly the seven new parts, the two restated parts and the rulings entry red, and no earlier part red. The start tree's own run of the test read 68 passed.
- **Green.** On the amended page the same test passes: 76 passed, exit 0 (68 and eight more: seven parts' own "moved out of its section" tests and the one test on the old sentences).
- **Each statement is load-bearing.** Each of the ten new statements removed from a copy of the amended page, one at a time, turned red the part that names it and no other. Each of the 144 patterns of `REQUIRED_PARTS`, removed from its own section one at a time, turned its part red; none survived. The three old sentences planted one at a time on a copy of the amended page each failed the new test, and `ruling_quotes` named a planted `'Group builds only (Recommended)'`.
- **Readings kept.** The page's freeze section and "Who writes `done`" are not amended: the lead session already writes `done` for a Story after that Story's separate review passes, so each Story of a group has its own `done`, and the freeze section's "a Story's branch" reads, for a group, as the branch of the group's worktree. The page's `verified:` date moves to 2026-12-12, since the page was read against the tree that day.
- **Steward's suite.** On the commit the suites ran on (`9fe0365362`, the last commit before this paragraph), `pixi run --frozen -e pyforge-steward pyforge-steward-test` exited 0 (2736 passed and 4 skipped, then 33 passed) and `pyforge-steward-live-test` exited 0 (2137 passed and 4 skipped, then 74 passed), the same counts as the tree this Story started from. The eight skips are `test_cutover.py:293` (`bmad_loop` is not installed), `test_deferral_flatten.py:49` (the `bmad-creative-intelligence-suite` share is not installed), `test_deploy_nic_packs.py:543` and `:566` (a flag that is on, a kill switch that is off), `test_session.py:549` (the marshal CLI is not installed in this environment) and three at `test_lint_types_platform.py:59` (`ruff` is not on that environment's PATH; it runs in `steward-share-tree-test`, which exited 0). `skill-lock-check` and `lint-types` exited 0; ruff's format and check pass on the page's test.
- **Other lanes.** `docs-currency-check` exited 2 on 11 failures and 1 warning, the same findings as the tree this Story started from, none about this page (the page's `verified:` is 2026-12-12). `pyforge-doctor-scripts-test`, the lane that holds the page's test, exited 1 on one failure, `test_governance_currency_check.py::test_main_exits_zero_on_live_tree`, which is the `governance-currency` lane red by design (four documents, none of them this page); the page's test passed in it. `pr-preflight` and `detectors-ci` are the lead session's.
- **For the lead session to reconcile.** The page is on `spec-pyforge-doctor`'s surface (`scripts/.spec-surface-baseline.json`), so its change takes a `Surface reconcile` line on that Spec's memlog, a `git add` and a scoped stamp. The open rows `DW-steward-164-14` to `DW-steward-164-14-5` still describe the page and the test. Their `location:` lines were already off the line each row describes on the tree this Story started from (page:37 and test:506 were blank lines, test:337 a `]` line), and the edits of this Story moved the lines each row describes, so each row reads, as it stands and as it should read at `5d3e3a1544`: `DW-steward-164-14` (the paragraph holding "a Story's pull request merged into the branch") page:95, should be page:99; `DW-steward-164-14-2` (the "Before Story 164.3" bullet naming "the integration worktree's own isolated feed") page:52, should be page:56; `DW-steward-164-14-3` (step 2, "Cut its worktree"; its `git fetch origin <wave-branch>` line is page:41) page:37, should be page:38; `DW-steward-164-14-4` (`test_the_page_no_longer_states_a_pull_request_for_each_story`) test:506, should be test:579; `DW-steward-164-14-5` (`_PICKED_LABEL`, the first line of the quote guard; `def ruling_quotes` is test:414) test:337, should be test:410. Each line was read in the worktree at `5d3e3a1544` and each row's text was read in the deferred-work ledger. The Story's ledger row and its `**Status:**` line in `epics.md` move on the lead session's `done`, after the separate review passes.
- **Sent back once, 2026-12-12.** The one full review (operator ruling (bx)) sent the Story back for one sentence of the bullet above: it gave the rows' lines as "37, 52 and 95 are now 39, 54 and 97, and 337 and 506 are now 401 and 570", and those numbers named two blank lines, two lines of other text and a `]` line. The sentence is corrected above; nothing else of this spec, the page or the test changes. A change to this spec alone runs no suite, and none was run for it.
- **Reviews and `done`, 2026-12-12 (the lead session).** One full review and one re-review, both on Sonnet and in a
  session separate from the build session (operator rulings (bx) and (ce)). The full review, on `5d3e3a1544`, probed
  21 removals of a statement from a copy of the page, each red on the part that names it; ran the new test against
  the page as Story 164.14 left it (12 failed, 64 passed; ten parts named); compared the required parts at
  `77ed14bd36` and at the lane's head (three patterns replaced by longer ones that contain them, nothing loosened);
  and ran `pyforge-doctor-scripts-test` (exit 1: the one failure by design,
  `test_governance_currency_check.py::test_main_exits_zero_on_live_tree`; 2094 passed, 111 skipped),
  `pyforge-steward-test` (exit 0: 2736 passed, 4 skipped; 33 passed), `pyforge-steward-live-test` (exit 0: 2137
  passed, 4 skipped; 74 passed) and `lint-types` (exit 0). It sent the Story back for the one sentence the bullet
  above records and deferred three findings, which `deferred:` holds. The re-review, on `da9063172c`, read the
  corrected sentence against each line and each row and passed the Story; the page and the test are byte for byte
  what the full review ran. The lead session merged the lane into the wave's branch (`1dc6ed2e1f`), re-pointed the
  five rows of Story 164.14 to the lines the corrected sentence gives, and writes `done` here, in the wave's pull
  request, before it merges.

## Criteria from v6 epics.md (Story 164.15)

As the operator who ruled that related Stories of one station share one build session and one separate review session,
I want the execution branch's page to state the group, what it shares and what each of its Stories keeps,
So that every build session and every review session of the move follows the procedure the ruling of 2026-12-12 set.

**Type:** chore • **Effort:** S • **Deps:** S-164.14 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-199 (as amended 2026-12-12 for operator ruling (ce) of that day); FR-73; no AD moves
**Flag:** none (`type: chore`; the flag rule binds `type: feature` only)
**Surface:** `docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md`, `tests/scripts/test_bmad_v7_execution_branch_page.py`
**Given** Story 164.14's page states that each Story of a wave is built in its own worktree, cut from the wave's branch, by one session, and reviewed by a separate session; on 2026-12-12 the operator ruled that related Stories of one station may share a build session and a review session ((ce): 'Group by station (Recommended)'), which changes that one clause of (bz) and no other ruling
**When** the page states that a group is one station's related Stories of a wave; that a group is built in sequence in one worktree, cut from the wave's branch, by one build session, and reviewed by one separate session; that the session which builds a group never reviews it; that a group's review is one full review and one re-review under (bx); that each Story of a group keeps its own story spec, its own commits, its own evidence and its own `done`; that a Story of a group whose review has not passed leaves the wave while the group's other Stories join it; and that a Story may still be built alone, in its own worktree by one session
**Then** the page's test fails when the page leaves out the group, what a group shares (the worktree, the build session and the review session), that the session which builds a group never reviews it, what each Story of a group keeps, the Story of a group that leaves the wave, or ruling (ce) by its picked label; each new part is shown red on the page as Story 164.14 left it and green on the amended page; and every part Story 164.14's test held still holds, the two parts that held "own worktree" and "by one session" to every Story now holding them to a Story built alone or to a group
**And** the page quotes no ruling's text as the operator's words beyond the picked labels and (by)'s own words; no script, hook or check changes here; by ruling (p) the Story is done when both halves of steward's suite pass in `pyforge-steward` and the page's test passes, and it leaves no other lane red
**Status:** done (minted released on 2026-12-12 by the lead session under operator ruling (cd), 'Pre-approve, keep final gate (Recommended)')

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-72` (FR-73). Restored on the evidence of `archive-v6/epics.md` line 11932, the archived Story 164.15's `**FR/AD:**` field: spec-pyforge-steward CAP-199 (as amended 2026-12-12 for operator ruling (ce) of that day); FR-73; no AD moves
