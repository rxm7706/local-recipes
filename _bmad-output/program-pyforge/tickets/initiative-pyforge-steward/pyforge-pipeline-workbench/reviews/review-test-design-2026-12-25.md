# Review of the test design for release Run, 2026-12-25

A session that wrote none of it read the document at commit `27dd1fb4` and changed nothing. Its question: can release Run
(`E22`, `E16`, `E01`, `E19` and the trials epic) be built on it without being misled? The outcomes were read against the
change that carries rulings 110 to 113, which came after the review.

Result: no Blocker, 8 Major, 7 Minor. All fifteen are fixed.

## What was read

- `test-design-qa.md`, `test-design-architecture.md` and `pyforge-pipeline-workbench-handoff.md`, all of them.
- `docs/dreams/pyforge-pipeline-workbench.md`: rulings 1 to 109. The PRD: the numbered lines of `E22`, `E19`, `E16` and `E01`, and the
  invariants. The spine: `pyforge-pipeline-workbench:AD-54` to `pyforge-pipeline-workbench:AD-56`, `pyforge-pipeline-workbench:AD-72`, *Before the first run* and *What
  must be proved first*.
- The trials epic; Stories 174.1, 174.8, 174.24, 174.26, 174.28 to 174.30, 178.11 and 178.12 in full, the others by search.

Not read: the design, the press release, the naming study, the research and the earlier reviews. The counts of cases, the
effort and the risk scores were not worked out again.

## Findings

| Finding | Severity | What was wrong | Outcome |
|---|---|---|---|
| F-TD-01 | Major | `QG-005` has no stage, so a risk of a later release would hold release Run for ever. | Fixed: the gate counts the risks of this stage and of earlier ones, and a risk that spans stages counts by its part. |
| F-TD-02 | Major | Nothing says who runs the gates, by what, or what a signed record is. | Fixed: `pixi run gates` (Story 178.14) runs or reads each gate at one commit, and Story 174.31 brings the scans and the coverage. A signed record is what ruling 113 says, read by `pixi run check-record` (174.33). *Before a stage* and *Ways to a green result without judging* say the rest. |
| F-TD-03 | Major | A P0 test that is skipped everywhere still passes `QG-001`, and anyone may waive in `QG-002`. | Fixed: a skip counts only where another lane ran the test for the same commit, and the operator signs a waiver. |
| F-TD-04 | Major | The lane of every change holds cases that ruling 77 keeps on the disposable machine. | Fixed in the three places. |
| F-TD-05 | Major | One pass line of the containment trial needs a credential, which comes with `E20`. | Fixed: release Run asks for a fetch of its own and no byte of the other project's archive; the credential comes in release Watch. The note on the conflict in Epic 174 is closed. |
| F-TD-06 | Major | The marker of a test has another form than the ids in the tickets. | Fixed together with F-ST-16 of the review of the Stories: `covers("E22-L01")`, in the test design and in Story 174.1. A line with two ids needs a proof for each. |
| F-TD-07 | Major | The folder for evidence is public, and nothing keeps names and addresses out of it. | Fixed: no file there names a person, a machine or a network address, and raw logs stay outside the repository. `check-record` cannot see that; the operator reads the files before committing them. |
| F-TD-08 | Major | The search for the names of the earlier proof is put into CI. | Fixed: it runs only as the hook on the operator's machine (rulings 73, 75 and 108). |
| F-TD-09 | Minor | Two rows ask in release Run for what a later release brings. | Fixed in both. |
| F-TD-10 | Minor | The waiver of ruling 109 reads as if it covered the whole risk. | Fixed: it covers the two walks alone. |
| F-TD-11 | Minor | The rows of `E16` and `E19` leave out four gates. | Fixed. |
| F-TD-12 | Minor | All six seams are said to be built before Run. | Fixed: each with the Story that first needs it, the load seeder at the end. |
| F-TD-13 | Minor | The accessibility scanner reads as missing. | Fixed: ruling 102 chose it. |
| F-TD-14 | Minor | The virtual machine is due before the trials, and Story 174.2 needs it first. | Fixed, and Story 174.32 sets it up. |
| F-TD-15 | Minor | Testing cannot begin until both trials are recorded, though the thin path is tested first. | Fixed: the thin path and `E16` are excepted. |
