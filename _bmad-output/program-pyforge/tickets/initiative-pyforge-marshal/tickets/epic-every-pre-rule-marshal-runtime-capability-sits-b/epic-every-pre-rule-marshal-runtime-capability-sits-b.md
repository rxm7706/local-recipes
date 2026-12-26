---
type: epic
title: "Every pre-rule marshal runtime capability sits behind a kill switch (37 flags, one per CAP; the Guild flag rule's retrofit capability, Q6)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-1, MARSHL-CAP-2, MARSHL-CAP-3, MARSHL-CAP-5, MARSHL-CAP-7, MARSHL-CAP-10, MARSHL-CAP-11, MARSHL-CAP-12, MARSHL-CAP-13, MARSHL-CAP-16, MARSHL-CAP-17, MARSHL-CAP-141, MARSHL-CAP-154, MARSHL-CAP-160, MARSHL-CAP-161, MARSHL-CAP-162, MARSHL-CAP-163, MARSHL-CAP-167, MARSHL-CAP-169, MARSHL-CAP-174, MARSHL-CAP-229, MARSHL-CAP-259, MARSHL-CAP-263, MARSHL-CAP-267, MARSHL-CAP-275, MARSHL-CAP-277, MARSHL-CAP-278, MARSHL-CAP-279, MARSHL-CAP-281, MARSHL-CAP-282, MARSHL-CAP-283, MARSHL-CAP-285, MARSHL-CAP-288, MARSHL-CAP-289, MARSHL-CAP-290, MARSHL-CAP-291, CORE-CAP-11, MARSHL-REQ-89, MARSHL-REQ-90, MARSHL-REQ-92, MARSHL-REQ-131, MARSHL-REQ-135, MARSHL-REQ-235, MARSHL-REQ-236, MARSHL-REQ-237, MARSHL-REQ-238]
sources: []
companions: []
after: []
status: in-progress
risk: low
---

# Every pre-rule marshal runtime capability sits behind a kill switch (37 flags, one per CAP; the Guild flag rule's retrofit capability, Q6)

## Description

Minted 2026-10-26 from the station Dream's entry of the same date and the operator's approval of the MARSHL-CAP-7 retrofit sheet (R1–R8): every capability the flag inventory reads as reachable at runtime and minted before the rule date sits behind one flag that defaults ON in every environment, a kill switch (spec-feature-flag-governance FTFLAG-CAP-7; Q6 one flag per CAP; Q3 a flag-off verb stays listed and refuses with the usage code). Three shapes: a verb switch, an invariant switch (the dependent verb refuses, the defect never reopens; ruling R3) and a behaviour switch (the pre-rule behaviour at one read site). Each key carries its clock from 2026-10-26; Story 110.38 (backlog) retires them on 2027-01-24 (Q4; ruling R5). Rows: `spec-pyforge-core` CORE-CAP-11; `spec-pyforge-marshal` MARSHL-CAP-1, MARSHL-CAP-2, MARSHL-CAP-3, MARSHL-CAP-5, MARSHL-CAP-7, MARSHL-CAP-10, MARSHL-CAP-11, MARSHL-CAP-12, MARSHL-CAP-13, MARSHL-CAP-16, MARSHL-CAP-17, MARSHL-CAP-141, MARSHL-CAP-154, MARSHL-CAP-160, MARSHL-CAP-161, MARSHL-CAP-162, MARSHL-CAP-163, MARSHL-CAP-167, MARSHL-CAP-169, MARSHL-CAP-174, MARSHL-CAP-229, MARSHL-CAP-259, MARSHL-CAP-263, MARSHL-CAP-267, MARSHL-CAP-275, MARSHL-CAP-277, MARSHL-CAP-278, MARSHL-CAP-279, MARSHL-CAP-281, MARSHL-CAP-282, MARSHL-CAP-283, MARSHL-CAP-285, MARSHL-CAP-288, MARSHL-CAP-289, MARSHL-CAP-290, MARSHL-CAP-291.
**HARD boundaries:**
- Keys are read only through `pyforge.core.flags` or `django_pyforge.flags`, spelled literally; one tree, no second reader.
- No station exit code changes: a refusal is the usage code 2.
- No done story spec is rewritten; the inventory is regenerated.

## Outcome

