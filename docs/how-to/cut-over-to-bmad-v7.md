---
sources:
  - scripts/bmad_v7_cutover.py
  - docs/governance/guild-roster.json
  - docs/governance/rulesets/protected-refs.json
  - scripts/pre_push_preflight.sh
  - scripts/bmad_setup.py
  - scripts/fresh_clone_proof.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/refresh.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/status.py
verified: 2026-12-23
---

# Cut over to BMAD v7, and the way back

The order around the one merge that brings the move to BMAD v7 into `main`, and the way back from it. This is the runbook of steward Story 165.9; STEWRD-CAP-199 is its capability. How each Story of the move was built and judged on the execution branch is [Build a Story on the BMAD v7 execution branch](build-a-story-on-the-bmad-v7-execution-branch.md); how BMAD moves after the cutover is [How to upgrade BMAD core](upgrade-bmad-core.md).

## Who does each step

Each step below names who does it. The operator's steps are:

- the tag `pre-bmad-v7` on `main` at the last v6 commit (operator ruling 2026-12-07 (at): '`pre-bmad-v7`, protected (Recommended)');
- the change to the repository's tag ruleset on GitHub;
- the copy of each Tier-3 folder;
- the merge of the execution pull request into `main`;
- every step in the primary checkout and in the eight loop homes under `~/.bmad-loops/`;
- B's re-pin, after the merge and on the operator's word (ruling (az), provisional).

No agent creates a tag, pushes to `main`, changes a repository setting, acts in the primary checkout, touches a loop home or writes to B. The lead session runs the checks on the branch's head and the trial of the way back, and reports each result to the operator.

Every command on this page runs from the repository root of the checkout it names. `scripts/bmad_v7_cutover.py` is on the execution branch and, after the merge, on `main`; the reverted tree no longer holds it. Run it from a worktree at the branch's head before the merge, or at the merge commit after it, and name the primary checkout with `--root`.

## 1. Check that every Dep reads done

**Lead session, read-only.** In a worktree at the head of `refs/heads/bmad-v7-execution-2026-12-11`:

```bash
pixi run -e pyforge-guild python scripts/bmad_v7_cutover.py deps
```

