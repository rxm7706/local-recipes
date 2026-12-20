---
name: "cap-block-under-constraints-breaks-ad-citation"
description: "After a SPEC.md render, check each CAP definition sits inside ## Capabilities; one below it reads as undefined"
metadata:
  type: feedback
---

`scripts/ad_citation_check.py` collects a project's defined CAPs from its architecture spines and from the `## Capabilities` block of each `specs/*/SPEC.md`, and that block ends at the next `## ` heading. A CAP definition rendered below `## Constraints` is invisible to it, so every bare citation of that CAP anywhere in the project (brief, PRD, epics, story specs, memlog) reports "cites bare CAP-n, which this project does not define". The fix is the SPEC's section layout, not the citing files.

**Why:** steward CAP-169..173, minted 2026-10-21, sat below `## Constraints` until 2026-10-28 and showed 29 NEW `cap-citation` findings on a head whose CI was green; the pre-push preflight's `detectors-ci` lane refused the push on them.

**How to apply:** after any `bmad-spec` render that adds or moves CAPs, run `grep -n -E '^## |^- \*\*CAP-' SPEC.md` and confirm every CAP definition line sits between `## Capabilities` and the next `## ` heading, then run `pixi run -e pyforge-guild ad-citation-check` and read `[cap-citation]`. Move a misplaced block by re-rendering through `bmad-spec` with a memlog event, never by hand-editing SPEC.md.
