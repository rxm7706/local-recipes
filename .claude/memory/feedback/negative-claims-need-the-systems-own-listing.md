---
name: "negative-claims-need-the-systems-own-listing"
description: "Prove \"X does not run Y\" with the system's own listing (detectors.py --list, pixi task list), never a grep"
metadata:
  type: feedback
---

Before writing "X does not run Y" into any document, prove it with the system's own enumeration: `python scripts/detectors.py --scope repo --list`, `pixi task list`, or `depends-on` in `pixi.toml`. A name grep or another agent's say-so is not proof.

**Why:** on 2026-09-26 (PR #1621) a survey said `governance-currency` ran in no lane, a grep of `scripts/detectors.py` agreed, and AGENTS.md was "corrected" to say so. It was false: `detectors.py` discovers `scripts/*_check.py` by glob, and `detectors-ci` and `pr-preflight` both ran it. Undoing it took another story.

**How to apply:** treat a negative claim as a hypothesis; find the mechanism that would include Y (a glob, a registry, `depends-on`) and run its listing.
