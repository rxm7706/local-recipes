---
title: A regulated estate runs governed notebooks, pipelines and dashboards on its own OpenShift, from one product it can also hand to the next estate
type: dream
owner: steward
# owner: the lead session's reading of the product pattern (steward ticket, Constraints): a product is a Spec unit
# under the station that owns it, and steward provisions and deploys. The operator confirms it with this plan.
status: dreamt
fold-exemption: different-lifecycle   # a product with its own users and releases, which no station's chain can
                                      # carry as a dated entry; the same reading as pyforge-machine-setup.
---

# A regulated estate runs governed notebooks, pipelines and dashboards on its own OpenShift

> **Seed Dream.** Captured on 2026-12-28 from the operator's brief of that day and from the business requirements
> document the operator gave with it, *Nebari on OCP — Path A: Zero-Helm* (copied verbatim to
> `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/seed-brd-nebari-ocp-path-a-zero-helm.md`).
> `governed-analytics` is the working name the operator gave. Produced by `bmad-agent-analyst` (Mary) through
> `bmad-facilitate`, headless, with no template.

**Words used here.** The *operator* is the person who commissions this product. The *estate* is the operator's
own repositories; this one holds the estate's plans. A *station* is one of the estate's work areas; *steward* is
the station that provisions and deploys, and it holds the pattern for products. A *Spec unit* is one product's
requirement lines inside a station's Spec. The *client estate* is the regulated enterprise the product is first
deployed into: Red Hat OpenShift 4.x under the `restricted-v2` security context constraint, Managed PostgreSQL,
NetApp StorageGRID S3, Managed Redis, JFrog Artifactory, GitHub Enterprise, AutoSys and a corporate OpenID
Connect provider. The *core* is what any estate can take; an *overlay* is what one estate adds. A *wave* is one
step of the delivery the BRD lays out (Wave 0 to Wave 3). *Zero-Helm* means no Helm chart and no Tiller: images
are built from a `pixi.lock`, and manifests are applied with `oc apply -k`.

## The Dream

A data scientist at the client estate signs in once, with the company login. A portal shows her what she may
use: a notebook server, a pipeline scheduler, a dashboard tool and the packages the estate has approved. She
opens a notebook. Its environment is built from a lock file that names each package, and each package came from
the estate's own Artifactory, built from a recipe the estate can read. She commits her notebook to GitHub
Enterprise; its outputs are stripped before they leave her server.

She deploys the notebook as an app from the same launcher. A pipeline that runs her model each night is started
by the batch scheduler the estate already trusts, AutoSys, which calls one endpoint. The pipeline's runs are
recorded where an auditor can read them. A dashboard reads the results, and the people who may see it are the
people the company directory says may see it.

Nothing she touched runs with a privilege the platform team cannot explain. The pods that run her code have no
token for the cluster's API. The database, the object store, the cache and the login are the estate's own,
managed by the teams that already manage them.

Six months later a second regulated company wants the same thing. The product team gives it the core. The new
estate writes one overlay that names its own services, and applies it. No line of the core changes.

## Why now

**The client estate needs it.** The BRD records an estate where Helm is not permitted, the cluster runs
`restricted-v2`, and every package must come through Artifactory. Nebari, as shipped, assumes Helm and a cloud
it provisions itself. The estate needs the same experience without either.

**The parts exist.** The operator's brief names them: JupyterHub with jhub-apps, Airflow 3, Superset 6.1,
OpenLineage, the conda-forge and rattler-build supply chain, nebi, skillsctl, zot and oauth2-proxy. This
repository already holds local recipes for 40 of the 48 packages the BRD lists (the research digest, R2).

**The operator asked for one plan.** The brief of 2026-12-28 asks for "a complete BMAD 7.3 planning package"
with a dual mandate: "estate deployment" and "a reusable product with a strict boundary".

## What is real

- The BRD of the client estate, 805 lines, with eleven architecture decisions, seven open questions, a service
  registry, a tenancy table, a package inventory of 48 rows, two worked recipes and a delivery plan in waves.
- Local recipes in `recipes/` for most of the stack, at versions the research digest lists; some are older than
  the BRD's floors (Airflow 3.3.0 against a floor of 3.4.1; Superset 4.1.2 against 6.1.0).
- The estate's product pattern (steward's ticket, Constraints): a product has its own code root under
  `src/domains/<slug>/`, its own manifest, lock and tests, and imports nothing from the estate.

## Operator rulings

The operator's brief of 2026-12-28 locks these defaults. Each becomes an accepted decision of the architecture
spine (ADR-01 to ADR-11).

