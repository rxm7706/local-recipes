---
title: 'pyforge-atlas — Retrospective (2026-12-03: Epics 49 to 56, the deferral burn-down, and the atlas changes of steward Epic 159)'
project: pyforge-atlas
created: '2026-12-03'
updated: '2026-12-03'
epics: [49, 50, 51, 52, 53, 54, 55, 56]
date: '2026-12-03'
verdict: accepted-with-open-items
criteria: declared
headless: false
scope: 'Everything atlas landed since retro-pyforge-atlas-2026-11-12: Epics 49 to 56 (Stories 49.1, 50.1, 51.1, 52.1, 53.1 to 53.3, 54.1, 55.1, 56.1 and 56.2); the other stations'' stories that edited the atlas package, skill or ledger (doctor 59.4 and 61.1; steward 134.4, 136.4, 136.6, 136.8, 136.9 to 136.11, 142.1 and 149.1; scribe 42.2); and the atlas changes of steward Epic 159 on branch epic-159-decouple-2026-12-03 (31a395654c), which moved the package pyproject.toml to 2026-12-03. Written by hand from the evidence. This is the code->retro retrospective the chain-currency sweep owes.'
evidence:
  - 'range f3b1c2f384..a73034dc8c (the commit that added the 2026-11-12 retro, through this branch HEAD): 22 commits on origin/main and 1 on the branch touch src/shared/packages/pyforge-atlas; package churn 114 files, +2942 -414 (src/ 45 files, +898 -262)'
  - 'landings: 5e3456f76e (49.1), 8e98fc3f8f (50.1), 9e582f10d7 (51.1), 080f89c4df (52.1, PR #2385), 17b0947509 (53.1 to 53.3), ce2ca7f9cb (54.1), c41c199d2b (55.1), 3bc0160e1d (56.1 and 56.2, PR #2460)'
  - 'planning-artifacts/sprint-status-ledger.yaml lines 169, 173-182 and 280-297; epics.md lines 3475-3571 and 3814-3956; the story specs spec-49-1 to spec-56-2'
  - 'planning-artifacts/deferred-work-ledger.md at f3b1c2f384 and in the working tree, counted by a scratch parser over each DW heading''s status line'
  - '_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md (frontmatter, line 422) and .memlog.md lines 1180-1204'
  - 'docs/dreams/pyforge-steward.md, the three Operator rulings sections of 2026-12-03 (lines 9199-9344)'
  - 'docs/foundry/capability-ledger.yaml (the 73 atlas rows, compared with f3b1c2f384); src/platform/config/flags.json line 9'
  - 'gh run list --workflow kedro-viz-publish.yml (20 runs, 2026-10-24 to 2026-11-30) and the logs of runs 45117295392 and 46359204557'
  - 'pixi run --frozen -e pyforge-atlas pytest, no coverage and no cache (2026-12-03): package half unit and meta exit 0, 3052 passed and 17 skipped; live half unit and meta exit 1, 377 passed and 2 failed; live half quartet segment exit 1, 24 passed and 79 errors; tests/packaging exit 1, 142 passed and 79 errors'
---

# pyforge-atlas — Retrospective, Epics 49 to 56 and the Epic 159 atlas changes (2026-12-03)

## Epic summary

- **Window:** 2026-11-12 to 2026-12-03. The 2026-11-12 retro covered Epics 41 and 46 to 48 up to `f3b1c2f384`; the
  cutover-readiness change landed on main through `dca04bd9e9` on 2026-11-13, with its ledger close `c3a3c1e590`.
- **Epics:** 49 (*The boards' static pages wear the site's theme*, ATLAS-CAP-63), 50 (*A host that keeps failing costs a run
  a bounded time*, ATLAS-CAP-64, ATLAS-CAP-65, AD-13), 51 (*A stopped refresh starts where the last one ended*, same), 52 (*The
  review's atlas defects are reproduced, then fixed*, ATLAS-CAP-13, ATLAS-CAP-55, ATLAS-CAP-65, ATLAS-CAP-66, ATLAS-CAP-73), 53 (*Atlas's rows a
  lapsed blocker held close*, ATLAS-CAP-43, ATLAS-CAP-54, ATLAS-CAP-55, ATLAS-CAP-73), 54 (exit codes held to the declared domain;
  `spec-pyforge-steward:STEWRD-CAP-184`, STEWRD-CAP-69), 55 (EGM sample finding S60), 56 (*The deferral burn-down closes what is done
  and fixes what is small*). Source: `epics.md` lines 3475-3571 and 3814-3956.
