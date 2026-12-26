---
story: 25-2-bmad-loops-repo-skills-match-the-installed-package
epic: 25
status: done
completion_path: not-loop-native
date: 2026-08-22
type: chore
ticket: 2
---
# Story 25.2 — bmad-loop's repo skills match the installed package

Hand-driven (bmad-agent-dev path, operator-verified). Contract: spec-bmad-611-era-alignment CAP-2.

Provenance verified before refresh: the repo copies were pristine 0.8.1 installs
(single history commit, W2 adoption 8f2da76d39, never hand-edited), so package
canon was taken verbatim — no local customization existed to preserve. The extra
`bmad-loop-setup/scripts/` (cleanup-legacy/merge-config/merge-help-csv) was
0.8.1's config-writing behavior removed upstream (#258: the installer owns
BMAD config); deleted with it.

Result: module_version 0.8.1 -> 0.11.0, 10 files +398/-1075. Verification:
`bmad-loop validate` 8/8 homes zero warnings post-refresh; retired-ID guard +
bmad-artifacts integrity meta tests green (`.claude/skills/**` is outside the
guard's include-list by design — skills carry their own names).

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (this station's own verify suite; backfilled generically, no per-story claim).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — expected: pass (this station's own verify suite; backfilled generically, no per-story claim).

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no
run record survived in this tracked spec. **Summary:** landed on `main` as `618837f0d8` (2026-08-22, "Merge pull
request #609 from rxm7706/marshal/25-2-bmad-loop-skill-refresh"). Ledger row
`25-2-bmad-loops-repo-skills-match-the-installed-package: done`. **Verification:** the station's `verify_commands` ran
in the landing session; the durable record here is git only — see the landing commit(s) above. **Follow-up review
recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria (Story 25.2)

**Type:** chore • **Effort:** XS • **Deps:** — • **FR/AD:** spec-bmad-611-era-alignment CAP-2
**Surface:** `.claude/skills/bmad-loop-{setup,resolve,sweep}`
**Given** the package canon in `bmad_loop/data/skills/` (today 217/134/7 diff lines stale)
**Then** a diff-reviewed refresh lands and `bmad-loop validate` stays clean across all 8
loop homes.

## Covers

The entry covers `MARSHL-CAP-34`.
