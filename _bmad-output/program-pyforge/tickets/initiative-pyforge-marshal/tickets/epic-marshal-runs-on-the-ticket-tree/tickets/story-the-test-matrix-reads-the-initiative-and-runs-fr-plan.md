---
title: '139.16: the test matrix reads the initiative and runs from scripts'
type: chore
ticket: 16
created: '2026-12-12'
status: done
story: 139-16-the-test-matrix-reads-the-initiative-and-runs-from-scripts
spec: spec-pyforge-testing-charter
difficulty: 'medium'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["scripts/bmad_tea_playwright.py", "_bmad/scripts/bmad_tea_playwright.py", "scripts/tea_playwright_check.py", "tests/scripts/test_tea_playwright_check.py", "pixi.toml", "docs/how-to/pixi-tasks.md", "src/shared/packages/pyforge-marshal/tests/meta/test_tea_architecture_generator.py", "src/shared/packages/pyforge-marshal/tests/meta/test_tea_architecture_drift.py", "docs/governance/bmad-estate-scripts.toml", "scripts/lint_types.py", "tests/scripts/test_lint_types_gate.py", "src/shared/packages/pyforge-steward/tests/meta/test_lint_types_bmad_scripts.py", "docs/reference/test-charter.md", ".claude/memory/feedback/regenerate-the-tea-matrix-after-each-story-edit.md", ".claude/memory/feedback/pre-run-slow-to-find-lanes-before-a-full-preflight.md", ".claude/memory/hubs/chain-planning.md", ".github/workflows/pyforge-station-tests.yml", "src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py", "docs/reference/github-workflows.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
  - src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py
  - .agents/skills/bmad/scripts/startup_check.py
warnings: []
deferred:
  - summary: >-
      The TEA generator left the ruff gate when it moved: lint-types lints only the estate scripts listed in
      _bmad/scripts/, and nothing lints scripts/.
    evidence: |-
      `scripts/lint_types.py` bmad_scripts() reads docs/governance/bmad-estate-scripts.toml, which lists no script
      since marshal 139.16; no ruff verb names scripts/. The moved file passes ruff check and ruff format --check
      with pyforge-marshal's [tool.ruff] when run by hand (2026-12-12), so nothing is red today.
      The separate review of Story 139.16 (2026-12-12) found the same gap from the other side: `scripts/tea_playwright_check.py`
      has five E402 findings, at lines 19 to 23 (the imports that follow `DETECTOR = {"scope": "repo"}` at line 17),
      and no gate runs ruff on it. Owner: steward.
    location: >-
      scripts/lint_types.py:140
    severity: minor
  - summary: >-
      Marshal's policy still names _bmad/scripts/bmad_tea_playwright.py in the write boundaries of Epics 31 and 86.
    evidence: |-
      `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/marshal-policy.toml` lines 292 and 814; the
      file is marshal Story 139.8's surface on this wave, so this lane did not touch it. The generator now sits at
      `scripts/bmad_tea_playwright.py`.
    location: >-
      _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/marshal-policy.toml:292
    severity: minor
  - summary: >-
      The estate's knowledge page still quotes the old generator path, and regenerating the page alone does not clear it.
    evidence: |-
      2026-12-12, the separate review of Story 139.16. `docs/reference/bmad-estate-llms-full.md` is generated; its line 293
      (the review wrote line 282, which is blank) quotes `_bmad/scripts/bmad_tea_playwright.py` from row 6 of
      `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/adoption-register.md`
      (line 19). Fix the register row first, then regenerate the page. Owner: steward.
    location: docs/reference/bmad-estate-llms-full.md:293
    severity: low
  - summary: >-
      `--check` of the TEA generator passes a matrix that holds a row for a ticket the initiative no longer has, and a
      matrix whose `source_fingerprint` is stale.
    evidence: |-
      2026-12-12, the separate review of Story 139.16. `check_station` (line 653 of `scripts/bmad_tea_playwright.py`)
      reads the matrix's story ids and fails only on the ids that the initiative holds and the matrix lacks (lines 704 to
      706); the `source_fingerprint` that `generate` writes (line 454) is never compared. The capability is
      spec-pyforge-testing-charter:CAP-5, "Test architecture stays current as stories land". The review names no owner
      Story; it is marshal's.
    location: scripts/bmad_tea_playwright.py:653
    severity: low
  - summary: >-
      A story file with no `id` whose plan names it by file stem gets no surface links, and its surface is outside the
      source fingerprint.
    evidence: |-
      2026-12-12, the separate review of Story 139.16 (the re-review). In `scripts/bmad_tea_playwright.py` lines 291 to
      306, a story file enters `stems` and `story_surface` only when it has an `id` (lines 292 to 295), so a plan whose
      `ticket` is that file's stem joins to nothing. `_bmad/method/scripts/tickets.py` writes `ticket: <stem>` only for a
      ticket with no id (line 3122). Latent: the tracked store holds no ticket without an id. The review's row is
      against this Story.
    location: scripts/bmad_tea_playwright.py:291
    severity: low
