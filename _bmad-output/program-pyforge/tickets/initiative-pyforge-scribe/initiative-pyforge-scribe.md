---
type: initiative
title: "pyforge-scribe"
parent: program-pyforge
sources: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/prd-pyforge-scribe-2026-07-25/prd-pyforge-scribe-2026-07-25.md, ../../../../../../docs/dreams/pyforge-scribe.md, ../../briefs/brief-pyforge-scribe-2026-07-25/brief.md, ../../prds/prd-pyforge-scribe-2026-07-25/prd.md, ../../prds/prd-pyforge-scribe-2026-07-25/addendum.md, ../../epics.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, ../../architecture/architecture-pyforge-scribe-2026-07-25/ARCHITECTURE-SPINE.md, ../../prds/prd-pyforge-scribe-2026-07-25/prd.md, ../../epics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/glossary.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/contract.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md]
after: []
status: in-progress
risk: low
surface:
  pyforge-scribe: [src/shared/packages/pyforge-scribe/**, scripts/scribe_pg.py, scripts/scribe_nightly_trigger.py, scripts/scribe_install_nightly_trigger.py, scripts/scribe_graph_freshness_check.py, scripts/bmad_estate_check.py, scripts/claude_instruction_mode_check.py, AGENTS.md, CLAUDE.md, GEMINI.md, .gemini/settings.json, .github/copilot-instructions.md, src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py, src/shared/packages/pyforge-scribe/tests/meta/test_guild_env_membership.py, src/shared/packages/pyforge-scribe/src/pyforge/scribe/extras/graphify.py, src/shared/packages/pyforge-scribe/tests/unit/test_navigation_owner.py, .cursor/rules/scribe-recall.mdc, .cursorrules, .cursor/rules/specs.mdc, .cursor/rules/trunk-worktree-pr.mdc, src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py, src/shared/packages/pyforge-scribe/src/pyforge/scribe/recall.py, src/shared/packages/pyforge-scribe/src/pyforge/scribe/cli.py, src/shared/packages/django-pyforge/src/django_pyforge/assertion/client.py, src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/planning_graph.py, src/shared/packages/pyforge-marshal/tests/unit/test_planning_graph.py, src/shared/packages/pyforge-scribe/tests/meta/test_first_portal_slice.py, src/shared/packages/pyforge-scribe/src/pyforge/scribe/graph_store.py, .claude/settings.json, .vscode/settings.json, docs/reference/agent-instruction-notes.md, .agents/memory/README.md, archive/docs/intake/sentinel/**, docs/reference/agents-md-on-trigger.md, scripts/harness_projection.py, .agents/skills/**, .agents/rules/**, .cursor/rules/invariants-card.mdc, .claude/skills/pyforge-*/SKILL.md]
  pyforge-knowledge-packs: []
owner-dream:
  pyforge-scribe: docs/dreams/pyforge-scribe.md
  pyforge-knowledge-packs: docs/dreams/pyforge-knowledge-packs.md
covers-dreams:
  pyforge-scribe: [docs/dreams/pyforge-scribe.md, archive/docs/dreams/pyforge-scribe-team-memory.md, archive/docs/dreams/scribe-code-navigation-owner.md, archive/docs/dreams/scribe-graphify-nightly-currency.md, archive/docs/dreams/scribe-graphify-target-list.md, archive/docs/dreams/scribe-in-flight-story-specs.md, archive/docs/dreams/scribe-knowledge-layers.md, archive/docs/dreams/scribe-marshal-fact-visibility.md, archive/docs/dreams/scribe-mines-raw-session-transcripts.md, archive/docs/dreams/scribe-named-docs.md, archive/docs/dreams/scribe-planning-pointers.md, archive/docs/dreams/scribe-portal-recall-defaults.md, archive/docs/dreams/scribe-recall-mode-wiring.md, archive/docs/dreams/scribe-recall-modes.md, archive/docs/dreams/scribe-recall-stale-between-nightlies.md, archive/docs/dreams/sentinel.md, archive/docs/dreams/team-memory.md]
fold-exemption:
  pyforge-knowledge-packs: different-lifecycle
---

# pyforge-scribe

## Description

pyforge-scribe, converted from its v6 planning folder.

## Outcome

(the PRD states no summary)

## Requirements

