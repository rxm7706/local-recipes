---
title: "169.1: lint is fixed at commit time and the preflight tests what CI tests"
type: feature
ticket: 1
created: '2026-12-20'
status: ready-for-dev
story: 169-1-lint-is-fixed-at-commit-time-and-the-preflight-tests-what-ci
spec: spec-pyforge-steward
difficulty: 'medium'
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface: ["scripts/precommit_ruff_fix.py", ".pre-commit-config.yaml", "scripts/precommit_config_check.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_receipt.py", "src/shared/packages/pyforge-steward/tests/unit/test_precommit_ruff_fix.py", "src/shared/packages/pyforge-steward/tests/unit/test_preflight_ci_parity.py", "src/shared/packages/pyforge-steward/tests/unit/test_preflight_scope.py", "src/shared/packages/pyforge-steward/tests/meta/test_preflight_ci_job_setup.py", "docs/how-to/run-and-read-pr-preflight.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/contract.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/prd-pyforge-steward-2026-07-25/prd-pyforge-steward-2026-07-25.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/tickets.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-local-preflight-catches-what-ci-catches/epic-the-local-preflight-catches-what-ci-catches.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-local-preflight-catches-what-ci-catches/tickets/tickets.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-local-preflight-catches-what-ci-catches/tickets/story-lint-is-fixed-at-commit-time-and-the-preflight-tests-what-ci-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/test-architecture.md", "docs/foundry/capability-id-map.yaml", "docs/foundry/capability-ledger.yaml", "docs/reference/roadmap.md", "scripts/.spec-surface-baseline.json"]
context:
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - scripts/lint_types.py
  - .pre-commit-config.yaml
  - scripts/nic_config_secret_scan.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_ci.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_receipt.py
  - .github/workflows/lint-types.yml
  - .github/workflows/pyforge-station-tests.yml
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/contract.md
warnings: []
---

<intent-contract>

## Intent

**Problem:** PR #2 on the new repository went red in CI on ten jobs after the local checks had passed every file they
ran (the steward Dream entry of 2026-12-20). Four gaps let that happen:

1. Nothing fixes lint before a commit. `.pre-commit-config.yaml` carries one pre-commit hook, the NIC secret scan;
   ruff runs only in `lint-types`, after the commit exists.
2. `pr-preflight` selects the `lint-types` lanes through `lint-types.yml`'s `changes` job, which diffs a path list:
   a diff that touches none of them runs no ruff and no mypy locally (the run of 2026-12-20 under
   `~/.cache/pyforge-preflight-tmp/pyforge-preflight-7v0zvedl/` has no `ruff`, `ruff-format` or `mypy` lane). The
   touched scope defers them unless Python under `src/` changed.
3. CI tests a pull request's merge into `main`; the preflight tests the branch tip and posts its receipt there
   whether or not the head contains `origin/main`.
4. A lane runs without what its CI job installs and sets before it: CI's `herald-live-test` job runs
   `docs-site-install` and then `pyforge-herald-live-test` with `HERALD_DOCS_SITE_REQUIRED=1`, under which a
   built-site test whose install is missing fails; the preflight's lane sets no such variable, so the same test
   skips. Local branches and tags `origin` lacks are visible to history-reading checks locally and not in CI's
   two-commit checkout, and nothing says so.

**Approach:** the four bullets of the Dream entry, each the smallest change that closes its gap.

- (a) `scripts/precommit_ruff_fix.py`, a `language: script` pre-commit hook (`ruff-fix-staged`, `require_serial`).
  It groups the staged `.py`/`.pyi` files by the owner `scripts/lint_types.py` gives them (a `pyforge-*` or
  `django-*` package's `src/` or `tests/`, read from inside the package; a listed `_bmad/scripts/` file with
  `pyforge-marshal`'s config; `src/platform/` from inside it) and leaves every other file alone, as `lint-types`
  does. Per group it runs `ruff check --fix`, `ruff format`, then `ruff check --output-format json`, all with
  `--force-exclude` so an explicit path keeps its config's excludes; it re-stages what changed (`git add`), and on
  lint ruff cannot fix prints `path:line:col: CODE message` and exits 1. ruff comes from the checkout's
  `.pixi/envs/pyforge-guild/bin/ruff`, else the primary checkout's (the parent of `git rev-parse --git-common-dir`,
  so a worktree with no environments of its own works), else `PATH`; the hook never starts pixi.
  `precommit-config-check` holds the hook as a fourth policy hook.
