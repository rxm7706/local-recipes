---
title: 'Named docs join the compile'
type: feature
ticket: 1
created: '2026-09-13'
status: done
---

<intent-contract>

## Intent

Compile `docs/how-to/*.md` (except README) as ordinary `doc` nodes and
`docs/reference/library-llms-full.md` as a `##` heading extract. Never
`docs/**`.

## Boundaries & Constraints

**Always:** named paths only.

**Never:** how-to README; tutorials; explanation; wholesale catalog body.

</intent-contract>

## Spec Change Log

- **2026-09-13:** minted for Story 14.1 / `spec-scribe-named-docs` CAP-1.
- **2026-09-13:** implemented — how-tos as `doc` bodies; catalog as `##` extract.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** landed on `main` as `c91e2d41e9` (2026-09-13, "Merge pull request #1316 from rxm7706/scribe/14-1-named-docs"). Ledger row `14-1-named-docs-join-the-compile: done`.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/archive-v6/epics.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/specs/README.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-named-docs-extras-never-the-docs-tree/tickets/story-named-docs-join-the-compile-plan.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/specs/spec-scribe-graphify-nightly-currency/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/specs/spec-scribe-in-flight-story-specs/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/specs/spec-scribe-knowledge-layers/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/specs/spec-scribe-knowledge-layers/later-caps.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/specs/spec-scribe-named-docs/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/specs/spec-scribe-named-docs/SPEC.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/specs/spec-scribe-planning-pointers/.memlog.md` (+9 more)
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- frontmatter `status` `ready-for-dev` → `done` (ledger row `14-1-named-docs-join-the-compile: done`).
- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 14.1)

**Type:** feature • **Effort:** S • **Deps:** S-8.4 • S-13.1 • **FR/AD:** `spec-scribe-named-docs` CAP-1
**Surface:** `src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py`
**Given** `docs/how-to/<guide>.md` **When** `scribe graph compile` runs **Then** it is one ordinary `kind=doc` node
**And** `docs/reference/library-llms-full.md` is one heading-extract `doc` node
**And** `docs/how-to/README.md`, tutorials, and explanation files are omitted
**And** a unique sentence that exists only in the catalog body is absent from that node
**And** a missing how-to tree or missing catalog is zero extra nodes and no warning

## Covers (v7 ids)

Added 2026-12-18 by scribe Story 45.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `SCRIBE-CAP-19`. Restored on the evidence of `archive-v6/epics.md` line 622, the archived Story's `**FR/AD:**` field: `spec-scribe-named-docs` CAP-1. `docs/foundry/capability-id-map.yaml` lists that capability under `SCRIBE-CAP-19` (`cited_as`).
