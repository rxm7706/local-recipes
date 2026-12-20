---
title: "139.9: marshal's build-session rules are overrides and gates"
type: chore
ticket: 9
created: '2026-12-12'
status: done
story: 139-9-marshal-s-build-session-rules-are-overrides-and-gates
spec: spec-pyforge-marshal
difficulty: 'medium'
risk: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
surface: ["_bmad/custom/bmad-build-auto.toml", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_harness_done.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/spec_low_risk.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/gate.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/gate.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/challenge.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/drain_plan.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/chain_regen.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/derived_context.py", "src/shared/packages/pyforge-marshal/tests/_support/build_session_render.py", "src/shared/packages/pyforge-marshal/tests/meta/test_planning_graph_skill_contract.py", "src/shared/packages/pyforge-marshal/tests/meta/test_derived_context_skill_contract.py", "src/shared/packages/pyforge-marshal/tests/unit/", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/story-factory-dispatch-and-drain-run-one-ticket-on-the-plan.md
  - _bmad/custom/bmad-build-auto.toml
  - docs/governance/bmad-override-dispositions.toml
  - .agents/skills/bmad-build-auto/SKILL.md
  - _bmad/scripts/render_skill.py
  - docs/dreams/pyforge-marshal.md
  - docs/dreams/pyforge-steward.md
warnings: []
deferred:
  - summary: >-
      Mint's default standard is the chain standard alone: v7 retires the five-field Spec template and installs an
      initiative template that the mint stage is not yet given.
    evidence: |-
      2026-12-12, the separate review of Story 139.9 raised no finding on this interim reading, and the lead session
      accepted it until Story 139.12 (decision (c) of the build's hand-back). Owner: marshal Story 139.12, which names each
      stage's v7 standard.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/challenge.py:444
    severity: low
  - summary: >-
      `_find_spec_text` still globs the v6 story-spec folder, so on the ticket tree `marshal gate evaluate --story`
      finds no plan: its review weight reads `risk: null` (the standard tier), and the scope and binding checks skip.
    evidence: |-
      2026-12-12, the separate review of Story 139.9, DEFER 1, medium. It predates this Story, and a mutant that made
      "no plan" read `low` survived (`cli/gate.py:718`). The review corrected one assumption: Story 139.8's Surface
      names `cli/gate.py` and `core/gate.py` (the policy fence and the derived default surface), but neither takes
      `_find_spec_text`. Owner: the wave 2 integration change (the lead session's decision of 2026-12-12: read the plan
      through `pyforge.core.ticket_tree`, with a test that no plan gives the standard tier and `risk: null`, and the
      test of the malformed `risk` branch); the planning-queue item for a marshal Story is withdrawn.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/gate.py:539
    severity: medium
  - summary: >-
      No test fails if the drain's `followup_pass_ran` is hard-wired.
    evidence: |-
      2026-12-12, the separate review of Story 139.9, DEFER 2, given as medium-low (the higher is written): the drain
      passes the journal fact to `plan_followup_review_requested`, and nothing fails when that value is fixed; the
      review asks for one on-tree drain test. It is older than this Story (Story 139.2). Owner: Story 139.5's builder,
      the drain's owner (the lead session's decision of 2026-12-12).
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/drain_plan.py:372
    severity: medium
  - summary: >-
      CAP-256's intent and success in marshal's `SPEC.md` still name `parse_declared_low_risk` and `declared_low_risk`.
    evidence: |-
      2026-12-12, the separate review of Story 139.9, DEFER 3, given as low-medium (the higher is written): the success
      names `core/spec_low_risk.py::parse_declared_low_risk` and `declared_low_risk: true`, and the review says to
      re-derive it to `parse_plan_risk` and `risk: low`; the build's memlog line "No capability text moves in this
      build" was therefore false. No kept file gives the proposed sentence word for word, so the close did not render
      it. Owner: the lead session's spec-text pass.
    location: _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md:995
    severity: medium
  - summary: >-
      A literal U+FEFF replaced the escape in `core/spec_low_risk.py`.
    evidence: |-
      2026-12-12, the separate review of Story 139.9, DEFER 4, low: restore the escape. Owner: the wave 2 integration
      change (the lead session's decision of 2026-12-12).
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/spec_low_risk.py:49
    severity: low
  - summary: >-
      Three branches of this Story's code have no test: an indented `risk:` key, the malformed-`risk` branch of the
      gate's CLI, and the render check's `--require-version 2` argument and its removal of PYTHONSAFEPATH.
    evidence: |-
      2026-12-12, the separate review of Story 139.9, DEFER 5, low: the indented key is at
      `core/spec_low_risk.py:104`, the malformed branch at `cli/gate.py:718`, and the render check is
      `tests/_support/build_session_render.py`. The malformed-`risk` branch test is part of the wave 2 integration
      change (the lead session's decision on DEFER 1). Owner: marshal (the review's word; no Story is named for the rest).
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/spec_low_risk.py:104
    severity: low
  - summary: >-
      `jinja2`, which the render check needs, reaches the `pyforge-marshal` environment only through `copier` and
      `fastapi`.
    evidence: |-
      2026-12-12, the separate review of Story 139.9, DEFER 6, low: the check fails loudly if `jinja2` is dropped from
      those two. Owner: marshal (the review's word; no Story is named).
    location: ./pixi.toml:1248
    severity: low
---

<intent-contract>

## Intent

**Problem:** marshal's v6 rules for a build session were edits to four files of the installed `bmad-build-auto`
(`step-01-clarify-and-route.md`, `step-04-review.md`, `spec-template.md`, `compile-epic-context.md`), and two of
marshal's meta-tests read those files. Under v7 the skill is installed from a pinned source with no
`compile-epic-context.md` and no `spec-template.md`; an install would drop every such edit, and the two meta-tests read
files the install owns. Marshal's code still names the v6 template and the v6 `declared_low_risk` declaration.

**Approach:** steward Story 164.2 already converted the overrides (`_bmad/custom/bmad-build-auto.toml`: compression
as an `activation_steps_prepend` entry, retrieval as an `activation_steps_append` entry, the structure-graph rule and
the five facts as `persistent_facts`). This Story proves them on the rendered session and moves the rest into marshal's
code: a live-tree test renders `.agents/skills/bmad-build-auto` with the tracked overrides through the root's
`_bmad/scripts/render_skill.py` and holds each rule; the same check on a fixture copy with one override removed exits 1
naming it. The one-follow-up rule becomes one function of the relaunch gate (`core/dispatch_harness_done.py`) that the
dispatch and the drain call; the review-weight classifier reads the plan's `risk` (`core/spec_low_risk.py`,
`core/gate.py`); the readiness challenge's default standard is v7's plan template; marshal's two skill-contract tests
read the rendered workflow. Tests first, red.

Ledger key: `139-9-marshal-s-build-session-rules-are-overrides-and-gates`. Type / Effort / Deps: chore / M / S-139.2
(on this lane's start commit `ddac409f0e`, built and in review), steward:S-164.2 (done). Flag: none (a chore).

## Boundaries & Constraints

**The lead's notes (2026-12-12), quoted as the lead's:**

1. "Other lanes in flight on the same package. `v7-w2-marshal-i` builds Story 139.6 (the landing: `cli/land.py`,
   `cli/deploy.py`, `dispatch_land*.py`, `core/dispatch_landing.py`, `core/promotion.py`, `dispatch_land_finalize/`,
   `dispatch_supervisor/__main__.py`, `adapters/vcs_git.py`, parts of `cli/dispatch.py`, `core/findings.py`,
   `core/verdict.py`). `v7-w2-marshal-g` builds Story 139.17 (the seed code, `cli/init.py`, `cli/adapters.py`, the top
   of `cli/dispatch.py`). Story 139.2 may get a small fix in the dispatch files after its review. Keep your changes
   inside your two Stories' Surfaces, do not reformat or move code you do not need to change, and where you must touch
   `core/findings.py`, `core/verdict.py` or `core/dispatch_harness_done.py`, add lines in place and keep each hunk
   small."
2. "Story 139.9's Surface names `_bmad/custom/bmad-build-auto.toml`: its content was converted by steward Story 164.2
   (done); your tests read it; you change it only if the Story's Then requires a rule to move into it, and then you say
   so with the lines. The Surface also names marshal's `SPEC.md`: never edit a `SPEC.md`; the `surface:` change and
   every capability sentence come to the lead as exact text."
3. "No harness session. The Stories speak of build sessions and of the installed build skill
   (`.agents/skills/bmad-build-auto/`): read its files, never run it, never start a harness, never call a model.
   `cli/challenge.py` belongs to a paid stage: exercise it only through the package's fakes."

**Always:** each test first and red, its log in the lane's scratch; the render runs the root's own
`_bmad/scripts/render_skill.py` with the suite's interpreter (`uv run` would fetch `jinja2`); a fixture copy lives in
the test's `tmp_path`; the rendered snapshot of the live tree lands under `_bmad/render/`, which git ignores.

**Never:** edit a file of the installed skill, a `SPEC.md`, memlog, ledger, Dream or `tickets.toml`; change the override
unless a rule must move into it (none must: Story 164.2 converted all eight); run a build session or a challenge stage
against a model; commit under `_bmad-output/` except this plan.

## Acceptance Criteria

As the Story's Given / When / Then / And in the archived `epics.md` (`### Story 139.9:`), with MARSHL-CAP-310's success
clause.

## Binding

- Capability: spec-pyforge-marshal:MARSHL-CAP-310 (minted 2026-12-06; re-derived 2026-12-07); FR-260; MARSHL-CAP-169 (amended),
  MARSHL-CAP-176, MARSHL-CAP-177, MARSHL-CAP-220 and MARSHL-CAP-287 realized; no AD moves.
- Dream: `docs/dreams/pyforge-marshal.md` (2026-12-06, 2026-12-07); rulings (aa), (b), (bd), (c), (cb).
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', read as the converted-tree rules read it.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` -- expected: no failing id the start commit lacked
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test` -- expected: no failing id the start commit lacked
- `git grep -n -e compile-epic-context -e declared_low_risk -e spec-template -- src/shared/packages/pyforge-marshal/src` -- expected: prints nothing
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_planning_store_has_one_resolver.py -q` -- expected: exit 0
- `pixi run --frozen -e pyforge-guild lint-types` -- expected: exit 0

</intent-contract>

## Spec Change Log

- 2026-12-12: written on branch `v7-w2-marshal-j` from the Story's text in the archived `epics.md`, released by
  ruling (cb). `draft`, then `ready-for-dev`.
- 2026-12-12: build started; `in-progress`.
- 2026-12-12: built; `in-review`. Steward's trigger-map meta-test placed the check module in marshal's package half
  (it is loaded by path, never imported); the module now carries the `live_tree` marker itself, as
  `tests/_support/contract_inventory.py` does (commit `fa274555fe`).
- 2026-12-12: closed `done` by the lead session after one separate review that passed it with deferrals
  (see "Reviews and `done`" in Result).

## Result

**Where each rule lives.** The override needed no change: steward Story 164.2 converted all eight rules. Compression
(`workflow.activation_steps_prepend`), retrieval (`workflow.activation_steps_append`), the structure-graph fact and
the five facts (`workflow.persistent_facts`) are read on the session `_bmad/scripts/render_skill.py` prints, by
`tests/_support/build_session_render.py`. The one-follow-up rule is
`core/dispatch_harness_done.py::plan_followup_review_requested(text, *, followup_pass_ran)`, which `cli/dispatch.py`
and `cli/drain_plan.py` call with their journal fact. The review weight reads the plan's `risk`
(`core/spec_low_risk.py::parse_plan_risk`; `core/gate.py::classify_review_tier(risk=...)`; the gate's `review_depth`
payload carries `risk` where it carried `declared_low_risk`). The readiness challenge reads
`.agents/skills/bmad-build-auto/plan-template.md`; mint reads the chain standard until Story 139.12.

**Each Then and And, its test, its red-first log** (logs under the lane's scratch, `logs/`):

| Clause | Test | Red first |
|---|---|---|
| the rendered session names compression before `Intent check`, the structure-graph fact, the retrieval step, the five facts | `tests/unit/test_build_session_rules_render.py::test_the_rendered_session_holds_every_rule_marshal_adds`, `::test_the_five_facts_keep_their_key_with_bad_spec_written_bad_plan`, `::test_the_one_follow_up_rule_is_no_override_entry` | `rf-1-live-compression-removed.log` (compression entry removed from the live override: 1 failed, naming it) |
| a fixture copy with one override removed exits 1 naming it | `::test_a_fixture_copy_with_one_override_removed_exits_1_naming_it` (8 params), `::test_an_unchanged_fixture_copy_exits_0`, `::test_a_fixture_copy_whose_render_halts_could_not_run` | `rf-5-checker-blinded.log` (the check blinded to a lost rule: 8 failed) |
| marshal's two skill-contract tests read the rendered workflow | `tests/meta/test_planning_graph_skill_contract.py` (3), `tests/meta/test_derived_context_skill_contract.py` (2) | `rf-2-meta-retrieval-removed.log` (retrieval entry removed: 3 failed); `rf-3-meta-refresh-planted.log` (a refresh fact planted: 1 failed) |
| a `built` plan whose flag is `false` is never dispatched again; `true` is dispatched once | `tests/unit/test_dispatch_harness_done.py::test_a_built_or_done_plan_whose_flag_is_false_is_never_dispatched_again`, `::test_a_built_or_done_plan_whose_flag_is_true_is_dispatched_once`, `::test_the_one_follow_up_rule_asks_its_callers_whether_the_review_already_ran`; `tests/unit/test_ticket_dispatch_readers.py::test_a_plan_asks_for_one_more_review_only_when_its_flag_is_literally_true` | `rf-4-units-before-code.log` (untouched code: all red) |
| the review-weight classifier reads `risk` | `tests/unit/test_spec_low_risk.py` (restated), `tests/unit/test_gate.py::test_classify_review_tier_*`, `tests/unit/test_cli.py::test_gate_evaluate_story_*`, `tests/unit/test_deferred_work.py::test_review_budget_followup_capture_is_identical_regardless_of_review_tier` | `rf-4-units-before-code.log` (untouched code: red; `test_spec_low_risk.py` failed to import) |
| the challenge's standards are files v7 installs | `tests/unit/test_factory_challenge.py::test_each_stage_names_its_own_default_standard`, `::test_a_decompose_run_reads_the_station_spec_and_never_the_mint_template`; `tests/unit/test_challenge_harness.py::test_run_one_hands_the_runner_the_stage_s_ceiling` | `rf-4-units-before-code.log` (untouched code: red) |
| `git grep -n -e compile-epic-context -e declared_low_risk -e spec-template -- src/shared/packages/pyforge-marshal/src` prints nothing | that command (exit 1, empty: `and-grep-139-9.txt`); `tests/unit/test_build_session_rules_render.py::test_marshal_s_code_names_no_file_or_key_of_the_v6_build_skill` | `rf-4-units-before-code.log` (untouched code: red) |
| this Spec's `surface:` names no file of the installed build skill | the lead's change (never edit a `SPEC.md`): the four `.claude/skills/bmad-build-auto/*` lines go to the lead as exact text | not a test of this lane |

**Commits, in order** (start `ddac409f0e`): `286b47fa89` and `4d46826ac7` (this plan); `e929b5c759` the check and
its live-tree test; `fd4da4f09f` the two skill-contract tests; `2dcfda9493` the relaunch gate; `7555a3333a` the risk
read; `fe46415ab4` the challenge's standards; `5beb7e5184` no v6 build-skill name in the code; `fa274555fe` the
check module's `live_tree` marker.

**The bar at `fa274555fe` against `ddac409f0e`, id for id with junit** (the lane's scratch, `bar/`):

- Package half, unit and meta: start 7 red of 14260 ids (all `test_dispatch_cfe_commit`), final 8 red of 14278. The
  one new red id, `tests/unit/test_harness_bmadloop_preflight.py::test_harness_version_matches_the_real_installed_package`
  (`harness_version()` read `None` at load average 57), passes alone (`logs/rerun-harness-version-alone.log`): a
  wall-clock flake, not counted. The ids gone from the final run are the restated `test_spec_low_risk.py` and
  `test_gate.py::test_classify_review_tier_*` tests, green at start and green under their new names.
- Package half, the rest: 36 ids, none red at either end.
- Live-tree half: start 71 red of 598 ids, final 56 red of 602; no id red at the end that was green at the start; the
  15 repaired ids are the two skill-contract modules' v6 tests, restated under new names and green.
- Steward's `tests/meta/test_station_tests_trigger_map.py`: 8 red at start (on a clone at `ddac409f0e`) and 8 red at
  `fa274555fe`, the same ids. No failure line names a file of this Story except `test_root_handoffs_are_declared_exactly`,
  which lists three new marshal_live handoffs (the two skill-contract modules and `test_build_session_rules_render.py`),
  declared by the lead in one integration change; the package-half check lists the same four reads at both ends.
- `lint-types` (`pixi run --frozen -e pyforge-guild lint-types`): exit 0. The store guard: exit 0 (15 passed). `git status
  --porcelain`: empty.

### Reviews and `done`, 2026-12-12 (the lead session)

One separate review (reviewer `aaa03afd42fb666ca`, on the lane's `ddac409f0e..a163030005`) passed this Story with
deferrals, so `review_loop_iteration` is 1; there was no send-back and no re-review.

Measures, as the reviewer took them: 44 mutants, 35 killed and 9 survived (classified); the render check exits 0, 1
and 2 as claimed and writes only under `_bmad/render/`; the relaunch gate's once-only rule holds; no code reads
`declared_low_risk`; the And's `git grep` prints nothing; suites compared id for id show no new red (the package half
7 ids, the same; the live half 56, which is 71 minus the 15 v6 ids removed); `lint-types` exit 0; the store guard
passed (15); the trigger map has the same 8 red ids, with the 3 new root handoffs as the build listed them; the core
ratchet names only Story 164.7's `SkillWriteRefused` (fixed on the wave's branch since).

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. MARSHL-CAP-310's success clause on the render's interpreter takes the builder's amended text, which the separate review
   found true: the test runs `render_skill.py` with the suite's interpreter, since `uv run` would fetch `jinja2`. It is
   rendered at this close through a memlog decision line.
2. This Spec's `surface:` loses the four entries that name files of the installed build skill
   (`.claude/skills/bmad-build-auto/step-01-clarify-and-route.md`, `step-04-review.md`, `spec-template.md` and
   `compile-epic-context.md`), and `.cursor/rules/bmad-build-auto.mdc` stays (it is a generated Cursor rule, not a
   file of the installed skill). The close removes the four lines by an anchored edit, after a memlog decision line;
   `src/shared/packages/pyforge-marshal/**` already covers the Story's new files.
3. Mint keeps the chain standard alone as its interim standard until Story 139.12 (the first deferral). The gate
   payload's `review_depth` key `risk`, in place of `declared_low_risk`, is accepted. This check and steward's
   `scripts/bmad_override_check.py` both stay.
4. The deferral on `cli/gate.py:539` was first given to a marshal Story to be minted on the execution branch (no Epic
   139 Story names `cli/gate.py`); the lead session later put it in the wave 2 integration change, with DEFER 4 and a
   test of the malformed `risk` branch, and withdrew the planning-queue item. DEFER 2 goes to Story 139.5's builder.
   DEFER 3 (MARSHL-CAP-256) is not rendered: no kept file gives the proposed sentence word for word, so it stays with the lead
   session's spec-text pass. DEFER 5 and DEFER 6 are low deferrals.
5. The three tests that hand the repository root to the render check (`tests/unit/test_build_session_rules_render.py`,
   `tests/meta/test_planning_graph_skill_contract.py` and `tests/meta/test_derived_context_skill_contract.py`) are to
   be declared in steward's `ROOT_HANDOFF_INPUTS` by the wave 2 integration change; they read `_bmad/**` and
   `.agents/skills/bmad-build-auto/**` and write the gitignored `_bmad/render/bmad-build-auto/**`.

Landed on the wave's branch by cherry-pick: lane `v7-w2-marshal-j`, 10 commits, `f0c2ea3178` (the plan, ready for dev)
to `92c813153a` (the plan, in review). The lead session found the lane's files equal to the wave's tip there, and its 11
test files passed (580).

Stays open: seven deferral entries in this plan: three medium (`cli/gate.py:539`, the drain's `followup_pass_ran` test,
MARSHL-CAP-256's text) and four low (mint's standard, owner Story 139.12; the U+FEFF escape; three untested branches; the
`jinja2` path). No operator-run proof is owed.

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-CAP-177`, `MARSHL-CAP-220` and `MARSHL-REQ-260` (FR-260). Restored: `MARSHL-CAP-177` from `archive-v6/epics.md` line 12931 (Story 139.9's `**FR/AD:**` line: `CAP-177`); `MARSHL-CAP-220` from `archive-v6/epics.md` line 12931 (Story 139.9's `**FR/AD:**` line: `CAP-220`); `MARSHL-REQ-260` from `archive-v6/epics.md` line 12931 (Story 139.9's `**FR/AD:**` line: `FR-260`).
