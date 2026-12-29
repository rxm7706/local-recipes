---
title: "Design system: pyforge-governed-analytics"
template: ux-system
version: 1.0.0
status: draft
created: "2026-12-28"
updated: "2026-12-28"
produced_by: "bmad-agent-ux-designer (Sally) via bmad-facilitate, headless"
sources:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/research-governed-analytics-stack/research-governed-analytics-stack.md
---

# Design system: pyforge-governed-analytics

## Table of Contents

Design brief and foundation · Visual identity and tokens · Information architecture · Component and state patterns · Wireframe
descriptions · Interaction and accessibility · Key system flows · Artifacts and handoffs · Open questions · Assumptions

## Design brief and foundation

**Form factor.** A web portal (the existing Django app) that is the front door, plus four upstream web UIs it hands off to —
JupyterLab/JupyterHub with jhub-apps, Airflow 3, Superset 6.1, nebi — and two CLIs (`skillsctl`, `nebi`). The product designs the
portal and the theme; it does **not** restyle Airflow, Superset or nebi beyond their supported branding settings (pristine upstream,
INV-8).

**Inheritance.** The portal inherits the Django app's existing base template. JupyterHub and jhub-apps take
`nebari-jupyterhub-theme`; its tokens are mirrored below so the portal and the hub look like one product. Superset and Airflow get
only logo, app name and the primary colour through their own config.

**Who.** Priya (data scientist), Dev (data engineer), Lena (BI analyst), Omar (operator), Ade (security reviewer), Kai (agent user) —
PRD § Personas.

**Design principles.**

1. **One sign-in, then out of the way.** The portal never asks for a password; it hands off to the IdP and back.
2. **Show only what a person may open.** A tile that the user's groups do not allow is absent, not disabled.
3. **Say what runs.** Every service page links to its inventory row.
4. **Degrade loudly, never blankly.** A down dependency shows a named state, never an empty page or a stack trace.

## Visual identity and tokens

`DESIGN.md` tokens (the portal's CSS variables; the theme's are mapped to the same names):

| Token | Value | Use | Contrast on `--ga-surface` |
|---|---|---|---|
| `--ga-surface` | `#FFFFFF` | page background | — |
| `--ga-ink` | `#1B1B1F` | body text | 16.9:1 |
| `--ga-ink-muted` | `#55565C` | secondary text | 7.4:1 |
| `--ga-primary` | `#0B5CAD` | links, primary buttons | 6.6:1 |
| `--ga-primary-ink` | `#FFFFFF` | text on primary | 6.6:1 on primary |
| `--ga-ok` | `#1E7A3C` | healthy state | 5.4:1 |
| `--ga-warn` | `#8A5A00` | degraded state | 5.9:1 |
| `--ga-error` | `#B3261E` | failed state | 6.5:1 |
| `--ga-focus` | `#0B5CAD` 3px outline, 2px offset | focus ring | ≥ 3:1 against adjacent |
| `--ga-radius` | `6px` | cards, inputs | — |
| `--ga-space-1..6` | `4, 8, 12, 16, 24, 32px` | spacing scale | — |
| `--ga-font` | system UI stack | all text | — |

State colours are never the only signal: each state also carries an icon and a word (OK / Degraded / Down / Unknown).

## Information architecture

```mermaid
flowchart TD
  Home["Portal home (app.&lt;domain&gt;)"] --> Tiles["Service tiles (group-filtered)"]
  Tiles --> Hub["JupyterHub (jupyter.&lt;domain&gt;)"]
  Tiles --> Apps["Apps gallery (jhub-apps)"]
  Tiles --> Airflow["Airflow (airflow.&lt;domain&gt;)"]
  Tiles --> Superset["Superset (superset.&lt;domain&gt;)"]
  Tiles --> Nebi["Environments (nebi.&lt;domain&gt;)"]
  Tiles --> Skills["Skills (skills.&lt;domain&gt;)"]
  Home --> Inventory["Package inventory (/platform/inventory/)"]
  Home --> Status["Platform status (/platform/status/)"]
  Home --> Admin["Admin (/platform/admin/) — operators only"]
  Admin --> Flags["Flags (django-waffle)"]
  Admin --> Overlay["Overlay report (read-only)"]
  Home --> Provenance["Provenance (provenance.&lt;domain&gt;) — Wave 3B"]
```

Navigation exists only with `enable_nebari_portal_nav` ON; OFF, the Django app's current navigation is unchanged and the platform
pages are reachable by URL only to operators.

## Component and state patterns

