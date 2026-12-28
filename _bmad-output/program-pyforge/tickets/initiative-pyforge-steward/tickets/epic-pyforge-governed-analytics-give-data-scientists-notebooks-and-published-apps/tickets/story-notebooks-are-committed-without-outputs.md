---
id: 3
type: story
title: "Notebooks are committed without outputs"
parent: epic-pyforge-governed-analytics-give-data-scientists-notebooks-and-published-apps
covers: [GOVANL-CAP-8, GOVANL-REQ-46, GOVANL-REQ-47]
invariants: [INV-1, INV-5, INV-10]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: [1]
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Notebooks are committed without outputs

## Description

Every user image carries jupyterlab-git, nbdime and nbstripout, with nbstripout set as a git filter in the image's system git config.

## Requirements

- GOVANL-REQ-46 (FR-144): Every user image shall include jupyterlab-git, nbdime and nbstripout. ← GOVANL-CAP-8
- GOVANL-REQ-47 (FR-145): A commit from a notebook shall carry no cell output. ← GOVANL-CAP-8

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_233_3"` exits 0: GIT-01 (The git tools are in every user image); GIT-02 (A commit carries no cell output); GIT-03 (A notebook is pushed to GitHub Enterprise from JupyterLab); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_233_3`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### GIT-01 — The git tools are in every user image

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/notebook_git.feature` · `@story_233_3 @P1 @contract @ci_only`

- **Given** the singleuser image
- **When** its manifest is read
- **Then** jupyterlab-git, nbdime and nbstripout are listed

### GIT-02 — A commit carries no cell output

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/notebook_git.feature` · `@story_233_3 @P0 @integration`

- **Given** a notebook with outputs in a repository in ga-ds's server
- **When** ga-ds commits it
- **Then** the committed file has no outputs

### GIT-03 — A notebook is pushed to GitHub Enterprise from JupyterLab

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/notebook_git.feature` · `@story_233_3 @P1 @e2e @deployed_only @mutating`

- **Given** a test repository on GitHub Enterprise
- **When** ga-ds pushes from the jupyterlab-git panel
- **Then** the commit is on the remote

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | none |
| Exemption | Build-time: this Story adds no runtime code path; nothing to switch. Its checks run in CI on every PR. |
| Production default | not applicable |
| Legacy (OFF) path | not applicable |
| Cleanup criteria | not applicable |
| Tests | `-m "story_233_3"`, one state |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| States | one; build-time, no runtime path to switch |
| Levels | integration: GIT-02; contract: GIT-01; e2e: GIT-03 |
| Priorities | P0: 1; P1: 2 |
| Targets | `ci` in CI; `deployed` after a deploy (G5) |
| Identities | `ga-ds` |
| Features | `notebook_git.feature` |
| Playwright | `notebook_git.spec.md` |
| Risk | medium; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target ci -m "story_233_3"
# after a deploy to the estate (G5)
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "story_233_3 and not mutating"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-give-data-scientists-notebooks-and-published-apps/epic-pyforge-governed-analytics-give-data-scientists-notebooks-and-published-apps.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-11`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
