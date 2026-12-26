---
title: '164.4: Each station''s Specs fold into its initiative, the citations are repaired, and one map joins the ids'
type: story
parent: epic-the-estate-installs-bmad-v7-from-a-lock-and-its
after: ['164.3']
hitl: false
build_type: chore
v6_status: in-review
created: '2026-12-12'
story: 164-4-each-station-s-specs-fold-into-its-initiative-the-citations-are-repaired-and-one-map-joins-the-ids
spec: spec-pyforge-steward
difficulty: 'high'
review_loop_iteration: 2
surface: ["scripts/bmad_v7_fold.py", "scripts/bmad_v7_fold_check.py", "docs/foundry/capability-id-map.yaml", "docs/foundry/capability-ledger.yaml", "docs/governance/bmad-v7-conversion-judgments.toml", "src/shared/packages/pyforge-steward/tests/unit/test_bmad_v7_fold.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/cutover_ledger.py", "src/shared/packages/pyforge-steward/tests/unit/test_cutover_ledger.py", "src/shared/packages/pyforge-steward/tests/unit/test_cutover_ledger_check.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_ledger.py", "src/shared/packages/pyforge-doctor/tests/unit/test_capability_ledger.py", ".github/workflows/pyforge-station-tests.yml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-*/**", "_bmad-output/program-pyforge/migration-v6-v7/**"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md
  - .agents/skills/bmad/scripts/migrate_v6.py
  - _bmad/method/scripts/tickets.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/bmad_spec_lint/spec_lint.py
warnings: []
deferred:
  - summary: the conversion moved each Spec's companions one folder up without rebasing their relative paths
    evidence: |-
      `pyforge-steward/ARCHITECTURE-SPINE.md` (v6 depth six, v7 depth five) names `../` six times to reach the repository's `archive/` at v6 and six times after Story 164.3's conversion, and seven times after the fold; after the conversion those paths point above the repository root, and the fold keeps their target (judgment F12) with one `../` more. The fix belongs to the conversion (Story 164.3's fix lane), not to the fold.
      2026-12-12, read at the close: the conversion moves each Spec folder whole and unchanged at `scripts/bmad_v7_convert.py:393-394` (judgment J07); the re-review corrected the `../` counts to six, six and seven.
    location: scripts/bmad_v7_convert.py:394
    severity: low
  - summary: the repair prefixes a v6 heading example inside a companion
    evidence: |-
      `foundry-capability-ledger/extract.md` § Heading forms shows `- **CAPBLT-CAP-1 — Tracked ledger.**` as the example of the form `**CAP-n — title**`: the repair read the example's bare `CAP-1` as the Spec's own capability (judgment F05). The extract's reader is re-pointed in Story 165.7, which can restore the example.
      2026-12-12, read at the close: the example row is at `:59` of the extract.
    location: _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/foundry-capability-ledger/extract.md:59
    severity: low
  - summary: references to a folded Spec's folder whose files went to two places, and globs over one, are listed, not rewritten
    evidence: |-
      `--repair` (judgment F18) rewrites the stale references the fold leaves: on a clone of the folded store, 1,132 lines (653 naming a memlog, 281 a `SPEC.md`, 202 a folder or companion; 354 of them plan and story `context:` entries, 9 `marshal-policy.toml` lines). It lists 50 references to a folder whose files went to two places (`spec-pyforge-unifying-strategy/` among them) and 6 globs (`docs/governance/spec-feature-flag-governance/**` in three `marshal-policy.toml` files); the right new value for each is a reader's call.
      2026-12-12, read at the close on the wave's branch: the listing of a folder whose files went to two places is at `scripts/bmad_v7_fold.py:1404` and that of a glob at `:1399`.
    location: scripts/bmad_v7_fold.py:1404
    severity: low
  - summary: a plan that declares an absorbed table Spec reads its bare ids as the station Spec's
    evidence: |-
      Ten plans declare a table Spec of their initiative in `spec:` (steward: pyforge-unifying-strategy 3, python-foundry-cutover 2, foundry-regenerate-not-fold 1, foundry-capability-ledger 1; marshal: pyforge-core 2, pyforge-testing-charter 1); 88 bare ids in them read as the station's where no marker reads them (F06), as `story-every-plugin-registration-name-starts-with-its-p-plan.md` line 38 (`spec: spec-pyforge-unifying-strategy`) now cites `STEWRD-CAP-18` for unifying's CAP-18. Reading a declared table Spec's own prefix is a new judgment for the lead.
      2026-12-12, the separate re-review of Story 164.4 (its DEFER 1) and the lead session's decision: fixed in the code before the fold ran, as judgment F20 (an unmarked bare id of a plan that declares a table Spec other than the station's reads as that Spec's: 88 tokens in 10 plans, marshal 19 and steward 69, of which 11 name a number their Spec lacks and are listed). Read at the close, the rule is at `scripts/bmad_v7_fold.py:608`. The entry stays in the list for the lead session to close; this close does not edit the deferred-work ledger.
    location: scripts/bmad_v7_fold.py:608
    severity: medium
  - summary: the Canopy satellite of steward's PRD cites unifying's numbers, which read as steward's
    evidence: |-
      `prd-pyforge-steward-2026-07-25.md` § Satellite: Canopy (from line 386, to § Satellite: bmad-suite lifecycle) was `prd-pyforge-unifying-strategy-2026-08-24`; its 52 bare ids (`CAP-19 (query plane) reopens this PRD`) were written against spec-pyforge-unifying-strategy's numbers and read as STEWRD by F06 and F14, as on `24df28c0db`.
      2026-12-12, the separate re-review of Story 164.4 (its DEFER 2) and the lead session's decision: stays a deferral, owner the post-fold spec-text pass.
    location: _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/prd-pyforge-steward-2026-07-25/prd-pyforge-steward-2026-07-25.md:386
    severity: medium
  - summary: a qualifier on the line before a bare id is not read
    evidence: |-
      `epic-token-economy-in-effect.md` line 24 ends "and Unifying" and line 25 opens with the id; the fold reads lines one at a time, so the id took the marker reading (`MARSHL-CAP-190`) where the text names Unifying's CAP-17. Either reading the fold can make is wrong; the line wants a hand edit after the fold.
    location: _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-token-economy-in-effect/epic-token-economy-in-effect.md:24
    severity: low
  - summary: "the planning-store one-resolver guard names no exemption for the fold scripts, which hold the store's path constants as the conversion script does"
    evidence: "2026-12-12, the separate review of Story 164.4 (it flagged `scripts/bmad_v7_fold.py:2,61,62,63,64` and `scripts/bmad_v7_fold_check.py:44` on the lane). Read at the close: `NAMED_EXEMPTIONS` names `scripts/bmad_v7_convert.py` and `scripts/bmad_v7_verify.py` only; `scripts/bmad_v7_fold_guild.py` of Story 164.10 is the third script. The lead session's decision: the wave 2 integration change adds the three."
    location: "tests/scripts/test_planning_store_has_one_resolver.py:43"
    severity: medium
  - summary: "an epic that realizes another initiative's capability restates it under the foreign prefixed id (judgment F08), so the capability's home initiative reads it uncovered: 44 foreign covers, 17 ids uncovered at their home (steward 8, marshal 7, doctor 1, mason 1)"
    evidence: "2026-12-12, the separate review of Story 164.4. The judgment's own text says marshal Story 166.4 stops on that question; owner: steward Story 166.4 (the guild initiative passes v7's ticket trace)."
    location: "docs/governance/bmad-v7-conversion-judgments.toml:313"
    severity: medium
  - summary: "seven readers match a bare `CAP-(\\d+)` and so do not see a prefixed id: `scripts/ad_citation_check.py:146`, `scripts/deck_currency.py:148`, doctor `sources/one_chain.py:373`, `sources/board.py:262` and `sources/capability_effect.py:72`, steward `tests/meta/test_cap_citations.py:160`, marshal `core/challenge.py:753`"
    evidence: "2026-12-12, the separate review of Story 164.4 (it gave the lines of the lane, which read the same on the wave's branch at the close). The form it asks for is `(?:[A-Z]{2,6}-)?CAP-n`, resolved through `capability-id-map.yaml`'s `cited_as`. Owners it named: marshal Story 139.19, doctor Stories 83.3 and 83.4, steward Stories 165.5, 165.7 and 165.13."
    location: "scripts/ad_citation_check.py:146"
    severity: medium
  - summary: "the Spec frontmatter keys the ticket does not carry (judgment F07 keeps four) live only in the archive copy of each Spec"
    evidence: "2026-12-12, the separate review of Story 164.4. Owners it named: doctor Stories 83.3 and 83.4."
    location: "scripts/bmad_v7_fold.py:996"
    severity: low
  - summary: "upstream's `(event) folded ...` memlog lines carry stale `R<n>` numbers (`CAP-1 is R75`) and, the review says, fake capability ids numbered from one and two thousand, and the memlog frontmatter of the second and later Specs of a station is dropped"
    evidence: "2026-12-12, the separate review of Story 164.4 (read at the close: the first such line of the steward memlog, `CAP-1 is R75, CAP-2 is R76`). The lines are upstream's and the memlog may only be appended to; no owner was named."
    location: "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md:1678"
    severity: low
  - summary: "four tokens in the companions of foundry-capability-ledger read CAPBLT where the text names the Unifying Spec's unprefixed numbers: `extract.md:88`, `modes.md:216`, `remode-2026-11-10.md:56` and `:64`"
    evidence: "2026-12-12, the separate re-review of Story 164.4 (it named `extract.md:83` on the lane; read at the close, the token is at `:88`). The lead session's decision: stays a deferral, owner the post-fold spec-text pass."
    location: "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/foundry-capability-ledger/extract.md:88"
    severity: low
  - summary: "this Result quotes the capability-ledger row of the accelerator contract as `daf:ACCEL-CAP-1` in its first and its Ledger bullets, where the row's id is `daf:CAP-1` (`docs/foundry/capability-ledger.yaml:6222`): the repair rewrote an id quoted inside a sentence"
    evidence: "2026-12-12, the lead session's note on the landing of Story 164.4 (the repair `789b56a144` of the story files landed after the fold). The text is left as the repair wrote it. The wave 2 integration change makes the repair leave a quoted ledger-row id."
    location: "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-installs-bmad-v7-from-a-lock-and-its/tickets/story-each-station-s-specs-fold-into-its-initiative-th.md:121"
    severity: low
  - summary: "the bare ids `CAP-13` and `CAP-17` of a sentence that names `spec-pyforge-marshal` stay listed, where reading them as marshal's was right"
    evidence: "2026-12-12, the lead session's note on the fix pass of Story 164.4 (running note of the correction `3d8d37d3bf`): the listing is conservative. The post-fold spec-text pass may read them `MARSHL-CAP-13` and `MARSHL-CAP-17`; the same holds for the four tokens of the plan of the cap-1-2-4-5 story at lines 70, 274, 398 and 400."
    location: "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-a-seed-adopted-repo-edits-its-own-files-and-keep/tickets/story-seed-accept-records-an-intended-edit-and-repo-ow-plan.md:128"
    severity: low
id: 4
---

<intent-contract>

## Intent

**Problem:** after Story 164.3 each station's Specs still sit in `spec-*/SPEC.md` folders inside its initiative. v7's fold (`migrate_v6.py --fold-specs`, as shipped in 7.2.1) reads a capability only as `- **CAP-<n>** …`, refuses numbers two Specs share, rewrites every `CAP-n` in its reach to the folding Spec, drops handles, markers and four frontmatter keys, and leaves the ids plain, which `tickets.py trace` reads as undeclared.

**Approach:** a tracked script, `scripts/bmad_v7_fold.py`, runs after the conversion. For each initiative it archives each `SPEC.md` byte for byte, copies the initiative aside, seals every capability token the fold could reach, rewrites the Spec into the form the fold reads, runs upstream's fold one Spec at a time in a fixed order, and repairs every id from the copy: `<PREFIX>-CAP-<n>` for capabilities, `<PREFIX>-REQ-<n> (FR-<n>)` for PRD lines, the same ids in every cover place, and each citation of another Spec restored to that Spec with its prefix. `scripts/bmad_v7_fold_check.py` is the citation check and the verifier. `docs/foundry/capability-id-map.yaml` holds the prefix table (ruling (bp)) and one row per capability.

## Boundaries & Constraints

- Upstream's fold runs as shipped; no installed v7 file is edited.
- The conversion script and its verifier are not changed: Story 164.3's fix lane owns them.
- The four governance Specs fold in Story 164.10; the live citations outside the store take the prefixed ids in Story 165.13; re-pointing the readers of a `SPEC.md` is the work of Stories 139.19, 83.3, 83.4, 165.5 and 165.7.
- No `SPEC.md` or `.memlog.md` is edited by hand: every move in the store is script output (one commit).
- Hand-written in the store: this file, and `extract.md`'s heading forms (ruling (bn)), written after the fold because the fold moves that companion.

## Acceptance Criteria

The criteria are the Story's Given, When, Then and And in `archive-v6/epics.md` (`### Story 164.4:`, line 11761), not restated here. The Result below answers each clause of the Then and the And.

## Result

Built on `v7-w2-store-b` from `de4ac75cda`, in four commits: (1) the fold, the check, the prefix table, the judgments F01 to F12 and the fixture tests; (2) the `daf:ACCEL-CAP-1` ledger row and the two readers with their tests; (3) the fold's output only, from `python scripts/bmad_v7_fold.py --root .`; (4) this file and `extract.md`.

- **Fold, no refusal:** exit 0 on all eight initiatives. Requirement lines after each Spec's fold: atlas 151; doctor 147; herald 131; marshal 577, 594, 602; mason 101; scribe 64; steward 274, 302, 317, 322, 325; warden 79.
- **Counts retaken:** 948 lines begin `- **CAP-` (Given: 946): 932 capability headings and 16 under other sections; 939 capabilities, the six `pap:` and `daf:ACCEL-CAP-1` among them; 43 `verified:` lines (Given: 43), carried word for word (steward 15, unifying 21, mason 7); 16 tracked files cite the `daf:` form (Given: 8, before the conversion copied the archive).
- **Map:** 939 rows, one per capability, no two sharing a prefixed id, each naming a capability-ledger row; plain YAML (a test fails a planted anchor or tag).
- **Ledger:** one row more, `daf:ACCEL-CAP-1`, with `pap:PLTFRM-CAP-1`'s mode and expiry; each reader lists the `daf:` heading, and fails a ledger without its row and a `daf:` row no heading defines (tests run red first).
- **Ids:** every requirement line reads `<PREFIX>-CAP-<n>` or `<PREFIX>-REQ-<n> (FR-<n>)`; no `R<n>` wrapper or placeholder is left; tests fail each wrong form the Then names.
- **trace, after the fold** (declared, uncovered, dangling, drift): atlas 151, 95, 0, 0; doctor 147, 78, 0, 0; herald 131, 89, 0, 0; marshal 602, 463, 0, 0; mason 101, 23, 0, 0; scribe 64, 26, 0, 0; warden 79, 27, 0, 0; steward 325, 113, 0, 0 on a tree converted with the string-`context` fix of Story 164.3's fix lane (on the tree of commit 3, trace refuses steward's initiative on that defect). The counts equal those of the same repair without the prefix.
- **Citation check:** exit 0; on the fixture it exits 1 on a planted rewritten citation and on a planted rewritten list continuation.
- **Reruns:** two runs differ in no byte; a rerun on the folded tree changes nothing.
- **Frontmatter:** each initiative ticket holds the four keys as mappings by Spec slug; `tickets.py status` exits 0.
- **Companions:** beside the ticket for the six single-Spec initiatives; in the folder the table names for steward's five and marshal's three.

### Fix after review (S1, D1, D3, D11, D12)

Eight commits on top of Story 164.10's (code, tests and `docs/governance/` only), proven on a clone at `68f0af4e96` with `3ea4e2c93b`, `6eafc6f747` and the first seven picked; the eighth moves one test's companion to a path the repository does not hold, so the station-tests trigger map does not read it as a repository file.

- **S1, readings by file kind:** a bare id reads through an absorbed Spec's marker (F05) only in a build plan whose `spec:` is not the station's, a story file with no plan, and an epic's own file; elsewhere a token a marker could read stays as written and is listed (F13); an arrow-led id is the station's (F14), except a remark `CAP-m (← CAP-n` after a capability id, which stays (12 plan tokens); a list takes one reading or is listed whole (F15). Census of the bare ids the fold changed: F05 readings now 1,304 in plans and 106 in epic files, none in PRDs (127 on `24df28c0db`), architecture (38) or other files (153). Of the PRD heading lines F05 read on `24df28c0db`, 25 are `####` arrow headings (an earlier count said 30, as 26 and 4), and all 25 now read the station's capability.
- **D1:** a run copies the store and the map aside, folds in place and writes both back on a refusal (F16); the tree is byte for byte as it was after a refusal in the last initiative (two cases). Folding a staged copy instead lost companions outside the store, so the fold runs in the tree.
- **D3, `--repair`:** late qualified and continued citations take their prefixed ids from the map's `cited_as`; a bare id only in a plan, as the station's, when the map defines it, no marker the plan names reads its list and the fold record does not list it (F17); paths to a folded Spec's files and folders take their homes (F18); a relative path the conversion kept in a file it moved is read from its v6 folder (F19). On the folded clone (stations and guild): 1,136 lines changed (1,132 paths, 4 relative paths in doctor's and scribe's glossaries), no citation; 2,942 tokens listed with their reason; a second run changes nothing. With 40 late citations and 40 stale paths planted, it restores 79 lines and leaves one `…`-glued path; the check's findings are the same as before the plants; a second run changes nothing.
- **D11:** each of A04, A05, A06, A07, A14, A19, A22, A23, A26 and A27 is killed by a new test, each run on a scratch copy.
- **D12:** the check reads each bare id the fold changed against the reading its file permits; keeps each rewritten line's words beyond ids and paths (a glued range's number, a companion's text); holds each requirement line's intent, success and sub-entries word for word under upstream's join; and holds every memlog line.
- **`--check`** passes `--before` through and refuses without it.
- **On the clone:** fold exit 0; check exit 1 on one finding, steward's eight plans with a string `context:` (Story 164.3's fix lane); `bmad_v7_verify.py` exit 0 for all eight stations; trace dangling 0 and drift 0 for the seven others, steward refused on the same `context:`; a rerun changes nothing; `0ff271874f` picks clean; `--station guild` after `3ce0e775f8` writes the guild's files as `106d87ae5a` has them. After `3ce0e775f8`, the check also names its hand edit of steward's `marshal-policy.toml` (2,011 lines before the fold, 2,010 after).
- **Judgments:** F05 restated; F13 to F19 added; F20 and F21 added by the fix pass below, which also amends F13 and F14.
- **Fix pass after the re-review (D1, D3 to D5, text):** (1) a plan whose `spec:` names a table Spec other than the station's reads an unmarked bare id as that Spec's, and lists one it does not define (F20): 88 tokens in 10 plans (marshal 19, steward 69). (2) a provenance marker is a Spec's name and number with a space between; `reads spec-x:CAP-n` is an annotation, in no marker and no `cited_as`; in a plan or an epic file it is evidence about the bare number it names (F22): that Spec's when the file or the line cites that Spec, listed otherwise, never the station's; outside those files a number it names stays as written and is listed as before (F13). Against the previous fix, 3 tokens in 3 plans read differently: the two steward Pages plans' `CAP-56` now read `HERALD-CAP-56` (was `STEWRD-CAP-168`, a marker read through an annotation), and the marshal dispatch-verification plan's `CAP-17` reads `MARSHL-CAP-190` through its one real marker; the 6 marshal `CAP-17` and `CAP-13` tokens (token-economy plan 4, seed-accept plan 2) stay as written and listed, as before. (3) the left-hand id of a re-key never reads as the station's (F21), also when it follows a bracket, the targets of the re-key before it, or a wrapped arrow: 10 ids in 3 plans (marshal 3, scribe 7) stay as written and are listed, and `--repair` leaves them; one id the wrapped arrow points at (marshal `CAP-290`) is read. (4) not done: the seven dangling relative `../../../spec-X/.memlog.md` links were not reproduced; on the repaired tree every plan's link to a Spec's `.memlog.md` resolves. (5) the PRD count and the `../` count above are the measured ones.

