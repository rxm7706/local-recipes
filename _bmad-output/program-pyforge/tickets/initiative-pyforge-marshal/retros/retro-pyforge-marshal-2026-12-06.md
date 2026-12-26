---
title: 'pyforge-marshal — Retrospective (2026-12-06: Stories 25.8, 25.9, 136.8 and 136.9 on origin/main, and Story 1.13 on its branch, the bmad-loop cap lifted below 0.14)'
project: pyforge-marshal
created: '2026-12-06'
updated: '2026-12-06'
epics: [25]
date: '2026-12-06'
verdict: accepted-with-open-items
criteria: declared
headless: true
scope: 'Every marshal story landed on origin/main since the 2026-12-04 retro: Stories 25.8 and 25.9 of Epic 25, and Stories 136.8 and 136.9 of Epic 136. Epic 136 is not judged: its Stories 136.3, 136.5 and 136.6 are blocked. Also marshal Story 1.13 on branch bmad-loop-cap-0-14-2026-12-06 (1f218694be, not yet on origin/main, spec status in-progress), reviewed as branch work and not part of the verdict. The window was taken from git, not from the invocation: the invocation named 25.8, 25.9 and 1.13, and the git log adds 136.8 and 136.9. Written by bmad-retrospective, headless, by a reviewer who did not implement any of these stories. Purpose: commit 1f218694be moves src/shared/packages/pyforge-marshal/pyproject.toml, the file chain_currency_sweep_check.py dates marshal''s code stage by, so the code->retro edge needs a retro newer than 2026-12-04.'
evidence:
  - 'range 78197a4361..HEAD (78197a4361 is the first-parent merge on origin/main, Merge pyforge-steward/162-1 into main, that landed the 2026-12-04 retro in aa2876f33e; HEAD 1f218694be): 315 commits, 41 merges, 31 measured on the first-parent spine. Command: uv run --no-cache .claude/skills/bmad-retrospective/scripts/git_evidence.py --repo <worktree> --range 78197a4361..HEAD --stories 25.8,25.9,136.8,136.9,1.13; output kept in the session scratch folder'
  - 'story commits: a4bca1ff62, 51918d5d28, 473b56eb7f, 5455581b18, b4007e872b, e12553cc94 and ff8111bc80 (25.8); e6513e1087, f6ae3e3c41, 32d578df6d and e477177541 (25.9); 1070a7498d, 50c846cbac and 023d909ba0 (136.8); ba46c08744 and 173106cc84 (136.9); bcdf088c84, 6cc961a218 and 1ca45d0dd0 (136.8 and 136.9); 1f218694be (1.13). Source: git log 78197a4361..HEAD over src/shared/packages/pyforge-marshal and the marshal planning folder, and git_evidence.py commit attribution'
  - 'landing merges (the first first-parent merge on origin/main that contains each story commit, by git merge-base --is-ancestor): e0be51b02b (136.8 and 136.9, PR #2518, bmad-v7-addendum-2026-12-06, with steward Stories 100.8 to 100.14), 2082d575c4 (25.8, PR #2520, Merge pyforge-marshal/25-8 into main), 26829a6c5b (25.9, PR #2522, Merge pyforge-doctor/21-17 into main); 1.13 unmerged'
  - 'uv run --no-cache .claude/skills/bmad-retrospective/scripts/sprint_status.py detect-epic --file <tracked ledger> --epic N: N=25 story_count 9, pending []; N=136 story_count 9, pending 136-3, 136-5, 136-6; N=1 story_count 12, pending [] (the ledger carries no 1-13 key, finding 1)'
  - 'TMPDIR=$HOME/.cache/pyforge-preflight-tmp PYTHONDONTWRITEBYTECODE=1 pixi run --frozen -e pyforge-marshal python -m pytest -p no:cacheprovider, with the package-half and live-half selections of the pyforge-marshal-test and pyforge-marshal-live-test tasks and no --cov (so nothing is written to .steward/coverage): package half exit 0, 14092 passed, 17 skipped, then exit 0, 27 passed, 4 skipped; live half exit 0, 530 passed. The environment carries bmad-loop 0.12.0'
  - 'in-memory mutation probes (pytest plugins under the session scratch folder, -p <plugin>, no file in the tree edited): FR-52 constants put back to <0.13 turn 5 of the 6 moved or new boundary tests and test_manifest_sync red; widened to <0.15 they turn the sixth red; adapter_probe sending the pre-1.13 --cli argv turns test_adapter_probe_argv_parses_under_the_installed_bmad_loop red with SystemExit: 2'
  - 'pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources chain-completeness --json: exit 2 (the doctor findings exit); story-without-ledger-key FAIL, project pyforge-marshal, status 1-13, remedy "add them to pyforge-marshal''s Tier-3 feed, then the hand ledger sync"'
  - 'pixi run --frozen -e pyforge-guild python scripts/chain_currency_sweep_check.py --project pyforge-marshal --json before this file: exit 0, no findings (scripts/fleet_scan.py:2265 _FEEDS_GRACE_DAYS = 2, and 2026-12-06 is two days after 2026-12-04)'
  - 'pixi run --frozen -e pyforge-guild bmad-drift-check: exit 0, no surface-changed line; spec-surface-check: exit 0 (every tracked file governed or allowlisted; no drift); deferred-work-check: exit 0; dream-chain-check: exit 0'
  - 'Story 136.8 AC3 probe (the spec''s own command, read-only, .pixi/envs/pyforge-guild/bin/python): exit 0, 8 homes, none failing; each home''s _bmad-output/implementation-artifacts reads projects/<slug>/implementation-artifacts'
  - 'branch re-read at 6d73532be7 (committed by another session during this run): grep of the package pyproject.toml, pixi.toml, dossier.yml:1148, harness_bmadloop.py:1648 and the 1.13 spec; pytest test_probe_json_contract.py and test_manifest_sync.py exit 0, 6 passed; chain-completeness --json exit 2, still story-without-ledger-key 1-13'
  - 'argv probes against the installed bmad-loop 0.12.0 parser (bmad_loop.cli.main with the handler or _configure_mux stubbed, so no handler ran): probe-adapter --cli claude --json -> SystemExit(2); probe-adapter claude --json parses, with --project "." resolved to the caller''s directory; the run, attach, stop, resume, status and list shapes marshal builds all parse'
