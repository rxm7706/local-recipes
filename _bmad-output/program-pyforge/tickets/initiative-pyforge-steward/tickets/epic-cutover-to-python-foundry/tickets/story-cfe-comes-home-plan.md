---
title: 'CFE comes home'
type: feature
ticket: 6
created: '2026-09-13'
status: blocked
flag:
  key: pyforge.steward.cutover_cfe_home
  provider: openfeature-file
  default: {production: off, staging: off, dev: off}
  scope: global
  fallback: "A stays the root of record; the CFE stays here"
  cleanup: 90 days after ON in every environment (Q4)   # retrofit block (spec-feature-flag-governance CAP-7, operator ruling R6 of 2026-10-26): the key joins the tree when this story builds
difficulty: medium
story: 44.6
spec: python-foundry-cutover
surface: [".claude/skills/conda-forge-expert/**", "src/shared/packages/pyforge-mason/**", "pixi.toml"]
context: []
warnings: []
deferred: []
declared_low_risk: false
---

> **Retired 2026-11-10 — never dispatch.** Operator ruling 2 of 2026-11-10
> (`docs/dreams/pyforge-unifying-strategy.md` § Realization log): the cell is not moved; a foundry
> conda-forge-expert is rebuilt from its own Spec after the flip. The ledger key is `blocked`; an
> operator flip does not revive it. Text kept as history.

<intent-contract>

## Intent

**Problem:** Mason still resolves conda-forge-expert from `local-recipes`.
Retros and recipe wrap must land in the lasting repo.

**Approach:** After 44.5, move the CFE cell to
`skills/domain/conda-forge-expert` in foundry. Mason's resolve chain
(flag → `MASON_CFE_ROOT` → cwd walk) treats that as a repo root. Recipe
build/submit/update become `pixi run --manifest-path factory/pixi.toml`
subprocesses. Invoke `conda-forge-expert` and close with a Rule-2 CFE
retro. Mason 15.1 is already `done`. Range floor for surface checks is
the foundry epoch (`6e0607b`); a zero-commit range is exit 2.

## Boundaries & Constraints

**Always:**
- Rule 1 / Rule 2 of `conda-forge-expert` apply.
- Epoch SHA is the check range floor.

**Never:**
- Never open a conda-forge PR.
- Never leave `MASON_CFE_ROOT` pointing at `local-recipes` for a foundry checkout.
- Never flip `pyforge.cutover_root`.

</intent-contract>

## Acceptance Criteria

1. CFE cell lives under `skills/domain/conda-forge-expert/` in foundry.
2. Mason resolve in a foundry checkout does not use `local-recipes`.
3. `mason-cfe-surface-check` + `cfe-rebuild-guard-check` pass with epoch floor (zero-commit → exit 2).
4. Rule-2 CFE retro lands on the skill CHANGELOG.
5. Ledger key `44-6-cfe-comes-home` is the only 44.x key this Story may mark `done`.

## Criteria from v6 epics.md (Story 44.6)

> **Retired 2026-11-10 — never dispatch.** Operator ruling 2 of 2026-11-10
> (`docs/dreams/pyforge-unifying-strategy.md` § Realization log): the cell is not moved; a foundry
> conda-forge-expert is rebuilt from its own Spec after the flip, and until then it stays on
> `local-recipes`. The ledger key moves from `backlog` to `blocked`; an operator flip does not
> revive it. The text below is kept as history.

As a platform operator,
I want the authoritative conda-forge-expert skill, scripts and tools resolving from `skills/domain/conda-forge-expert` in foundry with Mason reaching the island by manifest path,
So that no `MASON_CFE_ROOT` resolves to `local-recipes` and retros land in the lasting repo.

**Type:** feature • **Effort:** M • **Deps:** S-44.5 • **FR/AD:** fnd:CUTOVR-CAP-3 • fnd:AD-4, fnd:AD-5, fnd:AD-13, fnd:AD-16 • CLAUDE.md Rule 1 / Rule 2 (Mason)
**Given** `pyforge/mason/resolve.py`'s chain (flag → `MASON_CFE_ROOT` → cwd walk) **When** it runs in a foundry checkout **Then** the whole CFE cell (skill, `scripts/`, `tools/conda_forge_server.py`, the 76 `pixi.toml` references) lives under `skills/domain/conda-forge-expert/`, `_CFE_MARKER` and both detectors' path literals are rewritten, `MASON_CFE_ROOT` resolves there as a repo root, recipe build / submit / update are `pixi run --manifest-path factory/pixi.toml` subprocesses, and `mason-cfe-surface-check` + `cfe-rebuild-guard-check` pass **with the foundry epoch as their range floor** (a zero-commit range is exit 2, never clean)
**And** the story invokes `conda-forge-expert` and closes with a Rule-2 CFE retro
**And** — reciprocal note, not a `Deps:` token: **mason Story 15.1 (close the CFE rebuild campaign; delete-on-cutover) must land BEFORE this story moves the CFE cell to `skills/domain/`.** The rebuild Spec's surface and slice map are written against `.claude/skills/conda-forge-expert/**`; moving the cell first leaves that Spec pointing at a path that no longer exists and makes this story intractable (fleet readiness 2026-09-09, mason-E2 / § 2.3 C2)
**Parked 2026-09-13 (regenerate-not-fold):** do **not** dispatch as a cell move. Foundry CFE is rebuilt from Specs; local-recipes is the oracle. Ledger stays `backlog`.
**Status:** blocked (retired 2026-11-10, never dispatched)

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `CUTOVR-CAP-3`. Restored on the evidence of `archive-v6/epics.md` line 2841, the archived Story 44.6's `**FR/AD:**` field: fnd:CAP-3 • fnd:AD-4, fnd:AD-5, fnd:AD-13, fnd:AD-16 • CLAUDE.md Rule 1 / Rule 2 (Mason)
