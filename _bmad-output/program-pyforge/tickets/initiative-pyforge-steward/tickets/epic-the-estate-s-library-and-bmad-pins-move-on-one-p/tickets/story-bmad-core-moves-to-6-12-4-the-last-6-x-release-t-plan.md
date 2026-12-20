---
title: '100.9: BMAD core moves to 6.12.4, the last 6.x release, through the upgrade path'
type: chore
ticket: 9
created: '2026-12-06'
status: done
story: 100-9-bmad-core-moves-to-6-12-4-the-last-6-x-release-through-the-upgrade-path
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'pixi.toml'
  - 'pixi.lock'
  - 'environment.yaml'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/data/bmad_core_releases/6.12.4.yaml'
  - 'docs/reference/bmad-estate-llms-full.md'
  - 'docs/reference/library-llms-full.md'
  - '_bmad/**'
  - '.claude/skills/**'
  - 'scripts/.spec-surface-baseline.json'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-100-9-bmad-core-moves-to-6-12-4-the-last-6-x-release-through-the-upgrade-path.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - docs/how-to/upgrade-bmad-core.md
  - docs/how-to/refresh-the-estate.md
  - docs/governance/realization-register.yaml
  - src/shared/packages/pyforge-steward/src/pyforge/steward/data/bmad_core_releases/6.12.2.yaml
warnings: []
deferred:
  - summary: >-
      `pyforge steward upgrade prove-landed` exits 1 on this estate whatever the change: all eight loop homes fail
      validation on a missing `_bmad-output/implementation-artifacts` link, so the duty's own verdict cannot read
      green for a core upgrade until each home is provisioned again.
    evidence: |-
      2026-12-06, the operator's three runs after the apply of core 6.12.4 and the session's `--no-init` run: the
      drift-integrity and CFE meta-test gates read ok, and each of the eight homes reports "sprint status file not
      found" at `<home>/_bmad-output/implementation-artifacts/sprint-status.yaml`. In each home that path is absent
      and `_bmad-output/` last changed on 2026-12-04 between 18:34 and 18:35, before the apply, which writes nothing
      there. Provisioning a loop home is marshal's, writes outside the repository, and was put to the operator, who
      has not ruled. Story 100.9's AC7 therefore reads only the two gates the change can move.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py:3704
    severity: medium
  - summary: >-
      The suite metapackage's run floors still read `bmad-method >=6.12.2` and `bmad-module-skill-forge >=3.0.0`
      after the estate moved to 6.12.4 and 12.0.0, and the generator that writes them would raise `bmad-method` to
      7.2.0, over the cap of Story 100.8.
    evidence: |-
      2026-12-06. The estate reconcile runs the generator only when a refresh journal names a moved `bmad-*`
      package (`estate_reconcile.py:122`); Stories 100.9 and 100.10 moved the two floors by a reviewed edit, so no
      journal names them and the generator did not run. Run by hand without a journal (`generate-bmad-suite --
      --dry-run`, exit 0, nothing written) it takes each member's newest upstream release: `bmad-method` 6.12.2 to
      7.2.0, TEA 1.27.2 to 4.10.3, `bmad-eval-quality` 4.3.0 to 10.3.0, `bmad-manticore` to 4.0.0 and Skill Forge
      3.0.0 to 12.0.0. It does not read the pin policy, so it cannot be run here without breaking the cap. The
      block is generated and is not edited by hand. Both floors stay true lower bounds of what the estate runs. A
      fix either teaches the generator a `cap` hold or waits for the change that lifts the cap.
    location: recipes/bmad-suite/recipe.yaml:31
    severity: low
---

<intent-contract>

## Intent

**Problem:** The estate runs BMAD core 6.12.2. conda-forge publishes 6.12.4, the last release of the 6.x line. The operator ordered the estate to v7 and asked that it first sit on the latest 6.x release, in the same change as the cap of Story 100.8. The upgrade duty cannot report on that target: it has release catalogs for 6.11.0, 6.12.0 and 6.12.2 only, and exits 1 with "no release catalog for 6.12.4". 6.12.3 and 6.12.4 are two installer fixes of 2026-10-14 (four commits, twelve files, the channel picker for a module the registry pins); the session found nothing in them that a skill reads and no v6 patch level that v7's migration asks for, said so, and the operator ruled to do it.

