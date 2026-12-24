---
name: "a-hook-or-a-check-that-tells-a-person-where-another-tool-s-v"
description: "A check that explains another tool's state prints that tool's own report, and a Spec states only what was measured"
metadata:
  type: feedback
---

A hook or a check that tells a person where another tool's value came from prints that tool's own listing; it does not work out which source the tool used. A Spec, a Dream or a docstring says of another tool only what was measured, with the version it was measured on.

**Why:** steward Story 171.1 (2026-12-23) took seven review rounds, six of them failed. In each of the first five a reviewer found an input for which the commit-msg hook named the wrong source of a refused address (a role's own key, a value with marks at its ends, a role's key that wins over user.email, an empty value), and two of those rounds failed on it: no hook can know which source git used. In four rounds a reviewer found a sentence about which git commands run a commit-msg hook that was false in a measured case, each written from a general rule; two rounds failed on it. After the fifth round the hook printed git config's own listing of the keys that set an email, and the texts said only that cherry-pick, revert, rebase, am and commit-tree can each make a commit without the hook. The sixth round found one case that listing missed (GIT_CONFIG set), and the seventh passed.

**How to apply:** when a message must explain a refusal, show the tool's own output for the state in question and say what the check does not know. Before writing when another tool does a thing, run the cases on the installed version and write those, not the rule you expect.

Enforcement: prose — the Story's reviewer
