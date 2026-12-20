---
title: 'Fold the packages'
type: feature
ticket: 4
created: '2026-09-13'
status: blocked
flag:
  key: pyforge.steward.cutover_fold_packages
  provider: openfeature-file
  default: {production: off, staging: off, dev: off}
  scope: global
  fallback: "A stays the root of record; nothing folds"
  cleanup: 90 days after ON in every environment (Q4)   # retrofit block (spec-feature-flag-governance CAP-7, operator ruling R6 of 2026-10-26): the key joins the tree when this story builds
difficulty: heavy
story: 44.4
spec: python-foundry-cutover
surface: ["src/shared/packages/**", "src/platform/**", "pixi.toml"]
context: []
warnings: []
deferred: []
declared_low_risk: false
---

> **Retired 2026-11-10 — never dispatch.** Operator ruling 2 of 2026-11-10
> (`docs/dreams/pyforge-unifying-strategy.md` § Realization log): the file-move path retires with
> `steward cutover apply`; a capability reaches foundry by rebuild, never by a fold. The ledger key
> is `blocked`; an operator flip does not revive it. Text kept as history.

<intent-contract>

## Intent

**Problem:** Foundry still has no `src/packages/` workspace. Station envs
and the host cannot boot from the lasting root.

**Approach:** After 44.12, `steward cutover apply --phase 1a` folds
`src/shared/packages/*` to `src/packages/` **in foundry**, rewrites
consumer paths from manifest rows, gives each `django-*` a `pixi.toml`,
removes host `COPY src/shared/packages/...` and `COPY . /app` of package
source. Distribution and import names stay byte-identical. Replayable
until the flag flips. 44.12's regenerate supplies the package-tree rows;
44.1 (full-estate 100% + scored ledger) stays blocked.

## Boundaries & Constraints

**Always:**
- Apply into foundry via `--phase 1a` only; re-runnable.
- No `src/shared/` left in foundry after the fold.
- `ingest-keys-import` successor lands before deleting the ingest import.

**Never:**
- Never fold skills / BMAD / Dreams (44.5).
- Never flip `pyforge.cutover_root`.
- Never copy recipes.

</intent-contract>

## Acceptance Criteria

1. Foundry station envs solve; host boots from `src/packages/` members.
2. No `src/shared/`; Containerfile has none of the ten package COPY lines and no `COPY . /app` of package source.
3. Seven `django-*` packages each have `pixi.toml`.
4. Path sites (`five_tier.py`, `script_map_from_packages_root`, marshal-policy, spec `surface:`, CI `paths:`, pixi.toml) point at `src/packages/`.
5. `parent_depth` rows rewritten with no silent wrong-root fallback.
6. Ledger key `44-4-fold-the-packages` is the only 44.x key this Story may mark `done`.

## Criteria from v6 epics.md (Story 44.4)

> **Retired 2026-11-10 — never dispatch.** Operator ruling 2 of 2026-11-10
> (`docs/dreams/pyforge-unifying-strategy.md` § Realization log): the file-move path retires with
> `steward cutover apply`; a capability reaches foundry by rebuild, never by a fold. The ledger key
> moves from `backlog` to `blocked`; an operator flip does not revive it. The text below is kept
> as history.

As a platform operator,
I want `src/shared/packages/*` under `src/packages/` in foundry with every consumer path rewritten from manifest rows and no source copied into the host image,
So that station envs solve and the host boots in foundry from workspace members.

**Type:** feature • **Effort:** L • **Deps:** S-44.3, S-44.12 • **FR/AD:** fnd:CUTOVR-CAP-2 • fnd:AD-2, fnd:AD-3, fnd:AD-6, fnd:AD-7, fnd:AD-15, fnd:AD-18 • pap:AD-9 ratified • pap:AD-2 breach closed
**Given** the manifest rows for `src/shared/packages/**` **When** the fold lands **Then** every station env solves, the host boots, no `src/shared/` exists, the Containerfile has none of its ten `COPY src/shared/packages/...` lines and no `COPY . /app` of package source, each of the seven `django-*` packages carries a `pixi.toml` (workspace member, as the ten `pyforge-*` already do), and `five_tier.py` / `script_map_from_packages_root` / `marshal-policy.toml` / Spec `surface:` globs / CI `paths:` / the 103 `pixi.toml` path sites all point at `src/packages/`
**And** every `parent_depth` coupling row (the 59 files computing paths by `parents[N]`) is rewritten with no silent wrong-root fallback; `CLAUDE.md` / `AGENTS.md` are refreshed by `skf-export`; the affected specs are re-stamped scoped
**And** the `src/platform/ingest/github_projects/*` import of `pyforge.steward.keys` has its successor landed per `ingest-keys-import` (never deleted without one)
**And** distribution and import names are byte-identical to before the fold (package fold only — nothing from Story 44.5 rides along)
**And** the fold is `steward cutover apply --phase 1a`, re-runnable into foundry after every `--regenerate` or `--append` until the flag flips (`fnd:AD-18`)
**Parked 2026-09-13 (regenerate-not-fold):** do **not** dispatch. File-move story superseded by Epic 54 / `fnd:CUTOVR-CAP-11`. Ledger stays `backlog`. Never `apply --phase 1a` as how packages appear.
**Status:** blocked (retired 2026-11-10, never dispatched)

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `CUTOVR-CAP-2`. Restored on the evidence of `archive-v6/epics.md` line 2800, the archived Story 44.4's `**FR/AD:**` field: fnd:CAP-2 • fnd:AD-2, fnd:AD-3, fnd:AD-6, fnd:AD-7, fnd:AD-15, fnd:AD-18 • pap:AD-9 ratified • pap:AD-2 breach closed
