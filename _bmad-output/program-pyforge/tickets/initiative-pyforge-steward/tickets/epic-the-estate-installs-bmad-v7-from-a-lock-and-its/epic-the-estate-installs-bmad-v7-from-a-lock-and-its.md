---
type: epic
title: "The estate installs BMAD v7 from a lock, and its planning store is one program tree (spec-pyforge-steward CAP-191, CAP-192, CAP-193, CAP-194, CAP-195, CAP-196 and CAP-199)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-11, STEWRD-CAP-15, STEWRD-CAP-16, STEWRD-CAP-26, STEWRD-CAP-40, STEWRD-CAP-41, STEWRD-CAP-104, STEWRD-CAP-117, STEWRD-CAP-124, STEWRD-CAP-146, STEWRD-CAP-151, STEWRD-CAP-153, STEWRD-CAP-165, STEWRD-CAP-167, STEWRD-CAP-175, STEWRD-CAP-181, STEWRD-CAP-189, STEWRD-CAP-191, STEWRD-CAP-192, STEWRD-CAP-193, STEWRD-CAP-194, STEWRD-CAP-195, STEWRD-CAP-196, STEWRD-CAP-197, STEWRD-CAP-198, STEWRD-CAP-199, STEWRD-CAP-200, STEWRD-REQ-64, STEWRD-REQ-65, STEWRD-REQ-66, STEWRD-REQ-67, STEWRD-REQ-68, STEWRD-REQ-69, STEWRD-REQ-72]
sources: []
companions: []
after: []
status: done
risk: low
---

# The estate installs BMAD v7 from a lock, and its planning store is one program tree (spec-pyforge-steward STEWRD-CAP-191, STEWRD-CAP-192, STEWRD-CAP-193, STEWRD-CAP-194, STEWRD-CAP-195, STEWRD-CAP-196 and STEWRD-CAP-199)

## Description

Minted 2026-12-06 from the station Dream's entry of the same date, "Steward's part of the move to BMAD v7 is decomposed", which decomposes steward's share of the operator's rulings (a) to (k) of that day (recorded in the Dream entry before it), and from the Spec pass that minted `spec-pyforge-steward` STEWRD-CAP-191 to STEWRD-CAP-199 (`ready`, no Story until now), registered as FR-65 to FR-73. The estate is on BMAD 6.12.4 with the `bmad-method` pin capped below 7. A rehearsal of 2026-12-06 on a disposable clone installed v7.2.0, ran setup and the v6 cleanup, and converted warden whole and scribe into one program store. It found that upstream's capability fold reads none of the estate's 922 capability lines as written, rewrites the citations of other Specs, and deletes the Spec folder it folds. This Epic writes the execution branch's procedure first (Story 164.8, on the operator's rulings (m) to (p) of 2026-12-06), installs v7 from a committed lock, runs setup on tracked answers, converts the eight projects to one program tree by a tracked script, folds each station's Specs with a repair pass and one id map, lifts the pin, follows ruling (h) in the suite, and keeps Skill Forge working. Epic 165 carries what reads the result. Amended 2026-12-07 for the operator's answers (s) to (bf) of that day (the station Dream's entries "The operator answers what the plan of the move to BMAD v7 left open" and "Steward's part of the operator's answers (s) to (bf) is distilled") and for four rehearsals of 2026-12-07 on fresh clones: the Skills CLI installs for seven harnesses and every skill becomes a real folder under `.agents/skills/` with links in the harness folders (Stories 164.1, 164.9 and 164.11 to 164.13), every capability id carries its Spec's prefix (Story 164.4), and the four governance Specs become a ninth initiative (Story 164.10). The rehearsal's results are evidence for the design, not the merge bar. Every Story is minted `blocked` and no story spec is minted yet (the operator's rule for solutioning that precedes implementation; precedent Epic 159 and `fnd:AD-9`); the operator releases a Story and an agent never flips the key.

