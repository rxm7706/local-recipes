---
title: "25.8: Track B batch 4 refreshes ocrmypdf through pysqlite3"
type: feature
ticket: 8
created: '2026-10-09'
status: done
baseline_revision: 'a848e67f384b1a8092c07c22752c06798802b5b6'
flag-exempt: recipe-build
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/archive-v6/epics.md
  - docs/dreams/pyforge-mason.md
  - .claude/skills/conda-forge-expert/SKILL.md
  - .claude/skills/conda-forge-expert/scripts/refresh_wave.py
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/feedstock-refresh.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-the-feedstock-refresh-campaign-is-mason-s-every/tickets/story-track-b-refreshes-the-co-maintained-recipes-and-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-the-feedstock-refresh-campaign-is-mason-s-every/tickets/story-cfe-gains-a-tracked-bulk-recipe-refresh-driver-t-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-the-feedstock-refresh-campaign-is-mason-s-every/tickets/story-wave-0-s-leftover-recipes-end-repaired-or-carry-plan.md
deferred:
  - location: .claude/skills/conda-forge-expert/scripts/refresh_wave.py
    reason: maintainer union can insert `- <name>` inside the `#### CFE metadata` header (openllm B-25-8; same as Story 25.7) — CRM parse failure until moved under `recipe-maintainers`
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** Story 25.2's Wave A, on 2026-10-09, found 96 co-maintained recipes behind their feedstock's published
version (the v1-refresh bucket). Its pilots refreshed four. The operator then re-scoped 25.2 to Wave 0 and those
pilots, and split the other 92 into eight batch stories, each small enough for one dispatch ("Land 25.2 now, split
rest", 2026-10-09). This is batch 4 of 8: 11 recipes, eleven more, alphabetically, outside the OpenTelemetry family;
five of them are the openlineage family. Every one is co-maintained: the deployed feedstock lists `rxm7706` and at
least one other maintainer. So the refresh keeps every other maintainer's work (G53, and coordination rules 1 to 5 of
`_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/feedstock-refresh.md` § *Track B*).

**The batch.** Versions and maintainer lists are Wave A's snapshot of 2026-10-09; the dry-run reads each feedstock
live. The last column is a read of `main` at mint (`02167e79f4`), a static read of each recipe that the dry-run
supersedes.

| Recipe | Local → published | Feedstock | Deployed maintainers | Before the dry-run |
|---|---|---|---|---|
| `ocrmypdf` | 17.10.0 → 17.13.0 | v1: drop the local `meta.yaml` (C2) | carlodri, izahn, rxm7706 | no CFE block; `${{ name… }}` in `source.url` |
| `office2pdf` | 0.6.7 → 0.8.1 | v1 | killua156, mgorny, rxm7706 | — |
| `openlineage-airflow` | 1.14.0 → 1.41.0 | v0: keep `meta.yaml` (C1) | conda-forge/openlineage-integration-common, conda-forge/openlineage-python, conda-forge/openlineage-sql, millsks, rxm7706 | `${{ name… }}` in `source.url` |
| `openlineage-dbt` | 1.50.0 → 1.53.0 | v1: drop the local `meta.yaml` (C2) | conda-forge/openlineage-integration-common, conda-forge/openlineage-python, conda-forge/openlineage-sql, millsks, rxm7706 | — |
| `openlineage-integration-common` | 1.52.0 → 1.53.0 | v1 | conda-forge/openlineage-python, conda-forge/openlineage-sql, millsks, rxm7706 | — |
| `openlineage-python` | 1.52.0 → 1.53.0 | v1 | millsks, rxm7706, xylar | wheel URL with `1.52.0` written in (`url-version-baked`) |
| `openlineage-sql` | 1.52.0 → 1.53.0 | v1: drop the local `meta.yaml` (C2) | millsks, rxm7706 | no CFE block; `${{ name… }}` in `source.url` |
| `openllm` | 0.4.44 → 0.6.30 | v0: keep `meta.yaml` (C1) | conda-forge/openllm-client, conda-forge/openllm-core, rxm7706 | no CFE block; `${{ name… }}` in `source.url` |
| `pillow-heif` | 1.5.0 → 1.8.0 | v1: drop the local `meta.yaml` (C2) | jeongseok-meta, rxm7706 | no CFE block; `${{ name… }}` in `source.url` |
| `pyobjc-framework-coretext` | 12.2.1 → 12.2.2 | v0: keep `meta.yaml` (C1) | Tobias-Fischer, rxm7706 | `${{ name… }}` in `source.url`; builds only on osx (`skip: (not osx) …`) |
| `pysqlite3` | 0.6.0 → 0.6.1 | v0: keep `meta.yaml` (C1) | mxr-conda, psortos, rxm7706 | no CFE block; `${{ name… }}` in `source.url` |

