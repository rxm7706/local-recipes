---
sources:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md
  - scripts/deferred_work_intake.py
  - scripts/spec_surface_check.py
  - scripts/memlog.py
  - scripts/mint_story.py
  - scripts/mint_story_template.yaml
  - scripts/bmad_v7_fold.py
  - docs/governance/guild-roster.json
verified: 2027-01-01
---

# Keep one chain on a PyForge station

Use the one-chain workflow to keep a PyForge station at one Dream and one initiative, the folder that holds its Spec, PRD, spine and epics chain. Operators and coding agents (Claude, Cursor, Copilot, or any other tool) run the same sequence. The policy page is `CHAIN-STANDARD.md`, at `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md`; this guide is the operator path through it. Why the lock is minting, not a fold campaign, is in [`one-chain-lock-and-mop.md`](../explanation/one-chain-lock-and-mop.md).

## When to Use This

- Day-to-day work: append a dated section on the living station Dream and mint one CAP, one FR, and one Story.
- A still-open PR added an unexempted satellite `docs/dreams/<slug>.md`, or a Spec that its station's initiative ticket names but does not own, that you must rewrite before merge.
- Unexempted satellites already reached `main` and you need a mop PR for one station.
- Several stations are in flight at once and you need the parallel-work rules.
- Do not use this guide to reset a fold, un-archive a Dream, or flip an operator `blocked` ledger key.

:::note[Prerequisites]
A worktree cut from `origin/main` (prefer `pixi run -e pyforge-steward pyforge steward workspace start <slug>`; hand-cut the tree if the default dest is unwritable). Never commit on the shared checkout that already holds `main`. From the repo root, `pixi run -e pyforge-guild` is available. You know the station short name `<s>` and the project slug `pyforge-<s>`. You have read CHAIN-STANDARD §3 (lock sequence), §7 (fold checklist), and §9 (when a fold PR is allowed), plus the closed `fold_exemptions` list in [`docs/governance/guild-roster.json`](../governance/guild-roster.json). You will not hand-edit an archived `SPEC.md`, or a `status:` in a plan or a result file, which `tickets.py mark` writes.
:::

Dispatch of stories that already exist is a different job: [`driving-a-pyforge-station-backlog.md`](driving-a-pyforge-station-backlog.md).

## Steps

### 1. Read the station's Story status

A Story's status is the `status:` of its plan, or of its result file (`story-<slug>-result.md`) where it has no plan, under the station's initiative folder, `_bmad-output/program-pyforge/tickets/initiative-pyforge-<s>/`. Read it from the repo root, offline:

```bash
UV_OFFLINE=1 uv run _bmad/method/scripts/tickets.py status initiative-pyforge-<s>
```

`tickets.py mark` writes a status, and a `blocked` Story moves only on the operator's release; [Build a story on the BMAD v7 execution branch](build-a-story-on-the-bmad-v7-execution-branch.md) says who runs it and when. Never hand-edit a `status:` line.

On a mop, the re-key map (`rekey-<date>.md` in the initiative folder) lists each old key and its new one. If the map says `3-1-foo` became `1-1-foo`, a `done` Story is found again under the new key and stays `done`, not drop-plus-add.

### 2. Lock new work on the living chain

Day-to-day after the station is folded is CHAIN-STANDARD §3. Append; do not mint a second Dream file or a second Spec.

