---
name: "poll-for-an-argo-application-before-kubectl-wait"
description: "Refresh nebari-root and poll until an Argo Application exists before kubectl wait; waiting earlier fails NotFound"
metadata:
  type: feedback
---

`kubectl wait` on an Application Argo CD has not created yet fails at once with NotFound (nebari-root polls file:// every 3 minutes). Refresh nebari-root and poll for the Application's existence first. The rest of the attended NKP lessons are in docs/how-to/host-nebari.md § What the attended run looked like and § What the attended pack run looked like.

**Why:** 2026-10-31, steward Stories 118.2-118.5.

**How to apply:** Loop `kubectl get application <name>` until it exists, then wait on its operation.

**Source:** archive/.claude/memory/feedback/attended-nkp-pack-install-on-rootless-docker-kind-steward-st.md item (2)
