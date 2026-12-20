---
title: '78.2: hunk survival counts a repeated line and fails closed in CI'
type: feature
ticket: 2
created: '2026-11-30'
status: done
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
  - 'src/shared/packages/pyforge-doctor/tests/unit/doctor_source_child.py'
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
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-a-resolved-row-carries-its-proof-and-its-fix-sur/tickets/story-a-resolved-row-s-fix-survives-the-branch-and-a-t-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-a-cursor-pilot-burns-down-four-small-warden-rows/tickets/story-the-cursor-pilot-s-four-warden-fixes-plan.md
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
      planner's call of 2026-11-30 (section 1 of the gap analysis, listed after ruling D35) keeps the hole out of this
      story. This deferral is its record, for a later Story to close.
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
`sources/__main__.py:316-323`). `hunk_survival.gather` gains a keyword `unevaluable_fails: bool = False`. With it, two
findings become one FAIL with check `hunk-survival-unevaluable` and evidence `unevaluable: true`:

- the source's own cannot-evaluate WARN (`_unevaluable`), which keeps its check and evidence and changes only its
  status;
- the outer `degrade_on_exception` WARN of a gather that raised, which carries check `hunk-survival` and evidence
  `{"exception": <class name>}` (`hunk_survival.py:83`, read as a gather failure by `models.is_gather_failure`,
  `models.py:486-490`). Under the flag it takes the check `hunk-survival-unevaluable` and gains `unevaluable: true`,
  keeping `exception`.

Spine AD-15's clause says exactly that. `verdict.py` does not change, and neither does any other source. The blocking
step's `run:` becomes `${{ steps.py.outputs.cmd }} -m pyforge.doctor.sources hunk-survival --fail-unevaluable`. The advisory sweep and the
`hunk-survival-check` task run it without the flag, so they keep the WARN and `scripts/detectors.py` keeps reading the
row `unmeasured` (AD-15). The one other place the flag runs is `tests/scripts/test_detectors_blocking_steps.py`, which
runs the blocking step's own command: its green-on-this-branch case (`:92-96`) runs it at the checkout's root, so
`scripts-lib-test`, and through it `pr-preflight`'s always-on scripts lane, runs `hunk-survival --fail-unevaluable`
as CI's step does. That lane needs `refs/remotes/origin/main`, which every landing worktree holds after a fetch; a
checkout without it reds there, as it would in CI. On every Detectors
event (`pull_request`, a push to `main`, `workflow_dispatch`), `actions/checkout` with `fetch-depth: 0` fetches
`refs/remotes/origin/main`, so the flag reds only a checkout that really lost its base. AD-15's rule says a source that
cannot measure "reports one cannot-evaluate WARN", so the spine gains one clause for the flag (see the Living CAP
citations).

