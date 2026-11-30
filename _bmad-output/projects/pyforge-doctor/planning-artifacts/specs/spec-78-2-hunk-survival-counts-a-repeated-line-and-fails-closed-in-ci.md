---
title: '78.2: hunk survival counts a repeated line and fails closed in CI'
type: 'feature'
created: '2026-11-30'
status: 'draft'
story: 78-2-hunk-survival-counts-a-repeated-line-and-fails-closed-in-ci
spec: spec-pyforge-doctor
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py'
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__main__.py'
  - 'src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_counts.py'
  - 'src/shared/packages/pyforge-doctor/tests/unit/test_live_hunk_survival_pilot_probes.py'
  - 'src/shared/packages/pyforge-doctor/tests/unit/test_sources_unmeasured.py'
  - 'src/shared/packages/pyforge-doctor/tests/unit/test_sources_dispatch.py'
  - '.claude/skills/pyforge-doctor/'
  - '.claude/skills/.export-manifest.json'
  - 'AGENTS.md'
  - '.github/workflows/detectors.yml'
  - 'tests/scripts/test_detectors_blocking_steps.py'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_detectors_blocking_steps.py'
  - '_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/contract.md'
  - '_bmad-output/projects/pyforge-doctor/planning-artifacts/deferred-work-ledger.md'
  - 'pixi.toml'
  - 'environment.yaml'
  - 'docs/how-to/pixi-tasks.md'
  - 'docs/how-to/run-a-deferral-burn-down.md'
  - 'docs/how-to/run-and-understand-detectors.md'
  - 'docs/map.yaml'
  - '_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-78-2-hunk-survival-counts-a-repeated-line-and-fails-closed-in-ci.md'
context:
  - _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/SPEC.md
  - _bmad-output/projects/pyforge-doctor/planning-artifacts/epics.md
  - _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-77-2-a-resolved-row-s-fix-survives-the-branch-and-a-test-only-row-touches-only-tests.md
  - _bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-38-1-the-cursor-pilot-s-four-warden-fixes.md
  - docs/dreams/pyforge-doctor.md
  - AGENTS.md
warnings: []
deferred:
  - summary: >-
      `ledger-regression` has the lost-base hole this story closes for `hunk-survival`: an unresolvable base or head
      is a cannot-evaluate WARN, which exits 0 in its blocking Detectors step.
    evidence: >-
      `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py:513-532` returns one WARN for an
      unresolvable base (`:534-549` for head), and `.github/workflows/detectors.yml:297-298` runs the source bare in
      its blocking step (ruling 2026-09-14). This story makes `--fail-unevaluable` valid for `hunk-survival` only. The
      planner's call recorded with ruling D30 of 2026-11-30 keeps the hole out of this story: it is recorded as a
      deferred row in a later Story.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py
    severity: medium
---

<intent-contract>

## Intent

**Problem:** The Cursor pilot's audit (warden Story 38.1, § Audit, findings D2 and D3) found two holes in `hunk-survival`.

- **A revert of one site of a repeated line reads as "stands"** (`DW-doctor-cursor-pilot-2026-11-30-2`). `_undone`
  (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py:242-258`) tests membership. A hunk's
  added lines are gone only when none of them is anywhere in the file (`:257`), and `present` is the set of head's
  stripped lines (`:407`). So when a fix's line also occurs elsewhere in the file, a later commit that removes it at
  the fix's own site leaves it "present". Audit probes on `39eade43aa`: reverting only the `OsvEngine` pre-flight site
  of `03a5cff7a6` (`engines.py:1781`; the same `argv=OSV_SCANNER_VERSION_ARGV,` sits in `run_doctor_checks`), or only
  the `cli.py:1857` line of `6469e67443` (`warn_as_error=config.warn_as_error,`, which repeats at `cli.py:1780`), gives
  exit 0.
- **A range it cannot read passes the blocking step** (`DW-doctor-cursor-pilot-2026-11-30-3`). An unresolvable base is
  one `hunk-survival-unevaluable` WARN (`_unevaluable`, `hunk_survival.py:542-549`). `exit_code_for` never fails on a
  WARN (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/verdict.py:51-63`), and the blocking step runs the
  source bare (`.github/workflows/detectors.yml:319-320`). Re-run 2026-11-30:
  `python -m pyforge.doctor.sources hunk-survival --base refs/heads/no-such-ref --head HEAD` exits 0. Today
  `fetch-depth: 0` (`detectors.yml:170`) keeps the base resolvable, so the hole is latent.

