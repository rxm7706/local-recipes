---
name: 'pyforge-scribe'
type: architecture-spine
purpose: build-substrate
altitude: feature
paradigm: 'event-sourced capture with a derived, rebuildable read-model (CQRS-lite)'
scope: 'Scribe capture/promotion (Wave 1, FR-1..FR-8) + graph compile/recall (Wave 2, FR-9..FR-13) + package/CLI surface (FR-14/FR-15)'
status: final
created: '2026-07-25'
updated: "2026-12-30"   # AMENDED 2026-12-30 (see § Currency reconciliation — 2026-12-30 (parallel-work amendments)). Prior "2026-12-29"   # AMENDED 2026-12-29 (SCRIBE-CAP-52, SCRIBE-CAP-53; prd->arch cascade for the PRD's gate-flags section of this date; no AD added, amended or removed). Prior "2026-12-29"   # AMENDED 2026-12-29 (SCRIBE-CAP-52, SCRIBE-CAP-53; prd->arch cascade for the PRD's parallel-work section of this date; no AD added, amended or removed). Prior "2026-12-29"   # AMENDED 2026-12-29 (SCRIBE-CAP-51; prd->arch cascade for the PRD's section of this date; no AD added, amended or removed). Prior "2026-12-25"   # AMENDED 2026-12-25 (the Spec unit pyforge-knowledge-packs joins; prd->arch cascade for the PRD's section of this title; no AD moves). Prior "2026-12-25"   # AMENDED 2026-12-25 (second review of the knowledge-pack plan; prd->arch cascade for the PRD's fourth section of this date; AD-10 amended). Prior "2026-12-25"   # AMENDED 2026-12-25 (SCRIBE-CAP-49 and SCRIBE-CAP-50; prd->arch cascade for the PRD's third section of this date; AD-10 amended). Prior "2026-12-25"   # AMENDED 2026-12-25 (SCRIBE-REQ-33 and SCRIBE-REQ-34; prd->arch cascade for the PRD's second section of this date; AD-10 added the same day). Prior "2026-12-25"   # AMENDED 2026-12-25 (SCRIBE-CAP-46, SCRIBE-CAP-47, SCRIBE-CAP-48; prd->arch cascade for the PRD's section of this date; AD-10 added). Prior "2026-12-24"   # RE-STAMPED 2026-12-24 (the memory path of SCRIBE-CAP-43 in the undated sections; no AD added or removed, the path in AD-2, AD-3 and AD-9 follows the tree; see § Currency reconciliation — 2026-12-24 (the memory path)). Prior "2026-12-23"   # RE-STAMPED 2026-12-23 (SCRIBE-CAP-45; prd->arch cascade for the PRD's section of that date; no AD added, amended or removed; see § Currency reconciliation — 2026-12-23). Prior "2026-12-22"   # RE-STAMPED 2026-12-22 (SCRIBE-CAP-44; prd->arch cascade for the PRD's section of that date; no AD added, amended or removed; see § Currency reconciliation — 2026-12-22). Prior "2026-12-19"   # RE-STAMPED 2026-12-19 (scribe Story 45.1 review revision: chain-currency cascade (prd -> arch) for the PRD's section of that date; no AD added, amended or removed; see § Currency reconciliation — 2026-12-19). Prior "2026-12-18"   # RE-STAMPED 2026-12-18 (scribe's requirement lines in EARS form, scribe Story 45.1: chain-currency cascade (prd -> arch) for the PRD's section of that date; no AD added, amended or removed; see § Currency reconciliation — 2026-12-18). Prior "2026-12-17"   # RE-STAMPED 2026-12-17 (the chain-currency sweep on the BMAD v7 tree: prd->arch cascade for the PRD's section of that date, which restates FR-16, FR-53, FR-58 and FR-59 to what Epic 44's built Stories carry; no AD added, amended or removed; see § Currency reconciliation — 2026-12-17). Prior 2026-12-10: RE-STAMPED 2026-12-10 (operator rulings (bj) and (bk) of that date): prd->arch cascade for the two answers the PRD records; no AD added, amended or removed; see § Currency reconciliation — 2026-12-10. Earlier   # RE-STAMPED 2026-12-07, later (scribe's part of the operator's answers (s) to (bf) of that day): prd->arch cascade after FR-16, FR-53, FR-57, FR-58 and FR-59 were amended in place; no AD added, amended or removed; see § Currency reconciliation — 2026-12-07 (the operator's answers (s) to (bf)). Prior "2026-12-07"   # RE-STAMPED 2026-12-07 (the hand-edit rule is ruled, operator ruling 2026-12-06 (n)): prd->arch cascade after FR-16 and FR-53 were amended with CAP-27 and CAP-35; no AD added, amended or removed; see § Currency reconciliation — 2026-12-07. Prior "2026-12-06"   # RE-STAMPED 2026-12-06 (scribe's part of the move to BMAD v7, the operator's rulings (a) to (k) of that day; Epic 44): prd->arch cascade after FR-57, FR-58 and FR-59 were registered and FR-16 amended; no AD added, amended or removed; see § Currency reconciliation — 2026-12-06. Prior "2026-11-30"   # RE-STAMPED 2026-11-30 (every harness reads the whole contract, its card and its skills, operator rulings D30 to D33 of 2026-11-30; Epic 43): prd->arch cascade after FR-16 (<- CAP-27) was amended and CAP-29 amended, then again after the Fable review (D39, D42) and its re-review (D46, D47; the AD-2 citation corrected to its rule's words); no AD added, amended or removed; see § Currency reconciliation — 2026-11-30. Prior "2026-11-29"   # RE-STAMPED 2026-11-29 (the rulings and the lessons reach every harness, operator rulings of 2026-11-29; Epic 42): prd->arch cascade after FR-16 (<- CAP-27) was amended; no AD added, amended or removed; see § Currency reconciliation — 2026-11-29. Prior "2026-11-28"   # RE-STAMPED 2026-11-28 (two-tier team memory, operator rulings 2026-11-28; Epic 37): prd->arch cascade after FR-55 (<- CAP-36) and CAP-1's amendment; the structural seed gains .claude/memory/hubs/; no AD added or amended. Prior "2026-11-25"   # RE-STAMPED 2026-11-25 (scribe Story 35.1, operator ruling 2026-11-25): prd->arch cascade after the Spec amendment of the same day (CAP-26: every shipped store keeps the compile time, in its existing schema); no AD names the stamp or the stores' schema, so no AD moves. Prior "2026-11-11"   # RE-STAMPED 2026-11-11 (cutover readiness, Story 31.3): prd->arch cascade for the PRD's § Currency reconciliation — 2026-11-11 (cutover readiness); AD-3's rule and AD-9's input contract state the nested metadata.type schema as the Spec's AD-3 and AD-9 do; the Stack row reads python >=3.14; the Naming convention names the five command groups; sources re-point the legacy spec to archive/; no AD added, removed or renumbered. See § Currency reconciliation — 2026-11-11 (cutover readiness). Prior "2026-11-05"   # RE-STAMPED 2026-11-05 (EGM audit, marshal Story 113.18): chain-currency cascade (PRD -> arch); no CAP, FR or AD is minted. Prior "2026-11-01"   # RE-STAMPED 2026-11-01 (EGM fleet audit, marshal Story 113.7): prd->arch cascade for the PRD's § Currency reconciliation — 2026-11-01 (EGM fleet audit) (CAP-27 and CAP-29..32 re-derived; fix stories 19.4, 22.2, 23.2, 25.2); checked against every AD, no AD moves. See § Currency reconciliation — 2026-11-01 (EGM fleet audit). Prior "2026-10-26"   # RE-STAMPED 2026-10-26 (CAP-7 retrofit, Epic 29): prd->arch cascade; no decision changes. Prior "2026-10-26"   # RE-STAMPED 2026-10-26 (Story 27.1): prd->arch cascade for the PRD's § Currency reconciliation — 2026-10-26 (Story 27.1) (the instruction surface; no requirement moves); no AD moves. See § Currency reconciliation — 2026-10-26 (Story 27.1). Prior "2026-10-15"   # RE-STAMPED 2026-10-15: prd->arch cascade after the 2026-10-15 PRD re-stamp (a stale surface glob re-pointed); no AD amended. Earlier: RE-STAMPED 2026-10-03 (Phase 4+5): prd->arch cascade for the Phase 4+5 deferral rulings (Epic 26, a fix story); no AD amended. Earlier: RE-STAMPED 2026-09-28: chain-currency cascade (prd -> spine) after the 2026-09-28 PRD re-stamp; no AD change. Prior 2026-09-25   # RE-STAMPED 2026-09-25: chain-currency cascade (prd -> spine) after the 2026-09-25 PRD re-stamp; no AD change. Prior 2026-09-20
currency_review: "Reviewed 2026-09-17 — one-chain scribe fold remint; no AD added or changed."
binds: [FR-1, FR-2, FR-3, FR-4, FR-5, FR-6, FR-7, FR-8, FR-9, FR-10, FR-11, FR-12, FR-13, FR-14, FR-15]
sources:
  - '_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/prd-pyforge-scribe-2026-07-25/prd-pyforge-scribe-2026-07-25.md (+ addendum.md) — the binding contract'
  - '_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/brief-pyforge-scribe-2026-07-25/brief-pyforge-scribe-2026-07-25.md'
  - '_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/market-agent-team-memory-research-2026-07-25/market-agent-team-memory-research-2026-07-25.md'
  - '_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/domain-team-knowledge-graph-domain-research-2026-07-25/domain-team-knowledge-graph-domain-research-2026-07-25.md'
  - 'archive/docs/specs/claude-team-memory.md (legacy — adopted as Wave 1 scope)'
  - 'src/shared/packages/pyforge-warden/ (shipped sibling package — packaging precedent)'
