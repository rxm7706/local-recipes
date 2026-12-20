---
name: "baseline-ratchet-only-removes"
description: "After re-stamping a detector baseline, justify every added line against origin/main; a ratchet should only shrink"
metadata:
  type: feedback
---

A detector baseline is a ratchet: a re-stamp should only remove entries. Stamps such as `ad_citation_check.py --write-cap-baseline` write the current findings wholesale, so a finding the branch itself introduced is absorbed silently. After any re-stamp, every added line needs a justification.

**Why:** on 2026-09-25 (PR #1605) the cap-citation baseline was re-stamped to clear one pre-existing finding, doctor's append-only memlog citing a bare `CAP-265`. The stamp also admitted a bare `CAP-137` that the same PR had just written into herald's PRD, and the check then reported no new issues. The earlier review pass compared the baseline's line count, which shrank, and missed the added line inside the shrink; a second-model review caught it.

**How to apply:** `git diff` the baseline file (`scripts/.cap-citation-baseline.json`, `scripts/.ad-citation-baseline.json`, `scripts/.spec-surface-baseline.json`) and list each added line. For each, `git show origin/main:<cited file> | grep <id>`: absent on main means the branch introduced it, so fix the finding and drop the line. Keep an added line only for an immutable source, such as an append-only memlog, and say so in the PR body.
