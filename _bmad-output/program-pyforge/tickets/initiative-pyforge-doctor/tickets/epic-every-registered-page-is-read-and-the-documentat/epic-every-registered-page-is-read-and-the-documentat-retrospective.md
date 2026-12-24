---
epic: epic-every-registered-page-is-read-and-the-documentat
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: doctor Epic 59, every registered page is read and the documentation currency checks fail

## Epic summary

- Tickets: nine Stories, 59.1 to 59.9, all `done` (`tickets.py status` on the epic folder: total 9, done 9). No `built` row and no pending ticket. The epic file still reads `status: in-progress` (`epic-every-registered-page-is-read-and-the-documentat.md:9`), reopened by Story 59.9 (the same file, line 45).
- Criteria: declared, the epic file's `## Requirements` (DOCTOR-CAP-84, DOCTOR-CAP-113, DOCTOR-REQ-42) and `## Done when` (every Story done and the three requirements hold).
- History: the repository was reset on 2026-12-20 to one commit (`ca9c1759`), so the commits that built Stories 59.1 to 59.8 are not in this history and were not read. Story 59.9's code is in `b4b1e07f`, its mint in `d5e68b48`, its `done` mark in `20040994`.
- Sources checked: the epic file and `tickets/tickets.toml`; the headings of all nine plans and the full plans of 59.8 and 59.9; `sources/docs_currency.py` and its test file (by line search); the initiative ticket's requirement lines; the initiative memlog lines that name the epic; `archive-v6/epics.md` (Epic 60); the deferred-work ledger rows `DW-doctor-59-*`; `docs/foundry/capability-ledger.yaml` and `capability-id-map.yaml`; `scripts/detectors.py` and the source registry. The v6 story specs the plans name (`planning-artifacts/specs/spec-59-*.md`) are not in this tree.
- Read against the tree today: all 18 workflow files have a row in `docs/reference/github-workflows.md` (59.1); all 84 `kind: authored` rows of `docs/map.yaml` carry `checked_by:` or `verified:` with `sources:` that exist (59.3); the only `.md` left under a station package's `docs/` is doctor's `detector-incident-log.md`, test fixtures aside (59.4); how-to pages exist for atlas, doctor, warden and the steward duties (59.5); `docs-currency` is registered with scope `repo` (`sources/__init__.py`, `Source.DOCS_CURRENCY`) and listed in `scripts/detectors.py:349`, so it runs in `detectors-ci` (DOCTOR-CAP-84). The root-commit rule is at `sources/docs_currency.py:356` to `:368` and `:444`, with its test at `tests/unit/test_sources_docs_currency.py:326` (DOCTOR-CAP-113, DOCTOR-REQ-42). No detector and no test was run.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: a `done` plan says how it was reviewed.** The plans of Stories 59.1 to 59.8 carry `review_loop_iteration: 0` and `followup_review_recommended: false` and have no `## Review` section; Story 59.9's plan has a `## Result` and no `## Review`. With the history reset, nothing in the tree says whether any of the nine was reviewed. Proposed: `story-status-check` reports a `done` plan with neither a review section nor one line saying why there is none; plans converted from v6 carry that line once.
2. **Automated check: a capability's marker and ledger note follow its Story to `done`.** Story 59.9 is `done` since `20040994`, yet `docs/foundry/capability-id-map.yaml:4268` still reads `(ready 2026-12-20)` for DOCTOR-CAP-113 and `docs/foundry/capability-ledger.yaml:1284` still reads "built, not yet done". The plan itself names the follow-up (its `## Result`, "Left for the closeout"). Proposed: a repo-scope check reports a `ready` marker, or a "not yet done" note, on a capability whose every citing Story is `done`.
3. **Reviewer guidance: a history rewrite is rehearsed against the date-based detectors first.** The reset of 2026-12-20 dated every path to that day, and `docs-currency` then read 80 authored pages stale (the message of `b4b1e07f`; `DOCTOR-CAP-113` came out of it). Proposed: the runbook for any history rewrite runs `detectors-ci` on the rewritten tree in a scratch clone before it is pushed.
4. **Automated check or brief: code did not wait for its Story.** Story 59.9's plan says the code landed before the Story was minted (its `## Intent`, Approach), against `AGENTS.md` § *Dream-first workflow* item 5. Its mint and `done` mark followed the same day under the fixture identity `t <t@example.com>` (`d5e68b48`, `20040994`), so the commit does not say who marked it. The plan says "marshal marks it"; the commit says the tickets tool did. Proposed: the brief for a fix on the shared gates states that the Story is minted before the code, and that a `done` mark outside marshal is written with its reviewer named in the plan.

No line of `AGENTS.md` was found stale by this epic's work, and none is proposed for it.

## Optional code follow-ups

- None. The seven rows Story 59.8 wrote (`DW-doctor-59-1-1` to `DW-doctor-59-7-1`) each read `status: resolved` with a resolution that names PR #2373 or commit `4e0e7da035`.

## Verdict

`accepted-with-open-items`. All nine Stories are `done`, and the parts of the three requirements that can be read from the tree hold (the last bullet of the Epic summary). The requirement copies in the epic file match the initiative ticket's lines (`initiative-pyforge-doctor.md:159` and `:188`; line 73 adds only the `(FR-42)` tag and the arrow).

A closure check has to weigh:

- **"Requirements hold" was not run.** `docs-currency` was not run in this pass, so whether every page is current today is unmeasured here. The check should run it and read its exit code.
- **No review record** for any of the nine Stories (item 1). Story 59.8 read `review` until Story 60.4 closed it (`archive-v6/epics.md:4102`).
- **Story 59.9's own gates.** Its plan says the station suite, the live test, `lint-types` and the full `pr-preflight` were not run by the minting session; I found no later line that records them for this Story.
- **DOCTOR-CAP-113's marker and ledger note** are behind the Story (item 2).
- **An operator point.** DOCTOR-CAP-113 was minted as the minting session's reading of rulings (fc) and (fd); neither names the rule (the initiative `.memlog.md`, the 2026-12-20 decision that mints it). Closing the epic accepts that reading.

No open deferred row of medium or higher severity names this epic.

## Assumptions

- The scope is the epic alone. Epic 60 and steward Stories 126.x, which the rows Story 59.8 wrote name as their fixes, were not judged.
- The rows' `resolved` status was taken from the ledger; the fixes they name were not re-verified.
- Reading a file and counting rows was taken not to be running a gate.
- The EGM drift stage of the skill applies to `pyforge-marshal` only and was skipped.
