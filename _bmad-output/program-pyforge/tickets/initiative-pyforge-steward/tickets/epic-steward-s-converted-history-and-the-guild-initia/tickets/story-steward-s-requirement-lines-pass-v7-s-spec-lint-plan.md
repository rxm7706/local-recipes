---
title: "steward's requirement lines pass v7's spec lint"
type: chore
ticket: 1
status: done
created: '2026-12-19'
story: 166-1-steward-s-requirement-lines-pass-v7-s-spec-lint
spec: spec-pyforge-steward
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-s-converted-history-and-the-guild-initia/epic-steward-s-converted-history-and-the-guild-initia.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/bmad_spec_lint/spec_lint.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py
  - _bmad-output/projects/pyforge-doctor/CHAIN-CURRENCY-RUNBOOK.md
  - docs/dreams/pyforge-steward.md
---

# Plan: steward's requirement lines pass v7's spec lint (Story 166.1, STEWRD-CAP-200)

## Intent

**Problem:** the conversion of 2026-12 carried each of steward's 325 requirement lines over as the text it had in the PRD
(`STEWRD-REQ-1` to `STEWRD-REQ-74`, provenance `FR-1` to `FR-75`: the FR's heading, a noun phrase with a `← STEWRD-CAP-n`
arrow) or in the folded Specs (251 capability lines: `STEWRD-CAP-1` to `STEWRD-CAP-200`, `UNIFY-CAP-1` to `UNIFY-CAP-21`,
`CUTOVR-CAP-1` to `CUTOVR-CAP-15`, `PLTFRM-CAP-1` to `PLTFRM-CAP-6`, `REGEN-CAP-1` to `REGEN-CAP-5`, `CAPBLT-CAP-1` to
`CAPBLT-CAP-3` and `ACCEL-CAP-1`; intent and success in one line, 36 `verified` sub-bullets under them). v7's linter,
`_bmad/method/scripts/spec_lint.py`, reads each as one EARS clause: one `shall`, at most 25 words, a named actor. Doctor's
`spec-lint` source (doctor Story 83.11) reports 685 findings for steward in 8 files.

**Approach:** the session path of operator ruling 2026-12-18 (dg), 'One PR, subagent lanes (Recommended)', on lane branch
`v7c-steward`, with the treatments the warden pilot and rulings (dl) and (dm) settled. Each line changes through
`bmad-agent-po` (Sofia, rendered by `_bmad/scripts/render_skill.py`): one `(decision by claude)` entry per changed line on
steward's `.memlog.md` first, naming the id and carrying the new text, then the line itself, id, provenance and `←`
arrow kept, in the same commit.

- **Heading lines (74 `STEWRD-REQ-n`).** Each line is the PRD's `#### FR-n` heading (a noun phrase, no verb), except
  `STEWRD-REQ-42` to `STEWRD-REQ-46` (the fold left only `(← STEWRD-CAP-n)`; the PRD defines FR-42 to FR-46 in
  `### FR-n (← STEWRD-CAP-n)` sections of its 2026-10-21 reconciliation, line 2939 onward), `STEWRD-REQ-60` (fold damage
  per DW-doctor-83-3: it holds "stays the next free id." where the PRD's `#### FR-61` defines the requirement) and
  `STEWRD-REQ-74` (see the stop below). Each becomes one EARS clause that states the FR's requirement (verb and object
  from the FR's statement), the `← STEWRD-CAP-n` arrow kept at the end. The examples, defaults, flag names and notes the
  clause leaves out stay verbatim at the PRD's `FR-n`, unchanged (ruling (dl)).
- **Capability lines (251).** Each becomes one intent clause, prefix and id kept, and its former text after the
  `- <PREFIX>-CAP-n: ` prefix moves byte for byte into the new companion
  `capabilities-pyforge-steward/capabilities-pyforge-steward.md`, under `## <PREFIX>-CAP-n` (ruling (dm)). The companion
  joins the initiative ticket's `companions:` and References, and this Story's `surface`. A capability marked retired
  keeps that mark in its clause.
- **`verified` sub-bullets (36).** The linter reads each indented `- **verified:**` bullet of the Requirements section as
  a requirement line of its own. Each is a re-verification record, not a requirement. It moves byte for byte into the
  companion, into its capability's own `## <PREFIX>-CAP-n` section after the former-text paragraph and one blank line,
  where doctor's `capability_effect` reads a `verified:` line. Each has its own decision entry.
- **Other tickets' lines (62).** The Requirements lines of six open Epics and Epic 166's own three change in their own
  files, each decision on the initiative's memlog (these Epics keep none): a `STEWRD-CAP-n` line takes the initiative's
  own new clause, a line of another station's capability (`CORE-CAP-8`, `SCRIBE-CAP-36`, `MARSHL-CAP-306` and the
  like) takes that capability's clause where its own initiative holds a lint-clean one.
