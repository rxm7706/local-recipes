---
name: "prove-a-test-or-a-lint-step-is-network-independent-by-runnin"
description: "Prove a test network-independent by running it under unshare -rn; re-running it online proves nothing"
metadata:
  type: feedback
---

Prove a test or a lint step is network-independent by running it with no network, under unshare -rn (a new user and network namespace with no interfaces up); re-running it online proves nothing. A trap that matches one host name misses the others (github.com is not raw.githubusercontent.com).

**Why:** conda-smithy's lint made four network reads, not the two first stubbed, and a DNS failure on raw.githubusercontent.com failed a local pr-preflight on 2026-10-22; the conda-forge-expert skill now stubs all four (`.agents/skills/conda-forge-expert/SKILL.md`, the lint section).

**How to apply:** unshare -rn pixi run --frozen -e <env> python -m pytest <tests>; a red there names the read that is not stubbed.

Enforcement: prose — this record
