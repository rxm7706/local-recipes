# pyforge-scribe

General documentation (architecture, operations, how-tos): docs/MAP.md at the repository root.

Direct-capture CLI for checked-in team memory. `scribe capture` writes a
decision, ADR, or piece of project state straight into `.agents/memory/`
the moment it's made — append-only, no clobber, visible to every
teammate and every agent session from then on (fixing the duplicated
-rediscovery pain that motivated this project; see
`d43899c1cb`).

**Status:** capture, `scribe graph compile`, `scribe recall`, `scribe index`
and `scribe catalog bmad-estate` are implemented. Since BMAD v7 each story's
state is the `status` of its plan, or of its result file where it has no plan,
in scribe's initiative of the program store, where the Spec `spec-pyforge-scribe`
lives too; `pyforge.core.planning_store` finds it.

The durable graph store (`GraphSchemaMissing`, re-exported from `pyforge.scribe`)
needs Liquibase to have applied the `scribe_schema` changesets. Until that
migration role has run, constructing the PostgreSQL store raises
`GraphSchemaMissing` instead of a raw database error.

## Develop

Run from the repository root (the parent pixi workspace):

```bash
pixi run -e pyforge-guild scribe capture --type project --text "..."
pixi run -e pyforge-guild scribe recall "why did we pin typer"
pixi run -e pyforge-scribe scribe graph compile
pixi run -e pyforge-scribe pyforge-scribe-test  # the package half of the test suite
pixi run -e pyforge-scribe pyforge-scribe-live-test  # the live-tree half
```

`scribe capture` and `scribe recall` run from the session default
environment, `pyforge-guild`, which carries the core package
(SCRIBE-CAP-28). The `pyforge-scribe` environment
(`no-default-feature`) adds the heavy compile extras (`graphifyy`,
`cocoindex`, `psycopg`) and the test runner: `scribe graph compile` with an
extra, `scribe index …` and the test suite run there.

## `scribe capture`

```bash
scribe capture --type <feedback|project|reference> --text "<raw text>" [--description "<rule>"] [--hub NAME] [--enforcement "<tier> — <enforcer>"]
```

Writes a new file under `.agents/memory/<type>/` (frontmatter
`name`/`description`/`metadata.type`, matching the CURRENT live
auto-memory schema — see `.agents/memory/README.md`). WHILE
`pyforge.scribe.gate.bmad_estate` is on, a capture writes only that new
record and `scribe hub <name>` derives the listing; WHILE the flag is off,
capture still appends one index line under `## Entries` in the hub
(`--hub <name>`, default the record type's own hub). `.agents/memory/MEMORY.md`,
which lists the hubs, is never written. A slug collision appends a
numeric suffix rather than overwriting the original. No network calls;
no file outside `.agents/memory/` is ever touched.

`scribe graph compile [--nightly]` rebuilds the compiled graph, and
`scribe recall <query>` answers from it with a `[source: …]` citation or
says `no grounded answer found` (Epic 2). The compile reads the planning store
as the BMAD v7 ticket tree (Story 44.1): every initiative
`pyforge.core.planning_store` names, the guild's among them, and in each one the
memlogs, each epic's retrospective, the initiative ticket while it is not `done`
or `dropped`, each plan whose `status` is `ready-for-dev`, `in-progress`,
`in-review` or `built`, one node for each `## <PREFIX>-CAP-n` section of an open
initiative's `capabilities-` companion (Story 45.4: where each capability's
`Success:` text lives, so a recall finds it), and one pointer each for each epic
ticket and the main file of each `brief-`, `prd-` and `architecture-` run folder
and for the ticket index (the numbered parts of one pointer, `part:<n>/<total>`,
when its titles pass the pointer bound, Story 44.12).
It builds no path to the store itself, and its walks skip `archive-v6/`.
