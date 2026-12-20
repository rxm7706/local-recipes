---
title: "46.3: a check holds every team-memory record to the tree, the retired names and an enforcement line"
type: feature
ticket: 3
created: '2026-12-19'
status: done
story: 46-3-a-check-holds-every-team-memory-record-to-the-tree
spec: spec-pyforge-scribe
difficulty: 'medium'
flag-exempt: detector-or-gate   # a meta-test that judges; a gated gate reports a silent green (roster list)
surface: ["src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_currency.py", "src/shared/packages/pyforge-scribe/tests/meta/data/team_memory_currency_kept.toml", "src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py", "src/shared/packages/pyforge-scribe/tests/meta/data/team_memory_retired_names.toml", ".claude/memory/**", ".claude/memory/README.md", ".github/workflows/pyforge-station-tests.yml", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/**", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
context:
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md
  - src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py
  - src/shared/packages/pyforge-scribe/tests/meta/data/team_memory_retired_names.toml
  - src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py
  - .claude/memory/README.md
  - scripts/detectors.py
  - docs/governance/guild-roster.json
warnings: []
---

<intent-contract>

## Intent

**Problem:** By the 2026-12-19 audit's count, 15 of 345 team records cite a literal repository path that no longer exists (9 under `_bmad-output`, 6 under `tests`), and nothing flags them: `test_team_memory_retired_names.py` reads a closed list of retired names in the index, the hubs and each record's description and *How to apply*, and no test reads a record's paths. No record says what enforces its rule, so a reader cannot tell a rule a check holds from one that is prose alone.

**Approach:** Operator ruling 2026-12-19 (ek), principles P2 and P4. A new live-tree meta-test, `test_team_memory_currency.py`, reads every record under the team-memory folder, never the archive. It fails a record whose text cites a repository path (a backticked or linked path whose first segment is a top-level entry of the tree) that does not exist; a feedback record without exactly one `Enforcement:` line whose tier is `detector`, `hook` or `prose`; and an enforcer that does not resolve (a detector `scripts/detectors.py` does not register or a test file that does not exist, a `session_denials` id the roster lacks). The retired-name half stays `test_team_memory_retired_names.py`'s: the new test reads that test's closed list for the paths it judges and copies nothing. A record kept as written (a dated ruling, a record the retired-names kept list names) and a record that predates the tier rule without the line are each named, with a reason, in `data/team_memory_currency_kept.toml`, a list that only shrinks: a row whose record no longer needs it fails. The station-tests workflow already runs scribe's live meta-tests when team memory changes; the Story confirms the path filter.

Ledger key: `46-3-a-check-holds-every-team-memory-record-to-the-tree`. Type / Effort / Deps: feature / medium / Story 46.1. Lane group: mechanize.

### Living CAP citations

- SCRIBE-CAP-41 (this Story builds it).
- SCRIBE-CAP-36 and SCRIBE-CAP-38 (the index's shape and the retired-names list this test reads).

## Boundaries & Constraints

**Always:**
- Write each new test first and run it red against the unchanged tree; record the command and its exit code in the plan's Result.
- Read every verdict from its exit code, never through a pipe.
- Work in the Story's own worktree, and run `scribe capture` from it, never from the primary checkout; commit with `git -C <worktree> commit`, a plain-English subject and no attribution line.
- Read the retired-names list from its one file; hold no copy.

**Never:**
- Never run a bare `spec_surface_check.py --write-baseline`, a full `pr-preflight` while another runs on the machine, or `tickets.py mark ... built|done`.
- Never write a home-directory path, or the name of a file in an agent's private memory, into a repository file.
- Never edit a dated Dream entry, a memlog line already written, or a plan at `done`; never hand-edit `MEMORY.md` except to add a new hub's line.
- Never add a row to the kept list for a record the Story could correct; the list names records kept as written or older than the tier rule.

## Acceptance Criteria

1. `test_team_memory_currency.py` fails on a fixture record citing a missing path, on a feedback record with no `Enforcement:` line, on one with two, on one whose tier is not `detector`, `hook` or `prose`, and on one whose enforcer does not resolve; each case shown failing before the test's rule exists.
2. It passes on the live tree.
3. Each row of `data/team_memory_currency_kept.toml` names a record and a reason; a fixture row whose record no longer needs it fails the test.
4. The station-tests workflow runs scribe's live meta-tests on a change under the team-memory folder (the path filter quoted in the Result).
5. Scribe's live suite exits 0.
6. SCRIBE-CAP-41's capability-ledger row is written by `pyforge steward cutover plan --append`, and its id-map row by the fold script's `--append-row` once that writer is on the integration branch; `capability-ledger-check` exits 0 with no warning for SCRIBE-CAP-41.

</intent-contract>

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_currency.py -q` -- expected: exit 0
- `pixi run --frozen -e pyforge-scribe pyforge-scribe-live-test` -- expected: exit 0

**Manual checks:**
- The Result gives the kept list's row count at landing; a later Story only lowers it.
- `spec-surface-check` exits 0.

## Result

Built 2026-12-19 on the lane branch `sr-46-3-currency`, cut from the integration branch `shared-rules-2026-12-19` at
`e19c141a92`, which carries Story 46.1's records. Every verdict below was read from its exit code.

### What changed

- **The check:** `src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_currency.py` (`live_tree`), beside
  `test_team_memory_index.py` and `test_team_memory_retired_names.py`. It reads the 398 live records (feedback, project
  and reference; never the archive, a hub or `MEMORY.md`), their description and text, and names the record and the cause
  for each fault:
  - a cited path that is gone. A path is cited when a backticked span, a fenced line or a link holds it and its first
    segment is a top-level entry of the tree; a `:line`, `#anchor` or `::test` suffix is cut first, and a token with a
    placeholder, a glob, an assignment, a list or a `..` is no path. As first built it skipped a gone path that
    `.gitignore` covers and one the retired-names list matches, in any span; review round 1 (below) narrowed both;
  - a feedback record with no `Enforcement:` line, with two, with a line that does not read
    `Enforcement: <tier> — <enforcer>`, with a tier that is not `detector`, `hook` or `prose`, or with an enforcer that
    does not resolve. A `detector` enforcer is a name `scripts/detectors.py` registers (`discover()` and the doctor
    sources it threads, by script name, source name or pixi task) or the path of an existing `test_*.py` or `*_check.py` file inside the repository (round 1); a `hook` enforcer is a
    `session_denials` id of `docs/governance/guild-roster.json`; `prose` needs only words. Comma-separated enforcers
    each resolve. A project or reference record needs no line, but one that carries a line is judged the same way.
- **The kept list:** `tests/meta/data/team_memory_currency_kept.toml`, one row per record with its reason, and the
  test's `KEPT_ROW_LIMIT` bound (both sides, as the retired-names test's). A row holds one fault:
  `holds = "enforcement"` (the record predates the tier rule) or `holds = "path"` with the paths it `cites`. A wrong line
  is never kept. A row whose record has gained its line, no longer cites the path or has moved fails; so do a duplicate,
  a row without a reason, an unknown `holds`, and a `path` row with no `cites`.
- **One record corrected, not kept:** `feedback/reverify-prior-pass-rejections.md` cited `conf/local/credentials.yml`,
  which the atlas conftest writes under `src/shared/packages/pyforge-atlas/`; the *Why* now says the full path, which
  atlas's own `.gitignore` covers. Git history holds the old text.
- **Docs:** `.claude/memory/README.md` gains `## Currency: cited paths and the enforcement line` and a sentence in
  § Schema that a feedback record ends with its line.
- **The path filter (AC4):** `.claude/memory` was already in `scribe_live_paths`, and the workflow's
  `on.pull_request.paths` carries `.claude/**`, `docs/**`, `scripts/**`, `pixi.toml` and `.gitignore`, so a change under
  the team-memory folder runs the `scribe-live-test` job. The new test also reads files that list did not carry, and
  steward's `test_station_tests_trigger_map.py` failed on each until declared (below): `scribe_live_paths` gains
  `.gitignore`, `pixi.toml`, `'scripts/*_check.py'` and `scripts/detectors.py`. Quoted from the workflow:
  `.claude/memory`, `.gitignore`, `pixi.toml`, `'scripts/*_check.py'`, `scripts/detectors.py`, `docs/governance`
  (the roster) and `src/shared/packages` (the retired-names list, the kept list and the test itself).
- **Outside the plan's surface, forced by a standing guard:** `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`
  gains one `ROOT_HANDOFF_INPUTS` row for `scribe_live` (the test hands the repository root to `iterdir` and to
  `git check-ignore`, which the guard requires every such live-tree test to declare). Its reason says a cited path is read
  by its existence alone, so a change that deletes one is judged by the local full `pr-preflight`, not by the filter.
- **The v6 guard, outside the plan's surface:** `detectors-ci` ran `v6_planning_path_check` over the new files and
  named 5 references outside its baseline (the removed `_bmad/bmm/config.yaml`, which the one `path` row must name, in the
  kept list's `cites` and `reason`, and the retired-name fixture's `planning-artifacts` folder, three string constants).
  The test's fixtures now use `docs/SPEC.md`, another name of the closed list that no v6 pattern reads, and the kept
  list's reason names no path; the row's `cites` stays, so `scripts/v6_planning_path_baseline.toml` gains one `[lane.scribe]`
  entry for the kept list with its reason, as the retired-names list's data file has (the guard's one new entry; it goes
  with the loop-home record).
- **A docs page re-verified by reading:** `docs/how-to/recipe-testing-and-builds.md` lists the workflow as a source and
  `docs-currency-check` flagged it. Its one claim about the workflow (the `mason-live-test` job runs
  `pyforge-mason-recipe-build-smoke` after the live-tree half) holds at the workflow's `mason-live-test` job; `verified`
  is `2026-12-19`.

### Review round 1 (changes requested, 2026-12-19)

The review found one MEDIUM and three LOW faults in the check; each was fixed in its own commit, its tests written and
shown red first (the commands are `pixi run --frozen -e pyforge-scribe python -m pytest <the module> -q`, read from the
exit code). The module now holds 98 tests.

| Finding | Fix | Red (before the fix) | Green |
| --- | --- | --- | --- |
| M1: a gone path a retired name matches was skipped in every span, though the retired-names test reads only a record's description and a non-project record's *How to apply* | the skip holds only for a path cited inside those two spans (read through the retired-names module's own `how_to_apply`); every other cite is judged by existence | exit 1, 3 failed: the retired-named gone path in a *Why* paragraph, in the lead paragraph and in a project body, each unflagged | exit 0; the existing skip (How to apply), and the new description cases of a feedback and a project record, still skip |
| L1: `:12:3`, `:L12`, `:L12-L20` and a trailing `'s` read as part of the path | the suffix pattern is `(?::L?\d+(?:-L?\d+)?)+$` and a trailing `'s` (or the typographic one) is cut | exit 1, 2 failed (the two edge-table rows) | exit 0 |
| L2: the repository's `.gitignore` ignores any `work/`, `build/` or `lib/` folder and any `*.spec` at every depth, so a gone `docs/work/x.md`, `docs/build/x.md`, `scripts/lib/x.py` or `docs/gone.spec` was skipped | an ignored path is skipped only when the covering rule names a place (it holds a `/` besides a trailing one), or its first segment is itself an ignored folder (replaced in round 2, below), or the nearest folder of it that exists holds no tracked file; `git_ignored` also drops the `GIT_DIR` family from the environment, so it answers for the root it is given inside a hook | exit 1, 8 failed: the 4 repository paths and 4 cases of a scratch git repository | exit 0, and the live tree's 8 skips stay (`.steward/*`, `docs-site/node_modules`, `.pixi/*`, the atlas stub, the Tier-3 link) |
| L3: any existing file satisfied a `detector` enforcer (`docs/real.md`, an absolute path) | a path enforcer must resolve inside the root and be a `test_*.py` or `*_check.py` file; the README says "registered" and that a registered detector may be advisory | exit 1, 3 failed: a non-test file, an absolute path outside the root, a `../` path | exit 0 |

- **L2 went one clause beyond the instruction in round 1.** "Skip only when the nearest existing ancestor holds no tracked
  file" alone would have flagged three live, correct cites: `docs-site/node_modules` and the atlas credentials stub (both
  under a folder that holds tracked files, ignored by a rule written for that place) and `.pixi/build` (`.pixi/` holds
  one tracked file, `.pixi/config.toml`). So a rule that names a place, and an ignored root-level folder, also skipped;
  the second of these is what round 2 replaced.
- **The live tree** after M1 to L3: the same 273 line-less feedback records and the one kept `path` cite, and no other
  finding; the kept list is unchanged at 274 rows.
- **The steward handoff row's reason** now says the check also asks `git ls-files` about the folder a gone path would sit
  in; its globs are unchanged.
- **L4 and L5 are the lead's** (the capture writing the line; the kept-list bound as a count).

### Review round 2: the L2 residual closed (re-review PASS, one LOW left)

The re-review passed and left one residual of the L2 class: a gone path under `.cursor/` (rule `.cursor/`, 9 tracked
files), `.vscode/*`, `/.agents/*` or a `**/[Pp]ackages/*` folder was still skipped, because the "first segment is an
ignored folder" arm treated those authored folders like `.pixi/`, and a rule holding a `/` "named a place". Closed in one
commit, tests red first (exit 1, 8 failed: `.cursor/rules/gone.mdc`, `.cursor/hooks/gone.json`, `.vscode/gone.json`,
`.agents/rules/gone.md`, `docs/packages/x.md`, and three scratch-repository cases); exit 0 after, and the module holds
111 tests. `git_ignored` now skips a covered path in three cases only:

- **It is at or below a root of `LOCAL_STATE`**, a named tuple replacing the first-segment arm, each root with its reason in
  the source: `.pixi` (pixi's environments and build caches; `.pixi/config.toml` is tracked and the rule `.pixi/` names no
  place, so this root alone keeps `.pixi/build` and `.pixi/meta-v0` skipped), `.steward` (the run journals
  `.steward/preflight-runs.jsonl` and `.steward/preflight-skips.log`; its inventories are tracked) and
  `docs-site/node_modules` (npm's install). Only `.pixi` is needed by the live tree's cites today; the other two are named
  as the instruction asked, and each is a cite the live tree makes. A root is added only for such a cite.
- **The covering rule names one place** (`_names_a_place`): it holds a `/` besides a trailing one and does not begin with
  `**/`. **Beyond the instruction,** it must also not end with `/*` or `/**`: `.vscode/*` and `/.agents/*` hold a `/` and do
  not begin with `**/`, so the instruction's test of `.vscode/gone.json` and `.agents/rules/gone.md` as judged could not
  pass on the `**/` clause alone. A folder's contents beside the files git tracks there is not one place.
- **The nearest folder of it that exists holds no tracked file** (unchanged).

The live tree's skips are the same (`.steward/preflight-runs.jsonl`, `.steward/preflight-skips.log`,
`docs-site/node_modules`, `.pixi/build`, `.pixi/meta-v0`, the atlas credentials stub, the Tier-3 link), asserted by a live
test; the five paths above and `docs/work/x.md`, `docs/build/x.md`, `scripts/lib/x.py` and `docs/gone.spec` are judged. The
three scratch-repository cases use a `keepsome/*` rule beside a forced tracked file, a `**/pkg/*` rule and a `.local/` rule
whose folder holds a tracked file (judged unless `.local` is passed as a `local_state` root, which a test does).

### The kept list at landing

**274 rows** (`KEPT_ROW_LIMIT = 274`): 273 `enforcement` and 1 `path`. A later Story only lowers it.

- 270 feedback records predate the tier rule: written before Story 46.1 gave a record its `Enforcement:` line.
- 3 feedback records predate it and are also held as written until marshal Stories 139.24 and 139.26 retire the Tier-3
  feed (`flip-the-story-to-done-before-asking-to-merge`, `feed-reports-intent-run-reports-fact` and
  `keep-chain-keys-out-of-the-feed-until-the-chain-merges`; deferred-work row DW-scribe-44-9-2).
- 1 `path` row: `reference/a-loop-home-needs-the-top-level-bmad-output-implementation-a`, which cites the removed
  `_bmad/bmm/config.yaml`. Story 46.1 kept it as written on purpose (table 4 of its Result): it waits on marshal Story
  139.24, which settles what a v7 loop reads in its place, and correcting it now would decide that Story.
- The other records the retired-names kept list names need no row here: `copy-tier-3-feeds-between-worktree-and-primary-by-exact-key`
  carries its line since Story 46.1 recaptured it, and the operator ruling D27 is a `project` record with no gone path.

### Red, then green

| AC | Command (from the repository root) | Red | Green |
| --- | --- | --- | --- |
| 1 | `pixi run --frozen -e pyforge-scribe python -m pytest <the module> -q` with the rule bound to a stub at the module's end (`cited_paths` returns no path, `record_findings` no finding, `git_ignored` nothing; never committed) | exit 1, 36 failed: all 21 planted faults, the 7 cited-path cases of the edges table, the retired-name twin, 5 kept-row cases, the ignore test and the live test; the 33 that pass are clean twins and negatives | without the stub: exit 0, 69 passed |
| 3 | the same with the kept-list logic bound to a stub (`kept_findings` passes every finding through, `_kept_row_findings` reads nothing) | exit 1, 15 failed: each kept-row case, the malformed rows and the live test | exit 0, 69 passed |
| 2 | the module on the unchanged tree, the rule real and the kept list empty | exit 1: 273 feedback records with no line and 2 cited paths that are gone (`conf/local/credentials.yml`, `_bmad/bmm/config.yaml`); a first run also named `docs-site/node_modules`, which `.gitignore` covers as a folder rule, so `git_ignored` asks the path with a trailing slash too | after the record correction and the 274-row kept list: exit 0, 69 passed |
| 2 | the live test with one live record mutated (restored after) | `Enforcement: detector — spec-surface` read `spec-surfaced`: exit 1, "names the detector `spec-surfaced`, which scripts/detectors.py does not register"; the line deleted: exit 1, "has no `Enforcement:` line" | the restored tree: exit 0 |
| 4 | `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q` | with the new test and no workflow change: exit 1, `scribe_live: read scripts/detectors.py ... the changes step left output scribe_live false`; then 3 failed for the undeclared root handoff; then 1 failed for a declared glob (`docs/dashboard/check_*.py`) that matches nothing tracked | exit 0, 69 passed |

The station's two suites, in `-e pyforge-scribe`: `pyforge-scribe-test` exit 0 (601 passed, 5 skipped) and
`pyforge-scribe-live-test` exit 0 (551 passed, 1 skipped).

### The lane's checks

In `-e pyforge-guild` unless named: `lint-types` exit 0; `docs-currency-check` exit 2 on the first run (the page above),
exit 0 after its re-verification; `memlog-fidelity-check` exit 0; `python -m pyforge.doctor.sources ticket-trace
--fail-unevaluable` exit 0; `... spec-lint --fail-unevaluable` exit 0; scribe's `test_spec_not_behind_memlog.py` exit 0
(`-e pyforge-scribe`). `spec-surface-check` exit 2 on the four drifts this Story's own files made (scribe's README, kept
list and test; steward's trigger-map test), reconciled by scoped stamps for `scribe/pyforge-scribe`,
`steward/pyforge-steward` and the co-governor `steward/pyforge-unifying-strategy` the first stamp exposed, then
restamped for the scribe pair after the v6 rework; it exits 0. `detectors-ci` exit 1 on the unchanged tree's one
finding alone (below); `v6-planning-path-check` exit 5 references outside the baseline, then exit 0 after the rework.

### For the lead

- **AC6 is the lead's:** the integration branch already carries SCRIBE-CAP-41's ledger row and id-map row, and
  `capability-ledger-check` exits 0 (986 rows) with no line for it. Its ledger row still reads `mode: B-only` with the note
  "never built; ... ready-for-dev"; moving it to `rebuild` once this Story is done, as Story 46.1's row was moved, is the
  lead's, and this lane did not touch either file.
- **Capability text, retired names:** SCRIBE-CAP-41's sentence says the meta-test fails "one that names a retired name".
  This plan's Intent says the retired-name half stays `test_team_memory_retired_names.py`'s, and its Acceptance Criterion 1
  lists no such fixture; this Story follows the plan. A retired name in a record still fails that test, with its *Why*
  exemption and its own kept list, and this check does not judge the same path twice.
- **A record another lane adds** after this Story lands, or one this lane's base did not carry, needs its `Enforcement:`
  line (or fails here): a lane that adds a feedback record before the merge must write the line.
- **`burn-down-audit` is red on Story 46.1's plan, not on this lane's work:** `detectors-ci` reports that plan as a
  burn-down story (its context lists `docs/how-to/run-a-deferral-burn-down.md`) at `done` with no complete `## Audit`
  row. The file is byte-identical to the integration branch's (`git diff e19c141a92` on it is empty). Every other
  `detectors-ci` row passes, including `capability-ledger` (986 rows, none missing).
- **The steward trigger-map test** is outside this plan's `surface:`; the plan's AC4 ("confirms the path filter") could
  not pass without it.