| Component | Purpose | States | Selector contract |
|---|---|---|---|
| Service tile | Open a service | ok · degraded · down · unknown | `data-testid="tile-<service>"`, `data-state` |
| Group badge | Show why a tile shows | — | `data-testid="group-badge"` |
| Inventory table | Pods × packages | loading · loaded · empty · unavailable · mismatch row | `data-testid="inventory-table"`, rows `inventory-row-<pod>`, `data-mismatch="true"` |
| Status banner | Dependency state | hidden · degraded · down | `role="status"`, `data-testid="status-banner"` |
| Denied page | Not in an allowed group | — | `data-testid="denied"`, names the group needed, no stack trace |
| Sign-in hand-off | Leaving for the IdP | redirecting · error | `data-testid="signin-redirect"` |
| Flag panel (admin) | Show each flag, default and state | on · off | `data-testid="flag-<key>"` |
| Spawner env picker | Choose environment | static list · nebi list · nebi unavailable | `data-testid="env-option-<name>"` |
| Profile banner (desktop) | Say this is not the estate | shown on every portal page when `GA_PROFILE=desktop` | `role="status"`, `data-testid="profile-banner"`, text "Desktop profile: not the estate" |

**Empty, error and denied states.** Every list has an empty state with one sentence and one action. An unavailable dependency shows
"<Service> is not answering. Running work is not affected." with the time last seen. A denied page says which group grants access
and whom to ask (the overlay supplies the contact).

## Wireframe descriptions

**W1 Portal home (flag ON).** Header: product name left, user name and groups menu right, sign-out. Body: a grid of service tiles,
three per row on desktop, one per row under 640px; each tile has icon, name, one-line purpose, state chip. Below: "What runs here"
link to the inventory, "Platform status" link. Footer: release `2026.12.28.0` and overlay name.

**W2 Package inventory.** Filter bar (namespace, workload, package name). Table: pod, image digest (short), package count, mismatch
chip; expand a row to see packages (name, version, channel). Mismatch rows sort first. A notice when the API read is denied:
"Inventory unavailable: the portal cannot read pods right now." Page still 200.

**W3 Spawner (JupyterHub, themed).** Environment cards (static images, or nebi environments when the flag is ON), size choice from
the overlay's profiles, Start button. While starting: progress with the event log; on failure: the reason and a "try again".

**W4 jhub-apps launcher.** "Create app" with framework list; share panel lists groups only (no public switch in the estate overlay);
app cards with owner and shared-with.

**W5 Airflow and Superset entry.** The portal tile opens the upstream UI in the same tab; the user lands signed in via the gateway or
the app's OIDC. Airflow shows the DAG list; Superset the dashboard list. No iframe embedding in v1.

**W6 Admin.** Operators only: flags with prod default, current state, owner Story and cleanup date; overlay report (keys and
values, secrets shown as "set"/"unset"); links to the last acceptance and admission reports.

**W7 skillsctl device login (CLI).** Prints "Open <verification URL> and enter code ABCD-EFGH (expires in 10 min)"; then "Signed in
as <user> (groups: …)". On timeout: "Code expired; run `skillsctl login` again." Exit codes documented.

**W8 Desktop developer experience (operator steer 5).** The developer's surface is a terminal, then a browser.

- `pixi run dev-init` prints one line per step and ends with what to run next:
  `✓ .ga-dev created · ✓ secrets generated · ✓ portal migrated · ✓ hub migrated · ✓ airflow migrated · ✓ superset migrated ·
  ✓ admin seeded (admin / printed once) · next: pixi run dev-up`. A failed step names the service, the log file under `.ga-dev/logs/`
  and one action ("Port 8081 is in use by PID 4242; stop it or set GA_HUB_PORT").
- `pixi run dev-up [service…]` opens process-compose's terminal view: one row per process with state (pending · running · ready ·
  failed), restarts and port; `F3` shows the process's description. When every process is ready it prints
  `Open http://localhost:8000/ · stop with Ctrl-C · reset with pixi run dev-reset`.
- `localhost:8000` is the portal home of W1 with the profile banner across the top, every tile reachable, and a "What this desktop does
  not prove" link to the developer guide's list (pyforge-governed-analytics:AD-25). Option B adds a sign-in page with the seeded identities named.
- `pixi run dev-test` prints the selection first ("running 58 scenarios on local; 97 deselected, each listed with its reason"), then
  progress, then the report path.
- `pixi run dev-reset` asks "Delete .ga-dev (databases, stores, secrets)? [y/N]" unless given `--yes`.

## Interaction and accessibility

- WCAG 2.2 AA on the portal, admin and theme pages: focus visible (2.4.7), target size ≥ 24px (2.5.8), no drag-only interaction,
  headings in order, every table with headers and caption.
