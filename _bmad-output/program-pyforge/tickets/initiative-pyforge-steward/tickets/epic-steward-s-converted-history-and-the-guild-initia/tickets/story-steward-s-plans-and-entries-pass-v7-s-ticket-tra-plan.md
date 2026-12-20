---
title: "steward's plans and entries pass v7's ticket trace"
type: chore
ticket: 2
status: done
created: '2026-12-19'
story: 166-2-steward-s-plans-and-entries-pass-v7-s-ticket-trace
spec: spec-pyforge-steward
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-s-converted-history-and-the-guild-initia/epic-steward-s-converted-history-and-the-guild-initia.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - _bmad/method/scripts/tickets.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py
  - docs/dreams/pyforge-steward.md
---

# Plan: steward's plans and entries pass v7's ticket trace (Story 166.2, STEWRD-CAP-194, STEWRD-CAP-195 and STEWRD-CAP-200)

## Intent

**Problem:** the conversion of 2026-12 left steward's initiative with 401 gaps in `tickets.py trace` and doctor's `ticket-trace` source
(counted 2026-12-19 at `1e16303b39`): 113 requirement ids no epic covers, 20 ids an epic declares that no entry covers, 71 ids a plan does not
name though its ticket covers them, 184 entry waits into an epic its own epic does not declare, and 13 epic waits on an epic later in build order.
The cause is the conversion's: it wrote each entry's `covers` from the v6 Story's own `**FR/AD:**` field only where one Spec named a requirement
id of the new store, and left the waits of entries as `after` lists without an epic-level declaration.

**Approach:** the session path of operator ruling 2026-12-18 (dg), on lane branch `v7c-steward`, with rulings (dj), (dq) and (dr) of the same day
and Story 166.1's finished initiative ticket (its requirement lines are not touched here).

- **Covers (113 uncovered ids, 20 epic-uncovered ids).** An archived Story's `**FR/AD:**` field (`archive-v6/epics.md`) that names the id, read through
  the id map's `cited_as` spellings (`spec-pyforge-unifying-strategy CAP-n` is `UNIFY-CAP-n`, and so on) and `FR-n` through the initiative's
  provenance, proves the cover; mentions after `works with`, `extends`, `reads`, `cites` and `follows` do not. Each proven cover is written in the five
  places ruling (dq)'s recipe lists (the initiative's `tickets.toml` epic `covers`, the epic file's `covers:`, its `## Requirements` list, the entry's
  `covers` in the epic's `tickets.toml`, and a `## Covers (v7 ids)` section on the entry's plan with the archive line). An id with no such proof goes to
  `uncovered-proposals.md` for the operator (ruling (dj)); the operator's rulings (ed) and (ef) of 2026-12-19 ruled the two it listed (one `Dropped:` line, one cover).
- **Plans.** Each plan that misses an id its entry covers names it in its body (`## Covers (v7 ids)`); this plan carries the six context paths its story file declares.
- **Waits.** Each entry wait into another epic is declared in its epic's `after` in the initiative's `tickets.toml`, with `needs` naming the entries;
  epics that a wait puts out of build order are reordered; a mutual wait between epics becomes a note on its entry, through single Stories by ruling (dr) and among Epics 121 to 124 by ruling (eg).

## Boundaries & Constraints

**Always:** the ids `tickets.py trace` declares stay the same 325; every cover restored is cited with its archive line; every reordered epic gets a dated `Decision:` line
in its Notes.

**Never:** a change to a requirement line, to `tickets.py`, doctor's source or its baseline; another plan's `status` or any plan's `baseline_revision`; a minted, split or
renumbered id; a Dream, an `archive/` or `archive-v6/` file; a `Parked:` or `Dropped:` line the operator has not ruled; steward's code.

## Acceptance Criteria

The story file's clauses (`story-steward-s-plans-and-entries-pass-v7-s-ticket-trace.md`, section Requirements) are the criteria; this plan does not restate them.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-steward pyforge-steward-test` -- expected: exit 0

**Manual checks:**

