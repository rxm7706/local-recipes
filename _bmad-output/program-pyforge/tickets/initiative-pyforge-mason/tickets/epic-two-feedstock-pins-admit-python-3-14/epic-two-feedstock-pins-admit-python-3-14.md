---
type: epic
title: "Two feedstock pins admit Python 3.14 (steward 43.5 hybrid decision)"
parent: initiative-pyforge-mason
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# Two feedstock pins admit Python 3.14 (steward 43.5 hybrid decision)

## Description

Minted 2026-09-02 from steward's `sprint-change-proposal-2026-09-02-red-team-high.md`
§ 7 amendment. The operator chose the hybrid interpreter option: raise the platform to
one interpreter (`3.14.*`) via feedstock work **and** keep `mcp-host` as MCP-SDK
isolation. Real solver probes (2026-09-02) found exactly two remaining blockers, both
upstream pins collapsed by `noarch` recipes. Both are maintainer-edit PRs on feedstocks
rxm7706 graduated; both run under `conda-forge-expert` (Rule 1) with a Rule 2 retro.
Steward **43.6** (the image flip) is gated on both. **Approved by the operator 2026-09-02** together with steward Epics 40–43.

## Outcome

Minted 2026-09-02 from steward's `sprint-change-proposal-2026-09-02-red-team-high.md` § 7 amendment.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 13` (ledger key `epic-13`: done).
