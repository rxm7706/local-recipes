---
title: "the guild initiative's requirement lines pass v7's spec lint"
type: chore
ticket: 3
status: done
created: '2026-12-19'
story: 166-3-the-guild-initiative-s-requirement-lines-pass-v7-s-spec-lint
spec: spec-pyforge-steward
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-s-converted-history-and-the-guild-initia/epic-steward-s-converted-history-and-the-guild-initia.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/bmad_spec_lint/spec_lint.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py
  - docs/dreams/pyforge-charter.md
  - docs/dreams/coverage-gate-independence.md
  - docs/dreams/feature-flag-governance.md
  - docs/dreams/one-chain-per-station.md
  - docs/dreams/pyforge-steward.md
---

# Plan: the guild initiative's requirement lines pass spec lint (Story 166.3, STEWRD-CAP-200)

## Intent

**Problem:** the conversion of 2026-12 folded the four governance Specs into `initiative-pyforge-guild` word for word:
30 capability lines (`GLDCHR` 8, `GATCOV` 4, `FTFLAG` 7, `CHNSTN` 11), each an intent and a `Success:` clause, many of
several sentences. v7's linter, `_bmad/method/scripts/spec_lint.py`, reads each as one EARS clause: one `shall`, at most
25 words, a named actor. Doctor's `spec-lint` source (doctor Story 83.11) reports 60 findings for the guild in 1 file.

**Approach:** the session path of operator ruling 2026-12-18 (dg), 'One PR, subagent lanes (Recommended)', on lane
branch `v7c-guild`. Every line is a capability line, so every line takes the form of ruling (dm), 'Companion file
(Recommended)': the line becomes one intent clause, its prefix and id unchanged, and its former text after the
`- <PREFIX>-CAP-n: ` prefix moves byte for byte into the guild's capabilities companion,
`capabilities-pyforge-guild/capabilities-pyforge-guild.md`, under `## <PREFIX>-CAP-n`. Each line changes through
`bmad-agent-po` (Sofia, rendered by `_bmad/scripts/render_skill.py`): one `(decision by claude)` entry per line on the
guild's `.memlog.md` first, naming the id, the guild Dream that owns the rule and the companion section, then the line
itself in the same commit. The guild has no PRD (no line is PRD-derived, kind B) and no line fits in one clause as it
stands (kind A): the 30 are all kind C.

## Boundaries & Constraints

**Always:** the id and prefix of each line kept; the decision entry before the line; the former text in the companion
byte for byte, its rule (intent and `Success:`) unchanged there; the `owner-dream` Dream named in each decision.

**Never:** a change to `spec_lint.py`, doctor's source, a baseline or an exemption; a minted, split or renumbered id; a
row of `docs/foundry/capability-id-map.yaml`; another plan's `status` or any plan's `baseline_revision`; a Dream, an
`archive/` or `archive-v6/` file; any file of steward's initiative; entries 1, 2 and 5 of Epic 166.

## Acceptance Criteria

The story file's nineteen EARS clauses
(`story-the-guild-initiative-s-requirement-lines-pass-v7-s-spec-lint.md`, section Requirements) are the criteria; this
plan does not restate them. Each is checked under Verification and its evidence is in Result.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-steward pyforge-steward-test` -- expected: exit 0

**Manual checks:**

- `uv run --no-cache _bmad/method/scripts/spec_lint.py --fail-on-findings <the file doctor's source hands for the
  guild>` exits 0 (the file: `store.lint_tickets(root, "guild")`, the initiative ticket alone).
- `pixi run --frozen -e pyforge-guild spec-lint-check` prints no `guild` warn.
- `tickets.py trace` on the guild initiative declares the same 30 ids before and after.
- `pixi run --frozen -e pyforge-steward pyforge-steward-live-test` exits 0.
- `memlog-fidelity-check` and `v6-planning-path-check` exit 0; scribe's `test_spec_not_behind_memlog.py` passes.
- `chain-currency-sweep-check` exits 0: the guild is not one of its eight stations (it holds no brief, PRD or spine), so
  no reconcile applies.
- `git diff 1a4bfcfc60 -- _bmad/method/scripts/spec_lint.py src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py`
  is empty.

## Result

**Starting count, read 2026-12-19 at `1a4bfcfc60`** (the lane's base; main is `7978755c61`): doctor's source hands one
file for the guild, the initiative ticket (the guild has no epic and no story file). 60 findings:
`ears-missing-pattern` 30, `ste-sentence-length` 30.

| File | `ears-missing-pattern` | `ste-sentence-length` |
| --- | --- | --- |
| `initiative-pyforge-guild.md` (30 capability lines, lines 40 to 69) | 30 | 30 |

The ids `tickets.py trace` declares at the start: 30 (`GLDCHR-CAP-1` to `GLDCHR-CAP-8`, `GATCOV-CAP-1` to
`GATCOV-CAP-4`, `FTFLAG-CAP-1` to `FTFLAG-CAP-7`, `CHNSTN-CAP-1` to `CHNSTN-CAP-11`), all 30 uncovered (Story 166.4's
work), no dangling cover, no covers drift. The starting output of each doctor source for the guild is kept in the lane's
scratch folder; the end output is set beside it below.

**Readers of a line's wording** (checked before the first batch):

- `src/shared/packages/pyforge-steward/src/pyforge/steward/cutover_ledger.py` (`requirement_ids`, `live_caps`) reads the
  id of each requirement line; the heading and path of a ledger row come from `docs/foundry/capability-id-map.yaml`, not
  from the line. `tests/meta/test_capability_ledger_live.py` holds the 30 guild ids against the map. The prefix is all
  they read, and every rewrite keeps it.
- doctor's `capability_ledger.py` (`iter_live_specs`) reads a capability's intent and success from its initiative's
  capabilities companion (`store.capability_companion`, doctor Story 84.6) and from the line only where no companion
  section holds the id; each of the 30 gets a `## <id>` section.
