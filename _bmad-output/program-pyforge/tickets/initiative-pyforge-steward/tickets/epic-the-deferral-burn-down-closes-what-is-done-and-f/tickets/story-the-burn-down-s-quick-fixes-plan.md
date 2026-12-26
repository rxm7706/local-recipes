---
title: "154.2: the burn-down's quick fixes"
type: bugfix
ticket: 2
created: '2026-11-29'
status: done
difficulty: 'medium'
story: 154-2-the-burn-down-s-quick-fixes
spec: spec-pyforge-steward
surface:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md
  - src/platform/
  - src/platform/platformapp/front_door/
  - src/shared/packages/pyforge-scribe/tests/unit/
  - src/shared/packages/pyforge-steward/src/pyforge/steward/
  - src/shared/packages/pyforge-steward/tests/unit/
  - .gitattributes
  - .github/workflows/
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - docs/explanation/
  - src/platform/deploy/charts/platform/templates/
  - docs/how-to/
  - src/platform/deploy/charts/platform/
  - evals/review-catches-planted-defect/
  - pixi.toml
  - scripts/
  - tests/scripts/
  - src/platform/compose/
  - src/platform/config/
  - src/platform/tests/
  - src/platform/config/observability/
  - src/platform/config/settings/
  - src/platform/db/
  - src/platform/tests/policy/
  - src/platform/langflow_integration/
  - src/shared/packages/django-pyforge/src/django_pyforge/assertion/
  - src/shared/packages/django-pyforge/src/django_pyforge/management/commands/
  - src/shared/packages/django-pyforge/src/django_pyforge/
  - src/shared/packages/pyforge-atlas/tests/unit/
  - src/shared/packages/pyforge-core/tests/unit/
  - src/shared/packages/pyforge-scribe/src/pyforge/scribe/
  - src/shared/packages/pyforge-scribe/
  - src/shared/packages/pyforge-steward/
  - src/shared/packages/pyforge-steward/src/pyforge/steward/dashboard/
  - src/shared/packages/pyforge-steward/tests/
  - src/shared/packages/pyforge-steward/tests/meta/
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-deferral-burn-down-closes-what-is-done-and-f/tickets/story-the-burn-down-s-quick-fixes-plan.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** The 2026-11-29 triage lists 117 steward deferred-work rows as quick fixes, sorted with the worst first. They are still open. Each is a fix under the capability its row already names.

**Approach:** Re-read each row and confirm it is still real. Make the smallest change that fixes it, and add or extend a test that fails before the change when the fix is code. Mark the row `resolved` with a resolution line dated 2026-11-29. A fix bigger than about 30 lines, or one that needs a ruling, a governance file, a Spec text change or an outward act, stays open and is named in this spec's Spec Change Log.

Ledger key: `154-2-the-burn-down-s-quick-fixes`. Type / Effort / Deps: fix / medium / none.

### Living CAP citations

- Each row's own capability, realized with no text change. This story mints no capability.
- No flag: under `spec-feature-flag-governance` Q1 a `fix` needs none.

## Boundaries & Constraints

**Always:** confirm a closure against the evidence the row names; keep `location:` byte-identical; read a verdict from the command's exit code.

**Never:** hand-edit the initiative ticket or `sprint-status-ledger.yaml`; close a row the evidence does not support; take on a fix that needs a ruling, a governance file, a Spec text change or an outward act.

</intent-contract>

## Acceptance Criteria

- **AC1 — each fix is still real, or it stays open.** A row the tree no longer shows is named in the Spec Change Log and is not rewritten to look fixed.
- **AC2 — a code fix has a test that failed first.** The test covers the row's evidence and passes after the change.
- **AC3 — the ledger says so.** A fixed row is `resolved` with `resolution: 2026-11-29 — fixed: <what> (deferral burn-down, Story 154.2)`, and its `location:` is unchanged.
- **AC4 — the station is green.** `pixi run -e pyforge-steward pyforge-steward-test`, `pyforge-steward-live-test` and `pixi run -e pyforge-guild lint-types` exit 0. A change under `src/platform/` also runs `platform-ci-local -- --test`.

