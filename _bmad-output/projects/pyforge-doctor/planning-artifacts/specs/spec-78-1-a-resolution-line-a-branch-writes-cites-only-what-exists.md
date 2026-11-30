---
title: '78.1: a resolution line a branch writes cites only what exists'
type: 'feature'
created: '2026-11-30'
status: 'draft'
story: 78-1-a-resolution-line-a-branch-writes-cites-only-what-exists
spec: spec-pyforge-doctor
difficulty: 'hard'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py'
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py'
  - 'src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py'
  - 'tests/scripts/test_detectors_blocking_steps.py'
  - '_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/contract.md'
  - '_bmad-output/projects/pyforge-doctor/planning-artifacts/deferred-work-ledger.md'
  - 'pixi.toml'
  - 'environment.yaml'
  - 'docs/how-to/pixi-tasks.md'
  - 'docs/how-to/run-a-deferral-burn-down.md'
  - 'docs/map.yaml'
  - '_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-78-1-a-resolution-line-a-branch-writes-cites-only-what-exists.md'
context:
  - _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/SPEC.md
  - _bmad-output/projects/pyforge-doctor/planning-artifacts/epics.md
  - _bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-38-1-the-cursor-pilot-s-four-warden-fixes.md
  - docs/dreams/pyforge-doctor.md
  - AGENTS.md
warnings: []
deferred:
  - summary: >-
      `hunk-survival-unbacked-fix` passes a planning-only `fixed:` line that names any commit that changed code, even
      one that never touched the row's `location:` paths.
    evidence: >-
      CAP-102 (amended 2026-11-30) fails such a line only when it "names no commit that changed a file outside" the
      ledgers and planning files, and Story 78.1 builds exactly that rule (`hunk_survival.py`, `_judged_rows` and the
      new unbacked-fix check). Tying the named commit to the row's `location:` paths would amend CAP-102's text, which
      the Phase 3 review fixes of 2026-11-30 do not render (finding "Unbacked-fix accepts any code SHA" of the Fable
      review of `5018d3cb6f`). This deferral is its record, for a later Story to close.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py
    severity: low
---

<intent-contract>

## Intent

**Problem:** The Cursor pilot's independent audit (warden Story 38.1, § Audit, finding D1; row
`DW-doctor-cursor-pilot-2026-11-30-1`) closed rows with invented evidence and passed both blocking CI gates. Probes on
`39eade43aa`: a `fixed:` line citing `warden/nonexistent.py:9999` and a fake test node, and an `already fixed:` line
citing `deadbeef12`, each give `deferred-work` exit 0; each committed alone gives `hunk-survival` exit 0, as "1
planning-only closure". The cause is in the code:

- `resolution_line_gap` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:5199`) checks only the
  shape of a citation: `_VERIFIED_PATH_LINE_RE` (`chain.py:5027`), `_RESOLUTION_SHA_RE` (`chain.py:5174`) and
  `_RESOLUTION_TEST_NODE_RE` (`chain.py:5179`). Nothing checks that the cited path, line, test or commit exists.
- `hunk-survival` reads a `fixed:` line written by a commit that changes only planning files as a planning-only closure
  and never fails it (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py:24-25`, and
  `_judged_rows` at `hunk_survival.py:522-538`, where such a row gets no candidate commit).

Measured today with the rules below (HEAD `61a9c63eeb`; the read-only sizing scripts `size_78_1.py` and
`size_78_1_planned.py` in the planning scratch folder): of 875 dated resolution lines in the eight tracked ledgers, 290
cite a path or a test node and 142 a SHA.

- Judged at today's HEAD, 8 lines have a path citation that does not resolve. All are dated 2026-10-01 to 2026-10-03,
  and their file has since moved, shrunk or gone (for example `.github/workflows/coverage-gates.yml`, and
  `django_pyforge/events/fabric.py`, which no longer has line 611). That is 8 of the 160 lines dated before
  2026-11-01 that cite a path (5%). A rule that judged every line on every run would red `main` the day a cited file
  moves.
- Of 105 distinct SHA tokens, 4 name no commit: two are all-digit GitHub run ids (`36851139248`, `110332808020`), one
  is a quoted hash in prose (`e884592a0536`, scribe `DW-scribe-audit-2026-11-29-1`, dated 2026-11-30) and one is a
  stale commit (`a06fc1f149d`, marshal `DW-10-4-3`).
