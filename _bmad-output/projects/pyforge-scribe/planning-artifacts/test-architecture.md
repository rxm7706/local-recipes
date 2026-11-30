---
title: "Test Architecture — pyforge-scribe"
type: test-architecture
generator: bmad_tea_playwright.py
generator_version: 2.1.0
status: generated
station: scribe
source_fingerprint: 80202a63bf562dbb
story_count: 88
test_file_count: 33
coverage_target_unit: ">=80%"
coverage_target_integration: ">=70%"
---

# Test Architecture — PyForge Scribe

This document is **machine-generated** by `bmad_tea_playwright.py` (v2.1.0). Do not hand-edit; re-run the generator after epics or tests change.

## Executive Summary

- **Station:** `pyforge-scribe`
- **Stories parsed:** 88
- **Epics parsed:** 43
- **Test files inventoried:** 33 under `src/shared/packages/pyforge-scribe/tests/`
- **Frameworks:** pytest (unit/integration/meta) + Playwright where present
- **Coverage targets:** unit ≥80%, integration ≥70% (gated by Story 19.3)
- **Source fingerprint:** `80202a63bf562dbb`

## Risk Assessment

### High-risk epics

- none observed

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
- Epic 20: The managed instruction block carries no aspiration (spec-pyforge-scribe CAP-30)
- Epic 21: The instruction surface names the estate first (spec-python-foundry-cutover fnd:CAP-15)
- Epic 22: The local Postgres cluster starts from any checkout (spec-pyforge-scribe CAP-31)
- Epic 23: The instruction surface loads once (spec-pyforge-scribe CAP-27)
- Epic 24: Every session reads one derived picture of the BMAD estate (spec-pyforge-scribe CAP-32)
- Epic 25: The estate catalog reads only in-tree skills (spec-pyforge-scribe CAP-32)
- Epic 26: Phase 4+5 of the deferral burn-down: scribe's open medium and low deferrals
- Epic 27: The instruction surface carries the requirement-arrow rule (spec-pyforge-scribe CAP-27, CAP-29; spec-one-chain-per-station CAP-5 amended)
- Epic 29: Every pre-rule scribe runtime capability sits behind a kill switch (1 flags, one per CAP; the Guild flag rule's retrofit capability, Q6)
- Epic 28: The archived scribe Dreams live in one archive home (spec-one-chain-per-station:CAP-11)
- Epic 30: The absorbed scribe Spec folders live in one archive home (spec-one-chain-per-station:CAP-11)
- Epic 31: The scribe Spec and its public contract say what the code does (spec-pyforge-scribe CAP-4, CAP-33, CAP-34; the truth sweep amends CAP-1..3, CAP-6, CAP-9, CAP-17, CAP-18, CAP-21..23, CAP-31, CAP-32)
- Epic 32: The instruction surface, team memory and the seed state the ruled cutover (spec-pyforge-scribe CAP-1, CAP-27, CAP-35)
- Epic 34: The src/platform import guard reads code, not text (spec-pyforge-scribe CAP-31; relay of spec-pyforge-steward:CAP-175)
- Epic 35: The stale guard fires on every store, and refresh, the DSN and the CLI's errors follow the contract (spec-pyforge-scribe CAP-26, CAP-33, CAP-9, CAP-3, CAP-4)
- Epic 36: Scribe's exit codes are held to their declared domain (spec-pyforge-steward:CAP-184)
- Epic 38: The compiled skill describes the hub write path (spec-pyforge-scribe CAP-1, CAP-32)
- Epic 39: The sample's remaining scribe findings are fixed (no capability text moves)
- Epic 40: The Sentinel text comes home (spec-pyforge-scribe CAP-37; CAP-27 realized)
- Epic 41: The deferral burn-down closes what is done and fixes what is small
- Epic 42: The rulings and the lessons reach every harness (spec-pyforge-scribe CAP-27 amended; CAP-1 realized)
- Epic 43: Every harness reads the whole contract, its card and its skills (spec-pyforge-scribe CAP-27 and CAP-29 amended; CAP-1 and CAP-36 realized)

### Low-risk epics

- Epic 7: Scribe keeps the docs with three utility skills
- Epic 14: Named docs extras, never the docs tree
- Epic 19: The session contract reaches every harness
- Epic 33: Scribe's suite is an oracle a second root can run (spec-pyforge-scribe CAP-28, CAP-31; relay of spec-pyforge-steward:CAP-175)
- Epic 37: Every session loads the hubs, not every record (spec-pyforge-scribe CAP-36, CAP-1)

## Test Inventory

| Relative path | Level | Linked stories |
|---------------|-------|----------------|
| `src/shared/packages/pyforge-scribe/tests/meta/test_cutover_wording.py` | meta | none observed |
| `src/shared/packages/pyforge-scribe/tests/meta/test_exit_codes_match_the_exit_declaration.py` | meta | none observed |
| `src/shared/packages/pyforge-scribe/tests/meta/test_first_portal_slice.py` | meta | none observed |
| `src/shared/packages/pyforge-scribe/tests/meta/test_guild_env_membership.py` | meta | none observed |
| `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py` | meta | none observed |
| `src/shared/packages/pyforge-scribe/tests/meta/test_live_tree_split.py` | meta | none observed |
| `src/shared/packages/pyforge-scribe/tests/meta/test_package_metadata_matches_estate.py` | meta | none observed |
| `src/shared/packages/pyforge-scribe/tests/meta/test_public_contract.py` | meta | none observed |
| `src/shared/packages/pyforge-scribe/tests/meta/test_sentinel_intake.py` | meta | none observed |
| `src/shared/packages/pyforge-scribe/tests/meta/test_skf_skill_ownership.py` | meta | none observed |
| `src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py` | meta | none observed |
| `src/shared/packages/pyforge-scribe/tests/meta/test_station_persona.py` | meta | none observed |
| `src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py` | meta | none observed |
| `src/shared/packages/pyforge-scribe/tests/unit/test_capture.py` | unit | none observed |
| `src/shared/packages/pyforge-scribe/tests/unit/test_catalog_bmad_estate.py` | unit | none observed |
| `src/shared/packages/pyforge-scribe/tests/unit/test_cli.py` | unit | none observed |
| `src/shared/packages/pyforge-scribe/tests/unit/test_compile.py` | unit | none observed |
| `src/shared/packages/pyforge-scribe/tests/unit/test_extras_cocoindex_flow.py` | unit | none observed |
| `src/shared/packages/pyforge-scribe/tests/unit/test_extras_graphify.py` | unit | none observed |
| `src/shared/packages/pyforge-scribe/tests/unit/test_extras_move_list.py` | unit | none observed |
| `src/shared/packages/pyforge-scribe/tests/unit/test_graph_store.py` | unit | none observed |
| `src/shared/packages/pyforge-scribe/tests/unit/test_graph_store_operations.py` | unit | none observed |
| `src/shared/packages/pyforge-scribe/tests/unit/test_graph_store_pg.py` | unit | none observed |
| `src/shared/packages/pyforge-scribe/tests/unit/test_graph_store_plane.py` | unit | none observed |
| `src/shared/packages/pyforge-scribe/tests/unit/test_graph_store_plane_inmemory.py` | unit | none observed |
| `src/shared/packages/pyforge-scribe/tests/unit/test_graph_store_plugins.py` | unit | none observed |
| `src/shared/packages/pyforge-scribe/tests/unit/test_navigation_owner.py` | unit | none observed |
| `src/shared/packages/pyforge-scribe/tests/unit/test_promote.py` | unit | none observed |
| `src/shared/packages/pyforge-scribe/tests/unit/test_recall.py` | unit | none observed |
| `src/shared/packages/pyforge-scribe/tests/unit/test_recall_semantic.py` | unit | none observed |
| `src/shared/packages/pyforge-scribe/tests/unit/test_retrofit_flags.py` | unit | none observed |
| `src/shared/packages/pyforge-scribe/tests/unit/test_supersession.py` | unit | none observed |
| `src/shared/packages/pyforge-scribe/tests/unit/test_transcripts.py` | unit | none observed |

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
| 25.1 | The estate catalog skips skill directories git ignores | none observed |
| 25.2 | The estate catalog writes and checks byte-stably | none observed |
| 26.1 | Recall breaks ties by recency, and scribe's other open deferrals close | none observed |
| 27.1 | The instruction surface carries the requirement-arrow rule | none observed |
| 28.1 | Scribe's sixteen archived Dreams leave the live tree | none observed |
| 29.1 | every session reads one derived picture of the BMAD estate sits behind a kill... | none observed |
| 29.2 | the retrofit kill switch retires on its cleanup date | none observed |
| 30.1 | Scribe's absorbed Spec folders move to the archive home | none observed |
| 31.1 | Scribe's public contract is written down, and a meta-test holds it | none observed |
| 31.2 | The scribe Spec says what the code does | none observed |
| 31.3 | The scribe planning chain follows the Spec | none observed |
| 31.4 | Scribe's part of the cutover-readiness change closes at the integration head | none observed |
| 32.1 | AGENTS.md states the writer lock and the seed as the operator ruled them | none observed |
| 32.2 | A test holds the team-memory index | none observed |
| 32.3 | A Spec that is behind its memlog reds scribe's live-tree suite | none observed |
| 33.1 | The suite splits on live_tree and postgres, and no test skips the branch it n... | none observed |
| 33.2 | The package's metadata and docs agree with the estate | none observed |
| 34.1 | The src/platform import guard reads code, not text | none observed |
| 35.1 | The stale guard fires on every store, and refresh, the DSN and the CLI's erro... | none observed |
| 36.1 | Scribe's exit codes are held to their declared domain | none observed |
| 37.1 | Team memory moves into hubs, and what a check or a doc already holds is archived | none observed |
| 37.2 | The index test holds the two-tier shape | none observed |
| 37.3 | `scribe capture` files each record's line under a hub | none observed |
| 37.4 | `scribe capture --description` states the rule in the hub line | none observed |
| 38.1 | The scribe station skill is rebuilt with skf-update-skill | none observed |
| 39.1 | Scribe's epics cite the steward AD they mean, and its skill test and descript... | none observed |
| 40.1 | The Sentinel text lands in the intake archive | none observed |
| 40.2 | AGENTS.md follows herald's retired Design verbs | none observed |
| 41.1 | the ledger closes the rows the burn-down found done | none observed |
| 41.2 | the burn-down's quick fixes | none observed |
| 42.1 | the burn-down rules and the operator's rulings reach team memory | none observed |
| 42.2 | the audit's minors and reopened rows are written into their stations' ledgers | none observed |
| 42.3 | AGENTS.md opens with its non-negotiable rules | none observed |
| 42.4 | the legacy instruction files and the export debris retire | none observed |
| 43.1 | the AGENTS.md root is cut to about 10 KiB under a 16 KiB cap | none observed |
| 43.2 | a compact invariants card is re-injected after compaction | none observed |
| 43.3 | the curated skills reach every harness through one generator | none observed |
| 43.4 | the parity meta-test checks each harness's caps and skills and hooks | none observed |
| 43.5 | the remaining personal rules are promoted and the stale ones deleted | none observed |

## Quality Gates

| Gate | Target | Enforcement |
|------|--------|-------------|
| Unit coverage | ≥80% | Story 19.3 CI gate |
| Integration coverage | ≥70% | Story 19.3 CI gate |
| Forbidden placeholder token | zero occurrences | this generator (hard fail) |
| Idempotent regen | byte-identical on unchanged tree | FR-132 |
| Story-id coverage drift | every epic story id in matrix | `--check` (CAP-5 / Story 19.4) |

## Regeneration

```bash
python _bmad/scripts/bmad_tea_playwright.py --project pyforge-scribe
python _bmad/scripts/bmad_tea_playwright.py --all
python _bmad/scripts/bmad_tea_playwright.py --project pyforge-scribe --check
python _bmad/scripts/bmad_tea_playwright.py --all --check
```
