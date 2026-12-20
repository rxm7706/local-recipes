---
title: "Sidecar runtime validation on Python 3.14"
type: feature
ticket: 7
created: "2026-09-10"
status: done
updated: "2026-09-10"
baseline_revision: "d16d0f6a040914b682ceac7e7f5706c2bafedaca"
followup_review_recommended: false
review_loop_iteration: 0
severity: "HIGH"
context:
  - "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md"
  - "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-contracts-and-the-document/tickets/story-platform-image-moves-to-python-3-14-plan.md"
  - ".github/workflows/platform-ci.yml"
  - "src/platform/compose/dbgpt/Containerfile"
  - "pixi.toml"
warnings:
  - "Celery/Postgres round-trip is explicitly out of scope — owned by Stories 11.2/11.3; the sidecar env carries no celery/redis and this CI job starts no broker."
deferred: []
declared_low_risk: true
---

<intent-contract>

## Intent

**Problem:** Story 43.6 moved the platform and `dbgpt-sidecar` images to Python 3.14,
but `platform-ci`'s `container-dbgpt` job only polled `/api/health` for 200. That
proves liveness, not that DB-GPT's SQLite metadata store was created and migrated or
that the ASGI app serves real routes. Mason `DW-13-2-2` deferred this validation to
43.6; 43.6 closed without it, leaving the work unowned.

**Approach:** Extend `container-dbgpt` (docker AND podman matrix) with two assertions
after the health poll: (1) the SQLite metadata store exists under
`$HOME/.dbgpt/workspace/pilot/meta_data/`, is non-empty, and carries the
`alembic_version` table; (2) `/openapi.json` returns a well-formed schema advertising
at least one route. Do not add Celery/Postgres checks — that surface belongs to Stories
11.2/11.3 and this sidecar cannot satisfy it.

## Boundaries & Constraints

**Always:** Write under `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/`
literally. `BMAD_ACTIVE_PROJECT=pyforge-steward` only — never `scripts/bmad-switch`.
Ledger key `43-7-sidecar-runtime-validation-on-python-3-14`. Both assertions run under
docker AND podman. Use container-exec probes that work in the minimal runtime image (no
`find`, no `sqlite3` on PATH — verified live).

**Block If:** Story 43.6 is not `done` (interpreter move must land first).

**Never:** A Celery REST round-trip in this job. Adding celery/redis to the sidecar env.
Assuming migration ran because `/api/health` returned 200.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Healthy boot with migrated store | Container reached `/api/health` 200 on 3.14 | SQLite file under `pilot/meta_data/*.db` exists, size > 0, binary grep finds `alembic_version` | CI step fails with `::error::` naming missing store, empty file, or absent alembic table |
| ASGI serving routes | Container healthy on port 5670 | `GET /openapi.json` succeeds; JSON `paths` has count ≥ 1 | CI fails if zero routes — alive socket but no serving |
| Podman rootless port mapping | `matrix.engine == podman` | Health and API URLs use `podman port` mapped host port, not hardcoded 5670 | Same failure semantics as docker |
| Celery/Postgres wiring | Any | Out of scope — not asserted | Documented in workflow comments; no step added |

</intent-contract>

## Code Map

- `.github/workflows/platform-ci.yml:770-969` — `container-dbgpt` job: build, health poll, Story 43.7 SQLite + `/openapi.json` steps, arbitrary-UID contract probes, teardown. Lines 857-909 are the story-owned delta (added 2026-09-08, commit `182500bfbd0`).
- `src/platform/compose/dbgpt/Containerfile:136-537` — `$HOME/.dbgpt/workspace/pilot/meta_data/dbgpt.db` path resolution; verbatim Alembic template baked at build time so first boot runs real migration.
- `pixi.toml` — `[feature.dbgpt-sidecar]` env on `python = "3.14.*"` (Story 43.6); no celery/redis packages.
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/deferred-work-ledger.md` — `DW-13-2-2` entry re-homed to this story; close when done.

## Tasks & Acceptance

**Execution:**
- `.github/workflows/platform-ci.yml` — confirm Story 43.7 steps present after health poll — implements SQLite store + API round-trip under both engines (already landed `182500bfbd0`; verify, do not duplicate).
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-contracts-and-the-document/tickets/story-sidecar-runtime-validation-on-python-3-14-plan.md` — promote to tracked story spec with verification evidence.
- Tier-3 `sprint-status.yaml` feed — set `43-7-sidecar-runtime-validation-on-python-3-14: done`; run `sprint-ledger-sync --project pyforge-steward`.

**Acceptance Criteria:**
- Given the `dbgpt-sidecar` container healthy on 3.14, when `container-dbgpt` runs, then it asserts the SQLite metadata store exists at its in-container path under `$HOME/.dbgpt/workspace`, is non-empty, and carries the `alembic_version` row.
- Given the container is healthy, when the job runs, then it asserts at least one real API round-trip beyond `/api/health` (`/openapi.json` with ≥1 route) returns well-formed content.
- Given the engine matrix, when CI runs, then both assertions execute under docker AND podman.
- Given scope boundaries, when read, then Celery/Postgres validation is explicitly absent and attributed to Stories 11.2/11.3.

