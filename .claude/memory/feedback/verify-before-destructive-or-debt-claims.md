---
name: "verify-before-destructive-or-debt-claims"
description: "Before deleting flagged debt or forcing past a safety refusal, read the tool's own source; defer if not conclusive"
metadata:
  type: feedback
---

A debt list in a document, or a safety check's refusal, is a claim about the tree, not the tree. Before archiving, deleting or moving something flagged as debt, or before overriding a refusal with `--force` or `--abandon`, read the authoritative source: the code that classifies or protects it, and its git history.

**Why:** two cases on 2026-08-08. An inherited status document listed six of marshal's flat planning files as unsharded debt; `scripts/bmad_drift_check.py` classifies those very files as `tracked:living` and `tracked:plan`, maintained on purpose, so archiving them would have destroyed live documentation. And `marshal teardown pyforge-genesis` refused with 26 unreachable promotion keys; `git log --all --grep` traced them to commit `ce0224f2df` of 2026-07-25, before the genesis split. That was strong evidence the keys were stale, not proof, so the forced teardown was deferred.

**How to apply:** look for a purpose-built tool that already tracks the flagged item (a detector, a drift check's classification table, a docstring) before trusting a document's claim. Trace what a refusal protects in the tool's source and in git history, not only in its message. When the investigation is strong but not conclusive, do not force: defer the destructive step and hand over the evidence.
