---
title: "83.3: The capability and requirement readers read prefixed ids, and the guild's Specs where they fold"
type: feature
ticket: 3
created: '2026-12-16'
status: done
story: 83-3-the-capability-and-requirement-readers-resolve-ids-through-the-map
spec: spec-pyforge-doctor
difficulty: 'high'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check that judges; a gated gate is a silent green (the Story's Flag line)
surface: ["src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/one_chain.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_ledger.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py", "scripts/chain_sprawl_baseline.py", "docs/governance/chain-sprawl-baseline.json", "docs/governance/fr-baseline.json", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_one_chain.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_one_chain_fr_arrows.py", "src/shared/packages/pyforge-doctor/tests/unit/test_capability_ledger.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_verified.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_caller_reach.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_dream_chain.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_dreams_hygiene.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_readers_v7.py", "src/shared/packages/pyforge-doctor/tests/unit/test_live_capability_ledger_case_list.py", "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_capability_effect_caller_reach.py", "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_one_chain.py", "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_one_chain_fr_arrows.py", "src/shared/packages/pyforge-doctor/tests/meta/retired_planning_path_baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-capability-and-requirement-readers-read-pref-plan.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md
  - docs/foundry/capability-id-map.yaml
  - docs/foundry/capability-ledger.yaml
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py
  - src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py
warnings:
  - >-
    Built on lane `v7-w2-doctor-f` from `3b011e5972` (the folded wave tip `8d1da2b825` plus doctor Story 83.7, under
    review). Story 83.4 builds on top of this Story in the same lane and also changes `sources/chain.py` and
    `sources/store.py`; each Story's change is in its own commits.
deferred:
  - summary: >-
      The fold derived eight PRD-derived requirement lines from prose that only mentions an FR id, not from its
      definition: HERALD-REQ-49 (FR-14.2), MARSHL-REQ-229 (FR-229), MARSHL-REQ-232 (FR-232), WARDEN-REQ-44 (FR-44),
      MASON-REQ-1 (FR-1), MASON-REQ-58 (FR-58), STEWRD-REQ-60 (FR-61) and STEWRD-REQ-74 (FR-75) carry text such as
      "is the next free id)." and no arrow. `fr-without-cap` reads a derived line for its arrows only, so they raise
      nothing; their text is still wrong and the fold's repair should drop or rewrite them (rulings (am), (an)).
    evidence: >-
      `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md` line 80 reads
      `- HERALD-REQ-49 (FR-14.2): is the next free id).`; the herald PRD defines no FR-14.2, it mentions it at its
      lines 1603 and 1715. Read as definitions, the eight lines were eight `fr-without-cap` FAILs on this lane.
    location: scripts/bmad_v7_fold.py:24
    severity: medium
  - summary: >-
      `capability-effect`'s caller reach reads the store for the first time since the conversion and WARNs 470 times
      (225 `capability-effect-absent-surface-path`, most of them v6 paths in the `**Surface:**` field an entry's
      description carries; 202 `capability-effect-no-surface-line`; 40 document surfaces; 3 no-caller). Advisory;
      the rewrite of converted history (Epic 84) clears the carried paths.
    evidence: >-
      `python -m pyforge.doctor.sources capability-effect` in `-e pyforge-guild` on the lane: exit 0, 470 WARN lines;
      at `3b011e5972` it printed nothing. The reader is
      `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py`.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py:1055
    severity: low
  - summary: >-
      `chain-completeness --layers --project pyforge-<s>` exits 0 for all eight stations now that `dream-chain`'s
      orphan index reads the store, but each run still carries one `chain-layers-audit-unevaluable` WARN: the layer
      audit reads a `planning-artifacts` tree no station has any more.
    evidence: >-
      On the lane each of the eight runs prints `chain-layers-audit-unevaluable: warn -- project 'pyforge-doctor' has
      no planning-artifacts tree`; no `dream-without-spec` line remains (it did at `3b011e5972`, per the review of
      83.10). The reader is in `sources/board.py`, outside this Story's Surface. Read at the close of the Story: the
      message quoted is no longer in `board.py` (Story 83.10, landed on the wave after this lane was cut, moved the
      audit to the initiative through the adapter); whether a run still prints a warning is not measured here.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:922
    severity: medium
  - summary: >-
      `scripts/flag_inventory.py` still joins capabilities over the v6 tree (`epics.md`, SPEC.md) through
      `capability_effect`'s text joins and `_resolve_surface_paths`, so that function keeps the v6 planning root as a
      candidate for a caller that names no initiative folder: one `planning-artifacts` constant stays in
      `capability_effect.py` (the guard's row lowered 3 to 1). The Story that moves the flag inventory drops it.
    evidence: >-
      With the candidate removed, `tests/scripts/test_flag_inventory.py::test_a_document_reference_with_a_line_suffix_is_still_a_document`
      failed in the first final bar (`lane-doctor-f/b2/final-83-3-first/scripts-lib.log`); the guard's baseline row
      for `capability_effect.py` / `planning-artifacts` is 1.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py:398
    severity: low
  - summary: >-
      The store adapter reads two shapes differently from `tickets.py`: a list item indented by one space and an
      indented table row are taken as the detail of the line above, where `tickets.py` declares each a requirement
      line (it skips only a line indented by two spaces or a tab, and trims a table row before it reads it). No
      requirement line of the converted tree has either shape (1,630 lines read equal before and after), so no
      finding differs today.
    evidence: >-
      `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py` `_requirements` takes every line that
      starts with a space or a tab as detail before it tries the item or table grammar (line 318), and
      `_bmad/method/scripts/tickets.py` `_section_declared_items` skips an indented line only at two spaces or a tab;
      the review of 83.3 named the shapes. Story 83.11 and Story 83.12 settle the grammar.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:318
    severity: low
  - summary: >-
      The adapter declares a list item only when a list marker precedes the id, but `tickets.py` strips a marker
      when there is one and declares a marker-less `ID: text` line in a requirement section too, so the adapter
      reads none of those lines. No requirement line of the converted tree is marker-less, so no finding differs
      today.
    evidence: >-
      `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py` takes `declared` only `if marker`
      (line 334), and `_bmad/method/scripts/tickets.py` `_section_declared_items` removes the marker with an
      optional substitution before it matches the id; the review of 83.3 named the shape. Story 83.11 (trace and
      lint) and Story 83.12 count what `tickets.py` declares, so the grammar is settled there.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:334
    severity: low
  - summary: >-
      Story 83.1's retired-path guard reads string constants only (an `ast.Constant` that is not a bare string
      statement), so a retired path assembled at run time from fragments, none of which holds a retired literal, is
      not seen. The sources 83.3 rewrote spell no retired path either way.
    evidence: >-
      `src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py` collects only
      `ast.Constant` string nodes (lines 105 to 117); the review of 83.3 named the gap, which the plan of the
      version-drift Story (83.9) records at the same line. Story 83.12 widens the guard.
    location: src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py:115
    severity: low
  - summary: >-
      `capability_ledger._LIVE_STATUSES` is read by nothing now that a capability is live when an initiative ticket
      holds it, and `extract_caps` and `CapHeading` (the v6 `SPEC.md` heading extract) are called by tests alone.
      They are dead on the converted store; a later Story drops them with their tests.
    evidence: >-
      `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_ledger.py` defines `_LIVE_STATUSES`
      at line 77, `CapHeading` at line 131 and `extract_caps` at line 182, none called by the source's gather path;
      the review of 83.3 listed the three.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_ledger.py:77
    severity: low
  - summary: >-
      `capability-effect`'s verified half judges nothing on today's tree: it WARNs a capability line with no
      `verified:` line only in an initiative whose status is terminal (`shipped`, `realized` or `done`), and all nine
      initiative tickets are `in-progress`. Its tests plant a terminal initiative, so the rule is held, but a real
      finding appears only when an initiative closes.
    evidence: >-
      `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py` `missing_verified_findings`
      skips every row whose initiative status is not terminal; `status: in-progress` is line 8 of each
      `_bmad-output/program-pyforge/tickets/initiative-pyforge-<station>/initiative-pyforge-<station>.md`.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py:257
    severity: low
  - summary: >-
      The live caller-reach test of `capability-effect` fails on the wave: the amended line of DOCTOR-CAP-22 yields no
      no-caller finding on the real tree
    evidence: >-
      2026-12-16, the landing session of Stories 83.3 and 83.4 (`landing-doctor-83-3-4.md` in the lead's kept notes): of
      the 48 landed test files, 1479 passed and 2 failed; one is
      `test_live_fleet_proves_capability_effect_no_caller_finding`, which the landing session read failing on the base too.
      No owner is named.
    location: src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_capability_effect_caller_reach.py:37
    severity: medium
---

<intent-contract>

## Intent

**Problem:** on the converted tree every capability and requirement reader looks for `SPEC.md` files under
`_bmad-output/projects/*/planning-artifacts/specs/` and `docs/governance/spec-*/`, and for PRDs under
`planning-artifacts/prds/`. None is there any more: each Spec is folded into its initiative ticket, whose requirement
lines carry prefixed ids (`DOCTOR-CAP-104`, `DOCTOR-REQ-3 (FR-3)`). `capability-ledger` reads no capability and FAILs
every one of its 1,092 rows `orphan-row`; `dream-chain` reads no Spec and FAILs 15 Dreams `dream-without-spec`;
`fr-without-cap`, `chain-sprawl`, `dreams-hygiene` and `capability-effect` read nothing and pass, vacuously.

**Approach:** each reader takes the initiative tickets, their requirement lines and frontmatter, the PRDs, the
prefix table and the entries' statuses from the store adapter (`sources/store.py`), extended in a commit of its own
with its own tests. No reader spells a store path or `docs/governance/spec-`.

### Readings this Story makes

- **A capability** is a requirement line whose id is `<PREFIX>-CAP-<n>`, in any of the nine initiative tickets; a
  line whose id is `R<n>` with a `CAP-<n>` provenance, or `CAP-<n>` with no prefix, is unrepaired and FAILs
  `capability-ledger` (evidence `kind: unrepaired-capability-line`; the check code is the source's own).
- **A requirement arrow** is read on a PRD-derived line of the ticket (`<PREFIX>-REQ-<n> (FR-<n>)` or the fall-back
  `R<n> (FR-<n>)`; its FR id is the provenance) and on each line of the initiative's PRD, by the grammar of Story 50.1.
  A cite is a prefixed id; it resolves when a requirement line of any initiative holds it. A cite with no prefix
  (`CAP-m`, `spec-<x> CAP-m`) no longer resolves: it is `fr-cap-unresolved` with the reason `unprefixed`.
- **The prefix table** is `docs/foundry/capability-id-map.yaml` § `prefixes` (steward Story 164.4), read through the
  adapter: a ledger row id `<ledger_prefix>:CAP-<n>` resolves to `<prefix>-CAP-<n>`, so `_CUTOVER_PREFIXES` goes; a
  row already in the prefixed form is read as it is. A row's `heading` is compared with the `handle` the map keeps
  for its capability. The steward case list is the `case-list.md` in the companions folder of the Spec the table
  names `REGEN`.
- **A Story expiry** `"<station>:<E>.<S>"` resolves to the status the adapter gives entry `<E>.<S>` of that
  station's initiative (the plan's, else the story file's); `done` FAILs `a-only-expiry-lapsed`, a `blocked` entry is
  silent, and no entry is `a-only-expiry-unresolved`.
- **A Spec**, for `dream-chain` and `dreams-hygiene`, is each Spec slug an initiative ticket's frontmatter names (the
  keys of `owner-dream` and `surface`), with `owner-dream` and `covers-dreams` read by that slug and its status the
  initiative ticket's `status`; its project is `pyforge-<station>`, or `guild` for the guild's initiative, where
  guild-owned Dreams belong. INV-3 judges each station's initiative: a `prd-*` folder, an `architecture-*` folder
  and a `tickets/tickets.toml` beside the ticket (the three check kinds as they are).
- **chain-sprawl's unit** (this plan reads "the nine initiatives' containers" as the Specs each initiative holds):
  each Spec slug of each initiative but the station's own (`pyforge-<station>` in its own initiative), keyed
  `<initiative>/<spec slug>` in the baseline's `specs` list; a Spec's `fold-exemption` is read from its ticket's
  frontmatter by slug. Dream files are judged as before.
- **capability-effect**: the `verified:` half reads each capability line's detail; a line in an initiative whose
  status is terminal (`shipped`, `realized` or `done`) with no `verified:` line WARNs as before. The caller-reach half
  joins a capability to the entries whose `covers` names its id and reads the `surface` of the last such entry's plan,
  else its story file.

## Boundaries & Constraints

**Always:** reach every store path through `sources/store.py`; show each new or restated test red first; read every
verdict from its exit code; keep every check code, `Source` member and exit code.

**Never:** edit a `tickets.toml`, a `SPEC.md`, an initiative ticket's requirement lines, a memlog, the id map or the
capability ledger; read `archive-v6/`; spell `docs/governance/spec-`.

## Acceptance Criteria

The Story's Given / When / Then / And, as `archive-v6/epics.md` § Story 83.3 holds them.

## Binding

- Capability: DOCTOR-CAP-92, DOCTOR-CAP-18, DOCTOR-CAP-87 and DOCTOR-CAP-95 (amended 2026-12-06 and 2026-12-07);
  `spec-one-chain-per-station` keeps the rules of `chain-sprawl`, `fr-without-cap` and `fold-complete`; no AD moves.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', as the converted tree's build rules read it.

## Verification

**Commands:** the unit tests of the six sources and the adapter; `capability-ledger-check`, `fr-without-cap-check`,
`chain-sprawl-check`, `dream-chain-check`, `dreams-hygiene-check` and `capability-effect-check` on the lane; doctor's
two halves and `tests/scripts` compared by failing test id with the start commit (`3b011e5972`); both cross-station
ratchets; `lint-types`; the planning-store guard; the retired-path guard.

## Result

**Built and committed; ready for review.** Commits on `v7-w2-doctor-f`, from `3b011e5972` (the folded wave tip plus
doctor 83.7): `8fc7a86606` and `60372bb965` (the store adapter's
extension, each with its own tests: `tickets.py`'s requirement grammar, the id map, PRDs, companion folders, the
ticket's path); `cfa4b43240` capability-ledger; `fd2d49c8de` dream-chain and dreams-hygiene; `3e1f05bddd`
fr-without-cap and chain-sprawl; `eb6410daea` the chain-sprawl baseline, stamped once (its own commit, for the
operator's approval); `60eea5ae36` capability-effect; `ac6279737d` the Then tests and the guard's baseline;
`323870584b` a format; `a190461a19` the flag inventory's join kept loadable. The plan's commits are `7c4b71aece`,
`7d6c5caaf2` and the one that writes this section. The restated test modules ride with their source's commit; three
of those restatements were drafted by delegated agents on the build session's design and checked by it.

**Each Then, its test** (`tests/unit/test_sources_capability_readers_v7.py`, each red against the sources as they
stood: `lane-doctor-f/b2/red-83-3-then.log`, 11 of 13 red; the two others red with the rule removed, below):

- An arrow that names no capability line's id FAILs `fr-cap-unresolved` and a resolving one passes:
  `::test_an_arrow_that_names_no_capability_line_fails_and_a_resolving_one_passes`.
- Two Specs of one initiative that share a number are two capabilities, each under its own prefix:
  `::test_two_specs_of_one_initiative_that_share_a_number_are_two_capabilities`.
- A ledger row naming a capability no initiative ticket holds FAILs `orphan-row`, in either form of its id:
  `::test_a_row_naming_a_capability_no_initiative_holds_is_an_orphan_in_either_form`, in its two parametrized cases:
  the row's id in the ledger's form and in the prefixed form, each naming a doctor capability number no line defines.
- A governance Spec's capability is read from the guild's initiative: `::test_a_governance_specs_capability_is_read_from_the_guilds_initiative`;
  a planted reader of `docs/governance/spec-` fails the guard of Story 83.1:
  `::test_a_planted_reader_of_the_governance_spec_folders_fails_the_guard` (red with the literal removed from the
  guard's list: `b2/red-83-3-guard-rule-removed.log`).
- A row whose expiry names a `done` entry FAILs and a `blocked` one is silent:
  `::test_a_story_expiry_naming_a_done_entry_fails_and_a_blocked_one_is_silent[doctor:7.1-…]` and `[doctor:7.2-…]`;
  an expiry naming no entry stays `a-only-expiry-unresolved`: `::test_a_story_expiry_naming_no_entry_is_unresolved`
  (red with the rule removed: `b2/red-83-3-expiry-rule-removed.log`).
- A Dream no initiative ticket owns is the `dream-chain` gap: `::test_a_dream_no_initiative_ticket_owns_is_the_dream_chain_gap`;
  and, for the lead's note from the review of 83.10, `dream_chain_orphan_index` names only the unowned Dream's
  project: `::test_the_orphan_index_names_only_the_project_of_an_unowned_dream` (`b2/red-83-3-orphan-index.log`).
- A capability line with a `verified:` line under it reports nothing in `capability-effect`:
  `::test_a_capability_line_with_a_verified_line_under_it_reports_nothing`.
- A capability line left unrepaired (`R<n> (CAP-<n>)`, or `CAP-<n>` with no prefix) FAILs:
  `::test_a_capability_line_left_unrepaired_fails[…]`.
- The adapter extension (its own commits) and its tests in `test_sources_store.py`, red on the old adapter
  (`b2/red-83-3-store.log`, 5 of 5).

**The And clause, measured on the lane head:**

- `capability-ledger-check`, `fr-without-cap-check`, `chain-sprawl-check`, `dream-chain-check`,
  `dreams-hygiene-check` and `capability-effect-check` exit 0 on the lane (`fold-complete-check` too; after the fix
  below, `chain-sprawl-check` exits 2 on the guild Spec until the fold fix lands). At the start
  `capability-ledger` exited 2 (1,092 `orphan-row` FAILs) and `dream-chain` 2 (15 `dream-without-spec`); now 969
  capability lines match the ledger's 969 rows. `fr-without-cap` measured nothing at the start (97 stale WARNs); now
  1,402 definitions, 1,267 enforced, 6 advisory `fr-arrow-no-title-overlap` WARNs. `capability-effect` printed
  nothing; its caller reach now WARNs 470 times (deferred below).
- **The two baselines.** `docs/governance/fr-baseline.json` needs no stamp: read through the store, its keys
  (`pyforge-<station>`) and its arrowless ids match the PRDs exactly (no stale and no grown entry), so it is
  unchanged. `docs/governance/chain-sprawl-baseline.json` is stamped once (`scripts/chain_sprawl_baseline.py
  --snapshot --force --ruling-sha e630e43330`, `eb6410daea`): its 6 Dream rows are v6's (the snapshot's extra row for
  `docs/dreams/feature-flag-governance.md`, which carries its own exemption, was left out); its Spec rows are keyed
  `<initiative>/<spec slug>`: the 8 v6 Spec folders that are Specs (the stray story-spec folder `spec-19-1-…` is
  gone), plus two rows justified here: `marshal/pyforge-core` existed at the ruling SHA but v6 left it out only
  because its folder name looked like a station's; `guild/feature-flag-governance` did not, and v6 passed it by its
  SPEC.md `fold-exemption: governance`, a key the fold did not carry (deferred below; the lead's decision). **The
  guild row was dropped after review** (the fix below): the baseline now holds nine Spec rows, and `chain-sprawl`
  FAILs on the guild Spec until the fold keeps the key.
- **The adapter's grammar** (the And's question): it now follows `tickets.py` on all five points: a numbered item and
  a table row are requirement lines, a dash or `--` separates an id from its text, a lower-case id is none and an id
  inside an HTML comment is none. Reason: the trace and lint sources (Story 83.11) count what `tickets.py` declares,
  and a reader that disagrees would report a capability the tool does not see. On the converted tree the reading is
  unchanged (1,630 requirement lines before and after, `b2/reqs-old.txt`, `b2/reqs-new.txt`).
- **Readings this Story makes**, beyond the Intent: a capability the id map does not carry is post-PIN (`--append`
  WARN) where one it carries is HARD when unclassified, since the map holds every capability the fold carried; the
  post-PIN Spec WARN is a prefix-table Spec with no capability line and no row; a PRD-derived ticket line is read for
  its arrows only (whether an FR has an arrow is its PRD definition's to say); a capability's title, for the counted
  run and the advisory overlap, is the heading the id map keeps; a ticket whose frontmatter does not parse keeps the
  v6 `unparseable-frontmatter` WARN.
- **The guard's baseline** lost every row of `one_chain.py`, `capability_ledger.py` and all but one of
  `capability_effect.py` (`planning-artifacts` 3 to 1, for the flag inventory: deferred below); `chain.py` lost
  `epics.md` (2) and `specs/spec-` (1) and dropped `SPEC.md` 7 to 3 and `planning-artifacts` 9 to 3 (the rest are
  spec-surface's, Story 83.4, and other Stories'). The guard exits 0.
- **The lead's note from the review of 83.10.** `dream_chain_orphan_index` reads the store through `dream-chain`;
  `chain-completeness --layers --project pyforge-<s>` exits 0 for all eight stations with no `dream-without-spec`
  line. Each run still carries one `chain-layers-audit-unevaluable` WARN from `sources/board.py`'s layer audit
  (deferred below), so the runbook's per-station Verify is exit 0 but not WARN-free.
- **The bar** against the start (`3b011e5972`, measured once in a disk clone, `lane-doctor-f/b2/start`), at
  `a190461a19` (`b2/final-83-3`): no test id fails that did not at the start. Doctor unit half 0 and 0 (3,089
  passed); live half 108 at the start, 104 now (4 repaired: `test_live_capability_ledger_case_list`,
  `test_live_cutover_ledger::test_capability_ledger_reports_no_fail_on_the_regenerated_ledger`,
  `test_live_sources_capability_effect_caller_reach`, `test_live_sources_one_chain::test_live_tree_fr_without_cap_has_no_fail_at_ruling_snapshot`);
  speed 0 and 0; `tests/scripts` 7 and 7; `scripts-lib-test` 14 and 14, the same ids (the build counted 13: the one id,
  `tests.scripts.test_fleet_picture_baseline_drift_attention::test_dispatch_branch_candidates_do_not_import_marshal`,
  failed in the disk clone the start was measured in and passes in the lane worktree, a clone-versus-worktree
  artifact, not a repair; measured in the lane worktree at both ends, the count is 13 and 13, the same ids); aggregate 1 and 1; core ratchet passes; steward ratchet 8 and 8, none naming
  a file of this Story; the planning-store guard 1 and 1 (the fold scripts); the retired-path guard exits 0;
  `lint-types` exits 0. The first final bar (`b2/final-83-3-first`) found two new `test_flag_inventory` failures,
  both this Story's: `a190461a19` repaired them.
- **For the lead** (the texts are not in this tree): the five contract read-lines (`dream-chain`,
  `capability-effect`, `capability-ledger`, `chain-sprawl`, `fr-without-cap`) as `lane-doctor-f/b2/texts-83-3-contract.diff`
  writes them; and the four `(unbuilt; Story 83.3)` tags to drop from DOCTOR-CAP-18, DOCTOR-CAP-87, DOCTOR-CAP-92 and
  DOCTOR-CAP-95 (`initiative-pyforge-doctor.md` lines 89, 158, 163, 166), through `bmad-agent-po`.

**Fix after review, 2026-12-16.** The review of the build sent it back on two test-strength findings and the
baseline stamp; the fix session (lane `v7-w2-doctor-f-fix2`, from `48424758c1`) changed no source file, only tests,
the baseline and this plan. Each mutant ran on a scratch copy of the doctor package's `src/`, put first on
`PYTHONPATH`, and the copy was deleted after; the logs are in `lane-doctor-f-fix2/mutants/`.

- **S1, the adapter's grammar test pinned neither the comment rule nor the dash separator** (`8e814794c4`,
  `tests/unit/test_sources_store.py::test_a_requirement_line_is_read_by_the_grammar_tickets_py_declares`). The
  comment fixture's id had a seven-letter prefix the id grammar refuses anyway; it is now the same id under a
  four-letter prefix, and the test adds two list lines whose one-letter-prefixed ids are followed by a hyphen and a
  space and by a double hyphen, with their rows. Red
  against both mutants: `store.py` `_without_comments` returning `text` (`mutants/s1-comments.log`: the comment's id
  is read as a fifth row) and `|-[ \t]` removed from `_DECLARED_SEPARATOR` (`mutants/s1-separator.log`: the
  hyphen-separated id is missing). Green on the sources as they are (`green/green-s1-s2.log`).
- **S2, no test read an arrow from a PRD-derived ticket line alone** (`b9a17b7204`,
  `tests/unit/test_sources_capability_readers_v7.py::test_an_arrow_on_a_prd_derived_ticket_line_is_read_when_the_prd_resolves`).
  The PRD defines `### FR-3: ... ← DOCTOR-CAP-1`, which resolves; the ticket carries
  `DOCTOR-REQ-3 (FR-3): ... ← DOCTOR-CAP-98`, which no line holds; the test asserts one `fr-cap-unresolved` FAIL
  for FR-3, from the ticket's path, naming `DOCTOR-CAP-98`. Red against the review's mutant, `one_chain.py`
  `_requirement_document` with `lines[requirement.line] = ...` replaced by `pass`
  (`mutants/s2-pass.log`: no finding), green as the source is. The helper `_build` takes a `prd` for it. A format
  commit, `3c2abc20e9`, follows (`lint-types` read the new test's one long line).
- **The baseline stamp** (`7aff4e3bab`): the `guild/feature-flag-governance` row is dropped and the
  `marshal/pyforge-core` row stays (it stood at the ruling SHA; the review confirmed decision 1). `chain-sprawl`
  read-only on the worktree now exits 2 with one FAIL, `chain-sprawl-unexempted` on
  `guild/feature-flag-governance`, and it stays red until the lead's fold fix on the wave keeps `fold-exemption`
  by Spec slug (`KEPT_FRONTMATTER` in `scripts/bmad_v7_fold.py` and the repair step that writes the key on the
  folded tree); `one_chain.py`'s `_judge` already reads the key. This Story does not touch the fold.
- **Decision (3), recorded for the lead's DOCTOR-CAP-87 text** (the review kept the builder's reading as defensible;
  the lead amends DOCTOR-CAP-87 at the close). "Post-PIN" on the converted store is read from the id map, not from the
  ledger's `source_sha` (`76f576068d`, which predates the fold, so every line the fold made would be later than
  it): a capability line an initiative ticket holds that `docs/foundry/capability-id-map.yaml` does not carry (the
  map holds every capability the fold carried) and that no ledger row names is one WARN, `kind: append`, `<id>:
  post-PIN unclassified --append`; one the map carries and no row names stays a FAIL `unclassified CAP-N`; and a
  prefix-table Spec with no capability line and no row is one WARN `<prefix> (<spec>): post-PIN Spec without a
  ledger row --append`. The Spec WARN applies no live-status test (the prefix table lists no status), where the
  current text says a post-PIN Spec that is `absorbed` or `draft` is not reported; the text should say which it
  keeps (`capability_ledger.py` lines 618 and 635 to 647). Proposed sentence for DOCTOR-CAP-87, replacing "the post-PIN
  check reads a Spec that an initiative ticket gained after the ledger's `source_sha` (unbuilt; Story 83.3)":
  "the post-PIN check reads a capability line an initiative ticket holds that the capability id map does not carry,
  and a Spec of the map's prefix table with no capability line and no ledger row, each one `--append` WARN; the id
  map, not the ledger's `source_sha`, marks the line the fold drew, since that SHA predates the fold."
- **Deferrals added from the review's low DEFERs**: the adapter's two grammar gaps against `tickets.py`
  (`store.py:318`, `store.py:334`), the 83.1 guard reading string constants only, the dead
  `capability_ledger` names, and the verified half judging nothing on today's tree (the `deferred:` list above).
- **The bar on the final commit**, against `48424758c1`, both ends measured in this one worktree (no disk clone;
  `lane-doctor-f-fix2/start-bar`, `final-bar`): doctor unit half 0 and 0 (3,089 and 3,090 passed, the one more being
  the S2 test); live half 104 and 105; speed 0 and 0; `tests/scripts` 7 and 7; `scripts-lib-test` 13 and 13;
  aggregate 1 and 1; core ratchet passes at both ends; steward ratchet 8 and 8; the planning-store guard 1 and 1;
  the retired-path guard exits 0; `lint-types` exits 0. The one new id, in the live half, is
  `tests.unit.test_live_sources_one_chain::test_live_tree_chain_sprawl_has_no_fail_at_ruling_snapshot`: it reads the
  real tree, and the dropped guild row makes `chain-sprawl` FAIL on `guild/feature-flag-governance`; the lead's fold
  fix, which keeps `fold-exemption` by Spec slug, repairs it. Every other id is the same at both ends.

### Reviews and `done`, 2026-12-12 (the lead session)

Two review rounds, both by one reviewer (`af3c8a75ac34d5677`). The first, on lane `v7-w2-doctor-f`
(`3b011e5972..48424758c1`), sent the Story back on test strength only. S1: the adapter's grammar test
(`test_sources_store.py::test_a_requirement_line_is_read_by_the_grammar_tickets_py_declares`) pinned neither the HTML-comment
rule (its comment id had a seven-letter prefix the grammar refuses anyway, so a `_without_comments` that returned its text
passed) nor the dash separator (removing `|-[ \t]` from `store.py` passed, since no case had a `-` or `--`). S2: no test read
an arrow on a PRD-derived ticket line alone (`one_chain.py` line 913 replaced by `pass` left every test green). The lead
session had the fix made on a fix lane (`v7-w2-doctor-f-fix2`, fix session `a40d8400fcdf79dd3`, `48424758c1..19bb0268d9`), which
also dropped the guild row from the chain-sprawl baseline stamp (decision 2). The narrow re-review passed it (the lead
session's running notes, item 181), so `review_loop_iteration` is 2.

Measures, as the reviewer took them in the first round. The real tree reads 969 capability lines against the ledger's 969 rows;
`fr-without-cap` reads 1,402 definitions, enforces 1,267 and gives 6 advisory WARNs; `chain-sprawl`, `dream-chain`,
`dreams-hygiene` and `fold-complete` exit 0; `capability-effect` gives 470 WARNs; `chain-completeness --layers` exits 0 on all
eight stations; the adapter reads 1,630 requirement lines field-equal to `tickets.py`; the restated tests are the same or
stronger. Of about 36 mutants 3 survived: the two of S1 and the one of S2. Suites under `-e pyforge-doctor`: unit half 0
failing; live half 108 failing ids at the start and 104 at the end; the other halves and the ratchets the same; `lint-types` 0.
The fix session's own bar, against `48424758c1` in one worktree: unit half 3,089 and 3,090 passed (the one more is the S2
test), live half 104 and 105, the one new id being the expected red of decision 2.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The build's decisions (2), (3) and (4) are accepted: the review found (2), that a PRD-derived ticket line is read for its
   arrows only, true of the Story, and judged (3) defensible; Story 83.4 is built next from `48424758c1` in the same lane.
2. Decision (1), the chain-sprawl baseline: ruling (an) and Epic 84's hard boundary bar a baseline row added to bring a count
   down. The `marshal/pyforge-core` row corrects the baseline to what stood at the ruling SHA, which the review confirmed
   (`guild/feature-flag-governance` passed in v6 only through `fold-exemption: governance`, which the fold dropped); the
   guild's row is not accepted. The fold keeping `fold-exemption` by Spec slug is the fix, made by the lead session at
   integration: `KEPT_FRONTMATTER` in `scripts/bmad_v7_fold.py` now lists it (line 98) and a repair step writes it, so
   `chain-sprawl` exits 0 on the wave and the plan's second entry leaves `deferred:`.
3. The builder's reading of 'post-PIN' is kept: the id map, not the ledger's `source_sha` (which predates the fold), marks a
   capability line the fold drew. DOCTOR-CAP-87 says so, by the one sentence rendered at this close and recorded by a decision
   line on the doctor memlog. The review's medium deferral for this is closed by that render.
4. The status tags `(unbuilt; Story 83.3)` of DOCTOR-CAP-18, DOCTOR-CAP-87, DOCTOR-CAP-92 and DOCTOR-CAP-95 read `(built
   2026-12-12; Story 83.3)`, each naming only this Story. The five contract rows the builder's kept diff gives, for the sources
   `dream-chain`, `capability-effect`, `capability-ledger`, `chain-sprawl` and `fr-without-cap`, are applied word for word; the
   review disputes none of them.
5. The review's low deferrals (the adapter's two grammar gaps against `tickets.py`, the guard that reads string constants only,
   the dead `capability_ledger` names and the verified half judging nothing on today's tree) were already entries; the
   entries that carried a path with no line have the line, read at this close. The landing session's red, the caller-reach
   test, is added as an entry.

Landed on the wave's branch through a landing session (`a0f110ecc401d2f12`, lane `v7-w2-land-doctor-g`), which cherry-picked
this Story's lane with doctor Story 83.4's and three commits of its own: `5e7db6f209` (the plan, ready for dev) to `a26a4fc10d`
(the fix's bar), then `5a1e1651c5` (the plan's fake ids described without quoting them). The landing session read the doctor
package's tests at 3111 passed and 0 failing, and the 48 landed test files at 1479 passed and 2 failed (the caller-reach test
above, and the chain-sprawl snapshot, which the fold's fix at integration cleared).

Stays open: ten deferral entries (three medium, seven low); the older v6 sentences of DOCTOR-CAP-87 about a `SPEC.md` added after
the `source_sha` and a post-PIN Spec that is `absorbed` or `draft`, which the amended clause no longer matches, are the lead
session's. No operator-run proof is owed.

## Spec Change Log

- 2026-12-16: written at ready-for-dev by the build session; moved to in-progress when the build began.
- 2026-12-16: moved to in-review by the build session; five findings outside the surface recorded under
  `deferred:`.
- 2026-12-16: fixed after review by the fix session (two test-strength findings, the baseline stamp's guild row,
  the scripts-lib count, five low deferrals); the status stays in-review for the narrow re-review.
- 2026-12-12: `done`, closed by the lead session after two review rounds (a send-back and its narrow re-review, passed by
  the second; `review_loop_iteration` is 2). The closed `fold-exemption` entry leaves, locations are written, one entry
  is added, and the Result's last part holds the reviews, the lead session's decisions and what stays open.

</intent-contract>
