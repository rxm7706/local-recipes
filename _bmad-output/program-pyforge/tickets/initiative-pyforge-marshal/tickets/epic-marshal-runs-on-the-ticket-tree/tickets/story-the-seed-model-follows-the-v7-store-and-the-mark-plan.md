---
title: '139.17: the seed model follows the v7 store, and the marker, the two links and scripts/bmad-switch retire'
type: chore
ticket: 17
created: '2026-12-12'
status: done
story: 139-17-the-seed-model-follows-the-v7-store-and-the-marker-and-the-two-links-retire
spec: spec-pyforge-marshal
difficulty: 'high'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/manifest.yaml", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/files/bmad-multiproject.md.j2", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/files/dream-first-workflow.md.j2", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/files/tiers.md.j2", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/files/portability-contract.md.j2", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/files/model-ignores.gitignore.j2", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/derive/projects_index.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/seed.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/scope.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/policy.py", "src/shared/packages/pyforge-marshal/tests/unit/test_seed_derive_projects_index.py", "src/shared/packages/pyforge-marshal/tests/unit/", "scripts/bmad-switch", "tests/scripts/test_bmad_switch_hard_fail.py", "tests/scripts/test_bmad_switch_reexec.py", ".marshal/seed-state.yml", ".gitignore", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/detect/inventory.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/fs.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/model/artifact.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/verbs/init.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/verbs/adopt.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/files/model-badge.md.j2", "README.md", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/adapters.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/", "src/shared/packages/pyforge-marshal/tests/", "src/shared/packages/pyforge-marshal/README.md", "scripts/bmad-loop-worktree", "tests/scripts/test_local_branch_full_ref_scripts.py", "tests/durations/pyforge-marshal.json", ".github/workflows/marshal-local-recipes-seed-oracle.yml", "docs/how-to/adopt-the-operating-model-with-marshal-seed.md", "docs/reference/marshal-seed-findings.md", "docs/reference/marshal-seed-managed-regions.md", "docs/reference/github-workflows.md", "docs/map.yaml"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/extraction-manifest.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/story-the-station-policy-lives-in-the-initiative-folde-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/story-factory-dispatch-and-drain-run-one-ticket-on-the-plan.md
  - docs/governance/bmad-module-set.toml
  - docs/dreams/pyforge-marshal.md
  - docs/dreams/pyforge-steward.md
  - .claude/docs/bmad-v7-knowledge-base.md
