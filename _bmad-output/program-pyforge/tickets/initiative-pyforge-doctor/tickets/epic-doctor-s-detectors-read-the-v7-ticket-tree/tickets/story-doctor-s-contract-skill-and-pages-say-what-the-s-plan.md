---
title: "83.12: Doctor's contract, skill and pages say what the sources read, and the guard's baseline is empty"
type: chore
ticket: 12
created: '2026-12-17'
status: done
story: 83-12-doctor-s-contract-skill-and-pages-say-what-the-sources-read-and-the-guard-s-baseline-is-empty
spec: spec-pyforge-doctor
difficulty: 'medium'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md", "src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py", "src/shared/packages/pyforge-doctor/tests/meta/retired_planning_path_baseline.json", "src/shared/packages/pyforge-doctor/tests/meta/test_public_contract.py", "src/shared/packages/pyforge-doctor/tests/meta/test_station_persona.py", "src/shared/packages/pyforge-doctor/tests/meta/test_skf_domain_skill.py", "src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py", ".agents/skills/bmad-agent-doctor/SKILL.md", ".agents/skills/pyforge-doctor/skill-brief.yaml", "scripts/detectors.py", "docs/how-to/run-and-understand-detectors.md", "docs/how-to/run-a-deferral-burn-down.md", "docs/map.yaml", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/deps.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_ticket_trace.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_spec_lint.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py", "scripts/fleet_picture.py", "tests/scripts/test_fleet_picture_store_paths.py", "tests/scripts/scripts-lib-test.txt", ".agents/skills/bmad-agent-doctor/customize.toml", ".agents/skills/bmad-agent-doctor/transcripts/doctor-monitor-e2e.json", "src/shared/packages/pyforge-doctor/README.md", "src/shared/packages/pyforge-doctor/pixi.toml", "docs/how-to/diagnose-with-doctor.md", "docs/how-to/one-chain-station-ops.md", "docs/explanation/one-chain-lock-and-mop.md", "src/shared/packages/pyforge-doctor/tests/unit/test_live_cutover_ledger.py", "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_capability_effect_caller_reach.py", "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_source_spec_resolution.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_source_spec_resolution.py", "src/shared/packages/pyforge-doctor/tests/meta/test_portal_fleet_pulse.py", "src/shared/packages/pyforge-doctor/tests/meta/test_epics_status_tracks_the_ledger.py", "src/shared/packages/pyforge-doctor/tests/fixtures/capability_effect/epics-doc-surface.md", "src/shared/packages/pyforge-doctor/tests/unit/test_capability_ledger.py", "src/shared/packages/pyforge-doctor/tests/unit/test_hygiene_definitions.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_layers_audit.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_currency.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_writer_lock.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md
  - docs/dreams/pyforge-doctor.md
  - scripts/canonical_names_check.py
warnings:
  - >-
    Built on doctor's lane `v7-w2-doctor-k`, cut from the wave tip `6e256e493c`, which holds Stories 83.2 to 83.11,
    83.13 and 83.14 (83.8, 83.11, 83.13 and 83.14 in review, named met by the lead session).
  - >-
    Generated pages this Story makes stale are not regenerated here (the lead regenerates every page at the wave close):
    `docs/how-to/pixi-tasks.md`, `docs/reference/detectors.md`, `docs/reference/station-verify-commands.md` and the
    `docs/MAP.md` render of `docs/map.yaml`.
deferred:
  - summary: >-
      The retired-path guard keeps the Tier-3 sprint-feed rows of the drift check and its reference copy while marshal's
      adapter-smoke scaffold still writes the feed (ruling (ae)); each goes when marshal retires the feed.
    evidence: >-
      `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py` line 385 and
      `scripts/bmad_drift_check.py` line 175 classify `sprint-status*.yaml`; marshal's `cli/adapters.py`
      `_materialize_smoke_scaffold` writes it.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:385
    severity: low
  - summary: >-
      The public-contract test's Inputs check rejects only a row that names a retired literal, so an Inputs row naming a
      file its source no longer reads, but no retired literal, still passes.
    evidence: |-
      2026-12-17, the separate review of Story 83.12 (round 1); the owner is doctor. `_retired_reads` in
      `test_public_contract.py` tests each Inputs token against `_RETIRED_READS` only.
    location: src/shared/packages/pyforge-doctor/tests/meta/test_public_contract.py:1446
    severity: low
  - summary: >-
      `doctor check --durability`'s help still says the category reads "Marshal's tracked sprint ledgers", which the
      conversion archived.
    evidence: |-
      2026-12-17, the narrow re-review of Story 83.12's fixes; the owner is doctor. The help text is in
      `pyforge/doctor/__main__.py`.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/__main__.py:146
    severity: low
---

<intent-contract>

## Intent


## Boundaries & Constraints

**Always:** show each new or restated test red first; read every verdict from its exit code; keep every check code.