- SCRIBE-REQ-1 (FR-1): Scribe shall give `.agents/memory/` entries the same frontmatter schema as user-local auto-memory ← SCRIBE-CAP-1
- SCRIBE-REQ-2 (FR-2): `.agents/memory/MEMORY.md` shall stay under 200 lines, enforced by convention ← SCRIBE-CAP-1
- SCRIBE-REQ-3 (FR-3): `scribe capture --promote` shall stop after the proposed diff and wait for explicit confirmation before writing ← SCRIBE-CAP-1
- SCRIBE-REQ-4 (FR-4): Scribe shall rewrite each promoted entry in the team voice, never as a verbatim copy ← SCRIBE-CAP-1
- SCRIBE-REQ-5 (FR-5): WHEN a promotion is confirmed, Scribe shall replace the source user-local entry with a pointer stub, not delete it ← SCRIBE-CAP-1
- SCRIBE-REQ-6 (FR-6): Scribe shall skip an entry marked `promoted: true`, so a repeated promotion is a no-op ← SCRIBE-CAP-1
- SCRIBE-REQ-7 (FR-7): Scribe's capture and promotion path shall write only inside `.agents/memory/` and Scribe's own package and skill surface ← SCRIBE-CAP-1
- SCRIBE-REQ-8 (FR-8): Scribe shall file `.agents/memory/` entries under `feedback/`, `project/` or `reference/`, matching user-local memory's taxonomy ← SCRIBE-CAP-1
- SCRIBE-REQ-9 (FR-9): `scribe graph compile --nightly` shall read named tool surfaces the team already uses ← SCRIBE-CAP-2
- SCRIBE-REQ-10 (FR-10): WHEN a record supersedes an older one, the compile step shall invalidate the old fact and never delete its node ← SCRIBE-CAP-2
- SCRIBE-REQ-11 (FR-11): The compile step shall run unattended and produce the same graph state from the same source inputs ← SCRIBE-CAP-2
- SCRIBE-REQ-12 (FR-12): `scribe recall` shall return an answer grounded in the compiled graph, with a citation to each record it rests on ← SCRIBE-CAP-3
- SCRIBE-REQ-13 (FR-13): `scribe recall` shall work identically for any operator and any agent worktree, reading the one shared compiled graph ← SCRIBE-CAP-3
- SCRIBE-REQ-14 (FR-14): Scribe shall offer its CLI as the public contract, in five independently invocable command groups ← SCRIBE-CAP-4
- SCRIBE-REQ-15 (FR-15): Scribe shall be a registered member of the repository's pixi workspace ← SCRIBE-CAP-4
- SCRIBE-REQ-16 (FR-16): `AGENTS.md` shall carry the session contract to every harness as the one file that writes it ← SCRIBE-CAP-27
- SCRIBE-REQ-17 (FR-17): `scribe capture` and `scribe recall` shall run from the session default environment ← SCRIBE-CAP-28
- SCRIBE-REQ-18 (FR-51): Scribe shall let an operator refresh the derived index artifacts without recomputing an unchanged one ← SCRIBE-CAP-33
- SCRIBE-REQ-19 (FR-52): Scribe shall let an operator list every line a package fold would touch (retired 2026-11-10 with the fold, the verb staying) ← SCRIBE-CAP-34
- SCRIBE-REQ-20 (FR-53): Scribe's suite shall fail when an initiative ticket is behind its memlog ← SCRIBE-CAP-35
- SCRIBE-REQ-21 (FR-54): Scribe shall record the station's public contract in one companion that cannot fall behind the code ← SCRIBE-CAP-4
- SCRIBE-REQ-22 (FR-55): Scribe shall give a session a short index of hubs and keep landing receipts out of team memory ← SCRIBE-CAP-36
- SCRIBE-REQ-23 (FR-56): The repository shall hold the Sentinel evidence, not a service that closes ← SCRIBE-CAP-37
- SCRIBE-REQ-24 (FR-57): Team memory shall hold no live rule that teaches a retired planning artifact ← SCRIBE-CAP-38
- SCRIBE-REQ-25 (FR-58): A planning recall shall answer from the ticket tree ← SCRIBE-CAP-2, SCRIBE-CAP-10, SCRIBE-CAP-12, SCRIBE-CAP-13, SCRIBE-CAP-16, SCRIBE-CAP-20
- SCRIBE-REQ-26 (FR-59): Scribe shall derive the estate catalog from what the v7 install records ← SCRIBE-CAP-32
- SCRIBE-REQ-27 (FR-60): Scribe shall give every harness BMAD v7.3.0 knowledge: card, field-guide index, boot how-to, and live surfaces ← SCRIBE-CAP-44
- SCRIBE-REQ-28 (FR-61): Scribe shall give every harness current conda-forge upstream knowledge: snapshot, operating card, pointers, and a currency check ← SCRIBE-CAP-45
- SCRIBE-REQ-29 (FR-62): `AGENTS.md` shall name a Story's result file beside its plan as the holder of its status, and name `loop` as parked ← SCRIBE-CAP-27
- SCRIBE-REQ-30 (FR-63): Scribe shall keep each upstream knowledge base as a knowledge pack every harness loads: a card, dated snapshots and its own questions ← SCRIBE-CAP-46
- SCRIBE-REQ-31 (FR-64): Scribe shall hold every knowledge pack to the tree with one registry, one offline check and one runbook ← SCRIBE-CAP-47
- SCRIBE-REQ-32 (FR-65): Scribe shall answer recall from the knowledge packs and publish them to the docs site: catalog, cards and snapshots ← SCRIBE-CAP-48
- SCRIBE-REQ-33 (FR-66): WHERE a nested `AGENTS.md` exists outside fixture and archive folders, a `CLAUDE.md` beside it shall import it ← SCRIBE-CAP-27
- SCRIBE-REQ-34 (FR-67): `AGENTS.md` shall name every station skill by its path under `.agents/skills/` ← SCRIBE-CAP-27
- SCRIBE-REQ-35 (FR-68): WHEN a person names a new pack, Scribe shall lay it from one command: card, snapshot record, questions file and registry row ← SCRIBE-CAP-49
- SCRIBE-REQ-36 (FR-69): The catalog shall list each library and tool of the estate with the pack that covers it, or none ← SCRIBE-CAP-48
- SCRIBE-REQ-37 (FR-70): WHEN the operator asks, Scribe shall ask a pack's questions with and without the pack and record the difference ← SCRIBE-CAP-50
- SCRIBE-REQ-38 (FR-71): The pack standard shall cap the skill names knowledge takes and say when a tool joins a family pack ← SCRIBE-CAP-46
- SCRIBE-CAP-1: Scribe shall let a developer or agent capture a decision into team memory with `scribe capture` and, after review, promote a user-local entry with `--promote`.
- SCRIBE-CAP-2: `scribe graph compile --nightly` shall read the named tool surfaces the team already uses and rebuild the knowledge graph unattended, invalidating a superseded record, never deleting it.
- SCRIBE-CAP-3: `scribe recall` shall give a developer or agent an answer grounded in the compiled graph, identically for every caller of the same store.
- SCRIBE-CAP-4: Scribe shall ship as an installable pixi-workspace-member package with the command groups `capture`, `recall`, `graph`, `index` and `catalog`, its public contract in `contract.md`.
- SCRIBE-CAP-5: Session instructions and the graphify extra shall state that Marshal codegraph owns symbol navigation and Scribe `--mode code` is an AST and report surface, not navigation.
- SCRIBE-CAP-6: Scribe shall let an operator ingest `src/shared/packages/` with `scribe index build` and write a GRAPH_REPORT-style summary of the ingest with `scribe index report`.
- SCRIBE-CAP-7: The estate-owned nightly trigger shall compile with the graphify extra enabled, so the rebuilt store still holds the code surface.
- SCRIBE-CAP-8: The nightly compile shall include each Herald deck fact ledger, so agents can recall the numbers the posters show without ingesting the derived presentation tree.
- SCRIBE-CAP-9: WHEN `ingest_repo()` runs with no `target`, it shall ingest each existing directory among `src/shared/packages`, `src/platform` and `scripts`.
- SCRIBE-CAP-10: The compile shall write each in-flight story, one whose plan's `status` is `ready-for-dev`, `in-progress`, `in-review` or `built`, as one `kind=doc` node.
- SCRIBE-CAP-11: After a full rebuild, the compile shall mark a node stale only when its source file's latest git commit is authored after the compile started.
- SCRIBE-CAP-12: The compile walks shall exclude archive trees, `archive-v6/` trees, `implementation-artifacts/` and `tests/`, and read only the ticket tree's epic retrospectives as retros.
- SCRIBE-CAP-13: The compile shall add each active Dream, each initiative ticket whose `status` is not `done` or `dropped`, and each Herald `presentations/*/facts.yaml` as one `kind=doc` node.
- SCRIBE-CAP-14: `scribe recall` and `answer()` shall exclude `kind=code` by default, leaving `--kind` to select kinds explicitly and Marshal `--scope` unchanged.
- SCRIBE-CAP-15: The session instructions shall tell agents to use `scribe recall` for decisions and not to treat graphify AST or `codegraph` as the same product.
- SCRIBE-CAP-16: WHEN a recall is scoped to project slug `S`, Scribe shall retrieve `presentations/S/facts.yaml` as well as that project's initiative folder.
- SCRIBE-CAP-17: `scribe capture --transcripts` shall surface each assistant-authored decision or fact sentence in this repository's session transcripts that team memory lacks, as a candidate for the `--promote` gate.
- SCRIBE-CAP-18: `scribe graph compile` shall register the same transcript candidates as a compile surface, one `kind=transcript` node per candidate, cited at its transcript file and line.
- SCRIBE-CAP-19: The compile shall write each `docs/how-to/*.md` except `README.md`, and the section titles of `docs/reference/library-llms-full.md`, as `kind=doc` nodes.
- SCRIBE-CAP-20: The compile shall write the ticket index, each epic ticket and each companion run folder's main file as one `kind=doc` pointer node each.
- SCRIBE-CAP-21: Every wired recall door shall use the CLI default bag and pass no `--kind`.
- SCRIBE-CAP-22: Marshal's planning-graph retrieve shall name a recall mode, `planning` by default or `memory` for dev-pass feedback, and refuse any other value before a subprocess runs.
- SCRIBE-CAP-23: WHEN its payload names a recall mode, the portal recall job shall pass that mode and never invent `--kind`.
- SCRIBE-CAP-24: Session agents shall use `--mode planning` for decisions.
- SCRIBE-CAP-25: `scribe recall` shall accept `--mode planning|memory|code`, each selecting its own bag, exclusive with `--kind`.
- SCRIBE-CAP-26: Every shipped compiled store shall keep and return its compile time, so recall withholds a node whose source has a later commit.
- SCRIBE-CAP-27: `AGENTS.md` shall be the only place the estate's cross-tool contract is written, each harness loading it natively or through a one-line pointer.
- SCRIBE-CAP-28: The scribe core package shall be a member of the `pyforge-guild` feature, so every harness can run `scribe capture` and `scribe recall` without a second environment.
- SCRIBE-CAP-29: `AGENTS.md` shall reach Claude Code on every runtime, through the `CLAUDE.md` `@AGENTS.md` import and, from 2.1.277, the built-in `agents-md` mod.
- SCRIBE-CAP-30: `test_instruction_surface_parity.py` shall red a line in the `bmad:context` block of `AGENTS.md` that carries `TODO:`, `FIXME:`, "not yet landed" or "not landed", matched case-insensitively.
- SCRIBE-CAP-31: `scribe-pg-up` shall start the PostgreSQL and pgvector cluster from any checkout or worktree, however long its path, on a short per-user socket directory.
- SCRIBE-CAP-32: `scribe catalog bmad-estate` shall generate `docs/reference/bmad-estate-llms-full.md` from live in-tree sources, never hand-written.
- SCRIBE-CAP-33: With `SCRIBE_COCOINDEX_EXTRA` on, `scribe index refresh` shall skip a derived artifact whose declared sources are unchanged since the last refresh.
- SCRIBE-CAP-34: `scribe index move-list` (retired 2026-11-10) shall scan every `*.py` under the compile exclusion walk for four signals and write a sorted, gitignored artifact.
- SCRIBE-CAP-35: Scribe's suite shall fail, naming the ticket and the entry, when an initiative ticket's memlog holds a decision its requirement lines have not followed.
- SCRIBE-CAP-36: Team memory shall hold a two-tier index, one `MEMORY.md` line per hub and one hub line per record, never a landing receipt.
- SCRIBE-CAP-37: The repository shall hold the text of the ancestor Sentinel effort under `archive/docs/intake/sentinel/`, so the archived Sentinel Dream needs no closing service.
- SCRIBE-CAP-38: Scribe shall re-point to the ticket tree, or archive, each live team-memory rule that names a retired planning artifact, keeping dated rulings as written.
- SCRIBE-CAP-39: Scribe shall promote each live reusable rule held only in private memory into its topic hub, naming the rule's enforcement tier.
- SCRIBE-CAP-40: Scribe's promotion shall file each private rule in its topic hub from any worktree and report each unpromoted rule's age.
- SCRIBE-CAP-41: A scribe check shall fail a team-memory record that cites a missing path or a retired name, or names no enforcement tier.
- SCRIBE-CAP-42: Scribe shall render the team-memory index into each harness's always-on instruction surface, a parity test holding every copy to its source.
- SCRIBE-CAP-43: Team memory shall live under a neutral path that no single harness owns, with every import, test and harness copy pointing there.
- SCRIBE-CAP-44: Scribe shall give every harness BMAD v7.3.0 knowledge: card, field-guide index, boot how-to, and live surfaces.
- SCRIBE-CAP-45: Scribe shall give every harness current conda-forge upstream knowledge: snapshot, operating card, pointers, and a currency check.
- SCRIBE-CAP-46: Scribe shall keep each upstream knowledge base as a knowledge pack every harness loads: a card, dated snapshots and its own questions.
- SCRIBE-CAP-47: Scribe shall hold every knowledge pack to the tree with one registry, one offline check and one runbook.
- SCRIBE-CAP-48: Scribe shall answer recall from the knowledge packs and publish them to the docs site: catalog, cards and snapshots.
- SCRIBE-CAP-49: WHEN a person names a new pack, Scribe shall lay it from one command: card, snapshot record, questions file and registry row.
- SCRIBE-CAP-50: WHEN the operator asks, Scribe shall ask a pack's questions with and without the pack and record the difference.
- SCRIBE-CAP-51: Scribe shall keep living how-to and reference pages current with BMAD 7.3 result files.
- SCRIBE-CAP-52: Scribe shall make the instructions and team memory state that CI holds the merge gate and that each gate sits behind one on-or-off switch.
- SCRIBE-CAP-53: Scribe shall let parallel worktrees use its database, memory records and recall without conflict.
- KNWPCK-CAP-1: WHEN a repository runs the product's first command, the product shall write a config and, for a named tool, a draft pack. (E01)
- KNWPCK-CAP-2: The product shall hold every pack to one standard and name each rule that a pack breaks. (E02)
- KNWPCK-CAP-3: WHEN a person names a tool, the product shall lay a draft pack that the standard accepts. (E03)
- KNWPCK-CAP-4: The product shall read where a repository holds each version, from lock files, manifests and keyed files. (E04)
- KNWPCK-CAP-5: IF a repository has moved past a pack's recorded version, THEN the product shall fail its check and name the next step. (E05)
- KNWPCK-CAP-6: The product shall give a procedure that brings a pack up to date and a command that shows what moved. (E06)
- KNWPCK-CAP-7: The product shall ship a skill that teaches an agent to lay, check and refresh packs. (E07)
- KNWPCK-CAP-8: WHEN a person asks for pages, the product shall write a catalog, a page for each card and a page for each snapshot. (E08)
- KNWPCK-CAP-9: The product shall list each tool that a repository uses beside the pack that covers it, or none. (E09)
- KNWPCK-CAP-10: WHEN a person asks, the product shall measure a pack's own questions with the pack and without it. (E10)
- KNWPCK-CAP-11: WHEN a person asks, the product shall name each upstream release that no pack has read. (E11)
- KNWPCK-CAP-12: The product shall state for each harness the evidence that a pack was seen or measured there. (E12)
- KNWPCK-CAP-13: WHEN a person takes a pack from another repository, the product shall hold it to this repository's versions. (E13)

