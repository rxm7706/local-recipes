---
title: '67.4: A currency check judges each deck''s structural drift from a clean clone'
type: feature
ticket: 4
created: '2026-11-28'
status: done
story: 67-4-a-currency-check-judges-each-deck-s-structural-drift-from-a-clean-clone
spec: spec-pyforge-herald
difficulty: 'hard'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # an advisory check that never gates a pull request; doctor judges it
surface:
  - 'scripts/deck_currency.py'
  - 'tests/scripts/test_deck_currency.py'
  - 'src/shared/packages/pyforge-herald/src/pyforge/herald/cli.py'
  - 'src/shared/packages/pyforge-herald/tests/**'
  - '_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/contract.md'
  - 'pixi.toml'
  - '.claude/skills/pyforge-herald/**'
  - 'docs/reference/skills-catalog.md'
  - 'docs/reference/bmad-estate-llms-full.md'
  - '_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-67-4-a-currency-check-judges-each-deck-s-structural-drift-from-a-clean-clone.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/archive-v6/epics.md
  - docs/dreams/pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/facts-ledger.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Nothing tells a deck that cites a retired verb from one whose story count moved, and herald's CLI imports third-party packages, so it cannot run where an operator-owned cloud routine runs.

**Approach:** One clone-pure script judges structural drift only and prints a JSON verdict; herald wraps it for the author, doctor's source runs it with `--root` (spec-pyforge-doctor:DOCTOR-CAP-101, doctor Epic 74), and the operator's routine runs it weekly.

Ledger key: `67-4-a-currency-check-judges-each-deck-s-structural-drift-from-a-clean-clone`. Type / Effort / Deps: feature / L / S-67.3, S-67.6. Flag: exempt: `detector-or-gate` (an advisory check that never gates a pull request; doctor judges it).

### Living CAP citations

- spec-pyforge-herald HERALD-CAP-66 (minted 2026-11-28).
- FR-16.3 ← HERALD-CAP-66.
- pyforge-herald:AD-24.

## Boundaries & Constraints

