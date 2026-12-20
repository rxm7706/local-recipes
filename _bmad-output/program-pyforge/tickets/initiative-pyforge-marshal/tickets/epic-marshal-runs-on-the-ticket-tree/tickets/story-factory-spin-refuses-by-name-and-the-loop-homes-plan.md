---
title: '139.7: factory spin refuses by name and the loop homes are parked'
type: chore
ticket: 7
created: '2026-12-12'
status: done
story: 139-7-factory-spin-refuses-by-name-and-the-loop-homes-are-parked
spec: spec-pyforge-marshal
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/spin.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/init.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/refresh.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/refresh.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/status.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/status.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/main.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/harness_bmadloop.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/ports/harness.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/findings.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/verdict.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/retire.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/supervisor/__main__.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/config.py", "src/shared/packages/pyforge-marshal/tests/unit/", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/contract.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/contract.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - docs/dreams/pyforge-marshal.md
  - docs/dreams/pyforge-steward.md
  - .agents/skills/pyforge-marshal/SKILL.md
  - src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py
warnings: []
deferred:
  - summary: >-
      `marshal adapters smoke` still writes a bmad-loop policy into an ephemeral home of its own and starts a bmad-loop
      run there; it is the one writer of a bmad-loop policy this Story does not park.
    evidence: |-
      2026-12-12, read on `v7-w2-marshal-c` at `5149873414`: `cli/adapters.py:1931` calls `harness.run_smoke(...)`,
      `adapters/harness_bmadloop.py:1910`. `cli/adapters.py` is not on Story 139.7's Surface. The CAP-309 intent says
      no verb writes a bmad-loop policy whose `[stories] source` names a feed that no longer exists. Closes when the
      smoke refuses with `MRS-SPIN-019` while `core.status.LOOP_HOMES_PARKED` holds, shown red first, or when a
      ruling keeps it as the one probe of a released bmad-loop.
      The separate review of Story 139.7 (D5, medium) names the same writer at `cli/adapters.py:1753`
      (`write_policy_toml`) and at `adapters/harness_bmadloop.py:822`. The lead session decided on 2026-12-12 that the
      smoke stays unparked: the un-park condition (1) is a released bmad-loop whose ticket mode marshal has verified
      against its harness range, and the smoke is the tool that verifies it. It is named in the operator's wave report.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/adapters.py:1931
    severity: medium
  - summary: >-
      Steward reads a parked home's preflight as "ok (with warnings)" and does not read the new `home_state` field.
    evidence: |-
      2026-12-12. `pyforge.steward.upgrade.run_loop_home_gate` (`upgrade.py:4008` at `b04c01cc82`) passes `clean` and
      `warn`; `_homes_tally` (`upgrade.py:4123`) counts a parked home as ok with warnings; `MarshalLoopHome`
      (`upgrade.py:3774`) has no `home_state`. Steward's to decide; marshal's side is built. Closes when steward
      reports a parked home as parked, or rules that the warning tally is enough.
      Read again at the close, 2026-12-12: the lines moved when `upgrade.py` was rewritten; `run_loop_home_gate` is at
      line 2766, `_homes_tally` at line 2881 and `MarshalLoopHome` at line 2532, and none of them reads `home_state`.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py:2766
    severity: low
  - summary: >-
      Doctor's test of the Tier-3 shapes no longer sees the `sessions` segment of marshal's scan, because marshal's
      `_tier3_path` helpers now return through `execution_dir`; doctor's scan must resolve `execution_dir`.
    evidence: |-
      2026-12-12, the separate review of Story 139.7 (D1, medium). `test_marshal_ast_scan_covers_expected_segments`
      in `src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py` fails at line 749 with "scan no longer sees:
      ['sessions']". The cause is the three helpers `_tier3_path` in `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/spin.py` (line 1042),
      `src/shared/packages/pyforge-marshal/src/pyforge/marshal/supervisor/__main__.py` (line 725) and `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/retire.py` (line 192). One new red id in the live half of
      doctor's suite when this lane lands. Owner: doctor Story 83.8 (its Surface holds the test file; the running notes
      say the id is also in the brief of its builder).
    location: src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py:749
    severity: medium
  - summary: >-
      The text forms of `marshal homes` and `marshal status` do not show a parked home as parked; only the JSON forms
      carry `home_state: "parked"`.
    evidence: |-
      2026-12-12, the separate review of Story 139.7 (D4, medium). `_render_text_homes` in `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/init.py`
      (from line 1142) prints a home's slug, path, branch, active project and desynced flag (lines 1148 to 1151) and no
      `home_state`; the state text of `marshal status` is set from `home["state"]`, the run state, at line 2753 of
      `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/status.py`. The Then of this Story asks only for `homes --format json`, which holds. The lead session sent
      the deferral to Story 139.18 (fleet-picture, watch and status read the ticket tree), whose Then now asks for the
      text forms.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/init.py:1148
    severity: medium
  - summary: >-
      The compiled marshal skill still cites `cli/spin.py` at lines that moved, and still describes `factory spin` as a
      launch.
    evidence: |-
      2026-12-12, the separate review of Story 139.7 (D7, low). `.agents/skills/pyforge-marshal/0.1.4/pyforge-marshal/SKILL.md`
      line 119 holds `[SRC:src/pyforge/marshal/cli/spin.py:L1181-L1249]`, which was not moved, and lines 3, 113 and 114
      still describe `factory spin` as a launch. Owner: Story 139.20 (marshal's skill and persona read v7), whose And
      names both.
    location: .agents/skills/pyforge-marshal/0.1.4/pyforge-marshal/SKILL.md:119
    severity: low
---

<intent-contract>

## Intent

**Problem:** from the cutover marshal must launch no bmad-loop run, because the released bmad-loop reads a sprint feed
the ticket tree no longer writes, and its ticket mode is unreleased. Today `marshal factory spin`, `attach` and
`resume` still launch, `marshal refresh` renders `.bmad-loop/policy.toml` with `[stories] source = "sprint-status"`,
and `marshal preflight` checks a story feed that no longer exists.

**Approach:** one registered code, `MRS-SPIN-019` (WARN), names the parked state, the reason and the two conditions that
end it (MARSHL-CAP-309: a released bmad-loop whose ticket mode marshal has verified against its harness range; then one Story
that proves `factory spin` in one home). The three verbs stay listed, their help marked `[parked]`, and their parser
handler refuses with the code on standard error and marshal's usage exit, as a verb whose switch is off does; the
launch machinery (`run_spin`, `run_attach`, `run_resume`) stays, unreached, for the Story that un-parks. `marshal homes`
and `marshal status` give each home `home_state: "parked"` and the reason; `marshal refresh` reports its render step
`skipped` with the reason and never calls `write_policy_toml`; `marshal preflight` reports the parked finding in place
of the story-feed check and its Tier-3 drift check; `marshal config --write-harness-policy` refuses with the same code.
The Tier-3 paths of spin, the supervisor and retire answer through `pyforge.core.planning_store.execution_dir`.

Ledger key: `139-7-factory-spin-refuses-by-name-and-the-loop-homes-are-parked`. Type / Effort / Deps: chore / M /
steward:S-164.8 (done on this tree). Flag: none (a chore).

### Readings this Story makes

1. **Why nothing is built yet (for the lead).** Two changes this Story needs sit in files the launch brief gives to
   the other marshal lane (Stories 139.4 and 139.10): `core/findings.py` (no code can be emitted until it is in
   `REGISTERED_CODES`) and the `marshal preflight` code of `cli/init.py` (the When says preflight reports the parked
   state in place of the story-feed check). The brief says to stop and report such a change, and a Story left
   half-built is worse than one not started: building the rest would leave `refresh` parked while `factory spin`
   still launches. The exact two changes:
   - `core/findings.py`, in `REGISTERED_CODES`, one line after `"MRS-SPIN-018",` (line 2151 at `b04c01cc82`):
     `"MRS-SPIN-019",` with a comment naming Story 139.7 and MARSHL-CAP-309; and in `core/verdict.py` (not on that lane's
     list) `"MRS-SPIN-019": Verdict.WARN,` after `"MRS-SPIN-018": Verdict.WARN,` (line 1374).
   - `cli/init.py`, `run_preflight`, the block `# --- story feed ---` (lines 1669-1673) and the Tier-3 drift block it
     gates (1675-1718): while the homes are parked, `data["story_feed"]` is `{"parked": true, "reason": …}`, one
     `MRS-SPIN-019` WARN finding is added, `harness.story_feed_error` is not called and the drift check does not run;
     `_render_text_preflight` prints the parked line in place of `story_feed:`.
   Question: may this lane make those two changes (they are small and away from the lines Story 139.10 names: a new
   `MRS-DISP` code and a check of `core.standalone` / `bmad.workspace`), or does Story 139.7 wait until Story 139.10
   lands? Recommendation: allow both; the registry line and the story-feed block do not overlap Story 139.10's hunks.
   **Answered 2026-12-12 by the lead session:** build now, on top of `v7-w2-marshal-b` (merged at `f99162bcab`, no
   conflict); both changes granted, with the `core/verdict.py` line and the skill's line anchors as out-of-Surface
   edits.
2. **One code, WARN.** The Then wants the refusal to exit with marshal's usage code and `marshal preflight` on a parked,
   otherwise sound home to exit 0 with the parked finding. One code has one class, so `MRS-SPIN-019` is WARN (preflight
   exits 0) and the refusal exits `EXIT_USAGE` directly, as `FlagOff` does in `cli/main.py`, printing
   `marshal factory <verb>: MRS-SPIN-019 <reason>` on standard error. `contract.md` lists one code, as the And says.
3. **One switch in code, not a flag.** `core/status.py` holds `LOOP_HOMES_PARKED: bool = True`, `HOME_STATE_PARKED`,
   `PARKED_REASON` and a builder of the finding. Every parked behaviour reads the constant, so the Story that un-parks
   changes one line. It is not a flag: the operator cannot un-park without a Story (ruling (bf)). The tests that held
   the launch, render and feed machinery are restated to set the constant `False` and still hold it; new tests hold
   each parked behaviour.
4. **`marshal status`.** Its rows already carry `state`, the run state of the closed six-value `FLEET_STATES`. The home
   state is a second field, `home_state`, with `home_state_reason`, the same keys `marshal homes` gives; `state` keeps
   its meaning.
5. **No verb writes a bmad-loop policy.** The writers are `marshal refresh`, `marshal config --write-harness-policy`
   (`cli/config.py`, added to `surface:`), spin's `_write_tier_policy` and `_write_retry_escalation` (unreached while
   parked) and `marshal adapters smoke` (`cli/adapters.py:1753`), which writes one into an ephemeral home of its own
   and starts a bmad-loop run there. The last is off this Story's Surface: a `deferred:` entry for the lead.
   Since Story 139.8 (`50ce8bda91`) the live test
   `test_harness_policy_render_live_tree.py::test_cli_writes_the_harness_policy_via_the_convention_layer` passes:
   it writes a policy through `--write-harness-policy`. This Story turns it red and restates it to the refusal.