---

# pyforge-marshal — Retrospective, Stories 25.8, 25.9, 136.8 and 136.9, and Story 1.13 on its branch (2026-12-06)

## Epic summary

- **Stories and epics.** Four stories landed on `origin/main` in the window, and one is on this branch:
  - **25.8** (*The living factory docs are re-grounded and the drift baseline is stamped after the reconcile*, docs,
    `tickets.toml:4332`): the eleven living factory documents follow conda-forge-expert v8.108.0, and the drift baseline is
    stamped after the reconcile. Four independent review rounds; the first three returned FAIL.
  - **25.9** (*The living factory docs follow conda-forge-expert v8.109.0*, docs, `tickets.toml:4350`): the next CFE
    release, carried in doctor Story 21.17's PR.
  - **136.8** (*marshal init provisions the top-level implementation-artifacts link*, fix, `tickets.toml:12712`): `init`
    writes `_bmad-output/implementation-artifacts`, refuses a foreign or unshaped link and never replaces real content.
    It closes `DW-1-5-12` and, with the operator's eight `marshal init` runs, steward's `DW-steward-100-9`.
  - **136.9** (*marshal preflight checks a loop home without writing*, fix, `tickets.toml:12728`): `marshal preflight
    --check` gives its verdict, starts no declared MCP server and writes nothing.
  - **1.13** (*Marshal admits bmad-loop 0.13 and caps the harness below 0.14*, fix, `tickets.toml:454`, branch only): the
    range moves to `>=0.11.0,<0.14` in `pyproject.toml:37`, the package `pixi.toml:42` and the FR-52 constants
    (`adapters/harness_bmadloop.py:1142-1143`). `adapter_probe` passes the CLI as a positional. The probe contract
    guard pins its key set per minor. The estate floor stays `>=0.12.0`, and `pixi.lock` still resolves bmad-loop
    0.12.0 for every environment that resolved it before (the per-build counts of `bmad-loop-0.12.0` and
    `bmad-loop-0.13.2` entries are equal at `1f218694be^` and `1f218694be`).
- **Status.** On the tracked ledger, `25-8` and `25-9` read `done` (lines 258 and 259), and so do `136-8` and `136-9`
  (lines 177 and 178). `epic-25` reads `done` (line 718), and `epic-136` reads `in-progress` (line 688). `136-3`,
  `136-5` and `136-6` read `blocked` (lines 172, 174, 175). Each of the four landed specs reads `status: 'done'`. Story
  1.13's spec reads `status: 'in-progress'` (line 5), and the ledger has no key for it (finding 1).
