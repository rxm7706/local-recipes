---
title: "the requirement lines of herald's initiative pass spec_lint.py"
type: chore
ticket: 1
status: done
created: '2026-12-19'
story: 75-1-the-requirement-lines-of-herald-s-initiative-pass-spec-lint-py
spec: spec-pyforge-herald
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-herald-s-converted-history-passes-v7-s-rules/epic-herald-s-converted-history-passes-v7-s-rules.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/bmad_spec_lint/spec_lint.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py
  - _bmad-output/projects/pyforge-doctor/CHAIN-CURRENCY-RUNBOOK.md
  - docs/dreams/pyforge-steward.md
---

# Plan: the requirement lines of herald's initiative pass spec_lint.py (Story 75.1, STEWRD-CAP-200)

## Intent

**Problem:** the conversion of 2026-12 carried each of herald's 131 requirement lines over as the text it had in the
PRD (`HERALD-REQ-1` to `HERALD-REQ-64`, provenance `FR-1.1` to `FR-17.4`: a heading, with no verb) or in the folded Spec
(`HERALD-CAP-1` to `HERALD-CAP-67`, intent and success in one line). v7's linter, `_bmad/method/scripts/spec_lint.py`,
reads each as one EARS clause: one `shall`, at most 25 words, a named actor. Doctor's `spec-lint` source (doctor Story
83.11) reports 207 findings for herald in 3 files.

**Approach:** the session path of operator ruling 2026-12-18 (dg), 'One PR, subagent lanes (Recommended)', on lane
branch `v7c-herald`. Each line changes through `bmad-agent-po` (Sofia, rendered by `_bmad/scripts/render_skill.py`): one
`(decision by claude)` entry per changed line on herald's `.memlog.md` first, naming the id and carrying the new text,
then the line itself, id and provenance kept, in the same commit. Operator rulings 2026-12-18 (dl) and (dm) apply: a
PRD-derived line becomes the one EARS clause that states its requirement, the PRD's `FR-n` keeping the rest; a
capability line becomes one intent clause, its former text moved byte for byte into
`capabilities-pyforge-herald/capabilities-pyforge-herald.md` under `## HERALD-CAP-n`.

## Boundaries & Constraints

