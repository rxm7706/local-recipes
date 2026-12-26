---
name: "an-epic-s-requirement-ids-must-not-have-the-form-prefix-req"
description: "Never give an epic's requirement line an id <PREFIX>-REQ-<n> unless the capability id map lists that prefix"
metadata:
  type: feedback
---

An epic's requirement ids must not have the form <PREFIX>-REQ-<n> or <PREFIX>-CAP-<n> unless <PREFIX> is in the capability id map. scripts/ad_citation_check.py reads every such token in the planning tree as a citation of the map and fails on an unknown prefix. A line's number stays the source's number; the middle letter keeps it out of the map's grammar.

Enforcement: detector — scripts/ad_citation_check.py