- **Landing.** Every landed story is on `origin/main` (`ac25cdeed9`), by `git merge-base --is-ancestor`. The
  evidence block names each landing merge. Story 1.13 is one commit, `1f218694be`, ahead of `origin/main`.
- **The branch moved while this run was writing.** Another session committed `329510543a` and `6d73532be7` on top
  of `1f218694be` ("marshal Story 1.13: the review's findings are fixed"). The findings below are measured at
  `1f218694be`. A re-read at `6d73532be7` shows:
  - Fixed there: findings 2, 4, 5 and 7, and the dossier half of finding 3. `pyproject.toml:28` and the package
    `pixi.toml:42` carry a 2026-12-06 line. `dossier.yml:1148` reads `<0.14`. The spec's `surface:` lists marshal's
    deferred-work ledger (line 23). The probe argv passes `--project` (`harness_bmadloop.py:1648`), and its test
    asserts it (`test_probe_json_contract.py:144`). `test_probe_json_contract.py` and `test_manifest_sync.py` exit 0
    (6 passed).
  - Finding 8 is answered: the spec reads `in-review` with a review line (line 157). That review is the
    implementation session's own record, not this retro's.
  - **Finding 1 still stands.** The ledger has no `1-13` key, and `chain-completeness` still exits 2 with
    `story-without-ledger-key` for `1-13`.
- **Evidence inventory.** Available: `tickets.toml`, the five story specs, the tracked ledger, marshal's Spec and memlog,
  both deferred-work ledgers, the commits and merges, PRs #2518, #2520 and #2522 (each with no GitHub review and no
  comment, by `gh pr list --json reviews,comments`), `git_evidence.py` output, and this session's runs. Missing: the
  build and review agents' session logs. So process lessons come only from the specs, the commits, the PRs and the
  memlog.

## Findings

Each finding has a source and two dispositions: what happens to this instance (fix now, defer or accept), and what
prevents the next one.

### Spec-to-implementation reconciliation

1. **Story 1.13 has no ledger key, though `tickets.toml` says it went through the feed.** Sources:
   - `tickets.toml:16` reads "key 1-13 through the Tier-3 feed and the hand ledger sync".
   - The tracked ledger has no `1-13-` line. `epic-1` still reads `done` (line 606). `tickets.toml` holds 590
     `### Story N.M` headings against the ledger's 589 story keys, where `1f218694be^` held 589 and 589.
   - `chain-completeness` reports `story-without-ledger-key: fail` for `pyforge-marshal`, status `1-13` (evidence
     block). It is a repo-scope row of `detectors-ci` (`scripts/detectors.py:288`, and `scope_for` returns `repo`).
     Story 1.13's own Verification expects `detectors-ci` to exit 0 (spec line 149), so the merge bar is expected red
     on this branch. `detectors-ci` itself was not run here.
   - `detect-epic --epic 1` returns `story_count: 12` and no pending story: the completeness gate cannot see 1.13 at
     all.

   *Instance:* fix before merge. Write the key to marshal's Tier-3 feed and run the hand ledger sync; never hand-edit
   the ledger (AGENTS.md § Policy). *Prevention:* a mint commit runs `chain-completeness-check` before it is made.
2. **The pin moved, and the comment beside it did not.** Sources: `pyproject.toml:25-27` and `pixi.toml:40-41` end
   their history at "2026-09-26: cap widened <0.12 -> <0.13", directly above a pin that reads `<0.14`
   (`pyproject.toml:37`, `pixi.toml:42`). `pixi.toml:38` still says the matching entry explains "why the range is
   >=0.11.0,<0.12". The root `pixi.toml` comment was updated (1.13 diff at `pixi.toml:759`). The 2026-12-04 retro's
   finding 3 was the same shape: a range lift left an older range in a comment. Its prevention was "a range lift greps
   the repository for the old range string before close". *Instance:* fix before merge. Add a dated 2026-12-06 line to
   both package files, naming Story 1.13, bmad-loop 0.13.2 and `DW-steward-100-15-2`. Reword `pixi.toml:38` to point
   at the current range. *Prevention:* carry the grep lesson (action item 6).
3. **Two dated records outside the surface still state `<0.13`.** Sources:
   - `docs-site/src/content/dossier/dossier.yml:1148`: "the declared range is `>=0.11.0,<0.13`". Its marshal section
     reads `measured: '2026-11-26'` (line 937). The file's header (lines 6 to 8) dates a station section by the day it
     was last read.
   - `.claude/docs/bmad-v7-knowledge-base.md:724` and `:1150` state the `<0.13` range. `:797` is an unticked item,
     "marshal's `<0.13` ceiling lifted", that this branch meets. The file calls itself "a dated snapshot. It is not
     revised in place" (header line 9).

   *Instance:* accept both as dated records. Propose that herald's next read of the marshal section and a scribe
   addendum to the knowledge base record the new range (action item 7). *Prevention:* none beyond item 6's grep.