warnings: []
deferred:
  - summary: "Docs pages still tell a reader to run the retired switch launcher, and two list it under sources:; after the operator's removal docs-currency reads each as a dead reference"
    evidence: "`docs/how-to/manage-worktrees-with-bmad.md` lists the launcher under sources: and instructs on it; so do `docs/reference/agent-instruction-notes.md`, `docs/reference/agents-md-on-trigger.md`, `docs/how-to/driving-a-pyforge-station-backlog.md`, `docs/how-to/one-chain-station-ops.md` and `docs/how-to/upgrade-bmad-core.md`"
    location: docs/how-to/manage-worktrees-with-bmad.md:6
    severity: medium
  - summary: "Two instruction files and atlas's package guide still name the launcher; instruction files are bmad-project-context's and scribe's (CAP-27), not marshal's"
    evidence: "`GEMINI.md` line 13, `.cursor/rules/trunk-worktree-pr.mdc` line 18, `src/shared/packages/pyforge-atlas/AGENTS.md` line 96"
    location: GEMINI.md:13
    severity: low
  - summary: "The compiled marshal skill says a seed verb's slug falls back to the active-project marker, which this Story stops reading; the skill needs a recompile (skf-update-skill), not a re-anchor"
    evidence: "`.agents/skills/pyforge-marshal/0.1.4/pyforge-marshal/SKILL.md` line 150"
    location: .agents/skills/pyforge-marshal/0.1.4/pyforge-marshal/SKILL.md:150
    severity: medium
  - summary: "seed update and adopt never prune a managed record whose manifest entry retired, and rung 6 still checks its hash, so an edit to a retired file makes every update refuse (the launcher's edit in 3ce74e3899 did, until this Story dropped its record through the state store)"
    evidence: "`src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/plan/build.py` says an orphan record is one nothing prunes; `src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/verbs/update.py` hands it to rung 6"
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/verbs/update.py:1467
    severity: medium
  - summary: "The bmad-method referenced-dependency probe reads the v6 installer manifest, which a v7 tree does not hold, so check reports bmad-method not installed on every v7 tree (DRIFT)"
    evidence: "`src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/detect/referenced_deps.py` reads `_bmad/_config/manifest.yaml`; this tree's `_bmad/_config/` holds only `skf-manifest.yaml`"
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/detect/referenced_deps.py:87
    severity: medium
  - summary: "The Projects table reads this estate's program only (planning_store.store_root names program-pyforge), so a repository seeded with another program gets a header-only table"
    evidence: "`src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py` store_root; `src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/derive/projects_index.py` calls it"
    location: src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py:52
    severity: low
  - summary: "Comments, docstrings and one hint string outside marshal still name the launcher (steward, core, scripts, CI, Containerfile)"
    evidence: "`src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py` lines 14 and 2150, `src/shared/packages/pyforge-core/tests/meta/test_process_sole_ownership.py` line 151, `scripts/governance_currency_check.py` line 152, `scripts/memlog_fidelity_check.py` line 178, `.github/workflows/detectors.yml` line 89, `Containerfile` line 194"
    location: scripts/memlog_fidelity_check.py:178
    severity: low
  - summary: "Governance and Frame pages still name the launcher; the flag inventory's CAP-278 row names it as CAP-278's module"
    evidence: "`_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md` lines 200 and 298, `docs/foundry/frames/pyforge.frame.md` line 24, `docs/foundry/frames/stations/marshal.frame.md` line 24, `docs/governance/flag-inventory/pyforge-marshal.md` lines 112-114, 238 and 315"
    location: docs/governance/flag-inventory/pyforge-marshal.md:315
    severity: low
  - summary: "Durations keys of tests this Story renamed or removed stay in the durations file; the runner rewrites them on its next timing pass"
    evidence: "`tests/durations/pyforge-marshal.json` (the two renamed parameter keys moved; the keys of removed symlink and marker tests remain)"
    location: tests/durations/pyforge-marshal.json:1
    severity: low
  - summary: >-
      `test_projects_index_region_body_is_repo_computed` passes the v6 projects path, so it holds nothing of the v7
      derivation of the Projects table.
    evidence: |-
      2026-12-12, the separate review of Story 139.17, DEFER 1, medium: the test builds `_bmad-output/projects`, which
      the derivation no longer reads, and the mutant m17 at `seed/verbs/update.py:884` survives; the review asks for a
      program `tickets.toml` seeded in the fixture and a non-empty row asserted. Owner: the wave 2 integration change
      (the lead session's decision of 2026-12-12, fix-now).
    location: src/shared/packages/pyforge-marshal/tests/unit/test_seed_verbs_update.py:1889
    severity: medium
  - summary: >-
      The findings of `cmd_verify` in `scripts/bmad-loop-worktree` have no test.
    evidence: |-
      2026-12-12, the separate review of Story 139.17, DEFER 2, low: a home off `loop/<slug>`, a Tier-3 link that does
      not resolve to the canonical folder and a changed branch of the main checkout are each reported at
      `scripts/bmad-loop-worktree:196-205`, and the mutant m21 survives. Owner: marshal (the review's word; no Story is
      named).
    location: scripts/bmad-loop-worktree:196
    severity: low
  - summary: >-
      `_declared_policy_paths` has no test for a folder of the initiative tree that is not a station.
    evidence: |-
      2026-12-12, the separate review of Story 139.17, DEFER 3, low: the branch at
      `cli/adapters.py:2199-2208` is untouched by any test, and the mutant m28 survives. Owner: marshal (the review's
      word; no Story is named).
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/adapters.py:2199
    severity: low
  - summary: >-
      `resolve_loop_home_station_slug` still reads the active-project marker, which a loop home that
      `scripts/bmad-loop-worktree` provisions does not hold, so the recall of that home is skipped.
    evidence: |-
      2026-12-12, the separate review of Story 139.17, DEFER 4, low: the review reads the skip at
      `adapters/harness_bmadloop.py:1489` and asks for the slug to come from `BMAD_ACTIVE_PROJECT`. Owner: the wave 2
      integration change (the lead session's decision of 2026-12-12, fix-now: a recall that stops silently).
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/harness_bmadloop.py:1369
    severity: low
  - summary: >-
      The architecture text states AD-11's rule at line 165 and restates it in a dated note at line 1952.
    evidence: |-
      2026-12-12, the separate review of Story 139.17, DEFER 5, low: the lead session's AD-11 amendment (handed back
      for line 165) reaches the first statement alone, so the dated note keeps the old rule that the marker and the
      planning symlinks are per-home and must always agree. Owner: the lead session's spec-text pass.
    location: _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-pyforge-marshal-2026-07-25/architecture-pyforge-marshal-2026-07-25.md:1952
    severity: low
  - summary: >-
      The `marshal_live_paths` list of the station-tests workflow still names the switch launcher.
    evidence: |-
      2026-12-12, the separate review of Story 139.17 and the build's hand-back, decision 4: the lane restored this
      file to its start content, so the launcher's entry goes in the wave 2 integration change; the notes name line
      417 and the line reads 418 in this tree. Owner: the wave 2 integration change.
    location: .github/workflows/pyforge-station-tests.yml:418
    severity: low
---

<intent-contract>

## Intent

**Problem:** after the move to BMAD v7 nothing reads the active-project marker (`_bmad/custom/.active-project`) or
the two top-level artifact links (`_bmad-output/planning-artifacts`, `_bmad-output/implementation-artifacts`): v7 has
no `planning_artifacts` key and a station is selected by `BMAD_ACTIVE_PROJECT` alone. A dispatch still writes all
three into its worktree; the seed manifest still declares the two links, the switch launcher under `scripts/`, and six
suite members that leave the suite's active set; the packaged templates still state the v6 tiers; `projects_index`
manages the marker and the links; and the launcher and its two test modules are still in the tree.

**Approach:** tests first, red. A dispatch writes neither the marker nor the links and no longer verifies a scope
triangle in its worktree; the station policy's base worktree seed paths drop the marker. The manifest drops the
launcher, the two link entries, the v6 specs README and the six members, floors `bmad-method` at the v7.2.1 module
set, and its never-write set names the v7 store. `projects_index` derives the Projects table from the program's
initiatives and loses the marker and link code; the `symlink` primitive and the writable exemptions go with them.
The packaged templates state the v7 tiers and the one-store rule. `cli/seed.py` and `cli/adapters.py` read the
station policy through the initiative folder. `scripts/bmad-loop-worktree`, the one tracked caller of the launcher,
gives its loop home the nested Tier-3 link itself. The launcher's two `tests/scripts` modules go; the launcher's own
removal is the operator's command (amendment B).

Ledger key: `139-17-the-seed-model-follows-the-v7-store-and-the-marker-and-the-two-links-retire`. Type / Effort /
Deps: chore / L / S-139.1, S-139.10, steward:S-164.1. Flag: none (a chore).

### Amendments of the lead session (2026-12-12), built here

- **A.** The Surface gains `cli/adapters.py`: `_gather_declared_model_refs` and the two other reads of the
  marshal policy, and `cli/seed.py`'s project-layer read, take the station policy through the initiative folder
  with `dispatch_policy_path` (Story 139.2), the existing rule applied to a given root; no second resolver.
- **B.** The launcher's own removal is a command the operator runs; this lane removes its two `tests/scripts`
  modules, writes the absence test (red here until that removal, for that one reason alone, shown on a copy of the
  tree), and changes every reader, template, doc and test that names it.
- **C.** `cli/dispatch.py` changes only in the marker and link handling (`_seed_dispatch_worktree_scope`, its one
  call and its import, and the message of the env-drift refusal beside it).

### Readings this Story makes

1. **The v7 store's artifacts in the manifest.** The seed never writes into a planning store, so the manifest
   names the v7 store in its never-write set (`_bmad-output/program-*/**`, `_bmad-output/initiative-*/**`,
   `_bmad-output/backlog/**`, in place of `**/planning-artifacts/**`; `**/implementation-artifacts/**` stays since
   Tier 3 stays), derives the Projects table from the initiatives, and keeps the Tier-3 project subtree. The v6
   `specs-readme` entry (a file under the v6 planning folder) goes. The `project-config` entry stays: the estate's
   resolver still reads `.bmad-config.toml`.
2. **The module set.** The six members leave the referenced entries; `bmad-method` and `bmad-installed-skills` are
   floored at 7.2.1, the release `docs/governance/bmad-module-set.toml` installs; TEA, Skill Forge, bmad-loop,
   Manticore and WDS stay as they are.
3. **The Projects table.** One row per `[[initiative]]` of the program's `tickets/tickets.toml`
   (`pyforge.core.planning_store.store_root`): the slug, the initiative ticket's `status`, the entry's description.
4. **The marker after the move.** `cli/seed.py` resolves the slug from `--project`, then `BMAD_ACTIVE_PROJECT`;
   it reads no marker. `scope.py` stays for `marshal init`'s loop homes ("a parked loop home keeps what `marshal
   init` wrote").
5. **The caller.** `scripts/bmad-loop-worktree` ran the launcher to give its loop home a marker, the two links and
   the nested Tier-3 backlink. It now lays the backlink itself and writes no marker and no link; `--verify` judges
   the branch and the Tier-3 backlink, `--list` names homes by branch. Its seed record is re-accepted.
6. **Tracked state.** `.marshal/seed-state.yml`, the `model-ignores` region of `.gitignore` and the `model-badge`
   region of `README.md` are written by `marshal seed update` and `marshal seed accept` run on a copy of the tree,
   never by hand and never on this checkout.

## Boundaries & Constraints

**Always:** each test first and red; every verdict from its exit code; the store through
`pyforge.core.planning_store` only.

**Never:** commit under `_bmad-output/` except this plan; edit a `tickets.toml`, `SPEC.md`, memlog, ledger or Dream;
run a seed write verb, a dispatch or a session on this checkout; name the launcher in a shell command, edit the
session hook or `docs/governance/guild-roster.json`, or remove the launcher by any route.

## Acceptance Criteria

As the Story states (archived `epics.md`, `### Story 139.17`), with the amendments above.

## Binding

- spec-pyforge-marshal:MARSHL-CAP-201 and MARSHL-CAP-278 (amended 2026-12-06 and 2026-12-07); FR-224; MARSHL-CAP-10, MARSHL-CAP-13, MARSHL-CAP-202
  and MARSHL-CAP-273 realized; AD-11 and AD-36 amended by this change (texts handed back).
- Operator rulings 2026-12-07 (ao), (aq), (ar), (bf); 2026-12-06 (h).

## Verification

- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` and `pyforge-marshal-live-test`: no failing id the start
  (`e85059205a`) lacked, other than the absence test until the operator's removal.
- `marshal seed check --repo-root .` exits 0; `marshal seed update` on a copy leaves the five instruction files and
  `_bmad-output/PROJECTS.md` byte-identical and the skips unchanged.
- `pixi run --frozen -e pyforge-guild lint-types`; `tests/scripts/test_planning_store_has_one_resolver.py`.

</intent-contract>

## Result

Built on `v7-w2-marshal-g` from `e85059205a`; handed to a separate review at `in-review`.

**What changed.** A dispatch writes no marker and no top-level link and verifies no scope triangle in its worktree
(`cli/dispatch.py`, the marker and link lines only); the station policy's base worktree seed paths drop the marker
(`core/policy.py`). The packaged manifest (33 entries) drops the launcher, the two link entries, `specs-readme` and the
six members that left the suite, floors `bmad-method` and `bmad-installed-skills` at `>=7.2.1,<8`, and names the v7
store in its never-write set. `projects_index` derives the Projects table from the program's `[[initiative]]` rows
through `planning_store.store_root`; the seed's `symlink` primitive and the writable exemptions go. The six templates
state the v7 tiers and the one-store rule; `model-ignores` keeps the marker and the two root links ignored for parked
loop homes. `cli/seed.py` and `cli/adapters.py` read station policy through `dispatch_policy_path` (amendment A) and
resolve a slug from `--project`, then `BMAD_ACTIVE_PROJECT`. `scripts/bmad-loop-worktree` lays its own Tier-3 backlink.
The launcher's two `tests/scripts` modules are removed; marshal's own files stop naming the launcher. The seed state,
the `model-ignores` region and the `model-badge` region come from `seed accept` and `seed update` run on an on-disk
clone; the launcher's managed record was dropped through the state store's own read/write (decision 1 below).

**Then by Then (each red first, then green; logs under the lane's scratch folder).**
1. Seed check exits 0 on the converted tree with no finding naming a retired artifact or a member that left: start
   code on a start copy without the launcher exits 1 (HARD: the launcher "declared by the manifest but absent";
   DRIFT naming the six members; INFO naming `specs-readme`); HEAD on a HEAD copy without the launcher exits 0, result
   OK, none of those names. Unit: `test_seed_model_follows_the_v7_store.py` (24 red against the start source).
2. After `seed update` the two regions equal their templates; the state names no retired record; the skips stay:
   `test_seed_state_follows_the_v7_store_live_tree.py` (3 red, 1 pin green, before the state change; 4 green after);
   the empty-plan oracle (`-m slow`) red at the start commit and before the state change, green after. The five
   instruction files and `_bmad-output/PROJECTS.md` hashed identical before and after the update on the copy.
3. A dispatch worktree holds no marker and no top-level link: `test_dispatch*.py` (3 red, then green).
4. The launcher and its two modules are removed, no stub: `test_v6_switch_launcher_absent_live_tree.py`; the two
   module cases green, the launcher case red until the operator's removal, shown red for that file alone on copies.
5. A parked loop home keeps what `marshal init` wrote: the `model-ignores` template test and `test_init_worktree.py`.
6. The caller provisions its own nested Tier-3 link: `tests/scripts/test_local_branch_full_ref_scripts.py` (5 red
   against the start script, 20 green).
7. Interactive sessions select upstream; automation keeps `BMAD_ACTIVE_PROJECT`: the seed and adapters tests that a
   parked home's marker supplies no slug and a station's v6 policy path is not read.

**The bar.** At `013bd524cf` against the start `e85059205a`, compared id for id from junit: the package half (unit and
meta) has one id failing that the start lacked, `test_harness_bmadloop_preflight.py::test_harness_version_matches_the_real_installed_package`
(`harness_version()` returned `None` under a load average near 60; rerun alone it passes), and the start's seven
`test_dispatch_cfe_commit.py` failures; the second package segment passes as at the start; the live half's only new
failing id is the absence test's launcher case, red until the operator's removal. `lint-types` exits 0. In `pyforge-ci` the store guard,
the loop-home resolver guard, the provisioner's module and the durations check pass (40). `scripts-lib-test` exits 1
at the start and here on the same nine ids, none in a file this Story touched. The empty-plan oracle (`-m slow`) passes; it was red at the start commit, where the launcher's edit in
`3ce74e3899` made rung 6 refuse. `docs-currency` names no page the start did not (one fewer: the adopt how-to's dead
reference). The steward trigger-map meta-test fails at the start and here on the same eight ids; the only change is two
more undeclared root handoffs, both this Story's live-tree tests, handed to the lead.

**The compiled skill.** `.agents/skills/pyforge-marshal/0.1.4/` was re-anchored only: 65 line tags in `SKILL.md` and
57 `source_line` values in `provenance-map.json` moved with the lines; its text still says a slug falls back to the
marker (deferred: a recompile).

**Decisions left to the lead (recommendation first).**
1. The launcher's managed record in `.marshal/seed-state.yml` was dropped through `seed/state/store.py`'s own
   `read_state`/`write_state` on the clone, not by a seed verb: no verb prunes a retired record, and update's rung 6
   still hashes it, so the launcher's edit in `3ce74e3899` had made every `seed update` and the empty-plan oracle refuse
   before this branch started. Recommend accepting it (the Story's `git grep` clause needs the record gone); the
   alternative is to keep the record and list `.marshal/seed-state.yml` as a known match. A pruning rule is deferred.
2. `model-ignores` keeps `_bmad/custom/.active-project` and the two root links ignored, for parked loop homes only
   ("a parked loop home keeps what `marshal init` wrote"). Recommend keeping them until loop homes retire.
3. A repository whose state still records the two retired link entries now has them hash-checked by adopt and update
   as plain records; a symlink there fails closed. Recommend accepting it, with `--skip` as the documented way out.
4. The one-line removal of the launcher's path from `marshal_live_paths` in `.github/workflows/pyforge-station-tests.yml`
   is handed to the lead's integration change (this branch restored the file to its start content).
5. Docs, instruction files and comments outside marshal that still name the launcher are deferred (below); the four
   chain-regenerate modules and the two chain-regenerate tests that pin their prompts stay for Story 139.22.

### Reviews and `done`, 2026-12-12 (the lead session)

One separate review (reviewer `af86621a1ba9ad523`, on the lane's `e85059205a..f6737b04bd`) passed this Story with
deferrals, so `review_loop_iteration` is 1; there was no send-back and no re-review.

Measures, as the reviewer took them: 29 mutants, 25 killed; `seed check` exits 0 on a clone, a `seed update` dry run
is empty, the two regions equal their templates, six files are byte-identical and the state's shas recompute equal;
the drop of the launcher's state record through `seed/state/store.py` is sound (restoring the start state turns the
oracle red); parked homes check clean; the compiled skill's re-anchor moved line numbers only (195 tags and 150
`source_line` values match); the workflows page is current; the suites id for id show the package half the same 7
red, and the live half 72, which is 71 plus the absence test's launcher case (its only cause is that the launcher is
still on disk); the oracle passed (2); `lint-types` exit 0.

The review corrected the build's count: the plan's nine entries were four medium and five low, where the hand-back
said four low. This close adds six (one medium, five low), so the plan now holds fifteen, five medium and ten low.

The lead session's run on the landed wave tip (`e93f436d12`), the lane's 30 test files and `test_skf_domain_skill.py`,
gave 3 failed and 2092 passed. The three: the absence test's launcher case (expected until the operator's removal);
`test_skf_domain_skill.py::test_does_not_add_loop_supervisor_ingest` (red on the earlier landed-tip run, so it
predates this Story); and `integration/test_init_worktree.py::test_preflight_end_to_end_converges_seeds_and_acknowledges`
(red on the lane too: the MRS-SPIN-019 parked-homes warning from Story 139.16's commits `8a7fc69274` and `cc60034648`,
so it predates this Story).

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The build's decisions 1 to 3 are accepted: the launcher's state record dropped through the state store's own read
   and write (the deferral for a pruning verb stands), `model-ignores` keeping the three parked-home rules, and a
   retired link record failing closed with `--skip` as the way out.
2. The review's findings 1 and 4, the parked-warning expectation of `integration/test_init_worktree.py` (owner Story
   139.16, done) and the launcher's entry in `marshal_live_paths` are fixed in the wave 2 integration change; the
   review's findings 2, 3 and 5 are low deferrals, recorded here.
3. The chain-regenerate modules and the two tests that pin their prompts go to Story 139.22. The 42 lines that name
   the launcher in docs, instruction files and comments (class I of the build's name classification) stay, covered by
   this plan's entries for those groups; the session hook's denial row for the launcher and its tests stay for steward
   Story 165.8; the compiled skill's text stays a deferral for a recompile; the dated records, the planning store,
   the ledgers and baselines and the retired-name registries are left as they are.
4. The operator is asked for one act: remove `scripts/bmad-switch` on the wave branch (`git rm`, then a commit
   'Remove the active-project switch launcher the v7 store retired', in the lead worktree, before the wave pull
   request). No session can run it, since the session hook denies every shell command that names the launcher. Until
   it is done the absence test's launcher case is the one known red; after it the case goes green.
5. In marshal's `SPEC.md` the status tag `unbuilt; Story 139.17, blocked` of MARSHL-CAP-201 (both dated clauses) and of
   MARSHL-CAP-278 is rendered `built 2026-12-12, Story 139.17`. The added clauses for MARSHL-CAP-201, MARSHL-CAP-202, MARSHL-CAP-203, MARSHL-CAP-278 and
   MARSHL-CAP-279 and the amendments to AD-11 and AD-36 are not rendered: the review did not judge them, and MARSHL-CAP-278's clause
   holds of the tree only after the operator's removal. They wait for the lead session's spec-text pass.

Landed on the wave's branch by cherry-pick: lane `v7-w2-marshal-g`, 16 commits, `086dabc96e` (the plan, in progress)
to `e93f436d12` (the plan, in review), with one stamp-only conflict in `docs/reference/github-workflows.md` resolved on
the lane's lines; `docs_github_workflows.py --check` reads current.

Stays open: fifteen deferral entries in this plan, of which the integration change takes the vacuous test, the slug
read and the workflow line; the operator's removal of the launcher; and the lead session's spec-text pass.

## Spec Change Log

- 2026-12-12: written on branch `v7-w2-marshal-g` from the Story's text in the archived `epics.md` and the lead
  session's amendments A to C. `draft`, then `ready-for-dev`, then `in-progress` as the tests were written red.
- 2026-12-12: built and moved to `in-review`; the Result above records the evidence, the decisions left to the lead and
  the deferrals.
- 2026-12-12: closed `done` by the lead session after one separate review that passed it with deferrals
  (see "Reviews and `done`" in Result).

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-224` (FR-224). Restored: `MARSHL-REQ-224` from `archive-v6/epics.md` line 13051 (Story 139.17's `**FR/AD:**` line: `FR-224`).
