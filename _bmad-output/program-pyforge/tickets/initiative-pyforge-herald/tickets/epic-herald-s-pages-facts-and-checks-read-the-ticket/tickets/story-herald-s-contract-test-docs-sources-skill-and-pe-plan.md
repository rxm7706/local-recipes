---
title: "74.5: herald's contract test, docs sources, skill and persona follow the store and the one skill tree"
type: chore
ticket: 5
created: '2026-12-16'
status: done
story: 74-5-herald-s-contract-test-docs-sources-skill-and-persona-follow-the-store
spec: spec-pyforge-herald
difficulty: 'medium'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-herald/tests/meta/test_public_contract.py", "src/shared/packages/pyforge-herald/tests/meta/test_release_comms_routing.py", "src/shared/packages/pyforge-herald/tests/unit/test_deck_history.py", "src/shared/packages/pyforge-herald/tests/unit/test_dossier_structure.py", "src/shared/packages/pyforge-herald/tests/meta/test_skf_skill_and_persona.py", "src/shared/packages/pyforge-herald/tests/meta/test_slides_generator_routing.py", "src/shared/packages/pyforge-herald/README.md", "src/shared/packages/pyforge-herald/web/README.md", "src/shared/packages/pyforge-herald/pixi.toml", "docs/how-to/presentation-deck.md", ".agents/skills/pyforge-herald/skill-brief.yaml", ".agents/skills/bmad-agent-herald/SKILL.md", ".agents/skills/bmad-agent-herald/customize.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/marshal-policy.toml", "src/shared/packages/pyforge-herald/tests/unit/test_tests_name_no_retired_path.py", "src/shared/packages/pyforge-herald/tests/meta/test_agent_surface_and_changes.py", ".agents/skills/bmad-agent-herald/transcripts/herald-deck-sync-all-e2e.json", "src/shared/packages/pyforge-marshal/tests/meta/test_policy_globs_follow_the_store.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/contract.md
  - docs/foundry/capability-id-map.yaml
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - scripts/canonical_names_check.py
warnings: []
---

# 74.5: herald's contract test, docs sources, skill and persona follow the store and the one skill tree

## Intent