## Verification

**Commands:**
- `pixi run -e pyforge-steward pyforge-steward-test` -- expected: exit 0.
- `pixi run -e pyforge-steward pyforge-steward-live-test` -- expected: exit 0.
- `pixi run -e pyforge-guild lint-types` -- expected: exit 0.

## Spec Change Log

- 2026-11-29: minted from the station Dream's entry "the deferral burn-down closes what is done and fixes what is small" and the operator ruling of the same date ("closures + all 327"). No row is closed and no fix is made in the chain commit.
- 2026-11-29: the rest stay open, including the compose services, the Containerfile scan and chmod, the pixi.toml comments, and the remaining driver guards.
- 2026-11-29: the redis cache aliases bound their socket connect and read timeouts. The rest stay open.
- 2026-11-29: the age acceptance line names the package pixi.toml, the adoption register dates a row, the secrets scan names a steward crash, and the deploy notes name an absent runtime. The rest stay open.
- 2026-11-29: the OpenShift bring-up names MCP_PROXY_TIMEOUT_SECONDS. The rest stay open.
- 2026-11-29: a non-BMP TOML string stays a scalar, a false mapping section is an error, and --merged-only names a fresh branch. The rest stay open.
- 2026-11-29: a module skills roster that is not a list of strings, or a config that is not TOML, raises RuntimeError. The rest stay open.
- 2026-11-29: age encrypt and decrypt are bounded, a line can yield one finding per match, the adoption table keeps an escaped pipe, skill globs use fnmatch, and a stale routing carve-out fails. The workspace example stays open: a new tracked path needs a spec surface, and the initiative ticket is not hand-edited. The rest stay open.
- 2026-11-29: the sync reconcile tests cover N-round conflicts, an alternating identifier, a cleared field, a first link, the GitHub baseline ceiling, a missing current status, both redelivery directions, and a realistic Jira baseline. The rest stay open.
- 2026-11-29: the root Containerfile's secrets scan, cli-smoke, and volume line stay uncommented, the cli names are the container stations, and every runtime copy sits under a scan root. The rest stay open.
- 2026-11-29: a conda installer that exceeds 600s raises RuntimeError, the rate limiter names its lost update, and the scribe changesets stay in number order. A fold line count stays off FoldResult: nothing reads one. The rest stay open.
- 2026-11-29: skill names are read with the csv parser, the module census reads the skill tree only when a skill wire needs it, and the README names the three sync maps. The rest stay open.
- 2026-11-29: the sprint-change sentence was re-checked against sync.py and left in place, and the static sealed brief digest is gone. An existence guard on the eval assets stays off: the row calls it speculative. The rest stay open.
- 2026-11-29: the secret scan skips .git, .pixi, and node_modules, the dashboard role key is one constant, prove-landed can skip the native spot checks, and importing config pins the settings singleton in the docstring. The rest stay open.
- 2026-11-29: age replaces the output only after a successful write, a decrypt is mode 0600, and bind_host plus a non-positive base port are refused. The rest stay open.
- 2026-11-29: a file over the scan cap is an oversize finding, and an empty skill source is refused. A subprocess assertion on the skill copy stays off: the row allows that as accepted. The rest stay open.
- 2026-11-29: list-modules shows skipped modules and why, a locked worktree is refused by name, and a test pins stage one as the last production statement. The rest stay open.
- 2026-11-29: the warden MCP audit start uses a fresh subject so leftover rows cannot change the count. The rest stay open.
- 2026-11-29: a migration key listed under two distributions is refused. The rest stay open.
- 2026-11-29: empty CA bundles are refused, a broker revoke error fails the command, skipped modules stay listed, CI fails a missing test import, flatten leaves cannot collide, the board is capped, and a TEXT field typed as single-select is refused. The rest stay open.
- 2026-11-29: workspace bookkeeping is locked across a start, a clean, and a rollback; the local compose stack grows beat, a builds worker, and a doctor event consumer; the image drops group-write on /app and scans the copied package trees; and the planning docs, pixi comments, and the remaining small steward fixes in this batch landed. Nine quick-fix rows stay open.
- 2026-11-29: the last nine steward quick fixes landed: the scribe grant test, the atlas MCP 401, the OpenAPI shape check, the webhook cache reset, the urllib client tests, the adoption-register violation, the shared installer fake, the bmb skill-name comparison, and one CI-gate run with six findings. The steward quick-fix list is closed.
- 2026-11-29: status done. The station's quick-fix list is closed.
- 2026-11-29: final state after an independent audit of the branch. DW-steward-87-5-2 is reopened: a function-scoped `mcp_client` fixture sets the app's lifespan up once per test, which is the double setup the row says hangs, and it hung the local platform suite; `src/platform/tests/test_mcp_host_sidecar.py` is module scoped again, and `scripts/platform-ci-local.sh` and `src/platform/tests/test_helm_gate.py` lose the debugging edits made while chasing that hang (the twin runs `-n 4 --dist loadgroup` as Platform CI does). DW-FU-13-1's flock sentinels are now gitignored, so `workspace start` leaves the checkout clean. DW-FU-42-3-16's `--once` mode re-raises a broker outage instead of exiting 0, and the back-off has its tests.
- 2026-11-29: the first full platform run after the hang was fixed found two of this story's fixes had broken platform tests that never ran while the suite hung: DW-FU-41-4-9 (a CA bundle must load) left `test_broker_tls_verified.py`'s one-line stand-in bundles unloadable, so they now hold one real CA certificate from certifi; DW-FU-42-1-6 (a 401 is a JSON-RPC error with a bearer challenge) left `test_mcp_host_sidecar.py` asserting the old body, so it now asserts the header and the envelope. The oracle map names the new sentinel test under STEWRD-CAP-104..STEWRD-CAP-108.