**The rows' proofs are per hunk.** The full preflight's blocking `prove-rows --per-hunk` lane (steward Story 157.2,
operator ruling D35) judges each row's fix commit hunk by hunk; under ruling D41 a judged hunk is a `.py` hunk outside
tests and planning files whose revert changes the AST, and every other hunk (the workflow line, `pixi.toml`, docs) is
listed as not judged. So each row's `fixed:` line names, in backticks, a test node for each judged hunk of its fix
commit. Each node runs the source as a subprocess and first asserts that the child did not crash (ruling D49;
Boundaries). A crash on a missing name that the reversal removes is `unjudged` (steward Story 157.1's rule 4); any
other crash fails the node, so the hunk reads `pinned` (ruling D54). Ruling D45, as D55, D58, D62 and D63 amend it,
then reads a hunk `not-judged` (`name-error`) only when it is a pure add (a module-level def, class or constant, a
class-body member or an import binding) and at least one node is unjudged on one of its names while every other node
passes, and passes it only when a `pinned` hunk uses the name. A pure add that every node passes reads `unpinned`, and
so does a hunk that is not a pure add with any node unjudged (D45); an `unpinned` hunk blocks.

Ruling D58 puts registrations and wiring in the fix commit, and a CLI flag and a signature change are both. So the
`--fail-unevaluable` argument, its source-scoped `parser.error` and `gather`'s `unevaluable_fails` keyword sit in row
-3's fix commit, beside the conversion and `main`'s pass-through, and each, reverted alone, fails a node:
- the argument: a node that passes the flag meets argparse's refusal (exit 2, no JSON), and a node that does not meets
  `main` reading a missing `args.fail_unevaluable`, an `AttributeError` on no name the reversal removes (D54);
- the source-scoped `parser.error`: `ledger-regression --fail-unevaluable` no longer exits 2 naming the flag;
- the keyword: `main`'s call raises a `TypeError`, a crash on no missing name (D54);
- the conversion and the pass-through: the finding stays a WARN.

Only the count rule's new helpers, if it needs any, land first, in a preparatory commit of pure adds, since a reverted
helper that `_undone` calls raises inside the gather, which `degrade_on_exception` turns into a WARN on its missing
name. `prove-row` judges that commit too (D58; Boundaries). A review follow-up that changes a row's code re-cites
that row, and under ruling D64 `prove-row` judges it and the row's earlier fix commit together as the fix, never the
earlier one as preparation (Boundaries). AC10 asserts each report's JSON.

Ledger key: `78-2-hunk-survival-counts-a-repeated-line-and-fails-closed-in-ci`. Type / Effort / Deps: feature / M /
78.1 (same PR; both edit `hunk_survival.py` and the how-to; cross-station, same PR: AC10 runs `prove-row --per-hunk`,
which steward Stories 157.1 and 157.2 land). Flag: `flag-exempt: detector-or-gate`.

### Living CAP citations

- spec-pyforge-doctor DOCTOR-CAP-102, amended 2026-11-30: survival is stated as the code judges it (the in-process rule, never
  `git apply`; Story 77.2's recorded deviation), with the count clause and its guard; and `--fail-unevaluable`. No new
  capability.
- spec-pyforge-doctor AD-15 gains one clause: a blocking CI step may run `hunk-survival` with `--fail-unevaluable`, and
  its cannot-evaluate finding is then a FAIL with check `hunk-survival-unevaluable` and evidence `unevaluable: true`
  (a gather that raised included, its `exception` kept); the aggregate and the `*-check` tasks keep the WARN. AD-2
  holds: the finding is a FAIL, so no WARN changes an exit code. The clause was reconciled with this story's text in
  the review fixes of 2026-11-30, and again on the re-review of `ee376d331d`: it named `pr-preflight` among the
  callers that never pass the flag, but `pr-preflight`'s scripts lane runs the blocking step's own command through
  `tests/scripts/test_detectors_blocking_steps.py`.
- spec-pyforge-doctor DOCTOR-CAP-102 keeps `shipped` (ruling D46); each clause this story builds reads
  `(unbuilt; Story 78.2)` until it lands.
- Spec surface: steward's meta-test `src/shared/packages/pyforge-steward/tests/meta/test_detectors_blocking_steps.py` is
  in spec-pyforge-steward's surface, so it takes a co-governor memlog line and a scoped stamp there, with no steward CAP
  text change. `.github/workflows/detectors.yml` and `tests/scripts/test_detectors_blocking_steps.py` are in no Spec's
  surface (the baseline lists them under none): they stay ungoverned in this story, so they need no stamp. The two
  how-to pages are in spec-pyforge-doctor's surface (`docs/how-to/**`).

## Boundaries & Constraints

**Always:**
- Write each fixture case first in the new package-half module `tests/unit/test_sources_hunk_survival_counts.py`. Run it
  on the unchanged source. It must fail, and its exit code goes in the Spec Change Log. The cases:
  - a modified hunk whose added and removed lines each also occur elsewhere, reverted at its own site only (undone);
  - a pure addition whose line repeats elsewhere, deleted at its own site only (undone);
  - two added copies folded into one helper that keeps the line once (stands);
  - a test removed at its site and rebuilt elsewhere in the file (undone, the `DW-FU-3-2-9` shape);
  - an unreverted fix (stands);
  - `--fail-unevaluable` on an unresolvable base: exit 2 and, under `--json`, one finding with check
    `hunk-survival-unevaluable`, status `fail` and evidence `unevaluable: true`; without the flag, exit 0 and that
    check as a WARN. The case asserts the finding, never the exit code alone: on the unchanged source argparse
    rejects the unknown flag with exit 2 too;
  - a gather that raises (the inner gather patched to raise) under `--fail-unevaluable`: one FAIL
    `hunk-survival-unevaluable` with `unevaluable: true` and the exception's class, and exit 2 through
    `sources.__main__.main`; without the flag, the `degrade_on_exception` WARN and exit 0;
  - `--fail-unevaluable` with another source (`ledger-regression`): exit 2, its stderr naming the flag (a row -3
    node, which pins the source-scoped `parser.error`).

  The crash guard's own cases are Story 78.1's, in its one helper.
- The rows' nodes are new test functions of this module, never a new id in an existing parametrized list (a
  parametrize id `origin/main` lacks is exit 2 to `prove-row`, steward Story 157.1); so the `test_sources_unmeasured.py`
  entries below are not a row's node. Each node a row's `fixed:` line names runs the source as a subprocess,
  `[sys.executable, "-m", "pyforge.doctor.sources", "hunk-survival", ..., "--json"]` on a fixture repo, inheriting the
  test's environment (ruling D45); never an in-process `hunk_survival.gather` call. The raised-gather path gets its own
  subprocess node: a child `[sys.executable, "-c", ...]` that patches the inner gather to raise a `RuntimeError` whose
  text is a sentinel the node sets, and exits through
  `sources.__main__.main(["hunk-survival", "--fail-unevaluable", "--json"])`, its output asserted in the parent.
- **No crash first, through Story 78.1's guard (ruling D49).** Before any other assertion, each node asserts that its
  child did not crash, with the fixed message `crash: <exception line>`: it starts the child only through
  `run_source_child` in `tests/unit/doctor_source_child.py`, the one copy of the guard, and this story adds its module
  to that helper's `ROW_NODE_MODULES`, whose AST check then covers it. The guard reads the exception line and the
  `exception` key as Story 78.1 states. The raised-gather node passes its own sentinel `RuntimeError` line as `expect`,
  so any other traceback or `exception` finding is a crash. `prove-row`'s rule 4 (steward Story 157.1) reads the
  message's exception line like any other: a crash on a missing name the reversal removes is `unjudged`, and D45 (as
  D55, D58 and D63 amend it) then decides the hunk; any other crash fails the node (D54). The raised-gather node's
  child patches a name that exists without the fix, never with `create=True` or `raising=False`, so a patch never
  stands in for a reverted name (D63's residual risk, Story 78.1's bullet).
