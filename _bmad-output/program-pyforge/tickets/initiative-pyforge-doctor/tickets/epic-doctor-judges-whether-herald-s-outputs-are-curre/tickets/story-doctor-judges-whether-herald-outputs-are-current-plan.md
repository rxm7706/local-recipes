---
title: '74.1: Doctor judges whether herald outputs are current and names drift in fleet-picture'
type: feature
ticket: 1
created: '2026-11-28'
status: done
difficulty: 'medium'
story: 74-1-doctor-judges-whether-herald-outputs-are-current-and-names-drift-in-fleet-picture
spec: spec-pyforge-doctor
flag-exempt: detector-or-gate   # a check that judges; gating it off would bring back the silent-off surface it names (spec-feature-flag-governance; the Story 48.2 precedent)
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/deck_currency.py'
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__init__.py'
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__main__.py'
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/models.py'
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/data/report-schema.json'
  - 'src/shared/packages/pyforge-doctor/tests/unit/**'
  - 'src/shared/packages/pyforge-doctor/tests/meta/**'
  - '_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/contract.md'
  - 'scripts/fleet_picture.py'
  - 'tests/scripts/test_fleet_picture_deck_currency.py'
  - 'tests/scripts/scripts-lib-test.txt'
  - '.claude/skills/conda-forge-expert/tests/meta/test_fleet_picture_main_attention.py'
  - '.claude/skills/conda-forge-expert/CHANGELOG.md'
  - '.claude/skills/conda-forge-expert/SKILL.md'
  - '.claude/skills/conda-forge-expert/MANIFEST.yaml'
  - '.claude/skills/conda-forge-expert/config/skill-config.yaml'
  - '_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-74-1-doctor-judges-whether-herald-outputs-are-current-and-names-drift-in-fleet-picture.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/prd-pyforge-doctor-2026-07-25/prd-pyforge-doctor-2026-07-25.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/architecture-pyforge-doctor-2026-07-25/architecture-pyforge-doctor-2026-07-25.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-one-registry-orders-the-whole-pages-site-and-a-s/tickets/story-a-pages-deploy-more-than-a-day-behind-its-inputs-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-names-the-ci-surfaces-that-drifted-stuck/tickets/story-the-fleet-picture-meta-test-names-every-probe-ma-plan.md
  - docs/dreams/pyforge-doctor.md
  - docs/dreams/pyforge-herald.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/cli_bridge.py
  - src/shared/packages/pyforge-doctor/tests/meta/test_docs_currency_generator_trust.py
  - scripts/fleet_picture.py
  - tests/scripts/test_fleet_picture_pages_liveness.py
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** herald's decks, posters, executive summaries and docs pages were last derived on 2026-10-14, and nothing
independent of herald says so. `deck-facts --check` reports 27 to 61 drifted facts per deck; the prose says things the
tree no longer does (a steward deck names four duties where `steward --help` lists 31; a flag renamed in July appears 75
times). Herald is about to ship a check script (herald Story 67.4, `spec-pyforge-herald:HERALD-CAP-66`: `scripts/deck_currency.py`,
standard library and PyYAML, one JSON report with a `current` or `drifted` verdict, exit 0 on either and 2 when it cannot
run) that judges structural drift only. If herald's own command is the only reader of that script, the hand that builds
the decks is also the gate that judges them (Charter §5). Nothing in Doctor or `fleet-picture` runs the script.

**Approach:** one new Doctor source, `deck-currency`, in the shape of `sources/docs_currency.py`'s generated-page check
(it runs a script from Doctor's own checkout and reads its verdict) and of `sources/pages_liveness.py` (an advisory
source with an explicit could-not-read finding instead of silence), and one `fleet-picture` ATTENTION probe in the shape
of `pages_liveness_findings`.

