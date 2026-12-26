# Seven-lens fresh-context review of the pyforge-pipeline-workbench planning set, 2026-12-24

The reviewers were the seven reviewer agents of the Elephant-Goldfish Model plugin (zoom-out, comprehension,
design, structural, style, implementation-readiness, codebase-details), version 0.1.0, each in a fresh context,
run on 2026-12-24 against the planning set as it stood that day. This was NOT the plugin's staged review protocol: all
seven ran at once, with briefs written by the lead session, without the plugin's document standards, and over a set
of documents rather than one target. The briefs held leading questions and pointed the reviewers at two earlier
reviews, and the lead session chose the reviewers' model. It is therefore recorded as an ad hoc pass. The staged review of the PRD and
of the spine ran later the same day and has its own record, `review-egm-staged-2026-12-24.md`. These findings have been answered in the set since the check: EC-1, EC-2,
EC-8, EC-10, EC-12, EK-3, ES-8, ES-9, ES-10 and EW-13. The blocks below describe the set as the reviewers read it,
and each status is the one found at the check. No other finding had been answered when the staged review began;
PRD version 1.7.0 answers more, and this page does not say which.

Each finding was then checked against the files by reading them. Nothing was run. Line numbers are those the
check saw on 2026-12-24; several have moved since, by the changes named above. The discrepancy and the
recommendation in each block are the reviewer's, restated. The status and its evidence are from the check.

## Short names for paths

