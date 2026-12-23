---
title: "the requirement lines of scribe's initiative pass spec lint"
type: chore
ticket: 1
status: done
created: '2026-12-18'
story: 45-1-the-requirement-lines-of-scribe-s-initiative-pass-spec-lint
spec: spec-pyforge-scribe
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-s-converted-history-passes-v7-s-rules/epic-scribe-s-converted-history-passes-v7-s-rules.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/bmad_spec_lint/spec_lint.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py
  - _bmad-output/projects/pyforge-doctor/CHAIN-CURRENCY-RUNBOOK.md
  - docs/dreams/pyforge-steward.md
---

# Plan: scribe's requirement lines pass spec lint (Story 45.1, STEWRD-CAP-200)

## Intent

**Problem:** the conversion of 2026-12 carried scribe's 64 requirement lines over as the text they had in the PRD
(`SCRIBE-REQ-1` to `SCRIBE-REQ-26`, provenance `FR-1` to `FR-17` and `FR-51` to `FR-59`: each only the PRD's `#### FR-n`
heading, a noun phrase) or in the folded Spec (`SCRIBE-CAP-1` to `SCRIBE-CAP-38`: intent and success in one line, 33 to
2,236 words). v7's linter, `_bmad/method/scripts/spec_lint.py`, reads each as one EARS clause: one `shall`, at most 25
words, a named actor. Doctor's `spec-lint` source (doctor Story 83.11) reports 104 findings for scribe in 3 files.

**Approach:** the session path of operator ruling 2026-12-18 (dg), 'One PR, subagent lanes (Recommended)', on lane
branch `v7c-scribe`. Each line changes through `bmad-agent-po` (Sofia, rendered by `_bmad/scripts/render_skill.py`): one
`(decision by claude)` entry per changed line on scribe's `.memlog.md` first, naming the id and carrying the new text,
then the line itself, id and provenance kept, in the same commit. Three kinds of line, by the operator's rulings (dl)
and (dm):