- `uv run --no-cache _bmad/method/scripts/tickets.py trace _bmad-output/program-pyforge/tickets/initiative-pyforge-steward` declares the same 325 ids; its gaps are the ids listed for the operator.
- `uv run --no-cache _bmad/method/scripts/tickets.py status <initiative>` shows no `undeclared_after` and no `order_conflict`; its `counts` equal the start's apart from Epic 166's two Stories.
- `pixi run --frozen -e pyforge-guild ticket-trace-check` reports nothing new for `pyforge-steward` (0 new against doctor's baseline): the four `plan-missing-id` ids of the guild Stories' plans (166.3, 166.4), which the guild lane's real plans name, are in that baseline.
- `pixi run --frozen -e pyforge-steward pyforge-steward-live-test`, `chain-currency-sweep-check -- --project pyforge-steward`, `memlog-fidelity-check` and `v6-planning-path-check` exit 0; scribe's `test_spec_not_behind_memlog.py` passes.
- `git diff 1e16303b39 -- _bmad/method/scripts src/shared/packages/pyforge-doctor` is empty.

## Result

**Starting count, read 2026-12-19 at `fbc3727d45` (after Story 166.1 left the requirement lines clean; the same as `1e16303b39`'s 401 less the two plan ids Story 166.1's plan named):**

| Class | Count |
| --- | --- |
| uncovered | 113 |
| epic-uncovered | 20 |
| plan-missing-id | 69 (71 at the base; two are `STEWRD-CAP-159` on 71.15 and `STEWRD-CAP-189` on 164.16, new against doctor's baseline) |
| plan-missing-context | 6 (this plan) |
| undeclared-after | 184 (74 epic pairs) |
| order-conflict | 13 (5 of them mutual) |

**Batches:** each row is one commit; the text of each change is in the section after it.

| Batch | Commit | Change | Gaps after |
| --- | --- | --- | --- |
| 1 | `9c4a40c12e` | covers restored on Epics 1 to 40 (67 entries) | 88 uncovered |
| 2 | `8cf46a0877` | covers restored on Epics 41 to 110 (51 entries) | 71 |
| 3 | `bfc598e7a3` | covers restored on Epics 111 to 117 (58 entries) | 38 |
| 4 | `53b5a85625` | covers restored on Epics 118 to 130 (29 entries) | 20 |
| 5 | `81e5ba5a97` | covers restored on Epics 131 to 166 (58 entries) | 2 uncovered |
| 6 | `a6b838c331` | the 20 `epic-uncovered` ids: 14 on the archived FR Coverage Map, 5 on Story fields, and `STEWRD-REQ-44` dropped from Epic 32 (a canopy id read as steward's); the guild Stories' plans (166.3, 166.4) and entries left as they were; the two Story files' `covers` made equal to their entries | 0 epic-uncovered |
| 7 | `ece9c20854` | 50 plans name 69 ids their entries cover (the guild Stories' two plans, which this batch first touched, are restored to the base by the review's fix) | 4 plan-missing-id (166.3 and 166.4, the guild lane's plans) |
| 8 | `46092fa2f7` | 69 epic-level waits declared, 8 Epics moved, Story 29.5's wait on 122.4 a note by ruling (dr) | 8 undeclared, 4 order conflicts, 2 uncovered |
| 9, 10 | `7cc6ed0b89` | rulings (eg), (ed), (ef): the 8 waits become notes, `Dropped: STEWRD-REQ-74`, `ACCEL-CAP-1` on Story 10.1; `STEWRD-REQ-43` and `45` leave Epic 32 and are covered by Epic 109 | 0 |


**Count at the end:** 0 in steward's own plans and entries, and 4 `plan-missing-id` ids in the guild Stories' two plans (166.3 and 166.4), which are the guild lane's and stay as at the base. `tickets.py trace` declares the same 325 ids and
reads `STEWRD-REQ-74` as dropped (`parked_ids`); its `clean` is `false` for those four ids only (doctor's baseline holds them: 4 in the baseline, 0 new); `tickets.py status` reports no
`undeclared_after`, no `order_conflict` and no `unpinned_after`. No batch is open.

| Class | Start | End |
| --- | --- | --- |
| uncovered | 113 | 0 (`STEWRD-REQ-74` carries the operator's `Dropped:` line) |
| epic-uncovered | 20 | 0 |
| plan-missing-id | 69 (71 at the base) | 4 (the guild Stories' plans 166.3 and 166.4, left as at the base for the guild lane) |
| plan-missing-context | 6 (this plan) | 0 |
| undeclared-after | 184 | 0 |
| order-conflict | 13 | 0 |

`tickets.py trace` declares the same 325 ids as at `1e16303b39` (a script compares the two JSON outputs); no dangling cover, no covers drift.
`tickets.py status` counts every ticket as before apart from Epic 166's two Stories. The 281 other plans this Story touched keep their `status`; the two it moved
(`mark`) are this plan and Story 166.1's.

**Plans touched with no `baseline_revision`:** 169 of the 283, none written, changed or inferred; the list is `no-baseline.txt` in the lane's scratch folder and is
printed below, each relative to its Epic's `tickets/` folder.

**Rulings applied:** (dj) the ids no proof covers were listed, with proposals, in `uncovered-proposals.md`; (dq) the 14 ids proven by the FR Coverage Map stay covered and are listed there too (section B); (dr) Story 29.5's wait on 122.4 is a note;
(ed) `Dropped: STEWRD-REQ-74` on the initiative; (ef) `ACCEL-CAP-1` on Story 10.1; (eg) the eight waits among Epics 121 to 124 are notes. `STEWRD-REQ-43` and `STEWRD-REQ-45` leave Epic 32 like `STEWRD-REQ-44` (same canopy-id artefact) and are covered by Epic 109.

**Evidence reader:** `evidence.py` (scratch) reads each archived Story's `**FR/AD:**` field, resolves `spec-<name> CAP-n` and the `<alias>:CAP-n` forms through the `cited_as` rows of
`docs/foundry/capability-id-map.yaml`, `FR-n` through the initiative's provenance, and `FR-n ← CAP-n` arrows; an `FR-n` after a namespace (`canopy:FR-n`) is not steward's, and
text after `works with`, `extends`, `reads`, `cites` and `follows` is not read as a cover.

**Checks, exit codes read from each command on the lane head (`c8127e930f`, after the separate review's round 1):**

| Check | Exit |
| --- | --- |
| `uv run --no-cache _bmad/method/scripts/spec_lint.py --fail-on-findings <the files doctor's source reads>` | 0 |
| `pixi run --frozen -e pyforge-guild chain-currency-sweep-check -- --project pyforge-steward` | 0 |
| `pixi run --frozen -e pyforge-guild memlog-fidelity-check` | 0 |
| `pixi run --frozen -e pyforge-guild v6-planning-path-check` | 0 |
| `pixi run --frozen -e pyforge-steward pyforge-steward-test` | 0 (2,951 and 33 passed, 4 skipped; one earlier run read 1 red, `test_preflight_concurrency.py`'s two-second timing test, while other checks ran at once, and passed alone) |
| `pixi run --frozen -e pyforge-steward pyforge-steward-live-test` | 0 (2,386 and 75 passed, 4 skipped) |
| `pixi run --frozen -e pyforge-scribe python -m pytest -q .../test_spec_not_behind_memlog.py` | 0 (26 passed) |
| `pixi run --frozen -e pyforge-guild spec-lint-check` / `ticket-trace-check` (advisory) | 0 / 0 (`pyforge-steward: 4 ids a plan does not name though its ticket covers them (4 in the baseline, 0 new)`: the guild Stories' plans) |
| `git diff 1e16303b39 -- _bmad/method/scripts src/shared/packages/pyforge-doctor` | empty |

No requirement line, memlog entry or `baseline_revision` changed in this Story.

**Plans without `baseline_revision` that this Story touched:**

- story-one-flag-flips-three-surfaces-without-a-redeploy-plan.md
- story-deploy-nic-finds-kubectl-and-helm-in-the-pyforge-plan.md
- story-the-attended-nkp-sign-in-spawn-and-landing-probe-plan.md
- story-the-gitops-branch-has-one-named-writer-enforced-plan.md
- story-the-gitops-branch-is-guarded-before-any-cloud-ru-plan.md
- story-the-guild-image-s-secret-scan-passes-on-the-test-plan.md
- story-a-ceiling-can-be-declared-machine-readably-plan.md
- story-asking-am-i-under-budget-never-lies-plan.md
- story-the-declared-ceiling-is-one-command-away-plan.md
- story-actions-minutes-metering-plan.md
- story-archive-local-recipes-plan.md
- story-cfe-comes-home-plan.md
- story-cutover-flag-and-replay-harness-plan.md
- story-fold-the-packages-plan.md
- story-mason-submits-to-conda-forge-plan.md
- story-move-the-estate-plan.md
- story-open-the-foundry-plan.md
- story-rebuild-harness-and-oracle-gate-plan.md
- story-the-capability-ledger-and-the-move-list-manifest-plan.md
- story-the-factory-island-plan.md
- story-the-working-set-plan.md
- story-windows-native-estate-plan.md
- story-the-vanilla-chart-with-an-ocp-overlay-plan.md
- story-nothing-happens-unless-something-actually-change-plan.md
- story-the-dashboard-builds-through-steward-not-a-bare-plan.md
- story-the-operator-can-ask-when-did-the-dashboard-last-plan.md
- story-the-operator-can-see-what-would-change-before-it-plan.md
- story-skf-domain-skills-from-station-packages-plan.md
- story-the-station-skills-are-recompiled-to-cover-the-v-plan.md
- story-retiring-a-credential-leaves-a-record-not-a-sile-plan.md
- story-rotating-a-key-never-breaks-what-already-trusted-plan.md
- story-the-operator-can-ask-is-anything-host-unscoped-r-plan.md
- story-the-operator-can-see-every-credential-steward-kn-plan.md
- story-a-guard-names-every-active-reference-to-the-fact-plan.md
- story-every-caller-of-the-factory-environment-moves-to-plan.md
- story-lint-reaches-conda-smithy-through-pixi-exec-at-o-plan.md
- story-the-environments-that-can-share-a-solve-do-with-plan.md
- story-the-recipe-factory-gets-its-own-slim-environment-plan.md
- story-the-rollback-window-closes-and-the-factory-envir-plan.md
- story-one-onboarding-tutorial-takes-a-bare-machine-to-plan.md
- story-steward-init-reads-its-checks-from-a-tracked-fil-plan.md
- story-the-container-pod-ocp-and-nkp-profiles-say-what-plan.md
- story-every-station-verb-that-prints-json-accepts-both-plan.md
- story-a-bmad-loop-runner-and-its-environment-materiali-plan.md
- story-any-named-pixi-environment-materializes-with-one-plan.md
- story-the-environment-yaml-sync-gate-is-one-command-aw-plan.md
- story-the-operator-can-see-every-environment-that-exis-plan.md
- story-the-db-gpt-sidecar-image-docker-compose-wiring-plan.md
- story-steward-s-plans-and-entries-pass-v7-s-ticket-tra-plan.md
- story-steward-s-requirement-lines-pass-v7-s-spec-lint-plan.md
- story-the-marketplace-s-pages-wear-the-site-s-theme-plan.md
- story-the-pages-workflow-writes-the-changes-input-plan.md
- story-a-tracked-cursor-mcp-config-lists-no-submission-plan.md
- story-the-session-hook-covers-cursor-s-before-tool-eve-plan.md
- story-the-case-list-counts-itself-and-covers-the-launc-plan.md
- story-the-cutover-spec-and-its-decisions-name-one-writ-plan.md
- story-the-regenerate-and-ledger-specs-follow-the-rulin-plan.md
- story-a-generator-derives-the-capability-ledger-from-t-plan.md
- story-the-capability-ledger-is-regenerated-from-the-sw-plan.md
- story-the-capability-ledger-takes-the-rulings-archived-plan.md
- story-the-host-platform-and-portals-get-their-foundry-plan.md
- story-the-ledger-check-refuses-a-row-that-contradicts-plan.md
- story-the-declaration-names-the-exit-code-domains-of-m-plan.md
- story-index-herald-s-dossier-states-the-cutover-s-cont-plan.md
- story-index-scribe-s-instruction-surface-names-the-est-plan.md
- story-the-conda-recipe-manager-click-notes-state-the-c-plan.md
- story-the-sbom-composes-the-laptop-bill-of-materials-o-plan.md
- story-a-wave-of-stories-lands-as-one-pull-request-and-plan.md
- story-each-station-s-specs-fold-into-its-initiative-th-plan.md
- story-every-filter-and-surface-that-named-a-skill-path-plan.md
- story-every-skill-is-a-real-folder-under-agents-skills-plan.md
- story-nothing-writes-a-real-folder-into-a-harness-fold-plan.md
- story-related-stories-of-one-station-share-a-build-ses-plan.md
- story-skill-forge-12-runs-beside-v7-and-the-station-br-plan.md
- story-the-bmad-method-pin-lifts-to-7-2-0-with-its-poli-plan.md
- story-the-conda-forge-expert-skill-works-from-the-real-plan.md
- story-the-eight-projects-become-one-program-tree-by-a-plan.md
- story-the-execution-branch-s-procedure-is-one-how-to-p-plan.md
- story-the-four-governance-specs-become-the-ninth-initi-plan.md
- story-the-installed-bmad-skills-come-from-one-module-s-plan.md
- story-the-suite-s-members-follow-the-v7-set-and-its-me-plan.md
- story-uv-is-in-each-environment-that-runs-a-ticket-scr-plan.md
- story-v7-setup-runs-from-tracked-answers-the-v6-leftov-plan.md
- story-a-required-check-ruleset-and-an-admin-merge-deni-plan.md
- story-the-preflight-scratch-lands-on-disk-and-the-sess-plan.md
- story-a-full-preflight-proves-every-fixed-row-the-bran-plan.md
- story-prove-row-judges-a-new-test-in-an-existing-test-plan.md
- story-the-receipt-names-its-preflight-run-and-a-sessio-plan.md
- story-the-session-hook-denies-an-api-merge-and-a-direc-plan.md
- story-the-platform-host-boots-without-langflow-and-the-plan.md
- story-a-crowded-station-tests-run-gives-eight-suites-o-plan.md
- story-a-fresh-worktree-admits-lanes-longest-first-and-plan.md
- story-a-green-full-preflight-answers-for-every-job-tha-plan.md
- story-a-new-workspace-starts-with-the-mypy-caches-of-t-plan.md
- story-a-push-reuses-the-green-verdict-its-tree-already-plan.md
- story-a-station-s-coverage-floor-is-judged-from-its-ow-plan.md
- story-atlas-s-live-half-runs-as-two-shards-plan.md
- story-ci-environments-carry-the-headless-chromium-they-plan.md
- story-each-station-s-coverage-gate-runs-on-the-runner-plan.md
- story-each-station-suite-runs-as-its-package-local-and-plan.md
- story-each-station-suite-runs-as-n-sharded-jobs-whose-plan.md
- story-every-preflight-lane-writes-bytecode-whatever-it-plan.md
- story-herald-s-live-half-runs-as-four-shards-plan.md
- story-image-builds-leave-the-pull-request-path-for-mai-plan.md
- story-lint-and-types-restores-mypy-caches-from-an-olde-plan.md
- story-marshal-s-suite-splits-by-the-durations-its-test-plan.md
- story-platform-ci-s-opt-in-jobs-run-on-a-dispatch-only-plan.md
- story-platform-ci-s-services-read-healthy-within-secon-plan.md
- story-platform-ci-s-test-job-restores-the-warden-envir-plan.md
- story-platform-ci-s-test-job-runs-as-three-shards-plan.md
- story-scribe-s-live-half-runs-on-every-team-memory-edi-plan.md
- story-the-cfe-regression-net-leaves-the-pull-request-p-plan.md
- story-the-changes-gate-and-the-gate-diffs-run-on-shall-plan.md
- story-the-ci-surface-check-parses-each-workflow-once-a-plan.md
- story-the-ci-workflows-run-what-the-diff-touches-with-plan.md
- story-the-docker-builds-whose-images-are-never-pushed-plan.md
- story-the-docs-site-slot-holds-the-cores-its-widest-la-plan.md
- story-the-golden-path-promotion-builds-its-three-image-plan.md
- story-the-golden-path-promotion-runs-beside-the-contai-plan.md
- story-the-heaviest-preflight-lanes-rerun-only-the-test-plan.md
- story-the-hook-s-receipt-push-and-tool-tests-run-the-h-plan.md
- story-the-image-builds-delete-the-runner-s-toolchains-plan.md
- story-the-kedro-catalog-check-runs-once-on-atlas-s-sho-plan.md
- story-the-live-halves-shard-durations-hold-the-ids-ci-plan.md
- story-the-longest-pr-jobs-run-as-parallel-shards-and-j-plan.md
- story-the-platform-ci-local-concurrency-tests-start-th-plan.md
- story-the-platform-suite-runs-under-xdist-its-checks-i-plan.md
- story-the-pr-workflows-write-caches-from-main-only-and-plan.md
- story-the-preflight-admits-lanes-longest-first-by-the-plan.md
- story-the-preflight-budget-rows-match-the-lanes-a-full-plan.md
- story-the-preflight-runs-doctor-s-cpu-speed-budget-tes-plan.md
- story-the-preflight-s-tests-fix-the-core-count-they-ru-plan.md
- story-the-scripts-lib-lane-runs-under-xdist-and-builds-plan.md
- story-the-session-hook-s-tests-run-it-in-process-plan.md
- story-the-sharded-suites-split-by-the-runner-s-own-tim-plan.md
- story-the-steward-suite-runs-under-pytest-xdist-and-it-plan.md
- story-the-subprocesses-the-heaviest-preflight-lanes-te-plan.md
- story-the-trigger-map-is-derived-once-and-the-lockfile-plan.md
- story-the-workers-of-one-run-share-the-trigger-map-der-plan.md
- story-warden-s-package-half-runs-as-two-shards-plan.md
- story-the-session-hook-reads-every-form-of-a-command-i-plan.md
- story-the-tests-that-ran-in-no-ci-job-run-in-one-plan.md
- story-cursor-s-hook-record-is-re-verified-under-the-ar-plan.md
- story-steward-init-says-whether-this-machine-has-the-i-plan.md
- story-the-session-hook-covers-antigravity-live-verifie-plan.md
- story-the-session-hook-covers-codex-and-codex-gets-a-t-plan.md
- story-the-session-hook-covers-devin-and-devin-gets-a-t-plan.md
- story-the-session-hook-covers-the-copilot-cloud-agent-plan.md
- story-the-session-hook-knows-a-submission-tool-under-a-plan.md
- story-every-steward-prd-fr-arrow-names-the-spec-capabi-plan.md
- story-the-steward-spec-s-fold-cut-capability-text-is-r-plan.md
- story-steward-s-public-contract-is-one-companion-and-a-plan.md
- story-the-steward-and-host-specs-close-on-what-landed-plan.md
- story-the-steward-spec-s-markers-numbers-and-names-mat-plan.md
- story-every-steward-capability-names-the-modules-that-plan.md
- story-one-steward-module-names-this-root-s-layout-and-plan.md
- story-a-fresh-clone-with-an-empty-tier-3-passes-the-ga-plan.md
- story-a-guard-names-every-reference-to-a-v6-planning-p-plan.md
- story-atlas-mason-and-warden-read-the-ticket-tree-test-plan.md
- story-every-live-citation-of-a-capability-takes-its-pr-plan.md
- story-module-provisioning-the-suite-s-pipeline-truth-a-plan.md
- story-prove-landed-and-estate-realize-judge-a-v7-tree-plan.md
- story-steward-s-own-duties-read-the-ticket-tree-plan.md
- story-steward-s-own-skill-and-persona-read-v7-plan.md
- story-the-cutover-has-an-order-and-the-way-back-is-run-plan.md
- story-the-frames-the-foundry-seed-and-the-capability-l-plan.md
- story-the-readers-no-other-story-owned-read-the-v7-sto-plan.md
- story-the-tiers-and-the-session-hook-name-the-v7-store-plan.md
- story-the-upgrade-duty-moves-bmad-by-pinned-refs-its-p-plan.md

**Covers restored, batch 1 (Epics 1 to 40):** 67 entries; each entry's plan holds a `## Covers (v7 ids)` section that cites its archive line, and each epic's `covers` (initiative `tickets.toml` and epic file), its `## Requirements` list and each entry's `covers` carry the id.

- 10.1: `PLTFRM-CAP-1` (`archive-v6/epics.md` line 869)
- 12.1: `PLTFRM-CAP-1`, `PLTFRM-CAP-6` (`archive-v6/epics.md` line 997)
- 11.1: `PLTFRM-CAP-2` (`archive-v6/epics.md` line 939)
- 11.4: `PLTFRM-CAP-2`, `PLTFRM-CAP-3` (`archive-v6/epics.md` line 982)
- 11.2: `PLTFRM-CAP-3` (`archive-v6/epics.md` line 954)
- 11.3: `PLTFRM-CAP-4` (`archive-v6/epics.md` line 973)
- 10.2: `PLTFRM-CAP-5` (`archive-v6/epics.md` line 881)
- 10.4: `PLTFRM-CAP-5` (`archive-v6/epics.md` line 906)
- 10.3: `PLTFRM-CAP-6` (`archive-v6/epics.md` line 893)
- 10.5: `PLTFRM-CAP-6` (`archive-v6/epics.md` line 918)
- 12.2: `PLTFRM-CAP-6` (`archive-v6/epics.md` line 1005)
- 12.3: `PLTFRM-CAP-6` (`archive-v6/epics.md` line 1011)
- 33.2: `STEWRD-REQ-10` (`archive-v6/epics.md` line 2304)
- 18.1: `UNIFY-CAP-1`, `UNIFY-CAP-3` (`archive-v6/epics.md` line 1643)
- 18.2: `UNIFY-CAP-1`, `UNIFY-CAP-12` (`archive-v6/epics.md` line 1657)
- 21.5: `UNIFY-CAP-10`, `UNIFY-CAP-17` (`archive-v6/epics.md` line 1793)
- 24.1: `UNIFY-CAP-10`, `UNIFY-CAP-8` (`archive-v6/epics.md` line 1855)
- 25.1: `UNIFY-CAP-10` (`archive-v6/epics.md` line 1883)
- 25.2: `UNIFY-CAP-10` (`archive-v6/epics.md` line 1895)
- 25.3: `UNIFY-CAP-10` (`archive-v6/epics.md` line 1906)
- 25.4: `UNIFY-CAP-10` (`archive-v6/epics.md` line 1917)
- 20.2: `UNIFY-CAP-11`, `UNIFY-CAP-2` (`archive-v6/epics.md` line 1728)
- 40.2: `UNIFY-CAP-11`, `UNIFY-CAP-8` (`archive-v6/epics.md` line 2535)
- 20.1: `UNIFY-CAP-12`, `UNIFY-CAP-2` (`archive-v6/epics.md` line 1716)
- 26.1: `UNIFY-CAP-12` (`archive-v6/epics.md` line 1930)
- 26.2: `UNIFY-CAP-12` (`archive-v6/epics.md` line 1940)
- 40.1: `UNIFY-CAP-12`, `UNIFY-CAP-6` (`archive-v6/epics.md` line 2520)
- 26.3: `UNIFY-CAP-13` (`archive-v6/epics.md` line 1951)
- 26.4: `UNIFY-CAP-13` (`archive-v6/epics.md` line 1962)
- 26.5: `UNIFY-CAP-13` (`archive-v6/epics.md` line 1974)
- 28.1: `UNIFY-CAP-14` (`archive-v6/epics.md` line 2055)
- 28.2: `UNIFY-CAP-14` (`archive-v6/epics.md` line 2066)
- 29.1: `UNIFY-CAP-15` (`archive-v6/epics.md` line 2078)
- 29.3: `UNIFY-CAP-15`, `UNIFY-CAP-16` (`archive-v6/epics.md` line 2099)
- 29.4: `UNIFY-CAP-15` (`archive-v6/epics.md` line 2110)
- 29.5: `UNIFY-CAP-15` (`archive-v6/epics.md` line 2126)
- 33.1: `UNIFY-CAP-15`, `UNIFY-CAP-16` (`archive-v6/epics.md` line 2292)
- 37.1: `UNIFY-CAP-15`, `UNIFY-CAP-16` (`archive-v6/epics.md` line 2426)
- 29.2: `UNIFY-CAP-16` (`archive-v6/epics.md` line 2089)
- 21.1: `UNIFY-CAP-17`, `UNIFY-CAP-4` (`archive-v6/epics.md` line 1747)
- 32.1: `UNIFY-CAP-18` (`archive-v6/epics.md` line 2235)
- 32.2: `UNIFY-CAP-18` (`archive-v6/epics.md` line 2248)
- 34.1: `UNIFY-CAP-19` (`archive-v6/epics.md` line 2320)
- 34.2: `UNIFY-CAP-19` (`archive-v6/epics.md` line 2331)
- 34.3: `UNIFY-CAP-19` (`archive-v6/epics.md` line 2342)
- 34.4: `UNIFY-CAP-19` (`archive-v6/epics.md` line 2354)
- 34.5: `UNIFY-CAP-19` (`archive-v6/epics.md` line 2364)
- 36.1: `UNIFY-CAP-19` (`archive-v6/epics.md` line 2400)
- 36.2: `UNIFY-CAP-19` (`archive-v6/epics.md` line 2410)
- 30.1: `UNIFY-CAP-2` (`archive-v6/epics.md` line 2146)
- 30.2: `UNIFY-CAP-2` (`archive-v6/epics.md` line 2158)
- 19.1: `UNIFY-CAP-3` (`archive-v6/epics.md` line 1685)
- 19.2: `UNIFY-CAP-3`, `UNIFY-CAP-6` (`archive-v6/epics.md` line 1699)
- 21.2: `UNIFY-CAP-4` (`archive-v6/epics.md` line 1758)
- 21.3: `UNIFY-CAP-4` (`archive-v6/epics.md` line 1771)
- 21.4: `UNIFY-CAP-4` (`archive-v6/epics.md` line 1783)
- 21.6: `UNIFY-CAP-4` (`archive-v6/epics.md` line 1805)
- 22.1: `UNIFY-CAP-5` (`archive-v6/epics.md` line 1825)
- 18.3: `UNIFY-CAP-6` (`archive-v6/epics.md` line 1668)
- 23.1: `UNIFY-CAP-7` (`archive-v6/epics.md` line 1839)
- 24.2: `UNIFY-CAP-8` (`archive-v6/epics.md` line 1868)
- 27.1: `UNIFY-CAP-9` (`archive-v6/epics.md` line 1989)
- 27.2: `UNIFY-CAP-9` (`archive-v6/epics.md` line 1999)
- 27.3: `UNIFY-CAP-9` (`archive-v6/epics.md` line 2012)
- 27.4: `UNIFY-CAP-9` (`archive-v6/epics.md` line 2021)
- 27.5: `UNIFY-CAP-9` (`archive-v6/epics.md` line 2031)
- 27.6: `UNIFY-CAP-9` (`archive-v6/epics.md` line 2042)

**Covers restored, batch 2 (Epics 41 to 110):** 51 entries; each entry's plan holds a `## Covers (v7 ids)` section that cites its archive line, and each epic's `covers` (initiative `tickets.toml` and epic file), its `## Requirements` list and each entry's `covers` carry the id.

- 44.3: `CUTOVR-CAP-1` (`archive-v6/epics.md` line 2781)
- 44.11: `CUTOVR-CAP-1`, `CUTOVR-CAP-2`, `CUTOVR-CAP-3` (`archive-v6/epics.md` line 2913)
- 44.15: `CUTOVR-CAP-10` (`archive-v6/epics.md` line 2981)
- 67.1: `CUTOVR-CAP-12` (`archive-v6/epics.md` line 4614)
- 67.5: `CUTOVR-CAP-12` (`archive-v6/epics.md` line 4672)
- 87.2: `CUTOVR-CAP-12`, `CUTOVR-CAP-13` (`archive-v6/epics.md` line 6057)
- 67.2: `CUTOVR-CAP-13` (`archive-v6/epics.md` line 4628)
- 67.3: `CUTOVR-CAP-13` (`archive-v6/epics.md` line 4642)
- 67.4: `CUTOVR-CAP-13` (`archive-v6/epics.md` line 4656)
- 67.9: `CUTOVR-CAP-13` (`archive-v6/epics.md` line 4717)
- 67.6: `CUTOVR-CAP-14` (`archive-v6/epics.md` line 4681)
- 67.7: `CUTOVR-CAP-15` (`archive-v6/epics.md` line 4690)
- 44.1: `CUTOVR-CAP-2` (`archive-v6/epics.md` line 2759)
- 44.4: `CUTOVR-CAP-2` (`archive-v6/epics.md` line 2800)
- 44.5: `CUTOVR-CAP-2` (`archive-v6/epics.md` line 2821)
- 44.13: `CUTOVR-CAP-2`, `CUTOVR-CAP-9` (`archive-v6/epics.md` line 2948)
- 44.6: `CUTOVR-CAP-3` (`archive-v6/epics.md` line 2841)
- 44.7: `CUTOVR-CAP-4` (`archive-v6/epics.md` line 2854)
- 44.8: `CUTOVR-CAP-5`, `CUTOVR-CAP-8` (`archive-v6/epics.md` line 2875)
- 44.9: `CUTOVR-CAP-6` (`archive-v6/epics.md` line 2887)
- 44.10: `CUTOVR-CAP-7` (`archive-v6/epics.md` line 2902)
- 67.8: `CUTOVR-CAP-7` (`archive-v6/epics.md` line 4703)
- 44.12: `CUTOVR-CAP-8` (`archive-v6/epics.md` line 2936)
- 44.14: `CUTOVR-CAP-9` (`archive-v6/epics.md` line 2970)
- 60.4: `STEWRD-CAP-123` (`archive-v6/epics.md` line 4243)
- 85.2: `STEWRD-CAP-165` (`archive-v6/epics.md` line 5839)
- 85.3: `STEWRD-CAP-165` (`archive-v6/epics.md` line 5854)
- 85.4: `STEWRD-CAP-165` (`archive-v6/epics.md` line 5869)
- 85.5: `STEWRD-CAP-165` (`archive-v6/epics.md` line 5884)
- 85.6: `STEWRD-CAP-165` (`archive-v6/epics.md` line 5900)
- 85.7: `STEWRD-CAP-165` (`archive-v6/epics.md` line 5916)
- 99.1: `STEWRD-CAP-166` (`archive-v6/epics.md` line 6483)
- 99.2: `STEWRD-CAP-166` (`archive-v6/epics.md` line 6500)
- 99.3: `STEWRD-CAP-166` (`archive-v6/epics.md` line 6515)
- 99.4: `STEWRD-CAP-166` (`archive-v6/epics.md` line 6530)
- 99.5: `STEWRD-CAP-166` (`archive-v6/epics.md` line 6545)
- 99.6: `STEWRD-CAP-166` (`archive-v6/epics.md` line 6560)
- 99.7: `STEWRD-CAP-166` (`archive-v6/epics.md` line 6575)
- 99.8: `STEWRD-CAP-166` (`archive-v6/epics.md` line 6590)
- 99.9: `STEWRD-CAP-166` (`archive-v6/epics.md` line 6606)
- 102.3: `STEWRD-CAP-166` (`archive-v6/epics.md` line 6999)
- 103.1: `STEWRD-CAP-166` (`archive-v6/epics.md` line 7087)
- 103.4: `STEWRD-CAP-166` (`archive-v6/epics.md` line 7135)
- 103.7: `STEWRD-CAP-166` (`archive-v6/epics.md` line 7183)
- 110.1: `STEWRD-REQ-1`, `STEWRD-REQ-10`, `STEWRD-REQ-12`, `STEWRD-REQ-13`, `STEWRD-REQ-14`, `STEWRD-REQ-15`, `STEWRD-REQ-16`, `STEWRD-REQ-17`, `STEWRD-REQ-18`, `STEWRD-REQ-2`, `STEWRD-REQ-4`, `STEWRD-REQ-5`, `STEWRD-REQ-6`, `STEWRD-REQ-8` (`archive-v6/epics.md` line 7534)
- 109.3: `STEWRD-REQ-44` (`archive-v6/epics.md` line 7426)
- 109.6: `STEWRD-REQ-44` (`archive-v6/epics.md` line 7475)
- 109.7: `STEWRD-REQ-44` (`archive-v6/epics.md` line 7491)
- 109.8: `STEWRD-REQ-44` (`archive-v6/epics.md` line 7507)
- 109.5: `STEWRD-REQ-46` (`archive-v6/epics.md` line 7459)
- 41.4: `UNIFY-CAP-21` (`archive-v6/epics.md` line 2585)

**Covers restored, batch 3 (Epics 111 to 117):** 57 entries; each entry's plan holds a `## Covers (v7 ids)` section that cites its archive line, and each epic's `covers` (initiative `tickets.toml` and epic file), its `## Requirements` list and each entry's `covers` carry the id.

- 111.1: `CAPBLT-CAP-2`, `REGEN-CAP-5`, `STEWRD-CAP-100`, `STEWRD-CAP-101`, `STEWRD-CAP-102`, `STEWRD-CAP-121`, `STEWRD-CAP-122`, `STEWRD-CAP-125`, `STEWRD-CAP-126`, `STEWRD-CAP-134`, `STEWRD-CAP-144`, `STEWRD-CAP-145`, `STEWRD-CAP-165`, `STEWRD-CAP-166`, `STEWRD-CAP-25`, `STEWRD-CAP-36`, `STEWRD-CAP-47`, `STEWRD-CAP-49`, `STEWRD-CAP-50`, `STEWRD-CAP-51`, `STEWRD-CAP-52`, `STEWRD-CAP-67`, `STEWRD-CAP-68`, `STEWRD-CAP-81`, `STEWRD-CAP-82`, `STEWRD-CAP-83`, `STEWRD-CAP-84`, `STEWRD-CAP-85`, `STEWRD-CAP-94`, `STEWRD-CAP-95`, `STEWRD-CAP-97`, `STEWRD-CAP-98`, `STEWRD-CAP-99` (`archive-v6/epics.md` line 7557)
- 117.18: `STEWRD-CAP-166`, `STEWRD-REQ-48` (`archive-v6/epics.md` line 8123)
- 117.40: `STEWRD-CAP-166`, `STEWRD-REQ-48` (`archive-v6/epics.md` line 8476)
- 112.1: `STEWRD-REQ-47` (`archive-v6/epics.md` line 7586)
- 117.1: `STEWRD-REQ-48` (`archive-v6/epics.md` line 7850)
- 117.2: `STEWRD-REQ-48` (`archive-v6/epics.md` line 7866)
- 117.3: `STEWRD-REQ-48` (`archive-v6/epics.md` line 7882)
- 117.4: `STEWRD-REQ-48` (`archive-v6/epics.md` line 7898)
- 117.5: `STEWRD-REQ-48` (`archive-v6/epics.md` line 7914)
- 117.6: `STEWRD-REQ-48` (`archive-v6/epics.md` line 7930)
- 117.7: `STEWRD-REQ-48` (`archive-v6/epics.md` line 7946)
- 117.8: `STEWRD-REQ-48` (`archive-v6/epics.md` line 7962)
- 117.10: `STEWRD-REQ-48` (`archive-v6/epics.md` line 7994)
- 117.11: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8010)
- 117.12: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8026)
- 117.14: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8058)
- 117.15: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8074)
- 117.16: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8091)
- 117.17: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8107)
- 117.19: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8139)
- 117.20: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8155)
- 117.21: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8171)
- 117.22: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8187)
- 117.23: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8203)
- 117.24: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8219)
- 117.25: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8235)
- 117.26: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8251)
- 117.27: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8267)
- 117.28: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8283)
- 117.29: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8299)
- 117.30: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8315)
- 117.31: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8332)
- 117.32: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8348)
- 117.33: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8364)
- 117.34: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8380)
- 117.35: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8396)
- 117.36: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8412)
- 117.37: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8428)
- 117.38: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8444)
- 117.39: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8460)
- 117.41: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8492)
- 117.42: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8508)
- 117.43: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8524)
- 117.44: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8540)
- 117.45: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8556)
- 117.46: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8572)
- 117.47: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8588)
- 117.48: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8604)
- 117.49: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8620)
- 117.50: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8636)
- 117.51: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8652)
- 117.52: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8668)
- 117.53: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8684)
- 117.54: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8700)
- 117.55: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8716)
- 117.56: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8732)
- 117.57: `STEWRD-REQ-48` (`archive-v6/epics.md` line 8748)

