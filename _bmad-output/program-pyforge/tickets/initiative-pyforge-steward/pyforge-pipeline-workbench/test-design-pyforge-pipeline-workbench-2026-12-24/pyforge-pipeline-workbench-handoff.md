---
title: 'TEA Test Design → BMAD Handoff Document'
version: '1.2'
workflowType: 'testarch-test-design-handoff'
inputDocuments:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-architecture.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md
sourceWorkflow: 'testarch-test-design'
generatedBy: 'TEA Master Test Architect'
generatedAt: '2026-12-24'
projectName: 'pyforge-pipeline-workbench'
---

# TEA → BMAD Integration Handoff

## Purpose

For whoever slices the first release into Stories: which risks each epic carries, which gates close it, and the acceptance criteria that the P0 and P1 scenarios give. Run is sliced first (ruling 25), and the thin path and its four epics are sliced before the trials are read (ruling 55). A trial's result may rewrite a Story. What may be built before then does not change. Nothing here mints a Story or an epic number; `E..` are the PRD's.

## TEA Artifacts Inventory

| Artifact | Path | BMAD Integration Point |
| --- | --- | --- |
| Test Design Document | [test-design-qa.md](test-design-qa.md) and [test-design-architecture.md](test-design-architecture.md) | Epic quality requirements, story acceptance criteria |
| Risk Assessment | (embedded in test design) | Epic risk classification, story priority |
| Coverage Strategy | (embedded in test design) | Story test requirements |

## Epic-Level Integration Guidance

### Risk References

Risks with a P0 or P1 scenario, by the epic that should carry their mitigation.

| Stage | Epic | P0 risks | P1 risks |
| --- | --- | --- | --- |
| Run | E22 | R-026, R-033, R-021 | R-010, R-033, R-041 |
| Run | E01 | R-015, R-027, R-028, R-030, R-031, R-032, R-033, R-036, R-043 | R-006, R-029, R-042 |
| Run | E16 | R-013, R-020 | R-002 |
| Run | E19 | R-004, R-025, R-038 | R-001, R-024 |
| Watch | E02 | R-011, R-035 | R-009, R-012, R-016 |
| Watch | E03 | R-034 | R-008 |
| Watch | E20 | R-020, R-032 | |
| Watch | E18 | | R-037 |
| Watch | E21 | R-019 | R-019 |
| Repeat | E04 | R-017, R-039 | |
| Repeat | E05 | R-032 | R-040 |
| Repeat | E07 | R-005 | |

R-011 is listed under E02 and binds every epic that ships a page. `E17`, `E08` and `E06` carry no risk of their own; they are held by the gates below.

### Quality Gates

Gate texts are in the QA document's Exit Criteria.

| Epic | Gates | Before its first Story |
| --- | --- | --- |
| E22 | QG-001 to QG-007 | Access matrix (pyforge-pipeline-workbench:AD-59). The trademark search of the PRD's decision *Name* falls before release Run publishes anything (rulings 70 and 111). The check of INV-23 falls earlier: the operator runs it before each push, from the first code on (ruling 73, pyforge-pipeline-workbench:AD-56), as a pre-push hook on the operator's machine (ruling 108) |
| E01 | QG-001 to QG-009 | Thin path, containment trial, reference run |
| E16 | QG-001 to QG-007, QG-009 | No trial. It is built beside the thin path, with the sign-in and registration it needs from `E22` (ruling 30) |
| E19 | QG-001 to QG-007, QG-009 | Reference run |
| E02, E03, E20, E18, E21 | QG-001 to QG-007, QG-010 | Runner proof (`E02` line 5) |
| E04 | QG-001 to QG-003, QG-011 | Store trial |
| E05, E07, E17 | QG-001 to QG-007, QG-011 | Offline access proof (`E05`) |
| E08, E06 | QG-001 to QG-007, QG-012 | Restore on a clean machine |

For the Run epics, read: before a Story is built (ruling 55).

## Story-Level Integration Guidance

### P0/P1 Test Scenarios → Story Acceptance Criteria

Each line is one observable response. The scenario ID stays with the Story that builds it. Until `E05` the product makes
one account (ruling 29), so a check that needs another person or a lost grant uses accounts and grants that the test
suite makes.

#### All stages