- (b) `pyforge.steward.preflight`: the `lint-types` closure's lanes are never skipped by path (a full run selects
  them whatever the workflow's `changes` job says, a touched run keeps them); a CI pause still applies. `--fix` runs
  the hook's script with `--no-stage` on the branch's changed Python files (the diff against `origin/<base>` plus
  the working tree) and exits 1 naming each file it changed, 0 when nothing changed, 2 when it cannot run.
- (c) `preflight_receipt.after_run`: a full green run on a head that does not contain `origin/<base>`
  (`git merge-base --is-ancestor`) posts no receipt and names `git merge origin/<base>`; a run warns of it at its
  start. The run's exit code stays the preflight's own.
- (d) `preflight.CI_LANE_SETUP`: `pyforge-herald-live-test@pyforge-herald` takes `docs-site-install@site` into the run
  as a dependency and `HERALD_DOCS_SITE_REQUIRED=1` into its environment, as its CI job does; a steward meta-test
  derives the same table from the workflows (an earlier `*-install` step, a step's literal `env:`) and fails when
  they differ. The run warns once, with a count, when local branches or tags are not on `origin`
  (`git for-each-ref` against `git ls-remote origin`), the checked-out branch excepted.

Ledger key: `169-1-lint-is-fixed-at-commit-time-and-the-preflight-tests-what-ci`. Type / Effort / Deps: feature /
medium / none. Flag: exempt, `detector-or-gate` (a hook and a gate; a gated gate is a silent green).

### Living CAP citations

STEWRD-CAP-208 (this Story builds it), with STEWRD-REQ-75 (FR-76); beside STEWRD-CAP-154 (the repo's policy hooks)
and STEWRD-CAP-159 (`pr-preflight` runs the lanes CI selects).

## Boundaries & Constraints

**Always:**
- Write each new test first and run it red against the unchanged code; record the command and its exit code here.
- Read every verdict from its exit code, never through a pipe.
- Keep `python -m pyforge.steward.preflight`'s exit codes (0, 1, 2, 130) and its output lines; the receipt is never
  the run's verdict.

**Never:**
- Never start pixi from the hook, and never lint a file `lint-types` does not lint.
- Never change a CI workflow: the local side follows CI.
- Never run a full `pr-preflight`, a bare `spec_surface_check.py --write-baseline`, or `tickets.py mark ... built|done`.
- Never flip a `blocked` key of the capability ledger.

## Acceptance Criteria

1. Given a staged file with fixable lint or bad formatting in a package, when `git commit` runs the hook (from the
   primary checkout or a worktree), then the commit holds the fixed file and the hook exits 0.
2. Given a staged file with lint ruff cannot fix, when the hook runs, then it prints `path:line:col: CODE message`
   and exits 1, and the commit is refused.
3. Given a file `lint-types` does not lint (`scripts/x.py`), the hook leaves it as staged.
4. Given a diff no lint path touches, a full run selects and a touched run keeps every `lint-types` lane.
5. `pr-preflight --fix` exits 1 naming each file it changed, 0 when nothing changes, 2 when ruff cannot be found.
6. A green full run on a head that does not contain `origin/main` posts no receipt, and says to merge `origin/main`.
7. Herald's live-tree lane runs after `docs-site-install` with `HERALD_DOCS_SITE_REQUIRED=1`; the meta-test holds the
   table to the workflows.
8. A run whose repository holds branches or tags `origin` lacks prints one WARN line naming their count.
9. Steward's two suites, `lint-types`, `spec-surface-check`, `docs-currency-check` and `capability-ledger-check`
   exit 0.

</intent-contract>

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit/test_precommit_ruff_fix.py src/shared/packages/pyforge-steward/tests/unit/test_preflight_ci_parity.py -q` -- expected: exit 0
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-steward pyforge-steward-live-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-guild lint-types` -- expected: exit 0

**Manual checks:**
- `pixi run --frozen -e pyforge-guild spec-surface-check`, `docs-currency-check` and `capability-ledger-check` each
  exit 0.
- A commit of a file with fixable lint from a worktree, through the installed hook, holds the fixed file.