**Approach, part 1: count, with one guard.** The row offers two remedies: count occurrences base against head, or anchor
each `+` line to its hunk's context window. The choice is to count. Each candidate rule was replayed read-only against
real history (`sim2_78_2.py`, `sim3_78_2.py` in the planning scratch folder), with the audit's two probes reverted in
memory, never committed:

| Rule | Probes caught | `29ed526669..870b8c6437` | `29ed526669..3bc0160e1d` | `71ddb7d220..61a9c63eeb` |
|---|---|---|---|---|
| A: membership (shipped, Story 77.2) | 0 of 2 | 15 FAILs | 18 | 0 |
| B: count only | 2 of 2 | 17: +2 false | 20: +3, -1 | 0 |
| C: context window only | 2 of 2 | 21: +6 false | 27: +9 | 0 |
| F: count, with a guard on pure additions (chosen) | 2 of 2 | 15, the same set as A | 19: +1 | 0 |

Counting is what tells a repeated line apart: membership cannot see that one of two copies is gone. Counting alone
has one false class. Steward's `d093c2cb8f` folded two `timeout=_AGE_TIMEOUT_S,` sites of `keys.py` into one helper,
`_age_to`, and B reads that refactor as a revert of `DW-1-3-6` and `DW-1-3-7`. Only a hunk that removed no telling
line can be read that way, because a modified hunk also needs its removed line back. The context window alone reads
tests that the audit rebuilt nearby as reverts (6 and 9 extra rows, all test files). So the window is used only as a
guard for a pure addition: such a hunk is undone by count only when its own pre-image (its context, in order) reads
contiguous at head again. A revert restores that; a refactor does not. The 2026-11-29 membership rule stays the floor,
so no verdict of Story 77.2 is lost: F drops no row on either replay.

The one added row is `DW-FU-3-2-9` (marshal). `b54606d053` added `test_fold_quarantines_infinity` to
`tests/unit/test_journal.py`. The audit's `f90f9544ca` removed it and added a parametrized
`test_fold_quarantines_a_nonfinite_json_constant` elsewhere in the file. The row's line now cites the new test, but no
line names `f90f9544ca`, so the judged commit is still `b54606d053`, whose test is gone at its site. The finding is
true to the rule, and its remedy is the documented one: re-cite the row with a line naming the commit that holds the
fix now. The range is history, so this story records the finding and moves no marshal row.

The rule, written for `_undone`: a hunk stands while the lines it left read contiguous at head (unchanged). Otherwise it
is undone when either holds:

- (a) the 2026-11-29 rule: none of its telling added lines is in the file, and every telling removed line is;
- (b) counted against the fix commit's own post-image (one more cached `git show <commit>:<path>`): each telling line
  it added occurs at head fewer times by at least its copies in the hunk; each telling line it removed occurs at least
  its copies more; and either it removed a telling line, or its pre-image (`_Hunk.found`, its context and removed lines
  in order) reads contiguous at head.

When every telling line occurs once in the hunk and nowhere else in the file, (b) adds nothing to (a). Update the
module docstring (`hunk_survival.py:34-48`), including its count "this rule 18" (`:45-46`), which becomes 19.

**Approach, part 2: fail closed in the blocking step.** `python -m pyforge.doctor.sources` gains
`--fail-unevaluable`, valid for `hunk-survival` only (an argparse error otherwise, as `--base` is,
`sources/__main__.py:316-323`). `hunk_survival.gather` gains a keyword `unevaluable_fails: bool = False`. With it, the
cannot-evaluate finding, and the outer `degrade_on_exception` WARN when `models.is_gather_failure` reads it as one, is a
FAIL with check `hunk-survival-unevaluable`. Its evidence keeps `unevaluable: true`. `verdict.py` does not change, and
neither does any other source. The blocking step's `run:` becomes
`${{ steps.py.outputs.cmd }} -m pyforge.doctor.sources hunk-survival --fail-unevaluable`. The advisory sweep and the
`hunk-survival-check` task run it without the flag, so they keep the WARN and `scripts/detectors.py` keeps reading the
row `unmeasured` (AD-15). That keeps a laptop without `origin/main` green while CI fails closed. On every Detectors
event (`pull_request`, a push to `main`, `workflow_dispatch`), `actions/checkout` with `fetch-depth: 0` fetches
`refs/remotes/origin/main`, so the flag reds only a checkout that really lost its base. AD-15's rule says a source that
cannot measure "reports one cannot-evaluate WARN", so the spine gains one clause for the flag (see the Living CAP
citations).

