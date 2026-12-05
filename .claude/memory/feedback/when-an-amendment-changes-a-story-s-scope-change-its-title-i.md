---
name: "when-an-amendment-changes-a-story-s-scope-change-its-title-i"
description: "Retitle a story without re-keying it; its ledger key may keep the minted slug"
metadata:
  type: feedback
---

When an amendment changes a story's scope, change its title in the story spec, epics.md and the TEA matrix, and keep its ledger key. No detector ties a key to its title's slug: 85 of 2,147 keys already differ (steward 65-1 among them), and re-keying a merged row needs a fold's rekey map. Steward 117.50 was retitled 'Every pytest preflight lane is measured for test-level reuse' and kept the key 117-50-the-seven-heaviest-…; dispatch, landing and ledger promotion all worked. **How to apply:** say in the spec and the epics entry that the key keeps the slug of the title it was minted with.
