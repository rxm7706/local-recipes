---
name: "ad-citation-check-py-reads-as-a-spine-only-an-initiative-s-d"
description: "Cite a Spec unit's own spine as <unit>:AD-n, headings included; a bare AD-n there is the station's"
metadata:
  type: feedback
---

ad_citation_check.py reads as a spine only an initiative's dated architecture-<project>-<date> folder and an ARCHITECTURE-SPINE.md in a companion folder the prefix table names. A Spec unit's spine kept in its own run folder inside the unit's folder is prose to the check: every bare AD-n in the unit's documents either fails as unresolvable or, for a number the station's spine also defines, resolves to the wrong decision without a finding. Write each decision <unit>:AD-n in the spine's headings and in every document that cites it, as steward's satellite sections do (canopy:AD-1). Seen 2026-12-24: 213 new findings on the pyforge-pipeline-workbench unit, none after 827 citations were qualified; bare AD-1 to AD-9 had raised no finding and were steward's by the check's reading.

Enforcement: detector — scripts/ad_citation_check.py
