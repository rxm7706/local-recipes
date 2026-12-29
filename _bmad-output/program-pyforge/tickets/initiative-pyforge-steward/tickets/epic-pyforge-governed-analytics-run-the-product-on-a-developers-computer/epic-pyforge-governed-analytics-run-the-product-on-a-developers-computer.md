---
type: epic
title: "Run the product on a developer's computer (pyforge-governed-analytics E14; GOVANL-CAP-14)"
parent: initiative-pyforge-steward
covers: [GOVANL-CAP-14, GOVANL-REQ-67, GOVANL-REQ-68, GOVANL-REQ-69, GOVANL-REQ-70, GOVANL-REQ-71, GOVANL-REQ-72, GOVANL-REQ-73, GOVANL-REQ-74, GOVANL-REQ-75, GOVANL-REQ-76, GOVANL-REQ-77, GOVANL-REQ-78, GOVANL-REQ-79]
invariants: [INV-6, INV-11, INV-13]
sources: [docs/dreams/pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/seed-brd-nebari-ocp-path-a-zero-helm.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md]
after: []
refined: true
risk: high
---

# Run the product on a developer's computer (pyforge-governed-analytics E14; GOVANL-CAP-14)

## Description

Wave 1A–2D, `E14` of the PRD.

## Outcome

A developer with only pixi brings every Wave 1–2 service up on Linux, macOS or WSL2, runs the local suite green, and the core holds no desktop branch.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-6 — Core/overlay boundary: This epic shall keep the rule as the PRD states it.
- INV-11 — No secret in the tree: This epic shall keep the rule as the PRD states it.
- INV-13 — Configuration, not a fork: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- GOVANL-CAP-14: The product shall run every Wave 1–2 service on one developer computer from pixi alone, with the same core and only its settings changed. (E14)
- GOVANL-REQ-67 (FR-165): Every service shall read its database, cache, storage, lineage transport and sign-in mode from settings. ← GOVANL-CAP-14
- GOVANL-REQ-68 (FR-166): The core shall hold no profile-specific branch outside its settings modules. ← GOVANL-CAP-14
- GOVANL-REQ-69 (FR-167): IF a non-desktop profile selects dummy sign-in, SQLite, local cache or a file store, THEN the service shall refuse to start and name it. ← GOVANL-CAP-14
- GOVANL-REQ-70 (FR-168): WHEN a developer with only pixi runs dev-init and dev-up, every desktop service shall start on localhost within OKR-8. ← GOVANL-CAP-14
- GOVANL-REQ-71 (FR-169): The desktop profile shall serve the local channel from a folder indexed by rattler-index and every store from a local folder through fsspec. ← GOVANL-CAP-14
- GOVANL-REQ-72 (FR-170): The desktop profile shall stub OCI bundles. ← GOVANL-CAP-14
- GOVANL-REQ-73 (FR-171): Django, JupyterHub, Airflow 3 and Superset shall each migrate an empty SQLite file and pass a smoke scenario. ← GOVANL-CAP-14
- GOVANL-REQ-74 (FR-172): The developer guide shall state each SQLite limit that research Q9 records. ← GOVANL-CAP-14
- GOVANL-REQ-75 (FR-173): A developer shall sign in by dummy sign-in, or through the portal as a local OIDC provider when enable_portal_local_oidc_provider is on. ← GOVANL-CAP-14
- GOVANL-REQ-76 (FR-174): WHEN a DAG is triggered by the airflow CLI or the AutoSys proxy on local Airflow, it shall run on LocalExecutor from a LocalDagBundle. ← GOVANL-CAP-14
- GOVANL-REQ-77 (FR-175): The acceptance suites shall run against a local target that deselects every estate_only scenario and lists what it deselected. ← GOVANL-CAP-14
- GOVANL-REQ-78 (FR-176): The desktop profile shall hold NFR-13. ← GOVANL-CAP-14
- GOVANL-REQ-79 (FR-177): A developer guide shall take a new developer from a fresh clone to passing pixi run dev-test and say why Windows uses WSL2. ← GOVANL-CAP-14

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 239.1 | Every service reads its backing services from settings | GOVANL-CAP-14, GOVANL-REQ-67, GOVANL-REQ-68, GOVANL-REQ-69 |
| 239.2 | The desktop pixi environments and process-compose start every service | GOVANL-CAP-14, GOVANL-REQ-70 |
| 239.3 | A local channel and local stores stand in for S3 and zot | GOVANL-CAP-14, GOVANL-REQ-71, GOVANL-REQ-72 |
| 239.4 | Each service migrates and runs on SQLite | GOVANL-CAP-14, GOVANL-REQ-73, GOVANL-REQ-74 |
| 239.5 | A developer signs in locally, alone or through the portal | GOVANL-CAP-14, GOVANL-REQ-75 |
| 239.6 | Pipelines and lineage run on the desktop | GOVANL-CAP-14, GOVANL-REQ-76 |
| 239.7 | The acceptance suites run against a local target | GOVANL-CAP-14, GOVANL-REQ-77, GOVANL-REQ-78 |
| 239.8 | A developer guide takes a new developer from clone to green | GOVANL-CAP-14, GOVANL-REQ-79 |

## Done when

- A developer with only pixi brings every Wave 1–2 service up on Linux, macOS or WSL2, runs the local suite green, and the core holds no desktop branch.

## Boundaries

- The desktop proves nothing about restricted-v2, the namespace split, NetworkPolicy, KubernetesExecutor, KubeSpawner, multi-user isolation, S3 semantics or SQLite concurrency at load; those scenarios are `@estate_only` and stay estate tests (pyforge-governed-analytics:AD-25).
- Topology is a profile, never a runtime flag (INV-7); only the local OIDC provider is a flag.
- No container runtime: pixi and conda-forge tooling only (operator steer 5).
- Native Windows is out of scope; Windows runs the Linux profile inside WSL2 (NFR-14).
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, GOVANL-CAP-14
- dream — docs/dreams/pyforge-governed-analytics.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