- **`STEWRD-CAP-199` and the planning freeze.** The capability's former text describes the planning freeze and its check
  `scripts/planning_freeze_check.py` as live. The check ended with the freeze when the move merged into `main`
  (`abee5b826d`, pull request #2560; commit `69fbf22191` deletes it, DW-steward-165-9). The companion keeps the former text byte for byte
  (ruling (dm)); the intent clause says the merge ends the freeze and retires its check, and the decision entry holds the retirement record.

A line whose rewrite would drop a clause of its text or would have to become several lines is not rewritten: it is
named below with its file and line, and the question goes to the operator (the Story's "Rewrite fails" and "One becomes
several" clauses).

## Boundaries & Constraints

**Always:** the id and the `(FR-n)` provenance of each line kept; the `← <PREFIX>-CAP-n` arrow kept where the line has
one (doctor's `one-chain` and `board` sources read it); the decision entry before the line; the PRD's own `FR-n` text
unchanged (it is the requirement's source); each capability's former text byte for byte in the companion;
`STEWRD-CAP-200`'s current text (amended four times on 2026-12-18 by the lead through `bmad-agent-po`) is its former text.

**Never:** a change to `spec_lint.py`, doctor's source, a baseline or an exemption; a minted, split or renumbered id;
another plan's `status` or any plan's `baseline_revision`; a Dream, an `archive/` or `archive-v6/` file;
`deferred-work-ledger.md` (the deferral Story's); the guild initiative (Stories 3 and 4); steward's code.

## Acceptance Criteria

The story file's twenty-two EARS clauses
(`story-steward-s-requirement-lines-pass-v7-s-spec-lint.md`, section Requirements) are the criteria;
this plan does not restate them. Each is checked under Verification and its evidence is in Result.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-steward pyforge-steward-test` -- expected: exit 0

**Manual checks:**

- `uv run --no-cache _bmad/method/scripts/spec_lint.py --fail-on-findings <the files doctor's source hands for steward>`
  exits 0 (the files: `store.lint_tickets(root, "steward")`).
- `pixi run --frozen -e pyforge-guild spec-lint-check` prints no `pyforge-steward` warn.
- `tickets.py trace initiative-pyforge-steward` declares the same 325 ids before and after.
- `pixi run --frozen -e pyforge-steward pyforge-steward-live-test` exits 0.
- `pixi run --frozen -e pyforge-guild chain-currency-sweep-check -- --project pyforge-steward`,
  `memlog-fidelity-check` and `v6-planning-path-check` exit 0; scribe's `test_spec_not_behind_memlog.py` passes.
- Each capability's former text in the companion equals the line's former text byte for byte (a script compares the
  text at `1e16303b39` with the companion).
- `git diff 1e16303b39 -- _bmad/method/scripts/spec_lint.py src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py`
  is empty.

## Result

**Starting count, read 2026-12-19 at `1e16303b39` (the lane's base):** doctor's source hands 173 files for steward
(the initiative ticket, 166 epic tickets, Epic 166's and this Story's files); the linter checks 15 and skips the done
epics. 685 findings: `ears-missing-pattern` 423, `ste-sentence-length` 261, `ste-vague-qualifier` 1.

| File | `ears-missing-pattern` | `ste-sentence-length` | `ste-vague-qualifier` |
| --- | --- | --- | --- |
| `initiative-pyforge-steward.md` (74 `STEWRD-REQ` lines, 251 capability lines and 36 `verified` sub-bullets, lines 45 to 489) | 361 | 261 | 1 |
| `epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md` (lines 43 to 71) | 29 | 0 | 0 |
| `epic-an-nkp-cluster-with-the-data-science-pack-runs-f.md` (lines 25 to 33) | 9 | 0 | 0 |
| `epic-every-pre-rule-steward-runtime-capability-sits-b.md` (lines 29 to 35) | 7 | 0 | 0 |
| `epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas.md` (lines 27 to 33) | 7 | 0 | 0 |
| `epic-the-session-hook-reaches-every-first-class-harne.md` (lines 39 to 44) | 6 | 0 | 0 |
| `epic-steward-s-converted-history-and-the-guild-initia.md` (lines 35 to 37) | 3 | 0 | 0 |
| `epic-the-reset-bmad-marketplace-is-a-skill-store-on-t.md` (line 36) | 1 | 0 | 0 |

The ids `tickets.py trace` declares at the start: 325 (`STEWRD-REQ-1` to `STEWRD-REQ-74`, 251 capability ids), 113
uncovered, no dangling cover, no covers drift.

**Readers of a line's wording** (checked before the first batch):

- Steward's own suite reads the ids of the capability lines, not their text: `test_oracle_map.py` (an id the initiative
  defines has an `oracle-map.md` row), `test_capability_ledger_live.py` (a ledger row resolves to a live capability) and
  `test_cap_citations.py` (a citation in a source file resolves through the id map). No steward source or test reads a
  `Success:` clause. The ledger tests under `tests/unit/test_cutover_ledger*.py` plant their own fixture lines.
- `src/shared/packages/pyforge-steward/tests/meta/test_public_contract.py` (`spec_text` fixture): it read the `STEWRD-CAP-n` lines of the initiative ticket
  as "the prose that names the verbs" (`named_verb_paths`, and the documents `check` searches for each flag, environment variable and exit code). After the
  rewrite that prose is the companion's. The fixture now appends each `## STEWRD-CAP-n` paragraph of the companion as a line of its own; the test passes
  again (red first: the live-test read `assert 17 >= 20` on the clauses alone). The one test file this Story changes.
- doctor's `one_chain.py` (`fr-without-cap`) reads each `- <id> (FR-n): <text>` line as `- FR-n: <text>` and its `←`
  arrow, so every rewritten line keeps its arrow as the last element, as the line had it.
- doctor's `capability_ledger.py` splits a capability line at `Success:`; the heading it compares comes from
  `docs/foundry/capability-id-map.yaml`, not from the line. Doctor Story 84.6 teaches it to read the companion.
- doctor's `capability_effect.py` reads the last `verified:` line of each capability line's detail (the sub-bullets
  under it) and warns only for a Spec whose status is `shipped`, `realized` or `done`; steward's initiative status is
  `in-progress`.
- scribe's `test_spec_not_behind_memlog.py`: a memlog entry newer than the last change of the requirement lines puts
  the ticket behind, so each batch's entries and lines land in one commit and no memlog entry follows the last line change.

**Batches:** each row below is one commit; the text of each id before and after is in the section after it.

| Batch | Commit | Lines | Findings after (rule: count) |
| --- | --- | --- | --- |
| 1 | `aa62b03e54` | `STEWRD-REQ-1` to `STEWRD-REQ-25`: 25 heading lines | 660 |
| 2 | `162153d1c2` | `STEWRD-REQ-26` to `STEWRD-REQ-41`: 16 heading lines | 644 |
| 3 | `f122401c37` | `STEWRD-REQ-42` to `STEWRD-REQ-60`: 19 lines, `STEWRD-REQ-42` to `STEWRD-REQ-46` restored from the PRD's `### FR-n` sections and `STEWRD-REQ-60` from `#### FR-61` (fold damage) | 625 |
| 4 | `02127b10bb` | `STEWRD-REQ-61` to `STEWRD-REQ-73`: 13 heading lines | 612 |
| 5 | `1dd4b8c1ba` | `STEWRD-CAP-1` to `STEWRD-CAP-25` and their 7 `verified` sub-bullets: the capabilities companion is created | 549 |
| 6 | `077c510548` | `STEWRD-CAP-26` to `STEWRD-CAP-50` and 8 `verified` sub-bullets; the companion joins `companions:` and References | 486 |
| 7 | `de2f2535ea` | `STEWRD-CAP-51` to `STEWRD-CAP-75` | 436 |
| 8 | `cf231c482c` | `STEWRD-CAP-76` to `STEWRD-CAP-100` | 390 |
| 9 | `4573ef39f6` | `STEWRD-CAP-101` to `STEWRD-CAP-125` | 342 |
| 10 | `3121e1bff4` | `STEWRD-CAP-126` to `STEWRD-CAP-150` | 293 |
| 11 | `1566748c3e` | `STEWRD-CAP-151` to `STEWRD-CAP-175` (in ticket order: 151 to 168, 174, 175, 169 to 173) | 243 |
| 12 | `7ff81bc7b0` | `STEWRD-CAP-176` to `STEWRD-CAP-200`; `STEWRD-CAP-199`'s companion paragraph gains the retirement sentence | 193 |
| 13 | `8cc2444372` | `PLTFRM-CAP-1` to `PLTFRM-CAP-6`, `ACCEL-CAP-1`, `UNIFY-CAP-1` to `UNIFY-CAP-18` and their 18 `verified` sub-bullets | 119 |
| 14 | `154fbfe79e` | `UNIFY-CAP-19` to `UNIFY-CAP-21`, `CUTOVR-CAP-1` to `CUTOVR-CAP-15`, `REGEN-CAP-1` to `REGEN-CAP-5`, `CAPBLT-CAP-1` to `CAPBLT-CAP-3` and the last 3 `verified` sub-bullets | 63 |
| 15 | `7eb08ec88d` | the 62 Requirements lines of the seven Epic tickets and `STEWRD-REQ-74` | 0 |
| 16 | `d4b159aab8` | Chain currency: the PRD and the architecture re-stamped to 2026-12-19 with a `## Currency reconciliation — 2026-12-19` section each, and a `- Validation 2026-12-19` line in Epic 166's Notes (the sweep read exit 0 before it); `test_public_contract.py` reads each capability's former text in the companion | 0 |
| 17 | `aa3c2fd382` | `STEWRD-CAP-199`: the amendment sentence leaves the companion paragraph (byte for byte again, `checkcompanion.py` against `1e16303b39`: 251 of 251), the clause names DW-steward-165-9, one correcting decision entry carries the retirement record; the PRD's section follows | 0 |
| 18 | `4f880fd2fe` | separate review round 1 (findings L1 and L2): `STEWRD-CAP-150` and `UNIFY-CAP-10` name every value or invariant their former text lists (`UNIFY-CAP-10`'s three Epic copies follow), and the Epic copy of `STEWRD-CAP-199` is re-rendered from the initiative line | 0 |

**Count at the end:** 0. `spec_lint.py --fail-on-findings` over the 175 files doctor's `spec-lint` source reads for steward
(the 173 at the start plus this Story's file and Story 166.2's) exits 0 (the linter checks 17 of them and skips the done epics), and
`pixi run --frozen -e pyforge-guild spec-lint-check` reports `pyforge-steward: no lint finding in 17 ticket files (158 the linter skips)`. No batch is open.

**What the readers showed after the last batch (read at the Story's last line change):**

- `tickets.py trace` declares the same 325 ids as at `1e16303b39` (a script compares the two JSON outputs: 74 `STEWRD-REQ`, 200 `STEWRD-CAP`,
  21 `UNIFY-CAP`, 15 `CUTOVR-CAP`, 6 `PLTFRM-CAP`, 5 `REGEN-CAP`, 3 `CAPBLT-CAP`, 1 `ACCEL-CAP`), 113 uncovered (the same ids, Story 166.2's).
- `capability-ledger` (doctor source), `capability-effect`, `chain-completeness` and `fr-without-cap` read the capability text from the line, which is
  now one intent clause; the former text, with each capability's `verified` sub-bullets, is in the companion, which those readers do not yet read
  (doctor Story 84.6 teaches them to). They are advisory; `capability-effect` warns for a `verified:` line only on a Spec whose status is
  `shipped`, `realized` or `done`, and steward's initiative is `in-progress`.
- `test_oracle_map.py`, `test_capability_ledger_live.py` and `test_cap_citations.py` read ids, not text, and pass (the suite below).
- Plans touched with no `baseline_revision`: this plan only. No other plan's `status` changed.

**Judgment calls for the lead (each in its own commit or decision entry, so each can be reverted alone):**

1. **`STEWRD-REQ-74` (initiative ticket, line 118, provenance `FR-75`).** The fold wrote it from the PRD sentence "FR-75 is the next free id." (DW-doctor-83-3);
   the PRD defines no FR-75, so there is no definition to restore it from. The decision entry and the clause state the one thing the PRD says of FR-75:
   "The PRD shall hold FR-75 as the next free functional-requirement id." The operator may rule another text or the line's retirement.
2. **`STEWRD-CAP-199` and the planning-freeze check.** The line is one intent clause that says the merge ends the freeze and retires its check (DW-steward-165-9). Its former text moves to the companion byte for byte;
   the first build added a sentence naming the retirement record to the companion paragraph, and the lead's reading of ruling (dm) removed it (batch 17): the record is in the clause and in the decision entry of 2026-12-19 that corrects the first one.
3. **36 `verified` sub-bullets, not 39.** The Requirements section holds 36 indented `- **verified:**` items; the other `verified:` mentions are text inside
   `STEWRD-CAP-195`'s line and one `Always:` Constraint line, which are not sub-bullets and stay.
4. **Epic lines of other stations' capabilities.** Nine lines of the Epic tickets name `CORE-CAP-8`, `CORE-CAP-15`, `SCRIBE-CAP-27`, `SCRIBE-CAP-36`, `MARSHL-CAP-306`,
   `MARSHL-CAP-310`, `MASON-CAP-25`, `DOCTOR-CAP-18` and `DOCTOR-CAP-88`. Each is rewritten here as one clause from its heading and its owning line, the decision on
   steward's memlog; the owning initiatives' own lanes may word them differently.

**Checks, exit codes read from each command on the lane head after the last line change (`4f880fd2fe`, review round 1: `STEWRD-CAP-150`, `UNIFY-CAP-10` and the Epic copy of `STEWRD-CAP-199`; the commits after it move only plans and the Story 166.2 files; the suites were read at `c8127e930f`):**

| Check | Exit |
| --- | --- |
| `uv run --no-cache _bmad/method/scripts/spec_lint.py --fail-on-findings <the 173 files>` | 0 |
| `pixi run --frozen -e pyforge-guild chain-currency-sweep-check -- --project pyforge-steward` | 0 |
| `pixi run --frozen -e pyforge-guild memlog-fidelity-check` | 0 |
| `pixi run --frozen -e pyforge-guild v6-planning-path-check` | 0 |
| `pixi run --frozen -e pyforge-steward pyforge-steward-test` | 0 (2,951 and 33 passed, 4 skipped; re-read at `c8127e930f`) |
| `pixi run --frozen -e pyforge-steward pyforge-steward-live-test` | 0 (2,386 and 75 passed, 4 skipped; re-read at `c8127e930f`). The first run read one red, `test_public_contract.py::test_the_code_side_is_derived_not_empty` (batch 5 to 15 had moved the prose that names each capability's verbs out of the line); fixed in this Story, see the reader below |
| `pixi run --frozen -e pyforge-scribe python -m pytest -q .../test_spec_not_behind_memlog.py` | 0 (26 passed) |
| `pixi run --frozen -e pyforge-guild spec-lint-check` (advisory) | 0, no `pyforge-steward` finding |

The check that reads the companion against the base: `checkcompanion.py` (scratch tool) compares each of the 251 sections with the line it came from at
`1e16303b39` and finds each paragraph byte for byte equal and each `verified` sub-bullet block byte for byte present.

**Text of each id before and after, batch 1:**

- `STEWRD-REQ-1` (initiative ticket, line 45). Before: Host-scoped credential resolution ← STEWRD-CAP-1
  After: `steward keys` shall resolve credentials through one resolver that gates each attachment by the request's destination host. ← STEWRD-CAP-1
- `STEWRD-REQ-2` (initiative ticket, line 46). Before: At-rest secret encryption via `age` ← STEWRD-CAP-1
  After: `steward keys encrypt` and `decrypt` shall wrap the `age` CLI so secrets live encrypted in Git, never as committed plaintext. ← STEWRD-CAP-1
- `STEWRD-REQ-3` (initiative ticket, line 47). Before: Key rotation ← STEWRD-CAP-1
  After: `steward keys rotate` shall generate a new `age` identity, re-encrypt every secret of the old identity and mark the old identity retired. ← STEWRD-CAP-1
- `STEWRD-REQ-4` (initiative ticket, line 48). Before: Credential audit / drift detection ← STEWRD-CAP-1
  After: `steward keys audit --drift` shall scan tracked scripts and config for credential attachments that are not host-scoped, reporting each as a named finding. ← STEWRD-CAP-1
- `STEWRD-REQ-5` (initiative ticket, line 49). Before: Credential inventory ← STEWRD-CAP-1
  After: `steward keys list` shall enumerate known credential identities with scope and last-rotated metadata, never printing a secret value. ← STEWRD-CAP-1
- `STEWRD-REQ-6` (initiative ticket, line 50). Before: Revocation record ← STEWRD-CAP-1
  After: `steward keys revoke` shall mark an identity retired in the inventory and print the manual remediation steps. ← STEWRD-CAP-1
- `STEWRD-REQ-7` (initiative ticket, line 51). Before: Remediation regression test ← STEWRD-CAP-1
  After: Steward's conformance suite shall hold a named, automated regression test that closes the `JFROG_API_KEY` cross-host leak pattern. ← STEWRD-CAP-1
- `STEWRD-REQ-8` (initiative ticket, line 52). Before: Dashboard build ← STEWRD-CAP-2, STEWRD-CAP-168
  After: `steward deploy dashboard --build` shall run the existing `dashboard-gen` pixi task (verb removed by Story 102.3). ← STEWRD-CAP-2, STEWRD-CAP-168
- `STEWRD-REQ-9` (initiative ticket, line 53). Before: Reconciled push ← STEWRD-CAP-2, STEWRD-CAP-168
  After: `steward deploy dashboard` shall build, diff against the committed tree, and commit and push only on a real difference (verb removed by Story 102.3). ← STEWRD-CAP-2, STEWRD-CAP-168
- `STEWRD-REQ-10` (initiative ticket, line 54). Before: Dry-run ← STEWRD-CAP-2, STEWRD-CAP-168
  After: `steward deploy dashboard --dry-run` shall build and diff, printing the diff without committing or pushing (verb removed by Story 102.3). ← STEWRD-CAP-2, STEWRD-CAP-168
- `STEWRD-REQ-11` (initiative ticket, line 55). Before: Deploy status ← STEWRD-CAP-2, STEWRD-CAP-168
  After: `steward deploy status` shall report the last successful dashboard deploy from Git history, with no separate state store (verb removed by Story 102.3). ← STEWRD-CAP-2, STEWRD-CAP-168
- `STEWRD-REQ-12` (initiative ticket, line 56). Before: Environment materialization ← STEWRD-CAP-3
  After: `steward provision --env` shall resolve the name against pixi.toml's environments and run `pixi install`, else list the valid names. ← STEWRD-CAP-3
- `STEWRD-REQ-13` (initiative ticket, line 57). Before: Runner provisioning ← STEWRD-CAP-3
  After: `steward provision --runner bmad-loop` shall wrap `scripts/bmad-loop-worktree` to materialize a loop worktree and its pixi environment in one call. ← STEWRD-CAP-3
- `STEWRD-REQ-14` (initiative ticket, line 58). Before: Environment inventory ← STEWRD-CAP-3
  After: `steward provision --list` shall enumerate every environment in pixi.toml with the features composing it, read-only. ← STEWRD-CAP-3
- `STEWRD-REQ-15` (initiative ticket, line 59). Before: Sync-gate check ← STEWRD-CAP-3
  After: `steward provision --verify` shall wrap the `environment.yaml` and `pixi.toml` sync-gate check and report drift. ← STEWRD-CAP-3
- `STEWRD-REQ-16` (initiative ticket, line 60). Before: Ceiling declaration ← STEWRD-CAP-4
  After: `steward budget set` shall record a machine-readable ceiling, given as `--cap <amount><currency>/<period>`, to a tracked config file. ← STEWRD-CAP-4
- `STEWRD-REQ-17` (initiative ticket, line 61). Before: Ceiling display ← STEWRD-CAP-4
  After: `steward budget show` shall print each declared ceiling in human-readable and `--json` form. ← STEWRD-CAP-4
- `STEWRD-REQ-18` (initiative ticket, line 62). Before: Manual check (honest stub) ← STEWRD-CAP-4
  After: `steward budget check` shall report "no metered spend source configured" instead of fabricating a number or silently passing. ← STEWRD-CAP-4
- `STEWRD-REQ-19` (initiative ticket, line 63). Before: One-command module provisioning ← STEWRD-CAP-18
  After: `steward provision --module` shall materialize a named BMAD module and, for an unknown name, list the valid modules. ← STEWRD-CAP-18
- `STEWRD-REQ-20` (initiative ticket, line 64). Before: Module discovery ← STEWRD-CAP-19
  After: `steward provision --list-modules` shall enumerate the supported modules with installed state derived from the filesystem. ← STEWRD-CAP-19
- `STEWRD-REQ-21` (initiative ticket, line 65). Before: Partial state is named, never silent ← STEWRD-CAP-20
  After: Steward shall report an installer that exits non-zero, or leaves its module unimportable, as a named failure, never as provisioned. ← STEWRD-CAP-20
- `STEWRD-REQ-22` (initiative ticket, line 66). Before: One build, whole Guild ← STEWRD-CAP-127
  After: A single `Containerfile` shall produce one image carrying all eight station CLIs, each answering `--version` inside the container. ← STEWRD-CAP-127
- `STEWRD-REQ-23` (initiative ticket, line 67). Before: The image ships the repo at a fixed short path ← STEWRD-CAP-128
  After: The image shall ship the repo checkout at a fixed, documented path short enough to avoid the `pixi-build-python` path-length panic. ← STEWRD-CAP-128
- `STEWRD-REQ-24` (initiative ticket, line 68). Before: Credentials never enter image layers ← STEWRD-CAP-129
  After: The image build shall keep every credential out of every layer, asserted by a build-time scan; credentials arrive at run time only. ← STEWRD-CAP-129
- `STEWRD-REQ-25` (initiative ticket, line 69). Before: State outlives the container ← STEWRD-CAP-130
  After: The container shall resolve loop homes, the Tier-3 store and mutable runtime caches to mounted volumes, so a restart loses no durable state. ← STEWRD-CAP-130

**Text of each id before and after, batch 2:**

- `STEWRD-REQ-26` (initiative ticket, line 70). Before: The image proves itself at build time ← STEWRD-CAP-131
  After: The image build shall run a smoke gate that fails the build when any station CLI is missing, unimportable or over its start-up budget. ← STEWRD-CAP-131
- `STEWRD-REQ-27` (initiative ticket, line 71). Before: Bidirectional propagation ← STEWRD-CAP-57
  After: Steward shall propagate a status, assignee or link change on either board to the other with no human action on the receiving side. ← STEWRD-CAP-57
- `STEWRD-REQ-28` (initiative ticket, line 72). Before: Zero-loop guarantee ← STEWRD-CAP-58
  After: The board bridge shall produce exactly one propagation for N round-trips of one human change, demonstrated by test. ← STEWRD-CAP-58
- `STEWRD-REQ-29` (initiative ticket, line 73). Before: Idempotent update processing ← STEWRD-CAP-59
  After: The board bridge shall leave both systems byte-identical when it delivers an identical payload twice, as when it delivers it once. ← STEWRD-CAP-59
- `STEWRD-REQ-30` (initiative ticket, line 74). Before: Fail loud, fail alone ← STEWRD-CAP-60
  After: The board bridge shall emit a named, greppable error for an item missing its cross-system link and continue the batch for every other item. ← STEWRD-CAP-60
- `STEWRD-REQ-31` (initiative ticket, line 75). Before: Explicit status-vocabulary translation ← STEWRD-CAP-61
  After: The board bridge shall pass every status crossing the boundary through a reviewable mapping and fail loudly on an unmapped value. ← STEWRD-CAP-61
- `STEWRD-REQ-32` (initiative ticket, line 76). Before: The preflight answers in under a minute ← STEWRD-CAP-159
  After: `pr-preflight` shall run the lanes CI's own rules select for the branch's diff and answer in under a minute. ← STEWRD-CAP-159
- `STEWRD-REQ-33` (initiative ticket, line 77). Before: Mason's five-tier skill cell requires its station skill and conda-forge-expert ← STEWRD-CAP-160
  After: The five-tier check shall count Mason's `skill` cell present only when both `pyforge-mason` and `conda-forge-expert` hold a `SKILL.md`. ← STEWRD-CAP-160
- `STEWRD-REQ-34` (initiative ticket, line 78). Before: The Guild environment answers `pyforge mason` ← STEWRD-CAP-161
  After: The `pyforge-guild` environment shall install `pyforge-mason`, so `pyforge mason` resolves and `mason` is on `PATH` there. ← STEWRD-CAP-161
- `STEWRD-REQ-35` (initiative ticket, line 79). Before: `steward session check` reads `marshal seed check`'s envelope, whatever its exit code ← STEWRD-CAP-162
  After: `steward session check` shall read the kit at `result.kit` of `marshal seed check`'s envelope, whatever its exit code. ← STEWRD-CAP-162
- `STEWRD-REQ-36` (initiative ticket, line 80). Before: The object-storage seam gets its first consumer — a station streams bytes in and out by sha256 key ← STEWRD-CAP-163
  After: A station shall store and read large bytes through one streaming, content-addressed contract over the platform's object store, never through PostgreSQL. ← STEWRD-CAP-163
- `STEWRD-REQ-37` (initiative ticket, line 81). Before: `steward keys` learns the GitHub Enterprise host — a read identity for the fleet scan, a PR-draft identity only for an approved proposal ← STEWRD-CAP-164
  After: `steward keys` shall issue a GitHub Enterprise read identity for the fleet scan and a PR-draft identity only for an approved proposal. ← STEWRD-CAP-164
- `STEWRD-REQ-38` (initiative ticket, line 82). Before: The protected refs are declared once, the live rulesets are proven to match, and no session deletes what would orphan commits ← STEWRD-CAP-165
  After: Steward shall declare the protected refs once, prove the live rulesets match them, and let no session delete what would orphan commits. ← STEWRD-CAP-165
- `STEWRD-REQ-39` (initiative ticket, line 83). Before: Every CI surface the operator can pause is declared once, switched by one convention, visible in one place and judged ← STEWRD-CAP-166
  After: Steward shall declare each CI surface the operator can pause once, switch it by one convention, show it in one place and judge it. ← STEWRD-CAP-166
- `STEWRD-REQ-40` (initiative ticket, line 84). Before: The estate's library and BMAD pins move on one policy-driven, measured, repeatable path ← STEWRD-CAP-167
  After: Steward shall move the estate's library and BMAD pins on one policy-driven, measured, repeatable path. ← STEWRD-CAP-167
- `STEWRD-REQ-41` (initiative ticket, line 85). Before: The Pages deploy workflow is steward's duct ← STEWRD-CAP-168
  After: Steward shall own `.github/workflows/pages.yml` as the one Pages workflow and the one `deploy-pages` caller, leaving the content to herald. ← STEWRD-CAP-168

**Text of each id before and after, batch 3:**

- `STEWRD-REQ-42` (initiative ticket, line 86). Before: (← STEWRD-CAP-169)
  After: Steward shall run the reset marketplace as a product where jobs find, install, create and publish BMAD skills, modules and agents. ← STEWRD-CAP-169
- `STEWRD-REQ-43` (initiative ticket, line 87). Before: (← STEWRD-CAP-170)
  After: Steward shall give `@mason/environment`, `@mason/package` and `@warden/scan` portable folders under `docs/foundry/marketplace/skills/`, each with `steps.md` and no `pixi run -e`. ← STEWRD-CAP-170
- `STEWRD-REQ-44` (initiative ticket, line 88). Before: (← STEWRD-CAP-171)
  After: `docs/foundry/marketplace/index.yaml` shall use schema `pyforge.bmad-marketplace/v1` and stay compatible with `registry/estate.yaml`, each skill folder holding a `listing.yaml`. ← STEWRD-CAP-171
- `STEWRD-REQ-45` (initiative ticket, line 89). Before: (← STEWRD-CAP-172)
  After: `bmp`, which is no steward duty, shall find and install skills through the shared catalog engine, copying each into `.agents/skills/` and `.claude/skills/`. ← STEWRD-CAP-172
- `STEWRD-REQ-46` (initiative ticket, line 90). Before: (← STEWRD-CAP-173)
  After: Contribution shall have two lanes: instructions-only, a skill with no package, and code-backed, which names a package. ← STEWRD-CAP-173
- `STEWRD-REQ-47` (initiative ticket, line 91). Before: The Platform CI test job's time budget covers what it does on a slow runner, and it installs only what its runner image lacks ← STEWRD-CAP-174
  After: The Platform CI `test` job shall budget its time for a slow runner and install only what its runner image lacks. ← STEWRD-CAP-174
- `STEWRD-REQ-48` (initiative ticket, line 92). Before: The preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves ← STEWRD-CAP-175
  After: The preflight and a PR's CI shall answer within a measured budget, running each station suite once as its package-local and live-tree halves. ← STEWRD-CAP-175
- `STEWRD-REQ-49` (initiative ticket, line 93). Before: An NKP cluster is brought up, torn down and reported from one tracked config through `steward deploy nic` ← STEWRD-CAP-176
  After: `steward deploy nic` shall bring an NKP cluster up, tear it down and report on it from one tracked config. ← STEWRD-CAP-176
- `STEWRD-REQ-50` (initiative ticket, line 94). Before: nebi-pack, then the data-science pack, install from the same config as ArgoCD Applications ← STEWRD-CAP-177
  After: `steward deploy nic` shall install nebi-pack, then the data-science pack, from the same config as ArgoCD Applications. ← STEWRD-CAP-177
- `STEWRD-REQ-51` (initiative ticket, line 95). Before: The GitOps source is NIC's local directory on kind, or the monorepo on a branch only `nic`'s deploy key writes ← STEWRD-CAP-178
  After: The GitOps source shall be NIC's local directory on kind, or the monorepo on a branch only `nic`'s deploy key writes. ← STEWRD-CAP-178
- `STEWRD-REQ-52` (initiative ticket, line 96). Before: The steward public contract is one companion, and a meta-test fails when the code has more ← STEWRD-CAP-179
  After: A meta-test shall fail when steward's code exposes more than the one companion that holds its public contract. ← STEWRD-CAP-179
- `STEWRD-REQ-53` (initiative ticket, line 97). Before: `steward restore --drill` and `steward revoke --sub` drive the host's own commands and own the exit code ← STEWRD-CAP-180
  After: `steward restore --drill` and `steward revoke --sub` shall drive the host's own commands and own the exit code. ← STEWRD-CAP-180
- `STEWRD-REQ-54` (initiative ticket, line 98). Before: Every steward capability names its source modules and the tests that prove it, and every test names a capability ← STEWRD-CAP-181
  After: `oracle-map.md` shall name, for every steward capability, its source modules and proving tests, and for every test module a capability or a reason. ← STEWRD-CAP-181
- `STEWRD-REQ-55` (initiative ticket, line 99). Before: One steward module names this root's layout and repository, and a test holds the rest of the source to it ← STEWRD-CAP-182
  After: A test shall hold steward's source to one module, `root_layout.py`, that names this root's packages directory and repository identity. ← STEWRD-CAP-182
- `STEWRD-REQ-56` (initiative ticket, line 100). Before: One read-only verb says whether this machine can do desktop, container or pod work, from a tracked list of checks ← STEWRD-CAP-183
  After: `steward init` shall say, read-only, whether this machine can do desktop, container or pod work, from a tracked list of checks. ← STEWRD-CAP-183
- `STEWRD-REQ-57` (initiative ticket, line 101). Before: One declaration names every exit-code domain, and each verdict module reads it ← STEWRD-CAP-184
  After: Each verdict module shall read one machine-readable declaration that names every exit-code domain. ← STEWRD-CAP-184
- `STEWRD-REQ-58` (initiative ticket, line 102). Before: Every station verb that prints JSON accepts both spellings ← STEWRD-CAP-185
  After: Every station verb that prints JSON shall accept both `--json` and `--format json` and give the same result. ← STEWRD-CAP-185
- `STEWRD-REQ-59` (initiative ticket, line 103). Before: A fixed row's test is proved to fail without its fix ← STEWRD-CAP-186
  After: `steward preflight prove-row` shall prove a fixed row's test fails without its fix by reverting the fix's hunks in a scratch worktree. ← STEWRD-CAP-186
- `STEWRD-REQ-60` (initiative ticket, line 104). Before: stays the next free id.
  After: Steward shall keep every workflow, pixi task, script, tracked config and code path off the `local-recipes` environment. ← STEWRD-CAP-187

**Text of each id before and after, batch 4:**

- `STEWRD-REQ-61` (initiative ticket, line 105). Before: The recipe factory runs in one slim environment, `cfe` ← STEWRD-CAP-188
  After: The recipe factory shall run the conda-forge-expert scripts, recipe builds and recipe MCP server in `cfe`, one slim environment. ← STEWRD-CAP-188
- `STEWRD-REQ-62` (initiative ticket, line 106). Before: The environments that can share a solve do, and none of them drifts ← STEWRD-CAP-189
  After: Steward shall solve every environment that can share a solve in one group, with each shared library at one version and build. ← STEWRD-CAP-189
- `STEWRD-REQ-63` (initiative ticket, line 107). Before: A recipe build finds the conda-forge pinning in the environment that runs it ← STEWRD-CAP-190
  After: A recipe build shall find the conda-forge pinning overlay in the prefix of the environment that runs it. ← STEWRD-CAP-190
- `STEWRD-REQ-64` (initiative ticket, line 108). Before: The installed BMAD skills are what a tracked lock says ← STEWRD-CAP-191
  After: A tracked lock shall name every installed BMAD skill, its source and its ref, the Skills CLI installing exactly that set. ← STEWRD-CAP-191
- `STEWRD-REQ-65` (initiative ticket, line 109). Before: v7 setup's answers, the cleaned `_bmad/` and every override are the estate's on purpose ← STEWRD-CAP-192
  After: Steward shall take v7 setup's five answers, the cleaned `_bmad/` and every override from tracked files, so running setup again yields the same `_bmad/`. ← STEWRD-CAP-192
- `STEWRD-REQ-66` (initiative ticket, line 110). Before: Skill Forge runs beside v7, and a station skill still validates ← STEWRD-CAP-193
  After: Skill Forge shall keep its module tree and sixteen skills equal to the pinned conda package beside v7, so each station skill still validates. ← STEWRD-CAP-193
- `STEWRD-REQ-67` (initiative ticket, line 111). Before: The planning store is one tracked program tree, converted by a tracked script ← STEWRD-CAP-194
  After: Steward shall keep every station's plan and status in one tracked program tree, `_bmad-output/program-pyforge/`, converted by a tracked script. ← STEWRD-CAP-194
- `STEWRD-REQ-68` (initiative ticket, line 112). Before: Every capability keeps an id that resolves, through the fold ← STEWRD-CAP-195
  After: Every capability shall keep an id, its Spec's prefix and number, that resolves in every form the estate cited it by before the move. ← STEWRD-CAP-195
- `STEWRD-REQ-69` (initiative ticket, line 113). Before: A BMAD move on v7 is a change of pinned refs, judged before and after ← STEWRD-CAP-196
  After: A BMAD move on v7 shall be one reviewed change of the module set's pinned refs, judged before and after it lands. ← STEWRD-CAP-196
- `STEWRD-REQ-70` (initiative ticket, line 114). Before: Nothing tracked names a v6 planning path outside dated records ← STEWRD-CAP-197
  After: No tracked workflow, task, script, config, test, skill or persona file shall name a v6 planning path outside dated records. ← STEWRD-CAP-197
- `STEWRD-REQ-71` (initiative ticket, line 115). Before: The Frames, the foundry seed and the capability ledger name what the v7 store holds ← STEWRD-CAP-198
  After: The Frames, the foundry seed and the capability ledger shall name what the v7 store holds, every pointer resolving after the move. ← STEWRD-CAP-198
- `STEWRD-REQ-72` (initiative ticket, line 116). Before: The cutover has an order, and the way back is run before it is needed ← STEWRD-CAP-199
  After: Steward shall give the cutover one tracked runbook that orders the merge and runs the way back before it is needed. ← STEWRD-CAP-199
- `STEWRD-REQ-73` (initiative ticket, line 117). Before: Converted history is rewritten until it passes v7's rules ← STEWRD-CAP-200
  After: Steward shall rewrite converted history until every converted plan, entry and requirement line passes v7's own rules, clearing no finding by baseline. ← STEWRD-CAP-200

**Text of each id before and after, batch 5:**

- `STEWRD-CAP-1` (initiative ticket, line 119). Before: An operator can issue, scope, rotate, audit, inventory, and record revocation of credentials through one CLI (`steward keys`), with the historical `JFROG_API_KEY` cross-host leak pattern ... (141 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-1)
  After: `steward keys` shall let an operator issue, scope, rotate, audit, inventory and revoke credentials, with the `JFROG_API_KEY` leak closed by a named regression test.
- `STEWRD-CAP-2` (initiative ticket, line 120). Before: An operator could build and publish the Pages dashboard through one reconciled command (`steward deploy dashboard`) instead of hand-running `dashboard-gen` + `git push`. Story 102.3 ... (134 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-2)
  After: `steward pages build|deploy|status` shall let an operator build and publish the Pages dashboard through one reconciled command (replaces `steward deploy dashboard`, removed by Story 102.3).
- `STEWRD-CAP-3` (initiative ticket, line 121). Before: An operator or an unattended bmad-loop session can materialize any named pixi environment or a bmad-loop runner+environment together, list what exists, and verify the `environment.yaml` ... (114 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-3)
  After: `steward provision` shall let an operator or an unattended bmad-loop session materialize and list any named pixi environment or runner and verify the `environment.yaml` sync gate.
- `STEWRD-CAP-4` (initiative ticket, line 122). Before: An operator can declare and query a machine-readable resource ceiling and get an honest signal about spend rather than a fabricated number. Success: `budget set ... (113 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-4)
  After: `steward budget` shall let an operator declare and query a machine-readable resource ceiling and get an honest spend signal, never a fabricated number.
- `STEWRD-CAP-5` (initiative ticket, line 123). Before: A pixi feature + environment `pyforge-guild` carries the current state of PyForge — `pyforge-core`, `pyforge-doctor` (with its warden / testing-kit seam), `pyforge-marshal`, `pyforge-steward`, plus `pyyaml`, ... (455 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-5)
  After: The `pyforge-guild` environment shall carry the current state of PyForge and the token-economy kit that Marshal detects at runtime.
- `STEWRD-CAP-6` (initiative ticket, line 124). Before: (a) the nine Frames drop the invented version token — bare `type: frame` (draft §6.2.1, 09-14: a document written to the draft omits the token ... (229 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-6)
  After: The nine Frames shall carry a bare `type: frame`, and `upstream-pin.yaml` names the upstream head SHAs conformed to, re-pinned only with a memlog line.
- `STEWRD-CAP-7` (initiative ticket, line 125). Before: `eval-quality` installs the suite's way as a `bmad-suite` member (recipe, manifest line, pixi pin, channel) so every fleet consumer gets the tagged binary that has ... (115 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-7)
  After: `eval-quality` shall install the suite's way as a `bmad-suite` member, so every fleet consumer gets the tagged binary that has `score`.
  `verified` sub-bullet under `STEWRD-CAP-7` (86 words, starting: **verified:** 2026-09-11 (that day's reading; the floor has since moved to `>=4.3.0`, ...): moves byte for byte to `capabilities-pyforge-steward.md` § STEWRD-CAP-7, after the former-text paragraph.
- `STEWRD-CAP-8` (initiative ticket, line 127). Before: one Behavioral Evaluation Contract, run twin-arm (clean vs one planted `file:line` defect) against the `edge-case-hunter` review layer bmad-loop relies on, yields a catch rate the ... (113 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-8)
  After: One Behavioral Evaluation Contract, run twin-arm against the `edge-case-hunter` review layer, shall yield a catch rate the fleet can read.
  `verified` sub-bullet under `STEWRD-CAP-8` (117 words, starting: **verified:** 2026-09-11 — `eval-quality-smoke` (`evals/review-catches-planted-defect/driver.py`) and `test_driver.py` (8/8) both pass; found and ...): moves byte for byte to `capabilities-pyforge-steward.md` § STEWRD-CAP-8, after the former-text paragraph.
- `STEWRD-CAP-9` (initiative ticket, line 129). Before: given the module set and a target ref, read the moved rows' records from a checkout of their one repository at that ref and report ... (154 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-9)
  After: The BMAD pre-flight shall report, for a target ref, each retired skill, untaken override key, unanswered setup question and offered migration, writing nothing.
- `STEWRD-CAP-10` (initiative ticket, line 130). Before: drive the Skills CLI the locked `bmad-method` package carries non-interactively, in one of three forms (the add form at the pinned refs, the frozen restore ... (121 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-10)
  After: The BMAD apply shall drive the Skills CLI non-interactively on a review branch, never overwriting `_bmad/custom/**` and leaving the diff uncommitted.
- `STEWRD-CAP-11` (initiative ticket, line 131). Before: after apply, detect clobbered repo-custom surfaces — `resolve_config.py`'s multi-project layers 5/6 is the named recurring case, clobbered in BOTH manual upgrades — and re-apply or ... (157 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-11)
  After: After apply, the BMAD upgrade shall detect clobbered repo-custom surfaces, and on v7 fail by name instead of re-applying.
- `STEWRD-CAP-12` (initiative ticket, line 132). Before: enumerate every pin site the release moves — root `pixi.toml` floors, marshal's pyproject + package `pixi.toml` + `HARNESS_VERSION_RANGE_TEXT` + seed manifest/drift-test map, loop-home hook relays, ... (59 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-12)
  After: The BMAD upgrade shall enumerate every pin site a release moves and report each as moved or not.
- `STEWRD-CAP-13` (initiative ticket, line 133). Before: run the repo's own gates (bmad-drift-check integrity, CFE skill meta-tests, and for each loop home marshal lists, the `bmad-loop init` relay refresh followed by marshal's ... (84 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-13)
  After: The BMAD upgrade shall run the repo's own gates, asking the station that owns the loop homes, and report one verdict.
- `STEWRD-CAP-14` (initiative ticket, line 134). Before: the apply drives the Skills CLI on purpose, not by luck — the copy inside the locked `bmad-method` package, run by `node` with stdin closed, ... (140 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-14)
  After: The BMAD apply shall drive the locked Skills CLI deliberately and refuse a run whose installs changed nothing.
- `STEWRD-CAP-15` (initiative ticket, line 135). Before: Skill Forge, the one custom module, sits outside the lock (operator ruling 2026-12-07 (y); STEWRD-CAP-193) and is named by steward's own table, not a manifest; ... (168 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-15)
  After: The BMAD apply shall treat Skill Forge as a custom module outside the lock, keeping its bytes and laying its skill folders under `.agents/skills/`.
- `STEWRD-CAP-16` (initiative ticket, line 136). Before: before apply, every installer-owned file is compared against the cached package of the installed version and the customized ones are listed in the STEWRD-CAP-1 report ... (140 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-16)
  After: Before apply, the BMAD upgrade shall list customized installer-owned files, and after apply re-apply each by three-way merge, flagging conflicts.
- `STEWRD-CAP-17` (initiative ticket, line 137). Before: the apply can retire every deprecation shim on purpose — `--no-shims` on the installer argv after `--modules`, the pre-flight names each shim to retire (21 ... (264 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-17)
  After: The BMAD apply shall retire every deprecation shim on purpose through `--no-shims`, the pre-flight naming each shim.
- `STEWRD-CAP-18` (initiative ticket, line 138). Before: `steward provision --module <name>` drives the named module's own non-interactive install path (BMB's `bmad-bmb-setup` config-merge scripts; a headless driver for Skill Forge's TTY-only `Installer`) as ... (88 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-18)
  After: `steward provision --module` shall drive the named module's own non-interactive install path as a thin subprocess wrap, never reimplementing it.
- `STEWRD-CAP-19` (initiative ticket, line 139). Before: `provision --list` (Story 3.3) is extended — or a sibling read verb added — so the operator sees which BMAD modules are installed vs merely ... (51 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-19)
  After: A steward read verb shall show an operator which BMAD modules are installed and which are merely available, honoring `--json` on success and error.
- `STEWRD-CAP-20` (initiative ticket, line 140). Before: every `--module` failure path follows `_run_runner`'s template — anything already created when a later step fails (files landed, config half-merged) is named explicitly in the ... (50 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-20)
  After: Every `--module` failure path shall name anything already created in the `DutyResult` and relay the wrapped installer's own stderr to the operator.
- `STEWRD-CAP-21` (initiative ticket, line 141). Before: one command reports, for each active suite package (six since the move to BMAD v7, steward Story 164.6; 13 before): upstream latest (npm AND GitHub, ... (101 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-21)
  After: One command shall report, for each active suite package, its upstream, recipe, channel and installed versions and wired state, naming drift per stage.
  `verified` sub-bullet under `STEWRD-CAP-21` (49 words, starting: **verified:** 2026-09-11 — `steward suite pipeline-truth --json` live: 13/13 packages reported, all ...): moves byte for byte to `capabilities-pyforge-steward.md` § STEWRD-CAP-21, after the former-text paragraph.
- `STEWRD-CAP-22` (initiative ticket, line 143). Before: one command takes a stale package through autotick (tag-mode, or a new HEAD-advance mode for the six commit-pinned dev recipes) → build → test → ... (62 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-22)
  After: One command shall take a stale package through autotick, build, test, publish and listing verification, landing as a reviewable PR, never auto-merged.
  `verified` sub-bullet under `STEWRD-CAP-22` (64 words, starting: **verified:** 2026-09-11 — `steward suite advance --help` confirms the chain (autotick tag|head ...): moves byte for byte to `capabilities-pyforge-steward.md` § STEWRD-CAP-22, after the former-text paragraph.
- `STEWRD-CAP-23` (initiative ticket, line 145). Before: `steward provision --module` grows `_SUPPORTED_MODULES` from `{bmb}` to `{bmb, tea, cis, utility-skills, manticore}` — each addition manifest-recorded, skill-name-collision-checked, retired-ID guard + integrity meta tests green, ... (82 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-23)
  After: `steward provision --module` shall support `bmb`, `tea`, `cis`, `utility-skills` and `manticore`, each addition manifest-recorded and skill-name-collision-checked.
  `verified` sub-bullet under `STEWRD-CAP-23` (38 words, starting: **verified:** 2026-09-11 — `steward provision --module` live at `provision.py`, confirmed supporting exactly ...): moves byte for byte to `capabilities-pyforge-steward.md` § STEWRD-CAP-23, after the former-text paragraph.
- `STEWRD-CAP-24` (initiative ticket, line 147). Before: the per-package install matrix (pixi command + native command with upstream citation + hazard flags, recounted 2026-09-05: npm-invisible ×6, npm-stale-GitHub-canonical ×3, name-collisions ×3, G109 renumber ... (73 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-24)
  After: The upgrade verification gate shall spot-check one native install path per class against a tracked per-package install matrix, `install-matrix.md`.
  `verified` sub-bullet under `STEWRD-CAP-24` (62 words, starting: **verified:** 2026-09-11 — `install-matrix.md` (71 lines) exists, cites upstream READMEs per package, ...): moves byte for byte to `capabilities-pyforge-steward.md` § STEWRD-CAP-24, after the former-text paragraph.
- `STEWRD-CAP-25` (initiative ticket, line 149). Before: channel-vs-recipe and recipe-vs-upstream join doctor's suite-drift surfaces (fail-open, warn-only), and the GitHub-releases fallback (doctor DW-14-1-1) unblinds the 7 npm-invisible packages. Success: a fixture of the ... (55 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-25)
  After: Doctor's suite-drift surfaces shall show channel-versus-recipe and recipe-versus-upstream drift, the GitHub-releases fallback unblinding the 7 npm-invisible packages.
  `verified` sub-bullet under `STEWRD-CAP-25` (26 words, starting: **verified:** 2026-09-11 — `test_sources_bmad_method.py` 157/157 pass, including `test_the_6_3_0_relic_fixture_fires_channel_drift_warn` (exact success-clause match) and ...): moves byte for byte to `capabilities-pyforge-steward.md` § STEWRD-CAP-25, after the former-text paragraph.

**Text of each id before and after, batch 6:**

- `STEWRD-CAP-26` (initiative ticket, line 144). Before: one conda metapackage (`bmad-suite`) plus canonical manifest install every active channel product (six since the move to BMAD v7, steward Story 164.6; 13 before) at ... (70 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-26)
  After: One `bmad-suite` conda metapackage and canonical manifest shall install every active channel product at upstream-aligned pins.
  `verified` sub-bullet under `STEWRD-CAP-26` (71 words, starting: **verified:** 2026-09-11 — this session's own PR #1205 exercised the full chain ...): moves byte for byte to `capabilities-pyforge-steward.md` § STEWRD-CAP-26, after the former-text paragraph.
- `STEWRD-CAP-27` (initiative ticket, line 146). Before: one tracked companion tells the operator, for each of the six non-module pieces, the pixi path, the native wire (cited from the upstream README / ... (58 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-27)
  After: One tracked companion shall tell the operator, per non-module piece, its pixi path, native wire and steward verb, discoverable from `steward provision --help`.
  `verified` sub-bullet under `STEWRD-CAP-27` (26 words, starting: **verified:** 2026-09-11 — `install-class-playbook.md` exists (84 lines), cites `install-matrix.md` and `steward provision ...): moves byte for byte to `capabilities-pyforge-steward.md` § STEWRD-CAP-27, after the former-text paragraph.
- `STEWRD-CAP-28` (initiative ticket, line 148). Before: the pipeline-truth report's `wired-or-not` column uses per-class predicates (installer tree / runner home / plugin enabled / VS Code extension / scaffold N/A), not a ... (50 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-28)
  After: The pipeline-truth report's `wired-or-not` column shall use per-class predicates, not a boolean only `--module` targets can satisfy.
  `verified` sub-bullet under `STEWRD-CAP-28` (50 words, starting: **verified:** 2026-09-11 — live `pipeline-truth --json`: all six non-module classes report distinct ...): moves byte for byte to `capabilities-pyforge-steward.md` § STEWRD-CAP-28, after the former-text paragraph.
- `STEWRD-CAP-29` (initiative ticket, line 150). Before: a fresh clone can reach "method core installed, loop runner provisionable via `--runner`, skf skills present via its own installer, labs plugin path documented, dashboard ... (56 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-29)
  After: A fresh clone shall reach method core installed, loop runner provisionable, skf skills present and dashboard install runnable without hand-driving npm `Installer` classes.
  `verified` sub-bullet under `STEWRD-CAP-29` (36 words, starting: **verified:** 2026-09-11 — live `steward provision --prove-class-path --json`: all six classes report ...): moves byte for byte to `capabilities-pyforge-steward.md` § STEWRD-CAP-29, after the former-text paragraph.
- `STEWRD-CAP-30` (initiative ticket, line 152). Before: every suite member has a recorded verdict (wield | skip), wielding station, provisioning path, hazards and status in `adoption-register.md`; a member's wiring changes only by ... (54 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-30)
  After: `adoption-register.md` shall record, for every suite member, a verdict, wielding station, provisioning path, hazards and status, wiring changing only through its row.
- `STEWRD-CAP-31` (initiative ticket, line 153). Before: `steward provision --module utility-skills | tea | bmb` (and a CIS re-provision) place each module's skills in `.agents/skills/`, linked from `.claude/skills/` and `.devin/skills/` (STEWRD-CAP-191; steward ... (63 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-31)
  After: `steward provision --module` shall place each module's skills in `.agents/skills/`, linked from `.claude/skills/` and `.devin/skills/`, with manifest sections, never by hand copy.
- `STEWRD-CAP-32` (initiative ticket, line 154). Before: each adopted skill has exactly one wielding station, recorded in that station's persona skill (the one durable home); AGENTS.md carries one pointer line to the ... (61 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-32)
  After: Each adopted skill shall have exactly one wielding station, recorded in that station's persona skill, with one pointer line to the register in `AGENTS.md`.
- `STEWRD-CAP-33` (initiative ticket, line 155). Before: TEA's `bmad-testarch-*` workflows produce every station's `planning-artifacts/test-architecture.md`; `tea-test-review` runs as a Marshal review lens and a Warden advisory finding; the repo generator, its two meta-tests ... (71 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-33)
  After: TEA's `bmad-testarch-*` workflows shall produce every station's `test-architecture.md`, `tea-test-review` running as a Marshal review lens and a Warden advisory finding.
- `STEWRD-CAP-34` (initiative ticket, line 156). Before: Herald renders a station video from a deck's speaker notes through manticore installed in a dedicated studio root outside this repo's `_bmad/`. Success: the studio ... (49 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-34)
  After: Herald shall render a station video from a deck's speaker notes through manticore installed in a dedicated studio root outside `_bmad/`.
- `STEWRD-CAP-35` (initiative ticket, line 157). Before: exactly the consented skills — `mcp-builder` (Atlas), `slides-generator` (Herald), `multi-repo-git-ops` (Marshal), `release-please` (Steward) — are installed by name. Success: each has a register row and ... (44 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-35)
  After: The estate shall install exactly the consented skills `mcp-builder` (Atlas), `slides-generator` (Herald), `multi-repo-git-ops` (Marshal) and `release-please` (Steward), by name.
- `STEWRD-CAP-36` (initiative ticket, line 158). Before: the designed twin-run contract measures the `edge-case-hunter` reviewer against a planted `file:line` defect under a per-trial budget ceiling. Success: `eval-quality-smoke`, `eval-quality-review-twin-run`, `eval-quality-review-replay` exist as pixi ... (47 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-36)
  After: The designed twin-run contract shall measure the `edge-case-hunter` reviewer against a planted `file:line` defect under a per-trial budget ceiling.
- `STEWRD-CAP-37` (initiative ticket, line 159). Before: every BMAD-METHOD release goes detect → apply → align → refresh → flip through `release-cadence.md` with named owners; the `@next` prerelease is its optional rehearsal. ... (83 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-37)
  After: Every BMAD-METHOD release shall go detect, apply, align, refresh and flip through `release-cadence.md` with named owners, `@next` being its optional rehearsal.
- `STEWRD-CAP-38` (initiative ticket, line 160). Before: every prerequisite the cutover assumes about `_bmad/`, `.claude/skills/`, `_bmad-output/` and the loop homes is listed with an owner in `archive/_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-bmad-suite-lifecycle/cutover-readiness.md`; untracked gaps are relayed to ... (60 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-38)
  After: `cutover-readiness.md` shall list, with an owner, every prerequisite the cutover assumes about `_bmad/`, `.claude/skills/`, `_bmad-output/` and the loop homes, relaying untracked gaps by memlog.
- `STEWRD-CAP-39` (initiative ticket, line 161). Before: the 21 deprecated shims are gone and every live caller is glossed to the live skill id before the foundry opens. Success: callers are glossed ... (136 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-39)
  After: The estate shall retire the 21 deprecated shims and gloss every live caller to the live skill id before the foundry opens.
- `STEWRD-CAP-40` (initiative ticket, line 162). Before: tracked `recipes/bmad-suite/suite-members.yaml` lists every channel product by conda name (6 active since the move to BMAD v7, steward Story 164.6; 13 before; plus the deprecated ... (90 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-40)
  After: `recipes/bmad-suite/suite-members.yaml` shall list every channel product by conda name, marking `deprecated: true` the packages removed from SelfExplainML.
  `verified` sub-bullet under `STEWRD-CAP-40` (24 words, starting: **verified:** 2026-09-11 — `bmad_method.py:372` (`_SUITE_MANIFEST_REL`) and `:411` (`_manifest_suite_members`) read `recipes/bmad-suite/suite-members.yaml` directly; live ...): moves byte for byte to `capabilities-pyforge-steward.md` § STEWRD-CAP-40, after the former-text paragraph.
- `STEWRD-CAP-41` (initiative ticket, line 164). Before: `recipes/bmad-suite/recipe.yaml` is a `noarch: generic` metapackage whose `requirements.run` pins each active manifest member at `>=` the resolved upstream version (exact `==` optional for lock-step refresh ... (73 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-41)
  After: `recipes/bmad-suite/recipe.yaml` shall be a `noarch: generic` metapackage whose `requirements.run` pins each active manifest member at `>=` the resolved upstream version.
  `verified` sub-bullet under `STEWRD-CAP-41` (33 words, starting: **verified:** 2026-09-11 — this session's own PR #1205: `recipe-build recipes/bmad-suite` built `bmad-suite-2026.9.11` ...): moves byte for byte to `capabilities-pyforge-steward.md` § STEWRD-CAP-41, after the former-text paragraph.
- `STEWRD-CAP-42` (initiative ticket, line 166). Before: one command (steward duty or CFE script) resolves upstream latest per member using registry class from each member's `recipes/<name>/recipe.yaml`, rewrites the metapackage pin block + ... (59 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-42)
  After: One command shall resolve each member's upstream latest by registry class, rewrite the metapackage pin block and version stamp and print a diff summary.
  `verified` sub-bullet under `STEWRD-CAP-42` (34 words, starting: **verified:** 2026-09-11 — this session's own `generate-bmad-suite --dry-run` resolved live upstream per ...): moves byte for byte to `capabilities-pyforge-steward.md` § STEWRD-CAP-42, after the former-text paragraph.
- `STEWRD-CAP-43` (initiative ticket, line 168). Before: publish `bmad-suite` to SelfExplainML; add optional `feature.bmad-suite-full` in `pixi.toml` that depends on `bmad-suite` instead of enumerating members. Success: `pixi install -e bmad-suite-full`, the environment that composes the feature, resolves the bundle (amended 2026-12-03, Epic 159); documented in install-matrix.
  After: The estate shall publish `bmad-suite` to SelfExplainML and add an optional `feature.bmad-suite-full` in `pixi.toml` that depends on it.
  `verified` sub-bullet under `STEWRD-CAP-43` (36 words, starting: **verified:** 2026-09-11 — the served `conda.anaconda.org/selfexplainml/noarch/repodata.json` lists real published `bmad-suite` builds (2026.9.1, ...): moves byte for byte to `capabilities-pyforge-steward.md` § STEWRD-CAP-43, after the former-text paragraph.
- `STEWRD-CAP-44` (initiative ticket, line 170). Before: an operator-authored set covering human, agent, and team, consistent with Q1–Q4, written as named rows with state `on` / `off` / `archived`. Success: the eight ... (47 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-44)
  After: The measure catalog shall be an operator-authored set covering human, agent and team, written as named rows in state `on`, `off` or `archived`.
- `STEWRD-CAP-45` (initiative ticket, line 171). Before: a new already-counted source is a new row; a dead source is archived (id reserved). Switching a row does not rewrite the catalog product. Success: ... (47 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-45)
  After: The measure catalog shall add a new already-counted source as a new row and archive a dead source, reserving its id.
- `STEWRD-CAP-46` (initiative ticket, line 172). Before: Herald, Atlas, Marshal, and Doctor (and Hub Outcome Guards later) read this catalog; they do not mint stealth metrics. The refusal is `pyforge.core.league_measure.validate_measure_cite`, the validator, ... (99 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-46)
  After: Herald, Atlas, Marshal and Doctor shall read the measure catalog and cite `on` rows only, minting no stealth metrics.
- `STEWRD-CAP-47` (initiative ticket, line 173). Before: a board is not a Canopy CAP and is not this first epic. Success: the slot exists; v1 does not implement a UI.
  After: The scorecard board shall be neither a Canopy capability nor part of this first epic.
- `STEWRD-CAP-48` (initiative ticket, line 174). Before: `steward init` (prereq detection with floors from the pixi version registry), `shell-init`, `setup` (clone + pixi install + hooks), `initrepo` — fresh machine to validate-fast green. Success: the flow reproduces in a clean container; every prereq failure names its remedy.
  After: `steward init`, `shell-init`, `setup` and `initrepo` shall take a fresh machine to validate-fast green.
- `STEWRD-CAP-49` (initiative ticket, line 175). Before: every outbound HTTP call goes through one chokepoint (`_http.py`) that resolves trust (truststore) and auth (JFrog / GitHub / `.netrc` chain) from environment variables at ... (51 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-49)
  After: Every outbound HTTP call shall go through `_http.py`, which resolves trust and auth from environment variables at call time, with no enterprise endpoint tracked.
- `STEWRD-CAP-50` (initiative ticket, line 176). Before: all atlas read-side CLIs answer from local state (cf_atlas.db, caches) with no network dependency. Success: read commands succeed with networking disabled.
  After: All atlas read-side CLIs shall answer from local state, with no network dependency.

**Text of each id before and after, batch 7:**

- `STEWRD-CAP-51` (initiative ticket, line 169). Before: bulk data acquisition uses artifacts a mirror can serve verbatim (e.g. `current_repodata.json` over the sharded protocol). Success: pipeline phases run against a JFrog remote-repo mirror unchanged.
  After: Bulk data acquisition shall use artifacts a mirror can serve verbatim, such as `current_repodata.json` over the sharded protocol.
- `STEWRD-CAP-52` (initiative ticket, line 170). Before: the Charter's Lexicon and the station roster map once to the paper's six shared abstractions — Frames / Cogs / Ops / Guards / Gates ... (100 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-52)
  After: The Charter's Lexicon and the station roster shall map once to the paper's six shared abstractions, plus Organizational Memory.
- `STEWRD-CAP-53` (initiative ticket, line 171). Before: the repo's own context — the `AGENTS.md` verified block, the station personas — published as Frame-shaped artifacts with named accountable owners: **one Company Frame plus ... (157 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-53)
  After: Steward shall publish the repo's own context as Frame-shaped artifacts with named accountable owners: one Company Frame and eight station Frames that inherit it.
- `STEWRD-CAP-54` (initiative ticket, line 172). Before: a bmad-loop run or `marshal factory spin` declares its Guards by stage, its Gates as threshold rules, and its Track contents + retention, so the ... (73 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-54)
  After: A bmad-loop run or `marshal factory spin` shall declare its Guards by stage, its Gates as threshold rules and its Track contents and retention.
- `STEWRD-CAP-55` (initiative ticket, line 173). Before: detectors, Warden axes and review lenses exposed as reusable Guards, each with a declared category from the paper's seven. Success: a Spec can name which ... (46 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-55)
  After: Steward shall expose detectors, Warden axes and review lenses as reusable Guards, each with a category declared from the paper's seven.
- `STEWRD-CAP-56` (initiative ticket, line 174). Before: a Mason / `conda-forge-expert` lane builds local recipes for what is actually missing — `nebari-infrastructure-core` (Go, Apache-2.0, v0.14.0; GitHub-release binaries and a Homebrew cask only) ... (66 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-56)
  After: A Mason `conda-forge-expert` lane shall build local recipes for `nebari-infrastructure-core` and, if the registry is adopted, the `frames` client.
- `STEWRD-CAP-57` (initiative ticket, line 175). Before: Moving a GitHub Projects V2 item's status reaches the linked Jira issue, and transitioning a Jira issue reaches the linked GitHub item — each direction, ... (77 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-57)
  After: The board bridge shall carry status, assignee and identity link between a GitHub Projects V2 item and its linked Jira issue in each direction.
- `STEWRD-CAP-58` (initiative ticket, line 176). Before: An update one side makes *because of a sync* never triggers a sync back the other way. The intake document offered two candidate mechanisms — ... (150 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-58)
  After: The board bridge shall never trigger a sync back in answer to an update the other side made because of a sync.
- `STEWRD-CAP-59` (initiative ticket, line 177). Before: Re-processing the same update payload twice produces the same end state both times — no duplicate transitions, no double-counted history — so retries and redelivered ... (44 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-59)
  After: The board bridge shall produce the same end state when it processes the same update payload twice, so retries and redelivered webhooks are safe.
- `STEWRD-CAP-60` (initiative ticket, line 178). Before: An item missing its cross-system link fails loudly in a log — never silently skipped — and never crashes the pipeline for every other item ... (97 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-60)
  After: The board bridge shall fail an item missing its cross-system link loudly in a log, never skipping it silently and never crashing the batch.
- `STEWRD-CAP-61` (initiative ticket, line 179). Before: Status vocabulary differences between the two systems ("Done" vs "Closed") are translated through an explicit, reviewable mapping, never assumed to match — a wrong exact ... (62 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-61)
  After: The board bridge shall translate status vocabulary differences through an explicit, reviewable mapping, failing outright on a wrong exact string.
- `STEWRD-CAP-62` (initiative ticket, line 180). Before: a documented, reproducible bring-up: Podman Desktop OpenShift Local extension (CRC 2.63.0 / OpenShift 4.22.7; 4 cores / 10.5 GB / 35 GB; Linux needs the ... (79 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-62)
  After: Steward shall document a reproducible OpenShift Local bring-up, from Podman Desktop's CRC extension to Running with `oc` authenticated and the internal-registry push pattern.
- `STEWRD-CAP-63` (initiative ticket, line 181). Before: the known-owed chart addition — sidecar Deployment (the platform's own image, never `eosphorosai/*` raw), dedicated SQLite PVC at the resolved metadata path, singleton semantics (replicas ... (47 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-63)
  After: The platform chart shall gain the DB-GPT sidecar Deployment, with its dedicated SQLite PVC, singleton semantics and an internal-only Service.
- `STEWRD-CAP-64` (initiative ticket, line 182). Before: emptyDir stays (Celery re-queues); AUTH via `existingSecret` key + NetworkPolicy restricting Redis to platform pods — closing 12.1's named unauthenticated-Redis follow-up. Success: rendered NetworkPolicy + ... (66 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-64)
  After: The platform chart shall keep Redis `emptyDir`, secure it with `existingSecret` AUTH and a NetworkPolicy restricting it to platform pods.
- `STEWRD-CAP-65` (initiative ticket, line 183). Before: `helm install` core + overlay on the live cluster proves the four unverified items — Route admission, SCC enforcement, PVC binding, official postgres/redis images under ... (55 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-65)
  After: `helm install` on the live cluster shall prove Route admission, SCC enforcement, PVC binding and postgres and redis images under an SCC-assigned UID.
- `STEWRD-CAP-66` (initiative ticket, line 184). Before: a small custom dlt **GraphQL** source (no verified source covers Projects V2; reuse `steward/sync.py`'s queries) loads the `github_metrics` dataset into cluster Postgres via port-forward; classic ... (67 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-66)
  After: A custom dlt GraphQL source shall load the `github_metrics` dataset from GitHub Projects V2 into cluster Postgres via port-forward, with a classic PAT.
- `STEWRD-CAP-67` (initiative ticket, line 185). Before: An agent can POST to `/stations/atlas/mcp` on the live host and receive dual-era MCP (handshake echo and modern header) while the web image still imports ... (55 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-67)
  After: The live host shall answer a POST to `/stations/atlas/mcp` with dual-era MCP while the web image still imports Langflow.
- `STEWRD-CAP-68` (initiative ticket, line 186). Before: A pixi environment exists that materializes mcp 2.x and the official SDK server without FastMCP 3 or Langflow. Success: `pixi install --frozen -e mcp-host` solves. ... (49 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-68)
  After: A pixi environment shall materialize mcp 2.x and the official SDK server without FastMCP 3 or Langflow.
- `STEWRD-CAP-69` (initiative ticket, line 187). Before: The host ASGI process keeps the `/stations/<name>/mcp` pattern and forwards the request to the mcp-host process when `MCP_HOST_SIDECAR_BASE_URL` is set. Success: With the URL set, ... (53 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-69)
  After: The host ASGI process shall keep the `/stations/<name>/mcp` pattern and forward the request to the mcp-host process when `MCP_HOST_SIDECAR_BASE_URL` is set.
- `STEWRD-CAP-70` (initiative ticket, line 188). Before: A Helm install / `helm template` of the platform chart (vanilla or OCP overlay) always emits mcp-host and always sets `MCP_HOST_SIDECAR_BASE_URL` on web and worker. ... (111 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-70)
  After: A Helm install of the platform chart, vanilla or OCP overlay, shall always emit mcp-host and always set `MCP_HOST_SIDECAR_BASE_URL` on web and worker.
- `STEWRD-CAP-71` (initiative ticket, line 189). Before: A modern client can start a factory tool over stdio and get MCP 1.x-legal traffic to the child. Success: Child sees `initialize` handshake when the client is modern-era; client `_meta` is stripped before the child; text results wrap as `content[{type,text}]`.
  After: A modern client shall be able to start a factory tool over stdio and get MCP 1.x-legal traffic to the child.
- `STEWRD-CAP-72` (initiative ticket, line 190). Before: Operators never treat this process as the host-face pin fix. Success: Docs and CLI help state it does not change gunicorn `/stations/<name>/mcp` and does not lift `python-agent-platform`.
  After: Operators shall never treat this process as the host-face pin fix.
- `STEWRD-CAP-73` (initiative ticket, line 191). Before: An agent that calls a station's real MCP tool (e.g. marshal's `publish_loop_run`) through a deployed platform's `/stations/<name>/mcp` reaches that tool's real implementation, the same code ... (53 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-73)
  After: A call to a station's real MCP tool through a deployed platform's `/stations/<name>/mcp` shall reach that tool's real implementation, as on a laptop.
- `STEWRD-CAP-74` (initiative ticket, line 192). Before: A station with no real in-process MCP app keeps working exactly as slice 1 shipped it — the generic identity stub remains its answer. Success: ... (52 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-74)
  After: A station with no real in-process MCP app shall keep the generic identity stub as its answer, as slice 1 shipped it.
- `STEWRD-CAP-75` (initiative ticket, line 193). Before: STEWRD-CAP-3's own attended-CRC exercise can complete its one unproven item. Success: `spec-run-state-one-publisher`'s verification record is re-run and its "Live run appears on `/runs/`, timing survives teardown" row flips from `NOT PROVEN` to `PASS`.
  After: The attended-CRC exercise of STEWRD-CAP-3 shall complete its one unproven item.

**Text of each id before and after, batch 8:**

- `STEWRD-CAP-76` (initiative ticket, line 194). Before: declarative repo sets ([projects.<slug>] model) + workspace start cutting one worktree per registered repo on a shared f-<feature> branch + generated .code-workspace; STEWRD-CAP-2 workspace-level status ... (56 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-76)
  After: `workspace start` shall cut one worktree per repo of a declarative repo set on a shared `f-<feature>` branch, with a generated `.code-workspace`.
- `STEWRD-CAP-77` (initiative ticket, line 195). Before: Dirty/unpushed across the set in one command; removal refuses while any member is dirty. Success: the refusal names the dirty member; --merged-only honors 13.1's archive-not-delete discipline per member.
  After: One command shall report dirty and unpushed state across the repo set, and removal refuses while any member is dirty.
- `STEWRD-CAP-78` (initiative ticket, line 196). Before: Platform CI gains `ocp-portability-smoke`, default **off** (repo variable `PLATFORM_CI_OCP_PORTABILITY_SMOKE=true` or `workflow_dispatch`), reusing `build-platform-image`'s artifact (P1 fan-in), helm/kubectl from `platform-dev` (pap:AD-16), CRC / OpenShift Local as ... (55 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-78)
  After: Platform CI shall gain `ocp-portability-smoke`, off by default, reusing `build-platform-image`'s artifact, with CRC or OpenShift Local as a named system-level exception.
- `STEWRD-CAP-79` (initiative ticket, line 197). Before: the smoke asserts Route admission, edge-terminated HTTPS to `/ht/` and `/admin/login/`, migrate-hook completion, and that postgres/redis pods run without fixed `runAsUser` under SCC-assigned UIDs — ... (55 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-79)
  After: The OCP smoke job shall assert Route admission, edge-terminated HTTPS to `/ht/` and `/admin/login/`, migrate-hook completion and SCC-assigned UIDs, never through `port-forward`.
- `STEWRD-CAP-80` (initiative ticket, line 198). Before: the first implementation proves the chosen runner class (GitHub-hosted Ubuntu via `crc-org/crc-github-action`, or a labeled self-hosted RHEL/Fedora runner) before claiming OCP verification. Success: the job ... (50 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-80)
  After: The first implementation shall prove the chosen runner class, GitHub-hosted Ubuntu via `crc-org/crc-github-action` or a labeled self-hosted runner, before claiming OCP verification.
- `STEWRD-CAP-81` (initiative ticket, line 199). Before: PostgreSQL and Redis are permitted as consumed, never mandatorily self-hosted, backing services — endpoint/credentials as configuration, the existing self-hosted default preserved as a fully supported ... (55 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-81)
  After: The platform shall consume PostgreSQL and Redis as backing services, never mandatorily self-hosted, keeping the self-hosted default fully supported.
- `STEWRD-CAP-82` (initiative ticket, line 200). Before: Mirrors the existing OCP overlay's own additive shape (`src/platform/deploy/overlays/ocp/core-overrides.yaml`) — a `.Values.postgres.external.enabled` toggle (default `false`) that, when `true`, deploys zero self-hosted Postgres resources and points ... (70 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-82)
  After: The platform chart shall offer a BYO-external-PostgreSQL overlay, additive to the self-hosted default, where `.Values.postgres.external.enabled` deploys no self-hosted Postgres.
- `STEWRD-CAP-83` (initiative ticket, line 201). Before: Same pattern as STEWRD-CAP-2 applied to Redis — a `.Values.redis.external.enabled` toggle; `REDIS_URL`/`REDIS_BROKER_URL`/`REDIS_CACHE_URL` point external when `true`. Success: with the overlay applied, `redis-deployment.yaml`/`redis-service.yaml`/ `redis-broker-pvc.yaml` all render ... (52 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-83)
  After: The platform chart shall offer a BYO-external-Redis overlay, additive to the self-hosted default, pointing the Redis URLs external when `.Values.redis.external.enabled` is true.
- `STEWRD-CAP-84` (initiative ticket, line 202). Before: `postgres-backup-cronjob.yaml` must not run a shadow backup of an instance pyforge doesn't own; the handoff to the enterprise's own database team must be documented, not ... (70 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-84)
  After: `postgres-backup-cronjob.yaml` shall not run a shadow backup of an instance pyforge does not own, the handoff to the enterprise database team being documented.
- `STEWRD-CAP-85` (initiative ticket, line 203). Before: The operator can load `config.settings.local` and run mint/`manage.py` from the `platform-dev` pixi env without Docker, CRC, or a second env. Success: `django-debug-toolbar` is declared on ... (50 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-85)
  After: The operator shall be able to load `config.settings.local` and run mint and `manage.py` from the `platform-dev` pixi env without Docker, CRC or a second env.
- `STEWRD-CAP-86` (initiative ticket, line 204). Before: OIDC-delegated identity (idp_subject key, roles from IdP claims per-auth, no local passwords; Keycloak realm-as-code locally); STEWRD-CAP-2 telemetry (structlog+OTel, request/trace ids, OTLP-when-configured); STEWRD-CAP-3 startup refusal contract ... (89 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-86)
  After: The platform shall delegate identity to OIDC, keying users by `idp_subject`, taking roles from IdP claims per authentication and keeping no local passwords.
- `STEWRD-CAP-87` (initiative ticket, line 205). Before: structlog + OTel in every process; request_id/ user_id/trace_id on every line; OTLP export only when endpoint set. Success: one request traces web→Celery with correlated ids.
  After: Every process shall emit structlog and OTel with `request_id`, `user_id` and `trace_id` on every line, exporting OTLP only when an endpoint is set.
- `STEWRD-CAP-88` (initiative ticket, line 206). Before: Two-stage fail-fast misconfiguration contract. Success: each required setting's absence names itself at boot.
  After: The platform shall refuse to start on a misconfiguration, checked in two stages.
- `STEWRD-CAP-89` (initiative ticket, line 207). Before: Dependency/credential-surface/typing/coverage policies as tests. Success: the suite reds on policy drift.
  After: The platform shall enforce its dependency, credential-surface, typing and coverage policies as tests.
- `STEWRD-CAP-90` (initiative ticket, line 208). Before: requirements/*.txt retired; pixi.toml the single authority. Success: CI + images build from pixi alone.
  After: `pixi.toml` shall be the single dependency authority, with `requirements/*.txt` retired.
- `STEWRD-CAP-91` (initiative ticket, line 209). Before: The platform image is produced from a single `pixi install --frozen -e python-agent-platform` whose lock already contains the Django-host extras that today live in `[feature.platform-image-pip]`. ... (64 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-91)
  After: The image build shall run a single `pixi install --frozen -e python-agent-platform` whose lock already holds the Django-host extras.
- `STEWRD-CAP-92` (initiative ticket, line 210). Before: The runtime image no longer runs `python3 -m pip install --no-deps` for host extras. `[feature.platform-image-pip]` and `scripts/platform_image_pip_layer.py` are retired or reduced to a tombstone that ... (51 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-92)
  After: The runtime image shall no longer run `python3 -m pip install --no-deps` for host extras, `[feature.platform-image-pip]` and its script being retired.
- `STEWRD-CAP-93` (initiative ticket, line 211). Before: Re-test the **Docker/Podman** pixitainer backend against the Story 10.3 contract recorded in `archive/_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-platform-image-one-pixi-env/pixitainer-eval.md`. If any must-hold row fails, keep the hand-rolled Containerfile and only apply ... (54 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-93)
  After: Steward shall re-test the Docker/Podman pixitainer backend against the Story 10.3 contract and keep the hand-rolled Containerfile if any must-hold row fails.
- `STEWRD-CAP-94` (initiative ticket, line 212). Before: Object storage is permitted as a backing service when consumed via an S3 client only — endpoint/credentials as configuration, never a server pyforge deploys inside ... (58 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-94)
  After: The platform shall consume object storage through an S3 client only, endpoint and credentials as configuration, never deploying a server in its image or chart.
- `STEWRD-CAP-95` (initiative ticket, line 213). Before: `pgsty/silo` (a maintained MinIO-codebase fork with real Linux/macOS/Windows release binaries but no conda-forge feedstock) becomes genuinely pixi-installable via a `conda-forge-expert`-authored recipe. Success: `recipes/silo/recipe.yaml` passes `validate_recipe` ... (58 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-95)
  After: `pgsty/silo` shall become pixi-installable through a `conda-forge-expert`-authored recipe.
- `STEWRD-CAP-96` (initiative ticket, line 214). Before: A real local S3-compatible server (never a mock, matching the `scripts/scribe_pg.py` precedent) is provisionable via pixi — Silo default, Garage alternative — selected via `PYFORGE_OBJECT_STORAGE_BACKEND`, ... (60 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-96)
  After: Pixi shall provision a real local S3-compatible server, Silo by default and Garage alternatively, selected by `PYFORGE_OBJECT_STORAGE_BACKEND`, never a mock.
- `STEWRD-CAP-97` (initiative ticket, line 215). Before: A minimal `src/platform/` module resolves an S3 endpoint + credentials from configuration only and proves a put/get round trip against the local Story-50.2 backend, so ... (67 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-97)
  After: A minimal `src/platform/` module shall resolve an S3 endpoint and credentials from configuration only and prove a put/get round trip against the local backend.
- `STEWRD-CAP-98` (initiative ticket, line 216). Before: A cookiecutter-django service with FastAPI integration is the platform's one control plane: `env()`-split settings, health endpoints wired to K8s liveness/readiness probes, mirror endpoints (conda/pypi/registry) parameterized ... (68 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-98)
  After: A cookiecutter-django service with FastAPI integration shall be the platform's one control plane, with `env()`-split settings and health endpoints wired to K8s probes.
- `STEWRD-CAP-99` (initiative ticket, line 217). Before: Pattern A of langflow-django-plugin: ASGI mount forwarding `/api/v1/`, `/health`, `/langflow/`; `langflow_schema` isolation made real via `RunSQL` migration + `LANGFLOW_DATABASE_URL` `search_path` suffix; no local-disk state. Success: ... (49 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-99)
  After: Langflow shall join as a pluggable Django application by Pattern A: ASGI mount forwarding `/api/v1/`, `/health` and `/langflow/`, with `langflow_schema` isolation and no local-disk state.
- `STEWRD-CAP-100` (initiative ticket, line 218). Before: DB-GPT integrates via whichever pattern pap:AD-17's per-engine config switch selects — Pattern A of db-gpt-django-plugin (ASGI-mounted, in-process) by default, or Pattern B (Celery-dispatched sidecar, `docker-compose.yml`-managed) ... (226 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-100)
  After: DB-GPT shall integrate through the pattern pap:AD-17's per-engine config switch selects: Pattern A, ASGI-mounted in-process, by default, or Pattern B, a Celery-dispatched sidecar.

**Text of each id before and after, batch 9:**

- `STEWRD-CAP-101` (initiative ticket, line 219). Before: Celery over Redis carries LLM/AWEL work (the plugin dreams' Pattern B/D element); workers call the engines in-process or over the internal network, never through the ... (52 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-101)
  After: Celery over Redis shall carry LLM and AWEL work, workers calling the engines in-process or over the internal network, never through the public edge.
- `STEWRD-CAP-102` (initiative ticket, line 220). Before: The platform's environment is a single conda-space solve from mirrored conda-forge (langflow, dbgpt, dbgpt-serve, django + host deps) — pinned, locked, and rendered into the ... (69 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-102)
  After: The platform's environment shall be one conda-space solve from mirrored conda-forge, rendered into the container build, with Python 3.14 compatibility a tracked gate.
- `STEWRD-CAP-103` (initiative ticket, line 221). Before: Every deployment artifact resolves inside the boundary: internal-registry images, mirrored indexes, zero-CDN assets, env/secret-mount credentials (BuildKit `--mount=type=secret` at build time; K8s secrets at run time), ... (49 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-103)
  After: Every deployment artifact shall resolve inside the boundary: internal-registry images, mirrored indexes, zero-CDN assets, secret-mounted credentials and internal-CA trust.
- `STEWRD-CAP-104` (initiative ticket, line 222). Before: `steward workspace start <slug> [--from <branch>]` creates a worktree at a conventional scratch path, checks out a new branch off the given source (defaulting to ... (77 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-104)
  After: `steward workspace start` shall create a worktree at a conventional scratch path on a new branch off the given source, record it and print the path.
- `STEWRD-CAP-105` (initiative ticket, line 223). Before: `steward workspace ls` enumerates every currently-open scratch worktree this tool created, with its branch — a cheap enumeration that spawns no per-worktree git-status subprocess, answering ... (58 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-105)
  After: `steward workspace ls` shall enumerate every open scratch worktree the tool created, with its branch, spawning no per-worktree git-status subprocess.
- `STEWRD-CAP-106` (initiative ticket, line 224). Before: `steward workspace status [<slug>]` reports, per worktree, what `ls` deliberately does not: dirty/clean, ahead/behind its source, and whether its branch has already merged — the ... (66 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-106)
  After: `steward workspace status` shall report, per worktree, dirty or clean, ahead and behind its source, and whether its branch has merged.
- `STEWRD-CAP-107` (initiative ticket, line 225). Before: `steward workspace clean [--merged-only]` removes scratch worktrees whose branch has already merged (unfiltered, it prompts per-worktree), following `bmad-loop clean`'s archive-not-delete discipline rather than destructive removal. ... (55 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-107)
  After: `steward workspace clean` shall remove scratch worktrees whose branch has merged, archiving rather than deleting them, as `bmad-loop clean` does.
- `STEWRD-CAP-108` (initiative ticket, line 226). Before: The tool keeps a bookkeeping record of which worktrees *it* created, and `ls`/`status`/`clean` operate only on that set — so they NEVER see, list, or ... (65 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-108)
  After: `ls`, `status` and `clean` shall operate only on the worktrees the tool created, never seeing Marshal's loop-home worktrees.
- `STEWRD-CAP-109` (initiative ticket, line 227). Before: An adopting dashboard obtains the caller's identity and group membership from headers set by a trusted reverse proxy, with the header names configurable per deployment ... (67 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-109)
  After: An adopting dashboard shall obtain the caller's identity and group membership from headers set by a trusted reverse proxy, with configurable header names.
- `STEWRD-CAP-110` (initiative ticket, line 228). Before: A dashboard states which column carries access and which roles exist; the pattern performs the filtering. The master dataset is cached once and shared; the ... (78 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-110)
  After: The pattern shall filter rows by the access column and roles a dashboard declares, computing each role-filtered slice per request in memory.
- `STEWRD-CAP-111` (initiative ticket, line 229). Before: The navigation tree is constructed from the caller's role, so a page a user may not see is never emitted. Success: the served DOM for ... (51 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-111)
  After: The pattern shall construct the navigation tree from the caller's role, so a page a user may not see is never emitted.
- `STEWRD-CAP-112` (initiative ticket, line 230). Before: Every data load, filter, navigation and export lands in a durable trail carrying the actor, their role, the action, and the number of rows involved. ... (64 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-112)
  After: The audit trail shall record the actor, role, action and row count of every data load, filter, navigation and export.
- `STEWRD-CAP-113` (initiative ticket, line 231). Before: Only authorized roles obtain a data export. Authorization is enforced where the data is produced, not where the button is drawn. Encryption of the delivered ... (78 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-113)
  After: The pattern shall export data only to authorized roles, enforced server-side where the data is produced, with encryption a configuration choice.
- `STEWRD-CAP-114` (initiative ticket, line 232). Before: An adopter receives a production-shaped runtime rather than assembling one: a multi-worker **ASGI** topology, a container stack whose cross-worker state is shared, and an edge ... (117 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-114)
  After: An adopter shall receive a production-shaped runtime: a multi-worker ASGI topology, a container stack with shared cross-worker state, and a TLS-terminating, network-policy-enforcing edge.
- `STEWRD-CAP-115` (initiative ticket, line 233). Before: Isolation is asserted by a suite that impersonates different identities and checks both that a privileged caller sees more and that an unprivileged one sees ... (73 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-115)
  After: A suite that impersonates different identities shall assert, before a merge is permitted, that a privileged caller sees more and an unprivileged one sees less.
- `STEWRD-CAP-116` (initiative ticket, line 234). Before: A board that needs no isolation can be published as a free static site on GitHub Pages — its Plotly components exported to HTML, assembled ... (86 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-116)
  After: The same dashboard definition shall ship hosted or as a static GitHub Pages site, with Plotly components exported to HTML by CI, without a fork.
- `STEWRD-CAP-117` (initiative ticket, line 235). Before: listings are edited in git we control; backends and sources are named in config so ship path and feed can swap without a rewrite. Success: ... (51 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-117)
  After: Estate listings shall be edited in git, with backends and sources named in config so ship path and feed swap without a rewrite.
- `STEWRD-CAP-118` (initiative ticket, line 236). Before: a module enters the catalog through Builder / module-template / SKF, then a named steward review — not a silent copy from labs or Claude. ... (53 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-118)
  After: A module shall enter the catalog through Builder, module-template or SKF and then a named steward review, never a silent copy from labs or Claude.
- `STEWRD-CAP-119` (initiative ticket, line 237). Before: an air-gapped or estate-local machine gets a snapshot without github.com or Claude's public store at install time. Success: default ship path is a noarch pixi/conda ... (52 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-119)
  After: A ship backend shall give an air-gapped or estate-local machine a snapshot without github.com or Claude's public store at install time.
- `STEWRD-CAP-120` (initiative ticket, line 238). Before: an operator can read the catalog without opening YAML by hand. Success: a generated index and/or a page in existing chrome lists modules and Frames ... (43 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-120)
  After: A thin browse list shall let an operator read the catalog without opening YAML by hand.
- `STEWRD-CAP-121` (initiative ticket, line 239). Before: a future `skillsctl` feed can plug in without reminting the catalog. Success: the slot exists in config; v1 does not operate skillsctl or its SQLite.
  After: The catalog shall let a future `skillsctl` feed plug in without reminting it.
- `STEWRD-CAP-122` (initiative ticket, line 240). Before: buying/selling Frames, Cogs, Ops, Guards across Hubs, and billing, stay on Hub `archive/_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-intelligence-hub/later-caps.md` LC-3. Success: this Spec does not implement them.
  After: Hub Layer 3 shall keep buying and selling of Frames, Cogs, Ops and Guards across Hubs, and billing, on LC-3 of the archived `later-caps.md`.
- `STEWRD-CAP-123` (initiative ticket, line 241). Before: list, share, and add-as-a-reviewed-listing the Frames that already live in git. Hub LC-2 is realized here. Success: `docs/foundry/frames/` is a source; a new Frame listing ... (51 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-123)
  After: The estate Frame index shall list, share and add as a reviewed listing the Frames that already live in git, realizing Hub LC-2.
- `STEWRD-CAP-124` (initiative ticket, line 242). Before: `bmad-module-template` is an authoring tool. Since the move to BMAD v7 (the second 2026-12-06 Dream entry's ruling (b); steward Story 164.6) neither it nor `bmad-builder` ... (70 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-124)
  After: `bmad-module-template` shall be an authoring tool, never an installed skill.
- `STEWRD-CAP-125` (initiative ticket, line 243). Before: mybmad uses the estate PostgreSQL and estate Keycloak/OIDC. Success: Prisma applies only in schema `mybmad`. Login is `COMPONENT_OIDC_*` / Keycloak. No Better Auth passwords on the wielded path. `src/platform/` adds no login views.
  After: mybmad shall use the estate PostgreSQL and the estate Keycloak/OIDC, not its own.

**Text of each id before and after, batch 10:**

- `STEWRD-CAP-126` (initiative ticket, line 244). Before: The host can show mybmad after the same OIDC session. Success: django-pyforge chrome lists or embeds mybmad as a surface. Not `/stations/mybmad/`, not `/console/`. The process stays the sidecar. `retired-console-check` stays green.
  After: The host shall show mybmad after the same OIDC session.
- `STEWRD-CAP-127` (initiative ticket, line 245). Before: one `podman build` from a multi-stage `Containerfile` produces an image containing the repo checkout, a pre-materialized lean composed pixi env (`pixi install` in a build ... (66 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-127)
  After: One `podman build` from a multi-stage `Containerfile` shall produce an image containing the repo checkout and a pre-materialized lean composed pixi env.
- `STEWRD-CAP-128` (initiative ticket, line 246). Before: all four duty modules (`keys.py`, `provision.py`, `deploy.py`, `budget.py`) locate the repo by marker-file walk-ups, and `keys.py` imports CFE's `_http.py` from the checkout at import time ... (59 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-128)
  After: The image shall ship the checkout at a fixed short path, so the four duty modules find the repo by marker-file walk-ups.
- `STEWRD-CAP-129` (initiative ticket, line 247). Before: `age` identity files arrive as Podman secrets (tmpfs-mounted at run time); `_http.py` routing stays env-var-only (`podman run -e`/`--env-file`), so the air-gapped container is the same ... (63 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-129)
  After: `age` identity files shall arrive as Podman secrets tmpfs-mounted at run time, `_http.py` routing staying env-var-only.
- `STEWRD-CAP-130` (initiative ticket, line 248). Before: mutable state mounts as volumes — `.steward/` (keys inventory, budget ceilings), the gitignored `.claude/data/conda-forge-expert/` runtime state, loop homes — so rotation and ceiling history survive ... (42 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-130)
  After: Mutable state shall mount as volumes: `.steward/`, the gitignored `.claude/data/conda-forge-expert/` runtime state and loop homes, so rotation and ceiling history survive container replacement.
- `STEWRD-CAP-131` (initiative ticket, line 249). Before: image smoke gates run `steward provision --verify` plus each station CLI's `--help` before an image is accepted. Success: a broken station wiring fails the build, not the first operator.
  After: Image smoke gates shall run `steward provision --verify` and each station CLI's `--help` before an image is accepted.
- `STEWRD-CAP-132` (initiative ticket, line 250). Before: the eight live Spec statuses get a stated naming rule, a definition per value, and the coupling rules to the Dream ladder, in one place ... (110 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-132)
  After: The eight live Spec statuses shall have a naming rule, a definition per value and coupling rules to the Dream ladder in one machine-readable place.
- `STEWRD-CAP-133` (initiative ticket, line 251). Before: BMAD's daily nouns (Epic, Story, Sprint, PRD, Retrospective) map to a Lexicon noun or are named as having none, beside the Hub walk. Success: the ... (66 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-133)
  After: BMAD's daily nouns, Epic, Story, Sprint, PRD and Retrospective, shall each map to a Lexicon noun or be named as having none.
- `STEWRD-CAP-134` (initiative ticket, line 252). Before: `Track` and `Gate`/`Guard` are named and scoped. Success: artifacts write **evidence Track** vs **planning track**; Gate has three senses; `verdict` is the narrow word. No new story.
  After: The Lexicon shall name and scope `Track` and `Gate`/`Guard`.
- `STEWRD-CAP-135` (initiative ticket, line 253). Before: practice vocabulary is teaching-only (except method-vs-machinery and project-context-as-constitution, which already describe this estate); retired BMAD names and Paige are corrected on the deck. Success: the ... (91 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-135)
  After: Practice vocabulary shall be teaching-only, except method-vs-machinery and project-context-as-constitution, retired BMAD names and Paige being corrected on the deck.
- `STEWRD-CAP-136` (initiative ticket, line 254). Before: one function, at mint time, makes the three story spellings derivable, and new deferred-work ids use two families with a station token. Success: heading `### ... (61 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-136)
  After: One function at mint time shall make the three story spellings derivable, new deferred-work ids using two families with a station token.
- `STEWRD-CAP-137` (initiative ticket, line 255). Before: long vs short station form, frontmatter casing, `S-N.N`, commit subjects, and Dream `status:` comments each have one rule. Success: one roster of eight stations (LONG ... (75 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-137)
  After: Long and short station form, frontmatter casing, `S-N.N`, commit subjects and Dream `status:` comments shall each have one rule.
- `STEWRD-CAP-138` (initiative ticket, line 256). Before: the field that carries `spec-surface` does not also carry a package name. Success: the six `atlas.py` call sites put runtime data in `evidence`; 124 kebab codes stay the code vocabulary.
  After: The field that carries `spec-surface` shall not also carry a package name.
- `STEWRD-CAP-139` (initiative ticket, line 257). Before: inbound vendor extract and outbound filtered extract load idempotently (batch sha + waybill). Transports are config plugins, not extra products. Success: re-dropping last week's file ... (57 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-139)
  After: The inbound vendor extract and outbound filtered extract shall load idempotently by batch sha and waybill, with transports as config plugins, not extra products.
- `STEWRD-CAP-140` (initiative ticket, line 258). Before: UUID is identity; Jira keys and GitHub numbers are nicknames; `vendor_id` on inbound rows. Extra columns optional; unknown ignored. v1 operates one vendor. Success: two ... (102 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-140)
  After: The work passport shall use a UUID as identity, treat Jira keys and GitHub numbers as nicknames and carry `vendor_id` on inbound rows.
- `STEWRD-CAP-141` (initiative ticket, line 259). Before: vendor data on the existing Postgres app is dated; empty on-time file fails; late drop leaves yesterday stale; before first waybill the vendor pane is ... (51 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-141)
  After: The as-of glass shall date vendor data, fail on an empty on-time file and leave yesterday stale after a late drop.
- `STEWRD-CAP-142` (initiative ticket, line 260). Before: default deny, named slice, named outbound-signer role (default: steward operator). No whole-Jira dump. No BMAD factory work unless vendor-shared. Success: an unsigned or over-cap file ... (47 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-142)
  After: The outbound slice gate shall default to deny, require a named slice and a named outbound-signer role, and allow no whole-Jira dump.
- `STEWRD-CAP-143` (initiative ticket, line 261). Before: unlinked inbound rows wait for a human. First 14 days (config) mint a passport into quarantine; after that, do not mint. Success: no title-match endpoint ... (41 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-143)
  After: The quarantine shall hold unlinked inbound rows for a human, minting a passport into it only during the first 14 days.
- `STEWRD-CAP-144` (initiative ticket, line 262). Before: Jira and Internal GH we can log into feed stamps; never the vendor private project. Starts only on an operator date or explicit story — ... (52 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-144)
  After: Live collectors shall feed stamps from the Jira and Internal GH boards we own, never the vendor private project, starting only on an operator date.
- `STEWRD-CAP-145` (initiative ticket, line 263). Before: ledger remains source; GH cards say projected. Success: the slot exists; factory stories do not ride outbound unless vendor-shared.
  After: The BMAD projection onto Internal GH shall keep the ledger as source, its GH cards saying projected.
- `STEWRD-CAP-146` (initiative ticket, line 264). Before: An operator, agent or dashboard filters and inspects story/epic telemetry across all eight stations through one engine (`pyforge.steward.sprint_ledger_query.SprintLedgerQueryEngine`) reading each station's TRACKED `sprint-status-ledger.yaml` and `epics.md` ... (80 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-146)
  After: One engine, `SprintLedgerQueryEngine`, shall let an operator, agent or dashboard filter and inspect story and epic telemetry across the tracked ledgers of all eight stations.
- `STEWRD-CAP-147` (initiative ticket, line 265). Before: Formatters, sources and lifecycle hooks are registered, not hard-coded, and every optional integration sits behind a flag resolved from `flags.json` / environment / CLI override ... (77 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-147)
  After: Formatters, sources and lifecycle hooks shall be registered, not hard-coded, every optional integration sitting behind a flag resolved from `flags.json`, environment or CLI override.
- `STEWRD-CAP-148` (initiative ticket, line 266). Before: One query result renders as `markdown` / `summary` / `table`, schema-validated `json` (the schema ships with the package), Herald's facts-ledger shape, an `atlas-dataset` payload (steward ... (81 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-148)
  After: One query result shall render as `markdown`, `summary`, `table`, schema-validated `json`, Herald's facts-ledger shape or an `atlas-dataset` payload.
- `STEWRD-CAP-149` (initiative ticket, line 267). Before: `steward ledger-query` (a counted duty), the pixi tasks `sprint-ledger-query` (`pyforge-guild`) / `sprint-ledger-postgres-sync` (`pyforge-steward` — the one env carrying django; a task registered where it cannot ... (70 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-149)
  After: `steward ledger-query`, the `sprint-ledger-query` task and the `sprint-ledger-postgres-sync` task shall be three front doors to one engine.
- `STEWRD-CAP-150` (initiative ticket, line 268). Before: every story the engine returns carries a `next` field — `done`, `running` (a live dispatch or loop run is on it), `ready` (backlog with every ... (195 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-150)
  After: Every story the engine returns shall carry a `next` field: `done`, `running`, `ready` or `waits on S-x.y`.

**Text of each id before and after, batch 11:**

- `STEWRD-CAP-151` (initiative ticket, line 269). Before: `pixi.toml` declares `pyforge-foundry-full` = the union of every PyForge feature (python, pyforge-guild, guild-tasks, pyforge-core, pyforge-testing-kit, the eight stations), `no-default-feature` — never the runtime (that is ... (310 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-151)
  After: `pixi.toml` shall declare `pyforge-foundry-full` as the union of every PyForge feature, so the fleet's whole dependency closure is one locked artifact.
- `STEWRD-CAP-152` (initiative ticket, line 270). Before: only `pyforge-guild` exists at runtime; every task a station shells to (`bmad-loop list|status`, `deck-export`, `deck-facts`, `deck-trio`, `platform-ci-local`, `wasm-build`, the bmad-builder / TEA share dirs steward ... (107 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-152)
  After: No station code shall assume the `local-recipes` environment at runtime: only `pyforge-guild` exists there, and every task a station shells to lives in it.
- `STEWRD-CAP-153` (initiative ticket, line 271). Before: every `src/shared/packages/pyforge-*/pyproject.toml` carries `[tool.ruff]` and `[tool.mypy]` on py314 targets (mypy strict for `pyforge-core`); repo-level `ruff`, `ruff-format` and `mypy` tasks in `[feature.guild-tasks.tasks]` run them over all ... (164 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-153)
  After: Lint and types shall gate the ten `pyforge-*` packages, locally and on the runners alike, through `[tool.ruff]` and `[tool.mypy]` on py314 targets.
- `STEWRD-CAP-154` (initiative ticket, line 272). Before: `.pre-commit-config.yaml` at the repo root with a `commit-msg` hook that refuses `Co-Authored-By:` and AI-attribution trailers, and a `pre-push` hook that runs `pixi run -e pyforge-guild ... (205 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-154)
  After: `.pre-commit-config.yaml` shall carry a `commit-msg` hook that refuses `Co-Authored-By:` and AI-attribution trailers and a `pre-push` hook that runs `pr-preflight`.
- `STEWRD-CAP-155` (initiative ticket, line 273). Before: `_archive_worktree` leaves reinstallable pixi dirs (`.pixi/envs`, `.pixi/solve-group-envs`, `.pixi/bld`) out of the tar while every other file — the tracked `.pixi/config.toml` included — archives as before; ... (189 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-155)
  After: `workspace clean` shall archive the work, leaving reinstallable pixi dirs out of the tar, and never let one undecidable record stop the sweep.
- `STEWRD-CAP-156` (initiative ticket, line 274). Before: every `.steward/preflight-skips.log` line `scripts/pre_push_preflight.sh` writes — branch delete, `dispatch/*`, the manual `PYFORGE_PREFLIGHT_SKIP=1` — records the pushed remote ref(s) and local sha(s), falling back to the ... (305 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-156)
  After: Every `.steward/preflight-skips.log` line the pre-push gate writes shall record the pushed remote refs and local shas.
- `STEWRD-CAP-157` (initiative ticket, line 275). Before: before archiving, `_archive_worktree` asks git for a proof that the worktree holds nothing unlanded, and all of it must hold: `git status --porcelain` empty with ... (864 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-157)
  After: `workspace clean` shall keep a note, not a tarball, for a worktree already on its source, after git proves it holds nothing unlanded.
- `STEWRD-CAP-158` (initiative ticket, line 276). Before: every git read of a workspace's recorded source `origin/<b>` — `start`'s `worktree add`, `status`'s ahead/behind and merged check, `clean`'s `--merged-only` check, landed proof and branch-drop ... (154 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-158)
  After: Every git read of a workspace's recorded source `origin/<b>` shall name the full ref `refs/remotes/origin/<b>`.
- `STEWRD-CAP-159` (initiative ticket, line 277). Before: `pixi run -e pyforge-guild pr-preflight` — and so STEWRD-CAP-154's `pre-push` hook — runs the lanes CI's own rules select for the branch's diff and no ... (2010 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-159)
  After: `pr-preflight` shall run the lanes CI's own rules select for the branch's diff, concurrently, and answer in under a minute.
- `STEWRD-CAP-160` (initiative ticket, line 278). Before: `five_tier.detect_tiers` counts Mason's `skill` cell present only when `.claude/skills/pyforge-mason/` holds a `SKILL.md` (the SKF station skill — the rule every other station's cell already follows) ... (147 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-160)
  After: `five_tier.detect_tiers` shall count Mason's `skill` cell present only when `pyforge-mason` holds a `SKILL.md` and `conda-forge-expert`'s `SKILL.md` exists.
- `STEWRD-CAP-161` (initiative ticket, line 279). Before: `pyforge-guild`, the session default every agent and harness runs (STEWRD-CAP-5), installs `pyforge-mason` beside core, doctor, marshal, steward, herald and scribe, so the front door routes ... (470 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-161)
  After: The `pyforge-guild` environment shall install `pyforge-mason` beside core, doctor, marshal, steward, herald and scribe, so `pyforge mason` and `mason` resolve.
- `STEWRD-CAP-162` (initiative ticket, line 280). Before: `session.py::_seed_kit_findings` reads the kit from the seed check's schema-stable envelope — `result.kit` under `{verb, ok, result}` (marshal FR-123 / NFR-12, Story 12.5) — whatever the ... (343 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-162)
  After: `session.py::_seed_kit_findings` shall read the kit at `result.kit` of `marshal seed check`'s envelope, whatever the exit code.
- `STEWRD-CAP-163` (initiative ticket, line 281). Before: a streaming, sha256-addressed put/get contract over the platform seam, in the chrome every portal already imports — `django_pyforge.object_store` — so a `django-<station>` package, or the ... (447 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-163)
  After: A station shall stream bytes in and out by sha256 key through `django_pyforge.object_store`, a content-addressed contract over the platform seam.
- `STEWRD-CAP-164` (initiative ticket, line 282). Before: the host-scoped resolver (FR-7, `keys.py`) knows the enterprise host, read from `_http.py`'s existing `GITHUB_API_BASE_URL` row (`resolve_github_api_urls`; AD-9, no Steward-owned URL config); `keys.py` still decides only ... (486 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-164)
  After: `steward keys` shall know the GitHub Enterprise host, issuing a read identity for the fleet scan and a PR-draft identity only for an approved proposal.
- `STEWRD-CAP-165` (initiative ticket, line 283). Before: `docs/governance/guild-roster.json` declares `protected_refs`: each entry a full-refname prefix, or with no trailing `/` one exact ref, with a `kind` (`operational-branch`, `preserve-tag`, `archive-tag`, `cutover-tag`, `legacy`), a ... (2975 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-165)
  After: Steward shall declare the protected refs once in `guild-roster.json`, prove the live rulesets match them, and let no session delete what would orphan commits.
- `STEWRD-CAP-166` (initiative ticket, line 284). Before: `docs/governance/ci-surfaces.yaml`, with a JSON Schema beside it, declares every GitHub Actions surface and its local twin (workflow, job, scheduled run, local stage) with its switch, ... (492 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-166)
  After: `docs/governance/ci-surfaces.yaml` shall declare every GitHub Actions surface and its local twin with its switch, switch class and owner.
- `STEWRD-CAP-167` (initiative ticket, line 285). Before: `docs/governance/pin-policy.yaml`, with a JSON Schema beside it, declares every held package once — `hold` (`never-move` | `cap` | `channel` | `exact` | `floor-only`), the clause ... (1058 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-167)
  After: `docs/governance/pin-policy.yaml` shall declare every held package once, so the estate's library and BMAD pins move on one policy-driven, measured, repeatable path.
- `STEWRD-CAP-168` (initiative ticket, line 286). Before: `.github/workflows/pages.yml` is the one Pages workflow and the one `deploy-pages` caller, on this Spec's surface (off `spec-pyforge-herald`'s, which keeps `pages-build`, `pages-check`, `docsite/`, `docs-site/` and `/herald/`), ... (822 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-168)
  After: `.github/workflows/pages.yml` shall be the one Pages workflow and the one `deploy-pages` caller, on steward's surface, with herald keeping the content.
- `STEWRD-CAP-174` (initiative ticket, line 287). Before: the `test` job in `.github/workflows/platform-ci.yml` installs the Playwright Chromium browser for the herald deck viewer check and pulls the browser's system packages through apt only ... (211 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-174)
  After: The `test` job in `platform-ci.yml` shall install Playwright Chromium for the herald viewer check and pull apt packages only when it fails to launch.
- `STEWRD-CAP-175` (initiative ticket, line 288). Before: every pytest lane the preflight and CI run goes under `pytest-xdist` where its tests allow, with the serial remainder named in the task and run ... (597 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-175)
  After: Every pytest lane the preflight and CI run shall go under `pytest-xdist` where its tests allow, the serial remainder running alone after it.
- `STEWRD-CAP-169` (initiative ticket, line 289). Before: The 2026-10-20 session re-decides the marketplace as skills, modules, and agents with four jobs (find, install, create, publish) for a teammate on Claude Code, Cursor, ... (158 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-169)
  After: The reset marketplace shall be a contract on this station: skills, modules and agents with four jobs, find, install, create and publish.
- `STEWRD-CAP-170` (initiative ticket, line 290). Before: `@mason/environment`, `@mason/package`, and `@warden/scan` ship as `SKILL.md` folders under `docs/foundry/marketplace/skills/<scope>/<slug>/`, each with `steps.md`, using commands verified on 2026-10-21, with no `pixi run -e` and no ... (76 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-170)
  After: `@mason/environment`, `@mason/package` and `@warden/scan` shall ship as `SKILL.md` folders under `docs/foundry/marketplace/skills/` with `steps.md` and no `pixi run -e`.
- `STEWRD-CAP-171` (initiative ticket, line 291). Before: `docs/foundry/marketplace/` is the marketplace in this monorepo (no separate repository; teammates use an internal mirror of local-recipes): `skills/<scope>/<slug>/` with `listing.yaml`, `index.yaml` at schema `pyforge.bmad-marketplace/v1` and ... (234 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-171)
  After: `docs/foundry/marketplace/` shall be the marketplace in this monorepo, with `skills/<scope>/<slug>/` folders holding `listing.yaml` and an `index.yaml` at schema `pyforge.bmad-marketplace/v1`.
- `STEWRD-CAP-172` (initiative ticket, line 292). Before: A teammate-facing `bmp` command, whose command set is `prototypes/p1-cli-transcript.md` (search, install from a GitHub release or Artifactory, `skills.lock`, requires checks, adapters only when confirmed, and ... (116 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-172)
  After: A teammate-facing `bmp` command shall find and install skills by sharing the catalog engine, its command set being `prototypes/p1-cli-transcript.md`.
- `STEWRD-CAP-173` (initiative ticket, line 293). Before: The instructions-only lane (no package) and the code-backed lane (a package), and any automation of publish, wait on the Round 0 desk test and the ... (93 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-173)
  After: The instructions-only lane, the code-backed lane and any publish automation shall wait on the Round 0 desk test and the Wizard-of-Oz pilot.

**Text of each id before and after, batch 12:**

- `STEWRD-CAP-176` (initiative ticket, line 294). Before: `steward deploy nic validate|up|kubeconfig|outputs|down` wraps `nic validate|deploy|kubeconfig|outputs|destroy` by subprocess over `src/platform/deploy/nic/<project_name>.yaml`, `down` passing `--auto-approve` (the kill switch and the explicit action are the consent); each ... (590 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-176)
  After: `steward deploy nic` shall bring an NKP cluster up, tear it down and report on it from one tracked config, wrapping the `nic` verbs by subprocess.
- `STEWRD-CAP-177` (initiative ticket, line 295). Before: the config names the packs and their values — `keycloak.hostname`; `nebi.remote.enabled: true` with nebi-pack in namespace `nebi` installed first; `/shared` under three keys, `sharedStorage.enabled` the ... (551 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-177)
  After: `steward deploy nic` shall install nebi-pack, then the data-science pack, from the same config as ArgoCD Applications on the cluster it brings up.
- `STEWRD-CAP-178` (initiative ticket, line 296). Before: a kind config uses `repository.local`; a cloud config uses `repository.existing` on `rxm7706/local-recipes` with `branch: gitops/<project_name>` and `path: gitops/<project_name>`, and `nic` alone writes that branch, under ... (399 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-178)
  After: The GitOps source shall be NIC's local directory on kind, or the monorepo on a branch that only `nic`'s deploy key writes.
- `STEWRD-CAP-179` (initiative ticket, line 297). Before: `contract.md` beside `SPEC.md` records every CLI verb path and flag, every MCP tool name and target of the steward face, every feature-flag key steward reads ... (205 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-179)
  After: `contract.md` shall record every verb, flag, MCP tool, feature-flag key, environment variable and exit code steward exposes, a meta-test failing when the code has more.
- `STEWRD-CAP-180` (initiative ticket, line 298). Before: `restore --drill --backup-path <dir>` restores a custom-format dump into a scratch database and asserts the manifest's row counts through the host's `src/platform/db/postgres_backup.py`; `revoke --sub <id> ... (148 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-180)
  After: `steward restore --drill` and `steward revoke --sub` shall drive the host's own commands and report the host command's result with steward's exit code.
- `STEWRD-CAP-181` (initiative ticket, line 299). Before: `oracle-map.md` beside `SPEC.md` gives one row per capability or contiguous range: the steward source modules that realize it, where its proof runs (`package`, `live-tree`, `platform`, ... (156 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-181)
  After: `oracle-map.md` shall name, for every steward capability, its source modules and proving tests, and for every test module a capability or a reason.
- `STEWRD-CAP-182` (initiative ticket, line 300). Before: `pyforge.steward.root_layout` is the one steward module that states where station packages live in this checkout (`src/shared/packages`) and which repository this estate is (its slug, clone ... (183 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-182)
  After: `pyforge.steward.root_layout` shall be the one module stating where station packages live and which repository this estate is, a test holding the source to it.
- `STEWRD-CAP-183` (initiative ticket, line 301). Before: `steward init [--profile NAME ...] [--class CLASS ...] [--deep] [--list] [--json]` reports, for each chosen profile, whether this machine is ready for that kind of ... (860 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-183)
  After: `steward init` shall report read-only whether this machine is ready for desktop, container or pod work, from a tracked list of checks.
- `STEWRD-CAP-184` (initiative ticket, line 302). Before: the exit codes of doctor's sources, warden's scan, marshal's verbs, marshal's `seed` verb and the detectors aggregator are declared once, by member name and number, ... (233 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-184)
  After: Each verdict module shall read the exit-code domains declared once in `guild-roster.json`'s `exit_code_domains`, by member name and number.
- `STEWRD-CAP-185` (initiative ticket, line 303). Before: a caller can ask any station verb that prints JSON for it with either `--json` or `--format json` and gets the same result. Each of ... (163 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-185)
  After: Every station verb that prints JSON shall accept both `--json` and `--format json` and give the same result.
- `STEWRD-CAP-186` (initiative ticket, line 304). Before: `steward preflight prove-row <DW-id>` judges one deferred-work row resolved as `fixed:` whose resolution line names a test node (spec-pyforge-doctor:DOCTOR-CAP-29 as amended 2026-11-29). It finds the ... (3640 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-186)
  After: `steward preflight prove-row` shall prove that a fixed row's named test fails without the fix, by reverting the fix's hunks in a scratch worktree.
- `STEWRD-CAP-187` (initiative ticket, line 305). Before: `local-recipes` stays defined in `pixi.toml`, with `[feature.local-recipes.dependencies]` under its own name, and no workflow, pixi task, script, tracked config, governance data file or code path ... (230 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-187)
  After: `local-recipes` shall stay defined in `pixi.toml` and be invoked by no workflow, pixi task, script, tracked config, governance data file or code path.
- `STEWRD-CAP-188` (initiative ticket, line 306). Before: the conda-forge-expert scripts, their regression net, the recipe builds and the recipe MCP server run in `cfe`, a slim environment composed from the estate's existing ... (317 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-188)
  After: The conda-forge-expert scripts, recipe builds and recipe MCP server shall run in `cfe`, a slim environment composed from existing features by name.
- `STEWRD-CAP-189` (initiative ticket, line 307). Before: every environment whose dependencies solve with the union environment is a member of one solve-group, `cfe` among them, so a library two members share resolves ... (264 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-189)
  After: Every environment that solves with the union environment shall join one solve-group, so a shared library resolves to one version and build.
- `STEWRD-CAP-190` (initiative ticket, line 308). Before: a recipe build, the recipe generator, the recipe optimizer, the refresh-wave script and the recipe MCP server read the conda-forge pinning file from the prefix ... (132 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-190)
  After: A recipe build and the recipe tools shall read the conda-forge pinning file from the prefix of the environment they run in.
- `STEWRD-CAP-191` (initiative ticket, line 309). Before: every BMAD skill in the repository's skill folders comes from one tracked module set, a file that names each source, its ref and the skills ... (785 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-191)
  After: Every BMAD skill in the skill folders shall come from one tracked module set naming each source, its ref, its skills and its harnesses.
- `STEWRD-CAP-192` (initiative ticket, line 310). Before: `_bmad/config.toml` is what v7 setup writes from one tracked answers file, `docs/governance/bmad-setup-answers.toml`, that holds the five answers of ruling (i) (the design system at `presentations/_design-systems/modernist`, ... (548 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-192)
  After: `_bmad/config.toml` shall be what v7 setup writes from one tracked answers file, `docs/governance/bmad-setup-answers.toml`, holding the five answers of ruling (i).
- `STEWRD-CAP-193` (initiative ticket, line 311). Before: Skill Forge 12 keeps working on a v7 tree. Its module tree `_bmad/skf/` and `_bmad/_config/skf-manifest.yaml`, which v7 setup neither reads nor removes, stay. Skill Forge ... (240 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-193)
  After: Skill Forge 12 shall keep working on a v7 tree, its module tree `_bmad/skf/` staying outside the lock, and each station skill still validating.
- `STEWRD-CAP-194` (initiative ticket, line 312). Before: the estate's planning store is `_bmad-output/program-pyforge/`: a hand-written program container, its `tickets/tickets.toml` with nine initiatives, one for each of the eight stations and `initiative-pyforge-guild` for ... (852 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-194)
  After: The estate's planning store shall be one tracked program tree, `_bmad-output/program-pyforge/`, with nine initiatives, converted by a tracked script.
- `STEWRD-CAP-195` (initiative ticket, line 313). Before: each station's Specs are folded into its initiative ticket by upstream's own fold, and the four governance Specs into the guild initiative's (STEWRD-CAP-194): eighteen Specs ... (1629 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-195)
  After: Every capability shall keep an id, its Spec's prefix and number, that resolves through the fold of each station's Specs into its initiative ticket.
- `STEWRD-CAP-196` (initiative ticket, line 314). Before: the estate moves BMAD by changing the refs in the module set and the `bmad-method` pin in one reviewed change, never by an installer run ... (476 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-196)
  After: The estate shall move BMAD by changing the module set's refs and the `bmad-method` pin in one reviewed change, never by an installer choosing versions.
- `STEWRD-CAP-197` (initiative ticket, line 315). Before: after the conversion no workflow, pixi task, script, tracked config, governance data file, test, skill or persona file names a path of the v6 store ... (448 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-197)
  After: After the conversion, no workflow, pixi task, script, tracked config, test, skill or persona file shall name a path of the v6 store.
- `STEWRD-CAP-198` (initiative ticket, line 316). Before: each of the nine Frames names its seed, and what is derived from it, by paths that exist after the move, and the estate Frame ... (459 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-198)
  After: Each of the nine Frames shall name its seed and what is derived from it by paths that exist after the move.
- `STEWRD-CAP-199` (initiative ticket, line 317). Before: the move reaches `main` as one pull request, and one tracked runbook gives the order around it: the tag `pre-bmad-v7` on `main` at the last ... (1027 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-199)
  After: The move shall reach `main` as one pull request under one tracked runbook, the merge ending the planning freeze and retiring its check.
- `STEWRD-CAP-200` (initiative ticket, line 318). Before: after the move every converted plan, entry and requirement line of the nine initiatives is judged by v7's own rules, the rules new work meets, ... (616 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § STEWRD-CAP-200)
  After: Steward shall rewrite converted history until every converted plan, entry and requirement line passes v7's own rules, clearing no finding by baseline.

**Text of each id before and after, batch 13:**

- `PLTFRM-CAP-1` (initiative ticket, line 319). Before: A cookiecutter-django service with FastAPI integration is the platform's one control plane: `env()`-split settings, health endpoints wired to K8s liveness/readiness probes, mirror endpoints (conda/pypi/registry) parameterized ... (68 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § PLTFRM-CAP-1)
  After: A cookiecutter-django service with FastAPI integration shall be the platform's one control plane, with `env()`-split settings and health endpoints wired to K8s probes.
- `PLTFRM-CAP-2` (initiative ticket, line 320). Before: Pattern A of langflow-django-plugin: ASGI mount forwarding `/api/v1/`, `/health`, `/langflow/`; `langflow_schema` isolation made real via `RunSQL` migration + `LANGFLOW_DATABASE_URL` `search_path` suffix; no local-disk state. Success: ... (49 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § PLTFRM-CAP-2)
  After: Langflow shall join as a pluggable Django application by Pattern A: ASGI mount forwarding `/api/v1/`, `/health` and `/langflow/`, with `langflow_schema` isolation and no local-disk state.
- `PLTFRM-CAP-3` (initiative ticket, line 321). Before: DB-GPT integrates via whichever pattern pap:AD-17's per-engine config switch selects — Pattern A of db-gpt-django-plugin (ASGI-mounted, in-process) by default, or Pattern B (Celery-dispatched sidecar, `docker-compose.yml`-managed) ... (226 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § PLTFRM-CAP-3)
  After: DB-GPT shall integrate through the pattern pap:AD-17's per-engine config switch selects: Pattern A, ASGI-mounted in-process, by default, or Pattern B, a Celery-dispatched sidecar.
- `PLTFRM-CAP-4` (initiative ticket, line 322). Before: Celery over Redis carries LLM/AWEL work (the plugin dreams' Pattern B/D element); workers call the engines in-process or over the internal network, never through the ... (52 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § PLTFRM-CAP-4)
  After: Celery over Redis shall carry LLM and AWEL work, workers calling the engines in-process or over the internal network, never through the public edge.
- `PLTFRM-CAP-5` (initiative ticket, line 323). Before: The platform's environment is a single conda-space solve from mirrored conda-forge (langflow, dbgpt, dbgpt-serve, django + host deps) — pinned, locked, and rendered into the ... (69 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § PLTFRM-CAP-5)
  After: The platform's environment shall be one conda-space solve from mirrored conda-forge, rendered into the container build, with Python 3.14 compatibility a tracked gate.
- `PLTFRM-CAP-6` (initiative ticket, line 324). Before: Every deployment artifact resolves inside the boundary: internal-registry images, mirrored indexes, zero-CDN assets, env/secret-mount credentials (BuildKit `--mount=type=secret` at build time; K8s secrets at run time), ... (49 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § PLTFRM-CAP-6)
  After: Every deployment artifact shall resolve inside the boundary: internal-registry images, mirrored indexes, zero-CDN assets, secret-mounted credentials and internal-CA trust.
- `ACCEL-CAP-1` (initiative ticket, line 325). Before: A named, documented shape — **the accelerator contract** — that any PyForge Django surface renders to. Its clauses: cookiecutter-django base **with FastAPI integration** (an ASGI ... (181 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § ACCEL-CAP-1)
  After: The accelerator contract shall be a named, documented shape that any PyForge Django surface renders to, with a cookiecutter-django base and FastAPI integration.
- `UNIFY-CAP-1` (initiative ticket, line 326). Before: One installable Django app supplies the chrome every station portal mounts — the app switcher, an OIDC-aware base layout, the Modernist theme assets, and the ... (121 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § UNIFY-CAP-1)
  After: `django-pyforge` shall supply, as one installable Django app, the chrome every station portal mounts: app switcher, OIDC-aware layout, theme assets and registration seam.
  `verified` sub-bullet under `UNIFY-CAP-1` (9 words, starting: **verified:** chrome dedup + portal static/template scan live in ...): moves byte for byte to `capabilities-pyforge-steward.md` § UNIFY-CAP-1, after the former-text paragraph.
- `UNIFY-CAP-2` (initiative ticket, line 330). Before: A public front door at `/` whose pages are edited and published without a code deploy, with its admin reachable only through the estate's identity ... (122 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § UNIFY-CAP-2)
  After: A public front door at `/` shall serve pages edited and published without a code deploy, its admin reachable only through the estate's identity provider.
  `verified` sub-bullet under `UNIFY-CAP-2` (11 words, starting: **verified:** Lane-1 ORM publish + `/cms/`→OIDC + `generate.py` absence live in ...): moves byte for byte to `capabilities-pyforge-steward.md` § UNIFY-CAP-2, after the former-text paragraph.
- `UNIFY-CAP-3` (initiative ticket, line 334). Before: Every station is reachable as a Lane 2 application under the one host, so an operator moves between stations without re-authenticating or changing origin. Each ... (158 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § UNIFY-CAP-3)
  After: Every station shall be reachable as a Lane 2 application under the one host, so an operator moves between stations without re-authenticating or changing origin.
  `verified` sub-bullet under `UNIFY-CAP-3` (13 words, starting: **verified:** eight `/stations/<name>/` GETs on one session + host urlconf free of ...): moves byte for byte to `capabilities-pyforge-steward.md` § UNIFY-CAP-3, after the former-text paragraph.
- `UNIFY-CAP-4` (initiative ticket, line 338). Before: Each station exposes its capabilities to programmatic and agent callers over a current-specification MCP endpoint **on the host ASGI** (`POST /stations/<name>/mcp`), with long operations surviving ... (111 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § UNIFY-CAP-4)
  After: Each station shall expose its capabilities to programmatic and agent callers over a current-specification MCP endpoint on the host ASGI, `POST /stations/<name>/mcp`.
  `verified` sub-bullet under `UNIFY-CAP-4` (12 words, starting: **verified:** all eight station MCP faces ship supervisor `start`/`get` over the shared ...): moves byte for byte to `capabilities-pyforge-steward.md` § UNIFY-CAP-4, after the former-text paragraph.
- `UNIFY-CAP-5` (initiative ticket, line 353). Before: A single entry point dispatches `pyforge <station> <noun> <verb>` to the eight existing station CLIs without reimplementing their logic. Success: A generated parity matrix shows ... (47 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § UNIFY-CAP-5)
  After: A single entry point shall dispatch `pyforge <station> <noun> <verb>` to the eight existing station CLIs without reimplementing their logic.
  `verified` sub-bullet under `UNIFY-CAP-5` (10 words, starting: **verified:** CI parity matrix over all station CLIs live in ...): moves byte for byte to `capabilities-pyforge-steward.md` § UNIFY-CAP-5, after the former-text paragraph.
- `UNIFY-CAP-6` (initiative ticket, line 357). Before: Portals reach their station services through a shared client that carries the end user's identity as a signed, audience-bound assertion rather than a trusted header. ... (92 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § UNIFY-CAP-6)
  After: Portals shall reach their station services through a shared client that carries the end user's identity as a signed, audience-bound assertion, not a trusted header.
  `verified` sub-bullet under `UNIFY-CAP-6` (11 words, starting: **verified:** RS256 assertion + `StationHttpClient` + default in-process port live in ...): moves byte for byte to `capabilities-pyforge-steward.md` § UNIFY-CAP-6, after the former-text paragraph.
- `UNIFY-CAP-7` (initiative ticket, line 362). Before: A role-isolated analytical board is reachable through the host at `/stations/atlas/board/`, adopting the estate's secure-dashboard pattern (`filter_by_role`, `AccessDeclaration`, master-dataset cache) rather than a second one. ... (60 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § UNIFY-CAP-7)
  After: A role-isolated analytical board shall be reachable through the host at `/stations/atlas/board/`, adopting the estate's secure-dashboard pattern rather than a second one.
  `verified` sub-bullet under `UNIFY-CAP-7` (10 words, starting: **verified:** fully exercised — role-sliced JSON fixture board live at ...): moves byte for byte to `capabilities-pyforge-steward.md` § UNIFY-CAP-7, after the former-text paragraph.
- `UNIFY-CAP-8` (initiative ticket, line 368). Before: A durable event backbone carries structured events between stations, with consumer groups, poison-message quarantine, and a ceiling on cascade depth. Success: A poisoned event lands ... (89 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § UNIFY-CAP-8)
  After: A durable event backbone shall carry structured events between stations, with consumer groups, poison-message quarantine and a ceiling on cascade depth.
  `verified` sub-bullet under `UNIFY-CAP-8` (7 words, starting: **verified:** DLQ + loop-depth=8 logic live in ...): moves byte for byte to `capabilities-pyforge-steward.md` § UNIFY-CAP-8, after the former-text paragraph.
- `UNIFY-CAP-9` (initiative ticket, line 372). Before: Production schema change flows through one auditable authority, enforced by database privilege rather than by convention, while the application's own tooling remains the place a ... (104 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § UNIFY-CAP-9)
  After: Production schema change shall flow through one auditable authority, enforced by database privilege rather than convention.
  `verified` sub-bullet under `UNIFY-CAP-9` (10 words, starting: **verified:** PostgreSQL CREATE/ALTER/DROP refusal + sqlmigrate extraction gate live in ...): moves byte for byte to `capabilities-pyforge-steward.md` § UNIFY-CAP-9, after the former-text paragraph.
- `UNIFY-CAP-10` (initiative ticket, line 377). Before: A failing dependency degrades its caller instead of cascading, concurrent writers cannot corrupt shared analytical state, validation errors reach the user inline, and a restart ... (70 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § UNIFY-CAP-10)
  After: The platform shall contain failure: a failing dependency degrades its caller, concurrent writers cannot corrupt shared state, and a restart reconciles rather than duplicates.
  `verified` sub-bullet under `UNIFY-CAP-10` (7 words, starting: **verified:** four invariant unit/policy tests pass individually ...): moves byte for byte to `capabilities-pyforge-steward.md` § UNIFY-CAP-10, after the former-text paragraph.
- `UNIFY-CAP-11` (initiative ticket, line 385). Before: The task broker and the cache are separate resources with separate eviction policies, and the web and worker pools scale independently. Success: Filling the cache ... (86 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § UNIFY-CAP-11)
  After: The task broker and the cache shall be separate resources with separate eviction policies, the web and worker pools scaling independently.
  `verified` sub-bullet under `UNIFY-CAP-11` (12 words, starting: **verified:** Helm redis split + eviction policies + HPA rendered live in ...): moves byte for byte to `capabilities-pyforge-steward.md` § UNIFY-CAP-11, after the former-text paragraph.
- `UNIFY-CAP-12` (initiative ticket, line 389). Before: Portal authorization derives from identity-provider roles rather than locally-managed state, and runtime secrets arrive from a secret manager rather than the pod environment. Success: Revoking ... (48 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § UNIFY-CAP-12)
  After: Portal authorization shall derive from identity-provider roles, runtime secrets arriving from a secret manager rather than the pod environment.
  `verified` sub-bullet under `UNIFY-CAP-12` (8 words, starting: **verified:** next-request revoke live only via test hooks ...): moves byte for byte to `capabilities-pyforge-steward.md` § UNIFY-CAP-12, after the former-text paragraph.
- `UNIFY-CAP-13` (initiative ticket, line 394). Before: Django, service and CLI surfaces evaluate feature flags through one vendor-neutral interface, entirely offline. Success: One flag change alters behaviour across all three surfaces with no egress and no redeploy.
  After: Django, service and CLI surfaces shall evaluate feature flags through one vendor-neutral interface, entirely offline.
  `verified` sub-bullet under `UNIFY-CAP-13` (9 words, starting: **verified:** Django+MCP+CLI flag parity + egress block live in ...): moves byte for byte to `capabilities-pyforge-steward.md` § UNIFY-CAP-13, after the former-text paragraph.
- `UNIFY-CAP-14` (initiative ticket, line 398). Before: The knowledge graph gains a durable, concurrent-safe backing store behind its existing port, keeping a local-development path, and an opt-in recall mode beyond pure lexical ... (221 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § UNIFY-CAP-14)
  After: Scribe's knowledge graph shall gain a concurrent-safe durable store behind its `GraphStore` port and an opt-in recall mode beyond lexical overlap.
  `verified` sub-bullet under `UNIFY-CAP-14` (7 words, starting: **verified:** GraphStore ops on flatfile+postgres live in ...): moves byte for byte to `capabilities-pyforge-steward.md` § UNIFY-CAP-14, after the former-text paragraph.
- `UNIFY-CAP-15` (initiative ticket, line 406). Before: Each **03** station capability carries an agent-loadable domain skill encoding how that station's work is actually done, following the shape one station already proves. 01/02 ... (110 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § UNIFY-CAP-15)
  After: Each 03 station capability shall carry an agent-loadable domain skill encoding how that station's work is actually done.
  `verified` sub-bullet under `UNIFY-CAP-15` (7 words, starting: **verified:** 40/40 five-tier structural gate live in ...): moves byte for byte to `capabilities-pyforge-steward.md` § UNIFY-CAP-15, after the former-text paragraph.
- `UNIFY-CAP-16` (initiative ticket, line 410). Before: Each **03** station capability exposes an autonomous persona that acts through that station's own command grammar and service face rather than through ad-hoc tool calls. ... (177 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § UNIFY-CAP-16)
  After: Each 03 station capability shall expose an autonomous persona that acts through that station's own command grammar and service face, not ad-hoc tool calls.
  `verified` sub-bullet under `UNIFY-CAP-16` (9 words, starting: **verified:** CAP-16 persona/skill contract meta-tests live across stations (e.g. ...): moves byte for byte to `capabilities-pyforge-steward.md` § UNIFY-CAP-16, after the former-text paragraph.
- `UNIFY-CAP-17` (initiative ticket, line 414). Before: In-flight execution state — which runs are live, how long they have been going, and the timing history behind them — is published by a ... (120 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § UNIFY-CAP-17)
  After: A supervisor the front door can query shall publish in-flight run state and timing history, not a scrape of an operator's local disk.
  `verified` sub-bullet under `UNIFY-CAP-17` (11 words, starting: **verified:** front-door `/runs/` from `RunState` + no home-dir literals live in ...): moves byte for byte to `capabilities-pyforge-steward.md` § UNIFY-CAP-17, after the former-text paragraph.
- `UNIFY-CAP-18` (initiative ticket, line 431). Before: Eight stations do not invent eight plugin APIs. A shared contract in `pyforge-core` names how a process publishes hook specifications and how a plugin registers ... (198 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § UNIFY-CAP-18)
  After: A shared contract in `pyforge-core` shall name how a process publishes hook specifications and how a plugin registers to implement or replace a layer.
  `verified` sub-bullet under `UNIFY-CAP-18` (11 words, starting: **verified:** shared `pyforge.core.hooks` dummy + parallel-loader refusal + default Warden scan ...): moves byte for byte to `capabilities-pyforge-steward.md` § UNIFY-CAP-18, after the former-text paragraph.

**Text of each id before and after, batch 14:**

- `UNIFY-CAP-19` (initiative ticket, line 344). Before: Analytics, vectors, and agent SQL share one DuckDB engine: live read-only Postgres attach, Kedro-written Parquet cache, `vss` / HNSW. Domain ports stay (Scribe store port, ... (205 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § UNIFY-CAP-19)
  After: Analytics, vectors and agent SQL shall share one DuckDB engine: live read-only Postgres attach, Kedro-written Parquet cache and `vss` HNSW.
  `verified` sub-bullet under `UNIFY-CAP-19` (7 words, starting: **verified:** attach+Parquet+HNSW+plane DSN+duckdb read_only boundary live in ...): moves byte for byte to `capabilities-pyforge-steward.md` § UNIFY-CAP-19, after the former-text paragraph.
- `UNIFY-CAP-20` (initiative ticket, line 350). Before: Each of the seven `start_*` tools that UNIFY-CAP-4 left with no work behind it runs one station CLI verb, fixed per face in one closed ... (209 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § UNIFY-CAP-20)
  After: Each of seven `start_*` tools shall run one station CLI verb, fixed per face in one closed table, the caller passing a validated target.
  `verified` sub-bullet under `UNIFY-CAP-20` (8 words, starting: **verified:** `src/platform/tests/test_station_cli.py` (the table, targets, exit codes, process ...): moves byte for byte to `capabilities-pyforge-steward.md` § UNIFY-CAP-20, after the former-text paragraph.
- `UNIFY-CAP-21` (initiative ticket, line 355). Before: A component that reaches its task broker or result backend over `rediss://` verifies the broker's certificate against the configured trust (the operating system's trust store ... (149 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § UNIFY-CAP-21)
  After: A component that reaches its task broker or result backend over `rediss://` shall verify the broker's certificate against the configured trust.
  `verified` sub-bullet under `UNIFY-CAP-21` (6 words, starting: **verified:** `src/platform/tests/test_broker_tls_verified.py` (composition, the trust tiers, ...): moves byte for byte to `capabilities-pyforge-steward.md` § UNIFY-CAP-21, after the former-text paragraph.
- `CUTOVR-CAP-1` (initiative ticket, line 359). Before: The operator can create `rxm7706/python-foundry` as a fresh, recipe-free, lean-pixi estate with estate-only CI. Success: The clone exists; no `recipes/` directory; the `environment.yaml` export is ... (79 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § CUTOVR-CAP-1)
  After: The operator shall be able to create `rxm7706/python-foundry` as a fresh, recipe-free, lean-pixi estate with estate-only CI.
- `CUTOVR-CAP-2` (initiative ticket, line 360). Before: Every capability of the estate reaches foundry by the mode its capability-ledger row names (`rebuild`, `retire`, `A-only`, `B-only`). Launch is a self-hosting slice: B lands ... (172 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § CUTOVR-CAP-2)
  After: Every capability of the estate shall reach foundry by the mode its capability-ledger row names: `rebuild`, `retire`, `A-only` or `B-only`.
- `CUTOVR-CAP-3` (initiative ticket, line 361). Before: Foundry gains conda-forge-expert by **rebuild from its own Spec** after the flip, using `local-recipes` as the legacy oracle — never by carrying the `.claude/skills/conda-forge-expert` cell ... (79 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § CUTOVR-CAP-3)
  After: Foundry shall gain conda-forge-expert by rebuild from its own Spec after the flip, using `local-recipes` as the legacy oracle.
- `CUTOVR-CAP-4` (initiative ticket, line 362). Before: Recipe work runs from `factory/` with its own `pixi.toml` and lock and a recipes-only CI. Success: `mason recipe build factory/recipes/<r>` matches today's CFE wrap; the ... (46 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § CUTOVR-CAP-4)
  After: Recipe work shall run from `factory/` with its own `pixi.toml` and lock and a recipes-only CI.
- `CUTOVR-CAP-5` (initiative ticket, line 363). Before: Only in-flight and sole-maintainer recipes are carried into the working set. Success: `factory/recipes/` is the working set under a count ceiling asserted against a working-set list, not manifest rows; the 7,855-dir universe is not copied.
  After: Only in-flight and sole-maintainer recipes shall be carried into the working set.
- `CUTOVR-CAP-6` (initiative ticket, line 364). Before: From foundry, `submit` targets staged-recipes or the bot fork and `update` targets the feedstock maintainer-edit path. Success: Later Phase 5: an agent-opened PR never targets ... (41 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § CUTOVR-CAP-6)
  After: From foundry, `submit` shall target staged-recipes or the bot fork and `update` the feedstock maintainer-edit path.
- `CUTOVR-CAP-7` (initiative ticket, line 365). Before: (retired) `local-recipes` was to become read-only history. Success: None — retired by the operator's no-archive ruling (2026-09-25). Two git roots stay live after the `cutover_root` ... (54 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § CUTOVR-CAP-7)
  After: (retired) `local-recipes` shall become read-only history.
- `CUTOVR-CAP-9` (initiative ticket, line 366). Before: The operator sets a mode per capability by the written rules of `spec-foundry-capability-ledger` `modes.md`; `steward cutover plan` generates and validates the ledger from the live ... (153 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § CUTOVR-CAP-9)
  After: `steward cutover plan` shall generate and validate the capability ledger from the live Specs, each capability's mode set by the written rules of `modes.md`.
- `CUTOVR-CAP-8` (initiative ticket, line 367). Before: The operator names, with one flag, the root that writes every Dream, Frame, Spec and the capability ledger; `steward cutover flip` is the cutover and ... (255 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § CUTOVR-CAP-8)
  After: One flag shall name the root that writes every Dream, Frame, Spec and the capability ledger, `steward cutover flip` being the cutover.
- `CUTOVR-CAP-11` (initiative ticket, line 368). Before: The operator can regenerate `pyforge-core`, steward, and marshal in foundry `src/packages/` from Dream plus memlog and the re-derived Spec, against a thin archived-test oracle; a ... (108 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § CUTOVR-CAP-11)
  After: The operator shall regenerate `pyforge-core`, steward and marshal in foundry from Dream plus memlog and the re-derived Spec, against a thin archived-test oracle.
- `CUTOVR-CAP-10` (initiative ticket, line 369). Before: `steward budget` knows the account's GitHub Actions-minutes spend and ceiling, so the foundry dispatch, Marshal's drains and the rebuild harness never run blind into a ... (106 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § CUTOVR-CAP-10)
  After: `steward budget` shall know the account's GitHub Actions-minutes spend and ceiling, so no foundry dispatch, drain or rebuild runs blind into a billing block.
- `CUTOVR-CAP-12` (initiative ticket, line 370). Before: A developer laptop installs `pyforge-foundry-full` and from it alone runs the stations, local recipe generation and builds, tests, lint and the local CI mirrors, and ... (186 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § CUTOVR-CAP-12)
  After: A developer laptop shall install `pyforge-foundry-full` and from it alone run the stations, local recipe generation and builds, tests, lint and the local CI mirrors.
- `CUTOVR-CAP-13` (initiative ticket, line 371). Before: The operator can prove the laptop needs nothing beyond the SBOM, and every gap has an owner. Success: One pixi task run from the SBOM ... (95 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § CUTOVR-CAP-13)
  After: The operator shall be able to prove the laptop needs nothing beyond the SBOM, every gap having an owner.
- `CUTOVR-CAP-14` (initiative ticket, line 372). Before: Operators and Smiths read the A→B cutover's state in one place. Success: `docs-site/src/content/dossier/dossier.yml` (`docsite/content/` until herald Story 43.7, 2026-10-15) carries Estate, Foundation, Synthesis and Verified ... (162 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § CUTOVR-CAP-14)
  After: The dossier shall show operators and Smiths the A→B cutover's state in one place.
- `CUTOVR-CAP-15` (initiative ticket, line 373). Before: Every harness reads first what this repository is and how A and B divide work, then a short behavioural core. Success: `AGENTS.md` opens with A's ... (85 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § CUTOVR-CAP-15)
  After: Every harness shall read first what this repository is and how A and B divide work, then a short behavioural core.
- `REGEN-CAP-1` (initiative ticket, line 374). Before: The operator can freeze a small archived suite that is also the A/B case list for the foundry kernel and the oracle of the Launch ... (84 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § REGEN-CAP-1)
  After: The operator shall freeze a small archived suite that serves as the A/B case list for the foundry kernel and the Launch slice's oracle.
- `REGEN-CAP-2` (initiative ticket, line 375). Before: Foundry gains `station_port`, hooks, and the cutover-root reader as a new leaf under `src/packages/`, rebuilt from Dream plus memlog and the re-derived Spec (a Frame ... (55 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § REGEN-CAP-2)
  After: Foundry shall gain `station_port`, hooks and the cutover-root reader as a new leaf under `src/packages/`, rebuilt from Dream plus memlog and the re-derived Spec.
- `REGEN-CAP-3` (initiative ticket, line 376). Before: `pyforge steward` (provision, workspace, guards, cutover, suite register path) exists as an engine regenerated from Dream plus memlog and the re-derived Spec, with CLI and ... (56 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § REGEN-CAP-3)
  After: `pyforge steward` shall exist in foundry as an engine regenerated from Dream plus memlog and the re-derived Spec, with CLI and MCP.
- `REGEN-CAP-4` (initiative ticket, line 377). Before: `pyforge marshal` cursor-native dispatch exists as an engine regenerated from Dream plus memlog and the re-derived Spec, with CLI and MCP. Success: One dispatch against ... (56 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § REGEN-CAP-4)
  After: `pyforge marshal` cursor-native dispatch shall exist in foundry as an engine regenerated from Dream plus memlog and the re-derived Spec, with CLI and MCP.
- `REGEN-CAP-5` (initiative ticket, line 378). Before: The operator can keep one starting contract across two git roots and compare behavior without copying BMAD trees or code. Success: `ab-sync.md` is in `companions:`; ... (105 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § REGEN-CAP-5)
  After: The operator shall be able to keep one starting contract across two git roots and compare behavior without copying BMAD trees or code.
- `CAPBLT-CAP-1` (initiative ticket, line 379). Before: The operator can classify every live capability as `rebuild`, `retire`, `A-only`, or `B-only` in one tracked file, each mode by a written rule. Success: `docs/foundry/capability-ledger.yaml` ... (173 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § CAPBLT-CAP-1)
  After: The operator shall classify every live capability as `rebuild`, `retire`, `A-only` or `B-only` in one tracked file, each mode by written rule.
- `CAPBLT-CAP-2` (initiative ticket, line 380). Before: `detectors-ci` can refuse unclassified or undated rows using a CAP heading extract, not wholesale SPEC bodies. Success: Unclassified `CAP-N` is HARD; `A-only` without expiry is ... (181 words; the whole text, byte for byte, is at `capabilities-pyforge-steward.md` § CAPBLT-CAP-2)
  After: `detectors-ci` shall refuse unclassified or undated rows using a CAP heading extract, not wholesale SPEC bodies.
- `CAPBLT-CAP-3` (initiative ticket, line 381). Before: A `verified-in-foundry` claim is meaningless without a named case. Success: A ledger row that claims `verified-in-foundry` without a case-list id is HARD; 54.1’s list is the join key; Frame preflight is not a substitute.
  After: A `verified-in-foundry` claim shall name a case, since it is meaningless without one.

**Text of each id before and after, batch 15:**

- `STEWRD-REQ-74` (initiative ticket, line 118). Before: is the next free id.
  After: The PRD shall hold FR-75 as the next free functional-requirement id.
- `STEWRD-CAP-169` (`epic-the-reset-bmad-marketplace-is-a-skill-store-on-t.md`, line 36). Before: the reset marketplace is a contract on this station
  After: The reset marketplace shall be a contract on this station: skills, modules and agents with four jobs, find, install, create and publish.
- `STEWRD-CAP-4` (`epic-every-pre-rule-steward-runtime-capability-sits-b.md`, line 29). Before: `steward budget`: a declared ceiling and an honest spend signal
  After: `steward budget` shall let an operator declare and query a machine-readable resource ceiling and get an honest spend signal, never a fabricated number.
- `STEWRD-CAP-6` (`epic-every-pre-rule-steward-runtime-capability-sits-b.md`, line 30). Before: Frame draft re-grounding: the estate claims conformance the way the draft now asks
  After: The nine Frames shall carry a bare `type: frame`, and `upstream-pin.yaml` names the upstream head SHAs conformed to, re-pinned only with a memlog line.
- `STEWRD-CAP-107` (`epic-every-pre-rule-steward-runtime-capability-sits-b.md`, line 31). Before: `workspace clean` removes merged worktrees, archived rather than deleted
  After: `steward workspace clean` shall remove scratch worktrees whose branch has merged, archiving rather than deleting them, as `bmad-loop clean` does.
- `STEWRD-CAP-108` (`epic-every-pre-rule-steward-runtime-capability-sits-b.md`, line 32). Before: only the worktrees it created; Marshal's loop-homes stay invisible
  After: `ls`, `status` and `clean` shall operate only on the worktrees the tool created, never seeing Marshal's loop-home worktrees.
- `STEWRD-CAP-114` (`epic-every-pre-rule-steward-runtime-capability-sits-b.md`, line 33). Before: the deployment perimeter ships with the pattern
  After: An adopter shall receive a production-shaped runtime: a multi-worker ASGI topology, a container stack with shared cross-worker state, and a TLS-terminating, network-policy-enforcing edge.
- `STEWRD-CAP-154` (`epic-every-pre-rule-steward-runtime-capability-sits-b.md`, line 34). Before: the pre-commit set: attribution lines and un-preflighted pushes are refused by hooks, not prose
  After: `.pre-commit-config.yaml` shall carry a `commit-msg` hook that refuses `Co-Authored-By:` and AI-attribution trailers and a `pre-push` hook that runs `pr-preflight`.
- `STEWRD-CAP-158` (`epic-every-pre-rule-steward-runtime-capability-sits-b.md`, line 35). Before: steward reads `origin/main` and its own branches by their full refs
  After: Every git read of a workspace's recorded source `origin/<b>` shall name the full ref `refs/remotes/origin/<b>`.
- `STEWRD-CAP-154` (`epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas.md`, line 27). Before: the pre-commit set: attribution lines and un-preflighted pushes are refused by hooks, not prose
  After: `.pre-commit-config.yaml` shall carry a `commit-msg` hook that refuses `Co-Authored-By:` and AI-attribution trailers and a `pre-push` hook that runs `pr-preflight`.
- `STEWRD-CAP-159` (`epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas.md`, line 28). Before: the preflight answers in under a minute
  After: `pr-preflight` shall run the lanes CI's own rules select for the branch's diff, concurrently, and answer in under a minute.
- `STEWRD-CAP-166` (`epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas.md`, line 29). Before: every CI surface the operator can pause is declared once, switched by one convention, visible in one place and judged
  After: `docs/governance/ci-surfaces.yaml` shall declare every GitHub Actions surface and its local twin with its switch, switch class and owner.
- `STEWRD-CAP-174` (`epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas.md`, line 30). Before: the Platform CI test job's time budget covers what it does on a slow runner, and it installs only what its runner image lacks
  After: The `test` job in `platform-ci.yml` shall install Playwright Chromium for the herald viewer check and pull apt packages only when it fails to launch.
- `STEWRD-CAP-175` (`epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas.md`, line 31). Before: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves
  After: Every pytest lane the preflight and CI run shall go under `pytest-xdist` where its tests allow, the serial remainder running alone after it.
- `CORE-CAP-8` (`epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas.md`, line 32). Before: the floor is enforced where the build happens.
  After: The conformance suite shall run on every PR that touches the shared surface or any `pyforge-*` package.
- `SCRIBE-CAP-36` (`epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas.md`, line 33). Before: The imported team-memory index lists hubs, and no record is a landing receipt
  After: The imported team-memory index shall list one line per hub, never a landing receipt.
- `STEWRD-CAP-1` (`epic-an-nkp-cluster-with-the-data-science-pack-runs-f.md`, line 25). Before: `steward keys`: one CLI for the credential lifecycle, host-gated
  After: `steward keys` shall let an operator issue, scope, rotate, audit, inventory and revoke credentials, with the `JFROG_API_KEY` leak closed by a named regression test.
- `STEWRD-CAP-3` (`epic-an-nkp-cluster-with-the-data-science-pack-runs-f.md`, line 26). Before: `steward provision`: materialize, list and verify any named pixi environment
  After: `steward provision` shall let an operator or an unattended bmad-loop session materialize and list any named pixi environment or runner and verify the `environment.yaml` sync gate.
- `STEWRD-CAP-56` (`epic-an-nkp-cluster-with-the-data-science-pack-runs-f.md`, line 27). Before: Package the Nebari / Nebi lineage where missing
  After: A Mason `conda-forge-expert` lane shall build local recipes for `nebari-infrastructure-core` and, if the registry is adopted, the `frames` client.
- `STEWRD-CAP-62` (`epic-an-nkp-cluster-with-the-data-science-pack-runs-f.md`, line 28). Before: Cluster bring-up + registry posture (→ Story 12.4)
  After: Steward shall document a reproducible OpenShift Local bring-up, from Podman Desktop's CRC extension to Running with `oc` authenticated and the internal-registry push pattern.
- `STEWRD-CAP-65` (`epic-an-nkp-cluster-with-the-data-science-pack-runs-f.md`, line 29). Before: Tier-3 attended verification (→ Story 12.7)
  After: `helm install` on the live cluster shall prove Route admission, SCC enforcement, PVC binding and postgres and redis images under an SCC-assigned UID.
- `STEWRD-CAP-129` (`epic-an-nkp-cluster-with-the-data-science-pack-runs-f.md`, line 30). Before: credentials never enter image layers
  After: `age` identity files shall arrive as Podman secrets tmpfs-mounted at run time, `_http.py` routing staying env-var-only.
- `STEWRD-CAP-176` (`epic-an-nkp-cluster-with-the-data-science-pack-runs-f.md`, line 31). Before: an NKP cluster is brought up, torn down and reported from one tracked config through `steward deploy nic`
  After: `steward deploy nic` shall bring an NKP cluster up, tear it down and report on it from one tracked config, wrapping the `nic` verbs by subprocess.
- `STEWRD-CAP-177` (`epic-an-nkp-cluster-with-the-data-science-pack-runs-f.md`, line 32). Before: nebi-pack, then the data-science pack, install from the same config as ArgoCD Applications on the cluster CAP-176 brings up
  After: `steward deploy nic` shall install nebi-pack, then the data-science pack, from the same config as ArgoCD Applications on the cluster it brings up.
- `STEWRD-CAP-178` (`epic-an-nkp-cluster-with-the-data-science-pack-runs-f.md`, line 33). Before: the GitOps source is NIC's local directory on kind, or the monorepo on a branch only `nic`'s deploy key writes
  After: The GitOps source shall be NIC's local directory on kind, or the monorepo on a branch that only `nic`'s deploy key writes.
- `STEWRD-CAP-165` (`epic-the-session-hook-reaches-every-first-class-harne.md`, line 39). Before: the protected refs are declared once, the live rulesets are proven to match, and no session deletes what would orphan commits
  After: Steward shall declare the protected refs once in `guild-roster.json`, prove the live rulesets match them, and let no session delete what would orphan commits.
- `STEWRD-CAP-183` (`epic-the-session-hook-reaches-every-first-class-harne.md`, line 40). Before: one read-only verb says whether this machine can do desktop, container or pod work, from a tracked list of checks
  After: `steward init` shall report read-only whether this machine is ready for desktop, container or pod work, from a tracked list of checks.
- `CORE-CAP-15` (`epic-the-session-hook-reaches-every-first-class-harne.md`, line 41). Before: the loop-home root resolves in one leaf function.
  After: `pyforge.core.loop_home` shall resolve the loop-home root in one leaf function.
- `MARSHL-CAP-306` (`epic-the-session-hook-reaches-every-first-class-harne.md`, line 42). Before: an unattended dispatch runs only on a harness whose deny hook is live-verified
  After: An unattended dispatch shall run only on a harness whose deny hook is live-verified.
- `MASON-CAP-25` (`epic-the-session-hook-reaches-every-first-class-harne.md`, line 43). Before: MCP surface
  After: `conda_forge_server.py` shall expose recipe-authoring, atlas and scanning tools to agent sessions.
- `SCRIBE-CAP-27` (`epic-the-session-hook-reaches-every-first-class-harne.md`, line 44). Before: The session contract reaches every harness from one file
  After: `AGENTS.md` shall carry the session contract that reaches every harness, from one file.
- `STEWRD-CAP-11` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 43). Before: Custom-surface reconciliation
  After: After apply, the BMAD upgrade shall detect clobbered repo-custom surfaces, and on v7 fail by name instead of re-applying.
- `STEWRD-CAP-15` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 44). Before: Custom-module awareness
  After: The BMAD apply shall treat Skill Forge as a custom module outside the lock, keeping its bytes and laying its skill folders under `.agents/skills/`.
- `STEWRD-CAP-16` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 45). Before: Local-customization scan and re-apply
  After: Before apply, the BMAD upgrade shall list customized installer-owned files, and after apply re-apply each by three-way merge, flagging conflicts.
- `STEWRD-CAP-26` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 46). Before: Suite metapackage (2026-09-01)
  After: One `bmad-suite` conda metapackage and canonical manifest shall install every active channel product at upstream-aligned pins.
- `STEWRD-CAP-40` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 47). Before: Canonical suite manifest
  After: `recipes/bmad-suite/suite-members.yaml` shall list every channel product by conda name, marking `deprecated: true` the packages removed from SelfExplainML.
- `STEWRD-CAP-41` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 48). Before: Metapackage recipe
  After: `recipes/bmad-suite/recipe.yaml` shall be a `noarch: generic` metapackage whose `requirements.run` pins each active manifest member at `>=` the resolved upstream version.
- `STEWRD-CAP-104` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 49). Before: `workspace start` creates a scratch worktree on a new branch
  After: `steward workspace start` shall create a worktree at a conventional scratch path on a new branch off the given source, record it and print the path.
- `STEWRD-CAP-117` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 50). Before: estate catalog and config
  After: Estate listings shall be edited in git, with backends and sources named in config so ship path and feed swap without a rewrite.
- `STEWRD-CAP-124` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 51). Before: `bmad-module-template` is an authoring tool, never an installed skill
  After: `bmad-module-template` shall be an authoring tool, never an installed skill.
- `STEWRD-CAP-146` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 52). Before: one query engine over every station's tracked ledger
  After: One engine, `SprintLedgerQueryEngine`, shall let an operator, agent or dashboard filter and inspect story and epic telemetry across the tracked ledgers of all eight stations.
