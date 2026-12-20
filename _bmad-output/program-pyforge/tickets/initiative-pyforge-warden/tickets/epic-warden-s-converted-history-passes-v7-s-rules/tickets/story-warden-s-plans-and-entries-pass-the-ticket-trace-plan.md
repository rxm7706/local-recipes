---
title: "warden's plans and entries pass the ticket trace"
type: chore
ticket: 2
status: done
created: '2026-12-18'
story: 39-2-warden-s-plans-and-entries-pass-the-ticket-trace
spec: spec-pyforge-warden
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-warden-s-converted-history-passes-v7-s-rules/epic-warden-s-converted-history-passes-v7-s-rules.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/archive-v6/epics.md
  - docs/foundry/capability-id-map.yaml
  - _bmad/method/scripts/tickets.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py
  - docs/dreams/pyforge-steward.md
---

# Plan: warden's plans and entries pass the ticket trace (Story 39.2, STEWRD-CAP-200)

## Intent

**Problem:** the conversion of 2026-12 wrote warden's epics, entries and plans from the v6 epics. Its covers name only
the ids the archived `**FR/AD:**` fields gave in the form it parsed. Its done plans name the v6 ids (`FR18`, `CAP-24`)
and not the v7 ids their entries cover (`WARDEN-REQ-18`). Its entries' waits into other epics were never declared on the
epics. At the lane's base (`99f573dba1`), doctor's `ticket-trace` source reported 103 gaps for warden.