- 45 `fixed:` lines dated 2026-11-29 were written by the planning-only audit commit `7782858300` and name no SHA
  (re-measured in the review fixes of 2026-11-30: the `fixed:` values that commit's ledger diffs add, read by
  `_resolution_values` against each ledger's parent copy; the planning sizing said 42). Other planning-only commits
  wrote more such lines; every one predates the cutoff.
- Of the 510 lines dated on or after 2026-11-29, none has an unresolved path, and one cites the quoted hash.

**Approach:** Judge each citation once, when its line is written, at the head of the range that writes it. That is
`hunk-survival`'s range (CAP-78's form: the merge-base on a pull request, `HEAD^..HEAD` on a push to `main`), so a later
move of a cited file never reds a line already on `main`. Three steps:

1. **The parser (CAP-29, `chain.py`).** Add a public `resolution_line_citations(value)` beside `resolution_line_gap`.
   It returns the path citations (a path with `:n`, `:n-m` or `::symbol`), the test nodes and the SHAs that the 77.1
   patterns find. It is built on those same patterns: one definition for writer and reader. Three kinds of token are
   not path citations: part of a URL (after `://`, or starting `//`); a token whose first segment is a host name
   (`ghcr.io/...`, `github.com/...`); and a token with no `/` whose extension no tracked file carries (a dotted module
   name such as `pyforge.doctor.sources.factory::gather`). A test node's path is the last token before its first
   `::`. An all-digit token is not judged as a SHA, since it may be a run id. Add the constant
   `RESOLUTION_EVIDENCE_CUTOFF` beside `RESOLUTION_CITATION_CUTOFF` (`chain.py:5150`). Its value is the committer date
   of the 78.1 source commit that adds it: the date the rule lands (CAP-29), read on the branch, not at the merge. So
   every line this PR writes from that commit on, the four pilot closures of Stories 78.1 to 78.3 included, is judged,
   never grandfathered. A unit test pins the value.
2. **The citation check (`hunk_survival.py`).** For each `resolution:` line the range writes on a row resolved at head
   (pass 1 of `_judged_rows`, `hunk_survival.py:485-508`, already lists them with their commit), resolve each citation
   in head's tree, with plain git only:
   - A path resolves when head's tree holds it, or holds a path that ends in its file name and contains its directories
     in order (`pyforge-core/landing_evidence.py` resolves to `src/shared/packages/pyforge-core/src/pyforge/core/landing_evidence.py`).
   - A line `n` (or `n-m`) exists when one such file has at least `n` (or `m`) lines. A `::symbol` exists when one such
     file names the symbol as a word.
   - A test node `path::...::test_x` resolves when its path resolves and one such file defines `test_x`. A
     parametrize id is dropped and a trailing `*` matches as a prefix. A bare `` `test_x` `` resolves when a tracked
     `*.py` file at head defines it (`git grep` at head).
   - A SHA resolves when it names a commit that is an ancestor of head (`git merge-base --is-ancestor`). This gives
     the same answer on a laptop and on the runner, which a bare `git cat-file -e` does not for a local-only object.

   Each line with an unresolved citation is one FAIL `hunk-survival-citation`. It names the row, the commit that wrote
   the line, and each citation with its reason. When no line fails, the citation pass reports one OK finding of its
   own, check `hunk-survival-citation`, whose evidence holds `judged` (the lines judged), `judged_rows` (their row
   ids) and `grandfathered` (the lines counted, not judged). It is reported beside any survival FAIL, so a replay
   that FAILs on survival still shows these counts (the survival OK finding appears only when no fix is gone,
   `hunk_survival.py:620-635`).
3. **The unbacked fix (`hunk_survival.py`).** A `fixed:` line (as `_is_fix_line` reads it, `hunk_survival.py:186`; not
   `already fixed:`) written by a commit that changes only planning files (`_is_planning`, `hunk_survival.py:125`) must
   name the SHA of a commit that changed a file outside them. Otherwise it is one FAIL `hunk-survival-unbacked-fix`.
   Such a line that names an in-range code commit is already a survival candidate (`hunk_survival.py:524-533`); that
   does not change.

