---
title: 'pyforge-marshal — Retrospective (2026-12-04: Epics 126 to 138 and Stories 87.20 to 87.24, the deferral burn-down, the hook-verified dispatch gate and the lifted tomlkit cap)'
project: pyforge-marshal
created: '2026-12-04'
updated: '2026-12-04'
epics: [87, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 137, 138]
date: '2026-12-04'
verdict: accepted-with-open-items
criteria: declared
headless: true
scope: 'Every marshal story landed on origin/main since the 2026-11-26 retro: Epics 126 to 135, 137 and 138, Stories 87.20 to 87.24 of Epic 87, and the four done stories of Epic 136 (136.1, 136.2, 136.4, 136.7). Epic 136 is not judged: its Stories 136.3, 136.5 and 136.6 are blocked. Also the steward stories of the same window that changed marshal source or package metadata (156.5, 158.1, 158.2, 158.7, 159.2 to 159.6), and steward Story 162.1 on branch pyforge-steward/162-1 (a06d79b981, not yet on origin/main). Written by bmad-retrospective, headless, as the chain-currency remedy: Story 162.1 moved the package pyproject.toml on 2026-12-04 and the last retro was 2026-11-26, so the sweep reported feeds code->retro (CHAIN-CURRENCY-RUNBOOK.md step 5).'
evidence:
  - 'range 9dd357308e..HEAD (9dd357308e is the merge that landed the 2026-11-26 retro; HEAD 987e1d4b75 on pyforge-steward/162-1): 769 commits, 125 merges (93 measured on the first-parent spine), the fleet''s other stations included; scripts/git_evidence.py output kept in the session scratch folder'
  - 'story commits: da5fba359d (126.1), 20c64c9be3 (127.1), fad8fed820 (128.1), 235320992c (129.1, 129.2), 1064901bfe (130.1 to 130.3), 26ffcde0db (131.1), ecc5fbfc62 (132.1), a14e019905 (133.1), c7fd679c3f (134.1), cf5f28ba9b to f90f9544ca (134.2), b4f4fed082 (135.1), 0e5c68f6c3 (136.1), 1395071acc and 073df077b2 (136.2), 6eab68b882 (136.4), a83878762d (136.7), 5ea2e817e2 (137.1), 05e6cf9bce (138.1), 2d187beed1, 74aba73825, c1888db6ae, ad1bda2067 and 969b0d47ef (87.20 to 87.24), a06d79b981 (steward 162.1)'
  - 'landing merges on origin/main (the first first-parent merge that contains each story commit): afdc9099df (126.1, subject pyforge-mason/47-1), a4be14494f (127.1, pyforge-steward/117-29), 479b25f3a6 (128.1, pyforge-scribe/37-1), 9ea38e5b0d (129.x, pyforge-scribe/38-1), c41c199d2b (130.x, pyforge-warden/35-1), 73b0a72d33 (131.1, pyforge-doctor/73-1), 6591bea0c0 (132.1 and 133.1, pyforge-herald/67-1), 3bc0160e1d (134.x, pyforge-steward/154-2), 166aabea53 (135.1, pyforge-steward/156-2), 31a4e79dd4 (136.4 and 136.7, pyforge-steward/157-2), 1a0c384199 (136.1 and 136.2, pyforge-steward/158-6), 7ebf95d801 (137.1, pyforge-marshal/137-1), 026bfb613a (138.1, marshal-deps-parsers-agree-2026-12-03), 37a15e7722, 0f8c4503cf, be76ea9419, ec9c45b4d9 and f2e0eef194 (87.20 to 87.24, pyforge-marshal/87-2N); steward 162.1 unmerged'
  - 'sprint_status.py detect-epic --epic N on the tracked sprint-status-ledger.yaml, N = 87 and 126 to 138: pending_stories empty for every epic but 136, which lists 136-3, 136-5 and 136-6'
  - 'pixi run --frozen -e pyforge-marshal pyforge-marshal-test: exit 0, 14040 passed, 17 skipped, then 27 passed, 4 skipped; pyforge-marshal-live-test: exit 0, 530 passed (2026-12-04, TMPDIR on disk, this worktree)'
  - 'chain_currency_sweep_check.py --project pyforge-marshal --json before this file: exit 1, feeds code->retro at 2026-12-04 than 2026-11-26'
---

# pyforge-marshal — Retrospective, Epics 126 to 138 and Stories 87.20 to 87.24 (2026-12-04)