**Approach:** the session path of operator ruling 2026-12-18 (dg), on lane branch `v7c-warden`, after Story 39.1 reached
`in-review` (the lead's call). Each class is fixed by Sofia's rules (`bmad-agent-po`, `references/board.md`):

- A plan missing an id gains a `## Covers (v7 ids)` section that names each id its entry covers.
- A cover is restored on the epic (the initiative's `tickets.toml` and the epic file), on the entry (the epic's
  `tickets.toml`) and on the entry's plan, only where an archived Story's `**FR/AD:**` line names the id. An absorbed
  Spec's capability counts through `docs/foundry/capability-id-map.yaml` `cited_as`.
- An epic file that lists its covered ids under `## Requirements` gains the new id's line, rendered from the
  initiative ticket.
- Each undeclared wait becomes an `after = [{ epic = <id>, needs = "<entries>" }]` on the waiting epic.
- The build order puts an awaited epic first, where no mutual wait exists.
- Every id without evidence goes to the operator in one batch (ruling (dj)), and so does the mutual wait.

## Boundaries & Constraints

**Always:** the ids `tickets.py trace` declares unchanged (79); the archived evidence cited for each restored cover.

**Never:** a `Parked:` or `Dropped:` line (the operator's); another plan's `status`; any plan's `baseline_revision`; a
requirement line; an archive copy or a Dream; warden's code; `tickets.py` or doctor's source.

## Acceptance Criteria

The story file's sixteen EARS clauses (`story-warden-s-plans-and-entries-pass-the-ticket-trace.md`, section
Requirements) are the criteria. Each is checked under Verification, and its evidence is in Result.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-warden pyforge-warden-test` -- expected: exit 0

**Manual checks:**

- `uv run --no-cache _bmad/method/scripts/tickets.py trace _bmad-output/program-pyforge/tickets/initiative-pyforge-warden`:
  no plan missing an id or a context path, no dangling cover, no covers drift; uncovered only the proposed ids.
- `pixi run --frozen -e pyforge-guild ticket-trace-check`: warden's classes as in Result.
- `tickets.py status` on the initiative: no `undeclared_after`; `order_conflict` only the mutual wait; the same counts by
  status, this Epic's two Stories aside.
- `pixi run --frozen -e pyforge-warden pyforge-warden-live-test` exits 0; `spec_lint.py --fail-on-findings` over the 40
  files exits 0; `chain-currency-sweep-check -- --project pyforge-warden`, `memlog-fidelity-check` and
  `v6-planning-path-check` exit 0; scribe's `test_spec_not_behind_memlog.py` passes.

## Result

**Starting gaps, read 2026-12-18** (doctor's `ticket-trace` source; the 6 `plan-missing-context` gaps were Story 39.1's
stub plan, cleared by its real plan before this Story started):

| Class | At `99f573dba1` | When this Story started (`0e4323c247`) |
| --- | --- | --- |
| uncovered | 27 | 27 |
| epic-uncovered | 2 | 2 |
| plan-missing-id | 54 | 53 (52 in 25 done plans of Epics 1 to 4 and 6, and this plan's `STEWRD-CAP-200`) |
| plan-missing-context | 6 | 0 |
| undeclared-after | 11 | 11 |
| order-conflict | 3 | 3 |

`tickets.py status` on the initiative when it started: 103 tickets (101 `done`, 1 `review`: Story 39.1, 1 `backlog`:
this Story).

**Batches (one commit each):**

| Batch | Commit | What | Class after |
| --- | --- | --- | --- |
| A | `4832056e8f` | 25 done plans of Epics 1 to 4 and 6 gain `## Covers (v7 ids)`, naming the 52 ids their entries cover. Each plan's text names those requirements in their v6 form (`FRn`), checked id by id before the write. | plan-missing-id 0 (this plan names `STEWRD-CAP-200`) |
| B | `6213d03132` | 15 uncovered ids and the 2 epic-uncovered ids restored on evidence (table below) | uncovered 12, epic-uncovered 0 |
| C | `878aa01f16` | Each undeclared wait declared on the waiting epic in the initiative's `tickets.toml` (Epics 10, 16, 18, 25 and 26); Epic 27's table moved before Epic 25's | undeclared-after 0, order-conflict 1 |

**Covers restored (batch B).** On each entry (the epic's `tickets.toml`), on its epic (the initiative's `tickets.toml` and
the epic file's `covers:`), and in the entry's plan (`## Covers (v7 ids)`, citing the evidence line). Where the epic file
lists its ids under `## Requirements` (Epics 14, 15, 16, 18, 25 and 26), the new id's line is added, rendered from the
initiative ticket.

| Id | Entries | Evidence (`archive-v6/epics.md`, the Story's `**FR/AD:**` line) |
| --- | --- | --- |
| `WARDEN-REQ-41` (FR-41) | 14.1 to 14.4, 16.3, 16.6 | lines 897, 908, 919, 935 (`CAP-24 (FR-41)`), 1025, 1068 (`CAP-26 (FR-43), CAP-24 (FR-41)`) |
| `WARDEN-REQ-42` (FR-42) | 15.1, 15.2 | lines 955, 971 (`CAP-25 (FR-42)`) |
| `WARDEN-REQ-43` (FR-43) | 16.1 to 16.8, 18.1 | lines 1002 to 1104 (`CAP-26 (FR-43)`), 1191 |
| `WARDEN-REQ-44` (FR-44) | 25.1 | line 1388 (`CAP-27 (FR-44; minted for the hook book ...)`) |
| `WARDEN-REQ-45` (FR-45) | 26.1 to 26.3 | lines 1469, 1485, 1501 (`CAP-28 (FR-45)`) |
| `WARDEN-CAP-5`, `WARDEN-CAP-6` | 38.1 | line 2076 (`CAP-5, CAP-6 and CAP-8 (realized, no text change)`) |
| `WARDEN-CAP-13` to `WARDEN-CAP-15` | 7.1, 7.2, 7.3 | lines 593, 600, 607 (`spec-package-inventory-eligibility CAP-1` to `CAP-3`; `docs/foundry/capability-id-map.yaml` lists each under the warden id, `cited_as`) |
| `WARDEN-CAP-18` to `WARDEN-CAP-22` | 12.2 to 12.6, and 12.1 for CAP-22 | lines 816 to 847 and 808 (`spec-golden-path-conda-blind-spot CAP-1` to `CAP-5`, through `cited_as`) |
| `WARDEN-CAP-26` (epic-uncovered on Epic 18) | 18.1 | line 1191 (`CAP-26 (FR-43; ...)`) |
| `WARDEN-CAP-29` (epic-uncovered on Epic 25) | 25.1 | line 1388 (`... and CAP-29 (FR-43 re-traced; ...)`) |

**Not restored by evidence: proposed to the operator, then covered by ruling (dq) in batch D** (ruling (dj); the lane's `uncovered-proposals.md`, one row each, with a
proposal and its reason): `WARDEN-REQ-46` to `WARDEN-REQ-50`, and `WARDEN-CAP-1`, 3, 4, 7, 9, 10 and 11. No archived
Story names any of them. The evidence there is the PRD's *Shipped by Epic N* lines, or the coverage map's FRs read
through the arrows. No `Parked:` or `Dropped:` line is written.

**Stop: a mutual wait (the Story's "Mutual wait" clause), answered by ruling (dr) in batch D.** Epic 25 and Epic 26 wait on each other:
- Story 25.2 waits on 26.1 to 26.3, and 25.3 on 26.1.
- Story 26.2 waits on 25.4.
- Both are the archived v6 `**Deps:**` (`archive-v6/epics.md` lines 1404, 1420 and 1485).

So one `order_conflict` stays whatever the order. Moving Epic 27 first cleared the other two. The question went to the
operator with the proposals: a `Decision:` line, a merge, or dropping one archived wait.

**After batches A to C** (`ticket-trace-check`, warden):

| Class | Count |
| --- | --- |
| uncovered | 12 (the proposals) |
| epic-uncovered | 0 |
| plan-missing-id | 0 |
| plan-missing-context | 0 |
| undeclared-after | 0 |
| order-conflict | 1 (the mutual wait) |

- `tickets.py trace` declares the same 79 ids, with no dangling cover and no covers drift.
- `tickets.py status` counts 103 tickets: 101 `done`, Story 39.1 `review`, this Story `in-progress`. No other plan's
  `status` and no `baseline_revision` changed; the commits add body text only.
- Doctor's baseline, `ticket-trace-baseline.json`, still holds the warden rows these batches cleared. It is not this
  Story's to change.

**Readers moved by the restored covers** (advisory, WARN only):
- Doctor's `chain-completeness` `spec-not-decomposed` for warden falls from 9 capabilities to 1 (`WARDEN-CAP-10`).
- Doctor's `capability-effect` gains 8 `capability-effect-no-surface-line` WARNs: `WARDEN-CAP-13` to 15 and 18 to 22,
  now covered by Stories whose plans carry no `Surface:` line. These are the same class as the 2 already there
  (`WARDEN-CAP-23`, 25).

**Plans touched in batches A to C (54).** The 24 below carry no `baseline_revision`; none was written:

- `epic-a-cursor-pilot-burns-down-four-small-warden-rows/tickets/story-the-cursor-pilot-s-four-warden-fixes-plan.md`
- `epic-machine-contract-cyclonedx-sbom/tickets/story-cyclonedx-sbom-emission-plan.md`
- `epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-fix-pr-actuator-plan.md`
- `epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-kev-feed-provisioning-enrichment-the-fail-on-kev-plan.md`
- `epic-multi-axis-expansion-license-currency-kev-epss-a/tickets/story-the-versioned-compliancereport-schema-amendment-plan.md`
- `epic-one-provenance-trail-one-eligibility-answer/tickets/story-cyclonedx-out-the-corpus-in-plan.md`
- `epic-policy-control-auditable-waivers-warn-only/tickets/story-auditable-expiring-waivers-plan.md`
- `epic-policy-control-auditable-waivers-warn-only/tickets/story-configurable-policy-plan.md`
- `epic-policy-control-auditable-waivers-warn-only/tickets/story-waiver-expiry-warn-only-adoption-on-ramp-plan.md`
- `epic-sast-joins-as-an-optional-plugin-opengrep-with-e/tickets/story-opengrep-runs-estate-authored-rules-and-its-offl-plan.md`
- `epic-spine-pypi-engine/tickets/story-human-machine-report-renderers-plan.md`
- `epic-spine-pypi-engine/tickets/story-manifest-discovery-deterministic-selection-the-r-plan.md`
- `epic-the-conda-pixi-source-manifest-wedge/tickets/story-honest-split-coverage-the-indeterminate-producer-plan.md`
- `epic-the-conda-pixi-source-manifest-wedge/tickets/story-name-level-cve-tier-stale-db-cross-ecosystem-non-plan.md`
- `epic-the-conda-pixi-source-manifest-wedge/tickets/story-the-full-supported-construct-matrix-plan.md`
- `epic-the-fix-pr-actuator-finishes-the-fix-on-the-esta/tickets/story-the-default-solver-shares-the-manifest-edit-path-plan.md`
- `epic-the-warden-chain-says-what-the-code-does/tickets/story-the-warden-spec-s-capabilities-constraints-and-c-plan.md`
- `epic-warden-scans-the-enterprise-fleet-one-verdict-pe/tickets/story-a-fleet-run-is-time-bounded-and-an-approval-re-s-plan.md`
- `epic-warden-scans-the-enterprise-fleet-one-verdict-pe/tickets/story-fleet-approve-re-solves-and-delivers-the-fix-it-plan.md`
- `epic-warden-scans-the-enterprise-fleet-one-verdict-pe/tickets/story-the-fleet-worker-scans-non-python-lockfiles-agai-plan.md`
- `epic-warden-scans-the-enterprise-fleet-one-verdict-pe/tickets/story-warden-inventories-the-items-of-the-operator-des-plan.md`
- `epic-warden-s-public-contract-is-one-companion-held-b/tickets/story-every-warden-capability-names-the-test-modules-t-plan.md`
- `epic-warden-s-public-contract-is-one-companion-held-b/tickets/story-the-contract-names-what-other-code-imports-where-plan.md`
- `epic-warden-s-public-contract-is-one-companion-held-b/tickets/story-warden-s-public-contract-is-one-companion-and-a-plan.md`

**Checks at `878aa01f16` with this plan, each read from its own exit code:** `spec_lint.py --fail-on-findings` over
the 41 files doctor's source now hands (this Story's file is the forty-first) 0; `spec-lint-check` 0 (no lint finding
for warden); `ticket-trace-check` 0 (advisory; warden 12 uncovered and 1 order conflict); `chain-currency-sweep-check --
--project pyforge-warden` 0; `memlog-fidelity-check` 0; `v6-planning-path-check` 0; `pyforge-warden-test` 0 (264
passed); `pyforge-warden-live-test` 0 (151 passed); scribe's `test_spec_not_behind_memlog.py` 0 (26 passed).

**The operator's answers, 2026-12-18.** The build stopped at `9c36ccbf96` and was resumed at `7581851d18`:

- (dq) 'Accept, CAP-10 to Epic 5 (Recommended)': the 12 proposed ids are covered as proposed.
- (dr) 'Later wait becomes a note (Recommended)': Story 26.2's wait on 25.4 leaves the machine-read `after` and Epic 26's
  declaration, and stays a note on the entry.

**Batch D** (`19db6b34da`):

| Id | Entries | Evidence cited in each plan, with ruling (dq) |
| --- | --- | --- |
| `WARDEN-REQ-46` (FR-46) | 7.1 to 7.3 | the PRD's FR-46, line 1340: shipped by Epic 7 (Stories 7.1–7.3) |
| `WARDEN-REQ-47` (FR-47) | 8.1, 8.2 | the PRD's FR-47, line 1347: shipped by Epic 8 |
| `WARDEN-REQ-48` (FR-48) | 12.2 | the PRD's FR-48, line 1354: shipped by Epic 12; 12.2 realizes `WARDEN-CAP-18` |
| `WARDEN-REQ-49` (FR-49) | 12.1, 12.3 to 12.6 | the PRD's FR-49, line 1361: shipped by Epic 12; those entries realize `WARDEN-CAP-19` to 22 |
| `WARDEN-REQ-50` (FR-50) | 13.1, 13.2 | the PRD's FR-50, line 1369: shipped by Epic 13 |
| `WARDEN-CAP-1` | 1.1, 1.6, 1.8 | the entries cover FR-28, 20, 29 and 31, whose arrows name it; `archive-v6/epics.md` line 100 (`### FR Coverage Map`) gives those FRs to Epic 1 |
| `WARDEN-CAP-3` | 2.4, 2.5 | FR-6, 15, 16 and 7, through line 100 (Epic 2) |
| `WARDEN-CAP-4` | 1.3, 1.5, 2.4, 2.5, 2.6, 6.2, 6.3, 6.4, 6.7 | FR-8 to 13, 32, 34 and 36, through line 100 |
| `WARDEN-CAP-7` | 1.8, 4.1, 6.1 | FR-14, 17, 27 and 38, through line 100 |
| `WARDEN-CAP-9` | 3.3, 6.8 | FR-23 and 39, through line 100 |
| `WARDEN-CAP-10` | 5.2 | ruling (dq) names Epic 5; no FR's arrow names it; line 135 gives Epic 5 the NFRs, and line 134 names Story 5.2 "fleet determinism" |
| `WARDEN-CAP-11` | 2.5, 6.3, 6.4, 6.5, 6.7 | FR-11, 12 and 34 to 36, through line 100 |

**The waits (ruling (dr)):**
- Entry 26.2's `after` drops `25.4` and gains a `notes` line that names `archive-v6/epics.md:1485` and (dr).
- Epic 26's declared `after` on Epic 25 goes.
- Epic 26's table moves before Epic 25's: the build order is now 27, 26, 25.
- Every other wait stays as the archive gives it.

The story file's `surface` gains warden's `.memlog.md`, which holds one bookkeeping `(event by claude) Surface reconcile`
line naming rulings (dj), (dq) and (dr). It moves no requirement or invariant line. The story file's Notes record both
rulings as `Decision:` lines.

**After batch D:**
- `tickets.py trace`: `clean: true`; 79 ids declared, none uncovered; no dangling cover, covers drift or plan gap.
- `tickets.py status`: no `undeclared_after`, `order_conflict` or `unpinned_after`; 103 tickets (101 `done`, Story 39.1
  `review`, this Story `in-progress`).

**Plans touched in batch D** (31; 59 across the Story). These touched plans carry no `baseline_revision`, beyond the 24
above; none was written:

- `epic-a-web-face-for-the-compliance-factory/tickets/story-results-render-with-derived-progress-plan.md`
- `epic-a-web-face-for-the-compliance-factory/tickets/story-upload-runs-the-real-engines-async-plan.md`
- `epic-the-tea-advisory-reviews-the-diff-from-the-remot/tickets/story-a-tea-skip-on-a-missing-ref-reaches-the-report-plan.md`
- `epic-the-tea-advisory-reviews-the-diff-from-the-remot/tickets/story-the-tea-advisory-diffs-from-the-remote-tracking-plan.md`

**Checks at `6b7ccf585c`, each read from its own exit code:** `spec_lint.py --fail-on-findings` over the 41 files 0;
`spec-lint-check` 0 (no lint finding for warden); `ticket-trace-check` 0, and for warden it reports `ticket-trace: ok --
79 requirement ids declared, as many as the ticket's lines; the trace and the tree's order report no gap`;
`chain-currency-sweep-check -- --project pyforge-warden` 0; `memlog-fidelity-check` 0; `v6-planning-path-check` 0;
`pyforge-warden-test` 0 (264 passed); `pyforge-warden-live-test` 0 (151 passed); scribe's `test_spec_not_behind_memlog.py`
0 (26 passed).

**Readers after batch D (advisory).** Doctor's `chain-completeness` reports nothing for warden; at the start it named 9
capabilities. Doctor's `capability-effect` `no-surface-line` WARNs for warden grow from 2 to 17: each capability now
covered by Stories whose plans carry no `Surface:` line (`WARDEN-CAP-1`, 3, 4, 7, 9, 10, 11, 13 to 15, 18 to 23 and
25). Doctor's `ticket-trace-baseline.json` still holds warden's former rows; shrinking it is the lead's.
