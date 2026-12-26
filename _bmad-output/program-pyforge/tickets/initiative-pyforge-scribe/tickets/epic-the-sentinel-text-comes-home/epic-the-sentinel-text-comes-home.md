---
type: epic
title: "The Sentinel text comes home (spec-pyforge-scribe CAP-37; CAP-27 realized)"
parent: initiative-pyforge-scribe
covers: [SCRIBE-CAP-27, SCRIBE-CAP-37, SCRIBE-REQ-23]
sources: []
companions: []
after: []
status: done
risk: low
---

# The Sentinel text comes home (spec-pyforge-scribe SCRIBE-CAP-37; SCRIBE-CAP-27 realized)

## Description

Two stories: 40.1 lands the 23 text files and holds them with a meta-test; 40.2 makes `AGENTS.md` follow herald's
retired Design verbs (herald Epic 67, the same PR). **HARD boundaries:**
- The operator exception to CHAIN-STANDARD § 11 admits these 23 files, which never had a tracked path, and no others; nothing is deleted.
- The repository is public: no file lands before the staged-diff `steward keys audit --secrets` is clean and every home-directory path and e-mail-like string is removed.
- No image lands (the 26 PNG files of `screenshots/` and `uploads/`, 8.3 MB, stay in the harvest).
- The copy is made from the harvest's `keep/llm-knowledge-bases__fca0375d/`, byte for byte except a named removal; the harvest is not edited.

## Outcome


## Requirements

- SCRIBE-CAP-27: The session contract reaches every harness from one file
- SCRIBE-CAP-37: The repository holds the Sentinel evidence (retired 2026-12-26: the intake folder that held the Sentinel text is gone)
- SCRIBE-REQ-23 (FR-56): The repository shall hold the Sentinel evidence, not a service that closes (retired 2026-12-26: the intake folder that held the Sentinel text is gone) ← SCRIBE-CAP-37

## Done when

- Every story of this epic is done and requirement SCRIBE-CAP-27 holds; SCRIBE-CAP-37 is retired (2026-12-26: the intake folder that held the Sentinel text is gone).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements

## Notes

- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
