---
type: epic
title: "Every harness gets one contract from one neutral source (STEWRD-CAP-202 to STEWRD-CAP-207)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-202, STEWRD-CAP-203, STEWRD-CAP-204, STEWRD-CAP-205, STEWRD-CAP-206, STEWRD-CAP-207]
sources: []
companions: []
after: []
risk: high
---

# Every harness gets one contract from one neutral source (STEWRD-CAP-202 to STEWRD-CAP-207)

## Description

Minted 2026-12-19 from the station Dream's entry of that day ("Every rule an agent learns reaches every machine and every harness, and binds where it bites"), on the operator's rulings of that day: (ek), 'Adopt P1-P6 (Recommended)'; (el), 'Move to neutral path (Recommended)'; (eq), 'Switch it off (Recommended)'; and (er), 'Team rule + hook (Recommended)'. The 2026-12-19 audit found that two of the day's three coordination failures broke rules already written down, that session-hook denials reach three of seven harnesses, that only Cursor and Antigravity have a checked-in MCP configuration, that per-machine allowlists permit what AGENTS.md forbids, and that the guard, the MCP server and the command-line wrappers every harness uses live under `.claude/`. Steward owns the harness copies, the per-machine baseline, the hook wiring and the neutral layout; scribe's Epic 46 owns team memory, and doctor's Epic 86 owns the merge-bar checks. The effort lands on one integration branch, lanes inside it, as one pull request (ruling (en), 'One PR for everything').

**HARD boundaries:**
- No session edits `.claude/hooks/pre-shell.py`, the `session_denials` rows of `docs/governance/guild-roster.json`, a harness settings file or a hook-registration file: each such change is a patch with its tests, verified on a scratch clone, that the operator lands.
- No generated MCP configuration is tracked for a harness the rule of steward Story 158.1 does not admit (rulings D10, D29 and D40), and none names a server whose tools send a prompt to another vendor's model.
- No other AI harness or model session starts without the operator's explicit ask (ruling (er)); the live runs of Story 168.6 are the operator's or run on the operator's ask, one by one.
- No `blocked` key of the capability ledger flips; no outward pull request opens.

## Outcome

Every harness reads its instructions, its MCP configuration and its session guard from one neutral source, each machine can tell where its own settings depart from the repository's policy, and the rules that bind a session at a moment are checked at that moment.

## Requirements

- STEWRD-CAP-202: Steward shall generate every harness's MCP configuration from one manifest, a parity test holding each tracked copy to a fresh render.
- STEWRD-CAP-203: Steward shall compare each machine's harness settings with the repo's policy, install its baseline of git hooks and attribution off, and report missing folder trust.
- STEWRD-CAP-204: Every session and subagent brief shall follow one checked-in template that pre-assigns ids, bars further sessions and gives each agent its own scratch folder.
- STEWRD-CAP-205: The session hook shall read every `mcp__*` call and deny outside-model tools, edits to its own guard, a `;`-chained finalize and grandchild sessions.
- STEWRD-CAP-206: Steward shall keep the session guard, cross-tool scripts and hooks under neutral paths outside `.claude/`, every harness configuration pointing there.
- STEWRD-CAP-207: Steward shall record, for each harness whose binary is installed, a live run proving what it loads, naming what stays unverified.

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-202, STEWRD-CAP-203, STEWRD-CAP-204, STEWRD-CAP-205, STEWRD-CAP-206, STEWRD-CAP-207 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements
- detail — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, the section of each id above
- Dream — docs/dreams/pyforge-steward.md, entry "2026-12-19 — Every rule an agent learns reaches every machine and every harness, and binds where it bites"

## Notes

- Waits on scribe Story 46.1 because: Story 168.3's brief template cites the coordination records 46.1 promotes into team memory.
- Waits on scribe Story 46.5 because: Story 168.5 moves the guard and the command-line wrappers after team memory has moved, and Story 168.6 proves the final layout.
- Source conflict: ruling (ek)'s principle P1 names a `.mcp.json` for Claude Code, while rulings D10, D29 and D40 (steward Story 158.1, `test_tracked_mcp_configs.py`) keep `.mcp.json` untracked until the Copilot CLI's and Devin's MCP deny hooks are live-verified (Stories 158.4 and 158.5), since both read it; marshal's `marshal init` also renders a loop home's own untracked `.mcp.json`. Story 168.1 renders the file and holds it back; whether to track it sooner is the operator's question.
- Open question: whether `.claude/tools/gemini_server.py`, a server whose tools call another vendor's model, moves with the conda-forge server or retires under ruling (er); the operator's.
- Decision: 2026-12-20 (operator ruling (eu) of 2026-12-19, 'Report only (Recommended)', on the steward Dream; the planning pass on the review of Story 168.2): writing a harness's folder-trust state turns a security prompt off, so `steward session check` reports a missing folder-trust grant with the operator's step and `steward setup` never writes it. STEWRD-CAP-203's line says so.
- Assumption: the neutral paths `.agents/mcp/`, `.agents/hooks/` and `.agents/scripts/` are this plan's proposal (ruling (ek) names the principle, not the paths); `.gitignore` ignores `/.agents/*` but `/.agents/skills/`, so each gains its exception.
- Assumption: three patches the operator lands touch `.claude/settings.json` (Story 168.2's attribution setting, Story 168.4's matchers, Story 168.5's re-pointed hook command); the operator applies them in Story order.
