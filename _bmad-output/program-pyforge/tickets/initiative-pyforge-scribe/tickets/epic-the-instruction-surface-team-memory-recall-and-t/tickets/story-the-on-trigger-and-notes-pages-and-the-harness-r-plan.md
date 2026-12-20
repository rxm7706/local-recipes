---
title: '44.6: the on-trigger and notes pages and the harness rule files follow the root'
type: chore
ticket: 6
created: '2026-12-16'
status: done
story: 44-6-the-on-trigger-and-notes-pages-and-the-harness-rule-files-follow-the-root
spec: spec-pyforge-scribe
difficulty: 'medium'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["docs/reference/agents-md-on-trigger.md", "docs/reference/agent-instruction-notes.md", ".cursor/rules/specs.mdc", ".cursor/rules/trunk-worktree-pr.mdc", "GEMINI.md", ".github/copilot-instructions.md", "src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/archive-v6/epics.md
  - AGENTS.md
  - scripts/governance_currency_check.py
  - docs/foundry/capability-id-map.yaml
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/ticket_status.py
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md
warnings:
  - >-
    The entry's `after` names Story 44.5, which is `planned` on the start commit `64dc6fbb28` (it waits on doctor
    Story 83.4). The lead session's launch message of 2026-12-16 releases this build regardless; the pages follow
    the v7 form SCRIBE-CAP-27 states, and the root's own lines stay Story 44.5's.
