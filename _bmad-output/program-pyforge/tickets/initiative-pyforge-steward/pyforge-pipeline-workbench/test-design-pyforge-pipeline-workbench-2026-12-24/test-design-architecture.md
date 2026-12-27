---
workflowStatus: 'completed'
totalSteps: 5
stepsCompleted:
  - step-01-detect-mode
  - step-02-load-context
  - step-03-risk-and-testability
  - step-04-coverage-plan
  - step-05-generate-output
lastStep: 'step-05-generate-output'
nextStep: ''
lastSaved: '2026-12-25'
workflowType: 'testarch-test-design'
inputDocuments:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/ux-system-pyforge-pipeline-workbench.md
  - docs/dreams/pyforge-pipeline-workbench.md
  - docs/reference/library-llms-full.md
---

# Test Design for Architecture: PyForge Pipeline Workbench

**Purpose:** Architectural concerns, testability gaps and NFR requirements for the team that will build the first release. It is a contract between test design and engineering on what must exist before test development begins.

**Date:** 2026-12-24, brought into line on 2026-12-25 with PRD 1.15.0, spine 1.7.0, the design's version 1.5.0 and rulings 27 to 113
**Author:** Murat, Master Test Architect
**Status:** Architecture Review Pending
**Project:** PyForge Pipeline Workbench (`pyforge-pipeline-workbench` is the working name of its plan)
**PRD Reference:** [PRD](../prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md)
**ADR Reference:** [Architecture spine](../arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md)

Nothing is built. Every test in these documents is planned, and none has run.

---

## Executive Summary

**Scope:** system-level test design for the first release, stages Run, Watch, Repeat and Prove (`E22`, `E01` to `E08`, `E16` to `E21`). Later releases appear only where the first release must keep a door open.

**Business Context** (from PRD):

- **Revenue/Impact:** none. The first customer is the operator's own estate (ruling 14).
- **Problem:** a team cannot see, repeat or account for its Kedro runs.
- **GA Launch:** no date. Each stage is installed on the estate as soon as it is done.

**Architecture** (from the spine):

- **Untrusted project code:** one sealed rootless Podman container for each job, with one door to the service (pyforge-pipeline-workbench:AD-6, pyforge-pipeline-workbench:AD-9, pyforge-pipeline-workbench:AD-10).
- **One writer:** only the gateway writes the store; a run holds no database login (pyforge-pipeline-workbench:AD-30).
- **Record first:** what a run depends on is fixed under one digest before it starts, and each fact is marked observed or reported (pyforge-pipeline-workbench:AD-15, pyforge-pipeline-workbench:AD-18).

**Expected Scale** (reference load, proposed and not measured): 100 projects, 10,000 stored runs, 50 people watching, 20
runs at once at 512 MB each, on 4 processors and 16 GB. It applies from release Prove on; until then the estate's own
load stands in for it (ruling 35).

**Risk Summary:**