- **Pure adds first, flag and keyword in the fix commit (rulings D49 and D58).** A hunk that adds a name another hunk
  reaches crashes the child when it is reverted alone, so it never reads `pinned`. A new name may sit in the hunk that
  uses it, where its file allows (steward Story 157.1's advice); otherwise it lands first. So, if the count rule needs
  a new helper, a preparatory commit adds it, with the in-process cases that call it. The helper is a module-level
  def with no decorator, and any module-level constant it needs has a literal right-hand side (no call, so no
  `re.compile(...)`): a preparatory hunk holds no call on a right-hand side and no decorator (the fifth look's
  Medium on pure adds that carry behaviour). It is never a `_Repo` method: `_undone` would call it on a parameter
  (`repo.x()`), which binds to no class the use site names, so rule 5's binding rule never reads that call as a use
  and the method's hunk would read `unpinned` (the fifth look's Medium on `used_by`). `_undone` and `_Repo.reverted`
  call each helper by its bare name, a load that binds to its module-level definition, and the post-image read uses
  the existing `_Repo.show`, so no `_Repo` member is added. `prove-row` judges that commit (steward Story 157.1's
  rule 6): each of its `.py` hunks must be a pure add that a `pinned` hunk of row -2's fix commit uses, so it reads
  `prepared`, or it reads `unpinned`. It changes no verdict, closes no row, and passes lint, types and both doctor
  suites on its own. Then each row's fix commit:
  - row -2's holds the count rule inside `_undone`, which calls each new helper by name, and its read of the fix
    commit's post-image;
  - row -3's holds the `--fail-unevaluable` argument and its source-scoped `parser.error` in `sources/__main__.py`,
    `gather`'s keyword `unevaluable_fails: bool = False`, the conversion inside `gather` of the cannot-evaluate WARN
    and the raised gather's WARN to the FAIL, and `main` passing `unevaluable_fails=args.fail_unevaluable` on both of
    its `hunk-survival` paths (with and without `--base`/`--head`; the blocking step passes neither). Each, reverted
    alone, fails a node (the Intent's list), so none reads `name-error`. The workflow's `run:` goes with them, listed
    as not judged.

  Rule 6's window runs from the merge-base with `origin/main` to each row's last fix commit, the last commit in the
  report's `fix_commits` (`merge-base..<last fix commit>^`; the sixth look's Medium; ruling D68 on the eighth look at `2629c7dd22`, M1: so a commit
  between a code fix and a test-only follow-up sits in the window, never in none), less every row's fix-writing
  commits. The rows' `location:` names `hunk_survival.py`, and
  row -3's fix commit has judged hunks in `sources/__main__.py` too, a file rule 6 also judges once it judges every
  `.py` file the fix commit's judged hunks touch (the fifth look's G4). So each window holds, beside this story's own
  preparatory commit (row -2's, if any):
  - Story 78.1's preparatory commit, which touches `hunk_survival.py` and `chain.py`. Its pure adds are used by row
    -1's fix commit, not by this story's, so they read `not-judged` as row -1's preparation (`prepares`), never
    `unpinned`. Story 78.1's fix commit is left out as row -1's;
  - in row -3's window only, row -2's preparatory commit, if any, read the same way as row -2's preparation, and row
    -2's fix commit, left out as row -2's. Row -3's fix commit directly follows row -2's, so nothing else sits
    between them (the sixth look's Medium: the old text said no row -2 commit sat in row -3's window).

  No other commit touches `hunk_survival.py` or `sources/__main__.py` before each row's last fix commit. Row -3's
  `location:` also names `.github/workflows/detectors.yml`, which steward Story 157.3 edits: an edit that sits in
  157.3's fix-writing commits is left out as another row's fix, and any other commit that touches the workflow lands
  after row -3's last fix commit, or rule 6 judges it as row -3's preparatory commit and its `.py` hunks read
  `unpinned`. **The pair is ordered (ruling D68; the eighth look at `2629c7dd22`, M2).** `prove-row` reverts a row's
  `.yml` hunks too, and needs their context lines intact, and this story edits the hunk-survival step's comment and
  `run:` (`:314-320`), two lines above the comment of 157.3's receipt step (`:322`). So whichever of 157.3 and this story lands
  its first `detectors.yml` commit first, its independent review and its follow-ups land before the other's first
  `detectors.yml` commit: a follow-up landed after the other's edit would revert its row's union across that edit,
  and the union would exit 2. A
  refactor is pinned in its fix commit or left out of the PR, since a refactor in a judged preparatory commit reads
  `unpinned`.
- **A review follow-up joins its row's fix (ruling D64; the sixth look's H2).** A follow-up commit that changes a
  row's code re-cites that row in the same commit: a new `resolution:` line dated that day, reading `fixed:`, that
  names a backticked node for each judged hunk of the row's fix, since `prove-row` runs only the nodes the row's
  newest line names (steward Story 157.1's rule 5). `prove-row` then takes the follow-up as the last fix commit and
  judges the row's earlier fix commit with it as one fix, never as a preparatory commit (steward Story 157.1's rule
  3): the judged hunks are the union's net change, each reverted alone at the follow-up's tree and reported with the
  follow-up as its `commit`. A follow-up that does not re-cite its row is judged by no proof; every code change of a
  row re-cites it. The union must reverse-apply at the follow-up's tree, or `prove-row` exits 2, and another row's
  later commit that rewrote the fix's lines can stop it. So row -3's hunks in `hunk_survival.py` stay in `gather`,
  apart from row -2's in `_undone` and its helpers, and this story's independent review and every follow-up land
  before Story 78.3's first commit, as steward Story 157.1's rule 3 requires of every row-fixing Story (ruling D66;
  D68: the order is mandatory). A follow-up for row -2 that lands after row -3's fix commit
  leaves that commit out as row -3's. A late follow-up that cannot keep that order re-cites the latest row whose fix
  touched its lines (row -3, or Story 78.3's row -4 for `sources/__main__.py`) and joins that row's fix (ruling D66;
  the seventh look at `a68f8a10f1`, J1).
- Put the audit's two probes in `tests/scripts/test_detectors_blocking_steps.py`, never in a doctor live-tree module.
  CI runs that file in the Detectors `scripts-suite` job (`scripts-lib-test`), which checks out with `fetch-depth: 0`
  (`.github/workflows/detectors.yml:115`); the doctor live-tree job checks out with `fetch-depth: 2`, where
  `61a9c63eeb`, `71ddb7d220`, `03a5cff7a6` and `6469e67443` are absent. Assert each SHA the probes need with
  `git cat-file -t`, as Story 77.2's case there does.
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
- The compiled doctor skill: `provenance-map.json` anchors `main` in `sources/__main__.py` at `:297`. Re-anchor only if
  an anchored export moves. Adding the argument in `_build_parser` (`:216`, above `main`) moves it; adding it
  elsewhere may not. If it moves, re-anchor through the SKF tools, never by hand, as Story 77.2 did for 0.1.7: the export
  moves to 0.1.8, and `AGENTS.md`'s SKF block line and `.claude/skills/.export-manifest.json` follow. If no anchor moves,
  the skill, `AGENTS.md` and the manifest stay as they are, and Story 78.3 makes the 0.1.8 export. Any `AGENTS.md`
  edit here lands with this story, before its independent review closes, so before Story 78.3, marshal Story 136.1
  and steward 158.6's edit (ruling D68, M4), and before scribe Story 43.3, the first of scribe's 43.x `AGENTS.md`
  edits, and so before 43.1's cut (the PR's one `AGENTS.md` hand order: 157.3, 157.4, 158.1, 158.2 and 158.6, with
  doctor's SKF-line edits each landing inside its own Story, before 136.1 and so before 158.6's, then 43.3, 43.2,
  43.1 and 43.4).
- Update the `hunk-survival-check` task description (`pixi.toml:1638-1640`): the count clause, and "a FAIL with
  `--fail-unevaluable`, as the blocking Detectors step runs it". The task's `cmd` does not change. Then run
  `docs-pixi-tasks` and `pyforge steward estate reconcile`, as Story 78.1 does.
- Re-read and amend, each with `verified:` moved to the day of the change:
  - `docs/how-to/run-a-deferral-burn-down.md`, step 4 (`:108-116`): the check reads a revert of one site of a
    repeated line, and in CI it fails when it cannot read the branch's range;
  - `docs/how-to/run-and-understand-detectors.md`, line 32: `hunk-survival` blocks with `--fail-unevaluable`.
- Close `DW-doctor-cursor-pilot-2026-11-30-2` and `-3`, each in the commit that carries its fix and test, with a
  `fixed:` line that Story 78.1's rules pass and that names a backticked test node for each judged hunk of that commit
  (ruling D41). Keep each fix commit to hunks a named node fails, and to pure adds that read `name-error` and are
  covered; a new helper goes to the preparatory commit, the flag and the keyword to row -3's fix commit, and a
  refactor is pinned or left out (ruling D58).