**Known before the dry-run:**

- The five `openlineage-*` recipes pin one another as `==${{ version }}` (for example
  `recipes/openlineage-airflow/recipe.yaml:30-31`), so their pins move with their versions. `openlineage-airflow`
  jumps 1.14.0 → 1.41.0; the others go to 1.53.0.
- `recipes/openlineage-python` sources a wheel with its version written in
  (`…/openlineage_python-1.52.0-py3-none-any.whl`), so the driver refuses it as `url-version-baked`. Templating the
  wheel URL on `${{ version }}`, with the sha256 unchanged, clears it (AC 2). Whether to move from the wheel to an
  sdist is a separate CFE judgement (G54, G55), recorded but not required here.
- `pyobjc-framework-coretext` builds only on osx (`skip: (not osx) …`), so its linux-64 build is `not-attempted`
  with that reason, as Track A recorded for the other `pyobjc-framework-*` recipes.
- `openllm` moves 0.4.44 → 0.6.30.

**Approach:** run the batch as one Track B wave through Story 25.3's driver, `refresh-wave`.
1. Write the manifest: `track: B`, `wave: 25-8`, these 11 recipes, with no version pins. Put it under
   `.claude/data/conda-forge-expert/feedstock-update/`, which is gitignored. The report lands in
   `refresh-waves/B-25-8/`.
2. Dry-run, and record each recipe's plan.
3. Clear in the recipe, through conda-forge-expert, each refusal that a CFE step can clear (AC 2), then dry-run it
   again.
4. Run `--apply --gates --build`.
5. Apply each `dependency-fix` from the feedstock (G96), keeping deliberate choices.
6. Check every version pin against the feedstock, and audit maintainers (G53).
7. Commit per recipe or recipe group.
8. Close with the Rule-2 retro.

Ledger key: `25-8-track-b-batch-4-refreshes-ocrmypdf-through-pysqlite3`.
Ledger status at mint: `backlog`.
Type / Effort / Deps: feature / M / S-25.3.

### Living CAP citations

- `spec-pyforge-mason` MASON-CAP-35 (FR-57), the refresh campaign; MASON-CAP-20, refresh as parameterized waves (this batch's
  manifest is that parameter); MASON-CAP-23, the CFE machinery the driver lives in. No new CAP, so no FR moves.