4. **Story 1.13's `surface:` and its diff disagree in three places.** Source: spec lines 9 to 31 against
   `git diff --name-only 1f218694be^ 1f218694be`:
   - `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/deferred-work-ledger.md` changed (+11, the
     `DW-marshal-1-13` row) and is listed only under `context:` (line 36).
   - The tracked ledger (line 29) is listed and unchanged; that is finding 1.
   - `test-architecture.md` (line 30) is listed and unchanged. It states no bmad-loop range (`grep` of the file
     finds none).

   `spec-surface-check` exits 0, so no gate reads this. *Instance:* fix before merge (low): add marshal's
   deferred-work ledger to `surface:`. *Prevention:* none.
5. **AC2 says each moved test fails at `<0.13`; one of six does not.** Source: spec line 134 ("Each new or moved test
   fails with the constants at `<0.13`"). The mutation probe (evidence block) puts the constants back to `<0.13`. Five
   of the six moved or new tests fail. `test_harness_version_in_range_false_for_same_major_out_of_minor_range`
   (0.14.0 out of range) passes; it fails only when the cap widens to `<0.15`. The Measured table's "the five moved or
   new boundary tests" (line 120) is the accurate count. *Instance:* fix before merge (low): reword AC2, or note that
   the sixth guards the upper side. *Prevention:* none.

### Story boundaries, reviews and tests (inline diff-scope review)

6. **`adapter_probe` sent an argv bmad-loop rejects for four months, and no test asked bmad-loop.** Sources:
   - `ef6d197414` (Story 6.4, 2026-08-07) introduced `["bmad-loop", "probe-adapter", "--cli", ...]`.
   - `tests/unit/test_harness_bmadloop_probe.py:28-36` tells its two fake subprocess calls apart by the last token
     (`--version` or not), so it never judged the flag.
   - This session's probe: the old argv exits `SystemExit(2)` on 0.12.0, and the new one parses.

   Story 1.13 fixed it (`harness_bmadloop.py:1642`). Its new test runs the argv through the installed parser, and it
   turns red on the old argv (evidence block). *Instance:* fixed. *Prevention:* marshal builds argv for seven
   bmad-loop subcommands (`run`, `attach`, `stop`, `resume`, `status`, `list`, `probe-adapter`). Only
   `probe-adapter`'s argv is held against the installed parser by a test. All seven parse on 0.12.0 today (evidence
   block). Propose one meta-test that parses every argv marshal builds, with dispatch stubbed, on each minor in range
   (action item 3).
7. **The fixed probe scans the caller's directory, not the loop home.** Sources:
   - `adapter_probe` resolves the profile against `project`, the loop home (`harness_bmadloop.py:1612`).
   - It launches the probe with no `--project` (`:1642`), through `_run`, which uses `cwd=Path.cwd()` (`:1347`).
   - bmad-loop's subcommands default `--project` to `"."` (`.pixi/envs/pyforge-marshal/lib/python3.14/site-packages/bmad_loop/cli.py:5272`),
     and `cmd_probe` resolves the profile with it (`:4987`).
   - Every other bmad-loop call marshal makes passes `cwd=project` (`harness_bmadloop.py:1879, 2007, 2073, 2098,
     2108`).
   - This session's probe parses the new argv to `project='.'`, resolved to the worktree root.

   While every probe exited 2, this could not show. After 1.13, `marshal adapters probe` (`cli/adapters.py:1613`)
   stores a document scanned against the directory marshal was started from. So a home's own profile overlay is not
   the one probed. The new test asserts only `cli`, `json` and `probe` (`test_probe_json_contract.py:143`). The impact
   is a misleading stored record, not a wrong decision: the spec says nothing in marshal reads a key of the document.
   *Instance:* fix before merge, since it is the same line as the fix. Pass `--project str(project)` (or run with
   `cwd=project`) and assert the parsed project in the test. Otherwise record it as a deferred row. *Prevention:* the
   meta-test of finding 6 asserts the project as well as the flags.
