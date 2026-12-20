---
title: "169.1: lint is fixed at commit time and the preflight tests what CI tests"
type: feature
ticket: 1
created: '2026-12-20'
status: built
story: 169-1-lint-is-fixed-at-commit-time-and-the-preflight-tests-what-ci
spec: spec-pyforge-steward
difficulty: 'medium'
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface: ["scripts/precommit_ruff_fix.py", ".pre-commit-config.yaml", "scripts/precommit_config_check.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_receipt.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_ci.py", "src/shared/packages/pyforge-steward/tests/unit/test_precommit_ruff_fix.py", "src/shared/packages/pyforge-steward/tests/unit/test_preflight_ci_parity.py", "src/shared/packages/pyforge-steward/tests/unit/test_preflight_scope.py", "src/shared/packages/pyforge-steward/tests/unit/test_preflight_receipt.py", "src/shared/packages/pyforge-steward/tests/unit/test_preflight_selection.py", "src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py", ".github/workflows/pyforge-station-tests.yml", "pixi.toml", "docs/how-to/pixi-tasks.md", "src/shared/packages/pyforge-steward/tests/meta/test_preflight_ci_job_setup.py", "docs/how-to/run-and-read-pr-preflight.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/contract.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/prd-pyforge-steward-2026-07-25/prd-pyforge-steward-2026-07-25.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/tickets.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-local-preflight-catches-what-ci-catches/epic-the-local-preflight-catches-what-ci-catches.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-local-preflight-catches-what-ci-catches/tickets/tickets.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-local-preflight-catches-what-ci-catches/tickets/story-lint-is-fixed-at-commit-time-and-the-preflight-tests-what-ci-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/test-architecture.md", "docs/foundry/capability-id-map.yaml", "docs/foundry/capability-ledger.yaml", "docs/reference/roadmap.md", "scripts/.spec-surface-baseline.json"]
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
  `--force-exclude` so an explicit path keeps its config's excludes; it fixes the files in the working tree and stages
  nothing, naming each file it changed and exiting 1 ("files were modified: add them and commit again"), the way
  pre-commit's own fixers do (operator ruling (fe), 2026-12-20: a `git add` from the hook breaks pre-commit's restore
  of its stash of unstaged changes, and the first reading, which re-staged, is replaced); on lint ruff cannot fix it
  prints `path:line:col: CODE message` and exits 1. ruff comes from the checkout's
  `.pixi/envs/pyforge-guild/bin/ruff`, else the primary checkout's (the parent of `git rev-parse --git-common-dir`,
  so a worktree with no environments of its own works), else `PATH`; the hook never starts pixi.
  `precommit-config-check` holds the hook as a fourth policy hook.
- (b) `pyforge.steward.preflight`: the `lint-types` closure's lanes are never skipped by path (a full run selects
  them whatever the workflow's `changes` job says, a touched run keeps them); a CI pause still applies. `--fix` runs
  the hook's script on the branch's changed Python files (the diff against `origin/<base>` plus
  the working tree) and exits 1 naming each file it changed, 0 when nothing changed, 2 when it cannot run.
- (c) `preflight_receipt.after_run`: a full green run on a head that does not contain `origin/<base>`
  (`git merge-base --is-ancestor` against the tip `git ls-remote origin refs/heads/<base>` serves, never the local
  `refs/remotes/origin/<base>`, which is only as new as the last fetch; the local ref stands in only when origin cannot
  be read, and the output says so) posts no receipt and names `git merge origin/<base>`; a run warns of it at its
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
- Never change what a CI job runs: the local side follows CI. (Adding the hook script to steward's live-tree path
  filter, so CI runs the tests that read it, is not such a change.)
- Never run a full `pr-preflight`, a bare `spec_surface_check.py --write-baseline`, or `tickets.py mark ... built|done`.
- Never flip a `blocked` key of the capability ledger.

## Acceptance Criteria