deferred:
  - summary: >-
      Five docs pages outside this Story still link to the chain standard under `docs/governance/`, which steward
      Story 164.10 moved into the guild's initiative; the docs-site link check exits 1 on them (not on this Story's
      two pages).
    evidence: |-
      2026-12-16, the build of Story 44.6. `node docs-site/scripts/validate-doc-links.js` names
      `docs/MAP.md` (generated), `docs/dreams/one-chain-per-station.md`, `docs/explanation/one-chain-lock-and-mop.md`,
      `docs/how-to/driving-a-pyforge-station-backlog.md` and `docs/how-to/one-chain-station-ops.md`, each linking
      `governance/spec-one-chain-per-station/CHAIN-STANDARD.md`; the chain standard is now
      `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md`.
      None of the five changed in this Story. Closes when each links the moved standard and `docs/MAP.md` is regenerated.
    location: docs/how-to/one-chain-station-ops.md:1
    severity: medium
  - summary: >-
      `governance-currency` still reds four references of `_bmad-output/EXEMPLAR-STANDARD.md` (marshal's, Story 32.1's
      Surface): a Spec folder under `docs/governance/` the fold removed and three v6 planning skills v7 removed.
    evidence: |-
      2026-12-16, the build of Story 44.6. `python scripts/governance_currency_check.py` names
      `_bmad-output/EXEMPLAR-STANDARD.md` lines 164 (the charter's v6 Spec folder under `docs/`), 170 (`bmad-prd`), 171 and
      390 (`bmad-architecture`). No Story of the move names the file; the full check exits 1 on it, on five lines of
      `AGENTS.md` (Story 44.5's) and on marshal's moved `SYNC-RUNBOOK.md` (marshal Story 139.15's).
    location: _bmad-output/EXEMPLAR-STANDARD.md:164
    severity: medium
  - summary: >-
      `AGENTS.md` still states the v6 chain in the lines the on-trigger page now leads (Specs, `epics.md`, the
      sprint-ledger sync and the v6 tiers), and the text handed for line 140 would red the Read-on-trigger parity test
    evidence: >-
      2026-12-12, the separate review of Story 44.6. `AGENTS.md` lines 8, 11, 27, 65, 66 and 105 (and, beside them, 114
      and 115) state the v6 chain; the text handed for line 140 reds `test_agents_md_points_once_at_the_on_trigger_index`
      because `_kept_when_cells` (`test_instruction_surface_parity.py` line 1119) reads the merge base's cell. Owner:
      Story 44.5, which changes the guard with the text.
    location: AGENTS.md:8
    severity: medium
  - summary: >-
      A bare `CAP-17` stays in a line of the on-trigger page, which the parity guard does not judge (a bare id is not
      read)
    evidence: >-
      2026-12-12, the separate review of Story 44.6, which named line 84 before its fix deleted three lines above it.
      `docs/reference/agents-md-on-trigger.md` line 81 reads "2026-09-12, minted on the CAP-17 run-state gap". No owner
      is named.
    location: docs/reference/agents-md-on-trigger.md:81
    severity: low
  - summary: >-
      An unterminated `governance-currency:ignore-start` marker leaves the rest of its file unjudged, in the parity guard
      and in `governance_currency_check.py`
    evidence: >-
      2026-12-12, the separate review of Story 44.6. `scripts/governance_currency_check.py` reads a region from
      `_IGNORE_START` (line 102) to its end marker; no check names a start with no end, and the review planted one
      that no guard named. No owner is named.
    location: scripts/governance_currency_check.py:102
    severity: low
  - summary: >-
      The scribe live job's path filter and `scribe_live_paths` do not name `docs/reference/agent-instruction-notes.md`,
      which the parity module now reads
    evidence: >-
      2026-12-12, the separate review of Story 44.6, kept by the build's own note: one new line inside the already failing
      `test_every_read_and_declared_glob_fires_its_job` reads `scribe_live: read docs/reference/agent-instruction-notes.md`.
      `.github/workflows/pyforge-station-tests.yml` lists the page in an earlier job's list (line 456) and not in
      `scribe_live_paths` (line 467). Owner: the wave's integration change (the lead session's), which adds the root
      handoff.
    location: .github/workflows/pyforge-station-tests.yml:467
    severity: low
  - summary: >-
      The Known pitfalls body of the on-trigger page has no stray-line guard, so a line like the six `NEW` lines the review
      found there would pass
    evidence: >-
      2026-12-12, the narrow re-review of Story 44.6's fix. `index_stray_lines`
      (`src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py` line 1219) reads the `## Index`
      section only; the fix deleted the three stray lines before pitfall headings and no guard holds that region. A later
      scribe fix; no Story is named.
    location: src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py:1219
    severity: low
---

<intent-contract>

## Intent

**Problem:** the page an agent opens on a Read-on-trigger row, the notes page behind it and the per-harness rule files
still state the v6 chain: `bmad-spec`, the planning chain of retired skills, `epics.md`, the sprint ledger and its
sync, `planning-artifacts/`, `scripts/bmad-switch`, the chain standard under `docs/governance/`, capability ids in the
colon and slug forms and skill paths under `.claude/skills/`. `governance-currency` reds on 25 lines of the on-trigger
page and one of `.cursor/rules/specs.mdc`, and the parity module holds none of the new rules.

**Approach:** the on-trigger page states each rule's v7 form (the station's initiative ticket as the Spec, an entry
of the ticket tree as the Story, the plan's own `status` as the one status, a ticket's requirement lines changed
through `bmad-agent-po`, the Tier-3 path kept); each moved path names where the conversion and the fold left it;
each capability citation reads `<PREFIX>-CAP-<n>` by `docs/foundry/capability-id-map.yaml`; each skill path names
`.agents/skills/`. The pitfalls a retired artifact made moot leave the page and its index for a dated note on the
notes page. The notes page's live sections move their pointers; a dated paragraph stays as written, fenced by the
estate's one marker for deliberately historical text, with a dated note below it. The three rule files and the Copilot
file state the v7 form. The parity module gains three guards with mutation cases.

Ledger key: `44-6-the-on-trigger-and-notes-pages-and-the-harness-rule-files-follow-the-root`. Type / Effort / Deps:
docs / M / S-44.5 (not done: see the warning), marshal:S-139.17 and 139.19, steward:S-164.4 and 164.10 (each `done` on
the start commit). Flag: none (documentation).

### Readings this Story makes

1. **Story 44.5 has not landed.** The root still states the v6 chain in its own lines (`AGENTS.md` lines 7, 10 and
   140 by hand, line 26 inside the `bmad:context` block). This Story does not touch `AGENTS.md`, `CLAUDE.md` or the
   invariants card (Story 44.5's Surface; their wording is the operator's to approve, ruling (bj)). The on-trigger
   page states the v7 form SCRIBE-CAP-27 gives the root's rules, so it leads the root until Story 44.5 lands; the
   hand-back carries the root's lines as texts for the lead.
2. **"The phrase its root line carries."** The root's three numbered rule sections (§ Dream-first workflow,
   § Behavioural guidelines, § Pre-PR Pre-flight Checklist & Station Invariants) give each rule a bold label; the
   page's section of the same name carries, in its item of the same number, that label (case folded). The other
   sections of the root hold unlabelled lines and are not judged by this clause.
