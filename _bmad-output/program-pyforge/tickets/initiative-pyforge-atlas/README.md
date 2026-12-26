# pyforge-atlas — planning artifacts

**Atlas** — the data pipelines and read surfaces for conda-forge package intelligence (Kedro, Dagster, DuckDB).
Distribution and CLI `pyforge-atlas`, module `pyforge.atlas`.

This folder is Atlas's initiative. Its Spec is
[`initiative-pyforge-atlas.md`](initiative-pyforge-atlas.md). What each kind of file is for, who writes it and which check
holds it is in [`_bmad-output/EXEMPLAR-STANDARD.md`](../../../EXEMPLAR-STANDARD.md)
§ *The initiative folder in detail*. Names, statuses and ids are in
[the chain standard](../initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md). Execution output is not here:
it is Tier 3, in the gitignored `implementation-artifacts/` of `_bmad-output/projects/pyforge-atlas/`.

## What is here

| Path | What it holds |
|---|---|
| `initiative-pyforge-atlas.md` | the Spec |
| `.memlog.md` | the decisions behind it, oldest first |
| `capabilities-pyforge-atlas/` | each capability's intent and success |
| `prd-pyforge-atlas-2026-07-17/` | the PRD |
| `architecture-pyforge-atlas-2026-07-17/` | the architecture decisions |
| `brief-pyforge-atlas-2026-07-25/` | the brief |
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

## Specific to this station

- **Companions.** Each of these holds the table that a line of the Spec compresses ([the kernel/companion rule](../../../EXEMPLAR-STANDARD.md#the-kernelcompanion-rule)):
  `signals.md`, `catalog-contract.md`, `catalog-sources.md`, `live-sources.md`, `degradation-contract.md`,
  `gate-contract.md`, `complete-export-contract.md`, `tier-taxonomy.md` and `constitution-provenance.md`.
- **A user interface of its own.** `DESIGN.md` and `EXPERIENCE.md` are the visual and behavioural spines of the read
  surfaces; `design-thinking-atlas-19-pages-2026-08-28.md` is the design session for the page set.
- **Records of the planning phase**, each of its date: `agents-and-skills.md`, `intake-groundtruth-2026-07-17.md` and
  `planning-phase-closeout-2026-07-17.md`.
- **Retrospectives of the first epics** are in [`retros/`](retros/README.md), not beside their epics.
