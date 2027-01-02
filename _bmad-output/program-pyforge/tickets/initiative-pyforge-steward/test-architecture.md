---
title: "Test Architecture — pyforge-steward"
type: test-architecture
generator: bmad_tea_playwright.py
generator_version: 3.0.0
status: generated
station: steward
source_fingerprint: 04660c77241d356a
story_count: 1167
test_file_count: 247
coverage_target_unit: ">=80%"
coverage_target_integration: ">=70%"
---

# Test Architecture — PyForge Steward

This document is **machine-generated** by `bmad_tea_playwright.py` (v3.0.0). Do not hand-edit; re-run the generator after tickets or tests change.

## Executive Summary

- **Station:** `pyforge-steward`
- **Source:** the initiative's ticket tree (`pyforge.core.ticket_tree`), and each ticket's declared surface
- **Stories parsed:** 1167
- **Epics parsed:** 249
- **Test files inventoried:** 247 under `src/shared/packages/pyforge-steward/tests/`
- **Frameworks:** pytest (unit/integration/meta) + Playwright where present
- **Coverage targets:** unit ≥80%, integration ≥70% (gated by Story 19.3)
- **Source fingerprint:** `04660c77241d356a`

## Risk Assessment

### High-risk epics

- Epic 1: Keys — Credential Lifecycle
- Epic 7: The one-container Guild
- Epic 9: Secure live dashboards
- Epic 16: The platform host earns its 15 factors
- Epic 42: Agent and bus containment (CAP-4 / CAP-8 / CAP-11 / CAP-12)
- Epic 52: The last two suite skips become an authoring path and an isolated sidecar
- Epic 71: The preflight answers in under a minute (spec-pyforge-steward STEWRD-CAP-159)
- Epic 78: Two platform auth controls stop failing open (security hotfix)
- Epic 87: The platform host boots without the optional engines it mounts (fix under unifying CAP-10)
- Epic 102: The Pages deploy workflow is steward's duct (spec-pyforge-steward STEWRD-CAP-168)
- Epic 158: The session hook reaches every first-class harness, one live denial at a time (spec-pyforge-steward STEWRD-CAP-165 and STEWRD-CAP-183, amended)
- Epic 184: Use a project's secrets (pyforge-pipeline-workbench E20; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-15)
- Epic 191: Export a run as evidence (pyforge-pipeline-workbench E08; PPLWKB-CAP-4, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-22)
- Epic 194: Let an agent work through the same door (pyforge-pipeline-workbench E10; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-21, PPLWKB-CAP-24, PPLWKB-CAP-25)
- Epic 234: Run pipelines the enterprise scheduler starts (pyforge-governed-analytics E09; GOVANL-CAP-9)

### Medium-risk epics