## Constraints

- **AD-1 (append-only is the single source of truth):** capture is the only mutation path for decisions/ADRs/runbooks — append-only, never edited in place, only superseded. `scribe graph compile` never accepts direct graph edits; the compiled graph is 100% derived and re-computable from source records at any time.
- **AD-2 (promotion write-boundary):** the only write Scribe performs outside `.agents/memory/**` and its own package/graph-store paths is the pointer-stub rewrite of a confirmed-promoted user-local entry, gated by explicit human confirmation and an idempotent `promoted: true` check. Scribe MUST NOT write to `.claude/skills/` (other than its own), `.claude/scripts/`, `.claude/agents/`, `.mcp.json`, `recipes/`, `_bmad/`, `_bmad-output/` outside its own project directory, or root `CLAUDE.md` (that wiring, and any BMAD↔CFE-section de-duplication, stays a human-driven edit, never automated).
- **AD-3 (schema parity):** `.agents/memory/<type>/*.md` frontmatter is `name`, `description` and a nested `metadata.type`, the shape of Claude Code's user-local auto-memory (`CaptureRecord.to_frontmatter`); `metadata.type` is exactly one of `{feedback, project, reference}`; no other key is required, and `supersedes` is optional, written only when set (AD-9).
- **AD-4 (supersession, never deletion):** a capture naming a prior record as superseded marks that record's validity as ended in the compiled graph; it is never deleted or overwritten. Binds at the projection-builder level, independent of the concrete `GraphStore` adapter.
- **AD-5 (storage engine is a swappable adapter):** the graph store sits behind a `GraphStore` port (write: upsert-node/invalidate-edge-shaped operations; read: query-by-citation-path). No module outside the concrete adapter may import a specific storage engine's client library directly. *Honoured literally (2026-09-09):* three concrete drivers ship behind the Protocol — flat-file (default), Postgres (owner `steward`) and plane (owner `atlas`) — selected at runtime by `open_graph_store(owner=…)`. Exactly one plugin is selected per run, deliberately (`graph_store_plugins.py:60-70`, reason at `:36-39`): dual-write would break AD-1's 100 %-derived property and give supersession two truths.
- **AD-6 (air-gap by construction):** the default configuration performs zero outbound network calls for `capture`, `graph compile`, or `recall`. Any optional network-touching capability (e.g. a future hosted-LLM backend) is opt-in, off by default, gated behind an explicit flag; `recall`'s v1 default path must not require network reachability.
- **AD-7 (CLI is the sole public contract):** `pyforge.scribe`'s public `__init__.py` exports only what the CLI needs; other components integrate via the CLI or a documented, versioned API, never via direct internal imports.
- **AD-8 (recall never fabricates a citation):** every `recall` response either includes a resolvable citation or returns an explicit "no grounded answer found" — no code path returns synthesized prose without one.
- **AD-9 (wave boundary):** `.agents/memory/` frontmatter (`name`, `description`, nested `metadata.type`; AD-3) is a stable input contract for Wave 2's compile step; Wave 2 reads that format as-is — any additional metadata it needs is additive (the optional `supersedes` line, Story 2.3), never a breaking rewrite of Wave 1's schema.
- **Manual-only invocation:** no `Stop`/`SessionEnd`/`PreCompact` hook triggers capture in either wave — every invocation is deliberate.
- **Versioning:** semver; CLI subcommand additions are MINOR, breaking flag/output-format changes are MAJOR.
- **Managed block and per-tool files (SCRIBE-CAP-27):** `AGENTS.md`'s `bmad:context` block stays `bmad-project-context`'s — never hand-edited, refreshed by the skill; SCRIBE-CAP-27 edits only the prose outside the markers. No instruction content that belongs in `AGENTS.md` is authored into a per-tool file — the meta-test's duplication guard is the gate, not a review. One carve-out (Fable review of 2026-11-30, C15; ruling D42): the invariants card, `.agents/rules/invariants-card.md` and the `.cursor/rules/invariants-card.mdc` generated from it, restates in at most 2,048 bytes rules `AGENTS.md` states and adds none; the parity module maps each card clause (the text between `; ` separators of a card item) to the `AGENTS.md` section that states it and reds a clause with no anchor (re-review of 2026-11-30, M2; ruling D47).
- **Guild-env composition is steward's (SCRIBE-CAP-28):** Story 63.1 / `spec-pyforge-steward` STEWRD-CAP-5 owns `pyforge-guild`; SCRIBE-CAP-28 adds one path dependency and no extra. A future scribe dependency that is heavy or network-touching goes to `-e pyforge-scribe`, never to the Guild default.
- **The catalog derives, never decides (SCRIBE-CAP-32):** a wiring verdict, a provisioning path or a hazard appears only as read from `adoption-register.md`; a version that disagrees between the register (`_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/adoption-register.md`), the `pixi.toml` `bmad-*` pins and the member's `recipes/<member>/recipe.yaml` (`find_disagreements` in `src/shared/packages/pyforge-scribe/src/pyforge/scribe/catalog.py`) is rendered as a disagreement with its sources and relayed to steward as a deferred-work row, never resolved by the generator. The 2026-09-12 cases that motivated the rule (TEA 1.24.0 / 1.25.0 / 1.26.0, eval-quality's retired commit pin, `bmad-suite` 2026.9.5 vs 2026.9.11) stay its dated motivation. The 2026-09-29 text named "a Spec header" as a source; no code reads one (amended 2026-11-01, EGM fleet audit).
- **No station internals for a constant (SCRIBE-CAP-32):** the marshal harness range and steward's roster are read as text (regex over `HARNESS_VERSION_RANGE_TEXT`, YAML over `suite-members.yaml`); the generator is a scribe CLI verb, the detector a thin `scripts/*_check.py` wrapper with `DETECTOR = {"scope": "repo"}` so `detectors-ci` discovers it — `scripts/bmad_estate_check.py` joins this Spec's surface, the same shape as `scripts/scribe_graph_freshness_check.py` (INV-4).
- **`AGENTS.md` under SCRIBE-CAP-27's rules (SCRIBE-CAP-32):** the `bmad:context` block is refreshed only through `bmad-project-context`; the Read-on-trigger row is prose outside the markers; every edit reconciles this Spec's surface (memlog entry, `git add`, scoped `--write-baseline --spec pyforge-scribe/spec-pyforge-scribe`).
- `pyforge-knowledge-packs` (Dream `docs/dreams/pyforge-knowledge-packs.md`) is a product built in this repository: independent and reusable, installed and used by another repository. No repository is made for it, and `python-foundry` eventually becomes the monorepo of the target state (operator rulings 9 and 10 of that Dream). It follows the estate's pattern for products, which steward's ticket holds in its Constraints, and its own decisions are cited here as `pyforge-knowledge-packs:AD-n`.
- The PRD's invariants, INV-1 to INV-18, bind every epic of the `pyforge-knowledge-packs` unit as the PRD writes them; its spine's decisions are cited `pyforge-knowledge-packs:AD-n`. The station's Boundaries speak of Scribe; this unit's non-goals are the PRD's *Never*.
- **Epic 72 policy surface (2026-12-29):** Epic 72's marshal-policy surface names only globs that match a tracked file. Story 72.1's flag-state test path stays on the Story surface. The glob `src/shared/packages/pyforge-scribe/tests/**` covers that test until the file is tracked.
- WHEN `scribe capture` writes a record, it shall write only that new record.

