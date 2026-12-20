---
title: '42.3: AGENTS.md opens with its non-negotiable rules'
type: chore
ticket: 3
created: '2026-11-29'
status: done
story: 42-3-agents-md-opens-with-its-non-negotiable-rules
spec: spec-pyforge-scribe
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'AGENTS.md'
  - 'src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py'
  - '_bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-42-3-agents-md-opens-with-its-non-negotiable-rules.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/archive-v6/epics.md
  - docs/dreams/pyforge-scribe.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Three first-class harnesses truncate `AGENTS.md` (gap analysis section 4), and each loses the Dream-first workflow and the pre-PR checklist. Ruling D6: reorder now so the non-negotiable rules come first, which fixes the truncation loss now; the cut to about 10 KiB is Phase 3.

**Approach:** The `bmad:context` block (bytes 154 to 20,062) holds Policy, Where things are, Running and verifying and Known pitfalls. Move the Dream-first workflow and the behavioural guidelines up, and Where things are and Known pitfalls down, so the order is Policy, Dream-first, behavioural guidelines, Running and verifying (it opens with the merge bar), then the rest; the block's own content moves through `bmad-project-context` (refresh), never by hand. Byte budget (2026-11-29): the opening and `## local-recipes` about 1.6 KB, Policy 4.2 KB, the Dream-first workflow 4.7 KB, the behavioural guidelines 2.9 KB, so the merge bar lands near byte 13,400. If `bmad-project-context` cannot take the Dream-first workflow and the behavioural guidelines into the block, the fallback is that it moves Where things are and Known pitfalls out of the block (the block keeps the opening, Policy and Running and verifying, about 11.8 KB), with the Dream-first workflow after the block near byte 11,900 and the behavioural guidelines after it; AC2 holds either way. If it can do neither, stop and ask the operator: no hand edit moves text across the markers. Write the parity assertion first and show it fails on the current order.

Ledger key: `42-3-agents-md-opens-with-its-non-negotiable-rules`. Type / Effort / Deps: docs / M / —. Flag: none (`spec-feature-flag-governance` Q1: documentation).

### Living CAP citations

- spec-pyforge-scribe SCRIBE-CAP-27, amended 2026-11-29 (the first 16 KiB rule); no AD moves.

## Boundaries & Constraints

**Always:**
- Move text; never reword or cut it in this Story.
- Keep every heading another file links to, or fix the link in the same commit.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never hand-edit inside the `bmad:context` markers.
- Never duplicate a section to put it first.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** `AGENTS.md` is 61,100 bytes, Devin reads 16 KiB of it, Antigravity 24,000 bytes and Codex 32 KiB, and the Dream-first workflow starts at byte 32,658 and the pre-PR checklist at 40,140
**When** the sections are reordered, with no text cut: Policy, the Dream-first workflow, the behavioural guidelines, the merge bar and the pre-PR checklist essentials first, the reference sections after
**Then** the first 16,384 bytes of `AGENTS.md` hold the `## Policy` heading, the `## Dream-first workflow` heading and the merge-bar sentence, and a parity meta-test asserts it, with a mutation case naming each clause
**And** the `bmad:context` block is restructured only through `bmad-project-context`, the parity module and `governance-currency` pass, and the byte count of `AGENTS.md` moves only by the headings and pointers the move needs

- **AC1 — The parity module holds the new rule.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q
  ```

- **AC2 — The rule is real.** Expected: exit 0.

  ```bash
  python3 -c "t=open('AGENTS.md','rb').read()[:16384].decode('utf-8','ignore'); import sys; sys.exit(0 if all(s in t for s in ('## Policy','## Dream-first workflow','The merge bar is a local')) else 1)"
  ```

- **AC3 — Every named path resolves.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild governance-currency
  ```