**Always:** the id and the `(FR-n)` provenance of each line kept; the `← HERALD-CAP-n` arrow kept where the line has one
(doctor's `one-chain` and `board` sources read it); the decision entry before the line; the PRD's own `FR-n` text
unchanged.

**Never:** a change to `spec_lint.py`, doctor's source, a baseline or an exemption; a minted, split or renumbered id;
another plan's `status` or any plan's `baseline_revision`; a Dream, an `archive/` or `archive-v6/` file; herald's code.
A line that the PRD does not define (`HERALD-REQ-49`) is not rewritten without the operator's ruling: the Story stopped on it, and ruling (ed) of 2026-12-19 answered.

## Acceptance Criteria

The story file's twenty-one EARS clauses
(`story-the-requirement-lines-of-herald-s-initiative-pass-spec-lint.md`, section Requirements) are the criteria; this
plan does not restate them. Each is checked under Verification and its evidence is in Result.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-herald pyforge-herald-test` -- expected: exit 0

**Manual checks:**

- `uv run --no-cache _bmad/method/scripts/spec_lint.py --fail-on-findings <the files doctor's source hands for herald>`
  exits 0 (the files: `store.lint_tickets(root, "herald")`).
- `pixi run --frozen -e pyforge-guild spec-lint-check` prints no `pyforge-herald` warn.
- `tickets.py trace initiative-pyforge-herald` declares the same 131 ids before and after.
- `pixi run --frozen -e pyforge-herald pyforge-herald-live-test` exits 0.
- `pixi run --frozen -e pyforge-guild chain-currency-sweep-check -- --project pyforge-herald`,
  `memlog-fidelity-check` and `v6-planning-path-check` exit 0; scribe's `test_spec_not_behind_memlog.py` passes.
- `git diff b1dc55507f -- _bmad/method/scripts/spec_lint.py src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py`
  is empty.

## Result

**Starting count, read 2026-12-19 at `b1dc55507f` (the lane's base):** doctor's source hands 77 files for herald (the
initiative ticket, 75 epic tickets, this Story's file); the linter checks 3 and skips 74 (done epics). 207 findings:
`ears-missing-pattern` 139, `ste-sentence-length` 68.

| File | `ears-missing-pattern` | `ste-sentence-length` |
| --- | --- | --- |
| `initiative-pyforge-herald.md` (64 `HERALD-REQ` lines 32 to 95, 67 `HERALD-CAP` lines 96 to 162) | 131 | 68 |
| `epic-herald-s-pages-facts-and-checks-read-the-ticket.md` (Epic 74, seven capability lines, 69 to 75) | 7 | 0 |
| `epic-herald-s-converted-history-passes-v7-s-rules.md` (line 39, `STEWRD-CAP-200`) | 1 | 0 |

The ids `tickets.py trace` declares at the start: 131 (`HERALD-REQ-1` to `HERALD-REQ-64`, `HERALD-CAP-1` to
`HERALD-CAP-67`), 89 uncovered, no dangling cover, no covers drift.

**Readers of a line's wording** (checked before the first batch):

- `scripts/deck_facts.py` (`_CAP_LINE`, `^- <PREFIX>-CAP-n:`) and `scripts/docs_roadmap.py` read a capability line's
  prefix and id; the markers they count come from `docs/foundry/capability-id-map.yaml`, not from the line. Every
  rewrite keeps the `- HERALD-CAP-n:` prefix.
- doctor's `one_chain.py` (`fr-without-cap`) reads each `- <id> (FR-n): <text>` line as `- FR-n: <text>` with its `←`
  arrow, and advises when an FR shares no content word with its CAP.
- doctor's `capability_ledger.py` and `capability_effect.py` read a capability's success rules and `verified:` lines
  from the companion's `## <id>` section (doctor Story 84.6); the heading the ledger compares comes from
  `docs/foundry/capability-id-map.yaml`.
- scribe's `test_spec_not_behind_memlog.py`: a memlog entry newer than the last change of the requirement lines puts
  the ticket behind, so each batch's entries and lines land in one commit.
- No test under `src/shared/packages/pyforge-herald/tests/` reads the initiative ticket's lines: the fixtures that
  carry `HERALD-CAP-n: ... Success:` text (`tests/meta/test_roadmap.py`) are written by the test itself.

**Batches:** each row below is one commit; the text of each id before and after is in the section after it. Each batch wrote
its `(decision by claude)` entries on herald's `.memlog.md` through `memlog.py append` first, then the lines, in one
commit.

| Batch | Commit | Lines | Findings after (rule: count) |
| --- | --- | --- | --- |
| 1 | `07760b6fea` | `HERALD-REQ-1` to `HERALD-REQ-25` and Epic 75's `STEWRD-CAP-200` line (26) | 181 (`ears-missing-pattern` 106 and 7 on Epic 74, `ste-sentence-length` 68) |
| 2 | `0078030c88` | `HERALD-REQ-26` to `HERALD-REQ-48` (23), among them the restores of REQ-35 and the endings of REQ-34 and REQ-45 | 157 (`ears-missing-pattern` 90, `ste-sentence-length` 67) |
| 3 | `c7f846cda8` | `HERALD-REQ-50` to `HERALD-REQ-64` (15) | 142 (`ears-missing-pattern` 75, `ste-sentence-length` 67) |
| 4 | `c616c57794` | `HERALD-CAP-1` to `HERALD-CAP-22` (22), the new companion and its `companions:` and References entries | 98 (`ears-missing-pattern` 53, `ste-sentence-length` 45) |
| 5 | `900db50bdf` | `HERALD-CAP-23` to `HERALD-CAP-45` (23) | 52 (`ears-missing-pattern` 30, `ste-sentence-length` 22) |
| 6 | `2d29911c40` | `HERALD-CAP-46` to `HERALD-CAP-67` (22) and Epic 74's seven lines | 1 (`ears-missing-pattern` 1: `HERALD-REQ-49`) |
| 7 | `709ebb9616` | `HERALD-REQ-49` (1), and the `Dropped:` Notes line, by operator ruling (ed) | 0 |
| 8 | `5bb6167cbc` | `HERALD-REQ-18`, `HERALD-REQ-41` and `HERALD-REQ-47` (3), the review's lows L2 and L3 | 0 |

**`HERALD-REQ-49` (initiative ticket, line 80): the stop, and its ruling.** The fold wrote the line as
`- HERALD-REQ-49 (FR-14.2): is the next free id).`, the tail of a PRD sentence. The PRD does not define FR-14.2: it names it
only in two sentences, `prd-pyforge-herald-2026-08-01.md` line 1603 (`FR-14.2 is the next free id).`) and line 1715
(`**ONE FR space now Feature Groups 1–12 and 14** (FR-14.2 is the next free id).`); `archive-v6/epics.md` and the memlog
name it nowhere. The Story stopped on it after batch 6. The operator ruled it on 2026-12-19, ruling (ed), relayed by the
lead: the line becomes one clause that states the PRD's next free id, its decision entry first on the memlog, and a
`Dropped: HERALD-REQ-49` line in the initiative's Notes records that no Story realizes it. Batch 7 (`709ebb9616`) applies
it. The id stays declared, so `tickets.py trace` still declares 131 ids and reads the id as parked.

**Fold damage found on the way** (each decision entry names it): `HERALD-REQ-34` ended at `*(added 2026-10-12; amended
2026-10-15 by`, an annotation of FR-8.6 that wraps onto the next PRD line, and `HERALD-REQ-35` (FR-12.4) held that
wrapped second line (`, restated 2026-11-01 with HERALD-CAP-58: EGM audit HER-K1, ...`) instead of FR-12.4. REQ-35 is
restored from `#### FR-12.4: One generator renders every prefix ← HERALD-CAP-61` (PRD line 1577), arrow included;
REQ-34 and REQ-45 (an unclosed `*(amended 2026-11-01 with HERALD-CAP-60:`) end at their requirement, the annotations
staying in the PRD.

**Companion:** `capabilities-pyforge-herald/capabilities-pyforge-herald.md` holds the former text of the 67 capability
lines under `## HERALD-CAP-n`, one paragraph each, byte for byte (`checkcompanion.py` against `git show b1dc55507f:<ticket>`:
67 sections, 67 byte-equal). It is in the initiative's `companions:` and References and in this Story's `surface`. No
capability line of herald has a `verified:` sub-bullet. A retired capability keeps its retirement in its clause
(`(retired <date>)`, the date its former text gives): `HERALD-CAP-4`, `6`, `17`, `24`, `25`, `29`, `31`, `34`, `48`, `50`.

**Chain currency:** `chain-currency-sweep-check -- --project pyforge-herald` reads `pyforge-herald: current` after every
batch (the PRD's 2026-12-17 is inside the sweep's grace of the Spec's 2026-12-19). On the lead's instruction the PRD and the
architecture are nevertheless reconciled by the runbook on 2026-12-19, after the review's folds: each moves `updated:` to the
date, keeping its comment chain, and gains `## Currency reconciliation — 2026-12-19 (herald Story 75.1, the history rewrite)`
at its end; a `- Validation 2026-12-19 (...)` line is in Epic 75's Notes. Scribe's `test_spec_not_behind_memlog.py`: 26 passed
after each batch.

**Plans touched with no `baseline_revision`:** this plan only. No other plan changed in this Story; Story 75.2 touched 112 plans, and its plan lists them.


**Text of each id before and after, batch 1:**

- `HERALD-REQ-1` (initiative ticket, line 32). Before: Unified Command Dispatcher ← HERALD-CAP-11, HERALD-CAP-12, HERALD-CAP-13
  After: The herald CLI shall route the `progress`, `success` and `notice` subcommands through one unified `herald` command dispatcher ← HERALD-CAP-11, HERALD-CAP-12, HERALD-CAP-13
- `HERALD-REQ-2` (initiative ticket, line 33). Before: Shared Argument Conventions ← HERALD-CAP-11, HERALD-CAP-12, HERALD-CAP-13
  After: Every herald subcommand shall share one set of argument conventions: `--json`, date-range selection, station and project filters, and consistent error messages ← HERALD-CAP-11, HERALD-CAP-12, HERALD-CAP-13
- `HERALD-REQ-3` (initiative ticket, line 34). Before: CLI Authentication & Authorization ← HERALD-CAP-11, HERALD-CAP-12, HERALD-CAP-13
  After: The herald CLI shall require operator-role confirmation for write operations and leave read operations public ← HERALD-CAP-11, HERALD-CAP-12, HERALD-CAP-13
- `HERALD-REQ-4` (initiative ticket, line 35). Before: Unified Navigation & Layout ← HERALD-CAP-3, HERALD-CAP-11, HERALD-CAP-12, HERALD-CAP-13
  After: The herald web surface shall give its four tabs one navigation, one layout and the Modernist design system ← HERALD-CAP-3, HERALD-CAP-11, HERALD-CAP-12, HERALD-CAP-13
- `HERALD-REQ-5` (initiative ticket, line 36). Before: Header & Footer ← HERALD-CAP-3
  After: The herald web surface shall show a header with Herald branding and Moment tabs, and a footer with the snapshot timestamp ← HERALD-CAP-3
- `HERALD-REQ-6` (initiative ticket, line 37). Before: Surface Integration ← HERALD-CAP-11, HERALD-CAP-12, HERALD-CAP-13
  After: The herald web surface shall show all three Moments in one app, with the same pagination, sorting and filtering on every tab ← HERALD-CAP-11, HERALD-CAP-12, HERALD-CAP-13
- `HERALD-REQ-7` (initiative ticket, line 38). Before: Progress Data Model ← HERALD-CAP-11
  After: Herald shall record each progress entry with its station, date, shipped capabilities, cost and unblock narrative ← HERALD-CAP-11
- `HERALD-REQ-8` (initiative ticket, line 39). Before: Progress Automation ← HERALD-CAP-11, HERALD-CAP-38, HERALD-CAP-39
  After: Herald shall create a progress record from each on-ship event, and from a weekly cron aggregate when a week has none ← HERALD-CAP-11, HERALD-CAP-38, HERALD-CAP-39
- `HERALD-REQ-9` (initiative ticket, line 40). Before: Progress CLI ← HERALD-CAP-11
  After: The `herald progress` command shall show, update and list progress records by station and filter ← HERALD-CAP-11
- `HERALD-REQ-10` (initiative ticket, line 41). Before: Progress Web Tab ← HERALD-CAP-11
  After: The herald web surface shall show the latest progress of each station in a Progress tab with filters, detail and sorting ← HERALD-CAP-11
- `HERALD-REQ-11` (initiative ticket, line 42). Before: Success Claim Data Model ← HERALD-CAP-12
  After: Herald shall record each success claim with its project name, shipped date, thesis and a list of typed evidence links ← HERALD-CAP-12
- `HERALD-REQ-12` (initiative ticket, line 43). Before: Success Auto-Extract ← HERALD-CAP-12, HERALD-CAP-38
  After: Herald shall extract a draft success claim from each PR-close event whose gate suite passed, for operator review ← HERALD-CAP-12, HERALD-CAP-38
- `HERALD-REQ-13` (initiative ticket, line 44). Before: Success CLI ← HERALD-CAP-12
  After: The `herald success` command shall review, publish, list and get success claims ← HERALD-CAP-12
- `HERALD-REQ-14` (initiative ticket, line 45). Before: Success Web Archive ← HERALD-CAP-12
  After: The herald web surface shall list published success claims newest first, with evidence badges, filters and search ← HERALD-CAP-12
- `HERALD-REQ-15` (initiative ticket, line 46). Before: Evidence Integrity ← HERALD-CAP-12, HERALD-CAP-39
  After: Herald shall validate each evidence link at publish time and again every week ← HERALD-CAP-12, HERALD-CAP-39
- `HERALD-REQ-16` (initiative ticket, line 47). Before: Notice Data Model ← HERALD-CAP-13
  After: Herald shall record each notice with its type, component, reason, migration path, deadline, permanent URL and edit history ← HERALD-CAP-13
- `HERALD-REQ-17` (initiative ticket, line 48). Before: Notice Authoring ← HERALD-CAP-13
  After: The `herald notice author` command shall draft a notice from flags and prompts, and publish it once the operator confirms ← HERALD-CAP-13
- `HERALD-REQ-18` (initiative ticket, line 49). Before: Notice Archive ← HERALD-CAP-13
  After: Herald shall file each notice by month and category under a permanent URL, and make the archive searchable ← HERALD-CAP-13
- `HERALD-REQ-19` (initiative ticket, line 50). Before: Notice Lifecycle ← HERALD-CAP-13
  After: Herald shall hold each notice in one of three states, draft, published or closed, and allow edits only to a draft ← HERALD-CAP-13
- `HERALD-REQ-20` (initiative ticket, line 51). Before: Redirect Rules ← HERALD-CAP-13
  After: Herald shall generate a redirect rule when a notice's component name or URL changes, and persist it once the operator confirms ← HERALD-CAP-13
- `HERALD-REQ-21` (initiative ticket, line 52). Before: Notice CLI ← HERALD-CAP-13
  After: The `herald notice` command shall author, list, archive and get notices ← HERALD-CAP-13
- `HERALD-REQ-22` (initiative ticket, line 53). Before: Shared Evidence Link Protocol ← HERALD-CAP-12, HERALD-CAP-13
  After: Herald shall give every evidence link one schema of type, URL and label, shared by success claims and notices ← HERALD-CAP-12, HERALD-CAP-13
- `HERALD-REQ-23` (initiative ticket, line 54). Before: Evidence Validation ← HERALD-CAP-12, HERALD-CAP-13, HERALD-CAP-39
  After: Herald shall validate evidence links at publish time and weekly, following up to three redirect hops ← HERALD-CAP-12, HERALD-CAP-13, HERALD-CAP-39
- `HERALD-REQ-24` (initiative ticket, line 55). Before: Evidence Retrieval ← HERALD-CAP-12, HERALD-CAP-13
  After: Herald shall retrieve each evidence link by claim ID and link ID, allow unlinking, and keep an audit trail of changes ← HERALD-CAP-12, HERALD-CAP-13
- `HERALD-REQ-25` (initiative ticket, line 56). Before: Webhook Integration ← HERALD-CAP-38
  After: Herald shall accept on-ship and on-PR-close webhooks that carry the PR URL, commit SHA, test job URL and timestamp ← HERALD-CAP-38
- `STEWRD-CAP-200` (Epic 75's ticket, line 39). Before: converted history is rewritten until it passes v7's rules
  After: this Epic shall rewrite herald's converted history until it passes v7's rules

**Text of each id before and after, batch 2:**

- `HERALD-REQ-26` (initiative ticket, line 57). Before: Scheduler (Cron) ← HERALD-CAP-39
  After: Herald shall run a weekly scheduler that aggregates the past week's shipping events into one progress record ← HERALD-CAP-39
- `HERALD-REQ-27` (initiative ticket, line 58). Before: Gate-Based Triggers ← HERALD-CAP-38
  After: Herald shall auto-extract a success claim only from a PR-close event that carries the all-gates-passed signal, and never auto-author a notice ← HERALD-CAP-38
- `HERALD-REQ-28` (initiative ticket, line 59). Before: Operator Confirmation Gates ← HERALD-CAP-11, HERALD-CAP-12, HERALD-CAP-13
  After: Herald shall require the operator to author each unblock narrative, success thesis and notice ← HERALD-CAP-11, HERALD-CAP-12, HERALD-CAP-13
- `HERALD-REQ-29` (initiative ticket, line 60). Before: The shelf builds in place ← HERALD-CAP-52
  After: The docs site shall build the Diátaxis shelf in place, reading `docs/` through a symlink and moving no page ← HERALD-CAP-52
- `HERALD-REQ-30` (initiative ticket, line 61). Before: One Pages artifact, one deploy caller ← HERALD-CAP-52
  After: One workflow shall deploy a single Pages artifact that holds the docs site at the root, herald under `/herald/` and dashboards under `/dashboard/` ← HERALD-CAP-52
- `HERALD-REQ-31` (initiative ticket, line 62). Before: The sidebar is the map's order ← HERALD-CAP-52
  After: The docs site shall generate its sidebar from `docs/map.yaml`, listing every mapped page once, in map order ← HERALD-CAP-52
- `HERALD-REQ-32` (initiative ticket, line 63). Before: The validators gate the docs ← HERALD-CAP-52
  After: The pull-request build and `pr-preflight` shall run upstream's link and sidebar validators unchanged over the docs, and fail on a finding ← HERALD-CAP-52
- `HERALD-REQ-33` (initiative ticket, line 64). Before: The local preflight builds the site only when the docs move ← HERALD-CAP-52
  After: `pr-preflight` shall run `pages-check` only when a diff touches the Pages workflow's own paths ← HERALD-CAP-52
- `HERALD-REQ-34` (initiative ticket, line 65). Before: The docs site and the herald pages share one menu ← HERALD-CAP-58 *(added 2026-10-12; amended 2026-10-15 by
  After: The docs site shall give every docs page and herald page one menu, drawn from the `docs/map.yaml` sections ← HERALD-CAP-58
- `HERALD-REQ-35` (initiative ticket, line 66). Before: , restated 2026-11-01 with HERALD-CAP-58: EGM audit HER-K1, findings HER-M-Z3, HER-M-D1, HER-M-C1, HER-D-C4)*
  After: One Astro generator shall render every prefix of the Pages artifact: the dossier, the overview, the gallery and the deck family pages ← HERALD-CAP-61
- `HERALD-REQ-36` (initiative ticket, line 67). Before: One current version per export kind ← HERALD-CAP-53
  After: Herald shall keep exactly one dated file, the newest, of each export kind under `presentations/` and delete the superseded versions ← HERALD-CAP-53
- `HERALD-REQ-37` (initiative ticket, line 68). Before: A new export replaces the one it supersedes ← HERALD-CAP-53
  After: Each writer of a dated export shall retire the older versions of its kind after a successful write, never deleting another kind ← HERALD-CAP-53
- `HERALD-REQ-38` (initiative ticket, line 69). Before: Each current export is also kept in object storage ← HERALD-CAP-54
  After: `herald deck publish` shall stream each current export to object storage under its sha256 key, and never upload an unchanged export twice ← HERALD-CAP-54
- `HERALD-REQ-39` (initiative ticket, line 70). Before: Published exports are listed and streamed behind the herald role ← HERALD-CAP-54
  After: Herald's station API shall list the published exports and stream one by its sha256, only to a caller with the herald role ← HERALD-CAP-54
- `HERALD-REQ-40` (initiative ticket, line 71). Before: A deck's HTML twins are self-contained and published ← HERALD-CAP-55
  After: Herald shall vendor fonts, scripts and images into each deck HTML twin, and refuse to publish a twin that names another origin ← HERALD-CAP-55
- `HERALD-REQ-41` (initiative ticket, line 72). Before: The portal shows a deck in the browser ← HERALD-CAP-55
  After: The django-herald portal shall list decks and show each twin in a sandboxed frame under its own origin, to callers with the herald role ← HERALD-CAP-55
- `HERALD-REQ-42` (initiative ticket, line 73). Before: The docs site deploys to a second host from the same artifact ← HERALD-CAP-56
  After: The Pages build shall deploy the same artifact to a second host, taking the site URL and base path from `actions/configure-pages` ← HERALD-CAP-56
- `HERALD-REQ-43` (initiative ticket, line 74). Before: A deck exports as a native, editable `.pptx` ← HERALD-CAP-57
  After: `herald deck pptx-native` shall render a deck's Marp source into a native, editable `.pptx` with no slide rendered as an image ← HERALD-CAP-57
- `HERALD-REQ-44` (initiative ticket, line 75). Before: The dossier shows every CI surface that is not live, from steward's status answer ← HERALD-CAP-59
  After: The dossier shall show every CI surface that is not live, read from steward's committed status snapshot ← HERALD-CAP-59
- `HERALD-REQ-45` (initiative ticket, line 76). Before: The fleet board and the guild status page render at build ← HERALD-CAP-60 *(amended 2026-11-01 with HERALD-CAP-60:
  After: The Pages build shall render the fleet board and the guild status page at build time from their build inputs ← HERALD-CAP-60
- `HERALD-REQ-46` (initiative ticket, line 77). Before: The Kedro-Viz mount is an artifact handoff that tolerates absence ← HERALD-CAP-60
  After: The Pages build shall fill the Kedro-Viz mount from atlas's export artifact and, with no artifact, exit 0 and hide the nav tile ← HERALD-CAP-60
- `HERALD-REQ-47` (initiative ticket, line 78). Before: The second host needs no flag ← HERALD-CAP-60 *(amends FR-10.5)*
  After: The Pages build shall take the site URL from `actions/configure-pages` on every host, with no flag ← HERALD-CAP-60 *(amends FR-10.5)*
- `HERALD-REQ-48` (initiative ticket, line 79). Before: Every number is measured, every page says what built it, and agents can read the site ← HERALD-CAP-61, HERALD-CAP-46 *(amended 2026-11-10 with HERALD-CAP-46: Story 51.1; every figure in a stats band or the scale table is counted at build, and a typed one fails the build)*
  After: The docs-site build shall count every dossier figure, name its build on every page it owns and publish `/llms.txt` for agents ← HERALD-CAP-61, HERALD-CAP-46

**Text of each id before and after, batch 3:**

- `HERALD-REQ-50` (initiative ticket, line 81). Before: Herald's public contract is recorded and enforced ← HERALD-CAP-62
  After: Herald shall record every surface a caller can touch in `contract.md` and enforce it with a meta-test that fails on any difference ← HERALD-CAP-62
- `HERALD-REQ-51` (initiative ticket, line 82). Before: Every page carries the one header, and a reader with no stored theme gets dark ← HERALD-CAP-63
  After: Every page that herald renders or mounts shall carry one header, and default to the dark theme for a reader with no stored theme ← HERALD-CAP-63
- `HERALD-REQ-52` (initiative ticket, line 83). Before: Every page reads at phone width and names itself ← HERALD-CAP-63
  After: Every page shall read at phone width without sideways scrolling, and name itself with a title and a description ← HERALD-CAP-63
- `HERALD-REQ-53` (initiative ticket, line 84). Before: The dossier says what the tree is today, to one outline, and nothing about earlier reads ← HERALD-CAP-64
  After: The dossier shall state what the tree is today, to one outline, and name no earlier read of it ← HERALD-CAP-64
- `HERALD-REQ-54` (initiative ticket, line 85). Before: Herald's outputs state the present, with no history ← HERALD-CAP-65
  After: Herald's outputs shall state the present and name no Story, Epic or pull-request id and no dated narrative ← HERALD-CAP-65
- `HERALD-REQ-55` (initiative ticket, line 86). Before: The roadmap states the present and shows shipped capabilities by quarter ← HERALD-CAP-65
  After: The roadmap generator shall write one page that shows the capabilities shipped per quarter beside now, next and blocked ← HERALD-CAP-65
- `HERALD-REQ-56` (initiative ticket, line 87). Before: The currency check judges structural drift from a clean clone ← HERALD-CAP-66
  After: The currency check shall judge structural drift of a deck tree from a blobless clone and report a verdict of `current` or `drifted` ← HERALD-CAP-66
- `HERALD-REQ-57` (initiative ticket, line 88). Before: The refresh run re-derives every deck from hashed inputs, after a hand merge ← HERALD-CAP-66
  After: The refresh run shall merge published-artifact edits into the sources by hand, then re-derive each deck from hashed inputs ← HERALD-CAP-66
- `HERALD-REQ-58` (initiative ticket, line 89). Before: Every deck is held in the repository, with no Design twin ← HERALD-CAP-1, HERALD-CAP-30
  After: Herald shall hold every deck as tracked sources under `presentations/<slug>/`, with no Design twin ← HERALD-CAP-1, HERALD-CAP-30
- `HERALD-REQ-59` (initiative ticket, line 90). Before: Each deck's facts carry the structural rows the currency check reads ← HERALD-CAP-15, HERALD-CAP-66
  After: Each station deck's `facts.yaml` shall carry `guild_stations`, the station's verb or duty list and its Spec's capability counts ← HERALD-CAP-15, HERALD-CAP-66
- `HERALD-REQ-60` (initiative ticket, line 91). Before: Every version of a deck's outputs stays reachable, from git ← HERALD-CAP-67
  After: `herald deck history` shall list every commit that changed a deck's outputs, and write the outputs as they were at a chosen commit ← HERALD-CAP-67
- `HERALD-REQ-61` (initiative ticket, line 92). Before: The roadmap is counted from the ticket tree ← HERALD-CAP-65
  After: The roadmap generator shall count capabilities and story statuses from the ticket tree through the one store-path resolver ← HERALD-CAP-65
- `HERALD-REQ-62` (initiative ticket, line 93). Before: The dossier's figures and the fleet board count the ticket tree's statuses ← HERALD-CAP-46, HERALD-CAP-60
  After: The dossier measurer and the fleet board shall count statuses from the ticket tree, never counting `built` or `dropped` stories as done ← HERALD-CAP-46, HERALD-CAP-60
- `HERALD-REQ-63` (initiative ticket, line 94). Before: Deck facts and the currency check read the ticket tree ← HERALD-CAP-15, HERALD-CAP-66
  After: The `deck-facts` and `deck-currency` scripts shall read each station's story, epic and capability counts from the ticket tree ← HERALD-CAP-15, HERALD-CAP-66
- `HERALD-REQ-64` (initiative ticket, line 95). Before: Herald's contract companion is found where the conversion carries it ← HERALD-CAP-62
  After: Herald's contract test shall find `contract.md` in herald's initiative folder through the one store-path resolver, and fail naming the path when it is absent ← HERALD-CAP-62

**Text of each id before and after, batch 4:**

- `HERALD-CAP-1` (initiative ticket, line 96). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-1.
  After: An operator shall turn a Dream into a designed deck in the repository, every deck source tracked under `presentations/<slug>/`.
- `HERALD-CAP-2` (initiative ticket, line 97). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-2.
  After: Herald shall announce what shipped from the pipeline data the factory already keeps, never hand-written, so every release notable traces to its story.
- `HERALD-CAP-3` (initiative ticket, line 98). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-3.
  After: Herald shall draw every surface it produces, decks, infographics and the Guildhall, on one design vocabulary, so a reader recognizes the factory's work across formats.
- `HERALD-CAP-4` (initiative ticket, line 99). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-4.
  After: Herald shall automate the round trip between Claude Design and the repository with `deck seed`, `pull`, `push`, `watch` and `status` (retired 2026-11-28).
- `HERALD-CAP-5` (initiative ticket, line 100). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-5.
  After: Herald shall generate editable PowerPoint from Markdown sources without sacrificing manual refinement.
- `HERALD-CAP-6` (initiative ticket, line 101). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-6.
  After: Herald shall extract narration scripts from decks and feed them into a video production pipeline (retired 2026-11-10).
- `HERALD-CAP-7` (initiative ticket, line 102). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-7.
  After: Herald shall apply one visual language, the Modernist design system, across all PyForge surfaces: decks, dashboards, docs, exports and videos.
- `HERALD-CAP-8` (initiative ticket, line 103). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-8.
  After: Herald shall give every pitch deck one canonical structure of eight sections, with a six-act arc and a persona appendix, for consistency and narrative clarity.
- `HERALD-CAP-9` (initiative ticket, line 104). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-9.
  After: Herald shall deliver each station's formats from its tracked repository sources (HERALD-CAP-1).
- `HERALD-CAP-10` (initiative ticket, line 105). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-10.
  After: Herald shall apply the framework consistently across nine pyforge stations, each with domain-appropriate content.
- `HERALD-CAP-11` (initiative ticket, line 106). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-11.
  After: Herald shall make factory motion visible: what shipped, what it cost and what it unblocked.
- `HERALD-CAP-12` (initiative ticket, line 107). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-12.
  After: Herald shall create a public claim backed by retrievable evidence, so that shipping also means being known to ship.
- `HERALD-CAP-13` (initiative ticket, line 108). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-13.
  After: Herald shall publish deprecations, security fixes and end-of-life notices, the unglamorous tail that protects users but nobody announces.
- `HERALD-CAP-14` (initiative ticket, line 109). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-14.
  After: Herald shall hold one codified infographic standard, which any author or reviewer can check a poster against.
- `HERALD-CAP-15` (initiative ticket, line 110). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-15.
  After: Herald shall trace every count, version, status and name a poster shows to a live source through a per-deck fact ledger, `facts.yaml`.
- `HERALD-CAP-16` (initiative ticket, line 111). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-16.
  After: Herald shall rebuild each PyForge-branded poster to the standard from its fact ledger, repo-side and at full depth.
- `HERALD-CAP-17` (initiative ticket, line 112). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-17.
  After: Herald shall push each rebuilt poster to its Design project and check its read-back byte-identical (retired 2026-11-28).
- `HERALD-CAP-18` (initiative ticket, line 113). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-18.
  After: Herald shall detect poster staleness with an advisory check that compares each poster's fact tokens against a fresh derivation and names the stale rows.
- `HERALD-CAP-19` (initiative ticket, line 114). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-19.
  After: Herald shall refresh a stale marked literal mechanically from the ledger with `deck-facts <slug> --refresh`, preserving the literal's shape.
- `HERALD-CAP-20` (initiative ticket, line 115). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-20.
  After: Herald shall derive the Infographic Deck from the standalone poster, re-laying its numbered sections as 1920×1080 slides with the `deck-trio` verb.
- `HERALD-CAP-21` (initiative ticket, line 116). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-21.
  After: Herald shall refresh every marked surface of a deck together with `deck-facts <slug> --refresh`, so one ledger move updates all of them.
- `HERALD-CAP-22` (initiative ticket, line 117). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-22.
  After: Herald shall keep the Standard export set current in every format, regenerating both PPTX only when an input hash changed.

**Text of each id before and after, batch 5:**

- `HERALD-CAP-23` (initiative ticket, line 118). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-23.
  After: Herald shall count the deck family from what `presentations/` holds, where it is shown, and never type it.
- `HERALD-CAP-24` (initiative ticket, line 119). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-24.
  After: Herald shall put at least one deck through a visual pass in Claude Design and return it through a byte-exact pull (retired 2026-11-28).
- `HERALD-CAP-25` (initiative ticket, line 120). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-25.
  After: The `mcp_transport` module shall import the streamable-HTTP client symbol that the pinned `mcp` SDK exports, with herald's `mcp` floor matching the pin (retired 2026-11-28).
- `HERALD-CAP-26` (initiative ticket, line 121). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-26.
  After: Herald shall provide a headless-render-to-PNG step, callable after any deck build, that screenshots every slide at its native 1920×1080 frame.
- `HERALD-CAP-27` (initiative ticket, line 122). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-27.
  After: Herald shall flag slides that ship with unfilled image slots, catching both the `<image-slot>` source and the dashed `.image-slot` spellings.
- `HERALD-CAP-28` (initiative ticket, line 123). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-28.
  After: Both deck QA gates shall emit into one machine-readable report keyed by gate id, so a new gate registers without reworking the report shape.
- `HERALD-CAP-29` (initiative ticket, line 124). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-29.
  After: Herald shall classify every Design project the operator's login could see and map it to a local twin and a registry section (retired 2026-11-28).
- `HERALD-CAP-30` (initiative ticket, line 125). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-30.
  After: Herald shall hold every presentation as tracked sources under `presentations/<slug>/`, with no Design twin and no registry section that points at a Design project.
- `HERALD-CAP-31` (initiative ticket, line 126). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-31.
  After: One `herald deck sync-all` run shall pull every twin whose Design etag had moved since the last recorded pull, Design's bytes winning wholesale (retired 2026-11-28).
- `HERALD-CAP-32` (initiative ticket, line 127). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-32.
  After: After a hand merge, `deck-facts --refresh` shall re-apply the ledger over every marked surface of a deck and report each literal it overrode.
- `HERALD-CAP-33` (initiative ticket, line 128). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-33.
  After: Herald shall fill a `.potx` deck through `pptx-spec` and `pptx-fill`, and stamp every derived file with its input hash and tool versions.
- `HERALD-CAP-34` (initiative ticket, line 129). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-34.
  After: Herald shall push changed posters and the binary PPTX pair to Design, etag-guarded, and read each back byte-identical (retired 2026-11-28).
- `HERALD-CAP-35` (initiative ticket, line 130). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-35.
  After: The dossier site shall have one family page per deck the family lists, and an index across the family.
- `HERALD-CAP-36` (initiative ticket, line 131). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-36.
  After: `herald deck sync-all` shall be the refresh run's one command, re-deriving each deck's facts, Infographic Deck and exports only when their input hash changed.
- `HERALD-CAP-37` (initiative ticket, line 132). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-37.
  After: Herald shall replace the `.herald` JSON stores with a real database of the same schemas, behind the function seam, leaving the CLI contract unchanged.
- `HERALD-CAP-38` (initiative ticket, line 133). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-38.
  After: Herald's station API shall expose `/on-ship` and `/on-pr-close` webhook endpoints that create progress records and success-claim drafts from a signed landing payload.
- `HERALD-CAP-39` (initiative ticket, line 134). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-39.
  After: Herald shall compose weekly progress aggregation and 7-day evidence re-validation into one cron-shaped pass, `herald scheduler run`.
- `HERALD-CAP-40` (initiative ticket, line 135). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-40.
  After: Herald shall render `add_card`, `add_metric_box`, `add_table` and `add_section_label` calls into the 15.1 pipeline's decks, autofitted by Pillow font measurement.
- `HERALD-CAP-41` (initiative ticket, line 136). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-41.
  After: Herald shall parse a `.potx` or `.pptx` template once into a machine-readable `spec.json` contract, and fill placeholders mechanically from an agent-written `content_plan.json`.
- `HERALD-CAP-42` (initiative ticket, line 137). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-42.
  After: Herald shall render cards, metric boxes, tables and section labels beyond template placeholders, with Pillow real-font-measured autofit, as `spec-pptx-custom-shapes` owns.
- `HERALD-CAP-43` (initiative ticket, line 138). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-43.
  After: The dossier YAML shall be the only source of truth: the Pages site, the infographic gallery and the Claude Artifact build are renders of it.
- `HERALD-CAP-44` (initiative ticket, line 139). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-44.
  After: Herald shall deploy the repository's one Pages artifact, built at `docs-site/build/site`, through `pages.yml`, the one `deploy-pages` caller.
- `HERALD-CAP-45` (initiative ticket, line 140). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-45.
  After: Operators shall run a local pixi loop of `pages-build` and `pages-check`, without growing the `build` environment export.

**Text of each id before and after, batch 6:**

- `HERALD-CAP-46` (initiative ticket, line 141). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-46.
  After: Herald's build shall count every figure in a dossier stats band and every scale-table row at build with `verify_claims.py --emit`, never typed.
- `HERALD-CAP-47` (initiative ticket, line 142). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-47.
  After: The docs-site build shall cut a body-only render of the dossier for the Claude Artifact host from the same build as the site.
- `HERALD-CAP-48` (initiative ticket, line 143). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-48.
  After: `deck_pipeline._windowed_read` shall refuse a Design server window whose `last_line` did not advance, with `PaginationStalledError` (retired 2026-11-28).
- `HERALD-CAP-49` (initiative ticket, line 144). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-49.
  After: The Pages pull-request build shall run `pages-check` on every pull request touching the Pages paths, so no docs change merges green over a failing build.
- `HERALD-CAP-50` (initiative ticket, line 145). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-50.
  After: An opt-in `deck-sync-proof` task shall run `sync-all` twice against live Design and assert the second report all-`unchanged` (retired 2026-11-28).
- `HERALD-CAP-51` (initiative ticket, line 146). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-51.
  After: The deck pipeline's exporter, facts refresher and trio step shall shell `pixi run -e pyforge-guild`, never `-e local-recipes`.
- `HERALD-CAP-52` (initiative ticket, line 147). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-52.
  After: The Diátaxis shelf under `docs/` shall publish to GitHub Pages the way BMAD-METHOD publishes its own docs, so upstream's validators and deploy shape apply unchanged.
- `HERALD-CAP-53` (initiative ticket, line 148). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-53.
  After: `presentations/` shall keep one current version of each dated export, the newest per kind, with git history keeping the rest.
- `HERALD-CAP-54` (initiative ticket, line 149). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-54.
  After: `herald deck publish` shall stream each current tracked deck export to the platform's object store, as its only writer, while git stays the archive of record.
- `HERALD-CAP-55` (initiative ticket, line 150). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-55.
  After: The django-herald portal shall list Herald's decks and show one in the browser from its self-contained HTML twin.
- `HERALD-CAP-56` (initiative ticket, line 151). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-56.
  After: The one Pages artifact shall also deploy to an internal GitHub Enterprise Pages site without becoming a second artifact.
- `HERALD-CAP-57` (initiative ticket, line 152). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-57.
  After: Herald shall add `pptxgenjs-plus` as a fourth export kind, beside `marp --pptx` and the python-pptx fill, rendering native editable text boxes, tables and notes.
- `HERALD-CAP-58` (initiative ticket, line 153). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-58.
  After: A reader on any page of the Pages artifact shall reach every section of the site in one click, from one menu registry, `docs/map.yaml`.
- `HERALD-CAP-59` (initiative ticket, line 154). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-59.
  After: The dossier's A→B control-plane section shall carry one CI surfaces tile, rendered at build from a committed copy of `pyforge steward ci status --json`.
- `HERALD-CAP-60` (initiative ticket, line 155). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-60.
  After: The Pages build shall add a fleet board at `/status/` and a guild status page at `/status/ci/`, both rendered at build time from tracked inputs.
- `HERALD-CAP-61` (initiative ticket, line 156). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-61.
  After: Astro shall render every prefix of the one Pages artifact: the dossier, the overview, the infographic gallery, the deck family pages and the agent files.
- `HERALD-CAP-62` (initiative ticket, line 157). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-62.
  After: A reader who rebuilds herald from its Spec shall find every surface a caller can touch in one companion, `contract.md`.
- `HERALD-CAP-63` (initiative ticket, line 158). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-63.
  After: A reader shall move through the whole Pages site without the site changing under them, every page carrying the one header.
- `HERALD-CAP-64` (initiative ticket, line 159). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-64.
  After: The dossier shall say what the tree is on the day it was read, and nothing about earlier reads of it.
- `HERALD-CAP-65` (initiative ticket, line 160). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-65.
  After: Every output herald keeps current shall say what the tree is on the day it was last refreshed, and nothing about earlier states of it.
- `HERALD-CAP-66` (initiative ticket, line 161). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-66.
  After: Herald shall keep its outputs current through two acts: the structural currency check `scripts/deck_currency.py` and the refresh run.
- `HERALD-CAP-67` (initiative ticket, line 162). Before: the whole text, byte for byte, is at `capabilities-pyforge-herald.md` § HERALD-CAP-67.
  After: A reader shall see and download any version of a deck's outputs that the repository ever held, with git as the history.

**Text of each id before and after, Epic 74's ticket (batch 6; no memlog of its own, so the decisions are on herald's):**

- `HERALD-CAP-15` (Epic 74's ticket, line 69). Before: `facts.yaml`: every value a poster shows is re-derived, never remembered
  After: Herald shall trace every count, version, status and name a poster shows to a live source through a per-deck fact ledger, `facts.yaml`.
- `HERALD-CAP-46` (Epic 74's ticket, line 70). Before: dossier figures are counted from the tree at build
  After: Herald's build shall count every figure in a dossier stats band and every scale-table row at build with `verify_claims.py --emit`, never typed.
- `HERALD-CAP-60` (Epic 74's ticket, line 71). Before: the Pages site shows the fleet and the guild, and builds for any host without a flag
  After: The Pages build shall add a fleet board at `/status/` and a guild status page at `/status/ci/`, both rendered at build time from tracked inputs.
- `HERALD-CAP-62` (Epic 74's ticket, line 72). Before: herald's public contract is one companion, and a test holds the code to it
  After: A reader who rebuilds herald from its Spec shall find every surface a caller can touch in one companion, `contract.md`.
- `HERALD-CAP-64` (Epic 74's ticket, line 73). Before: the dossier states the present
  After: The dossier shall say what the tree is on the day it was read, and nothing about earlier reads of it.
- `HERALD-CAP-65` (Epic 74's ticket, line 74). Before: herald's outputs state the present
  After: Every output herald keeps current shall say what the tree is on the day it was last refreshed, and nothing about earlier states of it.
- `HERALD-CAP-66` (Epic 74's ticket, line 75). Before: the currency check and the refresh run
  After: Herald shall keep its outputs current through two acts: the structural currency check `scripts/deck_currency.py` and the refresh run.

**Text of each id before and after, batch 7 (operator ruling (ed)):**

- `HERALD-REQ-49` (initiative ticket, line 80). Before: is the next free id).
  After: The PRD shall hold FR-14.2 as the next free functional-requirement id.

**Text of each id before and after, batch 8 (the independent review's lows L2 and L3; the PRD's FR-5.3, FR-10.4 and FR-12.3 stay verbatim):**

- `HERALD-REQ-18` (initiative ticket, line 49). Before: Herald shall file each notice by month and category under a permanent URL, and make the archive searchable ← HERALD-CAP-13
  After: Herald shall file each notice by month and category under a permanent URL, and leave search to the browser's find ← HERALD-CAP-13
- `HERALD-REQ-41` (initiative ticket, line 72). Before: The django-herald portal shall list decks and show each twin in a sandboxed frame under its own origin, to callers with the herald role ← HERALD-CAP-55
  After: The django-herald portal shall list decks and show each twin in a sandboxed frame under the portal's origin, to callers with the herald role ← HERALD-CAP-55
- `HERALD-REQ-47` (initiative ticket, line 78). Before: The Pages build shall take the site URL from `actions/configure-pages` on every host, with no flag ← HERALD-CAP-60 *(amends FR-10.5)*
  After: The Pages build shall take the site URL from `actions/configure-pages` on every host, with no flag ← HERALD-CAP-60
  The two epic files that copy these lines (Epics 30 and 42) are re-rendered from the initiative's lines, with no memlog of their own.

**Checks, read from each command's exit code at `ccfc730131`, after the review folds and the chain-currency reconcile (the plans after it change no checked file):**

| Check | Exit |
| --- | --- |
| `spec_lint.py --fail-on-findings` over the 77 files doctor's source hands for herald | 0 (0 findings; 207 at the start) |
| `chain-currency-sweep-check -- --project pyforge-herald` | 0 (`pyforge-herald: current`) |
| `memlog-fidelity-check` | 0 |
| `v6-planning-path-check` | 0 |
| `pyforge-herald-test` | 0 (1,189 passed, 3 skipped) |
| `pyforge-herald-live-test` (herald has the task) | 0 (5 passed) |
| scribe `test_spec_not_behind_memlog.py` | 0 (26 passed) |
| `ticket-trace-check` | 0: for herald, `plan-missing-id` 3 (in the baseline, 0 new) and `plan-missing-context` 8 (the baseline holds none: Story 74.6's stub plan); no `uncovered` row |
| `spec-lint-check` | 0 (`pyforge-herald: no lint finding`) |
| `git diff b1dc55507f -- _bmad/method/scripts src/shared/packages/pyforge-doctor` | empty |
| doctor's `spec-surface` source | no herald drift |

**Status:** herald's count is 0 on the files doctor's source hands for herald, each check above exits 0, and the Story is
`in-review`. The blocked mark of the first hand-back is cleared.
