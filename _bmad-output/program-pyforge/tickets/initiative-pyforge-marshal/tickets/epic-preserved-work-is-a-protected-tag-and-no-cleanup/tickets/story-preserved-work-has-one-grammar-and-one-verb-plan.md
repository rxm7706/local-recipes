---
title: "87.3: Preserved work has one grammar and one verb"
type: feature
ticket: 3
created: '2026-10-04'
status: done
baseline_revision: '09fc2a68ece8e0a4d6b96d361622204b82c2c313'
review_loop_iteration: 0
followup_review_recommended: false
flag:
  key: pyforge.marshal.preserve_refs
  provider: openfeature-file
  default: {production: off, staging: off, dev: off}
  scope: global
  fallback: "the `marshal preserve` verb is listed disabled and refuses with the usage exit code; nothing calls pyforge.core.preserve_refs, so no preserve tag is written"
  cleanup: 90 days after ON in every environment (Q4)
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-pyforge-marshal-2026-07-25/architecture-pyforge-marshal-2026-07-25.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/preserved-work-refs-2026-10-04.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/preserved-work-refs-2026-10-04-review.md
  - src/shared/packages/pyforge-core/src/pyforge/core/landing_evidence.py
  - src/shared/packages/pyforge-core/src/pyforge/core/flags.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/main.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/mcp/parity.py
  - scripts/deferred_work_intake.py
  - src/platform/config/flags.json
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** Preserved work has nine names and no parser. Five scripts and three marshal modules each hand-roll knowledge of `attempt-preserve/` or `rescue/dangling-`. Nothing writes a preserve with provenance, and nothing lists what is preserved by station, story or producer. AD-81 needs one grammar every producer and reader imports, on the AD-73 `landing_evidence` precedent, and one verb an operator or a skill can call.

**Approach:**
- Add `pyforge.core.preserve_refs`. It is stdlib-only and importable by path from a stdlib-only script (the `sys.path` precedent of `scripts/deferred_work_intake.py:32-35`), and it imports no `pyforge.<station>`.
- **Names.** It renders and parses `refs/tags/preserve/<project-slug>/<N.M>/<producer>-<sha8>` and `refs/tags/preserve/unbound/<producer>-<sha8>`, with no date in either. The producer vocabulary is closed: `bmad-loop`, `intent-gap`, `dispatch`, `build`, `sweep`, `workspace`, `dangling`, `hand`. It also renders and parses the archive twins `refs/tags/archive/heads/<branch>` and `refs/tags/archive/tags/<tag>`, which retirement uses.
- **Snapshot.** For a dirty worktree it commits the working tree, untracked non-ignored files included, the way `BL/verify.py` `snapshot_worktree` does, with no branch, HEAD or index moved.
- **Tag.** It writes an annotated tag with the seven trailers `Preserve-Producer`, `Preserve-Provenance` (`machine|human`), `Preserve-Reason`, `Preserve-Source`, `Preserve-Run`, `Preserve-Journal` and `Preserve-Commit`.
- **Dedup.** The same name on the same object is a no-op, and the same name on a different object is refused. A story whose tree equals an existing preserve's tree is a no-op.
- **List.** It lists preserves with their trailers parsed and a derived state: `open`, or `landed` when the commit is an ancestor of `refs/remotes/origin/main`. Story 87.15 adds `retired`, read from the retirement ledger.
- **Verb.** `marshal preserve tag|list` sits over the module, behind the flag. The marshal MCP face carries it, so `test_cli_tool_parity` stays green.
- This story writes **local** tags only. Pushing, the content gate, the caps and `retire` are Story 87.15. A local tag already satisfies AD-81's predicate (a), so an unpushed one is debt, never a refusal.

Ledger key: `87-3-preserved-work-has-one-grammar-and-one-verb`.
Type / Effort / Deps: feature / M / —.

### Living CAP citations

- `spec-pyforge-marshal` MARSHL-CAP-287 (FR-234, AD-81), co-governed by `spec-pyforge-core`: the operator ruled on 2026-10-04 that the grammar lives in `pyforge.core.preserve_refs`, with no new core CAP. Flag `pyforge.marshal.preserve_refs`, owner marshal (`spec-feature-flag-governance` Q1/Q3).

## Acceptance Criteria

