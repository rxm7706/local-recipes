---
title: 'A/B protocol and pin on foundry'
type: chore
ticket: 5
created: '2026-09-13'
status: done
context: []
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** Foundry README still reads as a cutover replay target. A new
builder cannot start from a clean BMAD tree.

**Approach:** Land `ab-sync.md` protocol on B: greenfield README/AGENTS,
`docs/foundry/PIN.md`, short case-list stub. A stays control. No
`_bmad-output` copy.

## Boundaries & Constraints

**Always:**
- One starting contract: Dream + Frame + Spec five-fields.
- Compare behavior (`pass|A-only|B-only|diverge`).

**Never:**
- Never rsync planning trees or `src/shared/packages`.
- Never dispatch 44.4 / 44.5 / 44.6.

</intent-contract>

## Acceptance Criteria

1. python-foundry has `PIN.md` and a case-list stub.
2. README/AGENTS do not say replay/44.4 fold.
3. local-recipes does not receive B's slim chain as a copy.
4. Ledger key exists; this mint does not close the Story as `done`.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** landed on `main` as `52c9dbcd4e` (2026-09-13, "Merge pull request #1342 from rxm7706/steward-54-5-agents-pin"). Ledger row `54-5-a-b-protocol-and-pin-on-foundry: done`.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** `AGENTS.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/sprint-status-ledger.yaml`
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- frontmatter `status` `backlog` → `done` (ledger row `54-5-a-b-protocol-and-pin-on-foundry: done`).
- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 54.5)

As a platform operator,
I want the dual-root protocol, a SHA pin file, and a short case-list stub
on `python-foundry`,
So that a new builder treats B as the clean BMAD tree and A as control,
without copying A's comments.

**Type:** docs • **Effort:** S • **Deps:** — • **FR/AD:** spec-foundry-regenerate-not-fold
STEWRD-CAP-5
**Note:** Implementation is a **python-foundry** PR: rewrite README/AGENTS
as greenfield; add `docs/foundry/PIN.md`; add the case-list stub. This
repo keeps the Spec companion. Do not rsync `_bmad-output`.
**Given** `ab-sync.md` exists on A **When** this story lands **Then** B
has `PIN.md` pointing at this Spec SHA, a case-list stub, and operator
docs that do not say "replay 44.4"
**And** A does not receive a copy of B's slim chain
**Status:** done