- doctor's `one_chain.py` (`fr-without-cap`) reads PRD requirement arrows; the guild has no PRD.
- doctor's `capability_effect.py` reads indented `verified:` sub-bullets; the guild's 30 lines hold none.
- scribe's `test_spec_not_behind_memlog.py`: a memlog entry newer than the last change of the requirement lines puts the
  ticket behind, so each batch's entries and lines land in one commit.
- `scripts/bmad_v7_fold_check.py` compares the fold's words with its source; it is a one-shot check
  (`DETECTOR = None`), not run on the live tree.

**Batches:** each row below is one commit; the text of each id before and after is in the section after it.

| Batch | Commit | Lines | Findings after (rule: count) |
| --- | --- | --- | --- |
| 1 | `dbeb3efbdb` | 19 capability lines, `GLDCHR-CAP-1` to `FTFLAG-CAP-7` (ticket lines 40 to 58), and the companion with their 19 sections | 22 (`ears-missing-pattern` 11, `ste-sentence-length` 11), all on the 11 `CHNSTN` lines |
| 2 | `14bb538b34` | 11 capability lines, `CHNSTN-CAP-1` to `CHNSTN-CAP-11` (lines 59 to 69), and the companion's last 11 sections | **0** |

Batch 1 wrote 19 `(decision by claude)` entries on the guild's `.memlog.md` (one per line, naming its id, its owner
Dream and the companion section, and carrying its new text) and one for the companion itself, through `memlog.py append`,
then the lines, the companion, the ticket's `companions:` frontmatter and its one `References` line, in one commit.
Batch 2 wrote 11 entries and the lines in one commit. After both: `tickets.py trace` declares the same 30 ids, and the id
map, the Dreams, `archive-v6/` and the linter are unchanged.

**Batch still open:** none. The guild's count is zero.

