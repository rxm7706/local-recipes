---
name: "minting-a-capability-line-moves-the-initiative-memlog-contra"
description: "After a capability mint, cascade the PRD and the spine once the spec-to-PRD gap exceeds two days"
metadata:
  type: feedback
---

Minting a capability line moves the initiative memlog contract date even when no requirement line or FR is added. chain-currency fires spec to PRD when that date is more than two days after the PRD's updated date. The remedy is a dated currency section on the PRD and then on the spine, with updated: bumped. A date stamp without that section is not a reconcile. Measured 2026-12-28: doctor PRD sat at 2026-12-25 while CAP-119 and CAP-120 were minted on 2026-12-28, and the sweep named pyforge-doctor stale.

Enforcement: detector — scripts/chain_currency_sweep_check.py
