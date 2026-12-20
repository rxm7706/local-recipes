---
title: '139.6: a landing marks the plan done and reads no feed or ledger'
type: chore
ticket: 6
created: '2026-12-12'
status: done
story: 139-6-a-landing-marks-the-plan-done-and-reads-no-feed-or-ledger
spec: spec-pyforge-marshal
difficulty: 'high'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/land.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/deploy.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land_finalize/__main__.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land_heal.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_landing.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/promotion.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_fleet_supervisor/__main__.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/findings.py", "src/shared/packages/pyforge-marshal/tests/unit/", "scripts/promote_sprint_status.py", "pixi.toml", "docs/how-to/pixi-tasks.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/contract.md", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/deferred_work.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/chain_regen.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/ports/commit.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/ports/fs.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/vcs_git.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_supervisor/__main__.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/verdict.py", "src/shared/packages/pyforge-marshal/tests/meta/"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/story-factory-dispatch-and-drain-run-one-ticket-on-the-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/story-one-table-maps-every-ticket-status-built-among-t-plan.md
  - _bmad/method/scripts/tickets.py
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - docs/dreams/pyforge-marshal.md
warnings: []
deferred:
  - summary: "scripts/promote_sprint_status.py and the sprint-ledger-sync task stay whole: callers outside this Story's Surface still name or load them, so they retire as one unit once each owner has moved off them"
    evidence: "`pixi.toml:1900` (the task) runs `scripts/promote_sprint_status.py`. Callers outside the Surface, each with the Story whose Surface holds it: `AGENTS.md:27` (scribe 44.5); `docs/governance/guild-roster.json:525` and `tests/scripts/test_pre_shell_hook.py:762` (steward 165.8); `.github/workflows/pyforge-station-tests.yml:426` (a path filter; the cutover change that deletes the script owns it, the lead's decision of 2026-12-12); `tests/scripts/test_fleet_scan_consumers.py:30` (loads the script; marshal 139.14, doctor 83.10); `scripts/fleet_scan.py:608` (marshal 139.14); `scripts/bmad_drift_check.py:472` (marshal 139.15, doctor 83.8); `scripts/deferred_work_promote.py:184` (doctor 83.7); `scripts/bmad_loop_baseline_drift_check.py:43` (steward 165.11); `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py:93` and `rekey.py:8` (doctor 83.5), `sources/deps.py:27` (doctor 83.2), `sources/board.py:1067` (doctor 83.2, 83.10), `sources/factory.py:1512` (doctor 83.8); `docs/how-to/troubleshoot-bmad-agent-loops.md:79` (steward 165.11); `docs/how-to/driving-a-pyforge-station-backlog.md:70` and `docs/how-to/one-chain-station-ops.md:34` (no owning Story found); `docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md:60` and `tests/scripts/test_bmad_v7_execution_branch_page.py:217` (steward 164.8, done); `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md:42` (steward 164.10, 166.3); `docs/governance/flag-inventory/pyforge-marshal.md:302` (marshal 139.22); `pixi.toml:1736` (doctor 83.5); `.claude/docs/bmad-v7-knowledge-base.md:700` (scribe 44.10); in marshal, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/config.py:583` (pinned). Added after the review: `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/refresh.py:181` (runs the script for the feed repair; Story 139.7) and `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/refresh.py:14` (its docstring; Story 139.7); `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/chain_regen.py:183` (reuses its `regressions`; Story 139.22); marshal's `src/shared/packages/pyforge-marshal/tests/unit/test_promote_sprint_status_regressions.py` and `test_promote_sprint_status_regressions_live_tree.py` (they load the script and go with it); doctor's `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/marshal.py:9` (a docstring; no owning Story found); scribe's `src/shared/packages/pyforge-scribe/tests/meta/data/team_memory_retired_names.toml:85` and `:143` (names `sprint-ledger-sync`; Story 44.9); atlas's `src/shared/packages/pyforge-atlas/tests/tools/test_live_artifactory_transport.py:6` (a docstring; no owning Story found); `scripts/.spec-surface-baseline.json:2738` (the baseline stamp of the script, with `:3265` and `:3266` for the two tests above; the cutover change that deletes the script); and docs: `docs/how-to/pixi-tasks.md:214`, `docs/explanation/the-tier-model-and-data-flow.md:4` and `docs/reference/agents-md-on-trigger.md:81` (no owning Story found)"
    location: "pixi.toml:1900"
    severity: medium
  - summary: "core/status.py's three ledger helpers lost their only caller when reconcile-completions moved to the ticket tree, and cli/status.py still says a failed finalize owes the promote and the ledger"
    evidence: "`src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/status.py:2153` (not_loop_native_completions), :2217 (render_ledger_advancements) and :2286 (render_ledger_status_rewrites), now read only by `src/shared/packages/pyforge-marshal/tests/unit/test_status.py`; `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/status.py:1677`; both modules are marshal Story 139.18's"
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/status.py:2153"
    severity: low
  - summary: "cli/config.py's checkout_root() has no caller left in marshal, and its docstring still names land's two script loaders, MRS-LAND-011 and deploy's feed repair (MRS-DEPLOY-027), all retired"
    evidence: "`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/config.py:578` (checkout_root, docstring to :593); its one other reader is `src/shared/packages/pyforge-marshal/tests/unit/test_checkout_root.py`; cli/config.py is on marshal Story 139.8's Surface"
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/config.py:578"
    severity: low
  - summary: "deploy's spec promotion, recover-spec and refresh-feed still read or write the v6 planning-artifacts place and the Tier-3 feed; so deploy reconcile-completions promotes a landed ticket's Tier-3 spec into planning-artifacts/specs in a second commit"
    evidence: "`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/deploy.py:750` (`_scan_promotions` reads `planning-artifacts/specs`), `:1093` (`deploy promote`), `:1395` (`deploy recover-spec` reads `planning-artifacts/epics.md`), `:3592` (the promotion half of `deploy reconcile-completions`) and `:3170` (the `deploy refresh-feed` section; `run_refresh_feed` at `:3373`, a Tier-3 feed verb); `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land.py:590` and `:661` (the landing's spec-surface check reads a spec's memlog under `planning-artifacts/specs`). Owner: a marshal Story minted at wave 2 close, 'deploy's spec promotion, recover-spec and refresh-feed retire or move to the ticket tree' (the lead session's decision of 2026-12-12; a planning-queue item, not yet minted)"
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/deploy.py:750"
    severity: medium
  - summary: "the steward station-tests trigger map declares no root handoff for tests/unit/_landing_store_support.py, the scratch-repository support of the landing's ticket-tree tests"
    evidence: "2026-12-12, the separate review of Story 139.6. `src/shared/packages/pyforge-marshal/tests/unit/_landing_store_support.py` (new here; its module text, lines 3-4, says it builds the scratch store with the ticket tree's own script when a live_tree test passes it the checkout to copy it from) hands the repository root to code under test, and `ROOT_HANDOFF_INPUTS` names it nowhere. The lead session's decision: the wave 2 integration change declares it, with the root handoffs the other marshal Stories add."
    location: "src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py:1746"
    severity: low
  - summary: "tests/durations/pyforge-marshal.json still holds the ids of tests this Story deleted with their code"
    evidence: "2026-12-12, the separate review of Story 139.6 (it counted about 30 ids). Read at the close on the wave's branch: the first such id is `tests/unit/test_checkout_root.py::test_outside_a_checkout_both_land_loaders_return_none` at line 4472; the file as a whole holds 275 ids whose test function no longer exists, from several Stories. The lead session's decision: the wave close regenerates the file."
    location: "tests/durations/pyforge-marshal.json:4472"
    severity: low
  - summary: "mark_plan_done_on_origin_main returns None for any VcsCommandError once the plan reads done on a freshly fetched origin/main, so a fence refusal for a stray path in the same write is swallowed when nothing was pushed"
    evidence: "2026-12-12, the separate review of Story 139.6 (its narrow re-review, which found the fix's wider reach sound and this one low gap). `_plan_reads_done_on_fresh_origin_main` is the check; the except branch of the mark returns None before it reads which VcsCommandError it caught. The lead session's decision: the wave 2 integration change re-raises a fence error."
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land.py:1282"
    severity: low
  - summary: "deploy reconcile-completions still names its list of tickets that no plan joins `missing_from_ledger`, the retired ledger's word, in its data and text"
    evidence: "2026-12-12, the lead session's decision on the build's hand-back of Story 139.6: MRS-DEPLOY-024 and MRS-DEPLOY-026 keep their numbers with new meanings and the rename of the data key was deferred to Story 139.18. Read at the close: the plan of Story 139.18 holds no such entry and its landed commits do not touch `cli/deploy.py`, so the key is unchanged and no Story is named for it."
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/deploy.py:3720"
    severity: low
