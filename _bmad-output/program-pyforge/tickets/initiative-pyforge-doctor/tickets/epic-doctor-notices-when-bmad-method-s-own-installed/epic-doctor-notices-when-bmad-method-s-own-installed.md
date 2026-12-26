---
type: epic
title: "Doctor notices when BMAD-METHOD's own installed core falls behind upstream"
parent: initiative-pyforge-doctor
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# Doctor notices when BMAD-METHOD's own installed core falls behind upstream

## Description

Decomposes `spec-bmad-method-version-drift` CAP-1..3. Split off `bmad-method-core-upgrade`
(now steward's — the apply/reconcile half) the same 2026-08-15 session; this epic is the
ambient, read-only detection half only.

**Value delivered.** Doctor already reports staleness for feedstocks and CVE-affected floors;
this closes the one blind spot in an otherwise-consistent story — its own installed
BMAD-METHOD core, a governance-layer dependency with local customizations to protect, not an
ordinary pinned one.

## Outcome

Decomposes `spec-bmad-method-version-drift` CAP-1..3.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

