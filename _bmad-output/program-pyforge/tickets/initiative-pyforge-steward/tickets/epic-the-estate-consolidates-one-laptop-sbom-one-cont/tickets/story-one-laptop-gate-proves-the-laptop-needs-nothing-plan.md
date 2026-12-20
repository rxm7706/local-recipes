---
title: '67.2: One laptop gate proves the laptop needs nothing beyond the SBOM'
type: feature
ticket: 2
created: '2026-09-25'
status: done
baseline_revision: e4667b08a9cfe6d3847edef9091019bb3931330f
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

**Problem:** Nothing proves the laptop needs nothing beyond `pyforge-foundry-full`.

**Approach:** One `sbom-laptop-gate` task run from the SBOM + layer alone: lint-types, every station suite, the platform bring-up smoke, a channel audit; a missing dependency is a named gap.

## Boundaries & Constraints

**Always:**
- Exit codes follow `docs/reference/judgement-vocabulary.md`.
- The gate runs from `-e pyforge-foundry-full` and its layer only.
- Co-governor reconcile before landing: a memlog entry on every Spec `spec-surface-check` names, `git add`, then `python scripts/spec_surface_check.py --write-baseline --spec <project>/<spec>` per named Spec, re-run the check and read its exit code; never a bare stamp.

**Never:**
- Do not merge PRs #1563 / #1564 / #1576; port their payload by hand where this story names it.
- Do not flip any Epic 44 `blocked` key or `pyforge.cutover_root`.
- Do not hand-edit `sprint-status-ledger.yaml` or any `SPEC.md`.
- Do not edit `rxm7706/python-foundry`.
- Never fall back to `-e local-recipes`.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| complete SBOM | gate on `main` | exit 0 | n/a |
| planted missing dependency | fixture removes one imported package | non-zero; the package is named as a gap | fail loud |

</intent-contract>

## Binding

Parent Spec capability: `spec-python-foundry-cutover fnd:CUTOVR-CAP-13`.
Dream: `docs/dreams/pyforge-unifying-strategy.md` § *Where next* → *Consolidation — 2026-09-25*.
Ledger key: `67-2-one-laptop-gate-proves-the-laptop-needs-nothing-beyond-the-sbom`.
Ledger status at mint: `backlog`.
Minted 2026-09-25 from `epics.md` so `marshal factory dispatch` can resolve `spec-67-2-one-laptop-gate-proves-the-laptop-needs-nothing-beyond-the-sbom.md`.

## Epic excerpt

**Type:** feature • **Effort:** M • **Deps:** S-67.1 • **FR/AD:** fnd:CUTOVR-CAP-13 • Dream 2026-09-25 (campaign phase 2)
**Surface:** `pixi.toml` (`[feature.guild-tasks.tasks.sbom-laptop-gate]`), `scripts/sbom_laptop_gate.py` (new), `tests/scripts/test_sbom_laptop_gate.py` (new).
**Given** no check proves the laptop needs nothing beyond `pyforge-foundry-full`
**When** this story lands
**Then** `pixi run -e pyforge-foundry-full sbom-laptop-gate` runs `lint-types`, every station suite, the platform bring-up smoke from the layer environment, and a channel audit (every locked package comes from the declared channels; no PyPI-only entry) and exits 0 on `main`; exit codes follow `docs/reference/judgement-vocabulary.md`
**And** a fixture that removes one dependency a station imports makes the gate exit non-zero and name that dependency as a gap; the gate never falls back to `-e local-recipes`

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` — expected: pass (the station's `verify_commands`).

**Manual checks:**
- `pixi run -e pyforge-foundry-full sbom-laptop-gate` — expected: exit 0 on `main`.

## Auto Run Result

Status: done

Summary: Added `sbom-laptop-gate` — pixi `depends-on` runs lint-types, pyforge-station-tests, platform-ci-test-requirements-check, and platform-policy-suite-check; `scripts/sbom_laptop_gate.py` finishes with pixi.lock channel audit and station import probes. Refuses `-e local-recipes`.

Files changed:
- `pixi.toml` — `[feature.guild-tasks.tasks.sbom-laptop-gate]`
- `scripts/sbom_laptop_gate.py` — gate script (new)
- `tests/scripts/test_sbom_laptop_gate.py` — unit tests including planted-gap fixture (new)
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md` — surface entries
- memlog entries on `spec-pyforge-steward` and `spec-python-foundry-cutover`

Verification:
- `pixi run -e pyforge-ci python -m pytest tests/scripts/test_sbom_laptop_gate.py` — 6 passed, 1 skipped
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` — 2111 passed
- `PIXI_ENVIRONMENT_NAME=pyforge-foundry-full pixi run -e pyforge-foundry-full python scripts/sbom_laptop_gate.py` — exit 0
- `python scripts/spec_surface_reconcile.py` — exit 0 after memlog + surface reconcile

followup_review_recommended: false

## Criteria from v6 epics.md (Story 67.2)

As the operator,
I want a single task that runs, from the SBOM and its layer alone, everything a developer laptop has to do,
So that "the SBOM is complete" is a verdict, and a missing dependency is a named gap rather than a reason to install `local-recipes`.

**Type:** feature • **Effort:** M • **Deps:** S-67.1 • **FR/AD:** fnd:CUTOVR-CAP-13 • Dream 2026-09-25 (campaign phase 2)
**Surface:** `pixi.toml` (`[feature.guild-tasks.tasks.sbom-laptop-gate]`), `scripts/sbom_laptop_gate.py` (new), `tests/scripts/test_sbom_laptop_gate.py` (new).
**Given** no check proves the laptop needs nothing beyond `pyforge-foundry-full`
**When** this story lands
**Then** `pixi run -e pyforge-foundry-full sbom-laptop-gate` runs `lint-types`, every station suite, the platform bring-up smoke from the layer environment, and a channel audit (every locked package comes from the declared channels; no PyPI-only entry) and exits 0 on `main`; exit codes follow `docs/reference/judgement-vocabulary.md`
**And** a fixture that removes one dependency a station imports makes the gate exit non-zero and name that dependency as a gap; the gate never falls back to `-e local-recipes`
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `CUTOVR-CAP-13`. Restored on the evidence of `archive-v6/epics.md` line 4628, the archived Story 67.2's `**FR/AD:**` field: fnd:CAP-13 • Dream 2026-09-25 (campaign phase 2)
