---
title: GitHub Projects V2 lands in github_metrics via dlt
type: feature
ticket: 9
created: '2026-08-23'
status: done
review_loop_iteration: 0
followup_review_recommended: false
context:
  - '{project-root}/_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-bmad-suite-channel-is-a-governed-product/tickets/story-the-cluster-bring-up-is-documented-reproducible-plan.md'
warnings: []
baseline_revision: b3e069981e
shipped_ref: '797d64517f31c4df8c41e71ba27d7bd429720921'
---

<intent-contract>

## Intent

**Problem:** GitHub Projects V2 data must load into `github_metrics` dataset for board visibility (CAP-5).

**Approach:** Small dlt pipeline with custom GraphQL source (reuse steward/sync.py query patterns); classic PAT with `read:project`; load items/fields/status to Postgres via port-forward within 5k points/hr budget.

## Acceptance Criteria

- Custom dlt GraphQL source loads Projects V2 items/fields/status into `github_metrics` on cluster Postgres.
- Board created and repo-linked via `gh project link`; queryable end-to-end.
- Respects 5,000 GraphQL points/hr budget.
- Kin-declared to spec-jira-github-projects-sync Mode B — no second sync engine.

## Boundaries & Constraints

**Never:** Duplicate steward/sync.py as a parallel engine. Fine-grained PATs cannot reach user-owned projects — document classic PAT requirement.

</intent-contract>

## Verification

- `pixi run -e python-agent-platform github-metrics-dlt-test`
- `pixi run -e pyforge-steward pyforge-steward-test`
- Pipeline dry-run: `GITHUB_TOKEN=… pixi run -e python-agent-platform github-metrics-dlt -- PVT_… --dry-run --max-pages 1`

## Code Map

- `src/platform/ingest/github_projects/` — custom dlt GraphQL source + pipeline CLI
- `src/platform/tests/test_github_metrics_dlt.py` — mocked GraphQL + dry-run tests
- `src/platform/deploy/overlays/ocp/cluster-bringup.md` — §12 operator quick path
- `pixi.toml` — `dlt`, `duckdb`, `pyforge-steward` on `python-agent-platform`; `github-metrics-dlt` tasks

## Tasks & Acceptance

**Execution:**
- [x] Custom dlt source (`project_v2_fields`, `project_v2_items`, `project_v2_item_field_values`) via shared page cache
- [x] GraphQL client reuses `pyforge.steward.sync.github_graphql_request` + pagination budget guard
- [x] `github-metrics-dlt` / `github-metrics-dlt-test` pixi tasks on `python-agent-platform` (py3.12)
- [x] README: classic PAT, port-forward, `gh project link`, kin to Mode B
- [x] cluster-bringup.md §12 cross-link

**Acceptance Criteria:**
- Given a classic PAT with `read:project`, when the pipeline runs against a linked ProjectV2 board, then items/fields/status land in `github_metrics` tables queryable in Postgres.
- Given `--dry-run`, when mocked or live GraphQL succeeds, then extract+load completes without Postgres credentials.
- Given pagination, when `rateLimit.remaining` drops below threshold, then fetching stops before exhausting the 5k/hr budget.

## Spec Change Log

- 2026-08-23: Story 12.8 implementation — dlt ingest pipeline + tests + bring-up doc §12.

## Review Triage Log

## Design Notes

- Read-only ingest kin to `spec-jira-github-projects-sync` Mode B — never calls `steward sync reconcile` or Jira.
- dlt lives on `python-agent-platform` (Python 3.12); repo-default `local-recipes` env stays py3.14 where dlt remains blocked.

## Auto Run Result

Status: done
PR: https://github.com/rxm7706/local-recipes/pull/646
Merge SHA: 797d64517f31c4df8c41e71ba27d7bd429720921
Verification: github-metrics-dlt-test (5 passed), pyforge-steward-test (730 passed)

## Criteria from v6 epics.md (Story 12.8)

**Type:** feature • **Effort:** M • **Deps:** S-12.4 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-66
**Surface:** new small dlt pipeline (pixi workspace), board + `gh project link`
**Given** a classic PAT with `read:project` (fine-grained PATs cannot reach user-owned
projects) **Then** a custom dlt GraphQL source (no verified source covers Projects V2;
reuse `steward/sync.py`'s queries) loads items/fields/status into the `github_metrics`
dataset on cluster Postgres via port-forward, within the 5,000-points/hr budget — the
board created and repo-linked, queryable end to end; kin-declared to
`spec-jira-github-projects-sync` Mode B, never a second sync engine.

**Stories 12.4–12.6 and 12.8 clear to dispatch (12.8 after 12.4); 12.7 follows all three chart/bring-up stories. Story 12.9 (OCP portability profile) is dispatchable after 12.1+12.2; it does not replace 12.7.**

**Spec binding (2026-08-24).** Story 12.9 decomposes `spec-ocp-as-a-portability-profile` CAP-1..3
(chain Spec landed 2026-08-24 from `docs/dreams/ocp-as-a-portability-profile.md`; INV-1 requires
the folder `spec-ocp-as-a-portability-profile/`, not a `spec-12-9-*` story-spec name). Parent
`spec-python-agent-platform` CAP-6 / pap:AD-11 remain. Adopted companions: `cluster-bringup-facts.md`,
`spec-12-2-gke-as-a-portability-profile.md`. Runner class is an open question at story time.
Ledger previously marked 12.9 done with no `ocp-portability-smoke` job — flipped to backlog.
