---
name: "resolving-a-conflict-in-scripts-spec-surface-baseline-json-w"
description: "After resolving a baseline conflict by taking one side whole, re-stamp each Spec the other side stamped"
metadata:
  type: feedback
---

Resolving a conflict in `scripts/.spec-surface-baseline.json` with git checkout --theirs (or --ours) takes that side's whole file, so every scoped stamp the other side made, conflicted or not, is gone without a word.

**Why:** a merge of main took main's baseline whole and dropped the branch's unconflicted stamps; spec-surface then read the branch's reconciled Specs as drifted.

**How to apply:** after taking one side, re-stamp scoped each Spec the other side had stamped, then diff the baseline's changed keys against both parents and run spec-surface-check.

Enforcement: detector — spec-surface