## Criteria (Story 154.2)

As an operator clearing steward's small deferred rows,
I want each quick fix made and proved by a test,
So that the row can close without a new capability.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** the CAP named on each fixed row (realized, no text change); no AD moves
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1)
**Surface:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md`, `src/platform/`, `src/platform/platformapp/front_door/`, `src/shared/packages/pyforge-scribe/tests/unit/`, `src/shared/packages/pyforge-steward/src/pyforge/steward/`, `src/shared/packages/pyforge-steward/tests/unit/`, `.gitattributes`, `.github/workflows/`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/spec-pyforge-unifying-strategy/`, `docs/explanation/`, `src/platform/deploy/charts/platform/templates/`, `docs/how-to/`, `src/platform/deploy/charts/platform/`, `evals/review-catches-planted-defect/`, `pixi.toml`, `scripts/`, `tests/scripts/`, `src/platform/compose/`, `src/platform/config/`, `src/platform/tests/`, `src/platform/config/observability/`, `src/platform/config/settings/`, `src/platform/db/`, `src/platform/tests/policy/`, `src/platform/langflow_integration/`, `src/shared/packages/django-pyforge/src/django_pyforge/assertion/`, `src/shared/packages/django-pyforge/src/django_pyforge/management/commands/`, `src/shared/packages/django-pyforge/src/django_pyforge/`, `src/shared/packages/pyforge-atlas/tests/unit/`, `src/shared/packages/pyforge-core/tests/unit/`, `src/shared/packages/pyforge-scribe/src/pyforge/scribe/`, `src/shared/packages/pyforge-scribe/`, `src/shared/packages/pyforge-steward/`, `src/shared/packages/pyforge-steward/src/pyforge/steward/dashboard/`, `src/shared/packages/pyforge-steward/tests/`, `src/shared/packages/pyforge-steward/tests/meta/`
**Given** the triage lists 117 steward quick fixes, sorted with the worst first, each still to be re-read against the tree
**When** each row that is still real gets the smallest change that fixes it, and a test that fails before the change when the fix is code
**Then** the row is `resolved` with a resolution line dated 2026-11-29, and `steward`'s package suite, live-tree suite and `lint-types` exit 0
**And** a fix bigger than about 30 lines, or one that needs a ruling, a governance file, a Spec text change or an outward act, stays `open` and is named in the story spec's Spec Change Log
**Status:** done