1. **Identity.** A generic corporate OpenID Connect provider; no Keycloak. Keycloak is an optional Kustomize
   overlay only. (OQ-01)
2. **Device login and groups.** The OAuth 2.0 device authorization grant (RFC 8628) for command-line tools, and
   flat `groups` claims; the estate overlay maps its claim name through `OIDC_GROUPS_CLAIM`. (OQ-02)
3. **Zero-Helm.** `Containerfile.pixi-ubi9` and `oc apply -k`. (OQ-03)
4. **Namespaces.** Two namespaces, `platform-core` and `platform-compute`, as the target; a single-namespace
   overlay as the fallback. A `workload-runner` service account with no privilege, and network policies, in both
   modes. (OQ-04)
5. **Scheduling.** Two tiers: AutoSys starts Airflow 3 runs (KubernetesExecutor, S3 DAG bundles, `schedule=None`,
   behind oauth2-proxy, with the CVE pins of December 2026). An optional AutoSys proxy package. (OQ-05)
6. **Git.** GitHub Enterprise with jupyterlab-git, nbdime and nbstripout by default; an optional PostgreSQL Git
   remote behind `enable_pg_git_remote=False`. (OQ-06)
7. **Lineage.** Airflow 3 assets and an S3 OpenLineage JSONL sink by default. An optional bounded receiver behind
   `enable_openlineage_receiver=False`, which drops partitions after 90 days and has no graph view of its own.
   Marquez leaves Wave 2; `ilum-cloud/marquez` is optional in Wave 3. (OQ-07)
8. **Agent skills.** skillsctl first, in Wave 1; nebari-frames in Wave 3. (OQ-08)
9. **Superset.** Superset 6.1 from a hybrid `pixi.toml`: compiled dependencies from conda-forge, and
   `apache-superset==6.1.0` from the Artifactory PyPI mirror. Wave 0 does not wait for a Superset built purely
   from conda-forge. (OQ-09)
10. **Desktop profile.** A developer runs every Wave 1–2 service on one computer, Linux or macOS natively and
    Windows through WSL2, from pixi and conda-forge tooling alone: process-compose for the services, SQLite for
    each metadata store, a local cache, a folder for storage, a local channel and lineage written to files. It is
    a third profile beside the base deploy and the estate overlay; the core reads its backing services from
    settings and holds no desktop branch. What only the estate can prove (restricted-v2, the namespace split,
    KubernetesExecutor, KubeSpawner, multi-user isolation, S3 semantics, SQLite at load) stays estate-only.
    (Operator steer 5, 2026-12-28)
11. **Single-review form.** The operator, 2026-12-28 at 16:06 and 17:02: "accepting one independent review of the whole package - I accept." That is the named exception for Level 1 line 2.
12. **Approval of release v1's Stories.** The operator, 2026-12-28 at 16:06 and 17:02: "Approve the new stories. The first release grows from 37 stories to about 40 -I Approve." The wording that stood at commit `f70651f5b` is approved for all 40 v1 Stories; each then reads `refined: true`. Wave 3 Stories 237.1 and 238.1 stay unapproved outlines. Building still needs the separate release yes.
13. **Name.** The operator, 2026-12-28 at 17:23-17:30: YES — name `pyforge-governed-analytics`, prefix `GOVANL` confirmed.
14. **Namespaces.** The operator, 2026-12-28 at 17:23-17:30: YES — two namespaces `platform-core` / `platform-compute`; the single-namespace overlay is kept as fallback.
15. **Admission host.** The operator, 2026-12-28 at 17:23-17:30: NO privileged containers on CI runners; `restricted-v2` admission checks run in a client test namespace on a real cluster.
16. **Deployed identities.** The operator, 2026-12-28 at 17:23-17:30: estate IAM issues the `deployed` test users (one per role group) and one client-credentials client, stored only as CI secrets, never committed; until issued, `deployed` scenarios stay unrun while `ci`, `microshift` and `local` run.
17. **Feedstock bumps.** The operator, 2026-12-28 at 17:23-17:30: HOLD all feedstock bump submissions; v1 builds from the local recipes in PR #61. Feedstock bumps remain a later operator call.
18. **Harness and the release yes.** The operator, 2026-12-28 at 17:23-17:30: the harness is `marshal factory dispatch`. The final yes for the release is HELD until CI on the head is green and PR #61 then PR #62 are merged. The release yes is not given.
19. **Desktop sign-in.** The operator, 2026-12-28 at 17:23-17:30: option A (dummy) is the default; option B stays available behind `enable_portal_local_oidc_provider`, default FALSE; WSL2 is the only Windows path (NFR-14).