- P0-003 (R-011): When a person completes a console step by keyboard or screen reader, the console shall let that step be finished.
- P0-017 (R-033): If a caller holds no grant, then the service shall refuse the operation through every way in.
- P0-027: While a flag is off, the service shall refuse that capability's acts.
- P0-027: While a flag is off, the service shall keep every permission, approval and audit check in force.
- P0-028: A commit that brings the product's code to this public repository shall contain no known name or file of the
  concept repository.
- P1-018: The service shall offer an API route for every console operation.
- P1-021: When the service refuses or ends something, the service shall name the reason.
- P1-021: When the service refuses or ends something, the service shall name one next act.
- P1-022: While API version 1 is supported, the build shall show any removed or changed field.
- P1-023: While a page is in a state of the design's tables, the console shall show that state's words, shape and actions.
- P1-024: The console and service shall let the first-release steps of the journeys complete.

#### Run: E22

- P0-009 (R-021): If any service role tries to change or delete an audit event, then the database shall refuse.
- P0-009 (R-021): When two processes add audit events at once, the database shall keep one unbroken chain.
- P0-011 (R-026): When a shell runs as a service account, the host shall allow only what the declared matrix lists, and
  no secret of another account.
- P0-011 (R-026): After an install, the host shall run no process of the product as root, and each container under the
  account for runs.
- P0-017 (R-033): If somebody tries to sign up, then the service shall refuse it through every way in.
- P1-006 (R-010): Where the service is installed without root, the service shall label each page and run record as a trial with weaker isolation.
- P1-013 (R-041): If a prerequisite is missing, then the installer shall name it before it changes the machine.
- P1-013 (R-041): If a secret holds a published default value, then the service shall refuse to start.
- P1-029 (R-033): If a token has expired, was ended or asks for more than its holder may do, then the service shall
  refuse it.
- P1-029 (R-033): When a person makes or ends a token, the service shall record an audit event.

#### Run: E01

- P0-005 (R-015): When project code tries to read a service file, secret or database, the job shall give it nothing.
- P0-012 (R-027): When project code tries to reach another job, the host shall refuse.
- P0-013 (R-028): If a run tries to reach a host that is not listed, then the gateway shall refuse the connection.
- P0-013 (R-028): If a run could not reach a host, then the run page shall name that host.
- P0-014 (R-030): If a message on a door claims another run or project, then the gateway shall refuse it.
- P0-015 (R-031): If a job sends an absolute name, a name with `..` or a link, then the gateway shall refuse it.
- P0-015 (R-031): If a repository address or lock is outside the rules, then the service shall refuse it.
- P0-015 (R-031): If a lock names a package only as source and no owner has allowed it, then the service shall refuse
  the run and name the package.
- P0-016 (R-032): If a commit is on no listed branch, then the service shall refuse the run.
- P0-016 (R-032): When an owner takes a branch off the list, the service shall refuse the commits that no other listed
  branch held.
- P0-032 (R-033): If somebody who is no owner of a project tries to change its repository address, then the service shall
  refuse it through every way in.
- P0-032 (R-033): When an owner changes a project's repository address, the service shall record an audit event.
- P0-032 (R-033): If no listed branch at a new repository address holds a commit, then the service shall refuse a new run
  of it.
- P0-020 (R-036): If a run exits zero and the pipeline did not end, then the supervisor shall set `failed` with reason `ended_early`.
- P0-023 (R-043): When a project asks for a result that another project made, the service shall not serve it.
- P0-024: The service processes shall load neither Kedro nor project code.
- P0-025: If the commit, package lock, parameters or a pinned input version is not fixed, then the run engine shall refuse the run. For the parameters no refusal is tested: the next
  line is the proof (ruling 101).
- P0-025: When a run starts, the job shall receive the values of its fixed request.
- P0-025: If the code, a file or the rows that a job gets are not those that its orders name, then the runner shall fail
  the run.
- P1-003 (R-006): If the processes of a run are gone, then the supervisor shall set an end state within 5 minutes while the service is up.
- P1-010 (R-029): If a run passes a limit or quota other than the processor limit, then the supervisor shall stop that run
  and name the limit. At the processor limit the run is slowed down, and only its time limit ends it (ruling 83). For the
  disk this holds only if the containment trial has found a way to read what a job uses.
- P1-010 (R-029): While the supervisor is down, the kernel shall hold the default disk limit and the ceiling.
- P1-010 (R-029): If a request asks for more memory than the machine's budget, or a disk limit for more than the
  ceiling, then the service shall refuse it and name the bound.
