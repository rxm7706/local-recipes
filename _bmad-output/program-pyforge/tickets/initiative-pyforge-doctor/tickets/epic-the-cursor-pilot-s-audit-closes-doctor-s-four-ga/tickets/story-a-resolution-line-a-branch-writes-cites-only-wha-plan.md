---
title: '78.1: a resolution line a branch writes cites only what exists'
type: feature
ticket: 1
created: '2026-11-30'
status: done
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
  - 'src/shared/packages/pyforge-doctor/tests/unit/doctor_source_child.py'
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
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-a-cursor-pilot-burns-down-four-small-warden-rows/tickets/story-the-cursor-pilot-s-four-warden-fixes-plan.md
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
`hunk-survival`'s range (DOCTOR-CAP-78's form: the merge-base on a pull request, `HEAD^..HEAD` on a push to `main`), so a later
move of a cited file never reds a line already on `main`. Three steps:

1. **The parser (DOCTOR-CAP-29, `chain.py`).** Add a public `resolution_line_citations(value)` beside `resolution_line_gap`.
   It returns the path citations (a path with `:n`, `:n-m` or `::symbol`), the test nodes and the SHAs that the 77.1
   patterns find. It is built on those same patterns: one definition for writer and reader. Three kinds of token are
   not path citations: part of a URL (after `://`, or starting `//`); a token whose first segment is a host name
   (`ghcr.io/...`, `github.com/...`); and a token with no `/` whose extension no tracked file carries (a dotted module
   name such as `pyforge.doctor.sources.factory::gather`). A test node's path is the last token before its first
   `::`. An all-digit token is not judged as a SHA, since it may be a run id. Add the constant
   `RESOLUTION_EVIDENCE_CUTOFF` beside `RESOLUTION_CITATION_CUTOFF` (`chain.py:5150`). Its value is the committer date
   of the commit that adds it, this story's preparatory commit (Boundaries), made the same day as its fix commit: the
   date the rule lands (DOCTOR-CAP-29), read on the branch, not at the merge. So every line this PR writes from that commit
   on, the four pilot closures of Stories 78.1 to 78.3 included, is judged, never grandfathered. A unit test pins the
   value. Its right-hand side is a literal, the ISO date as a string (`"YYYY-MM-DD"`), never a call such as the
   `date(2026, 11, 30)` of `RESOLUTION_CITATION_CUTOFF`: a preparatory hunk holds no call on a right-hand side and no
   decorator (the fifth look's Medium on pure adds that carry behaviour). The fix commit's hunks compare it with a
   line's leading date and the commit's `%cs`, both zero-padded ISO dates, as text or through
   `date.fromisoformat` where they use it.
2. **The citation check (`hunk_survival.py`).** For each `resolution:` line the range writes on a row resolved at head
   (pass 1 of `_judged_rows`, `hunk_survival.py:485-508`, already lists them with their commit), resolve each citation
   in head's tree, with plain git only (since operator ruling D69 of 2026-12-01, only the lines that stand on the row at
   head, each written by the first commit in the range that wrote that exact text):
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
commit, and reverting any one of them alone fails at least one named node. Each node runs the source as a subprocess
and first asserts that the child did not crash (ruling D49; Boundaries). A crash on a missing name that the reversal
removes is `unjudged` (steward Story 157.1's rule 4); any other crash fails the node, so the hunk reads `pinned`
(ruling D54). Ruling D45, as D55, D58, D62 and D63 amend it, then reads a hunk `not-judged` (`name-error`) only
when it is a pure add (a module-level def, class or constant, a class-body member or an import binding) and at least
one node is unjudged on one of its names while every other node passes, and passes it only when a `pinned` hunk uses
the name (covered). A pure add that every node passes reads `unpinned`, and so does a hunk that is not a pure add with
any node unjudged (D45); an `unpinned` hunk blocks. A subprocess does not escape a missing name.
`hunk_survival.py` imports from `chain` at load (`hunk_survival.py:79`), so reverting a `chain.py` hunk that adds
`resolution_line_citations` or `RESOLUTION_EVIDENCE_CUTOFF` makes the child exit 1 on an `ImportError`. A reverted
helper that `gather` calls raises inside the gather, which `degrade_on_exception` turns into a WARN. So the new
definitions land first, in a preparatory commit, and the fix commit holds the hunks that use them (Boundaries). Under
ruling D58 `prove-row` judges that preparatory commit too (steward Story 157.1's rule 6): each of its `.py` hunks must
be a pure add that a `pinned` hunk of the fix commit uses, or it reads `unpinned`. A review follow-up that changes
the row's code re-cites the row, and under ruling D64 `prove-row` judges it and the earlier fix commit together as
the fix, never the earlier one as preparation (Boundaries). AC9 asserts the report's JSON, not only its exit code.

Ledger key: `78-1-a-resolution-line-a-branch-writes-cites-only-what-exists`. Type / Effort / Deps: feature / L / none
in this station. Cross-station, same PR, in an order that is not a cycle (third look at `61b3b08a40`): this story's
preparatory and fix commits come first, before steward Stories 157.1 to 157.4 close their rows (re-review M18); AC9
runs once steward Stories 157.1 and 157.2 have put `prove-row --per-hunk` on the branch, and the story reads `done`
only after AC9 passes. Flag: `flag-exempt: detector-or-gate` (a check that judges; a gated gate is a silent green).

### Living CAP citations

- spec-pyforge-doctor DOCTOR-CAP-29, amended 2026-11-30 (a cited fact must exist when its line is written); DOCTOR-CAP-102, amended
  2026-11-30 (the source judges the citations of the lines its range writes, and a planning-only `fixed:` closure
  must name its code commit); DOCTOR-CAP-78 (the range), realized with no text change. No AD moves. Under ruling D46 each
  keeps `shipped`, and each clause this story builds reads `(unbuilt; Story 78.1)` until it lands.
- The blocking step that runs `hunk-survival` in CI is steward Story 155.1's. Its command does not change in this story.

## Boundaries & Constraints

**Always:**
- Write each fixture case first in the new package-half module `tests/unit/test_sources_hunk_survival_citations.py`.
  Each test imports the new names (`resolution_line_citations`, `RESOLUTION_EVIDENCE_CUTOFF`) inside its own body, so
  that on the unchanged source each case fails on its own (exit 1) instead of the module failing at collection
  (exit 2). Run it on the unchanged source; each case's red goes in the Spec Change Log. The in-process AC1 cases are
  not row nodes. The module names both new check codes, which `tests/meta/test_package_half_is_the_oracle.py` requires
  of the package half.
- The row's nodes are new test functions of this module, never a new id in an existing parametrized list (a
  parametrize id `origin/main` lacks is exit 2 to `prove-row`, steward Story 157.1). Each node the row's `fixed:` line
  names runs the source as a subprocess, `[sys.executable, "-m", "pyforge.doctor.sources", "hunk-survival", ...,
  "--json"]` on a fixture repo, inheriting the test's environment (ruling D45). Never an in-process call
  (`hunk_survival.gather`, or a lazily imported name).
- **No crash first, through one guard (ruling D49; the fourth look's Lows).** This story adds the guard once, as the
  helper module `tests/unit/doctor_source_child.py` (no `test_` prefix, so pytest does not collect it). Its
  `run_source_child(argv, cwd, expect=None)` runs `[sys.executable, *argv]` and, before it returns, asserts that the
  child did not crash, with the fixed message `crash: <exception line>`. Stories 78.2 and 78.3 import it, and no row
  node starts a child any other way. The child crashed in two cases:
  - it exits 1, outside the source's exit domain `{0, 2, 130}`, with a traceback on stderr. The exception line is the
    one steward Story 157.1 defines, the class and text of the exception that ended the child
    (`crash: ImportError: cannot import name 'resolution_line_citations' from 'pyforge.doctor.sources.chain'`). It is
    read after the last traceback header on stderr, of either form Python 3.14 prints (the fifth look's Medium: a
    column-0 rule alone reads no line for an `ExceptionGroup`, whose header and line Python indents, and reads the
    cause's line for a group raised from one):
    - after a column-0 `Traceback (most recent call last):` header, the first line at column 0;
    - after a group's header, `  + Exception Group Traceback (most recent call last):`, the first line that starts
      `  | ` with no further indent, that prefix stripped: the group's own line
      (`ExceptionGroup: <text> (<n> sub-exceptions)`). A frame or source line sits deeper (`  |   File ...`), and a
      member's line deeper still (`    | ValueError: ...`), so a member is never read.

    So a note that `add_note` prints after the line is never read, and a chained cause never is: its traceback comes
    before the last header (`raise X from NameError(...)` reads `X`; a group raised from a cause reads the group).
    Checked on Python 3.14.10, 2026-11-30;
  - its JSON holds a finding whose evidence carries the key `exception`: `degrade_on_exception`'s WARN for a gather
    that raised (`sources/__init__.py:646`), a raise the entry point turned into a finding, as steward's exit 70 is.
    The exception line is the `<class>: <text>` that the finding's message ends with. The guard reads that key, never
    `models.is_gather_failure`, which also matches a cannot-evaluate WARN.

  Only then does the node assert on the exit code and the JSON. A node that raises on purpose passes its expected
  line as `expect` (Story 78.2's raised-gather node), and any other is a crash. `prove-row`'s rule 4 (steward Story
  157.1) reads the message's exception line like any other: a crash on a missing name the reversal removes is
  `unjudged`, and D45 (as D55, D58 and D63 amend it) decides the hunk; any other crash, a `degrade_on_exception` WARN
  on any other exception included, fails the node (ruling D54). The helper lists the row-node modules in a tuple,
  `ROW_NODE_MODULES` (this story's module; Stories 78.2 and 78.3 add theirs). This module holds the guard's own cases:
  an `ImportError` child gives `crash: ImportError: <text>` exactly, and so does a gather-failure WARN with its own
  class and text; a child that ends on an exception with a note, on `raise RuntimeError(...) from NameError(...)`, on
  an `ExceptionGroup` and on an `ExceptionGroup` raised from a `NameError` gives the final exception's line, the
  `RuntimeError` and the group's line read from its indented header, never a member's or the cause's; and an AST check
  fails when a module of `ROW_NODE_MODULES` makes a `subprocess` call whose arguments name `sys.executable`, so every
  row node's child runs through the guard.
- **No new name through a fallback (ruling D63's residual risk).** Under D63 a pure-add hunk that one node is
  unjudged on while the others pass reads `name-error`, so a node that reached a new name through a dynamic lookup
  with a fallback (`getattr(mod, "x", default)`, `hasattr`, `try: from … import x` / `except ImportError`) would pass
  through the fallback and hide the missing name. No row node does: each child reaches doctor's names through the
  source's own imports at load, and `sources/__main__.py`, `sources/__init__.py`, `chain.py`, `hunk_survival.py` and
  `models.py` hold no such lookup (checked at `8c4eb8103d`). Story 78.3's detectors-row node imports
  `scripts/detectors.py`'s names outside its `except ImportError` (`:412`), so no catch on its path stands in for a
  missing name.
- **Pure adds first, and both commits judged (rulings D49 and D58).** A hunk that adds a name another hunk reaches
  crashes the child when it is reverted alone, so it never reads `pinned`. A new name may sit in the hunk that uses
  it, where its file allows (steward Story 157.1's advice); otherwise it lands first, in a preparatory commit made the
  same day. `prove-row` judges that commit too, since it touches the row's `location:` files inside rule 6's window,
  the branch's commits since its merge-base with `origin/main` (steward Story 157.1's rule 6): each of its `.py` hunks must be a pure add (a module-level def, class or
  constant, a class-body member, an import binding) that a `pinned` hunk of the fix commit uses, so it reads
  `prepared`; any other reads `unpinned`. Each commit passes lint, types and both doctor suites on its own. So the
  story makes two commits:
  - the preparatory commit adds `chain.py`'s `resolution_line_citations` (a def) and `RESOLUTION_EVIDENCE_CUTOFF` (a
    module-level constant whose right-hand side is a string literal), and in `hunk_survival.py` the new helpers that
    resolve one citation in head's tree and that tell whether a named commit changed a file outside the planning
    files, with the in-process AC1 cases that call them and the guard module. Each helper is a module-level def with
    no decorator, never a `_Repo` method: the fix commit's hunks call it by its bare name, a load that binds to its
    module-level definition, while a call on a parameter (`repo.resolve(...)`) binds to no class the use site names,
    so rule 5's binding rule would never read it as a use (the fifth look's Medium on `used_by`). It imports no name
    it does not use, so ruff passes. Nothing calls the helpers yet, so it changes no verdict and closes no row;
  - the fix commit adds the two `chain` names to `hunk_survival.py`'s `from .chain import ...` statement (`:79`), and
    the hunks in `_judged_rows` and `gather` that take each line's citations from `resolution_line_citations`, test
    its two dates against `RESOLUTION_EVIDENCE_CUTOFF`, call the helpers and report `hunk-survival-citation`,
    `hunk-survival-unbacked-fix` and the citation pass's OK finding, with the row's nodes and the closure. Those hunks
    use every preparatory name, so each preparatory hunk is covered directly. The import hunk, reverted alone, crashes
    every child on a name it removes, so it reads `name-error`, covered by the `_judged_rows` hunk that uses the
    names (ruling D55). An import binding is in rule 5's `name-error` set because ruling D62 makes that set D58's
    pure-add set (the fifth look's G3: the set had left imports out, so this hunk read `unpinned` and AC9 could not
    pass). Every other judged hunk fails a node when it is reverted alone.

  Rule 6's window runs from the merge-base with `origin/main` to the row's last fix commit, the last commit in the
  report's `fix_commits` (`merge-base..<last fix commit>^`; the sixth look's Medium; ruling D68 on the eighth look at `2629c7dd22`, M1: so a commit
  between the code fix and a test-only follow-up sits in the window, never in none), less every row's fix-writing
  commits. In it the preparatory commit is the only commit that
  touches `chain.py` or `hunk_survival.py`: the row's `location:`, which also holds the one `.py` file the fix
  commit's judged hunks touch, so the files rule 6 judges stay these two when it also judges those files (the fifth
  look's G4). A refactor of either is pinned in the fix commit or left out of the PR, since a refactor in a judged
  preparatory commit reads `unpinned`.
- **A review follow-up joins the fix (ruling D64; the sixth look's H2).** A follow-up commit that changes this row's
  code re-cites the row in that same commit: a new `resolution:` line dated that day, reading `fixed:`, that names a
  backticked node for each judged hunk of the fix, since `prove-row` runs only the nodes the row's newest line names
  (steward Story 157.1's rule 5). `prove-row` then takes the follow-up as the last fix commit and judges the earlier
  fix commit with it as one fix, never as a preparatory commit (steward Story 157.1's rule 3): the judged hunks are
  the union's net change, each reverted alone at the follow-up's tree and reported with the follow-up as its
  `commit`, so a follow-up that rewrites a line the first fix wrote gives one hunk. A follow-up that does not re-cite
  the row is judged by no proof; every code change of the row re-cites it. The union must reverse-apply at the
  follow-up's tree, or `prove-row` exits 2, and a later commit of another Story that rewrote the fix's lines can stop
  it; so this story's independent review and every follow-up land before Story 78.2's first commit, as steward Story
  157.1's rule 3 requires of every row-fixing Story (rulings D66 and D68: the order is mandatory). A late
  follow-up that cannot keep that order re-cites the latest row whose fix touched its lines, row -2 or -3, and joins
  that row's fix (ruling D66; the seventh look at `a68f8a10f1`, J1). A later
  follow-up's window also holds Story 78.2's preparatory commit, if there is one, read as row -2's preparation
  (`prepares`), and leaves the fix commits of rows -2 and -3 out. AC9 reads the report the same way.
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
  judged hunk of that commit (ruling D41). Keep the fix commit to hunks a named node fails, and to pure adds that read
  `name-error` and are covered; a new name goes to the preparatory commit wherever it can stand there alone, and a
  refactor is pinned or left out (ruling D58). The new check judges that line in this same PR (AC5).
- Commit order (re-review M18): this story's fix commit is the first commit of the Phase 3 PR that writes a
  `resolution:` line on any of the eight pilot gate rows (`DW-doctor-cursor-pilot-2026-11-30-1` to `-4` and
  `DW-steward-cursor-pilot-2026-11-30-1` to `-4`). The cutoff is the date of the preparatory commit just before it,
  made the same day, so a steward closure (Stories 157.1 to 157.4) committed on an earlier day would be grandfathered,
  never judged. Every other pilot closure commits after it, and AC5b proves on the PR's final HEAD that all eight are
  judged.
- **`main` is merged in first (the seventh look at `a68f8a10f1`, M-g; the timing was stated only in the gitignored
  gap analysis).** Before this story's preparatory commit, merge `origin/main` into the branch, so no conflict
  resolution lands in a row's window. Resolve everything in the merge commit itself:
  - an append-only file (a `.memlog.md`, a Dream, an `epics.md`, a deferred-work ledger, `docs/map.yaml`'s rows) keeps
    both sides' entries, `main`'s first;
  - a generated file is regenerated, never merged by hand: each `sprint-status-ledger.yaml` by
    `pixi run --frozen -e pyforge-guild sprint-ledger-sync -- --project <station>`, each station's
    `test-architecture.md` by `pixi run --frozen -e pyforge-guild tea-playwright-all`, and
    `docs/reference/roadmap.md` by `pixi run --frozen -e pyforge-guild docs-roadmap`, which also re-stamps its
    `docs/map.yaml` row;
  - `scripts/.spec-surface-baseline.json` takes `main`'s side; then, after `git add`, each Spec that
    `spec-surface-check` names is re-stamped scoped, one `--spec` each (AGENTS.md pre-PR checklist item 5).

  Then `spec-surface-check`, `docs-currency-check`, `story-status-check`, `chain-completeness-check`,
  `deferred-work-check`, `dream-chain-check`, `dreams-hygiene-check` and `ledger-regression-check` each exit 0, read
  from the exit code (the eighth look's Low: the merge conflicts in the ledgers and Dreams those four read). A trial merge of `origin/main` at `d8c461bffe` on 2026-11-30 (`git merge-tree`) conflicted
  on 17 files, none of them a `.py` file, so each resolution reads `not-judged` (`not-python`) in a row's window
  (steward Story 157.1's rule 6). If a `.py` file conflicts when the merge is made, stop and ask the operator: its
  resolution would sit in the window of any later row whose fix touches that file, where it is not a pure add and
  reads `unpinned`.
- Re-read `docs/how-to/run-a-deferral-burn-down.md` against the change. Step 4 (`:108-116`) says that `hunk-survival`
  also checks that each line the branch writes cites a path, line, test and commit that exist, and that a `fixed:` line
  written in a commit that changes no code names the commit that did. Its `sources:` already list `chain.py` and
  `hunk_survival.py`, so `verified:` moves to the day of the change.
- Update the `hunk-survival-check` task description (`pixi.toml:1638-1640`) to name the two new FAILs. Then regenerate
  `docs/how-to/pixi-tasks.md` (`pixi run --frozen -e pyforge-guild docs-pixi-tasks`), which also re-stamps `docs/map.yaml`.
  Then run `pixi run --frozen -e pyforge-steward pyforge steward estate reconcile`. `environment.yaml` changes only if it reports
  drift.
- Run both doctor suites before each commit, and read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never judge a line written before the range, or a line whose date and writing commit both predate the cutoff.
- Never resolve a citation against the working tree: head's tree and history only.
- Never change `resolution_line_gap`, `RESOLUTION_CITATION_CUTOFF` or the `deferred-work` source's verdicts.
- Never rewrite a ledger row's lines that `main` holds to make the check pass. A line this branch wrote and `main` does not yet hold may be corrected in place (operator ruling D69 of 2026-12-01): the citation pass judges only the lines that stand on the row at head, each attributed to the first commit in the range that wrote that exact text. Any other failing row is corrected, re-cited or reopened by its owning station.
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
`hunk-survival-check` and `deferred-work-check` exit 0 on this branch with this story's own closure judged (and all
eight pilot rows judged on the PR's final head), the row is proved hunk by hunk (no hunk `unpinned`; the preparatory
commit's hunks `prepared`, pure adds that the fix commit's `pinned` hunks use; every `name-error` hunk covered by a
`pinned` hunk), and the doctor package and live-tree suites exit 0

- **AC1: the fixture cases fail before and pass after.** Expected: exit 0 (and, on the unchanged source, exit 1 with
  each case failing on its own, recorded). The cases: a nonexistent path; a real path past its last line; a missing
  `::symbol`; a test node whose `def` is gone; a bare test name no file defines; a SHA that names no commit; the
  `fixed:` line committed alone; a planning-only `fixed:` line that names an earlier code commit (passes); a URL with a
  port, an all-digit run id (`36851139248`), a host-prefixed token (`ghcr.io/org/image`) and a dotted module name
  (`pyforge.doctor.sources.factory::gather`), each not judged; a line and a commit dated before the cutoff (counted as
  `grandfathered`, not failed); a backdated line in a commit dated on the cutoff (judged); and the crash guard's cases
  (rulings D49 and D54, the fourth look's Lows): an `ImportError` child and a gather-failure WARN each give
  `crash: <class>: <text>` exactly; a note, a chained cause, an `ExceptionGroup` and a group raised from a cause each
  give the final exception's line, a group's read from its indented header (`ExceptionGroup: <text> (<n>
  sub-exceptions)`); and the AST check of `ROW_NODE_MODULES`.

  ```bash
  pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py -q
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
  pixi run --frozen -e pyforge-guild python -m pytest "tests/scripts/test_detectors_blocking_steps.py::test_detectors_blocking_hunk_survival_step_reds_the_pilot_citation_probes" -q
  pixi run --frozen -e pyforge-guild scripts-lib-test
  ```

- **AC3: the calibrated replay keeps its verdict, by id.** Expected: exit 0. The source exits 2; its `hunk-survival`
  FAILs are exactly the 15 rows Story 77.2's rule reads there (the set Story 78.2's AC3 also asserts), its
  `hunk-survival-scope` FAILs include `DW-marshal-87-14`, and it holds no `hunk-survival-citation` or
  `hunk-survival-unbacked-fix` FAIL.

  ```bash
  pixi run --frozen -e pyforge-guild python -c "import json,subprocess,sys; p=subprocess.run([sys.executable,'-m','pyforge.doctor.sources','hunk-survival','--base','29ed526669','--head','870b8c6437','--json'],capture_output=True,text=True); f=json.loads(p.stdout or 'null') or []; ids={x['evidence'].get('id') for x in f if x['check']=='hunk-survival' and x['status']=='fail'}; want={'DW-2-2-10','DW-2-2-6','DW-2-2-7','DW-2-3-3','DW-2-9-1','DW-3-7-3','DW-3-8-1','DW-5-5-4','DW-5-9-1','DW-FU-4-10','DW-FU-53-3','DW-atlas-egm-2026-11-1','DW-mason-25-4-2','DW-mason-25-4-4','DW-mason-egm-2026-11-2'}; scope={x['evidence'].get('id') for x in f if x['check']=='hunk-survival-scope' and x['status']=='fail'}; ok=p.returncode==2 and ids==want and 'DW-marshal-87-14' in scope and not any(x['check'] in ('hunk-survival-citation','hunk-survival-unbacked-fix') and x['status']=='fail' for x in f); sys.exit(0 if ok else 1)"
  ```

- **AC4: the replay that holds the planning-only closures grandfathers them.** Expected: exit 0. Over
  `29ed526669..3bc0160e1d`, which holds `7782858300` (the 2026-11-29 audit commit and its SHA-less `fixed:` lines), the
  source exits 2 on its survival FAILs only: no `hunk-survival-citation` or `hunk-survival-unbacked-fix` FAIL, and the
  citation pass's OK finding counts `grandfathered` above 0.

  ```bash
  pixi run --frozen -e pyforge-guild python -c "import json,subprocess,sys; p=subprocess.run([sys.executable,'-m','pyforge.doctor.sources','hunk-survival','--base','29ed526669','--head','3bc0160e1d','--json'],capture_output=True,text=True); f=json.loads(p.stdout or 'null'); ok=p.returncode==2 and isinstance(f,list) and not any(x['check'] in ('hunk-survival-citation','hunk-survival-unbacked-fix') and x['status']=='fail' for x in f) and any(x['check']=='hunk-survival-citation' and x['status']=='ok' and x['evidence'].get('grandfathered',0)>0 for x in f); sys.exit(0 if ok else 1)"
  ```

- **AC5: this branch is green, and its own closure is judged, not grandfathered.** Expected: exit 0 for each. The
  second command asserts that the citation pass's OK finding lists `DW-doctor-cursor-pilot-2026-11-30-1` in
  `judged_rows`.

  ```bash
  pixi run --frozen -e pyforge-guild hunk-survival-check
  pixi run --frozen -e pyforge-guild python -c "import json,subprocess,sys; p=subprocess.run([sys.executable,'-m','pyforge.doctor.sources','hunk-survival','--json'],capture_output=True,text=True); f=json.loads(p.stdout or 'null'); ok=p.returncode==0 and isinstance(f,list) and any(x['check']=='hunk-survival-citation' and x['status']=='ok' and 'DW-doctor-cursor-pilot-2026-11-30-1' in x['evidence'].get('judged_rows',[]) for x in f); sys.exit(0 if ok else 1)"
  ```

- **AC5b: the closing citation proof, on the PR's final HEAD (re-review M18).** Run again after the last Story of the
  Phase 3 PR lands, before the push; the PR bar repeats it beside steward Story 157.2's AC2b. Expected: exit 0. The
  source exits 0, and its citation pass's OK finding lists all eight pilot gate rows in `judged_rows`, none of them
  grandfathered (the commit order in the Boundaries).

  ```bash
  pixi run --frozen -e pyforge-guild python -c "import json,subprocess,sys; p=subprocess.run([sys.executable,'-m','pyforge.doctor.sources','hunk-survival','--json'],capture_output=True,text=True); f=json.loads(p.stdout or 'null') or []; want={f'DW-{s}-cursor-pilot-2026-11-30-{n}' for s in ('doctor','steward') for n in (1,2,3,4)}; judged=set().union(*[set(x['evidence'].get('judged_rows',[])) for x in f if x['check']=='hunk-survival-citation' and x['status']=='ok']); ok=p.returncode==0 and want<=judged; sys.exit(0 if ok else 1)"
  ```

- **AC6: the citation shape rule still holds.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild deferred-work-check
  ```

- **AC7: the codes and the constant are in the contract.** Expected: exit 0.

  ```bash
  python3 -c "import sys; t=open('_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md').read(); sys.exit(0 if all(c in t for c in ('hunk-survival-citation','hunk-survival-unbacked-fix','RESOLUTION_EVIDENCE_CUTOFF')) else 1)"
  ```

- **AC8: the how-to says it, and the docs are current.** Expected: exit 0 for each.

  ```bash
  python3 -c "import sys; t=open('docs/how-to/run-a-deferral-burn-down.md').read(); sys.exit(0 if all(n in t for n in ('hunk-survival-citation','hunk-survival-unbacked-fix')) else 1)"
  pixi run --frozen -e pyforge-guild docs-currency-check
  ```

- **AC9: the row is proved, hunk by hunk, by its JSON.** Expected: exit 0 (rulings D35, D41, D45, D49, D54, D55,
  D58, D63 and D64; the full preflight's `prove-rows --per-hunk` lane judges it the same way). The command runs
  `prove-row --per-hunk --json` and asserts its report: exit 0 with `exit_code` 0 (the whole-commit proof holds), at
  least one hunk `pinned`, the preparatory commit judged (at least one hunk `prepared`), no hunk `unpinned`, and every
  `name-error` or `prepared` hunk covered directly, a hunk of its `used_by` reading `pinned` (D55, never through
  another `name-error` hunk; D58). A hunk may read `pinned` by a node's crash on anything but a missing name (D54);
  each result's `crash` says so, and the AC does not forbid it. A covered `name-error` hunk may have some nodes
  passing (D63). With a review follow-up, the fix's hunks are the union's net change, each reported with the last fix
  commit as its `commit` (D64); the check reads them the same way.

  ```bash
  pixi run --frozen -e pyforge-guild python -c "import json,subprocess,sys; p=subprocess.run(['pyforge','steward','preflight','prove-row','DW-doctor-cursor-pilot-2026-11-30-1','--station','doctor','--per-hunk','--json'],capture_output=True,text=True); r=json.loads(p.stdout or 'null') or {}; h=r.get('hunks',[]); v=[x['verdict'] for x in h]; k=lambda x:(x.get('commit'),x.get('file'),x.get('header')); pin={k(x) for x in h if x['verdict']=='pinned'}; bad=[k(x) for x in h if (x.get('why')=='name-error' or x['verdict']=='prepared') and not any(k(u) in pin for u in x.get('used_by',[]))]; print('uncovered:',bad); ok=p.returncode==0 and r.get('exit_code')==0 and 'pinned' in v and 'prepared' in v and 'unpinned' not in v and not bad; sys.exit(0 if ok else 1)"
  ```

- **AC10: doctor's package suite passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-doctor pyforge-doctor-test
  ```

- **AC11: doctor's coverage floor holds.** Expected: exit 0, after AC10 (which writes the coverage file it judges).

  ```bash
  pixi run --frozen -e pyforge-doctor pyforge-doctor-coverage-gate
  ```

- **AC12: doctor's live-tree suite passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test
  ```

- **AC13: lint and types pass.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild lint-types
  ```

## Binding

- Capabilities: spec-pyforge-doctor DOCTOR-CAP-29 and DOCTOR-CAP-102 (each amended 2026-11-30); DOCTOR-CAP-78 (the range, realized); no AD
  moves.
- Row: `DW-doctor-cursor-pilot-2026-11-30-1` (doctor's `deferred-work-ledger.md`), from warden Story 38.1's § Audit,
  finding D1.
- Dream: `docs/dreams/pyforge-doctor.md`, the 2026-11-30 entry on the Cursor pilot's audit.
- Rulings: D30 ("One PR for all"), as amended by D37 ("Land without them"), and D31 of 2026-11-30; D35 ("Block": the
  per-hunk lane of the full preflight) and D41 (per-hunk judges `.py` hunks with an AST change only, and lists the
  rest) of 2026-11-30; D45 (a hunk is `name-error` only when it purely adds top-level defs and the error names one;
  doctor's row nodes run as subprocesses; each `--per-hunk` AC asserts the JSON), D46 (DOCTOR-CAP-29 and DOCTOR-CAP-102 keep
  `shipped`, each 2026-11-30 clause tagged `(unbuilt; Story 78.n)` until its Story lands) and D47 (the re-review's
  other fixes) of 2026-11-30; D49 of 2026-11-30 (a node that crashes through the entry point is `unjudged`; each node
  first asserts "no crash" with the message `crash: <exception line>`); D54 of 2026-11-30 (only a crash on a missing
  name the revert removes is `unjudged`; any other crash, a `degrade_on_exception` WARN on any other exception
  included, fails the node, so the hunk is pinned); D55 of 2026-11-30 (a `name-error` hunk passes only when a `pinned`
  hunk uses the name); D58 of 2026-11-30 (`prove-row` judges the preparatory commits: pure adds only, each covered by
  a `pinned` hunk of the fix commit; registrations and wiring in the fix commit); D62 of 2026-11-30 (the render of
  `spec-pyforge-steward:STEWRD-CAP-186`, whose rule 5 reads `name-error` over D58's pure-add set, an import binding
  included, which this story's import hunk relies on); D63 of 2026-11-30 (amends D45: a pure-add hunk that at least
  one node is unjudged on, while every other node passes, reads `name-error` and D55's coverage decides; every node
  passing reads `unpinned`; a hunk that is not a pure add keeps D45); D64 of 2026-11-30 (a row's own earlier
  fix-writing commits leave rule 6's window and are judged with the last one as one fix, each hunk of their net
  change reverted alone at the last fix commit's tree); D65 of 2026-11-30 (the render of `spec-pyforge-steward:STEWRD-CAP-186` that carries D63 and
  D64); D66 of 2026-11-30 (each row-fixing Story's independent review, and its follow-ups, land before any dependent
  Story's first commit; a late follow-up that cannot keep that order re-cites the latest row whose fix touched those
  lines); D68 of 2026-11-30 (the chain approved for implementation on the eighth look's M1-M4; M1 ends rule 6's window
  at the row's last fix commit); D1 of 2026-11-29 (the blocking step, unchanged here). All are
  recorded in section 1 of the Tier-3 gap analysis
  `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`.
- Epic: Epic 78, minted with this story.
- Ledger key: `78-1-a-resolution-line-a-branch-writes-cites-only-what-exists`.
- Deferred: `DW-doctor-78-1`, the unbacked-fix rule accepts any code commit (this spec's `deferred:`).
- Landing: branch `harness-parity-phase3`, in the Phase 3 PR (D30 as amended by D37: the PR lands its ready Stories,
  and the blocked 158.3, 158.4, 158.5 and 136.3 land later in their own PRs). Hand order 78.1, then 78.2, then 78.3,
  since all three edit `hunk_survival.py` or the how-to. Two commits, the same day: the preparatory commit, then the
  fix commit, which is also the PR's first pilot-row closure, before steward Stories 157.1 to 157.4 close theirs
  (re-review M18); `prove-row` judges both (D58). A review follow-up re-cites the row and joins the fix (D64),
  and the story's independent review and its follow-ups land before Story 78.2's first commit; a late follow-up that
  cannot re-cites the latest row whose fix touched its lines (D66, D68). AC9 waits for steward's `--per-hunk` on the
  branch; AC5b runs on the PR's final HEAD.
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
  unbacked-fix rule's any-commit acceptance is deferred, since closing it would amend DOCTOR-CAP-102.
- 2026-11-30: the re-review of `ee376d331d` (R2, M18 and the 78.x Lows) and rulings D45 to D47. The row's nodes run
  the source as a subprocess, since `hunk_survival.py:79` imports `chain` at load and an in-process node would fail a
  reverted `chain.py` hunk on a missing name (D45). AC9 asserts the `--per-hunk --json` report: `pinned` present,
  `unpinned` absent, no `name-error` on `chain.py` or `hunk_survival.py`. This story's fix commit is the PR's first
  pilot-row closure, and AC5b asserts all eight pilot rows in `judged_rows` on the final HEAD (M18). AC3 asserts the
  replay's FAIL ids as a set, not as substrings. Every `pixi run` carries `--frozen`. DOCTOR-CAP-29's and DOCTOR-CAP-102's
  2026-11-30 clauses read `(unbuilt; Story 78.n)` in the next render (D46). Still `draft`.
- 2026-11-30: the third look at `61b3b08a40` (T2 and the 78.x Lows) and ruling D49. The old text kept the child's
  traceback out of the node's assertion message, so a crash read as a failure by assertion and the hunk as `pinned`.
  Now each node first asserts that its child did not crash, with the fixed message `crash: <exception line>`. A crash
  is a traceback exit or a gather-failure finding, and `prove-row`'s rule 4 reads a crash on a missing name the
  reversal removes as `unjudged`. A subprocess does not escape a
  missing name, so every new name (`resolution_line_citations`, `RESOLUTION_EVIDENCE_CUTOFF`, the import, the new
  helpers) lands in a preparatory commit, made the same day before the fix commit. The fix commit holds the calls, and
  the cutoff is the preparatory commit's date. AC9 now asserts no `name-error` and no `unjudged` result on any hunk.
  AC1 gains the guard's two cases. "The node's error" now reads "every node is unjudged on a missing name that is one
  of them", as in steward Story 157.1. A
  top-level definition is what 157.1 counts as one, and the story relies on no constant reading as one. The Deps line
  states the order, so it is not a cycle: the fix commit precedes steward's closures, and AC9 runs after 157.2. No
  CAP text moves. Still `draft`.
- 2026-11-30: the fourth look at `af667ccc03` (F4, the 157.x and 78.x Mediums and Lows) and rulings D54, D55 and D58.
  `prove-row` now judges the preparatory commit (D58): its `.py` hunks are pure adds that a `pinned` fix-commit hunk
  uses, read `prepared`. The import of the two `chain` names moves to the fix commit, since alone in the preparatory
  commit it would be an unused import; it reads `name-error`, covered by the `_judged_rows` hunk, which uses both
  names, so every preparatory hunk is covered directly. A refactor of the row's files is pinned or left out. AC9 now
  asserts a `prepared` hunk and every `name-error` or `prepared` hunk covered directly (D55), and drops "no node
  crashed": a crash on anything but a missing name pins (D54), and the results now carry `crash`. The guard is one
  helper, `tests/unit/doctor_source_child.py`, which 78.2 and 78.3 import, with an AST check that every row-node
  module starts its child through it. Its exception line is steward Story 157.1's (not the traceback's last line,
  which a note, a chained cause or an `ExceptionGroup` breaks), and it reads the `exception` key, not
  `models.is_gather_failure`, which also matches a cannot-evaluate WARN. No CAP text moves. Still `draft`.
- 2026-11-30: the fifth look at `5719903647` (G3, G4 and the 78.x Mediums) and ruling D62. The guard's exception
  line reads the last traceback header of either form: after a column-0 header, the first column-0 line; after an
  `ExceptionGroup`'s indented header (`  + Exception Group Traceback ...`), the first `  | ` line with no further
  indent, prefix stripped, so a group reads its own line, never a member's or a cause's (checked on Python 3.14.10;
  the column-0 rule alone read no line for a group). AC1 gains a group raised from a cause. The import hunk's
  `name-error` rests on D62, which makes rule 5's set D58's pure-add set (G3: the set had left imports out, so AC9
  could not pass). `RESOLUTION_EVIDENCE_CUTOFF` is a string literal, and each new helper a module-level def with no
  decorator, never a `_Repo` method, so the preparatory commit holds no call on a right-hand side and no decorator,
  and each use is a bare-name load that rule 5's binding rule reads (the Mediums on pure adds that carry behaviour
  and on `used_by`). The window's files stay the row's two, which also hold the fix commit's judged file (G4). No CAP
  text moves. Still `draft`.
- 2026-11-30: the sixth look at `8c4eb8103d` (Q, H2 and the Medium on stale rule-6 wording) and rulings D63 to D65.
  The Intent and the guard's bullet read D45 as D63 amends it: a pure-add hunk that at least one node is unjudged on,
  the rest passing, reads `name-error` and D55 decides; every node passing reads `unpinned`; a hunk that is not a pure
  add keeps D45. A new bullet names D63's residual risk, a name reached through a lookup with a fallback, and records
  that no row node does so. Rule 6's window is named from the merge-base, never the previous closure. A new bullet
  says a review follow-up re-cites the row and joins the fix (D64), the union's net change judged at the follow-up's
  tree, and that it lands before Story 78.2's first commit where the review allows, since another Story's later
  rewrite of the fix's lines can stop the union reverting there (exit 2). AC9 names D63 and D64; its command is unchanged and still passes.
  No CAP text moves. Still `draft`.
- 2026-11-30: the seventh look at `a68f8a10f1` (J1) and ruling D66. A late review follow-up that cannot land before
  Story 78.2's first commit touches `hunk_survival.py` re-cites the latest row whose fix touched its lines, row -2 or
  -3, and joins that row's fix. The follow-up bullet, the Rulings and the Landing
  say so. No AC or CAP text moves. Still `draft`.
- 2026-11-30: the seventh look at `a68f8a10f1` (M-g). Merging `main` into the branch before this story's preparatory
  commit was stated only in the gitignored gap analysis, with no resolution method. A Boundaries bullet now names the
  timing and the method: append-only files keep both sides' entries, `main`'s first; generated files are regenerated
  (`sprint-ledger-sync`, `tea-playwright-all`, `docs-roadmap`); the spec-surface baseline takes `main`'s side and each
  Spec the detector then names is re-stamped scoped; four detectors exit 0. A trial `git merge-tree` against
  `origin/main` (`d8c461bffe`) conflicted on 17 files, none `.py`. No AC or CAP text moves. Still `draft`.
- 2026-11-30: the eighth look at `2629c7dd22` (M1 and the 78.1 Lows) and ruling D68. Rule 6's window now ends at the
  row's last fix commit, the last commit in `fix_commits`, as steward Story 157.1 and `spec-pyforge-steward:STEWRD-CAP-186` say, so a commit between
  the code fix and a test-only follow-up is judged. The follow-up bullet and the Landing no longer leave the order to the
  review: the story's independent review and its follow-ups land before Story 78.2's first commit, as 157.1's rule 3
  requires. The merge bullet's check list adds `deferred-work-check`, `dream-chain-check`, `dreams-hygiene-check` and
  `ledger-regression-check`. No AC or doctor CAP text moves. Still `draft`.
- 2026-12-01: implemented on branch `harness-parity-phase3`, after the merge of `origin/main` at `d8c461bffe`
  (`9cab39663d`; 17 conflicts, none `.py`). Red first: `test_sources_hunk_survival_citations.py` run on the unchanged
  source exited 1 with 31 cases failing, each alone: the 28 in-process cases on the missing names
  (`AttributeError: module 'pyforge.doctor.sources.hunk_survival' has no attribute '_unresolved_path'` and its
  siblings, `ImportError: cannot import name 'resolution_line_citations'` and `'RESOLUTION_EVIDENCE_CUTOFF'`), and the
  three row nodes by assertion (`assert 0 == 2` twice, and the counts node's unpacking of an absent OK finding). The
  crash guard's eight cases and the two AST checks test the helper itself and passed. The preparatory commit
  (`63fd215436`, committed 2026-12-01, so `RESOLUTION_EVIDENCE_CUTOFF` is `"2026-12-01"`) adds pure adds only; the fix
  commit wires them and closes the row. A local per-hunk simulation of the fix commit (each hunk of `hunk_survival.py`
  reverted alone at `-U0` and `-U3`, the three row nodes run with the reverted source first on `PYTHONPATH`) read the
  import hunk unjudged on `NameError: name 'RESOLUTION_EVIDENCE_CUTOFF'` in every node (a pure add, covered by the
  `_gather` hunks), the `_Judged` field hunk failing on a `TypeError` crash, the `_judged_rows` and emission hunks
  failing by assertion, the computation hunk failing on the local `unresolved`, and the docstring hunks inert. AC3
  (the 15 ids and `DW-marshal-87-14`) and AC4 (610 lines grandfathered) exit 0. AC9 waits for steward Stories 157.1
  and 157.2. Status `in-review`.
- 2026-12-01: the independent review (fresh session; notes `review-78-1.md`, verdict approve with follow-ups) and
  operator ruling D69. H1 (AC8 red: `pixi.toml` and the contract moved eleven pages' sources) was already healed in
  `aacf2fc967`. H2 (a line the branch wrote could never be cleared): ruled (a), so the citation pass now judges the
  lines that stand on the row at head, each attributed to the first commit in the range that wrote that exact text;
  the FAIL says "correct the line this branch wrote, or reopen the row", and the Boundaries say a line this branch
  wrote may be corrected in place. M1 (a cited file that is not text turned the source into one WARN): each candidate
  file is read alone, and an unreadable one answers no line, symbol or test. M2 (a merge read as changing no code):
  `_changes_code` reads a merge against its first parent. L3 (a tail path under a host-shaped directory was never
  judged): the parser takes head's directory names and applies the host rule only to a first segment no tracked
  directory has. L4: a failed `%cs` read is a cannot-evaluate WARN, never a silent grandfather. L1: in-process cases
  for the line-date rule, the `//` rule and the whole-word symbol. L2: the crash guard strips terminal colour codes. L5:
  the AST check also flags any `sys.executable` load in a row-node module. L6: the Boundaries step `pyforge steward
  estate reconcile` was not run to completion (it exited 3 on spec-surface drift it found in the uncommitted fix, after
  writing a memlog line and stamps that were undone); `environment.yaml` needs no change for a description-only
  `pixi.toml` edit. Red first: the four new row nodes failed on `5484c30326`'s code by assertion. The follow-up
  changes `hunk_survival.py` and `chain.py`, so it re-cites `DW-doctor-cursor-pilot-2026-11-30-1` with a line naming
  all seven row nodes (D64): a local per-hunk simulation of the union (`63fd215436` to the follow-up, three lines of
  context) read every judged hunk failing at least one node, the import hunk unjudged in every node (a covered pure
  add), and the docstring hunks inert. Still `in-review` until AC9.
- 2026-12-01: the re-review of the follow-up `62c8cd4a0b` (fresh session; notes `rereview-78-1.md`, verdict approve
  with follow-ups). H1: the corrected-line node now writes its ledger-only corrections naming the fix commit's SHA, as
  every planning-only `fixed:` line must, and asserts the corrected row has no FAIL of any check; an in-process case
  shows the trap (a ledger-only correction naming no SHA reads `hunk-survival-unbacked-fix`), and how-to step 4 says it.
  M1, the scope of ruling D69, recorded: D69 covers the citation pass; the survival pass keeps reading every line the
  range wrote, so a later line re-cites the row (building survival candidates from standing lines alone would drop a
  code commit whose `fixed:` line was corrected in a ledger-only commit). L1: one text is judged once, inside one commit
  too. L2: an in-process case for an unreadable `%cs`. L3: a positive case for the `sys.executable` AST check. L4: the
  module and function texts say "the lines that stand at head" (the `pixi.toml` description moves with its next change,
  since it re-dates twelve pages). L5: the first closure line's anchor is corrected in place to the citation pass's
  first line (D69 allows a line this branch wrote). L6: AC4's grandfathered count is 483 under D69 (lines superseded in
  `29ed526669..3bc0160e1d` no longer count); the earlier entry's 610 predates D69. Info: M2's first-parent rule also
  backs a line naming a merge of `origin/main` into a branch, the same class as `DW-doctor-78-1`. The commit changes
  `hunk_survival.py`, so it re-cites the row (D64). Still `in-review` until AC9.

## Criteria from v6 epics.md (Story 78.1)

As an operator reading a closed deferred-work row,
I want every path, line, test and commit its resolution line cites to exist,
So that a closure with invented evidence fails the pull request that wrote it.

**Type:** feature • **Effort:** L • **Deps:** — in this station (cross-station, same PR, and not a cycle: this story's preparatory and fix commits come before steward Stories 157.1 to 157.4 close their rows, and AC9 runs `prove-row --per-hunk` once steward Stories 157.1 and 157.2 land it; the story reads `done` only after AC9) • **FR/AD:** spec-pyforge-doctor DOCTOR-CAP-29 and DOCTOR-CAP-102 (each amended 2026-11-30); DOCTOR-CAP-78 (the range, realized); no AD moves
**Flag:** `flag-exempt: detector-or-gate` (a check that judges; a gated gate is a silent green)
**Surface:** `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py`, `src/shared/packages/pyforge-doctor/tests/unit/doctor_source_child.py`, `tests/scripts/test_detectors_blocking_steps.py`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/deferred-work-ledger.md`, `pixi.toml`, `environment.yaml`, `docs/how-to/pixi-tasks.md`, `docs/how-to/run-a-deferral-burn-down.md`, `docs/map.yaml`
**Spec:** `planning-artifacts/specs/spec-78-1-a-resolution-line-a-branch-writes-cites-only-what-exists.md`
**Given** `deferred-work` judges only the shape of a resolution line's citations, and `hunk-survival` passes a `fixed:` line written by a planning-only commit as a planning-only closure, so the audit's three fabricated lines on `39eade43aa` pass both blocking CI gates
**When** `hunk-survival` resolves each citation of each line its range writes at the range's head (a path among head's tracked files, its line or symbol, a test node's file and its `def`, a SHA as an ancestor of head), and fails a `fixed:` line written by a planning-only commit that names no commit that changed code, for lines dated or committed on or after `RESOLUTION_EVIDENCE_CUTOFF`
**Then** each of the audit's probes on `39eade43aa` FAILs, as `hunk-survival-citation` naming the path, the test node or the SHA, and as `hunk-survival-unbacked-fix` for the `fixed:` line committed alone; a URL and an all-digit run id are not judged
**And** older lines are grandfathered and counted, Story 77.2's calibrated replays keep their verdicts, `hunk-survival-check` and `deferred-work-check` exit 0 on this branch with this story's own closure judged (and all eight pilot rows judged on the PR's final head), the row is proved hunk by hunk (no hunk `unpinned`; the preparatory commit's hunks `prepared`, pure adds that the fix commit's `pinned` hunks use; every `name-error` hunk covered by a `pinned` hunk), and the doctor package and live-tree suites exit 0
**Status:** done
