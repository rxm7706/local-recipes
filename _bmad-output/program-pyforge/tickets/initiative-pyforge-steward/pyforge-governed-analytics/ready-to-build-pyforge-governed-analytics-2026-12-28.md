---
title: "pyforge-governed-analytics: where the plan stands and how building starts"
date: "2026-12-28"
producing-skill: "bmad-agent-po (implementation readiness, sprint and wave plan, course correction), headless"
---

# Where the plan stands and how building starts

The bar is on the shared page, [How to plan and build a pyforge product](../../../../../docs/how-to/plan-and-build-a-pyforge-product.md),
in its section *When building may start*. This file holds what a session needs to carry release v1 from here, in any harness.

**Today the plan is written, has had one closing review and one independent review, and is not yet buildable.** Release v1's 40 Stories are approved.
The operator's brief of 2026-12-28 asks for "planning only", ending in one draft pull request; nothing is built, no image is made and no recipe is written by this plan.
The remaining questionnaire asks of 2026-12-28 at 17:23-17:30 are recorded below. Building still waits on the held release yes (ask 10), on CI green on the head, and on PR #61 then PR #62 merging.

## Release v1 and the follow-ons

Release v1 is Waves 0 to 2: Epics 226 to 236 and 239, 40 Stories, in steward's `tickets.toml` in the order 226 to 236, then 239,
whose eight Stories (the desktop developer profile, operator steer 5) start once the harness and each service's first Story are in. The
follow-ons are Wave 3: Epics 237 and 238, one outline Story each, revisited before their first Story. Something new goes to a later
release unless the operator says otherwise.

