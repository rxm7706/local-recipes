---
title: "mason's requirement lines pass spec lint, each changed through bmad-agent-po"
type: chore
ticket: 1
status: done
created: '2026-12-18'
story: 52-1-mason-s-requirement-lines-pass-spec-lint-each-changed-through-bmad-agent-po
spec: spec-pyforge-mason
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-mason-s-converted-history-passes-v7-s-rules/epic-mason-s-converted-history-passes-v7-s-rules.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/bmad_spec_lint/spec_lint.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py
  - _bmad-output/projects/pyforge-doctor/CHAIN-CURRENCY-RUNBOOK.md
  - docs/dreams/pyforge-steward.md
---

# Plan: mason's requirement lines pass spec lint (Story 52.1, STEWRD-CAP-200)

## Intent

**Problem:** the conversion of 2026-12 carried each of mason's 101 requirement lines over as the text it had in the PRD
(`MASON-REQ-1` to `MASON-REQ-64`, provenance `FR-1` to `FR-64`: the FR's heading, a noun phrase with a `← MASON-CAP-n`
arrow) or in the folded Spec (`MASON-CAP-1` to `MASON-CAP-37`, intent and success in one line, seven of them with a
`verified` sub-bullet). v7's linter, `_bmad/method/scripts/spec_lint.py`, reads each as one EARS clause: one `shall`,
at most 25 words, a named actor. Doctor's `spec-lint` source (doctor Story 83.11) reports 160 findings for mason in
4 files.

**Approach:** the session path of operator ruling 2026-12-18 (dg), 'One PR, subagent lanes (Recommended)', on lane
branch `v7c-mason`, with the treatments the warden pilot and rulings (dl) and (dm) settled. Each line changes through
`bmad-agent-po` (Sofia, rendered by `_bmad/scripts/render_skill.py`): one `(decision by claude)` entry per changed line
on mason's `.memlog.md` first, naming the id and carrying the new text, then the line itself, id, provenance and `←`
arrow kept, in the same commit.

- **Heading lines (64 `MASON-REQ-n`).** Each line is the PRD's `#### FR-n` heading (verbatim), a noun phrase with no
  verb. It becomes one EARS clause that states the FR's requirement (its verb and object from the FR's statement and
  consequences), the `← MASON-CAP-n` arrow kept at the end. The examples, defaults, flag names and notes the clause
  leaves out stay verbatim at the PRD's `FR-n`, unchanged (ruling (dl)). `MASON-REQ-1` (line 30) and `MASON-REQ-58`
  (line 87) hold text the fold took from the PRD's register paragraphs, not from FR-1 and FR-58; each is restored from
  the FR's definition in the PRD (`#### FR-1`, line 169; `#### FR-58`, line 2397) with its own decision entry.
- **Capability lines (37 `MASON-CAP-n`).** Each becomes one intent clause, prefix and id kept, and its former text after
  the `- MASON-CAP-n: ` prefix moves byte for byte into the new companion
  `capabilities-pyforge-mason/capabilities-pyforge-mason.md`, under `## MASON-CAP-n` (ruling (dm)). The companion joins
  the initiative ticket's `companions:` and References, and this Story's `surface`. A capability marked
  `(retired, never built)` or `(retired, campaign closed)` keeps that mark in its clause.
- **`verified` sub-bullets (7, under `MASON-CAP-1` to `MASON-CAP-7`).** The linter reads each indented `- **verified:**`
  bullet of the Requirements section as a requirement line of its own (134 to 291 words). Each is a 2026-09-11
  re-verification record, not a requirement. It moves byte for byte into the companion, into its capability's own
  `## MASON-CAP-n` section after the former-text paragraph and one blank line, where doctor's `capability_effect` reads a `verified:`
  line. (The first commit put them in a last section, 'Verification records of 2026-09-11'; the lead moved them on 2026-12-18, and the
  decision entries of the day name that section. A `Surface reconcile` event on the memlog records the move.) Each has its own
  decision entry.
- **Other tickets' lines (6).** Epic 52's own `STEWRD-CAP-200` line, the four lines of the cutover-seam Epic's
  Requirements (`MASON-CAP-19`, `MASON-CAP-21`, `MASON-CAP-36`, `CUTOVR-CAP-4`) and the one line of the sentinel-key
  Epic's Requirements (`MASON-CAP-32`) change in their own files, each decision on the initiative's memlog (these Epics
  keep none), the `MASON-CAP-n` lines as the initiative's own clause.