Ledger key: `78-2-hunk-survival-counts-a-repeated-line-and-fails-closed-in-ci`. Type / Effort / Deps: feature / M /
78.1 (same PR; both edit `hunk_survival.py` and the how-to). Flag: `flag-exempt: detector-or-gate`.

### Living CAP citations

- spec-pyforge-doctor CAP-102, amended 2026-11-30: survival is stated as the code judges it (the in-process rule, never
  `git apply`; Story 77.2's recorded deviation), with the count clause and its guard; and `--fail-unevaluable`. No new
  capability.
- spec-pyforge-doctor AD-15 gains one clause: a blocking CI step may run a source with `--fail-unevaluable` (for
  `hunk-survival` only), and its cannot-evaluate finding is then a FAIL; the aggregate and every other caller keep the
  WARN. AD-2 holds: the finding is a FAIL, so no WARN changes an exit code.
- The workflow line, `tests/scripts/test_detectors_blocking_steps.py` and steward's meta-test are steward's surface
  (steward Story 155.1): a co-governor memlog line on spec-pyforge-steward, with no steward CAP text change.

## Boundaries & Constraints

**Always:**
- Write each fixture case first in the new package-half module `tests/unit/test_sources_hunk_survival_counts.py`. Run it
  on the unchanged source. It must fail, and its exit code goes in the Spec Change Log. The cases:
  - a modified hunk whose added and removed lines each also occur elsewhere, reverted at its own site only (undone);
  - a pure addition whose line repeats elsewhere, deleted at its own site only (undone);
  - two added copies folded into one helper that keeps the line once (stands);
  - a test removed at its site and rebuilt elsewhere in the file (undone, the `DW-FU-3-2-9` shape);
  - an unreverted fix (stands);
  - `--fail-unevaluable` on an unresolvable base (FAIL, exit 2), and without it (WARN, exit 0).
- Keep the 2026-11-29 rule as the floor: a hunk it reads as undone stays undone.
- Plain git only, read-only. The post-image read goes through `_Repo.show`, cached like every other blob read.
- Add `hunk-survival` to `test_sources_unmeasured.py`'s `DETECTORS_CI_NAMES` and `BORN_UNEVALUABLE_NAMES`. Story 77.2
  left it out, though it is a `detectors-ci` row (`scripts/detectors.py:373`) and an empty tree gives its unevaluable
  WARN.
- In `.github/workflows/detectors.yml`, change the hunk-survival step's `run:` only, and extend its comment
  (`:314-318`) to name `--fail-unevaluable` and `DW-doctor-cursor-pilot-2026-11-30-3`. In steward's
  `tests/meta/test_detectors_blocking_steps.py`, update `_BLOCKING` (`:26-29`) to the new command. In
  `tests/scripts/test_detectors_blocking_steps.py`, `_step_argv` (`:40-46`) reads the step whose `run:` starts with the
  source's command. A new case clones with no `refs/remotes/origin/main` and asserts that the step's own command exits 2
  with a `hunk-survival-unevaluable` FAIL in its JSON.
- The compiled doctor skill: the new argument moves `main` in `sources/__main__.py` (`:297`), which
  `provenance-map.json` anchors. Re-anchor it through the SKF tools, never by hand, as Story 77.2 did for 0.1.7: the
  export moves to 0.1.8, and `AGENTS.md`'s SKF block line and `.claude/skills/.export-manifest.json` follow. This edits
  the AGENTS.md SKF block before scribe Story 43.1's cut (the PR's AGENTS.md hand order).
- Update the `hunk-survival-check` task description (`pixi.toml:1638-1640`): the count clause, and "a FAIL with
  `--fail-unevaluable`, as the blocking Detectors step runs it". The task's `cmd` does not change. Then run
  `docs-pixi-tasks` and `pyforge steward estate reconcile`, as Story 78.1 does.
- Re-read and amend, each with `verified:` moved to the day of the change:
  - `docs/how-to/run-a-deferral-burn-down.md`, step 4 (`:108-116`): the check reads a revert of one site of a
    repeated line, and in CI it fails when it cannot read the branch's range;
  - `docs/how-to/run-and-understand-detectors.md`, line 32: `hunk-survival` blocks with `--fail-unevaluable`.
- Close `DW-doctor-cursor-pilot-2026-11-30-2` and `-3`, each in the commit that carries its fix and test, with a
  `fixed:` line that Story 78.1's rules pass.
