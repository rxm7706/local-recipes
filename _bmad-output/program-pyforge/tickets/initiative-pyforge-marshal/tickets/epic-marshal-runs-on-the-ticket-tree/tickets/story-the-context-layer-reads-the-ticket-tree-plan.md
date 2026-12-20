---
title: "139.13: the context layer reads the ticket tree"
type: chore
ticket: 13
created: '2026-12-12'
status: done
story: 139-13-the-context-layer-reads-the-ticket-tree
spec: spec-pyforge-marshal
difficulty: 'medium'
risk: 'low'
review_loop_iteration: 1
followup_review_recommended: false
surface: ["src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/context.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/derived_context.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/planning_graph.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/substrate.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/scribe_cli.py", "src/shared/packages/pyforge-marshal/tests/unit/test_cli_context.py", "src/shared/packages/pyforge-marshal/tests/unit/test_cli_context_retrieve.py", "src/shared/packages/pyforge-marshal/tests/unit/test_derived_context.py", "src/shared/packages/pyforge-marshal/tests/unit/test_context_bundle.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/integration-layers.md", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/benchmark.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/structure_graph_dispatch_benchmark.py", "src/shared/packages/pyforge-marshal/tests/unit/test_cli_benchmark.py", "src/shared/packages/pyforge-marshal/tests/unit/test_structure_graph_benchmark_live_tree.py", ".agents/skills/pyforge-marshal/0.1.4/pyforge-marshal/SKILL.md", ".agents/skills/pyforge-marshal/0.1.4/pyforge-marshal/provenance-map.json"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/integration-layers.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/story-marshal-s-build-session-rules-are-overrides-and-plan.md
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
  - src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py
  - _bmad/custom/bmad-build-auto.toml
warnings: []
deferred:
  - summary: "`ScribeCli.refresh` and the `index refresh --declare` grammar it binds have no production caller once `marshal context refresh` declares nothing"
    evidence: "`src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/scribe_cli.py:172` (`refresh`), its pure halves `render_scribe_refresh_argv`, `parse_refresh_report`, `SCRIBE_REFRESH_ARGV`, `SCRIBE_DECLARE_OPTION` in `core/derived_context.py`, and the refresh tests of `tests/unit/test_scribe_cli.py` (outside this Story's surface); kept so no file outside the surface changes for a Then that does not need it"
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/scribe_cli.py:172
    severity: minor
  - summary: "`epic_context_output_relpath` and `continuity_output_relpath` name two distills nothing writes from the cutover, and `implementation_artifacts_relpath` builds the Tier-3 path from a pattern; doctor's Tier-3 table cites all three as marshal's writers"
    evidence: "`src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/derived_context.py:127`; doctor's rows at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:368` and `:414`, and `src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py:116`; retiring them is one change with doctor's rows (owner: none in Epic 139; the lead names one)"
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/derived_context.py:127
    severity: minor
  - summary: "`marshal context advisory` still builds its Tier-3 run folder from the `_bmad-output/projects/<slug>/implementation-artifacts` pattern rather than `pyforge.core.planning_store.execution_dir`"
    evidence: "`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/context.py:803` (`_session_advisory_runs_dir`, its path pattern at `:809`); doctor's Tier-3 scan (`src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py:744`) reads a Tier-3 segment only from a literal chain, so moving it loses `session-advisories` there until the scan learns the resolver (owner: none in Epic 139; the lead names one)"
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/context.py:803
    severity: minor
  - summary: "marshal's skill still says `retrieve` reports the distill fallback and `refresh` reports one epic's derived-context freshness"
    evidence: "`.agents/skills/pyforge-marshal/0.1.4/pyforge-marshal/SKILL.md:144` to `:147`; only its anchors moved here (owner: marshal Story 139.20, marshal's skill reads v7)"
    location: .agents/skills/pyforge-marshal/0.1.4/pyforge-marshal/SKILL.md:147
    severity: minor
  - summary: "the override disposition row for the epic-context freshness rule names Story 139.9 as removing marshal's reads of the cache; Story 139.13 removed them"
    evidence: "`docs/governance/bmad-override-dispositions.toml:50` (row `build-auto-step-01-epic-context-freshness`, `owner`); steward's file (owner: the lead)"
    location: docs/governance/bmad-override-dispositions.toml:54
    severity: minor
  - summary: "the two MRS-BENCH-001 no-station branches of `marshal benchmark` that the compare-legs test does not reach: the structure-graph measure and the per-layer compare"
    evidence: "2026-12-12, the separate review of Story 139.13 (mutation survivors; it named the lane's lines 395 and 598-599). Read at the close on the wave's branch: the `except planning_store.PlanningStoreError` of the structure-graph measure at `cli/benchmark.py:396` and of the per-layer compare at `:663` have no test, while the plain compare's branch at `:556` has `test_compare_refuses_a_slug_that_names_no_station_for_its_default_artifact`. The lead session's decision: the wave 2 integration change adds the two tests."
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/benchmark.py:396"
    severity: low
  - summary: "prose in code comments and docstrings still describes `MRS-CTX-001` and `MRS-CTX-002` for the v6 listing and the compile-on-hunch fallback, and the context bundle's module text says the CLI lists the planning directories"
    evidence: "2026-12-12, the separate review of Story 139.13 (it named `core/findings.py:1455-1463` and `:2172-2175` on the lane). Read at the close on the wave's branch: `core/findings.py:1406` ('no planning-artifacts directory to list') and `:2159` ('falls back to Story 28.8's epic-context file'), `core/verdict.py:385-390`, `adapters/scribe_cli.py:22` and `:194`, `core/context_bundle.py:19`. The lead session's decision: owner marshal Story 139.20 (marshal's skill and persona read v7)."
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/verdict.py:385"
    severity: low
  - summary: "`marshal context bundle` takes an empty declaration, so its digest pins none of the ticket's story file, plan or epic file"
    evidence: "2026-12-12, the lead session's decision on the build's hand-back of Story 139.13: bundle pinning epic files is deferred. The comment at `cli/context.py:640` and the empty tuple at `:641` are where a later Story adds the files; no Story is named for it."
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/context.py:641"
    severity: low
  - summary: "the structure-graph navigation manifest names `spec-pyforge-marshal/integration-layers.md` under the initiative folder, which the fold of steward Story 164.4 removed; its live test asserts every manifest path is a file"
    evidence: "2026-12-12, the lead session's decision on the build's hand-back of Story 139.13 (the live test pins companions at `<initiative>/spec-pyforge-marshal/`). Read at the close: that folder is gone and the file is `pyforge-marshal/integration-layers.md` under the initiative folder; `tests/unit/test_structure_graph_benchmark_live_tree.py:23-24` finds the missing path. The test was not run at the close. The wave 2 integration change re-points the manifest and the test with the other code that names a removed `spec-*/` folder."
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/structure_graph_dispatch_benchmark.py:53"
    severity: medium
---

<intent-contract>

## Intent

**Problem:** marshal's context verbs still read the v6 store. `marshal context refresh` declares two derived
artifacts, an epic-context distill and a continuity distill, from a listing of
`_bmad-output/projects/<slug>/planning-artifacts/` (`core/derived_context.py`), writes a manifest and asks scribe
which went stale; v7's build compiles no such distill. `retrieve` builds its query for an epic and falls back to the
epic-context file; `bundle` lists the same v6 folders. `marshal benchmark` builds its Tier-3 paths and its tracked
structure-graph artifact from a `_bmad-output/projects/<slug>/` pattern, and its pinned navigation manifest names
three v6 story specs and a v6 Spec companion that the conversion moved.

**Approach:** `refresh` declares nothing: it reports the mode `none-declared`, writes no manifest, starts no scribe
process and exits 0; a policy that turns `derived-context` on adds one WARN `MRS-CTX-002` naming the layer as having
nothing left to keep. `retrieve` answers for the ticket `<station>:N.M`: it needs the station's initiative folder
(`pyforge.core.planning_store.initiative_dir`), its graph query names the ticket, and its fallback names the ticket's
story file and its epic file as the ticket tree joins them (`pyforge.core.ticket_tree.read_statuses`, no process),
never `epics.md` or an epic-context file; `MODE_EPIC_CONTEXT_FALLBACK` keeps its value. `bundle` takes the initiative
folder through the resolver and carries the empty declaration `refresh` makes. `bootstrap` and `pack` read no
planning-store path (their members are `.codegraph/` and `.claude/data/pyforge-scribe/`), so they need no change. The
benchmark's Tier-3 paths come from `planning_store.execution_dir`, the structure-graph artifact from the initiative
folder's `benchmarks/`, and the navigation manifest names the three plans and the companion where the conversion left
them, built through the resolver. Tests first, red.

Ledger key: `139-13-the-context-layer-reads-the-ticket-tree`. Type / Effort / Deps: chore / M / S-139.1 (built, in
review), S-139.9 (built, in review; this lane's start commit `a163030005`). Flag: none (a chore).

## Boundaries & Constraints

**The lead's notes (2026-12-12), quoted as the lead's:** "Never run a real `marshal context
refresh|retrieve|bundle|bootstrap|pack` against a real loop home, any harness, model or benchmark run; drive the verbs
through their functions with fakes and kit-built stores (`pyforge.testing_kit`), and through the CLI only on a scratch
tree. The `scribe=` seam takes fakes only; pin nothing on scribe's real node counts." "Keep
`MODE_EPIC_CONTEXT_FALLBACK == \"epic-context-fallback\"`." "Files outside the Story's Surface
(`cli/context_bootstrap.py` is one): change them only where a Then needs it and list each with its reason."

**Always:** each test first and red, its log in the lane's scratch; a fixture ticket tree is built with
`pyforge.testing_kit.ticket_store`; no store-path literal in marshal's source (the one-resolver guard).

**Never:** edit a `SPEC.md`, memlog, `contract.md`, ledger, Dream, `tickets.toml` or `integration-layers.md` (its new
text goes to the lead); change 139.9's files; remove the Tier-3 path helpers doctor's Tier-3 table cites
(`implementation_artifacts_relpath`, `epic_context_output_relpath`, `continuity_output_relpath`) without doctor's rows.

## Acceptance Criteria

As the Story's Given / When / Then / And in the archived `epics.md` (`### Story 139.13:`), with MARSHL-CAP-178's and
MARSHL-CAP-179's amended clauses.

## Binding

- Capability: spec-pyforge-marshal:MARSHL-CAP-178 and MARSHL-CAP-179 (amended 2026-12-06); MARSHL-CAP-174, MARSHL-CAP-192 and MARSHL-CAP-193 realized; no
  AD moves.
- Dream: `docs/dreams/pyforge-marshal.md` (2026-12-06, 2026-12-07); released by ruling (cb).
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', read as the converted-tree rules read it.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` -- expected: no failing id the start commit lacked
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test` -- expected: no failing id the start commit lacked
- `git grep -n -e planning_artifacts_relpath -e planning_specs_relpath -e 'epics\.md' -- src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/context.py` -- expected: prints nothing
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_planning_store_has_one_resolver.py -q` -- expected: exit 0
- `pixi run --frozen -e pyforge-guild lint-types` -- expected: exit 0

</intent-contract>

## Spec Change Log

- 2026-12-12: written on branch `v7-w2-marshal-k` from the Story's text in the archived `epics.md`, released by
  ruling (cb). `draft`, then `ready-for-dev`.
- 2026-12-12: build started; `in-progress`.
- 2026-12-12: built and measured; `in-review`. Four files outside the Story's Surface joined `surface:`, each for a
  reason the Result names. The AD-23 guard (`tests/meta/test_ad23_inline_key_format_guard.py`) reddened on the first
  end bar, an inline `f"{epic}.{story}"`; the ticket's story key now comes from `core/identity.py`.
- 2026-12-12: passed the separate review; closed `done` by the lead session (see "Reviews and `done`" in Result).

## Result

Built on `v7-w2-marshal-k` from `016a5e9dd9`: `28949c867a` (the context verbs), `b539d5ec77` (the benchmark's homes),
`b84b4c27ff` (the story key from identity), `a2e016b101` (the bundle's refusal tests), and `c4531c25f3`, `4c7ec3c029`
(the skill's line anchors).

- **`refresh`** reports the mode `none-declared` with `artifacts: []`, writes no manifest, starts no scribe process and
  exits 0; a policy that turns `derived-context` on is one WARN `MRS-CTX-002`, exit 0.
  `test_cli_context.py::TestRefreshDeclaresNothing` (4) and `TestCliSurface` (2 restated).
- **`retrieve`** answers for `<station>:<epic>.<entry>` (identity's `TicketKey`) with recall scoped by the slug; its
  fallback names the ticket's story file (or its plan) and its epic file, read through `pyforge.core.ticket_tree`;
  a station with no initiative folder is `MRS-CTX-001` and calls no scribe. The mode keeps the name
  `epic-context-fallback` (steward's override reads it). `test_cli_context_retrieve.py::TestContextRetrieveCli`
  (8; the graph and fallback tests build a kit store and pin that no `epics.md` or epic-context file is named).
- **`bundle`** takes the initiative folder through `planning_store.initiative_dir`; its declaration is empty; the digest
  is stable across two runs (`TestContextBundle::test_two_runs_against_the_same_fixture_tree_produce_an_identical_digest`);
  a station with no initiative folder, or a slug that names no station, is `MRS-CTX-001` even with a v6 planning folder
  planted. **`bootstrap`** and **`pack`** read no planning-store path; `cli/context_bootstrap.py` is unchanged.
- **`core/derived_context.py`** loses the declaration over the v6 listing, its source patterns and the freshness
  mapping, with their 21 test ids; it keeps the Tier-3 path helpers doctor's Tier-3 table cites
  (`TestTier3Paths`), the manifest, the scribe grammar and the layer reads.
- **`marshal benchmark`** writes its two comparison artifacts under `planning_store.execution_dir` (a slug that names no
  station is `MRS-BENCH-001`), its structure-graph artifact under the initiative's `benchmarks/`, and builds the
  navigation manifest through the resolver: 5 tests in `test_cli_benchmark.py` and 2 live tests in
  `test_structure_graph_benchmark_live_tree.py`, which find every manifest path and the tracked artifact on the tree.
- **`integration-layers.md`** is unchanged here; its new lines go to the lead with the SPEC sentences.

Files outside the Story's Surface: `tests/unit/test_cli_benchmark.py` and `tests/unit/test_structure_graph_benchmark_live_tree.py`
(the And's benchmark homes and manifest need tests), and marshal's `SKILL.md` and `provenance-map.json` (line anchors
into `cli/context.py` and `run_context_refresh`'s signature, which `tests/meta/test_skf_domain_skill.py` checks).

Bar (operator ruling (p)), start `fa274555fe` (139.9's final bar), end `a2e016b101`: package half 8 failing ids at start,
7 at end, none new; live half 56 and the same 56. The package half has 20 fewer ids (`test_derived_context.py` 32 to
15, `test_cli_context.py` 43 to 31, `test_cli_context_retrieve.py` 9 to 13, `test_cli_benchmark.py` 51 to 56) and the
live half 2 more. `lint-types` exit 0; the one-resolver guard exit 0; the trigger-map, core-exclusions and doctor Tier-3
ratchets fail on the same ids at start and end, and no failure line names a file of this Story.

### Reviews and `done`, 2026-12-12 (the lead session)

One review round, `PASS` (reviewer `abed07222aac0cb6f`, lane `v7-w2-marshal-k`, `a163030005..3d056d96e4`), so
`review_loop_iteration` is 1. It sent nothing back.

Measures, as the reviewer took them: 26 mutants, 24 killed; the two survivors are the two `MRS-BENCH-001` `except`
branches (a deferral above). No v6 planning path is read by the context verbs or the benchmark; `MODE_EPIC_CONTEXT_FALLBACK`
keeps its value; `run_context_refresh` lost `scribe=` and has no outside caller; the build-auto override reads only
`data.mode` and `data.text`; the 14 skill anchors match; the new live test is no root handoff (the handoffs are
identical at the start and at the head). Probes on a clone of the real tree: `retrieve` for `marshal:139.13`,
`marshal:139.9` and `marshal:28.31` names the plan or story file and the epic file; `refresh` reports `none-declared`
with one WARN `MRS-CTX-002`, exit 0 and no manifest; the bundle digest is stable, and a root with no initiative is
`MRS-CTX-001`. Suites id for id: package half 7 failing (8 at the start, the load flake gone), the other package 0, live
half the same 56 plus 2 new passing ids; `lint-types` exit 0; store guard 15; the ratchets unchanged.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The citation of deferral 3 is corrected at this close. The review gave `cli/context.py:816`; read on the wave's
   branch, line 816 is blank, `_session_advisory_runs_dir` is at `:803` and its path pattern at `:809`, so the entry
   cites `:803`.
2. The two untested `MRS-BENCH-001` branches are fixed in the wave 2 integration change, two tests (fix-now).
3. The stale prose about `MRS-CTX-002` and a `planning-artifacts` listing belongs to marshal Story 139.20.
4. Bundle pinning epic files is deferred (low): the bundle's declaration is empty.
5. The skill re-anchor is accepted (precedent `5c9a0d7e3e`).
6. The live test pins companions at `<initiative>/spec-pyforge-marshal/`; the fold of steward Story 164.4 moved
   companions to their homes, so the post-fold integration change re-points the manifest and the test, with the other
   code that names a removed `spec-*/` folder.
7. At this close the status tags of MARSHL-CAP-178 and MARSHL-CAP-179 read built. Their success sentences and the lines
   of `integration-layers.md` that the build's hand-back proposes are left for the lead session's spec-text pass: the
   review reports matching probes but names none of those sentences.

Landed on the wave's branch by cherry-pick: lane `v7-w2-marshal-k`, 9 commits, `37337c5bcb` (the plan, ready for
development) to `fad54cc004` (the plan, moved to in-review); one anchor conflict in the compiled marshal skill was
resolved to the lane's lines. Two lead commits followed on the wave: `cdd7c7d3d0` re-anchors the skill's
`cli/context.py` anchors to the code that both Stories 139.17 and 139.13 moved, and `64ae34efef` moves the
no-initiative retrieve test's policy to the repository defaults (Story 139.17 reads station policy from the initiative
folder, so the v6-path policy no longer turned the layer on): red on the wave before, green after, red again with the
initiative check dropped. Wave tip `64ae34efef`; the six test files of the Story pass (125) apart from the one
pre-existing red.

Stays open: nine deferral entries in this plan, one medium (the manifest's removed companion path) and eight low or
minor; Story 139.20 (the stale prose and the skill's text); doctor's Tier-3 table (the helpers the third entry names);
the wave 2 integration change (the two tests, the manifest and its test). No operator-run proof is owed.