- **A, a heading line** (26 `SCRIBE-REQ-n`, 3 to 16 words each, all equal to the PRD's heading): the line gains its
  verb from the `FR-n`'s body and becomes one EARS clause, in place. No `SCRIBE-REQ-n` is a PRD-derived long line, so
  there is no kind B in scribe.
- **C, a capability line** (38 `SCRIBE-CAP-n`): the line becomes one intent clause (`- SCRIBE-CAP-n: <clause>`), and its
  former text after the `- SCRIBE-CAP-n: ` prefix moves, byte for byte, into the capabilities companion
  `capabilities-pyforge-scribe/capabilities-pyforge-scribe.md` under `## SCRIBE-CAP-n`; its memlog decision names
  `capabilities-pyforge-scribe.md § SCRIBE-CAP-n`.
- **Foreign lines** (2): the one `- <id>: <heading>` line under Requirements of Epic 29's ticket (`SCRIBE-CAP-32`) and of
  Epic 45's (`STEWRD-CAP-200`), each rewritten as one clause with its decision on scribe's initiative memlog.

## Boundaries & Constraints

**Always:** the id and the `(FR-n)` provenance of each line kept; the `← <PREFIX>-CAP-n` arrow kept where the line has
one (doctor's `one-chain` and `board` sources read it); the decision entry before the line, and both in one commit; the
PRD's own `FR-n` text unchanged (it is the requirement's source); each capability line's former text in the companion
byte for byte.

**Never:** a change to `spec_lint.py`, doctor's source, a baseline or an exemption; a minted, split or renumbered id;
another plan's `status` or any plan's `baseline_revision`; a Dream, an `archive/` or `archive-v6/` file; scribe's code.

## Acceptance Criteria

The story file's twenty-four EARS clauses
(`story-the-requirement-lines-of-scribe-s-initiative-pass-spec-lint.md`, section Requirements) are the criteria; this
plan does not restate them. Each is checked under Verification and its evidence is in Result.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` -- expected: exit 0

**Manual checks:**

- `uv run --no-cache _bmad/method/scripts/spec_lint.py --fail-on-findings <the 49 files doctor's source hands for scribe: the 47 of the start and the two Story files of this Epic>`
  exits 0 (the files: `store.lint_tickets(root, "scribe")`).
- `pixi run --frozen -e pyforge-guild spec-lint-check` prints no `pyforge-scribe` warn.
- `tickets.py trace initiative-pyforge-scribe` declares the same 64 ids before and after.
- `pixi run --frozen -e pyforge-scribe pyforge-scribe-live-test` exits 0.
- `pixi run --frozen -e pyforge-guild chain-currency-sweep-check -- --project pyforge-scribe`,
  `memlog-fidelity-check` and `v6-planning-path-check` exit 0; scribe's `test_spec_not_behind_memlog.py` passes.
- every section of the companion equals its line's text at the Story's start (the check is in Result).
- `git diff 9bab3a0565 -- _bmad/method/scripts/spec_lint.py src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py`
  is empty.

## Result

**Starting count, read 2026-12-18 at `9bab3a0565` (the lane's base; the files of `7978755c61` are the same):** doctor's
source hands 47 files for scribe (the initiative ticket, 45 epic tickets, this Story's file); the linter checks 4 and
skips 43 (done epics). 104 findings: `ears-missing-pattern` 66, `ste-sentence-length` 38.

| File | `ears-missing-pattern` | `ste-sentence-length` |
| --- | --- | --- |
| `initiative-pyforge-scribe.md` (64 requirement lines, lines 30 to 93) | 64 | 38 |
| `epic-every-pre-rule-scribe-runtime-capability-sits-be.md` (line 29, `SCRIBE-CAP-32`) | 1 | 0 |
| `epic-scribe-s-converted-history-passes-v7-s-rules.md` (line 36, `STEWRD-CAP-200`) | 1 | 0 |

**Count after, 2026-12-18 at the lane head: 0.** `spec_lint.py --fail-on-findings` over the 49 files doctor's source hands now (the 47 of the start and the two Story files of this Epic) exits 0, and
`spec-lint-check` reads `ok -- pyforge-scribe: no lint finding in 5 ticket files (43 the linter skips)` at the first
batch's head, and in 6 ticket files after Story 45.2's file joined. The five files are the four above and this Story's own file. Scribe's count is zero, so the plan carries no open batch.

The ids `tickets.py trace` declares: 64 before, the same 64 after (`SCRIBE-REQ-1` to `SCRIBE-REQ-26`, `SCRIBE-CAP-1` to
`SCRIBE-CAP-38`); uncovered 26 before and after, no dangling cover, no covers drift. Covers are Story 45.2's.

**Kinds of line.** A, heading lines: 26 `SCRIBE-REQ-n`. B, PRD-derived long lines: none. C, capability lines: 38
`SCRIBE-CAP-n`. Foreign: 2. Every `SCRIBE-REQ-n` was the PRD's `#### FR-n` heading verbatim (`linewc.py` in the lane's
scratch folder: `PRDh=True` for all 26), so none holds fold damage and each gained its verb from the `FR-n` body.

**Readers of a line's wording** (checked before the first batch, and again after the last):

- scribe's own station tests read no requirement line's wording: a search of `src/shared/packages/pyforge-scribe/tests`
  and `scripts/` for the initiative ticket finds only paths (`contract.md`, `marshal-policy.toml`, `.memlog.md`). No
  station test changes in this Story.
- scribe's `tests/meta/test_spec_not_behind_memlog.py` (SCRIBE-CAP-35): a memlog entry newer than the last change of the
  requirement lines puts the ticket behind, so each batch's entries and lines landed in one commit. 26 passed after
  each batch.
- doctor's `one_chain.py` (`fr-without-cap`): at the start it reported no scribe finding. After the capability batches
  it reports `pyforge-scribe: 5 FR(s) share no content word with the CAP(s) they cite` (`FR-1`, `FR-3`, `FR-6`, `FR-8`,
  `FR-10`), an advisory warn, exit 0. The reader takes a capability's words from the line, which now holds only the
  intent clause. Each of the five shares a word with its capability's companion section (`FR-1`: `frontmatter`; `FR-3`:
  `proposal`, `confirm`, `promotion`; `FR-6`: `already`, `promoted`, `entries`; `FR-8`: `type`; `FR-10`: `fact`,
  `supersession`), so doctor Story 84.6, which has the readers take intent and success from `## <id>` of the companion,
  clears it. That Story is another lane's.
- doctor's `capability_ledger.py` splits a `SCRIBE-CAP-n` line at `Success:` (`_SUCCESS_SPLIT_RE`, line 88):
  `capability-ledger-check` read `ok, 969 live CAP extract(s) match the ledger's 969 row(s)` at the start and reads the
  same after, so it does not yet depend on the success text of a line. `capability-effect-check`,
  `status-body-consistency-check` and `fold-complete-check` are unchanged against their starting output;
  `chain-completeness-check` exits 2 before and after on the same 15 capability lines no epic covers (Story 45.2's).
- scribe's compile (`compile.py` `_COMPANION_KINDS = {brief, prd, architecture}`) reads the initiative ticket whole as
  one doc node and no `capabilities-*` folder: a `scribe recall` of a capability's success text finds nothing once the
  text sits in the companion only. That is scribe's code, outside this Story (it keeps scribe's code unchanged); it is a
  question in the report.
- `scripts/bmad_v7_fold_check.py` compares the fold's words with its source, but it is a one-shot check
  (`DETECTOR = None`), not run on the live tree.

**Batches:** each row is one commit; the text of each id before and after is in the section after the table.

| Batch | Commit | Lines | Findings after (rule: count) |
| --- | --- | --- | --- |
| 0 | `2177803fb7`, `5b2a1c7b23` | the Story file, this plan, `refine = true` on the entry; nothing rewritten | 104 (`ears-missing-pattern` 66, `ste-sentence-length` 38) |
| 1 | `cffea70126` | 26 `SCRIBE-REQ-n` heading lines, and one line each on Epic 29's and Epic 45's tickets | 76 (`ears-missing-pattern` 38, `ste-sentence-length` 38), all on `initiative-pyforge-scribe.md` |
| 2 | `004bb17845` | `SCRIBE-CAP-1` to `SCRIBE-CAP-19`: the companion created, 19 sections; `companions:` and a References line added | 38 (19 and 19) |
| 3 | `72a050b83c` | `SCRIBE-CAP-20` to `SCRIBE-CAP-38`: 19 more sections | 0 |
| 4 | `ba2dddd3eb` | the chain-currency reconcile: the PRD and the architecture re-stamped, Epic 45's validation note | 0 |
| 5 | `9acf95fb6a` (lines, memlog), `6bfa66195a` (reconcile) | the separate review's findings M1, L2, L3, L4: five lines reworded (5 more decisions), the PRD and the architecture re-stamped 2026-12-19 | 0 |

**Review revision, 2026-12-19** (the separate review of this lane, `review-scribe/REVIEW.md`). Five lines were reworded, each
with its decision first on the memlog in the same commit (`9acf95fb6a`; the companion is unchanged, and `check_companion.py`
still reads 38 sections, 38 equal). Each first-version text is kept here.

- M1, `SCRIBE-CAP-23`. The first rewrite said the job "shall name a recall mode", which turned an optional mode into an
  obligation: the former text says the job "may name a mode", and `test_recall_cli_argv_mode_is_optional` holds that no
  `mode` gives neither `--mode` nor `--kind`. First version: The portal recall job shall name a recall mode from its payload and never invent `--kind`. Now: WHEN its payload names a recall mode, the portal recall job shall pass that mode and never invent `--kind`.
- L2, `SCRIBE-REQ-2`. FR-2 says the index "stays under 200 lines; enforced by convention", with no tooling gate, so the clause
  names the file FR-2 names and keeps the convention. First version: Scribe shall keep the `MEMORY.md` index under 200 lines ← SCRIBE-CAP-1 Now: `.claude/memory/MEMORY.md` shall stay under 200 lines, enforced by convention ← SCRIBE-CAP-1
- L3, `SCRIBE-REQ-19` and `SCRIBE-CAP-34`. `scribe index move-list` is retired (FR-52 and the former CAP-34 text), and the first
  versions dropped that. First versions: Scribe shall let an operator list every line a package fold would touch ← SCRIBE-CAP-34 / `scribe index move-list` shall scan every `*.py` under the compile exclusion walk for four signals and write a sorted, gitignored artifact without graphifyy. Now: Scribe shall let an operator list every line a package fold would touch (retired 2026-11-10 with the fold, the verb staying) ← SCRIBE-CAP-34 / `scribe index move-list` (retired 2026-11-10) shall scan every `*.py` under the compile exclusion walk for four signals and write a sorted, gitignored artifact.
- L4, `SCRIBE-CAP-30`. The first version left out "not landed" and the case-insensitive match (the clause stays at 25 words by
  dropping "naming the line"). First version: `test_instruction_surface_parity.py` shall red a line in the `bmad:context` block of `AGENTS.md` that carries `TODO:`, `FIXME:` or "not yet landed", naming the line. Now: `test_instruction_surface_parity.py` shall red a line in the `bmad:context` block of `AGENTS.md` that carries `TODO:`, `FIXME:`, "not yet landed" or "not landed", matched case-insensitively.
- L1. This plan counted 47 files where doctor's source now hands 49 (the 47 of the start and the two Story files of this
  Epic); the Verification, the count after and the checks table now say 49.

