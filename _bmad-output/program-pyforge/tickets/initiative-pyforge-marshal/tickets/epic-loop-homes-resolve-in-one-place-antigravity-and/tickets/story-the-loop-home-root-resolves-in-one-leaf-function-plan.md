---
title: '136.1: the loop-home root resolves in one leaf function'
type: refactor
ticket: 1
created: '2026-11-30'
status: done
story: 136-1-the-loop-home-root-resolves-in-one-leaf-function
spec: spec-pyforge-core
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'src/shared/packages/pyforge-core/src/pyforge/core/loop_home.py'
  - 'src/shared/packages/pyforge-core/tests/unit/test_loop_home.py'
  - 'src/shared/packages/pyforge-core/README.md'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-pyforge-core/contract.md'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/init.py'
  - 'src/shared/packages/pyforge-marshal/tests/unit/'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/cutover.py'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/estate_realize.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/'
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/marshal.py'
  - 'src/shared/packages/pyforge-doctor/tests/unit/'
  - 'src/shared/packages/django-pyforge/src/django_pyforge/assertion/client.py'
  - 'src/platform/tests/test_marshal_loop_homes_portal.py'
  - 'scripts/bmad_loop_baseline_drift_check.py'
  - 'scripts/fleet_picture.py'
  - 'scripts/fleet_scan.py'
  - 'scripts/index_freshness_check.py'
  - 'scripts/loop_stall_check.py'
  - 'scripts/missing_preserve_check.py'
  - 'scripts/seed_claude_consent.py'
  - 'scripts/worktree_sweep.py'
  - 'tests/scripts/test_loop_home_has_one_resolver.py'
  - 'tests/scripts/test_loop_home_scripts_follow_the_resolver.py'
  - 'tests/scripts/scripts-lib-test.txt'
  - '.claude/skills/pyforge-marshal/*/pyforge-marshal/SKILL.md'
  - '.claude/skills/pyforge-steward/*/pyforge-steward/SKILL.md'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-136-1-the-loop-home-root-resolves-in-one-leaf-function.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-core/contract.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - docs/dreams/pyforge-marshal.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Where bmad-loop homes live is decided in fourteen files, four different ways (measured at `61a9c63eeb`
with an AST scan for a string constant that holds `.bmad-loops` with no whitespace, or that equals
`BMAD_LOOP_HOME_ROOT`; the gap analysis, section 5 item 7, and its research note 03, line 48, found the split):

- **The override, anchored.** Marshal: `cli/init.py:276` (`ENV_LOOP_HOME_ROOT`) and `:362-374` (`_loop_home_root`:
  the variable, `~` expanded, a relative value anchored at the working directory). Its callers import
  `_loop_home_root` or `_home_path` (`cli/watch.py:38`, `cli/adapters.py:139`, `cli/gate.py:219`, `cli/spin.py:353`,
  `cli/checkpoint.py:19`, `cli/land.py:466`, `cli/deploy.py:2054`).
- **The override, not anchored.** Steward: `cutover.py:175-182` (`LOOP_HOME_ROOT_ENV`, `_loop_home_root`: stripped,
  expanded, left relative). `scripts/fleet_scan.py:516` (the variable with a `~/.bmad-loops` default, not expanded).
- **The override only, no home default.** django-pyforge: `assertion/client.py:19` and `:172-185` (the front door
  never scrapes laptop state, guarded by `src/platform/tests/test_supervisor_tables.py:200-238`).
- **No override at all.** Steward `upgrade.py:3037` (`_enumerate_loop_home_relays`) and `:3761`
  (`build_prove_landed_report`), steward `estate_realize.py:475` (`default_loop_homes`), doctor
  `sources/marshal.py:731` (`gather_story_status`), and seven scripts: `bmad_loop_baseline_drift_check.py:84`,
  `fleet_picture.py:57`, `index_freshness_check.py:40`, `loop_stall_check.py:71`, `missing_preserve_check.py:74`,
  `seed_claude_consent.py:82`, `worktree_sweep.py:105` (and its station pattern at `:362`).

So with `BMAD_LOOP_HOME_ROOT` set, `marshal init` provisions homes under the override while steward's relay gate, its
estate realize, doctor's story-status gather and seven runtime scripts look in `~/.bmad-loops` and find nothing.
Steward Story 158.6's loop-homes `init` row needs one answer to report.

Four more sites hold the name where the leaf cannot reach, and stay, pinned:

- `scripts/bmad-loop-worktree:87-93`: a `copied-managed` seed artifact
  (`pyforge-marshal/src/pyforge/marshal/seed/templates/manifest.yaml:188-192`) that runs in adopting repositories
  with no pyforge-core.
