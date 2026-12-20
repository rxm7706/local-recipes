---
type: epic
title: "The platform host boots without the optional engines it mounts (fix under unifying CAP-10)"
parent: initiative-pyforge-steward
covers: [CUTOVR-CAP-12, CUTOVR-CAP-13]
sources: []
companions: []
after: []
status: in-progress
risk: low
---

# The platform host boots without the optional engines it mounts (fix under unifying STEWRD-CAP-10)

## Description

Minted 2026-10-10 from the station Dream's two entries of that date (herald absent; host without Langflow) and the
operator's rulings "Yes, lazy import story" and "Host without langflow". The host loads herald (Story 19.1) and builds
Langflow's app (Story 11.1) unconditionally at import, so no env without both can start it. The laptop stack env,
`pyforge-foundry-full-stack`, also carries none of the host's Django packages. Both are defects of shipped capabilities:
`spec-pyforge-unifying-strategy` UNIFY-CAP-10 over the STEWRD-CAP-6 seam, and the layer env of `spec-python-foundry-cutover`
fnd:CUTOVR-CAP-12. So no CAP is minted. A new epic, because Epics 11 and 43 are `done`. Story 87.2's env half lands here rather
than in Epic 67 because it ships with the host half it proves. **HARD boundaries:**
- `src/platform/` never imports `pyforge.*` (pap:AD-2). Module names stay strings.
- Only a missing component is skipped. A broken one still stops the host.
- With herald and Langflow present, behaviour is unchanged.
- The image's `python-agent-platform` env and `platform-dev` do not change.
- No `postgresql` or `libpq` pin goes past 17, and no psycopg cap is lifted.
- Herald's code, specs and ledger are herald's. This epic writes only herald's `DW-herald-19-1` row.

**Re-planned 2026-10-10 (operator ruling, verbatim label "Via the sidecar (Recommended)").** "Mint a steward story:
mcp-host env gains pyforge-herald; the sidecar mounts herald's webhook ASGI; the host forwards
/stations/herald/api/v1/webhooks/* to MCP_HOST_SIDECAR_BASE_URL like MCP. 19.2's proof runs host + sidecar locally
(loopback). 87.1 stays (host never imports herald); 87.2's full-stack composition can be dropped." So:
- **Story 87.2 is retired** before dispatch. Its key is `blocked` and its text is history.
- **Story 87.3** (new) carries herald's webhook to the mcp-host sidecar, the Pattern B process that already runs mcp
  2.x beside the host (`spec-pyforge-steward` STEWRD-CAP-68 and STEWRD-CAP-69). It is a `feature` behind
  `pyforge.steward.herald_webhook_sidecar`.
- The second ruling, verbatim label "Yes, deferred row (Recommended)", records the trigger that would end the split
  as `DW-steward-87-3-1`: langflow-base and lfx accept `mcp >=2`.

The HARD boundaries above hold. The `mcp-host` env is a third env this epic may change; the image env and
`platform-dev` still do not change.

## Outcome

Minted 2026-10-10 from the station Dream's two entries of that date (herald absent; host without Langflow) and the operator's rulings "Yes, lazy import story" and "Host without langflow".

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 87` (ledger key `epic-87`: in-progress).
