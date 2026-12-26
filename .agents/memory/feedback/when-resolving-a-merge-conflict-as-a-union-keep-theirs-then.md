---
name: "when-resolving-a-merge-conflict-as-a-union-keep-theirs-then"
description: "Resolve union conflicts theirs-then-ours without de-duplication, then parse every resolved TOML/YAML"
metadata:
  type: feedback
---

When resolving a merge conflict as a union, keep theirs then ours with no de-duplication: a union that drops 'our' lines already present on their side silently deletes blank lines, a story's **Flag:** and **HARD boundaries:** lines and a TOML block's closing bracket (seen 2026-11-21 on steward tickets.toml and marshal-policy.toml). After any union, compare your own blocks with the pre-merge commit and parse every TOML/YAML file you resolved.