| Wave | Epics | Stories | Waits on | Gate it must pass |
|---|---|---|---|---|
| 0 Supply chain and test harness | 226, 227 | 226.1–226.6, 227.1–227.5 | the companion recipes PR [#61](https://github.com/rxm7706/local-recipes/pull/61) (226.1) | G1 on every PR; `make verify` including the scans of 226.6 |
| 1A Channel and zot | 228 | 228.1, 228.2 | 226.5, 227.3, 227.5 | G1, G2 |
| 1B Gateway and nebi | 229 | 229.1, 229.2 | 227.2, 227.5, 228.2 | G1, G2 |
| 1C skillsctl | 230 | 230.1 | 227.2, 227.5 | G1, G2 |
| 1D Portal and inventory | 231 | 231.1–231.3 | 229.1, 226.3 | G1, G2 (each flag ON and OFF) |
| 1E PostgreSQL git remote (optional) | 232 | 232.1 | 231.1 | G1, G2 |
| 2A Notebooks and apps | 233 | 233.1–233.4 | 229.1, 229.2, 227.5 | G1, G2, G3 |
| 2B Pipelines | 234 | 234.1–234.4 | 228.1, 229.1, 227.5, 231.1 | G1, G2, G3 |
| 2C AutoSys proxy (optional) | 235 | 235.1 | 234.4, 231.1 | G1, G2 |
| 2D Dashboards, rehearsal, publication | 236, 227 | 236.1, 227.6, 236.2 | 226.3, 229.1 (236.1); 236.1 and 227.5 (227.6); 227.6 and 236.1 (236.2) | G1, G2, G3; G4 before publication |
| 1A–2D Desktop developer profile | 239 | 239.1–239.8 | 227.1 (239.1); 226.2 (239.2); then the service each Story runs locally: 228.1, 231.1, 233.1, 234.1, 234.3, 236.1, 227.2 | G1; the `local` target on Linux and macOS (OKR-8, OKR-9) |
| 3A Agent frames (follow-on) | 237 | 237.1 | 230.1 | revisit first |
| 3B Provenance (follow-on) | 238 | 238.1 | 231.3, 234.2 | revisit first |

The wave letters are the operator's; the PRD keeps a crosswalk to the BRD's (PRD, *Logical tenancy*). Gates G1 to G5 are the test
design's (*Gates*); G4 is the release trace and G5 the run after a deploy to the estate.

## Level 1, line by line

| Level 1, line | Today |
|---|---|
| 1 Scope frozen | Listed above; frozen by the approval. The three Stories minted on 2026-12-28 (226.6, 227.6, 236.2) cite the operator's F-01 and F-02 |
| 2 Documents and their reviews | Written: brief, press release, PRD, design system, spine, threat model, package inventory, test design, framework, NFR assessment, trace, test review, 42 Stories. One same-session closing review and one independent review stand in `reviews/`. **Holds as a named exception:** the operator accepted one independent review of the whole package (ask 12). **No naming study** (exception, below) |
| 3 Gates, rehearsal, publication | Gates: 227.1 (harness) and 226.5 (`make verify` runs every check, including the scans 226.6 lands). Rehearsal: 227.6. Publication: 236.2, which prepares the tag, image promotion and the `oc apply -k` runbook; publishing stays the operator's act. Stories 227.6 and 236.2 read `refined: true` after the operator approved their wording |
| 4 Every Story names its check | Yes: a command with exit 0, red first, and its scenarios |
| 5 Nothing blocked, every `unknown` has its answerer | Yes for the Stories; the open questions are listed below with their answerers |
| 6 The operator approved every Story | **Holds for release v1.** All 40 v1 Stories are approved at commit `f70651f5b` and read `refined: true`. Ask 5 of 2026-12-28 is the approval of the consequential admission wording. Follow-on Stories 237.1 and 238.1 stay unapproved outlines |
| 7 The shared rules are followed | The exceptions are named below |
| 8 What every first release carries | Written: security report address GitHub private vulnerability reporting on `rxm7706/local-recipes`; Story 226.6 for the licence rule, the dependency vulnerability scan and the static scan, wired into `make verify` by 226.5; CSRF rule, CSRF test and 12-hour sign-in session on Story 231.1. Story 226.6 reads `refined: true` after the operator approved its wording |
| 9 Compared with the other products, and the operator chose what to fix | **Compared.** Independent review `reviews/review-independent-2026-12-28.md` compared this plan with the shared page and with pyforge-knowledge-packs, pyforge-pipeline-workbench and pyforge-machine-setup. The operator chose the fixes of 2026-12-28: add rehearsal, publication and scan Stories; name the report address; add CSRF, its test and session lifetime; keep the product a Spec unit under steward; keep the infographic on the Pages gallery; install Superset from the local recipe. The operator accepted the single-review form of line 2 as a named exception |

## What the operator is asked, before the first Story

1. **Answered 2026-12-28:** the product stays a Spec unit of steward, as written.
2. **Answered 2026-12-28:** YES — the name is `pyforge-governed-analytics` and the prefix `GOVANL` is confirmed.
3. **Answered 2026-12-28:** tag form unpadded `YYYY.M.D`; the plan writes the tag `pyforge-governed-analytics-2026.12.28`.
4. **Answered 2026-12-28:** YES — two namespaces `platform-core` / `platform-compute`; the single-namespace overlay is kept as fallback.
5. **Answered 2026-12-28:** NO privileged containers on CI runners; `restricted-v2` admission checks run in a client test namespace on a real cluster.
6. **Answered 2026-12-28:** estate IAM issues the `deployed` test users (one per role group) and one client-credentials client, stored only as CI secrets, never committed; until issued, `deployed` scenarios stay unrun while `ci`, `microshift` and `local` run.
7. **Answered 2026-12-28:** HOLD all feedstock bump submissions; v1 builds from the local recipes in PR #61. Feedstock bumps remain a later operator call.
8. **Answered 2026-12-28:** add a rehearsal Story (227.6) and a publication Story (236.2). Their wording is approved (ask 13).
9. **Answered 2026-12-28:** the 37 v1 Stories that stood at `5722db13c` are approved. The later wording and the three new Stories are approved at `f70651f5b` (ask 13).
10. **Held 2026-12-28:** the harness is `marshal factory dispatch`. The final yes for the release is HELD until CI on the head is green and PR #61 then PR #62 are merged. The release yes is not given.
11. **Answered 2026-12-28:** desktop sign-in option A (dummy) is the default; option B (portal local OIDC provider) stays available behind `enable_portal_local_oidc_provider`, default FALSE; WSL2 is the only Windows path (NFR-14).
12. **Answered 2026-12-28:** the single independent review of the whole package is the named exception for Level 1 line 2. Operator: "accepting one independent review of the whole package - I accept."
13. **Answered 2026-12-28:** wording of 226.6, 227.6 and 236.2 approved, and 227.1, 226.3, 226.5, 231.1 and 236.1 re-approved, so all 40 v1 Stories are approved. Operator: "Approve the new stories. The first release grows from 37 stories to about 40 -I Approve." Wave 3 Stories 237.1 and 238.1 stay unapproved outlines.

## The first Story

Story 226.1, the staged CEP-13 recipes, is delivered by the companion pull request
`recipes(governed-analytics): conda-forge supply-chain recipes for the 48-package inventory`, from its own worktree
(`governed-analytics-recipes`). This plan changes nothing under `recipes/`. Every other Wave 0 Story waits on it.

Once that PR has merged and the Stories are approved, the harness comes first. By marshal the command is this one, not yet run
(grammar read from `marshal factory dispatch --help` on 2026-12-28: `slug [story]`, `--stories`, `--hold-landing`):

```bash
pixi run -e pyforge-guild marshal factory dispatch pyforge-steward 227.1 --hold-landing
```

Wave 0 as one chain, in the order of `tickets.toml` with the harness first:

```bash
pixi run -e pyforge-guild marshal factory dispatch pyforge-steward \
  --stories 227.1,226.2,226.4,226.6,226.3,226.5,227.2,227.3,227.4,227.5 --hold-landing
```

`--hold-landing` opens a draft pull request, on which the product's own jobs run; whoever merges reads with `gh pr checks` that
they ran. Every key must be eligible on steward's tracked backlog, so the chain is refused while 226.1 is open.

## What a Story needs before it can be dispatched

Each Story file declares its `surface`, and steward's `marshal-policy.toml` has an entry for each epic 226 to 239. One path is missing
from the entries, because no tracked file stands behind it yet: `src/domains/pyforge-governed-analytics/**`, which the first Story
to land creates (227.1 in the dispatch order above). That branch adds it to the entries of every epic 226 to 239.

Story 226.1 is built in the companion PR, so no dispatched landing moves it. When that PR merges, a session writes the Story's result
file with the PR's URL and the merge commit, and moves the Story through `tickets.py mark`; nobody writes `done` by hand. A Story that adds a workflow also
names `docs/governance/ci-surfaces.yaml`, `docs/reference/github-workflows.md`, `scripts/pixi_version_registry.py` and steward's memlog.

## Acts owed during release v1

| When | Act | Who |
|---|---|---|
| Before 226.2 | The companion recipes PR [#61](https://github.com/rxm7706/local-recipes/pull/61) merged | The operator |
| Before 227.3 | TB-1 answered 2026-12-28: a client test namespace on a real cluster; CI starts no privileged container | The operator, CI admins |
| Before 227.2 on `deployed` | TB-2 answered 2026-12-28: IAM issues the identities as CI secrets; until issued, `deployed` stays unrun | The operator, IAM |
| Before 228.1 | A StorageGRID test bucket; the S3 calls `rattler-index s3` needs (spine, open question 2) | Storage |
| Before 229.1 | The IdP's device endpoint and flat `groups` claim (BRD OQ-02) | IAM |
| Before 233.1 | An RWX storage class, or nebi bundles by zot pull (BRD OQ-03) | Storage |
| Before 234.4 | An AutoSys client registered for client credentials | Scheduler team |
| Each deploy | `oc apply -k deploy/overlays/estate` in the test namespace, then G5 | The operator |
| Before 227.6 | An estate window for the hand rehearsal and, if it can run, the NFR-9 DR rehearsal | The operator |
| Before 236.2 completes | Publishing the tag, promoting images and applying the overlay | The operator |
| Before 239.2 | A macOS runner (or a macOS computer by hand) for the desktop job beside the Linux one (NFR-14, OKR-8) | The operator, CI admins |

## Security

The product's security report address is GitHub private vulnerability reporting on `rxm7706/local-recipes`
(operator F-02, 2026-12-28; GOVANL-REQ-88). Story 226.6 names it in the tree before the first image. The threat model carries the same address.
A state-changing portal request without a CSRF token is refused, a CSRF test fails when the token is omitted, and a signed-in portal
session expires after 12 hours (GOVANL-REQ-80 to GOVANL-REQ-82; Story 231.1; PRT-09 to PRT-12). Story 226.6 lands the licence rule,
the dependency vulnerability scan and the static scan; Story 226.5 wires them into `make verify` (GOVANL-REQ-83).

## Open questions

| Question | Who answers | Does it stop a Story of release v1? |
|---|---|---|
| Spec unit or initiative (above, 1) | Answered 2026-12-28: Spec unit of steward | No |
| CalVer tag form (above, 3) | Answered 2026-12-28: `pyforge-governed-analytics-2026.12.28` | No |
| Privileged containers on CI (TB-1) | Answered 2026-12-28: no; admission in a client test namespace on a real cluster | No |
| Name and prefix (above, 2) | Answered 2026-12-28: `pyforge-governed-analytics`, `GOVANL` | No |
| Two namespaces or one (above, 4) | Answered 2026-12-28: two namespaces; single-namespace overlay as fallback | No |
| IAM identities for `deployed` (TB-2) | Answered 2026-12-28: IAM issues them as CI secrets; until issued, `deployed` stays unrun | Only `deployed` scenarios |
| Desktop option B and WSL2 (above, 11) | Answered 2026-12-28: option A default; option B behind the flag, default FALSE; WSL2 only Windows path | No |
| The one yes for the release (above, 10) | Held 2026-12-28: harness is `marshal factory dispatch`; yes waits on CI green and PR #61 then PR #62 | Yes; building waits |
| StorageGRID S3 calls for `rattler-index s3` | Storage, at Story 228.1 | Only 228.1 |
| nebi `linux-64` on conda-forge (BRD OQ-04) | Answered by PR #61: yes | No; consumed from conda-forge |
| Superset in Phase 1 (BRD OQ-05) | The operator | Only 236.1 |
| Superset install source | Answered 2026-12-28: local recipe `superset` 6.1.0; hybrid lock if withdrawn | No |
| `pyarrow` row of the inventory | Answered by PR #61: conda-forge, from pyarrow-feedstock | No |
| The feedstock bumps PR #61 names (django-waffle, providers-amazon, superset) and the new-package submissions | Held 2026-12-28: later operator call; v1 builds from PR #61 | No; the local recipes build |
| Do skillsctl and nebi run on the desktop without an OIDC issuer, or only with option B? (spine, open questions) | Story 239.5 | Only 239.5 |
| jhub-apps under the local spawner: which features work, which gaps are recorded | Story 239.4 | Only 239.4 |
| Level 1 line 2 single-review form | Answered 2026-12-28: named exception accepted | No |
| Wording of the three new Stories and the five reworded Stories | Answered 2026-12-28: all 40 v1 Stories approved | No |

## Course correction: risks to the plan

The product's risks are the test design's register (R-01 to R-17) and the PRD's *Risks to the whole*. These are the plan's own:

| Risk | Likelihood | Impact | Response |
|---|---|---|---|
| The companion recipes PR lands late or partly | medium | high: Wave 0 waits | 226.1 is the only Story it holds; a partial PR lands with the rows it builds, and the rest stay `local-pin` |
| An upstream moves before the build (Airflow providers, Superset, zot) | high | medium | floors in `images/floors.toml` and the research claims dated 2026-12-28; the first Story of each wave rereads them |
| The operator moves the unit to its own initiative | low | low | `tickets.py move` keeps every `after` |
| A Story's scenarios change after approval | medium | medium | the Story is approved again (Level 1, line 6), and its entry and file change together |
| The planning gate is read as a release gate | low | high | the trace says NOT EVALUATED until it reads executed results |
| A desktop run is taken as estate evidence, or a desktop branch enters the core | medium | high | INV-13; `@estate_only` never runs on `local` and the run lists each one it deselects (DSK-23); a desktop key outside the profile stops the service (DSK-02, DSK-03); risks R-18 to R-21 of the test design |

## Waits for a later release

- Wave 3: Epics 237 and 238, each revisited before its first Story.
- Marquez, a lineage UI, and Keycloak as more than an optional overlay.
- After release v1: steward provisions the product in its own deploy duties; that is a Story of steward's, written at the release's end.

## Exceptions to the shared page

- **No naming study.** The working name came with the brief; the operator confirmed `pyforge-governed-analytics` and `GOVANL` on 2026-12-28 (above, 2).
- **Single-review form** (Level 1, line 2): one closing review and one independent review, not a review file per named document. The operator accepted this exception on 2026-12-28.
- A capability line states its outcome and names the PRD's epic, as the three products before it do.
- Story 226.1 is built outside this tree, by the companion PR, and shows no failing test here.
- Epic 239's Stories fill the gate with a profile exemption (the desktop is chosen by `GA_PROFILE`, never a runtime flag), except
  239.5, whose option B is the flag `enable_portal_local_oidc_provider`, FALSE by default and refused ON by the estate settings.
- Each Story carries the operator's Feature Flag Pre-Build Gate in its body and `flag-exempt: standalone-product` in its frontmatter:
  the first governs the product's own switches, the second the estate's flagd tree.
- Publishing the release tag stays the operator's act; Story 236.2 only prepares the tag, the promotion list and the runbook.

## Where this product waits on others

- **The companion recipes PR** [#61](https://github.com/rxm7706/local-recipes/pull/61) for 226.1 (draft; its own full local gate exited 0).
- **Steward** for the deploy duty after release v1.
- One full local gate runs at a time on the development machine.

## Lessons for the shared page

- A BRD that names exact versions dates fast: three of its floors were superseded within the research window (cncf-kubernetes,
  zot, Airflow bundles). Date every pin claim and reread it at the first Story of its wave.
- A planning trace needs a name for its gate. "PASS" on planned scenarios reads like a release verdict; this plan writes NOT EVALUATED.
- A tag in a PRD's check (here `@offline`) must be one the test framework registers, or the trace cannot find it. The closing check
  found one.