6. **The story-feed repair of `marshal refresh`** (`_sync_status_step`, `scripts/promote_sprint_status.py --feed-only`)
   stays: retiring it is Story 139.6's.
7. **Fixture slugs.** `execution_dir` raises `PlanningStoreError` for a name that is no station; spin's tests use
   `acme`. `_tier3_path` keeps its signature and answers `execution_dir` for a station; the tests that build a Tier-3
   path are restated to a station slug where the path is what they hold.

### Living CAP citations

- spec-pyforge-marshal:MARSHL-CAP-309 (ready 2026-12-06, re-derived 2026-12-10).
- spec-pyforge-marshal:MARSHL-CAP-8 (the harness range `>=0.11.0,<0.14` stays; `tests/meta/test_manifest_sync.py` holds it).

## Boundaries & Constraints

**Always:**
- Write each test first and show it red; read every verdict from its exit code.
- Prove the parked state on fixtures and fake runners only.

**Never:**
- Never run `marshal factory spin`, `attach`, `resume`, `dispatch` or `drain` for real, or start a bmad-loop run.
- Never touch a real loop home, not even to read it.
- Never move the harness range or a pin; never remove `bmad-loop-resolve`, `bmad-loop-setup` or `bmad-loop-sweep`.
- Never un-park.

## Acceptance Criteria

