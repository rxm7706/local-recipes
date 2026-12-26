---
title: 'pyforge-marshal — Retrospective (2026-12-17: wave 2 of the move to BMAD v7, Epic 139 Stories 139.1 to 139.19 and 139.21 to 139.23 done on the wave branch, Story 139.20 not done; a wave record)'
project: pyforge-marshal
created: '2026-12-17'
updated: '2026-12-17'
epics: []
date: '2026-12-17'
verdict: wave-record
criteria: declared
headless: true
scope: 'Every marshal Story that reached done on the wave-2 branch (bmad-v7-wave-2-2026-12-12, tip fcff8f198e) since the 2026-12-06 retro: 22 of the 23 Stories of Epic 139 (Marshal runs on the ticket tree). Epic 139 is not judged and not accepted: Story 139.20 reads planned. Epic 136 (136.3, 136.5, 136.6 blocked) and Epic 140 (140.1, 140.2 blocked) are not judged either. Story 1.13, merged to main on 2026-12-06 after the last retro, is covered only in the follow-through table. The window was taken from git, not from an invocation: it starts at b8b48bc726 (Merge pyforge-marshal/1-13 into main, 2026-12-06) and ends at the tip. Written by a session that built and reviewed none of these Stories, for the lead session, which chose option (c) under the operator standing word, ruling (cd) of 2026-12-11: a wave-level retro, like retro-pyforge-marshal-2026-12-06, not an epic retro. Purpose: marshal''s package pyproject.toml was last changed on 2026-12-12 (4349a66ada) and marshal''s newest retro was dated 2026-12-06, so the chain-currency sweep reads feeds code->retro; this record is dated after the code.'
evidence:
  - 'range b8b48bc726..fcff8f198e (HEAD of the wave branch when this file was written): 97 non-merge commits touch src/shared/packages/pyforge-marshal; git diff --shortstat over that package reads 228 files, +15618 -16282 (src: 91 files, +5300 -6690; tests: 135 files, +10316 -9578); over pyforge-core and pyforge-testing-kit, 39 files, +3834 -50'
  - 'uv run python _bmad/method/scripts/tickets.py --project-root . status on the Epic 139 folder (UV_OFFLINE=1): total 23, done 22, planned 1; ready_entries [139.20]. On the initiative folder: total 616, done 607, in-progress 6 (33.11, 136.3, 136.5, 136.6, 140.1, 140.2, each blocked), backlog 2 (108.2, 110.38), planned 1 (139.20). Output kept in the session scratch folder'
  - 'tickets.py trace on the Epic 139 folder: exit 0, uncovered_ids, dangling_covers, covers_drift and missing_context empty, clean false: plan 139.2 does not name MARSHL-CAP-229, plan 139.12 does not name MARSHL-CAP-300 and MARSHL-CAP-301 (finding 17)'
  - 'close commits on the wave branch: 89ce5e50ca (139.1), 9488f9dade (139.2), 5d008ccd0a (139.3), a6ef268e7b (139.4), 5a7bb68cd6 (139.5), 0e0b39148f (139.6), d3429ce353 (139.7), 6244ea5a0e (139.8 and 139.15), b64fc745d3 (139.9), f751679cc4 (139.10), 3b7638e33b (139.11), aec7b2b527 (139.12), b4ce491255 (139.13), 5e679438af (139.14), d3a5a26c75 (139.16), 66f983d2ed (139.17), 63b9e5d18e (139.18), bb34aeba3e (139.19), ce8767cba5 (139.21), 982a67bec8 (139.22), 5606ae1466 (139.23); each by git log --grep over the Close subjects'
  - 'kept hand-backs and reviews, outside the repository, in ~/.cache/pyforge-wave2-keep/ (cited below as kept:<file name>): handback-, review- and rereview- files for the marshal and integ lanes, lead-texts-*, next-builder-139-13 and kit-fields-139-23; also handback-green-g3.md. These are the build and review sessions own records, read in full; the patch files beside them were not read'
  - 'marshal Dream docs/dreams/pyforge-marshal.md entries of 2026-12-12 (lines 15295 to 15883), one per close, and the initiative memlog entries from line 2693 to line 2717 of _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md'
  - 'plan frontmatter of the 22 done plans (a script over the deferred: lists and review_loop_iteration, kept in the scratch folder): 138 deferred rows (32 medium, 95 low, 11 minor or unrated); review_loop_iteration 2 on 139.1, 139.3, 139.6, 139.16, 139.18 and 139.21, 3 on 139.8'
  - 'branch v7-w2-green-g3 (ed1d6756c3, not on the tip): marshal deferral ledger holds 113 rows with ids DW-marshal-139-* (112 open, 1 resolved; 93 low, 20 medium), counted by a script over git show ed1d6756c3:<ledger path>; the PRD and architecture reconciliation of 27fee004d5'
  - 'branch v7-w2-marshal-q (960b700f89, not on the tip): the partial work of Story 139.20'
  - 'pixi run --frozen -e pyforge-guild python scripts/chain_currency_sweep_check.py --project pyforge-marshal --json before this file: exit 1, one finding, staleBy spec->prd (spec 2026-12-17, prd 2026-12-10), feeds code->retro (code 2026-12-12, retro 2026-12-06), behind-code on prd and arch (both 2026-12-10 against code 2026-12-12). The spec->prd and behind-code rows are what lane v7-w2-green-g3 reconciles (finding 20)'
  - 'pytest -p no:cacheprovider from the marshal package directory with the pyforge-guild interpreter: 8 modules of Epic 139 (test_ticket_status, test_ticket_dispatch_readers, test_needs_holds_a_ticket, test_dispatch_land_marks_the_plan, test_loop_homes_parked, test_landing_path_names_no_feed_or_ledger, test_ticket_status_literals_stay_in_the_table, test_policy_globs_follow_the_store): 136 passed; 5 modules (the live-tree test that the launcher is absent, test_planning_verb_is_gone, test_dispatch_runs_one_ticket, test_seed_state_follows_the_v7_store_live_tree, test_probe_json_contract): 27 passed. A slice, not the station''s two halves'
  - 'pytest tests/meta/test_station_tests_trigger_map.py from the steward package directory, same interpreter: 7 failed, 62 passed; the handoff check alone lists 33 problems, 19 of them marshal rows (finding 14)'
  - 'git grep -lE over src/shared/packages/pyforge-marshal/src for the four names of the earlier store named in the Epic 139 ticket (the planning folder, the sprint status, the epics file, the implementation folder): 54 files, 258 occurrences; the epic ticket states 70 files on 2026-12-10'
  - 'pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources bmad-drift: exit 0, two surface-changed warnings (skill_version baseline 8.109.0, live 8.110.4; gotcha_max 131, live 132)'
