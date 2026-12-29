# BMAD 7.3 Single-Shot Dream-to-PR Prompt: `governed-analytics`

## 1. Mission & Product Identity
Seed a new product called **`governed-analytics`** inside `local-recipes` and execute the complete **BMAD 7.3** planning lifecycle end-to-end in a **single non-interactive run**, ending with **one PR** that leaves only building remaining.

- **Product Name:** `governed-analytics`
- **Dual Mandate:**
  1. **Estate Deployment:** Deploy cleanly into our enterprise estate (Red Hat OCP 4.x `restricted-v2`, Managed PostgreSQL, NetApp StorageGRID S3, Managed Redis, JFrog Artifactory for Conda/PyPI/npm/Go, GitHub Enterprise, AutoSys, Corporate OIDC).
  2. **Reusable Product:** Architect and package `governed-analytics` as a standalone, reusable product with a strict boundary between reusable core (`src/`, `packages/`, `recipes/`, `images/`, base `deploy/`) and estate-specific overlays (`deploy/overlays/estate/`).
- **Seed Document (Full Starting Point):** Read and ingest the **entire** attached BRD verbatim without truncating or dropping any section, table, recipe, or open question:
  `@_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/seed-brd-nebari-ocp-path-a-zero-helm.md`

---

## 2. Non-Interactive Execution & Locked Defaults (Do NOT Pause for Q&A)
Do **not** stop for an interactive Q&A gate. Resolve all open questions (`OQ-01` through `OQ-09`) automatically using the locked defaults below, document each as an accepted ADR in `architecture.md`, and flag any genuine repo-level discrepancy in the final PR description.

| ID | Decision Topic | Locked Default for This Run |
| :--- | :--- | :--- |
| **OQ-01** | Auth Provider (Keycloak vs. Generic OIDC) | **Generic Corporate OIDC** (No Keycloak). Keep Keycloak as an optional Kustomize overlay only. |
| **OQ-02** | Device Flow & Flat `groups` Claims | Assume Corporate OIDC supports RFC 8628 Device Flow and flat `groups` claims; document `OIDC_GROUPS_CLAIM` mapping in estate overlay. |
| **OQ-03** | Deployment Engine (Zero-Helm vs. Helm) | **Zero-Helm** (`Containerfile.pixi-ubi9` + `oc apply -k`). No Helm charts in `governed-analytics`. |
| **OQ-04** | Namespace Topology | **2-Namespace Split** (`platform-core` vs. `platform-compute`) as recommended target, with single-namespace Kustomize overlay retained as fallback; enforce zero-privilege `workload-runner` SA + `NetworkPolicy` in both. |
| **OQ-05** | Orchestration & AutoSys | **Two-Tier Enterprise AutoSys -> Airflow 3** (`KubernetesExecutor` + `S3DagBundle`, `schedule=None`, fronted by `oauth2-proxy`, post-Dec-2026 CVE pins) + optional standalone `packages/platform-autosys-proxy/`. |
| **OQ-06** | Notebook Git Persistence | **GitHub Enterprise** (`jupyterlab-git` + `nbdime` + `nbstripout`) as default; keep **Zero-DBA PostgreSQL Git Remote** (`packages/platform-pg-git-remote/`) as an optional Wave 1E feature-flagged package (`enable_pg_git_remote=False`). |
| **OQ-07** | OpenLineage Capture | **Airflow 3 Assets + S3 OpenLineage JSONL sink** as default; keep bounded Django JSONB receiver (`enable_openlineage_receiver=False`, 90-day partition drop, no custom graph UI) as optional. Drop Marquez from Wave 2 (`ilum-cloud/marquez` strictly optional Wave 3). |
| **OQ-08** | Skill / Context Registry Order | **`skillsctl`** first in Wave 1D; **`nebari-frames`** in Wave 3A. |
| **OQ-09** | Superset 6.1 Packaging | Hybrid `pixi.toml` (`conda-forge` compiled deps + `apache-superset==6.1.0` via JFrog PyPI mirror) — do **not** block Wave 0 on pure `conda-forge` Superset packaging. |

---

## 3. Repository Alignment & Governance Rules
1. **Mirror Sibling Products:** Inspect `knowledge-packs`, `pipeline-workbench`, and `machine-setup` first. Match their exact directory layout, BMAD 7.3 artifact paths, `tickets.toml` schema, naming conventions, and CI hooks.
2. **Follow Repo Rules:** Strictly obey `AGENTS.md` / `CLAUDE.md` ("Think before coding", "Simplicity first", "Surgical changes", "No broken windows", "Goal-driven execution", "Dream to code, always").
3. **Calendar Versioning:** Use `YYYY.0M.0D.MICRO` (starting at `2026.12.28.0`) across all specs, manifests, and metadata.
4. **Mandatory BMAD Feature Flag Governance:** Every greenfield capability and brownfield integration story MUST include a complete **Feature Flag Pre-Build Gate** (Flag Key, Provider, `FALSE` prod default, preserved legacy `OFF` path, 14-day cleanup criteria, and dual-state `ON`/`OFF` `pytest` + `Playwright` TEA constraints). Keep infrastructure topology in locked ADRs + Kustomize overlays, not runtime flags.
5. **Planning Only:** Do NOT write production application code, build container images, or modify `knowledge-packs`, `pipeline-workbench`, or `machine-setup`.

