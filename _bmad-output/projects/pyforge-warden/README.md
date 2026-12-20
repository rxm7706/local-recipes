# PyForge Station: warden

**Status**: Active  
**Created**: 2026-08-02  
**Component**: PyForge Guild

## Overview

warden is the **compliance & security** station in the PyForge factory,
responsible for the unified Python/Conda/Pixi dependency-hygiene and
vulnerability gate (`deptry` + `osv-scanner`) — one schema-validated
`ComplianceReport` and a strict CI exit-code gate.

## Structure

Planning for this station lives in the program tree (BMAD v7, steward Story 164.3):
`_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/`
holds its initiative ticket, PRD, architecture, test architecture, deferred-work ledger, epics, stories and plans.
This folder keeps the project's config and its Tier-3 output:

```
_bmad-output/projects/pyforge-warden/
├── implementation-artifacts/       — Local-only (gitignored)
├── .bmad-config.toml                — Team config (checked in)
└── .bmad-config.user.toml           — User config (gitignored)
```

Real unit/integration/conformance tests live at `src/shared/packages/pyforge-warden/tests/`,
not in this folder — this project has no `pytest.ini`, `playwright.config.ts`,
or `tests/` of its own.

## Tiers

- **Tier 0 (Dream)**: `docs/dreams/pyforge-warden*.md`
- **Tier 2 (Planning)**: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/`
- **Tier 3 (Execution)**: `_bmad-output/projects/pyforge-warden/implementation-artifacts/` (gitignored)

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

1. Read the Dream (`docs/dreams/pyforge-warden*.md`) to understand the vision
2. Review the Spec and PRD for the product contract
3. Check the Epics and Stories for implementation scope
4. Look at Test Architecture for coverage expectations
5. Run the real test suite: `pixi run -e local-recipes pytest src/shared/packages/pyforge-warden/tests/`

## Testing

```bash
pixi run -e local-recipes pytest src/shared/packages/pyforge-warden/tests/ -v
```

See `src/shared/packages/pyforge-warden/README.md` for the full test/coverage setup.

## Next Steps

See the initiative's `tickets/` folder (`_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/`) for its epics, stories and plans.

---

**Last updated**: 2026-08-02
