---
sources:
  - docs/governance/ci-surfaces.yaml
  - docs/governance/ci-surfaces.schema.json
  - scripts/ci_surface_gates.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/ci.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_ci.py
  - .github/workflows/ci-canary.yml
verified: 2027-01-01
---

# How to pause and resume CI surfaces

GitHub Actions jobs in this repo read pause switches from repository variables. The inventory,
naming rules, and gate fragments all come from one tracked registry:
`docs/governance/ci-surfaces.yaml` (validated by `docs/governance/ci-surfaces.schema.json`).

Use this guide when you need to see what is paused, flip a switch safely, or understand how local
preflight mirrors CI.

## Registry and naming

Each row describes a workflow, job, step, or local twin with:

- `switch` — repo variable name (`PAUSE_*` for pause-by-default surfaces, `ENABLE_*` for opt-ins,
  or `null` when the workflow is dispatch-only or manually parked).
- `state` — `live`, `paused`, `opt-in-off`, `paused-manually`, or `retired`.
- `reason`, `review_by`, `paused_since`, `paused_by` — metadata for paused rows.
- `grandfathered_names` in the registry header — six legacy variable names that predate the
  `PAUSE_*` convention but remain valid.

Workflow jobs that run on `push`, `pull_request`, or `schedule` include a rendered `if:` fragment
from `scripts/ci_surface_gates.py --render`. `detectors-ci` runs `--check` so drift is caught before
merge.

**Master switch:** `PAUSE_ALL_CI` — when `true`, every gated job skips unless the run is
`workflow_dispatch`. `pyforge steward ci status --json` always includes a `master:PAUSE_ALL_CI`
row: while the master is on it reads `drift` (undeclared pause), and every workflow job whose
`if:` reads the master reads `paused` with `paused_by_master: true` on that surface row (the
machine-readable flag; `detail` carries the human text). Surfaces the master does not gate, and
rows whose own switch already pauses them, keep their previous verdict. A `value` row, a `retired` row
or a `paused-manually` row is never counted as paused by the master, even when its workflow still
reads it.

**Dispatch carve-out:** `workflow_dispatch` runs ignore pause variables by design (operator
intentional runs). Scheduled and PR/push runs honor pauses.

## Read path — `pyforge steward ci status`

```bash
pixi run -e pyforge-steward pyforge steward ci status
pixi run -e pyforge-steward pyforge steward ci status --json
```

The duty merges the registry with live `gh variable list` and GitHub Actions workflow state. Verdicts
include `live`, `paused`, `opt-in-off`, `paused-manually`, `retired`, `drift`, `stuck`, and
`overdue`. It refuses to report success on an unauthenticated GitHub probe at 0/60 rate limit.

It exits 0 when every surface was read, with the `--json` envelope on stdout. A `retired` row's runs are never read,
so its `last_green_run` is empty. When a live surface's run list cannot be read, the read is partial: the exit code
is 1, that row's `last_green_run` reads `unknown`, and the `--json` envelope still prints on stdout with
`partial: true` and one `run_list_errors` entry per failed workflow. Exit 3 is a refusal, with one line on stderr.

Each registry surface row also carries `latest_main_run`: the newest completed run of its workflow on `main` that a
PR did not start, as `{conclusion, created_at, run_id}`, or `null` when the 20 listed runs hold none (and for a
`retired` row); the master row and the unregistered rows carry none. Every `ci status` saves its envelope atomically to
the gitignored `.steward/ci-status.json`, the snapshot `pr-preflight` reads for red `main` runs (Story 99.8); a
`.steward/` it cannot write is reported in the result's details and never costs the envelope.

Refresh the local variable snapshot used by preflight (stale after 24 hours):

```bash
pixi run -e pyforge-steward pyforge steward ci vars --refresh
```

## Write path — `pyforge steward ci pause|resume`

Default is dry-run (no `gh` writes, no registry commit):

```bash
pixi run -e pyforge-steward pyforge steward ci pause <surface-id|switch> \
  --reason "…" --review-by 2026-11-01
pixi run -e pyforge-steward pyforge steward ci resume <surface-id|switch>
```

Add `--yes` to apply: sets the repo variable (operator-only outward action), updates the registry
row, appends `.steward/ci-pauses.log`, and runs `scribe capture --type project`.

Pausing a row with `gate: true` (today only `cfe-regression-net.cfe-meta`) requires
`--i-am-removing-a-merge-gate` after reading the warning — you are turning off a merge gate.