1. Add a dated `## YYYY-MM-DD` section to `docs/dreams/pyforge-<s>.md` (why). A dated section is a Dream seed.
2. Append the decision to the initiative's `.memlog.md` with `uv run scripts/memlog.py`, then change the initiative ticket's requirement lines through `bmad-agent-po`, which writes the decision to the memlog first. The new `CAP-n` lands as a `<PREFIX>-CAP-<n>` line of the initiative ticket, with its intent and success under the same id in the initiative's capabilities companion. Its row in `docs/foundry/capability-id-map.yaml`, whose `marker` field holds the capability's dated marker, comes from the fold script, which reads that line: `python scripts/bmad_v7_fold.py --root . --append-row <PREFIX>-CAP-<n>` (refused, writing nothing, for an id that has a row or no line). With `pyforge.steward.derived_registries` on, `--append-row` writes `docs/foundry/capability-id-map/<PREFIX>-CAP-<n>.yaml` and refreshes the assembled map so existing readers still see the new row. Until the row exists, `pyforge steward cutover plan --check` reports the capability `unmapped-capability`; its capability-ledger row then comes from `pyforge steward cutover plan --append`, which with the flag on writes `docs/foundry/capability-ledger/<PREFIX>-CAP-<n>.yaml` and refreshes the assembled ledger. Never edit an archived `SPEC.md` by hand, nor the map, but for the qualifier of step 6.
3. Re-derive the PRD so the new `FR-n` cites its source as `FR-n ← <PREFIX>-CAP-m`; `fr-without-cap` fails a cite with no prefix. Steps 3 and 4 of §3 may be recorded no-ops in the memlog; they are never silent skips.
4. Mint the Story through `tickets.py add` on its epic's folder, which adds its entry to the epic's `tickets.toml`. The files beside that entry take one slug: the story file, `story-<slug>.md`, which `tickets.py pull` writes, and the result file, `story-<slug>-result.md`, which a build writes and which holds the status. Do not invent a second spelling.
5. Build in the worktree. Open a PR to `rxm7706/local-recipes`. Land with `gh pr merge --merge`. Paths outside `recipes/` take the `maintenance` label.
6. A Story covers a capability when its `covers` names the capability, or names a requirement whose line in an initiative ticket names the capability after its arrow (`← <PREFIX>-CAP-<n>`). Once every covering Story is `done`, `pyforge steward cutover plan --check` reports a `ready` marker that says neither `not met` nor `operator act open` as `stale-ready-marker`. Read the capability's success clause; where it is met, move the marker with `python scripts/bmad_v7_fold.py --root . --ship <PREFIX>-CAP-<n>` (refused, writing nothing, while a covering Story is not `done`). With `pyforge.steward.derived_registries` on, `--ship` writes the marker on that capability's map file and on the assembled map. Where a clause is still unmet, write the qualifier by hand, in the same pull request, at the end of the row's `marker` and inside its parenthesis, in the form of CHAIN-STANDARD §4 with its open deferred-work row: `; not met: <clause>, DW-<id>`, or `; operator act open, DW-<id>`. `--ship` refuses a marker that says so; when that row closes, take the qualifier out by hand, then run `--ship`.

To mint a Story, or a batch, whose capability already exists, write one short YAML spec for each Story (`scripts/mint_story_template.yaml` lists the keys) and run `python scripts/mint_story.py <spec>...` (`UV_OFFLINE=1` offline). It refuses before it writes anything a spec with an undeclared cover, a forward wait, a `needs:` note that names no ticket or a ref other than the one its epic's next id gives; then it adds each entry with `tickets.py add`, appends one Dream entry for each station and runs `tickets.py status` and `trace` and doctor's forward-dependency source. It writes no status and never marks a ticket; `--dry-run` runs the checks alone.

`chain-sprawl-check` fails an unexempted new Dream or a Spec its station does not own. A small fix is not an exemption from this sequence (AGENTS.md Dream-first §5).

### 3. Rewrite a satellite still on a PR

If the PR adds `docs/dreams/<slug>.md`, or a Spec its station's initiative ticket names but does not own, and that file has no valid `fold-exemption:`, rewrite the work as a dated section on the owning station Dream plus a `CAP-n` on that station's initiative ticket, then drop the extra file. Keep a new file only when frontmatter `fold-exemption:` is one of the closed roster values: `different-owner`, `different-lifecycle`, `cross-station-seam`, `governance`. A fifth reason is a governance edit to `guild-roster.json`, not an ad-hoc string.

### 4. Mop unexempted satellites already on main

Open a fold PR only when unexempted satellites already reached `main`. One station, one PR, branch `fold/<s>`. The fold mops what leaked past the lock; it is not the weekly rhythm, and it does not reset the chain.

