---
name: "a-what-still-needs-decomposing-sweep-cannot-trust-the-planni"
description: "Find undecomposed Dream seeds by grep, not by the planning detectors; check dispatchability with drain --plan"
metadata:
  type: feedback
---

A 'what still needs decomposing' sweep cannot trust the planning detectors alone: chain-completeness, dream-chain and chain-currency were all green on 2026-09-27 while four undecomposed seeds sat inside station Dreams (new work enters as a dated 'Proposed:' or '(seed)' entry appended to docs/dreams/pyforge-<station>.md, and nothing links an entry to a CAP). Also grep docs/dreams/*.md for 'not yet specced', 'No CAP minted', 'Status: **seed' and 'next bmad-agent-po pass', check each Proposed entry for a '-> CAP-n / Story n.m' pointer, and check team memory for operator directions not yet in a Dream. For dispatchability, run `pixi run -e pyforge-guild marshal factory drain --plan` (marshal Story 65.1, shipped; corrected 2026-11-28 -- it replaces calling spec_binding, gate, spec_deps and dispatch_fleet functions by hand); prose like 'Parked ... do not dispatch' is read by no code, so park with skip_policies.
