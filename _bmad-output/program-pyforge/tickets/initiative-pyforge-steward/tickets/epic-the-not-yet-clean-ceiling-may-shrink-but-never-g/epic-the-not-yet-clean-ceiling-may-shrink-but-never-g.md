---
type: epic
title: "The not-yet-clean ceiling may shrink but never grow (fix under CAP-153)"
parent: initiative-pyforge-steward
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# The not-yet-clean ceiling may shrink but never grow (fix under STEWRD-CAP-153)

## Description

Minted 2026-10-12 from the station Dream's entry of that date (the not-yet-clean ceiling may shrink) under the
operator's standing direction "keep going, merge and dispatch when green", with failures fixed at once; the fix restores
Story 93.1's stated design, so no new ruling. 93.1's meta-test asserts `NOT_YET_CLEAN_CEILING` equals its frozen seed,
which contradicts 93.1's own AC4 ("Removing an entry passes it"). Herald Story 38.1 (merge `e0b8ceae0c`) cleaned
django-herald and removed its entry as designed, and `steward-test` has been red on `main` since (`f1be3236b9`),
blocking every PR whose CI runs it (warden 16.5's PR #2146). A defect against `spec-pyforge-steward` STEWRD-CAP-153 (Story
93.1, Epic 93), so no CAP is minted; a new epic because Epic 93 is `done`. **HARD boundaries:** test-only, in
`src/shared/packages/pyforge-steward/tests/meta/test_lint_types_django_tables.py`; `scripts/lint_types.py`, its two maps,
the seed's nine entries, the nine `django-*` packages and the CI workflows do not change; the test is never skipped,
marked `xfail` or loosened beyond the subset rule.

## Outcome

Minted 2026-10-12 from the station Dream's entry of that date (the not-yet-clean ceiling may shrink) under the operator's standing direction "keep going, merge and dispatch when green", with failures fixed at once; the fix restores Story 93.1's stated design, so no new ruling.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 97` (ledger key `epic-97`: done).
