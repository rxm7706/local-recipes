---
title: "atlas's plans and entries pass the ticket trace"
type: chore
ticket: 2
status: done
created: '2026-12-18'
story: 58-2-atlas-s-plans-and-entries-pass-the-ticket-trace
spec: spec-pyforge-atlas
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-s-converted-history-passes-v7-s-rules/epic-atlas-s-converted-history-passes-v7-s-rules.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/archive-v6/epics.md
  - _bmad/method/scripts/tickets.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py
  - _bmad-output/projects/pyforge-doctor/CHAIN-CURRENCY-RUNBOOK.md
  - docs/dreams/pyforge-steward.md
---

# Plan: atlas's plans and entries pass the ticket trace (Story 58.2, STEWRD-CAP-200)

## Intent

**Problem:** the conversion left atlas's ticket tree with gaps that `tickets.py trace` and `status` report and doctor's
`ticket-trace` source counts: ids no epic covers, ids an epic declares that no entry covers, plans that do not name an id
their ticket covers, entries that wait into an epic their epic does not declare, and epics that wait on a later epic.
At the lane's base (`7978755c61`) the count was 161: `uncovered` 95, `epic-uncovered` 3, `plan-missing-id` 4,
`undeclared-after` 48 and `order-conflict` 11.

**Approach:** the session path of operator ruling 2026-12-18 (dg) on lane branch `v7c-atlas`, after Story 58.1. The operator then ruled the ids that were left (rulings (dt) to (dw), 2026-12-19), so this plan writes one `Dropped:` and one `Parked:` Notes line as they ruled. By ruling
(dj), 'Restore, then I rule drops (Recommended)', a cover is restored only where `archive-v6/epics.md` or a done Story's
plan proves it; every id left goes to the operator in `uncovered-proposals.md` with a proposal. The lane wrote
no `Parked` or `Dropped` line until the operator ruled (below).

## Boundaries & Constraints

**Always:** the same 151 ids declared before and after; a restored cover cited with file and line; a line added to a
ticket passes `spec_lint.py`; a change to an epic's cover, order or prerequisite is made to the epic's file and to the
initiative's `tickets.toml` together, so `covers_drift` stays empty.

**Never:** a `Parked` or `Dropped` line before the operator's ruling; another plan's `status`; any plan's `baseline_revision`; a change to
`tickets.py`, doctor's `ticket-trace` source or its baseline; an `archive/` or `archive-v6/` file; a Dream.

## Acceptance Criteria

The story file's thirteen EARS clauses
(`story-atlas-s-plans-and-entries-pass-the-ticket-trace.md`, section Requirements) are the criteria. Each is checked under
Verification; its evidence is in Result.

## Verification

**Commands:**

- `pixi run -e pyforge-atlas kedro-test` -- expected: exit 0
- `pixi run -e pyforge-atlas kedro-catalog-check` -- expected: exit 0

**Manual checks:**

- `tickets.py trace` on atlas's initiative declares the same 151 ids as at the start (`declared-ids-start.txt` of the
  lane's scratch folder); `covers_drift` and `dangling_covers` are empty.
- `pixi run --frozen -e pyforge-guild ticket-trace-check` reports no gap for atlas.
- `tickets.py status` on the initiative counts the same tickets by status as at the Story's start (total 183, `done` 177)
  and reports no `undeclared_after`, no `unpinned_after` and no `order_conflict`.
- `pixi run --frozen -e pyforge-atlas pyforge-atlas-test` and `pyforge-atlas-live-test` exit 0.
- `uv run --no-cache _bmad/method/scripts/spec_lint.py --fail-on-findings <the files doctor's source reads for atlas>`
  exits 0; `memlog-fidelity-check`, `v6-planning-path-check` and `chain-currency-sweep-check -- --project pyforge-atlas`
  exit 0; scribe's `test_spec_not_behind_memlog.py` passes.
- `git diff 9bab3a0565 -- _bmad/method/scripts src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py`
  is empty.

## Result

**Starting count, read at `7978755c61` (lane brief) and again on the lane at `9bab3a0565` plus Story 58.1's two stub
plans:** 161 gaps. By class and file:

