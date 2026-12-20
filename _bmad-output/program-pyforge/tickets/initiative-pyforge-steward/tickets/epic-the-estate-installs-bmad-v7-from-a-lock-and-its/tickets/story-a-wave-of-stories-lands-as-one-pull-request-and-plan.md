---
title: "164.14: A wave of Stories lands as one pull request, and the page says who merges it"
type: chore
ticket: 14
created: '2026-12-11'
status: done
story: 164-14-a-wave-of-stories-lands-as-one-pull-request-and-the-page-says-who-merges-it
spec: spec-pyforge-steward
difficulty: 'low'
review_loop_iteration: 1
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
      The page's freeze paragraph still speaks of "a Story's pull request merged into the branch" and "a Story's
      merge into the branch", while the page now says no Story of a wave opens a pull request of its own.
    evidence: |-
      2026-12-11. Found by the review of Story 164.14 (one full review, operator ruling (bx)). The two phrases
      describe the freeze check's exit-2 reasons, and the check did not change, so the text is stale and not false.
      Closes when the paragraph says "a wave's pull request" and "a wave's merge into the branch".
    location: docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md:99
    severity: medium
  - summary: >-
      "Who writes `done`" still names "the integration worktree's own isolated feed", while `done` is now written
      in the wave's pull request, so the commit belongs on the wave's branch and the page does not name that worktree.
    evidence: |-
      2026-12-11. Found by the review of Story 164.14. The page uses "the integration worktree" for the execution
      branch's worktree in the freeze section, so a literal reading commits `done` on the execution branch. Story
      164.14's When says only "the worktree's own feed". Closes when the page names the worktree that holds the
      wave's branch as the one whose feed writes `done`.
    location: docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md:56
    severity: medium
  - summary: >-
      The page leaves three wave mechanics unstated: who cuts and pushes the wave's branch, how a passed Story's
      lane joins the wave's branch, and who merges the pull request that syncs `main` into the execution branch.
    evidence: |-
      2026-12-11. Found by the review of Story 164.14. The worktree step runs `git fetch origin <wave-branch>`, which
      needs the wave's branch on origin; step 5 says a passed Story "joins the wave's branch" without a route; the
      freeze section says the sync pull request merges "as every change does", and ruling (cc) names wave pull
      requests only. Closes when the page states each of the three.
    location: docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md:38
    severity: low
  - summary: >-
      Three changes of meaning on the page leave its test green: the Stories after the cutover "are released too",
      "each Story opens a pull request of its own", and a capture exception added to ruling (cc)'s paragraph.
    evidence: |-
      2026-12-11. Found by the review of Story 164.14, on scratch copies of the page. The test asserts `Story 74\.6`
      and "the 20 Stories that follow the cutover" without "stay `blocked`"; the test that the page no longer states
      a pull request for each Story checks the two old sentences only. Closes when the test holds patterns such as
      "stay `blocked`" and "No Story of the wave opens a pull request of its own", each shown red first.
    location: tests/scripts/test_bmad_v7_execution_branch_page.py:579
    severity: low
  - summary: >-
      The test's guard on text quoted as the operator's words catches only single-quoted spans that end in
      "(Recommended)" and straight double quotes, so a quoted option text or a curly-quoted phrase passes.
    evidence: |-
      2026-12-11. Found by the review of Story 164.14. Planted 'One PR per wave of several Stories', 'Claude merges
      waves' and a curly-quoted “Claude merges waves” on a scratch copy each returned no finding. Closes when the
      guard also names a quoted span that is not a listed label, in single, double and curly quotes, shown red first.
    location: tests/scripts/test_bmad_v7_execution_branch_page.py:410
    severity: low
---

<intent-contract>

## Intent

**Problem:** Story 164.8's page says each Story of the move opens one pull request into the execution branch, that the pull request merges on the operator's release of that Story, and that the lead session writes `done` only after that merge. On 2026-12-11 the operator ruled otherwise: Stories land in waves (bz), the Stories before the cutover are released (ca and cb), the lead session merges a wave into the execution branch (cc) and decides under a standing word that keeps the execution pull request the operator's (cd), and the move's target is bmad-method 7.2.1 (by). The page still states the earlier procedure, and nothing in its test holds the new one.

