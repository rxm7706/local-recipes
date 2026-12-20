---
title: "76.3: The ledger query's flags fold into the one tree and evaluate through OpenFeature"
type: feature
ticket: 3
created: '2026-09-28'
status: done
baseline_revision: '628f5e4ede4c7868204306bed6aafc72c561b52f'
review_loop_iteration: 0
followup_review_recommended: false
flag-exempt: flag-infrastructure
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md
  - src/shared/packages/pyforge-steward/src/pyforge/steward/sprint_ledger_query.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/glass.py
  - src/shared/packages/pyforge-core/src/pyforge/core/flags.py
  - src/platform/config/flags.json
  - src/platform/config/flag-overlays.json
  - .claude/skills/bmad-sprint-ledger-query/SKILL.md
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** canopy:AD-11 says "Two trees is a review-blocking finding". Steward has a second one.
`sprint_ledger_query.eval_flag` (Story 65.1) resolves a flag from the CLI `--flag name=value` override, then the
`FLAGS_<NAME>` environment variable, then `<repo-root>/.steward/flags.json`, then a default, with no SDK. Six flags ride
it, all default off: `enable_postgres_sync`, `enable_dossier_export`, `enable_vizro_dataset`, `enable_herald_facts` and
`enable_jira_github_matrix` in `sprint_ledger_query.py`, and `enable_glass_export` in `glass.py` (Story 61.3), which
imports `eval_flag`. The Guild's Spec rules environment variables out as a provider and requires that `sprint_ledger_query`
evaluates through OpenFeature (`spec-feature-flag-governance` FTFLAG-CAP-5).

**Approach:**

