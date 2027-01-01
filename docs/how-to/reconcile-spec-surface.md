---
sources:
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py
  - scripts/spec_surface_check.py
  - scripts/memlog.py
  - .agents/memory/feedback/spec-surface-check-py-s-write-baseline-reads-git-ls-files-so.md
verified: 2027-01-01
---

# How to Reconcile Spec Surface Drift

PyForge governs every tracked file under a Spec's *surface* (its manifest of files) or an explicit allowlist (`scripts/spec_surface_allowlist.txt`). The `spec-surface-check` detector enforces this by verifying that every change to a governed file is accompanied by a `Surface reconcile` line naming the owning Spec. Doctor's reader merges the initiative's `.memlog.md` with every `story-<slug>-bookkeeping.md` under that initiative, against the hashes stamped in `scripts/.spec-surface-baseline.json`. A Spec is keyed `<initiative>/<spec slug>`, the initiative by its short name (`doctor/pyforge-doctor`, `marshal/pyforge-core`, `guild/pyforge-charter`).

If you add, modify, or remove a governed file without the memlog moving, `spec-surface-check` reports a `drift` finding and `detectors-ci` fails. If a reconcile line for the Spec moved but none names the changed path, you get a `drift-presumed` warning instead.

WHILE `pyforge.doctor.narrowed_docs_checks` is on, `scripts/spec_surface_check.py --write-baseline` writes nothing and leaves the baseline untouched, and `spec-surface-check` does not FAIL a governed-file change: a later branch can pass `detectors-ci` without a stamp, and two branches that change different files under one Spec can merge without a stamp conflict. Coverage findings such as `ungoverned` still FAIL. WHILE the flag is off, or the flag cannot be read, the stamp still writes and unstamped drift still FAILs.

This guide explains how to safely reconcile that drift.

## Step 1: Identify the Governing Spec

When `spec-surface-check` fails, it prints exactly which spec governs the file and what to do:

```
[spec-surface] drift: fail -- doctor/pyforge-doctor: docs/MAP.md changed but no `Surface reconcile` line naming pyforge-doctor moved on _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md — reconcile it (with --accept docs/MAP.md the stamp appends that line), then --write-baseline --spec doctor/pyforge-doctor
```
In this example, the governing Spec is `pyforge-doctor`, folded into the `doctor` initiative; the spec key is `doctor/pyforge-doctor`, and its memlog is the initiative's.

## Step 2: Append a Memlog Event

You must explicitly document *why* the file changed by appending a `Surface reconcile` event. WHILE `pyforge.doctor.parallel_planning` is on, that bookkeeping line goes to `story-<slug>-bookkeeping.md` named for the writing Story; a same-initiative write sits beside that Story, and a co-governor write sits under the target initiative so a reader of that initiative's memlog merges the line. A reader of the initiative memlog merges those files with `.memlog.md`. Pass `--story` with the Story slug so the write lands on that Story's file. WHILE the flag is off, or cannot be read, the line still appends to the initiative's `.memlog.md`. The initiative memlog, since the move to BMAD v7, is the memlog of the initiative the Spec is folded into, in the program store (operator ruling 2026-12-07 (ak)); the line names the Spec's slug, bare, as `spec-<slug>` or as `<initiative>/<slug>`, and each changed path in full. Several Specs of one initiative share its memlog, so a line for one Spec does not move another's. Use the append-only `memlog.py` utility rather than editing the file by hand (it is atomic and never rewrites history; the one exception is a memlog with no frontmatter, which `memlog.py` refuses — append that one by hand in the same one-line shape).

```bash
python scripts/memlog.py append \
  --workspace _bmad-output/program-pyforge/tickets/initiative-pyforge-<station> \
  --story story-<slug> \
  --type event \
  --text "Surface reconcile <date> (<spec>): updated <file> to clarify X"
```

*Example:*
```bash
python scripts/memlog.py append \
  --workspace _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor \
  --story story-<slug> \
  --type event \
  --text "Surface reconcile 2026-09-19 (spec-pyforge-doctor): updated docs/MAP.md with new detector how-tos"
```

Name every changed path in the text — a reconcile line that moved without naming the path only downgrades the finding to `drift-presumed`. The other way is to leave the line to the stamp in Step 4: `--accept <path> --reason <why>` makes the stamp append a line of this form itself.

## Step 3: Stage New Files

The baseline stamper takes its *file list* from `git ls-files`, so a brand-new file must be staged before stamping or it is silently left out of the baseline. The *hashes* it stamps come from the working tree, so stamp only when the tree holds exactly the state you mean to bless.

```bash
git add <the files you added>
```

Stage the specific paths you changed rather than `git add .` — check first whether another session is working in the same checkout ([Detecting concurrent agent activity](detect-concurrent-agent-activity.md)).

## Step 4: Stamp the Baseline

Once the files are staged and the memlog is updated, stamp the new spec surface baseline. **You must scope the stamp to the specific spec that drifted.** WHILE `pyforge.doctor.narrowed_docs_checks` is on, this command exits 0 and writes nothing.

```bash
python scripts/spec_surface_check.py --write-baseline --spec <initiative>/<spec slug>
```

*Example:*
```bash
python scripts/spec_surface_check.py --write-baseline --spec doctor/pyforge-doctor
```

`--spec` is repeatable when several specs drifted. Run it with plain `python` from the `pyforge-guild` env — the script is a mutation-only residual; the read-only verdict lives in `pyforge.doctor.sources`.

A scoped stamp accepts a changed, added or removed path only when the Spec's contract moved since the baseline **and** one of its `Surface reconcile` lines names that path (Step 2). Any other differing path refuses the whole stamp: it exits 1, leaves the baseline untouched, and lists each path with the command that accepts it explicitly (`--accept PATH`, repeatable). Prefer fixing the memlog entry; use `--accept` only for a path you have checked yourself, with `--reason` saying why. When it stamps, the stamp appends one `Surface reconcile` line per Spec, naming each path that differs from the baseline entry, before it writes the baseline. WHILE `pyforge.doctor.parallel_planning` is on and this branch names one Story, that line goes to `story-<slug>-bookkeeping.md` named for that Story under the Spec's initiative; a reader of the initiative memlog merges those files. WHILE the flag is off, or this branch names no unique Story, the line still appends to the initiative's memlog. If a memlog cannot be written, nothing is written and the lines it already appended are removed again.

:::caution
**Never run a bare `--write-baseline` without `--spec`.** A bare stamp covers every spec in the repository, accepting all pending drift — including undocumented changes your colleagues are working on in parallel worktrees — as correct.
:::

A stamp is only valid until the next edit of any file in that spec's surface. If you touch a governed file again after stamping, repeat Steps 2–4.

## Step 5: Verify

Re-run the detector to ensure the drift is cleared:
```bash
pixi run -e pyforge-guild spec-surface-check
```
Read its exit code directly, never through a pipe: `0` is clean, `2` means a `fail` finding remains (this single-source run uses Doctor's own exit domain, not the `detectors` aggregator's — see [`judgement-vocabulary.md`](../reference/judgement-vocabulary.md) § *Severity and exit codes*). Commit the per-Story bookkeeping file (or the shared memlog when the flag is off), the baseline, and your change together.
