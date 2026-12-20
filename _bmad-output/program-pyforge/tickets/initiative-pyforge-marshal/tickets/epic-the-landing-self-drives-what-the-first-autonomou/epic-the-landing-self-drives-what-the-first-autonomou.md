---
type: epic
title: "The landing self-drives — what the first autonomous drain still needed a human for (spec-pyforge-marshal CAP-244..248)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-244, MARSHL-CAP-245, MARSHL-CAP-246, MARSHL-CAP-247, MARSHL-CAP-248, MARSHL-CAP-78, MARSHL-CAP-173, MARSHL-REQ-197, MARSHL-REQ-198, MARSHL-REQ-199, MARSHL-REQ-200]
sources: []
companions: []
after: []
status: done
risk: low
---

# The landing self-drives — what the first autonomous drain still needed a human for (spec-pyforge-marshal MARSHL-CAP-244..248)

## Description

Minted 2026-09-18 from the station Dream's same-day Realization-log entry (`docs/dreams/pyforge-marshal.md`,
Dream-append-first per `one-chain-per-station`). Herald's Epic 23 was drained to zero today by
`marshal factory dispatch` on the Claude harness — four stories verified, landed and ledger-flipped
without a human in the loop — and every one of the four still needed a human within the hour. Each
story below closes one of the five things that human did, measured on the run journals named in the
Dream entry, not remembered. **Epics 48 and 49 are reserved holes, deliberately skipped:** their keys are
already poisoned on `origin/main` by steward's `Story 48.N:` / `Story 49.N:` direct-commit subjects (the
un-scoped landing-evidence shape Story 50.4 closes), and the standing rule is renumber, never exclude.
The sixth human act — `ledger-regression` reddening a story PR's `detectors` lane after the unattended
merge — is doctor's source and is Story 27.1 on `pyforge-doctor` (`spec-pyforge-doctor:DOCTOR-CAP-78`), not re-implemented here.
**HARD boundaries:** the supervisor still observes from outside and never trusts self-report; git stays
the sole authority for merged facts (MARSHL-CAP-247 stops the *parser* inventing a station, it never re-attributes
history); one harness seam; no new gate.

## Outcome

Minted 2026-09-18 from the station Dream's same-day Realization-log entry (`docs/dreams/pyforge-marshal.md`, Dream-append-first per `one-chain-per-station`).

## Requirements

- MARSHL-CAP-244: a landing never re-dispatches the story it just landed
- MARSHL-CAP-245: a harness's own usage-wall wording is a transient outcome
- MARSHL-CAP-246: `--harness` outranks a dead tier-map harness
- MARSHL-CAP-247: landing evidence carries the station in every shape
- MARSHL-CAP-248: the promoter reads a spec through its banner
- MARSHL-CAP-78: All eight stations' `model_tier_map` stages shall name Cursor-catalogued models as inline tables with `harness = "cursor"`
- MARSHL-CAP-173: Marshal shall trust a templated-form merge subject as the project's own merged key only when a project-scoped signal corroborates it
- MARSHL-REQ-197 (FR-197): `classify_session_log` shall classify a harness's own usage-wall wording as a transient outcome ← MARSHL-CAP-245
- MARSHL-REQ-198 (FR-198): An explicit `--harness` flag shall outrank a dead inline-table tier-map harness in the harness walk ← MARSHL-CAP-246
- MARSHL-REQ-199 (FR-199): The AD-24 templated merge subject shall carry the station slug by default, in every landing-evidence shape ← MARSHL-CAP-247
- MARSHL-REQ-200 (FR-200): `is_valid_spec_text` and `parse_declared_surface` shall accept a leading `<!-- … -->` banner block ← MARSHL-CAP-248

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-244, MARSHL-CAP-245, MARSHL-CAP-246, MARSHL-CAP-247, MARSHL-CAP-248 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 50` (ledger key `epic-50`: done).
