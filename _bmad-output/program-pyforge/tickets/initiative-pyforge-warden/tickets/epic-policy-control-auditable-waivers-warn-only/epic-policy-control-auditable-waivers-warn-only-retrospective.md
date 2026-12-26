---
epic: epic-policy-control-auditable-waivers-warn-only
date: '2026-07-25'
---

<!-- from v6 retros/epic-3-retro-2026-07-25.md -->

# pyforge-warden — Epic 3 Retrospective

**Epic:** 3 — Policy control + auditable waivers + warn-only · stories 3.1–3.3 (3/3 done)
**Retro produced:** 2026-07-25 (per-epic individual; this retro was previously `optional` and never run)
**Facilitator:** Amelia (Developer, adapted) · **Project Lead:** rxm7706

> **Update 2026-07-25:** the lost specs were subsequently RECOVERED/regenerated into the tracked `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/` (see its README) — the contract (intent + ACs) is restored; this retro's reconstruction caveat applies only to the *retro's* own dev-narrative sources, not the specs.
>
> **Evidence-basis caveat:** Epic 3 shipped before the current session and its story spec files are **no longer on disk** (lost to the Tier-3 gitignored paper-trail gap — the very problem Epic 1&2's retro flagged). This retro is **reconstructed** from the sprint-status record, the Epic 1&2 retro's forward-references, the open `action_items`, and the merged code (PR #104). It is necessarily thinner than a live retro; treated findings are the ones with durable evidence.

## Delivery snapshot

The policy layer that turns a fixed gate into a governable one: configurable policy via the `ConfigLoader` (3.1), auditable expiring waivers (3.2), and waiver expiry + the warn-only adoption on-ramp (3.3). **3/3 done, merged via PR #104.**

## What went well

- **3.1 (ConfigLoader) picked up the hooks Epics 1&2 had stubbed throughout** — the accumulated deferred-work items owned by 3.1 (per the 1&2 retro) were consciously absorbed rather than dropped. The natural wedge landed where the code was already waiting for it.
- **Waivers are auditable and expiring by design** (3.2) — a suppression carries its own authorization and a deadline, so grandfathering can't silently become permanent. This directly enabled the later baseline mechanism (6.8 reuses this engine).
- **Warn-only is an honest adoption on-ramp** (3.3) — a repo can adopt Warden in observe-mode before flipping the gate, without the tool ever pretending a warn is a pass.

## What was harder / carried forward

- **The mutable-policy-dict deferral remains open.** Story 3.1's dev-2 froze the *resolved* `Policy` dataclass (mitigating the runtime risk) but left the module-level `DEFAULT_HYGIENE_POLICY` / `DEFAULT_VULN_SEVERITY_POLICY` seed dicts mutable. The operator consciously chose to leave this open at the 3.1 gate (2026-07-17). It is still an open `action_items` entry.

## Lessons

1. The waiver/warn-only engine built here is load-bearing far beyond Epic 3 — Epic 6.8's baseline/grandfathering is a second producer over the *same* suppression engine. Getting the auditable-expiring shape right early paid off downstream.
2. The lost spec files are concrete proof of the paper-trail action item's cost: an epic's own dev record is now unrecoverable. This raises the priority of that fix.

## Action items

- **Freeze the mutable module-level policy dicts** (`MappingProxyType` wrap of `DEFAULT_HYGIENE_POLICY` / `DEFAULT_VULN_SEVERITY_POLICY`) to fully close the 1.6/3.1 deferral. `[tracked, open — sprint-status action_items epic 3]`
- **(reinforced)** The paper-trail sync item is now evidenced by Epic 3's own lost specs. `[tracked, open — epic 1-2]`

## Readiness

Merged and stable via PR #104; the policy/waiver/warn-only surface is complete and was exercised heavily by later epics (6.5 two-mode policy, 6.8 baseline). Reconstruction confidence: moderate — the shipped behavior is verified by the current green suite, but the per-story dev narrative is gone.