**Given** the rendered policy names `[stories] source = "sprint-status"`, spin checks the feed through
`HarnessPort.story_feed_error` and `story_feed_keys`, and there are eight loop homes
**When** the three verbs refuse with one registered finding naming the reason and both conditions; `marshal homes` and
`marshal status` give each home `parked`; `marshal refresh` fast-forwards and skips the render; `marshal preflight`
reports the parked state in place of the story-feed check; and no verb writes a bmad-loop policy
**Then** unit tests: the three verbs refuse with `MRS-SPIN-019` and `EXIT_USAGE` and `--help` marks each `[parked]`;
`marshal homes --format json` gives each home `home_state: "parked"` and the reason; `marshal refresh` on a fixture
home fast-forwards it and writes no `.bmad-loop/policy.toml`; `marshal preflight` on a parked, otherwise sound home
exits 0 with `MRS-SPIN-019` and no story-feed error
**And** the harness range and every pin stay; `contract.md` lists the code (handed to the lead); the notes for steward
name its loop-home gate; both suites and `lint-types` exit 0

**Commands (each verdict read from its exit code):** `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` (its two
pytest calls run apart), `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test`,
`pixi run --frozen -e pyforge-guild lint-types`.

</intent-contract>

## Binding

- Capability: spec-pyforge-marshal:MARSHL-CAP-309; works with MARSHL-CAP-1, MARSHL-CAP-8, MARSHL-CAP-144 and MARSHL-CAP-204; no AD moves.
- Dream: `docs/dreams/pyforge-marshal.md`, the entry "Marshal runs on the ticket tree" (2026-12-06);
  `docs/dreams/pyforge-steward.md`, rulings (b), (z), (ay), (bf), and for the build (cb), (ce).