### Reviews and `done`, 2026-12-12 (the lead session)

Two review rounds, so `review_loop_iteration` is 2. The separate review (reviewer `aec5987ba88deb42b`, lane
`v7-w2-store-b`, head `0ff271874f` on base `de4ac75cda`) sent this Story back once, on S1: the provenance reading of a bare
`CAP-n` (judgment F05) ran for every file that names an absorbed Spec, where the Story's Then limits it to a plan; 1,861
bare tokens changed number by provenance (plans 1,406, epic files 137, PRDs 127, other documents 191), among them 25 PRD
`#### FR-n ... <- CAP-n` headings re-pointed to a wrong capability. The lead session sent the fold's four fix-now items
(S1, D1 no rollback, D3 a repair mode, D11 and D12 test and check gaps) to one fix lane, `v7-w2-store-d`. The re-review
by the same reviewer passed it (`ddb65816d6..8ad623e947`). Its DEFERs 1, 3 and 4 (a plan that declares a table Spec, a
provenance annotation read as a marker, a re-key's left-hand id) and 5 (seven relative links to a Spec's memlog) went, by the
lead session's decision, to a second fix pass (`8ad623e947..d7d60e3891`) in the code before the fold ran, with no third
review; that pass did not reproduce DEFER 5 (on the repaired tree every plan's link to a Spec's memlog resolves).

