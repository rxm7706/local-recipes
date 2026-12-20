---
id: SPEC-pyforge-core
spec: pyforge-core
status: ready
updated: "2026-12-07"   # RENDERED 2026-12-07 (the operator's rulings (ah), (ai), (ae) and (bf) of that date, recorded on docs/dreams/pyforge-steward.md; the marshal Dream entry "The operator's answers reach marshal's part of the move" and the memlog entries of that date; rendered by a script that asserts each anchor once, on the operator's approval in the lead session): CAP-16 and CAP-17 (ready, unbuilt; marshal Story 139.1) re-derived in place for the ninth initiative and for a Tier 3 that stays; no capability minted, no surface line moves. Prior "2026-12-06"   # RENDERED 2026-12-06, the move to BMAD v7 (the marshal Dream entry "Marshal runs on the ticket tree" and the memlog decision entry of that date; the operator's rulings (a) and (e) of that date, recorded on docs/dreams/pyforge-steward.md; rendered by a script that asserts each anchor once, on the operator's approval in the lead session): CAP-16 and CAP-17 minted (ready 2026-12-06, marshal Epic 139, Story 139.1) after CAP-15, in the text of the later decision entry of that date (a status read that starts no process, for a caller with the standard library alone); one Constraint and one Assumption added; FR-263 and FR-264 are the marshal PRD's; nothing else re-derived. Prior "2026-12-02"   # RENDERED 2026-12-02 (operator ruling D83, Phase 3b close): CAP-15 moves from ready to shipped 2026-12-02 (marshal Story 136.1 landed; CHAIN-STANDARD § 4); no capability text changes. Earlier   # RENDERED 2026-11-30 (operator ruling D36 of that day; the marshal Dream entry "Phase 3: one loop-home root, two new dispatch profiles, and loop homes that live with tracked files" and the memlog decision entry of that date; operator rulings D30 and D31 of 2026-11-30 and D21 of 2026-11-29): CAP-15 minted (ready 2026-11-30, marshal Epic 136, Story 136.1) after CAP-14; FR-256 is the marshal PRD's; nothing else re-derived. Prior "2026-11-12"   # RE-DERIVED 2026-11-12 (marshal Story 117.8, the cutover-readiness integration; operator ruling (e) of 2026-11-10): CAP-7, CAP-8 and CAP-12..CAP-14 flip from (ready 2026-11-10) to (shipped 2026-11-12). Prior: RE-DERIVED 2026-11-10 (marshal Story 117.5, the cutover-readiness mint; operator rulings of 2026-11-10): every capability carries a dated marker; CAP-12..CAP-14 rendered from the mint's capability entries; CAP-1 and CAP-5..CAP-10 re-derived as built; Q1..Q3 closed; the Non-goals and two Constraints re-worded; owner-dream points at the station Dream; contract.md a companion; the surface: paths unchanged.
owner-dream: docs/dreams/pyforge-marshal.md
surface:
  - src/shared/packages/pyforge-core/**            # the leaf itself
  # DW-FU-20-2 fix (2026-09-07): the prior single-line brace-expansion glob
  # (pyforge-{atlas,doctor,...}/src/**) never matched any real path --
  # chain.py::_glob_to_re has no {a,b,c} expansion support, so the literal
  # brace text could never appear in a scanned path. One real glob per
  # station below, matching each package's actual src/ tree.
  - src/shared/packages/pyforge-atlas/src/**        # read by the sole-ownership scans (CAP-7)
  - src/shared/packages/pyforge-doctor/src/**       # read by the sole-ownership scans (CAP-7)
  - src/shared/packages/pyforge-herald/src/**       # read by the sole-ownership scans (CAP-7)
  - src/shared/packages/pyforge-marshal/src/**      # read by the sole-ownership scans (CAP-7)
  - src/shared/packages/pyforge-mason/src/**        # read by the sole-ownership scans (CAP-7)
  - src/shared/packages/pyforge-scribe/src/**       # read by the sole-ownership scans (CAP-7)
  - src/shared/packages/pyforge-steward/src/**      # read by the sole-ownership scans (CAP-7)
  - src/shared/packages/pyforge-warden/src/**       # read by the sole-ownership scans (CAP-7)
  - pixi.toml                                       # the new workspace member + its per-station dep edges
surface-drift-exclude:
  # 2026-09-12: also governed by the spec(s) named below, which already
  # reconciles each of these files cleanly -- this kernel spec's own
  # memlog does not move for routine story work anymore, so double-
  # claiming them only produced permanent drift-presumed noise here.
  # Coverage is unchanged (still listed under `surface:` above); only
  # this spec's own drift tracking for these specific files is off.
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/publisher_host.py   # also governed by pyforge-marshal/spec-pyforge-marshal
  - src/shared/packages/pyforge-core/src/pyforge/core/client.py   # also governed by pyforge-steward/spec-pyforge-unifying-strategy
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/harness_bmadloop.py   # also governed by pyforge-marshal/spec-pyforge-marshal
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py   # also governed by pyforge-marshal/spec-pyforge-marshal
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/findings.py   # also governed by pyforge-marshal/spec-pyforge-marshal
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/model_cost.py   # also governed by pyforge-marshal/spec-pyforge-marshal
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/tier_routing.py   # also governed by pyforge-marshal/spec-pyforge-marshal
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/verdict.py   # also governed by pyforge-marshal/spec-pyforge-marshal
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py   # also governed by pyforge-steward/spec-pyforge-steward (Story 59.2)
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py   # also governed by pyforge-steward/spec-pyforge-steward (Story 59.2)
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/status_body_consistency.py   # also governed by pyforge-steward/spec-pyforge-steward (Story 59.2)
companions:
  - contract.md   # the leaf's public contract (CAP-12), written by Story 117.4
sources:
  - ../../../../../../archive/docs/dreams/pyforge-core.md
  - ../../research/technical-pyforge-unification-2026-08-08.md   # § 7 duplication census — figures superseded, see Assumptions
open_questions: []
fold-exemption: cross-station-seam
---

> **Canonical contract.** This SPEC is the complete, preservation-validated contract for
> what to build, test and validate. `archive/docs/dreams/pyforge-core.md` carries the
> narrative and the measured census, and `docs/dreams/pyforge-marshal.md` the station's
> later entries for this Spec; the research document in `sources:` is traceability only and
> its § 7 figures are **superseded** by the Dream's own measurement (see § Assumptions).

# SPEC — pyforge-core

## Why

Eight stations share one namespace and no floor. Five primitives are written between
three and twenty times each, and the copies are self-aware: their docstrings say
*"mirrors `state.write`"* and *"identical shape,"* and doctor's `verdict.py` describes
itself as *"a subset of `pyforge.warden`'s frozen `{0, 1, 2, 130}`"* — a dependency
asserted in prose because there is no package in which to express it.

This is not neglect. It is a doctrine that was right about what it protected and silent
about what it didn't: stations are independently conda-installable and deliberately do
not import each other, so every station needing an atomic write wrote one. The doctrine
still holds; what it never said is that a **leaf** — pure stdlib, imported by every
station, importing none — is not the coupling it forbids.

The timing is not incidental. Marshal's Epic 7 stories **7.2** (error taxonomy and exit
codes) and **7.3** (the fs-write primitive and the never-write guard) are in backlog
right now and would mint copy #21 of atomic write and copy #6 of the verdict lattice —
inside the very planning rewrite convened to consolidate. Deciding this after S-7.1 opens
costs two stories of rework; deciding it now costs an epic ordering.

## Capabilities

- **CAP-1 — the leaf exists and is provably a leaf.** (shipped 2026-08-12)
  - **intent:** One package under `src/shared/packages/` that any station may depend on
    and that depends on no station.
  - **success:** `pyforge-core` builds, installs from a clean environment, and imports
    with no static import outside the stdlib and the `pyforge` namespace; its one
    third-party reach is an optional dynamic OpenFeature load in `flags.read_boolean`,
    which falls back to the leaf's own read when OpenFeature is absent; its Python floor
    is 3.14; a meta-test fails the build if any module under it imports from
    `pyforge.<station>` for any of the eight; every station remains independently
    conda-installable with `pyforge-core` as its only new run-dependency.
- **CAP-2 — atomic write has one implementation and twenty fewer copies.** (shipped 2026-08-13)
  - **intent:** The tmp-in-dir + `os.replace` primitive is written once.
  - **success:** One implementation in `pyforge-core`; **all 20 measured copies across the
    6 stations that have them** (herald 6, atlas 5, marshal 5, steward 2, scribe 1,
    warden 1) are removed in the same story that extracts the primitive, not deprecated in
    place; a grep for a second tmp-in-dir + `os.replace` pair outside `pyforge-core`
    returns nothing; the durability semantics each copy relied on are preserved, verified
    per call site rather than assumed uniform.
- **CAP-3 — the verdict lattice is declared once, and narrowing is expressed, not asserted.** (shipped 2026-08-13)
  - **intent:** Exit-code domains stop being redeclared per station, and a station whose
    domain is a subset of another's says so in types.
  - **success:** One lattice in `pyforge-core` with per-station domain restriction; doctor's
    `{0, 2, 130}` is a real, enforced narrowing of warden's `{0, 1, 2, 130}` rather than a
    docstring claim; the five existing declarations (atlas, doctor, herald, marshal, warden)
    are retired; each station's frozen exit contract is unchanged observably — a test asserts
    the same inputs still yield the same process exit codes.
- **CAP-4 — one report envelope, extended rather than rivalled.** (shipped 2026-08-13)
  - **intent:** The `{tool, status, exit_code, findings[]}` shape has one schema.
  - **success:** One envelope schema in `pyforge-core`; warden's 22 KB schema is expressed
    as an extension of it and doctor's 4.5 KB and marshal's `envelope.v1.json` resolve to
    it; existing published report payloads validate unchanged against the composed schema
    (no consumer breakage), proven by validating a captured real report from each station.
- **CAP-5 — one exception root.** (shipped 2026-08-13)
  - **intent:** `except PyforgeError` is a sentence any station's caller can write.
  - **success:** A single base exception in `pyforge-core`; herald's and mason's
    independently invented roots re-parent to it, and the error roots of warden, marshal,
    atlas and scribe gain it as an ancestor, without changing any existing `except`
    clause's behaviour — asserted by test, since re-parenting can silently widen a catch.
    Steward's and doctor's roots and the leaf's own builtin-rooted classes are not
    re-parented: CAP-7 pins them.
- **CAP-6 — the subprocess seam is reconciled, and the reconciliation is honest about Marshal.** (shipped 2026-08-13)
  - **intent:** One sanctioned way to invoke a subprocess, chosen between two real designs
    rather than merged by copy count.
  - **success:** One guard in `pyforge-core` chosen deliberately between doctor's
    `cli_bridge.run_cli_json` and marshal's `ProcessPort`/`process_posix`, with the
    rationale recorded: marshal's `ProcessPort` won (Story 14.4); **Marshal's own 7
    importing modules** — the widest ungated surface in the fleet — route through it;
    doctor, warden and steward are station-level exclusions by that story, steward's
    deliberate raw-`CalledProcessError` propagation a sanctioned opt-out, never silently
    overridden, and herald, mason and scribe are excluded by discovery; CAP-7 pins all six;
    warden's existing single seam (`engines.py`, already annotated *"the sole seam"*) is
    confirmed conforming rather than "fixed."
- **CAP-7 — a second implementation cannot appear unnoticed.** (shipped 2026-11-12) *(amended 2026-11-10)*
  - **intent:** The floor stays a floor.
  - **success:** One sole-ownership meta-test per extracted primitive, following the
    pattern marshal and warden already use; each fails the build when a second
    implementation of that primitive appears anywhere under `src/shared/packages/`. A
    station or package outside a sole-ownership scan is outside by a pinned set of paths
    (exception roots as `path::Class`, subprocess call sites as files), the leaf's own
    source included and `PyforgeError` excluded by name; the pins only shrink, and a new
    entry and a stale pin both fail the core suite.
- **CAP-8 — the floor is enforced where the build happens.** (shipped 2026-11-12) *(minted 2026-09-19; amended 2026-11-10)*
  - **intent:** The conformance suite — the whole `pyforge-core` `tests/` tree, the four
    sole-ownership meta-tests included — runs on every PR that touches the shared surface or
    any `pyforge-*` package (the set the sole-ownership scan covers; narrowed from
    `src/shared/packages/**` 2026-09-19) and inside `pr-preflight`, so a CAP-5/CAP-7 violation
    reds the PR that introduces it instead of accumulating on `main`. The lane runs it in two
    halves (mechanism: spec-pyforge-steward:CAP-175): the package half (CAP-14) and the
    live-tree half, the live half keeping this capability's any-station trigger.
  - **success:** A `core-test` job beside the eight station jobs (same shared-surface
    triggers) runs the suite, whole (`pixi run --frozen -e pyforge-core pyforge-core-test`)
    or as its two halves; `pyforge-core-test` stays the whole suite; the lane-wired
    meta-test accepts one whole-suite job or the two halves and reds a wiring that drops a
    half; `pr-preflight` depends on it; a fixture PR introducing a second `subprocess.run`
    implementation under `src/shared/packages/` reds the lane; the lane is green on `main`
    at the story's merge.
    Evidence for the gap: #1086's retirement of `pyforge-core.yml` was coverage-neutral —
    it and `pyforge-pip-install.yml` run the same enumerated subset, and
    `tests/meta/*_sole_ownership.py` were never wired into any workflow; no workflow
    invokes the `pyforge-core-test` task at all.
- **CAP-9 — the six accumulated violations are cleared.** (shipped 2026-09-19) *(minted 2026-09-19)*
  - **intent:** The six CAP-5/CAP-7 conformance failures on `main` are cleared the way
    CAP-5 and CAP-6 prescribe, so the suite is green before CAP-8's lane is born.
  - **success:** `pixi run --frozen -e pyforge-core pyforge-core-test` → 0 failed (2026-09-19:
    6 failed / 1855 passed — exception root: marshal `adapters/oidc_pkce.py`, `cli/watch.py`,
    warden `tea_advisory.py`; second subprocess implementation: marshal `cli/login.py`,
    `cli/refresh.py`, testing-kit `branch_diff_guard.py`); each re-parent widens no `except`
    clause (the CAP-5 test); marshal's two subprocess sites route through the core guard, and
    the kit's file — outside this Spec's scope (Non-goals) and then a stdlib leaf by Q-26 —
    was cleared as CAP-6's recorded, tested opt-out: a file-level guard exemption pinned to
    the kit's `dependencies == []` (corrected 2026-09-19 at Story 52.1's review). That
    exemption retired on 2026-09-30 (Story 74.1): the kit declares `pyforge-core` and
    `openfeature-sdk`, and `branch_diff_guard.py` is scanned (corrected 2026-11-10). The
    touched stations' own suites stay green.
- **CAP-10 — the station-tests lane picks suites from the remote-tracking ref.** (shipped 2026-09-27) *(minted 2026-09-27)*
  - **intent:** CAP-8's lane (`.github/workflows/pyforge-station-tests.yml`) chooses which suites run
    from `git diff "$BASE"...HEAD`; for a pull request `BASE` names `refs/remotes/origin/${GITHUB_BASE_REF}`,
    never the short `origin/<name>` — its checkout fetches tags, and a pushed tag named `origin/main`
    wins over the remote-tracking ref, empties the selection and runs no suite.
  - **success:** the lane's pull_request `BASE` is the full ref; a scripts-suite test
    (`tests/scripts/test_workflow_diff_bases_name_full_refs.py`) reds any workflow under
    `.github/workflows/` that builds a diff base from a short `origin/${…}`, and fails on the
    pre-fix tree; the push path's sha is unchanged.
- **CAP-11 — the front door names the environment a roster station runs in.** (shipped 2026-10-08) *(minted 2026-09-28)*
  - **intent:** `pyforge.core.dispatch.dispatch_argv` resolves a token as today — an installed station,
    the single-name distribution fallback, then `NOUN_ALIASES` — and only then, when the token is on
    `pyforge.core.roster.STATIONS` but not installed in the running environment, refuses naming it:
    `station 'warden' is not installed in this environment; it runs in -e pyforge-warden` with the
    command `pixi run -e pyforge-warden pyforge warden <noun> <verb>`. The environment name is
    `roster.long_form(station)`; nothing reads `pixi.toml`. A token on no roster keeps today's
    `unknown station …; known: …` message byte-for-byte. The usage listing also names the roster
    stations this environment lacks, each with its environment. Exit codes are unchanged (2).
    (Found 2026-09-28: the Guild environment answers `pyforge warden|atlas|mason` with "unknown
    station"; warden is left out on purpose, atlas is absent, mason arrives with
    `spec-pyforge-steward:CAP-161`.)
  - **success:** with an installed map of doctor, herald, marshal, scribe and steward, `pyforge warden
    --help` refuses naming `-e pyforge-warden` and the `pixi` command and exits 2; atlas and mason name
    their own environments; `pyforge nosuch` keeps the unknown-station message byte-for-byte;
    `pyforge context …` still aliases to marshal; an installed station still dispatches; the usage
    listing names the three missing roster stations; removing the roster check brings back "unknown
    station 'warden'" (mutation); `pyforge-core-test` green.
- **CAP-12 — the leaf's public surface is written down, and the suite reds what it lacks.** (shipped 2026-11-12) *(minted 2026-11-10)*
  - **intent:** A companion `contract.md` beside this Spec names every module of
    `pyforge.core` and the capability that governs it (this Spec's, or another's written
    `spec-<x>:CAP-n` or `fnd:CAP-n`), every public name a station may import, every
    environment variable and feature-flag key the leaf reads, every exit code it defines,
    its console script and entry-point group, and its Python floor, so a second root can
    rebuild the leaf from Dream, memlog and Spec.
  - **success:**
    `pixi run --frozen -e pyforge-core pytest src/shared/packages/pyforge-core/tests/meta/test_public_contract.py -q`
    exits 0; that module (marked `live_tree`) exits 1 naming the item when the source has a
    module, public top-level name, environment variable, flag key, exit code or entry point
    `contract.md` lacks, and when `contract.md` names one the source lacks; both directions
    are proven on synthetic input in the same module.
- **CAP-13 — one function answers the root of record and the forge slug.** (shipped 2026-11-12) *(minted 2026-11-10)*
  - **intent:** `pyforge.core.cutover_root.root_of_record(path=None)` returns the root of
    record (`local-recipes` or `foundry`, read from `pyforge.cutover_root` as the current
    environment renders the tree), that root's forge repository slug, and where the answer
    came from (`flag-tree`, or `default` when no tree is in reach); `forge_slug_for(root)`
    maps a root to its slug with no I/O. The slug table lives in that module alone and
    stations call the function instead of holding a slug (operator ruling 2 of 2026-11-10;
    `fnd:CAP-8` is the flag's own capability).
  - **success:**
    `pixi run --frozen -e pyforge-core pytest src/shared/packages/pyforge-core/tests/unit/test_cutover_root.py -q`
    exits 0 with cases for: a `local-recipes` tree; a `foundry` tree; a per-environment
    overlay; no tree in reach (default root, source `default`); an explicit path that is not
    a file, a malformed tree and an unknown variant (each `CutoverRootError`);
    `forge_slug_for` on both roots and on an unknown root (`CutoverRootError`); the keys of
    `FORGE_SLUGS` equal `CUTOVER_VARIANTS`.
    `git grep -l 'rxm7706/local-recipes\|rxm7706/python-foundry' -- src/shared/packages/pyforge-core/src`
    names `cutover_root.py` alone.
- **CAP-14 — the core suite has a package half a second root runs from the package alone.** (shipped 2026-11-12) *(minted 2026-11-10)*
  - **intent:** Every core test module, and the conftest, that reads the repository outside
    `pyforge-core` carries `pytestmark = pytest.mark.live_tree`; the unmarked rest is the
    package half, the oracle a second root runs with no tree but the package. (How the lane
    runs the halves is CAP-8's.)
  - **success:** From a copy of `src/shared/packages/pyforge-core` alone, with the working
    directory outside the repository,
    `pytest src/shared/packages/pyforge-core/tests -m "not live_tree"` exits 0 and no skip
    reason names a path outside the package; on the repository the two marker selections
    add up to the whole collection; steward's
    trigger-map derivation finds no outside read and no root handoff in an unmarked core
    test module.
- **CAP-15 — the loop-home root resolves in one leaf function.** (shipped 2026-12-02) *(minted 2026-11-30)*
  - **intent:** `pyforge.core.loop_home` answers where bmad-loop homes live.
    `loop_home_root_override(environ=None)` returns the `BMAD_LOOP_HOME_ROOT` value from
    `environ` (default the process environment), stripped, with `~` expanded and a relative
    value anchored at the working directory, or `None` when it is unset or empty.
    `loop_home_root(environ=None)` returns that override, else
    `Path.home() / ".bmad-loops"`, and lets `Path.home()`'s `RuntimeError` through when
    neither resolves. Every station, portal package and runtime script that needs the root
    calls one of the two, and none holds the directory name or the variable name. A caller
    keeps its own rule for which children are homes. A caller scoped by an operator decision
    may ask for the default root alone (`environ={}`). The front door asks for the override
    alone, so it never reads a home directory. Where the leaf cannot reach, the name stays,
    pinned by path: a seeded script that runs in repositories without the leaf, a shell
    script, a container mount point and steward's session hook. The pins only shrink.
  - **success:**
    `pixi run --frozen -e pyforge-core pytest src/shared/packages/pyforge-core/tests/unit/test_loop_home.py -q`
    exits 0, from the package alone. It has cases for an absolute, a `~` and a relative
    override, an empty and a whitespace-only value, the unset default, `environ={}`, and a
    `RuntimeError` from `Path.home()` with and without an override.
    `pytest tests/scripts/test_loop_home_has_one_resolver.py` exits 0 on the tree. It exits
    1 naming the file when one of these appears outside `pyforge/core/loop_home.py` and its
    pins: in a Python file under `src/shared/packages/*/src/`, `scripts/` (tests excluded)
    or `.claude/hooks/`, a string constant with no whitespace that holds `.bmad-loops`, or
    one equal to `BMAD_LOOP_HOME_ROOT`; or a non-comment line holding `.bmad-loops` in a
    `scripts/*.sh`. A stale pin also exits 1, and both directions are proven on synthetic
    input. `contract.md` lists the module, its public names and `BMAD_LOOP_HOME_ROOT`
    (`read`), and `test_public_contract.py` exits 0. With the variable unset, every moved
    caller answers `~/.bmad-loops` as before, and the portal still lists none.
- **CAP-16 — one resolver answers where the planning store is.** (ready 2026-12-06) *(minted 2026-12-06)*
  - **intent:** `pyforge.core.planning_store` answers where the estate's BMAD v7 planning store
    lives, for a checkout root the caller passes. `store_root(repo_root)` returns
    `<repo_root>/_bmad-output/program-pyforge`. `initiative_dir(repo_root, station)` returns
    `<store_root>/tickets/initiative-pyforge-<station>` for a station of
    `pyforge.core.roster.STATIONS`, given in its short or its `pyforge-` form, and for `guild`,
    the ninth initiative, which holds the four governance Specs and is no station (operator
    rulings 2026-12-07 (ah): 'Move into the store now' and (ai): 'A ninth initiative
    (Recommended)'; its name, `initiative-pyforge-guild`, by ruling (bf): 'Confirm all seven
    (Recommended)'); it raises `PlanningStoreError` (a `PyforgeError`) for any other name.
    `initiatives()` returns the nine names, the eight stations in roster order and then `guild`.
    The roster stays at eight: the guild initiative adds no station. `active_station(environ=None)`
    returns the station `BMAD_ACTIVE_PROJECT` names in `environ` (default the process
    environment), `None` when it is unset or empty, and raises for a value that names no
    station; `pyforge-guild` names none, since no Story of the move runs a station's automation as
    the guild initiative, and a caller that reads that initiative names it. `tickets_script(repo_root)` returns `<repo_root>/_bmad/method/scripts/tickets.py`.
    `execution_dir(repo_root, station)` returns a station's gitignored Tier-3 folder,
    `<repo_root>/_bmad-output/projects/pyforge-<station>/implementation-artifacts`, which stays
    where it is (operator ruling 2026-12-07 (ae): 'Stays, add fresh-machine Story
    (Recommended)'). The folder may be absent, as on a fresh clone: the function neither creates
    it nor raises for that. The guild initiative has none, so `guild` raises. The module
    holds the program's folder name, the initiative prefix and the script's relative path, and
    no station, portal package or runtime script holds them. It opens no file: it never reads
    `core.active_initiative`, which is one value for a checkout while eight stations share one,
    nor a marker or a config. A caller builds a path under an initiative from `initiative_dir`.
    Like every module of the leaf it imports nothing outside the standard library and
    `pyforge.core`, so a script that has no installed package loads it from the tree, with
    `src/shared/packages/pyforge-core/src` on `sys.path`. Where the leaf cannot reach (a shell
    script, a seeded script, the session hook) the name stays, pinned by path, and the pins only
    shrink.
  - **success:** `pixi run --frozen -e pyforge-core pytest
    src/shared/packages/pyforge-core/tests/unit/test_planning_store.py -q` exits 0 from the
    package alone, with cases for each of the eight stations in both spellings, `guild`, the nine names
    of `initiatives()`, `execution_dir` for a folder that does not exist and for `guild`, an unknown
    name (`PlanningStoreError`), `BMAD_ACTIVE_PROJECT` in each form, unset, empty and naming no
    station, `environ={}`, and a checkout whose `_bmad/custom/config.user.toml` sets
    `core.active_initiative` to another station (the answer does not change). `pytest
    tests/scripts/test_planning_store_has_one_resolver.py` exits 0 on the tree. It exits 1
    naming the file when a Python file under `src/shared/packages/*/src/`, `scripts/` (tests
    excluded) or `.claude/hooks/` holds, outside `pyforge/core/planning_store.py`,
    `pyforge/core/ticket_tree.py` and their pins, a string constant containing
    `program-pyforge`, `initiative-pyforge-` or `method/scripts/tickets.py`; a stale pin also
    exits 1, and both directions are proven on synthetic input. The by-path script of CAP-17
    loads this module too. `contract.md` lists the module, its public names and
    `BMAD_ACTIVE_PROJECT` (`read`), and `test_public_contract.py` exits 0.
- **CAP-17 — one reader runs the ticket tree's own script.** (ready 2026-12-06) *(minted 2026-12-06)*
  - **intent:** `pyforge.core.ticket_tree` is the one place the estate reads the ticket tree, in
    two ways. Without a process: `read_statuses(repo_root, station)` reads the initiative's
    `tickets.toml` files with `tomllib`, the `ticket` and `status` lines of each plan's
    frontmatter and the `id` line of each story file's, and returns one row per entry: its
    reference `<epic id>.<entry id>`, its title, its type, its `v6_key` and its status, which is
    the plan's `status`, else `backlog` when a story file exists, else `planned`. It starts no
    process and imports nothing outside the standard library, so a caller that has neither `uv`
    nor an installed `pyforge-core` loads the module from the tree, with
    `src/shared/packages/pyforge-core/src` on `sys.path`; herald's page and deck scripts, which
    import only the standard library and PyYAML and run in the `site` environment or from a
    blobless clone, read statuses this way. `v6_keys(repo_root, station)` returns each entry's
    `v6_key` mapped to its reference the same way, because the script's rows do not carry that
    key. Through the script v7 ships: `status(repo_root, station)`, `next_tickets(repo_root,
    station)`, `find(repo_root, station, ref)`, `trace(repo_root, station)` and `mark(repo_root,
    station, ref, status, *, blocked_reason=None, assignee=None)` each run
    `_bmad/method/scripts/tickets.py` once through the leaf's process seam, as `uv run
    <tickets_script> --project-root <repo_root> <command> <initiative_dir> …`, and return the
    one JSON object it prints; `program_status(repo_root)` runs `status` on the program folder.
    Every call passes the project root and the folder, so none depends on the working directory,
    on `core.active_initiative` or on which `_bmad/` a linked worktree resolves. A non-zero exit
    raises: 2 as `TicketStoreRefused`, any other as `TicketTreeError`, each a `PyforgeError`
    carrying the script's `error` text; output that is not one JSON object raises
    `TicketTreeError`. What the script judges stays the script's: which ticket is next, what a
    prerequisite holds back, drift and trace are never re-derived by `read_statuses`, and the
    one write, `mark`, always goes through the script. The reader does not decide who may write:
    a station calls `mark` only where one of its own capabilities names the write. The leaf
    gains no import: `pyyaml` is the script's own inline dependency, resolved by `uv`. Where a
    function takes a station it takes any name `pyforge.core.planning_store.initiative_dir`
    answers, the guild initiative among them (operator ruling 2026-12-07 (ai): 'A ninth
    initiative (Recommended)').
  - **success:** `pixi run --frozen -e pyforge-core pytest
    src/shared/packages/pyforge-core/tests/unit/test_ticket_tree.py -q` exits 0 from the package
    alone, on a fake process runner and a written tree: each of the five commands and
    `program_status` builds an argv that holds `--project-root` and the folder; the JSON object
    is returned; exit 2 raises `TicketStoreRefused` and exit 1 `TicketTreeError` with the
    script's text; non-JSON output raises; `read_statuses` returns one row for each entry, with
    a plan's status, `backlog` and `planned` each shown, and the fake runner records no call;
    `v6_keys` maps each key to its reference and raises on a key two entries share. `pixi run
    --frozen -e site python
    src/shared/packages/pyforge-core/tests/by_path/read_fixture_store.py` exits 0: in the `site`
    environment, which has no `uv` and no installed `pyforge-core`, the script puts the leaf's
    `src` on `sys.path`, loads `planning_store` and `ticket_tree`, and prints the statuses of
    the fixture tree tracked beside it; the same script exits 0 under `python -S -I`, with no
    third-party package on the path. A `live_tree` test runs the installed script and holds that
    `program_status` and `status` for each of the nine initiatives exit 0 on the tracked store,
    that `find` resolves one reference in each initiative that holds an entry, and that for every
    ticket of every initiative `read_statuses` gives the status the script's `status` row gives. The guard of CAP-16 reds a
    second caller of the script. `contract.md` lists the module and its public names, and
    `test_public_contract.py` exits 0.

## Constraints

- **The CI lane runs the pixi task, never a hand-enumerated file list** *(2026-09-19, CAP-8)*:
  enumeration is how the meta-tests were lost the first time. **CAP-9 lands before CAP-8** — a
  gate born red is a gate nobody trusts.

- **Leaf or nothing.** No static import outside the stdlib and the `pyforge` namespace, and
  no module in `pyforge-core` may import from any `pyforge.<station>`. The one third-party
  reach is optional and dynamic: `flags.read_boolean` loads OpenFeature through
  `importlib.import_module` and falls back to the leaf's own structural read when the import
  fails; `pyproject.toml` declares no dependency. If a primitive needs a station's type, the
  extraction was wrong and the primitive stays where it is.
- **Retire the copy in the story that extracts it.** Never a parallel path, never a
  deprecation window. The Atlas Kedro migration is the precedent on record: ~29 k LOC
  merged and marked `shipped` while the 8,902-LOC legacy module remained the live runtime,
  because the rebuild had no migration step. An extraction that leaves copies standing has
  changed nothing and claimed something.
- **Stations stay independently conda-installable.** `pyforge-core` is a run-dependency,
  never a build-time coupling, and never a reason two stations must ship together.
- **Extraction order follows the census** — atomic write → verdict lattice → report
  envelope → roster (in `pyforge.core.roster` since steward Story 59.6; Q1 closed) →
  exceptions → subprocess guard. Subprocess is last
  because it is the only entry that is a design reconciliation rather than a
  de-duplication.
- **Observable behaviour is frozen across every extraction.** Exit codes, report payloads
  and exception-catch semantics are contracts other things already depend on; each
  extraction proves preservation by test rather than by review.
- **No new primitive earns a place on one caller.** Two or more existing copies, measured,
  or it does not belong here. The rule binds this Spec's own extractions: the modules the
  leaf hosts for another Spec were admitted by that Spec's own story as a shared grammar,
  reader or seam, not by this copy count, and `contract.md` names each module's governor.
  `league_measure` has no importer outside its own unit test.

- **The store's resolver and reader are admitted as a shared seam** *(2026-12-06, CAP-16 and
  CAP-17)*: the rule that no primitive earns a place on one caller is met by the callers that
  exist, not by copies of a module that does not: on 2026-12-06 fifty files under marshal's
  `src/` alone name the `projects` folder in a path, and steward, doctor, scribe and herald each
  read the same store. They answer a store that exists only after the conversion, so no v6 path
  builder is extracted into them; each station's own Story moves its callers on the one
  execution branch (operator ruling (d)), and no parallel path reaches `main`.

## Non-goals

- **Not a framework or service.** The primitives this Spec extracts sit under its
  capabilities (CAP-2 to CAP-6; the front door under CAP-11), and the leaf also hosts
  modules whose capability is on another Spec; `contract.md` lists every module with the
  capability that governs it, and no count is kept here.
- **Not a ninth station.** It holds no Dream, delivers no outcome, and casts no verdict;
  Charter §5's roster stays at eight. It is a dependency, not a post.
- **Not a fleet-wide test rewrite.** Stations adopt the floor as the extracting story
  retires their copy; nothing else is migrated on a schedule.
- **Not `pyforge-testing-kit`.** That is the testing charter's CAP-3, its own package
  (Q-26, Story 19.2; Q2 closed).

## Success signal

A bug in the atomic-write primitive is fixed in one file, and no station is still running
the old code — because there is no old code left to run. A new station is added without
re-deriving a single primitive. And the sole-ownership meta-tests make the second copy
impossible to land quietly, which is the only durable form the guarantee can take: the
20 copies did not appear because anyone decided to duplicate, they appeared because
nothing objected.

## Assumptions

- **The census figures in this Spec are this session's own measurement, not the research
  document's.** Three of that document's § 7 figures were wrong when re-counted:
  atomic write is 6/8 stations (not 8/8 — doctor and mason have none), the report
  envelope is 3 schemas (not 2 — marshal's `envelope.v1.json` was uncounted), and most
  materially, **its claim that "warden is the outlier: ~20 modules import `subprocess`
  with no sole-site guard" is inverted** — that counted mentions, not imports; warden has
  exactly one importing module carrying an explicit *"the sole seam"* annotation, while
  Marshal has 7. The research called fixing warden *"the one item worth doing even if
  nothing else is."* It is not; Marshal's own surface is. Treat § 7's remaining
  un-recounted rows (`pixi.toml` parsing ×2, exception roots) as unverified.
- **The 20 atomic-write copies are semantically identical**, per their own docstrings.
  Assumed, not proven per call site — CAP-2's success criterion requires proving it
  during extraction rather than trusting the docstrings, because a copy that quietly
  added an `fsync` is a durability regression that no grep would surface.
- **Adding one conda run-dependency to all eight stations is acceptable** to the
  independently-installable doctrine. Consistent with how the two existing cross-station
  edges are handled (pixi feature level, optional), but this one is different in kind —
  it is mandatory and universal, and has not been separately confirmed against the
  packaging story.

- **`uv` is on the path wherever a station runs the ticket tree's script** *(2026-12-06,
  CAP-17)*: `status`, `next_tickets`, `find`, `trace` and `mark` need it. The conda build of
  `bmad-method` 6.12.4 already requires it at run time, and every v7 helper script runs through
  it. A machine without it gets `TicketTreeError` from those calls, never an empty tree.
  `read_statuses` and `v6_keys` need neither `uv` nor PyYAML, which is what lets a script in the
  `site` environment read statuses from a blobless clone.

## Open Questions

None open. Q1 to Q3 closed 2026-11-10, each answered by the code:

- Q1 — the station roster lives in `pyforge.core.roster` since steward Story 59.6
  (spec-pyforge-steward:CAP-137, 2026-09-25).
- Q2 — `pyforge-testing-kit` is its own package (Q-26, Story 19.2), and its stdlib-leaf
  premise retired 2026-09-30 (Story 74.1).
- Q3 — marshal's `ProcessPort` won in Story 14.4, and steward is a sanctioned
  station-level opt-out (CAP-6, pinned by CAP-7).
