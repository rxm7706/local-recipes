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
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md
  - docs/foundry/capability-id-map.yaml
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
  - src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py
  - .agents/skills/bmad-agent-po/assets/initiative-template.md
  - .agents/skills/bmad-build-auto/plan-template.md
warnings: []
deferred:
  - summary: >-
      The compiled pyforge-marshal skill still says `challenge resolve` writes memlog lines and prints a `memlog.py`
      command, and its listing gives `run_resolve` a `memlog` parameter this Story removed and `glossary_path`,
      `default_standards`, `build_context`, `run_one` and `audit_plan` no `idmap` parameter, which they now take;
      its anchors were moved by def name, its prose and signatures are left to the skill's rebuild.
    evidence: |-
      2026-12-12, read at `899da42131`: `.agents/skills/pyforge-marshal/0.1.4/pyforge-marshal/SKILL.md` lines 135,
      174-176 and 396 describe the v6 `resolve`, and lines 374, 382 and 393 list the three signatures without
      `idmap` (the defs take it at `cli/challenge.py` lines 444, 524 and 953); `tests/meta/test_skf_domain_skill.py`
      checks anchors, not prose. Story 139.20 rebuilds the skill from its sources (skf-update-skill).
      2026-12-12, the separate review of Story 139.12 (its narrow re-read of the fix lane): two more signatures gained
      `idmap` and the listing omits it, `build_context` (`SKILL.md` line 383; the parameter is at
      `cli/challenge.py` line 551) and `run_one` (`SKILL.md` line 388; the parameter is at `cli/challenge.py`
      line 662). Read on the wave's branch at the close: the prose is at lines 135 and 174-176, and the six
      signatures (`glossary_path`, `default_standards`, `build_context`, `run_one`, `audit_plan`, `run_resolve`) are
      at lines 374, 382, 383, 388, 393 and 396.
    location: .agents/skills/pyforge-marshal/0.1.4/pyforge-marshal/SKILL.md:174
    severity: medium
  - summary: >-
      `test_factory_challenge_live_tree.py` hands the repository root to the challenge code, which now reads the id
      map, the initiative template and the plan template of two skills and the planning store; the file is not
      declared in steward's `ROOT_HANDOFF_INPUTS`, so the station-tests trigger map does not run marshal's live half
      when one of those inputs changes.
    evidence: |-
      2026-12-16, the review's read: the file is marked `live_tree` (`pytestmark`, line 26) and `core/challenge.py` and
      `cli/challenge.py` read `docs/foundry/capability-id-map.yaml`, `.agents/skills/bmad-agent-po/assets/initiative-template.md`,
      `.agents/skills/bmad-build-auto/plan-template.md` and the store under `_bmad-output/program-pyforge/` from the root
      they are handed. The Result's "Root handoffs: none" was wrong. The declaration is an integration change in
      `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py` and
      `.github/workflows/pyforge-station-tests.yml`, which a lane never edits (the lead).
      At the close, 2026-12-12 (the lead session): the wave 2 integration change declares it, as a handoff of
      marshal's live half for the id map, the two templates and the store.
    location: src/shared/packages/pyforge-marshal/tests/unit/test_factory_challenge_live_tree.py:26
    severity: medium
  - summary: >-
      MARSHL-CAP-298's Success clause and MARSHL-CAP-299 to MARSHL-CAP-302 still name `SPEC.md`, `epics.md`,
      `planning-artifacts/`, `.claude/skills/` and a memlog in clauses written for the v6 store; no text for them
      was kept.
    evidence: |-
      2026-12-12, the separate review of Story 139.12 and the close. MARSHL-CAP-303's Success clause and the
      glossary's Stage and Challenge report entries, which this entry held until the close, are rendered by it (the
      Result's last part). Read at the close in `initiative-pyforge-marshal.md`: line 599 (MARSHL-CAP-298) names
      `epics.md` once and `.claude/skills` once; line 600 (MARSHL-CAP-299) names `SPEC.md` three times, a memlog
      twice, `planning-artifacts` once and `.claude/skills` twice; line 603 (MARSHL-CAP-302) names `epics.md` three
      times, `SPEC.md` twice, a memlog twice, `planning-artifacts` once and `.claude/skills` twice. The lead
      session's spec-text pass owns them.
    location: _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md:599
    severity: low