**Covers restored, batch 4 (Epics 118 to 130):** 28 entries; each entry's plan holds a `## Covers (v7 ids)` section that cites its archive line, and each epic's `covers` (initiative `tickets.toml` and epic file), its `## Requirements` list and each entry's `covers` carry the id.

- 120.2: `CAPBLT-CAP-1`, `CAPBLT-CAP-3`, `REGEN-CAP-1`, `REGEN-CAP-2`, `REGEN-CAP-3`, `REGEN-CAP-4` (`archive-v6/epics.md` line 9304)
- 121.1: `CAPBLT-CAP-1` (`archive-v6/epics.md` line 9375)
- 121.3: `CAPBLT-CAP-1` (`archive-v6/epics.md` line 9407)
- 121.5: `CAPBLT-CAP-1` (`archive-v6/epics.md` line 9440)
- 121.6: `CAPBLT-CAP-1` (`archive-v6/epics.md` line 9456)
- 121.7: `CAPBLT-CAP-1` (`archive-v6/epics.md` line 9472)
- 120.1: `CUTOVR-CAP-11` (`archive-v6/epics.md` line 9287)
- 120.5: `REGEN-CAP-1` (`archive-v6/epics.md` line 9355)
- 122.1: `STEWRD-CAP-166`, `STEWRD-CAP-169`, `STEWRD-CAP-170`, `STEWRD-CAP-172`, `STEWRD-CAP-173`, `STEWRD-CAP-174`, `STEWRD-REQ-53` (`archive-v6/epics.md` line 9492)
- 122.5: `STEWRD-CAP-166` (`archive-v6/epics.md` line 9556)
- 130.2: `STEWRD-REQ-44` (`archive-v6/epics.md` line 9995)
- 118.1: `STEWRD-REQ-49` (`archive-v6/epics.md` line 9003)
- 118.4: `STEWRD-REQ-49` (`archive-v6/epics.md` line 9054)
- 118.7: `STEWRD-REQ-49`, `STEWRD-REQ-50` (`archive-v6/epics.md` line 9102)
- 118.8: `STEWRD-REQ-49`, `STEWRD-REQ-50`, `STEWRD-REQ-51` (`archive-v6/epics.md` line 9118)
- 118.9: `STEWRD-REQ-49`, `STEWRD-REQ-51` (`archive-v6/epics.md` line 9134)
- 118.2: `STEWRD-REQ-50` (`archive-v6/epics.md` line 9019)
- 118.5: `STEWRD-REQ-50` (`archive-v6/epics.md` line 9070)
- 118.6: `STEWRD-REQ-50` (`archive-v6/epics.md` line 9086)
- 118.10: `STEWRD-REQ-51` (`archive-v6/epics.md` line 9150)
- 122.2: `STEWRD-REQ-52` (`archive-v6/epics.md` line 9508)
- 123.1: `STEWRD-REQ-54` (`archive-v6/epics.md` line 9576)
- 123.2: `STEWRD-REQ-55` (`archive-v6/epics.md` line 9592)
- 130.1: `STEWRD-REQ-8` (`archive-v6/epics.md` line 9979)
- 119.1: `UNIFY-CAP-20` (`archive-v6/epics.md` line 9219)
- 119.2: `UNIFY-CAP-20` (`archive-v6/epics.md` line 9235)
- 119.3: `UNIFY-CAP-20` (`archive-v6/epics.md` line 9251)
- 119.4: `UNIFY-CAP-20` (`archive-v6/epics.md` line 9267)