## Spec Change Log

## Review Triage Log

### 2026-09-10 — Review pass
- verdicts: 0 findings — high 0, medium 0, low 0, false 0, maybe-false 0
- findings:
  - Implementation pre-landed on main (`182500bfbd0`, 2026-09-08). This run adds the tracked story spec, local verification evidence, and ledger closeout only — no code delta to review.

## Auto Run Result

Status: done

### Summary

Closed Story 43.7 after confirming the `container-dbgpt` runtime validation steps
already on main (`182500bfbd0`) satisfy every acceptance criterion. Local docker
verification reproduced both CI assertions: SQLite store at
`/app/.home/.dbgpt/workspace/pilot/meta_data/dbgpt.db` (479232 bytes,
`alembic_version` present) and `/openapi.json` with 288 routes.

### Files changed (this pass)

| File | Change |
|---|---|
| `spec-43-7-sidecar-runtime-validation-on-python-3-14.md` | Tracked story spec authored and closed |
| `sprint-status-ledger.yaml` | `43-7-sidecar-runtime-validation-on-python-3-14` → `done` |

### Verification (local)

- `docker build -f src/platform/compose/dbgpt/Containerfile -t dbgpt-sidecar-local .` — exit 0 (~29s)
- Health poll `/api/health` — 200 in ~7s
- SQLite metadata store probe — exit 0 (`alembic_version` grep matched)
- `/openapi.json` route count — 288 (≥ 1 required)
- `pixi run -e local-recipes story-status-check` — exit 0

### Residual risks

- **platform-ci not re-run in this session** — implementation landed 2026-09-08 with local verification noted in commit message; podman matrix not exercised locally (docker only).

### Follow-up review recommendation

`followup_review_recommended: false` — no patches applied; pre-landed code verified locally.

## Verification

**Commands:**
- `docker build -f src/platform/compose/dbgpt/Containerfile -t dbgpt-sidecar-local .` — expected: exit 0
- Run container, poll `/api/health`, then execute the two CI step scripts verbatim — expected: exit 0
- `pixi run -e local-recipes story-status-check` — expected: exit 0 after ledger sync

**Manual checks (if no CLI):**
- Confirm `.github/workflows/platform-ci.yml` lines 857-909 match the AC wording in epics.md Story 43.7.

## Criteria from v6 epics.md (Story 43.7)

As a platform operator,
I want the `dbgpt-sidecar` image proven on 3.14 by exercising its metadata store and a real API round-trip, not by liveness alone,
So that the interpreter move is validated against work the sidecar actually does, rather than its ability to answer `/api/health`.

**Type:** feature • **Effort:** M • **Deps:** S-43.6 • **FR/AD:** pap:PLTFRM-CAP-5, pap:PLTFRM-CAP-6
**Re-homed 2026-09-08 from mason `DW-13-2-2`,** which deferred this validation to Story 43.6. 43.6 closed `done` without it — its acceptance criteria are the pin flip, the re-lock, the regenerated `environment.yaml` and an `import pyforge.atlas, pyforge.doctor` smoke, none of which exercise the metadata store. The work was unowned, not late.
**AC CORRECTED 2026-09-08, before implementation.** This story was first written asking for a *Celery REST round-trip*, a phrase inherited verbatim from `DW-13-2-2`'s summary. That is not achievable against this sidecar and never was: `pixi list -e dbgpt-sidecar` carries **no celery and no redis package**, the `container-dbgpt` CI job starts no broker, and `src/platform/compose/dbgpt/Containerfile` says so in its own words — *"Story 11.2/11.3 owns wiring this sidecar to real credentials and the shared Postgres/Celery surface; this story only has to make the container build, boot, and reach a healthy state on its own."* The Celery surface belongs to `python-agent-platform` (pap:AD-7, Celery over Redis) and its wiring to Stories 11.2/11.3. Writing an AC for it here would have produced a CI step that could not pass.
**The blocker that caused the original deferral is cleared.** `DW-13-2-2` recorded `dbgpt-ext-rag`'s `onnxruntime <=1.18.1` cap as having no cp314 build. Verified live 2026-09-08: `pixi list -e dbgpt-sidecar` resolves `python 3.14.7`, `dbgpt-app 0.8.2`, `dbgpt-ext-rag 0.8.2` and `onnxruntime 1.28.0 py314h112547c_0_cpu`. Nothing waits on a solve.
**Given** the `dbgpt-sidecar` container healthy on 3.14 **When** `platform-ci`'s `container-dbgpt` job runs **Then** it asserts the SQLite metadata store was really created and migrated — the database file exists at its in-container path under `$HOME/.dbgpt/workspace`, and it carries the `alembic_version` row DB-GPT's own migration writes — rather than assuming the boot sequence did it
**And** it asserts at least one real API round-trip beyond `/api/health` returns a well-formed response, so the ASGI surface is exercised and not merely alive
**And** both assertions run under docker AND podman, matching `container-dbgpt`'s existing engine matrix
**And** the Celery/Postgres half stays explicitly out of scope, owned by Stories 11.2/11.3; `mason/DW-13-2-2` records that split rather than leaving it implied
