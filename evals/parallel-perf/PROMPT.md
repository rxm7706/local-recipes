# Prompt, version 2 (2026-12-31)

Version 1 ran on the Framework 16 on 2026-12-31. This version splits the work that depends on the machine from the work that does not.

Fill in LABEL. Use mode MACHINE on every new machine, and mode FULL for a new round after the code has changed a lot.

```text
Measure how long a Story's checks take on this machine with up to 4 Stories in parallel, and compare the result with the other machines in this kit.

Mode: MACHINE or FULL
Label for this machine: LABEL

Read README.md in this folder first. Don't change the repo outside this folder, system settings or the power mode. Don't write tickets or Dream entries. Report and stop.

MACHINE MODE
1. Run python3 kit/machine.py LABEL and tell me the CPU, cores, RAM, disk and power mode. If a laptop is in a power-saving mode or on battery, say so and ask me before you go on.
2. Check that no other preflight, test suite or install is running. I authorize the overlapping runs in kit/all.sh for this measurement only. Only one experiment runs at a time, and no subagent does heavy work during one.
3. Run kit/all.sh LABEL in the background. Note which lanes go red and why: a real defect, or load.
4. Run kit/compare.py against each result folder with the same frozen commits.
5. Report:
   - A table of each experiment: wall time and CPU-seconds here and on each other machine, and the ratio.
   - What limits this machine with four at once: cores, memory, disk or locks. Use host busy share, least free memory and the lane times.
   - Lanes that only go red under load here.
   - How many Stories can run at once on this machine, with the number that supports it.
   - Which open fixes from the last report would help most here. A fix that lowers CPU-seconds helps every machine. One that removes waiting helps a machine with many cores most.
   - What you couldn't measure.

FULL MODE
Do MACHINE mode first. Then find the changes that most shorten the time from starting a Story to having it merged, without weakening what the checks catch.
1. Update kit/inputs.toml to a new round: the current origin/main and four recent pull requests from different stations.
2. Split the time from start to merge for recent code PRs into building, local checks, review, waiting, CI, landing and repair after landing.
3. Look for work to drop, narrow, make fail sooner, make cheaper, or run side by side, in that order. Cover duplicate tests, tests that read the whole tree, slow tests and fixtures, detectors and scripts, CI workflows, landing and merge conflicts, and red runs with their causes.
4. Check tickets on origin/main, open and recent PRs, and other sessions first. Leave out anything landed or in progress. Name the epic for planned work.
5. For the most promising fixes, measure before and after with a patch in a scratch clone.
6. Propose removing a duplicate only if you name the check that stays and show it catches the same failure. Don't propose losing unique coverage, hiding flakes with retries, raising a timeout without removing its cause, or buying hardware.
7. Set each subagent's model: Haiku for logs and searches, Sonnet for reading code, Opus for the one that tries to disprove every row. Run at most five at once.
8. Give me one table of at most 15 rows, sorted by minutes saved per merged Story with 4 in parallel. Give the evidence (file:line and number), whether each saving is measured or estimated, what we might miss, the effort, and the status (new, or which epic).

Save the report as results/LABEL/DATE/report.md, without home paths, host names or log text.
```
