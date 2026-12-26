---
title: '19.3: The instruction surface is version-aware — Claude Code''s built-in agents-md mod'
type: feature
ticket: 3
created: '2026-09-20'
status: done
baseline_revision: '08c466b8256359386772797845a4f3cd9408b2ed'
final_revision: 'pending — the merge commit of the fleet/agents-md-mod PR'
review_loop_iteration: 1
followup_review_recommended: false
context:
  - '{project-root}/_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/research/multi-harness-instruction-surface-2026-09-19.md'
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** Claude Code 2.1.277 (2026-09-18) ships a built-in `agents-md` mod. Its default mode stays out of any project that has a `CLAUDE.md`, so in this repo the mod does nothing and `AGENTS.md` still reaches Claude Code only through `CLAUDE.md`'s bare `@AGENTS.md` import — while the atlas child `src/shared/packages/pyforge-atlas/AGENTS.md` never reaches it at all. The harness table said "only through that import" unconditionally; `CLAUDE.md` and `AGENTS.md` both carried the five guidelines under differently-spelled H2s the parity guard could not see; nothing told an operator their runtime or mode was behind.

**Approach:** keep the import as the floor; state version and pinned mode in the harness table; pin `instructionFiles: claude-md-and-agents-md` in the operator's user settings (the dispatch launch is marshal's, Story 46.11); collapse the duplicate to a pointer and make the parity guard compare normalised headings; repoint `.claude/settings.json`'s `customInstructions` at `AGENTS.md`; add a runtime-scope currency check; document per harness through the Diátaxis skill.

## Boundaries & Constraints

**Always:**
- The `@AGENTS.md` import stays bare and present — nothing depends on the mod being installed
- The check is advisory (warn), runtime scope, silent without a `claude` binary, never in `detectors-ci`
- Per-tool files carry no section `AGENTS.md` carries, compared after spelling normalisation

**Never:**
- Do not delete `CLAUDE.md` to "default to `AGENTS.md`" — it is the import vehicle for older / enterprise runtimes and carries Claude-only addenda
- Do not put the mode in the project's `.claude/settings.json` — the mod does not read it there

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| this host | Claude Code 2.1.278, mode pinned | check prints ok, exit 0 | n/a |
| mode unpinned | user settings without the option | check warns naming the setting, exit 1 | advisory |
| old runtime | `claude --version` < 2.1.277 | check warns "predates the mod", exit 1 | advisory |
| no claude | binary absent | silent, exit 0 | n/a |
| duplicate H2 | `## Behavioral Guidelines` in a per-tool file | parity guard reds it (normalised) | n/a |

</intent-contract>

## Binding

