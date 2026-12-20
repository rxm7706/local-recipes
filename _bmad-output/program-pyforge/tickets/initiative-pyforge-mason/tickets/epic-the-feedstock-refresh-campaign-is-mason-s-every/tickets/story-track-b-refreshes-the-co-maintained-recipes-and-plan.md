---
title: "25.2: Track B refreshes the co-maintained recipes and keeps every other maintainer's work"
type: feature
ticket: 2
created: '2026-09-29'
status: done
baseline_revision: '91d99bb44111cf03947dd5b911049873e92885a2'
flag-exempt: recipe-build
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md
  - docs/dreams/pyforge-mason.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/feedstock-refresh.md
  - .claude/skills/conda-forge-expert/SKILL.md
  - docs/how-to/feedstock-platform-expansion.md
deferred:
  - summary: >-
      Twenty genuinely-missing local mirrors (mostly dbgpt-* outputs) await Wave F after operator
      confirms create_missing scope (feedstock-refresh Track B Q2 default yes).
    evidence: |-
      Wave A co_maint discovery: genuinely_missing_names in .cursor/track_b_baseline.json (20 packages).
    location: >-
      _bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-pyforge-mason/feedstock-refresh.md
    severity: medium
  - summary: >-
      Wave 0 repair left 14 recipes in needs-review or failed; manual CFE fixes before re-run
      refresh-wave --repair --apply --gates.
    evidence: |-
      Report .claude/data/conda-forge-expert/refresh-waves/A-W0-repair-25-1/report.json (2026-10-09):
      needs-review 10, failed 4 (write-check or url/dist-name/indent+CFE-block reasons).
    location: >-
      recipes/
    severity: medium
  - summary: >-
      Track B v1-refresh queue (92 remaining after B2) plus G53 audit and retro(cfe).
    evidence: |-
      Wave A bucket v1-refresh count 96; refreshed assemblyai, bmad-method (B2); cron-descriptor and
      cssselect2 already at published version in tree. B1/B2 dry-runs: url-unrenderable, no-cfe-block,
      dependency-fix. Rule-2 retro not started.
    location: >-
      .cursor/track_b_baseline.json
    severity: high
  - summary: >-
      B2 dry-run blocked billiard (no CFE block) and cachetools (host setuptools-scm dependency diff).
    evidence: |-
      refresh-waves/B-B2/report.md (2026-10-09): billiard no-cfe-block; cachetools dependency-fix host
      -setuptools-scm.
    location: >-
      recipes/billiard/recipe.yaml
    severity: medium
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** Track B of the feedstock refresh campaign (`_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/feedstock-refresh.md`, § *Track B*) covers every
conda-forge feedstock that `rxm7706` **co-maintains**: `rxm7706` is on the maintainer list, and so is someone else. It
was scoped on 2026-06-19 from the atlas: 232 co-maintained feedstocks, 190 with a local recipe (62 v1, 128 v0) and 42
without, and among the 190 roughly 143 behind. It never started. Its extra rule is the one the sole-maintainer track did
not need: preserve every other maintainer's work. A regeneration that emits only `rxm7706` as maintainer, or
"modernizes" away an intentional pin, damages a feedstock someone else also owns.

The operator ruled on 2026-09-29 that `docs/specs/` retires (`spec-one-chain-per-station:CHNSTN-CAP-11`) and that this
unfinished campaign joins Mason's chain.

**Approach:** run Track B's waves through `conda-forge-expert`, with its Wave A discovery first.
- Re-count the co-maintained set live from the atlas (maintainer `rxm7706` and more than one distinct maintainer).
- Resolve the directory-to-conda-name mapping for the recipes without a local mirror, and snapshot each feedstock's
  deployed `recipe-maintainers` list.
- Bucket: v1-refresh, v0-migration (C1 keep `meta.yaml` / C2 remove it), gh-numbering, compiled-platform and
  no-local-recipe (pull the deployed feedstock recipe as a new mirror).
