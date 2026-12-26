---
type: epic
title: "Steward's converted history, and the guild initiative's, pass v7's rules (spec-pyforge-steward CAP-200)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-194, STEWRD-CAP-195, STEWRD-CAP-200, STEWRD-REQ-73]
sources: []
companions: []
after: []
status: done
risk: low
---

# Steward's converted history, and the guild initiative's, pass v7's rules (spec-pyforge-steward STEWRD-CAP-200)

## Description

Minted 2026-12-07 from the station Dream's entry of that day ("Steward's part of the operator's answers (s) to (bf) is distilled") and the Spec pass that minted STEWRD-CAP-200. The operator ruled that converted history is judged by v7's rules like everything else, that it is rewritten until it passes them, and that the rewrite runs after the merge (operator rulings 2026-12-07 (am): 'Judge everything by v7 rules', (an): 'Rewrite until clean' and (au): 'After the merge; gates flip when clean (Recommended)'); (bf) confirmed that it runs station by station through the v7 dispatch, as its own Epics on `main`. This Epic is steward's share: the requirement lines, entries and plans of steward's initiative, and those of `initiative-pyforge-guild`, which has no station of its own. Each other station has its own rewrite Epic under the same capability. Every Story is minted `blocked` and no story spec is minted yet; the operator releases a Story and an agent never flips the key.

**HARD boundaries:**
- Not on the execution branch and not in the execution pull request. Each Story runs on `main` after that pull request has merged, through the v7 dispatch, and lands by pull request.
- A requirement line changes only through `bmad-agent-po`, its decision first in the ticket's `.memlog.md` (operator ruling 2026-12-06 (n): 'Through bmad-agent-po (Recommended)'). A rewrite changes a line's form until the rule passes and never its rule or its id (this plan's reading of 'Rewrite until clean'); a line that cannot pass without a change of what it requires is listed for the operator and left.
- No finding is cleared by a baseline, an exemption or a count allowed to stand: the operator picked 'Rewrite until clean' over 'Derive what git knows, baseline the rest (Recommended)' and 'Baseline everything found'.
- No dated Dream entry is edited. No capability number, prefix or row of the id map changes, and no Story mints, splits or renumbers an id: a requirement line that is too long is rewritten in place under its own id. No ticket's status changes.
- No Story writes, changes or infers a `baseline_revision`. A plan keeps one only when its record holds a trustworthy one, and each Story lists in its evidence the plans that have none (v7's migration rule, the plan's reading of (an); neither `tickets.py trace` nor `spec_lint.py` reads the field).
- Every count in a Story is taken again when the Story is built. When one build cannot hold a Story, `bmad-agent-po` splits it into batches after the move, each a ticket of its own.
- `ticket-trace` and `spec-lint` are doctor's sources (doctor's Story 83.11), advisory with their findings counted. A Story here brings steward's and the guild initiative's counts to zero and flips no gate; doctor's own Stories make each check gate when its count is zero.
- The guild initiative's rewrite is steward's because the initiative has no station, package or environment, steward folds it (Story 164.10) and its tests run in steward's suite. That is this plan's choice and no ruling's text, and the operator's to confirm. The owners of its rule texts are still the guild Dreams.
- Epic 166's number is re-checked against origin/main's highest steward Epic before this block merges; renumber only the lines the branch added.

## Outcome

Minted 2026-12-07 from the station Dream's entry of that day ("Steward's part of the operator's answers (s) to (bf) is distilled") and the Spec pass that minted STEWRD-CAP-200.

## Requirements

- STEWRD-CAP-194: The estate's planning store shall be one tracked program tree, `_bmad-output/program-pyforge/`, with nine initiatives, converted by a tracked script.
- STEWRD-CAP-195: Every capability shall keep an id, its Spec's prefix and number, that resolves to a requirement line of its initiative ticket.
- STEWRD-CAP-200: Steward shall rewrite converted history until every converted plan, entry and requirement line passes v7's own rules, clearing no finding by baseline.
- STEWRD-REQ-73 (FR-74): Steward shall rewrite converted history until every converted plan, entry and requirement line passes v7's own rules, clearing no finding by baseline. ← STEWRD-CAP-200

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-194, STEWRD-CAP-195, STEWRD-CAP-200 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Validation 2026-12-19 (chain-currency cascade, arch → epics, steward Story 166.1): the tree was checked against the PRD and the architecture re-stamped the same day; neither moves a requirement, an epic's `covers` or an order, and `tickets.py trace` declares the same 325 ids as before.
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