Parent Spec capability: `spec-pyforge-scribe SCRIBE-CAP-29`.
Surface: `AGENTS.md` (Claude Code row), `CLAUDE.md` (guidelines collapsed to a pointer), `.claude/settings.json` (`customInstructions`), `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py`, `scripts/claude_instruction_mode_check.py`, `pixi.toml` (`claude-instruction-mode-check`), `docs/how-to/configure-your-coding-agent.md` (new, via `bmad-os-diataxis`), `docs/reference/agent-memory-lifecycle.md`, `docs/MAP.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/research/multi-harness-instruction-surface-2026-09-19.md` (§ 7 addendum).
Ledger key: `19-3-the-instruction-surface-is-version-aware-claude-code-s-built-in-agents-md-mod`.
Hand-driven 2026-09-20 in the fleet PR with marshal 46.11.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` — expected: pass (station policy verify command; MRS-GATE-010 binds the dispatch gate to this Success signal and reads it from the primary tree's tracked spec, so it is declared here before dispatch).

**Manual checks:**
- `pixi run -e pyforge-guild claude-instruction-mode-check` on this host → ok; `docs-map-hygiene` green after the how-to lands.

## Spec Change Log

- 2026-11-01 — `tickets.toml` § Story 19.3's `Surface:` line amended in place to match this spec's Binding Surface: the `+`-joined script fragment is split so doctor's flag inventory resolves each path, `scripts/detectors.py` is named as unchanged (the `DETECTOR` marker registers the check), and `pixi.toml` plus the three docs this spec binds are added; no criterion, status or key moved (EGM audit SCR-D-C5, marshal Story 113.7; research `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/research/egm-audit-2026-11-01.md`).

## Review Triage Log

### 2026-09-20 — hand-driven pass
  - `[medium]` `[patch]` the harness table's Claude Code row was unconditional ("only through that import") — true only below 2.1.277 / default mode. Rewritten with version, mode, nested-file behaviour and the floor.
  - `[low]` `[patch]` `CLAUDE.md` "Behavioral Guidelines" duplicated `AGENTS.md` "Behavioural guidelines (every harness)" under a spelling the casefold guard could not match. Collapsed to a pointer; guard normalises spelling and parentheticals.
  - `[low]` `[patch]` `.claude/settings.json` `customInstructions` cited `CLAUDE.md` for the guidelines. Repointed.
  - `[low]` `[reject]` make the check a doctor source — it reads host state (binary + user settings), which is runtime scope by the registry's own rule; a `scripts/*_check.py` with `DETECTOR = {"scope": "runtime"}` and a pixi task is the sanctioned shape (`loop-stall-check` precedent).

## Auto Run Result

**Status:** done
**Summary:** the surface is version-aware: import floor kept, mode pinned (operator settings written on this host; dispatch launch pinned by 46.11), harness table current, duplicate collapsed with a normalising guard, currency check registered, and the docs refreshed through `bmad-os-diataxis` (new how-to + reference update + MAP row).
**Verification:** `test_instruction_surface_parity.py` 23 passed (5 new); `claude-instruction-mode-check` ok on this host, exit 2 with a bogus binary; `docs-map-hygiene` ok; `pyforge-scribe-test` — see the PR body for the count.
**Files changed:** see Binding.
**Residual risks:** the mode lives in user settings, so a new machine reads unpinned until the operator runs the check and sets it (the how-to says how); dispatched sessions are unaffected.
**Follow-up review recommendation:** false

## Criteria (Story 19.3)

**Type:** feature • **Effort:** S • **Deps:** S-19.1 • **FR/AD:** `spec-pyforge-scribe` SCRIBE-CAP-29 (operator ask 2026-09-20 09:35Z) • sits beneath the closed Epic 19 (the epic key stays `done` — `ledger-regression`)
**difficulty:** easy
**Surface:** `AGENTS.md` (§ How each harness loads this file — the Claude Code row: ≥2.1.277 built-in `agents-md` mod, pinned mode `claude-md-and-agents-md`, nested `AGENTS.md` honoured; below / Bedrock / Vertex / Foundry: the `@AGENTS.md` import), `CLAUDE.md` (the duplicated "Behavioral Guidelines" section collapses to a one-line pointer), `.claude/settings.json` (`customInstructions` → `AGENTS.md`), `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py` (H2s compared after spelling normalisation; the Claude Code row's facts asserted), `scripts/claude_instruction_mode_check.py` (runtime-scope currency warn: `claude --version` < 2.1.277 or `instructionFiles` ≠ the pinned mode; silent when `claude` is absent; its `DETECTOR` marker registers it, so `scripts/detectors.py` is unchanged), `pixi.toml` (`claude-instruction-mode-check`), `docs/how-to/configure-your-coding-agent.md` (new, via `bmad-os-diataxis`), `docs/reference/agent-memory-lifecycle.md`, `docs/MAP.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/research/multi-harness-instruction-surface-2026-09-19.md` (dated addendum). Hand-driven 2026-09-20. (amended 2026-11-01 in place: the `+`-joined script fragment is split so each path resolves for doctor's flag inventory; `scripts/detectors.py` is named as unchanged; `pixi.toml` and the three docs the tracked story spec binds are added; the research path is written from the repo root, EGM audit SCR-D-C5)
**Given** Claude Code 2.1.277 (2026-09-18) ships a built-in `agents-md` mod whose default mode stays out of any project with a `CLAUDE.md`, so `AGENTS.md` still reaches Claude Code only through the import and the atlas child `AGENTS.md` never does; the harness table says "only through that import" unconditionally; `CLAUDE.md` and `AGENTS.md` both carry the five guidelines under differently-spelled H2s
**When** the table states version + pinned mode, the duplicate collapses, the parity test normalises spelling, the operator's settings carry the mode and a runtime check reports drift
**Then** every parity meta-test passes; the check warns on a runtime below 2.1.277 or a non-pinned mode and is silent without `claude`; `governance-currency` is green on both files
**And** the import stays the floor — nothing here depends on the mod being present
**Status:** done
**Outcome (2026-09-20):** hand-driven in the fleet PR with marshal 46.11; see the tracked spec's Auto Run Result.
