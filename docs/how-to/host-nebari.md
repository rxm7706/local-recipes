---
sources:
  - src/platform/deploy/nic/my-nebari-local.yaml
  - src/platform/deploy/nic/my-nebari-hetzner.yaml
  - .pre-commit-config.yaml
  - scripts/nic_config_secret_scan.py
  - docs/governance/rulesets/protected-refs.json
  - pixi.toml
  - pixi.lock
  - src/shared/packages/pyforge-steward/src/pyforge/steward/deploy_nic.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/deploy_nic_packs.py
  - src/shared/packages/pyforge-steward/tests/integration/nkp_probes.py
  - src/shared/packages/pyforge-steward/tests/integration/conftest.py
verified: 2027-01-02
---

# Host Nebari (NKP on kind)

Bring up a local Nebari Kubernetes Platform cluster with the steward `deploy nic` verb (STEWRD-CAP-176, Stories 118.1 and 118.4).

## Prerequisites

- Docker. Rootless Docker works, with two host settings the attended run of 2026-10-31 needed (both `sudo`, both persist under `/etc/sysctl.d/`):
  - `fs.inotify.max_user_instances=1024` — rootless Docker charges every container's inotify instances to your uid; at the default 128 the cloudnative-pg, envoy-gateway and metallb controllers crash-loop with `too many open files`.
  - `net.ipv4.ip_unprivileged_port_start=0` only when the NIC config publishes ports 80/443 on the host. NIC 0.14.0's local provider publishes 6443 alone and hands the gateway a MetalLB address on the kind Docker network (`192.168.1.100`), which rootless Docker does not route to the host (both NIC 0.14.0 behaviours, met on the 2026-10-31 run; the estate now installs NIC 0.20.0 and no attended run has re-checked them on it) — reach it with `kubectl port-forward -n envoy-gateway-system svc/<envoy-gateway-service> 443:443 80:80` and `curl --resolve nebari.local:443:127.0.0.1`, or `/etc/hosts` entries for `nebari.local` and `keycloak.nebari.local` pointing at `127.0.0.1`.
- The `pyforge-steward` pixi environment on a linux-64 host: it provides `nic`, `kubectl` and `helm` on every platform it solves (`[feature.pyforge-steward.dependencies]` in `pixi.toml`, `nic` from conda-forge), but the kind bring-up on this page is proven only on Linux with rootless Docker, so the steps assume a linux-64 host. Run every `deploy nic` verb through it (`pixi run -e pyforge-steward pyforge steward deploy nic …`); without `kubectl` or `helm` on `PATH`, `up` on a config with packs refuses by name before `nic` starts.
- An age identity (`SOPS_AGE_KEY_FILE` or an issued row in `.steward/keys-inventory.yaml`) when the config declares provider credentials.

## Tracked config

The kind profile lives at `src/platform/deploy/nic/my-nebari-local.yaml` (`repository.local`, domain `nebari.local`). NIC keeps the generated GitOps repository at `~/.nic/gitops/<project_name>` (ArgoCD reads it as `file://`); it survives `down`.

## Secrets

Map each NIC environment variable to an age-encrypted file in an untracked `.env` at the repo root:

```bash
GITOPS_DEPLOY_KEY=.steward/nkp-secrets/gitops-deploy-key.age
```

Steward decrypts through `keys` before starting `nic`; nothing sensitive is read from the parent shell environment. A `repository.local` config declares no credential, so `.env` is not read for it.

## Commands

```bash
pixi run -e pyforge-steward pyforge steward deploy nic validate -f src/platform/deploy/nic/my-nebari-local.yaml
pixi run -e pyforge-steward pyforge steward deploy nic up -f src/platform/deploy/nic/my-nebari-local.yaml
pixi run -e pyforge-steward pyforge steward deploy nic kubeconfig -f src/platform/deploy/nic/my-nebari-local.yaml
pixi run -e pyforge-steward pyforge steward deploy nic outputs -f src/platform/deploy/nic/my-nebari-local.yaml
pixi run -e pyforge-steward pyforge steward deploy nic down -f src/platform/deploy/nic/my-nebari-local.yaml
```

`down` runs `nic destroy --auto-approve`: the explicit action behind the kill switch is the consent, and `nic destroy` cannot read its `Type 'yes' to confirm` prompt from a subprocess (Story 118.4). `outputs` redacts the bootstrap admin passwords; `nic outputs --show-secrets` prints them when you need them.