companions: []
title: "Architecture Spine — pyforge-scribe"
---

# Architecture Spine — pyforge-scribe

## Design Paradigm

**Event-sourced capture with a derived, rebuildable read-model (CQRS-lite).**
`scribe capture` is the **write path**: every decision, ADR, runbook, or
promotion lands as an immutable, append-only record — never edited in place,
only superseded. `scribe graph compile --nightly` is the **projection
builder**: it re-derives the graph entirely from the write-path's records
(plus the other real-tool surfaces named in FR-9), so the graph is always
disposable and rebuildable, never a second source of truth. `scribe recall`
is the **read path**: it queries the compiled projection only, never the raw
capture log directly, keeping query logic decoupled from capture format.

This is not a borrowed abstraction — it is the shape this repo's own
`bmad-spec` `.memlog.md` discipline already proves out (append-only log,
derived artifacts re-rendered from it on demand), and it is the
storage-engine-agnostic version of Graphiti's bi-temporal fact-supersession
pattern the domain research flagged as the one piece of prior art worth
architecting toward (`domain-team-knowledge-graph-domain-research-2026-07-25.md`
§ Domain Analysis). Layers:

| Layer | Lives in | Role |
|---|---|---|
| Capture (write) | `scribe capture` | Appends immutable records; the only mutation path for decisions (AD-1) |
| Promotion boundary | `scribe capture --promote` | Reads user-local memory (foreign input), writes `.agents/memory/` + a pointer stub (AD-2) |
| Projection (compile) | `scribe graph compile --nightly` | Rebuilds the graph from named tool surfaces; never accepts direct edits (AD-1, AD-5) |
| Query (read) | `scribe recall` | Reads the compiled projection only; every answer is cited (AD-8) |
| Adapters | `GraphStore` port, `LLMAdapter` (optional) | Swap points for the two genuinely volatile dependencies (AD-5, AD-6) |

Everything below either enforces this paradigm at a divergence point or seeds
cold-start structure. The PRD is the requirements contract; this spine fixes
only what independently-built units could get wrong.

## Invariants & Rules

Dependency direction (a rule, not an illustration):

```mermaid
graph TD
  CLI["CLI: scribe capture / graph compile / recall"] --> CORE["Core: capture.py, promote.py, compile.py, recall.py"]
  CORE --> GSTORE["GraphStore port"]
  CORE --> TMEM[".agents/memory/ (team memory, Wave 1)"]
  CORE --> ULOCAL["user-local auto-memory (read-only + pointer-stub write)"]
  GSTORE --> ENGINE["concrete graph engine (Deferred — flat-file or embedded-graph adapter)"]
  COMPILE["compile.py readers"] --> GITLOG["git history"]
  COMPILE --> MEMLOGS[".memlog.md files"]
  COMPILE --> RETROS["retros / CHANGELOGs / docs/dreams/"]
  COMPILE --> TMEM
  COMPILE --> GSTORE
  RECALL["recall.py"] --> GSTORE
  RECALL -.optional, off by default.-> LLMA["LLMAdapter (local model, opt-in)"]
```

### AD-1 — Append-only capture is the single source of truth; the graph is always rebuildable, never hand-edited `[ADOPTED]`

- **Binds:** FR-1, FR-9, FR-10, FR-11
- **Prevents:** the graph drifting from the record it was compiled from — the exact Sentinel-diagnosed disease ("the graph is there; nobody writes it down") recurring inside Scribe itself
- **Rule:** `scribe capture` writes are the only mutation path for decisions/ADRs/runbooks. `scribe graph compile` never accepts direct graph edits — the compiled graph is 100% derived and re-computable from source records at any time, from scratch, with the same result (subject to source-content changes). No component queries or mutates the compiled graph store except via the compile step (write) and `scribe recall` (read).

### AD-2 — Promotion boundary: user-local memory is foreign input, mutated only via the pointer-stub write

- **Binds:** FR-3, FR-5, FR-6, FR-7
- **Prevents:** Scribe's write surface leaking into files or directories it doesn't own (the failure mode the legacy spec's FR-7 protected against); accidental double-promotion of an already-promoted entry
- **Rule:** the only write Scribe performs outside `.agents/memory/` and its own package/graph-store paths is the pointer-stub rewrite (FR-5) of a confirmed-promoted user-local entry — and that happens only after explicit human confirmation (FR-3), gated by the idempotent `promoted: true` check (FR-6). No other file under `~/.claude/projects/<encoded-path>/memory/` is ever touched.

### AD-3 — Frontmatter/type-taxonomy parity is byte-compatible with user-local auto-memory `[ADOPTED — legacy FR-1/FR-8]`

- **Binds:** FR-1, FR-8
- **Prevents:** a translation layer that could silently drop or corrupt fields during promotion, or diverge from Claude Code's own auto-memory schema
- **Rule:** `.agents/memory/<type>/*.md` frontmatter is `name`, `description` and a nested `metadata.type`, identical in shape to Claude Code's user-local auto-memory schema (`CaptureRecord.to_frontmatter` writes it); `metadata.type` ∈ `{feedback, project, reference}` exactly; no other key is required, and `supersedes` is optional, written only when set (AD-9). *(Wording amended 2026-11-11, Story 31.3, to follow the Spec's AD-3: the 2026-07-25 text placed `type` at the top level, which no record or writer uses. The decision is unchanged.)*

### AD-4 — Fact supersession, never deletion (storage-engine-agnostic)

- **Binds:** FR-10
- **Prevents:** losing historical accuracy when a decision changes; a query returning a stale "current" fact after it has been superseded, or losing the superseded fact's traceability entirely
- **Rule:** a capture that names a prior record as superseded marks that prior record's validity as ended in the compiled graph — it is never deleted or overwritten. This rule binds at the projection-builder level (`compile.py`), independent of which concrete `GraphStore` adapter is active.

### AD-5 — Storage engine is an adapter behind a `GraphStore` port; no direct engine imports outside it

- **Binds:** FR-9, FR-10, FR-11
- **Prevents:** the KuzuDB-archival lesson recurring inside Scribe — premature lock-in to an embedded-graph engine that could itself go unmaintained (domain research: KuzuDB archived Oct 2025 after an acquisition; LadybugDB is its 2026 successor but unproven)
- **Rule:** `compile.py` and `recall.py` interact with the graph only through a `GraphStore` protocol (write: `upsert_node`/`invalidate_edge`-shape operations; read: query-by-citation-path operations). No module outside the concrete adapter implementation may import a specific storage engine's client library directly. The concrete engine (flat-file/index extending `.agents/memory/MEMORY.md`'s pattern, vs. an embedded graph database) is chosen at epics/implementation time (see Deferred) — this AD fixes the swap point, not the choice.

### AD-6 — Air-gap by construction: zero required network reachability by default

- **Binds:** all FRs; explicitly gates FR-9, FR-11, FR-12
- **Prevents:** a dependency silently phoning home, which would falsify the air-gap claim both research reports single out as Scribe's primary durable differentiator (market research § Market Differentiation; domain research § Regulatory Focus) and which the PRD makes a testable NFR (SM-5)
- **Rule:** the default configuration performs zero outbound network calls for `scribe capture`, `scribe graph compile`, or `scribe recall`. Any optional network-touching capability (e.g., a future hosted-LLM backend for `recall`'s answer synthesis) is opt-in, off by default, and gated behind an explicit flag — consistent with the `_check_offline_gate()` / `P-07`-style precedent already established in this repo's `deckcraft` architecture. `scribe recall`'s v1 default path (FR-12/FR-13's "no LLM required" option, PRD Open Question 3) must not require network reachability to return a grounded answer.

### AD-7 — CLI is the sole public contract; internal modules are not a consumer-facing surface