- **Stories:** eleven, all `done` in the tracked ledger (`sprint-status-ledger.yaml` lines 169 and 173-182); the eight
  epic keys are `done` (lines 280-297).

| Epic | Stories, landing | Verdict |
|---|---|---|
| 49 | 49.1 (`92afd0a4f1`, with herald 53.1/53.2 and steward 130.1/130.2; merge `5e3456f76e`, 2026-11-22) | accepted |
| 50 | 50.1 (`491b8f71d7`, `1d82be274c`; merge `8e98fc3f8f`, 2026-11-22) | accepted |
| 51 | 51.1 (`7479dba5c2`; merge `9e582f10d7`, 2026-11-22) | accepted |
| 52 | 52.1 (`338285501e`; merge `080f89c4df`, PR #2385, 2026-11-25) | accepted; closes `DW-atlas-review-2026-11-24-1` |
| 53 | 53.1 to 53.3 (`7a323dc44a`; merge `17b0947509`, 2026-11-25) | accepted; closes `DW-atlas-46-1-1`, `-46-1-6`, `-46-1-7`, `DW-E2-3` |
| 54 | 54.1 (`a2741bf4be`, `deb12951c7`; merge `ce2ca7f9cb`, 2026-11-26) | accepted |
| 55 | 55.1 (`1064901bfe`; merge `c41c199d2b`, 2026-11-28) | accepted |
| 56 | 56.1, 56.2 (`fcfff17244` to `d4f1acc9f4`, eight commits; merge `3bc0160e1d`, PR #2460, 2026-11-29) | accepted-with-open-items (Finding 5) |

- **Other stations' edits to atlas:** doctor 59.4 (`1c78b6e569`, `README.md`); doctor 61.1 (`3635e9fda6`, `README.md`,
  the catalog-config skill, `PARITY_NOTES.md`; it also wrote `DW-atlas-review-2026-11-24-1` and `-2`); steward 134.4
  (`74f0daa9ba`, `AGENTS.md`); steward 136.4 (`dbfcacacb9`, a meta-test); steward 136.6 and 136.8 (`a23007b20d`,
  `wasm/build.py`, `wasm/README.md`; the seven gate tasks moved to `-e pyforge-atlas`); steward 136.9 to 136.11
  (`860a7b2017`, the atlas skill); steward 142.1 (`a2741bf4be`, the `atlas` exit-code domain); steward 149.1
  (`73aa5c3c40`, the package `pixi.toml`); scribe 42.2 (2026-11-30, eight ledger rows).
- **This branch (steward Epic 159, `31a395654c`):** the `pyarrow` floor is `>=25.0.0` in the package `pixi.toml:56`
  and `pyproject.toml:36` (steward ruling 5, `docs/dreams/pyforge-steward.md:9209`); the Kedro prototype's four tasks
  and `test-packaging` moved from `[feature.local-recipes.tasks.*]` to `[feature.pyforge-atlas.tasks.*]` (rulings 8
  and 12, lines 9283 and 9292); the `pyforge-atlas` environment joined `solve-group = "estate"` (ruling 4, line 9207,
  declined a split at atlas); `dashboard/scan_submit.py` and the identity inventory script no longer name the
  `local-recipes` environment. `pixi.lock` resolves `pyarrow-25.0.0` for `pyforge-atlas` on linux-64. The Dream
  foresaw this retro: the floor change "dates atlas's chain forward" (line 9224).
- **Evidence inventory.** Available: the story specs, the commits, the ledgers, the memlog, the Pages workflow runs and
  their logs, and the test runs of today. Missing: build session logs, and an Auto Run Result in any of the eleven
  specs. Each spec records its review in a dated section or its Spec Change Log instead, except 49.1, whose review is
  recorded only in its commit body (`92afd0a4f1`: "Independent review findings fixed in the change").

## Findings

Each finding carries its source and two dispositions: this instance (fix now / defer / accept / carried), and what
prevents the next one.

### Spec-to-implementation reconciliation

1. **One capability text moved; the rest of the window realized shipped capabilities.** Source: `SPEC.md:422`
   (ATLAS-CAP-63 amended and shipped 2026-11-22, Story 49.1); the frontmatter `updated: "2026-11-25"` (Story 53.1 moved two
   live companions into the Spec folder and re-pointed ATLAS-CAP-43, ATLAS-CAP-54 and ATLAS-CAP-55 through the memlog and a render,
   memlog lines 1188-1189). Stories 50.1, 51.1, 52.1 and 54.1 say "realized, no text change" in their memlog lines
   (1180-1186, 1191); Epic 56 states "No capability text moves" (`epics.md:3918`); the Epic 159 line (1204) says the
   same. *Instance:* accept. *Prevention:* none.
2. **The run budget held on the hosted runner, and GitLab named its limit.** Source: `kedro-viz-publish.yml` runs.
   The six runs from 2026-11-02 to 2026-11-22 09:16 were cancelled (`41365016840` to `45006729181`); each of the
   eight runs since the 50.1 merge succeeded (`45019765201` to `46359204557`). In run `46359204557` (the 2026-11-30
   schedule) GitLab finished 64 of 407 projects and stopped on HTTP 429 after 361 s of failed requests (budget 300 s);
   the host said `RateLimit-Name=unauthenticated_traffic_per_ip`. Run `45117295392` (2026-11-23) stopped the same way
   (340 s). This answers the open line of spec-51-1 § Verification: the limit is per address and unauthenticated.
   *Instance:* accept. The boards stay public-only with no credential, and 51.1 asks the stalest projects first, so
   later runs reach the rest. *Prevention:* none.
3. **The prototype's draw.io export is skipped in its new environment, and its README still promises it.** Source:
   ruling 8 (`docs/dreams/pyforge-steward.md:9283`: `graphviz2drawio` "exists in no slim environment"); `pixi.toml`
   declares `graphviz2drawio` only in `[feature.local-recipes.dependencies]`; `pixi.lock`'s `pyforge-atlas` linux-64
   list holds `graphviz-14.1.2` and `python-graphviz-0.21` and no `graphviz2drawio`;
   `tools/regenerate_from_atlas.py:184-189` then prints "graphviz2drawio unavailable" and skips `dag.drawio`. The
   prototype `README.md:23` and `:75` still say the task renders `docs/dag.drawio`. The task was not run here (it
   rewrites tracked files). *Instance:* defer (action 3). *Prevention:* none.

### Story boundaries (diff-scope review, inline)

4. **Steward Epic 159 reds atlas's live-tree half on this branch, in two places.** The commit body of `31a395654c`
   says doctor's and steward's task-table readers were fixed; two atlas-side readers were not.
   - `tests/unit/test_vizro_static_boards.py:459` reads `features["local-recipes"]["tasks"]`. At HEAD `pixi.toml`
     holds no `[feature.local-recipes.tasks.*]` table (0, against 107 on `origin/main`), so the test raises
     `KeyError: 'tasks'`. Reproduced alone today.
   - `tests/packaging/test_ot_handoffs.py:128` patches and `:157` asserts `identity.DEFAULT_GH`, which the same
     commit removed from `scripts/conda-forge-packaging-inventory-operations_ot_identity.py` (`gh` now comes
     from `PATH`). Every test in the file errors: 79 errors. This file runs in the third segment of
     `pyforge-atlas-live-test`, in the moved `test-packaging` task, and in `pyforge-station-tests.yml` (lines 299, 578
     and 618).

   *Instance:* fix on this branch before it merges (action 1). *Prevention:* a change that removes a task table or a
   module constant searches every reader in the tree, tests included, and runs the live half of each station whose
   files it moves (AGENTS.md § Pre-PR checklist, item 1).
5. **The burn-down closed rows faster than its evidence.** Source: 49 rows carry a resolution dated 2026-11-29 by
   Stories 56.1 and 56.2. The independent audit of PR #2460 (`6ede74dcbb`, `d4f1acc9f4`) reverted three fixes and
   reopened their rows (`DW-13-5-1`, `DW-12-2-5`, `DW-12-2-6`), completed five, and added failing-first tests to six
   (spec-56-2 § Spec Change Log, last entry). It also reopened three review-budget rows closed as obsolete on later
   commits alone (`DW-10-5-9`, `DW-10-6-4`, `DW-13-3-7`; spec-56-1 § Spec Change Log). Doctor 77.2's hunk-survival
   replay then found fifteen rows still `resolved` on hunks `6ede74dcbb` reverted (`DW-atlas-hunk-survival-2026-11-30-1`,
   `deferred-work-ledger.md:5619`, open, medium). Scribe 42.2 wrote three more open minors
   (`DW-atlas-audit-2026-11-29-3`, `-6`, `-7`, lines 5562, 5597 and 5608). *Instance:* carried; each is an open row
   with a fix. *Prevention:* a closure line names the commit and the path:line that fixes the row at HEAD, as the
   hunk-survival row asks.

### Verification gaps

6. **Three gaps the 2026-11-12 retro named are still open and tracked nowhere.** Source:
   - `DW-atlas-47-1-1` is cited by `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/contract.md:352` and `:400`, but no ledger heading holds
     it; `DW-atlas-41-2-1` is missing too (spec-48-4 lines 197-199 hand both to a closer that never wrote them).
   - `tests/meta/test_catalog_contract.py:268-273` still accepts a gate-table row for a task that runs no pytest;
     `gate-contract.md:41` keeps the `kedro-test` alias row.
   - The four member-root resolvers remain (`query_plane_boot.py:81`, `dashboard/identity_gist.py:204`,
     `dashboard/data.py:127`, `admission.py:328`). Stories 53.3 and 54.1 edited `admission.py` (`7a323dc44a`,
     `deb12951c7`) but not `_resolve_base`.

   *Instance:* defer (action 2). *Prevention:* a retro's proposed actions become ledger rows when the retro lands.

### Aggregate views

7. **Reproduce first held where the epic required it.** Source: spec-52-1 § Spec Change Log (each of six defects
   failed as a test on the unchanged tree; none closed as not a defect; a second review found one residue on defect 6,
   fixed with a test that failed first); spec-53-3 § Spec Change Log (135 citations in 71 files; the AST with
   docstrings stripped equals HEAD except Story 53.2's three files); spec-50-1 and spec-51-1 § Review record (pass with
   fixes); spec-54-1 § Review (fourteen findings applied). *Instance:* accept. *Prevention:* none.
8. **Size and shape.** The largest change by files is `7a323dc44a` (53.1 to 53.3, 76 package files, +245 -153, mostly
   comments); the largest by lines is `491b8f71d7` (50.1, +780 -58). The deferred-work ledger went from 289 rows (151
   open) to 299 rows (101 open): 54 rows closed in the window, ten new rows (four open). *Instance:* accept.

## Behavior verification

All runs 2026-12-03, `pixi run --frozen -e pyforge-atlas pytest` with `PYTHONPATH` as the tasks set it, without
`--cov` and the pytest cache, so nothing was written into the worktree.

- Package half, unit and meta (`-m "not slow and not live_tree"`): exit 0, 3052 passed, 17 skipped.
- Live half, unit and meta (`-m "live_tree and not slow"`): exit 1, 377 passed, 2 failed. One is Finding 4
  (`test_the_pixi_task_runs_the_tool_in_pyforge_atlas`). The other, `test_conda_forge_expert_not_replaced`, fires on
  uncommitted conda-forge-expert files of a concurrent session in this worktree (`validate_recipe.py`, two CFE tests,
  `.agents/mcp/conda_forge_server.py`); it is not atlas code and clears when those land in a `retro(cfe):` commit.
- Live half, quartet segment (`tests/packaging/test_ot_handoffs.py scripts/tests`): exit 1, 24 passed, 79
  errors (Finding 4).
- `pytest tests/packaging` in `-e pyforge-atlas` (the moved `test-packaging`): exit 1, 142 passed, 79 errors, all in
  `test_ot_handoffs.py`.
- Not exercised: the integration segments of both halves, the coverage gate, the regenerate task, and a live public
  fetch. The Pages workflow runs of Finding 2 stand in for the last.

## Previous-retro follow-through

`retro-pyforge-atlas-2026-11-12.md` left five proposed actions, none tracked as a ledger row:

- 1 (write `DW-atlas-47-1-1` and `DW-atlas-41-2-1`): not done (Finding 6).
- 2 (the gate-table row whose task runs no pytest): not done (Finding 6).
- 3 (fold the four member-root resolvers): not done (Finding 6).
- 4 (`--frozen` acceptance commands; a closer's `files_owned`): marshal's; no evidence read.
- 5 (a dated Build line per story): not in that form. The eleven specs record a dated review section or Spec Change
  Log line instead; 49.1 records its review only in its commit.

From `retro-pyforge-atlas-2026-10-25.md`: `DW-atlas-retro-2026-10-15-4` resolved 2026-11-29 (`detectors.yml` runs
`pyforge-deps-test`); `-5` resolved the same day but is one of the fifteen rows of the hunk-survival row; `-3`, `-6`
and `-7` stay open; `DW-atlas-36-1-1` stays open; Story 36.3 stays `blocked` (ledger line 133).

## Strategy convergence

- **Spec.** The window's work stays inside `spec-pyforge-atlas`: fixes and chores under shipped capabilities, with
  ATLAS-CAP-63 the one text amended (Finding 1). The Spec reads `status: ready`, `updated: "2026-11-25"`. Epic 159 moves no
  atlas capability (memlog line 1204).
- **Unifying strategy.** Atlas stays the one DuckDB plane (`spec-pyforge-unifying-strategy:UNIFY-CAP-19`). ATLAS-CAP-68, the
  estate source, still waits on a steward export through `pyforge.core.station_port` (Story 36.3 `blocked`), so atlas
  still reads no platform OLTP.
- **Cutover.** The 73 atlas rows of `docs/foundry/capability-ledger.yaml` are unchanged since `f3b1c2f384`: 50
  `rebuild` (`planned`), 18 `retire`, 4 `A-only` (ATLAS-CAP-7, ATLAS-CAP-58, ATLAS-CAP-59, ATLAS-CAP-60), 1 `B-only` (ATLAS-CAP-68, "never built").
  `pyforge.cutover_root` defaults to `local-recipes` (`flags.json:9`). Nothing of atlas crossed to B in the window.
- **Environment.** After Epic 159, atlas's environment solves with the estate group at the group's `pyarrow` floor,
  and no tracked task runs atlas work in `local-recipes`. The split at atlas was declined (ruling 4).

## Action items

All proposed; none is applied by this retrospective.

| # | Action | Owner | Kind |
|---|---|---|---|
| 1 | On this branch, before it merges: make `test_vizro_static_boards.py:459` read the `local-recipes` task table with a default (or assert the task sits in no feature but `pyforge-atlas`), and move `test_ot_handoffs.py:128` and `:157` off `DEFAULT_GH` to what `gh_bin()` now reads (`shutil.which`). Then run both atlas halves. | steward (Epic 159 landing, in atlas's test files) | remediation |
| 2 | Write ledger rows for the gaps of Finding 6: `DW-atlas-47-1-1` (open), `DW-atlas-41-2-1` (resolved, at `test_live_sources_one_chain_fr_arrows.py:179` in doctor), the no-pytest gate-table row, and the four member-root resolvers. | atlas | spec reconciliation |
| 3 | Make the prototype `README.md:23`, `:69` and `:75` say that `regenerate-kedro-viz-proto` in `-e pyforge-atlas` writes the SVGs and skips `docs/dag.drawio` (ruling 8). | atlas | remediation |

Carried, already rows: `DW-atlas-hunk-survival-2026-11-30-1`, `DW-atlas-audit-2026-11-29-3`, `-6` and `-7`,
`DW-atlas-egm-2026-11-1`, `DW-13-5-1`, `DW-12-2-5`, `DW-12-2-6`, `DW-atlas-36-1-1`.

## Acceptance verdict

**Epics 49 to 56: accepted-with-open-items.** All eleven stories are `done` in the tracked ledger, the package half
passes today, and the open items are tracked rows (Finding 5) plus actions 2 and 3. No finding blocks these epics.

**The atlas changes of steward Epic 159 are not accepted yet.** At HEAD `a73034dc8c` atlas's live-tree half exits 1 on
two readers the change broke (Finding 4). Action 1 clears it on the branch.

## Open questions

- None beyond action 1's owner. Ruling 17 (one PR, `docs/dreams/pyforge-steward.md:9322`) points to this branch.

## Assumptions

- Written by hand, as the 2026-10-25 retro was; the `bmad-retrospective` skill was not run, and no Tier-3 file or
  ledger key was written. The `epic-49-retrospective` to `epic-56-retrospective` keys stay `optional`; they move only
  through the Tier-3 feed and `sprint-ledger-sync`.
- Row counts come from a scratch parser over each `##` and `###` DW heading's `status:` line, at `f3b1c2f384` and in
  the working tree.
- The worktree is shared with a concurrent session; at the time of reading it held uncommitted changes to `pixi.toml`,
  conda-forge-expert files, and steward and herald tests. Claims about HEAD use `git grep` at HEAD.
- No conda-forge-expert retro is due from atlas: no atlas story in the window touched `recipes/` or the
  conda-forge-expert directories. The branch's own CFE change carries `b467083fb3` (`retro(cfe):`).
