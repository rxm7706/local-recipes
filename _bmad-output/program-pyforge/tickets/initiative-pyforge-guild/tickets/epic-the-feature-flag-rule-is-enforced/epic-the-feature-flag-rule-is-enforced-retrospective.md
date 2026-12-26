---
epic: epic-the-feature-flag-rule-is-enforced
date: '2026-12-24'
verdict: rejected
criteria: declared
headless: true
---

# Retrospective: guild Epic 3, the feature-flag rule

## Epic summary

- Tickets: thirteen entries, 3.1 to 3.13, all `done` (`tickets.py trace` lists a plan for each with no missing id). No pending ticket. The epic file carries no `status` key.
- Criteria: declared, the epic file's `## Outcome`, `## Requirements` (FTFLAG-CAP-1 to 7) and `## Done when`. The seven lines are the same as the initiative ticket's lines 52 to 58.
- Sources checked: the epic file, `tickets.toml`; the review and result sections of the thirteen station plans; the guild initiative's `.memlog.md`; `scripts/flag_rule.py`, `flag_gate_check.py`, `pyforge-core`'s `ticket_tree.py`, the `bmad-agent-dev` result and plan templates, `_bmad/custom/`, the testing kit's `flags.py`, `tests/scripts/test_flag_rule.py`; the deferred-work ledgers.
- No epic `.memlog.md` exists. The clone's history starts at `ca9c1759`, so no commit that built the thirteen Stories can be read.

### The rule does not reach work built now

The gate judges a ticket's plan, else its story file (`flag_gate_check.py:334-335`). Any file with a `ticket:` key counts as the plan, a result file included (`ticket_tree.py:236-280`). A story is in scope only when that file says `build_type` or `type` is `feature` (`flag_rule.py:348-359`).

Since BMAD v7.3.0 nothing I found writes a build type:

- The result-file frontmatter has no `type` (`.agents/skills/bmad-agent-dev/references/finalize.md:9-22`), nor does the plan's (`references/spec.md:31`).
- A Story file carries the ticket kind, `type: story`. The nine Stories minted in `dab3ff93` carry that and no `flag:` or `flag-exempt:`.
- `flag_rule.in_scope` returns False for each of the six `-result.md` files in the planning store.

So a feature built this way has no flag block, the gate does not red it, and dispatch preflight, which runs the same rule (`cli/dispatch.py:790-812`), does not refuse it. The mandates in `bmad-agent-po.toml:13` and the lens at `bmad-agent-dev.toml:56` are both worded "when `type: feature`", so neither fires. I found no Story or deferred row for this.

### Reviews

| Entry (Story) | Review record in its plan |
| --- | --- |
| 3.2 (doctor 34.2, the gate) | none: the review log is empty, the result says `Status: blocked` and "Not run: adversarial review (step 4)" (lines 204-216). The operator unblocked it on 2026-09-30 (guild memlog); no later review found |
| 3.9 (marshal 74.2, dispatch refusal) | none: the review log heading is empty |
| 3.3, 3.4, 3.10 | self-review, no finding |
| 3.5 (doctor 34.7) | independent review and re-review, both with mutations |
| 3.1, 3.8, 3.12 | reviewed, follow-up review recommended and not run: `DW-FRR-34-1`, `DW-FRR-74-1`, `DW-FRR-76-2`, all open |
| 3.6, 3.7, 3.11, 3.13 | reviewed |

The reviews that ran paid: 3.11's found six high findings, 3.12's a high one in which a kill switch made every compose refuse the tree, and 3.5's followed a proven leak in which any station could silence the check.

### Other state read

- CAP-6 names the override files of that release's Spec skill and build skill. Neither exists: v7 removed the Spec skill, and `1dad7dc5` removed the build skill. The mandates live in `bmad-agent-po.toml`, `bmad-agent-dev.toml` and `bmad-tea.toml`, held by `test_flag_mandate_overrides.py`. Entry 3.10 still says `bmad-agent-dev.toml` carries the Builder's (`tickets.toml:124`).
- CAP-4: the kit ships the fixture, `flag_states` and a flag tree a Playwright server can start on. The gate's two-state check is presence-based; 34.5 records that the two live flagged specs it passed did so on trees written for another key.
- CAP-5: the tree holds 110 flags, each with `owner` and `story` metadata.
- CAP-7: the eight inventory reports exist. They read a commit that is not in this clone (`812dd9ca`), and hundreds of rows read `unresolved`. No test checks them for staleness, by decision.
- The ruling commit `5e977accb9` of the rule-date baseline is not in this clone either. `test_flag_rule.py` then skips its last clause, that each converted row was in that commit's tree (the `cat-file` probe and `pytest.skip`). That clause came from a medium review finding on 34.1.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: the build type has a writer.** Proposed: the product owner writes a build type on each Story, the gate reads it from the Story file as well as the plan, and a post-rule story with none reads `unknown` or red, never out of scope. One test builds a v7.3.0 result file for a feature and expects a red.
2. **Automated check: a done plan with no review.** Proposed: a detector reds `status: done` beside an empty review log or a result that still says `blocked`.
3. **Automated check: implementation and review are separate.** `AGENTS.md` behavioural rule 8 says so; three plans here record a self-review as the review. Proposed: the same detector reds a review record that names itself a self-review.
4. **Automated check: a test that skips for a missing commit.** The 2026-12-20 history reset turned a guard into a skip with no signal. Proposed: the check pins the ruling tree's path list in a tracked file, and a reset runbook lists tests that probe `git cat-file`.
5. **Automated check: a cover's description names a file that is gone.** A scan of the backticked paths in all guild entries found one that an entry presents as present and that is gone, the build skill's override file under `_bmad/custom/` in this epic.

## Optional code follow-ups

- `DW-doctor-83-6-5`: the gate exits 0 on a store with no epic.

## Verdict

`rejected`. The two `## Done when` lines hold: each entry names a station Story and cites a done plan, and `cover_problems` returned an empty list. The Outcome does not hold for a Story built with the installed toolchain, so FTFLAG-CAP-1 to 3 cannot bite on new work, and FTFLAG-CAP-6's line names two files that are gone. I found no human decision that accepts either.

A closure check will have to weigh:

- The scope gap. Verify it first: take one result file of a feature and read `flag_rule.in_scope` on it.
- CAP-6's wording against the tree, and entry 3.10's stale sentence. Both change through `bmad-agent-po`.
- No review record for the gate (34.2) or the dispatch refusal (74.2).
- Open medium rows: `DW-doctor-34-7` (a key no story block names can leave the tree undeclared) and `DW-doctor-83-6-5`. Open low: the three follow-up rows and `DW-doctor-34-7-2` to `-6`.
- No requirement copy differs from the initiative ticket.

## Assumptions

- The scope is the epic alone.
- "Nothing writes a build type" rests on reading the two templates and searching the developer and product owner skills, `_bmad/method/scripts` and marshal's source. It is a negative and a closure check should test it.
- No gate or suite was run. I called `cover_problems` and `flag_rule.in_scope` directly in Python.

## Since this retrospective (2026-12-24)

The scope gap this retrospective rejects the epic for was taken up in doctor Story 89.2, recorded here as an entry, and FTFLAG-CAP-6 was reworded. A later closure check, by a session that had written neither this file nor the work, gave CLOSE, SCOPE TO CONFIRM, and the operator closed the epic on 2026-12-24 with "Close all 13".
