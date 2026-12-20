---
name: "after-a-host-reboot-run-a-short-checklist-before-trusting-an"
description: "After a host reboot, rebuild lost scratch, start scribe's Postgres and clear lint caches before trusting any red"
metadata:
  type: feedback
---

After a host reboot, run a short checklist before trusting any red: a reboot breaks several things a session relied on, and each reads as a code failure.

**Why:** on 2026-10-01 a kernel-update reboot killed a running marshal campaign and its dispatch session. Each of these cost a failed push or a wrong diagnosis on the first pass, and all of them recur on any reboot.

**How to apply:** (1) scratch kept under a tmpfs /tmp is gone; keep anything that must survive a reboot on disk. (2) Scribe's Postgres is down, so scribe's suite fails on a refused connection to 127.0.0.1:5433: run `pixi run --frozen -e pyforge-scribe-pg scribe-pg-up`. (3) Worktrees open at the crash can hold corrupt .mypy_cache and .ruff_cache folders under the station packages (ruff prints "Failed parse cache file", mypy an INTERNAL ERROR): delete those gitignored caches. (4) A dispatch killed mid-run leaves its work as wip checkpoint commits on its dispatch branch: review and finish that branch rather than re-dispatching from scratch. (5) A saved patch goes in a subfolder of a station's implementation-artifacts, never at its top level, where doctor's bmad-drift reads it as a stray file.

Enforcement: prose — this record
