---
title: '100.8: The bmad-method pin is capped below 7 until the move to v7 lifts it'
type: chore
ticket: 8
created: '2026-12-06'
status: done
story: 100-8-the-bmad-method-pin-is-capped-below-7-until-the-move-to-v7-lifts-it
spec: spec-pyforge-steward
difficulty: 'low'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: true
surface:
  - 'pixi.toml'
  - 'docs/governance/pin-policy.yaml'
  - 'pixi.lock'
  - 'environment.yaml'
  - 'docs/reference/bmad-estate-llms-full.md'
  - 'docs/reference/library-llms-full.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/.memlog.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-unifying-strategy/.memlog.md'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-pyforge-core/.memlog.md'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-pyforge-marshal/.memlog.md'
  - 'scripts/.spec-surface-baseline.json'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-100-8-the-bmad-method-pin-is-capped-below-7-until-the-move-to-v7-lifts-it.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - docs/governance/pin-policy.yaml
  - scripts/pin_policy_lib.py
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** conda-forge publishes `bmad-method` 7.1.0 and 7.2.0. From 7.0 the package is a different program: an installer that fetches skills from git, with none of the 6.x installer's module trees. `pixi.toml` declares the package at two sites, both `>=6.12.2` with no ceiling. The pin policy holds it as `never-move` (operator ruling 2026-12-04), so the policy-driven refresh excludes it from `pixi upgrade`. Nothing else stops a solve from taking 7.x: a `pixi update` of the package, or a re-solve that drops the locked record, would install the v7 installer over a 6.x tree. The operator ordered the estate to v7 on 2026-12-06 and ruled the order of work: "Cap first: <7 now, lifted by upgrade PR".

**Approach:** Give both declarations a ceiling, `>=6.12.2,<7`. In the same change turn the policy row from `never-move` into a `cap` hold that carries the clause, the two features, the ruling as its authority and the move as its `until`: the policy's diff check reads any change to a `never-move` expression as `moved-hold`, and every held package, whatever its kind, stays excluded from `pixi upgrade`, so the refresh path behaves as before. Write the lock with the workspace's pinned pixi and prove no package moved. Regenerate `environment.yaml` and each derived surface a detector names. Nothing under `_bmad/` or `.claude/skills/` changes.

Ledger key: `100-8-the-bmad-method-pin-is-capped-below-7-until-the-move-to-v7-lifts-it`. Type / Effort / Deps: chore / S / —. Flag: none (a chore: a pin and its registry row).

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-167 (the pin policy declares every held package once, and a change is judged against it), realized with no text change; no AD moves.

## Boundaries & Constraints

**Always:**
- Change the declaration and its policy row in one commit, so no commit holds a cap the policy does not declare.
- Write `pixi.lock` only with the pixi version the workspace pins, and compare the lock's package records with the base before committing it.
- Regenerate `environment.yaml` with the real exporter, never by hand.
- Regenerate a derived catalog with its own generator, never by hand.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never run `pixi add`, `pixi update` or `pixi upgrade` here.
- Never run a BMAD install, `bmad setup` or a migration, and never change a file under `_bmad/` or `.claude/skills/`.
- Never lower the floor or touch another package's declaration.
- Never do the move to v7 here: it is a later change, and it lifts this cap.

## Acceptance Criteria

**Given** conda-forge publishes `bmad-method` 7.x, `pixi.toml` floors the package at two sites with no ceiling, the pin policy holds it as `never-move` (operator ruling 2026-12-04), which keeps a library refresh from moving it and nothing else, and the operator ruled on 2026-12-06 "Cap first: <7 now, lifted by upgrade PR"
**When** both sites read `>=6.12.2,<7`, the policy row becomes a `cap` hold with that clause, its two features, the ruling as its authority and the move as its `until`, and the lock, `environment.yaml` and the derived catalogs are regenerated
**Then** `pin-policy-check` exits 0, and exits 1 (`moved-hold`) when the cap is added with the row left `never-move`; every environment still locks `bmad-method` 6.12.2 and no other package moves in the lock; `environment.yaml` carries the capped clause
**And** nothing under `_bmad/` or `.claude/skills/` changes, no BMAD install or setup runs, `bmad-estate-check`, `llms-full-check`, `spec-surface-check` and `detectors-ci` pass, and the full local `pr-preflight` exits 0