**Approach:** Follow `docs/how-to/upgrade-bmad-core.md`. Raise both declarations' floor to 6.12.4 under the cap, write the lock with the pinned pixi, and prove per environment what moved and what the new build adds. Write the release catalog for 6.12.4 from the unpacked 6.12.4 package compared with the 6.12.2 one, never from the release page. Read the pre-flight and the pin fan-out. The apply is the operator's: `estate realize --yes` on this branch runs the upgrade duty's apply and `prove-landed` (ruling Q10; the session hook denies it to an agent). Then reconcile every surface that depends on the version.

Ledger key: `100-9-bmad-core-moves-to-6-12-4-the-last-6-x-release-through-the-upgrade-path`. Type / Effort / Deps: chore / M / S-100.8. Flag: none (a chore: a pin, a release catalog and an installer run).

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-167 (a moved BMAD pin is realized, not just locked), realized with no text change.
- spec-pyforge-steward STEWRD-CAP-9 (the pre-flight report) and STEWRD-CAP-10 (the deliberate, reviewable apply), each realized with no text change; no AD moves.

## Boundaries & Constraints

**Always:**
- Move the installed tree only through the upgrade duty, and only under the operator's `estate realize --yes`.
- Ground the release catalog in the two unpacked packages, and say in its header which files differed.
- Write `pixi.lock` only with the pixi version the workspace pins; compare the lock per environment and platform with the base, hold every package but `bmad-method` at its locked version, and name any package the new build's own run dependencies add.
- Keep the cap of Story 100.8: both declarations stay below 7.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never run `pyforge steward estate realize --yes`, or `pyforge steward upgrade bmad-core --apply`, from an agent session.
- Never run a raw `bmad-method install`, `bmad-module-skill-forge update` or `uninstall`.
- Never run `pixi add`, `pixi update` or `pixi upgrade` here.
- Never hand-edit a file under `_bmad/core/`, `_bmad/bmm/` or `_bmad/_config/`.
- Never move another package's locked version. The Skill Forge pin is not this Story's: it moves under Story 100.10, on the operator's later ruling.

## Acceptance Criteria

**Given** conda-forge publishes `bmad-method` 6.12.4, the last release of the 6.x line; the estate runs 6.12.2; 6.12.3 and 6.12.4 change the installer's channel picker and nothing a skill reads; the upgrade duty has no release catalog for 6.12.4; and the operator ruled on 2026-12-06 that the estate moves to it in the same change as the cap
**When** both declarations read `>=6.12.4,<7`, the lock moves that package and adds only what its 6.12.4 build requires, a release catalog for 6.12.4 is written from the unpacked package against 6.12.2, the pre-flight and the pin fan-out are read, and the operator runs `estate realize --yes` on the branch
**Then** the pre-flight names 6.12.4 as installed and as target, the two gates of `prove-landed` that read this tree pass, the installed manifest reads 6.12.4, every local edit to an installer-owned file survives, and `_bmad/custom/**` is byte-identical
**And** no environment moves any package but `bmad-method` (and, under Story 100.10, `bmad-module-skill-forge`), the one package added is `uv` in `pyforge-ci`, the cap of Story 100.8 holds, the derived catalogs and every docs page that lists a changed source are reconciled, and `detectors-ci` and the full local `pr-preflight` pass

- **AC1 — Both declarations carry the new floor and the cap.** Expected: exit 0.

  ```bash
  python3 -c "import tomllib,sys; f=tomllib.load(open('pixi.toml','rb'))['feature']; sys.exit(0 if f['python']['dependencies']['bmad-method']==f['local-recipes']['dependencies']['bmad-method']=='>=6.12.4,<7' else 1)"
  ```

