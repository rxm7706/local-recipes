---
name: "marshal-factory-dispatch-harness-x-overrides-only-the-harnes"
description: "Never pass --harness claude on a station whose model_tier_map pins Cursor models: the tier model still applies"
metadata:
  type: feedback
---

`marshal factory dispatch --harness <x>` overrides only the harness preference; the station's `model_tier_map` model still resolves (`resolve_dispatch_model_with_retry_escalation` in `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch.py`). An explicit `--harness` also skips the tier map's own `{harness, model}` pairing (Story 50.3), so `--harness claude` on a station mapped to Cursor's `composer-2.5-fast` launches Claude Code with `--model composer-2.5-fast`.

**Why:** on 2026-10-31 steward 118.1 was dispatched with `--harness claude`; Claude Code rejected the model and exited, and the supervisor journaled "harness produced no changes beyond the tracked spec" and a failed completion within about a minute. The cross-provider guard MRS-DISP-043 drops a foreign model only when the station declares a `model_cost_catalog`, and only marshal's policy declares one; steward's (`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/marshal-policy.toml` since the v7 move) maps its heavy and medium tiers to Cursor by operator ruling of 2026-10-03.

**How to apply:** before a dispatch, read the station's `harness_preference` and `model_tier_map`. Launch on the policy's harness unless the operator rules otherwise, and never pair `--harness claude` with a Cursor model map.

Enforcement: prose — this record