8. **Story 1.13 has no review on record.** Source: spec line 32 (`review_loop_iteration: 0`); its change log has one
   line, the mint (line 153). AGENTS.md behavioural guideline 8 requires a separate review. The 2026-12-04 retro's
   action item 5 asked that each review's verdict be written into the change log before `done`. This retrospective is
   not that review: it does not review each hunk with the code lenses. *Instance:* fix before the done flip
   (action item 1). *Prevention:* carried (action item 5).
9. **Both Epic 25 stories read `done` before their last review.** Sources:
   - 25.8: the change log reads "done" (line 175). Then a fourth review found three errors (line 176), fixed in
     `e12553cc94` and re-stamped in `ff8111bc80`. No review of that fix is recorded.
   - 25.9: the change log reads "done" (line 100). Then a narrow review returned FAIL (line 101), fixed in
     `32d578df6d`. No re-read is recorded.
   - By contrast, 136.8 and 136.9 read `done` only after a passing review (136.8 lines 167 and 168; 136.9 lines 166
     and 170).

   AGENTS.md behavioural guideline 6 orders `in-review` before `done`. *Instance:* accept. Both are docs stories.
   `bmad-drift-check` exits 0 today, and the baseline's `git_head` is the fix commit `32d578df6d`. *Prevention:* a
   story reads `done` only after its last review passes, and a fix after a FAIL gets a re-read first (action item 5).
10. **A `fixed:` line written after its fix commit stopped a full-preflight lane.** Source: 136.8's change log, line
    169. `preflight-prove-rows` exited 2 at `16c64739b5`, because the `fixed:` lines sat in record commits after the
    code fixes. The operator ruled "Already fixed" (`3598d3d3aa`, 13:03:44). The team rule was captured one minute
    later (`5a381a4368`, 13:04:32) and is indexed at `.claude/memory/hubs/preflight-gates.md:18`. *Instance:* accepted
    by the operator's ruling. *Prevention:* the rule exists now. No new action.

### Aggregate views

11. **The runtime change is small and sits in two files.** Source: `git diff --stat 78197a4361 HEAD --
    src/shared/packages/pyforge-marshal`: 14 files, +1,424 −123. Of the `src/` part (6 files, +345 −161 by
    `git_evidence.py`), `cli/init.py` takes +313 −133 (136.8, 136.9), growing from 2,831 to 3,011 lines.
    `harness_bmadloop.py` moves from 2,552 to 2,556. `core/findings.py` (+13 −13) and `core/verdict.py` (+4 −4)
    change docstrings only, and no finding code was added (136.8 spec line 141). `cli/dispatch.py` is unchanged at
    6,912 lines. *Instance:* accept.
12. **`tests/unit/test_init.py` grew by a quarter.** Source: 3,955 lines at `78197a4361`, 4,939 at HEAD (+998, nearly
    all 136.8 and 136.9). It is now the package's largest test module touched in the window. *Instance:* accept; no
    split proposed.
13. **A line-cited skill decides where new code goes.** Source: 136.8 spec line 142. The helper sits at the end of
    `cli/init.py` so that none of the nine functions the compiled skill `.claude/skills/pyforge-marshal/0.1.4` cites
    by line moves. A first draft beside `run_init` failed two tests of `tests/meta/test_skf_domain_skill.py`.
    *Instance:* accept. The pin did its job, and the cost is placement. *Prevention:* none proposed here. The
    skill's citation form belongs to its owner.

### Records this window closes or carries

14. **Marshal's open deferral rows went from 248 to 250.** Source: `grep -c '^  status: open'` on marshal's
    deferred-work ledger at `78197a4361` and at HEAD.
    - `DW-1-5-12` moved `closed` to `resolved`, already fixed by 136.8 (`50c846cbac`).
    - `DW-marshal-25-8` was added open: the `epicCount` and `storyCount` header fields are stale. Story 1.13 widens
      that gap by one heading (finding 1).
    - `DW-marshal-1-13` was added open on this branch (medium): the behaviour 0.13.2 changes for unattended claude
      runs, which must be settled before the floor moves. Its `location:` resolves:
      `supervisor/engine_preserve.py:34` is `BMAD_LOOP_PRESERVE_EVENT_KINDS`.

    Steward's `DW-steward-100-15-2` stays open, narrowed to the operator's upload, with 1.13's `verified:` line.
    *Instance:* accept.

## Behavior verification

Run 2026-12-06 in this worktree. Each verdict comes from the exit code, and the counts come from pytest's summary
line. `TMPDIR` was on disk.

- **Marshal's package half** (the task's selection, without `--cov`): exit 0; 14092 passed, 17 skipped, then 27
  passed, 4 skipped. Story 1.13's spec records 14091 passed with `--cov` on the same commit (line 118). The difference
  of one was not investigated.