- P1-010 (R-029): While one run floods or fills, the service shall keep accepting the other runs' saves.
- P1-014 (R-042): When a project uses Kedro 1.9.0 or the newest 1.x and a `pixi.lock`, the run engine shall complete its
  run.
- P1-015: If a request sets requester, state, time or result, then the service shall reject it.
- P1-031: While release Watch is not out, the service shall refuse a request that carries parameter values.
- P1-033 (R-029): If a job of the short lane passes its time limit, then the supervisor shall end it and start the next
  one.
- P1-025: The coverage manifest shall report a test for each numbered line of `E22`, `E01`, `E16` and `E19`, moved and
  held lines left out.

#### Run: E16

- P0-004 (R-013): While a fact was reported, the service shall show it as reported on every page, API answer and export.
- P0-004 (R-013): While a page has lost its connection, the console shall show each state with the time it was last known.
- P1-002 (R-002): When a pipeline reports through the hook, the service shall show one run marked as reported.
- P1-002 (R-002): If the service does not answer, then the hook shall let the pipeline go on.
- P0-029 (R-020): When a project names a parameter as sensitive, the hook shall send its name and not its value.
- P1-029 (R-033): If a reporting token has been ended, then the service shall refuse the next report that uses it.
- P1-030 (R-002): While a reported run goes on, the service shall show it as `running`, whatever its nodes do.
- P1-030 (R-002): If a reported run is silent for 3 minutes while the service is up, then the service shall show it as
  `lost`.
- P1-030 (R-002): When a `lost` run reports again, the service shall keep the state and show the late report beside it.

#### Run: E19

- P0-001 (R-004): When a person asks for the latest version on a day, the console shall name the run or upload that made it.
- P0-010 (R-025): When two requested runs carry one dataset, the store shall end with both additions.
- P0-010 (R-025): When an owner imports a file while a run carries its dataset, the console shall say that the version
  of that run does not hold the import.
- P0-021 (R-038): When a run succeeds, the store shall hold a version of every dataset that its nodes saved.
- P0-021 (R-038): If a run ends before a node has finished, then the store shall keep no version from that node.
- P0-026: If a project tries to overwrite or prune another project's dataset, then the store shall refuse.
- P0-026: If a project reads another project's dataset without a grant, then the store shall refuse.
- P1-001 (R-001): When a reference pipeline runs in the product, the run engine shall complete it with no node or catalog change.
- P1-009 (R-024): If free disk is below the floor, then the gateway shall take no more bytes.
- P1-009 (R-024): While the disk is at its floor, the service shall still write states, logs and audit events.
- P1-009 (R-024): If the whole ceiling is not free, then a run with a raised disk limit shall wait in the queue and say
  why.
- P1-016: If an import comes with a token or an old sign-in, then the service shall refuse it.
- P1-017: When an owner's prune removes a version's data, the store shall keep its ledger row marked as pruned.
- P1-017: When an owner orders a prune, the store shall first show what will go, and then remove nothing else.

#### Watch: E02, E03, E20, E18, E21

- P0-007 (R-019): If an upgrade fails, then the installer shall leave the earlier release startable with its data.
- P0-007 (R-019): When an administrator restores a backup, the service shall open an old run.
- P0-007 (R-019): If a backup carries another signature than the install's own, then the restore shall refuse it.
- P0-007 (R-019): When an upgrade runs, the service shall keep each connection that a live run holds through the relay.
- P0-007 (R-019): Without the recovery key, a backup shall show nothing that can be read.
- P0-007 (R-019): When a backup, or an upgrade that changes neither a unit nor an account, runs, the installer shall
  need no root access.
- P0-008 (R-020): When a stored secret's value appears in log text or an error message, the run engine shall mask it before anyone reads it.
- P0-008 (R-020): The supervisor shall give a project's secrets to that project's `run` jobs only.
- P0-018 (R-034): If a form value changes what the catalog reads, writes or loads beyond the two exceptions of pyforge-pipeline-workbench:AD-16, then the service shall refuse the request.
- P0-018 (R-034): If an owner names the type or the credentials of a dataset for a form, then the service shall refuse.
- P0-019 (R-035): When project text is shown, the console shall show it as text.
- P0-019 (R-035): When a viewer page tries to reach the console's cookie or API, the browser shall refuse.
- P0-029 (R-020): If a request sets a parameter that the project names as sensitive, then the service shall refuse it
  and store no value.