- Run both doctor suites before each commit, and read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never pass `--fail-unevaluable` from `scripts/detectors.py`, the `hunk-survival-check` task or a `pr-preflight`
  detector leg. The flag belongs to the blocking CI step, and runs elsewhere only as that step's own command in
  `tests/scripts/test_detectors_blocking_steps.py` (so in `scripts-lib-test` and `pr-preflight`'s scripts lane).
- Never make `--fail-unevaluable` valid for another source in this story. `ledger-regression`'s same lost-base hole is
  this spec's `deferred:` entry, ingested as row `DW-doctor-78-2` for a later Story (the planner's call of 2026-11-30,
  listed after ruling D35 in section 1 of the gap analysis).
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
`6469e67443`), a refactor that folds two copies into one helper passes, and a lost base or a gather that raises FAILs
that step as `hunk-survival-unevaluable`
**And** the burn-down replay keeps Story 77.2's 15 `hunk-survival` FAILs by id, the audited replay reads 19 by id (77.2's
18 plus `DW-FU-3-2-9`, explained in the story spec), the sweep and `hunk-survival-check` keep the WARN, each row is proved hunk by
hunk (no hunk `unpinned`; a preparatory commit's hunks `prepared`, pure adds that a `pinned` fix-commit hunk uses;
every `name-error` hunk covered by a `pinned` hunk), and the doctor and steward suites exit 0

- **AC1: the fixture cases fail before and pass after.** Expected: exit 0 (and exit 1 on the unchanged source,
  recorded).

  ```bash
  pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_counts.py -q
  ```

- **AC2: the audit's two probes fail, in the file CI runs with the full history.** Expected: exit 0. A new test,
  `test_detectors_blocking_hunk_survival_step_reds_the_pilot_repeated_line_probes`, in
  `tests/scripts/test_detectors_blocking_steps.py` asserts each SHA with `git cat-file -t` and builds, in a `--shared`
  clone at `61a9c63eeb` in `tmp_path` (never in this checkout), one probe commit that reverts only the `OsvEngine`
  pre-flight site and another that reverts only the `cli.py:1857` line. For each it runs the blocking step's own
  command with `--base 71ddb7d220 --head <probe> --json`, which exits 2 with a `hunk-survival` FAIL naming `DW-5-1-5`
  (resp. `DW-6-5-2`) and the file. The unreverted `61a9c63eeb` exits 0. The CI lane's own task runs it in AC6.

  ```bash
  pixi run --frozen -e pyforge-guild python -m pytest "tests/scripts/test_detectors_blocking_steps.py::test_detectors_blocking_hunk_survival_step_reds_the_pilot_repeated_line_probes" -q
  ```

- **AC3: the burn-down replay keeps its verdict, by id.** Expected: exit 0. The source exits 2; its `hunk-survival` FAILs
  are exactly the 15 rows Story 77.2's rule reads there, and `DW-marshal-87-14` is a `hunk-survival-scope` FAIL.

  ```bash
  pixi run --frozen -e pyforge-guild python -c "import json,subprocess,sys; p=subprocess.run([sys.executable,'-m','pyforge.doctor.sources','hunk-survival','--base','29ed526669','--head','870b8c6437','--json'],capture_output=True,text=True); f=json.loads(p.stdout or 'null') or []; ids={x['evidence'].get('id') for x in f if x['check']=='hunk-survival' and x['status']=='fail'}; want={'DW-2-2-10','DW-2-2-6','DW-2-2-7','DW-2-3-3','DW-2-9-1','DW-3-7-3','DW-3-8-1','DW-5-5-4','DW-5-9-1','DW-FU-4-10','DW-FU-53-3','DW-atlas-egm-2026-11-1','DW-mason-25-4-2','DW-mason-25-4-4','DW-mason-egm-2026-11-2'}; scope={x['evidence'].get('id') for x in f if x['check']=='hunk-survival-scope' and x['status']=='fail'}; ok=p.returncode==2 and ids==want and 'DW-marshal-87-14' in scope; sys.exit(0 if ok else 1)"
  ```

- **AC4: the audited replay reads 19, by id, with the one row explained.** Expected: exit 0. Exit 2; the
  `hunk-survival` FAILs are exactly Story 77.2's 18 plus `DW-FU-3-2-9`, so neither `DW-1-3-6` nor `DW-1-3-7`.

  ```bash
  pixi run --frozen -e pyforge-guild python -c "import json,subprocess,sys; p=subprocess.run([sys.executable,'-m','pyforge.doctor.sources','hunk-survival','--base','29ed526669','--head','3bc0160e1d','--json'],capture_output=True,text=True); f=json.loads(p.stdout or 'null') or []; ids={x['evidence'].get('id') for x in f if x['check']=='hunk-survival' and x['status']=='fail'}; want={'DW-10-4-1','DW-10-4-3','DW-10-5-3','DW-10-5-4','DW-10-5-6','DW-10-5-8','DW-10-6-3','DW-12-2-1','DW-13-1-3','DW-13-1-4','DW-13-1-6','DW-13-1-7','DW-13-1-8','DW-13-1-9','DW-5-9-1','DW-FU-4-10','DW-FU-42-1-6','DW-atlas-retro-2026-10-15-5','DW-FU-3-2-9'}; ok=p.returncode==2 and ids==want; sys.exit(0 if ok else 1)"
  ```

- **AC5: the flag fails closed, and the bare source keeps its WARN, in this environment and in CI's.** Expected: exit 0
  for each. With the flag: exit 2 and a `hunk-survival-unevaluable` FAIL. Without it: exit 0 and the same check as a
  WARN. The second command runs in the Detectors workflow's locked `detectors` environment.

  ```bash
  pixi run --frozen -e pyforge-guild python -c "import json,subprocess,sys; r=lambda *a: subprocess.run([sys.executable,'-m','pyforge.doctor.sources','hunk-survival','--base','refs/heads/no-such-ref','--json',*a],capture_output=True,text=True); s=lambda p: {(x['check'],x['status']) for x in json.loads(p.stdout or '[]')}; a=r('--fail-unevaluable'); b=r(); ok=a.returncode==2 and ('hunk-survival-unevaluable','fail') in s(a) and b.returncode==0 and ('hunk-survival-unevaluable','warn') in s(b); sys.exit(0 if ok else 1)"
  pixi run --frozen -e detectors python -c "import json,subprocess,sys; r=lambda *a: subprocess.run([sys.executable,'-m','pyforge.doctor.sources','hunk-survival','--base','refs/heads/no-such-ref','--json',*a],capture_output=True,text=True); s=lambda p: {(x['check'],x['status']) for x in json.loads(p.stdout or '[]')}; a=r('--fail-unevaluable'); b=r(); ok=a.returncode==2 and ('hunk-survival-unevaluable','fail') in s(a) and b.returncode==0 and ('hunk-survival-unevaluable','warn') in s(b); sys.exit(0 if ok else 1)"
  ```

- **AC6: the blocking step runs the flag and reds a lost base.** Expected: exit 0 for each (the second is the CI lane's
  own task).

  ```bash
  pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_detectors_blocking_steps.py -q
  pixi run --frozen -e pyforge-guild scripts-lib-test
  ```