1. Given a staged file with fixable lint or bad formatting in a package, when `git commit` runs the hook (from the
   primary checkout or a worktree), then the hook fixes the file in the working tree, stages nothing, names the file
   and exits 1 ("files were modified: add them and commit again"), and adding the file and committing again commits
   the fixed file (operator ruling (fe), 2026-12-20; it replaces "the commit holds the fixed file and the hook exits 0").
   A modified-but-unstaged file, and the unstaged hunk of a partly staged one, stay unstaged and intact.
2. Given a staged file with lint ruff cannot fix, when the hook runs, then it prints `path:line:col: CODE message`
   and exits 1, and the commit is refused.
3. Given a file `lint-types` does not lint (`scripts/x.py`), the hook leaves it as staged.
4. Given a diff no lint path touches, a full run selects and a touched run keeps every `lint-types` lane.
5. `pr-preflight --fix` exits 1 naming each file it changed, 0 when nothing changes, 2 when ruff cannot be found.
6. A green full run on a head that does not contain the tip `origin` serves for `main` posts no receipt, and says
   to merge `origin/main`; a local `refs/remotes/origin/main` that a fetch has not moved never stands in for it, except
   when origin cannot be read, and then the output says so.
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
- A commit of a file with fixable lint from a worktree, through the installed hook, stops with the file named and fixed in
  the working tree and nothing staged by the hook; after `git add`, the next commit holds the fixed file.

## Result