---

<intent-contract>

## Intent

**Problem:** a dispatch landing ends by promoting the v6 sprint ledger (`scripts/promote_sprint_status.py`, the
`sprint-ledger-sync` task), writing the Tier-3 feed row, publishing a v6 story spec and its `epics.md` line, and its
heal unions two ledgers on a conflict. After the move there is no feed, no ledger twin and no story spec: a ticket's
status is its plan, a tracked file, and the one write to it is the script's `mark`.

**Approach:** the landing ends with one write, `pyforge.core.ticket_tree.mark(<station>, <ref>, "done")`, run by
marshal in a throwaway detached worktree of `origin/main`'s tip after the merge is on `origin/main`, the changed plan
committed there and fast-forward-pushed (the route the ledger promotion took: never the operator's checkout, never the
dispatch worktree). The landing reads the ticket's plan through `pyforge.core.ticket_tree` before it pushes: a plan
that already reads `done` on `origin/main` and a plan that is not landable are refused by registered codes and nothing
is pushed; a failed `mark` is a registered ERROR finding and leaves `origin/main` as it was. Statuses go through
Story 139.11's table. The ledger promotion, the feed write, the epic roll-up, the ledger union of the heal, the v6
spec and `epics.md` promotion retire, with the script and its task. Tests first, red.

