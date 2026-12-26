---
sources:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md
  - _bmad/method/scripts/tickets.py
  - docs/foundry/capability-id-map.yaml
  - AGENTS.md
verified: 2026-12-26
---

# The Tier Model and Data Flow

The PyForge Estate operates under the **BMAD (Build More Architect Dreams)** method, which enforces a strict hierarchy for planning and execution data. This model ensures that autonomous agents do not overwrite human intentions and that architectural drift is caught structurally.

This document explains the rationale behind the tiers of the PyForge data flow: Tier 0, Tier 2 and Tier 3.

## Tier 0: Dreams (`docs/dreams/`)
**Role:** Human aspiration and raw intake.
**Nature:** Tracked, permanent, forward-looking.

Dreams are markdown files authored by humans. They represent feature requests, bug reports, and architectural aspirations, and they are the seed for the entire pipeline. Agents *append* to a Dream (a Realization-log entry, a sibling acknowledgement) rather than rewriting it, and the Dream-append-first rule enforced by `chain-sprawl-check` prefers appending to a station's living Dream over minting a new Dream file. `docs/dreams/` holds live Dreams only: one for each station, the Guild's, and the few with a `fold-exemption:`.

## Tier 2: The planning store (`_bmad-output/program-pyforge/`)
**Role:** Active, agent-derived specifications, plans and decisions.
**Nature:** Tracked, governed, machine-checked.

Once a Dream exists, the station's Specification (Spec) is carried by its initiative ticket and placed into Tier 2. The store holds one initiative for each station, `tickets/initiative-pyforge-<station>/`, and the guild's, which carries the four governance Specs. An initiative holds:
- **The Spec:** the initiative ticket `initiative-pyforge-<station>.md`, the technical contract for the station. Each capability is one requirement line, `- <PREFIX>-CAP-<n>: ...` (for example `MARSHL-CAP-12`), and the ticket's append-only `.memlog.md` beside it records every decision. A requirement or invariant line changes only through `bmad-agent-po`, which writes the decision to the memlog first. `docs/foundry/capability-id-map.yaml` gives each capability its one row: its id, its Spec and its dated marker.
- **Epics and Stories:** a ticket tree under the initiative's `tickets/` folder, where `tickets.toml` lists the epics and each epic is a folder of Stories.
- **Plans and result files:** a Story's status sits in one file in its epic's `tickets/` folder: its plan, `story-<slug>-plan.md`, where it has one, else its result file, `story-<slug>-result.md`. That file is the source of record, and its frontmatter `status` is the Story's only status: `draft`, `ready-for-dev`, `in-progress`, `in-review`, `built` and `done`, with `blocked` and `dropped` beside them. A build ends at `built` and Marshal marks `done`, and a mark goes through `_bmad/method/scripts/tickets.py` and is never written by hand. A harness run's Tier-3 draft is scratch; it is carried into the plan once the story merges only when no tracked plan exists.
- **Companions and ledgers:** the station's contract, its PRD, architecture and research, its `deferred-work-ledger.md` and its `marshal-policy.toml`.

**The Golden Rule:** Tier 2 artifacts are tracked by Git. An agent modifying code *must* have an accompanying Tier 2 tracking artifact (a Story) that justifies the code change, and each station keeps one Dream, one Spec, one PRD, one spine, and one epic chain — "one chain per station."

## Tier 3: Implementation Scratch (`_bmad-output/projects/*/implementation-artifacts/`)
**Role:** Runtime execution and scratch space for active agents.
**Nature:** Ephemeral, `.gitignore`d.

When an agent executes a Story, it does so within a dedicated Git worktree. Its story drafts, raw tool outputs, and intermediate data files are written to Tier 3. A Story's status is never written there: it moves on the Story's plan or result file in Tier 2, and Marshal reads it from that file.

Because this directory is `.gitignore`d, nothing in it may ever be git-tracked (the `tracked-impl-artifact` finding). Only `implementation-artifacts/` is shared across a project's worktrees (backlinked to the primary checkout); the planning store is an ordinary tracked copy in each worktree, so a status write goes to the worktree's own file. Parallel agents address a station by `BMAD_ACTIVE_PROJECT=pyforge-<station>` and write its initiative by its physical path; no checkout has a shared active project to switch.

## Summary: Why the Strict Hierarchy?
By rigidly separating human intent (Tier 0) from machine planning (Tier 2) and ephemeral execution (Tier 3), PyForge ensures that a "runaway" agent can only ever corrupt its own isolated worktree. It cannot rewrite the fundamental goals of the repository, and the Stories' own statuses plus the detector suite (`story-status-check`, `spec-surface-check`, `chain-sprawl-check`) catch a Tier 2 that drifts from what actually landed.