- `STEWRD-CAP-151` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 53). Before: `pyforge-foundry-full`: the fleet's whole dependency closure is one locked artifact
  After: `pixi.toml` shall declare `pyforge-foundry-full` as the union of every PyForge feature, so the fleet's whole dependency closure is one locked artifact.
- `STEWRD-CAP-153` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 54). Before: lint and types gate the ten `pyforge-*` packages, locally and on the runners alike
  After: Lint and types shall gate the ten `pyforge-*` packages, locally and on the runners alike, through `[tool.ruff]` and `[tool.mypy]` on py314 targets.
- `STEWRD-CAP-165` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 55). Before: the protected refs are declared once, the live rulesets are proven to match, and no session deletes what would orphan commits
  After: Steward shall declare the protected refs once in `guild-roster.json`, prove the live rulesets match them, and let no session delete what would orphan commits.
- `STEWRD-CAP-167` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 56). Before: the estate's library and BMAD pins move on one policy-driven, measured, repeatable path
  After: `docs/governance/pin-policy.yaml` shall declare every held package once, so the estate's library and BMAD pins move on one policy-driven, measured, repeatable path.
- `STEWRD-CAP-175` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 57). Before: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves
  After: Every pytest lane the preflight and CI run shall go under `pytest-xdist` where its tests allow, the serial remainder running alone after it.
