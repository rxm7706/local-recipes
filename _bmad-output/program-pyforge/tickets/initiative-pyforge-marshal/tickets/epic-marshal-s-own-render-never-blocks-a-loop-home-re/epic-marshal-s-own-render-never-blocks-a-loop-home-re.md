---
type: epic
title: "Marshal's own render never blocks a loop-home refresh"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-133, MARSHL-REQ-156, MARSHL-REQ-5]
sources: []
companions: []
after: []
status: done
risk: low
---

# Marshal's own render never blocks a loop-home refresh

## Description

Minted 2026-10-25 from the station Dream's entry of the same date (the marshal home is dirty with marshal's own file),
at the operator's direction "fix / include / resolve the gaps identified autonomously". `marshal refresh` refused the
`pyforge-marshal` loop home (`MRS-REFRESH-003`) for one untracked `.mcp.json` that `marshal init` itself rendered from
the policy's `[mcp_servers.marshal]` (AD-43); bmad-loop's `worktree_clean` would refuse the same home. A fix under
MARSHL-CAP-133, MARSHL-CAP-1, MARSHL-CAP-14 and MARSHL-CAP-15, so no CAP is minted and no flag is added. It is a new epic because Epics 6, 15 and
18 are done and Epic 103 is a different concern.
**HARD boundaries:**
- The refresh probe stays as strict as it is (FR-134): untracked files still count.
- The home's `.mcp.json` is never deleted (preflight requires it), and the shared `info/exclude` is never used.
- The `.gitignore` region changes only through `marshal seed`, never by hand.

## Outcome

Minted 2026-10-25 from the station Dream's entry of the same date (the marshal home is dirty with marshal's own file), at the operator's direction "fix / include / resolve the gaps identified autonomously".

## Requirements

- MARSHL-CAP-133: automated fast-forward and push, with a clean-worktree safety check
- MARSHL-REQ-156 (FR-134): `refresh` shall fast-forward only and refuse on a dirty worktree ← MARSHL-CAP-133
- MARSHL-REQ-5 (FR-5): Marshal shall verify at initialization that the run can start ← MARSHL-CAP-1

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-133 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 104` (ledger key `epic-104`: done).
