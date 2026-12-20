---
title: '37.1: Team memory moves into hubs, and what a check or a doc already holds is archived'
type: chore
ticket: 1
created: '2026-11-28'
status: done
difficulty: 'large'
story: 37-1-team-memory-moves-into-hubs
spec: spec-pyforge-scribe
surface:
  - .claude/memory/MEMORY.md
  - .claude/memory/README.md
  - .claude/memory/hubs/**
  - .claude/memory/feedback/**
  - .claude/memory/project/**
  - .claude/memory/reference/**
  - archive/.claude/memory/**
  - AGENTS.md
  - CLAUDE.md
  - docs/reference/agent-memory-lifecycle.md
  - docs/how-to/station-cli-operations.md
  - docs/how-to/configure-your-coding-agent.md
  - docs/how-to/launch-a-cost-saving-interactive-session.md
  - docs/reference/station-cheat-sheet.md
  - docs/map.yaml
  - docs-site/src/content/dossier/dossier.yml
  - docs/foundry/capability-ledger.yaml
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/research/team-memory-read-2026-11-28.md
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-37-1-team-memory-moves-into-hubs.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - .claude/memory/README.md
  - .claude/memory/MEMORY.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-and-the-seed/tickets/story-a-test-holds-the-team-memory-index-plan.md
  - docs/dreams/pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** Every session imports `.claude/memory/MEMORY.md`. On 2026-11-28 it held 171 lines and about 36 KB
(roughly 9,000 tokens) for 147 records, one line each, and had grown 52 lines in five days. It is the third rise in
seven weeks (208 to 79 on 2026-10-12, 141 to 108 on 2026-11-13). Each landing of that week captured a "Traps met …"
episode and a "… LANDED" receipt. A read of all 147 records the same day (the research file below) found: feedback's
316 items reduce to 215 distinct rules in 38 duplicate clusters; 87 rules are already enforced by a check or stated
in a governed document; 6 items are false on main and 5 contradict another; 68 of the 83 project and reference
records are landing receipts, superseded session closes or rulings with a durable home; 5 operator asks are
recorded only in records that would move (the story's review found three more).

**Approach:** Apply the read, as the operator ruled on 2026-11-28 ("Two-tier hub index", "Archive them", "Stop
writing them").

- Write the evidence of the read to `planning-artifacts/research/team-memory-read-2026-11-28.md`: the per-item table
  of feedback (id, source, topic, class, duplicate cluster, enforcing check, documenting file, distilled rule), the
  per-record table of project and reference (kind, still true, evidence, durable home, recommendation), and the
  external citations. That file is this story's manifest.
- Fold first: the operator asks recorded only in records that move (five found by the read, three more by its
  review) go into
  `project/operator-inbox-as-of-2026-09-19-the-asks-a-session-cannot-cl.md` (delete the six merged branches on
  origin; delete `~/.local/share/pyforge/stray-patches-2026-10-16/`; push the 29 local-only twin tags through the
  content gate; publish nic 0.17.0; decide the EGM 60-of-918 sample and STW-D-F1), each re-verified before it is
  written.
- Archive with `git mv` to `archive/.claude/memory/<type>/`: every trap episode (`feedback/traps-met-*.md`), every
  landing receipt and superseded session close, every ruling whose durable home the manifest names, and every
  feedback record whose rules a check or a governed document already holds. A record a live surface cites stays.
- Write one record per distinct reusable rule that is not already held elsewhere, duplicates merged into one, each
  record naming the archived episodes it came from (`archive/.claude/memory/feedback/<file>.md`, item number).
  Correct the false items; settle each contradiction against the code and say which side held.
- Write the hubs under `.claude/memory/hubs/`: one per topic of the read, plus the three type hubs `feedback`,
  `project` and `reference`. Each hub has a title, a "Read when" line and a `## Entries` section with one line per
  record, `- [<slug>](../<type>/<slug>.md) — <the rule, not the episode>`.
- Rewrite `MEMORY.md` to list the hubs under its `## Feedback`, `## Project` and `## Reference` headings, each line
  saying when to read the hub. The `reference` hub's line names `fleet-landing-pass-liveness`, which a CFE meta-test
  requires the index to carry.
- `README.md` describes the two tiers, the measure (the tokens every session pays; Claude Code truncates only auto
  memory's own `MEMORY.md`, an `@` import loads whole and warns past 200 lines) and the rule that a landing receipt
  or a trap episode is not a record. `AGENTS.md` § Team memory and `CLAUDE.md` § Team Memory say the index lists hubs
  and when to open one.

Ledger key: `37-1-team-memory-moves-into-hubs`. Type / Effort / Deps: chore / L / none.

### Living CAP citations

- `spec-pyforge-scribe` SCRIBE-CAP-36 (minted 2026-11-28; FR-55): the two-tier index and its record rule. Pruning stays as
  `.claude/memory/README.md` § When to prune says: humans decide; the operator decided this one on 2026-11-28, and the
  form is archive.

## Boundaries & Constraints

**Always:**
- Move with `git mv`; read every record's body before moving it; re-verify a claim before writing it into a record.
- Keep the path of every record a live surface cites (an instruction file, a test, a script, a docs page, a live
  Spec's surface list): the records `AGENTS.md` names,
  `project/2026-09-29-operator-ruling-a-test-only-cfe-fix-that-was-alre.md`,
  `project/2026-11-06-operator-rulings-on-wiring-the-seven-start-tools.md` (mason spec-42-1's surface),
  `reference/fleet-landing-pass-liveness.md` and `reference/bmad-loop-escalation-and-landing-traps.md`.
- New records use the frontmatter `CaptureRecord.to_frontmatter` writes (`name`, quoted `description`, nested
  `metadata.type`).

**Never:**
- Do not delete a record.
- Do not move a record that carries an operator ask no other live record states.
- Do not rewrite a memlog or another dated record to name a moved record's new path; `archive/<original path>` keeps
  the old path readable.
- Do not edit `reference/bmad-loop-escalation-and-landing-traps.md` (a docs-currency source; an edit stales its page).

</intent-contract>

## Acceptance Criteria

- **AC1 — The live tree passes the index test** (Story 37.2's):
  `PYTHONPATH=src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py -q` exits 0.
- **AC2 — The imported index is small.** `wc -l < .claude/memory/MEMORY.md` prints a number no greater than 60, and
  `grep -c '](hubs/' .claude/memory/MEMORY.md` equals `ls .claude/memory/hubs/*.md | wc -l`.
- **AC3 — Nothing was deleted.**
  `git diff -M --diff-filter=D --name-only $(git merge-base origin/main HEAD) HEAD -- .claude/memory archive/.claude/memory | wc -l`
  prints 0.
- **AC4 — Every cited record kept its path.** Each path the Always list names exists under `.claude/memory/`, and
  `pixi run -e pyforge-guild governance-currency` exits 0.
- **AC5 — The CFE liveness meta-test still passes.**
  `pixi run --frozen -e pyforge-guild python -m pytest .claude/skills/conda-forge-expert/tests/meta/test_operator_liveness_instructions.py -q` exits 0.
- **AC6 — The instruction surface agrees.**
  `PYTHONPATH=src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q` exits 0.

## Binding

- Parent capability: `spec-pyforge-scribe` SCRIBE-CAP-36 (minted 2026-11-28); FR-55.
- Dream: `docs/dreams/pyforge-scribe.md` § Realization log, the 2026-11-28 entry.
- Epic: Epic 37. Ledger key `37-1-team-memory-moves-into-hubs`, minted `in-progress` (built in the chain PR).
- Deps: none. Stories 37.2 and 37.3 depend on it; marshal Story 128.1 lands in the same PR.

## Spec Change Log

- 2026-11-28: minted with Epic 37.
- 2026-11-28 (review round 1): the cited-path rule is narrowed to live surfaces (an instruction file, a test, a script, a docs page, a live Spec's surface list); a dated record that cites a moved one is not rewritten and resolves at `archive/<original path>`. Surface gains the pages docs-currency re-verified and the capability-ledger row `pyforge steward cutover plan --append` wrote for SCRIBE-CAP-36.

## Review findings (round 1, 2026-11-28)

- **Major, three operator asks lost.** The pixi trampoline upstream report, archiving `OT-FT-CDO/auto-recipe` and the Nebari upstream filings lived only in records this story archived. Fixed: re-verified open on 2026-11-28 and added as inbox items (15) to (17).
- **Major, two new records false on main.** The nodejs pin advice (target-version-check fails any feature but `node` that declares nodejs) and a bare `dispatch_land_finalize` with no arguments. Fixed in place.
- **Major, the cited-path wording.** 15 moved records are still cited by done story specs, research files and memlogs. Fixed by narrowing the rule (Spec Change Log above, the Dream entry and the Epic's boundary).
- **Minor, content.** The pytest-split record contradicted itself; the pre-run record widened the ROOT_HANDOFF_INPUTS rule; the durations-path record left the remaining space-form sites unexplained; the inbox description called closed items open and missed a seventh merged branch. Fixed. The reviewer's note that a memlog record cites missing item numbers did not reproduce: every `**Source:**` item number resolves in its archived file.
- **Minor, CFE liveness test.** `test_memory_index_links_fleet_landing_pass_liveness` now passes on the reference hub line's mention, not a link; the record is linked from `hubs/reference.md`. Accepted: the test's intent, the index naming the liveness record, holds.

## Criteria from v6 epics.md (Story 37.1)

As a session starting in this repository,
I want the imported team-memory index to list a few hubs that each say when to read them,
So that every session stops paying for 147 records it will not use, and a lesson is found by its topic.

**Type:** chore • **Effort:** L • **Deps:** — • **FR/AD:** FR-55 (SCRIBE-CAP-36); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1, a chore: checked-in records are moved and indexed; no runtime branch)
**Surface:** `.claude/memory/MEMORY.md`, `.claude/memory/README.md`, `.claude/memory/hubs/*.md`, `.claude/memory/feedback/*.md`, `.claude/memory/project/*.md`, `.claude/memory/reference/*.md`, `archive/.claude/memory/**`, `AGENTS.md`, `CLAUDE.md`, `docs/reference/agent-memory-lifecycle.md`, `docs/how-to/station-cli-operations.md`, `docs-site/src/content/dossier/dossier.yml` (the team-memory sentence), `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/research/team-memory-read-2026-11-28.md`
**Spec:** `planning-artifacts/specs/spec-37-1-team-memory-moves-into-hubs.md`
**Given** 147 records indexed one line each in `MEMORY.md`, 29 of them trap episodes and 35 landing receipts, with 87 rules a check or a doc already holds, 6 items false on main and 5 contradicting another
**When** the read of 2026-11-28 is applied
**Then** `MEMORY.md` lists only hubs under its three type headings, each hub line saying when to read it, and every live record is linked from exactly one hub
**And** each trap episode and each landing receipt is archived with `git mv`, the episode's reusable rules becoming one record each, duplicates merged
**And** a record whose rule a check enforces or a governed document states is archived unless a live surface cites it; the false items are corrected and each contradiction is settled against the code
**And** every operator ask recorded only in a record that moves is in the operator inbox record first (the read found five, its review three more), and `README.md`, `AGENTS.md` and `CLAUDE.md` describe the two tiers and the measure (tokens every session pays, not a truncation)
**Status:** done

## Covers (v7 ids)

Added 2026-12-18 by scribe Story 45.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `SCRIBE-CAP-36`. Restored on the evidence of `archive-v6/epics.md` line 1515, the archived Story's `**FR/AD:**` field: FR-55 (CAP-36); no AD moves.

Added 2026-12-18 by scribe Story 45.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `SCRIBE-REQ-22` (FR-55). Restored on the evidence of `archive-v6/epics.md` line 1515, the archived Story's `**FR/AD:**` field: FR-55 (CAP-36); no AD moves.
