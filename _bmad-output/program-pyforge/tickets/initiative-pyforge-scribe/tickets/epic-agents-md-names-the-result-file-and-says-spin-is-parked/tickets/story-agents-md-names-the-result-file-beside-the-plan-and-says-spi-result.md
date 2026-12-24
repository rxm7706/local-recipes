---
title: "`AGENTS.md` names the result file beside the plan, and says `spin` is parked"
ticket: 1
status: in-review
baseline_revision: "dab3ff93975bf8163a434dfd9dc1c9b4dbb47136"
---

## What changed

The Story covers SCRIBE-REQ-29 (`AGENTS.md` names a Story's result file beside its plan, and names `spin` as parked)
under SCRIBE-CAP-27 (`AGENTS.md` is the one place the cross-tool contract is written).

`AGENTS.md` item 2 of the Dream-first workflow says a Story's only status sits in its plan where it has one, else in its
result file. `_bmad/method/scripts/tickets.py` reads it that way: `plan_path` returns the joined file, else
`<stem>-result.md`, and `join_plans` refuses two files for one ticket. Item 3 says `spin` is parked, with its code
`MRS-SPIN-019`. `pixi run --frozen -e pyforge-guild marshal factory spin pyforge-scribe` printed that refusal and
exited 2 on 2026-12-24.

The longer forms of items 2 and 3 in `docs/reference/agents-md-on-trigger.md` say the same, and the longer form of
behavioural guideline 6 there says `spin` is parked where it lists the drivers. `CLAUDE.md`, `.cursor/rules/specs.mdc`,
three lines of `docs/reference/agent-instruction-notes.md` and three pages under `docs/explanation/` and `docs/how-to/`
were changed for the same reason. Two
comments of `test_instruction_surface_parity.py` say the Skills CLI is given three ids for the seven harnesses. The
invariants card states neither line and is unchanged. No `bmad:context` line changed.

## Verification & AC Proof

`T` is `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py`. `SURF` is `AGENTS.md
CLAUDE.md GEMINI.md .cursorrules .github/copilot-instructions.md .cursor/rules .agents/rules .agents/memory
.claude/docs _bmad/custom docs/reference docs/how-to docs/explanation`.

The guard was run before any instruction line changed:
`pixi run --frozen -e pyforge-scribe python -m pytest $T -q -k 'old_status_holder or dream_first_items or
status_and_spin'` exited 1 with `2 failed, 8 passed, 266 deselected`. It named `AGENTS.md:8`, `AGENTS.md:9`,
`CLAUDE.md:13`, `.cursor/rules/specs.mdc:8` and `docs/reference/agents-md-on-trigger.md` lines 61, 71 and 234. The
eight cases that passed are the planted texts that test the guard itself.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
|---|---|---|---|
| V1: the parity module passes | `T:3044`, `T:3055`, `T:3090` | `pixi run --frozen -e pyforge-scribe python -m pytest $T -q` | Exit 0, `276 passed`. |
| V2: `governance-currency` exits 0 | `AGENTS.md:8`, `AGENTS.md:9` | `pixi run --frozen -e pyforge-guild governance-currency` | Exit 0, `every skill, script and path named in 13 governed document(s) resolves`. |
| V3: `AGENTS.md` within its byte budget | `AGENTS.md:8`, `AGENTS.md:9` | `wc -c AGENTS.md; wc -l AGENTS.md`; `T:1143` in the run of V1 | 16048 bytes of 16384, 185 lines of 199. |
| V4: the invariants card within 2,048 bytes | `.agents/rules/invariants-card.md` (unchanged) | `wc -c .agents/rules/invariants-card.md`; `T:1010` in the run of V1 | 1541 bytes. |
| V5: no line says a plan holds a Story's only status | `AGENTS.md:8`, `.cursor/rules/specs.mdc:10`, `docs/reference/agents-md-on-trigger.md:62`, `docs/explanation/the-tier-model-and-data-flow.md:38` | `git grep -nIi 'only status' -- $SURF`; `T:3044` | The search finds these four lines. Each names the result file. |
| V6: no line offers `spin` without saying it is parked | `AGENTS.md:9`, `CLAUDE.md:14`, `docs/reference/agents-md-on-trigger.md:75` and `:237`, `docs/reference/agent-instruction-notes.md:470`, `docs/how-to/driving-a-pyforge-station-backlog.md:34`, `docs/how-to/launch-a-cost-saving-interactive-session.md:65` | ``git grep -nIE 'factory spin\|`spin`\|dispatch`?/`?spin\|dispatch ?/ ?spin' -- $SURF ':(exclude)docs/reference/roadmap.md'``; `T:3044` | No match offers `spin` as usable. Four matches do not say "parked" and offer nothing: `agent-instruction-notes.md:194` and `:327` list what the `pyforge-guild` environment holds, `.claude/docs/bmad-v7-knowledge-base.md:727` says what the verbs read, and `docs/how-to/bootstrap-a-machine-with-steward.md:160` says which checks need them. |
| V7: the two comments | `T:1881`, `T:2768` | Read against `docs/governance/bmad-module-set.toml` lines 17 to 23 | The module set names seven harnesses and the three install ids `claude-code`, `devin` and `universal`. |

The guard reads `AGENTS.md`, `CLAUDE.md`, the invariants card, the per-harness files, the on-trigger page and the notes
page, outside `governance-currency:ignore` fences. The notes row at `agent-instruction-notes.md:470` is inside a fence,
and the how-to and explanation pages are not among its files; the two searches above cover them.

## Gates

| Command | Exit | Result |
|---|---|---|
| `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` | 0 | `738 passed, 5 skipped, 704 deselected` |
| `pixi run --frozen -e pyforge-scribe pyforge-scribe-live-test` | 0 | `703 passed, 1 skipped, 743 deselected` |
| `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q` | 0 | `69 passed` |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 | Passed. |
| `pixi run --frozen -e pyforge-guild detectors-ci` | 1 | One detector has findings, `docs-currency`. |

`docs-currency` reports `docs/reference/roadmap.md` stale against its generator, and ten authored pages with a source
dated after their `verified:` date. Three of those pages were already so at `dab3ff93`:
`launch-a-cost-saving-interactive-session.md`, `presentation-deck.md` and `the-tier-model-and-data-flow.md`. The other
seven are stale because this Story changed `AGENTS.md`, `CLAUDE.md` or the parity test. No `verified:` date was moved,
since no page was re-verified as a whole.

Not run: the full `pr-preflight`, `spec_surface_check.py` as a stamp, and `scripts/docs_roadmap.py`.

## Review
