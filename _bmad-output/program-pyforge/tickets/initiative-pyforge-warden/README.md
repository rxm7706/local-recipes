# pyforge-warden — planning artifacts

**Warden** — a non-interactive dependency compliance gate for CI/CD: four axes of trust (hygiene, security, license,
currency) over Python, Conda and Pixi manifests, one schema-validated `ComplianceReport` behind one exit code.
Distribution `pyforge-warden`, module `pyforge.warden`, CLI `warden`.

This folder is Warden's initiative. Its Spec is
[`initiative-pyforge-warden.md`](initiative-pyforge-warden.md). What each kind of file is for, who writes it and which check
holds it is in [`_bmad-output/EXEMPLAR-STANDARD.md`](../../../EXEMPLAR-STANDARD.md)
§ *The initiative folder in detail*. Names, statuses and ids are in
[the chain standard](../initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md). Execution output is not here:
it is Tier 3, in the gitignored `implementation-artifacts/` of `_bmad-output/projects/pyforge-warden/`.

## What is here

| Path | What it holds |
|---|---|
| `initiative-pyforge-warden.md` | the Spec |
| `.memlog.md` | the decisions behind it, oldest first |
| `capabilities-pyforge-warden/` | each capability's intent and success |
| `prd-pyforge-warden-2026-07-14/` | the PRD |
| `architecture-pyforge-warden-2026-07-14/` | the architecture decisions |
| `brief-pyforge-warden-2026-07-25/` | the brief |
| `domain-*/`, `market-*/`, `research/` | research |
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

- **Companions.** `verdict-contract.md`, `axes.md` and `extraction-contract.md` hold the tables the Spec's lines
  compress ([the kernel/companion rule](../../../EXEMPLAR-STANDARD.md#the-kernelcompanion-rule)); `proof-map.md` names the test behind each success clause.
- **Decision records** of two spikes and one review, each of its date: `finding-id-verdict-encoding-decision.md`,
  `osv-db-offline-provisioning-decision.md` and `adversarial-review-pyforge-warden-spec-2026-07-15.md`.
