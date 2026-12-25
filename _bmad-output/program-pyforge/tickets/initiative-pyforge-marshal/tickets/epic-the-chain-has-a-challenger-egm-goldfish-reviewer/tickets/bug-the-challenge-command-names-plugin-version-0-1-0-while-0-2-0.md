---
id: 20
type: bug
title: "the challenge command names plugin version 0.1.0 while 0.2.0 is installed"
parent: epic-the-chain-has-a-challenger-egm-goldfish-reviewer
covers: [MARSHL-CAP-298]
after: []
refined: false
hitl: false
risk: low
severity: P3
---

# the challenge command names plugin version 0.1.0 while 0.2.0 is installed

## Description

The challenge command names EGM plugin version 0.1.0. The plugin installed is 0.2.0, at the commit `.claude/settings.json` pins. A reader of a challenge run's record is told the wrong version.

## Reproduction

Read on branch `knowledge-packs` on 2026-12-25: `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/challenge.py` holds `EGM_PLUGIN_VERSION = "0.1.0"`. The EGM knowledge base, `.claude/docs/egm-knowledge-base.md`, describes the installed plugin as version string 0.2.0 at commit `b60338c` and records the constant as owed. Not run: no challenge run was started.

## Cause Hypothesis

The constant was written for the first plugin version and nothing holds it to the pinned commit.

## Acceptance Criteria

- **BUG-01 — Version named:** The challenge command shall name the version of the plugin at the pinned commit.
- **BUG-02 — Held by a test:** IF the constant and the pinned plugin's version differ, THEN a test of marshal's shall fail and name both.
- **BUG-03 — Regression tests:** WHEN the test suite runs, the new regression tests shall fail without the fix and pass with it.
- **BUG-04 — Snapshot:** The EGM snapshot shall no longer record the constant as owed.
- **BUG-05 — No-change proof:** IF the reproduction passes on current code, THEN the implementer shall record the proof in the result file without editing this ticket file.

Verify: a test holds the constant to the version of the pinned plugin, shown red first; the EGM knowledge base no longer records the constant as owed

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-the-chain-has-a-challenger-egm-goldfish-reviewer/epic-the-chain-has-a-challenger-egm-goldfish-reviewer.md
- dream — docs/dreams/pyforge-marshal.md, 2026-12-25

## Notes

- Dream: `docs/dreams/pyforge-marshal.md`, 2026-12-25. An update of the plugin itself is an estate change and no part of this fix.
