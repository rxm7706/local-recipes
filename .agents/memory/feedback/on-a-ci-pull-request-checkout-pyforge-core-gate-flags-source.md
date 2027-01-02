---
name: "on-a-ci-pull-request-checkout-pyforge-core-gate-flags-source"
description: "A CI pull-request gate switch read falls back to HEAD^1 when origin/main is absent"
metadata:
  type: feedback
hub: "ci-workflows"
---

On a CI pull-request checkout, pyforge.core.gate_flags.source_ref and pyforge.core.gate_switch.source_ref use GITHUB_BASE_SHA when that commit exists, else refs/remotes/origin/<GITHUB_BASE_REF>, else HEAD^1. Station-tests and lint-types jobs check out at fetch-depth 2 and do not set GITHUB_BASE_SHA, and a depth-2 clone has no origin/main. Prove the live skip once in git clone --depth 2 of the Story HEAD: source_ref must equal HEAD^1. A missing source still fail-opens.

Enforcement: prose — A CI pull-request gate switch read falls back to HEAD^1 when origin/main is absent
