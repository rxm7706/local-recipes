---
name: "a-hook-or-a-check-that-tells-a-person-where-another-tool-s-v"
description: "A check that explains another tool's state prints that tool's own report, and a Spec states only what was measured"
metadata:
  type: feedback
---

A hook or a check that tells a person where another tool's value came from prints that tool's own listing; it does not work out which source the tool used. A Spec, a Dream or a docstring says of another tool only what was measured, with the version it was measured on.

**Why:** steward Story 171.1 (2026-12-23) took seven review rounds, six of them failed. Round after round a reviewer found one more input for which the commit-msg hook named the wrong source of a refused address, because no hook can know which source git used, and one more sentence about which git commands run a commit-msg hook that was false in a measured case, each written from a general rule. The first kind of finding stopped when the hook printed git config's own listing of the keys that set an email; the second once the texts said no more than was measured. Twice after that the author's own summary of those rounds, written from memory, miscounted them, and a reviewer with the reports in hand caught it both times.

**How to apply:** when a message must explain a refusal, show the tool's own output for the state in question and say what the check does not know. Before writing when another tool does a thing, run the cases on the installed version and write those, not the rule you expect. A summary of what reviews found is such a claim too: count from the reports, or do not count.

Enforcement: prose — the Story's reviewer