## What it looks like when real

- A person signs in once with the company login, on the web or from a terminal by device code, and sees only
  what their groups allow.
- Every image is built from a lock file, from packages the estate's Artifactory serves; the build needs no other
  network.
- Every manifest applies with `oc apply -k` under `restricted-v2`; no pod that runs user code can call the
  cluster's API.
- AutoSys starts a pipeline through one authenticated call and reads its end state.
- Lineage of every pipeline run is in the object store as JSON lines, readable by an auditor without a new
  service.
- A second estate deploys the core by writing one overlay; a check proves the core holds no estate name.

## Constraints

- The product is a Spec unit of steward (`pyforge-governed-analytics`), with id prefix `GOVANL`.
- Its code, when it is built, lives under `src/domains/pyforge-governed-analytics/` and imports nothing from the
  estate (the product pattern).
- A version is `YYYY.M.D`, unpadded, and its tag is `pyforge-governed-analytics-YYYY.M.D`. The operator's brief
  writes `2026.12.28.0`; the plan records both (see the PRD, Assumptions).
- Infrastructure topology is decided in the architecture and expressed in Kustomize overlays, never in runtime
  feature flags.
- No production code, image or package is made by this plan.

## Non-goals

- Not a replacement for Nebari on a public cloud; the product targets an estate that already runs OpenShift.
- Not a new identity provider, database, object store or scheduler: the estate's own are used.
- Not a custom lineage graph user interface.
- Not a Helm chart, an operator or a cluster-scoped controller.

## Open questions

1. Which estate team owns the corporate OIDC client registration, and how long does it take? (BRD OQ-01)
2. Does the client's OIDC provider support the device authorization grant? (BRD OQ-02)
3. Answered 2026-12-28: the estate uses two namespaces, `platform-core` and `platform-compute`; the single-namespace overlay stays the fallback. (BRD OQ-04)
4. Can the client's AutoSys agents reach an HTTPS endpoint inside the cluster? (BRD OQ-05)
5. Is the conda-forge path for nebi and jhub-apps fast enough for Wave 0, or do recipes stay staged locally?

## Kinships

- `pyforge-machine-setup` and `pyforge-pipeline-workbench`: sibling products under steward; the same pattern.
- `docs/dreams/pyforge-steward.md`: the product pattern itself.

## Realization log

- 2026-12-28: Seed Dream captured; the full BMAD 7.3 planning package written in the same change.
- 2026-12-28: The Spec unit `pyforge-governed-analytics` joins steward's initiative with GOVANL-CAP-1 to GOVANL-CAP-13 and Epics 226 to 238 (31 Stories, each refined: false until the operator approves its wording). Story 226.1 is delivered by the companion recipes PR.
- 2026-12-28: Operator steer 5 adds the desktop developer profile (ruling 10): GOVANL-CAP-14 and Epic 239 (Stories 239.1 to 239.8, Waves 1A to 2D), INV-13 in the PRD and pyforge-governed-analytics:AD-25 to pyforge-governed-analytics:AD-28 in the spine.
- 2026-12-28: Review-fix pass after the independent review of PR #62. The unit now holds Epics 226 to 239, 42 Stories, 40 in release v1. Stories 226.6, 227.6 and 236.2 are new and stay `refined: false` until the operator approves their wording. The 37 v1 Stories that stood at commit `5722db13c` are approved; wording changes on 227.1, 226.3, 226.5, 231.1 and 236.1 stay `refined: false` until re-approved. The operator still confirms the single-review form of Level 1 line 2. AD-8 installs Superset from the local `superset` 6.1.0 recipe, hybrid lock as fallback. The security report address is GitHub private vulnerability reporting on `rxm7706/local-recipes`.
- 2026-12-28: Operator answers at 16:06 and 17:02. "Approve the new stories. The first release grows from 37 stories to about 40 -I Approve. accepting one independent review of the whole package - I accept." All 40 v1 Stories are approved at commit `f70651f5b` and read `refined: true`. Wave 3 Stories 237.1 and 238.1 stay unapproved outlines. The single independent review of the whole package is the named exception for Level 1 line 2. Building still needs the release yes.
- 2026-12-28: Operator questionnaire at 17:23-17:30. Asks 2, 4, 5, 6, 7 and 11 are answered (rulings 13 to 17 and 19). Ask 10 names `marshal factory dispatch` and holds the release yes until CI on the head is green and PR #61 then PR #62 are merged. GOVANL-REQ-12 now admits every rendered manifest in a client test namespace on a real cluster. CI starts no privileged container.