- Given every producer and both shapes When a name is rendered, then parsed Then it round-trips; no rendered name contains a date; any other name under `refs/tags/preserve/` is rejected with a named error; archive names round-trip the same way.
- Given the tree When a pyforge-core meta-test scans `src/` and `scripts/` Then it fails on any module outside `preserve_refs` that matches a `refs/tags/preserve/` name by regex (scoped to that leading segment; today's `attempt-preserve/` matches are not caught).
- Given a stdlib-only interpreter with only `src/shared/packages/pyforge-core/src` on `sys.path` When `pyforge.core.preserve_refs` is imported Then it imports, and a meta-test pins that it imports no third-party or `pyforge.<station>` module.
- Given a dirty worktree with a modified tracked file and an untracked non-ignored file When `marshal preserve tag --story <slug> <N.M> --producer hand --from <worktree>` runs Then one local annotated tag exists whose commit's tree equals the working tree, untracked file included; no branch, HEAD or index moved; all seven trailers are present.
- Given the same object again, or another commit with an identical tree for the same story When it runs Then it is a no-op; the same name on a different object is refused.
- Given preserves for two stories, one of whose commits is an ancestor of `origin/main` When `marshal preserve list --json` runs with `--station`, `--story`, `--producer` or `--state open|landed` Then the filter holds and every trailer is parsed.
- Given the flag off When `marshal --help` and `marshal preserve tag …` run Then the verb is listed as disabled and refuses with the usage exit code and a flag-off message; no tag is written.
- Given the flag on and off When the tests run Then one test file runs both states (the testing kit's `flag_states`); removing the round-trip, the no-branch-move or the dedup rule fails a test (mutation).

## Boundaries & Constraints

**Always:** Stdlib only in the core module. Full refnames. Real git and a bare remote in tests. Journal-before-success where the verb journals (AD-6).

**Never:** Never push, move or delete a tag (pushing is Story 87.15). Never put a date in a name. Never import `pyforge.marshal` from core. Never edit bmad-loop.

</intent-contract>

## Binding

Parent: `spec-pyforge-marshal` MARSHL-CAP-287 (FR-234, AD-81); co-governor `spec-pyforge-core` (memlog decision 2026-10-04).
Dream: `docs/dreams/pyforge-marshal.md` § *Realization log*, the 2026-10-04 (preserved-work refs) entry.
Research: drafts' Story 87.3, split by the review (minor 5); M8 (grammar in core).
Ledger key: `87-3-preserved-work-has-one-grammar-and-one-verb`.
Ledger status at mint: `backlog`.
Deps: —.
Minted 2026-10-04 under the operator's ruling of the same day.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-guild lint-types` — expected: exit 0.

**Manual checks (not a dispatch gate):**
- `pixi run --frozen -e pyforge-core pyforge-core-test` — expected: pass (the grammar, snapshot and meta-tests live in pyforge-core).
- Two-state flag coverage (MARSHL-CAP-4): `src/shared/packages/pyforge-marshal/tests/unit/test_preserve_cli.py` — `@flag_states("pyforge.marshal.preserve_refs")` from `pyforge.testing_kit.flags` parametrizes on then off (`test_preserve_tag_and_list_when_flag_on`, `test_preserve_refuses_when_flag_off`).
- `pixi run --frozen -e pyforge-guild flag-gate-check` — expected: exit 0.

## Spec Change Log

- No change yet.

## Auto Run Result

Status: done

**Summary:** Shipped `pyforge.core.preserve_refs` (stdlib + `PosixProcess` git) and `marshal preserve tag|list` behind `pyforge.marshal.preserve_refs`. Local annotated tags only; push/content gate deferred to Story 87.15.

**Files changed:** `preserve_refs.py` (grammar, snapshot, tag, list); `marshal/cli/preserve.py`, `main.py`, `mcp/tools.py`, `retire.py` (prefix constants); `flags.json`; unit/meta tests; story spec frontmatter.

**Review:** One defer — AD-6 journal-before-success is not wired on `preserve tag` yet (no journal path in this story’s AC); producer stories can attach it. No patches applied.

**Verification:** `pyforge-core-test` 2353 passed; `pyforge-marshal-test` 12052 passed; `pyforge-deps-test` 130 passed; `lint-types` exit 0; `python scripts/spec_surface_reconcile.py` exit 0.

**Follow-up review recommended:** false

## Review Triage Log

### 2026-10-09 — Review pass
- verdicts: 2 findings — high 0, medium 0, low 0, false 0, maybe-false 0, defer 1, reject 1
- findings:
  - `[defer]` `[defer]` AD-6 journal-before-success not implemented on `marshal preserve tag` — verb writes tag without a marshal journal entry; acceptable for 87.3 scope (local tag only); wire when producers journal in later MARSHL-CAP-287 stories — location: `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/preserve.py`
  - `[reject]` `[reject]` Intent alignment: draft research mentioned push to bare origin — rejected; story intent-contract explicitly limits this story to local tags only — diff matches intent-contract

## Criteria from v6 epics.md (Story 87.3)

As the operator whose saved work had nine names and no parser,
I want one stdlib-only module in `pyforge.core` that names, parses, snapshots and tags preserved work, and a `marshal preserve tag|list` verb over it,
So that every producer and reader speaks one grammar and a preserve is one command.

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-287 (FR-234); AD-81, AD-73, AD-4 •
**Flag:** `pyforge.marshal.preserve_refs` (OFF: the verb is listed disabled and refuses; the module has no caller)
**Surface:** `src/shared/packages/pyforge-core/src/pyforge/core/preserve_refs.py` (new) and pyforge-core tests; `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/preserve.py` (new), `cli/main.py`, the marshal MCP face (CLI⇄tool parity); `src/platform/config/flags.json`, `flag-overlays.json`; marshal tests
**Spec:** `planning-artifacts/specs/spec-87-3-preserved-work-has-one-grammar-and-one-verb.md`
**Given** every producer and both name shapes
**When** a name is rendered, then parsed
**Then** it round-trips, no name carries a date, any other name under `refs/tags/preserve/` is rejected, and a meta-test reds a module outside `preserve_refs` that parses a `refs/tags/preserve/` name
**And** `marshal preserve tag` on a dirty worktree writes one local annotated tag whose tree includes untracked files, with all seven trailers and no branch moved; the same object or story tree again is a no-op; `marshal preserve list --json` filters by station, story, producer and derived state; the flag off lists the verb disabled and refuses with the usage code; `test_cli_tool_parity` stays green

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-234` (FR-234). Restored: `MARSHL-REQ-234` from `archive-v6/epics.md` line 9451 (Story 87.3's `**FR/AD:**` line: `FR-234`).
