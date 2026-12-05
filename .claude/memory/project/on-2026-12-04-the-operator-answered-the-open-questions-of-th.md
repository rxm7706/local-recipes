---
name: "on-2026-12-04-the-operator-answered-the-open-questions-of-th"
description: "Operator rulings 2026-12-04: Guild bound 3 GiB, pytest stays latest, headroom-ai 0.45 waits for ibis filelock 4"
metadata:
  type: project
---

On 2026-12-04 the operator answered the open questions of the estate verify follow-up. (1) CAP-5's Guild bound is 3 GiB (3,072 MiB), Story 163.1, PR #2495; `cfe`'s 2.5 GiB bound (CAP-188) does not move. (2) pytest stays at its latest: no hold, although pytest 9.2.0 disables `xdist_group` until pytest-xdist follows. (3) headroom-ai goes to 0.45.0, but it is blocked: 0.45.0 needs `filelock >=4.2.1`, and ibis-framework-core 12.0.0 (via atlas, in the `estate` solve-group) asks `filelock <4`; `pixi lock` fails on it.

**Why:** the steward Dream entry of 2026-12-04, "The Guild's bound is 3 GiB, pytest stays current, and headroom-ai waits for filelock".

**How to apply:** at each estate refresh, check whether ibis-framework-core accepts filelock 4. When it does, raise the three `headroom-ai` floors in pixi.toml (the pyforge-guild feature, the local-recipes feature and its linux-64 target) to `>=0.45.0` and re-lock as a Story. Until then, the operator's MCP client runs headroom-ai 0.45.0 through `pixi exec`, outside the estate.
