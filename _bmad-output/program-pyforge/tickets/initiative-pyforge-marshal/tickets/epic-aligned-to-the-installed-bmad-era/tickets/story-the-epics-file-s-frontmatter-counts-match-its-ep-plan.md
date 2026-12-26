---
title: "25.10: The epics file's frontmatter counts match its epics and stories"
type: bugfix
ticket: 10
created: '2026-12-06'
status: done
difficulty: 'easy'
story: 25-10-the-epics-file-s-frontmatter-counts-match-its-epics-and-stories
spec: spec-pyforge-marshal
surface:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/tickets.toml
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/deferred-work-ledger.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/test-architecture.md
  - docs/dreams/pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-aligned-to-the-installed-bmad-era/tickets/story-the-epics-file-s-frontmatter-counts-match-its-ep-plan.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-aligned-to-the-installed-bmad-era/tickets/story-the-living-factory-docs-are-re-grounded-and-the-plan.md
warnings: []
deferred: []
declared_low_risk: true
---

<intent-contract>

## Intent

**Problem:** `DW-marshal-25-8`. The frontmatter of marshal's `tickets.toml` read `epicCount: 121` and `storyCount: 555`,
set 2026-11-10. The file held 136 epics and 590 stories. The file's own note calls those two fields "the up-to-date,
actively-maintained totals". No script reads them, so nothing caught the drift. The operator asked on 2026-12-06: "now
close DW-steward-100-15-4 and DW-marshal-25-8".

**Approach:**
1. Count the `## Epic N` headings and the `### Story` headings. The count includes this story and skips `## Epic
   List`, which is not an epic.
2. Write both counts into the fields, with a dated note at the head of each trailing comment. The older notes stay
   as written.
3. Run marshal's chain-currency check: an epics frontmatter edit can move the epics stage.

Ledger key: `25-10-the-epics-file-s-frontmatter-counts-match-its-epics-and-stories`. Type / Effort / Deps: fix / XS /
none.

### Living CAP citations

- `spec-pyforge-marshal` MARSHL-CAP-39 (shipped 2026-09-06): the living factory docs, realized with no text change. No AD
  moves.
- `spec-feature-flag-governance` Q1: a `type: fix` story needs no flag.

## Boundaries & Constraints

- No script, detector or count rule is added. The row asks only that the two fields equal the headings.
- Carried in one PR with steward Story 100.16, on the operator's ask to close both rows together.

</intent-contract>

## Measured 2026-12-06

| Fact | Value | How measured |
|---|---|---|
| `## Epic N` headings | 136 | `grep -c '^## Epic [0-9]' tickets.toml` (the `## Epic List` heading is not counted) |
| `### Story` headings | 591, this story included | `grep -c '^### Story ' tickets.toml` |
| Ledger `epic-N` keys | 136 | `grep -cE '^  epic-[0-9]+:' sprint-status-ledger.yaml` |
| Ledger story keys | 591 after this change's sync | `grep -cE '^  [0-9]+-[0-9]+-' sprint-status-ledger.yaml` |

## Acceptance Criteria

- **AC1.** `epicCount` and `storyCount` equal the `## Epic N` and `### Story` heading counts, and the tracked ledger
  holds the same numbers of `epic-N` and story keys.
- **AC2.** Each field's trailing comment opens with a dated note naming this story; the older notes stay as written.
- **AC3.** `chain_currency_sweep_check.py --project pyforge-marshal --json` exits 0.
- **AC4.** `DW-marshal-25-8` is closed with a resolution line that `deferred-work-check` accepts.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-guild python scripts/chain_currency_sweep_check.py --project pyforge-marshal --json` -- expected: exit 0.
- `pixi run -e pyforge-guild deferred-work-check` -- expected: exit 0.

## Spec Change Log

- 2026-12-06: minted from the station Dream's entry of the same date, carried in one PR with steward Story 100.16.

## Criteria (Story 25.10)

Minted 2026-12-06 from the station Dream's entry of the same date ("the epics file's frontmatter counts match its epics and stories"), a fix-forward of Story 25.8, which filed `DW-marshal-25-8`.

As an agent or operator reading marshal's `tickets.toml`,
I want the `epicCount` and `storyCount` fields the file calls its up-to-date totals to equal its headings,
So that a reader who trusts the file's own word gets the real size of the plan.


---
