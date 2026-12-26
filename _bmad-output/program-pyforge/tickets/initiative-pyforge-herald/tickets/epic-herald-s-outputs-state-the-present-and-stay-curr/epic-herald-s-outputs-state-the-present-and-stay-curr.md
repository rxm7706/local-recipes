---
type: epic
title: "Herald's outputs state the present and stay current (spec-pyforge-herald CAP-65, CAP-66; CAP-1, CAP-8, CAP-9, CAP-14, CAP-15, CAP-20..CAP-23, CAP-30, CAP-32, CAP-33, CAP-35, CAP-36, CAP-51, CAP-55 amended; CAP-4, CAP-17, CAP-24, CAP-25, CAP-29, CAP-31, CAP-34, CAP-48, CAP-50 retired)"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-1, HERALD-CAP-4, HERALD-CAP-15, HERALD-CAP-17, HERALD-CAP-24, HERALD-CAP-25, HERALD-CAP-29, HERALD-CAP-30, HERALD-CAP-31, HERALD-CAP-34, HERALD-CAP-48, HERALD-CAP-50, HERALD-CAP-65, HERALD-CAP-66, HERALD-REQ-54, HERALD-CAP-14, HERALD-REQ-55, HERALD-REQ-56, HERALD-REQ-57, HERALD-CAP-9, HERALD-CAP-21, HERALD-CAP-22, HERALD-CAP-32, HERALD-CAP-33, HERALD-CAP-36, HERALD-REQ-58, HERALD-REQ-59]
sources: []
companions: []
after: []
status: done
risk: low
---

# Herald's outputs state the present and stay current (spec-pyforge-herald HERALD-CAP-65, HERALD-CAP-66; HERALD-CAP-1, HERALD-CAP-8, HERALD-CAP-9, HERALD-CAP-14, HERALD-CAP-15, HERALD-CAP-20..HERALD-CAP-23, HERALD-CAP-30, HERALD-CAP-32, HERALD-CAP-33, HERALD-CAP-35, HERALD-CAP-36, HERALD-CAP-51, HERALD-CAP-55 amended; HERALD-CAP-4, HERALD-CAP-17, HERALD-CAP-24, HERALD-CAP-25, HERALD-CAP-29, HERALD-CAP-31, HERALD-CAP-34, HERALD-CAP-48, HERALD-CAP-50 retired)

## Description

