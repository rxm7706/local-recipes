---
id: 2
type: story
title: "the runbook, one set of marks, and the pages the check found behind"
parent: epic-one-check-keeps-every-knowledge-pack-current
covers: [SCRIBE-CAP-47, SCRIBE-REQ-31]
after: [1]
refined: true
hitl: true
risk: medium
flag-exempt: docs-only   # a how-to, marks and corrections in documentation, and one setting of a config file
surface: ["docs/how-to/refresh-a-knowledge-pack.md", "docs/how-to/README.md", "docs/map.yaml", "docs/MAP.md", "docs/governance/pyforge-knowledge-packs.toml", ".agents/skills/*-knowledge/references/**", "src/shared/packages/pyforge-marshal/tests/meta/test_policy_globs_follow_the_store.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "scripts/.spec-surface-baseline.json"]
---

# the runbook, one set of marks, and the pages the check found behind

## Description

The estate's runbook keeps its path and shrinks to the estate's own steps and a pointer to the product's page. Every snapshot uses the product's marks, with the estate's two old marks listed as retired. The pages that already differ from the tree are corrected, or the operator writes their gap as a known gap in the config.

## Requirements

- **SCRIBE-CAP-47 — runbook:** `docs/how-to/refresh-a-knowledge-pack.md` shall hold the estate's own steps for adding and refreshing a pack.
- **SCRIBE-CAP-47 — pointer:** The runbook shall point at the product's page, `pyforge-knowledge-packs page refresh`, for the general steps.
- **SCRIBE-CAP-47 — mapped:** `docs/map.yaml` shall register the runbook.
- **SCRIBE-CAP-47 — current:** `docs-currency-check` shall report nothing on the runbook.
- **SCRIBE-CAP-47 — marks:** Each snapshot refreshed by rewrite shall use the product's marks.
- **SCRIBE-CAP-47 — retired marks:** The config's `retired-marks` setting shall list the estate's two old marks, `[obs]` and `[inferred]`.
- **SCRIBE-CAP-47 — addendum snapshots:** A snapshot refreshed by addendum shall keep its body's marks and use the product's marks in each new addendum.
- **SCRIBE-CAP-47 — retired mark refused:** IF a rewrite snapshot uses a retired mark, THEN `knowledge-currency-check` shall exit 1 and name the snapshot and the mark.
- **SCRIBE-CAP-47 — refresh sections:** Each snapshot's own refresh section shall point at the runbook and keep what is specific to its tool.
- **SCRIBE-CAP-47 — Vizro versions:** The Vizro snapshot shall state the plotly, mcp and pydantic versions that the atlas environments hold.
- **SCRIBE-CAP-47 — Skill Forge:** The BMAD snapshot shall record, in a dated addendum, the Skill Forge version the module set holds.
- **SCRIBE-CAP-47 — pandas 3:** WHERE a snapshot says its pandas-backed statements are unverified on pandas 3, the Story shall rerun those checks or ask the operator for one gap.
- **SCRIBE-CAP-47 — green:** `knowledge-currency-check` shall exit 0 on the tree.
- **SCRIBE-CAP-47 — questions hold:** WHEN the corrections are made, the installed `check` shall still find each question's heading.

## Invariants & Boundaries

- Must not change: a version in the lock; a statement of a snapshot beyond its marks and the corrections named here.
- A version a snapshot cannot state, and a statement that cannot be run, is a known gap in the config, which the operator writes.
- A run of Kedro sets `DO_NOT_TRACK=1` and `KEDRO_DISABLE_TELEMETRY=1` first.
- A mark is a bracket outside code that begins with a listed mark; a qualifier after the mark stays, and `[str]` is no mark.
- The general steps, the order that moves a record last among them, stand on the product's page and are not written again here.
- The Kedro ecosystem and the Vizro snapshots each hold one sentence on pandas 3; neither marks single statements.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| runbook | the page as landed | `docs-map-hygiene-check` and `docs-currency-check` report nothing on it; it names the product's page and keeps the estate's steps | the two detectors, each read from its exit code; a search in the Story's proof |
| retired mark | a scratch copy whose rewrite snapshot uses `[obs]` | exit 1; the message names the snapshot and the mark | the check task on the copy |
| corrections | the tree as landed | `knowledge-currency-check` exits 0 and lists each known gap that stays | the task, read from its exit code |
| snapshots | the seven snapshots as landed | each refresh section names the runbook; the Vizro snapshot states the three versions; the BMAD snapshot holds the dated addendum | a search in the Story's proof |

Verify: the how-to is a mapped page that names `pyforge-knowledge-packs page refresh`, and `docs-currency-check` reports nothing on it; `knowledge-currency-check` exits 1 on a copy whose rewrite snapshot uses a retired mark; on the tree it exits 0 and lists each known gap that stays

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-one-check-keeps-every-knowledge-pack-current/epic-one-check-keeps-every-knowledge-pack-current.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-CAP-47
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, AD-10
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section "What the first plan becomes"
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, pyforge-knowledge-packs:AD-4 and pyforge-knowledge-packs:AD-5

## Notes

- Unknown: is release Keep of pyforge-knowledge-packs published and locked in the estate's environment (scribe Epic 70 publishes it)? The runbook points at the product's page. The lead removes this line, and the question on the entry, once it has.
- scribe:AD-10 still describes this repository's own tooling, which is not built. Where it differs from the PRD's section, the section is the later text. Shrinking AD-10 is scribe's architect's.
- The PRD's section calls this rewrite proposed. The operator has not approved it, so this Story reads `refined: false`.
