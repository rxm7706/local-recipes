---
title: '44.5: the root contract, CLAUDE.md and the invariants card state the ticket-tree chain'
type: chore
ticket: 5
created: '2026-12-16'
status: done
story: 44-5-the-root-contract-claude-md-and-the-invariants-card-state-the-ticket-tree-chain
spec: spec-pyforge-scribe
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["AGENTS.md", "CLAUDE.md", ".agents/rules/invariants-card.md", ".cursor/rules/invariants-card.mdc", "src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py", "src/shared/packages/pyforge-scribe/tests/meta/test_cutover_wording.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - docs/reference/agents-md-on-trigger.md
  - docs/foundry/capability-id-map.yaml
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/ticket_status.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/files/dream-first-workflow.md.j2
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/files/tiers.md.j2
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/files/portability-contract.md.j2
  - scripts/harness_projection.py
warnings:
  - >-
    Steward Story 165.7 and doctor Story 83.4 read `in-review` in the store on the start commit `f50c5a3519`; the lead
    session's launch message names both as landed on the wave, so they count as met. Every other prerequisite reads
    `done`.
  - >-
    The `bmad:context` block is `bmad-project-context`'s and is not edited by this build: its five lines that the Story
    moves (the seed, the Policy lines on the initiative ticket and the sprint ledger, `fnd:CAP-12`, the `.claude/skills/` path)
    are handed to the lead as exact old and new text, for the attended refresh the operator approves in session
    (ruling (bj)). Until that refresh the guards that read those lines are red on this branch, each naming only a
    block line.
deferred:
  - summary: >-
      The block's Policy line and the card's item 11 still forbid flipping "a ledger `blocked` key"; in v7 the sprint
      ledger is gone and `blocked` is a plan's `status`, so the clause names a key no file holds.
    evidence: |-
      2026-12-16, the build of scribe Story 44.5. `AGENTS.md` line 36 (inside the `bmad:context` block) reads "Never
      flip a ledger `blocked` key, and never dispatch outward work without operator confirmation"; the card
      `.agents/rules/invariants-card.md` item 11 is anchored to it. The Story names neither line; the block moves only
      through `bmad-project-context`. Closes when the Policy line and the card name a plan's `blocked` status.
    location: AGENTS.md:36
    severity: low
  - summary: >-
      The notes page keeps the line "Never switch the active BMAD project of a checkout", which names the retired switch's
      rule; the root contract no longer carries it
    evidence: >-
      2026-12-12, the separate review of Story 44.5. `docs/reference/agents-md-on-trigger.md` line 119 still reads it; the
      page is Story 44.6's (done), and the line stays under the operator's ruling (ao). The next block refresh or a later
      page Story may move it.
    location: docs/reference/agents-md-on-trigger.md:119
    severity: low
---

<intent-contract>

## Intent

The parity module holds none of the v7 rules.

**Approach:** the prose outside the block is rewritten by hand to the ticket-tree chain the on-trigger page (Story 44.6)
already states in full: the station's initiative ticket as the Spec, an entry of its ticket tree as the Story, each
plan's own `status` as the only status with the ladder `draft → ready-for-dev → in-progress → in-review → built →
done`, a `Surface reconcile` line on the initiative's memlog then the scoped stamp, the tiers as the conversion left
them (Tier 3 keeps its path). The card's item 8 names `bmad-agent-po`; `CLAUDE.md` cites prefixed ids and names no
retired file. The two kept `When` cells are reworded once each, the parity module recording old and new text. The
parity module gains a guard for each clause of the Then, each with a mutation case; `test_cutover_wording.py` holds the
seed clause as steward Story 165.7 words it. The block's lines go to the lead as text.

Ledger key: `44-5-the-root-contract-claude-md-and-the-invariants-card-state-the-ticket-tree-chain`. Type / Effort /
Deps: docs / L / marshal:S-139.2, 139.11, 139.17, 139.19, steward:S-164.2, 164.3, 164.4, 164.9 (each `done` on the
start commit), steward:S-165.7 and doctor:S-83.4 (landed, see the warning). Flag: none (documentation).

### Readings this Story makes

1. **The block stays the skill's.** No line between the `bmad:context` markers is edited here. The Story's clauses on
   the seed line, the Policy lines and the block's `.claude/skills/` path and capability citation are met by the
   attended refresh through `bmad-project-context`, for which the hand-back gives each old and new line. The guards are
   written to read the whole root (outside the SKF block), so they name those block lines until the refresh.
2. **The retired launcher is named by what it is, not by its name.** The guard names each repo-root `scripts/` path a
   live line of the root, the card or `CLAUDE.md` names and the tree does not track: the launcher ruling (ao) removed
   is one such path. The module never spells the retired name (the session hook refuses it, and the launch message
   forbids building it from parts). Dream-first item 6 drops "never switch" and states project addressing as marshal
   Story 139.1 left it.
3. **The prefix table** is the `prefixes` list of `docs/foundry/capability-id-map.yaml` (steward Story 164.4). The
   guard over the root, the card and `CLAUDE.md` names a `<PREFIX>-CAP-<n>` whose prefix the list lacks; the same
   check runs over the 44.6 files, as SCRIBE-CAP-27 tags it for both Stories.
4. **An absorbed Spec's old number leaves the line.** `CLAUDE.md`'s "folded from `spec-marshal-token-economy` CAP-22"
   goes; the id map's `provenance` field keeps that number (MARSHL-CAP-195).
5. **The two recorded rewordings** are the Read-on-trigger `When` cells that name `bmad-agent-pm` and
   `bmad-agent-po` (now `bmad-agent-po`, which slices an initiative into epics and stories in v7) and
   that names the CFE scripts folder by its `.claude/skills/` path (now `.agents/skills/`). Each kept cell is read at
   the merge-base with `origin/main` as before; a cell is kept when it is there unchanged or reworded exactly as
   recorded.
7. **The operator's approval** (ruling (bj)): this build session has no operator in it. The commits stay on the lane
   branch; the lead shows the operator the rewritten lines and the refreshed block, with its ledger, before the
   Story's commits land on the wave, and the review session checks them.

## Boundaries & Constraints

**Always:**
- Write each guard's test first and show it red on the untouched module or file.
- Keep the root at most 16,384 bytes and 199 lines, the card at most 2,048 bytes, each card clause anchored.
- Render `.cursor/rules/invariants-card.mdc` with `scripts/harness_projection.py --write`.

**Never:**
- Never edit inside the `bmad:context` markers, the SKF block, the freeze-notice line, a hook, `guild-roster.json`, a
  settings file, a ticket's requirement lines, a memlog, the id map, a ledger, a Dream or another Story's files.
- Never name the retired launcher in a command or a file, nor build its name from parts.

## Acceptance Criteria

**Given** `AGENTS.md` matches the retired-name pattern on 17 lines (12 outside the block, 5 inside); guideline 6's
ladder ends `in-review → done`; the card's item 8 names the initiative ticket, `sprint-status-ledger.yaml` and the memlog;
`CLAUDE.md` names `tickets.toml` once and cites capabilities on four lines; the root cites `fnd:CUTOVR-CAP-12` in the block and
names a skill by a `.claude/skills/` path on ten lines; the root is 15,438 bytes and 184 lines on `f50c5a3519`
**When** the prose outside the block states the ticket-tree chain; guideline 6 reads `draft → ready-for-dev →
in-progress → in-review → built → done`; the card's item 8 names `bmad-agent-po`; the two kept `When` cells are
reworded once each, recorded; `CLAUDE.md` cites prefixed ids and names no retired file; the block's lines go to the
lead
**Then** the parity module exits 0 once the block is refreshed, and exits 1 with a mutation case for each clause:
guideline 6 without `built` between `in-review` and `done`; the Read-on-trigger table not nine rows and one pointer
row; a kept `When` cell moved other than by its recorded rewording; a live line of the root outside the SKF block, of
the card or of `CLAUDE.md` naming a `.claude/skills/` path, an untracked `scripts/` path, or a capability in a colon
or slug form or with an unknown prefix; the root past 16,384 bytes or 199 lines; the card past 2,048 bytes or with an
unanchored clause; the card's item 8 without `bmad-agent-po` or naming the initiative ticket or `sprint-status-ledger.yaml`; the
block carrying `TODO:` or a typed count. `test_cutover_wording.py` requires the seed clause naming the Dream, the
initiative ticket and its memlog, and names the clause that goes missing. `governance-currency` exits 0 on `AGENTS.md`
and `CLAUDE.md` once the block is refreshed
**And** one grep of the retired names over the root's three sections and the three seed templates; the SKF block and
the freeze-notice line byte-identical; every other station's test that reads `AGENTS.md`, `CLAUDE.md` or the card run
before and after, none that passed failing after

**Commands (each verdict read from its exit code):**

- `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` and `pyforge-scribe-live-test`: no failing id that was not
  failing at the start, other than the ids the block refresh turns green (listed in the Result).
- `pixi run --frozen -e pyforge-guild python scripts/governance_currency_check.py --file AGENTS.md` and `--file
  CLAUDE.md`.
- `pixi run --frozen -e pyforge-guild python scripts/harness_projection.py`: exit 0.

</intent-contract>

## Binding

- Capability: SCRIBE-CAP-27 (SCRIBE-CAP-29, SCRIBE-CAP-30 and SCRIBE-CAP-32 hold); FR-16; no AD moves.
- Dream: `docs/dreams/pyforge-scribe.md`, the entries of 2026-12-06 and 2026-12-07 on the move; rulings (n), (ae),
  (ah), (ai), (aj), (ak), (ao), (as), (bd), (be), (bj) in `docs/dreams/pyforge-steward.md`.
- Epic: Epic 44, wave 2 of the execution branch; branch `v7-w2-scribe-g`, cut from the wave tip `f50c5a3519`.
- Bar: operator ruling (p), 'One bar (Recommended)', as the lead session reads it for converted lanes.
- Spec surface, ledger key, the initiative's lines, the block refresh and `done`: the lead session's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

Built on `v7-w2-scribe-g` (2026-12-16); evidence under the lane's log folder (`start/`, `red/`, `final/`, `final2/`,
`sim/`, `readers-before/`, `readers-after/`).

- **Measured Given:** 17 matching lines in the root (12 outside the block, 5 inside), ten `.claude/skills/` lines, one
  capability in the root (the colon-form citation of CUTOVR-CAP-12, in the block), four in `CLAUDE.md`, as the Story counts. The root was 15,438
  bytes and 184 lines on `f50c5a3519` (the Story's 15,022 and 183 predate the freeze line); it is 15,873 and 184 now.
  The card is 1,541 bytes.
- **The block:** not edited (byte-identical to `f50c5a3519`, as are the SKF block and the freeze line). With the five
  block lines the hand-back proposes applied in a scratch clone, the parity and cutover modules pass whole (218
  passed) and `governance-currency` exits 0 on `AGENTS.md` and on `CLAUDE.md` (`sim/`); the root is then 16,099
  bytes and 184 lines.
- **Bar (start → final):** scribe package half 572 passed, 5 skipped → the same; live half 403 passed, 1 skipped →
  418 passed, 16 failed, 1 skipped. The 16 are the guards that read the block until its refresh: 13 of
  `test_cutover_wording.py` (every id of the module but the plant-free ones) and 3 of the parity module
  (`test_every_invariants_card_clause_maps_to_an_agents_md_anchor`,
  `test_anchor_check_reds_an_unanchored_clause_and_a_dropped_phrase`,
  `test_no_live_root_line_names_a_retired_path_step_or_capability_form`). `test_station_exclusions_only_shrink.py` 18
  passed both; `test_station_tests_trigger_map.py` the same 7 ids red both, one new line inside the red
  `test_every_read_and_declared_glob_fires_its_job`: `scribe_live` reads `docs/foundry/capability-id-map.yaml` (the
  prefix table). `tests/scripts/test_governance_currency_check.py` the same one id red both; the projection tests 8
  passed both. `governance-currency` 10 → 6 findings: `AGENTS.md` 5 → 1 (line 26, in the block), `CLAUDE.md` 0.
- **The And's grep:** none in the root's three sections; three lines in marshal's templates (deferred above).
- **Depth-2 clone:** the kept-row test skips (no `origin/main`), as designed; nothing else moves.

### Reviews and `done`, 2026-12-12 (the lead session)

One separate review, in a session apart from the build (reviewer `a6a41e093dee351ac`, lane `v7-w2-scribe-g`,
`f50c5a3519..782d80de50`, judged with the five block lines applied in a clone), passed the Story as built plus the five lines
and sent nothing back, so `review_loop_iteration` is 1.

Measures, as the reviewer took them. The script that writes the five lines changes only `AGENTS.md` lines 19, 26, 27, 32 and 42,
inside the `bmad:context` block (lines 14 to 56), and exactly the five texts; the root is then 16,099 bytes. With them the
parity and cutover modules pass (218) and the scribe live half passes whole (434 passed, 1 skipped, exit 0). Of 21 mutants and
plants every one was killed; the guards never spell the launcher. The freeze line is byte-identical, the Skill Forge block is
identical, the card is 1,541 bytes, the projection check exits 0, and no rule is lost (each moved line traced).
`governance-currency` goes from 10 to 6 findings and, with the block, to 5 (`AGENTS.md` 0). The other stations' readers of the
root fail on the same ids before and after; the scribe package half is 572; the live half's 16 red ids are the builder's, the
guards that read the unrefreshed block; the ratchets are the same. The review noted two things for the refresh: the provenance
line (line 15) is re-stamped by the skill, and line 3's wording is the builder's, since no ruling words it.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words), and the operator's ruling:
1. The operator approved the five lines and the whole refreshed block in session, ruling (cf): 'Approve all five (Recommended)'.
   The lead session ran the refresh through `bmad-project-context` and committed it as `6e256e493c` (the provenance line
   re-stamped); the scribe live half then read 434 passed, as the lead session recorded it on landing.
2. The builder's two decisions are accepted: the root-line guard reads any untracked `scripts/` path of the repository root (and
   never spells the launcher), and the first two plan commits keep the archived criteria's wording that named the retired launcher,
   since history is left as it is; the final plan describes it.
3. The review's two low notes stay: the Policy line and the card's item 11 keep the phrase "ledger `blocked` key" until the next
   block refresh (the plan's second entry), and the plan's history commit `a97eea1b6e` spells the launcher (left).
4. SCRIBE-CAP-27's tags read built, by the decision line of this close on the scribe memlog: five of (unbuilt; Story 44.5) and
   the one of (unbuilt; Stories 44.5 and 44.6); the tags naming Story 44.7 are not touched.

Landed on the wave's branch by cherry-pick: lane `v7-w2-scribe-g`, 8 picks, `6108c12a5d` (the plan, ready for dev) to `053a8d8d1d`
(the plan in review); then the refresh `6e256e493c`.

Stays open: three deferral entries (one medium and two low). No operator-run proof is owed: the approval and the refresh are done.

## Spec Change Log

- 2026-12-16: minted on branch `v7-w2-scribe-g` from the Story's text in `tickets.toml`, released by ruling
  (cb), 'Release all 75 (Recommended)', and by the lead session's launch message. Status `draft`, then
  `ready-for-dev` with the readings above.
- 2026-12-16: `in-progress`; the parity module's guards and the seed clause are written red first.
- 2026-12-16: `in-review`. Built and committed; the Result holds the evidence, two `deferred:` entries are added, and
  the archived criteria below name the retired launcher by description only.
- 2026-12-12: `done`, closed by the lead session after one separate review that passed it (`review_loop_iteration` is 1), the
  operator's approval of the five block lines and the refresh that landed as `6e256e493c`. One entry is added, and the Result's
  last part holds the review, the lead session's decisions and what stays open.

## Criteria (Story 44.5)


**Type:** docs • **Effort:** L • **Deps:** marshal:S-139.2, marshal:S-139.11, marshal:S-139.17, marshal:S-139.19,
steward:S-164.2, steward:S-164.3, steward:S-164.4 (the prefix table), steward:S-164.9 (the skills' real paths),
steward:S-165.7 (words the seed clause), doctor:S-83.4 (builds the reconcile line) • **FR/AD:** spec-pyforge-scribe
SCRIBE-CAP-27 (amended 2026-12-06 and 2026-12-07; the clauses tagged for this Story); SCRIBE-CAP-29, SCRIBE-CAP-30 and
SCRIBE-CAP-32 hold with no text change; FR-16 (amended with SCRIBE-CAP-27); no AD moves **Flag:** none
(`spec-feature-flag-governance` Q1: documentation) **Surface:** `AGENTS.md`, `CLAUDE.md`,
`.agents/rules/invariants-card.md`, `.cursor/rules/invariants-card.mdc` (rendered by `scripts/harness_projection.py`),
`src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py`,
`src/shared/packages/pyforge-scribe/tests/meta/test_cutover_wording.py` **Given** `AGENTS.md` matches the pattern on
17 lines: 12 in hand-edited prose (Dream-first items 1, 2, 4, 5 and 6, behavioural guidelines 6 and 7, the two tier
lines, pre-PR items 5 and 6, and one Read-on-trigger row) and 5 inside the `bmad:context` block (the line on the seed,
the Policy lines on the initiative ticket, the sprint ledger and `implementation-artifacts/`, and one pitfall).
Guideline 6's ladder is `draft → ready-for-dev → in-progress → in-review → done`. The card's item 8 names the
initiative ticket, `sprint-status-ledger.yaml` and the memlog. `CLAUDE.md` names `tickets.toml` once.
`test_cutover_wording.py` requires the seed clause "Dream plus memlog". The root was 15,022 bytes and 183 lines on
2026-12-07 at `0c3827120e`, before the freeze-notice line the planning change of that date adds (rulings (s) and (t)).
Counted the same day: the root cites one capability, `fnd:CUTOVR-CAP-12`, inside the block, and `CLAUDE.md` cites
capabilities on four lines, one of them an absorbed Spec's old number (`spec-marshal-token-economy` CAP-22); the root
names a skill by a `.claude/skills/` path on ten lines (one in the block, one kept `When` cell, eight `root:` lines of
the SKF block); Dream-first item 6 ends "never switch", which names the retired launcher under `scripts/` [its name
elided here]; and pre-PR item 5 states the spec-surface reconcile as a memlog line on each governing Spec **When** the
prose outside the block is rewritten by hand to the ticket-tree chain (a Dream entry; the station's initiative ticket
as the Spec; a ticket-tree entry as the Story; each plan's `status` as the only status; the tiers as steward Story
164.3 leaves them); guideline 6 reads `draft → ready-for-dev → in-progress → in-review → built → done`, with `built` a
build's last status and marshal marking `done`, as the one status table of marshal Story 139.11 states it; the root's
§ Dream-first workflow, § The tiers and § Portability contract name the same chain as marshal's seed templates of
those names once marshal Story 139.17 has moved them; the block is refreshed through `bmad-project-context` and shown
whole to the operator before it lands; the hand-edit rule is worded as ruling (n) has it, the Policy line through the
skill: a container ticket's requirement and invariant lines are never edited by hand and change through
`bmad-agent-po`, which records the decision in the ticket's `.memlog.md` first; the card's item 8 reads, in substance,
"Never hand-edit a container ticket's requirement or invariant lines or the `bmad:context` block; change a ticket's
lines through `bmad-agent-po`, which records the decision in its `.memlog.md` first", and the `CLAUDE.md` line
follows; and the one kept `When` cell that names two removed skills is reworded once, the parity module recording its
old and its new text. By the operator's rulings of 2026-12-07: every live capability citation in the root, the card
and `CLAUDE.md` reads `<PREFIX>-CAP-<n>`, with the prefix the table of steward Story 164.4 gives the capability's
Spec, cited there and not copied ((aj), "v7.2 ids everywhere (Recommended)", and (be), "Prefix every Spec"), an
absorbed Spec's old number staying a dated provenance note or leaving the line; no line names a skill by a
`.claude/skills/` path ((bd), "One real tree for everything"): the block's line moves with the block, the kept `When`
cell that names one is reworded once, a second recorded rewording, and the eight `root:` lines of the SKF block move
only through `skf-export-skill`, each when its station's skill is exported again (scribe's in Story 44.11), so this
Story leaves them; Dream-first item 6 names no retired launcher under `scripts/` [its name elided here] ((ao), "Remove
it (Recommended)"; marshal Story 139.17 removes the script and steward Story 165.8 its hook row) and states project
addressing as marshal Story 139.1 leaves it; pre-PR item 5 states the reconcile as a `Surface reconcile` line on the
initiative's memlog and then the scoped stamp, as doctor Story 83.4 builds it ((ak), "Line on the initiative memlog
(Recommended)"); the seed clause names the Dream, the station's initiative ticket and that ticket's memlog ((as),
"Dream, ticket and its memlog (Recommended)"); the tier line and the Policy line on `implementation-artifacts/` keep
that path ((ae), "Stays, add fresh-machine Story (Recommended)"); where the rewritten prose counts or lists
initiatives it counts the guild's with the eight stations' ((ah) and (ai)); and the freeze-notice line is neither
reworded nor removed here **Then** the parity module exits 0, and exits 1 with a mutation case for each clause: when
guideline 6 lacks `built` between `in-review` and `done`; when the Read-on-trigger table is not nine rows and one
pointer row; when a kept `When` cell moves other than by one of its two recorded rewordings; when a live line of the
root outside the SKF block, of the card or of `CLAUDE.md` names a skill by a `.claude/skills/` path, names the retired
launcher under `scripts/` [its name elided here], or cites a capability in a colon or slug form (`spec-<slug>:CAP-n`,
`spec-<slug> CAP-n`, `fnd:CAP-n`) or with a prefix the table of steward Story 164.4 does not hold; when the root
passes 16,384 bytes or 199 lines; when the card passes 2,048 bytes or carries a clause no `AGENTS.md` section anchors;
when the card's item 8 does not name `bmad-agent-po`, or names the initiative ticket or `sprint-status-ledger.yaml` as
a file not to hand-edit; or when the block carries a `TODO:` or a typed estate count. `test_cutover_wording.py` holds
the seed clause as steward Story 165.7, which re-points the foundry seed and the Frames, words it, naming the Dream,
the initiative ticket and its memlog (ruling (as)), and fails naming a clause that goes missing. `pixi run -e
pyforge-guild governance-currency`, as marshal Story 139.19 leaves it, exits 0 on `AGENTS.md` and `CLAUDE.md` **And**
one grep of the retired names over the three root sections and over `dream-first-workflow.md.j2`, `tiers.md.j2` and
`portability-contract.md.j2` finds none in either; no line of the root, the card or `CLAUDE.md` names `bmad-agent-po`,
`bmad-agent-po`, `bmad-agent-po`, `tickets.toml`, `sprint-status-ledger.yaml`, `sprint-ledger-sync` or the Tier-3 feed
as a step to take; the SKF block is byte-identical unless `skf-export-skill` re-exported it; the block's provenance
line is re-stamped by the skill; every other station's test that reads `AGENTS.md` is run on the branch head before
and after this Story, none that passed before fails after, and the Story's evidence names each that was red before
with the unlanded Story that makes it red (ruling (p)); the freeze-notice line is counted in the root's caps and is
byte-identical to the branch head's; the citations follow the same table as steward Story 165.13, which takes the live
citations of the rest of the estate; and, before the Story's commit, it shows the operator the rewritten lines and the
whole refreshed block with its ledger, the form of ruling D82, and stops until the operator approves them in that
session (operator ruling 2026-12-10 (bj), 'You, in the Story's session (Recommended)', which closes the Spec memlog's
question OQ-CAP-27-3); the separate review session then checks them **Status:** backlog (released by the operator on
2026-12-11; Story 44.5 also waits on marshal Stories 139.2, 139.11, 139.17 and 139.19, steward Stories 164.2, 164.3,
164.4, 164.9 and 165.7 and doctor Story 83.4)
