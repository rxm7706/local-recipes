---
id: 1
type: story
title: "the registry and the check hold every pack to the tree"
parent: epic-one-check-keeps-every-knowledge-pack-current
covers: [SCRIBE-CAP-47, SCRIBE-REQ-31]
after: ['50.2']
refined: true
hitl: false
risk: medium
flag-exempt: detector-or-gate   # the Story is a check and the file it reads; a switch would make it a silent green
---

# the registry and the check hold every pack to the tree

## Description

One registry names each pack's snapshots, how each is refreshed, the versions each was verified against and where the tree holds each. One offline check goes red when the tree has moved past a record. The conda-forge snapshot's test hands over to it.

## Requirements

- **SCRIBE-CAP-47 — registry:** `docs/governance/knowledge-packs.toml` shall name for each pack its snapshots, each snapshot's refresh mode, its pins and the upstream sources of its tool.
- **SCRIBE-CAP-47 — where a version is read:** Each pin shall name the tracked file, and the key or package in it, where the tree holds its version.
- **SCRIBE-CAP-47 — lock pins:** A pin read from `pixi.lock` shall name each environment and platform pair it speaks for.
- **SCRIBE-CAP-47 — record and row agree:** IF a snapshot's record and its registry row name different pins, THEN the check shall exit 1 and name the pack and the pin.
- **SCRIBE-CAP-47 — moved pin:** IF the tree's version differs from a pin's record, THEN the check shall exit 1 and name the pack, the pin and both versions.
- **SCRIBE-CAP-47 — floor:** WHERE a pin is marked as a floor, the check shall report it only when the tree's version is above the recorded one.
- **SCRIBE-CAP-47 — known gap:** WHERE the registry's list of known gaps names a gap, the check shall report the gap as known without failing.
- **SCRIBE-CAP-47 — list only shrinks:** IF the list of known gaps names a pin gap the tree no longer has, THEN the check shall exit 1 and name the entry.
- **SCRIBE-CAP-47 — next step:** WHEN the check fails, its message shall name the runbook.
- **SCRIBE-CAP-47 — cannot judge:** IF the registry, a snapshot or the lock cannot be read, THEN the check shall exit 2.
- **SCRIBE-CAP-47 — offline:** The check shall read tracked files only.
- **SCRIBE-CAP-47 — detector:** `scripts/detectors.py` shall list the check at repo scope.
- **SCRIBE-CAP-47 — task:** `pixi run -e pyforge-guild knowledge-currency-check` shall run the check.
- **SCRIBE-CAP-47 — hand-over, pins:** The conda-forge snapshot's five pins shall be rows of the registry.
- **SCRIBE-CAP-47 — hand-over, test:** The test under the conda-forge-expert skill shall leave in a `retro(cfe):` commit with its CHANGELOG entry.
- **SCRIBE-CAP-47 — unregistered:** IF a pack folder or a snapshot is missing from the registry, THEN the check shall exit 1 and name it.
- **SCRIBE-CAP-47 — gone:** IF a registry row names a pack folder or a snapshot the tree lacks, THEN the check shall exit 1 and name the row.
- **SCRIBE-CAP-47 — statement gap:** WHERE a known gap names a statement, the check shall list it and judge nothing of it.
- **SCRIBE-CAP-47 — draft:** WHERE a pack's card reads `draft: true`, the check shall list the pack and judge no pin of it.
- **SCRIBE-CAP-47 — upstream pin:** Each upstream source in the registry shall name the pin its releases are compared with.
- **SCRIBE-CAP-47 — gaps of the day:** The Story shall enter in the list of known gaps each version the tree holds apart from a record.
- **SCRIBE-CAP-47 — hand-over, pointers:** Each live pointer to the removed test shall name the check.
- **SCRIBE-CAP-47 — hand-over, snapshot:** The conda-forge snapshot shall record the hand-over in a dated addendum.
- **SCRIBE-CAP-47 — generated pages:** The Story shall regenerate `docs/reference/detectors.md`, `docs/how-to/pixi-tasks.md` and `environment.yaml`.

## Invariants & Boundaries

- Must not change: a pin, the lock, a snapshot's body.
- The files a pin may name: `pixi.lock`, `pixi.toml`, `skills-lock.json`, the module set, the file that pins the plugin's commit and `conda_build_config.yaml`. pixi solves each platform by itself, so a lock pin names its pairs.
- The requirement line and companion of SCRIBE-CAP-45 name the test that leaves; they change through `bmad-agent-po` in this Story.
- The conda-forge pins name the environments that build recipes, so the check reads what the removed test read.
- The runbook the message names arrives with Story 51.2; this Story names its path.
- The paths of the removed test are named on the memlog of each initiative that governs them.
- The registry's keys, the form of `repo` and of `tags`, and the draft mark in a card are AD-10's.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| present tree | the registry and the packs as landed | exit 0 | `pixi run -e pyforge-guild knowledge-currency-check`, read from its exit code |
| record behind | a copy whose record is one version behind, for each kind of pin | exit 1; the message names the pack, the pin and both versions | the check's tests, on copies under the test's temporary folder |
| stale known gap | a list entry for a gap the tree no longer has | exit 1; the message names the entry | negative case |
| unreadable | a registry that is not valid TOML | exit 2 | negative case |
| red first | each new test with the comparison it guards removed | fail | shown in the Story's proof before the fix |
| pins differ | a record that names a pin its row lacks | exit 1; the pack and the pin are named | negative case |
| floor | a floor pin with the tree below the record | exit 0 | the check's tests |
| known gap | a gap named in the list | exit 0; the gap is reported as known | the check's tests |
| unregistered | a pack folder the registry lacks | exit 1; the folder is named | negative case |
| gone | a registry row whose snapshot file is removed | exit 1; the row is named | negative case |
| runbook named | any failing case | the message names `docs/how-to/refresh-a-knowledge-pack.md` | the check's tests |
| draft | a fixture pack whose card reads `draft: true` | exit 0; the pack is listed as a draft | the check's tests |
| statement gap | a known gap that names a statement | exit 0; the gap is listed | the check's tests |

Verify: `knowledge-currency-check` exits 0 on the tree, 1 on a copy whose record is behind for each kind of pin, naming the pack, the pin and both versions, and 2 on an unreadable registry; the conda-forge test leaves in a `retro(cfe):` commit and its five pins are rows of the registry

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-one-check-keeps-every-knowledge-pack-current/epic-one-check-keeps-every-knowledge-pack-current.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-CAP-47
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, AD-10
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25

## Notes

- Assumption: the registry's path and the task's name are the lead's design.
- Unknown: does the knowledge-packs product's Spec keep this Story as written? It describes tooling that product would hold, and the operator ruled on 2026-12-25: 'Hold until product Spec (Recommended)'. The lead removes this line, and the question on the entry, when that Spec says what this Story becomes.
