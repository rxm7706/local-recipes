---
title: BMAD persona consults conda-forge-expert
type: feature
ticket: 1
created: '2026-08-25'
status: done
updated: '2026-08-25'
baseline_revision: 865b95dc951c8a6de87d05bb10c8395a75da8008
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/sprint-change-proposal-2026-08-25-station-skill-portal/sprint-change-proposal-2026-08-25-station-skill-portal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-every-03-station-is-five-tiers/tickets/story-skf-domain-skills-from-station-packages-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-every-03-station-is-five-tiers/tickets/story-personas-act-only-through-grammar-and-mcp-plan.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Mason needs a Path B persona without a second recipe skill.

**Approach:** Author bmad-agent-mason that consults conda-forge-expert (hand-authored). Emit only pyforge mason … and POST /stations/mason/mcp. NEVER run skf-create-skill against CFE. 01 recipe experiments still do not mint a portal/MCP/persona.

## Acceptance Criteria

- Given CFE is the operating skill, when this story completes, then .claude/skills/bmad-agent-mason/ exists as a BMAD launcher (SKILL.md + customize.toml), not SKF-compiled.
- Given a mason persona transcript, when checked, then it uses only pyforge mason … and POST /stations/mason/mcp plus consult of conda-forge-expert.
- Given .claude/skills/conda-forge-expert/, when this PR lands, then it is not version-nested SKF and has no generated_by: create-skill metadata added.
- Given CLAUDE.md/AGENTS.md, when this PR lands, then they are unchanged.
- Given src/platform/, when scanned, then no new pyforge.* import.

## Boundaries & Constraints

**Always:** Write artifacts under `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/` literally. `BMAD_ACTIVE_PROJECT=pyforge-mason` only — never `scripts/bmad-switch`. Ledger key `11-1-persona-consults-conda-forge-expert`.

**Block If:** A change would replace `conda-forge-expert`, add `pyforge.*` under `src/platform/`, or start the paired Wave story this spec does not own.

**Never:** SKF skill that replaces CFE. Wave B diagnose portal. MinIO. 01 portal/MCP/persona. CLAUDE/AGENTS export.

</intent-contract>

## Code Map

- `.claude/skills/bmad-agent-mason/` — BMAD launcher (SKILL.md + customize.toml + golden transcript)
- `.claude/skills/conda-forge-expert/` — consult only, read-only; not SKF-regenerated
- `src/shared/packages/pyforge-mason/tests/meta/test_persona_consults_cfe.py` — station-owned AC gates

## Tasks & Acceptance

**Execution:** Implement the Approach. Add station-owned tests that fail if ACs are violated. Land this spec in `planning-artifacts/specs/`.

**Acceptance Criteria:** Same as Intent Contract.

## Design Notes

Bind to epics.md Story 11.1 and the 2026-08-25 station-skill-portal SCP. Follow steward 29.1/29.2 for SKF+persona shape. Wave A stories must not edit `CLAUDE.md` / `AGENTS.md` except steward 33.1 via `skf-export-skill` after rebase if required.

## Spec Change Log

- 2026-08-25: drafted from epics.md for fleet drain preflight

## Review Triage Log

### 2026-08-25 — Review pass
- intent_gap: 0
- bad_spec: 0
- patch: 4: (high 0, medium 0, low 4)
- defer: 0
- reject: 8
- addressed_findings:
  - `[low]` `[patch]` consult path is exact `.claude/skills/conda-forge-expert/SKILL.md`, not a substring
  - `[low]` `[patch]` porcelain dirty check catches untracked CFE / SKF-replacement files
  - `[low]` `[patch]` Verification names the mason pytest command
  - `[low]` `[patch]` transcript events must be objects; grammar argv must be a list

## Auto Run Result

Status: done

Summary: BMAD launcher `bmad-agent-mason` consults hand-authored `conda-forge-expert` and may only emit `pyforge mason …` and `POST /stations/mason/mcp`. Golden doctor transcript plus mason-owned contract tests fail on filesystem/HTTP freelance, SKF consult of pyforge-mason, CFE replacement, CLAUDE/AGENTS edits, and `pyforge.*` under `src/platform/`. CFE was not SKF-compiled. Story 11.2 was not started.

Files:
- `.claude/skills/bmad-agent-mason/` — launcher SKILL.md, customize.toml, golden transcript
- `src/shared/packages/pyforge-mason/tests/meta/test_persona_consults_cfe.py` — station AC gates
- `planning-artifacts/specs/spec-11-1-….md` — tracked story spec

Review: 4 low patches applied; follow-up score 4 → false.

Verification: 15 passed (`test_persona_consults_cfe.py`); `git diff origin/main -- src/platform` empty.

Residual risks: the golden transcript is a checked event log, not a live LLM run.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-mason pyforge-mason-test` — expected: pass (station policy verify command; reconciled 2026-08-30 after policy drifted from this spec's original declaration).

## Criteria from v6 epics.md (Story 11.1)

As an autonomous agent,
I want a `bmad-agent-mason` persona that consults `conda-forge-expert`,
So that Path B uses MASON-CAP-5 grammar and MASON-CAP-4 MCP without a second recipe skill.

**Type:** feature • **Effort:** M • **Deps:** S-10.1 • **FR/AD:** canopy FR-38 • canopy:AD-17
**Given** CFE is the operating skill **When** this story completes **Then** the persona transcript uses only `pyforge mason …` and `POST /stations/mason/mcp`
**And** no `skf-create-skill` output replaces CFE
**And** 01 recipe experiments still do not mint a portal/MCP/persona (existing Never)
