# pyforge-herald — planning artifacts

**Herald** — derives, checks, publishes and exports the decks tracked under `presentations/`, and keeps the
progress, success and notice records. Distribution `pyforge-herald`, module `pyforge.herald`, CLI `herald`.

This folder is Herald's initiative. Its Spec is
[`initiative-pyforge-herald.md`](initiative-pyforge-herald.md). What each kind of file is for, who writes it and which check
holds it is in [`_bmad-output/EXEMPLAR-STANDARD.md`](../../../EXEMPLAR-STANDARD.md)
§ *The initiative folder in detail*. Names, statuses and ids are in
[the chain standard](../initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md). Execution output is not here:
it is Tier 3, in the gitignored `implementation-artifacts/` of `_bmad-output/projects/pyforge-herald/`.

## What is here

| Path | What it holds |
|---|---|
| `initiative-pyforge-herald.md` | the Spec |
| `.memlog.md` | the decisions behind it, oldest first |
| `capabilities-pyforge-herald/` | each capability's intent and success |
| `prd-pyforge-herald-2026-08-01/` | the PRD |
| `architecture-pyforge-herald-2026-08-01/` | the architecture decisions |
| `brief-pyforge-herald-2026-08-01/` | the brief |
| `domain-*/`, `market-*/`, `technical-*/`, `research/` | research |
| `implementation-readiness-report-*/` | dated readiness gates |
| `sprint-change-proposal-*/` | dated course corrections |
| `test-architecture.md`, `test-design-architecture.md`, `test-design-qa.md`, `test-design-progress-system.md`, `test-design/` | test architecture and test design |
| `tickets/` | the ticket tree: epics, Stories, plans and results |
| `retros/` | station retrospectives; an epic's own sits beside its epic file |
| `deferred-work-ledger.md` | deferrals and their resolutions |
| `marshal-policy.toml` | the station's dispatch settings |
| `rekey-*.md` | the old and new id of renumbered work |
| `specs/` | no story record: see [`specs/README.md`](specs/README.md) |
| `contract.md`, `glossary.md` | the public surface of the package, and its terms |
| `reviews/` | review records |

## Specific to this station

- **Deck companions.** `facts-ledger.md` is the catalog of deck facts and `infographic-standard.md` the infographic
  standard. `artifact-tracking-matrix.md`, `workflow-stages.md`, `six-act-framework.md`, `station-roster.md`,
  `bridge-protocol.md` and `epic-structure.md` are companions of the pitch decks. A *Standing* note at the top of one
  says it is a record of its date.
- **Dated records:** `design-thinking-pyforge-herald-pages-redesign-2026-10-13.md`, `sync-proof-2026-09-19.md`,
  `epics-planning-scratch-2026-08-08.md` and `deckcraft-board-epics-displaced-2026-08-08.json`.
- **One epic's retrospective** is in `retros/`: `retros/retro-epic-20-2026-09-13.md`.
