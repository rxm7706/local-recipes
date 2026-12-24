# Adoption register — every bmad-suite member has a verdict and a wielder

Companion of `spec-bmad-suite-lifecycle` (CAP-1, CAP-3). Baseline 2026-09-06; a row's own date governs.
Since the move to BMAD v7 (steward Story 164.6, 2026-12-11) § 1 holds the six active members and § 4 the seven
that left the suite's active set, each keeping its row number.
A member's wiring changes only by changing its row; this table supersedes `spec-bmad-suite-channel-product`'s
"never wire-everything" constraint and closes `one-front-door` row 6. Two tests in
`src/shared/packages/pyforge-steward/tests/meta/test_adoption_register.py` hold § 1 to the tree: each version is the
one `pixi.lock`, `docs/governance/bmad-module-set.toml` and `skills-lock.json` hold for the member (no version where
none of them names it; steward Story 173.3), and each Wired cell is what steward's live wired probe reads. The commands
below run from the repository root under `pixi run -e pyforge-guild`, unless a cell says otherwise.

## 1. Members

| # | Member (version) | Install class | Wired (row date) | Verdict | Wielder | Provisioning path | Hazards | Status / story |
|---|---|---|---|---|---|---|---|---|
| 1 | `bmad-method` 7.3.0 | installer-tree | present | wield (substrate) | all stations | `pyforge steward upgrade bmad-core --target <ref>` moves the BMAD-METHOD rows of the module set; `pyforge steward provision --module <row>` installs one row at its ref | a module code without `#<ref>`, and `bmad-install-all`, install branch heads: neither is run against this tree (STEWRD-CAP-196); `bmad-method install` refuses `--custom-source` (exit 2, run 2026-12-24) | 30.1–30.5, 14.9, 164.5, 170.2, 170.4, 172.1 |
| 2 | `bmad-loop` 0.13.2 | runner-home | provisionable | wield | marshal (wrap, never absorb) | skills: `pyforge steward provision --module bmad-loop`; a loop home: `marshal init <slug>` | the loop homes are parked (`LOOP_HOMES_PARKED`, marshal Story 139.7), and `marshal factory spin` with them (`MRS-SPIN-019`) | meta-test 30.4, 164.1, marshal 139.7 |
| 3 | `bmad-module-skill-forge` 14.2.0 | module-set row `skf` (`own-installer` is the class the probe reads) | present, 16 skills | wield | all stations (domain skills) | `pyforge steward provision --module skf` | setup copies its scripts to `_bmad/skf/scripts/`, which the row's `scripts_digest` holds; no environment installs its conda package | 46.7, 173.1 |
| 5 | `bmad-eval-quality` 10.3.0 | cli | runnable, no runner | wield (pilot) | warden, marshal (reviewer measurement) | `pyforge steward provision --env pyforge-steward` (`pyforge-guild` holds it too); tasks `eval-quality-smoke` / `-review-twin-run` / `-review-replay` in `pyforge-guild` | `eval-quality-review-twin-run` starts `claude -p` sessions | 45.2 unblocked; mason 14.1 |
| 6 | `bmad-method-test-architecture-enterprise` 4.10.3 | module-set row `tea` | wired | **wield — full adoption** | marshal (workflows, review lens), warden (advisory) | `pyforge steward provision --module tea` | no environment holds its command-line tools (`tea-test-review` and the rest), so marshal's lens runs the skill `bmad-tea-test-review`, and warden's advisory runs it through the runner the operator names; `scripts/bmad_tea_playwright.py` stays in use beside it, since the equivalence report of 2026-09-07 passed for none of the eight stations (MARSHL-CAP-45) | 46.3, 164.1, 173.2, marshal 31.1–31.3, warden 11.2, 40.1 |
| 9 | `bmad-manticore` | studio module (its skills come by the Skills CLI, into a root outside this repository) | wired (the operator's Linux machine, 2026-12-24: the probe reads each machine's own studio root, which is outside git by design, AD-3, so a machine without the studio reads `unwired`) | **wield — Herald studio** | herald | `bmad-method install --directory <studio root> --modules core-tools --yes --tools <ids>`, then the Skills CLI's `add` run in the studio root, then `bmad setup`; the full commands are in `docs/how-to/manticore-studio.md` (this cell cites, never restates), and the studio root is `$PYFORGE_STUDIO_ROOT`, by default `~/pyforge-studio` | the skills come from the `main` branch of its repository at no pinned ref, so a later run can install another Manticore (review finding, 46.6; the studio's own `skills-lock.json` names the commit); the render needs `ffmpeg`, which `pixi.toml` does not declare | 46.6, herald 18.1 |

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
| `bmad-tea`, `bmad-tea-*` (8 workflows), `bmod-tea` | TEA | marshal (workflows, review lens); warden (advisory) | marshal harness policy; `bmad-agent-warden`. Since the move to BMAD v7 the ten come from the committed lock at TEA v4.10.3 (Story 164.1), named `bmad-tea-*` where TEA 1.x named its workflows `bmad-testarch-*`; no environment holds TEA's command-line tools since Story 173.2, and the lens `tea-test-review` runs the skill `bmad-tea-test-review` | marshal 31.1–31.3, warden 11.2, 164.1, 173.2 |
| `bmad-agent-builder`, `bmad-workflow-builder`, `bmad-module-builder`, `bmad-eval-runner`, `bmad-bmb-setup` | bmad-builder | steward | not in `.agents/skills/` since Story 164.1: `bmad-toolsmith` and `bmad-eval`, of the module-set row `toolsmith`, took their places; `bmad-agent-steward` still names these five | 46.4, 164.1 |
| `mc-*` (15) | manticore | herald (studio only) | `bmad-agent-herald` | herald 18.1 |
| `mcp-builder` | labs | atlas | `bmad-agent-atlas` | atlas 24.1 |
| `slides-generator` | labs | herald | `bmad-agent-herald` | herald 18.3 |
| `multi-repo-git-ops` | labs | marshal | `bmad-agent-marshal` | marshal 31.6 |
| `release-please` | labs | steward | `bmad-agent-steward` | 46.5 |
| `eval-quality` CLI | eval-quality | warden / marshal | `pilot-contract.md` (spec-bmad-eval-quality) | 45.2 |
| `bmad-cis-*` (10) | CIS | herald, scribe | not in `.agents/skills/` since Story 164.1: `bmad-creative-agent-director`, of the module-set row `creative`, took their place | 46.8, 164.1 |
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
164.1), and § 2 still routes them. The rows below are as they stood at the move, but for two columns. A Provisioning
path cell names a command of this tree or says that there is none (steward Story 173.3). A Wired cell that begins with
`was` is the value the row held at the move, kept as history for a member the live wired probe no longer finds; every
other Wired cell is what that probe reads (a test in `tests/meta/test_adoption_register.py` holds the two to each
other). No pixi environment installs the two dashboards: `bmad-ui`, which did on request, left the workspace with
their packages (steward Story 173.2, 2026-12-24).

