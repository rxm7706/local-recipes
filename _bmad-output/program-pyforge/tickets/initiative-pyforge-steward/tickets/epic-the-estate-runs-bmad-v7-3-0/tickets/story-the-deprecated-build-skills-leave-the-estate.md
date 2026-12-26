---
id: 5
type: story
title: "the deprecated build skills leave the estate"
parent: epic-the-estate-runs-bmad-v7-3-0
covers: [STEWRD-CAP-211, STEWRD-REQ-78]
after: [2]
refined: false
hitl: false
risk: medium
---

# the deprecated build skills leave the estate

## Description

bmad-agent-dev and bmad-agent-dev leave the module set, skills-lock.json, every harness skill dir and _bmad/custom, though the v7.3.0 method module still ships them; the lock-derived pages regenerate and every live caller names bmad-agent-dev.

## Requirements

Verify: the module set, skills-lock.json and the .agents/.claude/.devin skill dirs hold no bmad-agent-dev or bmad-agent-dev; _bmad/custom holds neither override; no live caller reads a file of either skill; skill-lock-check, bmad-estate-check, bmad-override-check, llms-full-check and docs-currency-check exit 0; a full pr-preflight exits 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-runs-bmad-v7-3-0/epic-the-estate-runs-bmad-v7-3-0.md