Each run appends `{verb, config, seconds, exit}` to `.steward/nic-deploy.jsonl`.

The kill switch is `pyforge.steward.nkp_deploy` (ON in dev, staging, and production by default).

Pack Applications (`nebi-pack`, then `data-science-pack`) install after a successful `up` when the
config declares `packs:` and `pyforge.steward.nkp_packs` is ON (also ON by default). With the pack
switch OFF, `up` stops at the NKP core. The kind profile pins `nebari-nebi-pack` 0.1.0 and
`nebari-data-science-pack` 0.1.7 on `quay.io/nebari/charts`. Each pack is one Argo CD Application
under NIC's `nebari-apps` project (its `foundational` project admits only NIC's own namespaces and
chart repositories), committed to the GitOps source; `up` refreshes `nebari-root`, waits for the
Applications to exist, then for the sync of the source it rendered to be `Succeeded` and `Healthy`
(Story 118.5). `up` on a running cluster is how a pack value changes: `nic deploy` reuses the kind
cluster, and the pack step commits the new Applications and waits again (62–106 s on 2026-10-31).

Keycloak-on-kind (NIC issue #613), answered on the attended run of 2026-10-31: direct OAuth does not
work on kind because pods cannot resolve `*.nebari.local` (NIC 0.14.0 adds no CoreDNS entry for the
domain; not yet re-checked on the 0.20.0 the estate now installs); it works with split-horizon OIDC, which the kind profile carries — the data-science pack's
`keycloak.backchannelURL` (the hub's token and userinfo legs) and `KC_REALM_API_URL` (its role-gated
`/shared` lookups), nebi-pack's `auth.oidc.discoveryURL` (its token verifier), all pointing at
`http://keycloak-keycloakx-http.keycloak.svc.cluster.local:8080`. NIC's operator already does the
same for gateway-enforced apps (the landing page, Nebi): their SecurityPolicy's `issuer` and
`tokenEndpoint` are the in-cluster URL while `authorizationEndpoint` stays public. A real cluster
whose CoreDNS resolves the domain can drop the three values.

## Hetzner: the gitops branch is guarded before any cloud run

The Hetzner profile is `src/platform/deploy/nic/my-nebari-hetzner.yaml` (Story 118.9; the attended run
is Story 118.3). Its GitOps source is this repository on `gitops/my-nebari-hetzner`, never `main`, and
only `nic` writes that branch, under its own deploy key. What holds before anything reaches Hetzner:

- **The branch.** Every `deploy nic` action (`validate`, `up`, `kubeconfig`, `outputs`, `down`) refuses,
  with usage code 2 and before `nic` starts: a config on any provider but local kind with no
  `repository.existing`; a `repository.existing` with no `project_name` (or an empty one, or one with
  surrounding whitespace); one whose branch, read as written, is not exactly `gitops/<project_name>`
  (`main`, `feature/x`, a `..`, a space, a `:`, a segment ending in `.` or another project's name
  included); one whose auth is anything but `auth.ssh.env: GITOPS_DEPLOY_KEY` (another env name or a
  token); and one whose `url` names another GitHub repository than `origin` (the post-`up` scan reads
  `origin`; a `user:token@` in either URL is ignored for the comparison and never printed). The kill switch `pyforge.steward.nkp_gitops_branch` (ON everywhere) refuses every
  `repository.existing` config when OFF; kind's `repository.local` is unaffected.
- **The consent.** `up` on any provider but local kind refuses without `--yes`. The `--yes` is the
  operator's: the session hook denies it to an agent (`session_denials` `steward-deploy-nic-up-yes`).
- **The deploy key.** `GITOPS_DEPLOY_KEY` resolves through keys only while
  `.steward/keys-inventory.yaml` holds one `issued`, `active` row named `GITOPS_DEPLOY_KEY` (its scope
  and expiry are the operator's to record); without it every action on the Hetzner profile refuses with
  usage code 2 before `.env` is read.
- **The ruleset.** `refs/heads/gitops/` is a `protected_refs` entry in `docs/governance/guild-roster.json`,
  so the session hook denies its deletion. The declared `protected-refs-gitops-branches` ruleset in
  `docs/governance/rulesets/protected-refs.json` refuses creation, update, deletion and force-push with
  one bypass actor, the repository's deploy keys. GitHub's `DeployKey` actor admits every deploy key, so
  `GITOPS_DEPLOY_KEY` must be the repository's only write-enabled deploy key, and the operator titles it
  `GITOPS_DEPLOY_KEY` on the repository; the live check
  (`pixi run -e pyforge-guild protected-refs-ruleset-check`) reports a second one, or a sole one titled
  otherwise (a key GitHub does not report as `read_only` counts as write-enabled). Until the operator
  applies the ruleset, that check exits 1 naming the missing `protected-refs-gitops-branches`.
- **No secret.** The pre-commit hook `nic-config-secret-scan` refuses (exit 1) a staged file under
  `src/platform/deploy/nic/` that matches the `steward keys audit --secrets` pattern table: an
  Anthropic API key, an age identity, a PEM private-key header in any case (a PGP private key block
  included), a base64-encoded PEM block that is not public (a certificate, public key, CRL or
  certificate request passes), a GitHub classic or fine-grained token, or a Hetzner-shaped
  64-character mixed-case token. An `env:` name, a lowercase `sha256:` digest and an SRI
  `sha256-`/`sha384-`/`sha512-` value pass. `up` refuses its own kind GitOps commit on the same
  table, and scans `origin/main..origin/gitops/<project_name>` after every cloud `up`, whatever `nic`
  exited: exit 1 on a finding; an unreadable range is exit 1 after a successful `nic deploy` and keeps
  `nic`'s own code after a failed one. The verb's summary carries `nic`'s last line only redacted.
  Run the hook by hand with `pixi run -e pyforge-guild python scripts/nic_config_secret_scan.py
  <file>`; `pre-commit install` (through `steward setup`) installs it on a machine, and `steward
  init` reports a machine without it. The script reads `pyforge.guild.gate.secret_scans` from
  `origin/main` with the stdlib reader `pyforge.core.gate_switch` (the pull request's base in CI,
  and `HEAD^1` when a depth-2 checkout has no `origin/main`). Off records the skip and exits 0.
  A missing or unreadable switch still runs the scan.

Operator-owned before `pixi run -e pyforge-steward pyforge steward deploy nic up -f src/platform/deploy/nic/my-nebari-hetzner.yaml --yes`,
named here and in the profile's header, never in git: the domain with DNS (replace
`operator-owned-domain.invalid`) and the Let's Encrypt contact; `GITOPS_DEPLOY_KEY` (created on the
repository as its only write-enabled deploy key, titled `GITOPS_DEPLOY_KEY`, its age payload mapped in `.env`, its inventory row);
the Hetzner API token `nic` reads (`HETZNER_TOKEN`); and the live ruleset. `validate` on the tracked
profile refuses with usage code 2 until the inventory row exists, and reaches no cloud.

