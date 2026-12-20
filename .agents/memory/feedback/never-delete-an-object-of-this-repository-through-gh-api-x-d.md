---
name: "never-delete-an-object-of-this-repository-through-gh-api-x-d"
description: "Never delete a GitHub object of this repo (ruleset, release, secret, comment) through gh api; hand the operator it"
metadata:
  type: feedback
---

Never delete an object of this repository through gh api -X DELETE (a ruleset, a release, a secret, a comment, branch protection) from an agent session; hand the operator the command.

**Why:** the session hook judges deletions of refs only (protected-ref-deletion, unreachable-ref-deletion); every other DELETE on the repository goes through, and rulesets and secrets are the operator's guarantees.

**How to apply:** a merged branch's ref follows the ref rules and the-session-hook-refuses-git-push-origin-delete-branch-for-a; anything else, write the gh api command into the hand-back.

Enforcement: prose — this record
