---
name: "gate-011-verify-commands-must-match-spec-strings"
description: "Keep a station's verify_commands byte-identical to its specs' Verification commands, and never empty the list"
metadata:
  type: feedback
---

Marshal treats the commands a story's tracked spec declares under `## Verification` -> `**Commands:**` as a floor the station's `verify_commands` must still run. The check (`check_spec_binding` in `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/gate.py`) is a whitespace-collapsed string compare with no argv parsing, so `pixi run --frozen -e X t` and `pixi run -e X t` differ, and each declared command missing from the policy is MRS-GATE-011.

**Why:** on 2026-08-30 PR #940 emptied atlas's `verify_commands` "temporarily for the drain"; Story 21.4 then finished dev and review green and was refused at land, and PR #945 restored the list in the specs' un-frozen spelling. Since Story 65.2 the same check runs before launch: dispatch refuses with MRS-DISP-050 before any worktree or session exists (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_prelaunch.py`), so an emptied or respelled list now blocks every dispatch of that station.

**How to apply:** never set `verify_commands = []`; to speed a drain, narrow it to a targeted command the specs also name. Before dispatching a station, run `pixi run -e pyforge-guild marshal factory drain --plan` and read its MRS-GATE-010 / MRS-GATE-011 lines, then make the spelling agree on the side that is wrong, never by deleting the floor.