---

# pyforge-marshal — Retrospective, wave 2 of the move to BMAD v7 (2026-12-17)

## Epic summary

- **What this is.** A record of what the wave did to marshal, not an acceptance of Epic 139. Epic 139 moves marshal off
  the earlier planning store and onto the v7 ticket tree: one resolver and one reader for the store (139.1), dispatch,
  landing, status and the fleet scan reading tickets (139.2, 139.4, 139.6, 139.11, 139.14, 139.18), the station policy
  and the seed model following the store (139.8, 139.17), `marshal planning chain-regenerate` retiring (139.22), and the
  loop homes parked (139.7). Story 139.20, the compiled skill and the persona, is not done. Its machine verdict by the
  skill's own rule would be **rejected**, since a ticket of the epic is unfinished; this document renders no epic
  verdict.
- **Stories.** Each closed on the wave branch after a separate review (kept review file names in the last column; a
  re-review is named where one ran). The full dispositions are in the Findings.

| Story | What it moved | Closed | Separate review |
|---|---|---|---|
| 139.1 | one resolver and one reader for the planning store, in pyforge-core | 89ce5e50ca, 12-12 | sent back once, fix lane, re-review PASS (`kept:review-marshal-a2-139-1-139-3`) |
| 139.2 | factory dispatch and drain run one ticket on the v7 build contract | 9488f9dade, 12-12 | PASS, 10 deferrals (`kept:review-marshal-e-139-2`) |
| 139.3 | the testing kit builds a ticket tree a test can read | 5d008ccd0a, 12-12 | sent back with 139.1, re-review PASS |
| 139.4 | the story feed and the story key come from the ticket tree | a6ef268e7b, 12-12 | PASS (`kept:review-marshal-b-139-4-139-10`) |
| 139.5 | a dependency on another station's story holds a ticket back | 5a7bb68cd6, 12-16 | PASS (`kept:review-marshal-o-139-5-22`) |
| 139.6 | a landing marks the plan done and reads no feed or ledger | 0e0b39148f, 12-12 | sent back once, fix session, re-review PASS (`kept:review-marshal-i-139-6`) |
| 139.7 | factory loop refuses by name and the loop homes are parked | d3429ce353, 12-12 | PASS (`kept:review-marshal-c-139-7-139-8`) |
| 139.8 | the station policy lives in the initiative folder | 6244ea5a0e, 12-17 | code part PASS; policy content sent back once, re-review PASS (`kept:review-integ-b-139-8-15`, `kept:rereview-integ-c-139-8`) |
| 139.9 | marshal's build-session rules are overrides and gates | b64fc745d3, 12-12 | PASS (`kept:review-marshal-j-139-9`) |
| 139.10 | a dispatch worktree is its own project root | f751679cc4, 12-12 | PASS (`kept:review-marshal-b-139-4-139-10`) |
| 139.11 | one table maps every ticket status, built among them | 3b7638e33b, 12-12 | sent back on text only, fixed at the close, no re-read (`kept:review-marshal-h-139-11`) |
| 139.12 | the challenge stages read the ticket tree | aec7b2b527, 12-16 | PASS (`kept:review-marshal-p-139-12-19`) |
| 139.13 | the context layer reads the ticket tree | b4ce491255, 12-12 | PASS (`kept:review-marshal-k-139-13`) |
| 139.14 | the fleet scan reads the ticket tree and dates the chain's stages from it | 5e679438af, 12-12 | PASS (`kept:review-marshal-n-139-14`) |
| 139.15 | the drift check and the sync runbook follow the store | 6244ea5a0e, 12-17 | PASS, code part and store integration (`kept:review-marshal-f-139-15`, `kept:review-integ-b-139-8-15`) |
| 139.16 | the test matrix reads the initiative and runs from scripts | d3a5a26c75, 12-12 | sent back once, re-review PASS (`kept:review-marshal-d-139-16`) |
| 139.17 | the seed model follows the v7 store; the marker, the two links and the switch launcher retire | 66f983d2ed, 12-12 | PASS (`kept:review-marshal-g-139-17`) |
| 139.18 | fleet-picture, watch and status read the ticket tree | 63b9e5d18e, 12-12 | sent back once, re-review PASS (`kept:review-marshal-m-139-18`, `kept:rereview-marshal-m-139-18`) |
| 139.19 | the citation check and the governance check resolve ids and names after the fold | bb34aeba3e, 12-16 | sent back once, re-review PASS (`kept:review-marshal-p-139-12-19`, `kept:rereview-marshal-p-139-19`) |
| 139.20 | marshal's skill and persona read v7 | not done | status `planned`; no plan file |
| 139.21 | marshal's skill projection takes `.agents/skills` as the real tree | ce8767cba5, 12-16 | PASS, then a fix-now round, re-review PASS (`kept:review-marshal-q-139-21`, `kept:rereview-marshal-r-139-21`) |
| 139.22 | marshal planning chain-regenerate retires with its modules and their tests | 982a67bec8, 12-16 | sent back narrowly, applied at the landing, no re-review |
| 139.23 | the kit's ticket-tree builder writes what a reader's fixture needs | 5606ae1466, 12-12 | PASS (`kept:review-kit-139-23`) |

