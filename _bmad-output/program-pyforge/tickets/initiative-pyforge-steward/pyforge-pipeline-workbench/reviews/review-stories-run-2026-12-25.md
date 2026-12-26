# Review of the Stories of release Run, 2026-12-25

A session that wrote none of it read the document at commit `27dd1fb4` and changed nothing. Its question: can release Run
(`E22`, `E16`, `E01`, `E19` and the trials epic) be built on it without being misled? The outcomes were read against the
change that carries rulings 110 to 113, which came after the review.

Result: no Blocker, 12 Major, 7 Minor on 91 Stories. Eighteen are fixed. One, F-ST-08, is open: it holds Story 177.10 and,
through it, 178.14 to 178.16, which gate, rehearse and publish the release. Seven Stories are new, so the release has 98.

## What was read

- The 91 Stories, as entries and as files, the five epics and their memlogs' decisions, and the epic order.
- `docs/dreams/pyforge-pipeline-workbench.md`: rulings 1 to 109, constraints, open questions and log. The rules for planning a product.
- The PRD 1.14.0 and the spine 1.6.0, in the parts that bear on release Run; the test design; the design's map of places and
  *Chrome*; steward's ticket on the product.
- For comparison, five Stories of later releases and the release Stories of the other product.

Not read: the sketches, most of the design's state tables, the naming study, the press release, the research, the earlier
reviews and the Stories of the later releases.

## Findings

| Finding | Severity | What was wrong | Outcome |
|---|---|---|---|
| F-ST-01 | Major | No Story runs the release's gates at the release's commit. | Fixed: Story 178.14, `pixi run gates`, with the requirement line RUN-R03. |
| F-ST-02 | Major | Nobody installs and uses the release by hand before it is taken into use. | Fixed: Story 178.15, with RUN-R04 and a signed record. |
| F-ST-03 | Major | No Story sets the tag, writes the notes or publishes. | Fixed: Story 178.16, with RUN-R05. Rulings 110 to 112 answer the three waits that the review found: the release goes to GitHub alone, after the search for its name, with the warning on personal data. |
| F-ST-04 | Major | A row of a trial that fails is replaced on paper and never tried again. | Fixed: Story 174.30 ends only when each row passes, is a miss that its gate allows, or falls under the stop rule. What mends a row gets a Story of its own, and a person runs the row again. |
| F-ST-05 | Major | No Story says which command passes it, or with which exit code. | Fixed in all of them, in the entry and in the Story file. 174.1 makes `pixi run test` and 174.2 `pixi run test-machine`. Each Story names its command and the exit code 0, and each that adds a test says that a run which collects none of its tests, or skips one, does not pass; 174.28 to 174.30 add none and are passed by a record that `pixi run check-record` reads. A count of the 98 finds none without. |
| F-ST-06 | Major | 36 Stories need a disposable machine that no Story sets up or explains. | Fixed: Story 174.32, with TRIAL-R30 and `pixi run check-machine`. The folder's `README.md` says how a session reaches it and who does what needs root. |
| F-ST-07 | Major | The records that pass a Story cannot be checked by a command, and nothing says what makes one signed. | Fixed: Story 174.33, with TRIAL-R31 and `pixi run check-record`, and ruling 113 on what is signed. The files of both trials move into `evidence/trials/` of the product's folder. |
| F-ST-08 | Major | 177.10 waits for two Stories of atlas that are not minted, and says so nowhere that a tool reads. | **Open.** The Story has an Unknown line now, and the epic's note is right. Atlas's product owner mints the two Stories (ruling 106), of which drafts exist. The operator says how the runs of the weekly job get on record, because that job runs on a hosted runner, which reaches no install on another machine. That point was found while this answer was written. Atlas's lock takes the client package from its folder in this repository until the release is out (`pyforge-pipeline-workbench:AD-28`, proposed). |
| F-ST-09 | Major | 174.1 may not change what the repository's own checks ask for because of its CI job. | Fixed: the clause allows it. |
| F-ST-10 | Major | No Story builds the supply scans, and a secret scan at the end comes too late. | Fixed: Story 174.31, with TRIAL-R29, right after 174.1. The first commit is scanned by hand before its push, and 174.1 says so. |
| F-ST-11 | Major | 178.12 times a page that release Run does not have. | Fixed: the list of projects stands for it until `E03`. |
| F-ST-12 | Major | 176.10 needs something that starts a test at night, and nothing may. | Fixed: a person or a session starts it by hand, and the Story sets up no scheduled job and no runner. |
| F-ST-13 | Minor | 178.1 lacks the clause of a first Story of an epic. | Fixed. |
| F-ST-14 | Minor | Two Stories write the first form of one module. | Fixed: whichever is built first. |
| F-ST-15 | Minor | Four epics do not state their release. | Fixed in all of them. |
| F-ST-16 | Minor | The marker of a test has two forms. | Fixed with F-TD-06 of the review of the test design. |
| F-ST-17 | Minor | Two Stories check a sentence of a guide that no Story makes. | Fixed: 175.9 makes the guide in its first form, 176.5 and 178.8 come after it, and 178.13 finishes it. |
| F-ST-18 | Minor | Two descriptions claim a screen reader, which ruling 109 waives. | Fixed. |
| F-ST-19 | Minor | Nothing says how a person gets to three tabs of a project. | Fixed with F-UX-02 of the review of the design: 177.5 begins the row of tabs. |

## Seen, and not graded by the review

- No Story is approved at its present wording: each reads `refined: false`. The operator approves them once the wording stands.
- A Story that needs a person carried `hitl` and had no Unknown line. The [reading against the bar](review-release-run-against-the-bar-2026-12-25.md)
  graded it (A6), and each has one now.
- Every scenario that the hand-off lists for release Run stands in at least one Story.

## Found while the answers were written

- The spine's repair table removed a container without an acknowledged hello at the next pass, however young it was. It now
  waits 60 seconds (proposed), in the spine and in 174.20. The seven-lens pass had raised it as ED-4.
