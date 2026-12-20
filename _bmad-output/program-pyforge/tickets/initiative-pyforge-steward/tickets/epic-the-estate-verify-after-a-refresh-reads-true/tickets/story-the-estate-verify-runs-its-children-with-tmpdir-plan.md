---
title: '161.1: the estate verify runs its children with TMPDIR on disk, one run at a time, and a red row shows its cause'
type: chore
ticket: 1
created: '2026-12-04'
status: done
story: 161-1-the-estate-verify-runs-its-children-with-tmpdir-on-disk-one-run-at-a-time-and-a-red-row-shows-its-cause
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/estate_verify.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/test_estate_verify.py'
  - 'docs/governance/realization-register.yaml'
  - 'tests/scripts/test_mcp_factory_stdio_translator.py'
  - 'tests/scripts/fake_fastmcp3_stdio_child.py'
  - 'docs/how-to/refresh-the-estate.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-161-1-the-estate-verify-runs-its-children-with-tmpdir-on-disk-one-run-at-a-time-and-a-red-row-shows-its-cause.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - .steward/estate-refresh/2026-12-04.json
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** after the 2026-12-04 estate refresh (PR #2491), the operator's `estate verify` went red on five rows that
the full `pr-preflight` showed green, and on the Guild bound. The operator ruled "Merge, file follow-up". Four of the
five rows came from how the verify runs its steps, or from tests that need xdist grouping to pass. The fifth is
expected:

- `pyforge-herald-live-test` ran with `TMPDIR` on a tmpfs `/tmp`, and the built-site tests fail there (`No cached
  compile metadata found`).
- `sbom-laptop-gate` hit the same red inside its `pyforge-station-tests` dependency. Its 15-line tail held only pixi's
  stderr task banners.
- `pyforge-doctor-scripts-test` failed because the stdio translator tests share one journal file. pytest 9.2.0 no longer
  honors `xdist_group`, so those tests ran on several workers and raced.
- kubernetes-helm's register test ran the full `platform-ci-local`, whose image, container and promotion stages need a
  container daemon. On 2026-12-04 the active Docker Desktop context had none running.
- The codegraph probe read `stale` because the realize-journal commit moved HEAD after the index was built.

Two concurrent verify runs also collide on the one worktree path.

**Approach:**

- The verify holds a flock on `.steward/estate-verify/lock` for its run. A second run is refused with exit 3 before it
  touches a worktree.
- The verify sets `TMPDIR` for its children to a fresh directory under the preflight's scratch parent
  (`preflight._scratch_parent`: `TMPDIR` when it is on disk, else `~/.cache/pyforge-preflight-tmp`; Story 155.2,
  ruling D19). The directory is removed after the run, and the caller's `TMPDIR` is restored.
- A red row's tail leaves out pixi's task banners, its nested-manifest warning and blank lines.
- The four `platform-dev` register rows (kubernetes-helm, postgresql, redis-server, silo) run `platform-ci-local-test`.
  That stage boots PostgreSQL and Redis and runs the platform suite, chart tests included.
- The translator tests get a journal file per test through `FAKE_FASTMCP3_STDIO_JOURNAL`, so they pass on any number
  of workers.
- The how-to tells the operator to re-sync the kit after committing the realize journal.

Ledger key: `161-1-the-estate-verify-runs-its-children-with-tmpdir-on-disk-one-run-at-a-time-and-a-red-row-shows-its-cause`.

### Living CAP citations

- STEWRD-CAP-167 (the estate's pins move on one policy-driven, measured, repeatable path; `verify` runs in a detached
  worktree and reds on `stale` or `missing`). Realized; no text changes.
- No AD moves.

## Boundaries & Constraints

**Always:**
- A row reds only on a real red. A step that cannot run reads as red unless STEWRD-CAP-167 names it as manual or skipped.
- Judge each fix by a live run in a verify worktree, not by the unit tests alone.

**Never:**
- Never move a pin, STEWRD-CAP-5's bound or `GUILD_SIZE_BOUND_MIB`. The Guild bound and the pytest hold are the operator's
  decisions, recorded below.
- Never drop a lane, a register test or a probe from the verify.

## Acceptance Criteria

**Given** the 2026-12-04 verify's reds
**When** the verify holds its lock, sets its children's `TMPDIR` on disk and filters pixi's banners from a tail; the
platform rows run the test stage; and the translator tests keep a journal per test
**Then** a second verify started while one runs exits 3 and touches no worktree; every child sees a `TMPDIR` on disk; a
red row's tail ends with the command's own output
**And** the translator module passes under `-n 4 --dist loadgroup` with pytest 9.2.0, and the herald live lane passes in
a nested verify worktree with `TMPDIR` on disk

- **AC1: one verify at a time.** Expected: `test_a_second_verify_is_refused_while_one_holds_the_lock` passes, and a live
  second `estate verify`, started while one runs, exits 3 naming `.steward/estate-verify/lock`.
- **AC2: TMPDIR on disk.** Expected: `test_every_child_sees_a_tmpdir_on_disk` passes, and a live
  `estate verify --lane pyforge-herald-live-test` (with `docs-site-install` first) is green from a shell whose `TMPDIR`
  is unset.
- **AC3: the tail shows the cause.** Expected: `test_a_red_row_tail_drops_pixi_task_banners` passes.
- **AC4: the platform rows.** Expected: `estate verify --probe kubernetes-helm` runs `platform-ci-local-test` and the
  row is `ok` with no container daemon running.
- **AC5: the translator tests.** Expected:
  `pixi run --frozen --skip-deps -e pyforge-ci python -m pytest tests/scripts/test_mcp_factory_stdio_translator.py -q -n 4 --dist loadgroup`
  passes five runs in a row with pytest 9.2.0, and `pyforge-doctor-scripts-test` shows no translator failure.

</intent-contract>

## Verification

```bash
pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/unit/test_estate_verify.py -q
pixi run --frozen --skip-deps -e pyforge-ci python -m pytest tests/scripts/test_mcp_factory_stdio_translator.py -q -n 4 --dist loadgroup
pixi run --frozen -e pyforge-guild python scripts/realization_register_check.py
```

## Evidence (2026-12-04)

Measured from this branch's worktree. The verify worktree was nested under it, as `estate verify` makes it.

**Red first.** The three new unit tests were run before the code changed:
- The lock test failed: `assert not True`, because the second run went ahead.
- The TMPDIR test failed with `TypeError: VerifyDeps.__init__() got an unexpected keyword argument 'scratch_parent'`.
- The tail test failed: its tail began `'\n WARN Usin... description)'`.

After the change, each fix was reverted in turn, and its test went red again:
- With the `TMPDIR` assignment removed, the TMPDIR test failed (`assert False`).
- With the `flock` call removed, the lock test failed (`assert not True`).

With both restored, all 33 tests pass. One older test, Story 152.3's portability test, used pixi's `WARN Using local
manifest` line as its sample output. Its sample is now a line the command prints, because the tail drops pixi's own
line by design.

**The translator tests (AC5).** Before the change, the scripts lane was red twice at the worktree root with the
refreshed environment (pytest 9.2.0), and green twice in a worktree of `origin/main` before the refresh (pytest 9.1.1).
`-n 4 --dist loadgroup -v` over the module placed its one `xdist_group` on gw0, gw1, gw2 and gw3 with pytest 9.2.0, and
on gw0 alone with 9.1.1. pytest 9.2.0's `Node.nodeid` returns `str(self._id)`, while pytest-xdist 3.8.0 (the latest on
conda-forge) still writes the group into `item._nodeid`. After the change the module passed five runs in a row under
`-n 4 --dist loadgroup`. `pyforge-doctor-scripts-test` then had no translator failure; its only red was the TEA matrix
missing 161.1, which this chain's regeneration closes.