- **Status.** `tickets.py status` on the epic folder: 22 done, 1 planned (139.20), `ready_entries` `[139.20]`. The epic
  ticket's own frontmatter reads `status: in-progress`. In the initiative, 9 of 616 tickets are unfinished (evidence
  block).
- **Landing.** All of it sits on the wave branch, merged lane by lane. Nothing is on `main`: AGENTS.md § Policy still
  carries the planning freeze that the move's merge removes. The one operator act of the wave, removing the retired
  active-project switch launcher, ran as `f4cb6e4ff6` on 2026-12-16; its absence test passes at the tip (evidence block).
- **Size.** The package lost more than it gained under `src/`: 91 files, +5,300 -6,690. Tests moved the other way in
  count (135 files) and net (+10,316 -9,578). pyforge-core and the testing kit gained 3,834 lines and lost 50.
- **Evidence inventory.** Available: the plans, the memlog, the Dream entries, the kept hand-backs and reviews, the commits,
  `tickets.py` output and this session's runs. Missing: the build and review sessions' own logs, so process lessons come
  from their written hand-backs and reviews only; the red logs of Stories 139.12 and 139.19 (`kept:handback-marshal-p-139-12-19`
  says "Red logs LOST"); the amendment wording of AD-12, AD-29 and AD-42 (finding 19). Not on the tip: lane
  `v7-w2-green-g3` (`ed1d6756c3`) and lane `v7-w2-marshal-q` (`960b700f89`).

## Findings

Each finding has a source and two dispositions: what happens to this instance (fix now, defer or accept), and what
prevents the next one. `kept:<name>` is a file in `~/.cache/pyforge-wave2-keep/`.

### What went well

1. **A separate reviewer measured every Story, by mutation, and found real defects.** Sources: mutants per review run from
   13 (139.12, `kept:review-marshal-p-139-12-19`) to 71 (139.11, `kept:review-marshal-h-139-11`), with 63 on 139.2 (42
   killed, 21 survived, 3 equivalent: `kept:review-marshal-e-139-2`), 44 on 139.9 and 33 on 139.6. What the method found
   that the builders' tests did not: four guards of the landing mark that survived removal (139.6), a re-run of
   `marshal land` that exited 4 (139.6), a write boundary widened from 14 memlogs to 31 (139.8), and two path escapes
   (finding 8). *Instance:* accept. *Prevention:* none needed; keep the practice.
