---
name: "story-246-2-when-remaining-checks-narrow-scripts-ad-citation"
description: "A narrowed citation scan still judges bare AD and CAP on added lines, not every citation already in a touched file"
metadata:
  type: feedback
---

Story 246.2: when remaining checks narrow, scripts/ad_citation_check.py judges citations on lines the branch adds versus the merge-base. Prefixed CAP, bare AD-n and bare CAP-n stay in scope; a planted AD-99999 or CAP-99999 fails. Scanning only prefixed ids, or every citation already in a touched file, is the defect the independent review failed.

Enforcement: prose — A narrowed citation scan still judges bare AD and CAP on added lines, not every citation already in a touched file
