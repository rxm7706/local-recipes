---
sources:
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/burn_down_audit.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/prove_row.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_receipt.py
  - scripts/preflight_receipt_check.py
  - docs/governance/machine-readiness.yaml
  - AGENTS.md
verified: 2026-12-31
---

# How to run a deferral burn-down

A deferral burn-down closes rows of the tracked deferred-work ledgers, `_bmad-output/program-pyforge/tickets/initiative-pyforge-<station>/deferred-work-ledger.md` (beside each initiative's ticket since the move to BMAD v7), station by station. Each closed row needs proof that its fix is real, that its fix still stands at the end of the branch, and that the run's checks were not skipped. This page gives the run shape (operator ruling D14 of 2026-11-29) and the commands that check each part. It works the same in every harness: the checks are commands and CI steps, not instructions an agent has to remember.

The rules this page points to live in `AGENTS.md`: the Dream-first workflow (a burn-down of station rows still enters as a Dream entry, a requirement line on the station's initiative ticket and a numbered Story), the behavioural guidelines, and the pre-PR checklist. This page does not restate them. While `AGENTS.md` § Policy carries the dated line that freezes planning on `main`, that line says where such a Story is minted.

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

The full preflight's blocking lane `preflight-prove-rows` proves every fixed row the branch resolves by reverting that row's whole fix (steward Stories 157.2 and 241.2). `--per-hunk` remains available when a burn-down session wants each judged hunk pinned:

```bash
pixi run -e pyforge-guild pyforge steward preflight prove-row <DW-id> --station <station> --per-hunk
pixi run -e pyforge-guild pyforge steward preflight prove-rows --per-hunk
```

Each judged hunk of the fix (a `.py` file outside tests and planning files, `git diff`'s three-line hunks) is reverted alone at the fix's own tree, and every node the row's newest `fixed` line names runs against it. Write the row so the lane can pass:

- The proof runs at the row's own fix commit, never at `HEAD`, so a later commit that rewrites the fix's context does not stop it; the node must still exist at `HEAD`.
- A test reaches new code through an entry point that exists without the fix (steward's `main([...])`, or a subprocess), and first asserts that its entry point did not crash, with the message `crash: <the exception line>` (the line Python prints for the exception raised, never a note, a chained cause or a group member). A crash or error on a name the reversal removes is unjudged, never proof.
- A new name goes in the hunk that uses it wherever its file allows. A name another file or a table uses reads `name-error`, and a `pinned` hunk must use it through its binding (a function-local import counts; a call on a parameter never does), or the row is exit 1.
- A pure add binds only names the module, the builtins and the class's bases leave unbound, and runs nothing at load: no decorator but `property`, `staticmethod` or `classmethod` (and `abstractmethod` in a class the hunk adds), no call in a value, a default or a base but `frozenset`, `tuple`, `set`, `dict`, `list`, `re.compile` or `enum.auto` over arguments that call nothing, no class keyword, no bare call in a class body, no member of a decorated class, no class on a base from outside the repository but `object`, `str`, `int`, a built-in exception, `abc.ABC`, the `enum` bases, `typing.Protocol` or `typing.Generic`, and no `from __future__` import.
- A pure-add hunk that some nodes error on while the rest pass reads `name-error`, so a pinned hunk must use it. A node that reaches an added name only through a dynamic lookup with a fallback (`getattr(mod, "x", default)`, `hasattr`, `try: from … import x` / `except ImportError`) passes through the fallback and proves nothing about it: reach new code by a static import or attribute. A node that fails pins a hunk whatever the other nodes read.
- A preparatory commit is any commit after the merge-base and before the row's last fix commit, a merge included, that touches the row's `location:` files or the `.py` files its fix's judged hunks touch, or adds a name they use. It adds names only (pure adds, each used by a pinned hunk of the fix, or left to another row whose later fix uses it: `prepares <station>:<DW-id>`); registrations and wiring (a registry row, a dispatch entry, a task, a CLI flag, a signature change, a dataclass field, a decorated definition, a computed value) go in the fix commit.
- Land each row's fix commit, its independent review and the review's follow-ups before any other work on its files: a commit that touches them before the fix commit is judged as its preparation, and one between the fix and a follow-up sits in the follow-up's window. Merge `origin/main` in after the fix commits of the rows whose `.py` files the merge resolves a conflict in.
- A review follow-up that changes a row's fix re-cites the row in the same commit, its `fixed` line naming a node for each judged hunk; the row's fix-writing commits are then judged as one fix (ruling D64). A test-only follow-up that adds a node re-cites the row too.
- A node proves only its own row's hunks, so a commit that resolves two rows names, in each, a node for each judged hunk. A source-reading meta-test (one that reads a file's text instead of running its code) is never a row's proof node.
- The lane writes its report under the preflight run's id (`.steward/preflight/prove-rows/<run_id>.json`); the `pyforge/preflight-full` receipt requires the lane green, or skipped by `pyforge.steward.gate.prove_rows`, and records the proved rows. `--per-hunk` still lists every `inert` and `not-judged` hunk by path with its `why`.

### 3. Write a resolution line that carries its evidence

The row's `resolution:` line starts with its date and its verdict, and then cites what its verdict needs. A resolution line cites path:line, never a commit SHA (operator ruling (ep) of 2026-12-19, 'path:line only (Recommended)'). The ruling is policy ahead of the code: `deferred-work-check` and `hunk-survival` still accept a SHA (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py`, `_cites_where`; `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py`, the unbacked-fix check), and doctor's open row DW-doctor-ep-2026-12-19-1 brings them in line. `deferred-work-check` fails a line dated on or after its cutoff that does not cite what its verdict needs:

| Verdict | Needs |
| --- | --- |
| `fixed:` | a path:line and a test node (`tests/x.py::test_name`, or a bare `test_name` in backticks) |
| `already fixed:` | a path:line |
| `obsolete:` | a path:line, or a backticked command with its exit code |
| `duplicate of DW-<id>` | a target row that exists in a tracked ledger, and one cited fact |
| any other verdict | one cited fact |

One test node is not two citations: a `fixed:` line still names where the fix is. A `fixed:` line goes in the fix commit itself, the commit that changes the code, beside the fix and its test; that commit is the one the proof in step 2 runs at, so the line needs nothing more to name it. Check the ledgers:

```bash
pixi run -e pyforge-guild deferred-work-check
```

Exit `0` means every line written since the cutoff carries its evidence.

### 4. Check that every fix still stands

Later commits on the branch can undo a fix while its row stays resolved. Before you push, check every row resolved on the branch:

```bash
pixi run -e pyforge-guild hunk-survival-check
```

Exit `0` means each row's fix still stands and each test-only row touched tests only. On a FAIL, re-cite the row in the commit that fixes it now (a new `fixed:` line citing the fix's path:line and its test node) or reopen it.

A fix whose line also occurs elsewhere in its file is judged by count (doctor Story 78.2): a later commit that reverts
one site of a repeated line, or deletes the line at the fix's own site while a copy stays elsewhere, fails the row. A
refactor that folds two added copies into one helper does not, since the call sites it rewrote do not read as they
did before the fix. A test removed at its site and rebuilt elsewhere in the file fails its row too: re-cite the row,
in the commit that rebuilds the test, with a line citing the test's path:line and its node.

In CI the blocking Detectors step runs the same source with `--fail-unevaluable` (doctor Story 78.2): when it cannot
read the branch's range (a checkout that lost `origin/main`, a ledger it cannot read) it fails as
`hunk-survival-unevaluable` instead of passing on a warning. `hunk-survival-check` keeps the warning, so a local run
on a checkout without `origin/main` says the check could not run rather than failing it.

The same check judges each resolution line the branch writes, once, at the branch's head (doctor Story 78.1): every
path, line, symbol and test node it cites must exist there (a path in the tree, a file with that many lines or that
names the symbol, a test file that defines the test). A citation that does not exist is a `hunk-survival-citation`
FAIL. A `fixed:` line written in a commit that changes only planning files is a `hunk-survival-unbacked-fix` FAIL:
write it in the fix commit, never in a later records commit. Lines dated, and
written, before the rule landed are counted, not judged. Only the lines that stand on the row at the branch's head
are judged (ruling D69): a line this branch wrote and `main` does not yet hold may be corrected in place, and the
corrected line is what the check reads. A line on `main` is never rewritten; reopen the row instead. A `fixed:` line
is corrected in a commit that also changes the fix's code; a correction in a planning-only commit is an unbacked fix,
so reopen the row instead and close it in its next fix commit.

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

Push with the full scope (`PYFORGE_PREFLIGHT_SCOPE=full`) from a clean tree; the hook already runs the full scope for every push ([How to run and read pr-preflight](run-and-read-pr-preflight.md) § *Let the hook run it on push*). A full run that exits `0` posts its receipt, the commit status `pyforge/preflight-full`, on the exact commit it ran. The Detectors job's last step waits up to 10 minutes for that status on the pull request's head and fails without it; a pull request that touches only `recipes/` needs none. The pre-push run starts before the push, so it posts through a background waiter once the push lands. If the push outran it, post the recorded receipt by hand, then re-run the failed job:

```bash
pixi run -e pyforge-guild pyforge steward preflight receipt post --sha "$(git rev-parse HEAD)" --wait 300
```

```bash
gh run rerun <run-id> --failed --repo rxm7706/local-recipes
```

The post needs a `gh` account that can push to the repository: `steward init` checks it as the row `gh-status-write`. Exit `2` from `receipt post` means no green full run recorded that commit, and nothing was posted.

The receipt names its run. Its description has one shape: `pr-preflight full run <run_id> head <sha> lanes <n> proved <k> unjudged <m>`. The run id is the journal run that earned it, and the two counts come from that run's `preflight-prove-rows` report. The recorded receipt names the run and the worktree whose journal holds it. `receipt post` posts only when that worktree's `.steward/preflight-runs.jsonl` shows the run green, full scope, on that commit, on a tree that was clean and did not move while it ran, with the prove-rows lane `ok`: a run the preflight would itself have posted for. Any other record, one of the old shape included, exits `2`. A record written by hand that names such a run is the same as the genuine one. Run the full preflight again on a clean tree at that commit. The Detectors step counts only a status of that shape whose `head` is the pull request's head, and quotes any other `success` status of the context in a warning.

What the check proves, plainly: the shape is no secret, and CI cannot read your local journal. It stops a session's hand-made status, an old-shape receipt and a description copied from another commit. It does not stop a person who types a valid one with a token that can post statuses.

The session hook denies the two session routes around the receipt:

- `preflight-receipt-hand-post`: a `gh api` write of a commit status on this repository, whatever its context. Post a receipt only with `pyforge steward preflight receipt post --sha <sha>`.
- `git-push-skips-pre-push-hook`: `git push --no-verify` (or `--no-veri` and longer), a `core.hooksPath` override or an included config file (`include.path`, `includeIf.<condition>.path`) on git's command line or through `GIT_CONFIG_*` variables, a config file the pre-push hook cannot read (`GIT_CONFIG_GLOBAL` or `GIT_CONFIG_SYSTEM` set, or `HOME` or `XDG_CONFIG_HOME` moved), or pre-commit's `SKIP` naming `pre-push-preflight`. Each is read whether it is set before the command, through `env`, or with `export` or `declare -x` earlier on the same line. The one opt-out is `PYFORGE_PREFLIGHT_SKIP=1` with a `PYFORGE_PREFLIGHT_SKIP_REASON`, which the pre-push hook journals to `.steward/preflight-skips.log`.

Both are read behind a runner (`pixi run`, `uv run`, `conda run`, `xargs`, `setsid`, `stdbuf`, `flock` and a few more), inside an `eval` or a function the line defines, and with a redirect or `&` glued to a word.

These routes stay instruction-only, since no command matcher sees them:

- a `curl` or a script that posts a status with a token;
- a green line appended to `.steward/preflight-runs.jsonl` with a matching record written by hand;
- a `core.hooksPath` that an earlier command persisted in git config;
- a git alias that runs a push, whether set in git config or given with `-c alias.<name>=...` on the command line;
- a variable exported by an earlier command line;
- `pre-commit uninstall -t pre-push`.

`main` moves only through a pull request merged with `gh pr merge <n> --merge` once its checks are green. The ruleset lets an admin token bypass the required checks (ruling D20), so the session hook holds the two admin routes:

- `gh-pr-merge-admin` denies the REST merge, `gh api -X PUT repos/<owner>/<repo>/pulls/<n>/merge`, as it denies `--admin`.
- `git-push-to-main` denies a push or API write that moves `main` without a pull request. That covers a refspec that writes `main` (`HEAD:main`, `main`, `heads/main`, a glob, a matching push `+:`), `--all`, `--branches` or `--mirror`, a bare push while `main` is checked out or whose `push.default` targets it, and a `gh api` write of `git/refs/heads/main`, `merges` or a file's `contents` on `main`.

Both are read behind a runner such as `pixi run` or `conda run`, inside an `eval` or a function the line defines, and with a redirect or `&` glued to a word, as the receipt's denials are. A push's words are read as git reads them: an option's value is never an option (`--receive-pack -h` runs `-h`, it prints no help), the repository given as a word wins over `--repo`, and a unique prefix of a long option is that option (`--al` is `--all`). With no refspec on the line, a `remote.<name>.push`, `remote.<name>.mirror` or `branch.<name>.merge` given with `-c` or through `GIT_CONFIG_*` variables is read, and so is a `push.default` exported earlier on the line. A `url.<base>.insteadOf` or `pushInsteadOf` given on the line that points at this repository makes a path or another URL count as this repository. A `gh api` endpoint is read without its query string.

A push that writes nothing (`--dry-run`, `--dry` or `-n`, unless a later `--no-dry-run` turns it off; `-h`) stays allowed, and so does `git push --tags` with no refspec, which pushes only tags. A deletion of `main` keeps `protected-ref-deletion`'s reason. Marshal finalize's promote push runs inside marshal's own process, never in a session's shell, so the hook never sees it.

These routes stay instruction-only:

- GraphQL's `mergePullRequest`, `updateRef` and `createCommitOnBranch` (`gh api graphql` already is);
- a `curl` or a script that calls the merge or refs API;
- a git config such as `remote.<name>.push` persisted by an earlier command, which no command matcher sees;
- a push run by `xargs` whose remote or refspec comes from its input, since the line does not show which branch it pushes.

A mirror push is denied: `protected-ref-deletion` holds it to `origin` (or with no remote named), and `git-push-to-main` holds it to any other name or URL of this repository. For an admin token the server ruleset holds nothing here, since its bypass is `always`.

### 7. Review in a fresh session

The review runs in a fresh session or in another harness, never as a subagent of the session that wrote the fixes. Give the reviewer the triage list (each row, its verdict and its evidence), not the implementer's summary. The reviewer reads the diff against the rows. A failed review sends the rows back with the failures recorded.

The burn-down story's build plan (`story-<slug>-plan.md` in its epic's `tickets/` folder; where a BMAD v7.3.0 build
writes a result file, `story-<slug>-result.md`, in the plan's place, that file; its story file while it has neither)
names this page in its frontmatter `context:` list; that is what makes it a burn-down story. A result file does not
carry that line by itself, so add it. The reviewer writes the audit into the same file's `## Audit` section as a
Markdown table, one row per failure class of the gap analysis's § 2, each row naming the gate, the verdict and its
evidence (warden Story 38.1's plan's Audit table is the model). The Detectors check `burn-down-audit` (doctor Stories
78.3 and 83.6) reads every Markdown file in the epics' `tickets/` folders, plans, result files and story files, and
fails a burn-down file that reads `done` without that table holding at least one complete row (a cell holding only
`-`, `—`, `TBD` or `TODO` is empty), and a file whose frontmatter cannot be read but whose text names this page; a
store it cannot read is a WARN that says so, never a pass. Run it before the story's status moves to `done`:

```bash
pixi run -e pyforge-guild burn-down-audit-check
```

### 8. Meet the merge bar

The merge bar is `AGENTS.md`'s: one full `pr-preflight` exit `0` on HEAD (§ *Running and verifying*), then the independent review. In CI, the Detectors workflow blocks on `deferred-work`, `hunk-survival` and `burn-down-audit` for every pull request, and on the `pyforge/preflight-full` receipt for every pull request that touches a path outside `recipes/`.

## How to tell it worked

| Command | Exit `0` means |
| --- | --- |
| `pyforge steward init` | The machine is ready for desktop work, `tmpdir-on-disk`, `git-hooks` and `gh-status-write` among its rows. |
| `pyforge-<station>-test`, `pyforge-<station>-live-test` | The station's two suites pass. |
| `pyforge steward preflight prove-row <DW-id>` | The row's test fails without its fix and passes with it. |
| `deferred-work-check` | Every resolution line written since the cutoff carries its evidence. |
| `hunk-survival-check` | Every fix of a row resolved on the branch still stands. |
| `burn-down-audit-check` | Every burn-down story that reads `done` has its audit written: an `## Audit` table with a complete row. |
| `lint-types` | Lint and types pass. |
| `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight` | The merge bar's preflight is green, and its receipt is recorded for HEAD. |
| `pyforge steward preflight receipt post --sha <sha>` | The recorded receipt is posted on that commit. |

## Tips

- The three Doctor checks are sources of `python -m pyforge.doctor.sources`: `deferred-work`, `hunk-survival` (with `--base REV` and `--head REV` to replay any range) and `burn-down-audit`.
- `hunk-survival` splits a batch commit among its rows by their `location:` lines, then by station. A row that names its files is judged most precisely.
- Keep the run's dated specifics (the triage list, the close lists, the counts) in the station's Tier-3 `implementation-artifacts/`, not in this page.
