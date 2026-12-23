---
title: "the requirement lines of marshal's initiative pass spec_lint"
type: chore
ticket: 1
status: done
created: '2026-12-19'
story: 140-1-the-requirement-lines-of-marshal-s-initiative-pass-spec-lint
spec: spec-pyforge-marshal
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-s-converted-history-passes-v7-s-rules/epic-marshal-s-converted-history-passes-v7-s-rules.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/bmad_spec_lint/spec_lint.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py
  - _bmad-output/projects/pyforge-doctor/CHAIN-CURRENCY-RUNBOOK.md
  - docs/dreams/pyforge-steward.md
---

# Plan: the requirement lines of marshal's initiative pass spec_lint (Story 140.1, STEWRD-CAP-200)

## Intent

**Problem:** the conversion of 2026-12 carried each of marshal's 602 requirement lines over as the text it had in the PRD
(`MARSHL-REQ-1` to `MARSHL-REQ-265`, provenance `FR-n`: the FR's heading, a noun phrase with a `← MARSHL-CAP-n` arrow, or for
`FR-66` to `FR-127` the FR's one-line text after the arrow) or in the folded Specs (`MARSHL-CAP-1` to `MARSHL-CAP-312`,
`CORE-CAP-1` to `CORE-CAP-17` and `TEST-CAP-1` to `TEST-CAP-8`, intent and success in one line). v7's linter,
`_bmad/method/scripts/spec_lint.py`, reads each as one EARS clause: one `shall`, at most 25 words, a named actor. Doctor's
`spec-lint` source (doctor Story 83.11) reports 1,069 findings for marshal in 7 files.

**Approach:** the session path of operator ruling 2026-12-18 (dg), 'One PR, subagent lanes (Recommended)', on lane
branch `v7c-marshal`, with the treatments the warden pilot and rulings (dl) and (dm) settled. Each line changes through
`bmad-agent-po` (Sofia, rendered by `_bmad/scripts/render_skill.py`): one `(decision by claude)` entry per changed line
on marshal's `.memlog.md` first, naming the id and carrying the new text, then the line itself, id, provenance and `←`
arrow kept, in the same commit as the entry.

- **Requirement lines (265 `MARSHL-REQ-n`).** Each becomes one EARS clause that states the FR's requirement, its verb and
  object taken from the FR's definition in the PRD (`#### FR-n`, or the `- **FR-n**` bullet of section 15 for `FR-66` to
  `FR-127`), the `← MARSHL-CAP-n` arrow kept at the end. The examples, defaults, flag names and notes the clause leaves out
  stay verbatim at the PRD's `FR-n`, unchanged (ruling (dl)). A dated mark of the line (`*(retired ...)*`) stays on it.
  `MARSHL-REQ-229` (line 268) and `MARSHL-REQ-232` (line 271) hold the text `decomposes into Epic n (Story n.1).`, which the
  fold took from the line under the PRD's `FR-229` and `FR-232` headings; each is restored from the FR's definition
  (DW-doctor-83-3, DW-doctor-83-4) with its own decision entry.
- **Capability lines (337: 312 `MARSHL-CAP-n`, 17 `CORE-CAP-n`, 8 `TEST-CAP-n`).** Each becomes one intent clause, prefix
  and id kept, and its former text after the `- <PREFIX>-CAP-n: ` prefix moves byte for byte into the new companion
  `capabilities-pyforge-marshal/capabilities-pyforge-marshal.md`, under `## <PREFIX>-CAP-n` (ruling (dm)). The companion
  joins the initiative ticket's `companions:` and References, and this Story's `surface`. Marshal's capability lines have
  no `verified:` sub-bullet.
