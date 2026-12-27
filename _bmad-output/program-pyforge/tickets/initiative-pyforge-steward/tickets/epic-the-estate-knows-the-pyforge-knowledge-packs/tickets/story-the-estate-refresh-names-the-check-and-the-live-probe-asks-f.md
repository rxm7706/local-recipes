---
id: 2
type: story
title: "the estate refresh names the check, and the live probe asks for the packs"
parent: epic-the-estate-knows-the-pyforge-knowledge-packs
covers: [STEWRD-CAP-216, STEWRD-REQ-89]
after: [1]
refined: true
hitl: false
risk: low
flag-exempt: no-new-user-surface   # a step in a how-to and one more surface the existing probe lists; no session starts
surface: ["docs/how-to/refresh-the-estate.md", "scripts/harness_live_probe.py", "tests/scripts/test_harness_live_probe.py", "docs/how-to/configure-your-coding-agent.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "scripts/.spec-surface-baseline.json"]
---

# the estate refresh names the check, and the live probe asks for the packs

## Description

The estate refresh how-to names the currency check task as a step and says what to do when it is red. The live-harness probe lists a knowledge surface: the packs a harness names before it reads any file. Builds after scribe Story 51.1, which brings the task.

## Requirements

- **STEWRD-CAP-216 — refresh step:** `docs/how-to/refresh-the-estate.md` shall name `knowledge-currency-check` as a step after the lock moves.
- **STEWRD-CAP-216 — when it is red:** The how-to shall say that a red check is answered by refreshing the pack or by writing a known gap in the config.
- **STEWRD-CAP-216 — probe surface:** `scripts/harness_live_probe.py` shall list a knowledge surface: the packs a harness names before it reads any file.
- **STEWRD-CAP-216 — no session:** WHEN the probe lists its surfaces, it shall start no session.
- **STEWRD-CAP-216 — shown:** WHEN a transcript names every pack before its first tool call, the probe's grading shall mark the surface shown.
- **STEWRD-CAP-216 — not shown:** IF a transcript names fewer than all the packs, THEN the probe's grading shall mark the surface not shown.
- **STEWRD-CAP-216 — record table:** The harness how-to's table of what a live run proved shall gain the surface, with no run recorded.
- **STEWRD-CAP-216 — lanes:** Steward's trigger-map test shall pass with the packs and the config in the tree.
- **STEWRD-CAP-216 — applicability:** The probe's table shall say for each of the seven harnesses how the knowledge surface reaches it.
- **STEWRD-CAP-216 — pack names:** The probe shall read the pack names from the estate list's knowledge group.

## Invariants & Boundaries

- No live run of any harness: a run starts on the operator's explicit ask, one harness at a time.
- Builds after scribe Story 51.1, which brings the task the how-to names.
- The lane clause rests on two things. The job that runs scribe's meta tests starts on a change under `.agents/skills/` or `docs/governance/`; those tests no longer hold the pack standard. The detectors workflow runs every repo-scope detector, and so carries the check. Neither is shown red first.
- Other Stories of this effort add their own sections to `docs/how-to/configure-your-coding-agent.md`; each merges main before its gate.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| how-to | the page as landed | it names the check; `docs-currency-check` reports nothing on it | the detector, read from its exit code |
| listing | `python scripts/harness_live_probe.py` | the knowledge surface is listed; no process of a harness starts | the probe's test |
| grading | a transcript that names every pack, one that names some, one that names none | shown; not shown; not shown | the probe's grading test |
| lanes | the tree as landed | the trigger-map test passes; the detector list holds the check | `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`; `scripts/detectors.py --list` |
| applicability | the probe's listing | seven harnesses, each with a level for the knowledge surface | the probe's test |

Verify: the how-to names `knowledge-currency-check` and `docs-currency-check` reports nothing on it; the detectors workflow runs the check, and steward's trigger-map test passes with the packs in the tree; `harness_live_probe.py` lists the surface for each of the seven harnesses and starts no session; its grading test passes a transcript that names every pack and fails one that names fewer

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-knows-the-pyforge-knowledge-packs/epic-the-estate-knows-the-pyforge-knowledge-packs.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-216
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, scribe:AD-10
- dream — docs/dreams/pyforge-steward.md, 2026-12-25
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section "What the first plan becomes"

## Notes

- Unknown: has scribe Story 51.1 landed? It brings the check this Story names. The lead removes this line, and the entry's `unknown`, once it has.
- The PRD's section names what this entry leans on. The operator has not approved the changed wording, so this Story reads `refined: false`.
