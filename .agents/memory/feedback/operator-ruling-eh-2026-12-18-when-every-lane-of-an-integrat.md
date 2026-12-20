---
name: "operator-ruling-eh-2026-12-18-when-every-lane-of-an-integrat"
description: "Review an integration branch whose lanes were each reviewed with one reviewer reading only the merge glue"
metadata:
  type: feedback
---

Operator ruling (eh), 2026-12-18: when every lane of an integration branch had its own separate review and re-review, the whole-PR review is one reviewer limited to the merge glue: the merge commits (git show --remerge-diff), the lead's own commits, lanes merged without a review, and cross-cutting state (status marks, memlogs, stamps, gates). Lane content is not reviewed again. Why: a full re-review of a 2,000-file branch costs the most and repeats the lane reviews. How to apply: fold its findings and run one re-review only if it finds something; in the v7 completion it found three deferral rows the merge order had made obsolete.
