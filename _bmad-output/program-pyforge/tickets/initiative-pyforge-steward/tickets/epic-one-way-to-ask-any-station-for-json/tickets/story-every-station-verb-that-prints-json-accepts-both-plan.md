---
title: '144.1: Every station verb that prints JSON accepts both spellings'
type: feature
ticket: 1
created: '2026-11-26'
status: done
story: 144-1-every-station-verb-that-prints-json-accepts-both-spellings
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # not gated: an added spelling of an existing option; a flag would make one spelling work on some machines only
surface:
  - 'src/shared/packages/pyforge-core/src/pyforge/core/cli_output.py'
  - 'src/shared/packages/pyforge-core/tests/unit/test_cli_output.py'
  - 'tests/scripts/test_json_output_spellings.py'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Doctor, herald and steward take `--json`; marshal, mason and warden take `--format json`. A caller scripting several stations must know which each verb takes.

**Approach:** Add `pyforge.core.cli_output.align_json_options`, which walks a built `argparse` tree once and gives every parser that accepts one spelling the other, writing to the same destination. Call it at the end of steward's `build_parser`. Hold every station's built parser to it with a repo-root test. Leave a `--format` with other choices alone.

Ledger key: `144-1-every-station-verb-that-prints-json-accepts-both-spellings`.

### Living CAP citations

- spec-pyforge-steward:STEWRD-CAP-185 (minted 2026-11-26); FR-59 ← STEWRD-CAP-185.
- spec-pyforge-core:CORE-CAP-3 (no text change).
- No AD moves.

## Boundaries & Constraints

**Always:**
- Read every verdict from its exit code, never through a pipe.
- Keep every invocation that parsed before parsing the same way.

**Never:**
- Never rename or remove an option.
- Never give a twin to a `--format` whose choices are not exactly `text` and `json`.
- Never edit a compiled station skill.

## Acceptance Criteria

**Given** the stations spell a request for JSON two ways
**When** the kernel helper is added and steward calls it
**Then** every steward verb that prints JSON takes both spellings with the same result, and the tests fail by name when one is missing
**And** nothing is renamed or removed

- **AC1 — The kernel helper's tests pass.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-core pytest src/shared/packages/pyforge-core/tests/unit/test_cli_output.py -q
  ```

- **AC2 — Every station's built parser is aligned.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild pytest tests/scripts/test_json_output_spellings.py -q
  ```

- **AC3 — Steward's contract matches its parser.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/meta/test_public_contract.py -q -m live_tree
  ```

</intent-contract>

## Review (2026-11-26)

Independent review by a fresh reviewer running `bmad-review`, given the diff and the stated intent only. Applied from the review: a twin is now matched only when spelled in full, because the first version made abbreviations that resolved before (`doctor monitor --f`, `steward workspace start <slug> --f`, `marshal seed init <path> --fo`) ambiguous; choices are compared as a set; a parser whose subcommand has a `--format` of another kind gets no `--format` twin (`steward glass`); the kernel tests cover a global option repeated on a subparser; the fleet test is in the scripts-lib lane, checks each twin's destination, and warden's suite holds warden. Not done: the compiled station skills still show one spelling in their usage lines (they are regenerated, not edited); atlas's module entry points keep `--json` alone.

## Criteria from v6 epics.md (Story 144.1)

As a caller scripting more than one station,
I want `--json` and `--format json` to both work on every verb that can print JSON,
So that I do not have to know which spelling a station chose.

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-steward:STEWRD-CAP-185 (minted with this story); FR-59 ← STEWRD-CAP-185; works with spec-pyforge-core:CORE-CAP-3 (no text change); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: an added spelling of an option each verb already has; no behaviour is switched)
**Surface:** `src/shared/packages/pyforge-core/src/pyforge/core/cli_output.py`, `src/shared/packages/pyforge-core/tests/unit/test_cli_output.py`, `tests/scripts/test_json_output_spellings.py`, `src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py`, `src/shared/packages/pyforge-steward/tests/meta/test_public_contract.py`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/contract.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-core/contract.md`
**Spec:** `planning-artifacts/specs/spec-144-1-every-station-verb-that-prints-json-accepts-both-spellings.md`
**Given** three stations take `--json`, three take `--format json`, and a caller must know which
**When** `pyforge.core.cli_output.align_json_options` gives every parser that accepts one spelling the other, and steward calls it on its built parser
**Then** every steward verb that took `--json` also takes `--format {text,json}` with the same result, a verb whose `--format` names formatters is unchanged, the kernel's tests fail when a twin is missing, writes another destination or is added twice, and `tests/scripts/test_json_output_spellings.py` fails when a station's built parser has a verb with exactly one spelling
**And** every invocation that parsed before parses the same way, and steward's `contract.md` lists the added spelling on each verb
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-58` (FR-59). Restored on the evidence of `archive-v6/epics.md` line 10652, the archived Story 144.1's `**FR/AD:**` field: spec-pyforge-steward:CAP-185 (minted with this story); FR-59 ← CAP-185; works with spec-pyforge-core:CAP-3 (no text change); no AD moves