- `scripts/fleet-poll-hourly.sh:7`: a shell script.
- `scripts/guild_image_ci.sh:64`: the Guild image's own mount point inside the container (`/root/.bmad-loops`), not a
  host resolution.
- `.claude/hooks/pre-shell.py:1251` (read at `:1480`): steward's session hook. Its loop-home guard is a
  `session_denials` trigger whose text names `~/.bmad-loops/` (`docs/governance/guild-roster.json:531`), so moving it
  is a governance act. This Story pins it. Steward Story 158.6 later moves the guard to this resolver (the planner's
  call of 2026-11-30) and removes the pin in the same change, since the pins only shrink.

**Approach:** A new leaf module, `pyforge.core.loop_home`, stdlib only, mypy strict:

- `ENV_LOOP_HOME_ROOT = "BMAD_LOOP_HOME_ROOT"` and `LOOP_HOME_DIRNAME = ".bmad-loops"`.
- `loop_home_root_override(environ: Mapping[str, str] | None = None) -> Path | None`: the variable from `environ`
  (default `os.environ`), stripped. Empty or unset returns `None`. Otherwise `~` is expanded and a relative value is
  anchored at `Path.cwd()` (marshal's rule, `cli/init.py:366-373`).
- `loop_home_root(environ: Mapping[str, str] | None = None) -> Path`: the override, else
  `Path.home() / LOOP_HOME_DIRNAME`. When neither resolves, `Path.home()`'s `RuntimeError` passes through unchanged,
  as doctor already expects (`sources/marshal.py:728-733`).

Every caller above moves to it in this Story (AD-67):

- Marshal's `_loop_home_root()` returns `loop_home_root()`. `_home_path` is unchanged.
- Steward's `cutover._loop_home_root(home)` returns `home` when given, else `loop_home_root()`.
- Steward's `upgrade.py:3037` and `:3761` use `loops_home`, else `loop_home_root()`.
- Steward's `estate_realize.default_loop_homes` uses `loop_home_root()`.
- Doctor's `gather_story_status` calls `loop_home_root()` inside its existing `RuntimeError` guard.
- django-pyforge's `_loop_home_root` returns `loop_home_root_override()`, so it still never reads a home directory.
- Six scripts bind their root from `loop_home_root()`:
  - `bmad_loop_baseline_drift_check.py`, `fleet_picture.py`, `index_freshness_check.py`, `loop_stall_check.py`,
    `missing_preserve_check.py` and `worktree_sweep.py`;
  - `fleet_scan._discover_loop_homes` too: its first root;
  - a script that does not yet import the leaf puts its source on `sys.path` the way
    `missing_preserve_check.py:66-72` does;
  - `worktree_sweep.station_of` (`:362`) matches under the resolved root, not a `.bmad-loops` pattern.
- `seed_claude_consent.py` keeps the scope of the operator decision of 2026-07-31 (pixi task
  `seed-claude-consent`): it calls `loop_home_root(environ={})`, the default root alone. An override never widens what
  it pre-approves.
- The tests that import the variable's name from marshal or steward import it from the leaf:
  - `pyforge-marshal/tests/unit/conftest.py:22`;
  - `pyforge-marshal/tests/unit/test_init_teardown_preserve.py:15`;
  - `pyforge-steward/tests/unit/test_cutover.py:21`.

A stdlib test in `tests/scripts/` holds that nothing else resolves the root. It runs on every pull request through
the Detectors workflow, which has no path filter (`.github/workflows/detectors.yml:65-69`); the core lane would miss a
change under `scripts/` or `.claude/hooks/`. It uses the same AST rule as the measurement, plus a non-comment
`.bmad-loops` line in a `scripts/*.sh`. A Python file is a `*.py` file, or a file whose first line is a `#!` naming
`python`: the pinned `scripts/bmad-loop-worktree` has no extension and starts `#!/usr/bin/env python3`, so a
`*.py`-only scan would never read it and its pin would be stale on day one (Fable review of `5018d3cb6f`, C12). It is
the one such file under `scripts/` or `.claude/hooks/` that holds the name today (`scripts/bmad-switch` and
`scripts/container-gates` hold neither). Pinned paths each carry a reason, and the pins only shrink (the Story 117.6
pattern). The leaf's `contract.md` and README gain the module. Tests first, shown red.

Ledger key: `136-1-the-loop-home-root-resolves-in-one-leaf-function`. Type / Effort / Deps: refactor / L / — (doctor
Story 78.3's independent review and its follow-ups land before this Story's first commit (ruling D66), since this
Story edits doctor's `sources/marshal.py`, inside the `location:` of 78.3's row; Story 136.2's trust step then reads the loop-home root
through it; steward Story 158.6 then reads the resolver for its loop-homes `init` row; same PR, hand order under
Landing in the Binding). Flag: none (`type: refactor`:
an extraction that retires every copy it replaces; `spec-feature-flag-governance` Q1 flags `feature` only, and a kill
switch would keep two live paths, AD-67).

### Living CAP citations

- spec-pyforge-core:CORE-CAP-15, minted 2026-11-30 (FR-256); spec-pyforge-core:CORE-CAP-12 (the companion contract) and
  spec-pyforge-core:CORE-CAP-1 (the leaf), realized with no text change; AD-66, AD-67 and AD-68 as written; no AD moves.

## Boundaries & Constraints

**Always:**
- Keep the leaf a leaf: stdlib only, no `pyforge.<station>` import, mypy strict clean.
- Keep every answer the same with `BMAD_LOOP_HOME_ROOT` unset: `~/.bmad-loops` for every moved caller, and none for
  django-pyforge. Show it per caller by test.
- Keep each caller's own enumeration: which children of the root count as homes, and what is done in them. Only
  where the root comes from moves.
- Re-point any station skill citation that these edits move, so each station's skill-citation test passes:
  - marshal's skill cites `cli/init.py` at L301, L326, L349, L630, L1057 and L1253
    (`.claude/skills/pyforge-marshal/active/pyforge-marshal/SKILL.md:78`, `:217-218`, `:309`, `:453-458`);
  - steward's skill cites `cutover.py` at L110, L185 and L271
    (`.claude/skills/pyforge-steward/active/pyforge-steward/SKILL.md:147-154`, `:255`, `:449-450`).
  - Git tracks each skill under the version directory `active` names, so the surface lists
    `.claude/skills/pyforge-<station>/*/pyforge-<station>/SKILL.md`, the path marshal's surface gate (`MRS-GATE-007`)
    compares, never the `active` link.
- Run both suites of each station whose `src/` this Story changes before each commit; read every verdict from its
  exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never widen `seed_claude_consent.py`'s scope past `~/.bmad-loops` (the operator decision of 2026-07-31).
- Never give django-pyforge a home-directory default.
- Never edit `.claude/hooks/pre-shell.py`, `docs/governance/guild-roster.json`, `scripts/bmad-loop-worktree` or the
  two shell scripts in this Story. They are pinned.
- Never add an exception class, a kill switch or an environment variable.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** fourteen files at `61a9c63eeb` resolve the loop-home root four different ways, ten of them ignoring
`BMAD_LOOP_HOME_ROOT`, and four more hold the name where the leaf cannot reach
**When** `pyforge.core.loop_home` gains `loop_home_root` and `loop_home_root_override`, the fourteen move to it
(`seed_claude_consent.py` asking for the default root alone, django-pyforge for the override alone), and a stdlib test
in `tests/scripts/` reds any other file that holds the name or the variable outside four reasoned pins
**Then** with the variable set every moved caller reads the override, with it unset every caller answers as before,
and the guard exits 1 naming the file on a new literal and on a stale pin
**And** `contract.md` and the README list the module, and the core, marshal, steward and doctor suites, the scripts
suites, Platform CI's local twin and `lint-types` exit 0

- **AC1 — The resolver's cases pass, from the package alone.** Expected: exit 0, at least nine tests, red first
  (recorded with its exit code, 2 for the missing module):
  1. an absolute override;
  2. a `~` override expanded;
  3. a relative override anchored at the working directory;
  4. an empty value reads as unset;
  5. a whitespace-only value reads as unset;
  6. unset reads `HOME/.bmad-loops`;
  7. `environ={}` ignores the process environment;
  8. `loop_home_root_override` returns `None` when unset;
  9. a `RuntimeError` from `Path.home()` passes through when unset, and the override wins when no home resolves.

  ```bash
  pixi run --frozen -e pyforge-core python -m pytest src/shared/packages/pyforge-core/tests/unit/test_loop_home.py -q
  ```

- **AC2 — One resolver holds the name.** Expected: exit 0. On the tree before the callers move, it exits 1 and names
  the fourteen files; record that in the Spec Change Log. At least three `fires` tests pass on synthetic input:
  - a `.bmad-loops` path in a station `src/` file;
  - `BMAD_LOOP_HOME_ROOT` in a script;
  - a stale pin.

  At least three `scope` tests pass:
  - a docstring or help text with spaces is not flagged;
  - nothing under a `tests/` directory is scanned;
  - an extensionless file whose first line is `#!/usr/bin/env python3` is scanned as Python, and one with a `#!`
    naming another interpreter is not.

  The guard is not in `tests/scripts/scripts-lib-test.txt`, so CI runs it only in the Detectors scripts-suite step,
  `pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test` (`.github/workflows/detectors.yml:124-126`). Run it in
  that environment: pytest's own exit 0, and a JUnit report with at least six tests and no skip, prove it stays
  stdlib-only and really runs there (Fable review of `5018d3cb6f`, B13). Expected: exit 0 from each command, each read
  from its own exit code.

  ```bash
  mkdir -p "$HOME/.cache/pyforge-preflight-tmp"
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_loop_home_has_one_resolver.py -q -rs \
    --junitxml="$HOME/.cache/pyforge-preflight-tmp/136-1-ac2.xml"
  python3 -c "import sys, xml.etree.ElementTree as E; r=E.parse(sys.argv[1]).getroot(); s=r if r.tag=='testsuite' else r.find('testsuite'); sys.exit(0 if int(s.get('tests','0'))>=6 and int(s.get('skipped','0'))==0 and int(s.get('failures','0'))+int(s.get('errors','0'))==0 else 1)" "$HOME/.cache/pyforge-preflight-tmp/136-1-ac2.xml"
  ```

  (The block once ended each command with `; echo "exit=$?"`, so the block itself always exited 0 and the verdict was
  only printed; the third look at `61b3b08a40`, a low finding. Neither command now has a trailing `echo` or a pipe.)

- **AC3 — The contract lists the module, its four public names, `LOOP_HOME_DIRNAME` as an estate-bound constant
  and `BMAD_LOOP_HOME_ROOT` (`read`).** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-core python -m pytest src/shared/packages/pyforge-core/tests/meta/test_public_contract.py -q
  ```

- **AC4 — The core suite passes, both halves.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-core pyforge-core-test
  ```

- **AC5 — Each moved station caller reads the override when set and `~/.bmad-loops` when unset.** These are new tests
  with `loop_home` in their names. They cover marshal's `_loop_home_root`, steward's `running_loop_states`,
  `_enumerate_loop_home_relays`, `build_prove_landed_report` and `default_loop_homes`, and doctor's
  `gather_story_status`. Expected: exit 0 for each.

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/unit -q -k loop_home
  pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit -q -k loop_home
  pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit -q -k loop_home
  ```

- **AC6 — Each moved script follows the resolver.** `tests/scripts/test_loop_home_scripts_follow_the_resolver.py` is
  listed in `tests/scripts/scripts-lib-test.txt` and imports each script fresh. It checks:
  - with the variable set to a temporary directory, each root reads it;
  - `seed_claude_consent.LOOP_ROOT` still reads `HOME/.bmad-loops`;
  - with the variable unset, each root reads `HOME/.bmad-loops`.

  Expected: exit 0 for each command.

  The second command is the Detectors scripts-suite step itself, in CI's environment.

  ```bash
  pixi run --frozen -e pyforge-guild scripts-lib-test
  pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test
  ```

- **AC7 — The touched stations' suites pass.** Expected: exit 0 for each.

  ```bash
  pixi run --frozen -e pyforge-marshal pyforge-marshal-test
  pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test
  pixi run --frozen -e pyforge-steward pyforge-steward-test
  pixi run --frozen -e pyforge-steward pyforge-steward-live-test
  pixi run --frozen -e pyforge-doctor pyforge-doctor-test
  pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test
  ```

- **AC8 — The portal still lists loop homes from the override alone, and never scrapes a home directory.**
  `src/platform/tests/test_marshal_loop_homes_portal.py::test_portal_client_without_declared_root_lists_nothing` leaves
  `HOME` alone today (`:55-60`), so it passes on any machine without `~/.bmad-loops` even if the client fell back to
  the home default. It changes: `HOME` is set to a temporary directory holding a marked home
  (`<tmp>/.bmad-loops/pyforge-x/_bmad/custom/.active-project`, the file's own `_provision`), the variable is unset,
  and the listing is `[]`. Red first against a client that defaults to `loop_home_root()` (recorded), green against
  `loop_home_root_override()`. That test and `test_supervisor_tables.py` run in Platform CI's local twin. Expected:
  exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild platform-ci-local-test
  ```

- **AC9 — Lint and types pass.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild lint-types
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-core:CORE-CAP-15 (minted 2026-11-30; FR-256); spec-pyforge-core:CORE-CAP-1 and
  spec-pyforge-core:CORE-CAP-12 (realized); AD-66, AD-67 and AD-68 as written; no AD moves.
- Dream: `docs/dreams/pyforge-marshal.md`, the 2026-11-30 entry on Phase 3 of the harness parity effort
  (`spec-pyforge-core` is hosted in the marshal project, as Epics 14, 52, 63, 71 and 117 were).
- Rulings: the operator's rulings of 2026-11-29 and 2026-11-30 (D21, D30 as amended by D37, D31, D66: doctor
  78.3's independent review and its follow-ups land before this Story's first commit, and D68: the chain approved for
  implementation on the eighth look's M1-M4, whose M1 ends rule 6's window at the row's last fix commit and whose M4
  lands 78.3's SKF re-anchor commit before this Story), recorded in section 1 of the Tier-3
  gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`.
  Its section 5 item 7 and its section 6 Phase 3 item 20 name this work.
- Epic: Epic 136, minted with this story.
- Ledger key: `136-1-the-loop-home-root-resolves-in-one-leaf-function`.
- Cross-station: steward Story 158.6 reads `pyforge.core.loop_home` for its loop-homes `init` row, moves the session
  hook's loop-home guard (`pre-shell.py:1251`) to the resolver as a governance act, and removes that pin from this
  Story's guard; hand order 136.1, then 158.6.
- Cross-station: doctor Story 78.3's row `DW-doctor-cursor-pilot-2026-11-30-4` has `location:` `sources/`. Under
  ruling D58, `prove-row` judges as a preparatory commit every commit that touches that path in the row's window
  (steward Story 157.1's rule 6, as the sixth look at `8c4eb8103d` reads it):
  - the window runs from the merge-base with `origin/main` to the row's last fix commit, the last commit in the
    report's `fix_commits` (`merge-base..<last fix commit>^`; ruling D68 on the eighth look at `2629c7dd22`, M1: so a
    commit between the code fix and a test-only follow-up sits in the window, never in none), never from a previous
    closure;
  - it excludes every other row's fix commit, and, by ruling D64, the row's own earlier fix commits, whose hunks are
    judged with the last one as the fix;
  - a pure add in it that only another row's fix commit uses reads `not-judged` (`prepares <station>:<DW-id>`, the
    station whose ledger holds that row), never this row's `unpinned`, but only when that row's last fix commit
    descends from the preparatory commit (`git merge-base --is-ancestor <preparatory commit> <that fix commit>`);
    otherwise the pure add stays this row's preparation and reads by this row's rule.

  This Story edits `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/marshal.py`, and its hunks there
  are a refactor, not pure adds. In the window they would read `unpinned` and fail 78.3's AC9. So 78.3's independent
  review and its follow-ups land before this Story's first commit (ruling D66; the seventh look at `a68f8a10f1`, J1:
  the review once ran after every Story, so a follow-up would land after this Story and put its commit in the window). D66's
  fallback, a late follow-up that re-cites the latest row whose fix touched its lines, does not help here: this Story
  closes no row, so that row is 78.3's own and this Story's commit would still sit in its window. The order holds.
- Within marshal: Story 136.2's workspace-trust step reads the loop-home root through `loop_home_root()` to refuse it
  (the re-review of `ee376d331d`, a low finding); hand order 136.1, then 136.2.
- Landing: branch `harness-parity-phase3`, the Phase 3 PR (ruling D30 as amended by D37: it lands its ready Stories,
  and the blocked ones land later in their own PRs); one writer at a time. The full hand order is doctor 78.3 with
  its independent review, its follow-ups and its SKF re-anchor commit (D66, D68), then 136.1, then 136.7 with its independent review and its
  follow-ups (D66), then 136.4, then 136.2. Steward 158.6 also comes after 136.1.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a
  scoped stamp (AGENTS.md pre-PR checklist item 5). That includes `spec-pyforge-core` as co-governor of every station's
  `src/`.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the planning commit of branch `harness-parity-phase3`. It comes from the station Dream's
  entry of that date and the operator's rulings it names. The measurement at `61a9c63eeb` found 24 hits in 18 files:
  14 files move and 4 are pinned; steward Story 158.6 later removes the session hook's pin. Status `draft` until the
  Fable planning review (ruling D30) passes it, then `ready-for-dev` (ruling D31). Nothing is implemented.
- 2026-11-30, after the Fable planning review of `5018d3cb6f` (finding C12): the guard defines a Python file (`*.py`,
  or a `#!` first line naming `python`), so the extensionless pin `scripts/bmad-loop-worktree` is read, with a scope
  test for it; AC8's no-override portal test now sets `HOME` to a directory holding a marked home and expects `[]`,
  and `src/platform/tests/test_marshal_loop_homes_portal.py` joins the surface. B13: AC2 runs the guard in
  `-e pyforge-ci`, the environment CI runs it in, and fails on a skip; AC6 runs CI's scripts-suite step itself. D37:
  landing reads the Phase 3 PR.
  CORE-CAP-15's text already says "a Python file", so no render moves. Nothing is implemented.
- 2026-11-30, after the re-review of the fix commit `ee376d331d` (rulings D46 and D47 of that day): two low findings.
  AC2's skip check read `grep -c SKIPPED … # expected: 0`, which exits 1 when nothing matches; it now reads
  `! grep -q SKIPPED`. Story 136.2 now depends on this Story and reads the loop-home root through `loop_home_root()`.
  CORE-CAP-15 reads `ready`, so ruling D46 tags nothing here. Nothing is implemented.
- 2026-11-30, after the third look at `61b3b08a40` (rulings D49 to D53 of that day; none moves CORE-CAP-15): two low
  findings. AC2 ended each command with `; echo "exit=$?"`, so it only printed its verdict; it now runs pytest with a
  JUnit report and checks the report's test, skip and failure counts by exit code. The surface names the tracked
  skill version directories (`.claude/skills/pyforge-<station>/*/pyforge-<station>/SKILL.md`), not the `active` link,
  which marshal's surface gate cannot match. Every command carries `--frozen`. Nothing is implemented.
- 2026-11-30, after the fifth look at `5719903647`, an order constraint from doctor's fixer (no ruling; D58 decides
  it): this Story edits doctor's `sources/marshal.py`, inside the `location:` (`sources/`) of doctor Story 78.3's row
  `DW-doctor-cursor-pilot-2026-11-30-4`. A commit of this Story in that row's window would be judged as its
  preparatory commit and read `unpinned`. So this Story lands after 78.3's last fix commit, follow-ups included. The
  Deps note and the Binding give the full hand order: 78.3's last fix commit, 136.1, 136.7, 136.2. Steward 158.6 still follows 136.1. No AC, surface
  or CAP text moves. Nothing is implemented.