- **Model.** `Source.DECK_CURRENCY = "deck-currency"` in `models.py` (AD-3: the closed taxonomy extended); a `REGISTRY`
  row with `scope="repo"`, `subject_station="herald"`, `owning_station="doctor"`; a `DISPATCH` row in
  `sources/__main__.py`; the report schema's `source` enum gains the name (additive).
- **The run.** `gather(target)` resolves the script with `locate_checkout_script(_SCRIPT)` (Doctor's own checkout, never
  `target / ...`) and calls `cli_bridge.run_argv([sys.executable, str(script), "--json", "--root",
  str(target.resolve())], cwd=<the checkout root>, timeout=_CHECK_TIMEOUT)`, which returns the exit code, stdout and
  stderr apart (the report is on stdout; `run_check_script` would join the streams and break the JSON). `_SCRIPT`, the
  option names and the report's key names (`verdict`, `findings`, each finding's `deck`, `surface` and `line`) are module
  constants: the working names herald's DOCTOR-CAP-66 gives them, which this story confirms against the script herald Story
  67.4 builds and writes once. `_CHECK_TIMEOUT = 120.0` seconds.
- **The verdict.** Exit 0 with a JSON object on stdout whose `verdict` is `current` is one `deck-currency` OK finding
  naming the script and the root. Exit 0 with the verdict `drifted` is one `deck-currency-drift` WARN whose message leads
  with the number of findings and the first one by deck, surface and line, and whose evidence carries `script`, the
  finding count and the first 20 findings. Exit 2 (herald's "cannot run"); any other exit; an exit whose combined output
  carries `Traceback (most recent call last)`; an exit 0 whose stdout is not a JSON object with a `verdict` of `current` or
  `drifted`; a `FileNotFoundError` from the lookup (a checkout without the script); a `CliBridgeError` (launch failure,
  timeout) is each one `deck-currency-unavailable` WARN with `evidence.unevaluable: true`, naming the cause, and no OK row
  (AD-15). The whole gather sits under `degrade_on_exception`, as every source does. Never a FAIL (AD-2). The volatile
  counts the script reports beside its verdict are never read.
- **fleet-picture.** `deck_currency_findings(repo=REPO, timeout=150)` runs `python -m pyforge.doctor.sources
  deck-currency --json` with the subprocess discipline of `pages_liveness_findings` (`check=True`, WARN rows only); the
  150 s bound stays above the source's own 120 s. `main()` appends one `watch` line per finding (`<check>: <first line of
  message, 110 characters>`) and `could not check deck currency` when the probe raises, beside the Pages-liveness probe.
- **The guards the fleet-picture edit trips.** Story 45.3's `_PROBES` tuple in
  `.claude/skills/conda-forge-expert/tests/meta/test_fleet_picture_main_attention.py` must name the new probe and stub it,
  or that file's guard fails naming it; `tests/scripts/scripts-lib-test.txt` lists the new test file. The first edit is
  under the CFE skill, so conda-forge-expert Rule 2 binds: invoke the skill, and land the retro as its own `retro(cfe):`
  commit with a `CHANGELOG.md` entry and a semver bump of `SKILL.md`.
- **Contract.** `contract.md` gains the source's row in the two Sources tables, its three check codes and its inputs
  (the script from Doctor's checkout; the judged tree as `--root`); `test_public_contract.py` and
  `test_package_half_is_the_oracle.py` hold it.

Ledger key: `74-1-doctor-judges-whether-herald-outputs-are-current-and-names-drift-in-fleet-picture`. Type / Effort /
Deps: feature / M / herald Story 67.4 (cross-station; a reading order, not a ledger `blocked` flip).

### Living CAP citations

- **`spec-pyforge-doctor` DOCTOR-CAP-101** (FR-34): this story builds the whole capability, and DOCTOR-CAP-101 reads `(shipped
  <date>)` when it closes. Beside DOCTOR-CAP-84 (the generator pattern) and DOCTOR-CAP-91 (the advisory-probe pattern).
- **`spec-pyforge-herald:HERALD-CAP-66`**: ships the script and its exit-code contract; **`spec-pyforge-herald:HERALD-CAP-65`**: the
  present-state rule the script judges. Neither is this story's to change.
- **AD-2** (warn never changes the exit code), **AD-3** (closed `Source` enum, extended), **AD-5 and AD-12** (the one
  subprocess site, `cli_bridge`), **AD-15** (a source that cannot measure says so). **NFR-1** (read-only), **NFR-4** (not
  in `doctor check`'s default set). AD-11 does not bind it: the source judges herald's outputs, not herald's own
  conformance.
- **Flag:** `flag-exempt: detector-or-gate` (the Story 48.2 precedent).
- **Origin.** `docs/dreams/pyforge-doctor.md` § Realization log, the 2026-11-28 entry (doctor judges whether herald's
  outputs are current); `docs/dreams/pyforge-herald.md`, the entry of the same date; operator rulings of 2026-11-28 ("all
  of heralds work needs refresh = and this should became a repeatable task"; "laptop plus cloud routine for check").

## Boundaries & Constraints

- Read-only (NFR-1): the source runs one script and writes nothing; no network, no `gh`, no token, no git read of its own.
- The subprocess call lives in `cli_bridge` only (AD-5, AD-12); the module imports no `subprocess` and no `pyforge.herald`.
  It keeps no copy of herald's drift rules, deck roster or fact list.
- The script runs from Doctor's checkout only, with `--root <target>`; a `scripts/<name>` inside the judged tree is data
  and is never run (the trust model of Story 40.2).
- If herald's built script does not follow the contract this story reads (`--json`, `--root <path>`, one JSON report with a
  `current` or `drifted` verdict, exit 0 on either verdict, exit 2 when it cannot run), stop: write a memlog `question`
  on `spec-pyforge-herald` and on this Spec, and change neither side's rule in this story. A missing `--root` is the
  likeliest gap; the answer is herald Story 67.4 adding it, never running the script inside the judged tree.
- Not added to `doctor check`'s default set, `monitor --fleet`'s axes, `scripts/detectors.py` (`_DOCTOR_SOURCE_TASKS`) or
  `detectors-ci`; no pixi task (it runs through the sources dispatcher, as `pages-liveness` does), so `pixi.toml`,
  `environment.yaml` and every generated reference page stay as they are.
- No schedule, no publish, no status artifact, no notification: the weekly routine and its private status artifact are
  the operator's act on herald's chain.

## I/O & Edge-Case Matrix

| Input (fixture script under tmp_path) | Expected |
|---|---|
| prints `{"verdict": "current", "findings": []}`, exits 0 | one `deck-currency` OK finding, no WARN |
| prints a `drifted` report with three findings, exits 0 | one `deck-currency-drift` WARN naming `3 findings` and the first by deck, surface and line |
| exits 2 | one `deck-currency-unavailable` WARN naming exit 2 |
| exits 0, prints text that is not JSON | one `deck-currency-unavailable` WARN naming the unreadable report |
| exits 0, prints a verdict of `unknown` | one `deck-currency-unavailable` WARN naming the verdict |
| exits 1 and prints a Python traceback | one `deck-currency-unavailable` WARN naming the crash |
| sleeps past the timeout | one `deck-currency-unavailable` WARN naming the timeout |
| the lookup raises `FileNotFoundError` | one `deck-currency-unavailable` WARN naming the missing script |
| the judged tree holds its own `scripts/<name>` that writes `marker` | the checkout's script runs, `marker` never appears |
| any of the above through `python -m pyforge.doctor.sources deck-currency --json` | exit 0, a JSON list, no `fail` |

</intent-contract>

## Acceptance Criteria

- **AC1 — Current.** A fixture script that prints a `current` report and exits 0 yields exactly one OK finding with
  `check == "deck-currency"` and no WARN.
- **AC2 — Drift.** A script that prints a `drifted` report with three findings and exits 0 yields exactly one
  `deck-currency-drift` WARN whose message names three findings and the first by deck, surface and line, and whose
  evidence carries `script`, the count and the findings (at most 20); the verdict is not read from the exit code.
- **AC3 — Could not run.** Exit 2, an unreadable report, an unknown verdict, a traceback, a timeout, a launch failure and an
  absent script each yield exactly one `deck-currency-unavailable` WARN with `evidence["unevaluable"] is True` and no OK
  finding.
- **AC4 — Checkout copy only.** The call passes `["--json", "--root", <resolved target>]`; a judged tree that carries its
  own `scripts/<name>` never has it run; a meta-test in the pattern of `tests/meta/test_docs_currency_generator_trust.py`
  (which pins `run_check_script` in `docs_currency.py`) pins every `run_argv` call in `deck_currency.py` to a
  checkout-resolved script path and fails when that path is built from `target`.
- **AC5 — Exit domain.** `python -m pyforge.doctor.sources deck-currency --json` exits 0 on every AC1 to AC3 fixture and
  prints findings whose status is `ok` or `warn` only.
- **AC6 — Wired.** `Source.DECK_CURRENCY`, its `REGISTRY` row (`repo`, subject `herald`, owner `doctor`) and its
  `DISPATCH` row exist and the registry, dispatch and models tests cover them; the report schema's `source` enum names it;
  `contract.md` names the source, `deck-currency`, `deck-currency-drift` and `deck-currency-unavailable`, and its inputs;
  `test_public_contract.py` and `test_package_half_is_the_oracle.py` exit 0; the source is absent from
  `_DOCTOR_SOURCE_TASKS` and `doctor check --list` is unchanged.
- **AC7 — fleet-picture.** With the probe stubbed, `fleet-picture` prints one watch line per WARN, and `could not check
  deck currency` when the probe raises (`tests/scripts/test_fleet_picture_deck_currency.py`, in the shape of
  `test_fleet_picture_pages_liveness.py`); `_PROBES` in the CFE meta-test names `deck_currency_findings` and Story 45.3's
  guard passes; `scripts-lib-test.txt` lists the new test file.
- **AC8 — Boundaries hold.** `test_cli_bridge_sole_subprocess.py` stays green (the module imports no `subprocess`);
  `tests/meta/test_source_independence.py` names `deck_currency.py` and finds no `pyforge.herald` import; no test opens a
  socket.
- **AC9 — Mutations.** Each fails a named test: a finding emitted as `fail`; a `drifted` report read as the OK row; an
  unreadable report or script returned as the OK row; the script path built from `target`; `import pyforge.herald` added.
  Restore each.
- **AC10 — The suites.** `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` exits 0 with the speed-budget test
  unchanged; `detectors-ci` exits 0 with no `deck-currency` row; `docs-currency-check` exits 0 (no generated page moved).

## Binding

- Parent Spec capability: `spec-pyforge-doctor` DOCTOR-CAP-101 (FR-34), minted 2026-11-28; beside DOCTOR-CAP-84 and DOCTOR-CAP-91.
- Architecture: AD-2, AD-3, AD-5, AD-12, AD-15 as written; AD-11 does not bind (the spine's § Currency reconciliation —
  2026-11-28).
- Dream: `docs/dreams/pyforge-doctor.md`, the 2026-11-28 entry (doctor judges whether herald's outputs are current).
- Epic: Epic 74, Story 74.1. Ledger key `74-1-doctor-judges-whether-herald-outputs-are-current-and-names-drift-in-fleet-picture`,
  minted `backlog`.
- Deps: herald Story 67.4 (the check script). Story 74.2 does not depend on this one and shares no file.
- Surface: `marshal-policy.toml` `[epic_surfaces]."74"` (added with this mint). `scripts/fleet_picture.py` is allowlisted
  in `scripts/spec_surface_allowlist.txt` and named in `spec-pyforge-marshal`'s surface; reconcile every Spec
  `spec-surface-check` names (`spec-pyforge-doctor`, co-governor `spec-pyforge-core`, `spec-pyforge-marshal`), as Stories
  45.1 and 48.2 did.
- Minted 2026-11-28 in the one chain commit of the herald-currency branch.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` — expected: exit 0, with AC1 to AC6, AC8 and AC9's tests.
- `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_fleet_picture_deck_currency.py -q` — expected: exit 0 (AC7).

**Run before the push (not dispatch gates):**
- `pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_deck_currency.py src/shared/packages/pyforge-doctor/tests/unit/test_sources_dispatch.py src/shared/packages/pyforge-doctor/tests/unit/test_sources_registry.py src/shared/packages/pyforge-doctor/tests/meta/test_docs_currency_generator_trust.py src/shared/packages/pyforge-doctor/tests/meta/test_cli_bridge_sole_subprocess.py src/shared/packages/pyforge-doctor/tests/meta/test_source_independence.py src/shared/packages/pyforge-doctor/tests/meta/test_public_contract.py src/shared/packages/pyforge-doctor/tests/meta/test_package_half_is_the_oracle.py -q` — expected: exit 0.
- `pixi run --frozen -e pyforge-guild python -m pytest .claude/skills/conda-forge-expert/tests/meta/test_fleet_picture_main_attention.py -q` — expected: exit 0 (Story 45.3's guard).
- `pixi run --frozen -e pyforge-guild detectors-ci`, `lint-types`, `flag-gate-check`, `docs-currency-check`, `story-status-check` — expected: exit 0 each.
- `pixi run --frozen -e pyforge-guild python scripts/spec_surface_reconcile.py`, then the memlog entries and the scoped stamps for each Spec `spec-surface-check` names, then `pixi run --frozen -e pyforge-guild spec-surface-check` — expected: exit 0.
- `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight` — expected: exit 0.
- The five mutations of AC9 — expected: each fails its named test.

**Operator, after herald Story 67.4 lands (a live run):**
- `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources deck-currency` — expected: exit 0 and the OK row or one `deck-currency-drift` WARN naming the findings, never a traceback; then `python scripts/fleet_picture.py` shows the WARN under ATTENTION, or no deck-currency line when current.

## Named, not fixed here

- **A finding per deck.** One WARN carries the run's findings in its evidence; one WARN per drifted deck is Spec open
  question 1 of DOCTOR-CAP-101, for the operator to rule once `fleet-picture` has shown the report in use.
- **The schedule and the status artifact.** The weekly routine on the operator's account and the private artifact it
  republishes are the operator's act, `spec-pyforge-herald:HERALD-CAP-66`.
- **The herald wrapper.** Herald's own `herald` command that runs the same script for its author is herald's story; this
  source never calls it.

## Spec Change Log

- 2026-11-28: minted with DOCTOR-CAP-101 / FR-34 and Epic 74 from the station Dream's 2026-11-28 entry and the operator rulings of
  that day. `type: feature`, `flag-exempt: detector-or-gate` (the Story 48.2 precedent). The script's name and contract are
  herald Story 67.4's, read from `spec-pyforge-herald:HERALD-CAP-66` as the herald lane minted it: `scripts/deck_currency.py`,
  one JSON report, exit 0 on either verdict and 2 when it cannot run. `--root <path>` is not named there and is this
  story's one assumption about the script (open question 2 of DOCTOR-CAP-101).
- 2026-11-28 (fix pass, before the mint left the worktree): the first draft read the docs generators' contract (`--check
  --root`, exit 1 for drift) and would have read every drifted report as the OK row; revised to herald's contract. The
  Spec's DOCTOR-CAP-101, the PRD's FR-34, the spine's reconciliation, the Epic's story and the memlog carry the same revision.
- 2026-11-28: in review (integration after wave 3). `_Unavailable` is rooted at `PyforgeError` (pyforge-core's exception-root guard; `contract.md`'s import closure names `pyforge.core.errors`). `pyforge-doctor-test` and `pyforge-doctor-live-test` exit 0, `tests/scripts/test_fleet_picture_deck_currency.py` and the CFE `test_fleet_picture_main_attention.py` exit 0, `docs-currency-check` and `story-status-check` exit 0, `lint-types` exits 0. DOCTOR-CAP-101's capability-ledger finding (`rebuild-never-built`, citing story not `done`) stays until the story lands.
- 2026-11-28: done. The branch was read by six independent adversarial reviewers; their findings were fixed in two rounds, each round verified by a separate reviewer, and every deck re-derived after the fixes.

## Criteria from v6 epics.md (Story 74.1)

As the operator who reads `fleet-picture` to see what needs attention,
I want a Doctor source to run herald's deck currency check from Doctor's own checkout and say, beside the other probes, whether the decks and pages are current,
So that the hand that builds the decks is never the gate that judges them, and a drifted deck reaches me within one run.

**Type:** feature • **Effort:** M • **Deps:** herald:S-67.4 • **FR/AD:** FR-34 ← DOCTOR-CAP-101 (spec-pyforge-doctor); AD-2, AD-3, AD-5, AD-12, AD-15 • Dream 2026-11-28 (doctor judges whether herald's outputs are current) • operator rulings 2026-11-28
**Flag:** none — `flag-exempt: detector-or-gate` (`spec-feature-flag-governance`; the Story 48.2 precedent: a check that judges, and gating it off would bring back the silent-off surface it names)
**Surface:** `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/` (a new `deck_currency.py`; `__init__.py` `REGISTRY`; `__main__.py` `DISPATCH`), `src/shared/packages/pyforge-doctor/src/pyforge/doctor/models.py` (`Source.DECK_CURRENCY`), `src/shared/packages/pyforge-doctor/src/pyforge/doctor/data/report-schema.json`, their tests under `src/shared/packages/pyforge-doctor/tests/` (unit, and the meta tests that pin the sole subprocess site, source independence and the generator-trust pattern), `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md`; `scripts/fleet_picture.py` (one ATTENTION probe) and its test under `tests/scripts/`
**Spec:** `planning-artifacts/specs/spec-74-1-doctor-judges-whether-herald-outputs-are-current-and-names-drift-in-fleet-picture.md`
**Given** herald Story 67.4 ships the deck currency check script (`scripts/deck_currency.py`: standard library and PyYAML, `--json --root <path>`, one JSON report with a `current` or `drifted` verdict, exit 0 on either and 2 when it cannot run), and nothing in Doctor or `fleet-picture` reads its verdict
**When** `python -m pyforge.doctor.sources deck-currency` or `fleet-picture` runs
**Then** the source runs that script from Doctor's own checkout through `cli_bridge.run_argv` and yields one `deck-currency` OK row for a `current` report, one `deck-currency-drift` WARN naming the number of findings and the first by deck, surface and line for a `drifted` report, and one `deck-currency-unavailable` WARN with `unevaluable: true` on exit 2, any other exit, a traceback, a report it cannot read, an absent script or a timeout; every finding is the OK row or a WARN
**And** fixture scripts under tmp_path each yield the stated verdict, the judged target's own copy of the script is never run, the module imports neither `pyforge.herald` nor `subprocess`, `fleet-picture` prints one line per WARN and `could not check deck currency` when the probe raises, `contract.md` names the source, its check codes and its inputs, `detectors-ci` and `doctor check --list` do not move, and `pyforge-doctor-test` is green
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by doctor Story 84.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `DOCTOR-CAP-101` and `DOCTOR-REQ-34` (FR-34). Restored `DOCTOR-CAP-101` on `archive-v6/epics.md` line 4540: Story 74.1's `FR/AD` line names `CAP-101`; `DOCTOR-REQ-34` on `archive-v6/epics.md` line 4540: Story 74.1's `FR/AD` line names `FR-34`.
