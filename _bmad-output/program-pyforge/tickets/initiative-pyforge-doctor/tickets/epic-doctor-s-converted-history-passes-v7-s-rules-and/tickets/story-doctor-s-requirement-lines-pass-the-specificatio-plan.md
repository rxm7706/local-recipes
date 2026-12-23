---
title: "Doctor's requirement lines pass the specification linter"
type: chore
ticket: 1
status: done
created: '2026-12-19'
story: 84-1-doctor-s-requirement-lines-pass-the-specification-linter
spec: spec-pyforge-doctor
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-converted-history-passes-v7-s-rules-and/epic-doctor-s-converted-history-passes-v7-s-rules-and.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/bmad_spec_lint/spec_lint.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py
  - _bmad-output/projects/pyforge-doctor/CHAIN-CURRENCY-RUNBOOK.md
  - docs/dreams/pyforge-steward.md
---

# Plan: doctor's requirement lines pass the specification linter (Story 84.1, STEWRD-CAP-200)

## Intent

**Problem:** the conversion of 2026-12 carried each of doctor's 147 requirement lines over as the text it had in the PRD
(`DOCTOR-REQ-1` to `DOCTOR-REQ-40`, provenance `FR-1` to `FR-40`: the FR's heading, a noun phrase, with a `← DOCTOR-CAP-n`
arrow or a `(spec-pyforge-doctor DOCTOR-CAP-n)` citation) or in the folded Spec (`DOCTOR-CAP-1` to `DOCTOR-CAP-107`,
intent and success in one line). v7's linter, `_bmad/method/scripts/spec_lint.py`, reads each as one EARS clause: one
`shall`, at most 25 words, a named actor. Doctor's `spec-lint` source (doctor Story 83.11) reports 285 findings for
doctor in 3 files.

**Approach:** the session path of operator ruling 2026-12-18 (dg), 'One PR, subagent lanes (Recommended)', on lane
branch `v7c-doctor`, with the treatments the warden pilot and rulings (dl) and (dm) settled. Each line changes through
`bmad-agent-po` (Sofia, rendered by `_bmad/scripts/render_skill.py`): one `(decision by claude)` entry per changed line
on doctor's `.memlog.md` first, naming the id and carrying the new text, then the line itself, id, provenance and `←`
arrow kept, in the same commit.

- **Heading lines (40 `DOCTOR-REQ-n`).** Each line is the PRD's heading for `FR-n` (a noun phrase with no verb). It
  becomes one EARS clause that states the FR's requirement (its verb and object from the FR's statement), the `←`
  arrow or the `(spec-pyforge-doctor ...)` citation kept at the end. The examples, defaults, flag names and notes the
  clause leaves out stay verbatim at the PRD's `FR-n`, unchanged (ruling (dl)).
- **Capability lines (107 `DOCTOR-CAP-n`).** Each becomes one intent clause, prefix and id kept, and its former text
  after the `- DOCTOR-CAP-n: ` prefix moves byte for byte into the new companion
  `capabilities-pyforge-doctor/capabilities-pyforge-doctor.md`, under `## DOCTOR-CAP-n` (ruling (dm)). The companion
  joins the initiative ticket's `companions:` and References, and this Story's `surface`.
- **`verified:` text.** The lane's brief expected 5 indented `verified:` sub-bullets under capability lines; doctor's
  initiative has none. Five capability lines (`DOCTOR-CAP-18`, `26`, `29`, `32`, `84`) name `verified:` inside their
  own text; they move whole, like every capability line. Doctor's `capability_effect` finds no record in a companion
  section for them (its sections hold the paragraph only), as it found none under the lines.
- **Other tickets' lines (30).** Epic 84's `STEWRD-CAP-200` line, its three `DOCTOR-CAP-105` to `107` lines, and the 26
  lines of Epic 83's Requirements change in their own files. Epic 84's `STEWRD-CAP-200` decision goes on the
  initiative's memlog (the Epics keep none); each `DOCTOR-CAP-n` line of an Epic is the initiative's own new clause,
  copied from the parent's current text with no memlog entry of its own (Sofia: an epic whose parent's lines are its
  only input).
- **Line 72** (`ste-vague-qualifier`, 'fast'): `DOCTOR-CAP-1`'s intent ('a fast, tri-state pre-flight'). The clause leaves
  'fast' out, the measurable bound stays at NFR-4 (the speed budget) in the ticket's Constraints, and the word stays
  in the companion's text of `DOCTOR-CAP-1`.