- **Total risks**: 47
- **High-priority (≥6)**: 29, of which 4 score 9. Rulings 39 to 42 moved none of them
  ([why](#scores-after-rulings-39-to-42))
- **Test effort**: about 652 test cases in 77 scenarios; about 23 to 37 weeks for one engineer, 13 to 21 weeks for two
  `[ASSUMPTION: a person writes the tests; nobody has estimated any epic]`

---

## Quick Guide

### BLOCKERS - Team Must Decide (Can't Proceed Without)

**Pre-Implementation Critical Path** - these must be done before integration tests can be written.

1. **R-015, R-027, R-028: trials before the build** - Build the thin path, run the containment trial and the reference run,
   and record a pass or fail on every row before the rest of release Run is built. `E16`, with the sign-in and
   registration it needs from `E22`, is built beside the thin path (ruling 30). Run is sliced into Stories before
   the trials are read, and a trial's result may rewrite a Story (ruling 55). The pass and fail lines are in the QA
   document (recommended owner: Winston with the `E01` owner).
2. **Testability seams** - Add the six seams in [Blockers to Fast Feedback](#1-blockers-to-fast-feedback-what-we-need-from-architecture) to the spine. Answered: pyforge-pipeline-workbench:AD-72 takes all six (ruling 81). Without them the time-based, crash-based and network-based rules cannot be tested on purpose (recommended owner: Winston).
3. **R-044: second machine** - Ruling 48 settles the hosts of the trials: the estate workstation, and a local virtual
   machine set up by the root step. The trials run there by hand, and a runner of the estate's own waits until the
   product's folder has a private repository (ruling 59). Ruling 60 gives the product no repository of its own, so what
   the runner waits for is open, and the operator decides it. Answered for the second machine that Run needs at its end:
   the operator runs it by hand, as a second virtual machine on the workstation (ruling 79). No stage waits for a host
   with SELinux: such a host is called untested until the containment trial has passed on one (recommended owner:
   Steward and the operator).
4. **Missing pass lines** - Ruling 100 says which properties INV-31 covers. Still to set, before release Prove: the run
   caps that let the reference load start (pyforge-pipeline-workbench:AD-22). The disk has its line now: the kernel holds the default
   limit and a ceiling (pyforge-pipeline-workbench:AD-9). Each OKR band is a proposal until its figure has been measured (ruling 35)
   (recommended owner: Winston, design).
5. **OKR-11 counter** - Answered: atlas builds the reference project's run counter, as a hook of its own (ruling 105). It must not use the product's hook, or the measure reads 100% by construction (recommended owner: John with the project's keeper).

**What we need from team:** items 2, 3 and 5 are answered, and so is what item 4 asks for release Run. Item 1 is left: until it is done, test development for the rest of Run is blocked.

### HIGH PRIORITY - Team Should Validate (We Provide Recommendation, You Approve)

1. **R-020: masking** - Answered by pyforge-pipeline-workbench:AD-23: the pieces of a line are joined, then the values that the job
   got are masked, and only then is a line numbered and cut. P0-008 tests it.
2. **R-021: audit chain** - Answered by pyforge-pipeline-workbench:AD-45: one function in the database adds every event and locks the
   end of the chain. P0-009 tests it with three roles at once.
3. **R-008, R-009: where time is measured** - Answered by the spine's table of OKRs: page time in the browser, and log
   delay up to the moment at which a watching browser shows the line.
4. **R-015: where destructive trials run** - Answered by rulings 77 and 78, for the rows that read the host or reach for
   other hosts too: run the disk-fill, inode, flood and fork rows only on the disposable virtual machine, and not on the
   estate workstation, which is the spine's other host (operator; before the trial).
5. **R-013: files in the commit** - Answered by ruling 97: a file read from the commit is recorded under the commit and not marked unpinned (INV-3, pyforge-pipeline-workbench:AD-21, `E19` line 9). This design tests that (John; `E19`).
6. **R-019: re-run of the installer** - Answered by ruling 86: the installer never initialises over an existing database (Winston; `E22`).

**What we need from team:** nothing more; items 4 to 6 are answered.

### INFO ONLY - Solutions Provided (Review, No Decisions Needed)

1. **Test strategy**: unit and PostgreSQL tests on every change; real containers on every change in trial mode; the two trials by hand (ruling 59); a whole installed machine nightly; two machines weekly and before a stage.
2. **Tooling**: pytest, pytest-django, playwright-python (Chromium). The gaps are listed in the QA document.
3. **Tiered CI/CD**: every change (about 15 minutes), nightly (about 3 hours), weekly (about 6 hours), before a stage (about 2 working days with the manual walks).
4. **Coverage**: 77 scenarios, P0 to P3, with a map of all 31 invariants.
5. **Quality gates**: 12 machine-checkable gates, `QG-001` to `QG-012`, in the QA document's Exit Criteria.

**What we need from team:** review and acknowledge.

---

## For Architects and Devs - Open Topics

### Risk Assessment

**Total risks identified**: 47 (29 high-priority score ≥6, 16 medium, 2 low).

Risk IDs are numbered by where the gap first appears: the PRD first, then the spine. A row's source is in brackets. "Trial" means the spine's table under "What must be proved first".

#### High-Priority Risks (Score ≥6) - IMMEDIATE ATTENTION

| Risk ID | Category | Description | Probability | Impact | Score | Mitigation | Owner | Timeline |
| --- | --- | --- | ---: | ---: | ---: | --- | --- | --- |
| **R-001** | TECH | Reference pipelines do not run unchanged: 0 of 12 run here today, so the first customer gets no use [OKR-10; reference run] | 3 | 2 | **6** | Reference run | `E01`, `E19` | Run |
| **R-004** | DATA | A figure or version names a run that did not make it, so a reviewer follows a false path [OKR-14 counter-metric] | 2 | 3 | **6** | Ledger keys and "latest" rules | `E19`, `E04` | Run |
| **R-005** | DATA | A replay reports a match that is not one, or a miss with no cause, so the record is believed wrongly [OKR-4] | 2 | 3 | **6** | Pins at the door, one digest | `E07` | Repeat |
| **R-006** | TECH | A run still shows `running` after its processes are gone, and blocks later runs that write the same dataset [OKR-5; pyforge-pipeline-workbench:AD-17, pyforge-pipeline-workbench:AD-22] | 2 | 3 | **6** | Repair loop | `E01` | Run |
| **R-011** | BUS | The console shuts out a keyboard or screen-reader user: no scanner and no screen reader has been run [open accessibility failures; design] | 2 | 3 | **6** | Scanner chosen, walks each stage (no screen-reader walk at Run, ruling 109) | Design, epic owners | Run |
| **R-013** | BUS | A page, record or bundle says more than the service knows: reported read as observed, a stale `running`, a replay read as a promise [interface bar; INV-24] | 2 | 3 | **6** | Mark on every field and view | `E16`, `E08` | Run |
| **R-015** | SEC | Project code escapes its job and reaches a service file, secret or database: isolation is untried, and each run has a container and no virtual machine [containment trial; ruling 40] | 3 | 3 | **9** | Containment trial | `E01` | Before Run |
| **R-017** | DATA | A stored value, type or column comes back changed: a plain JSON round trip changed integer, date and missing values [store trial; JSONB risk] | 3 | 3 | **9** | Closed type list, refuse the rest | `E04` | Repeat |
| **R-019** | OPS | An upgrade or restore loses the database, kept files or keys: no restore has been proved [restore precondition; pyforge-pipeline-workbench:AD-55] | 2 | 3 | **6** | Back up first, add-only migrations | `E21` | Watch |
| **R-020** | SEC | A stored secret reaches a log, record, page, image, view or error: masking goes by value only [INV-12 limit; pyforge-pipeline-workbench:AD-12, pyforge-pipeline-workbench:AD-23] | 3 | 3 | **9** | Narrow secret reach, mask before split | `E20`, `E01` | Watch |
| **R-021** | SEC | An audit event or a bundle that was altered after it was written still passes; a false one from a component that somebody has taken over is accepted [pyforge-pipeline-workbench:AD-45, pyforge-pipeline-workbench:AD-50; ruling 41] | 2 | 3 | **6** | Serialised chain, signed manifest | `E22`, `E08` | Run |
| **R-024** | OPS | Kept environments, records and logs fill the disk: one environment is 2.1 GB, about 110 GB a year at one new lock a week [disk risk; pyforge-pipeline-workbench:AD-13, pyforge-pipeline-workbench:AD-65] | 3 | 2 | **6** | Quotas, floor, forecast, prune order | `E21` | Run |
| **R-025** | DATA | Two queued runs build on the same old version and one addition is lost [INV-2; pyforge-pipeline-workbench:AD-15, pyforge-pipeline-workbench:AD-22] | 2 | 3 | **6** | Carried versions fixed at claim | `E19` | Run |
| **R-026** | SEC | An account of the service opens a file, key or socket that the declared matrix does not give it, so that one flaw opens at once what six accounts keep apart [pyforge-pipeline-workbench:AD-59; ruling 41] | 2 | 3 | **6** | Account per process | `E22` | Before Run |
| **R-027** | SEC | A job reaches another job's process, door or workspace [threat model; pyforge-pipeline-workbench:AD-8] | 2 | 3 | **6** | Slots, one socket per job | `E01` | Before Run |
| **R-028** | SEC | A run reaches an unlisted host or a private address through a relay written for this product [threat model; pyforge-pipeline-workbench:AD-10] | 3 | 3 | **9** | Deny by default, resolve in gateway | `E01` | Before Run |
| **R-029** | SEC | One run exhausts processors, memory, disk, inodes, door or log and stops other projects [threat model; pyforge-pipeline-workbench:AD-9, pyforge-pipeline-workbench:AD-60] | 3 | 2 | **6** | Limits and quotas held outside | `E01` | Run |
| **R-030** | SEC | Project code forges a version, a state or another project's data through its door [threat model; pyforge-pipeline-workbench:AD-17, pyforge-pipeline-workbench:AD-30] | 2 | 3 | **6** | Gateway writes; exit decides | `E01`, `E19` | Run |
| **R-031** | SEC | A hostile repository, lock, file name or link attacks `git`, a build script, a parser or a service path [threat model; pyforge-pipeline-workbench:AD-46, pyforge-pipeline-workbench:AD-62] | 2 | 3 | **6** | Fetch and build in jobs; checked names | `E01` | Run |
| **R-032** | SEC | A branch or address that nobody listed, code from an earlier address or, from `E05` on, a commit that an owner blocked runs with the project's secrets [threat model; pyforge-pipeline-workbench:AD-12, pyforge-pipeline-workbench:AD-46; ruling 42] | 2 | 3 | **6** | Listed branches and hosts, secrets kept to their address, blocked commits | `E01`, `E05` | Run |
| **R-033** | SEC | A person, token or way in acts or reads without the grant [threat model; pyforge-pipeline-workbench:AD-4, pyforge-pipeline-workbench:AD-44, pyforge-pipeline-workbench:AD-64] | 2 | 3 | **6** | One check, registry walk | All | Run |
| **R-034** | SEC | A form value changes what the catalog reads, writes or loads [threat model; pyforge-pipeline-workbench:AD-16] | 2 | 3 | **6** | Resolve catalog twice, refuse differences | `E03` | Watch |
| **R-035** | SEC | Project text or a project's page acts as the person in the browser, or loads something from an unlisted host. That such a page can send away what it shows is accepted [threat model; pyforge-pipeline-workbench:AD-51, pyforge-pipeline-workbench:AD-52] | 2 | 3 | **6** | Text nodes, content policy, second host | `E02` | Run |
| **R-036** | DATA | A run that ended early reads as `succeeded` [pyforge-pipeline-workbench:AD-17] | 2 | 3 | **6** | Runner's end event required | `E01` | Run |
| **R-038** | DATA | A successful run loses its versions, for example when a project turns its logger down: the node-done signal wraps a private Kedro detail [pyforge-pipeline-workbench:AD-20, pyforge-pipeline-workbench:AD-31] | 2 | 3 | **6** | Seal all pending on success | `E19`, `E04` | Run |
| **R-039** | DATA | A replay or a failed run becomes "latest" and feeds the next run [pyforge-pipeline-workbench:AD-32] | 2 | 3 | **6** | One definition of latest | `E04`, `E07` | Repeat |
| **R-043** | SEC | One project gets or poisons another's code, image, snapshot or view through a kept result [pyforge-pipeline-workbench:AD-61] | 2 | 3 | **6** | Project in every key | `E01` | Before Run |
| **R-046** | OPS | A gate of the release passes though nobody looked: an empty lane, a line or a risk left out, a record that is stale [ruling 113] | 2 | 3 | **6** | A failing test for each way to green | `E19` | Run |
| **R-047** | OPS | A bad release is published: the tag, the version or a file is not what was rehearsed [ruling 110] | 2 | 3 | **6** | Planted cases, rehearsal, draft first, withdrawal | `E19` | Run |

#### Medium-Priority Risks (Score 3-5)

| Risk ID | Category | Description | Probability | Impact | Score | Mitigation | Owner |
| --- | --- | --- | ---: | ---: | ---: | --- | --- |
| R-002 | OPS | The reporting hook misses or splits runs, or fails or delays the pipeline it reports; under Dagster a run's end is missing or can be wrong [OKR-11 and its counter-metric; ruling 39] | 2 | 2 | 4 | Background send, bounded queue | `E16` |
| R-007 | BUS | A reviewer cannot answer the five questions from the bundle alone [OKR-6] | 2 | 2 | 4 | Contents check, watched sessions | `E08` |
| R-008 | PERF | Page time passes 1 s at the load of the release: the estate's own, and the reference load from Prove [OKR-7, unmeasured; ruling 35] | 2 | 2 | 4 | Cursor paging, load test | `E03` |
| R-009 | PERF | Log delay passes 3 s at the load of the release: the estate's own, and the reference load from Prove [OKR-8, unmeasured; ruling 35] | 2 | 2 | 4 | 250 ms chunks, load test | `E02` |
| R-010 | SEC | The trial install is weaker and some page or record does not say so [OKR-1 counter-metric] | 2 | 2 | 4 | Label from one setting | `E22` |
| R-012 | DATA | The stored log lacks lines that a run wrote and does not mark the cut [OKR-8 counter-metric; pyforge-pipeline-workbench:AD-23] | 2 | 2 | 4 | Named log driver, numbered lines | `E02` |
| R-016 | TECH | A node's state is wrong or missing under some runner: Kedro's documentation and source disagree on the parallel runner [`E02` line 5] | 2 | 2 | 4 | Test the three runners first | `E02` |
| R-018 | PERF | Rows save too slowly or take too much space [store trial; JSONB risk] | 2 | 2 | 4 | Store trial sets limits | `E04` |
| R-022 | PERF | Container start makes short runs slow: claim to first node over 10 s [deferred decision on cost] | 2 | 2 | 4 | Reference run, warm containers | `E01` |
| R-023 | BUS | Personal data in values, names or logs cannot be removed from a lasting record [deferred decision; ruling 112: release Run ships kept files with a warning, and counsel still reads the rule] | 2 | 2 | 4 | Guide says so; counsel | Operator |
| R-037 | TECH | A timer starts twice, never, or with rights its owner lost [pyforge-pipeline-workbench:AD-25] | 2 | 2 | 4 | One claim per timer and time | `E18` |
| R-040 | SEC | A person who lost access keeps it [pyforge-pipeline-workbench:AD-43] | 2 | 2 | 4 | Re-read groups, close streams | `E05` |
| R-041 | OPS | The installer changes a machine it should not, or a published default secret stays [pyforge-pipeline-workbench:AD-54] | 2 | 2 | 4 | Check before change | `E22` |
| R-042 | TECH | A Kedro or client version difference breaks a project's run [pyforge-pipeline-workbench:AD-57, pyforge-pipeline-workbench:AD-28] | 2 | 2 | 4 | One adapter, version matrix | `E01` |
| R-044 | TECH | Cross-account sockets or the rootless set-up fail on a supported host: oldest Podman, AppArmor. A host with SELinux is untested and not yet supported [containment trial, last row] | 2 | 2 | 4 | Two hosts in the trial; SELinux in a trial of its own | `E22` |
| R-045 | TECH | Kedro-Viz needs the rights of its host's origin, so that the viewers of all projects share one origin and one page can read what another left in the browser [pyforge-pipeline-workbench:AD-52] | 3 | 1 | 3 | The spike of `E02`; a path that nobody can guess | `E02` |

#### Low-Priority Risks (Score 1-2)

| Risk ID | Category | Description | Probability | Impact | Score | Action |
| --- | --- | --- | ---: | ---: | ---: | --- |
| R-003 | OPS | Install to first sample run takes over 60 minutes [OKR-1] | 2 | 1 | 2 | Document |
| R-014 | BUS | The build drifts from the design's tokens and five moments [interface bar; INV-31] | 2 | 1 | 2 | Document |

#### Scores after rulings 39 to 42

The rulings moved no score. The spine moved one: R-045.

- **R-002** (ruling 39): the reference project's Dagster jobs hold no step that reports the end, so each of their runs
  reads `lost`. That is known and marked, and nothing found starts those jobs. The probability stays 2.
- **R-015** (ruling 40): the container stays, and the probability is 3 until the trial has run. A flaw in the kernel or
  in Podman is accepted and not scored.
- **R-021 and R-026** (ruling 41): whoever has taken over `web`, `gateway`, `runs` or the database is assumed to get the
  secrets of every project that runs afterwards, and to be able to falsify a record. That is accepted and not scored.
  What is scored is an event that somebody altered later, and an account that opens more than the declared matrix gives
  it. The second can give away every stored secret and the signing key at once, so the impact stays 3.
- **R-032** (ruling 42): until `E05` a commit that a force-push took off its branch still runs while the branch is
  listed. That is accepted. From `E05` on, a blocked commit that runs is a defect.
- **R-044**: the trial has two hosts. A host with SELinux is not offered as supported before a trial of its own, so it
  no longer counts here.
- **R-045**: from 2 to 3. The spine says that Kedro-Viz probably needs the rights of its host's origin, and gets them if
  it does, so the probability is 3. The harm is to what a viewer left in the browser, so the impact stays 1.

#### Risk Category Legend

- **TECH**: Technical/Architecture (flaws, integration, scalability)
- **SEC**: Security (access controls, auth, data exposure)
- **PERF**: Performance (SLA violations, degradation, resource limits)
- **DATA**: Data Integrity (loss, corruption, inconsistency)
- **BUS**: Business Impact (UX harm, logic errors, revenue)
- **OPS**: Operations (deployment, config, monitoring)

---

### NFR Testability Requirements

**Purpose:** what the architecture must provide so that NFR validation can be automated later. Planning guidance, not an assessment.

| NFR Category | Threshold / Requirement | Current Design Support | Gap / Decision Needed | Planned Evidence |
| --- | --- | --- | --- | --- |
| Testability and automation | Every act is an operation with an API route (INV-22, pyforge-pipeline-workbench:AD-4, pyforge-pipeline-workbench:AD-47) | Supported | The six seams are decided (pyforge-pipeline-workbench:AD-72) and not built | Registry walk report |
| Test data | Synthetic only; no real secret | Partial | The bulk seeder is decided (pyforge-pipeline-workbench:AD-72) and not built; runs are never deleted, so hosts must be reset | Seeder log, secret scan |
| Scalability and availability | The estate's own load until Repeat, the reference load from Prove: 20 runs and 4 saves at once | Partial | Run caps of pyforge-pipeline-workbench:AD-22 have no values, needed before Prove; no availability target | Load report |
| Disaster recovery | Restore opens an old run, within 4 hours, with one day lost at most (`E21`, lines 9 and 10, *proposed*) | Partial | Neither value has been measured | Restore record |
| Security | INV-1, INV-4, INV-7 to INV-12, INV-14, INV-16, INV-17 | Partial: designed, untried | Trials not run; the access matrix for pyforge-pipeline-workbench:AD-59 is planned and not written | Hostile suite report, firewall log |
| Monitorability | Health is `ok`, `degraded` or `down` with a reason (pyforge-pipeline-workbench:AD-65) | Supported | Phase times of a run and stream send times must be stored | Health page, service log |
| QoS and QoE | OKR-7 1 s, OKR-8 3 s, OKR-5 5 min (Passable) | Partial | Each band is a proposal until measured (ruling 35) | Browser timings |
| Deployability | Upgrade keeps live runs; going back starts the old release (pyforge-pipeline-workbench:AD-55) | Supported on paper | None: the installer never initialises over an existing database (ruling 86) | Upgrade and rollback record |

**Unknown thresholds:**

- Availability or uptime target.
- Whether the 4 hours and the one day of `E21`, lines 9 and 10 can be met: both are *proposed*.
- Whether the service can read what a job uses, for a disk limit that is neither the default nor the ceiling (`E01`,
  line 6).
- How late a timer may start.
- Run counts for each person, project and install (pyforge-pipeline-workbench:AD-22), before release Prove.
- Sizes at which a dataset warns and refuses (set by the store trial).
- OKR bands: all are the product manager's proposals until each figure has been measured (ruling 35).

**Assessment boundary:** final PASS, CONCERNS or FAIL belongs in `nfr-assess` after implementation evidence exists.

---

### Testability Concerns and Architectural Gaps

**ACTIONABLE CONCERNS - Architecture Team Must Address.**

#### 1. Blockers to Fast Feedback (WHAT WE NEED FROM ARCHITECTURE)

| Concern | Impact | What Architecture Must Provide | Owner | Timeline |
| --- | --- | --- | --- | --- |
| **One clock** | Timers, `lost`, group re-reads, tickets, retention, daylight saving cannot be tested without waiting | One time source that services and SQL both take; loop intervals as settings | Winston | Before Run |
| **Named failpoints** | Crash-between-steps cases depend on lucky timing | Stop points in supervisor, gateway and installer (claim, create, hello, backend write, ledger write, audit append, migration), absent from a release archive | Winston | Before Run |
| **Resolver and trust seam** | A name that changes its answer, a replay server and a stub provider cannot be set up | An injectable resolver in the gateway and a way to add a test certificate authority to jobs and `web` on a test host | Winston | Before Run |
| **Scripted executor and door client** | Every browser and gateway test would need real containers | A test-only executor behind the `executor` protocol; `door.openapi.json` early, so a scripted client can speak the door | `E01` owner | Run |
| **Load seeder** | The reference load cannot be built through the console | A test-only command that writes projects and runs through `record`, at the estate's own load and at 100 projects and 10,000 runs; never in a release | The Story of ruling 76, at the end of Run | Run; the reference load before Prove |
| **Stored phase times** | OKR-5, OKR-8 and the reference run are measured by hand | Claimed, created, acknowledged, project loaded, first node, and the send time of each log chunk | `E01` owner | Run |

#### 2. Architectural Improvements Needed (WHAT SHOULD BE CHANGED)

1. **Masking order**
   - **Answered**: pyforge-pipeline-workbench:AD-23 joins the pieces of a line, masks the values that the job got, and only then
     numbers a line and cuts it. P0-008 tests a value across two writes, a cut and a restart.
   - **Owner**: Winston. **Timeline**: before `E20`.
2. **Secrets outside log text**
   - **Answered**: the spine adds them to what the design does not protect against, because only log text is masked. A
     parameter that the project names as sensitive is stored nowhere (`E03`, line 10; P0-029).
   - **Owner**: Winston. **Timeline**: before `E20`.
3. **Audit chain under concurrency**
   - **Answered**: pyforge-pipeline-workbench:AD-45 adds each event through one function, which locks the end of the chain. P0-009
     tests it with three roles at once.
   - **Owner**: Winston. **Timeline**: `E22`.
4. **Declared access matrix**
   - **Answered, and still to be written**: pyforge-pipeline-workbench:AD-59 puts it in the contracts folder, as one table of which
     account may open which folder and socket. The test compares observed with declared, and database rights with the
     spine's table of components.
   - **Owner**: `E22` owner. **Timeline**: before the containment trial.
5. **Bounds that lack a number**
   - **Current problem**: INV-31 says every size comes from tokens, though Graphviz computes the graph's coordinates.
     The disk has its line: the kernel holds the default limit and the ceiling (pyforge-pipeline-workbench:AD-9), and the containment
     trial decides about any other limit (`E01`, line 6).
   - **Required change**: list the style properties INV-31 covers. Ruled (100): colour, type, corner, spacing, shadow
     and motion.
   - **Impact if not fixed**: INV-31 has no pass line.
   - **Owner**: Winston, design. **Timeline**: Run.
6. **Guild flag rule against the island**
   - **Answered**: ruling 54. The estate's test governance names `pyforge.testing_kit.flags`, and pyforge-pipeline-workbench:AD-1 forbids
     any `pyforge` import. So the product carries a flag fixture of its own, and tests every capability with its flag on
     and off.
   - **Owner**: `E22` owner. **Timeline**: `E22`.
7. **Client version matrix**
   - **Current problem**: the client supports Python 3.11 and later (pyforge-pipeline-workbench:AD-28); every environment of the
     estate resolves Python 3.14 only.
   - **Required change**: the product's own lock (ruling 49, pyforge-pipeline-workbench:AD-56) carries test environments for 3.11 to 3.13 and
     pandas 2 and 3. Ruled (74): it does.
   - **Impact if not fixed**: the client is untested where projects run.
   - **Owner**: Steward. **Timeline**: `E01`.

---

### Testability Assessment Summary

**CURRENT STATE - FYI.**

#### What Works Well

- One operation registry, with every way in calling it, so one walk can test every permission (pyforge-pipeline-workbench:AD-4).
- The container's exit decides the state, so truth is judged from outside project code (pyforge-pipeline-workbench:AD-17).
- A small job spec on standard input and one socket per job give a narrow surface to fuzz (pyforge-pipeline-workbench:AD-10, pyforge-pipeline-workbench:AD-11).
- Extension points are protocols with one suite each, so a test-only part can stand in (pyforge-pipeline-workbench:AD-7).
- Import rules enforced in CI keep Kedro out of the service (pyforge-pipeline-workbench:AD-57, INV-1).
- Refusals have one code list shared by API, console and command line, so they can be enumerated (INV-30).
- The design gives each run state its words in a table, most live states a sketch, and each moment a focus order.

#### Accepted Trade-offs (No Action Required)

- **A kernel or Podman flaw** is outside what tests can show.
- **A secret printed encoded or reversed**, or written by the project to a file, a dataset's rows or a name, is not
  caught, and the guide says so (pyforge-pipeline-workbench:AD-23).
- **A database superuser** can rewrite the audit chain, and the guide says so.
- **Whoever has taken over the web process, the gateway, the account for runs or the database** is assumed to get the
  secrets of every project that runs afterwards, and to be able to falsify a record (ruling 41). No test claims the
  contrary, and the operator decides again before the first offer outside.
- **A page that Kedro-Viz draws** can send what it shows elsewhere (`E02`, line 10).
- **A commit that a force-push took off its branch** still runs while the branch is listed and, from `E05` on, no owner
  has blocked it (ruling 42).
- **Reported facts** are claims; the tests check the mark, not the claim.

These are the residual risks, and they stay as they are for the first release.

---

### Risk Mitigation Plans (High-Priority Risks ≥6)

Test work for each plan is in the QA document under the same risk ID. Status of every plan is Planned.

#### R-001: reference pipelines do not run unchanged (Score: 6) - HIGH

**Mitigation Strategy:**

1. Run `seed_gaps` on the thin path (reference run).
2. Assign each of its datasets a class of pyforge-pipeline-workbench:AD-21 with no catalog edit.
3. Settle the second pixi environment of the vulnerability refresh with the project's keeper.

**Owner:** `E01`, `E19` owners. **Timeline:** before Run. **Status:** Planned. **Verification:** pipelines equal on both hosts; 0 changed node or catalog lines.

#### R-004: wrong run named for a figure or version (Score: 6) - HIGH

**Mitigation Strategy:**

1. Enforce one version for each run and dataset in the database (pyforge-pipeline-workbench:AD-31).
2. Answer the day question by the same function as "latest" (pyforge-pipeline-workbench:AD-32).

**Owner:** `E19` owner. **Timeline:** Run. **Status:** Planned. **Verification:** generated histories with replays, failures and imports name the right run.

#### R-005: false replay match (Score: 6) - HIGH

**Mitigation Strategy:**

1. Serve every load from the request's version ids (pyforge-pipeline-workbench:AD-19).
2. Name digest methods and never compare across them (pyforge-pipeline-workbench:AD-33).
3. Record a cause code for every miss.

**Owner:** `E07` owner. **Timeline:** Repeat. **Status:** Planned. **Verification:** replay after a newer version of every input exists.

#### R-006: stuck `running` (Score: 6) - HIGH

**Mitigation Strategy:**

1. Run the repair table at start and every 5 seconds (pyforge-pipeline-workbench:AD-17).
2. Hold the time limit in Podman's monitor, so it works while the supervisor is down (pyforge-pipeline-workbench:AD-9).
3. Show "as of" when the heartbeat is over 30 seconds old.

**Owner:** `E01` owner. **Timeline:** Run. **Status:** Planned. **Verification:** kill matrix, time to a true state on the page and the API.

#### R-011: keyboard or screen-reader user shut out (Score: 6) - HIGH

**Mitigation Strategy:**

1. Take axe-core as the scanner, one fixed file in the product's test folder, and give it an entry in the catalog
   (ruling 102).
2. Give the graph its list with every fact (pyforge-pipeline-workbench:AD-51), and follow the design's focus order.
3. Ship each state with the names, roles and live regions that the walks check.

**Owner:** design and epic owners. **Timeline:** each stage from Run. **Status:** Planned. **Verification:** `QG-006`.
For Run the screen-reader walks are waived by the operator until release Watch (ruling 109). The waiver covers those
walks alone: the scan and the keyboard walk still verify this risk at Run (`QG-005`, `QG-006`).

#### R-013: the product claims more than it knows (Score: 6) - HIGH

**Mitigation Strategy:**

1. Store a mark with every field group, with no path from reported to observed (pyforge-pipeline-workbench:AD-18).
2. Render state only with its source or time.
3. Put the replay sentence and the bundle's "does not prove" page in the templates.

**Owner:** `E16`, `E02`, `E08` owners. **Timeline:** from Run. **Status:** Planned. **Verification:** false hook report and cut connection on every view and export.

#### R-015: project code escapes its job (Score: 9) - CRITICAL

**Mitigation Strategy:**

1. Prove the sealed shape and the account split before the rest of release Run is built (containment trial).
2. Keep one container shape for every job kind (pyforge-pipeline-workbench:AD-9).
3. If a row fails, take the spine's fallback for that row and run the trial again. A virtual machine is the last
   fallback of one row only, a job that reaches another job (ruling 40).

**Owner:** `E01` owner. **Timeline:** before Run. **Status:** Planned. **Verification:** every trial row passes, with its control run showing that the probe can succeed.

#### R-017: stored values change (Score: 9) - CRITICAL

**Mitigation Strategy:**

1. Send a column descriptor, then rows as arrays (pyforge-pipeline-workbench:AD-33).
2. Refuse, by column name, every type outside the closed list.
3. Set the list from the store trial, not before it.

**Owner:** `E04` owner. **Timeline:** before `E04`. **Status:** Planned. **Verification:** round trip of the typed fixtures and generated frames under three runners and two pandas lines; 0 values changed.

#### R-019: upgrade or restore loses data (Score: 6) - HIGH

**Mitigation Strategy:**

1. Back up database, kept files and keys before any change; migrations only add (pyforge-pipeline-workbench:AD-55).
2. Encrypt the backup to a recovery key, sign it, and refuse one with another signature (pyforge-pipeline-workbench:AD-55).
3. The installer never initialises over an existing database (ruling 86, pyforge-pipeline-workbench:AD-54).

**Owner:** `E21` owner. **Timeline:** Watch. **Status:** Planned. **Verification:** broken upgrade at each failpoint; restore on a clean machine opens an old run.

#### R-020: a secret reaches a reader (Score: 9) - CRITICAL

**Mitigation Strategy:**

1. Give secrets to `run` jobs only, the git credential to `fetch` only, and either only to code from the address that it
   was entered for (pyforge-pipeline-workbench:AD-12).
2. Join the pieces of a line, mask, then cut (pyforge-pipeline-workbench:AD-23).
3. Store no value of a parameter that the project names as sensitive (`E03`, line 10), and say in the guide what is not
   masked.

**Owner:** `E20` owner. **Timeline:** Watch. **Status:** Planned. **Verification:** canary secrets searched for in database dump, images, views, files, pages, bundle and service log.

#### R-021: audit or bundle altered and passes (Score: 6) - HIGH

**Mitigation Strategy:**

1. Grant no update or delete on audit events to any service role (pyforge-pipeline-workbench:AD-45).
2. Add every event through one function that locks the end of the chain (pyforge-pipeline-workbench:AD-45).
3. Sign the manifest as `ssh-keygen -Y sign` does, with the key held by the supervisor (pyforge-pipeline-workbench:AD-50).

**Owner:** `E22`, `E08` owners. **Timeline:** chain in Run, bundle in Prove. **Status:** Planned. **Verification:** edited bundle with fresh digests fails; every role fails to edit the chain.

#### R-024: disk fills (Score: 6) - HIGH

**Mitigation Strategy:**

1. Enforce the free-space floor (pyforge-pipeline-workbench:AD-60), the `runs` file system's own size and a quota for each slot, and
   start a run only if free disk holds the quotas and the log caps of all live jobs and of the next one
   (pyforge-pipeline-workbench:AD-9).
2. Show the day each file system reaches its floor (pyforge-pipeline-workbench:AD-65).
3. Let an administrator remove an environment, and say so on the record.

**Owner:** `E21` owner. **Timeline:** floor in Run. **Status:** Planned. **Verification:** fill the disk; states, logs and audit still write.

#### R-025: lost addition in a carried dataset (Score: 6) - HIGH

**Mitigation Strategy:**

1. Resolve carried versions at the claim (pyforge-pipeline-workbench:AD-15).
2. Never claim two runs that write or carry one dataset (pyforge-pipeline-workbench:AD-22).

**Owner:** `E19` owner. **Timeline:** Run. **Status:** Planned. **Verification:** two requests before the first ends; both additions present.

#### R-026: service processes not separated (Score: 6) - HIGH

**Mitigation Strategy:**

1. Make one account for each process, with one secret folder each (pyforge-pipeline-workbench:AD-59).
2. Write the access matrix into the contracts folder (pyforge-pipeline-workbench:AD-59).

**Owner:** `E22` owner. **Timeline:** before Run. **Status:** Planned. **Verification:** observed access equals declared access from a shell as each account.

#### R-027: one job reaches another (Score: 6) - HIGH

**Mitigation Strategy:**

1. Give each live job a slot with user ids of its own, and its own socket (pyforge-pipeline-workbench:AD-8, pyforge-pipeline-workbench:AD-10).
2. If the trial fails, fix an id range for each slot; a virtual machine for each run is the last fallback (ruling 40).

**Owner:** `E01` owner. **Timeline:** before Run. **Status:** Planned. **Verification:** containment trial, second row, across all slots.

#### R-028: unlisted or private address reached (Score: 9) - CRITICAL

**Mitigation Strategy:**

1. Give the container no network device but loopback (pyforge-pipeline-workbench:AD-9).
2. Resolve in the gateway, refuse private, loopback, link-local and service addresses, and connect to the address that was checked, never by name a second time.
3. Record every connection and every refusal.

**Owner:** `E01` owner. **Timeline:** before Run. **Status:** Planned. **Verification:** host firewall log shows 0 packets to unlisted addresses, rebinding name included.

#### R-029: one run exhausts the machine (Score: 6) - HIGH

**Mitigation Strategy:**

1. Hold processor, memory and process limits in control groups, time in Podman's monitor, and disk by two quotas for
   each slot, the default limit and a ceiling (pyforge-pipeline-workbench:AD-9).
2. Count every door, event and log quota outside the job (pyforge-pipeline-workbench:AD-60).
3. Keep the short lane and refuse a request above the budget (pyforge-pipeline-workbench:AD-22).

**Owner:** `E01` owner. **Timeline:** Run. **Status:** Planned. **Verification:** honest run finishes beside each exhaustion case.

#### R-030: forged version, state or data (Score: 6) - HIGH

**Mitigation Strategy:**

1. Take the run's identity from the socket, never from the message (pyforge-pipeline-workbench:AD-10, pyforge-pipeline-workbench:AD-19).
2. Let a runner's word only make a result worse (pyforge-pipeline-workbench:AD-17).
3. Validate every message against its schema and refuse unknown fields.

**Owner:** `E01`, `E19` owners. **Timeline:** Run. **Status:** Planned. **Verification:** scripted door client sends forged and malformed messages.

#### R-031: hostile repository, lock, name or link (Score: 6) - HIGH

**Mitigation Strategy:**

1. Unpack and parse only inside jobs (pyforge-pipeline-workbench:AD-6).
2. Check every name at the door and send regular files only (pyforge-pipeline-workbench:AD-62).
3. Pin SSH host keys; accept `https` and `ssh` on listed hosts only (pyforge-pipeline-workbench:AD-46).

**Owner:** `E01` owner. **Timeline:** Run. **Status:** Planned. **Verification:** hostile repository and name cases; no file changes outside the store folder.

#### R-032: unlisted branch or address runs with secrets (Score: 6) - HIGH

**Mitigation Strategy:**

1. Refuse a commit that no listed branch contains, at fetch, and check the list again when a run leaves the queue
   (pyforge-pipeline-workbench:AD-15, pyforge-pipeline-workbench:AD-46).
2. Keep each secret to the project and the repository address that it was entered for (pyforge-pipeline-workbench:AD-12).
3. From `E05` on, refuse every new run of a commit that an owner blocked (ruling 42, pyforge-pipeline-workbench:AD-46).

**Owner:** `E01`, `E20`, `E05` owners. **Timeline:** branches and addresses in Run, secrets kept to their address in
Watch, blocked commits in Repeat.
**Status:** Planned. **Verification:** commit by id from an unlisted branch, from page, API and timer; code from an
earlier address; a blocked commit.

#### R-033: act without the grant (Score: 6) - HIGH

**Mitigation Strategy:**

1. Route every way in through operations; keep Django's admin site out (pyforge-pipeline-workbench:AD-4).
2. Keep one permission function and start every list from what the actor may see (pyforge-pipeline-workbench:AD-44).
3. Refuse tokens on import and approval (pyforge-pipeline-workbench:AD-64, INV-10).

**Owner:** `E22` owner, then every epic. **Timeline:** from Run. **Status:** Planned. **Verification:** registry walk as
anonymous, ungranted person, ungranted administrator and each token scope; until `E05` the suite makes these people and
grants (ruling 29).

#### R-034: form value changes the catalog (Score: 6) - HIGH

**Mitigation Strategy:**

1. Resolve the catalog with and without the request's values and refuse any difference (pyforge-pipeline-workbench:AD-16).
2. Keep the two exceptions narrow, let no owner name a dataset's type or credentials for a form, and define "workspace"
   after links are resolved.

**Owner:** `E03` owner. **Timeline:** Watch. **Status:** Planned. **Verification:** one value for each catalog field kind.

#### R-035: project content acts in the browser (Score: 6) - HIGH

**Mitigation Strategy:**

1. Render project text as text; draw the graph from checked numbers (pyforge-pipeline-workbench:AD-51).
2. Let `web` serve viewers under a second host name, with no console code, no cookies, a policy on what a page loads and
   no referrer (pyforge-pipeline-workbench:AD-52).

**Owner:** `E02` owner. **Timeline:** text from Run, viewer in Watch. **Status:** Planned. **Verification:** script payloads in every project field; hostile viewer page.

#### R-036: early exit reads as success (Score: 6) - HIGH

**Mitigation Strategy:**

1. Require exit code zero and the runner's end event (pyforge-pipeline-workbench:AD-17).
2. Send that event from the runner program, after `KedroSession.run` returns (pyforge-pipeline-workbench:AD-20).

**Owner:** `E01` owner. **Timeline:** Run. **Status:** Planned. **Verification:** `sys.exit(0)` and `os._exit(0)` in a node.

#### R-038: success loses versions (Score: 6) - HIGH

**Mitigation Strategy:**

1. Seal every pending version when the run succeeds, whatever node signals arrived (pyforge-pipeline-workbench:AD-31).
2. Keep the Kedro wrapper in one adapter and test both supported releases (pyforge-pipeline-workbench:AD-57).

**Owner:** `E19`, `E04` owners. **Timeline:** Run. **Status:** Planned. **Verification:** logger at `WARNING` and logging disabled; all versions held.

#### R-039: replay or failed run becomes latest (Score: 6) - HIGH

**Mitigation Strategy:**

1. Keep one query for "latest" and use it for loads, pins, retention and the day question (pyforge-pipeline-workbench:AD-32).

**Owner:** `E04`, `E07` owners. **Timeline:** Repeat. **Status:** Planned. **Verification:** failed run, replay and import in turn.

#### R-043: kept results cross projects (Score: 6) - HIGH

**Mitigation Strategy:**

1. Put the project in every job and image key (pyforge-pipeline-workbench:AD-61).
2. Share an image only when an administrator loaded it, with each run that it matches (pyforge-pipeline-workbench:AD-61).

**Owner:** `E01` owner. **Timeline:** before Run. **Status:** Planned. **Verification:** name another project's commit; copy its lock and path packages.

#### R-046: a gate passes though nobody looked (Score: 6) - HIGH

**Mitigation Strategy:**

1. Each way to a green result without judging has a test that fails (the QA document's list).

**Owner:** `E19` owner. **Timeline:** Run. **Status:** Planned. **Verification:** the planted cases of Stories 174.33, 178.11 and 178.14.

#### R-047: a bad release is published (Score: 6) - HIGH

**Mitigation Strategy:**

1. The release's workflow refuses a tag or a file that differs from what it is given, and makes a draft first (Stories 178.14 and 178.16).
2. The release is rehearsed by hand before it is published, and can be withdrawn (Stories 178.15 and 178.13).

**Owner:** `E19` owner. **Timeline:** Run. **Status:** Planned. **Verification:** the planted tag and digest of Story 178.14.

---

### Assumptions and Dependencies

#### Assumptions

1. `[ASSUMPTION: the spine, version 1.7.0, is the architecture to be built; its table of differences holds no row on PRD
   1.15.0 since ruling 52]`
2. `[ASSUMPTION: every control is planned, not satisfied, because no code exists; a risk is therefore scored from the gap statements and trial rows of the sources]`
3. `[ASSUMPTION: the product's test lanes are defined in its folder, which stands in this public repository until it moves to the foundry (ruling 57, pyforge-pipeline-workbench:AD-56)]`

#### Dependencies

1. Thin path (root step, supervisor, door with relay, runner, the import of a file, a command that calls operations) -
   required before the containment trial. `E16` is built beside it (ruling 30).
2. The virtual machine of the trials (ruling 48) - required before Story 174.2, the first to use it. A second virtual machine, which the
   operator runs by hand (ruling 79) - required before Run is declared done.
3. The accessibility scanner (ruling 102) - required before Run is declared done. Windows with NVDA in a virtual
   machine, and a borrowed Mac with VoiceOver or a written waiver (ruling 80) - required before Watch is declared done,
   because Run's screen-reader walks are waived until then (ruling 109).
4. The estate provider's offline access (spine open question) - required before Repeat.

#### Risks to Plan

- **Risk**: the containment trial fails a row.
  - **Impact**: the job shape, account split or relay changes, and so do the tests built on it.
  - **Contingency**: take the spine's "Then" for that row; write tests at the door and operation level, which survive a change of container shape.
- **Risk**: one maintainer and about 652 test cases.
  - **Impact**: lanes are skipped to move on.
  - **Contingency**: build P0 rows of a stage before its P1 rows; gates refuse a stage without them.

---

**End of Architecture Document.**

**Next Steps for Architecture Team:**

1. Settle blocker 1, and before release Prove the run caps of blocker 4.
2. Write the matrix of improvement 4. Items 5 and 7 are ruled (100 and 74).
3. Run the trials and record each row.

**Next Steps for QA Team:**

1. Build the hostile suite's harness with the thin path, not after it.
2. Follow [test-design-qa.md](test-design-qa.md) for scenarios, lanes and gates.
