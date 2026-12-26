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
surface: ["scripts/bmad_v7_fold_guild.py", "scripts/bmad_v7_fold.py", "scripts/bmad_v7_fold_check.py", "docs/governance/bmad-v7-conversion-judgments.toml", "src/shared/packages/pyforge-steward/tests/unit/test_bmad_v7_fold_guild.py", "src/shared/packages/pyforge-steward/tests/unit/test_bmad_v7_fold.py", ".github/workflows/pyforge-station-tests.yml", "_bmad/custom/bmad-agent-architect.toml", "_bmad/custom/bmad-agent-pm.toml", "_bmad/custom/bmad-agent-po.toml", "_bmad/custom/bmad-build.toml", "_bmad/custom/bmad-build-auto.toml", "_bmad/custom/bmad-tea.toml", "docs/governance/coverage-thresholds.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/marshal-policy.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/marshal-policy.toml", "docs/foundry/capability-id-map.yaml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/", "docs/governance/spec-one-chain-per-station/", "_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/", "_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/", "_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/", "_bmad-output/program-pyforge/migration-v6-v7/fold-v6-v7.md", "_bmad-output/program-pyforge/migration-v6-v7/homes-pyforge-guild.tsv"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - scripts/bmad_v7_fold.py
  - .agents/skills/bmad/scripts/migrate_v6.py
  - _bmad/method/scripts/tickets.py
warnings: []
deferred:
  - summary: the planning freeze check reads the governance Spec folders by a glob that matches nothing after the fold
    evidence: |-
      `scripts/planning_freeze_check.py` judges any change under `":(top,glob)docs/governance/spec-*/**"` (line 115, docstring line 32); its test builds `docs/governance/spec-one-chain/` fixtures (`tests/scripts/test_planning_freeze_check.py` lines 39, 40, 696). The Story's And names no owner. Owner unconfirmed: checked on 2026-12-12 in every initiative's `archive-v6/epics.md`, and no Story's Surface or Then names `scripts/planning_freeze_check.py` or `tests/scripts/test_planning_freeze_check.py` (Story 165.11's Surface lists neither; Story 164.8, which wrote the check, is done). Candidate: steward Story 165.11 (the readers no other Story owned), to confirm when the execution branch mints.
    location: scripts/planning_freeze_check.py:115
    severity: low
  - summary: core's public-contract test reads every governance SPEC.md by path and reads none after the fold
    evidence: |-
      `src/shared/packages/pyforge-core/tests/meta/test_public_contract.py` line 438 globs `docs/governance/*/SPEC.md` beside the v6 `_bmad-output/projects/*/planning-artifacts/specs/*/SPEC.md`; after the conversion and this fold both globs are empty, so its citation check has no defined capability to read. The And names no owner. Proposed: steward Story 165.13, which builds the citation check over the prefixed ids (not 165.5: its Surface names steward's own `tests/meta/test_public_contract.py`, not core's).
    location: src/shared/packages/pyforge-core/tests/meta/test_public_contract.py:438
    severity: medium
  - summary: the tests of the named readers build their own docs/governance/spec-* fixtures
    evidence: |-
      Each goes with the module it tests, in that module's Story: doctor (Story 83.3) `test_capability_ledger.py:545,563`, `test_sources_chain_dream_chain.py:636,668`, `test_sources_writer_lock.py:96,378`, `test_live_sources_board.py:31`, `test_sources_one_chain_fr_arrows.py:46,80`, `test_sources_status_body_open_questions.py:20,85`; marshal `test_challenge_core.py:189,988,990`, `test_challenge_harness.py:124,155` and `test_factory_challenge.py:939,1080,1089,1102` (Story 139.12, whose Surface names the three), `test_chain_regen.py:497` (Story 139.22, whose Surface lists it as removed) and `test_dispatch_reverify.py:361,1099` (owner unconfirmed: Story 139.2's Surface names `core/dispatch_reverify.py` and the directory `tests/unit/`, not this file; the earlier proposal of Story 139.19 was wrong, its Surface is the citation check); steward `test_cutover_ledger.py:385-403` (Story 165.5, whose Surface names the test; the code it exercises, `cutover_ledger.py`, is Story 165.7's) and `tests/meta/test_cap_citations.py:69,73` (Story 165.13, whose Surface names it); herald `test_roadmap.py:94` (Story 74.1); platform `src/platform/tests/test_console_parity_homes.py:239` (Story 165.11, whose Surface names it). Fixtures that build their own tree stay green; the live readers among them (`test_live_sources_board.py`, `test_cap_citations.py`) read nothing after the fold.
    location: src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_board.py:31
    severity: low
  - summary: prose, comments and records name the four folders or the chain standard's old path
    evidence: |-
      Docs pages `docs/explanation/one-chain-lock-and-mop.md`, `docs/explanation/the-tier-model-and-data-flow.md`, `docs/how-to/one-chain-station-ops.md`, `docs/how-to/pixi-tasks.md`, `docs/how-to/driving-a-pyforge-station-backlog.md`, `docs/how-to/run-and-understand-detectors.md:95`, `docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md:97`, `docs/reference/agent-instruction-notes.md`, `docs/reference/agents-md-on-trigger.md`, `docs/reference/story-spec-flag-block.md`, `docs/intake/README.md:25`; team memory `.claude/memory/README.md:153` and `.claude/memory/feedback/historical-prose-keeps-original-names.md:10`; comments in `scripts/coverage_gate.py:19`, doctor `sources/board.py:197`, four core and doctor meta-test docstrings and steward's fixture `tests/fixtures/workflows/coverage-gates-matrix.yml:175`; the decks under `presentations/pyforge-genesis/`; the versioned copies `.agents/skills/pyforge-marshal/0.1.0` to `0.1.4`. Proposed: steward Story 165.13 (its Surface holds source comments, docstrings, these docs pages and team memory, and its list of live and dated records). `_bmad-output/EXEMPLAR-STANDARD.md:105,160-164` and `_bmad-output/PROJECTS.md:64`: steward Story 165.13, by the lead's decision on the review of 2026-12-12 (no Surface names `EXEMPLAR-STANDARD.md`; for `PROJECTS.md`, Story 164.3's Surface names it only where its text names a path the conversion moved (the v6 store's) and Story 139.17 holds it byte-identical; Story 165.8's Surface lists neither). `docs/MAP.md:42` is generated. Full table: the Result's "The readers of the four folders, by file and owner".
    location: docs/explanation/one-chain-lock-and-mop.md:3
    severity: low
  - summary: the fold's --check exits 2, because it calls the check without the --before the check requires
    evidence: |-
      `scripts/bmad_v7_fold.py` line 1096 calls `bmad_v7_fold_check.main(["--root", root, ...])`; `scripts/bmad_v7_fold_check.py` line 361 declares `--before` required, so `python scripts/bmad_v7_fold.py --root . --check` stops at argparse with exit 2 (run on a scratch clone, 2026-12-12). Story 164.4's code, in its review then; this Story changed neither line. Read at the close on the wave's branch: Story 164.4's fix lane closed it in the code, since `--check` without `--before` is now refused with a usage message at `scripts/bmad_v7_fold.py:1593` and `--check` passes `--before` on at `:1599`; the entry is left for the lead session to close.
    location: scripts/bmad_v7_fold.py:1593
    severity: low
  - summary: steward's live job does not check out the store the fold tests read after the fold
    evidence: |-
      The sparse path list of the steward live job in `.github/workflows/pyforge-station-tests.yml` (lines 540 to 600) holds `docs/governance` and the v6 `_bmad-output/projects/*/planning-artifacts/*` and no `_bmad-output/program-pyforge` path; after the fold `test_bmad_v7_fold_guild.py` reads the four `SPEC.md` files from the guild's archive there. The workflow's lines are Story 165.5's by the And; Story 164.3 deferred the trigger half of the same gap.
    location: .github/workflows/pyforge-station-tests.yml:557
    severity: low
  - summary: the guild ticket leaves `its CAP-5` bare where it means `REGEN-CAP-5`
    evidence: |-
      `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md` line 63 (CHNSTN-CAP-7) reads "`spec-foundry-regenerate-not-fold`'s memlog names the eight folded station Specs ... (its CAP-5, ...)". `its` is that Spec, whose prefix in `docs/foundry/capability-id-map.yaml` is `REGEN`, so the id is `REGEN-CAP-5`. Judgment G08 (`docs/governance/bmad-v7-conversion-judgments.toml:380`) leaves it as written because the fold is deterministic and reads no Spec from the word `its`; the fold record lists it among the eleven. Proposed: the lead's spec-text pass after the fold qualifies it as `REGEN-CAP-5`, with a decision line on the guild `.memlog.md` first (a requirement-line change goes through `bmad-agent-po`).
    location: _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md:63
    severity: low
  - summary: steward's `test_upgrade_native_path_spot_checks.py` reads the install matrix at its v6 path, and no Story is named to repair it
    evidence: |-
      `tests/unit/test_upgrade_native_path_spot_checks.py::test_catalog_argv_cited_in_tracked_install_matrix` (steward package half 1, 1 id) fails with `missing tracked matrix`: `_INSTALL_MATRIX_REL` (`src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py:135`) names `_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/install-matrix.md`, which the conversion moved. Red at this Story's start too, the same id. No Surface or Then names the module: Story 165.1's Surface names `upgrade.py` and four other `test_upgrade_*` modules and its When does not re-point the matrix path; Story 165.3's Surface names the matrix companion, not this test. No owner yet: minted on the execution branch from the wave's deferral queue.
    location: src/shared/packages/pyforge-steward/tests/unit/test_upgrade_native_path_spot_checks.py:217
    severity: medium
  - summary: steward's `test_fresh_clone_class_path.py` reads the install-class playbook and matrix at their v6 path, and no Story is named to repair it
    evidence: |-
      `tests/unit/test_fresh_clone_class_path.py` (steward live half, 6 ids: `FileNotFoundError` on `spec-pyforge-steward/install-class-playbook.md`, and the `provision --prove-class-path` exit-code assertions that follow from the missing playbook and matrix) builds the v6 path at lines 37, 45, 139, 192 and 198. Red at this Story's start too, the same ids. No Surface or Then names the module; Story 165.3's Surface names the companions `install-class-playbook.md` and `install-matrix.md` (their content on v7), not this test or the path it reads them at. No owner yet: minted on the execution branch from the wave's deferral queue.
    location: src/shared/packages/pyforge-steward/tests/unit/test_fresh_clone_class_path.py:37
    severity: medium
  - summary: steward's `test_provision_install_class_playbook.py` reads the install-class playbook at its v6 path, and no Story is named to repair it
    evidence: |-
      `tests/unit/test_provision_install_class_playbook.py` (steward live half, 1 id: `missing class-keyed playbook`) builds `_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/install-class-playbook.md` at line 64. Red at this Story's start too, the same id. No Surface or Then names the module (Story 165.3's Surface names the playbook companion, not this test). No owner yet: minted on the execution branch from the wave's deferral queue.
    location: src/shared/packages/pyforge-steward/tests/unit/test_provision_install_class_playbook.py:64
    severity: medium
  - summary: steward's `test_release_cadence_runbook.py` reads `release-cadence.md` at its v6 path, and no Story is named to repair it
    evidence: |-
      `tests/meta/test_release_cadence_runbook.py` (steward live half, 5 ids, all `FileNotFoundError` on `spec-pyforge-steward/release-cadence.md`) names the v6 path at line 33. Red at this Story's start too, the same ids. No Story of Epics 164, 165 or 166 names `release-cadence.md` or the module in a Surface or Then. No owner yet: minted on the execution branch from the wave's deferral queue.
    location: src/shared/packages/pyforge-steward/tests/meta/test_release_cadence_runbook.py:33
    severity: medium
  - summary: steward's `test_adoption_register.py` reads `adoption-register.md` at its v6 path, and no open Story is named to repair it
    evidence: |-
      `tests/meta/test_adoption_register.py` (steward live half, 5 ids, all `FileNotFoundError` on `spec-pyforge-steward/adoption-register.md`) names the v6 path at line 61. Red at this Story's start too, the same ids. Story 164.6's Surface names the module and the register "where Story 164.4 leaves it", but 164.6 is `done` (wave 1) and these ids still read the v6 path; no open Story's Surface or Then names the module. No owner yet: minted on the execution branch from the wave's deferral queue.
    location: src/shared/packages/pyforge-steward/tests/meta/test_adoption_register.py:61
    severity: medium
  - summary: steward's `test_story_52_1_consume_sidecar.py` reads the adoption register and `SPEC.md` at their v6 path, and no Story is named to repair it
    evidence: |-
      `tests/unit/test_story_52_1_consume_sidecar.py` (steward live half, 4 ids: 3 on `spec-pyforge-steward/adoption-register.md`, 1 on `spec-pyforge-steward/SPEC.md`) names the v6 paths at lines 22 and 78. Red at this Story's start too, the same ids. No Story of Epics 164, 165 or 166 names the module in a Surface or Then. No owner yet: minted on the execution branch from the wave's deferral queue.
    location: src/shared/packages/pyforge-steward/tests/unit/test_story_52_1_consume_sidecar.py:22
    severity: medium
  - summary: steward's `test_cutover_case_list.py` reads `case-list.md` and `launch-slice.md` at their v6 path, and no Story is named to repair it
    evidence: |-
      `tests/meta/test_cutover_case_list.py` (steward live half, 4 ids: 3 on `spec-foundry-regenerate-not-fold/case-list.md`, 1 on `spec-python-foundry-cutover/launch-slice.md`) builds the v6 folder at line 36. Red at this Story's start too, the same ids. No Story of Epics 164, 165 or 166 names the module or either file in a Surface or Then (Story 165.5 owns the trigger map's own `case-list.md` id, a different test). No owner yet: minted on the execution branch from the wave's deferral queue.
    location: src/shared/packages/pyforge-steward/tests/meta/test_cutover_case_list.py:36
    severity: medium
  - summary: steward's `test_capability_ledger_live.py` finds no live capability on the converted tree, and no Story names the module
    evidence: |-
      `tests/meta/test_capability_ledger_live.py` (steward live half, 2 ids: every ledger row reads as an orphan, `no live Spec holds this capability`) takes its live capabilities from `cutover_ledger.live_caps`, which reads the Specs' `SPEC.md` files that the fold moved. Red at this Story's start too, the same ids. Nearest Story, not named as owner: Story 165.7, whose Surface names `cutover_ledger.py` and `cutover_ledger_check.py` (the two modules this test imports) and whose Then holds the ledger's rows equal to the map's; neither its Surface nor its Then names this module. No owner yet: minted on the execution branch from the wave's deferral queue (to confirm against 165.7 when it is minted).
    location: src/shared/packages/pyforge-steward/tests/meta/test_capability_ledger_live.py:122
    severity: medium
  - summary: "the fold check cannot see a wrong prefix on a repaired bare citation: a repaired citation that names the wrong Spec's prefix reads as a plain change to it"
    evidence: "2026-12-12, the separate review of Story 164.10 (it gave `scripts/bmad_v7_fold_check.py:95-117` on the lane; owner: Story 164.4's check, or steward Story 165.13). Read at the close on the wave's branch: the check script was changed by Story 164.4's fix (judgment D12; `bare_readings` at `:196` reads each bare id the fold changed against the reading its file permits, and the Story 164.4 re-review's planted wrong readings were caught); whether that covers a repaired citation of the repair step was not measured at the close."
    location: "scripts/bmad_v7_fold_check.py:196"
    severity: medium
  - summary: "six other gaps of the guild step's check go unseen by its planted cases (the review's count; 23 plants detected, 7 not)"
    evidence: "2026-12-12, the separate review of Story 164.10 (it gave `scripts/bmad_v7_fold_guild.py:629-760` on the lane; read at the close, `check` starts at `:628`). No owner was named."
    location: "scripts/bmad_v7_fold_guild.py:628"
    severity: low
  - summary: "three more gaps of the guild step: it does not refuse a run of the guild fold before the station fold (the fold record then loses the guild section), a read-only subfolder ends in a PermissionError traceback, and the refusals M06, M07, M24 and M27 have no test"
    evidence: "2026-12-12, the separate review of Story 164.10 (it named no lines; `run` at `:522` is the step's entry). No owner was named."
    location: "scripts/bmad_v7_fold_guild.py:522"
    severity: low
  - summary: "`apply` of the guild step writes the store's files one by one, so a failure in the middle leaves a half-written tree"
    evidence: "2026-12-12, the separate review of Story 164.10 (it gave `scripts/bmad_v7_fold_guild.py:489-502` on the lane; read at the close, `apply` is at `:490`). The refusals leave the tree clean; this is a failure after them. No owner was named."
    location: "scripts/bmad_v7_fold_guild.py:490"
    severity: low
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