The memlog now holds 71 decision entries of this Story (66 and 5). Chain currency: the sweep read current after the
rewording (the Spec stage's 2026-12-19 is one day after the PRD's 2026-12-18, inside `_FEEDS_GRACE_DAYS = 2`), and the PRD and
the architecture were re-stamped 2026-12-19 all the same, with a `## Currency reconciliation — 2026-12-19` section each and
a second `- Validation` line in Epic 45's Notes. After the revision every check below reads as listed (re-run 2026-12-19):
`spec_lint.py --fail-on-findings` 0 over the 49 files; `chain-currency-sweep-check` 0; `memlog-fidelity-check` 0;
`v6-planning-path-check` 0; `pyforge-scribe-test` 0 (585 passed, 5 skipped); `pyforge-scribe-live-test` 0 (459 passed, 1
skipped); `test_spec_not_behind_memlog.py` 0 (26 passed); the advisory sources 0, `chain-completeness-check` 2 as before.

66 `(decision by claude)` entries went onto scribe's `.memlog.md` (28, 19 and 19), each naming its id and carrying the new
text, each in the commit that changes its line. A capability line's entry names `capabilities-pyforge-scribe.md §
<id>`. The companion is `capabilities-pyforge-scribe/capabilities-pyforge-scribe.md` (frontmatter `type: companion`,
`parent: initiative-pyforge-scribe`; 38 sections, `## SCRIBE-CAP-1` to `## SCRIBE-CAP-38`, each the line's former text
as one paragraph). It is in the initiative's `companions:` and References and in this Story's `surface`. Every section
equals the line's text at `9bab3a0565` byte for byte (`check_companion.py`: 38 sections, 38 equal, none duplicated, none
missing). Sofia's two `(event)` verdict entries (Self-validate) were not appended, so as not to leave the ticket behind
its memlog (scribe's `test_spec_not_behind_memlog.py` judges every non-bookkeeping entry); the verdicts are in this
section instead: coherence, each line is one `shall` clause of at most 25 words with a named actor (the linter, exit 0);
preservation, each former text is in the companion, byte for byte, and the PRD's `FR-n` text is unchanged.

**Chain currency.** After batch 1 the sweep read current without a reconcile: the Spec stage's date (2026-12-18) is one day
after the PRD's (2026-12-17), inside `_FEEDS_GRACE_DAYS = 2` of `scripts/fleet_scan.py`. The reconcile of batch 4 follows the
runbook all the same (the Story's "Chain current" clause says when decisions date the Spec stage after its PRD): the PRD
and the architecture each move `updated:` to 2026-12-18 with their comment chain kept and gain `## Currency
reconciliation — 2026-12-18`, and Epic 45's Notes carry `- Validation 2026-12-18`. `chain-currency-sweep-check -- --project
pyforge-scribe` reads current.

**Plans touched with no `baseline_revision`:** this plan only. No other plan's `status` or `baseline_revision` changed.

**Text of each id before and after** (the 38 capability lines' former text is in the companion, byte for byte; their
word counts below are whitespace-separated words):

- `SCRIBE-REQ-1` (initiative ticket, line 30). Before: Frontmatter schema parity ← SCRIBE-CAP-1
  After: Scribe shall give `.claude/memory/` entries the same frontmatter schema as user-local auto-memory ← SCRIBE-CAP-1
- `SCRIBE-REQ-2` (initiative ticket, line 31). Before: MEMORY.md index size discipline ← SCRIBE-CAP-1
  After: `.claude/memory/MEMORY.md` shall stay under 200 lines, enforced by convention ← SCRIBE-CAP-1 (revised 2026-12-19, see Review revision)
- `SCRIBE-REQ-3` (initiative ticket, line 32). Before: Proposal-then-confirm promotion ← SCRIBE-CAP-1
  After: `scribe capture --promote` shall stop after the proposed diff and wait for explicit confirmation before writing ← SCRIBE-CAP-1
- `SCRIBE-REQ-4` (initiative ticket, line 33). Before: Team-voice rewrite required ← SCRIBE-CAP-1
  After: Scribe shall rewrite each promoted entry in the team voice, never as a verbatim copy ← SCRIBE-CAP-1
- `SCRIBE-REQ-5` (initiative ticket, line 34). Before: Pointer stub after promotion ← SCRIBE-CAP-1
  After: WHEN a promotion is confirmed, Scribe shall replace the source user-local entry with a pointer stub, not delete it ← SCRIBE-CAP-1
- `SCRIBE-REQ-6` (initiative ticket, line 35). Before: Detect already-promoted entries (idempotency) ← SCRIBE-CAP-1
  After: Scribe shall skip an entry marked `promoted: true`, so a repeated promotion is a no-op ← SCRIBE-CAP-1
- `SCRIBE-REQ-7` (initiative ticket, line 36). Before: Read-only outside `.claude/memory/` (and Scribe's own package/skill surface) ← SCRIBE-CAP-1
  After: Scribe's capture and promotion path shall write only inside `.claude/memory/` and Scribe's own package and skill surface ← SCRIBE-CAP-1
- `SCRIBE-REQ-8` (initiative ticket, line 37). Before: Type taxonomy match ← SCRIBE-CAP-1
  After: Scribe shall file `.claude/memory/` entries under `feedback/`, `project/` or `reference/`, matching user-local memory's taxonomy ← SCRIBE-CAP-1
- `SCRIBE-REQ-9` (initiative ticket, line 38). Before: Nightly compile reads named tool surfaces ← SCRIBE-CAP-2
  After: `scribe graph compile --nightly` shall read named tool surfaces the team already uses ← SCRIBE-CAP-2
- `SCRIBE-REQ-10` (initiative ticket, line 39). Before: Fact supersession, not deletion ← SCRIBE-CAP-2
  After: WHEN a record supersedes an older one, the compile step shall invalidate the old fact and never delete its node ← SCRIBE-CAP-2
- `SCRIBE-REQ-11` (initiative ticket, line 40). Before: Compile is unattended and idempotent ← SCRIBE-CAP-2
  After: The compile step shall run unattended and produce the same graph state from the same source inputs ← SCRIBE-CAP-2
- `SCRIBE-REQ-12` (initiative ticket, line 41). Before: Recall returns a grounded, cited answer ← SCRIBE-CAP-3
  After: `scribe recall` shall return an answer grounded in the compiled graph, with a citation to each record it rests on ← SCRIBE-CAP-3
- `SCRIBE-REQ-13` (initiative ticket, line 42). Before: Recall is queryable by any session, any operator ← SCRIBE-CAP-3
  After: `scribe recall` shall work identically for any operator and any agent worktree, reading the one shared compiled graph ← SCRIBE-CAP-3
- `SCRIBE-REQ-14` (initiative ticket, line 43). Before: CLI is the public contract ← SCRIBE-CAP-4
  After: Scribe shall offer its CLI as the public contract, in five independently invocable command groups ← SCRIBE-CAP-4
- `SCRIBE-REQ-15` (initiative ticket, line 44). Before: Pixi workspace membership ← SCRIBE-CAP-4
  After: Scribe shall be a registered member of the repository's pixi workspace ← SCRIBE-CAP-4
- `SCRIBE-REQ-16` (initiative ticket, line 45). Before: The session contract reaches every harness from one file ← SCRIBE-CAP-27
  After: `AGENTS.md` shall carry the session contract to every harness as the one file that writes it ← SCRIBE-CAP-27
- `SCRIBE-REQ-17` (initiative ticket, line 46). Before: `scribe capture` and `scribe recall` run from the session default environment ← SCRIBE-CAP-28
  After: `scribe capture` and `scribe recall` shall run from the session default environment ← SCRIBE-CAP-28
- `SCRIBE-REQ-18` (initiative ticket, line 47). Before: An operator refreshes the derived index artifacts without recomputing an unchanged one ← SCRIBE-CAP-33
  After: Scribe shall let an operator refresh the derived index artifacts without recomputing an unchanged one ← SCRIBE-CAP-33
- `SCRIBE-REQ-19` (initiative ticket, line 48). Before: An operator lists every line a package fold would touch ← SCRIBE-CAP-34
  After: Scribe shall let an operator list every line a package fold would touch (retired 2026-11-10 with the fold, the verb staying) ← SCRIBE-CAP-34 (revised 2026-12-19, see Review revision)
- `SCRIBE-REQ-20` (initiative ticket, line 49). Before: The suite fails when an initiative ticket is behind its memlog ← SCRIBE-CAP-35
  After: Scribe's suite shall fail when an initiative ticket is behind its memlog ← SCRIBE-CAP-35
- `SCRIBE-REQ-21` (initiative ticket, line 50). Before: The station's public contract is recorded in one companion that cannot fall behind the code ← SCRIBE-CAP-4
  After: Scribe shall record the station's public contract in one companion that cannot fall behind the code ← SCRIBE-CAP-4
- `SCRIBE-REQ-22` (initiative ticket, line 51). Before: A session loads a short index of hubs, and team memory holds no landing receipt ← SCRIBE-CAP-36
  After: Scribe shall give a session a short index of hubs and keep landing receipts out of team memory ← SCRIBE-CAP-36
- `SCRIBE-REQ-23` (initiative ticket, line 52). Before: The Sentinel evidence is in the repository, not in a service that closes ← SCRIBE-CAP-37
  After: The repository shall hold the Sentinel evidence, not a service that closes ← SCRIBE-CAP-37
- `SCRIBE-REQ-24` (initiative ticket, line 53). Before: No live team-memory rule teaches a retired planning artifact ← SCRIBE-CAP-38
  After: Team memory shall hold no live rule that teaches a retired planning artifact ← SCRIBE-CAP-38
- `SCRIBE-REQ-25` (initiative ticket, line 54). Before: A planning recall answers from the ticket tree ← SCRIBE-CAP-2, SCRIBE-CAP-10, SCRIBE-CAP-12, SCRIBE-CAP-13, SCRIBE-CAP-16, SCRIBE-CAP-20
  After: A planning recall shall answer from the ticket tree ← SCRIBE-CAP-2, SCRIBE-CAP-10, SCRIBE-CAP-12, SCRIBE-CAP-13, SCRIBE-CAP-16, SCRIBE-CAP-20
- `SCRIBE-REQ-26` (initiative ticket, line 55). Before: The estate catalog is derived from what the v7 install records ← SCRIBE-CAP-32
  After: Scribe shall derive the estate catalog from what the v7 install records ← SCRIBE-CAP-32
- `SCRIBE-CAP-1` (initiative ticket, line 56). Before: 307 words, kept byte for byte under `## SCRIBE-CAP-1` of the companion. After: Scribe shall let a developer or agent capture a decision into team memory with `scribe capture` and, after review, promote a user-local entry with `--promote`.
- `SCRIBE-CAP-2` (initiative ticket, line 57). Before: 413 words, kept byte for byte under `## SCRIBE-CAP-2` of the companion. After: `scribe graph compile --nightly` shall read the named tool surfaces the team already uses and rebuild the knowledge graph unattended, invalidating a superseded record, never deleting it.
- `SCRIBE-CAP-3` (initiative ticket, line 58). Before: 143 words, kept byte for byte under `## SCRIBE-CAP-3` of the companion. After: `scribe recall` shall give a developer or agent an answer grounded in the compiled graph, identically for every caller of the same store.
- `SCRIBE-CAP-4` (initiative ticket, line 59). Before: 128 words, kept byte for byte under `## SCRIBE-CAP-4` of the companion. After: Scribe shall ship as an installable pixi-workspace-member package with the command groups `capture`, `recall`, `graph`, `index` and `catalog`, its public contract in `contract.md`.
- `SCRIBE-CAP-5` (initiative ticket, line 60). Before: 127 words, kept byte for byte under `## SCRIBE-CAP-5` of the companion. After: Session instructions and the graphify extra shall state that Marshal codegraph owns symbol navigation and Scribe `--mode code` is an AST and report surface, not navigation.
- `SCRIBE-CAP-6` (initiative ticket, line 61). Before: 100 words, kept byte for byte under `## SCRIBE-CAP-6` of the companion. After: Scribe shall let an operator ingest `src/shared/packages/` with `scribe index build` and write a GRAPH_REPORT-style summary of the ingest with `scribe index report`.
- `SCRIBE-CAP-7` (initiative ticket, line 62). Before: 54 words, kept byte for byte under `## SCRIBE-CAP-7` of the companion. After: The estate-owned nightly trigger shall compile with the graphify extra enabled, so the rebuilt store still holds the code surface.
- `SCRIBE-CAP-8` (initiative ticket, line 63). Before: 228 words, kept byte for byte under `## SCRIBE-CAP-8` of the companion. After: The nightly compile shall include each Herald deck fact ledger, so agents can recall the numbers the posters show without ingesting the derived presentation tree.
- `SCRIBE-CAP-9` (initiative ticket, line 64). Before: 197 words, kept byte for byte under `## SCRIBE-CAP-9` of the companion. After: WHEN `ingest_repo()` runs with no `target`, it shall ingest each existing directory among `src/shared/packages`, `src/platform` and `scripts`.
- `SCRIBE-CAP-10` (initiative ticket, line 65). Before: 260 words, kept byte for byte under `## SCRIBE-CAP-10` of the companion. After: The compile shall write each in-flight story, one whose plan's `status` is `ready-for-dev`, `in-progress`, `in-review` or `built`, as one `kind=doc` node.
- `SCRIBE-CAP-11` (initiative ticket, line 66). Before: 55 words, kept byte for byte under `## SCRIBE-CAP-11` of the companion. After: After a full rebuild, the compile shall mark a node stale only when its source file's latest git commit is authored after the compile started.
- `SCRIBE-CAP-12` (initiative ticket, line 67). Before: 98 words, kept byte for byte under `## SCRIBE-CAP-12` of the companion. After: The compile walks shall exclude archive trees, `archive-v6/` trees, `implementation-artifacts/` and `tests/`, and read only the ticket tree's epic retrospectives as retros.
- `SCRIBE-CAP-13` (initiative ticket, line 68). Before: 161 words, kept byte for byte under `## SCRIBE-CAP-13` of the companion. After: The compile shall add each active Dream, each initiative ticket whose `status` is not `done` or `dropped`, and each Herald `presentations/*/facts.yaml` as one `kind=doc` node.
- `SCRIBE-CAP-14` (initiative ticket, line 69). Before: 38 words, kept byte for byte under `## SCRIBE-CAP-14` of the companion. After: `scribe recall` and `answer()` shall exclude `kind=code` by default, leaving `--kind` to select kinds explicitly and Marshal `--scope` unchanged.
- `SCRIBE-CAP-15` (initiative ticket, line 70). Before: 152 words, kept byte for byte under `## SCRIBE-CAP-15` of the companion. After: The session instructions shall tell agents to use `scribe recall` for decisions and not to treat graphify AST or `codegraph` as the same product.
- `SCRIBE-CAP-16` (initiative ticket, line 71). Before: 252 words, kept byte for byte under `## SCRIBE-CAP-16` of the companion. After: WHEN a recall is scoped to project slug `S`, Scribe shall retrieve `presentations/S/facts.yaml` as well as that project's initiative folder.
- `SCRIBE-CAP-17` (initiative ticket, line 72). Before: 139 words, kept byte for byte under `## SCRIBE-CAP-17` of the companion. After: `scribe capture --transcripts` shall surface each assistant-authored decision or fact sentence in this repository's session transcripts that team memory lacks, as a candidate for the `--promote` gate.
- `SCRIBE-CAP-18` (initiative ticket, line 73). Before: 183 words, kept byte for byte under `## SCRIBE-CAP-18` of the companion. After: `scribe graph compile` shall register the same transcript candidates as a compile surface, one `kind=transcript` node per candidate, cited at its transcript file and line.
- `SCRIBE-CAP-19` (initiative ticket, line 74). Before: 184 words, kept byte for byte under `## SCRIBE-CAP-19` of the companion. After: The compile shall write each `docs/how-to/*.md` except `README.md`, and the section titles of `docs/reference/library-llms-full.md`, as `kind=doc` nodes.
- `SCRIBE-CAP-20` (initiative ticket, line 75). Before: 318 words, kept byte for byte under `## SCRIBE-CAP-20` of the companion. After: The compile shall write the ticket index, each epic ticket and each companion run folder's main file as one `kind=doc` pointer node each.
- `SCRIBE-CAP-21` (initiative ticket, line 76). Before: 185 words, kept byte for byte under `## SCRIBE-CAP-21` of the companion. After: Every wired recall door shall use the CLI default bag and pass no `--kind`.
- `SCRIBE-CAP-22` (initiative ticket, line 77). Before: 66 words, kept byte for byte under `## SCRIBE-CAP-22` of the companion. After: Marshal's planning-graph retrieve shall name a recall mode, `planning` by default or `memory` for dev-pass feedback, and refuse any other value before a subprocess runs.
- `SCRIBE-CAP-23` (initiative ticket, line 78). Before: 95 words, kept byte for byte under `## SCRIBE-CAP-23` of the companion. After: WHEN its payload names a recall mode, the portal recall job shall pass that mode and never invent `--kind`. (revised 2026-12-19, see Review revision)
- `SCRIBE-CAP-24` (initiative ticket, line 79). Before: 61 words, kept byte for byte under `## SCRIBE-CAP-24` of the companion. After: Session agents shall use `--mode planning` for decisions.
- `SCRIBE-CAP-25` (initiative ticket, line 80). Before: 139 words, kept byte for byte under `## SCRIBE-CAP-25` of the companion. After: `scribe recall` shall accept `--mode planning|memory|code`, each selecting its own bag, exclusive with `--kind`.
- `SCRIBE-CAP-26` (initiative ticket, line 81). Before: 302 words, kept byte for byte under `## SCRIBE-CAP-26` of the companion. After: Every shipped compiled store shall keep and return its compile time, so recall withholds a node whose source has a later commit.
- `SCRIBE-CAP-27` (initiative ticket, line 82). Before: 2286 words, kept byte for byte under `## SCRIBE-CAP-27` of the companion. After: `AGENTS.md` shall be the only place the estate's cross-tool contract is written, each harness loading it natively or through a one-line pointer.
- `SCRIBE-CAP-28` (initiative ticket, line 83). Before: 279 words, kept byte for byte under `## SCRIBE-CAP-28` of the companion. After: The scribe core package shall be a member of the `pyforge-guild` feature, so every harness can run `scribe capture` and `scribe recall` without a second environment.
- `SCRIBE-CAP-29` (initiative ticket, line 84). Before: 325 words, kept byte for byte under `## SCRIBE-CAP-29` of the companion. After: `AGENTS.md` shall reach Claude Code on every runtime, through the `CLAUDE.md` `@AGENTS.md` import and, from 2.1.277, the built-in `agents-md` mod.
- `SCRIBE-CAP-30` (initiative ticket, line 85). Before: 157 words, kept byte for byte under `## SCRIBE-CAP-30` of the companion. After: `test_instruction_surface_parity.py` shall red a line in the `bmad:context` block of `AGENTS.md` that carries `TODO:`, `FIXME:`, "not yet landed" or "not landed", matched case-insensitively. (revised 2026-12-19, see Review revision)
- `SCRIBE-CAP-31` (initiative ticket, line 86). Before: 355 words, kept byte for byte under `## SCRIBE-CAP-31` of the companion. After: `scribe-pg-up` shall start the PostgreSQL and pgvector cluster from any checkout or worktree, however long its path, on a short per-user socket directory.
- `SCRIBE-CAP-32` (initiative ticket, line 87). Before: 915 words, kept byte for byte under `## SCRIBE-CAP-32` of the companion. After: `scribe catalog bmad-estate` shall generate `docs/reference/bmad-estate-llms-full.md` from live in-tree sources, never hand-written.
- `SCRIBE-CAP-33` (initiative ticket, line 88). Before: 111 words, kept byte for byte under `## SCRIBE-CAP-33` of the companion. After: With `SCRIBE_COCOINDEX_EXTRA` on, `scribe index refresh` shall skip a derived artifact whose declared sources are unchanged since the last refresh.
- `SCRIBE-CAP-34` (initiative ticket, line 89). Before: 114 words, kept byte for byte under `## SCRIBE-CAP-34` of the companion. After: `scribe index move-list` (retired 2026-11-10) shall scan every `*.py` under the compile exclusion walk for four signals and write a sorted, gitignored artifact. (revised 2026-12-19, see Review revision)
- `SCRIBE-CAP-35` (initiative ticket, line 90). Before: 569 words, kept byte for byte under `## SCRIBE-CAP-35` of the companion. After: Scribe's suite shall fail, naming the ticket and the entry, when an initiative ticket's memlog holds a decision its requirement lines have not followed.
- `SCRIBE-CAP-36` (initiative ticket, line 91). Before: 224 words, kept byte for byte under `## SCRIBE-CAP-36` of the companion. After: Team memory shall hold a two-tier index, one `MEMORY.md` line per hub and one hub line per record, never a landing receipt.
- `SCRIBE-CAP-37` (initiative ticket, line 92). Before: 271 words, kept byte for byte under `## SCRIBE-CAP-37` of the companion. After: The repository shall hold the text of the ancestor Sentinel effort under `archive/docs/intake/sentinel/`, so the archived Sentinel Dream needs no closing service.
- `SCRIBE-CAP-38` (initiative ticket, line 93). Before: 581 words, kept byte for byte under `## SCRIBE-CAP-38` of the companion. After: Scribe shall re-point to the ticket tree, or archive, each live team-memory rule that names a retired planning artifact, keeping dated rulings as written.
- `SCRIBE-CAP-32` (Epic 29's ticket (`epic-every-pre-rule-scribe-runtime-capability-sits-be.md`), line 29). Before: every session reads one derived picture of the BMAD estate
  After: this Epic shall give every session one derived picture of the BMAD estate
- `STEWRD-CAP-200` (Epic 45's ticket (`epic-scribe-s-converted-history-passes-v7-s-rules.md`), line 36). Before: converted history is rewritten until it passes v7's rules
  After: this Epic shall rewrite scribe's converted history until it passes v7's rules

**Checks** (exit codes at the lane head, each read from its own exit code):

| Check | Exit |
| --- | --- |
| `uv run --no-cache _bmad/method/scripts/spec_lint.py --fail-on-findings <the 49 files>` | 0 |
| `pixi run --frozen -e pyforge-guild chain-currency-sweep-check -- --project pyforge-scribe` | 0 |
| `pixi run --frozen -e pyforge-guild memlog-fidelity-check` | 0 |
| `pixi run --frozen -e pyforge-guild v6-planning-path-check` | 0 |
| `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` | 0 (585 passed, 5 skipped) |
| `pixi run --frozen -e pyforge-scribe pyforge-scribe-live-test` | 0 (459 passed, 1 skipped; the cluster on 127.0.0.1:5433 was already listening) |
| `pixi run --frozen -e pyforge-scribe python -m pytest -q .../tests/meta/test_spec_not_behind_memlog.py` | 0 (26 passed) |
| `spec-lint-check`, `ticket-trace-check`, `capability-ledger-check`, `capability-effect-check`, `status-body-consistency-check`, `fr-without-cap-check` (advisory) | 0 each |
| `chain-completeness-check` (advisory) | 2, as at the start |

`git diff 9bab3a0565 -- _bmad/method/scripts/spec_lint.py src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py`
is empty.
