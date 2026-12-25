---
id: 2
type: story
title: "the estate refresh names the check, and the live probe asks for the packs"
parent: epic-the-estate-knows-the-knowledge-packs
covers: [STEWRD-CAP-216, STEWRD-REQ-89]
after: [1]
refined: false
hitl: false
risk: low
flag-exempt: no-new-user-surface   # a step in a how-to and one more surface the existing probe lists; no session starts
---

# the estate refresh names the check, and the live probe asks for the packs

## Description

The estate refresh how-to names the currency check as a step and says what to do when it is red. The job that runs scribe's meta tests starts on a change to a pack or to the registry. The live-harness probe lists a knowledge surface: the packs a harness names before it reads any file. Builds after scribe Story 51.1, which brings the check.

## Requirements

- **STEWRD-CAP-216 — refresh step:** `docs/how-to/refresh-the-estate.md` shall name `knowledge-currency-check` as a step after the lock moves.
- **STEWRD-CAP-216 — when it is red:** The how-to shall say that a red check is answered by refreshing the pack or by naming the gap in the registry's list.
- **STEWRD-CAP-216 — probe surface:** `scripts/harness_live_probe.py` shall list a knowledge surface: the packs a harness names before it reads any file.
- **STEWRD-CAP-216 — no session:** WHEN the probe lists its surfaces, it shall start no session.
- **STEWRD-CAP-216 — shown:** WHEN a transcript names every pack before its first tool call, the probe's grading shall mark the surface shown.
- **STEWRD-CAP-216 — not shown:** IF a transcript names fewer than all the packs, THEN the probe's grading shall mark the surface not shown.
- **STEWRD-CAP-216 — record table:** The harness how-to's table of what a live run proved shall gain the surface, with no run recorded.
- **STEWRD-CAP-216 — lane:** The station-tests job that runs scribe's meta tests shall start on a change to a pack or to the registry.
- **STEWRD-CAP-216 — trigger map:** IF that job omits a pack path or the registry, THEN steward's trigger-map test shall fail and name the path.
- **STEWRD-CAP-216 — every pull request:** `knowledge-currency-check` shall run in the detectors workflow, which starts on every pull request.

## Invariants & Boundaries

- No live run of any harness: a run starts on the operator's explicit ask, one harness at a time.
- Builds after scribe Story 51.1, which brings the check the how-to names.
- Other Stories of this effort add their own sections to `docs/how-to/configure-your-coding-agent.md`; each merges main before its gate.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| how-to | the page as landed | it names the check; `docs-currency-check` reports nothing on it | the detector, read from its exit code |
| listing | `python scripts/harness_live_probe.py` | the knowledge surface is listed; no process of a harness starts | the probe's test |
| grading | a transcript that names every pack, one that names some, one that names none | shown; not shown; not shown | the probe's grading test |
| a job omits a path | a copy of the workflow with the pack path removed | the trigger-map test fails and names the path | `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py` |

Verify: the how-to names `knowledge-currency-check` and `docs-currency-check` reports nothing on it; steward's trigger-map test fails when the job omits a pack path; `harness_live_probe.py` lists the surface and starts no session; its grading test passes a transcript that names every pack and fails one that names fewer

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-knows-the-knowledge-packs/epic-the-estate-knows-the-knowledge-packs.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-216
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, scribe:AD-10
- dream — docs/dreams/pyforge-steward.md, 2026-12-25

## Notes

- Unknown: has scribe Story 51.1 landed? It brings the check this Story names.