**Approach:** `scripts/bmad_v7_fold_guild.py`, called as `python scripts/bmad_v7_fold.py --root . --station guild` after the station fold. It counts each Spec's capabilities and refuses a folder the prefix table does not fold; it stages the store and the four folders in a scratch copy and runs Story 164.4's `fold_initiative` on the guild with a preparation hook (the heading and capability lines the fold reads, the sources from the root, and a guard that refuses a Spec when the fold would read fewer capabilities than it holds). The repair writes the prefixed ids `GLDCHR`, `GATCOV`, `FTFLAG` and `CHNSTN`; a carry step appends what the fold drops to the guild memlog, word for word; a verify step checks the result before anything is written; then the four folders go. `scripts/bmad_v7_fold_check.py` checks the guild against the archive copies.

## Boundaries & Constraints

- Upstream's fold and Story 164.4's fold run as shipped; the hunks in 164.4's functions are each one line and listed in the first commit's message.
- `scripts/bmad_v7_convert.py` and `scripts/bmad_v7_verify.py` are not changed.
- No `SPEC.md`, memlog, `tickets.toml` or ledger is edited by hand; every move in the store is script output (one commit).
- `AGENTS.md`, `CLAUDE.md`, the invariants card, the session hook and its roster are not changed (scribe Story 44.5, steward Story 165.8).
- `scripts/memlog.py` stays: its callers are named below.

