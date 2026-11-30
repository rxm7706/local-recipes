---
title: '156.6: a tracked Cursor MCP config lists no submission tool'
type: 'feature'
created: '2026-11-29'
status: 'draft'
story: 156-6-a-tracked-cursor-mcp-config-lists-no-submission-tool
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - '.cursor/mcp.json'
  - 'src/shared/packages/pyforge-steward/tests/meta/'
  - 'docs/how-to/configure-your-coding-agent.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-156-6-a-tracked-cursor-mcp-config-lists-no-submission-tool.md'
context:
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md
  - docs/dreams/pyforge-steward.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Ruling D10: tracked MCP configs stay read-only until that harness's MCP deny hook is live-verified; paths are repo-relative (gap analysis section 5, item 5). Phase 2 item 16a is Cursor's file; the others are Phase 3.

**Approach:** Write `.cursor/mcp.json` in Cursor's MCP schema with the server launched by `pixi run --frozen -e local-recipes` from the repository root (the factory environment is the one exception for recipe work, AGENTS.md § Running and verifying), and the tool filter Cursor documents for excluding tools; if Cursor has no per-tool filter, start the server with the submission tools disabled by its own option. Add it with `git add -f`. The meta-test reads the JSON.

Ledger key: `156-6-a-tracked-cursor-mcp-config-lists-no-submission-tool`. Type / Effort / Deps: feature / S / 156.5. Flag: `flag-exempt: detector-or-gate` (a gate; a gated gate is a silent green).

### Living CAP citations

- spec-pyforge-steward CAP-165, amended 2026-11-29 (a tracked MCP config omits the submission tools); spec-pyforge-mason:CAP-25, realized with no text change; no AD moves.

## Boundaries & Constraints

**Always:**
- Repo-relative paths only.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never list `submit_pr`, `prepare_submission_branch` or `migrate_to_v1` before Cursor's MCP denial is live-verified.
- Never copy the operator's `~/.claude.json`.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** `conda_forge_server` is registered only in the operator's `~/.claude.json`, with absolute `.pixi` paths, and nothing is tracked
**When** a tracked `.cursor/mcp.json` (force-added under the ignored `.cursor/`) registers `conda_forge_server` with repo-relative paths and excludes `submit_pr`, `prepare_submission_branch` and `migrate_to_v1`
**Then** a meta-test reds the file when it names a submission tool or an absolute path
**And** the agent-configuration how-to names the file, and steward's suites pass

- **AC1 — The config holds to D10.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta -q -k cursor_mcp
  ```

- **AC2 — The file is tracked.** Expected: exit 0.

  ```bash
  git ls-files --error-unmatch .cursor/mcp.json
  ```

- **AC3 — The how-to is current.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild docs-currency-check
  ```

- **AC4 — Steward's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-test
  ```

- **AC5 — Steward's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-live-test
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward CAP-165 (amended 2026-11-29); spec-pyforge-mason:CAP-25 (the MCP surface, realized); no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-29 entry "the gates bind every machine and every PR, and the Cursor pilot runs under them".
- Rulings: the operator's rulings of 2026-11-29, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (its section 6 names this item and its done-criteria).
- Epic: Epic 156, minted with this story.
- Ledger key: `156-6-a-tracked-cursor-mcp-config-lists-no-submission-tool`.
- Landing: branch `harness-parity-gates`, one PR for Phases 1 and 2 (rulings D5 and D25); one writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-29: minted in the planning commit of branch `harness-parity-gates` from the station Dream's entry of that date and the operator's rulings it names. Status `draft` until the operator's planning review (ruling D4, Step 2) approves the chain; nothing is implemented.