**Never:** regenerate a generated page; edit a the initiative ticket, a memlog, a ledger, a Dream, the capability id map or an
initiative ticket's requirement lines; stamp the spec-surface baseline; run the fold with `--root .`; rebuild the
compiled skill (the operator's Skill Forge act).

## Acceptance Criteria


## Binding

- Capability: spec-pyforge-doctor DOCTOR-CAP-104 (the baseline reaches empty; FR-37); DOCTOR-CAP-97 and DOCTOR-CAP-84
  realized with no text change; no AD moves.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', as the converted tree's build rules read it.

## Verification

**Commands:** `pixi run --frozen -e pyforge-doctor pytest src/shared/packages/pyforge-doctor/tests/meta -q`; doctor's two
halves, `tests/scripts` in `pyforge-ci` and the two cross-station ratchets compared by failing test id with the start
commit (`6e256e493c`); `lint-types`; the planning-store guard; `scripts/canonical_names_check.py`;
`scripts/ad_citation_check.py`.

## Result

**Built** on `v7-w2-doctor-k` from `6e256e493c`:

- The public-contract test reads the contract at its v7 place (88 errors gone). The contract gains Story 83.11's rows
  (two Sources, their codes, the `_findings` computed site, the error roots, the scripts Doctor runs, two Inputs rows,
  the fleet picture's ATTENTION line), Story 83.8's verified texts, the `bmad-drift` row's `.agents/skills/`, and loses
  a stale `backlog-intake-unevaluable` code. Two new meta-tests: an Inputs row naming a retired path fails (planted
  rows red), and `ticket-trace`/`spec-lint` stay out of `scripts/detectors.py`, `doctor check`'s default categories and
  the monitor's axes (planted red). The identity test reads schemas only (a planted missing `$id` row stays red).
- Its baseline goes from 12 rows to 8: the fleet picture's two, the check code's and chain's left; `board.py`'s
  `tickets.toml` row counts the glob spelling the review of Story 83.1 named (1 to 2), a decision for the lead. The
  rest wait as the deferrals say.
- The store adapter hands `tier3_folder_name()`; chain's source-spec reading and the fleet picture take Tier 3's name
  from the resolver; the fleet picture reads marshal's drain queue at its initiative folder (red first).
- The compiled-skill test reads `.agents/skills/`. The skill brief names the contract at its v7 place.
- Review deferrals closed: ticket-trace's `declared > lines`, both sources' exit 1 with a report (each red on its
  mutant); the writer tokens of the ticket-tree shapes are each writer's own (a row naming a wrong existing writer was
  green before, red now).
- The detectors how-to names the two advisory sources and the memlog-question rule; both how-to pages re-read and
  re-stamped. `docs/map.yaml` names the station-verify page's policies at their initiative folders.
- Repository guard: doctor's group 115 entries to 107; 46 carry a reason.

**Bar** (failing ids, start `6e256e493c` to HEAD): doctor unit 0 to 0 (3212 to 3216 passed); live 91 to 3, the 88
`test_public_contract` ids repaired, no new id; the speed budget red at both (load); `tests/scripts` (pyforge-ci) 3 to
3; core ratchet 18 passed at both; steward trigger map 7 failed at both, no line names a file this Story added.

## Review fixes

The review of 2026-12-17 sent the Story back with two findings; the lead session decided both under operator ruling
(cd). Built on lane `v7-w2-doctor-k2` from `ca3c39e8b9`. Red logs are in
`/home/rxm7706/.cache/pyforge-wave2-work/lane-doctor-k2/` (`start/live.log` holds the three reds at the start).

2. The `about` text of `retired_planning_path_baseline.json` and its generator is true of the eight rows left.
3. **Left as planning gaps, for the lead to mint:** the flag inventory's capability join (six rows), the Tier-3
   sprint-feed rows (two), the compiled doctor skill's rebuild (the operator's), the unbuilt tags.


The Story stays `in-review`.

### Reviews and `done`, 2026-12-17 (the lead session)

- Two rounds by one separate session (operator ruling (bx)). The full review: SEND BACK on two findings, doctor's live
  half not at exit 0 (three live tests) and 61 entries without a reason in doctor's group of steward Story 165.4's
  guard; the built work sound (26 mutants killed or equivalent; doctor's live half 91 failing ids to 3, no new id); the
  build's decision on board's row (one count to two) accepted. The narrow re-review of the fixes above: PASS; doctor's
  live half 1628 passed, 0 failed; the guard exit 0; the four restated tests red on their plants; doctor's group 67
  entries, none without a reason (29 moved, 11 pruned, 21 reasons true); the three pages true.
- It stayed `in-review` because its Then's empty baseline waited on the flag inventory's join (doctor Story 83.15,
  minted for it and now done) and on marshal's smoke feed (marshal Story 139.24, gated on a bmad-loop release with a
  ticket mode).
- Operator rulings: (ct), 'Decide after bmad-loop research (Recommended)'; the research found no released bmad-loop
  with a verified ticket mode, so marshal Story 139.24 stays gated; then (cu), "go with the exemption, keep building":
  the entry's Then is amended (`2bf2ed8e7b`) so the retired-path guard's baseline holds only the two smoke-feed rows,
  `sources/factory.py:385` and `scripts/bmad_drift_check.py:175`, each with a written reason naming marshal Story
  139.24, which retires them. Since Story 83.15 the baseline holds exactly those two rows, and its `about` names
  marshal Story 139.24.
- Decisions of the lead session (under the operator's standing word 'Pre-approve, keep final gate (Recommended)'; not
  the operator's words): both send-back findings are fixed in a fix lane rather than deferred; the entry's `after`
  gains 83.15. DOCTOR-CAP-104's capability-ledger note now reads built by Stories 83.1, 83.12, 83.15 and 83.17.
- The medium one, the flag inventory's join, is closed by Story 83.15 and its row, DW-doctor-83-12, is resolved in the
  wave's closeout. Two capability lines of the doctor ticket still carry an `(unbuilt; Story 83.n)` tag, naming
  Stories 83.4 and 83.9 (done in wave 2), which the And clause asks the building Story to drop; this close renders
  neither, as neither names this Story. The rebuild of the compiled doctor skill is the operator's.

## Spec Change Log

None.

</intent-contract>
