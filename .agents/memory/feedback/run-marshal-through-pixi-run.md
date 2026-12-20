---
name: "run-marshal-through-pixi-run"
description: "Launch marshal dispatch, drain and seed kit through pixi run -e pyforge-guild, never the env's bare bin/marshal path"
metadata:
  type: feedback
---

Run every marshal command that launches or provisions (`factory dispatch`, `factory drain`, `seed kit --apply`) as `pixi run -e pyforge-guild marshal ...`. Calling `.pixi/envs/pyforge-guild/bin/marshal` directly does not put the env's `bin/` on PATH, and marshal finds its instruments on PATH.

**Why:** on 2026-10-07 `marshal seed kit --apply` through the bare path skipped the codegraph resync ("codegraph is not installed here"), and three dispatches (warden 14.2, steward 74.2, herald 28.1) launched with MRS-DISP-042 (the caveman output layer's `caveman-install` not on PATH, so the session ran unwrapped) and MRS-DISP-054 (`codegraph` not on PATH, so no index): the measured path lost two token-economy layers. Both probes are `shutil.which` lookups (`probe_instrument` in marshal's `seed/detect/kit.py`), and the harness child inherits the caller's environment.

**How to apply:** the bare binary is fine for read-only queries (`marshal status`, `marshal factory drain --plan`). A dispatch that reports MRS-DISP-042 or MRS-DISP-054 was launched from the wrong PATH; re-launch it through `pixi run`.
