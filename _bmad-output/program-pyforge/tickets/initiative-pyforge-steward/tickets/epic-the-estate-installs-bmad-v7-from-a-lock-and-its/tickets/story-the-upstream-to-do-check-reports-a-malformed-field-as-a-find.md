---
id: 19
type: story
title: "the upstream to-do check reports a malformed field as a finding, and its rule covers an item either fix would clear"
parent: epic-the-estate-installs-bmad-v7-from-a-lock-and-its
covers: [STEWRD-CAP-167]
after: []
refined: false
hitl: false
risk: low
flag-exempt: detector-or-gate   # the upstream to-do check
---

# the upstream to-do check reports a malformed field as a finding, and its rule covers an item either fix would clear

## Description

The review of Story 164.18 passed with three minor findings. The check raises `TypeError` and exits 1 when `state`, `decided_by` or `target.kind` is a list, where a finding is reported and the check exits 1 with no traceback; exit 2 means the check could not run. Three of its findings (an `items` that is no list, an item that is no mapping, an item with no id) have no test. And the how-to's rule for `fix_kind` says nothing for an item that either a source fix or a feedstock fix would clear; one item, `refresh-langchainhub-packaging`, reads `source` where a feedstock fix alone would do.

## Requirements

Verify: a list in `state`, `decided_by` or `target.kind` gives a finding and exit 1, by a test that fails on the check as it stood; each of the three untested findings has a test that fails with the finding removed; the how-to states the rule the operator chose on 2026-12-24 for an item whose cap or dependency either fix would clear, and says that it gives no rule for a code fault a recipe could patch round; the item the review named that read `source` follows the rule; `upstream-todos-check` exits 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-installs-bmad-v7-from-a-lock-and-its/epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md