**Approach:** the page gains two sections, "A wave of Stories" and "Who merges a wave", and three of its sections are amended: "The branch" names the target, "Build one Story" names the releases of 2026-12-11 and cuts each Story's worktree from the wave's branch, and "Who writes `done`" writes `done` in the wave's pull request before it merges, and no longer after a per-Story merge. The rulings section adds (by), (bz), (ca), (cb), (cc) and (cd). The page's test is extended first, with one entry for each part the Story lists, so each is red on the page as Story 164.8 left it.

Ledger key: `164-14-a-wave-of-stories-lands-as-one-pull-request-and-the-page-says-who-merges-it`.

### Readings this Story makes

- **What "that word" is.** The Story's When says the lead session "merges no pull request into `main` on that word". The word is ruling (cc)'s: the Dream entry of 2026-12-11 says (cc) is "a standing word for the execution branch alone: nothing merges into `main` on it". Ruling (cd) is a second, wider standing word, and it does reach one pull request into `main`: a team-memory capture whose checks are green. The page keeps the two apart, so neither sentence contradicts the other.
- **Which rulings the page quotes.** The page quotes the picked labels of (bz), (ca), (cb), (cc) and (cd), and the operator's own words of (by), and no other text of a ruling as the operator's. The test holds this: every single-quoted label ending `(Recommended)` on the page is one the test lists, and the only double-quoted text on the page is (by)'s words.
- **Ruling (av).** The sentence on the 74 Stories cites ruling (av) of 2026-12-07 by its letter, as the lead session's brief words it, without adding (av) to the page's list of rulings.
- **Where the sections go.** "A wave of Stories" sits after "The branch" and "Who merges a wave" after "Who writes `done`", so the page reads in the order a wave runs: the branch, the wave, one Story, its `done`, the merge. `SECTIONS` in the test gains both.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-199 (the cutover has an order; its procedure page), as amended 2026-12-11 for operator rulings (bz) and (cc). The wave, who writes `done` in it and who merges it are STEWRD-CAP-199's amended text; this Story builds the page that states them.
- Works with STEWRD-CAP-191, STEWRD-CAP-193 and STEWRD-CAP-195, whose text names the 7.2.1 target; no capability is minted or amended here and no AD moves.

## Boundaries & Constraints

**Always:**
- Write the test first and show each new part red on the page as Story 164.8 left it.
- Keep every part of Story 164.8's test true, each in its own section.
- Quote no ruling's text as the operator's words beyond the picked labels and (by)'s own words.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never change a script, a hook, a check, a roster row or a flag.
- Never edit a `SPEC.md`, a memlog, a ledger, `epics.md`, a Dream, `docs/map.yaml`, `docs/MAP.md` or the spec-surface baseline: the lead session reconciles them.
- Never flip a `blocked` key; the page says an agent never does.

## Acceptance Criteria

**Given** Story 164.8's page states one pull request for each Story, merged on the operator's release of that Story, and `done` written after that merge; and on 2026-12-11 the operator ruled that Stories land in waves ((bz): 'Wave PRs (Recommended)'), released the Stories before the cutover ((ca): 'Release all three (Recommended)' and (cb): 'Release all 75 (Recommended)'), ruled that the lead session merges a wave into the execution branch ((cc): 'Claude merges waves (Recommended)'), gave the lead session a standing word that keeps the execution pull request the operator's ((cd): 'Pre-approve, keep final gate (Recommended)'), and moved the target to bmad-method 7.2.1 ((by), the operator's own words: "bmad-method 7.2.1 is available now - we should just upgrade to that")
**When** the page states that a wave is one branch cut from the execution branch; that each Story of a wave is built in its own worktree cut from the wave's branch, by one session, and reviewed by a separate session under (bx); that the wave's one pull request carries the releases, the builds and `done` for each Story whose review passed, which the lead session writes through the worktree's own feed before the pull request merges; that a Story whose review has not passed leaves the wave and joins a later one; that the lead session merges a wave's pull request into the execution branch with `gh pr merge --merge` once every Story's separate review passed, its station suites are green and CI has completed, and merges no pull request into `main` on that word; what (cd) reaches and what it does not; and that the move's target is 7.2.1
**Then** the page's test fails when the page leaves out the wave's branch, the worktree cut from the wave's branch, what the wave's pull request carries, who writes `done` and when, the Story that leaves a wave, who merges a wave and on which three conditions, that nothing merges into `main` on the standing word, what the standing word does not reach, or one of rulings (by), (bz), (ca), (cb), (cc) and (cd), each by its picked label and (by) by the operator's words; each new part is shown red on the page as Story 164.8 left it and green on the amended page; and every part Story 164.8's test held still holds
**And** the page quotes no ruling's text as the operator's words beyond the picked labels and (by)'s own words; no script, hook or check changes here; by ruling (p) the Story is done when both halves of steward's suite pass in `pyforge-steward` and the page's test passes, and it leaves no other lane red