- Run both doctor suites before each commit, and read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never pass `--fail-unevaluable` from `scripts/detectors.py`, the `hunk-survival-check` task or `pr-preflight`. The
  flag belongs to the blocking CI step alone.
- Never make `--fail-unevaluable` valid for another source in this story. `ledger-regression`'s same lost-base hole is
  a deferred row for a later Story (the planner's call recorded with ruling D30 of 2026-11-30), named in this spec's
  `deferred:`.
- Never change `verdict.py`, `exit_code_for` or the exit domain `{0, 2, 130}`.
- Never use `git apply`, and never write a temporary tree.
- Never re-cite or reopen another station's row from a historical replay.
- Never list `docs/how-to/run-a-deferral-burn-down.md` in this spec's `context:` (Story 78.3's trigger).
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

</intent-contract>

## Acceptance Criteria

**Given** `_undone` tests membership, so a revert of one site of a fix whose line repeats elsewhere in the file reads as
"stands", and an unresolvable base is a WARN that exits 0 in the blocking Detectors step
**When** the undone rule counts each telling line against the fix commit's own post-image (a pure addition also needs its
own pre-image back at head), keeping the 2026-11-29 rule as its floor, and the blocking step runs the source with
`--fail-unevaluable`
**Then** the audit's two probes FAIL (only the `OsvEngine` site of `03a5cff7a6`, only the `cli.py:1857` line of
`6469e67443`), a refactor that folds two copies into one helper passes, and a lost base FAILs that step as
`hunk-survival-unevaluable`
**And** the burn-down replay keeps Story 77.2's 15 `hunk-survival` FAILs, the audited replay reads 19 (77.2's 18 plus
`DW-FU-3-2-9`, explained above), the sweep and `hunk-survival-check` keep the WARN, and the doctor and steward suites exit 0

- **AC1: the fixture cases fail before and pass after.** Expected: exit 0 (and exit 1 on the unchanged source,
  recorded).

  ```bash
  pixi run -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_counts.py -q
  ```

- **AC2: the audit's two probes fail.** Expected: exit 0. In a `--shared` clone at `61a9c63eeb` in `tmp_path`, one probe
  commit reverts only the `OsvEngine` pre-flight site and another only the `cli.py:1857` line. Each asserts that
  `python -m pyforge.doctor.sources hunk-survival --base 71ddb7d220 --head <probe> --json` exits 2 with a
  `hunk-survival` FAIL naming `DW-5-1-5` (resp. `DW-6-5-2`) and the file. The unreverted `61a9c63eeb` exits 0.

  ```bash
  pixi run -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_live_hunk_survival_pilot_probes.py -q -k repeated
  ```

- **AC3: the burn-down replay keeps its verdict.** Expected: exit 0. The source exits 2 with a JSON array holding exactly
  15 `hunk-survival` FAILs, among them the four rows of Story 77.2's AC2.

  ```bash
  pixi run -e pyforge-guild python -c "import json,subprocess,sys; p=subprocess.run([sys.executable,'-m','pyforge.doctor.sources','hunk-survival','--base','29ed526669','--head','870b8c6437','--json'],capture_output=True,text=True); f=json.loads(p.stdout or 'null'); ids={x['evidence'].get('id') for x in f or [] if x['check']=='hunk-survival' and x['status']=='fail'}; ok=p.returncode==2 and len(ids)==15 and {'DW-atlas-egm-2026-11-1','DW-FU-53-3','DW-2-9-1'}<=ids and 'DW-marshal-87-14' in p.stdout; sys.exit(0 if ok else 1)"
  ```

- **AC4: the audited replay reads 19, with the one row explained.** Expected: exit 0. Exit 2, 19 `hunk-survival` FAILs,
  `DW-FU-3-2-9` among them, and neither `DW-1-3-6` nor `DW-1-3-7`.

  ```bash
  pixi run -e pyforge-guild python -c "import json,subprocess,sys; p=subprocess.run([sys.executable,'-m','pyforge.doctor.sources','hunk-survival','--base','29ed526669','--head','3bc0160e1d','--json'],capture_output=True,text=True); f=json.loads(p.stdout or 'null'); ids={x['evidence'].get('id') for x in f or [] if x['check']=='hunk-survival' and x['status']=='fail'}; ok=p.returncode==2 and len(ids)==19 and 'DW-FU-3-2-9' in ids and not ids & {'DW-1-3-6','DW-1-3-7'}; sys.exit(0 if ok else 1)"
  ```

