---
type: epic
title: "The pyforge-pipeline-workbench product gets a public face: a deck, a poster and docs pages (HERALD-CAP-68)"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-68, HERALD-REQ-65, HERALD-REQ-66, HERALD-REQ-67, HERALD-REQ-68, HERALD-REQ-69]
sources: [docs/dreams/pyforge-herald.md, docs/dreams/pyforge-pipeline-workbench.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/six-act-framework.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/infographic-standard.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/facts-ledger.md]
after: []
refined: true
risk: medium
---

# The pyforge-pipeline-workbench product gets a public face: a deck, a poster and docs pages (HERALD-CAP-68)

## Description

Minted 2026-12-24 from the station Dream's entry of that date, "The pyforge-pipeline-workbench product gets a public face: a deck, a poster and docs pages". The operator asked whether the plan of the `pyforge-pipeline-workbench` product held the herald work, the infographic, the decks and the pages on GitHub Pages, and asked for it to be included if it did not. It did not: the plan held the product and nothing that shows it. This epic makes a deck, a poster, an executive summary with its exports, a facts ledger, two docs pages and a dossier entry.

## Outcome

A reader who has never opened the planning set learns what the product is, why it is wanted and how far it has come, and every figure they meet comes from a tracked file.

## Requirements

- HERALD-CAP-68: A reader shall learn what the `pyforge-pipeline-workbench` product is, and how far it has come, from its deck, poster, summary and docs pages.
- HERALD-REQ-65 (FR-18.1): The `deck-facts` script shall write the `pyforge-pipeline-workbench` ledger from tracked files: the Dream's status, the unit's capability lines by marker and its own epics ← HERALD-CAP-68
- HERALD-REQ-66 (FR-18.2): The `pyforge-pipeline-workbench` deck shall tell a reader what the product is for and what of it exists today, every figure a marked fact ← HERALD-CAP-68
- HERALD-REQ-67 (FR-18.3): The `pyforge-pipeline-workbench` poster shall meet each floor of `infographic-standard.md`, with the Infographic Deck derived from it ← HERALD-CAP-68
- HERALD-REQ-68 (FR-18.4): The `deck-export` script shall write the product's ledger rows into the `pyforge-pipeline-workbench` summary and Marp sources, and derive the export set from those sources ← HERALD-CAP-68
- HERALD-REQ-69 (FR-18.5): Two docs pages and one dossier entry shall explain the `pyforge-pipeline-workbench` product, how to read its plan and how far it has come ← HERALD-CAP-68

## Done when

- Stories 76.1 to 76.5 are done.
- `pixi run -e pyforge-guild deck-facts pyforge-pipeline-workbench --check` ends in a summary line with 0 unmarked, 0 mismatch and 0 drifted, over the slide prototype too, and `pixi run -e pyforge-guild deck-currency -- --deck pyforge-pipeline-workbench` reports no finding.
- A second `pixi run -e pyforge-herald herald deck sync-all --slug pyforge-pipeline-workbench` reports the deck `unchanged`, and `pixi run -e pyforge-herald python -m pyforge.herald.deck_versions` exits 0.
- `pixi run -e pyforge-herald deck-qa pyforge-pipeline-workbench` reports no finding, a reviewer has looked at its contact sheet and at the poster's full-page render, and the poster meets each floor of `infographic-standard.md`.
- `pixi run -e site pages-check` exits 0 on a build that holds both docs pages and the dossier entry, and both halves of herald's suite exit 0.
- A reader who has not seen the plan says, from the deck alone, what the product is for and what of it exists today.

## Boundaries