- Epic: Epic 139 of `spec-pyforge-marshal`, wave 2; lane branch `v7-w2-marshal-c`, cut from `b04c01cc82`.
- Bar: operator ruling 2026-12-06 (p).
- Notes for steward: `pyforge.steward.upgrade.run_loop_home_gate` (`upgrade.py:4008`) runs
  `marshal preflight <slug> --check --format json` on every home `marshal homes` lists and passes `clean` and `warn`;
  once parked, every home reads "ok (with warnings)" through `_homes_tally` (`upgrade.py:4123`), and
  `MarshalLoopHome` (`upgrade.py:3774`) does not read the new `home_state` field.
- Spec surface, ledger key, `epics.md` Status line and `done`: the lead session's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

Built on `v7-w2-marshal-c` on top of `v7-w2-marshal-b` (merge `f99162bcab`, no conflict). Commits: `b4c3b89d95` (the
code, its verdict, the switch and the home state; the new tests), `c1a3d03b90` (the three verbs refuse; spin's Tier-3
path), `9959d083ad` (refresh), `077763f073` (preflight), `fa109763ea` (config), `e6406250ef` (the supervisor's and
retire's Tier-3 paths), `5149873414` (the skill's line anchors).

- Every Then holds: `test_loop_homes_parked.py`, 15 tests, red first (14 failed on `6d4ee0ade0`; the Tier-3 test red on
  its own), all pass. The And: the harness range and every pin are unchanged (`tests/meta/test_manifest_sync.py`
  passes); `contract.md`'s row is handed to the lead as text (not committed, under `_bmad-output/`); the notes for
  steward are under Binding and in `deferred:`.
- Failing ids against the merge commit `f99162bcab`: package unit half 7 to 7, second half 0 to 0, live half 99 to 99;
  no new id, none repaired. Both halves exit 1 on the ids red before this Story, as at the merge.
