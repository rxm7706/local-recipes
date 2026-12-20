---
name: "open-landing-prs-proactively"
description: "Open the landing PR for finished, pushed loop-home work at once; do not ask each time (ruling D2)"
metadata:
  type: feedback
---

When a `bmad-loop` story finishes and its merge commit lands on `loop/pyforge-<station>`, open the landing PR into `main` at once: verify the remote state (`git push`, then `git log origin/main..origin/loop/pyforge-<station>`), then `gh pr create --repo rxm7706/local-recipes`.

**Why:** in the marshal Epic 2/3 run (2026-08-03) the question "open the landing PR?" was asked after nearly every story and answered yes every time; the confirmation was friction, not a decision.

**How to apply:** this covers landing PRs for finished, already pushed work. It does not extend to new decisions (which mode to ship, force-pushing a stale branch, unblocking a forward dependency before its landing is verified); those still get a check.
