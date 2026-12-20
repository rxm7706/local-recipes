---
title: 'Story 4.2: The declared ceiling is one command away'
type: feature
ticket: 2
created: '2026-08-07'
status: done
review_loop_iteration: 1
followup_review_recommended: false
context: []
warnings: []
---

<intent-contract>

## Intent

**Problem:** Story 4.1 makes the ceiling machine-readable, but "machine-readable" still means opening a YAML file by hand today.

**Approach:** `format_ceilings` renders `load_budget`'s own output (Story 4.1) for `steward budget show` — a human-readable line per ceiling, or `--json` for the same data machine-readably. Mirrors `format_inventory`'s (`keys.py`, Story 1.5) and `format_environments`'s (`provision.py`, Story 3.3) identical shape: `as_json=True` → a JSON array (`[]` for none, never a misleading `0`), `as_json=False` → a stable text line (or a plain sentence for none).

## Boundaries & Constraints

**Always:**
- `--json` output is a JSON array, one object per ceiling — `[]`, not `null`/`{}`, for "no ceiling ever declared" (the correct machine-parseable empty state, matching `format_inventory`'s `[]`-not-`{}` precedent for an equivalent empty-list case).
- Text output for "no ceiling ever declared" is a clear sentence ("no ceiling has ever been declared"), never a bare `0` or an empty string a caller could misread as "the ceiling is zero."
- `show` is a pure read of `.steward/budget.yaml` — no write under any outcome.

**Block If:** N/A — `show` has no invalid-input state of its own (no flags beyond `--json`, which argparse itself validates); its only failure mode is a corrupt `.steward/budget.yaml` (`BudgetError`, propagated as a duty-level failure).

**Never:**
- No second rendering implementation — `format_ceilings` is the only place `show`'s text/JSON shape is decided.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| A ceiling was declared (Story 4.1) | `steward budget show` | One human-readable line: `<amount> <currency>/<period> (declared <timestamp>)` | No error |
| Same, `--json` | `steward budget show --json` | A JSON array with the identical amount/currency/period/declared_at fields | No error |
| No ceiling ever declared | `steward budget show` | "budget show: no ceiling has ever been declared" — not a crash, not `0` | No error (`ok=True`) |
| Same, `--json` | `steward budget show --json` | `[]` | No error |
| Corrupt `.steward/budget.yaml` | `steward budget show` | Clear error naming the malformed field | `BudgetError` → `DutyResult(ok=False, ...)` |
| Same, `--json` | `steward budget show --json` | The SAME error, rendered as a parseable JSON object (`{"error": "..."}`), never plain text a `--json` caller's `json.loads()` would choke on | `BudgetError`, rendered via `_render_error` |

</intent-contract>

## Code Map

- `src/shared/packages/pyforge-steward/src/pyforge/steward/budget.py` -- EDIT: `format_ceilings`, `BudgetDuty.run`'s `show` branch, `BudgetDuty._render_error` (new — see Review Triage Log)
- `src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py` -- EDIT: `show`'s `--json` flag (declared alongside Story 4.1's `set --cap` in `_add_budget_subparsers`)
- `src/shared/packages/pyforge-steward/tests/conformance/test_budget_show.py` -- NEW: full I/O matrix, primitive + CLI level, incl. the `--json`-on-error-path regression test

## Tasks & Acceptance

**Execution:**
- [x] `budget.py` -- `format_ceilings(ceilings, *, as_json) -> str`
- [x] `budget.py` -- `BudgetDuty.run`'s `show` branch; `_render_error` added so `show`'s error path honors `--json` too (review finding, see below)
- [x] `cli.py` -- `show --json` flag
- [x] `tests/conformance/test_budget_show.py` -- full matrix incl. `test_budget_show_json_via_cli_renders_a_load_error_as_json_not_plain_text`

**Acceptance Criteria:**
- Given a ceiling declared via Story 4.1, when `steward budget show` is run, then it prints the ceiling in a human-readable form, and `steward budget show --json` prints the same data as machine-readable JSON.
- Given no ceiling has ever been declared, when `steward budget show` is run, then it reports that clearly (not a crash, not a misleading zero).

## Review Triage Log