- **Other tickets' lines (128).** Five open Epics' Requirements hold a heading for each capability they cover and Epic
  140's own `STEWRD-CAP-200` line: the lines of a capability the initiative carries are re-rendered from the initiative's
  new clause (an Epic whose parent's lines are its only input keeps no memlog, `spec.md`); the foreign ones
  (`UNIFY-CAP-n`, `STEWRD-CAP-200`) change in their own files, each decision on the initiative's memlog.
- **Surface globs of the initiative ticket (line 11).** The v6 globs `_bmad-output/projects/*/planning-artifacts/marshal-policy.toml`
  and `_bmad-output/projects/pyforge-marshal/planning-artifacts/upstream-register.json` are re-pointed to their v7 homes
  (`_bmad-output/program-pyforge/migration-v6-v7/homes-pyforge-marshal.tsv`); no `Surface reconcile` line and no
  stamp (the lead stamps).

A line whose rewrite would drop a clause of its text or would have to become several lines is not rewritten: it is
named under Result with its file and line, and the question goes to the operator (the Story's "Rewrite fails" and "One
becomes several" clauses).

## Boundaries & Constraints

**Always:** the id and the `(FR-n)` provenance of each line kept; the `← <PREFIX>-CAP-n` arrow kept where the line has
one (doctor's `one-chain` and `board` sources read it); the decision entry before the line; the PRD's own `FR-n` text
unchanged (it is the requirement's source); each capability's former text byte for byte in the companion.

**Never:** a change to `spec_lint.py`, doctor's source, a baseline or an exemption; a minted, split or renumbered id;
another plan's `status` or any plan's `baseline_revision`; a Dream, an `archive/` or `archive-v6/` file; marshal's code.

## Acceptance Criteria

The story file's clauses (`story-the-requirement-lines-of-marshal-s-initiative-pass-spec-lint.md`, section Requirements)
are the criteria; this plan does not restate them. Each is checked under Verification and its evidence is in Result.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` -- expected: exit 0

**Manual checks:**

- `uv run --no-cache _bmad/method/scripts/spec_lint.py --fail-on-findings <the files doctor's source hands for marshal>`
  exits 0 (the files: `store.lint_tickets(root, "marshal")`).
- `pixi run --frozen -e pyforge-guild spec-lint-check` prints no `pyforge-marshal` warn.
- `tickets.py trace initiative-pyforge-marshal` declares the same 602 ids before and after.
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test` exits 0.
- `pixi run --frozen -e pyforge-guild chain-currency-sweep-check -- --project pyforge-marshal`,
  `memlog-fidelity-check` and `v6-planning-path-check` exit 0; scribe's `test_spec_not_behind_memlog.py` passes.
- Each capability's former text in the companion equals the line's former text byte for byte (a script compares the
  text at `e05a1a8692` with the companion).
- `git diff e05a1a8692 -- _bmad/method/scripts/spec_lint.py src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py`
  is empty.

## Result

**Starting count, read 2026-12-19 at `e05a1a8692` (the lane's base):** doctor's source hands 142 files for marshal (the
initiative ticket, the epic tickets, Epic 140's and this Story's files); the linter checks 10 and skips the done ones.
1,069 findings: `ears-missing-pattern` 730, `ste-sentence-length` 336, `ste-vague-qualifier` 3.

| File | `ears-missing-pattern` | `ste-sentence-length` | `ste-vague-qualifier` |
| --- | --- | --- | --- |
| `initiative-pyforge-marshal.md` (265 `MARSHL-REQ`, 312 `MARSHL-CAP`, 17 `CORE-CAP`, 8 `TEST-CAP` lines, 40 to 641) | 602 | 336 | 3 (lines 433, 503, 591) |
| `epic-marshal-runs-on-the-ticket-tree.md` (lines 52 to 127) | 76 | 0 | 0 |
| `epic-every-pre-rule-marshal-runtime-capability-sits-b.md` (lines 29 to 64) | 36 | 0 | 0 |
| `epic-loop-homes-resolve-in-one-place-antigravity-and.md` (lines 92 to 98) | 7 | 0 | 0 |
| `epic-every-marshal-requirement-derives-from-a-capabil.md` (lines 29 to 34) | 6 | 0 | 0 |
| `epic-token-economy-in-effect.md` (lines 55, 56) | 2 | 0 | 0 |
| `epic-marshal-s-converted-history-passes-v7-s-rules.md` (line 62, `STEWRD-CAP-200`) | 1 | 0 | 0 |

The ids `tickets.py trace` declares at the start: 602 (265 `MARSHL-REQ`, 312 `MARSHL-CAP`, 17 `CORE-CAP`, 8 `TEST-CAP`),
463 uncovered (Story 140.2's), no dangling cover, no covers drift.

**Readers of a line's wording** (checked before the first batch):

- `src/shared/packages/pyforge-marshal/tests/meta/test_spec_names_live_paths.py` (`pyforge-marshal-live-test`, marked
  `live_tree`): reads every `- MARSHL-CAP-n:` line of the initiative ticket for the backticked paths and `*_check` names
  it carries, and judges each against `git ls-files`; its `ALLOW` table is keyed by capability and token, and
  `test_every_allow_entry_is_still_carried` reds an entry whose capability no longer carries the token. After the C
  rewrite the line holds only the intent clause, so this Story points the test at the companion's `## MARSHL-CAP-n`
  sections (the former text, byte for byte), which keeps every `ALLOW` entry carried. It is in the Story's `surface`.
- doctor's `one_chain.py` (`fr-without-cap`) reads each `- <id> (FR-n): <text>` line as `- FR-n: <text>` and its `←`
  arrow (`_parse_arrow` takes the text after the first `←` up to the first ` — `, ` - `, `: `, `(` or `|`), so every
  rewritten line keeps its arrow as the last element, as the line had it, except `MARSHL-REQ-88` to `MARSHL-REQ-149`, whose arrow stood at the
  line start and moves to the end with its ids unchanged.
- doctor's `capability_ledger.py` splits a capability line at `Success:` and reads the companion since doctor Story
  84.6; the heading it compares comes from `docs/foundry/capability-id-map.yaml`, not from the line.
- doctor's `capability_effect.py` reads `verified:` sub-bullets under a capability line; marshal's lines have none.
- steward's `test_cap_citations.py` reads the `- <PREFIX>-CAP-n:` prefix of each line only; the prefix is kept.
- scribe's `test_spec_not_behind_memlog.py`: a memlog entry newer than the last change of the requirement lines puts
  the ticket behind, so each batch's entries and lines land in one commit and no memlog entry follows the last line
  change.

**Batches:** each row below is one commit; the text of each id before and after is in the section after it.

| Batch | Lines | Findings after (rule: count) |
| --- | --- | --- |
| b01 | MARSHL-REQ-1 to MARSHL-REQ-53 (53 lines) | 1,016 (ears-missing-pattern 677, ste-sentence-length 336, ste-vague-qualifier 3) |
| b02 | MARSHL-REQ-54 to MARSHL-REQ-87 (34 lines) | 982 (ears-missing-pattern 643, ste-sentence-length 336, ste-vague-qualifier 3) |
| b03 | MARSHL-REQ-88 to MARSHL-REQ-149 (62 lines, FR-66 to FR-127) | 920 (ears-missing-pattern 581, ste-sentence-length 336, ste-vague-qualifier 3) |
| b04 | MARSHL-REQ-150 to MARSHL-REQ-205 (56 lines) | 864 (ears-missing-pattern 525, ste-sentence-length 336, ste-vague-qualifier 3) |
| b05 | MARSHL-REQ-206 to MARSHL-REQ-265 (60 lines; REQ-229 and REQ-232 restored from FR-229 and FR-232) | 804 (ears-missing-pattern 465, ste-sentence-length 336, ste-vague-qualifier 3) |
| c01 | MARSHL-CAP-1 to MARSHL-CAP-40 (40 lines; the capabilities companion begins) | 725 (ears-missing-pattern 425, ste-sentence-length 297, ste-vague-qualifier 3) |
| c02 | MARSHL-CAP-41 to MARSHL-CAP-90 (50 lines) | 625 (ears-missing-pattern 375, ste-sentence-length 247, ste-vague-qualifier 3) |
| c03 | MARSHL-CAP-91 to MARSHL-CAP-140 (50 lines) | 524 (ears-missing-pattern 325, ste-sentence-length 197, ste-vague-qualifier 2) |
| c04 | MARSHL-CAP-141 to MARSHL-CAP-190 (50 lines) | 424 (ears-missing-pattern 275, ste-sentence-length 147, ste-vague-qualifier 2) |
| c05 | MARSHL-CAP-191 to MARSHL-CAP-240 (50 lines) | 323 (ears-missing-pattern 225, ste-sentence-length 97, ste-vague-qualifier 1) |
| c06 | MARSHL-CAP-241 to MARSHL-CAP-290 (50 lines) | 222 (ears-missing-pattern 175, ste-sentence-length 47) |
| c07 | MARSHL-CAP-291 to MARSHL-CAP-312, CORE-CAP-1 to CORE-CAP-17 and TEST-CAP-1 to TEST-CAP-8 (47 lines) | 128 (ears-missing-pattern 128) |
| r01 | 3 corrected clauses (MARSHL-CAP-170, MARSHL-CAP-258, MARSHL-CAP-265), the five open Epics' 127 Requirements lines re-rendered from the initiative, Epic 140's STEWRD-CAP-200 line and UNIFY-CAP-15 and UNIFY-CAP-16 (3 foreign decisions), the capabilities companion registered in the initiative, its surface globs re-pointed | 128 (ears-missing-pattern 128) |
| r02 | 7 clauses corrected after the separate review (`MARSHL-REQ-124`, `MARSHL-REQ-133`, `MARSHL-REQ-215`, `MARSHL-CAP-73`, `MARSHL-CAP-190`, `MARSHL-CAP-258`, `CORE-CAP-11`), 4 Epic copies re-rendered | 0 |

**Final state, 2026-12-19 (lane head):** doctor's `spec-lint` source hands 142 files for marshal; `spec_lint.py --fail-on-findings` over them exits 0, **0 findings** (start 1,069: `ears-missing-pattern` 730, `ste-sentence-length` 336, `ste-vague-qualifier` 3).
`tickets.py trace` declares the same 602 ids before and after (265 `MARSHL-REQ`, 312 `MARSHL-CAP`, 17 `CORE-CAP`, 8 `TEST-CAP`); `tickets.py status` counts the same 624 tickets, apart from this Story and Story 140.2 moving from `backlog` to `in-review`.

- **Rewritten lines (602):** 265 `MARSHL-REQ-n` lines (batches b01 to b05), 337 capability lines (c01 to c07, the three Specs: 312 `MARSHL-CAP`, 17 `CORE-CAP`, 8 `TEST-CAP`), three clauses corrected after a read-through (r01: `MARSHL-CAP-170`, `MARSHL-CAP-258`, `MARSHL-CAP-265`, which had left out the line's main act), 127 lines of five open Epics re-rendered from the initiative's clauses (no memlog, as `spec.md` says for an Epic whose parent's lines are its only input), and three lines with no line of their own in the initiative (`UNIFY-CAP-15`, `UNIFY-CAP-16` on Epic "marshal runs on the ticket tree", `STEWRD-CAP-200` on Epic 140), each with its decision on the initiative's memlog, and seven clauses corrected after the separate review of 2026-12-19 (r02: findings L1 and L3), each with its decision entry in the commit that changes it. One decision entry per changed line precedes it on the memlog (`MARSHL-REQ-n` and `MARSHL-CAP-n` entries name the PRD `FR-n` or the companion's `## <id>` section).
- **Fold damage restored (DW-doctor-83-3, DW-doctor-83-4):** `MARSHL-REQ-229` (`FR-229`) and `MARSHL-REQ-232` (`FR-232`) held the PRD's register sentences ('decomposes into Epic 77 (Story 77.1).', '... Epic 84 (Story 84.1).'); each is restored from its `#### FR-n` definition (`MARSHL-CAP-282`, `MARSHL-CAP-285` as the arrow). The lines `MARSHL-REQ-88` to `MARSHL-REQ-149` (`FR-66` to `FR-127`, PRD section 15) held only the first wrapped line of the PRD's bullet (55 of the 62 stopped mid-sentence, for example `FR-66`: '... not as'); each clause states the bullet's whole requirement, the arrow moved to the end.
- **The capabilities companion** `capabilities-pyforge-marshal/capabilities-pyforge-marshal.md`: 337 sections, each the former text of the line byte for byte, in the ticket's order; `verify_companion.py` (scratch) compares each section with `git show e05a1a8692:...initiative-pyforge-marshal.md`: 337 of 337 byte-equal, same order. Marshal's capability lines had no `verified:` sub-bullet. The companion is in the initiative's `companions:` and References and in this Story's `surface`.
- **Surface globs (frontmatter, lines 11 and 15):** the nine `_bmad-output/projects/*/planning-artifacts/marshal-policy.toml` globs (eight stations and the `*` form) and `_bmad-output/projects/pyforge-marshal/planning-artifacts/upstream-register.json` now name `_bmad-output/program-pyforge/tickets/initiative-pyforge-<station>/marshal-policy.toml` and `.../initiative-pyforge-marshal/upstream-register.json` (`homes-pyforge-marshal.tsv` rows `marshal-policy.toml` and `upstream-register.json`). The same ten names also sat in `surface-drift-exclude` (line 15), and are re-pointed with the `surface` list so the exclusion keeps meaning the same files. No `Surface reconcile` line and no stamp (the lead stamps).
- **Station test updated:** `src/shared/packages/pyforge-marshal/tests/meta/test_spec_names_live_paths.py` read each `- MARSHL-CAP-n:` line's backticked paths; it now reads the lines and the companion's `## MARSHL-CAP-n` sections (a new `_COMPANION_RELPATH`, a section reader in `_live_capability_blocks`, the `ticket_text` fixture). Shown red first: the unchanged test fails `test_every_allow_entry_is_still_carried` against the rewritten ticket (`MARSHL-CAP-19`, `-40`, `-45`, ... no longer carry their tokens); with the change it passes (7 passed).
- **Chain currency:** the PRD and the architecture are re-stamped 2026-12-19, each with `## Currency reconciliation — 2026-12-19`; a `Validation 2026-12-19` line is in Epic 140's Notes.

**Checks (exit code of each, lane head):** `spec_lint.py --fail-on-findings` 0; `chain-currency-sweep-check -- --project pyforge-marshal` 0; `memlog-fidelity-check` 0; `v6-planning-path-check` 0; `pyforge-marshal-test` 0; `pyforge-marshal-live-test` 0 (716 passed); `pyforge-deps-test` 0 (`-e pyforge-ci`, 140 passed, 4 skipped); scribe `test_spec_not_behind_memlog.py` 0 (26 passed); `git diff e05a1a8692 -- _bmad/method/scripts src/shared/packages/pyforge-doctor` empty.

Plans touched with no `baseline_revision`: this plan only.

## Evidence

Each changed id's text before and after, by batch. The line number is the line of the initiative ticket at the batch's start.

### b01: MARSHL-REQ-1 to MARSHL-REQ-53 (53 lines)

| Line | Id | Before | After |
| --- | --- | --- | --- |
| 40 | MARSHL-REQ-1 | Provision a loop home ← MARSHL-CAP-1 | Marshal shall create an isolated loop home for a project slug with one command ← MARSHL-CAP-1 |
| 41 | MARSHL-REQ-2 | Per-worktree active-project state ← MARSHL-CAP-1 | Marshal shall give each loop home its own BMAD active-project marker and planning-artifact symlinks, independent of every other home ← MARSHL-CAP-1 |
| 42 | MARSHL-REQ-3 | Single-sourced Tier-3 store ← MARSHL-CAP-1 | Marshal shall resolve a loop home's `implementation-artifacts` to the main checkout's canonical directory, so every consumer sees one Tier-3 store ← MARSHL-CAP-1 |
| 43 | MARSHL-REQ-4 | Isolation verification ← MARSHL-CAP-1 | Marshal shall let the operator assert that two or more loop homes are isolated ← MARSHL-CAP-1 |
| 44 | MARSHL-REQ-5 | Preflight ← MARSHL-CAP-1 | Marshal shall verify at initialization that the run can start ← MARSHL-CAP-1 |
| 45 | MARSHL-REQ-6 | Teardown ← MARSHL-CAP-1 | Marshal shall let the operator remove a loop home cleanly ← MARSHL-CAP-1 |
| 46 | MARSHL-REQ-7 | Adapter config seeding ← MARSHL-CAP-1 | Marshal shall seed a loop home with the gitignored adapter configuration that a fresh worktree lacks ← MARSHL-CAP-1 |
| 47 | MARSHL-REQ-8 | Enumerate loop homes ← MARSHL-CAP-1 | Marshal shall list all loop homes with each home's resolved active project ← MARSHL-CAP-1 |
| 48 | MARSHL-REQ-9 | Detached launch by default ← MARSHL-CAP-2 | Marshal shall execute runs and resumes detached from the invoking shell ← MARSHL-CAP-2 |
| 49 | MARSHL-REQ-10 | Scoped launch ← MARSHL-CAP-2 | Marshal shall let the operator scope a run to one story, an epic, a count or the whole feed ← MARSHL-CAP-2 |
| 50 | MARSHL-REQ-11 | Supervisor attaches to every run ← MARSHL-CAP-2 | Marshal shall attach a supervisor process to every run it starts, for the run's lifetime ← MARSHL-CAP-2 |
| 51 | MARSHL-REQ-12 | Idle-strand detection ← MARSHL-CAP-2 | The supervisor shall detect and act on a session that has stopped producing output but has not exited, before any token or time cap ← MARSHL-CAP-2 |
| 52 | MARSHL-REQ-13 | Budget ceilings ← MARSHL-CAP-2 | Marshal shall stop a run with a named stop when it exceeds a configured token or wall-clock ceiling ← MARSHL-CAP-2 |
| 53 | MARSHL-REQ-14 | Heaviest-story budget advisory ← MARSHL-CAP-2 | Marshal shall warn the operator before launch when a selected story is likely to exceed the configured session budget ← MARSHL-CAP-2 |
| 54 | MARSHL-REQ-15 | Escalation surfacing ← MARSHL-CAP-2 | Marshal shall pause the run on an escalation and report it to the operator through the configured channels ← MARSHL-CAP-2 |
| 55 | MARSHL-REQ-16 | Deferral capture ← MARSHL-CAP-2 | Marshal shall record a story that the loop could not land ← MARSHL-CAP-2 |
| 56 | MARSHL-REQ-17 | Resume ← MARSHL-CAP-2 | Marshal shall resume a paused run once a human resolves the blocking condition ← MARSHL-CAP-2 |
| 57 | MARSHL-REQ-18 | Run journal ← MARSHL-CAP-2 | Marshal shall write a durable, append-only journal for every run it starts ← MARSHL-CAP-2 |
| 58 | MARSHL-REQ-19 | Bounded-loss durability *(added 2026-08-01 — `docs/dreams/durable-runs.md`)* ← MARSHL-CAP-90 | The supervisor shall push a run's work at its own stage boundaries, with durability on by default for every fleet launch ← MARSHL-CAP-90 |
| 59 | MARSHL-REQ-20 | A retired story branch is not a push failure *(added 2026-08-09 — `docs/dreams/durable-runs.md`)* ← MARSHL-CAP-90 | The supervisor shall distinguish a branch that cannot be pushed from one that no longer needs a push, and prove the difference ← MARSHL-CAP-90 |
| 60 | MARSHL-REQ-21 | Unpushed work is measured by tip, never by name *(added 2026-08-09 — `docs/dreams/durable-runs.md`)* ← MARSHL-CAP-89 | `unpushed-work-check` shall report a branch whose remote copy is behind, not only one with no remote copy ← MARSHL-CAP-89 |
| 61 | MARSHL-REQ-22 | `marshal land` refuses while a run is in flight *(added 2026-08-09 — `docs/dreams/pr-lifecycle.md`)* ← MARSHL-CAP-9, MARSHL-CAP-210 | `marshal land` shall refuse to land while a run is in flight ← MARSHL-CAP-9, MARSHL-CAP-210 |
| 62 | MARSHL-REQ-23 | A landing leaves the loop home current with `main` *(added 2026-08-09 — `docs/dreams/pr-lifecycle.md`)* ← MARSHL-CAP-9, MARSHL-CAP-209 | `marshal land` shall leave the loop home's station branch current with `main` ← MARSHL-CAP-9, MARSHL-CAP-209 |
| 63 | MARSHL-REQ-24 | The producer reconciles the surface it drifts *(added 2026-08-09 — `docs/dreams/surface-drift-reconciliation.md`)* ← MARSHL-CAP-239 | bmad-loop shall name the governed paths it changed in the owning Spec's memlog as part of the story ← MARSHL-CAP-239 |
| 64 | MARSHL-REQ-25 | The loop's deferred work reaches the tracked ledger *(added 2026-08-09 — the Marshal↔loop seam review)* ← MARSHL-CAP-4 | Marshal shall carry a follow-up that the loop defers to the tracked ledger as a decision of record ← MARSHL-CAP-4 |
| 65 | MARSHL-REQ-26 | The failed-story safety net is reported, not merely written *(added 2026-08-09 — the Marshal↔loop seam review)* ← MARSHL-CAP-4, MARSHL-CAP-91 | Marshal shall surface a `changes.patch` left by a killed story, so a patch holding unlanded work does not sit unnoticed ← MARSHL-CAP-4, MARSHL-CAP-91 |
| 66 | MARSHL-REQ-27 | One pusher, not two *(added 2026-08-09 — the Marshal↔loop seam review)* ← MARSHL-CAP-90 | The supervisor shall subsume the role of `loop_push_watch.py`, so a run has one pusher and not two ← MARSHL-CAP-90 |
| 67 | MARSHL-REQ-28 | A loop agent cannot mutate repo-wide git state *(added 2026-08-09 — the Marshal↔loop seam review)* ← MARSHL-CAP-1 | Marshal shall isolate a loop agent from the shared git directory, so it cannot mutate repo-wide git state ← MARSHL-CAP-1 |
| 68 | MARSHL-REQ-29 | The board answers "how much is left" *(added 2026-08-09 — `docs/dreams/factory-console.md`)* ← MARSHL-CAP-5, MARSHL-CAP-96 | Marshal shall render a fleet roll-up of remaining work on both boards, with live-only fields staying local ← MARSHL-CAP-5, MARSHL-CAP-96 |
| 69 | MARSHL-REQ-30 | A stale loop home cannot be spun *(added 2026-08-09 — `docs/dreams/pr-lifecycle.md`)* ← MARSHL-CAP-1 | Preflight shall refuse a loop home that is behind `main` and report one that has diverged from origin ← MARSHL-CAP-1 |
| 70 | MARSHL-REQ-31 | A dead supervisor sidecar doesn't hide a live engine *(added 2026-08-11 — `docs/dreams/fleet-status-supervisor-fallback.md`)* ← MARSHL-CAP-113, MARSHL-CAP-114 | `derive_home_state` shall consult a second, independent liveness signal for the run's engine before it reports a dead supervisor sidecar as unsupervised ← MARSHL-CAP-113, MARSHL-CAP-114 |
| 71 | MARSHL-REQ-32 | A story's declared difficulty actually picks its model *(added 2026-08-14 backfill — `docs/dreams/adaptive-model-tiering.md`; shipped via Story 3.11)* ← MARSHL-CAP-19 | Marshal shall change the model that runs each stage by a project's `model_tier_map` and a story's declared `difficulty` ← MARSHL-CAP-19 |
| 72 | MARSHL-REQ-33 | A struggling retry runs under a stronger model *(added 2026-08-14 backfill — `docs/dreams/adaptive-model-tiering.md`; shipped via Story 3.12)* ← MARSHL-CAP-20 | Marshal shall dispatch a story whose attempt or review-cycle count crosses a configured threshold under a stronger model ← MARSHL-CAP-20 |
| 73 | MARSHL-REQ-34 | The parallel-fan-out clamp is surfaced, not silent *(added 2026-08-14 backfill — `docs/dreams/horizontal-run-concurrency.md`; shipped via Story 3.13)* ← MARSHL-CAP-123, MARSHL-CAP-124, MARSHL-CAP-125 | Marshal shall surface bmad-loop's clamp of `max_parallel` to 1 as a loud `MRS-POLICY-007` advisory, never silently ← MARSHL-CAP-123, MARSHL-CAP-124, MARSHL-CAP-125 |
| 74 | MARSHL-REQ-35 | A low-risk story's review runs lighter, never absent *(added 2026-08-14 backfill — `docs/dreams/risk-tiered-review-depth.md`; shipped via Story 2.8)* ← MARSHL-CAP-220, MARSHL-CAP-221, MARSHL-CAP-222, MARSHL-CAP-223 | Marshal shall run a low-risk story's review at a reduced cycle count and never skip the independent reviewer ← MARSHL-CAP-220, MARSHL-CAP-221, MARSHL-CAP-222, MARSHL-CAP-223 |
| 75 | MARSHL-REQ-36 | A story finished by hand isn't invisible to the ledger *(added 2026-08-14 backfill — `docs/dreams/quick-dev-reconciliation.md`; shipped via Story 5.9)* ← MARSHL-CAP-212, MARSHL-CAP-213, MARSHL-CAP-214, MARSHL-CAP-215 | Marshal shall detect a backlog story merged with no `bmad-loop` run record as completed, from git and story-identity artifacts alone ← MARSHL-CAP-212, MARSHL-CAP-213, MARSHL-CAP-214, MARSHL-CAP-215 |
| 76 | MARSHL-REQ-37 | `marshal land` renders a detectable merge subject *(added 2026-08-14 backfill — `docs/dreams/marshal-land-merge-subject.md`; shipped via Story 5.10)* ← MARSHL-CAP-143 | `marshal land` shall render the same templated merge subject that `deploy land-story` renders ← MARSHL-CAP-143 |
| 77 | MARSHL-REQ-38 | A baseline-drift defer can never pass silently *(added 2026-08-14 — `docs/dreams/bmad-loop-baseline-drift.md`; spec-bmad-loop-baseline-drift)* ← MARSHL-CAP-50, MARSHL-CAP-51, MARSHL-CAP-52 | Marshal shall detect `bmad_loop`'s baseline-drift defer at the adapter seam and surface it, naming the recovery inputs ← MARSHL-CAP-50, MARSHL-CAP-51, MARSHL-CAP-52 |
| 78 | MARSHL-REQ-39 | An intent-gap revert leaves a recoverable artifact *(added 2026-08-14 — `docs/dreams/bmad-loop-intent-gap-work-preservation.md`; spec-bmad-loop-intent-gap-work-preservation)* ← MARSHL-CAP-61, MARSHL-CAP-62, MARSHL-CAP-63 | Marshal shall preserve the work an intent-gap revert discards, as a branch or a patch, at the adapter seam ← MARSHL-CAP-61, MARSHL-CAP-62, MARSHL-CAP-63 |
| 79 | MARSHL-REQ-40 | A write resolves to the slug the caller asked for *(added 2026-08-14 — `docs/dreams/bmad-switch-scope-enforcement.md`; spec-bmad-switch-scope-enforcement)* ← MARSHL-CAP-75, MARSHL-CAP-76, MARSHL-CAP-77 | Marshal shall resolve each write to the slug the caller asked for, using one shared `verify_scope` primitive ← MARSHL-CAP-75, MARSHL-CAP-76, MARSHL-CAP-77 |
| 80 | MARSHL-REQ-41 | A legitimate landing is recognizable on every path *(added 2026-08-14 — `docs/dreams/landing-evidence-grammar.md`; spec-landing-evidence-grammar)* ← MARSHL-CAP-126, MARSHL-CAP-127, MARSHL-CAP-128, MARSHL-CAP-129 | Marshal shall define one shared grammar of landing-evidence shapes, so a legitimate landing is recognizable on every path ← MARSHL-CAP-126, MARSHL-CAP-127, MARSHL-CAP-128, MARSHL-CAP-129 |
| 81 | MARSHL-REQ-42 | Standalone gate evaluation ← MARSHL-CAP-3 | Marshal shall let the operator or CI evaluate a project's gates without a run in flight ← MARSHL-CAP-3 |
| 82 | MARSHL-REQ-43 | Project-scoped verify commands ← MARSHL-CAP-3 | Marshal shall resolve verify commands from composed policy and scope them to the active project ← MARSHL-CAP-3 |
| 83 | MARSHL-REQ-44 | Deterministic, no-LLM gates ← MARSHL-CAP-3 | Marshal shall evaluate gates without a model call ← MARSHL-CAP-3 |
| 84 | MARSHL-REQ-45 | Frozen-surface scope check ← MARSHL-CAP-3 | Marshal shall check a story's changed surface against its declared surface and against frozen surfaces ← MARSHL-CAP-3 |
| 85 | MARSHL-REQ-46 | Doc-only story classification ← MARSHL-CAP-3 | Marshal shall classify a story that legitimately produces no source change before verification ← MARSHL-CAP-3 |
| 86 | MARSHL-REQ-47 | Gate mode ladder ← MARSHL-CAP-3 | Marshal shall let the operator select the run's approval policy and label it with its autonomy level ← MARSHL-CAP-3 |
| 87 | MARSHL-REQ-48 | Gate evidence record ← MARSHL-CAP-3 | Marshal shall write a durable record of every gate evaluation ← MARSHL-CAP-3 |
| 88 | MARSHL-REQ-49 | Never false-green ← MARSHL-CAP-3 | Marshal shall merge no story without a green verify and a passing scope check ← MARSHL-CAP-3 |
| 89 | MARSHL-REQ-50 | Review-cap landing path ← MARSHL-CAP-3 | Marshal shall let the operator land a sound story that did not converge in review, deliberately, under the same gates ← MARSHL-CAP-3 |
| 90 | MARSHL-REQ-51 | A gate evaluation binds to the spec's Success signal *(added 2026-08-01 — `docs/dreams/fidelity-enforcement.md`, CAP-4)* ← MARSHL-CAP-99 | Gate evaluation shall check that the verify commands it runs still trace to the tracked story spec's declared Success signal ← MARSHL-CAP-99 |
| 91 | MARSHL-REQ-52 | Batch pull request ← MARSHL-CAP-4 | Marshal shall let the operator open one pull request for a wave of merged stories ← MARSHL-CAP-4 |
| 92 | MARSHL-REQ-53 | Repository-hygiene preflight ← MARSHL-CAP-4 | Marshal shall check mechanical repository gates before it opens or updates a pull request ← MARSHL-CAP-4 |

### b02: MARSHL-REQ-54 to MARSHL-REQ-87 (34 lines)

| Line | Id | Before | After |
| --- | --- | --- | --- |
| 93 | MARSHL-REQ-54 | Automatic story-spec promotion *(retired 2026-12-17 by marshal Story 139.25)* ← MARSHL-CAP-4 | Marshal shall promote each merged story's spec from run scratch into tracked planning artifacts *(retired 2026-12-17 by marshal Story 139.25)* ← MARSHL-CAP-4 |
| 94 | MARSHL-REQ-55 | Spec-recovery assistance *(retired 2026-12-17 by marshal Story 139.25)* ← MARSHL-CAP-4 | Marshal shall give the operator the recovery search paths when a spec is missing *(retired 2026-12-17 by marshal Story 139.25)* ← MARSHL-CAP-4 |
| 95 | MARSHL-REQ-56 | Merge-subject conformance ← MARSHL-CAP-4 | Marshal shall give merge commits the subject form that downstream consumers key on ← MARSHL-CAP-4 |
| 96 | MARSHL-REQ-57 | Sprint and console feed refresh *(retired 2026-12-17 by marshal Story 139.25)* ← MARSHL-CAP-4 | Marshal shall refresh the derived status surfaces at landing *(retired 2026-12-17 by marshal Story 139.25)* ← MARSHL-CAP-4 |
| 97 | MARSHL-REQ-58 | Deploy is idempotent and re-runnable ← MARSHL-CAP-4 | Marshal shall complete the remaining steps when the operator re-runs deploy after a partial failure ← MARSHL-CAP-4 |
| 98 | MARSHL-REQ-59 | No AI attribution in emitted artifacts ← MARSHL-CAP-4 | Marshal shall emit no AI attribution or courtesy preamble in the commits, PR bodies and comments it writes ← MARSHL-CAP-4 |
| 99 | MARSHL-REQ-60 | Landing rules are declared policy *(added 2026-08-01 — MARSHL-CAP-9, operator ruling via `docs/dreams/pr-lifecycle.md`; resolves Q-3)* ← MARSHL-CAP-9, MARSHL-CAP-206, MARSHL-CAP-208 | Marshal shall compose the rules a repository demands for landing from the policy layers, with per-key provenance ← MARSHL-CAP-9, MARSHL-CAP-206, MARSHL-CAP-208 |
| 100 | MARSHL-REQ-61 | The last mile lands itself — `marshal land` *(added 2026-08-01 — MARSHL-CAP-9)* ← MARSHL-CAP-9, MARSHL-CAP-206, MARSHL-CAP-209, MARSHL-CAP-210, MARSHL-CAP-211 | `marshal land` shall land a story or wave that passed its gates on the integration branch without a human driving it ← MARSHL-CAP-9, MARSHL-CAP-206, MARSHL-CAP-209, MARSHL-CAP-210, MARSHL-CAP-211 |
| 101 | MARSHL-REQ-62 | Fleet-wide branch retirement *(added 2026-08-01 — `docs/dreams/durable-runs.md`)* ← MARSHL-CAP-92 | Marshal shall propose which station and story branches the whole fleet may release, not only the branch a landing just merged ← MARSHL-CAP-92 |
| 102 | MARSHL-REQ-63 | Fleet view ← MARSHL-CAP-5 | Marshal shall show the operator every loop home and its current state in one command ← MARSHL-CAP-5 |
| 103 | MARSHL-REQ-64 | Per-run detail ← MARSHL-CAP-5 | Marshal shall let the operator drill into one run ← MARSHL-CAP-5 |
| 104 | MARSHL-REQ-65 | Escalation queue ← MARSHL-CAP-5 | Marshal shall surface runs paused on escalations first ← MARSHL-CAP-5 |
| 105 | MARSHL-REQ-66 | Ledger-versus-git reconciliation ← MARSHL-CAP-5 | Marshal shall report disagreements between the ledger and git history in status, and trust neither blindly ← MARSHL-CAP-5 |
| 106 | MARSHL-REQ-67 | Stable machine-readable status contract ← MARSHL-CAP-5 | Marshal shall give status output a versioned schema that downstream consumers can depend on ← MARSHL-CAP-5 |
| 107 | MARSHL-REQ-68 | Durability as a reported fleet property *(added 2026-08-01 — `docs/dreams/durable-runs.md`)* ← MARSHL-CAP-91 | `marshal status` shall report unpushed work as a finding on the owning row ← MARSHL-CAP-91 |
| 108 | MARSHL-REQ-69 | The detector registry as a verb — `marshal check` *(added 2026-08-01 — `docs/dreams/one-front-door.md`, CAP-3/CAP-5)* ← MARSHL-CAP-205, MARSHL-CAP-207 | `marshal check` shall reach the repo's detector registry through the same front door as every other verb ← MARSHL-CAP-205, MARSHL-CAP-207 |
| 109 | MARSHL-REQ-70 | Skill-tree projection ← MARSHL-CAP-6 | Marshal shall make skills available in every tree that the configured adapters read from ← MARSHL-CAP-6 |
| 110 | MARSHL-REQ-71 | Projection drift detection ← MARSHL-CAP-6 | Marshal shall detect divergence between the canonical skill tree and a projected tree ← MARSHL-CAP-6 |
| 111 | MARSHL-REQ-72 | Adapter probe ← MARSHL-CAP-6 | Marshal shall let the operator capture what an adapter supports on this machine ← MARSHL-CAP-6 |
| 112 | MARSHL-REQ-73 | Conformance smoke ← MARSHL-CAP-6 | Marshal shall let the operator drive a canonical smoke story end to end on a named adapter ← MARSHL-CAP-6 |
| 113 | MARSHL-REQ-74 | Conformance matrix ← MARSHL-CAP-6 | Marshal shall accumulate per-adapter conformance results, keyed by host, into a dated, tracked artifact ← MARSHL-CAP-6 |
| 114 | MARSHL-REQ-75 | Entry-file family drift check ← MARSHL-CAP-6 | Marshal shall detect and report divergence across the cross-tool instruction-file family ← MARSHL-CAP-6 |
| 115 | MARSHL-REQ-76 | First-run acknowledgement per adapter ← MARSHL-CAP-6 | Marshal shall surface each adapter's first-run requirement and unattended-use caveat once and record it ← MARSHL-CAP-6 |
| 116 | MARSHL-REQ-77 | Adapter selection is project-scoped ← MARSHL-CAP-6 | Marshal shall resolve adapter and model choices per project ← MARSHL-CAP-6 |
| 117 | MARSHL-REQ-78 | Layered policy composition ← MARSHL-CAP-7 | Marshal shall compose the effective run policy from ordered layers with defined precedence ← MARSHL-CAP-7 |
| 118 | MARSHL-REQ-79 | Project-scoped policy without hand-editing ← MARSHL-CAP-7 | Marshal shall take project-specific values from the project layer, never from an edit to a shared file ← MARSHL-CAP-7 |
| 119 | MARSHL-REQ-80 | Per-story model tiering ← MARSHL-CAP-7 | Marshal shall select a story's model tier from its declared difficulty, without a between-batch config edit ← MARSHL-CAP-7 |
| 120 | MARSHL-REQ-81 | Single harness seam ← MARSHL-CAP-7 | Marshal shall pass all interaction with the underlying orchestrator through one internal module ← MARSHL-CAP-7 |
| 121 | MARSHL-REQ-82 | Policy validation ← MARSHL-CAP-7 | Marshal shall reject an invalid composed policy before launch ← MARSHL-CAP-7 |
| 122 | MARSHL-REQ-83 | Configuration is inspectable ← MARSHL-CAP-7 | Marshal shall show the operator the effective policy and where each value came from ← MARSHL-CAP-7 |
| 123 | MARSHL-REQ-84 | Package identity and layout ← MARSHL-CAP-8 | Marshal shall ship as a Python distribution that follows the crew convention ← MARSHL-CAP-8 |
| 124 | MARSHL-REQ-85 | Conda and wheel artifacts ← MARSHL-CAP-8 | Marshal shall be installable as a conda package and as a wheel ← MARSHL-CAP-8 |
| 125 | MARSHL-REQ-86 | Version and capability reporting ← MARSHL-CAP-8 | `marshal --version` shall report Marshal's version and the resolved harness version ← MARSHL-CAP-8 |
| 126 | MARSHL-REQ-87 | Upstream contribution register ← MARSHL-CAP-8 | Marshal shall track fixes that belong upstream as such, and not work around them indefinitely ← MARSHL-CAP-8 |

### b03: MARSHL-REQ-88 to MARSHL-REQ-149 (62 lines, FR-66 to FR-127)

| Line | Id | Before | After |
| --- | --- | --- | --- |
| 127 | MARSHL-REQ-88 | ← MARSHL-CAP-10 — The model is declared as data (a manifest file inside the package), not as | Marshal shall declare the seed model as data in a manifest file inside the package, not as code branches ← MARSHL-CAP-10 |
| 128 | MARSHL-REQ-89 | ← MARSHL-CAP-10 — Five classes are supported: `referenced`, `copied-managed`, `copied-seeded`, | The manifest shall support five classes: `referenced`, `copied-managed`, `copied-seeded`, `generated-derived` and `hybrid-managed-region` ← MARSHL-CAP-10 |
| 129 | MARSHL-REQ-90 | ← MARSHL-CAP-10 — The manifest supports an explicit `unclassified-deferred` state so that | The manifest shall support an explicit `unclassified-deferred` state, so that deferral is enumerated and never silent ← MARSHL-CAP-10 |
| 130 | MARSHL-REQ-91 | ← MARSHL-CAP-10 — A coverage check verifies that every artifact Genesis knows about carries | A coverage check shall verify that every artifact Genesis knows about carries exactly one class, and fail hard on an unclassified artifact ← MARSHL-CAP-10 |
| 131 | MARSHL-REQ-92 | ← MARSHL-CAP-10, MARSHL-CAP-17 — The manifest is versioned by model semver, independent of the | Marshal shall version the manifest by model semver, independent of the `pyforge-genesis` package version, and record both in installed state ← MARSHL-CAP-10, MARSHL-CAP-17 |
| 132 | MARSHL-REQ-93 | ← MARSHL-CAP-10, MARSHL-CAP-15 — The manifest declares the never-write path set (§ *The Extraction | The manifest shall declare the never-write path set, which the apply and update paths enforce ← MARSHL-CAP-10, MARSHL-CAP-15 |
| 133 | MARSHL-REQ-94 | ← MARSHL-CAP-14 — `marshal seed init <path>` creates a Dream-first repository tree at `<path>`, | `marshal seed init <path>` shall create a Dream-first repository tree at `<path>`, materializing every manifest artifact that applies to a new repo ← MARSHL-CAP-14 |
| 134 | MARSHL-REQ-95 | ← MARSHL-CAP-14 — `init` accepts `--slug` (the first BMAD project slug, defaulting to the | `init` shall accept `--slug`, the first BMAD project slug defaulting to the directory name, and `--agents`, a comma-separated adapter selection ← MARSHL-CAP-14 |
| 135 | MARSHL-REQ-96 | ← MARSHL-CAP-14 — `init` seeds exactly one Dream stub at `docs/dreams/<slug>.md` conforming to | `init` shall seed exactly one Dream stub at `docs/dreams/<slug>.md` that conforms to the Tier-0 frontmatter contract ← MARSHL-CAP-14 |
| 136 | MARSHL-REQ-97 | ← MARSHL-CAP-14 — `init` creates the BMAD multi-project subtree: | `init` shall create the BMAD multi-project subtree under `_bmad-output/projects/<slug>`, with `.bmad-config.toml`, the specs README and `PROJECTS.md` ← MARSHL-CAP-14 |
| 137 | MARSHL-REQ-98 | ← MARSHL-CAP-14 — `init` writes the `.gitignore` model region covering the tier rules: the | `init` shall write the `.gitignore` model region that covers the tier rules ← MARSHL-CAP-14 |
| 138 | MARSHL-REQ-99 | ← MARSHL-CAP-14, MARSHL-CAP-17 — `init` writes the state file recording `mode: init`, model version, CLI | `init` shall write the state file that records `mode: init`, the model and CLI versions, the selected agents and the per-artifact hashes ← MARSHL-CAP-14, MARSHL-CAP-17 |
| 139 | MARSHL-REQ-100 | ← MARSHL-CAP-14 — `init` refuses to run into a non-empty directory unless `--force`; the | `init` shall refuse to run into a non-empty directory unless the operator passes `--force` ← MARSHL-CAP-14 |
| 140 | MARSHL-REQ-101 | ← MARSHL-CAP-12 — `marshal seed adopt` runs detect → plan → confirm → apply and is dry-run by | `marshal seed adopt` shall run detect, plan, confirm and apply as a dry run by default, and execute only on `--apply` or `--yes` ← MARSHL-CAP-12 |
| 141 | MARSHL-REQ-102 | ← MARSHL-CAP-12 — Detect classifies each manifest artifact in the target repo as `absent`, | Detect shall classify each manifest artifact in the target repo as `absent`, `present-conformant`, `present-divergent` or `present-legacy` ← MARSHL-CAP-12 |
| 142 | MARSHL-REQ-103 | ← MARSHL-CAP-12 — `present-legacy` artifacts are recorded and preserved, never modified or | `adopt` shall record and preserve each `present-legacy` artifact, never modify or delete it, and list it in the state file's `legacy[]` ← MARSHL-CAP-12 |
| 143 | MARSHL-REQ-104 | ← MARSHL-CAP-12 — The plan is a machine-readable artifact written to disk (not only printed), | `adopt` shall write the plan to disk as a machine-readable artifact that lists each artifact's path, class, detected state, proposed action and rationale ← MARSHL-CAP-12 |
| 144 | MARSHL-REQ-105 | ← MARSHL-CAP-12 — Apply materializes only what the plan names. Artifacts already present are | Apply shall materialize only what the plan names and preserve present artifacts, except those of class `copied-managed` or `generated-derived` ← MARSHL-CAP-12 |
| 145 | MARSHL-REQ-106 | ← MARSHL-CAP-12 — `adopt` is idempotent: a second run on an unchanged repo produces an empty | `adopt` shall produce an empty plan and write nothing on a second run against an unchanged repo ← MARSHL-CAP-12 |
| 146 | MARSHL-REQ-107 | ← MARSHL-CAP-12 — `adopt --apply` refuses on a dirty git worktree, and refuses outside a git | `adopt --apply` shall refuse on a dirty git worktree and outside a git repository ← MARSHL-CAP-12 |
| 147 | MARSHL-REQ-108 | ← MARSHL-CAP-12, MARSHL-CAP-11 — `adopt` refuses (with a specific, actionable message) when a managed region or | `adopt` shall refuse, with a specific actionable message, when a managed region or managed file was hand-modified, unless the operator passes `--force` ← MARSHL-CAP-12, MARSHL-CAP-11 |
| 148 | MARSHL-REQ-109 | ← MARSHL-CAP-12 — `adopt` accepts `--skip <glob>` (recorded in state) and honors previously | `adopt` shall accept `--skip <glob>`, record it in state and honor previously recorded skips on later runs ← MARSHL-CAP-12 |
| 149 | MARSHL-REQ-110 | ← MARSHL-CAP-13 — `marshal seed check` is read-only and never writes to the repo (state file | `marshal seed check` shall only read and never write to the repo, the state file included ← MARSHL-CAP-13 |
| 150 | MARSHL-REQ-111 | ← MARSHL-CAP-13 — `check` exits non-zero on any HARD finding; `--strict` additionally fails on | `check` shall exit non-zero on any HARD finding, and on DRIFT findings as well under `--strict` ← MARSHL-CAP-13 |
| 151 | MARSHL-REQ-112 | ← MARSHL-CAP-13 — Findings are typed and stable, at minimum: `artifact-missing`, | `check` shall report typed, stable findings, among them `artifact-missing`, `managed-file-modified`, `derived-stale` and `state-invalid` ← MARSHL-CAP-13 |
| 152 | MARSHL-REQ-113 | ← MARSHL-CAP-13 — `check --json` emits a machine-readable report suitable for CI annotation. | `check --json` shall emit a machine-readable report suitable for CI annotation ← MARSHL-CAP-13 |
| 153 | MARSHL-REQ-114 | ← MARSHL-CAP-13 — `check` reports the repo's model version against the model version available | `check` shall report the repo's model version against the version in the installed package: behind, current or ahead ← MARSHL-CAP-13 |
| 154 | MARSHL-REQ-115 | ← MARSHL-CAP-13 — `check` runs offline and completes in under 5 seconds on a repo the size of | `check` shall run offline and finish in under 5 seconds on a repo the size of `local-recipes` ← MARSHL-CAP-13 |
| 155 | MARSHL-REQ-116 | ← MARSHL-CAP-15 — `marshal seed update` is two-phase: the default invocation writes a plan and | `marshal seed update` shall write a plan and change nothing by default, and apply the plan only under `--run` ← MARSHL-CAP-15 |
| 156 | MARSHL-REQ-117 | ← MARSHL-CAP-15, MARSHL-CAP-13 — Update verifies REFERENCED dependencies against their declared floors and | Update shall verify REFERENCED dependencies against their declared floors and report, without installing, anything missing or below floor ← MARSHL-CAP-15, MARSHL-CAP-13 |
| 157 | MARSHL-REQ-118 | ← MARSHL-CAP-15, MARSHL-CAP-17 — Migrations are ordered by model semver, applied exactly once, and recorded | Update shall order migrations by model semver, apply each exactly once and record it in state's `migrations_applied[]` ← MARSHL-CAP-15, MARSHL-CAP-17 |
| 158 | MARSHL-REQ-119 | ← MARSHL-CAP-15 — Migrations may only touch `copied-managed`, `generated-derived`, and | Migrations shall touch only `copied-managed`, `generated-derived` and `hybrid-managed-region` artifacts, and offer a `copied-seeded` change without imposing it ← MARSHL-CAP-15 |
| 159 | MARSHL-REQ-120 | ← MARSHL-CAP-15 — Update regenerates `copied-managed` files wholesale and recomputes | Update shall regenerate `copied-managed` files wholesale and recompute `generated-derived` files after the hash-guard checks pass ← MARSHL-CAP-15 |
| 160 | MARSHL-REQ-121 | ← MARSHL-CAP-11, MARSHL-CAP-15 — Update replaces only the marked span of `hybrid-managed-region` files. | Update shall replace only the marked span of `hybrid-managed-region` files ← MARSHL-CAP-11, MARSHL-CAP-15 |
| 161 | MARSHL-REQ-122 | ← MARSHL-CAP-15 — Update cannot write to any path in the never-write set (FR-71); an attempt is | Update shall refuse with a hard error any write to a path in the never-write set ← MARSHL-CAP-15 |
| 162 | MARSHL-REQ-123 | ← MARSHL-CAP-15 — `marshal seed update --force` maps to Copier `run_recopy` semantics (discard local | `marshal seed update --force` shall map to Copier `run_recopy` semantics and require explicit confirmation ← MARSHL-CAP-15 |
| 163 | MARSHL-REQ-124 | ← MARSHL-CAP-17 — Genesis writes one tool-owned state file recording: `model_version`, | Genesis shall write one tool-owned state file recording `model_version`, `mode`, `agents[]`, `managed[]`, `skips[]`, `legacy[]` and `migrations_applied[]` ← MARSHL-CAP-17 |
| 164 | MARSHL-REQ-125 | ← MARSHL-CAP-17 — The state file carries a prominent do-not-hand-edit header. | The state file shall carry a prominent do-not-hand-edit header ← MARSHL-CAP-17 |
| 165 | MARSHL-REQ-126 | ← MARSHL-CAP-17 — State is validated against a JSON schema on every read; an invalid state file | Marshal shall validate state against a JSON schema on every read and report an invalid state file as a `state-invalid` finding, not a crash ← MARSHL-CAP-17 |
| 166 | MARSHL-REQ-127 | ← MARSHL-CAP-17 — Genesis never hand-edits Copier's answers file; if Copier's answers file is | Genesis shall treat Copier's answers file, when used, as a second tool-owned file and never hand-edit it ← MARSHL-CAP-17 |
| 167 | MARSHL-REQ-128 | ← MARSHL-CAP-17, MARSHL-CAP-11 — Content hashes cover managed files and managed regions, enabling FR-86 / FR-90. | Genesis shall compute content hashes over managed files and managed regions, enabling FR-86 and FR-90 ← MARSHL-CAP-17, MARSHL-CAP-11 |
| 168 | MARSHL-REQ-129 | ← MARSHL-CAP-17 — The state file is git-tracked (it is repo metadata, not scratch). | Genesis shall track the state file in git, as repo metadata and not scratch ← MARSHL-CAP-17 |
| 169 | MARSHL-REQ-130 | ← MARSHL-CAP-11 — A managed region is delimited by begin/end markers carrying the region name and | Genesis shall delimit a managed region with begin and end markers that carry the region name and the model version that wrote it ← MARSHL-CAP-11 |
| 170 | MARSHL-REQ-131 | ← MARSHL-CAP-11 — Update replaces the span between markers by pure text substitution — never | Update shall replace the span between markers by pure text substitution, never a three-way merge, so a half-merged file cannot occur ← MARSHL-CAP-11 |
| 171 | MARSHL-REQ-132 | ← MARSHL-CAP-11 — Marker syntax is per file format (HTML comments for markdown, `#` comments | Genesis shall resolve marker syntax per file format through a format registry ← MARSHL-CAP-11 |
| 172 | MARSHL-REQ-133 | ← MARSHL-CAP-11 — If markers are absent in a file that should carry a region, Genesis inserts the | WHEN a file that should carry a region lacks markers, Genesis shall insert the region at its declared anchor, or append it ← MARSHL-CAP-11 |
| 173 | MARSHL-REQ-134 | ← MARSHL-CAP-11 — Deleting the markers is a sanctioned permanent opt-out: Genesis records it | Genesis shall treat deleted markers as a sanctioned permanent opt-out, record it in state and not reinsert them on later runs ← MARSHL-CAP-11 |
| 174 | MARSHL-REQ-135 | ← MARSHL-CAP-11 — Nested or overlapping regions are rejected with a specific error. | Genesis shall reject nested or overlapping regions with a specific error ← MARSHL-CAP-11 |
| 175 | MARSHL-REQ-136 | ← MARSHL-CAP-16 — The neutral contract (tiers, portability, Dream-first workflow) has exactly one | The manifest shall hold exactly one source of the neutral contract, from which all adapter files derive ← MARSHL-CAP-16 |
| 176 | MARSHL-REQ-137 | ← MARSHL-CAP-16 — V1 supports four adapters: Claude Code (`CLAUDE.md`), Cursor | Marshal shall support four adapters in V1: Claude Code, Cursor, GitHub Copilot and Gemini ← MARSHL-CAP-16 |
| 177 | MARSHL-REQ-138 | ← MARSHL-CAP-16, MARSHL-CAP-17, MARSHL-CAP-12 — Adapter selection is per-repo, recorded in state, and changeable later | Genesis shall select adapters per repo, record the selection in state and add adapters idempotently on a later `adopt --agents` ← MARSHL-CAP-16, MARSHL-CAP-17, MARSHL-CAP-12 |
| 178 | MARSHL-REQ-139 | ← MARSHL-CAP-16 — For an adapter file that already exists with repo-specific content | Genesis shall deliver the model content to an adapter file with repo-specific content as a managed region, never by overwriting it ← MARSHL-CAP-16 |
| 179 | MARSHL-REQ-140 | ← MARSHL-CAP-18 — Model templates ship inside the `pyforge-marshal` package (as `pyforge/marshal/seed/templates/` package data — re-issued 2026-08-10, correct-course); no runtime fetch | Marshal shall ship the model templates inside the `pyforge-marshal` package as package data, with no runtime fetch for any verb ← MARSHL-CAP-18 |
| 180 | MARSHL-REQ-141 | ← MARSHL-CAP-18 — `--template <path\|url>` overrides the in-package templates, for development and | `--template <path\|url>` shall override the in-package templates, for development and for teams that fork the model ← MARSHL-CAP-18 |
| 181 | MARSHL-REQ-142 | ← MARSHL-CAP-14, MARSHL-CAP-15 — Genesis wraps Copier via its public API only (`run_copy`, `run_update`, | Genesis shall wrap Copier through its public API only, with no reliance on `Worker` internals or private modules ← MARSHL-CAP-14, MARSHL-CAP-15 |
| 182 | MARSHL-REQ-143 | ← MARSHL-CAP-14, MARSHL-CAP-15, MARSHL-CAP-12 — Copier's code-executing template features remain gated behind an explicit | Genesis shall gate Copier's code-executing template features behind an explicit `--unsafe` flag ← MARSHL-CAP-14, MARSHL-CAP-15, MARSHL-CAP-12 |
| 183 | MARSHL-REQ-144 | ← MARSHL-CAP-8 — Genesis is distributed as a pixi workspace member producing a conda package, | Marshal shall distribute Genesis as a pixi workspace member that produces a conda package, wheel and sdist ← MARSHL-CAP-8 |
| 184 | MARSHL-REQ-145 | ← MARSHL-CAP-12, MARSHL-CAP-13 — All verbs support `--json` for machine consumption and `--quiet` for | Every seed verb shall support `--json` for machine consumption and `--quiet` for unattended runs ← MARSHL-CAP-12, MARSHL-CAP-13 |
| 185 | MARSHL-REQ-146 | ← MARSHL-CAP-12, MARSHL-CAP-15 — All mutating verbs support `--dry-run` explicitly (and default to it where | Every mutating verb shall support `--dry-run` explicitly, and default to it where FR-79 requires ← MARSHL-CAP-12, MARSHL-CAP-15 |
| 186 | MARSHL-REQ-147 | ← MARSHL-CAP-297, MARSHL-CAP-17 — `marshal seed version` reports both the CLI version and the bundled model version. | `marshal seed version` shall report both the CLI version and the bundled model version ← MARSHL-CAP-297, MARSHL-CAP-17 |
| 187 | MARSHL-REQ-148 | ← MARSHL-CAP-13 — Non-zero exit codes are distinct and documented per failure mode (conformance | Marshal shall give seed failures distinct, documented non-zero exit codes per failure mode: conformance, precondition and internal error ← MARSHL-CAP-13 |
| 188 | MARSHL-REQ-149 | ← MARSHL-CAP-10 — A `marshal seed explain <artifact>` verb prints an artifact's class, rationale, and | `marshal seed explain <artifact>` shall print an artifact's class, rationale and update behavior ← MARSHL-CAP-10 |

### b04: MARSHL-REQ-150 to MARSHL-REQ-205 (56 lines)

| Line | Id | Before | After |
| --- | --- | --- | --- |
| 189 | MARSHL-REQ-150 | Correct fleet-wide TEA signal ← spec-pyforge-testing-charter TEST-CAP-1 | The dashboard shall read its `tea` completeness signal from the canonical test location ← spec-pyforge-testing-charter TEST-CAP-1 |
| 190 | MARSHL-REQ-151 | One automation path, run for real per station ← spec-pyforge-testing-charter TEST-CAP-2 | `bmad_tea_playwright.py` shall produce every station's `test-architecture.md` ← spec-pyforge-testing-charter TEST-CAP-2 |
| 191 | MARSHL-REQ-152 | Shared test-support package ← spec-pyforge-testing-charter TEST-CAP-3 | Marshal shall provide a shared test-support package, `pyforge-testing-kit`, seeded from Marshal's four real mocks ← spec-pyforge-testing-charter TEST-CAP-3 |
| 192 | MARSHL-REQ-153 | Coverage gate enforced, not just measured ← spec-pyforge-testing-charter TEST-CAP-4 | CI shall fail a PR that drops a touched package below its station's coverage threshold, naming the module ← spec-pyforge-testing-charter TEST-CAP-4 |
| 193 | MARSHL-REQ-154 | Test architecture stays current as stories land ← spec-pyforge-testing-charter TEST-CAP-5 | The test-architecture generator shall keep each document true as code lands, on each re-run ← spec-pyforge-testing-charter TEST-CAP-5 |
| 194 | MARSHL-REQ-155 | Fleet-wide staleness detection ← MARSHL-CAP-132 | Marshal shall report every loop home's distance from `main` with one command ← MARSHL-CAP-132 |
| 195 | MARSHL-REQ-156 | Fast-forward and push with a clean-worktree check ← MARSHL-CAP-133 | `refresh` shall fast-forward only and refuse on a dirty worktree ← MARSHL-CAP-133 |
| 196 | MARSHL-REQ-157 | Policy re-render as a checked step of the same refresh ← MARSHL-CAP-134 | `refresh` shall re-render the harness policy with `marshal config --write-harness-policy` as a checked step ← MARSHL-CAP-134 |
| 197 | MARSHL-REQ-158 | Promotion runs on landing, not on memory ← MARSHL-CAP-229 | Marshal shall trigger ledger promotion mechanically at landing ← MARSHL-CAP-229 |
| 198 | MARSHL-REQ-159 | Staleness is detectable on its own ← MARSHL-CAP-230 | A check shall answer whether the tracked ledger is behind git, independently of any run ← MARSHL-CAP-230 |
| 199 | MARSHL-REQ-160 | The check is real, never approximated ← MARSHL-CAP-231 | The ledger check shall read git and the ledger and never infer from the feed ← MARSHL-CAP-231 |
| 200 | MARSHL-REQ-161 | Promotion never races the orchestrator, and never downgrades ← MARSHL-CAP-232, MARSHL-CAP-234 | Promotion shall run as the single writer, never racing the orchestrator and never downgrading a terminal state ← MARSHL-CAP-232, MARSHL-CAP-234 |
| 201 | MARSHL-REQ-162 | One resolver, one override table ← MARSHL-CAP-80 | Marshal shall resolve slug to path in one function with one exception table ← MARSHL-CAP-80 |
| 202 | MARSHL-REQ-163 | `PROJECT_SOURCES` is derived, not declared ← MARSHL-CAP-81 | The dashboard shall derive `PROJECT_SOURCES` by discovering projects, not by hard-coding them ← MARSHL-CAP-81 |
| 203 | MARSHL-REQ-164 | Resolution ships in `data.js`; the JS never re-derives ← MARSHL-CAP-82 | Generation shall compute path resolution once into `data.js`, so the JS never re-derives it ← MARSHL-CAP-82 |
| 204 | MARSHL-REQ-165 | An unresolvable slug fails loud ← MARSHL-CAP-83 | Generation shall exit non-zero and name an unresolvable slug, rather than emit a row for it ← MARSHL-CAP-83 |
| 205 | MARSHL-REQ-166 | Fixture-based meta-tests for `dream_chain_check.py` ← MARSHL-CAP-293 | Fixture trees of known-good and known-bad shape shall assert the exact findings of `dream_chain_check.py` ← MARSHL-CAP-293 |
| 206 | MARSHL-REQ-167 | Fixture-based meta-tests for `bmad_drift_check.py` ← MARSHL-CAP-294 | Fixture trees shall assert the exact findings of `bmad_drift_check.py` for pin-missing, archive-misplaced, stray-file and spec-status-stale ← MARSHL-CAP-294 |
| 207 | MARSHL-REQ-168 | A detector-incident log ← MARSHL-CAP-295 | A tracked companion shall record each detector incident: its date, detector, wrong claim and true value ← MARSHL-CAP-295 |
| 208 | MARSHL-REQ-169 | The `--dreams` hygiene mode ← MARSHL-CAP-296 | The detector shall offer a `--dreams` hygiene mode that reports Dream-tier hygiene findings ← MARSHL-CAP-296 |
| 209 | MARSHL-REQ-170 | Orchestrated chain regeneration ← MARSHL-CAP-102 | Marshal shall regenerate a project's planning chain in one invocation, in dependency order ← MARSHL-CAP-102 |
| 210 | MARSHL-REQ-171 | Code-status preservation ← MARSHL-CAP-103 | Regeneration shall give every story key that was `status=done` before it the identical key afterwards ← MARSHL-CAP-103 |
| 211 | MARSHL-REQ-172 | Chain-completeness audit mode ← MARSHL-CAP-104 | A read-only audit mode shall report, per project, which chain layers exist and which are missing ← MARSHL-CAP-104 |
| 212 | MARSHL-REQ-173 | Orphan detection with review-gated cleanup ← MARSHL-CAP-105 | Marshal shall report specs that reference deleted Dreams and epics that reference orphaned specs, and delete nothing without review ← MARSHL-CAP-105 |
| 213 | MARSHL-REQ-174 | Configurable per-project invocation ← MARSHL-CAP-106 | The chain shall run for one named project without touching another project's tree ← MARSHL-CAP-106 |
| 214 | MARSHL-REQ-175 | One governed surface ← MARSHL-CAP-21 | Marshal shall expose capabilities as named tools with typed arguments and structured answers ← MARSHL-CAP-21 |
| 215 | MARSHL-REQ-176 | The surface survives a clone ← MARSHL-CAP-22 | Marshal shall register its tool surface per home through the rendered `marshal init` `.mcp.json`, so the surface survives a clone ← MARSHL-CAP-22 |
| 216 | MARSHL-REQ-177 | CLI ⇄ tool parity is gated, not reviewed ← MARSHL-CAP-23 | A check shall fail when a capability is present in one of the CLI and the tool surface and absent from the other ← MARSHL-CAP-23 |
| 217 | MARSHL-REQ-178 | Coverage is measured, not assumed ← MARSHL-CAP-24 | Marshal shall report per-station tool-surface coverage as a number ← MARSHL-CAP-24 |
| 218 | MARSHL-REQ-179 | The leaf exists and is provably a leaf ← spec-pyforge-core CORE-CAP-1 | A meta-test shall fail the build if any module of the pure-stdlib leaf imports from `pyforge.<station>` ← spec-pyforge-core CORE-CAP-1 |
| 219 | MARSHL-REQ-180 | Atomic write has one implementation ← spec-pyforge-core CORE-CAP-2 | The story that extracts the atomic-write primitive shall remove all 20 measured copies across the stations that have them ← spec-pyforge-core CORE-CAP-2 |
| 220 | MARSHL-REQ-181 | The verdict lattice is declared once ← spec-pyforge-core CORE-CAP-3 | The leaf shall declare the verdict lattice once, with doctor's `{0, 2, 130}` as an enforced narrowing of warden's `{0, 1, 2, 130}` ← spec-pyforge-core CORE-CAP-3 |
| 221 | MARSHL-REQ-182 | One report envelope ← spec-pyforge-core CORE-CAP-4 | The leaf shall hold one base report envelope that warden's schema extends and that doctor's and marshal's schemas resolve to ← spec-pyforge-core CORE-CAP-4 |
| 222 | MARSHL-REQ-183 | One exception root ← spec-pyforge-core CORE-CAP-5 | The leaf shall hold one exception root, to which herald's and mason's independent roots re-parent without changing any `except` clause ← spec-pyforge-core CORE-CAP-5 |
| 223 | MARSHL-REQ-184 | The subprocess seam is reconciled ← spec-pyforge-core CORE-CAP-6 | The leaf shall provide one subprocess guard, chosen between `cli_bridge.run_cli_json` and `ProcessPort`, through which marshal's modules route ← spec-pyforge-core CORE-CAP-6 |
| 224 | MARSHL-REQ-185 | A second implementation cannot appear unnoticed ← spec-pyforge-core CORE-CAP-7 | A sole-ownership meta-test per extracted primitive shall fail the build when a second implementation appears under `src/shared/packages/` ← spec-pyforge-core CORE-CAP-7 |
| 225 | MARSHL-REQ-186 | A baseline can be stamped for one spec ← MARSHL-CAP-235 | `--write-baseline` shall accept a repeatable `--spec NAME`, merging only the named specs into the committed baseline and leaving every other entry byte-identical ← MARSHL-CAP-235 |
| 226 | MARSHL-REQ-187 | A moved contract reconciles only the paths it names ← MARSHL-CAP-236 | The drift pass shall check each drifted file against the memlog's text, clearing named paths and surfacing unnamed paths as non-gating ← MARSHL-CAP-236 |
| 227 | MARSHL-REQ-188 | The standing 61 findings are dispositioned, not carried ← MARSHL-CAP-237 | Marshal shall resolve the standing 61 findings, each either reconciled through its spec or scoped-stamped with its reasoning recorded in that spec's memlog ← MARSHL-CAP-237 |
| 228 | MARSHL-REQ-189 | Neither fix can regress into the blanket it replaces ← MARSHL-CAP-238 | Mutation tests shall run both ways on the `--spec` scoping and the per-spec short-circuit, so neither fix regresses into a blanket ← MARSHL-CAP-238 |
| 229 | MARSHL-REQ-190 | A Spec cannot declare a surface it has no contract for ← MARSHL-CAP-241 | The drift gate shall refuse a Spec that declares a surface for which it holds no contract ← MARSHL-CAP-241 |
| 230 | MARSHL-REQ-191 | The presumed set is worked down by measurement, not carried ← MARSHL-CAP-240 | Marshal shall work down the set of `[drift-presumed]` entries by measurement, not carry it unexamined ← MARSHL-CAP-240 |
| 231 | MARSHL-REQ-192 | The planning chain regenerates itself, and audits whether it is coherent ← MARSHL-CAP-102, MARSHL-CAP-103, MARSHL-CAP-104, MARSHL-CAP-105, MARSHL-CAP-106 | Marshal shall regenerate the planning chain itself and audit whether the chain is coherent ← MARSHL-CAP-102, MARSHL-CAP-103, MARSHL-CAP-104, MARSHL-CAP-105, MARSHL-CAP-106 |
| 232 | MARSHL-REQ-193 | Single-story dispatch is a marshal verb, not a session's discipline ← MARSHL-CAP-159, MARSHL-CAP-160, MARSHL-CAP-161, MARSHL-CAP-162, MARSHL-CAP-163, MARSHL-CAP-164, MARSHL-CAP-166 | Marshal shall dispatch a single story through a marshal verb, not through a session's discipline ← MARSHL-CAP-159, MARSHL-CAP-160, MARSHL-CAP-161, MARSHL-CAP-162, MARSHL-CAP-163, MARSHL-CAP-164, MARSHL-CAP-166 |
| 233 | MARSHL-REQ-194 | Velocity captures hand-driven work ← MARSHL-CAP-84, MARSHL-CAP-85, MARSHL-CAP-86 | The dashboard velocity measure shall capture hand-driven work ← MARSHL-CAP-84, MARSHL-CAP-85, MARSHL-CAP-86 |
| 234 | MARSHL-REQ-195 | Liveness is one command ← MARSHL-CAP-64, MARSHL-CAP-65, MARSHL-CAP-66 | Marshal shall report liveness through one command ← MARSHL-CAP-64, MARSHL-CAP-65, MARSHL-CAP-66 |
| 235 | MARSHL-REQ-196 | A landing never re-dispatches the story it just landed ← MARSHL-CAP-244 | The fleet campaign supervisor shall not re-dispatch a story it just landed, in the window between a dispatch session exiting and the landing ← MARSHL-CAP-244 |
| 236 | MARSHL-REQ-197 | A harness's own usage-wall wording is a transient outcome ← MARSHL-CAP-245 | `classify_session_log` shall classify a harness's own usage-wall wording as a transient outcome ← MARSHL-CAP-245 |
| 237 | MARSHL-REQ-198 | `--harness` outranks a dead tier-map harness ← MARSHL-CAP-246 | An explicit `--harness` flag shall outrank a dead inline-table tier-map harness in the harness walk ← MARSHL-CAP-246 |
| 238 | MARSHL-REQ-199 | Landing evidence carries the station in every shape ← MARSHL-CAP-247 | The AD-24 templated merge subject shall carry the station slug by default, in every landing-evidence shape ← MARSHL-CAP-247 |
| 239 | MARSHL-REQ-200 | The promoter reads a spec through its banner ← MARSHL-CAP-248 | `is_valid_spec_text` and `parse_declared_surface` shall accept a leading `<!-- … -->` banner block ← MARSHL-CAP-248 |
| 240 | MARSHL-REQ-201 | Verification sees the merge result ← MARSHL-CAP-249 | `dispatch land` shall materialise the merge result with `git merge-tree --write-tree origin/main <head>`, so verification sees it ← MARSHL-CAP-249 |
| 241 | MARSHL-REQ-202 | The landing record follows the session's write, not the primary's directory ← MARSHL-CAP-250 | `dispatch_land_finalize` shall read the dispatch worktree's `implementation-artifacts/` as a discovery source for the landing record ← MARSHL-CAP-250 |
| 242 | MARSHL-REQ-203 | The campaign reads the ledger it just promoted ← MARSHL-CAP-251 | The next campaign cycle shall read the tracked ledger that finalize promoted onto `origin/main` ← MARSHL-CAP-251 |
| 243 | MARSHL-REQ-204 | A blocked outcome never lands ← MARSHL-CAP-252 | A session that ends `blocked` shall produce no PR, no `done` promotion and a `dispatch-blocked` journal entry ← MARSHL-CAP-252 |
| 244 | MARSHL-REQ-205 | MRS-DISP-043 speaks for an uncatalogued model ← MARSHL-CAP-253 | The fails-safe guard `MRS-DISP-043` shall fire for a model that is catalogued under no provider ← MARSHL-CAP-253 |

### b05: MARSHL-REQ-206 to MARSHL-REQ-265 (60 lines; REQ-229 and REQ-232 restored from FR-229 and FR-232)

| Line | Id | Before | After |
| --- | --- | --- | --- |
| 245 | MARSHL-REQ-206 | `marshal watch` follows the engine that is actually driving the station ← MARSHL-CAP-254 | `marshal watch` shall follow the engine that is actually driving the station ← MARSHL-CAP-254 |
| 246 | MARSHL-REQ-207 | Landing evidence is intent-scoped, not just station-scoped ← MARSHL-CAP-255 | Only the landing-evidence shapes that marshal mints for a landing shall mark a key merged ← MARSHL-CAP-255 |
| 247 | MARSHL-REQ-208 | The banner-skip family is complete ← MARSHL-CAP-256 | The banner-skip family, including both copies of `_skip_leading_banner`, shall tolerate leading whitespace and a BOM ← MARSHL-CAP-256 |
| 248 | MARSHL-REQ-209 | The six accumulated violations are cleared ← spec-pyforge-core CORE-CAP-9 | `pyforge-core-test` shall report 0 failed on `main`, with the six accumulated violations cleared ← spec-pyforge-core CORE-CAP-9 |
| 249 | MARSHL-REQ-210 | The conformance suite is a PR gate ← spec-pyforge-core CORE-CAP-8 | CI shall run the `pyforge-core-test` pixi task in a `core-test` job beside the eight station jobs on every PR ← spec-pyforge-core CORE-CAP-8 |
| 250 | MARSHL-REQ-211 | The hand ledger sync repairs unrelated feed drift itself ← MARSHL-CAP-265 *(amended 2026-09-28, § 31.7)* | The hand ledger sync shall repair unrelated feed drift itself ← MARSHL-CAP-265 |
| 251 | MARSHL-REQ-212 | A landing refusal whose story has since landed is reported as superseded ← MARSHL-CAP-266 | `marshal status` shall report a landing refusal whose story has since landed as superseded, keeping the newest dispatch run's findings verbatim ← MARSHL-CAP-266 |
| 252 | MARSHL-REQ-213 | A loop-home refresh sends its proven fast-forward past the pre-push preflight ← MARSHL-CAP-267 | `refresh` shall send its proven fast-forward of `loop/<slug>` past the pre-push preflight ← MARSHL-CAP-267 |
| 253 | MARSHL-REQ-214 | The landing heal sees every merge conflict ← MARSHL-CAP-268 | `merge_tree_conflict_paths` shall return git's own conflicted-file list, so the landing heal sees every merge conflict ← MARSHL-CAP-268 |
| 254 | MARSHL-REQ-215 | The ledger union heal merges the base ← MARSHL-CAP-269 | The landing heal shall probe `refs/remotes/origin/main` after a fetch and heal a ledger-only conflict ← MARSHL-CAP-269 |
| 255 | MARSHL-REQ-216 | Every remote-tracking read names the full ref ← MARSHL-CAP-270 | Marshal shall name every remote-tracking ref that it hands to git as `refs/remotes/<remote>/<branch>` ← MARSHL-CAP-270 |
| 256 | MARSHL-REQ-217 | Every local-branch read names the full ref ← MARSHL-CAP-271 | Marshal shall name every local branch that it hands to git to read as `refs/heads/<branch>` ← MARSHL-CAP-271 |
| 257 | MARSHL-REQ-218 | The shared test kit's branch guards diff against the remote ← MARSHL-CAP-272 | `branch_diff_guard` shall default to `refs/remotes/origin/main`, so the shared test kit's branch guards diff against the remote ← MARSHL-CAP-272 |
| 258 | MARSHL-REQ-219 | A dispatch carries its own scope, never the shared marker ← MARSHL-CAP-273 | `marshal factory dispatch` and every `factory drain` cycle shall carry their own scope and never read the primary checkout's shared marker ← MARSHL-CAP-273 |
| 259 | MARSHL-REQ-220 | A drain can be asked what it would dispatch before it launches anything ← MARSHL-CAP-274 | `marshal factory drain --plan` shall compute each station's queue through the same read-only planner as a real drain, launching nothing ← MARSHL-CAP-274 |
| 260 | MARSHL-REQ-221 | A follow-up review a landed story recommends is carried into the deferred-work ledger ← MARSHL-CAP-275 | `dispatch_land_finalize` shall carry the follow-up review that a landed story recommends into the deferred-work ledger ← MARSHL-CAP-275 |
| 261 | MARSHL-REQ-222 | A landed dispatch reads completed even when the primary checkout cannot be fast-forwarded ← MARSHL-CAP-276 | The dispatch supervisor shall report a landed dispatch as completed even when the primary checkout cannot be fast-forwarded ← MARSHL-CAP-276 |
| 262 | MARSHL-REQ-223 | A landing's ledger promotion reaches origin/main, and a failed one is never silent ← MARSHL-CAP-277 | The landing shall publish its ledger promotion to `origin/main` and never fail silently ← MARSHL-CAP-277 |
| 263 | MARSHL-REQ-224 | The switch script runs where it is documented to run ← MARSHL-CAP-278 | WHEN the scope primitive will not load, `scripts/bmad-switch` shall re-execute itself once under the Guild environment ← MARSHL-CAP-278 |
| 264 | MARSHL-REQ-225 | Seed check judges the paths the manifest means ← MARSHL-CAP-279 | `seed check` shall render `{{ slug }}` with the project it already resolves, so it judges the paths the manifest means ← MARSHL-CAP-279 |
| 265 | MARSHL-REQ-226 | The front door names the environment a roster station runs in ← spec-pyforge-core CORE-CAP-11 | The front door shall refuse a roster token that is not installed as not installed here, naming its environment ← spec-pyforge-core CORE-CAP-11 |
| 266 | MARSHL-REQ-227 | The dispatch supervisor judges merge facts from origin/main ← MARSHL-CAP-280 | `gather_dispatch_git_facts` shall read `branch_merged` and `story_merged_on_main` from `origin/main` ← MARSHL-CAP-280 |
| 267 | MARSHL-REQ-228 | A drain runs the follow-up review a landed story recommended ← MARSHL-CAP-281 | A drain shall treat a run on a `done` spec whose `followup_review_recommended` is true as a follow-up review run ← MARSHL-CAP-281 |
| 268 | MARSHL-REQ-229 | decomposes into Epic 77 (Story 77.1). | Marshal shall open every dispatch session on the shared codegraph index ← MARSHL-CAP-282 |
| 269 | MARSHL-REQ-230 | A landing unions append-only memlogs instead of refusing ← MARSHL-CAP-283 | WHEN a forge merge fails on append-only memlog conflicts, the landing shall union the memlogs instead of refusing ← MARSHL-CAP-283 |
| 270 | MARSHL-REQ-231 | A dispatch landing waits for its PR's checks and refuses on a red one ← MARSHL-CAP-284 | The dispatch landing shall poll the PR head's check runs before the forge merge and refuse on a red one ← MARSHL-CAP-284 |
| 271 | MARSHL-REQ-232 | decomposes into Epic 84 (Story 84.1). | Marshal shall read every harness's live model list in an operator-run refresh and report drift ← MARSHL-CAP-285 |
| 272 | MARSHL-REQ-233 | A verification refusal goes back to the session that wrote the change for one fix turn ← MARSHL-CAP-286 | Dispatch shall send a verification refusal back to the session that wrote the change for one fix turn, behind `pyforge.marshal.verify_fix_loop` ← MARSHL-CAP-286 |
| 273 | MARSHL-REQ-234 | Preserved work is an annotated tag in every mode, and nothing removes a working copy it does not hold ← MARSHL-CAP-287 | Marshal shall preserve work in every mode as an annotated tag, and never remove a working copy it does not hold ← MARSHL-CAP-287 |
| 274 | MARSHL-REQ-235 | A dev pass receives relevant team-memory feedback before it starts ← MARSHL-CAP-288 | WHEN `[context.recall]` is enabled, Marshal shall start a `bmad-loop` dev session and a single-story dispatch session with relevant team-memory feedback ← MARSHL-CAP-288 |
| 275 | MARSHL-REQ-236 | A review pass sees the same feedback the dev pass saw ← MARSHL-CAP-289 | The review pass of a story dispatch shall carry the identical feedback block as its dev pass, with no second `scribe recall` ← MARSHL-CAP-289 |
| 276 | MARSHL-REQ-237 | The recall injection is its own `[context]` layer ← MARSHL-CAP-290 | `[context.recall]` shall gate the recall query on both engines through `enabled` and `aggressiveness` ← MARSHL-CAP-290 |
| 277 | MARSHL-REQ-238 | A recall miss or failure injects nothing ← MARSHL-CAP-291 | A grounded recall miss or a failed query shall inject no text on either engine and record `miss` or `failed` on the run ← MARSHL-CAP-291 |
| 278 | MARSHL-REQ-239 | A dispatch landing records which CI surfaces were paused when it merged ← MARSHL-CAP-292 | WHEN `pyforge.marshal.landing_ci_pauses` is on, the dispatch landing shall read `pyforge steward ci status --json` once and record the paused CI surfaces ← MARSHL-CAP-292 |
| 279 | MARSHL-REQ-240 | One verb runs a fresh-context review of one chain artifact ← MARSHL-CAP-298 | `marshal factory challenge` shall run a fresh-context review of one chain artifact, for one stage of mint, decompose, readiness, drift or rules ← MARSHL-CAP-298 |
| 280 | MARSHL-REQ-241 | The `[challenge]` policy block configures the challenger, and absent means off ← MARSHL-CAP-299 | `marshal-policy.toml` shall accept a `[challenge]` block that configures the challenger, and an absent block means off ← MARSHL-CAP-299 |
| 281 | MARSHL-REQ-242 | Dispatch runs the readiness stage on a story spec before the dev session starts ← MARSHL-CAP-300 | WHEN `[challenge].stages` includes `readiness`, `marshal factory dispatch` shall run the `readiness` stage on a story spec before the dev session starts ← MARSHL-CAP-300 |
| 282 | MARSHL-REQ-243 | The drift stage reads an epic's code against its Spec at retro time ← MARSHL-CAP-301 | `marshal factory challenge --stage drift --epic <n>` shall read an epic's code against its Spec at retro time ← MARSHL-CAP-301 |
| 283 | MARSHL-REQ-244 | One audit sweep reports where the fleet stands ← MARSHL-CAP-302 | `marshal factory challenge --audit` shall report in one sweep where the fleet stands ← MARSHL-CAP-302 |
| 284 | MARSHL-REQ-245 | An accepted finding travels the chain's only write path ← MARSHL-CAP-303 | `marshal factory challenge resolve` shall carry an accepted finding along the chain's only write path ← MARSHL-CAP-303 |
| 285 | MARSHL-REQ-246 | Marshal's public contract is one companion the suite keeps complete ← MARSHL-CAP-304 | Marshal's Spec folder shall carry a `contract.md` that lists every CLI verb path and every `marshal-mcp` tool, kept complete by the suite ← MARSHL-CAP-304 |
| 286 | MARSHL-REQ-247 | Marshal's suite is an oracle off the monorepo ← MARSHL-CAP-305 | Marshal's suite shall have a package half that reads nothing in the repository outside the package, and a live-tree half ← MARSHL-CAP-305 |
| 287 | MARSHL-REQ-248 | The landing reads Doctor's spec-surface verdict by its command, never by import ← MARSHL-CAP-261 | The dispatch landing shall read Doctor's spec-surface verdict from Doctor's own command output, never by import ← MARSHL-CAP-261 |
| 288 | MARSHL-REQ-249 | A loop-home read outside the publisher fails the suite unless it is tagged ← MARSHL-CAP-227 | A read of the loop home or of a run-state file outside the publisher shall fail marshal's suite unless the line is tagged ← MARSHL-CAP-227 |
| 289 | MARSHL-REQ-250 | The leaf's public surface is written down, and the suite reds what it lacks ← spec-pyforge-core:CORE-CAP-12 | The suite shall fail when the leaf's public surface is missing from its companion contract ← spec-pyforge-core:CORE-CAP-12 |
| 290 | MARSHL-REQ-251 | One function answers the root of record and the forge slug ← spec-pyforge-core:CORE-CAP-13 | One leaf function shall return the root of record, that root's forge repository slug and the source of the answer ← spec-pyforge-core:CORE-CAP-13 |
| 291 | MARSHL-REQ-252 | The core suite has a package half a second root runs from the package alone ← spec-pyforge-core:CORE-CAP-14 | The core suite shall have a package half that passes from a copy of the package alone, and a live-tree half ← spec-pyforge-core:CORE-CAP-14 |
| 292 | MARSHL-REQ-253 | The kit's public surface is written down, and its suite reds what it lacks ← spec-pyforge-testing-charter:TEST-CAP-6 | The suite shall fail when the kit's public surface is missing from its companion contract ← spec-pyforge-testing-charter:TEST-CAP-6 |
| 293 | MARSHL-REQ-254 | The kit's own suite runs without the host ← spec-pyforge-testing-charter:TEST-CAP-7 | The kit's suite shall have a package half that passes with no host package on the path, and a live-tree half ← spec-pyforge-testing-charter:TEST-CAP-7 |
| 294 | MARSHL-REQ-255 | An unattended dispatch runs only on a harness whose deny hook is live-verified ← MARSHL-CAP-306 | Marshal shall run an unattended dispatch only on a harness whose deny hook is live-verified ← MARSHL-CAP-306 |
| 295 | MARSHL-REQ-256 | The loop-home root resolves in one leaf function ← spec-pyforge-core:CORE-CAP-15 | One leaf function shall answer where bmad-loop homes live, honoring the `BMAD_LOOP_HOME_ROOT` override ← spec-pyforge-core:CORE-CAP-15 |
| 296 | MARSHL-REQ-257 | A story key names its initiative, and the story feed is the ticket tree ← MARSHL-CAP-307 | From the cutover to BMAD v7, marshal shall read the stories, their order and their status from a station's ticket tree ← MARSHL-CAP-307 |
| 297 | MARSHL-REQ-258 | A dependency on another station's story holds a ticket back ← MARSHL-CAP-308 | Marshal shall hold back a ticket whose `needs:` line names a ticket of another initiative ← MARSHL-CAP-308 |
| 298 | MARSHL-REQ-259 | `factory spin` refuses by name, and the loop homes are parked ← MARSHL-CAP-309 | From the cutover, marshal shall launch no bmad-loop run and `marshal factory spin` refuses by name ← MARSHL-CAP-309 |
| 299 | MARSHL-REQ-260 | Marshal's rules for a build session are overrides and gates ← MARSHL-CAP-310 | Marshal shall give each behaviour it added to `bmad-build-auto` by editing its files one named home, an override or a gate ← MARSHL-CAP-310 |
| 300 | MARSHL-REQ-261 | A dispatch worktree is its own project root ← MARSHL-CAP-311 | Before it launches, marshal shall make sure a session in a dispatch worktree resolves that worktree as its project root ← MARSHL-CAP-311 |
| 301 | MARSHL-REQ-262 | One table maps every ticket status, `built` among them ← MARSHL-CAP-312 | One table in marshal's core shall map each plan status and board state to what marshal does with it, `built` among them ← MARSHL-CAP-312 |
| 302 | MARSHL-REQ-263 | One resolver answers where the planning store is ← spec-pyforge-core:CORE-CAP-16 | One module in the leaf shall answer the program folder, a station's initiative folder and the path of `tickets.py` ← spec-pyforge-core:CORE-CAP-16 |
| 303 | MARSHL-REQ-264 | One reader runs the ticket tree's own script ← spec-pyforge-core:CORE-CAP-17 | One leaf module shall run the ticket tree's own script to read the tree ← spec-pyforge-core:CORE-CAP-17 |
| 304 | MARSHL-REQ-265 | The kit builds a ticket tree a test can read ← spec-pyforge-testing-charter:TEST-CAP-8 | The testing kit shall write a small v7 store under a directory a test gives, with the statuses, prerequisites and notes it needs ← spec-pyforge-testing-charter:TEST-CAP-8 |

### c01: MARSHL-CAP-1 to MARSHL-CAP-40 (40 lines; the capabilities companion begins)

| Line | Id | Words before | After (before: `capabilities-pyforge-marshal.md` § the id, byte for byte) |
| --- | --- | --- | --- |
| 305 | MARSHL-CAP-1 | 187 | Marshal shall let an operator create an isolated, policy-composed, preflight-verified loop home and prove that several homes are isolated |
| 306 | MARSHL-CAP-2 | 161 | Marshal shall let an operator launch or resume a gated run that something outside the session watches and the session cannot disable |
| 307 | MARSHL-CAP-3 | 151 | Marshal shall let an operator or CI evaluate the gate standalone, with no run in flight, and get a verdict that never false-greens |
| 308 | MARSHL-CAP-4 | 124 | Marshal shall land a wave and keep every merged story's plan through teardown, with no one copying a file |
| 309 | MARSHL-CAP-5 | 115 | Marshal shall show an operator every loop home at once, derived from ledgers, with anything needing a human first |
| 310 | MARSHL-CAP-6 | 362 | Marshal shall let an operator run the method on another agent and hold a dated artifact that proves it |
| 311 | MARSHL-CAP-7 | 132 | Marshal shall turn an operator's memorized operating rules into layered configuration that a machine enforces, with each effective value traceable to its layer |
| 312 | MARSHL-CAP-8 | 241 | Marshal shall ship the way the rest of the Guild ships, with the engine installed alongside it |
| 313 | MARSHL-CAP-9 | 165 | Marshal shall land an operator's finished wave on `main` without a human driving the last mile, by landing rules declared once as policy |
| 314 | MARSHL-CAP-10 | 66 | Marshal shall let a maintainer declare the operating model as data, with every artifact in exactly one class |
| 315 | MARSHL-CAP-11 | 80 | Marshal shall let an operator carry the model's rule text inside files their team writes freely, and upgrade only that text |
| 316 | MARSHL-CAP-12 | 119 | Marshal shall let a team layer the model onto a repository that already ships, reviewing what will change before anything is written |
| 317 | MARSHL-CAP-13 | 136 | Marshal shall let an installed repo prove in CI that it still conforms to the model |
| 318 | MARSHL-CAP-14 | 84 | Marshal shall let a maintainer create a new repository already born Dream-first |
| 319 | MARSHL-CAP-15 | 75 | Marshal shall let an installed repository take a later model version without hand edits and without reaching the team's own work |
| 320 | MARSHL-CAP-16 | 68 | Marshal shall derive every per-tool agent entry point of an installed repo from one contract, so they cannot drift apart |
| 321 | MARSHL-CAP-17 | 74 | Marshal shall give a repo a legible record of what Genesis owns in it and what it has already done |
| 322 | MARSHL-CAP-18 | 63 | Marshal shall let an air-gapped or firewalled team install and operate the model with no egress |
| 323 | MARSHL-CAP-19 | 69 | Marshal shall write the model for a launch from a project's populated `model_tier_map` and a story's declared `difficulty:` value |
| 324 | MARSHL-CAP-20 | 68 | Marshal shall give a struggling story a floor-raised model, without an operator hand-editing `policy.toml` and relaunching |
| 325 | MARSHL-CAP-21 | 40 | Marshal shall let an agent reach any craft through a named, typed tool |
| 326 | MARSHL-CAP-22 | 30 | Marshal shall give a fresh checkout working tools without hand-editing a machine-global file |
| 327 | MARSHL-CAP-23 | 74 | Marshal shall enforce the thin-wrapper property mechanically |
| 328 | MARSHL-CAP-24 | 29 | Marshal shall make the reachability of every capability checkable |
| 329 | MARSHL-CAP-25 | 46 | Marshal shall let an operator start the judgment audit on a mechanically clean fleet, with the full detector sweep as baseline |
| 330 | MARSHL-CAP-26 | 46 | Marshal shall give each of the 68 remaining stories a cited verdict in a traceability-matrix gate report |
| 331 | MARSHL-CAP-27 | 53 | Marshal shall audit all five completed stations at equal rigor, sampling done-claims per epic against code |
| 332 | MARSHL-CAP-28 | 39 | Marshal shall refresh the TEA column by measurement, with a per-epic covering-test map across all 8 stations |
| 333 | MARSHL-CAP-29 | 73 | Marshal shall turn audit verdicts into repairs in both directions, rebuilding a diverged artifact through its owning skills |
| 334 | MARSHL-CAP-30 | 34 | Marshal shall start each queued decomposition chain only after its owning station's audit gate report has landed |
| 335 | MARSHL-CAP-31 | 37 | Marshal shall let an operator make the resume decision on measured artifacts: re-stamp, board regeneration, fleet-picture and a per-station go/no-go summary |
| 336 | MARSHL-CAP-32 | 36 | Marshal shall audit the non-station estate too, giving every Dream in `docs/dreams/` a verdict row |
| 337 | MARSHL-CAP-33 | 56 | A meta-test shall red any reintroduction of a retired skill ID into live docs, seed templates, memory or code |
| 338 | MARSHL-CAP-34 | 23 | `.claude/skills/bmad-loop-{setup,resolve,sweep}` shall match the installed package's canon in `bmad_loop/data/skills/` |
| 339 | MARSHL-CAP-35 | 34 | Every spec folder shall accept a 6.11 `bmad-spec` update |
| 340 | MARSHL-CAP-36 | 48 | Marshal shall make the five bmad-loop 0.10 and 0.11 knobs governable through the AD-16 defaults-to-flags chain |
| 341 | MARSHL-CAP-37 | 44 | Marshal shall show `awaiting-operator`, `confirm`, `preserve_ref` and `sweeps_refused` wherever an operator looks |
| 342 | MARSHL-CAP-38 | 51 | Marshal shall carry a hand-driven build-auto run's spec-frontmatter `deferred:` list to the tracked ledger without a human relay |
| 343 | MARSHL-CAP-39 | 124 | Marshal shall describe the 6.11 infra in `architecture-bmad-infra.md` and refresh the 8 per-station `project-context.md` rulebooks |
| 344 | MARSHL-CAP-40 | 82 | The guard shall follow the installed era's shim list, with `bmad-checkpoint-preview` joining the tuple |

### c02: MARSHL-CAP-41 to MARSHL-CAP-90 (50 lines)

| Line | Id | Words before | After (before: `capabilities-pyforge-marshal.md` § the id, byte for byte) |
| --- | --- | --- | --- |
| 345 | MARSHL-CAP-41 | 66 | Marshal shall ship `persistent_facts` empty and retire the eight station `project-context.md` rulebooks after migrating every consumer |
| 346 | MARSHL-CAP-42 | 57 | Marshal shall re-point CLAUDE.md § BMAD Method Documentation, because `llms.txt` and `llms-full.txt` are discontinued |
| 347 | MARSHL-CAP-43 | 49 | Marshal shall refresh `.claude/skills/bmad-loop-setup` and add a meta-test that diffs the three repo skills against the installed `bmad_loop/data/skills` |
| 348 | MARSHL-CAP-44 | 176 | Every live caller shall lead with the live skill id, `bmad-build-auto`, with history glossed and never rewritten |
| 349 | MARSHL-CAP-45 | 300 | TEA's `bmad-testarch-*` workflows shall produce every station's `test-architecture.md`, with the generator retiring behind an equivalence check |
| 350 | MARSHL-CAP-46 | 72 | Marshal shall settle empirically whether Cursor's interactive IDE chat can invoke a context-free subagent and get a synchronous result in the same turn |
| 351 | MARSHL-CAP-47 | 92 | Marshal shall provide a `.cursor/rules/*.mdc` file per BMAD skill, or one generated router, derived mechanically from each skill's `SKILL.md` |
| 352 | MARSHL-CAP-48 | 62 | `bmad-build-auto`'s workflow shall HALT `blocked` or `no subagents` as designed, never silently skipping the review it depends on |
| 353 | MARSHL-CAP-49 | 58 | Marshal shall make `.claude/memory/` content reachable from Cursor chat through a mechanism that Cursor resolves at load time, verified and not assumed |
| 354 | MARSHL-CAP-50 | 80 | A Marshal-side detector at the adapter seam shall read only the feeds `bmad_loop` itself writes, and never import or edit the package |
| 355 | MARSHL-CAP-51 | 138 | The detector shall exit non-zero on a baseline-drift defer and surface the finding where the operator already looks |
| 356 | MARSHL-CAP-52 | 93 | Marshal shall file the drafted upstream issue from the Dream against `bmad-code-org/bmad-loop` |
| 357 | MARSHL-CAP-53 | 164 | A check shall find every story whose documented dependency lives in a later epic than the story itself |
| 358 | MARSHL-CAP-54 | 63 | Marshal shall make the engine structurally unable to dispatch a story early |
| 359 | MARSHL-CAP-55 | 72 | CI shall catch a later story with an unmarked forward dependency, before a run burns compute on it |
| 360 | MARSHL-CAP-56 | 42 | The detector itself shall obey this repo's fidelity-enforcement doctrine and never claim green it did not measure |
| 361 | MARSHL-CAP-57 | 54 | bmad-loop and `bmad-build-auto` shall drive each story from dev through multi-lens review, verify and merge under `per-story-spec-approval` gates, with escalation pausing the run |
| 362 | MARSHL-CAP-58 | 32 | Marshal shall run loops for different projects simultaneously in per-loop worktrees with single-sourced Tier-3 state |
| 363 | MARSHL-CAP-59 | 40 | `.bmad-loop/policy.toml` shall select the model per role through `[adapter.*]`, with the default sonnet and deliberate flips to opus for HARD stories |
| 364 | MARSHL-CAP-60 | 453 | Run journals, sprint feeds and merge-subject conventions shall feed the fleet view in `scripts/fleet_scan.py` |
| 365 | MARSHL-CAP-61 | 81 | Marshal-side compensation at the adapter seam shall park the attempt as the deferred-story path does, before an intent-gap revert discards tracked changes |
| 366 | MARSHL-CAP-62 | 70 | The escalation text shall name the exact preserve ref or patch path as well as the recommended contract fix |
| 367 | MARSHL-CAP-63 | 64 | A post-hoc detector shall flag an intent-gap halt whose preserve artifact is missing, rather than let it pass silently |
| 368 | MARSHL-CAP-64 | 119 | A Marshal-side primitive shall answer whether run X's engine is alive by consuming `bmad-loop status <run_id> --json`, never parsing `engine.pid` |
| 369 | MARSHL-CAP-65 | 95 | The operating instructions this repo hands out shall prescribe the supported one-command liveness check as the primary answer |
| 370 | MARSHL-CAP-66 | 91 | Marshal shall answer whether the engine is alive for a run it did not spawn, a raw `bmad-loop run` with no supervisor sidecar |
| 371 | MARSHL-CAP-67 | 81 | Marshal shall move `tests/`, `pytest.ini` and `playwright.config.ts` out of the 7 station roots that hold no real tests, into the mirrored archive |
| 372 | MARSHL-CAP-68 | 69 | Marshal shall move the dead `planning-artifacts/sprint-status.yaml` stub out of all 9 `pyforge-*` projects into the mirrored archive path |
| 373 | MARSHL-CAP-69 | 40 | Marshal shall regenerate Genesis's `test-architecture.md` so that it describes Genesis's real, current scope |
| 374 | MARSHL-CAP-70 | 117 | Marshal shall replace the literal `[role]` and `[responsibilities]` placeholders in each station's project-root `README.md` |
| 375 | MARSHL-CAP-71 | 50 | Marshal shall move Atlas's `RESUME-EPIC-10.md` and Herald's `intake-video-scripts-manticore-2026-07-31.md` into the mirrored archive path |
| 376 | MARSHL-CAP-72 | 108 | Marshal shall regenerate Mason's and Herald's `project-context.md` in place, each being the sole copy at its path |
| 377 | MARSHL-CAP-73 | 48 | Marshal shall repoint mason's `Dream:` in the Projects table of `_bmad-output/PROJECTS.md` to its own station Dream |
| 378 | MARSHL-CAP-74 | 49 | Marshal shall move `product-brief-pyforge-marshal.md`, marshal's sole brief, into its sharded `briefs/` folder |
| 379 | MARSHL-CAP-75 | 107 | One shared primitive, `verify_scope(root, expected_slug)`, shall check the `.active-project` marker, both symlink targets and the caller's expected slug in a single pass |
| 380 | MARSHL-CAP-76 | 66 | Both existing guards, `scripts/bmad-switch` and `MRS-INIT-003`, shall consume the primitive instead of keeping parallel copies |
| 381 | MARSHL-CAP-77 | 83 | `bmad-switch --current` shall exit non-zero on drift, and `marshal init` keeps its hard-fail posture against the requested slug |
| 382 | MARSHL-CAP-78 | 38 | All eight stations' `model_tier_map` stages shall name Cursor-catalogued models as inline tables with `harness = "cursor"` |
| 383 | MARSHL-CAP-79 | 95 | Marshal shall never write a Cursor model that names its harness onto a `claude` adapter, whether or not the station declares a `model_cost_catalog` |
| 384 | MARSHL-CAP-80 | 67 | A single function, `resolve_project()` in `scripts/fleet_scan.py`, shall map a dashboard slug to its real project directory and planning-artifact paths |
| 385 | MARSHL-CAP-81 | 86 | Marshal shall discover the project-to-sprint-status mapping from `_bmad-output/projects/*/` through the resolver, so a new station appears without an edit |
| 386 | MARSHL-CAP-82 | 47 | The generated data shall carry the resolved real project slug or the explicit no-project marker, so `index.html` builds links from data |
| 387 | MARSHL-CAP-83 | 70 | `resolve_project()` and `check_project_coverage()` shall catch a slug missing from the table, naming it |
| 388 | MARSHL-CAP-84 | 83 | `scan_timing()` shall derive a wall-clock duration for every `done` story whose tracked spec carries a resolvable `baseline_revision` and `final_revision` |
| 389 | MARSHL-CAP-85 | 71 | A wall-clock-derived mark shall be visually and textually distinguished from journal-derived active agent-compute wherever both render |
| 390 | MARSHL-CAP-86 | 65 | The velocity coverage caption shall state the real classes of unmeasured story, not lump them under 'predates loop instrumentation' |
| 391 | MARSHL-CAP-87 | 161 | The tier-routing resolver shall never write a dev or review stage model override unless that model's harness is dispatchable in the current loop home |
| 392 | MARSHL-CAP-88 | 68 | Fleet-wide, `model_tier_map`'s heavy, medium and easy `dev` and `review` entries shall resolve to the models the plain baseline already uses |
| 393 | MARSHL-CAP-89 | 54 | A runtime-scope detector shall find local branches with unique content on no remote and dangling commits holding real work |
| 394 | MARSHL-CAP-90 | 68 | bmad-loop's supervisor, owned by Marshal, shall push after each stage boundary of a run: the dev commit, the review verdict and the merge |

### c03: MARSHL-CAP-91 to MARSHL-CAP-140 (50 lines)

| Line | Id | Words before | After (before: `capabilities-pyforge-marshal.md` § the id, byte for byte) |
| --- | --- | --- | --- |
| 395 | MARSHL-CAP-91 | 80 | `marshal status` shall refuse to report a row clean when the run's work is not on a remote |
| 396 | MARSHL-CAP-92 | 104 | Marshal shall derive which station and story branches may be released, judging content in `main` by patch-id |
| 397 | MARSHL-CAP-93 | 31 | The generator shall refresh each project's per-story status in `data.js` from its Tier-3 `sprint-status.yaml` |
| 398 | MARSHL-CAP-94 | 38 | The Pages deploy shall derive DONE-only story upgrades from `main`'s commit subjects, with the committed `data.js` as a floor that is never downgraded |
| 399 | MARSHL-CAP-95 | 81 | The generator shall rescan `docs/dreams/*.md` frontmatter into the data on every run and warn on an unknown status or a missing owner |
| 400 | MARSHL-CAP-96 | 28 | The generator shall mutate only story statuses, the dreams list and the snapshot timestamp of `data.js` |
| 401 | MARSHL-CAP-97 | 101 | Marshal shall run every repo-scope detector on every PR and push to main through a derived registry that fails on its own gaps |
| 402 | MARSHL-CAP-98 | 70 | bmad-loop's completion path shall write a finished story's spec directly to the tracked `planning-artifacts/specs/` location |
| 403 | MARSHL-CAP-99 | 57 | Marshal shall bind a promoted story spec's stated Success criterion to the verify command that gated its story |
| 404 | MARSHL-CAP-100 | 125 | Marshal shall record every act of an agent or a human with five fields: who, what, when, how and why |
| 405 | MARSHL-CAP-101 | 109 | A check shall fire when a threshold, skip-list or disable flag in a Marshal-owned detector moves without a Doctor-side approval marker |
| 406 | MARSHL-CAP-102 | 164 | `marshal planning chain-regenerate` shall run the full planning chain in sequence from a consolidated Dream, each phase feeding the next |
| 407 | MARSHL-CAP-103 | 80 | Regenerating the planning chain shall preserve the Code implementation status recorded in `epics.md` |
| 408 | MARSHL-CAP-104 | 176 | A verify-only pass shall answer whether a project's 8-layer chain is complete, coherent and free of orphaned or stale artifacts |
| 409 | MARSHL-CAP-105 | 135 | Marshal shall identify artifacts that the regenerated chain no longer references and surface them for human review |
| 410 | MARSHL-CAP-106 | 89 | `marshal planning chain-regenerate` shall accept `project_slug`, `dream_path`, `chain_mode`, `preserve_code_status`, `stage`, `apply_orphans` and `resume` |
| 411 | MARSHL-CAP-107 | 100 | The standard shall let a reader trust every skill name, script path and file reference in it |
| 412 | MARSHL-CAP-108 | 81 | A test file's directory shall tell any reader and any tool which suite it belongs to, using the same three names at every station |
| 413 | MARSHL-CAP-109 | 74 | The planning tree shall contain only artifacts that something still generates or a human still maintains |
| 414 | MARSHL-CAP-110 | 48 | Every planning artifact shall match the classifier that governs it, so a detector at a new station reports real findings |
| 415 | MARSHL-CAP-111 | 40 | A package's `requires-python` shall state what is actually exercised, not an aspiration nothing runs |
| 416 | MARSHL-CAP-112 | 82 | A check shall fail the governance documents that reference a renamed skill, a retired script or a moved path |
| 417 | MARSHL-CAP-113 | 69 | WHEN `supervisor_alive is False`, `derive_home_state`'s caller shall consult a second, independent liveness signal for the run's engine before settling on `"unsupervised"` |
| 418 | MARSHL-CAP-114 | 40 | The fleet report shall distinguish the two failure shapes, sidecar-dead-engine-alive and sidecar-dead-engine-dead |
| 419 | MARSHL-CAP-115 | 35 | Marshal shall merge `epics-genesis-installer.md`'s content into one combined `epics.md`, Epic 1 through Epic 12 |
| 420 | MARSHL-CAP-116 | 63 | Marshal shall produce one contiguous functional-requirement numbering space through the chain rewrite, not a hand-renumber |
| 421 | MARSHL-CAP-117 | 110 | Marshal shall decide what happens to each installer-only namespace: `NFR-O1`, `SC-01..SC-10` and `K-01..K-03` |
| 422 | MARSHL-CAP-118 | 49 | Marshal shall decide the CLI-framework contradiction, with one framework for the one binary that holds the shipped CLI and the installer verbs |
| 423 | MARSHL-CAP-119 | 59 | Marshal shall resolve the `init` and `check` verb collisions between Marshal's shipped verbs and the installer's verbs |
| 424 | MARSHL-CAP-120 | 55 | Marshal shall remove every 'Satellite: Genesis Installer' section header and every prose mention of `genesis-installer` as a separate thing |
| 425 | MARSHL-CAP-121 | 59 | The dashboard shall show exactly one `pyforge-marshal` row for the build campaign, with no second `genesis-installer` row |
| 426 | MARSHL-CAP-122 | 54 | Marshal shall preserve already-landed story identity through the rewrite, keeping the exact `sprint-status-ledger.yaml` keys of Epic 1's 10 done stories |
| 427 | MARSHL-CAP-123 | 51 | Marshal shall tell an operator who requests `scm.max_parallel > 1` that the request is inert, instead of flooring it to 1 silently |
| 428 | MARSHL-CAP-124 | 40 | Marshal shall track the `bmad_loop` parallel-fan-out gap in the upstream-contribution register that Story 6.8 maintains |
| 429 | MARSHL-CAP-125 | 74 | Marshal shall assess its own readiness for N stories in flight against what true concurrent dispatch needs |
| 430 | MARSHL-CAP-126 | 121 | Marshal shall define one shared grammar of landing-evidence shapes: merge-subject templates, branch-name grammars and a recovery-commit convention |
| 431 | MARSHL-CAP-127 | 60 | Doctor's `story-status` evidence routes shall consume the shared grammar instead of route 2 and route 3's private dialects |
| 432 | MARSHL-CAP-128 | 69 | Marshal's promotion classifiers, the MRS-STATUS-010 failed-patch classifier and `marshal retire`'s patch-id matching shall consume the shared grammar |
| 433 | MARSHL-CAP-129 | 182 | Marshal shall close the two gaps in Story 20.9's doctor-side adoption of the grammar, without touching the grammar itself |
| 434 | MARSHL-CAP-130 | 122 | Root `pixi.toml` and `docs/reference/library-llms-full.md` shall document the seven libraries that every affected station's nested manifest already declares |
| 435 | MARSHL-CAP-131 | 114 | `scripts/llms_full_check.py`'s dependency walk shall also cover every station's `[package.run-dependencies]` table |
| 436 | MARSHL-CAP-132 | 83 | Marshal shall report, for every discovered loop home, the commits it is behind `origin/main` on its `loop/pyforge-<slug>` root checkout |
| 437 | MARSHL-CAP-133 | 211 | Marshal shall perform the manual refresh sequence on each stale home whose root checkout is clean and has no live run |
| 438 | MARSHL-CAP-134 | 82 | Marshal shall re-render `.bmad-loop/policy.toml` through the existing composition path after a home's fast-forward, or when its policy file is missing or stale |
| 439 | MARSHL-CAP-135 | 39 | The live fleet supervisor shall re-evaluate a refused backlog head when the refusal depends on disk or API state |
| 440 | MARSHL-CAP-136 | 36 | `MRS-DISP-005` shall set the station `awaiting-operator` with a one-line remedy naming the expected `spec-<e>-<n>-*.md` path |
| 441 | MARSHL-CAP-137 | 50 | WHEN only `sprint-status-ledger.yaml` conflicts, the landing shall union its keys, with `done` beating `backlog`, then commit, push and retry |
| 442 | MARSHL-CAP-138 | 37 | `origin/dispatch/<slug>/<story>` shall exist once the session has a commitable result, so verify refuse is not the only thing between work and a reachable ref |
| 443 | MARSHL-CAP-139 | 43 | A `verify_commands` failure outside the story diff and effective surface shall be a WARN, not an `MRS-GATE-001` story refuse |
| 444 | MARSHL-CAP-140 | 40 | `derive_dispatch_phase` shall be `None` when completion is `failed` or `stopped_externally` and the tail is dead |

### c04: MARSHL-CAP-141 to MARSHL-CAP-190 (50 lines)

| Line | Id | Words before | After (before: `capabilities-pyforge-marshal.md` § the id, byte for byte) |
| --- | --- | --- | --- |
| 445 | MARSHL-CAP-141 | 70 | The dispatch supervisor shall commit and push the leftover of a session that claims done but cannot invoke `git` or `pixi` |
| 446 | MARSHL-CAP-142 | 80 | `extract_story_key_from_github_merge_subject` shall return a `StoryKey` for a branch segment only when the branch belongs to the queried project |
| 447 | MARSHL-CAP-143 | 51 | `marshal land` shall render the same templated merge subject as `deploy land-story` and apply it to the GitHub merge |
| 448 | MARSHL-CAP-144 | 56 | A second `factory spin <slug>` shall refuse before launching anything while a prior spin run for the station is in flight, by reusing `station_in_flight_conflict` |
| 449 | MARSHL-CAP-145 | 59 | The supervisor's poll loop shall commit a local-only `wip: <story> (auto-checkpoint)` commit when uncommitted changes sit past an idle threshold |
| 450 | MARSHL-CAP-146 | 68 | Marshal shall classify a blocked story whose last verdict shows zero git progress and zero review or verify-cycle evidence as environment, not story |
| 451 | MARSHL-CAP-147 | 65 | A dedicated fixture shall pin the ATTENTION-block branch of `fleet_picture.py`'s `main()`, mocking `subprocess.run` for the `marshal status --format json` call |
| 452 | MARSHL-CAP-148 | 125 | A wave scheduler on `factory drain` and fleet-supervisor ticks shall launch up to `dispatch.max_parallel` backlog stories whose dependencies are satisfied |
| 453 | MARSHL-CAP-149 | 109 | `station_in_flight_conflict()` shall refuse story Y on station S only when an in-flight story X satisfies one of the narrowed conflict conditions |
| 454 | MARSHL-CAP-150 | 82 | The `dispatch-wave` journal entry shall record each wave's id, member story keys, applied cap, pairwise disjointness evidence and refused candidates |
| 455 | MARSHL-CAP-151 | 92 | Marshal shall cap fan-out by an explicit `dispatch.max_parallel` in `marshal-policy.toml`, default serial, with an optional CLI override |
| 456 | MARSHL-CAP-152 | 73 | Wave selection shall take its ready-set and ledger-order tie-break from the shared dependency-graph helper of Story 28.12, not duplicate them |
| 457 | MARSHL-CAP-153 | 85 | Factory fan-out shall have its own `dispatch.max_parallel` policy key, resolved independently of bmad-loop's `scm.max_parallel` |
| 458 | MARSHL-CAP-154 | 158 | `marshal watch` shall report on one pinned run, one station's current run or the whole fleet, from gathered ground truth |
| 459 | MARSHL-CAP-155 | 77 | `marshal watch` shall never conflate a live `bmad-loop` run's per-story ground truth with a stale `bmad-build-auto` dispatch record |
| 460 | MARSHL-CAP-156 | 45 | `marshal watch`'s report shall be reachable over `POST /stations/marshal/mcp` as a named tool |
| 461 | MARSHL-CAP-157 | 49 | The `bmad-agent-marshal` persona shall offer 'watch a run' as a named menu action that dispatches `pyforge marshal watch` grammar |
| 462 | MARSHL-CAP-158 | 38 | The report of MARSHL-CAP-1 shall be viewable in the `django-marshal` browser portal, alongside its existing `chrome_home` view |
| 463 | MARSHL-CAP-159 | 342 | Marshal shall let an operator launch exactly one story on a station as a fresh, worktree-isolated `bmad-build-auto` session under marshal governance |
| 464 | MARSHL-CAP-160 | 107 | The driver shall judge a dispatched session's completion or failure from git facts plus running-process facts, never from harness notifications |
| 465 | MARSHL-CAP-161 | 95 | The driver shall run the story's real verify commands via Epic 2's standalone gate objects and read the diff surface before any landing |
| 466 | MARSHL-CAP-162 | 85 | A verified story shall land through the shipped Epic 4 machinery: `marshal land` semantics, the FR-187 merge subject and Epic 15's ledger promotion |
| 467 | MARSHL-CAP-163 | 109 | The driver shall refuse a second dispatch onto a station whose in-flight story has not completed, enforcing one story in flight per station |
| 468 | MARSHL-CAP-164 | 125 | The dispatched run shall survive its operator, detached by default, with its own journal and an attach and resume path |
| 469 | MARSHL-CAP-165 | 215 | The session-harness layer shall be adapter-plural and profile-driven, with an ordered `harness_preference` policy key |
| 470 | MARSHL-CAP-166 | 95 | Marshal shall orchestrate a fleet-wide drain across all eight pyforge stations, reading per-station ordered backlogs and applying a campaign mode |
| 471 | MARSHL-CAP-167 | 157 | The `branch_merged` git fact of MARSHL-CAP-2 shall never be true on ancestry alone |
| 472 | MARSHL-CAP-168 | 147 | Marshal shall provide station-scoped and sequence-scoped dispatch, handed as an override to the per-station ordered-backlog reader, not a second campaign implementation |
| 473 | MARSHL-CAP-169 | 192 | A story whose spec is `status: done` shall not enter another review pass unless `followup_review_recommended` is literally `true`, and then only once |
| 474 | MARSHL-CAP-170 | 166 | The bound verify command of MARSHL-CAP-3 shall stay the fixed per-station floor, not a ceiling |
| 475 | MARSHL-CAP-171 | 67 | A status read for a run whose journal-poll timed out shall recover the real bmad-loop run id by `.bmad-loop/runs/` filesystem discovery |
| 476 | MARSHL-CAP-172 | 54 | A run whose directory cannot be found or read shall still report `unknown` with the `MRS-STATUS-002` finding |
| 477 | MARSHL-CAP-173 | 67 | Marshal shall trust a templated-form merge subject as the project's own merged key only when a project-scoped signal corroborates it |
| 478 | MARSHL-CAP-174 | 60 | `EffectivePolicy` shall carry a declared `[context]` block, rendered identically into every launch surface for both engines |
| 479 | MARSHL-CAP-175 | 71 | Marshal shall launch sessions through the compression layer when policy enables it, compressing tool outputs, logs and file reads before the provider sees them |
| 480 | MARSHL-CAP-176 | 39 | Genesis shall deploy the caveman skill per loop home, so dev-session speech compresses while review verdicts, journals and escalation context stay fully articulated |
| 481 | MARSHL-CAP-177 | 49 | Loop-home provisioning shall build and sync the codegraph index and wire the agent integration, so structure questions resolve from the graph |
| 482 | MARSHL-CAP-178 | 106 | Epic-context and continuity distills shall become incrementally maintained derived artifacts, recomputed only when their planning sources change |
| 483 | MARSHL-CAP-179 | 119 | Story routing shall retrieve the scoped planning context a story binds to, by graph query, instead of loading `epics.md` and `prd.md` |
| 484 | MARSHL-CAP-180 | 41 | The supervisor shall journal per-story spend and per-layer savings, which `marshal status` renders mid-run |
| 485 | MARSHL-CAP-181 | 72 | The supervisor shall raise compression aggressiveness as a story approaches its token ceiling, before the stop-retry-defer ladder fires |
| 486 | MARSHL-CAP-182 | 31 | A pinned, re-runnable benchmark shall report before and after weighted tokens per layer, for the same story with layers on and off |
| 487 | MARSHL-CAP-183 | 34 | `marshal check` shall gain advisory codegraph and cocoindex staleness findings, making index freshness an admission signal |
| 488 | MARSHL-CAP-184 | 104 | Policy shall carry a declared model-cost catalog, a price table per provider and model, with subscription-pool membership |
| 489 | MARSHL-CAP-185 | 97 | The `model_tier_map` vocabulary shall extend so a tier's stage entry can name a harness-profile and model pair, routing difficulty tiers across providers and pools |
| 490 | MARSHL-CAP-186 | 107 | `compile_graph` shall flag a node `stale: true` when its source file's latest git commit postdates the node's own `valid_from` |
| 491 | MARSHL-CAP-187 | 102 | `factory drain` shall derive dispatch order from each backlog story's `Deps:` line, as a topological sort, when no `--stories` is supplied |
| 492 | MARSHL-CAP-188 | 141 | Marshal shall distinguish, in the journal, a dispatch ended by an external stop from a genuine failure |
| 493 | MARSHL-CAP-189 | 140 | `policy_surface` resolution shall auto-derive a safe per-station default at `spin` and `dispatch` policy composition |
| 494 | MARSHL-CAP-190 | 224 | Marshal shall enforce scope violations per station by a policy-declared mode of three values, `hard` among them |

### c05: MARSHL-CAP-191 to MARSHL-CAP-240 (50 lines)

| Line | Id | Words before | After (before: `capabilities-pyforge-marshal.md` § the id, byte for byte) |
| --- | --- | --- | --- |
| 495 | MARSHL-CAP-191 | 115 | Marshal shall publish bmad-loop and dispatch run state and per-layer savings telemetry to `django_pyforge.supervisor` over one supervisor-side hop |
| 496 | MARSHL-CAP-192 | 179 | Marshal shall serve every harness from one shared substrate that amortizes understanding once |
| 497 | MARSHL-CAP-193 | 166 | `_bmad-output/policy-defaults.toml` shall carry the repo-default `[context]` block, so both engines, spin and dispatch, gain the harness-agnostic savings |
| 498 | MARSHL-CAP-194 | 83 | The docs rule shall name `marshal factory dispatch` and `spin` as the default way stories execute |
| 499 | MARSHL-CAP-195 | 88 | The docs shall document dispatch as the measured path and interactive Claude on the shared checkout as a sanctioned convenience path |
| 500 | MARSHL-CAP-196 | 120 | `marshal benchmark compare` shall gain per-layer legs, one layer at a time, each reporting the prompt-cache hit rate |
| 501 | MARSHL-CAP-197 | 121 | The recorded multi-harness matrix shall tell the truth per currency, with the output layer multi-harness and caveman shipping 21 targets |
| 502 | MARSHL-CAP-198 | 56 | WHEN `session_alive == false`, the independent verify outcome is `refused` and git shows progress beyond baseline, the dispatch supervisor shall stop heartbeating as LIVE |
| 503 | MARSHL-CAP-199 | 64 | `classify_dispatch_block` shall treat retriable gates, `MRS-GATE-001` to `006`, as TRANSIENT |
| 504 | MARSHL-CAP-200 | 36 | `marshal status` and the completion payload shall name `verify_refusal_terminalized: true` when a verify refusal is terminalized |
| 505 | MARSHL-CAP-201 | 244 | Marshal shall auto-provision, as an absolute symlink back to the main checkout, the gitignored Tier-3 target that a linked worktree lacks |
| 506 | MARSHL-CAP-202 | 40 | `bmad-loop-worktree <slug>` shall create or reuse a worktree on branch `loop/<slug>`, run `bmad-switch <slug>` inside it, verify, and print the launch line |
| 507 | MARSHL-CAP-203 | 39 | `bmad-loop-worktree --verify <slug-a> <slug-b>` shall assert that the two provisioned worktrees hold independent markers and symlinks and share canonical Tier-3 with the main checkout |
| 508 | MARSHL-CAP-204 | 65 | A single verb shall drive a story or epic through bmad-loop, supplying the active project, loop home and policy layers |
| 509 | MARSHL-CAP-205 | 41 | The derived registry of `scripts/detectors.py` shall be reachable as `marshal check`, not as a separate pixi task |
| 510 | MARSHL-CAP-206 | 65 | `marshal land` shall be the one verb behind the landing door once the PR-lifecycle Spec specifies what landing requires |
| 511 | MARSHL-CAP-207 | 83 | The front door shall resolve the active project, loop home, policy layer and story key once, and thread them through every routed call |
| 512 | MARSHL-CAP-208 | 119 | Marshal shall declare the required checks, merge strategy and label rules, including repo-specific ones, as landing policy |
| 513 | MARSHL-CAP-209 | 73 | One verb shall open or update the PR, apply labels, wait on required checks, merge, retire the branch and resync, idempotently and re-entrantly |
| 514 | MARSHL-CAP-210 | 79 | Landing shall refuse as story 1.8's teardown does: no merge on a red required check, past an unacknowledged advisory finding or by silent force |
| 515 | MARSHL-CAP-211 | 67 | Every landing shall leave a journal verdict that records which checks were required, which passed, what merged and under whose authority |
| 516 | MARSHL-CAP-212 | 63 | Marshal shall observe git and the existing spec and story-identity artifacts to recognize a backlog story landed by a path other than bmad-loop |
| 517 | MARSHL-CAP-213 | 64 | Marshal shall fold a detected non-loop completion into the tracked ledger, advancing the story's key out of `backlog` in `sprint-status-ledger.yaml` |
| 518 | MARSHL-CAP-214 | 52 | A quick-dev'd story's spec shall receive the same durability guarantee that Story 4.1 gives a loop-landed story's spec |
| 519 | MARSHL-CAP-215 | 64 | Marshal shall let an operator hand-pick a backlog story for `bmad-quick-dev` while that station's `bmad-loop` run is between stories or on a different story |
| 520 | MARSHL-CAP-216 | 28 | Every SPEC.md shall declare `surface:`, the repo paths and globs it governs, with existing kernels retrofitted |
| 521 | MARSHL-CAP-217 | 45 | Marshal shall write a `bmad-spec` for each realized Dream in the wave order of `waves.md`, pilot first |
| 522 | MARSHL-CAP-218 | 59 | A deterministic script shall report coverage, every tracked source file mapped to a spec surface or allowlist entry, and drift of governed files |
| 523 | MARSHL-CAP-219 | 42 | Marshal shall prove regenerability by rebuilding a deleted governed module from its spec alone and passing the same verification the original passed |
| 524 | MARSHL-CAP-220 | 59 | Marshal shall classify a story into a review weight mechanically before review runs, from something already true about it |
| 525 | MARSHL-CAP-221 | 53 | Review depth and cost shall vary by weight without ever skipping the independent reviewer |
| 526 | MARSHL-CAP-222 | 53 | The full-capture guarantee of `deferred-work-check` shall hold at every tier, so a tightened cap never leaves a reviewer-recommended follow-up uncaptured |
| 527 | MARSHL-CAP-223 | 39 | The machine-readable gate envelope shall show the tier that a story's review ran at, and why |
| 528 | MARSHL-CAP-224 | 119 | The supervisor store shall accept, keep alive and finish a run whose process is external to the platform |
| 529 | MARSHL-CAP-225 | 114 | A published external run shall be attributable to a verified subject, by an assertion the host minted from the operator's IdP bearer |
| 530 | MARSHL-CAP-226 | 129 | Marshal shall exercise and record the deployed proof, running MARSHL-CAP-17's success criterion in a deployed, egress-blocked namespace |
| 531 | MARSHL-CAP-227 | 194 | No read of run state from a home directory shall remain in the fleet outside the publisher |
| 532 | MARSHL-CAP-228 | 103 | The operator's bearer shall reach the publisher by reference, so an operator obtains an IdP bearer for the CLI without pasting a secret |
| 533 | MARSHL-CAP-229 | 230 | A story landing shall mechanically trigger `scripts/promote_sprint_status.py`, the `sprint-ledger-sync` task |
| 534 | MARSHL-CAP-230 | 124 | A detector shall compare each project's landed reality against its tracked ledger and fail loudly on a landed-but-unpromoted story |
| 535 | MARSHL-CAP-231 | 51 | No freshness heuristic shall substitute for actually running the promotion or comparison |
| 536 | MARSHL-CAP-232 | 58 | Promotion for a story shall never run during an active bmad-loop session for that story |
| 537 | MARSHL-CAP-233 | 84 | Promotion shall publish the tracked-twin commit onto `origin/<base>` from a throwaway detached worktree pinned to that remote tip after `fetch` |
| 538 | MARSHL-CAP-234 | 80 | Marshal shall catch any drift away from a tracked `done`, not only `done -> backlog`, before it silently overwrites the ledger |
| 539 | MARSHL-CAP-235 | 60 | Marshal shall let an operator settle one spec's baseline without accepting any other spec's pending drift |
| 540 | MARSHL-CAP-236 | 61 | A memlog entry shall speak only for the governed files it mentions, so unrelated activity cannot launder pending drift |
| 541 | MARSHL-CAP-237 | 73 | Marshal shall resolve every finding rather than carry it, so an operator can act on the verdict |
| 542 | MARSHL-CAP-238 | 39 | Neither fix shall silently regress into the blanket behavior it replaces |
| 543 | MARSHL-CAP-239 | 102 | bmad-loop shall name the governed paths it changed in the owning Spec's memlog as part of the story |
| 544 | MARSHL-CAP-240 | 112 | Marshal shall work down the 994 `[drift-presumed]` entries that MARSHL-CAP-2 made visible, keeping the informational channel small enough to read |

### c06: MARSHL-CAP-241 to MARSHL-CAP-290 (50 lines)

| Line | Id | Words before | After (before: `capabilities-pyforge-marshal.md` § the id, byte for byte) |
| --- | --- | --- | --- |
| 545 | MARSHL-CAP-241 | 138 | A Spec that declares a `surface:` but has no `.memlog.md` shall stop being silently drift-blind |
| 546 | MARSHL-CAP-242 | 61 | A file governed by several specs shall be `drift-presumed` or `drift` only when none of its co-governing specs' memlogs account for the change |
| 547 | MARSHL-CAP-243 | 64 | A genuinely unreconciled change shall still be caught exactly as today |
| 548 | MARSHL-CAP-244 | 122 | The fleet campaign supervisor shall treat the window between a dispatch session exiting and `dispatch_land_finalize` promoting the ledger as still in flight |
| 549 | MARSHL-CAP-245 | 82 | Marshal shall classify a session that dies on a harness quota or usage wall as `quota_exceeded`, from the harness's current wording |
| 550 | MARSHL-CAP-246 | 105 | An explicit `--harness` flag shall beat the tier map's inline-table harness for that dispatch, without editing policy |
| 551 | MARSHL-CAP-247 | 118 | No commit subject shape shall mark a story merged for a station it does not name |
| 552 | MARSHL-CAP-248 | 87 | A tracked story spec whose frontmatter follows an HTML comment banner shall remain a valid, already-promoted spec |
| 553 | MARSHL-CAP-249 | 135 | A story shall land only after its verification ran against the tree that `main` will contain |
| 554 | MARSHL-CAP-250 | 126 | Finalize shall promote whatever the dispatched session wrote into its worktree's Tier-3 twin into the tracked spec |
| 555 | MARSHL-CAP-251 | 102 | The next campaign cycle shall read the promoted ledger state without an operator `git pull` |
| 556 | MARSHL-CAP-252 | 189 | A session that ends `blocked` or hollow shall produce no PR and no `done` promotion |
| 557 | MARSHL-CAP-253 | 99 | The fails-safe guard shall fire when a tier-mapped model is catalogued under no provider at all |
| 558 | MARSHL-CAP-254 | 90 | The watch shall resolve a station's current run from the engine whose journal moved last |
| 559 | MARSHL-CAP-255 | 218 | A branch that merely mentions a story key in a station-prefixed name shall not count as that story's landing branch |
| 560 | MARSHL-CAP-256 | 104 | Every marshal reader that skips a provenance banner shall tolerate leading whitespace or a BOM before the banner comment |
| 561 | MARSHL-CAP-257 | 146 | `cli/watch.py`'s `marshal_home` probe shall invoke the marshal CLI by a module name this interpreter can execute |
| 562 | MARSHL-CAP-258 | 183 | The supervisor shall read a blocked outcome from the working tree's tracked story spec, not only `HEAD`, when a session exits |
| 563 | MARSHL-CAP-259 | 157 | `marshal status` shall report a station whose Tier-3 under this checkout carries a dispatch run, even when no `loop/<slug>` worktree exists |
| 564 | MARSHL-CAP-260 | 141 | `cli/watch.py`'s dispatch snapshot shall decide finished from the `DispatchSessionVerdict` of `core/dispatch_completion.py` |
| 565 | MARSHL-CAP-261 | 390 | Marshal shall extend MARSHL-CAP-239 from bmad-loop to `marshal factory dispatch`, both ends |
| 566 | MARSHL-CAP-262 | 92 | The claude harness profile's launch argv shall pass `--settings` with the `agents-md` mod's option inline |
| 567 | MARSHL-CAP-263 | 68 | `cli/watch.py`'s bmad-loop probes, `core/gate.py`'s `platform-ci-local` verify line and `adapters/scribe_cli.py`'s fallback bin dirs shall reach their commands through `-e pyforge-guild` |
| 568 | MARSHL-CAP-264 | 66 | Ports-driven tests shall cover `dispatch_supervisor/__main__.py` to the station floor of 80% |
| 569 | MARSHL-CAP-265 | 331 | `sprint-ledger-sync -- --project <station>` shall no longer refuse a project because its Tier-3 feed is behind the tracked twin |
| 570 | MARSHL-CAP-266 | 270 | `marshal status`'s dispatch overlay shall keep the newest run's `dispatch_landing_findings` verbatim |
| 571 | MARSHL-CAP-267 | 250 | WHEN `marshal refresh` has itself fast-forwarded `loop/<slug>` to `origin/main`, it shall send that proven fast-forward past the pre-push preflight |
| 572 | MARSHL-CAP-268 | 204 | `GitVcs.merge_tree_conflict_paths` shall read git's own conflicted-file list from `git merge-tree --write-tree --name-only -z --no-messages <base> <branch>` |
| 573 | MARSHL-CAP-269 | 374 | WHEN a landing's forge merge fails, `dispatch land` shall fetch `origin/main` and probe `refs/remotes/origin/main`, never the local `main`, for conflicts and ledger texts |
| 574 | MARSHL-CAP-270 | 257 | Marshal shall name every remote-tracking ref it hands to git as `refs/remotes/<remote>/<branch>`, through one pure helper |
| 575 | MARSHL-CAP-271 | 492 | Marshal shall name every local branch it hands to git to read as `refs/heads/<branch>`, through `core/refs.local_branch_ref` |
| 576 | MARSHL-CAP-272 | 143 | `pyforge-testing-kit`'s `branch_diff_guard` shall default its base to `refs/remotes/origin/main` |
| 577 | MARSHL-CAP-273 | 328 | `marshal factory dispatch` and every `factory drain` cycle shall stop reading the primary checkout's shared active-project marker |
| 578 | MARSHL-CAP-274 | 528 | `marshal factory drain --plan` shall compute each station's queue through the same read-only functions that a drain cycle uses |
| 579 | MARSHL-CAP-275 | 408 | `dispatch_land_finalize` shall carry the follow-up review that a landed `done` spec recommends into the deferred-work ledger |
| 580 | MARSHL-CAP-276 | 254 | After landing a story from its terminal branch, the dispatch supervisor shall resolve the session verdict from its own journal first |
| 581 | MARSHL-CAP-277 | 439 | `VcsPort.commit_paths_onto_remote_tip` shall publish a landing's bookkeeping onto `origin/main`, including the sprint-ledger promotion |
| 582 | MARSHL-CAP-278 | 318 | `scripts/bmad-switch` shall re-execute itself once under the Guild interpreter when the Story 20.6 primitive will not load |
| 583 | MARSHL-CAP-279 | 573 | `run_check` shall take the project slug and render every manifest entry's `{{ slug }}` path placeholder through the one renderer that `seed init` uses |
| 584 | MARSHL-CAP-280 | 421 | `gather_dispatch_git_facts` shall read both merge facts from `refs/remotes/origin/main`, the ref that a landing writes |
| 585 | MARSHL-CAP-281 | 732 | A dispatch whose story's tracked spec reads `done` with `followup_review_recommended` explicitly true at launch shall run as a follow-up review run |
| 586 | MARSHL-CAP-282 | 211 | The dispatch path shall realize the `structure-graph` context layer that policy enables for every station |
| 587 | MARSHL-CAP-283 | 274 | The landing heal shall union a conflicted `.memlog.md`, anywhere in the tree, whose body each side only appended to |
| 588 | MARSHL-CAP-284 | 200 | Before `forge.merge_pr`, the dispatch landing shall poll the PR head's check runs at a policy interval, merging only when they pass |
| 589 | MARSHL-CAP-285 | 339 | Each harness profile shall declare the source of its live model list: a command whose output lists ids, or a paged HTTP JSON listing |
| 590 | MARSHL-CAP-286 | 255 | WHEN verification refuses a finished session and `pyforge.marshal.verify_fix_loop` is on, dispatch shall run exactly one bounded fix turn in the story worktree |
| 591 | MARSHL-CAP-287 | 820 | Every mode that can lose work shall preserve it as a commit reachable from an annotated tag under `refs/tags/preserve/` |
| 592 | MARSHL-CAP-288 | 160 | WHEN `[context.recall]` is enabled, marshal shall inject relevant team-memory feedback before a dev pass starts a story |
| 593 | MARSHL-CAP-289 | 115 | The review pass of the same story shall receive the block that its dev pass received, from that dispatch's one query |
| 594 | MARSHL-CAP-290 | 85 | The `[context.recall]` layer shall gate the injection through `enabled` and `aggressiveness`, beside the other context layers |

### c07: MARSHL-CAP-291 to MARSHL-CAP-312, CORE-CAP-1 to CORE-CAP-17 and TEST-CAP-1 to TEST-CAP-8 (47 lines)

| Line | Id | Words before | After (before: `capabilities-pyforge-marshal.md` § the id, byte for byte) |
| --- | --- | --- | --- |
| 595 | MARSHL-CAP-291 | 86 | Scribe recall shall add nothing to a session's prompt for a query with no grounded hit or one that fails |
| 596 | MARSHL-CAP-292 | 334 | Once per landing, after the MARSHL-CAP-284 check wait and before the first `forge.merge_pr`, the dispatch landing shall read `pyforge steward ci status --json` |
| 597 | MARSHL-CAP-293 | 103 | Tests that build known-good and known-bad Dream and Spec trees shall verify the detector that enforces INV-0 to INV-3 |
| 598 | MARSHL-CAP-294 | 52 | Fixtures, not only the live-repo integrity test, shall verify `bmad-drift`'s deterministic checks |
| 599 | MARSHL-CAP-295 | 83 | Marshal shall record each incident in which a detector's output was found wrong, durably, beside the detectors |
| 600 | MARSHL-CAP-296 | 65 | The `--dreams` hygiene mode shall check each Dream file's own frontmatter, separately from the chain invariants |
| 601 | MARSHL-CAP-297 | 93 | One verb shall tell an operator which two versions a repo is on: the CLI release and the operating model |
| 602 | MARSHL-CAP-298 | 894 | Marshal shall let an operator or harness point one verb at one artifact and get a fresh-context, read-only review of it |
| 603 | MARSHL-CAP-299 | 991 | A station shall turn the challenger on, and choose its stages, reviewers, model, standards and artifact folder, in its own policy file |
| 604 | MARSHL-CAP-300 | 298 | One reviewer reading the story spec cold shall find the gap or contradiction that a dev session would escalate on, before the session exists |
| 605 | MARSHL-CAP-301 | 260 | At epic close, a cold reader shall read the code against the story specs and the Spec's success lines and report where meaning drifted |
| 606 | MARSHL-CAP-302 | 762 | A cold read shall tell the operator, before a chain is minted, which Specs miss their Dream entries and which stories miss their CAPs |
| 607 | MARSHL-CAP-303 | 283 | An accepted finding shall become a memlog line on its owning Spec and a re-derive of that Spec |
| 608 | MARSHL-CAP-304 | 105 | A reader holding only the Spec folder shall be able to name every way marshal is addressed and every signal it emits |
| 609 | MARSHL-CAP-305 | 153 | Marshal's tests shall judge a rebuild that does not sit in this repository, through a package-local half that reads nothing outside the package |
| 610 | MARSHL-CAP-306 | 1022 | Marshal shall let each packaged dispatch profile carry `hook_live_verified`, the date a live session of that harness was denied by the session hook |
| 611 | MARSHL-CAP-307 | 381 | From the cutover to BMAD v7, marshal shall read the stories, their order and their status from a station's initiative in the ticket tree |
| 612 | MARSHL-CAP-308 | 217 | Marshal shall hold back a ticket that depends on a ticket of another initiative, which v7's `after` cannot name |
| 613 | MARSHL-CAP-309 | 306 | From the cutover to BMAD v7, marshal shall launch no bmad-loop run |
| 614 | MARSHL-CAP-310 | 365 | Marshal shall give each behaviour it added to `bmad-build-auto` by editing its files one named home, because no local edit survives a v7 install |
| 615 | MARSHL-CAP-311 | 217 | Marshal shall make a session in a linked dispatch worktree resolve that worktree as its project root, never the main checkout |
| 616 | MARSHL-CAP-312 | 348 | Marshal shall map every v7 plan status and board state to one action in one table |
| 617 | CORE-CAP-1 | 96 | The shared leaf package under `src/shared/packages/` shall depend on no station, and any station may depend on it |
| 618 | CORE-CAP-2 | 78 | The leaf shall write the tmp-in-dir and `os.replace` primitive once |
| 619 | CORE-CAP-3 | 77 | The leaf shall declare exit-code domains once, so a station whose domain is a subset of another's says so in types |
| 620 | CORE-CAP-4 | 56 | The leaf shall define one schema for the `{tool, status, exit_code, findings[]}` report shape |
| 621 | CORE-CAP-5 | 73 | The leaf shall provide one exception root, so `except PyforgeError` is a sentence any station's caller can write |
| 622 | CORE-CAP-6 | 104 | The leaf shall provide one sanctioned way to invoke a subprocess, chosen between two real designs rather than merged by copy count |
| 623 | CORE-CAP-7 | 87 | The shared floor shall stay a floor, with one sole-ownership meta-test per extracted primitive |
| 624 | CORE-CAP-8 | 186 | The conformance suite, the whole `pyforge-core` `tests/` tree, shall run on every PR that touches the shared surface or any `pyforge-*` package |
| 625 | CORE-CAP-9 | 131 | Marshal shall clear the six CORE-CAP-5 and CORE-CAP-7 conformance failures on `main` |
| 626 | CORE-CAP-10 | 81 | The lane of CORE-CAP-8, `.github/workflows/pyforge-station-tests.yml`, shall choose which suites run from `git diff` on a base that names the full remote-tracking ref |
| 627 | CORE-CAP-11 | 167 | `pyforge.core.dispatch.dispatch_argv` shall resolve a token as an installed station, the single-name distribution fallback, then `NOUN_ALIASES` |
| 628 | CORE-CAP-12 | 121 | A companion `contract.md` beside this Spec shall name every module of `pyforge.core` and the capability that governs it |
| 629 | CORE-CAP-13 | 139 | `pyforge.core.cutover_root.root_of_record(path=None)` shall return the root of record, `local-recipes` or `foundry`, read from `pyforge.cutover_root` |
| 630 | CORE-CAP-14 | 99 | Every core test module and the conftest that read the repository outside `pyforge-core` shall carry `pytestmark = pytest.mark.live_tree` |
| 631 | CORE-CAP-15 | 296 | `pyforge.core.loop_home` shall answer where bmad-loop homes live, through `loop_home_root_override(environ=None)` and the `BMAD_LOOP_HOME_ROOT` value |
| 632 | CORE-CAP-16 | 476 | `pyforge.core.planning_store` shall answer where the estate's BMAD v7 planning store lives, for a checkout root the caller passes |
| 633 | CORE-CAP-17 | 619 | `pyforge.core.ticket_tree` shall be the one place the estate reads the ticket tree, in two ways |
| 634 | TEST-CAP-1 | 59 | Marshal shall let an operator or the dashboard tell, per station, whether real test coverage exists, without a planning-scaffold directory misleading them |
| 635 | TEST-CAP-2 | 214 | `bmad_tea_playwright.py` shall be the single generator for a station's test-architecture document |
| 636 | TEST-CAP-3 | 130 | The testing kit shall spare a station author from hand-rolling CLI runner fixtures, DB factories or mocks that another station already wrote |
| 637 | TEST-CAP-4 | 113 | CI shall block a PR whose touched package has unit coverage under 80% or integration coverage under 70% |
| 638 | TEST-CAP-5 | 54 | Herald's and Marshal's real test-architecture documents shall not freeze at today's snapshot while more stories ship |
| 639 | TEST-CAP-6 | 93 | A companion `contract.md` beside this Spec shall name every module of `pyforge.testing_kit` and every public name |
| 640 | TEST-CAP-7 | 104 | The package half of the kit's suite shall import no `django` and no `django_pyforge` and read nothing outside the kit |
| 641 | TEST-CAP-8 | 385 | `pyforge.testing_kit` shall gain a builder, `ticket_store`, that writes a small BMAD v7 store under a directory the test gives |

### r01: 3 corrected clauses (MARSHL-CAP-170, MARSHL-CAP-258, MARSHL-CAP-265), the five open Epics' 127 Requirements lines re-rendered from the initiative, Epic 140's STEWRD-CAP-200 line and UNIFY-CAP-15 and UNIFY-CAP-16 (3 foreign decisions), the capabilities companion registered in the initiative, its surface globs re-pointed

| Line | Id | Before | After |
| --- | --- | --- | --- |
| 474 | MARSHL-CAP-170 | The bound verify command of MARSHL-CAP-3 shall stay the fixed per-station floor, not a ceiling | The driver shall also require the broader platform check to pass when a story's diff surface touches `src/platform/`, beyond the fixed per-station verify command |
| 562 | MARSHL-CAP-258 | The supervisor shall read a blocked outcome from the working tree's tracked story spec, not only `HEAD`, when a session exits | The supervisor shall write `dispatch-blocked` and complete with verdict `blocked` when a session exits with its working-tree story spec at `status: blocked` |
| 569 | MARSHL-CAP-265 | `sprint-ledger-sync -- --project <station>` shall no longer refuse a project because its Tier-3 feed is behind the tracked twin | `sprint-ledger-sync -- --project <station>` shall pull the twin's protected values and twin-only keys forward into the Tier-3 feed, then promote, instead of refusing |

### r02: 7 clauses corrected after the separate review of 2026-12-19 (L1: MARSHL-REQ-124, MARSHL-REQ-133, MARSHL-CAP-73, MARSHL-CAP-190, MARSHL-CAP-258, CORE-CAP-11; L3: MARSHL-REQ-215), their copies on four Epics re-rendered

Each is a single clause of at most 25 words that keeps the part the review says the first clause dropped; the former text of a capability stays byte for byte in the companion, and FR-102, FR-111 and FR-215 stay verbatim at the PRD. One decision entry per id precedes the line in the same commit. The Epic copies are the lines of `MARSHL-REQ-124` (Epic "A seed-adopted repo edits its own files and keeps an empty plan"), `MARSHL-REQ-215` (Epic "The ledger union heal merges the base ..."), `MARSHL-CAP-190` (Epic "Marshal runs on the ticket tree") and `CORE-CAP-11` (Epic "Every pre-rule marshal runtime capability sits behind a kill switch ..."); the copy of `MARSHL-CAP-258` on Epic "The landing self-drives, second round" is that Epic's own heading, never a copy of the initiative's line, and stays.

| Line | Id | Before | After |
| --- | --- | --- | --- |
| 163 | MARSHL-REQ-124 | Genesis shall write one tool-owned state file recording `model_version`, `mode`, `agents[]`, `managed[]`, `skips[]`, `legacy[]` and `migrations_applied[]` ← MARSHL-CAP-17 | Genesis shall write one tool-owned state file recording `model_version`, `seed_model_version`, `adopted_at`, `last_update`, `mode`, `agents[]`, `managed[]`, `skips[]`, `legacy[]` and `migrations_applied[]` ← MARSHL-CAP-17 |
| 172 | MARSHL-REQ-133 | WHEN a file that should carry a region lacks markers, Genesis shall insert the region at its declared anchor, or append it ← MARSHL-CAP-11 | WHEN a file lacks markers for its region, Genesis shall insert the region at its declared anchor, or append it when no anchor matches ← MARSHL-CAP-11 |
| 254 | MARSHL-REQ-215 | The landing heal shall probe `refs/remotes/origin/main` after a fetch and heal a ledger-only conflict ← MARSHL-CAP-269 | The landing heal shall probe `refs/remotes/origin/main` after a fetch and union only the memlogs, the deferred-work ledger, the flag registries and the team-memory index ← MARSHL-CAP-269 |
| 377 | MARSHL-CAP-73 | Marshal shall repoint mason's `Dream:` in the Projects table of `_bmad-output/PROJECTS.md` to its own station Dream | Marshal shall repoint mason's and herald's `Dream:` in the Projects table of `_bmad-output/PROJECTS.md` to their own station Dreams |
| 494 | MARSHL-CAP-190 | Marshal shall enforce scope violations per station by a policy-declared mode of three values, `hard` among them | Marshal shall enforce scope violations per station by a policy-declared mode of `hard`, `warn` or `off` |
| 562 | MARSHL-CAP-258 | The supervisor shall write `dispatch-blocked` and complete with verdict `blocked` when a session exits with its working-tree story spec at `status: blocked` | The supervisor shall write `dispatch-blocked` and complete with verdict `blocked` for a self-exited session whose working-tree story spec has `status: blocked` and an Auto Run Result |
| 627 | CORE-CAP-11 | `pyforge.core.dispatch.dispatch_argv` shall resolve a token as an installed station, the single-name distribution fallback, then `NOUN_ALIASES` | `pyforge.core.dispatch.dispatch_argv` shall refuse a roster token that is not installed, naming the environment it runs in |
