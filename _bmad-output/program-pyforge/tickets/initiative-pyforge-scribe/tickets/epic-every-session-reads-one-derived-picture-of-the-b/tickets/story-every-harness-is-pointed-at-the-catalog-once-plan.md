---
title: '24.3: Every harness is pointed at the catalog once'
type: chore
ticket: 3
created: '2026-09-29'
status: done
review_loop_iteration: 0
followup_review_recommended: false
context:
  - docs/dreams/pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-session-reads-one-derived-picture-of-the-b/tickets/story-the-catalog-cannot-drift-silently-plan.md
  - AGENTS.md
  - .claude/skills/bmad-project-context/SKILL.md
  - docs/reference/README.md
  - docs/MAP.md
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** `AGENTS.md` carries one pointer line to the adoption register, no line naming the installed core version, the suite verbs, the cadence, `bmad-method-version-drift-check` or `tea-test-review`, and nothing that names the estate catalog Stories 24.1–24.2 produce. `CLAUDE.md` already imports `AGENTS.md` (SCRIBE-CAP-27), so `AGENTS.md` is the one place to point from.

**Approach:** One Read-on-trigger row outside the markers ("Before invoking a BMAD skill, provisioning or upgrading a suite member, or driving bmad-loop → `docs/reference/bmad-estate-llms-full.md`"); inside the `bmad:context` block, via `bmad-project-context record`/`refresh` only: one Where-things-are line naming the catalog as the derived estate picture and the three detector names under Running and verifying. `docs/reference/README.md` and `docs/MAP.md` classify the file. The 2026-09-12 research record gains a dated addendum saying what landed.

## Boundaries & Constraints

**Always:**
- Point, don't copy (SCRIBE-CAP-27): no version, count or verdict is typed into `AGENTS.md`.
- The `bmad:context` block changes only through `bmad-project-context`; its provenance line is re-stamped by the skill.
- Co-governor reconcile before landing (this Spec's surface lists `AGENTS.md`), as in Story 24.1.

**Never:**
- Do not add a line to `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md` or `.cursor/rules/*.mdc` — they point at `AGENTS.md`.
- Do not hand-edit inside the `bmad:context` markers.
- Do not restate routing detail (which station wields which skill) — that stays in the register and the persona skills (AD-2).

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| parity meta-test | `AGENTS.md` edited outside the markers | `test_instruction_surface_parity.py` green | fail loud |
| governance-currency | new paths named | every path resolves | fail loud |
| block refresh | skill run | provenance line carries today's date and the verified SHA | n/a |

</intent-contract>

## Binding

Parent Spec capability: `spec-pyforge-scribe SCRIBE-CAP-32` (with SCRIBE-CAP-27's rules).
Dream: `docs/dreams/pyforge-scribe.md` § *2026-09-29 — Every session knows the BMAD estate it stands on*.
Ledger key: `24-3-every-harness-is-pointed-at-the-catalog-once`.
Ledger status at mint: `backlog`; `done` 2026-09-29 after the review below.

## Epic excerpt

**Type:** config • **Effort:** S • **Deps:** S-24.2 • **FR/AD:** spec-pyforge-scribe SCRIBE-CAP-32, SCRIBE-CAP-27
**Surface:** `AGENTS.md`, `docs/reference/README.md`, `docs/MAP.md`, the 2026-09-12 research record (addendum).
See `epics.md` § Story 24.3 for the full Given / When / Then / And.

## Review 2026-09-29 (adversarial, independent session) — passed after fixes

Findings addressed: the in-block Where-things-are line typed a count ("13-member"), against this story's Always; it now says "the suite roster" and the catalog states the count. The Running-and-verifying line implied `tea-test-review` runs from the Guild env; it is a `local-recipes` task and the line now says so. The block lines were shown to the operator and approved before the splice (bmad-project-context step 5); provenance re-stamped.

## Criteria from v6 epics.md (Story 24.3)

As a session on any harness that reads `AGENTS.md`,
I want one trigger row and one where-things-are line that name the estate catalog,
So that the picture is one read away without `AGENTS.md` restating a version, a count or a verdict.

**Type:** config • **Effort:** S • **Deps:** S-24.2 • **FR/AD:** spec-pyforge-scribe SCRIBE-CAP-32, SCRIBE-CAP-27
**Surface:** `AGENTS.md` (§ *Read on trigger* row outside the markers; § *Where things are* line and § *Running and verifying* detector names — `bmad-estate-check`, `bmad-method-version-drift-check`, `tea-test-review` — inside the `bmad:context` block via `bmad-project-context record`/`refresh`), `docs/reference/README.md` (row), `docs/MAP.md` (classification), `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/technical-bmad-suite-lifecycle-agent-knowledge-surface-2026-09-12/technical-bmad-suite-lifecycle-agent-knowledge-surface-2026-09-12.md` (addendum: what landed).
**Given** `AGENTS.md` carries one pointer line to the adoption register and no line naming the installed core version, the suite verbs, the cadence, `bmad-method-version-drift-check` or `tea-test-review`, and `CLAUDE.md` already imports `AGENTS.md` (SCRIBE-CAP-27)
**When** this story lands
**Then** `AGENTS.md` § *Read on trigger* gains one row ("Before invoking a BMAD skill, provisioning or upgrading a suite member, or driving bmad-loop → `docs/reference/bmad-estate-llms-full.md`"), § *Where things are* gains one line naming the catalog as the derived estate picture, § *Running and verifying* names the three detectors; no version, count or verdict is typed into `AGENTS.md`; the `bmad:context` block is changed only by the skill and its provenance line is re-stamped; `docs/reference/README.md` and `docs/MAP.md` classify the file; the research record gains a dated addendum
**And** scribe's parity meta-test, `governance-currency`, `general-docs-consistency` and `spec-surface-check` green; co-governor reconcile as in 24.1
**Status:** done