A pause also pauses the merge gates the tracked ruleset `docs/governance/rulesets/required-checks.json` lists for `main`
(steward Story 155.5 and Story 241.1): the `detectors` and `lint-types` checks, and each path-filtered workflow's
summary check (`cfe-regression-net-summary`, `pages-summary`, `pyforge-pip-install-summary`,
`pyforge-station-tests-summary`, `marshal-local-recipes-seed-oracle-summary`, `platform-ci-summary`). The operator
applies that document to the live GitHub ruleset. Setting `PAUSE_ALL_CI`, `PAUSE_DETECTORS`, `PAUSE_LINT_TYPES`, or a
path-filtered workflow's pause switch skips those jobs, and GitHub counts a skipped job as a passing required check, so
while the pause holds a pull request merges past the blocking steps of rulings 2026-09-14 and D1 (`ledger-regression`,
`deferred-work`, `hunk-survival`, `burn-down-audit`) and past lint and types. Run their local twins (`detectors-ci`,
`lint-types`, or a full `pr-preflight`) before such a merge.

Disabling a workflow in the GitHub UI without a matching `paused-manually` or `retired` registry row
is drift; fix it with `ci pause` / `ci resume` or by updating the registry and re-enabling through
the sanctioned path.

## Local twins and preflight

`pixi run -e pyforge-guild pr-preflight` and the pre-push hook print a banner for lanes paused in
CI and skip those lanes by default. Run the full local twin anyway when you need proof:

```bash
pixi run -e pyforge-guild pr-preflight -- --ignore-ci-pauses
```

`platform-ci-local` and `pyforge-steward-guild-image-build` always run requested stages but still
print the pause banner.

A lane the registry names as a `kind: ci-job` row's `local_twin` (the twin's first word is the task) takes that
job as its CI counterpart: `pr-preflight` selects it when the workflow's own rules would run the job for the diff,
pause switches included. The diff is read against the branch `PYFORGE_PREFLIGHT_BASE` names (unset is `main`), so a
run against another branch is judged as a pull request into it (steward Story 71.15). `platform-ci-local-test` is the twin of Platform CI's `checks` and `test` jobs. A twin
that a pause alone deselects is a paused lane like any other: the banner names it, the journal records it as
skipped, and `--ignore-ci-pauses` runs it. Its switch is read from its job row, or, when that row has none, from
its workflow's row: `PAUSE_PLATFORM_CI` on the `platform-ci` row pauses the Platform CI twin.

A row that says `trigger: main` is a job that runs on the push to `main` and never on a pull request. Its twin is
judged as that push, and its pause switch is read the same way. `test-ci` is the full CFE net's twin. A main-only row
with no twin a preflight lane runs gives its reason in `local_twin_waived`.

When `pyforge.steward.ci_pause_control` is on, it also prints one advisory line per red `main` run in
`.steward/ci-status.json`, naming every surface row that shares the run, for example
`preflight: main is red on <surface>, <surface>: failure, run 123 (…)`, so a landing knows `main` is broken before it
merges on top. A run is red unless it concluded `success`, `skipped`, `neutral` or `cancelled` (a superseded push).
A snapshot older than 24 hours, missing, unreadable or dated in the future prints one `main CI state unknown` line
instead; run `pyforge steward ci status` to refresh it (marshal's landing runs it too). The banner never selects, skips
or fails a lane, never raises, and makes no GitHub call. A `dispatch/*` branch skips `pr-preflight`, so a dispatched
landing does not see the banner.

## Nightly canary

`.github/workflows/ci-canary.yml` builds each paused `cost: high` surface, and each `cost: high` surface
whose registry row says `trigger: main` (it never runs on a pull request — the image builds since
steward Story 117.6, CAP-175 ruling D1), once a night at 04:00 UTC and on `workflow_dispatch`, gated by
`PAUSE_CI_CANARY` like other workflows. `steward ci status` uses the canary's last green run when judging
paused expensive jobs. A `trigger: main` row runs on push-to-main as well; the pull request never waits
on it.

## Related checks

```bash
pixi run -e pyforge-guild ci-surface-gates-check
python scripts/ci_surface_gates.py --check --live   # operator, after landing
```

Intake background (archived): `archive/docs/intake/ci-pause-control-plane/PLAN-2026-10-12.md`.
