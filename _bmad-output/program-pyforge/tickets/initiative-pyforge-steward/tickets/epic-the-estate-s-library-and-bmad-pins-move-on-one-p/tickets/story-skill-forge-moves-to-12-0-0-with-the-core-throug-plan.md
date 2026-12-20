---
title: '100.10: Skill Forge moves to 12.0.0 with the core, through the same apply'
type: chore
ticket: 10
created: '2026-12-06'
status: done
story: 100-10-skill-forge-moves-to-12-0-0-with-the-core-through-the-same-apply
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'pixi.toml'
  - 'pixi.lock'
  - 'docs/governance/pin-policy.yaml'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/data/bmad_core_releases/6.12.4.yaml'
  - '_bmad/skf/**'
  - '_bmad/_config/skf-manifest.yaml'
  - '.claude/skills/skf-*/**'
  - '_skf-learn/**'
  - '.claude/skills/shared/**'
  - '.claude/skills/knowledge/**'
  - 'docs/reference/bmad-estate-llms-full.md'
  - 'docs/reference/library-llms-full.md'
  - 'scripts/.spec-surface-baseline.json'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-100-10-skill-forge-moves-to-12-0-0-with-the-core-through-the-same-apply.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-s-library-and-bmad-pins-move-on-one-p/tickets/story-bmad-core-moves-to-6-12-4-the-last-6-x-release-t-plan.md
  - docs/dreams/pyforge-steward.md
  - docs/how-to/upgrade-bmad-core.md
  - docs/governance/realization-register.yaml
  - tests/scripts/test_skf_provenance_gap_dispatch.py
  - tests/scripts/test_skf_structural_diff.py