**Herald (AC2).** In a nested verify worktree, with `docs-site-install` run first, `pyforge-herald-live-test` gave:
- with `TMPDIR` unset (`/tmp` is tmpfs): `5 failed, 780 passed, 49 errors`, each a vite build failing with `No cached
  compile metadata found for …/docs-site/node_modules/@astrojs/starlight/…`;
- with `TMPDIR` on disk: exit 0.

**The codegraph probe: expected, recorded here and in the how-to.** In the refresh worktree, `.codegraph/codegraph.db`
was modified at 18:39:18. HEAD `604cc53ab7` ("Journal caveman-installer's probe as live after the realize re-run") was
committed at 18:47:02. Marshal's kit rule (`seed/detect/kit.py`) calls the index fresh only when its mtime is at or after
HEAD's commit time, and STEWRD-CAP-167 has `verify` red on `stale`. The how-to now runs `pyforge marshal seed kit --apply`
after the realize journal is committed.

**The platform rows (AC4).** On 2026-12-04, `docker context ls` named `desktop-linux` as the active context, and its
socket was absent. The `platform-ci-local` log of the operator's verify reads `Cannot connect to the Docker daemon at
unix://~/.docker/desktop/docker.sock`. Its test stage passed: Ruff, Mypy, the policy suite, the sqlmigrate
extraction and the full suite. The test stage is what exercises these four packages:
- helm: `helm template` and `helm lint` in `test_chart_invariants.py` and `test_openfeature_file_flags.py`;
- PostgreSQL and Redis: the ephemeral services the stage boots;
- silo: the object-store tests.

