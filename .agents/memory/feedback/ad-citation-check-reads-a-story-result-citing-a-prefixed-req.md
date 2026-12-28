---
name: "ad-citation-check-reads-a-story-result-citing-a-prefixed-req"
description: "A Story result cites only a requirement id its own initiative defines"
metadata:
  type: feedback
---

ad_citation_check reads a Story result. Citing a prefixed REQ id that the result's initiative does not define is a new cap-citation finding, even when the id is only a planted test fixture. Reword the result to the form of the line. Do not add a row to scripts/.cap-citation-baseline.json. Measured 2026-12-28: doctor Story 92.1's result cited DOCTOR-REQ-83 and detectors-ci exited 1.

Enforcement: detector — scripts/ad_citation_check.py