---

<intent-contract>

## Intent

**Problem:** the challenge stages still find their targets in the v6 store. `spec_path`, `glossary_path` and
`epics_path` build `_bmad-output/projects/<slug>/planning-artifacts/...`; `default_standards` gives mint the chain
standard alone (Story 139.9 left mint's standard to this Story); the chain standard, its Spec and the rules owner
override are `docs/governance/spec-one-chain-per-station/` paths that the guild fold removed; a station's skill is read
under `.claude/skills/`; a capability selector is a bare `CAP-n` cut from `- **CAP-n — ` bullets; the audit's newest
slice reads a `SPEC.md` and its epic range reads `## Epic N` headings of an `epics.md`; drift reads an `epics.md`
section's `**Spec:**` and `**Surface:**` lines; `resolve` appends to marshal's memlog through `scripts/memlog.py` and
prints a `memlog.py` command for any other Spec; and the Tier-3 folder is built from a `_bmad-output/projects/`
pattern.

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
`.agents/skills/bmad-build-auto/plan-template.md` (Story 139.9), so of the two template standards the Given names only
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

As the Story's Given / When / Then / And in the archived `epics.md` (`### Story 139.12:`), with MARSHL-CAP-298's and
MARSHL-CAP-303's amended clauses.

## Binding

- Capability: MARSHL-CAP-298 (amended 2026-12-06 and 2026-12-07) and MARSHL-CAP-303 (amended 2026-12-07);
  MARSHL-CAP-299 to MARSHL-CAP-302 re-derived where their text names a `SPEC.md`, `epics.md`, a story spec or a memlog
  (the lead's render); no AD moves.
- Dream: `docs/dreams/pyforge-marshal.md` (2026-12-06, 2026-12-07, 2026-12-12); released by ruling (cb).
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', read as the converted-tree rules read it.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` -- expected: no failing id the start commit lacked
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test` -- expected: no failing id the start commit lacked
- `git grep -n -e planning-artifacts -e docs/governance -e memlog.py -e '\.claude/skills' -- src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/challenge.py` -- expected: prints nothing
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
- One-resolver guard: exit 1 at start and end; its rows name only `scripts/bmad_v7_fold.py`,
  `scripts/bmad_v7_fold_check.py` and `scripts/bmad_v7_fold_guild.py`.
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
`.agents/skills/bmad-agent-po/`, the plan template under `.agents/skills/bmad-build-auto/` and the store under
`_bmad-output/program-pyforge/`. It is not declared in steward's `ROOT_HANDOFF_INPUTS`; declaring it, and the
workflow's path filter that goes with it, is an integration change this lane does not make (the second deferral). I
did not run the trigger-map ratchet with it declared.

**For the lead** (texts; this lane edits none of them):

1. MARSHL-CAP-303's Success clause, `initiative-pyforge-marshal.md:604`, still describes the v6 `resolve`: current, from
   "derives the owning Spec from `--project`, or, for a `rules` report ..." to "... and `pixi run --frozen -e
   pyforge-marshal pyforge-marshal-test` exits 0."; proposed: "derives the owning initiative from `--project`, or, for a
   `rules` report that records an owner override, from the code's per-target governor (`AGENTS.md` → scribe's
   initiative, a file inside the guild initiative → the guild), never from the report, and refuses with the usage
   code, writing nothing, a report whose `spec_workspace` names neither or a run without `--project`; it writes the
   accepted and rejected ids, with the operator's notes and reasons, into the report (Tier 3) and changes no other file;
   it prints each accepted finding and, last, the hand-off to `bmad-agent-po`, which changes the tickets of the owning
   initiative; pyforge-marshal's `tests/unit/test_challenge_core.py`
   (`test_resolve_prints_a_line_for_accepted_and_reasons_for_rejected`) and `tests/unit/test_factory_challenge.py`
   (`test_resolve_writes_the_report_and_no_other_file_and_hands_off_to_the_po`,
   `test_resolve_on_another_initiative_writes_only_the_report`,
   `test_resolve_refuses_a_report_another_project_owns_and_writes_nothing`) pin it, and `pixi run --frozen -e
   pyforge-marshal pyforge-marshal-test` exits 0." MARSHL-CAP-298 to MARSHL-CAP-302 are re-derived where they name a
   `SPEC.md`, an `epics.md`, a story spec or a memlog (the lead's render).
2. The glossary's **Stage** and **Challenge report** entries (`pyforge-marshal/glossary.md:126` and `:135`) still name
   the v6 sources; the current and proposed text is in
   `/home/rxm7706/.cache/pyforge-wave2-work/lane-marshal-p/glossary-139-12.md` (redrafted 2026-12-16; the first diff was lost). `contract.md`'s
   challenge rows stay true.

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
5. Not rendered, no text kept: MARSHL-CAP-298's Success clause and MARSHL-CAP-299 to MARSHL-CAP-302 keep clauses
   written for the v6 store (the fourth deferral, narrowed to them). The intent sentence of MARSHL-CAP-303, the
   last sentence of its Success clause ("off, the subverb refuses with the usage code and the operator appends by
   hand") and the title of MARSHL-REQ-245 still describe the memlog route; the amendment after the intent says what
   `resolve` does now. Three lines of the marshal PRD (`prd-pyforge-marshal-2026-07-25.md` lines 3616, 3617 and 3687)
   still carry the tag 'unbuilt, Story 139.12, blocked'; the PRD is a v6 document and is left. All of these are for
   the lead session's spec-text pass.

Landed on the wave's branch by cherry-pick with Story 139.19, as 17 picks of lane `v7-w2-marshal-p`: this Story's
`87b1d655ee` to `3abd6f6ff5`, and the picks of both Stories run `87b1d655ee` to `08131339fe`. On the wave's branch
the test files of both Stories and the skill's meta tests: 341 passed, and the skill-forge test that was red
before the landing.

Stays open: three deferral entries in this plan (the compiled skill's prose and signatures, medium, Story 139.20;
the undeclared root handoff, medium, the wave 2 integration change; the v6 clauses of MARSHL-CAP-298 to
MARSHL-CAP-302, low, the lead session's spec-text pass). No operator-run proof is owed.

## Spec Change Log

- 2026-12-12: written on branch `v7-w2-marshal-p` from the Story's text in the archived `epics.md`, released by
  ruling (cb). `draft`, then `ready-for-dev`, then `in-progress`. The Story's Surface names the glossary and the contract at their v6
  paths; this plan names them where the fold put them (the marshal initiative's `pyforge-marshal/` companions). Three
  files join the Surface: the live-tree test file (the default standards exist on the tree) and the compiled
  pyforge-marshal skill's `SKILL.md` and `provenance-map.json`, whose anchors name the defs this Story removes or
  moves (`tests/meta/test_skf_domain_skill.py` reads them).
- 2026-12-12: `in-review` at `899da42131`, with the Result above. Two `deferred:` entries: the compiled skill's
  prose (Story 139.20) and the texts handed to the lead.
- 2026-12-16: the Result's scratch paths repointed after the lane's tmpfs scratch was cleared on 2026-12-13; the
  bar re-measured in a clone at the lane's final commit; still `in-review`.
- 2026-12-16, after the review (PASS): the start count of the marshal unit and meta half corrected from 9 to 8, the
  "Root handoffs: none" text replaced by the file the review found, and three deferrals added or raised: the compiled
  skill's signatures with its prose (medium, Story 139.20), the undeclared root handoff (medium, the lead) and the
  contract row's "only write path" (low, the lead's render). Still `in-review`.
- 2026-12-12: passed the separate review; closed `done` by the lead session (see "Reviews and `done`" in Result).
  `review_loop_iteration` is 1. The first deferral gains two signatures, the second the lead session's decision,
  the third (the contract row) is closed by the close, and the fourth is narrowed to the v6 clauses the close does
  not render.

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-240` (FR-240) and `MARSHL-REQ-245` (FR-245). Restored: `MARSHL-REQ-240` from `archive-v6/epics.md` line 12976 (Story 139.12's `**FR/AD:**` line: `FR-240`); `MARSHL-REQ-245` from `archive-v6/epics.md` line 12976 (Story 139.12's `**FR/AD:**` line: `FR-245`).

Also named 2026-12-19 by marshal Story 140.2, so that the plan carries every id its entry covers: `MARSHL-CAP-300`, `MARSHL-CAP-301`.