Ledger key: `139-6-a-landing-marks-the-plan-done-and-reads-no-feed-or-ledger`. Type / Effort / Deps: chore / L /
S-139.2 (built on this lane's start commit `ddac409f0e`, in review). Flag: none (a chore).

### The lead session's decisions of 2026-12-12 (the lead's words, not the operator's), built to

1. The Surface gains `dispatch_supervisor/__main__.py` (for `_promote_blocked_twin` and `_land_or_journal_block`, which
   read a v6 story spec and the twin beside the landing) and `core/verdict.py` and `core/findings.py` where retiring a
   finding code needs them.
2. The Then's grep clause holds for THE LANDING PATH: every file on the Surface as amended reads no feed and no ledger
   and names none, apart from the harness seam and `core/chain_regen.py`. Each hit that remains elsewhere is listed
   with `path:line`, what it does, and the Story that owns it; a test holds the narrowed clause and its allowed list
   can only shrink.
3. The drain's fallback to the v6 ledger retires here if it fits beside the landing; if not it is left whole, with its
   owner (Story 139.5) and the count of fixture tests named. Never half-retired.
4. The landing's bookkeeping fence (`adapters/vcs_git.py` `_is_planning_artifact_path` and its message) is this
   Story's.
5. The landing's own read of a v6 story spec (`dispatch_land.py` `execute_dispatch_land` through
   `resolve_story_spec_path`) reads the ticket's plan through `pyforge.core.ticket_tree`.
6. Statuses go through the table of Story 139.11 (`ticket_status`); no status literal of this Story's own; a pin is
   lowered, never raised. `core/dispatch_landing.py:82` (the v6 ledger rank) retires here.

## Boundaries & Constraints

