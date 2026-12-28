---
title: "Press release and hard questions: pyforge-governed-analytics"
template: prfaq
version: 1.3.0
status: draft
created: "2026-12-28"
updated: "2026-12-28"
produced_by: "bmad-agent-analyst (Mary) via bmad-facilitate, headless"
sources:
  - docs/dreams/pyforge-governed-analytics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/brief-pyforge-governed-analytics-2026-12-28/brief-pyforge-governed-analytics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/research-governed-analytics-stack/research-governed-analytics-stack.md
---

# Press release and hard questions: pyforge-governed-analytics

Written as if Wave 2 had shipped in the first estate. It is a test of the promise, not an announcement; nothing here is quoted from a
real user, and nothing is published.

## Press release

### Data teams get notebooks, pipelines and dashboards inside the firewall, in minutes, with nothing the security team has to take on trust

**Data scientists, engineers and analysts in a regulated estate sign in with their corporate login and start work the same day;
the platform team can show exactly what runs in every pod.**

Today the governed-analytics platform opened to data teams in the estate's OpenShift namespaces. It gives them notebooks, published
apps, scheduled pipelines and dashboards, all running under the cluster's strictest default security profile, all built from packages
the estate's own artifact proxy served.

Until now a data scientist who asked for a notebook environment waited weeks, then got one that drifted from the next person's. A
pipeline needed a second scheduler beside AutoSys. Each new tool came as a chart that wanted privileges the namespace would not give,
so it was refused, and teams worked on laptops instead.

Now Priya signs in with the login she already uses, picks a team environment, and has a notebook in under five minutes. She commits to
the company's GitHub Enterprise with outputs stripped automatically. Dev's pipeline starts when AutoSys says so, on the business
calendar, and its lineage lands next to its logs. Lena's dashboard shows each person only what their groups allow.

"The security review used to be a meeting," said the platform lead. "Now it's a test report: every user journey runs against the
deployed platform on every release, and every pod lists its packages."

From the user's side nothing is new to learn: the corporate login, JupyterLab, Airflow's UI, Superset. Underneath, every service is a
plain manifest, every image is built from a lock, and user code runs with no rights at all.

"I didn't have to file a ticket to get an environment. I picked one and it was there," said a data scientist in the pilot group.

Teams in the estate open the portal at its corporate address and sign in. Another estate takes the core and writes one overlay.

## Customer FAQ

**CF-1. We already have laptops and a shared JupyterHub somewhere. Why switch?**
Because the laptop and the old hub can't touch governed data or the scheduler, and nobody can say what's installed on them. This one
runs where the data is allowed, with the packages listed.

**CF-2. What happens to my work if this platform is shut down?**
Code is in GitHub Enterprise; notebooks and outputs are in S3; environments are lock files. Nothing lives only in the platform.

**CF-3. Can I install a package myself?**
In a notebook session, yes, from the estate's mirror; to make it lasting, you ask for it in a team environment through nebi, where it
is locked and listed. Arbitrary internet installs are not possible — that is the point.

**CF-4. Will my AutoSys jobs need rewriting?**
No. An AutoSys HTTP job calls one endpoint with the DAG id; AutoSys keeps the calendar, dependencies and alerting.

**CF-5. Can I share a published app with the whole company?**
Not by default. Apps run with the creator's permissions, so the public-sharing switch is off in this estate; sharing is by group.

**CF-6. What if the corporate IdP is down?**
New sign-ins fail with a clear page; running notebooks keep working until their session ends.

**CF-7. (The one we hoped nobody asks) Some of these parts are young. Is nebi production software?**
Its own README says alpha. So the platform treats nebi as a catalogue: images are built from locks without it, and its portal
entry is off in production until the operator turns it on. If nebi fails, notebooks still start.

## Internal FAQ

**IF-1. What is the hardest technical problem?**
Running everything under `restricted-v2` with no fixed UID and group 0 writable paths, including JupyterHub's spawner and Airflow's
KubernetesExecutor in a second namespace. The admission tier proves it in a client test namespace on a real cluster before any client deploy; CI starts no privileged container.

**IF-2. What does nobody yet know how to build?**
Nothing fundamental; the unknowns are fit: whether the IdP issues a flat `groups` claim and supports the device grant, whether the client
grants two namespaces (answered 2026-12-28: two, with the single-namespace overlay as fallback), and CI runners start no privileged container (answered 2026-12-28: admission in a client test namespace). Remaining fit: claim mapping or a Keycloak overlay.

**IF-3. What are the dependencies outside this team?**
The OCP team (namespaces, quotas), IAM (client registrations, groups), the DBA team (databases and roles), the storage team (buckets
and keys), JFrog admins (remotes and virtual repos), and AutoSys admins (HTTP jobs). Each is an operator act listed in the
ready-to-build file.

**IF-4. What does it cost to run?**
No licences. The Airflow control plane is the heaviest always-on piece (≈ 2.5–4.5 GiB, BRD § 2.2). Managed services are already paid
for.

**IF-5. What kills this?**
A critical CVE in a component with no fixed conda-forge build in time. The supply chain answers it: local recipes at pinned versions
when a feedstock lags (operator ruling), and the image rebuilds from the lock.

**IF-6. Realistic timeline?**
Wave 0 is the long pole: about 20 packages need a staged or refreshed recipe, and the test harness must stand first. Waves 1 and 2
follow per wave, each ending in its acceptance journeys. No date is promised before Wave 0 lands.

**IF-7. Why not buy OpenShift AI?**
It is a valid option and named in the research. It brings an operator and its own upgrade cadence; this estate's mandate is reuse of
existing managed services and no cluster-scoped installs.

**IF-8. (The one the founder avoids) Is this two products pretending to be one?**
It could become that. The guard is mechanical: a boundary check fails the build if anything estate-specific appears outside
`deploy/overlays/estate/`, and the acceptance suite runs against a second overlay in CI.

**IF-9. Can a developer work on this without the estate?** Yes (operator steer 5). A desktop profile runs every Wave 1–2 service on
one Linux or macOS computer (Windows through WSL2) from pixi alone: process-compose, SQLite, local caches, a folder for S3 and a dummy or
portal-issued sign-in. The same code reads different settings. What the desktop cannot prove (admission, namespaces, network policy,
the Kubernetes executor and spawner, multi-user isolation, S3 semantics, database load) is listed and stays an estate test.

## Verdict

### What is solid

The problem is real, the parts exist and are open source, and the restrictions are clear and testable. The acceptance-first approach
turns the security review into evidence.

### What needs more work before build

The IdP's claims and device-grant support, the namespace grant and the CI privilege question must be answered by the client's teams; the
Stories carry fallbacks, but the operator must ask. The supply-chain recipes (the companion PR) must land before any image builds.

### What could sink it

Component youth (nebi alpha, jhub-apps permissions, Superset not on conda-forge) and CVE churn. Fix: contain each behind an overlay or
flag, pin floors in one place, and keep the local-recipe path for lagging feedstocks.

## Open questions

- Answered 2026-12-28: CI starts no privileged container; admission runs in a client test namespace on a real cluster.
- Answered 2026-12-28: IAM issues one test user per role group and one client-credentials client, stored only as CI secrets.

## Assumptions

- [ASSUMPTION] The pilot quote and the platform lead's quote are illustrative.
- [ASSUMPTION] The five-minute target is P95 on a warm node.