## Check sign-in, spawn and the landing cards

Story 118.6 makes STEWRD-CAP-177's sign-in, spawn and landing-card checks one command:

```bash
pixi run -e pyforge-steward pyforge-steward-nkp-probes
pixi run -e pyforge-steward pyforge-steward-nkp-probes -- --nkp-connect-to 127.0.0.1
pixi run -e pyforge-steward pyforge-steward-nkp-probes -- --nkp-config <another NIC config>
```

The task runs `src/shared/packages/pyforge-steward/tests/integration/` alone. It has three probes:

- The landing SPA signs in as `admin` through Keycloak with the auth-code + PKCE flow (client
  `nebari-system-nebari-landing-spa`, realm `nebari`).
- The hub signs in through Keycloak, and a `small-instance` server spawns and reaches ready. The
  probe stops that server when it finishes. If `admin` already has a server running, the probe
  refuses to start.
- The landing page's `/api/v1/services` lists JupyterHub and Nebi, both `healthy`.

Each probe reads the domain, the Keycloak URL and the bootstrap admin password from
`nic outputs --format json --show-secrets -f <config>` at run time. The password is never written
to disk, to a log or to pytest's output. The probes skip TLS verification for the kind profile's
self-signed certificate and verify a real certificate. On rootless kind, port-forward the gateway
as in § Prerequisites and pass `--nkp-connect-to 127.0.0.1`. The probes then connect to that
address for the domain and its subdomains, and keep the host name for TLS and the `Host` header.
Without a reachable kubeconfig (`nic kubeconfig` fails, or the API server it names does not
answer), every probe skips, names the reason, and the task exits 0. `pyforge-steward-test`,
`pyforge-steward-live-test` and CI never run the probes. The Keycloak bootstrap job keeps its own
`kubectl` check in Story 118.2's plan (AC2), `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-an-nkp-cluster-with-the-data-science-pack-runs-f/tickets/story-nebi-pack-and-the-data-science-pack-reach-health-plan.md`.

