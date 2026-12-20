---
title: "113.2: the challenge policy block configures the challenger and absent means off"
type: feature
ticket: 2
created: '2026-11-01'
status: done
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag:
  key: pyforge.marshal.egm_policy_block
  provider: openfeature-file
  default: {production: off, staging: off, dev: off}
  scope: global
  fallback: "the [challenge] block is ignored at policy composition and factory challenge refuses with the usage code"
  cleanup: "90 days after ON in every environment (Q4); the date is set when the switch turns ON everywhere"
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/glossary.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/marshal-policy.toml
  - _bmad-output/policy-defaults.toml
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md
  - docs/dreams/pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md
  - docs/reference/story-spec-flag-block.md
---

<intent-contract>

## Intent

**Problem:** the operator's first condition is a configuration off-switch: nothing about the challenger may live in code or in a session, and a station must be able to turn it on per stage and off by deleting a block. Story 113.1's built-in default group is a stop-gap, not that switch.

**Approach:**
- The policy schema gains a `[challenge]` table: `enabled` (bool), `stages` (subset of `mint`, `decompose`, `readiness`, `drift`, `rules`), `reviewers` (per stage, persona names from the plugin's registered set), `model` (a `model_cost_catalog` key), `standards` (per stage, repo paths), `artifact_dir` (default `implementation-artifacts/egm`). It composes with the rest of the policy once (AD-10), is materialized and immutable for the run (AD-35), and an absent block or `enabled = false` leaves every stage off and every hook a no-op — exactly as `[context]` behaves at the front door (AD-50).
- The render refuses a `model` equal to the dispatching session's own model (operator answer 1: a different model, never the author's).
- The goldfish context rule is enforced at the spawn: a reviewer receives the target artifact, the station Spec's `glossary.md`, the Dream entry the artifact cites and the stage's standard (`CHAIN-STANDARD.md` plus the five-field shape for a Spec or `epics.md`; the story-spec template for a story spec), as absolute paths, and nothing else; every spawn asserts the adapter's `omitClaudeMd: true` and `tools: [Read, Grep, Glob]`. `structural`, `style` and EGM's own `document_standards/` are refused at render time.
- `_bmad-output/policy-defaults.toml` ships no block (off); `marshal-policy.toml` gains a comment documenting the shape and no block.

Ledger key: `113-2-the-challenge-policy-block-configures-the-challenger-and-absent-means-off`.
Type / Effort / Deps: feature / M / 113.1.

### Living CAP citations

- **`spec-pyforge-marshal` MARSHL-CAP-299** — the capability this story realizes: the block, absent means off, the different-model refusal, the goldfish context rule.
- **MARSHL-CAP-298** — the verb the block configures (Story 113.1).
- **`spec-feature-flag-governance:FTFLAG-CAP-1`** — the flag block; Q3, Q4, Q6.

## Acceptance Criteria

- **AC1 — The key.** `pyforge.marshal.egm_policy_block` is in `flags.json` (`defaultVariant: off`) and `flag-overlays.json` (`off` everywhere) with the clock fields; `test_flags.py` and `flag-inventory` name it against MARSHL-CAP-299.
- **AC2 — ON.** With the key on, a `[challenge]` block composes, materializes and drives Story 113.1's verb: stages, reviewers, model, standards and artifact folder come from the block; a reviewer spawn carries exactly the four context paths and asserts `omitClaudeMd: true` and the read-only tool list.
- **AC3 — Absent means off.** No block, or `enabled = false`, leaves every stage off and every hook (Stories 113.3–113.5) a no-op; a test pins the no-op against a composed policy without the block.
- **AC4 — Refusals at render.** `model` equal to the dispatching session's model, a `reviewers` entry naming `structural` or `style`, or a `standards` entry under EGM's `document_standards/`, refuses at policy render with the usage code and a reason.
- **AC5 — OFF.** With the key off the block is ignored at composition and `factory challenge` refuses with the usage code.
- **AC6 — Both states.** One test runs the key ON and OFF (`src/shared/packages/pyforge-marshal/tests/unit/test_factory_challenge.py`, `test_pyforge_marshal_egm_policy_block`); the same file pins AC3 and AC4.
- **AC7 — Defaults ship off.** `_bmad-output/policy-defaults.toml` carries no `[challenge]` block; `marshal-policy.toml` carries a documenting comment and no block. Checked at review, not by a live-tree test: a marshal test reading `_bmad-output/policy-defaults.toml` would need that path in `pyforge-station-tests.yml`'s marshal filters (steward's trigger-map check, 2026-11-01).

## Boundaries & Constraints

**Always:**
- Compose the block once with the rest of the policy; read it only from the materialized policy at run time.
- Pass context as absolute paths; assert the adapter's isolation on every spawn.

**Never:**
- Never let a block name `AGENTS.md`, `CLAUDE.md`, a memlog or a URL as context; never fall back to the author model; never ship a block in the repo default; never mint a new exit code.

</intent-contract>

## Binding

- Parent capability: `spec-pyforge-marshal` MARSHL-CAP-299.

Parent: `spec-pyforge-marshal` MARSHL-CAP-299

- Dream: `docs/dreams/pyforge-marshal.md` § *Realization log*, the 2026-11-01 entry.
- Epic: Epic 113, minted with this story.
- Ledger key: `113-2-the-challenge-policy-block-configures-the-challenger-and-absent-means-off`.
- Deps: 113.1.
- Surface: `marshal-policy.toml` `[epic_surfaces]."113"`.
- Minted 2026-11-01 in one chain commit.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass.

