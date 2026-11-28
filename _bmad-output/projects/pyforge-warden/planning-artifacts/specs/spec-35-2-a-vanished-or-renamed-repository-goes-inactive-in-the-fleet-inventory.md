---
title: "35.2: A vanished or renamed repository goes inactive in the fleet inventory"
type: 'fix'
created: '2026-11-28'
status: 'in-progress'
difficulty: 'medium'
story: 35-2-a-vanished-or-renamed-repository-goes-inactive-in-the-fleet-inventory
spec: spec-pyforge-warden
surface:
  - src/shared/packages/django-warden/src/django_warden_fabric/models.py
  - src/shared/packages/django-warden/src/django_warden_fabric/fleet_inventory.py
  - src/shared/packages/django-warden/src/django_warden_fabric/tasks.py
  - src/shared/packages/django-warden/src/django_warden_fabric/migrations/0005_fleetrepo_active.py
  - src/platform/db/changelog/db.changelog-master.yaml
  - src/platform/db/changelog/changes/python-agent-platform-25-warden-fabric-0005-fleetrepo-active.sql
  - src/platform/db/sqlmigrate-map.yaml
  - src/platform/tests/test_warden_fleet_inventory.py
  - src/platform/tests/test_warden_fleet_run.py
  - _bmad-output/projects/pyforge-warden/planning-artifacts/deferred-work-ledger.md
  - _bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-16-2-*.md
  - _bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-35-2-a-vanished-or-renamed-repository-goes-inactive-in-the-fleet-inventory.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/research/egm-audit-2026-11-05.md
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** EGM sample finding(s) S54 (2026-11-28, accepted by the operator the same day): `persist_fleet_repos` only upserts and `run_fleet_run` scans every row, so a vanished or renamed repository lingers and is scanned every run.

**Approach:** a complete listing marks absent rows inactive, the run skips them, and a row that reappears is reactivated. Each finding is re-verified against the tree before it is fixed.

Ledger key: `35-2-a-vanished-or-renamed-repository-goes-inactive-in-the-fleet-inventory`. Type / Effort / Deps: fix / M / none.

### Living CAP citations

- spec-pyforge-warden CAP-26 (realized, no text change).

## Boundaries & Constraints

**Never:** fix a finding this story does not name; weaken a test to pass.

</intent-contract>

## Acceptance Criteria

- **AC1 — The findings are fixed.** Tests cover a vanished row, a rename, an incomplete listing and a reappearance.
- **AC2 — The station's suites pass.** `pixi run -e pyforge-warden pyforge-warden-test` and `pixi run -e pyforge-warden pyforge-warden-live-test` exit 0; `pixi run --frozen -e pyforge-guild lint-types` exits 0.

## Binding

- Dream: `docs/dreams/pyforge-warden.md`, the 2026-11-28 entry on the sample's accepted findings.
- Epic: Epic 35. Ledger key `35-2-a-vanished-or-renamed-repository-goes-inactive-in-the-fleet-inventory`, minted `in-progress`.

## Spec Change Log

- 2026-11-28: minted on the operator's "accept all 18 and fix them in a single pr".

## Review findings (round 1, 2026-11-28)

- **Minor, an empty listing retired every row.** A complete listing with no repositories (a token that lost sight of the organisation) marked every active row inactive. Fixed: an empty listing retires nothing while active rows exist and logs why; `test_an_empty_listing_retires_nothing_and_says_why`; a spec-16-2 matrix row.