## The full verify (2026-12-04, at 8b0f4072c5)

`pixi run -e pyforge-steward pyforge steward estate verify` was run from this branch's worktree. It ran as its own
`systemd-run --user` unit, with `TMPDIR` unset, as the operator's shell had it. It took about 47 minutes and exited 1.
It journalled 99 rows: 59 `ok`, 31 `live`, 3 `manual`, 2 `lock-solved` and 1 skipped, plus the three reds below. The
journal change was not kept: the tracked journal keeps the operator's verify of the refresh.

**Live checks of the acceptance criteria:**
- **AC1.** While the unit ran, a second `estate verify --lane ruff` exited 3 with `estate verify: refused — another
  estate verify holds .steward/estate-verify/lock (pid 2192179)`. The first run's worktree was still listed by `git
  worktree list` afterwards.
- **AC2.** The children's `/proc/<pid>/environ` read `TMPDIR=~/.cache/pyforge-preflight-tmp/estate-verify-…`.
  `pyforge-herald-live-test` is `ok` (133 s).
- **sbom-laptop-gate** is `ok` (672 s), both as a lane and as httpx's register test.
- **AC4.** kubernetes-helm's register test ran `platform-ci-local-test` and is `ok` (109 s), with no container daemon
  running.
- **AC5.** `pyforge-doctor-scripts-test` is `ok` (35 s).

The register-test reuse and keep-scratch fixes came after this run (8a804f9b38). Their unit tests cover them.

**The reds that remain:**
- **`guild-bound`: 2,750 MiB against 2,560 MiB.** This is the operator's decision 1 below.
- **The `caveman-installer` and `codegraph` probes read `missing`.** A kit item is state of the checkout, so it is probed
  in the checkout that runs the verify. This branch's worktree came from `steward workspace start`; it has no
  `.codegraph/` and no caveman skill, because `marshal seed kit --apply` never ran there. In the operator's checkout,
  caveman read `live` and codegraph read `stale` (2026-12-04). caveman's register test, `marshal seed check`, is `ok`.
  This is expected in a fresh workspace. Run `pyforge marshal seed kit --apply` first in the checkout that verifies.

## Independent review (2026-12-04)

A separate reviewer read the diff at 8b0f4072c5 and found no blocker. These findings were taken:

- **The scratch.** It was deleted after every run. Its name was not one `platform-ci-local` recognises, and that script
  keeps its `WORK` logs under `$TMPDIR`. A red row's "logs under …" therefore pointed at a removed directory, and an
  interrupted run's PostgreSQL could not be reclaimed. The verify now makes its scratch with the preflight's own
  helpers (`_mk_scratch_root`, prefix `pyforge-preflight-`). It removes the scratch after a green run, keeps it after a
  red run or a crash, and adds the path to the summary.
- **The second run of the test stage.** `platform-ci-local-test` is both a preflight lane and the platform rows'
  register test, so a full verify ran it twice. A register test that is the same task in the same environment as a lane
  this run ran now reuses the lane's verdict; its row says `reused`.
- **The fake child.** It now requires `FAKE_FASTMCP3_STDIO_JOURNAL`, so it never writes into the source tree.
- **The how-to.** It no longer says the container stage exercises none of the platform packages.
- **Tests.** Four tests were added: a red run keeps its scratch, a crashed run restores `TMPDIR` and releases the lock,
  the default parent comes from the preflight's rule, and a register test reuses a lane's verdict. Each was proven by
  a mutation that turned it red.

One finding was not taken here. Every `xdist_group` in the estate is now ignored. That is decision 2 below, and it is
the operator's. The herald `test_site_shell` errors do not come from it: with pytest 9.2.0 still in place, the herald
lane is green once `TMPDIR` is on disk.

## Decisions for the operator (open)

1. **The Guild bound (STEWRD-CAP-5; Story 161.2 once ruled).** `du -sm .pixi/envs/pyforge-guild`, measured on the env alone as
   `estate_verify.py` measures it:
   - 2,749 MiB after the refresh, against the bound of 2,560 MiB;
   - 2,412 MiB on `origin/main` before it (893ded44f3). A `du` over several env paths in one call counts shared
     hardlinks once, so it reads lower.

   The growth of 337 MiB, by package (file blocks from `conda-meta`):
   - litellm 1.112.1: +240 MiB. It is new, and only headroom-ai pulls it: every conda-forge headroom-ai build from 0.40.0
     on depends on `litellm >=1.96.2,<2.0`, and 0.37.0 is the last build without it.
   - pnpm +25, age +22 (build 1 against build 0), codegraph +15, headroom-ai +12, botocore +10, dulwich +9, git +3.
   - onnxruntime -25.

   The options:
   - (a) Amend STEWRD-CAP-5's bound, for example to 3 GiB (3,072 MiB).
   - (b) Move headroom-ai out of the Guild. Its exclusive closure is 347 MiB, which leaves about 2,400 MiB. With its
     `[proxy]` extra pins it is 587 MiB, which leaves about 2,160 MiB. Marshal's wire `auto` needs the headroom binary
     (MRS-DISP-033), so it would have to find headroom in another environment.
   - (c) Hold headroom-ai at 0.37.0. That leaves about 2,500 MiB, and it lowers a floor the refresh raised
     (`floors_never_lower`).
2. **pytest 9.2.0 and `--dist loadgroup`.** Until pytest-xdist follows pytest 9.2.0, every `xdist_group` in the estate is
   ignored. The options are to hold pytest below 9.2, which lowers a floor, or to accept that. With this story's fix,
   the groups left cost time, not correctness:
   - herald's site builders;
   - the flag-inventory live reports;
   - the container-volume round trip, which skips without its image.

## Criteria from v6 epics.md (Story 161.1)

As the operator reading an estate verify after a refresh,
I want each red row to be a real red, with its cause in the journal,
So that a refresh lands on a verify I can trust instead of a list of reds to explain by hand.

**Type:** chore • **Effort:** M • **Deps:** none • **FR/AD:** spec-pyforge-steward STEWRD-CAP-167 (realized; no text change); no AD moves
**Flag:** none (`type: chore`; the flag rule binds `type: feature` only)
**Surface:** `src/shared/packages/pyforge-steward/src/pyforge/steward/estate_verify.py`, `src/shared/packages/pyforge-steward/tests/unit/test_estate_verify.py`, `docs/governance/realization-register.yaml`, `tests/scripts/test_mcp_factory_stdio_translator.py`, `tests/scripts/fake_fastmcp3_stdio_child.py`, `docs/how-to/refresh-the-estate.md`
**Spec:** `planning-artifacts/specs/spec-161-1-the-estate-verify-runs-its-children-with-tmpdir-on-disk-one-run-at-a-time-and-a-red-row-shows-its-cause.md`
**Given** the 2026-12-04 verify went red on `pyforge-herald-live-test` (tmpfs scratch), `sbom-laptop-gate` (the same red inside it, its tail hidden by pixi's banners), `pyforge-doctor-scripts-test` (the translator tests sharing one journal while pytest 9.2.0 no longer honors `xdist_group`), kubernetes-helm's `platform-ci-local` (no container daemon) and the codegraph probe (HEAD moved after realize)
**When** the verify sets `TMPDIR` for its children by the preflight's rule, holds a lock for its run, drops pixi's task banners from a red row's tail, and runs `platform-ci-local-test` for kubernetes-helm; the translator tests keep a journal per test; and the how-to has the operator re-sync the kit after committing the realize journal
**Then** a second verify started while one runs exits 3 and touches no worktree; every child of a verify sees a `TMPDIR` on disk; a red row's tail ends with the command's own output
**And** the translator module passes under `-n 4 --dist loadgroup` with pytest 9.2.0, and the herald live lane passes in a nested verify worktree with `TMPDIR` on disk
