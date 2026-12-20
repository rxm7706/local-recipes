---
name: "while-one-worktree-runs-pixi-lock-or-pixi-install-pixi-run-i"
description: "pixi run can wait silently while another worktree solves; after a few minutes call the env's own binaries"
metadata:
  type: feedback
---

While one worktree runs pixi lock or pixi install, pixi run in another worktree can wait silently for minutes on the shared package-cache lock, printing nothing.

**Why:** builder agents in the BMAD v7 move waited many minutes on a silent first pixi run, and one later wrote twice after a retry.

**How to apply:** a silent pixi run is waiting, not hung. After a few minutes, call the installed environment's binaries directly (.pixi/envs/<env>/bin first on PATH), or wait for the other solve to end; never start a second solve to get past it.

Enforcement: prose — this record
