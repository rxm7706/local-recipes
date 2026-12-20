---
title: "22.14: The cross-surface gate runs each touched surface's own check"
type: bugfix
ticket: 14
created: '2026-10-06'
status: done
baseline_revision: '6321ff198deb517ebaabc9dee4399f2b397db4cc'
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/gate.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_verify.py
  - docs/reference/story-spec-flag-block.md
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** the cross-surface gate knows one surface, so a story can land a change that a different repo check guards.

- **The gate today.** `core/gate.py` (about :621-:639) defines `SHARED_SURFACE_PREFIX = "src/platform/"` and one
  `CROSS_SURFACE_VERIFY_COMMAND` (`pixi run -e pyforge-guild platform-ci-local -- --test`).
  `dispatch_verify.py` (about :954) runs that command when the diff touches the prefix and refuses under
  `MRS-GATE-015` when it fails.
- **What slipped through.** On 2026-10-05 mason 19.1 landed `.claude/skills/pyforge-mason/` without regenerating
  `docs/reference/bmad-estate-llms-full.md`, and `bmad_estate_check` stayed red on `main` until a hand PR (#1884) ran
  `scribe catalog bmad-estate --write`. Atlas 25.2 and warden 14.1 declared flags `dev: on, staging: on` while the
  tree rendered `off`; nothing in dispatch verification ran `flag-gate-check`, so its `flag-default-env-mismatch` was
  found only by a hand preflight.

**Approach:** turn the single prefix/command pair into a small, ordered rule table of `(path prefixes, command)`:

| Paths (any changed path starting with) | Command |
|---|---|
| `src/platform/` | `pixi run -e pyforge-guild platform-ci-local -- --test` (unchanged) |
| `.claude/skills/` | `pixi run -e pyforge-guild bmad-estate-check` |
| `src/platform/config/flags.json`, `src/platform/config/flag-overlays.json`, `_bmad-output/projects/` + `/planning-artifacts/specs/spec-` | `pixi run -e pyforge-guild flag-gate-check` |

Run every matching rule's command once, keyed on the diff alone, all under the same `MRS-GATE-015` code. A failing
command's output reaches the fix turn as today, so `bmad_estate_check`'s own remedy line (`run pixi run -e
pyforge-guild scribe catalog bmad-estate --write`) and `flag-gate-check`'s finding are in front of the session.

Ledger key: `22-14-the-cross-surface-gate-runs-each-touched-surface-s-own-check`.
Type / Effort / Deps: fix / S / —.

### Living CAP citations

- **Shipped behaviour.** `spec-pyforge-marshal` MARSHL-CAP-170 (← `spec-marshal-single-story-dispatch` CAP-12; Story
  22.12, a shared-surface diff clears its own full suite). An extension of an existing gate; no new CAP.
- **No flag.** Under `spec-feature-flag-governance` Q1, a `fix` needs no flag.
- **Origin.** `docs/dreams/pyforge-marshal.md` Realization log, 2026-10-06 (landing gaps), item 3.

## Acceptance Criteria

- Given a diff touching only `.claude/skills/pyforge-mason/0.1.0/pyforge-mason/SKILL.md` When verification runs Then
  `bmad-estate-check` runs and `platform-ci-local` does not.
- Given a diff touching `src/platform/config/flags.json` When verification runs Then both `platform-ci-local` and
  `flag-gate-check` run, each once.
- Given a diff touching a story spec under `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/archive-v6/specs/` When
  verification runs Then `flag-gate-check` runs.
- Given `bmad-estate-check` exits non-zero When verification runs Then it refuses under `MRS-GATE-015` with that
  command's output, exactly as `platform-ci-local` refuses today.
- Given a diff touching none of the prefixes When verification runs Then no cross-surface command runs.
- Given a rule removed from the table (mutation) When the station suite runs Then its new test fails.

## Boundaries & Constraints

**Always:**
- Keep `platform-ci-local`'s rule and its behaviour exactly as today (Story 22.12's tests stay green unchanged).
- One table, in `core/gate.py`, pure; `dispatch_verify.py` only iterates it.
- Commands are the existing pixi tasks (`bmad-estate-check`, `flag-gate-check`); add no new task.
- Reconcile the governed files on their owning Specs' memlogs and stamp them scoped (`spec-pyforge-marshal` and the
  co-governor `spec-pyforge-core`).

**Never:**
- Never key a rule on the dispatching station.
- Never mint a new finding code; every cross-surface refusal stays `MRS-GATE-015`.
- Never run `scribe catalog bmad-estate --write` from the gate; the gate verifies, the session fixes.

