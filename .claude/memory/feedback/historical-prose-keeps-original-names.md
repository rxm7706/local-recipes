---
name: "historical-prose-keeps-original-names"
description: "On a rename or delete, repoint every live pointer but leave dated records naming the old artifact as written"
metadata:
  type: feedback
---

Deleting or renaming a file splits its references into two classes, treated oppositely. Live pointers are repointed: a Spec's `surface:`, `owner-dream:` or `covers-dreams:` line, a pixi task, an import, a workflow path filter, a deferred-work row's `source_spec:` or `location:`, a doc that tells a reader to run the thing. Dated records stay exactly as written: a done story's spec saying it added `X.yml`, a retro, a memlog line, a Realization-log entry. Rewriting them to name the successor makes the record say something that never happened.

**Why:** PR #1086 (2026-09-08) deleted three workflows that 20 files named; one was a live pointer (a Spec's `surface:`) and 19 were records of done stories. A repo-wide find-and-replace would have rewritten history in 19 places. The 2026-10-26 one-chain archive mop followed the same split, and CHAIN-STANDARD § 2 holds downward references as provenance only.

**How to apply:** grep the old name repo-wide and classify each hit; past tense about a done story is the tell. Repoint the live set, with a memlog line and a scoped stamp where a Spec governs the file. Say in the commit message that the historical references were left on purpose, and record what the successor replaced in its own header.