**Always:** each test first and red, its log in the lane's scratch; reach the store only through
`pyforge.core.planning_store` and `pyforge.core.ticket_tree`; fixture stores built with
`pyforge.testing_kit.ticket_store`; the landing proved end to end only on scratch repositories with a bare remote.

**Never:** a real landing, push, pull request or merge; `tickets.py mark` on the lane's own store; commit under
`_bmad-output/` except this plan; edit a `tickets.toml`, `SPEC.md`, memlog, ledger or Dream; a status literal of this
Story's own.

## Acceptance Criteria

As the Story's Given / When / Then / And in the archived `epics.md` (`### Story 139.6:`), read on a kit-built store,
with the lead's decisions above.

## Binding

- Capability: spec-pyforge-marshal:MARSHL-CAP-229 and MARSHL-CAP-230 (amended 2026-12-06); FR-136 and FR-137; MARSHL-CAP-162, MARSHL-CAP-213,
  MARSHL-CAP-233, MARSHL-CAP-234, MARSHL-CAP-251, MARSHL-CAP-265, MARSHL-CAP-269 and MARSHL-CAP-277 re-derived where their text names the ledger; AD-29 and
  AD-42 amended by this Story's change.
- Dream: `docs/dreams/pyforge-marshal.md` (2026-12-06, 2026-12-07, 2026-12-10); rulings (a), (b), (ae), (bg), (cb).
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', read as the converted-tree rules read it.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` -- expected: no failing id the start commit lacked
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test` -- expected: no failing id the start commit lacked
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_planning_store_has_one_resolver.py -q` -- expected: exit 0
- `pixi run --frozen -e pyforge-guild lint-types` -- expected: exit 0

</intent-contract>

## Result

Built in two sessions on this lane (the second was the lead's continuation of 2026-12-12). What is built:

- **The mark.** `dispatch_land.mark_plan_done_on_origin_main` is the one call of `pyforge.core.ticket_tree.mark(...,
  ticket_status.DONE)` in marshal (held by `tests/meta/test_ticket_mark_done_has_one_caller.py`). It runs on a
  throwaway detached worktree of a freshly fetched `origin/main` (`GitVcs.commit_onto_remote_tip`), never the
  operator's checkout; the publish passes the fence, commits only what the mark changed and pushes fast-forward,
  retrying a non-fast-forward, then reads the plan back. A failed mark or readback is `MRS-DISP-071` (ERROR).
  Its callers: `dispatch_land_finalize` (after the forge merge), `marshal land` (each wave key, on the merge path and
  the already-landed path; the lead's decision 4) and `deploy reconcile-completions` (a hand-landed ticket whose plan
  reads `in-review` or `built`). `marshal land` and `deploy reconcile-completions` journal each mark as an AD-6
  intent and outcome; a plan that already reads `done` on `origin/main` is no error (see the fix part below).
- **Refusals before any push.** `execute_dispatch_land` reads the ticket's plan through `ticket_tree` and refuses
  with `MRS-DISP-072` a ticket whose status the 139.11 table does not mark land-only (or one with no plan), and with
  `MRS-DISP-073` one whose plan already reads `done` at `origin/main` (MARSHL-CAP-244).
- **No sprint ledger and no feed on the landing path.** Finalize, `marshal land` and `deploy reconcile-completions` no
  longer read or write the sprint ledger, the Tier-3 feed or the epic roll-up, and finalize and `marshal land` publish
  no v6 story spec or `epics.md` line; the heal no longer unions a ledger. What still reads or writes the v6
  `planning-artifacts/` place is not built away here and is the fourth `deferred:` row's: `deploy reconcile-completions`
  still scans the landed ticket's Tier-3 spec and promotes it into `planning-artifacts/specs/` as its second commit
  (`cli/deploy.py:3592`, through `_scan_promotions` at `:750`), as `deploy promote` does (`:1093`); `deploy recover-spec`
  reads `planning-artifacts/epics.md` (`:1395`); `dispatch_land.py` reads a spec's memlog there for the spec-surface
  check (`:590`, `:661`); and `deploy refresh-feed` (`:3170`) is a Tier-3 feed verb. `marshal land`'s deferred-work
  promotion finds the initiative's ledger through `planning_store` and reports a slug that names no station
  (`MRS-LAND-010`) instead of doing nothing. Deploy's orphan scan reads the ticket keys (each ticket's `v6_key`). The
  supervisor's blocked-twin publish retired (the lead's decision 3): a blocked halt stays on the story branch.
  `core/dispatch_landing.py` lost the v6 ledger rank.
