---
type: epic
title: "The fix-PR actuator finishes the fix on the estate's repos (spec-pyforge-warden CAP-24)"
parent: initiative-pyforge-warden
covers: [WARDEN-CAP-24, WARDEN-REQ-41]
sources: []
companions: []
after: []
status: done
risk: low
---

# The fix-PR actuator finishes the fix on the estate's repos (spec-pyforge-warden WARDEN-CAP-24)

## Description

Minted 2026-09-28 from the station Dream's entry *the fix-PR actuator finishes the fix, SAST joins as a plugin, and
Warden scans the enterprise fleet* (the security-scanning intake, triaged under operator rulings of that date; ruling 1:
"finish Phase 4 on the estate's own repos, `local-recipes` and `python-foundry`, as draft PRs"). `actuator.py:21-23`
says the upgrade PR "does NOT compute a target version" and that "precise target resolution + manifest editing are
deferred"; `open_pull_request` commits an empty tree. **HARD boundaries:** the actuator stays post-verdict and never
moves a rung, the status or the exit code; the scanned tree is never written (a throwaway copy only); dry-run opens no
socket; pixi runs only on the real `--open-fix-prs` path, through `_engine_env()`; the `ComplianceReport` stays 1.1.0;
every story ships behind its flag (`spec-feature-flag-governance:FTFLAG-CAP-1`).

## Outcome

Minted 2026-09-28 from the station Dream's entry *the fix-PR actuator finishes the fix, SAST joins as a plugin, and Warden scans the enterprise fleet* (the security-scanning intake, triaged under operator rulings of that date; ruling 1: "finish Phase 4 on the estate's own repos, `local-recipes` and `python-foundry`, as draft PRs").

## Requirements

- WARDEN-CAP-24: the fix-PR actuator finishes the fix on the estate's repos
- WARDEN-REQ-41 (FR-41): The fix-PR actuator shall finish the fix on the estate's repos ← WARDEN-CAP-24

## Done when

- Every story of this epic is done and requirements WARDEN-CAP-24 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md, section Requirements

## Notes

- Converted from v6 `## Epic 14` (ledger key `epic-14`: done).
