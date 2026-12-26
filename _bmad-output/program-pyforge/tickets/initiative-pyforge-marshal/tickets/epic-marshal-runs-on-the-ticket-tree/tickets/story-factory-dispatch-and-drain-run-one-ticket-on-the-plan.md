---
title: '139.2: factory dispatch and drain run one ticket on the v7 build contract'
type: chore
ticket: 2
created: '2026-12-12'
status: done
story: 139-2-factory-dispatch-and-drain-run-one-ticket-on-the-v7-build-contract
spec: spec-pyforge-marshal
difficulty: 'high'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/drain_plan.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_harness_done.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_completion.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_spec_frontmatter.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/spec_surface.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/spec_difficulty.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_reverify.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/harness_bmadbuild.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/ports/build_harness.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_supervisor/__main__.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_verify.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/findings.py", "src/shared/packages/pyforge-marshal/tests/unit/", "src/shared/packages/pyforge-marshal/tests/meta/", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/contract.md", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_stale.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/spec_binding.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/antigravity.toml", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/claude.toml", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/cursor.toml", "_bmad-output/harness-profiles/cursor.toml"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/story-the-story-feed-and-the-story-key-come-from-the-t-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/story-a-dispatch-worktree-is-its-own-project-root-plan.md
  - .agents/skills/bmad-agent-dev/workflow.md
  - .agents/skills/bmad-agent-dev/step-01-clarify-and-route.md
  - _bmad/method/scripts/tickets.py
  - docs/dreams/pyforge-marshal.md
  - docs/dreams/pyforge-steward.md
