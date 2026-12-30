---
title: Scribe — the inward voice
type: dream
owner: scribe
status: specified
---

> **One chain** (2026-09-17). This is the station Dream. 16 satellite Dreams archived in place; CAPs live on `spec-pyforge-scribe`.

# Scribe — capture the decision, keep the graph, answer from memory

## The Dream

The Chronicler's dream: **what the team knows, every agent and every session
knows.** Where Herald tells the world, Scribe tells the team — every decision,
rejected tradeoff, and 3am runbook captured as it happens, curated so it stays
true, compiled into a knowledge graph, and answerable on demand. Adopted
2026-07-23 when the ownership audit found the knowledge station unowned — the
exact disease [[sentinel]] diagnosed in 2026-04: *knowledge is lossy; the
graph is there; nobody writes it down.*

## What it owns

- **Team memory** — the shared, version-controlled `.agents/memory/` layer and
  the `scribe capture` / `scribe capture --promote` workflow that fills it.
  [[team-memory]]'s own Dream (its Spec: MEM-1 committed-not-personal, MEM-2
  scoped recall, MEM-3 entries-carry-provenance) and the legacy 10-story
  `claude-team-memory` spec it pointed to are both fully folded into this
  Dream and `spec-pyforge-scribe` — there is no separate team-memory scope
  left to track outside this file.
- **[[sentinel]]'s unbuilt core** — the team knowledge graph, compiled nightly
  from the tools the team already uses (git history, memlogs, retros,
  CHANGELOGs, `docs/dreams/`) and queryable via `scribe recall`. This is Wave
  2 and has not started.
- Curation surfaces Scribe is scoped to grow into once the graph exists: the
  Dreams index, doc/ADR hygiene, wikis (the atlas Wave-H Karpathy wiki +
  agno crews are Scribe-station machinery), the library catalog's freshness.

## What it looks like when real

- `scribe capture` records a decision the moment it happens, straight into
  `.agents/memory/`; `scribe capture --promote` scans a contributor's
  personal auto-memory, proposes which entries are team-relevant ("would a
  day-1 contributor benefit from this rule?"), rewrites them in team voice,
  and never silently promotes — every promotion is proposed, then confirmed.
- Recall is scoped, not a dump: a session asks `scribe recall "why did we
  drop Kùzu?"` and gets one grounded, cited answer, not the whole store — the
  same answer for any operator or concurrent agent worktree, since the
  compiled graph is the single shared source, never per-session state.
- Nothing is fabricated: every `recall` response carries a citation
  resolvable to a real file or commit, or an explicit "no grounded answer
  found." A superseding capture invalidates a prior record rather than
  deleting it, so history survives — every graph node traces back to the
  source file or commit that produced it, and a stale entry stays visibly,
  not silently, stale.
- Air-gapped by construction: capture, compile, and recall make zero
  outbound network calls by default.

## What is real

*Corrected 2026-09-09 (fleet readiness pass). The superseded 2026-07-25 reading
was: "Epic 1 … is three of five stories done … Epic 2 (Knowledge Graph — Compile &
Recall) … is untouched: all four stories backlog. **Three of nine stories complete
overall.**" Every clause of it is false — the station shipped 19/19 stories
across seven epics while that paragraph stood.*

Shipped at `src/shared/packages/pyforge-scribe/` (CLI `scribe`, module
`pyforge.scribe`, ~3,700 lines across 17 modules). All seven epics are `done`
— 19 of 19 stories:

- **Epic 1 — team memory.** `scribe capture` writes `.agents/memory/<type>/*.md`;
  `--promote` runs the proposal-then-confirm flow with team-voice rewrite and
  pointer-stub write-back. Live in this repo: team entries across `feedback/`,
  `project/` and `reference/`, indexed by `MEMORY.md` and `@import`-ed from
  root `CLAUDE.md`.
- **Epic 2 — the knowledge graph.** `GraphStore` is a real `typing.Protocol`
  port (`graph_store.py:59`) with a flat-file v1 adapter, bi-temporal
  supersession (`invalidate_edge`, never deletion), and `scribe recall`
  returning cited answers or an explicit "no grounded answer found".
- **Epic 3 — the transcript surface.** `transcripts.py` (506 lines) mines a
  user's own raw `.jsonl` sessions for un-curated decisions and feeds them to
  the same promote gate; the same scan joins compile as a sixth named surface.
  See [[scribe-mines-raw-session-transcripts]].
- **Epic 4 — plugin registration.** `GraphStore` is a `pyforge.core.hooks`
  CAP-18 plugin; three drivers now sit behind the one port (flat-file/`scribe`,
  PostgreSQL+pgvector/`steward`, query-plane/`atlas`).
- **Epics 5-7** — the SKF skill + persona, the first portal slice (`recall`),
  the graphify and cocoindex ingest extras, a graph-node staleness flag, and
  three scribe-wielded docs skills.

Spec: `spec-pyforge-scribe` (CAP-1..CAP-4, AD-1..AD-9). `.agents/memory/` is
live in this repo — `feedback/`, `project/`, `reference/` subdirectories, a
`MEMORY.md` index, a `README.md` documenting the schema.

**Not yet true:** nothing runs the compile on a schedule. `graph compile
--nightly` is unattended-safe, but the documented trigger is "an opt-in
operator crontab entry" (`cli.py:290-291`, `docs/cli-runbooks.md:89-103`) that
is not installed — `.claude/data/pyforge-scribe/graph.json` was last written
2026-08-27. And `--semantic` recall (`cli.py:316-320`) is opt-in, off by
default, and ranks over a 7-entry synonym map; that is carried as steward
Story 49.7 (Unifying CAP-14), not re-minted here.

## 2026-09-25 — The local Postgres cluster starts from any worktree

Found while landing PR #1605 from `local-recipes-wt-unifying-strategy-dream-seeds-2026-09-25`:
`pixi run -e pyforge-scribe-pg scribe-pg-up` initialised the cluster, then PostgreSQL refused to
start — "could not create any Unix-domain sockets" — because `scripts/scribe_pg.py` passes
`-k <checkout>/var/scribe-pg` and that socket path exceeds the ~107-byte limit. Every long-named
worktree hits it; the 18 durable-GraphStore tests then fail loudly, by design, and `pr-preflight`
is red for a reason that has nothing to do with the change. The workaround was to start the
primary checkout's cluster and let the tests reach it over TCP.

The Dream: the socket directory is short and per-user (`SCRIBE_PG_SOCKET_DIR`, else
`$XDG_RUNTIME_DIR/scribe-pg`, else `/tmp/scribe-pg-<uid>`), the data directory stays under the
checkout's gitignored `var/scribe-pg/`, and `scribe-pg-up` succeeds from any checkout the estate
creates. Port 5433, the DSN the tests hard-code, and the no-container rule do not change.
`bmad-spec` mints **CAP-31**; Epic 22 / Story 22.1.

## 2026-09-26 — The instruction surface loads once, and says what runs it

