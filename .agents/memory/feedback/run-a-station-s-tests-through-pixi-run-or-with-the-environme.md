---
name: "run-a-station-s-tests-through-pixi-run-or-with-the-environme"
description: "Run tests through pixi run or with the env's bin first on PATH; its python alone leaves the env's CLIs unreachable"
metadata:
  type: feedback
---

Run a station's tests through pixi run, or with the environment's bin folder first on PATH: calling the environment's python directly leaves that bin folder off PATH, so a test that starts a CLI by name (deptry, for example) finds the system's copy or none, and fails for a reason the code did not cause.

**Why:** in the atlas live-data effort (2026-10-19) station tests that shell out to deptry failed this way when run with the environment's python alone, and the failure read as a repository bug.

**How to apply:** pixi run --frozen -e <env> python -m pytest ...; or export PATH=$PWD/.pixi/envs/<env>/bin:$PATH first. Related: a-pixi-env-runs-the-code-of-the-checkout-that-built-it.

Enforcement: prose — this record