The check reads Story 165.9's own entry in steward's ticket tree: its `after` list (steward's Stories of Epics 164 and 165) and its `needs:` notes (marshal's Epic 139, doctor's Epic 83 and scribe's Epic 44 whole, and herald's Stories 74.1 to 74.5). It exits 0 when every Story they name reads `done`, and 1 naming each that does not. Two Stories run after the merge, each as its own Story, and the check names each with its gate instead of a finding (lead decision L1 of 2026-12-18):

- **marshal Story 139.24** is gated outside this repository on a released bmad-loop whose ticket mode marshal has verified against its harness range and which drives `bmad-agent-dev` (the un-park condition (1) of marshal's `core/status.py`, as marshal Story 141.3 leaves it). Grounds: the operator's direction of 2026-12-17, "i want to complete everything not blocked and merge it in", and ruling (cu), under which doctor's Story 83.12 closed on a written exemption naming Story 139.24.
- **herald Story 74.6** is its own run after the merge (operator ruling 2026-12-07 (av): 'Own run after the merge (Recommended)'). It is no Dep of Story 165.9.

On an exit 1 the merge waits. On an exit 2 the check could not read a ticket tree, or a Story the entry names is missing; read the reason it printed.

## 2. Tag the last v6 commit

**Operator, in the primary checkout.** Hold `main` still from here to the merge: no other pull request merges in between, so the tag is the merge's first parent.

```bash
git fetch origin main
git tag -a pre-bmad-v7 -m "main before the move to BMAD v7" origin/main
git push origin refs/tags/pre-bmad-v7
```

The pre-push hook (`scripts/pre_push_preflight.sh`) skips only a push of `preserve/` or `archive/` tags, so it runs the full `pr-preflight` before this push. The tag names a commit `main` already holds; the hook's one opt-out, `PYFORGE_PREFLIGHT_SKIP=1` with a `PYFORGE_PREFLIGHT_SKIP_REASON` that names the tag, is journaled in `.steward/preflight-skips.log` and is the operator's choice.

**Operator, on GitHub.** The tag joins `protected_refs` in `docs/governance/guild-roster.json` with the move, so the session hook refuses its deletion once the merge lands, and the tracked ruleset document, `docs/governance/rulesets/protected-refs.json`, names `refs/tags/pre-bmad-v7` in its `protected-refs-tags` ruleset. Apply that ruleset's change on GitHub once the tag is pushed. Until the merge lands, `main`'s copy of the document lacks the tag, so `pixi run -e pyforge-guild protected-refs-ruleset-check` on `main` names that one difference; from the merge on, it exits 0.

## 3. Copy each Tier-3 folder

**Operator.** Neither a clone nor a revert carries the gitignored Tier-3 folder of each station, `_bmad-output/projects/pyforge-<station>/implementation-artifacts/`: its run records, its deferred work and its feeds. Stop every loop run and dispatch first, so nothing writes there, then copy from a worktree at the branch's head:

```bash
pixi run -e pyforge-guild python scripts/bmad_v7_cutover.py copy --root <primary checkout>
```

The copy goes to `~/pyforge-tier3-copies/<today>/` (`--into` names another parent and `--date` another day's name), outside every checkout and every other git work tree, with a `MANIFEST.json` that holds each file's path, size and digest. The script verifies the copy against the source by file count and digest and exits 0 only when they match; it exits 1 naming each difference and 2 when it cannot run (a destination inside any git work tree among them, or a dated directory that already holds files). A second copy on the same day therefore exits 2 until you give it another `--date` (or another `--into`); nothing is written over an earlier copy. It writes nothing inside either checkout. Check it again at any time:

```bash
pixi run -e pyforge-guild python scripts/bmad_v7_cutover.py verify --copy ~/pyforge-tier3-copies/<date> --root <primary checkout>
```

For the way back, also copy the Skills CLI's global lock into the same dated directory, if it exists (§ *The Skills CLI's state outside the repository*). The loop homes keep their own state, and their procedure needs no copy.

## 4. Check the branch's head

**Lead session.** By ruling (p) this is the one Story of the move with the full gates. On the branch's head:

```bash
PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight
pixi run -e pyforge-guild detectors-ci
```

Both exit 0. `ticket-trace` and `spec-lint` stay advisory until each initiative's count reaches zero (operator ruling 2026-12-07 (au): 'After the merge; gates flip when clean (Recommended)'); run `pixi run -e pyforge-guild ticket-trace-check` and `pixi run -e pyforge-guild spec-lint-check` and count their findings in the record. Then run the fresh-clone proof of Story 165.12 from a worktree at the branch's head ([Work from a fresh clone](work-from-a-fresh-clone.md)), keeping its clone:

```bash
pixi run -e pyforge-guild python scripts/fresh_clone_proof.py --workdir ~/.cache/fresh-clone-proof --keep
```

In that clone run the full `pr-preflight` and `detectors-ci` again, and `pixi run -e pyforge-guild skill-lock-check`, the lock check of Story 164.1 with the layout rules of Story 164.9; each exits 0. The way back has been run on a scratch branch before the merge, and its record is § *The trial record* below.

## 5. The merge

**Operator.** Merge the execution pull request into `main`:

```bash
gh pr merge <number> --repo rxm7706/local-recipes --merge
```

Never `--squash`, `--rebase` or `--admin`. The merge's diff removes the dated freeze line that the notice on `main` added to `AGENTS.md` § Policy (ruling (r)), so planning on `main` is no longer frozen. Check that the merge's first parent is the tag:

```bash
git fetch origin main --tags
test "$(git rev-parse origin/main^1)" = "$(git rev-parse 'pre-bmad-v7^{commit}')" && echo "first parent is pre-bmad-v7"
```

From the merge, the way back holds only until the first v7 write on `main`: the first plan, ticket or memlog line written on the v7 store. After that write the way back would throw the write away, so the way forward is a fix, landed through a pull request like any other.

## 6. After the merge: the primary checkout, the worktrees and the loop homes

**Operator, in the primary checkout.** Bring `main` up to date, install the environments from the merged lock and run the estate's BMAD setup step, which writes setup's gitignored personal answers file and `_bmad/render/` from the tracked answers:

```bash
git switch main
git pull --ff-only origin main
pixi install --frozen -e pyforge-guild
pixi run -e pyforge-guild bmad-setup
```

Install every other environment you use the same way, one `pixi install --frozen -e <env>` each.

**Each open worktree.** A worktree cut before the merge holds v6 paths. One whose work is unfinished merges `origin/main` (never a rebase), lets `pixi run -e pyforge-guild v6-planning-path-check` name each v6 reference its own change adds, and lands through a pull request. One whose work has landed is removed with `scripts/worktree_sweep.py`, dry run first ([Manage worktrees with BMAD](manage-worktrees-with-bmad.md)). Worktrees of the execution branch have landed with the merge.

**Operator, the loop homes.** The eight loop homes under `~/.bmad-loops/` hold a 6.x `_bmad/` and are parked (marshal Story 139.7): nothing runs in them while `factory spin` is off. Bring each up to date with `marshal refresh`, as Story 139.7 defines it for a parked home: it fast-forwards the home's `loop/<slug>` branch to `main` and pushes it, and renders no policy.

```bash
pixi run -e pyforge-guild marshal refresh
```

A home with a dirty tree is refused by name; clean it and run the refresh again for that home (`--project <slug>`).

## 7. What follows the merge, each as its own run

None of these rides the execution pull request, and no step before the merge waits on any of them.

- **Herald's Story 74.6** refreshes the dossier, the decks and herald's pages from the converted store (ruling (av)).
- **Marshal's Story 139.24** retires the sprint feed once its gate opens (lead decision L1).
- **The seed reader on `main`**, then **B's re-pin**. Run `pixi run -e pyforge-steward frame-preflight` and `pixi run -e pyforge-guild memlog-fidelity-check` on `main`; when both pass, B re-pins to the merge on the operator's word (ruling (az), provisional). Nothing is written to B from this repository.
- **Each station's rewrite Epic** (rulings (am), (an) and (au)): converted history is rewritten until it passes v7's rules, station by station, on `main` through the v7 dispatch (STEWRD-CAP-200; steward's share is Epic 166).

## The way back

The way back holds only until the first v7 write on `main` after the merge (the first plan, ticket or memlog line written on the v7 store). After that write it would lose the write: the way forward is a fix.

1. **Revert the merge, by pull request.** On a branch cut from `origin/main`, `git revert -m 1 <merge commit>`, push it, open the pull request, and the operator merges it with `gh pr merge --merge`. Then `git diff --stat pre-bmad-v7 origin/main` is empty.
2. **Restore the Tier-3 copy (operator).** From a worktree at the merge commit, which still holds the script:

   ```bash
   pixi run -e pyforge-guild python scripts/bmad_v7_cutover.py restore --copy ~/pyforge-tier3-copies/<date> --root <primary checkout>
   ```

   It verifies the copy against its manifest first and restores nothing if they differ. It moves each live Tier-3 folder aside into `<copy>/displaced-<UTC time>/`, so anything written after the copy is kept beside it, puts the copy in its place and verifies the result by file count and digest.
3. **Install the environments again from the reverted lock (operator, in the primary checkout).** After `git pull --ff-only origin main`, run `pixi install --frozen -e <env>` for each environment in use, `pyforge-guild` first.
4. **Run each procedure below once (operator).** A revert restores only what git tracks; each of these lies outside it.

Run the procedure for the Skills CLI's state before step 3 above: the CLI comes with the v7 `bmad-method` package, which the reverted lock no longer installs. Copy conda-forge-expert's mapping caches out, and move out any untracked file that no ignore rule covers in a skill folder the revert turns into a link, before step 3's `git pull` too (§ *What is left under `.agents/skills/`*, step 2): the pull deletes the caches and aborts on the file.

### Setup's personal answers file

What: `_bmad/custom/config.user.toml`, which v7's setup writes from the tracked answers' user-scope keys, and which holds `core.active_initiative` once an initiative is chosen. It is gitignored in both trees, so a revert leaves it, and v6's config resolver still reads it, as its fourth layer.

1. Move it into the dated directory: `mv _bmad/custom/config.user.toml ~/pyforge-tier3-copies/<date>/displaced-config.user.toml`.
2. Done when `git status --porcelain --ignored -- _bmad/custom` names no `config.user.toml`. Going forward again, `bmad-setup` writes it anew.

### `_bmad/render/`

What: the render output v7's setup and its skills write under `_bmad/render/`, ignored in both trees. The v6 tree renders into the same folder when a v6 skill runs.

1. Move the folder into the dated directory: `mv _bmad/render ~/pyforge-tier3-copies/<date>/displaced-render`.
   <!-- governance-currency:ignore-start (the reverted v6 tree carries these two skills; the estate no longer does: steward Story 170.5) -->
2. Run one v6 skill that renders, `bmad-build` or `bmad-build-auto` (v6's other skills render nothing), which renders afresh.
   <!-- governance-currency:ignore-end -->
3. Done when every file under `_bmad/render/` is newer than the revert.

### What is left under `.agents/skills/`, `.claude/skills/` and `.devin/skills/`

What: after Story 164.9 every skill is a real folder under `.agents/skills/`, tracked, and `.claude/skills/` and `.devin/skills/` hold links to it. The revert puts the v6 tree back: real folders under `.claude/skills/`, the v6 links under `.agents/skills/`, no `.devin/skills/`, and the v6 ignore rules, under which `/.agents/` is ignored. What the move left there untracked or ignored stays, and under `.agents/` git no longer shows it, except in a folder the revert turns back into a link, such as `.agents/skills/conda-forge-expert/`: git deletes the ignored files in it, and an untracked file that no ignore rule covers makes `git pull --ff-only` abort with "Updating the following directories would lose untracked files in them" (nothing is lost).

1. List it: `git ls-files --others -- .agents/skills .claude/skills .devin/skills` and `git ls-files --others --ignored --exclude-standard -- .agents/skills .claude/skills .devin/skills`.
2. Move each path the lists name into `~/pyforge-tier3-copies/<date>/displaced-skills/`, keeping its path, and remove each folder the moves leave empty. Three kinds go back where v6 keeps them instead: conda-forge-expert's mapping caches, which the lists no longer name because step 3's `git pull` deleted them (copy the three ignored caches in `.agents/skills/conda-forge-expert/pypi_conda_mappings/`, `unified.json`, `by_pypi_name.json` and `by_conda_name.json`, into the dated directory before that pull, and put them in `.claude/skills/conda-forge-expert/pypi_conda_mappings/` after it; the folder's other files are tracked and the revert restores them); an export result, which goes to `.claude/skills/` under its own name (`export-skill-result-*.json`, which v6's ignore rules cover there) and not into `displaced-skills/`; and a machine-local tool's own folder or link (`caveman`), which its installer lays again. Before step 3's `git pull`, also move out any untracked file that no ignore rule covers, which `git ls-files --others --exclude-standard -- .agents/skills .claude/skills .devin/skills` names, if it lies in a folder the revert turns into a link: into `displaced-skills/`, keeping its path, or the pull aborts on it. If the pull has aborted, move the file and pull again.
3. Remove `.devin/skills/` if it is empty.
4. Done when both lists name only what the v6 tree's ignore rules expect (the mapping caches, `caveman`, an export result) and `git status --porcelain` is empty.

### The Skills CLI's state outside the repository

What: the Skills CLI keeps a global lock, `$XDG_STATE_HOME/skills/.skill-lock.json` when `XDG_STATE_HOME` is set and `~/.agents/.skill-lock.json` otherwise, and global skill folders such as `~/.agents/skills/`. The estate installs at project scope, so the move should leave no BMAD skill there; the npx cache (`~/.npm/_npx/`) may hold the v7 packages, and a bare `npx bmad-method` resolves to v7, so a v6 install names `bmad-method@6`.

1. Before the reverted lock is installed, while the merge commit's `pyforge-guild` environment still is, list the global skills with that environment's `node`: `DO_NOT_TRACK=1 .pixi/envs/pyforge-guild/bin/node .pixi/envs/pyforge-guild/lib/node_modules/bmad-method/node_modules/skills/bin/cli.mjs list -g`.
2. Remove each BMAD skill it names that the global lock copied before the merge (§ 3 of the order) does not list, with the same CLI's `remove <name> -g`; then put that copied lock back, if one was copied.
3. Done when the list names no BMAD skill the copied lock does not list.

### The eight loop homes

What: each home under `~/.bmad-loops/` is a worktree on its own `loop/<slug>` branch, fast-forwarded to the merge by `marshal refresh`. The revert is a commit after the merge, so each home fast-forwards to it.

1. After the revert is on `main`, run `pixi run -e pyforge-guild marshal refresh` from the primary checkout. The reverted tree's marshal is the v6 one: it fast-forwards each clean home, pushes its branch and renders its policy again. Its feed sync also rewrites each station's restored `sprint-status.yaml` from the v6 ledger, so a `verify --root` of the copy run after it names those files.
2. A dirty home is refused by name: clean it, then run the refresh for it with `--project <slug>`.
3. In a home where v7's setup ran, run the procedures for setup's personal answers file and for `_bmad/render/` there too.
4. Done when a second `pixi run -e pyforge-guild marshal refresh` reports each home 0 commits behind `origin/main`.

### B's re-pin

What: B (`rxm7706/python-foundry`) reads A at a pinned commit. B re-pins to the merge only after the seed reader passes on `main` and on the operator's word (ruling (az)), so before that there is nothing to undo.

1. If B was re-pinned to the merge or later, the operator sets B's pin of A back to the commit the tag names, `git rev-parse 'pre-bmad-v7^{commit}'`, by B's own re-pin procedure, in B.
2. Done when B's own checks pass against that pin. Nothing in this repository writes to B.

## The trial record

The way back is run before the merge, on a scratch branch, in real environments installed from the lock, with one real session that runs a v7 skill before the revert and a v6 skill after it. The lead session's trial fills this section; until it does, the merge waits.

<!-- trial-record:begin -- the lead session's trial of Story 165.9 fills this section -->

<!-- governance-currency:ignore-start (the dated trial record names the skill it ran in the v6 and v7.2 trees) -->

| What | Result |
|---|---|
| The tag's stand-in (the commit of `main` the trial merged into) | `d2eee843f3`, `origin/main` on 2026-12-18, tagged `pre-bmad-v7` in the trial's local bare origin and clone only |
| The trial's merge commit | `b243edd345`: `--no-ff` merge of the branch head `58ab8fe2ec`; first parent the stand-in, tree equal to the head's |
| The trial's revert commit | `0545209251` (`git revert -m 1`), merged into `main` by the pull request's stand-in `e57f851d8a` |
| `git diff --stat` against the stand-in after the revert | empty (0 bytes); `main`'s tree equals the stand-in's |
| The Tier-3 copy, and its restore | copy of the primary checkout's 8 folders (5,984 files) exit 0, `verify --root` exit 0; restore into the reverted clone exit 0 |
| `pixi install --frozen` of the reverted lock | default exit 0, `pyforge-guild` exit 0 (`bmad-method` 6.12.4); the merged lock's `pyforge-guild` exit 0 before |
| The v7 skill run before the revert, and the v6 skill run after it | `bmad-build` in `claude -p` (Haiku), both exit 0: v7 rendered after `bmad-setup` exit 0; v6 rendered afresh |
| Setup's personal answers file | moved to `displaced-config.user.toml`; the check names no `config.user.toml` |
| `_bmad/render/` | moved to `displaced-render`; the v6 skill wrote 15 files, all newer than the revert |
| What is left under `.agents/skills/`, `.claude/skills/` and `.devin/skills/` | both lists empty, no `.devin/skills/`, porcelain empty; the planted leftovers (a stray file, `caveman`, an export result) were handled in a scratch worktree of the clone, and the planted mapping caches were already gone after the revert's checkout, which led to the copy-out-before-pull correction |
| The Skills CLI's state outside the repository | `list -g` before the reinstall: no global skills, no global lock to copy; nothing removed |
| The eight loop homes | one scratch home: refreshed to the merge, exit 0; from the reverted tree 2 behind, fast-forwarded, exit 0; second run 0 behind |
| B's re-pin | B's pin of A is `9e9f685482` (PR #1344), before the stand-in; never re-pinned, nothing to undo, nothing written to B |

<!-- governance-currency:ignore-end -->

<!-- trial-record:end -->
