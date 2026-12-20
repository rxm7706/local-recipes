---
title: '57.1: Herald''s verbs take both spellings for JSON'
type: feature
ticket: 1
created: '2026-11-26'
status: done
story: 57-1-herald-s-verbs-take-both-spellings-for-json
spec: spec-pyforge-herald
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # not gated: an added spelling of an existing option; a flag would make one spelling work on some machines only
surface:
  - 'src/shared/packages/pyforge-herald/src/pyforge/herald/cli.py'
  - '_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/contract.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/archive-v6/epics.md
  - docs/dreams/pyforge-herald.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Herald's verbs take `--json` and not `--format {text,json}`, so a caller who learned the other spelling on another station gets a usage error here.

**Approach:** Call `pyforge.core.cli_output.align_json_options` at the end of the parser builder, and list the added spelling in `contract.md`.

Ledger key: `57-1-herald-s-verbs-take-both-spellings-for-json`.

### Living CAP citations

- spec-pyforge-steward:STEWRD-CAP-185 (minted 2026-11-26; realized here).
- No AD moves.

## Boundaries & Constraints

**Always:**
- Read every verdict from its exit code, never through a pipe.
- Keep every invocation that parsed before parsing the same way.

**Never:**
- Never rename or remove an option.
- Never edit the compiled station skill.

## Acceptance Criteria

**Given** herald's verbs take `--json` only
**When** the parser builder calls the kernel helper
**Then** each such verb also takes `--format {text,json}` with the same result
**And** nothing that parsed before changes

- **AC1 — Herald's contract matches its parser.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-herald pytest src/shared/packages/pyforge-herald/tests/meta/test_public_contract.py -q -m "live_tree or not live_tree"
  ```

- **AC2 — Every station's built parser is aligned.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild pytest tests/scripts/test_json_output_spellings.py -q
  ```

</intent-contract>

## Review (2026-11-26)

Independent review by a fresh reviewer running `bmad-review`, given the diff and the stated intent only. From the review, not fixed here: an invalid value for an option (`herald notice --format yaml`, and already `--type` and `--status`) is reported as an unknown command with its valid subcommands. The wording predates this story and tests pin it for the existing options.

## Criteria from v6 epics.md (Story 57.1)

As a caller scripting more than one station,
I want herald's verbs to take `--format {text,json}` as well as `--json`,
So that the same spelling works on every station.

**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-steward:STEWRD-CAP-185 (realized here; no text change in this station's Spec); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: an added spelling of an option each verb already has)
**Surface:** `src/shared/packages/pyforge-herald/src/pyforge/herald/cli.py`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/contract.md`
**Spec:** `planning-artifacts/specs/spec-57-1-herald-s-verbs-take-both-spellings-for-json.md`
**Given** herald's verbs take `--json` and not `--format {text,json}`
**When** its parser builder calls `pyforge.core.cli_output.align_json_options`
**Then** each such verb also takes `--format {text,json}` with the same result, and `contract.md` lists it
**And** every invocation that parsed before parses the same way, and herald's contract test passes
**Status:** done
