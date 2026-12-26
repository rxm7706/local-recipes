---
title: "pyforge-doctor — Retrospective (Epic 74: doctor judges whether herald's outputs are current)"
project: pyforge-doctor
epic: 74
date: '2026-11-28'
created: '2026-11-28'
updated: '2026-11-28'
verdict: accepted-with-open-items   # rejected at the headless run; amended by the close-out addendum below once its blocking items cleared
criteria: declared
headless: true
scope: 'Epic 74, Stories 74.1 and 74.2 (done at retro time), built inside the one-PR herald currency effort of 2026-11-28 (branch herald-currency-2026-11-28, base main 34cec70dd2), beside herald Epic 67, steward Epic 152, scribe Epic 40 and marshal Epics 132 and 133. Read on the close-out working tree: the ledger, the initiative ticket markers and story statuses are flipped there but not yet committed. Written as the reconciler half of chain currency: the doctor code is newer than the previous doctor retro (2026-10-26).'
evidence:
  - 'git log 34cec70dd2..HEAD (14 commits, 0 merges); doctor code in 7f7282a814 (Wave 3: 74.1, 74.2), dae92ea079 (integration after wave 3) and 34c1da6b84 (review fixes); the chain in 3f188dc7c1 (Dream) and 26c3f14f22 (CAP-101 minted, CAP-84 amended, Epic 74); the CFE retro in 49cd2fd582'
  - '.claude/skills/bmad-retrospective/scripts/git_evidence.py --range 34cec70dd2..HEAD --stories 74.1,74.2 (14 commits, 1363 files on the branch, 70 doctor-named files; subjects name 74.1 in 7f7282a814 and 49cd2fd582, 74.2 in 7f7282a814 only)'
  - 'spec-74-1-doctor-judges-whether-herald-outputs-are-current-and-names-drift-in-fleet-picture.md and spec-74-2-docs-currency-covers-the-herald-pages-and-the-roadmap-and-the-design-bridge-proofs-retire.md (intent, ACs, I/O matrices, Spec Change Logs)'
  - 'initiative-pyforge-doctor.md CAP-101 and CAP-84 (amended 2026-11-28), the CAP-101 Constraint and Assumption; .memlog.md lines 1058-1098'
  - 'tickets.toml § Epic 74; sprint-status-ledger.yaml rows 215, 216, 368, 369; docs/dreams/pyforge-doctor.md, the 2026-11-28 entry (line 932)'
  - 'commit message of 34c1da6b84 (the six-reviewer independent adversarial review and its fixes); the reviewers'' own reports are not in the repository'
  - 'retro-time runs on the close-out working tree: deck-currency source exit 0 (OK row); deck-currency unit + generator-trust meta tests 37 passed; pyforge-doctor-test exit 0 (2807 passed); pyforge-doctor-live-test exit 1 (1 failed, 1540 passed); docs-currency-check exit 2 (three docs-currency-generated-stale FAILs); a scratch-repo probe of git 2.53.0 and core.fsmonitor'
---

# pyforge-doctor — Retrospective (Epic 74)

> **Squash note (2026-11-28, before landing).** Commits 7c52760c9b, 578609901e, 34c1da6b84 and 006d3afc42, named below as they stood when this retrospective was written, were squashed into a14e019905 before the branch was pushed (operator ruling "Squash before push", so only the final pptx bytes reach history); read each as that commit, whose tree is byte-identical to theirs combined.

## Epic summary

**Epic.** Epic 74, *Doctor judges whether herald's outputs are current* (`tickets.toml` § Epic 74), two stories. Herald's
Dream entry of 2026-11-28 makes herald's decks, posters and docs pages state the present and stay current. Doctor's
entry of the same date (`docs/dreams/pyforge-doctor.md`, line 932) binds Doctor to judge them (Charter §5: the hand
that builds is never the gate that judges). Story 74.1 builds DOCTOR-CAP-101, the `deck-currency` source and its
`fleet-picture` probe. Story 74.2 builds DOCTOR-CAP-84's 2026-11-28 amendment: the herald pages and the roadmap's generated
row are held by `docs-currency`, and the live-proof catalogue loses its two Design-bridge rows.

