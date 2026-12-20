---
title: "110.1: the front door names the environment a roster station runs in sits behind a kill switch"
type: feature
ticket: 1
created: '2026-10-26'
status: done
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: true
flag:
  key: pyforge.marshal.front_door_environment
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "an uninstalled roster station token reads `unknown station`, as before spec-pyforge-core CAP-11"
  cleanup: "90 days after ON in every environment (Q4): 2027-01-24, Story 110.38"
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md
  - docs/reference/story-spec-flag-block.md
  - docs/governance/flag-inventory/pyforge-marshal.md
  - src/platform/config/flags.json
  - src/platform/config/flag-overlays.json
---

<intent-contract>

## Intent

**Problem:** `spec-pyforge-core` CORE-CAP-11 (the front door names the environment a roster station runs in) was minted before the rule date of 2026-09-28 and reaches a user at runtime through `pyforge.core.dispatch.dispatch_argv`: the `station is not installed in this environment` refusal. Doctor's flag inventory (`docs/governance/flag-inventory/pyforge-marshal.md`) does not read it as `runtime`: no landed citing story's `Surface:` names the entry point it is reached through, so it sits outside the population R1 measured. It is a pre-rule runtime capability all the same, so it takes the same kill switch (recorded on the Guild Spec's memlog, 2026-10-26). The operator ruled on 2026-09-28 that every capability sits behind a flag, with one retrofit flag per capability defaulting ON (Q6), and on 2026-10-26 approved the retrofit sheet as recommended (R1–R8): this row is a behaviour switch.

**Approach:**
- The key `pyforge.marshal.front_door_environment` joins the one tree ON in every environment, with the five flagd metadata fields (steward Story 76.2); the clock runs from 2026-10-26 and Story 110.38 owns its retirement on 2027-01-24.
- Read site: `pyforge.core.dispatch.dispatch_argv`: the `station is not installed in this environment` refusal. With the key OFF: an uninstalled roster station token reads `unknown station`, as before spec-pyforge-core CORE-CAP-11.
- The fallback is the capability's pre-rule behaviour, read at one helper the test exercises in both states.

Ledger key: `110-1-the-front-door-names-the-environment-a-roster-station-runs-in-sits-behind-a-kill-switch`.
Type / Effort / Deps: feature / XS / none.

### Living CAP citations

- **`spec-pyforge-core` CORE-CAP-11** — the capability this switch retrofits; the inventory joins this story's flag to it through this line.
- **`spec-feature-flag-governance` FTFLAG-CAP-7** — the retrofit; Q3 (a flag-off verb stays listed and refuses with the usage code), Q4 (the 90-day clock), Q6 (one flag per CAP); rulings R1–R3 of 2026-10-26.

## Acceptance Criteria

- **AC1 — The key.** `pyforge.marshal.front_door_environment` is in `src/platform/config/flags.json` (`defaultVariant: on`) and in every environment of `flag-overlays.json` (`on`), with `owner`, `story`, `created` 2026-10-26, `on_everywhere` 2026-10-26 and `cleanup_by` 2027-01-24; `_SHIPPED_CLOCKS`, `per_environment` and `_SHIPPED_BOOLEANS` carry it.
- **AC2 — ON.** The key is read at `pyforge.core.dispatch.dispatch_argv`: the `station is not installed in this environment` refusal, spelled literally, through `pyforge.core.flags` (or `django_pyforge.flags` on the host); ON keeps today's behaviour byte-identical.
- **AC3 — OFF.** an uninstalled roster station token reads `unknown station`, as before spec-pyforge-core CORE-CAP-11.
- **AC4 — Both states.** One test runs the key ON and OFF (`src/shared/packages/pyforge-marshal/tests/unit/test_retrofit_flags.py`).
- **AC5 — The domain.** The station's frozen exit-code domain is unchanged: a refusal is the usage code 2.

## Boundaries & Constraints

**Always:**
- Read the key only through `pyforge.core.flags` or `django_pyforge.flags`; spell it literally at the read site.

**Never:**
- Never mint a new exit code; never read a second tree or an environment variable as the flag; never re-open the defect the capability closed.

</intent-contract>

## Binding

- Parent capability: `spec-pyforge-core` CORE-CAP-11.

Parent: `spec-pyforge-core` CORE-CAP-11

- Dream: `docs/dreams/pyforge-marshal.md` § *Realization log*, the 2026-10-26 (every pre-rule runtime capability sits behind a kill switch) entry.
- Epic: Epic 110, minted with this story.
- Ledger key: `110-1-the-front-door-names-the-environment-a-roster-station-runs-in-sits-behind-a-kill-switch`.
- Deps: none.
- Surface: `marshal-policy.toml` `[epic_surfaces]."110"`.
- Minted 2026-10-26 in one chain commit; built in the same PR (the MARSHL-CAP-7 retrofit effort: marshal Epic 110, steward Epic 114, atlas Epic 42, scribe Epic 29, doctor Epic 51).

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (the station's `verify_commands`).

**Run before the push:**
- Two-state flag coverage (the testing kit's `flag_states`): `src/shared/packages/pyforge-marshal/tests/unit/test_retrofit_flags.py` — `@flag_states("pyforge.marshal.front_door_environment")`, `test_pyforge_marshal_front_door_environment`.
- `pixi run --frozen -e pyforge-guild flag-gate-check` — expected: exit 0.
- `pixi run --frozen -e pyforge-guild flag-inventory` — expected: exit 0; the row names this story's key.

## Auto Run Result

Status: done

Summary: built and reviewed in the MARSHL-CAP-7 retrofit PR (2026-10-26).

## Spec Change Log

- 2026-10-26: minted from the station Dream's entry of 2026-10-26 at the operator's approval of the MARSHL-CAP-7 retrofit sheet (R1–R8).

## Review Triage Log

- (none yet)

## Criteria from v6 epics.md (Story 110.1)

As the operator who can turn any capability off without a redeploy,
I want spec-pyforge-core CORE-CAP-11 (the front door names the environment a roster station runs in) behind one flag that defaults ON,
So that the capability keeps today's behaviour until the switch is turned, and turning it reads as an uninstalled roster station token reads `unknown station`, as before spec-pyforge-core CORE-CAP-11.

**Type:** feature • **Effort:** XS • **Deps:** — • **FR/AD:** spec-pyforge-core CORE-CAP-11 (minted before the rule date; the flag inventory's runtime row); the Guild flag rule's retrofit (spec-feature-flag-governance, Q3, Q4, Q6; operator rulings R1–R3 of 2026-10-26)
**Flag:** `pyforge.marshal.front_door_environment` (default ON in dev, staging and production: a kill switch; a behaviour switch)
**Surface:** `src/platform/config/flags.json`, `src/platform/config/flag-overlays.json`, `src/shared/packages/pyforge-marshal/tests/unit/test_retrofit_flags.py`, `src/shared/packages/pyforge-core/tests/unit/test_flags.py`, `src/platform/tests/test_openfeature_file_flags.py`, `docs/governance/flag-inventory/pyforge-marshal.md` (regenerated)
**Spec:** `planning-artifacts/specs/spec-110-1-the-front-door-names-the-environment-a-roster-station-runs-in-sits-behind-a-kill-switch.md`
**Given** the capability reaches a user through `pyforge.core.dispatch.dispatch_argv`: the `station is not installed in this environment` refusal though the inventory's join does not read it as `runtime` (outside R1's measured population)
**When** the retrofit lands
**Then** `pyforge.marshal.front_door_environment` is in the tree ON everywhere with its owner, story, created, `on_everywhere` and `cleanup_by` metadata; the key is read at `pyforge.core.dispatch.dispatch_argv`: the `station is not installed in this environment` refusal through `pyforge.core.flags`; OFF: an uninstalled roster station token reads `unknown station`, as before spec-pyforge-core CORE-CAP-11
**And** one test runs both states; the station's exit-code domain is unchanged (a refusal is the usage code 2, never a new code)
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `CORE-CAP-11`. Restored: `CORE-CAP-11` from `archive-v6/epics.md` line 10544 (Story 110.1's `**FR/AD:**` line: `spec-pyforge-core CAP-11`).
