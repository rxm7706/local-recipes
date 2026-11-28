---
title: '67.4: A currency check judges each deck''s structural drift from a clean clone'
type: 'feature'
created: '2026-11-28'
status: 'in-review'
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
  - _bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/SPEC.md
  - _bmad-output/projects/pyforge-herald/planning-artifacts/epics.md
  - docs/dreams/pyforge-herald.md
  - _bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/facts-ledger.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Nothing tells a deck that cites a retired verb from one whose story count moved, and herald's CLI imports third-party packages, so it cannot run where an operator-owned cloud routine runs.

**Approach:** One clone-pure script judges structural drift only and prints a JSON verdict; herald wraps it for the author, doctor's source runs it with `--root` (spec-pyforge-doctor:CAP-101, doctor Epic 74), and the operator's routine runs it weekly.

Ledger key: `67-4-a-currency-check-judges-each-deck-s-structural-drift-from-a-clean-clone`. Type / Effort / Deps: feature / L / S-67.3, S-67.6. Flag: exempt: `detector-or-gate` (an advisory check that never gates a pull request; doctor judges it).

### Living CAP citations

- spec-pyforge-herald CAP-66 (minted 2026-11-28).
- FR-16.3 ← CAP-66.
- pyforge-herald:AD-24.

## Boundaries & Constraints

**Always:**
- Import only the standard library and PyYAML in the script.
- Keep `--root`, `--json`, the `verdict` and `findings` keys and the exit codes 0 and 2 stable: spec-pyforge-doctor:CAP-101 runs the script with them.
- Read only tracked files; never run a station CLI from the check.
- Add `scripts/deck_currency.py` and `tests/scripts/test_deck_currency.py` to spec-pyforge-herald's `surface:` by a memlog decision and a re-render in this story, once they exist.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never let a volatile count change the verdict.
- Never make the check a pull-request gate or a `detectors-ci` failure.
- Never install a schedule from the repository.
- Never publish to the operator's claude.ai account; publishing is the operator's act (CAP-47's rule).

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
- `git clone --filter=blob:none . "$TMPDIR/dc" && python "$TMPDIR/dc/scripts/deck_currency.py" --root "$TMPDIR/dc" --json` -- expected: exit 0
- `python scripts/deck_currency.py --root /nonexistent --json` -- expected: exit 2

## Binding

- Dream: `docs/dreams/pyforge-herald.md`, the 2026-11-28 entry (herald's outputs state the present and stay current).
- Epic: Epic 67, Story 67.4. Ledger key `67-4-a-currency-check-judges-each-deck-s-structural-drift-from-a-clean-clone`, minted `backlog`; one pull request with steward Epic 152, doctor Epic 74, scribe Epic 40 and marshal Epic 132.

## Spec Change Log

- 2026-11-28: minted with the Epic 67 chain on the operator rulings of 2026-11-28.
- 2026-11-28: the wrapper lands (wave 3, lane L1): `herald deck currency [--deck SLUG ...] [--root PATH] [--json/-j/--format json]` runs `scripts/deck_currency.py` with herald's interpreter from the checkout at or above the working directory (`--root` defaulting to it) and exits with the script's own 0 or 2; a missing script or any other exit is a `HeraldError` (1), inside herald's closed set; `contract.md` carries the row.
