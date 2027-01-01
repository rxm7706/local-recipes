---
title: "Test Architecture — pyforge-scribe"
type: test-architecture
generator: bmad_tea_playwright.py
generator_version: 3.0.0
status: generated
station: scribe
source_fingerprint: d019532d082440e7
story_count: 190
test_file_count: 50
coverage_target_unit: ">=80%"
coverage_target_integration: ">=70%"
---

# Test Architecture — PyForge Scribe

This document is **machine-generated** by `bmad_tea_playwright.py` (v3.0.0). Do not hand-edit; re-run the generator after tickets or tests change.

## Executive Summary

- **Station:** `pyforge-scribe`
- **Source:** the initiative's ticket tree (`pyforge.core.ticket_tree`), and each ticket's declared surface
- **Stories parsed:** 190
- **Epics parsed:** 73
- **Test files inventoried:** 50 under `src/shared/packages/pyforge-scribe/tests/`
- **Frameworks:** pytest (unit/integration/meta) + Playwright where present
- **Coverage targets:** unit ≥80%, integration ≥70% (gated by Story 19.3)
- **Source fingerprint:** `d019532d082440e7`

## Risk Assessment

### High-risk epics

- Epic 67: Say on which harnesses a pack was seen to load (pyforge-knowledge-packs E12; KNWPCK-CAP-12)

### Medium-risk epics

