---
title: '78.3: a burn-down story cannot read done with an empty audit'
type: feature
ticket: 3
created: '2026-11-30'
status: done
story: 78-3-a-burn-down-story-cannot-read-done-with-an-empty-audit
spec: spec-pyforge-doctor
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/burn_down_audit.py'
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/models.py'
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__init__.py'
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__main__.py'
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/data/report-schema.json'
  - 'src/shared/packages/pyforge-doctor/tests/unit/'
  - 'src/shared/packages/pyforge-doctor/tests/meta/'
  - '.claude/skills/pyforge-doctor/'
  - '.claude/skills/.export-manifest.json'
  - 'AGENTS.md'
  - 'scripts/detectors.py'
  - 'tests/scripts/test_detectors_doctor_sources.py'
  - 'tests/scripts/test_detectors_blocking_steps.py'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_detectors_blocking_steps.py'
  - '.github/workflows/detectors.yml'
  - 'pixi.toml'
  - 'environment.yaml'
  - 'docs/reference/detectors.md'
  - 'docs/how-to/pixi-tasks.md'
  - 'docs/how-to/run-a-deferral-burn-down.md'
  - 'docs/how-to/run-and-understand-detectors.md'
  - 'docs/how-to/pause-ci.md'
  - 'docs/map.yaml'
  - '_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/contract.md'
  - '_bmad-output/projects/pyforge-doctor/planning-artifacts/deferred-work-ledger.md'
  - '_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-78-3-a-burn-down-story-cannot-read-done-with-an-empty-audit.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-a-cursor-pilot-burns-down-four-small-warden-rows/tickets/story-the-cursor-pilot-s-four-warden-fixes-plan.md
  - docs/dreams/pyforge-doctor.md
  - AGENTS.md
warnings: []
deferred:
  - summary: >-
      `burn-down-audit`'s blocking Detectors step fails open: with no tracked story spec, or a file list it cannot
      read, the source gives one `burn-down-audit-unevaluable` WARN, and a gather that raises gives
      `degrade_on_exception`'s WARN; each exits 0 in that step.
    evidence: >-
      CAP-103 makes an absent subject the source's unevaluable WARN (AD-15), and Story 78.2 makes
      `--fail-unevaluable` valid for `hunk-survival` only (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__main__.py`
      validates the source-scoped flags). A gather that raises is the second path: `degrade_on_exception`
      (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__init__.py:646`), which this source's gather
      calls as `hunk_survival`'s does, leaves one WARN with check `burn-down-audit` and evidence
      `{"exception": <class name>}`, read as a gather failure by `models.is_gather_failure`; Story 78.2 turns that WARN
      into a FAIL under `--fail-unevaluable` for `hunk-survival` only. The hole is latent: every Detectors checkout
      holds about 2,100 tracked story specs, and the source reads tracked files only. Widening the flag to this source
      would amend CAP-103's text and AD-15's clause, which the Phase 3 review fixes of 2026-11-30 do not render (the
      doctor section of the Fable review of `5018d3cb6f`, and M18 of its re-review of `ee376d331d`). This deferral is
      its record, for a later Story to close, beside `DW-doctor-78-2` (the same hole in `ledger-regression`).
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__main__.py
    severity: medium
---

<intent-contract>

## Intent

**Problem:** Nothing stops a burn-down story from reaching `done` with an empty `## Audit` section
(`DW-doctor-cursor-pilot-2026-11-30-4`; warden Story 38.1, § Audit, finding D4). Same-session review is one of the
failure classes of PR #2460 (gap analysis § 2). The audit marked it "Missed (no gate)". The rule lives only in
`AGENTS.md` behavioural guideline 8 and in the how-to's step 7 (`docs/how-to/run-a-deferral-burn-down.md:149-151`).
Story 38.1 carries an Audit table only because its own AC7 asked for one, and no source reads it.

