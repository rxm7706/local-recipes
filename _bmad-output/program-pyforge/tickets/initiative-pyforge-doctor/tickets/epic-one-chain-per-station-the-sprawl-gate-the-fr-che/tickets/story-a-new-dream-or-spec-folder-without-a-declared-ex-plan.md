---
title: '25.1: A new Dream or Spec folder without a declared exemption is a finding'
type: feature
ticket: 1
created: '2026-09-16'
status: done
review_loop_iteration: 0
followup_review_recommended: false
context: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** 171 Dreams and 172 Spec folders for eight stations; the 2026-08-08 61-Dream fold regrew in five weeks because nothing refuses a new file. Dream-append-first is asserted, not enforced.

**Approach:** A repo-scope detector lists every Dream file and Spec folder, subtracts a dated baseline snapshot (the ruling SHA e630e43330), and requires `fold-exemption:` from the closed list on every remainder. The list is read from one declared source (guild-roster.json `fold_exemptions`). Baseline writes only remove entries. Registered in detectors-ci.

## Boundaries & Constraints

**Always:**
- Station Dreams, station Specs and story-spec files are structurally excluded — they are the chain.
- A baseline entry is never a finding; an exempt remainder is an info finding (visible, never silent).
- The exemption list comes from guild-roster.json; a hard-coded list in chain.py fails a meta-test.
- Scoped --write-baseline only removes entries (folds), never adds.
- Conformance test: zero FAIL on the live tree at the merge SHA.

**Never:**
- Do not grade pre-existing folders (eventual consistency — folded and unfolded stations both pass).
- Do not mint the exemption vocabulary's shape here (that is the declared source's owner).
- Do not fail on a station fold that archives a Dream or absorbs a Spec.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| new Dream, no exemption | docs/dreams/new.md, no frontmatter key | chain-sprawl-unexempted FAIL naming the eight station Dreams | fail |
| new Spec folder, listed value | specs/spec-x/SPEC.md fold-exemption: cross-station-seam | chain-sprawl-exempt info | none |
| new folder, unlisted value | fold-exemption: because | chain-sprawl-unexempted FAIL | fail |
| baseline entry | any pre-ruling path | no finding | none |
| story spec file | specs/spec-25-1-….md | excluded, no finding | none |

</intent-contract>

## Binding

Parent Spec capability: `spec-one-chain-per-station CHNSTN-CAP-2 (CHNSTN-CAP-1 vocabulary)`.
Standard: `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md`.
Surface: doctor sources/chain.py (gather_chain_sprawl), sources/__init__.py, sources/__main__.py, pixi.toml chain-sprawl-check, scripts/detectors.py, docs/governance/guild-roster.json fold_exemptions, docs/governance/chain-sprawl-baseline.json, doctor unit + conformance tests.
Ledger key: `25-1-a-new-dream-or-spec-folder-without-a-declared-exemption-is-a-finding`.
Minted 2026-09-16 from `epics.md` so `marshal factory dispatch` can resolve `spec-25-1-a-new-dream-or-spec-folder-without-a-declared-exemption-is-a-finding.md`.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** landed on `main` as `065f73c9b5` (2026-09-16, "doctor: promote 25.1+25.2+25.3 to done (landed in #1385)"); also `7e42b536aa` (2026-09-16, "land doctor 25.1+25.2+25.3 (3 stories): one-chain mechanism — sprawl gate, FR<-CAP check, "); also `9e1c4758f5` (2026-09-10, "Merge latest main into Story 25.1 before landing"). Ledger row `25-1-a-new-dream-or-spec-folder-without-a-declared-exemption-is-a-finding: done`.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/sprint-status-ledger.yaml`
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- frontmatter `status` `ready` → `done` (ledger row `25-1-a-new-dream-or-spec-folder-without-a-declared-exemption-is-a-finding: done`).
- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 25.1)

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-one-chain-per-station CHNSTN-CAP-1,
DOCTOR-CAP-2 (`SPEC.md` success: "a Dream or Spec folder minted after the rule date without
`fold-exemption:` is a FAIL"; Constraint *Eventual consistency*: "baselines from a dated snapshot —
only new unexempted folders are findings")
**Surface:** `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py` (new
`gather_chain_sprawl`), `sources/__init__.py` (`Source.CHAIN_SPRAWL` registration, scope `repo`),
`sources/__main__.py` (dispatcher row), `pixi.toml` (`chain-sprawl-check` task),
`scripts/detectors.py` (row in the `detectors-ci` list), `docs/governance/guild-roster.json`
(`fold_exemptions` — the one declared source of the closed list, with a dated `$comment`),
`docs/governance/chain-sprawl-baseline.json` (the dated snapshot: every `docs/dreams/*.md` and every
`specs/spec-*/` folder present at the ruling SHA `e630e43330`, PR #1384's merge), doctor unit +
conformance tests.
**Given** the fleet holds 171 Dreams and 172 Spec folders for eight stations and the 2026-08-08
61-Dream fold regrew in five weeks because nothing refused a new file **When** the detector lists
every `docs/dreams/*.md` (excluding `README.md` and `archive/`) and every
`_bmad-output/projects/*/planning-artifacts/specs/spec-*/` and `docs/governance/spec-*/` folder,
subtracts the baseline, and for each remainder reads `fold-exemption:` from the Dream's or
`SPEC.md`'s frontmatter **Then** a remainder with no `fold-exemption:` or a value outside the
declared list is `check=chain-sprawl-unexempted` FAIL naming the path and the eight station Dreams
it could have been a section of; a remainder carrying a listed value is `check=chain-sprawl-exempt`
info (so the exemption is visible, never silent); a baseline entry is never a finding **and** the
station Dreams `pyforge-<s>.md`, the station Specs `spec-pyforge-<s>/`, and story-spec files
`spec-<E>-<S>-<slug>.md` are structurally excluded (they are the chain, not sprawl) **and** the
exemption list is read from `guild-roster.json` `fold_exemptions` — a value hard-coded in
`chain.py` is a meta-test failure — **and** `python scripts/spec_surface_check.py`-style scoped
`--write-baseline` for this detector only *removes* entries (a fold that archived a Dream or
absorbed a Spec), never adds one: adding is what the exemption is for **and** the task is in
`detectors-ci`, so the merge gate measures it as no-new-findings against `main` from the first PR
after this one **and** the doctor unit suite pins the finding codes and the exclusion set, and a
conformance test runs the detector on the live tree expecting zero FAIL at the merge SHA.
