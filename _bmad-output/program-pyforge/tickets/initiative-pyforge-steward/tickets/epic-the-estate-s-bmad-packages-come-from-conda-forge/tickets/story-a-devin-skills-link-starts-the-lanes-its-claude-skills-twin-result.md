---
title: "a `.devin/skills` link starts the lanes its `.claude/skills` twin starts"
ticket: 4
status: done
---

The entry covers `STEWRD-REQ-85` and `STEWRD-CAP-191`.

## Verification & AC Proof

In the commands, `$Q` is `~/.cache/pyforge-w46/when-quiet-ends.sh`, `$PY` is `.pixi/envs/pyforge-steward/bin/python`,
`$T` is `src/shared/packages/pyforge-steward/tests` and `$S` is `~/.cache/pyforge-w46/steward-173-4`. Red runs are on
the workflows of `b76c96ac` with the new tests in the tree; green runs are on the working tree then committed as
`96d0b1a9`, with `TMPDIR=$S/tmp`.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
|---|---|---|---|
| V1, the filter test fails on a filter that names one folder without its twin, and passes after | `$T/meta/test_skill_path_filters.py:251` (the test), `:226` (the twin links), `:233` (how each list is read), `:240` (the gaps) | `$Q $PY -m pytest $T/meta/test_skill_path_filters.py -q -p no:cacheprovider` | Red: `1 failed, 28 passed`, exit 1. Green: `29 passed`, exit 0 |
| V2, planted | `$T/meta/test_skill_path_filters.py:284` (eleven planted lists), `:290` (a planted array with a comment and a quoted entry), `:78` (an array's words are read with quotes removed and comments dropped) | the command of V1 | The planted cases are among the `29 passed` |
| V3, the trigger map test passes | `$T/meta/test_station_tests_trigger_map.py:2360` (what the new test reads from the root) | `$Q $PY -m pytest $T/meta/test_station_tests_trigger_map.py -q -p no:cacheprovider` | Red: `1 failed, 68 passed`, exit 1. Green: `69 passed`, exit 0 |
| V4, the preflight selects the same lanes for a link and its twin | `$T/unit/test_preflight_selection.py:1533`, `:1550` (four link names: `bmad-build`, which no skill of the tree has, and the skills `bmad-agent-po`, `conda-forge-expert`, `pyforge-scribe`) | `$Q $PY -m pytest $T/unit/test_preflight_selection.py -q -k devin_link -p no:cacheprovider` | Red: `4 failed, 116 deselected`, exit 1. Green: `4 passed, 116 deselected`, exit 0 |
| V4, the lanes by name | `$S/lanes.py`, a scratch script that calls `_select_for_a_link` of the file above for each folder | `$Q $PY $S/lanes.py` | Both listings are below |
| V5, the station tests' filters | `.github/workflows/pyforge-station-tests.yml:51`, `:124`, `:312`, `:342`, `:392`, `:422`, `:480`, `:509`, `:582`, `:669` | the command of V1 | `29 passed` |
| V5, the pip-install filters | `.github/workflows/pyforge-pip-install.yml:50`, `:52`, `:77`, `:79` | the command of V1 | `29 passed` |
| V5, the seed oracle filters | `.github/workflows/marshal-local-recipes-seed-oracle.yml:28`, `:58` | the command of V1 | `29 passed` |
| V6, what `.devin/` holds | `.devin/skills/` | `git ls-files .devin \| awk -F/ '{print $1"/"$2}' \| uniq -c` | `117 .devin/skills` |
| V7, the preflight's files and the CI-surfaces registry name neither folder | `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_ci.py:387` (the workflows are read at run time) | `grep -nE "\.claude\|\.devin" src/shared/packages/pyforge-steward/src/pyforge/steward/preflight*.py scripts/pre_push_preflight.sh docs/governance/ci-surfaces.yaml` | No line, exit 1 |

### Red runs

`test_skill_path_filters.py`, `assert gaps == {}` in `test_a_filter_that_fires_on_a_skill_link_fires_on_its_twin`.
With `-vv` the run names these fourteen lists, each with its count of links:

- `marshal-local-recipes-seed-oracle.yml` `on.pull_request.paths` and `on.push.paths`: 117 links each.
- `pyforge-pip-install.yml` `on.pull_request.paths` and `on.push.paths`: 22 links each.
- `pyforge-station-tests.yml` `on.pull_request.paths`, `on.push.paths`, `atlas_live_paths`, `doctor_live_paths`,
  `herald_live_paths`, `marshal_live_paths`, `mason_live_paths`, `scribe_live_paths`, `steward_live_paths` and
  `warden_live_paths`: 117 links each.

`test_station_tests_trigger_map.py`, last lines:

```
E         steward_live: read `.devin/skills` (from ROOT_HANDOFF_INPUTS[...test_skill_path_filters.py]); representative path `.devin/skills/api-and-interface-design`: the `changes` step left output `steward_live` false
E         steward_live: read `.devin/skills` (from ROOT_HANDOFF_INPUTS[...test_skill_path_filters.py]); representative path `.devin/skills/api-and-interface-design`: on.pull_request.paths does not match it
1 failed, 68 passed in 50.29s
```

`test_preflight_selection.py -k devin_link`, for each of the four link names:

```
E       At index 0 diff: ('detectors-ci', 'pyforge-guild') != ('target-version-check', 'pyforge-guild')
E       Right contains 11 more items, first extra item: ('pyforge-deps-test', 'pyforge-ci')
4 failed, 116 deselected in 3.85s
```

`lanes.py`, before:

```
bmad-build: .claude link 19 lanes, .devin link 8 lanes, equal: False
  only .claude: ['target-version-check', 'precommit-config-check', 'docs-site-install', 'pyforge-atlas-live-test', 'pyforge-doctor-live-test', 'pyforge-herald-live-test', 'pyforge-marshal-live-test', 'pyforge-mason-live-test', 'pyforge-scribe-live-test', 'pyforge-steward-live-test', 'pyforge-warden-live-test']
  only .devin: []
bmad-agent-po: .claude link 19 lanes, .devin link 8 lanes, equal: False
  only .claude: ['target-version-check', 'precommit-config-check', 'docs-site-install', 'pyforge-atlas-live-test', 'pyforge-doctor-live-test', 'pyforge-herald-live-test', 'pyforge-marshal-live-test', 'pyforge-mason-live-test', 'pyforge-scribe-live-test', 'pyforge-steward-live-test', 'pyforge-warden-live-test']
  only .devin: []
conda-forge-expert: .claude link 21 lanes, .devin link 10 lanes, equal: False
  only .claude: ['target-version-check', 'precommit-config-check', 'docs-site-install', 'pyforge-atlas-live-test', 'pyforge-doctor-live-test', 'pyforge-herald-live-test', 'pyforge-marshal-live-test', 'pyforge-mason-live-test', 'pyforge-scribe-live-test', 'pyforge-steward-live-test', 'pyforge-warden-live-test']
  only .devin: []
pyforge-scribe: .claude link 19 lanes, .devin link 8 lanes, equal: False
  only .claude: ['target-version-check', 'precommit-config-check', 'docs-site-install', 'pyforge-atlas-live-test', 'pyforge-doctor-live-test', 'pyforge-herald-live-test', 'pyforge-marshal-live-test', 'pyforge-mason-live-test', 'pyforge-scribe-live-test', 'pyforge-steward-live-test', 'pyforge-warden-live-test']
  only .devin: []
```

`lanes.py`, after:

```
bmad-build: .claude link 19 lanes, .devin link 19 lanes, equal: True
  only .claude: []
  only .devin: []
bmad-agent-po: .claude link 19 lanes, .devin link 19 lanes, equal: True
  only .claude: []
  only .devin: []
conda-forge-expert: .claude link 21 lanes, .devin link 21 lanes, equal: True
  only .claude: []
  only .devin: []
pyforge-scribe: .claude link 19 lanes, .devin link 19 lanes, equal: True
  only .claude: []
  only .devin: []
```

### Gates, the red one first

| Command | Exit | Last line |
|---|---|---|
| `$PY scripts/docs_github_workflows.py --check` | 1 | `[reference/github-workflows.md] STALE -- regenerate with the matching guild-tasks pixi task` |
| the same command with `--root` on a scratch git repository holding `b76c96ac`'s workflows, page and `docs/map.yaml` | 0 | `[reference/github-workflows.md] current` |
| `$Q $PY -m pytest $T/meta/test_skill_path_filters.py -q` | 0 | `29 passed` |
| `$Q $PY -m pytest $T/meta/test_station_tests_trigger_map.py -q` | 0 | `69 passed` |
| `$Q $PY -m pytest $T/unit/test_preflight_selection.py -q` | 0 | `120 passed` |
| `$Q $PY -m pytest $T/meta/test_workflow_path_filters_match.py -q` | 0 | `1 passed` |
| `$Q $PY -m pytest $T/meta/test_ci_twin_coverage.py -q` | 0 | `19 passed` |
| `$Q $PY -m pytest tests/scripts/test_station_tests_shard_counts.py -q` | 0 | `5 passed` |
| `$Q $PY -m pytest tests/scripts/test_workflows_and_scripts_do_what_they_name.py -q` | 0 | `26 passed` |
| `$Q pixi run --frozen -e pyforge-guild lint-types` | 0 | `[precommit-config] ok` |

`docs/reference/github-workflows.md` is the generated page this change made stale. It is not regenerated here.

## Not run or not verified

- Steward's two whole suites (`pyforge-steward-test`, `pyforge-steward-live-test`) and the other stations' suites.
- `detectors-ci`, `pr-preflight`, `spec_surface_check.py` and the `docs-currency-check` detector.
- `docs/how-to/recipe-testing-and-builds.md` names `pyforge-station-tests.yml` in its `sources:` and is stamped
  2026-12-24; whether `docs-currency-check` reports it was not measured.
- No workflow run on GitHub. The filters were read by `preflight_ci.filter_matches` and by `git ls-files`.
- `test_skill_path_filters.py` reads `on.<event>.paths`, `paths-ignore` and `<name>_paths=(` arrays. A pathspec
  written inline in a `git diff` command is not read by it.
- A `.claude/skills` link with no `.devin/skills` link of its name is not compared (`cf-atlas-legacy` and
  `.export-manifest.json`, by `diff` of the two `git ls-files` listings).
- The preflight selection was compared for four link names (three skills of the tree and `bmad-build`), each
  added. A removed link was not tried.

## Review

2026-12-24, one independent review at `97008e8e`: `FAIL (wording)`, code, tests and workflows found sound. Three
sentences corrected by the lead on the integration branch with the review's text: the docstring at
`test_preflight_selection.py:1551`, the four link names in this file, and the comment above the live arrays of
`pyforge-station-tests.yml`. The commit message of `96d0b1a9` keeps "four skills". `docs/reference/github-workflows.md`
regenerated after the merge with `pixi run -e pyforge-guild docs-github-workflows`.

Verdict: closed by the lead on 2026-12-24 under the operator's rule for a review that fails on wording alone (the steward Dream's entry "How the rest of the v7.3.0 effort is built"). The review that failed did not read the corrected sentences.
