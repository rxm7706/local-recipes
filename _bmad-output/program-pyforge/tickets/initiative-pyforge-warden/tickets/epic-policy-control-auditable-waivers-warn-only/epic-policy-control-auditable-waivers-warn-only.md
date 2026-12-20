---
type: epic
title: "Policy control + auditable waivers + warn-only"
parent: initiative-pyforge-warden
covers: [WARDEN-REQ-19, WARDEN-REQ-23, WARDEN-REQ-24, WARDEN-REQ-25, WARDEN-REQ-26, WARDEN-REQ-30, WARDEN-CAP-9]
sources: []
companions: []
after: []
status: done
risk: low
---

# Policy control + auditable waivers + warn-only

## Description

Make E1's `Policy` interface configurable + waivable, and add the adoption on-ramp.

## Outcome

Make E1's `Policy` interface configurable + waivable, and add the adoption on-ramp.

## Requirements

- WARDEN-REQ-19 (FR-19): ← WARDEN-CAP-5: A user can gate on a minimum coverage floor (default OFF). *(Repurposed 2026-07-12: post-triad, any coverage gap already exits non-zero via `indeterminate`, so the floor's remaining roles are (a) a guardrail under `--warn-only` — report-only, but never let coverage regress below N% — and (b) a ceiling on waived-away `indeterminate` surface once waivers apply.)*
- WARDEN-REQ-23 (FR-23): ← WARDEN-CAP-9: A user can adopt the gate in a non-blocking warn-only mode.
- WARDEN-REQ-24 (FR-24): ← WARDEN-CAP-6: A user can record an auditable, expiring waiver for a finding (reason, authorizer, expiry) which the tool reads but never writes into the repository.
- WARDEN-REQ-25 (FR-25): ← WARDEN-CAP-6: The tool can re-block a finding whose waiver has expired, and flag applied/expired waivers for downstream review.
- WARDEN-REQ-26 (FR-26): ← WARDEN-CAP-6: The tool can validate the waiver file against its schema and reject a malformed/malicious one.
- WARDEN-REQ-30 (FR-30): ← WARDEN-CAP-5: A user can configure per-repo defaults via a `[tool.pyforge-warden]` table in `pyproject.toml` and/or `pixi.toml`, with CLI flags overriding and deterministic per-key precedence (conflicts surfaced, never failing the build).
- WARDEN-CAP-9: The tool shall let a repository carrying accumulated debt turn the gate on without a day-one red wall that gets it ripped out.

## Done when

- Every story of this epic is done and requirements WARDEN-REQ-19, WARDEN-REQ-23, WARDEN-REQ-24, WARDEN-REQ-25, WARDEN-REQ-26, WARDEN-REQ-30 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md, section Requirements

## Notes

- Converted from v6 `## Epic 3` (ledger key `epic-3`: done).
- Retrospective: epic-policy-control-auditable-waivers-warn-only-retrospective.md
