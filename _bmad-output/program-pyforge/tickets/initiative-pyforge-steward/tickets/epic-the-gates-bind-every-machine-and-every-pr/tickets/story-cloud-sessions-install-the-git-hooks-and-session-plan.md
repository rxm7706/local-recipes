---
title: '155.3: cloud sessions install the git hooks and session check reports a missing one'
type: bugfix
ticket: 3
created: '2026-11-29'
status: done
story: 155-3-cloud-sessions-install-the-git-hooks-and-session-check-reports-a-missing-one
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - '.claude/hooks/session-start.sh'
  - '.cursor/environment.json'
  - '.github/workflows/copilot-setup-steps.yml'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/session.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/test_session.py'
  - 'src/shared/packages/pyforge-steward/tests/meta/'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-155-3-cloud-sessions-install-the-git-hooks-and-session-check-reports-a-missing-one.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** `.claude/hooks/session-start.sh`, `.cursor/environment.json` and `.github/workflows/copilot-setup-steps.yml` run `steward session check` only (gap analysis section 5, item 1). `session.py` composes seven findings and none of them is the git hooks, so a cloud session never learns that it has no attribution refusal and no pre-push preflight.

**Approach:** In each bootstrap, run `pixi run --frozen -e pyforge-guild pyforge steward setup --env pyforge-guild` (or `pre-commit install --hook-type pre-commit --hook-type commit-msg --hook-type pre-push` where setup is too heavy for the harness's install step) before the session check, non-fatal where the session check already is. In `session.py`, add a `git-hooks` finding that calls `machine._probe_git_hooks` with the three types, so the probe stays one function (STEWRD-CAP-183: a check another verb makes is composed, never written twice). Tests first.

Ledger key: `155-3-cloud-sessions-install-the-git-hooks-and-session-check-reports-a-missing-one`. Type / Effort / Deps: fix / S / —. Flag: none (`type: fix`, `spec-feature-flag-governance` Q1).

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-154, amended 2026-11-29 (the cloud bootstraps install the set; session check reports it); STEWRD-CAP-5 and STEWRD-CAP-162 (the session check), realized with no text change; no AD moves.

## Boundaries & Constraints

**Always:**
- Reuse `_probe_git_hooks`; never a second probe.
- Keep each bootstrap's existing failure posture.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never write `.git/hooks` by hand.
- Never make a bootstrap fail a session start on the hook step alone.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** the three bootstraps run `steward session check` and never `steward setup` or `pre-commit install`, and `session check` has no git-hook finding, so cloud sessions get no `commit-msg` or `pre-push` hook
**When** each bootstrap installs the set before its session check, and `session.py` gains a `git-hooks` finding that reuses `machine._probe_git_hooks` (`machine.py:794`)
**Then** a `steward session check` on a checkout without the hooks reports the `git-hooks` finding not ok, and one with all three reports it ok
**And** a meta-test reds a bootstrap that names no install step, and steward's suites pass

- **AC1 — The finding exists and reads both states.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit/test_session.py -q -k git_hooks
  ```

- **AC2 — Every bootstrap names an install step.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta -q -k bootstrap_installs_hooks
  ```

- **AC3 — Steward's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-test
  ```

- **AC4 — Steward's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-live-test
  ```

- **AC5 — Lint and types pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild lint-types
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward STEWRD-CAP-154 (amended 2026-11-29); STEWRD-CAP-5 and STEWRD-CAP-162 (the session check, realized); no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-29 entry "the gates bind every machine and every PR, and the Cursor pilot runs under them".
- Rulings: the operator's rulings of 2026-11-29, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (its section 6 names this item and its done-criteria).
- Epic: Epic 155, minted with this story.
- Ledger key: `155-3-cloud-sessions-install-the-git-hooks-and-session-check-reports-a-missing-one`.
- Landing: branch `harness-parity-gates`, one PR for Phases 1 and 2 (rulings D5 and D25); one writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-29: minted in the planning commit of branch `harness-parity-gates` from the station Dream's entry of that date and the operator's rulings it names. Status `draft` until the operator's planning review (ruling D4, Step 2) approves the chain; nothing is implemented.
- 2026-11-29: the operator approved the chain at the Step 2 planning review ("Chain approved", after the review fixes of commit c271e119fb); status `ready-for-dev`. The ledger key stays `backlog`: the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4).
- 2026-11-30: implemented on branch `harness-parity-gates` (Step 3). Red first, on the unchanged code: AC1 exit 1 (4 failed) and AC2 exit 1 (4 failed). Green: AC1 exit 0 (4 passed), AC2 exit 0 (4 passed), AC3 `pyforge-steward-test` exit 0, AC5 `lint-types` exit 0. A real `steward session check` on this checkout prints `ok git-hooks: installed in the shared hooks directory: pre-commit, commit-msg, pre-push`. Status `in-review` until the independent code review (Step 4).
  - Each bootstrap runs `pyforge steward setup --env pyforge-guild` (which installs the hook set; its pixi install is a no-op once the environment is current) before its session check. The step is never fatal: `if !` under `set -e` in `session-start.sh`, and `|| true` in Cursor's `install` line and in the Copilot step.
  - The finding calls `machine._probe_git_hooks` with a `_Run` over `production_deps(root)`, so the probe stays one function, and a test spies on it to prove so.
  - The session check now composes eight findings: the module docstring, the CLI help, the contract's session check row and the bootstrap how-to say so.
  - AC4 `pyforge-steward-live-test` exit 1, on the three causes named in Story 155.2's log only (the two chain findings and the steward skill's moved citations).
- 2026-11-30: status `done`, the last commit before the PR (the team record `flip-the-story-to-done-before-asking-to-merge`): the ledger key is promoted through the Tier-3 feed and `sprint-ledger-sync`, the epics.md Status line reads done, and the station's TEA matrix lists the story. The independent code review (Step 4) still judges it; a failed review sends it back to `in-progress` with its failures recorded here.

## Criteria from v6 epics.md (Story 155.3)

As an agent in a cloud session,
I want the attribution refusal and the pre-push preflight to run where I commit,
So that a fresh clone is held to the same hooks as the primary checkout.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-steward STEWRD-CAP-154 (amended 2026-11-29); STEWRD-CAP-5 and STEWRD-CAP-162 (the session check, realized); no AD moves
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1)
**Surface:** `.claude/hooks/session-start.sh`, `.cursor/environment.json`, `.github/workflows/copilot-setup-steps.yml`, `src/shared/packages/pyforge-steward/src/pyforge/steward/session.py`, `src/shared/packages/pyforge-steward/tests/unit/test_session.py`, `src/shared/packages/pyforge-steward/tests/meta/`
**Spec:** `planning-artifacts/specs/spec-155-3-cloud-sessions-install-the-git-hooks-and-session-check-reports-a-missing-one.md`
**Given** the three bootstraps run `steward session check` and never `steward setup` or `pre-commit install`, and `session check` has no git-hook finding, so cloud sessions get no `commit-msg` or `pre-push` hook
**When** each bootstrap installs the set before its session check, and `session.py` gains a `git-hooks` finding that reuses `machine._probe_git_hooks` (`machine.py:794`)
**Then** a `steward session check` on a checkout without the hooks reports the `git-hooks` finding not ok, and one with all three reports it ok
**And** a meta-test reds a bootstrap that names no install step, and steward's suites pass
**Status:** done
