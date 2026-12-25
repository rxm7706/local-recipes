---
id: 6
type: story
title: "the TTL contract says where the gate before a fetch stands"
parent: epic-wave-a-nebi-scaffold-catalog
covers: [ATLAS-REQ-3, ATLAS-CAP-3]
after: []
refined: false
hitl: false
risk: low
flag-exempt: docs-only   # wording of a requirement and of the contract, no code
---

# the TTL contract says where the gate before a fetch stands

## Description

ATLAS-CAP-3 and three lines of the catalog contract say what the measure of Story 2.5 found: the source stores decide whether to fetch, by the cadence a refresh node hands them, and the incremental dataset's verdict gates nothing. No code changes.

## Requirements

Verify: the ticket line of ATLAS-CAP-3 is one clause that names the dataset classes and not one class, with its decision on the memlog first and the epic's copy and the capabilities companion in step; no line of the catalog contract says that nodes never read a TTL or that a node calls the mask; `spec-lint-check`, `chain-completeness-check` and `ticket-trace-check` exit 0; no file under `src/` changes for this Story; `DW-atlas-2-4` is resolved and a row carries the stamp that is not a fetch time.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-a-nebi-scaffold-catalog/epic-wave-a-nebi-scaffold-catalog.md
