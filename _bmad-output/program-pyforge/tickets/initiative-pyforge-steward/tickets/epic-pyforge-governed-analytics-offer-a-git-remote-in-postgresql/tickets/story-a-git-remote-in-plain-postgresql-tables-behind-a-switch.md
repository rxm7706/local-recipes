---
id: 1
type: story
title: "A git remote in plain PostgreSQL tables behind a switch"
parent: epic-pyforge-governed-analytics-offer-a-git-remote-in-postgresql
covers: [GOVANL-CAP-7, GOVANL-REQ-37, GOVANL-REQ-38, GOVANL-REQ-39, GOVANL-REQ-40]
invariants: [INV-7, INV-11]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: ['231.1']
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# A git remote in plain PostgreSQL tables behind a switch

## Description

`packages/platform-pg-git-remote/` serves git smart HTTP with dulwich on the `gitstore` schema when `enable_pg_git_remote` is on, with push by owning group; off, nothing is served or created.

## Requirements

- GOVANL-REQ-37 (FR-135): WHEN enable_pg_git_remote is ON, clone and push over smart HTTP shall work against the gitstore schema. ← GOVANL-CAP-7
- GOVANL-REQ-38 (FR-136): WHEN enable_pg_git_remote is OFF, the git endpoints shall return 404. ← GOVANL-CAP-7
- GOVANL-REQ-39 (FR-137): WHEN enable_pg_git_remote is OFF, the product shall leave no gitstore object. ← GOVANL-CAP-7
- GOVANL-REQ-40 (FR-138): Each repository shall admit push only to its owning group via OIDC bearer. ← GOVANL-CAP-7

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_232_1 and flag_on"` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_232_1 and flag_off"` each exit 0: PGG-01 (Clone and push work when the switch is on); PGG-02 (Nothing exists when the switch is off); PGG-03 (A push by another group is refused); PGG-04 (A hostile repository name is rejected); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_232_1`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### PGG-01 — Clone and push work when the switch is on

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/pg_git_remote.feature` · `@story_232_1 @P1 @e2e @flag_on @estate_only`

- **Given** enable_pg_git_remote is on
- **And** a repository owned by group ds
- **When** ga-ds pushes a commit and clones it again
- **Then** the clone has the commit

### PGG-02 — Nothing exists when the switch is off

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/pg_git_remote.feature` · `@story_232_1 @P1 @integration @flag_off`

- **Given** enable_pg_git_remote is off
- **When** a client calls the git endpoint
- **Then** the response is 404
- **And** the gitstore schema has no object

### PGG-03 — A push by another group is refused

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/pg_git_remote.feature` · `@story_232_1 @P1 @security @negative @flag_on @estate_only`

- **Given** enable_pg_git_remote is on
- **And** a repository owned by group ds
- **When** ga-bi pushes to it
- **Then** the push is refused with 403

### PGG-04 — A hostile repository name is rejected

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/pg_git_remote.feature` · `@story_232_1 @P2 @security @negative @flag_on @estate_only`

- **Given** enable_pg_git_remote is on
- **When** a client asks for a repository named with SQL syntax
- **Then** the response is 400
- **And** no query runs with the name inline

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | `enable_pg_git_remote` |
| Provider | django-waffle |
| Production default | FALSE |
| Legacy (OFF) path | git endpoints return 404 and no `gitstore` object exists |
| Cleanup criteria | kept as a toggle, or removed 14 days after the operator rules Path 1 only |
| pytest, ON | `-m "story_232_1 and flag_on"`: PGG-01, PGG-03, PGG-04 |
| pytest, OFF | `-m "story_232_1 and flag_off"`: PGG-02 |
| Playwright | no browser surface, run in both states |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| ON state | `enable_pg_git_remote` on: PGG-01, PGG-03, PGG-04 |
| OFF state | `enable_pg_git_remote` off, legacy path intact: PGG-02 |
| Levels | integration: PGG-02; e2e: PGG-01; security: PGG-03, PGG-04 |
| Priorities | P1: 3; P2: 1 |
| Targets | `ci` in CI; `deployed` after a deploy (G5) |
| Identities | `ga-bi`, `ga-ds` |
| Features | `pg_git_remote.feature` |
| Playwright | none |
| Risk | medium; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target ci -m "story_232_1 and flag_on"
$RUN acceptance -- --target ci -m "story_232_1 and flag_off"
# after a deploy to the estate (G5)
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "story_232_1 and not mutating"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-offer-a-git-remote-in-postgresql/epic-pyforge-governed-analytics-offer-a-git-remote-in-postgresql.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-11`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
