# Adoption register — every bmad-suite member has a verdict and a wielder

Companion of `spec-bmad-suite-lifecycle` (CAP-1, CAP-3). Baseline 2026-09-06; a row's own date governs.
Since the move to BMAD v7 (steward Story 164.6, 2026-12-11) § 1 holds the six active members and § 4 the two
that left the suite's active set and stay on its list, each keeping its row number.
A member's wiring changes only by changing its row; this table supersedes `spec-bmad-suite-channel-product`'s
"never wire-everything" constraint and closes `one-front-door` row 6. The tests in
`src/shared/packages/pyforge-steward/tests/meta/test_adoption_register.py` hold § 1 and § 4 to the tree: each version
is the one `pixi.lock`, `docs/governance/bmad-module-set.toml` and `skills-lock.json` hold for the member (no version
where none of them names it; steward Story 173.3), and each Wired cell is what steward's live wired probe reads, but for
the cells § 4 marks with `was`. The commands below run from the repository root under `pixi run -e pyforge-guild`,
unless a cell says otherwise. A hazard this tree does not show carries the date it was read or
found.

## 1. Members

| # | Member (version) | Install class | Wired (row date) | Verdict | Wielder | Provisioning path | Hazards | Status / story |
|---|---|---|---|---|---|---|---|---|
| 1 | `bmad-method` 7.3.0 | installer-tree | present | wield (substrate) | all stations | `pyforge steward provision --module <row>` installs a row's missing skills at the row's ref; `pyforge steward upgrade bmad-core --target <ref> --apply` moves the BMAD-METHOD rows to `<ref>` on a review branch, and without `--apply` it prints the pre-flight report and moves nothing | `bmad-method install` is for another project (`install-matrix.md` gives its form): it lays whole modules, so here `method` would bring back the two deprecated build skills this tree leaves out; a module code without `#<ref>`, and `bmad-install-all`, install branch heads: neither is run against this tree (STEWRD-CAP-196); `bmad-method install` refuses `--custom-source` (exit 2, run 2026-12-24) | 30.1–30.5, 14.9, 164.5, 170.2, 170.4, 172.1 |
| 2 | `bmad-loop` 0.13.2 | runner-home | provisionable | wield | marshal (wrap, never absorb) | skills: `pyforge steward provision --module bmad-loop`; a loop home: `marshal init <slug>` | not on npm (read 2026-09-06), so its native path is `uv` from git (`install-matrix.md`); the loop homes are parked (`LOOP_HOMES_PARKED`, marshal Story 139.7), and `marshal factory loop` with them (`MRS-LOOP-019`) | meta-test 30.4, 164.1, marshal 139.7 |
| 3 | `bmad-module-skill-forge` 14.2.0 | module-set row `skf` (`own-installer` is the class the probe reads) | present, 16 skills | wield | all stations (domain skills) | `pyforge steward provision --module skf` | **never run the `uninstall` of its npm installer**: at 2.1.0, on the 6.x layout, its manifest listed each file under the skills folder, so it would remove every skill folder and not only its own (found 2026-09-06; `docs/reference/agents-md-on-trigger.md`). The code of 14.2.0's `uninstall` (`tools/cli/commands/uninstall.js` in the conda package, read 2026-12-24, not run) removes a version 12 install and its `skf-*` folders, and removes nothing in a project that holds the `bmod-skf` record, as this one does. `marketplace.json` omitted `skf-campaign` (read 2026-09-06 at 2.1.0; the 14.2.0 package carries no such file). Setup copies its scripts to `_bmad/skf/scripts/`, which the row's `scripts_digest` holds; no environment installs its conda package | 46.7, 173.1 |
| 5 | `bmad-eval-quality` 10.3.0 | cli | runnable, no runner | wield (pilot) | warden, marshal (reviewer measurement) | `pyforge steward provision --env pyforge-steward` (`pyforge-guild` holds it too); tasks `eval-quality-smoke` / `-review-twin-run` / `-review-replay` in `pyforge-guild` | `eval-quality-review-twin-run` starts `claude -p` sessions | 45.2 unblocked; mason 14.1 |
| 6 | `bmad-method-test-architecture-enterprise` 4.10.3 | module-set row `tea` | wired | **wield — full adoption** | marshal (workflows, review lens), warden (advisory) | `pyforge steward provision --module tea`; `pyforge steward upgrade bmad-core --source tea --target <ref> --apply` moves the row | no environment holds its command-line tools (`tea-test-review` and the rest), so marshal's lens runs the skill `bmad-tea-test-review`, and warden's advisory runs it through the runner the operator names; `scripts/bmad_tea_playwright.py` stays in use beside it, since the equivalence report of 2026-09-07 passed for none of the eight stations (MARSHL-CAP-45) | 46.3, 164.1, 173.2, marshal 31.1–31.3, warden 11.2, 40.1 |
| 9 | `bmad-manticore` | studio module (its skills come by the Skills CLI, into a root outside this repository) | wired (the operator's Linux machine, 2026-12-24: the probe reads each machine's own studio root, which is outside git by design, AD-3, so a machine without the studio reads `unwired`) | **wield — Herald studio** | herald | for the studio, which is another project: `bmad-method install --directory <studio root> --modules core-tools#<ref> --yes --tools <ids>`, where `<ref>` is the `ref` of the module set's row `core-tools` (without it the module comes from its default branch), then the Skills CLI's `add` run in the studio root, then `bmad setup`; the full commands are in `docs/how-to/manticore-studio.md` (this cell cites, never restates), and the studio root is `$PYFORGE_STUDIO_ROOT`, by default `~/pyforge-studio` | **an upgrade can cost the studio its `_bmad/` and `_bmad-output/`**: the upgrade to 3.0 is a reinstall, and the README tells the reader to remove both folders first (recorded 2026-09-06; read again 2026-12-24 in the README of 3.1.0.dev0, commit `c9bcf759`), so copy both out of the studio before a move to another Manticore. The skills come from the `main` branch of its repository at no pinned ref, so a later run can install another Manticore (review finding, 46.6). A studio set up by the route of `docs/how-to/manticore-studio.md` records each skill's commit in its `skills-lock.json`; a studio set up by the 6.x installer records the branch only (`_bmad/_config/manifest.yaml`, `version: main`), and nothing checks the version. Its version numbers are not its tags: the newest tag was 1.0.1 beside 3.1.0.dev0 (read 2026-09-06), and v4.0.0 came on 2026-10-17. It needs `uv`, `node` and `git`, and the render needs `ffmpeg`, which `pixi.toml` does not declare. The operating agent approved the four gates of the first render (2026-09-07), so a production render needs a person at the cutplan gate and the final gate. Its conda package left the lock (steward Story 173.2), so no environment installs it | 46.6, 173.2, herald 18.1 |