## Acceptance Criteria

The criteria are the Story's Given, When, Then and And in `archive-v6/epics.md` (`### Story 164.10:`, line 11851), not restated here. The Result below answers each clause of the Then and the And.

## Result

Built on `v7-w2-store-c` from `0ff271874f`, in four commits: (1) the guild step, the check, the judgments G01 to G13, the fixture tests and the live job's path line; (2) the `_bmad/custom/`, `coverage-thresholds.toml` and steward and atlas `marshal-policy.toml` lines; (3) the fold's output only, from `python scripts/bmad_v7_fold.py --root . --station guild`; (4) this file.

- **Counts retaken:** capabilities Charter 8, chain standard 11, flag governance 7, coverage gates 4 (30). Requirement lines after each Spec's fold, in the order Charter, coverage gates, flag governance, chain standard: 8, 12, 19, 30. Each line reads `- <PREFIX>-CAP-<n>: <intent>. Success: <success>`.
- **trace on the guild:** 30 declared, 30 uncovered, 0 dangling, 0 drift (uncovered until Story 166.4, as the And says). `tickets.py status` on the program exits 0.
- **Map:** 969 rows (939 before), 30 of them the guild's, each with its handle, and its marker where the Spec wrote one.
- **Carried, held by count against the archive copies:** 30 handles, 4 titles, 4 texts before the first section, 36 frontmatter keys and the 99 frontmatter lines that hold a `#` (85 comment-only lines and 14 key lines with a trailing comment; 19 of the 99 carry a date; recounted on 2026-12-12 from the four archive copies under `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/archive-v6/specs/`), 2 dated capability headings and 6 sections (`Operator rulings (2026-09-28)`, `What the investigation CLEARED …`, `Who does the work` twice, `Open Questions` twice): 52 memlog notes.
- **Archive:** each `SPEC.md` equals its source byte for byte (`R100`). No `sources` path of the ticket is dead (six, from the root). No folder `docs/governance/spec-*` remains.
- **Refusals, on a clone with the plant committed, `git status --porcelain` empty after each:** a heading `## Capabilities (chosen 2026-09-14)` (refused: the fold would read 0 of the 4 coverage capabilities); a line `- **guild:CAP-3 —` (refused: 6 of the 7 flag capabilities); an uncounted folder `docs/governance/spec-uncounted/` (refused, nothing removed).
- **Reruns:** two runs from the same tree write the same tree (`337491e2c1`), and a rerun on the folded tree changes nothing. The worktree's run wrote that same tree.
- **Fold check:** exit 1 with the one finding it had at the start (`steward trace`, the string `context:` defect of Story 164.3's fix lane); the guild section has no finding.
- **Eleven ids are left as written and listed in the fold record:** five `vocabulary` citations, `its CAP-5` (judgment G08), and in the chain standard a `spec-foundry-regenerate-not-fold` citation and a quoted `CAP-15` whose numbers their Specs do not define.
- **Readers:** none of the owning Stories has landed on this base. Doctor's Story 83.3 holds `capability_ledger.py`, `chain.py`, `one_chain.py` and `chain-sprawl-baseline.json`, and Stories 83.5 and 83.13 hold `status_body_consistency.py` (each Surface names the file); marshal's Story 139.12 holds `cli/challenge.py` and Story 139.2 holds `core/dispatch_reverify.py` (each Surface names the file). Steward Story 165.7 holds `cutover_ledger.py` and the 30 ledger rows; 165.11 holds `runtime_catalog.py`; 165.5 holds the workflow line and the `pixi.toml` task description; 165.8 holds the roster's lines and glob and the hook test. Herald Story 74.1 holds `scripts/docs_roadmap.py`, and scribe Story 44.4 holds `test_spec_not_behind_memlog.py`. The other lanes hold the lines of marshal's, doctor's and scribe's `marshal-policy.toml`. This Story re-pointed its own lines in commit 2. The readers the And does not name are in `deferred:` above. Every reader, by file and line with its owner and what confirms it, is under "The readers of the four folders, by file and owner" below.
- **Rule texts that name a v6 artifact.** Each changes through `bmad-agent-po`, with its decision recorded first in the guild `.memlog.md`:
  - FTFLAG-CAP-1 and FTFLAG-CAP-2 say "story spec"; the v7 name is the Story's plan or story file. Doctor Story 83.6 changes them.
  - FTFLAG-CAP-6 names `_bmad/custom/bmad-spec.toml`; since Story 164.2 that text sits in `bmad-agent-po.toml`. This Story changes it, by the lead.
  - CHNSTN-CAP-3 says `epics.md` and "story-spec files"; the v7 names are the initiative's ticket tree and its plans. Doctor Story 83.10 changes it.
  - CHNSTN-CAP-5 says `bmad-spec`; the v7 name is `bmad-agent-po`. Doctor Story 83.3 changes it.
  - CHNSTN-CAP-8 says "one `epics.md`"; the v7 name is one ticket tree per initiative. Doctor Story 83.2 changes it.
  - CHNSTN-CAP-9 says "ledger key → story spec"; the v7 names are the entry and its plan. Doctor Story 83.2 changes it.
  - The Constraint "Never hand-edit a `SPEC.md`" changes in this Story, by the lead.
- **`scripts/memlog.py` stays.** It has callers, and the lead runs it for every memlog line of this wave. Its callers, each with the Story proposed to retire the call:
  - marshal `dispatch_land.py:528`, `cli/challenge.py:76` and `core/dispatch_landing.py` (marshal Story 139.6);
  - steward `estate_reconcile.py:190` (steward Story 165.5);
  - `scripts/memlog_fidelity_check.py:193` (scribe Story 44.4);
  - the roster's `spec_md` denial text (Story 165.8);
  - the `pixi.toml` comment at line 1008 and the live job's path list at line 583 (Story 165.5).
  The Story that removes `memlog.py` comes after these.

### Still red at this Story's end, and who repairs it

Ruling (p), and the And of this Story: the evidence names each other lane still red and the Story named to repair it. Every id below was red at this Story's start too, the same ids: the start and final runs of each half hold the same failing and erroring ids, id for id, and this Story added none. Steward's package half 1 holds 1 red id, steward's live half 1 holds 92 and marshal's first half holds 7 (100 in all). Doctor's package half, steward's package half 2 and live half 2, and marshal's second half are green at the start and at the end (doctor's and marshal's halves were measured on commit 4, steward's on commit 5). Each red id reads a path of the v6 store (`_bmad-output/projects/pyforge-steward/planning-artifacts/specs/...`) or the `.claude/skills/` prefix, both of which moved before this Story. A Story is named only where its Surface or Then names the test module, as the last column says; a module that no Surface or Then names has no owner yet, and carries its own `deferred:` entry above.