- Epic 1: Team Memory — Capture & Promotion
- Epic 2: Knowledge Graph — Compile & Recall
- Epic 3: Scribe reaches the raw transcripts
- Epic 4: GraphStore on the shared plugin contract
- Epic 5: Scribe owns remaining skill/persona and one portal job
- Epic 6: The compile_surface extras — graphify and cocoindex behind the ports
- Epic 8: Scribe in effect — the compile runs on a schedule the estate owns
- Epic 9: Scoped retrieve can cite the poster’s numbers
- Epic 10: The story you are on compiles; the ones you finished do not
- Epic 11: Recall withholds what landed after last night's compile
- Epic 12: Every recall door uses the same default bag
- Epic 13: Planning novels stay files; the graph holds pointers
- Epic 15: Graphify walks the named code trees, not the warehouse
- Epic 16: Recall names the surface, not a kind bag
- Epic 17: One owner for “where is this symbol?”
- Epic 18: Planning retrieve names the planning surface
- Epic 20: The managed instruction block carries no aspiration (spec-pyforge-scribe SCRIBE-CAP-30)
- Epic 21: The instruction surface names the estate first (spec-python-foundry-cutover fnd:CUTOVR-CAP-15)
- Epic 22: The local Postgres cluster starts from any checkout (spec-pyforge-scribe SCRIBE-CAP-31)
- Epic 23: The instruction surface loads once (spec-pyforge-scribe SCRIBE-CAP-27)
- Epic 24: Every session reads one derived picture of the BMAD estate (spec-pyforge-scribe SCRIBE-CAP-32)
- Epic 25: The estate catalog reads only in-tree skills (spec-pyforge-scribe SCRIBE-CAP-32)
- Epic 26: Phase 4+5 of the deferral burn-down: scribe's open medium and low deferrals
- Epic 27: The instruction surface carries the requirement-arrow rule (spec-pyforge-scribe SCRIBE-CAP-27, SCRIBE-CAP-29; spec-one-chain-per-station CHNSTN-CAP-5 amended)
- Epic 29: Every pre-rule scribe runtime capability sits behind a kill switch (1 flags, one per CAP; the Guild flag rule's retrofit capability, Q6)
- Epic 28: The archived scribe Dreams live in one archive home (spec-one-chain-per-station:CHNSTN-CAP-11)
- Epic 30: The absorbed scribe Spec folders live in one archive home (spec-one-chain-per-station:CHNSTN-CAP-11)
- Epic 32: The instruction surface, team memory and the seed state the ruled cutover (spec-pyforge-scribe SCRIBE-CAP-1, SCRIBE-CAP-27, SCRIBE-CAP-35)
- Epic 31: The scribe Spec and its public contract say what the code does (spec-pyforge-scribe SCRIBE-CAP-4, SCRIBE-CAP-33, SCRIBE-CAP-34; the truth sweep amends CAP-1..3, CAP-6, CAP-9, CAP-17, CAP-18, CAP-21..23, CAP-31, CAP-32)
- Epic 34: The src/platform import guard reads code, not text (spec-pyforge-scribe SCRIBE-CAP-31; relay of spec-pyforge-steward:STEWRD-CAP-175)
- Epic 35: The stale guard fires on every store, and refresh, the DSN and the CLI's errors follow the contract (spec-pyforge-scribe SCRIBE-CAP-26, SCRIBE-CAP-33, SCRIBE-CAP-9, SCRIBE-CAP-3, SCRIBE-CAP-4)
- Epic 36: Scribe's exit codes are held to their declared domain (spec-pyforge-steward:STEWRD-CAP-184)
- Epic 38: The compiled skill describes the hub write path (spec-pyforge-scribe SCRIBE-CAP-1, SCRIBE-CAP-32)
- Epic 39: The sample's remaining scribe findings are fixed (no capability text moves)
- Epic 40: The Sentinel text comes home (spec-pyforge-scribe SCRIBE-CAP-37; SCRIBE-CAP-27 realized)
- Epic 41: The deferral burn-down closes what is done and fixes what is small
- Epic 42: The rulings and the lessons reach every harness (spec-pyforge-scribe SCRIBE-CAP-27 amended; CAP-1 realized)
- Epic 43: Every harness reads the whole contract, its card and its skills (spec-pyforge-scribe SCRIBE-CAP-27 and SCRIBE-CAP-29 amended; CAP-1 and CAP-36 realized)
- Epic 44: The instruction surface, team memory, recall and the estate catalog follow the estate to BMAD v7 (spec-pyforge-scribe SCRIBE-CAP-38; SCRIBE-CAP-2, SCRIBE-CAP-10, SCRIBE-CAP-12, SCRIBE-CAP-13, SCRIBE-CAP-16, SCRIBE-CAP-20, SCRIBE-CAP-27, SCRIBE-CAP-28, SCRIBE-CAP-32 and SCRIBE-CAP-35 amended; CAP-1, CAP-4 and CAP-36 realized)
- Epic 45: Scribe's converted history passes v7's rules (spec-pyforge-steward:STEWRD-CAP-200)
- Epic 46: Every rule an agent learns reaches every harness (SCRIBE-CAP-39 to SCRIBE-CAP-43)
- Epic 47: Every harness finds current BMAD v7 knowledge (SCRIBE-CAP-44)
- Epic 48: Every harness finds current conda-forge facts (SCRIBE-CAP-45)
- Epic 49: `AGENTS.md` names the result file, and says `loop` is parked (SCRIBE-REQ-29)
- Epic 53: `AGENTS.md` reaches Claude Code in every folder (SCRIBE-REQ-33, SCRIBE-REQ-34)
- Epic 69: Prove the thin path (pyforge-knowledge-packs Keep; KNWPCK-CAP-1, KNWPCK-CAP-2, KNWPCK-CAP-4, KNWPCK-CAP-5)
- Epic 56: Install the product and prepare a repository (pyforge-knowledge-packs E01; KNWPCK-CAP-1)
- Epic 57: Hold every pack to one standard (pyforge-knowledge-packs E02; KNWPCK-CAP-2)
- Epic 58: Lay a new pack from one command (pyforge-knowledge-packs E03; KNWPCK-CAP-3)
- Epic 59: Say where the repository holds each version (pyforge-knowledge-packs E04; KNWPCK-CAP-4)
- Epic 60: Fail when the repository has moved past a pack (pyforge-knowledge-packs E05; KNWPCK-CAP-5)
- Epic 61: Refresh a pack by one procedure (pyforge-knowledge-packs E06; KNWPCK-CAP-6)
- Epic 62: Teach a harness to use the product (pyforge-knowledge-packs E07; KNWPCK-CAP-7)
- Epic 63: Publish the catalog, each card and each snapshot as pages (pyforge-knowledge-packs E08; KNWPCK-CAP-8)
- Epic 64: Say which tools have no pack (pyforge-knowledge-packs E09; KNWPCK-CAP-9)
- Epic 66: Name each upstream release no pack has read (pyforge-knowledge-packs E11; KNWPCK-CAP-11)
- Epic 68: Take a pack from another repository (pyforge-knowledge-packs E13; KNWPCK-CAP-13)
- Epic 51: One check keeps every knowledge pack current (SCRIBE-CAP-47)
- Epic 54: A new knowledge pack is one command (SCRIBE-CAP-49)
- Epic 71: Living pages name the result file (SCRIBE-CAP-51)
- Epic 72: The instructions name the CI merge gate (SCRIBE-CAP-52)
- Epic 73: Scribe's stores serve parallel worktrees (SCRIBE-CAP-53)

### Low-risk epics

- Epic 7: Scribe keeps the docs with three utility skills
- Epic 14: Named docs extras, never the docs tree
- Epic 19: The session contract reaches every harness
- Epic 33: Scribe's suite is an oracle a second root can run (spec-pyforge-scribe SCRIBE-CAP-28, SCRIBE-CAP-31; relay of spec-pyforge-steward:STEWRD-CAP-175)
- Epic 37: Every session loads the hubs, not every record (spec-pyforge-scribe SCRIBE-CAP-36, SCRIBE-CAP-1)
- Epic 70: Release Keep passes its gates and is published (pyforge-knowledge-packs Keep; KNWPCK-CAP-1)
- Epic 65: Show that a pack helps, or that it does not (pyforge-knowledge-packs E10; KNWPCK-CAP-10)
- Epic 50: A knowledge base is a pack every harness loads (SCRIBE-CAP-46)
- Epic 52: The packs answer recall and are published (SCRIBE-CAP-48)
- Epic 55: A pack is shown to help, or not (SCRIBE-CAP-50)

## Test Inventory

| Relative path | Level | Linked stories |
|---------------|-------|----------------|
| `src/shared/packages/pyforge-scribe/tests/meta/test_cutover_wording.py` | meta | 32.1, 44.5, 44.11 |
| `src/shared/packages/pyforge-scribe/tests/meta/test_documented_hub_read.py` | meta | none observed |
| `src/shared/packages/pyforge-scribe/tests/meta/test_exit_codes_match_the_exit_declaration.py` | meta | 36.1 |
| `src/shared/packages/pyforge-scribe/tests/meta/test_first_portal_slice.py` | meta | 33.1, 34.1 |
| `src/shared/packages/pyforge-scribe/tests/meta/test_guild_env_membership.py` | meta | 33.1, 44.11 |
| `src/shared/packages/pyforge-scribe/tests/meta/test_harness_projection.py` | meta | 43.2, 43.3, 44.7, 46.4 |
| `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py` | meta | 33.1, 41.2, 42.3, 42.4, 43.1, 43.2, 43.4, 44.5, 44.6, 44.7, 44.11, 45.3, 46.4, 72.1, 72.3 |
| `src/shared/packages/pyforge-scribe/tests/meta/test_live_tree_split.py` | meta | 33.1, 35.1, 44.4 |
| `src/shared/packages/pyforge-scribe/tests/meta/test_no_harness_skill_path.py` | meta | 44.11 |
| `src/shared/packages/pyforge-scribe/tests/meta/test_no_store_path_literals.py` | meta | 44.1, 45.3 |
| `src/shared/packages/pyforge-scribe/tests/meta/test_package_metadata_matches_estate.py` | meta | 33.2 |
| `src/shared/packages/pyforge-scribe/tests/meta/test_promotion_lag_is_advisory.py` | meta | none observed |
| `src/shared/packages/pyforge-scribe/tests/meta/test_public_contract.py` | meta | 31.1, 44.4, 52.1 |
| `src/shared/packages/pyforge-scribe/tests/meta/test_secret_scan_reads_the_declared_table.py` | meta | none observed |
| `src/shared/packages/pyforge-scribe/tests/meta/test_sentinel_intake.py` | meta | 40.1, 44.11 |
| `src/shared/packages/pyforge-scribe/tests/meta/test_skf_skill_ownership.py` | meta | 33.1, 44.11 |
| `src/shared/packages/pyforge-scribe/tests/meta/test_skill_follows_the_v7_store.py` | meta | 44.11, 45.3 |
| `src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py` | meta | 32.3, 44.4, 44.11, 45.3 |
| `src/shared/packages/pyforge-scribe/tests/meta/test_station_persona.py` | meta | 33.1, 44.11 |
| `src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_currency.py` | meta | 46.3 |
| `src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_home.py` | meta | none observed |
| `src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py` | meta | 32.2, 37.2, 44.11, 45.3 |
| `src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_matches_the_ci_merge_gate.py` | meta | none observed |
| `src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py` | meta | 44.8, 44.9, 46.3 |
| `src/shared/packages/pyforge-scribe/tests/unit/test_bmad_estate_flag.py` | unit | none observed |
| `src/shared/packages/pyforge-scribe/tests/unit/test_capture.py` | unit | 33.2, 37.3 |
| `src/shared/packages/pyforge-scribe/tests/unit/test_catalog_bmad_estate.py` | unit | 41.2, 44.3, 45.3 |
| `src/shared/packages/pyforge-scribe/tests/unit/test_cli.py` | unit | 33.1, 35.1, 37.3, 37.4, 41.2 |
| `src/shared/packages/pyforge-scribe/tests/unit/test_compile.py` | unit | 33.1, 33.2, 35.1, 37.3, 41.2, 44.1, 44.12, 45.4 |
| `src/shared/packages/pyforge-scribe/tests/unit/test_extras_cocoindex_flow.py` | unit | 33.1, 35.1 |
| `src/shared/packages/pyforge-scribe/tests/unit/test_extras_graphify.py` | unit | 33.1 |
| `src/shared/packages/pyforge-scribe/tests/unit/test_extras_move_list.py` | unit | 44.11 |
| `src/shared/packages/pyforge-scribe/tests/unit/test_graph_store.py` | unit | none observed |
| `src/shared/packages/pyforge-scribe/tests/unit/test_graph_store_operations.py` | unit | 33.1 |
| `src/shared/packages/pyforge-scribe/tests/unit/test_graph_store_pg.py` | unit | 33.1, 35.1 |
| `src/shared/packages/pyforge-scribe/tests/unit/test_graph_store_plane.py` | unit | 35.1 |
| `src/shared/packages/pyforge-scribe/tests/unit/test_graph_store_plane_inmemory.py` | unit | none observed |
| `src/shared/packages/pyforge-scribe/tests/unit/test_graph_store_plugins.py` | unit | 37.3 |
| `src/shared/packages/pyforge-scribe/tests/unit/test_hub_listings.py` | unit | none observed |
| `src/shared/packages/pyforge-scribe/tests/unit/test_instruction_parity_flag.py` | unit | 72.1 |
| `src/shared/packages/pyforge-scribe/tests/unit/test_navigation_owner.py` | unit | 33.1 |
| `src/shared/packages/pyforge-scribe/tests/unit/test_promote.py` | unit | 37.3 |
| `src/shared/packages/pyforge-scribe/tests/unit/test_promotion_lag.py` | unit | none observed |
| `src/shared/packages/pyforge-scribe/tests/unit/test_recall.py` | unit | 33.2, 35.1, 37.3, 44.2, 45.3 |
| `src/shared/packages/pyforge-scribe/tests/unit/test_recall_semantic.py` | unit | 33.1, 35.1 |
| `src/shared/packages/pyforge-scribe/tests/unit/test_retrofit_flags.py` | unit | none observed |
| `src/shared/packages/pyforge-scribe/tests/unit/test_secret_scan.py` | unit | none observed |
| `src/shared/packages/pyforge-scribe/tests/unit/test_supersession.py` | unit | 37.3 |
| `src/shared/packages/pyforge-scribe/tests/unit/test_team_memory_flag.py` | unit | none observed |
| `src/shared/packages/pyforge-scribe/tests/unit/test_transcripts.py` | unit | 37.3 |

## Story Coverage Matrix

| Story | Title | Linked test files |
|-------|-------|-------------------|
| 1.1 | Package scaffold + direct capture into team memory | none observed |
| 1.2 | `CLAUDE.md` wiring — team memory loads automatically | none observed |
| 1.3 | Promotion workflow — proposal-then-confirm, team-voice rewrite | none observed |
| 1.4 | Pointer-stub write-back + idempotent re-invocation | none observed |
| 1.5 | Seed promotion — the end-to-end proof | none observed |
| 2.1 | `GraphStore` port + flat-file v1 adapter | none observed |
| 2.2 | Nightly compile from named tool surfaces | none observed |
| 2.3 | Fact supersession in the compiled graph | none observed |
| 2.4 | `scribe recall` — grounded, cited answers | none observed |
| 3.1 | The scanner surfaces what sessions said but memory missed | none observed |
| 3.2 | Transcripts join the compile sources | none observed |
| 3.3 | The nightly compile gets a schedule and a cost ceiling | none observed |
| 4.1 | Register GraphStore as CAP-18 plugins | none observed |
| 5.1 | SKF skill ownership and BMAD persona for scribe | none observed |
| 5.2 | First portal slice — one recall query | none observed |
| 6.1 | The graphify ingest extra and its move-list verbs | none observed |
| 6.2 | The cocoindex incremental ingest extra | none observed |
| 6.3 | The graph-node staleness flag | none observed |
| 7.1 | Three docs skills are scribe-wielded | none observed |
| 8.1 | The nightly compile gets a trigger the estate owns, and a freshness signal th... | none observed |
| 8.2 | The nightly compile keeps the graphify code surface | none observed |
| 8.3 | Herald fact ledgers join the compile | none observed |
| 8.4 | The compile keeps knowledge layers honest | none observed |
| 8.5 | Default recall omits the code surface | none observed |
| 8.6 | Session path names scribe recall | none observed |
| 9.1 | Scoped recall admits the project's own fact ledger | none observed |
| 10.1 | In-flight story specs join the compile | none observed |
| 11.1 | Recall withholds sources committed after compile | none observed |
| 12.1 | Portal and Marshal inherit default recall | none observed |
| 13.1 | Planning pointers join the compile | none observed |
| 14.1 | Named docs join the compile | none observed |
| 15.1 | Graphify target list joins the compile | none observed |
| 16.1 | Recall modes join the CLI | none observed |
| 17.1 | Marshal codegraph owns symbol navigation | none observed |
| 18.1 | Retrieve and sessions pass mode planning | none observed |
| 19.1 | One AGENTS.md, reached natively or by a one-line pointer from every harness | none observed |
| 19.2 | scribe capture and recall run from the session default environment | none observed |
| 19.3 | The instruction surface is version-aware — Claude Code's built-in agents-md mod | none observed |
| 19.4 | Every doc that teaches capture or recall names the session env, and a guard h... | none observed |
| 19.5 | Guild scribe recall loads with atlas installed thin | none observed |
| 20.1 | The parity meta-test reds a TODO inside the managed block | none observed |
| 21.1 | `AGENTS.md` opens with what this repository is | none observed |
| 21.2 | `AGENTS.md` says what runs `governance-currency` | none observed |
| 22.1 | `scribe-pg-up` succeeds from a long-path worktree | none observed |
| 22.2 | `scribe-pg-down` stops only this checkout's cluster | none observed |
| 23.1 | The SKF managed block lives in `AGENTS.md` only | none observed |
| 23.2 | The instruction-surface guards prove every clause they claim | none observed |
| 24.1 | The BMAD estate catalog is generated, not written | none observed |
| 24.2 | The catalog cannot drift silently | none observed |
| 24.3 | Every harness is pointed at the catalog once | none observed |
| 24.4 | Every harness is pointed at the BMAD v7 research once | none observed |
| 24.5 | The BMAD v7 snapshot takes its first dated addendum | none observed |
| 25.1 | The estate catalog skips skill directories git ignores | none observed |
| 25.2 | The estate catalog writes and checks byte-stably | none observed |
| 26.1 | Recall breaks ties by recency, and scribe's other open deferrals close | none observed |
| 27.1 | The instruction surface carries the requirement-arrow rule | none observed |
| 28.1 | Scribe's sixteen archived Dreams leave the live tree | none observed |
| 29.1 | every session reads one derived picture of the BMAD estate sits behind a kill... | none observed |
| 29.2 | 29.2: the retrofit kill switch retires on its cleanup date | none observed |
| 30.1 | Scribe's absorbed Spec folders move to the archive home | none observed |
| 31.1 | Scribe's public contract is written down, and a meta-test holds it | `src/shared/packages/pyforge-scribe/tests/meta/test_public_contract.py` |
| 31.2 | The scribe Spec says what the code does | none observed |
| 31.3 | The scribe planning chain follows the Spec | none observed |
| 31.4 | Scribe's part of the cutover-readiness change closes at the integration head | none observed |
| 32.1 | AGENTS.md states the writer lock and the seed as the operator ruled them | `src/shared/packages/pyforge-scribe/tests/meta/test_cutover_wording.py` |
| 32.2 | A test holds the team-memory index | `src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py` |
| 32.3 | A Spec that is behind its memlog reds scribe's live-tree suite | `src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py` |
| 33.1 | The suite splits on live_tree and postgres, and no test skips the branch it n... | `src/shared/packages/pyforge-scribe/tests/meta/test_first_portal_slice.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_guild_env_membership.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_live_tree_split.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_skf_skill_ownership.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_station_persona.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_cli.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_compile.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_extras_cocoindex_flow.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_extras_graphify.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_graph_store_operations.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_graph_store_pg.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_navigation_owner.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_recall_semantic.py` |
| 33.2 | The package's metadata and docs agree with the estate | `src/shared/packages/pyforge-scribe/tests/meta/test_package_metadata_matches_estate.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_capture.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_compile.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_recall.py` |
| 34.1 | The src/platform import guard reads code, not text | `src/shared/packages/pyforge-scribe/tests/meta/test_first_portal_slice.py` |
| 35.1 | The stale guard fires on every store, and refresh, the DSN and the CLI's erro... | `src/shared/packages/pyforge-scribe/tests/meta/test_live_tree_split.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_cli.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_compile.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_extras_cocoindex_flow.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_graph_store_pg.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_graph_store_plane.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_recall.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_recall_semantic.py` |
| 36.1 | Scribe's exit codes are held to their declared domain | `src/shared/packages/pyforge-scribe/tests/meta/test_exit_codes_match_the_exit_declaration.py` |
| 37.1 | Team memory moves into hubs, and what a check or a doc already holds is archived | none observed |
| 37.2 | The index test holds the two-tier shape | `src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py` |
| 37.3 | `scribe capture` files each record's line under a hub | `src/shared/packages/pyforge-scribe/tests/unit/test_capture.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_cli.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_compile.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_graph_store_plugins.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_promote.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_recall.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_supersession.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_transcripts.py` |
| 37.4 | `scribe capture --description` states the rule in the hub line | `src/shared/packages/pyforge-scribe/tests/unit/test_cli.py` |
| 38.1 | The scribe station skill is rebuilt with skf-update-skill | none observed |
| 39.1 | Scribe's epics cite the steward AD they mean, and its skill test and descript... | none observed |
| 40.1 | The Sentinel text lands in the intake archive | `src/shared/packages/pyforge-scribe/tests/meta/test_sentinel_intake.py` |
| 40.2 | AGENTS.md follows herald's retired Design verbs | none observed |
| 41.1 | the ledger closes the rows the burn-down found done | none observed |
| 41.2 | the burn-down's quick fixes | `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_catalog_bmad_estate.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_cli.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_compile.py` |
| 42.1 | the burn-down rules and the operator's rulings reach team memory | none observed |
| 42.2 | the audit's minors and reopened rows are written into their stations' ledgers | none observed |
| 42.3 | AGENTS.md opens with its non-negotiable rules | `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py` |
| 42.4 | the legacy instruction files and the export debris retire | `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py` |
| 43.1 | the AGENTS.md root is cut under a 16 KiB cap | `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py` |
| 43.2 | a compact invariants card is re-injected after compaction | `src/shared/packages/pyforge-scribe/tests/meta/test_harness_projection.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py` |
| 43.3 | the curated skills reach every harness through one generator | `src/shared/packages/pyforge-scribe/tests/meta/test_harness_projection.py` |
| 43.4 | the parity meta-test checks each harness's caps and skills and hooks | `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py` |
| 43.5 | the remaining personal rules are promoted and the stale ones deleted | none observed |
| 44.1 | the compile reads the planning store as the ticket tree | `src/shared/packages/pyforge-scribe/tests/meta/test_no_store_path_literals.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_compile.py` |
| 44.2 | a scoped planning recall admits the station's initiative | `src/shared/packages/pyforge-scribe/tests/unit/test_recall.py` |
| 44.3 | the estate catalog reads the skills lock, the module records and the one real... | `src/shared/packages/pyforge-scribe/tests/unit/test_catalog_bmad_estate.py` |
| 44.4 | the memlog and contract tests follow the store and the ruled rule | `src/shared/packages/pyforge-scribe/tests/meta/test_live_tree_split.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_public_contract.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py` |
| 44.5 | the root contract, CLAUDE.md and the invariants card state the ticket-tree chain | `src/shared/packages/pyforge-scribe/tests/meta/test_cutover_wording.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py` |
| 44.6 | the on-trigger and notes pages and the harness rule files follow the root | `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py` |
| 44.7 | the curated skill links retire, and the parity guard reads the one real skill... | `src/shared/packages/pyforge-scribe/tests/meta/test_harness_projection.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py` |
| 44.8 | a meta-test holds team memory to the retired-name rule | `src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py` |
| 44.9 | the team-memory rules that name a retired artifact are re-pointed or archived | `src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py` |
| 44.10 | the BMAD v7 snapshot and its pointers say v7 is installed, and the two 6.x fi... | none observed |
| 44.11 | the scribe skill and persona are rebuilt on the v7 store | `src/shared/packages/pyforge-scribe/tests/meta/test_cutover_wording.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_guild_env_membership.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_no_harness_skill_path.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_sentinel_intake.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_skf_skill_ownership.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_skill_follows_the_v7_store.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_station_persona.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_extras_move_list.py` |
| 44.12 | the compile joins plans through core's ticket rows, keeps every entry title i... | `src/shared/packages/pyforge-scribe/tests/unit/test_compile.py` |
| 44.13 | the spec-not-behind-memlog test passes with full history | none observed |
| 45.1 | the requirement lines of scribe's initiative pass spec lint | none observed |
| 45.2 | scribe's converted plans and entries pass the ticket trace | none observed |
| 45.3 | scribe's open deferral rows from the move's Epic are triaged | `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_no_store_path_literals.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_skill_follows_the_v7_store.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_catalog_bmad_estate.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_recall.py` |
| 45.4 | scribe recall reads each initiative's capabilities companion | `src/shared/packages/pyforge-scribe/tests/unit/test_compile.py` |
| 46.1 | the private-only rules reach their topic hubs with their enforcement tier, an... | none observed |
| 46.2 | the promotion works from any worktree, refuses receipts and secrets, and repo... | none observed |
| 46.3 | a check holds every team-memory record to the tree, the retired names and an ... | `src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_currency.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py` |
| 46.4 | the team-memory index reaches every harness's always-on surface | `src/shared/packages/pyforge-scribe/tests/meta/test_harness_projection.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py` |
| 46.5 | team memory moves to a neutral home | none observed |
| 47.1 | every harness finds current BMAD v7 knowledge | none observed |
| 47.2 | the knowledge pack reads BMAD v7.3.0 | none observed |
| 47.3 | live BMAD surfaces read only 7.3.0 | none observed |
| 48.1 | every harness finds current conda-forge facts | none observed |
| 48.2 | the snapshot's versions are held against the estate's pins | none observed |
| 49.1 | `AGENTS.md` names the result file beside the plan, and says `loop` is parked | none observed |
| 50.1 | one pack proves the form: Kedro's three snapshots are a skill | none observed |
| 50.2 | the other four packs, and `.claude/docs/` is empty | none observed |
| 51.1 | the registry and the check hold every pack to the tree | none observed |
| 51.2 | the runbook, one set of marks, and the pages the check found behind | none observed |
| 52.1 | recall answers from the packs | `src/shared/packages/pyforge-scribe/tests/meta/test_public_contract.py` |
| 52.2 | the docs site publishes the catalog, each card and each snapshot | none observed |
| 52.3 | the catalog says which tools have no pack | none observed |
| 53.1 | Claude Code reads a nested `AGENTS.md` | none observed |
| 53.2 | the skill block of `AGENTS.md` names the neutral folder | none observed |
| 53.3 | what under `.claude/data/` is more than Claude's, and what a move costs | none observed |
| 54.1 | one command lays a new knowledge pack | none observed |
| 54.2 | the standard says how knowledge packs grow | none observed |
| 55.1 | a proof run asks a pack's questions with and without the pack | none observed |
| 56.1 | The config is the registry, and it refuses what it cannot read | none observed |
| 56.2 | `init` writes the config and nothing else, and refuses a second time | none observed |
| 56.3 | A harness's link folder is proposed from a dated table, and a link is made or... | none observed |
| 56.4 | The release workflow builds and publishes from the folder | none observed |
| 57.1 | `page` prints a shipped page, and the page on how to move ships | none observed |
| 57.2 | A card is refused for what the specification refuses and for what a pack may ... | none observed |
| 57.3 | Records, pins, snapshots, pack.toml and marks are judged | none observed |
| 57.4 | Questions are judged against the text under their headings | none observed |
| 57.5 | Limits of growth, drafts and the contract number | none observed |
| 58.1 | `new` lays a draft from the packaged template | none observed |
| 58.2 | `new` refuses before it writes, and takes what the person gives | none observed |
| 58.3 | `init` with a tool lays that tool's pack by the same code | none observed |
| 59.1 | A pin speaks for the places it names | none observed |
| 59.2 | The Python manifest and lock readers of the first release | none observed |
| 60.1 | `check` runs the standard and the currency join over the repository | none observed |
| 60.2 | A moved pin says which, where and what to do | none observed |
| 60.3 | A pin that cannot be judged says why | none observed |
| 60.4 | A known gap is a person's, and leaves when it closes | none observed |
| 60.5 | No way to green without judging | none observed |
| 60.6 | The check runs on a pull request and its findings feed a program | none observed |
| 61.1 | The refresh page ships in the package | none observed |
| 61.2 | `refresh` prints what moved and writes nothing | none observed |
| 61.3 | A person refreshes a pack with the page alone | none observed |
| 62.1 | The product's skill ships in the package and `skill` lays it | none observed |
| 62.2 | An old laid skill is named | none observed |
| 62.3 | A pack is seen on Claude Code, Cursor and Antigravity | none observed |
| 63.1 | The catalog and the card pages are written the same twice | none observed |
| 63.2 | Snapshot pages, and a repository may leave them out | none observed |
| 64.1 | Declared names are read from manifests or from a list file | none observed |
| 64.2 | The catalog lists each tool with its pack or none | none observed |
| 64.3 | Release Show passes its gates and is published | none observed |
| 64.4 | Release Show is rehearsed by hand on a copy of this repository | none observed |
| 65.1 | Recorded transcripts are graded into one row | none observed |
| 65.2 | `prove` asks each question in both copies and writes a row | none observed |
| 65.3 | The Claude Code adapter | none observed |
| 65.4 | One real proof run writes a row | none observed |
| 66.1 | The watch reads public release lists on a person's ask | none observed |
| 67.1 | The harness table grows levels and evidence | none observed |
| 67.2 | Release Prove passes its gates and is published | none observed |
| 67.3 | Release Prove is rehearsed by hand on a scratch repository | none observed |
| 68.1 | `adopt` adds a block whose pins a person maps | none observed |
| 68.2 | A pack travels from a pixi repository to a uv one | none observed |
| 68.3 | Release Share passes its gates and is published | none observed |
| 68.4 | Release Share is rehearsed by hand between two scratch repositories | none observed |
| 69.1 | The product's folder builds by itself and its tests run from the installed pa... | none observed |
| 69.2 | One model of a finding, one way to an exit code, in text and in JSON | none observed |
| 69.3 | Thin path: the lock readers give the right sightings on real locks | none observed |
| 69.4 | Thin path: key readers read the estate's five sources that are no package lock | none observed |
| 69.5 | Thin path: the join gives the estate's answer on its five pins | none observed |
| 70.1 | Release Keep's gates run on the folder | none observed |
| 70.2 | The wheel is rehearsed by hand on a copy of this repository | none observed |
| 70.3 | Release Keep is published | none observed |
| 70.4 | A new person can start from the folder's README | none observed |
| 71.1 | living pages name the result file | none observed |
| 72.1 | the instructions describe the CI merge gate | `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_instruction_parity_flag.py` |
| 72.2 | team memory matches the CI merge gate | none observed |
| 72.3 | the instructions name the gate switches | `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py` |
| 73.1 | memory hub listings are derived from the records | none observed |

## Quality Gates

| Gate | Target | Enforcement |
|------|--------|-------------|
| Unit coverage | ≥80% | Story 19.3 CI gate |
| Integration coverage | ≥70% | Story 19.3 CI gate |
| Forbidden placeholder token | zero occurrences | this generator (hard fail) |
| Idempotent regen | byte-identical on unchanged tree | FR-132 |
| Story-id coverage drift | every ticket of the initiative in matrix | `--check` (CAP-5 / Story 19.4) |

## Regeneration

```bash
python scripts/bmad_tea_playwright.py --project pyforge-scribe
python scripts/bmad_tea_playwright.py --all
python scripts/bmad_tea_playwright.py --project pyforge-scribe --check
python scripts/bmad_tea_playwright.py --all --check
```
