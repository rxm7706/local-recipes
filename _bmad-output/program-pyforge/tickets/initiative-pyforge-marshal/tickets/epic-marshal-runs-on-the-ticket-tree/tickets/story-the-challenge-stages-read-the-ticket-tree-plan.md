---
title: "139.12: the challenge stages read the ticket tree"
type: chore
ticket: 12
created: '2026-12-12'
status: done
story: 139-12-the-challenge-stages-read-the-ticket-tree
spec: spec-pyforge-marshal
difficulty: 'high'
risk: 'low'
review_loop_iteration: 1
followup_review_recommended: false
surface: ["src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/challenge.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/challenge.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/challenge_harness.py", "src/shared/packages/pyforge-marshal/tests/unit/test_challenge_core.py", "src/shared/packages/pyforge-marshal/tests/unit/test_challenge_harness.py", "src/shared/packages/pyforge-marshal/tests/unit/test_factory_challenge.py", "src/shared/packages/pyforge-marshal/tests/unit/test_factory_challenge_live_tree.py", ".agents/skills/pyforge-marshal/0.1.4/pyforge-marshal/SKILL.md", ".agents/skills/pyforge-marshal/0.1.4/pyforge-marshal/provenance-map.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/glossary.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/contract.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md
  - docs/foundry/capability-id-map.yaml
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
  - src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py
  - .agents/skills/bmad-agent-po/assets/initiative-template.md
  - .agents/skills/bmad-agent-dev/plan-template.md
warnings: []
deferred:
  - summary: >-
      `test_factory_challenge_live_tree.py` hands the repository root to the challenge code, which now reads the id
      map, the initiative template and the plan template of two skills and the planning store; the file is not
      declared in steward's `ROOT_HANDOFF_INPUTS`, so the station-tests trigger map does not run marshal's live half
      when one of those inputs changes.
    evidence: |-
      2026-12-16, the review's read: the file is marked `live_tree` (`pytestmark`, line 26) and `core/challenge.py` and
      `cli/challenge.py` read `docs/foundry/capability-id-map.yaml`, `.agents/skills/bmad-agent-po/assets/initiative-template.md`,
      `.agents/skills/bmad-agent-dev/plan-template.md` and the store under `_bmad-output/program-pyforge/` from the root
      they are handed. The Result's "Root handoffs: none" was wrong. The declaration is an integration change in
      `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py` and
      `.github/workflows/pyforge-station-tests.yml`, which a lane never edits (the lead).
      At the close, 2026-12-12 (the lead session): the wave 2 integration change declares it, as a handoff of
      marshal's live half for the id map, the two templates and the store.
    location: src/shared/packages/pyforge-marshal/tests/unit/test_factory_challenge_live_tree.py:26
    severity: medium
---

<intent-contract>

## Intent


**Approach:** every path comes from `pyforge.core.planning_store` and the prefix table of
`docs/foundry/capability-id-map.yaml` (read whole, no copy kept). The station's Spec is its initiative ticket; its
glossary sits in the companions folder its own row names; the epic breakdown is the initiative's `tickets.toml`; the
chain standard is `CHAIN-STANDARD.md` in the companions folder of the `one-chain-per-station` row, in the guild
initiative. Defaults: mint the initiative template `bmad-agent-po` ships plus the chain standard, decompose the chain
standard plus the initiative ticket, readiness v7's plan template, drift the initiative ticket, rules the chain
standard. `mint`, `decompose` and `readiness` refuse, with the usage code and before any spawn, a target outside the
`--project` station's initiative folder (the dispatch hook reports it, as every refusal). The capability selector takes
`<PREFIX>-CAP-a..<PREFIX>-CAP-b` (one prefix both ends) and cuts the `- <PREFIX>-CAP-n:` requirement lines; a bare
`CAP-n` refuses naming the prefixes the target's initiative holds when it holds more than one, and takes the one prefix
when it holds one; a prefix the table lacks, or another initiative's, refuses. An epic range on a `tickets.toml` cuts
its `[[epic]]` tables with each epic's file and its `tickets.toml`. The audit's newest slice is the run of the
station's own prefix whose map provenance cites the newest Dream entry; its decompose range is the epics whose `covers`
name a capability of the slice. Drift lists the epic's plans and story files from `pyforge.core.ticket_tree` and the
`src/` paths their `surface:` and their entries' `**Surface:**` lines name. A `rules` target in the guild initiative
stamps the guild initiative as its owner; `AGENTS.md` stamps scribe's. `resolve` records acceptances and rejections in
the report, prints each accepted finding and the hand-off to `bmad-agent-po`, and writes nothing else. Reports and
slices land under `planning_store.execution_dir`. Tests first, red.

Ledger key: `139-12-the-challenge-stages-read-the-ticket-tree`. Type / Effort / Deps: chore / L / S-139.1, S-139.3,
steward:S-164.4, steward:S-164.9, steward:S-164.10 (all landed on this lane's start commit `8d1da2b825`). Flag: none
(a chore; the `pyforge.marshal.egm_*` switches keep their keys and stay off).

Measured on `8d1da2b825`, differing from the Story's Given: readiness already reads
`.agents/skills/bmad-agent-dev/plan-template.md` (Story 139.9), so of the two template standards the Given names only
mint's is open; the Given's line numbers predate Stories 113.x and 139.9 (`CHAIN_STANDARD_RELPATH` is line 68, the
skill read lines 409-417); the chain standard sits at
`_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md` and its Spec is
folded into the guild initiative ticket; the folded requirement lines carry no Dream provenance, which the id map's
`provenance` and `marker` keep.

## Boundaries & Constraints

**Always:** each test first and red, its log in the lane's scratch; fixture stores built with
`pyforge.testing_kit.ticket_store`; no store-path literal in marshal's source (the one-resolver guard); no real
`marshal factory challenge` and no model: the harness session is a fake.

**Never:** edit a requirement line, a memlog, the id map, a ledger or a `tickets.toml`; edit 139.5's or 139.22's files;
change contract.md beyond the challenge rows.

## Acceptance Criteria

As the Story's Given / When / Then / And in `tickets.toml` (`### Story 139.12:`), with MARSHL-CAP-298's and
MARSHL-CAP-303's amended clauses.

## Binding

- Capability: MARSHL-CAP-298 (amended 2026-12-06 and 2026-12-07) and MARSHL-CAP-303 (amended 2026-12-07);
  MARSHL-CAP-299 to MARSHL-CAP-302 re-derived where their text names a the initiative ticket, `tickets.toml`, a story spec or a memlog
  (the lead's render); no AD moves.
- Dream: `docs/dreams/pyforge-marshal.md` (2026-12-06, 2026-12-07, 2026-12-12); released by ruling (cb).
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', read as the converted-tree rules read it.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` -- expected: no failing id the start commit lacked
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test` -- expected: no failing id the start commit lacked
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_planning_store_has_one_resolver.py -q` -- expected: exit 0
- `pixi run --frozen -e pyforge-guild lint-types` -- expected: exit 0

</intent-contract>

## Result

**Built** on `v7-w2-marshal-p`: `83aae39e25` (code and tests), `37a8b29d72` (the compiled skill's anchors, moved by
def name), `899da42131` (the prefixed selector's slug no longer joins two placeholders with a hyphen, which the AD-23
guard reserves for `core/identity.py`; caught by the bar).

- Every path comes from `planning_store` and the id map's table of prefixes, read whole on each run: the initiative
  ticket is the Spec, the glossary sits in the station's companions folder, the initiative's `tickets.toml` is the
  breakdown, `CHAIN-STANDARD.md` sits in the guild's `one-chain-per-station` folder, and reports and slices land under
  `execution_dir`'s project folder.
- Default standards: mint, the initiative template `bmad-agent-po` ships and the chain standard; decompose, the chain
  standard and the initiative ticket; readiness, the plan template; drift, the initiative ticket; rules, the chain
  standard (`test_each_stage_s_default_standard_is_a_file_of_this_checkout` reads them on the live tree).
- `mint`, `decompose` and `readiness` refuse a target outside the `--project` initiative with the usage code before any
  spawn; the dispatch hook reports it (`test_a_target_outside_the_station_s_initiative_refuses_before_any_spawn`,
  `test_dispatch_hook_refuses_a_plan_outside_the_station_s_initiative`).
- A capability selector takes `<PREFIX>-CAP-a..<PREFIX>-CAP-b` and cuts requirement lines; a bare selector takes the one
  prefix its initiative holds and refuses naming them when it holds several; a prefix the table lacks, or another
  initiative's, refuses (`test_a_selector_that_cuts_nothing_refuses_before_any_spawn`, `test_a_bare_cap_selector_takes_the_one_prefix_its_initiative_holds`).
- An epic range on `tickets.toml` cuts its `[[epic]]` tables with each epic's file and entries; the audit's newest slice
  is the own-prefix run whose map provenance cites the newest Dream entry, and its decompose range the epics whose
  `covers` name it. Drift lists the epic's plans and story files from `ticket_tree` and the `src/` paths their
  surfaces name.
- `resolve` records acceptances and rejections in the report, prints each accepted finding and the hand-off to
  `bmad-agent-po`, and changes no other file
  (`test_resolve_writes_the_report_and_no_other_file_and_hands_off_to_the_po`).

**Red first** (2026-12-12; its log, under the lane's old tmpfs scratch, was lost when that was cleared on 2026-12-13,
and the review re-proves red by reverting): the new tests against `8d1da2b825`'s source: 109 errors in `test_factory_challenge.py` (its fixture needs the new API), a collection error
in `test_challenge_core.py` (`Selector` has no `prefix`), three harness tests, the live-tree test and
`test_surface_sources` failing; 61 pinned tests pass. The AD-23 guard row failed at `37a8b29d72`
(that bar's `m1.log`, lost the same way) and passes at `899da42131`.

**Bar** (start `8d1da2b825`; final `37a8b29d72`, and `899da42131` for the marshal unit half and lint; 2026-12-12, in
the worktree, logs lost with the old scratch; re-measured 2026-12-16, last bullet):

- marshal unit and meta half: 8 failing ids at start and the same 8 at the final commit, none new (the text of
  2026-12-12 read 9 at start, with one id passing at the end; the re-measure of 2026-12-16, last bullet, and the
  review's read are 8 and 8, the same ids). The other non-live half: 0 and 0. The live half: the same 59 ids at start
  and end.
- `tests/scripts` in `pyforge-ci`: the same 7 ids; `scripts-lib-test`: the same 8 ids.
- `pixi run --frozen -e pyforge-guild lint-types`: exit 0.
- Ratchets: core `test_station_exclusions_only_shrink.py` 18 passed at start and end; steward
  `test_station_tests_trigger_map.py` the same 8 failures at start and end, none naming this Story's files.
- `ad-citation-check` and `governance-currency` are red at start and end: Story 139.19 moves the first, scribe's Story
  44.6 the second.
- The Verification grep over both challenge modules prints nothing. The 335 tests of the four challenge files and
  `test_skf_domain_skill.py` pass but `test_does_not_add_loop_supervisor_ingest`, red at start.
- Re-measured 2026-12-16 in one scratch clone with the worktree's envs, `8d1da2b825` against the lane's final commit
  `cf8ebce7ee` (this Story and Story 139.19): no new failing id in any suite (`/home/rxm7706/.cache/pyforge-wave2-work/lane-marshal-p/cbar-start/`,
  `/home/rxm7706/.cache/pyforge-wave2-work/lane-marshal-p/cbar-final/`); `lint-types` exits 0 at `cf8ebce7ee`.

**Root handoffs for the lead** (corrected after the review of 2026-12-16; the text of 2026-12-12 said none): the file
`src/shared/packages/pyforge-marshal/tests/unit/test_factory_challenge_live_tree.py` (marked `live_tree`) hands the
repository root to the challenge code, which reads `docs/foundry/capability-id-map.yaml`, the initiative template under
`.agents/skills/bmad-agent-po/`, the plan template under `.agents/skills/bmad-agent-dev/` and the store under
`_bmad-output/program-pyforge/`. It is not declared in steward's `ROOT_HANDOFF_INPUTS`; declaring it, and the
workflow's path filter that goes with it, is an integration change this lane does not make (the second deferral). I
did not run the trigger-map ratchet with it declared.

**For the lead** (texts; this lane edits none of them):


### Reviews and `done`, 2026-12-12 (the lead session)

One review round, so `review_loop_iteration` is 1. The separate review (reviewer `a302a19085adff90b`, lane
`v7-w2-marshal-p`, `8d1da2b825..efc7341633`, which covers this Story and Story 139.19) passed this Story with no
send-back. The same session sent Story 139.19 back once and passed its fix in a narrow re-review
(`efc7341633..0226a8ca05`).

Measures, as the reviewer took them: a probe of 18 targets outside the initiative, with the runner armed to fail,
refused each before any spawn; `resolve` wrote only the report, on 9 paths; selectors, a range across the fold's
boundary among them, refuse; the compiled skill's 46 anchors and 43 provenance rows are right; the fix of
`899da42131` is a pure re-spelling; 13 mutants were killed, and with the code reverted 5 tests fail and 113 error.
Suites: the same failing ids at the start and at the end (marshal unit and meta half 8, live half 59,
`tests/scripts` 7, `scripts-lib-test` 8, the ratchets the same); `lint-types` exits 0.

The review's two corrections to this plan were made in it after the review: the start count of the unit and meta
half is 8, not 9, and "Root handoffs: none" was false (the second deferral).

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The root handoff of `test_factory_challenge_live_tree.py` (the second deferral) is declared by the wave 2
   integration change, as a handoff of marshal's live half for the id map, the two templates and the store.
2. The compiled skill's prose and signatures (the first deferral) are Story 139.20's. The review's re-read adds
   `build_context` and `run_one` to the signatures that gained `idmap`.
3. This close renders the texts the review found true (its line: "MARSHL-CAP-303 Success and glossary texts accurate: apply
   as proposed"). In `initiative-pyforge-marshal.md` the three status tags of MARSHL-CAP-298 (two) and
   MARSHL-CAP-303 (one) read 'built 2026-12-12; Story 139.12' where they read 'unbuilt; Story 139.12, blocked'.
   The Success clause of MARSHL-CAP-303 takes the text of "For the lead" item 1 above; the glossary's **Stage** and
   **Challenge report** entries take the text of item 2. A decision line on marshal's memlog quotes the clause's
   current and new sentence.
4. `contract.md`'s row for `pyforge.marshal.egm_resolve_bridge` no longer calls the bridge "the chain's only write
   path" (the third deferral of the build, closed by this close): it says an accepted finding is recorded in the
   challenge report and handed off to `bmad-agent-po`. The build and the review kept no replacement text for the
   row; the wording is taken from the new Success clause above and is the lead session's.
5. The intent sentence of MARSHL-CAP-303, the last sentence of its Success clause ("off, the subverb refuses with the
   usage code and the operator appends by hand") and the title of MARSHL-REQ-245 still describe the memlog route; the
   amendment after the intent says what `resolve` does now. All of these are for the lead session's spec-text pass.

Landed on the wave's branch by cherry-pick with Story 139.19, as 17 picks of lane `v7-w2-marshal-p`: this Story's
`87b1d655ee` to `3abd6f6ff5`, and the picks of both Stories run `87b1d655ee` to `08131339fe`. On the wave's branch
the test files of both Stories and the skill's meta tests: 341 passed, and the skill-forge test that was red
before the landing.

No operator-run proof is owed.

## Spec Change Log

- 2026-12-12: written on branch `v7-w2-marshal-p` from the Story's text in `tickets.toml`, released by ruling (cb).
  `draft`, then `ready-for-dev`, then `in-progress`. Three files join the Surface: the live-tree test file (the
  default standards exist on the tree) and the compiled pyforge-marshal skill's `SKILL.md` and `provenance-map.json`,
  whose anchors name the defs this Story removes or moves (`tests/meta/test_skf_domain_skill.py` reads them).
- 2026-12-12: `in-review` at `899da42131`, with the Result above. Two `deferred:` entries: the compiled skill's
  prose (Story 139.20) and the texts handed to the lead.
- 2026-12-16: the Result's scratch paths repointed after the lane's tmpfs scratch was cleared on 2026-12-13; the
  bar re-measured in a clone at the lane's final commit; still `in-review`.
- 2026-12-16, after the review (PASS): the start count of the marshal unit and meta half corrected from 9 to 8, the
  "Root handoffs: none" text replaced by the file the review found, and three deferrals added or raised: the compiled
  skill's signatures with its prose (medium, Story 139.20), the undeclared root handoff (medium, the lead) and the
  contract row's "only write path" (low, the lead's render). Still `in-review`.
- 2026-12-12: passed the separate review; closed `done` by the lead session (see "Reviews and `done`" in Result).
  `review_loop_iteration` is 1.

## Covers

The entry covers `MARSHL-REQ-240` (FR-240) and `MARSHL-REQ-245` (FR-245).

Also named 2026-12-19 by marshal Story 140.2, so that the plan carries every id its entry covers: `MARSHL-CAP-300`, `MARSHL-CAP-301`.