- **Marshal's live half**: exit 0; 530 passed. Both halves ran on bmad-loop 0.12.0, the version every `estate`
  environment locks.
- **Not re-run here.** The 0.13.2 runs (spec line 118) need an environment carrying 0.13.2, and installing one is
  outside this run's brief. The estate solve with `bmad-loop >=0.13.2` (AC4, spec line 116) is also not re-run,
  because `pixi lock` is outside the brief. Both are cited from the spec, not measured here.
- **Story 1.13's targeted tests**: `test_probe_json_contract.py`, `test_manifest_sync.py`, and the version tests of
  `test_cli.py` and `test_harness_bmadloop_preflight.py` gave exit 0 (38 passed). `test_init.py -k harness_version`
  gave exit 0 (4 passed).
- **Mutation probes, in memory only.** The constants at `<0.13`: 5 failed, 3 passed. The major-mismatch preflight
  test fails too (1 failed). The constants at `<0.15`: 2 failed. The old argv: 1 failed (`SystemExit: 2`). No file in
  the tree was edited by these probes.
- **136.8.** The spec's AC3 probe exits 0: 8 homes, none failing. Each home's top-level link names its own project.
- **25.8 and 25.9.** `bmad-drift-check` exits 0 with no `surface-changed` line. `.sync-baseline.json` reads
  `skill_version 8.109.0` and `git_head 32d578df6d`, the 25.9 review-fix commit.
- **Repo-scope detectors run one by one.** `spec-surface-check`, `deferred-work-check` and `dream-chain-check` exit 0.
  `chain-completeness` exits 2 with finding 1.
- **Not exercised end to end:**
  - `marshal adapters probe` against a real home (finding 7);
  - `marshal preflight --check` against a real home (136.9). Its AC tests were not re-run one by one; the package half
    includes them;
  - an unattended bmad-loop run on 0.13.x (`DW-marshal-1-13`);
  - the full `detectors-ci` and the full local `pr-preflight`, which are outside this run's brief.

## Previous-retro follow-through

The 2026-12-04 retro's verdict was **accepted-with-open-items**. It wrote no `action_items` to a ledger: the tracked
the tracked ledger has no such key. So the selectors below are its table rows. A headless run proposes and
writes no status.

| # (2026-12-04) | State on 2026-12-06 | Evidence | Proposed status |
|---|---|---|---|
| 1 Write 135.1's Step 4 review result into its spec | not followed | `git log 78197a4361..HEAD` on `spec-135-1-*.md` is empty; the change log still ends at line 124 | none |
| 2 Fix `DW-marshal-136-review-2026-12-02-1` in the next story that edits `scripts/worktree_sweep.py` | not due | no commit to `scripts/worktree_sweep.py` in the window; the row reads `status: open` (marshal's deferred-work ledger, line 10078) | none |
| 3 Reword `pixi.toml:1345-1348`; add marshal's PRD to 162.1's `surface:` | landed | `pixi.toml:1348` carries the dated note, and spec-162-1 line 19 lists the PRD, both from `aa2876f33e`; the spec reads `done` (line 5) | done |
| 4 Decide whether `ad-citation-check` scans `django-*` portals | no evidence found | no commit to `scripts/ad_citation_check.py` in the window; lines 392 and 393 state the exclusion as before | none |
| 5 Write each review's verdict into the spec before `done` | followed by the four landed stories; 1.13 not yet | 136.8 lines 150, 167, 168; 136.9 lines 148, 166, 170; 25.8 lines 167 to 176 and its review sections; 25.9 line 101; 1.13 none (finding 8) | none (a standing lesson) |
| 6 A mint-time check lists open rows whose `location:` a Surface names | no evidence found | no commit subject in the window names such a check | none |
| 7 A story's test drives the function it fixes | followed | 1.13's argv test runs `adapter_probe` and the installed parser, and turns red on the old argv (evidence block); 136.8 has five tests on the real `LocalFs` (spec line 144) | none (a standing lesson) |
| 8 Fold review nits into the open PR | followed | 25.8's four review rounds landed in one merge (`2082d575c4`, PR #2520); 136.8 and 136.9's rounds rode PR #2518 | none (a standing lesson) |
| 9 Retro Epic 136 once 136.3, 136.5 and 136.6 land | not due | the three keys read `blocked` (ledger lines 172, 174, 175); Epic 136 grew 136.8 and 136.9 in the window | none |

The last retro's open question (was 135.1's Step 4 review run?) still has no recorded answer.