Found landing Story 21.1 (PR #1621). Claude Code runs with
`instructionFiles=claude-md-and-agents-md`, so `AGENTS.md` and `CLAUDE.md` both load every
session, and `skf-export-skill` writes its 54-line managed block into both: `_bmad/skf/config.yaml`
lists `ides: [claude-code, other]`, and `claude-code` maps to `CLAUDE.md`. Every session pays for
the block twice. The same pass wrote a false line into `AGENTS.md`: that neither `detectors-ci`
nor `pr-preflight` runs `governance-currency`. Both run it, because `scripts/detectors.py`
discovers `scripts/governance_currency_check.py` by its `*_check.py` glob as `scope=repo`.

The Dream: the SKF block lives in `AGENTS.md` only (`ides: [other]`; snippet paths stay
`.claude/skills/` through `snippet_skill_root_override`), and `CLAUDE.md` carries no SKF markers,
so the next export finds no orphan to ask about. `AGENTS.md` says where `governance-currency`
runs. Both sit under **CAP-27** (one file carries the contract); no new CAP. Story 21.2 corrects
the line; Epic 23 / Story 23.1 moves the block.

## 2026-09-29 — Every session knows the BMAD estate it stands on

Found by the 2026-09-12 research pass (`_bmad-output/projects/pyforge-steward/planning-artifacts/research/technical-bmad-suite-lifecycle-agent-knowledge-surface-research-2026-09-12.md`)
and re-verified at `bd1a03dc` on 2026-09-29. The estate already writes down almost everything
about the BMAD Method it runs on: the installed core and modules (`_bmad/_config/manifest.yaml`),
the 127-directory skill catalog with a `description:` on every `SKILL.md`, the phase and sequence
table BMAD ships (`_bmad/_config/bmad-help.csv`), the 13 bmad-suite members and their install
classes (`recipes/bmad-suite/suite-members.yaml`, steward's adoption register), the release
cadence, and the Marshal↔bmad-loop harness contract. What a session actually gets is one pointer
line to the adoption register and, under pitfalls, the shim and config traps. Nothing agent-facing
states the installed core version; the suite verbs (`steward suite pipeline-truth` / `advance`,
`provision --module`, `upgrade bmad-core`), the cadence and the metapackage appear in no
instruction file; upstream stopped publishing `llms-full.txt` at 6.12.0, so the only
machine-readable upstream snapshot in the tree is the 6.11-era file; and the same version numbers
disagree across the register, a Spec header and `pixi.toml` because they are hand-carried in
four places. The 2026-09-26 fold (CAP-27) closed the load-path half of the gap — `CLAUDE.md`
now imports `AGENTS.md` — and left the knowledge half open.

The Dream: **one derived picture of the BMAD estate, never hand-written.** A generated
`docs/reference/bmad-estate-llms-full.md` — the shape `library-llms-full.md` already proved,
with its own drift detector — rendered from the sources above, so an agent opening this repo
reads the installed core, every skill by family, the suite roster with wielder and provisioning
path, the cadence and the harness range from one file that a detector keeps current. Each
instruction file points at it once. The library catalog's freshness is already this station's
curation surface (§ *What it owns*), so the estate catalog is Scribe's too; Steward stays the
owner of the facts (the register, `pipeline-truth`), Doctor of any ambient verdict on them.
`bmad-spec` mints the CAP on this station's Spec; Epic 24 carries the three stories.

## Realization log

- **2026-07-23** — Seeded when the crew grew 6 → 8 (Scribe + Steward adopted; `3a50eebfc9`).
- **2026-07-25** — `spec-pyforge-scribe` derived under pyforge-scribe (`83ee5527c0`); it now reads
  `shipped`. The legacy `docs/specs/claude-team-memory.md` intake was superseded into this chain the
  same day.
- **2026-08-08** — Status flipped to `realized` in the stale-status hygiene pass (`bfa9fd688d`); the
  station's planning chain is complete — read `sprint-status-ledger.yaml` under pyforge-scribe or
  `fleet-picture` for what, if anything, is left.
- **2026-09-09 (fleet readiness pass — body re-grounded, status held)** — § *What is real* was
  frozen at the 2026-07-25 chain derivation ("three of nine stories complete overall", "Epic 2 …
  untouched") while the station shipped 19/19 stories across seven epics; rewritten above with
  the superseded wording quoted. **Status held at `realized`** — capture, compile, recall and
  the transcript scan all execute, and `.claude/data/pyforge-scribe/` holds a real 1.67 MB
  `graph.json` plus a real transcript-scan cache. Two honest gaps recorded rather than papered
  over: (1) **no scheduled compile is installed anywhere** — the "nightly" trigger is a
  hand-installed crontab line and the graph is 13 days stale, so the Spec's own signal ("nightly
  compile completes unattended across at least 4 consecutive scheduled runs") is unverifiable;
  vessel is scribe **Epic 8**, minted this date (fleet-readiness decision batch 2026-09-09, row
  C6). (2) "Semantic recall" is a 32-dim SHA-256 hash embedding over a 7-entry hardcoded synonym
  map, opt-in and off by default (`embeddings.py:14,24-32`; `recall.py:94`) — carried as steward
  Story 49.7 (Unifying CAP-14) under the Charter's outcome/mechanism rule, not re-minted as a
  scribe capability. Also closed this date on `spec-pyforge-scribe`'s memlog: the ADR-numbering
  question (kept Scribe's own vocabulary; the read-a-target-repo's-`docs/adr/` half split off as
  deferred work), and the two remaining body questions, both answered in code.
- **2026-09-20 (evening) — The managed instruction block carries no aspiration.** Found at the
  bmad-project-context refresh closing the fleet consistency pass: two `TODO:` lines had stood in
  `AGENTS.md`'s `bmad:context` block since 2026-09-04 (a commit-msg hook; repo-level ruff/mypy tasks),
  never minted as a Story, so nothing ever scheduled them — exactly the "aspirational state" the
  skill's own best-practices exclude ("describe what is; intent belongs in specs"). Steward now owns
  the two capabilities (CAP-153 / CAP-154, Epic 66); scribe owns the guard: the instruction-surface
  parity meta-test (CAP-27) reds a `TODO:` / `FIXME:` / "not yet landed" inside the managed block, so a
  decision that has no Story cannot hide as a line agents pay for every session. Kinships:
  `spec-pyforge-scribe` CAP-30 → Epic 20; steward CAP-154 retires the two lines it guards.
- **2026-09-20 — Claude Code reads `AGENTS.md` natively now; the surface must be version-aware,
  not version-dependent.** Operator ask 09:35Z after Claude Code 2.1.277 (2026-09-18) shipped
  a built-in `agents-md` mod (research: the mod's README and source in `anthropics/claude-code
  mods/agents-md`, and the strings in our own installed 2.1.278 binary). Facts that matter: four
  modes via the `instructionFiles` option (`/config` → "Project instructions"); the default
  `claude-md-or-agents-md` *stays out of any project that has a `CLAUDE.md`* — so in this repo the
  mod does nothing today and `AGENTS.md` still arrives only through `CLAUDE.md`'s bare
  `@AGENTS.md` import; `claude-md-and-agents-md` loads every `AGENTS.md` beside `CLAUDE.md`,
  deduped by path then content (an `@`-imported file is never loaded twice) and attaches *nested*
  `AGENTS.md` files on `Read` — which is the only way the atlas child
  `src/shared/packages/pyforge-atlas/AGENTS.md` ever reaches Claude Code; the option lives in
  user settings / `--settings` / managed settings, never the project's `.claude/settings.json`;
  unavailable on Bedrock / Vertex / Foundry. So: keep the import as the floor (older versions
  and the enterprise runtimes), pin the mode for the Claude runtimes we drive (operators' user
  settings; marshal's dispatch launch — that half is marshal's, Story 46.11), state the
  version/mode in the harness table, collapse the one duplication the parity test missed
  (`CLAUDE.md` "Behavioral Guidelines" vs `AGENTS.md` "Behavioural guidelines" — same five
  principles, different spelling), and give the operator a currency signal when the runtime is
  below 2.1.277 or the mode is not the pinned one. → CAP-29 / Story 19.3 (Epic 19 stays `done`;
  the story sits beneath it — a done key never moves).
- **2026-09-19 — Scribe serves every harness (seeded at the review of PR #1513, a parallel
  session's AGENTS.md / GEMINI.md governance PR).** "What the team knows, every agent and every
  session knows" was true for one harness: Claude Code imports `.claude/memory/MEMORY.md`, and
  nothing else did. The research that decided the shape —
  `planning-artifacts/research/multi-harness-instruction-surface-2026-09-19.md` (every harness's
  live docs checked that day: Claude Code, Cursor, Gemini CLI / Antigravity, Copilot cloud agent +
  CLI, Devin, Codex, BMAD-METHOD) — found: (1) **Claude Code never loads `AGENTS.md` here** — a
  `CLAUDE.md` exists and does not import it, so the verified `bmad:context` block bound every
  harness except the one doing most of the work (four PRs that day carry the attribution trailers
  it forbids); BMAD's own `bmad-project-context` prescribes the one-line `@AGENTS.md` import.
  (2) Copilot's coding agent and Devin's Knowledge ingest `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`
  and every `.mdc` at once, so **copying a manual into each tool file multiplies and contradicts**;
  Cursor / Codex / Jules / Devin / Copilot read `AGENTS.md` natively, Gemini needs
  `.gemini/settings.json` `context.fileName`, VS Code chat needs `chat.useAgentsMdFile`. (3) The
  PR pointed every harness at five memory files that exist only in one operator's Claude auto-memory
  (`~/.claude/projects/…`), not in `.claude/memory/` — the promotion path is `scribe capture`.
  Decomposed the same day as **`spec-pyforge-scribe` CAP-27 / Epic 19 / Story 19.1** (operator
  rulings: point, don't copy; import + no trailers; direct-capture the team-relevant notes; full
  chain). Seeded, not decomposed — each a later `bmad-spec` pass: (4) the root `AGENTS.md` (402
  lines) and `CLAUDE.md` (357) shrink to the < 200-line / "expensive to rediscover" bar with a
  nested `AGENTS.md` per station package (atlas is the exemplar) and path-scoped rules; (5) the
  skill tree (`.claude/skills/`, 76 BMAD + 7 SKF) is exposed on the Agent Skills neutral path so
  Cursor, Codex, Gemini, Copilot and Antigravity discover the same skills; (6) the transcript scanner
  (CAP-17/18) ingests Cursor / Gemini / Copilot / Devin session logs, not only
  `~/.claude/projects/**`; (7) `scribe recall` is reachable from the Guild env or the station MCP
  so a 59-minute Copilot session or a Cursor Cloud agent can ask it (PRD FR-13 "any session, any
  operator" → "any harness") — *the Guild-env half decomposed the same day as CAP-28 / Story 19.2 on
  the operator's ruling ("shouldn't we fix this"); the MCP half stays seeded*; (8) the pointer files join `governance-currency`'s governed documents
  (marshal-owned script); (9) a per-spec surface-baseline file so parallel lanes stop colliding on
  `scripts/.spec-surface-baseline.json` (doctor/marshal-owned). (10) Devin Playbooks / MultiDevin and
  Copilot custom agents (`.github/agents/*.agent.md`) are first-class analogues of marshal dispatch
  and the SKF personas the estate does not use yet — an opportunity for Herald/Marshal, recorded here
  because Scribe owns the instruction surface they would read. Devin's own docs (checked 2026-09-19):
  it reads `AGENTS.md` before coding and its Knowledge ingests `AGENTS.md`, `CLAUDE.md`, `.mdc` rules
  and `.claude/skills/**/SKILL.md`; Playbooks and Repo Setup (the `pixi install -e pyforge-guild`
  snapshot) are **app-side, not repo files** — an operator with a Devin seat must create them; no
  Devin session was available to verify any of this live. Microsoft Copilot (M365 / Copilot Studio)
  reads no repo files at all — BMAD reaches it only through a declarative agent with a knowledge
  source (the *Run-BMad-in-Microsoft-Copilot* intake gist); out of scope for file discovery.
  **Live-verified today: Claude Code only** (a fresh `claude -p` in the PR worktree quoted the
  verified block through `@AGENTS.md`; the same prompt on `main` answered NOT LOADED).
  (11) **The operator inbox is a machine-tracked surface, not a chat message.** The same day's
  closeout found six asks that existed only in one agent's auto-memory and the conversation
  (stale loop runs to retire, a stash/worktree purge, a live sync proof, cross-harness
  verification, a quota cap, a token) plus four older leftovers nobody had written down (a
  poisoned story key, a dead MCP path, an unanchored `.gitignore` rule, seventeen merged
  worktrees). Today `deferred_work_intake.py` ingests only a story spec's `deferred:` list, and
  `fleet-picture` surfaces only what a detector can compute. Target: (a) story specs and
  session hand-offs carry a `needs_operator:` list that the same intake turns into DW rows
  with `status: awaiting-operator` (owner: marshal — the intake script); (b) a doctor source
  `operator-inbox` lists every `awaiting-operator` row and every team-memory
  `operator-inbox-*` entry with its age in `fleet-picture` ATTENTION, never silently ageing out
  (owner: doctor); (c) the session contract in `AGENTS.md` says a session that leaves an
  operator-only ask writes it with `scribe capture --type project` before it ends, and the
  `.claude/memory/project/operator-inbox-*` entry is the human-readable twin of the DW rows
  (owner: scribe — this item). Seeded here; `bmad-spec` mints the CAPs on the next pass.
- **2026-09-25** — Dated section *The local Postgres cluster starts from any worktree* seeded (socket-path limit found landing PR #1605); `spec-pyforge-scribe` CAP-31 minted; Epic 22 / Story 22.1 `backlog` with a tracked spec.
- **2026-09-29** — Dated section *Every session knows the BMAD estate it stands on* seeded from the 2026-09-12 research pass (`spec-bmad-suite-lifecycle` research, steward tree); `spec-pyforge-scribe` CAP-32 minted; Epic 24 / Stories 24.1–24.3 `backlog` with tracked specs.
- **2026-09-30** — A defect in CAP-32's realization, found during the wave-1 landings: the estate catalog reads every directory under `.claude/skills/` on disk, not the in-tree sources CAP-32 names. On a checkout where marshal's token-economy kit has deployed the gitignored `caveman` skill (the primary and every dispatch worktree), and where retired skills left `__pycache__`-only directories behind (`cfe-recipe-generation`, `cfe-recipe-lifecycle`), `bmad-estate-check` reds locally while CI, which has neither, stays green. No new CAP: CAP-32 already says in-tree. A new Epic 25 / Story 25.1 (`backlog`, tracked spec) makes the catalog count only the skill directories git does not ignore.
- **2026-10-03 (Phase 4+5)** — **Ruled: scribe's open medium and low deferrals close in one fix story.** The operator ruled on 2026-10-03 that the deferral burn-down's Phase 4 (open medium rows) and Phase 5 (open low rows) run together on the idle station lanes, then, the same day, that each station takes exactly one story. Scribe carries 2 open medium and 12 open low rows (measured with a parser over its `deferred-work-ledger.md`). **What it looks like when fixed:** recall breaks an overlap tie by recency, so a reversed statement no longer outranks its reversal; transcript node ids stay unique across subdirectories; the freshness check's period is tested against the timer; `governance-currency` reads the per-tool pointer files; the Epic 3 surface is reconciled; four recommended follow-up reviews have run. **Constraints:** a `fix` story, no CAP, no flag; a row closes only with a `resolution:` and a cited `verified:` line. Five rows cannot close through a fix and stay open: DW-FU-19-1-3 (a live session per harness needs a seat) and DW-8-1-2 (four nights of the installed timer) need the operator; DW-FU-19-2 (recall over the station MCP) and DW-FU-19-1-2 (a shorter `AGENTS.md`) are new capability, which enters here and through `bmad-spec`; DW-SCRIBE-2026-09-09-ADR-INTEROP's own `close_when` asks for an operator ruling. Owner `spec-pyforge-scribe`. → Epic 26 / Story 26.1, specced 2026-10-03.
- **2026-10-26 (every requirement derives from a capability) — Found:** the rule the Guild amended on 2026-10-26 (a requirement cites one or more defined capabilities and nothing else; `spec-one-chain-per-station` CAP-5, CHAIN-STANDARD § 12) and the multi-station-PR shape #2240 and #2319 set reach a harness only through the surface scribe owns, and none of it was there: AGENTS.md's Pre-PR checklist said nothing about arrows or several stations in one PR, the managed block did not point at CHAIN-STANDARD, no pitfall recorded the shared scribe Postgres (`127.0.0.1:5433`) that failed #2319's parallel preflight, and team memory held neither the rule nor the ruling. **Asked** (2026-10-26, operator): encode the rule so agents stay aligned. **For scribe:** two pointer bullets in items 6 and 7 (outside the block; point, never copy, CAP-27/CAP-29), the pointer and the pitfall inside the block through `bmad-project-context` (record, provenance re-verified against `92fa3edbbd`), the incident in `docs/reference/agent-instruction-notes.md`, and two `scribe capture` entries. Epic 27 / Story 27.1, built in the one-PR effort with the other seven stations; no scribe CAP minted, no code.
- **2026-10-26 (every pre-rule runtime capability sits behind a kill switch) — Found:** the flag inventory (doctor Story 34.4, regenerated on the fixed join) reads 1 scribe capabilities minted before the rule date as reachable at runtime with no flag; the operator ruled on 2026-09-28 that every capability ships behind a flag, with one retrofit flag per capability defaulting ON (Q6), and no station had minted its retrofit. **Ruled** (2026-10-26, operator: the CAP-7 retrofit sheet approved as recommended, R1–R8 — flag the unflagged runtime rows only, one key per CAP, an invariant's switch makes the dependent verb refuse, the 90-day clock stands and each station mints its retirement story now). **For scribe:** 1 keys `pyforge.scribe.<capability>` ON in dev, staging and production with their clocks from 2026-10-26, each read through `pyforge.core.flags` at its verb or behaviour site with one two-state test; a flag-off verb stays listed and refuses with the usage code 2 (Q3); no exit code changes. Epic 29 / Stories 29.1–29.1, built in the one-PR retrofit effort; Story 29.2 (the retirement, due 2027-01-24) minted backlog; no scribe CAP minted.
- **2026-11-01 (the EGM fleet audit) — Found:** the one-time fresh-context audit (marshal Story 113.7,
  spec-pyforge-marshal:CAP-302) read CAP-29..CAP-32 and Stories 19.3 to Epic 25, and owns the rules findings
  on AGENTS.md: 31 findings, 23 accepted, 7 rejected, 1 deferred; residue
  `_bmad-output/projects/pyforge-scribe/planning-artifacts/research/egm-audit-2026-11-01.md`. Fixed in the
  same PR: Stories 19.4 (docs that teach capture and recall name the session env, CAP-28), 22.2
  (scribe-pg-down stops only this checkout's cluster, CAP-31), 23.2 (the instruction-surface guards prove
  every clause, CAP-27, CAP-29, CAP-30) and 25.2 (the estate catalog writes and checks byte-stably, CAP-32);
  AGENTS.md is corrected outside the bmad:context block and the block is refreshed by bmad-project-context.
- **2026-11-05 (the first automated EGM audit) — Found:** `marshal factory challenge --audit` (marshal Story 113.18,
  spec-pyforge-marshal:CAP-302) read the compiled skill, CAP-32 and Epics 24 and 25: 11 high findings, 3 accepted, 5 rejected,
  3 deferred, with 79 medium and 27 low not triaged; residue
  `_bmad-output/projects/pyforge-scribe/planning-artifacts/research/egm-audit-2026-11-05.md`. CAP-32 drops its `governance-currency` clause, which proved nothing about the catalog. Story 29.5 carries the staleness wording fix.
- **2026-11-10 (cutover readiness) — Found:** the fleet audit at main `82a2b18828` returned "not ready" for scribe as a rebuild seed (`_bmad-output/projects/pyforge-scribe/planning-artifacts/research/cutover-readiness-audit-2026-11-10.md`): the Spec states the memory schema flat where the code and all 121 records nest `metadata.type`, names three command groups where the CLI has five, leaves CAP-17 and CAP-18 as "See absorbed memlog", and carries 26 stale markers; `AGENTS.md` still states the writer lock and the seed the rulings reversed; seven tests of the "extra unavailable" branches skip in the only environment the suite runs in. **Ruled** (operator, 2026-11-10, `docs/dreams/pyforge-unifying-strategy.md` § Realization log, the 2026-11-10 entry and its two addenda): A writes every Dream, Frame, Spec and the capability ledger until the flip, B reads A at a pinned SHA, the seed is Dream plus memlog and a Frame is a pointer; the operator flips `pyforge.cutover_root` by hand, with no loop running, once the Launch slice is proven; the effort lands as one PR. The second addendum answers what the plan had left open for scribe: the seed includes `archive/**/.memlog.md`, with no backfill and no ratchet; Story 32.1 refreshes the `bmad:context` block of `AGENTS.md` headless from the rulings, the whole block shown in the PR; `scribe capture --supersedes` stays library-only and a deferred-work row holds the ask; `scribe index move-list` retires (CAP-34), and its verb and its half of `scribe index refresh` stay in the code until a Story removes them (a deferred-work row); the about 45 superseded team-memory records move with `git mv` to `archive/.claude/memory/project/` in Story 32.2; steward Story 120.3 re-derives the two Guild Specs that are behind their memlogs. Decided by the single-PR plan, not by the operator (plan decisions D1, D2, D4 and D6): a `contract.md` companion under a meta-test, the `live_tree` marker split with a `postgres` marker that fails rather than skips, markers that read `(shipped <date>)` once stories are done, and the 3.14 floor. No product behaviour and no kill switch is added. `bmad-spec` mints CAP-33 (`scribe index refresh`, which Story 6.2 shipped under `spec-pyforge-unifying-strategy:CAP-18` with no scribe capability), CAP-34 (`scribe index move-list`, which Story 6.1 shipped, minted retired) and CAP-35 (no Spec is behind its memlog), and amends CAP-1, CAP-4, CAP-27, CAP-28 and CAP-31; the PRD registers FR-51 to FR-54. → Epics 31 to 33 on `spec-pyforge-scribe`: Stories 31.1 to 31.4, 32.1 to 32.3, 33.1 and 33.2, minted with tracked specs, `backlog` except 31.2 and 31.4, which are `blocked` (forward dependency: their Deps name Epics 32 and 33; the operator unblocks them).
  **Built** (2026-11-11, Story 31.3): Epics 31 to 33 are built on branch `cutover-readiness-2026-11-10`. Stories
  31.1, 31.2, 32.1 to 32.3, 33.1 and 33.2 were built and independently reviewed: the public contract in `contract.md`
  held by `test_public_contract.py`; the Spec re-derived from its memlog, both self-validate passes logged; the
  `bmad:context` block refreshed from the rulings and held by `test_cutover_wording.py`; the team-memory index held by
  `test_team_memory_index.py`, with 40 superseded records moved to `archive/.claude/memory/project/`; no Spec behind
  its memlog (CAP-35, `test_spec_not_behind_memlog.py`); the suite split on `live_tree` and `postgres`; the package
  metadata and docs agreeing with the estate. Story 31.3 re-stamps the brief, PRD, spine and epics in that order on
  2026-11-11, writes `retros/retro-pyforge-scribe-2026-11-11.md` and `implementation-readiness-report-2026-11-11.md`,
  opens the seven deferred-work rows the rulings leave (DW-scribe-cutover-2026-11-10-1 to -5, -7 and -10) and closes
  DW-scribe-egm-2026-11-05-3. Story 31.4 closes scribe's part at the integration head; the keys are promoted by the
  change's ledger close, not by a story. The Dream stays `specified`.
- **2026-11-21 (the src/platform import guard reads code, not text) — Ruled** (operator, 2026-11-21: "fix the scribe guard
  too"): `test_src_platform_has_no_pyforge_import` asserted that the branch's `src/platform` diff text never contains
  `import pyforge` or `from pyforge`, beside the AST walk that already finds real imports. The text search reds a branch
  that edits within three lines of a string that merely mentions the phrase (steward Story 128.1 met it: a warden setup
  snippet in a platform test that runs inside the warden environment). Steward's twin guard dropped the same search for
  the same reason. **For scribe:** binds `spec-pyforge-scribe` CAP-31 (realized, no text change; relay of
  spec-pyforge-steward:CAP-175) and decomposes as Epic 34, one story.
- **2026-11-25 (the stale guard fires on every store) — Found:** the repository review of 2026-11-24 at main
  `7da08791f3` left one open row on scribe's ledger, DW-scribe-review-2026-11-24-1, reviewer-reported and not
  re-traced. It names four defects. `compile_graph` sets `compiled_at` only on a store that has the attribute, and the
  PostgreSQL and plane stores have none, so recall never withholds a node whose source was committed after the compile
  on the backends that serve `--semantic`. `scribe index refresh` fingerprints one graphify target where the ingest
  walks three, so an edit under `src/platform/` or `scripts/` reads unchanged. The DSN is cut at its `?`, which drops
  `sslmode`. A capture or graph-store lock timeout and a graph-store plugin error leave the CLI as tracebacks. **Ruled** (operator ruling of 2026-11-25: "can we close and complete these too - * DW-doctor-61-1-1: four governance Specs need a re-derive on your render route. * The lower-severity code defects from the review, as open deferred-work rows on eight stations' ledgers."). **For scribe:** this entry binds `spec-pyforge-scribe`
  CAP-3, CAP-4, CAP-9 and CAP-33 (realized, no text change) and CAP-26, which is amended. CAP-26 listed
  "PostgreSQL / plane `compiled_at` columns" as a non-goal, so the first defect, the stale guard on those two
  stores, was reproduced and at first left open. **Ruled** the same day, in session (operator ruling of 2026-11-25:
  "amend the scribe Spec too and restore that fix"): CAP-26 now says every shipped store (flat file, PostgreSQL,
  plane) keeps the compile time in the schema it already has, its non-goal names a dedicated column or a schema
  change, the text moves through a memlog correction and a re-derive, never a hand edit, and the fix is restored.
  The entry decomposes as Epic 35, one story: every defect is reproduced by a failing test before it is fixed, and one
  the tree does not show is closed as not a defect, with what was run recorded in the story spec. **Constraints:** no
  flag is added (a fix restores what the Spec states); the PostgreSQL store stays DML-only, so no relation and no
  column is added for `compiled_at` on any store: the stamp is one reserved row of the node relation the PostgreSQL
  and the plane store already have, and it is never a graph node;
  no GraphStore Protocol method is added; no exit code outside `contract.md` is minted.
- **2026-11-26 (the exit codes are held to their declared domain) — Found and ruled:** scribe's exit codes are `typer.Exit` literals across `cli.py`, tabled in its `contract.md` and declared nowhere outside scribe. The same read found two docstrings that no longer match the code: the package's `__init__` calls `graph compile` and `recall` stubs, and `compile.py` says it reads seven surfaces where it reads more. **Ruled** (operator ruling of 2026-11-26, on the convention gaps the removed cross-fleet section of the dossier listed: "rederive the open convention gaps and fix them all", then, on the list of those that need no further ruling, "Yes, start them"). Steward's Dream entry of
  the same date declares the `scribe` exit-code domain (spec-pyforge-steward:CAP-184, amended). **For scribe:**
  this entry binds `spec-pyforge-scribe` (the public contract's exit-code table, realized with no text change) and decomposes as Epic 36, one story: a meta-test holds every `typer.Exit` code in the package to the `scribe` domain, and the two docstrings say what the code does without a count. **Constraints:** no exit number changes; `cli.py` is not edited; no flag. Owner `spec-pyforge-scribe`.
- **2026-11-28 (every session loads the hubs, not every record) — Found:** `.claude/memory/MEMORY.md`, which every
  session imports, held 171 lines and about 36 KB (roughly 9,000 tokens) for 147 records on 2026-11-28, and had grown
  52 lines in five days; `test_team_memory_index.py` fails at 200. It is the third rise in seven weeks: 208 lines were
  pruned to 79 on 2026-10-12, and 141 to 108 on 2026-11-13. Each landing PR of that week captured two records, a
  "Traps met …" episode and a "… LANDED" receipt, though no instruction asks for either. `scribe capture` can only add
  a record and an index line; the line repeats the slug as link text and path, and 142 of the 147 descriptions are the
  body's first 120 characters cut off with "…". A read of all 147 records the same day found that feedback's 316 items
  reduce to 215 distinct rules in 38 duplicate clusters, 87 of them already held by a check or written in a doc, 6
  false on main and 5 contradicting another item; and that 68 of the 83 project and reference records are landing
  receipts, superseded session-closes or rulings with a durable home, with 5 operator asks recorded nowhere else (the
  review of Epic 37 found three more). The
  claim in `.claude/memory/README.md` and in the test's comment that Claude Code truncates an imported file past 200
  lines does not hold: the documented cut applies to auto memory's own `MEMORY.md` (200 lines or 25 KB); an `@`
  import loads whole, with a warning past 200 lines. The cost that grows is the tokens every session pays.
  **Ruled** (operator, 2026-11-28, answering four questions: "Two-tier hub index", "Archive them" for the 87 rules a
  check or a doc already holds, "Stop writing them" for landing records, "One PR, two stories"; then "Start build",
  and approval of an anchored script render of `SPEC.md` for this PR). **For scribe:** this entry binds
  `spec-pyforge-scribe` — CAP-1 amended (capture files each record's index line under a hub, the type's own hub
  unless `--hub` names a topic hub) and CAP-36 minted (the imported index lists hubs only, every record is linked
  from exactly one hub, and no record is a landing receipt or a trap episode) — and decomposes as Epic 37, three
  stories: 37.1 moves the records (archived with `git mv`, the false items corrected, the trap episodes split into
  one record per distinct rule, the hubs written, every operator ask those records alone carry (eight) folded into the operator inbox first); 37.2
  rewrites the index test to hold CAP-36; 37.3 makes `scribe capture` and `--promote` write under a hub and corrects
  the truncation claim. Three stories rather than two, because the test is a gate (`spec-feature-flag-governance`
  Q2) and the write path follows CAP-1. Marshal's entry of the same date carries the landing heal for hub files.
  **Constraints:** nothing is deleted (CHAIN-STANDARD § 11); every record a live surface cites (an instruction
  file, a test, a script, a docs page, a live Spec's surface list) keeps its path, while a dated record that cites
  one (a memlog, a done story spec, a research file) is not rewritten and resolves at `archive/<original path>`;
  `scribe recall` and `scribe graph compile` read the same record files; no flag. Owner `spec-pyforge-scribe`.
- **2026-11-28 (a capture states its rule in its hub line) — Found:** the first capture through `scribe capture --hub`,
  the same day, wrote a hub line cut off mid-sentence: the CLI derives a record's description from the first 120
  characters of `--text` and has no way to name it, though `capture()` has taken `description=` since Story 1.3. A
  hub line that does not state its rule is the defect the two-tier index was built to end. **Ruled** (operator,
  2026-11-28: "Do this task here: Add scribe capture --description for hub hooks"). **For scribe:** this entry binds
  `spec-pyforge-scribe` CAP-1 (amended: `--description` names the hub line and the frontmatter description, refused
  with exit 2 past 120 characters) and decomposes as Story 37.4 under Epic 37, in the same PR. **Constraints:** a
  capture without `--description` keeps today's derived description; `--promote` and `--transcripts` keep theirs; a
  description is never cut, it is refused. No flag (a fix). Owner `spec-pyforge-scribe`.
- **2026-11-28 (the compiled skill describes the hub write path) — Found:** the compiled station skill still says
  `scribe capture` writes an index line on `MEMORY.md` (DW-scribe-37-3-1, held by Story 37.3 on the named blocker that
  an SKF-compiled skill is rebuilt by its own tool), and lists neither `--hub` nor `--description`. The EGM sample of
  the same day accepted two more findings against it: it never says `scribe` and `pyforge scribe` are one command tree
  (S45), and it says the BMAD-estate catalog lists every `.claude/skills/*/SKILL.md` where the code lists only
  git-listed, not-ignored skill directories and leaves identical bytes untouched (S47). **Ruled** (operator,
  2026-11-28: "run skf-update-skill on pyforge-scribe", "as a single pr"). **For scribe:** this entry binds
  `spec-pyforge-scribe` CAP-1 and CAP-32 (realized, no text change) and decomposes as Epic 38, one story: 38.1 rebuilds
  the skill with `skf-update-skill` and exports it. **Constraints:** the preserved [MANUAL] blocks survive; every pin of
  the versioned path moves with it. No flag (a chore). Owner `spec-pyforge-scribe`.
- **2026-11-28 (the sample's remaining scribe findings are fixed) — Found:** the 2026-11-28 sample accepted S42 (Epic
  24's boundary cites a bare AD-2 meaning steward's `suite:AD-2`) and the S59 and S60 fixes that reach scribe's skill
  test and description. **Ruled** (operator, 2026-11-28: "accept all 18 and fix them in a single pr", on the EGM
  sample of the same day, `_bmad-output/projects/pyforge-marshal/planning-artifacts/research/egm-audit-2026-11-05.md`
  § Sample). **For scribe:** this entry decomposes as Epic 39, one chore story (39.1); no capability text moves.
  **Constraints:** no flag (fixes and chores). Owner `spec-pyforge-scribe`.
- **2026-11-28 (the Sentinel text comes home before Claude Design closes) — Ruled:** standalone Claude Design closes
  on 2026-12-14. The archived Sentinel Dream lists its v2.1 build spec, two decks, superseded drafts and design-token
  tools as "deliberately left at the source (pull on activation)" in the Design project "LLM Knowledge Bases"; they
  were fetched on 2026-11-28 and are in no repository. **Ruled** (operator, 2026-11-28: "repatriate the sentinel
  material into the repo", then "Land the text"): the 23 text files land in `archive/docs/intake/sentinel/` beside
  `COMMIT_MSG.txt` and `PR_BODY.md`, and the 26 images do not. This is an operator exception to CHAIN-STANDARD §11,
  whose archive otherwise takes only a `git mv` of a tracked path. Herald's entry of the same date also retires
  herald's Design verbs, so AGENTS.md's herald skill line and its Read-on-trigger row for the `claude-design` MCP
  change. **For scribe:** this entry binds `spec-pyforge-scribe` (a new capability: the Sentinel evidence is
  repatriated and the intake README's table moves those rows to "repatriated"; CAP-27, the instruction surface,
  realized for the AGENTS.md lines) and decomposes as Epic 40. **Constraints:** a staged-diff secret audit and removal
  of local user names before commit, since the repository is public; no image lands; one PR with herald's Epic 67.
  Owner `spec-pyforge-scribe`.

- **2026-11-29 (the deferral burn-down closes what is done and fixes what is small) — Ruled:** the
  triage of 2026-11-29 (ten read-only agents against main `29ed526669`, recorded in
  `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/`) found
  9 scribe rows already fixed, obsolete or duplicate and 7 quick fixes, of 26 open. The 4 Story-sized
  rows and the 6 ruling rows stay out of this run. Operator ruling of 2026-11-29 ("closures + all
  327"): close every confirmed row and make every quick fix. **For scribe:** this entry binds no new
  capability — every closure and every quick fix stays under the CAP its row names, realized with no
  text change — and decomposes as Epic 41. **Constraints:** confirm each closure in the file, line or
  commit its evidence names before the row moves; a quick fix that grows past about 30 lines, or that
  needs a ruling, a governance file, a Spec text change or an outward act, stays open; no hand edit of
  `SPEC.md` or `sprint-status-ledger.yaml`; no flag. Owner `spec-pyforge-scribe`.

- **2026-11-29 (the rulings and the lessons reach every harness) — Ruled:** the deferral burn-down of 2026-11-29 (PR
  #2460, merged; a Cursor run on Grok 4.7) had the rules and lost them: each of its seven compaction segments
  re-injected the same 137,721-character block, yet "the test fails before the change" was gone from the last summary,
  the team record on an on-disk `TMPDIR` was never opened, and the richer personal rules on independent review were
  never promoted. `AGENTS.md` is 61,100 bytes; Antigravity, Codex and Devin truncate it (24,000 B, 32 KiB and 16 KiB),
  so Codex loses everything after the opening of the Dream-first workflow (byte 32,658) and Devin and Antigravity lose
  it whole. The tracked legacy files contradict each other
  (`.windsurfrules` says read `CLAUDE.md` first, `.cursorrules` says read `AGENTS.md` first), and the audit's 74 minors
  live only in a gitignored Tier-3 file (gap analysis of that date, Tier 3,
  `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`,
  sections 2 and 4). Operator rulings of 2026-11-29: D2 and D2a (an agent merges its own PR after an independent review
  and one full `pr-preflight` exit 0 on `HEAD`; `open_landing_prs_proactively` and `check_open_prs_every_event` go with
  it; the team record `merge-only-after-the-operator-says-merge-it` is superseded, reworded as "quote the standing
  ruling when the permission check asks"), D6 (reorder `AGENTS.md` now so the non-negotiable rules come first, then cut
  it to about 10 KiB under a 16 KiB cap), D7 (the 74 audit minors and the 11 reopened rows are written into their own
  stations' ledgers, each citing its audit entry), D11 (a curated skill set on `.agents/skills`), D12 (retire
  `.windsurfrules` and `.junie/guidelines.md`, reduce `.cursorrules` to a pointer, delete the `export-skill-result*`
  debris and `.cursor/pyforge-fleet-drain/`) and D13 (promote the burn-down rules now, the rest in one later pass).
  **For scribe:** this entry binds `spec-pyforge-scribe` CAP-27 (amended: the contract is read whole where a harness
  truncates it, since Policy, the Dream-first workflow, the behavioural guidelines, the merge bar and the pre-PR
  checklist essentials come first and the parity meta-test holds the first 16 KiB to them; and the legacy instruction
  files that contradict it are retired) and realizes CAP-1 (`scribe capture --promote`) with no text change; it
  decomposes as Epic 42 (Stories 42.1 to 42.4), Phase 1 of the effort. Story 42.2 is the carrier of rows each station
  owns, under `spec-pyforge-doctor:CAP-29` as that date amends it. **The effort's three phases** (rulings D4, D5, D25
  and D26; one branch, `harness-parity-gates`, one PR for Phases 1 and 2): Phase 1, the gates (doctor Epic 77, steward
  Epic 155, scribe Epic 42); Phase 2, the prerequisites of the Cursor pilot (steward Epic 156, marshal Epic 135); Phase
  3, after the pilot, its Stories minted then: `AGENTS.md` cut to about 10 KiB and under 200 lines with a 16 KiB hard
  cap in the parity meta-test (CAP-27), a compact always-on invariants card of 2 KB or less that every harness
  re-injects after compaction (CAP-27), the curated skills reaching `.agents/skills/` through a generator and a
  meta-test (CAP-27) as tracked per-skill links or generated pointer directories, never by un-ignoring `/.agents/`
  whole, since `.gitignore:950-952` makes it an untracked directory symlink to `.claude/skills` that
  `marshal adapters sync` creates in loop homes (the design is chosen in that Story, which carries a
  `spec-pyforge-herald` co-governor line for `.gitignore`; the operator's corrections D28 of the same day), the remaining personal rules promoted in one pass and the 19 stale entries deleted (CAP-1), and the
  parity meta-test extended to the byte cap, skill discovery, hook registration per harness and the legacy files.
  **Constraints:** Story 42.3 cuts no text (that is Phase 3); the `bmad:context` block moves only through
  `bmad-project-context`; nested `AGENTS.md` files hold package-scoped rules only; capture hygiene holds (no secrets,
  decision-grade facts only, one rule per record); a row written for another station lands in that station's ledger;
  no flag (chores and documentation, `spec-feature-flag-governance` Q1); no hand edit of `SPEC.md` or
  `sprint-status-ledger.yaml`. Owner `spec-pyforge-scribe`.

- **2026-11-30 (every harness reads the whole contract, its card and its skills) — Ruled:** the Cursor pilot of
  2026-11-30 (warden Epic 38, PR #2465, merged) passed its independent audit. Its eight gate findings are doctor's and
  steward's rows, none of them scribe's. Its 24-minute run had no compaction, so it did not test whether rules decay
  under compaction, and the invariants card is still unproven. Phase 3 starts here: `AGENTS.md` is 61,856 bytes and
  553 lines; its `bmad:context` block alone is 20,365 bytes, past the 16 KiB cap, and its SKF block 7,117 bytes;
  nothing is tracked under `.agents/skills`, the only skill path of Antigravity and Codex; the parity meta-test checks
  no harness window, skill path or hook file; and 85 team-relevant rules and three operator-only items live only in
  one operator's personal memory (gap analysis, Tier 3,
  `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`,
  section 1). Operator rulings of 2026-11-30: D30 (Phase 3, the eight pilot gate rows plus the parity rollout, is one
  planning commit, one Fable review, then one branch and one PR; amended the same day by D37: the PR lands its ready
  Stories, and the blocked steward Stories 158.3, 158.4 and 158.5 and marshal Story 136.3 each land later in their
  own PR, once the operator unblocks that harness), D31 (only `cursor-agent` and `agy` are installed
  here; the Codex, Copilot cloud agent and Devin Stories are minted `blocked`, each naming what unblocks it, and only
  the operator flips a blocked key), D32 (keep the SKF index at the root: the `bmad:context` block shrinks through
  `bmad-project-context`, compact SKF snippets are re-exported, and the root lands near 13.5 KB under the 16 KiB cap;
  the 10 KiB figure is a target, not a gate) and D33 (`bmad-build-auto`, `bmad-loop-resolve` and `bmad-loop-sweep`
  join D11's curated set, so an Antigravity or Codex dispatch finds the skill its prompt names). The planner's calls
  of the same day: `AGENTS.md` § Session guardrails drops its typed rule count and points at the roster's
  `session_denials`; D13's stale deletions are 16, not 19, since Story 42.1 promoted the three D2 and D2a records and
  CAP-1 never deletes a promoted stub. **For scribe:** this entry binds `spec-pyforge-scribe` CAP-27 (amended: the
  contract fits every first-class harness whole, an invariants card is re-injected after compaction, the curated
  skills reach `.agents/skills`, and the parity meta-test checks each harness's window, skills, hooks and shadow
  files) and CAP-29 (amended: its harness table is read on trigger from `docs/reference/agents-md-on-trigger.md`). It
  realizes CAP-1 (one `scribe capture --promote` pass) and CAP-36 (each new record under one topic hub) with no text
  change. No CAP and no FR is minted. It decomposes as Epic 43. Story 43.1 cuts `AGENTS.md` under the 16 KiB cap and
  200 lines: the block through `bmad-project-context` with the operator, the SKF block through `skf-export-skill`,
  and the rest read on trigger. Story 43.2 writes an invariants card of at most 2,048 bytes, each line a rule
  `AGENTS.md` states. Claude Code re-injects it through a `SessionStart` hook on `compact`, the one documented
  mechanism, observed once before the Story is done; Cursor (an `alwaysApply` rule) and Antigravity (an `always_on`
  rule) carry it as always-on rules, unverified after compaction. Two deferred-work rows name those two (with Devin
  CLI) as unverified and Copilot, Codex and Devin cloud as having no mechanism. Story 43.3 links the 18
  curated skills into `.agents/skills/` as tracked per-skill links that one generator writes, force-added under the
  unchanged `/.agents/` ignore, and links the eight station skills at depth 1 under `.claude/skills/` for Claude Code;
  marshal Story 136.4's skills half, which lets a loop home complete such a tree, lands first. Story 43.4 extends the
  parity meta-test to each harness's window, skill discovery, hook registration for every live-verified harness, and
  the files that shadow `AGENTS.md`. Story 43.5 promotes the 85
  remaining rules and the three operator-only items in one confirmed pass, and deletes the 16 stale entries on the
  operator's yes in the session. No scribe Story is blocked. The clauses of 43.2 and 43.4 that touch Codex, Copilot
  and Devin assert nothing until steward's blocked Stories 158.3, 158.4 and 158.5 land their records: Codex unblocks
  when its binary is installed, the Copilot cloud agent when the operator starts a session, Devin when it is
  installed. One PR with doctor Epic 78, steward Epics 157 and 158 and marshal Epic 136, for their ready Stories
  (D37). The Fable review of this chain, the same day, brought rulings D37 to D42. Two touch scribe besides D37. D39:
  the eight station skills are also projected to depth 1 under `.claude/skills/` by Story 43.3's generator, held by
  its meta-test; CAP-27's "one source in each harness" becomes "one source file, reached by every harness". D42
  approves the CAP-27 render of the review's fixes: D39, the card's re-injection claimed only where documented or
  observed, and the card as the one per-tool restatement, each line mapped to an `AGENTS.md` section. D38, D40 and D41
  touch no scribe Story. The re-review of the fix commit, the same day, brought D45 to D48; D45 touches no scribe
  Story. D46: CAP-27 and CAP-29 stay shipped for their built part, and each clause added on 2026-11-30 reads
  "(unbuilt; Story 43.n)" until its Story lands. D47 applies the re-review's fixes. The card is mapped to `AGENTS.md`
  clause by clause, and three clauses `AGENTS.md` does not state leave it. Story 43.3 alone owns the `/.agents/`
  comment in `.gitignore`, carries steward's SKF test that its atlas link would red, and records each loop home's
  `marshal adapters sync` as an operator act, the one record of it. Story 43.1 measured its Read-on-trigger table: a
  root with one observable-trigger row per relocated section does not fit under 16,384 bytes (about 17,500 to
  18,300). D48 ("One index pointer row") rules the outcome: the root keeps the table's nine rows and one pointer row
  to the index of `docs/reference/agents-md-on-trigger.md`, which carries each section's trigger, about 15.9 KB in
  all, then about 490 bytes under the cap. The cost is accepted and stated: an agent must choose to open the index. If the
  measured draft still passes the cap, the cut stops and asks the operator. The third look at the fix commit, the same
  day, brought D49 to D53; D49, D50 and D51 touch no scribe Story. D52 words D48 as Story 43.1 implements it: the
  table keeps its nine rows, the test-pinned estate-catalog row among them, plus one pointer row; it never becomes one
  row. D53 approves the render of the text the third look's fixes move, and the scribe fixes move no CAP text. Two
  rows of the cut were drafted tersely and re-budgeted, so the root sums to about 16.2 KB. The cut also keeps 256
  bytes for the blocked steward Stories' status lines, so it stops and asks above 16,128 bytes, and a check reads that
  the draft was recorded before the Story was ready. The observed `/compact` keeps its scrubbed transcript as a tracked
  fixture, and 43.1's cap test stays beside 43.4's window row. The fourth look, at the third fix commit the same day,
  brought D57 to D59. D57 moves Cursor's re-verification out of steward 158.1, a 43.1 Dep that now re-verifies
  Claude only, into steward 158.7, which lands in its own later PR; D58 touches no scribe Story; D59 approves the
  render of the text the fourth look's fixes move, and the scribe fixes move none. The 16,128-byte line binds 43.1's
  own cut only: the blocked steward Stories may spend the 256-byte reserve up to the 16,384-byte cap. 43.1's
  stop-and-ask now needs proof, not a typed number: the draft is kept as a tracked file, a cap ruling is backed by a
  scribe memlog decision naming the ruling and its bytes, and the root keeps exactly ten trigger rows. A line budget
  puts the root near 197 of its 199 lines. The scrub of the observed `/compact` fixture is checked. The fifth look,
  at the fourth fix commit the same day, brought D60 to D62, none of which touches a scribe Story. A cap ruling for
  43.1's cut binds that cut only, so the blocked steward Stories' bound stays the 16,384-byte cap under any ruling;
  and 43.1's check reads the final file's four managed-block markers, and its ruling, as the cut's commit left them.
  The sixth look, at the fifth fix commit the same day, brought D63 to D65, none of which touches a scribe Story.
  The seventh look, at the sixth fix commit the same day, brought D66 and D67, neither of which touches a scribe
  Story; 43.1's check now reads the kept rows at the branch's merge-base with `main`. **Constraints:** the `bmad:context` block moves only through `bmad-project-context`, and the
  SKF block only through `skf-export-skill`; inside the PR, `AGENTS.md` is edited in the order steward 157.3, 157.4,
  158.1, 158.2 and 158.6, then scribe 43.3, 43.2, the 43.1 cut, and 43.4, with doctor 78.2's and 78.3's SKF-line
  edits before 43.3, and so before 43.1's cut, and the blocked 158.3 to 158.5 land later onto the cut file; `/.agents/` stays ignored and the tracked links are
  force-added; no new nested `AGENTS.md`; capture hygiene holds (no secrets, decision-grade facts only, one rule per
  record, each with a description of at most 120 characters), and a
  personal file is deleted only on the operator's yes in the session; no flag on the docs and chore Stories, and
  `flag-exempt: detector-or-gate` on the generator, the card's hook and the meta-test; no hand edit of `SPEC.md` or
  `sprint-status-ledger.yaml`. Owner `spec-pyforge-scribe`.

- **2026-12-05 (every harness can reach what the estate knows about BMAD v7) — Found and ruled:** BMAD-METHOD
  shipped v7.0.0 on 2026-11-29 and v7.2.0 on 2026-12-04. v7 replaces the v6 installer, the YAML configuration,
  `epics.md`, `sprint-status.yaml` and `bmad-spec` with Agent Skills, layered TOML and a ticket tree; the estate runs
  the 6.12 line. The § 2026-09-29 entry above found that upstream stopped publishing `llms-full.txt` at 6.12.0, so the
  only upstream snapshot in the tree is the 6.11-era file. That still holds, and the live docs site describes v7, not
  the installed line (checked 2026-12-05). A read-only research pass of 2026-12-05 wrote the missing snapshot,
  `.claude/docs/bmad-v7-knowledge-base.md`, beside the 6.11-era file: every v7 release body, the docs source at tag
  `v7.2.0`, the module records and both method migrations, with the list of what a move would touch here. No
  instruction file, on-trigger row or team-memory record names v7 or says it is not installed here, so a session that
  meets a v7 name has no pointer. **Ruled** (operator, 2026-12-05: "we want claude, other agents, agents.md and future
  sessions to be aware and know the knowledge, documents and how to use bmad 7"; then, asked whether to land it
  through a Dream, Spec and Story, "Yes, land it"): the snapshot is tracked and every harness is pointed at it once.
  **For scribe:** this entry works with `CAP-27` (the on-trigger page and the documentation note), `CAP-1` and
  `CAP-36` (one record under one hub), each realized with no text change; `CAP-32` bounds it, since no instruction file
  may type an estate fact the catalog derives. It decomposes as one Story under Epic 24 (24.4, documentation).
  **Constraints:** the root `AGENTS.md` gains no row, since rulings D48 and D52 hold its Read-on-trigger table at nine
  rows and one pointer row: the trigger is one pitfall with its index row on
  `docs/reference/agents-md-on-trigger.md`, and the `skills-tooling` hub's trigger names a v7 name; the snapshot is
  dated and amended only by a dated addendum; it is not a research record of this chain, so no brief or PRD moves; no
  BMAD install, `bmad setup` or migration runs, and the move to v7 itself, with the cap on the `bmad-method` pin that
  must precede it, is steward's to seed on its own Dream; no flag (documentation). Owner `spec-pyforge-scribe`.
- **2026-12-06 (the BMAD v7 snapshot takes its first dated addendum) — Found and ruled:** the day after the
  snapshot landed (Story 24.4) the operator ordered the estate to v7: "yes - upgrade the repository to use bmad
  conda-forge 7.2.0", then "we want all bmad 6 and older skills / modules removed and replaced by the latest modules -
  taking the entire ecosystem to v7 +". The session rehearsed a v7.2.0 install, setup and v6 cleanup on a disposable
  clone and read upstream again. Three things followed. One fact in the snapshot is wrong: it places bmad-loop's
  ticket-tree mode in release 0.13.2, and that mode is unreleased (bmad-loop's changelog holds it under
  `[Unreleased]`; tag `v0.13.2` has no v7 module record and no tickets mode). The rehearsal settled what the snapshot
  marked as not read: setup deletes `_bmad/scripts/memlog.py` and `_bmad/scripts/bmad_tea_playwright.py`. And the
  team-memory record of 2026-12-05 does not say that the move is ordered or that a rehearsal ran. Every harness is
  pointed at this file, so a wrong fact in it reaches every harness. **Ruled** (operator,
  2026-12-06, asked "Start the addendum and Dream entry PR now?": "Yes, start"): the snapshot takes a dated addendum,
  as the entry of 2026-12-05 constrains, and the record's *How to apply* states the order to move and the operator's
  ruling on the cap ("Cap first: <7 now, lifted by upgrade PR"). **For scribe:** this
  entry works with `CAP-27` (the pitfall on the on-trigger page names this file; no page changes), `CAP-1` and
  `CAP-36` (the record keeps its name, its description and its one hub line), each realized with no text change;
  `CAP-32` bounds it. It decomposes as one Story under Epic 24 (24.5, documentation). **Constraints:** the body of
  the snapshot is not rewritten: the only lines added outside the addendum are two pointers to it; the addendum marks
  what the session ran and saw apart from what a subagent reported and from what the session only inferred; neither
  the addendum nor steward's entry records a reading of the session as the operator's ruling; it carries no
  home-directory path; the operator's
  rulings on the move and the decisions still open are steward's, recorded on its Dream the same day; no BMAD
  install, `bmad setup` or migration runs in this tree; no flag (documentation). Owner `spec-pyforge-scribe`.
- **2026-12-06 (scribe's part of the move to BMAD v7) — Found and ruled; the plan is minted and every Story is
  held:** steward's entry of this date, "The operator rules the shape of the move to BMAD v7"
  (`docs/dreams/pyforge-steward.md`), records the operator's rulings (a) to (k) and leaves the work by station as
  the session's proposal: "Scribe: the instruction files, the team-memory rules that name a retired artifact, the
  estate catalog and the snapshot." This entry is scribe's own chain entry for that part. It plans. It changes no
  code, no instruction file and no team-memory record. The ruling it rests on first, as steward's entry records it:
  (a) "BMAD v7 retires bmad-spec, the shared memlog.py, epics.md and sprint-status. Which planning store does the
  estate run on after the move?", from "Split by tier (Recommended)", "Full ticket tree" and "Keep estate chain":
  "Full ticket tree". Its text: "The v7 container ticket becomes the Spec too. SPEC.md and memlogs are archived;
  the foundry seed and the nine Frames re-point. Closest to upstream, largest rewrite."
  It rests also on (b): a build's last status is `built`, and marshal marks `done`; on (c): tracked Skills CLI
  installs, with `skills-lock.json` the record; on (d): a planning pull request, then one execution pull request;
  on (e): one program, `program-pyforge`, with one `initiative-pyforge-<station>` for each station; on (f) and (j):
  upstream's migration converts the store with the capability fold, and a repair pass follows; on (g): everything
  is converted, finished work included; and on (h): the utility and labs skills stay, tracked.
  **Found** (read in this tree at `b346fe314a` on 2026-12-06; a count is the lines or files of tracked text that
  match the one pattern Epic 44's block gives, so it bounds what a Story reads, not what it changes):
  - *The instruction surface.* `AGENTS.md` names a retired artifact on 17 lines. Twelve are prose a Story edits
    by hand: Dream-first items 1, 2, 4, 5 and 6, behavioural guidelines 6 and 7, both tier lines, pre-PR items 5
    and 6, and one Read-on-trigger row. Five sit inside the `bmad:context` block: the line on the seed, the three
    Policy lines on `SPEC.md`, the sprint ledger and `implementation-artifacts/`, and one pitfall. The invariants
    card names three in its item 8. The on-trigger page has 61 such lines and the notes page 38;
    `.cursor/rules/specs.mdc` has 4, `.cursor/rules/trunk-worktree-pr.mdc` 2, `GEMINI.md` 1 and `CLAUDE.md` 1.
    Behavioural guideline 6 states the status ladder without `built`. One of the nine kept Read-on-trigger rows
    names `bmad-prd` and `bmad-create-epics-and-stories` in its `When` cell, and the parity module holds those
    cells unchanged.
  - *The curated skills.* `scripts/harness_projection.py` projects 18 skills (rulings D11 and D33). Three of
    them, `bmad-spec`, `bmad-create-epics-and-stories` and `bmad-sprint-planning`, are skills v7 removes.
  - *Team memory.* 75 of the 330 live records match the pattern (68 feedback, 4 project, 3 reference), and 19 of
    them name a retired artifact in the rule line a hub shows. Four hubs carry 20 such lines, and `MEMORY.md` and
    `README.md` two each. 115 of the 290 archived records match.
  - *The compile and recall.* `compile.py` reads the planning store on five surfaces, each by a path it builds
    itself: memlogs, station retros, folder `SPEC.md` files, in-flight story specs (the sprint ledger says which),
    and the planning pointers (`epics.md`, the PRD, the brief and the spine). `recall.py` admits a scope by the
    prefix `_bmad-output/projects/<scope>/`. The walk excludes `archive` by name and not the `archive-v6` a
    conversion leaves.
  - *The estate catalog.* `catalog.py` reads `_bmad/_config/manifest.yaml` and `_bmad/_config/bmad-help.csv` and
    groups skills by name prefix; `scripts/bmad_estate_check.py` wraps its check. The rehearsal's cleanup removed
    both files (the snapshot's section 14.3), and v7 renames or removes the `bmad-testarch-*`, `bmad-cis-*` and
    builder skills those prefixes name.
  - *Scribe's tests.* Nine test files hold a planning path or a retired name, `test_spec_not_behind_memlog.py`
    and `test_compile.py` the most (46 lines each). `test_cutover_wording.py` holds the seed clause, which ruling
    (a) re-points. `test_public_contract.py` reads `contract.md` from the Spec folder, and the rehearsal's fold
    deleted that folder.
  - *The snapshot.* `.claude/docs/bmad-v7-knowledge-base.md` says in its section 12.1 that v7 is not installed,
    and the on-trigger pitfall and one team-memory record say the same. Two files beside it describe the 6.x line.
  **For scribe:** this entry binds `spec-pyforge-scribe`. One capability is minted: `CAP-38`, no live team-memory
  rule teaches a retired planning artifact. Eight are amended. Each stays `shipped` for its built part, and each
  new clause reads `(unbuilt; Story 44.n)` until its Story lands, the convention of ruling D46: `CAP-2`, `CAP-10`,
  `CAP-12`, `CAP-13` and `CAP-20` (the compile reads the ticket tree), `CAP-16` (a scope's planning tree is its
  station's initiative), `CAP-27` (the contract states the ticket-tree chain and the ladder with `built`, the
  pages and the rule files follow the root, and the curated skills name skills the v7 install holds) and `CAP-32`
  (the catalog reads the skills lock and the module records). `CAP-35` did not move at the mint, since what it
  becomes followed the operator's ruling on the hand-edit rule; once ruled ((n) below) it is amended the same way, its
  new clause unbuilt until Story 44.4 lands. `CAP-1`, `CAP-4` and `CAP-36` are realized with no change to what they
  hold. The PRD registers FR-57 to FR-59 and amends FR-16 in place. It decomposes as Epic 44, eleven Stories, each
  minted `blocked` with no story spec (the precedent is steward's Epic 159) and held for the v7 execution branch
  until the operator releases it. Story 44.1: the compile reads the planning store as the ticket tree, through the
  resolver and reader of marshal Story 139.1. Story 44.2: a scoped planning recall admits the station's initiative. Story
  44.3: the estate catalog reads `skills-lock.json` and the module records. Story 44.4: the test that no Spec is
  behind its memlog, and the contract test, follow the store and the ruled rule. Story 44.5: the root `AGENTS.md`,
  `CLAUDE.md` and the invariants card state the ticket-tree chain. Story 44.6: the on-trigger and notes pages and
  each harness's rule files follow the root. Story 44.7: the curated skills name skills the v7 install holds.
  Story 44.8: a meta-test holds team memory to the retired-name rule. Story 44.9: the records that name a retired
  artifact are re-pointed or archived. Story 44.10: the snapshot and its pointers say v7 is installed. Story
  44.11: the scribe skill and persona are rebuilt on the v7 store.
  **Constraints:** the `bmad:context` block, which holds § Policy, moves only through `bmad-project-context` and
  is shown whole to the operator before it lands (the precedent is ruling D82), and the SKF block only through
  `skf-export-skill`; the root's Read-on-trigger table keeps nine rows and one pointer row (rulings D48 and D52),
  the root stays within 16,384 bytes and 199 lines, and the invariants card within 2,048 bytes, restating only
  what `AGENTS.md` states; a dated record that names a retired artifact stays as written, and only live pointers
  and rules move; no team-memory record is archived without the operator's yes in the session; scribe reaches the
  store only through `pyforge.core.planning_store` and `pyforge.core.ticket_tree`, the resolver and reader of
  marshal Story 139.1, and builds no planning path of its own (that Story's guard reads Python under package `src/`,
  `scripts/` and `.claude/hooks/` only, so scribe's tests and fixtures are held by a test in scribe's own suite, and
  a fixture ticket tree is written by the testing kit's builder of marshal Story 139.3); scribe plans no detector:
  the change to `governance-currency` itself is marshal's Story 139.19, and every other detector's is doctor's
  Epic 83; the status ladder is marshal's one table (Story 139.11), which the contract cites; marshal's seed templates move
  with marshal Story 139.17, and in this repository none of them renders into an instruction file (the seed state
  lists `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, the Copilot file and `.cursor/rules/specs.mdc` under `skips`), so
  the only managed regions of `AGENTS.md` are the `bmad:context` block and the SKF block, and the rest of the
  instruction surface is scribe's own prose; the installs,
  the setup, the store conversion and the fold with its repair are steward's (Stories 164.1 to 164.4), and the
  build contract is marshal's (Story 139.2); the snapshot's body is not rewritten, and its cutover state is a
  dated addendum; no BMAD v7 install, `bmad setup` or migration is run by a scribe Story; no hand edit of
  `SPEC.md` or `sprint-status-ledger.yaml`; no flag, since ruling (d) lands the move in one pull request.
  **Ruled later the same day** (steward's entry "The operator rules how the move's Stories are built, landed and
  judged", which records the operator's rulings (l) to (p)): the question this entry left first, what the rule
  "Never hand-edit a `SPEC.md`" becomes when the container ticket is the Spec, is answered by (n), "Through
  bmad-agent-po (Recommended)". The text under that choice, the choice's text (scribe's proposal, which the question named as the first option; the plan reads the pick of that option as ruling it, the session's reading, and the operator's confirmation (q) does not cover it): a container ticket's requirement and invariant lines are never edited by hand; they change
  through `bmad-agent-po`, which records the decision in the ticket's `.memlog.md` first. `CAP-35`, Story 44.4 and
  the card's item 8 follow it (memlog decisions of 2026-12-07; the `SPEC.md` render was written on the operator's approval in session ("Approve all five", 2026-12-07)). Epic 44 is also built under (m), "Attended on the branch (Recommended)": each Story in its own
  worktree cut from the integration branch, by one session, reviewed by a separate session, merged on the
  operator's release, by the procedure of steward Story 164.8; under (o), "Freeze planning on main
  (Recommended)": no scribe planning change lands on `main` while the branch is open; and under (p), "One bar
  (Recommended)": a Story is done when scribe's own suites pass and it names which other lanes may still be red and
  why, full `detectors-ci` and full `pr-preflight` being steward Story 165.9's alone. The render of `SPEC.md` from
  this entry's decisions was approved by the operator in session ("Approve all seven") and is written.
  **Still the operator's:** (1) The wording of every rewritten rule line of `AGENTS.md` and of the refreshed block,
  approved before Story 44.5 lands. (2) Which v7 skills take the place of the three retired names in the curated
  set, and whether the two bmad-loop skills stay in it while `factory spin` is parked; proposed, `bmad-agent-po` and
  `bmad`, the loop skills kept. (3) Whether the two 6.x files beside the snapshot (`bmad-method-llms-full.txt`,
  `bmad-skill-customization-mechanics.md`) are retired or rewritten at the cutover: the session proposed it on
  2026-12-06, and it is not ruled. (4) Each archive of a team-memory record (Story 44.9). (5) The form of the four
  Guild Specs under `docs/governance/` after the move, which no scribe Story decides. (6) The release of every Story. Owner `spec-pyforge-scribe`.
- **2026-12-07 (scribe's part of the operator's answers on the move to BMAD v7) — Ruled; the plan is amended and every
  Story stays held:** steward's entry of this date, "The operator answers what the plan of the move to BMAD v7 left
  open" (`docs/dreams/pyforge-steward.md`), records forty answers, lettered (s) to (bf), each with the choices offered
  and the label the operator picked. This entry is scribe's own chain entry for what they change in the plan of the
  entry above. It plans. It changes no code, no instruction file, no team-memory record and no skill. A ruling is the
  label the operator picked; where this entry says "this plan reads", the reading is the plan's and not the operator's
  words. By (bf), "Confirm all seven (Recommended)", seven texts are rulings as written; the three scribe uses are the
  name `initiative-pyforge-guild`, the removal of `scripts/bmad-switch` together with its session-hook row, and the
  route of the history rewrite, station by station through the v7 dispatch, as its own Epics on main.
  **What is scribe's, and what each ruling changes.**
  - *One real skill tree: (x) "Several harnesses", (aa) "All seven" and (bd) "One real tree for everything".* After
    the move every skill, the estate's own among them, is a real folder under `.agents/skills/`, and `.claude/skills/`
    and `.devin/skills/` hold only relative links to it; steward's Story 164.9 moves the estate's skills and adds the
    check. Rulings D11 and D33 had 18 curated skills projected into `.agents/skills/` as links, and that set has no
    object left. Story 44.7 is rewritten: the skill-link half of `scripts/harness_projection.py` and the tests that
    hold it retire, the script keeps rendering the Cursor rule from the invariants card, and the parity module's
    skill-discovery guard takes its names from the real tree and its table from the seven harnesses the Skills CLI
    installs for. The text under (bd) says the estate's projection scripts retire; the operator has not confirmed that
    text, and this plan reads it as naming that half of that script in scribe's lane. `CAP-27` is amended. The Spec
    memlog's question on the curated set (OQ-CAP-27-2) closes as having no object; its second half, the two bmad-loop
    skills, is answered by (z), "Lock at released tag (Recommended)": they stay installed, so they sit in the real
    tree like every other skill. Read in the rehearsal's reports of 2026-12-07: the generator's check exits 2 on the
    installed tree; the parity module's table names six harnesses and lists `.devin/skills` as a foreign tree, and the
    Skills CLI lays that folder for Devin; and git matches no path below a link, so the catalog's listing of
    `.claude/skills/*/SKILL.md` finds no skill after the move.
  - *The estate catalog: (bd), (y) "Outside, from conda package (Recommended)" and (z).* Story 44.3 reads the lock and
    the real tree: the skills from `.agents/skills/*/SKILL.md`, a locked skill with its ref, a skill outside the lock
    as what the tree makes it (Skill Forge's, laid from the conda package; the estate's own), and a module's record
    folder as a record and not a skill. The Story's clause that no rendered line names a skill the lock does not hold
    was false as minted, since the catalog lists the estate's own skills, and is corrected. `CAP-32` is amended. By
    (aq), "All four leave (Recommended)", and (ar), "Leave the suite (Recommended)", the suite's active set shrinks in
    steward's Story 164.6; the catalog derives the suite from `suite-members.yaml` and types no member, so no
    capability text moves for them.
  - *The ninth initiative: (ah) "Move into the store now" and (ai) "A ninth initiative (Recommended)", its name by
    (bf).* The four governance Specs fold into `initiative-pyforge-guild` in steward's Story 164.10. The fifth item of
    *Still the operator's* in the entry above, and the memlog's question OQ-CAP-35-2, are answered. Story 44.4's test
    takes the guild's ticket as a live subject and reads no Spec folder under `docs/governance/`; scribe's one reader
    of those four folders by path is that test (`test_spec_not_behind_memlog.py`, its glob and its list of roots). The
    compile reads nine initiatives, and this plan reads (ah) and (ai) as making the guild's ticket a Spec surface of
    the compile like a station's. `CAP-2`, `CAP-13` and `CAP-35` are amended. `CAP-16` holds as written: a scope
    admits what the resolver of marshal's Story 139.1 names, and whether that resolver addresses the ninth initiative
    is marshal's to say.
  - *Prefixed ids: (aj) "v7.2 ids everywhere (Recommended)" and (be) "Prefix every Spec".* After the fold and the
    repair scribe's ids read `SCRIBE-CAP-<n>`; the prefix table's one home is steward's Story 164.4, and every
    prefix's spelling is this plan's proposal until the operator reviews it. Stories 44.5 and 44.6 carry the live
    capability citations of the instruction files to the prefixed ids, beside steward's Story 165.13, which takes the
    rest of the estate; a dated incident note keeps its ids. Counted 2026-12-07 at `0c3827120e`: `AGENTS.md` cites one
    capability (`fnd:CAP-12`, inside the `bmad:context` block), `CLAUDE.md` cites on four lines, `GEMINI.md` and the
    Copilot file once each, the on-trigger page on six lines and the notes page on eleven. This entry, the memlog
    lines and the Stories of this change still cite in today's forms, since the store is v6 until the move converts
    it.
  - *The instruction files' paths and rules.* By (bd), no live line names a skill by a `.claude/skills/` path.
    `AGENTS.md` does on ten lines (one in the `bmad:context` block, one kept `When` cell of the Read-on-trigger table,
    eight `root:` lines of the SKF block), the on-trigger page on four and the notes page on nineteen. The kept cell
    is a second recorded rewording beside the one Story 44.5 already planned; the SKF lines move only through
    `skf-export-skill`, each in the Story that rebuilds its station's skill. By (ao), "Remove it (Recommended)", no
    rule line names `scripts/bmad-switch`; marshal's Story 139.17 removes the script. By (ak), "Line on the initiative
    memlog (Recommended)", the pre-PR line on the spec surface states the reconcile as doctor's Story 83.4 builds it.
    By (as), "Dream, ticket and its memlog (Recommended)", the seed clause that `test_cutover_wording.py` holds names
    those three, worded by steward's Story 165.7. By (ae), "Stays, add fresh-machine Story (Recommended)", Tier 3
    keeps its path, so the tier line and the Policy line on `implementation-artifacts/` keep theirs. The on-trigger
    page names the chain standard under `docs/governance/spec-one-chain-per-station/` on five lines and the notes page
    on one; Story 44.6 re-points the live ones to where Story 164.10 leaves it.
  - *Team memory: (ae), (bd), (ao) and (ax).* `CAP-38` listed `implementation-artifacts/` among the retired paths.
    Tier 3 stays, so the path is not retired and leaves the test's closed list; six live records name it. The list
    gains `scripts/bmad-switch`, the two retired 6.x files and the path prefix `.claude/skills/`: 16 of the 329 live
    records (14 feedback, 2 reference) name such a path, none in a line a hub shows, and git matches nothing below a
    link, so a rule that sends a session to stage or diff one would fail without a message. Story 44.9 re-points them.
    `CAP-38` is amended.
  - *The two 6.x files: (ax) "Retire both (Recommended)".* The third item of *Still the operator's* above, and the
    question OQ-CAP-27-4, are answered. Story 44.10 removes both. This plan reads the text under (ax) as: what still
    holds for v7 is carried into the snapshot's dated addendum first, since the snapshot's body is not rewritten.
    Their live pointers move in the same Story: two lines of the notes page, two team-memory records and one hub line.
  - *History: (am) "Judge everything by v7 rules", (an) "Rewrite until clean" and (au) "After the merge; gates flip
    when clean (Recommended)", the route by (bf).* Epic 45 is minted with two Stories, each `blocked` and held until
    the execution pull request has merged and the operator releases it: scribe's requirement lines pass
    `spec_lint.py`, each line changed through `bmad-agent-po` (ruling (n)); and scribe's plans and entries pass
    `tickets.py trace`. The Epic cites `spec-pyforge-steward:CAP-200`, which steward's lane mints in the same change;
    no scribe capability is minted or amended for it. Each Story takes its counts at build, since the rehearsal
    measured warden alone. No dated entry of this Dream and no archive copy is edited by a rewrite Story.
  - *What moves no scribe Story beyond a citation.* (s) "One PR on main first (Recommended)" and (t) "Ride the same PR
    (Recommended)": this change is that pull request, and the notice line in `AGENTS.md` is the lead session's to
    write. This plan reads (t) as starting the freeze of ruling (o) at this change's merge: "Merging it starts the
    freeze" is the choice's text under (t), the session's, and not one of the seven texts (bf) confirms (marked
    2026-12-10, on the independent review).
    (w) "Story's agent, in its worktree (Recommended)": the
    installs stay steward's Stories', and no scribe Story runs one. (af) "To `dropped` (Recommended)" and (aw) "Its
    own count, never done (Recommended)": the compile already yields no node for a `dropped` plan and keeps a `built`
    story in flight. The assumption of 2026-12-06 that a `built` story is still in flight for the compile stands as an
    assumption: (aw) was asked of the fleet board, the dossier and the roadmap, and this plan reads its label as
    agreeing.
  **For scribe:** this entry binds `spec-pyforge-scribe`. No capability is minted. Seven are amended: `CAP-2`,
  `CAP-13`, `CAP-27`, `CAP-28`, `CAP-32` and `CAP-35`, each `shipped` for its built part with its new clause unbuilt
  until its Story lands, and `CAP-38`, `ready` and never built. `CAP-28` moves by one clause: its success names
  scribe's compiled skill by a `.claude/skills/` path, and Story 44.11 re-points that reader with scribe's others
  (ruling (bd)). The PRD amends FR-16, FR-53, FR-57, FR-58 and FR-59 in place and
  registers none. Epic 44 keeps its eleven Stories and their keys; Stories 44.3, 44.7 and 44.10 are retitled, and a
  key keeps the slug of the title it was minted with. Epic 45 is new, with Stories 45.1 and 45.2. The `SPEC.md` render
  is prepared as a script with a `--check` mode and is not written by this entry's session.
  **Constraints:** those of the entry above hold, and: a ruling is cited by its label; no `SPEC.md` and no ledger is
  edited by hand, and no `blocked` key is flipped; scribe writes no real folder into a harness folder and no link at
  all, the links being the Skills CLI's and steward's Story 164.9's; the layout and its check are steward's and are
  not repeated in scribe's suite; the prefix table is cited from steward's Story 164.4 and never copied; a dated
  record keeps its paths and ids as written; no rewrite Story edits a dated Dream entry or an archive copy.
  **Still the operator's** (not asked on 2026-12-07; each is decided on the artifact its Story produces): (1) the
  wording of the rewritten lines of `AGENTS.md` and of the refreshed block (Story 44.5; the memlog's question
  OQ-CAP-27-3); (2) each archive of a team-memory record (Story 44.9; OQ-CAP-38-1), the two records of Story 44.10
  among them; (3) the release of every Story. Also open, and not scribe's to rule: every prefix's spelling, and
  whether the retirement under (bd) names the script this plan reads it to name. Owner `spec-pyforge-scribe`.
  **Answered 2026-12-10.** Ruling (bh), 'Answer the three now', put (1) and (2) to the operator, recorded on
  `docs/dreams/pyforge-steward.md`, the entry 'The operator answers what the plan of the move to BMAD v7 left open'.
  (1) By (bj), 'You, in the Story's session (Recommended)': Story 44.5 shows the operator the rewritten lines and the
  whole refreshed block with its ledger before its commit, and the operator approves them in that session; the
  separate review session then checks them. (2) By (bk), 'Only where the rule has no v7 form (Recommended)': a record
  is archived only where the thing its rule governs is gone in v7 with no counterpart, and one whose rule still holds
  under a v7 name is re-pointed in place or recaptured; Story 44.9 still shows its table first. What follows each
  label is the choice's text, the session's. (3) stays the operator's. The memlog's questions OQ-CAP-27-3 and
  OQ-CAP-38-1 are closed.
  **On review, 2026-12-10.** The independent review of this change (three reviewers) found three things in scribe's
  part, and the fix round of that day changes them and one more. (1) `CAP-27` wrote Tier 3's path with a bare
  station name; it reads `_bmad-output/projects/pyforge-<station>/implementation-artifacts/`, the form
  `spec-pyforge-core` writes (a memlog correction, rendered). (2) This entry and Epic 44's block stated the start of
  the freeze as following from the labels (s) and (t); it is this plan's reading of (t), and both now mark it so.
  (3) The on-trigger page's freeze bullet gave ruling (o) an allowance its text does not hold: "code fixes still
  land" is (o)'s text, and that their `Surface reconcile` memlog lines land with them is the session's reading, from
  the re-review of 2026-12-07; the page says so. (4) Not a finding on scribe, and the round's rule for every rewrite
  Story: Story 45.2 had a plan gain from git a value git can show. By v7's own migration rule a `baseline_revision`
  is kept only where the record holds a trustworthy one, a missing one is listed and never inferred, and neither
  `tickets.py trace` nor `spec_lint.py` reads the field; Story 45.2 now follows that rule (the session's reading of
  (an), "Rewrite until clean", recorded on `docs/dreams/pyforge-steward.md`), which `spec-pyforge-steward:CAP-200`
  states once. Story 45.1 also says that no id is split. Ruling (bl), 'Prefixed REQ ids (Recommended)', of the same
  day moves no scribe text: none stated the `R<n> (FR-<n>)` form for a requirement line a conversion derives from a
  PRD. The operator approved the round's renders of four Specs, scribe's among them: 'Approve the four
  (Recommended)'. No capability is minted, no status moves and no key moves.
- **2026-12-12** — Stories 44.8 and 44.7 are built and `done` on the branch of the move to BMAD v7. A meta-test,
  `src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py`, holds live team memory to
  CAP-38's rule with a closed list of retired names and a kept list of 19 rows, which Story 44.9 archives. The
  curated skill links are retired (CAP-27): `scripts/harness_projection.py` renders only the Cursor rule, and the
  parity module reads the one real skill tree and the seven harnesses of the module set. One session built both
  Stories and another reviewed them, as the operator's ruling of 2026-12-12 allows ('Group by station
  (Recommended)', recorded on `docs/dreams/pyforge-steward.md`), and the lead session wrote `done` under the
  operator's standing word of 2026-12-11, 'Claude merges waves (Recommended)'. A decision of the lead session, not
  the operator's words: the render that drops CAP-27's `(unbuilt; Story 44.7)` tags and takes the two skill-tree
  globs off scribe's surface waits for steward Story 164.11, so that the files under `.agents/skills/` are never
  governed by no Spec. No capability is minted and no `blocked` key moves.
- **2026-12-12** — Story 44.3 is built and `done` on the branch of the move to BMAD v7: `scribe catalog bmad-estate`
  derives the installed modules, their versions and their skills from `skills-lock.json`, the module records and the
  one real skill tree, and `bmad-estate-check` exits 0 again (it exited 2 on the missing v6 manifest). A separate
  review passed it. Three decisions of the lead session, made under the operator's standing word of 2026-12-11,
  'Pre-approve, keep final gate (Recommended)', and not the operator's words. (1) CAP-32's last clause and the
  Story's Then judge the lines the generator itself writes; a cell of steward's adoption register is quoted as it
  reads, since the catalog derives and never decides. The register still names the v6 manifest and four retired
  skill families in five rows; that upkeep is a deferral row, with steward's register test to be restated in the
  same change. (2) A `bmod-*` folder is a module's record and never a skill, and a record with no `skills` key is a
  module of one skill, as v7's own reader has it. (3) The scribe skill 0.1.3 is re-anchored in place; Story 44.11
  rebuilds what it still says of the old reader. The render of CAP-32's amended clause, and of its four
  `(unbuilt; Story 44.3)` tags, waits with CAP-27's for steward Story 164.11, a decision of the lead session.

## 2026-10-26 — Dream — PyForge Scribe: Team Memory Management (folded from pyforge-scribe-team-memory)

*Folded 2026-10-26 under spec-one-chain-per-station CAP-11 (Story 28.1). The body below is `docs/dreams/pyforge-scribe-team-memory.md`, verbatim, with its headings demoted one level and its 2026-09-17 fold banner left out; the file moved to `archive/docs/dreams/pyforge-scribe-team-memory.md`.*

> **Superseded.** This Dream proposes a team-memory system for Scribe — structured
> frontmatter entries, `/remember` capture, promotion review, automatic context loading,
> a compact `MEMORY.md` index. [`docs/dreams/pyforge-scribe.md`](pyforge-scribe.md)
> (status: specified) already owns this exact scope via `spec-pyforge-scribe` and the
> pre-existing `spec-team-memory` it absorbed 2026-07-25. Scribe's `epics.md` already
> carries the stories this dream would duplicate — Epic 1 "Team Memory — Capture &
> Promotion" (Story 1.1 `scribe capture` + frontmatter schema parity, Story 1.2 `CLAUDE.md`
> wiring so "every session starts already knowing what the team knows", Story 1.3
> proposal-then-confirm promotion using the team-relevance test "would a day-1 contributor
> benefit from this rule?") and Epic 2 "Knowledge Graph — Compile & Recall" (the
> pattern-discovery capability this dream's Problem section calls for). Created 2026-08-02
> in a bulk commit later found to contain fabricated content elsewhere in the same commit;
> retired same day rather than spec'd as new work. See `spec-pyforge-scribe-team-memory`
> for the retirement record.

## PyForge Scribe — Team Memory Management

### Vision

**Scribe** manages team memory and shared knowledge — capturing decisions, project context, team feedback, and reference material in structured, reviewable prose that every contributor (human or agent) can learn from.

**The ask**: Build a memory system that makes every decision auditable, every lesson carried forward, and every contributor's context shareable without losing nuance to automation.

### Problem

- **Knowledge evaporates.** A contributor solves a hard problem; the solution lives in a closed Slack thread. Next contributor reinvents the wheel.
- **Context is scattered.** Project state in PRs, decisions in issues, feedback in code reviews, lessons in wikis. No single source of truth.
- **AI agents have amnesia.** Claude Code can solve a problem brilliantly today; tomorrow a new session starts with no context. Valuable patterns are lost.
- **Onboarding is slow.** New team members drown in Slack history. No structured narrative of "here's what we've learned."
- **Feedback is reactive.** Issues are caught in code review repeatedly. The feedback is written three times; the pattern is never named or systematized.

### Realization

**Scribe** delivers:

1. **Structured Memory** — YAML frontmatter + prose body. Type (user/project/feedback/reference), tags, related memories, and dates. Queryable, versionable, git-tracked.

2. **Automatic Capture** — When a contributor finds a gotcha or a solution, they use `/remember [type]` inline. Scribe scaffolds the entry; they fill in the reasoning.

3. **Team Layers** — User memory (auto-memory per Claude Code session) → team memory (promoted after review). Only team-relevant entries live in the tracked tier.

4. **Memory Promotion** — Stories with team relevance go through editorial review. "Is this a pattern, or just today's frustration?" Team review decides.

5. **Context Loading** — Agents load all team memory automatically. Claude Code starts a session already knowing the team's feedback, the project's patterns, the shared gotchas.

6. **Memory Index** — Concise index (MEMORY.md) with links to full entries. 200-line compact view; detail lives in linked files.

### Success Criteria

- ✅ **Capture**: Every session surfaces 3+ memory candidates automatically
- ✅ **Promotion**: Team feedback loop works; entries get promoted after review
- ✅ **Context**: Agents load team memory on startup; context shapes their behavior
- ✅ **Searchability**: Memories indexed and queryable; pattern discovery takes <1 min
- ✅ **Governance**: Memory is git-tracked, auditable, and reviewed like code
- ✅ **Narrative**: New contributor reads MEMORY.md and can orient themselves in 10 min

### Acceptance

Scribe is done when:
1. All 8 PyForge stations have team memory directories with 20+ entries each
2. Memory promotion workflow proven: 10+ entries promoted through review
3. Agents load memory on startup and reference it in decisions
4. Pattern detection working: queries surface related memories for similar problems
5. Onboarding time cut by 50%: new contributor oriented in 10 min via MEMORY.md
6. Retention proven: memories prevent 80%+ of repeated gotchas in future sessions

## 2026-10-26 — One owner for “where is this symbol?” (folded from scribe-code-navigation-owner)

*Folded 2026-10-26 under spec-one-chain-per-station CAP-11 (Story 28.1). The body below is `docs/dreams/scribe-code-navigation-owner.md`, verbatim, with its headings demoted one level and its 2026-09-17 fold banner left out; the file moved to `archive/docs/dreams/scribe-code-navigation-owner.md`.*

## One owner for “where is this symbol?”

### The Dream

Agents ask structure questions and get two answers: Scribe `code:`
AST nodes and Marshal `codegraph.db`. That split wastes tokens and
will copy into python-foundry if we move the tree first.

The Dream is **one navigation owner**. Marshal codegraph answers
symbols. Graphify `code:` stays a derived extra for `index report`,
`--mode code`, and the foundry move-list.

### What it looks like when real

- Session instructions say: symbols → codegraph, not
  `scribe recall --mode code`.
- Default recall still omits `code:`.
- Graphify is not deleted.
- Unifying CAP-14 (pgvector / semantic) is a different decision.

### Constraints / Non-goals

- Do not run `codegraph install --target claude` (fights Marshal
  `mcp_servers`).
- Do not nightly-graphify `recipes/` or the repo root.
- Do not flip Epic 44 `blocked` from this Dream.

### Kinships

[[pyforge-scribe]] · [[scribe-knowledge-layers]] ·
[[marshal-token-economy]] · `intelligence-before-foundry`

### Realization log

- **2026-09-13** — Operator accepted the CAP-14 (later-caps) ruling.
  Spec `spec-scribe-code-navigation-owner`; Epic 17 Story 17.1.
  Reminted in worktree `hub-scribe-17-mint` (primary untracked drafts
  were not the source of record).

## 2026-10-26 — The nightly graph still knows the code (folded from scribe-graphify-nightly-currency)

*Folded 2026-10-26 under spec-one-chain-per-station CAP-11 (Story 28.1). The body below is `docs/dreams/scribe-graphify-nightly-currency.md`, verbatim, with its headings demoted one level and its 2026-09-17 fold banner left out; the file moved to `archive/docs/dreams/scribe-graphify-nightly-currency.md`.*

## The nightly graph still knows the code

### The Dream

The knowledge graph this repo already compiles every night should still contain
the code surface in the morning. Today it does not. `scribe graph compile` is a
full rebuild. The graphify ingest that writes `code:` nodes is an opt-in extra.
The 02:30 trigger runs the lean compile, so every scheduled night throws away
whatever `scribe index build` wrote the day before.

Worse, the extra cannot run against the graphifyy this estate actually
installs. After `collect_files` loads `graphify.extract` the package attribute
is the **submodule**, and `graphify.extract(...)` raises `TypeError`. The
official `scribe index build` verb in the `pyforge-scribe` env exits 2 for
missing `graphifyy`; even when that package is on `PYTHONPATH`, the call dies
on the submodule shadow.

The Dream is one scheduled rebuild that keeps memory, memlogs, git, retros,
transcripts, **and** the station-package AST graph in the same store — without
turning every interactive `scribe graph compile` into a 60-second ingest, and
without a second graph product.

### What it looks like when real

- `scribe index build` against `src/shared/packages/` completes through the
  GraphStore persist port on the real `graphify` package.
- The 02:30 trigger's compile keeps `code:` nodes. A morning `graph.json` is
  not smaller than last night's by thirty thousand nodes.
- An interactive compile with `SCRIBE_GRAPHIFY_EXTRA` unset still skips the
  extra (air-gap default). An operator can still force the extra off on the
  trigger with an explicit `0`.

### Constraints / Non-goals

- No parallel store. Code nodes write through `open_graph_store`, same as
  Story 6.1.
- No foundry-root `graphify-out/`.
- Not a GitHub Actions workflow (Epic 8 HARD boundary).
- Not a new GraphStore engine.

### Kinships

[[pyforge-scribe]] (owner; CAP-2 already names the optional seventh graphify
surface) · [[scribe-mines-raw-session-transcripts]] (the last compile-surface
currency gap) · [[pyforge-unifying-strategy]] (realization gate: built is not
in effect) · [[deck-family-currency]] (Herald owns `facts.yaml` derivation;
Scribe compiles those ledgers as `doc` nodes — never the presentations/ export
tree)

### Realization log

- **2026-09-13** — Dream captured and specified the same morning. Spec
  `spec-scribe-graphify-nightly-currency` (`ready`, CAP-1/CAP-2) lives under
  pyforge-scribe. Decomposed as Epic 8 Story 8.2; durable story spec
  `spec-8-2-the-nightly-compile-keeps-the-graphify-code-surface.md`. Sprint
  tracking regenerated via `sprint_plan.py generate`; ledger key
  `8-2-the-nightly-compile-keeps-the-graphify-code-surface` is `done`.
- **2026-09-13** — Operator: fact ledgers should be added. CAP-3 + Story 8.3
  (`spec-8-3-herald-fact-ledgers-join-the-compile.md`); compile reads
  `presentations/<slug>/facts.yaml` as `doc` nodes. Kinship
  `deck-family-currency`.

## 2026-10-26 — The code map covers the host and factory scripts, not the recipe warehouse (folded from scribe-graphify-target-list)

*Folded 2026-10-26 under spec-one-chain-per-station CAP-11 (Story 28.1). The body below is `docs/dreams/scribe-graphify-target-list.md`, verbatim, with its headings demoted one level and its 2026-09-17 fold banner left out; the file moved to `archive/docs/dreams/scribe-graphify-target-list.md`.*

## The code map covers the host and factory scripts, not the recipe warehouse

### The Dream

Nightly extra-on compile already keeps `code:` nodes for
`src/shared/packages/`. Agents asking about the Django host or a pixi
helper still miss, because those trees were never on the list. Widening
the default to the repo root — or to `recipes/` — recreates the cost
bound Story 3.3 / 8.2 exist to hold.

The Dream is an **explicit target list**: station packages, the platform
host, and `scripts/`. Missing optional dirs are silent. `recipes/` and
`.` stay off the list.

### What it looks like when real

- Extra-on compile ingest walks `src/shared/packages/`, `src/platform/`,
  and `scripts/` when those directories exist.
- A fixture with `recipes/` present still produces no `code:` citation
  under `recipes/`.
- `scribe index build` with no `--target` uses the same list.
- An explicit `--target` stays one path.
- Extra-off compile is unchanged (zero `code:` nodes).

### Constraints / Non-goals

- Do not add `recipes/` or the repo root to the default list.
- Do not turn the extra on by default.
- Do not decide CAP-14 (graphify `code:` vs `codegraph.db`).

### Kinships

[[pyforge-scribe]] · [[scribe-knowledge-layers]] ·
[[scribe-graphify-nightly-currency]]

### Realization log

- **2026-09-13** — Hoisted parked CAP-8. Spec
  `spec-scribe-graphify-target-list`; Epic 15 Story 15.1.

## 2026-10-26 — The story you are on is in the graph; the ones you finished are not (folded from scribe-in-flight-story-specs)

*Folded 2026-10-26 under spec-one-chain-per-station CAP-11 (Story 28.1). The body below is `docs/dreams/scribe-in-flight-story-specs.md`, verbatim, with its headings demoted one level and its 2026-09-17 fold banner left out; the file moved to `archive/docs/dreams/scribe-in-flight-story-specs.md`.*

## The story you are on is in the graph; the ones you finished are not

### The Dream

Folder `SPEC.md` files already compile when they are `ready` or
`in-progress`. Per-story specs — the atomic SM→dev handoff — do not.
An agent mid-story asking “what does 10.1 actually bind?” gets silence,
or would get every historical `spec-2-1-…` if we globbed the folder.

The Dream is **in-flight only**. A story spec joins the compile as `doc`
when that project's tracked sprint ledger says the story is
`ready-for-dev`, `in-progress`, or `review`. Frontmatter on those files
is stale (`ready-for-dev` on stories that have been `done` for months).
The ledger is the filter. Done and backlog stay out.

### What it looks like when real

- A ledger row `10-1-…: in-progress` plus
  `planning-artifacts/specs/spec-10-1-….md` becomes one `doc:` node.
- The same file with ledger `done` produces no node, even if frontmatter
  still says `ready-for-dev`.
- A project with no ledger, or every story `done`, compiles zero
  story-spec nodes and no warning.

### Constraints / Non-goals

- Do not ingest the historical corpus. Do not use frontmatter as the
  in-flight oracle.
- Do not compile folder `SPEC.md` here (already CAP-3).
- Do not compile `prd.md` / `epics.md` bodies (CAP-7, parked).

### Kinships

[[pyforge-scribe]] · [[scribe-knowledge-layers]]

### Realization log

- **2026-09-13** — Hoisted parked CAP-6. Spec
  `spec-scribe-in-flight-story-specs`; Epic 10 Story 10.1.
- **2026-09-13** — CAP-1 realized in Story 10.1: ledger-filtered compile.

## 2026-10-26 — The graph is layered knowledge, not one bag (folded from scribe-knowledge-layers)

*Folded 2026-10-26 under spec-one-chain-per-station CAP-11 (Story 28.1). The body below is `docs/dreams/scribe-knowledge-layers.md`, verbatim, with its headings demoted one level and its 2026-09-17 fold banner left out; the file moved to `archive/docs/dreams/scribe-knowledge-layers.md`.*

## The graph is layered knowledge, not one bag

### The Dream

The estate already compiles a knowledge graph every night. Agents still do not
know what to ask, and the one consumer that works (Marshal planning-graph)
never sees most of what the compile writes. Thirty-seven thousand AST nodes
sit in the same candidate list as seven team-memory decisions. Retros are a
filename glob. Stale flags fire on a compile that just read the file. Dreams
and five-field SPECs — the contract this repo claims to run on — are absent.

The Dream is **layered knowledge**: policy stays in `AGENTS.md` and skills;
decisions stay in team memory; contracts (active Dreams, ready SPECs, Herald
fact ledgers) compile as `doc`; planning memlogs stay the Marshal slice;
code stays in the store for navigation extras and `scribe recall --kind code`,
never as the default answer. Marshal `codegraph` owns structure-graph
navigation. Archive, test fixtures, and implementation-artifacts are not
fleet truth.

### What it looks like when real

- A full rebuild does not mark just-read sources stale.
- `scribe recall "why…"` cites memory, a Dream, a SPEC, a fact ledger, or a
  memlog — not a graphify label.
- Marshal `context retrieve --scope` still grounds on that project's
  planning tree.
- Nightly still keeps `code:` nodes; default recall does not serve them.
- An agent session knows to run `scribe recall` for decisions and not to
  treat the AST dump as policy.

### Constraints / Non-goals

- No second GraphStore. Code still writes through `open_graph_store`.
- No `docs/**` dump, no `recipes/`, no presentations export tree.
- Cocoindex stays on `scribe index refresh`, not `compile_graph`.
- Do not replace Marshal `codegraph.db` with graphify recall.

### Kinships

[[pyforge-scribe]] · [[scribe-graphify-nightly-currency]] ·
[[deck-family-currency]] · [[marshal-token-economy]] ·
[[pyforge-unifying-strategy]]

### Realization log

- **2026-09-13** — Operator accepted the layered-knowledge recommendation
  (hygiene, named surfaces, kind-filtered recall, session path). Spec
  `spec-scribe-knowledge-layers` under pyforge-scribe; Epic 8 Stories 8.4–8.6
  (8.3 fact ledgers already minted on the currency Dream).
- **2026-09-13** — Parked later CAPs recorded in
  `planning-artifacts/specs/spec-scribe-knowledge-layers/later-caps.md`
  (CAP-6–CAP-14). Not in the five-field contract; do not implement until
  hoisted + Story-minted.
- **2026-09-13** — CAP-4/CAP-5 realized in Stories 8.5–8.6: default recall
  omits `code:`; `AGENTS.md` session path (outside `bmad:context`).
- **2026-09-13** — Parked CAP-10 hoisted to Dream
  `scribe-marshal-fact-visibility` / Spec
  `spec-scribe-marshal-fact-visibility` (Story 9.1).
- **2026-09-13** — Parked CAP-6 hoisted to Dream
  `scribe-in-flight-story-specs` / Spec
  `spec-scribe-in-flight-story-specs` (Story 10.1).
- **2026-09-13** — Parked CAP-9 hoisted to Dream
  `scribe-recall-stale-between-nightlies` / Spec
  `spec-scribe-recall-stale-between-nightlies` (Story 11.1).
- **2026-09-13** — Parked CAP-12 hoisted to Dream
  `scribe-portal-recall-defaults` / Spec
  `spec-scribe-portal-recall-defaults` (Story 12.1).
- **2026-09-13** — Parked CAP-7 hoisted to Dream
  `scribe-planning-pointers` / Spec
  `spec-scribe-planning-pointers` (Story 13.1).
- **2026-09-13** — Parked CAP-13 hoisted to Dream
  `scribe-named-docs` / Spec
  `spec-scribe-named-docs` (Story 14.1).
- **2026-09-13** — Parked CAP-8 hoisted to Dream
  `scribe-graphify-target-list` / Spec
  `spec-scribe-graphify-target-list` (Story 15.1).
- **2026-09-13** — Parked CAP-11 hoisted to Dream
  `scribe-recall-modes` / Spec
  `spec-scribe-recall-modes` (Story 16.1).

## 2026-10-26 — Dispatch cites the same numbers the poster already shows (folded from scribe-marshal-fact-visibility)

*Folded 2026-10-26 under spec-one-chain-per-station CAP-11 (Story 28.1). The body below is `docs/dreams/scribe-marshal-fact-visibility.md`, verbatim, with its headings demoted one level and its 2026-09-17 fold banner left out; the file moved to `archive/docs/dreams/scribe-marshal-fact-visibility.md`.*

## Dispatch cites the same numbers the poster already shows

### The Dream

Herald already derives `presentations/<slug>/facts.yaml`. Scribe already
compiles each ledger as a `doc:` node. An unscoped `scribe recall` can hit
those citations. Marshal planning-graph retrieve cannot: `--scope <slug>`
admits only `_bmad-output/projects/<slug>/`, so the fact ledger sits
outside the candidate list.

The Dream is **identity visibility**. When retrieve asks for
`pyforge-scribe`, that project's own `presentations/pyforge-scribe/facts.yaml`
is a legal citation — not every deck, not the export tree, not a second
`--facts` flag that Marshal would have to learn.

> A number the poster already shows should be recallable under the same
> slug the loop is scoped to.

### What it looks like when real

- `scribe recall "…" --scope pyforge-scribe` can cite
  `presentations/pyforge-scribe/facts.yaml`.
- `--scope pyforge-scribe` still excludes `presentations/pyforge-warden/facts.yaml`
  and every path that is not that project's planning tree or that one ledger.
- Marshal `context retrieve` keeps passing `--scope` only. No new argv.

### Constraints / Non-goals

- Identity slug only. No alias table (`pyforge-unifying-strategy` /
  `pyforge-genesis` stay unscoped-only until a later mapping CAP).
- Do not widen `--scope` to `presentations/` or the export tree.
- Do not change compile. Do not replace Herald as the ledger owner.

### Kinships

[[pyforge-scribe]] · [[scribe-knowledge-layers]] ·
[[deck-family-currency]] · [[marshal-token-economy]]

### Realization log

- **2026-09-13** — Hoisted parked CAP-10 from
  `spec-scribe-knowledge-layers/later-caps.md`. Spec
  `spec-scribe-marshal-fact-visibility`; Epic 9 Story 9.1.
- **2026-09-13** — CAP-1 realized in Story 9.1: identity citation rule in
  `recall.py`.

## 2026-10-26 — Scribe reaches past curated memory into the raw session transcripts underneath it (folded from scribe-mines-raw-session-transcripts)

*Folded 2026-10-26 under spec-one-chain-per-station CAP-11 (Story 28.1). The body below is `docs/dreams/scribe-mines-raw-session-transcripts.md`, verbatim, with its headings demoted one level and its 2026-09-17 fold banner left out; the file moved to `archive/docs/dreams/scribe-mines-raw-session-transcripts.md`.*

## Scribe reaches past curated memory into the raw session transcripts underneath it

### The Dream

Scribe already promotes personal memory into the team's shared knowledge: `scribe capture
--promote` (Story 1.3, shipped) scans a contributor's **curated** personal auto-memory
(`~/.claude/projects/<repo>/memory/*.md`) and proposes team-relevant entries for
`.claude/memory/`. That closes one gap. It leaves a deeper one open: curated memory is
itself a filter — only what an agent judged worth writing down, in the moment, survives
into it. Everything discussed in a session but never promoted even to *personal* memory —
an idea floated and dropped, a design considered and rejected, a fact mentioned once in
passing — exists only in that session's raw transcript, and nothing scans those.

Confirmed live, 2026-08-15: this repo's own personal-memory directory holds 22 raw session
transcripts (`.jsonl`, 161MB total) alongside its curated `.md` files. Every one of those
transcripts is a superset of whatever got curated from it. Scribe's own planned Epic 2
knowledge-graph compile sources (per this Dream's own text: "git history, memlogs, retros,
CHANGELOGs, `docs/dreams/`") don't currently name these transcripts either — so even the
NEXT layer of Scribe, once built, would still miss this. The mechanism to recover from them
already exists as precedent, just not as a systematized capability: CLAUDE.md's own "Story
specs are durable" recovery-source hierarchy names Claude Code session transcripts as the
highest-fidelity recovery source, and it is how pyforge-warden's 13 lost story specs were
actually recovered verbatim on 2026-07-25 — proof the raw signal is real and recoverable,
done once by hand, never generalized.

### Whose job this is

Squarely Scribe's, by its own already-written charter — no investigation needed the way
[[bmad-method-core-upgrade]] needed one. Scribe's Dream states outright: "what the team
knows, every agent and every session knows... knowledge is lossy; the graph is there;
nobody writes it down." A raw session transcript IS exactly the un-written-down knowledge
that Dream already claims as its territory; this is a depth extension of `scribe capture
--promote`'s already-shipped mechanism (mine one layer deeper) and a new named source for
the not-yet-built Epic 2 compile step, not a new station or a new charter.

### What it looks like when real

- `scribe capture --promote` (or a sibling verb) gains a mode that scans raw session
  transcripts, not just curated personal memory — proposing candidate team-relevant facts
  it finds THERE that never made it into a curated entry, with the same proposal-then-
  confirm discipline the existing promote path already uses (never silently promotes).
- Epic 2's compile step, when built, lists session transcripts as a named source alongside
  git history/memlogs/retros/CHANGELOGs — so `scribe recall` can eventually answer "what did
  we discuss about X" even when X was never curated by any agent in the moment.
- A contributor (human or agent) can ask "did we already talk about this" and get a real
  answer grounded in what was actually said, not just what someone remembered to write down
  — closing the exact loss mode [[sentinel]] originally diagnosed, at the layer underneath
  where Scribe currently stops.

### What is real

**Built and exercised** — *corrected 2026-09-09 (fleet readiness pass); the superseded
2026-08-15 reading was "Nothing yet. `scribe capture --promote` (Story 1.3) is real but scoped
to curated personal memory only. Epic 2 (the knowledge graph this would extend) is entirely
backlog — 4 of 4 stories, untouched."*

`transcripts.py` (506 lines) mines raw `.jsonl` sessions for un-curated decisions and routes
every candidate through `promote.py`'s proposal-then-confirm gate; `compile.py` carries the same
scan as a named sixth surface (`compile.py:114-117`, `:174-196`), with `transcript:` provenance
citations. Epic 2 is `done` (4/4) and Epic 3 is `done` (3/3). Proof of a real run:
`.claude/data/pyforge-scribe/transcript-scan-cache.json`, alongside a 1.67 MB `graph.json`.

The live surface has outgrown this Dream's own measurement — **27 files / 631 MB** as recorded
for DW-FU-3-2-2, not the "22 files / 161 MB" quoted above and in § *The Dream* — which is
exactly why Story 3.3 added a file-count cap, a total-byte budget (newest files first) and a
per-file timeout before putting the scan on the unattended nightly path.

### Constraints

- Air-gapped by construction, same as the rest of Scribe — no outbound calls, matching the
  existing capture/compile/recall discipline.
- Must not raw-dump transcript content into team memory — 161MB of tool-call noise across
  22 sessions needs the SAME curation discipline the existing `--promote` path already has
  (propose, don't silently promote; team-voice rewrite; provenance citation), not a bigger,
  noisier version of the same problem it's trying to solve.
- Provenance matters more here, not less — a fact recovered from a raw transcript needs to
  cite which session/turn it came from, the same way the existing mechanism's "every graph
  node traces back to the source file or commit" already requires for committed sources.

### Non-goals

- Not re-scoping Epic 1/2's own already-planned sequencing — this is a new source for the
  SAME planned compile step, not a reason to reorder Scribe's existing backlog.
- Not a real-time/live transcript-watching capability — mining PAST transcripts (a sweep,
  or an on-demand `--promote`-style scan), not live capture during an active session (that's
  what `scribe capture` already does, from the agent's own in-session judgment).

### Kinships

[[pyforge-scribe]] (owner, the charter this Dream extends) · [[pyforge-scribe-team-memory]]
· [[sentinel]] (the original knowledge-loss diagnosis this closes one more layer of) ·
[[dashboard-velocity-captures-hand-driven-work]] / [[bmad-method-core-upgrade]] (captured
the same session this gap itself was noticed, from the same underlying observation: things
discussed but not carried forward).

### Realization log

- **2026-08-15** — Dream captured. Surfaced when the user asked how to scan across all
  prior Claude session memory for pyforge-related content, noting conversational ideas get
  lost when not explicitly saved. Investigation confirmed raw transcripts exist and are
  greppable (22 files, 161MB, this repo's own personal-memory directory) but nothing scans
  them systematically — `scribe capture --promote` only reaches curated personal memory, one
  layer up from where this gap actually lives. Folded into Scribe's own territory per the
  user's explicit direction, rather than treated as a one-off sweep.
- **2026-09-09 (fleet readiness pass — REALIZED)** — `specified → realized`. Epic 3 closed 3/3
  and the criterion is *exercised*, not merely built: the scanner has actually run against this
  machine's transcript store, and `.claude/data/pyforge-scribe/transcript-scan-cache.json`
  (10 KB, 2026-08-27) is the artifact only a real scan produces. The Spec's one open question —
  "incremental by transcript mtime **vs** full sweeps" — was answered as **both**: an
  mtime+size-keyed cache for the incremental half and a triple bound (file-count cap, byte
  budget selecting newest-first, per-file timeout) for the sweep half, sized against the live
  27-file / 631 MB surface rather than this Dream's stale 22-file / 161 MB figure
  (`transcripts.py:25-43`). `spec-scribe-mines-raw-session-transcripts` moves `ready → shipped`
  in the same pass. **One contract collision surfaced and is proposed for amendment upstream:**
  `spec-pyforge-scribe`'s Non-goal — "Scribe never passively mines chat logs, Slack, **or
  session transcripts** for decisions … permanently" — reads as a blanket prohibition this
  Dream's shipped work contradicts; the distinction that actually holds is *ambient* vs
  *deliberate-and-human-gated*, and the Non-goal should be re-worded to say so rather than left
  to be read as a live veto. Recorded on that Spec's memlog this date. **Residual:** the scan is
  invoked by hand — the unattended path exists but no schedule is installed, so "routine
  promotion sweeps" in the Success signal is still aspirational; vessel is scribe **Epic 8**
  (fleet-readiness decision batch 2026-09-09, row C6).

## 2026-10-26 — How-tos and the library catalog are in the graph; the rest of docs/ is not (folded from scribe-named-docs)

*Folded 2026-10-26 under spec-one-chain-per-station CAP-11 (Story 28.1). The body below is `docs/dreams/scribe-named-docs.md`, verbatim, with its headings demoted one level and its 2026-09-17 fold banner left out; the file moved to `archive/docs/dreams/scribe-named-docs.md`.*

## How-tos and the library catalog are in the graph; the rest of docs/ is not

### The Dream

Active Dreams already compile. Agents still ask “which pixi task?” and
“is this library in the catalog?” Those answers live in named Diátaxis
how-tos and in `library-llms-full.md`. Opening `docs/**` would drown
recall in dreams, legacy specs, governance, intake, and explanation
novels.

The Dream is **named extras only**. How-to guides join as ordinary
`doc` nodes. The library catalog joins as a heading extract — the 73k
file stays SoT on disk.

### What it looks like when real

- `docs/how-to/pixi-tasks.md` compiles as one `doc:` node with its
  body (each how-to is small).
- `docs/how-to/README.md` does not.
- `docs/reference/library-llms-full.md` compiles as a pointer whose
  text lists the `##` sections and does not contain a unique sentence
  from the catalog body.
- `docs/explanation/`, `docs/tutorials/`, `docs/specs/`,
  `docs/governance/` stay out.
- A missing `docs/how-to/` or missing catalog file is zero extra nodes
  and no warning.

### Constraints / Non-goals

- Never `docs/**`. Dreams stay on the existing CAP-3 surface.
- Do not ingest the wholesale library catalog body.
- Do not add cocoindex to compile. Do not open CAP-8 graphify targets.

### Kinships

[[pyforge-scribe]] · [[scribe-knowledge-layers]] ·
[[scribe-planning-pointers]]

### Realization log

- **2026-09-13** — Hoisted parked CAP-13. Spec
  `spec-scribe-named-docs`; Epic 14 Story 14.1.

## 2026-10-26 — Where is the PRD?" is a pointer, not forty-six thousand tokens (folded from scribe-planning-pointers)

*Folded 2026-10-26 under spec-one-chain-per-station CAP-11 (Story 28.1). The body below is `docs/dreams/scribe-planning-pointers.md`, verbatim, with its headings demoted one level and its 2026-09-17 fold banner left out; the file moved to `archive/docs/dreams/scribe-planning-pointers.md`.*

## "Where is the PRD?" is a pointer, not forty-six thousand tokens

### The Dream

Folder SPECs and in-flight story specs already compile. The planning
novels — Brief, PRD, Architecture spine, `epics.md` — do not. An agent
asking where the PRD lives should get a path, a status, and the FR/AD
list. Serving the wholesale body recreates the token failure Marshal
already forbids (`*prd*` / `*epic*` loads).

The Dream is **pointer or extract**. One `doc` node per named artifact.
Title, path, status. FR / AD / epic-and-story headings when they are
there. Never the prose.

### What it looks like when real

- `planning-artifacts/prds/<chain>/prd.md` compiles as a pointer whose
  text names `FR-1` … and never contains a unique sentence from the
  body.
- Canonical `epics.md` compiles the same way (Epic / Story headings
  only). `epics-<chain>.md` stays out.
- Architecture is the spine (`ARCHITECTURE-SPINE.md` or a root
  `architecture.md`), not the adjacent novels.
- A missing planning tree is zero nodes and no warning.

### Constraints / Non-goals

- Do not ingest wholesale PRD / epics / architecture bodies.
- Do not compile research, addenda, test-architecture, or folder
  `SPEC.md` here (already CAP-3 / CAP-6).
- Do not add cocoindex to compile. Do not open `docs/**`.

### Kinships

[[pyforge-scribe]] · [[scribe-knowledge-layers]] ·
[[scribe-in-flight-story-specs]] · [[marshal-token-economy]]

### Realization log

- **2026-09-13** — Hoisted parked CAP-7. Spec
  `spec-scribe-planning-pointers`; Epic 13 Story 13.1.

## 2026-10-26 — Every recall door uses the same default bag (folded from scribe-portal-recall-defaults)

*Folded 2026-10-26 under spec-one-chain-per-station CAP-11 (Story 28.1). The body below is `docs/dreams/scribe-portal-recall-defaults.md`, verbatim, with its headings demoted one level and its 2026-09-17 fold banner left out; the file moved to `archive/docs/dreams/scribe-portal-recall-defaults.md`.*

## Every recall door uses the same default bag

### The Dream

`AGENTS.md` already tells a session to run `scribe recall` without
`--kind`. The portal job and Marshal planning-graph already shell that
CLI. Nothing locks them to inherit CAP-4. A future argv tweak could
pass `--kind code` and put graphify back in the default bag. Cursor
only has the Dream-tier rule; it does not name recall.

The Dream is **one default at every door**. Portal `scribe/recall` and
Marshal `scribe recall` do not pass `--kind`. Cursor has a thin always-on
rule that points at the AGENTS session path. No portal redesign.

### What it looks like when real

- `_grammar_recall` argv is `scribe recall <query>` (or `pyforge scribe
  recall <query>`), never `--kind`.
- `render_scribe_recall_argv` may add `--scope` only.
- `.cursor/rules/scribe-recall.mdc` points at `AGENTS.md` § Scribe recall.

### Constraints / Non-goals

- Do not redesign django-scribe UI. Do not invent recall modes (CAP-11).
- Do not import `pyforge.scribe` from the portal.

### Kinships

[[pyforge-scribe]] · [[scribe-knowledge-layers]]

### Realization log

- **2026-09-13** — Hoisted parked CAP-12. Spec
  `spec-scribe-portal-recall-defaults`; Epic 12 Story 12.1.
- **2026-09-13** — CAP-1 realized in Story 12.1.

## 2026-10-26 — Planning retrieve names --mode planning (folded from scribe-recall-mode-wiring)

*Folded 2026-10-26 under spec-one-chain-per-station CAP-11 (Story 28.1). The body below is `docs/dreams/scribe-recall-mode-wiring.md`, verbatim, with its headings demoted one level and its 2026-09-17 fold banner left out; the file moved to `archive/docs/dreams/scribe-recall-mode-wiring.md`.*

## Planning retrieve names --mode planning

### The Dream

`--mode planning|memory|code` exists on the CLI. Marshal retrieve and
session agents still inherit the default bag, so planning questions
compete with memory and commits. Portal Story 12.1 locked “no
`--kind`” and left modes out on purpose.

The Dream is **wired modes**. Marshal planning-graph retrieve always
passes `--mode planning`. Session agents use `--mode planning` for
decisions. Portal may pass `--mode` from the payload; it does not
invent `--kind`.

### What it looks like when real

- `render_scribe_recall_argv` includes `--mode planning`.
- It still never includes `--kind`.
- It never defaults to `--mode code`.
- `AGENTS.md` session path shows `--mode planning` on the decision
  command.

### Constraints / Non-goals

- Do not change internal `answer(..., mode=)` lexical/semantic.
- Do not make semantic ranking the default.
- Portal stays optional-mode, not forced planning.

### Kinships

[[pyforge-scribe]] · [[scribe-recall-modes]] ·
[[scribe-portal-recall-defaults]]

### Realization log

- **2026-09-13** — Specified as `spec-scribe-recall-mode-wiring`. Story
  18.1 wires Marshal retrieve and the session decision command.

## 2026-10-26 — Ask for planning, memory, or code without inventing --kind bags (folded from scribe-recall-modes)

*Folded 2026-10-26 under spec-one-chain-per-station CAP-11 (Story 28.1). The body below is `docs/dreams/scribe-recall-modes.md`, verbatim, with its headings demoted one level and its 2026-09-17 fold banner left out; the file moved to `archive/docs/dreams/scribe-recall-modes.md`.*

## Ask for planning, memory, or code without inventing --kind bags

### The Dream

`--kind` is enough for CAP-4 (default omits `code:`). Agents and the
portal still invent argv when they want “just the planning tree” or
“just team memory.” Three named modes — `planning`, `memory`, `code` —
are the PyForge wiring shape.

Internal ranking stays `lexical` / `--semantic`. Those are not these
modes.

### What it looks like when real

- `scribe recall "…" --mode planning` only scores `doc` and `memlog`.
- `--mode memory` only scores `memory`.
- `--mode code` only scores `code`.
- No `--mode` and no `--kind` is still the CAP-4 default bag.
- `--mode` and `--kind` together exit 2.
- Unknown `--mode` exits 2.

### Constraints / Non-goals

- Do not change portal argv in this story (CAP-12 already locks no
  `--kind`).
- Do not replace Marshal `codegraph.db` (CAP-14).
- Do not make semantic ranking the default.

### Kinships

[[pyforge-scribe]] · [[scribe-knowledge-layers]] ·
[[scribe-portal-recall-defaults]]

### Realization log

- **2026-09-13** — Hoisted parked CAP-11. Spec
  `spec-scribe-recall-modes`; Epic 16 Story 16.1.

## 2026-10-26 — Yesterday's graph withholds today's commit (folded from scribe-recall-stale-between-nightlies)

*Folded 2026-10-26 under spec-one-chain-per-station CAP-11 (Story 28.1). The body below is `docs/dreams/scribe-recall-stale-between-nightlies.md`, verbatim, with its headings demoted one level and its 2026-09-17 fold banner left out; the file moved to `archive/docs/dreams/scribe-recall-stale-between-nightlies.md`.*

## Yesterday's graph withholds today's commit

### The Dream

A full rebuild flags stale only when the source commit is newer than
that compile's clock. After 02:30 the stored `stale` bit stays false.
Someone lands a decision at noon. Recall still serves last night's
node as current until the next nightly.

The Dream is **recall-time stale**. The store remembers `compiled_at`.
Recall withholds a current node whose source file has a git commit
authored after that stamp. The next nightly rewrite resets the stamp.

### What it looks like when real

- `graph.json` carries `compiled_at`.
- After a post-compile commit to a cited file, `scribe recall` does
  not return that node until the graph is compiled again.
- Commit and transcript nodes stay exempt (no git-trackable file).
- A store without `compiled_at` (older file, PG/plane) keeps today's
  compile-time bit only.

### Constraints / Non-goals

- Do not re-run a full compile on every recall.
- Do not git-log every node up front — check candidates at selection.
- Do not change compile-time CAP-1.

### Kinships

[[pyforge-scribe]] · [[scribe-knowledge-layers]]

### Realization log

- **2026-09-13** — Hoisted parked CAP-9. Spec
  `spec-scribe-recall-stale-between-nightlies`; Epic 11 Story 11.1.
- **2026-09-13** — CAP-1 realized in Story 11.1.

## 2026-10-26 — Sentinel — the AI Software Factory (the ancestor) (folded from sentinel)

*Folded 2026-10-26 under spec-one-chain-per-station CAP-11 (Story 28.1). The body below is `docs/dreams/sentinel.md`, verbatim, with its headings demoted one level and its 2026-09-17 fold banner left out; the file moved to `archive/docs/dreams/sentinel.md`.*

## Sentinel — the graph is the product

### The Dream

The ancestor dream (2026-04-18/19, predating the PyForge model): **Sentinel,
the AI Software Factory.** Its diagnosis — an engineer touches six tools in the
first hour; the knowledge the team runs on (the *why* of code X, rejected
tradeoffs, the 3am runbook) is scattered and lossy; AI without the graph
hallucinates; knowledge-base products sell a better editor when the bottleneck
is the round-trip. Its thesis, four properties:

1. **The graph is the product** — every artifact a node, every reference an
   edge, compiled nightly from the tools the team already uses.
2. **The floor is agentic** — five specialist agents (Analyst, Architect,
   Developer, QA, PO), each owning one shift.
3. **The audit is the contract** — every LLM call an OTel GenAI span, every
   data move an OpenLineage event, every story closed with cited evidence.
4. An **all-local / WASM / air-gapped branch** — the factory where the internet
   isn't.

### What exists (stranded in Design, to be repatriated)

Design project *"LLM Knowledge Bases"* (`fca0375d-…`): Build-Spec **v2.1**
(764 lines, BMAD-METHOD v6.3.x, "Ready for Implementation", Apache-2.0 license
bar), engineering + stakeholder decks, five airgap/WASM audits, the LLM
Knowledge Bases deck (origin: a 2026-04-18 essay on LLM-powered personal
knowledge bases), and an **unshipped `COMMIT_MSG.txt` + `PR_BODY.md`** — the
effort was ready and never landed. Repatriation via the bridge is the first
realization step.

### Lineage — what the descendants took

- Five agents → the six-persona **[[pyforge-charter]]**.
- §19 Kedro · §20 Dagster · §27 BSL · §24 OTel/OpenLineage · §26 La Suite →
  **[[pyforge-atlas]]**'s shipped stack, to the letter.
- Audit-as-contract → **[[pyforge-warden]]** + [[pyforge-marshal]]'s gates.
- §40 Airgap Bundle · license bar · WASM branch → **[[enterprise-airgap]]**.
- The knowledge problem, first organ → **[[team-memory]]**.
- Its design-tokens pipeline (Figma↔JSON↔POTX) → **[[pyforge-herald|modernist-identity]]** /
  **[[pyforge-herald|deckcraft]]**.

**The unbuilt core**: the team knowledge graph compiled nightly from real tools.
That remains this Dream's open claim — **owned, as of 2026-07-23, by the Scribe**
([[pyforge-scribe]]), the persona the crew adopted to carry it.

### Realization log

- **2026-07-25** — **ARCHIVED (absorbed).** The persona's charter passed to
  [[pyforge-scribe]] (*"the graph is the product"*), and the unbuilt
  knowledge-graph core lives on as `src/sentinel/**`, allowlisted in
  `spec_surface_check` until Scribe absorbs it. Archived here rather than left
  in Backlog: it was appearing in **both** places at once — a live `dreamt`
  Dream *and* a hardcoded Archived entry.

- **2026-04-18/19** — essay → decks → Build-Spec v2.1; never landed in a repo.
- **2026-07-23** — rediscovered during the Design-workspace audit; Dream seeded;
  descendants credited.
- **2026-07-23 — evidence repatriated** via the bridge: the never-shipped
  `COMMIT_MSG.txt` (full 39-ADR ledger) + `PR_BODY.md` land in
  `docs/intake/sentinel/` with a provenance README recording etags for every
  deferred artifact (the 764-line Build-Spec pulls byte-exact on activation;
  decks stay Design-native; tokens pipeline lands with deckcraft's intake).
- **2026-07-23 (gist audit)** — the origin essay surfaced: `docs/intake/gists/llm-powered-knowledge-bases-by-andrej-karpathy/` (the Karpathy piece the 2026-04-18 deck was built from).

## 2026-10-26 — Team memory — what the team knows, the agents know (folded from team-memory)

*Folded 2026-10-26 under spec-one-chain-per-station CAP-11 (Story 28.1). The body below is `docs/dreams/team-memory.md`, verbatim, with its headings demoted one level and its 2026-09-17 fold banner left out; the file moved to `archive/docs/dreams/team-memory.md`.*

> **Superseded.** This Dream carried Scribe's shared, version-controlled
> memory layer as a standalone contract — MEM-1 (memory is committed, not
> personal), MEM-2 (recall is scoped, not a dump), MEM-3 (entries carry
> provenance, so a stale one is visibly stale) — inherited from [[sentinel]]'s
> knowledge-graph core when that Dream was absorbed 2026-07-25.
> [`docs/dreams/pyforge-scribe.md`](pyforge-scribe.md) (status: specified)
> now carries this scope directly: MEM-1 is `spec-pyforge-scribe`'s CAP-1
> (`scribe capture` / `--promote` into `.claude/memory/`) plus AD-1
> (append-only, git-committed); MEM-2 is CAP-3's grounded, cited `scribe
> recall <query>`; MEM-3 is CAP-2's per-node source/commit traceability plus
> the Non-goals' compile-time staleness signal. The legacy 10-story
> `docs/specs/claude-team-memory.md` spec this Dream pointed to was already
> absorbed as Scribe's Wave 1 foundation on 2026-07-25; Epic 1 is now 3 of 5
> stories shipped (1.1 package scaffold + capture, 1.2 `CLAUDE.md` wiring,
> 1.3 promotion workflow) and `.claude/memory/` is live in this repo today.
> Consolidated into one Dream 2026-08-02 rather than left as a second live
> contract for the same surface. See `spec-team-memory` for the retirement
> record.

## Team memory — memory that belongs to the team, not one session

**Owning station: the Scribe** ([[pyforge-scribe]], adopted 2026-07-23).

### The Dream

Today's memory is personal: each operator's auto-memory lives outside the repo,
invisible to teammates and to other agents. The dream is a **shared,
version-controlled memory layer** — `.claude/memory/` in the repo itself — where
corrections, conventions, and hard-won context accumulate as team property: any
agent, any operator, any session starts already knowing what the team knows.

### What it looks like when real

- A `.claude/memory/` tree + a `team-memory` skill governing recall, writes,
  dedup, and hygiene (10 waved stories in the spec).
- Clean division: personal memory for personal preference; team memory for team
  truth; Dreams ([[pyforge-charter]]) for aspirations; specs for contracts.
- The distillation pipeline (retros, CHANGELOG, memories) feeding one shared
  brain instead of per-operator silos — the practical antidote to the
  "knowledge is lossy" problem [[sentinel]] diagnosed.

### What is real

- Spec ready: `docs/specs/claude-team-memory.md` (10 waved stories, unstarted).
- The *personal* pipeline it generalizes is mature: 30+ auto-memory entries,
  MEMORY.md indexing, retro discipline.

### Realization log

- **2026-07** — spec authored (ready).
- **2026-07-23** — Dream retro-seeded. Kinship: [[sentinel]] dreamed the team
  knowledge graph at product scale; team-memory is the pragmatic first organ.

## 2026-12-12 — Scribe mints Story 44.12 from the separate review of Story 44.1, and Epic 44 takes two findings

The separate review of Story 44.1 (the compile reads the planning store as the ticket tree) passed it with three
deferrals, which are one Story's worth of work. First, the compile finds in-flight plans itself and counts a plan
that joins no ticket, where core's reader skips it; core's `TicketRow.plan` is the join. Second, the ticket-index
pointer is cut at the 4,000-character pointer bound, so on the real tree the entry titles are dropped for seven of
the eight initiatives (entry counts 103 to 660). Third, the compile catches two exception types only, so a story file
or plan with an invalid UTF-8 byte crashes the whole compile, where the v6 compile read with `errors="replace"`.
Two more findings, read the same day, belong to Stories already minted. Since steward's Story 165.1 the team-memory
record on upgrading BMAD core gives the 6.x command, which is now false. And with the separate review of Story 44.2:
the compiled scribe skill at 0.1.3 was re-anchored in place by that Story, and its `provenance-map.json` still
quotes the signature of `recall_cmd` with the `--scope` help text from before it.

These are decisions of the lead session, made on 2026-12-12 under the operator's standing word of 2026-12-11,
'Pre-approve, keep final gate (Recommended)'. They are not the operator's words.

1. **Story 44.12 is minted in Epic 44**, a fix of effort M, depending on Story 44.1 and on marshal's Story 139.1.
   It takes the three deferrals, each read again at build in the lane where Story 44.1 lands: the compile takes
   in-flight plans from `TicketRow.plan`, every entry title is in the compiled graph under a bound the index owns,
   and a file the compile cannot read is a warning that names it. Its capabilities are `spec-pyforge-scribe:CAP-10`
   and `spec-pyforge-scribe:CAP-20`, the ones Story 44.1 realizes; no capability text moves. It is minted `backlog`,
   not among the Stories the operator released on 2026-12-11 by name; its ledger key is minted through the
   worktree's own feed, and scribe's test matrix is regenerated.
2. **Story 44.9** names the team-memory record that gives the 6.x upgrade command among the records it re-points;
   the operator still sees each list first, as the Story says.
3. **Story 44.11** names, in its And, that the compiled skill at 0.1.3 was re-anchored in place by Story 44.2 and
   that its `provenance-map.json` quotes `recall_cmd` as it was before that Story.

No `blocked` key moves and nothing is pushed.
Owner `spec-pyforge-scribe` (Epic 44).

## 2026-12-12 — Scribe's Stories 44.1 and 44.2 are built and `done`: the compile and the scoped recall read the ticket tree

Scribe's Stories 44.1 and 44.2 are built and `done` on the execution branch of the move to BMAD v7. Story 44.1 makes
`compile_graph` read the planning store as the v7 ticket tree. Through the one store resolver and ticket-tree reader
of `pyforge-core` it takes each ticket's memlog, each epic's retrospective, each initiative ticket that is not `done`
or `dropped`, each in-flight plan, and one pointer each for an initiative's ticket index, each epic ticket and the
main file of each brief, PRD and architecture run folder; the walks exclude `archive-v6`. A new meta-test holds
scribe's package to naming no planning-store path. Story 44.2 makes a scoped recall admit the station's initiative
folder, as the resolver names it, in place of the v6 projects folder.

One separate review of both Stories, in a session apart from the build, passed them with no send-back. A real compile
of the lane's head wrote 1,169 nodes, none of them citing `archive-v6`, `planning-artifacts` or
`implementation-artifacts`. Scribe's package half exits 0 (527 passed, 5 skipped); its live half stays red on the
eight ids it had at the start.

These are decisions of the lead session, made on 2026-12-12 under the operator's standing word of 2026-12-11,
'Pre-approve, keep final gate (Recommended)'. They are not the operator's words.

1. **The ticket-index bound is a deferral, not a send-back.** The compile cuts a ticket-index pointer at the existing
   4,000-character bound, so on the real tree seven of eight initiatives lose their entry titles (their indexes hold
   103 to 660 entries). The Then is met on the kit-built fixture and every epic has its own pointer, so the lead
   session kept it open. Scribe Story 44.12, minted the same day, takes it with the unreadable-file crash and the plan
   that joins no ticket, and switches the compile to `TicketRow.plan`.
2. **The 84 dated retros that leave the compile are no deferral.** 71 sit in the initiatives' own `retros/` folders
   and 13 under `archive-v6/retros/`. CAP-12 as amended says retros are the epic retrospectives of the ticket tree,
   and only marshal and warden have them (11 nodes). The lead session names the count in the operator's wave report.
3. **The 14 live `spec-*/SPEC.md` folders wait for the fold.** CAP-13's words that the conversion archives them are
   false until steward Story 164.4 folds them; the lead session checks the compile after the fold.
4. **An unknown scope slug keeps its own fact ledger** and admits nothing of the store, because two decks carry a
   ledger under a slug that names no station. The guild's initiative, which has no `tickets/tickets.toml`, yields no
   ticket-index pointer, which is correct. The `--scope` help text of `scribe recall` was edited in place.
5. **The status tags of both Stories are rendered built**, twelve tags in CAP-2, CAP-10, CAP-12, CAP-13, CAP-16 and
   CAP-20, each by an anchored script after a memlog decision line. The review's notes on the wording of CAP-2 and
   CAP-20 are held for the lead session, and no capability text moves.

Seven deferrals stay open in the two plans: three owned by Story 44.12 (the ticket-index bound, the unreadable-file
crash and the plan rule), and four with no owner named (two docs pages that still describe the v6 surfaces, the
lexical literal scan of the meta-test and the scope prefix worked out for each node). The compiled skill's
`provenance-map.json` at 0.1.3 still quotes `recall_cmd` with the earlier help text; Story 44.11 rebuilds the skill.
No operator-run proof is open.

No `blocked` key moves and nothing is pushed.
Owner `spec-pyforge-scribe` (Epic 44; CAP-2, CAP-10, CAP-12, CAP-13, CAP-16 and CAP-20).

## 2026-12-12 — Scribe's Story 44.12 is built and `done`: the compile joins plans through core's ticket rows, keeps every title and degrades on a bad file

Scribe's Story 44.12 is built and `done` on the execution branch of the move to BMAD v7. It takes the three deferrals the
separate review of Story 44.1 left in `compile.py`. The compile now reads each initiative's rows once through
`pyforge.core.ticket_tree.read_statuses` and takes an in-flight plan from `TicketRow.plan` while the row's status is in
flight, so a plan that joins no ticket yields no node and the compile's own plan rule is gone. A ticket index that fits
4,000 characters stays one node with the plain id `doc:<path>`; a longer one is the numbered parts of one pointer, with
the ids `doc:<path>#part-002` and on and a `part:<n>/<total>` line, all cited at the initiative's `tickets/tickets.toml`.
On the real tree every one of the 655 epic titles and 2,276 entry titles is now in the graph, where 9 of the 2,276 were;
the compile reads 1,331 nodes where it read 1,280. A story file, a plan or a `tickets.toml` the reader cannot read costs
one warning that names the file, and the compile exits 0 with every other node.

The Story had two rounds of separate review, by one reviewer in a session apart from the build. The first sent it back on
its tests alone: the code was right on every measure (a 1,452-case sweep found no violation of the bound, the order, the
part line or the fit, and the fitting case is byte-identical to the start), but 11 of 24 mutants of its changed lines
survived the whole package half. A fix session added eleven tests and no change under `src`, and the narrow re-review
passed it with the nine listed mutants killed.

These are decisions of the lead session, made on 2026-12-12 under the operator's standing word of 2026-12-11,
'Pre-approve, keep final gate (Recommended)'. They are not the operator's words.

1. **The ticket index is the numbered parts of one pointer, not one node for each epic.** Each part stays within
   CAP-20's pointer bound, the index stays one pointer cited at `tickets/tickets.toml` as Story 44.1 built it, and the
   compile need not regroup core's rows.
2. **The send-back was answered by tests, with no second build.** One small fix session wrote the eleven tests and made
   the `_plant_unreadable` helper skip as root and on Windows, as the helper at line 620 does; the first reviewer ran
   the narrow re-review.
3. **No Story is minted for core's reader.** `pyforge.core.ticket_tree` reads an initiative whole and raises a bare
   `UnicodeDecodeError` naming no file, so one bad file costs the initiative's index and in-flight plans; the deferral
   stays low and belongs to the core `ticket_tree` owner (marshal Epic 139). The README line joins the two docs
   deferrals of Story 44.1, and the unreadable-file read at `compile.py:833` stays a low deferral.
4. **The CAP-10 and CAP-20 texts are carried in the memlog and not rendered.** The re-review found each text the fix
   session proposed true, with one caveat: "each part at most 4,000 characters" holds for a head under about 3,900
   characters (a deferral at `compile.py:1337`). The kept hand-back gives them as proposals with parts elided and no
   current sentence beside them, so the lead session's spec-text pass renders them. CAP-20 keeps its heading and gains
   the clause. The wording the review of Story 44.1 asked for in CAP-2 (no store root or initiative path), in CAP-20
   (the architecture novels clause and the unnamed pointer bound) and in CAP-10's intent (the sentence that the ledger
   stays the oracle until the Story lands) goes to the same pass.

What stays open, and who owns it:

- The lead session's spec-text pass: the CAP-10 and CAP-20 clauses and the three wordings above.
- Story 44.1's plan: the three deferrals that name Story 44.12 as owner (the plan rule, the index cut and the crash on a
  bad file) are met by this Story's tests; the lead session decides whether they are dropped there.
- The core `ticket_tree` owner (marshal Epic 139): the reader that names no file for a bad byte.
- Scribe, no Story named: the unreadable-file read at `compile.py:833`, the README line, a head over about 3,900
  characters at `compile.py:1337`, and the four deferrals of Stories 44.1 and 44.2 that name no owner.

No operator-run proof is open. No `blocked` key moves and nothing is pushed.
Owner `spec-pyforge-scribe` (Epic 44; CAP-2, CAP-10 and CAP-20).

## 2026-12-12 — Scribe's Story 44.4 is built and `done`: the memlog and contract tests follow the store

Scribe's Story 44.4 is built and `done` on the execution branch of the move to BMAD v7. It had one separate review, by a
reviewer in a session apart from the build, which sent it back once, narrowly, on one finding. The lead session applied
the reviewer's own fix at the landing, with no re-review.

The memlog test, `test_spec_not_behind_memlog.py`, had globbed `SPEC.md` files that no longer exist, so its live case
passed with nothing judged and its scribe case failed. It now judges every initiative ticket the store-path resolver
names, the guild's among them, against that ticket's own `.memlog.md`: an entry added since the commit that last changed
the ticket's requirement or invariant lines, and not bookkeeping, means the ticket is behind. It fails naming the path
it looked for when a ticket is missing, and naming the initiative when the program holds one it did not collect. The
definition of bookkeeping stays `scripts/fleet_scan.py`'s, imported. The contract test finds scribe's `contract.md`
through the resolver, and a guard holds that neither test module names the v6 planning folder or the governance folder
under `docs/`. The eight start reds of the live half are repaired and none is new. The review took 20 mutants and killed
16; the send-back was the guard's unpinned scope, two mutants the lead session's two asserts now kill, and the other two
survivors are a low deferral in the plan.

These are decisions of the lead session, made on 2026-12-12 under the operator's standing word of 2026-12-11,
'Pre-approve, keep final gate (Recommended)'. They are not the operator's words.

1. **The send-back is applied at the landing, with no re-review.** The fix is the reviewer's own two asserts,
   verified red on each mutant, and the lead session applied them verbatim and showed both mutants red after (exit 1;
   exit 0 before).
2. **The build's four decisions stand.** The review agreed them: the two root handoffs, the autouse import path for
   `scripts/fleet_scan.py`, known rows keyed by initiative, and the five sections read as requirement and invariant
   lines.
3. **A close writes one event in the landing form and a decision only with its render.** After this Story landed, the
   guard named four close entries of steward's Stories 164.4 and 164.10, since an `event` counts as bookkeeping only when
   it starts `Surface reconcile` or `Story N.M landed`. The lead session rewrote them in that form, and this close writes
   its lines the same way: an `event` that starts `Story 44.4 landed`, and a `decision` line in the commit that renders
   the words it names.
4. **The tags and one sentence are rendered.** The four tags `(unbuilt; Story 44.4)` of SCRIBE-CAP-35 each named only this
   Story and read `(built 2026-12-12; Story 44.4)` now. SCRIBE-REQ-20 reads "an initiative ticket" where it read "a
   Spec", since the builder's hand-back and the review give the same two phrases for that line and the current sentence
   occurs once in the ticket.
5. **The root handoffs go to the wave 2 integration change.** The steward trigger map must declare that
   `test_public_contract.py` hands `initiative-pyforge-scribe/contract.md` and that `test_spec_not_behind_memlog.py` hands
   the initiative tickets, the memlogs and `scripts/fleet_scan.py`, in place of its v6 globs, and the workflow's
   `scribe_live_paths` gains the three program-tree globs.

What stays open, and who owns it:

- The wave 2 integration change: the root handoffs of decision 5.
- The lead session: `scripts/memlog_fidelity_check.py` line 12, which still says "(a Spec behind its memlog)", and the
  spec-surface baseline's stale entries for the two test files, for the scoped stamp.
- Scribe, no Story named: two low deferrals in the plan, `ticket_lines`, a near copy of v7's `section_lines` that closes
  when `pyforge.core` offers a reader of a container's lines, and the shape checks of `load_known`, which no test plants
  a wrong-shaped file for.

No operator-run proof is open. No `blocked` key moves and nothing is pushed.
Owner `spec-pyforge-scribe` (Epic 44; CAP-35).

## 2026-12-12 — Scribe's Stories 44.6 and 44.10 are built and `done`: the on-trigger and notes pages follow the root, and the BMAD v7 snapshot says v7 is installed

Scribe's Stories 44.6 and 44.10 are built and `done` on the execution branch of the move to BMAD v7. One separate review, by a
reviewer in a session apart from the build, judged both. It sent them back on three findings (two of Story 44.6 and one of Story
44.10), and the narrow re-review of the fix passed both.

Story 44.6: the on-trigger page states the v7 form of each rule the root states, the pitfalls a retired artifact made moot are
kept as a dated note on the notes page, and the harness rule files follow; the parity module gains guards for the index, the
pointer files, the live lines and each rule's phrase. The send-back: six stray lines on the page that no guard saw, and a guard
case whose frontmatter arm could not fail.

Story 44.10: the snapshot gains a dated addendum and one pointer line and says v7 is installed, a new reference record supersedes
the one that said it was not, and the two 6.x files retire. The send-back: a live record's rule line still named the retired
customization note, and the retired-file guard read no record.

These are decisions of the lead session, made on 2026-12-12 under the operator's standing word of 2026-12-11,
'Pre-approve, keep final gate (Recommended)'. They are not the operator's words.

1. **The on-trigger page leads the root until Story 44.5 lands.** The lead session released Story 44.6 ahead of its prerequisite,
   a slip its running notes record; the root's own lines stay Story 44.5's, and the line inside the `bmad:context` block moves
   only through the attended `bmad-project-context` refresh.
2. **Three tags of SCRIBE-CAP-27 read built, and the fourth stays.** The three name only Story 44.6; the fourth names Stories 44.5
   and 44.6.
3. **The superseded record stays live until the operator answers OQ-CAP-38-1.** Team memory moves only through the scribe CLI,
   which has no archive verb. The pointer line in the other live record is an in-place edit, which the memory README allows.
4. **The review's first launch was refused by the session's auto mode,** because its brief told the reviewer to look for the
   retired launcher script's name written in parts; it was launched again without that.

What stays open, and who owns it:

- Scribe Story 44.5: the root's lines and the guard change that goes with them; the fourth tag of SCRIBE-CAP-27.
- The operator: the attended refresh of the `bmad:context` block's line, and the answer to OQ-CAP-38-1 that allows the archive of
  the superseded record and the removal of its hub line.
- The wave 2 integration change: the scribe live job's path filter for the notes page.
- Marshal: its policy file's line for a retired file.
- No Story named: seven deferrals in Story 44.6's plan and two in Story 44.10's.

No `blocked` key moves and nothing is pushed.
Owner `spec-pyforge-scribe` (Epic 44; CAP-1, CAP-27, CAP-36, CAP-38).

## 2026-12-12 — Scribe's Story 44.5 is built and `done`: the root contract, CLAUDE.md and the invariants card state the ticket-tree chain

Scribe's Story 44.5 is built and `done` on the execution branch of the move to BMAD v7. A separate review, by a reviewer in a
session apart from the build, passed it as built with the five lines of the `bmad:context` block applied in a clone, and sent
nothing back.

The root's prose outside the managed block and `CLAUDE.md` state the chain the initiative ticket holds: the Dream, the initiative
ticket and its memlog as the seed; requirement lines changed only through `bmad-agent-po`, with the decision appended to the
memlog first; a plan's `done` written through `tickets.py`. The invariants card's item 8 names `bmad-agent-po` and the container
ticket's lines. The parity module and the seed clause of `test_cutover_wording.py` hold each of them, and the v6 path guard's
baseline dropped the card, its Cursor rule and `CLAUDE.md`. The block moves only through `bmad-project-context`: the operator
approved its five lines in session, 'Approve all five (Recommended)' (ruling (cf), recorded on the steward Dream), and the lead
session refreshed the block as `6e256e493c`; the scribe live half then passed whole.

These are decisions of the lead session, made on 2026-12-12 under the operator's standing word of 2026-12-11,
'Pre-approve, keep final gate (Recommended)'. They are not the operator's words.

1. **SCRIBE-CAP-27's six status tags that name Story 44.5 read built,** five of them naming this Story alone and one naming
   Stories 44.5 and 44.6; the tags naming Story 44.7 stay.
2. **The builder's two decisions are accepted:** the root-line guard reads any untracked `scripts/` path of the repository root and
   never spells the retired launcher, and the plan's history commits keep the wording of the archived criteria.

What stays open, and who owns it:

- Marshal Story 139.17's follow-up or the lead session: two of marshal's seed templates still name `bmad-spec` (a medium
  deferral).
- The next block refresh: the phrase "ledger `blocked` key" in the block's Policy line and the card's item 11. The notes page's
  line "Never switch the active BMAD project of a checkout" stays under ruling (ao).
- No Story named: three deferrals in Story 44.5's plan.

No `blocked` key moves and nothing is pushed.
Owner `spec-pyforge-scribe` (Epic 44; CAP-1, CAP-27, CAP-36, CAP-38).

## 2026-12-17 — Scribe's Stories 44.9 and 44.11 are `done`, and Epic 44 with them

Scribe's last two Stories of Epic 44 are built, reviewed and `done` on the wave-3 integration branch of the move to
BMAD v7, `bmad-v7-wave-3-2026-12-17`. Each had one full review, by a separate session (operator ruling (bx)), which
passed it with no send-back.

1. **Story 44.9**: the team-memory records that name a retired artifact are re-pointed at their v7 form (seventeen in
   place, two recaptured with `scribe capture --hub`) or archived (four, with the two old records of the recaptures:
   six `git mv` moves, none deleted); the retired-name test's kept list falls from 19 rows to 7 under a bound and a
   floor. Applied under operator ruling (cv), 'Pre-approve as classified (Recommended)'. The review passed it with five
   deferrals; two were fixed at integration (two records re-pointed at the live bookkeeping-line record, and the append
   command cited where it is written). SCRIBE-CAP-38's capability-ledger note now reads built by Stories 44.8 and 44.9.
2. **Story 44.11**: the scribe persona activates as the other station personas do and names the real skill tree; the
   two lines of scribe's marshal policy name real paths; the `pyforge-scribe` skill is rebuilt at 0.1.4 against the
   contract in the initiative's folder, its body sharded to 394 lines with two linked references. The review passed it
   with two low deferrals and found a third integration edit (steward's persona test reads scribe's content skill at
   its real path). SCRIBE-CAP-28's `(unbuilt; Story 44.11)` tag now reads `(built 2026-12-17; Story 44.11)`, by a
   memlog decision of the lead session and its render.

These are decisions of the lead session, made on 2026-12-17 under the operator's standing word of 2026-12-11,
'Pre-approve, keep final gate (Recommended)'. They are not the operator's words.

1. **Story 44.9 applies tiers A and B only** (26 records); tier C's twenty records go to a deferral, and the four feed
   and loop-home records stay as written while `sprint-ledger-sync` and the promote script still exist (they go when
   marshal retires the sprint feed, with Story 139.24). `spec-md-renders` and `bmad-v7-is-not-installed` are archived;
   `scripts/memlog.py append` stays the v7 append route; the long slugs the CLI derived are kept. The review's section on
   capability ids in the v6 form, corrected for Story 14.8's CAP-8, goes in the pull request's body.
2. **Story 44.11's body is sharded in place at 0.1.4,** as herald Story 74.7 did, since 0.1.4 had not left its lane, and
   the `AGENTS.md` SKF block keeps every row with the later stamp.
3. **Epic 44 reads `done`,** every Story of it being `done`.

What stays open, and who owns it: Story 44.9's four low deferrals (tier C, the held feed records, the archived render
record kept on one observation, and no test of hub line against description) and Story 44.11's five (the Skill Forge
root line, scribe's remaining baseline rows, one stale generated phrase, and two test gaps of the skill test), all
scribe's; the operator's skill-check of scribe 0.1.4 after the merge (ruling (cw), 'After the merge, non-blocking
(Recommended)'). Two capability lines still carry `(unbuilt; Story 44.7)` and `(unbuilt; Story 44.3)`, for Stories
done earlier; this close renders neither. Story 44.9 closes DW-scribe-44-10-2.

No harness session and no `blocked` key was touched.
Owner `spec-pyforge-scribe` (Epic 44; SCRIBE-CAP-2, SCRIBE-CAP-16, SCRIBE-CAP-28, SCRIBE-CAP-32, SCRIBE-CAP-38).

## 2026-12-22 — Agents in every named harness find current BMAD v7 knowledge without a Claude-only path

The operator asked that Claude, Copilot, Devin and Cursor sessions become experts at BMAD Method v7
on this repository. BMAD 7.2.1 is already installed. The remaining gap is knowledge reach: the v7
snapshot lives under `.claude/docs/`, its body is dated 2026-12-05 against v7.2.0, the seven field
guides are not indexed here, and `docs/how-to/configure-your-coding-agent.md` does not yet tell a
session how to boot BMAD. Cursor, Copilot and Devin reach the snapshot only if they follow a
pointer.

This seed binds one chain: a harness-neutral operating card, a dated snapshot addendum that does
not rewrite the 2026-12-05 body, a field-guide index whose canonical docs win, a BMAD boot section
on the coding-agent how-to, and session routing that keeps `bmad` first, `scribe recall --mode
planning` for decisions, and marshal `codegraph` for symbols. CocoIndex and graphifyy stay compile
extras. No new retrieval vendor. No plugin-marketplace double install. No dump of the docs site.

Owner `spec-pyforge-scribe`.

## 2026-12-22 — The field-guide index includes Field Guide 08

The 2026-12-22 seed named seven field guides. The tag page at https://blog.bmadcode.com/tag/field-guide/ also lists Field Guide 08, "Inside BMad V7's Facilitation Engine and Skill Reduction", dated 2026-12-08. The index at `docs/reference/bmad-v7-field-guides.md` carries that eighth guide. Canonical docs still win.

Owner `spec-pyforge-scribe`.

## 2026-12-22 — The BMAD knowledge pack reads v7.3.0 once it is installed

BMAD v7.3.0 was released on the day Story 47.1 landed a card that names 7.2.1, and the operator ruled the full move (the steward Dream, this date). SCRIBE-CAP-44 asks for a current card, so no new capability is needed: Story 47.2 updates the operating card, the field-guide index, the boot how-to, the snapshot's dated addendum and the instruction files that name the build skill, after steward Story 170.2 installs v7.3.0. The card says `bmad-agent-dev` builds, that `bmad-build` and `bmad-build-auto` are deprecated and still run, and that `bmad-distill` replaces `bmad-ingest`.

Owner `spec-pyforge-scribe` (Epic 47; SCRIBE-CAP-44).

## 2026-12-23 — Live BMAD surfaces read only 7.3.0

The operator wrote (2026-12-23): "yes we want all surfaces to be only bmad 7.3, no legacy code, docs, knowledge, surface or skills".

Story 47.2 moved the card, boot how-to and instruction front door. Live how-tos, instruction notes, the knowledge snapshot's session path, and the local `bmad-method` recipe still name 7.2.1 or the deprecated build aliases as the path to take.

So:

- **Live docs and knowledge name BMAD 7.3.0 and `bmad-agent-dev`.** A how-to, instruction note, flag-block page or knowledge snapshot session path does not send a reader to `bmad-build`, `bmad-build-auto`, `bmad-spec` or 7.2.1 as the current line (SCRIBE-CAP-44).
- **The local `bmad-method` recipe names 7.3.0.** `recipes/bmad-method/recipe.yaml` matches the lock.
- **Installer-owned 7.3.0 aliases stay in the lock.** v7.3.0 still ships `bmad-build` and `bmad-build-auto`. `skill-lock-check` holds those folders. Live surfaces do not invoke them.

Out of scope: rewriting dated Dream and memlog history; deleting installer-owned 7.3.0 skill folders the lock requires.

Owner `spec-pyforge-scribe` (Epic 47, Story 47.3; SCRIBE-CAP-44).

## 2026-12-23 — Agents in every named harness find current conda-forge upstream knowledge

The operator wrote (2026-12-23): "we developed a method for bmad-method to make agents / llms aware of all documentation / become experts - we can should use the same methodology for CFE".

An audit of that day read rattler-build, pixi, the v1 recipe format and the conda-forge docs against the
conda-forge-expert skill and named 145 findings. Five verification lanes then checked every finding by a run or a
read. The record of both sits outside the repository, so no session on any harness can open it. Nothing tells a
session when the estate's pins move past the versions the skill was read against: the `bot.inspection` values and the
conda-smithy lint pin both went stale that way, and a person found each by hand.

This seed binds one chain: a dated snapshot under `.claude/docs/`, a harness-neutral operating card under
`docs/reference/`, pointers to both from the on-trigger page, and a currency check that goes red when the estate's
pins move past the versions the snapshot records. Recipe knowledge stays in the conda-forge-expert skill: the card
points at it and restates no rule. No dump of upstream docs. No new retrieval vendor.

Owner `spec-pyforge-scribe`.

## 2026-12-24 — `AGENTS.md` names a Story's result file, and says `spin` is parked

`AGENTS.md` is the one place the estate's cross-tool contract is written (SCRIBE-CAP-27). Read on 2026-12-24, on `main` at `c8d9f0e1`, two of its lines no longer say what is so. Item 2 of its Dream-first workflow says a Story's plan, `story-<slug>-plan.md`, holds its only status; since BMAD v7.3.0 a build ends in `story-<slug>-result.md`, and five Stories already hold their status there and have no plan. Item 3 offers `marshal factory dispatch` or `spin` as the measured front door; `spin` refuses while the loop homes are parked (MARSHL-CAP-309).

The operator was asked on 2026-12-24 whether the instruction file should change, and answered: "Reword both (Recommended)" (the steward Dream's entry of this date holds the rulings of that day).

So item 2 names the result file beside the plan, and item 3 says `spin` is parked. Marshal's seed template for the same section says the same. Two comments in Scribe's instruction-surface test still say the Skills CLI installs for seven harnesses; it is given three ids while the module set names seven (STEWRD-CAP-213), and the comments say so.

Owner `spec-pyforge-scribe` (Epic 49; SCRIBE-REQ-29; SCRIBE-CAP-27 stands as written).

## 2026-12-24 — Scribe's own ticket names the neutral memory path

Epic 46 moved team memory from `.claude/memory/` to `.agents/memory/` (SCRIBE-CAP-43), and its success clause says no live file names the old path outside the archive, a dated Dream entry, a memlog, a plan at done and a dated deck. The closure check of the epic on 2026-12-24 found the clause unmet in Scribe's own initiative ticket: SCRIBE-REQ-1, SCRIBE-REQ-2, SCRIBE-REQ-7 and SCRIBE-REQ-8, the invariants AD-2, AD-3 and AD-9 and two assumptions still named the old path, and AD-2 as written allowed Scribe no write under the path it writes to. The capabilities companion named it too. Story 46.5's plan had left the container ticket as a remainder for the product owner, and nothing had taken it up.

The operator ruled on 2026-12-24 that the epics that could not close are fixed in this effort: "All four now" (the steward Dream's entry of that date).

So the nine lines of the ticket name `.agents/memory/`, with no other word changed, and the companion follows, except where SCRIBE-CAP-43's own block tells of the move. Two clauses of SCRIBE-CAP-40's companion said more than Story 46.2 built: a rule is filed under its type hub when no topic hub matches firmly, and the rule's original text is held by the private source note; both say so now.

Owner `spec-pyforge-scribe` (Epic 46; SCRIBE-CAP-40 and SCRIBE-CAP-43 stand as written).

## 2026-12-25 — Knowledge about an upstream tool is a pack every harness loads, and one check keeps every pack current

The operator asked (2026-12-25): "why is the nowledge bases sit under .claude/docs/ - what if i only have github copilot or devin". Shown what a session found, the operator wrote: "we need to do both, what else is needed for consistency, repeatability and resiliency", and "this is only the time to add missing cards, currency, and any other weaknesses". Asked whether the weaknesses found beside the knowledge bases join, the operator answered: "yes, everything identified joins this effort - this is big one time cleanup making us future proof, making it easy to add new knoweldge, keep it current and make it easy to adopt in this repo and for others to take from here".

**Found, in the tree** (read on `main` at `b5e5c10d` on 2026-12-25; a line marked *lane* was read by a subagent and not opened again by the lead):

- Seven knowledge bases sit under `.claude/docs/`, 9,233 lines in all: BMAD v7, conda-forge upstream, EGM, Kedro, the Kedro ecosystem, Kedro-Viz and Vizro. No harness loads that folder by itself, Claude Code included.
- A session reaches one by three steps: the team-memory index, the `skills-tooling` hub, one record, then the file. Two of the seven have a card under `docs/reference/` (SCRIBE-CAP-44, SCRIBE-CAP-45); five have none. Codex is only told to read the index (*lane*).
- No index holds their text. Of the knowledge bases, scribe's compile reads none: its surfaces under `docs/` are the Dreams, the how-tos and the library catalog (`compile.py`, "Never ``docs/**``"), and it cuts a node at 20,000 characters; each knowledge base is three to six times that. The code graph holds no Markdown (*lane*).
- One of the seven has a currency check, the conda-forge one. It is a test inside the conda-forge-expert skill with one page written into it, and CI does not start it when only the snapshot or `conda_build_config.yaml` changes. The other six carry no record a program can read of what they were verified against.
- The pages already differ from the tree. The BMAD page names Skill Forge v12.0.0 and the module set holds v14.2.0. The Vizro page's versions of plotly, mcp and pydantic differ from what the atlas environments lock on linux-64 (*lane*). Marshal's `EGM_PLUGIN_VERSION` reads "0.1.0" and the installed plugin is 0.2.0.
- Each page has its own refresh section. Two pages take a dated addendum and five are rewritten; the marks differ from page to page. The estate refresh how-to names no knowledge base and no currency check (*lane*). Nothing watches the upstream releases (*lane*).
- `.claude/docs/` is the last harness-neutral content tracked under `.claude/`; team memory left for `.agents/memory/` under the ruling of 2026-12-19 (SCRIBE-CAP-43).

**Found, outside** (each vendor's own documentation and three preprints, fetched 2026-12-25; no harness was run):

- `.agents/skills/` is the one folder that Devin, GitHub Copilot, Codex, Cursor and Gemini CLI each document as loaded. Claude Code loads `.claude/skills/` and follows links, which is how this repository already serves it. Each loads a skill's name and description at the start of a session, its body when the skill is used, and its `references/` files when they are needed.
- The skill standard advises a `SKILL.md` under 500 lines. The Agentic AI Foundation has hosted that standard since 2026-10-22.
- No standard exists for memory that moves between harnesses. The foundation's guidance is to record, for each thing remembered, its source, its writer, its time, whether it was verified and whether it was replaced.
- One case study found drift the largest class of an agent's failures, 48 of 118, and found that a model's own audit caught about half of it. One preprint found that agents made no call at all to a memory they were free to ignore. One study found that instruction files gave no reliable gain and cost about a fifth more.

**Ruled** (operator, 2026-12-25, each to a question put in the session):

- The form each knowledge base takes when it leaves `.claude/docs/`: "Agent Skills (Recommended)".
- How another repository adopts the pattern: "Skills CLI plus marshal seed (Recommended)".
- What the public docs site may publish: "Full snapshots too".

So:

- **A knowledge base is a knowledge pack.** A pack is a skill: its card says when to open it and how to use it, and it carries its dated snapshots. The seven snapshots leave `.claude/docs/` in five packs, each with a card, and every harness finds a pack the way it finds any skill.
- **One registry names every pack**: its snapshots, how each is refreshed, and where the tree holds each version a snapshot was verified against. Each snapshot records those versions at its head.
- **One check holds every pack to the tree.** It reads the registry and the tree, needs no network, and goes red when the tree has moved past what a pack records, naming the version on each side and the runbook. A refresh of the estate cannot land past a pack without the pack following or the gap being written down.
- **One runbook** says how a pack is added and how one is refreshed, with one set of marks for what was read, what was run and what is a reading.
- **Recall answers from the packs.** A question to `scribe recall` returns the card or the part of a snapshot that answers it, with its place and the versions it was verified against.
- **The docs site publishes the packs**: a catalog made from the registry, each card and each snapshot.
- **A pack carries its own questions**: the facts a model gets wrong from memory, each with the heading of the snapshot that answers it.
- **`.claude/docs/` holds no tracked file**, no live file names it, and a test holds both. Dated history keeps the old path as written.
- **Another repository can take this from here**: a pack with the Skills CLI, and the pattern through `marshal seed` (marshal's Dream, this date).

The lead's design, which no ruling fixes: the five packs are `bmad-v7-knowledge`, `conda-forge-upstream-knowledge`, `kedro-knowledge` with three snapshots, `vizro-knowledge` and `egm-knowledge`; a snapshot's body moves unchanged, so a section number keeps its meaning; the two cards of 2026-12-22 and 2026-12-23 become the cards of their packs; the registry is one file under `docs/governance/`.

**What speaks against it, and what would show it wrong.** The skill list already holds 118 names, and Claude Code shows their descriptions cut short; five more names add to that, which is why there are five packs and not seven. A pack's card is one more file an agent may read and gain nothing from. The effort is wrong if a harness, asked before it reads any file, does not list the packs, or if the questions a pack carries are answered no better with the pack than without it. Both are checked by a live run, and a live run of any harness waits for the operator's ask.

Four other stations follow, each on its own Dream at this date: steward (the estate's skill list, the CI lanes, the refresh procedure), doctor (the path checkers and a watch on upstream releases), mason (the size of the conda-forge-expert skill) and marshal (`marshal seed`, and the plugin version the challenge command names).

Out of scope: an agent card for the agent-to-agent protocol, since no station is an agent another calls over a network; `.agents/AGENTS.md`, `.agents/mcp-settings.json` and a root `llms.txt`, since no harness documents loading them; any change to what a snapshot says, beyond the record at its head and the corrections the check forces.

Owner `spec-pyforge-scribe`.

## 2026-12-25 — `AGENTS.md` reaches Claude Code in every folder, and names no harness's folder

The operator asked (2026-12-25): "why do we still have or need a claude.md -- shouldnt it all be in agents.md and just a pointer  = isnt that the only way to keep claude vs other agents and harnesses in sync - we need to rereview whats still claude specific here - claude.md folders / files in .claude and see if thats the correct patter, still needed . or do we need to change", and then: "there must be a way to have nested agent.md as a part of standard agents.md at root  - do more research on claude behaviour".

**Found** (the tree on branch `knowledge-packs`, and Claude Code's own pages fetched 2026-12-25; the installed version is 2.1.353; no session was run to prove it):

- The root `CLAUDE.md` is already a pointer: 53 lines, two imports (`AGENTS.md` and the team-memory index), twelve lines on how a Claude Code session is started, and stubs for old links. No rule is written there.
- While a `CLAUDE.md` stands at the root, Claude Code's default is to read "Your `CLAUDE.md` files only": the root `AGENTS.md` reaches it through the import, and a nested one, `src/shared/packages/pyforge-atlas/AGENTS.md`, does not.
- This repository already answers that. It pins the mode of Claude Code that reads both kinds of file (SCRIBE-CAP-29, scribe Story 19.3): the pin lives in a person's own settings, marshal sets it for a dispatched session, and `claude-instruction-mode-check` reads `ok` on this machine. A host without the pin misses the nested file. The session's first reading of 2026-12-25 missed the pin and called the nested file unread; a review of the same day found it.
- With no `CLAUDE.md` at the root, Claude Code reads the root `AGENTS.md` itself and a nested one when it opens a file there with its Read tool. That works from version 2.1.277, not in a session whose built-in plugin is off, and a `CLAUDE.local.md` switches it off.
- A `CLAUDE.md` of one line, `@AGENTS.md`, beside a nested `AGENTS.md` is the pattern Claude Code's page gives. It loads when Claude reads, writes or edits a file in that folder.
- The setting that reads both kinds of file is honoured in a person's own settings only; a repository cannot ship it.
- Under `.claude/`, the settings file, the hook script and the skill links are Claude Code's own mechanism and stay. The skill block of `AGENTS.md` names eight roots under `.claude/skills/`, though the real tree is `.agents/skills/`. That is a recorded choice (`snippet_skill_root_override` in `_bmad/custom/config.toml`, steward Story 164.13): the links resolve for every harness, and the roots move at an export. One export rewrites every row, so the eight move together; the session's first reading said skill by skill, and a second review of the same day found that false. `.claude/data/` holds scribe's compiled graph and other stations' data, and code of four stations names it.

**Ruled.** The operator, asked how the fix joins, chose 'Finish everything', whose line read 'Approves 13 Stories as written, adds nested-stub Story, contract, checks, review, lands PR'. The scope is the operator's of the same day: "yes, everything identified joins this effort". Shown the two corrections above, the operator ruled each leaf on 2026-12-25: the pointer, "Keep as fallback (Recommended)"; the skill block, "Change at next export (Recommended)". Shown later the same day that one export rewrites every row, the operator ruled the skill block again: "Rebuild block now (Recommended)".

So:

- **A nested `AGENTS.md` reaches Claude Code on a host without the pin too.** Each has a one-line `CLAUDE.md` beside it, and a test fails on one that has none. The pin stays, and Claude Code loads a file once. The root `CLAUDE.md` stays the pointer it is.
- **`AGENTS.md` names the neutral folder.** The setting names `.agents/skills/`, and one export moves the eight rows together. No compiled skill folder is edited by hand.
- **A spike answers the data folder.** It says which data under `.claude/data/` more than one harness reads, and what a move to a neutral folder costs. Nothing moves before the operator reads the answer.

The lead's design: the skill block and the spike join under the scope ruling; no ruling names them one by one.

Out of scope: deleting the root `CLAUDE.md`; a live run of Claude Code, which waits for the operator's ask.

Owner `spec-pyforge-scribe` (Epic 53; SCRIBE-REQ-33, SCRIBE-REQ-34; SCRIBE-CAP-27 stands as written).

## 2026-12-25 — A new knowledge pack is one command, and the catalog says what has none

Shown what was left to do, the operator wrote (2026-12-25): "we need this standarization and ability to create, update and use knowledge bases for everything in this repo and the future.."

The plan of this date moves the seven knowledge bases there are and keeps them current. Four things a person needs to make the next one, and to trust it, were not in it:

- **Making a pack is a runbook followed by hand.** Nothing lays the card, the record, the questions file and the registry row in one step, so each new pack would be shaped by whoever writes it.
- **Nothing says what has no pack.** The estate's library catalog names its libraries; no list sets them beside the packs, so the next pack is whichever someone thinks of.
- **Nothing shows that a pack helps.** One study found that instruction files gave no reliable gain and cost a fifth more. A pack carries its own questions, and no Story asks them with and without the pack.
- **Nothing says how packs grow.** The skill list holds 118 names and Claude Code already shows it cut short. Each new pack adds a name.

**Ruled.** The operator, asked which of four gaps join the effort, chose all four: 'Scaffold command,Coverage list,Proof a pack helps,Growth rule'.

So:

- **A new pack is one command.** It lays the card, a snapshot with its record, the questions file and the registry row, as a draft the checks name until it is filled. What the command lays is what `marshal seed` lays in another repository.
- **The catalog says what has no pack.** It lists each library and tool of the estate with the pack that covers it, or none, and the tools the operator wants covered next, in the operator's order.
- **A pack is shown to help, or not.** On the operator's ask, a proof run asks a pack's questions with the pack and without it and records both. The catalog shows each pack's last proof, and marks a pack that gave no gain.
- **The standard says how packs grow.** One pack covers one tool family, knowledge takes a set number of skill names, and a full list is answered by a family pack, not by a higher number.

The lead's design: the command is a script with a pixi task, `knowledge-pack-new`, so that an adopted repository can take it as it takes the check; the numbers are twelve names and 300 lines; a proof's result is one row of a tracked file. Each is in the spine's AD-10. The operator ruled the numbers the same day, '12 packs, 300 lines (Recommended)', and approved the Stories as revised after a second review, 'Approve all 19 (Recommended)'.

Out of scope: writing a pack for any tool that has none; a proof run, which starts model sessions and waits for the operator's ask each time.

Owner `spec-pyforge-scribe` (Epics 54 and 55, and Story 52.3; SCRIBE-CAP-49, SCRIBE-CAP-50, SCRIBE-REQ-35 to SCRIBE-REQ-38).

## 2026-12-29 — Living pages name the result file as the Story source of record

BMAD 7.3 writes a Story's status in `story-<slug>-result.md` when the Story has no plan. Several living pages still tell a builder to write the plan first, or name the plan as the source of record. `AGENTS.md` already names the result file beside the plan (SCRIBE-REQ-29). The remaining living pages do not.

The operator chose the three-station split, put the Duet leftover on scribe, and then said `mint`.

So:

- **The living how-to, reference, explanation, map and `CLAUDE.md` pages name `story-<slug>-result.md` beside the plan.** Dated Dreams, memlogs and historical records keep their words.
- **The Duet how-to names the mission on `main`.** It no longer waits on pull request 58.

Out of scope: moving the knowledge packs; rewriting dated records.

Owner `spec-pyforge-scribe` (SCRIBE-CAP-51; Epic 71).

## 2026-12-29 — Scribe's instructions and stores follow parallel work

This is scribe's part of the one effort that the steward Dream's entry of 2026-12-29, "Planning and building run in parallel without constant merge conflicts", leads. That entry holds the operator's 23 decisions. The operator said: "we also need agents to be able to turn off local preflight".

So:

- **The instructions name the new merge gate (Phase 1).** `AGENTS.md`, the invariants card and the preflight how-to say that CI holds the merge gate and that local preflight is the agent's choice. Only affected rules change, and the `bmad:context` markers stay. Epic 72.
- **Team memory matches the live settings (Phase 1).** The record that claims a denial of `PYFORGE_PREFLIGHT_SKIP=1` and the record that says auto-merge is off are corrected, and the amendments to rulings D2 and D3 are recorded. Epic 72.
- **Scribe's own stores run in parallel (Phases 2 to 5).** Each test session has its own database, SKF anchors resolve by symbol, memory hubs are derived from their records, projections come from one source, recall falls back to the primary checkout's graph, and the serial-landing and serial-planning records are superseded. Epic 73.

Out of scope: rewriting the guard set; editing vendored BMAD scripts.

Owner `spec-pyforge-scribe` (SCRIBE-CAP-52 and SCRIBE-CAP-53; Epics 72 and 73).

## 2026-12-29 — Scribe renders the estate catalog on demand and re-anchors skills after the merge

This is scribe's part of the 12 decisions in the steward Dream's entry of 2026-12-29, "Every gate sits behind a flag, and work that can wait runs after the merge". The operator said: "we should also what can move to github CI - after a merge to main ... we should be able to again control this with a feature flag - do it at PR time, or only after merge to main".

So:

- **The Phase 1 instructions describe gate flags.** Epic 72.
- **The BMAD estate catalog is rendered on demand and post-merge.** Epic 73.
- **SKF re-anchoring runs post-merge,** and team-memory hubs and currency narrow. Epic 73.

Owner `spec-pyforge-scribe` (SCRIBE-CAP-52 and SCRIBE-CAP-53; Epics 72 and 73).

## 2026-12-30 — Scribe Epic 72 waits only where its text depends on the gate design

This is scribe's part of the eight decisions the operator approved on 2026-12-30, recorded on the steward Dream's entry of that date. Those decisions amend the 2026-12-29 parallel-work plan.

So:

- **Story 72.1 describes the CI merge gate and the local preflight switch without waiting on the gate reader.** It starts in Wave 1.
- **Story 72.3 carries the text that names the gate switch, and waits on rewritten doctor Story 96.4.** The instructions say each gate sits behind a binary on/off switch read from `main`, and that workflow triggers decide when work runs.
- **Story 72.2 records the eight decisions of 2026-12-30** beside the earlier parallel-work rulings. It follows 72.1 and does not wait on 96.4.

Owner `spec-pyforge-scribe` (SCRIBE-CAP-52; Epic 72).

## 2026-12-30 — Story 72.1 waits on steward Stories 241.3 and 241.4

The operator decided on 2026-12-30: scribe Story 72.1 moves to after steward Stories 241.3 and 241.4 land, because its text would otherwise describe unbuilt behavior as current.

So:

- **Story 72.1 waits on steward Stories 241.3 and 241.4.** It leaves Wave 1 and starts after 241.4 in Wave 3.
- **Story 72.2 still follows 72.1.** It starts after 241.4 in Wave 3 and does not wait on 96.4.
- **Story 72.3 still follows 72.1 and waits on doctor Story 96.4.**

Owner `spec-pyforge-scribe` (SCRIBE-CAP-52; Epic 72).

## 2026-12-29 — Guild scribe recall loads with atlas installed thin

On 2026-12-27 atlas joined `pyforge-guild` as its front alone (Story 33.3). On 2026-12-29 `pixi run -e pyforge-guild scribe recall` exited 2: atlas CAP-18 plugins import Kedro, and `load_entry_points` fails the whole `pyforge.core.hooks` group. `-e pyforge-scribe` still recalls, because that env has no atlas. SCRIBE-CAP-28 already requires recall from the session default.

The operator asked: `ok lets do the planning / dream for make guild scribe recall load`.

So:

- **Guild `scribe recall` answers while atlas stays a thin front.**
- **The guild lock still holds no kedro and no pandas.**

Out of scope: putting the kedro extra in the guild; Epic 240; adding kedro or pandas to the guild lock.

Owner `spec-pyforge-scribe` (SCRIBE-CAP-28, SCRIBE-REQ-17; Epic 19, Story 19.5).