- **AC2 — The pin policy accepts the move, statically and against the base.** Expected: both exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild python scripts/pin_policy_check.py --check
  ```

  ```bash
  pixi run --frozen -e pyforge-guild python scripts/pin_policy_check.py --diff "$(git merge-base refs/remotes/origin/main HEAD)"
  ```

- **AC3 — Per environment and platform, the lock moves only the two BMAD packages and adds only `uv` to `pyforge-ci`.** Expected: exit 0; and exit 1, naming three `uv` records, when the `uv` allowance is taken out (shown red in the Spec Change Log). Every record of `bmad-method` is 6.12.4.

  ```bash
  python3 -c "import subprocess,sys,re,yaml
  L=getattr(yaml,'CSafeLoader',yaml.SafeLoader)
  base=subprocess.run(['git','merge-base','refs/remotes/origin/main','HEAD'],capture_output=True,text=True).stdout.strip()
  old=yaml.load(subprocess.run(['git','show',base+':pixi.lock'],capture_output=True,text=True).stdout,Loader=L)
  new=yaml.load(open('pixi.lock',encoding='utf-8'),Loader=L)
  recs=lambda d: {(e,p): {str(next(iter(x.values()))) for x in pk} for e,b in d['environments'].items() for p,pk in b['packages'].items()}
  name=lambda u: re.sub(r'-[^-]+-[^-]+\.(conda|tar\.bz2)\$','',u.rsplit('/',1)[-1])
  o,n=recs(old),recs(new); bad=[]
  for k in sorted(set(o)|set(n)):
      for u in sorted(o.get(k,set())^n.get(k,set())):
          m=name(u)
          if m in ('bmad-method','bmad-module-skill-forge'): continue
          if m=='uv' and k[0]=='pyforge-ci' and u in n.get(k,set()): continue
          bad.append((k,u))
  bm=sorted({u.rsplit('/',1)[-1] for s in n.values() for u in s if name(u) in ('bmad-method','bmad-module-skill-forge')})
  print(bad[:6],bm); sys.exit(0 if not bad and bm and all(b.startswith(('bmad-method-6.12.4-','bmad-module-skill-forge-12.0.0-')) for b in bm) else 1)"
  ```

- **AC4 — The upgrade duty reports on the target.** Expected: exit 0; and exit 1 with "no release catalog for 6.12.4" before the catalog exists (shown red in the Spec Change Log).

  ```bash
  pixi run --frozen -e pyforge-guild pyforge steward upgrade bmad-core --target 6.12.4
  ```

- **AC5 — The installed core reads 6.12.4.** Expected: exit 0 after the operator's apply; exit 1 before it.

  ```bash
  python3 -c "import yaml,sys; m=yaml.safe_load(open('_bmad/_config/manifest.yaml')); mods={x['name']:x['version'] for x in m['modules']}; sys.exit(0 if m['installation']['version']=='6.12.4' and mods.get('core')=='6.12.4' and mods.get('bmm')=='6.12.4' else 1)"
  ```

- **AC6 — The team's overrides did not move.** Expected: exit 0.

  ```bash
  git diff --quiet "$(git merge-base refs/remotes/origin/main HEAD)" -- _bmad/custom
  ```

- **AC7 — The two gates of `prove-landed` that read this tree pass.** Expected: exit 0. The command's own exit code also counts the eight loop homes, which fail for a cause that predates this change (Spec Change Log); it is not read here.

  ```bash
  python3 -c "import subprocess,sys; r=subprocess.run(['pixi','run','-e','pyforge-guild','pyforge','steward','upgrade','prove-landed','--no-init'],capture_output=True,text=True); o=r.stdout+r.stderr; sys.exit(0 if '[ok] bmad-drift-integrity' in o and '[ok] cfe-meta-tests' in o else 1)"
  ```

- **AC8 — The derived surfaces are current.** Expected: each exits 0.

  ```bash
  pixi run -e pyforge-guild bmad-estate-check
  ```

  ```bash
  pixi run -e pyforge-guild llms-full-check
  ```

  ```bash
  python3 -c "import subprocess,sys; out=subprocess.run(['pixi','project','export','conda-environment','-e','build'],capture_output=True,text=True); cur=open('environment.yaml',encoding='utf-8').read(); sys.exit(0 if out.returncode==0 and out.stdout==cur and '- bmad-method >=6.12.4,<7\n' in cur else 1)"
  ```

- **AC9 — No governed path is left unreconciled.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild spec-surface-check
  ```

- **AC10 — The repo-scope detectors pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild detectors-ci
  ```

- **AC11 — The full local gate passes.** Expected: exit 0.

  ```bash
  PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward STEWRD-CAP-167, STEWRD-CAP-9 and STEWRD-CAP-10, each realized with no text change; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the second entry dated 2026-12-06, items (h) to (j).