**Owner Dreams named in the decisions:** `GLDCHR` lines, `docs/dreams/pyforge-charter.md`; `GATCOV` lines,
`docs/dreams/coverage-gate-independence.md`; `FTFLAG` lines, `docs/dreams/feature-flag-governance.md`; `CHNSTN` lines,
`docs/dreams/one-chain-per-station.md` (the ticket's `owner-dream` mapping).

**Kinds.** All 30 lines are kind C (a capability line, rewritten as one intent clause with its former text moved into
the companion, rulings (dl) and (dm)). None is kind A (none fits one clause as it stands: the shortest, `GLDCHR-CAP-1`,
has a `Success:` clause beside its intent) and none is kind B (the guild has no PRD). Each former line sits in the
companion byte for byte: a script in the lane's scratch folder compares each `## <id>` paragraph with the line's text
at `1a4bfcfc60` (30 of 30 equal), and doctor's own reader, `store.capability_companion`, returns the same 30 paragraphs.
No line had `verified:` sub-bullets (the ticket holds none). No line's rule changed: each intent clause states the intent
and, where the intent alone is too thin to stand as the capability, the mechanism that the former `Success:` clause names;
the whole `Success:` clause stands in the companion.

## Checks and doctor's sources, at `14bb538b34` (each read from its own exit code)

| Check | Result |
| --- | --- |
| `spec_lint.py --fail-on-findings` on the guild ticket (the one file doctor's source hands) | exit 0, 0 findings |
| `pixi run -e pyforge-guild spec-lint-check` | exit 0; the guild line reads `spec-lint: ok -- guild: no lint finding in 1 ticket files` (was a warn with 60) |
| `tickets.py trace` on the guild initiative | the same 30 declared ids, still 30 uncovered (Story 166.4's) |
| `chain-currency-sweep-check` | exit 0 (the guild is not one of its eight stations, so no PRD or architecture needed a reconcile) |
| `memlog-fidelity-check` | exit 0 |
| `v6-planning-path-check` | exit 0 |
| `pyforge-steward-test` | exit 0 (2,951 passed, 4 skipped; 33 passed) |
| `pyforge-steward-live-test` | exit 0 (2,386 passed, 4 skipped; 75 passed) |
| scribe `test_spec_not_behind_memlog.py` | exit 0 (26 passed) |
| `git diff 1a4bfcfc60 -- _bmad/method/scripts/spec_lint.py src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py` | empty |

**Doctor's sources that enforce a governance rule, the starting output beside the end output** (each run as
`pixi run -e pyforge-guild <task>`, the start at `1a4bfcfc60` before the first line changed):

- `capability-ledger-check`: the same line, `capability-ledger: ok -- 969 live CAP extract(s) match the ledger's 969
  row(s)`.
- `chain-completeness-check`: the same lines (exit 2 before and after; its four guild warns, `spec-not-decomposed` for
  `GLDCHR` 8, `GATCOV` 4, `FTFLAG` 7 and `CHNSTN` 11, are Story 166.4's).
- `fr-without-cap-check`, `fold-complete-check` and `memlog-fidelity-check`: the same lines.
- `capability-effect-check`: the same lines but one. `STEWRD-CAP-200` of steward moves from
  `capability-effect-no-surface-line` (its citing story carried no `Surface:` line) to
  `capability-effect-document-surface`, since this Story's file declares a `surface`. It is no guild capability.
- `ticket-trace-check`: the same lines but one. Steward's `plan-missing-id` count moves from 71 to 70, because this plan
  now names `STEWRD-CAP-200`; the baseline row `plan-missing-id 166.3 STEWRD-CAP-200` of doctor's
  `ticket-trace-baseline.json` has closed, and the file is the lead's to shrink (this Story does not touch it).

**Another lane's, left alone:** the status of Epic 166 reports `undeclared_after` for entries 1 and 3 (each names
Story 165.9 of Epic 165 and the Epic declares no wait on it); the fix is the Epic's `after` on the initiative's
`tickets.toml`, a steward initiative file that Story 166.2 owns.

## The text of each changed line, before and after

Each before is the whole text after the line's `- <id>: ` prefix at `1a4bfcfc60`. Each sentence that left a line, which
is every sentence but the intent clause, now stands in `capabilities-pyforge-guild/capabilities-pyforge-guild.md` under
`## <id>`; none is dropped.

### GLDCHR-CAP-1 (line 40; owner Dream `docs/dreams/pyforge-charter.md`)

**Before:** a constitutional change is auditable. Success: every substantive change lands as a dated **Realization log** entry naming what it superseded and why; the superseded text is quoted, not deleted.

**After:** The Charter shall keep every constitutional change auditable through a dated Realization-log entry that names what it superseded and why.

**Where the rest stands:** `capabilities-pyforge-guild.md` § GLDCHR-CAP-1

### GLDCHR-CAP-2 (line 41; owner Dream `docs/dreams/pyforge-charter.md`)

**Before:** the Charter never asserts enforcement that does not exist. Success: each "enforced, not merely asserted" claim names a detector, and that detector fails when the claim is violated.

**After:** The Charter shall assert enforcement only where a named detector exists and fails when the claim is violated.

**Where the rest stands:** `capabilities-pyforge-guild.md` § GLDCHR-CAP-2

### GLDCHR-CAP-3 (line 42; owner Dream `docs/dreams/pyforge-charter.md`)

**Before:** *(Re-based 2026-09-09; the superseded success criterion, quoted per GLDCHR-CAP-1: "`STATIONS` and `GUILD_DREAMS` agree across `bmad_drift_check.py` and `generate.py`" — neither file holds them any more. Doctor Story 6-8 moved the constants into `docs/governance/guild-roster.json` and 6-9 retired the copy, reasoning preserved at `scripts/fleet_scan.py:995-1003`; `generate.py` is gone, with `retired-console-check` existing to fail CI if it returns. The Charter's one capability about keeping constants true was being graded against a comparison that cannot be performed.)* a value the Charter fixes (the eight stations, the `guild` Dreams, the Dream statuses and types) is declared once and read everywhere. Success: `docs/governance/guild-roster.json` is the sole declaration; a hardcoded copy of `stations` / `guild_dreams` / `dream_statuses` / `dream_types` anywhere is a finding on sight. Live readers today: `scripts/fleet_scan.py:1002-1003`, `pyforge.doctor.sources.factory:1295`, `pyforge.doctor.sources.chain:838-852`. **The unguarded mirror recorded here on 2026-09-09 is closed** (doctor Story 21.4, `done` 2026-09-10): `chain.py`'s `_load_constitutive` reads `guild_dreams` through `_load_dream_roster`, and the literal survives only as `_CONSTITUTIVE_FALLBACK`, used with a named warning when the roster is unreadable or empty. The superseded text, quoted per GLDCHR-CAP-1: "**One unguarded mirror is outstanding:** `pyforge.doctor.sources.chain:96` hardcodes `CONSTITUTIVE = frozenset({"pyforge-charter"})` and gates on it at `:634`, while the same module reads statuses, types and stations from the roster; it agrees today by luck, not by construction, and a second `guild` Dream would leave `chain.py` reporting it unowned while `factory.py` and `fleet_scan.py` permit it. A doctor story is minted for the fix (re-point `CONSTITUTIVE` at `guild_dreams` through `_load_dream_roster`) — doctor's verb under §5's outcome/mechanism rule, not a guild edit."

**After:** Every reader of a value the Charter fixes (stations, `guild` Dreams, Dream statuses, types) shall take it from `docs/governance/guild-roster.json`.

**Where the rest stands:** `capabilities-pyforge-guild.md` § GLDCHR-CAP-3

### GLDCHR-CAP-4 (line 43; owner Dream `docs/dreams/pyforge-charter.md`)

**Before:** every noun does one job, every job has one noun. Success: a new organizational concept either maps to one of the seven or the Lexicon gains an entry — never a synonym smuggled into prose. **Ruling, 2026-09-09:** *an external vocabulary that overlaps the Lexicon is recorded here as a cross-walk and never enters the seven; adopting one of its terms as a Lexicon noun requires a §-level amendment with its own Realization-log entry.* Without that ruling, GLDCHR-CAP-4 read literally would COMPEL the Lexicon to grow to nine or ten to absorb a third-party whitepaper's Frames, Ops and Organizational Memory — none of which is an organizational concept.

**After:** The Charter's Lexicon shall give every noun one job and every job one noun.

**Where the rest stands:** `capabilities-pyforge-guild.md` § GLDCHR-CAP-4

### GLDCHR-CAP-5 (line 44; owner Dream `docs/dreams/pyforge-charter.md`)

**Before:** *(Absorbed 2026-08-08 from `spec-pyforge-genesis`.)* a reader can answer "who are the Smiths, and what does each own?" without reading code. Success: the roster, each station's mandate, motto and craft, and the `owner:` through-line are readable from the Charter alone.

**After:** The Charter shall let a reader name the Smiths and what each one owns without reading code.

**Where the rest stands:** `capabilities-pyforge-guild.md` § GLDCHR-CAP-5

### GLDCHR-CAP-6 (line 45; owner Dream `docs/dreams/pyforge-charter.md`)

**Before:** *(Absorbed 2026-08-08.)* the frontmatter contract (`type` · `owner` · `status`) and the Dream lifecycle are documented where Dreams live. Success: `docs/dreams/README.md` states the vocabulary, the lifecycle order, and the practice/dream distinction, and matches what the detectors enforce.

**After:** `docs/dreams/README.md` shall state the Dream frontmatter contract (`type`, `owner`, `status`) and the Dream lifecycle.

**Where the rest stands:** `capabilities-pyforge-guild.md` § GLDCHR-CAP-6

### GLDCHR-CAP-7 (line 46; owner Dream `docs/dreams/pyforge-charter.md`)

**Before:** *(Absorbed 2026-08-08.)* the Charter's own enforcement claims are real. Success: `dream-unowned` fires on a Dream with no station, a station outside the eight, or a `guild` the roster's `guild_dreams` does not name (until 2026-11-25 this clause read "a `guild` that is not this Charter"; §5 as amended 2026-09-14 also admits a gate that judges all eight Smiths); the Guildhall refuses to publish an unattributable row (§7); and `guild_dreams` as declared in `guild-roster.json` matches the Dreams §5 admits (re-based 2026-09-09; the superseded clause, quoted per GLDCHR-CAP-1: "`GUILD_DREAMS` in **both** detectors matches the one Dream §5 names"). **The Guildhall half is UNBACKED as of 2026-09-09** — the console it gated is retired and no successor surface enforces attribution, so §7's central claim is currently an assertion rather than an enforcement, which is what GLDCHR-CAP-2 forbids in GLDCHR-CAP-2's own document. It stays recorded, not quietly dropped, pending the Guildhall-referent amendment (see `open_questions:`).

**After:** Each enforcement claim the Charter makes shall have a working detector or refusal that acts on a violation of the claim.

**Where the rest stands:** `capabilities-pyforge-guild.md` § GLDCHR-CAP-7

### GLDCHR-CAP-8 (line 47; owner Dream `docs/dreams/pyforge-charter.md`)

**Before:** *(Absorbed 2026-08-08.)* the operating model is legible as something installable elsewhere, without that record drifting into the buildable installer the Marshal owns. Success: the Charter's § *Satellite: The Seed* states the master idea, the alignment instrument and the greenfield/brownfield seed, and names the installer as Marshal-owned buildable work rather than describing its verbs; no constitutive document specifies installer behaviour.

**After:** The Charter shall record the operating model as installable elsewhere and leave the installer itself to the Marshal.

**Where the rest stands:** `capabilities-pyforge-guild.md` § GLDCHR-CAP-8

### GATCOV-CAP-1 (line 48; owner Dream `docs/dreams/coverage-gate-independence.md`)

**Before:** `coverage_gate.py` lives where no station it gates also governs it — under this guild-owned Spec's surface, physically outside every `pyforge.<station>` package (the `scripts/` drivers move with it out of `spec-pyforge-testing-charter`'s surface). Success: no `pyforge.<station>` module is the evaluator of that same station's CI gate; the eight `pyforge-<station>-coverage-gate` pixi tasks and each station's gate job in `pyforge-station-tests.yml` call the new home (until 2026-11-25 this line named `coverage-gates.yml`, which steward Story 117.2 retired); the AD-3/AD-4 import-linter contract that names `pyforge.marshal.coverage_gate` is amended with its reasoning in the same change. *(Ruled: the host is the Guild. `pyforge-gates` — a ninth package with no Smith — was rejected as the `owner: crew` shape.)*

**After:** `coverage_gate.py` shall live outside every `pyforge.<station>` package, so no station governs the gate that judges it.

**Where the rest stands:** `capabilities-pyforge-guild.md` § GATCOV-CAP-1

### GATCOV-CAP-2 (line 49; owner Dream `docs/dreams/coverage-gate-independence.md`)

**Before:** `coverage_thresholds.toml` cannot be lowered by the station it binds without the judging station's verdict. Success: the thresholds file lives in `docs/governance/` beside `guild-roster.json`, carrying the same "changing this file is a governance act" `$comment`; changing any station's floor is a §5 decision reviewed by someone other than that station. *(Ruled: data-only was **not** sufficient — §6 names *weaken, re-threshold, disable*, and moving only the data protects one of the three — so GATCOV-CAP-2 lands together with GATCOV-CAP-1, never instead of it.)*

**After:** A station shall not lower the thresholds `coverage_thresholds.toml` sets for it without the judging station's verdict.

**Where the rest stands:** `capabilities-pyforge-guild.md` § GATCOV-CAP-2

### GATCOV-CAP-3 (line 50; owner Dream `docs/dreams/coverage-gate-independence.md`)

**Before:** an import-linter contract forbids any `pyforge.<station>` module from evaluating that station's own CI gate. Success: reintroducing this shape fails a test rather than waiting for a future audit. This defect survived because nothing could see it. *(Ruled: yes.)*

**After:** An import-linter contract shall forbid any `pyforge.<station>` module from evaluating that station's own CI gate.

**Where the rest stands:** `capabilities-pyforge-guild.md` § GATCOV-CAP-3

### GATCOV-CAP-4 (line 51; owner Dream `docs/dreams/coverage-gate-independence.md`)

**Before:** `scripts/coverage_gates_ci.py`'s base normalizer names `refs/remotes/origin/<name>` for a bare branch name (what `GITHUB_BASE_REF` holds) and for `origin/<name>` (what the pixi tasks pass) -- an `origin/<name>` expression such as `origin/main~1` too -- and leaves a sha, a full ref, any other revision expression and a slash-named bare name alone (`release/2026` has `upstream/main`'s shape; CI passes the full ref). Git resolves a short name to a local branch or tag of that name before `refs/remotes/<name>`, so a stray `origin/main` at HEAD emptied the touched-module diff and the gate passed having judged nothing. Success: with a local branch or tag named `origin/main` at HEAD, the driver's touched-module list is the one the remote-tracking ref gives; with none, every list is unchanged; a push event's sha still passes through; no pixi task argument changes, and the station selection of `pyforge-station-tests.yml` (a diff the driver never sees; it lived in `coverage-gates.yml` until steward Story 117.2 retired that workflow) names `refs/remotes/origin/${GITHUB_BASE_REF}` too.

**After:** The base normalizer of `scripts/coverage_gates_ci.py` shall name `refs/remotes/origin/<name>` for a bare branch name and for `origin/<name>`, never a local branch or tag.

**Where the rest stands:** `capabilities-pyforge-guild.md` § GATCOV-CAP-4

### FTFLAG-CAP-1 (line 52; owner Dream `docs/dreams/feature-flag-governance.md`)

**Before:** Every story spec of `type: feature` minted on or after 2026-09-28 carries one of two things. The first is a `flag:` block: the key (`pyforge.<station>.<capability>`), the provider (the one OpenFeature tree), the default per environment, the scope (`global` in v1), the fallback (the legacy behaviour) and a cleanup date. The second is a `flag-exempt:` value from a closed list in `docs/governance/guild-roster.json`. Success: The roster carries `flag_exemptions` holding exactly `flag-infrastructure`, `docs-only`, `recipe-build`, `planning-ledger-only` and `detector-or-gate`, with a "governance act" `$comment`. The block's shape is documented where `bmad-build` and Marshal read story specs. A machine can identify a post-rule-date `type: feature` spec that carries neither.

**After:** Every story spec of `type: feature` minted on or after 2026-09-28 shall carry a `flag:` block or a `flag-exempt:` value from the roster's closed list.

**Where the rest stands:** `capabilities-pyforge-guild.md` § FTFLAG-CAP-1

### FTFLAG-CAP-2 (line 53; owner Dream `docs/dreams/feature-flag-governance.md`)

**Before:** A check in `scripts/`, in the `scripts/coverage_gate.py` shape, reds five cases: a post-rule-date `type: feature` story spec with neither a block nor an exemption; an exemption value not on the closed list; a flag key that is not in the tree, unless a story of the key's owning station retired it; a key in the tree that no code reads; a flag still in the tree 90 days after it went ON in every environment. It warns, and never reds, on stories minted before the rule date. **Retirement.** A story spec retires a flag with `retires-flag: <key>`. The key's owning station is its `pyforge.<station>.` prefix, else the tree's `metadata.owner` while the tree holds the key; the two must agree. Only the owner's declaration retires the key. The gate reds three more cases: a `retires-flag:` declared by a story spec of another station, at any status, when the key's owner is known; it never counts as a retirement; a declared key, gone from the tree, that a tracked file able to act on a flag still names (code, configuration, workflows, site content; not prose, tests or the planning record), whoever declared it; a tree flag whose `metadata.owner` names a station other than its prefix. A retirement declared while the key is still in the tree changes nothing. Out of the gate's sight: a key no `done` spec's block names (it can leave the tree with no declaration), a reader that builds the key from parts, an environment stand-in for a flag, and a reader inside a class the gate never reads. Success: `detectors-ci` runs the gate from the rule date. No `pyforge.<station>` module hosts it, and a meta-test or import-linter contract pins that. A key that a `done` spec's block names leaves the tree with no finding only through its owner's retirement story, once no reader the gate can see names it. *Mechanism stories: Doctor's.*

**After:** A check in `scripts/` shall red each flag-rule violation: no block or exemption, an unlisted exemption, a stray or unread key, a stale flag.

**Where the rest stands:** `capabilities-pyforge-guild.md` § FTFLAG-CAP-2

### FTFLAG-CAP-3 (line 54; owner Dream `docs/dreams/feature-flag-governance.md`)

**Before:** Marshal consults the FTFLAG-CAP-2 gate during dispatch preflight and refuses a story the gate would red, with a named MRS code, before any session starts. MRS-GATE-010 refuses only after the work is done. Success: Dispatching a post-rule-date `type: feature` story that has no flag block exits with the refusal and zero changed paths. A pre-rule-date story dispatches with a warning. The refusal starts the same day FTFLAG-CAP-2 reds in CI. *Stories: Marshal's.*

**After:** Marshal shall consult the FTFLAG-CAP-2 gate in dispatch preflight and refuse a story the gate would red before any session starts.

**Where the rest stands:** `capabilities-pyforge-guild.md` § FTFLAG-CAP-3

### FTFLAG-CAP-4 (line 55; owner Dream `docs/dreams/feature-flag-governance.md`)

**Before:** `pyforge-testing-kit` ships a flag fixture and an ON/OFF parametrize helper. The fixture uses OpenFeature's `InMemoryProvider` for unit tests, and a temporary flagd FILE tree for integration tests and for Playwright against a started server. A flagged story's Verification names such a test. For a CLI verb, the OFF case asserts that the verb is listed as disabled and that it refuses with the station's usage code. Success: The kit's own tests exercise both states. The FTFLAG-CAP-2 gate can tell when a story's Verification names no two-state test. *Stories: Marshal's (the kit is Marshal's cross-station seam).*

**After:** `pyforge-testing-kit` shall ship a flag fixture and an ON/OFF parametrize helper for unit, integration and Playwright tests.

**Where the rest stands:** `capabilities-pyforge-guild.md` § FTFLAG-CAP-4

### FTFLAG-CAP-5 (line 56; owner Dream `docs/dreams/feature-flag-governance.md`)

**Before:** Per-environment overlays make "off in production" a value. Each flag carries its owner, story key, created date, ON-everywhere date and cleanup date in flagd `metadata`. Steward's `.steward/flags.json` folds into the one tree, fixing canopy:AD-11's review-blocking shape now. Success: There is one tree with per-environment values, and the FTFLAG-CAP-2 gate reads its metadata, including the 90-day clock. `sprint_ledger_query` evaluates through OpenFeature. *Stories: Steward's.*

**After:** The one flag tree shall hold per-environment overlays and, in flagd `metadata`, each flag's owner, story key and lifecycle dates.

**Where the rest stands:** `capabilities-pyforge-guild.md` § FTFLAG-CAP-5

### FTFLAG-CAP-6 (line 57; owner Dream `docs/dreams/feature-flag-governance.md`)

**Before:** `_bmad/custom/bmad-spec.toml`, `bmad-build.toml` and `bmad-tea.toml` carry the Architect, Builder and TEA mandates (declare the flag, wrap the logic, test both states) as persistent facts or review layers. No installer-owned `SKILL.md` is edited. Success: A fresh `bmad-build` session on a flagged story names the flag key and the two-state test without being prompted. `bmad-method update` preserves the overrides. *Stories: Marshal's.*

**After:** The `_bmad/custom/` overrides `bmad-spec.toml`, `bmad-build.toml` and `bmad-tea.toml` shall carry the Architect, Builder and TEA flag mandates.

**Where the rest stands:** `capabilities-pyforge-guild.md` § FTFLAG-CAP-6

### FTFLAG-CAP-7 (line 58; owner Dream `docs/dreams/feature-flag-governance.md`)

**Before:** Doctor inventories each station's existing CAPs whose code is reachable at runtime (portal, REST, MCP tools and CLI verbs) against the tree. A key its owner retired (FTFLAG-CAP-2) reads as retired, named by the retiring story, never as a missing key. Each Smith then mints its own retrofit stories, one flag per CAP, defaulting ON so each flag works as a kill switch. Every pre-rule-date backlog story gains a block or an exemption. Success: The inventory is a checked-in report per station, joined through landed stories only (a later chore citing a CAP range never hides a runtime row; a blocked story never makes an unbuilt capability runtime; each CAP is attributed to the Spec it sits beside). Every `runtime` row names a flag key, or the exempt retrofit story that covers it from its `Parent:` line under the roster's `flag_retrofit_cover_exemptions` (the flag platform's own capability; a capability that is itself a gate). The FTFLAG-CAP-2 warnings on live pre-rule specs reach zero (a done story's capability is retrofitted at the CAP; its spec is never rewritten). No station's exit-code domain changes. An invariant's switch makes the dependent verb refuse, never re-opens the defect. A retrofit key is ON everywhere on mint day, so its Q4 clock runs from that day and the owning station's retirement story is minted with it. *Inventory and the measure: Doctor's. Retrofit stories: each Smith's, minted after the inventory lands (executed 2026-10-26, operator rulings R1–R8).*

**After:** Doctor shall inventory each station's runtime-reachable capabilities against the flag tree, so each Smith can retrofit one flag per capability.

**Where the rest stands:** `capabilities-pyforge-guild.md` § FTFLAG-CAP-7

### CHNSTN-CAP-1 (line 59; owner Dream `docs/dreams/one-chain-per-station.md`)

**Before:** New work is a dated section in the station Dream, a memlog append and a `CAP-n` on the station Spec, and a Story. A *new* `docs/dreams/*.md` or `specs/spec-*/` folder carries a frontmatter `fold-exemption:` from the closed list `different-owner` · `different-lifecycle` · `cross-station-seam` · `governance`. A dated section *is* a Dream seed (compatible with the 2026-09-12 ruling). Success: `AGENTS.md`, `CLAUDE.md`, and `docs/dreams/README.md` state the rule and the list; the Lexicon amendment is logged in `spec-pyforge-charter`'s memlog.

**After:** Each station chain shall take new work as a dated Dream section, memlog append, `CAP-n` and Story, and a new folder only with `fold-exemption:`.

**Where the rest stands:** `capabilities-pyforge-guild.md` § CHNSTN-CAP-1

### CHNSTN-CAP-2 (line 60; owner Dream `docs/dreams/one-chain-per-station.md`)

**Before:** A doctor source that fails any new Dream or Spec folder (against a dated baseline) lacking a valid `fold-exemption:`; wired into `detectors-ci` as a real FAIL, not advisory. Success: An unexempted new folder reds CI; this Spec's own Dream (exemption `governance`) passes.

**After:** A doctor source shall fail, in `detectors-ci`, any new Dream or Spec folder that lacks a valid `fold-exemption:`, judged against a dated baseline.

**Where the rest stands:** `capabilities-pyforge-guild.md` § CHNSTN-CAP-2

### CHNSTN-CAP-3 (line 61; owner Dream `docs/dreams/one-chain-per-station.md`)

**Before:** The whole chain is rebased to one current state across all four BMAD phases — analysis, planning, solutioning, implementation — numbered sequentially from 1, no gaps, no legacy ranges. (a) `covers-dreams:` on `spec-pyforge-<s>` for every folded Dream; (b) CAPs re-minted sequentially with provenance for every open *and* shipped Spec (`CAP-n ← spec-old CAP-m, shipped <date>`); (c) old Spec folders become `absorbed` pointers keeping their memlogs; (d) each folded Dream's whole body carried verbatim into a dated section of `pyforge-<s>.md`, and its file moved to `archive/docs/dreams/` with no banner (CHNSTN-CAP-11, 2026-09-29, which superseded the step this line named until 2026-11-25: Dreams archived in place with `Consolidated into` banners); (e) surface manifests merged with scoped baseline stamps; (f) PRD re-derived with FR ← CAP; (g) `epics.md` re-derived with epics and stories renumbered sequentially, story-spec files renamed with their stories, and the ledger regenerated from the Tier-3 feed through a **re-key map** (old key → new key, shipped in the PR) so a `done` row moves as `done`, never as drop+add. Done work keeps its status, not its number. The record survives; derived bodies are disposable (Constraints, precedence). Success: Exactly one Spec folder with an open status per station **plus its declared seams** — a folder that survives the fold carries `fold-exemption: cross-station-seam` (marshal: `spec-pyforge-core`, `spec-pyforge-testing-charter` — the kernel and the testing kit, imported by every other station, regenerated by the foundry as their own leaves); `dream-chain`, `dreams-hygiene`, `spec-surface`, `chain-completeness`, `story-status` green; every prior memlog entry still present.

**After:** Each station fold shall rebase its chain to one current state across the four BMAD phases, numbered from 1 with no gaps.

**Where the rest stands:** `capabilities-pyforge-guild.md` § CHNSTN-CAP-3

### CHNSTN-CAP-4 (line 62; owner Dream `docs/dreams/one-chain-per-station.md`)

**Before:** The station Spec's memlog is a per-CAP-range shard set (or a compiled summary the derive reads first); `memlog.py append` routes by CAP. Mandatory before the marshal pilot's fold lands. Success: A marshal re-derive reads less than the whole log; entry count is preserved across the shard.

**After:** The station Spec's memlog shall be a per-CAP-range shard set that `memlog.py append` routes by CAP.

**Where the rest stands:** `capabilities-pyforge-guild.md` § CHNSTN-CAP-4

### CHNSTN-CAP-5 (line 63; owner Dream `docs/dreams/one-chain-per-station.md`)

**Before:** *(amended 2026-10-26: a requirement cites defined CAPs only; the 2026-10-25 "cite the constraint" rulings are reversed — CHAIN-STANDARD §12)* Every requirement in a PRD (`FR-n`, `NFR-n`, or a lettered NFR family `NFR-<L>n`) cites one or more *defined* capabilities — `← CAP-m` against the station Spec's definition lines, or `← spec-<x> CAP-m` against the named Spec's — and nothing else: never a Spec Constraint, a Charter clause, an AD or a decision id. The arrow is traced from the CAP's intent and success, never numbered in sequence. A Spec Constraint reaches code through an AD that names it by its bolded lead; a Constraint that promises a user- or operator-visible guarantee is minted as a CAP through `bmad-spec` with the Constraint as provenance; a HOW-only PRD line is not a requirement and lives in the PRD's Constraints and Guardrails section naming its AD. Each PRD's frontmatter carries `fr-derivation-from: <date>` and the PRD is re-derived as a step of each fold PR, never backfilled later. Doctor `fr-without-cap` (doctor DOCTOR-CAP-92) fails a post-date requirement with no CAP, a non-CAP arrow, a cite that resolves to no definition line, an unhyphenated, malformed or duplicate id and a counted run — on new findings only, against `docs/governance/fr-baseline.json`, which only shrinks. Success: Zero non-CAP arrows and zero post-date requirements without a CAP fleet-wide; the baseline's `projects` map is exactly the pre-rule arrowless population and shrinks as each station's backfill story lands; `fr-without-cap` green on `main`.

**After:** Every PRD requirement shall cite one or more defined capabilities, never a Constraint, a Charter clause, an AD or a decision id.

**Where the rest stands:** `capabilities-pyforge-guild.md` § CHNSTN-CAP-5

### CHNSTN-CAP-6 (line 64; owner Dream `docs/dreams/one-chain-per-station.md`)

**Before:** The eight `spec-pyforge-<s>` read **`ready`** — "the contract binds" — and stay there; `shipped` belongs to CAPs (each reads `(ready <date>)`, then `(shipped <date>)`, or `(retired <date>[: <reason>])`; CHAIN-STANDARD § 4) and stories. *(Corrected 2026-09-16 from `in-progress`: that is a state, not an act, and vocabulary CAP-1/2 already wanted it gone — it retires from the Spec enum at the rebase, 17 → 0.)* Station Dreams then read `specified` by the README's existing rule ("a Spec at `ready` or beyond") and never flip again — no fifth status (the roster's act-based ladder rejected `building` for the same reason it would reject `living`). One README sentence records the consequence; the eight `realized` station Dreams that today carry progress phrases under a terminal label (`status-body-consistency` warns on herald, marshal, mason) are corrected by the same act. Success: No station Spec is terminal; every station Dream reads `specified`; `status-body-consistency` reports zero findings on the eight station Dreams; `dream_statuses` in the roster is unchanged; no Spec in the fleet reads `in-progress`.

**After:** Each of the eight `spec-pyforge-<s>` Specs shall read `ready` and stay there, `shipped` belonging to capabilities and stories.

**Where the rest stands:** `capabilities-pyforge-guild.md` § CHNSTN-CAP-6

### CHNSTN-CAP-7 (line 65; owner Dream `docs/dreams/one-chain-per-station.md`)

**Before:** `spec-foundry-regenerate-not-fold`'s memlog names the eight folded station Specs as B's starting five-fields (its CAP-5, "one starting contract across two git roots") **and names this standard** — Dream-append-first, the exemption list, the seam rule, FR ← CAP — as B's starting discipline, so the shape is evergreen across both roots. Success: The first entry existed before the second station fold (steward) landed. The leftover 2026-09-17 CHNSTN-CAP-7 memlog line on `spec-foundry-regenerate-not-fold` names the six parallel-fold Specs (`spec-pyforge-atlas`, `spec-pyforge-doctor`, `spec-pyforge-herald`, `spec-pyforge-mason`, `spec-pyforge-scribe`, `spec-pyforge-warden`); marshal and steward were already named. All eight starting five-fields are on that memlog.

**After:** The memlog of `spec-foundry-regenerate-not-fold` shall name the eight folded station Specs and this standard as B's starting five-fields and discipline.

**Where the rest stands:** `capabilities-pyforge-guild.md` § CHNSTN-CAP-7

### CHNSTN-CAP-8 (line 66; owner Dream `docs/dreams/one-chain-per-station.md`)

**Before:** CHNSTN-CAP-3 executed on pyforge-marshal: 58 Spec folders → 1, 55 Dreams → 1 (eight already folded 2026-08-08), CHNSTN-CAP-4 sharding live, CHNSTN-CAP-5 PRD re-derive done. Success: Marshal renders one Dream, one Spec, one PRD, one spine, one `epics.md`; planning detectors green; `fleet-picture` story counts unchanged; CHAIN-STANDARD §7 checklist green.

**After:** The marshal fold shall execute CHNSTN-CAP-3 on `pyforge-marshal`: 58 Spec folders to 1, 55 Dreams to 1, sharding live, PRD re-derived.

**Where the rest stands:** `capabilities-pyforge-guild.md` § CHNSTN-CAP-8

### CHNSTN-CAP-9 (line 67; owner Dream `docs/dreams/one-chain-per-station.md`)

**Before:** `CHAIN-STANDARD.md` (companion) holds the fleet's terms, each defined once (§ 0: A writes every Dream, Frame, Spec and the capability ledger until the flip, and B rebuilds from Dream plus memlog and the re-derived Spec, a Frame being a pointer, not a seed), the hierarchy (one of each per station, plus declared seams, the Guild chain and marshal's declared factory-doc set), the relations (every arrow points up: Dream section → CAP → FR → AD → Story → ledger key → story spec → code), the sequence (four BMAD phases, seven acts, none skipped), one closed status enum per tier and three closed CAP markers (`(ready <date>)`, `(shipped <date>)`, `(retired <date>[: <reason>])`, each taking optional qualifiers after a semicolon), one name-form per concept, one id family per job, and the fold-PR checklist. Composed from the existing rulings — `vocabulary-one-name-one-job` CAP-1..8, the steward spine's station token, the README ladder, AGENTS.md § Dates, the Charter Lexicon — **with their grandfathering removed**, never new vocabulary. The rebase is when grandfathering ends: every story minted through one function (the 53 spelling divergences go), `DW-<STATION>-<n>` as the one deferred-work family (1,338 ids re-key through the fold map), `<STATION>-<n>` as the one rule-id family per station (the 14-prefix long tail retires), memlog types closed at the 13 live ones. Code-cited ids migrate when their module is next touched — a planning artifact never waits on code. Success: The page exists as a companion; each fold PR's §7 checklist is green; detectors read the declared vocabulary source (vocabulary CAP-2), never the page; every rule on the page cites the ruling it comes from; after the last fold, zero topic-word `DW-` families and zero station-local rule-id prefixes remain in planning artifacts.

