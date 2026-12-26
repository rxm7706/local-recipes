# PyForge station: scribe

Scribe is the PyForge station for team memory, the knowledge graph and recall (`scribe capture`, `graph`, `recall`).

This folder holds the project's BMAD config and its execution output:

```
_bmad-output/projects/pyforge-scribe/
├── .bmad-config.toml               team config, tracked
├── .bmad-config.user.toml          user config, gitignored
└── implementation-artifacts/       Tier 3 output, gitignored
```

| What | Where |
|---|---|
| Dream (Tier 0) | `docs/dreams/pyforge-scribe.md` |
| Spec (Tier 2) | `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md`, the initiative ticket |
| Decision record | `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md` |
| PRD, architecture, test architecture | the same initiative folder |
| Epics, Stories and plans | `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/`; a Story's status is in its plan or result file |
| Deferred work | `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/deferred-work-ledger.md` |
| Package and its tests | `src/shared/packages/pyforge-scribe/` |

Run the station's two suites from the repository root:

```bash
pixi run -e pyforge-scribe pyforge-scribe-test
pixi run -e pyforge-scribe pyforge-scribe-live-test
```
