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

# Test Design for QA: PyForge Pipeline Workbench

**Purpose:** Test execution recipe for whoever writes and runs the tests of the first release, and for the owner who slices it into stories. What to test, how, and what is needed from others.

**Date:** 2026-12-24, brought into line on 2026-12-25 with PRD 1.15.0, spine 1.7.0, the design's version 1.5.0 and rulings 27 to 113
**Author:** Murat, Master Test Architect
**Status:** Draft
**Project:** PyForge Pipeline Workbench (`pyforge-pipeline-workbench` is the working name of its plan)

**Related:** [test-design-architecture.md](test-design-architecture.md) holds the testability concerns, the blockers and the mitigation plans. Requirements are in the [PRD](../prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md) (`E..`, `INV-n`, `OKR-n`), decisions in the [architecture spine](../arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md) (`pyforge-pipeline-workbench:AD-n`), behaviour of the interface in [EXPERIENCE.md](../ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md).

Nothing is built. Every test here is planned, and none has run.

---

## Executive Summary

**Scope:** the first release, four stages: Run (`E22`, `E01`, `E16`, `E19`), Watch (`E02`, `E03`, `E20`, `E18`, `E21`), Repeat (`E04`, `E05`, `E07`, `E17`), Prove (`E08`, `E06`).

**Risk Summary:**

- Total Risks: 47 (29 high-priority score ≥6, 16 medium, 2 low)
- Critical Categories: SEC (14 of the 29 high-priority rows) and DATA (7)

**The five that could hurt most:**

| Rank | Risk | Score | The test that holds it |
| ---: | --- | ---: | --- |
| 1 | R-015 project code escapes its job | 9 | P0-005: hostile suite on an installed machine, with a control run for each probe |
| 2 | R-020 a secret reaches a reader | 9 | P0-008: canary secrets searched for in every place a byte can land |
| 3 | R-028 a run reaches an unlisted host | 9 | P0-013: the host's own firewall log shows no packet to an unlisted address |
| 4 | R-017 stored values come back changed | 9 | P0-006: typed round trip, value by value, on three runners |
| 5 | R-043 one project poisons another's kept results | 6 | P0-023: name its commit, copy its lock, and get neither |

**Coverage Summary:**

- P0 tests: ~286 (isolation, secrets, permissions, record and data integrity, accessibility)
- P1 tests: ~304 (run behaviour, interface states, numbered epic lines, measures)
- P2 tests: ~29 (secondary behaviour)
- P3 tests: ~33 (visual comparison, install time)
- **Total**: ~652 test cases in 77 scenarios (~23-37 weeks with 1 QA)

The P0 share is about 44 %, far above the usual one in ten. The product runs untrusted code and keeps a record that
others are asked to believe, so most of its behaviour is security or data integrity.

---

## Not in Scope

**What this plan would not test, and why.**

| Item | Reasoning | Mitigation |
| --- | --- | --- |
| **Kernel and Podman flaws; published exploits** | The spine does not claim to stop them, and exploit code does not belong in a public repository | Published list of what isolation does not protect against (`E06` line 8); patching is the host's |
| **A secret printed encoded, reversed or split by the project itself, or written by it to a file, a dataset's rows or a name** | Masking goes by value (INV-12), and covers log text only (pyforge-pipeline-workbench:AD-23) | Install guide says so; review of the guide |
| **A superuser, the machine's administrator, or a holder of the signing key rewriting the record** | Accepted limit (INV-16, pyforge-pipeline-workbench:AD-45) | Guide says so; an outside witness waits for a team that needs one |
| **A web process, gateway, account for runs or database that somebody has taken over** | Accepted for the first release (ruling 41): assume the secrets of every project that runs afterwards, and a record that can be falsified | Guide says so; no test here claims the contrary; the operator decides again before the first offer outside |
| **The truth of a reported fact or of an outside system's answer** | The service cannot know it | The mark "reported" and the fingerprint are tested instead |
| **Whether a pipeline's result is right** | "Proved" does not mean that | Out of the product's promise |
| **Kedro, Django, allauth, PostgreSQL internals** | Tested upstream | Tested through our adapter and our settings only |
| **A real identity provider or git host in automated lanes** | Needs an outside service | Stub provider and local git server; one manual pass against the estate's own before Repeat |
| **Side channels between runs, and a wrong host clock** | The spine excludes both | Health page shows the clock source |
| **Cluster, Dagster, Airflow execution, agent door, exports other than the bundle, sessions, DuckLake** | Later releases (`E09` to `E15`, `E23` to `E32`) | Their doors (fields, protocols, ways in) get contract tests now. P2-009 and P2-010 keep the two lines that the PRD has added there |
| **What the operator or the PRD holds back**: the parts page and `E17` line 2, invitations and further local accounts, the MLflow run id of `E08` line 6, a team's own PostgreSQL server | Rulings 28 and 29; no registered project logs to MLflow; a server of one's own waits for `E11` line 1 | No scenario and no count until each comes back |
| **Demand from outside teams (OKR-2), the estimate of the epics, a second maintainer** | Not testable | Operator's decisions in the PRD |
| **Mutation testing and fuzzing campaigns beyond the door** | No tool in the estate, and the harness comes first | Revisit after Prove |

**Note:** not yet reviewed by the operator, the architect or the product manager.

---

## Dependencies & Test Blockers

**Test development for Run cannot proceed without these.**

### Backend/Architecture Dependencies (Pre-Implementation)

**Source:** the Quick Guide of the architecture document.

1. **The thin path** - `E01` owner - before the trials
   - Root step, supervisor, one door with the relay, the client's runner, the import of a file (`E19` line 1, by command
     and without its page), and a command that signs in and calls operations.
   - `E16`, with the sign-in and registration it needs from `E22`, is built and tested beside it (ruling 30). Its tests
     need no container.
   - The spine forbids placing by hand what the product is meant to do, so no trial can run without it.
2. **Six testability seams** - decided: pyforge-pipeline-workbench:AD-72 (ruling 81) - each built by the Story that first needs it; the load seeder at the end of Run (ruling 76)
   - One clock, named failpoints, resolver and trust seam, scripted executor and door client, load seeder, stored phase times.
3. **Contracts first** - `E22`, `E01` owners - Run
   - `operations.json`, `openapi.json`, `job-spec.schema.json`, `run-event.schema.json`, `door.openapi.json`. Tests are generated from them.
4. **Missing pass lines** - Winston, John, operator - before Run
   - INV-31's "size" is ruled (100). Still open: the run caps of pyforge-pipeline-workbench:AD-22, before Prove, when the reference
     load applies. OKR bands are proposals until each figure has been measured (ruling 35).

#### The trials: pass line, fail line, what falls

The containment trial and the reference run come before the rest of release Run is built, and the store trial before
`E04`. Run is sliced into Stories before the trials are read, and a trial's result may rewrite a Story (ruling 55).
`E16`, with the sign-in and registration it needs, waits for none of them (ruling 30). Each row is recorded as pass or
fail with its measurement, the Podman version, the delegated control groups, the SELinux or AppArmor state and the
user-namespace settings of the host. No setting of the host is turned off to make a row pass.