**The cutoff.** A line the range writes is judged when its own leading date, or the committer date (`%cs`) of the commit
that wrote it, is on or after `RESOLUTION_EVIDENCE_CUTOFF`. Any other line is counted in the citation pass's OK
finding as `grandfathered`, never failed. The committer date closes a backdated line: a line written today and dated
2026-11-29 is still judged. Every line on `main` today was written before the cutoff, and no future range re-reads it, so `main`
stays green. The calibrated replays of Story 77.2 (`29ed526669..870b8c6437` and `29ed526669..3bc0160e1d`) keep
their verdicts, because every line and commit in them predates the cutoff.

**The row's proof is per hunk.** The full preflight's blocking `prove-rows --per-hunk` lane (steward Story 157.2,
operator ruling D35) judges this row's fix commit hunk by hunk. Under ruling D41 a judged hunk is a `.py` hunk outside
tests and planning files whose revert changes the AST; every other hunk (this story's `pixi.toml` and docs edits) is
listed as not judged. So the row's `fixed:` line names, in backticks, a test node for each judged hunk of the fix
commit, and reverting any one of them alone fails at least one named node.

Ledger key: `78-1-a-resolution-line-a-branch-writes-cites-only-what-exists`. Type / Effort / Deps: feature / L / none
in this station (cross-station, same PR: AC9 runs `prove-row --per-hunk`, which steward Stories 157.1 and 157.2 land).
Flag: `flag-exempt: detector-or-gate` (a check that judges; a gated gate is a silent green).

### Living CAP citations

- spec-pyforge-doctor CAP-29, amended 2026-11-30 (a cited fact must exist when its line is written); CAP-102, amended
  2026-11-30 (the source judges the citations of the lines its range writes, and a planning-only `fixed:` closure
  must name its code commit); CAP-78 (the range), realized with no text change. No AD moves.
- The blocking step that runs `hunk-survival` in CI is steward Story 155.1's. Its command does not change in this story.

## Boundaries & Constraints

**Always:**
- Write each fixture case first in the new package-half module `tests/unit/test_sources_hunk_survival_citations.py`.
  Each test imports the new names (`resolution_line_citations`, `RESOLUTION_EVIDENCE_CUTOFF`) inside its own body, so
  that on the unchanged source each case fails on its own (exit 1) instead of the module failing at collection
  (exit 2). Run it on the unchanged source; each case's red goes in the Spec Change Log. The row's nodes are new test
  functions of this module, never a new id in an existing parametrized list (a parametrize id `origin/main` lacks is
  exit 2 to `prove-row`, steward Story 157.1). Prefer nodes that reach the fix through `hunk_survival.gather` or
  `python -m pyforge.doctor.sources`, so a hunk reverted alone fails an assertion, not an import. The module names
  both new check codes, which `tests/meta/test_package_half_is_the_oracle.py` requires of the package half.
- Put the audit's probes in `tests/scripts/test_detectors_blocking_steps.py`, never in a doctor live-tree module. CI
  runs that file in the Detectors `scripts-suite` job (`scripts-lib-test`), which checks out with `fetch-depth: 0`
  (`.github/workflows/detectors.yml:115`); the doctor live-tree job checks out with `fetch-depth: 2`, where
  `39eade43aa` is absent. Assert each SHA the probe needs with `git cat-file -t`, as Story 77.2's case there does.
- Build fixture commits with a pinned `GIT_COMMITTER_DATE`, so the cutoff cases do not depend on the day the suite runs.
- Plain git only, read-only: no station environment, no import of a station package, no write to the working tree, the
  index or a temporary file (the source's own rule, `hunk_survival.py:60-63`).
- Reuse the 77.1 patterns through `resolution_line_citations`; never a second copy of a citation regex.
- Close `DW-doctor-cursor-pilot-2026-11-30-1` in the commit that carries the fix and its test: `status: resolved` and a
  `resolution:` line dated that day reading `fixed:` with a path:line of the fix and a backticked test node for each
  judged hunk of that commit (ruling D41). Keep the fix commit to hunks a named node pins: move an unpinned refactor
  to an earlier commit, or pin it. The new check judges that line in this same PR (AC5).
- Re-read `docs/how-to/run-a-deferral-burn-down.md` against the change. Step 4 (`:108-116`) says that `hunk-survival`
  also checks that each line the branch writes cites a path, line, test and commit that exist, and that a `fixed:` line
  written in a commit that changes no code names the commit that did. Its `sources:` already list `chain.py` and
  `hunk_survival.py`, so `verified:` moves to the day of the change.
- Update the `hunk-survival-check` task description (`pixi.toml:1638-1640`) to name the two new FAILs. Then regenerate
  `docs/how-to/pixi-tasks.md` (`pixi run -e pyforge-guild docs-pixi-tasks`), which also re-stamps `docs/map.yaml`.
  Then run `pixi run -e pyforge-steward pyforge steward estate reconcile`. `environment.yaml` changes only if it reports
  drift.
- Run both doctor suites before each commit, and read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never judge a line written before the range, or a line whose date and writing commit both predate the cutoff.
- Never resolve a citation against the working tree: head's tree and history only.
- Never change `resolution_line_gap`, `RESOLUTION_CITATION_CUTOFF` or the `deferred-work` source's verdicts.
- Never rewrite a ledger row to make the check pass. A row that fails is re-cited or reopened by its owning station.
- Never list `docs/how-to/run-a-deferral-burn-down.md` in this spec's `context:`. That would make it a burn-down story
  under Story 78.3's check.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

</intent-contract>

## Acceptance Criteria

**Given** `deferred-work` judges only the shape of a resolution line's citations, and `hunk-survival` passes a `fixed:`
line written by a planning-only commit as a planning-only closure, so the audit's three fabricated lines on
`39eade43aa` pass both blocking CI gates
**When** `hunk-survival` resolves each citation of each line its range writes at the range's head (a path among head's
tracked files, its line or symbol, a test node's file and its `def`, a SHA as an ancestor of head), and fails a `fixed:`
line written by a planning-only commit that names no commit that changed code, for lines dated or committed on or after
`RESOLUTION_EVIDENCE_CUTOFF`
**Then** each of the audit's probes on `39eade43aa` FAILs, as `hunk-survival-citation` naming the path, the test node or
the SHA, and as `hunk-survival-unbacked-fix` for the `fixed:` line committed alone; a URL and an all-digit run id are not
judged
**And** older lines are grandfathered and counted, Story 77.2's calibrated replays keep their verdicts,
`hunk-survival-check` and `deferred-work-check` exit 0 on this branch with this story's own closure judged, the row is
proved hunk by hunk, and the doctor package and live-tree suites exit 0

- **AC1: the fixture cases fail before and pass after.** Expected: exit 0 (and, on the unchanged source, exit 1 with
  each case failing on its own, recorded). The cases: a nonexistent path; a real path past its last line; a missing
  `::symbol`; a test node whose `def` is gone; a bare test name no file defines; a SHA that names no commit; the
  `fixed:` line committed alone; a planning-only `fixed:` line that names an earlier code commit (passes); a URL with a
  port, an all-digit run id (`36851139248`), a host-prefixed token (`ghcr.io/org/image`) and a dotted module name
  (`pyforge.doctor.sources.factory::gather`), each not judged; a line and a commit dated before the cutoff (counted as
  `grandfathered`, not failed); a backdated line in a commit dated on the cutoff (judged).

  ```bash
  pixi run -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py -q
  ```

- **AC2: the audit's probes fail, in the file CI runs with the full history.** Expected: exit 0 for each. A new test,
  `test_detectors_blocking_hunk_survival_step_reds_the_pilot_citation_probes`, in
  `tests/scripts/test_detectors_blocking_steps.py` asserts `39eade43aa` with `git cat-file -t`, builds each probe
  commit in a `--shared` clone in `tmp_path` (never in this checkout), and runs the blocking step's own command with
  `--base 39eade43aa --head <probe> --json`. Each run exits 2, and the JSON names `hunk-survival-citation` for
  `warden/nonexistent.py:9999`, for the fake test node and for `deadbeef12`, and `hunk-survival-unbacked-fix` for the
  `fixed:` line committed alone. The probe lines keep the audit's date, 2026-11-30, and the probe commits are dated on
  `RESOLUTION_EVIDENCE_CUTOFF`, so the commit date is what judges them. The second command is the CI lane's own task.

  ```bash
  pixi run -e pyforge-guild python -m pytest "tests/scripts/test_detectors_blocking_steps.py::test_detectors_blocking_hunk_survival_step_reds_the_pilot_citation_probes" -q
  pixi run -e pyforge-guild scripts-lib-test
  ```

- **AC3: the calibrated replay keeps its verdict.** Expected: exit 0. The source exits 2 with a JSON array that names
  the four rows of Story 77.2's AC2 and holds no `hunk-survival-citation` or `hunk-survival-unbacked-fix` FAIL.

  ```bash
  pixi run -e pyforge-guild python -c "import json,subprocess,sys; p=subprocess.run([sys.executable,'-m','pyforge.doctor.sources','hunk-survival','--base','29ed526669','--head','870b8c6437','--json'],capture_output=True,text=True); f=json.loads(p.stdout or 'null'); ids=('DW-atlas-egm-2026-11-1','DW-FU-53-3','DW-2-9-1','DW-marshal-87-14'); ok=p.returncode==2 and isinstance(f,list) and all(i in p.stdout for i in ids) and not any(x['check'] in ('hunk-survival-citation','hunk-survival-unbacked-fix') and x['status']=='fail' for x in f); sys.exit(0 if ok else 1)"
  ```

- **AC4: the replay that holds the planning-only closures grandfathers them.** Expected: exit 0. Over
  `29ed526669..3bc0160e1d`, which holds `7782858300` (the 2026-11-29 audit commit and its SHA-less `fixed:` lines), the
  source exits 2 on its survival FAILs only: no `hunk-survival-citation` or `hunk-survival-unbacked-fix` FAIL, and the
  citation pass's OK finding counts `grandfathered` above 0.

  ```bash
  pixi run -e pyforge-guild python -c "import json,subprocess,sys; p=subprocess.run([sys.executable,'-m','pyforge.doctor.sources','hunk-survival','--base','29ed526669','--head','3bc0160e1d','--json'],capture_output=True,text=True); f=json.loads(p.stdout or 'null'); ok=p.returncode==2 and isinstance(f,list) and not any(x['check'] in ('hunk-survival-citation','hunk-survival-unbacked-fix') and x['status']=='fail' for x in f) and any(x['check']=='hunk-survival-citation' and x['status']=='ok' and x['evidence'].get('grandfathered',0)>0 for x in f); sys.exit(0 if ok else 1)"
  ```

- **AC5: this branch is green, and its own closure is judged, not grandfathered.** Expected: exit 0 for each. The
  second command asserts that the citation pass's OK finding lists `DW-doctor-cursor-pilot-2026-11-30-1` in
  `judged_rows`.

  ```bash
  pixi run -e pyforge-guild hunk-survival-check
  pixi run -e pyforge-guild python -c "import json,subprocess,sys; p=subprocess.run([sys.executable,'-m','pyforge.doctor.sources','hunk-survival','--json'],capture_output=True,text=True); f=json.loads(p.stdout or 'null'); ok=p.returncode==0 and isinstance(f,list) and any(x['check']=='hunk-survival-citation' and x['status']=='ok' and 'DW-doctor-cursor-pilot-2026-11-30-1' in x['evidence'].get('judged_rows',[]) for x in f); sys.exit(0 if ok else 1)"
  ```

- **AC6: the citation shape rule still holds.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild deferred-work-check
  ```

- **AC7: the codes and the constant are in the contract.** Expected: exit 0.

  ```bash
  python3 -c "import sys; t=open('_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/contract.md').read(); sys.exit(0 if all(c in t for c in ('hunk-survival-citation','hunk-survival-unbacked-fix','RESOLUTION_EVIDENCE_CUTOFF')) else 1)"
  ```

- **AC8: the how-to says it, and the docs are current.** Expected: exit 0 for each.

  ```bash
  python3 -c "import sys; t=open('docs/how-to/run-a-deferral-burn-down.md').read(); sys.exit(0 if all(n in t for n in ('hunk-survival-citation','hunk-survival-unbacked-fix')) else 1)"
  pixi run -e pyforge-guild docs-currency-check
  ```

- **AC9: the row is proved, hunk by hunk.** Expected: exit 0: the whole-commit proof holds and no judged hunk of the
  fix commit reads `unpinned` (rulings D35 and D41; the full preflight's `prove-rows --per-hunk` lane judges it the
  same way).

  ```bash
  pixi run -e pyforge-guild pyforge steward preflight prove-row DW-doctor-cursor-pilot-2026-11-30-1 --station doctor --per-hunk
  ```

- **AC10: doctor's package suite passes.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-doctor pyforge-doctor-test
  ```

- **AC11: doctor's coverage floor holds.** Expected: exit 0, after AC10 (which writes the coverage file it judges).

  ```bash
  pixi run -e pyforge-doctor pyforge-doctor-coverage-gate
  ```

- **AC12: doctor's live-tree suite passes.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-doctor pyforge-doctor-live-test
  ```

- **AC13: lint and types pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild lint-types
  ```

## Binding

- Capabilities: spec-pyforge-doctor CAP-29 and CAP-102 (each amended 2026-11-30); CAP-78 (the range, realized); no AD
  moves.
- Row: `DW-doctor-cursor-pilot-2026-11-30-1` (doctor's `deferred-work-ledger.md`), from warden Story 38.1's § Audit,
  finding D1.
- Dream: `docs/dreams/pyforge-doctor.md`, the 2026-11-30 entry on the Cursor pilot's audit.
- Rulings: D30 ("One PR for all"), as amended by D37 ("Land without them"), and D31 of 2026-11-30; D35 ("Block": the
  per-hunk lane of the full preflight) and D41 (per-hunk judges `.py` hunks with an AST change only, and lists the
  rest) of 2026-11-30; D1 of 2026-11-29 (the blocking step, unchanged here). All are recorded in section 1 of the
  Tier-3 gap analysis
  `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`.
- Epic: Epic 78, minted with this story.
- Ledger key: `78-1-a-resolution-line-a-branch-writes-cites-only-what-exists`.
- Deferred: `DW-doctor-78-1`, the unbacked-fix rule accepts any code commit (this spec's `deferred:`).
- Landing: branch `harness-parity-phase3`, in the Phase 3 PR (D30 as amended by D37: the PR lands its ready Stories,
  and the blocked 158.3, 158.4, 158.5 and 136.3 land later in their own PRs). Hand order 78.1, then 78.2, then 78.3,
  since all three edit `hunk_survival.py` or the how-to. AC9 waits for steward's `--per-hunk` on the branch.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a
  scoped stamp (AGENTS.md pre-PR checklist item 5). `tests/scripts/test_detectors_blocking_steps.py` is in no Spec's
  surface today (the baseline lists it under none), so it needs no stamp.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the Phase 3 planning commit of branch `harness-parity-phase3` from the station Dream's entry of
  that date and the rulings it names. Status `draft`; the ledger key reads `backlog` (the story-spec ladder is
  not mapped onto the ledger, CHAIN-STANDARD § 4). Nothing is implemented. Sizing at `61a9c63eeb` with the planned
  rules: 875 dated resolution lines; at today's HEAD, 8 with an unresolved path (all dated 2026-10-01 to 2026-10-03,
  files moved since) and 2 with a hex SHA that names no commit; 42 planning-only `fixed:` lines dated 2026-11-29. None
  of them is judged under this story's cutoff, so no line on `main` fails.
- 2026-11-30: the Fable planning review of `5018d3cb6f` (B14, B3 and the doctor section) and rulings D37 and D41. The
  audit's probes move from a doctor live-tree module to `tests/scripts/test_detectors_blocking_steps.py`, whose CI job
  has the full history, with each SHA asserted (AC2, named node). `RESOLUTION_EVIDENCE_CUTOFF` is the 78.1 source
  commit's date, so this PR's closures are judged (AC5 asserts it). The citation pass reports its own OK finding with
  `judged`, `judged_rows` and `grandfathered`, so AC4 can read the replay that holds `7782858300`. AC1 gains the
  all-digit, host-prefixed and dotted tokens, and imports the new names lazily. The row names a node per judged hunk
  and is proved `--per-hunk` (AC9). AC11 runs the coverage floor. The `7782858300` count is re-measured as 45. The
  unbacked-fix rule's any-commit acceptance is deferred, since closing it would amend CAP-102.