**Covers restored, batch 5 (Epics 131 to 166):** 58 entries; each entry's plan holds a `## Covers (v7 ids)` section that cites its archive line, and each epic's `covers` (initiative `tickets.toml` and epic file), its `## Requirements` list and each entry's `covers` carry the id.

- 155.2: `STEWRD-CAP-165` (`archive-v6/epics.md` line 11099)
- 155.5: `STEWRD-CAP-165` (`archive-v6/epics.md` line 11147)
- 156.5: `STEWRD-CAP-165` (`archive-v6/epics.md` line 11239)
- 156.6: `STEWRD-CAP-165` (`archive-v6/epics.md` line 11256)
- 157.3: `STEWRD-CAP-165` (`archive-v6/epics.md` line 11323)
- 157.4: `STEWRD-CAP-165` (`archive-v6/epics.md` line 11339)
- 158.1: `STEWRD-CAP-165` (`archive-v6/epics.md` line 11374)
- 158.2: `STEWRD-CAP-165` (`archive-v6/epics.md` line 11390)
- 158.3: `STEWRD-CAP-165` (`archive-v6/epics.md` line 11406)
- 158.4: `STEWRD-CAP-165` (`archive-v6/epics.md` line 11422)
- 158.5: `STEWRD-CAP-165` (`archive-v6/epics.md` line 11438)
- 158.6: `STEWRD-CAP-165`, `STEWRD-REQ-56` (`archive-v6/epics.md` line 11454)
- 158.7: `STEWRD-CAP-165` (`archive-v6/epics.md` line 11470)
- 165.8: `STEWRD-CAP-165`, `STEWRD-REQ-67` (`archive-v6/epics.md` line 12086)
- 165.1: `STEWRD-REQ-14`, `STEWRD-REQ-15`, `STEWRD-REQ-69` (`archive-v6/epics.md` line 11981)
- 135.1: `STEWRD-REQ-56` (`archive-v6/epics.md` line 10221)
- 135.2: `STEWRD-REQ-56` (`archive-v6/epics.md` line 10238)
- 135.3: `STEWRD-REQ-56` (`archive-v6/epics.md` line 10255)
- 159.4: `STEWRD-REQ-56`, `STEWRD-REQ-60`, `STEWRD-REQ-61` (`archive-v6/epics.md` line 11561)
- 142.1: `STEWRD-REQ-57` (`archive-v6/epics.md` line 10588)
- 144.1: `STEWRD-REQ-58` (`archive-v6/epics.md` line 10652)
- 157.1: `STEWRD-REQ-59` (`archive-v6/epics.md` line 11291)
- 157.2: `STEWRD-REQ-59` (`archive-v6/epics.md` line 11307)
- 159.1: `STEWRD-REQ-60`, `STEWRD-REQ-61` (`archive-v6/epics.md` line 11516)
- 159.2: `STEWRD-REQ-60`, `STEWRD-REQ-61`, `STEWRD-REQ-63` (`archive-v6/epics.md` line 11531)
- 159.6: `STEWRD-REQ-60` (`archive-v6/epics.md` line 11591)
- 159.3: `STEWRD-REQ-61` (`archive-v6/epics.md` line 11546)
- 159.5: `STEWRD-REQ-62` (`archive-v6/epics.md` line 11576)
- 164.1: `STEWRD-REQ-64` (`archive-v6/epics.md` line 11722)
- 164.9: `STEWRD-REQ-64` (`archive-v6/epics.md` line 11842)
- 164.11: `STEWRD-REQ-64` (`archive-v6/epics.md` line 11872)
- 164.12: `STEWRD-REQ-64` (`archive-v6/epics.md` line 11887)
- 164.13: `STEWRD-REQ-64` (`archive-v6/epics.md` line 11902)
- 165.3: `STEWRD-REQ-64`, `STEWRD-REQ-69` (`archive-v6/epics.md` line 12011)
- 164.2: `STEWRD-REQ-65` (`archive-v6/epics.md` line 11737)
- 164.7: `STEWRD-REQ-66` (`archive-v6/epics.md` line 11812)
- 164.3: `STEWRD-REQ-67` (`archive-v6/epics.md` line 11752)
- 164.10: `STEWRD-REQ-67`, `STEWRD-REQ-68` (`archive-v6/epics.md` line 11857)
- 165.12: `STEWRD-REQ-67` (`archive-v6/epics.md` line 12146)
- 164.4: `STEWRD-REQ-68` (`archive-v6/epics.md` line 11767)
- 165.13: `STEWRD-REQ-68` (`archive-v6/epics.md` line 12161)
- 164.5: `STEWRD-REQ-69` (`archive-v6/epics.md` line 11782)
- 164.6: `STEWRD-REQ-69` (`archive-v6/epics.md` line 11797)
- 165.2: `STEWRD-REQ-69` (`archive-v6/epics.md` line 11996)
- 165.4: `STEWRD-REQ-70` (`archive-v6/epics.md` line 12026)
- 165.5: `STEWRD-REQ-70` (`archive-v6/epics.md` line 12041)
- 165.6: `STEWRD-REQ-70` (`archive-v6/epics.md` line 12056)
- 165.10: `STEWRD-REQ-70` (`archive-v6/epics.md` line 12116)
- 165.11: `STEWRD-REQ-70` (`archive-v6/epics.md` line 12131)
- 165.7: `STEWRD-REQ-71` (`archive-v6/epics.md` line 12071)
- 164.8: `STEWRD-REQ-72` (`archive-v6/epics.md` line 11827)
- 164.14: `STEWRD-REQ-72` (`archive-v6/epics.md` line 11917)
- 164.15: `STEWRD-REQ-72` (`archive-v6/epics.md` line 11932)
- 165.9: `STEWRD-REQ-72` (`archive-v6/epics.md` line 12101)
- 166.1: `STEWRD-REQ-73` (`archive-v6/epics.md` line 12191)
- 166.2: `STEWRD-REQ-73` (`archive-v6/epics.md` line 12206)