- 2026-11-30, after the sixth look at `8c4eb8103d` (its Medium "Stale rule-6 wording" and its High H1; fix-now, no
  ruling; D64 of that day): the Binding no longer bounds 78.3's window by "the row's previous closure". Rule 6's
  window runs from the merge-base with `origin/main` to the commit before the row's last fix commit, so this
  Story lands after 78.3's last fix commit, follow-ups included. The full hand order gains Story 136.4, which now
  lands after 136.7's last fix commit: 78.3's last fix commit, 136.1, 136.7, 136.4, 136.2. No AC, surface or CAP text moves.
  Nothing is implemented.
- 2026-11-30, after the seventh look at `a68f8a10f1` (its High J1 and its Low on this Binding; ruling D66 of that
  day): the independent review ran once, after every Story, so a 78.3 review follow-up would land after this Story
  and put this Story's commit in row -4's window. Under D66, 78.3's independent review and its follow-ups land before
  this Story's first commit, and 136.7's before 136.4's; the Deps note and the Binding say so, and note that D66's
  re-cite fallback cannot serve here, since this Story closes no row. The Binding's rule-6 bullet now reads
  `prepares <station>:<DW-id>` and states the descent condition, as steward Story 157.1 reads it. No AC, surface or CAP
  text moves. Nothing is implemented.