- Epic 2: Deploy — Reconciled Dashboard Publishing
- Epic 3: Provision — Environment & Runner Access
- Epic 4: Budget — Declared Resource Ceilings
- Epic 5: The Marshal seam — obligations from the 2026-08-08 seam ratification
- Epic 6: Module provisioning
- Epic 8: Two boards, one truth
- Epic 11: The engines join as pluggable apps
- Epic 12: Deploy anywhere, including nowhere-connected
- Epic 13: Scratch worktrees become one command
- Epic 14: The BMAD core upgrades repeatably
- Epic 15: The bmad-suite channel is a governed product
- Epic 17: A fresh machine reaches validate-fast through steward verbs
- Epic 18: Chrome and the trusted client
- Epic 19: Eight portals, one prefix
- Epic 20: The published front door
- Epic 21: Agents survive; run state is a service
- Epic 22: One command grammar
- Epic 23: Boards show only your rows
- Epic 24: Stations tell each other things
- Epic 25: Failure stays contained
- Epic 26: Access, secrets, and flags
- Epic 27: Schema change is governed
- Epic 28: Scribe's graph outlives a file
- Epic 30: The old console is gone
- Epic 31: Non-module suite pieces install by class
- Epic 32: One plugin API for eight stations
- Epic 34: One query plane (CAP-19)
- Epic 35: Cluster requires mcp-host (spec-mcp-era-isolation CAP-4)
- Epic 36: Lane 3 Vizro over the estate cache
- Epic 38: Factory stdio MCP translator (spec-mcp-factory-stdio-translator)
- Epic 39: The bmad-suite metapackage (spec-bmad-suite-metapackage)
- Epic 40: Red-team CRITICALs — verified mint, durable broker (spec-pyforge-unifying-strategy UNIFY-CAP-6 / UNIFY-CAP-11)
- Epic 41: Data safety (CAP-9 / CAP-10 / CAP-19)
- Epic 43: Contracts and the document (CAP-6 / CAP-10 / Dream)
- Epic 45: eval-quality joins the suite and the reviewer gets measured (spec-bmad-eval-quality CAP-1 CAP-2)
- Epic 46: The bmad-suite is wielded by the fleet (spec-bmad-suite-lifecycle CAP-1..8)
- Epic 47: The BMAD estate is cutover-ready (spec-bmad-suite-lifecycle CAP-9)
- Epic 48: The chain tells the truth (spec-pyforge-unifying-strategy Residual 2026-09-09)
- Epic 49: Shipped becomes in effect (spec-pyforge-unifying-strategy — the realization gate)
- Epic 50: Object storage is consumable, without pyforge operating it (spec-platform-object-storage-kind)
- Epic 51: PostgreSQL and Redis become consumable, without pyforge mandating self-hosting
- Epic 53: Intelligence Hub realization (spec-intelligence-hub hub:CAP-1..4)
- Epic 54: Foundry kernel regenerate (spec-foundry-regenerate-not-fold fnr:REGEN-CAP-1..5 / fnd:CUTOVR-CAP-11)
- Epic 55: Foundry capability ledger (spec-foundry-capability-ledger fcl:CAPBLT-CAP-1..3)
- Epic 56: platform-dev boots the local leaf (spec-platform-dev-boots-local pdl:CAP-1)
- Epic 58: The mcp-host sidecar hosts real station tools (spec-mcp-host-real-station-tools)
- Epic 59: One name, one job (spec-vocabulary-one-name-one-job CAP-1..8)
- Epic 60: Estate BMAD catalog (spec-self-hosted-bmad-marketplace CAP-1..7)
- Epic 61: Work passports and dated extracts (spec-work-passports-dated-extracts CAP-1..7)
- Epic 62: Published measure catalog (spec-build-league-scorecard CAP-1..4)
- Epic 63: The Guild environment — `pyforge-guild` is the default for every agent (spec-pyforge-steward STEWRD-CAP-5)
- Epic 65: The estate sprint-ledger query engine (spec-pyforge-steward STEWRD-CAP-146..149; partially CAP-140)
- Epic 67: The estate consolidates — one laptop SBOM, one control plane, one instruction surface (spec-python-foundry-cutover fnd:CUTOVR-CAP-12..15)
- Epic 68: Housekeeping that does not leak, and a gate journal that names what was pushed (spec-pyforge-steward STEWRD-CAP-155..156)
- Epic 66: Lint, types and the pre-push gate are checks, not prose (spec-pyforge-steward STEWRD-CAP-153..154)
- Epic 69: An archive only for work that has not landed (spec-pyforge-steward STEWRD-CAP-157)
- Epic 70: Steward reads `origin/main` and its own branches by their full refs (spec-pyforge-steward STEWRD-CAP-158)
- Epic 72: Mason's skill cell is two skills, and the Guild answers `pyforge mason` (spec-pyforge-steward STEWRD-CAP-160..161)
- Epic 73: The session check reads the seed check it asks (spec-pyforge-steward STEWRD-CAP-162)
- Epic 74: The object-storage seam gets its first consumer (spec-pyforge-steward STEWRD-CAP-163)
- Epic 75: `steward keys` reaches GitHub Enterprise with scoped identities (spec-pyforge-steward STEWRD-CAP-164)
- Epic 76: The one flag tree can say what the flag rule needs (spec-feature-flag-governance FTFLAG-CAP-5)
- Epic 77: The console's specs and archived pages follow the retired tier and the archive (spec-one-chain-per-station CHNSTN-CAP-11)
- Epic 79: The session check and the dispatch preamble read each other's real output
- Epic 80: The chart tests run in Platform CI (deferral burn-down inflow)
- Epic 81: The session check reads a declared-off kit layer as silent
- Epic 82: The session check's kit remedy applies the kit
- Epic 83: Phase 2 of the deferral burn-down: steward's high deferrals
- Epic 84: Phase 3 of the deferral burn-down: steward's ruled fixes
- Epic 85: The protected refs are declared once, and no session deletes what would orphan commits (spec-pyforge-steward STEWRD-CAP-165)
- Epic 86: `deploy perimeter` fronts the ASGI application it is given (fix under CAP-114)
- Epic 88: The preflight runs each task once, after its dependencies (fix under CAP-159)
- Epic 89: A killed `platform-ci-local` run never blocks the next one (fix under CAP-152)
- Epic 90: A pytest the preflight starts never inherits another run's basetemp (fix under CAP-159)
- Epic 91: The host lists its station portals at `/stations/` (feature under unifying CAP-3)
- Epic 92: The unsplit-Redis eviction guard proves broker loss on every run (fix under unifying CAP-11)
- Epic 93: The lint gate covers the django portal packages, and its not-yet-clean list only shrinks (feature under CAP-153)
- Epic 94: No platform test leaks its structlog configuration into the next (fix under CAP-87)
- Epic 95: The portal packages and the platform target Python 3.14 (feature under CAP-153)
- Epic 96: `platform-ci-local` never runs a stage on a stale env (fix under CAP-152)
- Epic 97: The not-yet-clean ceiling may shrink but never grow (fix under CAP-153)
- Epic 98: Station tests run when what they read changes (fix under CAP-159)
- Epic 100: The estate's library and BMAD pins move on one policy-driven, measured, repeatable path (spec-pyforge-steward STEWRD-CAP-167)
- Epic 101: The `platform-ci-local` stubs leak no process, and the holder scan takes seconds (fix under CAP-152)
- Epic 103: Steward's CI, estate and environment reports say what is true (fixes under CAP-166, CAP-167, CAP-5 and CAP-159; one CAP-159 feature)
- Epic 104: The CFE regression lane runs when what its tests load changes (fix under spec-pyforge-steward STEWRD-CAP-159; no CAP)
- Epic 106: The two `mypy` lanes keep separate caches (fix under spec-pyforge-steward STEWRD-CAP-159; no CAP)
- Epic 107: The preflight refuses a stranded lane, and its serial reference resolves under pixi (fix under spec-pyforge-steward STEWRD-CAP-159; no CAP)
- Epic 108: `estate reconcile` and `ci status` report what happened (fixes under spec-pyforge-steward STEWRD-CAP-167 and STEWRD-CAP-166; no CAP)
- Epic 109: The reset BMAD marketplace is a skill store on the catalog engine (spec-pyforge-steward STEWRD-CAP-169..STEWRD-CAP-173)
- Epic 110: The steward PRD's first 31 FRs name the capabilities the Spec carries
- Epic 111: The steward Spec's capability text is whole again, and the foundry inherits the amended rule (spec-one-chain-per-station CHNSTN-CAP-5 amended, CAP-7)
- Epic 112: The Platform CI `test` job's budget covers a slow mirror (spec-pyforge-steward STEWRD-CAP-174 / FR-48)
- Epic 113: Steward's planning artifacts fit the one-chain shape (spec-one-chain-per-station CHNSTN-CAP-11)
- Epic 115: The archived steward Dreams live in one archive home (spec-one-chain-per-station:CHNSTN-CAP-11)
- Epic 114: Every pre-rule steward runtime capability sits behind a kill switch (8 flags, one per CAP; the Guild flag rule's retrofit capability, Q6)
- Epic 116: The absorbed steward Spec folders live in one archive home (spec-one-chain-per-station:CHNSTN-CAP-11)
- Epic 118: An NKP cluster with the data-science pack runs from one tracked config (spec-pyforge-steward STEWRD-CAP-176..STEWRD-CAP-178 / FR-50..FR-52)
- Epic 119: A start tool does the work it names (spec-pyforge-unifying-strategy UNIFY-CAP-20 / canopy:FR-51)
- Epic 120: The cutover contract says what the operator ruled on 2026-11-10 (spec-python-foundry-cutover fnd:CUTOVR-CAP-2..5 fnd:CUTOVR-CAP-8 fnd:CUTOVR-CAP-9 fnd:CUTOVR-CAP-11 fnd:CUTOVR-CAP-14 / spec-foundry-regenerate-not-fold fnr:REGEN-CAP-1..5 / spec-foundry-capability-ledger fcl:CAPBLT-CAP-1..3)
- Epic 121: The cutover control plane tells the truth: one generated ledger, one writer lock (spec-python-foundry-cutover fnd:CUTOVR-CAP-8 fnd:CUTOVR-CAP-9 / spec-foundry-capability-ledger fcl:CAPBLT-CAP-1 fcl:CAPBLT-CAP-2)
- Epic 124: The shared surfaces carry what every station's cutover-readiness work needs (spec-pyforge-steward STEWRD-CAP-153, STEWRD-CAP-175; spec-pyforge-unifying-strategy UNIFY-CAP-4, UNIFY-CAP-14, UNIFY-CAP-16)
- Epic 29: Every 03 station is five tiers
- Epic 37: Five-tier roster drain
- Epic 33: Steward owns its skill, persona, and one portal job
- Epic 126: macOS is a first-class development host (spec-pyforge-steward STEWRD-CAP-175, STEWRD-CAP-5)
- Epic 127: The corridor's records live in the platform's database (spec-pyforge-steward STEWRD-CAP-139, STEWRD-CAP-141, STEWRD-CAP-143)
- Epic 128: The platform suite runs on a macOS laptop (spec-pyforge-steward STEWRD-CAP-175, STEWRD-CAP-5)
- Epic 129: A killed test run leaves no stand-in server behind (spec-pyforge-steward STEWRD-CAP-175)
- Epic 130: The changes page has its input, and the marketplace wears the site's theme (spec-pyforge-steward STEWRD-CAP-168, STEWRD-CAP-171)
- Epic 131: Playwright's browsers come from pixi (spec-pyforge-steward STEWRD-CAP-5)
- Epic 132: The flip's loop guard reads the state bmad-loop writes (spec-python-foundry-cutover fnd:CUTOVR-CAP-8)
- Epic 133: The review's lower-severity defects are reproduced, then fixed or closed (spec-pyforge-steward STEWRD-CAP-1, STEWRD-CAP-22, STEWRD-CAP-55, STEWRD-CAP-167, STEWRD-CAP-168, STEWRD-CAP-175; spec-pyforge-unifying-strategy UNIFY-CAP-3, UNIFY-CAP-4, UNIFY-CAP-5, UNIFY-CAP-6, UNIFY-CAP-12)
- Epic 135: One verb says whether this machine is ready for desktop, container or pod work (spec-pyforge-steward STEWRD-CAP-183)
- Epic 136: The rows a lapsed blocker held close (spec-pyforge-steward STEWRD-CAP-5, STEWRD-CAP-166, STEWRD-CAP-175, STEWRD-CAP-179, STEWRD-CAP-182; spec-pyforge-unifying-strategy UNIFY-CAP-15, UNIFY-CAP-16)
- Epic 137: One declaration names every exit-code domain (spec-pyforge-steward:STEWRD-CAP-184; spec-pyforge-core:CORE-CAP-3)
- Epic 138: Story 59.2's capability is re-homed and the last unresolved Story lines name what they build (spec-pyforge-steward STEWRD-CAP-132)
- Epic 139: The session hook reads the commands inside a substitution (spec-pyforge-steward STEWRD-CAP-5)
- Epic 140: A redirection after git push is not read as its remote (spec-pyforge-steward STEWRD-CAP-5)
- Epic 141: Broker TLS is a capability (spec-pyforge-unifying-strategy UNIFY-CAP-21)
- Epic 142: The declaration names five more exit-code domains (spec-pyforge-steward:STEWRD-CAP-184, amended)
- Epic 143: A tag of another spine is written qualified, and MCP placement is one rule (spec-one-chain-per-station:CHNSTN-CAP-9; spec-pyforge-unifying-strategy:UNIFY-CAP-4)
- Epic 144: One way to ask any station for JSON (spec-pyforge-steward:STEWRD-CAP-185)
- Epic 145: The preflight runs a suite whole when its coverage gate only judges reports (spec-pyforge-steward STEWRD-CAP-159)
- Epic 146: A plugin's registration name says whose it is (spec-pyforge-unifying-strategy:UNIFY-CAP-18, amended)
- Epic 147: CAP-183 and CAP-185 read shipped (spec-pyforge-steward STEWRD-CAP-183, STEWRD-CAP-185)
- Epic 150: The sample's skill findings reach steward's skill (no capability text moves)
- Epic 151: nic comes from conda-forge (spec-pyforge-steward STEWRD-CAP-176)
- Epic 152: The Design tier leaves the estate (spec-pyforge-steward STEWRD-CAP-135, amended; spec-python-foundry-cutover deck-carriage, amended)
- Epic 153: A push that touches the platform runs Platform CI's checks first (spec-pyforge-steward STEWRD-CAP-153 and STEWRD-CAP-159, amended)
- Epic 154: The deferral burn-down closes what is done and fixes what is small
- Epic 155: The gates bind every machine and every PR (spec-pyforge-steward STEWRD-CAP-154, STEWRD-CAP-159, STEWRD-CAP-165 and STEWRD-CAP-183, amended)
- Epic 156: The Cursor pilot runs under the same gates (spec-pyforge-steward STEWRD-CAP-186; STEWRD-CAP-159, STEWRD-CAP-165 and STEWRD-CAP-183 amended)
- Epic 157: The pilot's four steward gate gaps close (spec-pyforge-steward STEWRD-CAP-159, STEWRD-CAP-165 and STEWRD-CAP-186, amended)
- Epic 117: The preflight and a PR's CI answer within a measured budget, and a station suite runs once (spec-pyforge-steward STEWRD-CAP-175 / FR-49)
- Epic 148: The estate's Python and pixi are declared once and used everywhere (spec-pyforge-steward STEWRD-CAP-153)
- Epic 149: The platform runs one pixi, one Python and one nodejs (spec-pyforge-steward STEWRD-CAP-153)
- Epic 159: Nothing the estate runs needs the recipe factory's environment, and the estate's environments solve as one (spec-pyforge-steward STEWRD-CAP-187, STEWRD-CAP-188, STEWRD-CAP-189 and STEWRD-CAP-190)
- Epic 160: Every station CI job takes one pytest worker per vCPU (spec-pyforge-steward STEWRD-CAP-175)
- Epic 161: The estate verify after a refresh reads true (spec-pyforge-steward STEWRD-CAP-167)
- Epic 162: marshal's tomlkit cap stops holding the estate back (spec-pyforge-steward STEWRD-CAP-167)
- Epic 163: The Guild's size bound is 3 GiB (spec-pyforge-steward STEWRD-CAP-5 amended)
- Epic 164: The estate installs BMAD v7 from a lock, and its planning store is one program tree (spec-pyforge-steward STEWRD-CAP-191, STEWRD-CAP-192, STEWRD-CAP-193, STEWRD-CAP-194, STEWRD-CAP-195, STEWRD-CAP-196 and STEWRD-CAP-199)
- Epic 165: What moves BMAD and what reads the store read v7, and the way back is proved (spec-pyforge-steward STEWRD-CAP-191, STEWRD-CAP-194, STEWRD-CAP-195, STEWRD-CAP-196, STEWRD-CAP-197, STEWRD-CAP-198 and STEWRD-CAP-199)
- Epic 166: Steward's converted history, and the guild initiative's, pass v7's rules (spec-pyforge-steward STEWRD-CAP-200)
- Epic 167: The fold script writes a new capability's id-map row (STEWRD-CAP-201)
- Epic 168: Every harness gets one contract from one neutral source (STEWRD-CAP-202 to STEWRD-CAP-207)
- Epic 169: The local preflight catches what CI catches, and fixes what a machine can fix (STEWRD-CAP-208)
- Epic 170: The estate runs BMAD v7.3.0 (STEWRD-CAP-196, STEWRD-CAP-209, STEWRD-CAP-210, STEWRD-CAP-211)
- Epic 171: A commit under a fixture identity is refused (STEWRD-CAP-212)
- Epic 172: Build 1 of bmad-method, and three install ids (STEWRD-CAP-213)
- Epic 173: The estate's bmad packages come from conda-forge (STEWRD-CAP-214)
- Epic 174: The trials before the Run stage (pyforge-pipeline-workbench; PPLWKB-CAP-1)
- Epic 175: Bring the service up and sign in (pyforge-pipeline-workbench E22; PPLWKB-CAP-2, PPLWKB-CAP-3, PPLWKB-CAP-4, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-12)
- Epic 177: Record a run started elsewhere (pyforge-pipeline-workbench E16; PPLWKB-CAP-8, PPLWKB-CAP-10, PPLWKB-CAP-11)
- Epic 176: Run a pipeline from a page (pyforge-pipeline-workbench E01; PPLWKB-CAP-5, PPLWKB-CAP-6, PPLWKB-CAP-7, PPLWKB-CAP-8, PPLWKB-CAP-10, PPLWKB-CAP-11)
- Epic 178: Keep the files a run reads and writes (pyforge-pipeline-workbench E19; PPLWKB-CAP-9, PPLWKB-CAP-10, PPLWKB-CAP-11)
- Epic 179: A capability's marker moves to shipped through a tool (STEWRD-CAP-215)
- Epic 180: Atlas's environments lock the newest Kedro and Vizro (STEWRD-REQ-88)
- Epic 181: The estate knows the knowledge packs (STEWRD-CAP-216)
- Epic 182: Watch a run as it happens (pyforge-pipeline-workbench E02; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-13)
- Epic 183: Start a run from a typed form (pyforge-pipeline-workbench E03; PPLWKB-CAP-3, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-14)
- Epic 185: Start a pipeline on a timer (pyforge-pipeline-workbench E18; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-16)
- Epic 186: Upgrade, back up and restore (pyforge-pipeline-workbench E21; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-17)
- Epic 187: Keep every dataset version (pyforge-pipeline-workbench E04; PPLWKB-CAP-6, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-18)
- Epic 188: Give each person the access they need (pyforge-pipeline-workbench E05; PPLWKB-CAP-3, PPLWKB-CAP-4, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-19, PPLWKB-CAP-40)
- Epic 189: Replay a run and see what changed (pyforge-pipeline-workbench E07; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-20)
- Epic 190: See and switch the parts (pyforge-pipeline-workbench E17; PPLWKB-CAP-10, PPLWKB-CAP-21)
- Epic 192: Install on one machine, with or without the internet (pyforge-pipeline-workbench E06; PPLWKB-CAP-7, PPLWKB-CAP-10, PPLWKB-CAP-23)
- Epic 193: Approve a run before it starts (pyforge-pipeline-workbench E09; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-22, PPLWKB-CAP-24)
- Epic 195: Take a run away as a workbook or a deck (pyforge-pipeline-workbench E27; PPLWKB-CAP-26, PPLWKB-CAP-10, PPLWKB-CAP-11)
- Epic 196: Read a project page that nobody wrote (pyforge-pipeline-workbench E28; PPLWKB-CAP-27, PPLWKB-CAP-10, PPLWKB-CAP-11)
- Epic 197: Walk from a figure back to its sources (pyforge-pipeline-workbench E29; PPLWKB-CAP-28, PPLWKB-CAP-10, PPLWKB-CAP-11)
- Epic 198: Open a dashboard as a signed-in person (pyforge-pipeline-workbench E25; PPLWKB-CAP-29, PPLWKB-CAP-10, PPLWKB-CAP-11)
- Epic 199: Let one agent write, run and show (pyforge-pipeline-workbench E26; PPLWKB-CAP-30, PPLWKB-CAP-10)
- Epic 200: Learn the product from a public site (pyforge-pipeline-workbench E33; PPLWKB-CAP-39)
- Epic 201: Run a pipeline that keeps no data (pyforge-pipeline-workbench E31; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-31)
- Epic 202: Run a pipeline in Dagster (pyforge-pipeline-workbench E23; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-32)
- Epic 203: Run a pipeline in Airflow (pyforge-pipeline-workbench E24; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-32)
- Epic 204: Keep large datasets in DuckLake (pyforge-pipeline-workbench E15; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-33)
- Epic 205: Read the ledger from reporting tools (pyforge-pipeline-workbench E13; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-34)
- Epic 206: Say what the data means (pyforge-pipeline-workbench E30; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-35)
- Epic 207: Install on a cluster (pyforge-pipeline-workbench E11; PPLWKB-CAP-10, PPLWKB-CAP-36)
- Epic 208: Add a part that someone else wrote (pyforge-pipeline-workbench E32; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-37)
- Epic 209: Start a project from a template (pyforge-pipeline-workbench E12; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-38)
- Epic 210: Keep projects current with their template (pyforge-pipeline-workbench E14; PPLWKB-CAP-10, PPLWKB-CAP-38)
- Epic 211: One checkout works the same on Windows, macOS and Linux (STEWRD-CAP-217)
- Epic 212: Prove the layer below (pyforge-machine-setup Match; MCHSTP-CAP-1, MCHSTP-CAP-3, MCHSTP-CAP-4, MCHSTP-CAP-5)
- Epic 213: Start on a computer that has only pixi (pyforge-machine-setup E01; MCHSTP-CAP-1, MCHSTP-CAP-7)
- Epic 214: Say what a computer lacks (pyforge-machine-setup E02; MCHSTP-CAP-2)
- Epic 215: Put the programs and settings in place (pyforge-machine-setup E03; MCHSTP-CAP-3)
- Epic 216: Give people and programs the same shell (pyforge-machine-setup E04; MCHSTP-CAP-4)
- Epic 217: Save the private files in one locked archive (pyforge-machine-setup E05; MCHSTP-CAP-5, MCHSTP-CAP-6)
- Epic 218: Restore the private files on the next computer (pyforge-machine-setup E06; MCHSTP-CAP-6)
- Epic 219: Let an agent check and a person write (pyforge-machine-setup E07; MCHSTP-CAP-7)
- Epic 221: Write a second repository's lists (pyforge-machine-setup E08; MCHSTP-CAP-8)
- Epic 222: Publish it where a bare computer finds it (pyforge-machine-setup E09; MCHSTP-CAP-9)
- Epic 223: Recover from a lost computer (pyforge-machine-setup E10; MCHSTP-CAP-10)
- Epic 224: Show all computers on one page (pyforge-machine-setup E11; MCHSTP-CAP-11)
- Epic 225: Fetch and store the archive (pyforge-machine-setup E12; MCHSTP-CAP-12)
- Epic 226: Lock the supply chain (pyforge-governed-analytics E01; GOVANL-CAP-1)
- Epic 228: Serve the local channel and environment bundles (pyforge-governed-analytics E03; GOVANL-CAP-3)
- Epic 229: Gate the routes and catalogue environments (pyforge-governed-analytics E04; GOVANL-CAP-4)
- Epic 230: Register agent skills (pyforge-governed-analytics E05; GOVANL-CAP-5)
- Epic 231: Open the portal and show what runs (pyforge-governed-analytics E06; GOVANL-CAP-6)
- Epic 232: Offer a git remote in PostgreSQL (optional) (pyforge-governed-analytics E07; GOVANL-CAP-7)
- Epic 233: Give data scientists notebooks and published apps (pyforge-governed-analytics E08; GOVANL-CAP-8)
- Epic 235: Bridge AutoSys idempotently (optional) (pyforge-governed-analytics E10; GOVANL-CAP-10)
- Epic 236: Give analysts dashboards (pyforge-governed-analytics E11; GOVANL-CAP-11)
- Epic 237: Serve agent frames (follow-on) (pyforge-governed-analytics E12; GOVANL-CAP-12)
- Epic 238: Report provenance inside the namespace (follow-on) (pyforge-governed-analytics E13; GOVANL-CAP-13)
- Epic 239: Run the product on a developer's computer (pyforge-governed-analytics E14; GOVANL-CAP-14)
- Epic 241: CI holds the merge gate, and local preflight is the agent's choice (STEWRD-CAP-218)
- Epic 245: Every gate sits behind an on-or-off switch (STEWRD-CAP-222)
- Epic 246: Duplicate gates go, and the rest narrow (STEWRD-CAP-223)
- Epic 242: Several preflights and worktrees share one machine (STEWRD-CAP-219)
- Epic 243: Steward's shared registries are derived or split (STEWRD-CAP-220)
- Epic 247: Deferrable work runs after the merge (STEWRD-CAP-224)
- Epic 244: Planning records split, and parallel work is proven (STEWRD-CAP-221)
- Epic 248: Preflight reruns only the lanes that were not green, with optional producer refresh (STEWRD-CAP-218)
- Epic 249: A BMAD package whose repository is archived or gone leaves the suite and the estate (STEWRD-CAP-40, STEWRD-CAP-191)

### Low-risk epics

- Epic 10: python-agent-platform — the host takes root
- Epic 44: Cutover to python-foundry (spec-python-foundry-cutover fnd:CUTOVR-CAP-1 fnd:CUTOVR-CAP-2 fnd:CUTOVR-CAP-3 fnd:CUTOVR-CAP-4 fnd:CUTOVR-CAP-5 fnd:CUTOVR-CAP-6 fnd:CUTOVR-CAP-7 fnd:CUTOVR-CAP-8 fnd:CUTOVR-CAP-9 fnd:CUTOVR-CAP-10)
- Epic 57: One pixi env for the platform image (spec-platform-image-one-pixi-env)
- Epic 64: Frame draft re-grounding at frame-spec#28 `d7213c1` / #29 `4596579` (spec-pyforge-steward STEWRD-CAP-6)
- Epic 99: Every CI surface the operator can pause is declared once, switched by one convention, visible in one place and judged (spec-pyforge-steward STEWRD-CAP-166)
- Epic 105: The preflight never runs two docs-site lanes at once (fix under spec-pyforge-steward STEWRD-CAP-159; no CAP)
- Epic 123: The steward suite is an oracle a second root can run (spec-pyforge-steward STEWRD-CAP-181, STEWRD-CAP-182)
- Epic 122: The steward Spec says what the code does (spec-pyforge-steward STEWRD-CAP-179, STEWRD-CAP-180; the markers and text of existing capabilities)
- Epic 125: The preflight answers on the laptop it is documented for (spec-pyforge-steward STEWRD-CAP-175)
- Epic 134: The review's open rows close (spec-pyforge-steward STEWRD-CAP-5, STEWRD-CAP-165, STEWRD-CAP-175; spec-pyforge-unifying-strategy UNIFY-CAP-15)
- Epic 220: Release Match passes its gates (pyforge-machine-setup Match; MCHSTP-CAP-1, MCHSTP-CAP-2, MCHSTP-CAP-3, MCHSTP-CAP-4, MCHSTP-CAP-5, MCHSTP-CAP-6, MCHSTP-CAP-7)
- Epic 227: Prove every journey and every manifest (pyforge-governed-analytics E02; GOVANL-CAP-2)
- Epic 240: Every station installs as its front alone (UNIFY-CAP-22)

## Test Inventory

| Relative path | Level | Linked stories |
|---------------|-------|----------------|
| `src/shared/packages/pyforge-steward/tests/integration/test_nkp_hub_spawn.py` | integration | none observed |
| `src/shared/packages/pyforge-steward/tests/integration/test_nkp_landing_cards.py` | integration | none observed |
| `src/shared/packages/pyforge-steward/tests/integration/test_nkp_landing_signin.py` | integration | none observed |
| `src/shared/packages/pyforge-steward/tests/integration/test_nkp_probes_offline.py` | integration | none observed |
| `src/shared/packages/pyforge-steward/tests/meta/test_adoption_register.py` | meta | 164.6, 165.5 |
| `src/shared/packages/pyforge-steward/tests/meta/test_agent_brief_template.py` | meta | 168.3 |
| `src/shared/packages/pyforge-steward/tests/meta/test_atlas_environments_lock.py` | meta | none observed |
| `src/shared/packages/pyforge-steward/tests/meta/test_bmad_method_pin.py` | meta | 164.5 |
| `src/shared/packages/pyforge-steward/tests/meta/test_bmad_packages_come_from_conda_forge.py` | meta | none observed |
| `src/shared/packages/pyforge-steward/tests/meta/test_bootstrap_installs_hooks.py` | meta | none observed |
| `src/shared/packages/pyforge-steward/tests/meta/test_cap_citations.py` | meta | 122.3, 122.4, 136.2, 152.1, 165.5, 165.13 |
| `src/shared/packages/pyforge-steward/tests/meta/test_capability_ledger_live.py` | meta | 121.7, 165.7 |
| `src/shared/packages/pyforge-steward/tests/meta/test_cfe_regression_net_paths.py` | meta | 164.11 |
| `src/shared/packages/pyforge-steward/tests/meta/test_ci_enforcement_replaces_receipt.py` | meta | none observed |
| `src/shared/packages/pyforge-steward/tests/meta/test_ci_twin_coverage.py` | meta | 117.48 |
| `src/shared/packages/pyforge-steward/tests/meta/test_cutover_case_list.py` | meta | 120.5, 165.7 |
| `src/shared/packages/pyforge-steward/tests/meta/test_deprecated_build_skills_gone.py` | meta | none observed |
| `src/shared/packages/pyforge-steward/tests/meta/test_derived_registries_live.py` | meta | none observed |
| `src/shared/packages/pyforge-steward/tests/meta/test_detectors_blocking_steps.py` | meta | none observed |
| `src/shared/packages/pyforge-steward/tests/meta/test_detectors_receipt_step.py` | meta | none observed |
| `src/shared/packages/pyforge-steward/tests/meta/test_exit_codes_match_the_exit_declaration.py` | meta | 142.1 |
| `src/shared/packages/pyforge-steward/tests/meta/test_first_portal_slice_provision_list.py` | meta | none observed |
| `src/shared/packages/pyforge-steward/tests/meta/test_five_tier_check.py` | meta | none observed |
| `src/shared/packages/pyforge-steward/tests/meta/test_flag_provider_leak_order.py` | meta | none observed |
| `src/shared/packages/pyforge-steward/tests/meta/test_guild_covers_name_enforcing_work.py` | meta | 166.4 |
| `src/shared/packages/pyforge-steward/tests/meta/test_guild_environment_stations.py` | meta | 22.2 |
| `src/shared/packages/pyforge-steward/tests/meta/test_invariants.py` | meta | none observed |
| `src/shared/packages/pyforge-steward/tests/meta/test_lint_types_bmad_scripts.py` | meta | 93.2, 164.2, 165.11, 166.5 |
| `src/shared/packages/pyforge-steward/tests/meta/test_lint_types_django_tables.py` | meta | none observed |
| `src/shared/packages/pyforge-steward/tests/meta/test_lint_types_mypy_cache_per_environment.py` | meta | none observed |
| `src/shared/packages/pyforge-steward/tests/meta/test_lint_types_platform.py` | meta | none observed |
| `src/shared/packages/pyforge-steward/tests/meta/test_machine_baseline_policy.py` | meta | none observed |
| `src/shared/packages/pyforge-steward/tests/meta/test_machine_readiness_data.py` | meta | 135.1, 135.2, 155.2, 158.6, 159.1 |
| `src/shared/packages/pyforge-steward/tests/meta/test_marp_in_guild_env_story_63_8.py` | meta | 63.8 |
| `src/shared/packages/pyforge-steward/tests/meta/test_mcp_placement.py` | meta | 143.2 |
| `src/shared/packages/pyforge-steward/tests/meta/test_no_station_assumes_local_recipes.py` | meta | 158.7, 159.1, 164.9 |
| `src/shared/packages/pyforge-steward/tests/meta/test_object_store_seam_boundaries.py` | meta | 136.3 |
| `src/shared/packages/pyforge-steward/tests/meta/test_oracle_map.py` | meta | 123.1, 165.5 |
| `src/shared/packages/pyforge-steward/tests/meta/test_pages_workflow.py` | meta | none observed |
| `src/shared/packages/pyforge-steward/tests/meta/test_pixi_task_names_one_per_environment.py` | meta | 159.2 |
| `src/shared/packages/pyforge-steward/tests/meta/test_portability.py` | meta | 123.2, 124.2, 136.1 |
| `src/shared/packages/pyforge-steward/tests/meta/test_pr_preflight_lanes_resolve_under_pixi.py` | meta | none observed |
| `src/shared/packages/pyforge-steward/tests/meta/test_preflight_alone_tail_tasks.py` | meta | 117.30 |
| `src/shared/packages/pyforge-steward/tests/meta/test_preflight_budget_keys.py` | meta | 117.54 |
| `src/shared/packages/pyforge-steward/tests/meta/test_preflight_ci_job_setup.py` | meta | 169.1 |
| `src/shared/packages/pyforge-steward/tests/meta/test_preflight_docs_site_lanes.py` | meta | 124.1 |
| `src/shared/packages/pyforge-steward/tests/meta/test_prove_rows_ci_workflow.py` | meta | none observed |
| `src/shared/packages/pyforge-steward/tests/meta/test_public_contract.py` | meta | 122.2, 165.5, 166.1 |
| `src/shared/packages/pyforge-steward/tests/meta/test_pull_request_exempt_surfaces.py` | meta | 117.48 |
| `src/shared/packages/pyforge-steward/tests/meta/test_release_cadence_runbook.py` | meta | 165.1, 165.5 |
| `src/shared/packages/pyforge-steward/tests/meta/test_remaining_gate_switches.py` | meta | none observed |
| `src/shared/packages/pyforge-steward/tests/meta/test_session_check_entry_points.py` | meta | none observed |
| `src/shared/packages/pyforge-steward/tests/meta/test_shared_registries_live.py` | meta | none observed |
| `src/shared/packages/pyforge-steward/tests/meta/test_skf_domain_skills.py` | meta | 100.11, 165.10 |
| `src/shared/packages/pyforge-steward/tests/meta/test_skf_steward_skill.py` | meta | 165.10 |
| `src/shared/packages/pyforge-steward/tests/meta/test_skill_path_filters.py` | meta | 164.11, 166.5 |
| `src/shared/packages/pyforge-steward/tests/meta/test_station_persona.py` | meta | 165.10 |
| `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py` | meta | 117.14, 117.26, 117.48, 117.49, 117.52, 124.2, 158.1, 158.2, 158.3, 158.5, 164.7, 164.9, 164.11, 165.5, 169.1 |
| `src/shared/packages/pyforge-steward/tests/meta/test_stations_index_boundaries.py` | meta | none observed |
| `src/shared/packages/pyforge-steward/tests/meta/test_steward_persona.py` | meta | 136.4, 165.10 |
| `src/shared/packages/pyforge-steward/tests/meta/test_steward_single_flag_tree.py` | meta | none observed |
| `src/shared/packages/pyforge-steward/tests/meta/test_story_246_2_narrowed_checks_meta.py` | meta | 246.2 |
| `src/shared/packages/pyforge-steward/tests/meta/test_summary_checks_workflows.py` | meta | none observed |
| `src/shared/packages/pyforge-steward/tests/meta/test_ticket_script_environments_carry_uv.py` | meta | 164.16, 164.17 |
| `src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py` | meta | 158.1, 158.2, 158.3, 158.4, 158.5, 165.11, 168.1 |
| `src/shared/packages/pyforge-steward/tests/meta/test_workflow_path_filters_match.py` | meta | 124.2 |
| `src/shared/packages/pyforge-steward/tests/meta/test_workflows_have_no_duplicate_keys.py` | meta | none observed |
| `src/shared/packages/pyforge-steward/tests/meta/test_workspace_lock_sentinels_are_ignored.py` | meta | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_bmad_v7_fold.py` | unit | 164.4, 164.10, 167.1 |
| `src/shared/packages/pyforge-steward/tests/unit/test_bootstrap.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_bootstrap_machine_baseline.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_bootstrap_mcp_config.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_bootstrap_remedies.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_bootstrap_setup.py` | unit | 168.2 |
| `src/shared/packages/pyforge-steward/tests/unit/test_bootstrap_setup_flow.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_budget_check.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_budget_set.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_budget_show.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_capability_registries.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_catalog.py` | unit | 165.3, 166.5 |
| `src/shared/packages/pyforge-steward/tests/unit/test_catalog_versions.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_ci_pause.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_ci_status.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_cli.py` | unit | 133.1, 135.1, 152.1 |
| `src/shared/packages/pyforge-steward/tests/unit/test_cli_json_output.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_corridor.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_cutover.py` | unit | 121.2, 132.1, 165.7, 166.5 |
| `src/shared/packages/pyforge-steward/tests/unit/test_cutover_ledger.py` | unit | 121.1, 124.2, 164.4, 165.5, 165.7 |
| `src/shared/packages/pyforge-steward/tests/unit/test_cutover_ledger_check.py` | unit | 121.6, 124.2, 164.4, 165.5, 165.7, 166.5 |
| `src/shared/packages/pyforge-steward/tests/unit/test_dashboard_admin_and_htmx.py` | unit | 165.5 |
| `src/shared/packages/pyforge-steward/tests/unit/test_dashboard_audit.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_dashboard_cache.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_dashboard_declarations.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_dashboard_export.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_dashboard_filtering.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_dashboard_isolation_proof.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_dashboard_middleware.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_dashboard_navigation.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_dashboard_views.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_deploy_nic.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_deploy_nic_packs.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_deploy_perimeter.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_deploy_profile_plugins.py` | unit | 146.1 |
| `src/shared/packages/pyforge-steward/tests/unit/test_deploy_static.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_derived_registries.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_derived_registries_flag.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_detectors_sweep_flag.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_detectors_sweep_gate.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_duty_protocol.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_estate.py` | unit | 123.3, 164.2, 166.5 |
| `src/shared/packages/pyforge-steward/tests/unit/test_estate_realize.py` | unit | 117.14, 165.2, 166.5 |
| `src/shared/packages/pyforge-steward/tests/unit/test_estate_reconcile.py` | unit | 100.13, 165.5 |
| `src/shared/packages/pyforge-steward/tests/unit/test_estate_verify.py` | unit | 161.1, 163.1 |
| `src/shared/packages/pyforge-steward/tests/unit/test_events_stream_consumer.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_frame_preflight.py` | unit | 165.7 |
| `src/shared/packages/pyforge-steward/tests/unit/test_fresh_clone_class_path.py` | unit | 122.3, 165.5 |
| `src/shared/packages/pyforge-steward/tests/unit/test_gate_flags_flag.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_glass.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_gone_upstreams_stay_out.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_guards.py` | unit | 133.1 |
| `src/shared/packages/pyforge-steward/tests/unit/test_keys_audit_cli.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_keys_audit_drift.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_keys_encrypt_decrypt.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_keys_ghe_credentials.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_keys_host_scoping.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_keys_http_bridge.py` | unit | 165.5 |
| `src/shared/packages/pyforge-steward/tests/unit/test_keys_list.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_keys_plaintext_secret_scan.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_keys_revoke.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_keys_rotate.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_lane_cache_flag.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_lane_cache_producers_flag.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_lint_types_mypy_cache.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_lint_types_not_yet_clean.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_loop_home_root_follows_the_resolver.py` | unit | 100.14 |
| `src/shared/packages/pyforge-steward/tests/unit/test_machine.py` | unit | 135.1, 135.2, 155.2, 158.6, 159.1 |
| `src/shared/packages/pyforge-steward/tests/unit/test_machine_baseline.py` | unit | 168.2 |
| `src/shared/packages/pyforge-steward/tests/unit/test_marketplace_flag_env.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_marketplace_listing.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_marketplace_manifests.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_marketplace_markdown.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_marketplace_pages.py` | unit | 165.5 |
| `src/shared/packages/pyforge-steward/tests/unit/test_measures.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_narrowed_gates_flag.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_native_path_spot_checks_live_tree.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_pages.py` | unit | 165.11 |
| `src/shared/packages/pyforge-steward/tests/unit/test_pages_changes.py` | unit | 133.2 |
| `src/shared/packages/pyforge-steward/tests/unit/test_pages_duty.py` | unit | 165.5, 165.11 |
| `src/shared/packages/pyforge-steward/tests/unit/test_pages_duty_flag_states.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_pages_export.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_pages_export_flag_states.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_pages_flag_states.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_pages_release.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_pages_release_flag_states.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_passport_mint.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_pilot_skills.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_platform_ci_local_concurrency.py` | unit | 117.20 |
| `src/shared/packages/pyforge-steward/tests/unit/test_platform_ci_local_env_sync.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_platform_ci_local_killed_holder.py` | unit | 117.20, 156.4 |
| `src/shared/packages/pyforge-steward/tests/unit/test_pre_push_flag.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_pre_push_gate.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_pre_push_lane_switch.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_precommit_ruff_fix.py` | unit | 169.1 |
| `src/shared/packages/pyforge-steward/tests/unit/test_preflight.py` | unit | 124.1, 165.5 |
| `src/shared/packages/pyforge-steward/tests/unit/test_preflight_alone_tail.py` | unit | 117.30 |
| `src/shared/packages/pyforge-steward/tests/unit/test_preflight_base.py` | unit | 71.15 |
| `src/shared/packages/pyforge-steward/tests/unit/test_preflight_budget.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_preflight_ci.py` | unit | 124.2 |
| `src/shared/packages/pyforge-steward/tests/unit/test_preflight_ci_parity.py` | unit | 169.1 |
| `src/shared/packages/pyforge-steward/tests/unit/test_preflight_concurrency.py` | unit | 117.57 |
| `src/shared/packages/pyforge-steward/tests/unit/test_preflight_critical_path.py` | unit | 117.15, 117.22 |
| `src/shared/packages/pyforge-steward/tests/unit/test_preflight_docs_site_mutex.py` | unit | 117.57 |
| `src/shared/packages/pyforge-steward/tests/unit/test_preflight_inherited_pytest_addopts.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_preflight_lane_cache.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_preflight_lane_identity.py` | unit | 117.57 |
| `src/shared/packages/pyforge-steward/tests/unit/test_preflight_main_only.py` | unit | 117.48 |
| `src/shared/packages/pyforge-steward/tests/unit/test_preflight_prove_row.py` | unit | 117.52, 165.5 |
| `src/shared/packages/pyforge-steward/tests/unit/test_preflight_prove_row_plants.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_preflight_receipt.py` | unit | 71.15, 117.49, 169.1 |
| `src/shared/packages/pyforge-steward/tests/unit/test_preflight_receipt_still_posts.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_preflight_scope.py` | unit | 169.1 |
| `src/shared/packages/pyforge-steward/tests/unit/test_preflight_scratch.py` | unit | 117.19 |
| `src/shared/packages/pyforge-steward/tests/unit/test_preflight_scratch_root.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_preflight_selection.py` | unit | 71.15, 117.30, 117.48, 124.2, 164.11, 169.1 |
| `src/shared/packages/pyforge-steward/tests/unit/test_preflight_stranded_lane.py` | unit | 71.15, 117.58 |
| `src/shared/packages/pyforge-steward/tests/unit/test_preflight_suite_reduction.py` | unit | 145.1 |
| `src/shared/packages/pyforge-steward/tests/unit/test_preflight_verdict_reuse.py` | unit | 117.17, 117.58 |
| `src/shared/packages/pyforge-steward/tests/unit/test_preflight_verify_deferred.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_preflight_workers.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_prove_rows_flag.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_prove_rows_gate.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_provision_env.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_provision_install_class_playbook.py` | unit | 165.5 |
| `src/shared/packages/pyforge-steward/tests/unit/test_provision_list.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_provision_list_modules.py` | unit | 165.3 |
| `src/shared/packages/pyforge-steward/tests/unit/test_provision_module.py` | unit | 164.13, 165.3, 166.5 |
| `src/shared/packages/pyforge-steward/tests/unit/test_provision_plugin.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_provision_runner.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_provision_verify.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_quarantine.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_remaining_gate_surfaces.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_restore_duty.py` | unit | 152.1 |
| `src/shared/packages/pyforge-steward/tests/unit/test_retrofit_flags.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_revoke_duty.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_session.py` | unit | 123.3, 155.3, 165.3, 165.8, 166.5, 168.2 |
| `src/shared/packages/pyforge-steward/tests/unit/test_session_machine_baseline.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_shared_registries.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_skill_forge_beside_v7.py` | unit | 164.7, 166.5 |
| `src/shared/packages/pyforge-steward/tests/unit/test_skill_forge_row.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_skill_forge_writes_the_one_tree.py` | unit | 164.13 |
| `src/shared/packages/pyforge-steward/tests/unit/test_skill_writers_keep_one_tree.py` | unit | 164.13, 165.1, 165.3, 166.5 |
| `src/shared/packages/pyforge-steward/tests/unit/test_sprint_ledger_query.py` | unit | 165.5, 166.5 |
| `src/shared/packages/pyforge-steward/tests/unit/test_steward_names_one_skill_root.py` | unit | 165.5 |
| `src/shared/packages/pyforge-steward/tests/unit/test_story_246_2_remaining_checks.py` | unit | 246.2 |
| `src/shared/packages/pyforge-steward/tests/unit/test_story_52_1_consume_sidecar.py` | unit | 52.1, 165.5 |
| `src/shared/packages/pyforge-steward/tests/unit/test_suite_advance.py` | unit | 124.2, 133.1, 165.5 |
| `src/shared/packages/pyforge-steward/tests/unit/test_suite_fetchers_fail_open.py` | unit | 165.5 |
| `src/shared/packages/pyforge-steward/tests/unit/test_suite_pipeline_truth.py` | unit | 164.5, 164.6, 165.3, 165.5, 166.5 |
| `src/shared/packages/pyforge-steward/tests/unit/test_suite_wired_class_predicates.py` | unit | 164.2, 164.6, 165.3, 165.5 |
| `src/shared/packages/pyforge-steward/tests/unit/test_summary_checks.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_summary_checks_flag.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_sync_config.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_sync_duty.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_sync_github_only_marker.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_sync_reconcile_propagation.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_sync_retry.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_target_version_check_surfaces.py` | unit | 124.3, 148.3, 149.1, 149.2, 149.3 |
| `src/shared/packages/pyforge-steward/tests/unit/test_track.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_track_readers.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_apply.py` | unit | 100.12, 122.3, 164.13, 165.1, 166.5 |
| `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_native_path_spot_checks.py` | unit | 100.14 |
| `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_next_rehearsal.py` | unit | 122.3, 165.1 |
| `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_pin_fan_out.py` | unit | 122.3, 165.1 |
| `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_preflight.py` | unit | 165.1, 166.5 |
| `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_prove_landed.py` | unit | 100.14, 122.3, 123.2, 165.2, 166.5 |
| `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_prove_landed_v7_tree.py` | unit | 164.17 |
| `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_reconcile.py` | unit | 165.1 |
| `src/shared/packages/pyforge-steward/tests/unit/test_workspace.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_workspace_clean_delete.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_workspace_delete_tier3.py` | unit | 165.8, 166.5 |
| `src/shared/packages/pyforge-steward/tests/unit/test_workspace_edges.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_workspace_full_refs.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_workspace_mypy_caches.py` | unit | 117.24 |
| `src/shared/packages/pyforge-steward/tests/unit/test_workspace_preserve_tag.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_workspace_repo_set.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_workspace_repo_set_status_teardown.py` | unit | none observed |
| `src/shared/packages/pyforge-steward/tests/unit/test_workspace_stacked_landing.py` | unit | none observed |

## Story Coverage Matrix

| Story | Title | Linked test files |
|-------|-------|-------------------|
| 1.1 | Steward exists as an installable CLI | none observed |
| 1.2 | Credentials never attach outside their declared host, and the JFrog leak can ... | none observed |
| 1.3 | Secrets Steward stores live encrypted in Git, never as plaintext | none observed |
| 1.4 | Rotating a key never breaks what already trusted it | none observed |
| 1.5 | The operator can see every credential Steward knows about, never a secret value | none observed |
| 1.6 | The operator can ask "is anything host-unscoped right now?" and get a real an... | none observed |
| 1.7 | Retiring a credential leaves a record, not a silent gap | none observed |
| 2.1 | The dashboard builds through Steward, not a bare pixi task the operator has t... | none observed |
| 2.2 | Nothing happens unless something actually changed | none observed |
| 2.3 | The operator can see what would change before it changes | none observed |
| 2.4 | The operator can ask "when did the dashboard last actually deploy?" | none observed |
| 3.1 | Any named pixi environment materializes with one command | none observed |
| 3.2 | A bmad-loop runner and its environment materialize together | none observed |
| 3.3 | The operator can see every environment that exists, before picking one | none observed |
| 3.4 | The environment.yaml sync gate is one command away, not a remembered incantation | none observed |
| 4.1 | A ceiling can be declared, machine-readably | none observed |
| 4.2 | The declared ceiling is one command away | none observed |
| 4.3 | Asking "am I under budget?" never lies | none observed |
| 5.1 | Retire `provision --runner bmad-loop` in favour of `marshal init` | none observed |
| 5.2 | Consume the sprint ledger; never derive story status | none observed |
| 6.1 | `provision --module <name>` | none observed |
| 6.2 | `provision --list-modules` | none observed |
| 6.3 | Partial install is a named failure | none observed |
| 7.1 | One build, whole Guild | none observed |
| 7.2 | The repo at a fixed short path | none observed |
| 7.3 | Credentials never enter image layers | none observed |
| 7.4 | State outlives the container | none observed |
| 7.5 | The image proves itself at build time | none observed |
| 8.1 | Bidirectional propagation | none observed |
| 8.2 | Zero-loop guarantee | none observed |
| 8.3 | Idempotent update processing | none observed |
| 8.4 | The schedule trigger enumerates real candidates | none observed |
| 8.5 | Fail loud, fail alone | none observed |
| 8.6 | Explicit status-vocabulary translation | none observed |
| 8.7 | Assignee and identity-link propagation | none observed |
| 9.1 | Identity at the boundary, declared isolation, and the cache invariant | none observed |
| 9.2 | An unauthorized page is absent, not hidden | none observed |
| 9.3 | The audit trail records what was seen | none observed |
| 9.4 | Export gated server-side | none observed |
| 9.5 | The perimeter ships with the pattern | none observed |
| 9.6 | Isolation proven by tests that cannot pass vacuously | none observed |
| 9.7 | Hosted or static, no fork | none observed |
| 10.1 | The host renders into src/platform | none observed |
| 10.2 | One factory-sourced environment | none observed |
| 10.3 | One image, both engines | none observed |
| 10.4 | The bcrypt pin stops blocking 3.14 | none observed |
| 10.5 | The DB-GPT sidecar image + docker-compose wiring | none observed |
| 11.1 | Langflow joins as a pluggable app | none observed |
| 11.2 | DB-GPT joins via its configured integration pattern | none observed |
| 11.3 | Async work never blocks Django | none observed |
| 11.4 | Isolation and statelessness proven | none observed |
| 12.1 | The vanilla chart with an OCP overlay | none observed |
| 12.2 | GKE as a portability profile | none observed |
| 12.3 | Air-gap parity is a failing check | none observed |
| 13.1 | Workspace verbs over git worktree | none observed |
| 13.2 | Status and the feed-mirror decision | none observed |
| 13.3 | A repo set opens as one workspace | none observed |
| 13.4 | The set reports and tears down safely | none observed |
| 13.5 | `workspace clean --delete` removes a gone or landed workspace without a promp... | none observed |
| 13.6 | A workspace started from another branch is landed once its branch is on main | none observed |
| 13.7 | A landed workspace that holds Tier-3 files deletes, and keeps the files | none observed |
| 14.1 | The pre-flight diff retrodicts a real upgrade | none observed |
| 14.2 | Apply is deliberate, branched, and never clobbers custom | none observed |
| 14.3 | Clobbered custom surfaces are caught and re-applied | none observed |
| 14.4 | The pin fan-out is enumerated, not discovered by red tests | none observed |
| 14.5 | One command proves the upgrade landed | none observed |
| 14.6 | The installer is driven on purpose, and a no-op apply is a refusal | none observed |
| 14.7 | Custom modules survive the core apply | none observed |
| 14.8 | Local edits to installer-owned files are found before and re-applied after | none observed |
| 14.9 | The apply retires deprecation shims on purpose (`--no-shims`) | none observed |
| 14.10 | The `@next` rehearsal exercises CAP-6's fallback and CAP-8's conflict path, r... | none observed |
| 15.1 | One command reports the whole pipeline's truth | none observed |
| 15.2 | One command advances a stale package end-to-end | none observed |
| 15.3 | Five modules wire through the provisioning verb | none observed |
| 15.4 | The upgrade gate spot-checks one native path per class | none observed |
| 15.5 | The cluster bring-up is documented, reproducible, and key-disciplined | none observed |
| 15.6 | The DB-GPT sidecar joins the chart | none observed |
| 15.7 | Redis is hardened, still ephemeral | none observed |
| 15.8 | The 12.1 Tier-3 items are verified on the live cluster | none observed |
| 15.9 | GitHub Projects V2 lands in github_metrics via dlt | none observed |
| 15.10 | OCP as a portability profile | none observed |
| 16.1 | Dependencies are pixi-sourced, single-authority | none observed |
| 16.2 | Startup refuses misconfiguration, two-stage and named | none observed |
| 16.3 | Every process speaks structlog + OTel | none observed |
| 16.4 | Policy is a test suite | none observed |
| 16.5 | Identity is OIDC-delegated, no local passwords | none observed |
| 17.1 | steward init/shell-init detect and prepare the machine | none observed |
| 17.2 | steward setup/initrepo take the machine to green | none observed |
| 18.1 | django-pyforge is the only chrome | none observed |
| 18.2 | The switcher shows only what the user may reach | none observed |
| 18.3 | Two clients, one RS256 assertion | none observed |
| 19.1 | Warden moves and is renamed | none observed |
| 19.2 | Seven more portal shells under the prefix | none observed |
| 20.1 | Wagtail publishes without a deploy | none observed |
| 20.2 | Media, renditions, and a cache that cannot eat the queue | none observed |
| 21.1 | Supervisor tables in public | none observed |
| 21.2 | Atlas MCP on the host, dual-era | none observed |
| 21.3 | start/get survives disconnect | none observed |
| 21.4 | The other seven MCP faces | none observed |
| 21.5 | Front door queries the supervisor | none observed |
| 21.6 | A start tool with no work behind it says so | none observed |
| 22.1 | pyforge dispatches without reimplementing | none observed |
| 22.2 | Warden runs from the session default environment | `src/shared/packages/pyforge-steward/tests/meta/test_guild_environment_stations.py` |
| 22.3 | The command tree walker lives in core and the parity matrix walks the live trees | none observed |
| 22.4 | Every station command follows one grammar, held by a check | none observed |
| 22.5 | Every station command takes --format and --json, held by a check that starts ... | none observed |
| 22.6 | Marshal's five remaining commands take --format and --json | none observed |
| 22.7 | Scribe's nine commands take --format and --json | none observed |
| 22.8 | Herald's eighteen commands take --format and --json | none observed |
| 22.9 | Steward's thirty-nine commands take --format and --json | none observed |
| 23.1 | Same URL, different rows | none observed |
| 24.1 | CloudEvents on redis-broker | none observed |
| 24.2 | Cascades halt; adapters validate | none observed |
| 25.1 | Circuits trip on async too | none observed |
| 25.2 | One DuckDB writer | none observed |
| 25.3 | Validation errors render inline | none observed |
| 25.4 | Restarts reconcile | none observed |
| 26.1 | Revoke takes effect on the next request | none observed |
| 26.2 | Manifests carry secret references only | none observed |
| 26.3 | OpenFeature packages on the channel (operator gate) | none observed |
| 26.4 | One flag flips three surfaces without a redeploy | none observed |
| 26.5 | The flag provider follows langflow onto protobuf 7 | none observed |
| 27.1 | Liquibase on the channel (operator gate) | none observed |
| 27.2 | Pre-upgrade Job and DML-only app role | none observed |
| 27.3 | Stale extraction fails CI | none observed |
| 27.4 | Test databases still migrate | none observed |
| 27.5 | The JDBC driver ships under its own name | none observed |
| 27.6 | The Liquibase Job runs on an empty database and reports nothing home | none observed |
| 28.1 | PostgreSQL driver behind the existing port | none observed |
| 28.2 | Semantic recall | none observed |
| 29.1 | SKF domain skills from station packages | none observed |
| 29.2 | Personas act only through grammar and MCP | none observed |
| 29.3 | Five-tier check | none observed |
| 29.4 | The station skills are recompiled to cover the verbs the contract names | none observed |
| 29.5 | The station skills carry the fixes the 2026-11-05 audit accepted | none observed |
| 30.1 | Remaining console surfaces have a home | none observed |
| 30.2 | Delete the generator and its inbound refs | none observed |
| 31.1 | Class-keyed playbook is the operator path | none observed |
| 31.2 | wired-or-not is class-correct | none observed |
| 31.3 | Fresh clone class-path is proven | none observed |
| 32.1 | Shared hook-spec and plugin registration in pyforge-core | none observed |
| 32.2 | Steward deploy-profile adapters are plugins | none observed |
| 33.1 | SKF domain skill and BMAD persona for steward | none observed |
| 33.2 | First portal slice — provision inventory | none observed |
| 34.1 | Read-only live attach | none observed |
| 34.2 | Kedro writes the Parquet cache | none observed |
| 34.3 | Vectors persist on the plane | none observed |
| 34.4 | Agents cannot reach OLTP | none observed |
| 34.5 | Scribe semantic recall uses the plane | none observed |
| 35.1 | Cluster requires mcp-host | none observed |
| 36.1 | Lane 3 BSL reads the estate cache | none observed |
| 36.2 | Estate cache Vizro page | none observed |
| 37.1 | Declare eight stations five-tier complete | none observed |
| 38.1 | The translator wraps a factory tool over stdio and never claims to be the CRC... | none observed |
| 39.1 | Canonical suite manifest | none observed |
| 39.2 | Metapackage recipe | none observed |
| 39.3 | Generator and batch build | none observed |
| 39.4 | Optional pixi feature bundle (suite:CAP-4) | none observed |
| 40.1 | IdP bearer is verified before mint | none observed |
| 40.2 | redis-broker is durable and bounded | none observed |
| 41.1 | DR contract and PostgreSQL backup | none observed |
| 41.2 | Query-plane process boundary | none observed |
| 41.3 | Scribe DDL moves into the changelog | none observed |
| 41.4 | Broker TLS is verified | none observed |
| 42.1 | MCP transport authorization and a streaming proxy | none observed |
| 42.2 | Agent rate limits and run bounds | none observed |
| 42.3 | Bus delivery semantics and a deployed consumer | none observed |
| 42.4 | Celery hardening and the builds pool | none observed |
| 42.5 | Role namespaces and the tenant claim | none observed |
| 42.6 | The real-Redis backoff test accepts the server's millisecond clock | none observed |
| 43.1 | Split the Dream into living and archive | none observed |
| 43.2 | Station API contract and the /api/v1 collision | none observed |
| 43.3 | In-process station port, no self-call | none observed |
| 43.4 | Golden Path CD by digest | none observed |
| 43.5 | One interpreter story | none observed |
| 43.6 | Platform image moves to Python 3.14 | none observed |
| 43.7 | Sidecar runtime validation on Python 3.14 | none observed |
| 44.1 | The capability ledger and the move-list manifest | none observed |
| 44.2 | The red-team document fixes | none observed |
| 44.3 | Open the foundry | none observed |
| 44.4 | Fold the packages | none observed |
| 44.5 | Move the estate | none observed |
| 44.6 | CFE comes home | none observed |
| 44.7 | The factory island | none observed |
| 44.8 | The working set | none observed |
| 44.9 | Mason submits to conda-forge | none observed |
| 44.10 | Archive local-recipes | none observed |
| 44.11 | Windows-native estate | none observed |
| 44.12 | Cutover flag and replay harness | none observed |
| 44.13 | Memlog fidelity | none observed |
| 44.14 | Rebuild harness and oracle gate | none observed |
| 44.15 | Actions-minutes metering | none observed |
| 45.1 | eval-quality joins the suite | none observed |
| 45.2 | The reviewer is measured against a planted defect | none observed |
| 46.1 | The adoption register governs wiring | none observed |
| 46.2 | utility-skills is provisioned and its ten skills have wielders | none observed |
| 46.3 | TEA is provisioned and `tea-test-review` is a pixi task | none observed |
| 46.4 | bmad-builder is provisioned beside skf, with the cleanup-legacy guard proven | none observed |
| 46.5 | labs-skills arrive by name and by consent | none observed |
| 46.6 | Herald's manticore studio has a root and a proven native path | none observed |
| 46.7 | skf is pinned to `v2.1.0` and suite:CAP-7 is exercised live | none observed |
| 46.8 | CIS is re-provisioned to the packaged revision | none observed |
| 46.9 | pipeline-truth's installed stage reads the applied core, and `wired` is a dec... | none observed |
| 46.10 | The release cadence is one verified runbook | none observed |
| 47.1 | The readiness checklist is live and the pre-flight is its P7 signal | none observed |
| 47.2 | `skf-export` is proven to accept the foundry skills root | none observed |
| 47.3 | `_bmad/**` joins Epic 44's surface and `PROJECTS.md` carries the cutover layout | none observed |
| 47.4 | The foundry stack carries a `bmad-*` floor row | none observed |
| 47.5 | Epic 44 depends on the era tail, and 44.13's scope names the spines | none observed |
| 48.1 | The ledger syncer guards blocked and missing keys | none observed |
| 48.2 | R-18 sizing rewrite | none observed |
| 48.3 | R-19 network baseline | none observed |
| 48.4 | R-20 secrets profile | none observed |
| 48.5 | R-21 observability contract | none observed |
| 48.6 | R-22 live browser streaming, or the pillar deleted | none observed |
| 48.7 | The CAP-axis namespace pass | none observed |
| 48.8 | The Single-Spec merge | none observed |
| 48.9 | OIDC default profile — Keycloak in-cluster, BYO seam kept | none observed |
| 48.10 | The one-container Guild proves itself at build time — CI builds the root Cont... | none observed |
| 48.11 | The platform image can import the warden engine it calls | none observed |
| 49.1 | The verified column on every capability | none observed |
| 49.2 | The capability effect check | none observed |
| 49.3 | CAP-4 in effect — start and get on all eight, with a real disconnect | none observed |
| 49.4 | CAP-7 in effect — the real board, or the criterion says fixture | none observed |
| 49.5 | CAP-11 in effect — the eviction test | none observed |
| 49.6 | CAP-12 in effect — revocation on the next request | none observed |
| 49.7 | CAP-14 in effect — real semantic recall, or the criterion says lexical | none observed |
| 49.8 | CAP-17 in effect — marshal publishes run state to the supervisor | none observed |
| 49.9 | Index — marshal realization-gate effect stories | none observed |
| 49.10 | Index — atlas realization-gate effect stories | none observed |
| 49.11 | Index — herald realization-gate effect stories | none observed |
| 49.12 | Index — mason realization-gate effect stories | none observed |
| 49.13 | Index — scribe realization-gate effect stories | none observed |
| 49.14 | CAP-10 in effect — the resilience primitives get a real caller, or the criter... | none observed |
| 50.1 | The Silo conda-forge recipe exists and is pixi-installable | none observed |
| 50.2 | Local-dev object storage — Silo default, Garage alternative, pixi-provisioned | none observed |
| 50.3 | A minimal S3-client seam proves the exception end-to-end | none observed |
| 51.1 | A BYO-external-PostgreSQL deployment overlay exists, additive to the self-hos... | none observed |
| 51.2 | A BYO-external-Redis deployment overlay exists, additive to the self-hosted d... | none observed |
| 51.3 | The backup/PITR handoff is explicit when the BYO-PostgreSQL overlay is active | none observed |
| 52.1 | Module-template is authoring-only and mybmad is an isolated sidecar never the... | `src/shared/packages/pyforge-steward/tests/unit/test_story_52_1_consume_sidecar.py` |
| 53.1 | The Charter carries the Hub vocabulary map | none observed |
| 53.2 | Company and eight station Frames pass in-repo preflight | none observed |
| 53.3 | One tracked track.json per run | none observed |
| 53.4 | Guards as a library without a second verdict | none observed |
| 53.5 | Adopt the frame-spec v0.3 working draft | none observed |
| 53.6 | Frame identity is the qualified-ref identifier, not the name | none observed |
| 54.1 | Thin oracle for the foundry kernel | none observed |
| 54.2 | Rebuild pyforge-core in foundry | none observed |
| 54.3 | Rebuild steward in foundry | none observed |
| 54.4 | Rebuild marshal in foundry | none observed |
| 54.5 | A/B protocol and pin on foundry | none observed |
| 55.1 | Tracked capability ledger | none observed |
| 55.2 | Extract detector in detectors-ci | none observed |
| 55.3 | verified-in-foundry joins the case list | none observed |
| 56.1 | django-debug-toolbar on platform-dev only | none observed |
| 57.1 | One frozen env replaces the pip `--no-deps` layer | none observed |
| 57.2 | Containerfile drops the pip installer entirely | none observed |
| 57.3 | pixitainer-docker re-evaluated, hand-rolled Containerfile kept | none observed |
| 58.1 | A station's real MCP tool is reachable through a deployed cluster | none observed |
| 58.2 | A station with no real app keeps the slice-1 stub, unchanged | none observed |
| 58.3 | The one unproven run-state row flips to PASS | none observed |
| 59.1 | The Spec ladder is declared and the Charter states the rule | none observed |
| 59.2 | Detectors read one declaration; in-progress is grandfathered | none observed |
| 59.3 | The Charter carries the BMAD cross-walk and pitched stays optional | none observed |
| 59.4 | Design teaching is named; the pull cannot silently rot | none observed |
| 59.5 | One mint-time slugify and two DW families | none observed |
| 59.6 | Shape hygiene — roster, S-N.N, commits, status comments | none observed |
| 59.7 | atlas check= is a finding code only | none observed |
| 60.1 | The catalog config names backends and sources | none observed |
| 60.2 | Publish uses tools we wield; steward records the review | none observed |
| 60.3 | Ship backends — conda channel default | none observed |
| 60.4 | Frame index and a thin browse list | none observed |
| 61.1 | Corridor transports — upload default | none observed |
| 61.2 | Work passport and core schema | none observed |
| 61.3 | As-of glass and mailed query | none observed |
| 61.4 | Signed outbound slice | none observed |
| 61.5 | Quarantine — mint then reject | none observed |
| 62.1 | The catalog names eight measures and their states | none observed |
| 62.2 | Add, switch, and archive without a rewrite | none observed |
| 62.3 | Consumers cite `on` rows only | none observed |
| 63.1 | The `pyforge-guild` feature and environment exist and the Guild tasks live in it | none observed |
| 63.2 | Every agent surface names `pyforge-guild` as the session default | none observed |
| 63.3 | One deny list, one hook — the Guild session guardrails are enforced, not asse... | none observed |
| 63.4 | `steward session check` — one verdict for the session preconditions, run from... | none observed |
| 63.5 | `pyforge-foundry-full` — the fleet's whole dependency closure is one locked a... | none observed |
| 63.6 | No station code assumes the `local-recipes` environment at runtime | none observed |
| 63.7 | Two `platform-ci-local` runs at once never share services or a work dir | none observed |
| 63.8 | `marp` resolves in the Guild env, so `deck-export` runs where every agent runs | `src/shared/packages/pyforge-steward/tests/meta/test_marp_in_guild_env_story_63_8.py` |
| 64.1 | The nine Frames go bare `type: frame` and the README pins the upstream heads | none observed |
| 64.2 | PyForge publishes its Frame conformance profile | none observed |
| 65.1 | Reusable, pluggable, feature-flagged estate sprint ledger query module & BMAD... | none observed |
| 65.2 | The ledger query answers done / running / next in one call | none observed |
| 66.1 | Lint and types gate the ten packages, locally and on the runners alike | none observed |
| 66.2 | The pre-commit set — attribution lines and un-preflighted pushes are refused ... | none observed |
| 66.3 | A pipeline into grep -q never decides a check under pipefail | none observed |
| 67.1 | The SBOM composes the laptop bill of materials on three platforms, with Postg... | none observed |
| 67.2 | One laptop gate proves the laptop needs nothing beyond the SBOM | none observed |
| 67.3 | Every gap and every fat-only pin has a disposition and an owner | none observed |
| 67.4 | Upstream to-dos are tracked in the repo, and only the operator files, tracks ... | none observed |
| 67.5 | The estate points at the SBOM | none observed |
| 67.6 | Index — herald's dossier states the cutover's control plane (herald 26.1) | none observed |
| 67.7 | Index — scribe's instruction surface names the estate first (scribe 21.1) | none observed |
| 67.8 | The cutover spine drops the archive | none observed |
| 67.9 | The conda-recipe-manager click notes state the cap as it stands | none observed |
| 68.1 | A workspace archive holds the work, not the environments, and one bad record ... | none observed |
| 68.2 | The pre-push gate skips a push that carries nothing new, and its journal name... | none observed |
| 69.1 | `workspace clean` keeps a note, not a tarball, for a worktree already on its ... | none observed |
| 70.1 | Steward reads the workspace source and branch, and `origin/main`, by their fu... | none observed |
| 71.1 | Every preflight run journals each lane's wall time and exit code | none observed |
| 71.2 | The preflight runs the lanes CI would run for the diff, read from the workflo... | none observed |
| 71.3 | Selected lanes run concurrently and share no mutable state | none observed |
| 71.4 | A station's coverage gate reuses its own suite's run | none observed |
| 71.5 | The two lanes every branch runs fit the budget | none observed |
| 71.6 | The large suites run under pytest-xdist, locally and in CI alike | none observed |
| 71.7 | The one-minute budget is a check that reads the journal | none observed |
| 71.8 | A preflight lane's scratch lives outside the checkout | none observed |
| 71.9 | A reduced suite lane never fails on a segment that selects no tests | none observed |
| 71.10 | A stopped lane is journaled cancelled, and the lane that stopped the run red | none observed |
| 71.11 | No lane process outlives a stop, and a reduced lane cut short is never ok | none observed |
| 71.12 | Every cancelled lane names what stopped the run | none observed |
| 71.13 | A second SIGINT never deadlocks the preflight's interrupt handler | none observed |
| 71.14 | Every PR runs the dependency-completeness test, locally and in CI | none observed |
| 71.15 | A branch bound for the execution branch selects its preflight lanes against t... | `src/shared/packages/pyforge-steward/tests/unit/test_preflight_base.py`, `src/shared/packages/pyforge-steward/tests/unit/test_preflight_receipt.py`, `src/shared/packages/pyforge-steward/tests/unit/test_preflight_selection.py`, `src/shared/packages/pyforge-steward/tests/unit/test_preflight_stranded_lane.py` |
| 72.1 | The Guild environment answers pyforge mason | none observed |
| 72.2 | Mason's five-tier skill cell requires its station skill and conda-forge-expert | none observed |
| 73.1 | `steward session check` reads `marshal seed check`'s envelope, whatever its e... | none observed |
| 74.1 | A station streams bytes to object storage by sha256 key — herald's deck expor... | none observed |
| 74.2 | The chart names the bucket and prefix per environment and reaches only the co... | none observed |
| 75.1 | `steward keys` resolves the GitHub Enterprise host with a read identity and a... | none observed |
| 76.1 | The one flag tree carries per-environment values, so off in production is a v... | none observed |
| 76.2 | Every flag in the tree carries its owner, story and cleanup clock in flagd me... | none observed |
| 76.3 | The ledger query's flags fold into the one tree and evaluate through OpenFeature | none observed |
| 76.4 | The pyforge.three_surfaces demo flag leaves the tree | none observed |
| 77.1 | The console lists Tier-2 Specs and the archived Dreams | none observed |
| 78.1 | The platform refuses Langflow auto-login and honours an IdP revocation on the... | none observed |
| 79.1 | The session check and the dispatch preamble read each other's real output | none observed |
| 80.1 | The Platform CI `test` job runs the chart tests, and a skipped one fails there | none observed |
| 81.1 | The session check reads a declared-off kit layer as silent | none observed |
| 82.1 | The session check's kit remedy applies the kit | none observed |
| 83.1 | `steward keys` resolves its `_http` bridge on first use and reports a missing... | none observed |
| 83.2 | Login works on the plain-HTTP local stack, and `sync` retries rate limits and... | none observed |
| 83.3 | The platform chart and the compose stack run a Postgres image that carries pg... | none observed |
| 84.1 | An audit purge records itself, and the audit table is append-only by privilege | none observed |
| 84.2 | An audit read records its scope, and the perimeter refuses an over-long identity | none observed |
| 84.3 | Trusted ingress addresses are IP networks | none observed |
| 84.4 | Sync skips a board item marked GitHub-only | none observed |
| 84.5 | The GitHub-only marker tests can fail, and config refuses half declarations | none observed |
| 85.1 | The session hook refuses deleting protected branches and loop homes | none observed |
| 85.2 | The protected-ref list is declared once and the live rulesets are proven to m... | none observed |
| 85.3 | The pre-push gate skips a push it can prove carries only preserve or archive ... | none observed |
| 85.4 | The hook denies every protected-ref deletion and any deletion that orphans co... | none observed |
| 85.5 | Workspace clean parks unlanded commits as a preserve tag before removing the ... | none observed |
| 85.6 | Every command a session denial names as the sanctioned form exists | none observed |
| 85.7 | The session-denial form check never stamps the real spec-surface baseline | none observed |
| 85.8 | An agent session never writes outside this repository | none observed |
| 85.9 | The session hook reads its denial roster from its own tree | none observed |
| 86.1 | Deploy perimeter renders the ASGI application it is given | none observed |
| 87.1 | The platform host boots without Herald and says why | none observed |
| 87.2 | The platform host boots without Langflow, and the full-stack env runs it | none observed |
| 87.3 | The host forwards Herald's webhooks to the mcp-host sidecar | none observed |
| 87.4 | The herald webhook forward closes its review findings | none observed |
| 87.5 | The herald webhook forward survives a client disconnect and proves AC 6 in an... | none observed |
| 88.1 | The preflight runs each task once, after its dependencies | none observed |
| 89.1 | A killed `platform-ci-local` run never blocks the next one | none observed |
| 90.1 | A pytest the preflight starts never inherits another run's basetemp | none observed |
| 91.1 | The stations index lists each station portal as mounted or absent, and why | none observed |
| 92.1 | The unsplit-Redis eviction guard proves broker loss on every run | none observed |
| 93.1 | The lint gate covers the nine django portal packages, and its not-yet-clean l... | none observed |
| 93.2 | The lint gate covers the repository's own scripts in `_bmad/scripts/` | `src/shared/packages/pyforge-steward/tests/meta/test_lint_types_bmad_scripts.py` |
| 94.1 | No platform test leaves structlog configured differently | none observed |
| 95.1 | The portal packages and the platform target Python 3.14 | none observed |
| 96.1 | `platform-ci-local` never runs a stage on a stale env | none observed |
| 97.1 | The not-yet-clean ceiling may shrink but never grow | none observed |
| 98.1 | Station tests run when what they read changes | none observed |
| 99.1 | The CI surfaces are declared once and the workflows are judged against them | none observed |
| 99.2 | Every CI job carries its pause switch | none observed |
| 99.3 | The operator sees the pause state of every CI surface in one command | none observed |
| 99.4 | The operator pauses and resumes a CI surface through one journaled path | none observed |
| 99.5 | The preflight honors what CI will skip, and says so | none observed |
| 99.6 | A paused expensive build still runs once a week | none observed |
| 99.7 | The hand-disabled workflows are retired or parked, and the convention is docu... | none observed |
| 99.8 | A red main run on a CI surface reaches the next preflight | none observed |
| 99.9 | The CI pause dry-run test carries its own clock | none observed |
| 100.1 | The pin policy is declared once and an upgrade is judged against it | none observed |
| 100.2 | One command moves the library pins on the policy and restores what the upgrad... | none observed |
| 100.3 | Every derived surface regenerates from the lock by its own generator | none observed |
| 100.4 | The refreshed estate proves itself in every environment and every station suite | none observed |
| 100.5 | A moved pin is realized, not just locked | none observed |
| 100.6 | The hand sequence is retired by one how-to and one pointer | none observed |
| 100.7 | The first refresh lands through the path | none observed |
| 100.8 | The bmad-method pin is capped below 7 until the move to v7 lifts it | none observed |
| 100.9 | BMAD core moves to 6.12.4, the last 6.x release, through the upgrade path | none observed |
| 100.10 | Skill Forge moves to 12.0.0 with the core, through the same apply | none observed |
| 100.11 | The eight station briefs pass Skill Forge's brief validator and name the acti... | `src/shared/packages/pyforge-steward/tests/meta/test_skf_domain_skills.py` |
| 100.12 | The apply lays a custom module's skill folders from the locked package | `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_apply.py` |
| 100.13 | The suite generator takes its moves from the lock and never raises a held pac... | `src/shared/packages/pyforge-steward/tests/unit/test_estate_reconcile.py` |
| 100.14 | prove-landed's loop-home gate asks marshal | `src/shared/packages/pyforge-steward/tests/unit/test_loop_home_root_follows_the_resolver.py`, `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_native_path_spot_checks.py`, `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_prove_landed.py` |
| 100.15 | The suite metapackage carries the pin policy's cap and passes its own test | none observed |
| 100.16 | The bmad-drift-check task says when it exits non-zero | none observed |
| 101.1 | The `platform-ci-local` stubs leak no process, and the holder scan takes seconds | none observed |
| 102.1 | The Pages workflow is steward's and fires only on the published inputs | none observed |
| 102.2 | One Pages workflow in upstream shape builds on every change and deploys only ... | none observed |
| 102.3 | `steward pages build\|deploy\|status` replaces `deploy dashboard` and `deploy... | none observed |
| 102.4 | The Pages build mounts atlas's Kedro-Viz export from a workflow artifact and ... | none observed |
| 102.5 | `configure-pages` is authoritative on every host and the artifact ships as a ... | none observed |
| 103.1 | `steward ci status` reports the master switch, and every surface it pauses | none observed |
| 103.2 | `estate reconcile` writes the bmad-suite floors from the batch, not the network | none observed |
| 103.3 | `pyforge-ci` is stdlib-only, as its tasks say | none observed |
| 103.4 | The `ci-surface-gates` tests write their fixtures under `tmp_path` | none observed |
| 103.5 | The preflight keys each lane by its task and its environment | none observed |
| 103.6 | A touched-scope preflight leaves the other lanes to CI, and `verify-deferred`... | none observed |
| 103.7 | `steward ci status` reads no runs for a retired row, so a landing records the... | none observed |
| 104.1 | cfe-regression-net runs when a script its tests load changes | none observed |
| 105.1 | The preflight never runs two docs-site lanes at once | none observed |
| 106.1 | The two `mypy` lanes keep separate caches | none observed |
| 107.1 | A stranded preflight lane is refused, and pr-preflight-lanes resolves under pixi | none observed |
| 108.1 | `estate reconcile` reds on a failed generator, and a retired CI row is never ... | none observed |
| 109.1 | The reset marketplace has a product brief | none observed |
| 109.2 | Three pilot skills run without the estate environment | none observed |
| 109.3 | A marketplace tree renders a Pages index from listings | none observed |
| 109.4 | 109.4: The teammate CLI bmp shares the catalog engine | none observed |
| 109.5 | Contribution lanes wait on a desk test and a Wizard-of-Oz pilot | none observed |
| 109.6 | The cards and the catalog note carry Claude Code's Round 0 result | none observed |
| 109.7 | The pilot skills and cards fix what Round 0 found | none observed |
| 109.8 | The marketplace closes Story 109.3's deferred review rows | none observed |
| 110.1 | Every steward PRD FR arrow names the Spec capability that realizes it | none observed |
| 111.1 | The steward Spec's fold-cut capability text is restored, and the foundry inhe... | none observed |
| 112.1 | The Platform CI `test` job installs only what its runner image lacks, and its... | none observed |
| 113.1 | Steward's archived Spec folders and its superseded preparatory spec move to t... | none observed |
| 114.1 | `steward budget`: a declared ceiling and an honest spend signal sits behind a... | none observed |
| 114.2 | Frame draft re-grounding: the estate claims conformance the way the draft now... | none observed |
| 114.3 | `workspace clean` removes merged worktrees, archived rather than deleted sits... | none observed |
| 114.4 | only the worktrees it created; Marshal's loop-homes stay invisible sits behin... | none observed |
| 114.5 | the deployment perimeter ships with the pattern sits behind a kill switch | none observed |
| 114.6 | the pre-commit set: attribution lines and un-preflighted pushes are refused b... | none observed |
| 114.7 | steward reads `origin/main` and its own branches by their full refs sits behi... | none observed |
| 114.8 | One client, carrying identity sits behind a kill switch | none observed |
| 114.9 | 114.9: the retrofit kill switches retire on their cleanup date | none observed |
| 115.1 | Steward's 36 archived Dreams leave the live tree | none observed |
| 116.1 | Steward's absorbed Spec folders and the intake drops move to the archive home | none observed |
| 117.1 | The steward suite runs under pytest-xdist and its serial remainder alone | none observed |
| 117.2 | A station's coverage floor is judged from its own suite's run, and coverage-g... | none observed |
| 117.3 | The preflight admits lanes longest-first by the cores they will use | none observed |
| 117.4 | Each station suite runs as its package-local and live-tree halves | none observed |
| 117.5 | preflight-budget names every lane over its journal-derived budget | none observed |
| 117.6 | Image builds leave the pull-request path for main and the nightly canary | none observed |
| 117.7 | The CI workflows run what the diff touches, with pinned tools and parallel de... | none observed |
| 117.8 | The CFE regression net leaves the pull-request path, and the PR keeps its met... | none observed |
| 117.9 | 117.9: The steward suite's slowest tests shed their subprocesses, repos and s... | none observed |
| 117.10 | Each station suite runs as N sharded jobs whose coverage the gate merges | none observed |
| 117.11 | The changes gate and the gate diffs run on shallow fetches of the PR base | none observed |
| 117.12 | The platform suite runs under xdist, its checks in a parallel job | none observed |
| 117.13 | The herald job builds on the checkout's filesystem | none observed |
| 117.14 | The trigger map is derived once and the lockfile is read by the C loader | `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`, `src/shared/packages/pyforge-steward/tests/unit/test_estate_realize.py` |
| 117.15 | A fresh worktree admits lanes longest-first and an xdist lane's workers follo... | `src/shared/packages/pyforge-steward/tests/unit/test_preflight_critical_path.py` |
| 117.16 | The scripts-lib lane runs under xdist and builds its flag reports once | none observed |
| 117.17 | A push reuses the green verdict its tree already has | `src/shared/packages/pyforge-steward/tests/unit/test_preflight_verdict_reuse.py` |
| 117.18 | The PR workflows write caches from main only, and the changes job fetches no ... | none observed |
| 117.19 | Every preflight lane writes bytecode, whatever its caller says | `src/shared/packages/pyforge-steward/tests/unit/test_preflight_scratch.py` |
| 117.20 | The platform-ci-local concurrency tests start the second run when the first h... | `src/shared/packages/pyforge-steward/tests/unit/test_platform_ci_local_concurrency.py`, `src/shared/packages/pyforge-steward/tests/unit/test_platform_ci_local_killed_holder.py` |
| 117.21 | The longest PR jobs run as parallel shards and jobs | none observed |
| 117.22 | The docs-site slot holds the cores its widest lane will take, and that lane g... | `src/shared/packages/pyforge-steward/tests/unit/test_preflight_critical_path.py` |
| 117.23 | Platform CI's test job runs as three shards | none observed |
| 117.24 | A new workspace starts with the mypy caches of the last one | `src/shared/packages/pyforge-steward/tests/unit/test_workspace_mypy_caches.py` |
| 117.25 | The live halves' shard durations hold the ids CI looks up | none observed |
| 117.26 | The workers of one run share the trigger-map derivation | `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py` |
| 117.27 | Each station's coverage gate runs on the runner's Python | none observed |
| 117.28 | Atlas's live half runs as two shards | none observed |
| 117.29 | Lint and types restores mypy caches from an older lock | none observed |
| 117.30 | The preflight runs doctor's CPU speed-budget test with no other lane | `src/shared/packages/pyforge-steward/tests/meta/test_preflight_alone_tail_tasks.py`, `src/shared/packages/pyforge-steward/tests/unit/test_preflight_alone_tail.py`, `src/shared/packages/pyforge-steward/tests/unit/test_preflight_selection.py` |
| 117.31 | Platform CI's services read healthy within seconds of starting | none observed |
| 117.32 | CI environments carry the headless Chromium they launch, not the full one | none observed |
| 117.33 | Herald's live half runs as four shards | none observed |
| 117.34 | Marshal's suite splits by the durations its tests take now | none observed |
| 117.35 | The sharded suites split by the runner's own times | none observed |
| 117.36 | The CI-surface check parses each workflow once, and the flag inventory's test... | none observed |
| 117.37 | The session hook's tests run it in-process | none observed |
| 117.38 | Warden's package half runs as two shards | none observed |
| 117.39 | The image builds delete the runner's toolchains only when the disk is short | none observed |
| 117.40 | Platform CI's opt-in jobs run on a dispatch only when its inputs ask | none observed |
| 117.41 | A crowded station-tests run gives eight suites one shard fewer | none observed |
| 117.42 | The kedro catalog check runs once, on atlas's shorter live shard | none observed |
| 117.43 | Platform CI's test job restores the warden environment from the pixi cache | none observed |
| 117.44 | The docker builds whose images are never pushed keep their layers uncompressed | none observed |
| 117.45 | Scribe's live half runs on every team-memory edit | none observed |
| 117.46 | The golden-path promotion runs beside the container smokes, and a gate publis... | none observed |
| 117.47 | The golden-path promotion builds its three images at once | none observed |
| 117.48 | A green full preflight answers for every job that runs only on main | `src/shared/packages/pyforge-steward/tests/meta/test_ci_twin_coverage.py`, `src/shared/packages/pyforge-steward/tests/meta/test_pull_request_exempt_surfaces.py`, `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`, `src/shared/packages/pyforge-steward/tests/unit/test_preflight_main_only.py`, `src/shared/packages/pyforge-steward/tests/unit/test_preflight_selection.py` |
| 117.49 | A full preflight reuses a lane's green verdict from the run its commit descen... | `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`, `src/shared/packages/pyforge-steward/tests/unit/test_preflight_receipt.py` |
| 117.50 | Every pytest preflight lane is measured for test-level reuse | none observed |
| 117.51 | The heaviest preflight lanes rerun only the tests a change can reach | none observed |
| 117.52 | Steward's two slowest test modules make what they share once per run | `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`, `src/shared/packages/pyforge-steward/tests/unit/test_preflight_prove_row.py` |
| 117.53 | The FILE flag provider is ready when it is set, with no polling wait | none observed |
| 117.54 | The preflight budget rows match the lanes a full run runs | `src/shared/packages/pyforge-steward/tests/meta/test_preflight_budget_keys.py` |
| 117.55 | The subprocesses the heaviest preflight lanes' tests start are profiled | none observed |
| 117.56 | The hook's receipt, push and tool tests run the hook in-process | none observed |
| 117.57 | The preflight's tests fix the core count they run on | `src/shared/packages/pyforge-steward/tests/unit/test_preflight_concurrency.py`, `src/shared/packages/pyforge-steward/tests/unit/test_preflight_docs_site_mutex.py`, `src/shared/packages/pyforge-steward/tests/unit/test_preflight_lane_identity.py` |
| 117.58 | The pre-push hook reuses a green verdict whenever the tree and environments m... | `src/shared/packages/pyforge-steward/tests/unit/test_preflight_stranded_lane.py`, `src/shared/packages/pyforge-steward/tests/unit/test_preflight_verdict_reuse.py` |
| 117.59 | a performance kit measures the preflight on each machine | none observed |
| 117.61 | the interrupt test starts its timer after the handler is ready | none observed |
| 118.1 | steward deploy nic brings up and tears down an NKP cluster on local kind | none observed |
| 118.2 | nebi-pack and the data-science pack reach Healthy on kind and a notebook spawns | none observed |
| 118.3 | 118.3: The gitops branch of the monorepo is the GitOps source and a Hetzner c... | none observed |
| 118.4 | steward deploy nic down tears the cluster down without a prompt | none observed |
| 118.5 | deploy nic up installs the packs under nebari-apps and waits for the sync it ... | none observed |
| 118.6 | The attended NKP sign-in, spawn and landing probes are tracked commands | none observed |
| 118.7 | deploy nic finds kubectl and helm in the pyforge-steward environment | none observed |
| 118.8 | The gitops branch has one named writer, enforced | none observed |
| 118.9 | The gitops branch is guarded before any cloud run | none observed |
| 118.10 | The guild image's secret scan passes on the test keypair | none observed |
| 119.1 | A worker runs a station verb from one closed table | none observed |
| 119.2 | Five read faces run their verb | none observed |
| 119.3 | start_build builds a tracked recipe on the builds pool | none observed |
| 119.4 | start_loop dispatches only for an admin with the flag on | none observed |
| 120.1 | The cutover Spec and its decisions name one writer, no fold and a self-hosted... | none observed |
| 120.2 | The regenerate and ledger Specs follow the rulings, and the ledger schema is ... | none observed |
| 120.3 | Epic 44, the epic bindings and the chain standard say what is true | none observed |
| 120.4 | The nine Frames point at the seed and agree with the rulings | none observed |
| 120.5 | The case list counts itself and covers the Launch slice | `src/shared/packages/pyforge-steward/tests/meta/test_cutover_case_list.py` |
| 121.1 | A generator derives the capability ledger from the live Specs | `src/shared/packages/pyforge-steward/tests/unit/test_cutover_ledger.py` |
| 121.2 | steward cutover plans the ledger and no longer copies trees | `src/shared/packages/pyforge-steward/tests/unit/test_cutover.py` |
| 121.3 | The capability ledger takes the rulings: archived rows leave, modes and expir... | none observed |
| 121.4 | A chain write off the writer is refused in session | none observed |
| 121.5 | The host, platform and portals get their foundry contract | none observed |
| 121.6 | The ledger check refuses a row that contradicts its Spec or the rules | `src/shared/packages/pyforge-steward/tests/unit/test_cutover_ledger_check.py` |
| 121.7 | The capability ledger is regenerated from the swept Specs and holds | `src/shared/packages/pyforge-steward/tests/meta/test_capability_ledger_live.py` |
| 122.1 | The steward Spec's markers, numbers and names match the tree, and restore and... | none observed |
| 122.2 | Steward's public contract is one companion and a test fails when the code has... | `src/shared/packages/pyforge-steward/tests/meta/test_public_contract.py` |
| 122.3 | Steward's help and output cite today's capability ids | `src/shared/packages/pyforge-steward/tests/meta/test_cap_citations.py`, `src/shared/packages/pyforge-steward/tests/unit/test_fresh_clone_class_path.py`, `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_apply.py`, `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_next_rehearsal.py`, `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_pin_fan_out.py`, `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_prove_landed.py` |
| 122.4 | Comments and docstrings in steward's source and tests cite today's capability... | `src/shared/packages/pyforge-steward/tests/meta/test_cap_citations.py` |
| 122.5 | The steward and host Specs close on what landed: shipped markers and one Surf... | none observed |
| 123.1 | Every steward capability names the modules that realize it and the tests that... | `src/shared/packages/pyforge-steward/tests/meta/test_oracle_map.py` |
| 123.2 | One steward module names this root's layout and repository, and prove-landed ... | `src/shared/packages/pyforge-steward/tests/meta/test_portability.py`, `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_prove_landed.py` |
| 123.3 | Estate plan refuses when its pixi dry run fails, and the share-tree tests say... | `src/shared/packages/pyforge-steward/tests/unit/test_estate.py`, `src/shared/packages/pyforge-steward/tests/unit/test_session.py` |
| 124.1 | Every suite that marked its live-tree readers has its two task halves | `src/shared/packages/pyforge-steward/tests/meta/test_preflight_docs_site_lanes.py`, `src/shared/packages/pyforge-steward/tests/unit/test_preflight.py` |
| 124.2 | Each split suite runs its live-tree half as its own CI job | `src/shared/packages/pyforge-steward/tests/meta/test_portability.py`, `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`, `src/shared/packages/pyforge-steward/tests/meta/test_workflow_path_filters_match.py`, `src/shared/packages/pyforge-steward/tests/unit/test_cutover_ledger.py`, `src/shared/packages/pyforge-steward/tests/unit/test_cutover_ledger_check.py`, `src/shared/packages/pyforge-steward/tests/unit/test_preflight_ci.py`, `src/shared/packages/pyforge-steward/tests/unit/test_preflight_selection.py`, `src/shared/packages/pyforge-steward/tests/unit/test_suite_advance.py` |
| 124.3 | Core's, the kit's and steward's manifests state Python 3.14, a check holds ev... | `src/shared/packages/pyforge-steward/tests/unit/test_target_version_check_surfaces.py` |
| 124.4 | The cutover-ledger write kill switch joins the flag tree and every shipped-fl... | none observed |
| 124.5 | Each persona names the MCP tools its station's face serves, and the host Spec... | none observed |
| 125.1 | Steward's suite and the preflight module run on a macOS laptop | none observed |
| 125.2 | Marshal's and core's suites and the seed update run on a macOS laptop | none observed |
| 125.3 | Doctor's, mason's, scribe's and the scripts suites run on a macOS laptop | none observed |
| 125.4 | The laptop preflight's local prerequisites are written down, and the prefligh... | none observed |
| 126.1 | The checkout is clean on a case-insensitive filesystem | none observed |
| 126.2 | Every environment carries git, and macOS carries bash 4 and GNU find | none observed |
| 126.3 | Steward's remaining Linux assumptions and stale operator text are corrected | none observed |
| 126.4 | Marshal reads a zombie without /proc, and its remedies name commands that exist | none observed |
| 126.5 | The four compiled station skills match their CLIs | none observed |
| 126.6 | Every row this change opened is closed, and the preflight is green with fewer... | none observed |
| 127.1 | The platform host installs steward's corridor app | none observed |
| 127.2 | The corridor duties run against the platform's database | none observed |
| 128.1 | The platform suite and its checks run on a macOS laptop | none observed |
| 129.1 | A killed test run leaves no stand-in server behind | none observed |
| 130.1 | The Pages workflow writes the changes input | none observed |
| 130.2 | The marketplace's pages wear the site's theme | none observed |
| 131.1 | Playwright's browsers install from pixi on linux-64, osx-arm64 and win-64 | none observed |
| 132.1 | cutover flip reads bmad-loop's own run state | `src/shared/packages/pyforge-steward/tests/unit/test_cutover.py` |
| 133.1 | Suite advance refuses before it edits, and steward's exit codes stay in its d... | `src/shared/packages/pyforge-steward/tests/unit/test_cli.py`, `src/shared/packages/pyforge-steward/tests/unit/test_guards.py`, `src/shared/packages/pyforge-steward/tests/unit/test_suite_advance.py` |
| 133.2 | The workflows and scripts steward runs do what they name | `src/shared/packages/pyforge-steward/tests/unit/test_pages_changes.py` |
| 133.3 | The platform suite's test stage runs without a container engine, on a UTF-8 d... | none observed |
| 133.4 | The front door streams its child, the diff guards read the merge base, and th... | none observed |
| 134.1 | The promotion records the registry digest after a push, and the image ID when... | none observed |
| 134.2 | The session hook reads every form of a command its rules name | none observed |
| 134.3 | The doctor, herald and scribe station skills describe the code as it is | none observed |
| 134.4 | The atlas package's agent instructions name kedro-test as the whole suite | none observed |
| 135.1 | Steward init reads its checks from a tracked file and reports the desktop pro... | `src/shared/packages/pyforge-steward/tests/meta/test_machine_readiness_data.py`, `src/shared/packages/pyforge-steward/tests/unit/test_cli.py`, `src/shared/packages/pyforge-steward/tests/unit/test_machine.py` |
| 135.2 | The container, pod, ocp and nkp profiles say what each needs | `src/shared/packages/pyforge-steward/tests/meta/test_machine_readiness_data.py`, `src/shared/packages/pyforge-steward/tests/unit/test_machine.py` |
| 135.3 | One onboarding tutorial takes a bare machine to a ready verdict per profile | none observed |
| 136.1 | Steward's last two modules derive the station-packages directory from the roo... | `src/shared/packages/pyforge-steward/tests/meta/test_portability.py` |
| 136.2 | Three steward package-data files cite today's capability ids | `src/shared/packages/pyforge-steward/tests/meta/test_cap_citations.py` |
| 136.3 | The host's ingest imports steward's transport by its public name | `src/shared/packages/pyforge-steward/tests/meta/test_object_store_seam_boundaries.py` |
| 136.4 | The eight station personas cite their requirements and capabilities in qualif... | `src/shared/packages/pyforge-steward/tests/meta/test_steward_persona.py` |
| 136.5 | Story lines in steward's epics cite today's capability ids | none observed |
| 136.6 | The tests that ran in no CI job run in one | none observed |
| 136.7 | Each sharded suite splits by recorded durations | none observed |
| 136.8 | The seven atlas gate tasks run in atlas's own environment | none observed |
| 136.9 | The two named-test steps have a local preflight lane | none observed |
| 136.10 | Six station skills and their briefs cite the persona ids in qualified form | none observed |
| 136.11 | The Story lines the page did not resolve name their capabilities | none observed |
| 137.1 | One declaration names every exit-code domain | none observed |
| 138.1 | Story 59.2's capability is re-homed and two Story lines name what they build | none observed |
| 139.1 | The session hook reads the commands inside a substitution | none observed |
| 140.1 | A redirection after git push is not read as its remote | none observed |
| 141.1 | Broker TLS is a capability, and the Story and code that build it cite it | none observed |
| 142.1 | The declaration names the exit-code domains of mason, herald, steward, scribe... | `src/shared/packages/pyforge-steward/tests/meta/test_exit_codes_match_the_exit_declaration.py` |
| 143.1 | Steward's source cites other spines' decisions qualified | none observed |
| 143.2 | Where a station's MCP code lives is one rule, and where each station keeps st... | `src/shared/packages/pyforge-steward/tests/meta/test_mcp_placement.py` |
| 144.1 | Every station verb that prints JSON accepts both spellings | none observed |
| 145.1 | The preflight runs a suite whole when its coverage gate only judges reports | `src/shared/packages/pyforge-steward/tests/unit/test_preflight_suite_reduction.py` |
| 146.1 | Every plugin registration name starts with its package's token | `src/shared/packages/pyforge-steward/tests/unit/test_deploy_profile_plugins.py` |
| 147.1 | CAP-183 and CAP-185 read shipped | none observed |
| 148.1 | Python 3.14.10 is declared once, and every environment locks it | none observed |
| 148.2 | pixi 0.85.0 at every pin site | none observed |
| 148.3 | Every workflow sets Python up from the one declaration | `src/shared/packages/pyforge-steward/tests/unit/test_target_version_check_surfaces.py` |
| 149.1 | The station packages build on the declared Python, and the lock holds no other | `src/shared/packages/pyforge-steward/tests/unit/test_target_version_check_surfaces.py` |
| 149.2 | nodejs is declared once, and every environment that carries it locks that ver... | `src/shared/packages/pyforge-steward/tests/unit/test_target_version_check_surfaces.py` |
| 149.3 | Every environment that carries pixi locks the requires-pixi version | `src/shared/packages/pyforge-steward/tests/unit/test_target_version_check_surfaces.py` |
| 150.1 | Steward's skill test checks each citation's line, and its description welcome... | none observed |
| 151.1 | nic comes from conda-forge | none observed |
| 152.1 | The deck-drift duty retires with the Design bridge | `src/shared/packages/pyforge-steward/tests/meta/test_cap_citations.py`, `src/shared/packages/pyforge-steward/tests/unit/test_cli.py`, `src/shared/packages/pyforge-steward/tests/unit/test_restore_duty.py` |
| 152.2 | The herald portal's home stops asking for a deck status | none observed |
| 152.3 | The Guild environment carries the pinned Playwright headless shell herald's r... | none observed |
| 153.1 | lint-types runs ruff and ruff format over src/platform | none observed |
| 153.2 | pr-preflight runs a CI job's registered local twin as a lane | none observed |
| 153.3 | The platform's JWKS loader reads a file URL's decoded path | none observed |
| 154.1 | the ledger closes the rows the burn-down found done | none observed |
| 154.2 | the burn-down's quick fixes | none observed |
| 155.1 | the detectors workflow blocks on the citation and hunk-survival verdicts | none observed |
| 155.2 | the preflight scratch lands on disk and the session hook fails closed on a ba... | `src/shared/packages/pyforge-steward/tests/meta/test_machine_readiness_data.py`, `src/shared/packages/pyforge-steward/tests/unit/test_machine.py` |
| 155.3 | cloud sessions install the git hooks and session check reports a missing one | `src/shared/packages/pyforge-steward/tests/unit/test_session.py` |
| 155.4 | a durable how-to says how a deferral burn-down runs | none observed |
| 155.5 | a required-check ruleset and an admin-merge denial make the blocking steps bind | none observed |
| 156.1 | steward preflight prove-row proves a fixed row's test fails without its fix | none observed |
| 156.2 | a full green preflight posts its receipt and CI requires it | none observed |
| 156.3 | a pin test keeps the mcp_client fixture module-scoped | none observed |
| 156.4 | platform-ci-local reclaims a Postgres left by an older preflight scratch | `src/shared/packages/pyforge-steward/tests/unit/test_platform_ci_local_killed_holder.py` |
| 156.5 | the session hook covers Cursor's before-tool events and fails closed on a pay... | none observed |
| 156.6 | a tracked Cursor MCP config lists no submission tool | none observed |
| 157.1 | prove-row judges a new test in an existing test file and proves each hunk of ... | none observed |
| 157.2 | a full preflight proves every fixed row the branch resolves and its receipt s... | none observed |
| 157.3 | the receipt names its preflight run and a session can neither hand-post it no... | none observed |
| 157.4 | the session hook denies an API merge and a direct push to main | none observed |
| 158.1 | the session hook knows a submission tool under any server-name prefix, and on... | `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`, `src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py` |
| 158.2 | the session hook covers Antigravity, live-verified with agy, and Antigravity ... | `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`, `src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py` |
| 158.3 | the session hook covers Codex, and Codex gets a tracked MCP config | `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`, `src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py` |
| 158.4 | the session hook covers the Copilot cloud agent | `src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py` |
| 158.5 | the session hook covers Devin, and Devin gets a tracked MCP config | `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`, `src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py` |
| 158.6 | steward init says whether this machine has the instruction mode, MCP, CFE dat... | `src/shared/packages/pyforge-steward/tests/meta/test_machine_readiness_data.py`, `src/shared/packages/pyforge-steward/tests/unit/test_machine.py` |
| 158.7 | Cursor's hook record is re-verified under the argv marshal dispatches with | `src/shared/packages/pyforge-steward/tests/meta/test_no_station_assumes_local_recipes.py` |
| 159.1 | a guard names every active reference to the factory environment, and the hook... | `src/shared/packages/pyforge-steward/tests/meta/test_machine_readiness_data.py`, `src/shared/packages/pyforge-steward/tests/meta/test_no_station_assumes_local_recipes.py`, `src/shared/packages/pyforge-steward/tests/unit/test_machine.py` |
| 159.2 | the recipe factory gets its own slim environment, cfe, and the pinning is rea... | `src/shared/packages/pyforge-steward/tests/meta/test_pixi_task_names_one_per_environment.py` |
| 159.3 | lint reaches conda-smithy through pixi exec at one pin, and its stub follows ... | none observed |
| 159.4 | every caller of the factory environment moves to cfe or the Guild, and the de... | none observed |
| 159.5 | the environments that can share a solve do, with pyarrow 25, and a parity che... | none observed |
| 159.6 | the rollback window closes and the factory environment composes no task feature | none observed |
| 160.1 | the station suites, the scripts suite and the CFE meta lane run four workers ... | none observed |
| 161.1 | the estate verify runs its children with TMPDIR on disk, one run at a time, a... | `src/shared/packages/pyforge-steward/tests/unit/test_estate_verify.py` |
| 162.1 | marshal asks tomlkit below 1.0, and the estate resolves tomlkit 0.15.2 | none observed |
| 163.1 | estate verify holds the Guild to 3 GiB | `src/shared/packages/pyforge-steward/tests/unit/test_estate_verify.py` |
| 164.1 | the installed BMAD skills come from one module set, and a committed lock reco... | none observed |
| 164.2 | v7 setup runs from tracked answers, the v6 leftovers go, and every override r... | `src/shared/packages/pyforge-steward/tests/meta/test_lint_types_bmad_scripts.py`, `src/shared/packages/pyforge-steward/tests/unit/test_estate.py`, `src/shared/packages/pyforge-steward/tests/unit/test_suite_wired_class_predicates.py` |
| 164.3 | the eight projects become one program tree, by a tracked script and a verifie... | none observed |
| 164.4 | 164.4: Each station's Specs fold into its initiative, the citations are repai... | `src/shared/packages/pyforge-steward/tests/unit/test_bmad_v7_fold.py`, `src/shared/packages/pyforge-steward/tests/unit/test_cutover_ledger.py`, `src/shared/packages/pyforge-steward/tests/unit/test_cutover_ledger_check.py` |
| 164.5 | the bmad-method pin lifts to 7.2.0 with its policy row, the lock and environm... | `src/shared/packages/pyforge-steward/tests/meta/test_bmad_method_pin.py`, `src/shared/packages/pyforge-steward/tests/unit/test_suite_pipeline_truth.py` |
| 164.6 | the suite's members follow the v7 set, and its metapackage builds on v7 | `src/shared/packages/pyforge-steward/tests/meta/test_adoption_register.py`, `src/shared/packages/pyforge-steward/tests/unit/test_suite_pipeline_truth.py`, `src/shared/packages/pyforge-steward/tests/unit/test_suite_wired_class_predicates.py` |
| 164.7 | Skill Forge 12 runs beside v7, and the station briefs still validate | `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`, `src/shared/packages/pyforge-steward/tests/unit/test_skill_forge_beside_v7.py` |
| 164.8 | the execution branch's procedure is one how-to page, and a check holds planni... | none observed |
| 164.9 | every skill is a real folder under `.agents/skills/`, and each harness folder... | `src/shared/packages/pyforge-steward/tests/meta/test_no_station_assumes_local_recipes.py`, `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py` |
| 164.10 | 164.10: The four governance Specs become the ninth initiative | `src/shared/packages/pyforge-steward/tests/unit/test_bmad_v7_fold.py` |
| 164.11 | every filter and surface that named a skill path names the real tree | `src/shared/packages/pyforge-steward/tests/meta/test_cfe_regression_net_paths.py`, `src/shared/packages/pyforge-steward/tests/meta/test_skill_path_filters.py`, `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`, `src/shared/packages/pyforge-steward/tests/unit/test_preflight_selection.py` |
| 164.12 | the conda-forge-expert skill works from the real tree, with one data directory | none observed |
| 164.13 | nothing writes a real folder into a harness folder | `src/shared/packages/pyforge-steward/tests/unit/test_provision_module.py`, `src/shared/packages/pyforge-steward/tests/unit/test_skill_forge_writes_the_one_tree.py`, `src/shared/packages/pyforge-steward/tests/unit/test_skill_writers_keep_one_tree.py`, `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_apply.py` |
| 164.14 | a wave of Stories lands as one pull request, and the page says who merges it | none observed |
| 164.15 | related Stories of one station share a build session and a review, and the pa... | none observed |
| 164.16 | `uv` is in each environment that runs a ticket script | `src/shared/packages/pyforge-steward/tests/meta/test_ticket_script_environments_carry_uv.py` |
| 164.17 | the ticket script runs on pixi's Python by default, and `uv` on request | `src/shared/packages/pyforge-steward/tests/meta/test_ticket_script_environments_carry_uv.py`, `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_prove_landed_v7_tree.py` |
| 164.18 | Each upstream to-do says who has to fix it | none observed |
| 164.19 | the upstream to-do check reports a malformed field as a finding, and its rule... | none observed |
| 164.20 | a guild cover may rest on a Story's result file | none observed |
| 164.21 | a capability cited by a station's bare name takes its prefixed id | none observed |
| 165.1 | the upgrade duty moves BMAD by pinned refs: its pre-flight and its apply read v7 | `src/shared/packages/pyforge-steward/tests/meta/test_release_cadence_runbook.py`, `src/shared/packages/pyforge-steward/tests/unit/test_skill_writers_keep_one_tree.py`, `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_apply.py`, `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_next_rehearsal.py`, `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_pin_fan_out.py`, `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_preflight.py`, `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_reconcile.py` |
| 165.2 | prove-landed and estate realize judge a v7 tree, and a parked loop home is ne... | `src/shared/packages/pyforge-steward/tests/unit/test_estate_realize.py`, `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_prove_landed.py` |
| 165.3 | module provisioning, the suite's pipeline-truth and the session check read th... | `src/shared/packages/pyforge-steward/tests/unit/test_catalog.py`, `src/shared/packages/pyforge-steward/tests/unit/test_provision_list_modules.py`, `src/shared/packages/pyforge-steward/tests/unit/test_provision_module.py`, `src/shared/packages/pyforge-steward/tests/unit/test_session.py`, `src/shared/packages/pyforge-steward/tests/unit/test_skill_writers_keep_one_tree.py`, `src/shared/packages/pyforge-steward/tests/unit/test_suite_pipeline_truth.py`, `src/shared/packages/pyforge-steward/tests/unit/test_suite_wired_class_predicates.py` |
| 165.4 | a guard names every reference to a v6 planning path | none observed |
| 165.5 | steward's own duties read the ticket tree | `src/shared/packages/pyforge-steward/tests/meta/test_adoption_register.py`, `src/shared/packages/pyforge-steward/tests/meta/test_cap_citations.py`, `src/shared/packages/pyforge-steward/tests/meta/test_oracle_map.py`, `src/shared/packages/pyforge-steward/tests/meta/test_public_contract.py`, `src/shared/packages/pyforge-steward/tests/meta/test_release_cadence_runbook.py`, `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`, `src/shared/packages/pyforge-steward/tests/unit/test_cutover_ledger.py`, `src/shared/packages/pyforge-steward/tests/unit/test_cutover_ledger_check.py`, `src/shared/packages/pyforge-steward/tests/unit/test_dashboard_admin_and_htmx.py`, `src/shared/packages/pyforge-steward/tests/unit/test_estate_reconcile.py`, `src/shared/packages/pyforge-steward/tests/unit/test_fresh_clone_class_path.py`, `src/shared/packages/pyforge-steward/tests/unit/test_keys_http_bridge.py`, `src/shared/packages/pyforge-steward/tests/unit/test_marketplace_pages.py`, `src/shared/packages/pyforge-steward/tests/unit/test_pages_duty.py`, `src/shared/packages/pyforge-steward/tests/unit/test_preflight.py`, `src/shared/packages/pyforge-steward/tests/unit/test_preflight_prove_row.py`, `src/shared/packages/pyforge-steward/tests/unit/test_provision_install_class_playbook.py`, `src/shared/packages/pyforge-steward/tests/unit/test_sprint_ledger_query.py`, `src/shared/packages/pyforge-steward/tests/unit/test_steward_names_one_skill_root.py`, `src/shared/packages/pyforge-steward/tests/unit/test_story_52_1_consume_sidecar.py`, `src/shared/packages/pyforge-steward/tests/unit/test_suite_advance.py`, `src/shared/packages/pyforge-steward/tests/unit/test_suite_fetchers_fail_open.py`, `src/shared/packages/pyforge-steward/tests/unit/test_suite_pipeline_truth.py`, `src/shared/packages/pyforge-steward/tests/unit/test_suite_wired_class_predicates.py` |
| 165.6 | atlas, mason and warden read the ticket tree: tests, skills and personas | none observed |
| 165.7 | the Frames, the foundry seed and the capability ledger name the v7 store | `src/shared/packages/pyforge-steward/tests/meta/test_capability_ledger_live.py`, `src/shared/packages/pyforge-steward/tests/meta/test_cutover_case_list.py`, `src/shared/packages/pyforge-steward/tests/unit/test_cutover.py`, `src/shared/packages/pyforge-steward/tests/unit/test_cutover_ledger.py`, `src/shared/packages/pyforge-steward/tests/unit/test_cutover_ledger_check.py`, `src/shared/packages/pyforge-steward/tests/unit/test_frame_preflight.py` |
| 165.8 | the tiers and the session hook name the v7 store | `src/shared/packages/pyforge-steward/tests/unit/test_session.py`, `src/shared/packages/pyforge-steward/tests/unit/test_workspace_delete_tier3.py` |
| 165.9 | the cutover has an order, and the way back is run before the merge | none observed |
| 165.10 | steward's own skill and persona read v7 | `src/shared/packages/pyforge-steward/tests/meta/test_skf_domain_skills.py`, `src/shared/packages/pyforge-steward/tests/meta/test_skf_steward_skill.py`, `src/shared/packages/pyforge-steward/tests/meta/test_station_persona.py`, `src/shared/packages/pyforge-steward/tests/meta/test_steward_persona.py` |
| 165.11 | the readers no other Story owned read the v7 store | `src/shared/packages/pyforge-steward/tests/meta/test_lint_types_bmad_scripts.py`, `src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py`, `src/shared/packages/pyforge-steward/tests/unit/test_pages.py`, `src/shared/packages/pyforge-steward/tests/unit/test_pages_duty.py` |
| 165.12 | a fresh clone with an empty Tier 3 passes the gates and can dispatch, land an... | none observed |
| 165.13 | every live citation of a capability takes its prefixed id | `src/shared/packages/pyforge-steward/tests/meta/test_cap_citations.py` |
| 166.1 | steward's requirement lines pass v7's spec lint | `src/shared/packages/pyforge-steward/tests/meta/test_public_contract.py` |
| 166.2 | steward's plans and entries pass v7's ticket trace | none observed |
| 166.3 | the guild initiative's requirement lines pass v7's spec lint | none observed |
| 166.4 | the guild initiative passes v7's ticket trace | `src/shared/packages/pyforge-steward/tests/meta/test_guild_covers_name_enforcing_work.py` |
| 166.5 | steward's open deferral rows from the move's Epics are triaged | `src/shared/packages/pyforge-steward/tests/meta/test_lint_types_bmad_scripts.py`, `src/shared/packages/pyforge-steward/tests/meta/test_skill_path_filters.py`, `src/shared/packages/pyforge-steward/tests/unit/test_catalog.py`, `src/shared/packages/pyforge-steward/tests/unit/test_cutover.py`, `src/shared/packages/pyforge-steward/tests/unit/test_cutover_ledger_check.py`, `src/shared/packages/pyforge-steward/tests/unit/test_estate.py`, `src/shared/packages/pyforge-steward/tests/unit/test_estate_realize.py`, `src/shared/packages/pyforge-steward/tests/unit/test_provision_module.py`, `src/shared/packages/pyforge-steward/tests/unit/test_session.py`, `src/shared/packages/pyforge-steward/tests/unit/test_skill_forge_beside_v7.py`, `src/shared/packages/pyforge-steward/tests/unit/test_skill_writers_keep_one_tree.py`, `src/shared/packages/pyforge-steward/tests/unit/test_sprint_ledger_query.py`, `src/shared/packages/pyforge-steward/tests/unit/test_suite_pipeline_truth.py`, `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_apply.py`, `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_preflight.py`, `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_prove_landed.py`, `src/shared/packages/pyforge-steward/tests/unit/test_workspace_delete_tier3.py` |
| 167.1 | a capability minted after the fold gets its id-map row | `src/shared/packages/pyforge-steward/tests/unit/test_bmad_v7_fold.py` |
| 168.1 | one MCP manifest renders every harness's configuration | `src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py` |
| 168.2 | a machine's harness settings are checked against the repo's policy, and setup... | `src/shared/packages/pyforge-steward/tests/unit/test_bootstrap_setup.py`, `src/shared/packages/pyforge-steward/tests/unit/test_machine_baseline.py`, `src/shared/packages/pyforge-steward/tests/unit/test_session.py` |
| 168.3 | every session and subagent brief follows one checked-in template | `src/shared/packages/pyforge-steward/tests/meta/test_agent_brief_template.py` |
| 168.4 | the session hook reads every MCP call and denies what binds at that moment, a... | none observed |
| 168.5 | the session guard and the cross-tool scripts leave the Claude folder for neut... | none observed |
| 168.6 | a live run per installed harness proves what it loads | none observed |
| 169.1 | lint is fixed at commit time and the preflight tests what CI tests | `src/shared/packages/pyforge-steward/tests/meta/test_preflight_ci_job_setup.py`, `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`, `src/shared/packages/pyforge-steward/tests/unit/test_precommit_ruff_fix.py`, `src/shared/packages/pyforge-steward/tests/unit/test_preflight_ci_parity.py`, `src/shared/packages/pyforge-steward/tests/unit/test_preflight_receipt.py`, `src/shared/packages/pyforge-steward/tests/unit/test_preflight_scope.py`, `src/shared/packages/pyforge-steward/tests/unit/test_preflight_selection.py` |
| 170.1 | the BMAD upgrade removes a skill its target retires | none observed |
| 170.2 | the five BMAD-METHOD modules are installed at v7.3.0 | none observed |
| 170.3 | the team's build settings reach bmad-agent-dev | none observed |
| 170.4 | the estate installs conda-forge bmad-method 7.3.0 | none observed |
| 170.5 | the deprecated build skills leave the estate | none observed |
| 171.1 | the commit-msg hook refuses a commit under a fixture identity | none observed |
| 172.1 | the lock holds bmad-method 7.3.0 build 1, and the module set names the locked... | none observed |
| 172.2 | the Skills CLI is given the module set's install ids | none observed |
| 172.3 | the upstream to-do list names what bmad-loop must release | none observed |
| 173.1 | Skill Forge 14 is a row of the module set, and its skills are laid from it | none observed |
| 173.2 | the bmad packages only SelfExplainML holds leave the lock | none observed |
| 173.3 | the adoption register and the install texts say what the tree does | none observed |
| 173.4 | a `.devin/skills` link starts the lanes its `.claude/skills` twin starts | none observed |
| 174.1 | The product's folder builds, installs and tests its own packages | none observed |
| 174.2 | The root step makes six accounts, and each opens only what its row allows | none observed |
| 174.3 | Each job's disk quota is held by the kernel, with the supervisor down too | none observed |
| 174.4 | Every act is a registered operation that leaves an audit event | none observed |
| 174.5 | The first administrator signs in from a command with a second factor | none observed |
| 174.6 | An administrator registers a project and its marks by command | none observed |
| 174.7 | A run moves from state to state through one function of the database | none observed |
| 174.8 | A job runs in a sealed container and is stopped at its limits | none observed |
| 174.9 | What a container prints is stored as numbered lines, with each cut marked | none observed |
| 174.10 | A helper tells the supervisor how much disk a job uses, for the trial to judge | none observed |
| 174.11 | A job speaks to the service through one door, under checked names | none observed |
| 174.12 | A job reaches a listed host through its door, and no other | none observed |
| 174.13 | A commit of a listed branch is fetched in a job and kept for one project | none observed |
| 174.14 | A package lock becomes an environment that belongs to one project | none observed |
| 174.15 | A check job says what a project holds, and the service loads none of it | none observed |
| 174.16 | An owner imports a file by command, and it becomes a version | none observed |
| 174.17 | A requested run is fixed first, and then claimed by memory | none observed |
| 174.18 | An unchanged Kedro pipeline runs in its container and says when it has ended | none observed |
| 174.19 | A run finds each input where its class puts it | none observed |
| 174.20 | A run's end comes from its container, and a killed run gets an end state | none observed |
| 174.21 | What a run writes is sent, and kept or dropped by its class | none observed |
| 174.22 | A door and a log hold a run to its quotas and name the one it met | none observed |
| 174.23 | The root step starts each part of the service under an account of its own | none observed |
| 174.24 | A hostile project tries to read the host and its neighbour, beside a control run | none observed |
| 174.25 | A hostile project tries to reach other hosts and to forge what it sends | none observed |
| 174.26 | Hostile projects fill, flood and outlive on a machine marked disposable | none observed |
| 174.27 | The reference project answers from a recording, on the host and here | none observed |
| 174.28 | What holds when a hostile project runs beside an honest one? | none observed |
| 174.29 | What does a run of the reference pipeline cost, and are its outputs equal? | none observed |
| 174.30 | Both trials are read, and each failed row has its replacement | none observed |
| 174.31 | The test lane scans the code, the lock and the files, and a planted finding f... | none observed |
| 174.32 | The disposable virtual machine stands, and a session can start its tests there | none observed |
| 174.33 | A command checks a signed record, and says what the record lacks | none observed |
| 175.1 | A capability is switched by its flag, and off removes no check | none observed |
| 175.2 | An install makes its own secrets and answers on its own machine only | none observed |
| 175.3 | The console opens on a sign-in page in one look, for keyboard and screen reader | none observed |
| 175.4 | The set-up link makes the one account, and nobody can sign up | none observed |
| 175.5 | Each sign-in is on record, and an address that keeps failing is refused | none observed |
| 175.6 | Each person reads times in their own time zone | none observed |
| 175.7 | An administrator registers a project on a page, and nobody else can | none observed |
| 175.8 | Every operation refuses a caller without a grant, by every way in | none observed |
| 175.9 | One command installs the service, or names what the machine lacks | none observed |
| 175.10 | An install without root says on every page that it is a trial | none observed |
| 175.11 | An administrator cannot open a project that somebody else registered | none observed |
| 175.12 | An administrator who lost the second factor gets back in from the machine | none observed |
| 175.13 | A person makes, lists and ends API tokens that reach no further than their ow... | none observed |
| 175.14 | A build fails on a licence key, a paid tier or another party's mark | none observed |
| 175.15 | People finish the pages of the install by keyboard | none observed |
| 176.1 | A registration counts only when the service has fetched the project | none observed |
| 176.2 | An owner says on which branches a commit may run | none observed |
| 176.3 | A person starts a pipeline at a commit from its page | none observed |
| 176.4 | A run's page gives its state, the step that goes on and its stored log | none observed |
| 176.5 | A finished run reads as a receipt of all that it was given | none observed |
| 176.6 | A run that lacks something fixed is refused, with the way to fix it | none observed |
| 176.7 | The same acts work through the API, and every change of it shows | none observed |
| 176.8 | An administrator sets a project's limits, and a run past one is stopped by it... | none observed |
| 176.9 | A cancelled run is gone within 30 seconds | none observed |
| 176.10 | A run whose process is gone reaches its true end, whatever was killed | none observed |
| 176.11 | A run that floods the service is stopped, and the others go on | none observed |
| 176.12 | No run starts when a disk has no room for it | none observed |
| 176.13 | A waiting run says what it waits for | none observed |
| 176.14 | A run names each host that it could not reach, and Kedro reports nothing | none observed |
| 176.15 | A project gets a folder of the host that its runs can only read | none observed |
| 176.16 | A run's code and environment stay until an administrator removes the environment | none observed |
| 176.17 | An owner moves a project to a new repository address, and nobody else can | none observed |
| 176.18 | A reported commit that the repository holds is marked as observed | none observed |
| 176.19 | A hostile project is contained while the service goes on answering | none observed |
| 176.20 | The sample project finishes on a clean machine, and the minutes are on record | none observed |
| 176.21 | The reference project's pipelines run here, and the equal ones are counted | none observed |
| 176.22 | People finish the pages of a run by keyboard | none observed |
| 176.23 | People say what the service did not check of a reported run | none observed |
| 177.1 | A project's reporting token can report on that project and do nothing else | none observed |
| 177.2 | The service takes a run's reports and marks each fact as reported | none observed |
| 177.3 | A run in a terminal reports itself once its project has set an address and a ... | none observed |
| 177.4 | A pipeline goes on when the service is silent, and its hook keeps reporting | none observed |
| 177.5 | The console lists reported runs and shows what each one reported | none observed |
| 177.6 | A silent run reads lost, and what it reports later stands beside that | none observed |
| 177.7 | Several processes under one key show as one run | none observed |
| 177.8 | Reports from the release before are accepted | none observed |
| 177.9 | An owner handles a project's reporting tokens on its access page | none observed |
| 177.10 | A week of the reference project's runs stands beside the project's own count | none observed |
| 177.11 | People read the pages of reported runs by keyboard | none observed |
| 178.1 | A run leaves one version of each dataset it finished, and none of the rest | none observed |
| 178.2 | A run finds the fixed version of each input at its usual path | none observed |
| 178.3 | A dataset's page lists its versions and the run that made each | none observed |
| 178.4 | A person asks which version was the latest on a day | none observed |
| 178.5 | An owner uploads a file on the dataset's page | none observed |
| 178.6 | Two runs that add to one dataset keep both additions | none observed |
| 178.7 | A dataset outside the store is recorded by its place, without a secret | none observed |
| 178.8 | An owner prunes versions after seeing what will go | none observed |
| 178.9 | A project cannot read, overwrite or prune what belongs to another | none observed |
| 178.10 | The estate's pipeline keeps its four reports, and people get from a figure to... | none observed |
| 178.11 | Every numbered line of the release has a test or a signed review | none observed |
| 178.12 | At the estate's own load the pages of release Run open within their band | none observed |
| 178.13 | The guide of release Run says how to install it, use it and what it does not do | none observed |
| 178.14 | The gates of release Run pass at one commit | none observed |
| 178.15 | A person installs release Run by hand from its files and uses it | none observed |
| 178.16 | Release Run is published on GitHub, and the estate installs it | none observed |
| 179.1 | a capability's marker moves to `shipped` through the fold tool, and the cutov... | none observed |
| 180.1 | the atlas member's floors and the lock hold the newest Kedro and Vizro | none observed |
| 180.2 | the upstream to-do list and the library catalog say what would not move | none observed |
| 181.1 | the estate's list names the knowledge packs | none observed |
| 181.2 | the estate refresh names the check, and the live probe asks for the packs | none observed |
| 182.1 | Revisit release Watch before any of it is built | none observed |
| 182.2 | Which of Kedro's runners report their nodes? | none observed |
| 182.3 | Does Kedro-Viz draw under the viewer policy? | none observed |
| 182.4 | The run record keeps each node's state under every runner | none observed |
| 182.5 | A run's page draws the pipeline's graph beside a list of the same facts | none observed |
| 182.6 | A run's page follows the run live, and says what it last knew | none observed |
| 182.7 | A watcher who comes back gets every line after the last one received | none observed |
| 182.8 | A screen reader hears what changed in a run, and not too often | none observed |
| 182.9 | A person builds Kedro-Viz for a project in a container of its own | none observed |
| 182.10 | Kedro-Viz opens under a host name of its own, with no right of the console | none observed |
| 182.11 | No page of the console sends more than its share of compressed script | none observed |
| 182.12 | At the estate's own load the run page opens and a line arrives within their b... | none observed |
| 182.13 | People follow a run and say what it is doing, by eye, keyboard and screen reader | none observed |
| 183.1 | The list of projects shows every project a person may see | none observed |
| 183.2 | Past runs are found by project, pipeline, person and state | none observed |
| 183.3 | The form shows a field for each typed parameter of a pipeline | none observed |
| 183.4 | A request with values names the commit that the form shows | none observed |
| 183.5 | A value out of its limit makes no run | none observed |
| 183.6 | A value that would change what the catalog reads or writes is refused | none observed |
| 183.7 | A value for a sensitive parameter is refused and kept nowhere | none observed |
| 183.8 | A project with two Kedro configurations asks which one to use | none observed |
| 183.9 | A person starts again from a past run, with its values filled in | none observed |
| 183.10 | Tags on a request stand on every version that the run writes | none observed |
| 183.11 | At the estate's own load the project and form pages open within their band | none observed |
| 183.12 | People change a parameter, run and find the result without help | none observed |
| 184.1 | An owner saves a secret that nobody can read back | none observed |
| 184.2 | Each private repository is fetched with a credential made for it alone | none observed |
| 184.3 | A run gets its project's secrets under the names its catalog uses | none observed |
| 184.4 | A secret that a run prints is masked before anyone reads it | none observed |
| 184.5 | A run names each credential that nobody has set | none observed |
| 184.6 | A new repository address unsets every secret entered for the old one | none observed |
| 184.7 | A private repository's pipeline runs with its token, found in no image, log o... | none observed |
| 184.8 | People save a secret and mend what a refusal names, by keyboard and screen re... | none observed |
| 185.1 | An owner gives a pipeline one timer in words and sees its next starts | none observed |
| 185.2 | A due timer requests its run with the rights that its setter holds at that mo... | none observed |
| 185.3 | A start that cannot happen is skipped and listed with its reason | none observed |
| 185.4 | Three starts refused for a cause that only a person can remove pause the timer | none observed |
| 185.5 | After downtime a timer starts once at most, and lists every other missed time | none observed |
| 185.6 | A timer keeps its time of day when the clocks change | none observed |
| 185.7 | The share of the reference project's runs that started here is counted | none observed |
| 185.8 | One pipeline starts from its timer for four weeks, and each missed time is named | none observed |
| 185.9 | People set and read a timer by keyboard and by screen reader | none observed |
| 186.1 | A backup holds the database, the files and the keys, and opens with one key | none observed |
| 186.2 | A failed upgrade leaves the earlier release running with its data | none observed |
| 186.3 | A run that is going on during an upgrade ends with a complete log | none observed |
| 186.4 | A restore on a clean machine opens an old run and marks live runs as lost | none observed |
| 186.5 | A named place for backups gets one each day, and the console warns without one | none observed |
| 186.6 | The administration page says which part is down and what still works | none observed |
| 186.7 | The administration page shows the disk that is used and the day each disk fills | none observed |
| 186.8 | The administration page shows what the install measures about itself | none observed |
| 186.9 | The administration page gives the last backup and the last tested restore | none observed |
| 186.10 | A timed rehearsal restores a clean reference machine within its hours | none observed |
| 186.11 | People run the administration page by keyboard and by screen reader | none observed |
| 186.12 | Every numbered line of release Watch has a test or a signed review | none observed |
| 187.1 | Revisit release Repeat before any of it is built | none observed |
| 187.2 | A store dataset's rows reach PostgreSQL through the door, as the store trial ... | none observed |
| 187.3 | The store trial says what rows cost and which values come back changed | none observed |
| 187.4 | The store trial is read, and each failed row has its replacement | none observed |
| 187.5 | A dataset takes a new shape with no change to the database, and a broken save... | none observed |
| 187.6 | A dataset saved in several parts is one version, and a failed node leaves non... | none observed |
| 187.7 | A loaded version has what was saved, or the save is refused by column | none observed |
| 187.8 | A version's ledger row says what made it and what it holds, an empty one too | none observed |
| 187.9 | One table has one digest, however it was saved | none observed |
| 187.10 | A load gets the run's own write or its pinned version, and a pinned input is ... | none observed |
| 187.11 | A project loads the latest, every, a tagged or one named version | none observed |
| 187.12 | Latest is never a failed run or a replay | none observed |
| 187.13 | Every process of a run reaches the store, and the run holds no database login | none observed |
| 187.14 | Keeping the last N counts versions of the same tags and leaves replays out | none observed |
| 187.15 | The command line lists a dataset's versions and orders their prune | none observed |
| 187.16 | The store warns above one dataset size and refuses above another | none observed |
| 187.17 | A run that sends more rows than its limits allow is stopped | none observed |
| 187.18 | A run outside the product loads a store dataset and stops before it would save | none observed |
| 187.19 | A project cannot read, overwrite or prune the rows of another | none observed |
| 187.20 | People read a version kept as rows by keyboard and by screen reader | none observed |
| 188.1 | The estate's identity provider is proved to give offline access | none observed |
| 188.2 | A team connects its identity provider, and one recovery account stays | none observed |
| 188.3 | An owner gives a person or a group one of three roles, and each act asks for ... | none observed |
| 188.4 | Only a person or a group with the granted right registers a project | none observed |
| 188.5 | A thing that is not there and a thing a person may not see get one answer | none observed |
| 188.6 | A person moved out of a group loses the access within 5 minutes | none observed |
| 188.7 | A person whom the provider does not confirm is refused until it does | none observed |
| 188.8 | A person who loses a grant loses the open live pages within 60 seconds | none observed |
| 188.9 | A project's token reaches no further than its role and ends | none observed |
| 188.10 | An owner lets another project read a dataset, and nothing more | none observed |
| 188.11 | Each person and each token is held to 60 run requests an hour | none observed |
| 188.12 | An owner blocks a commit, and no new run of it starts | none observed |
| 188.13 | A commit once fetched from a listed branch runs while that branch is listed a... | none observed |
| 188.14 | People finish the pages of sign-in, access and blocks by keyboard and by scre... | none observed |
| 188.15 | A person connects the estate's own identity provider once, and the record say... | none observed |
| 189.1 | A run's record holds the fingerprint of each file it read outside the store | none observed |
| 189.2 | A person replays a finished run with the same ingredients | none observed |
| 189.3 | A replay is refused by its cause when an input, a branch, an address or a com... | none observed |
| 189.4 | Before a replay the page names each unpinned input and each target outside th... | none observed |
| 189.5 | A replay's versions never become latest, count for the last N or feed the nex... | none observed |
| 189.6 | Two runs stand side by side, and equal outputs are told by their digests | none observed |
| 189.7 | An output that differs shows the rows and columns that changed | none observed |
| 189.8 | The comparison says when an outside file or a rebuilt environment may explain... | none observed |
| 189.9 | A nightly reference set counts the replays whose digests match | none observed |
| 189.10 | People finish the replay and comparison pages by keyboard and by screen reader | none observed |
| 189.11 | People explain a replay that differs and say what changed between two runs | none observed |
| 190.1 | Each of the six extension points is one seam, and a build refuses code that g... | none observed |
| 190.2 | One test suite for each point runs against every part behind it | none observed |
| 190.3 | An administrator lists the parts and turns one on or off by command | none observed |
| 190.4 | A part that is off shows no sign of itself to anyone but an administrator | none observed |
| 190.5 | A part that is off or does not answer stops the act, and what it weakens is n... | none observed |
| 190.6 | The pages of release Repeat stay within their times at the estate's own load | none observed |
| 190.7 | Every numbered line of release Repeat has a test or a signed review | none observed |
| 191.1 | Revisit release Prove before any of it is built | none observed |
| 191.2 | A reviewer exports a run as one file of its record, events and package list | none observed |
| 191.3 | The bundle holds what changed since the original or the run before | none observed |
| 191.4 | Rows, files and the log go into a bundle only when a reader asks | none observed |
| 191.5 | The install signs each bundle, and another machine checks it | none observed |
| 191.6 | Every signed-in person can read the signing key's fingerprint | none observed |
| 191.7 | An administrator replaces the signing key, and older bundles still check | none observed |
| 191.8 | The bundle's first page says what it does not prove | none observed |
| 191.9 | Records and audit events stay until an administrator sets a period | none observed |
| 191.10 | A shorter period reaches only later events, and a short one warns | none observed |
| 191.11 | An administrator exports the audit events of a period | none observed |
| 191.12 | People finish the export and retention pages by keyboard and by screen reader | none observed |
| 191.13 | Three reviewers answer five questions from a bundle alone | none observed |
| 192.1 | A release is one signed archive with a list of all it holds | none observed |
| 192.2 | The installer stops when a release's signature does not match its files | none observed |
| 192.3 | The archive holds all that the service needs, and the whole suite passes with... | none observed |
| 192.4 | An administrator packs a project's environment into one file | none observed |
| 192.5 | A loaded environment serves every run that it matches, without the internet | none observed |
| 192.6 | A project with a uv.lock runs as one with a pixi.lock does | none observed |
| 192.7 | Each release is tested with the oldest and the newest Kedro, and says so | none observed |
| 192.8 | Each release carries the guides to install, run and use it | none observed |
| 192.9 | A person who did not build the product installs it from the guide, with the n... | none observed |
| 192.10 | At the reference load the pages and the log stay in their bands | none observed |
| 192.11 | Release Prove closes with every line checked and its gate passed | none observed |
| 193.1 | Revisit release Ask before any of it is built | none observed |
| 193.2 | A project owner says which runs wait for approval, and such a run waits | none observed |
| 193.3 | An approver sees what will run and says yes or no, after confirming who they are | none observed |
| 193.4 | A request that changed has no approval | none observed |
| 193.5 | A requester cannot approve their own run unless the owner allows it | none observed |
| 193.6 | A timer's run waits for approval too | none observed |
| 193.7 | An approver is told which versions the approval does not cover | none observed |
| 193.8 | The bundle of an approved run names the approver | none observed |
| 193.9 | People finish the pages of an approval by keyboard and by screen reader | none observed |
| 193.10 | A reviewer says who approved a run from its bundle alone | none observed |
| 194.1 | A person gives each agent a credential under its own name, and ends it | none observed |
| 194.2 | The agent door lists only what is open to agents | none observed |
| 194.3 | An agent reads what a parameter means, and project text comes back as data | none observed |
| 194.4 | An agent asks for a run, and the run waits for a person | none observed |
| 194.5 | An agent comes back to its run as a task and reads the run's state | none observed |
| 194.6 | An agent says why a run failed, compares two and finds the run behind a version | none observed |
| 194.7 | Each person's agents are held to a limit of requests a minute | none observed |
| 194.8 | An administrator sees the parts and turns one on or off on a page | none observed |
| 194.9 | Everyone can read which parts are on | none observed |
| 194.10 | Two agent clients finish the agent's journey, and their tasks are counted | none observed |
| 194.11 | People finish the pages for agents and parts by keyboard and by screen reader | none observed |
| 194.12 | People turn a part on and say what it changed | none observed |
| 195.1 | Revisit release Show before any of it is built | none observed |
| 195.2 | A run leaves as a workbook that names its source | none observed |
| 195.3 | Project text stays text in a workbook, and a long table says what was left out | none observed |
| 195.4 | An export holds only what the person who asked may read | none observed |
| 195.5 | Can a picture on a slide carry a text alternative? | none observed |
| 195.6 | A run, a comparison or a dataset leaves as a slide deck that can be read aloud | none observed |
| 195.7 | A run, a comparison or a dataset leaves as a Markdown deck | none observed |
| 195.8 | A person who holds an exported file opens it and reaches the run | none observed |
| 196.1 | A project's page lists its pipelines and parameters, each with its origin | none observed |
| 196.2 | A column that a run adds stands on the page with the run that added it | none observed |
| 196.3 | A person's own text stays beside the facts and survives the next run | none observed |
| 196.4 | The project page opens in time at the reference load | none observed |
| 196.5 | People finish the project page by keyboard and screen reader, and an agent sa... | none observed |
| 197.1 | From a dataset version a person walks back to the first inputs and forward to... | none observed |
| 197.2 | A path ends with a mark where the service cannot see further | none observed |
| 197.3 | A step in a project that the reader may not see shows only that it exists | none observed |
| 197.4 | A run's events name datasets and runs as OpenLineage asks | none observed |
| 197.5 | One named catalogue holds the run, beside the list of the fields it dropped | none observed |
| 197.6 | A person walks from a figure of the reference project to its source | none observed |
| 198.1 | The product passes its tests with Vizro absent, and a dashboard is a part beh... | none observed |
| 198.2 | What does the reference project's dashboard need to run behind one socket? | none observed |
| 198.3 | A dashboard runs in a container of its own, over the versions it shows | none observed |
| 198.4 | A dashboard opens for a signed-in person with a grant, at an address of its own | none observed |
| 198.5 | A dashboard closes when its person loses the grant | none observed |
| 198.6 | A dashboard that nobody uses ends | none observed |
| 198.7 | From a run or a version a person opens the dashboard, reads what it shows and... | none observed |
| 198.8 | The reference project's dashboard opens for a person with a grant and for nob... | none observed |
| 199.1 | Do Kedro's and Vizro's own agent tools start beside the agent door? | none observed |
| 199.2 | A project carries the agent settings, with no token and no person's address i... | none observed |
| 199.3 | A sample agent takes a new pipeline from its merge to a dashboard through the... | none observed |
| 199.4 | One agent writes, runs and shows on the reference project, with two agent cli... | none observed |
| 200.1 | The site is built from the product's folder as pages that load nothing from e... | none observed |
| 200.2 | The site has the pages that a newcomer needs, and a reference that leaves not... | none observed |
| 200.3 | The landing page promises no more than the product does, and every page says ... | none observed |
| 200.4 | An agent reads the whole site from its llms.txt index | none observed |
| 200.5 | A link that leads nowhere refuses the change | none observed |
| 200.6 | A release publishes its notes, and without them it stops | none observed |
| 200.7 | Every page of the site passes the scan in each build | none observed |
| 200.8 | A person who did not build the product finishes a sample run with the site alone | none observed |
| 200.9 | The site stands at one public address | none observed |
| 201.1 | Revisit release Leave nothing before any of it is built | none observed |
| 201.2 | Can DuckLake write, read and prune one dataset of the reference project? | none observed |
| 201.3 | An owner marks a pipeline that keeps no data, and a run that would write else... | none observed |
| 201.4 | The form of such a pipeline says what removed does not cover and asks what to... | none observed |
| 201.5 | A run that keeps no data works in a private lake behind its door | none observed |
| 201.6 | A session ends at the first of its ends, and the host holds nothing of it | none observed |
| 201.7 | The log of such a run goes with its session | none observed |
| 201.8 | The receipt of such a run says that no rows were kept and what it cannot do | none observed |
| 201.9 | Such a run offers run again and no replay, and none of its versions is latest | none observed |
| 201.10 | While a session is open a person looks at its dashboard and takes files from it | none observed |
| 201.11 | A timed run leaves its files in a tray, and the tray is emptied | none observed |
| 201.12 | People finish the pages of a run that keeps no data by keyboard and by screen... | none observed |
| 202.1 | Revisit release Hand over before any of it is built | none observed |
| 202.2 | An administrator turns Dagster on by its address and is told that it has no s... | none observed |
| 202.3 | The client's run command carries out a fixed request that another system hand... | none observed |
| 202.4 | A run asked for on a page executes in Dagster, and its record says what that ... | none observed |
| 202.5 | A person cancels a handed-over run, and a silent Dagster reads as of its last... | none observed |
| 202.6 | A replay of a handed-over run goes to the product's own container and says so | none observed |
| 202.7 | A handed-over timer fires here until Dagster confirms its own schedule | none observed |
| 202.8 | Turning Dagster off leaves its timers paused until a person turns each on | none observed |
| 202.9 | The estate's pipeline runs on its own Dagster, from a page and by its timer | none observed |
| 202.10 | People finish the pages of a handed-over run by keyboard and by screen reader | none observed |
| 203.1 | An Airflow 3 takes a whole run through the same calls as Dagster | none observed |
| 203.2 | A cancelled Airflow run reads as cancelled, and the page says that Airflow li... | none observed |
| 203.3 | A timer, a part turned off and a replay behave on Airflow as they do on Dagster | none observed |
| 203.4 | An outside team's own Airflow passes the checks of the hand-over | none observed |
| 204.1 | Revisit release Grow before any of it is built | none observed |
| 204.2 | A dataset kept in DuckLake saves and loads as versions of the same ledger | none observed |
| 204.3 | Only the store writes a lake, and only the ledger says which version a run used | none observed |
| 204.4 | Data whose ledger row never came is removed from the lake | none observed |
| 204.5 | A prune takes a version's Parquet files off the disk | none observed |
| 204.6 | An owner moves a dataset to DuckLake, and each version keeps its digest | none observed |
| 204.7 | The release carries DuckLake and its extensions, and fetches nothing while it... | none observed |
| 205.1 | An owner publishes a dataset as a typed view of its latest version | none observed |
| 205.2 | A refreshed view is swapped in whole, and a reader never waits or sees half | none observed |
| 205.3 | A view that cannot be built leaves the data and the old view, and the run pag... | none observed |
| 205.4 | A reader's database role sees the published views and nothing else | none observed |
| 205.5 | An ended grant stops the reader's next query | none observed |
| 205.6 | A team's dashboard keeps answering while its dataset is written, and its figu... | none observed |
| 206.1 | A person records who owns a dataset, what it and its columns mean, and how th... | none observed |
| 206.2 | A classification gives nobody more access, and a personal column stays out of... | none observed |
| 206.3 | An agent proposes a description or a term, and it is a proposal until a perso... | none observed |
| 206.4 | A team keeps a glossary of its terms and how they relate | none observed |
| 206.5 | A dataset's description leaves as a data contract file that other tools read | none observed |
| 206.6 | An agent proposes a description of every column of one reference dataset, and... | none observed |
| 207.1 | How does a job run on a cluster, and what does a cluster change in the guaran... | none observed |
| 207.2 | One chart installs the service on a cluster, with a database and a sign-in th... | none observed |
| 207.3 | A run goes to a machine of the cluster in a container of its own, and its rec... | none observed |
| 207.4 | A cluster with no internet installs from a registry inside its network | none observed |
| 207.5 | A machine taken away during a run leaves a true end state, and the other runs... | none observed |
| 207.6 | The minutes from the chart's install to a finished sample run are on record | none observed |
| 208.1 | A developer outside the product tests a part of their own with the suite that... | none observed |
| 208.2 | An administrator lists a package, is told that it runs as trusted code, and o... | none observed |
| 208.3 | A part written for another version of its extension point is refused | none observed |
| 208.4 | A storage part from outside stands on the parts page with what it weakens, an... | none observed |
| 209.1 | Revisit release Start before any of it is built | none observed |
| 209.2 | A person picks a template beside registering a project and answers its questions | none observed |
| 209.3 | A template is rendered in a sealed job, and each project records it | none observed |
| 209.4 | The new project arrives as a pull request opened with the person's own rights | none observed |
| 209.5 | A merged project from a template runs its first pipeline with no edit by hand | none observed |
| 209.6 | People start a project from a template by keyboard and by screen reader | none observed |
| 210.1 | The product knows which projects a template made and sees when the template c... | none observed |
| 210.2 | A template change reaches each project as a pull request that keeps its own e... | none observed |
| 210.3 | Where a template change meets a project's own edit, the pull request shows both | none observed |
| 210.4 | A template fix reaches ten projects as ten pull requests that keep their edits | none observed |
| 211.1 | a clean checkout is clean on Windows, macOS and Linux | none observed |
| 211.2 | a guard refuses what one of the three systems cannot hold | none observed |
| 211.3 | the pillow recipe holds every file it names | none observed |
| 211.4 | shell automation runs on one bash on each system | none observed |
| 211.5 | station code runs on Windows or says where it runs | none observed |
| 211.6 | scripts and live files assume no one machine | none observed |
| 211.7 | a push and a session from Windows say what ran | none observed |
| 211.8 | a new machine is ready from pixi alone | none observed |
| 211.9 | every shell finds the same tools on each system | none observed |
| 211.10 | Windows can check out every tracked name | none observed |
| 212.1 | The product's folder builds by itself and a job runs it on three systems | none observed |
| 212.2 | Trial Engine: mise writes settings and installs on macOS and Windows | none observed |
| 212.3 | Trial Shells: the guide's lines give each start the same programs | none observed |
| 212.4 | Trial Lock: the lock opens on three systems and typing stays hidden | none observed |
| 212.5 | Trial Start: a bare computer reaches the product from pixi alone | none observed |
| 213.1 | One model of a finding, one way to an exit value, in text and in JSON | none observed |
| 213.2 | The lists file is read, and a wrong row is refused by its line | none observed |
| 213.3 | One line starts the product, which finds its own programs | none observed |
| 213.4 | A command that writes needs a person at a terminal | none observed |
| 214.1 | Check names each program that is missing, older or found second | none observed |
| 214.2 | Check names each setting and private file that differs, and no value | none observed |
| 214.3 | Check names each sign-in and step that is left to a person | none observed |
| 215.1 | Setup shows every change and makes none | none observed |
| 215.2 | Setup installs each program from the source that its list names | none observed |
| 215.3 | Setup writes settings by line and key, with a copy of each file first | none observed |
| 216.1 | Setup writes the start-up lines on Ubuntu and keeps an active environment first | none observed |
| 216.2 | On macOS a terminal gets pixi's bash, and opens without it | none observed |
| 216.3 | On Windows the terminal opens pixi's bash, and opens without it | none observed |
| 216.4 | Check starts each shell, and the way back is walked | none observed |
| 217.1 | The lock makes, opens and closes an archive in one process | none observed |
| 217.2 | One module says what may travel, and trust never does | none observed |
| 217.3 | Save writes one new archive after both secrets are typed back | none observed |
| 217.4 | A save goes on only from the archive that this computer last used | none observed |
| 218.1 | Restore opens an archive and refuses a wrong one before it writes | none observed |
| 218.2 | Restore decides each file by one table and asks where both changed | none observed |
| 218.3 | Restore writes each private file closed to others, whole or not at all | none observed |
| 219.1 | The skill ships in the package and setup places it | none observed |
| 220.1 | Release Match's gates run on the folder | none observed |
| 220.2 | This repository's lists name what its computers need | none observed |
| 220.3 | A new person can start from the README | none observed |
| 220.4 | The operator sets up one computer of each system with it | none observed |
| 220.5 | Release Match is tagged and put on no channel | none observed |
| 221.1 | A command writes a first lists file for a repository that has none | none observed |
| 222.1 | The package stands on the channel that the operator names | none observed |
| 223.1 | A lost computer gives a list to replace and a new lock | none observed |
| 224.1 | A private page shows each computer's last save, restore and check | none observed |
| 225.1 | A save puts the locked archive in one store and a restore fetches the newest | none observed |
| 226.1 | Staged CEP-13 recipes for every package conda-forge lacks or lags | none observed |
| 226.2 | Builds resolve only through the estate's remotes and respect the floors | none observed |
| 226.3 | One Containerfile builds every image and writes its manifest | none observed |
| 226.4 | Upstreams are vendored at pinned commits and kept pristine | none observed |
| 226.5 | The Makefile builds each wave and verifies the tree | none observed |
| 226.6 | Licence, vulnerability and static scans run before the first image | none observed |
| 227.1 | The acceptance harness runs every feature against a target | none observed |
| 227.2 | Test identities and sign-in helpers stand in for the IdP | none observed |
| 227.3 | The admission tier proves every manifest under restricted-v2 | none observed |
| 227.4 | The overlay contract refuses a broken overlay | none observed |
| 227.5 | The base creates the isolation every workload needs | none observed |
| 227.6 | The operator rehearses the deployed estate by hand once | none observed |
| 228.1 | The local channel is published to S3 and solvable | none observed |
| 228.2 | zot stores environment bundles inside the namespace | none observed |
| 229.1 | The gateway admits browsers and API clients by group | none observed |
| 229.2 | nebi catalogues team environments behind the gateway | none observed |
| 230.1 | skillsctl signs CLIs in by device flow and serves skills | none observed |
| 231.1 | The portal signs users in through the corporate IdP behind a switch | none observed |
| 231.2 | The portal shows only the tiles a user's groups allow | none observed |
| 231.3 | The inventory shows the packages of every running pod | none observed |
| 232.1 | A git remote in plain PostgreSQL tables behind a switch | none observed |
| 233.1 | JupyterHub spawns isolated notebooks and survives its own restart | none observed |
| 233.2 | Data scientists publish apps to their group under the theme | none observed |
| 233.3 | Notebooks are committed without outputs | none observed |
| 233.4 | The spawner offers nebi environments behind a switch | none observed |
| 234.1 | Airflow 3 runs DAGs from an archive bundle with tasks in compute | none observed |
| 234.2 | Each task run leaves one lineage object in S3 | none observed |
| 234.3 | A bounded lineage table behind a switch | none observed |
| 234.4 | AutoSys starts DAG runs with a client-credentials token | none observed |
| 235.1 | The AutoSys proxy starts one run per idempotency key | none observed |
| 236.1 | Superset 6.1 serves dashboards with roles from groups | none observed |
| 236.2 | Publication prepares the tag, image promotion and the apply runbook | none observed |
| 237.1 | nebari-frames serves skills over read-only MCP | none observed |
| 238.1 | The provenance collector reports from the namespace alone | none observed |
| 239.1 | Every service reads its backing services from settings | none observed |
| 239.2 | The desktop pixi environments and process-compose start every service | none observed |
| 239.3 | A local channel and local stores stand in for S3 and zot | none observed |
| 239.4 | Each service migrates and runs on SQLite | none observed |
| 239.5 | A developer signs in locally, alone or through the portal | none observed |
| 239.6 | Pipelines and lineage run on the desktop | none observed |
| 239.7 | The acceptance suites run against a local target | none observed |
| 239.8 | A developer guide takes a new developer from clone to green | none observed |
| 240.1 | Every station help imports no heavy library | none observed |
| 240.2 | Herald installs as its front alone | none observed |
| 240.3 | Each pip-only extra gains a conda twin | none observed |
| 240.4 | Measure whether mcp should be an extra of doctor and marshal | none observed |
| 241.1 | each path-filtered workflow reports one summary check | none observed |
| 241.2 | prove-rows runs in CI behind its flag | none observed |
| 241.3 | CI enforcement replaces the preflight receipt step | none observed |
| 241.4 | the pre-push hook honors the local preflight switch | none observed |
| 243.1 | the capability id map and ledger stop being one shared rewrite | none observed |
| 243.2 | oracle, pixi pages and CI config stop being one shared rewrite | none observed |
| 245.1 | every remaining gate reads its switch from main | none observed |
| 245.2 | an agent cannot change a protected gate switch | none observed |
| 246.1 | duplicate and finished gates go | none observed |
| 246.2 | remaining checks judge only what they need | `src/shared/packages/pyforge-steward/tests/meta/test_story_246_2_narrowed_checks_meta.py`, `src/shared/packages/pyforge-steward/tests/unit/test_story_246_2_remaining_checks.py` |
| 246.4 | the cross-station fixture spells the conda-smithy pin once | none observed |
| 248.1 | preflight reruns only the lanes that were not green, with optional producer r... | none observed |
| 249.1 | the estate installs skills from a repository that is gone | none observed |

## Quality Gates

| Gate | Target | Enforcement |
|------|--------|-------------|
| Unit coverage | ≥80% | Story 19.3 CI gate |
| Integration coverage | ≥70% | Story 19.3 CI gate |
| Forbidden placeholder token | zero occurrences | this generator (hard fail) |
| Idempotent regen | byte-identical on unchanged tree | FR-132 |
| Story-id coverage drift | every ticket of the initiative in matrix | `--check` (CAP-5 / Story 19.4) |

## Regeneration

```bash
python scripts/bmad_tea_playwright.py --project pyforge-steward
python scripts/bmad_tea_playwright.py --all
python scripts/bmad_tea_playwright.py --project pyforge-steward --check
python scripts/bmad_tea_playwright.py --all --check
```
