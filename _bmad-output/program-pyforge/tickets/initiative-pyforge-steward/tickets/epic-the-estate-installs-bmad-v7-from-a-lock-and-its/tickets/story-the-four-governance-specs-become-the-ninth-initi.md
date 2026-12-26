---
title: '164.10: The four governance Specs become the ninth initiative'
type: story
parent: epic-the-estate-installs-bmad-v7-from-a-lock-and-its
after: ['164.4']
hitl: false
build_type: chore
v6_status: in-review
created: '2026-12-12'
story: 164-10-the-four-governance-specs-become-the-ninth-initiative
spec: spec-pyforge-steward
difficulty: 'high'
review_loop_iteration: 2
surface: [".github/workflows/pyforge-station-tests.yml", "_bmad/custom/bmad-agent-architect.toml", "_bmad/custom/bmad-agent-pm.toml", "_bmad/custom/bmad-agent-po.toml", "_bmad/custom/bmad-agent-dev.toml", "_bmad/custom/bmad-agent-dev.toml", "_bmad/custom/bmad-tea.toml", "docs/governance/coverage-thresholds.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/marshal-policy.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/marshal-policy.toml", "docs/foundry/capability-id-map.yaml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/", "docs/governance/spec-one-chain-per-station/", "_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/", "_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/", "_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/"]
context:
  - docs/dreams/pyforge-steward.md
  - .agents/skills/bmad/scripts/migrate_v6.py
  - _bmad/method/scripts/tickets.py