| Class | Count | Where |
| --- | --- | --- |
| `uncovered` | 95 | initiative-level ids no epic covers: `ATLAS-REQ-23` to `ATLAS-REQ-78` (56) and 39 capabilities |
| `epic-uncovered` | 3 | `epic-post-audit-remediation-round-3-findings`: `ATLAS-REQ-4`, `ATLAS-REQ-13`, `ATLAS-REQ-21` |
| `plan-missing-id` | 4 | Story 54.2's plan (`ATLAS-CAP-8`, `ATLAS-CAP-69`) and the two stub plans of Epic 58 (`STEWRD-CAP-200`) |
| `undeclared-after` | 48 | 21 epic pairs, 12.2 to 13.1 and so on (below) |
| `order-conflict` | 11 | epic pairs 12/13, 13/14, 14/15, 15/16, 16/17, 18/19, 19/20, 20/21, 21/22, 41/46, 47/48 |

The ids `tickets.py trace` declares: 151, the same before and after (`ATLAS-REQ-1` to `ATLAS-REQ-78`, `ATLAS-CAP-1` to
`ATLAS-CAP-73`). One further gap read at the start of the lane's own work: `dangling` (Story 54.2 covers `ATLAS-CAP-8`,
which Epic 54 did not declare); `tickets.py trace` lists it though doctor's source does not count it as its own class.

**What the lane did (one commit each):**

1. Commit `c7a6ad0bbb`: declared the 21 undeclared epic prerequisites in the initiative's `tickets/tickets.toml` as
   `after = [{ epic = <id>, needs = "<entries>" }]` and put the epics in dependency order (the table order is the
   build order). No id, slug or `covers` moved. 17 epics changed position.

   | Epic | Waits on epic | Entries it waits on |
   | --- | --- | --- |
| 12 | 13 | 13.1, 13.2, 13.3 |
| 13 | 14 | 14.1, 14.2, 14.3 |
| 14 | 15 | 15.1, 15.2 |
| 15 | 16 | 16.1 |
| 16 | 17 | 17.1 |
| 18 | 19 | 19.1 |
| 19 | 20 | 20.1, 20.3, 20.4 |
| 20 | 21 | 21.1, 21.2, 21.3, 21.4, 21.5, 21.6 |
| 21 | 22 | 22.1, 22.2, 22.3, 22.5 |
| 22 | 21 | 21.6, 21.3, 21.4, 21.5 |
| 27 | 26 | 26.1 |
| 35 | 34 | 34.3, 34.7 |
| 36 | 35 | 35.1 |
| 36 | 34 | 34.6 |
| 37 | 34 | 34.12 |
| 38 | 37 | 37.6 |
| 41 | 46 | 46.2 |
| 47 | 48 | 48.1, 48.2, 48.3 |
| 48 | 41 | 41.2 |
| 48 | 46 | 46.1 |
| 48 | 47 | 47.1, 47.2 |

