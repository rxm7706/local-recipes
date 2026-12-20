---
title: '26.1: The dossier reads the A→B cutover as control-plane fact'
type: chore
ticket: 1
created: '2026-09-25'
status: done
review_loop_iteration: 0
followup_review_recommended: false
context:
  - docs/dreams/pyforge-unifying-strategy.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** The dossier is a forensic inventory of A; the cutover's state lives in the Spec, the capability ledger and B's `PIN.md`.

**Approach:** Rewrite the Estate, Foundation, Synthesis and Verified sections of `docsite/content/dossier.yml` as control-plane fact, porting PR #1576's diff by hand; each Verified claim cites its evidence.

## Boundaries & Constraints

**Always:**
- A is never archived; B is the lasting root rebuilt from Frame + Spec; modes never `move`.
- SBOM claims are labelled A-side.
- Every Verified claim cites `docs/foundry/capability-ledger.yaml`, B's `case-list.md`, or a named CI run — enforced by `tests/unit/test_dossier_structure.py` (new), not by review alone.
- Co-governor reconcile before landing: a memlog entry on every Spec `spec-surface-check` names, `git add`, then `python scripts/spec_surface_check.py --write-baseline --spec <project>/<spec>` per named Spec, re-run the check and read its exit code; never a bare stamp.

**Never:**
- Do not merge PRs #1563 / #1564 / #1576; port their payload by hand where this story names it.
- Do not flip any Epic 44 `blocked` key or `pyforge.cutover_root`.
- Do not hand-edit `sprint-status-ledger.yaml` or any `SPEC.md`.
- Do not edit `rxm7706/python-foundry`.
- Do not state the cutover as flipped or B as a mirror of A.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Verified item without a `source` | planted in dossier.yml | `test_dossier_structure.py` reds naming the item | fail loud |
| Estate text calls local-recipes archived / read-only | dossier.yml | `test_dossier_structure.py` reds | fail loud |
| site render | `pixi run -e site site-check` | green | fail loud |

</intent-contract>

## Binding

Parent Spec capability: `spec-python-foundry-cutover fnd:CUTOVR-CAP-14`.
Dream: `docs/dreams/pyforge-unifying-strategy.md` § *Where next* → *Consolidation — 2026-09-25*.
Ledger key: `26-1-the-dossier-reads-the-a-b-cutover-as-control-plane-fact`.
Ledger status at mint: `backlog`.
Minted 2026-09-25 from `epics.md` so `marshal factory dispatch` can resolve `spec-26-1-the-dossier-reads-the-a-b-cutover-as-control-plane-fact.md`.

## Epic excerpt

