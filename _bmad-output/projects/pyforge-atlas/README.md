# PyForge Station: atlas

**Status**: Active  
**Created**: 2026-08-02  
**Component**: PyForge Guild

## Overview

atlas is a Intelligence Mapper station in the PyForge factory, responsible for mapping the Python ecosystem, discovering risks, establishing the foundation for the factory.

## Structure

Planning for this station lives in the program tree (BMAD v7, steward Story 164.3):
`_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/`
holds its initiative ticket, PRD, architecture, test architecture, deferred-work ledger, epics, stories and plans.
This folder keeps the project's config and its Tier-3 output:

```
_bmad-output/projects/pyforge-atlas/
├── implementation-artifacts/       — Local-only (gitignored)
├── .bmad-config.toml             — Team config (checked in)
├── .bmad-config.user.toml        — User config (gitignored)
├── pytest.ini                      — Unit/integration test config
├── playwright.config.ts            — E2E browser automation config
└── tests/                          — Test scaffold
    ├── unit/                       — Unit tests
    ├── integration/                — Integration tests
    ├── e2e/                        — End-to-end tests
    ├── meta/                       — Meta-tests (invariants)
    ├── mocks/                      — Test mocks
    └── conftest.py                 — Shared fixtures
```

## Tiers

- **Tier 0 (Dream)**: `docs/dreams/pyforge-atlas*.md`
- **Tier 2 (Planning)**: `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/`
- **Tier 3 (Execution)**: `_bmad-output/projects/pyforge-atlas/implementation-artifacts/` (gitignored)

## Key Documents

- **Dream** (Tier 0): Vision, problem statement, success criteria
- **Spec** (Tier 2): the initiative ticket, where the v7 move folded the Spec (steward Story 164.4)
- **PRD** (Tier 2): Product requirements
- **Architecture** (Tier 2): Design specifications
- **Epics** (Tier 2): the epic folders and `tickets/tickets.toml` of the initiative
- **Stories** (Tier 2): the entries of `tickets/tickets.toml`, each with its `-plan.md`; the v6 epic breakdown is archived beside them in `archive-v6/`
- **Test Architecture** (Tier 2): Test strategy, coverage targets, fixtures
- **Story status**: each plan's `status` (the Tier-3 sprint feed in `implementation-artifacts/`, gitignored, stays a run record)

## Getting Started

1. Read the Dream (`docs/dreams/pyforge-atlas*.md`) to understand the vision
2. Review the Spec and PRD for the product contract
3. Check the Epics and Stories for implementation scope
4. Look at Test Architecture for coverage expectations
5. Run tests locally: `pixi run -e local-recipes pytest tests/`

## Testing

```bash
# Unit tests
pytest tests/unit/ -v

# Integration tests
pytest tests/integration/ -v

# E2E tests
pytest tests/e2e/ --headed

# All tests
pytest tests/ -v

# Coverage report
pytest tests/ --cov=src/pyforge_atlas --cov-report=html
```

## Next Steps

See the initiative's `tickets/` folder (`_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/`) for its epics, stories and plans.

---

**Last updated**: 2026-08-02
