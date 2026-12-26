---
name: "an-epic-s-requirement-ids-must-not-have-the-form-prefix-req"
description: "Never give an epic's requirement line an id <PREFIX>-REQ-<n> unless the capability id map lists that prefix"
metadata:
  type: feedback
---

An epic's requirement ids must not have the form <PREFIX>-REQ-<n> or <PREFIX>-CAP-<n> unless <PREFIX> is in the capability id map. scripts/ad_citation_check.py reads every such token in the planning tree as a citation of the map and fails on an unknown prefix. On 2026-12-25 pyforge-pipeline-workbench's Run epics carried E01-REQ-06, TRIAL-REQ-04 and RUN-REQ-01: the sets had passed the ticket tool's status and trace, the spec linter and four readings, and the detector suite failed only after they were applied; 395 tokens in 95 files were renamed to E01-L06, TRIAL-R04 and RUN-R01. A line's number stays the source's number; the middle letter keeps it out of the map's grammar.

Enforcement: detector — scripts/ad_citation_check.py
