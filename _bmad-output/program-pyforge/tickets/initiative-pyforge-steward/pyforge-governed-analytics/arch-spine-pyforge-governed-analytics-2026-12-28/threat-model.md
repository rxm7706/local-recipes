---
title: "Security review and threat model: pyforge-governed-analytics"
template: security-review
version: 1.3.0
status: draft
created: "2026-12-28"
updated: "2026-12-28"
produced_by: "bmad-agent-architect (Winston) security-review via bmad-facilitate, headless; boundaries from security-and-hardening"
sources:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/research-governed-analytics-stack/research-governed-analytics-stack.md
---

# Security review and threat model: pyforge-governed-analytics

## Table of Contents

Scope and system · Architecture and data flows · Key request flows · Findings · Risk decisions · Remediation plan · Hardening
boundaries · Open questions

## Scope and system

The design in the architecture spine, at planning time. Method: STRIDE per trust boundary, then the `security-and-hardening`
three-tier boundaries applied to the product. Out of scope: the estate's managed services themselves, the IdP, and AutoSys internals.

**Assets.** Governed data reached from notebooks and tasks; service secrets (DB roles, S3 keys, OIDC client secrets, Fernet and Superset
keys); user identities and groups; the supply chain (recipes, locks, images); lineage and audit records.

**Trust boundaries.** TB1 internet/corporate network → OCP router. TB2 router → `platform-core` services. TB3 `platform-core` →
`platform-compute` (spawned user code). TB4 cluster → managed services. TB5 CI and JFrog → images. TB6 AutoSys → trigger route.

## Architecture and data flows

```mermaid
flowchart LR
  U[User browser / CLI] -->|TLS edge| R[OCP router]
  AS[AutoSys] -->|client-credentials JWT| R
  R --> GW[oauth2-proxy]
  GW --> NB[nebi]
  GW --> AF[Airflow API]
  R --> PT[Portal Django]
  R --> HUB[JupyterHub + CHP]
  R --> SS[Superset]
  R --> SK[skillsctl]
  HUB -->|KubeSpawner, namespaced Role| NBK[notebook pod / platform-compute]
  AF -->|KubernetesExecutor| TSK[task pod / platform-compute]
  NBK -->|NetworkPolicy allow-list| S3[(StorageGRID S3)]
  TSK --> S3
  PT --> PG[(Managed PostgreSQL)]
  AF --> PG
  HUB --> PG
  SS --> PG
  PT --> RD[(Managed Redis)]
  SS --> RD
  CI[CI build] -->|JFrog remotes only| IMG[internal registry]
```

## Key request flows

1. Browser sign-in: router → app or gateway → IdP (PKCE) → app session; groups from `OIDC_GROUPS_CLAIM`.
2. Spawn: hub creates a pod in `platform-compute` as `workload-runner`; CHP routes the user's traffic to it.
3. AutoSys trigger: AutoSys gets a client-credentials token → M2M route (oauth2-proxy bearer mode) → Airflow `dagRuns`.
4. Build: CI resolves only through JFrog remotes and the local channel → image with manifest → internal registry.

## Findings

