---
id: 1
type: story
title: "two checks hold the ruled names and the dated records"
parent: epic-two-checks-hold-the-ruled-names-and-the-dated-records
covers: [DOCTOR-CAP-117, DOCTOR-CAP-118]
after: []
refined: true
hitl: false
risk: medium
flag-exempt: detector-or-gate   # two detectors; neither has an entry point a switch could gate
surface: ["scripts/canonical_names_check.py", "scripts/record_loss_check.py", "tests/scripts/test_canonical_names_check.py", "tests/scripts/test_record_loss_check.py", "scripts/spec_surface_allowlist.txt"]
---

# two checks hold the ruled names and the dated records

## Description

A name check reads the one names file and names every living file that holds a ruled-out name; a record check names every dated record a change takes out of the tree.

## Requirements

- **DOCTOR-CAP-117 — match:** IF a tracked living file holds a term the names file rules out, THEN the name check shall name the path, the line and the term and exit 1.
- **DOCTOR-CAP-117 — record:** The name check shall not judge a term that only tells of the past in a file the names file lists as a record.
- **DOCTOR-CAP-117 — source:** The name check shall take every name, pattern and exception from `docs/governance/canonical-names.toml`.
- **DOCTOR-CAP-117 — blind:** IF the name check cannot read the names file or a tracked file, or a row of the names file is malformed, THEN it shall exit 2.
- **DOCTOR-CAP-118 — gone:** IF a change deletes, empties or replaces a record file, moves it to a path that is no record or with a line changed or removed, or takes a line of a memlog entry, a deferral row id or a Dream section heading out of one, THEN the record check shall name it and exit 1.
- **DOCTOR-CAP-118 — strict:** WHERE `--strict` is given, the record check shall also name each changed or removed record line.
- **DOCTOR-CAP-118 — same list:** The record check shall treat as a record every kind of file the name check lists as one, a Story plan or result once its Story is finished, and shall pass over the Dream index.
- **DOCTOR-CAP-118 — blind:** IF the record check cannot resolve the base to a commit, or cannot read a record, THEN it shall exit 2.

## Invariants & Boundaries

- Must not change: the name check holds no name or pattern of its own, and neither check holds a list of files to
  forgive; the record check passes over one path, the Dream index. Appending to a record is always clean, and so are a
  wiki link that follows a renamed Dream and a memlog's `updated:` stamp.
- Not in this Story: running the record check with `--strict` in the merge bar.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| planted | a ruled-out name in a living file of a fixture tree | exit 1 naming path, line, term and text | unit test |
| deleted | a record file removed from a fixture tree | exit 1 naming the file | unit test |
| blind | a folder that is no git work tree, or an unknown base | exit 2 | unit test |
| live | this branch's tree | both checks exit 0, the record check with `--strict` | run |

Verify: a planted ruled-out name fails canonical-names-check with its file and line; a deleted record file fails record-loss-check; both exit 2 when they cannot judge; tests/scripts for both exit 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-two-checks-hold-the-ruled-names-and-the-dated-records/epic-two-checks-hold-the-ruled-names-and-the-dated-records.md