warnings: []
deferred:
  - summary: the tests of the named readers build their own docs/governance/spec-* fixtures
    evidence: |-
      Each goes with the module it tests, in that module's Story: doctor (Story 83.3) `test_capability_ledger.py:545,563`, `test_sources_chain_dream_chain.py:636,668`, `test_sources_writer_lock.py:96,378`, `test_live_sources_board.py:31`, `test_sources_one_chain_fr_arrows.py:46,80`, `test_sources_status_body_open_questions.py:20,85`; marshal `test_challenge_core.py:189,988,990`, `test_challenge_harness.py:124,155` and `test_factory_challenge.py:939,1080,1089,1102` (Story 139.12, whose Surface names the three), `test_chain_regen.py:497` (Story 139.22, whose Surface lists it as removed) and `test_dispatch_reverify.py:361,1099` (owner unconfirmed: Story 139.2's Surface names `core/dispatch_reverify.py` and the directory `tests/unit/`, not this file; the earlier proposal of Story 139.19 was wrong, its Surface is the citation check); steward `test_cutover_ledger.py:385-403` (Story 165.5, whose Surface names the test; the code it exercises, `cutover_ledger.py`, is Story 165.7's) and `tests/meta/test_cap_citations.py:69,73` (Story 165.13, whose Surface names it); herald `test_roadmap.py:94` (Story 74.1); platform `src/platform/tests/test_console_parity_homes.py:239` (Story 165.11, whose Surface names it). Fixtures that build their own tree stay green; the live readers among them (`test_live_sources_board.py`, `test_cap_citations.py`) read nothing after the fold.
    location: src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_board.py:31
    severity: low
  - summary: steward's `test_capability_ledger_live.py` finds no live capability on the converted tree, and no Story names the module
    evidence: |-
      `tests/meta/test_capability_ledger_live.py` (steward live half, 2 ids: every ledger row reads as an orphan, `no live Spec holds this capability`) takes its live capabilities from `cutover_ledger.live_caps`, which reads the Specs' the initiative ticket files that the fold moved. Red at this Story's start too, the same ids. Nearest Story, not named as owner: Story 165.7, whose Surface names `cutover_ledger.py` and `cutover_ledger_check.py` (the two modules this test imports) and whose Then holds the ledger's rows equal to the map's; neither its Surface nor its Then names this module. No owner yet: minted on the execution branch from the wave's deferral queue (to confirm against 165.7 when it is minted).
    location: src/shared/packages/pyforge-steward/tests/meta/test_capability_ledger_live.py:122
    severity: medium
  - summary: "`spec_lint` reports 60 advisory warnings on the guild ticket, and no Story rewrites the guild's lines for the lint"
    evidence: "2026-12-12, the separate review of Story 164.10. The requirement lines are the Specs' own words and change through `bmad-agent-po`; no owner was named."
    location: "_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md:36"
    severity: low
  - summary: "requirement lines of the initiative tickets still name a `docs/governance/spec-*` folder: `DOCTOR-CAP-95` and `DOCTOR-CAP-104`, `HERALD-CAP-65`, `MARSHL-CAP-303`, `STEWRD-CAP-194`, `STEWRD-CAP-199` and `CAPBLT-CAP-1`"
    evidence: "2026-12-12, the lead session's note on the build's hand-back of Story 164.10, which listed such lines for the lead (`DOCTOR-CAP-73`, `MARSHL-CAP-299`, `MARSHL-CAP-303` and `TEST-CAP-4`, a herald and a warden Assumption, on the base); read at the close, these seven lines hold the old folder name. Some name it as history, which a rule keeps; which are which was not decided. A requirement line changes through `bmad-agent-po` with a decision line on the ticket's memlog first. The lead session's decision: the post-fold spec-text pass."
    location: "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md:166"
    severity: low
id: 10
---

<intent-contract>

## Intent

**Problem:** after Story 164.4 every station's Specs sit in the store, but four Specs sit outside it under `docs/governance/`: the Charter, the chain standard (with `CHAIN-STANDARD.md`), flag governance and coverage-gate independence, 30 capabilities in all. Upstream's fold reads neither the dated headings two of them carry nor the Charter's inline `*Intent:*`, drops what it has no field for, and leaves six `sources` paths dead once the folders move.

It counts each Spec's capabilities and refuses a folder the prefix table does not fold; it stages the store and the four folders in a scratch copy and runs Story 164.4's `fold_initiative` on the guild with a preparation hook (the heading and capability lines the fold reads, the sources from the root, and a guard that refuses a Spec when the fold would read fewer capabilities than it holds).

## Boundaries & Constraints

- Upstream's fold and Story 164.4's fold run as shipped; the hunks in 164.4's functions are each one line and listed in the first commit's message.
- No the initiative ticket, memlog, `tickets.toml` or ledger is edited by hand; every move in the store is script output (one commit).
- `AGENTS.md`, `CLAUDE.md`, the invariants card, the session hook and its roster are not changed (scribe Story 44.5, steward Story 165.8).
- `scripts/memlog.py` stays: its callers are named below.

## Acceptance Criteria

The Result below answers each clause of the Then and the And.

## Result


- **Counts retaken:** capabilities Charter 8, chain standard 11, flag governance 7, coverage gates 4 (30). Requirement lines after each Spec's fold, in the order Charter, coverage gates, flag governance, chain standard: 8, 12, 19, 30. Each line reads `- <PREFIX>-CAP-<n>: <intent>. Success: <success>`.
- **trace on the guild:** 30 declared, 30 uncovered, 0 dangling, 0 drift (uncovered until Story 166.4, as the And says). `tickets.py status` on the program exits 0.
- **Map:** 969 rows (939 before), 30 of them the guild's, each with its handle, and its marker where the Spec wrote one.
- **Archive:** each the initiative ticket equals its source byte for byte (`R100`). No `sources` path of the ticket is dead (six, from the root). No folder `docs/governance/spec-*` remains.
- **Refusals, on a clone with the plant committed, `git status --porcelain` empty after each:** a heading `## Capabilities (chosen 2026-09-14)` (refused: the fold would read 0 of the 4 coverage capabilities); a line `- **guild:CAP-3 —` (refused: 6 of the 7 flag capabilities); an uncounted folder `docs/governance/spec-uncounted/` (refused, nothing removed).
- **Reruns:** two runs from the same tree write the same tree (`337491e2c1`), and a rerun on the folded tree changes nothing. The worktree's run wrote that same tree.
- **Fold check:** exit 1 with the one finding it had at the start (`steward trace`, the string `context:` defect of Story 164.3's fix lane); the guild section has no finding.
- **Eleven ids are left as written and listed in the fold record:** five `vocabulary` citations, `its CAP-5` (judgment G08), and in the chain standard a `spec-foundry-regenerate-not-fold` citation and a quoted `CAP-15` whose numbers their Specs do not define.
- **Readers:** none of the owning Stories has landed on this base. Doctor's Story 83.3 holds `capability_ledger.py`, `chain.py`, `one_chain.py` and `chain-sprawl-baseline.json`, and Stories 83.5 and 83.13 hold `status_body_consistency.py` (each Surface names the file); marshal's Story 139.12 holds `cli/challenge.py` and Story 139.2 holds `core/dispatch_reverify.py` (each Surface names the file). Steward Story 165.7 holds `cutover_ledger.py` and the 30 ledger rows; 165.11 holds `runtime_catalog.py`; 165.5 holds the workflow line and the `pixi.toml` task description; 165.8 holds the roster's lines and glob and the hook test. Herald Story 74.1 holds `scripts/docs_roadmap.py`, and scribe Story 44.4 holds `test_spec_not_behind_memlog.py`. The other lanes hold the lines of marshal's, doctor's and scribe's `marshal-policy.toml`. This Story re-pointed its own lines in commit 2. The readers the And does not name are in `deferred:` above. Every reader, by file and line with its owner and what confirms it, is under "The readers of the four folders, by file and owner" below.
  - FTFLAG-CAP-1 and FTFLAG-CAP-2 say "story spec"; the v7 name is the Story's plan or story file. Doctor Story 83.6 changes them.
  - FTFLAG-CAP-6 names `_bmad/custom/bmad-agent-po.toml`; since Story 164.2 that text sits in `bmad-agent-po.toml`. This Story changes it, by the lead.
  - CHNSTN-CAP-3 says `tickets.toml` and "story-spec files"; the v7 names are the initiative's ticket tree and its plans. Doctor Story 83.10 changes it.
  - CHNSTN-CAP-5 says `bmad-agent-po`; the v7 name is `bmad-agent-po`. Doctor Story 83.3 changes it.
  - CHNSTN-CAP-8 says "one `tickets.toml`"; the v7 name is one ticket tree per initiative. Doctor Story 83.2 changes it.
  - CHNSTN-CAP-9 says "ledger key → story spec"; the v7 names are the entry and its plan. Doctor Story 83.2 changes it.
  - The Constraint "Never hand-edit a the initiative ticket" changes in this Story, by the lead.
- **`scripts/memlog.py` stays.** It has callers, and the lead runs it for every memlog line of this wave. Its callers, each with the Story proposed to retire the call:
  - marshal `dispatch_land.py:528`, `cli/challenge.py:76` and `core/dispatch_landing.py` (marshal Story 139.6);
  - steward `estate_reconcile.py:190` (steward Story 165.5);
  - `scripts/memlog_fidelity_check.py:193` (scribe Story 44.4);
  - the roster's `spec_md` denial text (Story 165.8);
  - the `pixi.toml` comment at line 1008 and the live job's path list at line 583 (Story 165.5).
  The Story that removes `memlog.py` comes after these.

### Still red at this Story's end, and who repairs it

Ruling (p), and the And of this Story: the evidence names each other lane still red and the Story named to repair it. Every id below was red at this Story's start too, the same ids: the start and final runs of each half hold the same failing and erroring ids, id for id, and this Story added none. Steward's package half 1 holds 1 red id, steward's live half 1 holds 92 and marshal's first half holds 7 (100 in all). Doctor's package half, steward's package half 2 and live half 2, and marshal's second half are green at the start and at the end (doctor's and marshal's halves were measured on commit 4, steward's on commit 5). A Story is named only where its Surface or Then names the test module, as the last column says; a module that no Surface or Then names has no owner yet, and carries its own `deferred:` entry above.

Test modules are under `src/shared/packages/pyforge-steward/` (steward's halves) or `src/shared/packages/pyforge-marshal/` (marshal's).

| Suite half | Test module | Red ids | Repairing Story | What confirms it |
| --- | --- | --- | --- | --- |
| steward package half 1 | `tests/unit/test_upgrade_native_path_spot_checks.py` | 1 | no owner yet: minted on the execution branch from the wave's deferral queue | The id reads `install-matrix.md` through `src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py:135`. No Surface or Then of Stories 165.1, 165.3 or 165.5 names the module (`deferred:` entry above). |
| steward live half 1 | `tests/meta/test_public_contract.py` | 29 | steward 165.5 | Its Surface names `test_public_contract.py`, `test_cap_citations.py` and `test_oracle_map.py` beside `test_station_tests_trigger_map.py` in steward's `tests/meta/`; its Given says three meta-tests read the initiative ticket, `contract.md` and `oracle-map.md` beside each other in the Spec folder; its When says the meta-tests find the companions where Story 164.4 left them. The 29 ids are 28 setup errors (the contract companion is missing) and 1 `FileNotFoundError` on the initiative ticket. |
| steward live half 1 | `tests/meta/test_cap_citations.py` | 17 | steward 165.5 (the path), then steward 165.13 (the prefixed form) | 165.5's Surface names it (same Given and When). The 17 ids are `FileNotFoundError` on `spec-pyforge-steward/SPEC.md`. 165.13's Surface and Then also name it (steward's `test_cap_citations.py` passes on the prefixed form). |
| steward live half 1 | `tests/meta/test_oracle_map.py` | 15 | steward 165.5 | 165.5's Surface names it (same Given and When). The 15 ids are 9 setup errors on the initiative ticket and 6 on `oracle-map.md`. |
| steward live half 1 | `tests/meta/test_capability_ledger_live.py` | 2 | no owner yet: minted on the execution branch from the wave's deferral queue | Takes its live capabilities from `cutover_ledger.live_caps`, which reads the the initiative ticket files the fold moved. Nearest Story, not named as owner: 165.7, whose Surface names `cutover_ledger.py` and `cutover_ledger_check.py` (the two modules this test imports); neither its Surface nor its Then names this module (`deferred:` entry above). |
| steward live half 1 | `tests/unit/test_sprint_ledger_query.py` | 1 | steward 165.5 | Its Surface names it; its Then says `steward ledger-query` answers done, running and next from the ticket tree. The id asserts that the live tree carries tracked ledgers, and the conversion left none. |
| marshal first half | `tests/unit/test_dispatch_cfe_commit.py` | 7 | marshal 139.21 | Its Surface lists `core/dispatch_cfe_commit.py` and `tests/unit/`; its And names `test_marshal_mirrors_the_kits_cfe_surface` and says between the kit's move and this Story that test "is a named red lane"; its Then says the commit rule fires on a change under `.agents/skills/conda-forge-expert/`, with a case that fails on the old prefix. The 7 ids are that test, 3 classification cases and 3 branch-check cases, all on the `.claude/skills/conda-forge-expert` prefix that the kit's `cfe_surface.py` no longer holds. |

The named Stories cover 72 of the 100 ids (165.5: 65, 139.21: 7). The eight modules with no owner hold the other 28 (1 + 6 + 5 + 5 + 4 + 4 + 2 + 1). Stories 165.5 and 165.11 each end on "both halves of steward's suite pass in `pyforge-steward`", and 165.9 holds the full gates, so those 28 ids need a Story minted from the wave's deferral queue before the first of them can close.

None of the Stories named here has a story file or a plan yet: all are `backlog`.


### The readers of the four folders, by file and owner

Taken on `6eafc6f747` with `git grep -n -E 'governance/spec-|CHAIN-STANDARD'` outside the archives, the Dreams, the store's own records and `docs/governance/spec-*`, plus the lines that name one of the four Spec slugs or glob `docs/governance/*/SPEC.md` (the fixtures that build a folder from its parts). 96 files. None of the owning Stories has landed on this base: each is `backlog`. Basis: S means the owner Story's Surface names the file; A means this Story's And names the file or its lane; P means proposed, with no Surface or Then naming the file (owner unconfirmed). Each entry is `path:lines`, the lines read at `6eafc6f747`.

- The last file is the record of what the conversion and this fold did, and stays; `docs/foundry/capability-id-map.yaml:7316` is the map's prefix table. (14 files.)
- **Doctor Story 83.3 (S):** `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_ledger.py:77`; `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:617,1454`; `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/one_chain.py:3,25,88-94,298,364,756,795,808,1214`; `docs/governance/chain-sprawl-baseline.json:26-28`. (4 files.)
- **Doctor Stories 83.5 and 83.13 (S) for `status_body_consistency.py`, 83.5 (S) for `rekey.py`, 83.2 and 83.10 (S) for `board.py`:** `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/status_body_consistency.py:418,548`; `src/shared/packages/pyforge-doctor/src/pyforge/doctor/rekey.py:11`; `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:197`. (3 files.)
- **Doctor, owner unconfirmed (P; candidate Story 83.3, which rebuilds the sources these exercise; no Surface or Then names these files):** `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/sibling_dreams.py:13`; `src/shared/packages/pyforge-doctor/tests/unit/test_capability_ledger.py:545,563`; `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_dream_chain.py:636,668`; `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_dreams_hygiene.py:715,755`; `src/shared/packages/pyforge-doctor/tests/unit/test_sources_sibling_dreams.py:558`; `src/shared/packages/pyforge-doctor/tests/unit/test_sources_writer_lock.py:96,378`; `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_board.py:31`; `src/shared/packages/pyforge-doctor/tests/unit/test_sources_one_chain_fr_arrows.py:46,80`; `src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_open_questions.py:20,85`; `src/shared/packages/pyforge-doctor/tests/meta/test_coverage_gate_stays_outside_every_station.py:2`; `src/shared/packages/pyforge-doctor/tests/meta/test_flag_gate_stays_outside_every_station.py:1`. (11 files.)
- **Marshal Story 139.12 (S; an earlier proposal of Story 139.19 was wrong, its Surface is the citation check):** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/challenge.py:71,72,82,421`; `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/challenge.py:759`; `src/shared/packages/pyforge-marshal/tests/unit/test_challenge_core.py:189,988,990`; `src/shared/packages/pyforge-marshal/tests/unit/test_challenge_harness.py:124,155`; `src/shared/packages/pyforge-marshal/tests/unit/test_factory_challenge.py:939,1080,1089,1102`. (5 files.)
- **Marshal Story 139.2 (S, for the source only):** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_reverify.py:110`. (1 files.)
- **Marshal, owner unconfirmed (P; candidate Story 139.2, whose Surface lists the directory `tests/unit/` and not this file):** `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_reverify.py:361,1099`. (1 files.)
- **Marshal Story 139.22 (S; its Surface lists each as removed, and names the durations file):** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/chain_regen.py:74`; `src/shared/packages/pyforge-marshal/tests/unit/test_chain_regen.py:497`; `tests/durations/pyforge-marshal.json:4442,4451,6379,6396,7428`. The durations file holds test ids, not a reader; it is regenerated with the suite. (3 files.)
- **Marshal Story 139.14 (S):** `scripts/fleet_scan.py:952`; `tests/scripts/test_fleet_scan_archive.py:3`. (2 files.)
- **Steward Story 165.5 (S; this Story's And also names the workflow line and the `pixi.toml` task descriptions):** `.github/workflows/pyforge-station-tests.yml:411`; `pixi.toml:1393,1696,1700,1704`; `src/shared/packages/pyforge-steward/tests/unit/test_cutover_ledger.py:388-391,403`; `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py:1933`. The code that `test_cutover_ledger.py` exercises, `cutover_ledger.py`, is Story 165.7's. (4 files.)
- **Steward Story 165.7 (S; A):** `src/shared/packages/pyforge-steward/src/pyforge/steward/cutover_ledger.py:9,119`. Also the 30 ledger rows of `docs/foundry/capability-ledger.yaml`, whose `path` lines run from `:6605` to `:6809`. (2 files.)
- **Steward Story 165.8 (S for the roster; A for the hook test):** `docs/governance/guild-roster.json:196,233,595`; `tests/scripts/test_pre_shell_hook.py:1804`. (2 files.)
- **Steward Story 165.11 (S; A):** `src/platform/platformapp/front_door/runtime_catalog.py:62`; `src/platform/tests/test_console_parity_homes.py:239`; `docs/MAP.md:42`. The Surface names the page's hand-written tier rows; line 42 is generated and follows its generator. (3 files.)
- **Steward Story 165.13 (S):** `.claude/memory/README.md:153`; `src/shared/packages/pyforge-steward/tests/meta/test_cap_citations.py:15,44,69,73,393,444,780,797`. Story 165.5's Surface names `test_cap_citations.py` too. (2 files.)
- **Herald Story 74.1 (S; A) and Story 74.3 (S):** `scripts/docs_roadmap.py:16,66`; `src/shared/packages/pyforge-herald/tests/meta/test_roadmap.py:94`; `scripts/deck_facts.py:156,261,688`; `tests/scripts/test_deck_facts.py:332,361`. (4 files.)
- **Scribe Story 44.4 (S; A) for the memlog test, Story 44.11 (S) for the sentinel test, Stories 44.6 and 44.10 (S) for the two docs pages (each page is on the Surface of both):** `src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py:50,285,369,370` (44.4); `src/shared/packages/pyforge-scribe/tests/meta/test_sentinel_intake.py:5` (44.11); `docs/reference/agent-instruction-notes.md:94,327,333` and `docs/reference/agents-md-on-trigger.md:61,138,240,420,481,493` (44.6 and 44.10). (4 files.)
- **Doctor Story 83.12 (S) for the detectors page; the pixi-tasks page is named by four Surfaces (doctor 83.9, 83.11 and 83.14, marshal 139.6), each for its own tasks, and none says which owns these lines:** `docs/how-to/run-and-understand-detectors.md:95`; `docs/how-to/pixi-tasks.md:168,204,206,226`. (2 files.)
- **The stations' own policy files (A, "their lanes'"; marshal's Story 139.8 moves marshal's file, and its Surface names the policy files):** `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/marshal-policy.toml:295,565`; `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/marshal-policy.toml:965,1105`; `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/marshal-policy.toml:204`. (3 files.)
- **Dated versioned copies (P; steward 165.13's list of live files and dated records says which, and the copies stay as written unless it names one live):** `.agents/skills/pyforge-marshal/0.1.0/pyforge-marshal/SKILL.md:115`; `.agents/skills/pyforge-marshal/0.1.1/pyforge-marshal/SKILL.md:117,353`; `.agents/skills/pyforge-marshal/0.1.2/pyforge-marshal/SKILL.md:121,365`; `.agents/skills/pyforge-marshal/0.1.3/pyforge-marshal/SKILL.md:126,374`; `.agents/skills/pyforge-marshal/0.1.4/pyforge-marshal/SKILL.md:131,379`. (5 files.)
- **Prose, comments and fixtures that no Surface names (P; candidate steward Story 165.13, by the categories its Surface lists):** `docs/explanation/one-chain-lock-and-mop.md:3,4,11,21,46,58`; `docs/explanation/the-tier-model-and-data-flow.md:3,19,37`; `docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md:97`; `docs/how-to/driving-a-pyforge-station-backlog.md:3,29`; `docs/how-to/one-chain-station-ops.md:3,11,22,44,62`; `docs/reference/story-spec-flag-block.md:3,14,18,181`; `docs/intake/README.md:25`; `.claude/memory/feedback/historical-prose-keeps-original-names.md:10`; `presentations/pyforge-genesis/README.md:5`; `presentations/pyforge-genesis/project/PyForge Genesis - Infographic Deck.dc.html:109`; `presentations/pyforge-genesis/project/PyForge Genesis Infographic standalone.html:105`; `scripts/coverage_gate.py:19`; `src/shared/packages/pyforge-core/tests/meta/test_coverage_gate_ci_trigger_companion.py:2`; `src/shared/packages/pyforge-core/tests/meta/test_flag_gate_ci_trigger_companion.py:2`; `src/shared/packages/pyforge-warden/tests/meta/test_capability_proof_map.py:5`; `src/shared/packages/pyforge-steward/tests/fixtures/workflows/coverage-gates-matrix.yml:175`. (16 files.)

### Reviews and `done`, 2026-12-12 (the lead session)

Two review rounds, so `review_loop_iteration` is 2. The separate review (reviewer `ac87d46851ee3623d`, lane
`v7-w2-store-c`, `0ff271874f..6eafc6f747`) sent this Story back once, for its text only: F1, the Result did not name each
other lane that is still red and the Story that repairs it (ruling (p)); F2, two false sentences ("36 frontmatter keys
holding 99 dated comment lines" and "the live job's path list at line 580"); and the reader table lived only in the
scratchpad, 25 readers unnamed. One small fix session wrote the still-red table, the corrected counts and the reader
table into this file (`5b886101b7`, this file only). The narrow re-review by the same reviewer passed it.

Measures, as the reviewers took them. First review, the code and the output: the fold on a clone equals `106d87ae5a`; a
rerun says "nothing to fold"; the 30 requirement lines equal the archived blocks word for word, with handles and markers;
trace 30 declared, 30 uncovered, 0 dangling, 0 drift; the map at 969 rows; 52 notes; 15 refusals plant-tested (exit 1, the
tree unchanged); the defect class of Story 164.4 (the string `context:`) does not touch the guild output, whose provenance
is empty; the station fold with the hooks is byte for byte `24df28c0db`; 54 mutants, 30 killed, 24 survivors classified
and none on a Then; the check detected 23 plants and missed 7; the suites id for id equal to the start; `lint-types` 0.
The reds at the head equal the reds at the start (steward package half 1, steward live half 92, marshal's first half 7),
so none is new. Re-review: the still-red table is true for its 100 ids (65 owned by steward Story 165.5 and 7 by marshal
Story 139.21, both confirmed by the archived epics, and 28 ids in 8 modules with no owner); the counts and line 583 are
true; the reader table lists 96 files, and the owners of 21 groups sampled are true.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. F1, F2 and the reader table go into this file through one small fix session, then the narrow re-review. The owners of
   the still-red table come from the converted store's Story Surfaces and Thens; an id no Story's Surface covers is named
   "no owner: minted on the execution branch from the wave's deferral queue" and has a `deferred:` entry (the eight medium
   entries above).
2. G08: the fold stays deterministic; the spec-text pass after the fold qualifies `its CAP-5` as `REGEN-CAP-5`, with a guild
   memlog decision line first (a low entry above).
3. The owners are corrected as the reviewer said: `test_public_contract.py:438` and the two `_bmad-output/*.md` prose files
   to steward Story 165.13. The owner statements for rule texts stay proposals.
4. This Story lands after Story 164.4's fix, in the reviewer's order: the code, the station fold, the hand-written lines,
   the guild fold once, the check, then trace and status. The lead session ran the guild fold on the wave's tree.
5. At this close the scribe bullet of the reader table below is split by file, since two docs pages are on the Surfaces
   of scribe Stories 44.6 and 44.10 and not on 44.11's, and the change log's last sentence points at this table. The six
   check and step gaps, the spec-lint warnings and the initiative lines that still name the old folders are entries above.

Landed on the wave's branch by cherry-pick (map lanes `store-d-a`, `store-d-b` and `store-d-c`): the script step with its
tests and judgments `651bd7c328`, the trigger-map repair of its tests `c8c1e9a4cf`, the hand-written lines `6eff83b9c8`,
and the story files `62648b0c5c` and `7f65321065`. Then the lead session ran the guild fold on the wave's tree, `604a43de16`
(30 capabilities; the four `docs/governance/spec-*` folders removed; 969 map rows), and the repair `99f034b36b` (612
files; a second run changed nothing). Status exit 0 and trace exit 0 for all nine initiatives; the fold, guild fold and
cutover tests 312 passed.

Stays open: twenty-one deferral entries in this file, ten medium (the check's blindness to a wrong prefix; `test_public_contract.py:438`;
eight steward test modules with no owner) and eleven low; steward Stories 165.5, 165.11, 165.13 and 165.8, marshal Stories
139.12, 139.21 and 139.22, doctor Stories 83.2, 83.3, 83.5, 83.10, 83.12 and 83.13, herald Stories 74.1 and 74.3, scribe
Stories 44.4, 44.6, 44.10 and 44.11, as the reader and still-red tables name them; the execution branch's minting of the
eight modules' Story; the post-fold spec-text pass. No operator-run proof is owed.

## Spec Change Log

No Spec text is changed by hand. The rule texts above are listed for `bmad-agent-po`; the files that name the four folders are listed in the Result's reader table ("The readers of the four folders, by file and owner"), and the initiative requirement lines that still name them are an entry above.

2026-12-12, fix after review (text only): the Result gains the still-red table with each lane's repairing Story and the readers table by file and owner; two false counts are corrected (99 frontmatter lines hold a `#`, 85 of them comment-only, 19 dated; the live job's path list is at line 583); the marshal and prefix-prose owners are corrected; nine `deferred:` entries are added and four amended. No code, test, script or other file changed.

- 2026-12-12: sent back by the separate review for its text only; the text fix passed the narrow re-review; the guild fold was run on the wave's tree; closed `done` by the lead session (see "Reviews and `done`" in Result).

</intent-contract>