- Rulings: the operator's words of 2026-12-06, "we should upgrade now to use latest v6 ... so that path to 7 is easier"; "why cant we include here - in this pr"; and, offered landing first or including it, "Include here". Ruling Q10 (estate refresh): an installer-owned tree is re-applied only under the operator's `estate realize --yes`.
- Epic: Epic 100, done; this Story joins it, and the ledger roll-up reopens and closes the epic key.
- Ledger key: `100-9-bmad-core-moves-to-6-12-4-the-last-6-x-release-through-the-upgrade-path`.
- Landing: branch `bmad-v7-addendum-2026-12-06`, the same PR as scribe Story 24.5 and steward Story 100.8, label `maintenance`.
- Spec surface: each governed file this Story changes takes a `Surface reconcile` line on every Spec that governs it, named by its full path, and each such Spec a scoped stamp.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-12-06: minted on branch `bmad-v7-addendum-2026-12-06` from the station Dream's second entry of that date, on the operator's ruling to include the move here. Status `ready-for-dev`; the ledger key reads `backlog`. AC4 is already shown red: on commit `287e327c5e` the pre-flight for 6.12.4 exited 1 with "upgrade: no release catalog for 6.12.4".
- 2026-12-06: the agent's half, on commits `f0297d9d0b` (mint) and `e8ea3eb9d4`.
  - **The floor and the lock.** Both declarations read `>=6.12.4,<7`. `pixi lock`, run with pixi 0.85.0, moved two records and nothing else: `bmad-method-6.12.2-h98f672e_0` and `-ha8204d5_0` became `bmad-method-6.12.4-h98f672e_1` and `-ha8204d5_1`. AC1, AC2 and AC3 exit 0.
  - **The two packages compared.** Unpacked 6.12.4 (the Guild environment) against the cached 6.12.2: outside the build's own files, ten entries differ: `bmad-modules.yaml` (a comment), `CHANGELOG.md`, `package.json`, `package-lock.json`, `.source_info.json`, three files under `tools/installer/`, and two stray release-note files. The whole `src/` tree is byte-identical (50 `SKILL.md`), and so is `removals.txt`.
  - **The catalog.** `6.12.4.yaml` is the 6.12.2 catalog with its header, baseline pair, forwarder list (now empty) and configuration note rewritten from that comparison; the shims, legacy names, prerequisites and the Skill Forge entry are unchanged.
  - **The pre-flight.** AC4 exits 0: installed 6.12.2, target 6.12.4, traps 1, 4, 11 and 16. It lists `_bmad/scripts/resolve_config.py` (the repo's multi-project layers) and ten installer-owned skill files edited in place, which the apply re-applies when `--package-root` is passed. It finds the cached installed package by itself.
  - **The pin fan-out.** The root floor reads `moved`. Two sites read `not_moved` and are foreign (a seed manifest and a drift test map, both at `>=6.11.0`); steward never edits them, and they were behind 6.12.2 as well.
  - **The installer keeps shims retired.** The installed manifest reads `installShims: false`; the 6.12.4 installer resolves the shim policy from the persisted value when none is requested, so an apply without `--no-shims` does not bring the shims back.
  - **`estate realize` and this move.** `realize --plan` lists ten rows from the last refresh journal and not `bmad-method`: the package was moved by a reviewed floor edit, not by a refresh, so no journal names it. `realize` takes no package filter, and `--all` walks every register row. The operator therefore runs the register row's own two steps, which are steps 3 and 4 of `docs/how-to/upgrade-bmad-core.md`: the apply for 6.12.4 with `--package-root`, then `prove-landed`.
  - **Waiting on the operator.** `environment.yaml` and the library catalog already carry the new clause. AC5, AC7 and the reconcile wait for the apply.
- 2026-12-06: the operator ran the apply (13:55 UTC). It did the core's part: the manifest read 6.12.4 for core and bmm, the ten locally edited installer files merged clean, `resolve_config.py` came back byte-identical, and the shims stayed retired. It also did four things this Story did not ask for, and its output was not committed:
  - It wrote Skill Forge 12.0.0 into all sixteen `.claude/skills/skf-*` folders while the module, the pin and the lock stayed at 3.0.0 (Story 100.10 has the evidence and the operator's ruling).
  - It set `user_name` to `BMad` in `_bmad/bmm/config.yaml` and `_bmad/core/config.yaml`: the worktree had no `_bmad/config.user.toml`, a gitignored file, so the installer took its default. The file is now seeded from the primary checkout, with `_bmad/custom/config.user.toml` beside it.
  - It left `_bmad/scripts/resolve_config.py.bak` (byte-identical to the resolver) and a probe folder, `_bmad-output/projects/cap3-probe/`.
  - `prove-landed` reported FAIL three times: drift integrity and the CFE meta-tests passed, and all eight loop homes failed validation on "sprint status file not found" at `<home>/_bmad-output/implementation-artifacts/sprint-status.yaml`. Each home lacks that root link, its `_bmad-output/` folder last changed on 2026-12-04, and the apply writes nothing there: the cause predates the apply. AC7 cannot exit 0 until the loop homes are re-provisioned, which is marshal's.
  - The output was saved outside the tree and discarded, and the tree is back at the commit before the apply. The apply is run again once Story 100.10's pin, lock and catalog are committed, so that one run leaves the core at 6.12.4 and Skill Forge whole.
- 2026-12-06: the operator ran the apply a second time (14:08 UTC), from a clean tree at `461ae44f41`, with the review branch `steward/bmad-core-upgrade-6.12.4-skf12` and with Story 100.10's pin, lock and catalog in place. Its output is commit `6aa2525f0b`.
  - **The core.** The manifest reads 6.12.4 for the installation, core and bmm. The ten locally edited installer files merged clean. `resolve_config.py` was restored from the installer's `.bak` and is byte-identical to before. `_bmad/custom/**` is byte-identical. `user_name` kept its value in both generated configs, since the personal config was seeded first. The two leftovers (`resolve_config.py.bak`, the `cap3-probe/` folder) are removed.
  - **Green.** AC1 exit 0; AC2 exit 0 for both; AC3 exit 0 (only the two BMAD packages moved in the lock); AC4 exit 0 with installed and target both 6.12.4; AC5 exit 0; AC6 exit 0; AC8 exit 0 after `scribe catalog bmad-estate --write`, `llms_full_check.py --fix-floors` and the exporter; AC9 exit 0.
  - **AC7 amended.** `prove-landed --no-init` exits 1: its drift-integrity and CFE meta-test gates pass, and all eight loop homes fail validation on a missing `_bmad-output/implementation-artifacts` link whose folder last changed on 2026-12-04. The Story cannot repair loop homes: re-provisioning them is marshal's, writes outside this tree, and was put to the operator. AC7 now reads the two gates this change can move.
  - **Reconciled.** Six Specs govern a path this branch changed (`spec-pyforge-steward`, `spec-pyforge-unifying-strategy`, `spec-pyforge-core`, `spec-pyforge-marshal`, `spec-pyforge-doctor`, `spec-pyforge-scribe`); each has a `Surface reconcile` line naming its paths and a scoped stamp, and every baseline entry the stamps moved belongs to a file this branch changed, bar the two 117.53 entries Story 100.8's log explains. Twelve docs pages that list a changed source were re-read; none says anything the change makes untrue, and each `verified:` date moved.
  - Status `in-review` until the independent review. AC10 and AC11 are read after the close-out.
- 2026-12-06: AC7's first amended form read the report from stdout only and exited 1 on an empty string: the duty prints its report on stderr. It now reads both streams.
- 2026-12-06: the independent review of Stories 100.9 and 100.10 at `9ee14cbe76`: fail, one blocker. The session checked each finding before acting on it.
  - **Blocker: the lock claim was false per environment.** The log lines above that read "moved two records and nothing else" and "only the two BMAD packages moved in the lock" are wrong, and so were the acceptance text and AC3. The conda build `bmad-method-6.12.4-*_1` adds `uv >=0.13.4` to its run dependencies (build `_0` of 6.12.2 had none). Every environment that locks `bmad-method` already held `uv`, bar `pyforge-ci`, which gains it on its three platforms: `uv-0.13.10-h779873d_0` (linux-64), `uv-0.13.9-h4dbbf58_0` (osx-arm64-min) and `uv-0.13.10-h97fb1e7_0` (win-64); its record count goes from 298 to 301. The old AC3 compared the union of every environment's records, where those three were already present. AC3 now compares per environment and platform and allows that one addition. Shown red: the same command with the `uv` allowance removed exits 1 and prints the three records; as written it exits 0.
  - **The Never line named a hold that Story 100.10 lifted.** It now says the Skill Forge pin is that Story's.
  - **`deferred:` read empty with two items open.** The loop homes and the suite metapackage's floors are now deferrals in this spec's frontmatter, ingested to the tracked ledger; the generator's dry run is the second one's evidence.
  - **The catalog's shim comment** said `installShims: true`; the installed manifest reads `false`. Corrected in `6.12.4.yaml`.
- 2026-12-06: the independent review's third pass, at `17b5e072b0`: pass. `review_loop_iteration` reads 2, the two failed passes this log and Story 100.10's record. `DW-steward-100-9-2` is resolved by Story 100.13, and `DW-steward-100-9` is carried by marshal Story 136.8 and steward Story 100.14.
- 2026-12-06: `prove-landed --no-init` now exits 0 for this upgrade (verdict PASS, 8/8 loop homes clean), after marshal Story 136.8, steward Story 100.14 and the operator's `marshal init` and `marshal refresh` runs. AC7 keeps its form, which reads the two gates this Story can move; the duty's own exit code is Story 100.14's AC6.
- 2026-12-06: closed. The independent review passed this Story (the third pass); its findings and what each became are in the entries above. Status `done`; the ledger key reads `done`. The repo-scope detectors and the full local `pr-preflight` are read on the branch's head commit before the push.

## Criteria from v6 epics.md (Story 100.9)

As the operator who ordered the estate to BMAD v7,
I want the installed core on the last 6.x release first, moved by the upgrade duty and not by hand,
So that the move to v7 starts from the newest state the 6.x installer leaves.

**Type:** chore • **Effort:** M • **Deps:** S-100.8 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-167 (a moved BMAD pin is realized, not just locked); STEWRD-CAP-9 and STEWRD-CAP-10 (the pre-flight and the reviewable apply), each realized with no text change; no AD moves • Dream 2026-12-06 (the second entry of that date)
**Flag:** none (a chore: a pin, a release catalog and an installer run)
**Surface:** `pixi.toml`, `pixi.lock`, `environment.yaml`, `src/shared/packages/pyforge-steward/src/pyforge/steward/data/bmad_core_releases/6.12.4.yaml`, every derived surface a detector names, every docs page that lists a changed source, every Spec memlog the baseline names and `scripts/.spec-surface-baseline.json`; `_bmad/**` and `.claude/skills/**` only under the operator's `realize --yes`
**Spec:** `planning-artifacts/specs/spec-100-9-bmad-core-moves-to-6-12-4-the-last-6-x-release-through-the-upgrade-path.md`
**Given** conda-forge publishes `bmad-method` 6.12.4, the last release of the 6.x line; the estate runs 6.12.2; 6.12.3 and 6.12.4 change the installer's channel picker and nothing a skill reads; the upgrade duty has no release catalog for 6.12.4; and the operator ruled on 2026-12-06 that the estate moves to it in the same change as the cap
**When** both declarations read `>=6.12.4,<7`, the lock moves that package and adds only what its 6.12.4 build requires, a release catalog for 6.12.4 is written from the unpacked package against 6.12.2, the pre-flight and the pin fan-out are read, and the operator runs `estate realize --yes` on the branch
**Then** the pre-flight names 6.12.4 as installed and as target, the two gates of `prove-landed` that read this tree pass, the installed manifest reads 6.12.4, every local edit to an installer-owned file survives, and `_bmad/custom/**` is byte-identical
**And** no environment moves any package but `bmad-method` (and, under Story 100.10, `bmad-module-skill-forge`), the one package added is `uv` in `pyforge-ci`, the cap of Story 100.8 holds, the derived catalogs and every docs page that lists a changed source are reconciled, and `detectors-ci` and the full local `pr-preflight` pass
**Status:** done
