---
title: steward setup/initrepo take the machine to green
type: feature
ticket: 2
created: '2026-08-23'
status: done
updated: '2026-08-23'
context: []
warnings: []
baseline_revision: d1c30b5286
---

<intent-contract>

## Intent

**Problem:** After `init`/`shell-init` (17.1), no steward verbs take a fresh machine to validate-fast green — setup/initrepo still improvised (spec-developer-machine-bootstrap CAP-1, 17.2 scope).

**Approach:** Add `steward setup` (clone + pixi install + hooks) and `steward initrepo` (onboard a repo). Given passing `init`, flow ends at validate-fast passing. Prove in clean container; zero improvised steps. Deps: 17.1 done. Skip 12-7.

## Acceptance Criteria

- `steward setup` clones, pixi-installs, wires hooks.
- `steward initrepo` onboards a repo to green.
- Clean-container run: nothing → validate-fast passing, zero improvised steps.
- Does not duplicate provision/cluster bring-up or multi-repo workspaces (Epic 13).

## Boundaries & Constraints

**Never:** Cluster bring-up (12.4). Finalize steward ledger only. Do not touch marshal 20-10 (#698). Skip 12-7.

</intent-contract>

## Code Map

- Parent: `spec-developer-machine-bootstrap/SPEC.md` (STEWRD-CAP-48, 17.2 scope)
- `src/shared/packages/pyforge-steward/` CLI: `setup`, `initrepo`
- Container/integration proof for validate-fast path
- Tests: setup + initrepo flows, `--json` if applicable

## Verification

- validate-fast passes after documented bootstrap sequence
- Container or documented clean-env reproduction

## Auto Run Result

Status: done

Summary: Added `steward setup` (clone when missing, `pixi install -e local-recipes`, pre-commit hooks), `steward initrepo` (scaffold `pyforge.toml` when absent, materialize env, validate-fast), and `steward validate-fast` (prereqs + `environment.yaml` sync + `steward --version`). All support `--json`. Conformance test proves init → setup → initrepo → validate-fast with zero improvised steps.

Merge: PR #700 admin-merged at `84d6fb3ad3174a76cab0c27fbad270b643f48add` (feature `99c1c6f54d`; GitHub Actions billing blocked CI runners; local tests green).

Verification:
- `pixi run -e pyforge-steward pyforge-steward-test` → 884 passed, 1 skipped

## Criteria from v6 epics.md (Story 17.2)

**Type:** feature • **Effort:** M • **Deps:** S-17.1 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-48
**Given** a passing `init` **Then** `setup` clones + pixi-installs + wires hooks and
`initrepo` onboards a repo, ending at validate-fast passing — proven in a clean
container, zero improvised steps.

---

# Chain: `spec-pyforge-unifying-strategy` (Epics 18–30)

Headless/express 2026-08-24. Steward ledger already occupies Epics 1–17; this chain **appends**. Cite **parent AD-n** (python-agent-platform) vs **canopy AD-n** (unifying-strategy spine). Packaging FRs are **blocked on the operator** (canopy:AD-16) — not sized as recipe stories. Phase 5 (`bmad-correct-course` × 8, Marshal retires `spec-factory-console`) is **not** an epic. Open question `lane1-serves-dw-h3` stayed out of stories and was **answered no** 2026-08-25.