- **AC7: steward's pin of the blocking steps holds.** Expected: exit 0 for each.

  ```bash
  pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_detectors_blocking_steps.py -q
  pixi run --frozen -e pyforge-steward pyforge-steward-live-test
  ```

- **AC8: the task keeps the bare command, and the branch is green.** Expected: exit 0 for each.

  ```bash
  pixi run --frozen -e pyforge-guild python -c "import tomllib,sys; t=tomllib.load(open('pixi.toml','rb')); sys.exit(0 if t['feature']['guild-tasks']['tasks']['hunk-survival-check']['cmd']=='python -m pyforge.doctor.sources hunk-survival' else 1)"
  pixi run --frozen -e pyforge-guild hunk-survival-check
  ```

- **AC9: the flag is in the contract, and the docs are current.** Expected: exit 0 for each.

  ```bash
  python3 -c "import sys; t=open('_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md').read(); sys.exit(0 if '--fail-unevaluable' in t else 1)"
  pixi run --frozen -e pyforge-guild docs-currency-check
  ```

- **AC10: the rows are proved, hunk by hunk, by their JSON.** Expected: exit 0 for each (rulings D35, D41, D45, D49,
  D54, D55, D58, D63 and D64; the full preflight's `prove-rows --per-hunk` lane judges them the same way). Each command
  runs `prove-row --per-hunk --json` for one row and asserts its report: exit 0 with `exit_code` 0 (the whole-commit
  proof holds), at least one hunk `pinned`, no hunk `unpinned` (a preparatory commit's impure or unused hunk included,
  D58), and every `name-error` or `prepared` hunk covered directly, a hunk of its `used_by` reading `pinned` (D55,
  never through another `name-error` hunk). Row -3 has no preparatory commit of its own; row -2 has one only if the
  count rule needed a helper. Each window also holds Story 78.1's preparatory commit, and row -3's holds row -2's if
  any, their hunks `not-judged` as those rows' preparation (`prepares`, the Boundaries), which the check neither needs
  nor counts against the row. A covered `name-error` hunk may have some nodes passing (D63), and with a review
  follow-up the row's hunks are its fix's net change, each reported with the last fix commit as its `commit` (D64). A hunk may read `pinned` by
  a node's crash on anything but a missing name, as row -3's keyword hunk does on its `TypeError` (D54); each
  result's `crash` says so, and the AC does not forbid it.

  ```bash
  pixi run --frozen -e pyforge-guild python -c "import json,subprocess,sys; p=subprocess.run(['pyforge','steward','preflight','prove-row','DW-doctor-cursor-pilot-2026-11-30-2','--station','doctor','--per-hunk','--json'],capture_output=True,text=True); r=json.loads(p.stdout or 'null') or {}; h=r.get('hunks',[]); v=[x['verdict'] for x in h]; k=lambda x:(x.get('commit'),x.get('file'),x.get('header')); pin={k(x) for x in h if x['verdict']=='pinned'}; bad=[k(x) for x in h if (x.get('why')=='name-error' or x['verdict']=='prepared') and not any(k(u) in pin for u in x.get('used_by',[]))]; print('uncovered:',bad); ok=p.returncode==0 and r.get('exit_code')==0 and 'pinned' in v and 'unpinned' not in v and not bad; sys.exit(0 if ok else 1)"
  pixi run --frozen -e pyforge-guild python -c "import json,subprocess,sys; p=subprocess.run(['pyforge','steward','preflight','prove-row','DW-doctor-cursor-pilot-2026-11-30-3','--station','doctor','--per-hunk','--json'],capture_output=True,text=True); r=json.loads(p.stdout or 'null') or {}; h=r.get('hunks',[]); v=[x['verdict'] for x in h]; k=lambda x:(x.get('commit'),x.get('file'),x.get('header')); pin={k(x) for x in h if x['verdict']=='pinned'}; bad=[k(x) for x in h if (x.get('why')=='name-error' or x['verdict']=='prepared') and not any(k(u) in pin for u in x.get('used_by',[]))]; print('uncovered:',bad); ok=p.returncode==0 and r.get('exit_code')==0 and 'pinned' in v and 'unpinned' not in v and not bad; sys.exit(0 if ok else 1)"
  ```

- **AC11: doctor's package suite passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-doctor pyforge-doctor-test
  ```

- **AC12: doctor's coverage floor holds.** Expected: exit 0, after AC11 (which writes the coverage file it judges).

  ```bash
  pixi run --frozen -e pyforge-doctor pyforge-doctor-coverage-gate
  ```

- **AC13: doctor's live-tree suite passes, the skill included (re-anchored if an anchor moved).** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test
  ```

- **AC14: lint and types pass.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild lint-types
  ```

## Binding

- Capabilities: spec-pyforge-doctor DOCTOR-CAP-102 (amended 2026-11-30); AD-15 (one clause added 2026-11-30, reconciled with
  this story in the review fixes of the same day); no other AD moves.
- Rows: `DW-doctor-cursor-pilot-2026-11-30-2` and `DW-doctor-cursor-pilot-2026-11-30-3` (doctor's
  `deferred-work-ledger.md`), from warden Story 38.1's § Audit, findings D2 and D3.
- Deferred: `DW-doctor-78-2` (`ledger-regression`'s lost-base hole), from this spec's `deferred:`.
- Dream: `docs/dreams/pyforge-doctor.md`, the 2026-11-30 entry on the Cursor pilot's audit.
- Rulings: D30 ("One PR for all"), as amended by D37 ("Land without them"), and D31 of 2026-11-30; D35 ("Block": the
  per-hunk lane of the full preflight) and D41 (per-hunk judges `.py` hunks with an AST change only, and lists the
  rest) of 2026-11-30; D45 (a hunk is `name-error` only when it purely adds top-level defs and the error names one;
  doctor's row nodes run as subprocesses; each `--per-hunk` AC asserts the JSON), D46 (DOCTOR-CAP-102 keeps `shipped`, each
  2026-11-30 clause tagged `(unbuilt; Story 78.n)` until its Story lands) and D47 (the re-review's other fixes) of
  2026-11-30; D49 of 2026-11-30 (a node that crashes through the entry point is `unjudged`; each node first asserts
  "no crash" with the message `crash: <exception line>`); D54 of 2026-11-30 (only a crash on a missing name the revert
  removes is `unjudged`; any other crash, a `degrade_on_exception` WARN on any other exception included, fails the
  node, so the hunk is pinned); D55 of 2026-11-30 (a `name-error` hunk passes only when a `pinned` hunk uses the name);
  D58 of 2026-11-30 (`prove-row` judges the preparatory commits: pure adds only, each covered by a `pinned` hunk of
  the fix commit; registrations and wiring, a CLI flag and a signature change among them, in the fix commit); D62 of
  2026-11-30 (the render of `spec-pyforge-steward:STEWRD-CAP-186`, whose rule 5 reads `name-error` over D58's pure-add
  set); D63 of 2026-11-30 (amends D45: a pure-add hunk that at least one node is unjudged on, while every other node
  passes, reads `name-error` and D55's coverage decides; every node passing reads `unpinned`; a hunk that is not a
  pure add keeps D45); D64 of 2026-11-30 (a row's own earlier fix-writing commits leave rule 6's window and are judged
  with the last one as one fix, each hunk of their net change reverted alone at the last fix commit's tree); D65 of 2026-11-30 (the
  render of `spec-pyforge-steward:STEWRD-CAP-186` that carries D63 and D64); D66 of 2026-11-30 (each row-fixing Story's
  independent review, and its follow-ups, land before any dependent Story's first commit; a late follow-up that
  cannot keep that order re-cites the latest row whose fix touched those lines); D68 of 2026-11-30 (the chain approved
  for implementation on the eighth look's M1-M4: rule 6's window ends at the row's last fix commit, M1; this story
  and steward Story 157.3 ordered on `detectors.yml`, M2; doctor's SKF-line edits inside their Stories, M4); D1 of 2026-11-29 (the blocking step whose command this story changes). All are recorded in section 1 of the Tier-3 gap
  analysis
  `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`.
- Co-governor: spec-pyforge-steward, for steward's `tests/meta/test_detectors_blocking_steps.py` only (memlog line,
  scoped stamp; no CAP text change). `.github/workflows/detectors.yml` and
  `tests/scripts/test_detectors_blocking_steps.py` are in no Spec's surface and stay ungoverned in this story.
- Epic: Epic 78. Ledger key: `78-2-hunk-survival-counts-a-repeated-line-and-fails-closed-in-ci`.
- Landing: branch `harness-parity-phase3`, in the Phase 3 PR (D30 as amended by D37: the PR lands its ready Stories,
  and the blocked 158.3, 158.4, 158.5 and 136.3 land later in their own PRs); after Story 78.1, before Story 78.3. The
  preparatory commit, if the count rule needs a helper, comes first, then the fix commits of rows -2 and -3;
  `prove-row` judges each (D58). A review follow-up re-cites its row and joins that row's fix (D64), or, landing late,
  the latest row whose fix touched its lines (D66); the story's independent review and its follow-ups land before
  Story 78.3's first commit, and before steward Story 157.3's first `detectors.yml` commit when this story's lands
  first (else after 157.3's review and follow-ups; D68, M2). Any `AGENTS.md` SKF-line edit lands with this story,
  before 136.1 and 158.6's edit, and before scribe Story 43.3, and so before 43.1's cut (D68, M4). AC10 waits for steward's `--per-hunk` on the branch, and the story reads
  `done` only after AC10 passes.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a
  scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the Phase 3 planning commit of branch `harness-parity-phase3` from the station Dream's entry of
  that date and the rulings it names. Status `draft`; the ledger key reads `backlog`. Nothing is implemented.
  The rule was chosen on read-only replays at `61a9c63eeb` (the table in the Intent): count with a guard on pure
  additions catches both audit probes, keeps every Story 77.2 verdict and adds one explained row.
- 2026-11-30: the Fable planning review of `5018d3cb6f` (B14, B3 and the doctor section) and rulings D37 and D41. The
  audit's probes move from a doctor live-tree module to `tests/scripts/test_detectors_blocking_steps.py`, whose CI job
  has the full history, with each SHA asserted (AC2, named node). The `--fail-unevaluable` FAIL is stated as built
  (check `hunk-survival-unevaluable`, `unevaluable: true`, a raised gather's `exception` kept), spine AD-15's clause
  says the same, and a gather-raises fixture is added. AC3 and AC4 assert the replays' id sets, re-run read-only at
  `5018d3cb6f` (15 and 18 today; 19 after this story). AC5 also runs in the `detectors` environment. The SKF
  re-anchor runs only if an anchor moves. Each row names a node per judged hunk and is proved `--per-hunk` (AC10).
  AC12 runs the coverage floor. The workflow and the `tests/scripts` file are named as ungoverned, and the
  `DW-doctor-78-2` wording follows the gap analysis (the planner's call is listed after D35).
- 2026-11-30: the re-review of `ee376d331d` (R2 and the 78.x Lows) and rulings D45 to D47. The rows' nodes run the
  source as a subprocess, the raised-gather path through a child that patches the gather (D45). AC10 asserts each
  `--per-hunk --json` report: `pinned` present, `unpinned` absent, no `name-error` on `hunk_survival.py` or
  `sources/__main__.py`. The `--fail-unevaluable` fixture case asserts the finding, not exit 2 alone, since argparse
  exits 2 on the unknown flag before this story. The text no longer says `pr-preflight` never runs the flag: its
  scripts lane runs the blocking step's own command through `tests/scripts/test_detectors_blocking_steps.py` (AD-15's
  clause says the same). The `AGENTS.md` hand order is stated once, as the PR's one list. Every `pixi run` carries
  `--frozen`. DOCTOR-CAP-102's 2026-11-30 clauses read `(unbuilt; Story 78.n)` in the next render (D46). Still `draft`.
- 2026-11-30: the third look at `61b3b08a40` (T2 and the 78.x Lows) and ruling D49. The old text kept the child's
  traceback out of the node's assertion message, so a crash read as a failure by assertion. Now each node first asserts
  that its child did not crash, with the fixed message `crash: <exception line>`, by Story 78.1's guard. The
  raised-gather node expects only its own sentinel `RuntimeError`. A subprocess does not escape a missing name: a
  reverted argument, keyword or helper crashes the child. So those land in a preparatory commit, and each row's fix
  commit holds the hunks that act. `main` passes the flag on both of its `hunk-survival` paths, since the blocking
  step passes no `--base`. AC10 now asserts no `name-error` and no `unjudged` result on any hunk. AC1 gains the
  guard's two cases. "The node's error" now reads "every node is unjudged on a missing name that is one of them", as
  in steward Story 157.1. No CAP text moves. Still `draft`.
- 2026-11-30: the fourth look at `af667ccc03` (F4, the 78.x Mediums and Lows) and rulings D54, D55 and D58. A CLI
  flag and a signature change are wiring, which D58 puts in the fix commit, so the `--fail-unevaluable` argument, its
  source-scoped `parser.error` and `gather`'s keyword move from the preparatory commit to row -3's fix commit. Each,
  reverted alone, fails a node: argparse's refusal or `main`'s `AttributeError` on no removed name, a new
  `ledger-regression --fail-unevaluable` case, and `main`'s `TypeError` (D54). The preparatory commit, if any, holds
  only the count rule's helpers, which row -2's `_undone` hunk uses; `prove-row` judges it (`prepared`). AC10 asserts
  every `name-error` or `prepared` hunk covered directly (D55) and drops "no node crashed": a crash on anything but a
  missing name pins (D54). The guard is Story 78.1's one helper; this module joins its `ROW_NODE_MODULES`, and the
  guard's own cases leave AC1. No CAP text moves. Still `draft`.
- 2026-11-30: the fifth look at `5719903647` (G4 and the 78.x Mediums). The `_Repo` method option is dropped: a call
  on a parameter (`repo.x()`) binds to no class the use site names, so rule 5's binding rule would not read it as a
  use, and the method's hunk would read `unpinned`. A count-rule helper is a module-level def with no decorator,
  called by its bare name, and its constants are literals, so the preparatory commit holds no call on a right-hand
  side and no decorator (the Medium on pure adds that carry behaviour). The windows also keep `sources/__main__.py`
  free of other commits, since row -3's fix commit has judged hunks there (G4), and row -3's fix commit directly
  follows row -2's. No CAP text moves. Still `draft`.
- 2026-11-30: the sixth look at `8c4eb8103d` (Q, H2 and the Medium on stale rule-6 wording) and rulings D63 to D65.
  The Intent and the guard's bullet read D45 as D63 amends it: a pure-add hunk that at least one node is unjudged on,
  the rest passing, reads `name-error` and D55 decides; every node passing reads `unpinned`; a hunk that is not a pure
  add keeps D45. The raised-gather child never patches with `create=True` or `raising=False` (D63's residual risk).
  Rule 6's window is named from the merge-base, never the previous closure, so the old claim that no row -2 commit
  sits in row -3's window is gone: each window holds Story 78.1's preparatory commit, and row -3's holds row -2's if
  any, read as those rows' preparation (`prepares`). Row -3's `location:` names the Detectors workflow, which steward
  157.3 edits, so a 157.3 commit there is its fix commit or lands after row -3's last fix commit. A new bullet says a
  review follow-up re-cites its row and joins the fix (D64), its union's net change judged at the follow-up's tree,
  and keeps row -3's `hunk_survival.py` hunks in `gather` so row -2's union still reverse-applies. AC10 names D63 and D64 and says what each window holds; its
  commands are unchanged and still pass. No CAP text moves. Still `draft`.
- 2026-11-30: the seventh look at `a68f8a10f1` (J1) and ruling D66. A late review follow-up that cannot keep the
  stated order re-cites the latest row whose fix touched its lines and joins that row's fix. The follow-up bullet,
  the Rulings and the Landing say so. No AC or CAP text moves. Still `draft`.
- 2026-11-30: the eighth look at `2629c7dd22` (M1, M2, M4 and the 78.2 Low) and ruling D68. Rule 6's window now ends
  at each row's last fix commit, the last commit in `fix_commits`, as steward Story 157.1 and `spec-pyforge-steward:STEWRD-CAP-186` say (M1). This
  story and steward Story 157.3 both edit `.github/workflows/detectors.yml` (`:314-320` here, the receipt step from
  `:322` there), so whichever lands its first `detectors.yml` commit first has its independent review and follow-ups
  land before the other's first `detectors.yml` commit (M2). The follow-up bullet no longer leaves the order to the review:
  the story's review and its follow-ups land before Story 78.3's first commit. Any SKF-line edit of `AGENTS.md` lands
  with this story, before marshal Story 136.1 and steward 158.6's edit (M4). No AC or doctor CAP text moves. Still
  `draft`.
- 2026-12-02: built on the doctor lane of the Phase 3 PR (operator ruling D70), from `35d9068c25`. Red first: the new
  module `tests/unit/test_sources_hunk_survival_counts.py`, run on the unchanged source, exited 1 (10 failed, 3
  passed): the three undone row nodes read "stands" (exit 0, no FAIL), the four `--fail-unevaluable` nodes met
  argparse's refusal of the unknown flag, and the three in-process cases raised `TypeError` on `_undone`'s new
  argument; the fixtures' own case, the fold node and the unreverted node passed, as they must. AC2's probe test,
  run against the unchanged `hunk_survival.py`, exited 1 on `DW-5-1-5`. Row -2's fix commit holds the count rule in
  `_undone` and its post-image read in `_Repo.reverted`; the rule needs no new helper, so there is no preparatory
  commit (it counts with `list.count` over the stripped lines). Replays with the rule: `29ed526669..870b8c6437`
  exits 2 with the same 15 `hunk-survival` FAILs as Story 77.2; `29ed526669..3bc0160e1d` exits 2 with 19, 77.2's 18
  plus `DW-FU-3-2-9`; `71ddb7d220..61a9c63eeb` exits 0. Status `in-progress`.
- 2026-12-02: row -2's fix commit `0215d609c7`; `prove-row DW-doctor-cursor-pilot-2026-11-30-2 --per-hunk` exits 0:
  its three judged hunks (`_undone`'s signature, its body, `_Repo.reverted`'s post-image read) read `pinned`, the
  module docstring `inert`, Story 78.1's preparatory commit `63fd215436` `prepares` row -1, and AC10's check passes.
  Row -3's fix commit follows it directly. `--fail-unevaluable` is added in `_build_parser`, so `main` in
  `sources/__main__.py` moves from `:297` to `:306` and the compiled doctor skill is re-anchored as 0.1.8 in the same
  commit (`AGENTS.md`'s SKF line and `.claude/skills/.export-manifest.json` follow; Story 78.3 re-anchors again for
  its own moves). Deviation, recorded: `main` keeps its no-flag, no-base `hunk-survival` path on `DISPATCH` (which
  `test_main_calls_through_the_dispatch_entry_by_name` pins), and takes the direct `gather` call, now passing
  `unevaluable_fails=args.fail_unevaluable`, when `--base`, `--head` or the flag is given; so both of its paths pass
  the flag, the blocking step's (no `--base`) included. `gather` converts a WARN whose check is
  `hunk-survival-unevaluable`, or whose evidence carries `exception`, since `_gather` reports no other WARN. The
  row -3 nodes failed on the unchanged source (the red run above); a fourth, the blocking step's own command on a
  checkout with no `refs/remotes/origin/main`, joins them. `tests/scripts/test_detectors_blocking_steps.py`'s
  `_step_argv` reads the one step whose `run:` starts with the source's command, and a new case clones with no
  `origin/main` and asserts the step's command exits 2 with one `hunk-survival-unevaluable` FAIL. `hunk-survival`
  joins `test_sources_unmeasured.py`'s `DETECTORS_CI_NAMES` and `BORN_UNEVALUABLE_NAMES`. The `pixi.toml`
  description changes only, so `environment.yaml` needs no change and `pyforge steward estate reconcile` was not run
  (as Story 78.1 recorded). Pre-existing on the branch, not this story's: `docs-currency-check` exits 2 on
  `docs/how-to/air-gapped-mirror-setup.md`, whose source `docs/explanation/enterprise-deployment.md` moved in
  `aacf2fc967`; reported to the coordinator. The 0.1.8 re-anchor, recorded: `skf-update-skill` run headless halted at
  its init (this worktree has no `_bmad/_memory/forger-sidecar/forge-tier.yaml`, and no forge-data provenance map for
  0.1.7), so its moved-export path was carried through the workflow's own helpers in stage order (the [MANUAL]
  inventory and verify, `skf-skill-inventory version next-patch`, the staged copy, `skf-validate-output`,
  `skf-verify-provenance-completeness`, `skf-update-active-symlink`), with the moved line values (`main` `:306`, one
  `[SRC:...:L293]` citation now `:302`) and the 0.1.8 note written into the staged package; a fresh
  `skf-extract-public-api --mode full` confirmed `main` is the one export that moved. `skf-export-skill` ran end to
  end and wrote `AGENTS.md`'s SKF block (its marker's date now reads 2026-12-02) and the export manifest. Status
  `in-review`.
- 2026-12-02: the independent review of `0215d609c7` and `8940eae341` (fresh context; notes `review-78-2.md`, verdict
  approve with follow-ups). H1: the entry above was wrong to call the air-gapped page `docs-currency-check`'s only
  finding: `8940eae341`'s contract row made `docs/how-to/diagnose-with-doctor.md` stale too (its `sources:` name
  `contract.md`). The page was re-read against the new `--fail-unevaluable` row; it covers the `pyforge doctor` verbs
  and points to the detectors page for the sources dispatcher, so no text changes, and its `verified:` moves to
  2026-12-02. The air-gapped page stays the one pre-existing finding.
- 2026-12-02: the review's M1 (no test pinned the count rule's added-copies term; dropping `- copies` kept both
  hunk-survival modules green while the replays moved from 15 to 24 and from 19 to 34 FAILs). Two in-process cases:
  a refined fix whose added line still stands as often as the fix left it, its old line back in another call (stands;
  red when the term is dropped), and the two-copies case reworked so its site reads as before the fix and one copy
  lives on elsewhere (stands; red when the hunk's copies are counted as one). `tests/scripts`'s burn-down case now
  asserts AC3's exact 15 `hunk-survival` ids. In-process and `tests/scripts` cases are not row nodes, so no row is
  re-cited. The Lows go to doctor's ledger under ruling D72: L2 (a re-indented fix never reads undone) as
  `DW-doctor-78-2-1`, L3 (a worktree cannot run `skf-update-skill` headless) as `DW-doctor-78-2-2`, L4 (the
  post-image is read eagerly) as `DW-doctor-78-2-3`. L1 (row -2's `fixed:` line cites `hunk_survival.py:302` and
  `:460`, which row -3's docstring moved by three lines) is corrected in place in the next, planning-only commit,
  naming `0215d609c7` (ruling D69), so that commit backs the line and `0215d609c7` stays the commit the survival pass
  judges.
- 2026-12-02: the review's L1, corrected in place (ruling D69): row -2's `fixed:` line cites `hunk_survival.py::_undone`
  and `::reverted` instead of the line numbers row -3's docstring moved, and names its fix commit `0215d609c7`. This
  commit changes planning files only, so it owns no file of the row: `0215d609c7` stays the commit the survival pass
  judges, and `prove-row` takes this commit as a test-only follow-up and proves `0215d609c7`'s hunks at its tree.
  The story's review follow-ups are complete; status stays `in-review` (it reads `done` once the coordinator's AC14
  and the PR bar pass).

## Criteria from v6 epics.md (Story 78.2)

As an operator merging a burn-down,
I want a revert of one site of a repeated fix line, and a branch whose range cannot be read, to fail the blocking step,
So that a resolved row whose fix is gone cannot pass on a line that happens to occur twice, or on a lost base.

**Type:** feature • **Effort:** M • **Deps:** 78.1 (same PR; cross-station, same PR: AC10 runs `prove-row --per-hunk`, which steward Stories 157.1 and 157.2 land) • **FR/AD:** spec-pyforge-doctor DOCTOR-CAP-102 (amended 2026-11-30); AD-15 (one clause added 2026-11-30)
**Flag:** `flag-exempt: detector-or-gate` (a check that judges; a gated gate is a silent green)
**Surface:** `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__main__.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_counts.py`, `src/shared/packages/pyforge-doctor/tests/unit/doctor_source_child.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_unmeasured.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_dispatch.py`, `.claude/skills/pyforge-doctor/`, `.claude/skills/.export-manifest.json`, `AGENTS.md`, `.github/workflows/detectors.yml`, `tests/scripts/test_detectors_blocking_steps.py`, `src/shared/packages/pyforge-steward/tests/meta/test_detectors_blocking_steps.py`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/deferred-work-ledger.md`, `pixi.toml`, `environment.yaml`, `docs/how-to/pixi-tasks.md`, `docs/how-to/run-a-deferral-burn-down.md`, `docs/how-to/run-and-understand-detectors.md`, `docs/map.yaml`
**Spec:** `planning-artifacts/specs/spec-78-2-hunk-survival-counts-a-repeated-line-and-fails-closed-in-ci.md`
**Given** `_undone` tests membership, so a revert of one site of a fix whose line repeats elsewhere in the file reads as "stands", and an unresolvable base is a WARN that exits 0 in the blocking Detectors step
**When** the undone rule counts each telling line against the fix commit's own post-image (a pure addition also needs its own pre-image back at head), keeping the 2026-11-29 rule as its floor, and the blocking step runs the source with `--fail-unevaluable`
**Then** the audit's two probes FAIL (only the `OsvEngine` site of `03a5cff7a6`, only the `cli.py:1857` line of `6469e67443`), a refactor that folds two copies into one helper passes, and a lost base or a gather that raises FAILs that step as `hunk-survival-unevaluable`
**And** the burn-down replay keeps Story 77.2's 15 `hunk-survival` FAILs by id, the audited replay reads 19 by id (77.2's 18 plus `DW-FU-3-2-9`, explained in the story spec), the sweep and `hunk-survival-check` keep the WARN, each row is proved hunk by hunk (no hunk `unpinned`; a preparatory commit's hunks `prepared`, pure adds that a `pinned` fix-commit hunk uses; every `name-error` hunk covered by a `pinned` hunk), and the doctor and steward suites exit 0
**Status:** done