- Keyboard: every tile reachable by Tab, opened by Enter; the inventory filter by `/`.
- Live regions: status banner `role="status"`; spawn progress `aria-live="polite"`.
- Reduced motion respected; no auto-refresh faster than 30 s on the inventory.
- Copy: plain words; service names as their upstream names; errors say what happened, what still works, and what to do.

## Key system flows

**F1 Portal sign-in (UJ-1).**

```mermaid
sequenceDiagram
  actor P as Priya
  participant Pt as Portal (Django)
  participant IdP as Corporate IdP
  P->>Pt: GET /
  Pt-->>P: 302 to IdP (PKCE)
  P->>IdP: authenticate (corporate MFA)
  IdP-->>Pt: code -> tokens (groups claim)
  Pt->>Pt: map OIDC_GROUPS_CLAIM to groups
  Pt-->>P: home with tiles for her groups
  Note over Pt: flag OFF -> legacy login page
  Note over Pt: a state-changing request without a CSRF token is refused
  Note over Pt: a signed-in session expires after 12 hours
```

The portal refuses a state-changing request that lacks a CSRF token, in both switch states (GOVANL-REQ-80, GOVANL-REQ-81).
A signed-in portal session expires after 12 hours (GOVANL-REQ-82). Story 231.1 owns the scenarios PRT-09 to PRT-12.

**F2 Launcher: spawn and app (UJ-2, UJ-3).**

```mermaid
flowchart LR
  A[Tile: JupyterHub] --> B{Signed in at hub?}
  B -- no --> C[GenericOAuthenticator -> IdP] --> D
  B -- yes --> D[Spawner: pick environment]
  D --> E{ENABLE_NEBI_DYNAMIC_ENVS}
  E -- ON --> F[nebi environments]
  E -- OFF --> G[static images]
  F --> H[KubeSpawner: pod in platform-compute as workload-runner]
  G --> H
  H --> I[JupyterLab] --> J[jhub-apps: create app] --> K[share with group]
```

**F3 Airflow and Superset entry (UJ-4, UJ-5).**

```mermaid
flowchart LR
  T1[Tile: Airflow] --> GW[oauth2-proxy: group check] --> AF[Airflow UI: FAB OAuth session]
  T2[Tile: Superset] --> SS[Superset: authlib OIDC] --> R[role from groups] --> DB[dashboard list]
  AS[AutoSys HTTP job] --> TK[client-credentials token] --> API[POST /api/v2/dags/id/dagRuns] --> RUN[DAG run in platform-compute]
```

**F4 Admin and inventory (UJ-6).**

```mermaid
flowchart TD
  O[Omar] --> INV[/platform/inventory/]
  INV --> K8S{Read pods via read-only Role}
  K8S -- ok --> M[Fetch each pod's /etc/pkg-manifest.json] --> CMP[Compare with lock] --> TBL[Table; mismatches first]
  K8S -- denied/timeout --> UN[Unavailable notice, HTTP 200]
  O --> ADM[/platform/admin/] --> FL[Flags with defaults] --> AUD[Change logged]
```

```mermaid
flowchart TD
  D[Desi: fresh clone] --> I[pixi run dev-init] --> M{each service migrates SQLite}
  M -- fail --> E[step names service, log, action]
  M -- ok --> U[pixi run dev-up] --> R{readiness probes}
  R -- port in use --> E2[names port and service]
  R -- ready --> B[localhost:8000 with profile banner]
  B --> A{flag enable_portal_local_oidc_provider}
  A -- off --> DA[dummy sign-in as seeded admin]
  A -- on --> OP[portal OIDC: ga-ds signs in once, hub/Airflow/Superset follow]
  B --> T[pixi run dev-test: local target, estate-only deselected and listed]
```

F5 above is the desktop flow (operator steer 5).

## Artifacts and handoffs

- **To TEA:** the selector contract above is the page-object contract; page objects are named `PortalHome`, `InventoryPage`,
  `AdminFlags`, `HubSpawner`, `AppsLauncher`, `AirflowHome`, `SupersetHome`, `NebiHome`, `DeniedPage`, and for the desktop
  `DesktopHome` (the portal home with `profile-banner`) and `LocalProviderSignIn`.
- **To dev:** tokens go in one CSS file in the portal plugin package; the theme maps its variables to `--ga-*`.
- **To architecture:** no iframe embedding (CSP `frame-ancestors 'self'` stays); hand-offs are same-tab navigations.

## Open questions

- Does the estate want the provenance page inside the portal or on its own route? (Wave 3B; own route assumed.)
- Contact text for the denied page: supplied by the overlay, value owed by the operator.

## Assumptions

- [ASSUMPTION] The existing Django base template allows a plugin to add navigation and pages.
- [ASSUMPTION] Token values are proposals; the estate's brand may replace them in the overlay.
