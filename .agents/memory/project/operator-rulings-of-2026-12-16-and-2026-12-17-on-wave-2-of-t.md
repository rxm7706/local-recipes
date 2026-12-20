---
name: "operator-rulings-of-2026-12-16-and-2026-12-17-on-wave-2-of-t"
description: "BMAD v7 wave 2: prefixed ids outside the store (ch), chain-completeness advisory until Epic 84 (ci), 164.16 next (ck)"
metadata:
  type: project
---

Operator rulings of 2026-12-16 and 2026-12-17 on wave 2 of the BMAD v7 move, labels verbatim. (ch) 'Plain prefixed id (Recommended)': outside the v7 ticket store, code, docs and help text cite a capability or decision by its plain prefixed id, such as STEWRD-CAP-54 or CUTOVR-CAP-8, never by the v6 form that joins a Spec name and a CAP number with a colon (steward Story 165.13). (ci) 'Advisory until Epic 84 (Recommended)': the chain-completeness detector stays advisory at the move's merge until Epic 84; it extends ruling (au), converted history rewritten until clean, to chain-completeness, and tests/scripts/test_detectors_doctor_sources.py pins it as the only advisory source. (ck) 'Merge now, 164.16 next (Recommended)': wave 2 (PR #2553) merged into refs/heads/bmad-v7-execution-2026-12-11 as c28d62d156 with four CI jobs red for one cause, uv missing from the pyforge-core, pyforge-testing-kit and pyforge-marshal environments; steward Story 164.16 adds it and is the next Story built on that branch. Rulings (ch) and (ci) are in steward's Dream on the execution branch; (ck) goes there with 164.16.