---

<intent-contract>

## Intent

**Problem:** the test-architecture generator, `_bmad/scripts/bmad_tea_playwright.py`, reads each station's `epics.md`
under `_bmad-output/projects/pyforge-<station>/planning-artifacts/` and writes `test-architecture.md` there. After the
conversion that folder is gone (every station's live render fails: marshal's three TEA smoke tests are red on the
start tree), and v7 setup deletes any file under `_bmad/scripts/` it does not ship: the bmad skill's own startup check
reads `_bmad/scripts/` as `stale` because of this one file and offers a bare `bmad setup` on every `/bmad` session.

**Approach:** the generator moves to `scripts/bmad_tea_playwright.py` (`git mv`, so its history follows). It reads a
station's tickets from its initiative through `pyforge.core.ticket_tree.read_statuses`, the folder from
`pyforge.core.planning_store`, each ticket's declared surface from its story file's frontmatter and else from its
plan's (operator ruling 2026-12-07 (ag)), and writes `test-architecture.md` into the initiative folder. A test file a
ticket's surface names is linked to the ticket, beside the name rule of Story 127.1. `--project pyforge-<station>`,
`--all` and `--check` keep their meaning; `--all` covers the eight stations and then the guild initiative, which gets
no matrix while it holds no ticket. The registry wrapper `scripts/tea_playwright_check.py` runs the generator beside
it; its test runs on a kit-built store. The estate's list of its own scripts in `_bmad/scripts/` loses its one row.
The tests come first, red.

Ledger key: `139-16-the-test-matrix-reads-the-initiative-and-runs-from-scripts`. Type / Effort / Deps: chore / M /
S-139.1 and S-139.3 (built, under review; in the provisional base `b04c01cc82`), steward:S-164.2 (done). Flag: none
(a chore).

### Readings this Story makes

1. **`read_statuses`, not `status`, reads the tickets.** The Story's When names `pyforge.core.ticket_tree.status`.
   That call runs `_bmad/method/scripts/tickets.py` through `uv`. `pyforge-marshal`, where marshal's two TEA
   meta-test modules run, carries no `uv` (no `.pixi/envs/pyforge-marshal/bin/uv`), so `status` cannot run there;
   `pyforge-ci`, where `tests/scripts/test_tea_playwright_check.py` runs, carries `uv` (0.13.10) only as a
   dependency of the `bmad-method` package, not by a declaration of its own. And the call took 3.4 s (atlas) to
   8.9 s (steward) per initiative here, about 40 s for `--all` and as much again for `--check` (the old render took
   0.27 s for all eight, Story 127.1). `read_statuses` is the same reading without a process: one row per ticket with
   the script's reference, title and status, held equal to the script's `status` for every ticket of every initiative
   by `test_ticket_tree_reads_the_tracked_store.py` (Story 139.1); `pyforge.core.ticket_tree`'s docstring names it
   for callers that have neither `uv` nor an installed `pyforge-core`. All nine initiatives read in 1.8 s. TEST-CAP-2's
   amended text names the module, not the call. *For the lead:* accept the reading, or rule that the generator must
   run the script.
