---
sources:
  - src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py
  - docs/governance/bmad-module-set.toml
  - scripts/skill_lock_check.py
  - scripts/bmad_setup.py
  - scripts/bmad_override_check.py
verified: 2026-12-24
---

# How to upgrade BMAD core

Use the `pyforge steward upgrade` duty to move this repository's BMAD skills to a new pinned ref, judge the move before it lands, and leave it as one diff you can review: the module set, the lock and the skill folders.

On BMAD v7 a move is a change of pinned refs. `docs/governance/bmad-module-set.toml` names each source the estate installs BMAD skills from, its ref (a release tag or a full commit, never a branch), the commit that ref resolved to and the skills taken from it; `skills-lock.json` is what the Skills CLI wrote when it installed the set. The duty changes the refs and installs them through the Skills CLI the locked `bmad-method` conda package carries.

## When to use this

- A new BMAD-METHOD release is tagged and you want to know what it would change here.
- You are ready to move the module set's rows to that release on a review branch.
- You want to restore the skill folders from the lock, or move them by the Skills CLI's update form, and have the result checked.
- A pin moved and you want to see every place that still names the old version.
- A move was applied and you need one verdict that it landed cleanly.

## When to skip this

- You want to refresh ordinary dependency pins. See [How to refresh the estate](refresh-the-estate.md).
- You only want to know which BMAD version and modules are installed. Read the generated `docs/reference/bmad-estate-llms-full.md`.
- You are moving the estate from BMAD v6 to v7, or back. The order around that merge and the way back from it are [Cut over to BMAD v7, and the way back](cut-over-to-bmad-v7.md).

:::caution
Do not move BMAD skills by editing `.agents/skills/`, the lock or the module set by hand: the lock check (`pixi run -e pyforge-guild skill-lock-check`) holds the three to each other and reds a hand edit. It also holds the scripts setup copies to `_bmad/<row name>/scripts/`, which agent sessions run, to the digest the apply recorded in the row: a file changed, added or removed there reds it. Skill Forge is a row like any other since steward Story 173.1 (`skf`, from its own repository): move it with `--source skf`.
:::

:::note
**Prerequisites.** Run from the repository root, with the `pyforge-guild` environment installed: the apply runs the Skills CLI inside its locked `bmad-method` package (`.pixi/envs/pyforge-guild/lib/node_modules/bmad-method/node_modules/skills/bin/cli.mjs`) with that environment's `node`. The pre-flight reads the target's own records, so it needs a checkout of the source repository at the target ref: pass one with `--target-tree DIR`, or let the duty fetch it with `git` into a temporary folder. A `--target-tree` that git shows to be a checkout at another commit than the target is refused; a folder that is no checkout of its own, or holds no such ref, is read as given.
:::

## Steps

### 1. Read the pre-flight report

```bash
pixi run -e pyforge-guild pyforge steward upgrade bmad-core --target <tag-or-commit>
```

Without `--apply` this is report-only and writes nothing. By default the rows that move are every row on `bmad-code-org/BMAD-METHOD`, which share one ref; `--source NAME` (repeatable) names others, one repository per move. A ref that is a branch name is refused, by the lock check's own rule.

```text
steward upgrade bmad-core — pre-flight (report-only)
target:  v7.3.0 (bmad-code-org/BMAD-METHOD)
rows:    core-tools v7.3.0, method v7.3.0, toolsmith v7.3.0, creative v7.3.0, founder v7.3.0

## Skills a target retired.toml renames or removes [0]
(none)

## Overrides that would stop rendering [0]
(none)

## Setup questions with no tracked answer [0]
(none)

## Migrations the target offers [0]
(none)

## Notes
(none)

apply:   nothing in this report stops it
```

