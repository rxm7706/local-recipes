---
sources:
  - scripts/detectors.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__init__.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/verdict.py
  - docs/reference/judgement-vocabulary.md
  - docs/governance/guild-roster.json
verified: 2026-12-03
---

# How to run and understand Detectors

PyForge's detectors form the core of our CI pipeline (`detectors-ci`) and continuous governance. They are small, offline, deterministic checks that enforce invariants across the codebase.

This guide explains how to run the detector suite locally and how to interpret the results. For architecture rationale, see [The Detector Framework](../explanation/the-detector-framework.md).

The `pyforge doctor` CLI is a separate front door, for pre-flight checks and feedstock prescriptions: see [How to diagnose with doctor](diagnose-with-doctor.md).

## Running the Detectors

The detector registry is `scripts/detectors.py`. Run it through its pixi tasks in the `pyforge-guild` environment (the session default), which carries the `pyforge.doctor` sources the registry threads in:

```bash
pixi run -e pyforge-guild detectors          # every detector, repo + runtime scope
pixi run -e pyforge-guild detectors-ci       # the CI-safe subset (--scope repo --jobs auto)
pixi run -e pyforge-guild detectors -- --list   # what the registry discovered
pixi run -e pyforge-guild detectors -- --json   # machine-readable rows
pixi run -e pyforge-guild detectors -- --jobs auto   # run script detectors in parallel
```