| Id | Boundary | STRIDE | Threat | Severity | Control in the design | Test |
|---|---|---|---|---|---|---|
| T-1 | TB3 | E | User code in a notebook reads platform secrets via the service account token | critical | `workload-runner` without token mount, no RoleBinding; separate namespace (pyforge-governed-analytics:AD-4) | E08-L03 (GOVANL-REQ-43) `@security` |
| T-2 | TB3 | I | Notebook pod reaches PostgreSQL or Redis of platform services | high | default-deny NetworkPolicy; compute allow-list excludes core DBs | E02-L09 (GOVANL-REQ-18) |
| T-3 | TB3 | E | Hub or scheduler Role abused to read secrets in compute | high | Role without `secrets` verbs (BRD § 4.3) | admission tier policy check |
| T-4 | TB1 | S | Email claim spoofing maps to another user | high | never email without `email_verified`; oauthenticator ≥17.4.0 (CVE-2026-33175) | E08-L01 (GOVANL-REQ-41) |
| T-5 | TB6 | S/R | Forged or replayed trigger starts DAGs | high | JWT validation with audience and group; Idempotency-Key in the proxy; audit log | E09-L07 (GOVANL-REQ-56), E10 |
| T-6 | TB2 | E | Airflow CVEs (Dec 2026) — task-to-API escalation (core CVE-2026-49298, provider CVE-2026-27173, CVE-2026-120353), Amazon provider CVE-2026-42526 and CVE-2026-68872; the BRD's FAB token CVEs are unconfirmed in OSV | critical | floors in pyforge-governed-analytics:AD-17 (core ≥3.4.1, cncf-kubernetes ≥11.0.0, fab ≥3.11.2 as a precaution, amazon ≥9.34.0) | lock audit |
| T-6b | TB2 | E | pillow 13.0.0 CVE-2026-137940 (no fix yet) in a shared image | medium | Superset's own lock resolves pillow 12.x (`<13`); other images rebuild when a fix lands (OKR-6) | lock audit; watch item |
| T-7 | TB3 | E/I | A published jhub-app runs as its creator and is opened by others | high | public sharing off; group sharing; app pods are compute pods (pyforge-governed-analytics:AD-21) | E08-L04 (GOVANL-REQ-44) |
| T-8 | TB5 | T | Dependency confusion or a public pull during build | high | JFrog remotes only; offline build test; locks with hashes (pyforge-governed-analytics:AD-5, pyforge-governed-analytics:AD-7) | E01-L03 (GOVANL-REQ-3) |
| T-9 | TB5 | T | Malicious change in vendored upstream | medium | pinned commits; `sync-upstream.sh --verify`; review on sync (pyforge-governed-analytics:AD-23) | E01-L06 (GOVANL-REQ-6, GOVANL-REQ-7) |
| T-10 | TB2 | I | Superset default `SECRET_KEY` | high | refuse to start on default (E11-L03 (GOVANL-REQ-63)); Superset ≥6.0.0 CVEs | E11-L03 (GOVANL-REQ-63) |
| T-11 | TB2 | I | Inventory page leaks internal image digests to all users | low | inventory behind `enable_nebi_pkg_inventory` and the operator group | E06-L03 (GOVANL-REQ-34) |
| T-12 | TB4 | I | S3 keys over-scoped across prefixes | medium | one key per prefix per consumer (overlay schema) | overlay check |
| T-13 | TB2 | D | Hub restart drops all sessions | medium | split CHP (pyforge-governed-analytics:AD-9) | E08-L02 (GOVANL-REQ-42) |
| T-14 | TB2 | T | Lineage objects overwritten (S3 append) | medium | one object per event (pyforge-governed-analytics:AD-19) | E09-L04 (GOVANL-REQ-53) |
| T-15 | TB1 | I | Notebook outputs with data committed to GHE | medium | nbstripout git filter (pyforge-governed-analytics:AD-11) | E08-L06 (GOVANL-REQ-46, GOVANL-REQ-47) |
| T-16 | TB2 | E | nebi alpha bug exposes workspaces | medium | behind gateway with groups; catalogue only (pyforge-governed-analytics:AD-20) | E04-L03 (GOVANL-REQ-25) |
| T-17 | TB2 | E | Portal inventory reaches compute pods' health ports | low | NetworkPolicy allows portal → health port only; `pods/exec` never granted (pyforge-governed-analytics:AD-24) | E06-L05 (GOVANL-REQ-36) |
| T-18 | TB1 | S | Test identities from CI leak into the estate | medium | separate realm; deployed target uses IAM-issued users from the runner vault (pyforge-governed-analytics:AD-15) | review |
| T-19 | TB1 | S/E | A desktop setting (dummy sign-in, local OIDC provider, SQLite, file store) reaches the estate | high | pyforge-governed-analytics:AD-26 refusal outside `desktop`; overlay check rejects desktop keys | E14-L02 (GOVANL-REQ-69) (DSK-02, DSK-03, DSK-17) |
| T-20 | TB1 | I | A desktop service is reachable from the network the laptop is on | medium | every process binds 127.0.0.1 (pyforge-governed-analytics:AD-27) | DSK-08 |
| T-21 | TB1 | I | The desktop's generated secrets or the local provider's key are committed | medium | generated by `dev-init` into git-ignored `.ga-dev/`; warden scan (INV-11) | DSK-01 review; warden |
| T-22 | TB1 | R | A desktop run is offered as evidence for an estate-only control | medium | `@estate_only` scenarios never run on `local`; the trace gate reads only `microshift`/`deployed` results (pyforge-governed-analytics:AD-25) | DSK-23 |
| T-23 | TB2 | T | A cross-site request changes portal state | high | CSRF token on every state-changing portal request; refuse when omitted (GOVANL-REQ-80, GOVANL-REQ-81) | PRT-09, PRT-10 |
| T-24 | TB2 | S | A signed-in portal session lives without a bound | medium | session expires after 12 hours (GOVANL-REQ-82) | PRT-11, PRT-12 |

## Risk decisions

- T-7 is accepted with controls: creator-permission apps are upstream design; the estate removes public sharing.
- T-16 is accepted for the pilot with nebi behind the gateway and off the spawn path; revisit when nebi leaves alpha.
- The desktop's single Unix user for every notebook server (`SimpleLocalProcessSpawner`) is accepted: the desktop has one developer, and
  multi-user isolation is an estate-only test (pyforge-governed-analytics:AD-25).
- Every other finding has a control and a test; none is accepted without one.

## Remediation plan

Each control lands in the Story the Test column names; the admission tier and the lock audit run on every PR from Wave 0. A finding
whose test is missing blocks its Story's `ready-for-dev`.

## Hardening boundaries (security-and-hardening, applied)

**Always.** TLS edge with HSTS on every route; input validated at the portal's and proxies' boundaries; parameterized SQL in every
package (the PostgreSQL git remote included); cookies `Secure` and, where the upstream allows, `HttpOnly` (Airflow behind a proxy keeps
its own setting; research Q4); authorization checked on every route, not only authentication.

**Ask first (operator).** Any change to the auth flows, a new external integration, a change to the group model, a new category of stored
data (the lineage receiver's DB is one; it is behind its flag).

**Never.** A secret in the tree, an image layer or a log; wildcard CORS; `eval` of user input in our packages; a route with
authentication but no group check.

## Security report address

The product's security report address is GitHub private vulnerability reporting on `rxm7706/local-recipes`
(operator F-02, 2026-12-28; GOVANL-REQ-88). Story 226.6 names it in the tree before the first image.

E-labels in the Test column (`E08-L03` and kin) are historical PRD line names. The live id is the
GOVANL-REQ id beside them.

## Open questions

- Will the IdP issue an audience-restricted token for the AutoSys client? (IAM)
- What retention does the estate require for OIDC audit and lineage? (operator; default 1 year and 90 days)
