# pyforge-marshal — planning artifacts

**Marshal** — the orchestration CLI around `bmad-loop` and story dispatch: loop homes, run supervision, gates,
landing, fleet status, harness adapters and policy. Distribution `pyforge-marshal`, module `pyforge.marshal`, CLI
`marshal`.

This folder is Marshal's initiative. Its Spec is
[`initiative-pyforge-marshal.md`](initiative-pyforge-marshal.md). What each kind of file is for, who writes it and which check
holds it is in [`_bmad-output/EXEMPLAR-STANDARD.md`](../../../EXEMPLAR-STANDARD.md)
§ *The initiative folder in detail*. Names, statuses and ids are in
[the chain standard](../initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md). Execution output is not here:
it is Tier 3, in the gitignored `implementation-artifacts/` of `_bmad-output/projects/pyforge-marshal/`.

## What is here

| Path | What it holds |
|---|---|
| `initiative-pyforge-marshal.md` | the Spec |
| `.memlog.md` | the decisions behind it, oldest first |
| `capabilities-pyforge-marshal/` | each capability's intent and success |
| `prd-pyforge-marshal-2026-07-25/` | the PRD |
| `architecture-pyforge-marshal-2026-07-25/` | the architecture decisions |
| `brief-pyforge-marshal-2026-07-25/` | the brief |
| `domain-*/`, `market-*/`, `technical-*/`, `corpus-gap-analysis-research-2026-07-16/`, `research/` | research |
| `implementation-readiness-report-*/` | dated readiness gates |
| `sprint-change-proposal-*/` | dated course corrections |
| `test-architecture.md`, `test-design-architecture.md`, `test-design-qa.md`, `test-design-progress-system.md`, `test-design/` | test architecture and test design |
| `tickets/` | the ticket tree: epics, Stories, plans and results |
| `retros/` | station retrospectives; an epic's own sits beside its epic file |
| `deferred-work-ledger.md` | deferrals and their resolutions |
| `marshal-policy.toml` | the station's dispatch settings |
| `rekey-*.md` | the old and new id of renumbered work |
| `specs/` | files that belong to single Stories: see [`specs/README.md`](specs/README.md) |
| `reviews/` | review records, apart from the retrospectives |

## Specific to this station

- **The factory documents.** Marshal is the factory-docs project, so it also holds the rebuild contract of the whole
  packaging factory: `PRD.md`, `validation-report-PRD.md`, `index.md`, `project-overview.md`,
  `source-tree-analysis.md`, `development-guide.md`, `deployment-guide.md`, `integration-architecture.md`,
  `project-parts.json` and one folder for each part, `architecture-bmad-infra/`, `architecture-conda-forge-atlas/`,
  `architecture-conda-forge-expert/`, `architecture-mcp-server/` and `architecture-pyforge-marshal/`. `PRD.md` is the
  factory's and not marshal's station PRD, which is `prd-pyforge-marshal-2026-07-25/`. Chain standard § 1 names this set;
  the operator ruled it is kept and declared (2026-10-26). `PRD.md` says `project_name: local-recipes` in its
  frontmatter, holds no `FR-n` and is no chain PRD, so it is not a leftover to move into a dated PRD folder. The
  `bmad-drift` detector judges the set, classifying every one of its files, and `SYNC-RUNBOOK.md` is how it is kept current.
- **Seams.** `pyforge-core/` and `pyforge-testing-charter/` hold the companions of the two cross-station Specs this
  initiative carries, and `pyforge-marshal/` holds marshal's own companions, its contract and glossary among them.
- **Operating records.** `preserve-manifests/` ([README](preserve-manifests/README.md)), `benchmarks/`,
  `fleet-drain-queue.yaml` (order overrides for `marshal factory drain`), `upstream-register.json` (gaps in
  `bmad-loop` and their workarounds) and `upstream-report-pixi-build-python-path-panic.md` (a report kept unfiled).
- **Dated records:** `campaign-spec-completion-2026-07-25.md`, `parallel-fan-out-readiness-assessment.md`,
  `epics-regenerable-factory.md`, `prfaq-cfe-atlas-kedro-migration/`, `spike-0-copier-api-fit-report/` and
  `implementation-readiness-report/`, the factory PRD's gate.
- **`specs/`** holds two memlogs that belong to one Story each.
