---
title: "114.8: One client, carrying identity sits behind a kill switch"
type: feature
ticket: 8
created: '2026-10-26'
status: done
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: true
flag:
  key: pyforge.steward.station_client_identity
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "the shared client refuses to make a station call; no portal falls back to a raw HTTP request"
  cleanup: "90 days after ON in every environment (Q4): 2027-01-24, Story 114.9"
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md
  - docs/reference/story-spec-flag-block.md
  - docs/governance/flag-inventory/pyforge-steward.md
  - src/platform/config/flags.json
  - src/platform/config/flag-overlays.json
---

<intent-contract>

## Intent

**Problem:** `spec-pyforge-unifying-strategy` UNIFY-CAP-6 (One client, carrying identity) was minted before the rule date of 2026-09-28 and reaches a user at runtime through `django_pyforge.station_client.StationHttpClient`, read through `django_pyforge.flags.evaluate_boolean`. Doctor's flag inventory (`docs/governance/flag-inventory/pyforge-steward.md`) does not read it as `runtime`: no landed citing story's `Surface:` names the entry point it is reached through, so it sits outside the population R1 measured. It is a pre-rule runtime capability all the same, so it takes the same kill switch (recorded on the Guild Spec's memlog, 2026-10-26). The operator ruled on 2026-09-28 that every capability sits behind a flag, with one retrofit flag per capability defaulting ON (Q6), and on 2026-10-26 approved the retrofit sheet as recommended (R1–R8): this row is an invariant switch.

**Approach:**
- The key `pyforge.steward.station_client_identity` joins the one tree ON in every environment, with the five flagd metadata fields (steward Story 76.2); the clock runs from 2026-10-26 and Story 114.9 owns its retirement on 2027-01-24.
- Read site: `django_pyforge.station_client.StationHttpClient`, read through `django_pyforge.flags.evaluate_boolean`. With the key OFF: the shared client refuses to make a station call; no portal falls back to a raw HTTP request.
- The verb stays listed in `--help` marked disabled and refuses with the station's usage code (Q3); no new exit code.

Ledger key: `114-8-one-client-carrying-identity-sits-behind-a-kill-switch`.
Type / Effort / Deps: feature / XS / none.

### Living CAP citations

- **`spec-pyforge-unifying-strategy` UNIFY-CAP-6** — the capability this switch retrofits; the inventory joins this story's flag to it through this line.
- **`spec-feature-flag-governance` FTFLAG-CAP-7** — the retrofit; Q3 (a flag-off verb stays listed and refuses with the usage code), Q4 (the 90-day clock), Q6 (one flag per CAP); rulings R1–R3 of 2026-10-26.

## Acceptance Criteria

- **AC1 — The key.** `pyforge.steward.station_client_identity` is in `src/platform/config/flags.json` (`defaultVariant: on`) and in every environment of `flag-overlays.json` (`on`), with `owner`, `story`, `created` 2026-10-26, `on_everywhere` 2026-10-26 and `cleanup_by` 2027-01-24; `_SHIPPED_CLOCKS`, `per_environment` and `_SHIPPED_BOOLEANS` carry it.
- **AC2 — ON.** The key is read at `django_pyforge.station_client.StationHttpClient`, read through `django_pyforge.flags.evaluate_boolean`, spelled literally, through `pyforge.core.flags` (or `django_pyforge.flags` on the host); ON keeps today's behaviour byte-identical.
- **AC3 — OFF.** the shared client refuses to make a station call; no portal falls back to a raw HTTP request.
- **AC4 — Both states.** One test file runs the key ON and OFF through two flagd trees, one `"on"` and one `"off"` (`src/platform/tests/test_retrofit_station_client_flag.py`; the read site is on the host, so the test lives with the host's suite).
- **AC5 — The domain.** No exit code changes: OFF raises the client's existing `StationClientError`, naming the flag.

## Boundaries & Constraints

**Always:**
- Read the key only through `pyforge.core.flags` or `django_pyforge.flags`; spell it literally at the read site.

**Never:**
- Never mint a new exit code; never read a second tree or an environment variable as the flag; never re-open the defect the capability closed.

</intent-contract>

## Binding

- Parent capability: `spec-pyforge-unifying-strategy` UNIFY-CAP-6.

Parent: `spec-pyforge-unifying-strategy` UNIFY-CAP-6

- Dream: `docs/dreams/pyforge-steward.md` § *Realization log*, the 2026-10-26 (every pre-rule runtime capability sits behind a kill switch) entry.
- Epic: Epic 114, minted with this story.
- Ledger key: `114-8-one-client-carrying-identity-sits-behind-a-kill-switch`.
- Deps: none.
- Surface: `marshal-policy.toml` `[epic_surfaces]."114"`.
- Minted 2026-10-26 in one chain commit; built in the same PR (the STEWRD-CAP-7 retrofit effort: marshal Epic 110, steward Epic 114, atlas Epic 42, scribe Epic 29, doctor Epic 51).

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` — expected: pass (the station's `verify_commands`).
- `pixi run -e pyforge-guild platform-ci-local -- --test` — expected: pass (the host's suite, which carries the two-state test).

**Run before the push:**
- Two-state flag coverage (two flagd trees, one `"on"` and one `"off"`): `src/platform/tests/test_retrofit_station_client_flag.py` — `test_on_builds_the_identity_carrying_client`, `test_off_refuses_every_station_call_naming_the_flag`.
- `pixi run --frozen -e pyforge-guild flag-gate-check` — expected: exit 0.
- `pixi run --frozen -e pyforge-guild flag-inventory` — expected: exit 0; the row names this story's key.

## Auto Run Result

Status: done

Summary: built and reviewed in the STEWRD-CAP-7 retrofit PR (2026-10-26).

## Spec Change Log

- 2026-10-26: minted from the station Dream's entry of 2026-10-26 at the operator's approval of the STEWRD-CAP-7 retrofit sheet (R1–R8).

## Review Triage Log

- (none yet)

## Criteria from v6 epics.md (Story 114.8)

As the operator who can turn any capability off without a redeploy,
I want spec-pyforge-unifying-strategy UNIFY-CAP-6 (One client, carrying identity) behind one flag that defaults ON,
So that the capability keeps today's behaviour until the switch is turned, and turning it reads as the shared client refuses to make a station call; no portal falls back to a raw HTTP request.

**Type:** feature • **Effort:** XS • **Deps:** — • **FR/AD:** spec-pyforge-unifying-strategy UNIFY-CAP-6 (minted before the rule date; the flag inventory's runtime row); the Guild flag rule's retrofit (spec-feature-flag-governance, Q3, Q4, Q6; operator rulings R1–R3 of 2026-10-26)
**Flag:** `pyforge.steward.station_client_identity` (default ON in dev, staging and production: a kill switch; an invariant switch)
**Surface:** `src/platform/config/flags.json`, `src/platform/config/flag-overlays.json`, `src/shared/packages/django-pyforge/src/django_pyforge/station_client.py`, `src/platform/tests/test_retrofit_station_client_flag.py`, `src/shared/packages/pyforge-core/tests/unit/test_flags.py`, `src/platform/tests/test_openfeature_file_flags.py`, `docs/governance/flag-inventory/pyforge-steward.md` (regenerated)
**Spec:** `planning-artifacts/specs/spec-114-8-one-client-carrying-identity-sits-behind-a-kill-switch.md`
**Given** the capability reaches a user through `django_pyforge.station_client.StationHttpClient`, read through `django_pyforge.flags.evaluate_boolean` though the inventory's join does not read it as `runtime` (outside R1's measured population)
**When** the retrofit lands
**Then** `pyforge.steward.station_client_identity` is in the tree ON everywhere with its owner, story, created, `on_everywhere` and `cleanup_by` metadata; the key is read at `django_pyforge.station_client.StationHttpClient`, read through `django_pyforge.flags.evaluate_boolean` through `pyforge.core.flags` or `django_pyforge.flags`; OFF: the shared client refuses to make a station call; no portal falls back to a raw HTTP request
**And** one test runs both states; no exit code changes (OFF raises the client's existing `StationClientError`, naming the flag)
**Status:** done
