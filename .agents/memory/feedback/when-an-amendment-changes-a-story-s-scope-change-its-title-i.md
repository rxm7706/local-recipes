---
name: "when-an-amendment-changes-a-story-s-scope-change-its-title-i"
description: "Retitle a story without re-keying it; its entry id and plan file name may keep the minted slug"
metadata:
  type: feedback
---

When an amendment changes a story's scope, change its title in its entry of `tickets.toml`, in its story file when it has one and in its plan, regenerate the TEA matrix, and keep its entry id and the plan's file name. No detector ties a key or a plan's file name to its title's slug (a plan joins its entry through its `ticket:` id): 85 of 2,147 keys already differ (steward 65-1 among them), and re-keying a merged row needs a fold's rekey map. Steward 117.50 was retitled 'Every pytest preflight lane is measured for test-level reuse' and kept the key 117-50-the-seven-heaviest-…; dispatch, landing and ledger promotion all worked. **How to apply:** say in the plan and in the entry of `tickets.toml` that the plan's file name keeps the slug of the title it was minted with.
