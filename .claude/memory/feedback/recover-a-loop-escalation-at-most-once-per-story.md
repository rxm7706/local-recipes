---
name: "recover-a-loop-escalation-at-most-once-per-story"
description: "Recover a bmad-loop escalation once per story; a failed --check --3way or a second escalation goes to the operator"
metadata:
  type: feedback
---

An agent recovers a bmad-loop escalation non-destructively and only once per story. When the restore patch will not apply, or the same story escalates again after one recovery, it stops and reports to the operator: a repeat escalation is a design problem a resume cannot fix, and falling through to a bare re-arm re-implements the story from scratch.

**Why:** operator ruling of 2026-08-09, for every station, after doctor Story 6-8's escalation, where the default re-arm would have discarded 1,197 lines of `factory.py`, its 1,197-line test suite and about 677K output tokens. The mechanics behind it (the destructive re-arm default, `--no-interactive` not being the safe flag, the patch diffed against current `main`) are in `.claude/memory/reference/bmad-loop-escalation-and-landing-traps.md`.

**How to apply:** (1) Preserve the attempt before touching anything: marshal's supervisor pushes the station branch at each stage boundary, but it tags engine refs as `preserve/` only while the flag `pyforge.marshal.preserve_refs` is on (off by default), so unless a tag already holds the story's tip, push the story branch and a `rescue/<slug>-<story>` tag. (2) Build the patch as `git diff origin/main...<story-HEAD>` and run `git apply --check --3way` on it. (3) Run `bmad-loop resolve <run> --story <key> --restore-patch <path> --no-interactive --resume` once. (4) On a failed check or a second escalation of that story, stop and report. On worktree-isolation runs the patch is evidence only (`docs/how-to/troubleshoot-bmad-agent-loops.md`, Step 2).