The checklist the operator does not rewrite lives in CHAIN-STANDARD §7. Carry these lessons from the 2026-09-17 folds into that checklist:

- An absorbed Spec stays archived byte for byte under its initiative's `archive-v6/specs/`, and **every live companion** it had (inventories, whitepapers, playbooks) stays in that initiative folder; only a retired one goes to `archive/`. Companions move only with a memlog line that names the new path.
- The re-key map is the list of old and new keys. Read each Story's status through it so `done` stays `done`.
- Re-point deferred-work `source_spec:` and `location:` through the map. Never re-ingest with `deferred_work_intake.py --fix`; that appends a duplicate row per fingerprint.
- Stamp surfaces scoped after `git add`, from a tree that holds only this fold: `python scripts/spec_surface_check.py --write-baseline --spec <s>/pyforge-<s>`. A bare `--write-baseline` is forbidden.
- Prove the head with a local `pixi run -e pyforge-guild detectors-ci` run. CI's Detectors sweep is the merge enforcement (steward Story 241.3): a finding or a detector that could not run fails the Detectors job. Dedicated blocking steps still re-run the sources earlier rulings named (`docs/how-to/run-and-understand-detectors.md` lists them). A green full `pr-preflight` and its `pyforge/preflight-full` receipt are optional local evidence.
- Leave `pixi.lock` (and usually `pixi.toml`) on doctor. Do not union them onto the station chain you are folding.
- Never flip an operator `blocked` key. Archived Dreams stay `archived`. Absorbed Specs stay archived. Station Dreams stay `specified`.

### 5. Serialize parallel station work

One agent, one worktree, one Story (or one fold). Parallel means two worktrees, not two writers on one tree. Prefer `pyforge steward workspace start <slug>` from `origin/main`; if that dest is unwritable, `git worktree add` a path you can write. The branch for a mop is `fold/<s>`.

Set `BMAD_ACTIVE_PROJECT=pyforge-<s>` on the invocation, never switch the active project from a parallel agent, and write the station's records under its initiative folder only. The active project is per-working-tree global state; a switch retargets every other writer.

Serialize writes to shared memlogs, `docs/governance/fr-baseline.json`, and `docs/foundry/capability-ledger.yaml`. WHILE `pyforge.doctor.parallel_planning` is on, a bookkeeping `(event)` line (`Surface reconcile` or `Story N.M landed`) appends through `scripts/memlog.py` to `story-<slug>-bookkeeping.md` named for the writing Story, so two branches that only append bookkeeping can merge without rewriting one memlog. A same-initiative write sits beside that Story; a co-governor write sits under the target initiative so that initiative's reader merges the line. Pass `--story` with the Story slug. WHILE the flag is off, those lines still append to the shared memlog. Decision lines stay on the shared memlog. Merge with `gh pr merge --merge`, one PR at a time. Wait for GitHub's mergeability bit if a sibling just landed.

### 6. Pin the guild environment

Run every detector and surface stamp as `pixi run -e pyforge-guild …` from the **repository root**. `uv run` from a package directory creates a stray `.venv` there. Use `-e cfe` only when the change needs Mason's recipe factory. When rendering BMAD skills, set `PYTHONPATH="$PWD/_bmad/scripts:$PYTHONPATH"`.

Station code is the station CLI (`pyforge <s> …`), not `import pyforge.<s>`. Scribe recall for a team decision or an active Spec is `pixi run -e pyforge-guild scribe recall "…" --mode planning`, and a team decision is captured with `pixi run -e pyforge-guild scribe capture`.

## What You Get

The station stays one living Dream and one initiative. New work is a dated section, a CAP, an FR that cites that CAP, and a Story minted through one slug. A satellite on a PR is rewritten or exempted from the roster list. A mop PR, when one is needed, is green on local `detectors-ci` with companions and deferred-work rows intact and with `blocked` rows untouched. Parallel agents do not retarget each other's BMAD writes.