Minted 2026-10-26 from the station Dream's entry of the same date and the operator's approval of the MARSHL-CAP-7 retrofit sheet (R1–R8): every capability the flag inventory reads as reachable at runtime and minted before the rule date sits behind one flag that defaults ON in every environment, a kill switch (spec-feature-flag-governance FTFLAG-CAP-7; Q6 one flag per CAP; Q3 a flag-off verb stays listed and refuses with the usage code).

## Requirements

- MARSHL-CAP-1: Marshal shall let an operator create an isolated, policy-composed, preflight-verified loop home and prove that several homes are isolated
- MARSHL-CAP-2: Marshal shall let an operator launch or resume a gated run that something outside the session watches and the session cannot disable
- MARSHL-CAP-3: Marshal shall let an operator or CI evaluate the gate standalone, with no run in flight, and get a verdict that never false-greens
- MARSHL-CAP-5: Marshal shall show an operator every loop home at once, derived from ledgers, with anything needing a human first
- MARSHL-CAP-7: Marshal shall turn an operator's memorized operating rules into layered configuration that a machine enforces, with each effective value traceable to its layer
- MARSHL-CAP-10: Marshal shall let a maintainer declare the operating model as data, with every artifact in exactly one class
- MARSHL-CAP-11: Marshal shall let an operator carry the model's rule text inside files their team writes freely, and upgrade only that text
- MARSHL-CAP-12: Marshal shall let a team layer the model onto a repository that already ships, reviewing what will change before anything is written
- MARSHL-CAP-13: Marshal shall let an installed repo prove in CI that it still conforms to the model
- MARSHL-CAP-16: Marshal shall derive every per-tool agent entry point of an installed repo from one contract, so they cannot drift apart
- MARSHL-CAP-17: Marshal shall give a repo a legible record of what Genesis owns in it and what it has already done
- MARSHL-CAP-141: The dispatch supervisor shall commit and push the leftover of a session that claims done but cannot invoke `git` or `pixi`
- MARSHL-CAP-154: `marshal watch` shall report on one pinned run, one station's current run or the whole fleet, from gathered ground truth
- MARSHL-CAP-160: The driver shall judge a dispatched session's completion or failure from git facts plus running-process facts, never from harness notifications
- MARSHL-CAP-161: The driver shall run the story's real verify commands via Epic 2's standalone gate objects and read the diff surface before any landing
- MARSHL-CAP-162: A verified story shall land through the shipped Epic 4 machinery: `marshal land` semantics, the FR-187 merge subject and the landing's `done` mark of the plan
- MARSHL-CAP-163: The driver shall refuse a second dispatch onto a station whose in-flight story has not completed, enforcing one story in flight per station
- MARSHL-CAP-167: The `branch_merged` git fact of MARSHL-CAP-2 shall never be true on ancestry alone
- MARSHL-CAP-169: A story whose spec is `status: done` shall not enter another review pass unless `followup_review_recommended` is literally `true`, and then only once
- MARSHL-CAP-174: `EffectivePolicy` shall carry a declared `[context]` block, rendered identically into every launch surface for both engines
- MARSHL-CAP-229: A story landing shall mechanically mark the landed ticket's plan `done` through `tickets.py mark`, in one write that reaches `origin/main`
- MARSHL-CAP-259: `marshal status` shall report a station whose Tier-3 under this checkout carries a dispatch run, even when no `loop/<slug>` worktree exists
- MARSHL-CAP-263: `cli/watch.py`'s bmad-loop probes, `core/gate.py`'s `platform-ci-local` verify line and `adapters/scribe_cli.py`'s fallback bin dirs shall reach their commands through `-e pyforge-guild`
- MARSHL-CAP-267: WHEN `marshal refresh` has itself fast-forwarded `loop/<slug>` to `origin/main`, it shall send that proven fast-forward past the pre-push preflight
- MARSHL-CAP-275: `dispatch_land_finalize` shall carry the follow-up review that a landed `done` spec recommends into the deferred-work ledger
- MARSHL-CAP-277: `CommitPort` shall publish a landing's bookkeeping onto `origin/main`: the plan's `done` mark through `commit_onto_remote_tip`, and finalize's deferred-work ledger update through `commit_paths_onto_remote_tip`
- MARSHL-CAP-278: The project switch script shall re-execute itself once under the Guild interpreter when the Story 20.6 primitive will not load (retired 2026-12-26: script gone)
- MARSHL-CAP-279: `run_check` shall take the project slug and render every manifest entry's `{{ slug }}` path placeholder through the one renderer that `seed init` uses
- MARSHL-CAP-281: A dispatch whose story's tracked spec reads `done` with `followup_review_recommended` explicitly true at launch shall run as a follow-up review run
- MARSHL-CAP-282: The dispatch path shall realize the `structure-graph` context layer that policy enables for every station
- MARSHL-CAP-283: The landing heal shall union a conflicted `.memlog.md`, anywhere in the tree, whose body each side only appended to
- MARSHL-CAP-285: Each harness profile shall declare the source of its live model list: a command whose output lists ids, or a paged HTTP JSON listing
- MARSHL-CAP-288: WHEN `[context.recall]` is enabled, marshal shall inject relevant team-memory feedback before a dev pass starts a story
- MARSHL-CAP-289: The review pass of the same story shall receive the block that its dev pass received, from that dispatch's one query
- MARSHL-CAP-290: The `[context.recall]` layer shall gate the injection through `enabled` and `aggressiveness`, beside the other context layers
- MARSHL-CAP-291: Scribe recall shall add nothing to a session's prompt for a query with no grounded hit or one that fails
- CORE-CAP-11: `pyforge.core.dispatch.dispatch_argv` shall refuse a roster token that is not installed, naming the environment it runs in
- MARSHL-REQ-89 (FR-67): The manifest shall support five classes: `referenced`, `copied-managed`, `copied-seeded`, `generated-derived` and `hybrid-managed-region` ← MARSHL-CAP-10
- MARSHL-REQ-90 (FR-68): The manifest shall support an explicit `unclassified-deferred` state, so that deferral is enumerated and never silent ← MARSHL-CAP-10
- MARSHL-REQ-92 (FR-70): Marshal shall version the manifest by model semver, independent of the `pyforge-genesis` package version, and record both in installed state ← MARSHL-CAP-10, MARSHL-CAP-17
- MARSHL-REQ-131 (FR-109): Update shall replace the span between markers by pure text substitution, never a three-way merge, so a half-merged file cannot occur ← MARSHL-CAP-11
- MARSHL-REQ-135 (FR-113): Genesis shall reject nested or overlapping regions with a specific error ← MARSHL-CAP-11
- MARSHL-REQ-235 (FR-235): WHEN `[context.recall]` is enabled, Marshal shall start a `bmad-loop` dev session and a single-story dispatch session with relevant team-memory feedback ← MARSHL-CAP-288
- MARSHL-REQ-236 (FR-236): The review pass of a story dispatch shall carry the identical feedback block as its dev pass, with no second `scribe recall` ← MARSHL-CAP-289
- MARSHL-REQ-237 (FR-237): `[context.recall]` shall gate the recall query on both engines through `enabled` and `aggressiveness` ← MARSHL-CAP-290
- MARSHL-REQ-238 (FR-238): A grounded recall miss or a failed query shall inject no text on either engine and record `miss` or `failed` on the run ← MARSHL-CAP-291

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-1, MARSHL-CAP-2, MARSHL-CAP-3, MARSHL-CAP-5, MARSHL-CAP-7, MARSHL-CAP-10, MARSHL-CAP-11, MARSHL-CAP-12, MARSHL-CAP-13, MARSHL-CAP-16, MARSHL-CAP-17, MARSHL-CAP-141, MARSHL-CAP-154, MARSHL-CAP-160, MARSHL-CAP-161, MARSHL-CAP-162, MARSHL-CAP-163, MARSHL-CAP-167, MARSHL-CAP-169, MARSHL-CAP-174, MARSHL-CAP-229, MARSHL-CAP-259, MARSHL-CAP-263, MARSHL-CAP-267, MARSHL-CAP-275, MARSHL-CAP-277, MARSHL-CAP-278, MARSHL-CAP-279, MARSHL-CAP-281, MARSHL-CAP-282, MARSHL-CAP-283, MARSHL-CAP-285, MARSHL-CAP-288, MARSHL-CAP-289, MARSHL-CAP-290, MARSHL-CAP-291 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
