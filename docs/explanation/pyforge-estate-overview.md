---
sources:
  - docs/dreams/pyforge-charter.md
  - src/platform/config/urls.py
  - src/platform/config/flag-overlays.json
  - src/platform/deploy/charts/platform/values.yaml
  - src/shared/packages/pyforge-core/src/pyforge/core/dispatch.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/keys.py
  - src/shared/packages/pyforge-warden/src/pyforge/warden/models.py
  - docs/dreams/pyforge-warden.md
  - src/platform/deploy/charts/platform/templates
  - AGENTS.md
  - .agents/skills/bmad-agent-po/SKILL.md
verified: 2026-12-24
---

# PyForge Estate Overview

This document explains the architecture and operational model of the PyForge Estate. It details the BMAD (Build More Architect Dreams) methodology, the eight accountable stations, and the "Canopy" monolithic host design.

## The BMAD Methodology

PyForge operates as an Agentic Software Development Life Cycle (SDLC) driven entirely by autonomous agents. Humans capture their intent as "Dreams" (Tier 0). The system then generates code through a strict pipeline.

1. **Dream:** Human aspiration is recorded in `docs/dreams/`.
2. **Spec:** The Dream is distilled into a strict Contract, the station's initiative ticket in `_bmad-output/program-pyforge/`, whose requirement lines (`<PREFIX>-CAP-<n>`) are its capabilities; `bmad-agent-po` (Sofia, the Product Owner) writes it. The planning chain (`bmad-agent-pm` for the PRD, `bmad-agent-architect` for the Architecture Spine, `bmad-agent-po` for the epics and Stories) decomposes it into a PRD, an Architecture Spine, and Epics.
3. **Execution:** Autonomous agents execute the Stories to generate implementation artifacts and source code.
4. **Verification:** Independent stations gate quality and compliance. Agents cannot judge their own work.

:::note
**Governed Execution:** Because code is mechanically generated and governed by Specs, you should never hand-edit a container ticket's requirement or invariant lines, or write `done` on a plan or a result file. A requirement changes through `bmad-agent-po`, which records the decision in the ticket's `.memlog.md` first, and a Story's status moves through `_bmad/method/scripts/tickets.py`. For operational instructions on running these commands, see [One-Chain Station Ops](../how-to/one-chain-station-ops.md).
:::

## The Eight Stations of the PyForge Guild

Work is divided among eight accountable "Smiths" (personas). Each holds a station with its own package under `src/shared/packages/pyforge-<station>/`.

| Station | Persona Role | Core Responsibility |
|---------|-------------|---------------------|
| **Herald** | The Proclaimer | Derives, checks and exports the decks tracked under `presentations/` (`herald deck`), and records progress, success claims and operational notices (`herald progress` / `success` / `notice`). |
| **Marshal** | The Commander | The BMAD-loop dispatch/loop supervisor: launches and lands story sessions (`marshal factory dispatch`, `marshal factory drain`, `marshal land`), watches runs (`marshal watch`, `marshal status`), and retires/refreshes loop homes. |
| **Atlas** | The Navigator | Maps dependencies and charts dual-ecosystem (Python and Conda) data pipelines (Kedro/DuckDB). |
| **Warden** | The Guardian | Secures the perimeter. Audits four axes of trust (hygiene, security, license, currency; the Dream's fifth and sixth, provenance and maintenance, are not built) and is the sole PR gate (`warden scan`). |
| **Mason** | The Artisan Builder | Authors `recipe.yaml` files, resolves environments, and packages artifacts for cross-platform distribution (`mason recipe`, `mason package`, `mason environment`). |
| **Doctor** | The Physician | Runs pre-flight environment diagnostics and continuously monitors fleet and feedstock health. Findings stay advisory, never a second PR gate. |
| **Scribe** | The Chronicler | Curates team memory (`.agents/memory/`) into a knowledge graph. Captures decisions and retros for agent and human recall. |
| **Steward** | The Provisioner | Handles platform deployment, environment provisioning via `pixi`, credential lifecycle, and resource budget enforcement. |

## The Canopy Architecture

PyForge uses a hexagonal (ports-and-adapters) architecture at the package level and a modular monolith at the platform level. This monolithic design is known as the Canopy.

The system runs on one Django and ASGI process, backed by PostgreSQL and Redis. Since steward Stories 74.1 and 74.2 it can also consume an ops-provided S3-compatible object store (behind the flag `pyforge.steward.object_store_consumer`); the chart names the bucket and prefix and never deploys a store. It has no per-station microservices or scattered process trees; the chart's other Deployments are the same image in other roles (workers, beat, event consumers), two sidecars (DB-GPT and the MCP host), and the backing services on their own images: the bundled Redis (cache and broker) and, under the default `oidc.profile: bundled`, Keycloak.

### Platform Host

- **Lane 1 (CMS):** Wagtail mounts at `/` to act as the front door and public dossier (its admin is at `/cms/`).
- **Lane 2 (Portals):** Each station provides a reusable Django app using HTMX. These portals mount uniformly at `/stations/<name>/` (for example, `django-warden`). An optional index at `/stations/` (steward Story 91.1, flag `pyforge.steward.stations_index`, on in dev only) lists each portal as mounted or absent; with the flag off, that path falls through to Wagtail.
- **Service Faces (MCP):** Programmatic APIs for each station are exposed as Model Context Protocol apps mounted at `POST /stations/<name>/mcp`.
- **Chrome:** `django-pyforge` provides the base layout, app switcher, and registration protocol. Portals register here instead of hardcoding routes.

### Domain Logic

The host never imports `pyforge.*`. The underlying business logic lives in isolated factory packages. A unified CLI (`pyforge <station> <noun> <verb>`, `src/shared/packages/pyforge-core/src/pyforge/core/dispatch.py`) acts as the driving adapter for terminal interactions.

### Asynchronous State and Databases

Long-running asynchronous tasks avoid sticky sessions or dropped HTTP pools. They use a start/get pattern over PostgreSQL (`mcp_handles` mapped to supervisor `run_ids`). CloudEvents (v1.0) are published to the Redis Stream `pyforge.events` for cross-station communication.

Production Data Definition Language (DDL) is strictly separated from Django's ORM. It is managed by Liquibase via a Helm hook Job (`src/platform/deploy/charts/platform/values.yaml`).

:::tip[Schema Isolation]
The PostgreSQL instance is partitioned. General data lives in `public`, while specific engines have their own schemas (`langflow_schema`, `dbgpt_schema`). The ORM never crosses schemas.
:::

## Key Developer Invariants

Developers and agents must obey these invariants to keep the ecosystem healthy:

- **The Hand that Builds is Never the Gate that Judges:** Mason builds, and Warden judges. Marshal orchestrates, and Doctor verifies Marshal's conformance.
- **Wrap, Never Reimplement:** Stations are thin adapters over existing external tools. For example, `steward keys` shells out to the `age` CLI for encryption.
- **One Pixi Floor:** All packages share a single `pixi.toml` floor. Dependencies are resolved through dual ecosystems (Conda-forge and PyPI).
- **Dream First:** All work enters as a Dream in `docs/dreams/`, becomes a Spec, and receives a numbered Story before any code is generated.