## Strategy convergence

Under the Unifying Strategy, marshal is the station that turns a Dream into a measured build, and it supervises the
loop homes that build. This window moved two things toward that:

- **A loop home that marshal provisions can run a loop.** Before 136.8, every home lacked the top-level Tier-3 link,
  and its story feed did not resolve. Today all eight resolve (Behavior verification). Steward's `prove-landed` can now
  ask marshal for a read-only verdict (136.9) instead of writing in a home.
- **The harness can move.** 1.13 removes marshal's cap as the blocker on bmad-suite 2026.12.6 (floor
  `bmad-loop >=0.13.2`). The estate still locks 0.12.0. The move waits on the operator's upload
  (`DW-steward-100-15-2`) and on `DW-marshal-1-13`.

The factory docs also follow the CFE release cadence again (25.8, 25.9), and the drift warning that stood for two
months is gone.

The estate has not moved toward cutover: `pyforge.cutover_root` still defaults to `local-recipes`
(`src/platform/config/flags.json`).

## Action items

All are proposed; this retrospective applies none of them. Items 1 and 2 are for Story 1.13's implementer, before
the done flip and the merge. At `6d73532be7`, item 1 and parts (b) to (d) of item 2 read as done (Epic summary).
Part (a), the ledger key, remains.

| # | Action | Owner | Kind |
|---|---|---|---|
| 1 | Before Story 1.13 reads done: run an independent code review of `1f218694be` and write its verdict into the spec's change log (finding 8). | marshal (1.13's closer, a separate reviewer) | remediation |
| 2 | Before Story 1.13 merges, fix four things. (a) Add the `1-13` key to marshal's Tier-3 feed and run the hand ledger sync, so `chain-completeness` and `detectors-ci` pass (finding 1). (b) Add a dated 2026-12-06 history line to `pyproject.toml:25-27` and `pixi.toml:40-41`, and reword `pixi.toml:38` (finding 2). (c) Pass `--project str(project)` in `adapter_probe` (`harness_bmadloop.py:1642`) and assert the parsed project in `test_probe_json_contract.py:143`, or record a deferred row (finding 7). (d) Add marshal's deferred-work ledger to the spec's `surface:` and reword AC2 (findings 4 and 5). | marshal (1.13's author) | remediation and spec reconciliation |
| 3 | Add a meta-test that parses every bmad-loop argv marshal builds through the installed `bmad_loop.cli.main` with dispatch stubbed, asserting flags and project, on each bmad-loop minor in range (findings 6 and 7). | marshal | tooling |
| 4 | Retro Epic 136 once 136.3, 136.5 and 136.6 land or are descoped. Carried. | marshal | follow-up |
| 5 | A story reads `done` only after its last review passes, and a fix after a FAIL is re-read before `done`. Carry the review-verdict line of 2026-12-04 item 5 (findings 8 and 9). | marshal (story closers) | process lesson |
| 6 | A range lift greps the repository for the old range string, comments included, before close. Carried from 2026-12-04 finding 3 (findings 2 and 3). | marshal (story authors) | process lesson |
| 7 | Record bmad-loop `>=0.11.0,<0.14` at the dossier's next read of the marshal section (`dossier.yml:1148`), and in an addendum to the BMAD v7 knowledge base (`:724`, `:797`, `:1150`), once 1.13 lands (finding 3). | herald (dossier); scribe (knowledge base) | follow-up |
| 8 | Find 135.1's Step 4 review result and write it into its spec, or run one. Carried from 2026-12-04 item 1. | marshal (story closer) | remediation |
| 9 | Decide whether `ad-citation-check` scans `django-*` portals, or say why not. Carried from 2026-11-26. | the owner of `spec-one-chain-per-station` | tooling |
| 10 | Mint-time listing of open rows whose `location:` a story's Surface names. Carried from 2026-12-04 item 6. | doctor or steward (detector owner) | tooling |

## Acceptance verdict

**Machine verdict: accepted-with-open-items** (headless; criteria declared in each story spec's Acceptance
Criteria). It covers Epic 25's Stories 25.8 and 25.9 only.

- Both keys read `done` on the tracked ledger, and `detect-epic --epic 25` returns no pending story.
- AC1 of both holds today: `bmad-drift-check` exits 0 with no `surface-changed` line.
- AC2 of both holds: the baseline's `git_head` is the last commit that edits a living document, and that commit is an
  ancestor of HEAD.
