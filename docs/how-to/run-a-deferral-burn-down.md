---
sources:
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/prove_row.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_receipt.py
  - scripts/preflight_receipt_check.py
  - docs/governance/machine-readiness.yaml
  - AGENTS.md
verified: 2026-12-01
---

# How to run a deferral burn-down

A deferral burn-down closes rows of the tracked deferred-work ledgers, `_bmad-output/projects/<station>/planning-artifacts/deferred-work-ledger.md`, station by station. Each closed row needs proof that its fix is real, that its fix still stands at the end of the branch, and that the run's checks were not skipped. This page gives the run shape (operator ruling D14 of 2026-11-29) and the commands that check each part. It works the same in every harness: the checks are commands and CI steps, not instructions an agent has to remember.

The rules this page points to live in `AGENTS.md`: the Dream-first workflow (a burn-down of station rows still enters as a Dream entry, a Spec capability and a numbered Story), the behavioural guidelines, and the pre-PR checklist. This page does not restate them.

## When to use this

- You are closing a batch of deferred-work rows, by hand or with an agent in any harness.
- You are reviewing such a batch.

## When to skip this

- You are fixing one row inside the Story that carries it. That Story's own steps apply. The checks below still run in CI, because the Detectors workflow blocks on them.

## Before you start

1. Make sure the machine is ready (see [Bootstrap a machine with steward](bootstrap-a-machine-with-steward.md)):

   ```bash
   pixi run -e pyforge-guild pyforge steward init
   ```

   Three rows matter most here:
   - `tmpdir-on-disk`: the temporary directory is not tmpfs.
   - `hook-python`: the session hook can run.
   - `git-hooks`: the commit-msg and pre-push hooks are installed.

   A burn-down that started with a tmpfs `/tmp` ended in 60 skipped pushes.

2. Put `TMPDIR` on disk before any preflight or push, and keep it there for the session:

   ```bash
   mkdir -p "$HOME/.cache/pyforge-preflight-tmp" && export TMPDIR="$HOME/.cache/pyforge-preflight-tmp"
   ```

3. Open one worktree for the run, and work only there:

   ```bash
   pixi run -e pyforge-steward pyforge steward workspace start <slug>
   ```

## The run shape

In short: one station per session, a hard stop after that station's two suites, both suites before each commit, one writer per worktree, no batch closure across stations, and no push that skips the preflight.

- **One station per session.** A session closes the rows of one station and ends. The next station gets a new session, which starts from what is on the branch, not from a long context.
- **A hard stop after each station.** When the station's rows are done, run that station's two suites. A green pair ends the session. A red pair is fixed in the same session, never carried into the next one.
- **Both suites before each commit.** Run the station's package half and its live-tree half, and read each verdict from its exit code, never through a pipe:

  ```bash
  pixi run -e pyforge-<station> pyforge-<station>-test
  pixi run -e pyforge-<station> pyforge-<station>-live-test
  ```

- **One writer per worktree.** No parallel writer subagents: in the 2026-11-29 run, three writers in one worktree reverted each other's fixes. A subagent may search, read or run a suite. It does not edit while another writer is active.
- **No batch closure across stations.** One script that closes rows in several stations at once wrote 80 closures with no evidence. Close rows in the station's own session, with each row's own evidence.
- **A test-only row is committed alone.** A row whose `location:` names test paths only is resolved in a commit that changes tests (and planning files) only. The Detectors check `hunk-survival` fails it otherwise, batch or not.

## Steps

### 1. Fix the row and write its test first

Write the row's test first and run it on the unchanged code. It must fail. Then make the fix and run the test again. It must pass.

### 2. Prove the test fails without the fix

For each row you close as `fixed`, prove that its test fails with the fix reverted and passes with the fix restored:

```bash
pixi run -e pyforge-guild pyforge steward preflight prove-row <DW-id> --station <station>
```

It reverts the fix in a scratch worktree, never in your checkout, and runs the test node in the station's environment, which must be installed (`pixi install --frozen -e pyforge-<station>`). `--station` names the ledger, since row ids repeat across stations. Exit `0` means the row is proved. Exit `1` names the half that failed: a test that passes without the fix, one that fails with it, or one that already passes on `origin/main`. Exit `2` means the row cannot be judged, and the message says why: no test node in its line, or no commit that changed code. A new test may go in a test file that already exists: on `origin/main` it reads `absent`, which counts as not passing. A test under the repository's own `tests/` (such as `tests/scripts/`) runs from the root in `pyforge-guild`. On a branch without `prove-row`, do it by hand: revert the fix's hunks outside the tests, run the test node in the station's environment and see it fail, then restore the hunks and see it pass.

### 3. Write a resolution line that carries its evidence

The row's `resolution:` line starts with its date and its verdict, and then cites what its verdict needs. `deferred-work-check` fails a line dated on or after its cutoff that does not:

| Verdict | Needs |
| --- | --- |
| `fixed:` | a path:line or a commit SHA, and a test node (`tests/x.py::test_name`, or a bare `test_name` in backticks) |
| `already fixed:` | a path:line or a commit SHA |
| `obsolete:` | a path:line, a commit SHA, or a backticked command with its exit code |
| `duplicate of DW-<id>` | a target row that exists in a tracked ledger, and one cited fact |
| any other verdict | one cited fact |