- **The fence** admits only a station's initiative folder; the pre-move `planning-artifacts/` half retired.
- **Retired codes**, none of which can fire any more: `MRS-LAND-011`, `MRS-DEPLOY-025`, `MRS-DEPLOY-027`,
  `MRS-DISP-051`.
- **The narrowed grep clause** (`tests/meta/test_landing_path_names_no_feed_or_ledger.py`): `cli/land.py`,
  `cli/deploy.py` and `core/promotion.py` hold no hit and join the landing modules; the hits left in
  `core/findings.py` (6), `core/verdict.py` (2), `core/gate.py` (1, Story 139.8) and `cli/config.py` (1) belong to
  other Stories' verbs, each pin naming its owner.

Not built, as the lead's decisions direct: `scripts/promote_sprint_status.py` and the `sprint-ledger-sync` task stay
whole (callers outside the Surface; first `deferred:` row). The drain's v6-ledger fallback is left whole for Story
139.5 (decision 3); `cli/land.py` keeps `_parse_sprint_ledger_statuses` parked for it (`cli/dispatch.py` imports it).

## Fix after review, 2026-12-12

The separate review sent this Story back once (`SB1`, `SB2` and the lead's additions). Each fix was written as a test
first and shown red (on the untouched tree, or with the guard removed); the lane's scratch holds the logs.

- **SB1, four guards no test held.** (a) The mark's read-back (`dispatch_land.py`, the status check after the publish):
  `test_dispatch_land_marks_the_plan.py` makes the script's stand-in write `in-progress`, so the push succeeds and only the
  read-back can name `MRS-DISP-071`. (b) The mark's push opt-out: the same module installs a `pre-push` hook that refuses
  unless `PYFORGE_PREFLIGHT_SKIP=1` and logs the reason, so the mark reaches `origin/main` only on the opt-out and the
  hook's log names the sha, the plan's path and `story 1.1` (MARSHL-CAP-277's success sentence, now exercised on the mark
  route). (c) The mark route's fence (`adapters/vcs_git.py`, `_publish_onto_remote_tip_once`):
  `test_vcs_git_commit_onto_remote_tip.py` writes a second path (`extra.txt`, a pre-move `planning-artifacts/` path, the
  guild initiative) with a reason given and expects `VcsCommandError` naming 'initiative folder', the tip unchanged.
  (d) The guild initiative is no station's: `test_is_planning_artifact_path` gains the guild case. The reviewer's four
  mutants are killed, each by the test named.
- **SB2, a plan that already reads `done` is no error.** `mark_plan_done_on_origin_main` fetches `origin/main` again when a
  publish failed after the write found the plan, and returns `None` when the plan reads `done` there (an empty write on
  such a plan is the case); any other failed publish stays `MRS-DISP-071`. Tests: the second call is clean and pushes
  nothing (package half, and the real script in the live half); a mark another clone already pushed is read as `done`
  after a fresh fetch; an empty write on a plan that is not `done` stays an error; `marshal land` run twice over a merged
  wave exits 0 (it exited 4); `deploy reconcile-completions` run twice before a pull leaves no open intent.
- **AD-6 for the wave mark (the lead's addition).** `_mark_wave_plans_done` journals an intent before each mark and an
  outcome after it (kind `land-plan-mark`, one pair per ticket); a failed mark leaves its intent open. The next run
  reconciles an open intent once the plan reads `done` in the tickets its checkout holds
  (`dispatch_land.done_ticket_keys`, shared with `deploy reconcile-completions`), else it stays open under
  `MRS-DEPLOY-021`. Tests: the pair per ticket; a failed mark leaves its intent open and marks the rest; a run stopped
  between the two is closed by the next run; an open intent stays open while the plan does not read `done`.
- **Text made true.** The Result's third bullet and the fourth `deferred:` row (medium, owned by a marshal Story minted
  at wave 2 close) name what still reads or writes `planning-artifacts/`; the first row's caller list is completed.

Left, with the lead's owners: `.github/workflows/pyforge-station-tests.yml:426` (the cutover change that deletes the
script); `tests/durations/pyforge-marshal.json` (about 30 deleted ids: the wave close's regeneration); the steward trigger
map's entry for `tests/unit/_landing_store_support.py` (the integration change); the contract rows below, at close.

Proposed, not applied (`contract.md` and the Spec are the lead's):

- `contract.md`, the finding-code table after `MRS-DISP-068`: `MRS-DISP-069` `error`, `MRS-DISP-070` `error`,
  `MRS-DISP-071` `error`, `MRS-DISP-072` `error`, `MRS-DISP-073` `error`. The build's earlier rows to remove stand:
  `MRS-DEPLOY-025`, `MRS-DEPLOY-027`, `MRS-DISP-051`, `MRS-LAND-011`.
- The sentence the And asks for (the read doctor's `ledger-direction` source, `pyforge.doctor.sources.ledger.gather_direction`,
  takes `main`'s commit subjects through the grammar of `pyforge.core.landing_evidence`, and compares them with a
  ledger's `done` rows): 'A landing leaves two facts on `origin/main` for a reader that compares what landed with what is
  done: the merge commit, whose subject is in the grammar `pyforge.core.landing_evidence` parses, and after it one commit
  by marshal, subject `marshal: mark ticket <ref> of <station> done after its landing`, that changes only that ticket's
  plan under the station's initiative folder to `status: done`. Marshal writes no sprint ledger and no feed. A reader such
  as doctor's `ledger-direction` source finds the landed key in the first fact and the status in the second; a landed key
  whose plan does not read `done` is a mark that failed (`MRS-DISP-071`), never a ledger left to sync.'

### Reviews and `done`, 2026-12-12 (the lead session)

Two review rounds, so `review_loop_iteration` is 2. The separate review (reviewer `a334343c0c63f7d72`, lane
`v7-w2-marshal-i`, `ddac409f0e..805408918a`) sent this Story back once: SB1, four guards that survived their removal
(the mark's read-back, its push opt-out, the fence of the mark route, and the guild initiative's exclusion from the
fence), and SB2, a mark on a plan that already reads `done` was `MRS-DISP-071` where the retired ledger promotion was
idempotent. The lead session added the wave mark's intent and outcome pair, the Result sentence made true and the
completed caller list. One fix session built them (`806689847a`, the "Fix after review" part above). The narrow
re-review by the same reviewer passed it: four mutants killed, SB2's wider reach sound, the AD-6 pair sound, and the
contract rows `MRS-DISP-069` to `-073` true of the code (`core/verdict.py:1271-1277`).

Measures, as the reviewer took them: in the first review 33 mutants, 28 killed, 4 real survivors (all SB1) and 1
equivalent; 77 failing ids at the head against 78 at the start, none new; the store guard 15 passed; `lint-types`
exit 0; the ratchets the same. The lead session's run on the landed wave tip (`c811f4e934`): the lane's 26 test files
and the skill meta-tests, 1,966 passed and 1 red that predates this Story.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. After the first build session the Story was not complete, since the Approach retires the ledger promotion with its
   script and task: a continuation build on the same lane finished it, and one review then covered the whole Story. A
   checkout from before the move keeps the v6 read until Story 139.5, and finalize's `MRS-DISP-071` on such a checkout
   is accepted.
2. `_promote_blocked_twin` retires: a `blocked` write is the operator's act, never a landing's. `marshal land` marks each
   wave key through `mark_plan_done_on_origin_main`. `deploy reconcile-completions` marks only plans that read
   `in-review` or `built`. A slug that names no station is a `MRS-LAND-010` warning. `MRS-DEPLOY-024` and
   `MRS-DEPLOY-026` keep their numbers with new meanings.
3. The review's send-back went to one fix session; the wave mark's intent and outcome pair (AD-6) was added as fix-now.
   The wider reach of SB2 (any failed publish after the write found the plan, when the plan then reads `done`) is
   accepted: the goal state holds.
4. Deploy's spec promotion, `recover-spec` and `refresh-feed`, which still read or write `planning-artifacts/`, wait for
   one marshal Story to be minted at the wave 2 close on the execution branch ("deploy's spec promotion, recover-spec
   and refresh-feed retire or move to the ticket tree"): a planning-queue item, recorded as the medium deferral above.
   The workflow path filter at `.github/workflows/pyforge-station-tests.yml:426` is the cutover change's, which deletes
   the script. The durations file is regenerated at the wave close.
5. At this close: `contract.md` loses the four retired rows and gains `MRS-DISP-071` to `-073` (the rows `-069` and
   `-070` were already there, from Story 139.2's close) and a paragraph that states what a landing leaves on
   `origin/main`, with the reviewer's corrected sentence about doctor's `ledger-direction` source in place of the
   builder's; the status tags of MARSHL-CAP-229 and MARSHL-CAP-159 read built. MARSHL-CAP-230's tag stays unbuilt, since
   it also names doctor's own chain entry for the detector, and the text of MARSHL-CAP-277 and of the other capabilities
   this Story re-derives is left for the lead session's spec-text pass.

Landed on the wave's branch by cherry-pick: lane `v7-w2-marshal-i`, 24 commits, `8cd26ec1ab` (the plan, ready for
development) to `c811f4e934` (the plan, fix after review). The landed files equal the lane's except the compiled
skill and two files that carry other Stories' lines (every lane line is present).

Stays open: eight deferral entries in this plan, two medium (the script and its task kept whole; deploy's v6 spec
verbs) and six low; the wave 2 integration change (the trigger-map declaration, the swallowed fence error); the wave
close (the durations file); the cutover change (the workflow path filter and the script's deletion); the marshal Story to
be minted for deploy's spec verbs; doctor Story 83.5, which moves doctor's `ledger-direction` source off the tracked
sprint ledger. No operator-run proof is owed.

## Spec Change Log

- 2026-12-12: written on branch `v7-w2-marshal-i` from the Story's text in the archived `epics.md` and the lead
  session's decisions of 2026-12-12, released by ruling (cb). `draft`, then `ready-for-dev`.
- 2026-12-12: build started; `in-progress`.
- 2026-12-12: built in part (see Result); `in-review`.
- 2026-12-12: continuation build started on the same lane (the lead's decision of 2026-12-12); `in-progress`.
- 2026-12-12: continuation built (see Result); `in-review`.
- 2026-12-12: sent back by the separate review; fix session built (see Fix after review); `in-review`.
- 2026-12-12: passed the narrow re-review; closed `done` by the lead session (see "Reviews and `done`" in Result).

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-158` (FR-136) and `MARSHL-REQ-159` (FR-137). Restored: `MARSHL-REQ-158` from `archive-v6/epics.md` line 12886 (Story 139.6's `**FR/AD:**` line: `FR-136`); `MARSHL-REQ-159` from `archive-v6/epics.md` line 12886 (Story 139.6's `**FR/AD:**` line: `FR-137`).

Also added 2026-12-19 by marshal Story 140.2: the entry covers `MARSHL-REQ-203` (FR-203). Restored: `MARSHL-REQ-203` by operator ruling (dz) of 2026-12-19 (group B of `uncovered-proposals.md`, all 63 covered as proposed): the PRD's arrow ties it to `MARSHL-CAP-251`, which Story 139.6 covers.
