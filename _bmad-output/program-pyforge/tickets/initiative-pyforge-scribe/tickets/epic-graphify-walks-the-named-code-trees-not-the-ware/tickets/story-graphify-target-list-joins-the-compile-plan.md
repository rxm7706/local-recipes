---
title: 'Graphify target list joins the compile'
type: feature
ticket: 1
created: '2026-09-13'
status: done
---

<intent-contract>

## Intent

When graphify ingest has no explicit target, walk
`src/shared/packages`, `src/platform`, and `scripts`. Never default to
`recipes/` or the repo root.

## Boundaries & Constraints

**Always:** named list; extra still off by default.

**Never:** implicit `recipes/` or `.`; warn on missing optional dirs.

</intent-contract>

## Spec Change Log

- **2026-09-13:** minted for Story 15.1 / `spec-scribe-graphify-target-list` CAP-1.
- **2026-09-13:** implemented — `DEFAULT_GRAPHIFY_TARGETS`; extra-off unchanged.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** landed on `main` as `6a49e9f223` (2026-09-13, "Merge pull request #1317 from rxm7706/scribe/15-1-graphify-targets"). Ledger row `15-1-graphify-target-list-joins-the-compile: done`.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** `.claude/skills/pyforge-scribe/0.1.0/pyforge-scribe/SKILL.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/archive-v6/epics.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/specs/README.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-graphify-walks-the-named-code-trees-not-the-ware/tickets/story-graphify-target-list-joins-the-compile-plan.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/specs/spec-scribe-graphify-nightly-currency/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/specs/spec-scribe-graphify-target-list/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/specs/spec-scribe-graphify-target-list/SPEC.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/specs/spec-scribe-in-flight-story-specs/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/specs/spec-scribe-knowledge-layers/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/specs/spec-scribe-knowledge-layers/later-caps.md` (+14 more)
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- frontmatter `status` `ready-for-dev` → `done` (ledger row `15-1-graphify-target-list-joins-the-compile: done`).
- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 15.1)

**Type:** feature • **Effort:** S • **Deps:** S-8.2 • **FR/AD:** `spec-scribe-graphify-target-list` CAP-1
**Surface:** `src/shared/packages/pyforge-scribe/src/pyforge/scribe/extras/graphify.py`
**Given** extra-on compile and no explicit target **When** `ingest_repo` runs **Then** it walks `src/shared/packages`, `src/platform`, and `scripts` when they exist
**And** a present `recipes/` tree is not ingested
**And** missing optional list entries produce no warning
**And** extra-off compile is unchanged
**And** an explicit `--target` stays one path
