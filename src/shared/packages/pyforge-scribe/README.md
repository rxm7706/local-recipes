# pyforge-scribe

General documentation (architecture, operations, how-tos): docs/MAP.md at the repository root.

Direct-capture CLI for checked-in team memory. `scribe capture` writes a
decision, ADR, or piece of project state straight into `.claude/memory/`
the moment it's made — append-only, no clobber, visible to every
teammate and every agent session from then on (fixing the duplicated
-rediscovery pain that motivated this project; see
`d43899c1cb`).

**Status:** capture, `scribe graph compile`, `scribe recall`, `scribe index`
and `scribe catalog bmad-estate` are implemented; each story's state is the ledger,
[`sprint-status-ledger.yaml`](../../../../_bmad-output/projects/pyforge-scribe/planning-artifacts/sprint-status-ledger.yaml),
and the contract is the Spec `spec-pyforge-scribe` beside it.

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
(`spec-pyforge-scribe` CAP-28). The `pyforge-scribe` environment
(`no-default-feature`) adds the heavy compile extras (`graphifyy`,
`cocoindex`, `psycopg`) and the test runner: `scribe graph compile` with an
extra, `scribe index …` and the test suite run there.

## `scribe capture`

```bash
scribe capture --type <feedback|project|reference> --text "<raw text>"
```

Writes a new file under `.claude/memory/<type>/` (frontmatter
`name`/`description`/`metadata.type`, matching the CURRENT live
auto-memory schema — see `.claude/memory/README.md`) and appends one
index line under `## Entries` in a hub, `.claude/memory/hubs/<name>.md`
(`--hub <name>`, default the record type's own hub); `.claude/memory/MEMORY.md`,
which lists the hubs, is never written. A slug collision appends a
numeric suffix rather than overwriting the original. No network calls;
no file outside `.claude/memory/` is ever touched.

`scribe graph compile [--nightly]` rebuilds the compiled graph, and
`scribe recall <query>` answers from it with a `[source: …]` citation or
says `no grounded answer found` (Epic 2).
