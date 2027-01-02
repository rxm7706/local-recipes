---
sources:
  - scripts/detectors.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__init__.py
  - docs/reference/judgement-vocabulary.md
  - archive/docs/dreams/fidelity-enforcement.md
  - docs/governance/guild-roster.json
verified: 2027-01-01
---

# The Detector Framework

PyForge maintains continuous estate governance via its **Detector Framework**. Detectors are standalone, offline, deterministic checks that enforce invariants on both the codebase and the operator's runtime environment.

This document explains the architectural rationale behind the framework. For instructions on running them, see [How to run and understand Detectors](../how-to/run-and-understand-detectors.md).

For the `pyforge doctor` CLI itself, see [How to diagnose with doctor](../how-to/diagnose-with-doctor.md).

## Dynamic Registry Discovery

Unlike many systems that maintain a hand-authored list of checks, PyForge's `scripts/detectors.py` registry is derived from the filesystem. While `pyforge.steward.narrowed_gates` is on, discovery skips the three duplicate or finished checks Story 246.1 folded or retired: `platform_ci_test_requirements_check`, `cap_citation_check` and `older_skill_name_check`.

*Why?* A hand-written list almost always omits exactly the newest addition. On 2026-07-31 this repo had three registries of its own detectors and no two agreed. So the registry scans `scripts/*_check.py` and `docs/dashboard/check_*.py` (plus `scripts/ci_surface_gates.py`, a detector named outside the pattern, since steward Story 99.1), reads each file's `DETECTOR = {"scope": ...}` declaration with `ast` (never by importing — a detector's module body may open files or shell out), and fails on its own gaps.

If a script looks like a detector but declares no `DETECTOR` scope, or declares one but has no matching pixi task, the framework surfaces that as a *registry finding*. A task matches only when its command runs the script's repo-relative path as one shell word (doctor Story 49.1); before that a bare file-name match let a test file's task pass for the detector's own. The registry cannot silently omit a detector, which is the only property that makes it worth having.

One deliberate exception: the detectors that were ported into `pyforge.doctor.sources` (Story 6.9 and later) have no script file left to scan. `detectors.py` threads them in-process from its own `_DOCTOR_SOURCE_TASKS` list (each Doctor source name paired with the pixi task that runs it), calls each through Doctor's dispatch table, keeps those whose `REGISTRY` scope matches the run, and adds them to the same results list and the same exit-code aggregation; if `pyforge.doctor` cannot be imported they degrade to *unknown* rows rather than vanishing. A Doctor source can also stay out of that list on purpose: `bmad-method-version-drift`, `sibling-dreams-drift` and `due-for-verification` are opt-in only. `ticket-trace` and `spec-lint` (doctor Story 83.11) are in it: they relay v7's ticket trace and specification linter, and since doctor Stories 84.3 and 84.4 (operator ruling (au) of 2026-12-07) each coverage gap or lint finding in any initiative is a `fail`, with nothing baselined or exempted. Each is a row of `detectors-ci` and a blocking step of the Detectors job, and each has its own pixi task, `ticket-trace-check` or `spec-lint-check`.

## Scope: Repo vs. Runtime

The framework explicitly splits detectors into two domains:

1. **`scope="repo"`**: These read tracked files only. They can run anywhere, including CI runners (`detectors-ci`).
2. **`scope="runtime"`**: These read host state, such as the gitignored Tier-3 sprint feeds, tmux panes, and `~/.bmad-loops`. They explicitly *cannot* run in CI.

This split is intentional. It represents the factory's missing observation plane showing up as a deployment constraint: runtime detectors are precisely the ones with nowhere to run in an ephemeral CI runner, which is why they are executed by operators and agent watchdogs locally (`archive/docs/dreams/fidelity-enforcement.md` is the Dream that closes that gap).

## "Unknown, Never Green"

PyForge's detector registry exit codes obey a strict rule regarding failure to run.

* Exit `0` means every selected detector ran and passed, ran and measured nothing (an `unmeasured` row, below), failed only as an `advisory` source (a Doctor source named in `_ADVISORY_SOURCES` in `scripts/detectors.py`, which leaves that list when its count of `fail` findings is zero), or was listed as `skipped` because its gate switch is `off` on `origin/main` (the pull request's base in CI; steward Story 241.3).
* Exit `1` means at least one detector ran and reported findings.
* Exit `2` means at least one detector **could not run**, and none reported findings.

The aggregator reads these numbers from the `detectors` domain of `docs/governance/guild-roster.json`'s
`exit_code_domains`, the one declaration every verdict module's exit codes come from (STEWRD-CAP-184).

Exit code 2 is not a softer 0. If a detector crashes, times out, or fails to import a dependency, it reports `unknown`. The framework never treats a failure to measure as a clean bill of health. This ensures the dashboard status strip (and CI gates) never claim "green" for an invariant they didn't actually verify.

A Doctor source that ran but measured nothing (no `fail`, and every finding a gather failure) reads `unmeasured`, never `pass`. The text summary counts those rows, and the exit code stays `0`: it is a warning the merge bar does not fail on (operator ruling of 2026-11-10; spec-pyforge-doctor AD-15).

Note that a *single* Doctor source run on its own (`python -m pyforge.doctor.sources <name>`, which is what the per-detector pixi tasks call) projects through a different exit-code domain — `pyforge.doctor.verdict.exit_code_for`, where any `fail` finding exits `2` and `warn` never changes the exit code. The aggregate reads that projection, so a Doctor source whose findings are all `warn` (the warn-only sources, such as `dreams-hygiene` and `bmad-output-hygiene`) shows `pass` in the registry run, never `FINDINGS`. The two domains and the `2`-inversion trap are tabled in [`judgement-vocabulary.md`](../reference/judgement-vocabulary.md) § *Severity and exit codes*.
