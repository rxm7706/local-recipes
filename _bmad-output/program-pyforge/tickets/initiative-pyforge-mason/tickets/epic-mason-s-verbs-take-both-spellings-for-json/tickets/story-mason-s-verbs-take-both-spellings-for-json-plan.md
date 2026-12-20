---
title: '44.1: Mason''s verbs take both spellings for JSON'
type: feature
ticket: 1
created: '2026-11-26'
status: done
story: 44-1-mason-s-verbs-take-both-spellings-for-json
spec: spec-pyforge-mason
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # not gated: an added spelling of an existing option; a flag would make one spelling work on some machines only
surface:
  - 'src/shared/packages/pyforge-mason/src/pyforge/mason/cli.py'
  - '_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-pyforge-mason/contract.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/archive-v6/epics.md
  - docs/dreams/pyforge-mason.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Mason's verbs take `--format {text,json}` and not `--json`, so a caller who learned the other spelling on another station gets a usage error here.

**Approach:** Call `pyforge.core.cli_output.align_json_options` at the end of the parser builder, and list the added spelling in `contract.md`, as one more row of the global options table.

Ledger key: `44-1-mason-s-verbs-take-both-spellings-for-json`.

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

**Given** mason's verbs take `--format {text,json}` only
**When** the parser builder calls the kernel helper
**Then** each such verb also takes `--json` with the same result
**And** nothing that parsed before changes

- **AC1 — Mason's contract matches its parser.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-mason pytest src/shared/packages/pyforge-mason/tests/meta/test_public_contract.py -q -m "live_tree or not live_tree"
  ```

- **AC2 — Every station's built parser is aligned.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild pytest tests/scripts/test_json_output_spellings.py -q
  ```

</intent-contract>

## Review (2026-11-26)

Independent review by a fresh reviewer running `bmad-review`, given the diff and the stated intent only. Applied from the review: the contract's global options section says `--json` is another spelling of `--format json`, not a seventh knob, with no variable or default of its own.

## Criteria from v6 epics.md (Story 44.1)

As a caller scripting more than one station,
I want mason's verbs to take `--json` as well as `--format {text,json}`,
So that the same spelling works on every station.

**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-steward:STEWRD-CAP-185 (realized here; no text change in this station's Spec); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: an added spelling of an option each verb already has)
**Surface:** `src/shared/packages/pyforge-mason/src/pyforge/mason/cli.py`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/contract.md`
**Spec:** `planning-artifacts/specs/spec-44-1-mason-s-verbs-take-both-spellings-for-json.md`
**Given** mason's verbs take `--format {text,json}` and not `--json`
**When** its parser builder calls `pyforge.core.cli_output.align_json_options`
**Then** each such verb also takes `--json` with the same result, and `contract.md` lists it, as one more row of the global options table
**And** every invocation that parsed before parses the same way, and mason's contract test passes
**Status:** done