- **AC4 — Scribe's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-scribe pyforge-scribe-test
  ```

- **AC5 — Scribe's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-scribe pyforge-scribe-live-test
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-scribe SCRIBE-CAP-27 (amended 2026-11-29); no AD moves.
- Dream: `docs/dreams/pyforge-scribe.md`, the 2026-11-29 entry "the rulings and the lessons reach every harness".
- Rulings: the operator's rulings of 2026-11-29, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (its section 6 names this item and its done-criteria).
- Epic: Epic 42, minted with this story.
- Ledger key: `42-3-agents-md-opens-with-its-non-negotiable-rules`.
- Landing: branch `harness-parity-gates`, one PR for Phases 1 and 2 (rulings D5 and D25); one writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-29: minted in the planning commit of branch `harness-parity-gates` from the station Dream's entry of that date and the operator's rulings it names. Status `draft` until the operator's planning review (ruling D4, Step 2) approves the chain; nothing is implemented.
- 2026-11-29: Step 2 planning review (a session that did not plan; the operator's word "Fix all 19" in that session; ruling D29 for the Cursor MCP config): the byte budget, the fallback order and the stop are written down, since the planned order puts two sections from outside the `bmad:context` block between sections inside it.
- 2026-11-29: the operator approved the chain at the Step 2 planning review ("Chain approved", after the review fixes of commit c271e119fb); status `ready-for-dev`. The ledger key stays `backlog`: the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4).
- 2026-11-30: implemented on branch `harness-parity-gates` (Step 3), on the operator's choice in this session ("Move Dream-first above the block"), asked before any move.
  - **The deviation.** The Approach orders Policy, the Dream-first workflow, the behavioural guidelines, then Running and verifying, through `bmad-project-context` for the block's content. Before the move the merge bar was already at byte 10,232 and `## Policy` at 1,593, both inside the block; only `## Dream-first workflow` (byte 33,414, outside the block) lay past 16 KiB. The section, unchanged, now sits between the file's opening line and `<!-- bmad:context -->`. No text crossed or entered the markers, so the skill was not needed: the block is byte-identical, the file's lines are the same multiset, and its size is unchanged (61,856 bytes). The behavioural guidelines stay after the block, as the 16 KiB rule does not need them first.
  - **Positions after the move:** `## Dream-first workflow` at byte 149, `## Policy` at 6,297, the merge-bar sentence at 14,936, all under 16,384. Every heading keeps its text, so no link changes.
  - **The parity rule.** `test_instruction_surface_parity.py` gains `first_read_gaps()` (the clauses missing from the first 16 KiB), its live assertion, and one mutation case per clause that moves it to the file's end and expects exactly that clause reported. Red first: AC1's new cases exit 1 (3 failed), AC2 exit 1.
  - **Green.** AC1 exit 0 (63 passed), AC2 exit 0, AC3 `governance-currency` exit 0, AC4 `pyforge-scribe-test` exit 0. Status `in-review` until the independent code review (Step 4).
  - AC5 `pyforge-scribe-live-test` exit 1 on one cause outside this Story: `test_spec_not_behind_memlog` (the D27 renders at the effort's end).
- 2026-11-30: status `done`, the last commit before the PR (the team record `flip-the-story-to-done-before-asking-to-merge`): the ledger key is promoted through the Tier-3 feed and `sprint-ledger-sync`, the epics.md Status line reads done, and the station's TEA matrix lists the story. The independent code review (Step 4) still judges it; a failed review sends it back to `in-progress` with its failures recorded here.

## Criteria from v6 epics.md (Story 42.3)

As an agent on a harness that truncates `AGENTS.md`,
I want the rules I must not break to come first,
So that the cut falls in reference material, not in the Dream-first workflow or the merge bar.

**Type:** docs • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-scribe SCRIBE-CAP-27 (amended 2026-11-29); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: documentation)
**Surface:** `AGENTS.md`, `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py`
**Spec:** `planning-artifacts/specs/spec-42-3-agents-md-opens-with-its-non-negotiable-rules.md`
**Given** `AGENTS.md` is 61,100 bytes, Devin reads 16 KiB of it, Antigravity 24,000 bytes and Codex 32 KiB, and the Dream-first workflow starts at byte 32,658 and the pre-PR checklist at 40,140
**When** the sections are reordered, with no text cut: Policy, the Dream-first workflow, the behavioural guidelines, the merge bar and the pre-PR checklist essentials first, the reference sections after
**Then** the first 16,384 bytes of `AGENTS.md` hold the `## Policy` heading, the `## Dream-first workflow` heading and the merge-bar sentence, and a parity meta-test asserts it, with a mutation case naming each clause
**And** the `bmad:context` block is restructured only through `bmad-project-context`, the parity module and `governance-currency` pass, and the byte count of `AGENTS.md` moves only by the headings and pointers the move needs
**Status:** done