- `STEWRD-CAP-181` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 58). Before: every capability names its source modules and the tests that prove it, and every test names a capability
  After: `oracle-map.md` shall name, for every steward capability, its source modules and proving tests, and for every test module a capability or a reason.
- `STEWRD-CAP-189` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 59). Before: the environments that can share a solve do, and none of them drifts
  After: Every environment that solves with the union environment shall join one solve-group, so a shared library resolves to one version and build.
- `STEWRD-CAP-191` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 60). Before: the installed BMAD skills are what a tracked lock says
  After: Every BMAD skill in the skill folders shall come from one tracked module set naming each source, its ref, its skills and its harnesses.
- `STEWRD-CAP-192` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 61). Before: v7 setup's answers, the cleaned `_bmad/` and every override are the estate's on purpose
  After: `_bmad/config.toml` shall be what v7 setup writes from one tracked answers file, `docs/governance/bmad-setup-answers.toml`, holding the five answers of ruling (i).
- `STEWRD-CAP-193` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 62). Before: Skill Forge runs beside v7, and a station skill still validates
  After: Skill Forge 12 shall keep working on a v7 tree, its module tree `_bmad/skf/` staying outside the lock, and each station skill still validating.
- `STEWRD-CAP-194` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 63). Before: the planning store is one tracked program tree, converted by a tracked script
  After: The estate's planning store shall be one tracked program tree, `_bmad-output/program-pyforge/`, with nine initiatives, converted by a tracked script.
