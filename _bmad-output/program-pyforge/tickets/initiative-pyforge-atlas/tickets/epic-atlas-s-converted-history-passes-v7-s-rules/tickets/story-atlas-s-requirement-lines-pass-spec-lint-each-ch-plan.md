---
title: "atlas's requirement lines pass spec lint, each changed through bmad-agent-po"
type: chore
ticket: 1
status: done
created: '2026-12-18'
story: 58-1-atlas-s-requirement-lines-pass-spec-lint-each-changed-through-bmad-agent-po
spec: spec-pyforge-atlas
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-s-converted-history-passes-v7-s-rules/epic-atlas-s-converted-history-passes-v7-s-rules.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/bmad_spec_lint/spec_lint.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py
  - _bmad-output/projects/pyforge-doctor/CHAIN-CURRENCY-RUNBOOK.md
  - docs/dreams/pyforge-steward.md
---

# Plan: atlas's requirement lines pass spec lint (Story 58.1, STEWRD-CAP-200)

## Intent

**Problem:** the conversion of 2026-12 carried each of atlas's 151 requirement lines over as text the linter reads as
one EARS clause and rejects: 78 lines (`ATLAS-REQ-1` to `ATLAS-REQ-78`, provenance `FR-1` to `FR-78`) that repeat the
PRD's `FR-n` headings as noun phrases with no `shall`, and 73 capability lines (`ATLAS-CAP-1` to `ATLAS-CAP-73`),
each an intent and a `Success:` clause of 28 to 688 words. Three open Epics (36, 41, 42) carry eight requirement lines
that are the same headings, and Epic 58's own ticket carries one foreign line (`STEWRD-CAP-200`). Doctor's `spec-lint`
source (doctor Story 83.11) reports 237 findings for atlas in 5 files.

**Approach:** the session path of operator ruling 2026-12-18 (dg), 'One PR, subagent lanes (Recommended)', on lane
branch `v7c-atlas`. Each line changes through `bmad-agent-po` (Sofia, rendered by `_bmad/scripts/render_skill.py`): one
`(decision by claude)` entry per changed line on atlas's `.memlog.md` first, naming the id and carrying the new text,
then the line itself, id and provenance kept, in the same commit. Three kinds of line, by the operator's rulings (dl)
and (dm) of 2026-12-18:

- **Requirement lines** (`ATLAS-REQ-n`): the line becomes the one EARS clause of at most 25 words that states its
  requirement; the PRD's `FR-n` text stays verbatim and unchanged.
- **Capability lines** (`ATLAS-CAP-n`): the line becomes one intent clause; its former text after the
  `- ATLAS-CAP-n: ` prefix moves byte for byte into a spec-authored companion, `capabilities-pyforge-atlas/
  capabilities-pyforge-atlas.md`, under a heading `## ATLAS-CAP-n`, listed in the initiative's `companions:` and
  References; each decision names `capabilities-pyforge-atlas.md § ATLAS-CAP-n`.
- **Epic lines** (the three open Epics' `ATLAS-CAP-n` headings and Epic 58's `STEWRD-CAP-200`): each becomes one EARS
  clause, the decision on the initiative's memlog (an Epic has no memlog of its own).

Batches of about 25 lines, one commit each.

## Boundaries & Constraints