| Short name | Repository-relative path |
|---|---|
| Dream | `docs/dreams/pyforge-pipeline-workbench.md` |
| PRD | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md` |
| spine | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md` |
| ux | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/ux-system-pyforge-pipeline-workbench.md` |
| EXPERIENCE | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md` |
| stress test | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prfaq-pyforge-pipeline-workbench-2026-12-23/prfaq-pyforge-pipeline-workbench.md` |
| handoff | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md` |
| qa | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md` |
| architecture review | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/reviews/review-architecture-2026-12-24.md` |
| t12 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/research/t12-estate-prior-art.md` |
| ticket | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md` |
| capabilities | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md` |
| tickets.toml | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/tickets.toml` |
| epic 174 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md` |
| epic 175 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in/epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in.md` |
| epic 176 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page.md` |
| epic 177 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-record-a-run-started-elsewhere/epic-pyforge-pipeline-workbench-record-a-run-started-elsewhere.md` |
| epic 178 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-the-files-a-run-reads-and-writes/epic-pyforge-pipeline-workbench-keep-the-files-a-run-reads-and-writes.md` |

## Summary

| Lens | Verdict as the reviewer gave it | Blocker | Major | Nit | confirmed | partly | not confirmed | already fixed | unverified |
|---|---|---|---|---|---|---|---|---|---|
| Zoom-out (EZ) | "TOO BIG: 15 unestimated epics before any outsider, for one maintainer and one estate project." | 1 | 7 | 2 | 4 | 6 | 0 | 0 | 0 |
| Comprehension (EC) | "clear with fixes" | 0 | 5 | 7 | 5 | 7 | 0 | 0 | 0 |
| Design (ED) | "sound with fixes: the direction holds, but several flows cannot work as written." | 0 | 10 | 2 | 7 | 4 | 0 | 0 | 1 |
| Structural (ES) | "coherent with fixes" | 0 | 6 | 5 | 8 | 3 | 0 | 0 | 0 |
| Style (EW) | "precise with fixes" | 0 | 13 | 1 | 10 | 4 | 0 | 0 | 0 |
| Implementation readiness (ER) | "not ready: only epic 174 can be sliced first, and it cannot start yet." | 3 | 8 | 1 | 7 | 5 | 0 | 0 | 0 |
| Codebase details (EK) | "accurate with fixes" | 0 | 3 | 2 | 4 | 1 | 0 | 0 | 0 |
| **Total (76)** | | **4** | **52** | **20** | **45** | **30** | **0** | **0** | **1** |

One part of one finding (EC-1) was already answered at the check. Its row is counted as "partly".

## Reviewer status

| Lens | Status | What the reviewer said it did not read |
|---|---|---|
| Zoom-out | completed | Most of the spine, design, mockups, test design, reviews, naming study, research, the E01 and E19 epic files, ticket lines it did not match |
| Comprehension | completed | Spine past line 259 (except 469-483), EXPERIENCE outside 627-656, DESIGN.md, mockups, research, reviews, test design, naming study, stress test outside 276-297 |
| Design | completed | Design files, test design, research digests, stress test, naming study, PRD review, reference project source, library catalog |
| Structural | completed | Research digests, review bodies, naming study and stress test bodies, DESIGN.md body, HTML anchors, parts of the spine's decision text (listed as not checked) |
| Style | completed | Most other PRD sections and epics, capability sections past DJKDRO-CAP-15, the spine (searched only), design and test design |
| Implementation readiness | completed | DJKDRO-CAP-20 to 38, most spine decisions, architecture test design beyond the blockers, UX files, research (one search), stress test, reviews |
| Codebase details | completed | Listed as not checked: the size and file counts of the reference project, the 7/19/5 input split, whether `seed_gaps` runs unchanged, Kedro and Podman behaviour, web facts, and UX, stress test and test-design documents beyond the lines cited |

## What a newcomer understood

The comprehension reviewer's paraphrase of the product:

> The product is a self-hosted, open-source service that runs Kedro pipelines from a web form in isolated
> containers, shows them live, keeps outputs and a receipt, and records runs started elsewhere. It serves teams
> already using Kedro (data scientists, platform engineers, reviewers, later agents), first the operator's own
> project. The first release is four one-machine stages: run and record; watch, forms, secrets, timer and backups;
> dataset versions, access and replay; evidence bundle and offline install.

## Findings: zoom-out (EZ)

### EZ-1
- Severity: Blocker
- Scope: spine:1348-1354; epic 174:68; PRD:665; ticket:787
- Discrepancy: The first code (root step, supervisor, door with relay, runner, sign-in command, tried on three hosts) is a large slice. It waits on the product name and stands ahead of the PRD's "E22 first" while the order is still an open question.
- Recommendation: First a throwaway rootless Podman run of `seed_gaps`, timed and with outputs compared. The estimate of days is the reviewer's own inference.
- Status: confirmed. spine:1348-1354 lists those parts and hosts and ticket:787 still asks. spine:1348 gives its reason; whether the slice is too large is a judgement.
- Kind: design

### EZ-2
- Severity: Major
- Scope: PRD:223-228, 1614, 1625; stress test:206-208, 332-333
- Discrepancy: Evidence of demand, which could make much of the work worthless, comes only at the end of Repeat, after 13 of the 15 first-release epics, and so does the stop rule on use.
- Recommendation: Post on the open Kedro-Viz request now; add a stop gate after Run.
- Status: partly. PRD:225-227 put 13 epics up to the end of Repeat and PRD:1625 dates outside evidence there. The stop rules at PRD:1614 are four: the one on use waits for the end of Repeat and the one on outside teams for later still, but the one on isolation acts at the trials.
- Kind: scope

### EZ-3
- Severity: Major
- Scope: epic 174:19; epic 177:10; tickets.toml:1261, 1279; PRD:231, 816
- Discrepancy: Nothing else is built before the trials, yet the hook (E16) needs E22, which waits on them, although the PRD promises use on the first day. The E16 epic file shows no dependency.
- Recommendation: A minimal token and the hook first.
- Status: partly. epic 177:10 reads `after: []`, but tickets.toml:1279 puts epic 177 after 175, which is after 174 (tickets.toml:1261). See ES-6.
- Kind: consistency

### EZ-4
- Severity: Major
- Scope: PRD:132, 737, 753, 803, 1023, 1156; Dream:36, 112-173
- Discrepancy: No ruling asks for local accounts with a second factor, recovery codes, the parts page, the administrator's OKR page, the 100-project load or the API freeze.
- Recommendation: Cut them; keep a bootstrap administrator and OIDC.
- Status: partly. No ruling at Dream:112-173 names them, but the identity provider arrives only at Repeat (spine:712), so Run and Watch have no other sign-in.
- Kind: scope

### EZ-5
- Severity: Major
- Scope: PRD:212, 384-387; ticket:762; Dream:179
- Discrepancy: Level AA, screen-reader walks on Windows and Mac before Run is done, and six layout and theme comparisons go well past the Dream's keyboard requirement.
- Recommendation: Keyboard walk and scan now; the rest before an outside offer.
- Status: confirmed. INV-19 (PRD:384) and ticket:762 require the walks and PRD:212 two themes at three widths; Dream:179 asks for keyboard reach. What to defer is a judgement.
- Kind: scope

### EZ-6
- Severity: Major
- Scope: PRD:110, 176, 236
- Discrepancy: Some ruled parts have no user today: no dataset needs rows, one maintainer makes roles thin, and no independent reviewer exists.
- Recommendation: Keep them but minimal: no viewer role, no MLflow id, no retention warnings.
- Status: confirmed. The PRD states each of the three facts itself; whether to thin the parts is a judgement.
- Kind: scope

### EZ-7
- Severity: Major
- Scope: spine:323-328; PRD:105; Dream:96-99; stress test:75-80; `src/shared/packages/django-pyforge/src/django_pyforge/tasks.py:101`
- Discrepancy: Sign-in and supervised runs are rebuilt although the estate has them, and nothing says why the existing Dagster translation is not run behind sign-in. The press release answers outsiders only.
- Recommendation: Price it; try Dagster for a day.
- Status: partly. spine:326 gives the reason for rebuilding (an install must not need the estate's platform); no line read prices the Dagster route for the estate.
- Kind: design

### EZ-8
- Severity: Major
- Scope: PRD:1237, 1656-1665; spine:946-1106; ticket:781-784
- Discrepancy: Later epics are said to be kept thin, yet the spine designs them, with 71 decisions and 42 OKR values and no user, and drift already shows.
- Recommendation: Freeze the detail at Run and Watch.
- Status: partly. spine:948-949 says a later-release entry holds only the contract, and of the drift rows cited, ticket:781-783 concern first-release epics and only ticket:784 a parked one.
- Kind: design

### EZ-9
- Severity: Nit
- Scope: stress test:25-30, 54-55, 382-384; PRD:261
- Discrepancy: The press release and one assumption put agents and approval in the first release; the PRD does not, and the header note does not say so.
- Recommendation: Say so in the header note.
- Status: confirmed. stress test:54-55 and 382 include them, PRD:261 places them in Ask, and the note at stress test:25-30 lists other points.
- Kind: stale

### EZ-10
- Severity: Nit
- Scope: PRD:29, 93, 1624; stress test:336-337
- Discrepancy: The stress test asked for "receipt" rather than "proved", and holders of the keys or the database can rewrite the record.
- Recommendation: Reword the pitch; keep the ruled stage name.
- Status: partly. PRD:93 already defines "proved" as a receipt and limits it; the title at PRD:29 still says "prove".
- Kind: wording

## Findings: comprehension (EC)

### EC-1
- Severity: Major
- Scope: Dream:15-17; stress test:290-291
- Discrepancy: A wording point.
- Recommendation: Reword.
- Status: partly at the check; answered since.
- Kind: wording

### EC-2
- Severity: Major
- Scope: Dream:5-9, 46, 76, 101, 307
- Discrepancy: "steward", "station", "lead session", "estate", "foundry" and "Spec unit" are used undefined in the first document a newcomer reads.
- Recommendation: Add a short glossary.
- Status: confirmed. The Dream defines none of them; the PRD defines several at PRD:69-73.
- Kind: wording

### EC-3
- Severity: Major
- Scope: spine:93-96, 478-481; PRD:444, 730, 939, 1656-1665
- Discrepancy: The PRD's table of differences omits that carried versions are fixed after approval and outside its digest, that the form-value rule is stricter, and that there are six accounts, not one.
- Recommendation: Add rows.
- Status: confirmed. None of the three is in PRD:1656-1665; the ticket holds all three as open questions (ticket:758, 781, 782). Same defect as ES-1.
- Kind: consistency

### EC-4
- Severity: Major
- Scope: ux:171-199; PRD:493, 753, 1156-1157
- Discrepancy: Conflicts with the PRD are listed as current though some are resolved: queued to failed, the parts page, a lost second factor.
- Recommendation: Mark the resolved rows.
- Status: confirmed. ux:180, 181 and 198 still raise them; PRD:493, 1156-1157 and 753 answer them. Same defect as ES-5.
- Kind: stale

### EC-5
- Severity: Major
- Scope: PRD:220, 225, 448, 793, 850; spine:93; EXPERIENCE:643
- Discrepancy: "kept files", "containment trial", "reference run", "pending", "held", "claim", "carried" and "pointed at" are used without a definition at first use.
- Recommendation: Define each at first use.
- Status: partly. True of "pending", "held", "claim" and "pointed at"; "kept file" is defined later (PRD:850), the two trials by a link (PRD:225) and "carried" later in the spine (spine:548).
- Kind: wording

### EC-6
- Severity: Nit
- Scope: spine:114-116, 158, 199, 634
- Discrepancy: "door" stands for the agent's way in, a job's socket and a laptop client's connection.
- Recommendation: Rename.
- Status: partly. The agent door (spine:199) and the job socket (spine:158) are both so named; no cited line shows a laptop sense, and spine:634 says a laptop has no door.
- Kind: wording

### EC-7
- Severity: Nit
- Scope: spine:234-236, 259; PRD:879
- Discrepancy: A run's end state is set before its versions are sealed or dropped, yet a succeeded run is said to hold them, so "succeeded" may be visible without them.
- Recommendation: State the order.
- Status: partly. The order is drawn (spine:234-236) and the record stays open until versions close (spine:259); whether "succeeded" can be read before that is not said. See ED-3.
- Kind: design

### EC-8
- Severity: Nit
- Scope: Dream:172, 182-183; PRD:478
- Discrepancy: "Sofia" is not introduced, and "a state someone moved it to" does not say whether that is a person or the service.
- Recommendation: Name roles.
- Status: partly. PRD:478 says only the service moves a run; "Sofia" is undefined, inside a quoted operator ruling.
- Kind: wording

### EC-9
- Severity: Nit
- Scope: PRD:140, 219-221
- Discrepancy: The first release is itself four "releases", so "each release" is ambiguous.
- Recommendation: Call them stages.
- Status: confirmed. PRD:221 names four releases inside the first, and PRD:140 says "each release".
- Kind: wording

### EC-10
- Severity: Nit
- Scope: Dream:299-312; PRD:225
- Discrepancy: The Dream counts five epics for Run where the PRD lists four, and its counts of research tracks and digests differ between two entries.
- Recommendation: Reconcile.
- Status: partly. The fifth epic is the trials epic, which epic 174:67 records as outside the PRD's map, and the two counts stand in log entries of different dates.
- Kind: consistency

### EC-11
- Severity: Nit
- Scope: spine:173, 1375; PRD:105, 140
- Discrepancy: Three phrases read two ways: "needs the machine's administrator", "nothing found starts it" and "same source answers".
- Recommendation: Rewrite.
- Status: partly. The first two are ambiguous as written; the third is explained by spine:1375 as recorded answers.
- Kind: wording

### EC-12
- Severity: Nit
- Scope: Dream:76-92
- Discrepancy: "Measured" rests on a catalog listing, which does not show that the parts are installed and working.
- Recommendation: Say "lists".
- Status: confirmed. Dream:76-77 marks it measured, and the column is headed "What the catalog lists".
- Kind: wording

## Findings: design (ED)

### ED-1
- Severity: Major
- Scope: spine:545-552; PRD:879
- Discrepancy: The "In the commit" class fits any dataset the pipeline reads, so an intermediate dataset with a committed path has its output discarded.
- Recommendation: Require "reads and does not write".
- Status: confirmed. spine:550 asks only that the pipeline reads it, records nothing afterwards and stands above "Kept file"; this also conflicts with PRD:879.
- Kind: design

### ED-2
- Severity: Major
- Scope: spine:403-404, 867-868, 910
- Discrepancy: The supervisor must measure job workspaces, which belong to another account and which no service process reads, so disk limits have no mechanism (the last step is inferred).
- Recommendation: A helper in the runs account, or kernel quotas.
- Status: partly. spine:403 and 910 stand as described and no mechanism is named. spine:867-868 concerns accounts and secret folders, not workspaces, and the supervisor holds the run account's Podman socket (spine:169); whether that suffices is unverified.
- Kind: design

### ED-3
- Severity: Major
- Scope: spine:168-170, 235, 655-666
- Discrepancy: The gateway has no right to read runs, yet it seals or drops versions at run end and needs run results for "latest". No part may write snapshots or plans, and nothing closes pending versions after gateway downtime.
- Recommendation: Complete the rights; add a gateway repair.
- Status: confirmed. The rights at spine:168-170 name neither, and the repair table (spine:263-272) has no row for versions.
- Kind: design

### ED-4
- Severity: Major
- Scope: spine:261, 267, 425-426
- Discrepancy: Every 5 seconds the repair removes a claimed container that has no acknowledged hello, however young, and an acknowledgement can race a removal into a double start.
- Recommendation: A grace period and compare-and-set.
- Status: confirmed. spine:267 states no age. The double start is the reviewer's inference; spine:498 applies compare-and-set to run states only.
- Kind: design

### ED-5
- Severity: Major
- Scope: spine:168, 433-436; architecture review:18
- Discrepancy: A taken-over `web` can import a file that becomes latest, and a run that unpickles it runs the attacker's code with the project's secrets. Owner-set variables are also outside the seal. The reviewer reads finding A-7 as not fixed.
- Recommendation: Correct the row; seal the variables.
- Status: partly. spine:168 lists imports and still says no other code runs with a secret, and the seal (spine:433-434) leaves out variables; A-7's other remedy, sealing address and hosts, was applied. That a run unpickles such a file is inferred.
- Kind: design

### ED-6
- Severity: Major
- Scope: spine:416-418, 1339; PRD:786
- Discrepancy: Only listed names get an address, so a lookup of an unlisted name fails inside the container. The door records nothing and the run page cannot name the host.
- Recommendation: A stub resolver that reports every name.
- Status: confirmed. spine:416 gives addresses to listed names only and no line reports other lookups; the failure inside the container is inferred.
- Kind: design

### ED-7
- Severity: Major
- Scope: spine:800-803, 286; architecture review:23
- Discrepancy: The content policy does not stop a viewer page from navigating itself to any host, and sandboxing may break Kedro-Viz. The reviewer reads finding A-12 as not fully fixed.
- Recommendation: Disclose it, and test both in the containment trial.
- Status: unverified (browser behaviour). The policy at spine:801-803 names no limit on navigation; the remedies A-12 listed are in the text, and the sandbox question for Kedro-Viz is already deferred to a spike (spine:1478).
- Kind: design

### ED-8
- Severity: Major
- Scope: spine:400-401, 565-566, 879-889
- Discrepancy: One short lane serves the whole machine, no time limit is stated for fetch or check jobs and quotas are per run, so one hanging check stalls every project.
- Recommendation: Limits for each job kind; fairness between projects.
- Status: partly. No value is given for those jobs, but the time-limit mechanism at spine:401 is Podman's and covers jobs generally, and an administrator can widen the lane.
- Kind: design

### ED-9
- Severity: Major
- Scope: spine:477-478, 523, 547-548, 1392
- Discrepancy: A store dataset that adds to its own past falls in "Store rows", is neither carried nor pinned, and so is refused when loaded before it is written, although the store trial expects carrying to work.
- Recommendation: Let the owner's mark cover store rows.
- Status: confirmed. First fit puts "Store rows" above "Carried" (spine:547-548), pinning leaves out datasets the pipeline writes (spine:477) and spine:523 refuses a load with no named version.
- Kind: design

### ED-10
- Severity: Major
- Scope: spine:173, 821-822, 868
- Discrepancy: Backup is said to need no root, yet `install` cannot read the secret folders of other accounts, and reaching it needs the machine's administrator.
- Recommendation: Say who copies the keys and files.
- Status: confirmed. spine:868 limits each secret folder to its own account and PRD:1013 has the backup include the keys.
- Kind: design

### ED-11
- Severity: Nit
- Scope: spine:433-436, 482-483
- Discrepancy: The seal refuses a run whose listed hosts changed, while the claim step drops removed hosts and runs.
- Recommendation: Choose one.
- Status: confirmed. Both rules stand, and they collide for a project that has sealed secrets.
- Kind: design

### ED-12
- Severity: Nit
- Scope: spine:437, 578, 294; ticket:797
- Discrepancy: Replacing each secret's value line by line misses multi-line values and mapping-shaped credentials.
- Recommendation: Mask every leaf and every line.
- Status: partly. No rule covers mapping entries; spine:294 already lists a secret split over two lines as not caught, and ticket:797 holds a related open question.
- Kind: design

### Unnumbered remarks of the design reviewer (not counted)

- The decision it thinks most likely wrong is pyforge-pipeline-workbench:AD-21; classify all 147 catalog entries before E19 to show it early. Unverified (judgement). spine:1374 does limit the reference run to `seed_gaps`.
- Rootless CPU and memory limits for a login-less `runs` account (pyforge-pipeline-workbench:AD-9) and one image copy under `nomap` (pyforge-pipeline-workbench:AD-8) are untried. Unverified (needs a run). spine:1515-1517 lists the image question among its assumptions and not the limits.

## Findings: structural (ES)

### ES-1
- Severity: Major
- Scope: spine:89-96; PRD:323, 730, 939, 1156, 1656-1665; ticket:558
- Discrepancy: The spine overrides INV-2, E22 line 1, E03 line 6 and E17. The ticket says an invariant changes only in the PRD, and the PRD's table of differences lists none of the four.
- Recommendation: Amend the PRD, or list them there.
- Status: confirmed. spine:93-96 overrides all four; ticket:758 and 781-783 record them as open questions. Same defect as EC-3.
- Kind: consistency

### ES-2
- Severity: Major
- Scope: handoff:49, 86, 90, 203, 211
- Discrepancy: The bundle-tamper criterion (P0-009) sits under Run and E22 although the bundle belongs to E08 in Prove. Line 49 says E08 carries no risk while two risk rows name it.
- Recommendation: Split P0-009 by stage and list E08.
- Status: partly. The placement stands (handoff:90). "No risk of their own" (handoff:49) can mean no unshared risk, since R-013 and R-021 are shared.
- Kind: consistency

### ES-3
- Severity: Major
- Scope: handoff:59, 60, 62; qa:376-379
- Discrepancy: E16, E19 and E04 omit QG-004 to QG-007, which the QA document marks for all stages.
- Recommendation: Add them.
- Status: confirmed. The three rows name only the gates to QG-003 plus one stage gate.
- Kind: consistency

### ES-4
- Severity: Major
- Scope: EXPERIENCE:83-104; PRD:675-680; epic 175:69
- Discrepancy: The map of places uses the epics from before the split (set-up under E06, registration under E01, datasets under E04), and the E22 epic sends builders there.
- Recommendation: Renumber.
- Status: confirmed. EXPERIENCE:83, 86 and 95 against PRD:677-680, and epic 175:69 points at that section.
- Kind: stale

### ES-5
- Severity: Major
- Scope: ux:171-199; EXPERIENCE:721; PRD:200, 493, 753
- Discrepancy: Settled conflicts and questions still read as open, and the design says the PRD has no interface requirement.
- Recommendation: Re-read the design against PRD 1.5.0.
- Status: confirmed. ux:180, 192 and 198 and EXPERIENCE:721 against PRD:493, 753, 200 and ruling 18. Same defect as EC-4.
- Kind: stale

### ES-6
- Severity: Major
- Scope: PRD:665, 722; spine:1348-1354
- Discrepancy: The PRD's epic map says to take up E22 first and that it needs nothing; the spine and the epic tickets put the thin path and the trials before anything else.
- Recommendation: State the trials in the epic map.
- Status: partly. The scope section already puts the trials before Run (PRD:225, 235); the epic map does not.
- Kind: consistency

### ES-7
- Severity: Nit
- Scope: PRD:1618, 1620; spine:1494; ux:191; ticket:761
- Discrepancy: The viewer host name is the architect's to decide in one document and the operator's in another, two documents differ on when the look is decided, and open questions live in five places.
- Recommendation: One register, with the others linking to it.
- Status: confirmed. PRD:1620 against spine:1494 and PRD:1618 against ux:191; ticket:761 already notes the first.
- Kind: consistency

### ES-8
- Severity: Nit
- Scope: Dream:158-160, 187, 207, 270-272; PRD:1654
- Discrepancy: The Dream still speaks of a Parquet backend and "DuckDB or Parquet" after ruling 20, and questions 7 and 8 read as open though the PRD says they are settled.
- Recommendation: Mark them.
- Status: confirmed. The lines stand beside ruling 20 and PRD:1654.
- Kind: stale

### ES-9
- Severity: Nit
- Scope: PRD:1560; spine:1100-1106
- Discrepancy: Installable packages cite pyforge-pipeline-workbench:AD-7; the decision for them is pyforge-pipeline-workbench:AD-71.
- Recommendation: Change the citation.
- Status: confirmed. spine:1100 is the decision about packages. Answered since the check.
- Kind: wording

### ES-10
- Severity: Nit
- Scope: PRD:1656; spine:97-99
- Discrepancy: "until their authors have read this version" is stale for the spine, and the spine's table still lists a difference already corrected.
- Recommendation: Drop both.
- Status: confirmed. spine:98-99 say the PRD agrees, and spine:97 itself says the text was corrected. Answered since the check.
- Kind: stale

### ES-11
- Severity: Nit
- Scope: qa:32; PRD:63-64
- Discrepancy: The test design cites spine decisions as bare `AD-n`, which the PRD reserves for steward.
- Recommendation: Add the prefix.
- Status: partly. Only the legend at qa:32 uses the bare form; the body uses the prefixed one (for example qa:117).
- Kind: wording

The reviewer also reported as consistent, and these were not re-checked: the counts of rulings, invariants, OKRs, epics, decisions and capability lines; run states, roles and the four stage lists; a capability line for each of E01 to E32; about 90 sampled id references with 4 failures; no broken relative link.

## Findings: style (EW)

### EW-1
- Severity: Major
- Scope: ticket:400; PRD:839
- Discrepancy: DJKDRO-CAP-8 marks each fact as reported, but a commit that the service verifies is marked observed.
- Recommendation: "marked reported, except a commit the service verifies."
- Status: confirmed. PRD:839 and spine:610 mark a found commit as observed.
- Kind: wording

### EW-2
- Severity: Major
- Scope: ticket:398; PRD:314-316, 329-331
- Discrepancy: DJKDRO-CAP-6 drops INV-4's "or of another project", and "each run" takes in orchestrator runs, which the PRD excludes.
- Recommendation: No rewrite given.
- Status: confirmed. PRD:330 holds the missing words and PRD:314 the exclusion.
- Kind: wording

### EW-3
- Severity: Major
- Scope: PRD:873; spine:687
- Discrepancy: "a waiting or live run" leaves "live" undefined, and `waiting` means awaiting approval, so the versions of queued runs look prunable.
- Recommendation: Name the states.
- Status: confirmed. "live" is not defined; the spine says "unfinished run" (spine:687), which would include queued runs.
- Kind: wording

### EW-4
- Severity: Major
- Scope: PRD:749, 865, 869, 1081; spine:660-666
- Discrepancy: "the latest on a day" names no time zone and no rule, and failed runs keep versions that "latest" elsewhere leaves out.
- Recommendation: No rewrite given.
- Status: partly. PRD:749 sets the zone shown to a reader and PRD:1081 and spine:664 define "latest"; PRD:869 does not say whether the day question follows that definition.
- Kind: consistency

### EW-5
- Severity: Major
- Scope: ticket:395; PRD:341-343; capabilities:1238
- Discrepancy: DJKDRO-CAP-3 says every act is refused, which contradicts INV-7's exception for an administrator.
- Recommendation: No rewrite given.
- Status: confirmed. PRD:343 lets an administrator see that a project exists; capabilities:1238 carries the exception and the ticket line does not.
- Kind: wording

### EW-6
- Severity: Major
- Scope: ticket:396; PRD:452; capabilities:1242
- Discrepancy: "record each act" does not say whether reads count, and two lists of recorded acts differ.
- Recommendation: Enumerate them once.
- Status: confirmed. PRD:452 lists export and prune; capabilities:1242 lists invitation, registration and flag change.
- Kind: consistency

### EW-7
- Severity: Major
- Scope: ticket:418; PRD:409-411
- Discrepancy: DJKDRO-CAP-26 names a source run, but uploaded versions have no run, and INV-27 also asks for the versions.
- Recommendation: No rewrite given.
- Status: confirmed. PRD:409-410 name runs and dataset versions.
- Kind: wording

### EW-8
- Severity: Major
- Scope: PRD:382-383, 737
- Discrepancy: INV-18's check says no account appears in the source or documentation, while the product has local accounts, so a literal check fails.
- Recommendation: No rewrite given.
- Status: confirmed. PRD:383 against PRD:737; ticket:788 records that the test design finds the check untestable.
- Kind: wording

### EW-9
- Severity: Major
- Scope: PRD:780-782, 805-806; spine:879-889
- Discrepancy: E01 line 18 refers to limits on log, rows, files and events that line 6 does not set.
- Recommendation: Give numbers.
- Status: partly. PRD:805 gives none, but the spine's quota table holds proposed values.
- Kind: wording

### EW-10
- Severity: Major
- Scope: ticket:393; capabilities:1230
- Discrepancy: The thin path is made the judge of the trials when it is the thing tried.
- Recommendation: No rewrite given.
- Status: confirmed. ticket:393 words it so; capabilities:1230 says the thin path goes through the trials.
- Kind: wording

### EW-11
- Severity: Major
- Scope: ticket:403; PRD:211, 384-387
- Discrepancy: "keyboard or screen reader, in one look" suggests one method is enough and joins two behaviours.
- Recommendation: No rewrite given.
- Status: partly. Two behaviours are joined; "or" matches the PRD's own bar (PRD:211), while INV-19's check runs both.
- Kind: wording

### EW-12
- Severity: Major
- Scope: ticket:425; PRD:1073-1074
- Discrepancy: "too large for JSONB" sets no threshold.
- Recommendation: No rewrite given.
- Status: partly. The PRD leaves the size to the store trial.
- Kind: wording

### EW-13
- Severity: Major
- Scope: Dream:23-24, 182-183; PRD:153, 326-327
- Discrepancy: The Dream promises the version of every dataset read and written although unpinned ones have none, and "never" overstates a band that passes at 5 minutes.
- Recommendation: No rewrite given.
- Status: confirmed. INV-3 (PRD:326) marks outside datasets unpinned and OKR-5 passes at 5 minutes (PRD:153).
- Kind: wording

### EW-14
- Severity: Nit
- Scope: ticket:422, 430
- Discrepancy: One line joins three behaviours with an agent as the system; the other has no trigger, and "each project" takes in registered ones.
- Recommendation: No rewrite given.
- Status: confirmed. Both lines read as described.
- Kind: wording

## Findings: implementation readiness (ER)

### ER-1
- Severity: Blocker
- Scope: epic 174:68-69; ticket:751, 758, 775, 794
- Discrepancy: The product name blocks the thin path but is dated "before E22", as are the six-accounts and own-lock questions, and the testability seams are not in the spine.
- Recommendation: Date them "before the trials", and answer them.
- Status: confirmed. ticket:751, 758 and 775 say before `E22` although the trials precede it (epic 175:10); ticket:794 still asks.
- Kind: readiness

### ER-2
- Severity: Blocker
- Scope: epic 174:19; spine:1348-1354, 1374-1375
- Discrepancy: The thin path has no boundary: the reference run also needs fetch, build, check, import, versions and record, and it is not said whether the code is kept.
- Recommendation: List the modules in and out.
- Status: partly. spine:1348 bounds it by implication (nothing the design does may be placed by hand); there is no module list and no keep-or-discard line.
- Kind: readiness

### ER-3
- Severity: Blocker
- Scope: ticket:559, 564; spine:839-845; qa:571
- Discrepancy: The code will live outside this repository, and no epic says where the developer agent works, what gates it, or how Stories close here.
- Recommendation: State it in epic 174.
- Status: partly. The folder (spine:841) and the product's own CI (qa:571) are named, and ticket:564 has the first Story name the command and exit code; where the work happens and how a Story closes here is not said.
- Kind: readiness

### ER-4
- Severity: Major
- Scope: epic 174:19; qa:168, 600; `src/shared/packages/pyforge-atlas/tests/integration/test_plain_run_fresh_root.py:91-93`
- Discrepancy: The test rig (hostile project, honest project, replay server) is not in the epic's scope, recorded answers exist only as an in-process stub, and the reference commit, SELinux distribution and results file are not named.
- Recommendation: Add them.
- Status: confirmed. epic 174:19 lists none of them; qa:600 names the harness only in the test design's own handoff table.
- Kind: readiness

### ER-5
- Severity: Major
- Scope: qa:124; PRD:771; epic 175:60
- Discrepancy: A containment row expects a fetch refused without the credential, but credentials arrive with E20.
- Recommendation: Build it in epic 174, or move the row.
- Status: confirmed. PRD:771 and epic 175:60 put private repositories in `E20`; spine:1369 words the same trial without a credential.
- Kind: readiness

### ER-6
- Severity: Major
- Scope: epic 174:45-48; capabilities:1230; qa:133-139, 380
- Discrepancy: The done-when is weaker than DJKDRO-CAP-1: it omits five of the seven reference-run rows, "each difference has a cause" passes what the QA row fails, and it cites a gate that needs a pass and not a record.
- Recommendation: Require every row.
- Status: confirmed. epic 174:46-47 cover outputs and timing only; qa:137 allows differences that come from a source only; qa:380 requires pass.
- Kind: readiness

### ER-7
- Severity: Major
- Scope: epic 175:56; PRD:732, 749
- Discrepancy: E22 lines 2 and 11 are checked on runs, which arrive with epic 176, after 175.
- Recommendation: Move those checks.
- Status: confirmed. epic 175:56 requires all 13 lines and tickets.toml:1270 puts 176 after 175.
- Kind: readiness

### ER-8
- Severity: Major
- Scope: capabilities:1242; tickets.toml:1259, 1268, 1277, 1286
- Discrepancy: DJKDRO-CAP-4 needs events for run request, cancel and flag change, but only epic 175 covers DJKDRO-CAP-3 and 4.
- Recommendation: Extend the coverage to epics 176 to 178; settle the flag clause.
- Status: confirmed. The three later `covers` lists omit both.
- Kind: readiness

### ER-9
- Severity: Major
- Scope: tickets.toml:1279; epic 175:19; epic 177:49; PRD:839
- Discrepancy: Epic 177 needs a token and a run list from 175, which promises neither, and E16 line 8 needs E01 although 177 does not wait for 176.
- Recommendation: Assign them; add the dependency.
- Status: confirmed. PRD:839 says "from `E01` on" and epic 177:49 requires all nine lines.
- Kind: readiness

### ER-10
- Severity: Major
- Scope: spine:625-626, 815-818; `.github/workflows/kedro-viz-publish.yml:37, 170, 252`; t12:46
- Discrepancy: DJKDRO-CAP-8 wants the weekly job listed, but it runs on a hosted runner while an install listens on the loopback address, and the client's "from the install's address" has no format.
- Recommendation: Define the network path and the package index.
- Status: partly. The job and runner are as cited; an administrator can open the install with a certificate or a proxy (spine:817-818), so being unreachable is inferred. No line read defines the path or the index.
- Kind: readiness

### ER-11
- Severity: Major
- Scope: capabilities:1234; spine:815; PRD:248, 307; qa:167
- Discrepancy: The "prerequisites" are listed nowhere the reviewer searched, and the sample project's content is undefined.
- Recommendation: List both.
- Status: partly. PRD:248 and 307 name Linux, Podman and root, but there is no single list the installer checks; no line found defines the sample project's content.
- Kind: readiness

### ER-12
- Severity: Nit
- Scope: capabilities:1234, 1246; ticket:759, 760, 787; PRD:225, 234-235, 857-859, 1619
- Discrepancy: DJKDRO-CAP-2 and 5 bundle many behaviours and their success checks skip lines that their detail claims; three questions listed as open are already answered.
- Recommendation: Slice from the PRD's lines; close the three.
- Status: partly. The skipped lines are real (for example E22 lines 5, 6, 8, 10, 11 and 13; E01 lines 10 to 13, 17, 19 and 20). PRD:225 and 234 speak only to the third question, PRD:1619 gives the first a recommendation that still awaits the operator, and PRD:857-859 answers the second.
- Kind: readiness

The reviewer also reported that all 52 Run lines map to a capability with no orphan. This was not re-checked.

## Findings: codebase details (EK)

The reviewer's tally was about 90 claims checked, about 79 confirmed, 4 wrong and about 7 unverifiable.

### EK-1
- Severity: Major
- Scope: spine:1339; PRD:252, 1689; `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/core_sources.py:1072-1077`; `src/shared/packages/pyforge-atlas/conf/base/globals.yml:34-112`
- Discrepancy: The claim of 35 addresses, each with an overriding variable, misses a hard-coded `repo.prefix.dev` host tried before `conda.anaconda.org`. The channel variables only add a mirror in front and are outside the 35, the relay would refuse the unlisted host, and the 35 defaults are only 33 distinct hosts.
- Recommendation: List the host and the variables.
- Status: confirmed. 35 variables and 33 hosts were counted, and `repo.prefix.dev` is not among them. On a failed connection the code moves to the next mirror (core_sources.py:1149-1151).
- Kind: fact

### EK-2
- Severity: Major
- Scope: spine:489, 1340; `src/shared/packages/pyforge-atlas/conf/base/catalog.yml:334`; `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/core_sources.py:1174, 1181`
- Discrepancy: `cross_channel` changes a `url` that the dataset discards before looping over a fixed list of channels, so naming that field does nothing, and the catalog comparison cannot see addresses built in code.
- Recommendation: Call the parameter dead and state the limit.
- Status: confirmed. core_sources.py:1174 discards the argument and line 1181 loops the fixed list.
- Kind: fact

### EK-3
- Severity: Major
- Scope: Dream:96-99; `src/platform/compose/compose.yml:188`; `src/platform/deploy/charts/platform/templates/_helpers.tpl:409-410`; `src/platform/mcp_host/settings.py:34-37`; `src/platform/mcp_host/app.py:113`; `src/shared/packages/django-pyforge/src/django_pyforge/mcp_dual_era.py:64-77`; t12:91
- Discrepancy: The Dream says the host already gives an MCP endpoint for each mounted portal; deployed, the sidecar installs only marshal's portal and the other stations get a stub.
- Recommendation: Qualify it: when deployed, only marshal's tools are real.
- Status: partly. Each station does have an endpoint (app.py:113), but all except marshal's serve a one-tool stub, as t12:91 already says. The Dream says the code was read and not run.
- Kind: fact

### EK-4
- Severity: Nit
- Scope: spine:1180, 1195; `src/shared/packages/django-pyforge/src/django_pyforge/static/django_pyforge/vendor/htmx.min.js:1`; `src/platform/platformapp/static/js/vendor/htmx.min.js:1`; EXPERIENCE:619
- Discrepancy: htmx 2.0.11 is listed under versions that the estate resolves or this machine has, but the vendored files are 2.0.9.
- Recommendation: Reuse 2.0.9, or mark 2.0.11 as a new vendoring.
- Status: confirmed. Both files read 2.0.9, the row itself says it was seen in research, and `pixi.lock` holds no htmx.
- Kind: fact

### EK-5
- Severity: Nit
- Scope: spine:358-362, 1188; `src/shared/packages/django-pyforge/src/django_pyforge/flags.py:150-158`; `src/shared/packages/pyforge-core/src/pyforge/core/flags.py:199`; `pixi.lock:1357-1358`
- Discrepancy: The spine reads a flagd-format file through the OpenFeature SDK but lists only `openfeature-sdk`. The estate host also needs the flagd provider, and the estate's standard-library reader is barred by pyforge-pipeline-workbench:AD-1.
- Recommendation: Add the provider packages to the Stack, or plan an own reader.
- Status: confirmed. spine:1188 lists no provider, flags.py constructs `FlagdProvider` and spine:327 bars `pyforge` imports.
- Kind: fact

The reviewer also reported these as confirmed, and they were not re-checked: the counts of pipelines, dashboard pages, datasets, path entries and credential names; the lock's package counts; the Kedro, Ibis and DuckDB versions and the other Stack versions; the Dream's catalog table; ten sampled t12 facts; and consistent use of "design, not code" for reuse.

## By kind and owner

| Kind | Finding ids | Who would answer |
|---|---|---|
| scope | EZ-2, EZ-4, EZ-5, EZ-6 | Operator |
| design | EZ-1, EZ-7, EZ-8, EC-7, ED-1, ED-2, ED-3, ED-4, ED-5, ED-6, ED-7, ED-8, ED-9, ED-10, ED-11, ED-12 | Architect |
| consistency | EZ-3, EC-3, EC-10, ES-1, ES-2, ES-3, ES-6, ES-7, EW-4, EW-6 | Product manager for those that touch the PRD; ES-2 and ES-3 lie within the test design, for the lead to assign |
| readiness | ER-1, ER-2, ER-3, ER-4, ER-5, ER-6, ER-7, ER-8, ER-9, ER-10, ER-11, ER-12 | Product owner |
| wording | EZ-10, EC-1, EC-2, EC-5, EC-6, EC-8, EC-9, EC-11, EC-12, ES-9, ES-11, EW-1, EW-2, EW-3, EW-5, EW-7, EW-8, EW-9, EW-10, EW-11, EW-12, EW-13, EW-14 | Lead |
| stale | EZ-9, EC-4, ES-4, ES-5, ES-8, ES-10 | Lead |
| fact | EK-1, EK-2, EK-3, EK-4, EK-5 | Lead |
