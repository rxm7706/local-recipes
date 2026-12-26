# Narration script — PyForge Atlas

> Extracted from the speaker notes (`data-speaker-notes`) of the slide prototype `project/PyForge Atlas.dc.html`; edit the notes there and re-extract with the deck, never this file. One scene per slide.

## Scene 01 — Cover

One line: Atlas is the intelligence layer of the conda-forge packaging factory — declarative Kedro dataflow over DuckDB and Parquet, scheduled by Dagster, small and pure enough that an agent workforce maintains it.

## Scene 02 — Act I — The map nobody could redraw

Act I frames the problem and the model: what a procedural orchestrator costs, and the declared dataflow Atlas is.

## Scene 03 — The problem

The conda_forge_atlas orchestrator ships real signal, but the cost is chronic: agents cannot safely extend a procedural monolith. Agent-maintainability, not speed, is the load-bearing reason Atlas is a DAG.

## Scene 04 — Monolith and DAG

Same factory, two shapes: pipes-and-filters over a declared Data Catalog. Pure nodes, catalog-owned IO, per-node timeouts. Each concern sits in exactly one layer.

## Scene 05 — The pipelines

The pipelines an agent can trigger over MCP, and the ones the CLI runs alone. The producer owns the dataset: no two pipelines write one artifact, and a new signal joins a pipeline, never an ad-hoc path.

## Scene 06 — Act II — The cast

Act II: the stations Atlas measures for, and the people and agents who reach it. Atlas measures; Warden judges; Mason builds; Marshal runs the line.

## Scene 07 — The Guild

Every station renders its own verdict: the hand that builds is never the gate that judges. Atlas measures and proposes; Warden judges; Mason builds; Doctor screens; Marshal runs the line; Herald, Scribe and Steward tell, remember and host.

## Scene 08 — Who reaches Atlas how

Personas reach Atlas through the grammar and the MCP face only. No one freelances the filesystem, no agent sets the credentialed opt-in, and a snapshot never stands in for the live re-verify.

## Scene 09 — Act III — Running the line

Act III: the mechanics in time. How a new signal enters, how every entry point rides the same machinery, what runs unattended, and how a discovery becomes a recipe.

## Scene 10 — Add the next signal without hand-wiring

The load-bearing journey. Declare the datasets, write the pure node, contract it, pin its failure mode; everything else is inherited. Basilisk, velocity, readiness and the discovery engine all ride in this way.

## Scene 11 — One execution plane

A scheduled tick, a sensor event, an MCP trigger and a CLI run execute the identical named pipeline with identical machinery. Admission comes first: one lock per output dataset, so two writers never interleave.

## Scene 12 — The autonomy gradient

Gates are fixtures, never credentials, and never weakened. The loop-drivable share rises by making the harness hold, never by demoting an attended event to unattended.

## Scene 13 — The relay

The factory should not wait for requests. Discovery senses, classifies and re-verifies; Doctor's screen gates; one structured record reaches Mason. Atlas proposes, never authors, never auto-submits.

## Scene 14 — Act IV — The product

Act IV: what Atlas is today. The CLI and MCP face, which surface answers which question, and the gates and exit convention that hold it.

## Scene 15 — The surface

The CLI is Kedro's own command group, its verbs read at runtime. The MCP face is thin tools over the session and catalog, one run trigger per agent-triggerable pipeline, plus supervised runs on the platform host. A meta-test keeps the two faces in parity.

## Scene 16 — Which surface, when

Metric logic lives once, in the Boring Semantic Layer. Every read surface translates through it. Pick the door by the question, not by habit.

## Scene 17 — The gates and the exit convention

One frozen exit projection everywhere Atlas exits, the three degradation markers, and the fixture gates that hold the station. Each gate refuses something by design.

## Scene 18 — Act V — Who it serves, where it runs

Act V: the value each leader gets, how Atlas runs offline and in the enterprise, and the seams to its neighbours.

## Scene 19 — What each leader gets

The operator watches runs instead of tailing them; Mason gets a reasoned proposal; Warden gets signals, not a second verdict; Steward gets a plane with one writer; Marshal gets stories a loop can drive.

## Scene 20 — Enterprise and air-gap

Enterprise routing is declarative: override points substitute a mirror without a code change, and credentials attach to their own host only. A live fetch is a flag, read per environment; production keeps every live source off.

## Scene 21 — The PyForge family

Atlas provides the data; Warden uses it. Atlas's policy gate imports Warden's report schema through the optional gate extra, a code edge that points one way: Warden never imports Atlas, and both install and run alone. Scribe's graph store on the query plane imports Atlas's DuckDB writer for its writes.

## Scene 22 — Act VI — The road ahead

Act VI: now, next and later, then the creed. The road is scoped honestly: blocked work named as blocked, attended events named, nothing promised that cannot be benchmarked.

## Scene 23 — Now · next · later

Now: the plane, the faces and the boards run, and the kill switches on the older runtime capabilities retire on their cleanup date. Next: nothing is queued; the one recorded run, the estate source producer and the NFR citations are blocked until the operator moves them, and the attended events wait on an operator. Later: the conda_forge_atlas orchestrator retires on signed parity, B rebuilds Atlas from its foundry seed with A as oracle, and a new ecosystem arrives as a pipeline plus a module.

## Scene 24 — Close

Close: the deliverable is not speed — the cold rebuild is network-bound. It is a DAG an autonomous agent can extend without hand-wiring a single checkpoint.