**HARD boundaries:**
- Nothing here runs outside the execution branch of ruling (d), and nothing in the primary checkout: no v7 install, setup, cleanup, conversion or fold. Nothing of the move reaches `main` before the one execution pull request, so no Story carries a staging flag.
- The keys 164.1, 164.2, 164.3 and 164.4 are cited by the marshal, doctor, scribe and herald lanes of the same planning change. Their meaning does not move; a split adds a later number.
- The store-path resolver and the ticket-tree reader are `pyforge-core`'s (`pyforge.core.planning_store` and `pyforge.core.ticket_tree`), built by marshal's Story 139.1, and `factory dispatch` on the v7 build contract is marshal's Story 139.2. No Story here defines either.
- Marshal's Story 139.1 depends on Stories 164.2 and 164.3, so Stories 164.1 to 164.4 depend on no Story of marshal's. The conversion script, its verifier and the fold's steps carry the store's path constants themselves and are named exemptions of marshal's guard on the literals `program-pyforge`, `initiative-pyforge-` and `method/scripts/tickets.py`.
- Setup, the cleanup, the fold and `tickets.py` are upstream's scripts, called and never copied (AD-1). The conversion script encodes the rules of `migration-1.toml` at `v7.2.1` (operator ruling 2026-12-11 (by); minted at `v7.2.0`) and its listed judgments, and nothing else.
- No capability number is changed by hand: after the fold and the repair an id is its Spec's prefix and the number the Spec gave it (operator rulings 2026-12-07 (aj): 'v7.2 ids everywhere (Recommended)' and (be): 'Prefix every Spec'). `docs/foundry/capability-id-map.yaml` is the only place a Spec is given its prefix and a citation form of before the move is joined to a prefixed id, and Story 164.4 is the prefix table's one home in this plan. Until the move converts the store, this plan's own text cites a capability in today's forms.
- After Story 164.9 every skill is a real folder under `.agents/skills/`, and `.claude/skills/` and `.devin/skills/` hold only relative links (operator rulings 2026-12-07 (x): 'Several harnesses', (aa): 'All seven' and (bd): 'One real tree for everything'). Nothing writes a real folder into a harness folder, a filter names the real tree, and the Skills CLI runs only in a worktree whose tree is committed. One link for each skill is this plan's choice from the one-tree rehearsal, not a ruling.
- The Story's own agent runs the installs, setup and the v6 cleanup in its worktree (operator ruling 2026-12-07 (w): 'Story's agent, in its worktree (Recommended)').
- `pixi.toml`, `pixi.lock` and `environment.yaml` move in one change, by `pixi lock` alone; no `pixi add`, no `pixi update`. No other pin is lowered or held to make a solve pass. The `local-recipes` feature's own table is the operator's and moves only where the pin policy's row names it.
- A change under `recipes/` or to the conda-forge-expert surface lands as a `retro(cfe):` commit that also moves its `CHANGELOG.md`; the suite recipe's generated block is written by its generator only; nothing is uploaded to a channel, and no feedstock, staged-recipes or upstream pull request is opened.
- No dated Dream entry is edited; a memlog is appended and never rewritten while it exists; no `SPEC.md` or `sprint-status-ledger.yaml` is edited by hand while it exists. A commit subject never opens with `Story N.M:`.
- The move has one bar (operator ruling 2026-12-06 (p): 'One bar (Recommended)'). Mid-branch a Story is done when its own station suites pass and it names which other lanes may still be red and why; each Story's **And** says so. A full-scope `pr-preflight` and `detectors-ci` at exit 0 on the branch's head are required of Story 165.9 alone, and are the bar for the one pull request to `main`.
- A Story is built as the procedure of Story 164.8 states (operator rulings 2026-12-06 (m): 'Attended on the branch (Recommended)' and (o): 'Freeze planning on main (Recommended)'): in its own worktree cut from the integration branch, by one session, reviewed by a separate session, and merged into the integration branch on the operator's release of that Story; while the branch is open no planning change for the eight stations lands on `main`. A container ticket's requirement and invariant lines change only through `bmad-agent-po`, which records the decision in the ticket's `.memlog.md` first ((n): 'Through bmad-agent-po (Recommended)').
- Epic 164's number is re-checked against origin/main's highest steward Epic before this block merges and before each merge of main into its branch; renumber only the lines the branch added.
- Only the operator flips a `blocked` key (after Story 164.3, releases a `blocked` plan), creates a tag or changes a repository setting; a ledger row's mode follows the written rules of `modes.md`, and a row the rules do not settle is the operator's. The capability-ledger rows of the ten capabilities of this plan (the nine of 2026-12-06 and the one Epic 166 carries) read `B-only` under rule 7 (operator ruling 2026-12-06 (l): 'Follow the rules (Recommended)'), each naming the blocked Stories that carry it, and each mode moves in the change that builds the last of them.
- Fifteen choices this plan made were left to the operator (the Dream entry of 2026-12-06, *Still the operator's*). Ruling (l) answered the eleventh. The operator's answers of 2026-12-07 answer thirteen more: the first by (w), the second by (ac), the third by (y), the fourth by (z), the fifth by (aq) and (ar), the sixth by (ah) and (ai), the seventh by (as), with its second half, when B re-pins, provisionally by (az), the eighth by (x), (aa) and (bd), the ninth by (ad), the tenth by (ab), the twelfth by (at), the thirteenth by (af) and the fifteenth by (ae). The fourteenth, the release of each `blocked` Story, is not a choice a ruling settles: it stays the operator's act, Story by Story. What this plan still assumes after 2026-12-07 is listed under *Still the operator's* in the Dream entry "Steward's part of the operator's answers (s) to (bf) is distilled". A Story whose first step depends on one of those stops there until it is answered.

## Outcome

Minted 2026-12-06 from the station Dream's entry of the same date, "Steward's part of the move to BMAD v7 is decomposed", which decomposes steward's share of the operator's rulings (a) to (k) of that day (recorded in the Dream entry before it), and from the Spec pass that minted `spec-pyforge-steward` STEWRD-CAP-191 to STEWRD-CAP-199 (`ready`, no Story until now), registered as FR-65 to FR-73.

## Requirements

- STEWRD-CAP-11: After apply, the BMAD upgrade shall detect clobbered repo-custom surfaces, and on v7 fail by name instead of re-applying.
- STEWRD-CAP-15: The BMAD apply shall lay Skill Forge's skill folders under `.agents/skills/` from its module-set row, as it lays every other module's.
- STEWRD-CAP-16: Before apply, the BMAD upgrade shall list customized installer-owned files, and after apply re-apply each by three-way merge, flagging conflicts (retired 2026-12-12).
- STEWRD-CAP-26: One `bmad-suite` conda metapackage and canonical manifest shall install every active channel product at upstream-aligned pins.
- STEWRD-CAP-40: `recipes/bmad-suite/suite-members.yaml` shall list every channel product by conda name, marking `deprecated: true` the packages removed from SelfExplainML.
- STEWRD-CAP-41: `recipes/bmad-suite/recipe.yaml` shall be a `noarch: generic` metapackage whose `requirements.run` pins each active manifest member at `>=` the resolved upstream version.
- STEWRD-CAP-104: `steward workspace start` shall create a worktree at a conventional scratch path on a new branch off the given source, record it and print the path.
- STEWRD-CAP-117: Estate listings shall be edited in git, with backends and sources named in config so ship path and feed swap without a rewrite.
- STEWRD-CAP-124: `bmad-module-template` shall be an authoring tool, never an installed skill.
- STEWRD-CAP-146: One engine, `SprintLedgerQueryEngine`, shall let an operator, agent or dashboard filter and inspect story and epic telemetry across the tracked ledgers of all eight stations.
- STEWRD-CAP-151: `pixi.toml` shall declare `pyforge-foundry-full` as the union of every PyForge feature, so the fleet's whole dependency closure is one locked artifact.
- STEWRD-CAP-153: Lint and types shall gate the ten `pyforge-*` packages, locally and on the runners alike, through `[tool.ruff]` and `[tool.mypy]` on py314 targets.
- STEWRD-CAP-165: Steward shall declare the protected refs once in `guild-roster.json`, prove the live rulesets match them, and let no session delete what would orphan commits.
- STEWRD-CAP-167: `docs/governance/pin-policy.yaml` shall declare every held package once, so the estate's library and BMAD pins move on one policy-driven, measured, repeatable path.
- STEWRD-CAP-175: Every pytest lane the preflight and CI run shall go under `pytest-xdist` where its tests allow, the serial remainder running alone after it.
- STEWRD-CAP-181: `oracle-map.md` shall name, for every steward capability, its source modules and proving tests, and for every test module a capability or a reason.
- STEWRD-CAP-189: Every environment that solves with the union environment shall join one solve-group, so a shared library resolves to one version and build.
- STEWRD-CAP-191: Every BMAD skill in the skill folders shall come from one tracked module set naming each source, its ref, its skills and its harnesses.
- STEWRD-CAP-192: `_bmad/config.toml` shall be what v7 setup writes from one tracked answers file, `docs/governance/bmad-setup-answers.toml`, holding the five answers of ruling (i).
- STEWRD-CAP-193: Skill Forge shall keep working on a v7 tree as a row of the module set, each station skill still validating.
- STEWRD-CAP-194: The estate's planning store shall be one tracked program tree, `_bmad-output/program-pyforge/`, with nine initiatives, converted by a tracked script.
- STEWRD-CAP-195: Every capability shall keep an id, its Spec's prefix and number, that resolves through the fold of each station's Specs into its initiative ticket.
- STEWRD-CAP-196: The estate shall move BMAD by changing the module set's refs and `bmad-method` >=7.3.0,<8 in one reviewed change, never by an installer choosing versions.
- STEWRD-CAP-197: After the conversion, no workflow, pixi task, script, tracked config, test, skill or persona file shall name a path of the v6 store.
- STEWRD-CAP-198: Each of the nine Frames shall name its seed and what is derived from it by paths that exist after the move.
- STEWRD-CAP-199: The move shall reach `main` as one pull request under one tracked runbook, the merge ending the planning freeze and retiring its check (DW-steward-165-9). Retired 2026-12-27: the one-time cutover shipped, and the spent move scripts left.
- STEWRD-CAP-200: Steward shall rewrite converted history until every converted plan, entry and requirement line passes v7's own rules, clearing no finding by baseline.
- DOCTOR-CAP-18: Doctor shall render a capability's `verified:` line beside the capability and report a `shipped` or `realized` capability that carries none.
- DOCTOR-CAP-88: Doctor's `spec-surface` source shall report each Spec `surface:` glob that matches nothing as a `stale-surface` warning naming the Spec and the glob.
- MARSHL-CAP-310: Marshal shall give each behaviour it added by editing the build skill's files one named home, because no local edit survives a v7 install
- STEWRD-REQ-64 (FR-65): A tracked lock shall name every installed BMAD skill, its source and its ref, the Skills CLI installing exactly that set. ← STEWRD-CAP-191
- STEWRD-REQ-65 (FR-66): Steward shall take v7 setup's five answers, the cleaned `_bmad/` and every override from tracked files, so running setup again yields the same `_bmad/`. ← STEWRD-CAP-192
- STEWRD-REQ-66 (FR-67): Skill Forge's skills shall equal what its module-set row pins beside v7, so each station skill still validates. ← STEWRD-CAP-193
- STEWRD-REQ-67 (FR-68): Steward shall keep every station's plan and status in one tracked program tree, `_bmad-output/program-pyforge/`, converted by a tracked script. ← STEWRD-CAP-194
- STEWRD-REQ-68 (FR-69): Every capability shall keep an id, its Spec's prefix and number, that resolves in every form the estate cited it by before the move. ← STEWRD-CAP-195
- STEWRD-REQ-69 (FR-70): A BMAD move on v7 shall be one reviewed change of pinned refs and `bmad-method` >=7.3.0,<8, judged before and after it lands. ← STEWRD-CAP-196
- STEWRD-REQ-72 (FR-73): Steward shall give the cutover one tracked runbook that orders the merge and runs the way back before it is needed. ← STEWRD-CAP-199

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-11, STEWRD-CAP-15, STEWRD-CAP-16, STEWRD-CAP-26, STEWRD-CAP-40, STEWRD-CAP-41, STEWRD-CAP-104, STEWRD-CAP-117, STEWRD-CAP-124, STEWRD-CAP-146, STEWRD-CAP-151, STEWRD-CAP-153, STEWRD-CAP-165, STEWRD-CAP-167, STEWRD-CAP-175, STEWRD-CAP-181, STEWRD-CAP-189, STEWRD-CAP-191, STEWRD-CAP-192, STEWRD-CAP-193, STEWRD-CAP-194, STEWRD-CAP-195, STEWRD-CAP-196, STEWRD-CAP-197, STEWRD-CAP-198, STEWRD-CAP-199 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 164` (ledger key `epic-164`: in-progress).