- 2026-11-30, after the eighth look at `2629c7dd22` (M1 and M4; ruling D68 of that day, which approves the chain for
  implementation): the Binding's rule-6 bullet ends the window at the row's last fix commit, the last commit in
  `fix_commits`, in the words doctor Stories 78.1 to 78.3 now use, so a commit between a code fix and a test-only
  follow-up is judged. The Landing names 78.3's SKF re-anchor commit among the work that lands before this Story
  (M4). No AC, surface or CAP text moves. Nothing is implemented.
- 2026-12-02, built in the marshal lane (ruling D70) and committed on the lane branch; it lands in the Phase 3b PR
  (ruling D75), after doctor 78.3's review and follow-ups, so status `in-progress` until its merge turn. Nothing of
  its generated output is committed (the lane protocol's merge-train rule 2).
  - Red first, on the tree before the callers moved:
    - AC1: exit 2, `ImportError: cannot import name 'loop_home' from 'pyforge.core'`; then 9 passed.
    - AC2: `test_only_the_resolver_and_the_pins_hold_the_loop_home_root` exit 1, naming the fourteen files:
      `scripts/bmad_loop_baseline_drift_check.py:84`, `scripts/fleet_picture.py:57`, `scripts/fleet_scan.py:516`,
      `scripts/index_freshness_check.py:40`, `scripts/loop_stall_check.py:71`, `scripts/missing_preserve_check.py:74`,
      `scripts/seed_claude_consent.py:82`, `scripts/worktree_sweep.py:105,362`, django-pyforge's
      `assertion/client.py:19`, doctor's `sources/marshal.py:731`, marshal's `cli/init.py:276,365`, steward's
      `cutover.py:175,182`, `estate_realize.py:475` and `upgrade.py:3037,3761`; 8 of the 9 guard tests passed. Then
      9 passed in `-e pyforge-ci`.
    - AC5: steward `test_loop_home_root_follows_the_resolver.py` 3 failed (the relay enumeration, prove-landed and
      `default_loop_homes` with the override set); doctor `test_sources_marshal_story_status_loop_home.py` 1 failed
      (the override case). Marshal's `test_init_loop_home_root.py` passed on the old code too: marshal already read
      and anchored the override, so its three tests pin that behaviour through the leaf.
    - AC6: 7 failed (the six moved roots with the override set, and `worktree_sweep.station_of` under the resolved
      root); `fleet_scan` already read the override.
    - AC8 is not run in the lane (it has no platform environments); the coordinator runs `platform-ci-local-test` at
      the Phase 3b merge, and its red against a client defaulting to `loop_home_root()` is recorded then.
  - Beyond the surface list, each a consequence the suites named:
    - marshal's `contract.md` drops its `BMAD_LOOP_HOME_ROOT` row: marshal no longer reads the variable itself, and
      its contract test reads a row the code lacks as stale; the core contract lists it under `pyforge.core.loop_home`;
    - steward's `oracle-map.md` gains a `spec-pyforge-core:CORE-CAP-15` row for its new test module;
    - doctor's `contract.md` import closure gains `pyforge.core.loop_home` (thirteen core modules);
    - marshal's `tests/unit/test_index_freshness.py` loads the real script under the override, since the line it
      text-replaced is gone;
    - the marshal and steward SKF skills re-point the `cli/init.py` and `cutover.py` lines these edits moved, in
      `SKILL.md` and `provenance-map.json`;
    - two docs pages name the override beside `~/.bmad-loops` (`troubleshoot-bmad-agent-loops.md`,
      `upgrade-bmad-core.md`), and four more are re-verified.
- 2026-12-02, the Phase 3b merge turn: the lane took `harness-parity-phase3b` at `7ae3a8bcb9` in once (merge
  `e515e670e4`; memlogs resolved main-first, no `.py` conflict, no cited line of this Story's files moved by the base)
  and re-ran its suites, so status `in-review`. AC8 (`platform-ci-local-test`) is the coordinator's, at its merge.
- 2026-12-02: AC8 evidenced by the coordinator on `harness-parity-phase3b` (the Phase 3b review's M3). Red first: with `client.py`'s `_loop_home_root` temporarily returning `loop_home_root()` (a scratch mutant, never committed), `pixi run --frozen -e pyforge-guild platform-ci-local-test` exits 1, failing `tests/test_marshal_loop_homes_portal.py::test_portal_client_without_declared_root_lists_nothing` (1 failed, 1625 passed); restored, it exits 0 (ruff clean; 101 and 1626 passed) at `f62008fce0`. Status `done`: lands in the Phase 3b PR (ruling D75).

## Criteria from v6 epics.md (Story 136.1)

As an operator whose loop homes may live under `BMAD_LOOP_HOME_ROOT`,
I want every station, portal and script to read the loop-home root from one leaf function,
So that `marshal init`, steward's gates, doctor's gather and the runtime watchdogs look in the same place, and steward's
`init` can report it.

**Type:** refactor • **Effort:** L • **Deps:** — (doctor Story 78.3's independent review and its follow-ups land before this Story's first commit, ruling D66, since ruling D64 judges a row's fix commits as a union: this Story edits doctor's `sources/marshal.py`, inside the `location:` of 78.3's row `DW-doctor-cursor-pilot-2026-11-30-4`, so under ruling D58 a commit of this Story in that row's window would be judged as its preparatory commit and read `unpinned`; Story 136.2's trust step then reads the loop-home root through it; steward Story 158.6 then reads the resolver for its loop-homes `init` row, moves the session hook's loop-home guard to it and removes that pin; same PR, full hand order 78.3 with its independent review and its follow-ups (D66), 136.1, 136.7 with its independent review and its follow-ups (D66), 136.4, 136.2, with 158.6 after 136.1) • **FR/AD:** spec-pyforge-core:CORE-CAP-15 (minted 2026-11-30); FR-256 registered with it; spec-pyforge-core:CORE-CAP-1 and spec-pyforge-core:CORE-CAP-12 (realized); AD-66, AD-67 and AD-68 as written; no AD moves
**Flag:** none (`type: refactor`: an extraction that retires every copy it replaces; `spec-feature-flag-governance` Q1 flags `feature` only, and a kill switch would keep two live paths, AD-67)
**Surface:** `src/shared/packages/pyforge-core/src/pyforge/core/loop_home.py` (new), `src/shared/packages/pyforge-core/tests/unit/test_loop_home.py` (new), `src/shared/packages/pyforge-core/README.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-core/contract.md`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/init.py`, `src/shared/packages/pyforge-marshal/tests/unit/`, `src/shared/packages/pyforge-steward/src/pyforge/steward/cutover.py`, `src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py`, `src/shared/packages/pyforge-steward/src/pyforge/steward/estate_realize.py`, `src/shared/packages/pyforge-steward/tests/unit/`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/marshal.py`, `src/shared/packages/pyforge-doctor/tests/unit/`, `src/shared/packages/django-pyforge/src/django_pyforge/assertion/client.py`, `src/platform/tests/test_marshal_loop_homes_portal.py`, `scripts/bmad_loop_baseline_drift_check.py`, `scripts/fleet_picture.py`, `scripts/fleet_scan.py`, `scripts/index_freshness_check.py`, `scripts/loop_stall_check.py`, `scripts/missing_preserve_check.py`, `scripts/seed_claude_consent.py`, `scripts/worktree_sweep.py`, `tests/scripts/test_loop_home_has_one_resolver.py` (new), `tests/scripts/test_loop_home_scripts_follow_the_resolver.py` (new), `tests/scripts/scripts-lib-test.txt`, `.claude/skills/pyforge-marshal/*/pyforge-marshal/SKILL.md` (the tracked version directory `active` names), `.claude/skills/pyforge-steward/*/pyforge-steward/SKILL.md` (likewise)
**Spec:** `planning-artifacts/specs/spec-136-1-the-loop-home-root-resolves-in-one-leaf-function.md`
**Given** fourteen files at `61a9c63eeb` resolve the loop-home root four different ways (marshal `cli/init.py:276`
and `:362-374`; steward `cutover.py:175-182`, `upgrade.py:3037` and `:3761`, and `estate_realize.py:475`; doctor
`sources/marshal.py:731`; django-pyforge `assertion/client.py:19` and `:172-185`; eight scripts). Ten of them ignore
`BMAD_LOOP_HOME_ROOT`. Four more hold the name where the leaf cannot reach: the seeded `scripts/bmad-loop-worktree`, two
shell scripts and steward's session hook (`pre-shell.py:1251`, pinned until steward Story 158.6 moves it).
**When** `pyforge.core.loop_home` gains `loop_home_root` (the override, else `~/.bmad-loops`) and
`loop_home_root_override` (the override alone), and the fourteen move to it. `seed_claude_consent.py` asks for the
default root alone. A stdlib test in `tests/scripts/` reds any other file that holds the name or the variable outside
four reasoned pins; it reads a file as Python when it is `*.py` or its first line is a `#!` naming `python`, so the
extensionless pinned `scripts/bmad-loop-worktree` is read.
**Then** with the variable set, every moved caller reads the override. With it unset, every caller answers as before,
and the portal lists nothing even with `HOME` holding a marked home. The guard exits 1 naming the file on a new literal
and on a stale pin, and passes on the moved tree, in CI's `pyforge-ci` environment with no skip.
**And** `contract.md` and the README list the module and the variable. Each station skill's citations that moved are
re-pointed. The core, marshal, steward and doctor suites, `scripts-lib-test`, CI's scripts-suite step
(`pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test`), `platform-ci-local-test` and `lint-types` exit 0.
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `CORE-CAP-1`, `CORE-CAP-12`, `CORE-CAP-15` and `MARSHL-REQ-256` (FR-256). Restored: `CORE-CAP-1` from `archive-v6/epics.md` line 12591 (Story 136.1's `**FR/AD:**` line: `spec-pyforge-core:CAP-1`); `CORE-CAP-12` from `archive-v6/epics.md` line 12591 (Story 136.1's `**FR/AD:**` line: `spec-pyforge-core:CAP-12`); `CORE-CAP-15` from `archive-v6/epics.md` line 12591 (Story 136.1's `**FR/AD:**` line: `spec-pyforge-core:CAP-15`); `MARSHL-REQ-256` from `archive-v6/epics.md` line 12591 (Story 136.1's `**FR/AD:**` line: `FR-256`).
