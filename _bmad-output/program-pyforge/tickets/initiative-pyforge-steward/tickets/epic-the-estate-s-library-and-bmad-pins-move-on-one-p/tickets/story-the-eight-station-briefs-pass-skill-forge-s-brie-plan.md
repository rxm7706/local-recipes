---
title: "100.11: The eight station briefs pass Skill Forge's brief validator and name the active version"
type: chore
ticket: 11
created: '2026-12-06'
status: done
story: 100-11-the-eight-station-briefs-pass-skill-forge-s-brief-validator-and-name-the-active-version
spec: spec-pyforge-steward
difficulty: 'low'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: true
surface:
  - '.claude/skills/pyforge-*/skill-brief.yaml'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_skf_domain_skills.py'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/deferred-work-ledger.md'
  - 'scripts/.spec-surface-baseline.json'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-100-11-the-eight-station-briefs-pass-skill-forge-s-brief-validator-and-name-the-active-version.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-s-library-and-bmad-pins-move-on-one-p/tickets/story-skill-forge-moves-to-12-0-0-with-the-core-throug-plan.md
  - docs/dreams/pyforge-steward.md
  - _bmad/skf/shared/scripts/skf-validate-brief-schema.py
  - _bmad/skf/shared/scripts/skf-write-skill-brief.py
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Each of the eight station briefs (`.claude/skills/pyforge-<station>/skill-brief.yaml`) reads `target_version: 0.1.0` beside a later `version`. Skill Forge's brief writer never emits that pair: when `target_version` is set it must equal `version` (`_bmad/skf/shared/scripts/skf-write-skill-brief.py:98-100`). Its validator enforces the same rule and exits 1 on all eight briefs, alike under the 2.x copy, the 3.0.0 package and the installed 12.0.0 module (`DW-steward-100-10-3`). `skf-create-skill` validates the brief when it loads it, so the next rebuild of a station skill halts there. Six briefs also carry a `version` behind their skill's active version (doctor's brief reads 0.1.5 and its active package 0.1.8).

**Approach:** In each brief, set `version` to the version of the skill's active package (the `version` in `active/<skill>/metadata.json`) and remove the `target_version` line. Touch no other line. The operator ruled this form: "Align to active (Recommended)".

Ledger key: `100-11-the-eight-station-briefs-pass-skill-forge-s-brief-validator-and-name-the-active-version`. Type / Effort / Deps: chore / S / S-100.10. Flag: none (a chore: two lines in each of eight briefs).

### Living CAP citations

- spec-pyforge-unifying-strategy:UNIFY-CAP-15 (every station teaches an agent its own work), realized with no text change; no AD moves.

## Boundaries & Constraints

**Always:**
- Read the active version from the skill's own `metadata.json`, never from memory or from `AGENTS.md`.
- Show the validator red on each brief before the edit and green after it.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never rebuild, recompile or re-export a station skill here, and never edit a `SKILL.md`, a `metadata.json` or a `provenance-map.json`.
- Never change a line of a brief other than `version` and `target_version`.
- Never edit a file under `.claude/skills/skf-*`, `.claude/skills/shared/` or `_bmad/skf/`.

## Acceptance Criteria

**Given** each of the eight station briefs reads `target_version: 0.1.0` beside a later `version`, Skill Forge's brief validator requires the two equal and exits 1 on each brief under the 2.x, 3.0.0 and 12.0.0 releases alike, `skf-create-skill` validates a brief when it loads it, six briefs carry a version behind their skill's active version, and the operator ruled on 2026-12-06 "Align to active (Recommended)"
**When** each brief's `version` is set to the version of its skill's active package and its `target_version` line is removed
**Then** the installed 12.0.0 brief validator exits 0 on each of the eight briefs, each brief's `version` equals the version in its active package's `metadata.json`, and no other line of any brief changes
**And** each station's Skill Forge meta-tests pass in the station's own environment, no station skill is rebuilt, `DW-steward-100-10-3` is closed with file:line evidence, and `spec-surface-check`, `detectors-ci` and the full local `pr-preflight` pass

- **AC1 — The installed brief validator accepts every station brief.** Expected: exit 0; exit 1 before the edit, naming all eight (shown red in the Spec Change Log).

  ```bash
  python3 -c "import subprocess,sys,pathlib
  py='.pixi/envs/pyforge-guild/bin/python'; v='_bmad/skf/shared/scripts/skf-validate-brief-schema.py'
  briefs=sorted(pathlib.Path('.claude/skills').glob('pyforge-*/skill-brief.yaml'))
  bad=[b.parent.name for b in briefs if subprocess.run([py,v,str(b)],capture_output=True).returncode!=0]
  print(len(briefs),bad); sys.exit(0 if len(briefs)==8 and not bad else 1)"
  ```

- **AC2 — Each brief names its skill's active version and sets no target.** Expected: exit 0.

  ```bash
  python3 -c "import json,sys,pathlib,yaml
  bad=[]
  for b in sorted(pathlib.Path('.claude/skills').glob('pyforge-*/skill-brief.yaml')):
      n=b.parent.name; d=yaml.safe_load(b.read_text(encoding='utf-8'))
      act=json.loads(((b.parent/'active').resolve()/n/'metadata.json').read_text(encoding='utf-8'))['version']
      if str(d.get('version'))!=str(act) or 'target_version' in d: bad.append((n,d.get('version'),act))
  print(bad); sys.exit(1 if bad else 0)"
  ```

- **AC3 — In each brief only the `version` line changed and only the `target_version` line went.** Expected: exit 0.

  ```bash
  python3 -c "import subprocess,sys,pathlib,re
  base=subprocess.run(['git','merge-base','refs/remotes/origin/main','HEAD'],capture_output=True,text=True).stdout.strip(); bad=[]
  for b in sorted(pathlib.Path('.claude/skills').glob('pyforge-*/skill-brief.yaml')):
      old=subprocess.run(['git','show',base+':'+str(b)],capture_output=True,text=True).stdout.splitlines()
      new=b.read_text(encoding='utf-8').splitlines()
      strip=lambda ls: [l for l in ls if not re.match(r'(version|target_version): ',l)]
      if strip(old)!=strip(new) or sum(l.startswith('version: ') for l in new)!=1 or any(l.startswith('target_version: ') for l in new): bad.append(b.parent.name)
  print(bad); sys.exit(1 if bad else 0)"
  ```

- **AC4 — Each station's Skill Forge meta-tests pass in its own environment.** Expected: exit 0.

  ```bash
  rc=0; for s in atlas doctor herald marshal mason scribe steward warden; do pixi run --frozen -e pyforge-$s python -m pytest $(ls src/shared/packages/pyforge-$s/tests/meta/test_skf_*.py src/shared/packages/pyforge-$s/tests/meta/test_persona_consults_cfe.py 2>/dev/null) -q -p no:cacheprovider || rc=1; done; exit $rc
  ```

- **AC4b — A test guards the state.** Expected: exit 0; exit 1 on the briefs as `origin/main` holds them (shown red in the Spec Change Log).

  ```bash
  pixi run --frozen -e pyforge-steward python -m pytest "src/shared/packages/pyforge-steward/tests/meta/test_skf_domain_skills.py::test_every_station_brief_passes_the_brief_validator_and_names_its_active_version" -q -p no:cacheprovider
  ```

- **AC5 — No governed path is left unreconciled.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild spec-surface-check
  ```

- **AC6 — The repo-scope detectors pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild detectors-ci
  ```

- **AC7 — The full local gate passes.** Expected: exit 0.

  ```bash
  PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-unifying-strategy:UNIFY-CAP-15, realized with no text change; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the third entry dated 2026-12-06.
- Rulings: the operator's words of 2026-12-06, shown the five deferrals of Stories 100.9 and 100.10: "how many of these should we solve here ... we dont want to leave broken windows", and, asked how many, "Solve all five here"; and, on the briefs, "Align to active (Recommended)".
- Epic: Epic 100, done; this Story joins it, and the ledger roll-up reopens and closes the epic key.
- Ledger key: `100-11-the-eight-station-briefs-pass-skill-forge-s-brief-validator-and-name-the-active-version`.
- Closes: `DW-steward-100-10-3`.
- Landing: branch `bmad-v7-addendum-2026-12-06`, the same PR as Stories 100.8 to 100.10, label `maintenance`.
- Spec surface: the eight briefs are governed by `spec-pyforge-unifying-strategy`; it takes a `Surface reconcile` line naming them and a scoped stamp.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-12-06: minted on branch `bmad-v7-addendum-2026-12-06` from the station Dream's third entry of that date. Status `ready-for-dev`; the ledger key reads `backlog`.
- 2026-12-06: implemented.
  - **Red first.** Before the edit AC1 exited 1 and named all eight briefs; AC2 exited 1 and named all eight too (two for the `target_version` line alone: atlas and scribe already carried their active version).
  - **The edit.** In each brief the `version` line is set from the active package's `metadata.json` and the `target_version` line is removed: atlas 0.1.1 (unchanged), doctor 0.1.5 to 0.1.8, herald 0.1.8 to 0.1.9, marshal 0.1.3 to 0.1.4, mason 0.1.1 to 0.1.2, scribe 0.1.3 (unchanged), steward 0.1.4 to 0.1.7, warden 0.1.1 to 0.1.2. Eight files, 6 lines added and 14 removed.
  - **Green.** AC1 exit 0 (8 briefs, none refused); AC2 exit 0; AC3 exit 0 (no other line of any brief changed); AC4 exit 0 (atlas 17 passed, doctor 7, herald 17, marshal 9, mason 28, scribe 5, steward 15, warden 7).
  - Status `in-review`. AC5 to AC7 are read after the reconcile of the whole change.
- 2026-12-06: a guard test, added after the ledger row's resolution was refused for naming no test. `test_every_station_brief_passes_the_brief_validator_and_names_its_active_version` (`src/shared/packages/pyforge-steward/tests/meta/test_skf_domain_skills.py`) runs the installed brief validator on each of the eight briefs and checks the version against the active package's `metadata.json`. Shown red: with the eight briefs checked out as the merge base holds them it exits 1 and names all eight; with this branch's briefs it exits 0. AC4b is that test. The briefs were restored from `HEAD` and are byte-identical to commit `10fbb39902`.
- 2026-12-06: closed. The independent review passed this Story (the third pass); its findings and what each became are in the entries above. Status `done`; the ledger key reads `done`. The repo-scope detectors and the full local `pr-preflight` are read on the branch's head commit before the push.
- 2026-12-06: the full local `pr-preflight` at `16c64739b5` passed every lane but `preflight-prove-rows`, which exited 2. The lane proves a `fixed` row at the commit that wrote its `fixed:` line, and this branch wrote the lines in record commits after the commits that fixed the code, so the lane read a record commit as the fix (`ba46c08744`) and could not judge the row. The operator, shown this, ruled "Already fixed (Recommended)": the row reads `already fixed`, naming the Story and its commit, and the by-hand fail-first run the how-to describes (`docs/how-to/run-a-deferral-burn-down.md`, step 2) is recorded here.
  - **`DW-steward-100-10-3`, by hand.** A scratch tree with the steward tests, `_bmad/skf/shared` and the eight station skill folders of the branch's head (`git archive`, outside the checkout), run in `pyforge-steward`. With the eight briefs as the parent of commit `10fbb39902` held them, `test_every_station_brief_passes_the_brief_validator_and_names_its_active_version` exits 1: the validator answers `"valid": false` for all eight. With the briefs of the branch's head: exit 0, 1 passed. In the lane the same node read "pytest exited 4": it ran at the record commit's tree, a state this run does not reproduce.

## Criteria from v6 epics.md (Story 100.11)

As the operator who will have each station skill rebuilt on Skill Forge 12,
I want every station brief to pass the brief validator and to carry the version its skill is at,
So that the next rebuild of a station skill does not halt on its own brief or build at an old version.

**Type:** chore • **Effort:** S • **Deps:** S-100.10 • **FR/AD:** spec-pyforge-unifying-strategy:UNIFY-CAP-15 (every station teaches an agent its own work), realized with no text change; no AD moves • Dream 2026-12-06 (the third entry of that date)
**Flag:** none (a chore: two lines in each of eight briefs)
**Surface:** the eight `.claude/skills/pyforge-<station>/skill-brief.yaml`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md`, the memlog of each Spec the baseline names and `scripts/.spec-surface-baseline.json`
**Spec:** `planning-artifacts/specs/spec-100-11-the-eight-station-briefs-pass-skill-forge-s-brief-validator-and-name-the-active-version.md`
**Given** each of the eight station briefs reads `target_version: 0.1.0` beside a later `version`, Skill Forge's brief validator requires the two equal and exits 1 on each brief under the 2.x, 3.0.0 and 12.0.0 releases alike, `skf-create-skill` validates a brief when it loads it, six briefs carry a version behind their skill's active version, and the operator ruled on 2026-12-06 "Align to active (Recommended)"
**When** each brief's `version` is set to the version of its skill's active package and its `target_version` line is removed
**Then** the installed 12.0.0 brief validator exits 0 on each of the eight briefs, each brief's `version` equals the version in its active package's `metadata.json`, and no other line of any brief changes
**And** each station's Skill Forge meta-tests pass in the station's own environment, no station skill is rebuilt, `DW-steward-100-10-3` is closed with file:line evidence, and `spec-surface-check`, `detectors-ci` and the full local `pr-preflight` pass
**Status:** done