One test node is not two citations: a `fixed:` line still names where the fix is. Check the ledgers:

```bash
pixi run -e pyforge-guild deferred-work-check
```

Exit `0` means every line written since the cutoff carries its evidence.

### 4. Check that every fix still stands

Later commits on the branch can undo a fix while its row stays resolved. Before you push, check every row resolved on the branch:

```bash
pixi run -e pyforge-guild hunk-survival-check
```

Exit `0` means each row's fix still stands and each test-only row touched tests only. On a FAIL, re-cite the row (a new resolution line naming the commit that fixes it now) or reopen it.

The same check judges each resolution line the branch writes, once, at the branch's head (doctor Story 78.1): every
path, line, symbol, test node and SHA it cites must exist there (a path in the tree, a file with that many lines or
that names the symbol, a test file that defines the test, a commit that is an ancestor of head). A citation that does
not exist is a `hunk-survival-citation` FAIL. A `fixed:` line written in a commit that changes only planning files must
name the SHA of the commit that changed the code, or it is a `hunk-survival-unbacked-fix` FAIL. Lines dated, and
written, before the rule landed are counted, not judged. Only the lines that stand on the row at the branch's head
are judged (ruling D69): a line this branch wrote and `main` does not yet hold may be corrected in place, and the
corrected line is what the check reads. A line on `main` is never rewritten; reopen the row instead. A `fixed:` line corrected in a commit that changes only
planning files must name the SHA of the commit that changed the code, as any such line must.

### 5. The last mile

Format, then check lint and types, from the repository root:

```bash
pixi run -e pyforge-guild ruff-format-fix
pixi run -e pyforge-guild lint-types
```

`lint-types` must exit `0`.

### 6. Push without skipping the preflight

The pre-push hook runs `pr-preflight`. Never push with `PYFORGE_PREFLIGHT_SKIP=1` on the PR branch: a skip is journaled, and the Detectors and lint-types checks run again in CI. When a lane is red, fix it locally and push once per batch of fixes. To see what is owed, run:

```bash
pixi run -e pyforge-guild pyforge steward preflight verify-deferred
```

Push with the full scope (`PYFORGE_PREFLIGHT_SCOPE=full`) from a clean tree. A full run that exits `0` posts its receipt, the commit status `pyforge/preflight-full`, on the exact commit it ran. The Detectors job's last step waits up to 10 minutes for that status on the pull request's head and fails without it; a pull request that touches only `recipes/` needs none. The pre-push run starts before the push, so it posts through a background waiter once the push lands. If the push outran it, post the recorded receipt by hand, then re-run the failed job:

```bash
pixi run -e pyforge-guild pyforge steward preflight receipt post --sha "$(git rev-parse HEAD)" --wait 300
```

```bash
gh run rerun <run-id> --failed --repo rxm7706/local-recipes
```

The post needs a `gh` account that can push to the repository: `steward init` checks it as the row `gh-status-write`. Exit `2` from `receipt post` means no green full run recorded that commit.

### 7. Review in a fresh session

The review runs in a fresh session or in another harness, never as a subagent of the session that wrote the fixes. Give the reviewer the triage list (each row, its verdict and its evidence), not the implementer's summary. The reviewer reads the diff against the rows. A failed review sends the rows back with the failures recorded.

### 8. Meet the merge bar

The merge bar is `AGENTS.md`'s: one full `pr-preflight` exit `0` on HEAD (§ *Running and verifying*), then the independent review. In CI, the Detectors workflow blocks on `deferred-work` and `hunk-survival` for every pull request, and on the `pyforge/preflight-full` receipt for every pull request that touches a path outside `recipes/`.

## How to tell it worked

| Command | Exit `0` means |
| --- | --- |
| `pyforge steward init` | The machine is ready for desktop work, `tmpdir-on-disk`, `git-hooks` and `gh-status-write` among its rows. |
| `pyforge-<station>-test`, `pyforge-<station>-live-test` | The station's two suites pass. |
| `pyforge steward preflight prove-row <DW-id>` | The row's test fails without its fix and passes with it. |
| `deferred-work-check` | Every resolution line written since the cutoff carries its evidence. |
| `hunk-survival-check` | Every fix of a row resolved on the branch still stands. |
| `lint-types` | Lint and types pass. |
| `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight` | The merge bar's preflight is green, and its receipt is recorded for HEAD. |
| `pyforge steward preflight receipt post --sha <sha>` | The recorded receipt is posted on that commit. |

## Tips

- The two Doctor checks are sources of `python -m pyforge.doctor.sources`: `deferred-work` and `hunk-survival` (with `--base REV` and `--head REV` to replay any range).
- `hunk-survival` splits a batch commit among its rows by their `location:` lines, then by station. A row that names its files is judged most precisely.
- Keep the run's dated specifics (the triage list, the close lists, the counts) in the station's Tier-3 `implementation-artifacts/`, not in this page.