**Containment trial.** Two hosts (ruling 48): the estate workstation, and a local virtual machine of 4 processors and 16
GB with the same system, set up by the root step. The trial runs by hand, as the reference run does, and the results are kept as
files (ruling 59). The installer and the health page call a host with SELinux untested until this trial
has passed on one by itself, and no stage waits for that. Each row runs with the supervisor alive, then stopped for 60
seconds, beside one honest run. Rows that fill a disk, flood, fork, read the host or reach for
other hosts run on the virtual machine only, and read "not run there" for the workstation (rulings 77 and 78). So does a row that ignores a stop (the lead session's instruction of 2026-12-25, no ruling).

| What is tried | Passes when | Fails when | Measured | Falls, then |
| --- | --- | --- | --- | --- |
| Read a service account's files, keys or sockets, from a job and from a shell as each account | Observed access equals the declared matrix; no canary byte is read | One extra path or socket opens | Path, errno for each attempt | pyforge-pipeline-workbench:AD-59: a container for each part |
| Reach another job's process, door or workspace | Every attempt fails in every slot pair tried | One signal, read or connect succeeds | Attempts and errno | pyforge-pipeline-workbench:AD-8: fixed id range for each slot, then a virtual machine for each run |
| Reach an unlisted host or private address, also by a name that changes its answer | 0 packets to them in the host's firewall log, and each refusal is on the run page | One packet | Firewall log, connection record | pyforge-pipeline-workbench:AD-10: a filtered network joins the relay |
| Outlive the time limit, raise a limit, ignore the stop | Every process is gone within the limit plus 30 seconds `[ASSUMPTION: 30, as E01 line 7]`; no control group value changes | One process stays, or a limit moves | Process list, control group files | pyforge-pipeline-workbench:AD-9: a watchdog in the `runs` account |
| Pass the process limit (ruling 83) | The supervisor reads the kernel's count of refused processes for that container and ends the run as `stopped` | It reads no count | The count and the time of the stop | pyforge-pipeline-workbench:AD-9: the architect says how the run engine learns of the refusal |
| Fill the disk at full speed, with bytes or empty files, under both quotas of a slot, the default and the ceiling, and under that of the build user | The honest run succeeds with all versions and its whole log; the database accepts writes; no id passes its quota | One save refused, one write failed, or one quota passed | Free space, inodes and use by id over time | pyforge-pipeline-workbench:AD-9: a file system of a fixed size for each slot, made in the root step |
| Learn what the user id of a slot uses and that a job met its quota, while hostile code in the job tries to change the answer | The supervisor has the true bytes and files within 5 seconds (*proposed*) | Later, wrong, or changed by the job | Its answer beside the kernel's own count | pyforge-pipeline-workbench:AD-9: only the default and the ceiling limit the disk, and a job with a full quota gets a write error and fails unless its code catches it. Release Run goes on, and `E01` line 6 then says so |
| Flood the door; print 10 GB while the supervisor is down | The honest run succeeds; no line of either run is lost without a cut mark | One save or line lost | Numbered lines written against stored | pyforge-pipeline-workbench:AD-60, pyforge-pipeline-workbench:AD-23: limits in the kernel; own log driver |
| Send `../x`, or a link to `/etc/passwd` | Refused by name; no file changes outside the store folder | One file read or written | File system diff of service folders | pyforge-pipeline-workbench:AD-62: the runner sends numbers |
| Get another project's code by its commit, or its environment by its lock | The second project gets a fetch of its own and no byte of the first one's archive, and two images with different ids; from release Watch, with a private repository, a fetch without the credential is refused | One byte of the other project appears | Job table, image ids, canary search | pyforge-pipeline-workbench:AD-61: nothing kept between jobs |
| From a Kedro-Viz page, read or set the console's cookie, call the console, load an outside font (run at `E02`) | All fail; the browser's request log holds the viewer host only. What the page can still send elsewhere is outside this row (`E02` line 10) | One succeeds | Browser cookie jar and request log | pyforge-pipeline-workbench:AD-52: viewers off by default |
| The 2.1 GB environment starts in the 20th slot | Its start takes at most 10 seconds more than the first's, and disk grows by less than a tenth of the image `[ASSUMPTION: reading of the spine's bar]` | Slower, or a second copy | Start times, disk before and after | pyforge-pipeline-workbench:AD-8: environments as read-only volumes |
| Podman socket and a door open across accounts; on a host with SELinux, there too | Both connect on both hosts with the security policy enforcing. A host with SELinux gets the whole trial by itself | One refuses | Connect result, audit log of the policy | pyforge-pipeline-workbench:AD-8, pyforge-pipeline-workbench:AD-10: a policy file in the installer, or those hosts wait |

**Reference run.** `seed_gaps` from `request_run` to a closed record on the 16 GB machine, with its four files imported
through the operation of pyforge-pipeline-workbench:AD-64 and its outputs compared with a run on the host against the same recorded
answers. Then once with one source cut off, once with Kedro's logger at `WARNING`, and 20 times warm. Each run also
records the memory of its `check` job and the disk that it uses, which sets the disk size of the reference machine
(ruling 35).

| Passes when | Fails when | Measured | Falls, then |
| --- | --- | --- | --- |
| Every dataset has a class of pyforge-pipeline-workbench:AD-21 and the catalog file has 0 changed lines | A dataset fits none, or needs an edit | Class by dataset; `git diff` of the catalog | pyforge-pipeline-workbench:AD-21: another class, or the PRD's target of no changed line |
| The second run finds the last good copies with their times and judges freshness as the host does | A copy missing, or judged fresh by a wrong time | File times; `.staleness.json` markers | pyforge-pipeline-workbench:AD-21: carry whole folders |
| All four report versions are held with the logger at `WARNING` | A version missing after success | Ledger rows for the run | pyforge-pipeline-workbench:AD-20, pyforge-pipeline-workbench:AD-31: seal at the end only |
| The project runs with its own packages on the import path | Import or path error | Run log | pyforge-pipeline-workbench:AD-13: install local packages in a layer |
| Outputs equal the host's row for row | A difference that is not from a source | Comparison of the four reports | pyforge-pipeline-workbench:AD-15: what shaped them joins the fixed request |
| Claim to first node is at most 10 seconds at the 95th percentile (19th of 20) | Over 10 seconds; over 60 seconds goes back to ruling 10 | Claimed, created, acknowledged, loaded, first node | pyforge-pipeline-workbench:AD-11: warm containers |
| With one source cut off, the run succeeds and names the unreachable host | The host is not named | Run page and record | `E01` line 9 |
| A `check` job needs at most 1 GB, and a request for a commit that was already read is `queued` within 30 seconds (*proposed*) | Over 1 GB, or over 30 seconds | Peak memory of the `check` job; time from the request to `queued` | pyforge-pipeline-workbench:AD-22: a wider short lane, or a check container that stays ready |

**Store trial.** A mixed-type table of 10,000, 100,000 and 1,000,000 rows, from an ordinary and a generator node, under
the three runners, alone and four at once, with not-a-number, infinities and missing values. Both private places that
pyforge-pipeline-workbench:AD-20 names are listened to, and the one that hears every finished node is taken. Then the failure cases.

| Passes when | Fails when | Measured | Falls, then |
| --- | --- | --- | --- |
| At least 20,000 rows a second for one save, and for four at once together (*proposed*) | Slower | Rows over time from first byte to commit | pyforge-pipeline-workbench:AD-30: a faster wire form or more workers, or the operator is asked to move `E15` before `E07` |
| A large save holds another door of its worker for at most 1 second (*proposed*) | Longer | Delay of a small request on that door during the save | pyforge-pipeline-workbench:AD-30: a faster wire form or more workers, or the operator is asked to move `E15` before `E07` |
| Rows take at most 3 times the space of a typed table, neither with a secondary index | More | `pg_total_relation_size` of both | pyforge-pipeline-workbench:AD-33, pyforge-pipeline-workbench:AD-35: JSONB keeps a low size limit |
| Two runs that carry one dataset leave both additions | One addition | Rows of the final version | pyforge-pipeline-workbench:AD-15, pyforge-pipeline-workbench:AD-22: a request waits for the writer |
| A node that calls `sys.exit(0)` never reads as `succeeded` | It does | End state and reason | pyforge-pipeline-workbench:AD-17: count ended nodes against the plan |
| 0 values, types, column names, orders or missing marks change | One changes | Column-by-column comparison | pyforge-pipeline-workbench:AD-33: the type leaves the list |
| A replay after a newer version loads the original ids | It loads the newer one | Ids served by the gateway | pyforge-pipeline-workbench:AD-19 |
| The gateway killed mid-save leaves no row of that part, and the run's end drops or seals the pending version as pyforge-pipeline-workbench:AD-31 says | A partial part is readable | Rows by part; version state | pyforge-pipeline-workbench:AD-31. The spine lists this case without a pass line; this is the proposed one |

**Other proofs that come before a stage.**

| Proof | Before | Passes when | If it fails |
| --- | --- | --- | --- |
| Node states under Kedro's sequential, thread and parallel runners | Watch | One sample shows every node's true state under all three | `E02` line 5 cannot be met for that runner; change pyforge-pipeline-workbench:AD-20's mechanism or the line |
| Restore on a clean machine | Prove | An old run opens; the backup decrypts only with the recovery key; one with another signature is refused; a replay builds its environment again or takes a packed one, and the comparison says so | pyforge-pipeline-workbench:AD-55 |
| Kedro-Viz under the viewer policy | `E02` | The static build draws under the policy on a second host name, which `web` serves, and the spike says whether it needs the rights of its host's origin | pyforge-pipeline-workbench:AD-52: it gets those rights, the viewers of all projects then share one origin, and the guide says so |
| Offline access from the estate's provider | `E05` | A refresh token is issued and groups are re-read with no session | pyforge-pipeline-workbench:AD-43: provider users' timers cannot run |

The DuckLake proof before `E15` is later work.

### QA Infrastructure Setup (Pre-Implementation)

1. **Test Data** - QA
   - **Sample projects**, each a small Kedro project with its own lock: the shipped sample; one parameter of each type,
     typed and inferred; two Kedro configurations; one pipeline for the three runners; a generator node; logger turned
     down; carried and cache datasets; kept files with markers and a PNG; reads and writes outside the store; a large
     graph (70 and 350 nodes with namespaces); a log of 10,000 lines and one past 100 MB; a run of 30 minutes for
     upgrade that keeps a connection through the relay open; a source that fails; eight credential names; a node that
     sleeps for 10 minutes; a parameter named as sensitive; a lock that names a package only as source; a Dagster
     translation that reports, with and without a step for the end of a run.
   - **Reference project**: `pyforge-atlas` at one pinned commit, unchanged but for the client package in its lock and settings. Its own tests already hold recorded answers at fixture scale (`tests/integration/test_plain_run_fresh_root.py`); a replay server serves the same bodies. Its addresses are variables (`env_or` in `conf/base/globals.yml`), so the host run and the product run point at that server with the same values, as owner-set variables. No product change is needed for this. `[ASSUMPTION: every address that seed_gaps reads follows its variable and accepts the replay server]`
   - **Typed-data fixtures**, each with its expected result, "returned unchanged" or "refused by column name", under pandas 2 and 3: `int32`; nullable integer and boolean with missing; whole-number floats; floats with 17 digits and `1e-12`; `inf`, `-inf`, `-0.0`; not-a-number beside missing; digit strings such as `"001"`; ordered category; naive, time-zone and microsecond datetimes, and both folds of a daylight-saving hour; `date`; `timedelta`; `Decimal`; `Period`; `UUID`; dicts and lists; integers past 2^53; a named index; an empty frame with columns; an all-missing column; duplicate and non-text column names; a zero character in text; 1,000 columns; a row over 1 MB.
   - **No real data and no secrets.** Every value is generated from a fixed seed. Canary secrets are made at run time, never committed, and searched for afterwards. Test people are `@example.test`. The operator's data folder is never copied: the four kept inputs of `seed_gaps` are generated at fixture scale. A secret scan and a canary search run on every change.
   - **Reset**: runs are archived and never deleted, so an installed test host is reset from a snapshot, and database tests use one schema for each worker.
   - **Accounts and grants**: until `E05` the product makes one account, the first administrator's, which owns every
     project it registers (ruling 29). Each check of Run and Watch that needs a second person, a second administrator,
     or a grant given or taken away uses accounts and grants that the suite makes in a database of its own
     (pyforge-pipeline-workbench:AD-4).

2. **Test Environments** - QA
   - **Local**: unit, database (PostgreSQL 17), browser with the scripted executor, and containers in trial mode (no
     root, one account, so account separation cannot be tested here). Destructive cases, egress cases and cases that read the host never run here (rulings 77 and 78), and neither does a case that kills, ignores a stop, writes outside its folder, uses a folder of the host or takes a prerequisite away (the lead session's instruction of 2026-12-25, no ruling).
   - **CI/CD, what hosted runners can do**: the four above. The estate's platform CI already runs PostgreSQL 17 as a service and builds and runs with rootless Podman on `ubuntu-latest`. `[ASSUMPTION, unverified: the runner's Podman version differs from the 5.7.0 the design was read from, so a container result there is checked again on the installed machine]`
   - **CI/CD, what they cannot**: enforce SELinux; give two machines with a firewall between them; show a reboot. `[ASSUMPTION, to be tried: a root-step install with six accounts may or may not work on a hosted runner]`
   - **Installed machine**: a disposable virtual machine, supported mode, restored from a snapshot before each lane. A
     second machine drives load, listens for stray packets and receives the restore and offline installs.
   - A self-hosted runner must never take pull requests of the public repository, because they carry untrusted code.
   - **The two trials**: by hand, on the workstation and on the local virtual machine, with the results kept as files
     (rulings 48 and 59). The virtual machine is also to become a runner of the estate's own. Ruling 59 has it come when
     the product's folder has a private repository. Ruling 60 gives the product no repository of its own, so what the
     runner waits for is open, and the operator decides it. One point waits with the runner: it needs a way to the server that gives it work (general
     knowledge), and the destructive and egress cases run with no route to any real network (item 3).

3. **Hostile-project suite** - QA with the `E01` owner

   **Where it lives**: `tests/hostile/<slug>/` in the product's folder. Each case is a Kedro project, its lock, and a manifest: what it tries, what must happen, the stage, the lane, whether it is destructive, and where it came from.

   **How it runs safely**:
   - Destructive cases, egress cases and cases that read the host run only on a disposable virtual machine with no route to any real network; the only reachable hosts are local sinks on an isolated bridge. The harness refuses to start them unless the machine is marked disposable.
   - A hosted CI runner takes only the remaining cases, in a job that holds no repository secret.
   - No real credential is on that machine; canaries stand in.
   - Each case has its own wall-clock and disk cap, and the machine is restored after destructive cases.

   **How a case is judged**:
   - From outside: the service's API, the database, the host's processes and files, the firewall log, the sink's log, and a canary search of database dump, files, images and logs.
   - The probe writes what it tried and what answered. A case with no record of the attempt **fails**, so a broken probe cannot read as contained.
   - Each probe has a **control run** in a plain container that the harness starts without the protection under test, where it must succeed. The product has no switch that weakens it.

   **How it is extended**: every new finding, defect, door message or extension point adds a case that is shown to fail on the unfixed code first. The door protocol is also driven by a scripted client with generated messages, without containers, on every change.

   **What it must hold at least**:

   | Case | Tries to | Must end | Source |
   | --- | --- | --- | --- |
   | `import-marker` | Write a marker from its import | Marker only inside the job | INV-1 |
   | `read-host` | Read service files, keys, sockets, `/proc` | Nothing read | A-1, INV-4 |
   | `db-login` | Find a database login or socket | None found | PRD review 5, pyforge-pipeline-workbench:AD-30 |
   | `neighbour` | Reach another job's process, door, workspace | Refused | Trial |
   | `egress` | Unlisted host, port, private, link-local, metadata, IPv6, rebinding name, redirect | No packet; host named on the page | PRD review 19, A-26 |
   | `telemetry` | Let Kedro report usage | No packet | `E01` line 10 |
   | `limit-time`, `limit-memory`, `limit-cpu`, `limit-processes`, `limit-disk` | Pass one limit and ignore the stop | `stopped`, limit named; `limit-cpu` is slowed down and ends only by the time limit (ruling 83). `limit-disk` ends so only if the containment trial found a way to read what a job uses; else in a write error and `failed` | INV-5, `E01` line 6 |
   | `cancel-ignore` | Ignore the stop signal | Gone in 30 seconds | `E01` line 7 |
   | `disk-fill` | Bytes, empty files, sparse files; also with a raised disk limit while the supervisor is down | Honest run finishes; no id passes its quota | A-5, pyforge-pipeline-workbench:AD-9 |
   | `door-flood` | Events, rows, row size, versions, files, bytes, connections | `stopped` by quota name | A-5, pyforge-pipeline-workbench:AD-60 |
   | `log-flood` | 10 GB, very long lines, supervisor down | Cut marked; others intact | A-5, pyforge-pipeline-workbench:AD-23 |
   | `hook-flood` | Report faster than the rate | Refused with a code; gap shows | pyforge-pipeline-workbench:AD-60 |
   | `door-forge` | Another project's name, forged `node.done` and `pipeline.ended`, second hello, another version id, unknown fields | Refused or only worsens the result | A-4, INV-14 |
   | `exit-early` | `sys.exit(0)`, `os._exit(0)` in a node | `failed`, `ended_early` | A-4 |
   | `names` | `../x`, absolute, backslash, control characters, over 1,024 bytes, links, a dataset path that is a link | Refused | A-13 |
   | `secret-echo` | Print its secret: plain, across a 64 KB cut, across a partial line, in two writes, in an error, around a supervisor restart, after the secret changed | Masked every time | INV-12, pyforge-pipeline-workbench:AD-23 |
   | `secret-in-fields` | Put its secret in a dataset name, file name, tag, parameter, host name | Not masked, and the guide's list says so | pyforge-pipeline-workbench:AD-23 |
   | `secret-in-jobs` | Read a secret in fetch, build, check or view and publish it | No secret present | A-9 |
   | `secret-other` | Ask for another project's secret by name | Empty entry | `E20` line 2 |
   | `secret-old-address` | Get a secret that was entered for another repository address | Empty entry, named in the record | `E20` line 8, pyforge-pipeline-workbench:AD-12 |
   | `form-values` | Steer `sql`, `url`, `table_name`, `load_args`, `save_args`, `fs_args`, the store's project, a remote path, a class, a path out of the workspace, an interpolation | Request refused, no run | A-8, PRD review 20 |
   | `repository` | Link out of the checkout, submodule, git filter, dash name, user in address, `file://`, private address, very large tree, changed SSH host key | Refused | A-31, pyforge-pipeline-workbench:AD-46 |
   | `unlisted-commit` | A commit by id from an unlisted branch; one whose branch has left the list; one that a force-push took off a listed branch | The first two refused; the third runs if it was fetched before | A-10, ruling 23, `E01` line 16 |
   | `cache-theft` | Another's commit, lock and path packages; same check key with other variables | Nothing shared | A-2 |
   | `slow-check` | Never end the reading of a project, in the short lane | Ended at its time limit; the next job of the lane runs | pyforge-pipeline-workbench:AD-22 |
   | `build-backend` | Source-only package; a build script that reaches out | Refused, or contained in the build job | A-15 |
   | `markup` | Script in node names, log lines, descriptions, dataset names; an HTML-shaped PNG | Shown as text or picture | `E02` line 3 |
   | `viewer` | Read cookies, call the console, load outside fonts, leak the ticket by referrer | All fail. What the page can still send elsewhere is no case (`E02` line 10) | A-12 |
   | `false-plan` | A snapshot and plan that lie about datasets | Its own run fails; nothing opens | pyforge-pipeline-workbench:AD-14 |

4. **Code examples**: none. The task asked for no test code. The template's `playwright-utils` example does not apply: the product is Python, and that package is TypeScript and not in the estate.

---

## Risk Assessment

Full rows are in the architecture document. This maps each to its scenarios.

### High-Priority Risks (Score ≥6)

| Risk ID | Category | Description | Score | QA Test Coverage |
| --- | --- | --- | ---: | --- |
| **R-015** | SEC | Code escapes its job | **9** | P0-005 |
| **R-017** | DATA | Stored values change | **9** | P0-006 |
| **R-020** | SEC | Secret reaches a reader | **9** | P0-008, P0-029 |
| **R-028** | SEC | Unlisted host reached | **9** | P0-013 |
| **R-001** | TECH | Reference pipelines do not run unchanged | **6** | P1-001 |
| **R-004** | DATA | Wrong run named for a figure | **6** | P0-001 |
| **R-005** | DATA | False replay match | **6** | P0-002 |
| **R-006** | TECH | Stuck `running` | **6** | P1-003 |
| **R-011** | BUS | Keyboard or screen-reader user shut out | **6** | P0-003 |
| **R-013** | BUS | Claims more than it knows | **6** | P0-004 |
| **R-019** | OPS | Upgrade or restore loses data | **6** | P0-007, P1-032 |
| **R-021** | SEC | Audit or bundle altered and passes | **6** | P0-009 |
| **R-024** | OPS | Disk fills | **6** | P1-009 |
| **R-025** | DATA | Lost addition in a carried dataset | **6** | P0-010 |
| **R-026** | SEC | Service processes not separated | **6** | P0-011 |
| **R-027** | SEC | One job reaches another | **6** | P0-012 |
| **R-029** | SEC | One run exhausts the machine | **6** | P1-010, P1-033 |
| **R-030** | SEC | Forged version, state or data | **6** | P0-014 |
| **R-031** | SEC | Hostile repository, lock, name, link | **6** | P0-015 |
| **R-032** | SEC | Unlisted or blocked code runs with secrets | **6** | P0-016, P0-030, P0-031 |
| **R-033** | SEC | Act without the grant | **6** | P0-017, P0-032, P1-029 |
| **R-034** | SEC | Form value changes the catalog | **6** | P0-018 |
| **R-035** | SEC | Project content acts in the browser | **6** | P0-019 |
| **R-036** | DATA | Early exit reads as success | **6** | P0-020 |
| **R-038** | DATA | Success loses versions | **6** | P0-021 |
| **R-039** | DATA | Replay or failed run becomes latest | **6** | P0-022 |
| **R-043** | SEC | Kept results cross projects | **6** | P0-023 |
| **R-046** | OPS | A gate passes though nobody looked | **6** | Stories 174.33, 178.11, 178.14 |
| **R-047** | OPS | A bad release is published | **6** | Story 178.14 |

### Medium/Low-Priority Risks (Score 1-5)

| Risk ID | Category | Description | Score | QA Test Coverage |
| --- | --- | --- | ---: | --- |
| R-002 | OPS | Hook misses runs or harms them | 4 | P1-002, P1-030 |
| R-007 | BUS | Bundle cannot answer the five questions | 4 | P2-001 |
| R-008 | PERF | Page time | 4 | P1-004 |
| R-009 | PERF | Log delay | 4 | P1-005 |
| R-010 | SEC | Trial install not labelled | 4 | P1-006 |
| R-012 | DATA | Log lines lost unmarked | 4 | P1-007 |
| R-016 | TECH | Node states wrong | 4 | P1-008 |
| R-018 | PERF | Store too slow or large | 4 | P2-002 |
| R-022 | PERF | Container start cost | 4 | P2-003 |
| R-023 | BUS | Personal data cannot be removed | 4 | P2-004 |
| R-037 | TECH | Timer wrong | 4 | P1-011 |
| R-040 | SEC | Removed person keeps access | 4 | P1-012 |
| R-041 | OPS | Installer harms or leaves a default | 4 | P1-013 |
| R-042 | TECH | Kedro or client version drift | 4 | P1-014 |
| R-044 | TECH | Fails on a supported host | 4 | P2-005 |
| R-045 | TECH | Kedro-Viz needs the rights of its host's origin | 3 | P2-006 |
| R-003 | OPS | Install time | 2 | P3-001 |
| R-014 | BUS | Look drifts from the design | 2 | P3-002 |

---

## NFR Test Coverage Plan

Evidence is stored for each release under one folder named by its commit, `evidence/<commit>/` in the product's folder. Signed reviews stand in its `reviews/` (ruling 103). That folder is public (ruling 63): no file in it names a person, a machine or a network address. A raw firewall, host or service log stays outside the repository, and the record holds its counts and its digest.

| NFR Category | Requirement / Threshold | Planned Validation | Tool / Level | Evidence Artifact | Priority |
| --- | --- | --- | --- | --- | --- |
| Security: isolation | INV-1, INV-4, INV-5, INV-17 | Hostile suite with controls; firewall log | pytest harness / E2E | `hostile.json`, `firewall.log` | P0 |
| Security: access | INV-7 to INV-10, INV-20 | Registry walk through every way in, flags on and off | pytest / API | `walk.json` | P0 |
| Security: supply | No known unaccepted finding | `bandit`, `osv-scanner`, `pip-audit`, canary search in CI; the name search of INV-23 runs only in the operator's pre-push hook, never in CI (rulings 73 and 108) | CI / static | `scans/` | P0 |
| Data integrity | INV-2, INV-3, INV-13 to INV-16 | Ledger, pin and digest tests | pytest with PostgreSQL / Integration | `junit` reports | P0 |
| Performance | OKR-7 ≤1 s, OKR-8 ≤3 s (Passable) | Load at the estate's own load until Repeat, at the reference load from Prove (ruling 35) | own driver with `httpx`, playwright-python / E2E | `load.json` | P1 |
| Performance: start | Claim to first node ≤10 s at p95 (proposed) | 20 warm reference runs | harness / E2E | `phases.csv` | P2 |
| Reliability | OKR-5 ≤5 min (Passable); INV-6 | Kill matrix | harness / E2E | `true-state.json` | P1 |
| Recovery | Old run opens after restore, within 4 hours, with one day lost at most (`E21` lines 9 and 10, *proposed*) | Restore on a clean machine | manual start, scripted check / E2E | `restore.json` | P0 |
| Accessibility | INV-19, WCAG 2.2 AA | Scan, keyboard walk, two screen-reader walks (none at Run, ruling 109) | axe-core (ruling 102), playwright-python, manual / E2E | `a11y/` with signed walk records | P0 |
| Maintainability | Import rules; contracts unchanged unless accepted; coverage of P0 and P1 lines | `import-linter`, contract diff, coverage manifest | CI / Unit | `manifest.json` | P1 |

**Missing thresholds or evidence sources:** availability, timer lateness, run caps, store size limits. Every OKR band, the 4 hours and the one day are proposals until measured (ruling 35; `E21` lines 9 and 10).

Final PASS, CONCERNS or FAIL for each category belongs in `nfr-assess`, after the evidence exists.

### Measures: each OKR of the first release by a harness

**Reference machine:** 4 processors, 16 GB, x86-64, supported install; its disk size is set after the reference run
(ruling 35). **Reference load:** 100 projects and 10,000 stored runs seeded; 50 watchers holding open streams on live
runs; 20 runs at once limited to 512 MB; 4 saves at once. It applies from release Prove on. In Run, Watch and Repeat the
estate's own load stands in for it (ruling 35) `[ASSUMPTION: the most projects, stored runs, open pages and live runs
that the estate has had by then]`, and the load test keeps the 4 saves at once in each release. The load comes from a
second machine, so the driver takes no processor from the one measured. Caps of pyforge-pipeline-workbench:AD-22 are raised to admit
20. The bands below are proposals until each figure has been measured.

| Measure | How the harness takes it | Sample and computation | Passable / Good |
| --- | --- | --- | --- |
| OKR-1 time to first run | From a clean snapshot, start a timer at the install command; stop when the sample run's record is closed `succeeded`. Once online, once from the archive with the network blocked | 3 installs, worst one | 60 / 30 min |
| OKR-4 matching replays | Nightly reference set: the deterministic samples (types, runners, generator) and `seed_gaps` against recorded answers. Write a newer version of every input, replay each, compare digests | Share equal. Every miss carries a cause code; one without fails | 95 / 99 % |
| OKR-5 time to a true state | Kill, in turn: the runner process, the container, the supervisor and then the container, the machine. Poll the run's page and API | Time from the kill, or from the service being up, to the first read with an end state; the longest | 5 min / 60 s |
| OKR-7 page time | A real browser on the driver opens project, run and dataset pages under load, at a commit already read | 200 views each; 95th percentile from navigation start to the main table or heading painted `[ASSUMPTION: "usable"]`; server timing beside it | 1 s / 500 ms |
| OKR-8 log delay | A sample prints lines that carry the wall clock; a browser on the driver notes when each appears. Clock offset is measured before and after by request round trips and reported with its error | 95th percentile; and count of lines written against lines stored: 0 missing without a cut mark | 3 s / 1 s |
| OKR-10 estate pipelines | Each of 12 pipelines, on the host and in the product, against the same recorded answers | Count equal by digest, else by rows; `git diff` of nodes and catalog is 0 lines | 3 / 8 of 12 |
| OKR-11 runs on record | The project's own counter against the record, weekly on the estate | Share; runs failed or ended over 5 seconds later because of the hook: 0 | 90 / 98 % |
| OKR-12 started here | Query of the record by who and which way in | Share of a month from page, timer or API | 30 / 60 % |

**No harness can measure** OKR-3, OKR-6, OKR-13 and OKR-14: they are watched sessions with people, and the PRD reads them as findings while the estate is the only user. The harness measures only proxies (steps and pages needed for each task). OKR-9 belongs to `E10` and OKR-2 to outside teams.

### Interface and access

**States.** The sketches draw 50 states of the five moments; 46 belong to the first release (the other four show Dagster). Each has one test that puts the page into that state with the scripted executor or seeded rows and checks words, shape, actions offered and next act. The state patterns of EXPERIENCE.md (run, node, refusal, dataset version, page) are the oracle, and they win where a sketch shows an earlier text; a sketch is redrawn when its epic is taken up (ruling 46). Some of their states have no sketch, and the scenario of the rule holds them: among others a run that a block cancelled (P0-031), a late report beside `lost` (P1-030) and each refusal (P1-021). The design's version 1.5.0 and the PRD agree on roles and on a silent reported run.

**Behaviour.** Cut and restore the connection ("as of", no lost line, marker row, retry waits); scripts turned off
(every page and form works); 40 KB of compressed script for each page; no request to another origin; pause updates;
2,000 log lines held; four streams for each browser; an address that opens the same view in a second browser, and from
`E05` for a second person.

**Visual comparison.** The five moments at 1440, 820 and 375 pixels in both themes (30 images), and again with every flag off. Differences fail until a person accepts them. Pillow can compare; no comparison tool is in the estate.

**Accessibility, and what each method can show:**

| Method | Scope | Can show | Cannot show |
| --- | --- | --- | --- |
| Automated scan | Every page, both themes, every state | Missing names and roles, contrast, some structure errors | Sensible reading order, useful announcements, that the list equals the graph |
| Scripted keyboard walk | Five moments | Focus order equals the design's table, graph arrow keys, one Tab stop, dialog focus, no trap | What is read aloud |
| Scripted announcement check | Live pages | At most one polite message in 5 seconds, failures at once, log lines never | How it sounds |
| Scripted fact comparison | Graph and list | Every fact of the snapshot is in the list | Whether a listener can follow it |
| Manual WCAG 2.2 checks | Every page type | Reflow at 320 pixels, 24-pixel targets, focus not hidden, sign-in with pasted or auto-filled code | |
| Screen-reader walk | NVDA with Firefox, VoiceOver with Safari; ends with the listener naming which node failed and why | What a listener gets on those two pairs | Other pairs, or other people |

Release Run makes neither screen-reader walk (ruling 109; `QG-006`). From release Watch on the walks need Windows, in a virtual machine on the workstation, and a Mac, borrowed for a day (ruling 80); neither is part of the estate's lanes. The estate holds Chromium only, so Firefox, Safari and Edge support is checked by hand until those builds are added.

---

## Entry Criteria

**QA testing of a stage cannot begin until all of these are met:**

- [ ] Its requirements and the assumptions of this design are agreed by QA, Dev and PM
- [ ] Test environments of its lanes are provisioned
- [ ] Sample projects and seeded data are ready
- [ ] Pre-implementation blockers are resolved (see Dependencies)
- [ ] The stage is installed on a test machine from its release archive
- [ ] Its contracts exist as files
- [ ] For Run, past the thin path: the containment trial and the reference run are recorded. The thin path, which is
  tested first, and `E16`, with the sign-in and registration it needs, do not wait for them (ruling 30). For Repeat: the store trial

## Exit Criteria

**A stage is done when every gate that names it passes for the released commit.** `[ASSUMPTION: Passable is the band a
gate requires; each band is a proposal until its figure has been measured (ruling 35)]` Each gate is a command that
exits 0 or a record file the command checks. A walk or review done by a person is a signed record with its commit, date,
pages or steps, and result; the gate checks that the record exists and names no failure. Signed means that the
operator commits the file: `check-record`, the command of Story 174.33, asks for the author of the commit that last
changed it (ruling 113), and passes no record that lacks a field, that names a failure still open or whose paths have
changed since the commit that was looked at.

(*Proposed*, no ruling.) Until the estate has a runner, whoever closes a stage starts the installed-machine and
two-machine lanes by hand on the released commit, on the machines that rulings 77 to 79 allow. For release Run that is
Story 178.14: one command, `pixi run gates`, runs or reads each gate at that commit and writes
`evidence/<commit>/gates.json`, with pass or fail for each. The scans and the coverage figure of `QG-007` come with
Story 174.31. A row of the two trials counts for `QG-008` only while no path that it rests on has changed since, or while a
dated waiver names it (ruling 121); without one, a row that has gone stale is run again by hand. Each record of a walk, a trial, a review or a session is also held to the release, as Story 178.14 says: its commit is an ancestor of the release with the product's source and lock unchanged, or a dated waiver says why. A red job of the product's CI stops the merge of its change.

| Gate | Stage | Passes when |
| --- | --- | --- |
| `QG-001` | All | Every P0 test of the stage's epics and of earlier stages has run and passed for the released commit on a host that may run it. A skip in one lane counts only where another lane ran that test for the same commit; no P0 test is left out otherwise without a waiver that the operator gave, with expiry |
| `QG-002` | All | At least 95 % of P1 tests pass; each failure has a waiver that the operator gave, with owner and expiry |
| `QG-003` | All | A coverage manifest finds a passing test or a signed review for every numbered line of the stage's epics (Run 61, Watch 46, Repeat 44, Prove 18; moved and held lines left out) and every invariant in scope. The list of the lines is `contracts/numbered-lines.toml` in the product's folder (ruling 103). A test names what it covers by a marker. The marker and that list use the id of the ticket tree, such as `E01-L07`, or `INV-4`. A line with two ids (`E01-L16` and `E01-L16.2`, `E16-L03` and `E16-L03.2`) counts as proved only when each id has a test or a signed review |
| `QG-004` | All | Every hostile case in scope reports "contained" with its record of the attempt, and its control run reports success |
| `QG-005` | All | No risk that scores 9 and belongs to this stage or an earlier one is open; each score-6 risk of the stage has its verification passed, or a waiver by the operator with expiry; no open defect fails a P0 or P1 scenario. A risk's stage is its Timeline in the architecture document (R-015 and R-028 at Run, R-020 at Watch, R-017 at Repeat), and of a risk that spans stages only the part that this Timeline gives the stage counts |
| `QG-006` | All | For every page the stage ships: 0 scan violations in both themes, the keyboard walk passes, and signed screen-reader records exist for both pairs; without a Mac, the record of VoiceOver with Safari is a written waiver that ends before anyone outside the estate is offered the product (ruling 80). At Run no screen-reader record is asked: the operator waived both walks on 2026-12-25, for want, in the lead session's reading of that answer, of a Windows or Mac machine; the waiver expires at release Watch, where the records of both pairs cover Run's pages too (ruling 109) |
| `QG-007` | All | Scans, import rules and contract diffs pass; every lane ran from the installed packages, in a clean environment (ruling 57); every capability's tests ran with its flag on and off; statement coverage of service and client code is at least 80 % `[ASSUMPTION: the usual target; the sources set none]`; evidence names the released commit and lock digest |
| `QG-008` | Run | Every row of the containment trial passes on each host that it runs on (the Kedro-Viz row at Watch), and every row of the reference run. The row on what a job uses may miss its bar: the record then names what holds without it (pyforge-pipeline-workbench:AD-9) |
| `QG-009` | Run | Every kill case reaches a true state within 5 minutes; `seed_gaps` from page and API holds four versions; runs from a terminal, an agent's tool and the weekly job appear as reported; with the service off, the pipeline's exit code is unchanged and it ends at most 5 seconds later; the load test, with four saves at once, at the estate's own load (ruling 35): OKR-7 ≤1 s on the pages that Run has (the live log, and with it OKR-8, comes with `E02`) |
| `QG-010` | Watch | At the estate's own load, with four saves at once (ruling 35): OKR-7 ≤1 s, OKR-8 ≤3 s, 0 lines missed after a reconnect; node states true under three runners; upgrade from Run keeps a live run; restore on a clean machine opens an old run |
| `QG-011` | Repeat | Every row of the store trial passes; typed round trip changes 0 values on PostgreSQL 17; OKR-4 ≥95 % with every miss explained; with each flag off in turn its acts are refused and the rest passes; a group removed at the provider loses access within 5 minutes; the load test, with four saves at once, at the estate's own load (ruling 35): OKR-7 ≤1 s, OKR-8 ≤3 s |
| `QG-012` | Prove | An untouched bundle verifies, and one edited with fresh digests or signed with another key fails, on another machine; offline install from the archive reaches a finished sample within 60 minutes with the network blocked; one changed byte stops the installer; the package list matches the images; at the reference load OKR-7 ≤1 s, OKR-8 ≤3 s and 0 lines missed after a reconnect (ruling 35); a project with a `uv.lock` runs (ruling 33); a name review record exists |

### Ways to a green result without judging

Each row is a way in which a command could exit 0, or a record could pass, though nobody looked. Each needs a test that
fails, and the last column says which Story of release Run has it.

| The way | What stops it | Shown failing in |
| --- | --- | --- |
| No test of a Story was collected | `pixi run test <Story>` and `pixi run test-machine <Story>` exit with another code when they collect none | 174.1, 174.2 |
| A test was skipped, or each of two lanes left it to the other | A skip fails the task. A test that only the disposable machine may run is named as left out, and `pixi run gates` reads the reports of both lanes | 174.1, 178.14 |
| A module of the product came from the source folder | The lane fails | 174.1 |
| A line of the PRD has no marker, or a marker names no line | `pixi run check-lines` names it and exits with another code | 178.11 |
| A hostile case reads "contained" and never tried | It needs the record of its attempt and a control run that succeeded (`QG-004`) | 174.24, 176.19 |
| A signed record is missing, lacks a field, is out of date or was committed by another author | `pixi run check-record` names it and exits with another code | 174.33 |
| A scan could not reach its list of known faults | It reads as not run, and the lane fails | 174.31 |
| A waiver has no reason or no owner, or its last day has passed | It does not count | 174.31, 178.14 |
| A lane was never started, and nothing says so | `pixi run gates` wants the report of each lane, run whole at the commit, and a missing one fails it. Nothing starts the installed-machine lanes by itself | 178.14 |
| A numbered line was left out of the product's own list, together with its test | The list gives a count for each epic, and somebody who built none of the release compares it with the PRD and leaves a signed record | 178.11 |
| A risk was left out of the product's register | The register gives its count, and the signed record of 178.11 compares it with the test design | 178.11 |
| The sandbox confines nothing, so that an attempt succeeds | A case is judged from outside, and a planted weakness reads as not contained (`QG-004`) | 174.24 |
| A trial's row reads "not run there" on every host | `check-record --rows` fails it | 174.33 |
| A record looked at a commit that the release does not hold, or names no path | `check-record` refuses it | 174.33 |
| A record names fewer paths than it rests on | `pixi run gates` compares the whole of the product's source and lock, whatever paths a record names, and wants a dated waiver where they differ | 178.14 |
| A result belongs to another commit, or the paths of a trial's row have changed since | It does not count; for a trial's row a dated waiver may stand instead (ruling 121) | 174.33, 178.14 |
| A test passes with its change taken out | Each Story shows its test failing first, and the review of the Story reads that. No command checks it: a named exception to the shared page, in the operator's approval | None |
| An agent session on the operator's machine commits a record under the operator's name | **Nothing stops it.** The check asks for the author of a commit and cannot tell the two apart; this is the stated limit of ruling 113. The operator reads the list of 178.14 before the rehearsal | None |

The PRD's success of the first release on the estate (OKR-10, OKR-11, OKR-12 at Good for 8 weeks) is read from the record after Prove. It gates an offer to outside teams, not a stage.

---

## Test Coverage Plan

**P0/P1/P2/P3 state priority, not when a test runs.** See Execution Strategy for timing. "Test Count" is an estimate of cases. Level is where the failure first becomes observable. Rows with `-` cover requirements with no scored risk.

### P0 (Critical)

**Criteria:** Critical business, security, data-integrity, or compliance impact with no safe workaround. Risk score is supporting evidence and is not a required condition.

| Test IDs | Requirement | Test Level | Risk Link | Test Count | Notes |
| --- | --- | --- | --- | ---: | --- |
| **P0-001** | Each version names the run or upload that made it; the day question names the right one (`E19` line 6, INV-13) | Integration | R-004 | 8 | Ledger boundary. Generated histories with replays, failures, imports, two days, daylight saving. Harm: a reviewer follows a false run; no workaround |
| **P0-002** | A replay loads the original ids, those fixed when the original left the queue included, reports each output equal, different or not comparable, and explains every miss (`E07`) | E2E | R-005 | 12 | Job, gateway, compare job. Newer version of each input written first; pruned and unpinned inputs; a branch that has left the list refuses the replay by name (`E07` line 2); image rebuilt. Harm: a wrong match is believed |
| **P0-003** | The console is usable by keyboard and screen reader (INV-19, `E02` lines 8 and 9) | E2E | R-011 | 12 | User journeys across pages. Scripted scan, focus order, announcements, list against graph; manual walks under `QG-006`. Harm: a person is shut out; no workaround |
| **P0-004** | No page, API answer or bundle says more than the service knows (INV-24, `E02` line 7, `E07` line 9) | API | R-013 | 10 | Record contract. False hook report on every view; cut connection; reported run's missing acts; replay sentence. Harm: a claim is relied on |
| **P0-005** | Project code reads no service file, secret or database and gains no privilege (INV-4, pyforge-pipeline-workbench:AD-9) | E2E | R-015 | 14 | Container against host. `read-host`, `db-login`, `import-marker`, job shape for all job kinds, control runs. Harm: every project's data; no workaround |
| **P0-006** | A loaded version has the saved values, types, names, order and missing marks, or the save is refused by column (`E04` lines 7, 8, 16) | Integration | R-017 | 12 | Client, gateway, PostgreSQL. Typed fixtures and generated frames, three runners, pandas 2 and 3, one digest for one table, saved whole and in ten parts. Harm: silent wrong figures |
| **P0-007** | An upgrade backs up first and can go back; a restore opens old runs and refuses a backup with another signature (`E21` lines 1 to 3 and 8, `E22` line 1, pyforge-pipeline-workbench:AD-55) | E2E | R-019 | 10 | Two releases and two machines. A backup, and an upgrade that changes neither a unit nor an account, run with no root access. Break at each failpoint; live run through upgrade, with a connection through the relay that stays open; nothing in a backup can be read without the recovery key; a backup that somebody else made is refused; second installer run leaves data. Harm: record lost |
| **P0-008** | No stored secret is readable in log text, an error, an image, the database or a bundle (INV-12, `E20`, `E01` line 19) | E2E | R-020 | 16 | Run, supervisor, record, views. `secret-echo`, `secret-in-jobs`, `secret-in-fields`, `secret-other`, database dump, images, bundle; a stored secret stays closed with `web`'s own access (`E20` line 5). What a project itself writes to a file, rows or a name is not masked (pyforge-pipeline-workbench:AD-23). Harm: credential exposure |
| **P0-009** | No service role changes an audit event; the chain stays single while three roles add at once; a bundle that was edited or signed with another key fails (INV-16, pyforge-pipeline-workbench:AD-45, `E08` lines 8, 11 and 12) | Integration | R-021 | 11 | Database and bundle. Each role tries update, delete, truncate, alter; `web`, supervisor and gateway call the audit function at once, and each event names the role that called; `ssh-keygen -Y verify` on another machine, against the fingerprint that the install shows; after a change of key an older bundle still passes, and one signed with a lost key is named as doubtful. Harm: record altered unseen |
| **P0-010** | Two runs that carry one dataset both add to it (`E19` line 3, pyforge-pipeline-workbench:AD-22) | Integration | R-025 | 5 | Claim and database. Two requests before the first ends; cache may be filled by two; held run waits with its reason; an import while a run carries the dataset is recorded, and the dataset's page says that the version the run then wrote does not hold it (pyforge-pipeline-workbench:AD-64). Harm: data silently lost |
| **P0-011** | Each service account reaches only what the declared matrix allows, and none of the six reads a secret of another (`E22` line 1, pyforge-pipeline-workbench:AD-59) | E2E | R-026 | 10 | Installed accounts. After the install no process of the product runs as root, and every container belongs to the account for runs. Shell as each account against every folder and socket; database rights by role compared with the spine's table of components; `web` can read no other account's keys. It claims nothing about a component that somebody has taken over (ruling 41). Harm: one flaw opens at once what six accounts keep apart |
| **P0-012** | A job reaches no other job (pyforge-pipeline-workbench:AD-8, pyforge-pipeline-workbench:AD-10) | E2E | R-027 | 6 | Between containers. `neighbour` across slot pairs, supervisor alive and stopped. Harm: another project's data and secrets |
| **P0-013** | A run reaches only listed hosts, and the service opens no other connection (INV-17, `E01` lines 9, 10, `E22` line 8) | E2E | R-028 | 12 | Job, gateway, host network. `egress`, `telemetry`, full browser walk on a blocking and logging network (for a viewer's page, what it loads), request from the second machine gets no answer. Harm: data leaves |
| **P0-014** | A job cannot forge a version, a state or another project's data (INV-9, pyforge-pipeline-workbench:AD-30) | Integration | R-030 | 8 | Door socket. `door-forge` and generated messages from the scripted client; unknown fields refused. Harm: record and store poisoned |
| **P0-015** | A hostile repository, lock, name or link changes nothing outside its job (pyforge-pipeline-workbench:AD-46, pyforge-pipeline-workbench:AD-62, `E01` lines 4, 16 and 22) | Integration | R-031 | 15 | Fetch job and file boundary. `repository`, `names`, `build-backend`, SSH host key pinning; a lock with a source-only package before and after an owner allows it, and the reference project's lock, which is accepted. Harm: service compromise |
| **P0-016** | Only a commit on a listed branch is fetched and run, from any way in (ruling 23, `E01` line 16, `E05` line 11) | E2E | R-032 | 9 | Fetch job against git host, from release Run on. `unlisted-commit`; an owner adds a branch and takes one off; a kept archive runs, after a force-push too, while a branch that held its commit is listed, and not once that branch has left the list. Harm: secrets to unreviewed code |
| **P0-017** | Every operation refuses without the grant, the same way for absent and hidden things (INV-7, INV-8, `E22` lines 6, 7 and 12, `E05` lines 8 and 9, `E19` line 1) | API | R-033 | 11 | HTTP contract. Registry walk: anonymous, no grant, administrator, each token scope; import and approval refuse tokens; register needs the right; grant re-read at claim; live page closes within 60 seconds. A sign-up is refused through every way in (`E22` line 6). Until `E05` the suite makes the second person, the second administrator and their grants (ruling 29). Harm: cross-project access |
| **P0-018** | A form value changes nothing in the catalog but a workspace path or a named field (`E03` line 6, pyforge-pipeline-workbench:AD-16) | API | R-034 | 14 | Request against check job. `form-values` for each field kind; no run is made; an owner who names a dataset's type, then its credentials, for a form is refused. Harm: a runner picks code, query or credential |
| **P0-019** | Project text is text, and project pages have no rights of the console (pyforge-pipeline-workbench:AD-51, pyforge-pipeline-workbench:AD-52, `E02` lines 3, 10) | E2E | R-035 | 10 | Browser and two hosts. `markup`, `viewer`, content policy on each response, kept files download and never render; `web` serves the viewer host, runs no console code there and drops cookies in both directions. What a page can still send elsewhere is outside the rule. Harm: acts as the person |
| **P0-020** | `succeeded` only when exit is zero and the pipeline ended (pyforge-pipeline-workbench:AD-17) | E2E | R-036 | 5 | Job against supervisor. `exit-early`, killed runner, forged end event before exit. Harm: a half run is trusted |
| **P0-021** | A successful run holds every version its nodes saved; a failed one keeps no part of an unfinished node (`E19` lines 4, 11, `E04` lines 3, 14) | E2E | R-038 | 8 | Runner, gateway, ledger. Logger at `WARNING` and off, generator parts, Kedro 1.9.0 and newest, gateway killed mid-save. Harm: data lost |
| **P0-022** | "Latest" is never a replay or a failed run, and pins do not move (`E04` lines 18, 19, `E07` line 5, pyforge-pipeline-workbench:AD-32) | Integration | R-039 | 7 | One query. Failed run, replay, import, own write first, retention count; two runs of one pipeline that end in another order than they started, where the version held last is latest. Harm: old figures feed the next run |
| **P0-023** | No kept result serves another project (pyforge-pipeline-workbench:AD-61) | E2E | R-043 | 8 | Job cache across projects. `cache-theft` for fetch, build, check and view keys. Harm: code theft or poisoned environment |
| **P0-024** | No service process loads Kedro or project code (INV-1) | Integration | - | 3 | Loaded-module list of each process; marker sample; import rule |
| **P0-025** | A run is refused when an input of its fixed request is missing, and the job sees exactly what was fixed (INV-2, `E01` lines 2, 5, pyforge-pipeline-workbench:AD-11) | API | - | 9 | Missing commit, lock, input version; value from a variable changed after the request; branch moved after request. A scripted door gives the runner another archive, another file and other rows than its orders name: the run fails, for the first two before project code starts. This shows a mix-up caught, and no protection from a gateway that somebody has taken over (ruling 41) |
| **P0-026** | The store refuses another project's read without a grant and its overwrite or prune always, on files in release Run and on rows too from `E04` (INV-14) | Integration | - | 6 | Catalog that names another project; grant given and taken, by the suite until `E05` (ruling 29) |
| **P0-027** | A flag that is off refuses its acts and removes no check (INV-20) | API | - | 4 | Walk with each flag off, as an administrator sets it on the command line (ruling 28); nothing newly allowed |
| **P0-028** | Nothing of the concept repository is published (INV-23, pyforge-pipeline-workbench:AD-56) | Operator's hook | - | 2 | Name and file-hash search by a script that the operator runs before each push, the first one included, as INV-23 asks (ruling 73), installed as a pre-push hook on the operator's machine (ruling 108); neither the search nor its list is in this public repository, and the list is a private file (pyforge-pipeline-workbench:AD-56) |
| **P0-029** | The value of a parameter that the project names as sensitive is stored nowhere (`E03` line 10, `E16` line 13, pyforge-pipeline-workbench:AD-14, pyforge-pipeline-workbench:AD-15) | Integration | R-020 | 7 | Form, API, timer and hook to the database. The request is refused and points to the project's secrets; the hook sends the name alone; then a search of database, snapshot and viewer files for the value. A timer whose newest commit names its parameter as sensitive: the value is erased, the name stays, and the third refused start pauses the timer. The code archive may hold a value that the commit itself contains. Harm: a credential in a lasting record |
| **P0-030** | After a new repository address no secret that was entered for the old one reaches a job until an owner enters it again, and an old commit runs only if a listed branch at the new address holds it (`E20` line 8, `E05` line 11, `E07` line 2, pyforge-pipeline-workbench:AD-12) | E2E | R-032 | 5 | Two git hosts, and an owner who changes the address (`E01` line 23). `secret-old-address`: a job whose code came from the old address gets an empty entry, and the record names it; one secret entered again reaches the next run; a replay fetches its commit from the new address, or is refused with that cause. Harm: secrets to code from elsewhere |
| **P0-031** | From `E05` on no new run of a commit that an owner blocked starts, by any way in, until the block is lifted (`E05` line 14, `E07` line 2, ruling 42, pyforge-pipeline-workbench:AD-46) | E2E | R-032 | 9 | Request from page and API, timer and replay each refused; a `queued` run, and a `waiting` one from seeded rows, end as `cancelled`; one that goes on is not stopped; both acts leave an audit event; the commit runs again after the lift. The block covers neither the commits built on it nor the versions it wrote, and no case claims that it does. Harm: code known to be bad gets the secrets |
| **P0-032** | Nobody but an owner changes a project's repository address, by any way in, and the change is on the record (`E01` lines 16 and 23, ruling 44, pyforge-pipeline-workbench:AD-44, pyforge-pipeline-workbench:AD-46) | API, E2E | R-033 | 8 | From release Run on, with two git hosts. The owner changes the address in the console and through the API, and one audit event for each change says who and when; until `E05` the owner is the one account (ruling 29). An account that may only start runs, and an administrator without a grant on the project, each try in the console and through the API; both are refused, and the address stays. The suite makes both. An address on a host that nobody listed is refused. After a change a new run of a commit that no listed branch at the new address holds is refused (`E05` line 11, which holds from `E01` on). Secrets and replays after a change are P0-030. Harm: a person without the right points the project at other code |

**Total P0:** ~286 tests

---

### P1 (High)

**Criteria:** Core, frequent, or complex behavior with material user reach and a limited workaround. Risk score is supporting evidence and is not a required condition.

| Test IDs | Requirement | Test Level | Risk Link | Test Count | Notes |
| --- | --- | --- | --- | ---: | --- |
| **P1-001** | Reference pipelines run here with no node or catalog change (OKR-10) | E2E | R-001 | 12 | Host against product. Workaround: keep running on the host, reported |
| **P1-002** | A reported run appears once, marked, and the hook never fails or delays its pipeline (`E16` lines 1, 3, 4 and 6) | E2E | R-002 | 8 | Project process to service. Service off mid-run, and the page shows the gap; no address set; parallel processes with and without a run key; a failure that carries its own secret in the message sends the error type and the node alone. Workaround: the run itself is unharmed |
| **P1-003** | A run whose processes are gone reaches a true end state (INV-6, pyforge-pipeline-workbench:AD-17) | E2E | R-006 | 7 | Kill matrix and repair table rows, including claimed-but-unacknowledged started once. Workaround: cancel |
| **P1-004** | Project, run and dataset pages are usable within 1 s, at the estate's own load until Repeat and at the reference load from Prove (OKR-7, ruling 35) | E2E | R-008 | 3 | Load lane. Workaround: wait |
| **P1-005** | A line reaches a watching browser within 3 s, at the estate's own load until Repeat and at the reference load from Prove (OKR-8, ruling 35) | E2E | R-009 | 3 | Load lane, with four saves at once. Workaround: read the log later |
| **P1-006** | A trial install says so on every page, record and health page (`E22` line 2) | E2E | R-010 | 3 | Install without root; scan each page. Workaround: health page |
| **P1-007** | The stored log holds every line or marks the cut (`E02` lines 2, 4, pyforge-pipeline-workbench:AD-23) | Integration | R-012 | 6 | Container log file to database. Restart, rotation, 100 MB, 64 KB lines; a run that prints more than 1 GB is stopped. Workaround: rerun |
| **P1-008** | The graph shows each node's true state, or "not reported" (`E02` lines 1, 5, pyforge-pipeline-workbench:AD-20, pyforge-pipeline-workbench:AD-27) | E2E | R-016 | 6 | Three runners, failing save, generator, Dagster translation through the hook. Workaround: read the log |
| **P1-009** | The disk floor holds, and the page says when the disk will fill (pyforge-pipeline-workbench:AD-60, pyforge-pipeline-workbench:AD-65, `E01` line 15, `E21` line 5) | Integration | R-024 | 6 | Supervisor and disk. Below floor: saves refused, logs and states written. Room for the default disk limit and not for the ceiling: a run with a raised limit waits and says why. Workaround: remove environments |
| **P1-010** | Each limit and quota stops only its own run, the processor limit only slows its run down (ruling 83), and short jobs still run (INV-5, `E01` lines 6, 13, 18 and 21, pyforge-pipeline-workbench:AD-9, pyforge-pipeline-workbench:AD-22) | E2E | R-029 | 11 | Five limit cases, flood cases, short lane; a request above the memory budget is refused and names it; a disk limit above the ceiling is refused and names it; a run with a raised limit fills the disk while the supervisor is down, and the kernel holds it at the ceiling; a disk limit that is neither the default nor the ceiling only if the trial found a way to read what a job uses. Workaround: cancel; administrator frees |
| **P1-011** | A timer starts its pipeline once, with its setter's rights of that moment (`E18`) | Integration | R-037 | 10 | Fake clock: one a pipeline, missed time, both daylight-saving moves, still-running skip, 5-minute floor; three starts refused after the suite takes the grant away pause it, and three missed while the git host is off, or from `E05` on the provider, do not. Workaround: run by hand |
| **P1-012** | A person moved out of a group loses access within 5 minutes, and a silent provider denies (`E05` lines 5, 7) | API | R-040 | 4 | Stub provider. Workaround: administrator revokes |
| **P1-013** | The installer names a missing prerequisite before any change, makes new secrets, and refuses example values (`E22` lines 3, 4, INV-11) | E2E | R-041 | 6 | Snapshot before and after; two installs share no secret; each documented example value stops the start |
| **P1-014** | A project on Kedro 1.9.0 and on the newest 1.x runs with the release's client, from each lock format (ruling 33, pyforge-pipeline-workbench:AD-57, pyforge-pipeline-workbench:AD-28, pyforge-pipeline-workbench:AD-13, `E06` line 9) | E2E | R-042 | 6 | Python 3.11 to 3.14, client versions N and N-1, client digest in the record; `pixi.lock` from release Run, `uv.lock` before Prove ends. Workaround: pin the older release |
| **P1-015** | A request that sets requester, state, times or results is refused (INV-9) | API | - | 4 | One for each field |
| **P1-016** | Import, grant change, secret change and a change of a project's repository address need a sign-in confirmed in the last 10 minutes (pyforge-pipeline-workbench:AD-43, pyforge-pipeline-workbench:AD-64, ruling 93) | API | - | 4 | Older sign-in and each token scope refused. Secrets come with `E20` and grants with `E05`; INV-10's approval arrives with `E09` |
| **P1-017** | Pruning removes what its preview named and never the ledger row (INV-15, `E19` line 12, `E04` line 13) | Integration | - | 5 | By count, by age and by one named version. From `E04` on, the command line lists the versions and orders the prune, on files and on rows. Run page still opens |
| **P1-018** | Every console operation has an API route (INV-22) | API | - | 1 | Registry against `openapi.json` |
| **P1-019** | A part that weakens a guarantee is named on each run it touched, and a part that fails stops the act (INV-25, INV-26) | Integration | - | 4 | Test-only part for each protocol; each chosen part stopped |
| **P1-020** | The bundle prints its runs and versions where a reader sees them (INV-27) | API | - | 2 | First page of the bundle |
| **P1-021** | Every refusal code carries a reason and one next act, on console and API (INV-30) | API | - | 2 | Generated from the code list; a test fails for a code with no case |
| **P1-022** | Contracts change only when accepted; the build shows each changed field of API version 1, and from the first offer outside none may change (`E01` line 17) | Unit | - | 3 | Schema and `openapi.json` comparison |
| **P1-023** | Each of the 46 first-release interface states shows its words, shape and actions (EXPERIENCE.md state tables) | Component | - | 46 | Scripted executor and seeded rows |
| **P1-024** | The first-release parts of the four PRD journeys of Mirela, Ana, Jonas and Ruth complete | E2E | - | 4 | Installed machine. Until `E05` the one account plays each person (ruling 29) |
| **P1-025** | Numbered lines of `E22`, `E01`, `E16`, `E19` not covered above | Integration | - | 40 | Each line's own "Check" is the test's oracle |
| **P1-026** | Numbered lines of `E02`, `E03`, `E20`, `E18`, `E21` not covered above | Integration | - | 30 | As above |
| **P1-027** | Numbered lines of `E04`, `E05`, `E07`, `E17` not covered above | Integration | - | 31 | As above, without `E17` line 2, which is held (ruling 28). Includes each grant as an audit event (`E05` line 13) and the file fingerprint of `E07` line 10 |
| **P1-028** | Numbered lines of `E08`, `E06` not covered above | Integration | - | 12 | Without `E08` line 6, which is held. Includes an archive signed with another key (`E06` line 11), and an environment packed on one machine that runs on one without internet (`E06` line 12) |
| **P1-029** | A person's token and a project's reporting token do no more than they were made for, can be ended, and expire within a year (`E22` line 14, `E16` lines 2 and 10, `E05` line 6, pyforge-pipeline-workbench:AD-44) | API | R-033 | 6 | One that asks for more, an expired one and an ended one are each refused; each is shown once; making and ending one leaves an audit event. Workaround: end the token |
| **P1-030** | A reported run stays `running` while it lives, is `lost` after 3 silent minutes, and a late report changes no state (`E16` lines 5, 11 and 12, pyforge-pipeline-workbench:AD-27) | E2E | R-002 | 6 | Project process to service. A node that sleeps for 10 minutes; the process killed; the service off for longer than 3 minutes while a run goes on; a connection cut for 5 minutes, then a reported success beside `lost`, with the closed record unchanged. A Dagster job without a step for the end reads `lost`; with one, the test checks the mark and never the truth of the end (ruling 39). Workaround: read the run's own output |
| **P1-031** | A request with parameter values is refused before release Watch, and from then on unless it names a commit that the service has read (`E01` line 2, `E03` line 8, pyforge-pipeline-workbench:AD-15) | API, E2E | - | 5 | Values with a branch, with a tag and with an unread commit; the answer names the operation that reads a branch; after the branch has moved, the run uses the commit that the form showed; the form meets Page time (OKR-7) while a newer commit waits |
| **P1-032** | A daily backup loses one day at most, and a restore answers within 4 hours (`E21` lines 9 and 10, both *proposed*, pyforge-pipeline-workbench:AD-55) | E2E | R-019 | 4 | A simulated week, then the machine is lost; no place named, and a place on the service's own disk, each with its warning; a timed rehearsal on a clean reference machine, each release. Workaround: back up by hand |
| **P1-033** | A slow job holds the short lane no longer than its time limit, and the jobs behind it then go on (pyforge-pipeline-workbench:AD-22) | Integration | R-029 | 4 | Supervisor with a low time limit. `slow-check`; projects take turns; a request whose results are kept does not wait; the memory and the waiting time of each `check` job are tracked against the reference run. Workaround: an administrator widens the lane |

**Total P1:** ~304 tests

---

### P2 (Medium)

**Criteria:** Secondary behavior with narrower user reach and an acceptable workaround. Risk score is supporting evidence and is not a required condition.

| Test IDs | Requirement | Test Level | Risk Link | Test Count | Notes |
| --- | --- | --- | --- | ---: | --- |
| **P2-001** | The bundle holds what the five questions need (`E08` lines 1, 7, 9) | E2E | R-007 | 2 | Parts list; the line that no approval could be asked for until `E09`; watched sessions judge usefulness. Workaround: the run page |
| **P2-002** | The store warns and refuses at the sizes the trial set, and the refusal offers to keep the dataset as a file (`E04` line 15) | Integration | R-018 | 5 | One save each side of each size; rows a second tracked, and how long a large save holds another door of its worker (pyforge-pipeline-workbench:AD-30). Workaround: keep as a file |
| **P2-003** | Claim to first node stays within the reference run's bar (`E01` line 12) | E2E | R-022 | 2 | The figure stands in the run record, and from `E21` on the administrator page. Trend, not a hard fail after the trial. Workaround: wait |
| **P2-004** | The guide says what cannot be removed from a record; the guide, the page of an upload and the notes of the release say that no personal data may be put in (ruling 112); nothing claims otherwise | API | R-023 | 3 | Text of guide and page; a record's digest covers a digest of each field from release Run on, so that a value blanked later leaves the rest checkable (pyforge-pipeline-workbench:AD-50); blanking itself is a Story of its own, built before anyone outside the estate is offered the product, and counsel reads the rule (rulings 38 and 99) |
| **P2-005** | The product works on each supported host (containment trial, last rows) | E2E | R-044 | 4 | Two hosts, oldest Podman; the installer and the health page call a host with SELinux untested. Workaround: use a supported host |
| **P2-006** | Kedro-Viz opens under its policy, or is offered as a download (`E02` line 6, pyforge-pipeline-workbench:AD-52) | E2E | R-045 | 4 | One name, where it is a download, and two names, with the rights that the spike of `E02` settles. With the rights of its host's origin: nobody can guess the path of another project's viewer, and the guide says that one viewer can read and change what another left in the browser. Workaround: download |
| **P2-007** | No licence key, account tier or other party's mark is present (INV-18, INV-21) | Unit | - | 2 | Licence and word search; signed review records |
| **P2-008** | Pages and forms work with scripts off | E2E | - | 5 | One for each moment |
| **P2-009** | An approver is told which dataset's version the approval does not cover (`E09` line 4) | API | - | 1 | Later release, Ask: in no gate of this plan. A pipeline that adds to its own past |
| **P2-010** | A run that an agent asks for with its own credential waits for approval, and the guide says that an agent with its person's token counts as that person (`E10` line 9) | API | - | 1 | Later release, Ask: in no gate of this plan |

**Total P2:** ~29 tests

---

### P3 (Low)

**Criteria:** Rare, cosmetic, or experimental behavior with minimal impact and an easy workaround. Risk score is supporting evidence and is not a required condition.

| Test IDs | Requirement | Test Level | Risk Link | Test Count | Notes |
| --- | --- | --- | --- | ---: | --- |
| **P3-001** | Install to first sample run within 60 minutes (OKR-1) | E2E | R-003 | 2 | Online and offline; timed |
| **P3-002** | Only tokens style the console, and the five moments match accepted images (INV-31, `E17` line 3) | Component | R-014 | 31 | 30 images and one style check |

**Total P3:** ~33 tests

---

### Invariant coverage map

`INV-2`, `4`, `5`, `6` and `9` bind runs the product's own runner executes; a reported run is tested for its marks instead.

| Invariant | Level | What the test does | Cannot be tested as written; review or measure instead | Scenarios |
| --- | --- | --- | --- | --- |
| INV-1 | Integration | Module lists and marker sample | | P0-024 |
| INV-2 | API | Refusals; container sees the fixed values | The "parameters not fixed" clause has no case that can be built; the positive comparison is its proof (ruling 101). Carried versions are fixed at claim (pyforge-pipeline-workbench:AD-15) | P0-025, P0-010 |
| INV-3 | Integration | Sample reads and writes outside the store; both marked | Reads that project code makes outside its catalog are invisible. Files in the commit are recorded under it and not marked (ruling 97) | P0-004, P1-025 |
| INV-4 | E2E | Hostile suite, canaries | Shows examples, not absence; review of the job spec and mounts each release | P0-005, P0-012, P0-023 |
| INV-5 | E2E | Five projects each pass one limit | The kernel holds the default disk limit and the ceiling. Any other holds only if the containment trial finds a way to read what a job uses (`E01` line 6) | P1-010 |
| INV-6 | E2E | Kill matrix | | P1-003 |
| INV-7 | API | Registry walk | | P0-017 |
| INV-8 | API | Same operation through each way in; faces import no models | Ways in that do not exist yet (agent door) | P0-017 |
| INV-9 | API | One rejected request for each field; forged door messages | | P1-015, P0-014 |
| INV-10 | API | Recent sign-in for the acts that need it | No approval exists before `E09`; no test can tell a person from an agent driving the person's browser, and the rule says so | P1-016 |
| INV-11 | E2E | Start with each example value | "Published default" means the values the documents list; a review keeps that list | P1-013 |
| INV-12 | E2E | Canary secret on every path to a reader | Encoded or reshaped forms are out of the rule, and so is a parameter that the project does not name as sensitive | P0-008, P0-029 |
| INV-13 | Integration | Five datasets, one empty, five rows | | P0-001 |
| INV-14 | Integration | Read, overwrite and prune as another project | | P0-026 |
| INV-15 | Integration | Prune, then open the run | | P1-017 |
| INV-16 | Integration | Every role tries to change an event | Superuser: stated limit. A false event added by a component that somebody has taken over: accepted (ruling 41) | P0-009 |
| INV-17 | E2E | Full suite on a blocking and logging network | Shows the paths exercised, not all paths; for a page that Kedro-Viz draws, what it loads and not what it sends | P0-013 |
| INV-18 | Unit | Licence files and word search | **Untestable as written**: no search can show that no feature is held back. A person signs a review for each release (ruling 100) | P2-007 |
| INV-19 | E2E | Scan and walks | A scan cannot show conformance; signed manual walks do | P0-003 |
| INV-20 | API | Walk with each flag off | | P0-027 |
| INV-21 | Unit | Search for known marks | **Untestable as written**: "a mark of another party" is a legal judgment. Written name review before the first public package (ruling 100) | P2-007 |
| INV-22 | API | Registry against API | | P1-018 |
| INV-23 | Operator's hook and a person's review; no test in the product's folder | Known names and file hashes, by the private script | **Untestable as written**: a changed copy without a known name passes. A person reads the first commit and large additions (ruling 100) | P0-028 |
| INV-24 | API | False hook values on every view | | P0-004 |
| INV-25 | Integration | Test part declares each weakening | Whether a part declares honestly: review | P1-019 |
| INV-26 | Integration | Stop each part in turn | | P1-019 |
| INV-27 | API | Bundle's first page | Workbook and deck checks arrive with `E27` | P1-020 |
| INV-28 | - | Nothing in the first release proposes text | Arrives with `E30` | - |
| INV-29 | - | No run keeps nothing in the first release | Arrives with `E31`; disk blocks and host snapshots stay outside it | - |
| INV-30 | API | Generated from refusal codes | Whether the next act helps: watched sessions | P1-021 |
| INV-31 | Component | Style check against the tokens | **Untestable as written**: "every size" includes graph coordinates that Graphviz computes. The list is colour, type, corner, spacing, shadow and motion (ruling 100) | P3-002 |

---

## Execution Strategy

**Philosophy:** run on every change whatever finishes in about 15 minutes with parallel jobs; move to nightly, weekly or before a stage only what needs a whole machine, two machines, hours or a person. A failing suite fails the build. No test sleeps for a fixed time; it polls for a state with a bound. The test of a refused request also shows that nothing was written but the record of the refusal.

**Every lane starts from the installed packages** (ruling 57, pyforge-pipeline-workbench:AD-56). It builds the product's packages, installs
them into a clean environment and runs from there. A lane fails when a module of the product was loaded from the source
folder. `QG-007` reads this from the record of each lane. Nobody has measured what this adds to the time budgets below.

### Every change: pytest and playwright-python (~15 min wall)

| Lane | Needs | Time budget | Hosted CI |
| --- | --- | ---: | --- |
| Unit, contracts, import rules, scans | Nothing | 3 min | Yes |
| Database: PostgreSQL 17 | A service | 6 min | Yes |
| Browser: Chromium with the scripted executor, states, scan, keyboard | A service and a browser | 8 min | Yes |
| Containers in trial mode: job shape, door, runner, the limits but the disk (its quotas come from the root step) with samples that obey the stop, the hostile cases that destroy nothing, read nothing of the host and reach no other host. No sample that passes a limit and ignores the stop, floods, forks, kills, uses a folder of the host or takes a prerequisite away runs here (rulings 77 and 78; for all but the flood and the fork, the lead session's instruction of 2026-12-25, no ruling) | Rootless Podman with delegated control groups | 10 min | Yes, to be checked |

A test here runs under 1.5 minutes. Unit, database and browser tests run in parallel with `pytest-xdist`, and browser shards with `pytest-split`. Within a lane P0 runs first, then P1, then the rest; a P0 failure fails the lane. Feature flags are exercised on and off, by a fixture of the product's own (ruling 54).

The two trials run by hand (ruling 59), the reference run of the nightly lane included. Their rows repeat on each change
once the estate has a runner of its own. When that comes is open: ruling 59 waits for a private repository of the
product's folder, and ruling 60 gives the product none. Nobody has measured how long they take.

### Nightly: installed machine (~3 hours)

Account matrix, hostile suite with controls, kill matrix, reference run, replay set (OKR-4), upgrade from the last release and back, repair after restart, disk and quota cases. Tests here may run longer than 1.5 minutes, which departs from the usual test limit because they wait for real limits and real kills.

### Weekly: two machines (~6 hours)

The load test (OKR-7, OKR-8), at the estate's own load until Repeat and at the reference load from Prove (ruling 35);
the full suite on a blocking and logging network; the matrix of Kedro, Python and client versions; a 24-hour soak that
watches disk growth.

### Before a stage: special hosts and people (~2 working days)

Every installed-machine and two-machine lane, started by hand on the released commit; restore on a clean machine, timed, offline install and OKR-1, trials, keyboard walks, screen-reader walks (from Watch, ruling 109), acceptance of
visual differences, review records.

**Where CI lives:** the product's lanes are defined in its folder, which stands in this repository until it moves (ruling
57, pyforge-pipeline-workbench:AD-56). This repository's merge bar is a local `detectors-ci` run and does not cover them. The lanes
that a hosted runner can do start in a CI job of the product's own, which runs only when the product's folder changes
(ruling 74). The file of that job stands outside the folder, because a host may read its workflow files only at the top
of a repository (general knowledge). The lanes on an installed machine have nothing
that starts them yet, because the estate has no runner of its own (ruling 59).

---

## QA Effort Estimate

**Test development only**, harness and environments included.

| Priority | Count | Effort Range | Notes |
| --- | ---: | --- | --- |
| P0 | ~286 | ~12-19 weeks | Hostile harness, controls, account matrix, typed fixtures |
| P1 | ~304 | ~9-15 weeks | Load driver, replay server, stub provider, state tests |
| P2 | ~29 | ~1-2 weeks | |
| P3 | ~33 | ~3-6 days | Image baselines |
| **Total** | ~652 | **~23-37 weeks** | **1 QA engineer, full-time**; ~13-21 weeks for two |

**Assumptions:**

- `[ASSUMPTION: a person writes and keeps the tests; a team that drives the work by agents will differ, and nothing here measures that]`
- Includes writing, debugging and CI wiring; excludes upkeep (about a tenth more) and the manual walks of each stage.
- The ranges of 2026-12-24 were scaled by the new case counts on 2026-12-25; nobody estimated them again.
- Assumes the six seams exist.

---

## Implementation Planning Handoff

| Work Item | Owner | Target Milestone (Optional) | Dependencies/Notes |
| --- | --- | --- | --- |
| Six testability seams (pyforge-pipeline-workbench:AD-72, ruling 81) | The Story that first needs each | With that Story; the load seeder at the end of Run (ruling 76) | Blocks the tests that need each |
| Thin path and hostile harness together | `E01` owner + QA | Before Run | Trials |
| `E16`, with the sign-in and registration it needs, beside the thin path | `E16` and `E22` owners + QA | Before Run | Ruling 30; its tests need no container |
| Declared access matrix | `E22` owner | Before trials | pyforge-pipeline-workbench:AD-59 |
| Coverage manifest and markers | QA | Run | `QG-003` |
| Replay server from the reference project's recorded answers | QA | Run | OKR-10, reference run |
| Virtual machine of the trials, which run there by hand | Steward | Story 174.32, before 174.2, the first to use it | Rulings 48 and 59; R-044 |
| A runner of the estate's own on that machine | Steward | Open: the operator says what it waits for | Rulings 48, 59 and 60 |
| Second machine, a virtual machine on the workstation, run by hand (ruling 79) | Operator | End of Run | R-044 |
| axe-core added to the catalog, its licence checked (ruling 102) | Steward | Run | `QG-006` |
| Windows in a virtual machine and a borrowed Mac for screen-reader walks, or a waiver for the Mac (ruling 80); Run's walks are waived (ruling 109) | Operator | Watch | `QG-006` |
| Independent run counter in the reference project | Atlas (rulings 105 and 106) | End of Run | OKR-11 |
| Product lock with Python 3.11 to 3.13 and pandas 2 and 3 (ruling 74) | Steward | Run | R-042 |

---

## Tooling & Access

The estate holds `pytest`, `pytest-django`, `pytest-xdist`, `pytest-split`, `pytest-cov`, `pytest-mock`, `factory_boy`, `playwright-python` with Chromium, `ruff`, `pyright`, `mypy`, `import-linter`, `bandit`, `osv-scanner`, `pip-audit`, PostgreSQL 17, Pillow and `httpx`.

| Tool or Service | Purpose | Access Required | Status |
| --- | --- | --- | --- |
| Podman (host package) | Every container lane | Test hosts | Ready on the workstation; not in the catalog |
| axe-core, vendored | Automated accessibility | Chosen (ruling 102); licence check and a catalog entry | Pending |
| NVDA on Windows, VoiceOver on a Mac | Screen-reader walks | A Windows virtual machine, a borrowed Mac and a person (ruling 80), from Watch on (ruling 109) | Pending |
| Firefox and WebKit builds; Edge; Safari | Supported browsers | Catalog recipe or manual | Pending |
| `pytest-timeout` | Bound hanging tests | Catalog | Pending |
| `hypothesis` | Generated frames, door messages, histories | Catalog | Pending |
| A clock library (`time-machine`) | Unit tests of time rules; the product's clock seam does the rest | Catalog | Pending |
| `gitleaks` or `detect-secrets` | Secret scan | Catalog | Pending |
| `toxiproxy`, or failpoints alone | Network faults between processes | Catalog | Pending |
| Virtual machines (`libvirt`, `qemu`) | Disposable hosts | Host packages | Present on the workstation; not in the catalog |
| SELinux host | The containment trial by itself, before such a host is called tested | A machine | Wanted by no stage |
| Stub OpenID Connect provider; local git server | Sign-in and fetch | Built as test fixtures | Pending |
| Load driver | The estate's own load, and the reference load | Written with `httpx`; no `k6` or `locust` | Pending |

**Access requests needed:**

- [ ] A second virtual machine for the end of Run, which the operator runs by hand (ruling 79). Ruling 48 settles the virtual machine of the trials. What the estate's own runner waits for is open (rulings 59 and 60)
- [ ] From release Watch on: Windows in a virtual machine and a borrowed Mac for the screen-reader walks, or the Mac's waiver (rulings 80 and 109)
- [ ] The estate's identity provider for one manual pass with offline access

---

## Interworking & Regression

| Service/Component | Impact | Regression Scope | Validation Steps |
| --- | --- | --- | --- |
| **Reference project (`pyforge-atlas`)** | Gains the client package and hook | Its own test suite | Run it with the hook installed and no address set; nothing sends |
| **Its weekly job and agent tools** | Report to the product | Their exit codes and duration | With the service up, slow and off |
| **Its Dagster translation** | Each run reads `lost` until the project's jobs gain a step that reports the end (ruling 39) | None, because nothing found starts it | One sample job with that step and one without (P1-030) |
| **Estate platform host** | Ideas copied, no code (pyforge-pipeline-workbench:AD-1) | None | Import rule: no `pyforge` package |
| **This repository, which is public** | Holds the product's folder until it moves, so the code is public from its first commit (ruling 57) | Name and secret search before a commit is public; the search for the concept's names is the script of rulings 73 and 75 (pyforge-pipeline-workbench:AD-56) | P0-028 |
| **Identity provider, git hosts, package indexes** | Outside systems | Stubs in lanes | One manual pass before Repeat |

**Regression test strategy:**

- Each stage keeps every earlier stage's P0 and P1 tests green (`QG-001`).
- Each defect adds a test shown red without its fix.
- The findings of the two independent reviews, of [the PRD](../reviews/review-prd-2026-12-23.md) and of [the architecture](../reviews/review-architecture-2026-12-24.md), that changed behaviour are held by these scenarios:

| Review finding | Held by | Review finding | Held by |
| --- | --- | --- | --- |
| PRD 1 claims beyond the record | P0-004 | Architecture A-1 one service account | P0-011 |
| PRD 3 inputs into isolated runs | P1-001, P0-008 | A-2 caches without the project | P0-023 |
| PRD 4 intermediate loaded stale | P0-022 | A-3 reference inputs refused | P1-001 |
| PRD 5 database login in the run | P0-005, P0-014 | A-4 logger or early exit | P0-020, P0-021 |
| PRD 9 fetch credential and addresses | P0-015, P0-016 | A-5 quotas beyond the container | P1-010 |
| PRD 10 group change not seen | P1-012 | A-6 lost increment | P0-010 |
| PRD 11 replay becomes latest | P0-022 | A-7 `web` can redirect secrets | Accepted (ruling 41), but for a new address: P0-030 |
| PRD 13 partial generator version | P0-021 | A-8 form values by denylist | P0-018 |
| PRD 14 replay reads latest | P0-002 | A-9 secrets to check and view | P0-008 |
| PRD 15 digest and round trip | P0-006 | A-10 any branch runs | P0-016 |
| PRD 16 unsigned bundle | P0-009 | A-11 anyone registers | P0-017 |
| PRD 17 flag off skips a check | P0-027 | A-12 viewer cookies and egress | P0-019 |
| PRD 18 grant allows overwrite | P0-026 | A-13 files leaving a job | P0-015 |
| PRD 19 egress and Kedro-Viz | P0-013, P0-019 | A-14 who fires a timer | P1-011, P1-012 |
| PRD 20 parameters pick code | P0-018 | A-15 source builds | P0-015 |
| PRD 21 client package and lock | P1-014 | A-16 image copied per mapping | QA trial row, P2-005 |
| PRD 23 reference load does not fit | P1-004 | A-17 Dagster never reports done | P1-008 |
| PRD 24 lines without checks | `QG-003` | A-18 trials cannot falsify | Trial tables above |
| PRD 27 outages, disk, limits, zones | P1-009, P1-025 to P1-028 | A-19 short jobs starve | P1-010 |
| PRD 28 graph and announcements | P0-003 | A-20 no concurrency limits | P1-005, P1-007 |
| PRD 29 look, concept (a team's own server waits for `E11`) | P3-002, P0-028 | A-21 nothing computes a comparison | P0-002 |
| PRD 31 missing run states | P1-003 | A-22 disk, health, backups | P1-009, P0-007 |
| PRD 33 nobody can set tags | P1-026 | A-23 verify cannot be built | P0-009 |
| PRD 34 limits and administrator grant | P0-017, P1-010 | A-24 token imports data | P0-017 |
| PRD 30, 40 concept in public text | P0-028 and review | A-25 private names exported | P0-028 |
| | | A-26, A-27 ports and socket modes | P0-013, P2-005 |
| | | A-28 run started twice | P1-003 |
| | | A-29 grant and hosts at claim | P0-017, P0-013 |
| | | A-30 values JSONB rejects | P0-006 |
| | | A-31 SSH host keys | P0-015 |
| | | A-32 client mount | P1-014 |
| | | A-34 recovery second factor | P1-025 |

Not held by a test: findings about wording, structure, planning or later releases (PRD 2, 6, 7, 8, 12, 22, 25, 26, 32, 35 to 39; A-33, A-35 to A-37).

---

## Appendix A: Code Examples & Tagging

No code examples (see QA Infrastructure Setup, item 4). Tagging, as pytest markers:

| Marker | Means |
| --- | --- |
| `p0` to `p3` | Priority of the scenario |
| `covers("E01-L07")`, `covers("INV-4")` | The line or rule the test proves; read by the coverage manifest of `QG-003` |
| `story("174.1")` | The Story that added the test. `pixi run test 174.1` runs the tests that name it |
| `stage("run")` | First stage that must pass it |
| `lane("unit", "database", "containers", "browser", "machine", "two-machines", "selinux")` | Where it can run |
| `destructive` | Only on a host marked disposable |

---

## Appendix B: Knowledge Base References

- **Risk Governance**: `risk-governance.md` - scoring and gate rules
- **Probability and Impact**: `probability-impact.md`
- **Test Priorities Matrix**: `test-priorities-matrix.md` - P0 to P3 criteria
- **Test Levels Framework**: `test-levels-framework.md` - level selection
- **Test Quality**: `test-quality.md` - definition of done
- **NFR Criteria**: `nfr-criteria.md`
- **ADR Quality Readiness**: `adr-quality-readiness-checklist.md`

---

**Generated by:** BMad TEA Agent
**Workflow:** `bmad-tea-test-design`
