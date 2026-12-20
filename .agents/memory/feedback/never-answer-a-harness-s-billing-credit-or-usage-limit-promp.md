---
name: "never-answer-a-harness-s-billing-credit-or-usage-limit-promp"
description: "Never answer a billing, credit or usage-limit prompt or change a model tier for the operator; report the stall"
metadata:
  type: feedback
---

Never answer a harness's billing, credit or usage-limit prompt, or change a model tier, on the operator's behalf; report the stalled session and its prompt instead.

**Why:** a spend decision is the operator's. On 2026-07-28 a review session sat 2.5 hours at a 'continue on credits?' prompt while the loop's status read healthy; the runtime detector loop-stall-check (`scripts/loop_stall_check.py`) now reports such a stall by its cold log.

**How to apply:** when a session stops at a spend or model prompt, leave the prompt alone and tell the operator which session, which prompt and since when.

Enforcement: prose — this record
