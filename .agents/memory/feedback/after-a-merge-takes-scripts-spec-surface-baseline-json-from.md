---
name: "after-a-merge-takes-scripts-spec-surface-baseline-json-from"
description: "After taking origin/main's spec-surface baseline whole, restamp each Spec whose live Surface-reconcile SHA-1 moved"
metadata:
  type: feedback
---

After a merge takes scripts/.spec-surface-baseline.json from origin/main whole, restamp each Spec whose live Surface reconcile SHA-1 no longer matches the baseline memlog hash. spec-surface-check can still exit 0 on that stale hash because a moved contract downgrades file drift to a warning. Stamp scoped with --spec; never bare --write-baseline. The recorded hash is the SHA-1 of that Spec's Surface reconcile lines, never the whole .memlog.md.

Enforcement: detector — spec-surface-check