**Diff range.** `34cec70dd2..HEAD` on `herald-currency-2026-11-28` (base: `Merge pyforge-steward/117-46 into main`,
equal to the branch's merge-base with `origin/main`). The close-out is not committed at retro time: the ledger flips,
both story specs' `status: done`, the the initiative ticket marker render and its two memlog lines (1097, 1098).

**Stories completed.** 74.1 and 74.2 read `done` in their story specs and in the working-tree ledger. HEAD's ledger
still reads `backlog` for both. `pending_stories`: none (`detect-epic --epic 74`, `story_count: 2`).

**Evidence inventory.** Available: both story specs with their change logs; the initiative ticket and the memlog; `tickets.toml`; the
ledger; the Dream entry; the commit list and diff; the review-fix commit message; the retro-time runs listed in the
frontmatter. Missing: the six reviewers' own reports (only 34c1da6b84's summary, the 74.2 Spec Change Log and memlog
lines 1095-1096 record what they found for Doctor); no dispatch journal (the stories were hand-built in waves, not
dispatched); no session logs. Process analysis is limited to what the commits, change logs and memlog record.

## Findings

### Spec-to-implementation reconciliation

- **DOCTOR-CAP-101 as built matches its intent and success.** `sources/deck_currency.py` resolves `scripts/deck_currency.py`
  through `locate_checkout_script`. It runs the script through `cli_bridge.run_argv` with `--json --root <target>`,
  from the checkout root, under a 120 s bound. A `current` report gives one `deck-currency` OK row. A `drifted` report
  gives one `deck-currency-drift` WARN: its message leads with the count and the first finding by deck, surface:line
  and rule, and its evidence keeps the first 20 findings. Every other outcome gives one `deck-currency-unavailable`
  WARN with `unevaluable: true`: exit 2, any other exit, a traceback on stderr, an unreadable report, an unknown
  verdict, an absent script, a launch failure or a timeout. The module imports no `pyforge.herald`, no `subprocess`
  and no git helper. `fleet-picture` gained `deck_currency_findings` (`scripts/fleet_picture.py:570`, bound 150 s, and
  the ATTENTION lines at :1353). `contract.md` gained rows 269, 330 and 466. Tests: 28 in
  `test_sources_deck_currency.py`, 4 in `tests/meta/test_docs_currency_generator_trust.py` and 7 in
  `tests/scripts/test_fleet_picture_deck_currency.py`. The CFE Rule-2 retro landed as `retro(cfe): v8.106.6`
  (49cd2fd582). Disposition: accept.
- **The consumer's contract was corrected before the build.** The first DOCTOR-CAP-101 render read the docs generators'
  contract (`--check --root`, exit 1 for drift), and a source built on it would have read every drifted report as the
  OK row. The fix pass corrected it before the mint left the worktree (memlog 1072; the 74.1 Spec Change Log, second
  entry). The script herald built matched the revised contract, so the open question on `--root` closed (memlog 1086).
  Disposition: accept. Lesson: before minting a consumer CAP, read the producer's CAP as minted.
- **DOCTOR-CAP-84's amendment as built.** Eight registered herald pages carry `verified: 2026-11-28` and `sources:` that
  name herald's `contract.md` and `scripts/deck_currency.py` (memlog 1087). `docs/map.yaml` registers
  `reference/roadmap.md` as `kind: generated`, with `scripts/docs_roadmap.py` as its generator (memlog 1088).
  `test_sources_docs_currency.py` gains three red fixture trees, each beside a clean twin. The live-tree half gains the
  catalogue guard (`test_live_sources_live_proof_surfaces.py`, +42), and the AC5 mutation failed naming the row and was
  restored (memlog 1088). The two Design rows left `live-proof-surfaces.md` at the mint. Disposition: accept.
- **`_Unavailable` was first built outside the exception root.** pyforge-core's exception-root guard caught it at
  integration. It is now rooted at `PyforgeError`, and `contract.md`'s import closure names `pyforge.core.errors`; the
  count that closure stated was already one short (memlog 1093). Disposition: fixed.
- **Story 74.2's review follow-up touched three paths outside its declared `surface:`**:
  `.github/workflows/pyforge-station-tests.yml`, `tests/durations/pyforge-doctor-live.json` and steward's
  `tests/meta/test_station_tests_trigger_map.py`. Its Spec Change Log names all three. Disposition: accept.

