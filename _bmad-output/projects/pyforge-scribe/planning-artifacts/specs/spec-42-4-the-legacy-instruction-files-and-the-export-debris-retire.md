---
title: '42.4: the legacy instruction files and the export debris retire'
type: 'chore'
created: '2026-11-29'
status: 'draft'
story: 42-4-the-legacy-instruction-files-and-the-export-debris-retire
spec: spec-pyforge-scribe
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - '.windsurfrules'
  - '.junie/guidelines.md'
  - '.cursorrules'
  - '.claude/skills/export-skill-result-latest.json'
  - '.claude/skills/'
  - '.cursor/pyforge-fleet-drain/'
  - 'scripts/spec_surface_allowlist.txt'
  - 'scripts/.spec-surface-baseline.json'
  - '_bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-pyforge-scribe/SPEC.md'
  - 'src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py'
  - '_bmad-output/projects/pyforge-mason/planning-artifacts/marshal-policy.toml'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/marshal-policy.toml'
  - '_bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-42-4-the-legacy-instruction-files-and-the-export-debris-retire.md'
context:
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-pyforge-scribe/SPEC.md
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/epics.md
  - docs/dreams/pyforge-scribe.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Contradictory legacy files are tracked (gap analysis section 4): `.windsurfrules` says read `CLAUDE.md` first, `.cursorrules` says read `AGENTS.md` first, `.junie/guidelines.md` points at a missing file. Ruling D12, with its check: the SKF export must not write a managed section into `.cursorrules` (it does not: `_bmad/skf/config.yaml` `ides: [other]`, and the tracked `.cursorrules` carries no `SKF:BEGIN` marker).

**Approach:** Delete the files with `git rm`. Rewrite `.cursorrules` as a pointer of a few lines (name `AGENTS.md`, say nothing else). Remove the allowlist lines for the deleted files, the scribe Spec surface entries that name them (through the memlog, then the render), and the `export-skill-result-*.json` globs in the two `marshal-policy.toml` files; leave dated story specs and memlogs as history. Add `.cursorrules` to the parity module's pointer files and the retirement assertions. Check the marshal mentions of `.cursor/pyforge-fleet-drain/queues.yaml` (`cli/dispatch.py:15`, `core/dispatch_fleet.py:56` and `:638`) are comments only and reword them to say the directory was retired on its date.

Ledger key: `42-4-the-legacy-instruction-files-and-the-export-debris-retire`. Type / Effort / Deps: chore / S / —. Flag: none (`type: chore`, `spec-feature-flag-governance` Q1).

### Living CAP citations

- spec-pyforge-scribe CAP-27, amended 2026-11-29 (the legacy files retire; `.cursorrules` is a pointer); no AD moves.

## Boundaries & Constraints

**Always:**
- Run the SKF export checks after the deletions.
- Keep a dated history reference as it is.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never delete a file a live check or code path reads.
- Never edit `_bmad/skf/config.yaml`'s `ides`.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** `.windsurfrules` calls `CLAUDE.md` the master source of truth, `.junie/guidelines.md` points at a missing file, `.cursorrules` carries more than a pointer, 22 `export-skill-result*` files and `.cursor/pyforge-fleet-drain/` (5 files) are tracked debris
**When** `.windsurfrules` and `.junie/guidelines.md` are deleted, `.cursorrules` is reduced to a pointer to `AGENTS.md`, the 22 export results and `.cursor/pyforge-fleet-drain/` are deleted, and each live reference is removed or reworded
**Then** `git grep` finds no live reference to a deleted file outside history (archive, memlogs, dated story specs), and the parity module reds a tracked `.windsurfrules` or `.junie/guidelines.md` or a `.cursorrules` that is not a pointer
**And** the SKF export checks pass (mason's `test_agents_skf_managed_section_well_formed` and each station's `test_context_files_not_hand_edited`), since `_bmad/skf/config.yaml` keeps `ides: [other]` and no SKF export writes `.cursorrules`

- **AC1 — The parity module holds the retirement.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q
  ```

- **AC2 — The files are gone.** Expected: exit 0.

  ```bash
  test -z "$(git ls-files .windsurfrules .junie .cursor/pyforge-fleet-drain)"
  ```

- **AC3 — The export debris is gone.** Expected: exit 0.

  ```bash
  test -z "$(git ls-files '.claude/skills/export-skill-result*')"
  ```

- **AC4 — The SKF managed section holds.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-mason python -m pytest src/shared/packages/pyforge-mason/tests/meta/test_persona_consults_cfe.py -q -k skf
  ```

- **AC5 — Every named path resolves.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild governance-currency
  ```

- **AC6 — Scribe's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-scribe pyforge-scribe-test
  ```

- **AC7 — Scribe's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-scribe pyforge-scribe-live-test
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-scribe CAP-27 (amended 2026-11-29); no AD moves.
- Dream: `docs/dreams/pyforge-scribe.md`, the 2026-11-29 entry "the rulings and the lessons reach every harness".
- Rulings: the operator's rulings of 2026-11-29, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (its section 6 names this item and its done-criteria).
- Epic: Epic 42, minted with this story.
- Ledger key: `42-4-the-legacy-instruction-files-and-the-export-debris-retire`.
- Landing: branch `harness-parity-gates`, one PR for Phases 1 and 2 (rulings D5 and D25); one writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-29: minted in the planning commit of branch `harness-parity-gates` from the station Dream's entry of that date and the operator's rulings it names. Status `draft` until the operator's planning review (ruling D4, Step 2) approves the chain; nothing is implemented.
