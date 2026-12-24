---
name: "a-hook-or-a-check-that-tells-a-person-where-another-tool-s-v"
description: "A check that explains another tool's state prints that tool's own report, and a Spec states only what was measured"
metadata:
  type: feedback
---

A hook or a check that tells a person where another tool's value came from prints that tool's own listing; it does not work out which source the tool used. A Spec, a Dream or a docstring says of another tool only what was measured, with the version it was measured on.

**Why:** steward Story 171.1 (2026-12-23) took seven review rounds. Five failed on one input each for which the commit-msg hook named the wrong source of a refused address (a role's own key, an empty value, a value with marks, the environment holding what a key holds, GIT_CONFIG), because no hook can know which source git used. Three failed on a sentence about which git commands run a commit-msg hook, each written from a general rule and each false in a measured case. The rounds ended when the hook printed git config's own listing of the keys that set an email, and the texts said only that cherry-pick, revert, rebase, am and commit-tree can each make a commit without the hook.

**How to apply:** when a message must explain a refusal, show the tool's own output for the state in question and say what the check does not know. Before writing when another tool does a thing, run the cases on the installed version and write those, not the rule you expect.

Enforcement: prose — the Story's reviewer
