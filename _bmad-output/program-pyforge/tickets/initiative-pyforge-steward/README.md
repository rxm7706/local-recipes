# pyforge-steward — planning artifacts

**Steward** — the platform and operations CLI: machine bootstrap and provisioning, deployment, credential lifecycle
and budgets. Distribution `pyforge-steward`, module `pyforge.steward`, CLI `steward`.

This folder is Steward's initiative. Its Spec is
[`initiative-pyforge-steward.md`](initiative-pyforge-steward.md). What each kind of file is for, who writes it and which check
holds it is in [`_bmad-output/EXEMPLAR-STANDARD.md`](../../../EXEMPLAR-STANDARD.md)
§ *The initiative folder in detail*. Names, statuses and ids are in
[the chain standard](../initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md). Execution output is not here:
it is Tier 3, in the gitignored `implementation-artifacts/` of `_bmad-output/projects/pyforge-steward/`.

## What is here

| Path | What it holds |
|---|---|
| `initiative-pyforge-steward.md` | the Spec |
| `.memlog.md` | the decisions behind it, oldest first |
| `capabilities-pyforge-steward/` | each capability's intent and success |
| `prd-pyforge-steward-2026-07-25/` | the PRD |
| `architecture-pyforge-steward-2026-07-25/` | the architecture decisions |
| `brief-pyforge-steward-2026-07-25/`, `brief-pyforge-unifying-strategy-2026-08-24/`, `brief-bmad-marketplace-reset-2026-10-21/` | the briefs |
| `domain-*/`, `technical-*/`, `research/` | research |
| `implementation-readiness-report-*/` | dated readiness gates |
| `sprint-change-proposal-*/` | dated course corrections |
| `test-architecture.md`, `test-design-architecture.md`, `test-design-qa.md`, `test-design-progress-system.md`, `test-design/` | test architecture and test design |
| `tickets/` | the ticket tree: epics, Stories, plans and results |
| `retros/` | station retrospectives; an epic's own sits beside its epic file |
| `deferred-work-ledger.md` | deferrals and their resolutions |
| `marshal-policy.toml` | the station's dispatch settings |
| `rekey-*.md` | the old and new id of renumbered work |
| `specs/` | no story record: see [`specs/README.md`](specs/README.md) |

## Specific to this station

- **Companions are in folders, one for each unit**, not at the top level: `pyforge-steward/` for the station itself (its
  contract and glossary among them), and `pyforge-unifying-strategy/`, `python-foundry-cutover/`,
  `foundry-regenerate-not-fold/` and `foundry-capability-ledger/` for the other Specs this initiative carries. The
  platform (the Canopy) is one of these chains, not a ninth station.
- **A product has its own folder.** `pyforge-pipeline-workbench/` holds the whole plan of that product: PRD,
  architecture, UX, test design, PRFAQ and reviews.
- **`design-thinking-bmad-marketplace-2026-10-20/`** ([README](design-thinking-bmad-marketplace-2026-10-20/README.md))
  holds the design session behind the BMAD marketplace.