- Restated tests (each the switch's doing): `test_findings.py::test_registered_codes_contains_the_real_codes` and
  `test_status.py::TestBuildFleetRow::test_no_run_yet_is_idle_no_finding` hold the new code and fields;
  `test_harness_policy_render_live_tree.py` holds the refusal, and its convention-layer render runs with the switch
  off as `..._once_unparked`. These three are red on the pre-change source (3 failed). `test_init.py`,
  `test_refresh.py` and `test_spin.py` run with the switch off through one autouse fixture each, as does
  `test_harness_policy_render.py::test_cli_write_harness_policy_warns_when_no_counterpart_exists`; `test_spin.py`'s
  handler check reads `args.handler.__wrapped__`.
- Story 139.10's tests: `tests/unit/test_dispatch_project_root.py` and
  `tests/integration/test_dispatch_worktree_project_root.py` pass.
- `lint-types`: exit 0. `tests/scripts/test_planning_store_has_one_resolver.py`: 15 passed.
- Out-of-Surface edits, granted by the lead session: the `core/verdict.py` `_CLASSIFY_TABLE` line is on this plan's
  surface; the line anchors of `.agents/skills/pyforge-marshal/0.1.4/pyforge-marshal/SKILL.md` and
  `provenance-map.json` (anchors only, moved through the change's line map).

### Reviews and `done`, 2026-12-12 (the lead session)

**One review round.** The separate review of the lane `v7-w2-marshal-c` (head `88f88bda01`) passed Story 139.7, and
the code part of Story 139.8, with no send-back.

**What the review measured (the reviewer's figures).** The unit and meta half: exit 1, 14150 passed, 7 failed, all
`test_dispatch_cfe_commit`. The second half: exit 0, 32 passed. The live half: exit 1, 485 passed, 68 failed and 31
errors (99 ids), identical to the builder's lists; against the base, 19 live ids repaired and one new id,
`test_policy_globs_follow_the_store.py::test_every_glob_of_a_station_policy_follows_the_store[marshal]`, red for the
stated reason (Story 139.8's policy-content part). `lint-types`: exit 0. The store guard: 15 passed. Probes through
`main([...])` with `HOME` and `BMAD_LOOP_HOME_ROOT` on scratch folders: `factory spin`, `attach` and `resume` refuse
with `MRS-SPIN-019` and exit 2; `config --write-harness-policy` refuses; `refresh` writes no policy; the composition
of the config is identical before and after for the eight stations (36 keys each). About 30 mutants, all red (one
survives its own file and is caught by the wider gate suites).

**The lead session's decisions on this Story**, made under the operator's standing word of 2026-12-11, 'Pre-approve,
keep final gate (Recommended)' (they are not the operator's words):
- The text forms of `marshal homes` and `marshal status` printing no "parked" (D4) go to Story 139.18 as a deferral;
  the Then of this Story asks only for `homes --format json`, which holds.
- `marshal adapters smoke` (D5), which still writes a policy and starts a bmad-loop run, stays unparked. The un-park
  condition (1) is a released bmad-loop whose ticket mode marshal has verified against its harness range, and the smoke
  is the tool that verifies it. The lead session names it in the operator's wave report.
- D2 and D3 (the policy path of `compose_dispatch_policy` and 28 live test ids) go to Story 139.2, whose Surface names
  `dispatch_verify.py`; they are deferrals in the plan of Story 139.8, where the review found them.
- D1, one new red id in the live half of doctor's suite when this lane lands, has doctor Story 83.8 as owner.
- The contract row `MRS-SPIN-019` (D8) is the lead session's; the bookkeeping that closed this Story added it, after
  the row of `MRS-SPIN-018`.

**Commits on the wave's branch.** First `feb5f124af` (the plan), then `cc60034648` (the code, the verdict and the
switch), `8a7fc69274` (the three verbs refuse), `9472d74991` (refresh), `6e613d2ad7` (preflight), `dac8cde7db`
(config), `539c76c4f0` (the Tier-3 paths of the supervisor and retire) and `f297836f8a` (the skill's line anchors);
last `c5c377532b` (the plan in review).

**What stays open.** Five deferrals in the front matter: three medium (the smoke, which stays unparked; doctor's
Tier-3 shapes test, owner doctor Story 83.8; the text forms of `homes` and `status`, owner Story 139.18) and two low
(steward's gate reading a parked home as ok with warnings; the skill's `cli/spin.py` anchor and its sentences,
owner Story 139.20). The operator's part: the smoke is named in the operator's wave report. There is no operator-run
proof.

## Spec Change Log

- 2026-12-12: minted on branch `v7-w2-marshal-c` from the Story's text in `epics.md`, released by ruling (cb), built
  in one session with Story 139.8 under ruling (ce). Status `draft`: the build waits on the lead's answer to Readings,
  item 1.
- 2026-12-12: the lead answered item 1; `ready-for-dev`, then `in-progress` as the tests were written red
  (`test_loop_homes_parked.py`: 14 failed on `6d4ee0ade0`, then the Tier-3 test red on its own).
- 2026-12-12: built; Result filled in; `in-review`.
- 2026-12-12: the separate review passed (one review round, no send-back); three deferrals added from the review, the smoke's evidence extended with the lead session's decision and the steward entry's location moved to where the code now is; closed `done` by the lead session's bookkeeping.

## Criteria from v6 epics.md (Story 139.7)

As an operator who reads why a verb will not run,
I want `factory spin`, `attach` and `resume` to refuse with the reason and the condition that ends it, and every loop home to show as parked,
So that nobody launches a loop on a feed that no longer exists or mistakes a parked home for a broken one.

**Type:** chore • **Effort:** M • **Deps:** steward:S-164.8 (the execution branch's procedure) • **FR/AD:** spec-pyforge-marshal:MARSHL-CAP-309 (minted 2026-12-06; re-derived 2026-12-07); FR-259; spec-pyforge-marshal:MARSHL-CAP-8 (amended 2026-12-06); FR-56 follows; spec-pyforge-marshal:MARSHL-CAP-1, MARSHL-CAP-133, MARSHL-CAP-134, MARSHL-CAP-144 and MARSHL-CAP-204 (realized); AD-78 as written; no AD moves
**Flag:** none (`type: chore`; the flag rule binds `type: feature` only)
**Surface:** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/spin.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/init.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/refresh.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/refresh.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/status.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/status.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/main.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/harness_bmadloop.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/ports/harness.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/findings.py`, `src/shared/packages/pyforge-marshal/tests/unit/`, `_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-pyforge-marshal/contract.md`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/retire.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/supervisor/__main__.py`
**Given** the policy marshal renders for bmad-loop says `[stories] source = "sprint-status"` (`adapters/harness_bmadloop.py:352-353`); `factory spin` verifies the story feed through `HarnessPort.story_feed_error` and `story_feed_keys`, which load the sprint status; bmad-loop's released line has no ticket mode and its unreleased one carries the same version number; the estate keeps eight loop homes; and bmad-loop's three skills (`bmad-loop-resolve`, `bmad-loop-setup`, `bmad-loop-sweep`) stay installed, locked at the released tag, while the verbs are parked (operator ruling 2026-12-07 (z): 'Lock at released tag (Recommended)'; the install and its lock are `steward:S-164.1`'s)
**When** `factory spin`, `attach` and `resume` refuse with one registered finding naming the reason and the two conditions that end it, a released bmad-loop ticket mode that marshal has verified against its harness range and, after it, the proof of `factory spin` in one home; `marshal homes` and `marshal status` give each home the state `parked`; `marshal refresh` fast-forwards a home and skips its policy render; `marshal preflight` reports the parked state in place of the story-feed check; and no verb writes a bmad-loop policy
**Then** unit tests: the three verbs refuse with the registered code and marshal's usage exit code, and `--help` marks each parked; `marshal homes --format json` gives each home `parked` and the reason; `marshal refresh` on a fixture home fast-forwards it and writes no `.bmad-loop/policy.toml`; `marshal preflight` on a parked home that is otherwise sound exits 0 with the parked finding and no story-feed error
**And** the harness range stays `>=0.11.0,<0.14` in the three places `tests/meta/test_manifest_sync.py` holds equal, and no bmad-loop pin moves; `contract.md` lists the code; steward's gates that read a loop home's preflight are named in the Story's notes for steward; this Story builds no un-parking and removes none of the three skills: operator ruling 2026-12-07 (ay): 'Un-park, after a proof (Recommended)' is provisional, so the homes stay parked until bmad-loop's release and the operator is asked again then, and by operator ruling 2026-12-07 (bf): 'Confirm all seven (Recommended)' they un-park only after one Story proves `factory spin` in one home, a Story that is not minted now; what a parked home holds under its skill folders after the move is Story 139.21's; both marshal suites and `lint-types` exit 0; placed 2026-12-10 with their files: the supervisor sidecar (`supervisor/__main__.py`), which only `factory spin` spawns, is parked with it, and its `_tier3_path` (`:724-727`) and the helper of the same name in `cli/spin.py` (`:1040-1045`) answer through `pyforge.core.planning_store.execution_dir`, so that no module of the parked seam builds the Tier-3 path from a pattern; and `marshal retire` still sweeps the per-story branches a parked home's past runs minted and journals a deletion in a run folder under `pyforge.core.planning_store.execution_dir`, where `cli/retire.py:206` builds that path from a pattern
**Status:** backlog (released by the operator on 2026-12-11)

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-259` (FR-259) and `MARSHL-REQ-85` (FR-56). Restored: `MARSHL-REQ-259` from `archive-v6/epics.md` line 12901 (Story 139.7's `**FR/AD:**` line: `FR-259`); `MARSHL-REQ-85` from `archive-v6/epics.md` line 12901 (Story 139.7's `**FR/AD:**` line: `FR-56`).