### Diff-scope review: what the six-reviewer independent review found for Doctor (fixed in 34c1da6b84)

- **The branch left four authored docs pages red on `docs-currency-authored-stale`.** Each page's source moved and its
  `verified:` date did not:
  - `docs/explanation/platform-deployment-architecture.md`: `src/platform/config/flag-overlays.json`, the herald
    `deck_refresh` flag overlay, moved in dae92ea079.
  - `docs/how-to/air-gapped-mirror-setup.md`: `docs/explanation/enterprise-deployment.md` moved in dae92ea079.
  - `docs/reference/story-spec-flag-block.md`: `src/shared/packages/pyforge-core/tests/unit/test_flags.py` moved in
    dae92ea079.
  - `docs/how-to/manticore-studio.md`: the warden deck narration moved in 7c52760c9b and again in 34c1da6b84.

  All four were re-read and re-stamped in 34c1da6b84; memlog 1096 names three of them. Disposition: fixed. The
  mechanism, from the source: `docs-currency` dates an authored page's source by its last commit
  (`_git_last_touch_date`, `docs_currency.py:342`, `git log -1`), so a run made before a commit cannot see a source
  that commit moves. The 74.1 Spec Change Log records `docs-currency-check` exiting 0 "in review (integration after
  wave 3)". dae92ea079 is the commit that moved three of the four sources, so a run made before that commit could not
  see them.
- **The script the `deck-currency` source runs used the judged tree's `core.fsmonitor`.** Before the fix,
  `scripts/deck_currency.py` ran `git ls-files` and `git check-ignore` against `--root` with that repository's own
  config, so a hook the judged repository configures would run. That broke DOCTOR-CAP-101's rule that the judged tree
  supplies data and never code (DOCTOR-CAP-101 intent; the trust model of Story 40.2). The fix puts every call behind
  `GIT = ("git", "--no-optional-locks", "-c", "core.fsmonitor=false", "-c", "core.untrackedCache=false")`
  (`scripts/deck_currency.py:137`), and a hook-marker test pins it (`tests/scripts/test_deck_currency.py:651`).
  Disposition: fixed in herald's script.
  - **This retro found the same gap in Doctor's own code.** `cli_bridge.run_git` (`cli_bridge.py:107`) runs
    `git --no-pager <args>` with no such prefix. Doctor's index-reading calls go through it: `docs-currency`'s
    `check-ignore` (`docs_currency.py:483`) and the `ls-files` calls at `factory.py:859`, `chain.py:2093` and
    `docs_map_hygiene.py:245`. A scratch repository with `core.fsmonitor` set to a marker hook (git 2.53.0) showed
    the hook running on `check-ignore` and on `ls-files`, and not on `log` or `rev-parse --is-shallow-repository`.
    Doctor judges its own checkout by default, so the exposure is a repository whose config the operator already
    controls. Disposition: defer to a new Doctor story (action item 4).
- **CI did not run the new catalogue guard on two files it reads.** The guard reads every tracked path a catalogue
  glob names, and the container row names the root `Containerfile` and `.dockerignore`. Neither path fired a Doctor
  job. The fix adds both to `doctor_live_paths` and to `on.pull_request.paths` / `on.push.paths` in
  `.github/workflows/pyforge-station-tests.yml`, and steward's `test_station_tests_trigger_map.py` declares the module
  under its own `LIVE_PROOF_CATALOGUE` group. The two parameter keys of steward's deleted `deck_integrity.py` left
  `tests/durations/pyforge-doctor-live.json` (74.2 Spec Change Log, review follow-up). Disposition: fixed. The
  workflow edit left a generated page stale; see the next section.
- **A memlog entry cited a cross-Spec CAP bare.** The fix-pass entry (memlog 1072) wrote
  `spec-pyforge-herald:HERALD-CAP-66` once and then `DOCTOR-CAP-66` bare. In this Spec, a bare `DOCTOR-CAP-66` is Doctor's own
  capability (pixi-candidate dispositions). An append-only correction fixed it (memlog 1095). Disposition: fixed.
  Lesson: qualify a cross-Spec CAP on every mention, not only the first.

