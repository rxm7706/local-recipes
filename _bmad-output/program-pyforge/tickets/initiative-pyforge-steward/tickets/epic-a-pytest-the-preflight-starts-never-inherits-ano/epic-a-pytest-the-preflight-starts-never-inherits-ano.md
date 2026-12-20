---
type: epic
title: "A pytest the preflight starts never inherits another run's basetemp (fix under CAP-159)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-159]
sources: []
companions: []
after: []
status: done
risk: low
---

# A pytest the preflight starts never inherits another run's basetemp (fix under STEWRD-CAP-159)

## Description

Minted 2026-10-10 from the station Dream's entry of the same date (preflight basetemp inherited) and the operator's
ruling "yes mint the steward preflight fix story". `pr-preflight` gives each lane its own pytest basetemp and cache dir
by appending them to whatever `PYTEST_ADDOPTS` it inherited. The pytest runs that steward's own preflight tests start,
in scratch repos under `tmp_path`, inherit the lane's `--basetemp`, which is a parent of their working directory, so
pytest refuses it and exits 4. Under `pr-preflight` steward's suite fails nine tests that pass in CI. A defect against
STEWRD-CAP-159 (Stories 71.3, 71.8, 71.9), so no CAP is minted; a new epic because Epics 71 and 88 are `done`. **HARD
boundaries:** the fix lives in steward's preflight modules and steward's tests; which lanes run, what each runs, the
journal, the exit codes, `pr-preflight`'s command line, the `pre-push` hook and `PYFORGE_PREFLIGHT_SKIP` do not change;
every pytest option the invoker set, other than a basetemp or a cache dir, still reaches each lane; no other station's
code changes.

## Outcome

Minted 2026-10-10 from the station Dream's entry of the same date (preflight basetemp inherited) and the operator's ruling "yes mint the steward preflight fix story".

## Requirements

- STEWRD-CAP-159: the preflight answers in under a minute

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-159 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 90` (ledger key `epic-90`: done).