## What the attended pack run looked like (2026-10-31, chart 0.1.7 / nebi-pack 0.1.0, operator 0.1.0-alpha.20)

- Every pack value the kind profile carries was found on this run, each with its error beside it in the config: nebi-pack refuses to render without `nebariapp.hostname`; chart 0.1.7 renders `landingPage.iconLight`/`iconDark`, which the operator's NebariApp CRD does not declare and server-side apply refuses (`field not declared in schema`), so both are `null` — and a `null` only reaches Helm through `helm.values` (the apiserver drops null entries from `valuesObject`); the z2jh `block-cloud-metadata` init container fails on rootless kind (`iptables ... can't initialize iptables table 'filter'`), so `blockWithIptables: false`; the chart's transitional NFS server cannot start inside the node's user namespace (`rpc.nfsd: Unable to access /proc/fs/nfsd`) and the node's kernel NFS client answers `mount.nfs: Operation not permitted`, so `sharedStorage.enabled: false` on rootless Docker — `/shared/<group>` needs rootful Docker (keep `nfsvers=3` for kind's overlayfs) or a cluster with an RWX StorageClass.
- Proven with those values: `up` exit 0 with both Applications `Healthy`; `https://hub.nebari.local` → Keycloak → `/hub/oauth_callback` 302 → `/hub/api/user` as `admin` (groups `/argocd-admins`); a `small-instance` server ready about 20 s after `POST /hub/spawn` (1 CPU / 2 GiB, the `nebi` init container copied the binary); the landing page's `/api/v1/services` lists JupyterHub and Nebi, both `healthy`; the pack's Keycloak bootstrap job `Complete` (it skips `view-groups`, absent in Keycloak 26.5, and assigned the shared-mount role to `/argocd-admins`, NIC's bootstrap admin group); `nebi` reports `OIDC authentication enabled`.
- Argo CD on this cluster: a pack sync that waits for the hub Deployment while the hub crash-loops stays `Running` (no operation timeout) and blocks the next auto-sync; `kubectl patch application -n argocd data-science-pack --type merge -p '{"status":{"operationState":{"phase":"Terminating"}}}'` ends it. `nebi-pack` stays `OutOfSync` while `Healthy` on its postgres StatefulSet (server-side-apply drift), which is why `up` never waits for `Synced`.
- Wall clock: 11:20–12:10 CDT attended, eleven `up` runs (the first core bring-up 6 min; each later config change 62–106 s); `down` after the run. Journals: `.steward/nic-deploy.jsonl`, `.steward/nkp-pack-deploy.jsonl` (chart digests for Warden).

## What the attended run looked like (2026-10-31, NIC 0.14.0, kind v1.36.1)

- `up`: 354 s to a Ready node with ArgoCD 3.4.4, cert-manager, MetalLB, Envoy Gateway, CloudNativePG, Keycloak 26.5.0, the nebari-operator and the landing page as 14 ArgoCD Applications. Three controllers crash-looped until the inotify limit above was raised; their ArgoCD syncs had failed on the missing webhooks and needed a manual sync (`kubectl patch application -n argocd <app> --type merge -p '{"operation":{"sync":{}}}'`), since auto-sync does not retry a failed revision.
- Keycloak was `OOMKilled` at its 2Gi limit during the Quarkus build phase: inside a rootless kind pod JDK 21 logs `controller memory is not enabled` (the host's `/proc/cgroups` has no `memory` row) and sizes the heap from host RAM. Setting `JAVA_OPTS_KC_HEAP=-Xms256m -Xmx1280m` in `~/.nic/gitops/<project_name>/values/keycloak/base.yaml` (committed there, so ArgoCD applies it) fixed it. Upstream owns the durable fix (an explicit heap in NIC's Keycloak values); filing it is the operator's.
- `gateway-config` and `httproutes` stay `OutOfSync` while `Healthy` after a successful sync (server-side-apply drift on the Gateway and the HTTPRoutes); every Application reports `Healthy`.
- `https://nebari.local` served `Nebari | Launchpad`; the landing page's Keycloak client (`nebari-system-nebari-landing-spa`, realm `nebari`) signed in as `admin` with a PKCE code flow and the token's `preferred_username` was `admin`.
- `down` (after Story 118.4): `nic destroy --auto-approve` removed the kind node in 5 s.