Test modules are under `src/shared/packages/pyforge-steward/` (steward's halves) or `src/shared/packages/pyforge-marshal/` (marshal's).

| Suite half | Test module | Red ids | Repairing Story | What confirms it |
| --- | --- | --- | --- | --- |
| steward package half 1 | `tests/unit/test_upgrade_native_path_spot_checks.py` | 1 | no owner yet: minted on the execution branch from the wave's deferral queue | The id reads `install-matrix.md` through `src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py:135`. No Surface or Then of Stories 165.1, 165.3 or 165.5 names the module (`deferred:` entry above). |
| steward live half 1 | `tests/meta/test_public_contract.py` | 29 | steward 165.5 | Its Surface names `test_public_contract.py`, `test_cap_citations.py` and `test_oracle_map.py` beside `test_station_tests_trigger_map.py` in steward's `tests/meta/`; its Given says three meta-tests read `SPEC.md`, `contract.md` and `oracle-map.md` beside each other in the Spec folder; its When says the meta-tests find the companions where Story 164.4 left them. The 29 ids are 28 setup errors (the contract companion is missing) and 1 `FileNotFoundError` on `SPEC.md`. |
| steward live half 1 | `tests/meta/test_cap_citations.py` | 17 | steward 165.5 (the path), then steward 165.13 (the prefixed form) | 165.5's Surface names it (same Given and When). The 17 ids are `FileNotFoundError` on `spec-pyforge-steward/SPEC.md`. 165.13's Surface and Then also name it (steward's `test_cap_citations.py` passes on the prefixed form). |
| steward live half 1 | `tests/meta/test_oracle_map.py` | 15 | steward 165.5 | 165.5's Surface names it (same Given and When). The 15 ids are 9 setup errors on `SPEC.md` and 6 on `oracle-map.md`. |
| steward live half 1 | `tests/unit/test_fresh_clone_class_path.py` | 6 | no owner yet: minted on the execution branch from the wave's deferral queue | Reads `install-class-playbook.md` and `install-matrix.md` at the v6 path. Story 165.3's Surface names those two companions (their content), not this test (`deferred:` entry above). |
| steward live half 1 | `tests/meta/test_release_cadence_runbook.py` | 5 | no owner yet: minted on the execution branch from the wave's deferral queue | Reads `release-cadence.md` at the v6 path. No Story of Epics 164, 165 or 166 names it (`deferred:` entry above). |
| steward live half 1 | `tests/meta/test_adoption_register.py` | 5 | no owner yet: minted on the execution branch from the wave's deferral queue | Reads `adoption-register.md` at the v6 path. Story 164.6's Surface names it, but 164.6 is `done` and the ids still read the v6 path (`deferred:` entry above). |
| steward live half 1 | `tests/unit/test_story_52_1_consume_sidecar.py` | 4 | no owner yet: minted on the execution branch from the wave's deferral queue | Reads `adoption-register.md` (3 ids) and `SPEC.md` (1 id) at the v6 path. No Story of Epics 164, 165 or 166 names it (`deferred:` entry above). |
| steward live half 1 | `tests/meta/test_cutover_case_list.py` | 4 | no owner yet: minted on the execution branch from the wave's deferral queue | Reads `case-list.md` (3 ids) and `launch-slice.md` (1 id) at the v6 path. No Story of Epics 164, 165 or 166 names it (`deferred:` entry above). |
| steward live half 1 | `tests/meta/test_station_tests_trigger_map.py` | 3 | steward 165.5 | Its Surface names the file and `pyforge-station-tests.yml`; its When says the workflow's filters and the trigger map name the program tree; its Then says the test fails when a planning path of the program tree triggers no station job. The 3 ids are a core test's `measure-catalog.md` and herald's `case-list.md` declared at v6 paths, and the premise that `marshal_live` reads `_bmad-output/projects/*/planning-artifacts`. Story 164.11's Surface names the file too, for the `.claude/skills` filters only. |
| steward live half 1 | `tests/meta/test_capability_ledger_live.py` | 2 | no owner yet: minted on the execution branch from the wave's deferral queue | Takes its live capabilities from `cutover_ledger.live_caps`, which reads the `SPEC.md` files the fold moved. Nearest Story, not named as owner: 165.7, whose Surface names `cutover_ledger.py` and `cutover_ledger_check.py` (the two modules this test imports); neither its Surface nor its Then names this module (`deferred:` entry above). |
| steward live half 1 | `tests/unit/test_sprint_ledger_query.py` | 1 | steward 165.5 | Its Surface names it; its Then says `steward ledger-query` answers done, running and next from the ticket tree. The id asserts that the live tree carries tracked ledgers, and the conversion left none. |
| steward live half 1 | `tests/unit/test_provision_install_class_playbook.py` | 1 | no owner yet: minted on the execution branch from the wave's deferral queue | Reads `install-class-playbook.md` at the v6 path. Story 165.3's Surface names the playbook, not this test (`deferred:` entry above). |
| marshal first half | `tests/unit/test_dispatch_cfe_commit.py` | 7 | marshal 139.21 | Its Surface lists `core/dispatch_cfe_commit.py` and `tests/unit/`; its And names `test_marshal_mirrors_the_kits_cfe_surface` and says between the kit's move and this Story that test "is a named red lane"; its Then says the commit rule fires on a change under `.agents/skills/conda-forge-expert/`, with a case that fails on the old prefix. The 7 ids are that test, 3 classification cases and 3 branch-check cases, all on the `.claude/skills/conda-forge-expert` prefix that the kit's `cfe_surface.py` no longer holds. |

The named Stories cover 72 of the 100 ids (165.5: 65, 139.21: 7). The eight modules with no owner hold the other 28 (1 + 6 + 5 + 5 + 4 + 4 + 2 + 1). Stories 165.5 and 165.11 each end on "both halves of steward's suite pass in `pyforge-steward`", and 165.9 holds the full gates, so those 28 ids need a Story minted from the wave's deferral queue before the first of them can close.

None of the Stories named here has a story file or a plan yet: all are `backlog`. Each is an entry in its epic's `tickets.toml`, and its text (Surface, Given, When, Then, And) is in its initiative's `archive-v6/epics.md`:

- steward 165.5 (line 12005), 165.7 (line 12035) and 165.13 (line 12125): `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md`; entries `v6_key = "165-5-steward-s-own-duties-read-the-ticket-tree"`, `"165-7-…"` and `"165-13-…"` in `…/initiative-pyforge-steward/tickets/epic-what-moves-bmad-and-what-reads-the-store-read-v7/tickets/tickets.toml`.
- marshal 139.21 (line 13105): `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md`; entry `v6_key = "139-21-marshal-s-skill-projection-takes-agents-skills-as-the-real-tree"` in `…/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/tickets.toml`.

### The readers of the four folders, by file and owner

Taken on `6eafc6f747` with `git grep -n -E 'governance/spec-|CHAIN-STANDARD'` outside the archives, the Dreams, the store's own records and `docs/governance/spec-*`, plus the lines that name one of the four Spec slugs or glob `docs/governance/*/SPEC.md` (the fixtures that build a folder from its parts). 96 files. None of the owning Stories has landed on this base: each is `backlog`. Basis: S means the owner Story's Surface names the file; A means this Story's And names the file or its lane; P means proposed, with no Surface or Then naming the file (owner unconfirmed). Each entry is `path:lines`, the lines read at `6eafc6f747`.

- **This Story, done in commits 1 and 2 (not pending; basis A, "this Story takes the rest"):** `_bmad/custom/bmad-agent-architect.toml:13`; `_bmad/custom/bmad-agent-pm.toml:19`; `_bmad/custom/bmad-agent-po.toml:13,14`; `_bmad/custom/bmad-build-auto.toml:34`; `_bmad/custom/bmad-build.toml:19,39,75`; `_bmad/custom/bmad-tea.toml:10`; `docs/governance/coverage-thresholds.toml:4`; `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/marshal-policy.toml:1518,1567,1568`; `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/marshal-policy.toml:462`; `docs/foundry/capability-id-map.yaml:7316`; `scripts/bmad_v7_fold_guild.py:10,26,69`; `src/shared/packages/pyforge-steward/tests/unit/test_bmad_v7_fold_guild.py:205,287,392,402,430,442,455,460`; `src/shared/packages/pyforge-steward/tests/unit/test_bmad_v7_fold.py:208`; `docs/governance/bmad-v7-conversion-judgments.toml:226,369`. The last file is the record of what the conversion and this fold did, and stays; `docs/foundry/capability-id-map.yaml:7316` is the map's prefix table. (14 files.)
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
- **Steward Story 165.13, by the lead's decision on the review of 2026-12-12 (no Surface names core's `test_public_contract.py` or `EXEMPLAR-STANDARD.md`; for `PROJECTS.md`, Story 164.3's Surface names it only where its text names a path the conversion moved (the v6 store's) and Story 139.17 holds it byte-identical; Story 165.8's Surface lists neither prose file):** `src/shared/packages/pyforge-core/tests/meta/test_public_contract.py:64,438,704`; `_bmad-output/EXEMPLAR-STANDARD.md:105,160,162,164`; `_bmad-output/PROJECTS.md:64`. (3 files.)
- **Herald Story 74.1 (S; A) and Story 74.3 (S):** `scripts/docs_roadmap.py:16,66`; `src/shared/packages/pyforge-herald/tests/meta/test_roadmap.py:94`; `scripts/deck_facts.py:156,261,688`; `tests/scripts/test_deck_facts.py:332,361`. (4 files.)
- **Scribe Story 44.4 (S; A) for the memlog test, Story 44.11 (S) for the sentinel test, Stories 44.6 and 44.10 (S) for the two docs pages (each page is on the Surface of both):** `src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py:50,285,369,370` (44.4); `src/shared/packages/pyforge-scribe/tests/meta/test_sentinel_intake.py:5` (44.11); `docs/reference/agent-instruction-notes.md:94,327,333` and `docs/reference/agents-md-on-trigger.md:61,138,240,420,481,493` (44.6 and 44.10). (4 files.)
- **Doctor Story 83.12 (S) for the detectors page; the pixi-tasks page is named by four Surfaces (doctor 83.9, 83.11 and 83.14, marshal 139.6), each for its own tasks, and none says which owns these lines:** `docs/how-to/run-and-understand-detectors.md:95`; `docs/how-to/pixi-tasks.md:168,204,206,226`. (2 files.)
- **The stations' own policy files (A, "their lanes'"; marshal's Story 139.8 moves marshal's file, and its Surface names the policy files):** `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/marshal-policy.toml:295,565`; `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/marshal-policy.toml:965,1105`; `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/marshal-policy.toml:204`. (3 files.)
- **Dated versioned copies (P; steward 165.13's list of live files and dated records says which, and the copies stay as written unless it names one live):** `.agents/skills/pyforge-marshal/0.1.0/pyforge-marshal/SKILL.md:115`; `.agents/skills/pyforge-marshal/0.1.1/pyforge-marshal/SKILL.md:117,353`; `.agents/skills/pyforge-marshal/0.1.2/pyforge-marshal/SKILL.md:121,365`; `.agents/skills/pyforge-marshal/0.1.3/pyforge-marshal/SKILL.md:126,374`; `.agents/skills/pyforge-marshal/0.1.4/pyforge-marshal/SKILL.md:131,379`. (5 files.)
- **Prose, comments and fixtures that no Surface names (P; candidate steward Story 165.13, by the categories its Surface lists):** `docs/explanation/one-chain-lock-and-mop.md:3,4,11,21,46,58`; `docs/explanation/the-tier-model-and-data-flow.md:3,19,37`; `docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md:97`; `docs/how-to/driving-a-pyforge-station-backlog.md:3,29`; `docs/how-to/one-chain-station-ops.md:3,11,22,44,62`; `docs/reference/story-spec-flag-block.md:3,14,18,181`; `docs/intake/README.md:25`; `.claude/memory/feedback/historical-prose-keeps-original-names.md:10`; `presentations/pyforge-genesis/README.md:5`; `presentations/pyforge-genesis/project/PyForge Genesis - Infographic Deck.dc.html:109`; `presentations/pyforge-genesis/project/PyForge Genesis Infographic standalone.html:105`; `scripts/coverage_gate.py:19`; `src/shared/packages/pyforge-core/tests/meta/test_coverage_gate_ci_trigger_companion.py:2`; `src/shared/packages/pyforge-core/tests/meta/test_flag_gate_ci_trigger_companion.py:2`; `src/shared/packages/pyforge-warden/tests/meta/test_capability_proof_map.py:5`; `src/shared/packages/pyforge-steward/tests/fixtures/workflows/coverage-gates-matrix.yml:175`. (16 files.)
- **Owner unconfirmed (no Story's Surface or Then names either file; checked on 2026-12-12 in every initiative's `archive-v6/epics.md`; candidate steward Story 165.11, whose Surface lists neither):** `scripts/planning_freeze_check.py:32,115`; `tests/scripts/test_planning_freeze_check.py:39,40,696`. (2 files.)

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
