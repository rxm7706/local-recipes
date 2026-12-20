---
title: 'Module-template is authoring-only and mybmad is an isolated sidecar never the console'
type: feature
ticket: 1
created: '2026-09-13'
status: done
context: []
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** The 2026-09-06 adoption register left `bmad-module-template` (row 11)
and `mybmad-dashboard` (row 13) at `skip`. The campaign wants both wielded.
mybmad's conda default (Better Auth passwords + launcher `pg_ctl`) would be a
second login and a second cluster if that were the estate path.

**Approach:** Flip both rows in one Story. module-template is **authoring
tool only** beside `bmad-builder`. mybmad is an opt-in sidecar that **uses
our Postgres and our auth**: same cluster as the host (or Epic 51 BYO),
Prisma confined to schema `mybmad`, same Keycloak/OIDC as `/console/`.
`src/platform/` grows no second login. mybmad is not `/console/`.

## Boundaries & Constraints

**Always:**
- Change rows 11 and 13 through this Story plus memlog on
  `spec-bmad-suite-lifecycle`; re-derive with `bmad-spec` (never hand-edit
  `SPEC.md`).
- Estate `DATABASE_URL` uses `schema=mybmad` (or `search_path=mybmad`).
- Estate login is Keycloak/OIDC (`COMPONENT_OIDC_*` issuer).
- Keep `retired-console-check` green. Keep Epic 44 `blocked` keys untouched.

**Never:**
- Never provision `bmad-module-template` into `.claude/skills/`.
- Never mount mybmad at `/console/` or replace django-pyforge.
- Never add login/allauth/Better Auth under `src/platform/`.
- Never let Prisma migrate Django's schema (`public` or current Liquibase
  schema).
- Never treat launcher-local Postgres + email/password as the wielded path.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Authoring a BMAD module | `bmad-builder` + template | Scaffold off-tree; `.claude/skills/` unchanged | `provision --module` of the template forbidden |
| Estate mybmad | platform/BYO Postgres + Keycloak | Sidecar on `schema=mybmad`; OIDC login | Missing schema or issuer is a named fail |
| Django migrate | existing Liquibase/Django | `public` (or current schema) unchanged | Prisma must not apply here |
| Dev without cluster | `mybmad up` local fallback | Local pg + Better Auth allowed **off** the register path | Must not be documented as wielded |
| `/console/` | browser | django-pyforge + OIDC unchanged | n/a |

</intent-contract>

## Code Map

- `adoption-register.md` rows 11 and 13.
- Lifecycle `.memlog.md` + `bmad-spec` re-derive of `SPEC.md` Non-goals.
- Chart / Liquibase: `CREATE SCHEMA mybmad` only (no Django models).
- `recipes/mybmad-dashboard/wrapper` launcher: overlay env `DATABASE_URL` +
  OIDC client; do not modify `src/platform/` auth adapters.
- Steward / `bmad-builder` docs for the template path.

## Acceptance Criteria

1. Register row 11 is `wield (authoring tool only)`; row 13 is `wield (sidecar: estate Postgres schema mybmad + estate OIDC)`.
2. Lifecycle SPEC Non-goals re-derived to that consume contract.
3. No `/console/` mount; no second login in `src/platform/`; `retired-console-check` green.
4. Prisma applies only in schema `mybmad` on the estate cluster.
5. mybmad estate login is Keycloak/OIDC, not Better Auth passwords.
6. `pipeline-truth` `wired` agrees with the register.
7. django-pyforge chrome can show mybmad (switcher and/or embed) under the same OIDC session; it is not a ninth station and not `/console/`.
8. Ledger key `52-1-module-template-is-authoring-only-and-mybmad-is-an-isolated-sidecar-never-the-console` exists; this Story does not self-close as `done` in the mint commit.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** landed on `main` as `50504e52e9` (2026-09-13, "Merge pull request #1332 from rxm7706/steward-52-1-impl"). Ledger row `52-1-module-template-is-authoring-only-and-mybmad-is-an-isolated-sidecar-never-the-console: done`.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/specs/spec-bmad-suite-install-class-wiring/install-class-playbook.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/specs/spec-bmad-suite-lifecycle/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/specs/spec-bmad-suite-lifecycle/SPEC.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/specs/spec-bmad-suite-lifecycle/adoption-register.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/python-foundry-cutover/cutover.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/sprint-status-ledger.yaml`, `src/platform/db/changelog/changes/pyforge-mybmad-1-schema.sql`, `src/platform/db/changelog/changes/pyforge-mybmad-2-app-role-grants.sql`, `src/platform/db/changelog/db.changelog-master.yaml` (+9 more)
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- frontmatter `status` `backlog` → `done` (ledger row `52-1-module-template-is-authoring-only-and-mybmad-is-an-isolated-sidecar-never-the-console: done`).
- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 52.1)

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-steward
STEWRD-CAP-124..126; spec-pyforge-steward STEWRD-CAP-30 (register rows 11 and 13)
**Note:** Wielded path is consume, not isolate. Same `DATABASE_URL` host as
the platform (self-hosted or Epic 51 BYO), `?schema=mybmad`. Same
`COMPONENT_OIDC_*` / Keycloak issuer. Forbidden: second cluster as the
register path; Prisma in Django's schema; Better Auth passwords as estate
login; new login code under `src/platform/`; mount at `/console/`.
**Surface:** `adoption-register.md` rows 11 and 13; lifecycle `.memlog.md` +
`bmad-spec` re-derive of Non-goals; chart/Liquibase (or equivalent) creates
schema `mybmad` only; launcher overlay env for `DATABASE_URL` + OIDC client;
steward docs beside `bmad-builder`. Never `steward provision --module` for
the template.
**Given** rows 11 and 13 still read `skip` on the 2026-09-06 verdict **When**
this story lands **Then** row 11 is `wield (authoring tool only)` with wielder
steward / `bmad-builder`, and row 13 is `wield (sidecar: estate Postgres
schema mybmad + estate OIDC)` with hazard text naming the consume contract
**And** `bmad-spec` has re-derived `spec-bmad-suite-lifecycle` so Non-goals
name authoring-tool + consume-sidecar, not skips
**And** no route or Django include mounts mybmad at `/console/`;
`src/platform/` gains no second login; `retired-console-check` stays green
**And** Prisma migrations apply only in schema `mybmad` on the estate
Postgres; Django/Liquibase objects in `public` (or their existing schema)
are unchanged
**And** mybmad authenticates via the estate Keycloak/OIDC client (no estate
email/password Better Auth); a Keycloak client id for the sidecar is config,
not a new IdP
**And** `pipeline-truth`'s `wired` column still agrees with the register
(template remains unwired-as-module; mybmad remains a sidecar process)
**And** django-pyforge chrome can **show** mybmad (switcher tile and/or
embed) after the same OIDC session, as a surface — not station nine, not
`/stations/mybmad/`, not `/console/`; the process stays the sidecar
**Status:** done
