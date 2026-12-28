---
id: 3
type: story
title: "A local channel and local stores stand in for S3 and zot"
parent: epic-pyforge-governed-analytics-run-the-product-on-a-developers-computer
covers: [GOVANL-CAP-14, GOVANL-REQ-71, GOVANL-REQ-72]
invariants: [INV-6, INV-11, INV-13]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: [2, '228.1']
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# A local channel and local stores stand in for S3 and zot

## Description

The desktop indexes `.ga-dev/channel` with rattler-index, writes every store through fsspec to `.ga-dev/store`, stubs OCI bundles as a folder of environment specs, and can start moto for S3-API parity.

## Requirements

- GOVANL-REQ-71 (FR-169): The desktop profile shall serve the local channel from a folder indexed by rattler-index and every store from a local folder through fsspec. ← GOVANL-CAP-14
- GOVANL-REQ-72 (FR-170): The desktop profile shall stub OCI bundles. ← GOVANL-CAP-14

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target local -m "story_239_3"` exits 0: DSK-09 (pixi solves a local package from the folder channel); DSK-10 (Stores write to the local folder through fsspec); DSK-11 (The S3 path runs against moto when parity is asked); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_239_3`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### DSK-09 — pixi solves a local package from the folder channel

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/desktop_profile.feature` · `@story_239_3 @P0 @integration @local_only`

- **Given** a package built into .ga-dev/channel and indexed by rattler-index
- **When** a desktop environment is solved
- **Then** the package comes from the folder channel

### DSK-10 — Stores write to the local folder through fsspec

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/desktop_profile.feature` · `@story_239_3 @P1 @integration @local_only`

- **Given** STORAGE_URL is a file URL under .ga-dev/store
- **When** a notebook is saved and an Airflow task writes its log
- **Then** both files are under the store folder

### DSK-11 — The S3 path runs against moto when parity is asked

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/desktop_profile.feature` · `@story_239_3 @P2 @integration @local_only`

- **Given** moto_server is started by `pixi run dev-up moto` and STORAGE_URL names its bucket
- **When** the same notebook and log are written
- **Then** both objects are in the moto bucket

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | none |
| Exemption | Profile: the desktop is a configuration profile chosen by GA_PROFILE when a service starts, never a runtime flag (INV-7, INV-13, pyforge-governed-analytics:AD-25); its OFF is the base or estate profile, whose scenarios run unchanged. Its checks run on the `local` target, and in CI where a scenario is tagged `@ci_only`. |
| Production default | not applicable |
| Legacy (OFF) path | not applicable |
| Cleanup criteria | not applicable |
| Tests | `-m "story_239_3"`, one state |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| ON state | the desktop profile (`GA_PROFILE=desktop`) |
| OFF state | the base or estate profile; its scenarios run unchanged, and a desktop-only setting there stops the service |
| Levels | integration: DSK-09, DSK-10, DSK-11 |
| Priorities | P0: 1; P1: 1; P2: 1 |
| Targets | `local` in CI; `deployed` after a deploy (G5) |
| Identities | `ga-dev` |
| Features | `desktop_profile.feature` |
| Playwright | `desktop_profile.spec.md` |
| Risk | medium; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target local -m "story_239_3"
# after a deploy to the estate (G5)
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "story_239_3 and not mutating"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-run-the-product-on-a-developers-computer/epic-pyforge-governed-analytics-run-the-product-on-a-developers-computer.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-27`, `pyforge-governed-analytics:AD-5`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