2. Commits `078eafd97a` and `d5d890f45c`: restored 57 covers, then carried each down to the entry that archive-v6 names
   (the five edits of the lane brief: the epic's `covers` in the initiative's `tickets.toml` and in the epic file, the
   epic file's `## Requirements` list (the initiative's current line, id kept), the entry's `covers` in the epic's
   `tickets.toml`, and a `## Covers (v7 ids)` section on the entry's plan). 57 ids, 76 entries, 23 epics, 76 plans; each
   plan's section cites the archive line. Ids that rest on a Story's own heading or `**FR/AD:**` line are restored
   outright (ids `ATLAS-REQ-61` to `ATLAS-REQ-78`, `ATLAS-CAP-19`, `ATLAS-CAP-21` to `ATLAS-CAP-34`, `ATLAS-CAP-40`,
   `ATLAS-CAP-41`, `ATLAS-CAP-45` to `ATLAS-CAP-47`, `ATLAS-CAP-49`, `ATLAS-CAP-53`, `ATLAS-CAP-57`, `ATLAS-CAP-58`,
   `ATLAS-CAP-60`; through `docs/foundry/capability-id-map.yaml` where the Story names an absorbed Spec's capability).
   Ten rest only on the archived FR coverage map read through the PRD's `←` arrows (`ATLAS-CAP-2`, `-3`, `-4`, `-5`,
   `-10`, `-11`, `-12`, `-14`, `-15`, `-17`); by ruling (dq) they are restored on the map's Stories and are also listed
   in the proposals below for the operator. Four rest on an Epic's own text only and name no Story, so they are covers of
   the epic alone (its `covers`, no Requirements line, no entry): `ATLAS-CAP-37`, `-38`, `-39` (Epic 20 "Decomposes
   `spec-atlas-kedro-catalog-expansion` CAP-1..4", `archive-v6/epics.md:1852`) and `ATLAS-CAP-42` (Epic 21 "Spec binding ...
   CAP-7", `:1917`); they are in the proposals too. `ATLAS-CAP-19` and `ATLAS-CAP-21` to `ATLAS-CAP-31` are retired
   capabilities (ledger mode `retire`) that Story 46.1's FR/AD line names for their markers; `ATLAS-CAP-45` to `-47` are
   retired too.

3. Commit `bcab6b5f12`: Epic 54 gains `ATLAS-CAP-8` (its `covers`, its Requirements line, taken from the initiative's
   line, and its Done when), because its done Story 54.2 covers it and the Epic did not declare it. The Epic has no memlog
   of its own, and a memlog decision with no change of the initiative's lines puts scribe's
   `test_spec_not_behind_memlog.py` red, so the reason is a dated `Decision:` line in the Epic's Notes. Story 54.2's plan
   (done) gains a `## Covers` section naming `ATLAS-CAP-8` and `ATLAS-CAP-69`; its `status` and any `baseline_revision`
   are untouched (the plan has none).

4. This plan replaces Story 58.2's conversion stub; its frontmatter carries the seven `context` paths of the story file and
   the body names `STEWRD-CAP-200`, which clears the Story's own `plan-missing-id` and `plan-missing-context` rows (and
   Story 58.1's: its plan was written first).

**Surface glob.** The lead asked (DW-doctor-83-4) that line 11 of the initiative ticket name
`_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/deferred-work-ledger.md` instead of the v6 path; this is
commit `96c994a165`, recorded in Story 58.1's plan. No `Surface reconcile` line was written and no stamp ran.

**Checks re-run after rulings (dt) to (dw), on commit `957c37f826` (2026-12-19):** `spec_lint.py --fail-on-findings` 0; `spec-lint-check` 0 (atlas ok); `ticket-trace-check` 0 (atlas: no gap); `chain-currency-sweep-check -- --project pyforge-atlas` 0; `memlog-fidelity-check` 0; `v6-planning-path-check` 0; scribe `test_spec_not_behind_memlog.py` 0 (26 passed); `pyforge-atlas-test` 0; `pyforge-atlas-live-test` 0; `kedro-test` 0; `kedro-catalog-check` 0.

**Review findings L1 to L6 folded (2026-12-19), checks re-run on commit `17e15e86e0`:** the chain-currency reconcile ran by the runbook (the PRD and the architecture re-stamped `2026-12-19`, each with a `## Currency reconciliation — 2026-12-19` section; a `Decision:` and a `Validation 2026-12-19` line in Epic 58's Notes). `spec_lint.py --fail-on-findings` 0; `chain-currency-sweep-check -- --project pyforge-atlas` 0; `memlog-fidelity-check` 0; `v6-planning-path-check` 0; scribe `test_spec_not_behind_memlog.py` 0 (26 passed); `ticket-trace-check` 0 (atlas: no gap); `pyforge-atlas-test` 0; `pyforge-atlas-live-test` 0; `kedro-test` 0; `kedro-catalog-check` 0.

**Plans touched:** 79: this plan, Story 58.1's plan, Story 54.2's plan and the 76 plans that gained a `## Covers (v7 ids)` section. Each is appended to; no `status` or `baseline_revision` line changed in any plan but the two Stories' own (`tickets.py mark`). The touched plans that carry no `baseline_revision` (28 of 79; read from each plan's frontmatter: the two Wave A plans repeat a `baseline_revision` line in their recovered body, not in the frontmatter):

- `story-define-the-data-catalog-for-all-sources-outputs-plan.md`
- `story-implement-incrementalparquetdataset-for-ttl-gati-plan.md`
- `story-a-plain-run-on-a-fresh-data-root-exits-0-plan.md`
- `story-the-three-core-sources-keep-last-good-when-the-n-plan.md`
- `story-atlas-s-plans-and-entries-pass-the-ticket-trace-plan.md`
- `story-atlas-s-requirement-lines-pass-spec-lint-each-ch-plan.md`
- `story-atlas-s-factory-status-page-reads-the-ticket-tre-plan.md`
- `story-the-query-plane-estate-source-has-a-producer-plan.md`
- `story-vizro-bootstrap-health-pages-plan.md`
- `story-atlas-s-public-contract-is-written-beside-the-sp-plan.md`
- `story-the-catalog-and-gate-companions-name-every-datas-plan.md`
- `story-each-atlas-capability-s-marker-says-what-is-buil-plan.md`
- `story-the-legacy-vcs-branch-honours-the-credentialed-s-plan.md`
- `story-basilisk-conda-native-vulnerability-ingestion-plan.md`
- `story-migration-readiness-datasets-classification-node-plan.md`
- `story-port-the-external-refresh-assets-plan.md`
- `story-release-to-availability-velocity-columns-plan.md`
- `story-integrate-kedro-dagster-for-scheduling-execution-plan.md`
- `story-integrate-kedro-viz-expose-a-pixi-task-plan.md`
- `story-implement-the-a2a-communication-interfaces-plan.md`
- `story-integrate-openlineage-opentelemetry-plan.md`
- `story-dependency-hygiene-node-unified-ci-policy-gate-plan.md`
- `story-implement-the-data-validation-hook-and-inline-pa-plan.md`
- `story-implement-dagster-sensors-for-near-real-time-ing-plan.md`
- `story-implement-agno-compilation-linting-and-q-a-crews-plan.md`
- `story-integrate-la-suite-docs-rest-api-sync-plan.md`
- `story-orchestrate-crews-via-dagster-plan.md`
- `story-scaffold-the-karpathy-wiki-folder-structure-and-plan.md`

**Checks (exit codes, on commit `94af0fd881` plus this section; each read from its own exit code, 2026-12-18 to 2026-12-19):**

| Check | Exit |
| --- | --- |
| `uv run --no-cache _bmad/method/scripts/spec_lint.py --fail-on-findings <the 59 files doctor's source reads for atlas>` | 0 (9 checked, 0 findings) |
| `pixi run --frozen -e pyforge-guild spec-lint-check` | 0 (`pyforge-atlas: no lint finding in 9 ticket files`) |
| `pixi run --frozen -e pyforge-guild chain-currency-sweep-check -- --project pyforge-atlas` | 0 |
| `pixi run --frozen -e pyforge-guild memlog-fidelity-check` | 0 |
| `pixi run --frozen -e pyforge-guild v6-planning-path-check` | 0 |
| `pixi run --frozen -e pyforge-atlas kedro-test` (policy verify command) | 0 (384 passed) |
| `pixi run --frozen -e pyforge-atlas kedro-catalog-check` (policy verify command) | 0 (70 passed) |
| `pixi run --frozen -e pyforge-atlas pyforge-atlas-test` | 0 (the first segment 3,052 passed, 19 skipped; the second 166 passed). One earlier run exited 1 on `tests/integration/dashboard/test_dashboard_e2e.py::test_every_grounded_page_renders_rows_on_the_fixture_data_root` (`ERR_CONNECTION_REFUSED` on a local port); it passed on the run before and the run after, with no change under `src/` |
| `pixi run --frozen -e pyforge-atlas pyforge-atlas-live-test` | 0 (103 passed) |
| `pixi run --frozen -e pyforge-scribe python -m pytest -q .../test_spec_not_behind_memlog.py` | 0 (26 passed) |
| `pixi run --frozen -e pyforge-guild ticket-trace-check` | 0; atlas: no gap (before (dt) and (du): `uncovered` 38 and `epic-uncovered` 3, all in the baseline) |

`PYFORGE_ATLAS_CREDENTIALED` was never set. The suites ran from the lane worktree, whose `src/` is unchanged from `9bab3a0565`.

**Order conflicts, by ruling (dr).** The two mutual pairs were not left: epics 21 and 22 and epics 47 and 48 are done, no
Story waits on itself, so the wait that closes each loop is a note on its entry and leaves `after` (commit `1ad5aeaa43`):
`22.3` (waited on 21.6), `22.4` (21.3), `22.8` (21.4 and 21.5), each citing `archive-v6/epics.md` lines `1969`, `1974`,
`1996`; and `48.4` (47.1 and 47.2, line `3465`). The two epic-level declarations they needed (22 after 21, 48 after 47)
leave the breakdown. The chosen direction is the one that touches fewer entries. The other nine of the eleven conflicts
were one-way (an epic listed before an epic it waits on, no loop), so they cleared by declaring the 21 `after` lines and
reordering the breakdown (commit `c7a6ad0bbb`, Sofia's "reorder"); the lead accepted that reorder.

**Operator rulings of 2026-12-19 (dt) to (dw), recorded on `docs/dreams/pyforge-steward.md` by the lead; the count is now 0.**

- (dt) 'Dropped (Recommended)': one `- Dropped:` line in the Notes of `initiative-pyforge-atlas.md` names `ATLAS-REQ-23` to
  `ATLAS-REQ-60` (each id written out: `tickets.py`'s `PARKED_RE` and `_parked_ids` stop reading a line at its first token
  that is not an id, so a range would not count), citing PRD line 3654 and (dt). 38 `uncovered` ids clear.
- (du) 'Parked (Recommended)': one `- Parked:` line in the Notes of Epic 10 (`epic-post-audit-remediation-round-3-findings`)
  names `ATLAS-REQ-4`, `ATLAS-REQ-13` and `ATLAS-REQ-21`, citing (du). `tickets.py` reads an Epic's own Notes for its
  `epic-uncovered` ids (`_trace_scope_entries`, `uncovered_ids` minus `parked`), shown by the Epic's trace row turning
  clean. 3 `epic-uncovered` ids clear.
- (dv) 'Keep all 14 (Recommended)': the 14 weaker-evidence covers stay as restored: the ten on the FR coverage map through
  the PRD arrows (`ATLAS-CAP-2`, `-3`, `-4`, `-5`, `-10`, `-11`, `-12`, `-14`, `-15`, `-17`) and the four on an Epic's own
  text (`ATLAS-CAP-37`, `-38`, `-39`, `-42`). No cover changed.
- (dw) 'Keep covers, as (ds) (Recommended)': the covers of the retired capabilities stay (`ATLAS-CAP-19`, `ATLAS-CAP-21` to
  `ATLAS-CAP-31` on Epic 46's Story 46.1, `ATLAS-CAP-45` to `ATLAS-CAP-47` on Epic 13). No cover changed.

No memlog line was written for these Notes lines (they are non-derived, and a `(decision)` entry with no requirement-line
change after it puts scribe's `test_spec_not_behind_memlog.py` red); this section and the two Notes lines are the record.

After them: `tickets.py trace` on atlas's initiative reports `clean: true`, `uncovered_ids` empty, `parked_ids` the 38 ids;
`ticket-trace-check` reports `pyforge-atlas: 151 requirement ids declared ... the trace and the tree's order report no gap`;
doctor's gap classes for atlas are all empty. Doctor's baseline file `ticket-trace-baseline.json` still holds atlas's
41 now-closed rows; it is not this lane's file (the lead removes the rows).

## Proposals the operator ruled on (rulings (dj) and (dq), answered by (dt) to (dw))

Written 2026-12-18 by the atlas rewrite lane (branch `v7c-atlas`). Each id below has no cover after the covers that `archive-v6/epics.md` proves were restored (57 ids, in the plan of Story 58.2). `tickets.py` reads a `Parked: <ids>` or `Dropped: <ids>` Notes line on the container as not uncovered; the lane writes neither. Proposals: `cover <epic>`, `Parked` or `Dropped`.

### A. Initiative-level uncovered ids (38)

The satellite FR series of the PRD (`FR-23` to `FR-60`, the Unity Data Stack requirements the initiative absorbed). The PRD (line 3654, a 2026-11-10 currency reconciliation) says: "Both satellites are retired, never built ... no epic, story or code ever carried them", and that their FR, NFR and SM text "binds nothing". No epic, story or plan of v6 or v7 names any of them; the v6 coverage map (`archive-v6/epics.md:124` to `150`) lists `FR-1` to `FR-22` only, and says "All 22 FRs are covered". The PRD (`prd-pyforge-atlas-2026-07-17.md`, lines 3561 and 3726) keeps them as arrowless definitions and says Story 41.2 renumbers them, which never ran. Each FR's text is in the Success text (`capabilities-pyforge-atlas.md`) of the CAP named in the third column; those CAPs (ledger mode `retire`) now sit in Epic 46, which carries their retirement markers (restored on `archive-v6/epics.md:3288` and `3316`; revert that cover if the operator would rather drop them).

| Id | Text now on the line | Capability that holds its Success text | Proposal | Reason |
| --- | --- | --- | --- | --- |
| `ATLAS-REQ-23` | The pre-commit hooks shall mirror a subset of the gate | ATLAS-CAP-20 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-23 |
| `ATLAS-REQ-24` | The Workspace shall let a developer execute the CI workflows locally before pushing | ATLAS-CAP-20 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-24 |
| `ATLAS-REQ-25` | The Workspace shall support a behavioural test tier whose slices a developer selects by tag | ATLAS-CAP-20 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-25 |
| `ATLAS-REQ-26` | The Constitution shall classify every Mandate as a Platform Invariant or a Domain Default | ATLAS-CAP-21 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-26 |
| `ATLAS-REQ-27` | The platform shall require a recorded decision for every Domain Default override | ATLAS-CAP-21 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-27 |
| `ATLAS-REQ-28` | An automated check that fails a Mandate shall name the Constitution clause that the violation breaks | ATLAS-CAP-21 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-28 |
| `ATLAS-REQ-29` | The platform shall report which Mandates have no enforcing automated check | ATLAS-CAP-21 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-29 |
| `ATLAS-REQ-30` | The Constitution shall change only through a governed, versioned amendment process | ATLAS-CAP-21 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-30 |
| `ATLAS-REQ-31` | Contributors shall record each significant architecture decision as a decision record | ATLAS-CAP-21 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-31 |
| `ATLAS-REQ-32` | Every major directory shall carry the documentation that the Constitution requires | ATLAS-CAP-21 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-32 |
| `ATLAS-REQ-33` | Every Package shall name a Trusted Committer | ATLAS-CAP-22 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-33 |
| `ATLAS-REQ-34` | The Workspace shall document one contribution path for outside contributors to a Package they do not own | ATLAS-CAP-22 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-34 |
| `ATLAS-REQ-35` | The Workspace shall enforce its branch and commit conventions automatically | ATLAS-CAP-22 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-35 |
| `ATLAS-REQ-36` | The Workspace shall state each merge gate explicitly and automate its check | ATLAS-CAP-22 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-36 |
| `ATLAS-REQ-37` | The Workspace shall provide scaffolding templates for new Packages and Data Products | ATLAS-CAP-22 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-37 |
| `ATLAS-REQ-38` | The platform shall measure contribution and reuse across teams over time | ATLAS-CAP-22 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-38 |
| `ATLAS-REQ-39` | The build shall attach a versioned SBOM to every built artifact | ATLAS-CAP-23 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-39 |
| `ATLAS-REQ-40` | The platform shall produce a runtime-scoped SBOM and a full SBOM variant for each artifact | ATLAS-CAP-23 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-40 |
| `ATLAS-REQ-41` | Each SBOM shall carry a dependency graph, not a flat component list | ATLAS-CAP-23 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-41 |
| `ATLAS-REQ-42` | Every built artifact shall carry a Build Provenance attestation | ATLAS-CAP-23 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-42 |
| `ATLAS-REQ-43` | The platform shall gate continuously on vulnerabilities, using exploitation status | ATLAS-CAP-23 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-43 |
| `ATLAS-REQ-44` | The compliance gate shall emit one schema-validated Compliance Report | ATLAS-CAP-23 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-44 |
| `ATLAS-REQ-45` | The gate shall let a team baseline and grandfather existing findings while new findings still fail | ATLAS-CAP-23 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-45 |
| `ATLAS-REQ-46` | The gate shall enforce a declared licence policy on component licences | ATLAS-CAP-23 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-46 |
| `ATLAS-REQ-47` | The platform shall propose dependency remediations automatically, only on opt-in | ATLAS-CAP-23 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-47 |
| `ATLAS-REQ-48` | Each Data Product shall belong to exactly one Domain whose boundary the platform enforces | ATLAS-CAP-24 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-48 |
| `ATLAS-REQ-49` | Every Data Product shall declare its Layer as `Raw`, `Curated` or `Consumption` | ATLAS-CAP-24 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-49 |
| `ATLAS-REQ-50` | The gate shall enforce the Asset naming convention `<domain>_<layer>_<entity>_<verb>` | ATLAS-CAP-24 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-50 |
| `ATLAS-REQ-51` | Every Asset shall declare owner, domain, layer and update frequency as structured metadata | ATLAS-CAP-24 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-51 |
| `ATLAS-REQ-52` | Each Data Product shall publish a schema contract with a compatibility policy that versions breaking changes | ATLAS-CAP-24 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-52 |
| `ATLAS-REQ-53` | Every Asset shall have tests for input validation, transformation logic, output schema, edge cases and upstream integration | ATLAS-CAP-24 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-53 |
| `ATLAS-REQ-54` | The Workspace shall ship one Reference Domain, implemented end to end as the pattern for others | ATLAS-CAP-24 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-54 |
| `ATLAS-REQ-55` | Air-Gap Mode shall offer every capability that is available with public network access | ATLAS-CAP-25 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-55 |
| `ATLAS-REQ-56` | The platform shall deploy from declared state and promote it between Stages under each Stage's policy | ATLAS-CAP-25 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-56 |
| `ATLAS-REQ-57` | The platform shall keep secrets out of version control and check their presence at process start | ATLAS-CAP-25 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-57 |
| `ATLAS-REQ-58` | The platform shall enforce each Stage's Data Classification on the data and controls that Stage allows | ATLAS-CAP-25 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-58 |
| `ATLAS-REQ-59` | The Workspace shall let a developer start, stop and inspect the local stack, and each service, with single commands | ATLAS-CAP-26 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-59 |
| `ATLAS-REQ-60` | The Workspace shall name a small public task API and keep it stable | ATLAS-CAP-26 | Dropped | the Unity satellite is retired, never built (PRD line 3654, 'Retire both', 2026-11-10); its FR-text binds nothing, and no archived epic, story or plan names FR-60 |

### B. Requirement ids of Epic 10 that none of its entries covers (3)

Epic 10, `epic-post-audit-remediation-round-3-findings` (done). Its Requirements section lists `ATLAS-REQ-4`, `ATLAS-REQ-13` and `ATLAS-REQ-21`, which its v6 text says it "re-establishes" (`FRs covered: none new`, `archive-v6/epics.md` Epic 10 entry in the Epic List). None of its six entries (10.1 to 10.6) carries them in `covers`, and no plan of the six names them.

| Id | Text now on the line | Proposal | Reason |
| --- | --- | --- | --- |
| `ATLAS-REQ-4` | Atlas shall remove `phase_state` and resume interrupted runs from the Kedro runner and persisted Parquet ← ATLAS-CAP-3, ATLAS-CAP-7 | Parked (on Epic 10) | the epic claims no FR of its own; each is covered by other epics (`covers` of Epics 2, 3 and 10) |
| `ATLAS-REQ-13` | Atlas shall ingest every supported manifest format and normalize it to CycloneDX ← ATLAS-CAP-13 | Parked (on Epic 10) | the epic claims no FR of its own; each is covered by other epics (`covers` of Epics 2, 3 and 10) |
| `ATLAS-REQ-21` | Atlas shall ingest migration readiness from the conda-forge-bot-data status datasets ← ATLAS-CAP-14 | Parked (on Epic 10) | the epic claims no FR of its own; each is covered by other epics (`covers` of Epics 2, 3 and 10) |

### C. Covers restored on the FR coverage map read through the PRD arrows (10), ruling (dq)

The archive's coverage map (`archive-v6/epics.md:124` to `150`) maps FR-1 to FR-22 to Epics and Stories; the PRD's arrows carry each FR to its capability. The lane restored these ten, at the Stories the map names, and lists them here because the operator rules each such batch. Proposal for the batch: keep (`cover` as restored).

| Id | Text now on the line | Restored to | Evidence |
| --- | --- | --- | --- |
| `ATLAS-CAP-2` | Atlas shall keep data-access logic out of node functions and send each credential only to the host it belongs to | Epic 2, Story 2.2 (A2) | `archive-v6/epics.md:128` row FR-1; arrow `FR-1 <- ATLAS-CAP-2` |
| `ATLAS-CAP-3` | Atlas shall make freshness, resumption and re-fetch decisions in one reusable dataset class, never in a node | Epic 2, Story 2.3 (A3) | `:130` row FR-3; arrow `FR-3 <- ATLAS-CAP-3` |
| `ATLAS-CAP-4` | Atlas shall give the operator scheduled, retried, per-node-budgeted runs to watch, with every entry point on identical machinery | Epic 4, Stories 4.1, 4.2 (C1, C2) | `:133` row FR-6; arrow `FR-6 <- ATLAS-CAP-4` (Epic List: "FR-6 (core)") |
| `ATLAS-CAP-5` | Atlas shall let upstream release activity pull the pipeline forward incrementally instead of waiting for the next scheduled tick | Epic 8, Story 8.3 (G3) | `:133` row FR-6; arrow `FR-6 <- ATLAS-CAP-5` (Epic List: "FR-6 (sensors)") |
| `ATLAS-CAP-15` | Atlas shall run reports and exports as downstream nodes of the rebuild, so a consumer never reads an old one silently | Epic 3, Story 3.5 (B5) | `:133` row FR-6; arrow `FR-6 <- ATLAS-CAP-15` (Epic List: "FR-6 (partial - refresh assets)") |
| `ATLAS-CAP-10` | Atlas shall move insights, contract violations and policy breaches between the analytical agent and the recipe-authoring agent as structured payloads, never prose | Epic 6, Story 6.1 (E1) | `:138` row FR-11; arrow `FR-11 <- ATLAS-CAP-10` |
| `ATLAS-CAP-12` | Atlas shall record lineage and traces so that an operator diagnoses a failure or a slow run without reading source | Epic 6, Story 6.2 (E2) | `:139` row FR-12; arrow `FR-12 <- ATLAS-CAP-12` |
| `ATLAS-CAP-11` | Atlas shall stop a run on a malformed upstream payload rather than let the payload land in the store quietly | Epic 7, Stories 7.2, 7.4 (F2, F4) | `:137` row FR-10; arrow `FR-10 <- ATLAS-CAP-11` |
| `ATLAS-CAP-14` | Atlas shall carry a newly ingested signal to the read surface without renegotiating parity scope or repeating a known measurement error | Epic 3, Stories 3.8 to 3.10 (B8 to B10) | `:146` to `:148` rows FR-19, FR-20, FR-21; arrows `<- ATLAS-CAP-14` |
| `ATLAS-CAP-17` | Atlas's agent crews shall compile, lint, publish and answer over a wiki built from pipeline outputs, without writing pipeline data | Epic 9, Stories 9.1 to 9.4 (H1 to H4) | `:149` row FR-22; arrow `FR-22 <- ATLAS-CAP-17` |

### D. Covers restored on an Epic's own text, naming no Story (4), ruling (dq)

The Epic names the absorbed Spec's capability but none of its Stories does, so the cover rests on the Epic alone: in the Epic's `covers`, with no Requirements line and no entry. Proposal: keep as `cover <epic>` or move to `Parked`.

| Id | Text now on the line | Epic | Evidence |
| --- | --- | --- | --- |
| `ATLAS-CAP-37` | Atlas shall declare every live source of the inventory verification matrix in `catalog.yml`, fetch it at the dataset layer and materialize it as Parquet | Epic 20 | `archive-v6/epics.md:1852` "Decomposes `spec-atlas-kedro-catalog-expansion` CAP-1..4" (CAP-2 = ATLAS-CAP-37 in `docs/foundry/capability-id-map.yaml`) |
| `ATLAS-CAP-38` | Kedro ingest of the PURL Associator, OT board, overlays and identity export shall replace the identity script's parallel HTTP and GraphQL fetches | Epic 20 | `:1852`, CAP-3 |
| `ATLAS-CAP-39` | The inventory scripts shall stop owning public-index fetch and identity join, and orchestrate only ranking, JFROG telemetry, dashboard canvases and optional issue creation | Epic 20 | `:1852`, CAP-4 |
| `ATLAS-CAP-42` | Vizro shall replace the three Cursor Canvas identity views in parallel, with the same ranked data, and the canvases stay until parity is proven | Epic 21 | `:1917` "Spec binding ... CAP-7" (= ATLAS-CAP-42) |