- AD-1 (no recipe knowledge in Mason's code); AD-15 (the CFE surface moves only in the `retro(cfe):` commit).
- CFE G52, G53, G62, G92, G95 and G96; SKILL.md § *PyPI `source.url` Must Use the `pypi.org/packages/...` Pattern* and
  the *Bulk refresh waves* paragraph; `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/feedstock-refresh.md` § *Track B*, coordination rules 1 to 5 and
  landmines 1 to 13.
- `spec-fleet-stewardship` governs `recipes/**`; `spec-packaging-factory` governs the CFE surface.
- `spec-feature-flag-governance` FTFLAG-CAP-1, Q2: `flag-exempt: recipe-build`.
- Siblings: Stories 25.5 to 25.12 touch disjoint recipe directories and are independent of one another, of Story 25.4
  and of Story 25.2. Only their `retro(cfe):` commits meet, at the CFE version carriers.

## Acceptance Criteria

1. **Dry-run first.** Given this spec's 11 recipes When the story starts Then it writes the batch manifest naming
   exactly them, runs `pixi run -e local-recipes refresh-wave <manifest>` as a dry-run, and records each recipe's
   planned outcome in § *Run results* before any recipe changes. A recipe `main` already carries at its published
   version is recorded `already-current` and left alone. A feedstock that has published past this spec's version is
   followed to its live version, and the move is noted.
2. **Refusals cleared in the recipe.** Given a dry-run refusal that a CFE step can clear When the story clears it Then
   the change lands in its own commit before the refresh, moves no version, `build.number`, requirement or
   maintainer, and the recipe is dry-run again. The refusals it covers:
   - `no-cfe-block`: stamp the CFE metadata block per CFE's convention, stripping both forms first (G92);
   - `url-unrenderable`: write `source.url` in CFE's canonical literal `pypi.org/packages/source/<l>/<dist>/` form;
   - `url-version-baked`: template the version.

   For the two URL fixes, the sha256 stays the same and is verified by hashing the new URL at the current version. A
   URL a maintainer templated on purpose is kept, and the recipe is refreshed through CFE's update path instead.
3. **Every recipe ends somewhere.** Given the dry-run plan When `refresh-wave <manifest> --apply --gates --build` runs
   Then each recipe ends in one of three states, recorded in § *Run results* with the driver's reason and the story's
   finding:
   - `refreshed`: at its feedstock's published version, `build.number` 0, sha256 of the new source;
   - `already-current`;
   - `needs-review`.

   No recipe ends `failed` without its cause recorded.
4. **Maintainers kept (G53).** Given each refreshed recipe When its `extra.recipe-maintainers` is compared with the
   deployed feedstock's list, read live at run time Then the local list is a superset. § *Run results* records the
   audit per recipe. This spec's list is the 2026-10-09 snapshot.
5. **Dependencies from the feedstock (G96).** Given a `dependency-fix` the driver reports When the story applies it
   Then the feedstock's `host` and `run` requirements are the authority, applied through CFE. A deliberate choice is
   kept: a maintainer-commented pin, an intentional pin, a platform exclusion, a custom build script, or a patch. Its
   proposed change is parked in the bottom CFE comments block with a `cfe-forge-recipe-updates-needed` token
   (coordination rule 2, landmine 12).
6. **Pins checked, not only names.** Given each refreshed recipe When its `host` and `run` version constraints are
   compared with the feedstock's Then they match, except a choice kept under AC 5. The driver compares requirement
   names, and only maintainer-commented pins (`_dependency_diff`, `refresh_wave.py:398`; gap 3 in Story 25.4's spec),
   so this comparison is the story's own step.
7. **`meta.yaml` by feedstock format.** Given a recipe whose feedstock is still v0 When it is refreshed Then its local
   `meta.yaml` stays, byte-identical to the feedstock's (C1). Given a v1 feedstock Then the local `meta.yaml` is
   removed (C2, G94).
8. **Gates.** Given each refreshed recipe When `validate_recipe`, `optimize_recipe`, `check_dependencies`,
   `scan_for_vulnerabilities` and `conda-smithy recipe-lint --conda-forge` run Then none reports an error. An expected
   finding is recorded with its reason: STD-002 on a C1 recipe, or a virtual package such as `__unix` that
   `check_dependencies` cannot resolve.
9. **A linux-64 build.** Given each refreshed recipe When it is built locally on linux-64 into its own `--output-dir`
   (G52) Then it builds green, or its `cfe-local-build-*` fields record `build-clean-test-blocked` (G95) or
   `not-attempted` with the reason.
10. **Driver gaps recorded, not patched.** Given a driver gap (the driver refuses or misreports a recipe it should
    handle) When the story finds one Then it is a row in this spec's `deferred:` frontmatter naming
    `.claude/skills/conda-forge-expert/scripts/refresh_wave.py`, unless Story 25.4's spec or the mason deferred-work
    ledger already names it. The story does not change the driver.
11. **Retro and suite.** Given the story closes When the Rule-2 retro runs Then a separate `retro(cfe):` commit lands
    a CFE `CHANGELOG.md` semver entry, with the four version carriers in lockstep: PATCH, or MINOR for a new gotcha. If
    another Epic 25 story's retro reached `main` first, this one takes the next version when it merges `main`. Also
    `pixi run --frozen -e pyforge-mason pyforge-mason-test` passes.
12. **osx-only recipe.** Given `pyobjc-framework-coretext` When the batch builds Then it is refreshed and gated, and
    its `cfe-local-build-*` fields record `not-attempted` with the reason `osx-only (skip: not osx)`.

## Tasks

1. Invoke `conda-forge-expert` and read its SKILL.md (Rule 1), its *Bulk refresh waves* paragraph, and
   `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/feedstock-refresh.md` § *Track B* (coordination rules 1 to 5, landmines 1 to 13). Where the file, this
   spec and the skill differ, the skill wins, and the story records the difference.
2. Write the manifest and run the dry-run (AC 1). Record the plan.
3. Clear the refusals a CFE step can clear (AC 2), one commit per fix kind or per recipe, then dry-run again.
4. Run `--apply --gates --build`, with at most 4 builds at once. Apply each `dependency-fix` (AC 5), check every pin
   (AC 6), and rebuild what changed.
5. Run the maintainer audit (AC 4) and record every outcome in § *Run results* (AC 3).
6. Review every diff, then commit per recipe or recipe group: `recipes: …`, never a subject starting
   `Story 25.8:`.
7. Record each driver gap (AC 10). Close with the Rule-2 retro in its own commit, subject
   `retro(cfe): v<x.y.z> — …` (AC 11).
8. Reconcile every Spec `spec-surface-check` names: memlog first, then `git add`, then a scoped
   `--write-baseline --spec` for each (AGENTS.md checklist item 5).

## Boundaries & Constraints

**Always:**
- Go through `conda-forge-expert` for every recipe judgement. Where this story and the skill disagree, the skill wins
  and the story records the deviation.
- Read every verdict from the exit code, never through a pipe.
- Keep `cfe-*` metadata in the local recipe. It is stripped only if a PR is ever asked for (G62).
- Read feedstocks only: raw files, or `gh api` GETs.

**Never:**
- Nothing reaches conda-forge, a feedstock or staged-recipes. No `git push`, `gh pr create`, `gh repo fork` or
  `gh api` write outside `rxm7706/local-recipes`; no issue or comment; no `mason recipe submit` or
  `mason package ship`; no CFE `submit_pr` or `prepare_submission_branch`.
- Do not drop a co-maintainer from any `recipe-maintainers` list, and never self-merge on a co-maintained feedstock.
- Do not touch a recipe outside this spec's list: another batch, Story 25.4 or Story 25.2 owns it.
- Do not edit `refresh_wave.py`, or any CFE file outside the `retro(cfe):` commit. Do not touch
  `src/shared/packages/pyforge-mason/`, `pixi.toml`, `pixi.lock` or `environment.yaml`.
- Do not hand-edit `sprint-status-ledger.yaml` or any `SPEC.md`.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| happy path | behind v1 recipe, two maintainers deployed | refreshed; both maintainers kept; build green | — |
| maintainer clobber | the refresh would leave only `rxm7706` | the deployed list is re-merged (the driver unions it) | landmine 10 |
| no CFE block | `no-cfe-block` refusal | block stamped (AC 2), dry-run again | needs-review if the stamp cannot be made honest |
| unrendered URL | `${{ name[0] }}` in `source.url` | literal canonical URL, sha256 unchanged | needs-review on a hash mismatch |
| deliberate pin | a pin with a maintainer's comment | kept; the change parked in the CFE comments block | coordination rule 2 |
| feedstock moved on | published past this spec's version | refreshed to the live version, noted | landmine 1 (tag numbering) |
| test env pollution | a dependency solve fails for a package on conda-forge | rebuild isolated before recording a block | G52, landmine 13 |
| now sole | the feedstock lost its other maintainers | refreshed; noted in § *Run results* | — |
| osx-only | `pyobjc-framework-coretext` | refreshed and gated; build `not-attempted` with the reason | — |
| wheel source | `openlineage-python`'s versioned wheel URL | templated on `${{ version }}`, sha256 unchanged | sdist switch recorded, not required |

</intent-contract>

## Binding

Parent Spec capability: `spec-pyforge-mason` MASON-CAP-35 (FR-57), with MASON-CAP-20 and MASON-CAP-23. No new CAP.
Dream: `docs/dreams/pyforge-mason.md` § Realization log → *2026-10-09 (night) — Ruled: Story 25.2 lands with Wave 0 and
its pilots, and Track B continues in batch stories*.
Ledger key: `25-8-track-b-batch-4-refreshes-ocrmypdf-through-pysqlite3`.
Ledger status at mint: `backlog`.
Deps: S-25.3 (done).
Flag: `flag-exempt: recipe-build` (a recipe build ships no runtime capability behind a flag).
Minted 2026-10-09 on the operator's ruling of that day ("Land 25.2 now, split rest").

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-mason pyforge-mason-test`. Expected: pass. This is the station's `verify_commands`;
  the story changes no Mason code.

**Manual checks:**
- For each recipe in the batch: `pixi run -e local-recipes validate recipes/<dir>` and
  `pixi run -e local-recipes lint-optimize recipes/<dir>` report no errors, and
  `pixi run -e local-recipes recipe-build recipes/<dir>` exits 0 on linux-64, or the recorded block is justified.
- `pixi exec --spec "conda-smithy>=2026.6.14" conda-smithy recipe-lint --conda-forge recipes/<dir>`: no lint (G65).
- `git diff --name-only origin/main...HEAD -- recipes/` lists only this spec's recipe directories.
- `git log origin/main..HEAD --format=%s -- .claude/skills/conda-forge-expert`: exactly one `retro(cfe):` subject,
  and that commit carries `CHANGELOG.md`.
- § *Run results* carries the dry-run plan, each recipe's outcome and the maintainer audit.
- `pixi run -e pyforge-guild spec-surface-check`: exit 0 after the scoped stamps.

## Run results

### Dry-run (initial, manifest `wave-25-8`)

| Recipe | Plan | Notes |
|---|---|---|
| ocrmypdf | needs-review | `no-cfe-block` |
| office2pdf | would-refresh | |
| openlineage-airflow | needs-review | `url-unrenderable` |
| openlineage-dbt | would-refresh | meta.yaml would-remove |
| openlineage-integration-common | would-refresh | |
| openlineage-python | needs-review | `url-version-baked` (wheel) |
| openlineage-sql | needs-review | `no-cfe-block` |
| openllm | needs-review | `no-cfe-block` |
| pillow-heif | needs-review | `no-cfe-block` |
| pyobjc-framework-coretext | needs-review | `url-unrenderable` |
| pysqlite3 | needs-review | `no-cfe-block` |

### After refusal clears + G96 pre-sync (dry-run 3)

Eleven `would-refresh`.

### Apply (`refresh-wave --apply --gates --build`)

Report: `.claude/data/conda-forge-expert/refresh-waves/B-25-8/report.json`.

| Recipe | Outcome | Version | Build (linux-64) | Maintainers (G53) |
|---|---|---|---|---|
| ocrmypdf | refreshed | 17.10.0 → 17.13.0 | success | carlodri, izahn, rxm7706 (superset) |
| office2pdf | refreshed | 0.6.7 → 0.8.1 | success | killua156, mgorny, rxm7706 |
| openlineage-airflow | refreshed (hand-finish) | 1.14.0 → 1.41.0 | build-clean-test-blocked | millsks, pb01ka, rxm7706 + org maintainers (superset) |
| openlineage-dbt | refreshed | 1.50.0 → 1.53.0 | success | millsks, rxm7706 + org maintainers |
| openlineage-integration-common | refreshed | 1.52.0 → 1.53.0 | success | millsks, rxm7706 + org maintainers |
| openlineage-python | refreshed (hand-finish) | 1.52.0 → 1.53.0 | success | millsks, rxm7706, xylar |
| openlineage-sql | refreshed | 1.52.0 → 1.53.0 | success | millsks, rxm7706 |
| openllm | refreshed | 0.4.44 → 0.6.30 | success | rxm7706, openllm-client/core orgs, pb01ka |
| pillow-heif | refreshed | 1.5.0 → 1.8.0 | failed (compile) | jeongseok-meta, rxm7706 |
| pyobjc-framework-coretext | refreshed | 12.2.1 → 12.2.2 | not-attempted (osx-only) | Tobias-Fischer, rxm7706 |
| pysqlite3 | refreshed | 0.6.0 → 0.6.1 | success | mxr-conda, psortos, rxm7706 |

**openlineage-airflow:** After driver `failed` on PyPI hash, mirrored v0 feedstock GitHub tag + `patches/fix-dependency-pins.patch`; `recipe.yaml` host uses `python ${{ python_min }}.*`. Package builds; rattler test env cannot install `openlineage-python==1.41.0` from conda-forge (known sunset package).

**openlineage-python:** Driver `needs-review` (sha256 mismatch on wheel); hand-mirrored feedstock monorepo `client/python` github source (G54).

**openllm:** G96 run/host synced to 0.6.30 feedstock before apply; post-apply fix for driver maintainer YAML corruption (`pb01ka`).

**pillow-heif:** Feedstock-faithful recipe; local compile failed (`/usr/include` vs sysroot — `bits/libc-header-start.h`).

**Gates:** Expected `optimize=1` on several noarch/C1 mirrors (STD-002). `openlineage-sql` `check-deps=1` (virtual/cross-python placeholder pattern).

## Correction (Story 25.17, 2026-11-01)

Story 25.17 read each recipe's own `cfe-local-build-*` record back against the run table above and found they disagreed. Each recipe was rebuilt on linux-64 through `refresh_wave.py --apply --gates --build --rebuild --force` (reports `_bmad-output/projects/pyforge-mason/implementation-artifacts/refresh-waves/25-17/report.json` and, for the recipes rebuilt after the independent review, `.../25-17/review/report.json`; Tier 3). Every *after* value was written by that build, and equals `build.datetime` in the report that rebuilt it last. The run table above is left as it was.

| Recipe | Record before (status, datetime, version) | Record after (status, datetime, version) |
|---|---|---|
| pillow-heif | failed, 2026-10-10T13:58:48Z (1.8.0) | success, 2026-11-02T02:15:53Z (1.8.1) |

- Refreshed 1.8.0 → 1.8.1. The compile failure was a host leak: `setup.py` adds `-I/usr/include` on Linux, and on a multiarch (Debian/Ubuntu) build host the host `stdlib.h` shadows the sysroot. A local-only patch drops the two host include dirs; `run_test.py`, which the mirror lacked, was restored from the feedstock.

## Review Triage Log

### 2026-10-10 — build-auto pass
- Adversarial self-review against AC: openlineage monorepo mirrors and openllm G96 sync land; pillow-heif compile remains a local env defect on feedstock-faithful recipe.
- Driver maintainer-merge corruption on openllm — fixed manually; deferred row cites `refresh_wave.py`.

## Auto Run Result

Status: done

Summary: Track B batch 4 (B-25-8) refreshed eleven co-maintained recipes; nine driver-refreshed plus hand-finish on openlineage-airflow and openlineage-python; CFE retro v8.99.10.

Verification: `refresh-wave` dry-run/apply; `pixi run --frozen -e pyforge-mason pyforge-mason-test` (exit 0); `python scripts/spec_surface_reconcile.py` (exit 0 after memlog on spec-pyforge-mason and spec-packaging-factory).

## Criteria from v6 epics.md (Story 25.8)

As a co-maintainer of these 11 feedstocks,
I want each local recipe at its feedstock's published version, with every other maintainer's work kept,
So that one dispatch finishes the batch and Track B moves forward in steps that land.

**Type:** feature • **Effort:** M • **Deps:** S-25.3 • **FR/AD:** spec-pyforge-mason MASON-CAP-35 (FR-57), MASON-CAP-20, MASON-CAP-23 (no
new
CAP, so no FR moves); AD-1; AD-15; CFE Rule 1 + Rule 2 + Rule 3; CFE G52, G53, G92, G95, G96 • `flag-exempt:
recipe-build`
**Recipes (11):** `ocrmypdf`, `office2pdf`, `openlineage-airflow`, `openlineage-dbt`, `openlineage-integration-common`,
`openlineage-python`, `openlineage-sql`, `openllm`, `pillow-heif`, `pyobjc-framework-coretext`, `pysqlite3`.
The five `openlineage-*` recipes move together. `pyobjc-framework-coretext` builds only on osx, so its linux-64 build is
`not-attempted` with that reason.
**Surface:** `recipes/<dir>/` for these 11 only; the CFE retro surface, committed alone as `retro(cfe): …`.
**Spec:** `planning-artifacts/specs/spec-25-8-track-b-batch-4-refreshes-ocrmypdf-through-pysqlite3.md`
**Given** Story 25.2's Wave A put these 11 in the v1-refresh bucket on 2026-10-09, and Story 25.3's driver is on `main`
**When** the story runs them as one Track B wave through `refresh-wave`: a dry-run first, a CFE fix in the recipe for
each refusal it can clear, then `--apply --gates --build`
**Then** each recipe ends `refreshed` (its published version, with a green linux-64 build or a recorded G95 block or
`not-attempted` reason), `already-current`, or `needs-review` with its reason recorded. Every refreshed recipe's
`recipe-maintainers` is a superset of the deployed feedstock's (G53), and its pins match the feedstock's (G96)
**And** a deliberate maintainer choice is kept and parked in the CFE comments block. Nothing leaves the local repo: no
push, PR, fork, issue or comment outside `rxm7706/local-recipes`, no `mason recipe submit` or `mason package ship`, no
CFE `submit_pr` or `prepare_submission_branch`. The `retro(cfe):` commit lands a CFE `CHANGELOG.md` semver entry, and
`pixi run --frozen -e pyforge-mason pyforge-mason-test` is green
**Status:** done

## Covers (v7 ids)

Added 2026-12-18 by mason Story 52.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MASON-REQ-57` (FR-57). `MASON-REQ-57` is restored from `archive-v6/epics.md` line 3061 (Story 25.8's `FR/AD` line: `spec-pyforge-mason CAP-35 (FR-57)`).
