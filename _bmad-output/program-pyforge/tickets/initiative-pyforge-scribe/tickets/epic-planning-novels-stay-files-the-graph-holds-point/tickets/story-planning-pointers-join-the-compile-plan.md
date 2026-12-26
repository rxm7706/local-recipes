---
title: 'Planning pointers join the compile'
type: feature
ticket: 1
created: '2026-09-13'
status: done
---

<intent-contract>

## Intent

Compile named Brief / PRD / Architecture-spine / `tickets.toml` files as
`kind=doc` **pointer** nodes (title, path, status, FR/AD/heading
extract). Never store the wholesale body.

## Boundaries & Constraints


**Never:** `_node_from_text_file` on this surface; `epics-*.md`;
architecture novels; addenda; research; `specs/`.

</intent-contract>

## Spec Change Log

- **2026-09-13:** minted for Story 13.1 / `spec-scribe-planning-pointers` CAP-1.
- **2026-09-13:** implemented — named-glob pointer surface; body never stored.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no
run record survived in this tracked spec. **Summary:** landed on `main` as `8be360baa4` (2026-09-13, "Merge pull
request #1315 from rxm7706/scribe/13-1-planning-pointers"). Ledger row `13-1-planning-pointers-join-the-compile:
done`. **Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git
only — see the landing commit(s) above. **Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- frontmatter `status` `ready-for-dev` → `done` (ledger row `13-1-planning-pointers-join-the-compile: done`).
- `## Auto Run Result` reconstructed from git (none survived).

## Criteria (Story 13.1)

**Type:** feature • **Effort:** S • **Deps:** S-8.4 • S-10.1 • **FR/AD:** `spec-scribe-planning-pointers` CAP-1
**Surface:** `src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py`
**Given** named `brief.md` / `prd.md` / `ARCHITECTURE-SPINE.md` / `tickets.toml` **When** `scribe graph compile` runs **Then** each is one `kind=doc` pointer
**And** pointer text has title, path, status, and FR/AD or Epic/Story headings
**And** a unique sentence that exists only in the source body is absent from the node
**And** `epics-*.md`, architecture novels, addenda, research, and `specs/` are omitted
**And** a missing tree is zero nodes and no warning
