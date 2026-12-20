---
title: "35.1: The fleet clone and solver run inside a stated trust boundary"
type: bugfix
ticket: 1
created: '2026-11-28'
status: done
difficulty: 'medium'
story: 35-1-the-fleet-clone-and-solver-run-inside-a-stated-trust-boundary
spec: spec-pyforge-warden
surface:
  - src/shared/packages/django-warden/src/django_warden_fabric/fleet.py
  - src/shared/packages/pyforge-warden/src/pyforge/warden/engines.py
  - src/shared/packages/pyforge-warden/tests/unit/test_pixi_lock_trust_boundary.py
  - src/shared/packages/pyforge-warden/tests/unit/test_engine_env_deptry.py
  - src/platform/tests/test_warden_fleet_clone_boundary.py
  - _bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-pyforge-warden/contract.md
  - _bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-35-1-the-fleet-clone-and-solver-run-inside-a-stated-trust-boundary.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/egm-audit-2026-11-05.md
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** EGM sample finding(s) S56, S58 (2026-11-28, accepted by the operator the same day): warden clones other repositories with the whole environment and no hook, submodule or LFS limit, runs a solver on their manifests with every credential inherited, and measures one expiry setting as two unnamed clocks.

**Approach:** the clone runs with hooks, submodules and LFS off and a credential only where git needs it, the solver runs with credentials scrubbed, and WARDEN-CAP-29 and `contract.md` name the boundary and both clocks. Each finding is re-verified against the tree before it is fixed.

Ledger key: `35-1-the-fleet-clone-and-solver-run-inside-a-stated-trust-boundary`. Type / Effort / Deps: fix / M / none.

### Living CAP citations

- spec-pyforge-warden WARDEN-CAP-29 (amended 2026-11-28).

## Boundaries & Constraints

**Never:** fix a finding this story does not name; weaken a test to pass.

</intent-contract>

## Acceptance Criteria

- **AC1 — The findings are fixed.** Offline tests fail when a clone or solver gets the full environment or a clone runs hooks.
- **AC2 — The station's suites pass.** `pixi run -e pyforge-warden pyforge-warden-test` and `pixi run -e pyforge-warden pyforge-warden-live-test` exit 0; `pixi run --frozen -e pyforge-guild lint-types` exits 0.

## Binding

- Dream: `docs/dreams/pyforge-warden.md`, the 2026-11-28 entry on the sample's accepted findings.
- Epic: Epic 35. Ledger key `35-1-the-fleet-clone-and-solver-run-inside-a-stated-trust-boundary`, minted `in-progress`.

## Spec Change Log

- 2026-11-28: minted on the operator's "accept all 18 and fix them in a single pr".
- 2026-11-28 (build; superseded by review round 1 below, where the clone moves to an allowlist): the clone kept the worker's environment, because private clones authenticate through `gh auth git-credential`, which reads the token variables; every other fleet `git` call (`rev-parse`) runs without them. `pixi lock --no-install` refuses a manifest whose PyPI source dependencies need an sdist build, so such a repository gets no fix proposal; that is the boundary working, not a regression. An authenticated `*_PROXY` is scrubbed from the solver's environment, so a solve behind such a proxy fails; noted, not fixed.

## Review findings (round 1, 2026-11-28)

- **Major, the solver still ran a build backend the manifest chose.** `--no-install` stopped sdist builds, but a `[package]` section, the `pixi-build` preview or a conda source dependency made pixi fetch and start a pixi-build backend during the lock. Fixed: `engines.pixi_build_refusal` refuses each shape before any pixi process starts (`PixiSourceBuildRefusedError`, recorded as a failed outcome with its reason), with a test per shape and five plain manifests that still lock. The fleet's dry-run scan never solves, so such a proposal still queues; its approve records `failed` and opens no PR.
- **Major, AC1 against the code.** The clone received the whole environment. Fixed: the clone runs on an allowlist (PATH, HOME, USER, LOGNAME, LANG, TMPDIR, SSH_AUTH_SOCK, DBUS_SESSION_BUS_ADDRESS for gh's keyring, proxy and CA-bundle variables, the `LC_`, `XDG_`, `GH_`, `GIT_` prefixes and the four token variables); a test asserts a secret-shaped variable is absent and a token present. WARDEN-CAP-29 is amended again to state both.

## Criteria from v6 epics.md (Story 35.1)

As an agent or operator relying on this station's contract,
I want EGM sample finding(s) S56, S58 fixed,
So that the text and the code say what is true.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-warden WARDEN-CAP-29 (amended 2026-11-28); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1, a fix)
**Surface:** `src/shared/packages/django-warden/src/django_warden_fabric/fleet.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/engines.py`, `src/shared/packages/pyforge-warden/tests/unit/test_pixi_lock_trust_boundary.py`, `src/shared/packages/pyforge-warden/tests/unit/test_engine_env_deptry.py`, `src/platform/tests/test_warden_fleet_clone_boundary.py`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/contract.md`
**Spec:** `planning-artifacts/specs/spec-35-1-the-fleet-clone-and-solver-run-inside-a-stated-trust-boundary.md`
**Given** warden clones other repositories with the whole environment and no hook, submodule or LFS limit, runs a solver on their manifests with every credential inherited, and measures one expiry setting as two unnamed clocks
**When** the clone runs with hooks, submodules and LFS off and a credential only where git needs it, the solver runs with credentials scrubbed, and WARDEN-CAP-29 and `contract.md` name the boundary and both clocks
**Then** offline tests fail when a clone or solver gets the full environment or a clone runs hooks
**And** each finding is recorded fixed in the story spec with its sample id
**Status:** done
