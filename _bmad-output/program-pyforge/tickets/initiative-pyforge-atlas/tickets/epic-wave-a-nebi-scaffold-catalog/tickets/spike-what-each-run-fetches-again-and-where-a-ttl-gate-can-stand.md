---
id: 5
type: spike
title: "what each run fetches again, and where a TTL gate can stand"
parent: epic-wave-a-nebi-scaffold-catalog
covers: [ATLAS-REQ-3, ATLAS-CAP-3]
after: []
refined: false
hitl: false
risk: low
flag-exempt: planning-ledger-only   # a measure and a design: planning records and the ledger only, no code
---

# what each run fetches again, and where a TTL gate can stand

## Description

A measure and a design, with no code. For each of the 16 incremental entries the result names the source it reads, the gate that stands before the fetch today, and what a second run fetches; it gives the seconds each source took in three real runs of the weekly workflow; and it lays out where a TTL gate can stand, what each place needs and what it breaks, with one to start with. The operator rules on the design.

## Requirements

Verify: the result file holds a row for each of the 16 incremental entries with its source, the gate before the fetch with path and line, and what a second run fetches; the seconds of each source in the three real runs, with the run ids; the output of the probe on what the dataset's fetch stamp means; the design options, each with what it needs and what it breaks, and a recommendation; the nine test files that hold the gates pass; `DW-atlas-2-4` carries a `verified` line dated 2026-12-24 that cites the result by path and line; and no file under `src/` is changed.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-wave-a-nebi-scaffold-catalog/epic-wave-a-nebi-scaffold-catalog.md