- **AC1 — Every declaration of the package carries the cap, and there are two.** Expected: exit 0; and exit 1 before the change (shown red in the Spec Change Log).

  ```bash
  python3 -c "import tomllib,sys; m=tomllib.load(open('pixi.toml','rb')); found=[]
  def walk(o,path):
      if isinstance(o,dict):
          for k,v in o.items():
              if k=='bmad-method' and path and path[-1].endswith('dependencies'): found.append(('.'.join(path),v))
              else: walk(v,path+[k])
  walk(m,[]); print(found); sys.exit(0 if len(found)==2 and all(v=='>=6.12.2,<7' for _,v in found) else 1)"
  ```

- **AC2 — The policy declares the cap, statically and against the base.** Expected: both exit 0; and the second exits 1 with `moved-hold` when the cap is added while the row still reads `never-move` (shown red in the Spec Change Log).

  ```bash
  pixi run --frozen -e pyforge-guild python scripts/pin_policy_check.py --check
  ```

  ```bash
  pixi run --frozen -e pyforge-guild python scripts/pin_policy_check.py --diff "$(git merge-base refs/remotes/origin/main HEAD)"
  ```

- **AC3 — The lock's package records are the base's: no package moved.** Expected: exit 0.

  ```bash
  python3 -c "import subprocess,sys,re; base=subprocess.run(['git','merge-base','refs/remotes/origin/main','HEAD'],capture_output=True,text=True).stdout.strip(); old=subprocess.run(['git','show',base+':pixi.lock'],capture_output=True,text=True).stdout; new=open('pixi.lock',encoding='utf-8').read(); urls=lambda t: sorted(re.findall(r'^\s*- (?:conda|pypi): (\S+)', t, re.M)); bm=sorted(set(u.rsplit('/',1)[1] for u in urls(new) if re.search(r'/bmad-method-\d', u))); print(bm); sys.exit(0 if urls(old)==urls(new) and bm and all(b.startswith('bmad-method-6.12.2-') for b in bm) else 1)"
  ```

- **AC4 — `environment.yaml` is the exporter's output and carries the capped clause.** Expected: exit 0.

  ```bash
  python3 -c "import subprocess,sys; out=subprocess.run(['pixi','project','export','conda-environment','-e','build'],capture_output=True,text=True); cur=open('environment.yaml',encoding='utf-8').read(); sys.exit(0 if out.returncode==0 and out.stdout==cur and '- bmad-method >=6.12.2,<7\n' in cur else 1)"
  ```

- **AC5 — The derived catalogs are current.** Expected: both exit 0.

  ```bash
  pixi run -e pyforge-guild bmad-estate-check
  ```

  ```bash
  pixi run -e pyforge-guild llms-full-check
  ```

- **AC6 — No installer-owned tree changed.** Expected: exit 0.

  ```bash
  git diff --quiet "$(git merge-base refs/remotes/origin/main HEAD)" -- _bmad .claude/skills
  ```

- **AC7 — No governed path is left unreconciled.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild spec-surface-check
  ```

- **AC8 — The repo-scope detectors pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild detectors-ci
  ```

- **AC9 — The full local gate passes.** Expected: exit 0.

  ```bash
  PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight
  ```

</intent-contract>

## Binding

