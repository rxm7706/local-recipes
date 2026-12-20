---
title: '38.1: The scribe station skill is rebuilt with skf-update-skill'
type: chore
ticket: 1
created: '2026-11-28'
status: done
difficulty: 'medium'
story: 38-1-the-scribe-station-skill-is-rebuilt-with-skf-update-skill
spec: spec-pyforge-scribe
surface:
  - .claude/skills/pyforge-scribe/**
  - .claude/skills/.export-manifest.json
  - .claude/skills/export-skill-result-latest.json
  - AGENTS.md
  - .github/workflows/pyforge-station-tests.yml
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/marshal-policy.toml
  - src/shared/packages/pyforge-scribe/src/pyforge/scribe/catalog.py
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/deferred-work-ledger.md
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-38-1-the-scribe-station-skill-is-rebuilt-with-skf-update-skill.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - .claude/memory/feedback/running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/contract.md
  - src/shared/packages/pyforge-scribe/src/pyforge/scribe/capture.py
  - src/shared/packages/pyforge-scribe/src/pyforge/scribe/catalog.py
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** The compiled scribe station skill says `scribe capture` writes an index line on `MEMORY.md` and lists
neither `--hub` nor `--description` (DW-scribe-37-3-1, held on the named blocker that an SKF-compiled skill is rebuilt by
its own tool). The EGM sample of 2026-11-28 accepted two more findings against it: it never says `scribe` and
`pyforge scribe` are one command tree (S45), and it says the BMAD-estate catalog lists every
`.claude/skills/*/SKILL.md` where `catalog.py` lists only git-listed, not-ignored skill directories and leaves identical
bytes untouched (S47).

**Approach:** Rebuild the skill with `skf-update-skill` from the module copy (`_bmad/skf/skf-update-skill`), following
the team record of the 17 traps met in earlier rebuilds, bump its version as 0.1.1 → 0.1.2 did, move every pin of the
versioned path, and run `skf-export-skill`. Mark DW-scribe-37-3-1 resolved.

Ledger key: `38-1-the-scribe-station-skill-is-rebuilt-with-skf-update-skill`. Type / Effort / Deps: chore / M / none.

### Living CAP citations

- `spec-pyforge-scribe` SCRIBE-CAP-1 and SCRIBE-CAP-32 (realized, no text change): capture, and the BMAD-estate catalog the skill
  describes.

## Boundaries & Constraints

**Always:** keep the preserved [MANUAL] blocks; verify the rebuilt SKILL.md against the live `--help` and the source,
by an agent independent of the rebuild.

**Never:** hand-edit compiled sections the tool regenerates, except a prose citation the record says is safe to fix.

</intent-contract>

## Acceptance Criteria

- **AC1 — The skill describes capture as it is.** `grep -c -- '--hub' .claude/skills/pyforge-scribe/active/pyforge-scribe/SKILL.md` and `grep -c -- '--description' .claude/skills/pyforge-scribe/active/pyforge-scribe/SKILL.md` each print at least 1, and `grep -c 'index line on .MEMORY.md' .claude/skills/pyforge-scribe/active/pyforge-scribe/SKILL.md` prints 0.
- **AC2 — Scribe's suites pass.** `pixi run -e pyforge-scribe pyforge-scribe-test`, `pixi run -e pyforge-scribe pyforge-scribe-live-test` and `PYTHONPATH=src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta -q` exit 0.
- **AC3 — The row is closed.** DW-scribe-37-3-1 reads `status: resolved` with a resolution naming this story.

## Binding

- Parent capability: `spec-pyforge-scribe` SCRIBE-CAP-1 and SCRIBE-CAP-32 (realized, no text change).
- Dream: `docs/dreams/pyforge-scribe.md` § Realization log, the 2026-11-28 entry on the compiled skill.
- Epic: Epic 38. Ledger key `38-1-the-scribe-station-skill-is-rebuilt-with-skf-update-skill`, minted `in-progress`.

## Spec Change Log

- 2026-11-28: minted on the operator's "run skf-update-skill on pyforge-scribe", in one PR with marshal Epic 129.

## Review findings (round 1, 2026-11-28)

- **Major, `--help` kept the false claim.** `cli.py`'s `catalog bmad-estate` docstring, which `--help` prints, still said the catalog reads every `.claude/skills/*/SKILL.md`. Fixed in one line, so no cited line moves.
- **Major, the skill went stale at its own HEAD.** The first `catalog.py` docstring fix added a line, so 24 provenance entries and about 30 `catalog.py` citations in SKILL.md read one line off. Fixed by rewriting both docstring fixes as one line each: all 52 provenance entries match HEAD again, with no rebuild.
- **Minor, SKILL.md overstated the hub error.** Only an unknown hub names the hubs that exist; a hub with no `## Entries` names its file. Prose corrected by hand (a prose citation the tool does not pin).
- **Minor, `provenance-map.json` `generated_at`** carried 2026-11-12 since 0.1.1; set to this run's date.

## Criteria from v6 epics.md (Story 38.1)

As an agent reading the scribe station skill,
I want it to describe capture's hub write path, `--hub` and `--description`, the dispatcher alias and the catalog's real scope,
So that the skill does not send me to write `MEMORY.md` or misread what the catalog lists.

**Type:** chore • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-scribe SCRIBE-CAP-1 and SCRIBE-CAP-32 (realized, no text change); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `.claude/skills/pyforge-scribe/**`, the files that pin the skill's versioned path (`.github/workflows/pyforge-station-tests.yml`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/marshal-policy.toml`), the SKF block of `AGENTS.md`, `.claude/skills/.export-manifest.json`, `src/shared/packages/pyforge-scribe/src/pyforge/scribe/catalog.py` (its docstring said the catalog reads every skill directory), `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/deferred-work-ledger.md` (DW-scribe-37-3-1)
**Spec:** `planning-artifacts/specs/spec-38-1-the-scribe-station-skill-is-rebuilt-with-skf-update-skill.md`
**Given** the compiled skill says capture writes an index line on `MEMORY.md`, lists neither `--hub` nor `--description`, never names `pyforge scribe` as the same tree, and says the catalog lists every `.claude/skills/*/SKILL.md`
**When** the skill is rebuilt with `skf-update-skill` from the module copy and exported
**Then** it describes the hub write path, both flags, the dispatcher alias and the catalog's git-listed, not-ignored scope, against the live `--help` and the source
**And** scribe's package, live-tree and meta suites pass, and DW-scribe-37-3-1 reads resolved
**Status:** done