## Boundaries

- Non-goal: **~~No ambient/automatic capture — Scribe never passively mines chat logs, Slack, or session transcripts for decisions~~ — AMENDED 2026-09-09.** The clause as written became a standing veto on this station's own satellite Dream: Stories 3.1/3.2 are `done` and `scribe capture --transcripts` does mine session transcripts for promotion candidates (`spec-scribe-mines-raw-session-transcripts` CAP-1). The distinction it was reaching for survives intact and is restated, not deleted: **passive is forbidden; retrospective is not.** The scan is deliberate (an operator runs it), read-only against its inputs (`transcripts.py:14-18`), and never auto-promotes — every candidate goes through `promote.py`'s proposal-then-confirm gate. Chat logs and Slack remain out of scope entirely. Capture is always a deliberate, authored action, permanently.
- Non-goal: No `Stop`/`SessionEnd`/`PreCompact` hook automation in Wave 1 or Wave 2.
- Non-goal: No cross-repo synchronization — each repo's Scribe instance is self-contained.
- Non-goal: No plugin/marketplace packaging until a second consumer repo exists.
- Non-goal: No claimed recall-accuracy benchmark parity (LoCoMo/LongMemEval-style) with Mem0/Zep/Graphiti — differentiation is git-native/air-gap/capture-as-you-decide, not retrieval performance.
- Non-goal: No general-purpose enterprise knowledge-search product — not Glean's cross-SaaS-connector breadth; repo-scoped by design.
- Non-goal: No TTL/decay/staleness auto-scoring on entries — humans prune; Scribe may surface a staleness signal at compile time but never auto-deletes.
- Non-goal: No premature commitment to a specific graph storage engine — the choice is deferred behind the `GraphStore` port (AD-5); this Spec fixes the port, not the engine. Three drivers now sit behind it and the port still fixes nothing beyond itself.
- Non-goal: **No ADR numbering (decided 2026-09-09, a Non-goal, not a deferral).** `scribe capture --type` stays closed at `{feedback, project, reference}`: AD-3 requires byte-identical shape parity with Claude Code's user-local auto-memory schema — SCRIBE-CAP-1's own success criterion — and a fourth `decision` type breaks it. This repo's decision-of-record format is not ADR at all; it is the memlog + Realization-log pair Charter Lexicon §2 makes constitutional, and importing a second numbering scheme is the synonym-smuggled-into-prose Charter SCRIBE-CAP-4 forbids. `docs/adr/` does not exist here, so there is nothing to interop with. Reading a *target* repo's pre-existing `docs/adr/` files is a separate, later question, filed as deferred work (`DW-SCRIBE-2026-09-09-ADR-INTEROP`), never as an open contract question.
- Non-goal: **Not SCRIBE-CAP-14** (`spec-pyforge-unifying-strategy:UNIFY-CAP-14`, *Scribe's graph outlives one file*). That capability is steward's (Story 49.7), not this Spec's, and no parallel scribe-side CAP is minted for it — Charter §5 decides it: the owner of the outcome writes the story, the owner of the mechanism owns the verb it calls. The mechanism is scribe's: the `GraphStore` port has three drivers, the flat file (default), PostgreSQL with pgvector (`graph_store_pg.py`, owner `steward`) and the DuckDB plane (`graph_store_plane.py`, owner `atlas`), one chosen per run by `open_graph_store` (AD-5), and `embeddings.py` carries the opt-in semantic mode. The durable driver's schema is not scribe's to mint: it is the four governed changesets `src/platform/db/changelog/changes/pyforge-scribe-1..4*.sql` (the `vector` extension, `scribe_schema.graph_nodes`, the `platform_app` grants, the `stale` column), which the driver asserts and never creates, carried by `spec-pyforge-unifying-strategy:UNIFY-CAP-14`. The same graph operations pass against the flat-file and PostgreSQL drivers: the `graph_store_factory` fixture in `tests/unit/conftest.py` runs each over `flatfile` and `postgres`, the postgres half marked `postgres` and failing, never skipping, with no server, and CI's `scribe-test` job (`.github/workflows/pyforge-station-tests.yml`) provides a `pgvector/pgvector:pg17` service on 5433. Story 49.7 settled the graded mode as lexical (`answer()`'s default `mode="lexical"`, and the CLI without `--semantic`); the opt-in semantic mode stays a 32-dimension (`EMBEDDING_DIM`) bag-of-concepts over the 7-entry `_CONCEPTS` synonym map, not embedding-model recall. The 2026-09-09 correction stands: the "promised dual-write" was a mis-description of one-plugin-per-run selection, not a shortfall (AD-5).