- `STEWRD-CAP-195` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 64). Before: every capability keeps an id that resolves, through the fold
  After: Every capability shall keep an id, its Spec's prefix and number, that resolves through the fold of each station's Specs into its initiative ticket.
- `STEWRD-CAP-196` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 65). Before: a BMAD move on v7 is a change of pinned refs, judged before and after
  After: The estate shall move BMAD by changing the module set's refs and the `bmad-method` pin in one reviewed change, never by an installer choosing versions.
- `STEWRD-CAP-197` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 66). Before: nothing tracked names a v6 planning path outside dated records
  After: After the conversion, no workflow, pixi task, script, tracked config, test, skill or persona file shall name a path of the v6 store.
- `STEWRD-CAP-198` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 67). Before: the Frames, the foundry seed and the capability ledger name what the v7 store holds
  After: Each of the nine Frames shall name its seed and what is derived from it by paths that exist after the move.
- `STEWRD-CAP-199` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 68). Before: the cutover has an order, and the way back is run before it is needed
  After: The move shall reach `main` as one pull request under one tracked runbook, the merge ending the planning freeze and retiring its check.
- `DOCTOR-CAP-18` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 69). Before: the `verified:` line, rendered per CAP
  After: The check shall render a capability's `verified:` line beside it and report a `shipped` or `realized` capability that carries none.
