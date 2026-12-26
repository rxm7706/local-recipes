# pyforge-scribe — planning artifacts

**Scribe** — team knowledge: capture into the checked-in team memory (`.agents/memory/`), a knowledge graph and cited
recall. Distribution `pyforge-scribe`, module `pyforge.scribe`, CLI `scribe`.

This folder is Scribe's initiative. Its Spec is
[`initiative-pyforge-scribe.md`](initiative-pyforge-scribe.md). What each kind of file is for, who writes it and which check
holds it is in [`_bmad-output/EXEMPLAR-STANDARD.md`](../../../EXEMPLAR-STANDARD.md)
§ *The initiative folder in detail*. Names, statuses and ids are in
[the chain standard](../initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md). Execution output is not here:
it is Tier 3, in the gitignored `implementation-artifacts/` of `_bmad-output/projects/pyforge-scribe/`.

## What is here

| Path | What it holds |
|---|---|
| `initiative-pyforge-scribe.md` | the Spec |
| `.memlog.md` | the decisions behind it, oldest first |
| `capabilities-pyforge-scribe/` | each capability's intent and success |
| `prd-pyforge-scribe-2026-07-25/` | the PRD |
| `architecture-pyforge-scribe-2026-07-25/` | the architecture decisions |
| `brief-pyforge-scribe-2026-07-25/` | the brief |
| `domain-*/`, `market-*/`, `research/` | research |
| `implementation-readiness-report-*/` | dated readiness gates |
| `sprint-change-proposal-*/` | dated course corrections |
| `test-architecture.md`, `test-design-architecture.md`, `test-design-qa.md`, `test-design-progress-system.md`, `test-design/` | test architecture and test design |
| `tickets/` | the ticket tree: epics, Stories, plans and results |
| `retros/` | station retrospectives; an epic's own sits beside its epic file |
| `deferred-work-ledger.md` | deferrals and their resolutions |
| `marshal-policy.toml` | the station's dispatch settings |
| `rekey-*.md` | the old and new id of renumbered work |
| `specs/` | files that belong to single Stories: see [`specs/README.md`](specs/README.md) |
| `contract.md`, `glossary.md` | the public surface of the package, and its terms |

## Specific to this station

- **A product has its own folder.** `pyforge-knowledge-packs/` holds the whole plan of that product: PRD, architecture,
  UX, test design and reviews. Its Dream and owner are in the Spec's frontmatter.
- **`specs/`** holds one Story's draft of `AGENTS.md`.
