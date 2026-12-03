---
title: '159.1: a guard names every active reference to the factory environment, and the hook denies an outward submission whatever environment runs it'
type: 'feature'
created: '2026-12-03'
status: 'done'
story: 159-1-a-guard-names-every-active-reference-to-the-factory-environment-and-the-hook-denies-an-outward-submission-whatever-environment-runs-it
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - '.claude/hooks/pre-shell.py'
  - 'docs/governance/guild-roster.json'
  - 'tests/scripts/test_pre_shell_hook.py'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_no_station_assumes_local_recipes.py'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/machine.py'
  - 'docs/governance/machine-readiness.schema.json'
  - 'docs/governance/machine-readiness.yaml'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_machine_readiness_data.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/test_machine.py'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-159-1-a-guard-names-every-active-reference-to-the-factory-environment-and-the-hook-denies-an-outward-submission-whatever-environment-runs-it.md'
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

**Problem:** The guard of CAP-152 (`test_no_station_assumes_local_recipes.py`) read only the string constants of station `src/`, so a workflow, a tracked MCP config, a script or a governance row could invoke the `local-recipes` environment and nothing failed. The session hook's outward-submission denial (`_cfe_submit_denied`) held only when the environment was `local-recipes`, so moving `submit-pr` and `prepare-pr` to a new environment would have let them run outward unasked. No `steward init` row saw an operator's MCP entry that launches a server from the environment's prefix.

**Approach:** Tests first, shown red. The guard gains a repository-scope half: it reads every tracked code and configuration file (`.py`, `.sh`, `.bash`, `.yml`, `.yaml`, `.toml`, `.json`, `.cfg`, `.ini`), strips comments, and fails, naming file and line, on `-e local-recipes`, `--environment local-recipes`, `environments: local-recipes`, `environment = "local-recipes"` and `.pixi/envs/local-recipes`, argv pairs (`"-e", "local-recipes"`) included. Prose, archives, Tier-2/Tier-3 output, `pixi.lock` and `environment.yaml` are not read. Its named exemption list holds only files that cite the environment on purpose, each with a reason; a second test fails when an exemption no longer names a tracked file that still cites it. The hook's denial keys on the task name (`submit-pr`, `prepare-pr`) in any environment and on the script's basename (`submit_pr.sh`, `submit_pr.py`, `prepare_pr.py`), allowing `--dry-run`. `steward init` gains the probe kind `tool-entries` and the advisory desktop row `tool-entry-in-factory-env`, which reads `~/.claude.json` and names, never prints, each MCP entry whose command sits under `.pixi/envs/local-recipes`.

Ledger key: `159-1-a-guard-names-every-active-reference-to-the-factory-environment-and-the-hook-denies-an-outward-submission-whatever-environment-runs-it`. Type / Effort / Deps: feature / M / —. Flag: `flag-exempt: detector-or-gate`.

### Living CAP citations

- spec-pyforge-steward CAP-187 (the guard, the hook and the readiness row) and CAP-188 (the denial that does not depend on the environment's name); works with CAP-152, CAP-165 and CAP-183; no AD moves.

## Boundaries & Constraints

**Always:**
- Show each new hook case red on `main`'s hook before the change.
- A change to `session_denials` or its `trigger` text lands with its matcher in one commit.
- The readiness row is `advisory`, reads by presence, and never prints an entry's command or arguments.

**Never:**
- Never write the operator's `~/.claude.json`.
- Never read prose, comments or docstrings in the guard.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** the guard reads only station `src/` string constants, the hook denies an outward submission only under `-e local-recipes`, and no readiness row reads an operator's tool entries
**When** the guard reads tracked code and configuration across the tree, the denial keys on the task name and the script's basename, and `steward init` gains `tool-entry-in-factory-env`
**Then** the guard exits 0 on the branch and exits 1, naming file and line, on a planted `-e local-recipes` argv, a planted `.pixi/envs/local-recipes` path and a planted `environments: local-recipes` workflow line, and 0 on the same text in a comment or a docstring; the hook denies `pixi run -e <any environment> submit-pr <recipe>` and `prepare-pr <recipe>`, a bare `pixi run submit-pr`, `--environment=cfe`, `-ecfe` and the script run by path, each with the roster entry's reason, and allows each with `--dry-run` and `pytest` of the scripts' tests; `steward init` marks a planted tool entry under the prefix by name only
**And** the guard's exemption list names only files that cite the environment on purpose (Epic 159 amendment: no window exemption exists); every pytest AC runs `--frozen` and reads skips from its exit and report
</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward CAP-187 and CAP-188; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-12-03 entry "Nothing runs in `local-recipes`, and the estate's environments solve as one", rulings 1, 9 and 17.
- Epic: Epic 159 and its 2026-12-03 amendment (one landing).
- Ledger key: `159-1-a-guard-names-every-active-reference-to-the-factory-environment-and-the-hook-denies-an-outward-submission-whatever-environment-runs-it`.
- Landing: branch `epic-159-decouple-2026-12-03`, one PR for Stories 159.1 to 159.6 (ruling 17); an independent review in a fresh session before merge.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_pre_shell_hook.py -q` -- expected: exit 0.
- `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_no_station_assumes_local_recipes.py src/shared/packages/pyforge-steward/tests/meta/test_machine_readiness_data.py src/shared/packages/pyforge-steward/tests/unit/test_machine.py -q` -- expected: exit 0.

## Spec Change Log

- 2026-12-03: minted from Epic 159 and its amendment of the same date; implemented in commit `09a9bc8b6d`. Nine new hook cases were red on `main`'s hook and green after; the hook file's 728 tests pass. The guard's repository-scope half found 118 active references in 57 files on the branch's base, which Stories 159.2 to 159.4 cleared.
- 2026-12-03, the independent review (a fresh read-only session): four outward-submission forms passed the hook (`pixi run -p linux-64 -e cfe submit-pr`, `--manifest-path`, the `pixi r` alias, a `# --dry-run` comment) and `ruff check`/`cat`/`grep` of the scripts were denied. The denial now reads the command past its runners (`_past_runners`, whose `pixi` row gains `r`, every value-taking `pixi run` option and options before the verb), drops a commented-out tail, and counts a script only where it is executed; 13 new hook cases, 9 red first. The `tool-entries` probe also names an entry that runs `pixi run -e local-recipes` (4 red first), with `machine.py`'s line count unchanged so the skill's anchors hold. The guard reads `environments:` block values (`>-`, lists) and `-elocal-recipes` (red first), and fails an exemption whose file no longer cites the environment.
- 2026-12-03: status done after the independent review's fixes; the full-scope pr-preflight on the committed tree is the merge bar.
