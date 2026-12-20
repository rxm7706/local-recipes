# Archive Index — 2026-04-19

All documents in this directory were **consolidated into `Sentinel-Build-Spec-vlatest.md`** (revision `v2026-04-19-2`, a.k.a. v2.1) on 2026-04-19. They are preserved unchanged for traceability; **do not cite them in new work** — cite the consolidated spec instead.

## Provenance map

| Archived document | Role | Folded into (vlatest §) |
|---|---|---|
| `../Sentinel-Build-Spec.md` (v1.0, Jan 2026) | Original build spec | Parts I–V (superseded wholesale) |
| `../Sentinel-Build-Spec-Addendum-v1.1.md` (Mar 2026) | v1.1 deltas | Absorbed into §11, §29, §30, §31 |
| `../Sentinel-Spec-v2.0-Review.md` (Apr 2026) | v2.0 review + unified rewrite plan | Parts I–V of v2.0; superseded by v2.1 body |
| `Sentinel-Build-Spec-v2026-04-19-1.md` (v2.0, Apr 2026) | First consolidated spec | Full body of v2.1 (this revision) |
| `Sentinel-License-Airgap-Audit-v2026-04-19-1.md` | License + airgap audit, 8 ADR deltas | §4 (ADRs 005b/006b/008b-retired/009b/023b/034–036), §14 topology, §23 gateway, §24 observability, §25 storage, §34 CI |
| `Sentinel-WASM-Analysis-v2026-04-19-1.md` | WASM feasibility + three modes | Part VI §36–§38 (ADR-037) |
| `Sentinel-WASM-AllLocal-Addendum-v2026-04-19-1.md` | All-local airgap flavor, model tiers | §39 (ADR-038) |
| `Sentinel-WASM-Airgap-Install-v2026-04-19-1.md` | Split-bundle + `models.lock.json` install flow | §40 + §34 CI (ADR-039) |

## ADR deltas folded

- **005 → 005b** — in-house `sentinel.llm.gateway` + SDKs + vLLM (replaces LiteLLM)
- **006 → 006b** — SeaweedFS (replaces MinIO; archived Feb 2026)
- **008b — retired** — analytical graph absorbed into PG via `pg_duckdb` (Kùzu archived 2025-10-10)
- **009 → 009b** — OTel GenAI semantic conventions (replaces Langfuse)
- **023 → 023b** — Impress unmodified + network-isolated + behind `KnowledgeSurface` (AGPL exception, documented)
- **034 NEW** — `pg_duckdb` for analytical graph queries
- **035 NEW** — `asyncpg` as DB driver (replaces `psycopg[binary]`, LGPL)
- **036 NEW** — Perses + Jaeger + VictoriaLogs + VictoriaMetrics (replaces Grafana/Loki/Tempo, AGPL since Apr 2024)
- **037 NEW** — WASM parallel branch (experimental, opt-in)
- **038 NEW** — All-local airgap WASM build (`SENTINEL_AIRGAP=1` tree-shakes cloud SDKs)
- **039 NEW** — Split airgap bundle + `models.lock.json` + cosign + internal mirror

## License bar change

Hard bar now **Apache-2.0 / MIT / BSD / PostgreSQL-license only**, with exactly one documented AGPL exception (Impress, ADR-023b).

## Where to find today's deliverables

- **`/Sentinel-Build-Spec-vlatest.md`** — the spec (v2.1, `v2026-04-19-2`). Ship this.
- **`/Sentinel-Stakeholder-Deck-v2026-04-19-2.html`** — ~12-slide stakeholder deck.
- **`/Sentinel-Engineering-Deck-v2026-04-19-2.html`** — ~18-slide engineering deck.
- **`/COMMIT_MSG.txt`**, **`/scripts/commit_v2.1.sh`**, **`/PR_BODY.md`** — commit + PR artifacts.
