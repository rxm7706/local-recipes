---
type: epic
title: "Token economy in effect"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-79, MARSHL-CAP-87, MARSHL-CAP-180, MARSHL-CAP-182, MARSHL-CAP-175, MARSHL-CAP-176, MARSHL-CAP-220, MARSHL-CAP-221, MARSHL-CAP-222, MARSHL-CAP-223, MARSHL-REQ-35, MARSHL-CAP-19, MARSHL-REQ-80, MARSHL-CAP-50, MARSHL-CAP-51, MARSHL-CAP-52, MARSHL-CAP-61, MARSHL-CAP-62, MARSHL-CAP-75, MARSHL-CAP-76, MARSHL-CAP-224, MARSHL-CAP-225, MARSHL-CAP-227, MARSHL-CAP-228, MARSHL-CAP-226, MARSHL-CAP-78]
sources: []
companions: []
after: []
status: in-progress
risk: low
---

# Token economy in effect

## Description

**Goal:** turn on what Epic 28 built, and everything of the same shape beside it. Epic 28 shipped 24/24 `done` and
**every layer is off** — no `[context]` block exists in `policy-defaults.toml`, in any of the eight project
`marshal-policy.toml` files, or in any of the eight rendered loop-home policies — so the loop today reads and says
exactly what it did before the epic landed. Five more marshal capabilities are the same pathology: risk-tiered review
depth (zero callers outside `tests/unit/test_gate.py`), adaptive model tiering (fed on 2 of 8 stations; the retry
floor-raise unreachable from the live engine), parallel dispatch fan-out (`max_parallel = 1` everywhere, no live
wave), the two Epic-20 watchdogs (observing `~/.bmad-loops`, dormant since 2026-08-22), and Unifying `MARSHL-CAP-190`
run-state-as-a-service (marshal imports `django_pyforge` zero times). Minted by
`sprint-change-proposal-2026-09-09-token-economy-enablement.md` from `docs/dreams/marshal-token-economy.md` §
*Addendum (2026-09-09)* and the operator-approved fleet-readiness decision batch
(`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/research/fleet-readiness-decision-batch-2026-09-09.md`,
rows **C5**, **C6**, **C10**, **D6**).
Specs: `spec-marshal-token-economy` (CAP-1..CAP-18), `spec-risk-tiered-review-depth`,
`spec-adaptive-model-tiering` CAP-2, `spec-marshal-parallel-dispatch-fanout` CAP-6,
`spec-bmad-loop-baseline-drift`, `spec-bmad-loop-intent-gap-work-preservation` and the scope-enforcement Spec.

**HARD boundaries:** **Story 33.1 dispatches first and alone** — the Dream's own measurement-first gate,
which Epic 28 bypassed; no layer is enabled on any engine before a benchmark artifact records the off-leg,
and `marshal benchmark compare`'s equivalence gate **voiding** a comparison is the answer, never a failed
test. No shipped epic is reopened and no shipped CAP is re-minted — every story here exercises a criterion
its Spec already states. **One publisher, not one per engine:** 33.4 is the single
`django_pyforge.supervisor` writer for both run state and savings telemetry, and it lands jointly with
steward Story 49.8 (each is ledger `blocked` on the other until they dispatch together). Citations on this
epic are always qualified: the Track is **`hub:CAP-3`** (not token-economy CAP-3, which is caveman
seeding), savings telemetry is token-economy **MARSHL-CAP-180**, and run-state-as-a-service is **Unifying
MARSHL-CAP-190** — token-economy has its own unrelated MARSHL-CAP-190 (`scope_violation_mode`). A Story's
ledger key is the `ledger_key` of its entry in the epic's `tickets/tickets.toml`.
No fork subagent is used to dispatch any story here.


## Outcome

Goal: turn on what Epic 28 built, and everything of the same shape beside it.

## Requirements

- MARSHL-CAP-79: Marshal shall never write a Cursor model that names its harness onto a `claude` adapter, whether or not the station declares a `model_cost_catalog`
- MARSHL-CAP-87: The tier-routing resolver shall never write a dev or review stage model override unless that model's harness is dispatchable in the current loop home
- MARSHL-CAP-180: The supervisor shall journal per-story spend and per-layer savings, which `marshal status` renders mid-run
- MARSHL-CAP-182: A pinned, re-runnable benchmark shall report before and after weighted tokens per layer, for the same story with layers on and off
- MARSHL-CAP-175: Marshal shall launch sessions through the compression layer when policy enables it, compressing tool outputs, logs and file reads before the provider sees them
- MARSHL-CAP-176: Genesis shall deploy the caveman skill per loop home, so dev-session speech compresses while review verdicts, journals and escalation context stay fully articulated
- MARSHL-CAP-220: Marshal shall classify a story into a review weight mechanically before review runs, from something already true about it
- MARSHL-CAP-221: Review depth and cost shall vary by weight without ever skipping the independent reviewer
- MARSHL-CAP-222: The full-capture guarantee of `deferred-work-check` shall hold at every tier, so a tightened cap never leaves a reviewer-recommended follow-up uncaptured
- MARSHL-CAP-223: The machine-readable gate envelope shall show the tier that a story's review ran at, and why
- MARSHL-REQ-35 (FR-185): Marshal shall run a low-risk story's review at a reduced cycle count and never skip the independent reviewer ← MARSHL-CAP-220, MARSHL-CAP-221, MARSHL-CAP-222, MARSHL-CAP-223
- MARSHL-CAP-19: Marshal shall write the model for a launch from a project's populated `model_tier_map` and a story's declared `difficulty:` value
- MARSHL-REQ-80 (FR-51): Marshal shall select a story's model tier from its declared difficulty, without a between-batch config edit ← MARSHL-CAP-7
- MARSHL-CAP-50: A Marshal-side detector at the adapter seam shall read only the feeds `bmad_loop` itself writes, and never import or edit the package
- MARSHL-CAP-51: The detector shall exit non-zero on a baseline-drift defer and surface the finding where the operator already looks
- MARSHL-CAP-52: Marshal shall file the drafted upstream issue from the Dream against `bmad-code-org/bmad-loop`
- MARSHL-CAP-61: Marshal-side compensation at the adapter seam shall park the attempt as the deferred-story path does, before an intent-gap revert discards tracked changes
- MARSHL-CAP-62: The escalation text shall name the exact preserve ref or patch path as well as the recommended contract fix
- MARSHL-CAP-75: One shared primitive, `verify_scope(root, expected_slug)`, shall check the active-project marker, both symlink targets and the caller's expected slug in one pass (retired 2026-12-26: marker, links gone)
- MARSHL-CAP-76: Both existing guards, the project switch script and `MRS-INIT-003`, shall consume the primitive instead of keeping parallel copies (retired 2026-12-26: script and primitive gone)
- MARSHL-CAP-224: The supervisor store shall accept, keep alive and finish a run whose process is external to the platform
- MARSHL-CAP-225: A published external run shall be attributable to a verified subject, by an assertion the host minted from the operator's IdP bearer
- MARSHL-CAP-227: No read of run state from a home directory shall remain in the fleet outside the publisher
- MARSHL-CAP-228: The operator's bearer shall reach the publisher by reference, so an operator obtains an IdP bearer for the CLI without pasting a secret
- MARSHL-CAP-226: Marshal shall exercise and record the deployed proof, running MARSHL-CAP-17's success criterion in a deployed, egress-blocked namespace
- MARSHL-CAP-78: All eight stations' `model_tier_map` stages shall name Cursor-catalogued models as inline tables with `harness = "cursor"`

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-79, MARSHL-CAP-87 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