warnings: []
deferred:
  - summary: >-
      The declaring-file rule has no test, and the plan fallback it holds cannot be reached from the feed.
    evidence: |-
      2026-12-12, the separate review of Story 139.2. Mutants m22 to m25, m62 and m63 of `ticket_declaring_file`
      survive; the script's `next` rows carry no `plan` key, so the plan branch is unreachable from the feed. The
      review gave the severity as medium-low; the higher is written. Owner: a follow-up of Story 139.2 or of Story
      139.4 (the review's words; the lead session has named none).
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py:5684
    severity: medium
  - summary: >-
      The supervisor's call into the spec resolver (`worktree=worktree`) is pinned by no test.
    evidence: |-
      2026-12-12, the separate review of Story 139.2. Mutant m53 survives. The review gave the severity as medium-low;
      the higher is written. Owner: the integration fixture of Story 139.10, which the lead session's notes of
      2026-12-12 place with Story 139.21 if its builder takes it, else with a new marshal Story.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_supervisor/__main__.py:2664
    severity: medium
  - summary: >-
      The dispatch's policy-path resolver repeats the one in `cli/config.py`.
    evidence: |-
      2026-12-12, the separate review of Story 139.2. `dispatch_policy_path` applies the initiative-folder rule to the
      root it is given; `conventional_project_policy_path` takes no root. The builder's hand-back asks that it gain a
      root parameter in the Story that owns `cli/config.py`. No owner Story is named.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_verify.py:756
    severity: low
  - summary: "The fleet's missing-spec escalation tells the operator to write a `spec-<epic>-<seq>-*.md` file, where a ticket of the tree has a plan."
    evidence: "`gather_fleet_missing_spec_escalations` reads the backlog from the ticket tree but asks `expected_story_spec_glob` for the file to name, with no test of whether the station's stories are tickets (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py` line 4719, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch.py` line 405). A station of the tree that reached it would be told to author a file no reader reads. In practice the escalation is quiet there: a ticket that is not found is never in the not-started backlog. Fix: name the ticket's plan path, or skip a station whose stories are tickets. Steward's review of its Story 165.9 found the same debt."
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py:4719"
    severity: medium
  - summary: "A `dispatch --stories` campaign skips the `<station>:<ref>` form the queue file accepts, without a word."
    evidence: "`explicit_story_backlog` reads each `--stories` item through `normalize` and drops the ones it refuses (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_fleet.py` lines 535 to 543), so `marshal:139.2` leaves the campaign with no finding, while the queue file takes that form. Fix: strip the station's own prefix, refuse another station's, and report an item that cannot be read."
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_fleet.py:513"
    severity: low
  - summary: "Ticket mode needs the station's initiative to hold a breakdown, so marshal keeps a second mode, story files in a project folder, that no station uses."
    evidence: "`ticket_initiative` returns `None` for an initiative with no `tickets/tickets.toml` and no epic breakdown (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch.py` lines 224 to 237), and its callers then read story files from `planning_specs_dir`. All nine initiatives hold a breakdown; the integration fixtures that lay out a project folder are what keeps the second mode alive. Fix: restate those fixtures as stores the testing kit builds, then remove the mode."
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch.py:224"
    severity: low
---

<intent-contract>

## Intent

After the conversion no story spec is there: a story is a ticket of its station's initiative, v7's build resolves it
with `tickets.py find`, ends at `built`, marks a blocked ticket itself and never writes `done` on a first pass.

**Approach:** when the station's initiative holds a breakdown, a `tickets/tickets.toml` of its own or of an epic (the
rule Story 139.4 set: the tree decides, no flag), a dispatch resolves the reference with `find` and requires the feed
to list it as startable, both before any worktree; it reads the ticket's declared `surface` and `difficulty` from its
story file (its plan's only where the story file declares none); it names the ticket to the session by its initiative
folder and reference (or the path of an existing plan) and writes no status; it reads the result from the plan's
frontmatter: `built` goes to the verification and landing seam, `built` with the flag literally `true` gets one more
review launch, `blocked` reports its `blocked_reason` and is never landed. Nothing here calls `mark`. Tests first,
red.

Ledger key: `139-2-factory-dispatch-and-drain-run-one-ticket-on-the-v7-build-contract`. Type / Effort / Deps: chore /
L / S-139.1, S-139.3, S-139.4 (merged into this lane from `v7-w2-marshal-c`, `v7-w2-marshal-a2` and `v7-w2-kit`).
Flag: none (a chore).

## Boundaries & Constraints

**Always:** each test first and red, its log in the lane's scratch; reach the store only through
`pyforge.core.planning_store` and `pyforge.core.ticket_tree`; build fixture stores with
`pyforge.testing_kit.ticket_store`; every launch in a test goes through a fake.


## Acceptance Criteria

As the Story's Given / When / Then / And in `tickets.toml` (`### Story 139.2:`), read on a kit-built store.

## Binding

- Capability: spec-pyforge-marshal:MARSHL-CAP-159 (amended 2026-12-06 and 2026-12-07) and MARSHL-CAP-169 (amended 2026-12-06);
  FR-193; MARSHL-CAP-160, MARSHL-CAP-161, MARSHL-CAP-162, MARSHL-CAP-163, MARSHL-CAP-166 and MARSHL-CAP-252 realized; AD-32, AD-33 and AD-75 as written.
- Dream: `docs/dreams/pyforge-marshal.md` (2026-12-06, 2026-12-07); rulings (b), (ae), (ag), (ah), (ai), (aw), (cb).
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', read as the converted-tree rules read it.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` -- expected: no failing id the start commit lacked
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test` -- expected: no failing id the start commit lacked
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_planning_store_has_one_resolver.py -q` -- expected: exit 0
- `pixi run --frozen -e pyforge-guild lint-types` -- expected: exit 0

</intent-contract>

## Result

Built on branch `v7-w2-marshal-e` (start: the merge commit `ee2e12ac1f`, lanes c, a2 and kit merged into the
provisional base `b04c01cc82`). Until Story 139.6 lands, marshal marks no plan `done`: no module this Story changes
calls `pyforge.core.ticket_tree.mark`, and six of the nine launching tests assert that their fake runner recorded no
`mark` call (the separate review found that the other three do not).


**Then, each with its test** (`tests/unit/test_dispatch_runs_one_ticket.py` = L, `tests/unit/test_ticket_dispatch_readers.py` = P):
- no declared `surface` refuses before any worktree: L `test_a_ticket_whose_story_file_declares_no_surface_refuses_before_any_worktree` (`MRS-DISP-070`; see the lead's decision on the code)
- `built` handed to the landing seam once, still `built`, no `mark`: L `test_a_built_plan_is_handed_to_the_landing_seam_and_still_reads_built`
- `blocked` reports `blocked_reason`, never landed or marked: L `test_a_blocked_plan_reports_its_reason_and_is_never_landed_or_marked`, P `test_a_plan_left_blocked_reports_its_blocked_reason_and_is_not_landed`
- unresolvable reference refuses with a registered code before any worktree: L `test_a_reference_find_cannot_resolve_refuses_before_any_worktree` (`MRS-DISP-005`)
- `built` + `false` zero launches, `true` exactly one: L `test_a_built_plan_is_handed_to_the_landing_seam_and_still_reads_built`, `test_a_built_plan_whose_flag_is_true_goes_back_for_exactly_one_more_review`
- drain over two tickets, second only after the first reads `done`; failing landing never starts the second: L `test_a_drain_runs_two_tickets_in_the_feed_s_order_the_second_after_the_first_reads_done`, `test_a_drain_whose_landing_fails_never_starts_the_second_ticket`
- plan-only commit is completed, not hollow: P `test_a_commit_that_changes_only_the_plan_is_a_completed_session_not_a_hollow_one`
- journal names station and reference: L `test_the_journal_names_the_station_and_the_reference`
- missing Tier-3 folder: L `test_a_missing_tier3_folder_is_created_where_the_dispatch_writes_and_refuses_nothing`, P `test_dispatch_runs_live_under_the_station_s_execution_dir`
- stale-run remedy: P `test_the_stale_run_remedy_names_the_quarantine_folder_under_the_execution_dir`
- verification binds to the plan's `## Verification`: P `test_the_verification_binds_to_the_verification_section_of_the_worktree_plan`; drain --plan: L `test_the_drain_plan_reads_a_ticket_as_dispatch_does_and_binds_its_verification_to_its_plan` (kills the 139.4 review's mutant M18)
- hook records: `tests/meta/test_harness_profiles_live_verified.py` (Claude and Antigravity re-pointed; Cursor's pair handed to the lead)
- ticket mode needs a breakdown: P `test_an_initiative_dispatches_tickets_once_it_holds_a_breakdown`

Red first: every new or restated test failed before its change; logs under the lane's scratch `logs/rf-*.log`,
`logs/redfirst-pkg.log` and `logs/m18b-red.log`, `logs/dp-red.log`.

**Bar:** No test id fails at the final commit (`4a0f5dd7a6`) that did not fail at the start (`ee2e12ac1f`): package half 7 failing at both (`test_dispatch_cfe_commit`), its second segment 0 at both; live half 99 at the start, 71 at the end, 28 repaired (the station-policy reads of `test_dispatch_retry`, `test_dispatch_live_tree` and `test_mcp_registration`), none new. Both halves still exit 1 on ids that failed before this Story. `lint-types` exit 0; the resolver guard exit 0.

### Reviews and `done`, 2026-12-12 (the lead session)

One separate review, on the lane's head `e85059205a`, passed this Story with deferrals and no send-back: one round,
so `review_loop_iteration` is 1. Measures, as the reviewer took them: the ten Story test modules, 233 passed at the
head; 63 mutants, 42 killed, 21 survived and 3 equivalent; 44 probes through the builder's fakes on scratch stores; the
package half the same 7 failing ids at both ends (all `test_dispatch_cfe_commit`); the live half 71 failing ids
against 99 at the start, none new and 28 repaired; `lint-types` exit 0; the store guard 15 passed. The review found
that every refusal comes before any worktree (`MRS-DISP-005` for an unknown reference, `MRS-DISP-070` for a ticket
that is not startable, `MRS-DISP-050` for one that cannot be bound, and `MRS-DISP-002`, `MRS-DISP-001` and
`MRS-DISP-041` for bad input), that marshal calls no `mark`, that the follow-up review runs once per run, and that a
drain over a dependency chain lands one ticket and stops until Story 139.6 lands: whoever runs a drain is to be told
so. The review gave two plan sentences as wrong; both are corrected above (the Approach named the rule as the
initiative folder existing, where the shipped rule is that the initiative holds a breakdown; the Result said every
launching test asserts no `mark` call, which holds for six of nine).

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words): the lane was landed by cherry-pick, 15 commits, and its 11 test
files pass on the wave's branch (570 passed, exit 0) with the store guard (15 passed). The lead session added the
contract row `MRS-DISP-070` (`error`) itself, as `772819213e`; the row `MRS-DISP-069` came with Story 139.10's close,
so this close adds no contract row. Cursor's hook-record pair is not part of this close: it stays with the wave 2
integration change (`data/harness_profiles/cursor.toml:48`, `_bmad-output/harness-profiles/cursor.toml:27`, and the
`cursor` entry and the `name != "cursor"` condition of `tests/meta/test_harness_profiles_live_verified.py`). The three
unbuilt status tags of this Story in marshal's Spec read built; the tag that names Stories 139.2 and 139.6 on the
success of MARSHL-CAP-159 stays, since the `done` write is Story 139.6's. Information for Story 139.6 from the review:
`_derive_followup_review` receives the story file's text on the tree, so the landing's `_latest_story_followup_review`
does not see a follow-up run.

Landed on the wave's branch as `9245b21c7a` (the plan, `ready-for-dev`) to `77a2df35b3` (the plan, `in-review`).

Stays open: ten deferrals in this plan, five medium and five low. Marshal Story 139.18 owns the fleet's missing-spec
escalation; Story 139.5 and Story 139.6 own the readers beside the launch; the adapters' gather has no settled owner
(Story 139.17 or 139.21); the declaring-file rule's test gap goes to a follow-up of Story 139.2 or 139.4, and the
supervisor's unpinned call and the ticket-mode fixture to Story 139.21 or a new marshal Story. No operator-run proof is
open.

## Spec Change Log

- 2026-12-12: written on branch `v7-w2-marshal-e` from the Story's text in `tickets.toml`, released by
  ruling (cb). `draft`, then `ready-for-dev`.
- 2026-12-12: built; `in-progress`, then `in-review` for the separate review.
- 2026-12-12: `done`, closed by the lead session after one separate review (it passed with deferrals and no
  send-back; `review_loop_iteration` is 1). Two plan sentences are corrected (the Approach's rule, and the count of
  launching tests that assert no `mark` call); five deferrals are added from the review and the lead session's
  notes, and the five the plan held now name their owners.

## Covers

The entry covers `MARSHL-REQ-193` (FR-193).

Also named 2026-12-19 by marshal Story 140.2, so that the plan carries every id its entry covers: `MARSHL-CAP-229`.
