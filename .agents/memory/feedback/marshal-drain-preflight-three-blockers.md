---
name: "marshal-drain-preflight-three-blockers"
description: "Run marshal factory drain --plan before launching a drain, and fix each held or refused story on main first"
metadata:
  type: feedback
---

Before launching `marshal factory drain`, run the same command with `--plan` (add `--check-env` for the harness binaries and auth). It launches nothing and reports each station's next story and every refusal decidable before launch: declared `**Deps:**` that are not done, including a story that depends on itself or on a key that does not exist; a tracked story spec whose `## Verification` commands do not bind the station's `verify_commands` (MRS-GATE-010/011, read from the primary checkout's tracked spec); and the rendered merge subject. Exit 4 means a station's next story would not dispatch cleanly.

**Why:** on 2026-09-18 every fleet dispatch since 2026-09-12 had bounced, each after a full story-length run, on one of these: herald 23.5 depended on itself and 23.6 on a phantom 23.7, and specs minted by bmad-agent-po had no Verification section. Marshal Story 65.1 added the plan (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/drain_plan.py`); 65.2 refuses an unbound spec before provisioning (MRS-DISP-050); 50.4 scoped the default merge subject by station slug.

**How to apply:** `pixi run -e pyforge-guild marshal factory drain --station <slug> --mode drain_to_zero --plan` (`--mode` is required), read the exit code and every held or refused row. Fix each cause on a `maintenance`-labelled PR and merge it first, since dispatch provisions from origin/main; re-run the plan, then launch.