- Capability: spec-pyforge-steward STEWRD-CAP-167, realized with no text change; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the two entries dated 2026-12-06: the seed whose part (1) is this cap, and the entry that records the operator's ruling, item (g).
- Rulings: the operator's words of 2026-12-06, "Cap first: <7 now, lifted by upgrade PR", and, of where it lands, "can we include the pin cap here - so that the next pr is all about execution / upgrading the fleet / repo ecosystem to v7". The row it replaces carries the ruling of 2026-12-04 that held the package at 6.12.2 against 7.2.0.
- Epic: Epic 100, done; this Story joins it (operator ruling of 2026-10-04), and the ledger roll-up reopens and closes the epic key.
- Ledger key: `100-8-the-bmad-method-pin-is-capped-below-7-until-the-move-to-v7-lifts-it`.
- Landing: branch `bmad-v7-addendum-2026-12-06`, the same PR as scribe Story 24.5, label `maintenance`.
- Spec surface: each governed file this Story changes takes a `Surface reconcile` line on every Spec that governs it, named by its full path, and each such Spec a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-12-06: minted on branch `bmad-v7-addendum-2026-12-06` from the station Dream's two entries of that date, on the operator's ruling "Cap first: <7 now, lifted by upgrade PR" and the request that the cap ride with the addendum's PR. Status `ready-for-dev`; the ledger key reads `backlog`.
- 2026-12-06: implemented on branch `bmad-v7-addendum-2026-12-06`, after the planning commit `f817830a08`.
  - **Red first.** AC1 exited 1 on the planning commit: both declarations read `>=6.12.2`. With the cap added and the policy row still `never-move`, AC2's diff check exited 1: "moved-hold: bmad-method @ python: never-move expression changed '>=6.12.2' -> '>=6.12.2,<7'", and the same for `local-recipes`.
  - **The change.** Both declarations read `>=6.12.2,<7`. The policy row is a `cap` hold (`cap: <7`, features `local-recipes` and `python`), with the ruling as its authority and the move as its `until`. `--render-command` still excludes the package from `pixi upgrade`, since every held package is excluded whatever its kind.
  - **The lock.** `pixi lock`, run with pixi 0.85.0, the version the workspace pins, answered "Lock-file was already up-to-date": the file did not change, so no package moved.
  - **Derived surfaces.** `environment.yaml` is the exporter's output and carries `- bmad-method >=6.12.2,<7`. `bmad-estate-check` exited 1 on the `pins` section until `scribe catalog bmad-estate --write` rendered the two rows; `llms-full-check` exited 0 without a change.
  - **Spec surface.** `spec-pyforge-steward` governs `docs/governance/pin-policy.yaml` and `pixi.toml`: one `Surface reconcile` line names them, and a scoped stamp moved three baseline entries (those two files and the memlog).
  - **AC3 corrected.** Its first form matched `bmad-method-test-architecture-enterprise` as well and exited 1; it now matches the package's own records only.
  - **Green.** AC1 exit 0; AC2 exit 0 for both commands; AC3 exit 0; AC4 exit 0; AC5 exit 0 for both; AC6 exit 0; AC7 exit 0. AC8 is read after the close-out, since the open Story leaves the roadmap page stale; AC9 is the last step before the push. Status `in-review` until the independent review.
- 2026-12-06: the independent review of commit `4729c1dabc` failed the Story on one blocker and sent it back to `in-progress`. It judged the cap itself correct: two declarations, the row's shape and feature names, the schema, the package still excluded from `pixi upgrade` with the same 40 held packages, `pixi.lock` byte-identical to the base (lock format 7 records no manifest hash or dependency spec, and `pixi run --locked` exits 0), all 15 environments at 6.12.2, STEWRD-CAP-167 covering a `cap` hold. Its findings, and what each became:
  - **Blocker: three governing Specs left unreconciled.** The baseline lists `pixi.toml` under four Specs and `environment.yaml` under two; only `spec-pyforge-steward` had a memlog line and a stamp. `spec-surface-check` read green through the overlap rule: one reconciled co-governor clears a shared path. `spec-pyforge-core`, `spec-pyforge-marshal` and `spec-pyforge-unifying-strategy` each gain one `Surface reconcile` line that names the full paths, and each takes a scoped stamp. The stamp of `spec-pyforge-unifying-strategy` also moves two entries that are not this Story's: `src/platform/tests/test_openfeature_file_flags.py` and `src/shared/packages/django-pyforge/src/django_pyforge/flags.py`, which steward Story 117.53 changed and narrated on that memlog on 2026-12-05 without a stamp. Both files are byte-identical to `origin/main` on this branch, so the stamp brings the baseline up to what `main` already reconciled.
  - **The library catalog.** `docs/reference/library-llms-full.md` named the old clause on both of its `bmad-method` entries; `llms-full-check` reads floors only, so it stayed green. Both entries now read `(>=6.12.2,<7)`. The page is governed by `spec-pyforge-steward` and `spec-pyforge-marshal`; their lines name it.
  - **The row's reason** keeps the pointer it had: a move inside 6.x still goes through `docs/how-to/upgrade-bmad-core.md` and the operator's `realize --yes`.
  - **One behaviour changes with the row's kind, and is accepted.** `moved-hold` fires for `never-move` rows only, so a raised floor inside 6.x no longer reds the policy's diff check. The package stays excluded from `pixi upgrade`, so only a hand edit can raise it, and that edit is a reviewed change.
  - **This spec's `surface:`** now lists the four memlogs and the library page; steward's Dream entry no longer calls the whole entry a seed.