- The six flags become keys of the one tree, with `on` / `off` variants, `defaultVariant: off`, overlay values `off` in all
  three environments (today's behaviour), and Story 76.2's metadata (`owner: steward`; `story` the 65.1 or 61.3 ledger key;
  `created` the landing date; empty clock):
  `pyforge.steward.ledger_query_postgres_sync`, `pyforge.steward.ledger_query_dossier_export`,
  `pyforge.steward.ledger_query_vizro_dataset`, `pyforge.steward.ledger_query_herald_facts`,
  `pyforge.steward.ledger_query_jira_github_matrix`, `pyforge.steward.glass_export`.
- `pyforge.core.flags.read_boolean` (Story 75.1's reader, per-environment since Story 76.1) evaluates the rendered tree
  through OpenFeature's in-process FILE provider (`openfeature.contrib.provider.flagd`, `ResolverType.FILE`, as
  `django_pyforge.flags.configure_file_provider` does), importing OpenFeature function-locally. The four OpenFeature
  packages the platform features already pin (`openfeature-sdk`, `openfeature-flagd-api`, `openfeature-flagd-core`,
  `openfeature-provider-flagd`, `pixi.toml:242-245`, with their channel rule, canopy:AD-16) join the `pyforge-guild` and
  `pyforge-steward` features; the Guild's cold size is re-measured against STEWRD-CAP-5's 2 GB bound and recorded; `pixi.lock` is
  re-solved and `environment.yaml` regenerated. `steward keys exec`'s flag (Story 75.1) evaluates through it too.
- `eval_flag` reads each flag through `pyforge.core.flags.read_boolean`. The `FLAGS_<NAME>` layer and the
  `.steward/flags.json` path (`_FLAGS_RELATIVE_PATH`, `_default_flags_file`, the `flags_file_path` fallback) are removed.
- `--flag name=value` stays: an explicit per-invocation override that persists nothing and is not a provider. It accepts
  the tree keys; the old short names map to them through one table in `sprint_ledger_query.py`, so existing invocations in
  the skill keep working.
- A flag the reader cannot evaluate (OpenFeature absent, no tree) reads as off with a named WARN on stderr — the gated
  formatter refuses as it does today — never as on.
- `flag_off_message` names the tree key and how to turn it on (the overlay, or `--flag`).
- The two `pixi.toml` task descriptions that name `FLAGS_<NAME>` and `.steward/flags.json` (`sprint-ledger-query`,
  `sprint-ledger-postgres-sync`) are rewritten; `docs/how-to/pixi-tasks.md` follows;
  `.claude/skills/bmad-sprint-ledger-query/SKILL.md` documents the tree keys, and every Quick Invocation still runs verbatim
  (STEWRD-CAP-149).
- A steward meta-test reds any module under `src/pyforge/steward/` that reads `.steward/flags.json` or a `FLAGS_`
  environment variable.

Ledger key: `76-3-the-ledger-query-s-flags-fold-into-the-one-tree-and-evaluate-through-openfeature`.
Ledger status (do not edit the ledger): `backlog`.
Type / Effort / Deps: feature / M / S-76.1, S-76.2.

### Living CAP citations

- `spec-feature-flag-governance` FTFLAG-CAP-5 ("Steward's `.steward/flags.json` folds into the one tree"; "`sprint_ledger_query`
  evaluates through OpenFeature"); its non-goal "environment variables as a provider".
- canopy:AD-11 (one tree; amended 2026-09-28).
- `spec-pyforge-steward` STEWRD-CAP-146..149 (Story 65.1's flags, the formatters they gate, STEWRD-CAP-149's verbatim-invocation rule);
  STEWRD-CAP-141 (Story 61.3's glass export).

## Acceptance Criteria

- Given the tree with the six keys off When each gated formatter (`static-dossier`, `herald-facts`, `atlas-dataset`, `sync-matrix`, `jira-csv`, `github-json`), the Postgres sync and the glass export run Then each refuses as today, naming its tree key, with exit codes unchanged
- Given two flagd trees, the key on and off When a gated formatter runs through `pyforge.core.flags` Then ON produces the payload and OFF refuses
- Given `FLAGS_ENABLE_DOSSIER_EXPORT=true` in the environment and the key off in the tree When `static-dossier` runs Then it refuses (the environment is no longer a provider)
- Given a `.steward/flags.json` turning a flag on and the key off in the tree When the formatter runs Then it refuses (the file is read by nothing)
- Given `--flag enable_dossier_export=true` or `--flag pyforge.steward.ledger_query_dossier_export=true` When `static-dossier` runs Then it produces the payload and writes nothing to any flag file
- Given OpenFeature absent When a gated formatter runs Then it refuses with a named WARN, never producing the payload
- Given the steward package When the meta-test runs Then no module reads `.steward/flags.json` or a `FLAGS_` variable
- Given the skill's Quick Invocations When each runs verbatim Then each succeeds or refuses exactly as documented
- Given a tree key on and off When `pyforge.core.flags.read_boolean` evaluates it Then OpenFeature's FILE provider produced the value (a test stubs the provider and sees it called), and it agrees with the host's evaluation of the same rendered tree
- Given `pixi run -e pyforge-guild python -c "import openfeature"` When it runs Then it exits 0, and the Guild's cold install stays under 2 GB, recorded in the story
- Given the change When `pixi run --frozen -e pyforge-steward pyforge-steward-test` runs Then it passes

## Boundaries & Constraints

**Always:**
- Read flags only through `pyforge.core.flags`; keep stdout payload-only and diagnostics on stderr (STEWRD-CAP-146..149).
- Keep `read_boolean`'s fleet-wide contract (Story 75.1: signature, resolution order, OFF/absent semantics, the Q3
  helpers) unchanged: OpenFeature replaces how a present key is evaluated, never what an absent or disabled one reads.
- Keep every gated formatter's exit code and refusal shape; only the source of truth changes.
- Reconcile every Spec `spec-surface-check` names (`spec-pyforge-core` for `pyforge-core`; the Specs that govern
  `pixi.toml` and `pixi.lock`), then stamp each scoped with `--spec`.
- `pixi.toml` and `pixi.lock` change: run `pixi run -e pyforge-guild pyforge-station-tests` before pushing; a Guild over
  2 GB stops the story (STEWRD-CAP-5's bound is never raised here).
- Edit `pixi.toml` and re-lock with `pixi lock`; never `pixi add` or `pixi update`.

**Never:**
- Do not keep an environment-variable or file layer "for compatibility"; that is the second tree this story removes.
- Do not turn any of the six flags on in any environment here.
- Do not hand-edit `sprint-status-ledger.yaml` or any `SPEC.md`.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| tree off | key `off` | formatter refuses, naming the key | exit as today |
| tree on | key `on` (test tree) | payload | — |
| env var set | `FLAGS_…=true`, tree off | refuses | — |
| stale file | `.steward/flags.json` on, tree off | refuses | — |
| CLI override | `--flag <short or tree key>=true` | payload; nothing persisted | — |
| no OpenFeature | reader unavailable | refuses | named WARN |

</intent-contract>

## Source

Contract authored from `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md` STEWRD-CAP-5 and its Non-goals, and the
`spec-pyforge-steward` memlog notes of 2026-09-28 (night) recording Epic 76's shape and the CLI reader.

## Binding

Parent Spec capability: `spec-feature-flag-governance` FTFLAG-CAP-5 (the Guild's Spec; no station CAP or FR is minted).
Dream: `docs/dreams/feature-flag-governance.md`.
Ledger key: `76-3-the-ledger-query-s-flags-fold-into-the-one-tree-and-evaluate-through-openfeature`.
Ledger status at mint: `backlog`.
Deps: S-76.1 (the rendered tree the reader reads), S-76.2 (the metadata the six keys carry). Story 75.1, which adds the
reader, precedes 76.1.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` — expected: pass (the station's `verify_commands`).

**Manual checks:**
- ON/OFF: the formatter tests write two flagd trees (key on, key off), the way
  `src/platform/tests/test_openfeature_file_flags.py` does, until the testing-kit fixture of `spec-feature-flag-governance`
  STEWRD-CAP-4 lands.
- `pixi run --frozen -e pyforge-guild pytest src/shared/packages/pyforge-core/tests/unit/test_flags.py -q` — expected: pass.
- `pixi run -e pyforge-guild pyforge-station-tests` — expected: pass (`pixi.toml` and `pixi.lock` changed).
- A cold `pixi install -e pyforge-guild` measured with `du -sm`, recorded against STEWRD-CAP-5's 2 GB bound.
- `pixi run --frozen -e pyforge-guild sprint-ledger-query -- --format static-dossier` — expected: refuses naming
  `pyforge.steward.ledger_query_dossier_export`; with `-- --flag pyforge.steward.ledger_query_dossier_export=true` it writes
  the payload.
- `pixi run -e pyforge-guild detectors-ci` — expected: no new findings.

## Review Triage Log

### 2026-10-09 — Review pass
- verdicts: 3 findings — high 0, medium 0, low 1, false 2, maybe-false 0
- findings:
  - `[low]` `[reject]` OpenFeature deps live in a shared `openfeature-file-eval` pixi feature rather than duplicated inside `[feature.pyforge-steward.dependencies]` — protobuf 7 vs dagster would break `pyforge-container`; `-e pyforge-steward` and `-e pyforge-guild` both compose the feature and satisfy STEWRD-CAP-5 import proof.
  - `[false]` `[reject]` Legacy `--flag` short names would not open formatters — verified `eval_flag` resolves `_TREE_TO_LEGACY` for duty gate checks.
  - `[false]` `[reject]` OpenFeature would bypass WARN semantics on missing keys — verified structural pre-check runs before FILE evaluation.

## Auto Run Result

Status: done

Summary: Six steward ledger-query flags and `pyforge.steward.glass_export` joined `src/platform/config/flags.json` (off everywhere). `eval_flag` and `read_boolean` read the one tree; CLI `--flag` short names still work. OpenFeature FILE provider evaluates after structural validation.

Files changed:
- `src/platform/config/flags.json`, `flag-overlays.json` — six new keys, overlays off in dev/staging/production
- `pyforge/core/flags.py`, `tests/unit/test_flags.py` — OpenFeature FILE evaluation + shipped-tree clocks
- `pyforge/steward/sprint_ledger_query.py`, `glass.py`, `cli.py` — tree keys, legacy alias table, removed second tree
- `tests/unit/test_sprint_ledger_query.py`, `tests/meta/test_steward_single_flag_tree.py` — matrix coverage
- `.claude/skills/bmad-sprint-ledger-query/SKILL.md`, `docs/how-to/pixi-tasks.md` — operator docs
- `pixi.toml`, `pixi.lock` — `openfeature-file-eval` feature on guild + steward envs

Review: 0 patches applied; 1 low rejected (container solve constraint documented above).

Verification:
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` — pass (2239 tests)
- `pixi run --frozen -e pyforge-guild pytest src/shared/packages/pyforge-core/tests/unit/test_flags.py -q` — pass (162)
- `pixi run -e pyforge-guild python -c "import openfeature"` — exit 0
- Guild env size `du -sm .pixi/envs/pyforge-guild` — 1874 MB (under STEWRD-CAP-5 2 GB)
- `python scripts/spec_surface_reconcile.py` — OK after memlog reconciles

Residual risk: `pyforge-container` env omits `openfeature-file-eval`; container image builds that need FILE evaluation must use guild/steward envs or add a non-atlas slice.

## Criteria from v6 epics.md (Story 76.3)

As a reviewer holding canopy:AD-11's "two trees is a review-blocking finding",
I want the six steward flags that read `.steward/flags.json` and `FLAGS_<NAME>` to live in the one tree and evaluate
through OpenFeature,
So that steward has no second flag tree and no environment-variable provider.

**Type:** feature • **Effort:** M • **Deps:** S-76.1, S-76.2 • **FR/AD:** spec-feature-flag-governance FTFLAG-CAP-5; canopy:AD-11;
spec-pyforge-steward STEWRD-CAP-146..149 (Story 65.1's flags), STEWRD-CAP-141 (Story 61.3's glass flag) • `flag-exempt: flag-infrastructure`
**Surface:** `src/shared/packages/pyforge-core/src/pyforge/core/flags.py` (`read_boolean` evaluates the rendered tree
through OpenFeature's in-process FILE provider, imported function-locally; a reader that cannot evaluate reads OFF with a
named WARN), `src/shared/packages/pyforge-steward/src/pyforge/steward/sprint_ledger_query.py` (`eval_flag` through
`pyforge.core.flags.read_boolean`; the `.steward/flags.json` path and the `FLAGS_<NAME>` layer removed),
`src/shared/packages/pyforge-steward/src/pyforge/steward/glass.py` (`enable_glass_export`), `.../steward/cli.py` (`--flag`
help), `src/platform/config/flags.json` and `src/platform/config/flag-overlays.json` (six keys with metadata), `pixi.toml`
(the four OpenFeature packages the platform features already pin — `openfeature-sdk`, `-flagd-api`, `-flagd-core`,
`-provider-flagd` — added to the `pyforge-guild` and `pyforge-steward` features; the two task descriptions that name
`FLAGS_<NAME>` and `.steward/flags.json`), `pixi.lock`, `environment.yaml` (regenerated),
`.claude/skills/bmad-sprint-ledger-query/SKILL.md`, `docs/how-to/pixi-tasks.md`, tests:
`src/shared/packages/pyforge-core/tests/unit/test_flags.py`, `tests/unit/test_sprint_ledger_query.py`,
`tests/unit/test_glass.py`, a steward meta-test that no module reads `.steward/flags.json` or a `FLAGS_` variable.
**Given** `eval_flag` resolves `--flag`, then `FLAGS_<NAME>`, then `<repo-root>/.steward/flags.json`, with no SDK
**When** the six flags become tree keys (`pyforge.steward.ledger_query_postgres_sync`, `…_dossier_export`,
`…_vizro_dataset`, `…_herald_facts`, `…_jira_github_matrix`, `pyforge.steward.glass_export`), off in production, with
metadata, and `read_boolean` evaluates through OpenFeature
**Then** `eval_flag` reads each through `pyforge.core.flags.read_boolean`; `--flag name=value` stays a per-invocation
override that persists nothing, accepting the tree keys (the old short names map through one table); `FLAGS_<NAME>` and
`.steward/flags.json` are read by nothing; `steward keys exec`'s flag (Story 75.1) now evaluates through OpenFeature too
**And** each gated formatter's OFF path refuses as today, naming the tree key; exit codes are unchanged; the meta-test reds
a module that reads `.steward/flags.json` or a `FLAGS_` variable; the Guild stays under STEWRD-CAP-5's 2 GB bound, re-measured and
recorded; `pixi run --frozen -e pyforge-steward pyforge-steward-test` green
**Status:** done