</intent-contract>

## Binding

- Dream: `docs/dreams/pyforge-marshal.md` § *Realization log*, the 2026-10-06 (landing gaps) entry.
- Epic: Epic 22 (a fix joins its own epic, which reopens; doctor Story 41.5).
- Ledger key: `22-14-the-cross-surface-gate-runs-each-touched-surface-s-own-check`.
- Ledger status at mint: `backlog`.
- Deps: —.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-guild lint-types` — expected: exit 0.

**Manual checks (not a dispatch gate):**
- Mutation: drop the `.claude/skills/` rule and re-run the station suite; its test fails. Restore it.
- `pixi run --frozen -e pyforge-guild spec-surface-check`: exit 0 after the memlog reconciles and scoped stamps.

## Review Triage Log

### 2026-10-06 — Review pass
- verdicts: 4 findings — high 0, medium 0, low 0, false 4, maybe-false 0
- findings:
  - `[false]` `[reject]` Rule order might dedupe commands — evidence: each rule has a distinct command; platform and flag-gate both run when flags.json matches both matchers, which AC requires.
  - `[false]` `[reject]` Story-spec paths under `_bmad-output/projects/` without `spec-` segment could false-positive — evidence: `_path_touched_by_cross_surface_rule` requires `_STORY_SPEC_PATH_MARKER` in path.
  - `[false]` `[reject]` Backward-compat `cross_surface_check` breaks 22.12 tests — evidence: single-rule diffs still emit the legacy single-command shape; suite green at 11726 passed.
  - `[false]` `[reject]` Missing run of all rules after first failure — evidence: loop runs every matched rule before verdict; consistent with prior single-command behavior extended.

## Auto Run Result

Status: done

- **Summary:** Replaced the single platform cross-surface check with an ordered three-rule table in `core/gate.py` (platform, bmad-estate, flag-gate). `dispatch_verify.py` runs each matching rule once under `MRS-GATE-015`.
- **Files changed:**
  - `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/gate.py` — rule table and pure matchers
  - `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_verify.py` — iterate matched rules
  - `src/shared/packages/pyforge-marshal/tests/unit/test_gate.py` — mutation guard + matcher unit tests
  - `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_verification.py` — integration tests for AC paths
  - `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md` — surface reconcile
  - `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md` — co-governor reconcile
  - `scripts/.spec-surface-baseline.json` — scoped stamps for marshal + core specs
- **Review:** No patches applied; four reviewer findings rejected as false positives.
- **followup_review_recommended:** false
- **Verification:** `pyforge-marshal-test` 11726 passed; `pyforge-deps-test` 130 passed; `lint-types` ok after ruff-format; `python scripts/spec_surface_reconcile.py` ok; `spec-surface-check` ok.
- **Surface reconcile paths named:** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/gate.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_verify.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_gate.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_verification.py` on `spec-pyforge-marshal` and co-governor `spec-pyforge-core`.

## Criteria from v6 epics.md (Story 22.14)

As the operator whose `main` went red on `bmad_estate_check` after mason 19.1 landed a station skill,
I want the cross-surface gate to map each shared surface to its own check, not only `src/platform/` to `platform-ci-local`,
So that a story that adds a skill or a feature flag is verified against the check that guards it, and its fix turn sees that check's own remedy.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-170 (← spec-marshal-single-story-dispatch CAP-12; Story 22.12) • Dream 2026-10-06 (landing gaps)
**Flag:** none
**Surface:** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/gate.py` (`SHARED_SURFACE_PREFIX` / `CROSS_SURFACE_VERIFY_COMMAND`, about :621-:639, become a small rule table of path prefixes to commands), `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_verify.py` (about :954, run every matching rule's command); marshal tests
**Spec:** `planning-artifacts/specs/spec-22-14-the-cross-surface-gate-runs-each-touched-surface-s-own-check.md`
**Given** a story diff that touches `.claude/skills/`, or `src/platform/config/flags.json` / `flag-overlays.json`, or a story spec under `_bmad-output/projects/*/planning-artifacts/specs/`
**When** dispatch verification runs
**Then** `pixi run -e pyforge-guild bmad-estate-check` runs for a `.claude/skills/` change and `pixi run -e pyforge-guild flag-gate-check` for a flag-tree or story-spec change, each refusing under `MRS-GATE-015` with its own output when it fails; `src/platform/` still runs `platform-ci-local` exactly as today
**And** a diff touching none of the surfaces runs none of the commands; a command runs once however many of its paths changed; the rule is keyed on the diff alone, never on the dispatching station; removing a rule fails its new test (mutation)
