---
type: epic
title: "No platform test leaks its structlog configuration into the next (fix under CAP-87)"
parent: initiative-pyforge-steward
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# No platform test leaks its structlog configuration into the next (fix under STEWRD-CAP-87)

## Description

Minted 2026-10-11 from the station Dream's entry of that date (structlog configuration leak) and the operator's ask
"Do this task here: Stop test_oidc_identity leaking structlog config". `test_oidc_identity.py`'s
`test_sync_ignores_unmatched_groups_and_logs` reconfigures structlog with a print logger and never restores it, so every
later test in the one-process platform run logs to stdout instead of through the platform's logging pipeline. Warden
Story 16.1's fix pass found it when a test of the production JSON renderer failed only in the full suite. A defect
against `spec-pyforge-steward` STEWRD-CAP-87 (telemetry; Story 16.3 built the configuration), so no CAP is minted; a new epic
because Epic 16 is `done`. **HARD boundaries:** test-only, in `src/platform/tests/test_oidc_identity.py` and
`src/platform/conftest.py`; the platform's logging configuration (`config/observability/logging.py`, the settings) does
not change; the OIDC test's assertions do not change; nothing is skipped, marked `xfail` or rerun.

## Outcome

Minted 2026-10-11 from the station Dream's entry of that date (structlog configuration leak) and the operator's ask "Do this task here: Stop test_oidc_identity leaking structlog config".

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 94` (ledger key `epic-94`: done).