Deprecated (recipes kept as catalog rows, never metapackage run deps): `bmad-autopilot`, `bmalph` and the two members of
§ 4. Seven packages left the list on 2027-01-01, their repository archived or gone (steward Story 249.1; § 4).

## 2. Skill routing (STEWRD-CAP-3) — one wielding station per adopted skill

| Skill | Source member | Wielding station | Where the routing note lives (AD-2: the persona skill; AGENTS.md holds one pointer line to this table) | Story |
|---|---|---|---|---|
| `bmad-tea`, `bmad-tea-*` (8 workflows), `bmod-tea` | TEA | marshal (workflows, review lens); warden (advisory) | marshal harness policy; `bmad-agent-warden`. Since the move to BMAD v7 the ten come from the committed lock at TEA v4.10.3 (Story 164.1), named `bmad-tea-*` where TEA 1.x named its workflows `bmad-testarch-*`; no environment holds TEA's command-line tools since Story 173.2, and the lens `tea-test-review` runs the skill `bmad-tea-test-review` | marshal 31.1–31.3, warden 11.2, 164.1, 173.2 |
| `bmad-toolsmith`, `bmad-eval` | bmad-method (the module-set row `toolsmith`) | steward | `bmad-agent-steward` (persona skill = the durable home; one AGENTS pointer line, AD-2). At Story 164.1 they took the places of bmad-builder's five | 46.4, 164.1, 173.3 |
| `mc-*` (15) | manticore | herald (studio only) | `bmad-agent-herald` | herald 18.1 |
| `mcp-builder` | labs | atlas | `bmad-agent-atlas` | atlas 24.1 |
| `slides-generator` | labs | herald | `bmad-agent-herald` | herald 18.3 |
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

Steward Story 164.6 marked seven members `deprecated: true` in `recipes/bmad-suite/suite-members.yaml`; the metapackage
no longer names them. Two of them stay on the list with their recipes, and the rows below are theirs.
`bmad-creative-intelligence-suite` left the active set by operator ruling 2026-12-07 (aq), 'All four leave (Recommended)';
Creative takes its place inside BMAD-METHOD and comes from the Skills CLI lock. `bmad-labs-skills` left by operator ruling
2026-12-07 (ar), 'Leave the suite (Recommended)'; its skills stay installed from the committed lock (Story 164.1), and § 2
still routes them.

The other five, `bmad-builder`, `bmad-utility-skills`, `bmad-module-template`, `bmad-dashboard` and `mybmad-dashboard`, left
the list on 2027-01-01 with `bmad-method-wds-expansion` and `bmad-dashboard-extension`: each one's repository is archived or
answers 404 (steward Story 249.1). The operator: "we should stop using the repositories that have been archived or gone".
The ten `bmad-os-*` skills of `bmad-utility-skills` are uninstalled, so § 2 no longer routes them. The host keeps its `mybmad`
tile and schema (`DW-steward-173-2-2`) until the operator rules on them. Until then `mybmad` stays a consume sidecar on
estate Postgres (schema mybmad) and estate OIDC (`COMPONENT_OIDC_*`), not `/console/`; its launcher's own `pg_ctl` and
Better Auth are DEV FALLBACK ONLY.

A version cell is what the test reads in the three sources, and a row whose member none of them holds names no version. A
Provisioning path cell names a command of this tree or says that there is none. A Wired cell that begins with `was` is the
value the row held at the move, kept as history for a member the live wired probe no longer finds; every other Wired cell is
what that probe reads (a test in `tests/meta/test_adoption_register.py` holds the two to each other).

| # | Member (version) | Install class | Wired (row date) | Verdict | Wielder | Provisioning path | Hazards | Status / story |
|---|---|---|---|---|---|---|---|---|
| 4 | `bmad-creative-intelligence-suite` | module | was wired (1 revision behind) | wield | herald, scribe | none: the module set holds no row of it; `pyforge steward provision --module creative` installs Creative, which took its place | npm stale 0.1.9 vs GitHub 0.3.2 (read 2026-09-06) | re-provision — 46.8 |
| 10 | `bmad-labs-skills` 81fe19ede7ad5c40191267fe455248eed0a06f97 | plugin-path (consent) | wired | **wield — skill-by-skill** | atlas (`mcp-builder`), herald (`slides-generator`), steward (`release-please`) | `pyforge steward provision --plugin labs --skill <name>` (the one wrapped, pinned writer — AD-1; 46.5) | third-party (thuantan2060); `bmad-skills` on npm is unrelated (bacoco) (both read 2026-09-06) | 46.5 |
