---
id: 1
type: story
title: "a watch a person starts names an upstream release no pack has read"
parent: epic-a-watch-names-an-upstream-release-no-pack-read
covers: [DOCTOR-CAP-116, DOCTOR-REQ-45]
after: []
refined: true
hitl: false
risk: low
flag-exempt: detector-or-gate   # an opt-in source that only warns; it has no entry point a switch could gate
---

# a watch a person starts names an upstream release no pack has read

## Description

A source a person starts reads the upstream sources each pack names in scribe's registry and names each pack whose upstream holds a release newer than its record. It asks the network, so it only warns. Builds after scribe Story 51.1, which brings the registry.

## Requirements

- **DOCTOR-CAP-116 — source:** Doctor shall offer a source, `knowledge-upstream-watch`, that runs only when a person starts it.
- **DOCTOR-CAP-116 — registry:** The source shall read each pack's upstream sources from scribe's registry.
- **DOCTOR-CAP-116 — newer release:** WHEN an upstream holds a release newer than a pack's recorded version, the source shall name the pack, the recorded version and the newer release.
- **DOCTOR-CAP-116 — current:** WHEN no upstream holds a newer release, the source shall say that every pack is current.
- **DOCTOR-CAP-116 — cannot read:** IF an upstream cannot be read, THEN the source shall exit 2 and name the upstream.
- **DOCTOR-CAP-116 — never fails a merge:** The source shall not exit 1.
- **DOCTOR-CAP-116 — not in the bar:** `detectors-ci` shall not run the source.
- **DOCTOR-CAP-116 — nothing of the repository leaves:** A request of the source shall carry no name, path or content of this repository.
- **DOCTOR-CAP-116 — comparison:** The source shall compare an upstream's newest release with the recorded version of the pin that upstream names.
- **DOCTOR-CAP-116 — commit pin:** WHERE an upstream's pin is a commit, the source shall compare it with the commit the newest matching tag points to.

## Invariants & Boundaries

- The form of `repo` and of `tags` in the registry is fixed by `scribe:AD-10`: `owner/name`, and a Python regular expression with one group, the version.
- Must not change: the exit codes or the dispatcher rows of Doctor's other sources.
- Builds after scribe Story 51.1, which brings the registry.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| newer release | a recorded upstream answer with a release above a pack's record | the pack, its recorded version and the newer release are named; exit 0 | a unit test with the recorded answer |
| current | a recorded answer at the pack's record | every pack is current; exit 0 | the same test file |
| network cut | no route to the upstream | exit 2; the upstream is named | a unit test with a failing transport |
| not in the bar | the detector list | the source is not in `detectors-ci` | Doctor's dispatcher test |

Verify: with a recorded upstream answer the source names the pack, its recorded version and the newer release; with the network cut it exits 2 and names what it could not read; it never exits 1; `detectors-ci` does not run it

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-a-watch-names-an-upstream-release-no-pack-read/epic-a-watch-names-an-upstream-release-no-pack-read.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/capabilities-pyforge-doctor/capabilities-pyforge-doctor.md, DOCTOR-CAP-116
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, scribe:AD-10
- dream — docs/dreams/pyforge-doctor.md, 2026-12-25

## Notes

- Unknown: has scribe Story 51.1 landed? It brings the registry this source reads. The lead removes this line, and the entry's `unknown`, once it has.
- Unknown: does the knowledge-packs product's Spec keep this Story as written? It describes tooling that product would hold, and the operator ruled on 2026-12-25: 'Hold until product Spec (Recommended)'. The lead removes this line, and the question on the entry, when that Spec says what this Story becomes.
