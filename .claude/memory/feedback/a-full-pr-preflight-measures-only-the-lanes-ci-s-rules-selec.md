---
name: "a-full-pr-preflight-measures-only-the-lanes-ci-s-rules-selec"
description: "To measure a lane the branch's diff does not fire, append an uncommitted comment to pixi.toml and run a full preflight"
metadata:
  type: feedback
---

A full pr-preflight measures only the lanes CI's rules select for the diff, so a budget or speed change that touches no lane's workflow cannot measure test-ci@cfe or platform-ci-local-test on its own branch. Append one comment line to pixi.toml in the working tree (never commit it): the selection reads dirty paths, every workflow except the site build and validation ones watches pixi.toml, and a full-scope run with -- --keep-going then journals 48 of 53 lanes with seconds and cpu_seconds. Restore the file with git checkout -- pixi.toml before any other edit, and name the run id wherever its values are used.

**Why:** steward Story 117.54 (2026-12-05) needed measured rows for three lanes; no journal held a green run of them, and the branch's own diff selected none of the heavy ones.

**How to apply:** run it as its own systemd-run --user unit with TMPDIR off tmpfs, keep the tree untouched until it ends, and record how many xdist workers each measured lane ran on, since that changes its seconds.
