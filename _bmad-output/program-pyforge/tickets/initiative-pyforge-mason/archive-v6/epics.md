---
stepsCompleted:
  - step-01-validate-prerequisites
  - step-02-design-epics
  - step-03-create-stories
  - step-04-final-validation
inputDocuments:
  - "_bmad-output/projects/pyforge-mason/planning-artifacts/prds/prd-pyforge-mason-2026-07-25/prd.md"
  - "_bmad-output/projects/pyforge-mason/planning-artifacts/architecture/architecture-pyforge-mason-2026-07-25/ARCHITECTURE-SPINE.md"
  - "_bmad-output/projects/pyforge-mason/planning-artifacts/briefs/brief-pyforge-mason-2026-07-25/brief.md"
  - "_bmad-output/projects/pyforge-mason/planning-artifacts/briefs/brief-pyforge-mason-2026-07-25/addendum.md"
  - "_bmad-output/projects/pyforge-mason/planning-artifacts/research/domain-packaging-automation-tooling-research-2026-07-25.md"
  - "_bmad-output/projects/pyforge-mason/planning-artifacts/research/technical-mason-cli-seam-research-2026-07-25.md"
project_name: pyforge-mason
epicCount: 52  # 2026-12-07 (mason's converted history passes v7's rules): Epic 52 appended (two Stories, each minted blocked); re-measured as the count of `## Epic` headings, 52, equal to the 52 epic keys in the ledger after this change's sync. The field had read 39 since 2026-11-10 while Epics 40 to 51 were minted. Earlier: # 2026-11-10 (cutover readiness mint): Epics 37, 38 and 39 appended (spec-pyforge-mason CAP-36 and CAP-37 minted; CAP-5 and CAP-7 amended; Stories 37.1 to 39.2); 39 epic keys in the ledger after this change's sync (measured). Earlier: # 2026-10-27 (absorbed Spec folders to the archive home): Epic 36 appended (a chore under spec-one-chain-per-station:CAP-11; Story 36.1); 36 epic keys in the ledger after this commit's sync (measured). Earlier: # 2026-10-26 (one archive home): Epic 35 appended (a chore under spec-one-chain-per-station:CAP-11; Story 35.1); 35 epic keys in the ledger after this commit's sync (measured). Earlier: # 2026-10-26: Epic 34 minted (a fix under spec-pyforge-mason CAP-24; Story 34.1); measured after this commit's sync. Earlier: # 2026-10-26: Epic 33 minted (a chore under spec-one-chain-per-station CAP-5 as amended and CAP-3; Story 33.1, Story 33.2); measured after this commit's sync. Earlier: # 2026-10-25: Epic 32 minted (a chore under spec-one-chain-per-station CAP-5 and CAP-3; Story 32.1); 32 epic keys in the ledger after this commit's sync (measured), restating a count last bumped at 14. Earlier 2026-09-06: Epic 14 added (spec-bmad-suite-lifecycle mason relay); Epic 13 (2026-09-03) had not bumped this from 12.
storyCount: 155  # 2026-12-07 (mason's converted history passes v7's rules): +2 for Stories 52.1 and 52.2 (chores, minted blocked; no flag); re-measured as the count of `### Story` headings, 155, equal to the 155 story keys in the ledger after this change's sync. The field had read 138 since 2026-11-10 while fifteen Stories were minted. Earlier: # 2026-11-10 (cutover readiness mint): +9 for Stories 37.1 to 37.4, 38.1 to 38.3, 39.1 and 39.2; 138 story headings and keys after this change's sync (measured: the 2026-11-04/05 Stories 25.19 to 25.23 had not moved this from 124). Earlier: # 2026-11-01 (EGM fleet audit, marshal Story 113.7): +4 for Stories 4.5, 19.6, 25.17 and 25.18 (fixes, no CAP, no flag); 124 story keys in the ledger after this commit's sync (measured). Earlier: # 2026-10-27 (absorbed Spec folders to the archive home): +1 for Story 36.1 (chore, no CAP, no flag); 120 story keys in the ledger after this commit's sync (measured). Earlier: # 2026-10-26 (one archive home): +1 for Story 35.1 (chore, no CAP, no flag); 119 story keys in the ledger after this commit's sync (measured). Earlier: # 2026-10-26: +1 for Story 34.1 (fix under CAP-24, no new CAP, no flag); measured after this commit's sync. Earlier: # 2026-10-26: +2 for Story 33.1, Story 33.2 (chore, no CAP, no flag); measured after this commit's sync. Earlier: # 2026-10-25: +1 for Story 32.1; 115 story keys in the ledger after this commit's sync (measured), restating a count last set at 59. Earlier 2026-09-06: 58 + Story 14.1 (dated snapshot; the ledger enumerates).
frCount: 64   # restated 2026-11-11 (Story 37.2): the PRD's FR-1..FR-64 (its frCount); was 50, the revision-2 count.
status: complete
revision: 2
revisionNote: "r2 tracks PRD revision 2 (adversarial-review fixes). Added S-1.10 (config+logging), S-3.9 (ship verb + TestPyPI rehearsal), S-5.6 removed in favour of folding FR-47 into S-5.5; corrected S-3.6, S-5.1, S-5.2, S-2.2 for the D-10/D-12/FR-44/FR-45 resolutions."
updated: "2026-12-07"   # AMENDED 2026-12-07 (mason's converted history passes v7's rules; operator rulings (am), (an), (au) and (bf) of 2026-12-07): Epic 52 / Stories 52.1 and 52.2 minted blocked, with no story spec (chores realizing spec-pyforge-steward:CAP-200; no capability of spec-pyforge-mason is minted or amended); keys 52-1 and 52-2 (blocked), epic-52 (backlog) and epic-52-retrospective (optional) through a feed copied from this branch's own ledger and sprint-ledger-sync, never the shared Tier-3 feed; epicCount and storyCount re-measured. Prior 2026-11-29: AMENDED 2026-11-29 (the deferral burn-down): Epic 50 / Stories 50.1 (chore) and 50.2 (fix) minted in-progress; no capability text moves. Prior 2026-11-25: AMENDED 2026-11-25 (Epic 42 / Story 42.1 minted, a failed wrapped tool makes mason exit 1). Prior "2026-11-18"  # AMENDED 2026-11-18 (operator rulings of 2026-11-18): Epic 40 / Stories 40.1-40.1 minted (no CAP minted). Prior "2026-11-11"   # REVIEWED 2026-11-11 (mason Story 37.2, the cutover readiness review in feed order): arch -> epics edge for the spine's § Currency reconciliation — 2026-11-11 (Story 37.2): frCount restated to 64, epicCount 39 and storyCount 138 re-measured against the headings and the ledger, currency_review and a dated validation note; no heading, story or status moved. Prior "2026-11-10"   # AMENDED 2026-11-10 (cutover readiness mint, operator rulings 2026-11-10): Epics 37 to 39 and Stories 37.1 to 39.2 minted; keys through the Tier-3 feed and sprint-ledger-sync, five stories at backlog and Stories 37.1, 37.3, 37.4 (forward dependency, operator confirmation to unblock) and 39.2 at blocked (minted so); no other epic or story moved. Prior "2026-11-05"   # RE-STAMPED 2026-11-05 (EGM audit, marshal Story 113.18): chain-currency cascade (arch -> epics); no CAP, FR or AD is minted. Prior "2026-11-01"   # AMENDED 2026-11-01 (EGM fleet audit, marshal Story 113.7): Stories 4.5, 19.6, 25.17 and 25.18 minted (fixes, no CAP, no flag; 25.17 and 25.18 record flag-exempt: recipe-build; in-PR: 4.5 under CAP-4, 19.6 under CAP-29; backlog: 25.17 and 25.18 under CAP-35, parked by operator ruling); append-only notes on Stories 19.4; keys through the Tier-3 feed and sprint-ledger-sync, which reopens epic-4, epic-19 and epic-25 to in-progress (doctor Story 41.5); no other epic or story moved. RE-STAMPED 2026-11-01 (EGM fleet audit, marshal Story 113.7): arch->epics cascade for the spine's § Currency reconciliation — 2026-11-01 (no AD moves); Stories 4.5 and 19.6 since landed done (epic-4 and epic-19 done again), 25.17 and 25.18 at backlog (epic-25 in-progress); no epic or story added, moved or closed by this stamp. See § Currency reconciliation — 2026-11-01. Prior "2026-10-31"   # RE-STAMPED 2026-10-31: arch->epics cascade for the spine's re-stamp of the same date (the CFE v8.102.2 retro of the nebari-infrastructure-core recipe refresh; no mason story); no epic or story moved. Prior "2026-10-27"   # AMENDED 2026-10-27 (absorbed Spec folders to the archive home): Epic 36 / Story 36.1 minted in-progress under spec-one-chain-per-station:CAP-11 (chore; no CAP, no FR, no flag): the station's 11 absorbed Spec folders move to archive/<original path>; keys 36-1, epic-36 (in-progress) and epic-36-retrospective (optional) through the Tier-3 feed and sprint-ledger-sync. Prior "2026-10-26"   # AMENDED 2026-10-26 (one archive home): Epic 35 / Story 35.1 minted done under spec-one-chain-per-station:CAP-11 (chore; no CAP, no FR, no flag): the station's 12 archived satellite Dreams left docs/dreams/ for archive/docs/dreams/, their bodies verbatim in the station Dream; keys 35-1, epic-35 (done) and epic-35-retrospective (optional) through the Tier-3 feed and sprint-ledger-sync. Prior "2026-10-26"   # AMENDED 2026-10-26 (the atlas reads the bot's split graph repos): Epic 34 / Story 34.1 minted done under spec-pyforge-mason CAP-24 (a fix; no new CAP, no FR moves, no flag); keys 34-1, epic-34 (done) and epic-34-retrospective (optional) added; no other epic or story moved. Prior "2026-10-26"   # AMENDED 2026-10-26 (every requirement derives from a capability): Epic 33 / Story 33.1 (in-progress), Story 33.2 (backlog) minted under spec-one-chain-per-station CAP-5 as amended and CAP-3 (no CAP, no flag); keys 33-1, 33-2, epic-33 (in-progress) and epic-33-retrospective (optional) added; no other epic or story moved. Prior "2026-10-25"   # AMENDED 2026-10-25 (latest): Story 32.1 and Epic 32 promoted to done in the five-station FR-arrow chain PR after its independent review (Status lines, story spec and ledger keys through the Tier-3 feed and sprint-ledger-sync); no other epic or story moved. Earlier 2026-10-25: RE-STAMPED 2026-10-25 (the PRD's section 4.7 arrows were mapped by section, not traced): Epic 32 / Story 32.1 added (a chore under spec-one-chain-per-station CAP-5 and CAP-3, no CAP, no flag; operator ruling "Do rows 1-5 in one PR"): three mason PRD FR arrows are re-pointed at the Spec capabilities that realize them; keys 32-1 (backlog), epic-32 (backlog) and epic-32-retrospective (optional) added; epicCount and storyCount restated from the ledger; arch->epics cascade for the spine's re-stamp of the same date; no other epic or story moved. Prior "2026-10-22"   # RE-STAMPED 2026-10-22: Story 26.2 minted done under done Epic 26 (a fix under spec-pyforge-mason CAP-34; no new CAP, no FR moves, no flag): CFE's tests never fetch conda-smithy's remote lint data (hints.toml and the conda-forge.yml bot schema). Prior "2026-10-10"   # RE-STAMPED 2026-10-10: Story 25.16 minted under Epic 25 (a fix under spec-pyforge-mason CAP-35 / FR-57, CAP-20, CAP-23; no new CAP, no FR moves, no flag) and Story 25.15 re-scoped, on two operator rulings of 2026-10-09 on 25.15's open questions ("Retire recipes/dbt-core"; "Fix in a story"). 25.15 retires six directories (the five lfx* copies, and recipes/dbt-core into recipes/dbt) and restores recipes/dbt's feedstock patch file; its title changes, its ledger key stands. 25.16 re-mirrors recipes/dbt-bigquery, recipes/dbt-postgres and recipes/dbt-redshift from their own feedstocks. Story 25.5 re-points its dbt-core row to recipes/dbt, drops dbt-bigquery (11 recipes) and gains Deps S-25.15; Story 25.7's AC 12 is corrected to langflow-feedstock's patch_deps.py; Story 25.13's boundary line names the new dbt owners. Prior "2026-10-09"   # RE-STAMPED 2026-10-09 (night, latest): Story 25.15 minted under Epic 25 (a fix under spec-pyforge-mason CAP-35 / FR-57, CAP-20, CAP-23; no new CAP, no FR moves, no flag) on two operator rulings: Wave F's 18 outputs stay inside their feedstocks' mirrors ("Yes, inside the mirrors"), and the duplicate recipe directories retire in a fix story ("Retire in a fix story"). 25.15 retires the five lfx* copies into recipes/langflow; recipes/dbt is kept, verified at mint as the recipes/<feedstock>/ mirror of conda-forge/dbt-feedstock. Story 25.7's batch drops recipes/lfx (10 recipes); Story 25.14 gains Deps S-25.15. Prior "2026-10-09"   # RE-STAMPED 2026-10-09 (night, later): Stories 25.13-25.14 minted under Epic 25 (Wave F, operator ruling "create them" on Track B Q2; spec-pyforge-mason CAP-35 / FR-57, CAP-20, CAP-23; no new CAP, no FR moves): 25.13 mirrors dbt-snowflake and zxing-cpp-python, 25.14 keeps the 18 dbgpt-*/langflow-* outputs in recipes/db-gpt and recipes/langflow; Story 25.9 gains a dated note and AC 13 (zxing-cpp-feedstock repurposed to the C++ library). Prior "2026-10-09"   # RE-STAMPED 2026-10-09 (night): Story 25.2 re-scoped to Wave A, Wave 0 and its four Track B pilots (operator ruling "Land 25.2 now, split rest"); Stories 25.4-25.12 minted under Epic 25 (25.4 a fix for the 14 Wave 0 leftovers; 25.5-25.12 eight Track B batches of 11-12 named recipes; spec-pyforge-mason CAP-35 / FR-57, CAP-20, CAP-23; no new CAP, no FR moves). Prior "2026-10-09"   # RE-STAMPED 2026-10-09: Epic 28 / Story 28.1 minted (fix under spec-pyforge-mason CAP-16, no new CAP, no FR moves, no flag): the CFE-rebuild guard reads a SHA field whatever type YAML gives it. Prior "2026-10-09"   # RE-STAMPED 2026-10-09: Story 25.3 minted (feature under spec-pyforge-mason CAP-35 / FR-57, CAP-20, CAP-23; no new CAP, no FR moves) and given a --repair mode; Story 25.2 Deps S-25.3 and a Wave 0 that repairs Story 25.1's landing; § Currency reconciliation — 2026-10-09 (later) appended. Prior "2026-10-09"   # RE-STAMPED 2026-10-09: Stories 22.3 and 22.4 minted blocked (fixes under spec-pyforge-mason CAP-32, FR-54), split from Story 22.1 by two operator rulings; § Currency reconciliation — 2026-10-09 appended. Prior 2026-10-03   # RE-STAMPED 2026-10-03 (Phase 4+5): Epic 27 / Stories 27.1-27.2 minted from the operator's Phase 4+5 ruling (fix, no CAP; 61 open medium/low deferrals). Prior 2026-10-02   # RE-STAMPED 2026-10-02: Epic 26 / Story 26.1 minted (a fix under spec-pyforge-mason CAP-34, FR-56). Prior 2026-09-29 (evening)   # RE-STAMPED 2026-09-29 (evening): Epic 25 / Stories 25.1-25.2 minted (spec-pyforge-mason CAP-35, FR-57); § Currency reconciliation — 2026-09-29 (evening). Prior 2026-09-29 (later)   # RE-STAMPED 2026-09-29 (later): Epic 24 / Story 24.1 minted (spec-pyforge-mason CAP-34, FR-56); § Currency reconciliation — 2026-09-29 (later). Prior 2026-09-29   # RE-STAMPED 2026-09-29: Epic 23 / Stories 23.1-23.3 minted (spec-pyforge-mason CAP-33, FR-55); § Currency reconciliation — 2026-09-29. Prior 2026-09-28 (night, later)   # RE-STAMPED 2026-09-28 (night, later): Epic 22 / Stories 22.1-22.2 minted (spec-pyforge-mason CAP-32, FR-54); § Currency reconciliation — 2026-09-28 (night, later) appended. Prior 2026-09-28 (night): Epic 21 / Stories 21.1-21.5 minted (spec-pyforge-mason CAP-31, FR-53); § Currency reconciliation — 2026-09-28 (night) appended. Prior 2026-09-28 (later): Epic 20 / Story 20.1 minted (spec-pyforge-mason CAP-30, FR-52); § Currency reconciliation — 2026-09-28 (later) appended. Prior 2026-09-28: Epic 19 / Stories 19.1-19.5 minted (spec-pyforge-mason CAP-29, FR-51); § Currency reconciliation — 2026-09-28 appended. Prior 2026-09-27 (night): Epic 18 / Story 18.1 minted (spec-pyforge-mason CAP-28). Prior 2026-09-20   # RE-STAMPED 2026-09-20: fleet consistency pass (story-spec status ↔ ledger, reconstructed run results, epic roll-ups); § Currency reconciliation — 2026-09-20 (fleet consistency pass) appended. Prior 2026-09-20   # chain-currency cascade 2026-09-20 (engine version ranges become floors by operator ruling; pixi.toml run-dependency caps removed; surface reconcile for the pyforge-foundry-full union solve); no requirement/AD/story delta. Prior 2026-09-17
currency_review: "Reviewed 2026-11-11 (mason Story 37.2, arch->epics edge after the spine's review the same day) — validation note appended at end of file (§ Validation note — 2026-11-11 (Story 37.2)): 138 Story headings and 39 Epic headings, equal to the ledger's 138 story keys and 39 epic keys; Epics 37 to 39 trace to the PRD as reviewed (FR-58 to FR-64) and to the spine's AD-13, AD-16, AD-27 and AD-28; frCount restated to 64. Headings and stories are the 2026-11-10 mint's; none restructured. Reviewed 2026-09-14 (chain-currency sweep cascade, arch->epics edge) — validation note appended at end of file (§ Validation note — 2026-09-14): ledger re-measured with the real parser at 70/70 stories done across 17/17 epics; Epic 16's two realization-gate stories confirmed landed against live evidence (the pyforge-mason-recipe-build-smoke pixi task is wired into pyforge-station-tests.yml:228); the PRD's new FR-14 as-built divergence is recorded as owing a Dream/Spec, NOT minted as a story here. No epic or story restructured. Reviewed 2026-09-06 (Epic 14 added: spec-bmad-suite-lifecycle mason relay — bmad-eval-quality __win variant, Story 14.1; CFE Rule 1 + Rule 2 apply). Reviewed 2026-08-26 — validated against the ARCHITECTURE-SPINE as truth-upped the same day and the as-built code: all 50 stories across 11 epics are done in the tracked ledger (station complete per fleet ledger 2026-08-21). Counts corrected 6/42 -> 11/50 (Epics 6-11 had grown past the r2 snapshot). No story headings or statuses changed; see the appended Validation note. Prior review 2026-08-02 (AD binding check)."
# The single canonical story source for this station: every `### Story` heading
# here maps 1:1 to a sprint-status-ledger.yaml story key. Exactly one per station (marshal:AD-72).
epics_role: canonical
---

# pyforge-mason — Epic Breakdown

## Overview

Decomposition of Mason's PRD (50 FRs / 16 NFRs / 13 D-records) and architecture spine (18 ADs,
ports-and-adapters with a knowledge-free core) into **5 epics and 38 stories**.

**dist** `pyforge-mason` · **module** `pyforge.mason` · **CLI** `mason`

Effort scale: XS (≤4 hr), S (½–1 day), M (1–3 days), L (3–5 days). Story IDs use `S-<epic>.<seq>`.

**Critical-path story: S-2.2 (the seam guard).** It lands the FR-42/FR-43 meta-tests immediately
after the CFE adapter is born, so recipe knowledge cannot leak inward during the four epics that
follow. Deferring it to the end would repeat the `pyforge-atlas` outcome, where intent alone failed
to prevent a second implementation.

## Requirements Inventory

### Functional Requirements covered

All 50 FRs (FR-1 through FR-50). No deferrals.

### Non-Functional Requirements covered

All 16 NFRs (NFR-1 through NFR-16). NFR enforcement is distributed: NFR-1/NFR-16 in S-2.1,
NFR-2 in S-2.3 and S-3.4, NFR-3/NFR-4 in S-1.4, NFR-7/NFR-10 in S-3.1, NFR-8 in S-3.7,
NFR-9 in S-3.3, NFR-11 in S-1.1, NFR-13 in S-1.9, NFR-14 in S-1.3, NFR-15 in S-1.2,
NFR-2 also in S-1.10 (logging).
NFR-5/NFR-6/NFR-12 are cross-cutting constraints verified in S-5.1 and S-5.3.

### Architecture Decisions covered

All 18 ADs flow into specific stories (AD-25/AD-26 rows added 2026-08-10, correct-course):

| AD | Owning story/stories |
|---|---|
| AD-1 knowledge-free core | S-2.2 |
| AD-2 dependency direction | S-1.2, S-2.2 |
| AD-3 sole CFE caller | S-2.1, S-2.2 |
| AD-4 subprocess/typed/timed | S-2.1 |
| AD-5 pure resolution | S-1.5, S-1.6 |
| AD-6 capability tiers | S-1.7, S-3.6, S-5.1 |
| AD-7 one error taxonomy | S-1.3 |
| AD-8 core returns data | S-1.4 |
| AD-9 ShipReceipt shape | S-2.9, S-3.7 |
| AD-10 idempotence by interrogation | S-3.7 |
| AD-11 one owner per operation | S-3.6 |
| AD-12 engine protocol | S-3.1, S-4.1 |
| AD-13 no config file | S-1.2, S-1.10 |
| AD-14 credential blindness | S-2.3, S-3.4 |
| AD-15 CFE surface read-only | S-5.2 |
| AD-16 fake CFE root | S-1.9 |
| AD-25 | S-1.10 (delivered — `run_streamed`; FR-49) |
| AD-26 | S-3.9 (`pypi-test` rehearsal gate; FR-50) |

### FR Coverage Map

| FR | Epic | Story | Capability |
|---|---|---|---|
| FR-1 | 2 | S-2.1 | Single delegation point |
| FR-2 | 1 | S-1.5 | CFE root resolution chain |
| FR-3 | 1 | S-1.6 | Interpreter selection |
| FR-4 | 2 | S-2.1 | Typed invocation result |
| FR-5 | 1 | S-1.7 | Degradation |
| FR-6 | 2 | S-2.3 | Credential isolation |
| FR-7 | 2 | S-2.4 | `mason recipe new` |
| FR-8 | 2 | S-2.5 | `mason recipe validate` |
| FR-9 | 2 | S-2.6 | `mason recipe build` |
| FR-10 | 2 | S-2.7 | `mason recipe diagnose` |
| FR-11 | 2 | S-2.8 | `mason recipe optimize` |
| FR-12 | 2 | S-2.8 | `mason recipe scan` |
| FR-13 | 2 | S-2.9 | `mason recipe submit` |
| FR-14 | 2 | S-2.10 | `mason recipe update` |
| FR-15 | 3 | S-3.2 | `mason package build` |
| FR-16 | 3 | S-3.3, S-3.9 | Ship verb + target vocabulary |
| FR-17 | 3 | S-3.7 | Asymmetric ship reporting |
| FR-18 | 3 | S-3.7 | Partial-failure semantics |
| FR-19 | 3 | S-3.3 | Dry-run by default |
| FR-20 | 3 | S-3.4 | Credential handling |
| FR-21 | 3 | S-3.2 | `--target` project shapes |
| FR-22 | 3 | S-3.2 | Version consistency check |
| FR-23 | 3 | S-3.6 | Recipe sourcing for conda-forge |
| FR-24 | 3 | S-3.8 | Self-hosting |
| FR-25 | 4 | S-4.3 | `mason environment lock` |
| FR-26 | 4 | S-4.2 | Manifest discovery |
| FR-27 | 4 | S-4.3 | Platform targeting |
| FR-28 | 4 | S-4.4 | Lock verification |
| FR-29 | 4 | S-4.1 | Engine reporting |
| FR-30 | 1 | S-1.2 | Noun-verb structure |
| FR-31 | 1 | S-1.4 | Dual output format |
| FR-32 | 1 | S-1.3 | Exit-code contract |
| FR-33 | 1 | S-1.3 | Structured errors |
| FR-34 | 1 | S-1.8 | `mason doctor` |
| FR-35 | 1 | S-1.2 | Global flags |
| FR-36 | 1 | S-1.1 | Workspace member layout |
| FR-37 | 1 | S-1.1 | Dual-artifact build |
| FR-38 | 1 | S-1.1 | Console entry point |
| FR-39 | 1 | S-1.1 | Root workspace wiring |
| FR-40 | 3 | S-3.1 | Engine provisioning |
| FR-41 | 1 | S-1.1 | Lean dependency set |
| FR-42 | 2 | S-2.2 | No recipe knowledge |
| FR-43 | 2 | S-2.2 | Adapter is sole caller |
| FR-44 | 5 | S-5.1 | Non-CFE verbs independent |
| FR-45 | 5 | S-5.2 | No CFE surface modification |
| FR-46 | 5 | S-5.3 | Delegation fidelity |
| FR-47 | 5 | S-5.5 | Closing Rule-2 retrospective |
| FR-48 | 1 | S-1.10 | Configuration surface |
| FR-49 | 1 | S-1.10 | Logging and child-output streaming |
| FR-50 | 3 | S-3.9 | Rehearsal before irreversible publish |

## Epic List

### Epic 1: Install, run, and diagnose Mason
A user can install `mason` as both a conda package and a wheel, run it, get consistent errors and
machine-readable output, and ask it to diagnose its own environment — including telling them
truthfully what it cannot do.
**FRs covered:** FR-2, FR-3, FR-5, FR-30 – FR-39, FR-41, FR-48, FR-49
**Standalone:** delivers a real, installable, self-diagnosing tool with no dependency on later epics.

### Epic 2: Author, build, and submit recipes
A user can carry a package through the whole conda-forge recipe lifecycle — generate, validate,
build, diagnose, optimize, scan, submit, update — through Mason's verbs, with every piece of recipe
judgement supplied by the conda-forge-expert machinery and none of it living in Mason.
**FRs covered:** FR-1, FR-4, FR-6, FR-7, FR-8, FR-9, FR-10, FR-11, FR-12, FR-13, FR-14, FR-42, FR-43
**Standalone:** complete lifecycle on top of Epic 1's shell. Consolidated into one epic because every
story touches the same two core files (`cfe.py`, `recipe.py`).

### Epic 3: Ship a library to both ecosystems
A user can build a library's artifacts and ship them to PyPI, a conda channel, and conda-forge in
one command — with a receipt that tells the truth about which targets are done and which are merely
queued.
**FRs covered:** FR-15 – FR-24, FR-40, FR-50
**Standalone:** the product's differentiator. Uses Epic 2's submission path for the conda-forge
target but delivers `pypi` and `channel:` value without it.

### Epic 4: Bind environments into lockfiles
A user can resolve a project's mixed conda and pip dependencies into a single lockfile, and check in
CI whether that lockfile has gone stale.
**FRs covered:** FR-25, FR-26, FR-27, FR-28, FR-29
**Standalone:** requires only Epic 1's shell and Epic 3's engine protocol.

### Epic 5: Prove the seam holds
The product's central guarantee — that Mason wraps the conda-forge-expert capability and never forks
it — is verified by tests rather than asserted by documentation, and the effort closes with the
mandatory retrospective that keeps the wrapped skill improving.
**FRs covered:** FR-44, FR-45, FR-46, FR-47
**Standalone:** verification and closeout. The two most critical guards (FR-42, FR-43) deliberately
ship early in Epic 2; this epic covers the guards that need the full product to exist.

### Epic 6: The CFE rebuild — pilot slice, parallel-run, and the re-scope gate
The CFE surface's sanctioned rebuild (operator directive 2026-08-10), decomposed only through its
re-scope gate: slice map + campaign state, the divergence-and-endgame guard, the recipe-generation
pilot built and parallel-validated, and the recorded go/adjust/stop decision.
**FRs covered:** none of FR-1..FR-50 — decomposes `spec-conda-forge-expert-rebuild`'s own contract.
**Standalone:** gated on nothing in Epics 1-5; its endgame gates the rebuild Dream's `realized`.

---

## Epic 1: Install, run, and diagnose Mason

**Goal:** A user can install `mason`, run it, and trust its output and its self-report.

**FRs covered:** FR-2, FR-3, FR-5, FR-30 – FR-39, FR-41, FR-48, FR-49
**NFRs:** NFR-3, NFR-4, NFR-11, NFR-13, NFR-14, NFR-15
**ADs:** AD-2, AD-5, AD-7, AD-8, AD-13, AD-16

### Story 1.1: Workspace member scaffold and dual-artifact build

As a **maintainer of this repository**,
I want **`pyforge-mason` to build as both a conda package and a wheel from one manifest**,
So that **Mason is distributable the same way its sibling packages already are**.

**Acceptance Criteria:**

**Given** the repository root at `src/shared/packages/`
**When** the member package is created
**Then** `src/shared/packages/pyforge-mason/pyproject.toml` exists with `hatchling.build`,
`name = "pyforge-mason"`, `requires-python = ">=3.12"`, and
`[tool.hatch.build.targets.wheel] packages = ["src/pyforge"]`
**And** `[project.scripts]` declares `mason = "pyforge.mason.cli:main"`
**And** `src/pyforge/mason/` exists as a PEP-420 namespace package with **no** `src/pyforge/__init__.py`

**Given** the member package
**When** its `pixi.toml` is authored
**Then** it contains a `[package]` table and `[package.build.backend]` naming `pixi-build-python` `0.*`
**And** it contains **no** `[workspace]` table

**Given** the root `pixi.toml`
**When** workspace wiring is added
**Then** `[feature.pyforge-mason.dependencies]` declares `pyforge-mason = { path = "src/shared/packages/pyforge-mason" }`
**And** a `pyforge-mason` environment exists with `no-default-feature = true`
**And** tasks `pyforge-mason-build-conda`, `pyforge-mason-build-dist`, and `pyforge-mason-build`
(depending on both) are defined

**Given** the build tasks
**When** `pyforge-mason-build` runs
**Then** a `.conda` file appears in `dist-conda/` and a wheel plus sdist appear in `dist/`
**And** `mason --version` reports the installed distribution version

**Given** NFR-10 and FR-41
**When** wheel dependencies are declared
**Then** only libraries `pyforge.mason` actually imports are listed
**And** no CLI-framework dependency (click, typer) is present

*Effort: M. Realizes FR-36, FR-37, FR-38, FR-39, FR-41, NFR-11.*

### Story 1.2: CLI noun-verb structure and global flags

As a **user**,
I want **`mason <noun> <verb>` with consistent global flags**,
So that **the command surface is predictable and I never have to learn a per-command dialect**.

**Acceptance Criteria:**

**Given** the installed CLI
**When** I run `mason --help`
**Then** the nouns `recipe`, `package`, `environment` and the top-level `doctor` are listed

**Given** any noun
**When** I run `mason <noun>` with no verb
**Then** that noun's verbs are printed and the exit code is non-zero

**Given** any command
**When** I pass `--cfe-root`, `--cfe-python`, `--format`, `--verbose`, or `--quiet`
**Then** the flag is accepted
**And** no global flag is required for any command to run

**Given** AD-13
**When** a setting is resolved
**Then** precedence is flag → environment → default, uniformly
**And** Mason reads no `mason.toml` and no Mason-specific key from `pyproject.toml`

**Given** AD-2
**When** the CLI module is inspected
**Then** argparse is the only parsing library used
**And** a static check confirms no use-case module imports `subprocess`

*Effort: S. Realizes FR-30, FR-35, NFR-15.*

### Story 1.3: Error taxonomy and exit-code contract

As a **user scripting against Mason**,
I want **stable exit codes and typed errors**,
So that **I can branch on failure kind instead of grepping messages**.

**Acceptance Criteria:**

**Given** `errors.py`
**When** an anticipated failure occurs
**Then** a `MasonError` subclass is raised carrying a stable colon-delimited identifier
(e.g. `cfe:unresolved`, `ship:credential-missing`, `engine:absent`)
**And** the message states what failed and what to do next

**Given** `exit_codes.py`
**When** any command terminates
**Then** the exit code comes only from that module: `0` success, `1` operation failed, `2` usage
error, `3` CFE unavailable, `130` interrupt
**And** a static check confirms no other module produces an exit code

**Given** argparse's own `SystemExit`
**When** `--help` or a usage error triggers it
**Then** it surfaces as `0` or `2` respectively and never collides with a real failure code

**Given** an unanticipated exception
**When** it escapes a command
**Then** the process exits `1` with the traceback on stderr, never the interpreter default

*Effort: S. Realizes FR-32, FR-33, NFR-14; AD-7.*

### Story 1.4: Dual output format with stream discipline

As an **agent calling Mason**,
I want **exactly one JSON document on stdout and every diagnostic on stderr**,
So that **I can parse output without screen-scraping around log lines**.

**Acceptance Criteria:**

**Given** any command
**When** I pass `--format json`
**Then** stdout carries exactly one JSON document, or nothing
**And** every diagnostic, progress line, and log record goes to stderr

**Given** the JSON document
**When** it is parsed
**Then** it carries `schema_version`, `command`, `status`, `data`, and `errors`

**Given** `--format text` (the default)
**When** a command succeeds
**Then** a human-readable summary is written to stdout via the same writer the JSON branch uses

**Given** AD-8
**When** modules are inspected
**Then** only `render.py` formats output
**And** no use-case module writes to stdout

**Given** identical inputs
**When** a command runs twice
**Then** the JSON output is byte-identical apart from timestamps and declared provenance fields

*Effort: S. Realizes FR-31, NFR-3, NFR-4; AD-8.*

### Story 1.5: CFE root resolution chain

As a **user**,
I want **Mason to find the conda-forge-expert installation predictably**,
So that **it works in this repo, in another repo, and wherever I point it explicitly**.

**Acceptance Criteria:**

**Given** `resolve.py`
**When** the CFE root is resolved
**Then** the chain is: `--cfe-root` → `MASON_CFE_ROOT` → upward walk from cwd for a directory
containing `.claude/scripts/conda-forge-expert/` → not found
**And** first match wins

**Given** the resolution outcome
**When** it is returned
**Then** it records **which step matched**, so callers need not re-resolve

**Given** AD-5
**When** the resolver runs
**Then** it performs filesystem reads only — no writes, no network, no process spawn
**And** each step is unit-testable against a synthetic directory tree

**Given** an upward walk that reaches the filesystem root without a match
**When** resolution completes
**Then** a not-found outcome is returned, not an exception

*Effort: S. Realizes FR-2; AD-5.*

### Story 1.6: Interpreter selection and CFE import-floor probe

As a **user running Mason from a lean environment**,
I want **Mason to detect that its interpreter cannot run the CFE scripts**,
So that **I get a named error instead of a confusing subprocess ImportError**.

**Acceptance Criteria:**

**Given** `resolve.py`
**When** the interpreter is selected
**Then** the chain is `--cfe-python` → `MASON_CFE_PYTHON` → `sys.executable`, first match wins

**Given** a selected interpreter
**When** the CFE import floor is probed
**Then** `pyyaml`, `requests`, `packaging`, `truststore`, `ruamel.yaml`, and `conda-forge-metadata`
are each checked for importability under that interpreter
**And** the probe result is cached for the process lifetime

**Given** an interpreter missing part of the floor
**When** a CFE-dependent command runs
**Then** a typed error names the missing modules and the interpreter path
**And** no raw `ImportError` traceback from a subprocess reaches the user

*Effort: S. Realizes FR-3, D-7; AD-5.*

### Story 1.7: Degradation when CFE is unavailable

As a **user without a conda-forge-expert installation**,
I want **Mason to tell me precisely what is missing and keep working where it can**,
So that **a missing dependency costs me one feature, not the whole tool**.

**Acceptance Criteria:**

**Given** an unresolvable CFE root
**When** I run any `mason recipe` verb
**Then** the command exits `3` with a message naming all four resolution steps and how to satisfy each
**And** no Python traceback is printed

**Given** an unresolvable CFE root
**When** I run any `mason package` or `mason environment` verb
**Then** the command behaves exactly as it would with CFE present

**Given** AD-6
**When** modules are inspected
**Then** `package.py` and `environment.py` import `cfe` lazily or not at all
**And** module import of `pyforge.mason.package` succeeds with no CFE anywhere on the filesystem

*Effort: S. Realizes FR-5, D-2; AD-6.*

### Story 1.8: `mason doctor`

As a **user whose setup is not working**,
I want **one command that reports what Mason can see**,
So that **I can fix my environment without reading Mason's source**.

**Acceptance Criteria:**

**Given** `mason doctor`
**When** it runs
**Then** it reports the Mason version, the resolved CFE root **and which resolution step found it**,
the selected interpreter and whether the CFE import floor is satisfied, and each known engine's
presence and version

**Given** no CFE installation
**When** `mason doctor` runs
**Then** it exits `0`, reporting the gap rather than failing
**And** it states which verbs are unavailable as a result

**Given** `--format json`
**When** `mason doctor` runs
**Then** the report is emitted as a single JSON document conforming to the FR-31 envelope

*Effort: S. Realizes FR-34.*

### Story 1.9: Fake CFE root fixture and test harness

As a **developer of Mason**,
I want **a fixture CFE installation the test suite drives**,
So that **Mason's tests pass anywhere and never require the real machinery**.

**Acceptance Criteria:**

**Given** `tests/fixtures/fake_cfe_root/`
**When** the fixture is built
**Then** it mirrors the real layout (`.claude/scripts/conda-forge-expert/<script>.py`) with stub
scripts that emit canned stdout and configurable exit codes

**Given** the fixture
**When** a stub is asked to emit a leading progress line before its JSON body
**Then** it does so, exercising the tolerant-parsing path

**Given** the whole test suite except the FR-46 fidelity test
**When** it runs on a machine with no real CFE installation, no network, and no `recipes/` directory
**Then** every test passes

**Given** `pyproject.toml`
**When** pytest markers are declared
**Then** a `slow` marker exists, mirroring the `pyforge-warden` convention, and the default task
excludes it

*Effort: M. Realizes NFR-13; AD-16.*

### Story 1.10: Configuration surface, logging, and child-output streaming

As a **user running a multi-minute build**,
I want **to see progress as it happens and to tune behaviour without a config file**,
So that **I am not staring at a silent terminal wondering whether Mason is alive**.

**Acceptance Criteria:**

**Given** the v1 knob set
**When** each is exercised
**Then** `--cfe-root`/`MASON_CFE_ROOT`, `--cfe-python`/`MASON_CFE_PYTHON`,
`--cfe-timeout`/`MASON_CFE_TIMEOUT`, `--format`, `--verbose`, and `--quiet` all work in both forms
**And** precedence is flag → environment → default for every one

**Given** AD-13
**When** the codebase is scanned
**Then** no code path reads a Mason-specific key from any file
**And** a test asserts every knob has both a flag and an environment form

**Given** the logging subsystem
**When** any command runs at any verbosity
**Then** all log records go to stderr via stdlib `logging`
**And** no record contains an environment-variable value

**Given** a delegated operation expected to exceed a few seconds
**When** it runs
**Then** child stderr streams through to the user's stderr as produced, not buffered to completion

**Given** a streaming operation under `--format json`
**When** it completes
**Then** stdout still carries exactly one JSON document — streamed child output went to stderr
**And** a test asserts this explicitly

*Effort: M. Realizes FR-48, FR-49, NFR-2; AD-13.*

---

## Epic 2: Author, build, and submit recipes

**Goal:** The full conda-forge recipe lifecycle through Mason's verbs, with zero recipe knowledge in
Mason.

**FRs covered:** FR-1, FR-4, FR-6, FR-7 – FR-14, FR-42, FR-43
**NFRs:** NFR-1, NFR-2, NFR-5, NFR-16
**ADs:** AD-1, AD-2, AD-3, AD-4, AD-9, AD-14

### Story 2.1: The CFE port

As a **developer of Mason**,
I want **one module that owns every conda-forge-expert invocation**,
So that **the seam has a single, testable, enforceable location**.

**Acceptance Criteria:**

**Given** `cfe.py`
**When** it is authored
**Then** it declares every CFE script Mason uses in one module-level table
**And** it exposes named adapter functions; no caller ever passes a script name

**Given** an adapter call
**When** CFE is invoked
**Then** it runs as `[interpreter, script_path, *args]` via subprocess with a mandatory timeout
**And** the invocation uses a list argv, never `shell=True`

**Given** any invocation
**When** it completes
**Then** a `CfeResult` is returned carrying return code, stdout, stderr, and a parsed JSON body when
one is present
**And** a non-zero return code is data, not an exception

**Given** stdout with a leading non-JSON progress line before the JSON body
**When** the result is parsed
**Then** the JSON body is extracted successfully

**Given** a script that exceeds its timeout
**When** the timeout fires
**Then** a distinct typed timeout error is raised
**And** no orphaned child process remains

**Given** AD-4
**When** the codebase is inspected
**Then** no `import`, `importlib`, or `exec` of CFE code exists anywhere in `pyforge.mason`

*Effort: M. Realizes FR-1, FR-4, NFR-1, NFR-16; AD-3, AD-4.*

### Story 2.2: The seam guard

As a **maintainer accountable for D-1**,
I want **tests that fail the build when recipe knowledge or a stray CFE call appears in Mason**,
So that **the product's central guarantee cannot erode one helper at a time**.

**Acceptance Criteria:**

**Given** `tests/meta/test_no_recipe_knowledge.py`
**When** it scans `src/pyforge/mason/`
**Then** it fails if any module contains a conda-forge gotcha identifier, policy constant, pin table,
recipe-format field default, or selector/platform rule
**And** the deny-list of patterns is declared in one reviewable place

**Given** the deny-list
**When** it is authored
**Then** it enumerates, at minimum: the gotcha-identifier pattern (`G` + 1–3 digits, word-matched),
conda-forge policy nouns and check-code prefixes drawn from CFE's reference material, v1
recipe-format field names, and known pin/constraint string shapes
**And** each entry cites the CFE artifact it derives from

**Given** the test's own correctness
**When** it runs
**Then** it exercises positive fixtures — synthetic modules with a planted violation of **each**
deny-list category — and fails if any planted violation goes undetected
**And** a deny-list that matches nothing is therefore a failing test, not a passing one

**Given** a deny-list entry being weakened or removed
**When** the change is made
**Then** a companion test fails unless the entry carries a rationale comment

**Given** the deny-list
**When** a developer adds a matching constant to any Mason module
**Then** the test fails, naming the file, the line, and the matched pattern

**Given** `tests/meta/test_adapter_sole_caller.py`
**When** it scans `src/pyforge/mason/`
**Then** it fails if any module other than `cfe.py` references a CFE path, a CFE script filename, or
spawns a process against one — honoring AD-3's two-entry carve-out (amended 2026-08-10):
`resolve.py`'s `_CFE_MARKER` root-marker constant and `errors.py`'s guidance echo are allowlisted,
each allowlist entry carrying a rationale comment; script names and process-spawning have no
exception anywhere

**Given** both tests
**When** the default test task runs
**Then** both execute (neither is marked `slow`) and both are green

**Given** this story completes
**When** any subsequent story in Epics 2 – 5 is implemented
**Then** these guards run against it

*Effort: M. Realizes FR-42, FR-43; AD-1, AD-2, AD-3. **Critical path.***

### Story 2.3: Credential isolation

As a **user behind a corporate proxy**,
I want **Mason to never touch my credentials**,
So that **the blast radius of a credentialed HTTP layer stays inside the process that needs it**.

**Acceptance Criteria:**

**Given** the Mason codebase
**When** it is scanned
**Then** no module reads any `JFROG_*` environment variable
**And** no module makes an authenticated HTTP request on CFE's behalf

**Given** a CFE invocation
**When** the subprocess is spawned
**Then** credentials reach CFE only through the inherited process environment

**Given** any verbosity level including `--verbose`
**When** logging occurs
**Then** no environment-variable **value** is written to any stream

**Given** a test asserting credential blindness
**When** it runs with sentinel credential values set in the environment
**Then** no sentinel value appears in stdout, stderr, or any produced artifact

*Effort: S. Realizes FR-6, NFR-2; AD-14.*

### Story 2.4: `mason recipe new`

As a **user packaging an upstream library**,
I want **to generate a recipe from PyPI, GitHub, CRAN, or npm**,
So that **I start from a working draft instead of a blank file**.

**Acceptance Criteria:**

**Given** `mason recipe new --from-pypi <name>`
**When** it runs against a resolvable CFE root
**Then** the corresponding CFE generator is invoked through the adapter
**And** a v1 `recipe.yaml` is written to the user-specified path

**Given** `--from-github`, `--from-cran`, `--from-npm`
**When** each is used
**Then** the matching CFE generator is invoked

**Given** the generated recipe
**When** its content is compared to the CFE generator's direct output
**Then** Mason has applied no field defaults, no rewriting, and no normalization of its own

**Given** a generation failure reported by CFE
**When** it surfaces
**Then** it becomes a typed error with CFE's message preserved

*Effort: S. Realizes FR-7.*

### Story 2.5: `mason recipe validate`

As a **user**,
I want **to validate a recipe against conda-forge policy**,
So that **I catch problems before a build burns CI time**.

**Acceptance Criteria:**

**Given** a recipe with validation failures
**When** `mason recipe validate` runs
**Then** the exit code is non-zero

**Given** validation findings
**When** they are rendered
**Then** CFE's identifiers are preserved verbatim — never renumbered, reworded, or re-severitied

**Given** `--format json`
**When** validation runs
**Then** findings appear in the `data` field of the FR-31 envelope

*Effort: XS. Realizes FR-8.*

### Story 2.6: `mason recipe build`

As a **user**,
I want **to build a recipe on my machine**,
So that **I know it works before I ask anyone to review it**.

**Acceptance Criteria:**

**Given** `mason recipe build <path>`
**When** it runs
**Then** a native host-platform build is performed by default

**Given** a Docker / CI-parity build
**When** the user wants one
**Then** it requires an explicit flag and is never selected implicitly

**Given** a completed build
**When** the result is rendered
**Then** the output artifact location and the exit status are reported in both text and JSON forms

**Given** a build that exceeds its timeout
**When** the timeout fires
**Then** the typed timeout error from S-2.1 surfaces and no orphaned process remains

*Effort: S. Realizes FR-9.*

### Story 2.7: `mason recipe diagnose`

As a **user whose build failed**,
I want **a named cause and a proposed fix**,
So that **I do not have to read a thousand lines of build log**.

**Acceptance Criteria:**

**Given** a failed build's log
**When** `mason recipe diagnose` runs
**Then** CFE's failure analyzer is invoked through the adapter and its diagnosis is rendered

**Given** CFE returning no diagnosis
**When** the result is rendered
**Then** Mason states plainly that no diagnosis was produced
**And** Mason offers no cause, guess, or suggestion of its own

*Effort: S. Realizes FR-10.*

### Story 2.8: `mason recipe optimize` and `mason recipe scan`

As a **user preparing a recipe for review**,
I want **quality findings and a vulnerability scan**,
So that **I fix what a reviewer would flag before they see it**.

**Acceptance Criteria:**

**Given** `mason recipe optimize`
**When** it runs
**Then** CFE's check codes are preserved verbatim in the output

**Given** `mason recipe scan`
**When** it runs
**Then** CFE's scanner is invoked and its findings are rendered
**And** Mason applies no severity policy, threshold, or filtering of its own

**Given** `--format json` on either verb
**When** it runs
**Then** findings appear in the FR-31 envelope's `data` field

*Effort: S. Realizes FR-11, FR-12.*

### Story 2.9: `mason recipe submit`

> **Audit note (2026-08-10, correct-course):** CFE's `submit_pr.py` accepts an in-tree recipe
> slug only (`_path_guard` confines to `<cfe-root>/recipes/`; PRD D-10 states this for
> `--to conda-forge` and it applies here identically). S-2.4's user-specified output path
> composes with this ONLY via `CFE_RECIPES_ROOT`: the submit adapter sets it in the child
> process environment to the recipe's parent directory — no new user-facing CLI knob (AD-13's
> closed set holds), no CFE-side change (AD-15's wrap rule holds).

As a **user with a working recipe**,
I want **to open a staged-recipes pull request safely**,
So that **I can contribute without memorizing the submission dance**.

**Acceptance Criteria:**

**Given** `mason recipe submit`
**When** no confirming flag is passed
**Then** the operation is a dry run and nothing is pushed or opened

**Given** an explicit confirming flag
**When** submission proceeds
**Then** CFE's two-phase flow (prepare branch, then open PR) is preserved and each phase is
separately addressable

**Given** a successful submission
**When** the result is returned
**Then** it is a `ShipTargetResult` with `state = pending` and a `reference` carrying the PR
identifier
**And** the `ShipState` enum (`not_attempted`, `failed`, `pending`, `terminal`) is defined in
`models.py`

**Given** this story
**When** it completes
**Then** staged-recipes submission has exactly one implementation in `recipe.py`, which Epic 3 will
call rather than reimplement

**Given** a recipe generated to a user-specified path (S-2.4)
**When** `mason recipe submit --to conda-forge` runs against it
**Then** the submit adapter sets `CFE_RECIPES_ROOT` in the child environment to the recipe's
parent directory so CFE's slug-confined `submit_pr.py` resolves it — no new user-facing CLI
knob, no CFE-side change — and a test proves an out-of-tree recipe submits (AC added
2026-08-10, correct-course)

*Effort: M. Realizes FR-13; AD-9, AD-11 (owner side).*

### Story 2.10: `mason recipe update`

As a **maintainer**,
I want **to update a recipe to a newer upstream version and see the diff first**,
So that **I never apply a change I have not read**.

**Acceptance Criteria:**

**Given** `mason recipe update`
**When** it runs
**Then** the proposed change is displayed before anything is written

**Given** `--dry-run`
**When** used with any supported source type
**Then** the diff is shown and no file is modified

**Given** the user confirming
**When** the update applies
**Then** only the fields CFE's updater changed are written

*Effort: S. Realizes FR-14.*

---

## Epic 3: Ship a library to both ecosystems

**Goal:** One command builds a library and ships it to PyPI, a conda channel, and conda-forge —
reporting each target's true state.

**FRs covered:** FR-15 – FR-24, FR-40, FR-50
**NFRs:** NFR-2, NFR-7, NFR-8, NFR-9, NFR-10
**ADs:** AD-6, AD-9, AD-10, AD-11, AD-12, AD-14

### Story 3.1: Engine protocol and provisioning

As a **developer of Mason**,
I want **every external tool behind one adapter protocol**,
So that **engine absence, version drift, and invocation are handled identically everywhere**.

**Acceptance Criteria:**

**Given** `engines/__init__.py`
**When** the protocol is defined
**Then** every engine adapter implements `name`, `probe() -> version | None`, and its operation

**Given** an engine
**When** it is located
**Then** it is discovered on `PATH`
**And** nothing is downloaded at runtime

**Given** a missing engine
**When** an operation needs it
**Then** a typed error names the engine and how to provision it — never a raw `FileNotFoundError`

**Given** the member `pixi.toml`
**When** engines are declared
**Then** each is a conda run-dependency with a version **range** (not an exact pin)
**And** in-code version-range constants mirror those declarations
**And** `tests/meta/test_engine_version_range_sync.py` fails if the two diverge

*Effort: M. Realizes FR-40, NFR-7, NFR-10; AD-12.*

### Story 3.2: `mason package build`

As a **library maintainer**,
I want **to build my wheel, sdist, and conda package in one command**,
So that **I have every artifact ready before deciding where to send it**.

**Acceptance Criteria:**

**Given** `mason package build`
**When** it runs against a project
**Then** a wheel and an sdist are produced via PEP-517 (`python -m build`)
**And** a `.conda` is produced via `pixi build`
**And** every artifact path is reported

**Given** a build command
**When** it completes
**Then** nothing has been uploaded anywhere

**Given** `--target`
**When** a value is supplied
**Then** `library` is accepted (and is the default)
**And** any other value is rejected with a message naming `library` as the v1 set

**Given** built artifacts
**When** the version consistency check runs
**Then** the wheel version and the conda package version are compared
**And** a mismatch aborts before any upload, showing both values

**Given** no CFE installation anywhere
**When** `mason package build` runs
**Then** it succeeds

*Effort: M. Realizes FR-15, FR-21, FR-22; AD-6.*

### Story 3.3: Ship-target vocabulary and dry-run default

As a **user**,
I want **a small, explicit set of ship targets that default to doing nothing**,
So that **I cannot publish by accident**.

**Acceptance Criteria:**

**Given** `--ship`
**When** a value is parsed
**Then** exactly three forms are accepted: `pypi`, `conda-forge`, `channel:<name>`
**And** any other value is rejected with the valid set listed

**Given** multiple comma-separated targets
**When** they are parsed
**Then** each is honoured independently

**Given** `--ship` without a confirming flag
**When** the command runs
**Then** it plans and prints, and uploads nothing
**And** the plan names every target, every artifact, and every destination

*Effort: S. Realizes FR-16, FR-19, NFR-9.*

### Story 3.4: The `pypi` ship target

As a **library maintainer**,
I want **to publish my wheel to PyPI**,
So that **pip users get the release**.

**Acceptance Criteria:**

**Given** the `pypi` target
**When** it executes
**Then** the wheel and sdist are uploaded via the `twine` engine adapter
**And** the result is a `ShipTargetResult` with `state = terminal` and a URL reference

**Given** missing credentials
**When** a ship is requested
**Then** the failure is detected **before** any artifact is built or uploaded

**Given** credentials
**When** they are used
**Then** they are read at the point of use, never stored on a rendered or logged object
**And** no credential value appears in any receipt, log, or error message

**Given** no CFE installation anywhere
**When** `mason package --ship pypi` runs
**Then** it succeeds

*Effort: M. Realizes FR-20, NFR-2; AD-6, AD-14.*

### Story 3.5: The `channel:<name>` ship target

As an **enterprise user with a private channel**,
I want **to upload my conda package to a named channel**,
So that **my organization consumes it without conda-forge involvement**.

**Acceptance Criteria:**

**Given** `--ship channel:<name>`
**When** it executes
**Then** the `.conda` artifact is uploaded to the named channel via an engine adapter
**And** the result is a `ShipTargetResult` with `state = terminal` and a channel-path reference

**Given** a channel that rejects the upload
**When** the failure surfaces
**Then** it becomes a typed error and a `failed` target result, without affecting other targets

**Given** no CFE installation anywhere
**When** this target runs
**Then** it succeeds

*Effort: S. Realizes FR-16 (channel form); AD-6, AD-12.*

### Story 3.6: The `conda-forge` ship target

As a **library maintainer**,
I want **conda-forge shipping to reuse the same submission path as `mason recipe submit`**,
So that **there is one implementation of staged-recipes submission, not two**.

**Acceptance Criteria:**

**Given** `--ship conda-forge`
**When** it executes
**Then** it **calls** the submission function implemented in `recipe.py` (S-2.9)
**And** wraps the returned result in a `ShipTargetResult` with `state = pending`

**Given** the codebase
**When** it is inspected
**Then** `package.py` contains no staged-recipes submission logic of its own

**Given** a recipe path supplied by the user
**When** the target runs
**Then** that recipe is used

**Given** no recipe path
**When** the target runs
**Then** Mason offers to generate one via `mason recipe new` and does **not** generate silently

**Given** an unresolvable CFE root, **or** a recipe that is not at `<cfe-root>/recipes/<name>/`
**When** `ship --to pypi,conda-forge` runs
**Then** the `conda-forge` target alone fails, naming the unmet precondition
**And** the `pypi` target completes normally

**Given** D-10's boundary
**When** `mason doctor` runs
**Then** it reports whether both conda-forge-ship preconditions are met
**And** a user learns the boundary before attempting a release, not during one

*Effort: M. Realizes FR-23, D-10; AD-6, AD-11.*

### Story 3.9: The `ship` verb and TestPyPI rehearsal

As a **library maintainer about to publish irreversibly**,
I want **a real `ship` verb and a rehearsal target**,
So that **the command exists at all and my first production upload is not my first attempt**.

**Acceptance Criteria:**

**Given** FR-30's noun-verb rule and FR-15's build-uploads-nothing rule
**When** the command surface is built
**Then** `mason package ship --to <targets>` exists as the canonical shipping command

**Given** the crew charter's cadence
**When** a user runs `mason package --target library --ship pypi,conda-forge`
**Then** it works, dispatching to `mason package ship`
**And** a test asserts this is the **only** bare-noun form that runs

**Given** `ship` invoked with no artifacts present
**When** it runs
**Then** it builds first by calling FR-15's implementation, not a duplicate of it

**Given** `--to pypi-test`
**When** it runs
**Then** the upload goes to TestPyPI through the same code path as `pypi`, differing only in
repository configuration

**Given** the FR-24 self-hosting sequence
**When** it executes
**Then** `pypi-test` runs first and must pass before `pypi` runs

**Given** a dry-run plan naming the `pypi` target
**When** it is printed
**Then** it states explicitly that a PyPI upload is irreversible

*Effort: M. Realizes FR-16 (verb form), FR-50, D-12; supports SM-1.*

### Story 3.7: Asymmetric receipts, partial failure, and idempotence

As a **user shipping to several places at once**,
I want **a receipt that distinguishes done from queued and survives a retry**,
So that **I never believe a pending pull request is a completed release**.

**Acceptance Criteria:**

**Given** a multi-target ship
**When** the receipt is produced
**Then** every target carries an explicit `state` of `not_attempted`, `failed`, `pending`, or
`terminal`, plus a `reference`

**Given** a run where `pypi` succeeded and `conda-forge` opened a pull request
**When** the result is rendered in either format
**Then** it reports success **and** pending — never a uniform success
**And** `pending` is not collapsed into success in any rendering

**Given** the aggregate exit code
**When** it is computed
**Then** failure results if any target failed to *initiate*
**And** a target that initiated but is pending is not a failure

**Given** one target failing
**When** the ship continues
**Then** the remaining targets are still attempted

**Given** a retry of a partially completed ship
**When** it runs
**Then** an already-terminal target is skipped, not re-uploaded
**And** "already shipped?" is answered by interrogating the target (index or PR lookup), not by any
local state file

**Given** the Mason installation
**When** the filesystem is inspected after any command
**Then** Mason has created no state directory, receipt cache, or lock file of its own

**Given** a target that cannot be interrogated
**When** the result is produced
**Then** it is `pending` with the reason stated, never an assumption

*Effort: L. Realizes FR-17, FR-18, NFR-8; AD-9, AD-10.*

### Story 3.8: Mason ships Mason

As the **product owner**,
I want **Mason to publish its own release**,
So that **the dual-ship claim is proven rather than asserted**.

**Acceptance Criteria:**

**Given** `src/shared/packages/pyforge-mason/`
**When** `mason package --ship pypi` runs against it
**Then** `pyforge-mason` is published and the receipt shows `terminal` with a URL

**Given** the same project
**When** `mason package build` runs
**Then** the produced `.conda`, wheel, and sdist match what the repository's existing hand-run
`pyforge-mason-build` triad produces

**Given** this story
**When** it passes
**Then** SM-1, the primary success metric, is satisfied

*Effort: M. Realizes FR-24, SM-1.*

---

## Epic 4: Bind environments into lockfiles

**Goal:** One lockfile across conda and pip, and a CI check that it is current.

**FRs covered:** FR-25 – FR-29
**NFRs:** NFR-5, NFR-12
**ADs:** AD-6, AD-12

### Story 4.1: Lock engine adapter and provenance

As a **developer of Mason**,
I want **the solver behind the engine protocol with its identity reported**,
So that **Mason never implements resolution and users always know what solved their lock**.

**Acceptance Criteria:**

**Given** `engines/condalock.py`
**When** it is authored
**Then** it implements the S-3.1 engine protocol

**Given** any produced lock
**When** the result is rendered
**Then** the engine name and version appear in the output
**And** they appear in the lockfile's provenance where the format allows

**Given** the Mason codebase
**When** it is inspected
**Then** it contains no dependency-resolution logic

*Effort: S. Realizes FR-29; AD-12.*

### Story 4.2: Manifest discovery

As a **user**,
I want **Mason to find my dependency manifests**,
So that **I do not have to enumerate them by hand**.

**Acceptance Criteria:**

**Given** a project directory
**When** discovery runs
**Then** `pyproject.toml`, `environment.yml`, `requirements*.txt`, and `pixi.toml` are located

**Given** discovered manifests
**When** solving is about to begin
**Then** the list is displayed first

**Given** explicit manifest paths supplied by the user
**When** they are provided
**Then** they override discovery entirely

**Given** no manifests found
**When** discovery completes
**Then** a typed error names the directory searched and the filenames looked for

*Effort: S. Realizes FR-26.*

### Story 4.3: `mason environment lock`

As a **user with mixed conda and pip dependencies**,
I want **one lockfile covering both**,
So that **my environment is reproducible without maintaining two files**.

**Acceptance Criteria:**

**Given** `mason environment lock`
**When** it runs
**Then** solving is delegated to the engine and a lockfile is written

**Given** `--output <path>`
**When** supplied
**Then** the lockfile is written there

**Given** `--platform`
**When** supplied one or more times
**Then** the lock covers exactly those platforms

**Given** no `--platform`
**When** the command runs
**Then** the engine's default applies and is reported in the output

**Given** no CFE installation anywhere
**When** this command runs
**Then** it succeeds

*Effort: M. Realizes FR-25, FR-27; AD-6.*

### Story 4.4: `mason environment check`

As a **CI pipeline**,
I want **a non-zero exit when the lockfile is stale**,
So that **a drifted lock fails the build instead of shipping**.

**Acceptance Criteria:**

**Given** a lockfile current with its manifests
**When** `mason environment check` runs
**Then** it exits `0`

**Given** a manifest changed since the lock was produced
**When** the check runs
**Then** it exits non-zero and reports `stale: true` (FR-28 requires no per-manifest
attribution — conda-lock's own hash data is keyed by platform, never by source file, and the
contract's Never clause forbids Mason from re-implementing conda-lock's content-hash algorithm
to synthesize one; resolved 2026-08-15, story 4.4 escalation)

**Given** `--format json`
**When** the check runs
**Then** a single JSON document conforming to the FR-31 envelope is emitted

**Given** no lockfile present
**When** the check runs
**Then** a typed error distinguishes "missing" from "stale"

*Effort: S. Realizes FR-28.*

### Story 4.5: A repeated --platform keeps every value

As a user locking or checking an environment for several platforms,
I want `--platform` to keep every value I pass, repeated or comma-separated, and a repeated `package ship --to` refused,
So that a lock never silently covers fewer platforms than I named, and an outward ship never targets fewer than I meant.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-4 (FR-27); a fix, no new CAP; AD-6
**Flag:** none (a fix carries no flag, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/pyforge-mason/src/pyforge/mason/cli.py` (the `environment lock` and `environment check`
`--platform` registrations, and the ship targets flag in `_add_ship_flags`);
`src/shared/packages/pyforge-mason/src/pyforge/mason/environment.py` (only if the token flattening lives there);
`src/shared/packages/pyforge-mason/tests/unit/test_cli.py`; `src/shared/packages/pyforge-mason/tests/unit/test_environment.py`
(only with `environment.py`); `.claude/skills/mason-environment/SKILL.md` (only if its wording changes) and
`.claude/skills/pyforge-mason/**` (only through `skf-update-skill`); one dated Change Log line on
`_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-4-3-mason-environment-lock.md`.
**Spec:** `planning-artifacts/specs/spec-4-5-a-repeated-platform-keeps-every-value.md`
**Given** CAP-4's success, FR-27 and Story 19.3 call `--platform` repeatable, while `cli.py` registers it on
`environment lock` and `environment check` as a plain store, so `--platform linux-64 --platform osx-arm64` locks
`osx-arm64` alone, with no warning (EGM audit MAS-D-R4, MAS-D-C3)
**When** both verbs collect every `--platform` value (`action="append"`) and flatten each value's comma-split tokens, in
the order given, before calling `environment.lock` and `environment.check`
**Then** `--platform linux-64 --platform osx-arm64`, `--platform linux-64,osx-arm64` and a mix of both lock and check
every platform named, in order; empty tokens are still dropped, and no `--platform` still leaves conda-lock's own
default and reports it
**And** a second `--to` on `package ship`, or a second targets flag on the `package --ship` alias, exits 2 with a usage
error naming the flag and builds or ships nothing, while a single `--to pypi-test,pypi` still targets both; the new
tests in `src/shared/packages/pyforge-mason/tests/unit/test_cli.py` fail against `main`'s `cli.py` first; CAP-4 is not
re-derived and the PRD is not edited; `pixi run --frozen -e pyforge-mason pyforge-mason-test` green and
`pyforge-mason-coverage-gate` holds the touched-module floor
**Status:** done

---

## Epic 5: Prove the seam holds

**Goal:** The D-1 guarantee is verified by tests and the effort closes with the mandatory
retrospective.

**FRs covered:** FR-44, FR-45, FR-46, FR-47
**NFRs:** NFR-5, NFR-6, NFR-12
**ADs:** AD-6, AD-15

### Story 5.1: CFE-independence test

As a **maintainer**,
I want **automated proof that two of three verb families work without CFE**,
So that **the accepted D-1 tradeoff stays bounded to `mason recipe` alone**.

**Acceptance Criteria:**

**Given** `tests/meta/test_cfe_independence.py`
**When** it runs
**Then** every `mason package` and every `mason environment` verb executes with the CFE root
guaranteed unresolvable
**And** each behaves normally

**Given** the one legitimate exception
**When** the test is written
**Then** the `conda-forge` ship target appears in a **named allow-list of exactly one entry**
**And** a blanket "except where CFE is needed" formulation is not used — that phrasing is the erosion
this test exists to stop
**And** adding a second allow-list entry requires editing the test, which is the review gate

**Given** the excepted target
**When** it runs without CFE
**Then** the test asserts positively that it fails **with the FR-5 error specifically**, not merely
that it fails
**And** every other target in the same invocation succeeds

**Given** the same test
**When** module imports are checked
**Then** `pyforge.mason.package` and `pyforge.mason.environment` import successfully with no CFE on
the filesystem

*Effort: S. Realizes FR-44; AD-6.*

### Story 5.2: Governance test

> **Re-issued 2026-08-10 (correct-course, operator directive):** AD-15 was amended — the CFE
> surface is read-only for THE MASON-CLI EFFORT (this epic set), while the
> `spec-conda-forge-expert-rebuild` effort is the sanctioned writer under its own Spec's gates.
> This story's commit-range check therefore scopes to commits touching
> `src/shared/packages/pyforge-mason/**` (code paths only — deliberately NOT planning-artifacts,
> where the rebuild effort's slice map and campaign state live — resolving OQ-E5), and rebuild-effort
> commits are governed by the rebuild Spec's own entry-point-compatibility gates, not this test.

As a **repository maintainer**,
I want **automated proof that Mason never wrote to the conda-forge-expert surface**,
So that **CLAUDE.md Rule 1 and the `spec-packaging-factory` sentinel are enforced, not trusted**.

**Acceptance Criteria:**

**Given** the mason-CLI effort's commit range — commits touching
`src/shared/packages/pyforge-mason/**` (re-issued 2026-08-10: rebuild-effort commits are
governed by `spec-conda-forge-expert-rebuild`'s own gates and are outside this check)
**When** it is scanned
**Then** no **implementation** commit in that range touches `.claude/skills/conda-forge-expert/**`,
`.claude/scripts/conda-forge-expert/**`, or `.claude/tools/conda_forge_server.py`

**Given** the closing Rule-2 retrospective (S-5.5), which must edit exactly those files
**When** the check runs
**Then** that one commit is recognized as the sanctioned exception — identified by a `retro:` subject
plus a CFE `CHANGELOG.md` entry in the same commit — and excluded
**And** the check asserts the exception is used **exactly once within this effort's range** and
carries a CHANGELOG move, so it cannot be borrowed to slip an implementation change through
(rebuild-slice retros land under the rebuild Spec's own Rule-2 obligation, outside this count)

**Given** the repository
**When** `scripts/spec_surface_check.py` runs
**Then** it is green

**Given** a need for CFE behaviour that CFE does not have
**When** it is encountered during implementation
**Then** it is recorded as an open question routed to a CFE retrospective
**And** no local patch or vendored copy is created

*Effort: S. Realizes FR-45; AD-15.*

### Story 5.3: Delegation-fidelity test

As a **maintainer**,
I want **proof that Mason transforms presentation and not semantics**,
So that **wrapping is verified rather than assumed**.

**Acceptance Criteria:**

**Given** a representative recipe operation
**When** it is run through Mason and separately as a direct CFE invocation
**Then** the semantic content of the two results matches

**Given** this test
**When** it is registered
**Then** it carries the `slow` marker and is excluded from the default test task, mirroring the
`pyforge-warden` convention

**Given** the test running against a real CFE installation
**When** CFE is absent
**Then** the test skips cleanly rather than failing

*Effort: M. Realizes FR-46.*

### Story 5.4: Free-inheritance verification

As the **product owner**,
I want **evidence that a CFE improvement reaches Mason with no change to Mason**,
So that **the core argument for wrapping is demonstrated on real data**.

**Acceptance Criteria:**

**Given** a CFE MINOR version bump landing after Mason ships
**When** the affected Mason verb is re-run
**Then** the improved behaviour is observed
**And** the Mason repository shows no corresponding change

**Given** the observation
**When** it is recorded
**Then** SM-4 is marked satisfied with the CFE version and the date

*Effort: XS. Realizes SM-4. Depends on an external event; may complete after v1 ships.*

**SM-4 SATISFIED — CFE v8.82.0, 2026-08-21** (provisional; re-verify tracked as `DW-5-4-1`).
The external event occurred 2026-08-20: CFE MINOR v8.82.0 landed (merge `604549100a`, followed
same-day by PATCH passes v8.82.1–v8.82.3). Verified three ways on 2026-08-21:
(1) **Zero Mason change** — `git diff --name-only 604549100a~1 604549100a -- src/shared/packages/pyforge-mason`
is empty; only CFE surface files moved. (2) **The improvement reaches a Mason verb** — the
`optimize_recipe` adapter wraps `recipe_optimizer.py` (`cfe.py` `_CFE_SCRIPTS`), whose
`_read_conda_forge_python_floor()` v8.82.0 repaired: executed A/B shows the pre-8.82.0
`parents[3]` walk resolves `.claude/` as repo root (pinning file unreachable — the hardcoded
`3.10` fallback fired on every call since it shipped), while the new `_paths.get_repo_root()`
resolves the real root and finds `.pixi/envs/local-recipes/conda_build_config.yaml`. Every
network-touching verb likewise inherits `_http.py`'s v8.82.x JFrog host-gating. (3) **The
affected verb re-runs green through the inherited code** — `mason recipe optimize
recipes/channels --format json` → `status: ok`, real STD-002 suggestion returned.
**Provenance note, recorded honestly:** v8.82.0 was produced by this effort's own closing
retrospective (Story 5.5, Rule 2), not by an unrelated effort. The live `python_min` floor
(`3.10`) currently coincides with the old fallback, so the verb-level output delta materializes
only when conda-forge bumps the floor. Both caveats are why this record is provisional:
`DW-5-4-1` re-confirms at the next organic CFE MINOR (one produced outside Mason's own chain).

**SM-4 re-verified — CFE v8.91.7, 2026-10-04** (Story 27.2 closes `DW-5-4-1`). Organic CFE
MINOR/PATCH chain since v8.82.0 includes doctor Story 41.x test-only bumps and mason Story
27.2's v8.91.6–8.91.7 surface work — all outside `src/shared/packages/pyforge-mason/`.
Re-ran `pixi run --frozen -e pyforge-mason pyforge mason recipe optimize recipes/ironcalc
--format json` → `status: ok`, `suggestions_found: 0` (inherits `_paths.get_repo_root()` floor
read and v8.82.x host-gating with no Mason diff). Same command on `recipes/channels` still
surfaces STD-002 for the co-located legacy `meta.yaml`, confirming the verb still reads live
CFE optimizer output without a Mason code change.

### Story 5.5: Rule-2 conda-forge-expert retrospective

As the **repository owner**,
I want **the mandatory retrospective that closes any conda-forge effort**,
So that **the skill Mason wraps is improved by the effort that wrapped it**.

**Acceptance Criteria:**

**Given** the effort reaching closeout
**When** the retrospective runs
**Then** it reviews the build against the conda-forge-expert skill and identifies corrections,
refinements, and additions

**Given** findings
**When** they land
**Then** they are edits to the skill's own files plus a dated CHANGELOG entry with a one-line summary
per finding
**And** the skill version is bumped per semver

**Given** the CFE upstream defects recorded during planning — the 13 duplicated `_get_data_dir()`
copies, the `parents[3/4/5]` repo-root divergence, the two scripts resolving to a different data
directory, and the unconditional JFrog header injection
**When** the retrospective runs
**Then** each is surfaced for triage as a CFE finding

**Given** no novel findings (unlikely)
**When** the retrospective completes
**Then** a CHANGELOG entry still states that existing guidance held, naming this effort

**Given** this story
**When** it completes
**Then** the effort is done. It is not optional and not deferrable.

**Given** FR-45's governance check
**When** this retrospective commits its skill edits
**Then** the commit uses a `retro:` subject and includes the CFE `CHANGELOG.md` entry, so the
sanctioned-exception rule recognizes it
**And** it is the **only** commit in the effort touching the CFE surface

*Effort: M. Realizes FR-47, SM-7, CLAUDE.md Rule 2.*

---

## Epic 6: The CFE rebuild — pilot slice, parallel-run, and the re-scope gate

**Value delivered.** The feasibility spike of `spec-conda-forge-expert-rebuild`, decomposed
through its own re-scope gate and NO further. **Operator directives (2026-08-10,
in-session): (1) "the current conda-forge-expert skill is unsustainable — we rebuild and
shift to using the mason rebuilt version"; (2) cutover shape = PARALLEL-RUN both, cut over
at the end** — chosen over per-slice cutover with the atlas precedent on the table, and
survivable only with the three CAP-3 mitigations: the equivalence harness (divergence reds
CI), the dual-landing rule (Rule-2 knowledge lands in both homes while parallel), and the
detector-enforced end cutover (the campaign cannot close until every caller flips and
legacy retires). AD-15 (amended) sanctions this effort as the CFE surface's writer under
these gates; the mason-CLI effort (Epics 1-5) remains wrap-only; the live skill stays
authoritative for all conda-forge work at every commit until the end cutover. The end
cutover itself is decomposed later, from 6.4's decision — it is this epic's declared
terminal obligation, not its scope.

### Story 6.1: Slice map and campaign state
**Given** the CFE surface (3 tiers, ~67 canonical scripts, 106 gotchas) **Then** CAP-1's
slice map exists with explicit ordering and the first slice named (recipe generation), and
CAP-4's file-based campaign state initializes (mapped → briefed → compiled → parallel →
audited; cut-over/retired are campaign-end states), resumable from state alone.

*Effort: S. Realizes rebuild-Spec CAP-1, CAP-4.*

### Story 6.2: The divergence-and-endgame guard, proven red first
**Given** the slice map **Then** CAP-3's detector (registered in `scripts/detectors.py`)
enforces all three parallel-run clauses — (a) a parallel slice with a red or stale
equivalence-harness result reds CI; (b) a Rule-2 retro landing in the live skill and not
mirrored to affected slice briefs reds CI; (c) at the declared endgame, any caller still
resolving to legacy reds CI — each clause proven red by a fixture before any slice lands.
**Deps:** S-6.1.

*Effort: M. Realizes rebuild-Spec CAP-3.*

### Story 6.3: Pilot slice — recipe generation, built and parallel-validated
**Given** the recipe-generation slice (generator + satellites + MCP tools + wrappers +
G54/G91/G94c/G98 knowledge as verbatim brief inputs) **Then** CAP-2 end-to-end:
Skill-Forge brief → compiled replacement → existing regression tests pass UNMODIFIED →
the equivalence harness reports zero divergence on the shared corpus → skf-audit-skill
reports zero drift. **The old path stays authoritative; no caller flips** — flip and
retirement belong to the campaign-end cutover. **Deps:** S-6.2.

*Effort: L. Realizes rebuild-Spec CAP-2.*

### Story 6.4: The re-scope gate — measured cost, recorded decision
**Given** the completed pilot **Then** a dated re-scope note in campaign state records the
measured cost — including the dual-maintenance burden parallel-run adds — and the
go/adjust/stop decision for every remaining slice AND the end-cutover plan. **No second
brief is written before this lands**; the remaining slices and the endgame decompose only
from this decision. **Deps:** S-6.3.

*Effort: S. Realizes rebuild-Spec CAP-4's re-scope gate.*

## assumptions[]

1. **A-1** — Story effort estimates assume a developer with access to this repository and a working
   pixi environment; they exclude time spent waiting on conda-forge review.
2. **A-2** — S-2.4 through S-2.8 are individually small because each is a thin mapping onto an
   existing CFE script. If a CFE script's argv contract proves richer than expected, these grow.
3. **A-3** — S-3.7 is sized L because target interrogation (AD-10) requires PyPI and GitHub API
   integration that no earlier story establishes.
4. **A-4** — S-5.4 depends on an external event (a post-ship CFE MINOR bump) and may complete after
   v1 is declared done. It is included because SM-4 is a named success metric.
5. **A-5** — S-3.8 assumes Mason's own package is representative enough to prove `--ship`. It is a
   pure-Python library; a compiled package would exercise paths this does not.

## open_questions[]

1. **OQ-E1** — S-2.1's script table must name a specific CFE script per verb (PRD OQ-1, spine
   OQ-A1). Mechanical, but must be produced before S-2.4 starts.
2. **OQ-E2** — RESOLVED 2026-08-13 (S-3.5's spec, PRD OQ-2, spine OQ-A2): `pixi upload prefix
   --channel <name>` -- the only pixi-upload subcommand whose destination maps 1:1 onto
   `channel:<name>`'s bare-name vocabulary; `pixi publish` and `anaconda upload` were both ruled
   out (see PRD OQ-2 for the reasoning).
3. **OQ-E3** — S-4.1's engine: `conda-lock` or `pixi` (PRD OQ-4). May need both adapters.
4. **OQ-E4** — S-2.2's deny-list content (spine OQ-A3): the concrete pattern set must be reviewable
   and hard to weaken silently. Needs a review gate of its own.
5. **OQ-E5** — RESOLVED 2026-08-10 (correct-course): S-5.2 scopes automatically to commits
   touching `src/shared/packages/pyforge-mason/**`; rebuild-effort commits are governed by
   `spec-conda-forge-expert-rebuild`'s own gates, outside this check.

## Standing contracts (no stories until their triggers fire)

- **spec-django-accelerator-framework** (2026-08-14): the accelerator CONTRACT every PyForge
  Django surface renders to — CAP-1 documented with two conforming realizations
  (python-agent-platform's `src/platform/` render, Story 10.1; steward's dashboard); CAP-2
  (the templating engine) explicitly parked on the dream's own third-surface trigger. No
  stories are minted here until that trigger fires — this entry is the chain reference.

## Epic 7: Machine-checked recipe knowledge

**Spec binding.** Decomposes `spec-machine-checked-recipe-knowledge` CAP-1..2 (seeded from
the 2026-08-22 seven-repo analysis; auto-recipe pattern, unlicensed — pattern only).
Rules 1/2 govern (CFE surface).

### Story 7.1: The failure catalog derives from the skill spec
**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-machine-checked-recipe-knowledge CAP-1
**Given** SKILL.md's G-corpus **Then** `failure-catalog.yaml` regenerates deterministically —
one row per gotcha class with greppable `symptom_signature` tokens and an `enforced_by:`
pointer or explicit null — derived-artifact discipline (hand edits detectably wrong).

### Story 7.2: The pointers lint and the drift gates
**Type:** feature • **Effort:** S • **Deps:** S-7.1 • **FR/AD:** spec-machine-checked-recipe-knowledge CAP-2
**Given** the catalog **Then** every non-null `enforced_by` resolves against the live CFE
check/test surface, catalog↔SKILL.md drift fails CI, and the null-rows report is the
machine-check backlog — planting a bogus pointer or editing a gotcha without regenerating
reds the suite.

## Epic 8: One pixi base-layer discipline across the Containerfiles

**Spec binding.** Decomposes `spec-pixi-container-image` CAP-1 (the Dream's trigger FIRED
— three Containerfiles ship; premise corrected in the Dream).

### Story 8.1: The convention is written and guarded
**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** spec-pixi-container-image CAP-1
**Given** the three Containerfiles (root, src/platform, compose/dbgpt) **Then** one
documented base-layer convention holds (registry-pinned `ghcr.io/prefix-dev/pixi` tags,
multi-stage materialization, secrets only via `--mount=type=secret`) with a guard test
that reds on a planted ENV-credential or unpinned base.

## Epic 9: External integration seams

**Spec binding.** The two stub stories minted by the 2026-08-22 extension-point reframing
(operator decision): the fleet ships SOCKETS so these capabilities develop and integrate
separately — including as air-gapped solutions — never as core builds. Contracts live in
`spec-reusable-cicd-workflows` and `spec-miniforge-installer` (§ Extension contract).

### Story 9.1: The repo's CI is consumable via workflow_call
**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** spec-reusable-cicd-workflows (extension contract)
**Given** the existing plain-Actions workflows **Then** a thin `on: workflow_call`
reusable wrapper exists with documented inputs/secrets, provably consumable from another
repo via `uses:` (and vendorable where egress is blocked) — conda-forge-tracker is the
named first candidate consumer; the 63-family shape stays out of scope.

### Story 9.2: The air-gap distribution contract has a socket
**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** spec-miniforge-installer (extension contract; coordinate with steward 12.3)
**Given** no distributable exists or is built here **Then** the contract doc (mirrored
channel set, pixi bootstrap path, verification hooks), an EMPTY backend registry
(`_SUPPORTED_MODULES` precedent), and a shape-validating test ship — so any external
installer registers and validates as a separate deliverable; 12.3's air-gap run consumes
the same contract.

## Canopy obligations (2026-08-24)

Phase 5 (`bmad-correct-course`, `docs/dreams/pyforge-unifying-strategy.md`) records how
**pyforge-mason** mounts into the Platform Canopy. **Epic 10** is the CAP-18 build-engine hook.
**Epic 11** (2026-08-25) is station persona + first portal job. **`conda-forge-expert` is not replaced** (no mason SKF that supersedes CFE). Do **not** copy steward Epics 18–30. Cite **parent AD-n**
(`architecture-pyforge-mason-2026-07-25`) vs **canopy AD-n**
(`architecture-pyforge-unifying-strategy-2026-08-24`); bare `AD-n` is review-blocking.

### Boot and state (parent AD-1 / BS-8 / steward S-25.4)

- Mason **must not** scan MinIO or any object store on boot. Restart reconciliation is against
  **PostgreSQL** (canonical anchor) plus **RWX-mounted files** when they exist.
- **Forbidden:** boto3, MinIO client, or S3-backed artifact indexing as mason runtime backing
  store. The Dream's BS-8 Mason/MinIO example does **not** apply to mason.

### Domain skill (canopy:AD-17)

- **`conda-forge-expert` stays the hand-authored operating skill** — mason's recipe/build
  authority for conda-forge work (Rule 1). Do **not** compile a `pyforge-mason` SKF that
  replaces CFE. Persona (Epic 11) consults CFE.

### Operator-owned packaging (out of mason epic chain)

- Liquibase, OpenFeature feedstocks, and `cachebox` 5.x packaging are **operator-owned**
  (steward S-26.3 / CAP-9 / CAP-13 gates). Not mason epic work in this chain.

### Five-tier symmetry (steward Epics 19 / 21 / 29)

| Tier | Mason today | Canopy obligation | Steward owner |
| :-: | :--- | :--- | :--- |
| CLI | `mason` / `pyforge mason` — **shipped** (Epics 1–9) | Keep as primary local surface | — |
| Portal | — | `/stations/mason/` via `django-mason` reusable app; zero domain models in portal | Epic 19 |
| MCP | — | `POST /stations/mason/mcp` on host ASGI; dual-era handshake | Epic 21 |
| Domain skill | `conda-forge-expert` (hand-authored) | CFE never replaced | Epic 11 Never |
| Persona | — | `bmad-agent-mason` consults CFE; FR-13/FR-11 only | **Mason Epic 11** |

No second chrome, no extra public port — one modular-monolith ASGI process (canopy:AD-1, AD-5,
AD-10).

### Event backbone (steward Epic 24)

- When mason has an event **producer**, consume/produce **CloudEvents** on `pyforge.events`;
  poison payloads → `pyforge.events.dlq`. Event `type` values are dotted verbs registered in
  `django-pyforge`; payload validation lives in domain adapters, not at the stream boundary.
- Mason does not implement the backbone — it participates when a producer exists.

### Explicit non-goals

- Do **not** copy steward Epics 18–30 into mason's epic chain.
- Do **not** introduce MinIO/object-store boot reconciliation for mason.
- Do **not** replace `conda-forge-expert` with SKF-compiled output.
- Do **not** own Liquibase/OpenFeature/cachebox packaging in mason stories.

## Operating-model obligations (2026-08-24)

Estate-wide bind from Unifying Strategy Grounding (hooks/plugins principle + Q1–Q8)
and steward `sprint-change-proposal-2026-08-24-operating-model.md` (**§6 revisited**).
**Hooks and plugins (canopy:AD-21):** as far as possible every layer is replaceable —
the process owns hook specifications; a plugin implements or replaces a layer without
a fork. Kedro
[architecture overview](https://docs.kedro.org/en/stable/getting-started/architecture_overview/)
*names* the split; it does not require this station to be a Kedro project. Warden owns
PR-gate hook specs (Q8). This station owns its process hooks.

**Always / Never (every station):**
- Five-tier completeness is the **03** shape. 01/02 stay spec+script or spec+skill.
- Guildhall / switcher must not tile `work_class` 01 or 02 as a station.
- Golden Path: humans, CI, and agents invoke the same Pixi task names.
- CloudEvents: `spec_id` + git sha + SBOM purl; Jira optional; never fail for a missing key.
- Path B = Agent Canopy + this station's persona. Tachyon = production LLM provider adapter.
- Lane 2 = HTMX; station compute = FastAPI. No station-local DRF JSON:API on the portal.
- Design station processes as hook specs + plugins (AD-21). Do not fork a process to swap a vendor.
- **Never** a competing PR quality-gate verdict. Quality scanners register as **Warden plugins**.
- Scorecard measures are unpublished (human + agent + team; draft later). Do not optimize to invented metrics.

**Mason-local:** Build-engine variants (rattler-build, conda-build, sandboxes) are **station hook plugins** (Story **10.1**), not CI quality gates. A green Mason build is not a Warden verdict. Do not mint a portal/MCP/persona for 01 recipe experiments.

**Pointers:** `change-history/sprint-change-proposal-2026-08-24-operating-model.md`;
`change-history/sprint-change-proposal-2026-08-24-hook-specs.md`;
steward `sprint-change-proposal-2026-08-24-hook-specs.md`; `DW-OM-2026-08-24`.

## Epic 10: Build-engine hook spec

**FR-45.** Deps: steward S-32.1. Today's rattler-build (or current default) stays the default plugin.

### Story 10.1: Extract the build-engine hook

As a mason operator,
I want rattler-build and conda-build as plugins on the shared contract,
So that swapping a build engine does not fork the mason process.

**Type:** feature • **Effort:** L • **Deps:** steward S-32.1 • **FR/AD:** FR-45 • canopy:AD-21
**Given** the replaceable build-engine layer **When** the hook spec lands **Then** today's backend is the default plugin
**And** an alternate engine plugin can register without a process fork
**And** a successful mason build is not published as a PR quality-gate verdict

## Epic 11: Mason persona and one portal job (CFE stays)

Does **not** copy Canopy 18–30. **Never** a SKF skill that replaces `conda-forge-expert`.

### Story 11.1: BMAD persona consults conda-forge-expert

As an autonomous agent,
I want a `bmad-agent-mason` persona that consults `conda-forge-expert`,
So that Path B uses CAP-5 grammar and CAP-4 MCP without a second recipe skill.

**Type:** feature • **Effort:** M • **Deps:** S-10.1 • **FR/AD:** canopy FR-38 • canopy:AD-17
**Given** CFE is the operating skill **When** this story completes **Then** the persona transcript uses only `pyforge mason …` and `POST /stations/mason/mcp`
**And** no `skf-create-skill` output replaces CFE
**And** 01 recipe experiments still do not mint a portal/MCP/persona (existing Never)

### Story 11.2: First portal slice — last diagnose

As a mason operator,
I want `/stations/mason/` to show one `mason diagnose` (or equivalent) result,
So that one operator job works in HTMX on the host.

**Type:** feature • **Effort:** M • **Deps:** S-11.1 • **FR/AD:** canopy FR-10 • canopy:AD-7
**Given** an authenticated mason-role session **When** the operator opens `/stations/mason/` **Then** one diagnosis renders via PortalClient only
**And** no raw HTTP, no `pyforge.*` under `src/platform/`, no chrome copy, no MinIO

## Epic 12: The CFE rebuild continues — gate closure and slice 2

**Spec binding.** Resumes `spec-conda-forge-expert-rebuild` (CAP-2, CAP-3, CAP-4 residuals)
from Epic 6's re-scope gate (decision ADJUST, 2026-08-21, campaign-state.yaml): Stories
12.1–12.5 clear the guard's live clause-(b) finding and close the gate's four recorded
pre-conditions plus its own enforcement gap (GATHERED GAPS #2/#5); Stories 12.6–12.8 carry
slice 2 to CAP-2's bar and mint the second re-scope checkpoint. Slices 3–5 and the end
cutover (CAP-3 clause (c)) decompose only from 12.8's recorded decision, not here — the same
decompose-no-further discipline Epic 6 held. Rules 1/2 govern (CFE surface); the live skill
stays authoritative for all conda-forge work at every commit until the end cutover.

### Story 12.1: Landed retros are mirrored into the pilot brief
**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-conda-forge-expert-rebuild CAP-3 (dual-landing rule)
**Given** the guard's live clause-(b) finding (4 qualifying CFE Rule-2 retros in
`806cb63046..HEAD`, newest `565ef7d194`, none mirrored; `brief_mirrored_through: null`)
**Then** each landed retro's CFE-surface delta is mirrored into slice 1's brief,
`brief_mirrored_through` records the newest mirrored SHA, and
`pixi run -e local-recipes cfe-rebuild-guard-check` exits clean — the detector, not this
story, re-opens the duty on the next unmirrored retro.

### Story 12.2: CI enforcement for the guard and the equivalence net
**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** spec-conda-forge-expert-rebuild CAP-3 (re-scope pre-condition (a))
**Given** the advisory-only detectors CI step (always `exit 0`, findings surface as
annotations only) **Then** either cfe-rebuild-guard-check findings block CI as a red check,
or a dated conscious acceptance of advisory-only enforcement lands in campaign-state.yaml —
and in BOTH branches the CFE regression suite plus `test_slice1_equivalence.py` run in a CI
workflow, so divergence has a place to red.

### Story 12.3: The real audit tool backs the pilot zero-drift claim
**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-conda-forge-expert-rebuild CAP-2 (re-scope pre-condition (b))
**Given** slice 1's `equivalence: green` rests partly on a manual sha256 substitute
(`forge-tier.yaml` absent in the audit worktree; skf-audit-skill halts at exit 3,
`forge-tier-missing`) **Then** skf-setup has run in the worktree doing the audit,
skf-audit-skill completes end-to-end against the compiled
`.claude/skills/cfe-recipe-generation/` package, and its verdict replaces the substitute in
campaign-state.yaml — drift, if surfaced, honestly reopens slice 1's record rather than
being suppressed.

### Story 12.4: The re-scope gate is machine-enforced
**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** spec-conda-forge-expert-rebuild CAP-3/CAP-4 (GATHERED GAPS #5)
**Given** the gate is honored by session discipline alone (nothing reads
`re_scope_gate`) **Then** `scripts/cfe_rebuild_guard_check.py` gains a clause (d): a
`brief_path` set on any slice of order ≥ 2 while campaign-state.yaml does not record the
four pre-conditions closed (or explicitly waived by a human) is a finding — proven red by a
fixture before it lands, matching Story 6.2's discipline.

### Story 12.5: The ownership decision is recorded
**Type:** chore • **Effort:** XS • **Deps:** — • **FR/AD:** spec-conda-forge-expert-rebuild Open Question 1 (re-scope pre-condition (d))
**Given** SPEC.md's Open Question 1 (mason owns the whole rebuild vs per-slice station
ownership — atlas arguably owns the Slice-3 tier) predates any slice beyond the first
**Then** the operator's decision is recorded dated in SPEC.md § Open Questions and mirrored
into campaign-state.yaml, and slice 3's brief authorship follows it — until recorded,
slice-2 briefing stays gated (12.6's Deps).

### Story 12.6: Slice 2 brief — cross-slice dependencies re-derived first
**Type:** feature • **Effort:** M • **Deps:** S-12.2, S-12.3, S-12.4, S-12.5 • **FR/AD:** spec-conda-forge-expert-rebuild CAP-2/CAP-4 (re-scope pre-condition (c))
**Given** the gate's pre-conditions closed **Then** skf-brief-skill produces slice 2's brief
with its full cross-slice dependency list re-derived (not just re-confirming the
CVE-DB/Slice-3 ordering risk slice-map.md already names, and deciding
`native-build.sh`/`build-locally.py`'s cutover scope no later than this brief), the relevant
gotchas as verbatim inputs, and campaign-state slice 2 at `briefed` with `brief_path` set —
budgeting at least one BLOCKED-and-retry cycle per slice 1's precedent.

### Story 12.7: Slice 2 compiled and equivalence-validated
**Type:** feature • **Effort:** L • **Deps:** S-12.6 • **FR/AD:** spec-conda-forge-expert-rebuild CAP-2
**Given** the brief **Then** CAP-2's bar holds for slice 2: compiled replacement; the
slice's existing regression tests pass UNMODIFIED; the equivalence harness reports zero
divergence on the shared corpus; the REAL skf-audit-skill reports zero drift (no manual
substitute this time); the old path stays authoritative and no caller flips (flip and
retirement remain campaign-end, CAP-3 clause (c)); and the story closes with its Rule-2
retro mirrored into the slice briefs (clause (b) green).

### Story 12.8: The slice-2 re-scope checkpoint
**Type:** chore • **Effort:** S • **Deps:** S-12.7 • **FR/AD:** spec-conda-forge-expert-rebuild CAP-4
**Given** the completed slice 2 **Then** a second dated re-scope note in campaign state
records slice 2's measured cost and the go/adjust/stop decision for slices 3–4, slice 5's
opportunistic porting, and the end-cutover decomposition trigger — no slice-3 brief and no
endgame stories before this lands (the 6.4 note's own recommendation before the 12.3x
slice).

---

## Validation note — 2026-08-26 (chain-currency truth-up)

Validated against the same-day truth-upped ARCHITECTURE-SPINE and the as-built code in
`src/shared/packages/pyforge-mason/`: all 50 stories across Epics 1–11 are `done` in the tracked
`sprint-status-ledger.yaml` (station complete per fleet ledger 2026-08-21; Stories 10.1, 11.1
and 11.2 landed post-completion, 2026-08-25/26 — commits `6359c4676d`, `110f0c5212`,
`5a957ef25f`). Every `### Story` heading here still maps 1:1 to a ledger story key; no heading
or status was changed by this note. Frontmatter counts corrected 6/42 → 11/50 to match the
document's own contents. As-built divergences (engine choices, research-recommendation
adoption, SM-1's rehearsal-tier evidence) are recorded in the Spec/PRD/spine § Currency
reconciliation sections and in `retros/retro-pyforge-mason-2026-08-26.md`, not restated here.

## Reconciliation note — 2026-08-27 (spec-conda-forge-expert-rebuild)

`spec-conda-forge-expert-rebuild` reconciled against this chain: CAP-1 and CAP-4's gate are
decomposed-and-done (Epic 6, Stories 6.1/6.4); CAP-2 and CAP-3 are decomposed with recorded
residuals (the sha256 audit substitute, GATHERED GAPS #1; advisory-only CI enforcement, #2;
the unenforced gate, #5; plus the guard's live clause-(b) unmirrored-retro finding). The
uncovered remainder — gate closure and the campaign's continuation through slice 2 — is
minted as **Epic 12** (8 stories, `backlog` in the tracked ledger); slices 3–5 and the end
cutover stay gated on Story 12.8's checkpoint by design. The Spec's status moved
`ready → in-progress`; its dated decomposition record lives in
`specs/spec-conda-forge-expert-rebuild/SPEC.md`. Frontmatter counts corrected 11/50 → 12/58.
Same pass: Story 5.4's closing-run spec was confirmed never promoted from Tier-3 — the
tracked recheck spec (`specs/spec-5-4-free-inheritance-verification-2.md`) now carries the
dated Resolution record standing in for it (landing evidence: `7a05d20034`, 2026-08-21).

## Epic 13: Two feedstock pins admit Python 3.14 (steward 43.5 hybrid decision)

Minted 2026-09-02 from steward's `sprint-change-proposal-2026-09-02-red-team-high.md`
§ 7 amendment. The operator chose the hybrid interpreter option: raise the platform to
one interpreter (`3.14.*`) via feedstock work **and** keep `mcp-host` as MCP-SDK
isolation. Real solver probes (2026-09-02) found exactly two remaining blockers, both
upstream pins collapsed by `noarch` recipes. Both are maintainer-edit PRs on feedstocks
rxm7706 graduated; both run under `conda-forge-expert` (Rule 1) with a Rule 2 retro.
Steward **43.6** (the image flip) is gated on both. **Approved by the operator 2026-09-02** together with steward Epics 40–43.

### Story 13.1: langflow-base onnxruntime pin admits Python 3.14
**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** steward 43.5 • steward `DW-FU-10-4` • CFE G26
**Given** `langflow-base` pins `onnxruntime >=1.20,<1.24` (no `cp314` below 1.25.1)
**When** the run-dep becomes `>=1.20` and the wheel METADATA is patched to one range
**Then** `python=3.14.* + langflow + dbgpt + django` solves, `pip check` passes on 3.12 and 3.14, and `import langflow.main` works on 3.14.

### Story 13.2: dbgpt-client sqlalchemy cap admits Python 3.14
**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** steward 43.5 • CFE G26 (DB-GPT case study)
**Given** `dbgpt-client` pins `sqlalchemy >=2.0.25,<2.0.29` (no `cp314` in range)
**When** the cap becomes `<2.1` with the METADATA patch
**Then** `python=3.14.* + dbgpt + dbgpt-serve + dbgpt-app + django` solves and the sidecar REST round-trip passes on 3.14.

## Epic 14: The eval-quality Windows variant (spec-bmad-suite-lifecycle CAP-7 relay)

**Spec binding.** The mason-side relay of `spec-bmad-suite-lifecycle` CAP-7 / the channel-product
hole #2 (2026-09-05): `bmad-eval-quality` ships only the `__unix` noarch variant, so win-64 is
excluded and the pixi pin sits in the linux-64 / osx-arm64 target tables. **HARD boundaries:**
the recipe goes through `conda-forge-expert` (Rule 1) and the effort ends with a CFE retro
(Rule 2); the commit pin `0.2.0.dev0 @ 3172162f` does not move here; `anaconda upload` is the
operator's step.

### Story 14.1: `bmad-eval-quality` builds a `__win` variant
**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** spec-bmad-suite-lifecycle CAP-7 • spec-bmad-suite-channel-product (relayed hole #2) • CFE Rule 1 + Rule 2
**Surface:** `recipes/bmad-eval-quality/recipe.yaml` (+ `bld.bat` / `build.bat` per the `.cmd`-shim rule), `recipes/bmad-suite/suite-members.yaml` (unchanged row), `pixi.toml` (pin moves back to the shared table once solvable on win-64; `environment.yaml` regenerated), `install-matrix.md` hazard cell
**Given** the unix-only variant on the channel **When** the recipe gains the Windows build (`call` for `.cmd` shims, `noarch_platforms` carrying win-64, `build.number` bumped for the same version) and builds green locally via `recipe-build` **Then** the pixi pin can leave the target tables, `steward suite pipeline-truth` reads the member current on all three platforms after the operator uploads, and the CFE CHANGELOG carries the retro entry


## Epic 15: Close the CFE rebuild campaign at slices 1–2

**Spec binding.** `spec-conda-forge-expert-rebuild`, CAP-2 / CAP-3 / CAP-4. Minted 2026-09-09
from the operator's fleet-readiness ruling
(`_bmad-output/projects/pyforge-steward/planning-artifacts/research/fleet-readiness-decision-batch-2026-09-09.md`
§ 2.3 **C2**, evidence rows mason-B1 / mason-B2 / mason-B3): OQ3 answered **NO** — full scope does
not survive the measured cost, so the endgame is declared over **slices 1–2 only**. Slice 3
(atlas-owned under Story 12.5, 12.3× slice 1) and slice 4 are **not briefed and will not be**;
`campaign.re_scope_gate_2` is moot. OQ4 answered **delete-on-cutover, no stubs** — Mason reaches
CFE by filesystem path, not by import, so a stub module cannot serve a path resolver, and CAP-5's
degradation path already handles a missing root. **HARD boundaries:** the work edits
`.claude/skills/conda-forge-expert/**`, so it runs through `conda-forge-expert` (CLAUDE.md **Rule 1**)
and ends with a CFE retro (**Rule 2**). Rule-2 retros during the overlap window still land in the
**legacy** skill only and dual-land into the compiled slices in the same PR (the ratified OQ5
constraint / CAP-3 clause (b)).

**Also carried here (added 2026-09-09).** This epic is mason's **outstanding CFE-skill-surface
obligations**, not only the campaign close — the two stories share one surface, one Rule-1 route
and one Rule-2 retro window, so batching them means a single CFE release closes both instead of
two separate skill-surface PRs. Story 15.2 lands the Rule-2 retro that Story 13.2 deferred
(`DW-13-2-1`): CLAUDE.md Rule 2 says a conda-forge effort is **not done** until its retro lands,
and that retro has now been unwritten across four CFE releases.

**Batching plan superseded (2026-09-10).** Story 15.1 shipped its own independent CFE Rule-2
retro (v8.90.2, PATCH) per its own spec's explicit instruction — the "single CFE release closes
both" batching above did not hold. Story 15.2 lands its own separate version bump (v8.90.2+1 at
whatever PATCH/MINOR the retro's findings warrant).

### Story 15.1: Close the CFE rebuild campaign — cut callers over to slices 1–2 or retire the mirrors
**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-conda-forge-expert-rebuild CAP-2 / CAP-3 / CAP-4 • CFE Rule 1 + Rule 2
**Surface:** `.claude/skills/conda-forge-expert/**` (the two compiled slices `cfe-recipe-generation` and `cfe-recipe-lifecycle`), `.claude/scripts/conda-forge-expert/**` (wrapper redirects, if any caller flips), `.claude/tools/conda_forge_server.py` (MCP registrations, if any caller flips), `_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-conda-forge-expert-rebuild/{campaign-state.yaml,slice-map.md}`
**Given** the endgame is declared (`campaign.endgame_declared: true`, 2026-09-09) over slices 1–2, with `campaign.callers` empty and both slices still `status: compiled`
**When** each of the two compiled slices is resolved one way — either its callers are flipped to it (`campaign.callers` populated, every entry off `resolves_to: "legacy"`, slice `status: cut-over`) **or** the mirror is retired (slice `status: retired`, the compiled copy **deleted**, no dated stub left behind) — and the standing per-release byte-re-port obligation ends with it
**Then** `pixi run -e local-recipes cfe-rebuild-guard-check` is **clean** (clause (c) has no legacy caller surviving the declared endgame; clause (b) has no briefed slice behind a landed retro), `campaign-state.yaml` records the disposition per slice with a dated note, the Spec's status flips off `in-progress` via a memlog event, and the effort ends with a `conda-forge-expert` retro entry in `CHANGELOG.md` (Rule 2)
**Sequencing note (text only, not a `Deps:` token — it names a foreign station's story):** this story must land **before** steward's `fnd:CAP-3` story (steward Epic 44, S-44.6, "CFE comes home") moves the CFE cell to `skills/domain/conda-forge-expert/`. This Spec's `surface:` and the slice map are written against `.claude/skills/conda-forge-expert/**`; closing the campaign first makes 44.6 a pure move instead of a move that must also re-point a live campaign.
**Named surface-baseline clause (added 2026-09-09, folding the C-6 residue).** This story already has to re-stamp scoped surface baselines for every governed path it deletes or moves, so it also carries one unrelated-but-adjacent allowlist cleanup: **delete `scripts/spec_surface_allowlist.txt:100`** — the `scripts/failure_catalog_check.py` entry whose own comment reads *"allowlisted pending mason claiming it via a proper folder-format spec"*. `spec-machine-checked-recipe-knowledge` **is** that folder-format spec, and its 2026-09-09 re-derive adds `scripts/failure_catalog_check.py` to its `surface:`, so the allowlist entry becomes a governed path listed twice. **Done means:** the line is removed, `spec-surface-check` reports no finding for that path, and the baseline is re-stamped **scoped** — `python scripts/spec_surface_check.py --write-baseline --spec pyforge-mason/spec-machine-checked-recipe-knowledge` — **never a bare `--write-baseline`** (the baseline reads the working tree and `git ls-files`, and this repo's tree is routinely dirty with other stations' work; a bare stamp bakes their edits into mason's baseline). Stage the file before stamping.

### Story 15.2: Rule-2 retro for Story 13.2 lands in the CFE skill
**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** CLAUDE.md **Rule 2** (non-optional, non-deferrable) • `DW-13-2-1` • CFE Rule 1 + Rule 2
**Surface:** `.claude/skills/conda-forge-expert/SKILL.md` (G26 gains the Story-13.2 case study), `.claude/skills/conda-forge-expert/CHANGELOG.md` (a dated version entry), `.claude/skills/conda-forge-expert/MANIFEST.yaml` + `config/skill-config.yaml` (version bump), `config/failure-catalog.yaml` (regenerated if a gotcha's title or body moves), `_bmad-output/projects/pyforge-mason/planning-artifacts/deferred-work-ledger.md` (close `DW-13-2-1`)
**Given** Story 13.2 (`dbgpt-client`'s `sqlalchemy` upper-bound cap admitting Python 3.14) shipped with its Rule-2 CFE retro **deferred** — mason's own meta-test `test_persona_consults_cfe.py::test_conda_forge_expert_not_replaced_or_skf_nested` fails when `SKILL.md`/`CHANGELOG.md` change on a story branch, so the retro could not land in-story — and the 2026-09-08 re-verification confirmed it is **still unwritten**: the G26 extension that *did* land (`SKILL.md:2454`) carries **Story 13.1's** `langflow-base` case study, not 13.2's, and no 13.2 entry exists anywhere in `CHANGELOG.md` through v8.90.1
**When** the retro runs against Story 13.2's actual evidence — the `dbgpt-client` `sqlalchemy >=2.0.25,<2.0.29` cap, why the recipe run-dep loosen alone was insufficient, and which upstream files the source patch had to touch for the wheel METADATA to agree (the G26 mechanism) — and lands as a **maintenance PR on the CFE surface**, outside any mason story branch, so the meta-test is satisfied by construction
**Then** `CHANGELOG.md` carries a dated entry naming Story 13.2, `SKILL.md`'s G26 gains the `dbgpt-client` case study distinct from 13.1's, the skill version is bumped **per semver** (PATCH for a case-study/clarification, MINOR if a new gotcha or section falls out), `MANIFEST.yaml` + `config/skill-config.yaml` agree with `SKILL.md`'s frontmatter `version:` (they have drifted apart before — v8.90.0 fixed exactly that), `config/failure-catalog.yaml` is regenerated if any gotcha text moved (`tests/meta/test_failure_catalog_freshness.py` guards it), and **`DW-13-2-1` is closed with a dated resolution note** rather than another `verified: still-open` line
**Rule 1/2:** the whole story is CFE-surface work — it runs through `conda-forge-expert`, and it **is** the Rule-2 retro, so it does not spawn a further one. **Mirror obligation:** per the ratified OQ5 constraint / CAP-3 clause (b), if this retro touches any script mirrored into a compiled slice, byte-re-port it and advance that slice's `brief_mirrored_through` **in the same PR**; a docs-only retro needs no re-port, but verify that rather than assuming it, and keep `cfe-rebuild-guard-check` clean either way.

## Epic 16: Turn on what is built — mason's realization-gate and coverage residue

**Spec binding.** `spec-pyforge-mason` CAP-2 (the `recipe` verb family) + CAP-5 (graceful
degradation), plus the ungated-surface and under-covered-guard residue the same pass found
(`spec-packaging-factory`, `spec-pixi-container-image`). Minted 2026-09-09 from the operator's fleet-readiness ruling
(`fleet-readiness-decision-batch-2026-09-09.md` § 2.3 **C6**, evidence row mason-B5): mason is one
of the twelve `done`-but-not-in-effect capabilities the pass found, and C6 places the effect story
on the **owning station's** epics with steward Epic 49 carrying only an index row. The gap is
concrete and dual: `mason doctor` in mason's own pixi env reports
`cfe_import_floor_satisfied: False`, `cfe_import_floor_missing: ('truststore', 'conda-forge-metadata')`
and **`unavailable_verbs: ('recipe',)`**, because `[feature.pyforge-mason.dependencies]`
(`pixi.toml:281-283`) declares neither floor dependency while `cfe.py:180-186`'s `CFE_IMPORT_FLOOR`
requires both — and nothing in the estate invokes `mason recipe` / `mason package` /
`mason environment` (one comment at `pixi.toml:797`, zero call sites; all recipe work still routes
through `pixi run -e local-recipes recipe-build`). Story 49.2's effect check applies: **a caller
outside its own test file.**

**Scope widened 2026-09-09** beyond the `recipe` verb family to the pass's two other
mason-owned *coverage* gaps, because both are the same shape — something built, and nothing
watching it: **16.3** (mason's 46-tool MCP surface is ungated for CLI⇄tool parity while marshal's
is gated) and **16.4** (the Containerfile convention guard enumerates three of four files).
16.4 belongs by subject to **Epic 8** (`spec-pixi-container-image`, Story 8.1 "The convention is
written and guarded"), and is carried **here** deliberately: `epic-8` reads `done` in the tracked
ledger, and hanging a `backlog` story off it would flip that rollup and misreport a genuinely
completed epic across the fleet picture. Recorded so the subject-vs-home split is not read as a
mis-file.

### Story 16.1: Mason's own env satisfies the CFE import floor
**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-2 / CAP-5 • steward Epic 49 (C6 effect gate) • CFE Rule 1 + Rule 2
**Surface:** `pixi.toml` (`[feature.pyforge-mason.dependencies]`), `environment.yaml` (regenerated — the sync check is ungated by the `maintenance` label), `src/shared/packages/pyforge-mason/tests/**` (a regression assertion)
**Given** `mason doctor` reports `unavailable_verbs: ('recipe',)` and `cfe_import_floor_missing: ('truststore', 'conda-forge-metadata')` in the `pyforge-mason` env
**When** `truststore` and `conda-forge-metadata` are added to `[feature.pyforge-mason.dependencies]` at floors matching what `cfe.py`'s `CFE_IMPORT_FLOOR` actually requires, the lock is re-solved and `environment.yaml` regenerated
**Then** `pixi run -e pyforge-mason mason doctor` reports `cfe_import_floor_satisfied: True`, an empty `cfe_import_floor_missing`, and **no** `recipe` entry in `unavailable_verbs`; a test pins the floor so a future dependency edit that drops either package reds instead of silently re-disabling the verb family; and CAP-5's degradation path is re-verified (a deliberately broken floor still exits 0 with the verb reported unavailable — the graceful-degradation contract must not regress into a hard failure)
**Rule 1/2:** this is CFE-floor work — the change is driven by `cfe.py`'s import floor, so the story runs through `conda-forge-expert` and ends with the Rule-2 retro.

### Story 16.2: A first estate caller of `mason recipe`
**Type:** feature • **Effort:** S • **Deps:** 16.1 • **FR/AD:** spec-pyforge-mason CAP-2 • steward Epic 49 (C6 effect gate, "has a caller outside its own test file") • CFE Rule 1 + Rule 2
**Surface:** `pixi.toml` (one task), or `.github/workflows/**` (one step), plus whatever documentation names the route
**Given** the `recipe` verb family runs in mason's own env (16.1) but nothing in the estate invokes it — `pixi.toml:797` is a comment and there are zero call sites
**When** one real estate route is moved onto mason: a pixi task (or a CI step) that builds one recipe through `mason recipe build` rather than `pixi run -e local-recipes recipe-build`, chosen so the route is exercised on every run of an existing lane rather than only on demand
**Then** the caller exists **outside** mason's own test tree, a green run is recorded with its command and output, `mason doctor` reports the verb available on that lane's env, and the Unifying realization gate can read mason's CAP-2 as *exercised in the running estate* rather than *decomposed and merged*. The delegation boundary is unchanged — mason still wraps CFE (Rule 1), and the effort ends with the Rule-2 retro.

### Story 16.3: Mason's MCP tool surface passes the CLI⇄tool parity gate
**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-packaging-factory (governs `.claude/tools/conda_forge_server.py`) • marshal `spec-agent-tool-surface` FR-155 / Story 18.2 (the primitive being extended) • CFE Rule 1 + Rule 2
**Surface:** `.claude/tools/conda_forge_server.py` (a declared CLI↔tool mapping + any CLI-only/tool-only allowlist), a new parity meta-test under `.claude/skills/conda-forge-expert/tests/meta/`, `pixi.toml` (the task, if a new one is needed) + the `SCRIPTS` list in `tests/meta/test_all_scripts_runnable.py` if a script is added (the three-place rule)
**Given** parity between a station's CLI verbs and its MCP tools is **a gated number, not review** for marshal only — `src/shared/packages/pyforge-marshal/tests/meta/test_cli_tool_parity.py` drives `pyforge.marshal.mcp.parity` (`assert_cli_tool_parity`, `discover_cli_verbs`, `parity_findings`, `tools_by_cli_verb`, with explicit `CLI_ONLY_VERBS` / `TOOL_ONLY_NAMES` allowlists) against live `TOOL_SPECS` — while mason's **46** `@mcp.tool` registrations in `.claude/tools/conda_forge_server.py` have **no parity gate at all**, so a CLI wrapper can gain or lose a verb with no tool counterpart and nothing reds
**When** marshal's primitive is **extended over the CFE server** rather than re-implemented — the CLI surface derived from `.claude/scripts/conda-forge-expert/` and the pixi task registry, the tool surface from the live `@mcp.tool` registrations, with every deliberate asymmetry declared in an explicit allowlist carrying a one-line reason (not a silent skip)
**Then** the live inventory passes clean, a **fixture-injected** mismatch in each direction (an on-surface CLI verb with no tool; a tool with no CLI verb and no allowlist entry) **fails** the gate — proving the gate can fail, not merely that it passes — and the parity number is reported rather than asserted by review
**Boundaries (text only, no foreign `Deps:` token):** atlas's half of the marshal C10 routing — `src/shared/packages/pyforge-atlas/src/pyforge/atlas/mcp/tools.py` — is **atlas's story to mint**, not mason's; this story touches no atlas file. If the extension needs a shared helper rather than a mason-local copy, propose it to marshal rather than forking `pyforge.marshal.mcp.parity` (a second independent copy of a gate is how the `_http.py` credential leak survived a "durable fix" — the CFE skill records that lesson explicitly). Rule 1 applies throughout; the effort ends with the Rule-2 retro.

### Story 16.4: The Containerfile convention guard derives its file list
**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pixi-container-image CAP-1 (restated 2026-09-09: *enumerated by glob, never a hard-coded list*) • steward Epic 49 (C6 effect gate)
**Surface:** `tests/packaging/test_containerfile_base_layer_convention.py`
**Given** the repo's two enumerations of its Containerfiles **disagree**: `scripts/pixi_version_registry.py:79-87` covers all four, while the convention guard's `CONTAINERFILES` tuple (`tests/packaging/test_containerfile_base_layer_convention.py:50-52`) hard-codes only three — omitting `src/platform/compose/mcp-host/Containerfile` (spec-mcp-era-isolation slice 1), which is therefore **ungoverned** by the registry-pinned-base and no-`ENV`-credential checks. The omitted file is compliant **today**; the finding is that nothing would notice if it stopped being
**When** the tuple is replaced by a **derivation** over the tracked tree (glob `Containerfile*`, git-tracked only, so an untracked scratch Containerfile cannot red the suite) — **not** by appending a fourth literal, which reproduces the same defect one file later
**Then** all four files are swept by both the `FROM` and `ENV` checks, a test proves the derivation actually **finds** them (a count assertion, or an explicit membership check for the previously-omitted path, so an empty glob cannot pass vacuously — an absence assertion that cannot be distinguished from having scanned nothing is the failure mode the fleet has hit before), a planted unpinned base or `ENV`-declared credential in the **fourth** file reds the suite, and `spec-pixi-container-image`'s Constraints line ("until ≥2 Containerfiles diverge") reads against four rather than three
**Note:** no `conda-forge-expert` involvement — this touches no recipe and no CFE surface, so Rules 1/2 do **not** apply to this story.

## Platform floor addendum — 2026-09-07

Every story in this epic set builds and tests against **Python 3.14 only**.
`pyforge-mason`'s `requires-python` was raised `>=3.12` -> `>=3.14` by marshal Story 32.2
(`spec-fleet-consistency-standard` CAP-5) to match the interpreter the workspace actually
installs. No story's acceptance criteria change; recorded here so a future story is not
written against a 3.12 assumption the estate cannot produce.

## Epic 17: The recipes/ fleet is stewarded (spec-fleet-stewardship fs:CAP-1..3)

**Retroactive.** All three CAPs were re-verified PASS on 2026-09-11 at HEAD `b36c8be118`
with mechanical evidence recorded in the Spec's own `verified:` lines, but no story was
ever written, so `chain-completeness`'s delivered-Spec arm flagged the Spec as
undecomposed. This epic documents a practice that is already in force; no new
implementation. Unlike mason's other epics this Spec governs a **continuous practice**
over `recipes/**` rather than a discrete build — which is why it carries
`surface-drift: exempt` (per-recipe governance is the CFE workflow, not spec
re-derivation) and adopts three legacy Tier-1 workflow specs as companions rather than
restating them.

### Story 17.1: The local mirror is the source of truth

As a recipe maintainer,
I want `recipes/<feedstock>/` edited first and verified locally before anything is
pushed upstream,
So that a feedstock never receives an unproven change and the mirror never drifts
behind what shipped.

**Type:** docs • **Effort:** M • **Deps:** — • **FR/AD:** spec-fleet-stewardship CAP-1
**Surface:** `recipes/**` (`surface-drift: exempt`); `test_recipe_yaml_parse_audit.py`
**Given** recipe work could be done directly on a feedstock **When** this practice is in
force **Then** the local mirror is edited first, verified with a real build, and only
then pushed
**And** the parse audit holds the mirror machine-checkable
**Status:** done — re-verified 2026-09-11 at `b36c8be118`: 72 commits touched `recipes/`
since 2026-08-10 (continuous activity), `test_recipe_yaml_parse_audit.py` 6/6 passing

### Story 17.2: Every local recipe carries its internal metadata, stripped on push

As a recipe maintainer,
I want each local recipe to carry `cfe-*` internal metadata that never reaches an
upstream PR,
So that the factory keeps its own provenance without leaking local-only fields into
conda-forge.

**Type:** docs • **Effort:** S • **Deps:** S-17.1 • **FR/AD:** spec-fleet-stewardship CAP-2
**Given** `extra: cfe-*` is local-only internal metadata **When** this practice is in
force **Then** every local recipe carries it and SKILL.md step 8b strips it before push
**And** a duplicate-key guard (`cfe-conda-name`) keeps the block parseable
**Status:** done — re-verified 2026-09-11 (meta-test half): parse audit incl. the
duplicate-key guard 6/6 passing. **Residue recorded in the Spec, not resolved here:** the
strip-on-push half was not independently re-checked against a real published feedstock
file that pass — it rests on the documented step-8b convention and prior worked examples

### Story 17.3: The recurring campaigns have a home and a record

As a recipe maintainer,
I want refresh (Track A/B), platform expansion and red-PR remediation to run as named,
repeatable campaigns,
So that bulk feedstock work is a workflow with recorded evidence rather than ad-hoc
sweeps.

**Type:** docs • **Effort:** M • **Deps:** S-17.1 • **FR/AD:** spec-fleet-stewardship CAP-3
**Surface:** adopted companions `_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-pyforge-mason/feedstock-refresh.md`,
`feedstock-platform-expansion.md`, `feedstock-failure-remediation.md` (legacy Tier-1, in
force)
**Given** bulk feedstock work could be ad-hoc **When** this practice is in force **Then**
each campaign has a named workflow spec and lands its evidence in that spec's own Worked
Examples / Current State
**And** dormancy between waves is a currency fact the specs self-document, not a defect
**Status:** done — re-verified 2026-09-11 (historical; dormant today, matching the Spec's
own 2026-09-09 realization-gate note): all three companions' last-touch commits still
match their documented dates (`1aeaf12cee` 2026-07-02, `1bdd5a2f02` 2026-06-28); the
criterion held when waves ran (Track A Waves B–F)

## Epic 18: The recipe CI picks changed recipes from the remote-tracking ref (spec-pyforge-mason CAP-28)

Minted 2026-09-27 (night) from the station Dream's entry of the same name, closing
`DW-mason-recipe-ci-short-base-ref-2026-09-27` (found by doctor Story 32.1). Hardening: the pull_request branch is
dormant today (no recipe workflow runs on `pull_request`). **HARD boundaries:** the manual
`workflow_dispatch` `recipes` input path is untouched; no recipe and no CFE surface changes; the regression test is
`pyforge-core:CAP-10`'s workflow scan (marshal Story 63.1), not a second one.

### Story 18.1: The recipe CI picks changed recipes from the remote-tracking ref

As a recipe maintainer whose pull request the recipe CI builds,
I want the four recipe workflows to choose recipes from a diff against `refs/remotes/origin/${{ github.base_ref }}`,
So that, when a pull_request trigger returns, a pushed tag named `origin/main` can never empty the changed-recipe set.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-28
**Surface:** `.github/workflows/test-all.yml`, `.github/workflows/test-linux.yml`, `.github/workflows/test-macos.yml`,
`.github/workflows/test-windows.yml` (the pull_request changed-recipe `git diff`).
**Given** a pull request that touches `recipes/<name>/`
**When** a recipe workflow picks what to build
**Then** it diffs `refs/remotes/origin/${{ github.base_ref }}...HEAD`, never the short `origin/<base>`
**And** marshal Story 63.1's workflow test passes over all four, and the manual `recipes` input path is unchanged
**Status:** done

## Epic 19: Mason has its own skills, and conda-forge-expert is one of them (spec-pyforge-mason CAP-29)

Minted 2026-09-28 from the station Dream's 2026-09-27 entry of the same name and the operator's four answers of 2026-09-28
(A-only until the cutover flip; all four skills; the station skill SKF-compiled; the five-tier cell requires both).
**HARD boundaries:** `conda-forge-expert` is never replaced, forked or demoted, and no Mason skill restates a CFE gotcha or
recipe workflow — Epic 11's rule holds, since nothing here supersedes CFE; no implementation commit writes the CFE surface
(AD-15) — the only CFE edit is Story 19.5's `retro(cfe):` commit; `.claude/skills/pyforge-mason/` exists under `AGENTS.md`
§ Policy's dated `A-only` exception until `pyforge.cutover_root` flips to `foundry`; `docs/foundry/frames/**` is B's and is
not edited (the Mason Frame's "Do not SKF-compile" line is an operator-owned B-side follow-up). The five-tier rule
(`spec-pyforge-steward:CAP-160`, Story 72.2) and the Guild environment's `pyforge mason` (`spec-pyforge-steward:CAP-161`, Story 72.1) are
steward's. The Deps are serial: each story lands on the last, since they share the mason skill meta-test and
`docs/reference/skills-catalog.md`.

### Story 19.1: Mason's station skill is SKF-compiled, exported and consulted by the persona

As an agent doing mason work,
I want a `pyforge-mason` station skill compiled from Mason's own package, like the other seven stations' skills,
So that the `mason` grammar is documented where every station's is, and recipe questions still go to `conda-forge-expert`.

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-29 (FR-51); canopy:AD-17
**Surface:** `.claude/skills/pyforge-mason/**` (new: `skill-brief.yaml`, `0.1.0/pyforge-mason/{SKILL.md,metadata.json,
provenance-map.json,context-snippet.md}`, `active` → `0.1.0`); `AGENTS.md` (the SKF block only, written by
`skf-export-skill`); `.claude/skills/.export-manifest.json` and `.claude/skills/export-skill-result-*.json` (the
export's own records); `.claude/skills/bmad-agent-mason/{SKILL.md,customize.toml,transcripts/mason-doctor-e2e.json}`;
`src/shared/packages/pyforge-mason/tests/meta/test_skf_mason_skill.py` (new, the shape of steward's
`test_skf_steward_skill.py`); `src/shared/packages/pyforge-mason/tests/meta/test_persona_consults_cfe.py`;
`docs/reference/agent-instruction-notes.md` (§ *SKF skills block*); `docs/reference/skills-catalog.md` (regenerated).
**Given** `AGENTS.md` § Policy carries the dated `A-only` exception for `.claude/skills/pyforge-mason/`
**When** `skf-brief-skill`, `skf-create-skill` (Quick tier, scope `specific-modules` over `src/pyforge/mason/cli.py`,
`src/pyforge/mason/__init__.py` and `README.md`, like steward's brief) and `skf-export-skill` run for `pyforge-mason`
**Then** `.claude/skills/pyforge-mason/active/pyforge-mason/SKILL.md` documents `pyforge mason recipe|package|environment|doctor`
and `POST /stations/mason/mcp`, and sends every recipe question to `.claude/skills/conda-forge-expert/SKILL.md`; its
provenance resolves under `src/shared/packages/pyforge-mason/`; the SKF validators report no high finding; `AGENTS.md`'s
SKF block reads `8 skills`
**And** the persona consults `pyforge-mason` for the grammar and CFE for recipe work; the mason meta-tests still assert CFE
is hand-authored and not version-nested, and no longer assert `.claude/skills/pyforge-mason` is absent; the notes line that
says Mason has no SKF skill is replaced; `pixi run --frozen -e pyforge-mason pyforge-mason-test` green
**Status:** done

### Story 19.2: The package craft skill teaches mason package build and ship

As a maintainer shipping a library,
I want a Mason skill that walks `mason package build` and `mason package ship` end to end,
So that one pass to PyPI, a conda channel and conda-forge is a skill I follow, not a spec I reread.

**Type:** feature • **Effort:** S • **Deps:** S-19.1 • **FR/AD:** spec-pyforge-mason CAP-29 (FR-51); canopy:AD-17 (an
operating-procedure skill, hand-authored)
**Surface:** `.claude/skills/mason-package/**` (new, authored with bmad-builder's `bmad-workflow-builder`, which mason
wields per the adoption register); `src/shared/packages/pyforge-mason/tests/meta/test_mason_skills.py` (new);
`docs/reference/skills-catalog.md` (regenerated); `docs/reference/agent-instruction-notes.md` § *Skill Reference* (one row).
**Given** Mason's native `package` verbs (CAP-3)
**When** an agent loads `mason-package`
**Then** it walks `pyforge mason package build` and `pyforge mason package ship --to …` over the four targets (`pypi-test`,
`pypi`, `channel:<name>`, `conda-forge`): dry-run by default and `--yes` to confirm, the TestPyPI rehearsal that gates the
irreversible PyPI publish (FR-50), credentials checked before anything is built, and the receipt; the `conda-forge` target
links CFE, which owns the recipe and the submission
**And** `test_mason_skills.py` asserts the skill exists, names the verbs it teaches, links `.claude/skills/conda-forge-expert/`,
and carries no CFE gotcha heading (`### G<n>.`), with a planted heading proving the check is not vacuous;
`pixi run --frozen -e pyforge-mason pyforge-mason-test` green
**Status:** done

### Story 19.3: The environment craft skill teaches mason environment lock and check

As a maintainer binding a project's conda and pip dependencies,
I want a Mason skill that walks `mason environment lock` and `mason environment check`,
So that one lockfile, and a CI check that says when it went stale, are a skill I follow.

**Type:** feature • **Effort:** S • **Deps:** S-19.2 • **FR/AD:** spec-pyforge-mason CAP-29 (FR-51); canopy:AD-17 (an
operating-procedure skill, hand-authored)
**Surface:** `.claude/skills/mason-environment/**` (new, authored with `bmad-workflow-builder`);
`src/shared/packages/pyforge-mason/tests/meta/test_mason_skills.py` (extended); `docs/reference/skills-catalog.md`
(regenerated); `docs/reference/agent-instruction-notes.md` § *Skill Reference* (one row).
**Given** Mason's native `environment` verbs (CAP-4)
**When** an agent loads `mason-environment`
**Then** it walks `pyforge mason environment lock` (discovered manifests listed before solving, explicit paths override
discovery, `--platform` repeatable, the engine's name and version in the output) and `pyforge mason environment check`
(non-zero on a stale lockfile, machine-readable for CI), with the solve left entirely to the engine
**And** `test_mason_skills.py` covers the skill the way it covers `mason-package`; `pixi run --frozen -e pyforge-mason pyforge-mason-test` green
**Status:** done

### Story 19.4: The two feedstock campaigns become Mason skills

As a recipe maintainer running a feedstock campaign,
I want platform expansion and red-PR remediation to run from Mason skills,
So that each campaign is a skill an agent loads, with CFE still owning every recipe step it drives.

**Type:** docs • **Effort:** M • **Deps:** S-19.3 • **FR/AD:** spec-pyforge-mason CAP-29 (FR-51); CAP-20 (the recurring
campaigns); canopy:AD-17
**Surface:** `.claude/skills/mason-feedstock-platform-expansion/**` and `.claude/skills/mason-feedstock-failure-remediation/**`
(new: `SKILL.md` carrying the how-to's parameterized body, `references/worked-examples.md` carrying its Worked Examples);
`docs/how-to/feedstock-platform-expansion.md` and `docs/how-to/feedstock-failure-remediation.md` (each becomes a short
pointer to its skill, frontmatter kept); `docs/how-to/feedstock-platform-expansion.md` and
`docs/how-to/feedstock-failure-remediation.md` (the stubs point at the skill) (amended 2026-11-01 in place: this
second pair named the `docs/specs/` stubs at mint; doctor Story 37.1 repointed it at the how-tos the line already
lists when `docs/specs/` retired, and the stubs now live at `archive/docs/specs/feedstock-platform-expansion.md` and
`archive/docs/specs/feedstock-failure-remediation.md` under spec-one-chain-per-station:CAP-11, each still pointing at
its skill, EGM audit MAS-D-C6); `CLAUDE.md` (the two legacy-index rows'
descriptions); `src/shared/packages/pyforge-mason/tests/meta/test_mason_skills.py` (extended);
`docs/reference/skills-catalog.md` (regenerated); `docs/reference/agent-instruction-notes.md` § *Skill Reference* (two rows).
**Given** the two how-tos are the orchestration layer over CFE's procedure — in their own words CFE "owns the procedural
detail" and is authoritative on any conflict
**When** this story lands, with `conda-forge-expert` invoked first (Rule 1)
**Then** each campaign runs from its Mason skill — parameters, waves, open questions, acceptance and the Worked Examples new
cases append to — moved verbatim, not rewritten; the timeless workflow stays in
`.claude/skills/conda-forge-expert/guides/feedstock-platform-expansion.md` and CFE's diagnostic chain, linked, never copied
**And** the how-to and the `docs/specs/` stub each resolve to the skill; `CLAUDE.md`'s legacy index still names both stub
filenames (`bmad-drift-check`); `test_mason_skills.py` covers both skills; `_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-pyforge-mason/feedstock-refresh.md` does not
move; `pixi run --frozen -e pyforge-mason pyforge-mason-test` green
**Status:** done

### Story 19.5: The closing Rule-2 retro teaches conda-forge-expert it is one of Mason's skills

As the maintainer of `conda-forge-expert`,
I want CFE to know it is one of Mason's skills and where Mason's other skills live,
So that a recipe task that starts in CFE finds Mason's grammar and campaigns, and this conda-forge effort closes as every one does.

**Type:** retro • **Effort:** S • **Deps:** S-19.4 • **FR/AD:** spec-pyforge-mason CAP-29 (FR-51); CAP-26 (the
self-improvement loop); FR-47; AD-15
**Surface:** `.claude/skills/conda-forge-expert/SKILL.md` (a pointer: Mason's station skill routes recipe work here, and the
feedstock campaigns run as Mason skills), `.claude/skills/conda-forge-expert/guides/feedstock-platform-expansion.md` (names
`mason-feedstock-platform-expansion` as its parameterized runner), `.claude/skills/conda-forge-expert/CHANGELOG.md` (a dated
entry), `.claude/skills/conda-forge-expert/MANIFEST.yaml` and `config/skill-config.yaml` (the version), and
`config/failure-catalog.yaml` only if the generator regenerates it.
**Given** Epic 19 is a conda-forge effort (CLAUDE.md Rule 2)
**When** the retro runs
**Then** CFE's `SKILL.md` and the guide link Mason's skills, and no gotcha or procedure moves out of CFE; the CHANGELOG
carries a dated minor-version entry naming Epic 19 (a "guidance held" entry if nothing else is found)
**And** the commit subject is `retro(cfe): …` and touches only the CFE surface; mason's sanctioned-retro meta-test and the
CFE suite stay green; `pixi run --frozen -e pyforge-mason pyforge-mason-test` green
**Status:** done

### Story 19.6: Mason's skill meta-tests scan every skill file, G-id and CLI verb

As an agent who edits a Mason skill,
I want the mason meta-tests to read every file of every Mason skill, every G-id it cites and every verb the CLI has,
So that a restated CFE gotcha, a dangling gotcha pointer or an undocumented verb fails a test instead of passing unseen.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-29 (FR-51); a fix, no new CAP; canopy:AD-17
**Flag:** none (a fix carries no flag, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/pyforge-mason/tests/meta/test_mason_skills.py`,
`src/shared/packages/pyforge-mason/tests/meta/test_skf_mason_skill.py` and
`src/shared/packages/pyforge-mason/tests/meta/test_persona_consults_cfe.py` (tests only);
`.claude/skills/pyforge-mason/**` only if a verb is missing, regenerated with `skf-update-skill` from
`.claude/skills/pyforge-mason/skill-brief.yaml`, never hand-edited. `AGENTS.md`'s SKF block is `skf-export-skill`'s and
is not touched.
**Spec:** `planning-artifacts/specs/spec-19-6-mason-s-skill-meta-tests-scan-every-skill-file-g-id-and-cli-verb.md`
**Given** `test_mason_skills.py` reads only the four hand-authored `SKILL.md` files, and only for a `### G<n>.` heading;
nothing reads their `references/*.md`, the station skill, the how-to pointers or the CLI's verbs; and
`test_persona_consults_cfe.py:401-402` pins the literals `8 skills` and `v0.1.0` (EGM audit MAS-M-Z4, MAS-M-D5)
**When** the gotcha check reads every `*.md` under `.claude/skills/mason-package/`, `.claude/skills/mason-environment/`,
`.claude/skills/mason-feedstock-platform-expansion/`, `.claude/skills/mason-feedstock-failure-remediation/` and
`.claude/skills/pyforge-mason/active/pyforge-mason/`
**Then** a `### G<n>.` heading in any of them fails the test, and so does a cited G-id with no `### G<n>.` heading in
`.claude/skills/conda-forge-expert/SKILL.md`; a G-id cited with a one-line gist is a pointer and passes (so
`.claude/skills/mason-feedstock-failure-remediation/references/worked-examples.md` keeps its pointers); a planted
heading and a planted dangling G-id in a `references/` file each prove the check is not vacuous
**And** a test asserts that `docs/how-to/feedstock-platform-expansion.md`, `docs/how-to/feedstock-failure-remediation.md`,
`archive/docs/specs/feedstock-platform-expansion.md` and `archive/docs/specs/feedstock-failure-remediation.md` each link
their skill, and that `docs/reference/agent-instruction-notes.md` names `pyforge-mason` as an SKF skill;
`test_skf_mason_skill.py` asserts every verb `build_parser()` registers appears in the station `SKILL.md` (all 12 do at
`03a7aff5d9`), a planted missing verb failing it; `test_persona_consults_cfe.py` requires a `[pyforge-mason v` entry,
not a literal count or version; `pixi run --frozen -e pyforge-mason pyforge-mason-test` green
**Status:** done

## Epic 20: No station or environment caps pixi (spec-pyforge-mason CAP-30)

Minted 2026-09-28 from the station Dream's entry of the same name and the operator's ruling of that date: *"we should
loosen pyforge-mason to be >=0.80.0 with no cap -- we don't need to cap pixi in any station / environment"*. Mason's
`pixi >=0.80.0,<0.81` run-dependency was the only pixi ceiling in the repo. **HARD boundaries:** the root `pixi.toml` does
not change (its three pixi pins are already floors) and `environment.yaml` is not regenerated; conda-lock's own upstream
`virtualenv <21` cap is out of scope; steward Story 72.1 is amended separately and its planning files are not touched
here; no CFE surface changes.

### Story 20.1: Mason's pixi run-dependency is a floor, and a guard reds any pixi ceiling

As a maintainer composing an environment that carries `pyforge-mason`,
I want Mason's pixi run-dependency to be a floor, and a check that fails on any capped pixi spec,
So that no station or environment holds pixi below what the rest of the workspace resolves.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-30 (FR-52); AD-12
**Surface:** `src/shared/packages/pyforge-mason/pixi.toml` (the `pixi` run-dependency and its comment),
`src/shared/packages/pyforge-mason/src/pyforge/mason/engines/__init__.py` (`PIXI_VERSION_RANGE`),
`src/shared/packages/pyforge-mason/tests/meta/test_engine_version_range_sync.py`, `scripts/pixi_version_registry.py`
(Mason's run-dep registered as a floor site), `scripts/pixi_version_check.py` (the upper-bound finding),
`tests/scripts/test_pixi_version_check.py` (new), `pixi.lock` (the path dependency's run-deps;
`spec-pixi-candidate-currency` co-governs it).
**Given** Mason's run-dependency reads `pixi >=0.80.0,<0.81`
**When** the story lands
**Then** it reads `pixi >=0.80.0`, `PIXI_VERSION_RANGE` is the same floor, and the sync meta-test holds them equal
**And** `pixi-version-check` exits 0 on the tree and 1 when a capped pixi spec is planted in a root feature, a package
`pixi.toml` or a package `pyproject.toml`
**And** `pixi.lock` resolves pixi 0.81.x in every environment that carries `pyforge-mason`;
`pixi run --frozen -e pyforge-mason pyforge-mason-test` green
**Status:** done

## Epic 21: Mason packages the intake toolchain (spec-pyforge-mason CAP-31)

Minted 2026-09-28 from the station Dream's entry *Mason packages the intake toolchain* and the operator's ruling of that
date at the triage of three intakes: package all five tools. Packaging is not adopting. Warden adopts `git-pkgs`, `forge`
and `opengrep`; Atlas adopts `git-pkgs`; Herald adopts `pptxgenjs-plus-jsx`; `gitgres` stays a design reference that
nothing in the platform loads. Other stations mint rows blocked on mason 21.1 (atlas) and 21.4 (warden) and reference
21.5 (herald). The five stories are independent. **HARD boundaries:**
- Each recipe goes through `conda-forge-expert` (Rule 1).
- A green local build on linux-64 ends each story. No staged-recipes, feedstock or upstream PR is opened without an
  explicit ask.
- Each story closes with its own `retro(cfe):` commit carrying a CFE `CHANGELOG.md` semver entry (Rule 2). No other
  commit touches the CFE surface.
- No story touches `src/shared/packages/pyforge-mason/`, `pixi.toml` or `pixi.lock`: packaging is not adopting.
- `gitgres` never builds against PostgreSQL 18 (fnd:CAP-12).
- Every story is `flag-exempt: recipe-build` (`spec-feature-flag-governance` CAP-1, Q2).

### Story 21.1: git-pkgs builds green from source as a local recipe

As the Warden and Atlas stations, which will adopt `git-pkgs`,
I want a local conda recipe that builds the `git-pkgs` CLI from source,
So that adopting it is a channel install, not a download.

**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-31 (FR-53); AD-1; AD-15; CFE Rule 1 + Rule 2
**Surface:** `recipes/git-pkgs/**` (new: `recipe.yaml`, `build.sh`, `build.bat`); the CFE retro surface
(`.claude/skills/conda-forge-expert/{CHANGELOG.md,SKILL.md,MANIFEST.yaml,config/skill-config.yaml}`, plus
`config/failure-catalog.yaml` if a new gotcha regenerates it), committed alone as `retro(cfe): …`.
**Given** `git-pkgs/git-pkgs` v0.20.0 (2026-09-04, MIT, Go; `go.mod` needs Go 1.26.7; upstream builds with
`CGO_ENABLED=0` on pure-Go SQLite)
**When** the recipe builds the tag archive with `compiler("go-nocgo")`, `CGO_ENABLED=0` and `GOTOOLCHAIN=local`, injects
`-X github.com/git-pkgs/git-pkgs/cmd.version=${PKG_VERSION}`, and bundles the dependency licenses with `go-licenses`
**Then** `pixi run -e local-recipes recipe-build recipes/git-pkgs` exits 0 on linux-64, and its test sees
`git-pkgs --version` report 0.20.0
**And** the recipe passes `validate_recipe`, `optimize_recipe` and the CI-parity lint; its CFE block records the real
build; the story's `retro(cfe):` commit lands a CFE `CHANGELOG.md` semver entry;
`pixi run --frozen -e pyforge-mason pyforge-mason-test` green
**Status:** done

### Story 21.2: forge builds green from source as a local recipe

As the Warden station, which will adopt `forge`,
I want a local conda recipe that builds the `forge` CLI from source,
So that one binary answers for GitHub, GitLab, Gitea/Forgejo and Bitbucket from a channel install.

**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-31 (FR-53); AD-1; AD-15; CFE Rule 1 + Rule 2
**Surface:** `recipes/forge/**` (new: `recipe.yaml`, `build.sh`, `build.bat`); the CFE retro surface, committed alone as
`retro(cfe): …`.
**Given** `git-pkgs/forge` v0.10.0 (2026-09-02, MIT, Go; `go 1.26.0` with `toolchain go1.26.7`; the CLI's `main` is
`./cmd/forge`, and `internal/cli.Version` defaults to `dev`)
**When** the recipe builds `./cmd/forge` from the tag archive with `compiler("go-nocgo")`, `CGO_ENABLED=0` and
`GOTOOLCHAIN=local`, and injects `-X github.com/git-pkgs/forge/internal/cli.Version=${PKG_VERSION}`
**Then** `pixi run -e local-recipes recipe-build recipes/forge` exits 0 on linux-64, and its test sees `forge version`
print `forge 0.10.0`, not `forge dev`
**And** the name `forge` is re-checked against live conda-forge `channeldata.json` before the build (CFE G74, G118); the
recipe passes `validate_recipe`, `optimize_recipe` and the CI-parity lint; the story's `retro(cfe):` commit lands a CFE
`CHANGELOG.md` semver entry; `pixi run --frozen -e pyforge-mason pyforge-mason-test` green
**Status:** done

### Story 21.3: gitgres builds green against PostgreSQL 17 from a pinned commit

As the maintainer keeping `gitgres` as a design reference,
I want a local conda recipe that builds its PostgreSQL extension and libgit2 backend against PostgreSQL 17,
So that the design can be tried in a conda environment without Docker, while nothing in the platform loads it.

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-31 (FR-53); fnd:CAP-12; AD-1; AD-15; CFE Rule 1 + Rule 2
**Surface:** `recipes/gitgres/**` (new: `recipe.yaml`, `build.sh`, and a recipe-local `conda_build_config.yaml` only if
the explicit host pins do not hold 17); the CFE retro surface, committed alone as `retro(cfe): …`.
**Given** `andrew/gitgres` (MIT) has no tag or release. Its HEAD is `eaf8743f2c137d61a75432e44e13467cad7eceaa`
(2026-03-08). `ext/` is a PGXS extension (`default_version` 0.1, requires `pgcrypto`, links OpenSSL). `backend/`
builds `gitgres-backend` and `git-remote-gitgres` against libgit2 and libpq, hard-codes `CC = cc` and has no install
target. conda-forge-pinning pins `postgresql` and `libpq` at 18.
**When** the recipe pins that commit as a dev snapshot and builds against host `postgresql >=17.11,<18`,
`libpq >=17.11,<18`, `libgit2` and `openssl`. It uses `compiler("c")` and `stdlib("c")`, builds `ext` with
`PG_CONFIG=${PREFIX}/bin/pg_config` and `make -C ext install`, and builds `backend` with `CC="${CC}"`, copying both
binaries into `${PREFIX}/bin`
**Then** `pixi run -e local-recipes recipe-build recipes/gitgres` exits 0 on linux-64. Its test initdbs a throwaway
PostgreSQL 17 cluster on a Unix socket, runs `CREATE EXTENSION gitgres CASCADE` and a query against the extension, and
sees `gitgres-backend` print its usage
**And** the rendered build and test environments resolve PostgreSQL 17, never 18; Windows is skipped
(`build.skip: win`, CFE G102); the recipe passes `validate_recipe`, `optimize_recipe` and the CI-parity lint; the story's
`retro(cfe):` commit lands a CFE `CHANGELOG.md` semver entry; `pixi run --frozen -e pyforge-mason pyforge-mason-test` green
**Status:** done

### Story 21.4: opengrep is repackaged from its release binaries as a local-only recipe

As the Warden station, which will adopt `opengrep`,
I want a local conda recipe that installs the `opengrep` release binary for each platform,
So that the scanner is a channel install, with the reason it cannot be built from source written down.

**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-31 (FR-53); AD-1; AD-15; CFE G44, G101; CFE Rule 1 + Rule 2
**Surface:** `recipes/opengrep/**` (new: `recipe.yaml`, the tag's `LICENSE` shipped in-recipe, and a test fixture rule
and file); the CFE retro surface, committed alone as `retro(cfe): …`.
**Given** `opengrep/opengrep` v1.30.0 (2026-09-07). Its COPYRIGHT grants LGPL version 2.1, so the license is
`LGPL-2.1-only`. The release ships self-contained binaries (`opengrep_manylinux_x86` and `_aarch64`,
`opengrep_osx_x86` and `_arm64`, `opengrep_windows_x86.exe`) with cosign signatures and no checksum file. A source build
is not feasible on conda-forge today: it needs OCaml 5.5.0, while conda-forge's `ocaml` tops out at 5.4.0; `dune` is not
on conda-forge; there are 69 opam dependencies and a git-URL pin to a gitlab fork branch; and 40 git submodules are
missing from GitHub archives
**When** the recipe takes one source per conda subdir (`file_name: opengrep`), per-platform and not noarch, with a
streamed sha256 per asset and no compiler, and sets `build.dynamic_linking.binary_relocation: false`
**Then** `pixi run -e local-recipes recipe-build recipes/opengrep` exits 0 on linux-64. Its test sees
`opengrep --version` report 1.30.0 and a local rule find its planted match with no network access, and the packaged
binary is byte-identical to the release asset
**And** the CFE block records `cfe-source-kind: github-release-binary`,
`cfe-on-conda-forge-status: blocked-pending-prerequisites`, and the source-build blockers in `cfe-forge-blocker-list`, so
the recipe stays local; the story's `retro(cfe):` commit lands a CFE `CHANGELOG.md` semver entry;
`pixi run --frozen -e pyforge-mason pyforge-mason-test` green
**Status:** done

### Story 21.5: pptxgenjs-plus-jsx builds green beside its pptxgenjs-plus sibling

As the Herald station, which will adopt `pptxgenjs-plus-jsx` for decks,
I want a local conda recipe for the JSX companion, next to a `pptxgenjs-plus` at the version it pins,
So that Herald gets the JSX authoring layer and its engine from one channel.

**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-31 (FR-53); AD-1; AD-15; CFE G69, G100, G103, G110; CFE Rule 1 + Rule 2
**Surface:** `recipes/pptxgenjs-plus-jsx/**` (new: `recipe.yaml`); `recipes/pptxgenjs-plus/recipe.yaml` (4.2.1 → 4.3.4);
the CFE retro surface, committed alone as `retro(cfe): …`.
**Given** `pptxgenjs-plus-jsx` 4.3.4 on npm (2026-09-24, MIT, ESM, no bin, `engines.node >=24`). It depends on
`markdown-it`, `@lofcz/mathlive` and `mathml2omml-plus`, and on `pptxgenjs-plus` at exactly 4.3.4, while
`recipes/pptxgenjs-plus` sits at 4.2.1
**When** `recipes/pptxgenjs-plus` moves to 4.3.4 (sha256 recomputed, `build.number` 0, `bin`/`engines`/`dependencies`
re-read per G110) and the JSX recipe follows the repo's canonical npm pattern for a bin-less library (the
`recipes/pptxgenjs-plus` shape: `noarch: generic`, `pnpm install --ignore-scripts`, `npm pack`, `npm install --global`,
`pnpm-licenses`, `node_modules/.bin` stripped, a Windows branch that `call`s every shim), with `nodejs >=24` as a floor
only (G103)
**Then** `pixi run -e local-recipes recipe-build recipes/pptxgenjs-plus` and
`pixi run -e local-recipes recipe-build recipes/pptxgenjs-plus-jsx` both exit 0 on linux-64, and the JSX test loads the
`.`, `./render` and `./jsx-runtime` exports under Node 24
**And** both recipes pass `validate_recipe`, `optimize_recipe` and the CI-parity lint; the story's `retro(cfe):` commit
lands a CFE `CHANGELOG.md` semver entry; `pixi run --frozen -e pyforge-mason pyforge-mason-test` green
**Status:** done


## Epic 22: Twelve recipes lose conda-recipe-manager's leaked sentinel key, and CFE's validation refuses the next one (spec-pyforge-mason CAP-32)

Minted 2026-09-28 (night) from the station Dream's entry of the same name and the operator's ruling of that night.
12 `recipes/*/recipe.yaml` files carry a YAML mapping key written as `<conda_recipe_manager.types.SentinelType object at
0x…>`, leaked by the 2026-08-16 bulk v0→v1 conversion (`20b2f459fa`) wherever a `meta.yaml` construct had no
translation. All 12 fail rattler-build's parse, and CFE's `validate_recipe` passes six of them. The two stories are
independent. Stories 22.3 and 22.4 were split from 22.1 on 2026-10-09 by two operator rulings: `ctng-compilers` waits on
rattler-build's output-graph render, `vc` on a named track feature, and 22.1 lands the other ten. **HARD boundaries:**
- Each recipe judgement goes through `conda-forge-expert` (Rule 1).
- `meta.yaml` stays beside each recipe: the feedstocks are still v0 (the local-mirror rule).
- A green render, validate and lint, and a local build where it is cheap, end Story 22.1. No feedstock, staged-recipes
  or upstream PR is opened without an explicit ask.
- Each story closes with its own `retro(cfe):` commit carrying a CFE `CHANGELOG.md` semver entry (Rule 2). Story 22.2's
  code lands in that commit, as Story 16.3's did.
- No story touches `src/shared/packages/pyforge-mason/`, `pixi.toml` or `pixi.lock`.
- 22.1 is `flag-exempt: recipe-build`; 22.2 is `flag-exempt: detector-or-gate` (`spec-feature-flag-governance` CAP-1, Q2).

### Story 22.1: The twelve recipes carrying conda-recipe-manager's sentinel key are repaired

As the fleet steward who reads `recipes/` as the local mirror of each feedstock,
I want each of the twelve `recipe.yaml` files to say in v1 what its `meta.yaml` says,
So that every one renders, validates and, where cheap, builds, instead of failing rattler-build's parse on a Python
object's repr.

**Type:** fix • **Effort:** L • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-32 (FR-54); AD-1; AD-15; CFE G20, G47, G92,
G93, G95; CFE Rule 1 + Rule 2
**Surface:** `recipes/{semgrep,boost,pyautogui,pyobjc-framework-systemconfiguration,psycopg2-yugabytedb,vc,django-pygwalker,ctng-compilers,StringZilla,lerc,amundsen-databuilder,shodan}/recipe.yaml`;
the CFE retro surface (`.claude/skills/conda-forge-expert/{CHANGELOG.md,SKILL.md,MANIFEST.yaml,config/skill-config.yaml,config/failure-catalog.yaml,tests/meta/test_recipe_yaml_parse_audit.py}`),
committed alone as `retro(cfe): …`.
**Given** each sentinel stands for one of five `meta.yaml` constructs: a commented-out key (StringZilla, pyobjc-framework-systemconfiguration,
lerc); a test with only `requires:` left (semgrep, django-pygwalker, amundsen-databuilder); an `imports:` list split from
its key (psycopg2-yugabytedb); `test.requires` orphaned at the top level (pyautogui, shodan); or jinja control flow in
test commands (boost, ctng-compilers, vc)
**When** each sentinel is replaced by that construct's v1 form, and the conversion defects found beside it are fixed
(the bare `python ${{ python_min }}` host specs, pyobjc's `name.replace(...)`, boost's loops and context lists,
ctng-compilers' output-level `run_exports`, vc's `run_exports` shape)
**Then** `grep -rl 'object at 0x' recipes/ --include=recipe.yaml` finds only `recipes/ctng-compilers/recipe.yaml`
(Story 22.3) and `recipes/vc/recipe.yaml` (Story 22.4), and each of the ten files renders with
`rattler-build build --render-only` on a platform it builds and passes `validate_recipe` and the CI-parity lint
**And** shodan, django-pygwalker, amundsen-databuilder, lerc, StringZilla, psycopg2-yugabytedb and pyautogui build on
linux-64, with a test env that cannot solve recorded per G95; semgrep, pyobjc-framework-systemconfiguration and boost
are render, validate and lint only; `meta.yaml` stays; the story's `retro(cfe):` commit adds the gotcha and a corpus
meta-test that reds any `recipe.yaml` under `recipes/` (recursively) carrying a non-string key or an object repr, with
one allowlisted leak per split story, keyed by file and location; `pixi run --frozen -e pyforge-mason pyforge-mason-test`
green
**Split 2026-10-09 (two operator rulings):** 22.1 lands for ten recipes; `ctng-compilers` moves to Story 22.3 and `vc`
to Story 22.4. 22.1's corpus check allowlists each of those two leaks by file and location until its story removes the
entry.
**Status:** done

### Story 22.2: CFE's validation reds a recipe with a non-string key or a Python object repr

As a recipe author whose next v0→v1 conversion might leak the same way,
I want `validate_recipe` to refuse a `recipe.yaml` whose parsed tree holds a non-string mapping key or a Python object's
repr,
So that the leak fails at the first gate, instead of passing CFE's validation and failing rattler-build's parse.

**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-32 (FR-54); AD-1; AD-15; CFE Rule 1 + Rule 2
**Surface:** `.claude/skills/conda-forge-expert/scripts/validate_recipe.py` (a tree walk in `validate_recipe_yaml`),
`.claude/skills/conda-forge-expert/tests/unit/test_validate_recipe.py`, fixtures under
`.claude/skills/conda-forge-expert/tests/fixtures/recipes/`, and the CFE version carriers, all in one `retro(cfe): …`
commit.
**Given** `validate_recipe` today passes a `recipe.yaml` whose key is `<conda_recipe_manager.types.SentinelType object at
0x…>` everywhere but the top level, because PyYAML reads it as a plain string
**When** `validate_recipe_yaml` walks the parsed tree and reports an error for every non-string mapping key, and for every
key or whole scalar that matches a Python object repr (`<dotted.Name object at 0x…>`), naming its path
**Then** `validate_recipe` exits non-zero on fixtures with a sentinel key (nested, not top-level), an int key and a
whole-scalar repr value, and exits 0 on a clean fixture and on one whose `about.description` prose only mentions an
object repr
**And** `mason recipe validate` gains the check with no Mason change (it runs CFE's script by subprocess); the story's
`retro(cfe):` commit lands a CFE `CHANGELOG.md` semver entry; `pixi run --frozen -e pyforge-mason pyforge-mason-test`
green
**Status:** done

### Story 22.3: ctng-compilers loses its sentinel key once rattler-build renders its output graph

As the fleet steward who reads `recipes/` as the local mirror of each feedstock,
I want `recipes/ctng-compilers/recipe.yaml` to say in v1 what its `meta.yaml` says, as the ten Story 22.1 landed do,
So that ctng-compilers' converter-leaked sentinel is gone and 22.1's corpus check loses its `ctng-compilers` allowlist
entry.

**Type:** fix • **Effort:** M • **Deps:** S-22.1 • **FR/AD:** spec-pyforge-mason CAP-32 (FR-54); AD-1; AD-15; CFE G93, G95,
G121; CFE Rule 1 + Rule 2
**Surface:** `recipes/ctng-compilers/recipe.yaml`; `.claude/skills/conda-forge-expert/tests/meta/test_recipe_yaml_parse_audit.py`
(the allowlist entry goes) and the CFE version carriers, committed alone as `retro(cfe): …`.
**Blocked:** `rattler-build build --render-only` 0.76.1 (`.ci_support/linux64.yaml` plus the local pinning) exits 1 with
`Cycle detected in recipe outputs` across the gcc stack once the sentinel and the output-level `run_exports` are
repaired. rattler-build #2531 (closed 2026-07-03, fix in 0.76.1) does not cover this case. The story unblocks when a
rattler-build release renders the repaired file, or a feedstock-faithful variant set does; the operator flips it.
**Given** the 22.1 run's draft repair (the `gxx_impl` test's two nested `if:` blocks, the output-level `run_exports` moved
under `requirements`, the context the render asks for), kept in the history of `dispatch/pyforge-mason/22.1`
**When** a rattler-build release or a variant set renders the gcc output graph
**Then** `grep -rl 'object at 0x' recipes/ --include=recipe.yaml` no longer lists `recipes/ctng-compilers/recipe.yaml`, and
the file renders on linux-64 with at least one output, passes `validate_recipe` and the CI-parity lint, and its repaired
test says what `meta.yaml` says
**And** the allowlist entry for `recipes/ctng-compilers/recipe.yaml` leaves 22.1's corpus check, which then passes with no
`ctng-compilers` entry; `meta.yaml` stays; the story's `retro(cfe):` commit lands a CFE `CHANGELOG.md` semver entry;
`pixi run --frozen -e pyforge-mason pyforge-mason-test` green
**Status:** blocked

### Story 22.4: vc loses its sentinel key once rattler-build can emit its vc14 track feature

As the fleet steward who reads `recipes/` as the local mirror of each feedstock,
I want `recipes/vc/recipe.yaml` to say in v1 what its `meta.yaml` says, as the other ten now do,
So that vc's converter-leaked sentinel is gone and 22.1's corpus check loses its `vc` allowlist entry.

**Type:** fix • **Effort:** M • **Deps:** S-22.1 • **FR/AD:** spec-pyforge-mason CAP-32 (FR-54); AD-1; AD-15; CFE G93, G94,
G121; CFE Rule 1 + Rule 2
**Surface:** `recipes/vc/` (`recipe.yaml`, plus the feedstock's `vc_repack.py`, `activate.bat`, `LICENSE.TXT` and
`conda_build_config.yaml`); `.claude/skills/conda-forge-expert/tests/meta/test_recipe_yaml_parse_audit.py` (the
allowlist entry goes) and the CFE version carriers, committed alone as `retro(cfe): …`.
**Blocked:** `meta.yaml` gives the `vc`, `vs<year>_<platform>` and `vs_<platform>` outputs `track_features: [vc14]`, one
feature they share.
rattler-build 0.76.1 rejects `build.track_features`, and `build.variant.down_prioritize_variant` writes a per-package
`<name>-p-0` instead. The story unblocks when a rattler-build release can emit a named track feature; the operator flips
it.
**Given** the 22.1 run's draft port (staging output `vc-extract`, `vc_repack.py` script calls, three `for %%D` DLL blocks),
kept in the history of `dispatch/pyforge-mason/22.1`, and the 22.1 review's findings on it
**When** a rattler-build release can emit `track_features: [vc14]`
**Then** `grep -rl 'object at 0x' recipes/ --include=recipe.yaml` no longer finds `recipes/vc/recipe.yaml`, and the file
renders on win-64 with at least one output for each of the feedstock's five variant entries (VS 2026 win-64 and
win-arm64, VS 2022 win-64 and win-arm64, VS 2019 win-64) read from `conda_build_config.yaml`, not from `context`; it passes
`validate_recipe` and the CI-parity lint; every output that runs `python` declares it; every `vsver` / `vsyear`
comparison converts with `| int`; and the `vc`, `vs<year>_<platform>` and `vs_<platform>` packages carry
`track_features: vc14`
**And** the allowlist entry for `recipes/vc/recipe.yaml` leaves 22.1's corpus check; `meta.yaml` stays; the story's
`retro(cfe):` commit lands a CFE `CHANGELOG.md` semver entry; `pixi run --frozen -e pyforge-mason pyforge-mason-test` green
**Status:** blocked

## Epic 23: CFE's generator asks instead of guessing, a mismatched copyleft licence is refused, and a negative corpus keeps each check honest (spec-pyforge-mason CAP-33)

Minted 2026-09-29 from the station Dream's entry of the same name and the operator's ruling of that day. A
capability-by-capability comparison found that Mason and CFE already do almost everything `OT-FT-CDO/auto-recipe`
does, so auto-recipe retires, and the three things they lack come into CFE: a Decided/Ambiguous contract, a
licence-semantics check and a negative corpus. The operator owns that GitHub org, so code may be ported from
`auto-recipe@8b53eda`, with a provenance line in each file that carries ported code. The stories run in order: 23.2 uses
23.1's check, and 23.3 pins 23.1's and 22.2's refusals. **HARD boundaries:**
- Each story goes through `conda-forge-expert` (Rule 1).
- Each story's code, tests, fixtures, `CHANGELOG.md` entry and version carriers land in its own `retro(cfe):` commit
  (Rule 2; the Story 16.3 and 22.2 path).
- No story touches `src/shared/packages/pyforge-mason/`, `pixi.toml` or `pixi.lock`, and none edits `recipes/**`.
- No staged-recipes, feedstock or upstream PR is opened.
- The unattended trigger layer (issue to draft PR, PR watcher, LLM fix loop) and the MCP `generate_recipe_from_pypi`
  grayskull path are out of scope.
- 23.1 and 23.3 are `flag-exempt: detector-or-gate`; 23.2 is a fix and carries no flag (`spec-feature-flag-governance`
  CAP-1, Q1/Q2).

### Story 23.1: CFE refuses a copyleft -only licence whose LICENSE grants any later version

As a recipe author declaring a GPL-family licence,
I want CFE to catch an `-only` identifier whose LICENSE text grants "any later version",
So that a valid but wrong SPDX identifier does not ship as package metadata.

**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-33 (FR-55); AD-1; AD-15; CFE Rule 1 + Rule 2
**Surface:** `.claude/skills/conda-forge-expert/scripts/license-checker.py` (a pure `check_license_semantics(declared,
source_dir)` function, called from the existing `--check-source` path), `tests/unit/` for it, fixtures under
`tests/fixtures/`, and the CFE version carriers, all in one `retro(cfe): …` commit.
**Given** `license-checker.py --check-source` today checks only that the licence file exists, and both `GPL-3.0-only` and
`GPL-3.0-or-later` are valid SPDX, so no CFE check can tell a wrong one from a right one
**When** the check reads every `LICENSE*`, `LICENCE*` and `COPYING*` file in the source directory for "any later
version" and compares it with a GPL, LGPL, AGPL or GFDL declared identifier
**Then** `--check-source` exits non-zero on a `GPL-3.0-only` fixture whose LICENSE says "any later version" and names
`GPL-3.0-or-later`; exits 0 on the matching `-or-later` fixture; reports a skip, not a pass, for a GPL `-only` fixture
whose LICENSE says neither; skips an MIT fixture; and exits non-zero when `license_file` is missing from the source
directory (today it prints `[ERROR]` and exits 0)
**And** the function carries a provenance line naming `auto-recipe@8b53eda` `verify/checks.py`; removing the comparison
makes the mismatch fixture's test fail; the story's `retro(cfe):` commit lands a CFE `CHANGELOG.md` semver entry;
`pixi run --frozen -e pyforge-mason pyforge-mason-test` green
**Status:** done

### Story 23.2: CFE's recipe generator asks instead of guessing

As a recipe author generating a recipe from PyPI,
I want `recipe-generator.py` to tell me which choices it could not settle, with the options and the default it took,
So that a guess becomes a question I answer, instead of a plausible wrong value in a recipe.

**Type:** fix • **Effort:** M • **Deps:** S-23.1 • **FR/AD:** spec-pyforge-mason CAP-33 (FR-55); AD-1; AD-15; CFE Rule 1 + Rule 2; CFE Operating Principle 1
**Surface:** `.claude/skills/conda-forge-expert/scripts/recipe-generator.py` (a small Decided/Ambiguous type and the six
decision points on the v1 PyPI path, including the maturin route), `tests/unit/test_recipe_generator.py`, fixture sdists
under `tests/fixtures/`, and the CFE version carriers, all in one `retro(cfe): …` commit.
**Given** the generator chooses silently at six points: `determine_build_backend` returns `setuptools` when nothing
matches; `_extract_import_name_from_sdist` returns an empty string when ambiguous and the caller falls back to the
distribution name; `_can_noarch_python` decides from classifiers when the sdist is unavailable; `_resolve_license` takes
the first matching classifier or ends at `REPLACE_LICENSE`; `license_file` defaults to `LICENSE`; and
`_resolve_python_min` uses the floor when `python_requires` does not parse
**When** each point returns a decided value or a question carrying its options and default, the licence decision also
calls 23.1's check on the cached sdist, and the run prints the questions and writes them into the recipe's bottom
`# CFE comments` block
**Then** a fixture with no `[build-system]` table, two top-level packages, no licence metadata and an unparseable
`python_requires` lists one question per point, writes them into the CFE block, and exits 0; with `--strict` it exits
non-zero and writes no recipe; a fully resolvable fixture lists no questions and writes the same recipe as before
**And** the Decided/Ambiguous type carries a provenance line naming `auto-recipe@8b53eda` `decisions/base.py`; the
default run keeps exit 0, so `mason recipe new` and `cfe.generate_recipe` need no change (AD-1); the story's
`retro(cfe):` commit lands a CFE `CHANGELOG.md` semver entry; `pixi run --frozen -e pyforge-mason pyforge-mason-test`
green
**Status:** done

### Story 23.3: A negative corpus proves each CFE check keeps rejecting its defect

As the maintainer of CFE's checks,
I want a corpus of recipes that must stay rejected, each tied to the rule that rejects it,
So that a check which stops firing turns a test red instead of passing silently.

**Type:** feature • **Effort:** S • **Deps:** S-23.1, S-22.2 • **FR/AD:** spec-pyforge-mason CAP-33 (FR-55); AD-1; AD-15; CFE Rule 1 + Rule 2
**Surface:** fixtures under `.claude/skills/conda-forge-expert/tests/fixtures/negative/` with a `README`,
`tests/unit/test_negative_corpus.py`, a native `recipe_optimizer.py` check (next free code, `SEL-005`) only if nothing
offline rejects skip under noarch, and the CFE version carriers, all in one `retro(cfe): …` commit.
**Given** CFE has one negative fixture (`tests/fixtures/recipes/v1-broken`), and auto-recipe's `tests/negative/` holds
two grayskull outputs carrying three defects that passed conda-forge's linter: skip under `noarch: python`, a scalar
`python_version` test matrix, and `GPL-3.0-only` for an or-later LICENSE
**When** the two fixtures are ported, CFE's own known-bad shapes are added (the conda-recipe-manager sentinel key from
22.2, a compiler without `stdlib`), and each fixture's test asserts the specific rule that rejects it (for example
`TEST-002`, `STD-001`, 23.1's licence check, 22.2's repr check)
**Then** every fixture is rejected by its named rule, and a parametrized test fails for any fixture that passes every
check; if only conda-smithy's external lint rejects skip under noarch, a native `SEL-005` check is added so the corpus
runs offline
**And** the README says the fixtures must never be "fixed" and names `auto-recipe@8b53eda` `tests/negative` as the source
of the ported two; removing any one check makes its fixture's test fail; the story's `retro(cfe):` commit lands a CFE
`CHANGELOG.md` semver entry; `pixi run --frozen -e pyforge-mason pyforge-mason-test` green
**Status:** done

## Epic 24: The CFE host-gate tests give the same verdict in any developer shell (spec-pyforge-mason CAP-34)

Minted 2026-09-29 from the station Dream's entry of the same name and the operator's ruling of that day. A local
`pr-preflight` failed one CFE test that CI passed, because the credential host gate derives its allowlist from every
`*_BASE_URL` var the shell exports, and a Claude Code shell exports `ANTHROPIC_BASE_URL`. The fix was already implemented
(CFE v8.91.1, PR #1669) when the operator ruled that it take the whole chain before it merges, so the epic's one story
is minted at `done` and lands with this chain. **HARD boundaries:**
- The story goes through `conda-forge-expert` (Rule 1).
- Its code, tests, `CHANGELOG.md` entry and version carriers land in one `retro(cfe):` commit (Rule 2; the Story 16.3
  and 22.2 path).
- It changes no runtime behaviour: `_http.py` and `inventory_channel.py` are untouched.
- It touches no `src/shared/packages/pyforge-mason/`, `pixi.toml`, `pixi.lock` or `recipes/**` file.
- 24.1 is a fix and carries no flag (`spec-feature-flag-governance` CAP-1, Q1).

### Story 24.1: CFE's host-gate tests pass in any developer shell

As a maintainer running `pr-preflight` from an agent or enterprise shell,
I want the CFE host-gate tests to ignore the mirror and tool env vars my shell exports,
So that a test CI passes does not fail locally and block my push.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-34 (FR-56); AD-1; AD-15; CFE Rule 1 + Rule 2
**Surface:** `.claude/skills/conda-forge-expert/tests/conftest.py` (a shared, opt-in `clean_mirror_env` fixture), the six
host-gate test modules that opt into it, a new `tests/unit/test_clean_mirror_env.py`, SKILL.md's host-gate constraint,
and the CFE version carriers, all in one `retro(cfe): …` commit.
**Given** `_http._configured_enterprise_hosts()`, `inventory_channel._fallback_configured_enterprise_hosts()` and
`dependency-checker.py`'s `_auth_headers` derive their allowlist from every set `*_BASE_URL` var plus npm's registry
vars, and only one of the six test modules that exercise them cleared all of those vars
**When** a shared fixture removes every `*_BASE_URL` and each name in `_http._EXTRA_MIRROR_ENV_VARS` before each
host-gate test, and each of those modules opts in
**Then** the seven affected test modules pass with `ANTHROPIC_BASE_URL` set and without it, and `pr-preflight` exits 0
from a shell that exports it
**And** a regression test plants stray vars before the fixture runs and fails if they survive; with the fixture
disabled, it fails along with the originally failing test; the `retro(cfe):` commit lands a CFE `CHANGELOG.md` semver
entry (v8.91.1); `pixi run --frozen -e pyforge-mason pyforge-mason-test` green
**Status:** done

## Epic 25: The feedstock refresh campaign is Mason's: every feedstock rxm7706 can modify has a local recipe at its published version (spec-pyforge-mason CAP-35)

Minted 2026-09-29 (evening) from the station Dream's entry of the same name and the operator's ruling of that day.
`docs/specs/` retires (`spec-one-chain-per-station:CAP-11`), and its one unfinished effort, the two-track feedstock
refresh in `_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-pyforge-mason/feedstock-refresh.md`, joins this chain as one story per track. The two stories are independent.
Their scope counts date from 2026-06-19, so each story re-counts live first. **HARD boundaries:**
- Every recipe judgement goes through `conda-forge-expert` (Rule 1), including G53 (re-merge co-maintainers) and G96 (a
  bump's dependency authority is the feedstock).
- A green local build (or a recorded G95 test block) ends each recipe. No feedstock or staged-recipes PR is opened
  without an explicit ask (Rule 3: submission is a separate story).
- `meta.yaml` stays beside a recipe whose feedstock is still v0 (the local-mirror rule).
- Each story closes with its own `retro(cfe):` commit carrying a CFE `CHANGELOG.md` semver entry (Rule 2).
- No story touches `src/shared/packages/pyforge-mason/`, `pixi.toml` or `pixi.lock`.
- Both stories are `flag-exempt: recipe-build`.

Story 25.3 was added 2026-10-09, on the operator's ruling of that day: mint a driver story so Story 25.2 can continue.
Story 25.1 drove its refresh with scripts that were never committed. Story 25.2 stopped `blocked` after Wave A because
the repo has no batch driver. Story 25.3 adds that driver to conda-forge-expert, and Story 25.2 now depends on it.
Story 25.3 carries two dated exceptions to the boundaries above:
- It adds one task table to `pixi.toml` (the CFE three-place rule) and changes nothing else there. No dependency
  moves, so `pixi.lock` stays put and `environment.yaml` regenerates byte-identical.
- It edits no `recipes/**` file: the driver runs only on fixture trees in this story.

It is `flag-exempt: recipe-build`. Everything the driver does with recipes stays local (operator requirement,
2026-10-09): no `git push`, `gh pr create`, `gh repo fork` or `gh api` write, no `mason recipe submit` or
`mason package ship`, and no CFE `submit_pr` or `prepare_submission_branch`. It reads feedstocks only, and writes only
under `recipes/` and its own report directory.

A second operator ruling the same day: Story 25.2's first wave runs the new driver over the recipes Story 25.1's
landing damaged, to repair them. So Story 25.3 also gains a `--repair` mode, and Story 25.2 gains a Wave 0 that runs it
before any Track B wave. Wave 0 is the one place Story 25.2 touches Track A's sole-maintainer recipes.

A third operator ruling, 2026-10-09 (night), the option "Land 25.2 now, split rest": "Re-scope 25.2 to Wave 0 + the
pilots (14 leftovers recorded needs-review with reasons) and land it, so the repairs reach main. Mint 25.4+ for
Track B in batch stories, each small enough for one dispatch." Story 25.2 is re-scoped (the note under it), and nine
stories are added:
- Story 25.4 takes Wave 0's 14 leftovers. It is a fix and carries no flag.
- Stories 25.5 to 25.12 split the 92 v1-refresh recipes 25.2 did not refresh into eight batches of 11 or 12, each
  recipe named. Each batch is one Track B wave through Story 25.3's driver and one dispatch. They are
  `flag-exempt: recipe-build`.

All nine depend on S-25.3 only and touch disjoint recipe directories, so they can run in any order. The HARD
boundaries above hold for each. Each closes with its own `retro(cfe):` commit. Those commits all move the CFE version
carriers, so a story that lands after another one's retro takes the next version when it merges `main`, as Stories
21.1 to 21.5 did (v8.93.1 to v8.93.5). The 20 co-maintained feedstocks with no local mirror (Wave F) stay a recorded
deferral, not a story, until the operator answers `_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-pyforge-mason/feedstock-refresh.md` Track B Q2 (`<create_missing>`).

A fourth operator ruling, 2026-10-09 (night, later), answers Q2 for Wave F: "create them". Wave A's 20
no-local-recipe names turn out to come from four feedstocks, not 20. That is what the atlas's `packages.feedstock_name`
and conda-forge's `feedstock-outputs` registry say, and `conda-forge/<name>-feedstock` returns 404 for each of the 18:
- `dbt-snowflake` and `zxing-cpp-python` are feedstocks with no local recipe. **Story 25.13** mirrors them.
- The 16 `dbgpt-*` are outputs of `db-gpt-feedstock`, and `langflow-base` and `langflow-sdk` of `langflow-feedstock`.
  Both feedstocks already have their local mirror, `recipes/db-gpt` and `recipes/langflow`. Wave A matched packages to
  directories by name, so it missed them (Track B landmine 11).
- A standalone `recipes/<output>/` for one of the 18 would mirror no feedstock, and could never be submitted. It
  would also shadow the multi-output build in the shared local channel. No repo check refuses such a duplicate.
  `main` already carries six directories that declare `langflow-suite`'s eight outputs, at two versions.
- So **Story 25.14** creates no directory. It brings each of the 18 to its published version in its feedstock's own
  mirror. With them come the four `lfx-*` bundles, which Wave A misread as ahead from those duplicate directories.

Story 25.13 has no dependency. Story 25.14 depends on S-25.7, which refreshes `recipes/langflow`, and on S-25.13,
because it closes Wave F's deferral. Both are `flag-exempt: recipe-build`, keep the HARD boundaries above, and close
with their own `retro(cfe):` commit. The same read found Story 25.9's `zxing-cpp` row stale. conda-forge repurposed
`zxing-cpp-feedstock` from the Python bindings to the C++ library on 2026-09-08, so Story 25.9 re-mirrors it rather
than bumping the bindings (the note under Story 25.9). Two choices go back to the operator, as open questions on Story
25.14's spec:
- whether "create them" meant 20 standalone directories (recommended: no);
- whether to retire the duplicate directories `recipes/lfx`, `recipes/lfx-arxiv`, `recipes/lfx-docling`,
  `recipes/lfx-duckduckgo`, `recipes/lfx-ibm` and `recipes/dbt` (recommended: yes, in a fix story of their own).

Two more operator rulings, 2026-10-09 (night, latest), answer both questions:
- On Wave F's 18 output packages, "Yes, inside the mirrors". Stories 25.13 and 25.14 stand, and no standalone
  directory is created.
- On the duplicate directories, "Retire in a fix story": "Mint a mason fix story that removes the six duplicate dirs
  (folded into recipes/langflow and recipes/dbt-core) and drops recipes/lfx from 25.7's batch."

**Story 25.15** is that fix. Before scoping it, the mint read conda-forge's `feedstock-outputs` registry, the atlas
and the feedstock repos:
- The five `lfx*` copies mirror no feedstock. The registry gives every name they declare to `langflow`, and
  `conda-forge/<dir>-feedstock` is a 404 for all five.
- `recipes/dbt` is different. `conda-forge/dbt-feedstock` exists and publishes `dbt-core`, and `recipes/dbt` is its
  `recipes/<feedstock>/` mirror; its CFE block names that feedstock.

So Story 25.15 retires five directories and keeps `recipes/dbt`. It sends the `recipes/dbt`/`recipes/dbt-core` pair
back to the operator as its open question 1. The same read found three dbt adapter recipes whose `recipe.yaml` is
`dbt-core`'s (its open question 2).

The rulings move two other stories:
- Story 25.7's batch drops `recipes/lfx`, so it holds 10 recipes, and the eight batches hold 91 of the 92.
  `recipes/langflow` still builds `lfx`, so Story 25.7's refresh of the suite still moves it.
- Story 25.14 gains S-25.15 as a dependency. Its bundle moves and its duplicate inventory then read a tree in which
  `recipes/langflow` alone declares each `langflow-suite` output.

Story 25.15 depends on no batch. It is a fix and carries no flag. It keeps the HARD boundaries above, and closes with
its own `retro(cfe):` commit.

Two more operator rulings of 2026-10-09 answer Story 25.15's open questions (recorded 2026-10-10):
- On which directory mirrors `dbt-feedstock`, "Retire recipes/dbt-core": "Keep recipes/dbt as the dbt-feedstock
  mirror, retire recipes/dbt-core, and re-point batch 25.5's dbt-core row to recipes/dbt. Added to Story 25.15."
- On the three dbt adapter recipes, "Fix in a story": "Mint a mason fix story that re-mirrors the three adapter
  recipes from dbt-bigquery/postgres/redshift-feedstock (dbt-bigquery-feedstock is now v1 at 1.12.1), and correct
  batch 25.5's table."

So Story 25.15 now retires six directories, `recipes/dbt-core` into `recipes/dbt` among them. It also restores the
feedstock patch file that `recipes/dbt` lists and lacks, so the survivor builds. Its title changes. Its ledger key keeps
the mint slug, because `sprint-ledger-sync` restores a key the feed drops and only a fold's re-key map moves one.

**Story 25.16** is the new fix. A live read of the three adapters' own feedstocks found `dbt-bigquery` v1 at 1.12.1
(since 2026-09-19), `dbt-postgres` v0 at 1.11.0 and `dbt-redshift` v0 at 1.11.1. Each local `recipe.yaml` holds
`dbt-core`'s recipe instead, so Story 25.16 re-mirrors all three, keeping the two v0 feedstocks' `meta.yaml`. It has no
dependency: each adapter's build resolves `dbt-core` from conda-forge into an isolated output directory, so retiring
`recipes/dbt-core` changes none of its inputs. Story 25.15's one-declarer check allows the three until 25.16 lands.

The rulings move two other stories, and the same live read corrects a third:
- Story 25.5 drops `dbt-bigquery` and refreshes `recipes/dbt` where it named `dbt-core`. It holds 11 recipes, and the
  eight batches hold 90 of the 92: `recipes/lfx` retires, and `recipes/dbt-bigquery` is Story 25.16's. Story 25.5 gains
  S-25.15 as a dependency, because Story 25.15 writes `recipes/dbt` first.
- Story 25.13's boundary line names the new owners of the dbt directories.
- Story 25.7 kept "three patches" for `recipes/langflow`. `langflow-feedstock` replaced its five patches with
  `patch_deps.py` on 2026-09-25 (PR #21), so Story 25.7 re-mirrors the suite with that script (mirror first).

Story 25.16 is a fix and carries no flag. It keeps the HARD boundaries above, and closes with its own `retro(cfe):`
commit.

### Story 25.1: Track A's Wave H refreshes the sole-maintainer recipes the first waves missed

As the maintainer of the sole-maintainer feedstocks,
I want every local recipe behind one of them at its feedstock's published version,
So that the local mirror is a faithful, buildable copy of what conda-forge ships.

**Type:** feature • **Effort:** L • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-35 (FR-57); AD-1; AD-15; CFE Rule 1 +
Rule 2 + Rule 3 • `flag-exempt: recipe-build`
**Surface:** `recipes/<name>/` for each sole-maintainer feedstock in the live scope; the CFE retro surface, committed alone
as `retro(cfe): …`.
**Given** Track A shipped Waves B to F on 2026-06-21 for the 252 recipes then behind, and was reopened for Wave H (179
recipes the behind-only scope missed: v0-to-v1 migrations and missing mirrors), then paused
**When** the story re-counts the sole-maintainer scope live from the atlas, and regenerates each recipe in it through CFE
with diff-apply, folding in platform expansion where the recipe is compiled
**Then** every recipe in the live scope is at its feedstock's published version, and passes `validate_recipe`,
`optimize_recipe` and the CI-parity lint, with a local build on linux-64 or a recorded G95 test block
**And** the live count and the per-bucket results are recorded in the story spec; commits go per bucket through the
story's PR; the `retro(cfe):` commit lands a CFE `CHANGELOG.md` semver entry; `pixi run --frozen -e pyforge-mason
pyforge-mason-test` green
**Note 2026-11-05 (EGM audit MAS-D-F3):** CFE diff-apply and platform expansion left CAP-35 by the operator's ruling of 2026-11-01 and were never run; the When above is history.
**Status:** done

### Story 25.2: Track B refreshes the co-maintained recipes and keeps every other maintainer's work

As a co-maintainer of 232 conda-forge feedstocks,
I want each co-maintained local recipe at its feedstock's published version, with a mirror where none exists,
So that the local tree covers every feedstock I can modify without overriding another maintainer's choices.

**Type:** feature • **Effort:** L • **Deps:** S-25.3 • **FR/AD:** spec-pyforge-mason CAP-35 (FR-57); AD-1; AD-15; CFE Rule 1 +
Rule 2 + Rule 3; CFE G53 • `flag-exempt: recipe-build`
**Deps note (2026-10-09):** Story 25.2 stopped `blocked` after Wave A. It queued 96 v1-refresh recipes, and its pilot
through CFE's autotick failed on `recipes/billiard` (no `context.name`). Its waves now run through Story 25.3's driver.
This line is set on `main`'s `epics.md`. The 25.2 story spec on `dispatch/pyforge-mason/25.2` is not edited: it takes
the dependency when it next merges `main`. As for 25.3, all of 25.2's recipe work stays local. No `git push`,
`gh pr create`, `gh repo fork` or `gh api` write, no `mason recipe submit` or `mason package ship`, and no CFE
`submit_pr` or `prepare_submission_branch` reaches conda-forge, a feedstock or staged-recipes.
**Wave 0 (2026-10-09, operator ruling: repair 25.1's landing).** Before any Track B wave, the story runs Story 25.3's
`refresh-wave --repair` over the recipes Story 25.1's landing (`f1402da5d4`) damaged. Scope:
- the 56 `recipe.yaml` files in that landing that carry a hashed `files.pythonhosted.org` URL (52 introduced by 25.1;
  55 still hashed on `main` today);
- the 78 whose diff re-indented list items (76 of them now fire FMT-001);
- `recipes/wasmtime-py`, whose `meta.yaml` sits hidden as `.meta.yaml.wave_h_hold` although its feedstock is still v0.

The three sets overlap, so this is 79 recipes, all Track A's. Wave 0 is the one place this story touches a
sole-maintainer recipe; the branch spec's "do not touch a sole-maintainer recipe" line yields for Wave 0 only.

Procedure and outcome:
- Wave 0 writes its manifest from that selection rule, runs a dry-run, records the planned repairs in the story spec,
  then runs `--apply --gates`.
- Each recipe ends `repaired`, `already-clean` or `needs-review`, with the reason recorded. The repairs change neither
  version nor build number, and no rebuild is needed: the source bytes and the parsed recipe are unchanged.
- The other 46 hashed URLs elsewhere in `recipes/` are outside Wave 0.
- Wave 0 is local only, like every wave: no push, PR, fork, issue or comment outside `rxm7706/local-recipes`.

**Re-scope (2026-10-09, night; operator ruling "Land 25.2 now, split rest").** Story 25.2 lands with what its three
passes on `dispatch/pyforge-mason/25.2` did, and the rest of Track B moves to Stories 25.4 to 25.12. This note narrows
the Surface, Given, When, Then and And lines below; where they differ, this note holds. Story 25.2 now covers:
- **Wave A, discovery.** The story spec records the live counts: 288 co-maintained feedstocks, 268 with a local recipe
  and 20 without. Buckets: 96 v1-refresh, 162 v1-current, 8 v1-ahead, 2 other-non-pep440 and 20 no-local-recipe.
- **Wave 0.** The run's manifest, written from the selection rule above, holds 78 recipes (79 was this note's
  estimate). Each ends `repaired` (62), `already-clean` (2), `needs-review` (10) or `failed` (4), with the driver's
  reason recorded in the story spec. The 14 leftovers are an accepted outcome of this story; Story 25.4 takes them.
- **The four Track B pilots it refreshed**, each built green on linux-64 with its gate results recorded:
  `assemblyai` 1.0.0 → 1.3.0, `bmad-method` 6.12.0 → 6.12.1, `cron-descriptor` 2.1.0 → 2.1.1 and `cssselect2` 0.9.0 →
  0.10.1. The last two keep their v0 feedstock's `meta.yaml` (C1). The story spec records the G53 audit for all four.
- **Its closing `retro(cfe):` commit**, with a CFE `CHANGELOG.md` semver entry (Rule 2).

What moves out of Story 25.2:
- The other 92 v1-refresh recipes go to Stories 25.5 to 25.12. Story 25.5 takes the six its dry-runs left
  `needs-review`: `airflow-code-editor`, `avro`, `azure-monitor-opentelemetry-exporter`, `azure-storage-file-share`,
  `billiard` and `cachetools`.
- The 20 no-local-recipe feedstocks (Wave F) stay a recorded deferral until the operator answers Track B's Q2. A
  mint-time read finds 18 of them declared as outputs of existing recipes, which Wave A's mapping did not resolve: the
  16 `dbgpt-*` of `recipes/db-gpt`, and `langflow-base` and `langflow-sdk` of `recipes/langflow`. That leaves
  `dbt-snowflake` and `zxing-cpp-python`.
- v1-current (162), v1-ahead (8) and other-non-pep440 (2) need no refresh.

This note does not edit the branch's story spec, which picks the re-scope up when it next merges `main`, as with the
Deps note. That spec's four `deferred:` rows map onto the split:
- the 14 Wave 0 leftovers → Story 25.4;
- `billiard` and `cachetools` → Story 25.5;
- the v1-refresh queue → Stories 25.5 to 25.12;
- the 20 missing mirrors → the Wave F deferral.

25.2's acceptance now comes to five things: the Wave A counts; Wave 0's per-recipe outcomes; the four pilots at their
published version, with gates, a linux-64 build and the G53 audit; the `retro(cfe):` commit; and
`pixi run --frozen -e pyforge-mason pyforge-mason-test` green. Its ledger key stays, under Epic 25.

**Surface:** `recipes/<name>/` for each co-maintained feedstock in the live scope, including new mirrors, and Wave 0's
79 recipes; the CFE retro surface, committed alone as `retro(cfe): …`.
**Given** Track B was scoped on 2026-06-19 (232 co-maintained feedstocks, 190 with a local recipe and 42 without) and never
started
**When** the story re-counts the co-maintained scope live from the atlas, regenerates each existing recipe through CFE with
diff-apply, and pulls and authors a local mirror for each feedstock without one
**Then** every recipe in the live scope is at its feedstock's published version, passes `validate_recipe`,
`optimize_recipe` and the CI-parity lint, and builds on linux-64 or records a G95 test block; every recipe's
`recipe-maintainers` list is a superset of the deployed feedstock's (G53)
**And** a deliberate maintainer choice (an intentional pin, a platform exclusion) is kept and noted in the recipe's CFE
comments block rather than overridden; the live count and the per-bucket results are recorded in the story spec; the
`retro(cfe):` commit lands a CFE `CHANGELOG.md` semver entry; `pixi run --frozen -e pyforge-mason pyforge-mason-test` green
**Note 2026-11-05 (EGM audit MAS-D-F3):** CFE diff-apply and platform expansion left CAP-35 by the operator's ruling of 2026-11-01 and were never run; the When above is history.
**Status:** done

### Story 25.3: CFE gains a tracked bulk recipe-refresh driver that the refresh waves run through

As the operator running the feedstock refresh waves,
I want one tracked conda-forge-expert driver that refreshes a wave of recipes from a manifest,
So that Track B can continue, and no wave depends on a script that was never committed.

**Type:** feature • **Effort:** L • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-35 (FR-57), CAP-20, CAP-23 (no new
CAP, so no FR moves); AD-1; AD-15; CFE Rule 1 + Rule 2; CFE G52, G53, G92, G95, G96, G113 • `flag-exempt: recipe-build`
**Surface:**
- The CFE surface, in one `retro(cfe): …` commit:
  - `.claude/skills/conda-forge-expert/scripts/refresh_wave.py` (new);
  - `.claude/scripts/conda-forge-expert/refresh_wave.py` (new wrapper);
  - `scripts/recipe_updater.py` (the name fallback);
  - `scripts/mcp_parity.py` (a CLI-only entry);
  - `tests/meta/test_all_scripts_runnable.py` (`SCRIPTS`);
  - new unit and meta tests;
  - `SKILL.md`, `CHANGELOG.md`, `MANIFEST.yaml`, `config/skill-config.yaml`, and `config/failure-catalog.yaml` if a
    gotcha is added.
- `pixi.toml`, one `[feature.local-recipes.tasks.refresh-wave]` table, in its own commit.
- No `recipes/**` file, and no `src/shared/packages/pyforge-mason/` file.

**Spec:** `planning-artifacts/specs/spec-25-3-cfe-gains-a-tracked-bulk-recipe-refresh-driver-that-the-refresh-waves-run-through.md`
**Given** Story 25.1 refreshed 92 recipes with uncommitted `.cursor/` scripts, and Story 25.2 is `blocked` with 96
v1-refresh recipes queued and no driver in the repo. 25.2's autotick pilot failed on a recipe with no `context.name`
(`recipe_updater.py:86-91`).
**When** CFE gains `refresh-wave`. It reads a wave manifest and refreshes each recipe to its feedstock's published
version through `recipe_editor`. It reads each feedstock through `feedstock_lookup` and merges maintainers through
`feedstock_enrich`, and writes a report. A `--repair` mode (operator ruling, 2026-10-09) undoes 25.1's three recipe
defects:
- a hashed `files.pythonhosted.org` sdist URL goes back to the canonical `pypi.org/packages/source` form, with the
  sha256 unchanged and verified;
- FMT-001 list indentation moves to `recipe_editor`'s canonical style, whitespace-only;
- a v0 feedstock's `meta.yaml` comes back from the feedstock, or else from `.meta.yaml.wave_h_hold`, and the hold file
  is removed.

**Then:**
- The run is dry-run by default, resumable and idempotent.
- It keeps a v0 feedstock's `meta.yaml` byte-identical to the feedstock, never renamed or moved.
- The refresh path never rewrites a `source.url`; only `--repair` does, as above. Neither path drops a maintainer.
- `--repair` changes nothing but those three defects: version, build number, requirements and maintainers are equal
  before and after.
- It reports a dependency difference instead of applying it.
- Every write parses, with its CFE block present exactly once.
- `recipe_updater` reads a recipe that has no `context.name`.

**And:**
- Unit tests cover these, each repair included, on a fixture recipe tree with the feedstock fetch and the hash
  mocked.
- A meta-test asserts the pixi task, the wrapper and the `SCRIPTS` entry exist.
- A dry-run leaves `recipes/` byte-identical and writes a report.
- A meta-test plus a run test prove the driver never pushes, opens a PR, forks, or writes through `gh api`.
- The `retro(cfe):` commit lands a CFE `CHANGELOG.md` MINOR entry, with all four version carriers in lockstep.
- `pixi run --frozen -e pyforge-mason pyforge-mason-test` is green.

**Status:** done

### Story 25.4: Wave 0's leftover recipes end repaired or carry a recorded reason

As the maintainer of the sole-maintainer recipes Story 25.1's landing damaged,
I want the 14 recipes Wave 0 could not repair either repaired or recorded with a reason deeper than the driver's,
So that Wave 0 finishes, and each refusal that comes from the driver becomes a recorded gap rather than a mystery.

**Type:** fix • **Effort:** M • **Deps:** S-25.3 • **FR/AD:** spec-pyforge-mason CAP-35 (FR-57), CAP-20, CAP-23 (no new CAP,
so no FR moves); AD-1; AD-15; CFE Rule 1 + Rule 2; CFE G52, G62, G92, G95 • no flag (a fix)
**Recipes (14):** failed: `microsoft-agents-m365copilot`, `py-yaml12`, `py3langid`, `solvor`; needs-review:
`django-csvimport`, `django-grpc`, `django-lasuite`, `pixitainer`, `django-weasyprint`, `robocorp-storage`,
`robocorp-vault`, `wagtail-autocomplete`, `wagtail-json-widget`, `wagtailtables`. None carries a CFE metadata block,
and the driver's checks require exactly one. Six also lack `extra.cfe-upstream-name`, so the URL repair cannot name
their PyPI project.
**Surface:** `recipes/<name>/` for these 14 only; the CFE retro surface, committed alone as `retro(cfe): …`; and the
station deferred-work ledger row from 25.2's Wave 0 deferral, if it is there.
**Spec:** `planning-artifacts/specs/spec-25-4-wave-0-s-leftover-recipes-end-repaired-or-carry-a-recorded-reason.md`
**Given** Story 25.2's Wave 0 left these 14 `needs-review` or `failed` on 2026-10-09, and the operator re-scoped 25.2 to
land with them recorded
**When** the story stamps each missing CFE metadata block through conda-forge-expert (G92), with no version,
requirement or maintainer change, and re-runs `refresh-wave --repair` for the 14, as a dry-run and then
`--apply --gates`
**Then** each recipe ends `repaired` or `already-clean`, or stays `needs-review` with a reason deeper than Wave 0's.
Each one's `cfe-local-build-*` fields record a real linux-64 build or `not-attempted` with the reason
**And** the four driver gaps read at mint, and any it finds, are filed as `deferred:` rows naming `refresh_wave.py`,
without changing the driver. Nothing leaves the local repo. The `retro(cfe):` commit lands a CFE `CHANGELOG.md` semver
entry, and `pixi run --frozen -e pyforge-mason pyforge-mason-test` is green
**Status:** done

### Story 25.5: Track B batch 1 refreshes airflow-code-editor through django-countries

As a co-maintainer of these 11 feedstocks,
I want each local recipe at its feedstock's published version, with every other maintainer's work kept,
So that one dispatch finishes the batch and Track B moves forward in steps that land.

**Type:** feature • **Effort:** M • **Deps:** S-25.3, S-25.15 • **FR/AD:** spec-pyforge-mason CAP-35 (FR-57), CAP-20,
CAP-23 (no new CAP, so no FR moves); AD-1; AD-15; CFE Rule 1 + Rule 2 + Rule 3; CFE G52, G53, G92, G95, G96 •
`flag-exempt: recipe-build`
**Recipes (11):** `airflow-code-editor`, `avro`, `azure-monitor-opentelemetry-exporter`, `azure-storage-file-share`,
`billiard`, `cachetools`, `dbt` (builds `dbt-core`), `django-allauth`, `django-anymail`, `django-bootstrap5`,
`django-countries`.
Six arrive with Story 25.2's dry-run reasons: `airflow-code-editor` and `avro` (`url-unrenderable`),
`azure-monitor-opentelemetry-exporter`, `azure-storage-file-share` and `billiard` (`no-cfe-block`), and `cachetools`
(`dependency-fix`). `billiard` and `cachetools` are deferred from 25.2's wave B2.
**Ruling note (2026-10-10).** The operator's rulings of 2026-10-09 on Story 25.15's open questions change two rows.
"Retire recipes/dbt-core" re-points the `dbt-core` row to `recipes/dbt`, the `dbt-feedstock` mirror; a manifest entry
named `dbt-core` would have read `conda-forge/dbt-core-feedstock`, a 404. "Fix in a story" moves `dbt-bigquery` to
Story 25.16: its feedstock is v1 at 1.12.1 since 2026-09-19, not "v0: keep `meta.yaml`", and its local `recipe.yaml`
is `dbt-core`'s recipe. The batch holds 11 recipes. It now depends on S-25.15, which retires `recipes/dbt-core` and
restores the patch file `recipes/dbt` lacks before this batch refreshes it. The title and the ledger key stand.
**Surface:** `recipes/<dir>/` for these 11 only; the CFE retro surface, committed alone as `retro(cfe): …`.
**Spec:** `planning-artifacts/specs/spec-25-5-track-b-batch-1-refreshes-airflow-code-editor-through-django-countries.md`
**Given** Story 25.2's Wave A put these 11 in the v1-refresh bucket on 2026-10-09, and Story 25.3's driver is on `main`
**When** the story runs them as one Track B wave through `refresh-wave`: a dry-run first, a CFE fix in the recipe for
each refusal it can clear, then `--apply --gates --build`
**Then** each recipe ends `refreshed` (its published version, with a green linux-64 build or a recorded G95 block or
`not-attempted` reason), `already-current`, or `needs-review` with its reason recorded. Every refreshed recipe's
`recipe-maintainers` is a superset of the deployed feedstock's (G53), and its pins match the feedstock's (G96)
**And** a deliberate maintainer choice is kept and parked in the CFE comments block. Nothing leaves the local repo: no
push, PR, fork, issue or comment outside `rxm7706/local-recipes`, no `mason recipe submit` or `mason package ship`, no
CFE `submit_pr` or `prepare_submission_branch`. The `retro(cfe):` commit lands a CFE `CHANGELOG.md` semver entry, and
`pixi run --frozen -e pyforge-mason pyforge-mason-test` is green
**Status:** done

### Story 25.6: Track B batch 2 refreshes django-fsm-log through import-linter

As a co-maintainer of these 12 feedstocks,
I want each local recipe at its feedstock's published version, with every other maintainer's work kept,
So that one dispatch finishes the batch and Track B moves forward in steps that land.

**Type:** feature • **Effort:** M • **Deps:** S-25.3 • **FR/AD:** spec-pyforge-mason CAP-35 (FR-57), CAP-20, CAP-23 (no
new
CAP, so no FR moves); AD-1; AD-15; CFE Rule 1 + Rule 2 + Rule 3; CFE G52, G53, G92, G95, G96 • `flag-exempt:
recipe-build`
**Recipes (12):** `django-fsm-log`, `django-mptt-admin`, `django-silk`, `drf-spectacular-sidecar`, `fastmcp`,
`fastmcp-slim`, `google-cloud-iam`, `grafana-client`, `graphifyy`, `grimp`, `headroom-ai`, `import-linter`.
Four move a major version: `fastmcp` and `fastmcp-slim` (kept at one version), `django-fsm-log` and `django-mptt-admin`.
**Surface:** `recipes/<dir>/` for these 12 only; the CFE retro surface, committed alone as `retro(cfe): …`.
**Spec:** `planning-artifacts/specs/spec-25-6-track-b-batch-2-refreshes-django-fsm-log-through-import-linter.md`
**Given** Story 25.2's Wave A put these 12 in the v1-refresh bucket on 2026-10-09, and Story 25.3's driver is on `main`
**When** the story runs them as one Track B wave through `refresh-wave`: a dry-run first, a CFE fix in the recipe for
each refusal it can clear, then `--apply --gates --build`
**Then** each recipe ends `refreshed` (its published version, with a green linux-64 build or a recorded G95 block or
`not-attempted` reason), `already-current`, or `needs-review` with its reason recorded. Every refreshed recipe's
`recipe-maintainers` is a superset of the deployed feedstock's (G53), and its pins match the feedstock's (G96)
**And** a deliberate maintainer choice is kept and parked in the CFE comments block. Nothing leaves the local repo: no
push, PR, fork, issue or comment outside `rxm7706/local-recipes`, no `mason recipe submit` or `mason package ship`, no
CFE `submit_pr` or `prepare_submission_branch`. The `retro(cfe):` commit lands a CFE `CHANGELOG.md` semver entry, and
`pixi run --frozen -e pyforge-mason pyforge-mason-test` is green
**Status:** done

### Story 25.7: Track B batch 3 refreshes jhub-apps through niquests

As a co-maintainer of these 10 feedstocks,
I want each local recipe at its feedstock's published version, with every other maintainer's work kept,
So that one dispatch finishes the batch and Track B moves forward in steps that land.

**Type:** feature • **Effort:** M • **Deps:** S-25.3 • **FR/AD:** spec-pyforge-mason CAP-35 (FR-57), CAP-20, CAP-23 (no
new
CAP, so no FR moves); AD-1; AD-15; CFE Rule 1 + Rule 2 + Rule 3; CFE G52, G53, G92, G95, G96 • `flag-exempt:
recipe-build`
**Recipes (10):** `jhub-apps`, `json5`, `kedro-dagster`, `kedro-viz`, `langchain-litellm`, `langflow`, `llm`,
`milvus-lite`, `modelsearch`, `niquests`.
`recipes/langflow` is the multi-output `langflow-suite`; it also builds `lfx`. Its feedstock replaced the suite's
patches with `patch_deps.py`, so the story re-mirrors it (the correction note below).
**Ruling note (2026-10-09, night, latest).** The operator ruled "Retire in a fix story" for the duplicate directories,
including "drops recipes/lfx from 25.7's batch". `recipes/lfx` was a stale copy of `langflow-suite` at 1.11.3, which no
feedstock mirrors. It leaves this batch, and Story 25.15 retires it. `lfx` is an output of `recipes/langflow`, so this
batch's refresh of the suite still moves it to the published version. The batch holds 10 recipes; the title and the
ledger key stand.
**Correction note (2026-10-10).** This story kept "three patches" for `recipes/langflow`, re-based at 1.12.4 (its
spec's AC 12). A live read of `conda-forge/langflow-feedstock` says otherwise. Its PR #21 (langflow v1.12.0, merged
2026-09-25) removed `recipe/patches/0001` to `0005` and added `recipe/patch_deps.py`, which edits upstream's
dependency lists by package name at build time. Its `main` (`0a271a8b65`, 1.12.4) carries no `patches/` directory.
`recipes/langflow` holds five patches. So AC 12 now re-mirrors the suite from the feedstock, mirror first: it takes
`patch_deps.py`, prunes the local `patches/` (G94), and records any patch edit the script does not make. The
maintainers' choice to strip integrations stands, in the feedstock's form. The re-mirror also takes the feedstock's
`sdk_version` and bundle versions, which Story 25.14 then finds current.
**Surface:** `recipes/<dir>/` for these 10 only; the CFE retro surface, committed alone as `retro(cfe): …`.
**Spec:** `planning-artifacts/specs/spec-25-7-track-b-batch-3-refreshes-jhub-apps-through-niquests.md`
**Given** Story 25.2's Wave A put these 10 in the v1-refresh bucket on 2026-10-09, and Story 25.3's driver is on `main`
**When** the story runs them as one Track B wave through `refresh-wave`: a dry-run first, a CFE fix in the recipe for
each refusal it can clear, then `--apply --gates --build`
**Then** each recipe ends `refreshed` (its published version, with a green linux-64 build or a recorded G95 block or
`not-attempted` reason), `already-current`, or `needs-review` with its reason recorded. Every refreshed recipe's
`recipe-maintainers` is a superset of the deployed feedstock's (G53), and its pins match the feedstock's (G96)
**And** a deliberate maintainer choice is kept and parked in the CFE comments block. Nothing leaves the local repo: no
push, PR, fork, issue or comment outside `rxm7706/local-recipes`, no `mason recipe submit` or `mason package ship`, no
CFE `submit_pr` or `prepare_submission_branch`. The `retro(cfe):` commit lands a CFE `CHANGELOG.md` semver entry, and
`pixi run --frozen -e pyforge-mason pyforge-mason-test` is green
**Status:** done

### Story 25.8: Track B batch 4 refreshes ocrmypdf through pysqlite3

As a co-maintainer of these 11 feedstocks,
I want each local recipe at its feedstock's published version, with every other maintainer's work kept,
So that one dispatch finishes the batch and Track B moves forward in steps that land.

**Type:** feature • **Effort:** M • **Deps:** S-25.3 • **FR/AD:** spec-pyforge-mason CAP-35 (FR-57), CAP-20, CAP-23 (no
new
CAP, so no FR moves); AD-1; AD-15; CFE Rule 1 + Rule 2 + Rule 3; CFE G52, G53, G92, G95, G96 • `flag-exempt:
recipe-build`
**Recipes (11):** `ocrmypdf`, `office2pdf`, `openlineage-airflow`, `openlineage-dbt`, `openlineage-integration-common`,
`openlineage-python`, `openlineage-sql`, `openllm`, `pillow-heif`, `pyobjc-framework-coretext`, `pysqlite3`.
The five `openlineage-*` recipes move together. `pyobjc-framework-coretext` builds only on osx, so its linux-64 build is
`not-attempted` with that reason.
**Surface:** `recipes/<dir>/` for these 11 only; the CFE retro surface, committed alone as `retro(cfe): …`.
**Spec:** `planning-artifacts/specs/spec-25-8-track-b-batch-4-refreshes-ocrmypdf-through-pysqlite3.md`
**Given** Story 25.2's Wave A put these 11 in the v1-refresh bucket on 2026-10-09, and Story 25.3's driver is on `main`
**When** the story runs them as one Track B wave through `refresh-wave`: a dry-run first, a CFE fix in the recipe for
each refusal it can clear, then `--apply --gates --build`
**Then** each recipe ends `refreshed` (its published version, with a green linux-64 build or a recorded G95 block or
`not-attempted` reason), `already-current`, or `needs-review` with its reason recorded. Every refreshed recipe's
`recipe-maintainers` is a superset of the deployed feedstock's (G53), and its pins match the feedstock's (G96)
**And** a deliberate maintainer choice is kept and parked in the CFE comments block. Nothing leaves the local repo: no
push, PR, fork, issue or comment outside `rxm7706/local-recipes`, no `mason recipe submit` or `mason package ship`, no
CFE `submit_pr` or `prepare_submission_branch`. The `retro(cfe):` commit lands a CFE `CHANGELOG.md` semver entry, and
`pixi run --frozen -e pyforge-mason pyforge-mason-test` is green
**Status:** done

### Story 25.9: Track B batch 5 refreshes redshift_connector through zxing-cpp

As a co-maintainer of these 11 feedstocks,
I want each local recipe at its feedstock's published version, with every other maintainer's work kept,
So that one dispatch finishes the batch and Track B moves forward in steps that land.

**Type:** feature • **Effort:** M • **Deps:** S-25.3 • **FR/AD:** spec-pyforge-mason CAP-35 (FR-57), CAP-20, CAP-23 (no
new
CAP, so no FR moves); AD-1; AD-15; CFE Rule 1 + Rule 2 + Rule 3; CFE G52, G53, G92, G95, G96 • `flag-exempt:
recipe-build`
**Recipes (11):** `redshift_connector`, `robocorp-workitems`, `selectolax`, `sentry-sdk`, `stringzilla`, `tox`,
`tree-sitter-php`, `tree-sitter-swift`, `vlmrun`, `wagtail`, `zxing-cpp`.
`stringzilla` lives in `recipes/StringZilla/`. `tree-sitter-swift`'s `${{ tag }}` URL is deliberate and stays.
**Wave F mint note (2026-10-09, night, later).** `conda-forge/zxing-cpp-feedstock` was repurposed on 2026-09-08 (its
PR #10, merged `44fc37f4b5`). It now builds the C++ library from the GitHub tag, and lists `TomNysWF` beside `carlodri`
and `rxm7706`. The Python bindings it used to build moved to `zxing-cpp-python-feedstock`. `recipes/zxing-cpp` still
holds the bindings recipe at 2.3.0, and bumping it to 3.1.1 would build bindings under the library's name. So this
story re-mirrors `recipes/zxing-cpp` from the feedstock (its spec's AC 13), and Story 25.13 mirrors the bindings as
`recipes/zxing-cpp-python`. The recipe count and the Surface line stand.
**Surface:** `recipes/<dir>/` for these 11 only; the CFE retro surface, committed alone as `retro(cfe): …`.
**Spec:** `planning-artifacts/specs/spec-25-9-track-b-batch-5-refreshes-redshift-connector-through-zxing-cpp.md`
**Given** Story 25.2's Wave A put these 11 in the v1-refresh bucket on 2026-10-09, and Story 25.3's driver is on `main`
**When** the story runs them as one Track B wave through `refresh-wave`: a dry-run first, a CFE fix in the recipe for
each refusal it can clear, then `--apply --gates --build`
**Then** each recipe ends `refreshed` (its published version, with a green linux-64 build or a recorded G95 block or
`not-attempted` reason), `already-current`, or `needs-review` with its reason recorded. Every refreshed recipe's
`recipe-maintainers` is a superset of the deployed feedstock's (G53), and its pins match the feedstock's (G96)
**And** a deliberate maintainer choice is kept and parked in the CFE comments block. Nothing leaves the local repo: no
push, PR, fork, issue or comment outside `rxm7706/local-recipes`, no `mason recipe submit` or `mason package ship`, no
CFE `submit_pr` or `prepare_submission_branch`. The `retro(cfe):` commit lands a CFE `CHANGELOG.md` semver entry, and
`pixi run --frozen -e pyforge-mason pyforge-mason-test` is green
**Status:** done

### Story 25.10: Track B batch 6 refreshes OpenTelemetry's core packages and exporters

As a co-maintainer of these 12 feedstocks,
I want each local recipe at its feedstock's published version, with every other maintainer's work kept,
So that one dispatch finishes the batch and Track B moves forward in steps that land.

**Type:** feature • **Effort:** M • **Deps:** S-25.3 • **FR/AD:** spec-pyforge-mason CAP-35 (FR-57), CAP-20, CAP-23 (no
new
CAP, so no FR moves); AD-1; AD-15; CFE Rule 1 + Rule 2 + Rule 3; CFE G52, G53, G92, G95, G96 • `flag-exempt:
recipe-build`
**Recipes (12):** `opentelemetry-api`, `opentelemetry-exporter-otlp-proto-common`,
`opentelemetry-exporter-otlp-proto-http`, `opentelemetry-exporter-prometheus`, `opentelemetry-exporter-zipkin`,
`opentelemetry-exporter-zipkin-json`, `opentelemetry-exporter-zipkin-proto-http`, `opentelemetry-propagator-jaeger`,
`opentelemetry-proto`, `opentelemetry-sdk`, `opentelemetry-semantic-conventions`, `opentelemetry-util-http`.
29 of the family's 35 recipes pin a sibling at a literal old version, which the driver does not report; the story moves
every such pin to the feedstock's.
**Surface:** `recipes/<dir>/` for these 12 only; the CFE retro surface, committed alone as `retro(cfe): …`.
**Spec:** `planning-artifacts/specs/spec-25-10-track-b-batch-6-refreshes-opentelemetry-s-core-packages-and-exporters.md`
**Given** Story 25.2's Wave A put these 12 in the v1-refresh bucket on 2026-10-09, and Story 25.3's driver is on `main`
**When** the story runs them as one Track B wave through `refresh-wave`: a dry-run first, a CFE fix in the recipe for
each refusal it can clear, then `--apply --gates --build`
**Then** each recipe ends `refreshed` (its published version, with a green linux-64 build or a recorded G95 block or
`not-attempted` reason), `already-current`, or `needs-review` with its reason recorded. Every refreshed recipe's
`recipe-maintainers` is a superset of the deployed feedstock's (G53), and its pins match the feedstock's (G96)
**And** a deliberate maintainer choice is kept and parked in the CFE comments block. Nothing leaves the local repo: no
push, PR, fork, issue or comment outside `rxm7706/local-recipes`, no `mason recipe submit` or `mason package ship`, no
CFE `submit_pr` or `prepare_submission_branch`. The `retro(cfe):` commit lands a CFE `CHANGELOG.md` semver entry, and
`pixi run --frozen -e pyforge-mason pyforge-mason-test` is green
**Status:** done

### Story 25.11: Track B batch 7 refreshes OpenTelemetry instrumentation from distro through httpx

As a co-maintainer of these 12 feedstocks,
I want each local recipe at its feedstock's published version, with every other maintainer's work kept,
So that one dispatch finishes the batch and Track B moves forward in steps that land.

**Type:** feature • **Effort:** M • **Deps:** S-25.3 • **FR/AD:** spec-pyforge-mason CAP-35 (FR-57), CAP-20, CAP-23 (no
new
CAP, so no FR moves); AD-1; AD-15; CFE Rule 1 + Rule 2 + Rule 3; CFE G52, G53, G92, G95, G96 • `flag-exempt:
recipe-build`
**Recipes (12):** `opentelemetry-distro`, `opentelemetry-instrumentation`, `opentelemetry-instrumentation-aiopg`,
`opentelemetry-instrumentation-asgi`, `opentelemetry-instrumentation-botocore`, `opentelemetry-instrumentation-celery`,
`opentelemetry-instrumentation-dbapi`, `opentelemetry-instrumentation-django`, `opentelemetry-instrumentation-falcon`,
`opentelemetry-instrumentation-flask`, `opentelemetry-instrumentation-grpc`, `opentelemetry-instrumentation-httpx`.
Every recipe here pins a sibling at a literal `0.65b0`; the story moves each pin to the feedstock's.
**Surface:** `recipes/<dir>/` for these 12 only; the CFE retro surface, committed alone as `retro(cfe): …`.
**Spec:** `planning-artifacts/specs/spec-25-11-track-b-batch-7-refreshes-opentelemetry-instrumentation-from-distro-through-httpx.md`
**Given** Story 25.2's Wave A put these 12 in the v1-refresh bucket on 2026-10-09, and Story 25.3's driver is on `main`
**When** the story runs them as one Track B wave through `refresh-wave`: a dry-run first, a CFE fix in the recipe for
each refusal it can clear, then `--apply --gates --build`
**Then** each recipe ends `refreshed` (its published version, with a green linux-64 build or a recorded G95 block or
`not-attempted` reason), `already-current`, or `needs-review` with its reason recorded. Every refreshed recipe's
`recipe-maintainers` is a superset of the deployed feedstock's (G53), and its pins match the feedstock's (G96)
**And** a deliberate maintainer choice is kept and parked in the CFE comments block. Nothing leaves the local repo: no
push, PR, fork, issue or comment outside `rxm7706/local-recipes`, no `mason recipe submit` or `mason package ship`, no
CFE `submit_pr` or `prepare_submission_branch`. The `retro(cfe):` commit lands a CFE `CHANGELOG.md` semver entry, and
`pixi run --frozen -e pyforge-mason pyforge-mason-test` is green
**Status:** done

### Story 25.12: Track B batch 8 refreshes OpenTelemetry instrumentation from mysql through wsgi

As a co-maintainer of these 11 feedstocks,
I want each local recipe at its feedstock's published version, with every other maintainer's work kept,
So that one dispatch finishes the batch and Track B moves forward in steps that land.

**Type:** feature • **Effort:** M • **Deps:** S-25.3 • **FR/AD:** spec-pyforge-mason CAP-35 (FR-57), CAP-20, CAP-23 (no
new
CAP, so no FR moves); AD-1; AD-15; CFE Rule 1 + Rule 2 + Rule 3; CFE G52, G53, G92, G95, G96 • `flag-exempt:
recipe-build`
**Recipes (11):** `opentelemetry-instrumentation-mysql`, `opentelemetry-instrumentation-psycopg2`,
`opentelemetry-instrumentation-pymongo`, `opentelemetry-instrumentation-pyramid`,
`opentelemetry-instrumentation-requests`, `opentelemetry-instrumentation-sqlalchemy`,
`opentelemetry-instrumentation-sqlite3`, `opentelemetry-instrumentation-system-metrics`,
`opentelemetry-instrumentation-tornado`, `opentelemetry-instrumentation-urllib3`, `opentelemetry-instrumentation-wsgi`.
Every recipe here pins a sibling at a literal `0.65b0`; the story moves each pin to the feedstock's.
**Surface:** `recipes/<dir>/` for these 11 only; the CFE retro surface, committed alone as `retro(cfe): …`.
**Spec:** `planning-artifacts/specs/spec-25-12-track-b-batch-8-refreshes-opentelemetry-instrumentation-from-mysql-through-wsgi.md`
**Given** Story 25.2's Wave A put these 11 in the v1-refresh bucket on 2026-10-09, and Story 25.3's driver is on `main`
**When** the story runs them as one Track B wave through `refresh-wave`: a dry-run first, a CFE fix in the recipe for
each refusal it can clear, then `--apply --gates --build`
**Then** each recipe ends `refreshed` (its published version, with a green linux-64 build or a recorded G95 block or
`not-attempted` reason), `already-current`, or `needs-review` with its reason recorded. Every refreshed recipe's
`recipe-maintainers` is a superset of the deployed feedstock's (G53), and its pins match the feedstock's (G96)
**And** a deliberate maintainer choice is kept and parked in the CFE comments block. Nothing leaves the local repo: no
push, PR, fork, issue or comment outside `rxm7706/local-recipes`, no `mason recipe submit` or `mason package ship`, no
CFE `submit_pr` or `prepare_submission_branch`. The `retro(cfe):` commit lands a CFE `CHANGELOG.md` semver entry, and
`pixi run --frozen -e pyforge-mason pyforge-mason-test` is green
**Status:** done

### Story 25.13: Wave F mirrors the two co-maintained feedstocks that have no local recipe

As a co-maintainer of these two feedstocks,
I want a local mirror of each, taken from the feedstock's own recipe, with every other maintainer kept,
So that every feedstock I co-maintain has a local recipe, as the operator ruled for Wave F.

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-35 (FR-57), CAP-20, CAP-23 (no new
CAP, so no FR moves); AD-1; AD-15; CFE Rule 1 + Rule 2 + Rule 3; CFE G52, G53, G92, G95, G96 • `flag-exempt:
recipe-build`
**Recipes (2):** `dbt-snowflake` (`dbt-snowflake-feedstock`, v1, `noarch: python`, 1.12.1; maintainers rxm7706,
maresb, thewchan) and `zxing-cpp-python` (`zxing-cpp-python-feedstock`, v1, compiled, 3.1.1; maintainers rxm7706,
carlodri). No local recipe declares either name. The bindings `zxing-cpp-python` builds were `zxing-cpp`'s until
2026-09-08, and `recipes/zxing-cpp` still holds them; that directory is Story 25.9's.
**Surface:** `recipes/dbt-snowflake/` and `recipes/zxing-cpp-python/` (new); the CFE retro surface, committed alone as
`retro(cfe): …`.
**Spec:** `planning-artifacts/specs/spec-25-13-wave-f-mirrors-the-two-co-maintained-feedstocks-that-have-no-local-recipe.md`
**Given** the operator answered Track B Q2 "create them" on 2026-10-09, and a mint-time read found these two among
Wave A's 20 no-local-recipe names are feedstocks with no local recipe in any directory
**When** the story reads each feedstock live, copies its `recipe/` directory into `recipes/<feedstock>/` through
conda-forge-expert (mirror first, no grayskull regeneration), writes `source.url` in CFE's canonical literal form with
the sha256 verified unchanged, re-merges maintainers and stamps the CFE block
**Then** each mirror passes `validate_recipe`, `optimize_recipe`, `check_dependencies`, `scan_for_vulnerabilities` and
the CI-parity lint, and builds on linux-64 into an isolated output directory (or records a G95 block or `not-attempted`
reason). Its `recipe-maintainers` is a superset of the deployed feedstock's (G53). Each name is declared by exactly one
recipe directory
**And** every difference from the feedstock is listed in the story spec, with a deliberate maintainer choice kept and
any proposal parked in the CFE comments block. Nothing leaves the local repo: no push, PR, fork, issue or comment
outside `rxm7706/local-recipes`, no `mason recipe submit` or `mason package ship`, no CFE `submit_pr` or
`prepare_submission_branch`. The `retro(cfe):` commit lands a CFE `CHANGELOG.md` semver entry, and
`pixi run --frozen -e pyforge-mason pyforge-mason-test` is green
**Status:** done

### Story 25.14: Wave F's other 18 packages are built by their feedstock's own mirror

As a co-maintainer of `db-gpt-feedstock` and `langflow-feedstock`,
I want each output those feedstocks publish built at its published version by the feedstock's own local mirror,
So that Wave F is complete without a second, drifting recipe for a package that already has one.

**Type:** feature • **Effort:** M • **Deps:** S-25.7, S-25.13, S-25.15 • **FR/AD:** spec-pyforge-mason CAP-35 (FR-57),
CAP-20, CAP-23 (no new CAP, so no FR moves); AD-1; AD-15; CFE Rule 1 + Rule 2 + Rule 3; CFE G52, G53, G72, G92, G95,
G96 • `flag-exempt: recipe-build`
**Deps note (2026-10-09, night, latest).** The operator answered both of this story's open questions. On the 18
packages, "Yes, inside the mirrors": this story stands as written. On the duplicates, "Retire in a fix story": Story
25.15 retires the five `lfx*` copies, and this story now depends on it. Two reasons:
- This story moves the four `lfx-*` bundles' versions in `recipes/langflow`. While the copies exist, they declare the
  same bundles at 0.1.2 to 0.1.3, and a name-matching read resolves the bundles to them. That misread is how Wave A
  bucketed the bundles `v1-ahead`.
- This story's duplicate inventory (its spec's AC 8) then finds one declarer per name, instead of listing copies it
  was told to leave in place.

`recipes/dbt` is not one of the 22 names' declarers, and Story 25.15 keeps it.
**Packages (18, in 2 mirrors):** `recipes/db-gpt` (16 outputs, current at 0.8.2): `dbgpt`, `dbgpt-acc-auto`,
`dbgpt-acc-flash-attn`, `dbgpt-agent`, `dbgpt-app`, `dbgpt-cli`, `dbgpt-client`, `dbgpt-code`, `dbgpt-ext`,
`dbgpt-ext-chromadb`, `dbgpt-ext-rag`, `dbgpt-framework`, `dbgpt-proxy-openai`, `dbgpt-proxy-tongyi`, `dbgpt-sandbox`,
`dbgpt-serve`; `recipes/langflow`: `langflow-base` (1.11.4 → 1.12.4) and `langflow-sdk` (0.3.3 → 0.4.0). With them, the
four `lfx-*` bundles Wave A misread as ahead: `lfx-arxiv`, `lfx-docling`, `lfx-duckduckgo` and `lfx-ibm`, really 0.1.2
to 0.1.3 against published 0.1.5 to 0.2.5.
**Surface:** `recipes/db-gpt/` and `recipes/langflow/` (the latter after Story 25.7); the station deferred-work ledger
row from Story 25.2's Wave F deferral, if it is there; the CFE retro surface, committed alone as `retro(cfe): …`.
**Spec:** `planning-artifacts/specs/spec-25-14-wave-f-s-other-18-packages-are-built-by-their-feedstock-s-own-mirror.md`
**Given** the operator answered Track B Q2 "create them", and the 18 are outputs of `db-gpt-feedstock` and
`langflow-feedstock`. The `feedstock-outputs` registry assigns each name there, and no feedstock exists under any of
the 18 names. Wave A matched packages to directories by name, so it missed both mirrors
**When** the story confirms `recipes/db-gpt` against its feedstock and corrects its stale CFE block, then brings every
`langflow-suite` output to the feedstock's own context version after Story 25.7, since the driver moves
`context.version` only (gap 5)
**Then** each of the 18 is declared by its feedstock's mirror at the published version, and no `recipes/<output>/`
directory is created. A mirror the story changed outside its CFE block passes the gates and builds every output on
linux-64, or records a G95 block or `not-attempted` reason. Each mirror's `recipe-maintainers` is a superset of the
deployed feedstock's (G53)
**And** the story spec records the corrected mapping for Wave A's 20 names and the four bundles, and every other
directory that declares one of them. At mint those were the five `lfx*` copies, which Story 25.15 retires first, so the
story expects none. It closes the deferred-work row from Story 25.2's Wave F deferral if the ledger carries it, and
files gap 5 and the mapping rule as `deferred:` rows. Nothing leaves the local repo. The `retro(cfe):` commit lands a CFE `CHANGELOG.md`
semver entry, and `pixi run --frozen -e pyforge-mason pyforge-mason-test` is green
**Status:** done

### Story 25.15: Six duplicate recipe directories retire into recipes/langflow and recipes/dbt

As the maintainer of the local mirrors,
I want each package built by one local recipe, the mirror of the feedstock that publishes it,
So that no refresh wave, name-matching read or shared local channel picks up a stale second copy.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-35 (FR-57), CAP-20, CAP-23 (no new CAP,
so no FR moves); AD-1; AD-15; CFE Rule 1 + Rule 2; CFE G52, G53, G72, G94 • no flag (a fix)
**Directories (6):** `recipes/lfx`, `recipes/lfx-arxiv`, `recipes/lfx-docling`, `recipes/lfx-duckduckgo` and
`recipes/lfx-ibm`, into `recipes/langflow`; and `recipes/dbt-core`, into `recipes/dbt`. Each `lfx*` directory holds a
`LICENSE` and a copy of `langflow-suite` at 1.11.3 that declares all eight outputs `recipes/langflow` (1.11.4) builds.
None mirrors a feedstock: `conda-forge/<dir>-feedstock` is a 404 for all five, and the `feedstock-outputs` registry
gives every name they declare to `langflow`. A mint-time comparison found nothing `recipes/langflow` lacks: the same
maintainers, a superset of outputs, tests and patches, and only older pins it loosened on purpose. The five list
patches 0001 to 0003 but carry no `patches/` directory.
**Excluded at mint: `recipes/dbt`.** Ruling 2 named six directories. `recipes/dbt` is the `recipes/<feedstock>/` mirror
of `conda-forge/dbt-feedstock`, which exists and publishes `dbt-core`, and its CFE block names that feedstock. So the
story kept it and left `recipes/dbt-core` alone too, and open question 1 on the spec returned the pair to the
operator.
**Re-scope (2026-10-10).** The operator answered both open questions on 2026-10-09. "Retire recipes/dbt-core": "Keep
recipes/dbt as the dbt-feedstock mirror, retire recipes/dbt-core, and re-point batch 25.5's dbt-core row to
recipes/dbt. Added to Story 25.15." "Fix in a story" sends the three dbt adapter recipes to Story 25.16. A re-read
found `conda-forge/dbt-core-feedstock` still a 404, and nothing in `recipes/dbt-core` that `recipes/dbt` lacks: the same
`recipe.yaml` outside the CFE block, the same six maintainers, a byte-identical `License.md`, and a 1.8.9 v0
`meta.yaml` that a v1 feedstock does not keep (C2). Both directories list the feedstock's
`0001-drop-experimental-parser-hard-dep.patch` and neither carries it, so the story restores it into `recipes/dbt`
from `dbt-feedstock` (its spec's AC 11). The title changed; the ledger key keeps its mint slug.
**Surface:** the six directories, removed in one `recipes: …` commit; `recipes/dbt/` for the restored patch file (in
its own commit) and its build record; `recipes/langflow/` and `recipes/dbt/` for a fold, if one is needed; the story
spec's run results and `deferred:` rows; the CFE retro surface, committed alone as `retro(cfe): …`.
**Spec:** `planning-artifacts/specs/spec-25-15-five-duplicate-langflow-suite-directories-retire-into-recipes-langflow.md`
**Given** the operator ruled "Retire in a fix story" on 2026-10-09, and later that day "Retire recipes/dbt-core", and
the mint and the re-scope verified the six copies against the registry, the atlas and the feedstock repos
**When** the story re-reads that ownership live, folds into each survivor anything a copy has and the survivor lacks
(or records why not), restores `recipes/dbt`'s patch file from its feedstock, and removes the six directories in one
commit
**Then** a parse of every recipe in `recipes/` finds each of the eight `langflow-suite` outputs declared by
`recipes/langflow` alone, and `dbt-core` by `recipes/dbt` and, until Story 25.16 lands, the three adapter directories
it re-mirrors. No reference to the six paths remains outside planning records, `archive/` and warden's frozen corpus.
`recipes/langflow` (all eight outputs) and `recipes/dbt` validate and build on linux-64 into isolated output
directories (or record a G95 block). `recipes/dbt` keeps its version, build number, requirements and maintainers
**And** the missing duplicate-output guard and the two still-open staged-recipes PRs for the bundles (#33977, #33978)
are filed as `deferred:` rows, not built or closed. Nothing leaves the local repo. The `retro(cfe):` commit lands a
CFE `CHANGELOG.md` semver entry, and `pixi run --frozen -e pyforge-mason pyforge-mason-test` is green
**Status:** done

### Story 25.16: Three dbt adapter recipes are re-mirrored from their own feedstocks

As a co-maintainer of `dbt-bigquery-feedstock`, `dbt-postgres-feedstock` and `dbt-redshift-feedstock`,
I want each adapter's local recipe to be a mirror of its own feedstock, not a copy of `dbt-core`'s,
So that each adapter is built, refreshed and checked as itself, and `dbt-core` has one local recipe.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-35 (FR-57), CAP-20, CAP-23 (no new CAP,
so no FR moves); AD-1; AD-15; CFE Rule 1 + Rule 2 + Rule 3; CFE G52, G53, G62, G65, G92, G94, G95, G96 • no flag (a
fix)
**Recipes (3), read live 2026-10-10:** `dbt-bigquery` (`dbt-bigquery-feedstock`, v1 since 2026-09-19, 1.12.1, build
1; rxm7706, maresb, thewchan), `dbt-postgres` (`dbt-postgres-feedstock`, v0, 1.11.0; maresb, rxm7706) and
`dbt-redshift` (`dbt-redshift-feedstock`, v0, 1.11.1, with a `LICENSE.md` in `recipe/`; rxm7706, maresb, thewchan).
Each local `recipe.yaml` is `dbt-core`'s recipe (`context.name: dbt-core`, `extra.feedstock-name: dbt`, a `dbt_core`
sdist and a patch the directory lacks), written by the 2026-08-16 identity snapshot (`20b2f459fa`), and each local
`meta.yaml` is an older adapter release. `recipes/dbt-redshift` has no CFE block, and its `recipe.yaml` carries
`dbt-feedstock`'s six maintainers. conda-forge and PyPI both carry the three versions above, and no feedstock had an
open PR.
**Deps note.** None, on evidence. Each adapter needs `dbt-core` (and `dbt-redshift` needs `dbt-postgres`) only as a
run requirement, which an isolated linux-64 build resolves from conda-forge, never from a local channel (G52), and no
adapter recipe names a local recipe path. So Story 25.15's retirement of `recipes/dbt-core` changes no input here, and
25.15's one-declarer check allows the three until this story lands.
**Surface:** `recipes/dbt-bigquery/`, `recipes/dbt-postgres/` and `recipes/dbt-redshift/` only, committed per recipe;
the story spec's run results and `deferred:` row; the CFE retro surface, committed alone as `retro(cfe): …`.
**Spec:** `planning-artifacts/specs/spec-25-16-three-dbt-adapter-recipes-are-re-mirrored-from-their-own-feedstocks.md`
**Given** the operator ruled "Fix in a story" on 2026-10-09, and the mint read the three feedstocks live
**When** the story reads each feedstock live again, replaces its directory's files with the feedstock's `recipe/`
files through conda-forge-expert (mirror first, no grayskull), keeps a v0 feedstock's `meta.yaml` byte-identical beside
a local v1 `recipe.yaml` (C1) and drops the local `meta.yaml` for the v1 feedstock (C2), writes `source.url` in CFE's
canonical literal form with the sha256 verified unchanged, re-merges maintainers and stamps the CFE block once
**Then** each recipe ends `re-mirrored` (gates clean, and a green isolated linux-64 build or a recorded G95 block or
`not-attempted` reason) or `needs-review` with its reason. Each `recipe-maintainers` is a superset of its own
feedstock's deployed list (G53); the three `dbt-feedstock` handles leave `recipes/dbt-redshift` with the copied recipe.
A parse finds each adapter declared by its own directory alone, and none of the three declaring `dbt-core`
**And** the identity-snapshot class (a `recipe.yaml` whose `extra.feedstock-name` names another feedstock than its CFE
block) is filed as a `deferred:` row, not built. Nothing leaves the local repo: no push, PR, fork, issue or comment
outside `rxm7706/local-recipes`, no `mason recipe submit` or `mason package ship`, no CFE `submit_pr` or
`prepare_submission_branch`. The `retro(cfe):` commit lands a CFE `CHANGELOG.md` semver entry, and
`pixi run --frozen -e pyforge-mason pyforge-mason-test` is green
**Status:** done

### Story 25.17: Epic 25's recipes carry the build records their stories claim

As the maintainer who reads a done Epic 25 story's run table,
I want each recipe it names to carry `cfe-local-build-*` fields its own build wrote,
So that a run table that says built agrees with the recipe's own record, and a recipe that still fails says why.

**Type:** fix • **Effort:** L • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-35 (FR-57); a fix, no new CAP; AD-1;
AD-15; CFE Rule 1 + Rule 2; CFE G52, G53, G65, G95
**Flag:** none (a fix carries no flag, `spec-feature-flag-governance` Q1); its spec records `flag-exempt: recipe-build`
**Recipes (26, read at `03a7aff5d9`):** the twelve that record `failed` (`pillow-heif`, `django-silk`, `import-linter`,
`grafana-client`, `fastmcp-slim`, `tree-sitter-php`, `vlmrun`, `wagtail`, `robocorp-workitems`, `StringZilla`,
`django-grpc`, `django-csvimport`); `zxing-cpp` (`not-attempted`, no reason); `langflow` (a `success` dated
2026-09-03); and every recipe whose `cfe-local-build-datetime` is the shared hand stamp `2026-10-10T08:35:31Z` (14,
among them `solvor`, `pixitainer` and `py-yaml12`, the three gate reds Story 25.4 left without a reason).
**Parked (operator ruling 2026-11-01):** recipe-factory work in `-e local-recipes` with its own CFE retro; it stays
`backlog` and is not built in the EGM landing PR (marshal Story 113.7).
**Surface:** `recipes/{pillow-heif,django-silk,import-linter,grafana-client,fastmcp-slim,tree-sitter-php,vlmrun,wagtail,robocorp-workitems,StringZilla,django-grpc,django-csvimport,zxing-cpp,langflow,solvor,pixitainer,py-yaml12,django-weasyprint,django-lasuite,microsoft-agents-m365copilot,py3langid,robocorp-storage,robocorp-vault,wagtail-autocomplete,wagtail-json-widget,wagtailtables}/recipe.yaml`;
an appended *Correction (Story 25.17)* section on
`_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-25-4-wave-0-s-leftover-recipes-end-repaired-or-carry-a-recorded-reason.md`,
`_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-25-6-track-b-batch-2-refreshes-django-fsm-log-through-import-linter.md`,
`_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-25-7-track-b-batch-3-refreshes-jhub-apps-through-niquests.md`,
`_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-25-8-track-b-batch-4-refreshes-ocrmypdf-through-pysqlite3.md`,
`_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-25-9-track-b-batch-5-refreshes-redshift-connector-through-zxing-cpp.md`
and
`_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-25-14-wave-f-s-other-18-packages-are-built-by-their-feedstock-s-own-mirror.md`;
the CFE retro surface (`.claude/skills/conda-forge-expert/{SKILL.md,CHANGELOG.md}` and its version carriers, and
`.claude/skills/conda-forge-expert/scripts/refresh_wave.py` only if a record field is not written by the build),
committed alone as `retro(cfe): …`.
**Spec:** `planning-artifacts/specs/spec-25-17-epic-25-s-recipes-carry-the-build-records-their-stories-claim.md`
**Given** done Stories 25.4, 25.6, 25.7, 25.8, 25.9 and 25.14 report their recipes built, while the recipes' own
records say `failed`, `not-attempted` with no reason, a stale `success`, or one hand stamp shared by 14 recipes (EGM
audit MAS-D-C1; Major, since the records are local and no gate reads them)
**When** the story invokes `conda-forge-expert` first and rebuilds each recipe on linux-64 through
`pixi run -e local-recipes refresh-wave <manifest> --gates --build --report-dir <dir>`, local only
**Then** every `cfe-local-build-*` field of each recipe is written by its own build, never by hand, and each recipe ends
in CAP-35's outcome set: a green isolated linux-64 build, a recorded G95 block (a local end state, operator ruling
2026-11-01), or `needs-review` with its reason; 25.4's three gate reds carry their reasons, and the conda-smithy
recipe-lint its AC 6 left out has run for them
**And** each of the six run tables gains a dated *Correction (Story 25.17)* section, appended, never rewritten, and no
done story's status moves; the scope is Epic 25's recipes only (the 495 `failed` records estate-wide are not this
story's); nothing leaves the local repo; the `retro(cfe):` commit lands a CFE `CHANGELOG.md` semver entry teaching CFE
to read a run table back against the recipe's own record; `pixi run --frozen -e pyforge-mason pyforge-mason-test` green
**Note 2026-11-05 (EGM audit MAS-D-F2):** landed 2026-11-04 (`c806b74707`); the Parked paragraph above is history.
**Status:** done

### Story 25.18: Wave A's no-refresh recipes are re-bucketed live from the atlas

As the maintainer of the co-maintained mirrors,
I want the recipes Wave A bucketed as needing no refresh re-derived live from the atlas, by feedstock and by each
output's own version,
So that no recipe stays behind its feedstock because Wave A read the wrong directory or the first version line.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-35 (FR-57); a fix, no new CAP; AD-1;
AD-15; CFE Rule 1 + Rule 2; CFE G52, G53, G72
**Flag:** none (a fix carries no flag, `spec-feature-flag-governance` Q1); its spec records `flag-exempt: recipe-build`
**Recipes (168, Wave A's no-refresh buckets of 2026-10-09):** 162 `v1-current`, the 4 `v1-ahead` left after Story
25.14 re-checked the four `lfx-*` bundles, and 2 `other-non-pep440`. Wave A's baseline file and script were never
committed, so the names are re-derived live, not replayed.
**Parked (operator ruling 2026-11-01):** it stays `backlog`, and `DW-mason-25-14` stays open until it lands.
**Surface:** `recipes/<name>/recipe.yaml` for each recipe the re-bucket finds behind; the story spec's bucket record;
`_bmad-output/projects/pyforge-mason/planning-artifacts/deferred-work-ledger.md` (`DW-mason-25-14` closed with a cited
`verified:` line); the CFE retro surface (`.claude/skills/conda-forge-expert/CHANGELOG.md` and its version carriers),
committed alone as `retro(cfe): …`, shared with Story 25.17 if both land together.
**Spec:** `planning-artifacts/specs/spec-25-18-wave-a-s-no-refresh-recipes-are-re-bucketed-live-from-the-atlas.md`
**Given** Wave A (Story 25.2) bucketed each co-maintained package by a `recipes/<name>/` match and the first version line,
misread the four `lfx-*` bundles as `v1-ahead` that way, and Story 25.14 re-checked only its 22 names, so 168 recipes
stand unverified (EGM audit MAS-D-C4)
**When** the story invokes `conda-forge-expert` first and re-derives them live from the atlas, mapping each package to
its feedstock through `packages.feedstock_name` (`DW-mason-25-14`; Wave A step A3) and comparing each output's own
`context` version with its feedstock's published one
**Then** the story spec records the live count before any refresh, and every recipe with its bucket and the reason; a
multi-output recipe is judged by each output, never by its first version line; each recipe found behind is refreshed
with `pixi run -e local-recipes refresh-wave` to an end state in CAP-35's outcome set, keeping every co-maintainer (G53)
**And** `DW-mason-25-14` closes with a cited `verified:` line once the mapping is applied; nothing leaves the local repo;
the `retro(cfe):` commit lands a CFE `CHANGELOG.md` semver entry (shared with Story 25.17's if both land together);
`pixi run --frozen -e pyforge-mason pyforge-mason-test` green
**Note 2026-11-05 (EGM audit MAS-D-F2):** landed 2026-11-04 (`c806b74707`); the Parked paragraph above is history.
**Status:** done

### Story 25.19: The recipes that still record a failed build get their own build

As the maintainer of the feedstock refresh campaign,
I want every in-scope recipe that still records a failed build rebuilt, and Track A run through the tracked driver,
So that CAP-35's `grep` over `cfe-local-build-status: failed` matches nothing and its report exists.

**Type:** fix • **Effort:** L • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-35 (FR-57); a fix, no new CAP; AD-1; AD-15; CFE Rule 1 + Rule 2 • EGM audit findings MAS-D-F4 and MAS-D-F8, accepted 2026-11-05
**Flag:** none (a fix carries no flag, `spec-feature-flag-governance` Q1); its spec records `flag-exempt: recipe-build`
**Recipes:** every recipe in CAP-35's scope, both tracks, that records `cfe-local-build-status: failed`. Known on `main` at `836a2ee286`: 33 records dated 2026-10 outside Story 25.17's list, 20 of them `opentelemetry-*` recipes whose Story 25.10 run table says success and 13 others, at least 10 of them single-maintainer. The 446 records dated 2026-08 are not examined; at least 7 look co-maintained by their local `recipe-maintainers` lists, among them `bandit`, `culsans` and `pylint-django`. The story counts them from the atlas.
**Surface:** `recipes/<name>/recipe.yaml` for each recipe rebuilt; the story spec's run record; the CFE retro surface (`.claude/skills/conda-forge-expert/CHANGELOG.md` and its version carriers)
**Spec:** `planning-artifacts/specs/spec-25-19-the-recipes-that-still-record-a-failed-build-get-their-own-build.md`
**Given** Story 25.17 rebuilt the recipes on its list, those 33 records remain, and Track A never ran through the tracked driver under CAP-35's terms: Story 25.1 ran on uncommitted `.cursor` scripts, Wave 0 repaired 78 recipes, and no tracked-driver report for Track A exists
**When** each track's scope is re-counted live from the atlas through `packages.feedstock_name`, and Track A's scope with every in-scope `failed` record runs through `pixi run -e local-recipes refresh-wave <manifest> --apply --gates --build --rebuild --force --report-dir <dir>`, because without `--rebuild` an `already-current` recipe finishes with no build and keeps its record
**Then** the build stamps come from the CFE tools, never by hand, the `report.json` ends every recipe in the ruled outcome set, and `grep -l 'cfe-local-build-status: failed'` over the scope matches none
**And** CAP-35's marker is dated at the recorded atlas snapshot only when that `grep` matches none over both tracks, the story lands a `retro(cfe):` commit with its CFE `CHANGELOG.md` entry, no feedstock or staged-recipes PR opens, and `pixi run --frozen -e pyforge-mason pyforge-mason-test` exits 0
**Ruling (operator, 2026-11-05):** `ydata-quality` is exempt by name from the `grep`: its upstream stops below the floor, so no build can run, and its `failed` record stands.
**Status:** done

### Story 25.20: refresh-wave records what a build did

As the maintainer of the feedstock refresh campaign,
I want `refresh-wave` to stamp a clean build with an unsolvable test environment as G95, and to stamp nothing when every variant is skipped,
So that a recipe's `cfe-local-build-*` record says what its build did.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-35 (FR-57); a fix, no new CAP; AD-1; CFE Rule 1 + Rule 2 • Found by Story 25.19's independent review, 2026-11-05
**Flag:** none (a fix carries no flag, `spec-feature-flag-governance` Q1)
**Surface:** `.claude/skills/conda-forge-expert/scripts/refresh_wave.py`, `.claude/skills/conda-forge-expert/tests/unit/test_refresh_wave.py`, and the CFE retro surface
**Spec:** `planning-artifacts/specs/spec-25-20-refresh-wave-records-what-a-build-did.md`
**Given** rattler-build reports an unsolvable test environment as `failed to setup test environment`, and a recipe with every variant skipped as `Starting build of 0 outputs` with exit 0
**When** `refresh-wave --build` classifies that output
**Then** the first stamps `build-clean-test-blocked` when an artifact exists, and the second reports `skipped`, stamps nothing and does not fail the run
**And** a failure before any artifact exists still stamps `failed`, and the change lands in a `retro(cfe):` commit with its tests and CHANGELOG entry
**Status:** done

### Story 25.21: refresh-wave keeps build logs, render-checks first and renders URL expressions

As the maintainer of the feedstock refresh campaign,
I want `refresh-wave` to keep each build's log, to report a recipe that fails to render before it spends a build, and to render a URL expression,
So that a wave names its causes without a shim, and needs no hand step for what the driver can do itself.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-35 (FR-57); a fix, no new CAP; AD-1; CFE Rule 1 + Rule 2 • Closes `DW-mason-25-19-2`
**Flag:** none (a fix carries no flag, `spec-feature-flag-governance` Q1); its spec records `flag-exempt: recipe-build`
**Surface:** `.claude/skills/conda-forge-expert/scripts/refresh_wave.py`, `.claude/skills/conda-forge-expert/scripts/recipe_editor.py`, their unit tests, and the CFE retro surface
**Spec:** `planning-artifacts/specs/spec-25-21-refresh-wave-keeps-build-logs-render-checks-first-and-renders-url-expressions.md`
**Given** Story 25.19 needed a logging shim, a scripted render pass and a scripted URL rewrite
**When** `refresh-wave` runs with `--build`, or with `--render-check` in a dry run
**Then** every build leaves a log in the report directory, each recipe that fails `rattler-build --render-only` ends `needs-review` with its error and spends no build, and a `${{ name[0] }}`-style URL renders as rattler-build renders it
**And** an expression the driver cannot render still reports `url-unrenderable`, no recipe body changes, and the change lands in a `retro(cfe):` commit with its tests and CHANGELOG entry
**Status:** done

### Story 25.22: The in-scope recipes take back what the identity mirror dropped

As the maintainer of the feedstock refresh campaign,
I want every in-scope recipe to carry its feedstock's dependencies and no unexplained patch file,
So that a recipe's build record is not green, or blocked, because of what a mirror lost.

**Type:** fix • **Effort:** S • **Deps:** Story 25.21 • **FR/AD:** spec-pyforge-mason CAP-35 (FR-57); a fix, no new CAP; AD-1; CFE Rule 1 + Rule 2 • Closes `DW-mason-25-19-3`
**Flag:** none (a fix carries no flag, `spec-feature-flag-governance` Q1); its spec records `flag-exempt: recipe-build`
**Recipes:** `clickclick`, `contextvars`, `django-ai-assistant`, `pdfplumber`, `pip-audit`, `pydeck`, `sqlalchemy-dremio`, `weasyprint`, `reactpy`, plus `apache-airflow-providers-google` and `conda` for their patch files
**Surface:** `recipes/<name>/` for each recipe above, and the CFE retro surface
**Spec:** `planning-artifacts/specs/spec-25-22-the-in-scope-recipes-take-back-what-the-identity-mirror-dropped.md`
**Given** commit `20b2f459fa` mirrored recipes from feedstocks and lost patches and dependencies
**When** each in-scope recipe is compared with the commit before it and with its live feedstock
**Then** each dependency the feedstock lists and no note explains is restored, and each patch file nothing names is reconnected or deleted with a dated reason
**And** each changed recipe's record is written by a `refresh-wave` build, what lies outside CAP-35's scope is counted and deferred, and no feedstock or upstream PR opens
**Status:** done

### Story 25.23: reactpy-django retires

As the maintainer of the feedstock refresh campaign,
I want the local-only `reactpy-django` recipe gone, with the patch that waited on that decision,
So that `reactpy-django`, whose `reactpy` pin can no longer solve, stops recording a build; `reactpy-router` has the same defect and stays deferred.

**Type:** fix • **Effort:** S • **Deps:** Story 25.22 • **FR/AD:** spec-pyforge-mason CAP-35 (FR-57); a fix, no new CAP; AD-1; CFE Rule 1 + Rule 2 • Closes `DW-mason-25-22-3`; operator ruling 2026-11-05, "Retire reactpy-django"
**Flag:** none (a fix carries no flag, `spec-feature-flag-governance` Q1); its spec records `flag-exempt: recipe-build`
**Recipes:** `reactpy-django` retired; `reactpy` loses its v2 patch file
**Surface:** `recipes/reactpy-django/`, `recipes/reactpy/`, and the CFE retro surface
**Spec:** `planning-artifacts/specs/spec-25-23-reactpy-django-retires.md`
**Given** the identity mirror replaced `reactpy` 2.0.0b13 with 1.1.0 and `reactpy-django` 6.0.0b1 pins `reactpy >=2.0.0b13`
**When** the operator rules that `reactpy-django` retires
**Then** `recipes/reactpy-django/` is removed, nothing in the repo depends on it, and `reactpy`'s v2 patch file goes with its reason
**And** `reactpy-router` 3.0.0b1 stays with its state deferred, `DW-mason-25-22-3` closes, and no feedstock or upstream PR opens
**Status:** done

## Epic 26: CFE's tests never ask GitHub whether a recipe maintainer exists (spec-pyforge-mason CAP-34)

Minted 2026-10-02 from the station Dream's entry of the same name, at the operator's request to chain the defects found
landing Phase 2. The same class as Epic 24: a CFE test whose verdict depends on its environment rather than the code.
**HARD boundaries:**
- The story goes through `conda-forge-expert` (Rule 1).
- Its code, tests, `CHANGELOG.md` entry and version carriers land in one `retro(cfe):` commit (Rule 2).
- It changes no runtime behaviour: CFE's validator keeps calling conda-smithy's real lint.
- It touches no `src/shared/packages/pyforge-mason/`, `pixi.toml`, `pixi.lock` or `recipes/**` file.
- 26.1 is a fix and carries no flag (`spec-feature-flag-governance` CAP-1, Q1).

Story 26.2 (2026-10-22) extends the epic to the two other network reads conda-smithy's lint makes, under the same
boundaries.

### Story 26.1: CFE's tests never ask GitHub whether a recipe maintainer exists

As a maintainer whose PR runs the CFE regression lane,
I want CFE's tests to answer conda-smithy's maintainer lookup locally,
So that GitHub declining an unauthenticated request from a CI runner never fails a test.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-34 (FR-56); AD-1; AD-15; CFE Rule 1 + Rule 2
**Surface:** `.claude/skills/conda-forge-expert/tests/conftest.py` (a fixture that stubs conda-smithy's maintainer and
team lookups for every test not marked `network`), a new regression test, and the CFE version carriers, all in one
`retro(cfe): …` commit.
**Given** `validate_recipe` runs conda-smithy's linter, whose `lint_recipe._maintainer_exists` and `_team_exists` ask
github.com, unauthenticated when no `GH_TOKEN` is set, and `cfe-regression-net` sets none
**When** the CFE test suite stubs both lookups for every test not marked `network`
**Then** `tests/integration/test_workflow_npm.py` and every other test that lints a recipe pass with no request to
github.com
**And** a regression test fails if a lookup reaches the network while the stub is in place; a `network`-marked test keeps
the real lookup; the `retro(cfe):` commit lands a CFE `CHANGELOG.md` semver entry; `pixi run --frozen -e pyforge-mason
pyforge-mason-test` green

### Story 26.2: CFE's tests never fetch conda-smithy's remote lint data

As a maintainer whose PR runs the CFE regression lane or a local `pr-preflight`,
I want CFE's tests to answer conda-smithy's hints and `bot`-schema reads locally,
So that a DNS failure for raw.githubusercontent.com never fails a test.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-34 (FR-56; no new CAP; a fix carries no
flag, `spec-feature-flag-governance` Q1); AD-1; AD-15; CFE Rule 1 + Rule 2
**Surface:** `.claude/skills/conda-forge-expert/tests/{conftest.py,_smithy_maintainer_stub.py}`, the vendored
`tests/fixtures/conda_smithy/cf_tick_schema.json` and its `cf_tick_schema.LICENSE`,
`tests/unit/test_stub_smithy_maintainer_lookups.py`, and the CFE version carriers
(`.claude/skills/conda-forge-expert/{CHANGELOG.md,SKILL.md,MANIFEST.yaml,config/skill-config.yaml}`), all in one
`retro(cfe): …` commit.
**Spec:** `planning-artifacts/specs/spec-26-2-cfe-s-tests-never-fetch-conda-smithy-s-remote-lint-data.md`
**Given** conda-smithy 3.62.0's lint fetches conda-forge-pinning's `linter_hints/hints.toml` for every recipe it lints,
and resolves a `conda-forge.yml` `bot:` block through a `$ref` to regro/cf-scripts' `cf_tick_schema.json`, both from
raw.githubusercontent.com, and Story 26.1's trap matches `github.com` only, so four tests fail with the network blocked
**When** the stub fixture answers the hints lookup with an empty table and points `CONDA_SMITHY_BOT_SCHEMA_URI` at a
vendored copy of `cf_tick_schema.json`, in the pytest process and in the conda-smithy child
**Then** `tests/integration/test_workflow_npm.py` and the stub tests pass with the network blocked (`unshare -rn`)
**And:**
- The trap matches `githubusercontent.com`; a test lints a recipe with a `bot:` block and makes no request.
- Validation against the vendored schema still rejects a malformed `bot` block.
- A `network`-marked test compares the vendored schema with upstream, and sees conda-smithy's real lookups.
- Each of these fails a named test: dropping the hints stub from the fixture, dropping it from the sitecustomize,
  dropping the `CONDA_SMITHY_BOT_SCHEMA_URI` env var.
- The `retro(cfe):` commit lands a CFE `CHANGELOG.md` PATCH entry (v8.101.4).
- `pixi run --frozen -e pyforge-mason pyforge-mason-test` is green.
**Status:** done

## Epic 27: Phase 4+5 of the deferral burn-down: mason's open medium and low deferrals

Minted 2026-10-03 from the station Dream's entry of the same date, on the operator's Phase 4+5 ruling: the open medium
deferrals (Phase 4) and the open low ones (Phase 5) are fixed where they sit, as fewer, larger stories of at most about
30 rows each, split by package area, with the CFE-surface rows in their own story so its `retro(cfe):` landing stays
separate. Counted with a parser over this station's `deferred-work-ledger.md`: 20 open medium and 42 open low rows. 61
are placed below. DW-PRESENTON-PHASE0-1 is not: its exits 1, 2, 4 and 5 and the formal closure of 6(a) wait on decisions and access outside this repo (a benching decision, the customer's JFrog allowlist, a content review), and the Dream it gates is archived; no story can close it with a fix. Operator ruling 2026-10-03, after the mint: the six rows in Story 27.2 that only an independent follow-up review of an already-landed story can close (DW-FRR-7-1, DW-FRR-7-2, DW-FRR-24-1, DW-FU-5-5, DW-FRR-12-5, DW-FRR-12-6) leave that story and stay open for a separate per-station review batch, so 55 rows are now placed.
**HARD boundaries:**
- Both stories are `fix` stories: no new CAP and no flag (`spec-feature-flag-governance` CAP-1, Q1).
- A row closes only with a `resolution:` naming its story and a `verified:` line citing the line that fixed it, or,
  where Story 15.1 retired the surface or another station's landed story delivered it, the line that records that.
- Story 27.2 goes through `conda-forge-expert` (Rule 1) and lands its CFE edits in one `retro(cfe):` commit with a CFE
  `CHANGELOG.md` semver entry (Rule 2, AD-15).
- No commit touches both `src/shared/packages/pyforge-mason/` and the CFE surface (`mason-cfe-surface-check`): the
  package is 27.1's, the CFE surface 27.2's.
- No feedstock, staged-recipes or upstream PR opens without an explicit ask.

### Story 27.1: Mason's package and the repo tooling it owns close their open deferrals

As the operator burning down mason's deferred-work ledger,
I want every open medium and low row on Mason's package and the repo tooling it owns fixed where it sits,
So that each row closes on the line that fixed it and the ledger keeps only what is still open.

**Type:** fix • **Effort:** L • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-4, CAP-5, CAP-7, CAP-16 (no new CAP; a fix carries no flag, `spec-feature-flag-governance` Q1); AD-1; AD-3; AD-15
**Surface:** `src/shared/packages/pyforge-mason/` (`cli.py`, `errors.py`, `engines/condalock.py`, `tests/unit/`, `tests/meta/`), `src/shared/packages/django-mason/` (only if DW-16-3-1 is red on main), `scripts/cfe_rebuild_guard_check.py` and its test, the installer-owned `_bmad/skf/shared/scripts/` files DW-12-3-1 and DW-12-1-3 name with tests under `tests/scripts/`, and the deferred-work rows it closes. No CFE-surface path.
**Spec:** `planning-artifacts/specs/spec-27-1-mason-s-package-and-the-repo-tooling-it-owns-close-their-open-deferrals.md` (the row-by-row fixes)
**Closes (22; 11 medium, 11 low):** DW-4-4-11, DW-4-4-13, DW-4-4-6, DW-4-4-7, DW-4-4-8, DW-4-4-9, DW-4-4-12, DW-4-4-10, DW-4-4-5, DW-16-3-1, DW-12-7-3, DW-CANOPY-2026-08-24, DW-13-2-2, DW-12-1-1, DW-12-2-2, DW-12-4-3, DW-12-4-4, DW-12-4-2, DW-12-8-1, DW-7-2-3, DW-12-3-1, DW-12-1-3
**Given** the rows above, each read against the live code first
**When** each is fixed where its code lives
**Then** `environment lock` exits 1 after a failed solve, `--format json` prints a JSON error envelope, the conda-lock check engine never blames the user's lockfile for a temp-copy failure, the config-file meta-guard catches `yaml.unsafe_load`, and the CFE-rebuild guard opens the brief it certifies and walks no history when no slice has one
**And** each row closes with a `resolution:` naming this story and a `verified:` line citing the line that fixed it (or, for a row Story 15.1 superseded or steward delivered, the line that records it); no commit touches the CFE surface; `pixi run --frozen -e pyforge-mason pyforge-mason-test` green

### Story 27.2: CFE, its failure catalog and the closed rebuild campaign's records close their open deferrals

As the operator burning down mason's deferred-work ledger,
I want every open medium and low row on conda-forge-expert, its failure catalog and the closed CFE-rebuild campaign's records fixed where it sits,
So that each row closes on the line that fixed it and the ledger keeps only what is still open.

**Type:** fix • **Effort:** L • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-14, CAP-17, CAP-19, CAP-21, CAP-22, CAP-23, CAP-34 (no new CAP; a fix carries no flag, `spec-feature-flag-governance` Q1); AD-1; AD-15; CFE Rule 1 + Rule 2
**Surface:** `.claude/skills/conda-forge-expert/` (`scripts/failure_catalog_generator.py`, `config/failure-catalog.yaml`, `quickref/commands-cheatsheet.md`, tests, the version carriers) in one `retro(cfe): …` commit; `scripts/failure_catalog_check.py` and its test; `_bmad-output/projects/pyforge-marshal/.sync-baseline.json` (re-stamped); `epics.md` § Story 5.4's SM-4 record; the campaign records under `specs/spec-conda-forge-expert-rebuild/` (`campaign-state.yaml`, `slice-map.md`, its `.memlog.md`, `SPEC.md` by `bmad-spec` only) and `specs/spec-12-5-…`; and the deferred-work rows it closes. No `src/shared/packages/pyforge-mason/` path.
**Spec:** `planning-artifacts/specs/spec-27-2-cfe-its-failure-catalog-and-the-closed-rebuild-campaign-s-records-close-their-open-deferrals.md` (the row-by-row fixes)
**Closes (25; 8 medium, 17 low):** DW-7-1-1, DW-7-1-2, DW-7-1-3, DW-7-1-4, DW-7-2-1, DW-7-2-2, DW-12-2-3, DW-17-2-1, DW-5-4-1, DW-15-1-1, DW-13-2-3, DW-12-1-2, DW-12-6-1, DW-12-6-4, DW-12-6-3, DW-12-6-2, DW-12-4-1, DW-12-5-1, DW-12-5-2, DW-12-5-3, DW-12-5-4, DW-12-5-5, DW-12-7-1, DW-12-7-2, DW-12-3-2
**Given** the rows above, each read against the live tree first, and `conda-forge-expert` invoked before any CFE edit (Rule 1)
**When** each CFE row is fixed with a test and the campaign records are corrected with dated notes
**Then** the failure catalog's signatures diagnose, it carries `schema_version: 1`, its check resolves every spelling of a check code and tells drift from a broken generator by exit code, the cheatsheet names `test-ci`, and the campaign's resume header says the campaign is closed
**And** every CFE-surface edit lands in one commit whose subject starts `retro(cfe):` with a CFE `CHANGELOG.md` semver entry; each row closes with a `resolution:` naming this story and a `verified:` line citing the line that fixed it (or, for a surface Story 15.1 retired, the line that records it); `pixi run --frozen -e pyforge-mason pyforge-mason-test` green

## Epic 28: The CFE-rebuild guard reads a SHA field whatever type YAML gives it (spec-pyforge-mason CAP-16)

Minted 2026-10-09 from the station Dream's entry of the same name, on the operator's ruling of that day ("yes mint both
stories and keep going"). `scripts/cfe_rebuild_guard_check.py` is CAP-16's detector. Its own epics are done: Epic 6
(Story 6.2, clauses (a) to (c)) and Epic 12 (Story 12.4, clause (d)). Story 27.1 added clause (b') under CAP-16. A fix
story on a done epic breaks the ledger detectors, so this new epic carries the fix.
**HARD boundaries:**
- 28.1 touches only `scripts/cfe_rebuild_guard_check.py` and `tests/scripts/test_cfe_rebuild_guard_check.py`.
- The guard is repo tooling, not the CFE surface: no `retro(cfe):` commit and no CFE `CHANGELOG.md` entry.
- No `src/shared/packages/pyforge-mason/`, `campaign-state.yaml`, `pixi.toml`, `pixi.lock` or `recipes/**` file
  changes.
- 28.1 is a fix and carries no flag (`spec-feature-flag-governance` CAP-1, Q1).

### Story 28.1: The rebuild guard reads a SHA field whatever type YAML gives it

As the maintainer whose PR runs the `scripts-suite` job,
I want the CFE-rebuild guard to read a SHA the same way whether YAML loaded it as a string or a number,
So that a brief that names its retro never gets a false `brief-defect`, and the guard's own test never flakes.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-16 (no new CAP; a fix carries no
flag, `spec-feature-flag-governance` Q1); AD-1; AD-15
**Surface:** `scripts/cfe_rebuild_guard_check.py` and `tests/scripts/test_cfe_rebuild_guard_check.py`. No CFE-surface
path, and no Mason package path.
**Spec:** `planning-artifacts/specs/spec-28-1-the-rebuild-guard-reads-a-sha-field-whatever-type-yaml-gives-it.md`
**Given** PyYAML's `safe_load` reads an unquoted all-digit SHA prefix (`commit: 4139357790`) as an `int`, and
`_amendment_sha_tokens` keeps only `str` values. PR #2031's `scripts-suite` job failed
`test_brief_must_name_every_retro_at_or_older_than_the_pointer` that way (Detectors run 37990293221), and it fails
whenever the older retro's 10-character prefix is all digits and loads as an int (all-digit prefixes come up in about
0.9% of runs).
**When** the guard reads every SHA from YAML through one reader, and compares every pair of SHAs with one rule.
**Then:**
- An int-loaded SHA field or list item (never a `bool`) matches exactly like a string one. A decimal int reads as its
  decimal string. An octal- or binary-shaped token (`0123456701`, `0b10110101`), which PyYAML loads as `21913025` and
  `181`, reads as written.
- A bool, float or null is never a SHA.
- `brief_mirrored_through` is read the same way in clauses (b) and (b').
- Two hex tokens of at least ten characters name the same commit when one is a prefix of the other, so clause (b)'s
  own remedy, a 10-character prefix, clears its finding.

**And:**
- Deterministic tests pin each form with fixed SHAs and no commits.
- The existing test passes unchanged for any SHA, and each new test fails against `origin/main`'s script first.
- `pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test` and `pixi run --frozen -e pyforge-mason
  pyforge-mason-test` are green.

**Status:** done

## Epic 29: pwndbg's pip check holds: a local pwntools carries the upstream unicorn fix (fix under spec-pyforge-mason CAP-18 and CAP-23)

Minted 2026-10-12 from the station Dream's entry of the same name, on the operator's rulings of that day ("Fix the
unicorn conflict"; "Backport #2721 locally (Recommended)"). `recipes/pwndbg` landed in PR #2168 with `pip_check: false`,
because pwndbg 2026.09.15 needs `unicorn>=2.1.4` and pwntools 4.15.0 excludes 2.1.3 and 2.1.4. pwntools fixed that on
its `stable` branch (Gallopsled/pwntools#2721) but has not released it. **HARD boundaries:**
- 29.1 touches `recipes/pwntools/**` (new), `recipes/pwndbg/**`, the `context.python_min` line of `recipes/niche-elf`
  and `recipes/gdb-pt-dump` (pwndbg's local prerequisites, both below conda-forge's 3.11 floor), and the CFE retro
  surface in its own `retro(cfe):` commit.
- Local only. A green local build on linux-64 ends the story. No feedstock, staged-recipes or upstream PR is opened
  without an explicit ask.
- `recipes/pwntools/meta.yaml` stays a verbatim copy of the feedstock's. Only the v1 `recipe.yaml` carries the patch.
- No `src/shared/packages/pyforge-mason/`, `pixi.toml` or `pixi.lock` file changes.
- 29.1 is a fix and carries no flag (`spec-feature-flag-governance` CAP-1, Q1).

### Story 29.1: pwndbg passes pip check with a local pwntools that carries the upstream unicorn fix

As the operator who runs pwndbg and pwntools in one environment,
I want a pwntools build that accepts unicorn 2.1.4 and refuses MIPS emulation on it, and a pwndbg recipe whose
dependencies `pip check` accepts,
So that the environment is consistent and pwntools raises a clear error where it used to segfault.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-18 and CAP-23 (no new CAP; a fix
carries no flag, `spec-feature-flag-governance` Q1); AD-1; AD-15; CFE Rule 1 + Rule 2
**Surface:** `recipes/pwntools/**` (new: `meta.yaml`, `recipe.yaml`, `patches/`, `test_mips_guard.py`),
`recipes/pwndbg/recipe.yaml`, `recipes/niche-elf/recipe.yaml` and `recipes/gdb-pt-dump/recipe.yaml` (their
below-floor `context.python_min` only), and the CFE retro surface (`.claude/skills/conda-forge-expert/{CHANGELOG.md,SKILL.md,MANIFEST.yaml,config/skill-config.yaml,config/failure-catalog.yaml}`,
`pypi_conda_mappings/{custom.yaml,different_names.json}`, `scripts/name_resolver.py`, and the tests
`tests/unit/test_name_resolver.py`, `tests/meta/{test_no_redundant_python_min.py,test_skill_md_consistency.py,test_split_distribution_run_deps.py}`),
committed only in `retro(cfe): …` commits.
**Spec:** `planning-artifacts/specs/spec-29-1-pwndbg-passes-pip-check-with-a-local-pwntools-that-carries-the-upstream-unicorn-fix.md`
**Given** pwndbg 2026.09.15 requires `unicorn>=2.1.4,<3`, pwntools 4.15.0 requires `unicorn>=2.0.1, !=2.1.3, !=2.1.4`,
conda-forge's newest `python-unicorn` is 2.1.4, and `recipes/pwndbg` lists `unicorn` (the C library) with
`pip_check: false`
**When** `recipes/pwntools` builds pwntools 4.15.0 from the PyPI sdist with Gallopsled/pwntools#2721 applied as a source
patch at build number 1, and `recipes/pwndbg` depends on `python-unicorn >=2.1.4,<3` with `pip_check: true`
**Then** both build green on linux-64 with `pixi run -e local-recipes recipe-build`, the pwndbg test environment resolves
the local pwntools with `python-unicorn` 2.1.4, and `pip check` passes there
**And:**
- The built pwntools wheel metadata reads `Requires-Dist: unicorn>=2.0.1`, and its `pwnlib/elf/plt.py` raises
  `OSError` for a MIPS ELF on unicorn 2.1.3 or 2.1.4.
- Both recipes pass `validate_recipe`, `optimize_recipe` and the CI-parity lint. Each CFE block records the real build.
- The story's `retro(cfe):` commit lands a CFE `CHANGELOG.md` semver entry.
- `pixi run --frozen -e pyforge-mason pyforge-mason-test` is green.

**Status:** done

## Epic 30: Recipes that import playwright depend on playwright-python (fix under spec-pyforge-mason CAP-18 and CAP-23)

Minted 2026-10-12 from the station Dream's entry of that day (later), on the operator's ask "Do this task here: Audit
16 recipes that depend on conda playwright". Story 29.1's G107 check declares the `playwright` / `playwright-python`
pair without linting it. **HARD boundaries:**
- 30.1 touches the run dependencies and CFE blocks of the 15 recipes it names, three recipe defects found on the way
  (md2pdf-mermaid's missing LICENSE, universal-document-mcp's build script, openhands-ai's `noarch_platforms`), and
  the CFE retro surface in `retro(cfe):` commits only.
- Local only. No feedstock, staged-recipes or upstream PR is opened without an explicit ask.
- No `src/shared/packages/pyforge-mason/`, `pixi.toml` or `pixi.lock` file changes.
- 30.1 is a fix and carries no flag (`spec-feature-flag-governance` CAP-1, Q1).

### Story 30.1: Recipes that import playwright depend on playwright-python

As the operator who installs these recipes from the local channel,
I want every recipe whose package imports `playwright` to depend on the bindings, not on the Node CLI alone,
So that `import playwright` works in the installed environment and `pip check` can pass.

**Type:** fix • **Effort:** M • **Deps:** 29.1 • **FR/AD:** spec-pyforge-mason CAP-18 and CAP-23 (no new CAP; a fix
carries no flag, `spec-feature-flag-governance` Q1); AD-1; AD-15; CFE Rule 1 + Rule 2
**Surface:** `recipes/{botright,cuga,dataframe_image,install-playwright,markdown_convert,mcp-docs,md2pdf-mermaid,mermaid-cli,open-webui,openhands-ai,playwright-mcp,playwright-mcp-server,pytest-playwright-asyncio,universal-document-mcp,xync-client}/recipe.yaml`,
`recipes/md2pdf-mermaid/LICENSE` (new), `recipes/openhands-ai/conda-forge.yml`,
and the CFE retro surface (`.claude/skills/conda-forge-expert/**`) in `retro(cfe):` commits.
**Spec:** `planning-artifacts/specs/spec-30-1-recipes-that-import-playwright-depend-on-playwright-python.md`
**Given** conda-forge `playwright` is the Node CLI with no Python module, and `playwright-python` is the bindings and
depends on it; the 15 named upstreams list PyPI `playwright` in `requires_dist`; and Story 29.1's
`test_split_distribution_run_deps.py` declares the pair without linting it
**When** each recipe lists `playwright-python` with its upstream spec in place of `playwright`, and the pair is marked
`lint_wrong_half: true`, exempting the bindings' own recipe
**Then** the check passes, and putting bare `playwright` back in any of the 15 fails it
**And:**
- Each recipe whose other dependencies resolve builds green on linux-64 with `pip check`. Any that cannot records its
  blocker in its CFE block.
- Each changed recipe passes `validate_recipe`, except playwright-mcp, whose license lint is its recorded blocker.
- `recipes/playwright-python` is unchanged.
- The story's `retro(cfe):` commit lands a CFE `CHANGELOG.md` semver entry.
- `pixi run --frozen -e pyforge-mason pyforge-mason-test` is green.

**Status:** done

## Epic 31: CFE's fleet-picture ATTENTION test stubs the CI-pause probe (fix under spec-pyforge-mason CAP-23)

Minted 2026-10-14 from the station Dream's entry of the same date, on a test failure measured on clean `main`: doctor
Story 45.1 (`pyforge-doctor:CAP-89`) added `ci_pause_drift_findings()` to `scripts/fleet_picture.py`'s `main()`, and
`tests/meta/test_fleet_picture_main_attention.py` did not stub it. The fix was implemented before the chain was
written, so the story is minted at `done`, as Story 24.1 was (operator ruling 2026-09-29). **HARD boundaries:**
- The story goes through `conda-forge-expert` (Rule 1).
- Its test change, `CHANGELOG.md` entry and version carriers land in one `retro(cfe):` commit (Rule 2).
- Tests only: `scripts/fleet_picture.py` and every CFE script stay unchanged.
- It touches no `src/shared/packages/pyforge-mason/`, `pixi.toml`, `pixi.lock` or `recipes/**` file.
- 31.1 is a fix and carries no flag (`spec-feature-flag-governance` CAP-1, Q1).

### Story 31.1: The fleet-picture ATTENTION test stubs the CI-pause probe

As a maintainer whose PR runs the CFE regression lane,
I want the fleet-picture ATTENTION test to stub every probe `main()` calls,
So that a probe another station adds to `main()` does not turn the lane red on every PR.

**Type:** fix • **Effort:** XS • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-23 (no new CAP; a fix carries no
flag, `spec-feature-flag-governance` Q1); AD-1; AD-15; CFE Rule 1 + Rule 2
**Surface:** `.claude/skills/conda-forge-expert/tests/meta/test_fleet_picture_main_attention.py` and the CFE version
carriers (`.claude/skills/conda-forge-expert/{CHANGELOG.md,SKILL.md,MANIFEST.yaml,config/skill-config.yaml}`), all in
one `retro(cfe): …` commit.
**Spec:** `planning-artifacts/specs/spec-31-1-the-fleet-picture-attention-test-stubs-the-ci-pause-probe.md`
**Given** `main()` calls `ci_pause_drift_findings()` between the dream-chain and sibling-dreams probes and appends
`could not check CI pauses` when it raises, and the test's `_PROBES` tuple does not list it, so all three tests fail on
clean `main`
**When** `_PROBES` lists `ci_pause_drift_findings` in `main()`'s call order, the sentinel test stubs it with one
`ci-pause-drift` finding, and both expected `watch` lists name its line in that order
**Then** the three tests pass, and the CFE meta suite passes
**And:**
- No assertion is skipped, marked `xfail` or weakened.
- Dropping the CI-pause `watch.append` from `main()` fails the sentinel test, and renaming its degrade line fails the
  raising test.
- The `retro(cfe):` commit lands a CFE `CHANGELOG.md` PATCH entry (v8.100.4).
- `pixi run --frozen -e pyforge-mason pyforge-mason-test` is green.

**Status:** done

## Epic 32: The mason PRD's FR arrows name the capabilities the Spec carries

Minted 2026-10-25 from the station Dream's entry of the same date (the PRD's section 4.7 arrows were mapped by section,
not traced), at the operator's ruling "Do rows 1-5 in one PR". The 2026-09-17 one-chain fold gave every FR in § 4.7
"Seam enforcement" the arrow `← CAP-7`, and three of them (FR-48, FR-49, FR-50) are realized by other capabilities. A
chore under `spec-one-chain-per-station` CAP-5 and CAP-3: no CAP is minted and no flag is added. It is a new epic
because the concern is the PRD's traceability, not any capability epic. **HARD boundaries:**
- Only the three approved arrows change; no FR title, body or number moves.
- No `SPEC.md` change and no detector rule change.
- It touches no CFE file, `src/shared/packages/pyforge-mason/`, `pixi.toml` or `recipes/**` file.

### Story 32.1: Every mason PRD FR arrow names the Spec capability that realizes it

As the operator reading the mason PRD to learn which capability a requirement serves,
I want every `FR-n ← CAP-m` arrow to name the capability the Spec actually carries,
So that a requirement traces to its contract instead of to the section the fold mapped it from.

**Type:** chore • **Effort:** XS • **Deps:** — • **FR/AD:** spec-one-chain-per-station CAP-5 (FRs derive from CAPs) and CAP-3 (the station fold procedure) • Dream 2026-10-25 (the PRD's section 4.7 arrows were mapped by section, not traced) • operator ruling 2026-10-25
**Flag:** none (`spec-feature-flag-governance` Q1, a chore)
**Surface:** `planning-artifacts/prds/prd-pyforge-mason-2026-07-25/prd.md` (three FR headings and a currency-reconciliation section); the spine and epics `updated:` re-stamps
**Spec:** `planning-artifacts/specs/spec-32-1-every-mason-prd-fr-arrow-names-the-spec-capability-that-realizes-it.md`
**Given** `fd06415e4d`, where the fold commit `e062c19c9d` gave FR-48, FR-49 and FR-50 the arrow `← CAP-7` with the rest of § 4.7
**When** the story lands
**Then** each of the three headings carries the arrow in the spec-pyforge-mason memlog's 2026-10-25 table, and every cited CAP exists
**And** doctor's `fr-without-cap` and the planning detectors stay green
**Status:** done

## Epic 33: The mason Spec's capability text is whole again, and its NFRs get an owner (spec-one-chain-per-station CAP-5 amended, CAP-3)

Minted 2026-10-26 from the station Dream's entry of the same date and the operator's rulings of 2026-10-26 on the FR-arrow re-audit. Story 32.1 traced mason's FR arrows; Story 33.1 restores the 8 capability bullets the 2026-09-17 fold cut at their first line, and Story 33.2 (`backlog`, ruling (c)) arrows the 16 NFR lines to the capabilities they bound so the upgraded `fr-without-cap` baseline has a mason owner. A chore epic under `spec-one-chain-per-station` CAP-5 as amended; no CAP, no flag, no PRD requirement changes in 33.1.
**HARD boundaries:**
- `SPEC.md` is never hand-edited: memlog correction, then the script render, both self-validate passes logged; 27 capability lines before and after.
- No CAP id, order, provenance or status moves.

### Story 33.1: The mason Spec's fold-cut capability text is restored

As a reader who opens a mason capability to learn what it guarantees,
I want every capability block in `spec-pyforge-mason/SPEC.md` to carry the full intent and success the 2026-09-17 fold cut,
So that a PRD arrow's target says what it realizes, and the detector's title-overlap guard reads whole text.

**Type:** chore • **Effort:** XS • **Deps:** — • **FR/AD:** spec-one-chain-per-station CAP-5 (amended 2026-10-26) and CAP-3 (the station fold procedure); spec-pyforge-mason's capabilities (their text; no CAP minted)
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `planning-artifacts/specs/spec-pyforge-mason/SPEC.md` (8 cut intent/success bullets rejoined; by script from `git show e062c19c9d^`, every id, order and provenance line stable); `.memlog.md`; PRD, spine and epics re-stamps (chain currency; no FR, AD or story text changes)
**Spec:** `planning-artifacts/specs/spec-33-1-the-mason-spec-s-fold-cut-capability-text-is-restored.md`
**Given** at `92fa3edbbd` the fold (`e062c19c9d`) left 8 cut intent/success bullets rejoined
**When** the restore script rejoins each cut bullet to its pre-fold source text (and adds the bullets the fold dropped from the source block)
**Then** every intent and success is the source's full text, and no capability block lacks its intent or success
**And** the capability line count is unchanged; no id, order, provenance line or status moves; `chain-completeness`, `chain-currency` and `detectors-ci` stay green
**Status:** done

### Story 33.2: Every mason NFR names the capabilities it bounds

As a reader who asks which capability a mason NFR bounds,
I want each of the 16 NFR lines (`NFR-1`..`NFR-16`) to cite the capability or capabilities whose success it bounds,
So that the NFR tier derives from capabilities the way the FR tier does, and the baseline's arrowless population for this station reaches zero.

**Type:** chore • **Effort:** S • **Deps:** 33.1 • **FR/AD:** spec-one-chain-per-station CAP-5 (amended 2026-10-26: an NFR cites the CAP(s) it bounds); CHAIN-STANDARD § 6 and § 12; the mason capabilities each NFR bounds, traced
**Flag:** none (`type: chore`)
**Surface:** `_bmad-output/projects/pyforge-mason/planning-artifacts/prds/prd-pyforge-mason-2026-07-25/prd.md` (the 16 NFR lines (`NFR-1`..`NFR-16`) gain `← CAP-m` traced from each capability's success); `docs/governance/fr-baseline.json` (`projects.pyforge-mason` loses the ids through `scripts/fr_baseline.py --prune`)
**Spec:** `planning-artifacts/specs/spec-33-2-every-mason-nfr-names-the-capabilities-it-bounds.md`
**Given** none of the 16 NFR lines (`NFR-1`..`NFR-16`) cites a capability (measured 2026-10-26), so they sit in `fr-baseline.json`'s `projects` map as the pre-rule population (ruling (c))
**When** each NFR is traced against the Spec's capability successes
**Then** every NFR line carries `← CAP-m`, each cited CAP is a definition line in `spec-pyforge-mason/SPEC.md`, and the independent review reads each arrow
**And** `scripts/fr_baseline.py --prune` drops the ids from the baseline; `fr-without-cap` stays green
**Status:** backlog

## Epic 34: The atlas's dependency graph and bot health read the conda-forge bot's split repos (fix under spec-pyforge-mason CAP-24)

Minted 2026-10-26 from the station Dream's entry of the same date, on a `pr-preflight` failure two worktrees hit that
day: `test_atlas_clis_smoke.py::test_whodepends_reverse_json` found no row, because the `dependencies` table was empty in
every local `cf_atlas.db`. GitHub now redirects `regro/cf-graph-countyfair` to `conda-forge/conda-forge-bot-data`,
which holds none of the bot's graph; CFE's atlas phases still downloaded it, and Phase J committed an empty table. The
fix was implemented before the chain was written, so the story is minted at `done`, as Stories 24.1 and 26.2 were
(operator ruling 2026-09-29). **HARD boundaries:**
- The story goes through `conda-forge-expert` (Rule 1).
- Its code, tests, docs, `CHANGELOG.md` entry and version carriers land in one `retro(cfe):` commit (Rule 2).
- `.claude/skills/conda-forge-expert/` only: no `src/shared/packages/` (pyforge-atlas keeps its own reader),
  `pixi.toml`, `pixi.lock` or `recipes/**` file.
- 34.1 is a fix and carries no flag (`spec-feature-flag-governance` CAP-1, Q1).

### Story 34.1: The atlas reads the conda-forge bot's split graph repos

As a maintainer who asks the atlas what depends on a package,
I want the atlas phases to read the bot's graph from the repos it now lives in, and to refuse a source that holds none of it,
So that `whodepends` answers, and a moved upstream never empties a table again without a word.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-24 (atlas intelligence; no new CAP; a
fix carries no flag, `spec-feature-flag-governance` Q1); AD-1; AD-15; CFE Rule 1 + Rule 2
**Surface:** `.claude/skills/conda-forge-expert/scripts/{_cf_graph_source.py (new),conda_forge_atlas.py,_cf_graph_versions.py,bootstrap_data.py}`,
`.claude/skills/conda-forge-expert/tests/unit/{test_cf_graph_split_repos.py (new),test_atlas_clis_smoke.py,test_phase_e_python_min.py}`,
the atlas docs (`reference/atlas-phases-overview.md`, `guides/atlas-operations.md`, `reference/conda-forge-ecosystem.md`),
gotcha G123 and the CFE version carriers (`.claude/skills/conda-forge-expert/{CHANGELOG.md,SKILL.md,MANIFEST.yaml,config/skill-config.yaml,config/failure-catalog.yaml}`),
all in one `retro(cfe): …` commit.
**Spec:** `planning-artifacts/specs/spec-34-1-the-atlas-reads-the-conda-forge-bot-s-split-graph-repos.md`
**Given** GitHub serves `conda-forge/conda-forge-bot-data` for `regro/cf-graph-countyfair`, whose archive holds no
`node_attrs/`, `pr_info/` or `version_pr_info/`, and Phase J deletes the `dependencies` table before it re-inserts
**When** Phase E fetches `conda-forge/conda-forge-bot-data-{node_attrs,pr_info,version_pr_info,pr_json}`, validates
each archive's top directory before it replaces the cache, and Phases E, H (cf-graph mode), J and M read the split
records
**Then** `whodepends python --reverse` returns rows on a refreshed atlas, and `test_whodepends_reverse_json` passes there
**And:**
- A source with no record replaces no data: Phase J keeps its table, Phases E, H and M write nothing, and each says why.
  Phase M also writes nothing from a partial set of `pr_info`, `version_pr_info` and `pr_json`.
- A download from a redirected repo, or a truncated one, is rejected and the previous cache is kept; every download
  attempt starts from byte 0.
- Phase M resolves live bot PRs from `-pr_json`, decoding only the referenced ids.
- Phase J writes `test` edges from the recipe's test section (v0 `test.requires`, v1 `tests[].requirements`).
- On a built atlas whose `dependencies` table is empty and that has no split `node_attrs` cache yet,
  `test_whodepends_reverse_json` skips, naming `PHASE_E_ENABLED=1 pixi run -e local-recipes build-cf-atlas` and the
  `atlas-phase E` / `atlas-phase J` refresh. With the split cache present, an empty table fails the test.
- The new tests pass with the network blocked (`unshare -rn`).
- The `retro(cfe):` commit lands a CFE `CHANGELOG.md` MINOR entry (v8.102.0) with gotcha G123.
- `pixi run --frozen -e pyforge-mason pyforge-mason-test` is green.
**Status:** done

## Epic 35: The archived mason Dreams live in one archive home (spec-one-chain-per-station:CAP-11)

Minted 2026-10-26 from `docs/governance/spec-one-chain-per-station/SPEC.md`, capability spec-one-chain-per-station:CAP-11 (owner Dream
`docs/dreams/one-chain-per-station.md`, `owner: guild`) and that Dream's entry of the same date: a Dream is live in
`docs/dreams/` or archived under `archive/docs/dreams/`, never both, and a folded satellite leaves the live tree only
once its whole body sits verbatim in a dated section of its station Dream (CHAIN-STANDARD §11; doctor's
`fold-complete` check, Story 36.1, proves it). On 2026-10-26, at `97c8211773`, 12 mason Dreams under `docs/dreams/`
still read `status: archived` — the satellites the 2026-09-16/17 fold absorbed and left in place behind a
`Consolidated into` banner. Mason mints no CAP and registers no FR for this story: the CAP is the Guild Spec's,
enumerated here and in that Spec's `.memlog.md`, as the relay epics of 2026-09-29 do (doctor Epic 36, marshal Epic 75,
herald Epic 33). One of the eight station stories of the 2026-10-26 one-PR move (the #2240 / #2319 / #2322 shape).
**HARD boundaries:** every move is a `git mv`; a body is pasted verbatim with its headings demoted one level, never
trimmed; a moved file keeps its frontmatter and loses only the one-chain fold banner; dated records (memlogs, story
specs, epic bodies, PRD prose, ledgers, research) keep the path they were written with; `SPEC.md` is never
hand-edited (memlog event, then the anchor-asserting script render, both self-validate passes logged). The story is a
`chore`.

### Story 35.1: Mason's twelve archived Dreams leave the live tree

As a reader of `docs/dreams/`,
I want mason's 12 archived satellite Dreams to live under `archive/docs/dreams/<same name>`, each with its whole body verbatim in `docs/dreams/pyforge-mason.md`,
So that the live tree holds live Dreams only and nothing a satellite said is lost.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-one-chain-per-station:CAP-11 (CHAIN-STANDARD §11: one archive home; a fold is complete before the file moves; readers follow the move); no mason CAP or FR
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `docs/dreams/pyforge-mason.md` (12 dated 2026-10-26 sections, one per satellite whose long paragraphs were not all there: the body verbatim, headings demoted one level, the fold banner left out); `archive/docs/dreams/<slug>.md` × 12 (each moved with `git mv`, its banner stripped, its frontmatter unchanged); `docs/dreams/README.md` (the 12 interim rows leave with their files); `specs/spec-pyforge-mason/SPEC.md` (`surface:` and `covers-dreams:` entries name the archive paths) and the 12 absorbed pointer Specs whose `owner-dream:` named a moved file; `.memlog.md` (the surface reconcile); `prds/prd-pyforge-mason-2026-07-25/prd.md` frontmatter (`dream:` names the archive copy of `packaging-factory`), `src/shared/packages/pyforge-mason/README.md` (the practice line)
**Spec:** `planning-artifacts/specs/spec-35-1-mason-s-twelve-archived-dreams-leave-the-live-tree.md`
**Given** at `97c8211773` 12 mason Dreams under `docs/dreams/` read `status: archived`, every one with paragraphs nowhere but in the archived file — measured with `fold-complete`'s own `long_paragraphs`
**When** each incomplete body is pasted verbatim into a dated section of `docs/dreams/pyforge-mason.md` and every one of the 12 moves to `archive/docs/dreams/`
**Then** `fold-complete` reads each of the 12 as a complete fold and no mason Dream in `docs/dreams/` reads `status: archived`; every live pointer that named a moved file names its archive path
**And** `dreams-hygiene`, `dream-chain`, `chain-sprawl` (its baseline pruned), `governance-currency`, `spec-surface`, `chain-completeness`, `chain-currency` and `detectors-ci` stay green
**Status:** done

## Epic 36: The absorbed mason Spec folders live in one archive home (spec-one-chain-per-station:CAP-11)

Minted 2026-10-27 from `docs/governance/spec-one-chain-per-station/SPEC.md` (spec-one-chain-per-station:CAP-11; owner Dream
`docs/dreams/one-chain-per-station.md`, `owner: guild`) and that Dream's entry of the same date: everything the fleet retires
leaves the live tree for `archive/<original path>`, and after the archived Dreams (PR #2328) come the absorbed and archived
Spec folders, each with its memlog and its companions (CHAIN-STANDARD §11 step 2). On 2026-10-27, at `9dd0a8f1f9`, 11
`status: absorbed` Spec folders still sat under `_bmad-output/projects/pyforge-mason/planning-artifacts/specs/`, and two conda-forge-expert meta-test docstrings named a moved Dream by its old path.
Mason mints no CAP and registers no FR for this story: the CAP is the Guild Spec's, enumerated here and in that
Spec's `.memlog.md`, the relay shape of doctor Epic 36, marshal Epic 75, herald Epic 33 and the 2026-10-26 mop. One of the
eight station stories of the 2026-10-27 one-PR close-out of spec-one-chain-per-station:CAP-11. **HARD boundaries:** every move is a `git mv`; nothing
is deleted; a moved file's text is unchanged except the memlog event appended before the move; a live companion is carried
into the station Spec folder, never archived (operator ruling 2026-10-27); dated records keep the path they were written
with; `SPEC.md` is never hand-edited (memlog event, then the anchor-asserting script render, both self-validate passes
logged). The story is a `chore`.

### Story 36.1: Mason's absorbed Spec folders move to the archive home

As a reader of the mason planning tree,
I want the station's 11 absorbed Spec folders to live under `archive/<original path>`, each with its pointer, memlog and record companions,
So that `specs/` holds the station Spec, its declared seams and its story specs only, and nothing an absorbed Spec said is lost.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-one-chain-per-station:CAP-11 (CHAIN-STANDARD §11 step 2: the absorbed and archived Spec folders move, each with its memlog and every companion; readers follow the move); no mason CAP or FR
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `archive/_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-<slug>/` × 11 (each moved with `git mv`: its pointer `SPEC.md`, its `.memlog.md` and its record companions); the live companion `spec-conda-forge-expert-rebuild/campaign-state.yaml` carried with `git mv` into `specs/spec-pyforge-mason/` before its folder moves (operator ruling 2026-10-27), its readers following; every live pointer that named a moved path (code, tests, workflows, docs, `docs/foundry/capability-ledger.yaml`'s source paths); `docs/governance/chain-sprawl-baseline.json` (the moved folders' entries leave); `specs/spec-pyforge-mason/.memlog.md` (the surface reconcile); the two conda-forge-expert meta-test docstrings that named a moved Dream by its old path (`test_fleet_picture_loop_home_staleness.py`, `test_unpushed_work_check.py`) name its archive path, landed with a conda-forge-expert retro (CHANGELOG entry and version bump)
**Spec:** `planning-artifacts/specs/spec-36-1-mason-s-absorbed-spec-folders-move-to-the-archive-home.md`
**Given** at `9dd0a8f1f9` 11 `status: absorbed` Spec folders sat under the station `specs/` directory, and two conda-forge-expert meta-test docstrings named a moved Dream by its old path
**When** each live companion is carried into `specs/spec-pyforge-mason/` and every absorbed folder moves to `archive/<original path>`
**Then** no folder under `_bmad-output/projects/pyforge-mason/planning-artifacts/specs/` reads `status: absorbed`, each moved folder keeps its files, and every live pointer names the file's new path
**And** `chain-sprawl` (its baseline pruned), `dream-chain`, `governance-currency`, `spec-surface`, `ad-citation`, `chain-completeness`, `chain-currency` and `detectors-ci` stay green, and the station suite passes
**Status:** done

## Epic 37: The mason Spec, PRD and package say what is built (spec-pyforge-mason CAP-2, spec-pyforge-mason:CAP-8..CAP-35, CAP-37)

Minted 2026-11-10 from the station Dream's entry of the same date (the cutover readiness audit) and the operator's
rulings of 2026-11-10 ("Accept all", "Retire both", "Accept all, run mint"; `docs/dreams/pyforge-unifying-strategy.md`,
Realization log). The audit read CAP-1..CAP-7 as matching their code and the rest of the chain as saying less than the
truth: fourteen capability ids defined twice, the never-built Presenton set and the closed rebuild campaign marked
shipped, three modules in no capability, a 3.12 floor against decision D6's 3.14, and a `recipe update` help text that
promises a plan the default path never shows. CAP-37 is minted for the three sockets (the build-engine hook, the air-gap
distribution contract and the boot re-index). One station chain of the single cutover-readiness PR (branch
`cutover-readiness-2026-11-10`). **HARD boundaries:**
- `SPEC.md` is never hand-edited: memlog entries first, then the anchor-asserting script render, both self-validate
  passes logged.
- No behaviour changes and no flag is added (operator ruling 2026-11-10); `recipe.py::update()` keeps writing by default
  (operator ruling 2026-09-14).
- No CFE file, `recipes/**` file or `pixi.lock` is touched; the lock regeneration for the new floor is a steward request.
- A dated record (a `verified:` line, a currency-reconciliation section) keeps its words and is corrected by appending.
- Story 37.4 runs last in the station and is never dispatched beside another mason story.

### Story 37.1: The mason Spec defines each capability once and marks it as it stands

As the operator who rebuilds Mason on B from its Spec,
I want every mason capability defined once, in the one bullet form the detectors read, with a dated marker that says shipped, ready or retired,
So that a reader and a detector see the same 37 capabilities, and none reads shipped that was never built.

**Type:** chore • **Effort:** L • **Deps:** S-38.1, S-38.2, S-38.3, S-39.1 • **FR/AD:** spec-pyforge-mason CAP-37 (FR-59) and the final markers of CAP-5, CAP-7 and CAP-36; CAP-2 and spec-pyforge-mason:CAP-8..CAP-35 amended or re-marked; operator rulings 2026-11-10
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `planning-artifacts/specs/spec-pyforge-mason/SPEC.md`, `planning-artifacts/specs/spec-pyforge-mason/.memlog.md`
**Spec:** `planning-artifacts/specs/spec-37-1-the-mason-spec-defines-each-capability-once-and-marks-it-as-it-stands.md`
**Given** the memlog's 2026-11-10 entries, which record every amendment, and a `SPEC.md` where CAP-14..CAP-27 are defined twice and only CAP-1..CAP-7, CAP-36 and CAP-37 sit in the bullet form
**When** `SPEC.md` is re-derived through the anchor-asserting script render
**Then** CAP-1..CAP-37 are each defined once as a `- **CAP-n — <title>**` bullet inside `## Capabilities`, with one dated marker each: the Presenton set, CAP-14..CAP-17, CAP-31 and CAP-35 retired, CAP-32 ready, every other shipped
**And** no intent or success sentence of CAP-18..CAP-27 is lost, the stale sentences leave the contract text, a `### Correction — 2026-11-1x` subsection records the status words, `surface:` claims Mason's hand-authored skills and the rebuild guard, and both self-validate passes are logged
**Status:** done

### Story 37.2: The mason brief, PRD and spine are reviewed against the Spec they derive from

As a reader of the mason PRD and architecture spine,
I want the brief, the PRD and the spine reviewed against the Spec as Story 37.1 leaves it, in feed order,
So that the chain's requirements, decisions and floor agree with the contract, and its dates read current because they were reviewed, not re-stamped.

**Type:** chore • **Effort:** L • **Deps:** S-37.1, S-37.3 • **FR/AD:** spec-pyforge-mason CAP-27 (FR-63) and CAP-28 (FR-64); FR-58 to FR-62 reviewed against CAP-36, CAP-37, CAP-5 and CAP-7; AD-13 and AD-16 amended; two new spine decisions (the factory-island resolution, the contract companion)
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `planning-artifacts/briefs/brief-pyforge-mason-2026-07-25/brief.md`, `planning-artifacts/prds/prd-pyforge-mason-2026-07-25/prd.md`, `planning-artifacts/architecture/architecture-pyforge-mason-2026-07-25/ARCHITECTURE-SPINE.md`, `planning-artifacts/epics.md`, `planning-artifacts/implementation-readiness-report-2026-11-*.md`
**Spec:** `planning-artifacts/specs/spec-37-2-the-mason-brief-prd-and-spine-are-reviewed-against-the-spec-they-derive-from.md`
**Given** a PRD and a spine last reviewed on 2026-09-14 and 2026-09-17 that state a 3.12 floor and six knobs, and a readiness gate past its 90-day shelf
**When** each document is reviewed and stamped in feed order: brief, PRD, spine, epics
**Then** FR-58 to FR-64 each trace their capability, NFR-11 and the spine's stack row read 3.14, FR-48 names the six global knobs and the two factory-island variables, and the spine records the factory-island resolution and the contract companion
**And** each document carries a `currency_review:` line, the brief's source paths resolve, a readiness report dated this change passes, and the epics frontmatter counts equal its headings
**Status:** done

### Story 37.3: Mason's package states what it does: update's help, the Python floor and the README

As a user reading `mason recipe update --help` or the package README,
I want the help, the package manifest and the README to say what Mason does today,
So that nothing promises a plan the default path never shows, a floor decision D6 replaced, or an MCP face that runs a Mason verb.

**Type:** fix • **Effort:** S • **Deps:** S-38.1 • **FR/AD:** spec-pyforge-mason CAP-2, CAP-5, CAP-6; operator ruling 2026-09-14 (update writes by default); decision D6 (floor 3.14); EGM finding MAS-R-F2
**Flag:** none (a fix carries no flag, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/pyforge-mason/src/pyforge/mason/cli.py` (`_RECIPE_UPDATE_HELP` only), `src/shared/packages/pyforge-mason/src/pyforge/mason/models.py` (one comment), `src/shared/packages/pyforge-mason/tests/unit/test_recipe_update_help.py` (new), `src/shared/packages/pyforge-mason/pixi.toml`, `src/shared/packages/pyforge-mason/README.md`
**Spec:** `planning-artifacts/specs/spec-37-3-mason-s-package-states-what-it-does-update-s-help-the-python-floor-and-the-readme.md`
**Given** `recipe update`'s help says it shows the plan before writing, the package manifest says `>=3.12` twice, and the README describes Epics 2 to 4 as future work
**When** the help string, the floor and the README are corrected
**Then** a new unit test asserts the help names the default write and `--dry-run` as the plan-only path, both manifest tables read `>=3.14`, and no source comment calls 3.12 the floor
**And** the README is in the present tense, says the `POST /stations/mason/mcp` face serves a supervised build stub that runs no Mason verb and points at the Spec's `contract.md`; `recipe.py::update()` does not change, and the lock regeneration is steward's
**Status:** done

### Story 37.4: Mason's change closes: retro, surface reconcile, deferrals and ledger

As the operator closing the mason chain of the cutover-readiness PR,
I want one closing story that writes the retro, the surface reconcile, the deferral rows and the ledger moves,
So that the chain is current by the sweep's own rules and every gap the stories recorded has a ledger row.

**Type:** chore • **Effort:** M • **Deps:** S-37.1, S-37.2, S-37.3, S-38.1, S-38.2, S-38.3, S-39.1 • **FR/AD:** spec-pyforge-mason, the chain close (CHAIN-STANDARD § 3 step 7); no CAP and no FR
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `planning-artifacts/specs/spec-pyforge-mason/.memlog.md`, `planning-artifacts/retros/retro-pyforge-mason-2026-11-*.md`, `planning-artifacts/deferred-work-ledger.md`, `planning-artifacts/specs/spec-5-4-free-inheritance-verification.md`, `docs/dreams/pyforge-mason.md` (one closing line)
**Spec:** `planning-artifacts/specs/spec-37-4-mason-s-change-closes-retro-surface-reconcile-deferrals-and-ledger.md`
**Given** Stories 37.1 to 39.1 have landed and control-plane's capability ledger is regenerated (its story spec names the cross-station dependency)
**When** the retro runs over Epics 37 to 39, the memlog names every moved path, the deferral intake runs and the Tier-3 feed moves
**Then** a mason retro dated within two days of the package `pyproject.toml` change exists, the chain-currency sweep exits 0 for mason, and the story specs' `deferred:` rows carry DW-mason ids
**And** Story 5.4's first spec reads `superseded`, `DW-mason-25-2-3` is judged on its evidence, the Dream carries one closing line, and story-status, ledger-regression and chain-completeness exit 0
**Status:** done

## Epic 38: Mason's oracle travels: a written public contract and a suite split by what it reads (spec-pyforge-mason CAP-5, CAP-7; relay of spec-pyforge-steward:CAP-175)

Minted 2026-11-10 from the station Dream's entry of the same date and decisions D1 and D2 of the cutover readiness plan.
Mason's suite is the rebuild's oracle on B: what it judges must be written down, and what it reads must travel. D1 writes
the public contract as a companion `contract.md` that a meta-test holds the code to; D2 splits the suite by the
`live_tree` marker steward and doctor already use (spec-pyforge-steward:CAP-175, ruling D4 of 2026-10-27). **HARD
boundaries:**
- No Mason or CFE behaviour changes.
- No recipe knowledge enters the contract or a test (CAP-7's deny-list); script names live in `cfe.py` alone (AD-3).
- No CFE file is edited: a mismatch on CFE's side is a `deferred:` row.
- No story here touches `pixi.toml` or a workflow: the two task halves and the trigger lists are steward requests
  (steward Stories 124.1 and 124.2).
- No test is deleted, skipped or re-marked to make a half pass.
- The three stories are `type: feature` with `flag-exempt: detector-or-gate` (doctor Story 55.4 is the precedent).

### Story 38.1: Mason's public contract is written down, and a meta-test holds the code to it

As a builder on B rebuilding Mason from its Spec,
I want every verb path and option, environment variable, exit code, error identifier and MCP name written in one companion and checked against the code,
So that the contract a second repository rebuilds is the one the code has, and the suite fails when either side gains an item.

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-5 (FR-60); AD-9, AD-13; decision D1; EGM findings MAS-R-F3, MAS-R-F5, MAS-R-F6
**Flag:** none (`flag-exempt: detector-or-gate`: a companion document and a check that judges)
**Surface:** `planning-artifacts/specs/spec-pyforge-mason/contract.md` (new), `src/shared/packages/pyforge-mason/tests/meta/test_public_contract.py` (new)
**Spec:** `planning-artifacts/specs/spec-38-1-mason-s-public-contract-is-written-down-and-a-meta-test-holds-the-code-to-it.md`
**Given** the Spec names eight verbs and six knobs in prose, and nothing lists the 17 parser nodes, the twelve environment variables, the five exit codes, the 22 error identifiers or the four MCP and portal names
**When** `contract.md` lists each family as a table and `test_public_contract.py` extracts the same families from the code by AST
**Then** the meta-test passes on the tree, and a planted item on either side of each of the seven families fails it (14 planted cases)
**And** `contract.md` states the JSON envelope, the four ship states with `exit 0 does not mean shipped` and the exit-code numbers as prose, Mason reads no feature flag, and the module carries `pytestmark = pytest.mark.live_tree`
**Status:** done

### Story 38.2: Mason's suite runs as a package half and a live-tree half

As a builder on B running Mason's suite as the oracle,
I want the modules that read this repository marked `live_tree` and the rest proven to pass from a copy outside it,
So that the package half travels with the package and nothing silently depends on A's tree.

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-7 (FR-61); relay of spec-pyforge-steward:CAP-175 (ruling D4 of 2026-10-27); decisions D2 and D6
**Flag:** none (`flag-exempt: detector-or-gate`: a test split and a meta-test)
**Surface:** `src/shared/packages/pyforge-mason/pyproject.toml` (the marker and the cli mypy override), `src/shared/packages/pyforge-mason/tests/conftest.py`, `src/shared/packages/pyforge-mason/tests/meta/test_live_tree_split.py` (new), and the test modules its story spec lists
**Spec:** `planning-artifacts/specs/spec-38-2-mason-s-suite-runs-as-a-package-half-and-a-live-tree-half.md`
**Given** six modules (42 tests) read the repository outside the package with no marker, and steward and doctor already split their suites by `live_tree`
**When** the marker is registered with steward's text and every outside reader carries it
**Then** the package half passes in the tree and from a copy outside any repository, the live-tree half passes in the tree, and the two together collect what the `not slow` suite collects
**And** `test_live_tree_split.py` fails on a planted unmarked module that derives the repository root, the cli mypy override names only codes that still fire, and no test is deleted, skipped or re-marked to make a half pass
**Status:** done

### Story 38.3: Mason's adapters pass only what the wrapped scripts declare

As a maintainer of Mason's CFE adapter,
I want a static check that every wrapped script exists and declares every option an adapter can pass,
So that a renamed script or a dropped option in conda-forge-expert reds Mason's suite instead of hiding behind stubs.

**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-7 (FR-62); AD-1, AD-3
**Flag:** none (`flag-exempt: detector-or-gate`: a meta-test only)
**Surface:** `src/shared/packages/pyforge-mason/tests/meta/test_cfe_adapter_argv_live.py` (new)
**Spec:** `planning-artifacts/specs/spec-38-3-mason-s-adapters-pass-only-what-the-wrapped-scripts-declare.md`
**Given** the one real-CFE fidelity test covers `validate`, and the other nine wrapped scripts run only against stubs Mason wrote
**When** the check reads the script table from `cfe._CFE_SCRIPTS` and the adapter options by AST, follows each wrapper to its canonical script and reads that script's `add_argument` calls as text
**Then** it passes on the tree with no skip from the repository root, and fails on a planted missing script and a planted undeclared option
**And** it carries `pytestmark = pytest.mark.live_tree`, runs nothing and needs no network, no CFE file changes, and the live-run fidelity gap for the other nine scripts is a `deferred:` row; it is the station's lowest priority, dropped first if the PR is over budget
**Status:** done

## Epic 39: Mason's cutover seam: the native factory-island build is a capability, and conda-forge-expert waits for its own Spec (spec-pyforge-mason CAP-36)

Minted 2026-11-10 from the station Dream's entry of the same date and the operator's rulings of 2026-11-10. Steward Story
44.7 wired `mason recipe build factory/recipes/<r>` into the package on 2026-09-13 as Mason's half of
spec-python-foundry-cutover:CAP-4, and no mason capability carried it; CAP-36 does now, native-only. Ruling 3 of "Accept
all" keeps conda-forge-expert `A-only` until its own Spec Story after the flip; Story 39.2 is that Story, the expiry
`mason:39.2` of the conda-forge-expert ledger rows, minted `blocked` ("Accept all, run mint"). **HARD boundaries:**
- No new flag, global knob, exception class or subprocess call site.
- `--docker` on a factory path stays as recorded, a deferred row (operator ruling 2026-11-10).
- Mason reads no `pyforge.cutover_root`; its ship and submit root waits for steward Story 44.8.
- No kill switch is added for CAP-36: a deferred row (operator ruling 2026-11-10).
- Story 39.2 specs nothing in this PR and is never dispatched until the operator flips its ledger key.

### Story 39.1: The factory-island build is a mason capability, and its error names only what exists

As a builder of a python-foundry factory-island recipe,
I want `mason recipe build factory/recipes/<r>` to resolve the island natively and, when it cannot, to name only what I can set,
So that the error never sends me to a `--foundry-root` flag that does not exist, and no other path shape is mistaken for an island recipe.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-36 (FR-58); spec-python-foundry-cutover:CAP-4 (Mason's half, steward Story 44.7); AD-1, AD-13
**Flag:** none (a fix carries no flag; the kill-switch question is a `deferred:` row, operator ruling 2026-11-10)
**Surface:** `src/shared/packages/pyforge-mason/src/pyforge/mason/resolve.py`, `src/shared/packages/pyforge-mason/tests/unit/test_factory_island.py`
**Spec:** `planning-artifacts/specs/spec-39-1-the-factory-island-build-is-a-mason-capability-and-its-error-names-only-what-exists.md`
**Given** the unresolved-root error names a `--foundry-root` flag, and the path normalizer reads `../factory/recipes/x`, `/factory/recipes/x` and `..factory/recipes/x` as island paths
**When** the message names `MASON_FOUNDRY_ROOT` and the walk marker only, and the normalizer strips one leading `./`
**Then** only `factory/recipes/<r>` and `./factory/recipes/<r>` are island paths, and 12 or more tests cover every native branch, including exit 1 through `main()` with a fake CFE root
**And** `cfe.py` does not change, the coverage gate passes, and the Docker gap, the ship and submit root and the kill switch are `deferred:` rows on the story spec
**Status:** done

### Story 39.2: conda-forge-expert gets its own Spec after the root of record flips

As the operator who flips `pyforge.cutover_root`,
I want conda-forge-expert's own Spec Story to exist with a stable key before the flip,
So that the ledger's conda-forge-expert rows can name it as their expiry.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-19, CAP-21..CAP-26 and CAP-32..CAP-34 (their routing sentences, Story 37.1); operator rulings 2026-11-10 (ruling 3 of "Accept all"; "Accept all, run mint")
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `planning-artifacts/specs/spec-39-2-conda-forge-expert-gets-its-own-spec-after-the-root-of-record-flips.md`
**Spec:** `planning-artifacts/specs/spec-39-2-conda-forge-expert-gets-its-own-spec-after-the-root-of-record-flips.md`
**Given** conda-forge-expert has no Spec of its own and stays `A-only` until the flip
**When** the operator flips `pyforge.cutover_root` to `foundry` and then flips this story's ledger key
**Then** the story decides the form of CFE's Spec, its surface, the argv contract Mason's adapters rely on, the requirements CAP-19 and CAP-21..CAP-26 owe once rebuilt, and the portability of the scripts that name this repository
**And** it closes with a CFE retro; until then it stays `blocked`, as minted, and no drain offers it
**Status:** blocked

## Validation note — 2026-09-14 (chain-currency sweep cascade)

Validated against the architecture spine as re-stamped today (its § Currency
reconciliation — 2026-09-14) and the PRD's same-day reconciliation.

- **Ledger agreement, re-measured with the real parser** (`fleet_scan.parse_sprint_status`,
  not a regex): **70/70 stories `done` across 17/17 epics.** Every `### Story` heading
  here maps 1:1 to a `sprint-status-ledger.yaml` key, no orphan either direction. The
  prior note's 11/50 figure is superseded by growth, not corrected.
- **Epic 16's realization-gate stories are confirmed landed against live evidence, not
  against their own status lines.** Story 16.1 (mason's env satisfies the CFE import
  floor) and Story 16.2 (a first estate caller of `mason recipe`) both read `done`;
  checked directly this pass, `[feature.pyforge-mason.tasks.pyforge-mason-recipe-build-smoke]`
  exists in `pixi.toml` and `.github/workflows/pyforge-station-tests.yml:228` invokes
  it in the mason job. The caller is real and runs on every mason CI run.
- **The PRD's new FR-14 as-built divergence is deliberately NOT minted as a story
  here.** `mason recipe update` writes by default while FR-14 promises diff-before-apply
  (and NFR-9 promises dry-run-by-default). Changing that is a **behaviour change to a
  shipped verb**, which under this repo's Dream-first rule enters through
  `docs/dreams/<slug>.md` → `bmad-spec` → a Story, not through a currency sweep
  hand-writing an epic entry. It is recorded in the PRD (FR-14's divergence box and
  NFR-9's partial marker) and surfaced to the operator; the story belongs to whoever
  takes the Dream.
- **Cross-station note.** The foundry-island wiring that moved mason's package this
  week (`cfe.py`/`errors.py`/`recipe.py`/`resolve.py`) is **steward Story 44.7**, on
  steward's epics. No mason story is owed for it, and none is minted — recorded so the
  package motion is not later read as an undecomposed mason change.
- No epic or story content above was restructured; this note and the frontmatter
  `updated:`/`currency_review:` bumps are the whole edit.

## Fold provenance — 2026-09-17

One-chain mason fold. Epics already sequential 1..17 with no gaps (identity remumber). Scite window: `spec-pyforge-mason` CAP-1..27. Story keys reminted for 11.1 / 11.2 only. Ledger regenerated through `rekey-2026-09-17.md`. No `blocked` row flipped.

## Currency reconciliation — 2026-09-20 (fleet consistency pass)

*Operator ruling 2026-09-20: every station's PRD, spine and epics are re-stamped in the same pass,
grace period or not, so the whole chain reads current for the foundry cutover. Trigger: the
station Spec's `.memlog.md` gained a 2026-09-20 event — the fleet consistency pass reconciled every
tracked story spec's frontmatter against the sprint ledger, matched each "Ledger status" line,
reconstructed missing Auto Run Results from `main`'s landing commits, fixed invalid frontmatter,
and let `sprint-ledger-sync` roll the epic keys up (`spec→prd→arch→epics` cascade). Bookkeeping only:
no requirement, decision, story or AD changes in this epics. `updated:` bumped to record that the
check ran.*

## Currency reconciliation — 2026-09-28

`arch→epics` edge after the spine's 2026-09-28 re-stamp (§ Currency reconciliation — 2026-09-28: FR-51 / CAP-29
lands on AD-1, AD-15 and canopy:AD-17; no AD added, amended or removed). Epic 19 (19.1–19.5) decomposes CAP-29, and each
story keeps to those decisions: no Mason skill restates recipe knowledge (19.2–19.4's gotcha-heading guard, AD-1's rule
carried from code to skills); no implementation commit writes the CFE surface, whose one edit is 19.5's `retro(cfe):`
commit (AD-15); the station skill is SKF-compiled and the four others are hand-authored operating-procedure skills
(canopy:AD-17). Epic 11's rule — no mason SKF that supersedes CFE — holds: none does. Every Story heading still maps 1:1
to a `sprint-status-ledger.yaml` key (`19-1`..`19-5` and `epic-19` added at `backlog`, `epic-19-retrospective` at
`optional`, through the Tier-3 feed and `sprint-ledger-sync`). `updated:` bumped.

## Currency reconciliation — 2026-09-28 (later)

`arch→epics` edge after the spine's second 2026-09-28 re-stamp (§ Currency reconciliation — 2026-09-28 (later): FR-52 /
CAP-30 lands on AD-12 as written; no AD added, amended or removed). Epic 20 (Story 20.1) decomposes CAP-30 and keeps to
AD-12: pixi's range stays declared in the member `pixi.toml` and mirrored by `PIXI_VERSION_RANGE` under the sync
meta-test, and only its shape changes, to a floor. Every Story heading still maps 1:1 to a `sprint-status-ledger.yaml` key
(`20-1` and `epic-20` added, `epic-20-retrospective` at `optional`, through the Tier-3 feed and `sprint-ledger-sync`).
`updated:` bumped.

## Currency reconciliation — 2026-09-28 (night)

`arch→epics` edge after the spine's third 2026-09-28 re-stamp (§ Currency reconciliation — 2026-09-28 (night): FR-53 /
CAP-31 lands on AD-1 and AD-15 as written; no AD added, amended or removed). Epic 21 (Stories 21.1–21.5) decomposes
CAP-31, one recipe per story, and keeps to those decisions. The recipes live under `recipes/`, and no story touches
Mason's code (AD-1). No implementation commit writes the CFE surface, and each story's one CFE edit is its own
`retro(cfe):` commit (AD-15, FR-47). Every Story heading still maps 1:1 to a `sprint-status-ledger.yaml` key. `21-1` to
`21-5` and `epic-21` were added at `backlog` and `epic-21-retrospective` at `optional`, through the Tier-3 feed and
`sprint-ledger-sync`. `updated:` bumped.

## Currency reconciliation — 2026-09-28 (night, later)

`arch→epics` edge after the spine's fourth 2026-09-28 re-stamp (§ Currency reconciliation — 2026-09-28 (night, later):
FR-54 / CAP-32 lands on AD-1 and AD-15 as written; no AD added, amended or removed). Epic 22 (Stories 22.1 and 22.2)
decomposes CAP-32 and keeps to those decisions. The recipes live under `recipes/` and the check in CFE's
`validate_recipe.py`, and no story touches Mason's code (AD-1). Story 22.1's CFE edit is its `retro(cfe):` commit, and
Story 22.2's code lands in its own `retro(cfe):` commit, as Story 16.3's did (AD-15, FR-47). Every Story heading still
maps 1:1 to a `sprint-status-ledger.yaml` key. `22-1`, `22-2` and `epic-22` were added at `backlog` and
`epic-22-retrospective` at `optional`, through the Tier-3 feed and `sprint-ledger-sync`. `updated:` bumped.

## Currency reconciliation — 2026-09-29

`arch→epics` edge after the spine's 2026-09-29 re-stamp (§ Currency reconciliation — 2026-09-29: FR-55 / CAP-33 lands on
AD-1 and AD-15 as written; no AD added, amended or removed). Epic 23 (Stories 23.1–23.3) decomposes CAP-33 and keeps to
those decisions. All three change CFE code only, and no story touches Mason's code (AD-1). Each story's code lands in its
own `retro(cfe):` commit, as Stories 16.3 and 22.2 set (AD-15, FR-47). The stories are numbered in the order they run,
so no story depends on a later sibling. Every Story heading still maps 1:1 to a `sprint-status-ledger.yaml` key. `23-1`
to `23-3` and `epic-23` were added at `backlog` and `epic-23-retrospective` at `optional`, through the Tier-3 feed and
`sprint-ledger-sync`. `updated:` bumped.

## Currency reconciliation — 2026-09-29 (later)

`arch→epics` edge after the spine's second 2026-09-29 re-stamp (§ Currency reconciliation — 2026-09-29 (later): FR-56 /
CAP-34 lands on AD-1 and AD-15 as written; no AD added, amended or removed). Epic 24 (Story 24.1) decomposes CAP-34 and
keeps to those decisions. The change is in CFE's tests, and no story touches Mason's code (AD-1). The story's code lands
in its own `retro(cfe):` commit (AD-15, FR-47). Every Story heading still maps 1:1 to a `sprint-status-ledger.yaml` key.
`24-1` and `epic-24` were added at `done`, and `epic-24-retrospective` at `optional`, through the Tier-3 feed and
`sprint-ledger-sync`. `updated:` bumped.

## Currency reconciliation — 2026-09-29 (evening)

`arch→epics` edge after the spine's third 2026-09-29 re-stamp (§ Currency reconciliation — 2026-09-29 (evening): FR-57 /
CAP-35 lands on AD-1 and AD-15 as written; no AD added, amended or removed). Epic 25 (Stories 25.1 and 25.2) decomposes
CAP-35, one story per track, and keeps to those decisions. The recipes live under `recipes/`, and no story touches Mason's
code (AD-1). Each story's one CFE edit is its own `retro(cfe):` commit (AD-15, FR-47). Every Story heading still maps 1:1
to a `sprint-status-ledger.yaml` key. `25-1`, `25-2` and `epic-25` were added at `backlog` and `epic-25-retrospective` at
`optional`, through the Tier-3 feed and `sprint-ledger-sync`. `updated:` bumped.

## Currency reconciliation — 2026-10-09

`arch→epics` edge after the spine's 2026-10-09 re-stamp (§ Currency reconciliation — 2026-10-09: the Story 22.1 splits
land on AD-1 and AD-15 as written; no AD added, amended or removed). By operator ruling, Story 22.1 lands for eleven
recipes, and **Story 22.3** (fix, M, Deps S-22.1, `flag-exempt: recipe-build`) takes `ctng-compilers`. It is minted
`blocked` until a rattler-build release, or a feedstock-faithful variant set, renders the repaired gcc output graph.
A second ruling the same day narrows 22.1 to ten: **Story 22.4** (fix, M, Deps S-22.1, `flag-exempt: recipe-build`)
takes `vc`, minted `blocked` until a rattler-build release can emit the named `vc14` track feature its `meta.yaml`
gives three outputs. Every Story heading still maps 1:1 to a `sprint-status-ledger.yaml` key: `22-3` and `22-4` were
added at `blocked` through the Tier-3 feed and `sprint-ledger-sync`. `updated:` bumped.

## Currency reconciliation — 2026-10-09 (later)

`arch→epics` edge after the spine's later 2026-10-09 re-stamp, which says Story 25.3 and its repair mode land on AD-1
and AD-15 as written; no AD is added, amended or removed. Two operator rulings decide what changes here:
- **Story 25.3** (feature, L, `flag-exempt: recipe-build`) adds a tracked CFE bulk refresh driver, with a `--repair`
  mode.
- **Story 25.2** depends on it (**Deps:** S-25.3), and gains a Wave 0 that repairs Story 25.1's landing before any
  Track B wave.

The 25.2 story spec on its dispatch branch is not edited. Every Story heading still maps 1:1 to a
`sprint-status-ledger.yaml` key: `25-3` was added at `backlog` through the Tier-3 feed and `sprint-ledger-sync`.
`updated:` bumped.

## Currency reconciliation — 2026-10-31

*`arch→epics` cascade for the spine's § Currency reconciliation — 2026-10-31 (the CFE v8.102.2 retro of the `nebari-infrastructure-core` 0.14.0 → 0.17.0 recipe refresh).* No mason story: the work is recipe-factory maintenance under conda-forge-expert, and its Rule-2 retro lands as a `retro(cfe):` commit. **Content changed:** this section. `updated:` bumped. No epic or story added, moved or closed.

## Currency reconciliation — 2026-11-01

*`arch→epics` cascade for the spine's § Currency reconciliation — 2026-11-01 (EGM fleet audit, marshal Story 113.7; `research/egm-audit-2026-11-01.md`: 30 findings, 23 accepted, 7 rejected, 0 deferred).* Validated against the re-derived CAP-29 and CAP-35 and the spine, which moves no AD:

- **Fix stories.** Stories 4.5 (CAP-4) and 19.6 (CAP-29) were minted and landed `done` in this PR, so epic-4 and epic-19 read `done` again in the ledger. Stories 25.17 and 25.18 (CAP-35) are at `backlog`, parked by operator ruling, and epic-25 stays `in-progress`.
- **Done stories keep their text.** Stories 25.1 and 25.2 still say each recipe is regenerated through CFE with diff-apply, and 25.1 adds platform expansion for compiled recipes; Story 19.1 still says the SKF block reads `8 skills`. That is the contract they were built against. CAP-35 dropped diff-apply and platform expansion on 2026-11-01 (MAS-M-C2, MAS-D-R2), and Story 19.6 replaced the `8 skills` check, so neither story reopens. Story 19.4 carries its 2026-11-01 in-place note (MAS-D-C6).
- **Epic 25's header.** "A green local build (or a recorded G95 test block) ends each recipe" still fits CAP-35, where G95 is a local end state. CAP-35's ruled set also admits `not-attempted` with a host-blocked reason and `needs-review` with its reason, as the Epic 25 stories' ACs already do. Story 25.17 is where the recorded `failed` builds are reconciled.

**Content changed:** this section and the `updated:` note. No epic or story added, moved or closed by this stamp.

## Currency reconciliation — 2026-11-05

*Chain-currency cascade (arch -> epics), EGM audit, marshal Story 113.18.*

Story 25.19 is minted at `backlog`. Dated notes land on Stories 25.1, 25.2, 25.17 and 25.18. No epic is added, and no story is renumbered.

## Validation note — 2026-11-11 (Story 37.2)

*`arch→epics` edge after the spine's § Currency reconciliation — 2026-11-11 (Story 37.2): `binds:` FR-1..FR-64, the
stack row at 3.14, AD-13 and AD-16 amended, AD-27 and AD-28 added. A review, not a re-stamp.*

- **Counts, measured.** 138 `### Story` headings and 39 `## Epic` headings, equal to the 138 story keys and 39
  `epic-<n>` keys of `sprint-status-ledger.yaml`; `storyCount` and `epicCount` already said so after the 2026-11-10
  mint. `frCount` is restated from 50 to 64, the PRD's own count.
- **Epics 37 to 39 trace.** Story 37.1 carries CAP-37 (FR-59) and the final markers; Story 37.2 carries FR-63 and FR-64
  and the review of FR-58 to FR-62; Story 37.3 the floor (NFR-11 and D-6, now 3.14); Story 38.1 FR-60 and AD-28;
  Story 38.2 FR-61 and AD-16 as amended; Story 38.3 FR-62; Story 39.1 FR-58 and AD-27. Story 37.4 closes the chain,
  and Story 39.2 stays `blocked`, as minted, until the flip.
- **Headings and stories are the mint's.** The Epic 37 to 39 headings, stories and `**Status:**` lines are the 2026-11-10
  mint's; the ledger, not this file, moves their status at the change's close.
- **One historical line, named.** The 2026-09-14 note's "70/70 stories `done` across 17/17 epics" is that day's
  measurement, superseded by growth.

**Content changed:** this note, `frCount:`, `updated:` and `currency_review:`. No epic or story is added, moved or
closed.

## Epic 40: The conda-forge-expert scripts read the pixi configuration pixi reads (spec-pyforge-mason CAP-1)

Minted 2026-11-18 from the station Dream's entry of the same date on the operator ruling of 2026-11-18: "THIS MACHINE WILL BE A FIRST CLASS DEVELOPMENT HOST -- JUST FIX ALL THE DEFERRED ROW ITEMS NOW.. AND NOT LEAVE ANYTHING FOR LATER", "JUST USE ctranslate2 and remove the other one", "we should continue to support manticore and antigravity", "we still want to do everything in this session as one PR". The documentation refresh found that the CFE scripts read only the first pixi config file that exists, which in this repository is always the tracked project file.
**HARD boundaries:**
- Every fix lands on branch `docs-full-refresh-2026-11-17`, the one PR (#2373); no row is left open for a later change unless the operator alone can close it.
- A compiled skill is updated by its own tool, a `SPEC.md` by its memlog and re-derive, a generated page by its generator.
- No assertion that holds on Linux is weakened.

### Story 40.1: The CFE scripts merge the pixi config layers, and the MCP reference names the server it is

As the operator who develops on a macOS laptop and merges one PR,
I want the reader merges system, user and project layers the way pixi does (later layer wins per key), its tests cover the three-layer case, the reference says `MCPServer`, and the skill's CHANGELOG carries the retro entry and semver bump,
So that the conda-forge-expert items of `DW-doctor-59-3-1` closes in this change.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-1 (the CFE seam; realized, no text change)
**Flag:** `flag-exempt: detector-or-gate` (tests, a gate's own module and the scripts a gate runs; a gated gate is a silent green (roster list))
**Surface:** `.claude/skills/conda-forge-expert/**`, `.claude/scripts/conda-forge-expert/**`, `docs/explanation/enterprise-deployment.md`, `docs/reference/pixi-config-jfrog.example.toml`
**Spec:** `planning-artifacts/specs/spec-40-1-the-cfe-scripts-merge-the-pixi-config-layers-and-the-mcp-reference-names-the-server-it-is.md`
**Given** `_http.read_pixi_config` returns the first of the project, user and system config files that exists; the tracked `.pixi/config.toml` always exists here, so mirrors an operator sets in `~/.pixi/config.toml` never reach the CFE scripts although pixi itself merges the layers; `reference/mcp-tools.md` calls the server FastMCP
**When** the reader merges system, user and project layers the way pixi does (later layer wins per key), its tests cover the three-layer case, the reference says `MCPServer`, and the skill's CHANGELOG carries the retro entry and semver bump
**Then** a mirror set only in a user-level config reaches `auth_headers_for`'s host gate and the resolver; the CFE meta and unit suites exit 0; the enterprise deployment page and the JFrog template say what the scripts now do
**And** the conda-forge-expert items of `DW-doctor-59-3-1` reads resolved in its ledger with the commit that closed it
**Status:** done

## Epic 41: The pypi-test rehearsal asks the index it uploads to (spec-pyforge-mason CAP-3, CAP-5)

Minted 2026-11-25 from the station Dream's entry of the same date on the operator ruling of 2026-11-25: "can we close and complete these too - * DW-doctor-61-1-1: four governance Specs need a re-derive on your render route. * The lower-severity code defects from the review, as open deferred-work rows on eight stations' ledgers." The repository review of 2026-11-24 left one mason row below high severity, `DW-mason-review-2026-11-24-1`: the version check before a rehearsal upload asks pypi.org, and five recipe verbs exit 0 when the wrapped tool failed. The first was reproduced and fixed; the second is what `contract.md` § *Exit codes* states, so it closed as not a defect (ruling of the session lead, 2026-11-25).
**HARD boundaries:**
- Every defect is reproduced by a failing test or command before it is fixed; one the tree does not show is closed as not a defect, with the command that showed it.
- No flag, no new exit code and no AD moves; `urllib.request` stays in `pypi_index.py` alone.
- No exit code changes: a failed wrapped tool projecting to exit 1 is an operator decision with its own Dream entry.

### Story 41.1: The pypi-test rehearsal asks the index it uploads to, and a wrapped tool's failure exits as the contract says

As the operator who ships a package with `package ship --to pypi-test,pypi`,
I want the version check before each upload to ask the index that upload goes to, and each recipe verb's exit on a failed wrapped tool held to what `contract.md` states,
So that a re-run after a failed real upload reaches pypi instead of failing the rehearsal on a file TestPyPI already has, and `DW-mason-review-2026-11-24-1` closes.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-3 (realized, no text change), CAP-5 (realized, no text change); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1, a fix: a repeat ship reads the rehearsal as `terminal` when TestPyPI already has the version, as CAP-3's rehearsal gate intends)
**Surface:** `src/shared/packages/pyforge-mason/src/pyforge/mason/pypi_index.py`, `src/shared/packages/pyforge-mason/src/pyforge/mason/package.py`, `src/shared/packages/pyforge-mason/src/pyforge/mason/cli.py`, `src/shared/packages/pyforge-mason/tests/unit/test_pypi_index.py`, `src/shared/packages/pyforge-mason/tests/unit/test_package.py`, `src/shared/packages/pyforge-mason/tests/unit/test_cli.py`, `planning-artifacts/specs/spec-pyforge-mason/contract.md`
**Spec:** `planning-artifacts/specs/spec-41-1-the-pypi-test-rehearsal-asks-the-index-it-uploads-to-and-a-wrapped-tool-s-failure-exits-as-the-contract-says.md`
**Given** `pypi_index.version_exists` builds its URL from the pypi.org JSON index alone, `ship_pypi` calls it for the `pypi-test` target and writes a `https://pypi.org/project/` reference for it, and the reviewer reported that `recipe build`, `scan`, `optimize`, `update` and `submit` exit 0 when the wrapped tool failed
**When** each defect is first reproduced by a test that fails on the unfixed tree, the version check takes the index base of the target it serves and the reference is derived from that base, and one test holds the five verbs' exit to `contract.md`'s exit-code table
**Then** a `pypi-test` target whose version TestPyPI already has reads `terminal` with a `test.pypi.org` reference and no upload, the `pypi` target after it is attempted, a `pypi` target still asks pypi.org, and a repository with no known JSON index reads `pending` with no upload
**And** `ship_pypi`'s docstring names the index base as the second difference between the two targets, defect 2 is recorded as not a defect in the story spec's change log with `contract.md` § *Exit codes* as its evidence, `DW-mason-review-2026-11-24-1` reads closed in its ledger with the commit that closed it, and the operator's decision whether a failed wrapped tool projects to exit 1 is carried by `DW-mason-41-1-1`
**Status:** done

## Epic 42: A failed wrapped tool makes mason exit 1 (spec-pyforge-mason CAP-2, CAP-5)

Minted 2026-11-25 from the station Dream's entry of the same date on the operator rulings of 2026-11-25, in session: "fix all these issues / left open items", naming `DW-mason-41-1-1`, and on that row: "Exit 1 on failure". Story 41.1 closed the review's finding as not a defect because `contract.md` § *Exit codes* stated the old exit, and left the decision to the operator. This Epic is a contract change: the Spec's two capabilities, AD-4, `contract.md`, the compiled station skill, the code and the test that pinned exit 0 move together.
**HARD boundaries:**
- One rule and no exception list: a verb that wraps a tool exits 1 when that tool's return code is non-zero, and `recipe submit` exits 1 when its ship state is `failed`. Mason does not interpret the code.
- No exit code is added and `exit_codes.py` stays the one owner; `not_attempted`, `pending` and `terminal` still exit 0, and `doctor` still always exits 0.
- The result is still rendered whole: the envelope's `status` stays `ok` and `data` still carries the return code or the state, and a non-zero return code is never raised.
- `SPEC.md` moves only by its memlog and the re-derive; no flag is added.

### Story 42.1: A failed wrapped tool makes mason exit 1

As the operator, a script or a CI step that runs `mason recipe build`, `scan`, `optimize`, `update` or `submit`,
I want Mason's exit code to be 1 when the tool it wraps failed,
So that a failed build or submission is never read as a pass by a caller that reads the exit code alone, and `DW-mason-41-1-1` closes.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-2 and CAP-5 (each amended 2026-11-25); AD-4 as amended 2026-11-25; reads `spec-pyforge-unifying-strategy:CAP-20` (no text change)
**Flag:** none (`spec-feature-flag-governance` Q1, a fix: a verb whose wrapped tool failed exits 1 for every caller at once, by the operator ruling of 2026-11-25, and a flag would leave two exit contracts to read)
**Surface:** `src/shared/packages/pyforge-mason/src/pyforge/mason/cli.py`, `src/shared/packages/pyforge-mason/tests/**`, `planning-artifacts/specs/spec-pyforge-mason/contract.md`, `planning-artifacts/specs/spec-pyforge-mason/SPEC.md`, `planning-artifacts/specs/spec-pyforge-mason/.memlog.md`, `planning-artifacts/architecture/architecture-pyforge-mason-2026-07-25/ARCHITECTURE-SPINE.md`, `planning-artifacts/prds/prd-pyforge-mason-2026-07-25/prd.md`, `.claude/skills/pyforge-mason/**`, `src/shared/packages/django-pyforge/src/django_pyforge/station_cli.py`, `src/platform/tests/test_station_cli.py`, `planning-artifacts/deferred-work-ledger.md`
**Spec:** `planning-artifacts/specs/spec-42-1-a-failed-wrapped-tool-makes-mason-exit-1.md`
**Given** `recipe build`, `diagnose`, `optimize`, `scan` and `update` and `package build` exit 0 when the tool they wrap returned non-zero, `recipe submit` exits 0 when its ship state is `failed`, `contract.md` § *Exit codes* and § *Ship states*, the compiled station skill and `cli.py`'s reading of AD-4 state that exit as intended, Story 41.1's test pins it, and the `start_build` row of django-pyforge's verb table accepts exit 0 alone
**When** a test that fails on the unchanged tree first holds each of those seven verbs to exit 1 on a failed wrapped tool, `cli.py` then projects the return code or the ship state through `exit_codes.py`, Story 41.1's test takes the new exits, `contract.md` and the compiled skill state the new rule, the Spec's CAP-2 and CAP-5 and the spine's AD-4 are amended by their own routes, and the `start_build` row accepts exit 1 with a report
**Then** each of the seven verbs exits 1 when its wrapped tool's return code is non-zero or its ship state is `failed` and exits 0 otherwise, under an envelope whose `status` is `ok` and whose `data` carries the same return code or state as before; `not_attempted`, `pending` and `terminal` exit 0; `doctor` exits 0; and no exit code outside 0, 1, 2, 3 and 130 exists
**And** a failed build reached through `start_build` still fails its run with the build's own return code and the tail of its log, no sentence in `contract.md`, the compiled skill, Mason's source or django-pyforge's states the old exit, and no page under `docs/` did
**And** `chain-currency` reads the mason chain current after the Spec, the PRD and the spine carry their dated notes, and `DW-mason-41-1-1` reads closed in its ledger naming the ruling and the commit
**Status:** done

## Epic 43: Mason's exit codes are held to their declared domain (spec-pyforge-steward:CAP-184; spec-pyforge-mason CAP-5)

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of 2026-11-26, on the convention gaps the removed cross-fleet section of the dossier listed: "rederive the open convention gaps and fix them all", then, on the list of those that need no further ruling, "Yes, start them". Steward Story 142.1 declares the `mason` exit-code domain; this Epic binds mason's suite to it and corrects two docstrings the same read found stale.
**HARD boundaries:**
- No exit code mason returns changes, and its exit constants stay literals its `contract.md` test reads.
- No flag, and no capability text of `spec-pyforge-mason` moves.

### Story 43.1: Mason's exit codes are held to their declared domain

As a maintainer of mason's exit contract,
I want a test that fails when an `EXIT_*` name of `exit_codes.py` differs from the `mason` domain of the one declaration, and the two stale docstrings corrected,
So that mason's numbers are declared beside the fleet's others, and a reader of `engines/gh.py` or `models.py` is not told something the code contradicts.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-steward:CAP-184 (the declaration; amended 2026-11-26) and spec-pyforge-mason CAP-5 (the CLI shell and output contract; realized, no text change); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1, a fix: a test holds numbers the code already uses, and stale text is corrected)
**Surface:** `src/shared/packages/pyforge-mason/tests/meta/test_exit_codes_match_the_exit_declaration.py`, `src/shared/packages/pyforge-mason/src/pyforge/mason/engines/gh.py`, `src/shared/packages/pyforge-mason/src/pyforge/mason/models.py`
**Spec:** `planning-artifacts/specs/spec-43-1-mason-s-exit-codes-are-held-to-their-declared-domain.md`
**Given** mason's exit codes are declared only in mason, and two docstrings contradict `package.py`
**When** the meta-test is added and the two docstrings are corrected
**Then** the test fails when an `EXIT_*` name is added, removed or renumbered without the declaration, and pins the five numbers mason always used
**And** no exit number changes and no code path moves
**Status:** done

## Epic 44: Mason's verbs take both spellings for JSON (spec-pyforge-steward:CAP-185)

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of 2026-11-26 on the open convention items: "go with your recommendations, start in the suggested order" (the recommendation: one way to ask for JSON, by accepting both spellings on every station). Steward Story 144.1 adds the shared helper; this Epic has mason's parser call it.
**HARD boundaries:**
- Nothing is renamed or removed: every invocation that parsed before parses the same way.
- No flag, no capability text of `spec-pyforge-mason` moves, and the compiled station skill is not edited.

### Story 44.1: Mason's verbs take both spellings for JSON

As a caller scripting more than one station,
I want mason's verbs to take `--json` as well as `--format {text,json}`,
So that the same spelling works on every station.

**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-steward:CAP-185 (realized here; no text change in this station's Spec); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: an added spelling of an option each verb already has)
**Surface:** `src/shared/packages/pyforge-mason/src/pyforge/mason/cli.py`, `_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-pyforge-mason/contract.md`
**Spec:** `planning-artifacts/specs/spec-44-1-mason-s-verbs-take-both-spellings-for-json.md`
**Given** mason's verbs take `--format {text,json}` and not `--json`
**When** its parser builder calls `pyforge.core.cli_output.align_json_options`
**Then** each such verb also takes `--json` with the same result, and `contract.md` lists it, as one more row of the global options table
**And** every invocation that parsed before parses the same way, and mason's contract test passes
**Status:** done

## Epic 45: Mason's build-engine plugins are registered under mason's name (spec-pyforge-unifying-strategy:CAP-18)

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of 2026-11-26 on the open convention items: "go with your recommendations, start in the suggested order" (the recommendation: every plugin registration name carries its station, after checking that no operator types one; the values an operator does type stay). Steward Story 146.1 adds the rule and its check; this Epic renames mason's registrations.
**HARD boundaries:**
- Mason still selects its plugin by `engine_name`; no value an operator types changes.
- No flag. CAP-37 of `spec-pyforge-mason`, which names the entry points, moves through its memlog and a render; no other capability text moves.

### Story 45.1: Mason's build-engine plugins are registered under mason's name

As a maintainer reading the shared hook group,
I want mason's plugins registered under mason's name,
So that the name says whose plugin it is.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-unifying-strategy:CAP-18 (realized here); spec-pyforge-mason CAP-37 amended to name the new entry points; no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: registration names the registry never selects by)
**Surface:** `src/shared/packages/pyforge-mason/pyproject.toml`, `src/shared/packages/pyforge-mason/tests/unit/test_build_hooks.py`, `_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-pyforge-mason/SPEC.md`, `_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-pyforge-mason/.memlog.md`, `_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-pyforge-mason/contract.md`
**Spec:** `planning-artifacts/specs/spec-45-1-mason-s-build-engine-plugins-are-registered-under-mason-s-name.md`
**Given** mason registers `rattler-build` and `conda-build` on `pyforge.core.hooks`
**When** it registers `mason-engine-rattler-build` and `mason-engine-conda-build` instead
**Then** the conformance test's name check passes for mason, and `contract.md` and CAP-37 name the new registration, with the `engine_name` a caller selects by
**And** mason still selects its plugin by `engine_name`, and its plugin tests pass
**Status:** done

## Epic 46: Mason's self-diagnosis is not called doctor (spec-pyforge-mason CAP-5, CAP-29)

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of 2026-11-26 on the open convention items: "go with your recommendations, start in the suggested order" (the recommendation: the two self-diagnosis spellings that reuse the doctor station's name are renamed, warden's `scan --doctor` to `--self-check` and `mason doctor` to `mason self-check`, and the old spelling is accepted for one release with a notice).
**Amended 2026-11-26:** on the operator's ruling of the same day the old name is removed now (Story 46.2), not after a release, and the compiled station skill is regenerated (Story 46.3).
**HARD boundaries:**
- `mason doctor` keeps working for one release: the same report and exit code, plus one line on stderr.
- The exit code and the report's fields do not move; CAP-29's grammar list moves through its memlog and a render.
- The compiled station skill is not hand-edited; its regeneration is a deferred row. No flag.

### Story 46.1: Mason's self-diagnosis is mason self-check, and mason doctor is its old name

As a reader of a mason command line,
I want the self-diagnosis called `mason self-check`,
So that it is not mistaken for the fleet's doctor station.

**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-5 (no text change) and CAP-29 (its grammar list amended); FR-34 renamed in place; no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: a renamed command with the old name kept for a release)
**Surface:** `src/shared/packages/pyforge-mason/src/pyforge/mason/cli.py`, `src/shared/packages/pyforge-mason/tests/unit/test_cli.py`, `_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-pyforge-mason/contract.md`, `_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-pyforge-mason/SPEC.md`, `_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-pyforge-mason/.memlog.md`, `.claude/skills/bmad-agent-mason/customize.toml`, `.claude/skills/bmad-agent-mason/SKILL.md`, `docs/governance/machine-readiness.yaml`, `docs/tutorials/onboard-a-machine.md`, `.claude/skills/bmad-agent-mason/transcripts/mason-doctor-e2e.json`, `_bmad-output/projects/pyforge-mason/planning-artifacts/deferred-work-ledger.md`
**Spec:** `planning-artifacts/specs/spec-46-1-mason-s-self-diagnosis-is-mason-self-check-and-mason-doctor-is-its-old-name.md`
**Given** mason's self-diagnosis is `mason doctor`, the doctor station's name
**When** the command is `mason self-check` and `doctor` is kept as its alias
**Then** both report the same data with exit 0, the envelope names the command as it was called, and only `doctor` prints one line on stderr saying it is renamed
**And** CAP-29, FR-34, the contract and the persona use `self-check`, and two deferred rows hold the removal of `doctor` and the skill's regeneration
**Status:** done

### Story 46.2: Mason's doctor is gone, and self-check is the one name

As a reader of a mason command line,
I want one name for the self-diagnosis,
So that the doctor station's name means only the doctor station.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-29 (grammar list re-rendered) and CAP-5 (no text change); FR-34; no AD moves
**Flag:** none (a removal on the operator's ruling)
**Surface:** `src/shared/packages/pyforge-mason/src/pyforge/mason/cli.py`, `src/shared/packages/pyforge-mason/tests/unit/test_cli.py`, `_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-pyforge-mason/contract.md`, `_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-pyforge-mason/SPEC.md`, `_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-pyforge-mason/.memlog.md`, `_bmad-output/projects/pyforge-mason/planning-artifacts/architecture/architecture-pyforge-mason-2026-07-25/ARCHITECTURE-SPINE.md`, `src/shared/packages/pyforge-mason/README.md`, `src/shared/packages/pyforge-mason/src/pyforge/mason/resolve.py`, `src/shared/packages/pyforge-mason/tests/meta/test_persona_consults_cfe.py`, `_bmad-output/projects/pyforge-mason/planning-artifacts/prds/prd-pyforge-mason-2026-07-25/prd.md`
**Spec:** `planning-artifacts/specs/spec-46-2-mason-s-doctor-is-gone-and-self-check-is-the-one-name.md`
**Given** Story 46.1 kept `doctor` as an alias of `self-check` for one release
**When** the operator rules it removed now
**Then** `mason doctor` is an invalid choice (exit 2), and CAP-29's grammar list and the `companions:` comments say what is true
**And** the self-check's report and exit code are unchanged
**Status:** done

### Story 46.3: The mason station skill documents mason self-check

As an agent reading mason's compiled skill,
I want the skill to name `pyforge mason self-check`,
So that an agent never runs a refused command.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-29 (no text change); no AD moves
**Flag:** none (a regenerated skill)
**Surface:** `.claude/skills/pyforge-mason/active/pyforge-mason/SKILL.md`, `src/shared/packages/pyforge-mason/tests/meta/test_skf_mason_skill.py`, `.claude/skills/pyforge-mason/0.1.2/pyforge-mason/SKILL.md`, `AGENTS.md`
**Spec:** `planning-artifacts/specs/spec-46-3-the-mason-station-skill-documents-mason-self-check.md`
**Given** the compiled skill still documents `pyforge mason doctor`
**When** `skf-update-skill` regenerates it and `skf-export-skill` re-exports it
**Then** the skill names `pyforge mason self-check` and no `mason doctor`
**And** its meta-test pins the new name
**Status:** done

## Epic 47: Mason's types are checked whole (spec-pyforge-mason CAP-5)

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of 2026-11-26: "lets fix these - and leave no broken windows" (spec-pyforge-steward:CAP-183 and spec-pyforge-steward:CAP-185 still read ready though their stories landed; mason's hidden mypy errors in cli.py; three marshal deferred rows and DW-mason-37-2), then "should close these too" (remove `--doctor` and `mason doctor` now rather than after a release; regenerate the two compiled station skills). Four `[[tool.mypy.overrides]]` entries hid 28 type errors in four modules; the 2026-11-12 retro's action to fix them the next time `cli.py` was touched did not land.
**HARD boundaries:**
- No override is added and no `# type: ignore` hides an error; a hidden None becomes a refusal by an existing error or a narrowing the code proves.
- Exit codes and report fields do not move. No flag.

### Story 47.1: Mason's types are checked whole

As a maintainer of mason,
I want mypy to check every mason module with no exemption,
So that a None the type allows cannot reach a parameter that needs a value unnoticed.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-mason CAP-5 (no text change); no AD moves
**Flag:** none (a type fix; no behaviour is switched)
**Surface:** `src/shared/packages/pyforge-mason/pyproject.toml`, `src/shared/packages/pyforge-mason/src/pyforge/mason/cli.py`, `src/shared/packages/pyforge-mason/src/pyforge/mason/cfe.py`, `src/shared/packages/pyforge-mason/src/pyforge/mason/recipe.py`, `src/shared/packages/pyforge-mason/src/pyforge/mason/package.py`, `src/shared/packages/pyforge-mason/tests/unit/test_cfe.py`, `src/shared/packages/pyforge-mason/tests/unit/test_recipe.py`, `src/shared/packages/pyforge-mason/tests/unit/test_package.py`
**Spec:** `planning-artifacts/specs/spec-47-1-mason-s-types-are-checked-whole.md`
**Given** four mypy exemptions hide 28 errors in `cli`, `cfe`, `package` and `recipe`
**When** the exemptions are removed and each error is fixed at its cause
**Then** `lint-types` exits 0 with no mason override, and each newly refused path has a test
**And** every existing mason test passes unchanged in what it asserts
**Status:** done

## Epic 48: The recipe audits read each recipe once, and the meta suite runs under xdist (spec-pyforge-steward:CAP-175)

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of that day ("Approve plan", on the ranked preflight and CI report steward's Dream entry records). The PR lane of the CFE regression net is one pytest process, and four of its audits each parse every recipe with the pure-Python YAML loader.
**HARD boundaries:**
- Every audit judges the same files and reports the same findings; the parse audit keeps `yaml.safe_load` and checks the shared parse against it.
- The full net (`test-ci`) does not move. No flag, and no capability text of `spec-pyforge-mason` moves. The `conda-forge-expert` retro and CHANGELOG entry close the story.

### Story 48.1: The recipe audits read each recipe once, and the meta suite runs under xdist

As the operator waiting on `test-ci-meta` and the `cfe-meta` job,
I want the audits that need every recipe's parsed document to share one parse per file, and the lane to run under xdist,
So that the lane stops parsing 7,566 recipes four times on one core.

**Type:** chore • **Effort:** S • **Deps:** steward 117.8, steward 117.16 • **FR/AD:** spec-pyforge-steward:CAP-175 (realized here; no text change in this station's Spec); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `pixi.toml` (the `test-ci-meta` task), `.claude/skills/conda-forge-expert/tests/meta/test_recipe_yaml_parse_audit.py`, `.claude/skills/conda-forge-expert/tests/meta/test_split_distribution_run_deps.py`, `.claude/skills/conda-forge-expert/tests/_recipe_trees.py` (new), `.claude/skills/conda-forge-expert/CHANGELOG.md`, `.claude/skills/conda-forge-expert/SKILL.md`
**Spec:** `planning-artifacts/specs/spec-48-1-the-recipe-audits-read-each-recipe-once-and-the-meta-suite-runs-under-xdist.md`
**Given** `d039bc7de3`, where `pytest .claude/skills/conda-forge-expert/tests/meta -q` takes 79 s for `7790 passed, 7 skipped` on one process, 52.6 s of it in four tests that each `yaml.safe_load` every `recipe.yaml`
**When** those audits read one shared parse per file, made by the C safe loader where libyaml is built in, and the task passes `-n auto --dist loadgroup` (steward Story 117.16 puts `pytest-xdist` in the Guild environment)
**Then** the lane passes with the same passed and skipped counts and takes under 30 s alone on 16 threads
**And** a test holds that the shared parse equals `yaml.safe_load` on every recipe that parses, and reports the same files as unparseable
**Status:** done

## Epic 49: The sample's skill findings reach mason's skill (no capability text moves)

Minted 2026-11-28 from the station Dream's entry of the same date on the operator's ruling of 2026-11-28, "accept all 18 and fix them in a single pr", on the EGM sample recorded in `_bmad-output/projects/pyforge-marshal/planning-artifacts/research/egm-audit-2026-11-05.md` § Sample.
**HARD boundaries:**
- Each story fixes only the findings it names, each re-verified against the tree. No flag (fixes and chores).

### Story 49.1: Mason's skill shows the environment and the credentials its commands need, and its test checks each citation's line

As an agent or operator relying on this station's contract,
I want EGM sample finding(s) S40, S59 fixed,
So that the text and the code say what is true.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** no capability text moves; no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `.claude/skills/pyforge-mason/**`, `src/shared/packages/pyforge-mason/tests/**`
**Spec:** `planning-artifacts/specs/spec-49-1-mason-s-skill-shows-the-environment-and-the-credentials-its-commands-need-and-its-test-checks-each-citation-s-line.md`
**Given** the Quick Start runs bare `pyforge mason`, nothing names the credentials `ship` and `submit` need, and the skill test checks only that a provenance line is in range
**When** the Quick Start runs through `pixi run -e pyforge-guild`, a [MANUAL] note names the credentials, and the test checks each export name at its line
**Then** mason's suites pass
**And** each finding is recorded fixed in the story spec with its sample id
**Status:** done

## Epic 50: The deferral burn-down closes what is done and fixes what is small

Minted 2026-11-29 from the station Dream's entry of the same date, "the deferral burn-down closes what is done and fixes what is small", on the operator ruling of 2026-11-29 ("closures + all 327"). The triage of that date, ten read-only agents against main `29ed526669`, found 22 rows to close and 34 quick fixes for mason. Story-sized rows and ruling rows stay out of this epic. No capability text moves.

**HARD boundaries:**
- No capability text moves: every closure and every quick fix is under the CAP its row names, realized with no text change.
- A closure is confirmed in the file, line or commit its evidence names before the row moves. A claim that does not hold stays open.
- A quick fix stays about 30 lines and carries a test that fails before the change when the fix is code. A fix that needs a ruling, a governance file, a Spec text change or an outward act stays open.
- No flag: Story 50.1 is a chore and Story 50.2 is a fix (`spec-feature-flag-governance` Q1).
- No hand edit of `SPEC.md` or `sprint-status-ledger.yaml`.

### Story 50.1: the ledger closes the rows the burn-down found done

As an operator reading mason's deferred-work ledger,
I want the rows the burn-down found already fixed, obsolete or duplicate to say so,
So that the open list is only work that is still open.

**Type:** chore • **Effort:** M • **Deps:** — • **FR/AD:** the CAP named on each closed row (realized, no text change); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `_bmad-output/projects/pyforge-mason/planning-artifacts/deferred-work-ledger.md`
**Spec:** `planning-artifacts/specs/spec-50-1-the-ledger-closes-the-rows-the-burn-down-found-done.md`
**Given** the triage lists 22 mason rows to close, and one of eight closures sampled across the fleet was wrong
**When** each row is confirmed in the file, line or commit its evidence names, and its status becomes `resolved` (already fixed) or `closed` (obsolete or duplicate) with one resolution line dated 2026-11-29
**Then** `deferred-work-check` exits 0, a row's `location:` is unchanged, and any row whose claim does not hold stays `open` and is named in the story spec's Spec Change Log
**Status:** done

### Story 50.2: the burn-down's quick fixes

As an operator clearing mason's small deferred rows,
I want each quick fix made and proved by a test,
So that the row can close without a new capability.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** the CAP named on each fixed row (realized, no text change); no AD moves
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1)
**Surface:** `_bmad-output/projects/pyforge-mason/planning-artifacts/deferred-work-ledger.md`, `.claude/skills/conda-forge-expert/scripts/`, `.claude/skills/conda-forge-expert/tests/unit/`, `.claude/skills/conda-forge-expert/guides/`, `.claude/skills/conda-forge-expert/`, `pixi.toml`, `src/shared/packages/pyforge-doctor/tests/unit/`, `src/shared/packages/pyforge-mason/src/pyforge/mason/`, `src/shared/packages/pyforge-mason/tests/unit/`, `src/shared/packages/pyforge-mason/src/pyforge/mason/engines/`, `src/shared/packages/pyforge-mason/tests/meta/`
**Spec:** `planning-artifacts/specs/spec-50-2-the-burn-down-s-quick-fixes.md`
**Given** the triage lists 34 mason quick fixes, sorted with the worst first, each still to be re-read against the tree
**When** each row that is still real gets the smallest change that fixes it, and a test that fails before the change when the fix is code
**Then** the row is `resolved` with a resolution line dated 2026-11-29, and `mason`'s package suite, live-tree suite and `lint-types` exit 0
**And** a fix bigger than about 30 lines, or one that needs a ruling, a governance file, a Spec text change or an outward act, stays `open` and is named in the story spec's Spec Change Log
**Status:** done

## Epic 51: The full CFE net runs under xdist, and a skip it does not expect fails it (spec-pyforge-steward:CAP-175)

Minted 2026-12-04 from the station Dream's entry of the same date on the operator rulings of 2026-12-03 ("do all the steps", on the four-step plan to cut the `cfe-regression-net` job by 80%) and 2026-12-04 ("env audit landed, start the CFE speed-up"). Steward Epic 159 moved the net into `cfe` and dropped its disk step; the suite is still one pytest process.
**HARD boundaries:**
- The same tests run, pass and skip; no test is deleted, skipped or re-marked to gain time.
- No flag, and no capability text of `spec-pyforge-mason` moves. The `conda-forge-expert` retro and CHANGELOG entry close the story.

### Story 51.1: The full CFE net runs under xdist, and a skip it does not expect fails it

As the operator waiting on the `cfe-regression-net` job,
I want `test-ci` to run under xdist and to fail on a skip the net does not expect,
So that the job answers in under two minutes, and a tool a slimmer environment drops cannot hide as a skip.

**Type:** chore • **Effort:** S • **Deps:** steward 159.4, mason 48.1 • **FR/AD:** spec-pyforge-steward:CAP-175 (realized here; no text change in this station's Spec); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `pixi.toml` (the `test-ci` task), `.github/workflows/cfe-regression-net.yml` (comments, the worker count), `.claude/skills/conda-forge-expert/tests/_skip_guard.py` (new), `.claude/skills/conda-forge-expert/tests/conftest.py`, `.claude/skills/conda-forge-expert/tests/meta/test_skip_guard.py` (new), `.claude/skills/conda-forge-expert/scripts/conda_forge_atlas.py`, `.claude/skills/conda-forge-expert/tests/unit/test_conda_forge_atlas_build.py`, `.claude/skills/conda-forge-expert/CHANGELOG.md`, `.claude/skills/conda-forge-expert/SKILL.md`, `.claude/skills/conda-forge-expert/MANIFEST.yaml`, `.claude/skills/conda-forge-expert/config/skill-config.yaml`, `docs/how-to/pixi-tasks.md` (regenerated)
**Spec:** `planning-artifacts/specs/spec-51-1-the-full-cfe-net-runs-under-xdist-and-a-skip-it-does-not-expect-fails-it.md`
**Given** main `e82256c05f`, where `pixi run -e cfe test-ci` is one process: 154 s on a 16-thread machine for `9689 passed, 30 skipped`, and 125 s of the 165 s job in run 47227835580
**When** the task passes `-n auto --dist loadgroup` and sets `CFE_NET_SKIP_GUARD=1`, the workflow sizes `-n auto` to the runner's vCPUs, and the suite's conftest fails the session on a skip whose reason is not on the net's expected list
**Then** the suite passes with the same passed and skipped counts, under 60 s with `-n 4`, and the `cfe-regression-net` job dispatched on the branch takes under 119 s (80% under the 594 s of run 47082094341)
**And** a test holds that an unexpected skip fails a run, serial and under xdist, and that an expected one does not
**Status:** done

## Epic 52: Mason's converted history passes v7's rules (spec-pyforge-steward:CAP-200)

Minted 2026-12-07 from the station Dream's entry of the same date, "mason's converted history passes v7's rules", on the operator's rulings of that day (recorded on `docs/dreams/pyforge-steward.md`, the entry "The operator answers what the plan of the move to BMAD v7 left open"): (am) 'Judge everything by v7 rules', (an) 'Rewrite until clean', (au) 'After the merge; gates flip when clean (Recommended)' and (bf) 'Confirm all seven (Recommended)', which confirms as written "The history rewrite runs station by station through the v7 dispatch, as its own Epics on main." The Epic realizes `spec-pyforge-steward:CAP-200` (converted history is rewritten until it passes v7's rules), which steward's lane mints in the same change. Mason had no lane in the planning change of 2026-12-06: steward's Stories 165.6 and 165.11 carry its readers, and this Epic is the rewrite alone. This mint moves no capability of `spec-pyforge-mason` and writes no decision line on its memlog.

This plan reads the four rulings as follows; the reading is the plan's, not the operator's words. After the move mason's capability lines are the requirement lines of its initiative ticket and its story specs are plans (steward's Stories 164.3 and 164.4). No converted line or plan is exempt and none is baselined: each is rewritten until `spec_lint.py` and `tickets.py trace` report nothing on mason's initiative. The move merges with doctor's sources `spec-lint` and `ticket-trace` advisory and their findings counted (doctor's Story 83.11), and each source starts failing a pull request in a Story of doctor's Epic 84, which waits on this Epic's Stories and on every other station's. Ruling (n) of 2026-12-06 names a container ticket's requirement and invariant lines; this plan reads it as not binding a line of another document of the initiative, such as the PRD beside the ticket.

Where the rewrite starts for mason, read at `0c3827120e` on 2026-12-07 (each count is taken again when its Story is built):

- `spec-pyforge-mason` holds 37 capability lines, numbered 1 to 37. 27 of them name a Spec after `←`: 7 name `spec-pyforge-mason` itself and 20 name one of six absorbed Specs, each with that Spec's own number.
- `epics.md` holds 51 Epics and 153 Stories before this Epic (52 and 155 with it), and 155 story-spec files stand under `planning-artifacts/specs/` (Stories 2.5 and 5.4 have two each). Eleven Epic headings name a capability of another Spec, and this Epic's is a twelfth.
- No rehearsal converted mason, so mason has no count of findings yet. On warden, the one station the rehearsals converted, the linter found something on every one of the ticket's 69 requirement lines, and the trace found 17 ids with no cover and 25 of 101 plans that did not name an id their entry covers (warden's Epic 39 holds the figures).
- The linter reads a requirement line as one clause: one `shall`, at most 25 words, no vague qualifier, no actorless passive. It skips a file whose status is `done` or `dropped`, a plan and a memlog.

Every Story is minted `blocked` and no story spec is minted yet (the precedent is steward's Epic 159). The Stories are held until the execution pull request of the move has merged and the operator releases them; an agent never flips the key. Each then runs on `main` through the v7 dispatch (marshal's Story 139.2). A dependency on another station's Story is written `<station>:S-<epic>.<story>`.

**HARD boundaries:**
- The Epic runs on `main` after the execution pull request has merged. No Story of it runs on the execution branch, and none before the operator releases it.
- A requirement line of the initiative ticket changes only through `bmad-agent-po`, which records the decision in the ticket's `.memlog.md` first (operator ruling 2026-12-06 (n): 'Through bmad-agent-po (Recommended)'). No Story hand-edits one.
- A rewritten line keeps its id, and no id is dropped or renumbered. By operator rulings 2026-12-07 (aj): 'v7.2 ids everywhere (Recommended)' and (be): 'Prefix every Spec', an id is carried verbatim and carries a prefix; `MASON` is this plan's proposal until the operator reviews the prefixes, and the table's one home is steward's Story 164.4.
- A finding clears by a rewrite. None is baselined, exempted or silenced, and no checker's rule, word limit or file list is changed here: the counts are those of doctor's two sources.
- A rewrite Story edits no dated Dream entry and no archive copy.
- The rewrite moves no product code, no recipe and no file of the `conda-forge-expert` skill. Both halves of mason's suite pass after each Story.
- Each Story takes its counts again when it is built. When one build cannot hold a Story, `bmad-agent-po` splits it into batches after the move, each a ticket of this Epic.
- No flag (`type: chore`; the flag rule binds `type: feature` only). Nothing is written to B, and its pin does not move here.
- Epic 52's number is re-checked against origin/main's highest mason Epic before this block merges; renumber only the lines the branch added. Only the operator flips a `blocked` key.

### Story 52.1: mason's requirement lines pass spec lint, each changed through bmad-agent-po

As the operator who ruled that converted history is judged by v7's rules and rewritten until it is clean,
I want every requirement line of mason's initiative rewritten until the specification linter reports nothing on it,
So that doctor's `spec-lint` count for mason is zero and the check can start failing a pull request.

**Type:** chore • **Effort:** L • **Deps:** steward:S-165.9, doctor:S-83.11 • **FR/AD:** spec-pyforge-steward:CAP-200 (realized here); this mint moves no capability of `spec-pyforge-mason`, and when the Story is built the wording of mason's requirement lines changes through `bmad-agent-po`, each id kept; no AD moves
**Flag:** none (`type: chore`; the flag rule binds `type: feature` only)
**Surface:** `_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-pyforge-mason/SPEC.md` (its 37 capability lines, as the requirement lines of mason's initiative ticket, with that ticket's `.memlog.md`, where steward's Stories 164.3 and 164.4 leave them), `_bmad-output/projects/pyforge-mason/planning-artifacts/prds/prd-pyforge-mason-2026-07-25/prd.md` (the requirement lines the conversion derives from it, and the file itself where the linter reads it), the other live documents of mason's initiative that the linter reads (each where Story 164.3 leaves it)
**Given** the execution pull request has merged and mason's store is its initiative under `program-pyforge`; `spec-pyforge-mason` holds 37 capability lines today (numbered 1 to 37, main `0c3827120e`), each of which the fold makes one requirement line, beside the lines the conversion derives from mason's PRD (not counted: no rehearsal converted mason); the linter reads a requirement line as one clause and asks for one `shall`, at most 25 words, no vague qualifier and no actorless passive; and on warden every one of the 69 folded requirement lines had a finding
**When** the Story takes the count again from doctor's `spec-lint` source; each requirement line with a finding is rewritten through `bmad-agent-po`, which records the decision in the ticket's `.memlog.md` before the line changes; a line that holds several requirements is rewritten in place under its own id, and no id is minted, split or renumbered (spec-pyforge-steward:CAP-200's success: the ids `tickets.py trace` declares are the same before and after); where a line cannot pass without becoming several, the Story stops and asks the operator; and a finding on a line of another live document of the initiative (the PRD beside the ticket, the deferral ledger, a research or test-design document) is cleared by rewriting that line in its own file
**Then** `spec_lint.py --fail-on-findings` over every file doctor's `spec-lint` source reads for mason exits 0, and that source reports no finding for mason; `tickets.py trace` declares the same ids before and after the Story, none added, lost or renumbered; the ticket's `.memlog.md` holds a decision for each changed requirement line; and both halves of mason's suite pass in `pyforge-mason`
**And** the Story's evidence gives the count it started from, by rule and by file, and for each changed id the text before and after; no finding is baselined or exempted and no archive copy or dated Dream entry is edited, so a finding the Story cannot clear by a rewrite stops it and is reported with its file and line; a test or reader that depended on a line's former wording is named in the evidence; the Story stops and reports if the dispatched session cannot drive `bmad-agent-po`; when one build cannot hold the lines, `bmad-agent-po` splits the Story into batches, each a ticket of this Epic, and mason's count is zero only when the last one lands
**Status:** blocked (held until the execution pull request has merged and the operator releases it)

### Story 52.2: mason's plans and entries pass the ticket trace

As the operator who ruled that converted plans are judged by v7's rules like everything else,
I want every epic, entry and plan of mason's initiative rewritten until the coverage trace reports nothing on it,
So that doctor's `ticket-trace` count for mason is zero and the check can start failing a pull request.

**Type:** chore • **Effort:** L • **Deps:** S-52.1, steward:S-165.9, doctor:S-83.11 • **FR/AD:** spec-pyforge-steward:CAP-200 (realized here); no capability of `spec-pyforge-mason` is minted or amended; no AD moves
**Flag:** none (`type: chore`; the flag rule binds `type: feature` only)
**Surface:** `_bmad-output/projects/pyforge-mason/planning-artifacts/epics.md` (its Epics and Stories, as the epic files, the entries and their covers in mason's initiative, where steward's Story 164.3 leaves them), the story specs under `_bmad-output/projects/pyforge-mason/planning-artifacts/specs/` (155 files today, as plans, where Story 164.3 leaves them)
**Given** Story 52.1 has left mason's requirement lines as they will stay; `epics.md` holds 51 Epics and 153 Stories before this Epic and 155 story-spec files stand beside them (main `0c3827120e`), which the conversion turns into epic files, entries and plans; `tickets.py trace` reports an id no epic covers, a cover that names no declared id, a cover that differs between an epic's row in the initiative and the epic file's frontmatter, and a plan that does not name an id its entry covers, and it matches a plan by the id's exact text; a bare number in an old plan is not always mason's own, since 20 capability lines name one of six absorbed Specs with that Spec's number; and eleven Epic headings name a capability of another Spec, this Epic's a twelfth, while `trace` reports another initiative's id in a cover as dangling
**When** the Story takes the count again from doctor's `ticket-trace` source; each id with no cover gains its cover on the epic and the entries that realized it, in both of the epic's places and in the plan's text together; a cover that is wrong is removed in the same places; a bare number in a plan is read through its capability line's `←` marker before it is written as mason's id; and an Epic that realizes another initiative's capability keeps that id in its text and not as a cover
**Then** `tickets.py trace` on mason's initiative reports it clean: no id without a cover, no dangling cover, no covers drift, every epic clean and no plan with a missing id; doctor's `ticket-trace` source reports no finding for mason, and where that source keeps a baseline it holds no row of mason's; `tickets.py status` counts the same tickets by status as before the Story; and both halves of mason's suite pass in `pyforge-mason`
**And** the Story's evidence gives the count it started from by class, and for each id that had no cover the epic and entries that now cover it; a capability that no Story realized is named to the operator and not covered by a guess; no plan's status, `baseline_revision` or review record is changed (v7's migration rule, `.claude/docs/bmad-v7-knowledge-base.md`: a `baseline_revision` is kept only where the record holds a trustworthy one, and missing ones are listed, never inferred; neither `tickets.py trace` nor `spec_lint.py` reads the field; the plans with no `baseline_revision` are listed in the Story's evidence), and no archive copy or dated Dream entry is edited; the Story stops and asks if steward's Story 164.4 rules another form for another initiative's capability; when one build cannot hold the plans, `bmad-agent-po` splits the Story into batches, each a ticket of this Epic, and mason's count is zero only when the last one lands
**Status:** blocked (held until the execution pull request has merged and the operator releases it; Story 52.2 also waits on Story 52.1)