- 2026-12-06: the same reviewer re-checked the fix commit `97d45e2857` and passed it with no blocker. Its own recompute over every baseline entry found no changed path that differs from a Spec's baseline and no memlog that differs from its stamped hash. It confirmed that the two entries absorbed on `spec-pyforge-unifying-strategy` are byte-identical to `origin/main` and were narrated there by Story 117.53, so nothing is laundered, and that the four memlog lines match the form the last four `pixi.toml` commits used. Its nit: this spec read `in-progress` on the commit handed to the re-check, where the ladder says `in-review`.
- 2026-12-06: status `done`, the last change before the PR: the ledger key is promoted through the worktree's own Tier-3 feed and `sprint-ledger-sync`, the roll-up closes the epic key again, the epics.md Status line reads done, and the station's TEA matrix lists the story. Review history: failed on `4729c1dabc`, passed on `97d45e2857`.

## Criteria from v6 epics.md (Story 100.8)

As the operator who ordered the estate to BMAD v7 and ruled that the cap comes first,
I want the `bmad-method` pin to carry a ceiling below 7, declared in the pin policy,
So that no solve outside the refresh path installs the v7 installer over a 6.x tree before the move is specified.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-steward STEWRD-CAP-167 (the pin policy declares the hold; realized with no text change); no AD moves • Dream 2026-12-06 (both entries of that date)
**Flag:** none (a chore: a pin and its registry row)
**Surface:** `pixi.toml` (two sites), `docs/governance/pin-policy.yaml`, `pixi.lock`, `environment.yaml`, `docs/reference/bmad-estate-llms-full.md` and any other derived surface a detector names, every Spec memlog the baseline names and `scripts/.spec-surface-baseline.json`
**Spec:** `planning-artifacts/specs/spec-100-8-the-bmad-method-pin-is-capped-below-7-until-the-move-to-v7-lifts-it.md`
**Given** conda-forge publishes `bmad-method` 7.x, `pixi.toml` floors the package at two sites with no ceiling, the pin policy holds it as `never-move` (operator ruling 2026-12-04), which keeps a library refresh from moving it and nothing else, and the operator ruled on 2026-12-06 "Cap first: <7 now, lifted by upgrade PR"
**When** both sites read `>=6.12.2,<7`, the policy row becomes a `cap` hold with that clause, its two features, the ruling as its authority and the move as its `until`, and the lock, `environment.yaml` and the derived catalogs are regenerated
**Then** `pin-policy-check` exits 0, and exits 1 (`moved-hold`) when the cap is added with the row left `never-move`; every environment still locks `bmad-method` 6.12.2 and no other package moves in the lock; `environment.yaml` carries the capped clause
**And** nothing under `_bmad/` or `.claude/skills/` changes, no BMAD install or setup runs, `bmad-estate-check`, `llms-full-check`, `spec-surface-check` and `detectors-ci` pass, and the full local `pr-preflight` exits 0
**Status:** done