- **AC5: the flag fails closed, and the bare source keeps its WARN.** Expected: exit 0. With the flag: exit 2 and a
  `hunk-survival-unevaluable` FAIL. Without it: exit 0 and the same check as a WARN.

  ```bash
  pixi run -e pyforge-guild python -c "import json,subprocess,sys; r=lambda *a: subprocess.run([sys.executable,'-m','pyforge.doctor.sources','hunk-survival','--base','refs/heads/no-such-ref','--json',*a],capture_output=True,text=True); s=lambda p: {(x['check'],x['status']) for x in json.loads(p.stdout or '[]')}; a=r('--fail-unevaluable'); b=r(); ok=a.returncode==2 and ('hunk-survival-unevaluable','fail') in s(a) and b.returncode==0 and ('hunk-survival-unevaluable','warn') in s(b); sys.exit(0 if ok else 1)"
  ```

- **AC6: the blocking step runs the flag and reds a lost base.** Expected: exit 0 for each (the second is the CI lane's
  own task).

  ```bash
  pixi run -e pyforge-guild python -m pytest tests/scripts/test_detectors_blocking_steps.py -q
  pixi run -e pyforge-guild scripts-lib-test
  ```

- **AC7: steward's pin of the blocking steps holds.** Expected: exit 0 for each.

  ```bash
  pixi run -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_detectors_blocking_steps.py -q
  pixi run -e pyforge-steward pyforge-steward-live-test
  ```

- **AC8: the task keeps the bare command, and the branch is green.** Expected: exit 0 for each.

  ```bash
  pixi run -e pyforge-guild python -c "import tomllib,sys; t=tomllib.load(open('pixi.toml','rb')); sys.exit(0 if t['feature']['guild-tasks']['tasks']['hunk-survival-check']['cmd']=='python -m pyforge.doctor.sources hunk-survival' else 1)"
  pixi run -e pyforge-guild hunk-survival-check
  ```

- **AC9: the flag is in the contract, and the docs are current.** Expected: exit 0 for each.

  ```bash
  python3 -c "import sys; t=open('_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/contract.md').read(); sys.exit(0 if '--fail-unevaluable' in t else 1)"
  pixi run -e pyforge-guild docs-currency-check
  ```

- **AC10: the rows are proved.** Expected: exit 0 for each.

  ```bash
  pixi run -e pyforge-guild pyforge steward preflight prove-row DW-doctor-cursor-pilot-2026-11-30-2 --station doctor
  pixi run -e pyforge-guild pyforge steward preflight prove-row DW-doctor-cursor-pilot-2026-11-30-3 --station doctor
  ```

- **AC11: doctor's package suite passes.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-doctor pyforge-doctor-test
  ```

- **AC12: doctor's live-tree suite passes, the re-anchored skill included.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-doctor pyforge-doctor-live-test
  ```

- **AC13: lint and types pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild lint-types
  ```

## Binding

- Capabilities: spec-pyforge-doctor CAP-102 (amended 2026-11-30); AD-15 (one clause added 2026-11-30); no other AD
  moves.
- Rows: `DW-doctor-cursor-pilot-2026-11-30-2` and `DW-doctor-cursor-pilot-2026-11-30-3` (doctor's
  `deferred-work-ledger.md`), from warden Story 38.1's § Audit, findings D2 and D3.
- Dream: `docs/dreams/pyforge-doctor.md`, the 2026-11-30 entry on the Cursor pilot's audit.
- Rulings: D30 and D31 of 2026-11-30; D1 of 2026-11-29 (the blocking step whose command this story changes). All are
  recorded in section 1 of the Tier-3 gap analysis
  `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`.
- Co-governor: spec-pyforge-steward, for `.github/workflows/detectors.yml`, `tests/scripts/test_detectors_blocking_steps.py`
  and steward's `tests/meta/test_detectors_blocking_steps.py` (memlog line, scoped stamp; no CAP text change).
- Epic: Epic 78. Ledger key: `78-2-hunk-survival-counts-a-repeated-line-and-fails-closed-in-ci`.
- Landing: branch `harness-parity-phase3`, one PR (D30); after Story 78.1, before Story 78.3.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a
  scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the Phase 3 planning commit of branch `harness-parity-phase3` from the station Dream's entry of
  that date and the rulings it names. Status `draft`; the ledger key reads `backlog`. Nothing is implemented.
  The rule was chosen on read-only replays at `61a9c63eeb` (the table in the Intent): count with a guard on pure
  additions catches both audit probes, keeps every Story 77.2 verdict and adds one explained row.