**Always:**
- Import only the standard library and PyYAML in the script.
- Keep `--root`, `--json`, the `verdict` and `findings` keys and the exit codes 0 and 2 stable: spec-pyforge-doctor:DOCTOR-CAP-101 runs the script with them.
- Read only tracked files; never run a station CLI from the check.
- Add `scripts/deck_currency.py` and `tests/scripts/test_deck_currency.py` to spec-pyforge-herald's `surface:` by a memlog decision and a re-render in this story, once they exist.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never let a volatile count change the verdict.
- Never make the check a pull-request gate or a `detectors-ci` failure.
- Never install a schedule from the repository.
- Never publish to the operator's claude.ai account; publishing is the operator's act (HERALD-CAP-47's rule).

## Acceptance Criteria

**Given** no check can tell a deck that names a retired verb from one whose story count moved, and herald's CLI cannot run from a clean clone
**When** `scripts/deck_currency.py --root <path> [--json]` (standard library and PyYAML only) compares each deck's and herald docs page's citations, rosters and verb lists, retired capabilities, history markers and recorded input hashes against the tree and the structural facts, and `herald deck currency` wraps it
**Then** with `--json` it prints one report, a `verdict` of `current` or `drifted` and `findings` that each name a deck, a surface and a line, exits 0 on either verdict and 2 when it cannot run (a `--root` that is not a readable tree among the causes), and runs from a blobless clone
**And** a fixture whose only change is a story count stays `current`, and the wrapper takes `--json` and `-j` and exits in herald's declared domain (`contract.md`)

</intent-contract>

## Verification

**Commands:**
- `pixi run -e pyforge-guild pytest tests/scripts/test_deck_currency.py -q` -- expected: exit 0
- `pixi run -e pyforge-herald pyforge-herald-test` -- expected: exit 0
- `git clone --no-local --filter=blob:none --upload-pack='git -c uploadpack.allowFilter=true upload-pack' "file://$PWD" "$TMPDIR/dc" && python "$TMPDIR/dc/scripts/deck_currency.py" --root "$TMPDIR/dc" --json` -- expected: exit 0 (a local `git clone --filter=blob:none .` hardlinks every object and is not blobless; over `file://` with the filter allowed, `git -C "$TMPDIR/dc" rev-list --objects --all --missing=print` lists missing `?` blobs)
- `python scripts/deck_currency.py --root /nonexistent --json` -- expected: exit 2

## Binding

- Dream: `docs/dreams/pyforge-herald.md`, the 2026-11-28 entry (herald's outputs state the present and stay current).
- Epic: Epic 67, Story 67.4. Ledger key `67-4-a-currency-check-judges-each-deck-s-structural-drift-from-a-clean-clone`, minted `backlog`; one pull request with steward Epic 152, doctor Epic 74, scribe Epic 40 and marshal Epic 132.

## Spec Change Log

- 2026-11-28: minted with the Epic 67 chain on the operator rulings of 2026-11-28.
- 2026-11-28: the wrapper lands (wave 3, lane L1): `herald deck currency [--deck SLUG ...] [--root PATH] [--json/-j/--format json]` runs `scripts/deck_currency.py` with herald's interpreter from the checkout at or above the working directory (`--root` defaulting to it) and exits with the script's own 0 or 2; a missing script or any other exit is a `HeraldError` (1), inside herald's closed set; `contract.md` carries the row.
- 2026-11-28: adversarial review fixes (review w4, round 1). `scripts/deck_currency.py`: a `deck-currency:ignore` or `ignore-start` region never covers a `history-marker` or `retired-cap` finding, and an `ignore-start` with no `ignore-end` is the new `unclosed-ignore` finding (its region exempts nothing; a lone `ignore-end` exempts nothing); a cited flag is judged against the cited station's own `contract.md` (the cited verb's row and its ancestors', the flags the contract names outside any verb row, and the common `--help`, `--version` and the kernel's `--json`/`--format`), never the union of every station's; an unknown `--deck` slug exits 2 naming it (and so does `herald deck currency`); a prose segment outside code markup (a paragraph, cell, `<div>`, SVG `<text>`, a Markdown line or cell) that begins with a station program and a verb-shaped word is judged as a command, a third-person or plural first word (`herald renders`) that the station's verbs do not name being running text; a `<br>` inside code, `→` and a quoted message's colon end a command; every `git` call runs with `core.fsmonitor` and `core.untrackedCache` off and no optional locks. The Verification clone command is the `file://` form above, run 2026-11-28: exit 0, 159354 blobs missing in the clone, verdict `current`.
- 2026-11-28: done. The branch was read by six independent adversarial reviewers; their findings were fixed in two rounds, each round verified by a separate reviewer, and every deck re-derived after the fixes.

## Criteria from v6 epics.md (Story 67.4)

As the operator, and doctor's advisory source,
I want one check that says whether each deck still matches the tree,
So that a stale deck is found the week it goes stale, and a count that moved is never mistaken for drift.

**Type:** feature • **Effort:** L • **Deps:** S-67.3, S-67.6 • **FR/AD:** spec-pyforge-herald HERALD-CAP-66 (minted 2026-11-28); FR-16.3 ← HERALD-CAP-66; pyforge-herald:AD-24
**Flag:** exempt: `detector-or-gate` (an advisory check that never gates a pull request; doctor judges it)
**Surface:** `scripts/deck_currency.py`, `tests/scripts/test_deck_currency.py`, `src/shared/packages/pyforge-herald/src/pyforge/herald/cli.py`, `src/shared/packages/pyforge-herald/tests/**`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/contract.md`, `pixi.toml` (the `deck-currency` Guild task), `.claude/skills/pyforge-herald/**`, `docs/reference/skills-catalog.md`, `docs/reference/bmad-estate-llms-full.md`
**Spec:** `planning-artifacts/specs/spec-67-4-a-currency-check-judges-each-deck-s-structural-drift-from-a-clean-clone.md`
**Given** no check can tell a deck that names a retired verb from one whose story count moved, and herald's CLI cannot run from a clean clone
**When** `scripts/deck_currency.py --root <path> [--json]` (standard library and PyYAML only) compares each deck's and herald docs page's citations, rosters and verb lists, retired capabilities, history markers and recorded input hashes against the tree and the structural facts, and `herald deck currency` wraps it
**Then** with `--json` it prints one report, a `verdict` of `current` or `drifted` and `findings` that each name a deck, a surface and a line, exits 0 on either verdict and 2 when it cannot run (a `--root` that is not a readable tree among the causes), and runs from a blobless clone
**And** a fixture whose only change is a story count stays `current`, and the wrapper takes `--json` and `-j` and exits in herald's declared domain (`contract.md`)
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by herald Story 75.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `HERALD-REQ-56` (FR-16.3). Restored on the evidence of `archive-v6/epics.md` line 3218, the archived Story's `**FR/AD:**` field, which reads: spec-pyforge-herald CAP-66 (minted 2026-11-28); FR-16.3 ← CAP-66; pyforge-herald:AD-24