A line whose rewrite would drop a clause of its text or would have to become several lines is not rewritten: it is
named below with its file and line, and the question goes to the operator (the Story's "Rewrite fails" and "One becomes
several" clauses).

## Boundaries & Constraints

**Always:** the id and the `(FR-n)` provenance of each line kept; the `← <PREFIX>-CAP-n` arrow kept where the line has
one (doctor's `one-chain` and `board` sources read it); the decision entry before the line; the PRD's own `FR-n` text
unchanged (it is the requirement's source; `prd-pyforge-mason-2026-07-25.md` holds every `FR-1` to `FR-64`); each
capability's former text byte for byte in the companion.

**Never:** a change to `spec_lint.py`, doctor's source, a baseline or an exemption; a minted, split or renumbered id;
another plan's `status` or any plan's `baseline_revision`; a Dream, an `archive/` or `archive-v6/` file; mason's code.

## Acceptance Criteria

The story file's twenty-two EARS clauses
(`story-mason-s-requirement-lines-pass-spec-lint-each-changed-throug.md`, section Requirements) are the criteria;
this plan does not restate them. Each is checked under Verification and its evidence is in Result.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-mason pyforge-mason-test` -- expected: exit 0

**Manual checks:**

- `uv run --no-cache _bmad/method/scripts/spec_lint.py --fail-on-findings <the files doctor's source hands for mason>`
  exits 0 (the files: `store.lint_tickets(root, "mason")`).
- `pixi run --frozen -e pyforge-guild spec-lint-check` prints no `pyforge-mason` warn.
- `tickets.py trace initiative-pyforge-mason` declares the same 101 ids before and after.
- `pixi run --frozen -e pyforge-mason pyforge-mason-live-test` exits 0.
- `pixi run --frozen -e pyforge-guild chain-currency-sweep-check -- --project pyforge-mason`,
  `memlog-fidelity-check` and `v6-planning-path-check` exit 0; scribe's `test_spec_not_behind_memlog.py` passes.
- Each capability's former text in the companion equals the line's former text byte for byte (a script compares the
  text at `9bab3a0565` with the companion).
- `git diff 9bab3a0565 -- _bmad/method/scripts/spec_lint.py src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py`
  is empty.

## Result

**Starting count, read 2026-12-18 at `9bab3a0565` (the lane's base):** doctor's source hands 54 files for mason (the
initiative ticket, 51 epic tickets, Epic 52's and this Story's file); the linter checks 6 and skips 48 (done epics).
160 findings: `ears-missing-pattern` 114, `ste-sentence-length` 44, `ste-vague-qualifier` 2.

| File | `ears-missing-pattern` | `ste-sentence-length` | `ste-vague-qualifier` |
| --- | --- | --- | --- |
| `initiative-pyforge-mason.md` (64 `MASON-REQ` lines, 37 `MASON-CAP` lines and 7 `verified` sub-bullets, lines 30 to 137) | 108 | 44 | 2 (the `verified` sub-bullets of `MASON-CAP-1` and `MASON-CAP-3`) |
| `epic-mason-s-cutover-seam-the-native-factory-island-b.md` (lines 34 to 37) | 4 | 0 | 0 |
| `epic-twelve-recipes-lose-conda-recipe-manager-s-leake.md` (line 38) | 1 | 0 | 0 |
| `epic-mason-s-converted-history-passes-v7-s-rules.md` (line 46, `STEWRD-CAP-200`) | 1 | 0 | 0 |

The ids `tickets.py trace` declares at the start: 101 (`MASON-REQ-1` to `MASON-REQ-64`, `MASON-CAP-1` to
`MASON-CAP-37`), 23 uncovered, no dangling cover, no covers drift.

**Readers of a line's wording** (checked before the first batch):

- Mason's own suite (`src/shared/packages/pyforge-mason/tests/`) names `MASON-CAP-n` and `FR-n` in docstrings and
  comments only; no test reads a line of the initiative ticket. `contract.md` is read by `test_public_contract.py`, and
  this Story does not touch it.
- doctor's `one_chain.py` (`fr-without-cap`) reads each `- <id> (FR-n): <text>` line as `- FR-n: <text>` and its `←`
  arrow (`_parse_arrow` takes the text after the first `←` up to the first ` — `, ` - `, `: `, `(` or `|`), so every
  rewritten line keeps its arrow as the last element, as the line had it. Mason's start state: `fr-arrow-no-title-overlap`
  warn for `FR-24` and `FR-28`.
- doctor's `capability_ledger.py` splits a `MASON-CAP-n` line at `Success:`; the heading it compares comes from
  `docs/foundry/capability-id-map.yaml`, not from the line. Start state: ok (969 extracts match 969 rows).
  Doctor Story 84.6 teaches it to read the companion.
- doctor's `capability_effect.py` (`iter_capability_verified_rows`) reads the last `verified:` line of each capability
  line's detail (the sub-bullets under it) and warns `capability-effect-verified` only for a Spec whose status is
  `shipped`, `realized` or `done`. Mason's initiative status is `in-progress`, so moving the seven `verified` sub-bullets
  to the companion raises no finding now; a reader of the companion would be needed if the initiative reached a
  terminal status. Question for the lead, in the report.
- doctor's `chain_completeness` (start state: fail, 8 capability lines that no epic or entry covers: `MASON-CAP-9`,
  `10`, `11`, `12`, `13`, `15`, `20`, `26`): Story 52.2's concern.
- scribe's `test_spec_not_behind_memlog.py`: a memlog entry newer than the last change of the requirement lines puts
  the ticket behind, so each batch's entries and lines land in one commit and no memlog entry follows the last line change.
- `scripts/bmad_v7_fold_check.py` compares the fold's words with its source, but it is a one-shot check
  (`DETECTOR = None`), not run on the live tree.

**Batches:** each row below is one commit; the text of each id before and after is in the section after it.

| Batch | Commit | Lines | Findings after (rule: count) |
| --- | --- | --- | --- |
| 1 | `5aabe7b0b5` | `MASON-REQ-1` to `MASON-REQ-24` and Epic 52's one line: 24 heading lines (`MASON-REQ-1` restored from FR-1) and the foreign line | 135 (`ears-missing-pattern` 89, `ste-sentence-length` 44, `ste-vague-qualifier` 2): initiative ticket 130, cutover-seam Epic 4, sentinel-key Epic 1; Epic 52's ticket 0 |
| 2 | `a131ad6297` | `MASON-REQ-25` to `MASON-REQ-50`: 26 heading lines | 109 (`ears-missing-pattern` 63, `ste-sentence-length` 44, `ste-vague-qualifier` 2): initiative ticket 104, cutover-seam Epic 4, sentinel-key Epic 1 |
| 3 | `9b1daaa455` | `MASON-REQ-51` to `MASON-REQ-64` (`MASON-REQ-58` restored from FR-58) and the five lines of the cutover-seam and sentinel-key Epics | 90 (`ears-missing-pattern` 44, `ste-sentence-length` 44, `ste-vague-qualifier` 2): initiative ticket 90, the two Epics 0; the 90 are the 37 `MASON-CAP` lines and the 7 `verified` sub-bullets |
| 4 | `dcf3a27678` | `MASON-CAP-1` to `MASON-CAP-7` and their seven `verified` sub-bullets: the capabilities companion is written (all 37 capabilities and the 7 verified bullets, byte for byte) and joins `companions:` and References | 60 (`ears-missing-pattern` 30, `ste-sentence-length` 30): the 30 `MASON-CAP-8` to `MASON-CAP-37` lines |
| 5 | `2cc4793cf8` | `MASON-CAP-8` to `MASON-CAP-22`: 15 capability lines (`MASON-CAP-8` to `MASON-CAP-13` keep their mark `(retired, never built)`, `MASON-CAP-14` to `MASON-CAP-17` `(retired, campaign closed)`) | 30 (`ears-missing-pattern` 15, `ste-sentence-length` 15): the 15 `MASON-CAP-23` to `MASON-CAP-37` lines |
| 6 | `69b78f86cc` | `MASON-CAP-23` to `MASON-CAP-37`: 15 capability lines; the last line change, with the two Self-validate `event` entries | 0: doctor's source reads 54 files and the linter checks 6 |
| 7 | `9d26526615` | Chain currency: the PRD and the architecture re-stamped to 2026-12-18 with a `## Currency reconciliation — 2026-12-18` section each, and a `- Validation 2026-12-18` line in Epic 52's Notes (the sweep read exit 0 before it, the Spec stage 2026-12-18 against the PRD's 2026-12-17, inside the two-day window) | 0 |
| 8 | `8863f991bd` | `MASON-CAP-23`: the clause names conda-forge-expert as the actor, as the capability's routing text says (the separate review's low finding of 2026-12-19) | 0 |

**Count at the end:** 0. `spec_lint.py --fail-on-findings` over the 54 files doctor's `spec-lint` source reads for mason
exits 0 (the linter checks 6 of them and skips 48 done epics), and `pixi run --frozen -e pyforge-guild spec-lint-check`
reports `pyforge-mason: no lint finding in 7 ticket files (48 the linter skips)`. No batch is open.

**What the readers showed after the last batch (read at the Story's last line change):**

- `tickets.py trace` declares the same 101 ids as at `9bab3a0565` (a script compares the two JSON outputs), 23 uncovered
  (the same ids): `MASON-REQ-51` to `MASON-REQ-64`, `MASON-CAP-9`, `10`, `11`, `12`, `13`, `15`, `20`, `25`, `26`. They are
  Story 52.2's.
- `capability-ledger` (doctor source): ok, 969 live extracts against 969 rows, as at the start.
- `capability-effect`: no change in mason's rows (the `verified` reader warns only for a Spec whose status is `shipped`,
  `realized` or `done`; the initiative's is `in-progress`).
- `chain-completeness`: fail, the same 8 capability lines that no epic or entry covers (Story 52.2's).
- `fr-without-cap`, advisory only (`fr-arrow-no-title-overlap`, a warn): `pyforge-mason` reads 25 FRs that share no content word
  with the capability they cite, against 4 at the start (`FR-24` and `FR-28`). The reader judges the FR against the capability's
  title, intent and success text read from the line, and a capability line is now one intent clause; the former text is in the
  companion, which the reader does not yet read. Doctor Story 84.6 teaches it to. Question for the lead, in the lane report.
- Plans touched with no `baseline_revision`: this plan only. No other plan's `status` changed.

**Checks, exit codes read from each command on the lane head at the last line change (`69b78f86cc`; the commit after it moves
only the PRD, the architecture and Epic 52's Notes):**

| Check | Exit |
| --- | --- |
| `uv run --no-cache _bmad/method/scripts/spec_lint.py --fail-on-findings <the 54 files>` | 0 |
| `pixi run --frozen -e pyforge-guild chain-currency-sweep-check -- --project pyforge-mason` | 0 |
| `pixi run --frozen -e pyforge-guild memlog-fidelity-check` | 0 |
| `pixi run --frozen -e pyforge-guild v6-planning-path-check` | 0 |
| `pixi run --frozen -e pyforge-mason pyforge-mason-test` | 0 (1,807 passed, 86 deselected) |
| `pixi run --frozen -e pyforge-mason pyforge-mason-live-test` | 0 (the station has the task) |
| `pixi run --frozen -e pyforge-scribe python -m pytest -q .../test_spec_not_behind_memlog.py` | 0 (26 passed) |
| `pixi run --frozen -e pyforge-guild spec-lint-check` (advisory) | 0, no `pyforge-mason` warn |

The two checks that read the companion against the base: `build_companion.py --verify` (scratch tool) rebuilds the companion
from `git show 9bab3a0565:<initiative ticket>` and finds it equal, and each of the 37 capabilities and 7 `verified` bullets
is present byte for byte.

Plans touched with no `baseline_revision`: this plan only.

**Text of each id before and after, batch 1:**

- `MASON-REQ-1` (initiative ticket, line 30). Before: … FR-64 since 2026-11-10, the later ones registered in the dated Currency reconciliation sections).
  After: Mason shall invoke CFE only through `pyforge.mason.cfe`. ← MASON-CAP-1
- `MASON-REQ-2` (initiative ticket, line 31). Before: CFE root resolution chain ← MASON-CAP-1
  After: Mason shall resolve the CFE root through an ordered chain of flag, environment variable and upward walk, the first match winning. ← MASON-CAP-1
- `MASON-REQ-3` (initiative ticket, line 32). Before: Interpreter selection ← MASON-CAP-1
  After: Mason shall select the interpreter that runs CFE scripts in the order flag, environment variable, `sys.executable`. ← MASON-CAP-1
- `MASON-REQ-4` (initiative ticket, line 33). Before: Typed invocation result ← MASON-CAP-1
  After: Mason shall return every CFE invocation as a structured result carrying the return code, stdout, stderr and any parsed JSON body. ← MASON-CAP-1
- `MASON-REQ-5` (initiative ticket, line 34). Before: Degradation ← MASON-CAP-1
  After: WHEN the CFE root is unresolvable, `mason recipe` shall exit non-zero naming the four resolution steps while `mason package` and `mason environment` run unaffected. ← MASON-CAP-1
- `MASON-REQ-6` (initiative ticket, line 35). Before: Credential isolation ← MASON-CAP-1
  After: Mason shall neither read, hold nor forward CFE's credential environment, leaving credentials to the inherited process environment. ← MASON-CAP-1
- `MASON-REQ-7` (initiative ticket, line 36). Before: `mason recipe new` ← MASON-CAP-2
  After: `mason recipe new` shall generate a v1 `recipe.yaml` at a user-specified path from a PyPI, GitHub, CRAN or npm upstream source. ← MASON-CAP-2
- `MASON-REQ-8` (initiative ticket, line 37). Before: `mason recipe validate` ← MASON-CAP-2
  After: `mason recipe validate` shall exit non-zero on any CFE validation failure and render CFE's finding identifiers verbatim. ← MASON-CAP-2
- `MASON-REQ-9` (initiative ticket, line 38). Before: `mason recipe build` ← MASON-CAP-2
  After: `mason recipe build` shall build a recipe on the host platform natively by default, with a Docker build only behind an explicit flag. ← MASON-CAP-2
- `MASON-REQ-10` (initiative ticket, line 39). Before: `mason recipe diagnose` ← MASON-CAP-2
  After: `mason recipe diagnose` shall give a failed build's cause and proposed fix from CFE's analyzer, and say so when CFE finds none. ← MASON-CAP-2
- `MASON-REQ-11` (initiative ticket, line 40). Before: `mason recipe optimize` ← MASON-CAP-2
  After: `mason recipe optimize` shall give recipe-quality findings with CFE's check codes preserved verbatim. ← MASON-CAP-2
- `MASON-REQ-12` (initiative ticket, line 41). Before: `mason recipe scan` ← MASON-CAP-2
  After: `mason recipe scan` shall scan a recipe's dependency set for vulnerabilities through CFE, applying no severity policy of its own. ← MASON-CAP-2
- `MASON-REQ-13` (initiative ticket, line 42). Before: `mason recipe submit` ← MASON-CAP-2
  After: `mason recipe submit` shall open a staged-recipes pull request only on an explicit confirming flag, planning a dry run by default, and return a ship receipt. ← MASON-CAP-2
- `MASON-REQ-14` (initiative ticket, line 43). Before: `mason recipe update` ← MASON-CAP-2
  After: `mason recipe update` shall update an existing recipe to a newer upstream version, showing the computed plan instead of writing under `--dry-run`. ← MASON-CAP-2
- `MASON-REQ-15` (initiative ticket, line 44). Before: `mason package build` ← MASON-CAP-3
  After: `mason package build` shall build a wheel, an sdist and a `.conda` artifact from a project, report their paths and upload nothing. ← MASON-CAP-3
- `MASON-REQ-16` (initiative ticket, line 45). Before: `mason package ship` and the target vocabulary ← MASON-CAP-3
  After: `mason package ship` shall ship built artifacts to the `pypi`, `pypi-test`, `conda-forge` and `channel:<name>` targets, rejecting any other target and listing the valid set. ← MASON-CAP-3
- `MASON-REQ-17` (initiative ticket, line 46). Before: Asymmetric ship reporting ← MASON-CAP-3
  After: Mason shall report each ship target as `terminal` or `pending`, never reporting a queued conda-forge pull request as success. ← MASON-CAP-3
- `MASON-REQ-18` (initiative ticket, line 47). Before: Partial-failure semantics ← MASON-CAP-3
  After: Mason shall attempt each ship target independently, so one target's failure never blocks the others, and skip an already-terminal target on retry. ← MASON-CAP-3
- `MASON-REQ-19` (initiative ticket, line 48). Before: Dry-run by default for shipping ← MASON-CAP-3
  After: `mason package ship` shall plan and print without uploading unless a confirming flag is given, naming every target, artifact and destination. ← MASON-CAP-3
- `MASON-REQ-20` (initiative ticket, line 49). Before: Credential handling ← MASON-CAP-3
  After: Mason shall read upload credentials from the environment, detect a missing one before any build, and never write one to disk or a receipt. ← MASON-CAP-3
- `MASON-REQ-21` (initiative ticket, line 50). Before: `--target` project shapes ← MASON-CAP-3
  After: `--target` shall accept `library`, the v1 default, and reject any other value with a message naming `library` as the v1 set. ← MASON-CAP-3
- `MASON-REQ-22` (initiative ticket, line 51). Before: Version consistency check ← MASON-CAP-3
  After: Mason shall abort a ship before any upload, showing both values, when the wheel version and the conda package version disagree. ← MASON-CAP-3
- `MASON-REQ-23` (initiative ticket, line 52). Before: Recipe sourcing for `conda-forge` shipping ← MASON-CAP-3
  After: Mason shall ship to `conda-forge` only from a recipe in a CFE-co-located repository, failing that target alone when either precondition is unmet. ← MASON-CAP-3
- `MASON-REQ-24` (initiative ticket, line 53). Before: Self-hosting ← MASON-CAP-3
  After: Mason shall ship Mason itself, publishing to `pypi-test` first and to `pypi` only after that rehearsal passes. ← MASON-CAP-3
- `STEWRD-CAP-200` (Epic 52's ticket, line 46). Before: converted history is rewritten until it passes v7's rules
  After: this Epic shall rewrite mason's converted history until it passes v7's rules

**Text of each id before and after, batch 2:**

- `MASON-REQ-25` (initiative ticket, line 54). Before: `mason environment lock` ← MASON-CAP-4
  After: `mason environment lock` shall produce a lockfile from a project's dependency manifests by delegating solving to an engine, implementing no resolution itself. ← MASON-CAP-4
- `MASON-REQ-26` (initiative ticket, line 55). Before: Manifest discovery ← MASON-CAP-4
  After: Mason shall discover a project's `pyproject.toml`, `environment.yml`, `requirements*.txt` and `pixi.toml` manifests, list them before solving, and let explicit paths override discovery. ← MASON-CAP-4
- `MASON-REQ-27` (initiative ticket, line 56). Before: Platform targeting ← MASON-CAP-4
  After: `mason environment lock` shall accept a repeatable `--platform` flag and report the engine's default platforms when none is given. ← MASON-CAP-4
- `MASON-REQ-28` (initiative ticket, line 57). Before: Lock verification ← MASON-CAP-4
  After: `mason environment check` shall exit non-zero when a lockfile is stale relative to its manifests, and emit JSON under `--format json`. ← MASON-CAP-4
- `MASON-REQ-29` (initiative ticket, line 58). Before: Engine reporting ← MASON-CAP-4
  After: Mason shall name the engine that produced a lock and its version in output, and in the lockfile's provenance where the format allows. ← MASON-CAP-4
- `MASON-REQ-30` (initiative ticket, line 59). Before: Noun-verb command structure ← MASON-CAP-5
  After: Mason shall print a noun's verbs and exit non-zero when `mason <noun>` has no verb, except for `mason package --ship`. ← MASON-CAP-5
- `MASON-REQ-31` (initiative ticket, line 60). Before: Dual output format ← MASON-CAP-5
  After: Mason shall accept `--format text` and `--format json` on every command, writing exactly one JSON document or nothing to stdout under `json`. ← MASON-CAP-5
- `MASON-REQ-32` (initiative ticket, line 61). Before: Exit-code contract ← MASON-CAP-5
  After: Mason shall exit `0` on success, `1` on failure, `2` on a usage error, `3` when CFE is unavailable and `130` when interrupted. ← MASON-CAP-5
- `MASON-REQ-33` (initiative ticket, line 62). Before: Structured errors ← MASON-CAP-5
  After: Mason shall report every anticipated failure as a typed error with a stable identifier and an actionable message, never as a raw traceback. ← MASON-CAP-5
- `MASON-REQ-34` (initiative ticket, line 63). Before: `mason self-check` ← MASON-CAP-5
  After: `mason self-check` shall report Mason's version, the CFE root and its resolution step, the interpreter and each engine, exiting `0` when non-CFE verbs work. ← MASON-CAP-5
- `MASON-REQ-35` (initiative ticket, line 64). Before: Global flags ← MASON-CAP-5
  After: Mason shall accept `--cfe-root`, `--cfe-python`, `--cfe-timeout`, `--format`, `--verbose` and `--quiet` on every command, requiring none. ← MASON-CAP-5
- `MASON-REQ-36` (initiative ticket, line 65). Before: Workspace member layout ← MASON-CAP-6
  After: The Mason package shall live at `src/shared/packages/pyforge-mason/` with a `[package]` table, no `[workspace]` table and a PEP-420 namespace package. ← MASON-CAP-6
- `MASON-REQ-37` (initiative ticket, line 66). Before: Dual-artifact build ← MASON-CAP-6
  After: One `pyproject.toml` shall drive both a `.conda` build through `pixi-build-python` and a wheel plus sdist build through `python -m build`. ← MASON-CAP-6
- `MASON-REQ-38` (initiative ticket, line 67). Before: Console entry point ← MASON-CAP-6
  After: The `mason` console entry point shall run `pyforge.mason.cli:main` and report the installed distribution version under `--version`. ← MASON-CAP-6
- `MASON-REQ-39` (initiative ticket, line 68). Before: Root workspace wiring ← MASON-CAP-6
  After: The root workspace shall carry a path dependency to the member in `[feature.pyforge-mason.dependencies]` and a `pyforge-mason` environment with `no-default-feature`. ← MASON-CAP-6
- `MASON-REQ-40` (initiative ticket, line 69). Before: Engine provisioning ← MASON-CAP-6
  After: Mason shall provision its engines as conda run-dependencies with version ranges that in-code constants mirror under a meta-test, fetching nothing at runtime. ← MASON-CAP-6
- `MASON-REQ-41` (initiative ticket, line 70). Before: Lean dependency set ← MASON-CAP-6
  After: The Mason wheel shall list only the dependencies that `pyforge.mason` imports, with no CLI framework and any sibling-package dependency an optional extra. ← MASON-CAP-6
- `MASON-REQ-42` (initiative ticket, line 71). Before: No recipe knowledge in Mason ← MASON-CAP-7
  After: A meta-test, proven by planted violations, shall assert that `pyforge/mason/` holds no CFE gotcha identifier, policy constant, pin table or recipe-format field default. ← MASON-CAP-7
- `MASON-REQ-43` (initiative ticket, line 72). Before: Adapter is the sole CFE caller ← MASON-CAP-7
  After: A meta-test shall assert that no module outside `pyforge/mason/cfe.py` references a CFE path or script name. ← MASON-CAP-7
- `MASON-REQ-44` (initiative ticket, line 73). Before: Non-CFE verbs are independent ← MASON-CAP-7
  After: A meta-test shall run every `mason package` and `mason environment` verb with the CFE root unresolvable, allowing exactly one named exception, the `conda-forge` ship target. ← MASON-CAP-7
- `MASON-REQ-45` (initiative ticket, line 74). Before: No CFE surface modification by implementation work ← MASON-CAP-7
  After: Mason's implementation commits shall leave CFE's skill, scripts and server file unchanged, except the closing Rule-2 retrospective's one commit. ← MASON-CAP-7
- `MASON-REQ-46` (initiative ticket, line 75). Before: Delegation-fidelity test ← MASON-CAP-7
  After: A delegation-fidelity test shall match Mason's result for a representative recipe operation against the direct CFE result, skipping when no CFE root resolves. ← MASON-CAP-7
- `MASON-REQ-47` (initiative ticket, line 76). Before: Closing Rule-2 retrospective ← MASON-CAP-7
  After: The effort shall close with a Rule-2 retrospective that lands edits to the conda-forge-expert skill and a dated `CHANGELOG.md` entry with a semver bump. ← MASON-CAP-7
- `MASON-REQ-48` (initiative ticket, line 77). Before: Configuration surface ← MASON-CAP-5, MASON-CAP-1, MASON-CAP-36
  After: Mason shall expose each runtime knob as a flag and an environment variable, resolved flag, environment, default, with no configuration file. ← MASON-CAP-5, MASON-CAP-1, MASON-CAP-36
- `MASON-REQ-49` (initiative ticket, line 78). Before: Logging and child-output handling ← MASON-CAP-5, MASON-CAP-2
  After: Mason shall log through `logging` to stderr only and stream long operations' child stderr to the user's stderr, leaving stdout to the result. ← MASON-CAP-5, MASON-CAP-2
- `MASON-REQ-50` (initiative ticket, line 79). Before: Rehearsal before an irreversible publish ← MASON-CAP-3
  After: The `pypi-test` target shall upload to TestPyPI through the code path of `pypi`, so a user can rehearse the irreversible `pypi` publish. ← MASON-CAP-3

**Text of each id before and after, batch 3:**

- `MASON-REQ-51` (initiative ticket, line 80). Before: Mason has its own skills, and conda-forge-expert is one of them ← MASON-CAP-29
  After: Mason shall give an agent six skills: the station skill `pyforge-mason`, two craft skills, two campaign skills and `conda-forge-expert`, the recipe skill. ← MASON-CAP-29
- `MASON-REQ-52` (initiative ticket, line 81). Before: No station or environment caps pixi ← MASON-CAP-30
  After: Every pixi dependency spec in the workspace shall be a floor, holding no environment below the pixi the rest of the workspace resolves. ← MASON-CAP-30
- `MASON-REQ-53` (initiative ticket, line 82). Before: Mason packages the intake toolchain ← MASON-CAP-31
  After: Mason shall package `git-pkgs`, `forge`, `gitgres`, `opengrep` and `pptxgenjs-plus-jsx` as local conda recipes that each build green on linux-64. ← MASON-CAP-31
- `MASON-REQ-54` (initiative ticket, line 83). Before: No recipe carries a converter's leaked Python object, and CFE's validation refuses one ← MASON-CAP-32
  After: CFE's validation shall refuse a `recipe.yaml` carrying a converter's leaked Python object, keeping the recipe corpus free of one. ← MASON-CAP-32
- `MASON-REQ-55` (initiative ticket, line 84). Before: CFE's generator asks instead of guessing, a mismatched copyleft licence is refused, and a negative corpus keeps each check honest ← MASON-CAP-33
  After: CFE shall ask instead of guessing at six generator guess points, refuse a mismatched copyleft licence and keep a negative corpus proving each check. ← MASON-CAP-33
- `MASON-REQ-56` (initiative ticket, line 85). Before: The CFE host-gate tests give the same verdict in any developer shell ← MASON-CAP-34
  After: The CFE host-gate tests shall give the same verdict whichever mirror or tool environment variables a developer's shell exports. ← MASON-CAP-34
- `MASON-REQ-57` (initiative ticket, line 86). Before: Every feedstock `rxm7706` can modify has a local recipe at its published version ← MASON-CAP-35
  After: Every feedstock `rxm7706` can modify shall have a local recipe at its published version, refreshed by one story per track against a live-counted scope. ← MASON-CAP-35
- `MASON-REQ-58` (initiative ticket, line 87). Before: to FR-62 realize the two new capabilities and the two amended ones. FR-63 and FR-64 backfill the two rebuild
  After: `mason recipe build factory/recipes/<r>` shall build a factory-island recipe with the native build. ← MASON-CAP-36
- `MASON-REQ-59` (initiative ticket, line 88). Before: Mason's three sockets hold their contracts ← MASON-CAP-37
  After: Mason's build-engine hook, air-gap distribution registry and boot re-index shall each hold their contract. ← MASON-CAP-37
- `MASON-REQ-60` (initiative ticket, line 89). Before: Mason's public contract is written down and held to the code ← MASON-CAP-5
  After: Mason's suite shall fail when the CLI paths, environment variables, exit codes, error identifiers or MCP names differ between the code and `contract.md`. ← MASON-CAP-5
- `MASON-REQ-61` (initiative ticket, line 90). Before: Mason's suite runs as a package half and a live-tree half ← MASON-CAP-7, spec-pyforge-steward:STEWRD-CAP-175
  After: Mason's suite shall split into a package half that reads only the package and a live-tree half that holds every repository-reading module. ← MASON-CAP-7, spec-pyforge-steward:STEWRD-CAP-175
- `MASON-REQ-62` (initiative ticket, line 91). Before: Mason's adapters pass only what the wrapped scripts declare ← MASON-CAP-7
  After: Mason's adapters shall pass a wrapped script only options it declares, and name only scripts that exist at the resolved CFE root. ← MASON-CAP-7
- `MASON-REQ-63` (initiative ticket, line 92). Before: Every Containerfile follows the one pixi base-layer convention ← MASON-CAP-27
  After: Every git-tracked Containerfile shall follow the estate's one pixi base-layer convention, with pinned `FROM` tags and no credential-shaped `ENV` key. ← MASON-CAP-27
- `MASON-REQ-64` (initiative ticket, line 93). Before: The recipe workflows pick changed recipes from the full remote-tracking ref ← MASON-CAP-28
  After: The four recipe build workflows shall diff the changed-recipe set from the full remote-tracking ref `refs/remotes/origin/<base>`. ← MASON-CAP-28
- `MASON-CAP-19` (cutover-seam Epic's ticket, line 34). Before: per-recipe internal metadata
  After: Every local recipe shall carry the `cfe-*` block, stripped on push.
- `MASON-CAP-21` (cutover-seam Epic's ticket, line 35). Before: the generated catalog
  After: `failure-catalog.yaml` shall derive from SKILL.md gotchas with greppable signatures and `enforced_by:` pointers.
- `MASON-CAP-36` (cutover-seam Epic's ticket, line 36). Before: `mason recipe build` builds a factory-island recipe natively from either root
  After: `mason recipe build` shall build a factory-island recipe, named `factory/recipes/<r>` or `./factory/recipes/<r>`, natively from either root.
- `CUTOVR-CAP-4` (cutover-seam Epic's ticket, line 37). Before: Factory island (Phase 3).
  After: Recipe work shall run from `factory/` with its own `pixi.toml` and lock and a recipes-only CI.
- `MASON-CAP-32` (sentinel-key Epic's ticket, line 38). Before: Twelve recipes lose conda-recipe-manager's leaked sentinel key, and CFE's validation refuses the next one
  After: Twelve recipes shall lose conda-recipe-manager's leaked sentinel key, and CFE's validation refuses the next one.

**Text of each id before and after, batch 4:**

- `MASON-CAP-1` (initiative ticket, line 94). Before: A single module is the entire boundary between Mason and the packaging machinery it wraps, so the wrap decision is enforceable rather than aspirational. Success: ... (141 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-1)
  After: A single module shall be the entire boundary between Mason and the packaging machinery it wraps, so the wrap decision is enforceable rather than aspirational.
- `MASON-CAP-2` (initiative ticket, line 96). Before: A user carries a package through the whole conda-forge recipe lifecycle — generate, validate, build, diagnose, optimize, scan, submit, update — through Mason's verbs, with ... (247 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-2)
  After: A user shall carry a package through the whole conda-forge recipe lifecycle, from generate to update, through Mason's verbs, with all packaging judgement delegated.
- `MASON-CAP-3` (initiative ticket, line 98). Before: A user builds a library's artifacts and ships them to PyPI, a conda channel, and conda-forge in one motion — with a receipt that tells ... (178 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-3)
  After: Mason shall build a library's artifacts and ship them to PyPI, a conda channel and conda-forge, with a receipt telling done from queued.
- `MASON-CAP-4` (initiative ticket, line 100). Before: A user resolves a project's mixed conda and pip dependency sets into a single lockfile, and can ask in CI whether that lockfile has gone ... (109 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-4)
  After: Mason shall let a user resolve a project's mixed conda and pip dependency sets into one lockfile and check in CI whether it is stale.
- `MASON-CAP-5` (initiative ticket, line 102). Before: Mason presents one coherent public surface — a noun-verb command tree with both human and machine output, a stable exit-code contract, structured errors, and the ... (423 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-5)
  After: Mason shall present one coherent public surface: a noun-verb command tree, human and machine output, a stable exit-code contract, structured errors and truthful self-diagnosis.
- `MASON-CAP-6` (initiative ticket, line 104). Before: Mason ships the way its siblings ship, so the capability finally leaves the repository it was invented in. Success: One project manifest drives both a ... (115 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-6)
  After: Mason shall ship the way its siblings ship, so the capability leaves the repository it was invented in.
- `MASON-CAP-7` (initiative ticket, line 106). Before: The product's central guarantee — that Mason wraps the packaging capability and never forks it — is verified by tests rather than asserted by documentation, ... (322 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-7)
  After: Tests shall verify, not documentation assert, that Mason wraps the packaging capability and never forks it, and the effort closes by improving the wrapped skill.
- `MASON-CAP-1` `verified` sub-bullet (initiative ticket, the line under `MASON-CAP-1`). Before: - **verified:** 2026-09-11 — PASS — mechanical re-verification at HEAD 9d882c3ea0d: `pytest tests/meta/test_adapter_sole_caller.py tests/unit/test_resolve.py tests/unit/test_cfe.py tests/meta/test_credential_isolation.py` — 425 ... (155 words). After: the line leaves the Requirements section; the whole line, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-1, after its former-text paragraph.
- `MASON-CAP-2` `verified` sub-bullet (initiative ticket, the line under `MASON-CAP-2`). Before: - **verified:** 2026-09-11 — PARTIAL (one claim does not hold as written) — mechanical re-verification at HEAD 9d882c3ea0d: ... (266 words). After: the line leaves the Requirements section; the whole line, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-2, after its former-text paragraph.
- `MASON-CAP-3` `verified` sub-bullet (initiative ticket, the line under `MASON-CAP-3`). Before: - **verified:** 2026-09-11 — PASS (1 real environment bug found and fixed this pass) — mechanical re-verification at ... (314 words). After: the line leaves the Requirements section; the whole line, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-3, after its former-text paragraph.
- `MASON-CAP-4` `verified` sub-bullet (initiative ticket, the line under `MASON-CAP-4`). Before: - **verified:** 2026-09-11 — PASS — mechanical re-verification at HEAD 9d882c3ea0d: `pytest tests/unit/test_environment.py tests/unit/test_engines_condalock.py` — 65 passed. `discover_manifests()` ... (122 words). After: the line leaves the Requirements section; the whole line, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-4, after its former-text paragraph.
- `MASON-CAP-5` `verified` sub-bullet (initiative ticket, the line under `MASON-CAP-5`). Before: - **verified:** 2026-09-11 — PASS — mechanical re-verification at HEAD 9d882c3ea0d: `pytest tests/unit/test_cli.py tests/meta/test_exit_code_ownership.py tests/unit/test_doctor.py tests/meta/test_render_ownership.py tests/unit/test_exit_codes.py` — ... (155 words). After: the line leaves the Requirements section; the whole line, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-5, after its former-text paragraph.
- `MASON-CAP-6` `verified` sub-bullet (initiative ticket, the line under `MASON-CAP-6`). Before: - **verified:** 2026-09-11 — PARTIAL (one claim does not hold as written, reconciled below) — mechanical re-verification at ... (251 words). After: the line leaves the Requirements section; the whole line, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-6, after its former-text paragraph.
- `MASON-CAP-7` `verified` sub-bullet (initiative ticket, the line under `MASON-CAP-7`). Before: - **verified:** 2026-09-11 — PASS — mechanical re-verification at HEAD 9d882c3ea0d: `pytest tests/meta/test_no_recipe_knowledge.py tests/meta/test_cfe_independence.py tests/meta/test_capability_tiers.py` — 86 passed, ... (229 words). After: the line leaves the Requirements section; the whole line, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-7, after its former-text paragraph.

**Text of each id before and after, batch 5:**

- `MASON-CAP-8` (initiative ticket, line 101). Before: The image renders decks using a bundled, air-gap-buildable Chromium, with zero reachable public CDN at build or runtime. Success: `playwright-with-chromium` builds, validates, is scanned, and ... (94 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-8)
  After: The image shall render decks using a bundled, air-gap-buildable Chromium, with zero reachable public CDN at build or runtime (retired, never built).
- `MASON-CAP-9` (initiative ticket, line 102). Before: The image renders AI-generated slide content into an editable `.pptx` (image-overlay + extracted-text-shapes fidelity — Decisions Log Q1) carrying a real `docProps/thumbnail.jpeg`, replacing the opaque ... (111 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-9)
  After: The image shall render AI-generated slide content into an editable `.pptx` with a real `docProps/thumbnail.jpeg`, using clean-room components (retired, never built).
- `MASON-CAP-10` (initiative ticket, line 103). Before: The deployed app selects among three OpenAI-compatible LLM tiers (Tier 1 external corporate proxy, Tier 2 in-cluster `llama.cpp` sidecar, Tier 3 init-container GGUF fetch) purely ... (114 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-10)
  After: The deployed app shall select among three OpenAI-compatible LLM tiers purely via one env-var contract (retired, never built).
- `MASON-CAP-11` (initiative ticket, line 104). Before: The five confirmed recipes assemble into one pixi-locked, reproducibly-buildable OCI image, carrying a pre-wired, default-off memory-subsystem feature flag, with SBOM generation and signed attestation as ... (116 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-11)
  After: The five confirmed recipes shall assemble into one pixi-locked, reproducibly-buildable OCI image with SBOM generation and signed attestation (retired, never built).
- `MASON-CAP-12` (initiative ticket, line 105). Before: The image deploys via a standard Helm chart on OpenShift with Restricted-SCC-compatible defaults, ships a versioned `/metrics` schema artifact, and gives day-0/day-2 operators preflight, smoke, ... (110 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-12)
  After: The image shall deploy via a standard Helm chart on OpenShift with Restricted-SCC-compatible defaults and a versioned `/metrics` schema artifact (retired, never built).
- `MASON-CAP-13` (initiative ticket, line 106). Before: Recipe-maintainers get a weekly, non-build-blocking drift-detection harness comparing current upstream Presenton against the captured Fixture Set 1 baseline, filing an auto-issue on breaking drift, in ... (117 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-13)
  After: Recipe-maintainers shall get a weekly, non-build-blocking drift-detection harness comparing current upstream Presenton against the Fixture Set 1 baseline (retired, never built).
- `MASON-CAP-14` (initiative ticket, line 107). Before: Before any brief is written, `skf-analyze-source` runs against the live skill (`.agents/skills/conda-forge-expert/`) to confirm or correct the Dream's hypothesized seams (recipe-authoring · atlas-intelligence · project-scanning/MCP) ... (146 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-14)
  After: `skf-analyze-source` shall run against the live skill before any brief, to confirm the Dream's hypothesized seams and produce the authoritative slice map (retired, campaign closed).
- `MASON-CAP-15` (initiative ticket, line 108). Before: The recipe-generation slice — `scripts/recipe-generator.py` and its satellites, the `generate_recipe_from_pypi` / `update_recipe_from_github` MCP tools, their wrappers and pixi tasks, plus the generator's knowledge (G54 source-decision ... (192 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-15)
  After: The recipe-generation slice shall be compiled as a Skill-Forge-authored replacement and parallel-validated while the live original stays authoritative (retired, campaign closed).
- `MASON-CAP-16` (initiative ticket, line 109). Before: Parallel-run's two killers — silent divergence between the live original and the replacement, and an end cutover that never comes (the atlas outcome) — are ... (215 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-16)
  After: A repo detector, `scripts/cfe_rebuild_guard_check.py`, shall make parallel-run's silent divergence and a never-arriving cutover structurally impossible (retired, campaign closed).
- `MASON-CAP-17` (initiative ticket, line 110). Before: The multi-slice sequence is tracked by `skf-campaign`'s file-based state with resume, so the effort behaves like a `bmad-loop` run — interruptible, resumable, auditable — rather ... (136 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-17)
  After: `skf-campaign`'s file-based state shall track the multi-slice sequence with resume, so the effort is interruptible, resumable and auditable (retired, campaign closed).
- `MASON-CAP-18` (initiative ticket, line 111). Before: Every `recipes/<name>/` is a faithful, buildable mirror edited first, built locally, then pushed. Success: The local-mirror-first rule holds; the repo-wide recipe.yaml parse audit stays green. ... (55 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-18)
  After: Every `recipes/<name>/` shall be a faithful, buildable mirror, edited first, built locally, then pushed.
- `MASON-CAP-19` (initiative ticket, line 112). Before: Every local recipe carries the `cfe-*` block, stripped on push. Success: The cfe meta-tests stay green; strip is verified on pushed artifacts. [routing] The `cfe-*` ... (63 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-19)
  After: Every local recipe shall carry the `cfe-*` block, stripped on push.
- `MASON-CAP-20` (initiative ticket, line 113). Before: Refresh, platform expansion, and failure remediation run as parameterized waves. Success: Each wave's evidence lands in the owning workflow spec's Worked Examples / Current State. [routing] Its waves run through Mason's campaign skills (MASON-CAP-29) and conda-forge-expert, A-only until the flip.
  After: Refresh, platform expansion and failure remediation shall run as parameterized waves.
- `MASON-CAP-21` (initiative ticket, line 114). Before: `failure-catalog.yaml` derives from SKILL.md gotchas with greppable signatures and `enforced_by:` pointers. Success: Regeneration is deterministic; hand-editing the catalog is detectably wrong. [routing] The catalog is ... (56 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-21)
  After: `failure-catalog.yaml` shall derive from SKILL.md gotchas with greppable signatures and `enforced_by:` pointers.
- `MASON-CAP-22` (initiative ticket, line 115). Before: Every non-null pointer resolves against the live check surface; catalog↔SKILL.md drift fails CI. Success: Planting a bogus pointer or editing a gotcha without regenerating reds ... (65 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-22)
  After: Every non-null pointer shall resolve against the live check surface, so catalog-to-SKILL.md drift fails CI.

**Text of each id before and after, batch 6:**

- `MASON-CAP-23` (initiative ticket, line 116). Before: The autonomous recipe lifecycle loop specified in conda-forge-expert SKILL.md. Success: The skill's own meta-test suite is green; gates are enforced per SKILL.md. [routing] The loop ... (57 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-23)
  After: Mason shall run the autonomous recipe lifecycle loop specified in conda-forge-expert SKILL.md.
- `MASON-CAP-24` (initiative ticket, line 117). Before: `cf_atlas.db` answers what to work on, whether it is safe, and what depends on it. Success: Ground-truth facts match BMAD artifacts; read CLIs answer offline. ... (63 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-24)
  After: `cf_atlas.db` shall answer what to work on, whether it is safe, and what depends on it.
- `MASON-CAP-25` (initiative ticket, line 118). Before: `conda_forge_server.py` exposes recipe-authoring, atlas, and scanning tools to agent sessions. Success: Tool count and schemas match `reference/mcp-tools.md`. [routing] The server is `.claude/tools/conda_forge_server.py`, conda-forge-expert's MCP face, ... (54 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-25)
  After: `conda_forge_server.py` shall expose recipe-authoring, atlas and scanning tools to agent sessions.
- `MASON-CAP-26` (initiative ticket, line 119). Before: Every conda-forge effort ends with a Rule-2 retro that lands skill edits plus a CHANGELOG semver entry. Success: A governed edit without a CHANGELOG move ... (63 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-26)
  After: Every conda-forge effort shall end with a Rule-2 retro that lands skill edits plus a CHANGELOG semver entry.
- `MASON-CAP-27` (initiative ticket, line 120). Before: One pixi base-layer convention across the estate Containerfiles. Success: The convention is written and guarded; shipped Containerfiles follow it. [routing] It stays a rebuild capability: the convention's guard is `tests/packaging/test_containerfile_base_layer_convention.py`.
  After: Every estate Containerfile shall follow one pixi base-layer convention.
- `MASON-CAP-28` (initiative ticket, line 121). Before: The four recipe build workflows (`.github/workflows/test-{all,linux,macos,windows}.yml`) diff from `refs/remotes/origin/${{ github.base_ref }}`, never the short `origin/<base>` a pushed tag of that name shadows (their checkout fetches ... (78 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-28)
  After: The four recipe build workflows shall diff from `refs/remotes/origin/${{ github.base_ref }}`, never the short `origin/<base>` that a pushed tag shadows.
- `MASON-CAP-29` (initiative ticket, line 122). Before: Mason's skill tier is six skills: five of its own plus `conda-forge-expert`. `pyforge-mason`, the station skill, is SKF-compiled from `src/shared/packages/pyforge-mason/` like the other seven stations' ... (519 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-29)
  After: Mason's skill tier shall be six skills: the station skill `pyforge-mason`, two craft skills, two campaign skills and `conda-forge-expert`, still the recipe skill.
- `MASON-CAP-30` (initiative ticket, line 123). Before: Pixi is never capped. Every pixi dependency spec in the workspace — the root `pixi.toml` (every feature, target and package table) and each `src/shared/packages/*/pixi.toml` and ... (159 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-30)
  After: Every pixi dependency spec in the workspace shall be a floor with no upper bound, so pixi is never capped.
- `MASON-CAP-31` (initiative ticket, line 124). Before: Mason packages the five tools the 2026-09-28 intake triage named, as local `recipe.yaml` (v1) recipes under `recipes/`. Each is authored through `conda-forge-expert` (Rule 1) and ... (409 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-31)
  After: Mason shall package the five tools of the 2026-09-28 intake triage as local v1 `recipe.yaml` recipes, each ending at a green local linux-64 build.
- `MASON-CAP-32` (initiative ticket, line 125). Before: 12 `recipes/*/recipe.yaml` files carry a mapping key written as `<conda_recipe_manager.types.SentinelType object at 0x…>`: `semgrep`, `boost`, `pyautogui`, `pyobjc-framework-systemconfiguration`, `psycopg2-yugabytedb`, `vc`, `django-pygwalker`, `ctng-compilers`, `StringZilla`, `lerc`, `amundsen-databuilder` and ... (361 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-32)
  After: Twelve recipes shall lose conda-recipe-manager's leaked sentinel key, and CFE's validation refuses the next one.
- `MASON-CAP-33` (initiative ticket, line 126). Before: Mason takes the three things `OT-FT-CDO/auto-recipe` had that Mason and CFE lacked, and auto-recipe retires. `recipe-generator.py` stops choosing silently at its six guess points: the ... (389 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-33)
  After: Mason shall take the three things `OT-FT-CDO/auto-recipe` had that Mason and CFE lacked, and auto-recipe retires.
- `MASON-CAP-34` (initiative ticket, line 127). Before: The tests of the credential host gate stop depending on the shell that runs them. `_http._configured_enterprise_hosts()`, `inventory_channel._fallback_configured_enterprise_hosts()` and `dependency-checker.py`'s `_auth_headers` derive their allowlist from every ... (249 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-34)
  After: The tests of the credential host gate shall stop depending on the shell that runs them.
- `MASON-CAP-35` (initiative ticket, line 128). Before: The two-track campaign in `_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-pyforge-mason/feedstock-refresh.md` joined this Spec when `docs/specs/` retired (`spec-one-chain-per-station:CHNSTN-CAP-11`); the file has been a companion of this Spec, with its waves, landmines ... (656 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-35)
  After: Two tracks shall bring every recipe in scope to its feedstock's published version through `conda-forge-expert`, each ending in a recorded local end state.
- `MASON-CAP-36` (initiative ticket, line 129). Before: A recipe path `factory/recipes/<r>` or `./factory/recipes/<r>` names a recipe in python-foundry's factory island; no other spelling does. The native build (the default, no `--docker`) resolves ... (357 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-36)
  After: `mason recipe build` shall build a factory-island recipe, named `factory/recipes/<r>` or `./factory/recipes/<r>`, natively from either root.
- `MASON-CAP-37` (initiative ticket, line 130). Before: Three modules of the package extend Mason without adding a verb. `engines/build_hooks.py` publishes the hook spec `pyforge.mason.build_engine` on `pyforge.core.hooks` with two plugins, `rattler-build` (the default: ... (282 words; the whole text, byte for byte, is at `capabilities-pyforge-mason.md` § MASON-CAP-37)
  After: Three modules of the package shall extend Mason without adding a verb: the build-engine hook, the air-gap contract and the boot re-index.

**Text of each id before and after, batch 8 (2026-12-19, in a later commit than the Story's first move to `in-review`):**

- `MASON-CAP-23` (initiative ticket, line 116). Before (the clause of batch 6): Mason shall run the autonomous recipe lifecycle loop specified in conda-forge-expert SKILL.md.
  After: conda-forge-expert shall run the autonomous recipe lifecycle loop that its SKILL.md specifies.
  The decision entry is on the memlog before the line, in the same commit. The capability's former text, at `capabilities-pyforge-mason.md` § `MASON-CAP-23`, is unchanged.
