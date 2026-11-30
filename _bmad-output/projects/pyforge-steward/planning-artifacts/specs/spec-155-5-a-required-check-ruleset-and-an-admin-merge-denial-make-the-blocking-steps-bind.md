---
title: '155.5: a required-check ruleset and an admin-merge denial make the blocking steps bind'
type: 'feature'
created: '2026-11-29'
status: 'draft'
story: 155-5-a-required-check-ruleset-and-an-admin-merge-denial-make-the-blocking-steps-bind
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - 'docs/governance/rulesets/required-checks.json'
  - 'scripts/protected_refs_ruleset_check.py'
  - 'scripts/_protected_refs_ruleset_lib.py'
  - 'tests/scripts/test_protected_refs_ruleset_check.py'
  - 'docs/governance/guild-roster.json'
  - '.claude/hooks/pre-shell.py'
  - 'tests/scripts/test_pre_shell_hook.py'
  - 'tests/scripts/test_session_denial_forms.py'
  - '.cursor/rules/trunk-worktree-pr.mdc'
  - 'AGENTS.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/deferred-work-ledger.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-155-5-a-required-check-ruleset-and-an-admin-merge-denial-make-the-blocking-steps-bind.md'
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

**Problem:** Ruling D1 makes two steps block, but a step blocks a merge only if a ruleset requires its check, and an admin merge bypasses both (gap analysis section 1, D20). The Cursor rule `.cursor/rules/trunk-worktree-pr.mdc:22-23` invites it.

**Approach:** Write `required-checks.json` in the GitHub ruleset shape of `protected-refs.json` (target branch, `refs/heads/main`, a `required_status_checks` rule naming the Detectors job's check and the lint-types check exactly as GitHub reports them, a `bypass_actors` entry for the operator role). Extend the rulesets check (its lib) to validate the document's shape and that each required check names a job of a tracked workflow; it never applies anything. Add the `gh-pr-merge-admin` entry to `session_denials` with a reason naming the sanctioned form (`gh pr merge <n> --merge`, after the checks are green) and its matcher reading every form the hook's normaliser produces (`--admin` anywhere, its abbreviations, the prefixes). Remove the admin wording from the `.mdc`. Mint the operator-act row on the steward ledger. Tests first.

Ledger key: `155-5-a-required-check-ruleset-and-an-admin-merge-denial-make-the-blocking-steps-bind`. Type / Effort / Deps: feature / M / 155.1. Flag: `flag-exempt: detector-or-gate` (a ruleset, a hook denial and its check).

### Living CAP citations

- spec-pyforge-steward CAP-165, amended 2026-11-29 (the required-checks ruleset and the `gh-pr-merge-admin` denial); spec-pyforge-scribe:CAP-27, realized for the per-tool rule; no AD moves.

## Boundaries & Constraints

**Always:**
- The roster entry and the matcher land together; the hook's run-time assertion holds.
- Tests feed the hook its JSON payload on stdin; no refused command is run.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never apply a ruleset with `gh api`; the operator does.
- Never loosen another matcher.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** no ruleset requires the Detectors or lint-types checks on `main`, the hook allows `gh pr merge --admin`, and `.cursor/rules/trunk-worktree-pr.mdc` tells a session to merge "admin if Actions is still red"
**When** `docs/governance/rulesets/required-checks.json` requires the Detectors and lint-types checks on `refs/heads/main` with a bypass for the operator role (kept for marshal finalize's direct promote pushes), `session_denials` gains `gh-pr-merge-admin` with its matcher in `pre-shell.py`, and the `.mdc` loses the admin wording
**Then** the hook's tests deny `gh pr merge 1 --admin` and allow `gh pr merge 1 --merge`, the hook's matchers equal the 21 ids of `session_denials`, and the rulesets check exits 0 on the tracked document and 1 on a fixture with no operator bypass or a check no workflow runs
**And** `AGENTS.md` § Session guardrails names the new denial in its count, and a deferred-work row with `operator act open` holds the operator's application of the ruleset on GitHub until it is applied

- **AC1 — The denial is real.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_pre_shell_hook.py tests/scripts/test_session_denial_forms.py -q
  ```

- **AC2 — The hook still matches the list.** Expected: exit 0.

  ```bash
  printf '%s' '{"hook_event_name":"PreToolUse","tool_name":"Bash","tool_input":{"command":"true"},"cwd":"."}' | python3 .claude/hooks/pre-shell.py
  ```

- **AC3 — The ruleset document validates.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_protected_refs_ruleset_check.py -q
  ```

- **AC4 — The Cursor rule no longer invites an admin merge.** Expected: prints 0.

  ```bash
  grep -c 'admin if Actions' .cursor/rules/trunk-worktree-pr.mdc
  ```

- **AC5 — Nothing tracked names a missing path.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild governance-currency
  ```

- **AC6 — The instruction surface still holds.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q
  ```

- **AC7 — Steward's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-test
  ```

- **AC8 — Steward's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-live-test
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward CAP-165 (amended 2026-11-29); spec-pyforge-scribe:CAP-27 (the Cursor rule, realized); no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-29 entry "the gates bind every machine and every PR, and the Cursor pilot runs under them".
- Rulings: the operator's rulings of 2026-11-29, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (its section 6 names this item and its done-criteria).
- Epic: Epic 155, minted with this story.
- Ledger key: `155-5-a-required-check-ruleset-and-an-admin-merge-denial-make-the-blocking-steps-bind`.
- Landing: branch `harness-parity-gates`, one PR for Phases 1 and 2 (rulings D5 and D25); one writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-29: minted in the planning commit of branch `harness-parity-gates` from the station Dream's entry of that date and the operator's rulings it names. Status `draft` until the operator's planning review (ruling D4, Step 2) approves the chain; nothing is implemented.
