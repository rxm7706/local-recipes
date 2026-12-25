---
id: 2
type: story
title: "the runbook, one set of marks, and the pages the check found behind"
parent: epic-one-check-keeps-every-knowledge-pack-current
covers: [SCRIBE-CAP-47, SCRIBE-REQ-31]
after: [1]
refined: true
hitl: false
risk: medium
flag-exempt: docs-only   # a how-to, marks and corrections in documentation, and one case of a meta-test
---

# the runbook, one set of marks, and the pages the check found behind

## Description

One how-to says how a pack is added and how one is refreshed, and every snapshot uses one set of marks. The pages that already differ from the tree are corrected, or their gap is named in the registry's list.

## Requirements

- **SCRIBE-CAP-47 — runbook:** `docs/how-to/refresh-a-knowledge-pack.md` shall say, step by step, how a pack is added and how one is refreshed, for each of the two refresh modes.
- **SCRIBE-CAP-47 — order:** The runbook shall put the move of a recorded version last, after the snapshot, the card and the questions are corrected.
- **SCRIBE-CAP-47 — mapped:** `docs/map.yaml` shall register the runbook.
- **SCRIBE-CAP-47 — current:** `docs-currency-check` shall report nothing on the runbook.
- **SCRIBE-CAP-47 — marks:** Each snapshot refreshed by rewrite shall use the marks AD-10 lists.
- **SCRIBE-CAP-47 — addendum snapshots:** A snapshot refreshed by addendum shall keep its body's marks and use AD-10's marks in each new addendum.
- **SCRIBE-CAP-47 — marks test:** IF a rewrite snapshot uses a mark outside AD-10's list, THEN the pack-standard test shall fail and name the snapshot and the mark.
- **SCRIBE-CAP-47 — refresh sections:** Each snapshot's own refresh section shall point at the runbook and keep what is specific to its tool.
- **SCRIBE-CAP-47 — Vizro versions:** The Vizro snapshot shall state the plotly, mcp and pydantic versions that the atlas environments hold.
- **SCRIBE-CAP-47 — Skill Forge:** The BMAD snapshot shall record, in a dated addendum, the Skill Forge version the module set holds.
- **SCRIBE-CAP-47 — pandas 3:** WHERE a snapshot says its pandas-backed statements are unverified on pandas 3, the Story shall rerun those checks or name one known gap.
- **SCRIBE-CAP-47 — green:** `knowledge-currency-check` shall exit 0 on the tree.
- **SCRIBE-CAP-47 — questions hold:** WHEN the corrections are made, the pack-standard test shall still find each question's heading.

## Invariants & Boundaries

- Must not change: a version in the lock; a statement of a snapshot beyond its marks and the corrections named here.
- A version a snapshot cannot state, and a statement that cannot be run, is a gap named in the registry's list.
- A run of Kedro sets `DO_NOT_TRACK=1` and `KEDRO_DISABLE_TELEMETRY=1` first.
- A mark is what AD-10 defines: a bracket outside code that begins with a listed mark; a qualifier after the mark stays, and `[str]` is no mark.
- The Kedro ecosystem and the Vizro snapshots each hold one sentence on pandas 3; neither marks single statements.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| runbook | the page as landed | `docs-map-hygiene-check` and `docs-currency-check` report nothing on it | the two detectors, each read from its exit code |
| foreign mark | a fixture rewrite snapshot that uses a mark outside AD-10's list | fail; the message names the snapshot and the mark | the pack-standard test's negative case |
| corrections | the tree as landed | `knowledge-currency-check` exits 0 and its list names each gap that stays | the detector, read from its exit code |
| qualified mark | a fixture rewrite snapshot with `[run with 1.0]`, and with `[str]` in its text | pass | the pack-standard test |
| order | the runbook as landed | the move of a recorded version is the last step, in both modes | a search in the Story's proof |
| snapshots | the seven snapshots as landed | each refresh section names the runbook; the Vizro snapshot states the three versions; the BMAD snapshot holds the dated addendum | a search in the Story's proof |

Verify: the how-to is a mapped page and `docs-currency-check` reports nothing on it; a meta-test fails on a rewrite snapshot that uses a mark outside AD-10's list; `knowledge-currency-check` exits 0 and its list names each gap that stays

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-one-check-keeps-every-knowledge-pack-current/epic-one-check-keeps-every-knowledge-pack-current.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-CAP-47
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, AD-10
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25

## Notes

- Unknown: does the knowledge-packs product's Spec keep this Story as written? It describes tooling that product would hold, and the operator ruled on 2026-12-25: 'Hold until product Spec (Recommended)'. The lead removes this line, and the question on the entry, when that Spec says what this Story becomes.
