---
type: epic
title: "The engines join as pluggable apps"
parent: initiative-pyforge-steward
covers: [PLTFRM-CAP-2, PLTFRM-CAP-3, PLTFRM-CAP-4]
sources: []
companions: []
after: []
status: done
risk: low
---

# The engines join as pluggable apps

## Description

**Spec binding.** `pap:PLTFRM-CAP-2`, `pap:PLTFRM-CAP-3`, `pap:PLTFRM-CAP-4` and the isolation/statelessness
constraints of `spec-pyforge-unifying-strategy` § Host platform. Pattern A per the plugin
dreams ([[langflow-django-plugin]],
[[db-gpt-django-plugin]]) is the default; a sidecar fallback requires a dated deviation in
the Dream first (pap:AD-14) and is selected through pap:AD-17's per-engine config switch, added
2026-08-21 after DB-GPT's Pattern-B deviation — see `sprint-change-proposal-2026-08-21.md`.
Langflow (11.1) is unaffected and stays on Pattern A.

## Outcome

Spec binding.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 11` (ledger key `epic-11`: done).