- Non-goal: the product's own public site, built from the product's folder. It is PPLWKB-CAP-39 on steward's ticket and `E33` in the product's PRD.
- Non-goal: publishing. The operator publishes the deck and the poster as artifacts, and `herald deck record-publish` records each publish afterwards (HERALD-CAP-66).
- Non-goal: the refresh after the product's Run stage lands. It is a refresh run of HERALD-CAP-66 with a Story of its own, minted when steward's Epics 174 to 178 are done.
- Non-goal: a new section on the dossier. HERALD-CAP-64 closes the list of sections, so the entry stands inside one the dossier has.
- Non-goal: a change to what the station decks show. A row that `deck-facts` learns for a Spec unit leaves the ledger of every other deck as it is.
- No surface says more of the earlier private proof of the idea than that it exists, or names a path, a person or a machine.
- Touch point: the planning set of the product, read and never edited here; owner: steward's initiative, the unit `pyforge-pipeline-workbench`.
- `deck-currency` holds a deck outside the station family to the fleet's current names and its stamps only. That such a deck states the present is checked by `deck-facts` for marked figures and by a reviewer for prose.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements, HERALD-CAP-68
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/capabilities-pyforge-herald/capabilities-pyforge-herald.md, section HERALD-CAP-68
- dream — docs/dreams/pyforge-herald.md, the entry of 2026-12-24, "The pyforge-pipeline-workbench product gets a public face: a deck, a poster and docs pages"
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- guide — docs/how-to/presentation-deck.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md

## Notes

- Decision: 2026-12-24, the facts ledger is built first. Every figure on a surface is a marked fact with a ledger row, and the ledger writes no product name, so it can start while the name is open.
- Decision: 2026-12-24, the three Marp sources are written with the summary and the exports, where herald's how-to puts them, and not with the deck.
- Waits on the operator's word because: Stories 76.2, 76.3 and 76.4 write the product's name on slides, in the poster and in file names. The name is chosen: PyForge Pipeline Workbench, with the package `pyforge-pipeline-workbench` (operator rulings 65 to 68 of `docs/dreams/pyforge-pipeline-workbench.md`). No trademark search has cleared it yet, and whether a surface may show it before then is an open question below. Their plans carry the blocker, and only the operator lifts it.
- Assumption: Story 76.1 does not wait on the name, because the ledger holds none. What the docs pages and the dossier entry of Story 76.5 call the product is as the answer to the open question on its name says.
- Assumption: the folder `presentations/pyforge-pipeline-workbench/` and the dated export names keep that slug under any name, because `deck-facts` finds the Spec unit by the folder's name.
- Assumption: the deck and the poster use the Modernist design system, as the station decks do (HERALD-CAP-7), and not the product's own look, which the operator has not yet judged. No design run of their own is planned: the infographic standard and the six-act framework settle their form.
- Assumption: the infographic standard's cast floor asks for a full card for every station. For a product the cast is its roles and its parts, and the README ledger row says so.
- Open question: the operator, before Story 76.3 lands: does the poster join the infographic gallery and the deck families on GitHub Pages? Until it is answered it does not. The gallery lists ten PyForge posters by name (`docs-site/src/content/site.yml`), and the site's tests hold the count at ten.
- Open question: the operator, before Story 76.2 is built, or Story 76.5 if that comes first: may herald's surfaces for this product show the name before a trademark search has cleared it, and if not, what do they call the product? No ruling says it. The name is PyForge Pipeline Workbench (operator rulings 65 to 68 of `docs/dreams/pyforge-pipeline-workbench.md`), and no search has been made. The product's PRD asks for one before the first code of the product. The name already stands in this public repository's planning texts.
- Validation: 2026-12-24, read against the architecture spine's section of this date, with the five requirement lines HERALD-REQ-65 to HERALD-REQ-69 in place, one for each Story. Found: no AD is added, amended or removed, so no Story changes its description, its check or its order. The deck's subject is a unit of steward's initiative, and the fact deriver already reads that initiative's ticket tree, so Story 76.1 adds rows and no new route. One rule is left to Story 76.1: which of steward's epics are the unit's own. Their `covers:` names `PPLWKB` ids only, and that field is tracked.
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
