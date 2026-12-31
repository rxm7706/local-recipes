---
name: "to-move-the-workspace-pixi-run-pixi-exec-spec-pixi-new-pytho"
description: "Move pixi with scripts/bump_pixi_version.py, then run tasks under the new pixi"
supersedes: "feedback/move-pixi-with-bump-pixi-version-under-pixi-exec"
metadata:
  type: feedback
---

To move the workspace pixi, run pixi exec --spec pixi=<new> -- python scripts/bump_pixi_version.py <new>, then pixi lock under that pixi. Run tasks under the new pixi until the machine is updated. A full local preflight before a push is optional. This record supersedes feedback/move-pixi-with-bump-pixi-version-under-pixi-exec.

Enforcement: prose — this record