Measures, as the reviewers took them. First review: the fold rerun on a clone at `68f0af4e96` was byte for byte equal to
the lane's output tree `24df28c0db`, a second run said "nothing to fold", and the pick of `0ff271874f` was clean; the 14
archive copies equal; 939 capabilities, each with one requirement line, intent, success and sub-entries word for word, 127
`verified:` lines verbatim, memlogs losing no line, surface globs 373 of 373; map schema v1, 939 rows, 20 prefixes, no
duplicate; the ledger at 969 rows; `tickets.py trace` dangling 0 and drift 0 for seven initiatives (steward refused on
eight plans whose `context:` was a string, a defect of Story 164.3's lane); `bmad_v7_verify.py` exit 0 for all eight
stations; steward's package half 1 failing id and its live half 92, all failing at the base too; `lint-types` 0; 16 mutants
killed and 11 surviving; the check script caught 10 of 15 plants. Re-review: the fold exit 0 in 191 seconds, 94 files
differing from `24df28c0db`, the map identical, 981 changed tokens classified with 0 unexplained, the 25 PRD arrow
headings right; a refusal and an exception plant left the tree identical; `--repair` made 1,136 changes on the first run
and 0 on the second, over 607 files and none of memlog, archive or migration, restored 10 planted late citations and left 6
controls; 10 of 10 fold mutants killed; the check caught 7 planted wrong readings and 5 plants of the D12 comparisons,
one finding each; no new red id (package half 1 red, `test_catalog_argv_cited_in_tracked_install_matrix`; live half the
same 92; 28 new fold tests green); `lint-types` 0; the ratchets the same.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The send-back went to one fix lane with the four fix-now items; the guard exemption, the foreign covers, the
   prefixed-id readers and the rest stay deferrals with the owners the review named (entries above).
2. The fold is one-shot and its output is not committed until the lead runs it, so wrong readings are fixed in the code
   before it runs (fix-now: a post-fold repair would cost more). The second fix pass was accepted by the lead session's
   mechanical check, with no third review. Its first check failed: 6 of the 9 tokens of item 2 read wrong (two steward
   Pages plans' `CAP-56`, which is herald's, and four marshal `CAP-17` tokens of the cap-1-2-4-5 plan); it went back to the
   same fixer, and the correction `3d8d37d3bf` passed: only 8 tokens differ from the second pass, and only the ones named.
   The rule the lead session drew: a mechanical acceptance of a fold or renumbering change reads a sample of the changed
   tokens against the Specs they name, and does not stop at counts.
3. The Canopy satellite of steward's PRD (52 unifying ids read as steward's) and the four tokens of the companions that read
   CAPBLT stay deferrals, owner the post-fold spec-text pass.