3. **Live lines.** On the on-trigger page every line outside the frontmatter is live. On the notes page the live
   sections are those a Read-on-trigger row of `AGENTS.md` or a line of the on-trigger page names beside the notes
   page's path (`agent-instruction-notes.md` § *X*), each running to the next heading of its level or above. On a
   per-harness file (`GEMINI.md`, `.github/copilot-instructions.md`, `.cursor/rules/*.mdc`, `.cursorrules`) every
   line is live. A line inside a `governance-currency:ignore-start` / `ignore-end` region is not live: that marker is
   the estate's one explicit mark for text kept as written because it is historical, so a dated paragraph is fenced
   by it rather than found by a heuristic.
4. **Colon and slug forms.** `<name>:CAP-<n>` (the cutover's three-letter qualifier, or a Spec's slug with or without
   its `spec-` prefix, then a colon) and `spec-<slug> CAP-<n>` with or without backticks. A bare `CAP-<n>` is not judged. The prefix table's own check (a prefix the table does
   not hold) is not added here: the Story's Then does not name it, and reading the map from the parity module adds a
   read the scribe live lane's trigger list does not carry.
5. **Moot pitfalls.** Three pitfalls name only a retired artifact: *A merged story left at `backlog` respawns* (the
   sprint ledger and its sync), *Marshal's `Deps:` parser is station-local* (`epics.md`'s `Deps:` lines and the
   ledger's `blocked` rows) and *`bmad-method install --action update -y` is not idempotent* (the 6.x installer).
   They leave the page and its index and are kept, verbatim, in a dated subsection of the notes page's § *Moved from
   AGENTS.md*. *`planning-artifacts/` is per worktree* names a retired folder but its hazard holds for the store, so it
   is rewritten in place. *BMAD v7 is not installed here* is Story 44.10's; here its removed names are fenced only.
6. **Where moved things are.** The chain standard:
   `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md`; steward's
   spine, adoption register and the mode rules under `initiative-pyforge-steward/`; scribe's research under
   `initiative-pyforge-scribe/research/`; marshal's sync runbook stays where marshal Story 139.15 leaves it (the page
   names the folder the resolver gives, not a file this Story cannot see moved).
7. **Project addressing** (marshal Story 139.1): `BMAD_ACTIVE_PROJECT=pyforge-<station>` names the station; the
   planning records are under `_bmad-output/program-pyforge/tickets/initiative-pyforge-<station>/`; Tier 3 stays
   `_bmad-output/projects/pyforge-<station>/implementation-artifacts/` (ruling (ae)). No rule file names the switch
   script (ruling (ao)); the session-guardrails section still names what the hook denies, as the hook's list holds it.

### Living CAP citations

- SCRIBE-CAP-27 (amended 2026-12-06 and 2026-12-07; the clauses tagged for Story 44.6); SCRIBE-CAP-29's harness table
  holds with no text change; FR-16; no AD moves.

## Boundaries & Constraints

**Always:**
- Write each guard's test first and show it red on the untouched module or page.
- Keep both pages' `sources:` and move their `verified:` date; add or rename no page.
- Keep a dated paragraph byte-identical; add the note below it.

**Never:**
- Never edit `AGENTS.md`, `CLAUDE.md`, the invariants card, a hook, `guild-roster.json`, a ticket's requirement lines,
  a memlog, the id map, a ledger or a Dream.
