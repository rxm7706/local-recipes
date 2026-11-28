---
name: "widen-a-secret-pattern-only-with-negative-tests"
description: "Widen a secret pattern only with negative tests from the tree (hashes, PEM base64), then run keys audit --secrets"
metadata:
  type: feedback
---

A secret table widened by shape matches look-alikes: a 64-character mixed-case token pattern also matched npm sha512 integrity runs, SRI sha384 values and Django dev SECRET_KEY defaults; the base64 of '-----BEGIN' matched certificates; PEM base64 wrapped at 64 characters makes each line a 64-character run (about one in eight carries both cases). Border the pattern against `+`, `/` and `=` and after `sha256-`/`sha384-`/`sha512-`, exclude public PEM types by lookahead, keep a test key's base64 at 76 per line and wrap it at 64 on load, and run `pyforge steward keys audit --secrets` over the tree before landing.

**Why:** PR #2425 and PR #2444 (2026-11-27).

**How to apply:** Add each false positive found in the tree as a negative test case.

**Source:** archive/.claude/memory/feedback/traps-met-guarding-the-gitops-branch-before-any-cloud-run-20.md item (2), archive/.claude/memory/feedback/traps-met-making-the-guild-image-s-secret-scans-pass-and-run.md item (2)