2. **No lane added a failing test id without naming it.** Each build and each review compared failing ids start against
   end. Pairs, each from one lane on its own base and so not one series: the live half read 117 ids (86 failed, 31 errors)
   at the base of the 139.4 and 139.10 review, 99 to 71 across 139.2, 71 to 56 across 139.9, 55 to 49 across 139.21, and
   17 to 11 failed with 31 errors across integ-c (`kept:review-marshal-b-139-4-139-10`, `kept:review-marshal-e-139-2`,
   `kept:review-marshal-j-139-9`, `kept:review-marshal-q-139-21`, `kept:handback-integ-c-139-8-fix`). The new red ids were
   each named at their lane's end: the launcher's absence test, red until the removal (139.17, `kept:review-marshal-g-139-17`);
   the glob test's `[marshal]` case (139.8's code part, `kept:review-marshal-c-139-7-139-8`); three doctor live tests
   (139.14, handed to doctor's Story 83.10, `kept:review-marshal-n-139-14`); and two conda-forge-expert meta tests
   (139.18, a send-back, below). *Instance:* accept.
3. **The wave deleted what the move retired.** 139.14 removed 17 readers of the sprint status from the fleet scan (-652
   lines, `kept:handback-marshal-n-139-14`); 139.22 removed four modules and four test modules
   (`kept:handback-marshal-o-139-5-22`); 139.6 deleted 70 test functions with the code they pinned
   (`kept:handback-marshal-i-139-6-part1`). Net under `src/`: -1,390 lines. *Instance:* accept.
4. **Hand-backs said "claims, not facts", and the reviewers treated them so.** `kept:review-marshal-i-139-6` found the
   139.6 Result false for `deploy reconcile-completions`' promotion half; `kept:review-marshal-d-139-16` found a plan
   sentence about `uv` wrong. The review, not the builder, was the first measurement. *Instance:* accept.
5. **Cheap review findings were fixed in the wave, test first.** Examples: 139.9 DEFER 1 (the gate's plan lookup), 139.17
   DEFERs 1 and 4, 139.13 DEFER 2 (`kept:review-marshal-j-139-9`, `kept:review-marshal-g-139-17`,
   `kept:review-marshal-k-139-13`); 139.21 DEFERs 1, 2 and 4 each with a test red against the old source
   (`kept:handback-marshal-r-139-21-fixnow`); the re-review's new finding was fixed the same day by `f19a8fb109`. *Instance:*
   accept. This is the fix-now default.
6. **The operator-owned act stayed the operator's.** The hook denies any command naming the retired launcher; the build
   session left an absence test red for that one reason and said so, and named the commit message the removal would carry
   (`kept:handback-marshal-g-139-17`). The removal landed as `f4cb6e4ff6` under that message, and the absence test passes
   at the tip. *Instance:* accept.
7. **The kit came first.** Story 139.23 (the kit's ticket-tree builder) let later lanes restate fixtures seeded in the
   earlier store on a built store: 139.14's new fleet-scan test and 139.16's matrix modules run on kit stores
   (`kept:handback-marshal-n-139-14`, `kept:handback-marshal-d-139-16`). *Instance:* accept.

### What went wrong: the send-backs and their causes

Nine of the 22 Stories were sent back at least once; 13 passed their first separate review. For seven of the nine the fix
was re-reviewed (139.1 and 139.3 by one re-review of one fix lane); for two it was not (139.11, 139.22). Each row names
its cause.

| Story | What the review found | Cause | Source |
|---|---|---|---|
| 139.1, 139.3 | three new reads of two live tests fired none of their CI jobs, so one case of steward's trigger-map test was red; eight reader rules and the kit's behaviours had no test | a consumer of the change (the workflow's path filters) was outside the lane's bar; rules asserted by reading, not by a test | docs/dreams/pyforge-marshal.md:11872; `kept:handback-marshal-a2` |
| 139.6 | four guards survived removal; marking an already-done plan was `MRS-DISP-071`, where the retired promotion was idempotent; the wave mark journaled no intent and outcome pair; the Result said `deploy reconcile-completions` no longer touched the earlier store's spec, true for one half | untested guards; no second-run test; a plan sentence written ahead of the measurement | `kept:review-marshal-i-139-6` |
| 139.8 | the policy content's re-targeted memlog glob matched 31 memlogs where the old globs meant 14: a write boundary loosened (`fnmatch` `*` spans `/`) | a mechanical rewrite was judged by "each glob matches something", not by what else it matches | `kept:review-integ-b-139-8-15` |
| 139.11 | one count in the plan was wrong ("eleven" where the pins hold sixteen) | a plan sentence | `kept:review-marshal-h-139-11` |
| 139.16 | the plan said neither `pyforge-ci` nor `pyforge-marshal` carries `uv`; `pyforge-ci` does; four mutants survived | a plan sentence; untested rules | `kept:review-marshal-d-139-16` |
| 139.18 | two conda-forge-expert meta tests red because the scan now counts `not-started`; 47 percent of the real tree's done tickets read "no merge seen"; the fleet text grew by 1,116 lines | a consumer outside the lane's bar; a real-tree measure absent from a bar run on small kit stores | `kept:review-marshal-m-139-18` |
| 139.19 | the citation check exited 1 with 47 new rows; the lead's decision to write 29 derived rows was unsound; `--repair` rewrote the plan's own text | a lead decision not read against its source; the check not run over the plan that quotes the forms | `kept:review-marshal-p-139-12-19` |
| 139.22 | a third mypy override still named the removed `cli.planning` module | one edge of a deletion outside the Story's Surface | `kept:review-marshal-o-139-5-22` |

8. **Two path escapes in one module were found by review, not by the builder's tests.** Sources: `kept:review-marshal-q-139-21`
   DEFER 4 (`cli/adapters.py:918`, `_remove_recorded_links` joined a recorded link name unchecked; `../../outside-link`
   removed a symlink outside the tree); `kept:rereview-marshal-r-139-21` DEFER A (`:604`, a manifest tree key joined to
   the home unbounded). The first was fixed test first in `c720f94352`; the second by the lead's `f19a8fb109`. The
   builder tested names it wrote itself. *Instance:* fixed. *Prevention:* action item 8, an audit of other joins of a
   recorded name onto a root.
9. **Plan Results stated counts and facts nobody measured at the close.** Sources: 139.16 reading 1 (`uv`), 139.11
   "eleven", 139.6's `deploy` sentence, 139.2's "every launch test asserts no `mark` call" (false for three of nine,
   `kept:review-marshal-e-139-2`), 139.12's "Root handoffs: none" (false, `kept:review-marshal-p-139-12-19` D2). Five
   Stories, five false sentences, each caught by a reviewer. *Instance:* each corrected at its close. *Prevention:*
   action item 7.
10. **Guards were asserted by the Then, not one by one.** Sources: 139.6 SB1 (four guards), 139.16 (four mutants), 139.1
    and 139.3 (eight reader rules), 139.18 (`--project` scoping, M05), 139.9 (nine survivors, `kept:review-marshal-j-139-9`).
    *Instance:* each given a test in its fix round. *Prevention:* action item 8.
11. **A second run was never tried.** Source: `kept:review-marshal-i-139-6` SB2; fixed in `d9d462149c` with five tests
    (`kept:handback-marshal-i-139-6-fix`). A verb whose write turns one-shot after being idempotent needs a test that
    runs it twice. *Prevention:* action item 8.
12. **The lead's own decision was the error in 139.19.** Source: `kept:review-marshal-p-139-12-19` F2 and
    `kept:rereview-marshal-p-139-19`. The decision asked for 29 rows derived from steward's remode table; 14 of the 18
    qualified forms were derivable, and adding forms to `cited_as` would have made the fold's `--repair` rewrite dated
    records (the fold script, lines 1344-1375). It was corrected by a new `dated_forms` key. *Instance:* fixed.
    *Prevention:* action item 7 (a decision that asks for derived rows names the derivation and the expected count).
13. **Two fix rounds were not re-read.** Sources: 139.11 (a text fix, the reviewer advised no code re-review) and 139.22
    (three lines the review named, applied at the landing with the reviewer's check, `4349a66ada`;
    docs/dreams/pyforge-marshal.md:12281). The 2026-12-06 retro asked that a fix after a FAIL be re-read first. *Instance:*
    accept; both were decisions of the lead, recorded as such. *Prevention:* none; the carried lesson stands.
14. **Process slips, each caught.** A reviewer ran `pkill -f` on a pytest pattern and may have signalled another lane's
    run (`kept:review-marshal-h-139-11`, "PROCESS"); a builder typed the retired launcher's name before the hook stopped
    it (`kept:handback-marshal-g-139-17`); the red logs of 139.12 and 139.19 were lost (`kept:handback-marshal-p-139-12-19`).
    *Instance:* accept; the briefs now forbid pattern kills and the hook held. *Prevention:* action item 11.

### What the wave leaves behind

15. **The CI trigger map is red at the tip, and every lane left it for the integration change.** Sources: steward's
    `tests/meta/test_station_tests_trigger_map.py` run on the tip: 7 failed, 62 passed. The handoff check lists 33
    problems, 19 of them marshal's: 18 `marshal_live` modules and `test_bmad_loop_status_vocabulary.py` are undeclared, and
    `test_chain_regen_live_tree.py` is declared though it hands no root (139.22 retired it). Four reads of the marshal job
    fire no job: `_bmad/config.toml`, `_bmad/custom/config.toml`, `_bmad/scripts/render_skill.py` (from 139.10's
    `test_dispatch_project_root.py` and `test_dispatch_worktree_project_root.py`) and the scribe initiative folder (from
    139.8's `test_policy_home.py`). Nine of the undeclared modules are ones the hand-backs named for the integration change
    (139.5, 139.6, 139.9, 139.11, 139.12, 139.17: `kept:handback-marshal-j-139-9`, `kept:review-marshal-h-139-11` D8,
    `kept:handback-marshal-g-139-17`, `kept:handback-marshal-o-139-5-22`, `kept:handback-marshal-i-139-6-part1`,
    `kept:review-marshal-p-139-12-19` D2). The map was already red at the base (4 failed at the 139.23 review,
    `kept:review-kit-139-23`; "same 8 ids" in the 139.9 and 139.17 hand-backs); it reads 7 failed now. While a live-tree
    test's reads are undeclared, a change to the files it reads does not fire the job that runs it. *Instance:* defer to the
    wave 2 integration change (action item 2). *Prevention:* action item 9.
16. **Readers of the earlier store remain in the dispatch path.** Sources: `cli/dispatch.py:2535` and `:2680` still call
    `resolve_story_spec_path`, which returns `None` for every ticket (this session called it at the tip for 139.1,
    139.20, 87.17 and 28.31), so the overlap guard `MRS-DISP-034` (`:2553`) cannot fire on a ticket in flight; marshal's
    own policy sets `max_parallel` to 2 (`kept:review-marshal-e-139-2` DEFER 3, medium). The drain keeps a fallback to
    the earlier store's ledger (`_station_ledger_statuses`, `cli/dispatch.py:4797`; `_parse_sprint_ledger_statuses`
    imported from `cli/land.py` at `:202`), which 139.5's Then did not reach; its Story and a core Story for
    `TicketRow.notes` were queued for the wave's close and are not minted (Epic 139 still has 23 entries;
    docs/dreams/pyforge-marshal.md:15724). Deploy's `promote`, `recover-spec` and `refresh-feed` still read or write the
    earlier store's place (`cli/deploy.py:750, :1093, :1395, :3592` and `dispatch_land.py:590, :661`, as
    `kept:review-marshal-i-139-6` read them): the Story queued for them is not minted either (Epic 139's breakdown holds
    the same 23 entries, and neither the initiative's nor Epic 139's `tickets.toml` names `refresh-feed` or
    `recover-spec`). By the Epic's own count, marshal's `src/` named the earlier store in 70 files on 2026-12-10; it
    names it in 54 now (258 occurrences). *Instance:* defer (action item 4). *Prevention:* none beyond the queue.
17. **Two plans do not name the capabilities their entries cover.** Source: `tickets.py trace` (evidence block):
    139.2 lacks MARSHL-CAP-229; 139.12 lacks MARSHL-CAP-300 and MARSHL-CAP-301. The epic's boundary says passing the trace
    is Epic 140's, after the merge. *Instance:* accept; owner Story 140.2 (blocked). *Prevention:* none.
18. **The factory docs are two CFE releases behind.** Source: `bmad-drift` at the tip, exit 0 with two `surface-changed`
    warnings: baseline 8.109.0, live 8.110.4; `gotcha_max` 131, live 132. Stories 25.8 and 25.9 were this cadence; no
    Story of Epic 139 re-grounds them. *Instance:* defer (action item 5). *Prevention:* none proposed.
19. **Three of the eight architecture decisions that read false have no amendment text, and two have it only in a kept
    file.** Source: `git show 27fee004d5` (lane green-g3), the architecture spine's section "Currency reconciliation —
    2026-12-17": AD-23, AD-38 and AD-72 read false against the code; AD-11, AD-29, AD-36 and AD-42 are touched and read
    false in one sentence each; AD-12 is touched by 139.21 and the section names no false sentence for it. Where the
    proposed wording is, by this session's search: AD-23 and AD-38 in the 139.4 plan (lines 236 and 241); AD-72 in the
    139.14 plan (line 207; the review judged it true, `kept:review-marshal-n-139-14`); AD-11 and AD-36 in
    `kept:lead-texts-marshal-g-139-17`, items 6 and 7 (the g3 section reads them as in no kept file; they are there);
    AD-12 only in a hand-back message that was not kept (139.21 plan, line 288); AD-29 and AD-42 nowhere: the 139.6 plan
    says only "AD-29 and AD-42 amended by this Story's change" (lines 116-117). *Instance:* defer to the spec-text pass
    (action item 3). *Prevention:* action item 3 asks that a hand-back's amendment text be written to a kept file.
20. **The deferral volume is high and its count is not settled.** Sources: the 22 plans hold 138 deferred rows (32 medium,
    95 low, 11 minor or unrated); g3's intake wrote 113 ledger rows with ids `DW-marshal-139-*` (112 open, 20 medium).
    The two counts were not reconciled here; one cause may be rows that belong to other initiatives' ledgers (the subject
    of g3's commit `deba38b7ba` names five initiatives' ledgers). Medium rows with no owner named: 1,043 done tickets still read
    "no merge seen on main" in `marshal status` (docs/dreams/pyforge-marshal.md:12188, `kept:handback-marshal-m-139-18-fix`).
    *Instance:* accept; `deferred-work-check` is g3's. *Prevention:* none.

## Behavior verification

Run 2026-12-17 in this worktree, at the tip of the wave branch. Each verdict comes from an exit code or a pytest summary
line. The marshal environment is not installed in this worktree, so the two halves of the station's suite were not run.

- **A slice of Epic 139's tests**, in the guild interpreter from the package directory: exit 0, 136 passed (eight
  modules), and exit 0, 27 passed (five modules, the launcher's absence test among them). They cover the status table,
  the ticket readers, `needs:`, the plan mark, the parked homes, the landing and literal pins, the policy-glob guard,
  the retired verb and the probe contract.
- **The two halves of the marshal suite** were last measured by the lanes. Package half: 7 failing ids, all in
  `test_dispatch_cfe_commit`, at the first review of the wave (`kept:review-marshal-b-139-4-139-10`), and 0 failing at the
  end of the last marshal fix lane (`kept:handback-marshal-r-139-21-fixnow`, unit and meta 0, second half 0). Live half:
  48 failing ids there, and 11 failed with 31 errors at integ-c's end (`kept:handback-integ-c-139-8-fix`). Cited, not
  measured here; the lanes ran on different bases.
- **`tickets.py status`**: Epic 139 22 done, 1 planned; `ready_entries [139.20]`. **`tickets.py trace`**: exit 0, not clean
  (finding 17).
- **Steward's trigger-map test**: 7 failed (finding 15).
- **`bmad-drift`**: exit 0 with two warnings (finding 18).
- **Citation and path checks before this file**: `scripts/ad_citation_check.py` exit 0;
  `scripts/canonical_names_check.py` exit 1 with one finding that is not this file's:
  `src/shared/packages/pyforge-steward/tests/unit/test_preflight_prove_row_plants.py:14` holds the earlier store's name
  in a planted path (the tip's own commit `fcff8f198e`). This file sits under a `retros` folder and the store, which the
  check never reads.
- **Sweep before this file**: exit 1 for `pyforge-marshal` (evidence block).
- **Sweep with this file, on the tip alone**: exit 1 for `pyforge-marshal`; the `feeds code->retro` row is gone, and three
  rows remain: `feeds spec->prd` and `behind-code` on the PRD and the spine, which lane `v7-w2-green-g3` reconciles
  (`27fee004d5`).
- **Sweep with this file, on a scratch merge of this commit and `v7-w2-green-g3`, committed** (a throwaway worktree, since
  removed): `chain_currency_sweep_check.py --project pyforge-marshal` exit 0,
  no finding; the whole sweep exit 0, all eight stations current. On the same merge left uncommitted the four other
  stations read `feeds arch->epics`, because an uncommitted epic file is dated by its last commit; commit before reading.
- **Not exercised:** a real dispatch, drain, land, deploy, refresh, preflight or loop (every lane's brief forbids them); the
  marshal suite's two halves; `detectors-ci` and `pr-preflight` (outside this run's brief); the wave pull request's CI.

## Previous-retro follow-through

The 2026-12-06 retro's verdict was **accepted-with-open-items** for Stories 25.8, 25.9, 136.8 and 136.9. It wrote no
`action_items` to a ledger, so the selectors below are its table rows. Nothing is written here.

| # (2026-12-06) | State on 2026-12-17 | Evidence | Proposed status |
|---|---|---|---|
| 1 Independent review of Story 1.13 before done | landed | the plan's change log, line 158: review of `1f218694be`, nothing blocking, fixes listed; merged as `b8b48bc726` | done |
| 2 Fix four things before 1.13 merges (key, comments, probe `--project`, surface and AC2) | landed | same change log lines 158 and 164; `tickets.py status` lists ticket 1.13 `done` | done |
| 3 A meta-test parsing every bmad-loop argv marshal builds | no evidence found | the tests that name the installed parser are `tests/meta/test_probe_json_contract.py` and `tests/unit/test_bmad_loop_status_vocabulary.py` only | none; carried (action item 6) |
| 4 Retro Epic 136 once 136.3, 136.5, 136.6 land | not due | the three read `blocked` (`tickets.py status`) | none |
| 5 `done` only after the last review passes; a fix after a FAIL is re-read | followed with two accepted exceptions | for seven of the nine sent-back Stories the fix was re-reviewed; 139.11 and 139.22 not (finding 13) | none (a standing lesson) |
| 6 A range lift greps the old range | not due | no bmad-loop range moved in Epic 139 | none |
| 7 Record `<0.14` in the dossier and the BMAD v7 knowledge base | dossier landed; knowledge base unread | `docs-site/src/content/dossier/dossier.yml:1160` reads `>=0.11.0,<0.14`; a dated addendum landed in `f98caf7da3`, and whether it names the range was not read | none |
| 8 Find 135.1's Step 4 review result | no evidence found | not touched in the window | none; carried |
| 9 Decide whether `ad-citation-check` scans `django-*` portals | no evidence found | `scripts/ad_citation_check.py:605` still states the exclusion; the file changed in the window (`84f69c8800`, `fb2b7f3a2f`) without a decision on it | none; carried |
| 10 Mint-time listing of open rows whose `location:` a Surface names | no evidence found | no commit subject names such a check | none; carried |

The last retro's open question on Story 1.13's `--project` is answered: the probe passes `--project <loop home>` and its
test asserts it (the plan's line 158).

## Strategy convergence

Under the Unifying Strategy, marshal turns a Dream into a measured build. This wave moved marshal from reading the
earlier tree of files and ledgers to reading one store through one resolver and one reader (139.1), with one status
table (139.11), one write into the tree (the plan mark of 139.6) and the loop homes parked by name (139.7). The move is
not finished for marshal: the skill and persona (139.20), the trigger map (finding 15) and the earlier store's readers
left in dispatch (finding 16) are open, and the wave is not on `main`.

## Action items

All are proposed; this retrospective applies none of them. "Lead" is the lead session of the move.

| # | Action | Owner | Kind |
|---|---|---|---|
| 1 | Build Story 139.20. Every Story it waits on is done (`ready_entries [139.20]`); steward 164.2, 164.7, 164.9 and 165.4 are done. Partial work is on `v7-w2-marshal-q` (`b1c5af695a`, `ef9386add5`, `bd35bb08db`, `4ba8989380`, `960b700f89`), not on the tip. What remains: the `skf-update-skill` rebuild and `skf-export-skill`, the skill brief's contract path, the memlog and resolve prose and six `idmap` signatures, the `[SRC]` and `[AST]` citations, `bmad-estate-check` (scribe's `catalog.py:84` reads the earlier store's path, medium), and the compiled skill's guard entries (`kept:handback-marshal-q-139-21-20`). A separate session reviews it. | marshal (a build session; the lead assigns) | remediation |
| 2 | Declare the wave's trigger-map entries: the 18 `marshal_live` modules and `test_bmad_loop_status_vocabulary.py`, drop the stale `test_chain_regen_live_tree.py` row, make the four marshal reads fire the marshal job, and settle the other stations' 14 handoff problems and 10 unfired reads in the same test (finding 15). | lead (the wave 2 integration change), with steward as owner of the map | remediation |
| 3 | The spec-text pass: render the amendments of AD-23, AD-38, AD-72, AD-11, AD-36 from the texts named in finding 19; re-derive AD-12, AD-29 and AD-42, which have none; each through `bmad-agent-po`, recording the decision on marshal's memlog first, never a hand edit of a requirement line. The same pass carries the capability success sentences the closes left waiting (CAP-277, CAP-81, CAP-6's wording, `integration-layers.md`). A hand-back's proposed text goes to a kept file. | lead; the operator approves each render | spec reconciliation |
| 4 | Mint, on the execution branch only, the queued Stories: deploy's spec promotion, `recover-spec` and `refresh-feed`; the drain's fallback to the earlier store's ledger with `_parse_sprint_ledger_statuses` and the overlap guard of `cli/dispatch.py:2535` and `:2680`; a core Story for `TicketRow.notes`. No new Epic or Story lands on `main` under the freeze. | lead (planning) | planning |
| 5 | Re-ground marshal's living factory docs to conda-forge-expert 8.110.4 and re-stamp the drift baseline (finding 18). | marshal | follow-up |
| 6 | Add the meta-test that parses every bmad-loop argv marshal builds through the installed parser and asserts flags and project. Carried from 2026-12-06 item 3. | marshal | tooling |
| 7 | A plan's Result states a count or a fact only after measuring it in the closing run, and names the command; a lead decision that asks for derived rows names the derivation and the count it expects (findings 9 and 12). | lead (build and review briefs) | process lesson |
| 8 | Each guard a Story adds gets a test that is red with the guard removed; a verb that stops being idempotent gets a second-run test; a bar for a Story that edits `scripts/` or a path a workflow's filter names runs the jobs that filter fires (findings 8, 10, 11 and the 139.1, 139.3, 139.18 rows). Audit the other joins of a recorded or manifest-supplied name onto a root in marshal (seed state, the kit, adapters) for the bare-name check that `c720f94352` added. | marshal (story authors); lead (briefs) | process lesson and tooling |
| 9 | Make a new live-tree test declare its root handoff in the same change that adds it, so the trigger map is not a deferral (finding 15). | steward (trigger map), lead (briefs) | process lesson |
| 10 | Retro Epic 139 once Story 139.20 is done: run `bmad-retrospective` on the epic folder. This document is not it. | marshal | follow-up |
| 11 | Write red-first logs beside the hand-back in the kept folder, not in a session scratch folder (finding 14). | lead (hand-back convention) | process lesson |
| 12 | Carried and unowned: retro Epic 136 once 136.3, 136.5, 136.6 land or are descoped; find 135.1's Step 4 review; decide on `django-*` portals in `ad-citation-check`; a mint-time listing of open rows by Surface; the 1,043 done tickets that read "no merge seen" (owner or accept). | marshal; the owner of one-chain-per-station for the citation question; doctor or steward for the mint-time listing | follow-up |

## Open state

- **Story 139.20 is not done.** Status `planned`, no plan file, ready to build. Epic 139 therefore stays `in-progress`.
- **Eight architecture decisions read false against the code:** AD-23, AD-38, AD-72, AD-11, AD-12, AD-29, AD-36 and AD-42
  (source: `kept:handback-green-g3` and the g3 architecture section). None is amended. Finding 19 names where each one's
  text is, and where it is not.
- **Unminted queued Stories** (action item 4); the trigger map (item 2); the factory docs (item 5).
- **Not on the tip:** lane `v7-w2-green-g3`, which holds the PRD and architecture reconciliation and the deferral intake,
  and lane `v7-w2-marshal-q`, which holds 139.20's partial work. This file clears marshal's `code->retro` edge on its own;
  the sweep for marshal reads exit 0 only once `v7-w2-green-g3` is also merged (Behavior verification).
- **Pre-existing red, not this file's:** `scripts/canonical_names_check.py` names
  `src/shared/packages/pyforge-steward/tests/unit/test_preflight_prove_row_plants.py:14`, from the tip's own commit.

## Acceptance verdict

**Verdict: a wave record, not an epic acceptance.** Machine verdict by the skill's rule for Epic 139, were it asked:
**rejected**, since `pending_tickets` is `[139.20]`; no human decision overrides it, and this document renders none.

What the record holds, with its evidence:

- Twenty-two Stories read `done` in the store (`tickets.py status`), each after a separate review whose findings are
  recorded above. Nine were sent back once; seven of the nine fix rounds were re-read.
- The two halves of the marshal suite were not re-run here. The slice that was run passes (163 tests).
- Findings 15 to 20 are open and tracked in the action items. None of them is a defect in a Story's own acceptance
  criteria as its review judged them.

Epic 136 and Epic 140 are not judged. Story 1.13 is covered only in the follow-through table.

## Open questions

- Should the lead's wave 2 integration change be one change or one per class of leftover (trigger map, earlier store's
  readers, the queued Stories)? Many deferrals and hand-backs name it as their owner (finding 15 and the Dream entries
  of 2026-12-12).
- Was the g3 section's statement that AD-11 and AD-36's wording is in no kept file written without reading
  `kept:lead-texts-marshal-g-139-17`? If so, the other four ADs' wording may also be somewhere not searched.
- The 138 plan deferrals and the 113 ledger rows are not reconciled (finding 20).
- Was Story 135.1's Step 4 review run? Carried from 2026-12-04.

## Assumptions

- The window starts at `b8b48bc726`, the merge of Story 1.13 into `main` on 2026-12-06, and ends at the wave tip
  `fcff8f198e`. The 2026-12-06 retro was written on a branch before that merge.
- `epics: []` and `verdict: wave-record` are this file's frontmatter choices under the lead's instruction ("a wave record,
  not an epic acceptance"). The retrospective skill's own values are `accepted`, `accepted-with-open-items` and
  `rejected`; no script in the tree reads this key (a search of `scripts/fleet_scan.py` and
  `scripts/chain_currency_sweep_check.py` finds none), and the sweep reads the retro stage by its `updated:` date.
- The kept hand-backs and reviews are the build and review sessions' written records. A claim sourced only to a hand-back
  is a claim; a claim sourced to a review is that reviewer's measurement; neither was re-run here unless the Behavior
  verification says so.
- The EGM drift stage (the activation append step in `_bmad/custom/bmad-retrospective.toml`) was skipped:
  `pyforge.marshal.egm_retro_drift` defaults to `off` (`src/platform/config/flags.json:203`), and every overlay in
  `flag-overlays.json` sets it `off` (lines 15, 126, 237).
- `bmad-review` was not invoked: this run writes one file. The diff-scope review is the reading of the kept reviews and the
  plans, plus the runs above. The code lenses were not re-run hunk by hunk over any Story; each had a separate review.
- The numbers of the nine "sent back" Stories count 139.1 and 139.3 as two, 139.8 for its policy content, and 139.11 and
  139.22 for text or mechanical findings. A different reading of "sent back" moves the count by at most two.
- No `--set-action-status` transition was written, no ledger, feed, deferred row or memory was touched, and nothing was
  pushed. The document lives under `retros/` in marshal's initiative folder, the retro stage the chain-currency sweep reads.