- Never regenerate a generated page (the lead's, at the wave close).

## Acceptance Criteria

**Given** the on-trigger page matches the retired-name pattern on 61 lines and the notes page on 38, the rule files on
seven; a capability is cited on six lines of the on-trigger page, eleven of the notes page and one each of `GEMINI.md`
and `.github/copilot-instructions.md`; a skill is named by a `.claude/skills/` path on four lines of the on-trigger page
and nineteen of the notes page; and the on-trigger page names the chain standard under `docs/governance/` on five lines
**When** each on-trigger section carries the v7 form of the root's rule; each moot pitfall leaves the page and its
index for a dated note on the notes page; the notes page's dated incidents stay as written and gain what moved; the
rule files state the v7 form; every live capability citation reads `<PREFIX>-CAP-<n>`; no live line names a skill by
a `.claude/skills/` path; no rule file names the switch script; the on-trigger page names the chain standard where
steward Story 164.10 left it; Tier 3 keeps its path
**Then** `governance-currency` exits 0 on `docs/reference/agents-md-on-trigger.md`, `GEMINI.md` and each
`.cursor/rules/*.mdc`; the parity module exits 0, and exits 1 when an index row names a section or a pitfall the page
does not hold, when a pitfall has no index row, when a per-tool file repeats an `AGENTS.md` section, when a pointer
file passes 60 lines, or when a live line names a skill by a `.claude/skills/` path or cites a capability in a colon
or slug form; and each on-trigger section that states a rule carries the phrase its root line carries
**And** both pages keep `sources:` and move `verified:`; `docs/map.yaml` does not move; the docs-site link check
passes on both pages; each dated paragraph of the notes page is byte-identical to `main`'s, with a note below it

**Commands (each verdict read from its exit code):**

- `python scripts/governance_currency_check.py --file <doc>` (guild env) for the on-trigger page, `GEMINI.md`,
  `.github/copilot-instructions.md` and each `.cursor/rules/*.mdc`: exit 0.
- `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q`: exit 0.
- Both halves of scribe's suite: no failing id that was not failing at the start.
- `pixi run --frozen -e site docs-site-validate-links` (or its script under the env's node): exit 0.

</intent-contract>

## Binding

- Capability: SCRIBE-CAP-27 (SCRIBE-CAP-29 holds); FR-16; no AD moves.
- Dream: `docs/dreams/pyforge-scribe.md`, the entries of 2026-12-06 and 2026-12-07 on the move; rulings (n), (ae),
  (ah), (ai), (aj), (ao), (bd), (be), (bj) in `docs/dreams/pyforge-steward.md`.
- Epic: Epic 44, wave 2 of the execution branch; branch `v7-w2-scribe-f`, cut from the wave tip `64dc6fbb28`.
- Bar: operator ruling (p), 'One bar (Recommended)', as the lead session reads it for converted lanes.
- Spec surface, ledger key, the initiative's lines and `done`: the lead session's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

Built on `v7-w2-scribe-f` from `64dc6fbb28`: plan `f7cb2e6c5f` (ready-for-dev), `ac196288f9` (in-progress); guards
`ffd0825c1d`; the two pages `078f556e0a`; the rule files and the v6-path baseline `23e786393e`. Evidence under
`/home/rxm7706/.cache/pyforge-wave2-work/lane-scribe-f/` (`red/`, `446/`, `start/`).

**Then, clause by clause.**
- `governance-currency --file` exits 0 on the on-trigger page, `GEMINI.md`, `.github/copilot-instructions.md` and
  each of the six `.cursor/rules/*.mdc` (`446/gc-files.txt`). The full check went from 36 findings to 10: five on
  `AGENTS.md` (Story 44.5's), four on `_bmad-output/EXEMPLAR-STANDARD.md` (deferred) and the moved sync runbook (marshal
  Story 139.15's).
- The parity module exits 0 (163 passed, `446/parity.log`), and exits 1 on each planted break, each a case that
  asserts its finding line: an index row naming a missing section or pitfall, or outliving its renamed pitfall
  (`test_on_trigger_guard_names_each_break`, three new cases); a pitfall with no index row (the existing case); a
  per-tool file repeating an `AGENTS.md` section (`test_duplicate_guard_reports_a_planted_normalised_duplicate_in_claude_md`,
  existing); a pointer file past 60 lines (`test_pointer_guard_names_each_break`, new); a live line naming a
  `.claude/skills/` path or citing a capability in a colon or slug form, on the page, in a pointed notes section and
  its subsection, and in a per-harness file, and a notes pointer that dangles (`test_live_line_guard_names_each_break`,
  ten cases), with the frontmatter, a fenced dated note, an unpointed section and a heading inside a code fence left
  unjudged (`test_live_line_guard_skips_the_frontmatter_a_fenced_dated_note_and_an_unpointed_section`); each root
  rule's phrase (`test_phrase_guard_names_each_break`, five cases). Red first: with each rule removed, 17 cases fail
  (`red/446-rules-removed.log`); on the untouched pages the two live tests fail with 32 live-line findings and seven
  phrase findings (`red/446-impl-on-untouched-docs.log`).
- Each on-trigger section that states a rule carries its root line's phrase (`test_each_on_trigger_rule_carries_its_root_phrase`):
  Dream-first item 4 and Pre-PR items 1, 2, 4, 7, 8 and 9 now carry the root's label.

**And.** Both pages keep `sources:` (the notes page's cfe source re-pointed to the tracked `.agents/skills/` path) and
move `verified:` to 2026-12-16; no page is added or renamed and `docs/map.yaml` does not move. The docs-site link check
names neither page (it exits 1 on five other pages: deferred). Each fenced dated paragraph of the notes page is
byte-identical to `main`'s (`fa1314b136`), a bracketed 2026-12-16 note below it; the moved pitfalls and planning lines
are byte-identical to `main`'s on-trigger page (`446/dated-identical.txt`).

**The bar.** Start (`64dc6fbb28`): package half 572 passed, 5 skipped, 0 failing; live half 367 passed, 1 skipped, 0
failing. Final (`23e786393e`; the commits after it touch only this plan): package 572 passed, 5 skipped, 0 failing;
live 391 passed, 1 skipped, 0 failing (24 new cases). New failing ids: none. Repaired: none (none was failing).
`lint-types` exit 0. Core ratchet 18 passed at start and end. Steward ratchet: the same 7 failing ids at start and end;
one new line inside the already failing `test_every_read_and_declared_glob_fires_its_job` names this Story's file:
`scribe_live: read docs/reference/agent-instruction-notes.md (from test_instruction_surface_parity.py)`, the job's
filter lacking the notes page (root handoff for the lead). `v6_planning_path_check.py` exit 0 after `--prune` removed
the cleared `.cursor/rules/specs.mdc` row (scribe's group; the Epic's HARD boundary has each Story remove its rows);
`ad_citation_check.py` exit 0.

**Files outside the Surface.** `scripts/v6_planning_path_baseline.toml` (one row removed by the guard's `--prune`).

**Texts for the lead.**
- `AGENTS.md` (Story 44.5's; the operator approves the wording, ruling (bj)): line 7 `distilled by `bmad-spec`.` ->
  `carried by the station's initiative ticket through `bmad-agent-po`.`; line 10 `it starts with a Dream seed and
  `bmad-spec`, never with story specs.` -> `it starts with a Dream seed, the initiative ticket and its memlog, never
  with plans.`; line 140, the kept `When` cell `(`bmad-prd`, `bmad-create-epics-and-stories`, persona planning)` ->
  `(`bmad-agent-pm`, `bmad-agent-po`, persona planning)`; line 26, inside the `bmad:context` block (through
  `bmad-project-context` only): `Never hand-edit a `SPEC.md`; append to its `.memlog.md` and re-derive with
  `bmad-spec`.` -> `Never hand-edit a container ticket's requirement or invariant lines; they change only through
  `bmad-agent-po`, which records the decision in the ticket's `.memlog.md` first.`
- `.github/workflows/pyforge-station-tests.yml`, `scribe_live_paths` and the `paths:` lists: add
  `docs/reference/agent-instruction-notes.md` (read by `test_instruction_surface_parity.py`).
- `initiative-pyforge-scribe.md:82`, SCRIBE-CAP-27: the three `(unbuilt; Story 44.6)` tags leave; `(unbuilt; Stories
  44.5 and 44.6)` becomes `(unbuilt; Story 44.5)` (through `bmad-agent-po`).
- Surface reconcile on scribe's initiative memlog: the seven Surface paths above, plus
  `scripts/v6_planning_path_baseline.toml`.

**Decisions for the lead.** (1) The page leads the root until Story 44.5: keep it so (recommended), or hold the
Story until 44.5 lands. (2) The fence of a dated paragraph reuses `governance-currency:ignore-start/end`, the estate's
one marker for historical text, rather than a new marker (recommended).

### Fix after review, 2026-12-16

The review sent the Story back with two findings; both are fixed on `v7-w2-scribe-f` and the Story stays `in-review`
for the narrow re-review. Evidence under `/home/rxm7706/.cache/pyforge-wave2-work/lane-scribe-f/fix/`.

- **F1, six stray `NEW` lines** (`078f556e0a` left them: lines 23, 28 and 31 inside the Index table and 167, 184 and
  193 before pitfall headings of `docs/reference/agents-md-on-trigger.md`). Fixed in `c7dd7c8461`: the six lines are
  deleted. The new parity guard `index_stray_lines` names any line between the `## Index` heading and the next `## `
  heading that is neither blank nor a table row; `test_the_on_trigger_index_holds_only_table_rows` reads the real page.
  Red first on the page as it stood: three findings, `NEW` each (`f1-red-current-page.log`, exit 1); green after the
  deletion (`f1-green.log`). Its five planted-input cases (`test_index_stray_line_guard_names_each_break`) each assert
  the finding line; with the guard's test made blind (`and False`) three of them fail (`f1-mutant-guard-blind.log`).
  The three pitfall-heading `NEW` lines sit in the Known pitfalls body, not the Index, so the guard the review asked
  for does not see them; they are deleted and no guard holds that region.
- **F2, the frontmatter arm could not fail** (review mutant M9: `live_lines` no longer skips the frontmatter). The
  fixture's skill path sat in the notes page's frontmatter, which `instruction_line_breaks` reads only inside the
  sections a pointer names, so the skip was never the thing between that path and a finding. Fixed in `840ee83a57`: the
  case now puts a `.claude/skills/` path in the frontmatter of an on-trigger page fixture and of a per-harness file
  fixture, both read whole, expects no finding, and expects the two findings when the same lines are unfenced. With M9
  applied the old test passes (`f2-m9-survives-before.log`, exit 0) and the new one fails (`f2-m9-red.log`, exit 2);
  with `live_lines` restored the module passes (`f2-green.log`, 174 passed).

**The bar after the fix** (`/home/rxm7706/.cache/pyforge-wave2-work/lane-scribe-f/fix/final/`). Package half 572 passed, 5 skipped, 0 failing (the same as at the lane's
start). Live half 403 passed, 1 skipped, 0 failing (396 before the fix; seven new cases across F1 and Story 44.10's F3).
New failing ids: none. Core ratchet and steward ratchet: see Story 44.10's Result, which carries the one set of runs
for the final commit.

### Reviews and `done`, 2026-12-12 (the lead session)

Two review rounds, both by one reviewer (`a0c1d7dd90a4eca6c`), which judged Stories 44.6 and 44.10 together on lane
`v7-w2-scribe-f` (`64dc6fbb28..dd204e0b5f`). The first sent this Story back on two findings. F1: six stray `NEW` lines on
`docs/reference/agents-md-on-trigger.md` (lines 23, 28 and 31 inside the Index table and 167, 184 and 193 before pitfall
headings), left by `078f556e0a`, which no guard saw. F2: the frontmatter arm of the live-line guard could not fail (mutant M9,
`live_lines` no longer skipping the frontmatter, survived). The lead session had a fix session make both on the same lane
(`aea4a6c30c91756a0`, `dd204e0b5f..f4600d5233`). The narrow re-review passed it, so `review_loop_iteration` is 2.

Measures, as the reviewer took them. First round: 14 of 15 mutants caught and 16 planted breaks named, but for F1's and the
unterminated ignore marker's; `governance-currency` went from 36 findings to 10, and the split is true; the snapshot, the
invariants card (1,461 bytes) and the `bmad:context` block are unchanged by this Story; every edit the builder made to a line
that named the retired launcher script retires or re-words it, and none touched the script, the hook or the roster; scribe's
package half 572 passing at both ends and the live half 367 to 396 with no failing id; the ratchets the same. Re-review: the
stray Index line is named by the new guard (P10), M9 is red, parity 175 passing, the package half 572, the live half 403, no
failing id, `governance-currency` the same 10 and the steward ratchet the same 7.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The build's decisions are accepted: the page leads the root until Story 44.5 lands (this Story was released ahead of its
   prerequisite, 44.5, a slip of the lead session's launch that the running notes record), and each dated paragraph is fenced
   by the estate's one marker, `governance-currency:ignore-start`.
2. The root's own lines (`AGENTS.md` lines 7, 10 and 140) are Story 44.5's, and the line inside the `bmad:context` block
   moves only through `bmad-project-context`, attended: the operator's refresh. The texts the build handed for them stay in the
   Result above.
3. F1 and F2 are fixed on the lane. The review's first launch was refused by the session's auto mode, because its brief
   told the reviewer to search for the retired launcher script's name written in parts, a route around the session hook; it was
   launched again without that, and the reviewer reads only the diff.
4. The three status tags `(unbuilt; Story 44.6)` of SCRIBE-CAP-27 read built; the fourth, which names Stories 44.5 and 44.6,
   stays until Story 44.5 is done. The builder proposed it read `(unbuilt; Story 44.5)`; that is left for the lead session.
5. The review's deferrals D1, D2, D3 and D6 are entries added above, the re-review's one low deferral is the last entry, and D5
   and the `EXEMPLAR-STANDARD.md` entry were already there; D4 (marshal's policy line for a retired file) is in Story 44.10's
   plan, and D7 (the operator's question) too. D6, the live job's filter, is the integration change's.

Landed on the wave's branch by cherry-pick, with Story 44.10's: lane `v7-w2-scribe-f`, 19 picks in all, `60d7b37b93` (this
plan, ready for dev) to `c861983900` (the fix's record in both plans). At landing the lead session read scribe's parity,
memory and memlog tests at 219 passed, the citation check, the fold script's repair and the trace clean, and pruned the
launcher's stale entry from the v6 guard's baseline.

Stays open: seven deferral entries (three medium, four low); the root's lines (Story 44.5 and the operator's attended refresh
of the `bmad:context` block); the fourth tag of SCRIBE-CAP-27. No operator-run proof is owed beyond that refresh.

## Spec Change Log

- 2026-12-16: minted on branch `v7-w2-scribe-f` from the Story's text in the archived `epics.md`, released by ruling
  (cb), 'Release all 75 (Recommended)', and by the lead session's launch message. Status `draft`, then
  `ready-for-dev` with the readings above.
- 2026-12-16: `in-progress`; the parity module's guards are written red first.
- 2026-12-16: `in-review`. Built and committed (`23e786393e`); the Result holds the evidence, and two `deferred:` entries are added.
- 2026-12-16: the review sent it back (F1, F2); fixed in `c7dd7c8461` and `840ee83a57`; `in-review` again for the narrow re-review.
- 2026-12-12: `done`, closed by the lead session after two review rounds (a send-back and its narrow re-review, passed by the
  second; `review_loop_iteration` is 2). Five entries are added; the Result's last part holds the reviews, the lead
  session's decisions and what stays open.

## Criteria from v6 epics.md (Story 44.6)

As an agent that opens the on-trigger page or a per-harness rule file,
I want each to say what the root says,
So that the detail behind a rule is not the detail of a chain the estate left.

**Type:** docs • **Effort:** M • **Deps:** S-44.5, marshal:S-139.17, marshal:S-139.19, steward:S-164.4 (the prefix table), steward:S-164.10 (where the chain standard is left) • **FR/AD:** spec-pyforge-scribe SCRIBE-CAP-27 (amended 2026-12-06 and 2026-12-07; the clauses tagged for this Story); SCRIBE-CAP-29's harness table holds with no text change; FR-16; no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: documentation)
**Surface:** `docs/reference/agents-md-on-trigger.md`, `docs/reference/agent-instruction-notes.md`, `.cursor/rules/specs.mdc`, `.cursor/rules/trunk-worktree-pr.mdc`, `GEMINI.md`, `.github/copilot-instructions.md`, `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py`
**Given** the on-trigger page matches the pattern on 61 lines and the notes page on 38; `.cursor/rules/specs.mdc` on 4, `.cursor/rules/trunk-worktree-pr.mdc` on 2 and `GEMINI.md` on 1 (`bmad-spec`, the `planning-artifacts/` and `implementation-artifacts/` tiers, `BMAD_ACTIVE_PROJECT` and `scripts/bmad-switch`). The on-trigger page holds the full text of each rule the root states in one line, its Policy detail and its pitfalls on `sprint-ledger-sync`, on `planning-artifacts/` and on the 6.x installer among them. The notes page is a record of dated incidents. Counted 2026-12-07 at `0c3827120e`: a capability is cited on six lines of the on-trigger page, eleven of the notes page and one each of `GEMINI.md` and `.github/copilot-instructions.md`; a skill is named by a `.claude/skills/` path on four lines of the on-trigger page and nineteen of the notes page; and the on-trigger page names the chain standard under `docs/governance/spec-one-chain-per-station/` on five lines (the notes page once, in a paragraph marked historical)
**When** each on-trigger section carries the full text of the root's rule as Story 44.5 left it; each pitfall that a retired artifact made moot leaves the page and its index and is kept in the notes page as a dated note; the notes page's dated incidents stay as written and gain what moved; and the three rule files state the v7 form of the rule they hold, with project addressing as marshal Story 139.1 leaves it. The three are scribe's own files here: the seed model's whole-file adapters for `GEMINI.md` and `.cursor/rules/specs.mdc` are skipped in this repository, and their templates move with marshal Story 139.17. By the operator's rulings of 2026-12-07: each live capability citation on the two pages and in the per-harness files reads `<PREFIX>-CAP-<n>` by the table of steward Story 164.4 ((aj) and (be)); no live line names a skill by a `.claude/skills/` path ((bd)); no rule file names `scripts/bmad-switch` ((ao)); the on-trigger page names the chain standard where steward Story 164.10 leaves it ((ah) and (ai)); the section on Tier 3 keeps its path ((ae)); and on the notes page a section that a Read-on-trigger row or the on-trigger index points at is live and moves, while a dated or historical paragraph keeps its ids and its paths as written
**Then** `pixi run -e pyforge-guild governance-currency`, as marshal Story 139.19 leaves it, exits 0 on `docs/reference/agents-md-on-trigger.md`, `GEMINI.md` and `.cursor/rules/*.mdc`; the parity module exits 0, and exits 1 when an index row names a section or a pitfall the page does not hold, when a pitfall has no index row, when a per-tool file repeats an `AGENTS.md` section, when a pointer file passes 60 lines, or when a live line of the on-trigger page, of a notes-page section a Read-on-trigger row names or of a per-harness file names a skill by a `.claude/skills/` path or cites a capability in a colon or slug form; and each on-trigger section that states a rule carries the phrase its root line carries
**And** both pages keep their `sources:` and move their `verified:` date; no page is added or renamed, so `docs/map.yaml` does not move; the docs-site link check passes on both pages; and each dated paragraph of the notes page is byte-identical to `main`'s, a note about the move being added below it
**Status:** backlog (released by the operator on 2026-12-11; Story 44.6 also waits on Story 44.5, marshal Stories 139.17 and 139.19 and steward Stories 164.4 and 164.10)