**Always:** the id and the `(FR-n)` provenance of each line kept; the `← <PREFIX>-CAP-n` arrow kept where the line has
one (doctor's `one-chain` and `board` sources read it); the decision entry before the line; the PRD's own `FR-n` text
unchanged (`prd-pyforge-atlas-2026-07-17.md`); a moved capability's text byte for byte.

**Never:** a change to `spec_lint.py`, doctor's source, a baseline or an exemption; a minted, split or renumbered id;
another plan's `status` or any plan's `baseline_revision`; a Dream, an `archive/` or `archive-v6/` file; atlas's code.

## Acceptance Criteria

The story file's clauses
(`story-atlas-s-requirement-lines-pass-spec-lint-each-changed-throug.md`, section Requirements) are the criteria;
this plan does not restate them. Each is checked under Verification and its evidence is in Result.

## Verification

**Commands:**

- `pixi run -e pyforge-atlas kedro-test` -- expected: exit 0
- `pixi run -e pyforge-atlas kedro-catalog-check` -- expected: exit 0

**Manual checks:**

- `uv run --no-cache _bmad/method/scripts/spec_lint.py --fail-on-findings <the files doctor's source hands for atlas>`
  exits 0 (the files: `store.lint_tickets(root, "atlas")`).
- `pixi run --frozen -e pyforge-guild spec-lint-check` prints no `pyforge-atlas` warn.
- `tickets.py trace initiative-pyforge-atlas` declares the same ids before and after.
- `pixi run --frozen -e pyforge-atlas pyforge-atlas-test` and `pyforge-atlas-live-test` exit 0 (never with
  `PYFORGE_ATLAS_CREDENTIALED` set).
- `pixi run --frozen -e pyforge-guild chain-currency-sweep-check -- --project pyforge-atlas`,
  `memlog-fidelity-check` and `v6-planning-path-check` exit 0; scribe's `test_spec_not_behind_memlog.py` passes.
- `git diff 9bab3a0565 -- _bmad/method/scripts/spec_lint.py src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py`
  is empty.

## Result

**Starting count, read 2026-12-18 at `9bab3a0565` (the lane's base; the same findings as at `7978755c61`):** doctor's
source hands 59 files for atlas (the initiative ticket, the Epic tickets and this Story's file); the linter checks 7 and
skips 52 (done epics). 237 findings: `ears-missing-pattern` 160, `ste-sentence-length` 73, `ste-vague-qualifier` 4.

| File | `ears-missing-pattern` | `ste-sentence-length` | `ste-vague-qualifier` |
| --- | --- | --- | --- |
| `initiative-pyforge-atlas.md` (78 `ATLAS-REQ` lines 32 to 109, 73 `ATLAS-CAP` lines 110 to 182) | 151 | 73 | 4 |
| `epic-basilisk-the-ot-identity-sources-and-the.md` (lines 28 to 30) | 3 | 0 | 0 |
| `epic-every-atlas-requirement-derives-from-a-capabilit.md` (lines 31 and 32) | 2 | 0 | 0 |
| `epic-every-pre-rule-atlas-runtime-capability-sits-beh.md` (lines 29 to 31) | 3 | 0 | 0 |
| `epic-atlas-s-converted-history-passes-v7-s-rules.md` (line 46, `STEWRD-CAP-200`) | 1 | 0 | 0 |

The ids `tickets.py trace` declares at the start: 151 (`ATLAS-REQ-1` to `ATLAS-REQ-78`, `ATLAS-CAP-1` to
`ATLAS-CAP-73`; recorded in `declared-ids-start.txt` of the lane's scratch folder).

**Readers of a line's wording** (checked before the first batch):

- Atlas's own tests name `ATLAS-CAP-n` only in docstrings; none reads a requirement or capability line of the ticket.
- doctor's `one_chain.py` (`fr-without-cap`) reads each `- <id> (FR-n): <text>` line with its `←` arrow.
- doctor's `capability_ledger.py` splits a capability line at `Success:`; Story 84.6 teaches it to read the companion's
  `## ATLAS-CAP-n` sections.
- scribe's `test_spec_not_behind_memlog.py`: a memlog entry newer than the last change of the requirement lines puts
  the ticket behind, so each batch's entries and lines land in one commit.

**Batches:** each row below is one commit; the text of each id before and after is in the section after it.

| Batch | Commit | Lines | Findings after (rule: count) |
| --- | --- | --- | --- |
| 1 | `6734c731a8` | `ATLAS-REQ-1` to `ATLAS-REQ-25` (25 lines, 22 of them `FR-1` to `FR-22` kernel headings) | 212 |
| 2 | `e3157397d8` | `ATLAS-REQ-26` to `ATLAS-REQ-50` (25 lines) | 187 |
| 3 | `b0ee086a84` | `ATLAS-REQ-51` to `ATLAS-REQ-78` (28 lines) and Epic 58's `STEWRD-CAP-200` line | 158 (initiative ticket 150: `ears-missing-pattern` 73, `ste-sentence-length` 73, `ste-vague-qualifier` 4; the three open Epics 8) |
| 4 | `99b3f9c887` | `ATLAS-CAP-1` to `ATLAS-CAP-25`, the companion `capabilities-pyforge-atlas.md` created, its path in `companions:` and References | 107 |
| 5 | `b6880071aa` | `ATLAS-CAP-26` to `ATLAS-CAP-50` | 56 |
| 6 | `154cee4df4` | `ATLAS-CAP-51` to `ATLAS-CAP-73`, the eight requirement lines of Epics 36, 41 and 42, and two Constraint lines | 0 |

Between batches 1 and 2, `96c994a165` re-points the initiative's surface glob for the deferred-work ledger (see below).

Each batch wrote its `(decision by claude)` entries on atlas's `.memlog.md` through `memlog.py append`, then the lines,
in one commit: 25, 25, 29, 25, 25 and 33 entries (one per line; the last holds 23 capability lines, 8 Epic lines and 2
Constraint lines). After them: `tickets.py trace` declares the same 151 ids and 95 stay uncovered (Story 58.2's);
scribe's `test_spec_not_behind_memlog.py` 26 passed.

**Capabilities companion (ruling (dm)).** `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/capabilities-pyforge-atlas/capabilities-pyforge-atlas.md`
(frontmatter `title`, `type: companion`, `parent: initiative-pyforge-atlas`, `created: '2026-12-18'`) holds 73 sections,
`## ATLAS-CAP-1` to `## ATLAS-CAP-73`, each one paragraph: the line's former text after its `- ATLAS-CAP-n: ` prefix.
A script compared every section with the line at the base commit `9bab3a0565`: 73 of 73 byte-equal. The initiative
ticket's `companions:` frontmatter and References gain the path, and the Story's `surface` lists it. Each capability
decision on the memlog names `capabilities-pyforge-atlas.md § ATLAS-CAP-n`. No capability line of atlas has an
`ATLAS-CAP-n` arrow (`←`), so none is lost.

**Requirement lines derived from the PRD (ruling (dl)).** All 78 `ATLAS-REQ-n` lines were the PRD's own `FR-n` heading,
checked one by one against `prd-pyforge-atlas-2026-07-17.md` (`#### FR-n:` for FR-1 to FR-22 and FR-61 to FR-78,
`###### FR-n:` for the satellite FR-23 to FR-60): no fold damage, none held other text. Each line is now the one EARS
clause of at most 25 words; the verb comes from the FR's own paragraph; the PRD is unchanged (no file of the PRD
folder is in this lane's diff).

**Constraint lines.** Two lines of the initiative's `## Constraints` held a word the linter reads as a vague qualifier
(`ste-vague-qualifier`): `One execution plane.` ("rejected fast" now "rejected at once") and `Offline degradation is
skip-and-mark-stale, never raise.` ("skips gracefully" now "skips"). The other two of the four qualifier findings sat in
`ATLAS-CAP-20` and `ATLAS-CAP-49`, which became intent clauses. Each Constraint decision is on the memlog before the
line; neither line names an id.

**Surface glob (the lead's addition, DW-doctor-83-4).** Line 11 of the initiative ticket named
`_bmad-output/projects/pyforge-atlas/planning-artifacts/deferred-work-ledger.md`, a v6 path that matches no tracked
file. It now names `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/deferred-work-ledger.md` (the file
exists; `homes-pyforge-atlas.tsv` maps `deferred-work-ledger.md` to it), commit `96c994a165`. No `Surface reconcile`
line and no stamp: the lead stamps at integration. After the edit `spec-surface` no longer lists the stale-surface
warn for it, and reports `drift: fail -- atlas/pyforge-atlas: ... deferred-work-ledger.md added but no Surface
reconcile line` (the lead's stamp clears it).

**Chain currency.** `chain-currency-sweep-check -- --project pyforge-atlas` exits 0 after batch 1 and after the last
batch: the Spec stage dates 2026-12-18 against the PRD's `updated: "2026-12-17"`, one day, which `_FEEDS_GRACE_DAYS`
(`scripts/fleet_scan.py`) allows. So the PRD and the architecture are not re-stamped and carry no
`## Currency reconciliation` section, and Epic 58 carries no validation note. A later memlog date two days or more
past the PRD would need the reconcile of the runbook.

**Plans touched.** This plan only, for Story 58.1. Story 58.2's lane work touches Story 54.2's plan and its own (see its plan); none of the plans has a `baseline_revision`, and no plan's `status` changed except through `tickets.py mark` on this Story's own plan.

**Checks (exit codes, on commit `94af0fd881` plus this section; each read from its own exit code, 2026-12-18 to 2026-12-19):**

| Check | Exit |
| --- | --- |
| `uv run --no-cache _bmad/method/scripts/spec_lint.py --fail-on-findings <the 59 files doctor's source reads for atlas>` | 0 (9 checked, 0 findings) |
| `pixi run --frozen -e pyforge-guild spec-lint-check` | 0 (`pyforge-atlas: no lint finding in 9 ticket files`) |
| `pixi run --frozen -e pyforge-guild chain-currency-sweep-check -- --project pyforge-atlas` | 0 |
| `pixi run --frozen -e pyforge-guild memlog-fidelity-check` | 0 |
| `pixi run --frozen -e pyforge-guild v6-planning-path-check` | 0 |
| `pixi run --frozen -e pyforge-atlas kedro-test` (policy verify command) | 0 (384 passed) |
| `pixi run --frozen -e pyforge-atlas kedro-catalog-check` (policy verify command) | 0 (70 passed) |
| `pixi run --frozen -e pyforge-atlas pyforge-atlas-test` | 0 (the first segment 3,052 passed, 19 skipped; the second 166 passed). One earlier run exited 1 on `tests/integration/dashboard/test_dashboard_e2e.py::test_every_grounded_page_renders_rows_on_the_fixture_data_root` (`ERR_CONNECTION_REFUSED` on a local port); it passed on the run before and the run after, with no change under `src/` |
| `pixi run --frozen -e pyforge-atlas pyforge-atlas-live-test` | 0 (103 passed) |
| `pixi run --frozen -e pyforge-scribe python -m pytest -q .../test_spec_not_behind_memlog.py` | 0 (26 passed) |
| `pixi run --frozen -e pyforge-guild ticket-trace-check` | 0; atlas: `uncovered` 38 and `epic-uncovered` 3, all in the baseline, 0 new |

`PYFORGE_ATLAS_CREDENTIALED` was never set. The suites ran from the lane worktree, whose `src/` is unchanged from `9bab3a0565`.

**Checks re-run after rulings (dt) to (dw), on commit `957c37f826` (2026-12-19):** `spec_lint.py --fail-on-findings` 0; `spec-lint-check` 0 (atlas ok); `ticket-trace-check` 0 (atlas: no gap); `chain-currency-sweep-check -- --project pyforge-atlas` 0; `memlog-fidelity-check` 0; `v6-planning-path-check` 0; scribe `test_spec_not_behind_memlog.py` 0 (26 passed); `pyforge-atlas-test` 0; `pyforge-atlas-live-test` 0; `kedro-test` 0; `kedro-catalog-check` 0.

**Review findings L1 to L6 folded (2026-12-19), checks re-run on commit `17e15e86e0`:** the chain-currency reconcile ran by the runbook (the PRD and the architecture re-stamped `2026-12-19`, each with a `## Currency reconciliation — 2026-12-19` section; a `Decision:` and a `Validation 2026-12-19` line in Epic 58's Notes). `spec_lint.py --fail-on-findings` 0; `chain-currency-sweep-check -- --project pyforge-atlas` 0; `memlog-fidelity-check` 0; `v6-planning-path-check` 0; scribe `test_spec_not_behind_memlog.py` 0 (26 passed); `ticket-trace-check` 0 (atlas: no gap); `pyforge-atlas-test` 0; `pyforge-atlas-live-test` 0; `kedro-test` 0; `kedro-catalog-check` 0.

**Text of each requirement id before and after, batches 1 to 3 (the line is the PRD's `FR-n` heading, kept verbatim at the PRD):**

- `ATLAS-REQ-1` (initiative ticket, line 32). Before: Declarative data access via the Kedro Data Catalog ← ATLAS-CAP-2 After: Atlas's Kedro pipelines shall access every source and output through declared datasets in the Kedro Data Catalog ← ATLAS-CAP-2
- `ATLAS-REQ-2` (initiative ticket, line 33). Before: Phases refactored into modular, DAG-resolved pipelines ← ATLAS-CAP-1 After: Atlas shall run its phases as modular pipelines whose execution order resolves from the DAG ← ATLAS-CAP-1
- `ATLAS-REQ-3` (initiative ticket, line 34). Before: `IncrementalParquetDataset` preserves TTL gating ← ATLAS-CAP-3 After: The `IncrementalParquetDataset` class shall preserve TTL gating ← ATLAS-CAP-3
- `ATLAS-REQ-4` (initiative ticket, line 35). Before: `phase_state` removed; resumability via runner + persisted Parquet ← ATLAS-CAP-3, ATLAS-CAP-7 After: Atlas shall remove `phase_state` and resume interrupted runs from the Kedro runner and persisted Parquet ← ATLAS-CAP-3, ATLAS-CAP-7
- `ATLAS-REQ-5` (initiative ticket, line 36). Before: DuckDB replaces SQLite and all fragmented compute proposals ← ATLAS-CAP-6 After: Atlas shall use DuckDB in place of SQLite and all fragmented compute proposals ← ATLAS-CAP-6
- `ATLAS-REQ-6` (initiative ticket, line 37). Before: Dagster orchestrates schedules + retries via `kedro-dagster` ← ATLAS-CAP-4, ATLAS-CAP-5, ATLAS-CAP-15 After: Atlas shall orchestrate its schedules and retries in Dagster through `kedro-dagster` ← ATLAS-CAP-4, ATLAS-CAP-5, ATLAS-CAP-15
- `ATLAS-REQ-7` (initiative ticket, line 38). Before: MCP surface preserved (Kedro-API-native; kedro-mcp never load-bearing) ← ATLAS-CAP-9 After: Atlas shall preserve its MCP surface, authored over Kedro APIs, with kedro-mcp never load-bearing ← ATLAS-CAP-9
- `ATLAS-REQ-8` (initiative ticket, line 39). Before: A2A interface for inter-agent collaboration ← ATLAS-CAP-10 After: Atlas shall provide an A2A interface for collaboration between its analytical agent and the recipe-authoring agent ← ATLAS-CAP-10
- `ATLAS-REQ-9` (initiative ticket, line 40). Before: Boring Semantic Layer over the catalog (Ibis → DuckDB) ← ATLAS-CAP-8 After: Atlas shall declare its metrics in a Boring Semantic Layer over the catalog (Ibis → DuckDB) ← ATLAS-CAP-8
- `ATLAS-REQ-10` (initiative ticket, line 41). Before: Read surface migrates from 28 CLIs to Vizro / Vizro-AI ← ATLAS-CAP-8 After: Atlas shall migrate its read surface from 28 CLIs to Vizro and Vizro-AI ← ATLAS-CAP-8
- `ATLAS-REQ-11` (initiative ticket, line 42). Before: Data-quality contracts halt bad data (pandera-first) ← ATLAS-CAP-11 After: Atlas shall halt a run on a data-quality contract violation, with pandera contracts first ← ATLAS-CAP-11
- `ATLAS-REQ-12` (initiative ticket, line 43). Before: Lineage + observability via OpenLineage + OpenTelemetry ← ATLAS-CAP-12 After: Atlas shall emit lineage through OpenLineage and traces through OpenTelemetry for its nodes, runs and queries ← ATLAS-CAP-12
- `ATLAS-REQ-13` (initiative ticket, line 44). Before: Universal SBOM ingestion normalized to CycloneDX ← ATLAS-CAP-13 After: Atlas shall ingest every supported manifest format and normalize it to CycloneDX ← ATLAS-CAP-13
- `ATLAS-REQ-14` (initiative ticket, line 45). Before: Dependency-hygiene scan node (deptry) ← ATLAS-CAP-13 After: Atlas shall provide a dependency-hygiene scan node that runs deptry ← ATLAS-CAP-13
- `ATLAS-REQ-15` (initiative ticket, line 46). Before: Transitive resolution + the universe BOM extend the intake ← ATLAS-CAP-13, ATLAS-CAP-15 After: Atlas shall extend its SBOM intake with transitive resolution and the universe BOM ← ATLAS-CAP-13, ATLAS-CAP-15
- `ATLAS-REQ-16` (initiative ticket, line 47). Before: Unified CI policy gate ← ATLAS-CAP-13 After: Atlas shall provide one unified CI policy gate whose exit code CI consumes ← ATLAS-CAP-13
- `ATLAS-REQ-17` (initiative ticket, line 48). Before: WASM portability for the intelligence surface ← ATLAS-CAP-16 After: Atlas shall run its intelligence surface in a browser through WASM, against a static host ← ATLAS-CAP-16
- `ATLAS-REQ-18` (initiative ticket, line 49). Before: Pixi-first, nebi-scaffolded, conda-forge-only ← ATLAS-CAP-72 After: Atlas shall source every component from conda-forge, manage it in `pixi.toml` and scaffold it with `nebi` ← ATLAS-CAP-72
- `ATLAS-REQ-19` (initiative ticket, line 50). Before: Conda-native vulnerability source — Basilisk (prefix.dev) ← ATLAS-CAP-14 After: Atlas shall ingest conda-native vulnerability advisories from Basilisk (prefix.dev) ← ATLAS-CAP-14
- `ATLAS-REQ-20` (initiative ticket, line 51). Before: Release-to-availability velocity signal (rebuild-cadence-guarded) ← ATLAS-CAP-14 After: Atlas shall compute a release-to-availability velocity signal guarded against rebuild cadence ← ATLAS-CAP-14
- `ATLAS-REQ-21` (initiative ticket, line 52). Before: Migration-readiness source — conda-forge-bot-data status datasets ← ATLAS-CAP-14 After: Atlas shall ingest migration readiness from the conda-forge-bot-data status datasets ← ATLAS-CAP-14
- `ATLAS-REQ-22` (initiative ticket, line 53). Before: Karpathy wiki + agent crews + CMS sync + Dagster triggers ← ATLAS-CAP-17 After: Atlas shall deliver the Karpathy wiki, its agent crews, the CMS sync and the Dagster triggers ← ATLAS-CAP-17
- `ATLAS-REQ-23` (initiative ticket, line 54). Before: Pre-commit hooks mirror a subset of the gate After: The pre-commit hooks shall mirror a subset of the gate
- `ATLAS-REQ-24` (initiative ticket, line 55). Before: Local CI execution After: The Workspace shall let a developer execute the CI workflows locally before pushing
- `ATLAS-REQ-25` (initiative ticket, line 56). Before: Behavioural test tier with selectable slices After: The Workspace shall support a behavioural test tier whose slices a developer selects by tag
- `ATLAS-REQ-26` (initiative ticket, line 57). Before: Every Mandate is classified as Platform Invariant or Domain Default After: The Constitution shall classify every Mandate as a Platform Invariant or a Domain Default
- `ATLAS-REQ-27` (initiative ticket, line 58). Before: Domain Default overrides require a recorded decision After: The platform shall require a recorded decision for every Domain Default override
- `ATLAS-REQ-28` (initiative ticket, line 59). Before: Violations report the clause they violate After: An automated check that fails a Mandate shall name the Constitution clause that the violation breaks
- `ATLAS-REQ-29` (initiative ticket, line 60). Before: Mandates without an enforcing check are visible After: The platform shall report which Mandates have no enforcing automated check
- `ATLAS-REQ-30` (initiative ticket, line 61). Before: Constitution amendment is a governed, versioned process After: The Constitution shall change only through a governed, versioned amendment process
- `ATLAS-REQ-31` (initiative ticket, line 62). Before: Architecture decisions are recorded After: Contributors shall record each significant architecture decision as a decision record
- `ATLAS-REQ-32` (initiative ticket, line 63). Before: Documentation exists where the Constitution requires it After: Every major directory shall carry the documentation that the Constitution requires
- `ATLAS-REQ-33` (initiative ticket, line 64). Before: Every Package has a named Trusted Committer After: Every Package shall name a Trusted Committer
- `ATLAS-REQ-34` (initiative ticket, line 65). Before: A documented contribution path for outside contributors After: The Workspace shall document one contribution path for outside contributors to a Package they do not own
- `ATLAS-REQ-35` (initiative ticket, line 66). Before: Branch and commit conventions are enforced After: The Workspace shall enforce its branch and commit conventions automatically
- `ATLAS-REQ-36` (initiative ticket, line 67). Before: Merge gates are explicit and automated After: The Workspace shall state each merge gate explicitly and automate its check
- `ATLAS-REQ-37` (initiative ticket, line 68). Before: Scaffolding templates for new Packages and Data Products After: The Workspace shall provide scaffolding templates for new Packages and Data Products
- `ATLAS-REQ-38` (initiative ticket, line 69). Before: Contribution and reuse are measured After: The platform shall measure contribution and reuse across teams over time
- `ATLAS-REQ-39` (initiative ticket, line 70). Before: Versioned SBOM for every built artifact After: The build shall attach a versioned SBOM to every built artifact
- `ATLAS-REQ-40` (initiative ticket, line 71). Before: Runtime-scoped and full SBOM variants After: The platform shall produce a runtime-scoped SBOM and a full SBOM variant for each artifact
- `ATLAS-REQ-41` (initiative ticket, line 72). Before: SBOM carries a dependency graph, not a flat component list After: Each SBOM shall carry a dependency graph, not a flat component list
- `ATLAS-REQ-42` (initiative ticket, line 73). Before: Build Provenance attestation After: Every built artifact shall carry a Build Provenance attestation
- `ATLAS-REQ-43` (initiative ticket, line 74). Before: Continuous vulnerability gating with exploitation status After: The platform shall gate continuously on vulnerabilities, using exploitation status
- `ATLAS-REQ-44` (initiative ticket, line 75). Before: Schema-validated Compliance Report After: The compliance gate shall emit one schema-validated Compliance Report
- `ATLAS-REQ-45` (initiative ticket, line 76). Before: Baselining and grandfathering After: The gate shall let a team baseline and grandfather existing findings while new findings still fail
- `ATLAS-REQ-46` (initiative ticket, line 77). Before: Licence policy enforcement After: The gate shall enforce a declared licence policy on component licences
- `ATLAS-REQ-47` (initiative ticket, line 78). Before: Remediation proposals are automated and opt-in After: The platform shall propose dependency remediations automatically, only on opt-in
- `ATLAS-REQ-48` (initiative ticket, line 79). Before: Domain-owned Data Products with enforced boundaries After: Each Data Product shall belong to exactly one Domain whose boundary the platform enforces
- `ATLAS-REQ-49` (initiative ticket, line 80). Before: Three-Layer refinement model After: Every Data Product shall declare its Layer as `Raw`, `Curated` or `Consumption`
- `ATLAS-REQ-50` (initiative ticket, line 81). Before: Enforced Asset naming convention After: The gate shall enforce the Asset naming convention `<domain>_<layer>_<entity>_<verb>`
- `ATLAS-REQ-51` (initiative ticket, line 82). Before: Asset metadata contract After: Every Asset shall declare owner, domain, layer and update frequency as structured metadata
- `ATLAS-REQ-52` (initiative ticket, line 83). Before: Data Product contracts with compatibility policy After: Each Data Product shall publish a schema contract with a compatibility policy that versions breaking changes
- `ATLAS-REQ-53` (initiative ticket, line 84). Before: Asset test requirements After: Every Asset shall have tests for input validation, transformation logic, output schema, edge cases and upstream integration
- `ATLAS-REQ-54` (initiative ticket, line 85). Before: Reference Domain implementation After: The Workspace shall ship one Reference Domain, implemented end to end as the pattern for others
- `ATLAS-REQ-55` (initiative ticket, line 86). Before: Air-Gap Mode parity After: Air-Gap Mode shall offer every capability that is available with public network access
- `ATLAS-REQ-56` (initiative ticket, line 87). Before: Declarative, environment-promoted deployment After: The platform shall deploy from declared state and promote it between Stages under each Stage's policy
- `ATLAS-REQ-57` (initiative ticket, line 88). Before: Secrets are never committed and are validated at startup After: The platform shall keep secrets out of version control and check their presence at process start
- `ATLAS-REQ-58` (initiative ticket, line 89). Before: Data Classification is enforced, not merely documented After: The platform shall enforce each Stage's Data Classification on the data and controls that Stage allows
- `ATLAS-REQ-59` (initiative ticket, line 90). Before: One-command local stack lifecycle After: The Workspace shall let a developer start, stop and inspect the local stack, and each service, with single commands
- `ATLAS-REQ-60` (initiative ticket, line 91). Before: Stable public task API After: The Workspace shall name a small public task API and keep it stable
- `ATLAS-REQ-61` (initiative ticket, line 92). Before: kedro-skills audit-then-adopt ← ATLAS-CAP-70 After: Atlas shall audit the kedro-skills guidance against its architecture invariants and adopt only the passing content ← ATLAS-CAP-70
- `ATLAS-REQ-62` (initiative ticket, line 93). Before: Always-current published DAG view ← ATLAS-CAP-41, ATLAS-CAP-62 After: Atlas shall publish a DAG view of the real package, rebuilt whenever its pipelines change ← ATLAS-CAP-41, ATLAS-CAP-62
- `ATLAS-REQ-63` (initiative ticket, line 94). Before: A recorded verdict on `vscode-kedro` ← ATLAS-CAP-71 After: Atlas shall record a dated adopt-or-defer verdict on `vscode-kedro` ← ATLAS-CAP-71
- `ATLAS-REQ-64` (initiative ticket, line 95). Before: Trending ingest ← ATLAS-CAP-53 After: Atlas shall ingest GitHub-trending packaging candidates on a schedule ← ATLAS-CAP-53
- `ATLAS-REQ-65` (initiative ticket, line 96). Before: Tier classification ← ATLAS-CAP-54 After: Atlas shall classify each candidate into a packaging tier by declared rules ← ATLAS-CAP-54
- `ATLAS-REQ-66` (initiative ticket, line 97). Before: Operator surface ← ATLAS-CAP-55 After: Atlas shall answer what is worth packaging next through a read-only `trending-candidates` command and MCP tool ← ATLAS-CAP-55
- `ATLAS-REQ-67` (initiative ticket, line 98). Before: Fixed-source audit track ← ATLAS-CAP-56 After: Atlas shall audit a declared candidate list, re-verifying each candidate's current state before it proposes the candidate ← ATLAS-CAP-56
- `ATLAS-REQ-68` (initiative ticket, line 99). Before: Downstream handoff ← ATLAS-CAP-57 After: Atlas shall hand a selected candidate to Mason's packaging flow as structured data ← ATLAS-CAP-57
- `ATLAS-REQ-69` (initiative ticket, line 100). Before: Atlas keeps each scanned repo's dependency history ← ATLAS-CAP-61 After: Atlas shall keep each scanned repo's dependency history ← ATLAS-CAP-61
- `ATLAS-REQ-70` (initiative ticket, line 101). Before: The DAG export reaches Pages as a workflow artifact ← ATLAS-CAP-62 (amends ATLAS-CAP-41; FR-62's producer) After: Atlas's producer workflow shall hand the DAG export to the Pages build as a workflow artifact ← ATLAS-CAP-62 (amends ATLAS-CAP-41; FR-62's producer)
- `ATLAS-REQ-71` (initiative ticket, line 102). Before: Vizro boards publish as static exports under `/dashboard/vizro/` ← ATLAS-CAP-63 After: Atlas shall publish the Vizro boards as static exports under `/dashboard/vizro/` ← ATLAS-CAP-63
- `ATLAS-REQ-72` (initiative ticket, line 103). Before: A plain run fills every dataset a public source serves ← ATLAS-CAP-64 After: A plain Atlas run shall fill every dataset that a public source serves ← ATLAS-CAP-64
- `ATLAS-REQ-73` (initiative ticket, line 104). Before: VCS and registry fetches cover the full universe, credentialed on opt-in ← ATLAS-CAP-65 After: Atlas shall run its VCS and registry fetches over the full universe, with credentials only on opt-in ← ATLAS-CAP-65
- `ATLAS-REQ-74` (initiative ticket, line 105). Before: The Basilisk population runs ← ATLAS-CAP-66 After: Atlas shall run the Basilisk population through driver nodes ← ATLAS-CAP-66
- `ATLAS-REQ-75` (initiative ticket, line 106). Before: The OT identity sources fill on opt-in ← ATLAS-CAP-67 After: Atlas shall fill the OT identity sources only on opt-in ← ATLAS-CAP-67
- `ATLAS-REQ-76` (initiative ticket, line 107). Before: The query-plane estate source has a producer ← ATLAS-CAP-68 After: A named Atlas node shall produce the query-plane estate source ← ATLAS-CAP-68
- `ATLAS-REQ-77` (initiative ticket, line 108). Before: The Vizro boards read the datasets the pipelines write ← ATLAS-CAP-69 After: The Vizro boards shall read the datasets that the pipelines write ← ATLAS-CAP-69
- `ATLAS-REQ-78` (initiative ticket, line 109). Before: The public contract is recorded beside the Spec and held to the code ← ATLAS-CAP-73 After: Atlas shall record its public contract beside the Spec and hold the record to the code ← ATLAS-CAP-73
- `STEWRD-CAP-200` (Epic 58's ticket, line 46). Before: converted history is rewritten until it passes v7's rules After: this Epic shall rewrite atlas's converted history until it passes v7's rules

**Text of each capability id before and after, batches 4 to 6 (the former text is the companion's section):**

- `ATLAS-CAP-1` (initiative ticket, line 110). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-1. After: Atlas shall run each unit of ingestion or compute as a pure function with declared inputs and outputs, ordered by the dependency graph
- `ATLAS-CAP-2` (initiative ticket, line 111). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-2. After: Atlas shall keep data-access logic out of node functions and send each credential only to the host it belongs to
- `ATLAS-CAP-3` (initiative ticket, line 112). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-3. After: Atlas shall make freshness, resumption and re-fetch decisions in one reusable dataset class, never in a node
- `ATLAS-CAP-4` (initiative ticket, line 113). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-4. After: Atlas shall give the operator scheduled, retried, per-node-budgeted runs to watch, with every entry point on identical machinery
- `ATLAS-CAP-5` (initiative ticket, line 114). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-5. After: Atlas shall let upstream release activity pull the pipeline forward incrementally instead of waiting for the next scheduled tick
- `ATLAS-CAP-6` (initiative ticket, line 115). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-6. After: Atlas shall run analytical compute, graph traversal and semantic retrieval in the same store, over the same canonical files
- `ATLAS-CAP-7` (initiative ticket, line 116). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-7. After: Atlas shall retire the legacy orchestrator only against evidence that a human signed
- `ATLAS-CAP-8` (initiative ticket, line 117). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-8. After: Atlas shall define metric logic in exactly one place and route every read surface (page, natural-language query, agent read) through it
- `ATLAS-CAP-9` (initiative ticket, line 118). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-9. After: Atlas shall let an authoring or execution agent run a named pipeline and read its dataset without a load-bearing plugin
- `ATLAS-CAP-10` (initiative ticket, line 119). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-10. After: Atlas shall move insights, contract violations and policy breaches between the analytical agent and the recipe-authoring agent as structured payloads, never prose
- `ATLAS-CAP-11` (initiative ticket, line 120). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-11. After: Atlas shall stop a run on a malformed upstream payload rather than let the payload land in the store quietly
- `ATLAS-CAP-12` (initiative ticket, line 121). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-12. After: Atlas shall record lineage and traces so that an operator diagnoses a failure or a slow run without reading source
- `ATLAS-CAP-13` (initiative ticket, line 122). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-13. After: Atlas shall give CI one schema-validated artifact and one exit code, so CI never scrapes CLI text
- `ATLAS-CAP-14` (initiative ticket, line 123). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-14. After: Atlas shall carry a newly ingested signal to the read surface without renegotiating parity scope or repeating a known measurement error
- `ATLAS-CAP-15` (initiative ticket, line 124). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-15. After: Atlas shall run reports and exports as downstream nodes of the rebuild, so a consumer never reads an old one silently
- `ATLAS-CAP-16` (initiative ticket, line 125). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-16. After: The intelligence surface of Atlas shall run in a browser against a static host
- `ATLAS-CAP-17` (initiative ticket, line 126). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-17. After: Atlas's agent crews shall compile, lint, publish and answer over a wiki built from pipeline outputs, without writing pipeline data
- `ATLAS-CAP-18` (initiative ticket, line 127). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-18. After: The Workspace shall let a platform engineer declare one root from which Environments compose from named Features, with every Package carrying a declared owner
- `ATLAS-CAP-19` (initiative ticket, line 128). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-19. After: The Workspace shall produce one authoritative lock of native and Python packages, with derived exports, an offline bundle and host-scoped credentials
- `ATLAS-CAP-20` (initiative ticket, line 129). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-20. After: The Workspace shall give a developer one command that executes every check CI executes, with pre-commit mirroring a subset
- `ATLAS-CAP-21` (initiative ticket, line 130). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-21. After: The Constitution shall classify every Mandate machine-readably as a Platform Invariant or a Domain Default, with violations naming their clause and amendment versioned
- `ATLAS-CAP-22` (initiative ticket, line 131). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-22. After: Every Package shall name a Trusted Committer for outside contributions, with a documented contribution path and automatically enforced branch, commit and merge conventions
- `ATLAS-CAP-23` (initiative ticket, line 132). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-23. After: Every built artifact shall carry a versioned SBOM and a build-provenance attestation, continuously gated on vulnerabilities through one schema-validated Compliance Report
- `ATLAS-CAP-24` (initiative ticket, line 133). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-24. After: Each Domain shall own Data Products layered Raw, Curated and Consumption, with enforced naming, a metadata contract, versioned schema contracts and one reference Domain
- `ATLAS-CAP-25` (initiative ticket, line 134). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-25. After: The platform shall offer every capability in Air-Gap Mode, deploy declaratively, keep secrets out of version control and bound each Stage by Data Classification
- `ATLAS-CAP-26` (initiative ticket, line 135). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-26. After: The Workspace shall let a developer start, stop and inspect the local stack, and each service, with single commands and a stable public task API
- `ATLAS-CAP-27` (initiative ticket, line 136). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-27. After: The OIDC-authenticated FastAPI endpoint shall check an uploaded `.xlsx` file in a WASI Preview 2 sandbox before any row reaches ingestion
- `ATLAS-CAP-28` (initiative ticket, line 137). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-28. After: `dbt-duckdb` shall transform Bronze into schema-declared Silver and Gold models, with column-level lineage and a failing `dbt test` blocking promotion
- `ATLAS-CAP-29` (initiative ticket, line 138). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-29. After: One W3C trace ID, minted at the browser or API boundary, shall correlate OTel spans and OpenLineage facets across every pipeline stage
- `ATLAS-CAP-30` (initiative ticket, line 139). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-30. After: An automated, non-hollow gate shall prove the WASI validation component reaches nothing beyond its WIT-declared surface, with denylisted imports blocked at build time
- `ATLAS-CAP-31` (initiative ticket, line 140). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-31. After: One Pixi toolchain shall build every artifact the pipeline needs, with one security context running identically under Podman and OpenShift Restricted SCC
- `ATLAS-CAP-32` (initiative ticket, line 141). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-32. After: An AQL adapter shall query an Artifactory instance's telemetry, resolving virtual repositories to their backing repositories and aggregating download counts by package name and version
- `ATLAS-CAP-33` (initiative ticket, line 142). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-33. After: Adapter results shall join the identity space that Phase C already maintains, so an Artifactory-observed package resolves to the same PyPI or conda-forge identity
- `ATLAS-CAP-34` (initiative ticket, line 143). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-34. After: Atlas shall flag a package pulled from Artifactory with no public PyPI counterpart as internal or private
- `ATLAS-CAP-35` (initiative ticket, line 144). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-35. After: Atlas shall ship the Artifactory work as the Kedro pipeline `artifactory_downloads`, which follows the phase conventions and writes five Parquet datasets under the data root
- `ATLAS-CAP-36` (initiative ticket, line 145). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-36. After: On the Kedro path, a fresh clone shall run the documented Kedro bootstrap on `PYFORGE_ATLAS_DATA_ROOT` without `CF_ATLAS_DB` or legacy `.claude/data/`
- `ATLAS-CAP-37` (initiative ticket, line 146). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-37. After: Atlas shall declare every live source of the inventory verification matrix in `catalog.yml`, fetch it at the dataset layer and materialize it as Parquet
- `ATLAS-CAP-38` (initiative ticket, line 147). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-38. After: Kedro ingest of the PURL Associator, OT board, overlays and identity export shall replace the identity script's parallel HTTP and GraphQL fetches
- `ATLAS-CAP-39` (initiative ticket, line 148). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-39. After: The inventory scripts shall stop owning public-index fetch and identity join, and orchestrate only ranking, JFROG telemetry, dashboard canvases and optional issue creation
- `ATLAS-CAP-40` (initiative ticket, line 149). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-40. After: After bootstrap, the Vizro dashboard shall let operators inspect index health, identity export quality and live-catalog verification coverage through BSL measures over catalog Parquet
- `ATLAS-CAP-41` (initiative ticket, line 150). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-41. After: The static Kedro-Viz export shall republish when catalog or dataset code changes, not only on pipeline Python edits
- `ATLAS-CAP-42` (initiative ticket, line 151). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-42. After: Vizro shall replace the three Cursor Canvas identity views in parallel, with the same ranked data, and the canvases stay until parity is proven
- `ATLAS-CAP-43` (initiative ticket, line 152). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-43. After: Atlas shall materialize every inventory data slice as Kedro Parquet under `PYFORGE_ATLAS_DATA_ROOT`, with one canonical `identity_complete_export.parquet` superseding the merge passes
- `ATLAS-CAP-44` (initiative ticket, line 153). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-44. After: Atlas shall first ship a curated catalog of views that mirror the existing CLIs, each a static query rendered as an HTML fragment
- `ATLAS-CAP-45` (initiative ticket, line 154). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-45. After: Atlas shall layer interactive views (filter, drill, re-sort live) on Bokeh's WebSocket protocol through any chosen ASGI host, with no dependency on Wagtail
- `ATLAS-CAP-46` (initiative ticket, line 155). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-46. After: Atlas shall keep widget types pluggable behind a registry, where a view declares its query and a widget-type name
- `ATLAS-CAP-47` (initiative ticket, line 156). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-47. After: Bokeh and Panel asset URLs shall resolve to locally served or mirrored assets, for static fragments and WebSocket apps alike, so air-gapped deployment works
- `ATLAS-CAP-48` (initiative ticket, line 157). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-48. After: The query plane shall serve its in-process library face and its HTTP and Arrow face behind one pixi-sourced boot script
- `ATLAS-CAP-49` (initiative ticket, line 158). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-49. After: A named downstream plane pipeline shall derive the composed semantic stores that the dashboard pages bind to, leaving the seven closed pipelines sealed
- `ATLAS-CAP-50` (initiative ticket, line 159). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-50. After: Atlas shall complete the Vizro page inventory, porting the remaining 19 of 28 CLI pages BSL-routed once the CIS two-spine specs exist
- `ATLAS-CAP-51` (initiative ticket, line 160). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-51. After: Atlas shall regenerate the packaging inventory on a clean workspace from live indexes and curated feeds materialized as Parquet, with an inspectable ranking
- `ATLAS-CAP-52` (initiative ticket, line 161). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-52. After: Atlas shall give each OT-universe library that lacks an `OT_Issue_URL` one tracking issue, and each ranked row its Mason handoff
- `ATLAS-CAP-53` (initiative ticket, line 162). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-53. After: The dataflow shall ingest GitHub-trending Python repos by HTML scrape with a GitHub Search API fallback, and never fail the pipeline on scrape drift
- `ATLAS-CAP-54` (initiative ticket, line 163). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-54. After: A classifier node shall join each ingested repo against atlas signals and label it per the tier taxonomy, with a reason on every row
- `ATLAS-CAP-55` (initiative ticket, line 164). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-55. After: Atlas shall let an operator or agent query the tiered candidate list read-side, offline-safe and idempotent, as a CLI and an MCP tool
- `ATLAS-CAP-56` (initiative ticket, line 165). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-56. After: Atlas shall generalize its discover, triage, tier and package flow from the trending feed to a fixed candidate source, reusing the classifier
- `ATLAS-CAP-57` (initiative ticket, line 166). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-57. After: Every surviving candidate of tier 1 or 2 shall pass a health screen before Atlas hands it to the packaging factory, never auto-submitted
- `ATLAS-CAP-58` (initiative ticket, line 167). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-58. After: A minimal live Wagtail or La Suite instance shall satisfy the `LaSuiteClient` REST contract, with Bearer-token auth and the four routes the client calls
- `ATLAS-CAP-59` (initiative ticket, line 168). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-59. After: A real httpx-backed `Opener`, constructed outside package code, shall replace the mock at the module's sole network seam
- `ATLAS-CAP-60` (initiative ticket, line 169). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-60. After: The live acceptance shall be the round-trip and idempotency semantics that `test_lasuite.py` already proves against the mock
- `ATLAS-CAP-61` (initiative ticket, line 170). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-61. After: Atlas shall hold, for every repo Warden scans, the history of its declared dependencies across commits, so Warden can see when a vulnerable dependency arrived
- `ATLAS-CAP-62` (initiative ticket, line 171). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-62. After: The Kedro-Viz publish workflow shall upload the staged DAG export as the workflow artifact `kedro-viz-export`, with no step that commits or pushes
- `ATLAS-CAP-63` (initiative ticket, line 172). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-63. After: The `vizro-static-export` task shall build the Dashboard that `dashboard-dryrun` builds and write one static page per board, plus a board index
- `ATLAS-CAP-64` (initiative ticket, line 173). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-64. After: On a fresh data root, `pyforge-atlas-bootstrap` then a plain `pyforge atlas run` shall fill every dataset whose source is public and unauthenticated
- `ATLAS-CAP-65` (initiative ticket, line 174). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-65. After: The GitHub, GitLab, Codeberg and registry fetches shall draw their population from the actionable conda-forge universe, not the OT identity subset
- `ATLAS-CAP-66` (initiative ticket, line 175). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-66. After: Atlas shall refresh the Basilisk package listing unattended and query its advisories for the conda PURL population through driver nodes
- `ATLAS-CAP-67` (initiative ticket, line 176). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-67. After: The OT project board and the staged-recipes PR list shall fetch with `github_token` under `PYFORGE_ATLAS_CREDENTIALED=1`, beside the public identity lists
- `ATLAS-CAP-68` (initiative ticket, line 177). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-68. After: A named Atlas node shall write `query_plane_estate_source`, so the estate cache builds from data rather than a test fixture
- `ATLAS-CAP-69` (initiative ticket, line 178). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-69. After: The dashboard shall read, from the data root that Kedro writes, the dataset behind each board whose content a pipeline produces
- `ATLAS-CAP-70` (initiative ticket, line 179). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-70. After: Atlas shall audit every piece of `kedro-skills` guidance, run pinned against the real project, against its AD-invariants before it lands in `.agents/skills/`
- `ATLAS-CAP-71` (initiative ticket, line 180). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-71. After: Atlas shall commit an explicit adopt-or-defer decision on `vscode-kedro`, with its reason, where the next reader finds it
- `ATLAS-CAP-72` (initiative ticket, line 181). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-72. After: An operator or agent shall provision every atlas component from conda-forge through `pixi.toml`, scaffolded by `nebi`, on the Python 3.14 floor, including air-gapped
- `ATLAS-CAP-73` (initiative ticket, line 182). Before: the whole line, moved byte for byte to `capabilities-pyforge-atlas.md` § ATLAS-CAP-73. After: Atlas's Spec folder shall let a reader who has only that folder name everything that atlas exposes

**Text of the three open Epics' requirement lines before and after (each is the initiative's new clause of the same capability):**

- `ATLAS-CAP-66` (Epic 36's ticket, line 28). Before: the Basilisk population runs After: Atlas shall refresh the Basilisk package listing unattended and query its advisories for the conda PURL population through driver nodes
- `ATLAS-CAP-67` (Epic 36's ticket, line 29). Before: the OT identity sources fill on opt-in After: The OT project board and the staged-recipes PR list shall fetch with `github_token` under `PYFORGE_ATLAS_CREDENTIALED=1`, beside the public identity lists
- `ATLAS-CAP-68` (Epic 36's ticket, line 30). Before: the query-plane estate source has a producer After: A named Atlas node shall write `query_plane_estate_source`, so the estate cache builds from data rather than a test fixture
- `ATLAS-CAP-18` (Epic 41's ticket, line 31). Before: A platform engineer declares one Workspace root — After: The Workspace shall let a platform engineer declare one root from which Environments compose from named Features, with every Package carrying a declared owner
- `ATLAS-CAP-72` (Epic 41's ticket, line 32). Before: every atlas component provisions from conda-forge through pixi on the 3.14 floor, air-gapped After: An operator or agent shall provision every atlas component from conda-forge through `pixi.toml`, scaffolded by `nebi`, on the Python 3.14 floor, including air-gapped
- `ATLAS-CAP-9` (Epic 42's ticket, line 29). Before: agents trigger and read the pipeline natively After: Atlas shall let an authoring or execution agent run a named pipeline and read its dataset without a load-bearing plugin
- `ATLAS-CAP-13` (Epic 42's ticket, line 30). Before: any manifest becomes one comparable inventory, behind one exit code After: Atlas shall give CI one schema-validated artifact and one exit code, so CI never scrapes CLI text
- `ATLAS-CAP-20` (Epic 42's ticket, line 31). Before: A developer runs one command that executes every After: The Workspace shall give a developer one command that executes every check CI executes, with pre-commit mirroring a subset