**Covers restored, batch 6 (Epics with an id no entry covered):** 19 entries; each entry's plan holds a `## Covers (v7 ids)` section that cites its archive line, and each epic's `covers` (initiative `tickets.toml` and epic file), its `## Requirements` list and each entry's `covers` carry the id.

- 134.2: `STEWRD-CAP-165` (`archive-v6/epics.md` line 10161)
- 136.6: `STEWRD-CAP-166` (`archive-v6/epics.md` line 10362)
- 108.1: `STEWRD-CAP-166` (`archive-v6/epics.md` line 7363)
- 109.1: `STEWRD-CAP-169` (`archive-v6/epics.md` line 7394)
- 112.1: `STEWRD-CAP-174` (`archive-v6/epics.md` line 7586)
- 1.2: `STEWRD-REQ-1` (`archive-v6/epics.md` line 94)
- 2.3: `STEWRD-REQ-10` (`archive-v6/epics.md` line 103)
- 3.1: `STEWRD-REQ-12` (`archive-v6/epics.md` line 105)
- 3.2: `STEWRD-REQ-13` (`archive-v6/epics.md` line 106)
- 3.3: `STEWRD-REQ-14` (`archive-v6/epics.md` line 107)
- 3.4: `STEWRD-REQ-15` (`archive-v6/epics.md` line 108)
- 4.1: `STEWRD-REQ-16` (`archive-v6/epics.md` line 109)
- 4.2: `STEWRD-REQ-17` (`archive-v6/epics.md` line 110)
- 4.3: `STEWRD-REQ-18` (`archive-v6/epics.md` line 111)
- 1.3: `STEWRD-REQ-2` (`archive-v6/epics.md` line 95)
- 1.6: `STEWRD-REQ-4` (`archive-v6/epics.md` line 97)
- 1.5: `STEWRD-REQ-5` (`archive-v6/epics.md` line 98)
- 1.7: `STEWRD-REQ-6` (`archive-v6/epics.md` line 99)
- 2.1: `STEWRD-REQ-8` (`archive-v6/epics.md` line 101)

