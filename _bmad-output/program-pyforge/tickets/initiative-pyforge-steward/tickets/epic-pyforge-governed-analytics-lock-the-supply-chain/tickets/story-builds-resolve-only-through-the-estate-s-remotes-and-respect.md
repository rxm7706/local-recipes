---
id: 2
type: story
title: "Builds resolve only through the estate's remotes and respect the floors"
parent: epic-pyforge-governed-analytics-lock-the-supply-chain
covers: [GOVANL-CAP-1, GOVANL-REQ-2, GOVANL-REQ-3]
invariants: [INV-3, INV-8, INV-9]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: [1]
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Builds resolve only through the estate's remotes and respect the floors

## Description

The pixi and rattler-build configuration takes Conda, PyPI, npm and Go from the remotes the overlay names, refuses any other host, and checks every lock against `images/floors.toml`.

## Requirements

- GOVANL-REQ-2 (FR-100): The build configuration shall resolve Conda, PyPI, npm and Go only through the remotes the overlay names. ← GOVANL-CAP-1
- GOVANL-REQ-3 (FR-101): IF a solve or fetch reaches a host outside the configured remotes, THEN the build shall fail and name the host. ← GOVANL-CAP-1

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_226_2"` exits 0: SUP-03 (A build resolves only through the configured remotes); SUP-04 (A fetch outside the remotes fails by host); SUP-05 (A lock below a security floor is refused); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_226_2`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### SUP-03 — A build resolves only through the configured remotes

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/supply_chain.feature` · `@story_226_2 @P0 @integration @ci_only`

- **Given** network egress limited to the remotes the reference overlay names
- **When** every image lock is solved and installed
- **Then** every fetch goes to a configured remote
- **And** the build exits 0

### SUP-04 — A fetch outside the remotes fails by host

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/supply_chain.feature` · `@story_226_2 @P0 @integration @negative @ci_only`

- **Given** a pixi manifest that names a channel on an unlisted host
- **When** the build runs
- **Then** the build exits non-zero
- **And** the message names the unlisted host

### SUP-05 — A lock below a security floor is refused

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/supply_chain.feature` · `@story_226_2 @P0 @contract @negative @ci_only`

- **Given** a lock that pins apache-airflow-providers-cncf-kubernetes 10.17.0
- **When** `make verify` checks locks against images/floors.toml
- **Then** verify exits non-zero
- **And** the message names the package, its version and the floor 11.0.0

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | none |
| Exemption | Build-time: this Story adds no runtime code path; nothing to switch. Its checks run in CI on every PR. |
| Production default | not applicable |
| Legacy (OFF) path | not applicable |
| Cleanup criteria | not applicable |
| Tests | `-m "story_226_2"`, one state |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| States | one; build-time, no runtime path to switch |
| Levels | integration: SUP-03, SUP-04; contract: SUP-05 |
| Priorities | P0: 3 |
| Targets | `ci` in CI |
| Identities | none (no sign-in) |
| Features | `supply_chain.feature` |
| Playwright | none |
| Risk | high; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target ci -m "story_226_2"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-lock-the-supply-chain/epic-pyforge-governed-analytics-lock-the-supply-chain.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-5`, `pyforge-governed-analytics:AD-17`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