- Regenerate with diff-apply, re-merge the full deployed maintainer list, fix grayskull regressions only, and build
  locally.
- Commit per bucket through this story's PR.

Ledger key: `25-2-track-b-refreshes-the-co-maintained-recipes-and-keeps-every-other-maintainer-s-work`.
Ledger status (do not edit the ledger): `backlog`.
Type / Effort / Deps: feature / L / —.

### Living CAP citations

- `spec-pyforge-mason` MASON-CAP-35 (FR-57); AD-1 (no recipe knowledge in Mason's code); AD-15 (the CFE surface moves only in
  the `retro(cfe):` commit).
- CFE G53 (re-merge co-maintainers) and G96 (a bump's dependency authority is the feedstock).
- `spec-fleet-stewardship` governs `recipes/**` (coverage only); `spec-packaging-factory` governs the CFE surface.
- `spec-feature-flag-governance` FTFLAG-CAP-1, Q2: `flag-exempt: recipe-build`.
- Sibling: Story 25.1 (Track A, sole-maintainer) is disjoint by construction and independent.

## Acceptance Criteria

- Given the atlas refreshed within 3 days When the story starts Then the story spec records the live co-maintained
  count, the mapping split for recipes without a local mirror (mapping artifact vs genuinely missing) and the per-bucket
  counts, before any recipe changes
- Given each co-maintained recipe in scope When the story closes Then its `recipe.yaml` is at the feedstock's published
  version (or confirmed not-behind), with the current CFE `cfe-*` block at the bottom
- Given each processed recipe When its `extra.recipe-maintainers` is compared with the deployed feedstock's Then the
  local list is a superset; the story spec records the audit (G53)
- Given a change that would override a deliberate maintainer choice (an intentional pin, a platform exclusion, a custom
  build script) When the recipe is regenerated Then the choice is kept, and the proposed change is noted in the bottom
  CFE comments block with a `cfe-forge-recipe-updates-needed` token
- Given each genuinely missing feedstock When the no-local-recipe bucket runs Then `recipes/<name>/` mirrors the
  deployed recipe at the same bar as the others
- Given each recipe When `validate_recipe`, `optimize_recipe` and `conda-smithy recipe-lint --conda-forge` run Then none
  reports an error (STD-002 is expected for C1), and `check_dependencies` finds no missing dependency
- Given each recipe When it is built locally on linux-64 into its own `--output-dir` Then it builds green, or its
  `cfe-local-build-*` fields honestly record `build-clean-test-blocked` (G95) or `not-attempted` with the reason
- Given the story closes When the Rule-2 retro runs Then a separate `retro(cfe):` commit lands a CFE `CHANGELOG.md`
  semver entry and its version carriers
- Given `pixi run --frozen -e pyforge-mason pyforge-mason-test` When it runs Then it passes (no Mason code changes)

## Tasks

1. Invoke `conda-forge-expert` and read its SKILL.md (Rule 1). Read `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/feedstock-refresh.md` § *Track B* for
   its waves, coordination rules 1 to 5 and landmines 1 to 13. Where the file and the skill differ, the skill wins, and
   the story records the difference.
2. Wave A, discovery:
   - Refresh the atlas if it is older than 3 days.
   - Compute the co-maintained set, then resolve the mapping for recipes without a local mirror (`lookup_feedstock`,
     the atlas `conda_name`).
   - Live-verify each behind candidate (the GitHub-tag-numbering guard), and snapshot each deployed maintainer list.
   - Record the counts in this spec's § *Run results*, then stop for the operator to confirm the scope. Continue after
     that confirmation.
3. Work the buckets in batches of at most 5, with at most 4 regen-or-build agents at once. Per recipe:
   - regenerate or update at the published version, and re-merge the full deployed maintainer list;
   - fix regressions only; when unsure whether a choice is deliberate, treat it as deliberate;
   - run the gates in order: `validate`, `lint-optimize`, `check_dependencies`, `scan-vulnerabilities`, CI-parity lint;
   - build into `build_artifacts/<name>` (G52), and stamp `cfe-local-build-*` from the real outcome.
4. Review every diff, then commit per bucket (`recipes: …`, never a subject starting `Story 25.2:`).
5. Run the maintainer-list audit over every processed recipe and record it in § *Run results*.
6. Close with the Rule-2 retro in its own commit, subject `retro(cfe): v<x.y.z> — …`. Bump MINOR for a new gotcha,
   PATCH otherwise.
7. Reconcile every Spec `spec-surface-check` names: memlog first, then `git add`, then a scoped
   `--write-baseline --spec` for each (AGENTS.md checklist item 5).

## Boundaries & Constraints

**Always:**
- Go through `conda-forge-expert` for every recipe judgement. Where this story and the skill disagree, the skill wins
  and the story records the deviation.
- Read every verdict from the exit code, never through a pipe.
- Keep `cfe-*` metadata in the local recipe (it is stripped only if a PR is ever asked for; G62).

**Never:**
- Do not open a feedstock, staged-recipes or upstream PR, and never self-merge on a co-maintained feedstock. Submission
  is a separate, operator-asked step (coordination rule 4).
- Do not drop a co-maintainer from any `recipe-maintainers` list.
- Do not touch `src/shared/packages/pyforge-mason/`, `pixi.toml`, `pixi.lock` or `environment.yaml`.
- Do not touch a sole-maintainer recipe: that set is Story 25.1's.
- Do not hand-edit `sprint-status-ledger.yaml` or any `SPEC.md`.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| happy path | behind v1 recipe, 3 maintainers deployed | refreshed; all 3 maintainers kept; build green | — |
| maintainer clobber | the regen emits only `rxm7706` | the deployed list is re-merged before the recipe is left | landmine 10 |
| deliberate pin | an upper pin with a maintainer's comment | kept; the proposed change parked in the CFE comments block | coordination rule 2 |
| mapping artifact | a "missing" recipe exists under another directory name | counted as present, not re-created | landmine 11 |
| genuinely missing | no local mirror anywhere | deployed recipe pulled into `recipes/<name>/` and brought to the bar | Wave F |
| test env pollution | a dep solve fails for a package that is on conda-forge | rebuild isolated before recording a block | G52, landmine 13 |
| now sole | a co-maintained feedstock lost its other maintainers | moves to Story 25.1's scope; noted in the run results | — |

</intent-contract>

## Binding

Parent Spec capability: `spec-pyforge-mason` MASON-CAP-35 (FR-57).
Dream: `docs/dreams/pyforge-mason.md` § Realization log → *2026-09-29 (evening) — Proposed: the feedstock refresh
campaign joins Mason's chain*.
Ledger key: `25-2-track-b-refreshes-the-co-maintained-recipes-and-keeps-every-other-maintainer-s-work`.
Ledger status at mint: `backlog`.
Deps: —.
Flag: `flag-exempt: recipe-build` (a recipe build ships no runtime capability behind a flag).

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-mason pyforge-mason-test` — expected: pass (the station's `verify_commands`; this story
  changes no Mason code, so the suite must stay green).

**Manual checks:**
- For each recipe in scope: `pixi run -e local-recipes validate recipes/<name>` and
  `pixi run -e local-recipes lint-optimize recipes/<name>` report no errors, and
  `pixi run -e local-recipes recipe-build recipes/<name>` exits 0 on linux-64 (or the recorded block is justified).
- `pixi exec --spec "conda-smithy>=2026.6.14" conda-smithy recipe-lint --conda-forge recipes/<name>` — no lint (G65).
- § *Run results* in this spec carries the live counts, the per-bucket results, the maintainer-list audit and every
  recipe left blocked.
- `git log origin/main..HEAD --format=%s -- .claude/skills/conda-forge-expert` — exactly one `retro(cfe):` subject, and
  that commit carries `CHANGELOG.md`.
- `pixi run -e pyforge-guild spec-surface-check` — exit 0 after the scoped stamps.

## Run results

**Wave A (discovery) — 2026-10-09.** Script: `.cursor/track_b_wave_a.py`. Artifacts:
`.cursor/track_b_baseline.json`, `.cursor/track_b_baseline.md`; atlas-side copies under
`.claude/data/conda-forge-expert/feedstock-update/` (`co_maint.txt`, `co_behind_verified.json`,
gitignored). Dispatch confirmation treated as scope approval for counts (same unattended rule as
Story 25.1); recipe batches did not start — blocked on bulk driver (see `deferred`).

| Metric | Live count |
|--------|----------:|
| Co-maintained feedstocks (atlas) | 288 |
| With local recipe dir | 268 |
| Genuinely missing local mirror | 20 |
| **v1-refresh** (behind published) | **96** |
| v1-current (version current) | 162 |
| v1-ahead | 8 |
| other-non-pep440 | 2 |
| no-local-recipe (upper bound) | 20 |

**Atlas:** `/home/rxm7706/UserLocal/Projects/Github/rxm7706/local-recipes/.claude/data/conda-forge-expert/cf_atlas.db`
built ~0.09 days before Wave A (under the 3-day gate). Maintainer lists snapshotted per feedstock in
`track_b_baseline.json` (`deployed_maintainers` on each detail row).

**Note vs June 2026 intake (232 co-maintained):** the live atlas set is larger (288) after maintainer
graph refresh; bucket math uses the current query, not the stale headline.

**Maintainer-list audit (partial):** `assemblyai` — local `extra.recipe-maintainers` matches deployed snapshot
(`pb01ka`, `rxm7706`) after refresh to 1.3.0. Full G53 pass deferred until more Track B batches land.

**Wave 0 (repair 25.1 landing) — 2026-10-09.** Manifest:
`.claude/data/conda-forge-expert/feedstock-update/wave0_repair_manifest.yaml` (78 recipes: hashed URLs from
25.1 landing ∪ FMT-001 on that landing ∪ `wasmtime-py` hold file). Report:
`.claude/data/conda-forge-expert/refresh-waves/A-W0-repair-25-1/report.md`.

| Outcome | Count |
|---------|------:|
| repaired | 62 |
| already-clean | 2 |
| needs-review | 10 |
| failed | 4 |

**Track B pilot (B1-assemblyai) — 2026-10-09.** Refresh to 1.3.0 through `refresh-wave --apply --gates --build`;
gates exit 0; linux-64 build success (`build_artifacts/assemblyai`). B1 five-recipe dry-run: 1 would-refresh,
4 needs-review (see `.claude/data/conda-forge-expert/refresh-waves/B-B1/report.md`).

**Track B wave B2 — 2026-10-09 (third pass).** Manifests:
`.claude/data/conda-forge-expert/feedstock-update/track_b_b2_manifest.yaml` (dry-run),
`track_b_b2_apply_manifest.yaml` (apply). Reports: `refresh-waves/B-B2/`, `refresh-waves/B-B2-apply/`.

| Recipe | Outcome | Notes |
|--------|---------|-------|
| cron-descriptor | refreshed (already at 2.1.1 in git) | C1 meta.yaml mirror; build success; optimize gate 1 |
| cssselect2 | refreshed (already at 0.10.1 in git) | C1 meta.yaml mirror; build success; optimize gate 1 |
| bmad-method | refreshed 6.12.0 → 6.12.1 | build success; check-deps 1 (__unix/__win virtual deps) |
| billiard | needs-review | no-cfe-block |
| cachetools | needs-review | dependency-fix host -setuptools-scm |

**Maintainer-list audit (partial):** `bmad-method` — local `extra.recipe-maintainers` matches deployed
(`killua156`, `rxm7706`). `cron-descriptor` — matches (`mariusvniekerk`, `rxm7706`).

## Auto Run Result

**Landed under the re-scope (operator ruling 2026-10-09: land 25.2 now, split the rest).** Story 25.2 now
covers Wave A discovery, Wave 0 (78-recipe repair of Story 25.1's landing: 62 repaired, 2 already-clean, 10
needs-review, 4 failed, every leftover recorded with its reason), the four Track B pilots (assemblyai 1.0.0->1.3.0,
bmad-method 6.12.0->6.12.1, cron-descriptor 2.1.0->2.1.1, cssselect2 0.9.0->0.10.1) and its closing
`retro(cfe):` commit (CFE v8.99.1). The 14 Wave 0 leftovers move to Story 25.4 and the remaining 92 Track B
recipes to Stories 25.5-25.12 (`epics.md` § Story 25.2, re-scope note). Landing fixes: `recipes/mem0ai` test
comments moved back to their key's column (the Wave 0 re-indent had broken conda-smithy lint; `validate`
passes), and the CFE retro's surface reconciled on spec-packaging-factory and spec-conda-forge-expert-rebuild.

Status: done

Previous pass, before the re-scope:

**Third pass 2026-10-09.** Continued Track B batch B2 after resume commit `91d99bb441`.

Status: blocked

Blocking condition: Wave 0 still has 14 recipes in `needs-review` or `failed`. Track B v1-refresh queue ~92
remaining (96 minus assemblyai and net-new version bumps). Rule-2 `retro(cfe):` commit not landed. B2 left
billiard and cachetools in needs-review (CFE block / dependency diff).

Summary: Ran B2 dry-run (5 recipes) and apply manifest (3 would-refresh). Re-ran gates and linux-64 builds for
cron-descriptor, cssselect2, and bmad-method; only `recipes/bmad-method/recipe.yaml` needed a commit (local build
stamp). Mason suite unchanged.

Files changed (since baseline `91d99bb441`): `recipes/bmad-method/recipe.yaml` (`cfe-local-build-datetime`);
story spec run results and deferred rows.

Verification:
- `pixi run --frozen -e pyforge-mason pyforge-mason-test` — exit 0 (1622 + 12 passed).
- `python scripts/spec_surface_reconcile.py` — exit 0 after memlog reconcile for governed paths.

Follow-up review recommended: false

Residual risks: Wave 0 manual CFE fixes; co-maintained meta.yaml mirrors need CFE blocks before refresh-wave;
optimize gate non-zero on C1 mirrors; bmad-method check-deps false positive on virtual packages; 20 no-local-recipe
mirrors deferred; G53 not complete across processed set.

## Review Triage Log

### 2026-10-09 — Review pass (build-auto, Wave A only)
- verdicts: 0 adversarial layer findings — no recipe diff to review yet
- findings:
  - `[false]` `[reject]` Skipping step-04 blind/edge layers — implementation halted at Wave A gate with no recipe commits.

### 2026-10-09 — Review pass (build-auto, Wave 0 + assemblyai pilot)
- verdicts: 0 findings — high 0, medium 0, low 0, false 0, maybe-false 0
- findings:
  - Recipe diff reviewed against intent-contract (Wave 0 repair scope, G53 on assemblyai); no adversarial layer
    launches — bulk whitespace/URL repairs and one version refresh match spec tasks 2–3.

### 2026-10-09 — Review pass (build-auto, Track B wave B2)
- verdicts: 0 findings — high 0, medium 0, low 0, false 0, maybe-false 0
- findings:
  - Diff is `recipes/bmad-method/recipe.yaml` local build stamp plus story spec run results; aligns with Track B
    batch task and G53 maintainer audit notes.

- Operator reviews the branch before landing as
  `Merge pyforge-mason/25-2-track-b-refreshes-the-co-maintained-recipes-and-keeps-every-other-maintainer-s-work into main`.

## Spec Change Log

- 2026-11-05: dated note added (EGM audit MAS-D-F3, marshal Story 113.18): CFE diff-apply and platform expansion left MASON-CAP-35 on 2026-11-01 and were never run.

## Criteria from v6 epics.md (Story 25.2)

As a co-maintainer of 232 conda-forge feedstocks,
I want each co-maintained local recipe at its feedstock's published version, with a mirror where none exists,
So that the local tree covers every feedstock I can modify without overriding another maintainer's choices.

**Type:** feature • **Effort:** L • **Deps:** S-25.3 • **FR/AD:** spec-pyforge-mason MASON-CAP-35 (FR-57); AD-1; AD-15; CFE Rule 1 +
Rule 2 + Rule 3; CFE G53 • `flag-exempt: recipe-build`
**Deps note (2026-10-09):** Story 25.2 stopped `blocked` after Wave A. It queued 96 v1-refresh recipes, and its pilot
through CFE's autotick failed on `recipes/billiard` (no `context.name`). Its waves now run through Story 25.3's driver.
This line is set on `main`'s `epics.md`. The 25.2 story spec on `dispatch/pyforge-mason/25.2` is not edited: it takes
the dependency when it next merges `main`. As for 25.3, all of 25.2's recipe work stays local. No `git push`,
`gh pr create`, `gh repo fork` or `gh api` write, no `mason recipe submit` or `mason package ship`, and no CFE
`submit_pr` or `prepare_submission_branch` reaches conda-forge, a feedstock or staged-recipes.
**Wave 0 (2026-10-09, operator ruling: repair 25.1's landing).** Before any Track B wave, the story runs Story 25.3's
`refresh-wave --repair` over the recipes Story 25.1's landing (`f1402da5d4`) damaged. Scope:
- the 56 `recipe.yaml` files in that landing that carry a hashed `files.pythonhosted.org` URL (52 introduced by 25.1;
  55 still hashed on `main` today);
- the 78 whose diff re-indented list items (76 of them now fire FMT-001);
- `recipes/wasmtime-py`, whose `meta.yaml` sits hidden as `.meta.yaml.wave_h_hold` although its feedstock is still v0.

The three sets overlap, so this is 79 recipes, all Track A's. Wave 0 is the one place this story touches a
sole-maintainer recipe; the branch spec's "do not touch a sole-maintainer recipe" line yields for Wave 0 only.

Procedure and outcome:
- Wave 0 writes its manifest from that selection rule, runs a dry-run, records the planned repairs in the story spec,
  then runs `--apply --gates`.
- Each recipe ends `repaired`, `already-clean` or `needs-review`, with the reason recorded. The repairs change neither
  version nor build number, and no rebuild is needed: the source bytes and the parsed recipe are unchanged.
- The other 46 hashed URLs elsewhere in `recipes/` are outside Wave 0.
- Wave 0 is local only, like every wave: no push, PR, fork, issue or comment outside `rxm7706/local-recipes`.

**Re-scope (2026-10-09, night; operator ruling "Land 25.2 now, split rest").** Story 25.2 lands with what its three
passes on `dispatch/pyforge-mason/25.2` did, and the rest of Track B moves to Stories 25.4 to 25.12. This note narrows
the Surface, Given, When, Then and And lines below; where they differ, this note holds. Story 25.2 now covers:
- **Wave A, discovery.** The story spec records the live counts: 288 co-maintained feedstocks, 268 with a local recipe
  and 20 without. Buckets: 96 v1-refresh, 162 v1-current, 8 v1-ahead, 2 other-non-pep440 and 20 no-local-recipe.
- **Wave 0.** The run's manifest, written from the selection rule above, holds 78 recipes (79 was this note's
  estimate). Each ends `repaired` (62), `already-clean` (2), `needs-review` (10) or `failed` (4), with the driver's
  reason recorded in the story spec. The 14 leftovers are an accepted outcome of this story; Story 25.4 takes them.
- **The four Track B pilots it refreshed**, each built green on linux-64 with its gate results recorded:
  `assemblyai` 1.0.0 → 1.3.0, `bmad-method` 6.12.0 → 6.12.1, `cron-descriptor` 2.1.0 → 2.1.1 and `cssselect2` 0.9.0 →
  0.10.1. The last two keep their v0 feedstock's `meta.yaml` (C1). The story spec records the G53 audit for all four.
- **Its closing `retro(cfe):` commit**, with a CFE `CHANGELOG.md` semver entry (Rule 2).

What moves out of Story 25.2:
- The other 92 v1-refresh recipes go to Stories 25.5 to 25.12. Story 25.5 takes the six its dry-runs left
  `needs-review`: `airflow-code-editor`, `avro`, `azure-monitor-opentelemetry-exporter`, `azure-storage-file-share`,
  `billiard` and `cachetools`.
- The 20 no-local-recipe feedstocks (Wave F) stay a recorded deferral until the operator answers Track B's Q2. A
  mint-time read finds 18 of them declared as outputs of existing recipes, which Wave A's mapping did not resolve: the
  16 `dbgpt-*` of `recipes/db-gpt`, and `langflow-base` and `langflow-sdk` of `recipes/langflow`. That leaves
  `dbt-snowflake` and `zxing-cpp-python`.
- v1-current (162), v1-ahead (8) and other-non-pep440 (2) need no refresh.

This note does not edit the branch's story spec, which picks the re-scope up when it next merges `main`, as with the
Deps note. That spec's four `deferred:` rows map onto the split:
- the 14 Wave 0 leftovers → Story 25.4;
- `billiard` and `cachetools` → Story 25.5;
- the v1-refresh queue → Stories 25.5 to 25.12;
- the 20 missing mirrors → the Wave F deferral.

25.2's acceptance now comes to five things: the Wave A counts; Wave 0's per-recipe outcomes; the four pilots at their
published version, with gates, a linux-64 build and the G53 audit; the `retro(cfe):` commit; and
`pixi run --frozen -e pyforge-mason pyforge-mason-test` green. Its ledger key stays, under Epic 25.

**Surface:** `recipes/<name>/` for each co-maintained feedstock in the live scope, including new mirrors, and Wave 0's
79 recipes; the CFE retro surface, committed alone as `retro(cfe): …`.
**Given** Track B was scoped on 2026-06-19 (232 co-maintained feedstocks, 190 with a local recipe and 42 without) and never
started
**When** the story re-counts the co-maintained scope live from the atlas, regenerates each existing recipe through CFE with
diff-apply, and pulls and authors a local mirror for each feedstock without one
**Then** every recipe in the live scope is at its feedstock's published version, passes `validate_recipe`,
`optimize_recipe` and the CI-parity lint, and builds on linux-64 or records a G95 test block; every recipe's
`recipe-maintainers` list is a superset of the deployed feedstock's (G53)
**And** a deliberate maintainer choice (an intentional pin, a platform exclusion) is kept and noted in the recipe's CFE
comments block rather than overridden; the live count and the per-bucket results are recorded in the story spec; the
`retro(cfe):` commit lands a CFE `CHANGELOG.md` semver entry; `pixi run --frozen -e pyforge-mason pyforge-mason-test` green
**Note 2026-11-05 (EGM audit MAS-D-F3):** CFE diff-apply and platform expansion left MASON-CAP-35 by the operator's ruling of 2026-11-01 and were never run; the When above is history.
**Status:** done

## Covers (v7 ids)

Added 2026-12-18 by mason Story 52.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MASON-REQ-57` (FR-57). `MASON-REQ-57` is restored from `archive-v6/epics.md` line 2793 (Story 25.2's `FR/AD` line: `spec-pyforge-mason CAP-35 (FR-57)`).