## Epic summary

- **Epics and stories.** Twelve judged epics (`tickets.toml` lines 12080 to 12425), five stories added to Epic 87 (lines
  9626 to 9713), and four landed stories of Epic 136 (line 12441). Each was minted from a dated entry on
  `docs/dreams/pyforge-marshal.md` and an operator line quoted in the epic header:
  - **126** (*Three open rows close*, MARSHL-CAP-13, MARSHL-CAP-305, fix, minted 2026-11-26): `_CLASSIFY_TABLE` gains three codes,
    two dead `ALLOW` entries go, and MARSHL-CAP-305 names both parts of its guard. It closes the rows two retros carried.
  - **127** (*The TEA generator links stories to tests without a pattern per pair*, `spec-pyforge-testing-charter:TEST-CAP-2`,
    chore, 2026-11-27): `_bmad/scripts/bmad_tea_playwright.py` matches whole name parts. Its notes record 12.49 s before
    and 0.27 s after for the eight stations, with byte-identical output.
  - **128** (*A landing unions appended team-memory hub lines*, MARSHL-CAP-283, fix, 2026-11-28): the landing heal treats a
    hub file under `.claude/memory/hubs/` as it treats `MEMORY.md`.
  - **129** (*The untriaged audit findings are sampled, and the legacy twins reviewed*, MARSHL-CAP-302, MARSHL-CAP-287, two chores,
    2026-11-28): a 60-finding sample of the 2026-11-05 audit, and 27 manifest rows marked `reviewed: true`.
  - **130** (*The sample's accepted marshal findings are fixed*, MARSHL-CAP-298, three stories, 2026-11-28): the challenge
    prompt states its severity map (`core/challenge.py`). The skill, the glossary, AGENTS.md and CHAIN-STANDARD say
    what is true.
  - **131** (*Marshal's skill citations are checked at their lines*, chore, 2026-11-28): the skill test checks each
    citation at its line, and the skill was rebuilt where it drifted.
  - **132** (*fleet_scan reads the deck family as it now is*, MARSHL-CAP-60 amended, fix, 2026-11-28): `scripts/fleet_scan.py`
    follows herald's retired decks.
  - **133** (*The policy rule names the four layers the code folds*, fix, 2026-11-28): the Spec, FR-49, AD-16 and
    AD-44 now name four layers. Only a docstring moved in `core/policy.py`.
  - **134** (*The deferral burn-down closes what is done and fixes what is small*, chore and fix, 2026-11-29): 47 rows
    to close and 118 quick fixes, from the triage named at line 12321.
  - **135** (*An unattended dispatch waits for a live-verified hook*, MARSHL-CAP-306 minted, feature, 2026-11-29): the harness
    walk skips a profile with no `hook_live_verified` record, with `MRS-DISP-068`.
  - **136** (*Loop homes resolve in one place ...*, `spec-pyforge-core:CORE-CAP-15`, CAP-306, CORE-CAP-6 and CAP-133 amended):
    136.1 moves the loop-home root into `pyforge.core.loop_home`. 136.2 adds the Antigravity profile. 136.4 completes
    tracked skill links in a loop home. 136.7 makes the advisory lock hold against every contender.
  - **137** (*Dispatch reads the Cursor hook record through the repo overlay*, MARSHL-CAP-306, fix, 2026-11-30): the tracked
    overlay `_bmad-output/harness-profiles/cursor.toml` carries the record.
  - **138** (*Marshal reads a Deps field through one grammar*, MARSHL-CAP-187, MARSHL-CAP-152, fix, 2026-12-03): the gate and the
    queue order read `**Deps:**` through one parser.
  - **87.20 to 87.24** (MARSHL-CAP-287, FR-234, five fixes, 2026-12-04): `scripts/worktree_sweep.py` keeps a branch whose
    archive twin is refused, never retires `main`, and names a next step on each refusal. 87.23 and 87.24 change tests
    only.
- **Status.** Every story key in scope reads `done` in `sprint-status-ledger.yaml` (lines 149 to 153, 161 to 171,
  173, 176 to 178, 570 to 574). `epic-126` to `epic-135`, `epic-137`, `epic-138` and `epic-87` read `done` (lines 662 to
  683, 686 to 689, 846). `epic-136` reads `in-progress` (line 684): `136-3`, `136-5` and `136-6` read `blocked`
  (lines 172, 174, 175). Their specs say why: no Codex or Devin CLI on this machine (D31), and no tracked `.mcp.json`
  until the Copilot CLI's record exists (D40). Every other story spec reads `status: 'done'`.
- **Landing.** Every judged story is on `origin/main` (`e0655336f4`), by `git merge-base --is-ancestor`. The evidence
  block names each landing merge. Story 125.1, which the last retro accepted on its branch, landed with `9dd357308e`.
- **Also in the window (not a marshal epic).** Steward stories changed marshal source or metadata six times. 156.5
  (`2a011d9ff6`) added hook entries to `claude.toml` and `cursor.toml`. 158.1 (`9eb5d9a2eb`), 158.2 (`c25e842e91`)
  and 158.7 (`e6da2a57eb`) wrote the live-verified records for Claude, Antigravity and Cursor. 159.2 to 159.6
  (`31a395654c`) changed one comment line in `adapters/scribe_cli.py`. 162.1 (`a06d79b981`, branch only) moved
  `pyproject.toml` from `tomlkit>=0.13,<0.13.3` to `tomlkit>=0.13,!=0.13.3,<1` and the package `pixi.toml` to match.
  Its spec reads `status: 'in-progress'` (line 5), and steward's ledger agrees (line 300). Two follow-up commits on
  this branch, `93d8ea8a66` and `987e1d4b75`, truth up marshal's PRD and spine and stamp the surface.
- **Evidence inventory.** Available: `tickets.toml`, the 28 story specs of the window, the ledger, the marshal Spec memlog
  (entries 2407 to 2594), the deferred-work ledger, the commits and merges, PRs #2461 and #2481 to #2485,
  `git_evidence.py` output, and today's suite runs. Missing: the build agents' session logs, and the Phase 3
  side-session notes (`review-136-43.md`) that two deferred rows cite. So process lessons come only from the story
  specs, the commits, the PRs and the memlog.

## Findings

Each finding has a source and two dispositions: what happens to this instance (fixed, defer or accept), and what
prevents the next one.

### Spec-to-implementation reconciliation

1. **The three rows carried since 2026-11-13 are closed.** Source: `deferred-work-ledger.md` lines 9409
   (`DW-marshal-114-2-3`), 9432 (`DW-marshal-114-3-2`) and 9489 (`DW-marshal-116-4-1`) read `status: closed`, each
   resolution naming Story 126.1. `core/verdict.py` holds `MRS-REFRESH-008` (line 1067), `MRS-CHAIN-005` (1076) and
   `MRS-PREFLIGHT-016` (1308). `grep -n MARSHL-CAP-305 tests/meta/test_spec_names_live_paths.py` exits 1. Memlog line 2407
   records MARSHL-CAP-305's amendment. *Instance:* fixed. *Prevention:* none needed.
2. **Every finding code the window added has a verdict member.** Source: `git diff 9dd357308e HEAD` adds six codes to
   `core/findings.py` (`MRS-CHECK-005`, `MRS-DEPLOY-029` to `031`, `MRS-DISP-068`, `MRS-CTX-010`) and a
   `core/verdict.py` member for each. `test_classify_is_total_over_every_registered_code` (`tests/unit/test_verdict.py:281`)
   passes in today's package half. *Instance:* accept. 126.1's totality test now catches the gap the 2026-11-13 retro
   found by hand. *Prevention:* the test.
3. **Story 162.1 is not done, and two texts lag its diff.** Source: `pixi.toml:1345-1348` still gives
   "pyforge-marshal `tomlkit >=0.13,<0.13.3`" as an example of a station range-pin, in the present tense. The commit
   body of `a06d79b981` says the root `pixi.toml` comment no longer names the old cap; it changed only lines 2296 to
   2298. Also, the spec's `surface:` (lines 12 to 19) lists marshal's spine but not marshal's PRD, which `93d8ea8a66`
   edits. The cap itself is lifted as the story says. The lock diff across `a06d79b981` removes only tomlkit 0.13.2
   and 0.15.1, and the `pyforge-marshal` environment imports tomlkit 0.15.2 (Behavior verification). Marshal
   `tickets.toml:208` (Story 1.1's acceptance) still reads "tomlkit capped `<0.13.3`"; that is a done story's record.
   *Instance:* defer both texts to Story 162.1's own close, since it is in progress and its surface lists `pixi.toml`
   (action item 3). Accept `tickets.toml:208` as history. *Prevention:* a range lift greps the repository for the old
   range string before close, not only the files that declared it.
4. **Story 136.4's key still names the half that moved to 136.5.** Source: ledger line 173 reads
   `136-4-marshal-completes-the-tracked-skill-links-and-the-tracked-mcp-json-in-a-loop-home`. `tickets.toml:12594` titles
   the story "marshal completes the tracked skill links in a loop home". Memlog line 2554 records rulings D71 and D75:
   136.4 is the skill-links half, and the `.mcp.json` half is 136.5 (D40). *Instance:* accept; a key keeps the slug
   it was minted with, and the spec and epic say what the story holds. *Prevention:* none.

### Story boundaries, reviews and tests (inline diff-scope review)

5. **Three stories carry no review result, and three more record theirs only in commit subjects.** Sources:
   - 127.1: `git log` on its spec lists only `20c64c9be3`. `grep -i review` finds only the frontmatter keys.
   - 135.1: its spec ends at line 124: "The independent code review (Step 4) still judges it". No later line records
     the result, and PR #2461 has no review and no comment (`gh pr view 2461`).
   - 87.24: its spec has no review line, and PR #2485 has no review and no comment.
   - 130.1 to 130.3: the change logs of 130.1 and 130.3 end at the mint line (line 54), and 130.2's adds one build
     line. None records a review. The review lives in commit subjects `a449f7b456` ("review round 1 fixes") and
     `d08ed0a564` ("promoted to done after the independent review").

   The other stories record a review in their spec or in the next story's spec. AGENTS.md behavioural guideline 8
   requires a separate review, and the 2026-11-26 retro's action item 6 asked for a review line on every spec.
   *Instance:* defer 135.1, the one feature among them; it gates every unattended dispatch (action item 1). Accept
   127.1 and 87.24, a chore and a test-only fix; their tests pass today. *Prevention:* carry item 6, and copy a
   review verdict into the spec's change log, not only into a commit subject (action item 5).
6. **Stories 87.20 to 87.22 edited a file an open row names, and none lists the row.** Source:
   `DW-marshal-136-review-2026-12-02-1` (ledger line 10067, opened 2026-12-02, `status: open`) has `location:
   scripts/worktree_sweep.py`. Stories 87.20 to 87.22 changed that file on 2026-12-04 (`2d187beed1`, `74aba73825`,
   `c1888db6ae`). `grep -l DW-marshal-136-review-2026-12-02-1` over the five 87.x specs exits 1. The 2026-11-26 retro's
   action item 7 asked a mint to list such a row. *Instance:* defer; the row stays open (action item 2).
   *Prevention:* a process lesson alone did not hold twice, so propose a mint-time check (action item 6).
7. **Tests that a broken implementation passes were found three times.** Sources:
   - 87.23: `tickets.toml:9707`: every test that reached `github-delete-refused` replaced `delete_remote_branch`, so
     swapping `DELETE_REFUSED` and `DELETE_FAILED` inside it still passed all 87 tests.
   - The burn-down audit, `f90f9544ca`: "The journal duplicate-key and non-finite tests now fail on the earlier
     reader, and the three deleted gh-argv assertions are restored."
   - `DW-marshal-audit-2026-11-29-28` (ledger line 9977, open): the real-git tests "assert one outcome of
     is_commit_ancestor and tag containment, so constant mutants survive".

   87.24 found a near relative: a test hook that a global `core.hooksPath` or `init.templateDir` disarms (spec line
   28). That is the 2026-11-26 retro's finding 5 again: a test the machine can break. *Instance:* 87.23, 87.24 and
   the audit's rebuilds are fixed; `-28` is deferred. *Prevention:* a story's test drives the function it fixes,
   never a stand-in for it. A mutation probe on a scratch copy, as 87.23 ran, shows the test can fail (action item 7).
8. **Five PRs in one day carried one effort.** Source: PRs #2481 to #2485 (Stories 87.20 to 87.24) merged on
   2026-12-04 between 06:53Z and 12:57Z (`gh pr list`). Each later story was minted from a review of the PR before it
   (87.21 spec line 30, 87.23 line 28, 87.24 line 28). The specs of 87.21 to 87.24 each say "its own branch ... and
   its own PR".
   `.claude/memory/hubs/landing-ledger.md:45` records the team rule: one integration branch and one PR per effort,
   never a string of small PRs. Each follow-up was the operator's own yes; 87.21's says "in a follow-up PR".
   *Instance:* accept. *Prevention:* when a review passes with nits, offer to fold them into the open PR before merge,
   and record the operator's choice (action item 8).
9. **The burn-down's 118 quick fixes left 25 low residues.** Source: 25 rows `DW-marshal-audit-2026-11-29-2` to `-28`
   (ledger lines 9689 to 9977) read `status: open` and `severity: low`. Each comes from "the PR #2460 audit of
   2026-11-29". Examples: a pasted resolution line shared by unrelated rows (`-9`), and three rows closed as obsolete
   only because their doc moved (`-14`). Story 134.2's change log reopens `DW-FU-53-3` and `DW-FU-28-3-14` (spec line
   132). *Instance:* defer; the rows are open and owned. *Prevention:* already built. PR #2461 added doctor 77.1
   (a resolution line must carry its evidence), doctor 77.2 (a fix must survive the branch) and steward 156.1
   (`prove-row`: a fixed row's test fails without its fix). No new action.

### Aggregate views

10. **The runtime change is larger than last window, and it stays on marshal's seams.** Source: `git_evidence.py`
    `files` for marshal `src/` over the range: 68 files, +2,282 −630. The largest: `cli/adapters.py` +233 −20 (136.4),
    `core/harness_profile.py` +196 (135.1, 136.2), the new `adapters/workspace_trust.py` (189 lines, 136.2),
    `adapters/fs_local.py` +124 −49 (136.7) and `cli/dispatch.py` +124 −22. Outside the package,
    `scripts/worktree_sweep.py` grew from 1,442 to 1,666 lines. The new surface is one profile
    (`data/harness_profiles/antigravity.toml`), one adapter, the six finding codes of finding 2, and hook records on
    three profiles. *Instance:* accept.
11. **`cli/dispatch.py` stays the station's largest file.** Source: `wc -l` reads 6,912 lines today and 6,810 at
    `9dd357308e`. The next are `cli/deploy.py` (4,296) and `supervisor/__main__.py` (3,643). Seven commits touched
    `cli/dispatch.py` in the window. No story split it, and none was asked to. *Instance:* accept. The growth is
    small, but each story adds to it. *Prevention:* none proposed here.
12. **The loop-home root is one kernel declaration.** Source: `pyforge-core/src/pyforge/core/loop_home.py` (48 lines,
    136.1). Marshal reads it at `cli/init.py:233` and `adapters/workspace_trust.py:35`, doctor at
    `sources/marshal.py:64`, and django-pyforge at `assertion/client.py:12`. Marshal's own `_loop_home_root`
    (`cli/init.py:363-367`) now returns `loop_home_root()`. `cli/watch.py:38` still imports that wrapper.
    *Instance:* accept. Each station reads the kernel through its allowed seam. *Prevention:* the module docstring
    names `tests/scripts/test_loop_home_has_one_resolver.py`, which reds a second resolver.

### Records this window closes or carries

13. **The station's open rows fell from 378 to 241.** Source: the deferred-work ledger read at `9dd357308e` and at
    HEAD. 146 rows moved `open` to `resolved` and 21 moved `open` to `closed`. 36 rows were added: 30 open, 6
    resolved. The open additions are the 25 audit rows of finding 9 and five rows on Stories 136.1, 136.2 and 136.7
    (lines 10031 to 10079). *Instance:* accept.

## Behavior verification

Run 2026-12-04 in this worktree. Each verdict comes from the exit code; the counts are from pytest's summary line.

- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` (the package half): exit 0; 14040 passed, 17 skipped,
  then 27 passed, 4 skipped. On 2026-11-26 it read 13768 passed.
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test` (the live-tree half): exit 0; 530 passed. On
  2026-11-26 it read 510 passed.
- Both halves ran on tomlkit 0.15.2, the version Story 162.1 lets the lock resolve.
- 87.20 to 87.24: `pytest tests/scripts/test_worktree_sweep.py` exit 0, 94 passed. It ran in `-e pyforge-guild`,
  because the declared `-e pyforge-ci` is not installed in this worktree. 87.24's record says 92 passed, 2 skipped;
  the difference was not investigated.
- A probe in `-e pyforge-marshal` against this checkout:
  - `load_profiles(repo_root)` returns no overlay error. `antigravity` and `claude` carry `hook_live_verified`
    2026-12-02, and `cursor` 2026-12-03, read through the tracked overlay (137.1). `copilot`, `devin` and `gemini`
    carry none. No `codex` profile exists (136.3 is blocked).
  - `spec_deps.story_deps_from_epics` over steward's `tickets.toml` reads Epic 159's Deps as a chain: 159.2 on 159.1,
    159.3 on 159.2, 159.4 on 159.2 and 159.3, 159.5 on 159.4, 159.6 on 159.5 (138.1).
  - `tomlkit.__version__` is 0.15.2 (162.1).
- Not exercised end to end: an unattended dispatch on any harness; the agy trust write to a real settings file;
  `worktree_sweep --remote --execute` against GitHub (the tests use a bare `origin`); a loop home's fast-forward past
  tracked skill links (136.4). Each story's own acceptance commands were not re-run one by one. The two halves cover
  the marshal tests most of them name. They do not cover doctor's `test_fleet_scan_pitch_roster.py` (132.1) or the
  CFE test 132.1 names.

## Previous-retro follow-through

The 2026-11-26 retro's verdict was **accepted-with-open-items**. It held Story 125.1 on its branch until `5ae0f4334f`
landed; it landed with `9dd357308e`. That retro wrote no `action_items` to a ledger: the tracked
`sprint-status-ledger.yaml` has no such key. So the selectors below are its table rows. A headless run proposes and
writes no status.

| # (2026-11-26) | State on 2026-12-04 | Evidence | Proposed status |
|---|---|---|---|
| 1 Amend MARSHL-CAP-305's guard clause | landed | `DW-marshal-116-4-1` closed (ledger line 9489); memlog line 2407 | done |
| 2 `_CLASSIFY_TABLE` rows for three codes | landed | `DW-marshal-114-3-2` closed (line 9432); `core/verdict.py:1067, 1076, 1308` | done |
| 3 Drop two dead ALLOW entries | landed | `DW-marshal-114-2-3` closed (line 9409); the `MARSHL-CAP-305` grep of `test_spec_names_live_paths.py` exits 1 | done |
| 4 Decide whether `ad-citation-check` scans `django-*` portals | no evidence found | `scripts/ad_citation_check.py:392-393` states the exclusion without a reason, unchanged since `042f638189` | none |
| 5 Test fakes match argv tokens; bounded waits | repeated once | 87.24 spec line 28: a test hook that the machine's git config disarms (finding 7) | none |
| 6 A review line on every story spec | not followed | 127.1, 135.1 and 87.24 carry no result; 130.x only in commit subjects (finding 5) | none |
| 7 Mint lists an open row on a module it edits | not followed | 87.20 to 87.22 and `DW-marshal-136-review-2026-12-02-1` (finding 6); no rename tested the other half | none |

The last retro's open question (a retroactive review line for 119.1 and 120.1) has no recorded answer.

## Strategy convergence

Under the Unifying Strategy, marshal is the station that turns a Dream into a measured build. The cutover will
rebuild it on B from the seed. This window moves the dispatch path toward harness parity:

- An unattended dispatch now refuses a harness whose deny hook no live session has proven (MARSHL-CAP-306, Epic 135).
- The record travels with the profile and survives the repo overlay (137.1).
- A new harness, Antigravity, has a profile (136.2) and a record (steward 158.2).

Two more conventions became single declarations, the pattern the last retro named:

- The loop-home root lives in `pyforge-core` (`spec-pyforge-core:CORE-CAP-15`, 136.1).
- The Deps field has one reader (138.1).

The station's open rows fell by 137 net, most of it the burn-down (finding 13). The gates built after it make a resolution carry its
proof. The remaining gaps toward "the Spec says what is built" are three blocked stories that wait on operator acts,
the 25 audit residues, and the texts of finding 3. The estate has not moved: `pyforge.cutover_root` still defaults
to `local-recipes` (`src/platform/config/flags.json`, and each overlay in `flag-overlays.json`).

## Action items

All are proposed; this retrospective applies none of them.

| # | Action | Owner | Kind |
|---|---|---|---|
| 1 | Find the result of 135.1's Step 4 code review and write it into the spec's change log. If no review ran, run one (finding 5). | marshal (story closer) | remediation |
| 2 | Fix `DW-marshal-136-review-2026-12-02-1` (`station_of` compares resolved paths) in the next story that edits `scripts/worktree_sweep.py` (finding 6). | marshal | remediation |
| 3 | Before Story 162.1 reads done: reword or date the example at `pixi.toml:1345-1348`, and add marshal's PRD to the spec's `surface:` (finding 3). | steward (162.1's author) | spec reconciliation |
| 4 | Decide whether `ad-citation-check` scans `django-*` portals and data files, or say why not. Carried from 2026-11-26. | the owner of `spec-one-chain-per-station` | tooling |
| 5 | Write each review's verdict into the story spec's change log before `done`, test-only fixes and chores included. Carried (finding 5). | marshal (story closers) | process lesson |
| 6 | Make action item 7 of 2026-11-26 a check: at mint, list each open deferred row whose `location:` a story's Surface names (finding 6). | doctor or steward (detector owner) | tooling |
| 7 | A story's test drives the function it fixes, never a stand-in for it; a mutation probe on a scratch copy shows the test can fail (finding 7). | marshal (story authors) | process lesson |
| 8 | When a review passes with nits, offer to fold them into the open PR before merge, and record the operator's choice (finding 8). | marshal (landing) | process lesson |
| 9 | Retro Epic 136 once 136.3, 136.5 and 136.6 land or are descoped. | marshal | follow-up |

## Acceptance verdict

**Machine verdict: accepted-with-open-items** (headless, criteria declared in each story spec's Acceptance Criteria).
It covers Epics 126 to 135, 137 and 138, and Stories 87.20 to 87.24.

- Every judged story key is `done` on the tracked ledger.
- Both halves of marshal's suite exit 0 today, and so does the sweep script's test file.
- The runtime changed on the seams the stories named.

No finding blocks acceptance. The open items are:

- a missing review result for 135.1 (finding 5);
- an open row that three stories passed over (finding 6);
- the 25 audit residues (finding 9);
- the two lagging texts of the unfinished Story 162.1 (finding 3).

**Epic 136 is not judged here.** `detect-epic --epic 136` returns three pending stories, so its machine verdict would
be **rejected** by rule today. Its four done stories are reviewed above as landed work only. Steward Story 162.1 is
reviewed as branch work and is not part of the verdict. A human may override; this run records no human decision.

## Open questions

- Was 135.1's Step 4 code review run? Its spec and PR #2461 do not say. An answer either closes action item 1 or
  turns it into a review.
- Should the five 87.x PRs have been one? The team rule says yes. The operator asked for a follow-up PR each time.

## Assumptions

- The window was taken from the invocation: every marshal story landed since the 2026-11-26 retro, plus steward
  162.1. It was checked against `origin/main` merges and the tracked ledger, not auto-detected. The window starts at
  `9dd357308e`, the merge that landed that retro.
- `sprint_status.py detect-epic --epic N` ran on the tracked `sprint-status-ledger.yaml`, not on the Tier-3 feed. It
  ran for N = 87 and 126 to 138. `pending_stories` was empty for each, except Epic 136:
  `136-3-a-codex-dispatch-profile-launches-codex-once-its-hook-is-live-verified`,
  `136-5-marshal-merges-its-mcp-entry-into-the-tracked-mcp-json-in-a-loop-home` and
  `136-6-the-devin-dispatch-profile-launches-the-installed-devin-cli`. So Epic 136 is left out of `epics:`, and its
  rejected machine verdict is recorded above rather than folded into this document's single `verdict`.
- Epic 87 is listed for Stories 87.20 to 87.24 only. Its earlier stories belong to earlier retros.
- The EGM drift stage (the activation append step in `_bmad/custom/bmad-retrospective.toml`) was skipped.
  `pyforge.marshal.egm_retro_drift` defaults to `off` in `src/platform/config/flags.json` (line 204), and every
  overlay of `flag-overlays.json` sets it `off` (lines 15, 126, 237).
- `bmad-review` was not invoked, and this run's brief limits it to one file. The diff-scope review ran inline over
  the story boundaries, the reviews, the tests and the ledgers (findings 5 to 9). The code lenses were not re-run
  over each hunk.
- Phase 5's `sprint_status.py update` was not run, and no `--set-action-status` transitions were written. The
  tracked ledger is generated (its header says to regenerate it with `sprint-ledger-sync`), and this run writes no
  feed. So the `epic-N-retrospective` keys stay `optional`, and the action items above are recorded only here.
- The document lives at `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/retros/retro-pyforge-marshal-2026-12-04.md`. That is the station's
  tracked retro home, which the chain-currency sweep reads, not the skill's default Tier-3 path.