**Run before the push:**
- Two-state flag coverage: `src/shared/packages/pyforge-marshal/tests/unit/test_factory_challenge.py` — `@flag_states("pyforge.marshal.egm_policy_block")`.
- `pixi run --frozen -e pyforge-guild flag-gate-check` — expected: exit 0.
- `pixi run --frozen -e pyforge-guild flag-inventory` — expected: exit 0; the row names this story's key.

## Auto Run Result

Status: done

Summary: built by hand in the single Epic 113 PR (2026-11-01, operator direction: one PR, the 113.1 dispatch stopped before any push); independently reviewed, review findings fixed.

## Spec Change Log

- 2026-11-01: minted from the station Dream's entry of 2026-11-01 (EGM challenger); operator answers 1 (different model) and 2 (plugin pin) bind here.
- 2026-11-01: built. The block's tests live in `tests/unit/test_factory_challenge.py` beside the verb's (one fixture repo for all six switches) instead of a separate `test_policy_challenge.py`; a model the catalog does not list is refused, including an empty catalog (review nit); `MEMORY.md` and `.claude/memory/` join the forbidden context (review S9); a station with no `glossary.md` yet runs with the glossary left out (review B2).
- 2026-11-01: amended in place, append-only (operator ruling 2026-11-01; EGM audit MAR-D-R1, MAR-M-C2, MAR-D-R4, MAR-M-Z2, `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/egm-audit-2026-11-01.md`): the goldfish context rule binds the context and never the target (a rules target may be `AGENTS.md`); a rules target takes `docs/dreams/one-chain-per-station.md`; the whole station Dream is passed, with no entry selector; `glossary.md` is passed when present; the standards are `default_standards` in `cli/challenge.py`, and no five-field-shape file is passed (Approach bullet 3 and AC2 trail it; Story 113.12 re-derives MARSHL-CAP-299 and adds the mint template); `epics.md` Story 113.2's Then carries the same dated note. No AC body, status or key moved.
- 2026-11-05: dated note added beside the story's Then (EGM audit MAR-D-F4, marshal Story 113.18): Stories 113.9, 113.12 and 113.14 overtook it.

## Review Triage Log

- 2026-11-01: independent review (fresh subagent, read the diff against this spec) returned FAIL with blockers B1 (two named test files absent) and B2 (the audit refused six stations with no glossary) and should-fix S1-S11; every finding was fixed in the same PR except S7 (`marshal watch` display), recorded as DW-marshal-113-3-1. See the Spec memlog's 2026-11-01 review entry.

## Criteria from v6 epics.md (Story 113.2)

As a station,
I want a `[challenge]` block in my policy file that turns the challenger on, names its stages, reviewers, model, standards and artifact folder, and turns it off by its absence,
So that nothing about the challenger lives in code or in a session, and a goldfish never sees `AGENTS.md`, `CLAUDE.md`, a memlog or session text.

**Type:** feature • **Effort:** M • **Deps:** 113.1 • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-299 (FR-241); AD-10, AD-19, AD-35, AD-50
**Flag:** `pyforge.marshal.egm_policy_block` (default off; off, the block is ignored and `factory challenge` refuses with the usage code)
**Surface:** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/policy.py`, `cli/config.py`, `schemas/policy.json` (the 36th key, `challenge`), `_bmad-output/policy-defaults.toml` (no block: off), `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/marshal-policy.toml` (documentation comment only; no block landed), `src/shared/packages/pyforge-marshal/tests/unit/test_factory_challenge.py`, `src/platform/config/flags.json`, `src/platform/config/flag-overlays.json`, `src/shared/packages/pyforge-core/tests/unit/test_flags.py`, `docs/governance/flag-inventory/pyforge-marshal.md`
**Spec:** `planning-artifacts/specs/spec-113-2-the-challenge-policy-block-configures-the-challenger-and-absent-means-off.md`
**Given** a station policy with a `[challenge]` block (`enabled`, `stages`, `reviewers`, `model`, `standards`, `artifact_dir`) and the switch on
**When** the policy is composed and a challenge spawns a reviewer
**Then** the reviewer receives exactly the target artifact, the Spec's `glossary.md`, the Dream entry the artifact cites and the stage's standard (`CHAIN-STANDARD.md` plus the five-field shape for a Spec or `epics.md`; the story-spec template for a story spec) as absolute paths, every spawn asserts `omitClaudeMd: true` and `tools: [Read, Grep, Glob]`, `model` resolves against `model_cost_catalog`, and the render refuses a `model` equal to the dispatching session's own (amended 2026-11-01 in place: the context rule binds the context and never the target, so a rules target may be `AGENTS.md` or `CHAIN-STANDARD.md`; a rules target takes `docs/dreams/one-chain-per-station.md` and a station skill its station Dream; the whole station Dream file is passed, with no entry selector; `glossary.md` is passed when present (six of eight stations have none); the standards are `default_standards` in `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/challenge.py` (`CHAIN-STANDARD.md` for mint, decompose and rules, `.claude/skills/bmad-build-auto/spec-template.md` for readiness, the station `SPEC.md` for drift), and no five-field-shape file is passed, EGM audit MAR-D-R1, MAR-M-C2, MAR-D-R4, MAR-M-Z2)
**And** an absent block, or `enabled = false`, leaves every stage off and every hook a no-op, exactly as `[context]` behaves; EGM's `structural` and `style` personas and its `document_standards/` are never named; a test covers both flag states, the absent block and the same-model refusal
**Note 2026-11-05 (EGM audit MAR-D-F4):** later stories overtook the Then above: Story 113.9 sets the model rule, Story 113.12 the standards a reviewer reads, and Story 113.14 the Dream selector.
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-241` (FR-241). Restored: `MARSHL-REQ-241` from `archive-v6/epics.md` line 11219 (Story 113.2's `**FR/AD:**` line: `FR-241`).