**After:** `CHAIN-STANDARD.md` shall hold the fleet's terms, each defined once, with their hierarchy, relations, sequence and the fold-PR checklist.

**Where the rest stands:** `capabilities-pyforge-guild.md` § CHNSTN-CAP-9

### CHNSTN-CAP-10 (line 68; owner Dream `docs/dreams/one-chain-per-station.md`)

**Before:** Any agent keeps one chain per station by three verbs: **lock** (Dream-append-first plus `chain-sprawl-check`; day-to-day after the eight station folds is CHAIN-STANDARD §3 — append → memlog → spec → FR ← CAP → story), **exemption** (a new Dream or Spec folder only when `fold-exemption:` is a value from `guild-roster.json` `fold_exemptions`), and **mop** (a fold PR only as cleanup when unexempted satellites already reached `main` — one station, one PR, `fold/<s>`, CHAIN-STANDARD §7). An unexempted satellite on a PR is rewritten to a dated station-Dream section plus a station Spec CAP and the extra file is dropped. The ritual is harness-neutral: the page is the checklist, not a vendor workflow. Success: A new effort adds a dated Dream section, a CAP, and a Story — not a folder; an unexempted satellite file does not land; a mop PR's §7 checklist is green; archived Dreams and absorbed Specs stay archived/absorbed; the ritual can be run from this Dream + this Spec + CHAIN-STANDARD with no harness-specific store or dispatch path.