### Found by this retro on the close-out working tree (blocking)

- **`docs-currency-check` exits 2: three `docs-currency-generated-stale` FAILs.**
  - `docs/reference/github-workflows.md` is stale against committed inputs. An in-memory render differs from the page
    only in the `pyforge-station-tests.yml` row and its path-filter line: 52 paths become 54, adding `.dockerignore`
    and `Containerfile`, the review follow-up's own edit in 34c1da6b84. The page was last generated in e035bebff0,
    before the branch.
  - `docs/how-to/pixi-tasks.md` was last generated in dae92ea079. A `pixi.toml` task description changed in
    34c1da6b84 (deck-trio) and again in the uncommitted tree.
  - `docs/reference/roadmap.md` was last generated in dae92ea079. Its ledger and CAP-marker inputs moved in 34c1da6b84
    (marshal Epic 133's keys) and in the close-out's flips, and `scripts/docs_roadmap.py --check` exits 1. This is
    DOCTOR-CAP-84's amendment doing its job: the roadmap row reds when its inputs move.

  These reds block 74.2 AC1 and AC6 and 74.1 AC10 (`detectors-ci` runs `docs-currency`). Disposition: fix now
  (action item 1).
- **`pyforge-doctor-live-test` exits 1.** The failing test is
  `tests/meta/test_epics_status_tracks_the_ledger.py::test_live_tree_every_doctor_epics_status_matches_the_ledger`
  (Story 41.2). Its message: "Story 74.1: epics Status 'backlog' != ledger 'done'", and the same for 74.2. The
  close-out promoted the ledger, but `tickets.toml`'s two `**Status:**` lines still read `backlog`. HEAD is consistent:
  both read `backlog` there. Disposition: fix now (action item 2).

### Process lessons

- **Independent review was the gate again.** Every builder run on record says green: the 74.1 Spec Change Log records
  `pyforge-doctor-test`, `pyforge-doctor-live-test`, `docs-currency-check`, `story-status-check` and `lint-types` at
  exit 0. Even so, the review found the four stale pages, the fsmonitor path, the CI trigger gap and the bare citation.
  This is the Epic 50 retro's lesson (2026-10-26) a second time.
- **A currency detector's green holds only until the next commit.** Two of the classes left red came from edits made
  after the recorded green run: Wave 4's narration, and the review follow-up's own workflow edit. The authored-page
  check is also blind to sources moved but not yet committed (above). Re-run `docs-currency-check` on the final
  committed tree of every round, the follow-up included.
- **A close-out has two halves.** `sprint-ledger-sync` moves the ledger and nothing moves `tickets.toml`'s `**Status:**`
  lines. The live-tree test from Story 41.2 catches the mismatch, but only when the live half runs after the flip.
- **Waves leave thin attribution.** Commit subjects name 74.1 and 74.2 only in 7f7282a814 and 49cd2fd582. Doctor's
  later edits ride integration and review-fix commits (dae92ea079, 34c1da6b84) whose subjects name no Doctor story,
  so subject-based attribution undercounts. The memlog's Surface-reconcile lines are the reliable map.

### Aggregate views

- **Boundaries held.** The source runs Doctor's checkout copy of herald's script and imports nothing of herald's. It
  keeps no drift rules, writes nothing and gates nothing (not in `detectors-ci`, `doctor check` or `monitor --fleet`).
  Herald owns the script, its rules and the deck refresh. This is the Charter §5 split DOCTOR-CAP-101 names.
- **Change volume in the Doctor package** (git_evidence): `deck_currency.py` +216; `test_sources_deck_currency.py`
  +374; the generator-trust meta-test +130; the docs-currency fixtures +94 net; the live-proof guard +42; wiring edits
  of 1 to 11 lines in `models.py`, `sources/__init__.py`, `sources/__main__.py` and `report-schema.json`. No module
  grew past its pattern: the source follows `pages_liveness.py` (an explicit could-not-read finding) and
  `docs_currency.py`'s generated-page check (a script run from the checkout).

## Behavior verification

Exercised at retro time on the close-out working tree, which also carries other stations' in-flight edits:

- `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources deck-currency`: exit 0, with the one OK row
  "herald's outputs are current: deck_currency.py --root <worktree> reads verdict current". This was the operator's
  live run in the 74.1 Verification, done here. It shows the real script and the real source working together on the
  live tree.
- `pytest test_sources_deck_currency.py tests/meta/test_docs_currency_generator_trust.py` (`-e pyforge-doctor`): 37
  passed.
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test`: exit 0, 2807 passed.
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test`: exit 1, 1540 passed and 1 failed (the epics Status
  test above).
- `pixi run --frozen -e pyforge-guild docs-currency-check`: exit 2 (the three generated-stale FAILs above).

Not exercised: `fleet-picture` end to end (its probe is covered by the 7 stubbed tests); a live `drifted` report (the
tree reads `current`); `detectors-ci`, `lint-types` and the full `pr-preflight`; the weekly routine and its status
artifact, which are the operator's act (`spec-pyforge-herald:HERALD-CAP-66`).

## Previous-retro follow-through

The previous Doctor retro is `retro-pyforge-doctor-2026-10-26.md` (Epic 50). The tracked ledger has no
`action_items` block, so its items exist only in that document; there is no `--set-action-status` selector for them.

- **Warden id ruling (Story 20.2)**: landed. The warden ledger reads `20-2-every-warden-nfr-names-the-capabilities-it-bounds:
  done` (line 65), and `docs/governance/fr-baseline.json` carries 0 findings and 0 project rows for warden. Argues
  `done`.
- **Backfill stories that prune the FR baseline**: partly landed. Atlas 41.2 and warden 20.2 are `done`. Atlas 41.3 is
  `blocked`; atlas's 48 remaining `projects` rows are now owned by `DW-atlas-46-1-9`. Marshal 108.2 (33 rows) and mason
  33.2 (16 rows) are `backlog`. Argues `in-progress`.
- **Process item (a detector story's review reads the grammar with its own counter, in the story template's
  Verification)**: no evidence found; not checked against the template.

Headless run: no transition was written.

## Action items

1. **Regenerate the three stale generated pages in the close-out commit** (fix now, blocking). Owner: the herald
   currency branch integrator, for Doctor DOCTOR-CAP-84. After the ledger and marker flips, run
   `pixi run -e pyforge-guild docs-github-workflows`, `docs-pixi-tasks` and `docs-roadmap`. Then confirm
   `docs-currency-check` and `detectors-ci` exit 0, reading the exit codes. Name the regenerated pages in a memlog
   Surface-reconcile line on each Spec `spec-surface-check` names, and stamp each one scoped (AGENTS.md § Pre-PR
   item 5).
2. **Flip `tickets.toml` Story 74.1 and Story 74.2 `**Status:**` lines from `backlog` to `done`** (fix now, blocking).
   Owner: Doctor, in the close-out. Then confirm `pyforge-doctor-live-test` exits 0.
3. **Move `epic-74-retrospective` from `optional` to `done`** through the Tier-3 feed, then
   `pixi run -e pyforge-guild sprint-ledger-sync -- --project doctor`, then `story-status-check`. Owner: Doctor, in
   the close-out. This retro wrote no ledger, by its brief.
4. **Mint a Doctor story for `cli_bridge.run_git` git hygiene** (defer; a fix to repo tooling needs its own Story
   first: AGENTS.md § Behavioural guidelines 3; a Dream entry, then the Story under the owning Doctor CAP). Owner:
   Doctor. The fix gives Doctor's one git call site herald's prefix (`--no-optional-locks`,
   `-c core.fsmonitor=false`, `-c core.untrackedCache=false`). A hook-marker fixture would pin it: `docs-currency`'s
   `check-ignore` and one `ls-files` caller against a judged tree whose config names a hook.
5. **Rule on how `docs-currency` dates authored pages** (proposal for an operator ruling). Owner: Doctor, DOCTOR-CAP-84.
   Either document "run `docs-currency-check` after the round's commit" as the sanctioned step, or teach
   `_SourceDating` to read a source with uncommitted changes as touched today.
6. **Rule on DOCTOR-CAP-101's open question: one WARN per deck or one per run** (operator ruling). Owner: the operator,
   with Doctor, once `fleet-picture` has shown the report in use (74.1 § Named, not fixed here).
7. **The prior retro's backfill rows** (carried). Owners: marshal (108.2), mason (33.2) and atlas (41.3, blocked;
   `DW-atlas-46-1-9`). Each landing prunes its rows with `--prune`.