---

## 4. BMAD 7.3 CLI Workflow Execution
Create feature branch `plan/governed-analytics-bmad-73` from `main`, verify the exact subcommand flags in the repo's Pixi environment (`pixi run bmad-method --help`), and execute the full BMAD 7.3 planning pipeline in order:

```bash
# 0. Branch & inspect CLI + sibling conventions
git checkout -b plan/governed-analytics-bmad-73
pixi run bmad-method --help
pixi run bmad-method status

# 1. Seed the Dream (preserving the full seed BRD verbatim as foundational input)
pixi run bmad-method dream --product governed-analytics \
  --input _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/seed-brd-nebari-ocp-path-a-zero-helm.md

# 2. Product Brief & Deep Research/Analysis
pixi run bmad-method brief --product governed-analytics

# 3. Product Requirements Document (PRD)
pixi run bmad-method prd --product governed-analytics

# 4. System Architecture, Locked ADRs & 48-Package Conda-Forge Supply-Chain Plan
pixi run bmad-method arch --product governed-analytics

# 5. Wave Breakdown (Wave 0, 1A-1E, 2A-2D, 3A-3B), Epics, tickets.toml & Story bmad-spec.md files
pixi run bmad-method epics --product governed-analytics

# 6. Validate all BMAD 7.3 artifacts, schemas, and status gates
pixi run bmad-method status --product governed-analytics
```

*(If `bmad-method` uses slightly different subcommand names or flags in this repo, adapt to the exact CLI interface shown by `bmad-method --help` while preserving all 6 stages above.)*

---

## 5. Required Planning Deliverables (Inside `governed-analytics`)
Ensure the following are complete, cross-linked, and build-ready before opening the PR:

1. **Seed Reference:** Full BRD preserved verbatim inside the product's BMAD reference directory.
2. **`brief.md` & `prd.md`:** Dual mandate (estate deployment + reusable product), Enterprise Integration Points Registry (Managed PostgreSQL, NetApp S3, Managed Redis with explicit usage map, OCP 4.x, JFrog Artifactory, GitHub Enterprise, AutoSys, Corporate OIDC), and Logical Tenancy table (`Wave 1A–1E`, `Wave 2A–2D`, `Wave 3A–3B`).
3. **`architecture.md`:** All locked ADRs (`ADR-01` through `ADR-11`), 3-Tier Source & Zero-Conflict Plugin/Hook Isolation (`src/`, `packages/`, `extensions/`, `recipes/`), 2-namespace security split (`workload-runner` SA + `NetworkPolicy`), and the indexed 48-package Conda-Forge inventory + CEP-13 `rattler-build` recipe specifications.
4. **`epics.md`, `tickets.toml`, and Story `bmad-spec.md` Files:**
   - **Wave 0:** Staged CEP-13 recipes, JFrog Artifactory channel config, `Containerfile.pixi-ubi9`, `UPSTREAM.lock.yaml`, `scripts/bootstrap-vendor.sh`, `scripts/sync-upstream.sh`, and root `Makefile`.
   - **Wave 1 (`1A–1E`):** S3 `rattler-index` conda mirror / `zot` OCI bundles, `nebi` + `oauth2-proxy`, `skillsctl`, Django portal/package-inventory bridge, and optional `packages/platform-pg-git-remote/`.
   - **Wave 2 (`2A–2D`):** `data-science` (JupyterHub + split CHP + `jhub-apps` + `jupyterlab-jhub-apps` + `nebari-jupyterhub-theme`), `airflow` 3 (`KubernetesExecutor` + `S3DagBundle` + `oauth2-proxy` + post-Dec-2026 CVE pins), optional `packages/platform-autosys-proxy/`, and `superset` 6.1.
   - **Wave 3 (`3A–3B`):** `nebari-frames` and namespace-scoped `provenance-collector`.
   - Every story spec MUST include a completed **Feature Flag Pre-Build Gate**, dual-state (`ON`/`OFF`) TEA test spec, and explicit verification commands.

---

## 6. Final Verification & Single PR Delivery
1. Run `pixi run bmad-method status` and any repo linters/validators; fix all warnings or schema errors.
2. Run `git status` and `git diff --stat` to confirm **zero** unintended changes to `knowledge-packs`, `pipeline-workbench`, or `machine-setup`.
3. Commit all artifacts cleanly on `plan/governed-analytics-bmad-73` and open **one single PR** titled `plan(governed-analytics): complete BMAD 7.3 dream-to-spec package (2026.12.28.0)` containing:
   - Summary of locked ADRs and any assumptions/discrepancies discovered in `local-recipes`
   - Wave breakdown and total epic/story count in `tickets.toml`
   - Exact command to kick off **Wave 0** building.