- P0-029 (R-020): When a timer's newest commit names one of its parameters as sensitive, the service shall erase the
  value and refuse the start.
- P0-030 (R-032): When a project's repository address has changed, the service shall treat each secret entered before as
  not set.
- P1-004 (R-008): While the service is at the estate's own load, the console shall show a usable project, run or dataset
  page within 1 s at the 95th percentile (ruling 35).
- P1-005 (R-009): While the service is at the estate's own load, the console shall show a written line within 3 s at the
  95th percentile (ruling 35).
- P1-007 (R-012): If the log passes its limit, then the stored log shall mark the cut.
- P1-008 (R-016): When a node changes state, the console shall show that state under each of the three runners.
- P1-011 (R-037): When a timer fires, the service shall request one run with its setter's rights at that moment.
- P1-011 (R-037): If three starts in a row are refused for a cause that only a person can remove, then the service shall
  pause the timer.
- P1-031: If a request with parameter values names no commit that the service has read, then the service shall refuse it
  and name the operation that reads one.
- P1-032 (R-019): Where a place for backups is named, the product shall make one each day.
- P1-032 (R-019): When an administrator restores the last backup on a clean reference machine, the service shall answer
  within 4 hours.
- P1-026: The coverage manifest shall report a test for each numbered line of `E02`, `E03`, `E20`, `E18` and `E21`,
  moved and held lines left out.

#### Repeat: E04, E05, E07, E17

- P0-002 (R-005): When a person replays a run, the run engine shall load the original's input versions.
- P0-002 (R-005): When a replay output differs, the service shall report it as different or not comparable with the reason.
- P0-006 (R-017): When a project loads a version, the store shall return the saved values, types, names, order and missing marks.
- P0-006 (R-017): If the store cannot return a column unchanged, then the store shall refuse the save and name the column.
- P0-022 (R-039): The store shall take as latest no version from a failed run or a replay.
- P0-022 (R-039): When two runs of one pipeline end in another order than they started, the store shall take as latest
  the version that was held last.
- P0-030 (R-032): If no listed branch at a new repository address holds the commit of a run, then the service shall
  refuse the replay and name the cause.
- P0-031 (R-032): While a commit is blocked, the service shall refuse every new run of it, by page, API, timer and
  replay.
- P0-031 (R-032): When an owner blocks a commit, the service shall end each of its runs that waits as `cancelled`.
- P0-031 (R-032): When an owner lifts a block, the service shall accept a run of that commit again.
- P1-012 (R-040): When a person leaves a group at the provider, the service shall refuse that person's access within 5 minutes.
- P1-019: If a chosen part does not load or answer, then the service shall refuse the act that needs it.
- P1-019: Where a part weakens a guarantee, the service shall name it on every run that the part touched.
- P1-027: The coverage manifest shall report a test for each numbered line of `E04`, `E05`, `E07` and `E17`, moved and
  held lines left out.

#### Prove: E08, E06

- P1-020: When a bundle is exported, the service shall print on its first page the runs and dataset versions it was made from.
- P0-009 (R-021): If a bundle is edited and given fresh digests, or signed with another key, then verification shall
  fail.
- P0-009 (R-021): When an administrator has retired a signing key, a bundle signed with it before shall still verify.
- P0-009 (R-021): If a bundle was signed with a key that an administrator reported lost, then the check shall name it as
  doubtful.
- P1-004 (R-008): While the service is at the reference load, the console shall show a usable project, run or dataset
  page within 1 s at the 95th percentile (ruling 35).
- P1-005 (R-009): While the service is at the reference load, the console shall show a written line within 3 s at the
  95th percentile (ruling 35).
- P1-014 (R-042): When a project uses a `uv.lock`, the run engine shall complete its run (ruling 33).
- P1-028: The coverage manifest shall report a test for each numbered line of `E08` and `E06`, moved and held lines left
  out.

### Data-TestId Requirements

Tests select by role and accessible name first, so that they also check the names. A `data-testid` is wanted only where no role carries the meaning:

| `data-testid` | On | Why |
| --- | --- | --- |
| `fixed-four-commit`, `-lock`, `-parameters`, `-inputs` | The strip of four | The same order on every page |
| `fact-mark` | Each observed or reported mark | R-013 |
| `run-state`, `state-as-of` | State word and its time | R-006, R-013 |
| `node` with the node's name | Graph node and list row | Graph against list |
| `log-line` with its number | Each log line | Lost or repeated lines |
| `refusal-code` | A refusal notice | INV-30 |
| `trial-label` | The foot of every page | R-010 |
| `written-by` | A dataset version's run link | R-004 |

