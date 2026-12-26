---
name: "before-a-set-of-ticket-or-document-edits-goes-to-review-its"
description: "Probe a planning set with the detector suite, not only the store's tools, before it goes to review"
metadata:
  type: feedback
---

Before a set of ticket or document edits goes to review, its trial on a copy runs the detector suite (detectors-ci, the citation detector at least) as well as the ticket tool's status and trace, the spec linter and the flag gate. On 2026-12-25 a 90-Story set passed every store tool and four independent readings, and then failed ad_citation_check after it was applied, because no probe and no reviewer had run a detector.

Enforcement: prose — the probe script of a planning set names every detector it runs