warnings: []
deferred:
  - summary: >-
      The upgrade duty's apply cannot hold a custom module at its pin: the 6.12 core installer takes Skill Forge's
      skills from the default branch of the module's repository whatever `--pin skf=<tag>` the duty passes, so any
      core apply can move `.claude/skills/skf-*` past the pinned release.
    evidence: |-
      2026-12-06, the 6.12.4 package. `tools/installer/modules/custom-module-manager.js:388` takes a custom module's
      ref from `options.pinOverride || parsed.version`, and `:794-797` passes `pinOverride: metadata.version`, which
      it reads from the module's cache record. `--pin CODE=TAG` is parsed into a pin map at `channel-plan.js:66-77`;
      the one read that turns a pin into a ref is `channel-plan.js:119-120`, called from `external-manager.js:273`,
      the path of a registry module. The cache
      record of the operator's second apply (`.bmad-source.json`) reads `version: null`, and its channel marker
      reads `channel: next`, `version: main`, sha `ddc9e148415adfb5efda78c8e53617f6b7e4040e`: upstream's default
      branch on 2026-12-06, two commits past the tag `v12.0.0`, both to workflow files. The first apply, with the pin
      at `v3.0.0`, wrote 12.0.0 skills over a 3.0.0 module. Story 100.10 made the pin agree with upstream's default
      branch; it did not make the pin hold. The fix belongs to CAP-15: clone the module at the catalog's pin, or
      refuse an apply when the fetched commit is not the pinned tag. The move to v7 replaces this installer.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py:561
    severity: medium
  - summary: >-
      No installer writes `.claude/skills/shared/` or `.claude/skills/knowledge/` on this estate, and the upgrade
      duty's comparison with the packaged source does not read them, so they went stale unseen: Skill Forge 2.x
      helpers sat under 3.0.0 and then 12.0.0 skill scripts until Story 100.10 replaced both folders by hand.
    evidence: |-
      2026-12-06. Skill Forge installs its `shared/` folder beside the skills of each IDE its own installer is
      told to serve (`_skf-learn/troubleshooting.md:14`); the estate's module configuration reads `ides: [other]`,
      and the core installer writes the skill folders only. `git log` gives the two folders two commits, the
      provisioning of 2026-07-17 and the core upgrade of 2026-09-06 (Skill Forge 2.1). Fifteen scripts in seven
      12.0.0 skills resolve `shared/scripts` beside their own skill folder
      (`.claude/skills/skf-drop-skill/scripts/drop-roster.py:123`). Before the replacement that folder held 68
      files against the package's 114, lacked five helpers those scripts name, and differed in all six validators.
      Nine meta-test files in seven stations run validators from it; scribe's does not. The duty's skill-folder
      verification compared the sixteen `skf-*` folders with the packaged source and named `skf-campaign` alone.
      Story 100.10 replaced both folders whole from the 12.0.0 package, and its AC5 now holds them equal to it;
      the next Skill Forge move leaves them stale again unless the duty compares or refreshes them. The fix
      belongs to CAP-15. The move to v7 replaces this installer.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py:1690
    severity: medium
  - summary: >-
      All eight station skill briefs fail Skill Forge's brief validator: `target_version` reads 0.1.0 and `version`
      reads the brief's later version, and the validator requires them equal.
    evidence: |-
      2026-12-06. `skf-validate-brief-schema.py <skill>/skill-brief.yaml` exits 1 with "`target_version` (`0.1.0`)
      must equal `version`" for each of the eight `pyforge-<station>` briefs, alike under the 2.x copy, the 3.0.0
      package and the installed 12.0.0 module, so the move to 12.0.0 did not cause it. Each brief passes the JSON
      schema itself (zero errors against the merged `skill-brief.v1.json`). Six briefs also lag their active
      version (doctor's brief reads 0.1.5 and its active version is 0.1.8). The validator's message says a set
      `target_version` becomes the skill's version, so the next `skf-update-skill` run of a station may halt or
      build at the wrong version. Each brief is its station's; Story 100.10 rebuilds no station skill.
    location: .claude/skills/pyforge-warden/skill-brief.yaml:3
    severity: medium
---

<intent-contract>

## Intent

**Problem:** The operator's apply of BMAD core 6.12.4 (Story 100.9) wrote Skill Forge 12.0.0 into all sixteen `.claude/skills/skf-*` folders while the pin, the lock, the manifest and `_bmad/skf/**` still read 3.0.0. The 6.12 core installer takes a custom module's skills from a clone of the module's own repository, and takes the clone's ref from the module's cache record alone (`custom-module-manager.js:388` and `:794-797` in the 6.12.4 package); `--pin CODE=TAG` reaches only the code that plans registry modules. The cache record reads `version: null`, so the clone is upstream's default branch: its marker reads `channel: next`, `version: main`, sha `ddc9e148415adfb5efda78c8e53617f6b7e4040e`, which is the tag `v12.0.0` plus two commits to workflow files. The installed manifest's `version: main`, `channel: next` is the trace of that, not its cause. So the `--pin skf=v3.0.0` on the installer's argv never held, and any core apply moves these skills to whatever upstream's default branch holds. Skills at 12 over a module at 3 is a state nothing supports. Told this, and offered backing 6.12.4 out, the operator ruled: "Finish Skill Forge 12". The operator had already said the jump belongs to the move: "bmad-module-skill-forge (the 3 → 12 jump) happens now too".

**Approach:** Make the pin, the lock, the pin policy and the release catalog say 12.0.0 first, so that one apply leaves skills and module at the same release. Discard the first apply's uncommitted output and have the operator run the apply again from a clean tree: that is the only sanctioned path for this module, and it re-runs the module's own installer against the 12.0.0 package. Then carry by hand the three scripts under `_bmad/skf/shared/scripts/` that mason Story 27.1 edited, which this path does not re-apply. No skill under `.claude/skills/skf-*` was ever edited by the estate (three commits touched them, each an installer run), so the skills are taken as upstream ships them.

Ledger key: `100-10-skill-forge-moves-to-12-0-0-with-the-core-through-the-same-apply`. Type / Effort / Deps: chore / M / S-100.9. Flag: none (a chore: a pin, its policy row and an installer run).

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-167 (a held package moves by the operator's ruling and is realized, not just locked), realized with no text change.
- spec-pyforge-steward STEWRD-CAP-15 and STEWRD-CAP-16 (the custom module's own installer, and the re-apply of local edits), each realized with no text change; no AD moves.

## Boundaries & Constraints

**Always:**
- Move the module tree only through the steward apply, under the operator's hand.
- Change the declarations and the policy row in one commit: the row turns from `never-move` into a `cap` hold below 13.
- Compare the lock per environment and platform with the base; only `bmad-method` (Story 100.9) and `bmad-module-skill-forge` may differ, and only `uv` may be added, to `pyforge-ci` (Story 100.9's log).
- Carry mason's three scripts by a three-way merge against the 3.0.0 and 12.0.0 package files, and run the two tests that guard them.
- Keep the estate's values in `_bmad/skf/config.yaml`.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never run `bmad-module-skill-forge update` or `uninstall` raw, and never run the apply from an agent session.
- Never hand-edit a file under `.claude/skills/skf-*`: they are the installer's. A folder no installer writes is replaced whole from the packaged source, never edited.
- Never run `pixi add`, `pixi update` or `pixi upgrade` here.
- Never rebuild the eight `pyforge-<station>` skills here: that is each station's, and a later change.

## Acceptance Criteria

**Given** the operator's first apply of core 6.12.4 left Skill Forge's skills at 12.0.0 and its module, pin and lock at 3.0.0, the pin policy holds the package as `never-move` until the operator reviews version 12, and the operator ruled on 2026-12-06 "Finish Skill Forge 12"
**When** both declarations read `>=12.0.0,<13`, the policy row becomes a `cap` hold with that ruling as its authority, the lock moves the package, the release catalog names `v12.0.0`, the operator runs the apply again from a clean tree, and mason's three scripts are carried onto the 12.0.0 files
**Then** the module manifest reads 12.0.0, every `.claude/skills/skf-*` folder equals the packaged 12.0.0 source, and so do the `shared` and `knowledge` folders beside them, `_bmad/skf/config.yaml` keeps the estate's values, and the two tests that guard mason's scripts pass
**And** no package but `bmad-method` and `bmad-module-skill-forge` moves in the lock, the one package added is `uv` in `pyforge-ci`, Skill Forge 12.0.0's own validators accept every station skill, no file under `.claude/skills/skf-*` is hand-edited, and `spec-surface-check`, `detectors-ci` and the full local `pr-preflight` pass

- **AC1 — Both declarations carry the new floor and the cap.** Expected: exit 0.

  ```bash
  python3 -c "import tomllib,sys; f=tomllib.load(open('pixi.toml','rb'))['feature']; a=f['pyforge-guild']['target']['linux-64']['dependencies']['bmad-module-skill-forge']; b=f['local-recipes']['target']['linux-64']['dependencies']['bmad-module-skill-forge']; sys.exit(0 if a==b=='>=12.0.0,<13' else 1)"
  ```

- **AC2 — The pin policy accepts the move, statically and against the base.** Expected: both exit 0; the second exits 1 with `moved-hold` while the row still reads `never-move`.

  ```bash
  pixi run --frozen -e pyforge-guild python scripts/pin_policy_check.py --check
  ```

  ```bash
  pixi run --frozen -e pyforge-guild python scripts/pin_policy_check.py --diff "$(git merge-base refs/remotes/origin/main HEAD)"
  ```

- **AC3 — Per environment and platform, the lock moves only the two BMAD packages and adds only `uv` to `pyforge-ci`.** Expected: exit 0 (Story 100.9's AC3, and its red form). Every record of `bmad-module-skill-forge` is 12.0.0.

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

- **AC4 — The module reads 12.0.0.** Expected: exit 0 after the operator's apply; exit 1 before it.

  ```bash
  python3 -c "import yaml,sys,pathlib; m=yaml.safe_load(open('_bmad/_config/skf-manifest.yaml')); v=pathlib.Path('_bmad/skf/VERSION').read_text().strip(); sys.exit(0 if str(m.get('version'))=='12.0.0' and v=='12.0.0' else 1)"
  ```

- **AC5 — Every Skill Forge skill folder, and the `shared` and `knowledge` folders the skills' scripts load from beside them, equal the packaged source.** Expected: exit 0; and exit 1, naming `knowledge` and `shared`, while those two still hold the 2.x files (shown red in the Spec Change Log).

  ```bash
  python3 -c "import filecmp,pathlib,sys; src=pathlib.Path('.pixi/envs/pyforge-guild/lib/node_modules/bmad-module-skill-forge/src'); bad=[]
  def same(a,b):
      c=filecmp.dircmp(a,b,ignore=['__pycache__'])
      return not (c.left_only or c.right_only or c.diff_files or c.funny_files) and all(same(a/d,b/d) for d in c.common_dirs)
  root=pathlib.Path('.claude/skills')
  for d in sorted(list(root.glob('skf-*'))+[root/'knowledge',root/'shared']):
      if not (src/d.name).is_dir() or not same(d,src/d.name): bad.append(d.name)
  print(bad); sys.exit(1 if bad else 0)"
  ```

- **AC6 — Mason's scripts keep their behaviour on the 12.0.0 files.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_skf_provenance_gap_dispatch.py tests/scripts/test_skf_structural_diff.py -q
  ```

- **AC7 — The estate's module configuration survived.** Expected: exit 0.

  ```bash
  python3 -c "import subprocess,sys,yaml; base=subprocess.run(['git','merge-base','refs/remotes/origin/main','HEAD'],capture_output=True,text=True).stdout.strip(); old=yaml.safe_load(subprocess.run(['git','show',base+':_bmad/skf/config.yaml'],capture_output=True,text=True).stdout); new=yaml.safe_load(open('_bmad/skf/config.yaml')); lost={k:v for k,v in old.items() if new.get(k)!=v}; print(lost); sys.exit(1 if lost else 0)"
  ```

- **AC8 — No governed path is left unreconciled.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild spec-surface-check
  ```

- **AC9 — The repo-scope detectors pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild detectors-ci
  ```

- **AC10 — The full local gate passes.** Expected: exit 0.

  ```bash
  PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight
  ```

- **AC11 — Skill Forge 12.0.0's own validators accept every station skill.** Expected: exit 0. It runs the validators of the installed module tree, `_bmad/skf/shared/scripts/`. The stations' meta-tests run the copy beside the skills, `.claude/skills/shared/scripts/`, which AC5 holds equal to the package.

  ```bash
  python3 -c "import subprocess,sys,json,pathlib
  py='.pixi/envs/pyforge-guild/bin/python'; v=pathlib.Path('_bmad/skf/shared/scripts'); bad=[]
  for d in sorted(pathlib.Path('.claude/skills').glob('pyforge-*')):
      pkg=(d/'active').resolve()/d.name
      f=subprocess.run([py,str(v/'skf-validate-frontmatter.py'),str(pkg/'SKILL.md'),'--skill-dir-name',d.name],capture_output=True,text=True)
      o=subprocess.run([py,str(v/'skf-validate-output.py'),str(pkg),'--generated-by','create-skill'],capture_output=True,text=True)
      ok=f.returncode==0 and json.loads(f.stdout)['summary']['high']==0 and o.returncode==0 and json.loads(o.stdout)['summary']['by_severity']['high']==0
      if not ok: bad.append(d.name)
  n=len(list(pathlib.Path('.claude/skills').glob('pyforge-*'))); print(n,bad); sys.exit(0 if n==8 and not bad else 1)"
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward STEWRD-CAP-167, STEWRD-CAP-15 and STEWRD-CAP-16, each realized with no text change when this Story was written; STEWRD-CAP-15's intent was amended later the same day, by Story 100.12, because this Story's first apply showed its clause on the catalog pin to be untrue; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the second entry dated 2026-12-06, items (b) and (k).
- Rulings: the operator's words of 2026-12-06, "bmad-module-skill-forge (the 3 → 12 jump) happens now too", and, told what the first apply did and offered backing it out, "Finish Skill Forge 12". It lifts the hold of 2026-12-04 (the estate plan held 3.0.0 against 12.0.0 until the operator's review). The operator ruled the release, 12. The ceiling below 13 in the pin and the policy row was the session's choice of form when this Story was written; the operator ruled it later the same day: "Keep <13 (Recommended)".
- Epic: Epic 100, done; this Story joins it, and the ledger roll-up reopens and closes the epic key.
- Ledger key: `100-10-skill-forge-moves-to-12-0-0-with-the-core-through-the-same-apply`.
- Landing: branch `bmad-v7-addendum-2026-12-06`, the same PR as scribe Story 24.5 and steward Stories 100.8 and 100.9, label `maintenance`.
- Spec surface: each governed file this Story changes takes a `Surface reconcile` line on every Spec that governs it, and each such Spec a scoped stamp.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-12-06: minted on branch `bmad-v7-addendum-2026-12-06` on the operator's ruling "Finish Skill Forge 12". Status `ready-for-dev`; the ledger key reads `backlog`.
  - **What the first apply showed.** With the pin at v3.0.0, the operator's apply of core 6.12.4 changed 223 files, deleted 8 and added 36 under `.claude/skills/skf-*`. Three sampled `SKILL.md` blobs equal upstream's `v12.0.0` and `main`; at HEAD they equal `v3.0.0`. `_bmad/skf/**` changed in two files only: the module's own installer, run from the 3.0.0 package, put back the package's copies of two of mason's scripts.
  - **No estate edit is lost in the skills.** Three commits ever touched `.claude/skills/skf-*`: the provisioning of 2026-07-17 and the two core upgrades of 2026-09-06 and 2026-10-13. A trial three-way merge of HEAD's skills onto 12.0.0, with the 3.0.0 package as base, reported 56 conflicts in 72 differing files; they are version skew between what the installer fetched on 2026-10-13 and the 3.0.0 package (`skf-campaign` at HEAD still declares version 2.0.0), not edits.
  - **Already done.** Both declarations read `>=12.0.0,<13`; the policy row is a `cap` hold below 13; `pixi lock` moved one record, `bmad-module-skill-forge-3.0.0-h5585027_0` to `12.0.0-h5585027_0`, in five environments; the release catalog's `skf` entry names `v12.0.0`; the pre-flight exits 0. AC1, AC2 and AC3 exit 0.
  - **Waiting on the operator's second apply**, from a clean tree, with a new review-branch name: the first apply's branch still exists, and the session hook refuses an agent's delete of it.
- 2026-12-06: the operator's second apply (14:08 UTC; commit `6aa2525f0b`).
  - **The module.** The installer's argv carried `--pin skf=v12.0.0`. The module's own installer ran from the 12.0.0 package and exited 0; `_bmad/skf/config.yaml` was restored verbatim (1,683 bytes); the manifest and `_bmad/skf/VERSION` read 12.0.0.
  - **The skills.** The duty reported 15 of 16 skill folders equal to the packaged source and named `skf-campaign`. No installer writes that folder: the core installer follows the module's marketplace list, which omits it, and the module's own installer installs no IDE skills here (`ides: [other]`, the estate's choice). The folder still held the 2.0.0 files of the provisioning of 2026-07-17, 33 differences from the package. It is replaced whole by the packaged 12.0.0 folder; AC5 then reads 16 of 16.
  - **Mason's scripts.** Two of the three carried an estate edit against the 3.0.0 package: `shared/scripts/schemas/skill-brief.v1.json` (44 lines) and `shared/scripts/skf-provenance-gap-dispatch.py` (7 lines, the `retro-mirror` skip). `git merge-file`, with the 3.0.0 file as base and the 12.0.0 file as theirs, merged both without a conflict. `skf-structural-diff.py` carried none and is upstream's. AC6 exits 0 (12 passed).
  - **Green.** AC1 exit 0; AC2 exit 0 for both; AC3 exit 0; AC4 exit 0; AC5 exit 0; AC6 exit 0; AC7 exit 0 (no key of the module's configuration lost); AC8 exit 0 after the reconcile Story 100.9's log describes.
  - **Not done here, and said so.** The eight `pyforge-<station>` skills were built by Skill Forge 3.0.0 and are not rebuilt. Whether Skill Forge 12 reads their briefs and metadata is shown only as far as the stations' own meta-tests show it, in AC10.
  - Status `in-review` until the independent review.
- 2026-12-06: the independent review of Stories 100.9 and 100.10 at `9ee14cbe76`: fail. The session checked each finding before acting on it.
  - **The lock.** Story 100.9's log has the blocker: `pyforge-ci` gains `uv` on three platforms, because the 6.12.4 build of `bmad-method` requires it. AC3 here is that Story's per-environment form. The line above that says the Skill Forge record moved "in five environments" is also wrong: it moved in six (`bmad-suite-full`, `default`, `local-recipes`, `pyforge-foundry-full`, `pyforge-foundry-full-stack`, `pyforge-guild`).
  - **Why the pin did not hold is now shown, not inferred.** The Problem statement cited the manifest's `version: main`, `channel: next` and what upstream's default branch held in October. The cause is in the installer's code and the module's cache record, cited there now with the fetched commit; `gh api` compares that commit with `v12.0.0` as two commits ahead, both to `.github/workflows/`.
  - **A boundary written after the act.** The Never line's second sentence ("A folder no installer writes is replaced whole from the packaged source, never edited") was added in the commit that replaced `.claude/skills/skf-campaign`, after the duty's report named that folder. It is an amendment to the boundary, made to cover that one replacement, and is logged here as such.
  - **The line above on the station skills was wrong.** It said the stations' meta-tests show, in AC10, whether Skill Forge 12 reads the station skills. They do not: each `test_skf_domain_skill.py` runs the validators of the 2.x copy under `.claude/skills/shared/scripts/`. The session ran the 12.0.0 validators by hand over all eight station skills: frontmatter and output validation exit 0 with no high finding for each, the same verdict the 2.x copy and the 3.0.0 package give. AC11 is that check, and AC10's title no longer claims it. AC11 has no red form: it guards a state this Story did not have to repair.
  - **Found by that check, and older than this change:** all eight station briefs fail the brief validator's `target_version` rule, alike under 2.x, 3.0.0 and 12.0.0. Recorded as a deferral.
  - **`deferred:` read empty with items open.** Three deferrals are now in this spec's frontmatter and ingested to the tracked ledger: the apply cannot hold a custom module's pin; the stale `.claude/skills/shared/` copy; the station briefs.
  - **The ceiling is the session's.** The Binding now says the operator ruled the release and not the `<13` ceiling; the policy row says the same.
  - **Surface.** `_skf-learn/**`, which the module's installer wrote, is added to `surface:`.
- 2026-12-06: the independent re-check at `f6edf73890`: fail, one blocker, in the deferral the fix before it had written. The session checked each finding before acting on it.
  - **Blocker: the deferral on `.claude/skills/shared/` said the opposite of the tree.** It read "no 12.0.0 skill names the old folder", from a search for the literal path. Fifteen scripts in seven 12.0.0 skills resolve `shared/scripts` beside their own skill folder (`.claude/skills/skf-drop-skill/scripts/drop-roster.py:123`), which under `.claude/skills/` was the Skill Forge 2.x folder: 68 files against the package's 114, five helpers those scripts name absent, all six validators different. Upstream's own note says the module's installer puts `shared/` beside the skills of each IDE it serves (`_skf-learn/troubleshooting.md:14`); the estate's module configuration reads `ides: [other]`, so no installer writes it here. At the base commit five 3.0.0 scripts already resolved the same path, so the fault is older than this change, and this change widened it. The deferral's proposed fix, removing the folder, would have left those scripts with no helper at all.
  - **Fixed here, not deferred.** `.claude/skills/shared/` and `.claude/skills/knowledge/` are replaced whole from the packaged 12.0.0 source, under the same boundary as `skf-campaign` (a folder no installer writes is replaced whole, never edited): 79 files changed and 46 added, none removed. Neither folder ever carried an estate edit: `git log` gives them two commits, both installer runs, and mason Story 27.1's log says it left the copy under `.claude/skills/shared/` unpatched. So mason's two merged scripts stay under `_bmad/skf/shared/scripts/` alone, and the two copies differ in exactly those two files. No 12.0.0 skill was found to read `knowledge/` from beside the skills (the skills resolve it from `_bmad/skf/`); that folder is kept equal to the package and not removed.
  - **AC5 widened, shown red first.** It now compares `shared` and `knowledge` as well as the sixteen skill folders. Before the replacement it exited 1 and printed `['knowledge', 'shared']`; after it, 0.
  - **The stations' tests.** Nine meta-test files in seven stations run validators from the folder (atlas, doctor, herald, marshal, warden one each; mason and steward two each); scribe's does not. The earlier lines here that say "every station" and "eight" are wrong on that count. Each station's Skill Forge meta-tests, run in its own environment against the replaced folder, exit 0: atlas 17 passed, doctor 7, herald 17, marshal 9, mason 28, steward 15, warden 7, scribe 5. They now exercise the 12.0.0 validators, and AC11's note says so.
  - **What stays open** is the cause: no installer writes the two folders here, and the duty's skill-folder verification does not read them. The deferral is rewritten to say that (its id is unchanged).
  - **The pin deferral's citations.** `core/installer.js:1483` copies a pinned manifest entry into the pin map on update, and `external-manager.js:263` and `channel-plan.js:173` are a size check and a warning. `--pin` is parsed at `channel-plan.js:66-77`, and the one read that turns a pin into a ref is `channel-plan.js:119-120`, called from `external-manager.js:273`. The deferral and the catalog's comment now cite those. The conclusion is unchanged.
  - **A commit named wrongly.** The boundary sentence was added in `06a710be7b`; the folder was replaced three commits earlier, in `6aa2525f0b`. The entry above says "in the commit that replaced" it.
- 2026-12-06: the independent review's third pass, at `17b5e072b0`: pass. Its findings on this Story's records are applied: the Binding, the policy row, the knowledge base and the second Dream entry now say the operator ruled the ceiling below 13 ("Keep <13 (Recommended)", the same day); the commit count in the entry above is corrected; and `review_loop_iteration` reads 2, the two failed passes this log records.
- 2026-12-06: closed. The independent review passed this Story (the third pass); its findings and what each became are in the entries above. Status `done`; the ledger key reads `done`. The repo-scope detectors and the full local `pr-preflight` are read on the branch's head commit before the push.

## Criteria from v6 epics.md (Story 100.10)

As the operator whose apply of core 6.12.4 left Skill Forge's skills at 12.0.0 over a module at 3.0.0,
I want the pin, the lock, the module tree and the skills on one release,
So that the estate does not carry a module whose halves disagree, and the next apply cannot split them again unseen.

**Type:** chore • **Effort:** M • **Deps:** S-100.9 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-167 (a held package moves by the operator's ruling and is realized); STEWRD-CAP-15 and STEWRD-CAP-16 (the custom module's own installer and the re-apply of local edits), each realized with no text change; no AD moves • Dream 2026-12-06 (the second entry of that date)
**Flag:** none (a chore: a pin, its policy row and an installer run)
**Surface:** `pixi.toml`, `pixi.lock`, `docs/governance/pin-policy.yaml`, the release catalog `6.12.4.yaml`, every derived surface a detector names, every Spec memlog the baseline names and `scripts/.spec-surface-baseline.json`; `_bmad/skf/**`, `_bmad/_config/skf-manifest.yaml`, `.claude/skills/skf-*/**` and `_skf-learn/**` only under the operator's apply; `.claude/skills/shared/**` and `.claude/skills/knowledge/**`, which no installer writes here, replaced whole from the packaged source
**Spec:** `planning-artifacts/specs/spec-100-10-skill-forge-moves-to-12-0-0-with-the-core-through-the-same-apply.md`
**Given** the operator's first apply of core 6.12.4 left Skill Forge's skills at 12.0.0 and its module, pin and lock at 3.0.0, the pin policy holds the package as `never-move` until the operator reviews version 12, and the operator ruled on 2026-12-06 "Finish Skill Forge 12"
**When** both declarations read `>=12.0.0,<13`, the policy row becomes a `cap` hold with that ruling as its authority, the lock moves the package, the release catalog names `v12.0.0`, the operator runs the apply again from a clean tree, and mason's three scripts are carried onto the 12.0.0 files
**Then** the module manifest reads 12.0.0, every `.claude/skills/skf-*` folder equals the packaged 12.0.0 source, and so do the `shared` and `knowledge` folders beside them, `_bmad/skf/config.yaml` keeps the estate's values, and the two tests that guard mason's scripts pass
**And** no package but `bmad-method` and `bmad-module-skill-forge` moves in the lock, the one package added is `uv` in `pyforge-ci`, Skill Forge 12.0.0's own validators accept every station skill, no file under `.claude/skills/skf-*` is hand-edited, and `spec-surface-check`, `detectors-ci` and the full local `pr-preflight` pass
**Status:** done
