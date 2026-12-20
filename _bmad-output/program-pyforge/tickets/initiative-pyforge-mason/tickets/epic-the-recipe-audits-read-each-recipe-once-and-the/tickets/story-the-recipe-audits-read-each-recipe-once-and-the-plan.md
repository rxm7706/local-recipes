---
title: '48.1: The recipe audits read each recipe once, and the meta suite runs under xdist'
type: chore
ticket: 1
created: '2026-11-26'
status: done
story: 48-1-the-recipe-audits-read-each-recipe-once-and-the-meta-suite-runs-under-xdist
spec: spec-pyforge-mason
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'pixi.toml'
  - '.claude/skills/conda-forge-expert/tests/meta/test_recipe_yaml_parse_audit.py'
  - '.claude/skills/conda-forge-expert/tests/meta/test_split_distribution_run_deps.py'
  - '.claude/skills/conda-forge-expert/tests/_recipe_trees.py'
  - '.claude/skills/conda-forge-expert/CHANGELOG.md'
  - '.claude/skills/conda-forge-expert/SKILL.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/archive-v6/epics.md
  - docs/dreams/pyforge-mason.md
  - docs/dreams/pyforge-steward.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** `test-ci-meta`, the PR lane of the CFE regression net, is one pytest process: 79 s alone for `7790 passed, 7 skipped`, 209 to 291 s inside a full preflight, 155 s as the `cfe-meta` job. Four tests each parse every one of 7,566 `recipe.yaml` files with PyYAML's pure-Python loader, about 13 s a pass (52.6 s summed); the C loader parses them all in 1.4 s.

**Approach:** Give the audits that need a recipe's parsed document one shared parse per file, made by `yaml.CSafeLoader` where libyaml is built in and `yaml.SafeLoader` otherwise, with the parse error kept beside the file that raised it. Pass `-n auto --dist loadgroup` in the task. The parse audit (`test_all_recipe_yaml_parse`) still reads every recipe with `yaml.safe_load` and fails when the shared parse disagrees with it; the duplicate-key audit's strict loader is built on the same C loader.

Ledger key: `48-1-the-recipe-audits-read-each-recipe-once-and-the-meta-suite-runs-under-xdist`.

### Living CAP citations

- spec-pyforge-steward:STEWRD-CAP-175 (the preflight and a PR's CI answer within a measured budget; realized here, no text change in this station's Spec).
- No AD moves.

## Boundaries & Constraints

**Always:**
- Read every verdict from its exit code, never through a pipe.
- Measure before and after with the harness that measured the baseline.
- Invoke the `conda-forge-expert` skill before the edit and close with its retro and a CHANGELOG entry.
- Keep each audit's failure message naming the files it names today.

**Never:**
- Never delete, skip or re-mark a test to gain time.
- Never drop a recipe from an audit.
- Never move the full net (`test-ci`).

## Acceptance Criteria

**Given** the lane on one process
**When** the audits share one parse per file and the lane runs under xdist
**Then** it passes with the same passed and skipped counts
**And** it takes under 30 s alone on 16 threads

- **AC1 — The lane passes with the count it had.** Expected: exit 0, `7790 passed, 7 skipped` plus the tests this story adds.

  ```bash
  pixi run --frozen -e pyforge-guild test-ci-meta
  ```

</intent-contract>

## Evidence (2026-11-26)

Standalone `test-ci-meta`: 80.3 s wall, 77 CPU-seconds. `test_no_crm_sentinel_keys_in_recipe_yaml` 13.2 s, `test_no_duplicate_mapping_keys_anywhere` 13.2 s, `test_no_noarch_python_recipe_depends_on_the_wrong_half` 13.2 s, `test_all_recipe_yaml_parse` 13.0 s. Loader bench over 7,566 recipes: `CSafeLoader` 1.42 s, `safe_load` about 15.3 s.

## Review round (2026-11-26)

The independent review held two findings. The shared parse was keyed by size and modification time, which serves a stale tree for a same-size rewrite inside one clock tick; it is keyed by a hash of the file's bytes. The split-distribution audit skipped a recipe on any parse exception where it used to skip only a YAML error; it skips only a YAML error again and raises anything else.

## Criteria from v6 epics.md (Story 48.1)

As the operator waiting on `test-ci-meta` and the `cfe-meta` job,
I want the audits that need every recipe's parsed document to share one parse per file, and the lane to run under xdist,
So that the lane stops parsing 7,566 recipes four times on one core.

**Type:** chore • **Effort:** S • **Deps:** steward 117.8, steward 117.16 • **FR/AD:** spec-pyforge-steward:STEWRD-CAP-175 (realized here; no text change in this station's Spec); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `pixi.toml` (the `test-ci-meta` task), `.claude/skills/conda-forge-expert/tests/meta/test_recipe_yaml_parse_audit.py`, `.claude/skills/conda-forge-expert/tests/meta/test_split_distribution_run_deps.py`, `.claude/skills/conda-forge-expert/tests/_recipe_trees.py` (new), `.claude/skills/conda-forge-expert/CHANGELOG.md`, `.claude/skills/conda-forge-expert/SKILL.md`
**Spec:** `planning-artifacts/specs/spec-48-1-the-recipe-audits-read-each-recipe-once-and-the-meta-suite-runs-under-xdist.md`
**Given** `d039bc7de3`, where `pytest .claude/skills/conda-forge-expert/tests/meta -q` takes 79 s for `7790 passed, 7 skipped` on one process, 52.6 s of it in four tests that each `yaml.safe_load` every `recipe.yaml`
**When** those audits read one shared parse per file, made by the C safe loader where libyaml is built in, and the task passes `-n auto --dist loadgroup` (steward Story 117.16 puts `pytest-xdist` in the Guild environment)
**Then** the lane passes with the same passed and skipped counts and takes under 30 s alone on 16 threads
**And** a test holds that the shared parse equals `yaml.safe_load` on every recipe that parses, and reports the same files as unparseable
**Status:** done