**Type:** docs • **Effort:** M • **Deps:** — • **FR/AD:** fnd:CUTOVR-CAP-14 • cross-station: steward index 67.6 flips `done` when this closes; reference payload PR #1576 (branch `docs/pyforge-estate-whitepaper`, 118 insertions in `dossier.yml`)
**Surface:** `docsite/content/dossier.yml` (Estate, Foundation, Synthesis and Verified sections), `docsite/` templates only if a new section needs one, `src/shared/packages/pyforge-herald/tests/unit/test_dossier_structure.py` (new — the structural oracle: every item under the Verified section carries a non-empty `source` naming a `docs/foundry/capability-ledger.yaml` id, a `case-list.md` case id or a CI run URL; no Estate text calls `local-recipes` archived or read-only).
**Given** the dossier (re-verified 2026-09-13) is a forensic inventory of A's stations, and the cutover's state — A/B roles, modes, `pyforge.cutover_root`, the four campaign verbs — lives in the Spec, the capability ledger and B's `PIN.md`
**When** this story lands
**Then** the Estate section states A (`local-recipes`: control plane, oracle, root of record until the flip, never archived) and B (`python-foundry`: lasting root, engines rebuilt from Frame + Spec), the modes with "never `move`", and the four campaign verbs each with a done / not-done line; SBOM claims are labelled A-side; the Verified section cites, per claim, `docs/foundry/capability-ledger.yaml`, B's `case-list.md`, or a named CI run
**And** `pixi run -e site site-check` is green; `test_dossier_structure.py` passes in `pyforge-herald-test` and reds on a planted Verified item without a `source`; no claim reads the cutover as flipped or B as a mirror of A; co-governor reconcile: a memlog entry on every Spec `spec-surface-check` names, then a scoped stamp per Spec, never a bare `--write-baseline`

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-herald pyforge-herald-test` — expected: pass (the station's `verify_commands`).

**Manual checks:**
- `pixi run -e site site-check` — expected: exit 0.
- `test_dossier_structure.py` runs inside `pyforge-herald-test` and reds on a planted Verified item without a `source`.

## Review Triage Log

Implemented 2026-09-26 in an interactive session. PR #1576's `dossier.yml` diff was ported by hand, never merged, and extended in five ways:

- **Estate placement.** It opens the dossier, numbered `A→B`. The stations carry letter marks, not numbers, and synthesis is `09`, so #1576's `01` would have implied a station slot.
- **The four campaign verbs** each get a done / not-done line, from the steward ledger and Epics 44 / 53 / 54 / 60 / 64. #1576 listed the verbs without a state.
- **The Verified section is rebuilt as sourced claim rows.** A `table` block keeps a machine-readable `source` key beside the rendered cells, and the templates are unchanged. The former green callout "What is now checked mechanically" had no source, so it became a row citing the `dashboard.yml` run whose `verify_claims.py` step passed on `main` (run 36277374647). That callout also named a stale path, `site/tools/`, now corrected to `docsite/tools/`.
- **Two claims were checked before they were written.**
  - `verify_claims.py` runs in `dashboard.yml`, not in docsite-check.
  - Epic 44's rows (four done, three backlog, eight blocked) match the tracked ledger.
- **`pyyaml` joins the `pyforge-herald` feature** as a test-only dependency, because the story requires the oracle to run in `pyforge-herald-test` and that env had no YAML parser. The lock adds `pyyaml` and `yaml` to that env only; `environment.yaml` is unchanged.

**Cross-station:** steward's index row `67-6-index-herald-s-dossier-states-the-cutover-s-control-plane-herald-26-1` is `blocked` in steward's ledger. It is left for the operator to flip; AGENTS.md: never flip a ledger `blocked` key without operator confirmation.

## Outcome

Verified 2026-09-26:
- `pixi run -e site site-check`: exit 0 (7 required outputs, 10 infographics, 10 deck families).
- The rendered dossier page contains the Estate section, the verb table and all eight sourced rows. Screenshots of both sections were read.
- `test_dossier_structure.py`: 8 passed. Three of them plant a violation and red: a row with no source, a source that resolves nowhere, and affirmative "archived" / "flipped" / "mirrors" claims.
- `pixi run --frozen -e pyforge-herald pyforge-herald-test`: 1496 passed, 4 skipped.
- ruff and ruff format are clean; `llms-full-check` and `pixi-version-check` exit 0.

## Criteria from v6 epics.md (Story 26.1)

As an operator or Smith running the strangler,
I want the dossier's Estate, Foundation, Synthesis and Verified sections to state where the cutover stands, each claim tied to evidence,
So that I read the cutover's state in one place instead of reconstructing it from ledgers, PIN files and chat.

**Type:** docs • **Effort:** M • **Deps:** — • **FR/AD:** fnd:CUTOVR-CAP-14 • cross-station: steward index 67.6 flips `done` when this closes; reference payload PR #1576 (branch `docs/pyforge-estate-whitepaper`, 118 insertions in `dossier.yml`)
**Surface:** `docsite/content/dossier.yml` (Estate, Foundation, Synthesis and Verified sections), `docsite/` templates only if a new section needs one, `src/shared/packages/pyforge-herald/tests/unit/test_dossier_structure.py` (new — the structural oracle: every item under the Verified section carries a non-empty `source` naming a `docs/foundry/capability-ledger.yaml` id, a `case-list.md` case id or a CI run URL; no Estate text calls `local-recipes` archived or read-only).
**Given** the dossier (re-verified 2026-09-13) is a forensic inventory of A's stations, and the cutover's state — A/B roles, modes, `pyforge.cutover_root`, the four campaign verbs — lives in the Spec, the capability ledger and B's `PIN.md`
**When** this story lands
**Then** the Estate section states A (`local-recipes`: control plane, oracle, root of record until the flip, never archived) and B (`python-foundry`: lasting root, engines rebuilt from Frame + Spec), the modes with "never `move`", and the four campaign verbs each with a done / not-done line; SBOM claims are labelled A-side; the Verified section cites, per claim, `docs/foundry/capability-ledger.yaml`, B's `case-list.md`, or a named CI run
**And** `pixi run -e site site-check` is green; `test_dossier_structure.py` passes in `pyforge-herald-test` and reds on a planted Verified item without a `source`; no claim reads the cutover as flipped or B as a mirror of A; co-governor reconcile: a memlog entry on every Spec `spec-surface-check` names, then a scoped stamp per Spec, never a bare `--write-baseline`
**Status:** done
**Outcome (2026-09-26):** landed as `df7a651aa9` (Merge pyforge-herald/26-1 into main); tracked spec `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-the-dossier-states-the-cutover-s-control-plane/tickets/story-the-dossier-reads-the-ab-cutover-as-control-plan-plan.md` carries the review triage. (Inline status corrected 2026-09-27; it had read `backlog` since the mint.)
