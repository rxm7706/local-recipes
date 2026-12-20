---
title: '42.4: the legacy instruction files and the export debris retire'
type: chore
ticket: 4
created: '2026-11-29'
status: done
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
  - 'src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py'
  - '.gitignore'
  - '_bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-42-4-the-legacy-instruction-files-and-the-export-debris-retire.md'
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

**Problem:** Contradictory legacy files are tracked (gap analysis section 4): `.windsurfrules` says read `CLAUDE.md` first, `.cursorrules` says read `AGENTS.md` first, `.junie/guidelines.md` points at a missing file. Ruling D12, with its check: the SKF export must not write a managed section into `.cursorrules` (it does not: `_bmad/skf/config.yaml` `ides: [other]`, and the tracked `.cursorrules` carries no `SKF:BEGIN` marker).

**Approach:** Delete the files with `git rm`. Before deleting `export-skill-result-latest.json`, list its readers (`git grep -n export-skill-result-latest -- ':!*.md'` and the SKF scripts under `_bmad/skf/`; on 2026-11-29 no code outside the SKF docs names it). SKF documents it as the stable path its pipelines read after an export (`.claude/skills/skf-export-skill/references/summary.md:142`), and every real export rewrites it with its timestamped twin, so it is a per-machine output: add `.claude/skills/export-skill-result-*.json` to `.gitignore` (herald's surface; its memlog line rides this Story) so the next export cannot re-track one, and stop with the reader named if a reader needs it from a fresh clone. Rewrite `.cursorrules` as a pointer of a few lines (name `AGENTS.md`, say nothing else). Remove the allowlist lines for the deleted files (`scripts/spec_surface_allowlist.txt:75` and `:89`); no Spec's `SPEC.md` lists them in its surface, so no render is needed (a render would need a new approval, ruling D27). Leave as dated history: the `export-skill-result-*.json` globs in the two `marshal-policy.toml` files (the touch allowlists of landed stories, and the export still writes those paths), the marshal mentions of `.cursor/pyforge-fleet-drain/` (`cli/dispatch.py:15`, `core/dispatch_fleet.py:56` and `:638`, `tests/unit/test_dispatch_fleet.py:2039`, `spec-pyforge-marshal` `SPEC.md:729`), dated story specs and memlogs. Add `.cursorrules` to the parity module's pointer files and the retirement assertions.

Ledger key: `42-4-the-legacy-instruction-files-and-the-export-debris-retire`. Type / Effort / Deps: chore / S / —. Flag: none (`type: chore`, `spec-feature-flag-governance` Q1).

### Living CAP citations

- spec-pyforge-scribe SCRIBE-CAP-27, amended 2026-11-29 (the legacy files retire; `.cursorrules` is a pointer); no AD moves.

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
**When** `.windsurfrules` and `.junie/guidelines.md` are deleted, `.cursorrules` is reduced to a pointer to `AGENTS.md`, the 22 export results and `.cursor/pyforge-fleet-drain/` are deleted, `.gitignore` ignores `.claude/skills/export-skill-result-*.json` so an export cannot re-track one, and each live reference is removed or reworded (dated history, the two `marshal-policy.toml` touch allowlists among it, stays)
**Then** `git grep` finds no live reference to a deleted file outside history (archive, memlogs, dated story specs), the parity module reds a tracked `.windsurfrules` or `.junie/guidelines.md` or a `.cursorrules` that is not a pointer, and `git check-ignore -q .claude/skills/export-skill-result-latest.json` exits 0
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

- **AC8 — The export debris cannot come back.** Expected: exit 0.

  ```bash
  git check-ignore -q .claude/skills/export-skill-result-latest.json
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-scribe SCRIBE-CAP-27 (amended 2026-11-29); no AD moves.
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
- 2026-11-29: Step 2 planning review (a session that did not plan; the operator's word "Fix all 19" in that session; ruling D29 for the Cursor MCP config): `export-skill-result-latest.json` is SKF's documented pipeline path and every export rewrites it, so the Story checks its readers and adds a `.gitignore` rule (herald's co-governor line; AC8) instead of only deleting; the `marshal-policy.toml` globs and the marshal comments stay as dated history, so no marshal file is in its surface; no `SPEC.md` names the deleted files, so the render and the scribe `SPEC.md` leave the surface.
- 2026-11-29: the operator approved the chain at the Step 2 planning review ("Chain approved", after the review fixes of commit c271e119fb); status `ready-for-dev`. The ledger key stays `backlog`: the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4).
- 2026-11-30: implemented on branch `harness-parity-gates` (Step 3). Red first: AC1 exit 1 (5 failed: the four retired paths still tracked, and `.cursorrules` not a pointer). Readers checked first: `git grep -n export-skill-result-latest -- ':!*.md'` names only `_bmad/skf/shared/scripts/schemas/skf-export-result-envelope.v1.json`, a schema description of what the export writes, not a reader; no code under `_bmad/skf/` reads the file from a clone.
  - `git rm`: `.windsurfrules`, `.junie/guidelines.md`, `.cursor/pyforge-fleet-drain/` (5 files) and the 22 `.claude/skills/export-skill-result-*.json`. `.gitignore` gains `.claude/skills/export-skill-result-*.json` beside the other `.claude/` runtime outputs (herald's surface; its memlog line rides this Story). `.cursorrules` is three lines naming `AGENTS.md` only. `scripts/spec_surface_allowlist.txt` drops its `.windsurfrules` and `.junie/**` lines. The marshal mentions of `.cursor/pyforge-fleet-drain/` and the `marshal-policy.toml` globs stay as dated history.
  - The parity module adds `.cursorrules` to `POINTER_FILES` and asserts the retirement (`RETIRED_PATHS` untracked; `.cursorrules` at most 8 lines, naming `AGENTS.md` and not `CLAUDE.md`).
  - Green: AC1 exit 0 (59 passed), AC2, AC3 and AC8 exit 0, AC4 exit 0 (5 passed), AC5 `governance-currency` exit 0, AC6 `pyforge-scribe-test` exit 0. Status `in-review` until the independent code review (Step 4).
  - AC7 `pyforge-scribe-live-test` exit 1 on one cause outside this Story: `test_spec_not_behind_memlog` (the scribe, marshal and steward Specs are behind their memlogs until the D27 renders at the effort's end). `docs/how-to/troubleshoot-herald-moments.md` is re-verified (2026-11-30): its source, herald's ledger, gained rows in Story 42.2, and the page only points at that ledger.
- 2026-11-30: status `done`, the last commit before the PR (the team record `flip-the-story-to-done-before-asking-to-merge`): the ledger key is promoted through the Tier-3 feed and `sprint-ledger-sync`, the epics.md Status line reads done, and the station's TEA matrix lists the story. The independent code review (Step 4) still judges it; a failed review sends it back to `in-progress` with its failures recorded here.
- 2026-11-30: the first full `pr-preflight` found two consequences: marshal's `test_spec_names_live_paths` reads `spec-pyforge-marshal:MARSHL-CAP-166`'s dated mention of `.cursor/pyforge-fleet-drain/` (left as history by this Story's Approach), now on its `ALLOW` list with that reason; and the parity test's `git ls-files` at the root is declared in steward's `ROOT_HANDOFF_INPUTS` (input `.cursorrules`, the one tracked file it reads), with `.cursorrules` added to `pyforge-station-tests.yml`'s pull_request and push paths and the `scribe_live` paths.

## Criteria from v6 epics.md (Story 42.4)

As an agent on Windsurf, Junie or Cursor,
I want no tracked file telling me to read a different file first,
So that every harness starts from `AGENTS.md`.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-scribe SCRIBE-CAP-27 (amended 2026-11-29); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `.windsurfrules`, `.junie/guidelines.md`, `.cursorrules`, `.claude/skills/export-skill-result-latest.json`, `.claude/skills/`, `.cursor/pyforge-fleet-drain/`, `scripts/spec_surface_allowlist.txt`, `scripts/.spec-surface-baseline.json`, `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py`, `.gitignore`
**Spec:** `planning-artifacts/specs/spec-42-4-the-legacy-instruction-files-and-the-export-debris-retire.md`
**Given** `.windsurfrules` calls `CLAUDE.md` the master source of truth, `.junie/guidelines.md` points at a missing file, `.cursorrules` carries more than a pointer, 22 `export-skill-result*` files and `.cursor/pyforge-fleet-drain/` (5 files) are tracked debris
**When** `.windsurfrules` and `.junie/guidelines.md` are deleted, `.cursorrules` is reduced to a pointer to `AGENTS.md`, the 22 export results and `.cursor/pyforge-fleet-drain/` are deleted, `.gitignore` ignores `.claude/skills/export-skill-result-*.json` so an export cannot re-track one, and each live reference is removed or reworded (dated history, the two `marshal-policy.toml` touch allowlists among it, stays)
**Then** `git grep` finds no live reference to a deleted file outside history (archive, memlogs, dated story specs), the parity module reds a tracked `.windsurfrules` or `.junie/guidelines.md` or a `.cursorrules` that is not a pointer, and `git check-ignore -q .claude/skills/export-skill-result-latest.json` exits 0
**And** the SKF export checks pass (mason's `test_agents_skf_managed_section_well_formed` and each station's `test_context_files_not_hand_edited`), since `_bmad/skf/config.yaml` keeps `ides: [other]` and no SKF export writes `.cursorrules`
**Status:** done