- `DOCTOR-CAP-88` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 70). Before: `spec-surface` names a Spec surface glob that matches nothing
  After: `spec-surface` shall name a Spec `surface:` glob that matches nothing.
- `MARSHL-CAP-310` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 71). Before: marshal's rules for a build session are overrides and gates, never edits to the installed skill
  After: Marshal's rules for a build session shall be overrides and gates, never edits to the installed skill.
- `STEWRD-CAP-194` (`epic-steward-s-converted-history-and-the-guild-initia.md`, line 35). Before: the planning store is one tracked program tree, converted by a tracked script
  After: The estate's planning store shall be one tracked program tree, `_bmad-output/program-pyforge/`, with nine initiatives, converted by a tracked script.
- `STEWRD-CAP-195` (`epic-steward-s-converted-history-and-the-guild-initia.md`, line 36). Before: every capability keeps an id that resolves, through the fold
  After: Every capability shall keep an id, its Spec's prefix and number, that resolves through the fold of each station's Specs into its initiative ticket.
- `STEWRD-CAP-200` (`epic-steward-s-converted-history-and-the-guild-initia.md`, line 37). Before: converted history is rewritten until it passes v7's rules
  After: Steward shall rewrite converted history until every converted plan, entry and requirement line passes v7's own rules, clearing no finding by baseline.