- **Binds:** FR-14, FR-15
- **Prevents:** downstream pyforge-* stations (Herald, Marshal, Doctor — per the Dream's future consumers) coupling to Scribe's internal module layout instead of its stable command surface
- **Rule:** `pyforge.scribe`'s public `__init__.py` exports only what the CLI itself needs. Other components integrate with Scribe via the `scribe` CLI (subprocess or `typer` `CliRunner`-style invocation) or a documented, explicitly-versioned Python API — never by importing `pyforge.scribe.compile` or `pyforge.scribe.graph_store` internals directly.

### AD-8 — Recall never fabricates a citation

- **Binds:** FR-12, FR-13
- **Prevents:** the ungrounded-answer trust failure the PRD names as a top risk — an LLM-plausible but uncited `scribe recall` response would collapse the entire "answer from memory, not a guess" premise
- **Rule:** every `scribe recall` response either includes at least one citation resolvable to a real captured record (file path / capture ID / commit), or returns an explicit "no grounded answer found" result. No code path in `recall.py` may return synthesized prose without a resolvable citation attached.

### AD-9 — Wave boundary: Wave 2 is additive over Wave 1's file contract, never a breaking migration of it

- **Binds:** FR-9 (compile reading `.agents/memory/` as one of its inputs)
- **Prevents:** Wave 2's graph-compile work forcing a reformat of Wave 1's already-shipped `.agents/memory/` entries
- **Rule:** `.agents/memory/` frontmatter (`name`, `description`, nested `metadata.type`; AD-3) is a stable input contract for `compile.py`. Wave 2 development must read that format as-is; if Wave 2 needs additional metadata, it is additive (new optional fields, such as the `supersedes` line of Story 2.3), never a breaking rewrite of Wave 1's schema.

### AD-10 — A knowledge pack has one layout, one record and one registry

- **Binds:** FR-63 to FR-65 and FR-68 to FR-71 (SCRIBE-CAP-46 to SCRIBE-CAP-50). Read by steward Stories 181.1 and 181.2, doctor Story 90.1 and marshal Story 143.1, which cite it as `scribe:AD-10`.
- **Prevents:** five Stories each inventing the shape of a pack, of its record or of the registry, and a check that reads a shape no pack has.
- **Rule:** the lead's design of 2026-12-25, written as one contract on the operator's word of that day ("Finish everything", whose line named "contract"), and revised the same day after a validation and two reviews.
  - **Layout.** A pack is `.agents/skills/<pack>/`, and `<pack>` ends in `-knowledge`. `SKILL.md` is the card: at most 150 lines, with `name` equal to the folder's name and a `description`; `compatibility` only where a pack serves one harness. `references/` holds one file for each snapshot, under the file name it had in `.claude/docs/`, its body unchanged but for the lines that name a sibling snapshot's file. A card whose `metadata` reads `draft: true` marks a pack not yet filled. Each pack is named in the group `knowledge` under `[groups]` of `docs/governance/estate-skills.toml` and has its link in each link folder. `references/questions.md` holds the pack's questions. The five packs: `bmad-v7-knowledge`, `conda-forge-upstream-knowledge`, `kedro-knowledge` (three snapshots), `vizro-knowledge`, `egm-knowledge`.
  - **Record.** YAML frontmatter at the head of each snapshot: `captured` (a quoted date), `refresh` (`addendum` or `rewrite`) and `verified-against`, a mapping of pin name to quoted version. The conda-forge snapshot's record of 2026-12-23 holds `verified-against` already and gains the other two keys.
  - **Questions.** Each question in `references/questions.md` is a list item with an `Answer:` line, a `Source:` line that names a snapshot file and one of its headings, and an `Expect:` line of one or more quoted strings. Each `Expect:` string is in the text under the heading its `Source:` names, so a refresh that removes an answer fails the standard. A heading survives an edit that moves lines. A pack holds at least ten; a draft pack holds placeholders and is exempt from the count.
  - **Registry.** `docs/governance/pyforge-knowledge-packs.toml`, `schema = 1`. It holds where each version is read, and no version. `[[pack]]` has `name` and `owner`. `[[pack.snapshot]]` has `file` and `refresh`. `[[pack.snapshot.pin]]` has `name`, `source` (one of `lock`, `pixi-toml`, `skills-lock`, `module-set`, `plugin-commit`, `conda-build-config`), `key`, `rule` (`equal` or `floor`) and, for `lock`, `environments` and `platforms`: a lock pin speaks only for the pairs it names. `[[pack.upstream]]` has `repo` (`owner/name`), `pin` (the pin whose recorded version an upstream release is compared with), `tags` (a Python regular expression with one group, the version in a release tag) and, where upstream publishes one, `docs`. Where the pin is a commit, the comparison is with the commit the newest matching tag points to. `[[known-gap]]` has `pack`, `snapshot`, `pin` or `statement`, `recorded`, `tree`, `reason` and `since`. A gap that names a `statement` is listed and never judged against the tree.
  - **The join.** A record and its registry row join on the pin's name, both ways: a pin in one and not in the other is a finding, and so is a pack folder or a snapshot the registry lacks, and a registry row whose folder or snapshot the tree lacks. A draft pack is listed, and no pin of it is judged.
  - **Check.** `scripts/knowledge_currency_check.py`, the pixi task `knowledge-currency-check`, repo scope, exit 0 current, 1 findings, 2 cannot judge. Its tests are `tests/scripts/test_knowledge_currency_check.py`.
  - **Marks.** For a snapshot refreshed by rewrite, and for every addendum written from 2026-12-25: `[read]`, `[run]`, `[corrected]`, `[reading]`, `[unverified]`, `[docs differ]`, `[experimental]` and `[main]`. `[obs]` becomes `[run]` and `[inferred]` becomes `[reading]`. A mark is a bracket, outside code spans and fenced blocks, whose text begins with one of those marks or with an old one; what follows inside the bracket is a qualifier and stays, as in `[run with 4.2.11]` or `[run, docs differ]`. A bracket that begins with any other word, as `[str]`, is no mark. A statement with no mark was read in the source its section names. A snapshot refreshed by addendum keeps the marks and the legend of its body.
  - **Tests of the standard.** `src/shared/packages/pyforge-scribe/tests/meta/test_knowledge_pack_standard.py` holds the layout, the record, the questions and the marks; `test_claude_docs_is_empty.py` beside it holds the old folder empty and the live set free of its paths. The live set is the instruction files, team memory, skill cards and indexes, `docs/how-to/`, `docs/reference/` outside `knowledge/`, `scripts/` and `src/`; the planning store, Dreams, memlogs, archives and snapshot bodies are outside it, and so are the two tests that name the old folder to hold it retired, the guard test and `test_instruction_surface_parity.py`.
  - **Pages.** `scripts/docs_knowledge_pages.py`, with `--check` and `--root` as the docs currency source asks of a generator, makes `docs/reference/knowledge/index.md` (the catalog), `<pack>.md` (the card) and `<pack>--<snapshot>.md`.
  - **Growth.** One pack covers one tool family. Knowledge takes at most twelve skill names, counted in the estate list's knowledge group; the pack-standard test fails at the thirteenth, and the answer is a family pack with one more snapshot, never a higher limit. A snapshot under 300 lines joins a family pack. Both numbers are the operator's ruling of 2026-12-25, '12 packs, 300 lines (Recommended)'; Story 54.2 holds them.
  - **Scaffold.** `scripts/knowledge_pack_new.py`, the pixi task `knowledge-pack-new <pack>`, lays a pack as a draft from one template, the folder `scripts/knowledge_pack_template/`: the card, one snapshot whose record holds `captured`, `refresh` and an empty `verified-against`, and the questions file with placeholders. It takes the owner (default `scribe`), the refresh mode (default `rewrite`) and the snapshot's file name. It adds the registry row, the name in the estate group and the link in each link folder. The standard skips the count of questions for a draft, the check lists it, and the compile and the page generator skip it; the runbook's last step of adding a pack removes the mark. The seed's template pack is a copy of that template, held equal by a marshal meta-test. It is a script and no scribe command, so scribe's package names no harness folder, and it carries no flag.
  - **Coverage.** `[[pack]]` gains `packages`, the names of the library catalog's packages the pack covers, and `tools`, its other tools, which no check judges. `[[wanted]]` rows are the operator's and hold `tool` and `reason`; a generator reads them and writes none. The catalog lists each name that `catalog_entries` of `scripts/llms_full_check.py` returns from `docs/reference/library-llms-full.md`, by section, and each wanted tool, with its pack or none, and the count of packs.
  - **Proof.** `scripts/knowledge_proof.py` starts on the operator's explicit ask only (`--operator-ask`, as the live probe takes it), one harness for each run. It asks each question in a session on a scratch copy that holds the pack and in one on a copy without the pack's folder, links and generated pages; a session has the tools that read and search files and no other. An answer agrees when it holds every `Expect:` string, letter case set aside. Both answers of each question go to a results file outside the tree; the tracked result is one row of `docs/governance/knowledge-proofs.toml`: `pack`, `date`, `harness`, `questions`, `with` and `without`. Its grading runs on recorded transcripts with no session. It is a script and carries no flag.
  - **Names other stations use.** Doctor's source is `knowledge-upstream-watch`. The seed's four artifacts are `knowledge-registry` and `knowledge-template-pack`, which it seeds, and `knowledge-currency-check` and `knowledge-runbook`, which it keeps current. The flags are `pyforge.scribe.recall_knowledge_packs` and `pyforge.marshal.seed_knowledge_packs`. The runbook is `docs/how-to/refresh-a-knowledge-pack.md`.

## Consistency Conventions

| Concern | Convention |
|---|---|
| Naming (entities, files, modules) | CLI commands: `scribe capture`, `scribe graph compile`, `scribe recall` (verb-first, matching the Dream's CLI Cadence exactly); five command groups since Epics 6 and 24 (`capture`, `recall`, `graph`, `index`, `catalog`; FR-14, recorded in the Spec's `contract.md`). Python modules: `pyforge/scribe/{cli,capture,promote,compile,recall,graph_store,models}.py`. Captured record files: same convention as `.agents/memory/<type>/<slug>.md` (Wave 1, AD-3); graph-store-internal naming is engine-specific and owned by the concrete adapter (Deferred). |
| Data & formats | Captured records are Pydantic models internally (id, type, text, supersedes: id \| None, captured_at UTC, source), serialized to the `.agents/memory/` frontmatter+body shape at the promotion boundary (AD-2/AD-3) — matching this repo's `deckcraft` precedent of one Pydantic model family as the inter-module contract. Timestamps: UTC, ISO 8601, matching the legacy spec's pointer-stub `YYYY-MM-DD` convention for human-facing dates and full `datetime` for internal record ordering. |
| State & cross-cutting | No component mutates the graph store except `compile.py` (AD-1). No component writes outside its FR-7/AD-2 boundary. All network-touching code paths consult an offline gate before any call (AD-6). Structured logging over `print()`, matching the `deckcraft` precedent (`P-10`), for compile-step audit trails. |
| CLI exit codes | `0` success, non-zero on capture/compile/recall failure; `scribe recall` returning "no grounded answer found" is exit `0` (a valid, non-error result) — only a hard failure (unreadable graph store, malformed input) is non-zero. |

## Stack

Seed — verified against the live root `pixi.toml` (2026-07-25) and the
shipped `pyforge-warden` sibling package's `pyproject.toml`/`pixi.toml`
(the only precedent for a `pyforge-*` workspace member in this repo).

| Name | Version |
|---|---|
| Python (member-package floor) | `>=3.14` (the only supported runtime: `pyproject.toml` `requires-python = ">=3.14"`, the root `pixi.toml` `python = ">=3.14.7,3.14.*"`, and the package `pixi.toml` since Story 33.2; raised from the 2026-07-25 `>=3.12` on 2026-09-07, § Runtime floor) |
| `typer` | `>=0.27.0` (already in-env; CLI framework, matches `deckcraft`'s precedent) |
| `gitpython` | `>=3.1.53` (already in-env; git-history reader for the compile step's FR-9 input) |
| `pydantic` | version deliberately unbound here — present but commented-out in a couple of the repo's `pixi.toml` feature blocks at intake time; confirm the exact floor when Wave 1 implementation starts, do not assume a specific pin from this spine |
| `duckdb` | `>=1.5.4` (already in-env) — a **candidate** `GraphStore` adapter implementation (e.g. via a graph-query extension), not a bound decision (AD-5, Deferred) |
| `hatchling` | build backend, matching `pyforge-warden`'s `pyproject.toml` precedent exactly |
| `pixi-build-python` | `0.*`, matching `pyforge-warden`'s `[package.build.backend]` precedent |

## Structural Seed

Packaging convention adopted verbatim from the shipped `pyforge-warden`
sibling package — the only precedent in this repo for a `pyforge-*`
workspace member (the code owns the detail once it exists):

```text
src/shared/packages/pyforge-scribe/       # pixi-build workspace member (matches pyforge-warden's Option B)
  pixi.toml                               # [package] table; pixi-build-python backend; NO [workspace] table (member, not root)
  pyproject.toml                          # hatchling backend; [project.scripts] scribe = "pyforge.scribe.cli:main"
  src/
    pyforge/
      scribe/
        __init__.py                       # public API surface (AD-7) — minimal, CLI-facing only
        cli.py                            # typer app: capture / graph compile / recall subcommands
        capture.py                        # Wave 1: append-only write path (AD-1)
        promote.py                        # Wave 1: promotion boundary — reads user-local memory, writes .agents/memory/ + pointer stub (AD-2)
        compile.py                        # Wave 2: projection builder — reads named tool surfaces, writes via GraphStore port (AD-1, AD-5)
        recall.py                         # Wave 2: query path — reads GraphStore only, cites every answer (AD-8)
        graph_store.py                    # GraphStore port/protocol + the concrete adapter (engine choice open — see Deferred)
        models.py                         # Pydantic record/graph-node models (Consistency Conventions § Data & formats)
        py.typed
  tests/
    unit/
    fixtures/                             # sample .agents/memory/ entries, sample memlogs, sample git histories
root pixi.toml additions (mirroring pyforge-warden's blocks):
  [feature.pyforge-scribe.dependencies]   # pyforge-scribe = { path = "src/shared/packages/pyforge-scribe" }
  [feature.pyforge-scribe.tasks.*]        # pyforge-scribe-test, pyforge-scribe-build-conda, pyforge-scribe-build-dist

.agents/memory/                           # Wave 1 team-memory tree (legacy spec Story 1) — Scribe's capture-layer foundation
  MEMORY.md                               # lists hubs only (SCRIBE-CAP-36, 2026-11-28)
  hubs/                                   # one file per hub; each lists its records under ## Entries
  feedback/  project/  reference/

CLAUDE.md                                 # human-edited: @.agents/memory/MEMORY.md import (legacy spec Story 5)
```

Wave sequencing (the operational envelope this altitude owns): Wave 1
(`capture.py`, `promote.py`, the `.agents/memory/` tree) ships first and is
independently useful; Wave 2 (`compile.py`, `recall.py`, `graph_store.py`)
depends on Wave 1's `.agents/memory/` tree existing as one of its compile
inputs (AD-9) but not on any Wave 2 module. No persistent daemon in either
wave — `scribe graph compile --nightly` is invoked on a schedule (cron, CI,
or manual) exactly like `deckcraft`'s benchmark/init tasks are invoked
on-demand, never a long-running service (consistent with AD-6's air-gap
posture — nothing listens on a port by default).

## Capability → Architecture Map

| Capability | Lives in | Governed by |
|---|---|---|
| FR-1 frontmatter schema parity | `.agents/memory/`, `promote.py` | AD-3 |
| FR-2 MEMORY.md index size discipline | `.agents/memory/MEMORY.md` (convention-only, no gate in Wave 1) | AD-3 |
| FR-3 proposal-then-confirm promotion | `promote.py` | AD-2 |
| FR-4 team-voice rewrite | `promote.py` | AD-2 |
| FR-5 pointer stub after promotion | `promote.py` | AD-2 |
| FR-6 already-promoted detection (idempotency) | `promote.py` | AD-2 |
| FR-7 write-boundary (read-only outside owned paths) | `capture.py`, `promote.py`, `compile.py` | AD-2 |
| FR-8 type taxonomy match | `.agents/memory/{feedback,project,reference}/` | AD-3 |
| FR-9 nightly compile reads named tool surfaces | `compile.py` | AD-1, AD-5, AD-9 |
| FR-10 fact supersession | `compile.py`, `graph_store.py` | AD-1, AD-4, AD-5 |
| FR-11 compile is unattended and idempotent | `compile.py` | AD-1, AD-6 |
| FR-12 grounded, cited recall | `recall.py` | AD-8 |
| FR-13 recall is queryable by any session/operator | `recall.py`, `graph_store.py` | AD-5, AD-8 |
| FR-14 CLI is the public contract | `cli.py` | AD-7 |
| FR-15 pixi workspace membership | `src/shared/packages/pyforge-scribe/`, root `pixi.toml` | Structural Seed (pyforge-warden precedent) |

## Decisions & Assumptions (unattended intake)

No human elicitation occurred; nothing was invented beyond what the PRD,
brief, research reports, and the shipped `pyforge-warden` precedent already
settled.

1. **Paradigm, packaging convention, and the `GraphStore` port are `[ADOPTED]`/derived**, not invented — the PRD's D-1 supersession decision settled that Scribe is a real package; `pyforge-warden`'s shipped `pyproject.toml`/`pixi.toml` shape is the only in-repo precedent and is followed exactly rather than re-derived.
2. **Altitude = feature**: this spine keeps Wave 1 and Wave 2 (the PRD's two features-worth of scope) coherent; per-story detail belongs to `bmad-create-epics-and-stories`. `[ASSUMPTION]`
3. **Stack verification** was performed against the live root `pixi.toml` and the shipped `pyforge-warden` package (2026-07-25) rather than fresh web lookups for already-in-env dependencies (`typer`, `gitpython`, `duckdb`) — consistent with the atlas spine's precedent that the in-repo conda-forge-resolved environment is ground truth over upstream declarations. `pydantic`'s exact version was **not** verified (commented out in the intake `pixi.toml` at two feature blocks) — flagged, not assumed.
4. **Graph storage engine is deliberately left open** (AD-5, Deferred) — this is a direct, explicit carry-forward of the PRD's Open Question 1 and the domain research's KuzuDB-archival finding; the spine's job was to fix the *port*, not force a premature engine choice.
5. **`scribe recall`'s LLM-optionality (AD-6, PRD Open Question 3)** is resolved here only to the extent of "must not be required" — the concrete decision (pure retrieval+citation vs. optional local-LLM synthesis) is Deferred to epics/implementation.

## Deferred

Intentionally undecided, each with its owner/revisit condition:

- **`GraphStore` concrete engine** (flat-file/index extending `.agents/memory/MEMORY.md`'s pattern vs. an embedded graph database, e.g. a LadybugDB-class successor to the archived KuzuDB) → epics/implementation phase, gated by a small spike comparing the two against Wave 2's actual query needs (PRD Open Question 1). *(Closed — flat-file won v1 without the spike; the engine question then became a plugin surface. See § Currency reconciliation.)*
- **`scribe graph compile`'s exact v1 input glob list** (which `.memlog.md` files, which retro/CHANGELOG paths, how much of `docs/dreams/`) → epics/implementation phase (PRD Open Question 2); AD-1/AD-9 fix the shape, not the list.
- **`scribe recall` output format** (plain text vs. structured JSON vs. both) → epics/implementation phase (PRD `[ASSUMPTION 9.2]`); no product requirement distinguishes them yet.
- **`scribe recall`'s LLM-optionality** — pure grounded retrieval (return the matching record + citation, no generative synthesis) vs. an opt-in local-LLM synthesis layer → epics/implementation phase (PRD Open Question 3); AD-6/AD-8 bind that whichever is chosen, it stays air-gap-safe and citation-honest.
- **ADR-format interop** — whether `scribe capture --type decision` formally adopts the `docs/adr/`-style numbering/format the domain research found as dominant practice, or keeps its own vocabulary → epics/implementation phase (PRD Open Question 4); does not affect this spine's invariants either way.
- **`anthropics/claude-code#38536` watch-item** (native team-shared memory) — no action; re-check at Wave 1 implementation start and at Wave 2 kickoff (PRD Open Question 5).
- **Legacy `CLAUDE.md` § "BMAD ↔ conda-forge-expert integration" de-duplication** (PRD Open Question 6 / legacy spec Q3) → human-reviewed edit at Wave 1 implementation, explicitly out of Scribe's own write-boundary (AD-2/AD-7 do not cover `CLAUDE.md`).
- **`pydantic` exact version pin for the new package** → confirmed at Wave 1 implementation start against the then-current root `pixi.toml`. *(Done — the shipped `pyproject.toml` carries the resolved pin.)*

## Currency reconciliation — 2026-08-26

Reconciled against the re-cut PRD (updated 2026-08-26, § Currency reconciliation), the shipped code at `src/shared/packages/pyforge-scribe/` through commit `2d264c7f5c` (2026-08-26), and the Unifying Strategy pack (`spec-pyforge-unifying-strategy`, updated 2026-08-26). The nine ADs all held through ship and through three post-ship epics; none required correction. What this spine's static sections no longer show:

**AD-5 held, then compounded.** The `GraphStore` port shipped as a `typing.Protocol` (`graph_store.py:59` — structural typing, no concrete base class; the strategy SPEC's "no `GraphStore` class exists in `pyforge-scribe`" phrasing means exactly this). No story after 2.1 touched the port's internals, and the deferred engine choice resolved *without* ever forcing one:
- `FlatFileGraphStore` (v1, one deterministic JSON file at `.claude/data/pyforge-scribe/graph.json`) — still the default.
- **SCRIBE-CAP-18 plugin registration** (Epic 4 / Story 4.1, 2026-08-24): drivers register on the shared `pyforge.core.hooks` contract (`GRAPHSTORE_HOOK_SPEC`); `graph_store_plugins.py::open_graph_store` selects by owner (`PYFORGE_GRAPHSTORE_OWNER`; DSN via `SCRIBE_GRAPH_DSN`, plane path via `QUERY_PLANE_DUCKDB`). Callers still never import an engine client — AD-5's rule, now enforced by the factory.
- `PostgresGraphStore` (steward Epic 28.1, 2026-08-25, `graph_store_pg.py`, owner `steward`): pgvector in the schema-isolated `scribe_schema`; semantic recall behind the same port (canopy FR-36, 28.2).
- `PlaneGraphStore` (steward 34.5 / canopy FR-50, 2026-08-26, `graph_store_plane.py`, owner `atlas`): node snapshot + `FLOAT[N]` HNSW-rankable embeddings on the SCRIBE-CAP-19 query plane (`atlas.duckdb`; refuses in-memory DuckDB and Chroma by construction).

**Operator decision 2026-08-26 (`query-plane-scribe-cutover`, strategy SPEC § Open Questions): dual-write for now.** The plane, via the 34.5 store-port driver, is **primary** and satisfies FR-36; `scribe_schema` pgvector **stays written as the safety net** until the plane has operating history — its retirement is a future explicit decision, not an implication. Lexical recall may stay local (flat-file). This spine's addenda and any epic derived from it must not treat the PG path as retired.

**AD-6 held under semantic recall.** Embeddings (`embeddings.py::embed_text`) are deterministic and local — no model download, no network call; the default configuration (flat-file owner, lexical recall) still performs zero outbound calls, and the PG/plane drivers activate only via explicit owner/env selection. Air-gap-by-construction survives the semantic upgrade.

**AD-7's consumer list materialized.** Integration now happens through: the `scribe` CLI and unified `pyforge scribe` grammar (SCRIBE-CAP-5); `POST /stations/scribe/mcp` (SCRIBE-CAP-4); the portal slice at `/stations/scribe/` which submits recall queries via `PortalClient` only (Story 5.2 — no raw HTTP, enforced by `tests/meta/test_first_portal_slice.py`); the SKF domain skill (`.claude/skills/pyforge-scribe/`, CLI-only guidance) and `bmad-agent-scribe` persona (Story 5.1). Five-tier station shape declared complete 2026-08-26 (strategy Epic 37.1).

**Module inventory drift** (Structural Seed shows the 2026-07-25 plan): the shipped tree adds `embeddings.py`, `transcripts.py` (Epic 3 — transcript scanning into the reviewed promotion flow, and transcripts as a sixth compile surface with provenance; an amendment to the PRD's transcript non-goal, recorded there), `graph_store_pg.py`, `graph_store_plane.py`, `graph_store_plugins.py`, and a `tests/meta/` tier (persona/skill/portal conformance). AD-1 (rebuild-from-scratch compile), AD-4 (invalidate-never-delete), and AD-9 (additive-only input contract) held unchanged through all of it — the transcript surface joined without any rewrite of Wave 1's schema.

**Known engineering debt this spine inherits** (2026-08-08 technical report + `deferred-work-ledger.md`): `promote.py` has never received an adversarial review (RISK-1, open); the nightly compile is unattended-by-construction but unscheduled (RISK-2, still true 2026-08-26); the transcript surface is the only compile surface with no cost bound on the unattended path (DW-FU-3-2-2); recall tie-breaks on node id ascending, which for date-ordered filenames favors the older statement (DW-FU-3-2-4).
- **Scheduling mechanism for `scribe graph compile --nightly`** (cron vs. CI job vs. a bmad-loop-style scheduled task) — not fixed here; AD-6 only requires that whichever mechanism is chosen does not introduce a persistent network-listening daemon. *(Still genuinely open 2026-08-26 — no scheduler invokes the compile; RISK-2 in the 2026-08-08 technical report.)*


## Runtime floor — reconciled 2026-09-07

**Python 3.14 is the only supported runtime.** `pyproject.toml` now declares
`requires-python = ">=3.14"` (marshal Story 32.2, `spec-fleet-consistency-standard` CAP-5),
matching `pixi.toml`'s `python = ">=3.14.7,3.14.*"` and every env-scoped `3.14.*` pin.

Consequence for this spine: no deployment target, container image or CI lane may assume a
3.12/3.13 interpreter for `pyforge-scribe`, and none does today — this records the constraint
rather than changing it. The previous `>=3.12` declaration was never exercised by any
environment in the workspace.


## Currency reconciliation — 2026-09-14

*Chain-currency sweep cascade: the PRD re-dated 2026-09-14 after folding
`spec-pyforge-scribe`'s 2026-09-09 answering pass, which fires the `prd→arch` edge.
This section is the as-built check: does the spine above still describe the package.*

**AD-3 stopped being a compatibility note and became the reason for a product
decision — worth recording, because that is a change in the AD's weight, not in its
text.** The Spec's 2026-09-09 ruling that `scribe capture --type` stays **closed at
`{feedback, project, reference}`** and that ADR numbering is a Non-goal rests entirely
on AD-3: byte-compatible parity with Claude Code's user-local auto-memory taxonomy is
what a fourth `decision` type would break. Verified live this pass: `models.py:34`
declares `CaptureType = Literal["feedback", "project", "reference"]` with
`CAPTURE_TYPES` ordered beside it, and `cli.py:104-105` exposes exactly those three.
AD-3 holds, unmodified; what is new is that a product question now terminates on it.

**AD-5's port is confirmed holding three concrete drivers, and that is what closed the
engine-choice question.** The Deferred section historically called for a spike
comparing a flat-file/index adapter against an embedded graph engine before choosing
the v1 adapter. No spike was ever needed: verified live, `graph_store.py`,
`graph_store_pg.py` and `graph_store_plane.py` coexist behind the port, with
`graph_store_plugins.py` registering them. The Spec now states this plainly ("three
drivers now sit behind it and the port still fixes nothing beyond itself"). **The
architectural lesson, recorded once:** the port did not defer the decision, it
dissolved it — a correctly placed seam turns "which engine" into a deployment
question. AD-5's no-direct-engine-imports rule is what makes that true and is
unchanged.

**Four new scripts joined the governed surface; none is a component.**
`scripts/scribe_pg.py`, `scripts/scribe_nightly_trigger.py`,
`scripts/scribe_install_nightly_trigger.py` and
`scripts/scribe_graph_freshness_check.py` are operator-side infrastructure for the
nightly compile. The architecturally relevant fact — and the one the PRD's SM-4 had
gone stale on — is that **the nightly trigger is now a checked-in systemd-user timer**
(`src/shared/packages/pyforge-scribe/ops/systemd/pyforge-scribe-nightly-compile.timer`),
not a hand-typed crontab line. That makes the trigger a tracked artifact rather than
host state, which is strictly better for the air-gap posture this spine already
assumes. No component boundary moves: `compile.py` is still the schedulable unit.

**One ownership boundary re-affirmed.** The Unifying-Strategy semantic-recall
capability is **steward Story 49.7**'s, not this station's; scribe owns the `recall`
mechanism and does not mint a parallel CAP for steward's outcome (Charter §5). No
module is added here for it.

**No AD added, changed or removed.** `updated:` bumped to record that the cascade ran.

## Currency reconciliation — 2026-09-20 (fleet consistency pass)

*Operator ruling 2026-09-20: every station's PRD, spine and epics are re-stamped in the same pass,
grace period or not, so the whole chain reads current for the foundry cutover. Trigger: the
station Spec's `.memlog.md` gained a 2026-09-20 event — the fleet consistency pass reconciled every
tracked story spec's frontmatter against the sprint ledger, matched each "Ledger status" line,
reconstructed missing Auto Run Results from `main`'s landing commits, fixed invalid frontmatter,
and let `sprint-ledger-sync` roll the epic keys up (`spec→prd→arch` cascade). Bookkeeping only:
no requirement, decision, story or AD changes in this spine. `updated:` bumped to record that the
check ran.*

## Currency reconciliation — 2026-09-25

`prd→arch` edge after the PRD re-stamp of 2026-09-25 (marshal 46.3's session-close ritual
statement and its parity assertions). The parity meta-test was already the enforcement point for
the instruction surface; no AD added, changed or removed. `updated:` bumped.

## Currency reconciliation — 2026-09-28

`prd→arch` edge after the PRD re-stamp of 2026-09-28 (the 2026-09-26 instruction-surface landings and the 2026-09-28
`AGENTS.md` Policy-line reconcile). The parity meta-test stays the enforcement point for the instruction surface, and
`scripts/scribe_pg.py` stays outside the package boundary; no AD added, changed or removed. `updated:` bumped.

## Currency reconciliation — 2026-10-03 (Phase 4+5)

*`prd→arch` cascade for the 2026-10-03 Phase 4+5 rulings (Epic 26 / Story 26.1, a `fix`).* Checked
against every AD: each fix lands inside the module that already owns the behaviour, behind the ports and boundaries
the spine already draws; no port, adapter or package boundary moves, and `src/platform/` still imports no
`pyforge.*`.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-15

*`prd→arch` cascade after the PRD re-stamp of 2026-10-15.* The Spec's surface now names
`src/shared/packages/pyforge-scribe/tests/meta/test_first_portal_slice.py` for the portal recall argv in place of a
never-created platform test; the test lives inside the package boundary the spine already draws, and `src/platform/`
still imports no `pyforge.*`. Checked against every AD: no port, adapter or package boundary moves.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-26 (Story 27.1)

*`prd→arch` cascade for the PRD's § Currency reconciliation — 2026-10-26 (Story 27.1).* The instruction-surface decisions (one `AGENTS.md`, pointers elsewhere, the managed block owned by the skill) hold as written; this story adds lines under them. **Content changed:** this section. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-26 (SCRIBE-CAP-7 retrofit, Epic 29)

prd->arch cascade after the PRD's re-stamp of the same date. No AD changes: the kill switches read through `pyforge.core.flags` (canopy:AD-11, one tree, no second reader), and no exit-code domain moves.

## Currency reconciliation — 2026-11-01 (EGM fleet audit)

*`prd→arch` cascade for the PRD's § Currency reconciliation — 2026-11-01 (EGM fleet audit): the Spec re-derived
SCRIBE-CAP-27 and SCRIBE-CAP-29 to SCRIBE-CAP-32 from `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/research/egm-audit-2026-11-01.md` (23 of 31 findings accepted), and fix stories
19.4, 22.2, 23.2 and 25.2 landed under them.* Each fix was checked against every AD:
- *19.4* fixes docs and widens the SCRIBE-CAP-28 meta-test. No module moves.
- *22.2* changes `down()` in `scripts/scribe_pg.py`, which stays outside the package boundary.
- *23.2* changes the parity meta-test, `scripts/claude_instruction_mode_check.py` and `.claude/settings.json`. These
  are guards on the instruction surface, not package code.
- *25.2* changes `write()` and `digests()` in `catalog.py`. The change sits behind the `scribe catalog bmad-estate`
  verb (AD-7), and the generator still reads only in-tree files plus an optional `--pipeline-truth` file (AD-6).

No port, adapter, store or package boundary moves. `AGENTS.md` now names one dated carve-out to the `src/platform/`
import ban: `src/platform/ingest/github_projects/` imports steward modules under DW-steward-74-1 (EGM RUL-Z4). No
scribe module is involved, so the earlier sections' "`src/platform/` still imports no `pyforge.*`" still holds for
scribe.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-11-05

*Chain-currency cascade (PRD -> arch), EGM audit, marshal Story 113.18.*

The audit record `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/research/egm-audit-2026-11-05.md` and the Spec memlog moved on 2026-11-05. No AD moves.

## Currency reconciliation — 2026-11-11 (cutover readiness)

*`prd→arch` cascade for the PRD's § Currency reconciliation — 2026-11-11 (cutover readiness), Story 31.3: the
Spec was re-derived by Story 31.2 from the 2026-11-10 cutover-readiness entries, and the PRD followed it.*

Each change upstream was checked against every AD:
- *The memory schema.* The Spec states the record frontmatter as `name`, `description` and a nested
  `metadata.type`, with an optional `supersedes` line; the code (`CaptureRecord.to_frontmatter`) and every record
  have always nested it. AD-3's rule and AD-9's input contract now say so. This corrects the wording, not the
  decision: parity with user-local auto-memory is still the rule, and it still closes `--type` at three values.
- *The command surface (FR-14, FR-54).* Five command groups, `capture`, `recall`, `graph`, `index` and `catalog`,
  and a written public contract held by `tests/meta/test_public_contract.py` (Story 31.1). This is AD-7 as
  written: the CLI, the MCP face and a documented, versioned API are the contract, and `contract.md` records it.
  The Naming convention row lists the groups; the dependency diagram and the Structural Seed stay the 2026-07-25
  plan, as § Currency reconciliation — 2026-08-26 already says of the module inventory.
- *FR-51 and FR-52 (SCRIBE-CAP-33, SCRIBE-CAP-34).* `scribe index refresh` and `scribe index move-list` live in `cli.py` and
  `extras/` behind the compile-surface extras' ports (AD-5, AD-6: the cocoindex switch is off by default, and the
  move list needs no graphifyy). SCRIBE-CAP-34 is retired; its verb stays until a Story removes it
  (DW-scribe-cutover-2026-11-10-5), and no AD depends on it.
- *FR-53 (SCRIBE-CAP-35).* `tests/meta/test_spec_not_behind_memlog.py` is a meta-test inside the package boundary that
  reads planning files and git history; it imports `scripts/fleet_scan.py`'s bookkeeping rule and adds no runtime
  component.
- *The runtime floor.* The Stack row read `>=3.12` while § Runtime floor — reconciled 2026-09-07 already said 3.14
  is the only supported runtime; the row now says `>=3.14`, and Story 33.2 made the package `pixi.toml` agree.
- *The suite split (Story 33.1).* The `live_tree` and `postgres` markers split the tests; the `PostgresGraphStore`
  driver stays behind the port (AD-5), and its tests fail, never skip, without the server.

No port, adapter, store or package boundary moves, and no scribe module imports `src/platform/`. **Content
changed:** AD-3's rule and AD-9's rule (wording), the Naming row, the Stack row, `sources:` (the legacy spec
re-pointed to `archive/docs/specs/claude-team-memory.md`) and this section. No AD added, removed or renumbered.

## Currency reconciliation — 2026-11-28 (two-tier team memory)

*`prd→arch` edge: the PRD registered FR-55 (← SCRIBE-CAP-36) on 2026-11-28, and SCRIBE-CAP-1 was amended the same day (Dream §
Realization log, the 2026-11-28 entry).*

- *FR-55 (SCRIBE-CAP-36).* The team-memory tree gains `.claude/memory/hubs/`: `MEMORY.md` lists hubs, each hub lists its
  records. Records stay under `feedback/`, `project/` and `reference/`, so `compile.py`'s memory surface reads the
  same files and AD-5's port is untouched; hubs are an index, not a graph surface. The index test
  (`tests/meta/test_team_memory_index.py`) stays a meta-test inside the package boundary.
- *SCRIBE-CAP-1 (amended).* `capture.py` appends the index line to a hub instead of `MEMORY.md`. AD-1 holds as written:
  capture still only appends, and a superseded or archived record moves with `git mv`, never deleted. AD-2 holds:
  promotion writes through the same `capture()` path. AD-3 holds: the frontmatter schema does not change.
- The FR-2 row's "convention-only, no gate" has been stale since Story 32.2's test; SCRIBE-CAP-36's test is its gate.
- *SCRIBE-CAP-1 (amended again, Story 37.4).* `--description` is a CLI door to the `description=` argument `capture()`
  already takes; AD-7 holds (the CLI is the public contract, and `contract.md` lists the flag).

No port, adapter, store or package boundary moves. **Content changed:** the structural seed (one line) and this
section. No AD added, removed or renumbered.

## Currency reconciliation — 2026-11-29 (the rulings and the lessons reach every harness)

*Chain-currency cascade (PRD -> arch), Epic 42.* FR-16 (← SCRIBE-CAP-27) gains the first-16-KiB rule and the retirement of
the legacy instruction files; SCRIBE-CAP-1 is realized with no text change. No decision moves: promotion stays the
proposal-then-confirmation path through the pointer stub (AD-2), capture stays append-only (AD-1), and the CLI stays the
public contract (AD-7). Reordering `AGENTS.md` and deleting the legacy files touch no port, adapter, store or package
boundary. **Content changed:** this section and `updated:`. No AD added, removed or renumbered.

## Currency reconciliation — 2026-11-30 (every harness reads the whole contract, its card and its skills)

*Chain-currency cascade (PRD -> arch), Epic 43.* FR-16 (← SCRIBE-CAP-27) gains the harness windows, the invariants card, the
curated skills on `.agents/skills` and the parity clauses; SCRIBE-CAP-29's harness table moves behind a trigger; SCRIBE-CAP-1 and
SCRIBE-CAP-36 are realized with no text change. No decision moves: promotion stays the proposal-then-confirmation path
through the pointer stub, which is never deleted (AD-2), capture stays append-only (AD-1), and the CLI stays the public
contract (AD-7). Cutting `AGENTS.md`, the invariants card, the generator `scripts/harness_projection.py` and the
tracked links under `.agents/skills/` touch no port, adapter, store or package boundary of scribe. Cross-station:
marshal's AD-36 (the projected skill tree) is amended under `spec-pyforge-marshal` by marshal Story 136.4, not here.

*The Fable review of the same day (rulings D39 and D42).* The generator also writes the eight depth-1 links
`.claude/skills/pyforge-<station>/SKILL.md` for Claude Code. AD-2 still holds: its rule bounds what Scribe writes,
which is `.claude/memory/`, its own package and graph-store paths, and, after explicit confirmation, the pointer-stub
rewrite of a promoted user-local entry. It says nothing about `.claude/skills/`. `scripts/harness_projection.py` is
a repository script outside the scribe package (`pyforge.scribe`): it imports nothing from it, writes only links, and
runs by hand with `--write`. So it is not Scribe's write path, and AD-2 does not move. FR-16 moves again in place; no
decision moves.

*The re-review of the fix commit, the same day (rulings D46 and D47).* The AD-2 sentence above now cites what AD-2's
rule says. The earlier wording, that AD-2 "keeps the package out of `.claude/skills/` other than its own", named words
AD-2 does not hold (re-review, Low). Ruling D46 keeps SCRIBE-CAP-27 and SCRIBE-CAP-29 `shipped` for their built part, and tags each
clause added on 2026-11-30 `(unbuilt; Story 43.n)` until its Story lands. Ruling D47 maps the invariants card to
`AGENTS.md` clause by clause. FR-16 takes both, in place. Neither touches a port, an adapter, a store or a package
boundary of scribe, so no decision moves.
**Content changed:** this section and `updated:`. No AD added, removed or renumbered.

## Currency reconciliation — 2026-12-06 (scribe's part of the move to BMAD v7)

*Chain-currency cascade (PRD -> arch), Epic 44.* FR-57, FR-58 and FR-59 are registered and FR-16 is amended in place
(the PRD's section of this date). No decision moves. The compile still rebuilds a derived read-model from named
surfaces (AD-1): the planning surfaces change where they are read from, the v7 ticket tree in place of the v6 planning
folders, and the read goes through the one store-path resolver and ticket-tree reader of `pyforge-core`, a package
scribe already depends on, so no port, adapter or store is added and the `GraphStore` port does not move (AD-5). The
resolver and the reader are local, so the compile and recall still make no network call (AD-6). Recall still returns
a cited answer or "no grounded answer found" (AD-8), and a scope still filters by citation prefix. The estate catalog
changes its sources and not its shape: it still derives and never decides. The team-memory test reads
`.claude/memory/` and writes nothing. Re-pointing or archiving a record is a human-confirmed edit under git, outside
Scribe's write path: capture stays the tool's only mutation path and stays append-only (AD-1), and the promotion
boundary does not move (AD-2). The instruction files, the invariants card and the curated links touch no port,
adapter, store or package boundary of scribe. Cross-station: the resolver is marshal's (Story 139.1), and the store
conversion and the fold are steward's (Stories 164.3 and 164.4); neither is decided here.
**Content changed:** this section and `updated:`. No AD added, removed or renumbered.

## Currency reconciliation — 2026-12-07 (the hand-edit rule is ruled)

*Chain-currency cascade (PRD -> arch).* FR-16 and FR-53 are amended in place (the PRD's section of this date): the
operator's ruling (n) of 2026-12-06 has a container ticket's requirement and invariant lines change only through
`bmad-agent-po`, which records the decision in the ticket's `.memlog.md` first, and the meta-test of SCRIBE-CAP-35 judges each
container ticket against its own memlog once Story 44.4 lands. No decision moves. The test reads the tree and writes
nothing, so capture stays the only mutation path (AD-1) and the write boundary does not move (AD-2); it reaches the
tickets through the store-path resolver of `pyforge-core`, as the compile does, and adds no port, adapter or store.
**Content changed:** this section and `updated:`. No AD added, removed or renumbered.

## Currency reconciliation — 2026-12-07 (the operator's answers (s) to (bf))

*Chain-currency cascade (PRD -> arch).* FR-16, FR-53, FR-57, FR-58 and FR-59 are amended in place (the PRD's section
of this title), on the operator's rulings (s) to (bf) of 2026-12-07 (`docs/dreams/pyforge-steward.md`, the entry "The
operator answers what the plan of the move to BMAD v7 left open"). No decision moves. The skill tree: after the move
the skills are real folders under `.agents/skills/` and each harness folder holds links. The catalog reads that tree
as a file listing, as it read the old one, and the parity test reads it and writes nothing;
`scripts/harness_projection.py` loses the half that wrote links and stays a repository script outside the scribe
package. So capture stays the only mutation path (AD-1), and the write boundary does not move (AD-2): its rule already
bounds what the package writes to `.claude/memory/`, its own package and graph-store paths and the confirmed
pointer-stub rewrite, which keeps it out of the skill tree wherever that tree is real. The ninth initiative: the
compile and the memlog test reach the guild's ticket through the store-path resolver of `pyforge-core`, as they reach
a station's, and add no port, adapter or store. The prefixed citations, the retired names of team memory and the two
retired reference files are text and test data; they touch no port, adapter, store or package boundary. Epic 45
rewrites scribe's converted history through `bmad-agent-po` and changes no module.
**Content changed:** this section and `updated:`. No AD added, removed or renumbered.

## Currency reconciliation — 2026-12-10 (scribe's two open questions are answered)

*Chain-currency cascade (prd → arch), planning only.* The PRD records operator rulings 2026-12-10 (bj), on who
approves the rewritten lines of `AGENTS.md`, and (bk), on which team-memory records are archived. No AD is
added, amended or removed, and no AD id moves: both answers are steps of Stories 44.5 and 44.9, not decisions
of scribe's code.

## Currency reconciliation — 2026-12-17 (the chain-currency sweep on the BMAD v7 tree)

*Chain-currency cascade (prd → arch), run for `chain-currency-sweep-check`.* The PRD's section of this date reads the
Spec's contract entries since 2026-12-10 and restates four live places, FR-16, FR-53, FR-58 and FR-59, to what Epic 44's
Stories built (the lead session's decisions of 2026-12-12 under the operator's standing word; not the operator's words).
Each id and path they touch, read against this architecture:

- **FR-58 (CAP-2, CAP-10, CAP-12, CAP-13, CAP-16, CAP-20; Stories 44.1, 44.2, 44.12).** The section of 2026-12-06 above
  decided that the planning surfaces are read through the store-path resolver and ticket-tree reader of `pyforge-core`,
  with no port, adapter or store added. The code is that: `compile.py:125` imports `planning_store` and `ticket_tree` from
  `pyforge.core`, and `recall.py:135-139` asks the resolver for a scope's folder. The numbered parts of one ticket-index
  pointer, and the one warning that names a file the compile cannot read (the compile exits 0), are nodes written through
  the same `GraphStore` port (AD-5), derived and rebuildable (AD-1), with no network call (AD-6); a scope still filters by
  citation prefix, so AD-8 reads as written. The meta-test that holds the package to naming no planning-store path
  (`tests/meta/test_no_store_path_literals.py`) is a test, not a decision.
- **FR-53 (CAP-35; Story 44.4).** The section of 2026-12-07 above says the test judges each container ticket "once Story
  44.4 lands": the Story's plan reads `status: done`. The test reads the tree and writes nothing, so capture stays the only
  mutation path (AD-1) and AD-2 does not move.
- **FR-16 (CAP-27; Stories 44.5 to 44.7) and the generator.** The section of 2026-11-30 above says the generator
  `scripts/harness_projection.py` "writes only links"; that was true of its day, and Story 44.7 retired the link half, so
  it now renders only the Cursor rule from the invariants card (`scripts/harness_projection.py:8-12`). It stays a
  repository script outside the package that imports nothing from `pyforge`, so AD-2's rule, which bounds what the
  package writes to `.claude/memory/`, its own package and graph-store paths and the confirmed pointer-stub rewrite, is not
  touched.
- **FR-59 (CAP-32; Story 44.3) and FR-57 (CAP-38; Story 44.8).** The catalog reads the lock, the module records and the
  one real skill tree as a file listing, and the retired-names test reads team memory and is a test, not a write path; neither
  adds a port, adapter, store or package boundary, and the catalog still derives and never decides.

Before this section, this architecture's live body names no `.claude/skills/` path (the four lines that name it are in dated
sections: 263 in 2026-08-26, and 472, 474 and 480 in 2026-11-30) and no status tag (its one `unbuilt`, line 482, is in that section too). No AD
names a path or a Story that these entries move.
**Content changed:** this section and `updated:`. No AD is added, amended or removed, and no AD id or `Binds:` line moves.

## Currency reconciliation — 2026-12-18 (the requirement lines in EARS form, rulings (dl) and (dm))

*Chain-currency cascade (prd -> arch), scribe Story 45.1.* The PRD's section of this date records that scribe's
requirement lines read as one EARS clause each and that each capability line's former text moved byte for byte to the
companion `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md`. Read against this architecture: the change rewrites lines of the initiative ticket and adds one
companion file. It adds no port, adapter, store or package boundary, changes no AD and moves no `Binds:` line.

**Content changed:** this section and `updated:`. No AD is added, amended or removed.

## Currency reconciliation — 2026-12-19 (five requirement lines reworded on the review)

*Chain-currency cascade (prd -> arch), scribe Story 45.1 review revision.* The PRD's section of this date records five
requirement lines reworded with their meaning kept. Read against this architecture: the change rewrites lines of the
initiative ticket and nothing else. It adds no port, adapter, store or package boundary, changes no AD and moves no `Binds:` line.

**Content changed:** this section and `updated:`. No AD is added, amended or removed.

## Currency reconciliation — 2026-12-22 (SCRIBE-CAP-44)

*Chain-currency cascade (prd -> arch), scribe Story 47.1.* The PRD's section of this date registers FR-60 for SCRIBE-CAP-44. Read against this architecture: the change adds documentation surfaces and no port, adapter, store or package boundary. No AD moves.

**Content changed:** this section and `updated:`. No AD is added, amended or removed.

## Currency reconciliation — 2026-12-23 (SCRIBE-CAP-45)

*Chain-currency cascade (prd -> arch), scribe Stories 48.1 and 48.2.* The PRD's section of this date registers FR-61 for SCRIBE-CAP-45. Read against this architecture: the change adds two documentation pages, their pointers and one offline test beside the conda-forge-expert skill, and no port, adapter, store or package boundary. No AD moves.

**Content changed:** this section and `updated:`. No AD is added, amended or removed.

## Currency reconciliation — 2026-12-24 (the memory path)

Team memory lives in `.agents/memory/` since scribe Story 46.5 (SCRIBE-CAP-43, 2026-12-20). The undated sections above named the old folder, `.claude/memory/`, until the closure check of Epic 46 found them. They now name the new one. The dated sections keep the
path of their day. No decision changed in meaning.

## Currency reconciliation — 2026-12-25 (SCRIBE-CAP-46, SCRIBE-CAP-47, SCRIBE-CAP-48, knowledge packs)

*Chain-currency cascade (prd -> arch).* The PRD's section of this date registers FR-63, FR-64, FR-65 for SCRIBE-CAP-46, SCRIBE-CAP-47, SCRIBE-CAP-48. The change adds skill folders, one registry file, one offline check, one how-to, a named surface of the compile and a generator of docs pages. The compile's named list of docs (scribe Story 14.1) gains the packs and no other page of `docs/`; no port, adapter, store or package boundary moves.

**Content changed:** this section, `updated:` and AD-10, which is added: the one layout, record and registry of a knowledge pack. No other AD is amended or removed.

## Currency reconciliation — 2026-12-25 (SCRIBE-REQ-33, SCRIBE-REQ-34, instruction files)

*Chain-currency cascade (prd -> arch).* The PRD's section of this date registers FR-66 and FR-67 for SCRIBE-CAP-27. The change adds one-line pointer files beside nested instruction files, one meta-test and a re-render of a generated block of `AGENTS.md`; no port, adapter, store or package boundary moves.

**Content changed:** this section and `updated:`. No AD is added, amended or removed by FR-66 or FR-67.

## Currency reconciliation — 2026-12-25 (SCRIBE-CAP-49, SCRIBE-CAP-50, making and proving a pack)

*Chain-currency cascade (prd -> arch).* The PRD's section of this date registers FR-68 to FR-71. AD-10 gains four rules for them: how packs grow, the scaffold command, the coverage rows and the proof run. The scaffold is one more command of scribe's CLI, which stays the sole public contract (AD-7); the proof run is a script that starts sessions on the operator's ask only and stays outside the compile.

**Content changed:** AD-10 amended; this section; `updated:`. No AD is added or removed.

## Currency reconciliation — 2026-12-25 (the second review of the knowledge-pack plan)

*Chain-currency cascade (prd -> arch).* The PRD's section of this title rewords FR-67, FR-68, FR-70 and FR-71. AD-10 is amended for them and for the review's other findings: the `Expect:` line of a question, the draft mark in a card, the scaffold and the proof as scripts, the form of `repo` and `tags`, the definition of a mark, the two tests outside the live set and the unit of the coverage list.

**Content changed:** AD-10 amended; this section; `updated:`. No AD is added or removed.

## Currency reconciliation — 2026-12-25 (the pyforge-knowledge-packs Spec unit joins)

*Chain-currency cascade (prd -> arch).* The PRD's section of this title records that a Spec unit `pyforge-knowledge-packs` joins the initiative with one Constraints line and no capability. No AD of this spine moves: AD-10 stays the contract of the estate's own packs, and the product's Dream names it as where the product's contract starts. The product's own spine would hold its decisions, cited here as `pyforge-knowledge-packs:AD-n`.

**Content changed:** this section and `updated:`. No AD is added, amended or removed.

## Currency reconciliation — 2026-12-29 (SCRIBE-CAP-51)

*Chain-currency cascade (prd -> arch).* The PRD's section of this date records SCRIBE-CAP-51. The change is living-page wording. No port, adapter, package boundary or AD moves.

**Content changed:** this section and `updated:`. No AD is added, amended or removed.

## Currency reconciliation — 2026-12-29 (parallel work)

*Chain-currency cascade (prd -> arch).* The PRD's parallel-work section of this date records SCRIBE-CAP-52, SCRIBE-CAP-53. The work changes existing modules of this station and the repository's own scripts and configuration. Any AD that a later phase would move is settled when that epic is refined. No port, adapter, package boundary or AD moves at this mint.

**Content changed:** this section and `updated:`. No AD is added, amended or removed.

## Currency reconciliation — 2026-12-29 (gate flags)

*Chain-currency cascade (prd -> arch).* The PRD's gate-flags section of this date records SCRIBE-CAP-52, SCRIBE-CAP-53. Gate flags live in the one flag tree. Any AD that a later phase would move is settled when that epic is refined. No port, adapter, package boundary or AD moves at this mint.

**Content changed:** this section and `updated:`. No AD is added, amended or removed.

## Currency reconciliation — 2026-12-30 (parallel-work amendments)

*Chain-currency cascade (prd -> arch).* The PRD's parallel-work amendments section of this date records the 2026-12-30 decisions. No port, adapter, package boundary or AD moves at this mint.

**Content changed:** this section and `updated:`. No AD is added, amended or removed.