The row suggests a `story-status` or chain check. `story-status` cannot hold it. Its gather reads the gitignored
Tier-3 sprint feeds (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/marshal.py:735-750`), so on every
CI checkout it returns `story-status-unevaluable` and judges nothing. A check there would never run where it must
block. The chain sources judge the planning chain's shape, not a story spec's body.

**Approach:** a new Doctor source, `burn-down-audit`, registered as `writer-lock` and `hunk-survival` were (Story 77.2's
list):

- the `Source.BURN_DOWN_AUDIT` member (`models.py`, after `HUNK_SURVIVAL` at `:409`);
- the `REGISTRY` row: scope `repo`, subject every tracked story spec, owner doctor;
- the `DISPATCH` entry;
- the gather wrapped in `degrade_on_exception` (`sources/__init__.py:646`), as `hunk_survival`'s is, with
  `burn_down_audit` added to that function's call-site list and to `test_degrade_on_exception_call_sites`
  (`tests/unit/test_sources_registry.py`), which counts the call sites by AST;
- the report-schema source enum (additive);
- the `_DOCTOR_SOURCE_TASKS` pair in `scripts/detectors.py` (after `:373`);
- a `burn-down-audit-check` task;
- the regenerated `docs/reference/detectors.md` and `docs/how-to/pixi-tasks.md`;
- the contract rows;
- the source meta-tests.

The rule:

- **Subject.** Every tracked story spec: `git ls-files` matching
  `_bmad-output/projects/*/planning-artifacts/specs/spec-*.md`, read as `frontmatter-duplicate-keys` reads them
  (`sources/frontmatter_duplicate_keys.py:35` and `:176-180`), with the same path pattern (import it or move it to
  `chain`; never a copy that drifts). Frontmatter is parsed with `chain._frontmatter_parse_text` (`chain.py:204`).
- **A burn-down story** is a spec whose frontmatter `context:` lists `docs/how-to/run-a-deferral-burn-down.md`: it
  follows that page. A spec that names the page only in `surface:` (it edits the page) or only in its body is not one.
  Today that keeps steward Stories 155.4, 156.1 and 156.2 out, which build the page.
- **The rule.** When a burn-down story's `status:` reads `done`, its `## Audit` section (from that heading to the next
  `## ` heading) must hold a Markdown table with at least one data row whose every cell is filled. A cell holding only
  `-`, `—`, `TBD` or `TODO` is empty. Otherwise it is one FAIL `burn-down-audit` naming the spec, its status and what
  is missing: no section, no table, or no complete row.
- **Fail closed.** A spec whose frontmatter cannot be read but whose text names the page anywhere, its body included,
  is a FAIL too, since neither its `context:` nor its status can be read. No tracked story spec at all is one
  `burn-down-audit-unevaluable` WARN (AD-15). That WARN exits 0 in the blocking step: the step fails open on an empty
  or unreadable file list. So does a gather that raises, which `degrade_on_exception` leaves as one WARN (check
  `burn-down-audit`, evidence `{"exception": <class name>}`). The hole is latent (every Detectors checkout holds the
  tracked specs), and closing it would amend DOCTOR-CAP-103 and AD-15, so both paths are this spec's `deferred:` entry, not
  built here.
- **The OK finding** counts the specs read, the burn-down stories found and those judged `done`.

**Today's tree** (read-only `size_78_3.py` in the planning scratch folder, HEAD `61a9c63eeb`): 2098 tracked story specs
(re-counted in the review fixes with `git ls-tree` and the `frontmatter-duplicate-keys` pattern; the sizing said 2099).
Four name the page. One lists it in `context:`: warden Story 38.1, `done`, with an Audit table of 13 complete rows, so
it passes. The check would fail no spec on `main`.

**It blocks in CI, in ruling D1's shape.** A dedicated step after the hunk-survival step re-runs
`${{ steps.py.outputs.cmd }} -m pyforge.doctor.sources burn-down-audit`, and its exit code stands. It has no `if:`, no
`continue-on-error`, no path filter and no ledger-diff gate: a spec that turns `done` in any pull request is judged.

Why it blocks as D1's two sources do:

- D1 ("Block on all PRs") made the burn-down failure classes that a check can see into blocking steps.
- Same-session review is one of those classes. An advisory finding is exactly the "rule with no check" the row names.
- The check is deterministic and offline. It reads tracked files only, so a laptop and the runner agree.
- It fails nothing on `main` today, and `detectors-ci` gives it a local twin in `pr-preflight`.

D1 named two sources. A third step in its shape is the planner's call recorded with rulings D30 to D35 in section 1 of
the gap analysis (2026-11-30): this story's `burn-down-audit` step blocks in CI under D1. The step name says "ruling
D1" so that steward's meta-test pins it beside the other two.

The how-to must say what the check holds, or a reader cannot meet it. Step 7 gains three things: a burn-down story
spec names the page in its `context:`; the reviewer writes the audit into the spec's `## Audit` section, one table row
per failure class of the gap analysis's § 2 (Story 38.1's table is the model); and `burn-down-audit` fails a `done`
spec without it. The "How to tell it worked" table and step 8 name the check, and the page's `sources:` gain the new
module.

**The row's proof is per hunk.** The full preflight's blocking `prove-rows --per-hunk` lane (steward Story 157.2,
operator ruling D35) judges the row's fix commit hunk by hunk; under ruling D41 a judged hunk is a `.py` hunk outside
tests and planning files whose revert changes the AST, and every other hunk (the workflow step, `pixi.toml`, the
report schema, docs) is listed as not judged. So the row's `fixed:` line names, in backticks, a test node for each
judged hunk of its fix commit. Each node runs its child as a subprocess and first asserts that the child did not
crash (ruling D49; Boundaries). A crash on a missing name that the reversal removes is `unjudged` (steward Story
157.1's rule 4); any other crash fails the node, so the hunk reads `pinned` (ruling D54). Ruling D45, as D55, D58,
D62 and D63 amend it, then reads a hunk `not-judged` (`name-error`) only when it is a pure add (a module-level def,
class or constant, a class-body member or an import binding) and at least one node is unjudged on one of its names
while every other node passes, and passes it only when a `pinned` hunk uses the name. A pure add that every node
passes reads `unpinned`, and so does a hunk that is not a pure add with any node unjudged (D45); an `unpinned` hunk
blocks. A subprocess does not escape a missing name. `sources/__main__.py` imports every source at
load, so a reverted import, or a reverted `gather` its `DISPATCH` entry names, makes the child exit 1 on a `NameError`
or an `AttributeError`. A reverted `Source` member makes it exit 1 on an `AttributeError`. A reverted helper that the
gather calls raises inside the gather, which `degrade_on_exception` turns into a WARN. And no source node reaches the
`scripts/detectors.py` pair or the `REGISTRY` row.

Ruling D58 puts registrations and wiring in the fix commit (the `Source` member's uses, `REGISTRY`, `DISPATCH`, the
task registration) and judges the preparatory commit too: its `.py` hunks must be pure adds that a `pinned` hunk of
the fix commit uses. The suites pin `Source` to `REGISTRY` and `DISPATCH` in both directions, so the member lands with
them. So the preparatory commit holds only the new module's helpers, which never name the member, and the fix commit
holds the member, every registration, the module's `gather` and the hunks that FAIL a spec. A new node pins the
`REGISTRY` row and the `scripts/detectors.py` pair through `detectors-ci`'s own run path (Boundaries). A review
follow-up that changes the row's code re-cites the row, and under ruling D64 `prove-row` judges it and the earlier fix
commit together as the fix, never the earlier one as preparation (Boundaries). AC9 asserts the report's JSON.

Ledger key: `78-3-a-burn-down-story-cannot-read-done-with-an-empty-audit`. Type / Effort / Deps: feature / M / 78.2
(same PR; both edit the Detectors workflow, its two blocking-step tests and the compiled skill; cross-station, same
PR: AC9 runs `prove-row --per-hunk`, which steward Stories 157.1 and 157.2 land). Flag:
`flag-exempt: detector-or-gate`.

### Living CAP citations

- spec-pyforge-doctor DOCTOR-CAP-103, minted 2026-11-30 (a burn-down story reads `done` only after its independent audit is
  written); DOCTOR-CAP-93 (an absent subject is the source's unevaluable WARN), realized with no text change. No AD moves:
  a new `Source` member under the existing source and registry decisions (AD-3, AD-15). DOCTOR-CAP-103's "a spec that names
  the page only in `surface:` or in its body is not judged" reads, for the body, as a spec whose frontmatter reads;
  its "a burn-down spec whose frontmatter cannot be read is a FAIL" is this story's fail-closed case (unreadable
  frontmatter, the page named anywhere in the text). The spec memlog records that reading (re-review of
  `ee376d331d`); no CAP text moves.
- The blocking step and `tests/scripts/test_detectors_blocking_steps.py` were added by steward Story 155.1, and steward's
  meta-test is in spec-pyforge-steward's surface: a co-governor memlog line and scoped stamp there, with no steward CAP
  text change. `.github/workflows/detectors.yml` and `tests/scripts/test_detectors_blocking_steps.py` are in no Spec's
  surface (the baseline lists them under none) and stay ungoverned in this story. The how-to and
  `docs/how-to/pause-ci.md` are steward's pages by owner (`steward` in `docs/map.yaml`), and in spec-pyforge-doctor's
  surface (`docs/how-to/**`), so doctor's own memlog line and stamp cover them.

## Boundaries & Constraints

**Always:**
- Write the fixture cases first in the new package-half module `tests/unit/test_sources_burn_down_audit.py`. Run it
  before the source exists. It must fail (exit 2 at collection, as Story 77.2 recorded for its module), and the exit
  code goes in the Spec Change Log. The cases:
  - a `done` burn-down spec with no `## Audit` section (FAIL);
  - one with a header-only table (FAIL);
  - one with a row of empty or placeholder cells (FAIL);
  - one with one complete row (OK);
  - an `in-review` burn-down spec with no Audit (OK, not judged);
  - a `done` spec that names the page only in `surface:` (not a burn-down story);
  - a burn-down spec with unreadable frontmatter that names the page only in its body (FAIL);
  - a tree with no tracked story spec (the unevaluable WARN).

  The crash guard's own cases are Story 78.1's, in its one helper.
- The row's nodes are new test functions of that module and of the detectors-row module below, never a new id in an
  existing parametrized list (a parametrize id `origin/main` lacks is exit 2 to `prove-row`, steward Story 157.1), so
  the registration entries below are not a row's node. Each FAIL node the row's `fixed:` line names runs the source as
  a subprocess, `[sys.executable, "-m", "pyforge.doctor.sources", "burn-down-audit", "--json"]` on a fixture tree,
  inheriting the test's environment (ruling D45); the detectors-row node runs `scripts/detectors.py`'s run path as a
  subprocess. Never an in-process call through the `DISPATCH` table or an import of `burn_down_audit`.
- **No crash first, through Story 78.1's guard (ruling D49).** Before any other assertion, each node asserts that its
  child did not crash, with the fixed message `crash: <exception line>`: it starts the child only through
  `run_source_child` in `tests/unit/doctor_source_child.py`, the one copy of the guard, and this story adds its two
  row-node modules to that helper's `ROW_NODE_MODULES`, whose AST check then covers them. The guard reads the
  exception line and the `exception` key as Story 78.1 states. `prove-row`'s rule 4 (steward Story 157.1) reads the
  message's exception line like any other: a crash on a missing name the reversal removes is `unjudged`, and D45 (as
  D55, D58 and D63 amend it) then decides the hunk; any other crash fails the node (D54).
- **Pure adds first; the member, every registration and the FAIL rules in the fix commit (rulings D49 and D58).**
  `prove-row` judges the preparatory commit too, since it touches the row's `location:` (`sources/`) inside rule 6's
  window, the branch's commits since its merge-base with `origin/main` (steward Story 157.1's rule 6): each of its `.py` hunks must be a pure add that a `pinned` hunk of the fix
  commit uses, so it reads `prepared`, or it reads `unpinned`. Each commit passes lint, types and both doctor suites on
  its own, and the suites pin `Source` to `REGISTRY` and `DISPATCH` in both directions
  (`test_every_source_member_has_exactly_one_registry_entry`, `test_dispatch_covers_exactly_the_registered_sources`), so
  the member cannot land before its registrations. So:
  - the preparatory commit adds `sources/burn_down_audit.py`, one new file of module-level defs, imports and
    constants that never names `Source.BURN_DOWN_AUDIT` (the member does not exist yet; its inner gather, for
    example, takes the member as a parameter): the subject read, the burn-down test, the readers of an `## Audit`
    section and its table, the test of whether a frontmatter reads, and the inner gather's OK finding with its counts
    and its unevaluable WARN, with the in-process cases that call them. No def or class carries a decorator (no
    `@dataclass`), and every module-level constant has a literal right-hand side (a pattern is a raw string a helper
    hands to `re` where it is used, never a `re.compile(...)` call): a preparatory hunk holds no call on a
    right-hand side and no decorator (the fifth look's Medium on pure adds that carry behaviour). Nothing imports the
    module yet, so it changes no verdict and closes no row. The file is one hunk, covered by the fix commit's FAIL
    hunks, which call its helpers by their bare names;
  - the fix commit adds the `Source` member, the `REGISTRY` row, the `burn_down_audit` import and the `DISPATCH` entry
    in `sources/__main__.py`, the module's `gather` (the inner gather wrapped in `degrade_on_exception`, passing the
    member) with the `degrade_on_exception` docstring's call-site list (a docstring, which `--per-hunk` does not judge)
    and `test_degrade_on_exception_call_sites`, the report-schema enum, the `scripts/detectors.py` pair, the
    `burn-down-audit-check` task and the registrations below, and the hunks of the inner gather that FAIL a `done`
    burn-down spec with no complete Audit row and a spec whose frontmatter cannot be read but whose text names the
    page. The blocking step, the two blocking-step tests and the docs go with them, listed as not judged.

  Each judged hunk of the fix commit, reverted alone:
  - a FAIL hunk: a FAIL node's assertion fails;
  - the `DISPATCH` entry: argparse refuses the source (exit 2, no JSON), so each subprocess node's JSON assertion
    fails, and the detectors-row node's row reads `unknown` (`:471`'s `KeyError`), so its child's own `DISPATCH`
    call crashes on that `KeyError`, which is no missing name (D54);
  - the `REGISTRY` row and the `scripts/detectors.py` pair: the detectors-row node fails, by its assertion when the
    pair is gone and on `scope_for`'s `ValueError` when the row is, a crash on no missing name (D54);
  - the `Source` member (a class-body member), the `burn_down_audit` import (an import binding) and `gather` (a
    module-level def): every child crashes on the name each removes, so each reads `name-error`, covered by the
    `pinned` `DISPATCH` hunk, whose entry `Source.BURN_DOWN_AUDIT.value: burn_down_audit.gather` uses all three
    (D55). Keep `gather`'s hunk apart from the FAIL hunks: a hunk that adds a name and changes a line reads
    `unpinned`.

  This story relies on D58's pure adds as steward Story 157.1 reads them, a class-body member and a name added to an
  existing `from ... import (...)` statement among them, and on ruling D62, which makes rule 5's `name-error` set
  that same pure-add set (the fifth look's G3: the set had left class-body members and imports out, so the member
  and import hunks read `unpinned` and AC9 could not pass). The reversals delete names, never a whole module, so no
  module path needs mapping to a dotted name here.
- **The detectors-row node.** A new function in a new live-tree module of doctor's package,
  `tests/unit/test_sources_burn_down_audit_detectors_row.py` (`pytestmark = pytest.mark.live_tree`, since it reads
  `scripts/detectors.py`). Through Story 78.1's guard, a child run from the repository root puts `scripts/` on its
  path, points `detectors.ROOT` at a `git init` fixture tree holding one tracked, `done` burn-down spec with an empty
  Audit table, runs `detectors._run_doctor_sources("repo")` (`detectors-ci`'s own run path, which reads
  `_DOCTOR_SOURCE_TASKS`, `scope_for` and `DISPATCH`) and prints the rows as JSON. The node asserts a
  `burn-down-audit` row with task `burn-down-audit-check` reading `FINDINGS`. The row's `fixed:` line names it beside
  the FAIL nodes.
  - **The catch-alls on its path are read as crashes (the fifth look's Low).** `_run_doctor_sources` turns a crash
    into a plain row three ways: `except ImportError` (`scripts/detectors.py:412`) makes every doctor row `unknown`
    ("pyforge.doctor is not importable here — <text>"), the worker catch (`:439`) does the same for a pooled run, and
    `:471` makes one source's row `unknown` ("<name> raised <Class>: <text>"). A node that read only the row would
    fail a reverted pure add by its assertion, and so pin a hunk on a crash on a missing name. So the child first
    imports the names that path imports (`scope_for`, `DISPATCH`, `Source`, `is_gather_failure`, `exit_code_for`)
    outside any catch, so an import that fails is a traceback the guard reads; it runs with the default `jobs=1`, so
    `:439` is off the path; and when the `burn-down-audit` row reads `unknown` or `unmeasured`, it calls
    `DISPATCH["burn-down-audit"](detectors.ROOT)` itself, outside any catch, and prints those findings, so a raise
    is a traceback and a `degrade_on_exception` WARN a finding with `exception`, each a crash the guard reads with
    its own exception line. None of the three lets the node pass on a missing name, so D63's residual risk, a node
    that passes through a fallback (Story 78.1's bullet), is not on its path either.
- Rule 6's window runs from the merge-base with `origin/main` to the row's last fix commit, the last commit in the
  report's `fix_commits` (`merge-base..<last fix commit>^`; the sixth look's Medium; ruling D68 on the eighth look at `2629c7dd22`, M1: so a commit
  between the code fix and a test-only follow-up sits in the window, never in none), less every row's fix-writing
  commits, so Stories 78.1's and 78.2's fix commits are left out. The
  row's `location:` is `sources/`, and the fix commit's judged hunks also touch `models.py` (the member) and
  `scripts/detectors.py` (the pair), files rule 6 also judges once it judges every `.py` file the fix commit's judged
  hunks touch (the fifth look's G4). So the window also holds Story 78.1's preparatory commit (`sources/chain.py`,
  `sources/hunk_survival.py`) and Story 78.2's, if there is one (`sources/hunk_survival.py`). Their pure adds are
  used by their own rows' fix commits, not by this story's, so they read `not-judged` as those rows' preparation
  (`prepares`), never `unpinned`. Beyond those, this story's preparatory commit is the only commit that touches
  `sources/`, `models.py` or `scripts/detectors.py` before the row's last fix commit. Marshal Story 136.1 edits
  `sources/marshal.py`, inside this row's `location:`, so this story's independent review and its follow-ups land
  before 136.1's first commit (ruling D66; the seventh look at `a68f8a10f1`, J1): a 136.1 commit in the window would
  be judged as this row's preparatory commit, a refactor that reads `unpinned`. A refactor there is pinned in the fix
  commit or left out of the PR, since a refactor in a judged preparatory commit reads `unpinned`.
- **A review follow-up joins the fix (ruling D64; the sixth look's H2).** A follow-up commit that changes this row's
  code re-cites the row in that same commit: a new `resolution:` line dated that day, reading `fixed:`, that names a
  backticked node for each judged hunk of the row's fix, since `prove-row` runs only the nodes the row's newest line
  names (steward Story 157.1's rule 5). `prove-row` then takes the follow-up as the last fix commit and judges the
  earlier fix commit with it as one fix, never as a preparatory commit (steward Story 157.1's rule 3): the judged
  hunks are the union's net change, each reverted alone at the follow-up's tree and reported with the follow-up as its
  `commit`. A follow-up that does not re-cite the row is judged by no proof; every code change of the row re-cites
  it. The union must reverse-apply at the follow-up's tree, or `prove-row` exits 2; no other Story touches this
  row's files before the follow-up.
- **The review comes before 136.1 (ruling D66; the seventh look at `a68f8a10f1`, J1).** The independent review once
  ran after every Story, so a follow-up of this story would land after marshal Story 136.1 and put 136.1's
  `sources/marshal.py` commit in the row's window, reading `unpinned`. So this story's independent review, and every
  follow-up it brings, land before 136.1's first commit. D66's fallback, a late follow-up that re-cites the latest row
  whose fix touched its lines, cannot serve here: 136.1 closes no row, so that row is this one and 136.1's commit
  would still sit in its window. The order holds.
- Register the source, in the fix commit, everywhere Story 77.2 registered `hunk-survival`:
  - `tests/unit/test_models.py`, `tests/unit/test_sources_dispatch.py`, `tests/unit/test_sources_registry.py` and
    `tests/meta/test_source_independence.py`;
  - `test_sources_unmeasured.py`'s `DETECTORS_CI_NAMES` and `BORN_UNEVALUABLE_NAMES`;
  - `tests/scripts/test_detectors_doctor_sources.py`.
- Add the blocking step after the hunk-survival step in `.github/workflows/detectors.yml`, and extend the header's (3)
  paragraph (`:38-45`) to name the third source. The new step sits between the hunk-survival step's `run:` (`:320`)
  and the comment of steward Story 157.3's receipt step (`:322`), so the order ruling D68 sets for 157.3 and Story
  78.2 (the eighth look's M2) holds for this story too: whichever of 157.3 and this story lands its first
  `detectors.yml` commit first, its independent review and its follow-ups land before the other's first
  `detectors.yml` commit, since `prove-row` reverts a row's `.yml` hunks with their context lines.
  - In steward's `tests/meta/test_detectors_blocking_steps.py`, add the command to `_BLOCKING` (`:26-29`), and widen
    the order test (`:63-67`): its expected list at `:67` is today the literal `[after + 1, after + 2]`, so it becomes
    one index per `_BLOCKING` entry (`[after + 1, after + 2, after + 3]`), and the three steps sit right after
    `ledger-regression`. The module docstring's "Ruling D1 adds two of them" names the third.
  - In `tests/scripts/test_detectors_blocking_steps.py`, add a case,
    `test_detectors_blocking_burn_down_audit_step_reds_an_empty_audit`: a `git init` fixture tree holding one tracked,
    `done` burn-down spec with an empty Audit table. The step's own command, run with `--json`, exits 2, and its JSON
    holds a finding with `check == "burn-down-audit"` and `status == "fail"` whose message or evidence names the
    fixture spec's path and "no complete row". A name match alone is not enough: argparse's "invalid choice" error
    also names the source. Add the source to the green-on-this-branch parametrize (`:92-96`).
- Re-anchor the compiled doctor skill through the SKF tools: the new `Source` member moves the anchors after
  `models.py:409`, and the new import moves `main` in `sources/__main__.py`. The export is 0.1.8, re-anchored: Story
  78.2's 0.1.8 if 78.2 had to re-anchor, else made here. `AGENTS.md`'s SKF block and
  `.claude/skills/.export-manifest.json` follow. **The re-anchor commit lands with this story (ruling D68; the eighth
  look at `2629c7dd22`, M4).** It lands before this story's independent review closes, and so before marshal Story
  136.1's first commit and steward Story 158.6's `AGENTS.md` edit, which lands after 136.1; a review follow-up that
  moves an anchor re-anchors again before the review closes. It touches no `.py` file and nothing under `sources/`,
  so rule 6 does not judge it, but landing it after 136.1 would break D66's order in wording, so D66 holds for it as
  for every commit of this story. The `AGENTS.md` edit also lands before scribe Story 43.3, the first of scribe's
  43.x `AGENTS.md` edits, and so before 43.1's cut (the PR's one `AGENTS.md` hand order: 157.3, 157.4, 158.1, 158.2
  and 158.6, with doctor's SKF-line edits each landing inside its own Story, before 136.1 and so before 158.6's,
  then 43.3, 43.2, 43.1 and 43.4).
- Re-read and amend, each with `verified:` moved to the day of the change:
  - `docs/how-to/run-a-deferral-burn-down.md`: steps 7 and 8, the "How to tell it worked" table and `sources:`;
  - `docs/how-to/run-and-understand-detectors.md`, line 32: the blocking steps now include `burn-down-audit`;
  - `docs/how-to/pause-ci.md`, line 95: the blocking steps a pause skips include `burn-down-audit`.
- Run `docs-detectors`, `docs-pixi-tasks` and `pyforge steward estate reconcile` after the `pixi.toml` edit.
- Close `DW-doctor-cursor-pilot-2026-11-30-4` in the fix commit, which carries the FAIL rules and the row's nodes, with
  a `fixed:` line that Story 78.1's rules pass and that names a backticked test node for each judged hunk of that
  commit (ruling D41), the detectors-row node among them. Keep the fix commit to hunks a named node fails, and to pure
  adds that read `name-error` and are covered; a helper goes to the preparatory commit, the member and every
  registration to the fix commit, and a refactor is pinned or left out (ruling D58).
- Run both doctor suites before each commit, and read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never judge whether the audit ran in a fresh session. No file records that mechanically; the table's presence is the
  checkable part.
- Never judge a spec whose frontmatter reads and names the page only in `surface:`, or that names it only in its body.
  The one exception is the fail-closed case above: a spec whose frontmatter cannot be read FAILs when its text names
  the page anywhere.
- Never extend `story-status`: it reads Tier-3 feeds that no CI checkout has.
- Never write to a story spec, and never import a station package.
- Never list `docs/how-to/run-a-deferral-burn-down.md` in this spec's `context:`. That would make it a burn-down story
  under its own check.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

</intent-contract>

## Acceptance Criteria

**Given** a burn-down story can reach `done` with an empty `## Audit` section, `story-status` reads only gitignored
Tier-3 feeds (so it judges nothing in CI), and no source reads a story spec's Audit
**When** a new Doctor source `burn-down-audit` reads every tracked story spec, treats a spec whose `context:` lists
`docs/how-to/run-a-deferral-burn-down.md` as a burn-down story, and fails one that reads `done` without an Audit table
holding a complete row, and a blocking Detectors step in ruling D1's shape re-runs it
**Then** the fixture cases each reach their verdict, the step's own command exits 2 on a fixture tree holding such a
spec, and today's tree passes (warden Story 38.1, the one burn-down story, has 13 complete rows)
**And** the source is registered, dispatched, in the report schema, in `detectors-ci` as `burn-down-audit-check` and in
the contract, the how-to says what the check holds, the row is proved hunk by hunk (no hunk `unpinned`; the
preparatory commit's hunk `prepared`, a pure add that the fix commit's `pinned` hunks use; every `name-error` hunk,
the `Source` member, the import and `gather`, covered by the `pinned` `DISPATCH` hunk), and the doctor and steward
suites exit 0

- **AC1: the fixture cases fail before and pass after, and the detectors-row node passes.** Expected: exit 0 for each
  (and exit 2 at collection before the source exists, recorded for the first).

  ```bash
  pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_burn_down_audit.py -q
  pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_burn_down_audit_detectors_row.py -q
  ```

- **AC2: today's tree passes, and the one burn-down story is judged, in this environment and in CI's.** Expected: exit 0
  for each. The source exits 0, with no FAIL and an OK finding that counts at least one `done` burn-down story judged.
  The second command runs in the Detectors workflow's locked `detectors` environment.

  ```bash
  pixi run --frozen -e pyforge-guild python -c "import json,subprocess,sys; p=subprocess.run([sys.executable,'-m','pyforge.doctor.sources','burn-down-audit','--json'],capture_output=True,text=True); f=json.loads(p.stdout or 'null'); ok=p.returncode==0 and isinstance(f,list) and not any(x['status']=='fail' for x in f) and any(x['status']=='ok' and x['evidence'].get('judged',0)>=1 for x in f); sys.exit(0 if ok else 1)"
  pixi run --frozen -e detectors python -c "import json,subprocess,sys; p=subprocess.run([sys.executable,'-m','pyforge.doctor.sources','burn-down-audit','--json'],capture_output=True,text=True); f=json.loads(p.stdout or 'null'); ok=p.returncode==0 and isinstance(f,list) and not any(x['status']=='fail' for x in f) and any(x['status']=='ok' and x['evidence'].get('judged',0)>=1 for x in f); sys.exit(0 if ok else 1)"
  ```

- **AC3: the task runs on this branch.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild burn-down-audit-check
  ```

- **AC4: the blocking step reds an empty audit by its check, and is green here.** Expected: exit 0 for each. The first
  command runs the named case (its JSON holds a `burn-down-audit` FAIL naming the fixture spec and "no complete row");
  the last is the CI lane's own task.

  ```bash
  pixi run --frozen -e pyforge-guild python -m pytest "tests/scripts/test_detectors_blocking_steps.py::test_detectors_blocking_burn_down_audit_step_reds_an_empty_audit" -q
  pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_detectors_blocking_steps.py -q
  pixi run --frozen -e pyforge-guild scripts-lib-test
  ```

- **AC5: steward's pin of the blocking steps holds.** Expected: exit 0 for each.

  ```bash
  pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_detectors_blocking_steps.py -q
  pixi run --frozen -e pyforge-steward pyforge-steward-live-test
  ```

- **AC6: the detectors registry carries it, and nothing is skipped.** Expected: exit 0 from each command. It runs under
  `pyforge-doctor`, where the Detectors job runs it (`pyforge-doctor-aggregate-scripts-test`). The second command reads
  the JUnit report and exits 1 on any skipped test, so no skip is judged by eye (third look at `61b3b08a40`; steward
  Story 157.1's AC1 reads its skips the same way).

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-78-3-ac6.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-doctor python -m pytest tests/scripts/test_detectors_doctor_sources.py -q -rs --junitxml="$J"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

- **AC7: the codes are in the contract.** Expected: exit 0.

  ```bash
  python3 -c "import sys; t=open('_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md').read(); sys.exit(0 if all(c in t for c in ('burn-down-audit-check','burn-down-audit-unevaluable','sources/burn_down_audit.py')) else 1)"
  ```

- **AC8: the how-to says what the check holds, and the docs are current.** Expected: exit 0 for each.

  ```bash
  python3 -c "import sys; t=open('docs/how-to/run-a-deferral-burn-down.md').read(); sys.exit(0 if all(n in t for n in ('burn-down-audit','## Audit','context:')) else 1)"
  pixi run --frozen -e pyforge-guild docs-currency-check
  ```

- **AC9: the row is proved, hunk by hunk, by its JSON.** Expected: exit 0 (rulings D35, D41, D45, D49, D54, D55,
  D58, D63 and D64; the full preflight's `prove-rows --per-hunk` lane judges it the same way). The window's other
  preparation, Stories 78.1's and 78.2's, reads `not-judged` (`prepares`, the Boundaries), which the check neither
  needs nor counts against the row; a covered `name-error` hunk may have some nodes passing (D63); and with a review
  follow-up the row's hunks are its fix's net change, each reported with the last fix commit as its `commit` (D64).
  No marshal Story 136.1 commit is in the window, since this story's review and follow-ups land first (D66). The command runs `prove-row
  --per-hunk --json` and asserts its report: exit 0 with `exit_code` 0 (the whole-commit proof holds), at least one
  hunk `pinned`, the preparatory commit judged (at least one hunk `prepared`), no hunk `unpinned` (a registration in
  the preparatory commit would read so, D58), and every `name-error` or `prepared` hunk covered directly, a hunk of its
  `used_by` reading `pinned` (D55, never through another `name-error` hunk). A hunk may read `pinned` by a node's crash
  on anything but a missing name, as the `REGISTRY` row does on `scope_for`'s `ValueError` (D54); each result's
  `crash` says so, and the AC does not forbid it.

  ```bash
  pixi run --frozen -e pyforge-guild python -c "import json,subprocess,sys; p=subprocess.run(['pyforge','steward','preflight','prove-row','DW-doctor-cursor-pilot-2026-11-30-4','--station','doctor','--per-hunk','--json'],capture_output=True,text=True); r=json.loads(p.stdout or 'null') or {}; h=r.get('hunks',[]); v=[x['verdict'] for x in h]; k=lambda x:(x.get('commit'),x.get('file'),x.get('header')); pin={k(x) for x in h if x['verdict']=='pinned'}; bad=[k(x) for x in h if (x.get('why')=='name-error' or x['verdict']=='prepared') and not any(k(u) in pin for u in x.get('used_by',[]))]; print('uncovered:',bad); ok=p.returncode==0 and r.get('exit_code')==0 and 'pinned' in v and 'prepared' in v and 'unpinned' not in v and not bad; sys.exit(0 if ok else 1)"
  ```

- **AC10: doctor's package suite passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-doctor pyforge-doctor-test
  ```

- **AC11: doctor's coverage floor holds.** Expected: exit 0, after AC10 (which writes the coverage file it judges).

  ```bash
  pixi run --frozen -e pyforge-doctor pyforge-doctor-coverage-gate
  ```

- **AC12: doctor's live-tree suite passes, the re-anchored skill included.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test
  ```

- **AC13: lint and types pass.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild lint-types
  ```

## Binding

- Capabilities: spec-pyforge-doctor DOCTOR-CAP-103 (minted 2026-11-30; FR-36 registered with it); DOCTOR-CAP-93 (realized); no AD
  moves.
- Row: `DW-doctor-cursor-pilot-2026-11-30-4` (doctor's `deferred-work-ledger.md`), from warden Story 38.1's § Audit,
  finding D4.
- Deferred: `DW-doctor-78-3`, the step's fail-open on an empty or unreadable file list or a gather that raises (this
  spec's `deferred:`).
- Dream: `docs/dreams/pyforge-doctor.md`, the 2026-11-30 entry on the Cursor pilot's audit.
- Rulings: D30 ("One PR for all"), as amended by D37 ("Land without them"), and D31 of 2026-11-30; D35 ("Block": the
  per-hunk lane of the full preflight) and D41 (per-hunk judges `.py` hunks with an AST change only, and lists the
  rest) of 2026-11-30; D45 (a hunk is `name-error` only when it purely adds top-level defs and the error names one;
  doctor's row nodes run as subprocesses; each `--per-hunk` AC asserts the JSON) and D47 (the re-review's other
  fixes) of 2026-11-30; D49 of 2026-11-30 (a node that crashes through the entry point is `unjudged`; each node first
  asserts "no crash" with the message `crash: <exception line>`); D54 of 2026-11-30 (only a crash on a missing name
  the revert removes is `unjudged`; any other crash, a `degrade_on_exception` WARN on any other exception included,
  fails the node, so the hunk is pinned); D55 of 2026-11-30 (a `name-error` hunk passes only when a `pinned` hunk uses
  the name); D58 of 2026-11-30 (`prove-row` judges the preparatory commits: pure adds only, each covered by a `pinned`
  hunk of the fix commit; the `REGISTRY` row, the `DISPATCH` entry, the `Source` member's uses and the task
  registration in the fix commit); D62 of 2026-11-30 (the render of `spec-pyforge-steward:STEWRD-CAP-186`, whose rule 5
  reads `name-error` over D58's pure-add set, which this story's member, import and `gather` hunks rely on); D63 of
  2026-11-30 (amends D45: a pure-add hunk that at least one node is unjudged on, while every other node passes, reads
  `name-error` and D55's coverage decides; every node passing reads `unpinned`; a hunk that is not a pure add keeps
  D45); D64 of 2026-11-30 (a row's own earlier fix-writing commits leave rule 6's window and are judged with the last
  one as one fix, each hunk of their net change reverted alone at the last fix commit's tree); D65 of 2026-11-30 (the render of
  `spec-pyforge-steward:STEWRD-CAP-186` that carries D63 and D64); D66 of 2026-11-30 (each row-fixing Story's independent
  review, and its follow-ups, land before any dependent Story's first commit: this story's before marshal Story
  136.1's); D68 of 2026-11-30 (the chain approved for implementation on the eighth look's M1-M4: rule 6's window ends
  at the row's last fix commit, M1; the SKF re-anchor commit lands with this story, before 136.1, M4; and M2's
  `detectors.yml` order, applied to this story's step); D1 of 2026-11-29 (the blocking step's shape); D14 of
  2026-11-29 (the how-to's run shape, whose step 7 this check holds).
  All are recorded in section 1 of the Tier-3 gap analysis
  `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`.
- Co-governor: spec-pyforge-steward, for steward's `tests/meta/test_detectors_blocking_steps.py` only (memlog line,
  scoped stamp; no CAP text change). The workflow step and `tests/scripts/test_detectors_blocking_steps.py` are in no
  Spec's surface and stay ungoverned in this story; the three how-to pages are spec-pyforge-doctor's surface.
- Epic: Epic 78. Ledger key: `78-3-a-burn-down-story-cannot-read-done-with-an-empty-audit`.
- Capability ledger: `pyforge-doctor:DOCTOR-CAP-103` has its row in `docs/foundry/capability-ledger.yaml`, mode `B-only`
  (rule 7: never built; this story carries it), added in the planning commit with the CAP.
- Landing: branch `harness-parity-phase3`, in the Phase 3 PR (D30 as amended by D37: the PR lands its ready Stories,
  and the blocked 158.3, 158.4, 158.5 and 136.3 land later in their own PRs); last of Epic 78. The preparatory commit
  comes first, then the fix commit; `prove-row` judges both (D58), and a review follow-up re-cites the row and joins
  the fix (D64). Marshal Story 136.1, which edits `sources/marshal.py` inside this row's `location:`, lands after this
  story's independent review and its follow-ups (D66; Boundaries). The SKF re-anchor commit, with its `AGENTS.md`
  SKF-line edit, lands with this story, before its review closes, so before 136.1 and steward 158.6's `AGENTS.md`
  edit (D68, M4), and before scribe Story 43.3, and so before 43.1's cut. This story's first `detectors.yml` commit
  and steward Story 157.3's keep D68's M2 order (Boundaries). AC9 waits for steward's
  `--per-hunk` on the branch, and the story reads `done` only after AC9 passes.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a
  scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the Phase 3 planning commit of branch `harness-parity-phase3` from the station Dream's entry of
  that date and the rulings it names. Status `draft`; the ledger key reads `backlog`. Nothing is implemented.
  Today's tree, read-only at `61a9c63eeb`: 2099 tracked story specs; four name the how-to; one (warden 38.1) lists it in
  `context:` and passes with 13 complete Audit rows; no spec fails.
- 2026-11-30: the Fable planning review of `5018d3cb6f` (B3 and the doctor section) and rulings D37 and D41. The
  blocking-step case asserts the `burn-down-audit` FAIL by check, status, spec path and reason, under `--json` (AC4,
  named node). The step's fail-open on an empty or unreadable file list is this spec's `deferred:` entry, since closing
  it would amend DOCTOR-CAP-103 and AD-15. The unreadable-frontmatter rule and the `Never` line now agree (a spec whose
  frontmatter cannot be read FAILs when its text names the page anywhere). AC2 also runs in the `detectors`
  environment; AC11 runs the coverage floor; the row names a node per judged hunk and is proved `--per-hunk` (AC9).
  The re-anchor takes Story 78.2's 0.1.8 if it made one. The spec count is re-counted as 2098, and the
  capability-ledger mode is corrected to the row's own `B-only`.
- 2026-11-30: the re-review of `ee376d331d` (R2, M18 and the 78.x Lows) and rulings D45 and D47. The row's nodes run
  the source as a subprocess, so a reverted new module or `Source` member fails an assertion, not an import (D45).
  AC9 asserts the `--per-hunk --json` report: `pinned` present, `unpinned` absent, no `name-error` on the four source
  files. The gather is wrapped in `degrade_on_exception`, and `DW-doctor-78-3` (this spec's `deferred:` and the
  ledger row, its intake fingerprint re-computed) names that raised-gather WARN as the second fail-open path (M18).
  Steward's order test at `:67` is widened to one index per blocking step. The `AGENTS.md` hand order is stated once,
  as the PR's one list. DOCTOR-CAP-103's body clause is read, in a memlog note, as a spec whose frontmatter reads. Every
  `pixi run` carries `--frozen`. Still `draft`.
- 2026-11-30: the third look at `61b3b08a40` (T2 and the 78.x Lows) and ruling D49. The old text said a subprocess
  node fails a reverted new module, `Source` member or dispatch entry by an assertion. In fact the child crashes, and
  the old text kept the traceback out of the node's message. Now each node first asserts that its child did not crash,
  with the fixed message `crash: <exception line>`, by Story 78.1's guard, and `prove-row`'s rule 4 reads a crash on a
  missing name as `unjudged`. So
  the module's non-failing part and its whole registration land in a preparatory commit, the `scripts/detectors.py`
  pair included, which no source node reaches. The fix commit holds the hunks that FAIL a spec. AC9 now asserts no
  `name-error` and no `unjudged` result on any hunk, and AC1 gains the guard's two cases. AC6 reads its skips from the
  JUnit report, not by eye. "The node's error" now reads "every node is unjudged on a missing name that is one of
  them", as in steward Story 157.1. No CAP text moves. Still `draft`.
- 2026-11-30: the fourth look at `af667ccc03` (F4, the 78.x Mediums and Lows) and rulings D54, D55 and D58. The old
  preparatory commit held the module's live part and every registration, so the source ran before any hunk was
  proved. D58 judges the preparatory commit (pure adds that a `pinned` fix-commit hunk uses, read `prepared`) and puts
  registrations and wiring in the fix commit. The suites pin `Source` to `REGISTRY` and `DISPATCH`, so the member
  moves with them. The preparatory commit now holds only the new module's helpers, which never name the member. The
  fix commit holds the member, the `REGISTRY` row, the import and `DISPATCH` entry, the module's `gather` with the
  `degrade_on_exception` call-site list, the schema enum, the `scripts/detectors.py` pair, the task and the FAIL
  hunks. A new live-tree node runs `detectors-ci`'s own path (`_run_doctor_sources`) in a child, so the `REGISTRY` row
  and the pair are pinned. The member, the import and `gather` read `name-error`, covered by the `DISPATCH` hunk.
  AC9 asserts a `prepared` hunk and every `name-error` or `prepared` hunk covered directly (D55), and drops "no node
  crashed", since a crash on anything but a missing name pins (D54). The guard is Story 78.1's one helper, and the
  guard's own cases leave AC1. No CAP text moves. Still `draft`.
- 2026-11-30: the fifth look at `5719903647` (G3, G4, the 78.x Mediums and the Low on `scripts/detectors.py:412`) and
  ruling D62. The member, import and `gather` hunks' `name-error` rests on D62, which makes rule 5's set D58's
  pure-add set (G3). The window also keeps `models.py` and `scripts/detectors.py` free of other commits, since the fix
  commit's judged hunks touch them (G4), and marshal Story 136.1, which edits `sources/marshal.py` inside the row's
  `location:`, lands after this story's fix commit. The preparatory module holds no decorator and no call on a
  right-hand side, its patterns raw strings (the Medium on pure adds that carry behaviour). The detectors-row node's
  child imports `_run_doctor_sources`'s names outside its catch-alls (`scripts/detectors.py:412`, `:439`, `:471`)
  and calls the source itself when its row reads `unknown` or `unmeasured`, so a crash there is read as one. No CAP
  text moves. Still `draft`.
- 2026-11-30: the sixth look at `8c4eb8103d` (Q, H2 and the Medium on stale rule-6 wording) and rulings D63 to D65.
  The Intent and the guard's bullet read D45 as D63 amends it: a pure-add hunk that at least one node is unjudged on,
  the rest passing, reads `name-error` and D55 decides; every node passing reads `unpinned`; a hunk that is not a pure
  add keeps D45. The member, import and `gather` hunks still crash every child, so they read `name-error` as before.
  The detectors-row bullet notes that none of `_run_doctor_sources`'s catch-alls lets a node pass on a missing name
  (D63's residual risk). Rule 6's window is named from the merge-base, never the previous closure: it also holds
  Stories 78.1's and 78.2's preparatory commits, read as those rows' preparation (`prepares`), and leaves their fix
  commits out. A new bullet says a review follow-up re-cites the row and joins the fix (D64), and marshal Story 136.1
  now waits for this row's last fix commit, a follow-up's included. AC9 names D63 and D64 and says what the window
  holds; its command is unchanged and still passes. No CAP text moves. Still `draft`.
- 2026-11-30: the seventh look at `a68f8a10f1` (J1) and ruling D66. The independent review ran once, after every
  Story, so a review follow-up of this story would land after marshal Story 136.1 and put 136.1's `sources/marshal.py`
  commit in the row's window, where it reads `unpinned` (row -4). Under D66 this story's independent review and its
  follow-ups land before 136.1's first commit. A new Boundaries bullet says so, and that D66's re-cite fallback cannot
  serve here, since 136.1 closes no row; the window bullet, AC9's prose, the Rulings and the Landing follow. AC9's
  command is unchanged. No CAP text moves. Still `draft`.
- 2026-11-30: the eighth look at `2629c7dd22` (M1, M4) and ruling D68. Rule 6's window now ends at the row's last fix
  commit, the last commit in `fix_commits`, as steward Story 157.1 and `spec-pyforge-steward:STEWRD-CAP-186` say (M1). The SKF re-anchor commit
  lands with this story, before its independent review closes, so before marshal Story 136.1 and steward 158.6's
  `AGENTS.md` edit, keeping D66's order uniform (M4); the hand-order list says doctor's SKF-line edits land inside
  their own Stories. The new blocking step sits beside steward Story 157.3's receipt step, so M2's `detectors.yml`
  order (157.3 and Story 78.2) is applied to this story too. No AC or doctor CAP text moves. Still `draft`.
- 2026-12-02: built on the doctor lane of the Phase 3 PR (operator ruling D70), after Story 78.2's independent review
  and its follow-ups landed (`78be993529`; ruling D66). Red first: `tests/unit/test_sources_burn_down_audit.py`, run
  before the source existed, exited 2 at collection (`ImportError: cannot import name 'burn_down_audit'`). The
  preparatory commit adds `sources/burn_down_audit.py` as one new file of imports, literal constants and undecorated
  module-level defs (no `from __future__` import, no `re.compile`; the patterns are raw strings handed to `re`), with
  the in-process cases; the subject read reuses `frontmatter_duplicate_keys._iter_tracked_story_specs` (its pattern,
  never a copy). Deviation, recorded: the spec says the preparatory commit passes both doctor suites alone, but two
  meta-tests that pin registration red there and only there: `tests/meta/test_source_independence.py::test_every_real_sources_file_is_mapped_by_at_least_one_source`
  (a `sources/` file needs a `SOURCE_MODULE` entry, keyed by the `Source` member) and the live
  `tests/meta/test_public_contract.py::test_check_codes_match_the_contract` (the module's check codes need contract
  rows, whose Sources row needs the member). The spec keeps the member in the fix commit (D58), so the fix commit
  turns both green; every other test of both suites passes at the preparatory commit. Status `in-progress`.
- 2026-12-02: the fix commit follows the preparatory commit `b792fb6ebe`. It adds the `Source.BURN_DOWN_AUDIT` member,
  the `REGISTRY` row (and the `degrade_on_exception` docstring's call-site list), the `burn_down_audit` import and
  `DISPATCH` entry, the module's `gather` (its own hunk, apart from the FAIL hunks), the two FAIL hunks of the inner
  gather (a `done` burn-down spec with no complete Audit row; an unreadable frontmatter whose text names the page), the
  report-schema enum, the `scripts/detectors.py` pair, the `burn-down-audit-check` task, the registrations Story 77.2
  made for `hunk-survival` (`test_models.py`, `test_sources_dispatch.py`, `test_sources_registry.py`,
  `test_source_independence.py`, `test_sources_unmeasured.py`'s two lists, `tests/scripts/test_detectors_doctor_sources.py`),
  the contract rows, the blocking step after the hunk-survival step with the header's (3) paragraph naming it, steward's
  `_BLOCKING` and order test (`[after + 1, after + 2, after + 3]`), the blocking-step case and the green parametrize,
  and the docs (the burn-down how-to's step 7, step 8, "How to tell it worked" table, Tips and `sources:`;
  `run-and-understand-detectors.md` line 32, now five blocking steps; `pause-ci.md` line 95), each `verified:`
  2026-12-02, with `docs/reference/detectors.md` and `docs/how-to/pixi-tasks.md` regenerated. The row nodes: five in
  `test_sources_burn_down_audit.py` (the three FAIL shapes, the passing and not-judged specs, the unevaluable tree) and
  the detectors-row node in the new live-tree module `test_sources_burn_down_audit_detectors_row.py`; both modules join
  `ROW_NODE_MODULES`. `__all__` is left out of the module: in the preparatory commit it would name a `gather` that does
  not exist yet (ruff F822), and added in the fix commit it would be a hunk no node fails. The compiled doctor skill's
  0.1.8 is re-anchored in place (the member moves `models.py`'s anchors after `HUNK_SURVIVAL`; the import and entry
  move `main` in `sources/__main__.py`), so `AGENTS.md`'s SKF line stays `v0.1.8`. On today's tree the source reads
  2129 tracked story specs, one burn-down story (warden Story 38.1) judged `done` and passing (AC2). Two
  registrations the spec did not list, both test-side: steward's `tests/meta/test_station_tests_trigger_map.py`
  declares `tests/unit/doctor_source_child.py` in `doctor_live`'s `ROOT_HANDOFF_INPUTS` (the detectors-row node hands
  the root to `run_source_child`, whose child imports `scripts/detectors.py` there; a co-governor memlog line on
  spec-pyforge-steward), and doctor's `test_package_half_is_the_oracle.py` needs an unmarked module to call
  `burn_down_audit.gather` by attribute, so two in-process cases call it (its counts; a raised inner gather folded
  into one WARN). Neither is a row node. Status `in-review`.
- 2026-12-02: the independent review of `b792fb6ebe` and `71ba0282ec` (fresh context; notes `review-78-3.md`, verdict
  approve with follow-ups). H1 (AC9 exits 1: `sources/__main__.py`'s `burn_down_audit` import hunk reads
  `name-error, uncovered` because steward's `prove_row._uses` never credits a same-module use of a name a hunk binds by
  import) is steward's (spec-pyforge-steward:STEWRD-CAP-186, Story 157.1's rule 5); the coordinator was told, and AC9 re-runs once the fix is on
  the branch. H2: the fix commit made `docs/reference/judgement-vocabulary.md` and
  `docs/explanation/the-detector-framework.md` stale (their sources `scripts/detectors.py` and `sources/__init__.py`
  moved); both re-read, no claim changes, `verified:` 2026-12-02. M1: a table row counts complete only when it fills
  every one of its header's cells (GFM pads a short row with empty cells), and a separator needs the header's width.
  M2: a spec that cannot be read fails closed, one that is not UTF-8 fails when its bytes name the how-to, and a
  byte-order mark or blank lines before the fence no longer hide the frontmatter. L1: the status is read case-folded
  and a `context:` entry without a leading `./` or a `#fragment`. L2's separator-row case: a second separator row is
  not a complete row. L3: the workflow header names three Doctor sources. L4: `scripts/detectors.py`'s docstrings
  drop their stale counts. Red first: the three row nodes the follow-up extends failed on `71ba0282ec`'s module by
  assertion. The follow-up changes the row's code, so it re-cites `DW-doctor-cursor-pilot-2026-11-30-4` with a line
  naming the six nodes (D64). Deferred under D72: the rest of L2 as `DW-doctor-78-3-1` (Markdown code; `N/A` and an
  en dash read as filled) and L5 as `DW-doctor-78-3-2` (the per-hunk AC predicates print `uncovered: []`). Status
  stays `in-review` until AC9 passes.
- 2026-12-02: H1 landed on steward's side (`bfee242ad5`: a module's own import binding counts as a use), merged into
  this lane once from `harness-parity-phase3` (at the coordinator's ask; that lane merge stayed on the lane branch). AC9 now exits 0:
  `prove-row DW-doctor-cursor-pilot-2026-11-30-4 --per-hunk` proves the row at `71ba0282ec` with `fda0b7dbc9`; 8 hunks
  `pinned`, the member, import and `gather` hunks `name-error` covered by the pinned `DISPATCH` hunk, the preparatory
  hunk `prepared`, Story 78.1's preparation `prepares`, no hunk `unpinned`. Both doctor suites and the coverage gate
  pass on the merged tree. Status `in-review`. (Copied from the doctor lane branch's last commit by the coordinator, which never merged it.)
- 2026-12-02: AC9 re-run on `harness-parity-phase3` at `809b1f8c6b`, exit 0. Status `done`: lands in PR #2469
  (operator rulings D75 and D76).

## Criteria from v6 epics.md (Story 78.3)

As an operator reviewing a burn-down,
I want a burn-down story to fail when it reads `done` before its independent audit is written into it,
So that same-session review is held by a check, not only by a rule.

**Type:** feature • **Effort:** M • **Deps:** 78.2 (same PR; cross-station, same PR: AC9 runs `prove-row --per-hunk`, which steward Stories 157.1 and 157.2 land) • **FR/AD:** spec-pyforge-doctor DOCTOR-CAP-103 (minted 2026-11-30; FR-36); DOCTOR-CAP-93 (realized); no AD moves
**Flag:** `flag-exempt: detector-or-gate` (a check that judges; a gated gate is a silent green)
**Surface:** `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/burn_down_audit.py`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/models.py`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__init__.py`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__main__.py`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/data/report-schema.json`, `src/shared/packages/pyforge-doctor/tests/unit/`, `src/shared/packages/pyforge-doctor/tests/meta/`, `.claude/skills/pyforge-doctor/`, `.claude/skills/.export-manifest.json`, `AGENTS.md`, `scripts/detectors.py`, `tests/scripts/test_detectors_doctor_sources.py`, `tests/scripts/test_detectors_blocking_steps.py`, `src/shared/packages/pyforge-steward/tests/meta/test_detectors_blocking_steps.py`, `.github/workflows/detectors.yml`, `pixi.toml`, `environment.yaml`, `docs/reference/detectors.md`, `docs/how-to/pixi-tasks.md`, `docs/how-to/run-a-deferral-burn-down.md`, `docs/how-to/run-and-understand-detectors.md`, `docs/how-to/pause-ci.md`, `docs/map.yaml`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/deferred-work-ledger.md`
**Spec:** `planning-artifacts/specs/spec-78-3-a-burn-down-story-cannot-read-done-with-an-empty-audit.md`
**Given** a burn-down story can reach `done` with an empty `## Audit` section, `story-status` reads only gitignored Tier-3 feeds (so it judges nothing in CI), and no source reads a story spec's Audit
**When** a new Doctor source `burn-down-audit` reads every tracked story spec, treats a spec whose `context:` lists `docs/how-to/run-a-deferral-burn-down.md` as a burn-down story, and fails one that reads `done` without an Audit table holding a complete row, and a blocking Detectors step in ruling D1's shape re-runs it
**Then** the fixture cases each reach their verdict, the step's own command exits 2 on a fixture tree holding such a spec, and today's tree passes (warden Story 38.1, the one burn-down story, has 13 complete rows)
**And** the source is registered, dispatched, in the report schema, in `detectors-ci` as `burn-down-audit-check` and in the contract, the how-to says what the check holds, the row is proved hunk by hunk (no hunk `unpinned`; the preparatory commit's hunk `prepared`, a pure add that the fix commit's `pinned` hunks use; every `name-error` hunk, the `Source` member, the import and `gather`, covered by the `pinned` `DISPATCH` hunk), and the doctor and steward suites exit 0
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by doctor Story 84.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `DOCTOR-REQ-36` (FR-36). Restored `DOCTOR-REQ-36` on `archive-v6/epics.md` line 4801: Story 78.3's `FR/AD` line names `FR-36`.