**Text of the id after the correction, batch 17:**

- `STEWRD-CAP-199` (initiative ticket, line 317). Before (batch 12): The move shall reach `main` as one pull request under one tracked runbook, the merge ending the planning freeze and retiring its check.
  After: The move shall reach `main` as one pull request under one tracked runbook, the merge ending the planning freeze and retiring its check (DW-steward-165-9).
  Companion: `capabilities-pyforge-steward.md` § STEWRD-CAP-199 is the former text, nothing added.

**Text of the ids after review round 1, batch 18** (the separate review's findings L1 and L2; each decision entry is on the initiative's memlog before the line):

- `STEWRD-CAP-150` (initiative ticket, line 268). Before (batch 10): Every story the engine returns shall carry a `next` field: `done`, `running`, `ready` or `waits on S-x.y`.
  After: Every story the engine returns shall carry a `next` field: `done`, `running`, `ready`, `waits on S-x.y`, `blocked` or `?`.
  The former text in `capabilities-pyforge-steward.md` § STEWRD-CAP-150 lists `blocked` and `?` too; the companion is unchanged.
- `UNIFY-CAP-10` (initiative ticket, line 335). Before (batch 13): The platform shall contain failure: a failing dependency degrades its caller, concurrent writers cannot corrupt shared state, and a restart reconciles rather than duplicates.
  After: The platform shall contain failure: failing dependencies degrade callers, concurrent writers cannot corrupt shared state, validation errors reach users inline, restarts reconcile without duplicating.
  The former text in `capabilities-pyforge-steward.md` § UNIFY-CAP-10 names four invariants; the clause named three. The companion is unchanged. The line's copies in Epics `epic-stations-tell-each-other-things`, `epic-agents-survive-run-state-is-a-service` and `epic-failure-stays-contained` (put there by Story 166.2's cover restore) take the new text; the decision entry names them.
- `STEWRD-CAP-199` (`epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md`, line 68). Before (batch 15): The move shall reach `main` as one pull request under one tracked runbook, the merge ending the planning freeze and retiring its check.
  After: The move shall reach `main` as one pull request under one tracked runbook, the merge ending the planning freeze and retiring its check (DW-steward-165-9).
  The initiative line gained the suffix in batch 17; the Epic copy now equals it, with its own decision entry.

Left as they are: the nine Epic lines of other stations' capabilities (judgment call 4) are re-synced by the lead after the lanes merge (review finding L3).