Every path herald's tests, docs sources, skill brief and persona give to a companion of herald's Spec, to the skill or
to the persona is where the move left it: the companions in the herald initiative (reached through
`pyforge.core.planning_store`), the skill and the persona under `.agents/skills/`. The contract test reads a
capability by its prefixed id, telling another Spec's capability from herald's own by its prefix (read from the
capability id map's `prefixes`), and still reads `CAP-n` and `spec-<slug>:CAP-n`. The persona loads its config as the
other station personas do since steward Story 164.2.

## Boundaries & Constraints

- The compiled skill's rebuild (`skf-update-skill`, `skf-export-skill`) and the `AGENTS.md` SKF block are the
  operator's attended act; the tracked version folders are not edited. This Story prepares the brief and names what
  waits on the rebuild.
- No workflow, no the initiative ticket, memlog, initiative requirement line or id map edit; `webhook.py`'s dated comment stays.
- Fixture stores are built with `pyforge.testing_kit.ticket_store`, never by hand.

## Acceptance Criteria


## Binding

HERALD-CAP-62 (the clause tagged for this Story); FR-17.4.

## Verification

- `pixi run -e pyforge-herald pytest src/shared/packages/pyforge-herald/tests/meta/test_public_contract.py -q`.
- The routing tests, the skill and persona test, the new unit test; doctor's documentation currency on
  `docs/how-to/presentation-deck.md`; `scripts/canonical_names_check.py`.
- Herald's two halves in `-e pyforge-herald`; the two cross-station ratchets; `lint-types`.

## Result

Built in part; in review. The compiled skill's rebuild (`skf-update-skill` at the Forge tier, then
`skf-export-skill`, which also moves the SKF block of `AGENTS.md`) is the operator's attended act and is not done here;
everything else of the Story is. Commits on `v7-w2-herald-c` (start `9584a104a5`): `c9d2375d9a` `990abe3b72` (plan),
`87cb646f8e` (the contract test), `267e8657b5` (herald's tests on the one skill tree and the store; the new unit test),
`6202a5e226` (the persona), `f331e68fde` (the policy's two lines; marshal's waiting list drops herald's entry),
`4db82e11ec` (the two READMEs and the manifest comment), `1be5e13e4a` (the how-to), `39ef4417a1` (the skill brief),
`7ede953379` (the unit test reads as naming no retired path to the guard), `747830e962` `af8f1af637` (the guard's
baseline), `cd73a927b2` (the agent-surface test's Tier-3 name), and this plan.

**Each Then, its test and its red** (logs under `/home/rxm7706/.cache/pyforge-wave2-work/lane-herald-c/red/`).
- It fails naming the path it looked for when `contract.md` is absent, and naming the verb on a planted `STEWRD-CAP-4`
  where the verb's row lists herald's own 4 (both red first, `745-contract-red.log`). `contract.md` is found through
  `planning_store.initiative_dir` and the companions folder the id map's `prefixes` give herald; `HERALD-CAP-n` and
  bare `CAP-n` are herald's, another prefix is the Spec the map names (steward's Spec for `STEWRD`), and the
  `spec-<slug>:` form still reads.
- Marshal's `test_policy_globs_follow_the_store.py::test_the_lists_only_shrink[herald]` redded once the policy lines
  moved (`745-policy-list-red.log`), and its waiting entry for this Story is removed.
- Doctor's documentation currency on `docs/how-to/presentation-deck.md`: one finding before (9 stale sources, 3 dead
  references; `745-docs-currency-before.json`), none after (`745-docs-currency-after.json`). The check's exit stays 2
  for other pages, by design on this branch.
- The tracked 0.1.9 names both (`SKILL.md:78`, `context-snippet.md:1`, `metadata.json:121`, `provenance-map.json:13`);
  the brief the rebuild reads now names `contract.md` in the herald initiative. The rebuild writes the new version
  folder under `.agents/skills/pyforge-herald/`, moves the `active` link, and `skf-export-skill` gives the SKF block
  its root under `.agents/skills/`. No herald source line moved in this lane, so the 0.1.9 anchors still land
  (`test_ast_anchors_land_on_a_def_or_class` passes).

**And.** `webhook.py`'s dated comment is unchanged. `test_agent_surface_and_changes.py` asserts the Tier-3 folder's
absence by the name `planning_store.execution_dir` gives it (`implementation-artifacts`), red on a planted fixture
path (`745-tier3-planted-red.log`). No workflow changed. The persona loads its config through
`_bmad/scripts/resolve_config.py`, as the atlas, mason, steward and warden personas do. Herald's group of the guard's
baseline: 12 rows pruned; the rows that remain carry a reason, and the guard exits 0. A decision for the lead.

**Outside the Surface.** `.agents/skills/bmad-agent-herald/transcripts/herald-deck-sync-all-e2e.json` (the golden
transcript's content-skill path, as the atlas, mason, steward and warden transcripts read);
`src/shared/packages/pyforge-marshal/tests/meta/test_policy_globs_follow_the_store.py` (its waiting entry for this
Story, which its own test requires removed); `src/shared/packages/pyforge-herald/tests/meta/test_agent_surface_and_changes.py`
(the And names it); the new `src/shared/packages/pyforge-herald/tests/unit/test_tests_name_no_retired_path.py`.
`test_deck_history.py` and `test_dossier_structure.py` needed no change: Stories 74.4 and 165.7 re-pointed them.

**Bar** (start: Story 74.2's end run, `.../lane-herald-c/end-742/`, on `643449a62c`, the reflow id since restated green;
end `698d2116ee`, `.../end-745/`). Failing and erroring ids, start to end:
- Herald package half: 0 to 0 (1186 passed, then 1189 passed with the new unit test's three; 3 skipped).
- Herald live half, call 1: 22 to 6, none new. Repaired: the 14 ids of `test_public_contract.py`,
  `test_release_comms_routing::test_adoption_register_combined_row_still_names_herald`, and the restated reflow test.
  Left: six built-site tests that stop on pages-check's three broken links to the folded governance Spec page or on
  the legacy deck redirects, red since this lane's start (Story 74.2's deferral; no Story named). Call 2: 0 to 0.
- Ratchets: core's 0 to 0; steward's trigger-map test 7 to 7, the same ids and the same lines naming herald.
- A depth-2 clone of `698d2116ee` runs the touched git-history module with the unit and routing tests: 25 passed,
  2 skipped (the history checks, as a shallow clone skips them; `depth2.log`).
- `lint-types` exit 0; `scripts/canonical_names_check.py` exit 0; `scripts/ad_citation_check.py` exit 0. The fold's
  `--repair`, run on that clone (never with `--root .`, by the post-fold rule), would have rewritten two example ids in
  this plan's prose; they are reworded, so it changes nothing of this lane's.

**Root handoffs for the lead.** No test of this Story hands the repository root to code under test. Real-tree reads new
to herald's live half: `docs/foundry/capability-id-map.yaml` and the herald initiative's `contract.md`
(`test_public_contract.py`), steward's `adoption-register.md` in the steward initiative
(`test_release_comms_routing.py`), and the skills under `.agents/skills/` (the routing and skill tests).

### Reviews and `done`, 2026-12-12 (the lead session)

Two review rounds, both by one reviewer (`a6e2b678ac84e28b0`, shared with Story 74.2), and no send-back. The fix
session (`aad673acf8fdc4aa4`, lane `v7-w2-fix-c`, herald commit `73b9cd02cf`) fixed them, and the narrow re-review
passed the fix. So `review_loop_iteration` is 2.

Measures, as the reviewer took them. First round: the contract test reads the initiative's `contract.md` and goes red
on its plants; the retired-path unit test goes red on its named plants; the persona's, the Tier-3 and the policy
lines' tests are killed on plants. Of 29 mutants (the review's, for both Stories) 27 were killed and m12, the unpinned
`LISTED` list of Story 74.2's check, survived. Herald's package half 1,189 passed; the live half's 6 failing ids equal
the builder's end ids (the broken links and the legacy redirects); the ratchets the same. The fix session's bar
against the lane's end: herald's live half 6 to 0, `pages-check` exit 1 to 0, `tests/scripts` the same 4 ids, the
ratchets the same, `lint-types` exit 0.

The compiled skill. Its rebuild is the operator's attended act, and the operator took it: ruling (cj) of 2026-12-17,
'Commit now (Recommended)'. The rebuild session's diff was committed as `4ab4507644` on lane `v7-w2-skf-herald` and is
on the wave as `382363ec86` (`pyforge-herald` 0.1.9 to 0.1.10: a new version folder, `skill-brief.yaml`, the `active`
link, the export manifest and herald's row of the managed Skill Forge section of `AGENTS.md`). Its commit message says
the skill names herald's contract at its v7 store path, that herald's skill tests pass and `bmad-estate-check` exits
0, and that the `skill-check` quality pass was skipped because the session hook refuses the Node package runner (the
operator may run `npx skill-check check .agents/skills/pyforge-herald/0.1.10/pyforge-herald`). The Then reads "the
root under `.agents/skills/`"; the lead session's close prompt reads the skill Thens as holding after the rebuild.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. Stories 74.2 and 74.5 are built in one lane, 74.2 first, after steward Story 165.11 landed: 74.5's skill rebuild reads what
   Stories 74.1 to 74.4 leave, and 74.2 and 74.5 both edit `test_dossier_structure.py`.
3. HERALD-CAP-62: the three status tags that name this Story read built, by the decision line of this close on herald's memlog.
   No other word of the capability moves.

Landed on the wave's branch by cherry-pick: lane `v7-w2-herald-c`, 15 picks of this Story, `999a26c00e` (the plan, ready for dev) to
`cdbc629076` (the evidence recorded); the fix lane `v7-w2-fix-c`, 1 pick shared with Story 74.2, `5773a6b275`; the rebuild,
`382363ec86`; and the lead session's `521cdf3f18`.

Stays open: no deferral entry in this plan. No operator-run proof is owed beyond the rebuild, which is done; the `skill-check` run
named above is the operator's option.

## Spec Change Log

- 2026-12-16: plan written by the build session of lane `herald-c`; status `ready-for-dev`.
- 2026-12-16: build started; status `in-progress`.
- 2026-12-16: built but for the operator's skill rebuild; status `in-review`.
- 2026-12-12: `done`, closed by the lead session after two review rounds (a pass with deferrals, fixed by lane `v7-w2-fix-c`,
  and the narrow re-review of the fix, which passed; `review_loop_iteration` is 2) and after the operator's rebuild of the
  skill (ruling (cj)). The plan's one entry is removed as fixed, and the Result's last part holds the reviews, the rebuild, the
  lead session's decisions and what stays open.

## Covers

The entry covers `HERALD-REQ-64` (FR-17.4).
