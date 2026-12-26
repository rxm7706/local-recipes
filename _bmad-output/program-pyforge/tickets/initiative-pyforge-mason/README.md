# pyforge-mason — planning artifacts

**Mason** — the packaging CLI: authors and builds conda recipes, ships packages to PyPI and conda-forge, and locks
environments. It wraps the `conda-forge-expert` skill and never forks it. Distribution `pyforge-mason`, module
`pyforge.mason`, CLI `mason`.

This folder is Mason's initiative. Its Spec is
[`initiative-pyforge-mason.md`](initiative-pyforge-mason.md). What each kind of file is for, who writes it and which check
holds it is in [`_bmad-output/EXEMPLAR-STANDARD.md`](../../../EXEMPLAR-STANDARD.md)
§ *The initiative folder in detail*. Names, statuses and ids are in
[the chain standard](../initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md). Execution output is not here:
it is Tier 3, in the gitignored `implementation-artifacts/` of `_bmad-output/projects/pyforge-mason/`.

## What is here

| Path | What it holds |
|---|---|
| `initiative-pyforge-mason.md` | the Spec |
| `.memlog.md` | the decisions behind it, oldest first |
| `capabilities-pyforge-mason/` | each capability's intent and success |
| `prd-pyforge-mason-2026-07-25/` | the PRD |
| `architecture-pyforge-mason-2026-07-25/` | the architecture decisions |
| `brief-pyforge-mason-2026-07-25/` | the brief |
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
| `contract.md`, `glossary.md` | the public surface of the package, and its terms |

## Specific to this station

- **Campaign companions.** `feedstock-refresh.md` is the specification of the feedstock refresh, and
  `campaign-state.yaml` the state of the recipe rebuild campaign, written so that a new session can resume from it.
- **`epics-presenton-pixi-image.md`** is a retained epic breakdown of the Presenton image work. It feeds no ledger key.