## References

- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/prd-pyforge-scribe-2026-07-25/
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/
- companion — ../../architecture/architecture-pyforge-scribe-2026-07-25/ARCHITECTURE-SPINE.md
- companion — ../../prds/prd-pyforge-scribe-2026-07-25/prd.md
- companion — ../../epics.md
- companion — glossary.md
- companion — contract.md
- companion — capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, each capability's former line text, intent and Success
- dream — docs/dreams/pyforge-knowledge-packs.md, the Dream of the unit `pyforge-knowledge-packs`: its operator rulings, its constraints and its open questions

## Notes

- Converted from `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/` by `scripts/bmad_v7_convert.py` (steward Story 164.3); the v6 tracking sources are in `archive-v6/`.
- Assumption: Wave 1 and Wave 2 are sequential, not parallel tracks — Wave 2's compile step depends on Wave 1's `.agents/memory/` layer existing as one of its inputs.
- Assumption: `scribe recall`'s output format (plain text vs. structured JSON vs. both) is left unspecified at the product level — an architecture/API-contract decision, not a product one.
- Assumption: The two existing BMAD↔CFE feedback rules are Wave 1's seed-promotion proof; no new seed content was invented.
- Assumption: If Anthropic ships native team-shared memory (`anthropics/claude-code#38536`) during Scribe's build, `.agents/memory/`'s file layer may be absorbed into that native surface, leaving Scribe's differentiated value in graph-compile + recall — a watch-item, not currently a blocker or a scope change.
- Assumption: The estate catalog mirrors `docs/reference/library-llms-full.md`'s shape (generation date, regeneration command and detector name in the header, then sections), so the docs map, the reference README and the llms-full convention need no new category; it is repo-scope reference, not a governance kernel (SCRIBE-CAP-32).
- Assumption: The oracle's prerequisites: scribe's suite, run as a rebuild's check, needs PostgreSQL 17 with pgvector 0.8.1 on 127.0.0.1:5433 or at `SCRIBE_GRAPH_DSN` (pgvector has no win-64 build, so the server lives in `-e pyforge-scribe-pg`), which the postgres-marked tests provision from the four changesets `src/platform/db/changelog/changes/pyforge-scribe-1..4*.sql` (the grants changeset skipped where `platform_app` does not exist); psycopg capped below 3.2.11 with libpq 17; a `git` binary; and a trigger backend (python-crontab, apscheduler or a systemd user unit). graphifyy and cocoindex are optional; duckdb and `pyforge.atlas` are needed only for the plane driver's round trip.
- Open question (`pyforge-knowledge-packs`): Is the name `pyforge-knowledge-packs` clear to use, and who owns the PyPI project and its publisher? The operator; blocks release Keep's publication (Story 70.3).
- Open question (`pyforge-knowledge-packs`): How does the estate's local gate learn of the product's test lanes, which a workflow of the product's own starts? Steward; blocks no Story, and until then the local gate runs none of them.
- Open question (`pyforge-knowledge-packs`): Is a third rule for a pin needed? The architect, after three months of the estate's use; blocks release Show.
- Open question (`pyforge-knowledge-packs`): Is there a measure for the upstream watch? The product manager, with the operator; blocks release Prove.
- Open question (`pyforge-knowledge-packs`): Where does the public source stand after the cutover? The operator; blocks no release, and is due before the cutover.
- Decision: 2026-12-26 — canonical alignment: the ticket's lines take the ruled names; the memlog holds the decision.
- Decision: 2026-12-29 — SCRIBE-CAP-51 is minted with Epic 71, on the operator's word `mint`. The Duet leftover rides this Story. The knowledge-pack move stays out.
- Decision: 2026-12-29 — SCRIBE-CAP-52, SCRIBE-CAP-53 minted with Epic 72, 73 for the parallel-work effort; the operator selected the recommended option on cards 1 to 22 and A plus C on card 23. The memlog holds the decisions.
- Decision: 2026-12-29 — Epic 72's marshal-policy surface drops the untracked flag-state test path; the tests glob covers it. The memlog holds the correction.
- Decision: 2026-12-31 — Wave 4 step 2c is scribe Story 73.1. A capture writes only the new record. The Constraints line follows. The memlog holds the decision.