Items 1-3 are remediation for the close-out to apply, not applied here. Items 4-6 need a human decision or a minted
Story.

## Acceptance verdict

**rejected** on the evidence at retro time. The criteria are declared: the 74.1 ACs AC1-AC10, the 74.2 ACs AC1-AC6,
and the success text of DOCTOR-CAP-101 and DOCTOR-CAP-84 as amended.

- Met: 74.1 AC1-AC9 (the 28 + 4 + 7 tests; the boundary meta-tests, since both Doctor suites pass apart from the one
  epics test; the CFE probe guard; the live OK row) and 74.2 AC2-AC5 (the fixture trees, the roadmap row, the
  catalogue rows gone, the guard's mutation).
- Not met: 74.2 AC1 and 74.1 AC10, because `docs-currency-check` exits 2 with three generated-stale FAILs. One of them,
  `github-workflows.md`, is stale against committed inputs. Also not met: 74.2 AC6, because `pyforge-doctor-live-test`
  exits 1 on the `tickets.toml` Status mismatch.

Both reds are close-out bookkeeping, not defects in the capability's code, and action items 1 and 2 clear them. Once
`docs-currency-check` and `pyforge-doctor-live-test` exit 0 on the close-out tree, the evidence supports
**accepted-with-open-items**: the open items are 4-7. No operator decision overrides this verdict. Re-running this
retrospective (it resumes from this file) or an operator decision moves it.

## Open questions

- Does DOCTOR-CAP-101 report one WARN per deck, or one per run? An operator ruling (action item 6).
- Should `docs-currency` treat a source with uncommitted changes as moved today (action item 5)? That would change
  the verdict of every pre-commit run, so it is the operator's call.
- Which Doctor CAP owns the `run_git` hygiene fix? `cli_bridge` is AD-5 and AD-12's one subprocess site, and the
  trust rule it would extend is DOCTOR-CAP-84's (Story 40.2). The minting story decides.

## Assumptions

- The epic was selected by invocation (`-H epic 74`, project `pyforge-doctor`). `detect-epic --epic 74` ran read-only
  against the tracked `sprint-status-ledger.yaml`; the Tier-3 feed is a symlink into the primary checkout and was not
  used. Result: `story_count: 2`, `pending_stories: []`, `retro_status: optional`.
- The evidence is the close-out working tree, uncommitted at retro time (ledger flips, story statuses, the the initiative ticket
  render, memlog 1097-1098), alongside other stations' in-flight edits. HEAD-only claims are marked as such above.
- The reviewers' reports are not in the repository. Their Doctor findings are taken from 34c1da6b84's message, the
  74.2 Spec Change Log and memlog 1095-1096. `bmad-review` was not re-run over the epic's diff. The diff-scope pass was
  narrowed to an inline read of `deck_currency.py`, the fleet-picture probe and the Doctor diff, plus the fsmonitor
  probe.
- The activation append step (the EGM drift stage) binds only `pyforge-marshal` epics, so it was skipped.
- Phase 5's `sprint_status.py update` was not run, because the brief allows no ledger writes (action item 3 carries
  it).
- The verdict was rendered without the operator: **rejected**, because a declared criterion is unmet with no human
  decision (rubric rule 2). Every action item above is proposed, none applied.
- No session logs or dispatch journal exist for these stories.

## Close-out addendum (2026-11-28, integrator)

Action items 1 to 4 were done before landing: the three stale generated pages were regenerated from a clean tree, the Story 74.1 and 74.2 `**Status:**` lines read done, `epic-74-retrospective` reads done in the ledger, and `cli_bridge.run_git` runs every git call with core.fsmonitor and core.untrackedCache off (regression test `test_run_git_never_runs_a_hook_the_judged_repository_names_in_core_fsmonitor`) inside Story 74.1's surface, so no new Story was needed. Items 5 and 6 are operator rulings, rows DW-doctor-74-2-1 and DW-doctor-74-1-1; item 7 carries the prior retrospective's rows. With the blocking reds cleared, the decision reads accepted with open items.
