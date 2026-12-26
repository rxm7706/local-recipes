---
title: '67.3: The Design bridge retires with every consumer'
type: chore
ticket: 3
created: '2026-11-28'
status: done
story: 67-3-the-design-bridge-retires-with-every-consumer
spec: spec-pyforge-herald
difficulty: 'hard'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'src/shared/packages/pyforge-herald/src/pyforge/herald/cli.py'
  - 'src/shared/packages/pyforge-herald/src/pyforge/herald/bridge.py'
  - 'src/shared/packages/pyforge-herald/src/pyforge/herald/state.py'
  - 'src/shared/packages/pyforge-herald/src/pyforge/herald/registry.py'
  - 'src/shared/packages/pyforge-herald/src/pyforge/herald/watch.py'
  - 'src/shared/packages/pyforge-herald/src/pyforge/herald/deck_pipeline.py'
  - 'src/shared/packages/pyforge-herald/src/pyforge/herald/sync_all.py'
  - 'src/shared/packages/pyforge-herald/src/pyforge/herald/errors.py'
  - 'src/shared/packages/pyforge-herald/src/pyforge/herald/locking.py'
  - 'src/shared/packages/pyforge-herald/src/pyforge/herald/db.py'
  - 'src/shared/packages/pyforge-herald/src/pyforge/herald/transport/**'
  - 'src/shared/packages/pyforge-herald/tests/**'
  - 'src/shared/packages/pyforge-herald/pyproject.toml'
  - 'src/shared/packages/pyforge-herald/pixi.toml'
  - 'src/shared/packages/pyforge-herald/scripts/export_web_snapshot.py'
  - 'src/shared/packages/django-herald/**'
  - 'presentations/*/README.md'
  - '_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/contract.md'
  - '_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/glossary.md'
  - '.claude/skills/pyforge-herald/**'
  - '.claude/skills/bmad-agent-herald/**'
  - 'docs/foundry/frames/stations/herald.frame.md'
  - 'Containerfile'
  - 'docs-site/src/content/dossier/dossier.yml'
  - 'pixi.toml'
  - 'environment.yaml'
  - 'docs/reference/skills-catalog.md'
  - 'docs/reference/bmad-estate-llms-full.md'
  - 'docs/reference/station-cheat-sheet.md'
  - 'docs/how-to/pixi-tasks.md'
  - '_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-herald-s-outputs-state-the-present-and-stay-curr/tickets/story-the-design-bridge-retires-with-every-consumer-plan.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - docs/dreams/pyforge-herald.md
warnings: []
deferred: []
---

<intent-contract>

## Intent


**Approach:** Remove the verbs and modules with every consumer herald owns, keep `read_potx_template` and the stamp code, and let steward Epic 152 and scribe Epic 40 carry the consumers they own in the same PR.

Ledger key: `67-3-the-design-bridge-retires-with-every-consumer`. Type / Effort / Deps: chore / L / S-67.2. Flag: none (`type: chore`, `spec-feature-flag-governance` Q1).

### Living CAP citations

- spec-pyforge-herald HERALD-CAP-4, HERALD-CAP-17, HERALD-CAP-24, HERALD-CAP-25, HERALD-CAP-29, HERALD-CAP-31, HERALD-CAP-34, HERALD-CAP-48, HERALD-CAP-50 (retired 2026-11-28).
- HERALD-CAP-1, HERALD-CAP-30, HERALD-CAP-36, HERALD-CAP-51 (amended).
- FR-16.5 ← HERALD-CAP-1, HERALD-CAP-30.
- pyforge-herald:AD-1, AD-2 (amended).

## Boundaries & Constraints

**Always:**
- Remove a consumer in the same story as the verb it calls.
- Rebuild the herald skill with `skf-update-skill` once the verbs are gone.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never run `pixi add` or `pixi update`.
- Never edit `src/platform/**` or the steward duty `deck-drift` here: steward Epic 152 carries them.
- Never edit AGENTS.md here: scribe Epic 40 carries its herald lines (spec-pyforge-scribe:SCRIBE-CAP-27).
- Never publish to the operator's claude.ai account; publishing is the operator's act (HERALD-CAP-47's rule).

## Acceptance Criteria


</intent-contract>

## Verification

**Commands:**
- `pixi run -e pyforge-herald pyforge-herald-test` -- expected: exit 0
- `pixi run -e pyforge-herald pyforge-herald-live-test` -- expected: exit 0
- `pixi run -e pyforge-guild lint-types` -- expected: exit 0
- `pixi run -e pyforge-guild governance-currency` -- expected: exit 0

## Binding

- Dream: `docs/dreams/pyforge-herald.md`, the 2026-11-28 entry (herald's outputs state the present and stay current).
- Epic: Epic 67, Story 67.3. Ledger key `67-3-the-design-bridge-retires-with-every-consumer`, minted `backlog`; one pull request with steward Epic 152, doctor Epic 74, scribe Epic 40 and marshal Epic 132.

## Spec Change Log

- 2026-11-28: minted with the Epic 67 chain on the operator rulings of 2026-11-28.
- 2026-11-28: implemented; `pyforge-herald-test`, `pyforge-herald-live-test` (with `TMPDIR` off the host's tmpfs `/tmp`, so the built-site tests run), `lint-types` and `governance-currency` exit 0. Left to the integration session: the `deck-sync-proof` task and the `mcp` pins in the root and package `pixi.toml` and `pyproject.toml` (then `pixi lock` and `estate reconcile`), the regenerated `docs/how-to/pixi-tasks.md`, and the AGENTS.md `[pyforge-herald v0.1.5]` block (scribe Epic 40). Status `in-review`.
- 2026-11-28: done. The branch was read by six independent adversarial reviewers; their findings were fixed in two rounds, each round verified by a separate reviewer, and every deck re-derived after the fixes.

## Criteria (Story 67.3)

As a maintainer of herald,
I want the Design bridge and everything that calls it out of the tree,
So that no command, test or page offers a Design round trip that has no far end after 2026-12-14.


## Covers

The entry covers `HERALD-REQ-58` (FR-16.5).
