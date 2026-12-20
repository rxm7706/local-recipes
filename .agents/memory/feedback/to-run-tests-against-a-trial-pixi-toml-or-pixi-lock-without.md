---
name: "to-run-tests-against-a-trial-pixi-toml-or-pixi-lock-without"
description: "To test a trial lock, copy only manifest and lock to scratch, symlink src/shared/packages, and baseline each red"
metadata:
  type: feedback
---

To run tests against a trial pixi.toml or pixi.lock without touching the repository, copy only `pixi.toml`, `pixi.lock`, `LICENSE.txt` and `scripts/load-env.sh` into a scratch folder on disk, and make src/shared/packages there a symlink to the real tree, never a copy.

**Why:** on 2026-12-03 a copied src/shared/packages gave nine false failures: the path packages install editable (the environment's _editable_impl_pyforge_*.pth files), so pyforge imported from the scratch copy while the tests ran against the repository, and tree-reading guards failed for a reason the lock did not cause.

**How to apply:** run a task as pixi run --manifest-path <scratch>/pixi.toml --frozen -e <env> with PIXI_PROJECT_ROOT set to the repository, put the scratch .pixi on disk, and baseline every red with the same command in the real environment on today's lock. For a solve question alone, a dry-run lock is enough (to-ask-whether-the-estate-can-take-a-package-version-its-loc).

Enforcement: prose — this record
