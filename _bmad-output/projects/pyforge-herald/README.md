# PyForge station: herald

Herald is the PyForge station for derived docs, decks and the docs site (`herald`).

This folder holds the project's BMAD config and its execution output:

```
_bmad-output/projects/pyforge-herald/
├── .bmad-config.toml               team config, tracked
├── .bmad-config.user.toml          user config, gitignored
└── implementation-artifacts/       Tier 3 output, gitignored
```

| What | Where |
|---|---|
| Dream (Tier 0) | `docs/dreams/pyforge-herald.md` |
| Spec (Tier 2) | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md`, the initiative ticket |
| Decision record | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md` |
| PRD, architecture, test architecture | the same initiative folder |
| Epics, Stories and plans | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/`; a Story's status is in its plan or result file |
| Deferred work | `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/deferred-work-ledger.md` |
| Package and its tests | `src/shared/packages/pyforge-herald/` |

Run the station's two suites from the repository root:

```bash
pixi run -e pyforge-herald pyforge-herald-test
pixi run -e pyforge-herald pyforge-herald-live-test
```
