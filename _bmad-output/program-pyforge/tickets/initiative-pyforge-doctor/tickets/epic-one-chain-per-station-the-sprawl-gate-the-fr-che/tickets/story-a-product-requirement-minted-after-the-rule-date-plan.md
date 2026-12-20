---
title: '25.2: A product requirement minted after the rule date names its source capability'
type: feature
ticket: 2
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

**Problem:** Two requirement namespaces (1,626 FR- vs 3,161 CAP- citations) with no rule joining them; a PRD can grow a requirement no Spec ever contracted.

**Approach:** A detector parses each station PRD, collects FR-n / NFR-n ids, subtracts a per-station baseline of the pre-rule population, and requires a `← CAP-m` citation on the same line or first body line for every new id, resolving CAP-m against the station's Spec (any open Spec folder under the station before its fold). Baseline regenerates only at a station's fold PR.

## Boundaries & Constraints

**Always:**
- Baseline FRs are never findings.
- fr-without-cap FAIL for a new FR with no CAP citation; fr-cap-unresolved FAIL for a citation to a CAP that does not exist.
- Before a station folds, resolution accepts any open Spec folder under that station.
- Registered in detectors-ci; conformance test zero FAIL at the merge SHA.

**Never:**
- Do not backfill citations into pre-rule FRs (that happens in each fold's PRD re-derive).
- Do not accept a CAP citation from another station's Spec.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| new FR, no citation | FR-88 with no ← CAP | fr-without-cap FAIL | fail |
| new FR, valid citation | FR-88 ← DOCTOR-CAP-12 (exists) | no finding | none |
| new FR, dangling citation | FR-88 ← pyforge-marshal:MARSHL-CAP-99 (declared by no open Spec) | fr-cap-unresolved FAIL | fail |
| pre-rule FR | in fr-baseline.json | no finding | none |
| pre-fold station | CAP in a non-station open Spec folder | resolves | none |

</intent-contract>

## Binding

Parent Spec capability: `spec-one-chain-per-station CHNSTN-CAP-5`.
Standard: `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md`.
Surface: doctor sources/prd.py (or board.py) gather_fr_without_cap, sources registration + dispatcher, pixi.toml fr-without-cap-check, scripts/detectors.py, docs/governance/fr-baseline.json, doctor tests.
Ledger key: `25-2-a-product-requirement-minted-after-the-rule-date-names-its-source-capability`.
Minted 2026-09-16 from `epics.md` so `marshal factory dispatch` can resolve `spec-25-2-a-product-requirement-minted-after-the-rule-date-names-its-source-capability.md`.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** landed on `main` as `065f73c9b5` (2026-09-16, "doctor: promote 25.1+25.2+25.3 to done (landed in #1385)"); also `52ebe88a18` (2026-09-10, "feat(atlas): a live Artifactory transport for Story 25.2's attended run (Story 25.4)"). Ledger row `25-2-a-product-requirement-minted-after-the-rule-date-names-its-source-capability: done`.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/sprint-status-ledger.yaml`
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- frontmatter `status` `ready` → `done` (ledger row `25-2-a-product-requirement-minted-after-the-rule-date-names-its-source-capability: done`).
- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 25.2)

**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** spec-one-chain-per-station CHNSTN-CAP-5
(`SPEC.md` success: "every FR minted after the rule date carries its source CAP; `fr-without-cap`
holds it"; CHAIN-STANDARD § 2 "an FR cites its source CAP (`FR-n ← CAP-m`)")
**Surface:** `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py` or a new
`sources/prd.py` (new `gather_fr_without_cap`), `sources/__init__.py`, `sources/__main__.py`,
`pixi.toml` (`fr-without-cap-check`), `scripts/detectors.py` (`detectors-ci` row),
`docs/governance/fr-baseline.json` (every `FR-n` / `NFR-n` id per station PRD at the ruling SHA —
the pre-rule population that is never a finding), doctor tests.
**Given** the fleet carries two requirement namespaces — 1,626 `FR-` citations and 3,161 `CAP-`
citations — with no rule joining them, so a PRD can grow a requirement no Spec ever contracted
**When** the detector parses each station's `prds/prd-pyforge-<s>-*/prd.md`, collects every
`FR-n` / `NFR-n` heading or list id, subtracts the baseline, and for each new id looks for a
`← CAP-m` (or `(CAP-m)`) citation on the same line or its first body line **Then** a new FR with
no CAP citation is `check=fr-without-cap` FAIL naming the PRD, the FR id and the station's Spec
folder; a new FR citing a `CAP-m` that does not exist in that station's `spec-pyforge-<s>/SPEC.md`
(or, before the station's fold, in *any* open Spec folder under that station — eventual
consistency) is `check=fr-cap-unresolved` FAIL; a baseline FR is never a finding **and** the
baseline is regenerated only by a scoped `--write-baseline --project <s>` at a station's fold PR,
when the PRD is re-derived FR ← CAP in full (CHAIN-STANDARD § 7 item 7) **and** the task is in
`detectors-ci` **and** a unit test pins both codes and the "same line or first body line" rule; a
conformance test runs on the live tree expecting zero FAIL at the merge SHA.