Built 2026-12-20 on branch `preflight-parity-2026-12-20` (cut from `closeout-2026-12-20` at `db2dc76f0a`, the Dream
entry's commit); not pushed. `done` is marshal's.

**Planning** (`6d4b0e9576`): the decision entry, two self-validate events, `STEWRD-REQ-75 (FR-76)` and `STEWRD-CAP-208`
on the ticket (`initiative-pyforge-steward.md`, after `STEWRD-REQ-74` and after `STEWRD-CAP-207`), the capability's
section in `capabilities-pyforge-steward.md`, FR-76 in the PRD (FR-75 stays the dropped `STEWRD-REQ-74`'s), Epic 169
with this entry (`tickets.py add`), the id-map row (`scripts/bmad_v7_fold.py --append-row STEWRD-CAP-208`, exit 0, one
nine-line row) and the ledger row (`pyforge steward cutover plan --append`, exit 0, `1 added`; set to `B-only` with a
rule-7 note, as STEWRD-CAP-206 and -207 are). The append's YAML round trip exposed STEWRD-CAP-205's unquoted note, whose
text after ` #2568` YAML read as a comment; the note is quoted now, its text whole.

**(a) The commit hook** (`05e638db67`). `scripts/precommit_ruff_fix.py:94` (`owner_of`) takes each owner from
`scripts/lint_types.py` (loaded from beside it); `:129` (`find_ruff`) looks in the checkout's, then the primary
checkout's, `pyforge-guild` environment, then `PATH`; `:176` (`fix`) runs `check --fix`, `format`, then `check
--output-format json`, all `--force-exclude`; as built, `main` staged what changed (`git add`), which the review fix
below removes. `.pre-commit-config.yaml:32` declares
`ruff-fix-staged` (`language: script`, `require_serial`, `files: '\.pyi?$'`); `scripts/precommit_config_check.py:42`
holds it as the fourth policy hook. Test first: `pixi run --frozen -e pyforge-steward python -m pytest
src/shared/packages/pyforge-steward/tests/unit/test_precommit_ruff_fix.py -q` exited 1, `16 failed` (no script, no
hook), then 0, `16 passed`. Live, from this worktree (no environment of its own, so the primary checkout's ruff): a
commit of `import sys\nimport os\nx=1` in a steward module committed `x = 1`, the hook `Passed`; a commit with
`print(undefined_name)` exited 1 at the hook, `..._e2e_ruff_probe.py:2:7: F821 Undefined name`; the probe commit was
then dropped. The hook also formatted its own test file on the commit that added it.

**(b) The lint lanes and `--fix`** (`20c392d3f0`). `preflight.py:972` (`never_skipped_by_path`), applied at `:2100`;
the touched cut keeps them at `:1188` (`LINT_ALWAYS_REASON`, `:147`); a CI pause still removes one (the pause filter
runs after `:2090`). `--fix` (`:2774`, dispatched at `:2792`) is `run_fix` (`:1074`) over `branch_python_files`
(`:1054`), which runs the hook's script (`RUFF_FIX_SCRIPT`, `:173`; the script stages nothing, so the `--no-stage` flag is gone). Dogfooded on this branch:
`pixi run --frozen -e pyforge-guild python -m pyforge.steward.preflight --fix` exited 1 naming the four files it
reformatted, staged nothing; `lint-types` then exited 0.

**(c) The receipt** (`20c392d3f0`). `preflight_ci.py:202` (`head_contains_base`, which returns a `Containment`: `git ls-remote origin refs/heads/<base>`,
then `git merge-base --is-ancestor`; the local ref only when origin cannot be read, with `Containment.note` saying so);
`preflight_receipt.py:375` posts nothing and names `git merge origin/<base>` for a head without the base's tip (or a
base that cannot be told); `preflight.py:1025` (`_print_parity_warnings`, called at `:2180`) warns at the start of a
full run. The receipt tests' fixture (`test_preflight_receipt.py`, `_git_repo`) now sets each base's remote-tracking
ref to its seed commit, since the rule makes a receipt without one untrue.

**(d) What a CI job installs and sets** (`20c392d3f0`). `preflight.py:164` (`CI_LANE_SETUP`): herald's live-tree lane
needs `docs-site-install@site` and gets `HERALD_DOCS_SITE_REQUIRED=1`; `with_ci_lane_setup` (`:991`, applied at `:2158`)
adds the install as a dependency, and the lane's environment takes the variable at `:1970`.
`tests/meta/test_preflight_ci_job_setup.py` derives the table from the workflows: with the table emptied it exited 1,
`2 failed, 1 passed`; restored, 0, `3 passed`. The refs warning is `preflight_ci.py:236` (`local_only_refs`), printed
once with a count by `_print_parity_warnings` (`preflight.py:1025`).

Test first for (b) to (d): `pixi run --frozen -e pyforge-steward python -m pytest
src/shared/packages/pyforge-steward/tests/unit/test_preflight_ci_parity.py -q` exited 1, `18 failed`, against the
unchanged modules, then 0, `18 passed`. Restated for the ruling: nine touched-scope cases of `test_preflight_scope.py`
(the lint lanes now lead every cut) and `test_preflight_selection.py`'s 71.15 run (CI's selection plus the lint lanes).
What the live gates asked for: `test_station_tests_trigger_map.py` wanted the hook test's root hand-off declared and
`scripts/precommit_ruff_fix.py` on steward's live-tree path filter (`.github/workflows/pyforge-station-tests.yml:633`);
`test_oracle_map.py` the STEWRD-CAP-208 row; `tea_playwright_check` the test architecture regenerated;
`docs-currency-check` the eleven pages whose sources moved re-verified (`4b4a186e06`).

**Review fix, 2026-12-20** (the independent review of this Story; operator ruling (fe), recorded at the end of
`docs/dreams/pyforge-steward.md`). *The hook stages nothing.* Reproduced first under real pre-commit 4.7.0 and real ruff
0.17.6 in a scratch repo: a partly staged file whose unstaged hunk sat beside the fixed line failed the commit with
`Stashed changes conflicted with hook auto-fixes` then `CalledProcessError: git apply` (exit 1), and the unstaged edit
survived only in `~/.cache/pre-commit/patch*`. Tests first: `test_precommit_ruff_fix.py` `8 failed` (exit 1) against the
unchanged hook, then `20 passed` (exit 0). `scripts/precommit_ruff_fix.py` now fixes in the working tree, stages
nothing, prints `fixed <path>` for each file it changed and `files were modified: N file(s) fixed in the working
tree, none staged; review them, add them and commit again`, and exits 1 (also on lint ruff cannot fix, naming
`path:line:col`); 0 only when nothing changed. `--no-stage` is gone (`pr-preflight --fix` runs the same script). The same scratch repro, rerun with the new hook
(real ruff, real pre-commit): the commit is refused cleanly (exit 1, no traceback) and both unstaged edits are still in the
working tree. The new cases: a second modified-but-unstaged file stays unstaged (the index tree is identical before and after); every changed
file is named; and, driving the real `pre-commit` (skipped where it is not installed: `pyforge-guild` carries it,
`pyforge-steward` does not), a commit with the unstaged hunk far from the fix stops with both the fix and the edit in the
working tree and commits the fix after `git add`, one with the hunk beside the fix stops with the unstaged edit intact,
and `pre-commit run --files` never stages. *The containment check reads origin.* `preflight_ci.head_contains_base`
compares `HEAD` with `git ls-remote origin refs/heads/<base>` and no longer trusts a local `refs/remotes/origin/<base>`
that a fetch has not moved (the reviewed form let a head missing main's newest commits earn a receipt); the local ref is
the fallback only when origin cannot be read, and the output then says "origin could not be read ... may be stale".
Tests first: `test_preflight_ci_parity.py -k "without_origin_main or contains_base or origin_cannot"`, `4 failed`, exit 1
(the stale-local-ref receipt case went on to the prove-rows read instead of refusing; the other three need
`Containment`), then `test_preflight_ci_parity.py` with `test_preflight_receipt.py`, `64 passed`, exit 0.
The reason a lint lane is never skipped by path now says what is true: the workflow reports on every pull request, its
`changes` job can still skip the job, and the local run is stricter by design (reviewer nit 6).

**Exit codes on the final tree** (from the worktree root, `--frozen`):

| Command | Exit |
| --- | --- |
| `-e pyforge-steward pyforge-steward-test` | 0 (3077 passed, 3 skipped; 33 passed) |
| `-e pyforge-steward pyforge-steward-live-test` | 1: one failure, not this Story's (below); 2588 passed. Its second segment run alone: 0 (75 passed) |
| `-e pyforge-guild lint-types` | 0 |
| `-e pyforge-guild spec-surface-check` | 2: one finding, not this Story's (below), after the scoped stamp `aef4039d7e` |
| `-e pyforge-guild docs-currency-check` | 0 |
| `-e pyforge-guild capability-ledger-check` | 0 (988 rows) |
| `-e pyforge-guild python -m pyforge.doctor.sources ticket-trace --fail-unevaluable` | 0 |
| `-e pyforge-guild python -m pyforge.doctor.sources spec-lint --fail-unevaluable` | 0 |
| `-e pyforge-guild` `flag-gate-check`, `story-status-check`, `chain-completeness-check`, `memlog-fidelity-check`, `governance-currency`, `chain-currency-sweep-check`, `deferred-work-check` | 0 each |
| `-e pyforge-scribe python -m pytest .../tests/meta/test_spec_not_behind_memlog.py -q` | 0 (35 passed) |
| `-e pyforge-herald python -m pytest .../tests/meta/test_preflight_pages_lane.py .../test_built_site_tests_install_first.py -q` | 0 (22 passed) |

**Not this Story's, left as found on `db2dc76f0a`:** `test_capability_ledger_live.py` fails on `DOCTOR-CAP-113`
(`rebuild-never-built`: doctor Story 59.9 is `built`, not `done`, and its row says `rebuild`), and `spec-surface-check`
fails on `mason/pyforge-mason` (`tests/meta/test_adapter_sole_caller.py`, changed by `eb2b2b409c` with no mason
reconcile line). Neither row nor file is steward's. A full `pr-preflight` was not run, by the brief.
