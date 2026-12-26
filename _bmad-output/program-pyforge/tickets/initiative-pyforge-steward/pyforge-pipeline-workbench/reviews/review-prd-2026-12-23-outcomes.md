# Outcomes of the first review of the PRD, 2026-12-25

[The first review](review-prd-2026-12-23.md) read the PRD's first draft and gave 40 findings, 5 of them blockers. It left no
outcome beside them. This page adds one for each. The review of the PRD that followed the staged protocol keeps
[its own record](review-egm-staged-2026-12-24.md), with what became of its 106 findings.

## What was read

- The PRD, version 1.15.0: the scope, the invariants, the nouns, the decisions and assumptions, and the numbered lines that
  this page names.
- The spine, version 1.7.0, for the decisions that this page names; the Dream, for the rulings.
- Each phrase that an outcome rests on was looked up in the changed text by a script, and each was found. Whether a line is
  good enough to build from was not judged again.

**Answered**: the text now holds what the finding asked for, at the place named. **Ruled**: the operator decided it, with
that ruling. **Kept**: the text stays, for the reason given. **Open**: nobody has answered it, and the row says who does.

| Finding | Severity | Outcome | Where, or why |
|---|---|---|---|
| R-1 | Blocker | Answered | The PRD now opens with *What the three words do not promise*: "Repeated" does not mean the same result, and "Proved" is a receipt. |
| R-2 | Blocker | Answered | The hook is `E16`, in release Run, beside the run button; the first customer is the estate's own Kedro work (rulings 11 and 14). |
| R-3 | Blocker | Answered | Inputs come in through `E19` (lines 1, 2, 9 and 10), an attached folder (`E01`, line 14), and for a secret an empty entry (`E01`, line 19) until `E20`. |
| R-4 | Blocker | Answered | INV-2 fixes a *pinned input*, which the pipeline does not itself produce; a node reads its own run's version (`E04`, line 18), and latest is defined (`E04`, line 19). |
| R-5 | Blocker | Answered | A process outside the run decides what it may read and write (INV-14, `pyforge-pipeline-workbench:AD-30`), and no database login is in a run (`E04`, line 12). |
| R-6 | Major | Answered | The epics were split and each names what it needs, under *What was split*. Grants of `E05` no longer carry a test of `E04`. |
| R-7 | Major | Answered | INV-22 asks for a route for each operation, INV-9 and the audit lines stand in `E22`, and the dataset pages are `E19`'s. |
| R-8 | Major | Ruled | Ruling 25 cuts the first release into four, Run, Watch, Repeat and Prove. The estimate for Run comes with Story 174.30, and with it the size above which Run is cut (rulings 36 and 107). |
| R-9 | Major | Answered | Each project has a credential of its own (`E20`, line 1), and code comes only over HTTPS or SSH from a listed host (`E01`, line 16; `pyforge-pipeline-workbench:AD-46`). |
| R-10 | Major | Answered | `E05`, lines 5, 7 and 8: groups are read again after 5 minutes, an unconfirmed person is refused, and open pages close within 60 seconds (figures proposed). |
| R-11 | Major | Answered | `E07`, lines 5 and 6, and `E04`, line 11: a replay stays out of latest, out of the last N and out of published views, and an outside target is named first. |
| R-12 | Major | Answered | `E09`, lines 1 and 4: any change is a new request, and the approver is told which versions the approval does not cover. |
| R-13 | Major | Answered | `E04`, lines 2, 3 and 14: each save is one transaction, a failed node keeps no version, and ten parts make one row. |
| R-14 | Major | Answered | The gateway, and not the project, says which version a run gets (`pyforge-pipeline-workbench:AD-19`), and the check of `E07`, line 1 writes a newer version first. |
| R-15 | Major | Answered | `E04`, lines 7, 8 and 16, and `pyforge-pipeline-workbench:AD-33` define the digest and the round trip, order, "not a number" and missing included. |
| R-16 | Major | Answered | The bundle is signed (`E08`, line 8), says what it does not prove (line 9) and shows its key's fingerprint (line 11). INV-16 says that a database superuser can rewrite the audit. |
| R-17 | Major | Answered | INV-20: a flag that is off refuses the act, with every permission, approval and audit check still in force. |
| R-18 | Major | Answered | INV-14 refuses an overwrite or a prune across projects with or without a grant. |
| R-19 | Major | Answered | INV-17 and `E01`, line 9 block every host that is not listed; a project's pages live on another host name (`pyforge-pipeline-workbench:AD-52`). |
| R-20 | Major | Answered | `E03`, line 6 and `pyforge-pipeline-workbench:AD-16` refuse a value that changes the catalog, with two named exceptions; the oldest Kedro is 1.9.0 (ruling 33). |
| R-21 | Major | Answered | One client package, in the project's lock, with versions that the service accepts (`E16`, line 9; `pyforge-pipeline-workbench:AD-28`). Its first form is built in Epic 174. |
| R-22 | Major | Answered | `E13`, lines 5 and 6 give a reader a role that sees published views alone, and end it; `E15`, line 3 has a rule of its own for data without its ledger row. Both are later releases. |
| R-23 | Major | Ruled | Ruling 35: the reference load applies from release Prove on, with 512 MB a run; earlier releases are measured at the estate's own load. |
| R-24 | Major | Answered | Every numbered line of the 33 epics now has a *Check*. Nine lines have none, because each says only where it moved. |
| R-25 | Major | Answered | The stop rules are accepted (ruling 43). Interviews, tamper evidence, personal data and the second maintainer are rows of the decision table, each with who decides and by when. |
| R-26 | Major | Answered | `E10`, lines 5 to 9: a name, an opt-in for each project, an end, the run's own state beside the task's, and a credential of its own. |
| R-27 | Major | Answered | `E21` holds upgrade, backup, restore, outages and disk; `E22`, line 8 and `pyforge-pipeline-workbench:AD-54` TLS; `E06`, lines 8 and 9 the guides and the tested Kedro versions. |
| R-28 | Major | Answered | `E02` has a list beside the graph with every fact and announces a change of state. INV-19 asks for a screen-reader walk, which ruling 109 waives for release Run alone. |
| R-29 | Major | Answered | *The bar for the interface* says what fails a build, INV-23 names the credential and has a check, and the database row says PostgreSQL 17. That the bar adds up to "modern" is still this document's reading of ruling 2, as its assumptions say. |
| R-30 | Major | Answered | The review itself says so. |
| R-31 | Minor | Answered | INV-6 counts from when the service is up, and the run states hold the two moves. |
| R-32 | Minor | Answered | INV-10 asks for a sign-in confirmed in the last 10 minutes and names what it cannot stop; `E09`, line 2 has the requester include the person behind an agent. |
| R-33 | Minor | Answered | `E03`, line 7: a person's tags stand on every version that the run writes. |
| R-34 | Minor | Answered | `E01`, line 6 sets limits for each project, and INV-7 says what an administrator without a grant may see. |
| R-35 | Minor | Answered | The text says that Airflow and Argo Workflows give sign-in and roles free, every band stays a proposal until measured, and OKR-9's ten tasks are listed under `E10`. |
| R-36 | Minor | Answered | Partial runs stand under *No epic yet* and in the assumptions, as later and not as never; the assumptions name the invariants that are additions. |
| R-37 | Minor | Answered | Each row now has a column *Needed before*, and the licence is settled (ruling 13). |
| R-38 | Minor | Answered | *Supported versions* stands under *Scope and non-goals*, and the numbered lines of an epic are what steward's Epics carry, line by line. |
| R-39 | Minor | Answered | Operator, estate, steward and foundry are defined at first use. |
| R-40 | Minor | Answered | The review itself says so. |

No finding of that review is open. Its six questions for the operator are answered by rulings 10, 11, 14, 19 and 43, and
the last one, how personal data is removed, in part by rulings 38, 99 and 112. Counsel still reads that rule.