A line whose rewrite would drop a clause of its text or would have to become several lines is not rewritten: it is
named below with its file and line, and the question goes to the operator (the Story's "Rewrite fails" and "One becomes
several" clauses).

## Boundaries & Constraints

**Always:** the id and the `(FR-n)` provenance of each line kept; the `← <PREFIX>-CAP-n` arrow kept where the line has
one (doctor's `one-chain` and `board` sources read it); the decision entry before the line; the PRD's own `FR-n` text
unchanged (it is the requirement's source); each capability's former text byte for byte in the companion.

**Never:** a change to `spec_lint.py`, doctor's source, a baseline (`ticket-trace-baseline.json` included) or an
exemption; a minted, split or renumbered id; another plan's `status` or any plan's `baseline_revision`; a Dream, an
`archive/` or `archive-v6/` file; doctor's code or its deferred-work ledger.

## Acceptance Criteria

The story file's twenty-four EARS clauses
(`story-doctor-s-requirement-lines-pass-the-specification-linter.md`, section Requirements) are the criteria; this plan
does not restate them. Each is checked under Verification and its evidence is in Result.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` -- expected: exit 0

**Manual checks:**

- `uv run --no-cache _bmad/method/scripts/spec_lint.py --fail-on-findings <the files doctor's source hands for doctor>`
  exits 0 (the files: `store.lint_tickets(root, "doctor")`).
- `pixi run --frozen -e pyforge-guild spec-lint-check` prints no `pyforge-doctor` warn.
- `tickets.py trace initiative-pyforge-doctor` declares the same 147 ids before and after.
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test` exits 0 (the speed-budget test is a standing red under
  machine load, DW-doctor-83-5-5: re-run once and report both medians).
- `pixi run --frozen -e pyforge-guild chain-currency-sweep-check -- --project pyforge-doctor`, `memlog-fidelity-check`
  and `v6-planning-path-check` exit 0; scribe's `test_spec_not_behind_memlog.py` passes.
- `capability-ledger-check`, `capability-effect-check` and `fr-without-cap-check` print what they printed at the base
  (`ff891140a7`), apart from the lines the rewrite itself moved.
- Each capability's former text in the companion equals the line's former text byte for byte (a script compares the
  text at `ff891140a7` with the companion).
- `git diff ff891140a7 -- _bmad/method/scripts/spec_lint.py src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py`
  is empty.

## Result

**Starting count, read 2026-12-19 at `ff891140a7` (the lane's base):** doctor's source hands 86 files for doctor (the
initiative ticket, 84 epic tickets, Epic 84's own story files); the linter checks 3 with findings. 285 findings:
`ears-missing-pattern` 177, `ste-sentence-length` 107, `ste-vague-qualifier` 1.

| File | `ears-missing-pattern` | `ste-sentence-length` | `ste-vague-qualifier` |
| --- | --- | --- | --- |
| `initiative-pyforge-doctor.md` (40 `DOCTOR-REQ` lines and 107 `DOCTOR-CAP` lines, lines 32 to 169) | 147 | 107 | 1 (line 72) |
| `epic-doctor-s-detectors-read-the-v7-ticket-tree.md` (Epic 83, lines 46 to 71) | 26 | 0 | 0 |
| `epic-doctor-s-converted-history-passes-v7-s-rules-and.md` (Epic 84, lines 34 to 37) | 4 | 0 | 0 |

The ids `tickets.py trace` declares at the start: 147 (`DOCTOR-REQ-1` to `DOCTOR-REQ-40`, `DOCTOR-CAP-1` to
`DOCTOR-CAP-107`), 78 uncovered, no dangling cover, no covers drift.

**Readers of a line's wording** (checked before the first batch):

- Doctor's own suite (`src/shared/packages/pyforge-doctor/tests/`) reads the real tree in the live tests; the batches
  re-run it.
- doctor's `one_chain.py` (`fr-without-cap`) reads each `- <id> (FR-n): <text>` line as `- FR-n: <text>` and its `←`
  arrow, so every rewritten line keeps its arrow as the last element, as the line had it.
- doctor's `capability_ledger.py` splits a `DOCTOR-CAP-n` line at `Success:`; the heading it compares comes from
  `docs/foundry/capability-id-map.yaml`, not from the line. Since Story 84.6 it reads the companion section first.
- doctor's `capability_effect.py` reads the last `verified:` line of a capability's records (a companion section's lines
  after its paragraph, else the line's indented sub-lines).
- scribe's `test_spec_not_behind_memlog.py`: a memlog entry newer than the last change of the requirement lines puts
  the ticket behind, so each batch's entries and lines land in one commit and no memlog entry follows the last line change.

**Batches:** each row below is one commit.

| Batch | Commit | Lines | Changed | Findings after |
| --- | --- | --- | --- | --- |
| 1 | `6fc56bd6d8` | story files, plans, `ready-for-dev` then `in-progress` | - | 285 |
| 2 | `f70c5fc087` | `DOCTOR-REQ-1` to `DOCTOR-REQ-20` | 20 | 265 |
| 3 | `0921f27503` | `DOCTOR-REQ-21` to `DOCTOR-REQ-40` | 20 | 245 |
| 4 | `7ecf4cbb32` | `DOCTOR-CAP-1` to `DOCTOR-CAP-22` (companion created, `companions:` and References line) | 22 | 200 |
| 5 | `66dd4836eb` | `DOCTOR-CAP-23` to `DOCTOR-CAP-44` | 22 | 156 |
| 6 | `ed18a5dac8` | `DOCTOR-CAP-45` to `DOCTOR-CAP-66` | 22 | 112 |
| 7 | `86c5cb62d9` | `DOCTOR-CAP-67` to `DOCTOR-CAP-88` | 22 | 68 |
| 8 | `90081d1a57` | `DOCTOR-CAP-89` to `DOCTOR-CAP-107`, Epic 83's 26 `DOCTOR-CAP-n` lines, Epic 84's three `DOCTOR-CAP-n` lines and its `STEWRD-CAP-200` line | 19 + 30 | 0 |
| 9 | `f01c2909e4` | PRD and architecture reconcile, Epic 84's Validation note | - | 0 |

The `memlog.md` decisions of each batch are in the same commit as its lines: 40 `DOCTOR-REQ` decisions, 107 `DOCTOR-CAP`
decisions and 30 for the other tickets' lines (Epic 83's 26 and Epic 84's four), 177 entries in all (plus 3 revision entries after the Story's review, below), each naming its id,
this Story and the rulings; each `DOCTOR-CAP-n` entry names `capabilities-pyforge-doctor.md § DOCTOR-CAP-n`.

**Final count, read 2026-12-19:** the linter reports 0 findings on the 88 files doctor's source hands (86 at the start,
plus this Story's file and Story 84.2's file); `spec-lint-check` prints no `pyforge-doctor` warn. `tickets.py trace`
declares the same 147 ids (`DOCTOR-REQ-1` to `DOCTOR-REQ-40`, `DOCTOR-CAP-1` to `DOCTOR-CAP-107`).

**Companion:** `capabilities-pyforge-doctor/capabilities-pyforge-doctor.md` holds 107 sections `## DOCTOR-CAP-n`, each the
line's former text after its `- DOCTOR-CAP-n: ` prefix, byte for byte (a script compares each section with the line at
`ff891140a7`; none differs). It is listed in the initiative ticket's `companions:` frontmatter and References.

**`verified:` text:** the lane's brief counted 5 indented `verified:` sub-bullets; there are none. `verified:` appears
in the text of `DOCTOR-CAP-18`, `26`, `29`, `32` and `84` (the capabilities that describe the `verified:` mark), which move
whole into their sections. `capability-effect-check` reads the same last `verified:` record as before (none) for each.

**Readers (compared with their output at `ff891140a7`):**

- `capability-ledger-check`: ok, 969 live CAP extracts match 969 rows (unchanged; Story 84.6 reads each heading from the
  companion section).
- `fr-without-cap-check`: output identical to the base (no new `fr-arrow-no-title-overlap` warn for doctor).
- `capability-effect-check`: exit 0; no `capability-effect-verified` finding and no record lost. At the end of this Story's rewrite batches it gained two
  `capability-effect-document-surface` warns, for `DOCTOR-CAP-105` and `DOCTOR-CAP-106`, the capabilities the new story files of this Epic cover with a
  document surface (the same class `MASON-CAP-9` to `13` gained). Story 84.2's restored covers then made 53 more doctor capabilities checkable: at the
  lane's head the output has 53 advisory warns more than the base (39 `document-surface`, 14 `no-surface-line`) and one fewer (`DOCTOR-CAP-12`), as the
  final checks table says.
- Scribe's `test_spec_not_behind_memlog.py`: 26 passed (each batch's decisions and lines are one commit).
- Chain currency: `chain-currency-sweep-check -- --project pyforge-doctor` reads current after every batch (the PRD's
  2026-12-17 and the Spec stage's 2026-12-19 are inside the grace window); the PRD and the architecture are still
  re-stamped to 2026-12-19 with a `## Currency reconciliation — 2026-12-19` section each and a Validation line on Epic 84,
  after reading each FR against its clause.

**Readers of a line's wording:** none of doctor's tests reads an initiative requirement line's text: `pyforge-doctor-test`
exits 0 (3262 passed). `pyforge-doctor-live-test` exits 1 on one test, `test_live_sources_ticket_trace.py::
test_every_baseline_row_is_still_a_gap_on_the_tree`, which reds on every `ticket-trace-baseline.json` row whose gap a
lane has closed (320 rows over eight stations, the first of doctor's `plan-missing-id 84.1 STEWRD-CAP-200`); the
baseline is the lead's file (this lane's brief) and only shrinks, so it stays red until the lead removes the closed rows.
The other 1627 live tests pass, the speed-budget test among them.

**Checks at the lane's head `05575ed851` (exit code of each command, none read through a pipe):**

| Check | Exit |
| --- | --- |
| `spec_lint.py --fail-on-findings` over the 88 files doctor's source hands | 0 |
| `chain-currency-sweep-check -- --project pyforge-doctor` | 0 |
| `memlog-fidelity-check` | 0 |
| `v6-planning-path-check` | 0 |
| `pyforge-doctor-test` | 0 (3262 passed) |
| `pyforge-doctor-live-test` | 1: one failure, `test_live_sources_ticket_trace.py::test_every_baseline_row_is_still_a_gap_on_the_tree` (closed rows still in `ticket-trace-baseline.json`, the lead's file); 1627 passed, the speed-budget test among them |
| scribe `test_spec_not_behind_memlog.py` | 0 (26 passed) |
| `spec-lint-check`, `ticket-trace-check` (advisory) | 0; `spec-lint: ok -- pyforge-doctor`; trace warns only for the three rows named above |
| `capability-ledger-check`, `fr-without-cap-check` | 0, output identical to the base |
| `capability-effect-check` | 0; 53 advisory warns more than the base (39 `document-surface`, 14 `no-surface-line`) for doctor capabilities that entries now cover, and one `no-surface-line` warn less (`DOCTOR-CAP-12`); no `capability-effect-verified` finding |

**Revision after the separate review (findings L1 and L2):** commit `a6762e93d9` revised `DOCTOR-CAP-59` and `DOCTOR-CAP-33`, with one decision entry
each and one for Epic 83's copy of `DOCTOR-CAP-59`, 180 decision entries in all; the table below shows the revised clauses. Lint stays 0.

- `DOCTOR-CAP-59` stated only the first of its two intents. First clause: `spec_surface_check.py` shall not let two concurrent `--write-baseline` runs
  clobber each other's write to the baseline. Revised: `spec_surface_check.py` shall serialize concurrent `--write-baseline` runs and let `--prune`
  remove the baseline entries of vanished Specs. (`DOCTOR-REQ-33` and Story 58.3 rest on the `--prune` half.)
- `DOCTOR-CAP-33` misplaced the retirement. First clause: DOCTOR-CAP-10 shall carry the intent and success of the backlog-intake capability that the
  follow-on Spec `spec-backlog-intake-check` retired on 2026-08-21. Revised: DOCTOR-CAP-10 shall carry the intent and success of the backlog-intake
  capability, retired from this Spec on 2026-08-21 when it split out to `spec-backlog-intake-check`.

## Text of each changed line, before and after

REQ lines: the former text was the PRD's `#### FR-n` / `## FR-n` heading, so it is also at the PRD's `FR-n`. CAP lines: the
former text is the line's full text, kept byte for byte at `capabilities-pyforge-doctor.md § <id>`; the table shows its
first 120 characters.

| Id | Before | After |
| --- | --- | --- |
| `DOCTOR-REQ-1` | Wrap warden's engine-availability self-check ← DOCTOR-CAP-1 | WHEN an operator runs `doctor check --engines`, Doctor shall return warden's own engine-availability findings, sourced by library import of warden's doctor-check code. ← DOCTOR-CAP-1 |
| `DOCTOR-REQ-2` | Individually addressable, tri-state checks ← DOCTOR-CAP-1 | Doctor shall report each check as `ok`, `warn` or `fail` and name each check so an operator can filter it. ← DOCTOR-CAP-1 |
| `DOCTOR-REQ-3` | Environment / credential-hygiene check category (new) ← DOCTOR-CAP-1 | WHEN an operator runs `doctor check --env`, Doctor shall flag configuration that attaches a credential to every outbound request, whatever the destination host. ← DOCTOR-CAP-1 |
| `DOCTOR-REQ-4` | Fleet-wide watch-axis query ← DOCTOR-CAP-2 | WHEN an operator names watch axes on `doctor monitor --fleet`, Doctor shall return their findings in one tagged, schema-validated document. ← DOCTOR-CAP-2 |
| `DOCTOR-REQ-5` | MCP-tool-first data access, CLI fallback ← DOCTOR-CAP-2 | Doctor shall query cf_atlas through its MCP tools in an agent context and through the equivalent CLI subprocess in a standalone terminal. ← DOCTOR-CAP-2 |
| `DOCTOR-REQ-6` | Partition findings by actionability ← DOCTOR-CAP-3 | Doctor shall partition every finding of `diagnose --target` into exactly one of `actionable`, `blocked` or `accepted-risk`, dropping none. ← DOCTOR-CAP-3 |
| `DOCTOR-REQ-7` | Rank the actionable partition ← DOCTOR-CAP-3 | Doctor shall rank the actionable prescriptions by severity times exploitability, with blast radius as tiebreaker, and show each rank's factors. ← DOCTOR-CAP-3 |
| `DOCTOR-REQ-8` | Root-cause naming ← DOCTOR-CAP-3 | Doctor shall name a root cause, not only a symptom, in every prescription. ← DOCTOR-CAP-3 |
| `DOCTOR-REQ-9` | `--json` on every verb ← DOCTOR-CAP-4 | Doctor shall give `doctor check`, `doctor monitor` and `doctor diagnose` each a `--json` flag that emits one schema-validated document with the same information. ← DOCTOR-CAP-4 |
| `DOCTOR-REQ-10` | Health scoring ← DOCTOR-CAP-5 | Doctor shall compute a composite health grade from A to F for each dependency from its already-gathered findings. ← DOCTOR-CAP-5 |
| `DOCTOR-REQ-11` | Persistent fleet-health surface ← DOCTOR-CAP-6 | Doctor shall write the fleet's health to a tracked at-a-glance surface derived from a `monitor --fleet` run. ← DOCTOR-CAP-6 |
| `DOCTOR-REQ-12` | Adoption-tracking watch axis ← DOCTOR-CAP-7 | WHEN an operator adds `adoption` to `--watch`, Doctor shall return cf_atlas's adoption-stage and version-downloads signals in the same finding shape. ← DOCTOR-CAP-7 |
| `DOCTOR-REQ-13` | Safe upgrade-path recommendation ← DOCTOR-CAP-8 | WHEN `diagnose --prescribe` runs, Doctor shall name one next-safe-version target for a package, single-hop and without a dependency-graph resolver. ← DOCTOR-CAP-8 |
| `DOCTOR-REQ-14` | Verdict on the Marshal's durability (Charter §6) ← DOCTOR-CAP-9 | Doctor shall report the Marshal's durability: whether each tracked plan that read `done` at HEAD still reads `done`. ← DOCTOR-CAP-9 |
| `DOCTOR-REQ-15` | Doctor holds the verdict for every conformance detector (Charter §6, generalized) ← DOCTOR-CAP-93 | Doctor shall hold the verdict for every conformance detector whose subject is another station's artifact. ← DOCTOR-CAP-93 |
| `DOCTOR-REQ-16` | The classifier recognizes a spike report ← DOCTOR-CAP-11, DOCTOR-CAP-12 | Doctor's `classify()` shall recognize a design spike's PASS/FAIL report at a project's `planning-artifacts/` root, so `detectors-ci` does not fail it. ← DOCTOR-CAP-11, DOCTOR-CAP-12 |
| `DOCTOR-REQ-17` | The documentation is right, and refreshing it is repeatable (spec-pyforge-doctor DOCTOR-CAP-83, DOCTOR-CAP-84) | Doctor shall judge whether the documentation is right and make its refresh repeatable. (spec-pyforge-doctor DOCTOR-CAP-83, DOCTOR-CAP-84) |
| `DOCTOR-REQ-18` | Doctor names the refs it judges by their full refname (spec-pyforge-doctor DOCTOR-CAP-85) | Doctor shall name each git ref it judges by its full refname. (spec-pyforge-doctor DOCTOR-CAP-85) |
| `DOCTOR-REQ-19` | A done story's recommended follow-up review is carried, checked on every PR (spec-pyforge-doctor DOCTOR-CAP-86) | Doctor shall check on every PR that each done story's recommended follow-up review is carried in the deferred-work ledger. (spec-pyforge-doctor DOCTOR-CAP-86) |
| `DOCTOR-REQ-20` | Capability-ledger's post-PIN check reads only live Specs (spec-pyforge-doctor DOCTOR-CAP-87) | Doctor's capability-ledger check shall read only live Specs when it looks for a post-PIN Spec without a ledger row. (spec-pyforge-doctor DOCTOR-CAP-87) |
| `DOCTOR-REQ-21` | `spec-surface` names a Spec surface glob that matches nothing (spec-pyforge-doctor DOCTOR-CAP-88) | Doctor's `spec-surface` source shall name each Spec `surface:` glob that matches no tracked file. (spec-pyforge-doctor DOCTOR-CAP-88) |
| `DOCTOR-REQ-22` | A CI surface that drifted, stuck or outlived its review date is a Doctor finding (spec-pyforge-doctor DOCTOR-CAP-89) | Doctor shall name each CI surface that drifted, stuck or outlived its review date, from steward's `ci status` report. (spec-pyforge-doctor DOCTOR-CAP-89) |
| `DOCTOR-REQ-23` | One registry orders the whole Pages site (spec-pyforge-doctor DOCTOR-CAP-90) | Doctor's `docs/map.yaml` shall order the whole Pages site as one registry. (spec-pyforge-doctor DOCTOR-CAP-90) |
| `DOCTOR-REQ-24` | A stalled Pages deploy is named within a day (spec-pyforge-doctor DOCTOR-CAP-91) | Doctor shall name a stalled Pages deploy within a day, from one HTTP request to the live Pages root. (spec-pyforge-doctor DOCTOR-CAP-91) |
| `DOCTOR-REQ-25` | A change under a rebuilding capability's frozen paths is a named finding ← DOCTOR-CAP-94 | Doctor shall name a change under a rebuilding capability's frozen paths as a finding. ← DOCTOR-CAP-94 |
| `DOCTOR-REQ-26` | A capability-ledger row whose heading, Spec, mode or expiry is untrue is a named finding ← DOCTOR-CAP-95, DOCTOR-CAP-87 | Doctor shall name a capability-ledger row whose heading, Spec, mode or expiry is untrue as a finding. ← DOCTOR-CAP-95, DOCTOR-CAP-87 |
| `DOCTOR-REQ-27` | A conformance detector that measured nothing reads unmeasured, never pass ← DOCTOR-CAP-93 | Doctor shall read a conformance detector that measured nothing as unmeasured, never as pass. ← DOCTOR-CAP-93 |
| `DOCTOR-REQ-28` | Doctor's public contract is one companion file, and the suite fails when the code has an entry it lacks ← DOCTOR-CAP-97 | Doctor's suite shall fail when the code has an entry that `contract.md`, Doctor's one public-contract companion file, lacks. ← DOCTOR-CAP-97 |
| `DOCTOR-REQ-29` | An operator can disable one flag through Doctor's kill switch, the one actuator ← DOCTOR-CAP-96 | Doctor's kill switch, its one actuator, shall let an operator disable one flag. ← DOCTOR-CAP-96 |
| `DOCTOR-REQ-30` | The platform policy suite's verdict is Doctor's ← DOCTOR-CAP-98 | Doctor shall own the verdict on the platform policy suite, failing on a failing manifest-only suite. ← DOCTOR-CAP-98 |
| `DOCTOR-REQ-31` | A central BMAD config key set at two paths is named as a warning with both paths ← DOCTOR-CAP-99 | Doctor shall warn of a central BMAD config key set at two paths, naming both paths. ← DOCTOR-CAP-99 |
| `DOCTOR-REQ-32` | A chain write on a checkout that is not the writer is a named finding for every harness ← DOCTOR-CAP-100 | Doctor shall name, for every harness, a chain write on a checkout that is not the writer. ← DOCTOR-CAP-100 |
| `DOCTOR-REQ-33` | A baseline entry for a Spec that no longer exists can be removed without accepting any live Spec's drift ← DOCTOR-CAP-59 | Doctor's `spec_surface_check.py --prune` shall remove a baseline entry of a Spec that no longer exists, accepting no live Spec's drift. ← DOCTOR-CAP-59 |
| `DOCTOR-REQ-34` | Doctor judges whether herald's outputs are current ← DOCTOR-CAP-101 | Doctor shall judge whether herald's outputs are current. ← DOCTOR-CAP-101 |
| `DOCTOR-REQ-35` | A resolved row's fix survives the branch, and a test-only row touches only tests ← DOCTOR-CAP-102 | Doctor shall fail a resolved row whose fix does not survive the branch, and a test-only row that touches more than tests. ← DOCTOR-CAP-102 |
| `DOCTOR-REQ-36` | A burn-down story reads done only after its independent audit is written ← DOCTOR-CAP-103 | Doctor shall read a burn-down story as done only after its independent audit is written. ← DOCTOR-CAP-103 |
| `DOCTOR-REQ-37` | Every Doctor source reads the planning store through one adapter, and a retired planning path in Doctor's code is named ← DOCTOR-CAP-104 | Every Doctor source shall read the planning store through one adapter, naming a retired planning path in Doctor's code. ← DOCTOR-CAP-104 |
| `DOCTOR-REQ-38` | A ticket tree's coverage gaps are named per station, as warnings ← DOCTOR-CAP-105 | Doctor shall name each coverage gap of a ticket tree per station, as warnings. ← DOCTOR-CAP-105 |
| `DOCTOR-REQ-39` | The specification linter's findings are relayed per station, and gate nothing ← DOCTOR-CAP-106 | Doctor shall relay the specification linter's findings per station and gate nothing. ← DOCTOR-CAP-106 |
| `DOCTOR-REQ-40` | The coverage trace and the specification linter each fail a pull request once its own count is zero ← DOCTOR-CAP-107 | Doctor's coverage-trace and specification-linter sources shall each fail a pull request once their own count is zero. ← DOCTOR-CAP-107 |
| `DOCTOR-CAP-1` | An operator or Marshal can run `doctor check --env --engines` for a fast, tri-state pre-flight that wraps warden's engin … | WHEN an operator or Marshal runs `doctor check --env --engines`, Doctor shall return a tri-state pre-flight wrapping warden's engine self-check and a credential-hygiene detector. |
| `DOCTOR-CAP-2` | An operator can run `doctor monitor --fleet --watch <axis>[,<axis>...]` to get one normalized, source-tagged fleet-pulse … | WHEN an operator runs `doctor monitor --fleet --watch <axis>`, Doctor shall return one normalized, source-tagged view over cf_atlas's staleness, cve and abandonment signals. |
| `DOCTOR-CAP-3` | An operator triaging a target can run `doctor diagnose --target <target> --prescribe` to get every gathered finding part … | WHEN an operator runs `doctor diagnose --target <target> --prescribe`, Doctor shall partition every finding, drop none, and rank the actionable set, naming a root cause for each. |
| `DOCTOR-CAP-4` | An operator or agent can request `--json` on every verb (`check`, `monitor`, `diagnose`) and get one schema-validated `D … | WHEN an operator or agent passes `--json` to `check`, `monitor` or `diagnose`, Doctor shall emit one schema-validated `DoctorReport` carrying the human-readable output's information. |
| `DOCTOR-CAP-5` | An operator can see a composite health grade (A–F) per dependency, synthesized from Doctor's own already-gathered Findin … | Doctor shall show a composite health grade from A to F for each dependency, aggregated from its already-gathered findings, with no new scanning engine. |
| `DOCTOR-CAP-6` | An operator can see the fleet's health condition as a tracked, at-a-glance surface instead of reconstructing it from a p … | Doctor shall show the fleet's health as a tracked, at-a-glance surface, not a point-in-time `monitor --fleet` snapshot. |
| `DOCTOR-CAP-7` | An operator can add `adoption` to `monitor --fleet`'s `--watch` set and get cf_atlas's `adoption-stage` and `version-dow … | WHEN an operator adds `adoption` to `monitor --fleet`'s `--watch` set, Doctor shall return cf_atlas's adoption-stage and version-downloads signals in the standard finding shape. |
| `DOCTOR-CAP-8` | A Prescription from `diagnose --prescribe` can name a specific next-safe-version target, not just rank and explain. Succ … | Doctor shall name a specific next-safe-version target in a prescription from `diagnose --prescribe`. |
| `DOCTOR-CAP-9` | Doctor independently judges whether the Marshal's durability guarantee holds, so the station that owns the ledger is not … | Doctor shall judge independently whether the Marshal's durability guarantee holds, so the station that owns the ledger does not grade itself. |
| `DOCTOR-CAP-10` | When a new story/spec is drafted for an epic, tracked deferred-work entries whose `owner:`/prose names that epic or a st … | WHEN a story or spec is drafted for an epic, Doctor shall surface tracked deferred-work entries that name that epic as candidate acceptance criteria. |
| `DOCTOR-CAP-11` | `classify()` recognizes the spike-report shape -- a file matching the "design-spike PASS/FAIL report written to a projec … | Doctor's `classify()` shall recognize a design-spike report at a project's `planning-artifacts/` root, so `check_coverage` does not fail it as `uncovered`. |
| `DOCTOR-CAP-12` | The fix ships as one classification rule, added in the same place and the same dated-comment convention the file already … | Doctor shall ship the spike-report fix as one classification rule and leave `check_coverage`'s fail-closed default for other files unchanged. |
| `DOCTOR-CAP-13` | An operator or agent sees when `pixi.toml`'s declared `bmad-method` floor and the actually-installed `_bmad/_config/mani … | Doctor shall report when `pixi.toml`'s declared `bmad-method` floor and the installed BMAD version disagree. |
| `DOCTOR-CAP-14` | An operator or agent sees when the installed core is behind the latest published upstream `bmad-method` release, not jus … | Doctor shall report, from one live npm registry query, when the installed `bmad-method` core is behind the latest published upstream release. |
| `DOCTOR-CAP-15` | The drift Finding appears where operators already look — Doctor's own report/verdict shape and `fleet-picture`'s ATTENTI … | Doctor shall show the BMAD drift finding in its own report and `fleet-picture`'s ATTENTION block, never failing a check-suite run on it alone. |
| `DOCTOR-CAP-16` | The same ambient signal covers the installed bmad-suite, not just the core. Motivating evidence (2026-08-21, the live 6. … | Doctor's BMAD drift signal shall cover the installed bmad-suite as well as the core. |
| `DOCTOR-CAP-17` | For every declared capability whose citing story names Python surfaces, the check reports whether any symbol those surfa … | WHEN a declared capability's citing story names Python surfaces, Doctor shall report whether a symbol they define is referenced outside that module and outside tests. |
| `DOCTOR-CAP-18` | A capability may carry `verified: <date> — <what was exercised, where>` on the CAP itself in `SPEC.md`; the check render … | Doctor shall render a capability's `verified:` line beside the capability and report a `shipped` or `realized` capability that carries none. |
| `DOCTOR-CAP-19` | The new Source appears in the doctor report and the `fleet-picture` ATTENTION block beside `story-status-check`, via a ` … | Doctor shall show the new source in its report and in `fleet-picture`'s ATTENTION block beside `story-status-check`. |
| `DOCTOR-CAP-20` | Any agent can learn, in one command, whether the eight station planning spines are current — the per-station chain audit … | WHEN an agent runs one command, Doctor shall report whether the eight station planning spines are current, across all eight station slugs. |
| `DOCTOR-CAP-21` | A red detector is dispatched straight into remediation from the tracked runbook — the audit's real mechanics (feeds casc … | The chain-currency runbook shall hold the audit's mechanics, the finding-to-remedy map and the dispatch rules, so a red detector goes straight to remediation. |
| `DOCTOR-CAP-22` | The sweep runs on its trigger set — a fleet research wave, a spec re-stamp campaign, an epic close landing substantial c … | WHEN its trigger fires, the chain-currency sweep shall run eight independent per-station cascades, one commit per station, inside one grace window. |
| `DOCTOR-CAP-23` | Every artifact touched is reconciled against all three mandatory sources: (1) the upstream artifact that fired the edge, … | Each sweep run shall reconcile every artifact it touches against the upstream artifact, the Unifying Strategy pack and the as-built `src/` code. |
| `DOCTOR-CAP-24` | Every `updated:` frontmatter bump is accompanied by a dated reconciliation addendum in the same file — an `updated:` bum … | Every `updated:` frontmatter bump shall carry a dated reconciliation addendum in the same file. |
| `DOCTOR-CAP-25` | Each sweep run leaves a record in the runbook, timeless-workflow style, so the procedure compounds — proportionate to th … | Each sweep run shall leave a record in the runbook, in timeless-workflow style and proportionate to the run. |
| `DOCTOR-CAP-26` | A sweep can select tracked entries needing verification — no `verified:` line at all, or a `verified:` date older than a … | The deferred-work sweep shall select tracked entries that carry no `verified:` line or a `verified:` date past a staleness threshold, batched per project. |
| `DOCTOR-CAP-27` | Entries whose named file/path has had zero commits since their last verified date (or since authoring, if never verified … | The sweep shall deprioritize entries whose named path has had zero commits since their last verified date. |
| `DOCTOR-CAP-28` | A sweep attempts a cheap structural/grep-level check first for mechanically-checkable claims, escalating to an agent rea … | The sweep shall attempt a structural or grep-level check first for mechanically checkable claims and escalate to an agent read only for judgment. |
| `DOCTOR-CAP-29` | For entries needing judgment, a verification agent reads the entry, locates the named code, and writes a `verified: <dat … | A verification agent shall read each judgment entry, locate its named code and write a `verified:` line citing evidence, with one of four verdicts. |
| `DOCTOR-CAP-30` | Whatever selects and verifies work for a batch can read any project's source tree, not just the owning project's. Succes … | The sweep's selector and verifier shall read any project's source tree, not only the owning project's. |
| `DOCTOR-CAP-31` | The sweep actively looks for near-duplicate entries (same file/symbol across different projects' ledgers, or near-identi … | The sweep shall surface near-duplicate entries across projects' ledgers as one defect-class group. |
| `DOCTOR-CAP-32` | `fleet_picture.py`'s ATTENTION block surfaces "% of tracked entries verified within N days, per project" as an ongoing s … | `fleet_picture.py`'s ATTENTION block shall show the percentage of tracked entries verified within N days, per project. |
| `DOCTOR-CAP-33` | Retired 2026-08-21: the capability split out to its own follow-on Spec (spec-backlog-intake-check), which the fold broug … | DOCTOR-CAP-10 shall carry the intent and success of the backlog-intake capability, retired from this Spec on 2026-08-21 when it split out to `spec-backlog-intake-check`. |
| `DOCTOR-CAP-34` | Deferred-work intake refuses — or explicitly flags — an entry that cites no resolvable `location:`, so the ledger stops … | Doctor's deferred-work intake shall refuse or flag an entry that cites no resolvable `location:`. |
| `DOCTOR-CAP-35` | A review pass that defers something produces an entry bearing an id under the **owning station's own convention**, never … | A review pass that defers something shall produce an entry whose id follows the owning station's own convention. |
| `DOCTOR-CAP-36` | Anonymous Tier-3 entries are reported rather than silently skipped, so "every Tier-3 deferral has a tracked twin" means … | Doctor shall report anonymous Tier-3 entries instead of skipping them, so every Tier-3 deferral has a tracked twin. |
| `DOCTOR-CAP-37` | The backlog that accumulated while the detector was blind is baselined, and the gate bites on what is **new**. Closed on … | Doctor's deferred-work gate shall fail only on new entries, the backlog of its blind period being baselined (closed campaign). |
| `DOCTOR-CAP-38` | DOCTOR-CAP-35 only stops *new* anonymous entries. Legacy ones use at least two distinct pre-fix shapes found live — a he … | Doctor's parser shall read every legacy Tier-3 deferral shape, so entries older than DOCTOR-CAP-35 are not skipped (closed campaign). |
| `DOCTOR-CAP-39` | Promoting old backlog entries must not invent a second id scheme alongside the one DOCTOR-CAP-35 just standardized going … | Doctor's promotion of old backlog entries shall mint no second id scheme beside the one DOCTOR-CAP-35 standardized (closed campaign). |
| `DOCTOR-CAP-40` | Mirrors `scripts/spec_surface_check.py`'s `--write-baseline` pattern: classify via DOCTOR-CAP-38, mint via DOCTOR-CAP-39 … | Doctor's `--fix` mode shall promote legacy backlog entries to the tracked ledger by DOCTOR-CAP-38 and DOCTOR-CAP-39, refusing a duplicate id or summary (closed campaign). |
| `DOCTOR-CAP-41` | After a `--fix` run, `scripts/.deferred-work-baseline.json` (DOCTOR-CAP-37's own mechanism) is re-stamped so newly-promo … | After a `--fix` run, Doctor shall re-stamp `scripts/.deferred-work-baseline.json`, so promoted entries are never re-flagged (closed campaign). |
| `DOCTOR-CAP-42` | The 2026-08-14/15 `bmad-output-hygiene` pass (dead test scaffolding archival, hollow `sprint-status.yaml` detection, orp … | Doctor shall sweep every station, not only warden, for the hygiene findings of the 2026-08-14 `bmad-output-hygiene` pass. |
| `DOCTOR-CAP-43` | A dead-scaffolding or orphan-file finding names the path and the evidence for why it is judged dead/orphaned; the archiv … | A dead-scaffolding or orphan-file finding shall name the path and its evidence, leaving archive or delete to a human-reviewed step. |
| `DOCTOR-CAP-44` | `fleet_picture.py`'s ATTENTION block — already the ambient, always-run home for cross-cutting fleet signals (it grew a b … | WHEN a `loop/pyforge-<slug>` branch is N or more commits behind `origin/main`, `fleet_picture.py`'s ATTENTION block shall name it. |
| `DOCTOR-CAP-45` | DOCTOR-CAP-38..DOCTOR-CAP-41's id/position-based coverage check has a real gap: a Tier-3 entry can already have reached … | Doctor's deferred-work coverage check shall compare content as well as id, so a Tier-3 entry tracked under another id is not flagged missing. |
| `DOCTOR-CAP-46` | Two fixes needed together to actually run `--fix` for real against all 8 live projects. (a) `_promote_project`'s collisi … | Doctor's `--fix` promotion shall exclude an already-tracked orphan without aborting its batch, and parse an all-bullet field block whole. |
| `DOCTOR-CAP-47` | `deferred_work_promote.py` (Story 8.1-8.4) was scoped to orphans only (`entry.id is None`) by design — an entry that alr … | Doctor's promotion pipeline shall cover entries that carry a `DW-*` id in Tier-3 but have no tracked twin, using that id verbatim. |
| `DOCTOR-CAP-48` | A fact useful to an operator lives once under `docs/` (or a named MAP exception). `AGENTS.md` / `CLAUDE.md` / `README.md … | The repository's documentation shall state each fact useful to an operator once under `docs/`, with `AGENTS.md`, `CLAUDE.md`, `README.md` and `SKILL.md` pointing at it. |
| `DOCTOR-CAP-49` | Unique operational steps from marshal `development-guide.md` / `deployment-guide.md` and package air-gap/adoption guides … | The docs consolidation shall move each unique operational step of the marshal and package guides into existing tutorial, how-to or explanation files (closed campaign). |
| `DOCTOR-CAP-50` | Retired 2026-10-10: the legacy intake-spec tier this capability sunset by frontmatter `status:` is gone — doctor Story 3 … | Doctor shall keep no legacy intake-spec tier, retired 2026-10-10 once its last files moved to `archive/` or to their owning Spec. |
| `DOCTOR-CAP-51` | Route intake using `docs/intake/README.md`; the gists index it once named left with the gist dump, which Story 23.4 arch … | Intake shall route by `docs/intake/README.md` and mint no Dream YAML onto gist dumps (closed campaign). |
| `DOCTOR-CAP-52` | Inbound links to the five files now under `archive/_bmad-output/` resolve. Closed one-time campaign: Story 23.5 gave the … | Each inbound link to the five files now under `archive/_bmad-output/` shall resolve (closed campaign). |
| `DOCTOR-CAP-53` | Retired 2026-10-15: `docs/dashboard/kedro-viz/` is no longer tracked — atlas Story 30.1's commit `87e8e58c3a` deleted it … | The repository shall track no `docs/dashboard/kedro-viz/`, the board being published as the workflow artifact `kedro-viz-export` (retired 2026-10-15). |
| `DOCTOR-CAP-54` | A new Doctor source (not an extension of `general_docs_consistency`) flags a leftover-shelf file that is neither on the … | A new Doctor source shall flag a leftover-shelf file that is neither on the MAP, nor intake-routed, nor archived, nor a named exception, warn-only. |
| `DOCTOR-CAP-55` | An operator or agent facing a "nothing actually checks for X" moment can check one document first and get one of three a … | Doctor's catalog shall answer, for one document, catalogued and specced, catalogued but unbuilt, or new (closed campaign). |
| `DOCTOR-CAP-56` | The fleet's designated reference for what "done and clean" means stops reporting a stale, wrong table — flagged by the s … | The fleet's reference table of what done and clean means shall hold no stale or wrong row (closed campaign). |
| `DOCTOR-CAP-57` | "This open Spec is decomposed" is judged by whether the Spec's real `CAP-N` ids trace to actual stories, not by whether … | Doctor shall judge a Spec decomposed by whether its real `CAP-N` ids trace to actual stories, not by its slug appearing in prose. |
| `DOCTOR-CAP-58` | An unspecced Dream nags quietly in the report an operator already checks every landing pass, instead of waiting for a se … | Doctor shall report an unspecced Dream quietly in the report an operator checks every landing pass, without a separate `dream-chain` run. |
| `DOCTOR-CAP-59` | Two concurrent `--write-baseline` invocations against `scripts/.spec-surface-baseline.json` do not silently clobber each … | `spec_surface_check.py` shall serialize concurrent `--write-baseline` runs and let `--prune` remove the baseline entries of vanished Specs. |
| `DOCTOR-CAP-60` | Every authoritative source that describes what Doctor is and what Herald owns agrees with itself. Doctor's `README.md` c … | Every authoritative source that describes what Doctor is and what Herald owns shall agree with itself (closed campaign). |
| `DOCTOR-CAP-61` | The four confirmed decay findings in the repo's two highest-visibility docs are corrected. `README.md`'s "GitHub Actions … | Doctor's documentation work shall correct the four confirmed decay findings in `README.md` and `CLAUDE.md` (closed campaign). |
| `DOCTOR-CAP-62` | This class of drift gets a repeatable detector instead of staying a one-off manual catch. A Doctor detector (new, or an … | A Doctor detector shall cross-reference a station's `README.md`, `skill-brief.yaml`, Dream and `AGENTS.md` claims and name a real divergence. |
| `DOCTOR-CAP-63` | Design and adopt a Diátaxis-adapted information architecture for the general-facing documentation layer (`README.md`, `d … | Doctor's documentation work shall adopt a Diátaxis-adapted information architecture for the general-facing documentation layer, excluding the BMAD spec-driven tier. |
| `DOCTOR-CAP-64` | Give the general-facing docs layer a discoverable Tutorials/Getting-Started path and a discoverable How-to-Guides path — … | The general-facing docs layer shall give a discoverable Tutorials path and a discoverable How-to-Guides path. |
| `DOCTOR-CAP-65` | `README.md`, `CLAUDE.md`, and `AGENTS.md` point cleanly into the reorganized general-docs structure instead of duplicati … | `README.md`, `CLAUDE.md` and `AGENTS.md` shall point into the reorganized general-docs structure instead of duplicating it (closed campaign). |
| `DOCTOR-CAP-66` | Every commented-out `pixi.toml` candidate carries exactly one of five dispositions — blocked (names a re-check trigger), … | Every commented-out `pixi.toml` candidate shall carry exactly one of five dispositions: blocked, archived, stale, ready or unexamined (closed campaign). |
| `DOCTOR-CAP-67` | Every active dependency below its conda-forge latest, after a `pixi update --dry-run` re-solve rules out a merely stale … | Every active dependency below its conda-forge latest shall carry a disposition naming the exact upstream package and spec read off a resolved build (closed campaign). |
| `DOCTOR-CAP-68` | Every active dependency not resolved from conda-forge (SelfExplainML or bare PyPI) carries permanent-by-necessity / pend … | Every active dependency not resolved from conda-forge shall carry a disposition cross-referenced against the owning recipe's status (closed campaign). |
| `DOCTOR-CAP-69` | A `pyforge-doctor`-owned advisory check (`sources/pixi_currency.py`) reads the four ledger sections of the archived Drea … | Doctor's advisory `pixi_currency.py` check shall warn when a pixi-currency ledger section trails `pixi.toml` by over 30 commits (retired 2026-12-06). |
| `DOCTOR-CAP-70` | Every active dependency lacking a corresponding `[Conda-Forge Packaging] <name>`-shaped tracking item on OT-FT-C … | Every active dependency without a `[Conda-Forge Packaging] <name>` tracking item on the project board shall carry a visibility-gap disposition (closed campaign). |
| `DOCTOR-CAP-71` | periodic shared-title diff (this docs/dreams vs OT mgmt-wf docs/dreams via the operator's token), naming dreams p … | Doctor shall periodically diff shared Dream titles against the OT mgmt-wf repo and name Dreams whose status, owner or content hash diverge, warn-only. |
| `DOCTOR-CAP-72` | Report a body matching an "N of M stories/capabilities" (or "N/M") phrase with N < M under `status: realized`/`shipped`/ … | Doctor shall report a body that states `N of M` stories or capabilities with N below M under `status: realized`, `shipped` or `done`. |
| `DOCTOR-CAP-73` | Report a Spec declaring no open questions while its companion `.memlog.md`'s last `(question)`/`(open)` entry has no sub … | Doctor shall report a Spec that declares no open questions while its memlog's last `(question)` or `(open)` entry has no later `(decision)`. |
| `DOCTOR-CAP-74` | Report a body whose section headings or lead sentences are still forward-looking ("will", "is being built", "queued", "n … | Doctor shall report a body under `realized` or `shipped` whose section headings or lead sentences are still forward-looking. |
| `DOCTOR-CAP-75` | Report a frontmatter `status:` comment naming an epic/story whose live ledger row disagrees. Amended 2026-12-06 (Epic 83 … | Doctor shall report a frontmatter `status:` comment that names an epic or story whose live status disagrees. |
| `DOCTOR-CAP-76` | A `report-schema.json` entry plus detectors membership, so the finding appears beside `dream-vocab` and (once C8 lands) … | Doctor shall add a `report-schema.json` entry and detectors membership, so the finding appears beside `dream-vocab`. |
| `DOCTOR-CAP-77` | A fleet-wide, doctor-owned inventory of surfaces a dev/review pass structurally cannot verify from inside the repo alone … | Doctor shall own a fleet-wide inventory in `live-proof-surfaces.md` of surfaces a repo-only pass cannot verify, cited by name from a matching finding. |
| `DOCTOR-CAP-78` | Doctor's merge-history sources never report a regression that is an artifact of `main` having moved first: `ledger-regre … | Doctor's merge-history sources shall never report a regression that only reflects `main` having moved first. |
| `DOCTOR-CAP-79` | A merge subject that names a story by its *pre-rekey* key is attributed to the story's current key before `ledger-direct … | Doctor shall attribute a merge subject that names a story's pre-rekey key to its current key before `ledger-direction` judges it. |
| `DOCTOR-CAP-80` | When a station's `merge_subject_template` moves from the repo-default `Merge {key} into main` to a station-scoped form, … | Doctor's merge-history sources shall attribute a bare legacy-form merge to a station by the station paths its diff touches. |
| `DOCTOR-CAP-81` | `sources/chain.py::_frontmatter_parse` — and every Doctor source that reads frontmatter through it (spec status, deferra … | Doctor's `_frontmatter_parse` shall bound the YAML block by line-anchored `---` fences and refuse a block it cannot bound. |
| `DOCTOR-CAP-82` | A local Dream may carry `sibling-acknowledged: <sibling content_hash>`; when the sibling's current hash equals it, DOCTO … | WHEN a local Dream carries `sibling-acknowledged: <hash>` equal to the sibling's current hash, DOCTOR-CAP-71 shall report nothing for that Dream. |
| `DOCTOR-CAP-83` | A Doctor source (`docs-map-hygiene`) reads `docs/MAP.md` and the four Diátaxis quadrant directories — exactly the scope … | Doctor's `docs-map-hygiene` source shall report a MAP link to a missing page as a fail and an unlisted quadrant page as a warn. |
| `DOCTOR-CAP-84` | `docs/map.yaml` (machine twin of `MAP.md`; `MAP.md` rendered from it) records for every page inside the map's scope its … | Doctor shall judge every mapped page generated, authored-and-verified or a pointer, and red the pull request whose change invalidates a page. |
| `DOCTOR-CAP-85` | every git read Doctor makes of a branch names `refs/heads/<branch>` or `refs/remotes/<remote>/<branch>` through one Doct … | Every git read Doctor makes of a branch shall name `refs/heads/<branch>` or `refs/remotes/<remote>/<branch>` through one Doctor-local helper. |
| `DOCTOR-CAP-86` | the `deferred-work` source reports, per project, every tracked story spec (`planning-artifacts/specs/spec-*.md`) whose f … | Doctor's `deferred-work` source shall report each done story spec that recommends a follow-up review its project's ledger does not carry. |
| `DOCTOR-CAP-87` | the capability-ledger source (`sources/capability_ledger.py`, the `capability-ledger-check` task, in `detectors-ci`) war … | Doctor's capability-ledger source shall warn of a post-PIN Spec without a ledger row only for a live Spec added after the ledger's `source_sha`. |
| `DOCTOR-CAP-88` | `spec-surface` (`sources/chain.py::_check_spec_surface`, in `detectors-ci`) already reports an allowlist entry that matc … | Doctor's `spec-surface` source shall report each Spec `surface:` glob that matches nothing as a `stale-surface` warning naming the Spec and the glob. |
| `DOCTOR-CAP-89` | A Doctor source, `ci-pause-drift` (`Source.CI_PAUSE_DRIFT`; `REGISTRY` scope `runtime`, subject `steward`, owner `doctor … | Doctor's `ci-pause-drift` source shall relay steward's `ci status --json` rows, naming each CI surface that drifted, stuck or outlived its review date. |
| `DOCTOR-CAP-90` | `docs/map.yaml` (schema `urn:local-recipes:pyforge-doctor:docs-map-schema`) carries an additive top-level `sections:` li … | Doctor's `docs/map.yaml` shall order the whole Pages site as one registry, with a `sections:` list beside `pages:`. |
| `DOCTOR-CAP-91` | A Doctor source, `pages-liveness` (`Source.PAGES_LIVENESS`; `REGISTRY` scope `runtime`, subject `steward`, owner `doctor … | Doctor's `pages-liveness` source shall make one HTTP request to the live Pages root and warn when a landed input waits over 24 hours to publish. |
| `DOCTOR-CAP-92` | every requirement in every station PRD resolves to a defined capability, and a requirement written by counting, pointed … | Doctor shall red a pull request when a station PRD requirement resolves to no defined capability, or is counted, misspelled or defined twice. |
| `DOCTOR-CAP-93` | every detector whose subject is another station's artifact resolves as a Doctor source, so the station that produces an … | Every detector whose subject is another station's artifact shall resolve as a Doctor source, the producing station keeping its pre-write guards. |
| `DOCTOR-CAP-94` | The `frozen-path-changed` source reads docs/foundry/capability-ledger.yaml (schema pyforge.capability-ledger/v1, spec-fo … | Doctor's `frozen-path-changed` source shall fail a change under the frozen paths of a `rebuilding` capability-ledger row, naming the row. |
| `DOCTOR-CAP-95` | For docs/foundry/capability-ledger.yaml the `capability-ledger` source checks each row of `capabilities`: its id resolve … | Doctor's `capability-ledger` source shall check that each ledger row's id, heading, path, mode and expiry are true to its live Spec. |
| `DOCTOR-CAP-96` | An operator can disable one flag of the FILE-resolver tree with `doctor flags kill-switch --flag <key> --reason <text> [ … | WHEN an operator runs `doctor flags kill-switch --flag <key> --reason <text>`, Doctor shall set that flag to DISABLED and change nothing else. |
| `DOCTOR-CAP-97` | contract.md, a companion of this Spec, lists every CLI verb path and flag of `doctor` and of `python -m pyforge.doctor.s … | Doctor's `contract.md` companion shall list every verb, flag, MCP tool, environment variable, exit code and Source of Doctor's public contract. |
| `DOCTOR-CAP-98` | The `platform-policy-suite` source runs the manifest-only tests under src/platform/tests/policy with the platform-ci-tes … | Doctor's `platform-policy-suite` source shall run the manifest-only policy tests and report a failing suite as FAIL. |
| `DOCTOR-CAP-99` | The `bmad-render-config-ambiguity` source merges the central config layers under _bmad/ and _bmad/custom/ as data and re … | Doctor's `bmad-render-config-ambiguity` source shall warn of each key that resolves at more than one central config path, naming the key and both paths. |
| `DOCTOR-CAP-100` | The `writer-lock` source (scope repo) reads the root of record at the merge base of HEAD and refs/remotes/origin/main, n … | Doctor's `writer-lock` source shall report a chain write on a checkout that is not the writer, reading the root of record at the merge base. |
| `DOCTOR-CAP-101` | A Doctor source `deck-currency` (`Source.DECK_CURRENCY`; `REGISTRY` scope `repo`, subject station `herald`, owner `docto … | Doctor's `deck-currency` source shall judge whether herald's outputs state the code as it is today, by running `scripts/deck_currency.py` from its own checkout. |
| `DOCTOR-CAP-102` | A Doctor source `hunk-survival` (`Source.HUNK_SURVIVAL`; REGISTRY scope `repo`, subject every station's deferred-work le … | Doctor's `hunk-survival` source shall fail a resolved deferred-work row whose fix does not survive the branch, or whose test-only fix touches production code. |
| `DOCTOR-CAP-103` | A Doctor source `burn-down-audit` (`Source.BURN_DOWN_AUDIT`; REGISTRY scope `repo`, subject every tracked story spec, ow … | Doctor's `burn-down-audit` source shall fail a burn-down story that reads done before its independent audit is written. |
| `DOCTOR-CAP-104` | After the estate's move to BMAD v7 the planning store is one program, `_bmad-output/program-pyforge/`, with nine initiat … | Every Doctor source shall read the planning store through one adapter, naming a retired planning path in Doctor's code. |
| `DOCTOR-CAP-105` | A Doctor source `ticket-trace` (`Source.TICKET_TRACE`; REGISTRY scope `repo`, subject each initiative, owner doctor; tas … | Doctor's `ticket-trace` source shall run upstream's `tickets.py trace` for each initiative and relay each coverage gap per station, as warnings. |
| `DOCTOR-CAP-106` | A Doctor source `spec-lint` (`Source.SPEC_LINT`; REGISTRY scope `repo`, subject each initiative, owner doctor; task `spe … | Doctor's `spec-lint` source shall run upstream's `spec_lint.py` over each initiative's ticket files and relay its findings per station, gating nothing. |
| `DOCTOR-CAP-107` | The move to BMAD v7 merges with `ticket-trace` (DOCTOR-CAP-105) and `spec-lint` (CAP-106) advisory and their findings co … | Doctor's `ticket-trace` and `spec-lint` sources shall each fail a pull request once their own count is zero. |

Epic 83's 26 lines and Epic 84's three `DOCTOR-CAP-n` lines now read the initiative's clause for the same id (the table above); Epic 84's own line reads: `STEWRD-CAP-200: this Epic shall rewrite doctor's converted history until it passes v7's rules`.

## Text of the 30 lines of Epics 83 and 84, before and after

Epic 83's `## Requirements` (26 lines) and Epic 84's (4 lines). The before text is the line at `ff891140a7`; the after text is the initiative's clause for the same id (the Epic has no memlog of its own, so each decision is on the initiative's memlog), except Epic 84's `STEWRD-CAP-200`.

| Epic | Id | Before | After |
| --- | --- | --- | --- |
| 83 | `DOCTOR-CAP-9` | the verdict on the Marshal's own row | Doctor shall judge independently whether the Marshal's durability guarantee holds, so the station that owns the ledger does not grade itself. |
| 83 | `DOCTOR-CAP-11` | `classify()` recognizes the spike-report shape | Doctor's `classify()` shall recognize a design-spike report at a project's `planning-artifacts/` root, so `check_coverage` does not fail it as `uncovered`. |
| 83 | `DOCTOR-CAP-13` | declared-vs-installed drift | Doctor shall report when `pixi.toml`'s declared `bmad-method` floor and the installed BMAD version disagree. |
| 83 | `DOCTOR-CAP-14` | installed-vs-upstream-latest drift | Doctor shall report, from one live npm registry query, when the installed `bmad-method` core is behind the latest published upstream release. |
| 83 | `DOCTOR-CAP-17` | the caller-outside-its-own-tests check | WHEN a declared capability's citing story names Python surfaces, Doctor shall report whether a symbol they define is referenced outside that module and outside tests. |
| 83 | `DOCTOR-CAP-18` | the `verified:` line, rendered per CAP | Doctor shall render a capability's `verified:` line beside the capability and report a `shipped` or `realized` capability that carries none. |
| 83 | `DOCTOR-CAP-22` | triggered per-station cascades | WHEN its trigger fires, the chain-currency sweep shall run eight independent per-station cascades, one commit per station, inside one grace window. |
| 83 | `DOCTOR-CAP-36` | the detector sees what it claims to check | Doctor shall report anonymous Tier-3 entries instead of skipping them, so every Tier-3 deferral has a tracked twin. |
| 83 | `DOCTOR-CAP-42` | a fleet-wide hygiene sweep, generalizing the warden-only precedent | Doctor shall sweep every station, not only warden, for the hygiene findings of the 2026-08-14 `bmad-output-hygiene` pass. |
| 83 | `DOCTOR-CAP-59` | `spec_surface_check.py --write-baseline`'s read-modify-write race is closed | `spec_surface_check.py` shall serialize concurrent `--write-baseline` runs and let `--prune` remove the baseline entries of vanished Specs. |
| 83 | `DOCTOR-CAP-62` | this class of docs drift gets a repeatable detector | A Doctor detector shall cross-reference a station's `README.md`, `skill-brief.yaml`, Dream and `AGENTS.md` claims and name a real divergence. |
| 83 | `DOCTOR-CAP-73` | `open_questions: []` over a live memlog question | Doctor shall report a Spec that declares no open questions while its memlog's last `(question)` or `(open)` entry has no later `(decision)`. |
| 83 | `DOCTOR-CAP-75` | a status comment that contradicts the ledger it cites | Doctor shall report a frontmatter `status:` comment that names an epic or story whose live status disagrees. |
| 83 | `DOCTOR-CAP-78` | a PR is judged at its merge-base, and a merge subject is attributed to the station it names | Doctor's merge-history sources shall never report a regression that only reflects `main` having moved first. |
| 83 | `DOCTOR-CAP-79` | `ledger-direction` reads the station's rekey map | Doctor shall attribute a merge subject that names a story's pre-rekey key to its current key before `ledger-direction` judges it. |
| 83 | `DOCTOR-CAP-84` | documentation currency: every mapped page is generated, authored-and-verified, or a pointer, and the change that invalidates a page reds the PR that made it | Doctor shall judge every mapped page generated, authored-and-verified or a pointer, and red the pull request whose change invalidates a page. |
| 83 | `DOCTOR-CAP-86` | a done story's recommended follow-up review is carried, and Doctor checks it on every PR | Doctor's `deferred-work` source shall report each done story spec that recommends a follow-up review its project's ledger does not carry. |
| 83 | `DOCTOR-CAP-87` | capability-ledger's post-PIN check reads only live Specs | Doctor's capability-ledger source shall warn of a post-PIN Spec without a ledger row only for a live Spec added after the ledger's `source_sha`. |
| 83 | `DOCTOR-CAP-88` | `spec-surface` names a Spec surface glob that matches nothing | Doctor's `spec-surface` source shall report each Spec `surface:` glob that matches nothing as a `stale-surface` warning naming the Spec and the glob. |
| 83 | `DOCTOR-CAP-92` | every requirement arrow resolves to a defined capability, and a counted run is named | Doctor shall red a pull request when a station PRD requirement resolves to no defined capability, or is counted, misspelled or defined twice. |
| 83 | `DOCTOR-CAP-93` | Doctor holds the verdict for every conformance detector | Every detector whose subject is another station's artifact shall resolve as a Doctor source, the producing station keeping its pre-write guards. |
| 83 | `DOCTOR-CAP-95` | every ledger row is true to its capability, its Spec and its expiry | Doctor's `capability-ledger` source shall check that each ledger row's id, heading, path, mode and expiry are true to its live Spec. |
| 83 | `DOCTOR-CAP-103` | a burn-down story reads done only after its independent audit is written | Doctor's `burn-down-audit` source shall fail a burn-down story that reads done before its independent audit is written. |
| 83 | `DOCTOR-CAP-104` | every Doctor source reads the planning store through one adapter, and a retired planning path in Doctor's code is named | Every Doctor source shall read the planning store through one adapter, naming a retired planning path in Doctor's code. |
| 83 | `DOCTOR-CAP-105` | a ticket tree's coverage gaps are named per station | Doctor's `ticket-trace` source shall run upstream's `tickets.py trace` for each initiative and relay each coverage gap per station, as warnings. |
| 83 | `DOCTOR-CAP-106` | the specification linter's findings are relayed per station, and gate nothing | Doctor's `spec-lint` source shall run upstream's `spec_lint.py` over each initiative's ticket files and relay its findings per station, gating nothing. |
| 84 | `DOCTOR-CAP-105` | a ticket tree's coverage gaps are named per station | Doctor's `ticket-trace` source shall run upstream's `tickets.py trace` for each initiative and relay each coverage gap per station, as warnings. |
| 84 | `DOCTOR-CAP-106` | the specification linter's findings are relayed per station, and gate nothing | Doctor's `spec-lint` source shall run upstream's `spec_lint.py` over each initiative's ticket files and relay its findings per station, gating nothing. |
| 84 | `DOCTOR-CAP-107` | the coverage trace and the specification linter each fail a pull request once its own count is zero | Doctor's `ticket-trace` and `spec-lint` sources shall each fail a pull request once their own count is zero. |
| 84 | `STEWRD-CAP-200` | converted history is rewritten until it passes v7's rules | this Epic shall rewrite doctor's converted history until it passes v7's rules |