Minted 2026-11-28 from the station Dream's entry of the same date on the operator rulings of 2026-11-28: "we want to
update all the inforgraphics and powerpoint decks to match the latest code - you can remove historical referances make
it current state"; "all of heralds work needs refresh = and this should became a repeatable task"; "include the herald
docs pages too"; the repository is the source ("Repo-first"); "retire the four never-built decks" and, of deckcraft,
"Retire it too"; "a raoadmap is needed to show progression and plan", from "repo data only"; "laptop plus cloud
routine for check"; artifacts viewed, commented on and edited, "merge by hand - most flexibility"; and "Everything in
one PR". The epic lands in one pull request with steward Epic 152, doctor Epic 74, scribe Epic 40 and marshal Epic
132. **HARD boundaries:**
- Publishing to the operator's claude.ai account is the operator's act; nothing in the repository installs a schedule (HERALD-CAP-47's rule).
- The currency check is advisory and never a pull-request gate; doctor, not herald, judges it (Charter §5).
- Deck sources stay tracked so B regenerates any deck from them; the infographic pptx and Marp pair stay; a pptx is re-exported only when its inputs change.
- No `pixi add` or `pixi update`; a lock change moves by `pixi lock` only.
- The roadmap's shipped-by-quarter progression is the only history any herald output shows.

## Outcome

Minted 2026-11-28 from the station Dream's entry of the same date on the operator rulings of 2026-11-28: "we want to update all the inforgraphics and powerpoint decks to match the latest code - you can remove historical referances make it current state"; "all of heralds work needs refresh = and this should became a repeatable task"; "include the herald docs pages too"; the repository is the source ("Repo-first"); "retire the four never-built decks" and, of deckcraft, "Retire it too"; "a raoadmap is needed to show progression and plan", from "repo data only"; "laptop plus cloud routine for check"; artifacts viewed, commented on and edited, "merge by hand - most flexibility"; and "Everything in one PR".

## Requirements

- HERALD-CAP-1: a Dream becomes a deck.
- HERALD-CAP-4: Design-Code-Bridge Framework.
- HERALD-CAP-15: `facts.yaml`: every value a poster shows is re-derived, never remembered
- HERALD-CAP-17: the Design mirror matches git byte-for-byte, and the bridge knows
- HERALD-CAP-24: the Design side is used as a design surface
- HERALD-CAP-25: the transport speaks the mcp SDK it actually has pinned
- HERALD-CAP-29: The account is enumerated and reconciled.
- HERALD-CAP-30: Every presentation lives in the repository.
- HERALD-CAP-31: The sweep pulls every twin Design changed.
- HERALD-CAP-34: PowerPoints push back, and every push proves itself.
- HERALD-CAP-48: the windowed Design read never loops on a stalled window
- HERALD-CAP-50: the second `sync-all` run is proven unchanged on a real deck
- HERALD-CAP-65: herald's outputs state the present
- HERALD-CAP-66: the currency check and the refresh run
- DOCTOR-CAP-84: documentation currency: every mapped page is generated, authored-and-verified, or a pointer, and the change that invalidates a page reds the PR that made it
- HERALD-REQ-54 (FR-16.1): Herald's outputs shall state the present and name no Story, Epic or pull-request id and no dated narrative ← HERALD-CAP-65
- HERALD-CAP-14: Herald shall hold one codified infographic standard, which any author or reviewer can check a poster against.
- HERALD-REQ-55 (FR-16.2): The roadmap generator shall write one page that shows the capabilities shipped per quarter beside now, next and blocked ← HERALD-CAP-65
- HERALD-REQ-56 (FR-16.3): The currency check shall judge structural drift of a deck tree from a blobless clone and report a verdict of `current` or `drifted` ← HERALD-CAP-66
- HERALD-REQ-57 (FR-16.4): The refresh run shall merge published-artifact edits into the sources by hand, then re-derive each deck from hashed inputs ← HERALD-CAP-66
- HERALD-CAP-9: Herald shall deliver each station's formats from its tracked repository sources (HERALD-CAP-1).
- HERALD-CAP-21: Herald shall refresh every marked surface of a deck together with `deck-facts <slug> --refresh`, so one ledger move updates all of them.
- HERALD-CAP-22: Herald shall keep the Standard export set current in every format, regenerating both PPTX only when an input hash changed.
- HERALD-CAP-32: After a hand merge, `deck-facts --refresh` shall re-apply the ledger over every marked surface of a deck and report each literal it overrode.
- HERALD-CAP-33: Herald shall fill a `.potx` deck through `pptx-spec` and `pptx-fill`, and stamp every derived file with its input hash and tool versions.
- HERALD-CAP-36: `herald deck sync-all` shall be the refresh run's one command, re-deriving each deck's facts, Infographic Deck and exports only when their input hash changed.
- HERALD-REQ-58 (FR-16.5): Herald shall hold every deck as tracked sources under `presentations/<slug>/`, with no Design twin ← HERALD-CAP-1, HERALD-CAP-30
- HERALD-REQ-59 (FR-16.6): Each station deck's `facts.yaml` shall carry `guild_stations`, the station's verb or duty list and its Spec's capability counts ← HERALD-CAP-15, HERALD-CAP-66

## Done when

- Every story of this epic is done and requirements HERALD-CAP-1, HERALD-CAP-4, HERALD-CAP-15, HERALD-CAP-17, HERALD-CAP-24, HERALD-CAP-25, HERALD-CAP-29, HERALD-CAP-30, HERALD-CAP-31, HERALD-CAP-34, HERALD-CAP-48, HERALD-CAP-50, HERALD-CAP-65, HERALD-CAP-66 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); HERALD-CAP-23 leaves this epic with its retired Story and stays in the initiative ticket, every other id is kept, and the memlog holds the decision for each line.