| # | Member (version) | Install class | Wired (row date) | Verdict | Wielder | Provisioning path | Hazards | Status / story |
|---|---|---|---|---|---|---|---|---|
| 4 | `bmad-creative-intelligence-suite` 0.3.2 | module | was wired (1 revision behind) | wield | herald, scribe | none: the module set holds no row of it; `pyforge steward provision --module creative` installs Creative, which took its place | npm stale 0.1.9 vs GitHub 0.3.2 (read 2026-09-06) | re-provision — 46.8 |
| 7 | `bmad-builder` 2.2.2 | module | unwired (Story 164.1 retired its skills; wired until then) | **wield — beside skf** | steward (module/agent authoring), mason | none: the module set holds no row of it; `pyforge steward provision --module toolsmith` installs Toolsmith, which took its place | never `--legacy-dir` / `cleanup-legacy.py` (`rmtree` of `_bmad/core/config.yaml`); npm stale 1.1.0 (both read 2026-09-06) | 46.4 |
| 8 | `bmad-utility-skills` 2.0.0 @HEAD | module-set row `utility` | wired | **wield** | herald, doctor, warden, scribe, marshal, steward (§ 2) | `pyforge steward provision --module utility` | no upstream tags; no LICENSE file upstream (recipe vendors MIT text; conda-forge submission held) | 46.2 + station routing stories |
| 10 | `bmad-labs-skills` 1.0.0.dev0 @HEAD | plugin-path (consent) | wired | **wield — skill-by-skill** | atlas (`mcp-builder`), herald (`slides-generator`), marshal (`multi-repo-git-ops`), steward (`release-please`) | `pyforge steward provision --plugin labs --skill <name>` (the one wrapped, pinned writer — AD-1; 46.5) | third-party (thuantan2060); `bmad-skills` on npm is unrelated (bacoco) | 46.5 |
| 11 | `bmad-module-template` 0.1.0 @HEAD | scaffold | n/a | wield (authoring tool only) | steward / `bmad-builder` | none (never `steward provision --module` into `.claude/skills/`) | placeholder LICENSE is not a reason to copy it into the live skill tree | 52.1 |
| 12 | `bmad-dashboard` 1.2.2.dev0 | vscode-extension | was runnable | wield (opt-in dev surface) | marshal | none: no environment installs it and `pixi.toml` declares no task for it since Story 173.2; its recipe stays | npm `bmad-dashboard` is an unrelated collision; never the console (`retired-console-check`) | 173.2 |
| 13 | `mybmad-dashboard` 0.1.0.dev0 | vscode-extension (a Next.js app) | was runnable | wield (sidecar: estate Postgres schema mybmad + estate OIDC) | steward (host chrome tile) | none: no environment holds the `mybmad` launcher since Story 173.2; its recipe, its schema's changelog and its host tile stay (`DW-steward-173-2-2`). The launcher's path was Prisma `?schema=mybmad` on estate `DATABASE_URL` and Keycloak `COMPONENT_OIDC_*` | consume sidecar — not `/console/`, not station nine, not Better Auth on the wielded path; launcher `pg_ctl` + Better Auth is DEV FALLBACK ONLY | 52.1, 173.2 |