4. The fold was landed by running it on the wave's tree, not by taking a lane's output (below).
5. At this close no capability text moves. The ledger note of `pyforge-steward:STEWRD-CAP-195` names this Story as done on the
   execution branch. This file's quotation of `daf:ACCEL-CAP-1` as the ledger row's id is the repair's (an entry above).

Landed on the wave's branch by cherry-pick: lane `v7-w2-store-d` (map lanes `store-d-a`, `store-d-b` and `store-d-c`), the
commits of this Story from `ce0333706a` (the fold, the check and the prefix table) to `dfec6fa347` (the last fold fix),
and the story file's commits from `525e9a1942` to `5f1fad5036`, among commits of Story 164.10; one conflict, at
`fda18438c2`, on a trigger path, resolved by keeping the wave's broader `_bmad-output/program-pyforge/**`. Then the lead
session ran the fold on the wave's tree: the station fold `1030de6cba` (exit 0 in 2 minutes 52 seconds, 3,091 files), the
pick `3ce0e775f8`, the guild fold `604a43de16` (Story 164.10), the repair `99f034b36b` (612 files; a second run changed
nothing) and the repair `789b56a144` of two story files. The check run `--before` the pre-fold tip found one finding,
steward's `marshal-policy.toml` at 2,011 lines before the fold and 2,010 after, the known hand edit of `3ce0e775f8`.
After them: `tickets.py status` exit 0, `tickets.py trace` exit 0 for all nine initiatives, the fold, guild fold and
cutover tests 312 passed; the station-tests trigger map has the same 8 red ids as before the fold, and two doctor
capability-ledger tests were red before it.

Stays open: fourteen deferral entries in this file, five medium (the declared table Spec, which fix pass 2 closed in the
code, F20; the Canopy satellite; the guard exemption; the foreign covers; the prefixed-id readers) and nine low; steward
Story 166.4, marshal Story 139.19, doctor Stories 83.3 and 83.4, steward Stories 165.5, 165.7 and 165.13; the wave 2
integration change (the guard exemption, the quoted ledger-row id); the post-fold spec-text pass. No operator-run proof is
owed.

## Spec Change Log

No Spec text is changed by hand. The `SPEC.md` sentences that name the folded paths are listed for amendment in the hand-back.

- 2026-12-12: sent back by the separate review on S1; fixed on lane `v7-w2-store-d` and passed the narrow re-review; a second fix pass passed the lead session's mechanical check; the fold was run on the wave's tree; closed `done` by the lead session (see "Reviews and `done`" in Result).

</intent-contract>