## Risk-to-Story Mapping

| Risk ID | Category | P×I | Recommended Story/Epic | Test Level |
| --- | --- | --- | --- | --- |
| R-001 | TECH | 3×2 | E19, E01 | E2E |
| R-002 | OPS | 2×2 | E16 | E2E |
| R-003 | OPS | 2×1 | E22, E06 | E2E |
| R-004 | DATA | 2×3 | E19 | Integration |
| R-005 | DATA | 2×3 | E07 | E2E |
| R-006 | TECH | 2×3 | E01 | E2E |
| R-007 | BUS | 2×2 | E08 | E2E |
| R-008 | PERF | 2×2 | E03, E02 | E2E |
| R-009 | PERF | 2×2 | E02 | E2E |
| R-010 | SEC | 2×2 | E22 | E2E |
| R-011 | BUS | 2×3 | Every epic with a page | E2E |
| R-012 | DATA | 2×2 | E02 | Integration |
| R-013 | BUS | 2×3 | E16, E02, E08 | API |
| R-014 | BUS | 2×1 | E22, E17 | Component |
| R-015 | SEC | 3×3 | E01 | E2E |
| R-016 | TECH | 2×2 | E02 | E2E |
| R-017 | DATA | 3×3 | E04 | Integration |
| R-018 | PERF | 2×2 | E04 | Integration |
| R-019 | OPS | 2×3 | E21 | E2E |
| R-020 | SEC | 3×3 | E20, E01 | E2E |
| R-021 | SEC | 2×3 | E22, E08 | Integration |
| R-022 | PERF | 2×2 | E01 | E2E |
| R-023 | BUS | 2×2 | E08 | API |
| R-024 | OPS | 3×2 | E21, E01 | Integration |
| R-025 | DATA | 2×3 | E19 | Integration |
| R-026 | SEC | 2×3 | E22 | E2E |
| R-027 | SEC | 2×3 | E01 | E2E |
| R-028 | SEC | 3×3 | E01 | E2E |
| R-029 | SEC | 3×2 | E01 | E2E |
| R-030 | SEC | 2×3 | E01, E19 | Integration |
| R-031 | SEC | 2×3 | E01 | Integration |
| R-032 | SEC | 2×3 | E01, E20, E05 | E2E |
| R-033 | SEC | 2×3 | E22, then every epic | API |
| R-034 | SEC | 2×3 | E03 | API |
| R-035 | SEC | 2×3 | E02 | E2E |
| R-036 | DATA | 2×3 | E01 | E2E |
| R-037 | TECH | 2×2 | E18 | Integration |
| R-038 | DATA | 2×3 | E19, E04 | E2E |
| R-039 | DATA | 2×3 | E04, E07 | Integration |
| R-040 | SEC | 2×2 | E05 | API |
| R-041 | OPS | 2×2 | E22 | E2E |
| R-042 | TECH | 2×2 | E01 | E2E |
| R-043 | SEC | 2×3 | E01 | E2E |
| R-044 | TECH | 2×2 | E22 | E2E |
| R-045 | TECH | 3×1 | E02 | E2E |

## Recommended BMAD → TEA Workflow Sequence

1. **TEA Test Design** (`TD`) → produces this handoff document
2. **BMAD Create Epics & Stories** → consumes this handoff, embeds quality requirements
3. **TEA ATDD** (`AT`) → generates acceptance tests per story
4. **BMAD Implementation** → developers implement with test-first guidance
5. **TEA Automate** (`TA`) → generates full test suite
6. **TEA Trace** (`TR`) → validates coverage completeness

## Phase Transition Quality Gates

| From Phase | To Phase | Gate Criteria |
| --- | --- | --- |
| Test Design | Epic/Story Creation | All P0 risks have mitigation strategy |
| Epic/Story Creation | ATDD | Stories have acceptance criteria from test design |
| ATDD | Implementation | Failing acceptance tests exist for all P0/P1 scenarios |
| Implementation | Test Automation | All acceptance tests pass |
| Test Automation | Release | Trace matrix shows ≥80% coverage of P0/P1 requirements |

The stage gates `QG-001` to `QG-012` are stricter than the last row: `QG-003` asks for every numbered line and invariant in scope.