### 2026-08-07 — Self-review (adversarial re-read before marking done)
- intent_gap: 0
- bad_spec: 0
- patch: 1
- defer: 0
- reject: 0
- **Patch (found live in this session, not deferred)**: the class of bug the task brief explicitly named — Epic 3's own closing review found and fixed `ProvisionDuty`'s identical gap (`--list --json` against a malformed `pixi.toml` fell back to a plain-text summary). The first draft of `BudgetDuty.run` had the SAME shape: `show`'s happy path called `format_ceilings(..., as_json=ns.json)`, but the `except BudgetError` branch below it returned a bare `str(exc)` regardless of `ns.json` — so `budget show --json` against a corrupt `.steward/budget.yaml` would emit unparseable plain text on stderr to a caller that specifically asked for JSON. Fixed by adding `BudgetDuty._render_error` (mirrors `ProvisionDuty._render_error`'s exact shape: `getattr(ns, "json", False)` → `json.dumps({"error": message})` or the plain message) and routing both `CapParseError` and `BudgetError` through it. Regression-tested by `test_budget_show_json_via_cli_renders_a_load_error_as_json_not_plain_text`, which plants a `.steward/budget.yaml` missing a required `amount` field and asserts the stderr output is `json.loads()`-able and contains an `"error"` key.
- **Checked**: `set`'s and `check`'s error paths correctly stay plain text through the SAME `_render_error` call — `getattr(ns, "json", False)` returns `False` for both (neither verb's subparser declares `--json`), so there is no flag value for their error paths to silently disagree with; `_render_error` is one shared function, not two, so this can't drift.
- **Checked**: the empty-state distinction (`[]` for JSON, a sentence — never `0` — for text) by execution in both `format_ceilings` unit tests and the CLI-level "never declared" tests, not just by reading the function.

**Follow-up review recommendation: false** — the one real finding was caught and fixed within this same self-review pass, with a regression test proving the fix.

## Design Notes

**Why `_render_error` lives on `BudgetDuty` rather than as a free function in `budget.py`.** Mirrors `ProvisionDuty._render_error`'s exact placement (a `@staticmethod` on the duty class) — `budget.py` follows the same precedent Epic 3 already established for this identical problem shape, rather than inventing a differently-shaped fix for what is structurally the same bug.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` — expected: pass (station policy verify command; reconciled 2026-08-30 after policy drifted from this spec's original declaration).

**Results (2026-08-07):**
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` -- 197 passed (full Epic 4 suite, run together with Stories 4.1/4.3 in the same session).
- **Live verification (real, not faked):** `steward budget show` was run against this repo's REAL, checked-out state (no `.steward/budget.yaml` exists in this worktree prior to this session's tests, all of which use `tmp_path`-scoped monkeypatched roots — no real repo-root `.steward/budget.yaml` was created by this story's own test suite) -- output: `budget show: no ceiling has ever been declared`, exit 0, matching the real repo state.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** landed on `main` as `29720ea3e9` (2026-08-07, "herald: Story 4.2 -- idle backoff"); also `be4ecc879e` (2026-08-07, "steward: Story 4.2 — The declared ceiling is one command away"); also `48b2aed041` (2026-08-07, "doctor: Story 4.2 — persistent fleet-health surface"). Ledger row `4-2-the-declared-ceiling-is-one-command-away: done`.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-watch-poll-backoff-halt/tickets/story-idle-backoff-plan.md`, `src/shared/packages/pyforge-herald/src/pyforge/herald/watch.py`, `src/shared/packages/pyforge-herald/tests/test_watch.py`
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 4.2)

As the repo maintainer,
I want `steward budget show` to print the currently declared ceiling(s) in human and `--json` form,
So that I can check the doctrine without opening a YAML file by hand.

**Acceptance Criteria:**

**Given** a ceiling declared via Story 4.1
**When** `steward budget show` is run
**Then** it prints the ceiling in a human-readable form
**And** `steward budget show --json` prints the same data as machine-readable JSON

**Given** no ceiling has ever been declared
**When** `steward budget show` is run
**Then** it reports that clearly (not a crash, not a misleading zero)

---

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-17` (FR-17). Restored on the evidence of `archive-v6/epics.md` line 110, the archived FR Coverage Map (ruling (dq)): FR-17: Epic 4 (Budget) - Story 4.2 - ceiling display