**After:** Any agent shall keep one chain per station by three verbs: lock, exemption and mop.

**Where the rest stands:** `capabilities-pyforge-guild.md` § CHNSTN-CAP-10

### CHNSTN-CAP-11 (line 69; owner Dream `docs/dreams/one-chain-per-station.md`)

**Before:** Everything the fleet retires leaves the live tree for one place, `archive/<original path>`, structure-preserving (the rule `archive/docs/README.md` already states), and nothing is deleted. A folded Dream leaves `docs/dreams/` only when its whole body sits, verbatim, in a dated section of its station Dream, with its headings demoted one level. It then moves with `git mv`, and every path reference is repointed. No `Consolidated into` banner: a Dream is live in `docs/dreams/` or archived under `archive/`. The order is: archived Dreams first; then the absorbed and archived Spec folders, each moving with its memlog and every companion; then `docs/intake/`, which keeps only its README, and `docs/specs/`, whose legacy intake-spec tier retires once its last files are carried into a station chain or archived. `docs/dreams/archive/` and atlas's `spec-archive/` fold in. A doctor check proves a fold complete before its file moves. Supersedes CHAIN-STANDARD §7 item 4 and §10 lesson 44. (Operator ruling 2026-09-29.). Success: CHAIN-STANDARD §7 item 4 requires the verbatim fold and the move, and §11 states the one archive home. After the station fold PRs, no file in `docs/dreams/` reads `status: archived`, and the doctor check finds each archived Dream's paragraphs in its station Dream. `docs/dreams/archive/` and atlas's `spec-archive/` are gone. `docs/intake/` holds only its README. `docs/specs/` is gone, with `CLAUDE.md`'s legacy index, `AGENTS.md`'s Tier 1 row and doctor's `check_spec_indexed` retired in the same PR. The console's Archived column still counts archived Dreams. Every move is a `git mv`.

**After:** Each fold shall move what the fleet retires to `archive/<original path>`, preserving structure and deleting nothing.

**Where the rest stands:** `capabilities-pyforge-guild.md` § CHNSTN-CAP-11
