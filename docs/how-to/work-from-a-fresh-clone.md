---
sources:
  - scripts/fresh_clone_proof.py
  - docs/foundry/tier3-readers.toml
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - src/shared/packages/pyforge-core/src/pyforge/core/loop_home.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/workspace.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/session.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land.py
verified: 2027-01-01
---

# Work from a fresh clone or a throwaway machine

What a machine needs to gate, dispatch, land and mark a ticket when it starts from a clone and nothing else: a second
developer's laptop, CI, or an agent such as Devin that gets a new machine every session. It also says where the
evidence of a run goes when the machine is thrown away afterwards, and how to prove all of it on your own checkout.
This is steward Story 165.12, under operator rulings 2026-12-07 (ae) and (bf).

## Tier 3 stays local, and a fresh machine needs none of it

Tier 3 is each station's gitignored folder `_bmad-output/projects/pyforge-<station>/implementation-artifacts/`, the
folder `pyforge.core.planning_store.execution_dir` names. It holds run output: dispatch journals, challenge reports,
quarantined runs and the like. It stays where it is and is local to one machine (ruling (ae): 'Stays, add
fresh-machine Story (Recommended)'). A clone never carries it, so a fresh machine starts with it empty.

Nothing a fresh machine needs lives there. Since the move, a ticket's status is the frontmatter `status` of its plan,
or of its result file where it has no plan, in the program tree, which git tracks, so a status travels with a pull or a
push. A deferred finding is tracked too: a `deferred:` entry in a plan's frontmatter, an item under `## Follow-ups` of
a result file or of a plan a BMAD v7.3.0 build wrote into, or a row of the initiative's `deferred-work-ledger.md`.

## What a fresh machine needs

1. **A clone and the environments.** Follow [Onboard a machine with steward](../tutorials/onboard-a-machine.md):
   pixi, git, `gh`, and `pixi install --frozen -e pyforge-guild` (or the environment your work runs in). Run every
   command from the repository root.
2. **The per-machine kit the session check names.** `steward session check` on a fresh clone reports `token-kit`
   and `codegraph-index` as `FAIL` until `pixi run -e pyforge-guild marshal seed kit --apply` has run, and
   `git-hooks` until the hooks are installed ([How to bootstrap a machine with
   steward](bootstrap-a-machine-with-steward.md)). None of these is Tier 3. A dispatch still launches without the
   codegraph index: it builds one in its own worktree and says so (`MRS-DISP-053`, a warning).
   Behind the flag `pyforge.steward.machine_baseline` the same check also lists three advisory `WARN` rows on the
   machine's own harness settings; they read the machine and never change its exit code.
3. **`gh` signed in**, for a real landing: the landing opens and merges a pull request on GitHub.

The merge bar is green required CI checks. Local preflight is the switch `PYFORGE_PREFLIGHT=off|touched|full` (`touched` by default; `PYFORGE_PREFLIGHT_SKIP=1` is the alias of `off`). A green full `pr-preflight` and its `pyforge/preflight-full` receipt are optional local evidence.

## What a fresh machine does not need

- **Any Tier-3 folder.** Each reader and writer copes with an absent one. The tracked list
  `docs/foundry/tier3-readers.toml` names every file that names the Tier-3 path or `execution_dir`, and what each does
  when the folder is absent:
  - `creates`: it makes the folder before it writes. A dispatch creates
    `implementation-artifacts/dispatch-runs/<run>/`, and a challenge creates `egm/`.
  - `degrades`: it reads an absent folder as empty, or says so in a message, and goes on.
  - `repaired`: it fails on an absent folder, and the row names the Story that repairs it.
  - `inert`: it only names the path, or it holds a config value or an ignore rule.
- **A link to another checkout's Tier 3.** `steward workspace start` links a new worktree's Tier-3 folder to the
  primary checkout's only where that folder exists, and a fresh clone has none.
- **A loop home.** The loop homes are parked (marshal's Story 139.7). The two runtime detectors that read them,
  `baseline-drift-check` and `missing-preserve-check`, exit 2 on a machine with no run (could-not-observe). That is
  an unknown and never a pass, and the gates (`detectors-ci`, `pr-preflight`) do not run them.

## Where a run's evidence goes on a machine that is thrown away

Tier 3 goes when the machine goes. So:

- **Post on the pull request the evidence a reviewer needs**: the commands, their exit codes, the failing test ids and
  the proof's record. Paste it as text, never as a path on the machine.
- **Track what another machine needs**: a ticket's status (`tickets.py mark`, which the landing runs) in its plan or
  result file, and a deferred finding in that file or the initiative's ledger.
- **Leave nothing another machine needs in Tier 3.** What stays there is run output that only that machine reads.

## Prove it on your checkout

```bash
pixi run -e pyforge-guild python scripts/fresh_clone_proof.py --workdir ~/.cache/fresh-clone-proof
```

Before you run it, know what it costs. The proof runs `pixi run` inside the clone (the `steward-session-check` check
does, to read `marshal seed check`), and a first `pixi run` there installs a pixi environment into the clone: about
120,000 files, and several minutes. Give it `--workdir` on a disk with room for that, as above. Without `--workdir` its
temporary directory is made under `/tmp`, which is a tmpfs on many machines, with a limit on files (inodes) as well as
on bytes, and the environment can fill it. The temporary directory is not all the proof writes. The tools it runs keep a
few things outside it, and the proof does not delete them: the uv cache (`~/.cache/uv/environments-v2`, from the
`uv run tickets.py` of marshal's mark step), the pixi cache (`~/.cache/rattler/cache`, from the pixi build the session
check starts) and the `/tmp/uv-*.lock` files.

The proof works on a disposable clone of your `HEAD`, never on your checkout:

1. It makes a local bare repository holding `HEAD` as `main` and clones it. The bare repository is the clone's
   `origin`, and the clone has no Tier-3 folder.
2. It runs each `[[check]]` of the tracked list in the clone, and reports each one's exit code. Most are detectors,
   doctor sources and duties that the gates run and that read Tier 3. Two, `baseline-drift-check` and
   `missing-preserve-check`, are runtime detectors (`detectors --scope all`) that the gates do not run, and two more
   are `marshal` verbs. A check is a finding when a line of its output names a Tier-3 path and says it is missing,
   when it exits non-zero and a line of its output names a station's Tier-3 folder by its path, in any words, and
   when it never exits (it times out or its command is not there). A check that exits non-zero for another reason
   is not a finding: the proof reports its exit code and judges only what Tier 3 changes.
3. It dispatches, lands and marks one fixture ticket:
   - It commits a ticket built by the testing kit into the steward initiative and pushes it to `origin`.
   - It asks `marshal factory drain --plan` about the ticket. That check verb launches nothing.
   - It runs marshal's own `factory dispatch` body on the ticket, under the station policy.
   - It lands the ticket and marks it through `tickets.py mark`.
   - It reads `done` in the ticket's result file on the clone's `main`.
4. It checks that `git status --porcelain` in the clone is empty, and lists every new ignored path. Each one is under
   a Tier-3 folder or another path that git ignores.

Three parts of the run are doubled, and nothing reaches a model or GitHub:

- **The model session.** A session double writes the ticket's result file at `built` and commits it.
- **The detached supervisor.** It is recorded and never started.
- **GitHub merging the pull request.** A fast-forward push of the dispatch branch to the local `origin` stands in for
  the merge. The mark is marshal's own landing write, `mark_plan_done_on_origin_main`. The landing's other checks
  (the verification, the spec-surface reconcile and the CI wait) are the full gates. Story 165.9 runs them, with a
  full-scope `pr-preflight` and `detectors-ci`, in the same clone.

Every child runs with `BMAD_LOOP_HOME_ROOT` set to an empty folder inside the proof's directory, so no real loop home is
read, and with `PYTHONDONTWRITEBYTECODE=1`. The proof writes only inside its own temporary directory, apart from the
shared uv and pixi caches and the `/tmp/uv-*.lock` files named above, which the tools it runs keep. The directory is
deleted unless you pass `--keep`. The proof prints a record, or the whole record with `--json`.

| Exit code | Meaning |
| --- | --- |
| `0` | The proof holds. |
| `1` | A finding. Each one is named on a `FINDING:` line. |
| `2` | The proof could not run. For example, the list does not parse, a git step failed, or the readiness challenge is switched on, which would start a paid review session. |

`python scripts/fresh_clone_proof.py --check-list` checks the list itself. Every tracked file the list's `[search]`
finds needs a row, and every row must still name such a file. Run it when you add or remove a reader of Tier 3.
