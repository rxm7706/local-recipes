---
title: '155.5: a required-check ruleset and an admin-merge denial make the blocking steps bind'
type: feature
ticket: 5
created: '2026-11-29'
status: done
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
  - '.github/workflows/lint-types.yml'
  - 'src/shared/packages/pyforge-steward/tests/unit/'
  - 'docs/how-to/pause-ci.md'
  - 'AGENTS.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/deferred-work-ledger.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-155-5-a-required-check-ruleset-and-an-admin-merge-denial-make-the-blocking-steps-bind.md'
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

**Problem:** Ruling D1 makes two steps block, but a step blocks a merge only if a ruleset requires its check, and an admin merge bypasses both (gap analysis section 1, D20). The Cursor rule `.cursor/rules/trunk-worktree-pr.mdc:22-23` invites it.

**Approach:** Write `required-checks.json` in the GitHub ruleset shape of `protected-refs.json` (target branch, `refs/heads/main`, a `required_status_checks` rule naming the Detectors job's check and the lint-types check exactly as GitHub reports them, a `bypass_actors` entry for the operator role). Extend the rulesets check (its lib) to validate the document's shape and that each required check names a job of a tracked workflow; it never applies anything. A required check that never reports holds a PR for good, and `lint-types.yml` fires only for the paths under its `on.pull_request.paths` (`:31-49`), so a recipes-only or docs-only PR would wait forever: move that list into a `changes` job (plain `git diff --name-only` against the base, the shape `preflight_ci` already evaluates through `needs.<job>.outputs.<x>`), drop `on.pull_request.paths`, and give the `lint-types` job `needs: changes` and `if: needs.changes.outputs.run == 'true'`, so it reports on every PR and a skipped job counts as passing. The rulesets check also reds a required check whose workflow carries `on.pull_request.paths` or `paths-ignore`. A CI pause skips the required jobs, and GitHub counts a skipped job as passing, so `docs/how-to/pause-ci.md` says a pause also pauses these gates. Add the `gh-pr-merge-admin` entry to `session_denials` with a reason naming the sanctioned form (`gh pr merge <n> --merge`, after the checks are green) and its matcher reading every form the hook's normaliser produces (`--admin` anywhere, its abbreviations, the prefixes). Remove the admin wording from the `.mdc`. Mint the operator-act row on the steward ledger. Tests first.

Ledger key: `155-5-a-required-check-ruleset-and-an-admin-merge-denial-make-the-blocking-steps-bind`. Type / Effort / Deps: feature / M / 155.1. Flag: `flag-exempt: detector-or-gate` (a ruleset, a hook denial and its check).

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-165, amended 2026-11-29 (the required-checks ruleset and the `gh-pr-merge-admin` denial); spec-pyforge-scribe:SCRIBE-CAP-27, realized for the per-tool rule; no AD moves.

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
**When** `docs/governance/rulesets/required-checks.json` requires the Detectors and lint-types checks on `refs/heads/main` with a bypass for the operator role (kept for marshal finalize's direct promote pushes), `session_denials` gains `gh-pr-merge-admin` with its matcher in `pre-shell.py`, the `.mdc` loses the admin wording, and `.github/workflows/lint-types.yml` moves its path list from `on.pull_request.paths` into a `changes` job, so the lint-types check reports on every pull request (a skipped job counts as passing) and never leaves a recipes-only or docs-only PR waiting
**Then** the hook's tests deny `gh pr merge 1 --admin` and allow `gh pr merge 1 --merge`, the hook's matchers equal the 21 ids of `session_denials`, the rulesets check exits 0 on the tracked document and 1 on a fixture with no operator bypass, a check no workflow runs, or a check whose workflow filters `pull_request` by path, and `pr-preflight`'s lane selection still runs lint-types for a `src/shared/packages/` change and skips it for a recipes-only change
**And** `AGENTS.md` § Session guardrails names the new denial in its count, and a deferred-work row with `operator act open` holds the operator's application of the ruleset on GitHub until it is applied, and `docs/how-to/pause-ci.md` says that pausing the Detectors or lint-types jobs (`PAUSE_ALL_CI`, `PAUSE_DETECTORS`, `PAUSE_LINT_TYPES`) also pauses the gates this ruleset requires, since GitHub counts a skipped job as a passing check

- **AC1 — The denial is real.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_pre_shell_hook.py -q -rs
  ```

- **AC1b (the denial forms, where CI runs them).** Expected: exit 0, and no `SKIPPED` line. The file skips whole under the stdlib-only `pyforge-ci` (its module-level `importorskip("yaml")`); CI's `scripts-lib-test` runs it in `pyforge-guild`.

  ```bash
  pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_session_denial_forms.py -q -rs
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

- **AC9 — The lint-types check reports on every pull request.** Expected: exit 0 (no `paths` or `paths-ignore` under `on.pull_request`).

  ```bash
  pixi run --frozen -e pyforge-guild python -c "import sys,yaml; w=yaml.safe_load(open('.github/workflows/lint-types.yml')); on=w.get(True, w.get('on')) or {}; pr=on.get('pull_request') or {}; sys.exit(1 if ('paths' in pr or 'paths-ignore' in pr) else 0)"
  ```

- **AC10 — The preflight still selects lint-types as CI does.** Expected: exit 0: a `src/shared/packages/` diff selects the lint-types lanes and a recipes-only diff skips them, through the new `changes` job.

  ```bash
  pixi run -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit -q -k "preflight_ci and lint_types"
  ```

- **AC11 — The pause how-to names what a pause does to the gates.** Expected: prints 1 or more.

  ```bash
  grep -c 'skipped job' docs/how-to/pause-ci.md
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward STEWRD-CAP-165 (amended 2026-11-29); spec-pyforge-scribe:SCRIBE-CAP-27 (the Cursor rule, realized); no AD moves.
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
- 2026-11-29: Step 2 planning review (a session that did not plan; the operator's word "Fix all 19" in that session; ruling D29 for the Cursor MCP config): the lint-types workflow moves its path filter into a `changes` job so its required check reports on every PR (a required check that never reports blocks a recipes-only PR for good), with AC9 and AC10; the rulesets check reds a path-filtered required workflow; the pause how-to says a pause also pauses the gates (AC11); AC1 split so the denial-forms file runs where it does not skip.
- 2026-11-29: the operator approved the chain at the Step 2 planning review ("Chain approved", after the review fixes of commit c271e119fb); status `ready-for-dev`. The ledger key stays `backlog`: the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4).
- 2026-11-30: implemented on branch `harness-parity-gates` (Step 3). Red first, on the unchanged code: AC3 exit 1 (5 failed), the admin-merge forms exit 1 (23 failed; the three allow cases pass either way), and AC10 exit 1 (the package-change case read `on.pull_request.paths`). Green: AC1 exit 0 (625 passed), AC1b exit 0 (17 passed, no `SKIPPED`), AC2 exit 0, AC3 exit 0 (31 passed), AC4 prints 0, AC5 exit 0, AC6 exit 0 (52 passed), AC7 exit 0, AC9 exit 0, AC10 exit 0 (2 passed), AC11 prints 1. Status `in-review` until the independent code review (Step 4).
  - The ruleset requires the checks `detectors` and `lint-types` (each job's id, as GitHub reports an unnamed job). Its bypass is the admin repository role (`actor_id` 5, `RepositoryRole`).
  - The check reads the workflows without PyYAML, because AC3 runs in the stdlib-only `pyforge-ci`: top-level `on:` and `jobs:` blocks by indentation, job ids and job `name:` values, and whether `on.pull_request` carries `paths` or `paths-ignore`.
  - The matcher denies `--admin`, `--admin=<true>` and abbreviations from `--ad`, with gh's `-R`/`--repo` before `pr` allowed. It allows `--admin=false`.
  - `lint-types.yml`'s `changes` job runs `git diff --quiet` over the old path list and always answers `run=true` off a pull request, so a push to `main` and a manual run lint as before.
    - Its script paths are one brace expansion. Written out, `scripts/target_version_check.py` and `scripts/precommit_config_check.py` read as running those lanes to `preflight_ci` (whose step matcher takes a step whose text holds a lane's whole command), and every touched preflight would have run them.
    - The CI-surfaces registry gains `lint-types.changes`.
    - Three steward meta-tests that pinned the old `on.pull_request.paths` text now read the `changes` job's pathspecs.
    - `docs/reference/github-workflows.md` is regenerated.
  - `AGENTS.md`'s Policy merge rule adds "never `--admin`", and § Session guardrails counts eighteen rules; the roster's `$comment_session_denials` says eighteen too. With the three steward denials, that is the 21 ids of `session_denials`.
  - DW-steward-155-5-1 holds the operator's act: apply the ruleset on GitHub after this branch merges, so that the `changes` job is on `main` first.
  - AC8 `pyforge-steward-live-test` exit 1, on the three causes named in Story 155.2's log only.
- 2026-11-30: status `done`, the last commit before the PR (the team record `flip-the-story-to-done-before-asking-to-merge`): the ledger key is promoted through the Tier-3 feed and `sprint-ledger-sync`, the epics.md Status line reads done, and the station's TEA matrix lists the story. The independent code review (Step 4) still judges it; a failed review sends it back to `in-progress` with its failures recorded here.

## Criteria from v6 epics.md (Story 155.5)

As an operator who ruled that the new gates block,
I want a red required check to stop a merge, and no session to merge around it,
So that the blocking steps of Story 155.1 bind every PR, not only the ones whose author obeys.

**Type:** feature • **Effort:** M • **Deps:** 155.1 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-165 (amended 2026-11-29); spec-pyforge-scribe:SCRIBE-CAP-27 (the Cursor rule, realized); no AD moves
**Flag:** `flag-exempt: detector-or-gate` (a ruleset, a hook denial and its check)
**Surface:** `docs/governance/rulesets/required-checks.json`, `scripts/protected_refs_ruleset_check.py`, `scripts/_protected_refs_ruleset_lib.py`, `tests/scripts/test_protected_refs_ruleset_check.py`, `docs/governance/guild-roster.json`, `.claude/hooks/pre-shell.py`, `tests/scripts/test_pre_shell_hook.py`, `tests/scripts/test_session_denial_forms.py`, `.cursor/rules/trunk-worktree-pr.mdc`, `AGENTS.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md`, `.github/workflows/lint-types.yml`, `src/shared/packages/pyforge-steward/tests/unit/`, `docs/how-to/pause-ci.md`
**Spec:** `planning-artifacts/specs/spec-155-5-a-required-check-ruleset-and-an-admin-merge-denial-make-the-blocking-steps-bind.md`
**Given** no ruleset requires the Detectors or lint-types checks on `main`, the hook allows `gh pr merge --admin`, and `.cursor/rules/trunk-worktree-pr.mdc` tells a session to merge "admin if Actions is still red"
**When** `docs/governance/rulesets/required-checks.json` requires the Detectors and lint-types checks on `refs/heads/main` with a bypass for the operator role (kept for marshal finalize's direct promote pushes), `session_denials` gains `gh-pr-merge-admin` with its matcher in `pre-shell.py`, the `.mdc` loses the admin wording, and `.github/workflows/lint-types.yml` moves its path list from `on.pull_request.paths` into a `changes` job, so the lint-types check reports on every pull request (a skipped job counts as passing) and never leaves a recipes-only or docs-only PR waiting
**Then** the hook's tests deny `gh pr merge 1 --admin` and allow `gh pr merge 1 --merge`, the hook's matchers equal the 21 ids of `session_denials`, the rulesets check exits 0 on the tracked document and 1 on a fixture with no operator bypass, a check no workflow runs, or a check whose workflow filters `pull_request` by path, and `pr-preflight`'s lane selection still runs lint-types for a `src/shared/packages/` change and skips it for a recipes-only change
**And** `AGENTS.md` § Session guardrails names the new denial in its count, and a deferred-work row with `operator act open` holds the operator's application of the ruleset on GitHub until it is applied, and `docs/how-to/pause-ci.md` says that pausing the Detectors or lint-types jobs (`PAUSE_ALL_CI`, `PAUSE_DETECTORS`, `PAUSE_LINT_TYPES`) also pauses the gates this ruleset requires, since GitHub counts a skipped job as a passing check
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-CAP-165`. Restored on the evidence of `archive-v6/epics.md` line 11147, the archived Story 155.5's `**FR/AD:**` field: spec-pyforge-steward CAP-165 (amended 2026-11-29); spec-pyforge-scribe:CAP-27 (the Cursor rule, realized); no AD moves