**Epic 32 and `STEWRD-REQ-44`:** the Epic's `covers` (initiative `tickets.toml`, epic file `covers:` and its `## Requirements` list) drop `STEWRD-REQ-44`, a namespace artefact: the conversion read `canopy:FR-44` as steward's FR-44. FR-44 is built by Story 109.3 (`archive-v6/epics.md` line 7426), which Epic 109 covers; a `Decision:` line in the Epic's Notes says so.

**Plans name the ids their entries cover, batch 7:** 50 plans each gained (or extended) a `## Covers (v7 ids)` section naming the ids the entry covers and the plan missed (69 ids; the guild Stories' plans 166.3 and 166.4 are not among them); the section cites the archive line where the Story's `**FR/AD:**` field names the id.

- 1.2: `STEWRD-REQ-7`
- 1.4: `STEWRD-REQ-3`
- 2.2: `STEWRD-REQ-9`
- 2.4: `STEWRD-REQ-11`
- 18.1: `STEWRD-REQ-1`, `STEWRD-REQ-2`
- 18.2: `STEWRD-REQ-3`
- 18.3: `STEWRD-REQ-14`, `STEWRD-REQ-15`
- 19.2: `STEWRD-REQ-9`, `STEWRD-REQ-10`
- 20.1: `STEWRD-REQ-4`, `STEWRD-REQ-5`
- 20.2: `STEWRD-REQ-8`, `STEWRD-REQ-30`
- 21.1: `STEWRD-REQ-12`, `STEWRD-REQ-40`
- 21.2: `STEWRD-REQ-11`
- 21.3: `STEWRD-REQ-12`
- 21.4: `STEWRD-REQ-11`
- 21.5: `STEWRD-REQ-40`, `STEWRD-REQ-41`, `STEWRD-REQ-42`
- 21.6: `STEWRD-REQ-11`, `STEWRD-REQ-12`
- 22.1: `STEWRD-REQ-13`
- 23.1: `STEWRD-REQ-16`
- 24.1: `STEWRD-REQ-17`, `STEWRD-REQ-18`
- 24.2: `STEWRD-REQ-19`, `STEWRD-REQ-20`
- 25.1: `STEWRD-REQ-26`
- 25.2: `STEWRD-REQ-27`
- 25.3: `STEWRD-REQ-28`
- 25.4: `STEWRD-REQ-29`
- 26.1: `STEWRD-REQ-31`
- 26.2: `STEWRD-REQ-32`
- 26.3: `STEWRD-REQ-33`
- 26.4: `STEWRD-REQ-34`
- 26.5: `STEWRD-REQ-33`
- 27.1: `STEWRD-REQ-21`
- 27.2: `STEWRD-REQ-22`, `STEWRD-REQ-24`
- 27.3: `STEWRD-REQ-23`
- 27.4: `STEWRD-REQ-25`
- 27.5: `STEWRD-REQ-21`
- 27.6: `STEWRD-REQ-24`
- 28.1: `STEWRD-REQ-35`
- 28.2: `STEWRD-REQ-36`
- 29.1: `STEWRD-REQ-37`
- 29.2: `STEWRD-REQ-38`
- 29.3: `STEWRD-REQ-39`
- 29.4: `STEWRD-REQ-37`
- 29.5: `STEWRD-REQ-37`
- 30.1: `STEWRD-REQ-6`, `STEWRD-REQ-7`
- 30.2: `STEWRD-REQ-7`
- 32.1: `STEWRD-REQ-43`
- 32.2: `STEWRD-REQ-43`, `STEWRD-REQ-45`
- 71.15: `STEWRD-CAP-159`
- 164.4: `STEWRD-CAP-181`, `STEWRD-CAP-195`, `STEWRD-CAP-198`, `DOCTOR-CAP-18`, `DOCTOR-CAP-88`
- 164.10: `STEWRD-CAP-194`, `STEWRD-CAP-195`
- 164.16: `STEWRD-CAP-189`

**Waits declared and Epics reordered, batch 8:**

- `tickets.py status` read 184 undeclared waits (74 epic pairs) and 13 order conflicts. Ruling (dr) turned one into a note: Story 29.5's wait on Story 122.4 (`archive-v6/epics.md` line 2126, its archived Deps) leaves its `after` and stays as a `notes` entry, because Story 122.5 waits on Story 29.5 and both Epics are done; Epic 29's declared wait on Epic 122 is not written.
- 69 epic-level waits are declared in the initiative's `tickets.toml`, each as `{ epic = <id>, needs = "<waiting entry> waits on <awaited entries>" }`, on 39 Epics.
- 8 moves put each Epic after the Epics its Stories wait on, the other Epics keeping their places; the moved Epics are 29, 33, 37, 66, 117, 122, 148, 149, each with a dated `Decision:` line in its Notes.
- **Left for the operator (8 waits, 4 order conflicts):** a mutual wait through several Stories among Epics 121, 122, 123 and 124, which ruling (dr) does not cover (it names single Stories; Epic 121 is `in-progress` with Story 121.5 `blocked`). The larger direction of each pair is declared; the smaller is not: Epic 121's Stories 121.1, 121.2 and 121.7 wait on 124.4 and 124.5 (Epic 121 on Epic 124); Story 121.7 waits on 122.1 (121 on 122); Story 123.1 waits on 122.2 (123 on 122); Stories 124.2 and 124.5 wait on 122.2 and 122.3 (124 on 122). Proposal: each of those waits becomes a note on its entry, as (dr) does for 29.5, and the declared order (121, 123, 124, 122) stands.

**Covers restored after the operator's rulings, batch 9:** `STEWRD-REQ-43` and `STEWRD-REQ-45` leave Epic 32 (its `covers`, its two entries' `covers` and its `## Requirements` list; the evidence is `canopy:FR-43` and `canopy:FR-45` of Stories 32.1 and 32.2, `archive-v6/epics.md` lines 1475 to 1477 and 1555 to 1557, canopy's own FR numbers; the two plans' own sentences naming them are removed; a `Decision:` line in the Epic's Notes says so, as it does for `STEWRD-REQ-44`). Their covers are restored on Epic 109 (`FR-43 ← CAP-170`, `FR-45 ← CAP-172`), and `ACCEL-CAP-1` on Story 10.1 by operator ruling (ef).

- 10.1: `ACCEL-CAP-1` (ruling (ef))
- 109.2: `STEWRD-REQ-43` (`archive-v6/epics.md` line 7410)
- 109.7: `STEWRD-REQ-43` (`archive-v6/epics.md` line 7491)
- 109.8: `STEWRD-REQ-43` (`archive-v6/epics.md` line 7507)

**Mutual waits among Epics 121 to 124 and the two rulings, batch 10 (operator rulings (eg) and (ed)):**

- (eg): every wait in the smaller direction leaves its entry's `after` and stays as a `notes` entry naming its archived Deps line, done or open (all six entries are `done`, so no note needs a hand check before a start). The declared order 121, 123, 124, 122 stands.

| Entry | Waits that became notes | Archive Deps line |
| --- | --- | --- |
| 121.1 | 124.4 | `archive-v6/epics.md:9375` |
| 121.2 | 124.4 | `archive-v6/epics.md:9391` |
| 121.7 | 122.1, 124.5 | `archive-v6/epics.md:9472` |
| 123.1 | 122.2 | `archive-v6/epics.md:9576` |
| 124.2 | 122.2, 122.3 | `archive-v6/epics.md:9644` |
| 124.5 | 122.2 | `archive-v6/epics.md:9692` |

- (ed): `STEWRD-REQ-74` keeps its one clause and the initiative's Notes gain `- Dropped: STEWRD-REQ-74 (...)`, which `tickets.py` reads as not uncovered.
- (ef): `ACCEL-CAP-1` is covered by Story 10.1 (batch 9).

**Review round 1 (2026-12-19), the separate review's findings on this Story, each in its own commit:**

- M1 (`4d243ec622`): the guild Stories' two plans (166.3 and 166.4) are back as at `1e16303b39`, since the guild lane replaces them; the counts above are 283 plans touched, 169 of them without a `baseline_revision`, batch 7 is 50 plans and 69 ids, and the four `plan-missing-id` ids of those two plans stay (doctor's baseline holds them: 4 in the baseline, 0 new).
- L4 (`0c4ea3467e`): the Boundaries sentence asks a dated `Decision:` line for a reordered epic only; the eight reordered Epics each have one.
- L5 (`a0d1b906da`): Story 108.1's plan and the list of batch 7 cite `archive-v6/epics.md` line 7363, the Story's FR/AD line, not line 7356, its heading.
- L6 (`c8127e930f`): the Story file's `surface` names `initiative-pyforge-steward.md`, where the `Dropped: STEWRD-REQ-74` line sits.
- L1 and L2 are Story 166.1's (`4f880fd2fe`, in its plan, batch 18); the three Epic copies of `UNIFY-CAP-10` that this Story's cover restore added take the widened clause.
- L3 (the nine Epic lines of other stations' capabilities) is the lead's to re-sync after the lanes merge.
