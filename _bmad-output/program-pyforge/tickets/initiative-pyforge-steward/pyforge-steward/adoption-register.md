# Adoption register — every bmad-suite member has a verdict and a wielder

Companion of `spec-bmad-suite-lifecycle` (CAP-1, CAP-3). Baseline 2026-09-06; a row's own date governs.
Since the move to BMAD v7 (steward Story 164.6, 2026-12-11) § 1 holds the six active members and § 4 the seven
that left the suite's active set, each keeping its row number.
Taken then against `steward suite pipeline-truth` (13/13 recipe = channel = installed), `provision.py`
`_SUPPORTED_MODULES`, and the installed `.claude/skills/` tree. A member's wiring changes only by
changing its row; this table supersedes `spec-bmad-suite-channel-product`'s "never wire-everything"
constraint and closes `one-front-door` row 6.

## 1. Members

| # | Member (version) | Install class | Wired (row date) | Verdict | Wielder | Provisioning path | Hazards | Status / story |
|---|---|---|---|---|---|---|---|---|
| 1 | `bmad-method` 6.12.0 | installer-tree | present | wield (substrate) | all stations | steward Epic 14 (`upgrade bmad-core`) | installed-stage caveat: pipeline-truth reads conda-meta, not `_bmad/_config/manifest.yaml` | era tail: 30.1–30.5, 14.9 |
| 2 | `bmad-loop` 0.11.1 | runner-home | provisionable | wield | marshal (wrap, never absorb) | `steward provision --runner bmad-loop --env …` | npm-invisible; uv-from-git native path | meta-test 30.4 |
| 3 | `bmad-module-skill-forge` 2.1.0 | own-installer (custom-module registration kept) | present, 16 skills | wield | all stations (domain skills) | `bmad-module-skill-forge install/update`; `--module skf` refused | never `uninstall` (deletes 121 skill dirs); marketplace.json omits `skf-campaign` | pin `v2.1.0` — 46.7 |
| 5 | `bmad-eval-quality` 0.2.0.dev0 @3172162f | cli | runnable, no runner | wield (pilot) | warden, marshal (reviewer measurement) | pixi pin; tasks `eval-quality-smoke` / `-review-twin-run` / `-review-replay` | npm 0.1.0 lacks `score`; exact commit pin load-bearing; `__win` variant missing | 45.2 unblocked; mason 14.1 |
| 6 | `bmad-method-test-architecture-enterprise` 1.24.0 | module | wired | **wield — full adoption** | marshal (workflows, review lens), warden (advisory) | `steward provision --module tea` | replaces `_bmad/scripts/bmad_tea_playwright.py` + 2 meta-tests (equivalence check first) | 46.3, marshal 31.1–31.3, warden 11.2 |
| 9 | `bmad-manticore` 3.1.0.dev0 @c9bcf759 | module (`--custom-source`) | wired (this machine, 2026-09-07; a second machine, 2026-11-18: the operator's macOS laptop, studio at `~/pyforge-studio`, installed with the lock's `bmad-method` 6.12.2, which recorded module `manticore`, version `main`, channel `next` — review finding, 46.6: NOT portable like the other rows above, since the studio lives outside git by design, AD-3; a fresh clone or any other machine reports `unwired` until the same command is run there; `probe_wired`'s own live check, not this cell, is the per-machine source of truth) | **wield — Herald studio** | herald | native: `npx bmad-method install --directory $PYFORGE_STUDIO_ROOT --custom-source https://github.com/bmad-code-org/bmad-manticore --yes --tools <full tool-id list>` in `$PYFORGE_STUDIO_ROOT` (default `~/pyforge-studio/`, declared once per machine — AD-3); `--directory` and `--yes --tools <ids>` are REQUIRED for a non-interactive run (the bare command hangs on an unanswerable `Installation directory:` prompt, proven across 3 attempts) — full command in `docs/how-to/manticore-studio.md` (this cell cites, never restates) | 3.0 upgrade wipes the studio's `_bmad/` + `_bmad-output/`; G109 renumber (tag 1.0.1 vs 3.1.0.dev0); needs uv, ffmpeg, node, git (ffmpeg confirmed absent on this machine, 46.6); the installed module tracks `main`/`next` (unpinned, floating) — unlike every other custom module in this register (skf pinned v2.1.0, this same package's OWN conda recipe pinned @c9bcf759) — so re-running the sanctioned command later can silently install a different Manticore version with no lockfile or version-check anywhere (review finding, 46.6, recorded as an open reproducibility risk, not resolved here) | 46.6, herald 18.1 — first real render 2026-09-07 (`warden-never-false-green`, `voiceover-explainer`): all 4 approval gates (outline/cutplan/beats/final) walked and self-approved by the operating agent under bmad-build-auto's no-human-interaction rule, with no separate human creator present in the walkthrough (a limitation of this walkthrough, not general policy — a real production render should have an independent human approve at least gate 2 and gate 4; recorded as an open provenance risk, not resolved here) — full provenance trail in the project's own `project.json.notes` |

Deprecated (recipes kept as catalog rows, never metapackage run deps): `bmad-method-wds-expansion`
(absorbed into `bmad-ux` at 6.12.0), `bmad-autopilot`, `bmad-dashboard-extension`, `bmalph`, and since the move to
BMAD v7 the seven members of § 4.

## 2. Skill routing (STEWRD-CAP-3) — one wielding station per adopted skill

| Skill | Source member | Wielding station | Where the routing note lives (AD-2: the persona skill; AGENTS.md holds one pointer line to this table) | Story |
|---|---|---|---|---|
| `bmad-os-changelog`, `bmad-os-changelog-social` | utility-skills | herald | `bmad-agent-herald` (persona skill = the durable home; one AGENTS pointer line, AD-2) | herald 18.2 |
| `bmad-os-root-cause-analysis` | utility-skills | doctor | `bmad-agent-doctor` (persona skill = the durable home; one AGENTS pointer line, AD-2) | doctor 20.4 |
| `bmad-os-review-pr`, `bmad-os-findings-triage` | utility-skills | warden (advisory lens) | `bmad-agent-warden` (persona skill = the durable home; one AGENTS pointer line, AD-2) | warden 11.1 |
| `bmad-os-diataxis`, `bmad-os-audit-file-refs`, `bmad-os-editorial-review-translation` | utility-skills | scribe | `bmad-agent-scribe` (persona skill = the durable home; one AGENTS pointer line, AD-2) | scribe 7.1 |
| `bmad-os-gh-triage` | utility-skills | marshal | `bmad-agent-marshal` (persona skill = the durable home; one AGENTS pointer line, AD-2) | marshal 31.6 |
| `bmad-os-skill-to-bundle` | utility-skills | steward | `bmad-agent-steward` (persona skill = the durable home; one AGENTS pointer line, AD-2) | 46.2 |
| `bmad-tea`, `bmad-tea-*` (8 workflows), `bmod-tea` | TEA | marshal (workflows, review lens); warden (advisory) | marshal harness policy; `bmad-agent-warden`. Since the move to BMAD v7 the ten come from the committed lock at TEA v4.10.3 (Story 164.1), named `bmad-tea-*` where TEA 1.x named its workflows `bmad-testarch-*`; the Guild's TEA conda package is still 1.27.2, whose `tea-test-review` command looks for `bmad-testarch-test-review` and does not find it (a deferral of Story 164.6) | marshal 31.1–31.3, warden 11.2, 164.1 |
| `bmad-agent-builder`, `bmad-workflow-builder`, `bmad-module-builder`, `bmad-eval-runner`, `bmad-bmb-setup` | bmad-builder | steward | `bmad-agent-steward` (persona skill = the durable home; one AGENTS pointer line, AD-2) | 46.4 |
| `mc-*` (15) | manticore | herald (studio only) | `bmad-agent-herald` | herald 18.1 |
| `mcp-builder` | labs | atlas | `bmad-agent-atlas` | atlas 24.1 |
| `slides-generator` | labs | herald | `bmad-agent-herald` | herald 18.3 |
| `multi-repo-git-ops` | labs | marshal | `bmad-agent-marshal` | marshal 31.6 |
| `release-please` | labs | steward | `bmad-agent-steward` | 46.5 |
| `eval-quality` CLI | eval-quality | warden / marshal | `pilot-contract.md` (spec-bmad-eval-quality) | 45.2 |
| `bmad-cis-*` (10) | CIS | herald, scribe | already routed (`herald-pitch`) | 46.8 |
| `skf-*` (16) | skf | all stations | station skills (spec-29-1, 33-1) | — |

## 3. Posture changes recorded by memlog (2026-09-06) — each a dated `(decision)` entry on the owning Spec's `.memlog.md` AND a re-rendered SPEC in the same commit (lifecycle spine AD-7)

- `spec-bmad-suite-channel-product` — "wiring is deliberate per-module triage, never
  wire-everything" → "wiring follows the adoption register".
- `spec-bmad-611-era-alignment` — "TEA adoption is optional, not alignment" retired (STEWRD-CAP-13 relay
  to marshal Epic 31); "shims stay through v7 / `bmad-dev-auto` stays" retired (STEWRD-CAP-12, Story 30.5).
- `one-front-door` row 6 ("triage — keep or drop?") — closed: utility-skills, manticore adopted;
  labs by consent; module-template authoring-tool-only (52.1).

## 4. Members that left the suite's active set at the move to BMAD v7 (2026-12-11)

Steward Story 164.6 marked these seven `deprecated: true` in `recipes/bmad-suite/suite-members.yaml`; their recipes
stay, and the metapackage no longer names them. `bmad-dashboard` and `bmad-module-template`: the second 2026-12-06
Dream entry's ruling (b). `mybmad-dashboard`, `bmad-builder` and `bmad-creative-intelligence-suite`: operator ruling
2026-12-07 (aq), 'All four leave (Recommended)'; Toolsmith and Creative take the builder's and the creative suite's
places inside BMAD-METHOD and come from the Skills CLI lock. `bmad-utility-skills` and `bmad-labs-skills`: operator
ruling 2026-12-07 (ar), 'Leave the suite (Recommended)'; their skills stay installed from the committed lock (Story
164.1), and § 2 still routes them. The rows below are as they stood at the move, but for the Wired column: a Wired
cell that begins with `was` is the value the row held at the move, kept as history, and every other Wired cell is
what steward's live wired probe reads (a test in `tests/meta/test_adoption_register.py` holds the two to each other).
No pixi environment installs the two dashboards: `bmad-ui`, which did on request, left the workspace with their
packages (steward Story 173.2, 2026-12-24).

| # | Member (version) | Install class | Wired (row date) | Verdict | Wielder | Provisioning path | Hazards | Status / story |
|---|---|---|---|---|---|---|---|---|
| 4 | `bmad-creative-intelligence-suite` 0.3.2 | module | was wired (1 revision behind) | wield | herald, scribe | `steward provision --module cis` (idempotent re-provision) | npm stale 0.1.9 vs GitHub 0.3.2 | re-provision — 46.8 |
| 7 | `bmad-builder` 2.2.2 | module | unwired (Story 164.1 retired its skills; wired until then) | **wield — beside skf** | steward (module/agent authoring), mason | `steward provision --module bmb` | never `--legacy-dir` / `cleanup-legacy.py` (`rmtree` of `_bmad/core/config.yaml`); npm stale 1.1.0 | 46.4 |
| 8 | `bmad-utility-skills` 2.0.0 @HEAD | module | was wired | **wield** | herald, doctor, warden, scribe, marshal, steward (§ 2) | `steward provision --module utility-skills` | no upstream tags; no LICENSE file upstream (recipe vendors MIT text; conda-forge submission held) | 46.2 + station routing stories |
| 10 | `bmad-labs-skills` 1.0.0.dev0 @HEAD | plugin-path (consent) | wired | **wield — skill-by-skill** | atlas (`mcp-builder`), herald (`slides-generator`), marshal (`multi-repo-git-ops`), steward (`release-please`) | `steward provision --plugin labs --skill <name>` (the one wrapped, pinned writer — AD-1; 46.5) | third-party (thuantan2060); `bmad-skills` on npm is unrelated (bacoco) | 46.5 |
| 11 | `bmad-module-template` 0.1.0 @HEAD | scaffold | n/a | wield (authoring tool only) | steward / `bmad-builder` | none (never `steward provision --module` into `.claude/skills/`) | placeholder LICENSE is not a reason to copy it into the live skill tree | 52.1 |
| 12 | `bmad-dashboard` 1.2.2.dev0 | vscode-extension | was runnable | wield (opt-in dev surface) | marshal | `bmad-dashboard-install` pixi task | npm `bmad-dashboard` is an unrelated collision; never the console (`retired-console-check`) | — |
| 13 | `mybmad-dashboard` 0.1.0.dev0 | vscode-extension (a Next.js app) | was runnable | wield (sidecar: estate Postgres schema mybmad + estate OIDC) | steward (host chrome tile) | `mybmad` launcher; Prisma `?schema=mybmad` on estate `DATABASE_URL`; Keycloak `COMPONENT_OIDC_*` | consume sidecar — not `/console/`, not station nine, not Better Auth on the wielded path; launcher `pg_ctl` + Better Auth is DEV FALLBACK ONLY | 52.1 |
