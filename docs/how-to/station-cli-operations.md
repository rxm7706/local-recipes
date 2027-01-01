---
sources:
  - src/shared/packages/pyforge-core/src/pyforge/core/dispatch.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py
  - src/shared/packages/pyforge-steward/tests/unit/test_cli.py
  - src/shared/packages/pyforge-scribe/src/pyforge/scribe/cli.py
  - src/shared/packages/pyforge-mason/src/pyforge/mason/cli.py
verified: 2027-01-01
---

# Station CLI Operations

Every station in the PyForge Estate is accessed via a unified CLI adapter rather than invoking station packages directly. The host never imports `pyforge.*` logic for execution; everything routes through the CLI.

## The Unified Command Grammar

The basic structure of a PyForge CLI command is:
```bash
pyforge <station> <noun> <verb> [options]
```

`pyforge` (`src/shared/packages/pyforge-core/src/pyforge/core/dispatch.py`) is dispatch only: it maps the station token to that distribution's own console script (`steward`, `marshal`, `scribe`, `doctor`, …) and forwards the remaining arguments. Calling the station script directly (`steward workspace start …`) is the same command. One token is not a station: `pyforge context …` forwards to `marshal context …`.

Run station commands from the `pyforge-guild` environment — the session default for every agent and harness. It carries all eight stations, `pyforge --help` lists them, and atlas there is its front alone, without its pipeline engine (the `kedro` extra): `pyforge atlas --help` and the bare listing answer in the Guild env, and a verb runs in `-e pyforge-atlas` when that environment is installed, saying so in one line on stderr; otherwise it exits with the `pixi run -e pyforge-atlas …` command to use instead. The kill switch `pyforge.marshal.front_door_rerun` turns the re-run off. Recipe work runs in `-e cfe`, the recipe-factory environment, which carries `doctor`, `marshal` and `mason` but not `steward`, `scribe` or `herald`. The `local-recipes` environment is the operator's personal lab: nothing the estate runs uses it.

### Example: Invoking the Steward
The Steward station handles workspace provisioning and credential lifecycle. To start a new scratch workspace:
```bash
pixi run -e pyforge-guild pyforge steward workspace start <slug>
```

To list known credential identities (never a secret value):
```bash
pixi run -e pyforge-guild pyforge steward keys list
```

## Discovering Capabilities

Each station defines its own duties (subcommands). To see what a station can do, run its root help command:

```bash
pixi run -e pyforge-guild pyforge <station> --help        # any of the eight stations
```

For example, `pixi run -e pyforge-guild pyforge mason --help` lists `recipe` (new / validate / build / diagnose / optimize / scan / submit / update, wrapping `conda-forge-expert`), `package`, `environment` and `self-check` (Mason's own diagnosis; `doctor` is the fleet doctor station's name).

Herald's record-keeping commands have their own pages: [How to record progress, claims and notices with Herald](record-progress-claims-and-notices-with-herald.md), [How to troubleshoot them](troubleshoot-herald-moments.md), [Herald's Four Moments](../explanation/herald-four-moments.md), [Herald web dashboard](../reference/herald-web-dashboard.md) and [Herald webhook endpoint](../reference/herald-webhook-endpoint.md).

## Scribe Data Recall

The Scribe station maintains team memory (`.agents/memory/`) and its compiled knowledge graph. It is frequently accessed by developers and agents to recall context. Since scribe Story 19.2 the core `scribe` package is in `pyforge-guild`, so capture and recall run from the session default; only `scribe graph compile` with its heavy extras (graphifyy, cocoindex, psycopg) needs `-e pyforge-scribe`.

To retrieve a team decision or fact (the answer always carries a resolvable citation, or reports no grounded coverage — it never invents one):
```bash
pixi run -e pyforge-guild scribe recall "<query>" --mode planning
```
*(`--mode` names a candidate bag: `planning` (docs + memlogs), `memory`, or `code`; `--scope pyforge-<station>` restricts to that station's initiative in the planning store; `--kind` is the finer-grained alternative, exclusive with `--mode`.)*

To record a decision:
```bash
pixi run -e pyforge-guild scribe capture --type <feedback|project|reference> --text "..." --description "<the rule>" [--hub <name>] [--enforcement "<tier> — <enforcer>"]
```

`--description` is optional, but without it the hub line is the start of `--text`; pass it every time. A feedback record ends with an `Enforcement: <detector|hook|prose> — <enforcer>` line: pass `--enforcement` when a check or a session-hook denial row enforces the rule; without it capture writes `Enforcement: prose — <the description>`. WHILE `pyforge.scribe.gate.bmad_estate` is on, a capture writes only the new record. Open a hub with `pixi run -e pyforge-guild scribe hub <name>`; the listing is derived from the records.

## Adding New CLI Duties

If you are a developer adding a new capability to a station:
1. Implement the logic in `src/shared/packages/pyforge-<station>/src/pyforge/<station>/`.
2. Register the duty in that package's `cli.py` (for marshal, the `cli/` package).
3. Update the station's own CLI tests — steward's `tests/unit/test_cli.py`, for instance, asserts the exact `DUTIES` tuple, so a new duty that is not added there fails CI.
