---
title: "110.13: Supervisor finalizes when the harness cannot run shell sits behind a kill switch"
type: feature
ticket: 13
created: '2026-10-26'
status: done
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: true
flag:
  key: pyforge.marshal.supervisor_shell_finalize
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "the supervisor leaves a shell-less session's leftover for the operator (`MRS-DISP-036`), as before"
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

**Problem:** `spec-pyforge-marshal` MARSHL-CAP-141 (Supervisor finalizes when the harness cannot run shell) was minted before the rule date of 2026-09-28 and reaches a user at runtime through `dispatch_supervisor/__main__.py`: the `supervisor_should_finalize_harness_work` decision. Doctor's flag inventory (`docs/governance/flag-inventory/pyforge-marshal.md`) lists it as a `runtime` row with no flag. The operator ruled on 2026-09-28 that every capability sits behind a flag, with one retrofit flag per capability defaulting ON (Q6), and on 2026-10-26 approved the retrofit sheet as recommended (R1–R8): this row is a behaviour switch.

**Approach:**
- The key `pyforge.marshal.supervisor_shell_finalize` joins the one tree ON in every environment, with the five flagd metadata fields (steward Story 76.2); the clock runs from 2026-10-26 and Story 110.38 owns its retirement on 2027-01-24.
- Read site: `dispatch_supervisor/__main__.py`: the `supervisor_should_finalize_harness_work` decision. With the key OFF: the supervisor leaves a shell-less session's leftover for the operator (`MRS-DISP-036`), as before.
- The fallback is the capability's pre-rule behaviour, read at one helper the test exercises in both states.

Ledger key: `110-13-supervisor-finalizes-when-the-harness-cannot-run-shell-sits-behind-a-kill-switch`.
Type / Effort / Deps: feature / XS / none.

### Living CAP citations

- **`spec-pyforge-marshal` MARSHL-CAP-141** — the capability this switch retrofits; the inventory joins this story's flag to it through this line.
- **`spec-feature-flag-governance` FTFLAG-CAP-7** — the retrofit; Q3 (a flag-off verb stays listed and refuses with the usage code), Q4 (the 90-day clock), Q6 (one flag per CAP); rulings R1–R3 of 2026-10-26.

## Acceptance Criteria

- **AC1 — The key.** `pyforge.marshal.supervisor_shell_finalize` is in `src/platform/config/flags.json` (`defaultVariant: on`) and in every environment of `flag-overlays.json` (`on`), with `owner`, `story`, `created` 2026-10-26, `on_everywhere` 2026-10-26 and `cleanup_by` 2027-01-24; `_SHIPPED_CLOCKS`, `per_environment` and `_SHIPPED_BOOLEANS` carry it.
- **AC2 — ON.** The key is read at `dispatch_supervisor/__main__.py`: the `supervisor_should_finalize_harness_work` decision, spelled literally, through `pyforge.core.flags` (or `django_pyforge.flags` on the host); ON keeps today's behaviour byte-identical.
- **AC3 — OFF.** the supervisor leaves a shell-less session's leftover for the operator (`MRS-DISP-036`), as before.
- **AC4 — Both states.** One test runs the key ON and OFF (`src/shared/packages/pyforge-marshal/tests/unit/test_retrofit_flags.py`).
- **AC5 — The domain.** The station's frozen exit-code domain is unchanged: a refusal is the usage code 2.

## Boundaries & Constraints

**Always:**
- Read the key only through `pyforge.core.flags` or `django_pyforge.flags`; spell it literally at the read site.

**Never:**
- Never mint a new exit code; never read a second tree or an environment variable as the flag; never re-open the defect the capability closed.

</intent-contract>

## Binding

- Parent capability: `spec-pyforge-marshal` MARSHL-CAP-141.

Parent: `spec-pyforge-marshal` MARSHL-CAP-141

- Dream: `docs/dreams/pyforge-marshal.md` § *Realization log*, the 2026-10-26 (every pre-rule runtime capability sits behind a kill switch) entry.
- Epic: Epic 110, minted with this story.
- Ledger key: `110-13-supervisor-finalizes-when-the-harness-cannot-run-shell-sits-behind-a-kill-switch`.
- Deps: none.
- Surface: `marshal-policy.toml` `[epic_surfaces]."110"`.
- Minted 2026-10-26 in one chain commit; built in the same PR (the MARSHL-CAP-7 retrofit effort: marshal Epic 110, steward Epic 114, atlas Epic 42, scribe Epic 29, doctor Epic 51).

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (the station's `verify_commands`).

**Run before the push:**
- Two-state flag coverage (the testing kit's `flag_states`): `src/shared/packages/pyforge-marshal/tests/unit/test_retrofit_flags.py` — `@flag_states("pyforge.marshal.supervisor_shell_finalize")`, `test_pyforge_marshal_supervisor_shell_finalize`.
- The fallback through its real call site, both states: `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_supervisor_finalize.py` — `@flag_states("pyforge.marshal.supervisor_shell_finalize")`.
- `pixi run --frozen -e pyforge-guild flag-gate-check` — expected: exit 0.
- `pixi run --frozen -e pyforge-guild flag-inventory` — expected: exit 0; the row names this story's key.

## Auto Run Result

Status: done

Summary: built and reviewed in the MARSHL-CAP-7 retrofit PR (2026-10-26).

## Spec Change Log

- 2026-10-26: minted from the station Dream's entry of 2026-10-26 at the operator's approval of the MARSHL-CAP-7 retrofit sheet (R1–R8).

## Review Triage Log

- (none yet)

## Criteria from v6 epics.md (Story 110.13)

As the operator who can turn any capability off without a redeploy,
I want spec-pyforge-marshal MARSHL-CAP-141 (Supervisor finalizes when the harness cannot run shell) behind one flag that defaults ON,
So that the capability keeps today's behaviour until the switch is turned, and turning it reads as the supervisor leaves a shell-less session's leftover for the operator (`MRS-DISP-036`), as before.

**Type:** feature • **Effort:** XS • **Deps:** — • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-141 (minted before the rule date; the flag inventory's runtime row); the Guild flag rule's retrofit (spec-feature-flag-governance, Q3, Q4, Q6; operator rulings R1–R3 of 2026-10-26)
**Flag:** `pyforge.marshal.supervisor_shell_finalize` (default ON in dev, staging and production: a kill switch; a behaviour switch)
**Surface:** `src/platform/config/flags.json`, `src/platform/config/flag-overlays.json`, `src/shared/packages/pyforge-marshal/tests/unit/test_retrofit_flags.py`, `src/shared/packages/pyforge-core/tests/unit/test_flags.py`, `src/platform/tests/test_openfeature_file_flags.py`, `docs/governance/flag-inventory/pyforge-marshal.md` (regenerated)
**Spec:** `planning-artifacts/specs/spec-110-13-supervisor-finalizes-when-the-harness-cannot-run-shell-sits-behind-a-kill-switch.md`
**Given** the capability reaches a user through `dispatch_supervisor/__main__.py`: the `supervisor_should_finalize_harness_work` decision and the inventory lists it with no flag
**When** the retrofit lands
**Then** `pyforge.marshal.supervisor_shell_finalize` is in the tree ON everywhere with its owner, story, created, `on_everywhere` and `cleanup_by` metadata; the key is read at `dispatch_supervisor/__main__.py`: the `supervisor_should_finalize_harness_work` decision through `pyforge.core.flags`; OFF: the supervisor leaves a shell-less session's leftover for the operator (`MRS-DISP-036`), as before
**And** one test runs both states; the station's exit-code domain is unchanged (a refusal is the usage code 2, never a new code)
**Status:** done
