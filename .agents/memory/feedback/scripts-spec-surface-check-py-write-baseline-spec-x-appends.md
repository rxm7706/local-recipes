---
name: "scripts-spec-surface-check-py-write-baseline-spec-x-appends"
description: "A scoped stamp writes its own memlog reconcile line: never hand-append one; --accept your paths if its memlog is unmoved"
metadata:
  type: feedback
---

scripts/spec_surface_check.py --write-baseline --spec X appends its own '(event) Surface reconcile <date> (spec-surface stamp, X): <reason>. Paths: …' line to the initiative's .memlog.md, naming each path that differs from X's baseline; --reason sets its text. A line hand-appended first leaves two lines for one stamp. When X's memlog has not moved since its baseline, the stamp refuses even your own paths (exit 1, baseline untouched); pass --accept PATH for each, with --reason saying why.
**Why:** doctor Story 30.7 (pull request 60, 2026-12-28): a hand-appended line duplicated the stamp's own; marshal/pyforge-marshal refused pixi.toml, a task-description change, until --accept pixi.toml.
**How to apply:** stamp with --reason and read the appended line in git diff; on a refusal for a path that is yours, re-run with --accept.

Enforcement: detector — spec-surface-check