In CI (`.github/workflows/detectors.yml`) the sweep itself is advisory: its findings are annotations and the step exits `0`. Five steps block on their own, each re-running one check after the sweep with its exit code standing, by an operator ruling: `cfe_rebuild_guard_check.py`, Doctor's `ledger-regression`, and, since ruling D1 of 2026-11-29, Doctor's `deferred-work` (a resolution line carries its evidence) and `hunk-survival` (a resolved row's fix survives the branch), which the step runs with `--fail-unevaluable` so that a range it cannot read fails the step instead of passing on a warning (doctor Story 78.2), and Doctor's `burn-down-audit` (a burn-down story reads `done` only with its independent audit written, doctor Story 78.3). [How to run a deferral burn-down](run-a-deferral-burn-down.md) uses the last three.

`--jobs N` runs up to N script detectors at once (`auto` is the logical CPU count; the default is 1). Results keep the registry's order either way.

### Filtering by Scope

Detectors are divided into two scopes:
1. `repo`: Runs anywhere, checks only tracked files. These are CI-safe.
2. `runtime`: Checks host state (e.g. `~/.bmad-loops`, `tmux` sessions, the gitignored Tier-3 sprint feeds). These cannot run in CI.

To run one scope explicitly:
```bash
pixi run -e pyforge-guild detectors -- --scope repo
pixi run -e pyforge-guild detectors -- --scope runtime
```

Each detector also has its own pixi task (`pixi task list -e pyforge-guild`, every `*-check` entry) — for example `pixi run -e pyforge-guild spec-surface-check` or `docs-map-hygiene-check`.

## Interpreting the Exit Codes

The detector registry adheres strictly to a three-tier exit code system:

| Exit Code | Status | Meaning |
|-----------|--------|---------|
| `0` | **Pass** | Every selected detector ran and passed, or ran and measured nothing (`unmeasured`, below). |
| `1` | **FINDINGS** | At least one detector reported a violation of an invariant. |
| `2` | **UNKNOWN** | At least one detector **could not run** (e.g., timed out, threw an exception, or a dependency like `pyforge.doctor` was unimportable), and no detector reported findings. |

These three codes are the `detectors` domain of the one exit-code declaration, `docs/governance/guild-roster.json`'s
`exit_code_domains`, which `scripts/detectors.py` reads (spec-pyforge-steward:CAP-184).

:::caution
**Exit code 2 is not a softer 0.** A detector that cannot run reports `unknown`, which is never green. The dashboard status strip will not claim "green" if it could not measure the metric.
:::

### A row that reads `unmeasured`

A Doctor source row reads `unmeasured` (marked `○`) when the source ran but measured nothing: its findings hold no `fail` and every one is a gather failure — a cannot-evaluate `warn` (evidence `unevaluable: true`), a `degrade_on_exception` `warn`, or the atlas sentinel. It is never `pass`, and the text output ends with one line counting the rows that measured nothing and naming them. It is a warning the merge bar does not fail on, so the exit code stays `0` (operator ruling of 2026-11-10; spec-pyforge-doctor AD-15). A row that returned no findings at all still reads `pass`, because a source returns nothing only after it measured.

- **Fix:** run the source alone (its `*-check` task) and read its warning, which says what it could not evaluate (a cannot-evaluate warning names the subject; a `degrade_on_exception` warning names the exception). Restore the subject, or run the source where its subject exists.

:::caution
**A single Doctor-sourced task uses a different exit domain.** `spec-surface-check`, `story-status-check`, `docs-map-hygiene-check` and the other `python -m pyforge.doctor.sources <name>` tasks project through `pyforge.doctor.verdict.exit_code_for`: any `fail` finding exits `2`, and a `warn` finding never changes the exit code (`0`). So `2` from the registry means "could not run" while `2` from one source means "failed" — read the finding rows, and always read the exit code directly, never through a pipe (a pipe reports the last command's status). The full domain table is in [`judgement-vocabulary.md`](../reference/judgement-vocabulary.md) § *Severity and exit codes*.
:::

## Remediating Common Findings

If the suite exits with `1` (FINDINGS), read the output block at the end of the script's execution.

### Registry Gaps
A registry gap occurs if a script looks like a detector (`scripts/*_check.py`, `docs/dashboard/check_*.py`, or `scripts/ci_surface_gates.py`) but is not wired properly.
- **Fix:** Declare its scope at module level — `DETECTOR = {"scope": "repo"}` or `{"scope": "runtime"}` (`DETECTOR = None` opts a residual mutation-only script out) — and map the script to a pixi task in `pixi.toml` (e.g. `[feature.guild-tasks.tasks.my-detector-check]`) whose `cmd` runs it by its repo-relative path, such as `python scripts/my_detector_check.py`. A task that only mentions the file name, or runs a test file of the same name, does not count.

### Spec Surface Drift (`spec-surface-check`)
This occurs when a governed file is added or modified, but the owning Spec's `.memlog.md` did not record the event.
- **Fix:** See [How to reconcile spec surface drift](reconcile-spec-surface.md).

### Chain Sprawl (`chain-sprawl-check`)
This occurs if you create a standalone Dream/Spec pair that violates the 1:1 "one chain per station" rule, without an explicit `fold-exemption`.
- **Fix:** Either fold the capability into an existing station's Spec, or add an exemption if it is truly cross-cutting (e.g., the testing kit). See [One-Chain Station Ops](one-chain-station-ops.md).

### Fold complete (`fold-complete-check`)
An archived Dream under `archive/docs/dreams/` has a paragraph that is not in its station Dream (`docs/dreams/pyforge-<owner>.md`). The check splits the archived body into paragraphs (blank-line separated, frontmatter and heading lines left out, whitespace collapsed, only those longer than 80 characters) and fails naming the file and how many are missing (`fold-complete-incomplete`). An `owner:` that is missing, unparseable, or not a station slug fails (`fold-complete-no-owner`), and so does an owner whose station Dream is absent (`fold-complete-no-station-dream`). Files listed in `docs/governance/fold-complete-baseline.json` are not folds of a station Dream and are never read. The same run raises one warning counting the Dreams in `docs/dreams/` that still read `status: archived`, per station; that is the migration's countdown, never a failure; Dreams whose frontmatter cannot be read (a glued `---title:` opener) have no status to count, so the warning adds "N more have unreadable frontmatter (status unknown)" and still fires when only those remain. A missing or unreadable `docs/governance/fold-complete-baseline.json` raises the single warning `fold-complete-no-baseline` and nothing else is judged. Each passing Dream gets an OK naming it (`fold-complete-ok`), each baselined one an OK saying it was not read (`fold-complete-baselined`).
- **Fix:** paste the satellite's whole body, verbatim, into a dated section of the station Dream, with its headings demoted one level, then `git mv` the file to `archive/docs/dreams/`. Heading depth does not matter to the check. A leftover `Consolidated into` banner counts as a missing paragraph, because CHAIN-STANDARD section 7 item 4 says a moved Dream carries none. Never add a path to the baseline to clear a finding. See CHAIN-STANDARD section 11.

### Docs map hygiene (`docs-map-hygiene-check`)
A page under `docs/tutorials`, `docs/how-to`, `docs/reference` or `docs/explanation` is not linked from `docs/MAP.md` (fail — promoted from warn by Story 30.2/CAP-84), or the map links a page under `docs/` that does not exist (fail).
- **Fix:** Add the page to the right quadrant table in `docs/MAP.md`, or repoint/remove the dead link.

### Docs currency (`docs-currency-check`)
Five checks over `docs/map.yaml` (the registry) and `docs/MAP.md` (its render): `map-render` (the generated `## Page registry` section is stale against a fresh render of `docs/map.yaml`), `generated-stale` (a `kind: generated` page differs from a `--check` run of its declared `scripts/docs_*.py` generator, declares no `generator:` in `docs/map.yaml`, or declares one outside `scripts/docs_*.py`, which is never run; a generator whose `--check` exits other than 0 or 1, or crashes with a traceback, is reported as could-not-run rather than stale), `authored-unstamped` (a `kind: authored` page whose own frontmatter lacks an ISO-date `verified:` or a non-empty `sources:` list; a page whose currency its own detector owns carries `checked_by: <pixi task>` instead), `authored-page-stale` (a `sources:` entry whose git last-touch is later than `verified:`, does not exist, or has no git history, or the page body cites a backticked skill/script/path token that no longer resolves), `skill-dir-hygiene` (a stray `README.md` inside a managed `bmad-*`/`pyforge-*`/`skf-*` skill directory). Since 2026-11-17 a check that measured a real defect fails: a stale render, a stale generated page, a `kind: generated` row with no usable `generator:`, an unstamped page, a stale or missing source, a dead reference. A check that could not measure (no `docs/MAP.md`, a generator that cannot run, the map unreadable, git unreadable or a shallow clone) stays a warning, and so does `skill-dir-hygiene`.
- **Fix (map-render):** run `pixi run -e pyforge-guild docs-map-render` to regenerate the section from `docs/map.yaml`.
- **Fix (generated-stale):** rerun the page's generator task (for example `pixi run -e pyforge-guild docs-skills-catalog`); never hand-edit a generated page. A page with no `generator:` gets one: a `scripts/docs_*.py` script that `--check` can run, even when the real generator is a station CLI (`scripts/docs_bmad_estate.py` hands both modes to `scribe catalog bmad-estate`). When the finding says the generator could not run, regenerating in the same environment will not help: run its `--check` by hand and read the output kept in the finding's evidence (for `scripts/docs_bmad_estate.py`, exit 2 means `pyforge.scribe` is not importable there).
- **Fix (authored-unstamped):** verify the page against the tree, then add `sources:` (the specific files it restates, not a hub file such as `pixi.toml`) and `verified:` to its frontmatter.
- **Fix (authored-page-stale):** after confirming the page's claims still hold against the named source's current content, bump its frontmatter `verified:` date; for a dead body reference, fix the token, or — when it is a deliberate historical citation — wrap it in `<!-- governance-currency:ignore-start (reason) --> ... <!-- governance-currency:ignore-end -->`.
- **Fix (skill-dir-hygiene):** remove the stray file; nothing outside the Agent Skills layout belongs in a managed skill directory.