- **AC1 — The page's test passes on the amended page.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild pytest tests/scripts/test_bmad_v7_execution_branch_page.py -q
  ```

- **AC2 — Each new part is red on the page as Story 164.8 left it.** Expected: the extended test, run against `git show HEAD:docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md`, fails for each new part. The evidence names the failing part for each.
- **AC3 — Steward's suite passes.** Expected: each exits 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-test
  pixi run -e pyforge-steward pyforge-steward-live-test
  ```

</intent-contract>

## Result

Built 2026-12-11 on the branch `v7-w1-s164-14`, cut from wave 1's branch at `b3ac56c400`, by one build session; the separate review session is still to run. The status is `in-review`.

- **Red first.** The page's test was extended before the page: `SECTIONS` gained the two new sections, `REQUIRED_PARTS` gained twelve parts (the move's target, the wave's branch, the order a wave builds in, what the wave's pull request carries, the Story that leaves a wave, the releases of 2026-12-11, the worktree cut from the wave's branch, who writes `done` and when in a wave, who merges a wave and on which three conditions, that nothing merges into `main` on the standing word, what the standing word reaches, and what it does not reach), and the rulings entry gained (by), (bz), (ca), (cb), (cc) and (cd). Run on the page as Story 164.8 left it, `pytest tests/scripts/test_bmad_v7_execution_branch_page.py` exited 1 with 19 failed and 47 passed. A one-off read of `missing_parts` on that page named all twelve new parts and the extended rulings entry red, and no earlier part red; the page's sections did not match `SECTIONS`.
- **Reverted-page proof.** The 164.8 page was taken from `git show HEAD:docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md` into the scratch folder, and a copy of the extended test was pointed at it (the repository's page was not touched): 19 failed, 47 passed, exit 1. The failures are the parts and tests above plus `test_the_page_no_longer_states_a_pull_request_for_each_story`, which names the two sentences this Story replaces.
- **Green.** On the amended page the same test passes: 66 passed, exit 0. Every part Story 164.8's test held is still in its own section, since each of its parts stays in the test.
- **Each pattern is load-bearing.** A one-off mutation removed each of the 122 patterns of `REQUIRED_PARTS` from its own section of the amended page, one at a time; the part went red every time, and none survived.
- **The quote rule.** `ruling_quotes` finds a single-quoted label ending `(Recommended)` that the test does not list, and a double-quoted span that is not (by)'s words. It passes on the amended page, and three planted quotes fail it, as the test `test_a_page_quoting_a_ruling_beyond_its_label_fails` holds.
- **Steward's suite.** `pixi run -e pyforge-steward pyforge-steward-test` exited 0 (2735 passed and 4 skipped, then 33 passed) and `pyforge-steward-live-test` exited 0 (2121 passed and 4 skipped, then 74 passed).
- **Other lanes.** `docs-map-hygiene-check` exited 0. `docs-currency-check` exited 2 on one finding, `docs/reference/roadmap.md` stale against `scripts/docs_roadmap.py`. The roadmap derives from each station's `SPEC.md`, ledger, `epics.md` and deferred-work ledger, which this Story does not touch (a story spec is not one of its sources), so the finding is not this Story's: the lead session's `SPEC.md` renders of 2026-12-11 moved past the roadmap's stamp, and the lead session restamps it. No other lane was run; `pr-preflight` and `detectors-ci` are the lead session's.
- **For the lead session to reconcile.** The page is on `spec-pyforge-doctor`'s surface (`scripts/.spec-surface-baseline.json` lists it under `pyforge-doctor/spec-pyforge-doctor`), so its change takes a `Surface reconcile` line on that Spec's memlog, a `git add` and a scoped stamp, which are the lead session's. `spec-surface-check` exited 0 on the working tree before the commit ("no drift"). The Story's ledger row and its `**Status:**` line in `epics.md` move on the lead session's `done`, after the separate review passes. The page's command block names `<wave-branch>` as a branch on `origin`, so the lead session pushes a wave's branch before a Story's worktree is cut from it.
- **Review and `done`.** One full review, on Sonnet and in a separate session (operator ruling (bx)), read the build's diff and passed it with no finding that sends the Story back: the six ruling labels match steward's Dream character for character, every clause of the Story's When is on the page, each of the 122 patterns turns its part red when removed from its section, and every part Story 164.8's test held still holds. Its five other findings are this story spec's `deferred:` entries and the steward deferred-work ledger's rows. The lane merged into the wave's branch as `4982aa386d`, and the lead session wrote `done` in the wave's pull request, before it merged, through the worktree's own feed on 2026-12-11.

## Criteria from v6 epics.md (Story 164.14)

As the operator who ruled that the move lands in waves and gave the lead session a standing word,
I want the execution branch's page to state the wave, who merges it and what the standing word reaches,
So that every build session and every review session follows the procedure the rulings of 2026-12-11 set.

**Type:** chore • **Effort:** S • **Deps:** S-164.8 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-199 (as amended 2026-12-11 for operator rulings (bz), (cc) and (cd) of that day); FR-73; no AD moves
**Flag:** none (`type: chore`; the flag rule binds `type: feature` only)
**Surface:** `docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md`, `tests/scripts/test_bmad_v7_execution_branch_page.py`
**Given** Story 164.8's page states one pull request for each Story, merged on the operator's release of that Story, and `done` written after that merge; on 2026-12-11 the operator ruled that Stories land in waves ((bz): 'Wave PRs (Recommended)'), released the Stories before the cutover ((ca): 'Release all three (Recommended)' and (cb): 'Release all 75 (Recommended)'), ruled that the lead session merges a wave into the execution branch ((cc): 'Claude merges waves (Recommended)'), gave the lead session a standing word that keeps the execution pull request the operator's ((cd): 'Pre-approve, keep final gate (Recommended)'), and moved the target to bmad-method 7.2.1 ((by), the operator's own words: "bmad-method 7.2.1 is available now - we should just upgrade to that")
**When** the page states that a wave is one branch cut from the execution branch; that each Story of a wave is built in its own worktree cut from the wave's branch, by one session, and reviewed by a separate session under (bx); that the wave's one pull request carries the releases, the builds and `done` for each Story whose review passed, which the lead session writes through the worktree's own feed before the pull request merges; that a Story whose review has not passed leaves the wave and joins a later one; that the lead session merges a wave's pull request into the execution branch with `gh pr merge --merge` once every Story's separate review passed, its station suites are green and CI has completed, and merges no pull request into `main` on that word; what (cd) reaches and what it does not; and that the move's target is 7.2.1
**Then** the page's test fails when the page leaves out the wave's branch, the worktree cut from the wave's branch, what the wave's pull request carries, who writes `done` and when, the Story that leaves a wave, who merges a wave and on which three conditions, that nothing merges into `main` on the standing word, what the standing word does not reach, or one of rulings (by), (bz), (ca), (cb), (cc) and (cd), each by its picked label and (by) by the operator's words; each new part is shown red on the page as Story 164.8 left it and green on the amended page; and every part Story 164.8's test held still holds
**And** the page quotes no ruling's text as the operator's words beyond the picked labels and (by)'s own words; no script, hook or check changes here; by ruling (p) the Story is done when both halves of steward's suite pass in `pyforge-steward` and the page's test passes, and it leaves no other lane red
**Status:** done (minted released on 2026-12-11 by the lead session under operator ruling (cd), 'Pre-approve, keep final gate (Recommended)')

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-72` (FR-73). Restored on the evidence of `archive-v6/epics.md` line 11917, the archived Story 164.14's `**FR/AD:**` field: spec-pyforge-steward CAP-199 (as amended 2026-12-11 for operator rulings (bz), (cc) and (cd) of that day); FR-73; no AD moves
