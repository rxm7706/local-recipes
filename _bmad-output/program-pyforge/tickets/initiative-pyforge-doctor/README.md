# pyforge-doctor — planning artifacts

**Doctor** — pre-flight and fleet diagnostics (`doctor check`, `monitor`, `diagnose`) and the detectors that judge
the other stations. It consolidates the atlas health and watch CLIs and Warden's self-check, and orders its findings
into prescriptions. Distribution `pyforge-doctor`, module `pyforge.doctor`, CLI `doctor`.

This folder is Doctor's initiative. Its Spec is
[`initiative-pyforge-doctor.md`](initiative-pyforge-doctor.md). What each kind of file is for, who writes it and which check
holds it is in [`_bmad-output/EXEMPLAR-STANDARD.md`](../../../EXEMPLAR-STANDARD.md)
§ *The initiative folder in detail*. Names, statuses and ids are in
[the chain standard](../initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md). Execution output is not here:
it is Tier 3, in the gitignored `implementation-artifacts/` of `_bmad-output/projects/pyforge-doctor/`.

## What is here

| Path | What it holds |
|---|---|
| `initiative-pyforge-doctor.md` | the Spec |
| `.memlog.md` | the decisions behind it, oldest first |
| `capabilities-pyforge-doctor/` | each capability's intent and success |
| `prd-pyforge-doctor-2026-07-25/` | the PRD |
| `architecture-pyforge-doctor-2026-07-25/` | the architecture decisions |
| `brief-pyforge-doctor-2026-07-25/` | the brief |
| `domain-*/`, `technical-*/`, `research/` | research |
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

- **`live-proof-surfaces.md`** lists the surfaces where a dev session's own tests are not enough and a live proof is
  owed.
- **`specs/`** holds two files that belong to one Story each: a measurement and a review's evidence.