- **Retired skills.** Each skill the estate installs that a target `retired.toml` renames or removes. The apply installs the successor in its place and removes the retired name.
- **Overrides.** Each key of a `_bmad/custom/<skill>.toml` the target skill's `customize.toml` would refuse, judged by v7's own rule (the installed `bmad` skill's `config_utils.py`). Fix each before the apply: an override that does not render stops every skill run.
- **Setup questions.** Each `[[bmod.config_questions]]` key the target asks that `docs/governance/bmad-setup-answers.toml` does not answer. Add the answer before the apply, so setup asks nothing.
- **Migrations.** Each `migration-<n>.toml` the target ships that the installed records do not hold. Read each: setup offers it.

Skills the target ships that no row names are listed under Notes; the apply installs only the names the module set lists. Add `--json` for a machine-readable report.

### 2. See where the pin fans out

```bash
pixi run -e pyforge-guild pyforge steward upgrade pin-fan-out --package bmad-method --from <X.Y.Z> --to <X.Y.Z>
```

This is report-only too. It lists every known pin site as `moved` or `not_moved`, the module set's BMAD-METHOD ref among them. `--package` is `bmad-method` or `bmad-loop`. A site marked `foreign` belongs to another station: steward reports it and never edits it, so its owner moves it.

### 3. Apply on a review branch

```bash
pixi run -e pyforge-guild pyforge steward upgrade bmad-core --target <tag-or-commit> --apply
```

The apply refuses, before any branch exists, a ref that is a branch name, a dirty tree, the `main` branch, and a pre-flight that names a question without an answer or an override that would stop rendering. Then it creates a review branch (`steward/bmad-core-upgrade-<target>`, or `--branch NAME`) and:

1. writes the moved rows' `ref` and skill names into the module set, every other line kept;
2. installs each row with the Skills CLI's add form, for the install ids the module set names (`claude-code`, `devin` and `universal`, one for each skill folder, and no other id), with `DO_NOT_TRACK=1` and stdin closed, and removes each retired name with its remove form;
3. writes each moved row's `commit` from the lock;
4. runs the estate's setup step (`scripts/bmad_setup.py`) with the tracked answers, and stops if it fails;
5. runs the override check (`scripts/bmad_override_check.py`), and stops on a render that halts;
6. writes into each row's `scripts_digest` the digest of the scripts setup laid for that module (`_bmad/<row name>/scripts/`), or takes the line away when setup lays none;
7. stages the skill folders, the lock and the module set, and runs the lock check with its layout rules, which stops it on any finding.

Two more forms take no `--target`, `--source` or `--target-tree`, and refuse each: `--apply --restore` restores the skill folders from the lock by the Skills CLI's frozen form, and `--apply --update` moves skills by its update form, which names no agent to the CLI (its `update` takes no `-a`). An update can move a skill to a ref no row of the module set names; the lock check then stops the apply and names the skill, so the module set is moved on purpose, never by the update.

The apply leaves the checkout on the review branch with the changes uncommitted. Review the diff, commit, and land it through a pull request like any other change. An apply whose installs change nothing beside the module set is reported as a refusal, not a success. `_bmad/custom/**` may change only by a rename the pre-flight named (setup moves the override to the new name, bytes kept); the scripts `docs/governance/bmad-estate-scripts.toml` lists keep their bytes. Any other change fails the apply and is named.

### 4. Prove it landed

```bash
pixi run -e pyforge-guild pyforge steward upgrade prove-landed --no-init
```

`prove-landed` (alias `verify`) gives one pass or fail verdict from four rows, in order:

1. `skill-lock-check`: the lock, the module set and the skill folders agree, and each module's laid scripts match the digest in its row (`scripts/skill_lock_check.py`, with its layout rules).
2. `bmad-override-check`: every override renders (`scripts/bmad_override_check.py`). A check that cannot run fails the row: with its exit code when it ends (on a tree where setup has not run, `_bmad/render/.gitignore` is missing and the check exits 2, so run `pixi run -e pyforge-guild bmad-setup` first), and with the reason when it cannot be launched or does not end within 300 seconds.
3. `ticket-store`: `tickets.py status` answers with no problem, for the program and for each initiative. The row names the folder of each problem.
4. Each loop home, by marshal's own answer: `marshal homes` lists the homes, and `marshal preflight <slug> --check` judges each one and writes nothing. A failed home's line carries marshal's finding codes. A home marshal passes with warnings passes the gate, and its line says so.

A home `marshal homes` reports parked (`home_state: parked`, while `factory spin` is off) is neither passed nor failed: nothing runs in it, its line is marked `[parked]`, and the report counts it (`homes:    0/0 clean, 8 parked`). The verdict passes when every other row passes. A desynced home, or a home in a state the gate does not read, fails by name.

By default it first runs `bmad-loop init` in each loop home marshal lists (with `--loops-home DIR`, only the listed homes under `DIR`) to refresh the hook relays. That is the duty's one write outside this repository. `--no-init` skips it and only asks marshal; an agent uses `--no-init` and leaves the relay refresh to the operator.

### 5. Reconcile what depends on the version

After the move lands, regenerate the BMAD estate page with `pixi run -e pyforge-guild scribe catalog bmad-estate --write`.

When the move also changed the `bmad-method` conda package, `recipes/bmad-suite/recipe.yaml` floors every suite member, and a floor moved by a reviewed edit reaches `pixi.toml` and `pixi.lock` with no estate-refresh journal naming it, so `estate reconcile` does not regenerate the recipe. Regenerate it from the lock, dry first:

```bash
pixi run -e cfe generate-bmad-suite -- --lock-diff "$(git merge-base refs/remotes/origin/main HEAD)" --dry-run
```

```bash
pixi run -e cfe generate-bmad-suite -- --lock-diff "$(git merge-base refs/remotes/origin/main HEAD)"
```

A member whose locked version differs from the merge base's lock moves to the version locked now (`[lock-move]`); a member that did not move keeps its floor, or rises to its own member recipe's version when that is higher; no registry is read. Do not follow such a move with the generator's plain mode: it reads upstream releases. In every mode a package that `docs/governance/pin-policy.yaml` holds is never raised above the higher of its suite floor and its locked version (`[held]`), and a pin policy or lock the generator cannot read stops it with its own message.

## How to tell it worked

| Exit | Meaning |
| --- | --- |
| `0` | The verb ran and reported ok: a report was printed, the apply finished with the lock check clean, or `prove-landed` passed. |
| `1` | The verb ran and reported not ok: the apply refused or stopped at a step, or a `prove-landed` gate failed. |
| `2` | A usage error. |
| `70` | An internal error. |

The move is done when the pre-flight for the new ref reports nothing that stops the apply, `skill-lock-check` exits `0` on the landed tree, `pin-fan-out` shows no `not_moved` site that steward owns, and `prove-landed` exits `0`.

## Tips

- No test runs the real Skills CLI, setup or the network: every program the tests' apply runs is a stand-in. The apply ran with all three on 2026-12-24 for the row `skf` at `v14.2.0` and exited 0 (steward Story 173.1). The sample in step 1 is the pre-flight run for this page at the installed ref, `v7.3.0`, against a stand-in target built from the installed skill folders; it reported nothing.
- To install a module the set does not hold yet, write its `[[source]]` row (with the commit its tag resolves to) and the answers its setup questions need, take its names off `docs/governance/estate-skills.toml`, commit, then run the pre-flight and the apply with `--source <row>`. A folder the module no longer ships is yours to remove in the same commit; the lock check names one that stays.
- In a clone whose BMAD setup never ran, run `pixi run -e pyforge-guild bmad-setup` before any of this, and before you write a new module's answers: setup refuses an answer no installed module asks for, and it writes the gitignored `_bmad/custom/config.user.toml`, which an apply that is the first to write it reports as a change of `_bmad/custom` and is not ok (both seen in a scratch clone, 2026-12-24).
- The duty never calls the BMAD project switch, and it writes no release catalog: the 6.x catalogs under `src/shared/packages/pyforge-steward/src/pyforge/steward/data/bmad_core_releases/` are archived: no steward code reads them, and one test of the conda-forge-expert skill still checks their renames.
- A configuration pin in `_bmad/custom/config.toml` must sit at setup's own key path. The same key at a second path makes skill rendering halt with "ambiguous config value".