2. **What the reader does not carry, the generator reads itself.** `TicketRow` has no epic title, no story file or
   plan path and no surface. The generator reads the initiative's `tickets/tickets.toml` `[[epic]]` table (id, folder,
   title) and, in each epic's `tickets/` folder, the frontmatter of story files (`type` story, spike or bug, by `id`)
   and plans (by `ticket`, an entry id or a story file's stem, as `tickets.py` joins a plan). It decides no status and
   no reference: those stay the reader's. Of 2,207 story files and plans on the start tree, 472 declare a surface
   (437 plans as a block list, 31 plans and 4 story files as a flow list); the reader takes both forms, quoted or bare items, and a
   trailing comment. *For the lead:* a later core Story could give `TicketRow` the story file and plan paths, and the
   generator would then drop its own join.
3. **What the surface is read for.** TEST-CAP-2's amendment says the generator reads the surface; it does not say for
   what. This plan's reading: a surface entry that is the repository path of a test file in the station's inventory
   links the ticket to that file in both tables (a folder or a glob entry links nothing), and the surface feeds the
   source fingerprint. On this branch's tree the name rule links 8 of the eight stations' 1,129 test files; with the
   surfaces, 412 are linked.
4. **The guild.** `--all` iterates the eight stations of `pyforge.core.roster`, then each initiative of
   `planning_store.initiatives()` that is no station (the guild's). An initiative that is no station and holds no
   ticket is skipped with a line on stdout (`skipped guild: holds no story, so no matrix`) and `--check` passes it
   (`OK guild: holds no story, no matrix`); once it holds one it gets a matrix. A station that holds no ticket is still
   refused, as before (no placeholder document).
5. **The generator's version is 3.0.0.** Its source changed from `epics.md` to the ticket tree and the document gains a
   `Source` line; marshal's two pins of `2.1.0` are restated.
6. **The matrices are regenerated by the lead.** The eight `test-architecture.md` files sit under `_bmad-output/`, which
   this lane does not commit on the provisional base. The command is `pixi run --frozen -e pyforge-guild
   tea-playwright-all`, then `pixi run --frozen -e pyforge-guild tea-playwright-check` exits 0. Until then
   `tea-playwright-check` names steward's six tickets 15.5 to 15.10, which the old parser never read from steward's
   `epics.md` and the matrix never held.
7. **The bare `bmad setup` offer.** The `bmad` skill's `startup_check.local_blockers` reports `stale_shared_scripts`
   when `_bmad/scripts/` differs from the shared scripts setup ships. On the start tree the one difference is
   `bmad_tea_playwright.py`; after the move the skill's own `setup.tree_state` reads `current` (probe below), so the
   offer is gone. No harness session was started.
8. **The trigger map.** Marshal's two TEA meta-test modules hand the repository root to the generator, which now
   reads `_bmad-output/program-pyforge/`; steward's trigger-map declaration for them (`TEA_GENERATOR`) names the
   store in place of the planning folders and `_bmad/`, and the station workflow's marshal live filter and its
   `on.pull_request` and `on.push` paths gain the store, one line each in list order. With the declaration and
   without the workflow lines the meta test reds on marshal_live; with both its failures are the start tree's four.
   *For the lead:* the fix lane repairing `core_paths` may add the same `on.*.paths` line.

### Living CAP citations

- spec-pyforge-testing-charter:TEST-CAP-2 (amended 2026-12-06 and 2026-12-07): this Story builds both dated clauses.
- spec-pyforge-testing-charter:TEST-CAP-5 (realized): `--check` holds every ticket of the initiative in its matrix.
- spec-pyforge-testing-charter:TEST-CAP-8 and spec-pyforge-core:CORE-CAP-16, CORE-CAP-17 (Stories 139.3 and 139.1): the kit-built
  stores and the reader. FR-129 follows. No AD moves.

## Boundaries & Constraints

**Always:**
- Write each test first and show it red, on the untouched generator, with its rule removed, or on a planted input.
- Reach the store through `pyforge.core.planning_store`; build every fixture store with the kit's `ticket_store`.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never edit a `SPEC.md`, a memlog, a ledger, a `tickets.toml`, `epics.md`, a Dream or the spec-surface baseline;
  never commit a file under `_bmad-output/` but this plan.
- Never change `pyforge-core`, the testing kit, the `core_paths` and `testing_kit_live_paths` lists of the station
  workflow or their trigger-map declarations (Story 139.1's fix lane and Story 139.23).
- Never run setup, a harness session, `pr-preflight` or `detectors-ci`.

## Acceptance Criteria

**Given** the generator is `_bmad/scripts/bmad_tea_playwright.py`, on the charter's surface, and
`scripts/tea_playwright_check.py`, on marshal's; it reads each station's `epics.md` and writes
`planning-artifacts/test-architecture.md`; v7 setup deletes it with every file under `_bmad/scripts/` that it does
not ship
**When** the generator lives at `scripts/bmad_tea_playwright.py`, reads a station's stories through
`pyforge.core.ticket_tree` and each story's declared surface from its story file's frontmatter, or from its plan's
where the story file declares none, and writes `test-architecture.md` into the station's initiative folder;
`--project pyforge-<station>`, `--all` and `--check` keep their meaning
**Then** `python scripts/bmad_tea_playwright.py --all --check` exits 0 after one `--all` run on the converted tree;
every story reference of each station's initiative appears in its matrix, and the generator writes no matrix for the
guild initiative while it holds no story; a document holding the token `TBD` is a failed run;
`tests/scripts/test_tea_playwright_check.py` exits 0 on a kit-built store
**And** the charter's `surface:` names the new path (the lead's render); every caller of the old path is re-pointed
(`git grep -n '_bmad/scripts/bmad_tea_playwright' -- . ':!archive' ':!docs/dreams'` names only dated records);
`scripts-lib-test` and `lint-types` exit 0

**Commands (each verdict read from its exit code):**

- `pixi run --frozen -e pyforge-guild python scripts/bmad_tea_playwright.py --all`, then `... --all --check` (exit 0),
  then `git checkout` of the eight regenerated matrices (the lead's commit).
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_tea_playwright_check.py -q -p no:cacheprovider`
- `pixi run --frozen -e pyforge-marshal pytest src/shared/packages/pyforge-marshal/tests/meta/test_tea_architecture_generator.py src/shared/packages/pyforge-marshal/tests/meta/test_tea_architecture_drift.py -q`
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_planning_store_has_one_resolver.py -q`
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test`, `pyforge-marshal-live-test`;
  `pixi run --frozen -e pyforge-testing-kit pyforge-testing-kit-test`; `pixi run --frozen -e pyforge-guild
  scripts-lib-test` and `lint-types`.

</intent-contract>

## Binding

- Capability: spec-pyforge-testing-charter:TEST-CAP-2 (amended 2026-12-06 and 2026-12-07); TEST-CAP-5 realized; FR-129
  follows; no AD moves.
- Epic: marshal Epic 139, built attended on the wave 2 branch (operator ruling 2026-12-06 (m)); this lane's branch is
  `v7-w2-marshal-d`, cut from the provisional base `b04c01cc82`.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', as the lead session reads it for a converted tree.
- Spec surface, ledger, `done`: the lead session's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

Built on `v7-w2-marshal-d` from the provisional base `b04c01cc82` (2026-12-12).

**Commits** (each one concern; the plan's own two and its `in-review` move apart):
`6beb0a31a9` the generator leaves `_bmad/scripts/` (a `git mv`, unchanged; the estate list's row, the lint gate's
docstring and its two live-tree tests); `66915527d5` the generator reads the initiative, and marshal's two meta-test
modules; `5fdf897b16` the check wrapper and its kit-built test; `ffed0a3448` the `tea-playwright-all` task;
`34b184b2ec` the regenerated `docs/how-to/pixi-tasks.md`; `063506e793` `docs/reference/test-charter.md`;
`ede6d921f7` the team memory's three lines; `39c8c402fc` the trigger map's declaration and the station workflow's
three lines; `6163498304` the regenerated `docs/reference/github-workflows.md`. Both generator runs left
`docs/map.yaml`'s stamp out.

**The Story's Then, on the converted tree:** `pixi run --frozen -e pyforge-guild python scripts/bmad_tea_playwright.py
--all` exit 0 (eight matrices written: herald 212 tickets, marshal 615, atlas 182, warden 103, mason 155, doctor 243,
scribe 103, steward 660; `skipped guild: holds no story, so no matrix`), then `... --all --check` exit 0 (eight `OK`
lines and `OK guild: holds no story, no matrix`). A second `--all` rewrote every matrix byte-identical. An independent
read (`ticket_tree.read_statuses` against each matrix's first column) found no ticket missing and no extra row in any
of the eight, no `TBD`, and no guild matrix. The eight matrices were then restored with `git checkout`: the lead
regenerates them (`pixi run --frozen -e pyforge-guild tea-playwright-all`); until then `tea-playwright-check` exits 1
on steward's 15.5 to 15.10 only, as on the start tree.

**Red first** (logs in the lane's scratch `redfirst/`): marshal's restated modules against the moved, unchanged
generator: 27 failed, 3 passed; against the new one: 30 passed. Six mutants of the new generator each red the case
that holds their rule (surface precedence reversed, surface links removed, surface out of the fingerprint, block
lists unread, the guild refused, the document in the old folder). The wrapper's test against the old wrapper: 5
failed, 1 passed; new: 6 passed. The two lint-gate tests against the unmoved tree: each 1 failed; after the move,
passed. The trigger map with the declaration and without the workflow lines: `marshal_live` reads the store and does
not fire; with them, the start tree's four failures only.

**The bar** (start tree, then this branch; each verdict from its exit code):
- `pyforge-marshal-test` package half: start 7 failed of 14,109 (all `test_dispatch_cfe_commit.py`, marshal Story
  139.21's), end the same 7; the second package segment 27 passed, 4 skipped, both runs.
- `pyforge-marshal-live-test`: start 86 failed, 31 errors of 530; end 83 failed, 31 errors of 542. Repaired: the three
  TEA live smokes (`test_fleet_smoke_all_eight_paths_exist_without_tbd`,
  `test_herald_marshal_dry_run_regenerable_without_tbd[pyforge-herald]` and `[pyforge-marshal]`). New: none.
- `pyforge-testing-kit-test`: package half 137 passed both runs; live half 48 passed, 2 errors
  (`test_public_contract.py`) both runs.
- `scripts-lib-test` (pyforge-guild): 9 failed of 1,477 both runs, the same ids; none is this Story's.
- `tests/scripts` in pyforge-ci: start 5 failed of 2,221, end 3 of 2,223. Repaired:
  `test_tea_playwright_check.py::test_json_shape_on_success`; `test_committed_matrices_pass_check` is replaced by
  `test_a_kit_built_store_passes_check_after_one_generate`. New: none.
- steward's `test_station_tests_trigger_map.py`, `test_lint_types_bmad_scripts.py`, `test_upgrade_preflight.py`: 4
  failed of 105 both runs, the same ids and messages (the core and testing-kit paths the fix lane repairs).
- `lint-types` exit 0; `test_planning_store_has_one_resolver.py` 15 passed; marshal's two TEA modules 30 passed;
  `tests/scripts/test_tea_playwright_check.py` 6 passed in pyforge-ci and in pyforge-guild.
- `docs-currency-check` exits 2 on both trees; `docs/reference/test-charter.md` leaves its findings and no page
  joins them. `governance-currency` exits 1 on both; its findings fall from 31 to 29, the two in the charter page.
- The bmad skill's own `setup.tree_state` for `_bmad/scripts/`: `stale` on the start tree (one extra file,
  `bmad_tea_playwright.py`), `current` after the move. No harness session was started.
- `git grep -n '_bmad/scripts/bmad_tea_playwright' -- . ':!archive' ':!docs/dreams'` outside `_bmad-output/` names a
  dated knowledge-base row, two generated pages, the spec-surface baseline and a synthetic 6.10 fixture in steward's
  `test_upgrade_preflight.py`; inside `_bmad-output/`, the charter's surface line, marshal's policy (deferred above),
  the eight matrices until regenerated, and dated records.

### Reviews and `done`, 2026-12-12 (the lead session)

**Two review rounds.** The first separate review (lane `v7-w2-marshal-d`, head `67abdc63e0`) sent the Story back on one
false plan sentence. Reading 1 of "Readings this Story makes" said that neither `pyforge-ci` nor `pyforge-marshal`
carries `uv`, and `pyforge-ci` does: the lead session read `.pixi/envs/pyforge-ci/bin/uv` on 2026-12-12 (uv 0.13.10).
The environments with `uv` are cfe, pyforge-ci, pyforge-foundry-full, pyforge-guild, pyforge-herald and site; the ones
without are pyforge-core, pyforge-testing-kit, pyforge-marshal, pyforge-doctor, pyforge-scribe, pyforge-steward,
pyforge-atlas, pyforge-mason and pyforge-warden. No code change was needed, and the conclusion survives:
`read_statuses` is the only reader that works where marshal's own tests run. The Story went back to a build session on
the same lane for the sentence and for the tests of four surviving mutants (the epic's title, the row order with 10.1
before 9.1, the `--project <station>` write form, and a plan joined by file stem). The one narrow re-review passed at
lane head `82fb177e0a`: reading 1 is true (`pyforge-ci` carries `uv` 0.13.10 only as a dependency of `bmad-method`
7.2.1), and the four mutants are killed.

**What the first review measured (the reviewer's figures, on a scratch clone).** The Then: `--all` exit 0 (herald 212,
marshal 615, atlas 182, warden 103, mason 155, doctor 243, scribe 103, steward 660; guild skipped), `--all --check`
exit 0, and a second `--all` byte-identical. The matrix rows equal the `read_statuses` rows and the entry count in the
`tickets.toml` files for the eight stations; 577 ticket-to-file links, none bad. Marshal's package half: exit 1 with the
same 7 ids, and one more id that fails under load and passes alone. The live half: 83 failed and 31 errors, none new,
3 repaired. `tests/scripts`: 3 failed, 2 repaired. The trigger map: the same 4 ids. `lint-types`: exit 0.
`scripts-lib-test` was not run by the review, because of the load on the machine; the builder's figure above stands.
Mutants: 22 in all; the builder's 6 and the reviewer's 6 are killed, 4 survived (the four named above), and the
wrapper's 7 are killed. `bmad-override-check` exits 2 at the base and at the head because `_bmad/render/.gitignore` is
missing; the review calls it environmental.

**What the re-review measured.** The four mutants are killed, against an unmutated baseline of 35 passed; marshal's two
TEA modules read 35 passed; the wrapper's tests 6 passed; `lint-types` exit 0. The timing
figures in the plan are the first builder's; the reviewer measured lower on this run and the ratio holds.

**The lead session's decisions on this Story**, made under the operator's standing word of 2026-12-11, 'Pre-approve,
keep final gate (Recommended)' (they are not the operator's words):
- The generator reads the tickets through `ticket_tree.read_statuses`, not `ticket_tree.status`. The capability says
  "through `pyforge.core.ticket_tree`", and `spec-pyforge-core:CORE-CAP-17` names two ways in.
- The generator joins the story files' frontmatter itself.
- The surface links stay: they are additive and tested.

**Commits on the wave's branch.** First `397c03372d` (the plan minted at `ready-for-dev`), then `08de8a185a` (the plan
to `in-progress`). The hashes in the Result above are the lane's; on the wave's branch they landed as `0229e76680`
(`6beb0a31a9`), `79e9d97e5d` (`66915527d5`), `21ed20fc34` (`5fdf897b16`), `e3d134efc0` (`ffed0a3448`), `97f9b7a966`
(`34b184b2ec`), `6ed50e727e` (`063506e793`), `85b7478aca` (`ede6d921f7`), `af5a4964a9` (`39c8c402fc`) and
`db56ee9c0c` (`6163498304`). Then `c54198799a` (the plan in review), `fb25ef499f` (the four tests; the lane's
`ef5f20fe95`) and last `535e1a42c7` (the corrected sentence and the log; the lane's `82fb177e0a`).

**What stays open.** Five deferrals in the front matter: the lint gate's gap with the five E402 findings and the policy
paths in Story 139.8's file (both there from the build), and three added by the review (the knowledge page, owner
steward; `check_station`, marshal's; the id-less story file, latent). The lead session does these at the close, and
they are not part of the build:
- Close the steward ledger row `DW-steward-164-2-4` (`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md`, line 9127,
  location `docs/governance/bmad-estate-scripts.toml:13`; the file holds no script now and has 12 lines).
- Render the `surface:` line 7 of the testing-charter Spec (`_bmad/scripts/bmad_tea_playwright.py` to
  `scripts/bmad_tea_playwright.py`); `scripts/.spec-surface-baseline.json` line 3359 moves with the scoped stamp.
- Regenerate the eight matrices (`pixi run --frozen -e pyforge-guild tea-playwright-all`, then `tea-playwright-check`),
  `docs/governance/flag-inventory/pyforge-marshal.md` and `docs/reference/github-workflows.md`.

## Spec Change Log

- 2026-12-12: minted on branch `v7-w2-marshal-d` from the Story's text in the archived `epics.md`, released by ruling
  (cb). `draft` to `ready-for-dev`: the start tree's suites are measured and the tests are written in scratch.
- 2026-12-12: `ready-for-dev` to `in-progress`: the build starts with the tests, red first.
- 2026-12-12: `in-progress` to `in-review`: built in nine commits on `v7-w2-marshal-d`; the Result holds the bar.
- 2026-12-12: the separate review sent the Story back on one false sentence and four test gaps. Reading 1 said
  neither `pyforge-ci` nor `pyforge-marshal` carries `uv`; `pyforge-ci` carries `uv` 0.13.10 as a dependency of
  `bmad-method`, and `pyforge-marshal` carries none. Reading 1 now says so, with its cost figures and its conclusion
  (`read_statuses` is the reader) unchanged, and names `pyforge.core.ticket_tree`'s docstring where it said
  "documented there"; no other line of this lane made the claim. Commit `ef5f20fe95` adds four cases to
  `test_tea_architecture_generator.py`: each epic's title from the initiative's table, matrix rows by number (9.2,
  9.10, 10.1), the `--project` write form writing that station's matrix and no other, and a plan whose `ticket`
  names its story file's stem giving that ticket its surface. Each was red first on a generator mutant the module's
  other cases let through; marshal's two TEA modules read 35 passed (were 30). Status stays `in-review`.
- 2026-12-12: the re-review passed at lane head `82fb177e0a` (two review rounds); three deferrals added from the reviews and the lint gate's evidence extended with the five E402 findings; closed `done` by the lead session's bookkeeping.

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-151` (FR-129), `TEST-CAP-2` and `TEST-CAP-5`. Restored: `MARSHL-REQ-151` from `archive-v6/epics.md` line 13036 (Story 139.16's `**FR/AD:**` line: `FR-129`); `TEST-CAP-2` from `archive-v6/epics.md` line 13036 (Story 139.16's `**FR/AD:**` line: `spec-pyforge-testing-charter:CAP-2`); `TEST-CAP-5` from `archive-v6/epics.md` line 13036 (Story 139.16's `**FR/AD:**` line: `spec-pyforge-testing-charter:CAP-5`).