- AC3 of 25.8 holds: its landing merge `2082d575c4` changes nothing under `src/`, `scripts/` or `tests/`.

The open items are the `DW-marshal-25-8` row (stale epic and story counts) and the done-before-review order of
finding 9.

**Epic 136 is not judged here.** `detect-epic --epic 136` returns three pending stories (`136-3`, `136-5`, `136-6`),
so its machine verdict would be **rejected** by rule today. Stories 136.8 and 136.9 are reviewed above as landed work.
Both reached `done` after a passing independent review. The suites pass, and 136.8's AC3 holds on all eight homes.
This retro found nothing against either.

**Story 1.13 is not judged here.** It is branch work with spec status `in-progress`. Its range change, argv fix and
contract guard hold under this session's runs and mutation probes. At `1f218694be`, findings 1, 2, 4, 5, 7 and 8
stood against it before merge (action items 1 and 2). At `6d73532be7` only finding 1 remains. It is expected to red
the merge bar, because its `chain-completeness` row is a repo-scope `detectors-ci` row. A human may override; this
run records no human decision.

## Open questions

- Should Story 1.13 also pass `--project` to `probe-adapter` (finding 7), or is the probe meant to describe the
  operator's own machine and directory? Story 6.4's commit subject (`ef6d197414`) calls it "a machine-scoped record".
  If machine scope is the intent,
  the profile should not be resolved against the home either (`harness_bmadloop.py:1612`).
- Phase 5's `sprint_status.py update` was not run, and nothing was written to a ledger, feed, deferred row or memory.
  The tracked ledger is generated and this run's brief limits it to one file. So `epic-25-retrospective` stays
  `optional` (ledger line 719), and the action items above are recorded only here. Whoever lands this file decides
  whether to mark the retro key `done` through the Tier-3 feed and the hand ledger sync.
- Was 135.1's Step 4 code review run? Carried from 2026-12-04.

## Assumptions

- The window was taken from git, not from the invocation. It starts at `78197a4361`, the first-parent merge on
  `origin/main` that contains `aa2876f33e`, the commit that wrote the 2026-12-04 retro. It ends at HEAD `1f218694be`.
  The invocation named 25.8, 25.9 and 1.13. The window's commits to marshal's package and planning artifacts add
  136.8 and 136.9, and the tracked ledger's diff over the window adds exactly those four `done` keys.
- `sprint_status.py detect-epic --epic N` ran on the tracked ledger, not on the Tier-3 feed,
  which this worktree does not hold. Results:
  - N = 25: `story_count: 9`, `pending_stories: []`.
  - N = 136: `pending_stories: [136-3-a-codex-dispatch-profile-launches-codex-once-its-hook-is-live-verified,
    136-5-marshal-merges-its-mcp-entry-into-the-tracked-mcp-json-in-a-loop-home,
    136-6-the-devin-dispatch-profile-launches-the-installed-devin-cli]`.
  - N = 1: `story_count: 12`, `pending_stories: []`, because the ledger has no `1-13` key.

  So `epics:` lists only 25, and the rejected machine verdict for Epic 136 is recorded above rather than folded into
  this document's single `verdict`. Story 1.13 follows the 2026-12-04 retro's precedent for steward 162.1: branch work
  is reviewed and not judged.
- The EGM drift stage (the activation append step in `_bmad/custom/bmad-retrospective.toml`) was skipped, in one
  line: `pyforge.marshal.egm_retro_drift` defaults to `off` (`src/platform/config/flags.json:204`), and every overlay
  in `flag-overlays.json` sets it `off` (lines 15, 126, 237).
- `bmad-review` was not invoked, because this run's brief limits it to one file. The diff-scope review ran inline,
  over Story 1.13's whole diff and over the story boundaries, reviews, tests and ledgers of the four landed stories
  (findings 4 to 10). The code lenses were not re-run hunk by hunk over 136.8 and 136.9. Each already had
  independent review rounds on record.
- The suites ran without `--cov`, so they wrote nothing to `.steward/coverage/`. The mutation probes and argv probes
  ran as pytest plugins and scripts in the session scratch folder. None of this run's commands changed a tracked
  file. The only other changes in the worktree during the run were the other session's commits named in the Epic
  summary.
- No `--set-action-status` transitions were written. The proposal is item 3 of 2026-12-04 to `done`.
- The document lives at `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/retros/retro-pyforge-marshal-2026-12-06.md`. That is the station's tracked
  retro home, which the chain-currency sweep reads, not the skill's default Tier-3 path.
