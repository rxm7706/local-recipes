---
title: Steward — provision the line, hold the keys
type: dream
owner: steward
status: specified
---

# Steward — the estate the factory stands on

## The Dream

The Provisioner's dream: **nothing the factory needs is missing, and nothing it
no longer needs stays privileged.** Mason ships artifacts and stops at the
registry; Doctor observes and prescribes; the Steward *deploys, provisions, and
operates* — environments and runners, service deployments, credential and
privilege lifecycles, resource budgets, and the incident response when the pager
goes off. Adopted 2026-07-23 when the ownership audit found Deployment &
Operations — the Implementation view's own stage, and the home of Privilege
Drift — orphaned between stations.

## What it owns

- **Provisioning**: bmad-loop runners, CI images, pixi environments — engines
  present before [[pyforge-doctor]]'s pre-flight ever runs.
- **Deployment**: services, not just artifacts — the Pages program console,
  [[presenton-pixi-image]] on OpenShift, [[enterprise-airgap]] bundle installs.
- **Keys**: credential issuance, scoping, rotation, revocation. First case on
  the desk: the `JFROG_API_KEY` unconditional-injection leak (Doctor finds,
  Steward remediates).
- **Budgets**: machine-readable resource ceilings ("locked at $1500/month") and
  their enforcement — the Taxonomy view's resource governance, operationalized.

## What is already Steward-shaped

- The Pages dashboard deploys (today: hand-run `dashboard-gen` + push — a
  Steward duty done manually).
- The pixi environment estate + `environment.yaml` sync discipline.
- The air-gap routing machinery ([[enterprise-airgap]]) awaiting an operator.

## Realization log

- **2026-07-23** — persona adopted into [[pyforge-charter]] (crew 6 → 8);
  naming disambiguated from the [[fleet-stewardship]] practice Dream. CLI and
  chapter deck await their turns.

- **2026-09-16 — The Guild environment: a minimal default for every agent
  and every harness (Dream-append-first; → `spec-pyforge-steward` CAP-5).**
  `local-recipes` was the right default when this repo was a recipe factory and
  nothing else. It is now 222 conda deps, 171 tasks and 10 GB on disk — and
  every agent (Claude, Cursor, Copilot, Gemini, a Cursor Cloud Agent in
  RXM-LOCAL-RECIPES, Marshal itself) is told to run the planning chain through
  it, so a cold cloud environment pays for grayskull, conda-smithy, the CFE
  atlas stack and the vulnerability databases to run `detectors-ci`. Measured
  today: of the 171 tasks, **48 are Guild/planning work** (the detectors, the
  ledger sync, the surface stamps, fleet-picture, the three preflight
  aggregates) and their scripts import exactly `pyforge.*`, `yaml`, `tomli`
  and `pixi_version_registry`; **86 are recipe-factory** (Mason's, they stay).
  The aspiration: **one small environment — `pyforge-guild` — that carries the
  current state of PyForge (core, doctor + its warden/testing-kit seam,
  marshal, steward) and nothing of the factory**, installs in under a minute
  from cold, is what `AGENTS.md`, `CLAUDE.md`, the Cursor rules, the station
  `SKILL.md`s and the cloud environment name as the default, and is the shape
  the foundry inherits (mode `rebuild`: B re-derives it from the same feature
  split). `local-recipes` keeps its name and every task by *including* the new
  feature, so nothing already written breaks; it becomes Mason's environment
  in fact, as it already is in practice. Scribe recall stays `-e pyforge-scribe`
  (cocoindex + graphify are heavy and already per-env). Kinships:
  [[marshal-token-economy]] (a cold 10 GB install is the largest fixed cost a
  cloud session pays before its first token), [[foundry-regenerate-not-fold]],
  [[pyforge-unifying-strategy]].

- **2026-09-16 — Frame draft re-grounding at `d7213c1` / `4596579`
  (Dream-append-first; → `spec-pyforge-steward` CAP-6; Frames remain
  [[intelligence-hub]] CAP-2's subject).** We adopted the frame-spec v0.3
  working draft on 09-14 from the head of openteams-ai/frame-spec#28. Since
  then #28 gained a 09-14 commit — *the draft carries no version number until
  a release assigns one*; its examples now read bare `type: frame` — and #29
  (81 commits, `spec/v0.3-validator`) landed a reference validator with
  composition fixtures, a `--self-check` that proves the draft agrees with its
  own element table, and **conformance profiles**, which §7 now makes a MUST
  for every implementation. Measured today, read-only: upstream's own
  `validate_frame.py` at #29's head passes all nine of our Frames (9/9, one
  INFO per station: `pyforge/company` is a qualified-ref), and `--self-check`
  passes the draft. So the adoption holds; what moves is *how we claim it*:
  (1) our `type: frame [0.3]` stamps a version that does not exist — we go
  bare, and the draft head we conform to is recorded as a **pin** in
  `docs/foundry/frames/README.md`, re-pinned by a memlog line whenever we
  re-ground; (2) PyForge's reader must **publish a conformance profile**
  (`docs/foundry/frames/conformance-profile.yaml`, the #29 YAML shape, checked
  by `--check-profile`) — today it reads Markdown only and resolves no
  composition, and says so; (3) §9 Security Considerations now bind the loader
  we have not built: a Frame is instructions, the source MUST be recorded
  beside the content, an untrusted source MUST NOT be loaded, and
  trust-every-source MUST be declared in the profile — these become
  acceptance criteria on the future Frame-into-agent-context work under
  [[marshal-token-economy]] `[context.wire]`, not an afterthought; (4) #29's
  composition fixtures (dedup keeps first, empty ≠ absent, style-clear) are
  the conformance tests for the day we compose station Frames with the Company
  Frame. Posture unchanged: we operate as if the current heads become v0.3;
  **no commits or comments to openteams-ai** — the validator is fetched to a
  temp dir at the pinned SHA by an opt-in task and never vendored. #28 stands
  at `CHANGES_REQUESTED`, 39 commits, mergeable, no LICENSE on `main` yet; the
  accepted-risk ledger entry stays open with today's date.
- **2026-09-20 (evening) — Lint, types and the pre-push gate are checks, not prose.** Operator, at the
  close of the fleet consistency pass, on finding two `TODO:` lines still standing in `AGENTS.md`'s
  managed block since 2026-09-04 ("this is not good … why was it not fixed earlier? won't this make
  local CI diverge from the GitHub runners?"): they were recorded as prose, never as a Story, so
  nothing ever scheduled them. Verified 2026-09-20: CI lints and types **only `src/platform`**
  (`platform-ci.yml`: `ruff check`, `ruff format --check`, `mypy platformapp config tests`; the local
  twin `platform-ci-local -- --test` mirrors it step for step); the ten `pyforge-*` packages carry no
  `[tool.ruff]` / `[tool.mypy]` section, no pixi task and no CI lane; the commit-message rule (no
  `Co-Authored-By`, no AI attribution) has no hook and no check; and the same day PR #1551 went red
  on the touched-module coverage floor because `pyforge-station-tests` + `detectors-ci` were run
  instead of `pr-preflight` — a prose rule with no mechanical guard. Two capabilities: a lint/type
  gate for the ten packages (per-package `[tool.ruff]` / `[tool.mypy]` on py314 targets, repo-level
  `ruff` / `ruff-format` / `mypy` tasks in `guild-tasks`, mypy strict for `pyforge-core`, a
  target-version registry check like `pixi-version-check`, one CI lane and one `pr-preflight` leg —
  local and runner identical by construction), and the pre-commit set (`.pre-commit-config.yaml`
  with a `commit-msg` hook refusing attribution lines and a `pre-push` hook running `pr-preflight`;
  `steward setup` / `initrepo` already install it — the hooks step has waited on the file since
  Story 17.2 — plus a CI check that the file and its two hooks exist). Kinships: `spec-pyforge-steward`
  CAP-153 / CAP-154 → Epic 66; the two `TODO:` lines in the managed block retire under
  bmad-project-context's ground 2 when the checks land; scribe CAP-30 keeps a `TODO:` out of the
  managed block for good.
- **2026-09-20 (later) — Only `pyforge-guild` exists at runtime; the fleet's whole closure is one
  locked artifact.** Operator rulings 10:10Z–10:30Z, on the day's first fresh-worktree failure
  (steward's adoption-register probe found `eval-quality` only because the primary checkout
  happened to have the 10 GB `local-recipes` env on disk): (1) `local-recipes` is the recipe
  factory, not a runtime — "only pyforge-guild, the bare minimum and default pixi environment,
  will be available at runtime"; station code that shells to `-e local-recipes` or reads
  `.pixi/envs/local-recipes/...` is a bug (audit 2026-09-20: marshal `cli/watch.py`, `core/gate.py`,
  `adapters/scribe_cli.py`; herald `deck_pipeline.py`, `sync_all.py`; steward `provision.py`,
  `upgrade.py`, `suite.py`; the shelled tasks — `bmad-loop`, `deck-export`, `deck-facts`,
  `deck-trio`, `platform-ci-local`, `wasm-build` — and the bmad-builder skill share dir must be
  reachable from `pyforge-guild`); (2) a station's own env carries what its code wields
  (`bmad-eval-quality` now pinned in `pyforge-steward`); (3) a new environment,
  **`pyforge-foundry-full`**, is the union of every PyForge feature — never the runtime, never
  installed by default — so the ecosystem's full, real dependency closure is one solved, locked,
  checkable artifact. The first union solve paid for itself: mason's `python-build <1.6` window
  could not co-resolve with the `>=1.6.0` floors four features pin, and warden's `py-rattler
  >=0.26.0` (a catalog-sync bump) blocked conda's rattler-solver variant — both fixed, and (4)
  "never cap without a reason": mason's engine ranges are floors now (its Spec's one-minor-window
  boundary amended by ruling). A pixi 0.81.0 bump was attempted the same hour and reverted:
  conda-forge's `pixi` package is still 0.80.0 on every platform, and an in-env pixi below
  `requires-pixi` refuses the manifest — retry with `bump-pixi-version -- 0.81.0` once
  `pixi search pixi` shows 0.81.0 (18 registry sites now; `docsite-check.yml` was unregistered).
  → CAP-151 / Story 63.5 (the union env + the steward pin, hand-driven the same day) and CAP-152 /
  Story 63.6 (no station code assumes `local-recipes`: the shelled tasks move into `guild-tasks`
  with their deps in `pyforge-guild`, a meta-test reds the pattern in every station's `src/`;
  marshal 46.12 and herald 25.1 own their shell-outs).
- **2026-09-20 — Proposed: the ledger query answers "what is done, what is running, what is
  next" in one call.** Asked at 08:00Z on the third drain: "the full list of epics and
  stories by station, with what's completed, running and queued next." Today that is three
  commands and a hand-written script: `fleet-picture` (totals), `sprint-ledger-query`
  (every story's status) and `marshal watch --fleet` (what is live, per dispatch clone) —
  and *queued next* (a `backlog` story whose `Deps:` are all `done`) is a column nowhere,
  though 65.1 already ships the logic as `get_runnable_backlog()` for Marshal. The ask: a
  `next` field on every story — `done` / `running` / `ready` / `waits on S-x.y` / `blocked`
  — with `--ready` and `--running` filters, per-station ready/running counts in the
  summary, and the `running` fact taken from marshal's own CLI (`marshal watch --fleet
  --format json`, correct since marshal 51.10–51.13 tonight), never from steward parsing
  marshal's journal; when marshal is unreachable the column reads `?` with one WARN, fail-open.
  Owner: steward (the engine is CAP-146..149's). → CAP-150 / Story 65.2, the next steward slot.
- **2026-09-19 — Proposed and shipped the same day (PR #1507, a parallel session): the
  estate sprint-ledger query engine.** One engine (`pyforge.steward.sprint_ledger_query`)
  over every station's TRACKED `sprint-status-ledger.yaml` + `epics.md` — presets and
  station / epic / status / text filters; registered formatters, sources and hooks; flags
  from `flags.json` / env / CLI gating every optional export; ten output shapes (people,
  `bmad-dashboard` JSON with a shipped schema, Herald's facts-ledger shape, an Atlas
  dataset payload, Jira CSV, GitHub Projects V2 mutations, `get_runnable_backlog()` for
  Marshal); a `WorkPassport` Django model with a minted UUID and tracker keys as aliases;
  three front doors (`steward ledger-query`, two pixi tasks, the `bmad-sprint-ledger-query`
  skill). The session had minted it as a standalone Dream + Spec under
  `fold-exemption: cross-station-seam`; folded here on review (one-chain-per-station — that
  token is for the kernel/testing-kit seams every station imports): this entry is the seed,
  `spec-pyforge-steward` carries CAP-146..149 (the derivation record is a note on its
  memlog), and the passport slice binds to CAP-140 with Story 61.2 still the story of
  record (no `vendor_id`, not the existing join store, 61.1's corridor not landed). The
  standalone `sprint-ledger-query-module.md` + `spec-sprint-ledger-query-module/` pair was
  removed rather than archived in place — `chain-sprawl` reads no status, so a post-ruling
  pair is a finding forever; the detector's own remedy is exactly this entry + the CAPs
  (the sketch survives in git at `c01fdb3f4d`). Story 65.1 (Epic 65; the `63-5` key the
  session used never reached `main`). The review (three layers) found the runnable-backlog
  helper ignoring the repo's Deps grammar, all 237 epics reported in-progress, flags never
  wired, `--sync-postgres` unable to succeed yet reporting ok, unescaped HTML in the HTMX
  view and dossier, a stock admin on the append-only audit trail, a sync pixi task
  registered where no env has django — remediated before merge; the rest is DW-FU-65-1..3.
- **2026-09-27 — Proposed: the preflight answers in under a minute.** `pr-preflight` is the
  one command that makes a green local run mean a green CI run (CLAUDE.md § PR CI gates rule
  4), and since steward 66.2 the `pre-push` hook runs it on every push, so its cost is paid
  on every push — twice for a PR that needs a fix round. Measured today on a 16-core laptop,
  on a marshal-only branch (`landing-refusal-landed-since` at `c18d048b78`, marshal Story
  56.1), every one of its 28 leaf lanes timed as its own `pixi run`, all exit 0:
  **622.8 s — 10 min 23 s** (the `pr-preflight` run itself: 10 min 39 s).

  | Lane (env) | s | | Lane (env) | s |
  |---|---:|---|---|---:|
  | `ruff` / `ruff-format` / `mypy` (guild) | 0.6 / 0.6 / 1.9 | | `pyforge-atlas-test` | 70.3 |
  | `target-version-check` / `precommit-config-check` | 0.4 / 0.4 | | `pyforge-doctor-test` | 62.0 |
  | `detectors-ci` (guild) | 57.6 | | `pyforge-herald-test` | 29.0 |
  | `test-ci` (local-recipes, the CFE suite) | 111.5 | | `pyforge-marshal-test` | 49.5 |
  | `pyforge-doctor-scripts-test` (pyforge-ci) | 75.7 | | `pyforge-mason-test` | 12.1 |
  | `docs-map-render-test` / `docs-gen-test` | 0.7 / 0.9 | | `pyforge-scribe-test` | 3.8 |
  | `pyforge-core-test` | 10.9 | | `pyforge-steward-test` | 19.2 |
  | `pyforge-marshal-coverage-gate` | 56.2 | | `pyforge-warden-test` | 54.0 |
  | the other 7 coverage gates (each skips: not touched) | 0.7 each | | `site-check` (site) | 0.6 |

  Where the ten minutes go, all four measured the same day:
  - **Everything is serial.** pixi runs `depends-on` one lane at a time; inside
    `detectors-ci` the 38 detectors run one at a time (their times sum to 57.0 s of its
    57.6 s — `cfe_rebuild_guard_check` 24.5 s and `chain_currency_sweep_check` 13.2 s are two
    thirds of it); every pytest suite is one process — no lane passes `-n`, and
    `pytest-xdist` is installed only in the `local-recipes` feature. One core of sixteen works.
  - **It runs more than CI would.** `.github/workflows/pyforge-station-tests.yml` runs a
    station's suite only when that station's paths changed (plus `pyforge-core` on any station
    change; everything on `pixi.toml` / `pixi.lock` / core / testing-kit). For this branch CI
    runs core + marshal; the preflight ran all nine — 250.4 s of suites CI would not run.
  - **It runs one suite twice.** The marshal coverage gate re-runs marshal's unit suite under
    coverage (56.2 s) right after `pyforge-marshal-test` ran it (49.5 s).
  - **The rest is a few large, parallelisable suites:** `test-ci` (9,144 tests), doctor's
    scripts (746), atlas (1,871), doctor (2,447), warden (2,122).
  The whole run is ~623 s of work on a machine with 16 cores: perfectly spread, the full
  estate is ~39 s; the affected set for a single-station branch is well under that.

  **What it looks like when real:** on a single-station branch, `pixi run -e pyforge-guild
  pr-preflight` — and so the `pre-push` hook — returns its verdict in **under 60 s** of wall
  clock on this laptop, and the verdict still predicts CI: red locally iff CI would red. A
  shared-surface branch (`pixi.toml`, `pixi.lock`, core, the testing kit) runs the full
  estate and is bounded by its slowest lane, not by the sum of all of them. Every run
  journals its per-lane timings, so a lane that grows is visible the day it grows, and the
  one-minute budget is a number something checks, not a hope.

  **The mechanism, sketched (not decided):** derive the lane set from the diff with the same
  path rules the workflows use — read from the workflow files, never a second hand-kept list
  (a consolidation that hand-writes the trigger union drops a lane); run independent lanes
  concurrently, since each already lives in its own environment; run the large suites with
  `pytest-xdist`; take coverage from the station suite's own run instead of a second run;
  make the two slow detectors incremental on the inputs they read.

  **Constraints:** never weaken what is checked — a lane is skipped only where CI's own rule
  skips it, and a lane that cannot decide whether it applies runs; verdicts are still read
  from exit codes, never through a pipe; concurrent lanes must not share mutable state
  (`.pixi/bld` path-dependency builds, pytest temp dirs, coverage data files, scribe's
  Postgres on 5433); `PYFORGE_PREFLIGHT_SKIP=1` stays the one journaled opt-out, not the
  speed-up; the not-covered list (container, atlas's Chromium/DuckDB/WASM, herald's browser
  check, scribe's Postgres) does not grow.

  Kinships: CAP-153 (the `lint-types` lane) and CAP-154 (the `pre-push` hook that runs this);
  doctor's `detectors-ci` and `spec-coverage-gate-independence` (the per-station coverage
  gates); `spec-pyforge-core:CAP-8` (the station-tests shared-surface rule, Story 52.2);
  mason's CFE suite (`test-ci`).
  Owner: steward. → CAP-159 / Epic 71 / Stories 71.1–71.7 (FR-32), specced 2026-09-27: the
  per-lane journal (71.1), the lanes CI's rules select (71.2), concurrent lanes with isolated state
  (71.3), the coverage gate reusing its suite's run (71.4), the two lanes every branch runs (71.5),
  the large suites under `pytest-xdist` (71.6), and the budget as a check (71.7). Not taken: making
  the two slow detectors incremental — concurrency inside the registry reaches the budget first.
- **2026-09-27 (later) — Proposed: housekeeping that leaks, and a gate that re-checks what
  `main` already checked.** Landing marshal 56.1 and resyncing the loop homes the same morning
  turned up four defects in two steward tools, each measured:
  - **`workspace clean` archives reinstallable environments.** `_archive_worktree` tars the
    whole worktree, `.pixi/envs` included. A worktree that has run `pr-preflight` carries
    ~13 GB of environments; its archive was 1.2 GB and growing after 5 minutes, where the same
    tree without `.pixi/envs` archives to ~225 MB in ~30 s. `.steward/workspace-archive/` in
    the primary checkout held **75 GB in 62 archives**, the largest 4.9 GB.
  - **One stale record stops the sweep and erases itself.** `clean --merged-only` over the
    fleet raised on a record whose branch no longer exists (`git merge-base --is-ancestor
    steward-pyforge-guild-env origin/steward-guild-env-frames-regrounding` → exit 128), and no
    later record was examined. Worse: the record is popped from `pending` before the check, so
    the `finally` that saves bookkeeping keeps neither it nor its reason — the failing row is
    silently deleted. 18 of the 19 bookkeeping rows pointed at worktrees that no longer existed.
  - **The pre-push gate preflights commits `main` already verified.** `marshal refresh`
    fast-forwards eight `loop/<slug>` branches to `origin/main` and pushes each; every pushed
    commit is already on `main` and passed CI there, yet the hook runs the full ~10-minute
    `pr-preflight` per push — ~80 minutes for nothing. Only `dispatch/*` and deletes are exempt,
    so the refresh needed the manual `PYFORGE_PREFLIGHT_SKIP=1`.
  - **The skip journal names the wrong branch.** `.steward/preflight-skips.log` records the
    checked-out branch and its HEAD (`main` for all eight refresh pushes), not the refs being
    pushed, so the journal cannot say what left the machine unchecked.
  **What it looks like when real:** an archive holds the work, never the environments, so
  archive-not-delete stays affordable; a fleet sweep reports each record it could not decide
  and keeps it, and finishes; a push its own tool proves carries nothing `main` lacks (a
  loop-home fast-forward to `origin/main`) skips the preflight, journaled with that proof; and
  every journal line names the refs and commits that were pushed.
  **Constraints:** the tracked `.pixi/config.toml` still archives (only reinstallable pixi dirs
  are left out); a record the sweep cannot decide is kept, never dropped; the hook itself never
  skips on a guess — under pre-commit it sees only the first ref of a multi-ref push (found in
  review of the first cut, which let a new commit through), so the proof has to come from the
  tool that made the push.
  Kinships: CAP-107 (`workspace clean`, archive-not-delete, absorbed from
  `scratch-worktree-lifecycle`) and CAP-154 (the pre-push gate); the preflight-under-a-minute
  entry above; marshal's `refresh` (the proven loop-home skip is its CAP-267, marshal Dream
  2026-09-27). Owner: steward.
- **2026-09-27 (evening) — Proposed: an archive only for work that has not landed.** Story 68.1
  took the environments out of `workspace clean`'s archives, but it still tars every worktree it
  cleans — ~120 MB each — even when every file is already on `main`. A deep audit of the 25
  archives left after that cleanup (3.1 GB) found none holding work `main` lacks: 19 were
  byte-identical to a `main` commit, the rest earlier drafts of work `main` carries in a later
  form. Two of them held stray copies of local secrets (a platform dev key, atlas's local
  credentials), kept for nothing. The operator deleted all 25.
  **What it looks like when real:** `clean` asks git for proof first — a clean tree, HEAD on the
  worktree's source — and when it has it, keeps a short note instead of a tarball: the landed
  sha, the source, and the git-ignored paths it did not keep. A worktree with an unlanded commit,
  an uncommitted edit or an untracked file still archives as before.
  **Constraints:** the proof is git's own (ancestry and a clean `status`), never a guess; a proof
  git cannot give archives; the note names the git-ignored paths it drops. Kinships: CAP-155 (Story 68.1),
  CAP-107 (archive-not-delete). Owner: steward.
- **2026-09-27 (night) — Proposed: steward reads `origin/main` and its own branches by their full
  refs.** Steward still hands git short names a local branch or tag can wear. `workspace` passes its
  recorded source (`origin/main`) and branch to git by short name in `start` (`worktree add`),
  `status` (ahead/behind, merged) and `clean` (`--merged-only`'s merged check, the branch-drop
  proof). Probed: with a local branch or tag named `origin/main` at an unmerged workspace's tip,
  `clean --merged-only` archives the worktree and deletes its branch, whose commits then survive
  only through the stray ref; `status` reports the branch merged; `start` refuses outright; and a
  tag named like the branch stands in for it in the merged check. Two smaller reads: the platform's
  deliberate copy of the testing kit's diff guard
  (`src/platform/tests/test_warden_portal_audit_start_get.py`, kept apart by `pap:AD-2`) diffs from
  `origin/main` and so checks nothing past a shadow; the `tea-test-review` pixi task passes
  `--base origin/main`, and so does its one caller, marshal's review lens, whose `--base` wins (`DW-steward-platform-diff-guard-short-origin-main-2026-09-27`,
  `DW-warden-tea-advisory-short-base-2026-09-27`). **What it looks like when real:** every git read
  of a workspace source `origin/<b>` names `refs/remotes/origin/<b>` and every read of its branch
  `refs/heads/<branch>`; the platform guard and the task name `refs/remotes/origin/main`; a stray
  ref changes no status, removes no unmerged worktree and deletes no branch. **Constraints:**
  recorded sources stay as written (old bookkeeping reads correctly); the platform guard still
  imports no `pyforge.*`. Kinships: CAP-107 / CAP-155 / CAP-157 (workspace), `spec-pyforge-marshal`
  CAP-272 (the kit the platform guard copies), `spec-pyforge-warden` CAP-23. Owner: steward.
- **2026-09-28 — Proposed: Mason's skill cell is two skills, and the Guild environment answers
  `pyforge mason`.** The operator answered the Mason Dream's 2026-09-27 entry (*Mason has its own
  skills, and `conda-forge-expert` is one of them*) on 2026-09-28; two of its pieces are steward code.
  (1) `five_tier.py:104-106` counts Mason's `skill` cell present when `conda-forge-expert/SKILL.md`
  exists ("Mason 11.1: CFE is the domain skill. Do not require pyforge-mason/"); the ruling is that
  it requires both, Mason's SKF station skill `pyforge-mason` and CFE. (2) Measured the same day:
  `pixi run -e pyforge-guild pyforge mason --help` answers `unknown station 'mason'; known: doctor,
  herald, marshal, scribe, steward`, and `mason` is not on `PATH`, yet `bmad-agent-mason` may act only
  through `pyforge mason …`. The front door is right: `pyforge.core.dispatch` maps a station to the
  console script of an installed `pyforge-*` distribution (`dispatch.py:94-105`). The Guild's feature
  (`pixi.toml:841-864`) never installed `pyforge-mason`. **What it looks like when real:** from the
  session default, `pyforge mason doctor` answers; the five-tier check reads Mason's skill cell present
  only with both skills; the Guild still installs under 1 GB from cold. **Constraints:** the five-tier
  change lands after mason Story 19.1 compiles the station skill (a ledger gate the operator flips);
  `pyforge-warden` stays out of the Guild (its `osv-scanner` pin); recipe work stays in
  `-e local-recipes`. Kinships: [[pyforge-mason]] (the 2026-09-27 entry; `spec-pyforge-mason:CAP-29`),
  CAP-5 (the Guild), `canopy:AD-14` and `canopy:AD-17`. Owner: steward. → CAP-161 / Story 72.1 (FR-34)
  and CAP-160 / Story 72.2 (FR-33), specced 2026-09-28.
  **Amended 2026-09-28 (operator rulings):** "under 1 GB from cold" no longer holds — the Guild measured 1.5 GB cold before
  mason — so CAP-5's bound is restated at the measured size plus headroom, **2 GB**, dated, and the criterion checks growth
  from here (the memlog records old and new). Mason joining must not move the Guild's pixi: no station or environment caps
  pixi, and `spec-pyforge-mason:CAP-30` (mason Story 20.1) drops Mason's `<0.81` ceiling first. Conda-lock's own
  `virtualenv <21` still takes the Guild's virtualenv 21 → 20 (and filelock 4 → 3); that is accepted on evidence — the
  Guild's only virtualenv consumer, `pre-commit`, builds no virtualenv here, and `pyforge-foundry-full` already locks the
  pair. → CAP-5 and CAP-161 amended, Story 72.1.
- **2026-09-28 (later) — Proposed: `steward session check` reads the seed check it asks.** Every
  `marshal factory dispatch` warns `MRS-DISP-049` because `pixi run --frozen -e pyforge-guild steward
  session check --json` exits 1 with `token-kit` and `codegraph-index` both `ok: false`, detail
  "`… marshal seed check --json returned unparseable output: "failing": true;   }; }`", remedy
  `marshal seed kit`. Measured the same day in a fresh worktree: `marshal seed check --json` writes one
  valid JSON document to stdout (8,302 bytes; stderr empty — no pixi banner, nothing merged) and exits
  1 on its own HARD findings. The output is not unparseable. Since marshal Story 12.5 (2026-08-23,
  FR-123 / NFR-12) every `marshal seed` verb wraps its payload in a schema-stable `{verb, ok,
  result|error}` envelope, so the kit sits at `result.kit`. `session.py::_seed_kit_findings`
  (Story 63.4, 2026-09-24) reads `payload["kit"]` at the top level; the `KeyError` falls into the same
  `except` as a `JSONDecodeError`, is reported as "unparseable output", and the detail quotes the last
  three stdout lines joined by `; ` — the closing lines of a valid document. The unit fixtures build a
  flat `{"kit": [...]}` the CLI never emitted, so the suite stayed green while the check never read a
  real kit. Neither the exit code nor stderr is the cause (the reader looks at neither on this path),
  and a fix must keep it so: the seed check exits 1 whenever its own report is failing, whatever the
  kit says. **What it looks like when real:** the session check reads the kit from the envelope
  whatever the seed check's exit code; `token-kit` and `codegraph-index` report the kit's real
  statuses; an `ok: false` envelope reports the seed check's own error; "unparseable" is kept for
  stdout that is not JSON; the tests read a document recorded from the real CLI. **Constraints:**
  steward shells marshal's CLI and never imports it; the seed check's own HARD findings (manifest
  paths whose slug placeholder is never rendered) are marshal's, minted in parallel on marshal —
  Kinship only. Kinships:
  CAP-5 (the Guild and its token-kit floor), Story 63.4 (`steward session check`), marshal FR-123 (the
  envelope) and `MRS-DISP-049` (the dispatch preamble that reads this check). Owner: steward.
  → CAP-162 / Story 73.1 (FR-35), specced 2026-09-28.
- **2026-09-28 (later) — Decided: `pyforge-atlas` stays out of the Guild environment, and the Guild
  says why.** `pixi run -e pyforge-guild pyforge atlas --help` answers `unknown station 'atlas'; known:
  doctor, herald, marshal, scribe, steward` (exit 2), while `bmad-agent-atlas` acts only through
  `pyforge atlas` grammar. Measured whether atlas can join `[feature.pyforge-guild.dependencies]` the way
  Story 72.1 adds mason: **it solves, and it should not join.** `pyforge-foundry-full` composes the
  Guild and atlas features and is locked on linux-64, osx-arm64 and win-64, so there is no hard
  conflict. The cost, read on linux-64 from `pixi.lock` and a cold install of both environments: the
  `pyforge-atlas` package's run-dependency closure (kedro, dagster, duckdb, pandas, pyarrow, ibis,
  vizro, bokeh, …) brings 257 packages the Guild lacks, 179 MB to download and ~841 MB installed,
  onto a Guild of 243 packages and ~1,396 MB (`du` 1.5 GB) — about +60% on the environment every
  agent, harness and CI job installs, for one station's analytics stack. The union also moves the
  Guild's own pins: libabseil 20260526 → 20260107 (libarrow, grpc, libprotobuf), which takes nodejs
  26.10 → 24.21; protobuf 7.35 → 6.33 (dagster `<7`); filelock 4.0 → 3.32 (ibis-framework-core `<4`).
  And a Guild-hosted atlas would still be partial: its pipelines' feature-level supply
  (`boring-semantic-layer`, the warden `[gate]` extra) stays in `-e pyforge-atlas`, where
  `pyforge atlas --help` already answers. **Decision (steward, 2026-09-28):** atlas is excluded from
  the Guild on purpose, like warden, and `pixi.toml`'s Guild section records the reason beside
  warden's — in Story 72.1's banner rewrite, the same lines. Two CAP-5 measurements found on the way,
  recorded on Story 72.1 for its author and the operator: the Guild's cold install is already 1.5 GB,
  past CAP-5's 1 GB bound before mason joins; and `pyforge-mason` caps `pixi >=0.80.0,<0.81` (and
  brings conda-lock's `virtualenv <21`), so 72.1's union takes the Guild's pixi 0.81.0 → 0.80.0.
  Kinships: CAP-5, CAP-161 / Story 72.1; the front door's "on the roster but not installed here; use
  `-e pyforge-<station>`" message, minted in parallel on `spec-pyforge-core` (marshal project). Owner:
  steward. → no CAP; recorded as a decision on the Spec's memlog and as an amendment to Story 72.1.
- **2026-09-28 (night) — Proposed: the object-storage seam gets its first consumer, Herald's deck
  exports.** Source: the Herald Dream's entry of the same day (the airgapped-decks intake, archived
  at `archive/docs/intake/airgapped_pptx_architecture_specification.md`).
  `src/platform/config/object_storage.py` shipped on 2026-09-10 under CAP-94..97 with no consumer:
  "No existing feature is wired to consume this seam yet -- that is deliberate". AD-1's exception
  leaves the choice of consumer "decided story-by-story". The operator ruled on 2026-09-28 that
  Herald's exports are that consumer, and ruled out bytes in PostgreSQL.
  **What it looks like when real:**
  - A station reaches the store only through the platform seam, from its `django-<station>`
    package or the station API. `src/platform/` never imports `pyforge.*`.
  - Objects are addressed by sha256 and streamed, never loaded whole into a model field.
  - Credentials are secret references (canopy:AD-19).
  - The Helm chart names the bucket and prefix per environment.
  - Local development keeps CAP-96's `platform-object-storage` feature and its `silo` server.
  - A Liquibase changeset carries Herald's metadata table in an allowed schema.
  **Constraints:**
  - The store is consumed and never self-hosted in production.
  - PostgreSQL stays at 17 (fnd:CAP-12).
  - No new process.
  - The capability carries a flag block ([[feature-flag-governance]], same day).
  **Kinships:** [[pyforge-herald]] (same day), CAP-94..97, `spec-pyforge-unifying-strategy` AD-1,
  canopy:AD-19. Owner: steward.
  **Amended 2026-09-28 (night, at the mint):** Herald's metadata table and its Liquibase changeset land
  on Herald's chain, since the table is Herald's; the seam keeps metadata out and stores bytes only.
  → CAP-163 / Epic 74 / Stories 74.1–74.2 (FR-36), specced 2026-09-28.
- **2026-09-28 (night) — Proposed: Warden's fleet scan reaches GitHub Enterprise with host-scoped
  credentials the key inventory holds.** Source: the Warden Dream's entry of the same day (the
  security-scanning intake, archived at `archive/docs/intake/system_architecture_specification.md`).
  The operator ruled that the scan covers the enterprise fleet on GHE, and that a fix PR on a fleet
  repo opens only after the operator approves that proposal.
  **Why this is Steward's:** `steward keys` already owns host-scoped credential resolution (FR-7).
  It delegates to CFE's `_http.auth_headers_for`, which today sends `GITHUB_TOKEN` only to
  github.com. `steward keys` also owns the credential inventory, `.steward/keys-inventory.yaml`
  (FR-5), with age-encrypted rotation.
  **What it looks like when real:**
  - The resolver knows the enterprise host.
  - There are two scoped identities, each an inventory row with rotation: a read credential
    (clone and contents) for the scan, and a PR-draft credential used only to open a proposal the
    operator approved.
  - Deployed pods carry references, not values (canopy:AD-19).
  - Nothing inbound: the scan polls, and no webhook needs a bound public ingress.
  **Constraints:**
  - Secrets never go in CLI flags.
  - The scan never holds a token that writes to a fleet repo.
  - The posture follows [[work-passports-dated-extracts]]: "Security can show no PAT that opens
    their org or writes ours on their behalf".
  - The capability carries a flag block ([[feature-flag-governance]], same day).
  **Kinships:** [[pyforge-warden]] (same day), FR-5, FR-7, canopy:AD-19. Owner: steward.
  **Amended 2026-09-28 (night, at the mint):** the enterprise host stays out of `_http.py`: `keys`
  attaches its own issued enterprise identities, and AD-2 is amended to say so. The pods' secret
  references are wired by the story that deploys the fleet scan.
  → CAP-164 / Epic 75 / Story 75.1 (FR-37), specced 2026-09-28.
- **2026-10-01 — Found: two platform auth controls fail open.** The deferral burn-down of
  2026-09-30 re-checked every open steward deferral against `main` and found two security holes,
  both verified by hand:
  - **Langflow mints a superuser token for anyone.** `config/asgi.py:148` forwards every
    `/langflow/…` request to Langflow's app with no auth gate, and nothing sets
    `LANGFLOW_AUTO_LOGIN=False`, so Langflow's default holds and `GET /langflow/api/v1/auto_login`
    returns a bearer token for the bootstrap superuser (DW-FU-11-1, against CAP-99).
  - **An IdP revocation waits for the next login.** `SOCIALACCOUNT_STORE_TOKENS` is never set, so
    allauth stores no token, `config/authorization/idp_userinfo.py::_access_token_for` always
    returns `None`, and `current_claims` falls back to the login-time claims on every request. The
    only test of that path mocks `_access_token_for`, so it passes (DW-FU-26-1, duplicate
    DW-FU-18-2; Story 49.6's realization of `spec-pyforge-unifying-strategy` CAP-12, and CAP-86).
  **What it looks like when fixed:** Langflow's auto-login is off and its superuser credential
  comes from the environment or a secret, never a default; a request to `/langflow/api/v1/auto_login`
  is refused. allauth stores the IdP's tokens, an expired access token is refreshed, and revoking a
  role at the IdP removes access on the user's next request, proven by a test that does not mock the
  token lookup.
  **Constraints:** no new CAP (both are defects of shipped capabilities); credentials never in code
  or CLI flags (canopy:AD-19); a userinfo failure must not grant access it could not confirm.
  Owner: steward. → Epic 78 / Story 78.1, specced 2026-10-01.
- **2026-10-01 — Found: the dispatch preamble reads the session verdict from the wrong stream.**
  Dispatching Story 78.1 printed `MRS-DISP-049: steward session check reported a non-ok
  session-precondition verdict: }`. Half of that is already specced: the session check misreads
  marshal's seed envelope (CAP-162 / Story 73.1, the 2026-09-28 (later) entry above). The other half
  is not: steward prints a failed duty's report to stderr (`cli.py::main`, a convention several
  duties' tests pin), but marshal's dispatch preamble, written by Story 63.4 (CAP-5), parses only
  stdout and falls back to the last stderr line, which is `}`. Its tests fake the failing report on
  stdout, and nothing on either side pins what the other reads.
  **What it looks like when fixed:** a dispatch's MRS-DISP-049 names the failing preconditions
  (today on the primary checkout: the wire layer declared off and a stale codegraph index, both
  non-ok as AC5 says) instead of `}`. Each side pins the output the other reads: marshal's seed-check
  CLI test pins `result.kit`'s entries, steward's CLI test pins a failing `--json` report on stderr.
  **Constraints:** no new CAP (a defect of CAP-5's dispatch wiring); steward's stream convention
  for a failed duty stays; marshal calls the steward CLI, never imports it. The seed check's literal
  `{{ slug }}` findings on a never-adopted repo are marshal Story 70.1's, already specced.
  Owner: steward. → Epic 79 / Story 79.1, specced 2026-10-01; lands with Story 73.1.
- **2026-10-01 — Found: the chart tests never run in Platform CI.** Every chart invariant carries `requires_helm`
  (skip when `helm` is not on PATH), and the Platform CI `test` job installs only the slim `platform-ci-test` pixi env,
  which has no `kubernetes-helm` (only `platform-dev` does). So 73 helm-gated tests (66 chart invariants, 7 flag
  renders) skip there without a word; only `platform-ci-local` runs them. Five deferrals record the same cause (DW-FU-41-2-4, DW-FU-42-1-5, DW-FU-42-4-2,
  DW-steward-76-1, DW-steward-78-1-3), the newest from Story 78.1's own Langflow-password chart test.
  **What it looks like when fixed:** the CI `test` job has helm, and a chart test that would skip there fails instead,
  so a missing tool can never again read as a pass.
  **Constraints:** no new CAP (a defect of the Platform CI lane, Story 16.1's `platform-ci-test` env); helm stays
  pixi-provisioned (canopy:AD-16), never a runner install; outside CI a missing helm still skips. Operator ruling
  2026-10-01: one of the deferral burn-down's "stop the inflow" changes, run before its Phase 2.
  Owner: steward. → Epic 80 / Story 80.1, specced 2026-10-01.
- **2026-10-01 (later) — Found: every dispatch reports a `token-kit` failure that is not one.** Each `marshal factory dispatch`
  journals MRS-DISP-049 ("steward session check reported a non-ok
  session-precondition verdict: non-ok findings: token-kit, ..."). The kit item behind it is `ccr-store: layer-off`:
  the dispatch worktree's policy leaves the `wire` layer at the repo default `"auto"`, which `marshal seed check` reads
  as off. Marshal's own kit contract makes `ok` and `layer-off` its two silent outcomes (`seed/detect/kit.py`:
  `KitStatus`'s "two silent outcomes"; "the kit is declared-off, not missing"), and the session check says it reuses that verdict, yet it counts `layer-off` as a
  failure (CAP-162's success line, Story 73.1). A warning that fires on every launch teaches everyone to skip
  MRS-DISP-049, which also carries the real kit failures (`missing`, `stale`, `instrument-unavailable`, a seed error).
  **What it looks like when fixed:** a `layer-off` item is reported in the detail and never fails `token-kit` or
  `codegraph-index`; every other non-`ok` status, including one steward does not know, still fails both.
  **Constraints:** no new CAP; CAP-162 is amended (operator ruling 2026-10-01: fix it now, not in Phase 2). Steward
  still shells marshal's CLI and never imports it. Out of scope: `seed check` reading `"auto"` as off where dispatch
  resolves it on for Claude (marshal Story 46.4 has no harness-profile seam there).
  Owner: steward. → Epic 81 / Story 81.1, specced 2026-10-01.
- **2026-10-01 (evening) — Found: the session check's kit remedy changes nothing.** When `token-kit` or
  `codegraph-index` is non-ok, the check prints the remedy `pixi run -e pyforge-guild marshal seed kit`. That command is
  a dry run: it reports "kit: dry-run; re-run with --apply" and leaves a stale codegraph index stale. Followed on the
  primary checkout on 2026-10-01, it fixed nothing; `--apply` resynced the index and the check went green.
  **What it looks like when fixed:** the printed remedy is the command that fixes the finding.
  **Constraints:** no new CAP (a defect of the session check's remedy text, CAP-5 / Story 63.4). Operator ruling 2026-10-01: fix it now.
  Owner: steward. → Epic 82 / Story 82.1, specced 2026-10-01.
- **2026-10-02 — Phase 2 of the deferral burn-down: steward's high deferrals.**
  Re-verified at HEAD: `steward keys` resolves its `_http` bridge at import (a fresh `import pyforge.steward.sync` trips
  it too) and crashes on a missing `age`; the plain-HTTP compose stack drops its secure-only cookies; `steward sync` never
  retries a rate limit and never prints a failed candidate; the chart runs stock `postgres:17`, with no pgvector.
  **Constraints:** operator ruling 2026-10-02: start Phase 2 after the inflow wave. Fix stories, no new CAP, no flag; each
  closes its DW rows on landing. Six already-fixed rows close without a story (DW-FU-11-1, DW-FU-26-1: Story 78.1;
  DW-FU-41-2-4, DW-FU-42-1-5, DW-FU-42-4-2, DW-steward-76-1: Story 80.1).
  Owner: steward. → Epic 83 / Stories 83.1–83.3, specced 2026-10-02.
- **2026-10-04 (later) — Found: the protected-ref list is branch-only and nowhere declared, and a name list cannot
  stop the deletion that lost work.** Story 85.1's hook rule covers branch deletion by name only. Tag deletion,
  `update-ref -d`, `fetch --prune-tags`, `push --mirror` and `rm` of a loop home pass, and 83 of the 98 tips the
  2026-10-04 cleanup left reachable from nothing were under no protected name. The GitHub ruleset that holds the list
  lives only in repo settings; the pre-push gate runs the full preflight on a tag-only push; and `steward workspace
  clean` keeps an unlanded worktree's commits only on a local branch. **What it looks like when fixed:** the roster
  declares the protected refs once, as full refnames with a kind and a scope, and every consumer unions them with its
  own code floor. A ruleset document is rendered from the roster, and a runtime check proves the live rulesets match it.
  The hook denies every deletion form for a listed ref, and any branch or tag deletion whose commits would become
  unreachable. A push the hook can prove carries only `preserve/` or `archive/` tags skips the preflight, journaled.
  `workspace clean` parks unlanded commits as a `preserve/` tag before it removes a worktree. **Constraints:** each new
  `session_denials` entry is a governance act (operator rulings 2026-10-04: the widened protected-ref denial and the
  reachability guard); applying a ruleset is the operator's settings change. Owner: steward. → CAP-165, FR-38,
  Stories 85.2–85.5 (85.1 amended), specced 2026-10-04; marshal twin `spec-pyforge-marshal:CAP-287`.
- **2026-10-04 — Found: the session guardrails let an agent delete protected branches and loop homes.** A
  hand-rolled branch cleanup deleted the eight `~/.bmad-loops/` loop homes, the `loop/*` branches and protected
  `attempt-preserve/*` branches; no session denial covers either. **What it looks like when fixed:** the session hook
  refuses deleting a `loop/`, `attempt-preserve/`, `recover/`, `rescue/` or `main` branch (push, branch, or `gh api`)
  and removing a loop home, naming the sweeper's `--retire` path. **Constraints:** a fix story under CAP-5, no flag;
  adding the `session_denials` entry is the operator's governance ruling of 2026-10-04. → Story 85.1, specced 2026-10-04;
  marshal twin Story 87.1.
- **2026-10-03 (night) — Found: Story 84.4's tests cannot all fail.** It landed by operator ruling with its behaviour
  proved by probes; its fourth review found a false-green production test, a missing `prod` case, a no-marker test that
  does not prove the flag is unread, half declarations config still accepts, and two stale citations. **What it looks
  like when fixed:** every marker test fails with its mutant and config refuses the halves. Fix story, no CAP, no flag.
  Owner: steward. → Story 84.5, specced 2026-10-03.
- **2026-10-03 (Phase 3) — Ruled: steward's deferral decisions.** The operator ruled steward's 15 live NEEDS-DECISION
  entries: 7 fix, 8 close. The fixes land as four module bundles: audit purges recorded and the audit table append-only
  by privilege; audit reads record their scope and the perimeter refuses over-long identities; trusted ingress parses IP
  networks; and sync skips a board item marked GitHub-only (the operator overrode the recommendation to close it,
  amending CAP-60, flagged). Backlog Story 74.2's spec gains the S3 ListBucket requirement.
  Owner: steward. → Epic 84 / Stories 84.1-84.4, specced 2026-10-03.
- **2026-10-06 — Proposed: the estate's environments know which of their libraries can run free-threaded, on every
  platform they target.** Source: the operator's 2026-10-06 note *High-performance Python pipelines in Pixi (Apple
  Silicon & free-threading)* and its verification script (`tools/validate_nogil.py` in the note; not in the tree).
  The question: if an estate environment moved to a free-threaded interpreter (`python-freethreading`; for the
  estate's Python 3.14 the ABI is `cp314t`), which of the libraries `pixi.toml` gives it would keep the GIL off?
  CPython re-enables the GIL at import time for any extension module that does not declare free-threading support
  (with a `RuntimeWarning`, unless `PYTHON_GIL=0` forces it off), so one unready compiled package costs the whole
  process its parallel threads. This is Steward's: it provisions and verifies the estate's pixi environments
  (`steward provision --list / --env / --verify`; § *What it owns*: "pixi environments"), and
  `spec-pyforge-unifying-strategy` governs `pixi.toml`.
  **What the note's script gets wrong here, measured on this tree:**
  - It reads only top-level `[dependencies]` and `[pypi-dependencies]`. This `pixi.toml` declares most packages in
    its 40 `[feature.*.dependencies]` / `[feature.*.pypi-dependencies]` tables.
  - No environment here carries `python-freethreading`, and on a GIL build `sys._is_gil_enabled()` is always
    `True`, so the import probe as written reports every package as "forces GIL on".
  - It runs on one platform. The estate targets three.
  - Conda package names differ from import names far more often than its three-entry map covers, and its 5 s
    timeout is shorter than `pixi run`'s own start-up.

  **What it looks like when real:**
  - **Multi-architecture by construction.** The estate targets `linux-64`, `win-64` and `osx-arm64` (`pixi.toml`'s
    named entry `osx-arm64-min`, macOS ≥ 14.5), and free-threaded builds are published per platform, so readiness
    is a **matrix of package × platform**, never one answer per package. An environment is free-threading-ready on
    a platform only when every package it resolves there is ready there.
  - **Tied to the estate's interpreter, not to a tag.** The free-threaded ABI tag is derived from the Python version
    `pixi.toml` pins: 3.14 gives `cp314t` today, and a move to 3.15 gives `cp315t` with no edit to the generator or
    the probes. Every `cp314t` in this entry is that derivation for today, never a hard-coded value.
  - Per environment, per dependency, per platform, one readiness value with its evidence, at two levels:
    1. **Build availability (cheap, no environment build, all three platforms from one host).** One check (two
       until the 2026-10-07 review):
       - *Metadata match* — retired 2026-10-07: no estate reader keeps per-build `python_abi` data (atlas drops
         `build`, reads `current_repodata.json` only and rejects `3.14t`), so this check needed a new scraper. The
         solve probe subsumes it: the throwaway lock it produces names every `*_cp314t` build and every pure
         `noarch: python` package.
       - *Solve probe:* pixi solves for all three platforms from one host without installing anything. For each
         environment, a throwaway manifest that adds `python-freethreading` to the environment's declared set is
         solved, not installed. A failed solve names the package with no free-threaded build at any solvable
         version; a successful one records which locked packages had to move forward to reach one. This settles
         the version gap the baseline below exposes, per package and per platform.
    2. **Runtime confirmation (expensive, native per platform):** in a throwaway free-threaded environment Steward
       generates on that platform (below), does every extension module the package installs keep the GIL off? A
       `win-64` or `osx-arm64` build cannot be imported on a `linux-64` host, so this runs on each platform
       natively, as `steward provision --free-threading --probe` on an operator machine (ruled 2026-10-07;
       `provision --verify` already means the `environment.yaml` sync gate). How it proves that is
       § *Validation* below.
  - **Level 2 environments are generated, not tracked.** No `python-freethreading` environment exists in
    `pixi.toml` (the lock resolved one by accident; the 2026-10-07 entry below), and tracked ones would grow
    `pixi.lock` (only `-e build` reaches `environment.yaml`, so that objection was wrong). The probe generates its
    manifest at probe time (the environment's declared set plus `python-freethreading`), outside the tracked lock,
    and discards it afterwards. It probes a derived subset, not
    every environment on 3 platforms: each environment whose Level 1 solve succeeded on that platform, filtered
    by `--env` (ruled 2026-10-07: `pyforge-core` has no compiled package, `mcp-host` is linux-64 only and
    `pyforge-guild` cannot solve free-threaded today, so the earlier hand list probed nothing useful).
  - **The report has a named read.** The report names, per platform, the packages that block an environment from
    running free-threaded, with each blocker's direct dependents, so the operator sees what a free-threaded
    environment would cost on each platform before provisioning one. It is read through a steward CLI flag (for
    example `steward provision --free-threading [--env NAME] [--platform P] [--json] [--write]`), human-readable
    by default and JSON for machines; `--write` records a dated snapshot, nothing else is tracked (ruling 1). A
    dashboard view can come later and reads the same JSON.
  - **Blockers have a fix path.** A blocker with no free-threaded build on conda-forge (today `pyyaml`,
    `markupsafe` and `orjson` lead the list) is remediation work for [[pyforge-mason]] and the `conda-forge-expert`
    skill, in three classes (review 2026-10-07): conda-forge's `python314t` migrator is long-term and opt-in by
    allowlist, so most blockers need a pinning-feedstock allowlist entry before the bot ever opens the feedstock
    PR; an allowlisted feedstock needs its migrator PR merged; and the estate's own factory never builds a `t`
    variant (`conda_build_config.yaml` `is_freethreading: [false]`; `recipes/orjson/recipe.yaml` has
    `skip: is_freethreading`). The report names the class with the package and platform. Opening a feedstock,
    staged-recipes, pinning or upstream PR still takes the operator's explicit ask.

  **Integration and self-maintenance** — retired by the 2026-10-07 review (rulings 1 and 2 below; the review
  file gives each mechanism's reason): the tracked data file `docs/reference/free-threading-readiness.yaml`, the
  library-catalog readiness notes, the `free-threading-readiness-check` staleness detector, the marshal Story
  22.14 rule, and the scheduled Level 2 matrix. What stays: the read computes from `pixi.lock` and the channel
  every time it runs, so nothing tracked can go stale; `--write` records a dated snapshot; a new channel build
  shows on the next run with no dependency change; Level 2 evidence lives in `.steward/` and
  [[pyforge-doctor]] reports evidence older than its threshold; the scheduled matrix returns as a `backlog`
  story blocked on `.github/actions-policy.toml` (`enabled = false` today) and on pixi reaching the macOS and
  Windows runners.

  **Validation (proving GIL-free, not only installable).** A `cp314t` build only means a package can be installed
  in a free-threaded environment; whether it keeps the GIL off is decided at import time by each extension module.
  So readiness is a ladder of named evidence, and nothing is called GIL-free without proof:
  1. **One status per package × platform × build, each tied to its evidence.** The build string, not the version,
     names the exact artifact the evidence is about. The statuses: `not-installable` (no free-threaded build at any
     version the environment can solve to); `abi3` (built against the stable ABI: `_python_abi3_support` depends
     on `python-gil`, and the stable ABI reaches free-threaded builds only with 3.15's `abi3t`, PEP 803; 35 names
     in the lock today, 6 of them in `pyforge-guild`, so Mason is never sent after a `cp314t` build of one;
     added 2026-10-07); `installable` (Level 1 only: a free-threaded build exists at a
     solvable version, and the solve probe records whether the lock's version must move forward to reach it;
     nothing proven at import); `gil-free` (Level 2 proved every extension module keeps the GIL off);
     `re-enables-gil` (names the exact module that turned it back on); `import-error` (the build is broken under
     free-threading); `pure-python` (inherits the interpreter's state); `unassessed` (Level 1 cannot reach a
     verdict from the data it reads: a PyPI sdist built locally, a compiled PyPI wheel it has not matched, or a
     package from a channel other than conda-forge). An `unassessed` row is listed, never counted as ready or as
     blocked, so a gap shows instead of disappearing. The report and the library catalog say `gil-free` only where
     Level 2 evidence exists for that platform and build.
  2. **Level 2 is per extension module, not per package.** A top-level import misses extensions a package loads
     lazily (`numpy.random._pcg64`, `pandas._libs.*`), and once the GIL comes back the run cannot say which module
     did it. The probe walks the package's installed extension files (`*.cpython-314t-*.so` on Linux and macOS,
     `*.cp314t-win_amd64.pyd` on Windows) and imports each in a fresh interpreter. It records warnings rather than
     raising them, because a raised warning would make `re-enables-gil` look like `import-error`: it captures
     CPython's own warning ("The global interpreter lock (GIL) has been enabled to load module 'X'") and reads
     `sys._is_gil_enabled()` after the import. The probe environment never sets `PYTHON_GIL=0` (or `-X gil=0`),
     which would force the GIL off and hide the result. A package is `gil-free` only when every one of its extension
     modules passes. Import names come from the installed files and the package's own metadata (`top_level.txt`,
     conda `site-packages` listings), never a hand-kept map.
  3. **An environment-level probe is the final verdict.** In the generated free-threaded environment, import the
     environment's whole declared set together and assert the GIL is still off and no GIL warning fired; this
     catches interactions the per-module probes cannot. An environment is free-threading-ready on a platform only
     when this probe passes there.
  4. **An opt-in thread-safety smoke rung for a short curated list** (for example `numpy`, `pandas`, `pyarrow`):
     a small selection of each project's own tests run under `pytest-run-parallel`, the ecosystem's plugin for
     free-threaded testing. GIL-free proves an extension declares free-threading support, not that it is free of
     races; this rung reports, it never gates.
  5. **Evidence is auditable, ages, and never blocks a bump.** Every `gil-free` or `re-enables-gil` record carries
     the package version, build string, platform, runner and date. When the lock moves a package to a new build,
     the generator demotes its `gil-free` or `re-enables-gil` row to `installable` (or `not-installable`) and keeps
     the old evidence as history, until the next Level 2 run proves the new build; a version bump reds nothing.
     The staleness detector reds only a `gil-free` claim with no Level 2 evidence behind it for that build (a hand
     edit), and [[pyforge-doctor]] reports evidence older than its threshold.

  Acceptance examples for this section: in a `cp314t` environment on each platform, `numpy` reaches `gil-free` with
  every extension module passing; a deliberately unready test extension yields `re-enables-gil` naming that module;
  a lock bump of a `gil-free` package demotes it to `installable` at regeneration and reds nothing; and no
  `installable` row from the baseline below is promoted to `gil-free` without such a run.

  **Open rulings (operator, before `bmad-spec`) — ruled 2026-10-07 after the independent review:**
  1. **Does the staleness detector block or warn?** Blocking (red in `detectors-ci`) makes every lock change carry
     a network-bound regeneration in the same PR. Warning lets the data trail the lock until the next scheduled run.
     **Ruled: dissolved.** Level 1 is computed on demand; there is no tracked file and no detector. (The review
     found `detectors-ci` advisory unless a step is dedicated, and the analogous WARN `pixi-env-matrix-stale`
     source stale on the day.)
  2. **How do scheduled Level 2 results reach the tracked file?** Either the scheduled run opens a PR with the
     regenerated file when its results changed, which keeps one reviewable source of truth in git; or the results
     live in a steward or atlas data store and the tracked file keeps only a summary that points at it.
     **Ruled: operator-run, PR-landed.** `--probe` runs natively on the operator's machine and its dated evidence
     file lands by an ordinary PR; a scheduled matrix is a later story blocked on `.github/actions-policy.toml`
     (`enabled = false`) and on pixi reaching the macOS and Windows runners.
  3. **Which environments does Level 2 probe?** The proposed subset is `pyforge-core`, `pyforge-testing-kit`,
     `mcp-host` and `pyforge-guild`; confirm it, or name a different list.
     **Ruled: derived, not declared.** Every environment whose Level 1 solve succeeds on that platform, filtered
     by `--env`.
  4. **(New, from the review) What happens to the free-threaded interpreter already in the lock?** **Ruled: pin
     `python-gil` estate-wide now**, as a fix story under the existing provision capability, with a lock
     meta-test; free-threaded interpreters then exist only in generated probe environments.

  **Baseline snapshot (2026-10-06), the seed for acceptance examples.** This section is dated and will go stale.
  At `bmad-spec` time its detail moves into the Spec as acceptance data, and this section shrinks to a short
  summary; a Dream trim waits for its Spec. A one-off Level 1 run (scratch scripts, not in the tree) over
  `pixi.lock` as last changed in `acdd200200` and conda-forge's `current_repodata.json` for each platform, fetched
  2026-10-06, Python 3.14 free-threaded (`cp314t`) only. It counts compiled Python-extension conda packages (a
  `python_abi` dependency) per environment and platform. Interpreter packages (`cpython`, `python-gil`) are
  excluded, because switching to `python-freethreading` replaces them. Pure-Python packages (843 in the lock, 228
  of them direct) need no free-threaded build and are not counted. **PyPI packages are not in these counts.** Today
  the lock's only platform-specific PyPI wheel is `sqlite_vec` 0.1.9 (`py3-none-<platform>`, in `default`,
  `pyforge-foundry-full`, `pyforge-guild` and `pyforge-foundry-full-stack`, 10 environment-platform pairs). It ships
  a SQLite loadable extension, not a CPython extension module, so it cannot re-enable the GIL; a future
  `cp314`-tagged wheel or sdist would be `unassessed` until matched. **The match is by package name, not by locked
  version:** `current_repodata.json` holds only each package's newest builds, so "ready" below means a `cp314t`
  build of the package's current release exists. For 28 of the name-ready packages on `linux-64` (22 on `win-64`,
  24 on `osx-arm64`) the locked version has no `cp314t` build in that file, for example `psycopg2` 2.9.10 (locked)
  against 2.9.13, `pydantic-core` 2.46.5 against 2.49.0, `pyarrow` 24.0.0 against 25.0.0 on `win-64`. Either an
  older `cp314t` build exists in the full repodata, or a free-threaded solve would have to move those packages
  forward; the solve probe settles which, per version.
  - **Estate-wide:** of the compiled packages resolved per platform, `linux-64` 91 of 154, `win-64` 73 of 120,
    `osx-arm64` 83 of 137 publish a `cp314t` build. Of the 41 direct compiled dependencies, 21 are ready wherever
    they are used (among them `numpy`, `pandas`, `matplotlib-base`, `pillow`, `lxml`, `psycopg2`, `zstandard`,
    `uvloop`), 2 are partial (`pyarrow` / `pyarrow-all`, no `osx-arm64` build) and 18 are ready nowhere (among them
    `pyyaml`, `orjson`, `onnxruntime`, `chromadb`, `apsw`, `pymupdf`, `hiredis`).
  - **`pyforge-guild`:** 8 of 31 compiled packages block on `linux-64` and `osx-arm64`, 9 on `win-64` (`pywin32`).
    `headroom-ai` and `orjson` (direct), `onnxruntime` ← `magika`, `protobuf` ← `onnxruntime`, `tokenizers` ←
    `transformers`, `pyyaml` ← `bmad-loop` / `copier` / `pre-commit` / `huggingface_hub` / `headroom-ai`,
    `markupsafe` ← `jinja2`, `ukkonen` ← `identify`.
  - **`platform-dev`:** 24 of 71 block on `linux-64`, 22 of 67 on `osx-arm64` (no `win-64` environment). Clusters:
    the vector / LLM stack (`chromadb` → `grpcio`, `onnxruntime`, `pulsar-client`, `tokenizers`, `orjson`;
    `litellm` / `opik` → `fastuuid`, `tree_sitter`), Django / Celery (`daphne` → `autobahn` → `py-ubjson`; `celery`
    → `billiard`; `django-compressor` → `rcssmin` / `rjsmin`; `hiredis`), Azure auth (`azure-identity` →
    `msal_extensions` → `portalocker`), data (`dlt` → `pendulum`; `pdfplumber` → `pypdfium2`; `openlayer` →
    `pyarrow` on `osx-arm64`).
  - **Closest environments:** `pyforge-core`, `pyforge-testing-kit` and `mcp-host` have no blocker (and the
    tracked lock already resolves `pyforge-testing-kit` on `osx-arm64` to `cp314t`; the 2026-10-07 entry); the station
    environments `pyforge-ci`, `detectors`, `pyforge-marshal`, `pyforge-mason`, `pyforge-doctor`, `pyforge-herald`
    and `pyforge-steward` have 1-3. **Furthest:** `local-recipes` (44-46), `pyforge-foundry-full` (27-30).
  - **Highest-leverage blockers** (environments affected, of 36): `pyyaml` (31), `markupsafe` (23), the conda tooling
    set `conda` / `menuinst` / `libmambapy` / `pycosat` (14 each), `pywin32` (13), `orjson` and `protobuf` (11 each).
  - **Acceptance use:** given the same lock and repodata, the Level 1 generator reproduces these blocker sets and,
    run name-level, these counts (the per-environment totals also leave out `python` itself, a step applied by hand
    after the run, so the generator's exact figures become the reference); run version-level, it reports the
    version gap above as its own finding. The report names each blocker's direct dependents, as above. These are
    Level 1 facts only: a `cp314t` build makes a package installable in a free-threaded environment, not proven
    GIL-free.

  **Constraints:**
  - Informational until the operator rules otherwise: readiness is reported, and it gates nothing. It never feeds
    `warden scan`'s verdict. The staleness detector checks only that the data is current, never what it says.
  - Level 1 needs no environment build; its solve probe solves and never installs. Level 2 builds a throwaway
    free-threaded environment per platform, so it is opt-in and never part of the default `provision` path.
  - Engines are consumed, not authored: the one engine is pixi's own solver (`pixi lock` on a throwaway
    manifest); no new channel scraper and no atlas reader, since none keeps per-build data (review 2026-10-07).
  - The note's single-thread penalty figure for free-threaded builds (2-10%) is its own claim, unmeasured here;
    it is context, not an acceptance criterion.

  **Not this Dream:** the note's Numba / vectorisation guidance is coding practice for a skill or doc, not a station
  capability. The note's "action plan for LLMs" is not adopted as instructions. The note's BLAS advice is a
  performance question, not a GIL question, so it is its own entry (the next one), linked here only through thread
  oversubscription.

  **Kinships:** [[pyforge-atlas]] (conda-forge package data), `spec-pyforge-unifying-strategy` (governs
  `pixi.toml`), [[pyforge-marshal]] (`spec-library-catalog-manifest-sync` governs the library catalog and
  `llms-full-check`; Story 22.14's cross-surface rule table), [[pyforge-doctor]] (`spec-pixi-candidate-currency`
  watches the same lock for currency; ageing of Level 2 results), [[pyforge-mason]] (feedstock remediation of
  blockers through `conda-forge-expert`; no external PR without the operator's explicit ask), the next entry (BLAS
  per target). Owner: steward. → reviewed 2026-10-07 (the four rulings above;
  `planning-artifacts/research/free-threading-readiness-dream-review-2026-10-07.md`); next is `bmad-spec` when
  the operator says so (the readiness-read CAP and the native-evidence CAP, both on `spec-pyforge-steward`),
  with the `python-gil` fix story first.
- **2026-10-06 — Proposed: each target platform names its BLAS, and free-threaded workloads do not oversubscribe
  it.** Source: the same operator note, split out of the free-threading entry above during its review, because
  BLAS choice is a performance question, not a GIL question. Today `pixi.toml` pins no BLAS implementation; each
  environment takes whatever the solver picks on each platform.
  **What it looks like when real:**
  - **One BLAS choice per target.** The note's advice is `osx-arm64`-only: bind `libblas` / `liblapack` to the
    `*accelerate*` build. The estate's version names one choice per target, for example Accelerate on
    `osx-arm64` and an OpenBLAS or MKL choice on `linux-64` and `win-64`, expressed per target in `pixi.toml` and
    checked by `provision --verify`.
  - **No oversubscription under free-threading.** With the GIL off, N Python threads that each call a multithreaded
    BLAS can start N × M native threads. The policy names a thread-count default per BLAS for free-threaded
    workloads (`OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS`, `VECLIB_MAXIMUM_THREADS` for Accelerate), so moving an
    environment to a free-threaded interpreter does not slow it down by over-committing cores.

  **Constraints:**
  - A BLAS pin is per target and never breaks a platform's solve; a platform whose BLAS choice cannot solve
    reports it rather than pinning around it.
  - The note's performance figures (2x-6x Accelerate speedups) are its own claims, unmeasured here; they are
    context, not acceptance criteria.

  **Kinships:** the free-threading entry above (oversubscription), `spec-pyforge-unifying-strategy` (governs
  `pixi.toml`). Owner: steward. → awaiting operator review, then `bmad-spec` (its own CAP on
  `spec-pyforge-steward`, separate from the free-threading CAP; after the readiness-read CAP, since its only readiness tie is
  the probe environment inheriting the thread defaults — review 2026-10-07).
- **2026-10-07 — Reviewed (independent): the free-threading entry re-shaped to one on-demand read.** Reviewer: a
  session outside the one that wrote the entry; the record is
  `planning-artifacts/research/free-threading-readiness-dream-review-2026-10-07.md`. Five facts the entry did not
  know: (1) the tracked lock already resolves `pyforge-testing-kit` on `osx-arm64` to
  `python-3.14.7-h6f66cd8_6_cp314t` with `cffi` and `cryptography` as `cp314t` builds, because that feature pins no
  `python` and nothing in `pixi.toml` pins `python-gil` (in the lock since 2026-08-14; the red-team's D-5 of
  2026-09-02 and Story 44.2 are the prior art); (2) no estate reader keeps per-build `python_abi` data, so the
  metadata match needed a new scraper — the solve probe subsumes it; (3) `.github/actions-policy.toml` has
  `enabled = false` and no workflow runs pixi on macOS or Windows, so a scheduled matrix cannot run today;
  (4) `detectors-ci` is advisory unless a step is dedicated, and the analogous WARN `pixi-env-matrix-stale`
  source is stale on the day; (5) abi3 packages (`_python_abi3_support` depends on `python-gil`; PEP 803 brings
  `abi3t` only in 3.15) can never run on 3.14t — 35 names in the lock, 6 in `pyforge-guild` — so the ladder gains
  an `abi3` status. Smaller corrections: 35 environments, not 36 (`default` aliases `pyforge-guild`); `mcp-host`
  is linux-64 only; `pyforge-core` has no compiled package; only `-e build` reaches `environment.yaml`; blocker
  remediation is a pinning-feedstock allowlist entry or a migrator PR, and the estate's own factory skips `t`
  variants (`is_freethreading: [false]`, `recipes/orjson/recipe.yaml`); PEP 779 makes 3.14's free-threaded build
  officially supported, at a 5-10 % single-thread cost per the release notes. **Rulings (operator, 2026-10-07):**
  the first CAP is an on-demand decision read, no environment moves; Level 1 is computed, never tracked; Level 2
  is operator-run and PR-landed; `python-gil` is pinned estate-wide now as a fix story. **Shape for `bmad-spec`:**
  the readiness-read CAP (`steward provision --free-threading`, behind a flag, `pixi lock` on a throwaway
  manifest as the one engine, statuses `not-installable` / `abi3` / `installable` / `pure-python` / `unassessed`,
  a frozen JSON schema, gates nothing); the native-evidence CAP (`--probe`, `.steward/free-threading-evidence.yaml`,
  doctor ages it as a warn-only twin, the scheduled matrix a `backlog` story blocked on the policy flip); the
  `python-gil` fix story (pin, relock, lock meta-test, the stale `>=3.14.6` / `3.12.*` lines in
  `docs/reference/library-llms-full.md`) under the existing provision capability; the BLAS entry its own CAP after
  the readiness read. Retired from the entry above and summarised in place: the metadata-match reader, the tracked data file,
  the staleness detector, the marshal rule, the catalog readiness notes, the bot-PR / data-store question, the
  hand-edited probe subset. **Where free-threading would pay (asked 2026-10-07):** nowhere yet — in-process
  thread parallelism is almost absent (doctor, scribe and steward have none; `scripts/detectors.py` fans out by
  subprocess), the native data engines already release the GIL, and `pyyaml` / `markupsafe` are not in the
  conda-forge `python314t` migration at all; `pyforge-guild`, the one runtime environment, is the destination
  the read measures against, not a move to make. Owner: steward. → `bmad-spec` when the operator says so.

- **2026-10-07 — Proposed: the gates use every core.** Source: the operator's 2026-10-07 question, asked after the
  free-threading review above: what makes `pyforge-guild` foundationally able to use every CPU core, to cut wall time
  and token cost? The review's answer, measured on this tree, is that the cores are there and idle: the estate's own
  gates run one thing at a time, and a fresh workspace spends most of a gate run rebuilding environments.
  Free-threading is the last lever, not the first. This entry orders three capabilities; the third is the readiness read already
  ruled above.
  **What is measured (2026-10-07, this tree, a 16-core host):**
  - Every station test task is a plain `pytest … -q`: 29 `cmd = "pytest …"` tasks, none with `-n`. `pytest-xdist`
    is declared only in `feature.local-recipes` (`pixi.toml:2269`); no station environment carries it, so the
    station test features gain it in the same story. The eight station suites run serially inside `pr-preflight`.
  - `pr-preflight` and `pyforge-station-tests` are `depends-on` chains, and pixi runs `depends-on` legs one after
    another: two `sleep 3` legs behind one task take 6.0 s wall (probe manifest, 2026-10-07). A green local run
    therefore costs the sum of every leg.
  - `scripts/detectors.py` launches each detector with `subprocess.run` in a loop (`:408`) and threads the doctor
    sources through `_DOCTOR_SOURCE_TASKS` the same way; no pool. `detectors-ci` is the first leg of `pr-preflight`.
  - A fresh workspace builds every station environment before a single test runs: 11 environments, 02:05 → 02:47 on
    2026-10-07, dominated by `pixi-build-python` compiling the nine `pyforge-*` path packages once per environment.
    The whole pre-push run took 45 minutes under a load of 26; the longest single suite is a fraction of that.
  - In-process thread parallelism is almost absent: doctor, scribe and steward have none; warden fans its engines
    out in a `ThreadPoolExecutor` (`cli.py:1347`, I/O-bound); marshal's threads are an OIDC callback and a progress
    ticker; mason's forward subprocess pipes; atlas's is an HTTP fetch pool. Nothing CPU-bound in pure Python runs
    on more than one core today, so a free-threaded interpreter would change nothing until such code exists.
  **What it looks like when real** (three capabilities, in this order; each its own CAP on `spec-pyforge-steward`):
  1. **Parallel gates.** The legs of `pr-preflight` and `pyforge-station-tests` run concurrently across cores, each
     station suite in its own environment, with the verdict still read from exit codes, never a pipe. Each station
     suite runs under `pytest -n auto` where its tests are process-safe, with `pytest-cov` combining so the
     per-station coverage floors (`scripts/coverage_gates_ci.py`, each in its own environment) still hold. The
     detectors runner and the doctor-source leg run through a process pool sized to `os.cpu_count()`, output
     captured per detector and printed in registry order so the sweep reads as it does today. Acceptance: on the
     16-core host a fresh-workspace `pr-preflight` finishes in roughly the longest leg plus environment builds, with
     the same verdict and the same registry gaps as the serial run; a deliberately failing detector still reds the
     sweep; a suite that is not process-safe is listed by name and runs serially rather than being skipped. The
     runner stays one script with one exit-code domain (steward's `pre_push_preflight.sh` calls it; marshal's
     `dispatch_verify` legs can call the same entry point). The detectors runner is governed by doctor's Spec among
     others, so its pool is a doctor story (twin) and the preflight fan-out is steward's.
  2. **Environment reuse.** A workspace does not rebuild the nine station packages per environment. Two shapes for
     the operator to choose between at `bmad-spec`: (a) `steward workspace start` offers the primary checkout's
     already-built `.pixi/envs` to the worktree when its `pixi.lock` is byte-identical (pixi's
     `detached-environments` keys on the manifest path, so it does not share across worktrees by itself); or (b) the
     test features install the station packages as editable `pypi-dependencies` while the conda build stays for the
     foundry SBOM (fnd:CAP-12 chose pixi-build conda packages deliberately, so (b) is a ruling, not a default).
     Acceptance: a second workspace's `pr-preflight` spends under two minutes on environments when its lock matches
     the primary's; a lock change still builds. Never a hand-copied environment, never a `pip install -e` outside
     the manifest.
  3. **The free-threading readiness read**, as ruled in the 2026-10-06 entry and its 2026-10-07 review: measured
     against `pyforge-guild`, a read and not a move, after 1 and 2 land. Its blockers in the guild today:
     `headroom-ai` and `orjson` direct; `onnxruntime` and `protobuf` through `magika`; `tokenizers` through
     `transformers`; `pyyaml` through bmad-loop, copier, pre-commit and huggingface_hub; `markupsafe` through
     jinja2; `ukkonen` through identify; `pywin32` on win-64; six abi3 (`cryptography`, `hf-xet`, `watchfiles`,
     `wcwidth`, `ast-serialize`, `python-abi3`). `magika → onnxruntime → protobuf` and `transformers → tokenizers`
     are heavy and worth questioning as guild dependencies on their own; dropping them removes blockers and
     shrinks the runtime environment.
  **Token cost is a separate axis.** Cores do not change tokens. What does: the realized token-economy layers
  (`spec-marshal-token-economy`, Wave 1 of 2026-09-30) and fewer verify-fix turns, which capability 1 buys by
  shortening every gate a dispatch waits on.
  **Carried for `bmad-spec`** (from the 2026-10-07 review,
  `research/free-threading-readiness-dream-review-2026-10-07.md`, not restated in the entries above):
  - `ProvisionDuty.run` resolves flags in a fixed precedence (`provision.py:1668-1692`) and `--env NAME` alone
    installs (`:1588-1600`); a new `--free-threading` flag sits above `--env`, or `--free-threading --env X` installs
    X. `_PROVISION_HELP` and `tests/unit/test_provision_plugin.py:299` pin the flag list; the duty count (25) is
    untouched by a flag. The report's JSON schema ships frozen under `src/pyforge/steward/data/` (the doctor and
    warden shape, additive changes only).
  - At CAP mint: re-stamp brief, PRD, spine and epics to the mint date in the same commit (the 2-day
    `chain-currency` gate fires on the memlog touch alone); add the `pyforge-steward:CAP-<n>` row to
    `docs/foundry/capability-ledger.yaml` (mode `rebuild`); a flag block on every `type: feature` story (rule date
    2026-09-28), none on the `python-gil` fix; never cite an unminted CAP by number in `research/` or `.memlog.md`
    (`ad-citation-check` reds it).
  - `python-gil` pin sites: `[feature.python.dependencies]` (`pixi.toml:36`) and `[dependencies]` (`:2443`); the
    env-scoped pins at `:190, 359, 380, 411` inherit or restate it. Lock meta-test: no tracked environment resolves
    `python_abi * *_cp314t` on any platform. The accidental `pyforge-testing-kit` / osx-arm64 case
    (`pixi.lock:19643-19665`) is the acceptance example that must flip.
  - Readiness-read acceptance seeds: the lock-reproduced counts (compiled names per platform linux-64 153,
    osx-arm64 136, win-64 119; `pyforge-guild` 31 on every platform; `pyforge-core` 0; 35 abi3 names, 6 in the
    guild); `cryptography` on linux-64 as the abi3 case (and its `*_cp314t` variant on osx-arm64 as the
    cp314t-specific escape hatch); `mcp-host` reporting linux-64 only; `sqlite_vec` as the one platform-specific
    PyPI wheel (`unassessed` if it ever ships a `cp314` tag). The review's two reproduction scripts regenerate these.
  - abi3 mechanics: `_python_abi3_support-1.0` depends on `cpython` and `python-gil` (`pixi.lock:32653-32658`), so
    an abi3 package is unsolvable under `python-freethreading` by construction; PEP 803's `abi3t` arrives with 3.15.
    conda-forge's `python314t` migrator is `longterm`, allowlist-only, capped at 20 open PRs and depends on the
    `python314` migrator; `pyyaml`, `markupsafe`, `pyarrow`, `protobuf`, `tokenizers`, `numpy`, `pandas`,
    `psycopg2` and `pydantic-core` were not in it on 2026-10-07; `onnxruntime` had a dirty PR (#210, 2026-09-18).
  - Doctor twin for Level 2: evidence ageing, warn-only, the `DUE_FOR_VERIFICATION_STALENESS_DAYS` shape.
  **Open rulings (operator, before `bmad-spec`):** (1) environment reuse shape, (a) shared built environments or
  (b) editable test installs beside the conda build; (2) whether `-n auto` is the default for every station suite
  or opt-in per suite with a named process-safety reason; (3) whether the detectors-runner pool is minted on
  doctor's chain first or lands as the steward story's twin.
  **Constraints:** verdicts come from exit codes, never pipes; the parallel runner changes no detector's own exit
  domain and no finding code; environment reuse never bypasses the lock; nothing here moves an environment to a
  free-threaded interpreter. **Kinships:** [[pyforge-doctor]] (`scripts/detectors.py` and the doctor sources),
  [[pyforge-marshal]] (`dispatch_verify` legs, `spec-marshal-token-economy`), `spec-pyforge-unifying-strategy`
  (governs `pixi.toml`), `spec-coverage-gate-independence` (the floors stay per station, in that station's
  environment), the two 2026-10-06 entries and the 2026-10-07 review above. Owner: steward. → awaiting the three
  rulings, then `bmad-spec` (three CAPs on `spec-pyforge-steward`, in the order above).
- **2026-10-07 (tooling gaps) — Found: three steward tools fail the agent that follows them.** Measured on
  `b364823896`. (1) **`platform-ci-local` has no lock.** `scripts/platform-ci-local.sh` takes fixed ports
  (`PLATFORM_CI_LOCAL_PG_PORT` 15432, `PLATFORM_CI_LOCAL_REDIS_PORT` 16379) and one fixed work dir
  (`${TMPDIR:-/tmp}/platform-ci-local`). Its `start_services` first runs `stop_services`, which stops the PostgreSQL
  and kills the Redis whose data and pid files sit in that dir, then deletes the data dir; `results.tsv` is truncated
  at start. Marshal's dispatch verification runs `pixi run -e pyforge-guild platform-ci-local -- --test` for any story
  that touches `src/platform/` (marshal Story 22.14's rule table, MRS-GATE-015). On 2026-10-07 the warden 14.2 and
  steward 74.2 landings, both touching `src/platform/config/`, ran it at once and both came back `skipped-unverified`;
  each passed when re-run alone. (2) **The session hook names commands that do not exist.** In
  `docs/governance/guild-roster.json` `session_denials`, the `protected-ref-deletion` and `unreachable-ref-deletion`
  reasons send the agent to `python scripts/worktree_sweep.py --retire <branch>`, and the second also to
  `pyforge marshal preserve tag`. The sweeper's parser rejects `--retire` (exit 2, "unrecognized arguments"), and no
  CLI registers `preserve`: both forms are marshal Stories 87.1 and 87.3, still `backlog`. An agent that follows the
  hook's own advice fails. (3) **No non-interactive verb drops a dead workspace record.** On the primary checkout,
  34 of the 38 rows in `.steward/workspaces.yaml` name a worktree and a branch that no longer exist
  (`worktree_sweep.py` and hand cleanup removed them), and `steward workspace ls` lists all 38 as open.
  `steward workspace clean <slug>` asks only on a TTY and records every other caller as `declined`. `--merged-only`
  cannot run `merge-base` on a missing branch, so CAP-155 reports each such row as an error and keeps it, and every
  fleet `clean --merged-only` now exits non-zero. Where `clean` does remove a workspace, it writes a `.landed.txt` note
  or a tarball; the operator ruled on 2026-10-06 that an abandoned scratch workspace is deleted outright: no archive,
  no tarball, no preserve tag. **What it looks like when fixed:** two overlapping `platform-ci-local` runs never share
  ports, a work dir or a container, so each reports its own verdict; every command a session denial names as the
  sanctioned form exists, and a test over the roster proves it; `steward workspace clean` has a non-interactive form
  that deletes a workspace git proves landed (worktree, local branch and record, nothing archived) and drops a record
  whose worktree is already gone, and refuses an unmerged or dirty one, naming why. **Constraints:** fix stories, no
  new CAP, no flag. The `session_denials` matcher list does not change, only the text of two reasons: adding or
  changing a denial is a governance act, and the operator rulings of 2026-10-04 stand. Archive-not-delete (CAP-107,
  CAP-155, CAP-157) still holds for the default `clean` and `--merged-only`; the new form deletes only what git proves
  landed or what is already gone. Owners `spec-pyforge-steward` CAP-152 (`platform-ci-local`, a task a station shells
  to), CAP-165 with CAP-5 (the session hook's reasons) and CAP-107 / CAP-108 (workspace clean and its bookkeeping).
  → Stories 63.7, 85.6 and 13.5, specced 2026-10-07; 63.7 and 13.5 reopen Epics 63 and 13.
- **2026-10-08 (denial probe) — Found: Story 85.6's form check stamps the real spec-surface baseline.** Measured on
  `488837c504`. `tests/scripts/test_session_denial_forms.py` learns whether a script's parser accepts the flags a
  `session_denials` reason names by running the script: `_script_accepts_argv` (`:109`) runs
  `[sys.executable, script, *argv]` with `cwd=REPO_ROOT` and counts the argv accepted unless the output says
  `unrecognized arguments` or `invalid choice:`. The `spec-surface-bare-write-baseline` reason
  (`docs/governance/guild-roster.json:374`) names `python scripts/spec_surface_check.py --write-baseline --spec
  <project>/<spec>`, which `_PLACEHOLDERS` (`:30`) fills in as `pyforge-steward/spec-pyforge-steward`. So
  `test_live_roster_session_denial_forms_resolve`, `test_broken_retire_form_in_reason_fails` and
  `test_historical_roster_with_retire_and_marshal_preserve_fails` each run a real scoped stamp of steward's Spec in
  whatever checkout runs the scripts suite: `pyforge-doctor-scripts-test`, and `pr-preflight`'s leg of it
  (`pixi.toml:1592`), which the `pre-push` hook runs. In a fresh worktree of `488837c504`, one run of the first test
  rewrote `scripts/.spec-surface-baseline.json` from 1,073,738 to 1,075,879 bytes (only the
  `pyforge-steward/spec-pyforge-steward` entry: its memlog hash and 35 file hashes) and left the `.lock` sidecar. It was
  first seen on 2026-10-08 during marshal Story 69.1's fix, when the file's mtime moved after each of those tests. A
  `git add -A` after a local test run commits a stamp nobody reconciled. The same probe runs the whole body of any
  script whose parser accepts the argv, and counts a script that crashes before it parses as accepted. **What it looks
  like when fixed:** the check decides whether a parser accepts the argv without running the script's body. A bootstrap
  stops the process at the first successful top-level parse, a rejection still fails naming the flag, a script that
  does not use argparse is reported unprobeable and never run, and the scripts suite leaves the baseline
  byte-identical. **Constraints:** a fix story, no CAP, no flag, test code only. The roster, the hook and
  `spec_surface_check.py` do not change, and no reason text moves. Owner `spec-pyforge-steward` CAP-165 with CAP-5
  (Story 85.6's check). → Epic 85 / Story 85.7, specced 2026-10-08.
- **2026-10-08 (preflight scratch) — Found: every preflight lane's temp dir is inside the checkout.** Measured on
  `21141248ca`; the preflight and the four tests below are unchanged at `09bdfcf17b`. Story 71.3 gave each lane its own
  scratch, and put it in the repository: `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py` sets
  `RUN_SCRATCH_RELATIVE = Path(".steward") / "preflight"` (`:35`), `run_preflight` makes
  `repo_root / RUN_SCRATCH_RELATIVE / run_id` (`:447`-`:448`), and `_run_lane_in_pool` (`:300`) gives each lane
  `<run-id>/<lane>/` and `<run-id>/<lane>.log` (`:320`-`:321`). `_lane_scratch_env` (`:165`) exports that directory as
  `TMPDIR` (`:171`) and `COVERAGE_FILE` (`:172`) and appends `--basetemp=<lane>/pytest-basetemp -o
  cache_dir=<lane>/pytest-cache` to `PYTEST_ADDOPTS` (`:174`-`:175`). So every pytest `tmp_path` a lane creates sits
  inside a git work tree. Four tests in `tests/scripts/` need a `tmp_path` that is not in one, because `git` run
  there must fail: `test_cfe_rebuild_guard_check.py::test_main_exit_2_git_log_fails` (`:1087`),
  `test_flag_inventory.py::test_a_git_checkout_whose_tracked_files_cannot_be_listed_exits_2` (`:876`),
  `test_fleet_picture_baseline_drift_attention.py::test_primary_checkout_staleness_silent_on_missing_repo` (`:548`)
  and `test_mason_cfe_surface_check.py::test_mason_commits_returns_none_when_git_log_cannot_run` (`:411`). Inside the
  checkout, `git` finds the enclosing work tree and succeeds. `pixi run --frozen -e pyforge-ci
  pyforge-doctor-scripts-test` passed (1246 passed, 20 skipped, 91.5 s); the same task with the lane's `TMPDIR`,
  `PYTEST_ADDOPTS` and `COVERAGE_FILE` pointed under `.steward/preflight/repro/` failed those four (4 failed, 1242
  passed, 20 skipped, 177.6 s). The fleet-picture test fails only when the enclosing branch is behind `origin/main`, and on the way it
  runs a live `git fetch origin` in the pushing checkout (`scripts/fleet_picture.py:411`-`:444`). The `pre-push`
  hook runs `pr-preflight` (`scripts/pre_push_preflight.sh:131`), so every hand push since 71.3 landed hits this;
  `dispatch/*` branches skip the hook (`:57`-`:62`), and CI runs the task with the runner's own temp dir. Nothing
  removes the scratch: no line in `preflight.py` deletes it, so every run, green or red, leaves
  `.steward/preflight/<run-id>/` behind. `.gitignore` names `.steward/preflight-skips.log` and
  `.steward/preflight-runs.jsonl` (`:952`-`:953`) but not `.steward/preflight/`; `*.log` (`:375`) and `*.coverage`
  (`:434`) hide the logs and coverage files, while the `pytest-basetemp/` and `pytest-cache/` trees show up as
  untracked, and a `git add -A` commits them. **What it looks like when fixed:** each run's lane scratch (temp dir,
  pytest basetemp and cache, coverage file, lane logs) lives in one directory outside the checkout, still one per
  lane. The journal stays at `.steward/preflight-runs.jsonl`. A green run removes its scratch; a red or interrupted
  run keeps it and prints where. The four tests pass under `pr-preflight`, and `.gitignore` covers trees older runs
  left. **Constraints:** a fix story, no CAP, no flag. Which lanes run and what a lane runs do not change; the four
  tests are right and do not change. It lands after Stories 71.5-71.7, which edit the same runner and move no
  scratch. Owner `spec-pyforge-steward` CAP-159 (FR-32; Story 71.3's per-lane scratch). → Epic 71 / Story 71.8,
  specced 2026-10-08.
- **2026-10-08 (suite reduction) — Found: a reduced suite lane fails on a segment that selects no tests.** Story 71.4
  splits a station's suite lane into segments when its coverage gate is also selected:
  `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_suite_reduction.py` `_build_reduced_shell_cmd`
  (`:203`) runs the task's other test directories under its own marker, then the gate's directories under
  `_complement_marker` (`:195`), joined with ` && ` (`:231`) and run as one `bash -lc` (`:316`). With no task marker
  the complement is `slow` (`:200`), and the gate runs `unit` and `meta` under `not slow`
  (`scripts/coverage_gates_ci.py:140`, `:271`). Where those directories hold no `slow` test, that segment collects
  every test, deselects them all, and pytest exits 5, which reds the lane. Measured 2026-10-08 on a one-file herald
  branch: `pr-preflight -- --keep-going` journaled `pyforge-herald-test` exit 5 after 12.4 s (the lane log ends `5
  passed`, then `1738 deselected`), while `pyforge-herald-test` run directly passes 1739; without `--keep-going` the
  red stopped the run and `pyforge-herald-coverage-gate`, terminated, was journaled `-15 red`. Every station 71.4
  reduces is affected (measured on `875f418334`, each station's reduced lane derived with a gate plan for its
  `unit` suite). Doctor's and scribe's reduced lanes are that one segment alone (exit 5: 3494 and 440 deselected).
  Herald and warden run their `integration` tests first, then the empty segment (exit 5: 1738 and 2001 deselected).
  Marshal's task already passes `-m "not slow"`, the gate's own marker, and for an equal marker the complement is
  still `slow` (`:196`-`:197`), so its reduced lane runs a test `pyforge-marshal-test` excludes:
  `tests/unit/test_harness_bmadloop_spin.py::test_spin_recovers_the_run_id_from_a_real_unbuffered_subprocess`
  (`:251`-`:252`). Steward, atlas and mason are not reduced (a `scripts/` import, or a two-command task), and core
  has no gate. 71.4's partition test (`test_preflight_suite_reduction.py:66`) could not catch either:
  `collect_pytest_node_ids` (`:383`) adds `--collect-only -q` to a command that already passes `-q`, so pytest
  prints per-file counts, no line carries `::`, and every set it compares is empty. **What it looks like when
  fixed:** a segment the reduction added that selects no tests counts as passed, and a segment that runs a failing
  test still reds the lane. A lane whose every segment selected nothing passes only if the station's own task
  collects something, and a lane run whole keeps pytest's exit 5. For an equal marker the reduction adds no
  gate-directory segment. The journal names each segment and how it ended. The partition test compares real,
  non-empty node-id sets. **Constraints:** a fix story, no CAP, no flag. The gate driver and its verdict, which
  lanes run, and every task command stay unchanged. Also found, not taken here: a lane the coordinator terminates is
  journaled `red` with its signal exit (`preflight.py:336`-`:342`), where Story 71.3's AC says `cancelled`. Owner
  `spec-pyforge-steward` CAP-159 (FR-32; Story 71.4's reduction). → Epic 71 / Story 71.9, specced 2026-10-08.
- **2026-10-08 (cancelled lane) — Found: when one lane stops the preflight, the journal blames the lane it stopped.**
  Story 71.3's AC reads: "Given one fake lane that exits 1 while two others still run When the preflight runs Then it
  exits 1, the other two are terminated and journaled `cancelled`, and no child process is left running". On
  `ad6f0428ff`, `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py` does not do that.
  `_run_lane_in_pool` (`:300`) treats every non-zero exit as red (`:336`-`:342`). A lane whose process
  `terminate_children()` (`:219`) sent SIGTERM is therefore journaled `red` with exit -15 and added to `red_lanes`.
  The lane that went red calls `terminate_children()` itself (`:341`), and that waits for each process it kills, so
  the killed lane's future finishes first. The pool loop takes the first finished future, sees the stop, cancels and
  drops every other future (`:499`-`:511`). Every lane whose result it did not collect is then journaled `cancelled`
  with exit 0 and 0 s (`:549`), including the lane that actually failed. The journal of a one-file herald branch
  (`hygiene-herald-shelf-two-headings`, two runs at `4bf5b746f8`) shows exactly this: `pyforge-herald-coverage-gate`
  `red`, exit -15, after 14.0 s and 13.1 s; `pyforge-herald-test`, whose pytest exited 5, `cancelled`, exit 0, 0.0 s;
  and four more lanes that were running, `cancelled`, 0.0 s. The run's stderr names the gate as the red lane, not the
  herald suite. The SIGINT path (`_on_sigint`, `:467`) has the same red branch. No test reaches any of this:
  `test_red_lane_cancels_others` (`tests/unit/test_preflight_concurrency.py:156`) uses an injected runner with no
  process to terminate and asserts nothing about the lane that was running, and no test sends SIGINT. **What it looks
  like when fixed:** a lane whose process ends because the preflight terminated it (a stop on red, or SIGINT) is
  journaled `cancelled`, with the exit code and seconds observed and the lane that triggered the stop, or
  `interrupt`. It is never `red` and never in `red_lanes`. A lane that fails on its own is journaled `red` with its
  own exit code and seconds, even when its result arrives after the stop. The verdict and the printed red-lane
  summary name only lanes that failed on their own. **Constraints:** a fix story, no CAP, no flag. Which lanes run,
  each lane's exit code as the verdict, and stop-on-red unless `--keep-going` do not change. Owner
  `spec-pyforge-steward` CAP-159 (FR-32; Story 71.3's run-and-cancel contract). → Epic 71 / Story 71.10, specced
  2026-10-08.
- **2026-10-09 (preflight races) — Found: a lane can start after the preflight stops, and a reduced lane cut short
  reads `ok`.** Found by the Story 71.10 landing repair and read on `d377581be4`, where 71.8-71.10 have landed, in
  `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py`.
  - **A late start escapes the stop.** `_run_lane_in_pool` checks the stop flags last at `:474`, then builds the
    lane and reaches `subprocess.Popen` (`_run_pixi_argv`, `:294`); only after that does `register_proc` (`:247`,
    called at `:302`) add the process. `terminate_children()` (`:257`) signals only the processes already in
    `active_procs` when it takes its snapshot (`:258`-`:259`). A lane past `:474` but not yet registered when another
    lane goes red (`:514`-`:515`) or SIGINT arrives (`_on_sigint`, `:657`) starts a process nothing signals. That
    process runs to completion and is journaled from its own result. The pool then waits for it (`:699`-`:709`), so
    a stopped run lasts as long as that whole lane.
  - **The same gap opens between segments.** Story 71.9's segment loop checks only `coord.cancel` before each
    segment (`:321`), never `stop_on_red`. So after a stop on red, the next segment of a reduced lane starts, unseen
    by the `terminate_children()` that already ran.
  - **SIGINT between segments journals the lane `ok`.** When the loop finds `cancel` set, it records the remaining
    segments `not-run` and breaks with `lane_exit` still 0 (`:317`, `:321`-`:331`). Nothing marked the lane
    terminated, because no process of its was running when the signal came, so `_run_lane_in_pool` journals it `ok`
    (`:508`-`:509`), and the interrupted record keeps `ok` (`:714`-`:721`).

  **What it looks like when fixed:** no lane process outlives a stop or an interrupt. A process that registers after
  the stop is terminated at registration and its lane is journaled `cancelled`, with `cancelled_by` set to what
  triggered the stop. No segment starts after a stop on red. A lane whose segments did not all run is never `ok`: it
  is `cancelled`, with the segments that did not run recorded `not-run`. **Constraints:** a fix story, no CAP, no
  flag. Story 71.10's journal shape, stop-on-red unless `--keep-going`, and each lane's exit code as its verdict do
  not change. Owner `spec-pyforge-steward` CAP-159 (FR-32; Stories 71.3 and 71.9). → Epic 71 / Story 71.11, specced
  2026-10-09; it reopens Epic 71.
- **2026-10-09 (external writes) — Ruled: outward writes from an agent session are the operator's, and the session hook
  enforces it.** The operator ruled in chat: "everything mason does with these recipes is local — NO PRs to conda-forge
  or feedstocks — external repos", and approved a guard. AGENTS.md § Policy already says it in prose (`:30`: never open
  a feedstock, staged-recipes or upstream PR without an explicit ask; `:31`: never dispatch outward work without
  operator confirmation). The session hook enforces only one outward form: `gh pr create` without `--repo
  rxm7706/local-recipes` (`docs/governance/guild-roster.json:359`; `.claude/hooks/pre-shell.py:532`). Meanwhile
  `.claude/settings.json` pre-allows `Bash(git push *)` and `Bash(gh *)` (`:13`, `:14`, `:22`), so for every other
  form the hook is the only gate there is. Open today:
  - a `git push` to any remote that is not `origin` or a local loop home (`marshal-home`, `mason-home`);
  - `git remote add` / `set-url` of a foreign GitHub URL into this repository's shared config;
  - `gh repo fork` and `gh repo create`;
  - `gh pr` / `gh issue` / `gh release` write verbs aimed at another repository;
  - `gh api` writes to another repository's endpoints;
  - `pyforge mason recipe submit` and `package ship` with `--yes`;
  - CFE's `submit-pr` / `prepare-pr` without `--dry-run`, and `scripts/submit_pr.sh`;
  - `feedrattler`, which always forks, pushes and opens a PR;
  - `conda-smithy register-github`, `register-ci`, `register-feedstock-token` and `update-anaconda-token` (with its
    aliases);
  - the `conda_forge_server` MCP tools `submit_pr` and `prepare_submission_branch` without `dry_run`, and
    `migrate_to_v1`. MCP tools never pass through the Bash hook at all.

  A 2026-10-09 audit found no agent-made external PR, push, fork, issue or comment since 2026-10-01 (the external PRs
  were `regro-cf-autotick-bot`'s; two fork pushes were the operator's web-UI edits), so this closes the gaps before
  they are used. Some skill text still instructs outward steps, and the hook will deny them:
  - CFE `SKILL.md:2680` and `:3311`/`:3330`;
  - `mason-feedstock-platform-expansion` `SKILL.md:406` and `:437`;
  - `mason-feedstock-failure-remediation` `SKILL.md:277`.

  Their owners reword them to hand the operator the command. **What it looks like when fixed:** each class above is a
  `session_denials` entry whose reason names what stays open: the dry run, `origin`, or `--repo
  rxm7706/local-recipes`. Outward work is handed to the operator as a command to run after explicit confirmation. Reads
  stay open everywhere: `gh pr view` / `checks` on conda-forge, `gh api` GETs, fetches and clones. **Constraints:**
  - the list stays closed, and every addition is a governance act; this ruling is that act;
  - no false positive on `git push origin …`, `gh pr create --repo rxm7706/local-recipes`, `gh api` GETs, or the loop
    homes;
  - `gh api graphql` stays out, because a mutation names node ids rather than a repository, and denying every mutation
    would block the review-thread replies `bmad-os-findings-triage` posts on this repository's own PRs.

  Owner `spec-pyforge-steward` CAP-5 (Story 63.3's closed list; Story 85.1 added an entry under it by ruling). → Epic
  85 / Story 85.8, specced 2026-10-09.
- **2026-10-09 (hook roster) — Found: the session hook judges with its own matchers but the cwd's roster, so a stale
  worktree blocks every tool call.** Seen on 2026-10-09 in `.worktrees/dispatch-pyforge-mason-25.2`, 153 commits
  behind `main` with the roster from before Story 85.8, and reproduced on `20b7e853c3`. Claude Code runs
  `.claude/hooks/pre-shell.py` from `$CLAUDE_PROJECT_DIR` (`.claude/settings.json:51`), the primary checkout on `main`.
  `main()` loads the roster with `load_denial_rules(ctx.repo_root)` (`:1652`), and `ctx.repo_root` is
  `find_repo_root(cwd)` (`:130`, `:271`): the top of whatever git repository the tool call's cwd is in. So the matchers
  come from the script's revision and `docs/governance/guild-roster.json` from the cwd's. In that worktree every Bash,
  Edit and Write call exited 2 (`:1669`-`:1677`) with "session_denials in guild-roster.json and pre-shell.py's MATCHERS
  have drifted: declared-but-unimplemented=[] implemented-but-undeclared=['outward-git-push', 'outward-github-write',
  'outward-mcp-submission', 'outward-package-submission']". The session could leave the directory only through harness
  tools. The same fault has two more shapes:
  - a worktree whose roster is newer than the hook script fails the same way, from the other side;
  - a cwd inside any other git repository (a feedstock clone under `/tmp`) has no roster at all, so the read raises
    `FileNotFoundError` and every tool call is blocked (reproduced on `20b7e853c3`).

  `load_protected_deletion_prefixes` (`:642`) reads the roster's `protected_refs` through the same cwd root and falls
  back to the code floor instead of raising. Today the drift crash comes first. If the denial read alone moved, a
  worktree older than Story 85.1 would pass the parity check and then protect only `main` and `loop/` from deletion,
  although every worktree shares the same refs. **What it looks like when fixed:** the hook reads the
  roster from the tree it lives in (`Path(__file__).resolve().parents[2]`, the root `_hook_install_repo_root()` at
  `:1126` already names), so its matchers and its roster always come from one revision. A drift between the script and
  its own roster still fails loud, as Story 63.3 requires. Everything that judges the command's own checkout keeps the
  cwd's root: branch and worktree state, primary-checkout detection, path checks, the `pixi.toml` guild tasks and
  `scripts/commit_msg_hook.py`. **Constraints:** a fix story, no CAP, no flag; only the hook and its tests change; no
  roster entry, reason or matcher moves; AGENTS.md gains no rule. Owner `spec-pyforge-steward` CAP-5 (Story 63.3's
  closed list and its fail-loud parity check). → Epic 85 / Story 85.9, specced 2026-10-09.
- **2026-10-10 (upstream to-dos) — Ruled: the estate keeps a list of what it needs fixed upstream, and only the operator
  files, tracks or retires an item.** The operator ruled in chat: "lets record it here - that there are issues we need
  to open and resolve upstream - and maintain a list of upstream to-do's but leave it to the operator to decide to file,
  decide to track (once and issue has been opened), and decide to retire - but make the story self contained to this
  repo". Story 67.4 was minted on 2026-09-25 to open one upstream issue per `upstream` row of
  `docs/foundry/sbom-gaps.md`, and it was held `blocked` because that is outward work. Since Story 85.8 the session hook
  refuses an agent's outward GitHub write, so the story could never have run as written. Meanwhile upstream defects
  turn up in sessions and live only in CFE gotchas and story deferrals:
  - staged-recipes PRs #33977 and #33978 are still open although `langflow-feedstock` publishes both bundles (mason
    Story 25.15's deferred row);
  - conda-recipe-manager's v0→v1 converter leaks a `SentinelType` repr as a mapping key (CFE G121, v8.98.0);
  - conda-recipe-manager's parser crashes on a valid re-indented recipe, so conda-smithy's lint calls it unparseable
    (CFE G93's addendum, v8.99.1, from mason Story 25.2's `mem0ai` finding).

  **What it looks like when real:** one registry, `docs/foundry/upstream-todos.yaml`, steward's. It holds one entry per
  item: an id, its source, the proposed target tracker, a state, a link to a paste-ready draft under
  `docs/foundry/upstream-drafts/`, and the issue URL once filed. Each state change records `decided_by` and a date. An
  agent proposes an item with evidence and drafts its text. Only the operator files it, tracks it once an issue is open,
  resolves it, or retires it with a reason; an agent records those states only when the operator says so in chat. While
  an item is tracked, an agent may refresh its observed upstream state by a read-only GET. A repo check reds an
  operator-only state with no `decided_by: operator` and date, and an `upstream` SBOM row with no entry, so a new row
  joins the list. **Constraints:** no agent files, comments on or closes anything outside this repository (Story 85.8's
  denials enforce it); the registry adds no session denial; no CAP is minted (fnd:CAP-13 owns the gap list and its
  operator-flipped upstream filing; CAP-5 is the guard). Owner `spec-python-foundry-cutover` fnd:CAP-13, citing
  `spec-pyforge-steward` CAP-5. → Story 67.4 re-scoped repo-only and flipped `blocked` → `backlog` by the same ruling,
  specced 2026-10-10.
- **2026-10-10 (cleared gates) — Ruled: three stories whose cross-station gates have cleared move.** The operator ruled:
  "lets look at each one of these and see if we can get them moving and complete them". Each gate was read on `main`
  (`6d5e84cb6b`):
  - **Story 85.5** waited on marshal Story 87.3, which ships `pyforge.core.preserve_refs`. 87.3 is `done`, and so is
    87.15, the content gate the story's push goes through. → `blocked` → `backlog`.
  - **Story 72.2** waited on mason Story 19.1, which is `done`. The skill sits at
    `.claude/skills/pyforge-mason/0.1.0/pyforge-mason/SKILL.md`; the `active/` path the story's Given names does not
    exist, so the rule matches a `SKILL.md` anywhere under `.claude/skills/pyforge-mason/`. → `blocked` → `backlog`.
  - **Index row 49.13** flips when scribe's compile is in effect. Scribe Epic 8 is `done` with Stories 8.1–8.6. Its
    schedule is the checked-in `pyforge-scribe-nightly-compile.timer`, and `scribe-graph-freshness-check` proves a
    run fired. → `done`. The row's placement note stands: a compile that must survive the cutover belongs on the
    Foundry side, not in a workstation unit.

  Index row 49.11 stays `blocked` on herald Epic 19 (the next entry).
- **2026-10-10 (local host) — Ruled: Herald's live store runs on this machine's local stack, and `deploy perimeter`
  learns to front any ASGI application.** Index row 49.11 waits on herald Epic 19, whose Story 19.2 needs a persistent
  host. That host was the Foundry perimeter, and `steward deploy perimeter` cannot target Herald's
  `webhook_host:application`. `render_daphne_unit` writes the hardcoded `myproject.asgi:application` into the unit's
  `ExecStart` (`deploy.py:539` on `6d5e84cb6b`; herald's DW-13-6-1 cites `:484`), and no flag overrides it. The operator
  chose option 1, verbatim "go with option 1, local host": "Mint a small steward fix that adds `--asgi-application` to
  `deploy perimeter`. Then re-scope herald 19.2 so its host and store are this machine's local stack:
  `pyforge-foundry-full-stack` with PostgreSQL 17. No public endpoint, nothing outside the repo. Herald Epic 19 then
  closes, and 49.11 flips to done." **What it looks like when fixed:** `steward deploy perimeter --asgi-application
  <module:attr>` renders the unit for that application; without the flag the render is byte-identical to today's.
  **Constraints:** a fix story, no CAP, no flag; local only, since the duty renders files and deploys nothing; herald's
  re-scope of 19.2 is herald's chain. Owner `spec-pyforge-steward` CAP-114 (the perimeter, Story 9.5). → Epic 86 /
  Story 86.1, specced 2026-10-10; 49.11 flips to `done` when herald Epic 19 closes.
- **2026-10-10 (stale crm-click text) — Ruled: the text that still calls feedstock PR #44 the fix is corrected.** The
  operator ruled, verbatim: "mint the stale #44 cleanup story now". Earlier the same day the operator corrected Story
  67.4's `sbom-crm-click-cap` seed. conda-forge/conda-recipe-manager-feedstock #44 is a pull request, and it closed
  unmerged on 2026-09-01: the maintainer kept a click cap rather than unpin it. #46, merged 2026-09-03, widened the cap
  to `click >=8.2.1,<=8.4.1` (`recipe/meta.yaml:29`, version 0.10.6). Upstream conda/conda-recipe-manager caps click
  too, since its PR #555 (2026-08-31), and its main branch reads `>=8.2.1,<=8.4.1` after #559. The latest click is
  8.5.0. Ten places in the tree still describe the 2026-08-30 picture as current:
  - six `pixi.toml` comments: the `crm` feature header (`:100`-`:105`), the retired crm line (`:2120`), the retired
    feedrattler line (`:2152`), both headroom-ai lines (`:2203`, `:2446`) and the dbt block (`:2219`-`:2225`). They
    call crm's pin `click==8.2.1` and a feedstock bug, call #44 the unpin PR, or wait for #44 to merge;
  - the library catalog's crm and dbt entries (`docs/reference/library-llms-full.md:215`-`:220`, `:352`-`:355`);
  - `docs/dreams/pixi-candidate-currency.md:104`, which names #44 as the long-term path back;
  - the CFE comment in `recipes/conda-recipe-manager/recipe.yaml` (`:96`-`:99`), which says #44's diff leaves the test
    dependencies alone. Its third commit capped pytest-socket.

  The lock adds a fact the comments miss. grayskull 3.1.1 depends on an unversioned conda-recipe-manager, so
  `local-recipes` resolves crm 0.10.6 and click 8.4.1 through grayskull, as the `grayskull` env does; the SBOM envs
  hold crm 0.5.0. **What it looks like when fixed:** each place says what #44 became, what caps click today, and where
  the open ask lives: Story 67.4's `sbom-crm-click-cap` seed, which only the operator files. A grep finds no live line
  that calls #44 the fix or crm's pin `click==8.2.1`. Dated history in memlogs, in the archived Dreams' 2026-08-30
  snapshots and in done story specs stays as written. **Constraints:** a fix story, no CAP, no flag. Text only: no
  dependency, pin or lock moves. The recipe comment is a recipe edit, so the story invokes conda-forge-expert (Rule 1)
  and closes with a Rule-2 CFE retro, with mason's Specs reconciled as co-governors, as Story 67.5 did. Nothing leaves
  the repository. Owner `spec-python-foundry-cutover` fnd:CAP-13 (the gap list and its `upstream` disposition). →
  Story 67.9, specced 2026-10-10.
- **2026-10-10 (herald absent) — Found and ruled: the platform host stops at import when `pyforge-herald` is not
  installed.** Herald Story 19.1 (checkpoint `73f887353b`, completed in `55e539ce7c`) seeds herald v1 on the station API
  seam at import time (`src/platform/config/station_api.py:168`), and `_register_herald_v1` loads
  `pyforge.herald.station_api` by name with no guard (`:122`). Only `platform-ci-test` carries `pyforge-herald`
  (`pixi.toml:410`). The image env (`src/platform/Containerfile:90`, `pixi install --frozen -e python-agent-platform`) and
  `platform-dev` do not, so `import config.asgi` stops with `ModuleNotFoundError: No module named 'pyforge.herald'`
  (`config/asgi.py:55` → `station_api.py:168` → `:122`; reproduced 2026-10-10 in `platform-dev`; the image was not built,
  because `PAUSE_PLATFORM_CONTAINER_BUILDS` pauses container builds). Nothing caught it. 19.1's review rejected "importlib
  crash when pyforge-herald absent" as false because `platform-ci-test` now carries herald
  (`spec-19-1-the-webhook-routes-move-onto-the-station-api-seam.md:93`), and no herald deferred-work row records it.
  Adding herald to the image feature does not solve: herald needs `mcp >=2.2.0`, and every langflow-base 1.12.x pins
  `mcp >=1.28.0,<2.0.0`. So the image stays without herald. The operator chose, verbatim "Yes, lazy import story":
  "Mint a fix story: _register_herald_v1 imports herald lazily (or the herald mount is skipped with a logged reason when
  the package is absent), plus a test that config.asgi imports without pyforge-herald installed." **What it looks like
  when fixed:** with herald absent, the host imports, logs one line naming herald and the missing module, and answers
  `/stations/herald/api/v1/…` with a 404 that says herald is not installed. With herald present, nothing changes.
  **Constraints:** a fix story, no CAP, no flag. `src/platform/` still never imports `pyforge.*`; the module name stays
  a string. Only a missing herald is skipped; any other import error still stops the host. Owner
  `spec-pyforge-unifying-strategy` CAP-10 (failure is contained), over Story 43.2's seam (CAP-6). → Epic 87 / Story 87.1,
  specced 2026-10-10.
- **2026-10-10 (host without Langflow) — Ruled: the platform host boots without Langflow, and the full-stack laptop env
  runs it.** Herald Story 19.2's live proof needs one locked env that imports `config.asgi:application` with
  `pyforge-herald`. The image feature cannot take herald (the `mcp` conflict above). `pyforge-foundry-full-stack` has
  daphne, PostgreSQL 17 and herald, but `import config` stops at `config/__init__.py:3` → `config/celery_app.py:4`
  (`No module named 'celery'`, reproduced 2026-10-10). Past that, `config/asgi.py:65`-`:66` builds Langflow's app at
  import (`langflow_integration/asgi.py:42`-`:44`), and the platform tests stub `langflow.main` to get past it. The gap
  is wider than the first error. Measured on the lock at `2d90c634f3`, the full-stack env lacks 42 of the 56 packages
  `[feature.python-agent-platform.dependencies]` declares (path packages aside). Setting aside the engines, `dlt`,
  `psycopg2`, the Liquibase CLI and `uvicorn-worker` leaves 30 Django-host packages, among them django-environ, wagtail,
  django-allauth, django-crispy-forms, django-celery-beat (celery comes through it), django-structlog, django-compressor,
  whitenoise and the OpenTelemetry Django and Celery instrumentation. `[feature.platform-ci-test]`, the env Platform CI
  already imports the host in without Langflow, declares 26 of the 30 directly; the other four come in transitively. The
  operator chose, verbatim "Host without langflow": "Make config.asgi boot without langflow and give
  pyforge-foundry-full-stack celery, django-environ and wagtail (cross-station: steward's SBOM env). Matches 19.2's
  original 'full-stack' wording." **What it looks like when fixed:** with Langflow absent, the host imports, logs one line
  naming Langflow, and answers Langflow's paths with a 404 that says Langflow is not installed. The full-stack env
  composes the platform's own host set, so `import config.asgi` exits 0 there and herald's station routes answer.
  **Constraints:** a fix story, no CAP, no flag. The lock moves through `pixi lock`, never a live `pixi add`, and only
  the full-stack env's lock changes. No `postgresql` or `libpq` pin goes past 17 and no psycopg cap is lifted. The image
  and `platform-dev` keep Langflow. Owners: `spec-pyforge-unifying-strategy` CAP-10 (the host half) and
  `spec-python-foundry-cutover` fnd:CAP-12 (the layer env). Herald 19.2's live proof waits on this story. The ruling
  pre-authorises flipping herald's 19.2 key when this story is `done` on `main`, and that flip is herald's to write. →
  Epic 87 / Story 87.2, specced 2026-10-10; retired the same day, before dispatch (next entry).
- **2026-10-10 (herald via the sidecar) — Ruled: herald's webhook runs in the mcp-host sidecar, and the host forwards
  to it; Story 87.2 is dropped.** Story 87.2's env half would have composed Platform CI's host set into
  `pyforge-foundry-full-stack` so one laptop env could run the host beside herald. The estate already has a process
  for mcp 2.x code: the mcp-host sidecar (`spec-mcp-era-isolation`, steward CAP-68 and CAP-69), which the host reaches
  for `POST /stations/<name>/mcp` through `MCP_HOST_SIDECAR_BASE_URL`. The operator chose, verbatim label "Via the
  sidecar (Recommended)": "Mint a steward story: mcp-host env gains pyforge-herald; the sidecar mounts herald's webhook
  ASGI; the host forwards /stations/herald/api/v1/webhooks/* to MCP_HOST_SIDECAR_BASE_URL like MCP. 19.2's proof runs
  host + sidecar locally (loopback). 87.1 stays (host never imports herald); 87.2's full-stack composition can be
  dropped." And, verbatim label "Yes, deferred row (Recommended)": "Steward deferred-work row with the trigger and the
  follow-ups: retire the ImportError skip, reconsider the sidecar split, and let herald join the web image." **What it
  looks like when real:** the image host, with herald absent, forwards a signed `on-ship` to the sidecar with its body
  and its `X-Hub-Signature-256` and `X-Hub-Timestamp` headers intact; herald verifies it there and records it. With the
  sidecar URL unset, the host answers as Story 87.1 does. Herald 19.2's proof runs the host from `platform-dev` and the
  sidecar from `mcp-host`, both on loopback. **Constraints:** only the `mcp-host` env's lock moves; the image env and
  `platform-dev` keep Langflow and `mcp 1.28.1`; `src/platform/` still imports no `pyforge.*`; no PostgreSQL pin moves.
  A new forwarded route through a second process is new behaviour, so the story ships behind
  `pyforge.steward.herald_webhook_sidecar` (dev on; staging and production off until the chart hands the sidecar
  herald's store and secret). No CAP is minted: the story widens CAP-68's env and CAP-69's forward by one route.
  **The trigger that ends the split** is langflow-base and lfx accepting `mcp >=2`. The bridge's other retirement
  condition, FastMCP 4 on conda-forge on mcp 2.x, has already fired (`fastmcp 4.0.10`, locked for kedro-mcp). Owner
  `spec-pyforge-steward` (CAP-68, CAP-69). → Epic 87 / Story 87.3, specced 2026-10-10; Story 87.2 retired (key
  `blocked`); `DW-steward-87-3-1`; herald 19.2 re-scoped onto the host plus the sidecar and held `blocked` on 87.3.
- **2026-10-10 (preflight deps run twice) — Found: the preflight runs a task's dependencies twice, at the same time,
  into the same directories.** `pr-preflight` flattens each lane's `depends-on` into separate leaf lanes, and it also
  keeps the task itself as a lane when the task has a `cmd`. Every lane starts in the pool with no order between
  them, and each runs `pixi run --frozen -e <env> <task>`, which runs the task's dependencies again. So the
  `pages-check` lane re-runs `pages-build`, `docs-site-install` and `docs-site-sidebar`, while the `pages-build`,
  `docs-site-install` and `docs-site-sidebar` lanes run the same tasks, all writing into one `docs-site/` and one
  `dist/`. `docs-site-validate-sidebar` and its `docs-site-validate-sidebar-order` have the same shape. On the herald
  sidecar chain's two pushes (runs `ced93a76` and `fdba8d13`, `.steward/preflight-runs.jsonl`), all four pages lanes
  started at the same offset and `pages-check` went red: first "download size mismatch" on a herald deck, then
  "assemble_pages: collision at herald/". The red lane stopped the run and cancelled `detectors-ci` and two doctor
  lanes, so the whole preflight was lost, and both pushes went out under `PYFORGE_PREFLIGHT_SKIP`.
  `pixi run --frozen -e site pages-check` alone exits 0. **What it looks like when fixed:** within one preflight
  each task runs once. A lane whose task has dependencies starts only after they are green and does not run them
  again. A failed dependency is reported once, by name, and the lanes that need it do not start. The journal holds
  each task once, and the lanes CI's rules select for a diff do not change. **Constraints:** a fix under CAP-159 (Epic
  71), no CAP, no flag; lanes stay concurrent where nothing orders them; nothing that is checked today is skipped
  (operator ruling 2026-10-10: "Mint both (Recommended)"). Owner `spec-pyforge-steward`. → Epic 88 / Story 88.1,
  specced 2026-10-10.
- **2026-10-10 (platform-ci-local lock outlives its run) — Found: a killed `platform-ci-local` run keeps its lock
  held, and the next run waits two hours for nobody.** Story 63.7 serialises runs with a machine-wide `flock` on
  `${TMPDIR:-/tmp}/platform-ci-local.lock`, opened on fd 9 with a 7200 s wait, and writes the holder (pid, checkout,
  stages, start time) to `.lock.holder`. The script then starts PostgreSQL (`pg_ctl`) and Redis
  (`redis-server --daemonize yes`), and both inherit fd 9. Each puts itself in its own session, so a signal to the
  run's process group never reaches them. When the run dies, they live on and keep the lock held. Steward 87.3's
  dispatch run `pyforge-steward-20261010T154144466Z-88c00f58` hit the 900 s verify-fix cap (MRS-DISP-059;
  `terminate_process_group` at 16:19:55Z). The script died with that session, and its EXIT trap never stopped the
  services. `.lock.holder` still named the dead pid 2564298, and `fuser` listed the orphaned postmaster and
  redis-server as the lock's holders. The re-verification started at about 11:22 (-05:00), waited the full 7200 s, and
  exited 2 with "lock held longer than 7200s". Only TERMing the orphans released the lock. **What it looks like when
  fixed:** the lock lives exactly as long as the run's own shell. No service or step the run starts holds it. A
  killed run (SIGTERM or SIGKILL, the group or the shell alone) never makes the next run wait. The next run stops the
  services the dead run left, found through the pid files in the work dir every run shares. It never stops a process
  it cannot prove is one of them; it refuses instead, naming the pid. When the lock really is contended, the wait names
  the live holder, not a stale record. **Constraints:** a fix under CAP-152 (Epic 63), no CAP, no flag. The fix
  lives in the script: marshal's kill path is the trigger, not the defect, and marshal's command does not change.
  Story 63.7's tests, overrides, step names and exit codes stay (operator ruling 2026-10-10: "yes mint the
  platform-ci-local lock fix story"). Owner `spec-pyforge-steward`. → Epic 89 / Story 89.1, specced 2026-10-10.
- **2026-10-10 (herald forward review findings) — Found: Story 87.3 landed with its independent review's findings
  unfixed, and its forward is not safe to turn on.** The review, recorded in 87.3's spec as "Independent review,
  iteration 1: FAIL (3 high, 3 medium)", found that the host forwards any path under
  `/stations/herald/api/v1/webhooks/` and builds the sidecar URL from the client's path and query. httpx resolves
  `..`, so a request reached the sidecar's unauthenticated `POST /stations/marshal/mcp`, past the host's MCP assertion
  and rate limit; `%3F`, `%23` and `%0d%0a` inject a query, a fragment or a log line. The host also buffers a webhook
  body with no cap, `mcp-host-serve` cannot start (its `PYTHONPATH` is written from the repo root while the task runs
  in `src/platform`), the tests never drive the host's real entry point, and the sidecar blames herald for any
  missing module. A re-dispatch merged the branch anyway (merge `85e70dedf5`), and finalize marked the spec `done`.
  The same day a hygiene change turned `pyforge.steward.herald_webhook_sidecar` OFF in every environment and fixed
  the corrupted `environment.yaml`. **What it looks like when fixed:** the host forwards only herald's two webhook
  paths, `on-ship` and `on-pr-close`, to the literal path with no query, and answers 404 itself for anything else
  under the prefix. It reads no more than herald's own caps before it answers 413. `mcp-host-serve` binds
  `127.0.0.1:8090` and answers `/health`. Tests through `config.asgi.application` prove the forward, the flag-OFF
  fallback and the routes that are never forwarded. Only then does dev turn the flag back ON. **Constraints:** a fix
  under CAP-68 and CAP-69 (Story 87.3's CAPs), in Epic 87, no CAP, no flag of its own; staging and production stay
  OFF; `src/platform/` still imports no `pyforge.*`; MCP forwarding does not change. Herald 19.2's proof waits on this
  story, not on 87.3 (operator ruling 2026-10-10: "Forward-fix (Recommended)"). Owner `spec-pyforge-steward`. →
  Epic 87 / Story 87.4, specced 2026-10-10.
- **2026-10-10 (preflight basetemp inherited) — Found: under `pr-preflight`, steward's own suite fails nine tests,
  because each pytest it starts inherits the lane's `--basetemp`.** `pr-preflight` gives each lane its own pytest
  basetemp and cache dir by appending them to `PYTEST_ADDOPTS`, after whatever value the preflight itself inherited.
  Steward's preflight tests start child pytest runs in scratch repos under `tmp_path`, and `tmp_path` lives under the
  lane's basetemp. Every child inherits that `--basetemp`, which is now a parent of its working directory, so pytest
  refuses it ("basetemp must not be empty, the current working directory or any parent directory of it", "config
  source: via PYTEST_ADDOPTS") and exits 4. On hygiene PR #2092's `--keep-going` run (`089d593c`, 2026-10-10,
  28 lanes) `pyforge-steward-test` failed 9 of 2294 tests that way. With `PYTEST_ADDOPTS` unset, as CI runs them,
  the same tests pass. So any change that makes the preflight run steward's whole suite, every `pyforge-core` edit
  among them, can never go green locally, and #2092 went out under `PYFORGE_PREFLIGHT_SKIP` after each red lane was
  proved green outside the preflight. Two more tests pass only because of the same usage error, and marshal hit the
  same class the same day: a child pytest that inherited a valid basetemp wiped the parent's at start-up. **What it
  looks like when fixed:** a pytest the preflight starts, in a lane or to collect node ids, carries only its own
  basetemp and cache dir, never one it inherited, and the invoker's other pytest options still pass through.
  Steward's suite is green with an outer `--basetemp` set, as it is without one. No test passes because of a usage
  error. Every test in the estate that starts a child pytest is listed, with the ones outside steward left as
  follow-up rows. **Constraints:** a fix under CAP-159 (Epic 71), no CAP, no flag; which lanes run, what each runs,
  the journal and the exit codes do not change (operator ruling 2026-10-10: "yes mint the steward preflight fix
  story"). Owner `spec-pyforge-steward`. → Epic 90 / Story 90.1, specced 2026-10-10.
- **2026-10-10 (herald forward disconnect) — Found: Story 87.4 closed 87.3's findings, and its own independent review
  failed.** A separate agent reviewed the landed merge `cd32c401cc` against 87.4's spec and recorded "Independent
  review of the landed merge `cd32c401cc`: FAIL (1 high, 1 medium, 3 low)" in its Review Triage Log. The path
  allowlist, the body caps, the loopback task and the sidecar's honest 404 held. Five defects did not. The host's
  body read skips every message that is not `http.request`, so a client that sends part of a body and then
  disconnects pins a worker's event loop at full CPU: one unauthenticated connection, 100,001 `receive()` calls in the
  reproduction. The flag-OFF tests pass only in one order, because herald's app is cached between them. With the
  forward inactive, an unknown path under the webhook prefix gets the host's generic 404 instead of Story 87.1's
  answer. A sidecar env with no `pyforge` package at all answers 500, not 404. The forward-ON tests never check that
  the allowed headers and the sidecar's answer pass through. The dispatch landed 87.4 with no held review, so the
  operator turned `pyforge.steward.herald_webhook_sidecar` OFF in dev again. **What it looks like when fixed:** a
  disconnect ends the read at once, with nothing forwarded and no spin; the flag-OFF tests pass alone, reversed and in
  the suite; with the forward inactive the prefix behaves exactly as Story 87.1 left it; a sidecar missing `pyforge`
  itself says herald is absent; the forward-ON tests prove the headers and the answer through the host's real entry
  point. Only then does dev turn back ON, and the story lands only after a separate review passes. **Constraints:** a
  fix under CAP-68 and CAP-69 (Story 87.3's CAPs), in Epic 87, no CAP, no flag of its own; staging and production stay
  OFF; `src/platform/` imports no `pyforge.*`; the landing is held for that review (marshal Story 83.18's hold); herald
  19.2 stays blocked until this story lands with its review passed (operator ruling 2026-10-10: "Dark again + mint
  87.5 (Recommended)"). Owner `spec-pyforge-steward`. → Epic 87 / Story 87.5, specced 2026-10-10.
- **2026-10-11 (stations index) — Ruled: `/stations/` lists every station portal, mounted or absent and why, behind a
  flag.** Herald Story 37.1 (key `37-1-the-herald-portal-loads-without-herald-and-says-why`, minted 2026-10-11) stops
  the django-herald portal from taking every Django page down on a host without `pyforge-herald`. Its ruling asked for
  `/stations/` to answer 200, and no env does that today. Measured 2026-10-11 with herald installed (`platform-ci-test`,
  a fresh test database, an anonymous client): `/` answers 200, `/stations/herald/` 403, `/cms/` 302, and `/stations/`
  404. `django_pyforge.urls` mounts only `<station>/` paths, so the bare prefix falls to Wagtail's catch-all, and no
  page has that slug. So 37.1 pins `/stations/` at its with-herald answer. Asked "Keep 37.1 as written (`/` answers
  200, `/stations/` gives its with-herald answer, never a 5xx)? And do you want a stations index page as its own
  steward story?", the operator chose, verbatim label "Keep 37.1; mint steward index (Recommended)": "37.1 ships as
  staged. Also mint a steward feature story, behind a flag and dark in production first: `/stations/` lists each
  station portal as mounted or absent with its 87.1 reason. Queued after 37.1." The operator confirmed: "lets do this -
  If you want /stations/ to answer 200, do it as a separate steward story: a stations index page. It would list every
  station portal and show each one as mounted or absent with its reason, reusing steward 87.1's absent-reason record.
  That gives operators one place to see what the host is running and why something is missing. The catch: it's a new
  feature, so it needs a flag (dark in production at first), a Dream entry and its own review. It isn't needed to fix
  any bug." **What it looks like when real:** an operator signed in with a station role opens `/stations/` and sees
  each station portal they may reach: mounted, with its link, or absent, with the reason Story 87.1 recorded (`herald
  is not installed on this host: No module named 'pyforge.herald'`). On a host without herald the page still answers
  200. A request with no station role gets the 403 a portal page gives. With the flag OFF, `/stations/` answers exactly
  as it does today. **Constraints:** a feature behind `pyforge.steward.stations_index` (dev on; staging and production
  off). It is read-only and adds no dependency and no model. `src/platform/` imports no `pyforge.*`, and no station
  portal module at module scope. The rows come from portal discovery and 87.1's record, never from a host-side roster.
  No CAP is minted: the page is a host surface of `spec-pyforge-unifying-strategy` CAP-3 (eight portals, one session)
  that shows what CAP-10 already contains. It lands after herald 37.1, because until then every Django page answers
  500 on a host without herald. Its landing also waits for an independent review. Owner
  `spec-pyforge-unifying-strategy`. → Epic 91 / Story 91.1, specced 2026-10-11; its ledger key is minted `blocked`
  until herald 37.1 is `done` on `main`.
- **2026-10-11 (eviction guard flake) — Found: the guard that proves CAP-11's eviction test is not vacuous fails about
  one run in eight, and refuses landings that never touched Redis.** Story 49.5 shipped two real-Redis tests in
  `src/platform/tests/test_redis_cache_eviction_broker_survival.py`. The split test fills `redis-cache` to its
  `allkeys-lru` limit and proves the broker keeps its queued task, stream entry and pending entry. The guard,
  `test_unsplit_redis_loses_broker_state_under_cache_pressure`, runs the same pressure on one shared instance and
  asserts the broker loses something; without it the split test could pass because nothing was ever evicted. Redis's
  LRU is approximate: it evicts from a small random sample of keys, and its clock ticks once a second, so keys written
  within the same second look equally idle. The guard's one fill (to the first eviction, then 50 more writes) sometimes
  leaves both broker keys standing, and the guard fails with "unsplit redis must lose broker-side state under cache
  eviction; otherwise the split survival test would pass vacuously". On 2026-10-11 that failed warden 16.1's landing
  verification (MRS-GATE-015, `platform-ci-local -- --test`: 1 failed, 1224 passed) and herald 37.1's (1 failed, 1206
  passed), and the same trees passed on a re-run. Measured on `27af54f73b`: 8 of 60 runs of the guard alone failed.
  Asked how to handle it, the operator chose, verbatim label "Mint steward fix story (Recommended)": "Steward fix
  story: make the regression guard deterministic (fill past maxmemory with enough keys and retry a bounded number of
  times until eviction is observed, or use the allkeys-random policy in that test). Mutation-check it, then dispatch it
  ahead of the next platform-touching landings." **What it looks like when fixed:** the guard sees the shared instance
  lose broker state on every run, because it keeps turning the keyspace over, a bounded number of times, until it
  does. Twenty runs in a row pass. Take the eviction pressure away and the guard fails on every run, so it still
  proves the split test is not vacuous. The split test does not change and still passes. **Constraints:** a fix under
  `spec-pyforge-unifying-strategy` CAP-11 (Story 49.5's capability), no CAP, no flag; test-only: the chart's Redis
  split, its eviction policies and the platform's Redis settings do not change; never a skip, an xfail or a rerun.
  Owner `spec-pyforge-unifying-strategy`. → Epic 92 / Story 92.1, specced 2026-10-11, to be dispatched ahead of the
  next platform-touching landings.
- **2026-10-11 (django portal packages under lint-types) — Ruled: the lint gate covers every django portal package,
  and a list of packages not yet clean can only shrink.** Herald Story 37.1's review found that nothing lints the nine
  `src/shared/packages/django-*` portal packages. `lint-types` runs `scripts/lint_types.py`, whose `packages()` globs
  only `pyforge-*` (Story 66.1, CAP-153), and `platform-ci-local` lints only `src/platform`. None of the nine
  `pyproject.toml` files has a `[tool.ruff]` table, and no ruff config sits above them, so a hand run falls back to the
  guild ruff's (0.16.9) own default rule set, 413 rules at line length 88. Measured on `2b5e0d649b` that way:
  atlas 14 findings, doctor 7, herald 17, marshal 7, mason 10, pyforge 106, scribe 6, steward 8, warden 40 (215), and
  `ruff format --check` would reformat 26 files in herald, marshal, pyforge and warden. The operator's request,
  verbatim: "Do this task here: Lint django-herald package and add it to a gate". Asked how wide to go, the operator
  chose, verbatim label "Gate all, clean herald (Recommended)": "Two stories. Steward's story extends lint-types to
  every django-* package and adds an explicit 'not yet clean' list that can only shrink. Herald's story clears
  django-herald's 17 findings and takes it off that list. The other stations follow later as their own fix stories."
  **What it looks like when real:** `pixi run -e pyforge-guild lint-types` checks and format-checks the nine django
  portal packages beside the ten `pyforge-*` ones, each under a `[tool.ruff]` table it declares, so the verdict never
  depends on a ruff release's defaults. A package on the not-yet-clean list is reported and does not fail the gate;
  any other package fails on any finding; a listed package that has become clean fails the gate until its entry is
  removed, so the list only shrinks. Herald's package leaves the list first (herald Story 38.1); each other station's
  leaves with its own fix story. **Constraints:** a feature under CAP-153 (the same tasks, CI lane and `pr-preflight`
  leg), no new CAP, `flag-exempt: detector-or-gate`; ruff and ruff format only (mypy over the django packages is out
  of scope for this effort); no finding is fixed in this story; `src/platform` and its own lane do not change. Owner
  `spec-pyforge-steward`. → Epic 93 / Story 93.1, specced 2026-10-11; herald Story 38.1 is minted `blocked` on it.
- **2026-10-11 (structlog configuration leak) — Found: one OIDC test reconfigures structlog and never puts it back, so
  every later test in the platform run logs through a print logger.**
  `src/platform/tests/test_oidc_identity.py::test_sync_ignores_unmatched_groups_and_logs` calls `structlog.configure()`
  with a key-value renderer, a filtering bound logger and a print-logger factory, and never restores it. The platform
  configures structlog once, when its settings load (`configure_structlog()` in
  `src/platform/config/observability/logging.py`: the standard-library logger factory and bound logger, and a processor
  chain that hands each event to the logging pipeline). `platform-ci-local -- --test` runs the whole suite in one
  pytest process. After this test, a structlog logger that a later test uses for the first time prints a key-value line
  to stdout instead of reaching the logging pipeline, so a test that reads the event from `caplog`, or through the JSON
  renderer, sees nothing. Warden Story 16.1's fix pass found it on 2026-10-11: a new platform test that asserted a
  `task_failed` event rendered by the production JSON renderer failed only in the full suite. Reproduced on
  `e4ab638bb6` with a scratch probe test. Run alone, the probe sees the platform's configuration and its event reaches
  `caplog`. Run after the OIDC file, or after that one test, it sees the print-logger configuration and its event goes
  to stdout. Run after the file with that test deselected, it sees the platform's configuration again. A survey of the
  full suite, putting the configuration back after each change, passed (1208 passed, 13 skipped) and found no other
  test that changes structlog's configuration. The operator asked, verbatim: "Do this task here: Stop test_oidc_identity
  leaking structlog config". **What it looks like when fixed:** the OIDC test puts structlog back the way it found it.
  A guard in the platform's conftest fails any test that leaves structlog configured differently, naming that test, so
  the next leak is caught in the test that causes it, not in whichever test runs after it. **Constraints:** a fix under
  `spec-pyforge-steward` CAP-87 (telemetry; Story 16.3 built the configuration), no CAP, no flag; test-only: the
  platform's logging configuration does not change; never a skip, an xfail or a rerun. Owner `spec-pyforge-steward`;
  the two test files sit on `spec-pyforge-unifying-strategy`'s surface. → Epic 94 / Story 94.1, specced 2026-10-11.
- **2026-10-11 (Python 3.14 floor for the portal packages and the platform) — Ruled: the nine django portal packages
  and `src/platform` declare and target Python 3.14, the interpreter everything already runs.** Every environment in
  `pixi.lock` resolves Python 3.14.7, on every platform it lists. The three images build from those environments and
  start through their shell hooks, `platform-ci` runs on `platform-ci-test`, and no recipe ships portal or platform
  code. Yet the nine `src/shared/packages/django-*` packages declare `requires-python = ">=3.12"`, and
  `src/platform/pyproject.toml` keeps ruff `target-version = "py312"` and mypy `python_version = "3.12"`. Those values
  date from 2026-08-14 (Story 10.1 rendered `src/platform`) and 2026-08-24 (the portal packages), when the platform
  environment was pinned to `python = "3.12.*"`. pap:AD-8 kept it there, "py3.12 env-scoped now, 3.14 as a release
  gate", until langflow-base's `bcrypt ==4.0.1` prerequisite cleared. Story 43.6 moved the platform image to Python
  3.14 on 2026-09-03, and nobody raised the targets. Story 93.1 (chained 2026-10-11) gives each portal package a ruff
  table at `py312`, to match its `requires-python`: at `py314`, `ruff format` writes `except A, B:` (PEP 758), a syntax
  error before 3.14. The operator asked, verbatim: "can we add a story to update to python 3.14 - configuration targets
  Python 3.12 on purpose: targeting 3.14 makes ruff". **What it looks like when done:** the portal packages require
  3.14; their ruff tables and the platform's ruff and mypy target 3.14; `target-version-check` reads all of them from
  the one pixi pin; the code carries what ruff writes at 3.14 (13 `except` rewrites in the portal packages; in the
  platform, four rewrites, one `typing` import and ten imports moved under `TYPE_CHECKING`); and no gate goes red.
  **Constraints:** a feature under `spec-pyforge-steward` CAP-153, no new CAP, flag-exempt as a gate change; it lands
  after Story 93.1; the portal packages' other ruff findings stay with each station's own fix story, so the
  not-yet-clean list does not change. Owner `spec-pyforge-steward`; the portal packages and `src/platform` sit on
  `spec-pyforge-unifying-strategy`'s surface. → Epic 95 / Story 95.1, specced 2026-10-11.
- **2026-10-11 (platform-ci-local syncs a stale env) — Found: `platform-ci-local` runs its stages on whatever platform
  envs the checkout already has, even after `pixi.lock` has moved past them.** The script takes its tools straight from
  `.pixi/envs/platform-ci-test`, `platform-dev` and `pyforge-warden`, and installs an env only when its `bin/python` is
  missing (`[ -x "$ROOT/.pixi/envs/$e/bin/python" ] || pixi install --frozen -e "$e"`). `pixi run -e pyforge-guild`
  syncs only the Guild's own env. So a worktree that installed its platform envs before a merge of `main` changed
  `pixi.lock` keeps running the old ones, and marshal's cross-surface check (MRS-GATE-015, `pixi run -e pyforge-guild
  platform-ci-local -- --test`) judges the story on them. On 2026-10-11 steward 91.1's worktree created
  `platform-ci-test` at 18:53. At 20:22 it merged `main` (`548b976af3`), which brought warden Story 16.1's
  `pyforge-warden` dependency for that env (`dae6101829`). Its next `platform-ci-local -- --test` failed 15 tests in
  `src/platform/tests/test_warden_fleet_inventory.py` with "No module named 'pyforge.warden'". A hand-run
  `pixi install --frozen -e platform-ci-test` (20:43) fixed it. Measured on `485d325d56`: the install takes 0.2-0.3 s
  per env when the env is current, and about 2 s for `platform-ci-test` into an empty prefix from a warm package cache.
  The operator asked, verbatim: "Do this task here: Make platform-ci-local sync a stale env". **What it looks like when
  fixed:** every run runs `pixi install --frozen` against its own manifest for each env its stages use. It does so under
  the run's lock, before any service or stage starts, and says for each env whether it installed it, synced it or
  found it current. A sync that fails stops the run with exit 2 and names the env; the run never falls back to the
  stale env. **Constraints:** a fix under CAP-152 (Epic 63; Story 89.1 is the last fix there), no CAP, no flag;
  `--frozen` only, never `pixi update`, `pixi add` or `pixi lock`; Stories 63.7's and 89.1's lock, reclaim, step names
  and exit codes stay, and so do their tests, except that the shared stub helper gains a `pixi` stand-in; marshal's
  command does not change. Owner `spec-pyforge-steward`. → Epic 96 / Story 96.1, specced 2026-10-11.
- **2026-10-12 (the not-yet-clean ceiling may shrink) — Found: steward's ceiling test pins the lint gate's
  not-yet-clean list to its seed by equality, so the first station to clean its package turned `steward-test` red on
  `main`.** Story 93.1 (PR #2141, landed 2026-10-11) put the nine django portal packages under `lint-types` with
  `NOT_YET_CLEAN_CEILING` and `NOT_YET_CLEAN` in `scripts/lint_types.py` (:41-:54). The file's comments say the ceiling
  "Only shrinks — each station's fix story removes its own entry; never re-add a package or verb", and 93.1's AC4 says
  "Adding a package or a verb back fails the test. Removing an entry passes it." Its meta-test
  `tests/meta/test_lint_types_django_tables.py::test_not_yet_clean_within_ceiling_and_seeded_map` (:67-:70) instead
  asserts `mod.NOT_YET_CLEAN_CEILING == SEEDED_NOT_YET_CLEAN`, equality with the frozen nine-entry seed at :30-:40.
  Herald Story 38.1 (merge `e0b8ceae0c`, 2026-10-11) lint-cleaned django-herald and removed its entry from both maps,
  as 93.1 designed. On `f1be3236b9` the meta-test fails with "Right contains 1 more item: {'django-herald':
  frozenset({'ruff-format', 'ruff'})}" (1 failed, 2 passed, reproduced 2026-10-12), so every PR whose CI runs
  `steward-test` is red; warden 16.5's PR #2146 is blocked by it. Herald 38.1's own CI never ran `steward-test`:
  `pyforge-station-tests.yml` runs the steward job only when `src/shared/packages/pyforge-steward` or the shared surface
  (pyforge-core, the testing kit, `pixi.toml`, `pixi.lock`, the workflow itself) moves, and 38.1 moved
  `scripts/lint_types.py` and `src/shared/packages/django-herald/**`, neither of which is on it. **What it looks like
  when fixed:** the meta-test holds the ceiling to the seed as a subset (no package the seed lacks, no verb the seed
  lacks for that package) and `NOT_YET_CLEAN` within the ceiling, so an entry can leave and never return, as 93.1
  specified; `main`'s tree, with herald's entry gone, passes. **Constraints:** a fix under CAP-153 (Story 93.1; Epic 93
  is done, so a new epic), no CAP, no flag; only the meta-test changes, and `scripts/lint_types.py` and the seed keep
  every line. The steward job's missing trigger on `scripts/lint_types.py` and the `django-*` packages is recorded on
  the story spec as out of scope. Authority: the operator's standing direction, "keep going, merge and dispatch when
  green", with failures fixed at once; the fix restores 93.1's stated design, so it needs no new ruling. Owner
  `spec-pyforge-steward`. → Epic 97 / Story 97.1, specced 2026-10-12.
- **2026-10-12 (station tests run when what they read changes) — Found: `pyforge-station-tests.yml` decides which suites
  run from each suite's own package and a short shared list, while the suites read files far outside both, so a
  change to one of those files never runs the suite that reads it.** The workflow's `changes` job sets `steward=true`
  only when `src/shared/packages/pyforge-steward` or the shared surface (`pyforge-core`, the testing kit, `pixi.toml`,
  `pixi.lock`, the workflow itself) moves, and its `on.paths` names no `scripts/lint_types.py`, no
  `.github/workflows/lint-types.yml` and no `django-*` package but `django-pyforge`. Steward's meta-test
  `tests/meta/test_lint_types_django_tables.py` loads `scripts/lint_types.py`, reads all nine `django-*/pyproject.toml`
  and `lint-types.yml`. Herald Story 38.1 (merge `e0b8ceae0c`, 2026-10-11) moved `scripts/lint_types.py` and
  `src/shared/packages/django-herald/**`, CI ran herald's suite and never steward's, and the meta-test went red on
  `main` unnoticed (fixed separately by Story 97.1). Measured 2026-10-12 on `5beef7c9eb`, by running the workflow's own
  `changes` shell against one-path fixture diffs: `scripts/lint_types.py`, `src/shared/packages/django-herald/src/x.py`,
  `.github/workflows/lint-types.yml`, `scripts/fleet_scan.py` and `scripts/cfe_rebuild_guard_check.py` each fire no
  workflow and no suite; `src/platform/config/flags.json` and `django-pyforge` fire only `testing_kit`, though steward,
  doctor, atlas, marshal and core read them. A scan of every suite's tests for repo-anchored reads found the same gap
  in all ten jobs: every station reads its own `django-<station>` portal package except scribe; atlas reads doctor's
  and scribe's `src`; herald reads steward's `src` and `docsite/`; steward reads every workflow, `scripts/lint_types.py`,
  `scripts/detectors.py`, `scripts/platform-ci-local.sh` and marshal's `cli/dispatch.py`; doctor and marshal read
  repo scripts (`fleet_scan.py`, `spec_surface_check.py`, `coverage_gate.py`, `fleet_picture.py`, ...); mason reads
  `scripts/cfe_rebuild_guard_check.py` and runs a CFE meta-test; scribe reads `src/platform/` and `AGENTS.md`; core
  scans all of `src/` and `scripts/`. `pr-preflight` (Story 71.2) runs the same `changes` shell, so it skips the same
  suites. The operator's ask, verbatim: "Do this task here: Make steward-test run when lint_types or django pkgs
  change". **What it looks like when fixed:** each suite job in the workflow runs when any tracked path its tests read
  changes, and `on.paths` fires for every such path; a steward meta-test derives each job's reads from the tests
  themselves and the pixi task that runs them, evaluates the workflow's own `changes` shell against each, and fails
  naming the job and the path a filter misses; a short, reasoned, shrink-only exemption list keeps planning content
  (`_bmad-output/projects/*/planning-artifacts/**`, `archive/**`, `docs/dreams/**`, `recipes/**`,
  `.claude/memory/**`) from firing the doctor and marshal suites on every chain PR; `scripts/lint_types.py` and every
  `django-*` package fire `steward-test`; `pr-preflight` follows unchanged, because it reads the workflow.
  **Constraints:** a fix under CAP-159 (Story 71.2 reads lanes from the workflows; Epic 71 is done, so a new epic), no
  CAP, no flag; no station loses a path it fires on today; the `changes` job keeps the shape pyforge-core's
  `test_conformance_lane_wired.py` and the testing kit's `test_testing_kit_lane_wired.py` pin; `coverage-gates.yml`
  and the other workflows do not change. Owner `spec-pyforge-steward`. → Epic 98 / Story 98.1, specced 2026-10-12.
  The operator ruled the same day, before dispatch, "Trigger on planning too" (no exemption list: planning content
  fires every suite that reads it, doctor and marshal on nearly every chain PR) and "In steward (Recommended)" (the
  meta-test stays in steward's tests, not pyforge-core's), superseding the exemption sketched above.
- **2026-10-12 (ci pause control plane)** — **Found: three jobs have a pause switch, twenty-five do not, and nothing
  reads, lists or judges the switches that exist.** Live audit 2026-10-12 (`gh variable list`, the Actions API, every
  file under `.github/workflows/`): `PAUSE_CONTAINER_BUILDS=true` (2026-10-04) skips `guild-container` in
  `pyforge-station-tests.yml`; `PAUSE_PLATFORM_CONTAINER_BUILDS=true` (2026-10-09) skips `container` and
  `container-dbgpt` in `platform-ci.yml`, and `golden-path-promotion` with them (`needs: container`), so
  `platform-deploy.yml` has had no fresh promotion artifact since. Four opt-ins (`PLATFORM_CI_AIR_GAP_PARITY`,
  `PLATFORM_CI_GKE_PORTABILITY_SMOKE`, `PLATFORM_CI_OCP_PORTABILITY_SMOKE`, `PLATFORM_CI_PUSH_REGISTRY`) are unset, so
  `build-platform-image` and the three smokes never run. `ACTIONS_ENABLED=false` (2026-08-24) was read by nothing; the
  operator deleted it 2026-10-12. Six workflows sit `disabled_manually` since 2026-08-24 12:06 with no recorded reason
  (`test-all`, `kedro-viz-publish`, `staged-recipes-linter`, `linter_issue_comment`, the two reusable linter files);
  `test-all` is the one caller of `test-linux.yml`, `test-macos.yml` and `test-windows.yml`, none of which has a push
  or PR trigger, so a recipe build runs on GitHub runners only when dispatched by hand (corrected 2026-10-12). Every other active job (`detectors`, `lint-types`, the ten station suites, `coverage-gates`,
  `cfe-regression-net`, `docsite-check`, `pyforge-pip-install`, `marshal-local-recipes-seed-oracle`,
  `substrate-nightly`, `dashboard`) has no switch at all. The switches are documented only in comments beside their
  `if:`; `preflight_ci.py` cannot resolve `vars.*` (its own rule: anything the reader cannot evaluate runs the lane
  and says so); `platform-ci-local` runs the container stage whatever the variables say; no CLI, dossier tile,
  `fleet-picture` section or Doctor source reports what is paused, since when, why or until when; a pause carries no
  review date; and a paused Containerfile rots unseen until resume day (the mcp-host image, this log 2026-10-10).
  Latest runs prove the shape: `platform-ci` run 38234908526 ran `test` and skipped seven jobs;
  `pyforge-station-tests` run 38244315277 skipped `guild-container`. `main` has no branch protection and the one
  ruleset requires no status checks, so a pause never blocks a merge — and nothing says a story merged with its gates
  paused. Analysis, gap list and solution: `docs/intake/ci-pause-control-plane/PLAN-2026-10-12.md`. **What it looks
  like when fixed:** one tracked registry, `docs/governance/ci-surfaces.yaml` (the `guild-roster.json` /
  `rulesets/protected-refs.json` shape: governance declares, code renders and checks), names every pausable surface —
  workflow, job, scheduled run, local stage — with its switch, owner, cost class, `state`, `paused_since`, `reason`,
  `review_by`, local twin and canary; a convention — `PAUSE_<WORKFLOW>` on every push/PR/schedule job,
  `PAUSE_<WORKFLOW>_<JOB>` where a `cost: high` row exists, `ENABLE_*` for opt-ins, `PAUSE_ALL_CI` as the master,
  `workflow_dispatch` always exempt, the six existing names grandfathered and mapped — rendered into each job's `if:`
  by `scripts/ci_surface_gates.py --render` and judged by `--check` in `detectors-ci` (a `vars.X` no row names, a row
  whose job carries no fragment, a naming violation, a `disabled_manually` workflow without a `paused-manually` or
  `retired` row: each a finding); `pyforge steward ci status` reads the registry, `gh variable list`, the Actions API
  and pending deployments and prints one row per surface with a verdict (`live`, `paused`, `opt-in-off`,
  `paused-manually`, `retired`, `drift`, `stuck`, `overdue`), refusing an unauthenticated `ok` at a 0/60 rate limit;
  `pyforge steward ci pause|resume --reason --review-by` is a dry run until `--yes`, then sets the variable (outward,
  operator-only), updates the row, journals `.steward/ci-pauses.log`, captures to team memory, and refuses to pause a
  `gate: true` row without `--i-am-removing-a-merge-gate`; `preflight_ci.py` resolves `vars.*` from a
  `.steward/ci-vars.json` snapshot (`steward ci vars --refresh`; stale after 24 h, else the registry's declared state,
  else today's unknown-runs rule) and journals `skipped: paused in CI (PAUSE_X since DATE, review_by DATE)`;
  `pr-preflight` banners the paused lanes and honors them (`--ignore-ci-pauses` runs them); `platform-ci-local` and
  `pyforge-steward-guild-image-build` banner and run; a weekly `ci-canary.yml` builds every paused `cost: high`
  surface once; `docs/how-to/pause-ci.md` plus one pointer line in `AGENTS.md`; the four staged-recipes-linter
  workflows retire, `test-all` and `kedro-viz-publish` get `paused-manually` rows with a reason and `review_by`, and
  the planning lines that still cite `ACTIONS_ENABLED` as evidence are struck. **Constraints:** a feature; the
  registry check and the gate sweep are `detector-or-gate` exempt, the how-to `docs-only`, the duties, the snapshot
  and the preflight parity behind one flag (`pyforge.steward.ci_pause_control` proposed); works under CAP-159
  (preflight lanes read from the workflows, so `pr-preflight` follows the gates unchanged), CAP-131 (the image proves
  itself at build time — the canary is where it does so while paused) and CAP-154 (the pre-push hook shows the
  banner); no job loses its existing condition, no required check is added here (a separate decision), and no outward
  write runs without `--yes`. Operator rulings 2026-10-12, all the plan's recommended answers: per-surface variables
  with rendered fragments, not a JSON `CI_PAUSES` gate job (Q1); workflow-level switches everywhere plus job-level for
  `cost: high` rows (Q2); `pr-preflight` honors CI pauses with an override (Q3); retire the four staged-recipes-linter
  workflows, park `test-all` and `kedro-viz-publish` (Q4); `PAUSE_ALL_CI` covers the merge gates too, behind the
  warning (Q5); required status checks stay a separate decision (Q6); the six existing names are grandfathered (Q7);
  `review_by` 2026-11-01 for both live pauses (Q8). The doctor drift source, the herald dossier tile and the marshal
  landing line are each their own station's append of the same date. Owner `spec-pyforge-steward`. → CAP-166 / FR-39,
  specced 2026-10-12; Epic 99 next.

- **2026-10-13 (estate refresh)** — **Found: moving the estate's library and BMAD pins is a six-step hand sequence
  whose only policy is a comment, whose losses are found by eye, and whose derived surfaces, station proofs and BMAD
  install follow only when remembered.** The operator ran it on 2026-10-13 (`cd` → `pixi shell -e local-recipes` →
  `pixi upgrade --pinning-strategy latest-up` with 28 `--exclude` flags → `pixi update` → `exit` → `pixi install -a`) and
  left the result uncommitted on `main` (corrected the same day: `main`'s `pixi.toml:48`, the third generation of that
  comment, held 20 excludes; the operator's working tree extended it to 28 — `asgiref`, `channels_redis`, `psycopg`,
  `psycopg2`, `libpq`, `pgvector`, `cachebox`, `pixi` — so the newest hold knowledge lived only in an uncommitted edit;
  Story 100.1's policy seeds all 28). Measured there
  (`docs/intake/estate-refresh/PLAN-2026-10-13.md` § 2): 158 pin lines and about 21,000 lock lines changed, 367 package
  names moved; **five caps lost** (`git-pkgs` `<0.22`, `liquibase-postgresql` `<42`, `opengrep` `<1.31`, `pyjwt` `<3`,
  `transformers` `<6.0` — G117, each with its reason beside it), **two channel tables flattened** (`liquibase-postgresql`'s
  `channel = "conda-forge"`, the G118 collision; `pptxgenjs-plus`'s `channel = "SelfExplainML"` with its exact `4.2.1.*`
  pin from herald 32.1), **two floors lowered** (`cron-descriptor` 2.1.0 → 1.4.5, `openai` 3.19.2 → 2.53.0); before any
  hand repair `llms-full-check` reports 81 drifts, `bmad-estate-check` reds `pins` and `suite` (green on clean `main`),
  `test_liquibase_channel_policy.py:26` reds, `environment.yaml` is stale, and the `bmad-method` floor reads 6.12.2 while
  `_bmad/_config/manifest.yaml` still reads 6.12.0 with nothing asking `steward upgrade bmad-core` (CAP-10) to follow — and
  the same gap holds for every library whose install has a side effect beyond the environment: the skf module and its
  skills, each suite module's wiring, `bmad-loop`'s range sites and loop homes, the caveman skill and hooks, the headroom
  proxy and the codegraph index (marshal's seed kit, CAP-162), the pre-commit hooks, the pixi version sites, the CLIs
  warden and steward shell to, the local services and the import-probed platform libraries (operator direction
  2026-10-13: not just updated in `pixi.toml` but realized and implemented, installed and tested, confirmed). No
  pixi task, workflow, Dependabot or Renovate config runs `pixi upgrade`, `pixi update` or `pixi lock`; the seven Specs
  whose surface names `pixi.toml`, `pixi.lock` or `environment.yaml` are reconciled by hand; nothing proves a batch in
  the 36 environments or the ten suites before the push; nothing says when a refresh is due or what the last one moved.
  What exists is bound, not rebuilt (plan § 3): G117–G119, the pixi-version registry and its mutator, `llms-full-check`,
  `scribe catalog bmad-estate`, `pixi_env_matrix.py`, the docs generators, the SBOM gates, the platform pin-policy
  tests, `provision --list/--env/--verify` (FR-14/15), `upgrade bmad-core` (CAP-9..17), `suite pipeline-truth` /
  `advance` (CAP-21..25), the release-cadence runbook's step 7 (CAP-37), doctor's currency ledgers and drift warnings
  (spec-pyforge-doctor:CAP-66..:CAP-70 and :CAP-13..:CAP-16), marshal's `dispatch_environment_yaml.py`, and the session hook's `pixi-add-or-update`
  denial. **What it looks like when fixed:** one tracked policy, `docs/governance/pin-policy.yaml` with a JSON Schema
  (governance declares, code renders and checks), one row per held package — `hold` (`never-move` | `cap` | `channel` |
  `exact` | `floor-only`), the clause to keep, `features`, `reason`, `authority`, `until` — from which the canonical
  upgrade command is rendered and the three comment generations become one pointer; one detector,
  `scripts/pin_policy_check.py` in `detectors-ci` and `pr-preflight`, that reds an undeclared hold, a row with no
  declaration, a stale pointer, under `--diff <base>` a lost cap, a flattened table, a lowered floor or a moved
  `never-move` package (the 2026-10-13 batch yields exactly nine), and under `--fan-out` a locked version outside a
  station's package-level range (`src/shared/packages/*/pyproject.toml`, the package `pixi.toml`), naming the station —
  the refresh refuses to land it and the move is that station's story, CAP-12 generalized to every package; one mutator, `scripts/pin_policy_restore.py`, that
  restores each named declaration to its policy clause at the new floor, keeps the comment, re-locks, and refuses by
  name when the restore cannot solve; one duty, `pyforge steward estate plan|refresh|reconcile|verify|status` behind
  `pyforge.steward.estate_refresh` — `plan` is `pixi upgrade --dry-run --json` through the policy plus the BMAD table
  and `--due` (30 days); `refresh` renders, upgrades, guards, restores, re-locks and journals, running `pixi update` only
  under `--transitive`, operator-only; `reconcile` regenerates every derived surface by its own generator
  (`environment.yaml`, the catalog floors through a new deterministic `llms_full_check.py --fix-floors`, the BMAD-estate
  catalog, the env matrix, the pixi-version sites when the `pixi` floor moved, the generated docs, the `bmad-suite`
  metapackage), runs every check, and appends the memlog event line and the scoped stamp to each Spec the baseline
  names for the moved files; `verify` installs the default tier `--frozen` in a detached worktree (the Guild, core, testing-kit,
  the eight station envs, `platform-ci-test`, `pyforge-foundry-full`; every environment under `--all`), then runs the
  lanes CI would run for a `pixi.toml` change (read from the workflows, CAP-159; CAP-166's pauses honored and named),
  the laptop SBOM gate, the recipe-factory import smoke and the station pin fan-out, one row per environment and lane
  carrying its platform, the atlas browser gate, herald's browser check and scribe's Postgres lane named manual rows,
  other platforms lock-solved and said so; a moved
  `bmad-method` or `bmad-*` floor is handed to `upgrade bmad-core` pre-flight (always) and `--apply-bmad` (CAP-10/14/16)
  and to `suite pipeline-truth` / `advance`, and an installed core below the pinned floor reds `verify`; one tracked
  realization register, `docs/governance/realization-register.yaml` with a JSON Schema, one row per library with an
  install side effect — `package`, `env`, `class` (`installer-tree` | `module` | `harness` | `kit` | `hooks` |
  `pin-sites` | `cli` | `service` | `import`), `realize` (argv or none, `operator_gate` where it rewrites
  installer-owned or settings files), `probe` (argv and `expect`), `test`, `owner`, `authority` — generalizing the
  install-class playbook (CAP-27/28) to `bmad-method`, `bmad-module-skill-forge`, every suite module, `bmad-loop`,
  `caveman-installer`, `headroom-ai`, `codegraph`, `pre-commit`, `pixi`, the CLIs, the services and the import probes,
  with a repo-scope check that reds a row no feature declares and a `bmad-*` / `mybmad*` pin or seed-kit item with no
  row (read from scribe's and marshal's readers, never a list); `estate realize`, which for each row whose package
  moved runs its `realize` (an `operator_gate` row only under `--yes`, else journaled `skipped-operator-gate`) and its
  `probe` and journals `live | stale | missing`, and `verify` running every row's probe and each distinct test once,
  red on `stale` or `missing` — the estate confirmed live at its pins, not just locked; one tracked
  journal per run under `.steward/estate-refresh/`; one how-to, `docs/how-to/refresh-the-estate.md`, one `AGENTS.md`
  pointer, the runbook's step 7 pointing at `estate refresh`; and the first refresh landing through the path, superseding
  the hand batch. **Constraints:** a feature; the policy check is `detector-or-gate` exempt, the how-to `docs-only`, the
  duty and the mutator's wiring behind one flag; steward reaches `pixi`, `gh`, `git` and every generator by subprocess
  (AD-1) and its own code never writes `pixi.toml` — `pixi upgrade` and the repo mutator do, as `bump_pixi_version.py`
  does (AD-5 as read since Story 72.1); `main()` keeps every exit code (AD-8); no daemon, workflow or cron; PostgreSQL
  stays 17 and the libpq caps stay (fnd:CAP-12, a `never-move` row with `authority: fnd:CAP-12`); nothing outward.
  Recommended answers adopted as the Spec's assumptions until the operator overrides (plan § 6): steward owns it whole
  (Q1); the policy is a tracked registry with a rendered command (Q2); `--transitive` is operator-only and gets a
  `session_denials` row (Q3); a loss is restored from the policy clause, never from taste (Q4); an unapplied core after a
  floor move is a red finding (Q5); every environment on this platform, the CI lanes, other platforms lock-solved (Q6);
  catalog floors by a deterministic re-sync (Q7); monthly, `plan --due` (Q8); the hand batch is superseded (Q9);
  installer-owned trees are re-applied only by the operator through `realize --yes`, agents `--plan` (Q10); register
  coverage is judged from scribe's and marshal's readers, never a list (Q11). Operator rulings, asked and answered
  2026-10-13: verify is tiered with `--all` opt-in (Q12); both gates stay operator-only (Q3 confirmed); a station range
  that excludes the locked version is reported and refused, never rewritten (Q13); lock-solved on all three platforms,
  installed-confirmed on the platform that ran, `estate status` naming which platforms confirmed the current lock,
  merge does not wait, and B rebuilds the refresh from the Spec (ledger mode `rebuild`, no B surface) (Q14). Owner
  `spec-pyforge-steward`. → CAP-167 / FR-40, specced 2026-10-13; Epic 100 next.
- **2026-10-14 (platform-ci-local stub leak) — Found: the `platform-ci-local` tests leave processes behind, and with
  enough of them a lock wait can no longer name its holders in time.** On 2026-10-14 the host held 6,222 orphaned
  `sleep 999999` processes, reparented to `systemd --user` after about 23 hours of test runs; the operator cleared them.
  Story 63.7's stub `pg_ctl` and `redis-server` start a bash wrapper whose body is `sleep 999999` and record the
  wrapper's pid. The stop path kills that pid, and the `sleep` survives, so every stubbed run that starts services
  leaks two. Story 89.1's lock-holder test leaks a third. The waiter's report then walks every `/proc/*/fd/*` and forks a
  `readlink` per descriptor, twice. Measured at `e0ad43f18c`, one walk took 74.6 s at 550 processes and 110.6 s at 6,549.
  So `test_lock_wait_timeout_names_holder` and `test_lock_wait_names_live_holder_and_stale_record` ran into the tests'
  120 s timeout, which redded steward 99.7's verification and marshal's pre-push preflight. `fuser` took 1.1 s at the
  same load, `lsof` 6.1 s, and a bash `-ef` walk 0.8 s. The waiter also listed itself and its own helpers as holders,
  because it kept the lock's descriptor open while it scanned. The operator approved the fix: "the platform-ci-local
  test stubs leak processes, and the holder scan is slow". **What it looks like when fixed:** each stub execs its
  long-running process, so the pid it records is the pid the stop path kills. Every test's teardown stops what it
  started, and a marker scoped to the test's tmp dir proves that nothing survives, without any host-wide `pgrep`. The
  holder scan uses `fuser` when present, otherwise one `/proc` walk that forks nothing per descriptor. The scan runs
  once, after the waiter has closed its own descriptor, and its output is still one pid per line, sorted and unique.
  **Constraints:** a fix under CAP-152 (Stories 63.7, 89.1 and 96.1), with no CAP and no flag;
  `PLATFORM_CI_LOCAL_LOCK_WAIT`, the exit codes and the report format stay; never kill processes host-wide. Owner
  `spec-pyforge-steward`. → Epic 101 / Story 101.1, specced 2026-10-14.
- **2026-10-14 (marp in the Guild env) — Found: `deck-export` cannot run in the environment every agent runs,
  because the `marp` binary it calls lives only in `local-recipes`.** Story 63.1 moved the Guild tasks into
  `[feature.guild-tasks.tasks]` so they run under `-e pyforge-guild`, the session default, and Story 63.6 gave
  `deck-export`, `deck-facts` and `deck-trio` their `pyforge-herald` import there. `deck-export` — which herald's
  `deck pull`, `deck sync-all` and the deck pipeline shell as `pixi run -e pyforge-guild deck-export <slug>` — then
  runs `marp`, and `marp-cli` was declared only in `[feature.local-recipes.dependencies]`. At `846d8383f5` the
  Guild env has no `bin/marp` (`local-recipes` has one), so `pixi run -e pyforge-guild deck-export <slug>` exits 1
  with `'marp' not on PATH — run via: pixi run -e local-recipes deck-export ...`, the one form the session hook
  refuses as a Guild-task / local-recipes mix-up. The deck-family currency sweep of 2026-10-14 ran every export
  with `PATH="$PWD/.pixi/envs/local-recipes/bin:$PATH"` prepended by hand, and the `deck-export`, `deck-trio` and
  `deck-facts` task descriptions, `scripts/deck_export.py`'s docstring and hint, and the deck how-to still said
  `-e local-recipes`. **What it looks like when fixed:** `marp-cli` is pinned in
  `[feature.pyforge-guild.dependencies]` at the `local-recipes` floor; `pixi.lock` carries it in every env that
  composes the Guild feature; `marp --version` and `deck-export <slug>` exit 0 from `-e pyforge-guild` with no
  `PATH` prefix; every usage line for a Guild task names `-e pyforge-guild`; and a steward meta test pins the
  dependency and the usage lines so the gap cannot reopen. **Constraints:** a fix under CAP-5 (Story 63.1), no
  CAP and no flag; the `local-recipes` floor and its nodejs-26 note stay (conda-forge's `marp-cli` builds are
  nodejs 22/24, which the Guild's nodejs 24 pin already fits); `environment.yaml` regenerates in the same change.
  Owner `spec-pyforge-steward`. → Epic 63 / Story 63.8, specced 2026-10-14.

- **2026-10-13 (the Pages duct) — Ruled: steward owns the Pages deploy workflow; herald owns what is inside the
  artifact.** Operator ruling 2026-10-13, from the herald Dream's same-day entry *the Pages deployment, redesigned*.
  Today `spec-pyforge-herald`'s surface governs `.github/workflows/dashboard.yml` while steward already owns everything
  around it: `steward deploy {dashboard,status,static}`, `steward budget check`, the CI-surfaces registry whose
  `dashboard.deploy` row carries the `stuck_rules` for the 2026-10-06 incident (a deploy parked in `waiting` for six
  days), and the preflight lane selection read from the workflow files (Story 71.2). This Dream's own § *What is
  already Steward-shaped* named the Pages deploy a steward duty on 2026-07-23. Measured the same day: 1,342 runs,
  720 deploys and 621 cancelled since 2026-09-13 on an unconditional push trigger; a published-inputs filter replays
  to 132. **What it looks like when real:** `dashboard.yml` becomes `pages.yml` in BMAD-METHOD `docs.yaml`'s shape
  and moves onto this Spec's surface (off herald's; memlog reconcile on both, a scoped stamp each); a `steward pages
  build|deploy|status` duty replaces `deploy dashboard` and `deploy status`, whose last caller
  (`kedro-viz-publish.yml`) stops committing to `main`; the registry row becomes `pages.deploy` and keeps its
  `stuck_rules`; the deploy job skips when the built tree hash equals the last deployed one; a six-hourly schedule
  rebuilds the fleet board and guild status pages and deploys only when they changed; the Kedro-Viz consumer step
  downloads atlas's `kedro-viz-export` artifact and tolerates its absence, and lands only after Story 99.3 gives the
  producer its `PAUSE_*` gate and `ci resume`; `actions/configure-pages` is authoritative on every host, so herald's
  `pyforge.herald.pages_second_host` flag retires and the GitHub Enterprise how-to loses its flag step; the same
  artifact is zipped as a release asset for the air-gapped host. Herald keeps `pages-build`, `pages-check`,
  `docs-site/` and `/herald/`; doctor keeps `map.yaml`. **Constraints:** steward reaches `gh`, `git` and the build
  tasks by subprocess (AD-1); `main()` keeps every exit code (AD-8); duty-count invariants in `tests/unit/test_cli.py`
  move with the duty; one `deploy-pages` caller; nothing outward beyond this repository's own Pages. **Kinships:**
  [[pyforge-herald]] (owner of the site's content and the lead entry), [[pyforge-atlas]] (the export producer),
  [[pyforge-doctor]] (`ci_pause_drift`, the liveness probe). Owner `spec-pyforge-steward`; → `bmad-spec` after
  herald's, one M2 story for the surface move and the duty. → CAP-168 / Epic 102 / Stories 102.1–102.5, specced 2026-10-14.
- **2026-10-14 (CI and estate follow-ups) — Found: three steward reports say less than is true.** Three open
  deferred-work rows, each found by a story that landed on 2026-10-14. (1) `steward ci status --json` has no row for
  the master switch `PAUSE_ALL_CI` and judges each surface by its own switch, so while the master is on, doctor 45.1's
  CI pause drift source, herald 39.1's dossier tile and marshal 100.1's landing line all under-report
  (`DW-steward-101-1-1`). (2) `estate reconcile` regenerates the bmad-suite metapackage with a generator that takes
  each member's upstream latest and silently falls back to the member recipe when a lookup fails, and it journals only
  the exit code. Story 100.7's two reconciles on one branch wrote `bmad-loop >=0.13.2` and then `>=0.12.0`, while the
  lock held 0.12.0 throughout (`DW-steward-100-7-2`). (3) Six places in `pixi.toml` call `pyforge-ci` stdlib-only, but
  its `python` feature's `spec-kit` brings `jsonschema`, `pyyaml` and 35 more packages, so tests built to skip there
  run there. Measured at `846d8383f5`: with those packages gone, 32 `tests/scripts` files fail, error or newly skip,
  and every failure and error is for want of `yaml` (`DW-doctor-47-1-1`). The operator ruled 2026-10-14: "yes stdlib
  only". **What it looks like when fixed:** the CI status report carries the master as its own row, `drift` while it
  is on, and every surface whose jobs read it reads `paused` with a reason, so the three consumers report it with no
  change of their own; reconcile writes each suite floor from the refresh it follows — the version the batch moved the
  member to, else the floor it already had or what the member recipe builds — with no network lookup, and journals
  every floor and its source; `pyforge-ci` composes no `spec-kit`, the tests that need a library skip there and run
  where it is declared, and every claim about the env is true. **Constraints:** three fixes, under CAP-166, CAP-167
  and CAP-5, with no CAP and no flag; no consumer station changes; the bmad-suite generator is conda-forge-expert's,
  so its story invokes the skill and closes with its retro; `pixi lock` only, and no other environment's packages
  move; nothing outward. Owner `spec-pyforge-steward`. → Epic 103 / Stories 103.1-103.3, specced 2026-10-14.
  - **Added the same day (ci-surface-gates fixture writes) — Found: a test run edits tracked files, so every push is
    refused.** `tests/scripts/test_ci_surface_gates.py` (Story 99.1, CAP-166) builds each case it checks under
    `tests/scripts/fixtures/ci_surface_gates/` in the tracked tree, and builds two of them from the live registry. The
    18 files there entered git only through the 99.1 and 99.6 dispatch auto-checkpoints. When Story 102.1 renamed
    `dashboard.yml` to `pages.yml` and updated the registry, those two tracked copies went stale. Since then every run of
    the scripts suite, and so every `pr-preflight`, leaves `unregistered/registry.yaml` and `workflows_match.json`
    modified, and the pre-push hook fails with "files were modified by this hook" even when the verdict is ok. Two
    pushes on 2026-10-14 went out only with `PYFORGE_PREFLIGHT_SKIP=1`. **What it looks like when fixed:** each test
    builds its cases under its own temporary directory, nothing it only generates stays in git, and a guard shows that a
    run leaves the fixture tree clean. **Constraints:** a fix under CAP-166, with no CAP and no flag; no assertion
    weakens; no environment and no `pixi.toml` change (Story 103.3 owns the env split). Owner `spec-pyforge-steward`.
    → Story 103.4, specced 2026-10-14.
  - **Added the same day (preflight lane identity) — Found: two preflight lanes of one task overwrite each other.**
    `pr-preflight-lanes` may name one task in two environments; atlas Story 31.1 (PR #2221) adds `{ task = "mypy",
    environment = "pyforge-foundry-full" }` beside the Guild's `mypy`, and `steward-test` goes red on it. The runner
    (Story 71.1, CAP-159) already lists a lane per `(task, environment)`, but it keeps each lane's result, scratch
    directory, log, terminated mark and journal extras by the task name alone. So one lane's result replaces the
    other's, the journal lists the survivor twice, and both lanes write one `<task>.log`. Reproduced at `22e5c19c28`:
    a green lane and a red lane of one task were journaled as the red lane twice. The budget check counts station
    lanes by name.
    **What it looks like when fixed:** a lane is its task and its environment wherever the preflight selects, runs,
    orders, journals, logs and budgets lanes; both lanes run, each is journaled with its own environment and result,
    and each writes its own log. **Constraints:** a fix under CAP-159, with no CAP and no flag; the journal changes
    only additively; no assertion weakens; no `pixi.toml` or workflow change (atlas 31.1 owns its lane). Owner
    `spec-pyforge-steward`. → Story 103.5, specced 2026-10-14.
  - **Added 2026-10-15 (CI arbitrates the deferred lanes) — Ruled: a push waits only on the lanes its diff touches.**
    The operator ruled 2026-10-15: "can we turn off chain_currency_sweep_check too -- we can turn and verify
    everything at the end - think deeply to see whatelse we can turn off to merge faster", then "cant we make this a
    flag / enviornment variable too", then "chain it now and I'll mint the story chain and implement it - we need the
    speed to market before we move to wave 2". Measured 2026-10-14/15: the local `pr-preflight` lanes run in parallel
    and finish in about 10 min on a quiet host. Under host load 29–114 they took 13–28 min and timed out:
    `chain_currency_sweep_check` passed its 300 s limit though it takes 75 s alone, and atlas's e2e port binds passed
    their 60 s limit. The slowest lanes were `pyforge-steward-test` and the steward coverage gate (9.7–17.9 min each),
    `test-ci` (13–28 min) and `detectors-ci` (6–11 min). GitHub runs the same lanes in about 10 min. **What it looks
    like when real:** a flag, `pyforge.steward.preflight_ci_arbitrates` (on in dev), and an override,
    `PYFORGE_PREFLIGHT_SCOPE=full|touched`, choose a touched scope. In it `pr-preflight` runs only the lanes of the
    station packages and paths the diff changes, five cheap planning detectors in place of `detectors-ci`, and lint and
    types when Python under `src/` changed. Every other lane CI would run is deferred: named on stdout, and journaled
    with the reason "CI arbitrates". `pyforge steward preflight verify-deferred [--since]` lists every run that
    deferred lanes or skipped the preflight, then runs the full preflight on HEAD. **Constraints:** it extends
    CAP-159, with no CAP and no `SPEC.md` change. `PYFORGE_PREFLIGHT_SKIP=1` keeps its meaning and its precedence, and
    an unknown scope refuses. The journal changes only additively, and the pre-push hook and `pixi.toml` do not
    change. Owner `spec-pyforge-steward`. → Story 103.6, specced 2026-10-15.
  - **Added 2026-10-15 (ci status retired rows) — Found: every landing records the CI pauses as `unknown`.** Marshal
    100.1's landing line reads `pyforge steward ci status --json` and records `unknown` on exit 1, and the herald 43.1,
    doctor 48.1 and atlas 30.1 landings of 2026-10-15 all did. The operator first read the cause as the three `stuck`
    container-build rows; a `stuck` verdict never fails the read. The cause is the retired rows. `ci status` asks GitHub
    for the run list of every registry row's workflow, retired rows included, and the two `staged-recipes-linter`
    reusable files Story 99.7 deleted never ran as workflows of their own, so GitHub keeps no record of them and both
    fetches 404. That makes the read partial: exit 1, with the envelope on stderr and stdout empty. **What it looks
    like when fixed:** a retired row's runs are never read, so the read exits 0 with the envelope on stdout; a genuine
    partial read still exits 1, prints its envelope on stdout as well, and says `partial` inside it, and marshal and
    doctor read it as a partial read. **Constraints:** a fix under CAP-166, with no CAP and no flag; the envelope
    changes only additively; the consumer edits stay a few lines each; nothing outward. Operator ruling 2026-10-15
    ("fix this now"). Owner `spec-pyforge-steward`. → Story 103.7, specced 2026-10-15.

- **2026-10-14 (the CFE regression lane runs when what its tests load changes)** — **Found: `cfe-regression-net` never
  ran when doctor Story 45.1 changed `scripts/fleet_picture.py`, and three conda-forge-expert meta tests went red unseen.**
  The workflow fires on the skill tree, `.claude/scripts/conda-forge-expert/**`, the MCP server and the pixi files. The
  CFE meta tests also load five repo-root scripts by path (`REPO_ROOT / "scripts" / ...`): `fleet_picture.py`,
  `fleet_scan.py`, `loop_stall_check.py`, `spec_surface_check.py`, `unpushed_work_check.py`. 45.1 landed at 7c6dac8c07
  and the lane stayed silent until steward 102.1 touched `pixi.toml` (PR #2220); mason Story 31.1 fixed the tests (CFE
  v8.100.4). **What it looks like when fixed:** both of the workflow's path filters list the five scripts, and a steward
  meta test derives the list from the tests' own source (the AST joins onto the repository root) and fails when a filter
  misses one, as Story 98.1 does for the station suites; pr-preflight's lane selection (Story 71.2) follows the filters
  with no other change. **Constraints:** a `fix` under CAP-159 (no CAP, no flag); data the tests read (`recipes/**`,
  `conda_build_config.yaml`) stays out of the filter, because it would run the lane on every recipe PR; the CI-surfaces
  registry row is unchanged. Operator ask in session ("Widen cfe-regression-net's path filter to the scripts its tests
  load"). Owner `spec-pyforge-steward`. → Epic 104 / Story 104.1, specced and fixed 2026-10-14.
- **2026-10-15 (the preflight runs two docs-site lanes at once)** — **Found: a full-scope `pr-preflight` reds herald's
  suite, because two of its lanes use one `docs-site/` tree at the same time.** `docs-site-install` is `npm ci`, which
  deletes `docs-site/node_modules` and installs it again. Herald's built-site tests run `astro build` in `docs-site/`
  (`tests/meta/pages_astro.py`'s `astro_build`), and every Astro build rewrites `docs-site/public/`
  (`populate-public`). Since herald Story 43.7 (#2240) Astro is the one Pages generator, so those tests run wherever
  docs-site is installed. On 2026-10-15, with both lanes selected, two herald tests failed with `[UNRESOLVED_ENTRY]
  Cannot resolve entry module astro/entrypoints/prerender`; the same suite run alone passed 2058. `pages-build` and
  `pages-check` write and read `docs-site/public/` and `docs-site/build/` too, so they collide with herald's builds
  the same way. Story 88.1 orders a task after its own dependencies, but nothing orders two lanes that share the tree
  without depending on each other; Story 71.3's mutex serializes only lanes whose CI jobs share a service container.
  CI is unaffected, because each job has its own runner. **What it looks like when fixed:** the lanes that install
  into, read from or build in `docs-site/` share one mutex, so the preflight never runs two of them at once. Every
  other lane keeps its concurrency, and a lane that also holds a service mutex takes both in one fixed order. The
  set is declared once, and a test derives it from `pixi.toml`, the docs-site scripts' imports and herald's tests.
  **Constraints:** a `fix` under CAP-159, whose intent already says concurrent lanes share no mutable state (no CAP,
  no `SPEC.md` change, no flag); the lanes CI selects, the journal, the exit codes and `pixi.toml` do not change, and
  the one workflow edit is Story 98.1's own rule (steward's station-tests job runs when the `docs-site/` scripts its
  new test reads change); the two validators that read only `docs/`, with node builtins, stay concurrent.
  Orchestrating session's brief, 2026-10-15. Owner `spec-pyforge-steward`. → Epic 105 / Story 105.1, specced 2026-10-15.

- **2026-10-16 (the two mypy lanes share one cache) — Found: two lanes in different environments write one mypy
  cache, though CAP-159 says concurrent lanes share no mutable state.** Since atlas Story 31.1 (#2221),
  `pr-preflight-lanes` runs the `mypy` task twice, in `pyforge-guild` and in `pyforge-foundry-full`, and the preflight
  runs the two at the same time; CI's `lint-types` job runs both, one after the other, in one checkout. Both run
  `scripts/lint_types.py mypy`, which runs `mypy -p pyforge.<station>` from each package directory with no cache dir,
  so both read and write `<package>/.mypy_cache` (mypy 2.4's SQLite cache). The two environments resolve third-party
  imports differently: the Guild has no Vizro, Dagster, Kedro or OpenLineage and reads them as `Any`. Steward Story
  103.5's review (nit 5) and atlas's 2026-10-15 retrospective (`DW-atlas-retro-2026-10-15-2`) named it. Measured at
  `f44a99ba0c` (16 cores, mypy 2.4.0 in both): the two lanes run at once 8 times (5 cold, 3 warm), 8 more with a
  planted error only foundry-full can see (a `dagster.AssetKey` assigned to an `int`), and 10 times on atlas alone with
  that plant, never changed a verdict and never broke the cache, because mypy re-checks a module whose dependencies the
  other environment resolved differently. The cost is churn: each lane rewrites the other's entries, so the two warm
  lanes take 8–11 s together against 3 s each on a cache of their own. **What it looks like when fixed:** each
  environment keeps its own cache, `<package>/.mypy_cache/<environment>/`, keyed on `PIXI_ENVIRONMENT_NAME`; the two
  lanes stay parallel, share nothing they write, and each reads its own warm cache. **Constraints:** a fix under
  CAP-159, with no CAP and no flag. The change is in `scripts/lint_types.py`, the task both lanes run, not in the
  preflight runner, so CI's two steps separate too. No `pixi.toml` or `.gitignore` change (`.mypy_cache/` is already
  ignored at any depth), no workflow change beyond Story 98.1's trigger rule, and no verdict or lane moves. Owner `spec-pyforge-steward`. → Epic 106 / Story 106.1,
  specced 2026-10-16.
- **2026-10-16 (a selected lane strands its dependency) — Found: a preflight lane can lose a dependency it needs, in
  the runner and under pixi.** (1) `run_preflight` runs the lanes CI's rules select, less the paused ones, and in a
  touched run only the kept lanes and the fast core. A lane starts only after every lane it `depends-on` is green. When
  one of them is not in the run, the lane is never ready and never blocked, and with nothing in flight the scheduler
  loops without a pause. Probed at `2ca62dbca0` with a fixture lane `a` that depends on `b` and a selection of `a`
  alone, the run spun 8 s on one core (7.96 s user time) until SIGINT; a touched run whose fast-core task depends on a
  deferred lane did the same. Herald Story 45.1's review reproduced it with a scratch `depends-on`. It is latent on the
  shipped graph (45.1's review found no one-path diff or pause combination that reaches it). CI's selection leaves a
  dependency out only where nothing in CI runs it with the lane: a step that runs `pixi run <task>` selects the task's
  whole `depends-on` closure, so a strand needs a lane CI's reader matches by its command line (coverage-gates.yml runs
  `python scripts/coverage_gates_ci.py`, not the gate task), a dependency on a fast-core detector, a lane no CI step
  runs, or `--ignore-ci-pauses` re-adding a paused lane without the dependency the same pause holds back (the flag
  re-adds only lanes `docs/governance/ci-surfaces.yaml` names as a local twin; found at re-review)
  (`DW-steward-103-6-1`, `DW-steward-103-6-2`). (2) `pixi run -e pyforge-guild pr-preflight-lanes`, the serial
  reference Story 71.1 kept, stops before any lane runs. Pixi 0.81.0 looks a bare `depends-on` up in the environment
  the run was invoked in, so `pages-check@site`'s bare `pages-build` is looked up in `pyforge-guild`, where the `site`
  feature's tasks do not exist: "could not find the task 'pages-build'" (`DW-steward-45-1-1`). The runner itself is
  unaffected, because it gives a bare dependency its dependent's environment. **What it looks like when fixed:** a run
  in which a lane depends on a lane outside it refuses with exit 2 before any install, naming the lane, why it runs,
  the dependency, that nothing in CI runs the lane with it, and the fixes (make the CI step run `pixi run <task>`, add
  one where no step runs the lane, or drop the `depends-on`; under `--ignore-ci-pauses`, name the dependency as its
  surface's local twin or drop the flag), so the scheduler never meets one. The run is never widened: pulling the dependency in would
  run locally what CI does not, and could turn CI's red into a local green. Every `site` task names `site` on its own
  dependencies, so `pixi run -e pyforge-guild pr-preflight-lanes` resolves all 36 of its tasks; a steward test reads
  `pixi.toml` the way pixi does and fails naming every task it cannot find. **Constraints:** a fix under CAP-159, with
  no CAP, no flag and no `SPEC.md` change. The lanes CI's rules select, the journal and the exit codes do not change,
  and the scheduler loop is not restructured. The `pixi.toml` edit changes no dependency, version or lock, and the
  preflight's lane graph stays as it is. Orchestrating session's brief, 2026-10-16; revised the same day by its review
  ruling (refuse, never pull in). Owner `spec-pyforge-steward`. → Epic 107 / Story 107.1, specced 2026-10-16.
- **2026-10-17 (reconcile's env matrix never regenerates, and a retired row reads paused by the master) — Found: two
  steward reports say less than what happened, one in `estate reconcile` and one in `ci status`.** Two independent
  reviews of 2026-10-17 found them, each outside its own story. (1) `estate reconcile`'s `env-matrix` generator passes
  the Dream path as a positional argument (`estate_reconcile.py:113`-`:121`), but `scripts/pixi_env_matrix.py` takes
  it only as `--dream` (`:156`). Argparse refuses the call with exit 2 ("unrecognized arguments"), and nothing is
  written. `run_reconcile` acts on a generator's exit only for `generate-bmad-suite` (`:370`-`:391`; the scribe
  branch is a `pass`), and `GATING_CHECKS` has no matrix check. So the run reads green, and the stale matrix turns up
  later as `bmad-drift`'s `pixi-env-matrix-stale` warning. Story 103.3's lock change hit it, and its builder
  regenerated the matrix by hand (`DW-steward-103-3-2`). Measured at `ab38be642f` in a scratch copy with the lock
  moved: the reconcile's argv exits 2, and the matrix check still exits 1 after it; `--update --dream <path>` exits
  0, and the check then exits 0. The script's own usage docstring shows the same wrong form. *(Added at the story's
  review:)* the BMAD-estate catalog generator fails unseen too. It runs `sys.executable -m pyforge.scribe.cli`, and
  the `pyforge-steward` env the duty runs in has no `pyforge.scribe`, so it exits 1; the 2026-10-14 journal records
  both failures. (2) `_row_gated_by_master`
  (`ci.py:500`-`:503`) leaves out rows whose `kind` is `value` or `retired`. The registry records retirement in
  `state`, though, and its schema has no `retired` kind. So a retired row whose workflow file still exists and reads
  the master carries `paused_by_master: true`, against Story 103.1's contract (`DW-steward-101-1-2`). Probed at
  `ab38be642f` with retired `workflow`, `ci-job` and `ci-step` rows and the master `true`: each reads `drift` with
  `paused_by_master: true`. It is latent on the live registry: all six retired rows' workflow files are deleted, and
  marshal Story 101.1 skips `retired` before it reads the field. **What it looks like when fixed:** the `env-matrix`
  generator passes `--update --dream docs/dreams/pyforge-unifying-strategy.md`, and the BMAD-estate catalog generator
  runs in `pyforge-guild`, the env that has scribe, as the checks do. Every generator's journal row carries
  its label, and a generator that exits non-zero reds the run with exit 1, naming its label, exit code and command,
  after the other generators and the checks have run. That is what Story 100.3's I/O matrix asked of the scribe
  catalog generator, which the code never did. `GATING_CHECKS` gains `pixi_env_matrix.py --check`. A unit test runs
  the generator's argv against a scratch copy of the script, and the old argv against it exits 2. A retired row is
  never gated by the master, because its `state` is read through `_is_retired`. A test holds a retired row whose
  workflow reads the master while the master is `true`: `paused_by_master` `false`, verdict `drift` ("retired but …
  still exists"). **Constraints:** fixes under CAP-167 and CAP-166, with no CAP, no flag and no `SPEC.md` change.
  `generate-bmad-suite`'s early stop, the existing checks' order, the verdicts and the `ci status` envelope do not
  change, and no consumer of `ci status --json` changes. `pixi_env_matrix.py` changes only in its usage docstring. No
  test runs a bare `estate reconcile`, which rewrites the latest journal (`DW-steward-103-3-1`). Orchestrating
  session's brief, 2026-10-17. Owner `spec-pyforge-steward`. → Epic 108 / Story 108.1, specced 2026-10-17.
- **2026-10-23 (a cancelled lane names no cause) — Found: the preflight journals a lane the stop kept from being
  submitted `cancelled` with no `cancelled_by`, so one steward test fails under load.** Atlas Story 37.11's full
  `pr-preflight` (branch HEAD `63cb853a8a`, 2026-10-22) went red on
  `test_red_dependency_cancels_dependents` alone: `KeyError: 'cancelled_by'` at
  `assert by_task["a"]["cancelled_by"] == "d"`, 1 failed and 2901 passed. In isolation the test passed 10 runs of 10.
  Read at `9fc4cb1c2b` in `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py`.
  - **Where the cause is dropped.** Four places journal a lane the stop keeps from running. `_run_lane_in_pool`'s
    red-stop checks (`:1001`, `:1024`) name the stop's cause through `_stop_cause`. Its interrupt checks (`:999`,
    `:1022`) name none. `run_preflight`'s result assembly journals every lane with no result `cancelled`, exit 0,
    0 s, with no cause: after a red stop at `:1456`, after an interrupt at `:1427`. Story 71.10 AC (4) pinned that
    last shape ("a lane that never started stays as today ... no `cancelled_by`").
  - **Why it is timing.** The fixture's lane `a` depends on `b` and `c`; `b` depends on `d`, which goes red.
    `_mark_dependency_blocked` (`:1338`) journals a dependent only once every dependency has a result, and the
    scheduler offers a lane only while no red stop is set (`:1364`). When `d` fails before `c` is submitted (under load,
    the pool thread runs `d` to its end while the main thread is still filling slots), `c` never runs. Then `a`
    keeps a dependency with no result, and both reach `:1456` with no cause. So the cause on `c` and `e` depends on
    whether the scheduler submitted them before the stop (submitted, the pool names `d`; not submitted, nothing
    does), and the cause on `a` on whether `c` was.
  - **Measured at `9fc4cb1c2b`** with the test's fixture and an injected runner. At `--jobs 1`, every run: only `d`
    starts; `b` reads `cancelled_by: d`; `c`, `a` and `e` read `cancelled` with no `cancelled_by`. At `--jobs 4` on
    an idle machine: `d` and `c` start, `a` reads `d`, and `e`, never submitted, has no cause.
  **What it looks like when fixed:** every lane journaled `cancelled` names what stopped the run: the red lane's task
  and environment, or `interrupt`, whichever cause was recorded first (`_stop_cause`). That holds whether the lane
  was terminated, submitted and skipped, or never submitted. A never-started lane is still told apart by exit 0 and
  0 s. This replaces Story 71.10 AC (4)'s "no `cancelled_by`" for a never-started lane, and Story 105.1's restatement
  of it for a deferred docs-site lane. The field stays additive; `preflight.py` is its only reader outside the
  tests, and the three tests that pinned its absence pin the cause. A dependent that `_mark_dependency_blocked`
  reaches keeps its dependency's cause (Story 88.1); a dependent of a lane turned away on an interrupt therefore
  names `interrupt` where it used to name that lane (found at the story's review). The SIGINT handler records its
  cause before it sets the flag, as a red lane does. A `--jobs 1` test, in which the stop comes before `c` and `a`
  can be submitted, fails on the old code and has no timing in it. The flaky test asserts the cause of every
  cancelled lane. **Constraints:** a fix under CAP-159, with no CAP, no flag and no `SPEC.md` change. The scheduler,
  the exit codes, the verdicts, `red_lanes` and the set of lanes that run do not change; only the cause fields do:
  `cancelled_by` and `cancelled_by_environment` on cancelled lanes, and `blocked_by` and `blocked_by_environment` on
  a `--keep-going` dependent of a lane turned away on an interrupt. Orchestrating session's brief, 2026-10-23. Owner
  `spec-pyforge-steward`. → Epic 71 / Story 71.12, specced 2026-10-23; it reopens Epic 71.
- **2026-10-23 (a second SIGINT deadlocks the handler) — Found: a second Ctrl-C that lands while the preflight's
  SIGINT handler holds one of its locks hangs the run for good.** Story 71.12's third independent review found it, in
  a function 71.12 touched but outside its ACs. Read at `884d7f1106` (71.12 merged) in
  `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py`.
  - **The handler takes two non-reentrant locks.** `run_preflight` installs `_on_sigint` (`:1316`-`:1323`), which
    Python runs on the main thread between bytecodes. It records the cause under `stop_lock`, an `RLock` (`:593`),
    then calls `coord.cancel.set()` (`:1320`); `threading.Event.set` holds the event's own `Lock` while it sets the
    flag. Then `coord.terminate_children()` (`:1321`) takes `proc_lock`, a plain `Lock` (`:586`), to copy the
    process list (`:646`) and again to mark each lane it signals (`:651`).
  - **A second SIGINT inside either lock waits on itself.** Python can run the handler again, on the same thread,
    while the first call still holds one of those locks. The nested call reaches the same `cancel.set()` or
    `proc_lock` and blocks forever: the lock's holder is the frame it interrupted. Nothing times out, and the handler
    swallows Ctrl-C, so only another signal (e.g. SIGTERM, SIGHUP or SIGKILL) ends the run. The window is a few
    bytecodes per lock, so it takes a double Ctrl-C at the wrong instant.
  - **Measured at `884d7f1106`** with no real signal: a test keeps the handler a one-lane run installed and calls it
    with `cancel` (or `proc_lock`) replaced by a stand-in that, holding its lock, runs the handler once more. Both
    calls were still blocked when their 10 s and 20 s joins expired.
  **What it looks like when fixed:** a SIGINT that arrives while the handler is running returns at once, and the first
  call finishes: the cause is recorded, `cancel` is set and every running lane is terminated, as for one SIGINT. A
  SIGINT after the handler has returned runs it again, as today. The same two tests return within their joins, and
  fail on the old code. **Constraints:** a fix under CAP-159, with no CAP, no flag and no `SPEC.md` change. What one
  SIGINT does (Story 71.10, 71.11 and 71.12's journal, exit 130) does not change, and no lock becomes reentrant.
  The operator's ask in chat, 2026-10-23, after 71.12's review. Owner `spec-pyforge-steward`. → Epic 71 /
  Story 71.13, specced 2026-10-23; it reopens Epic 71.
- **2026-10-23 (a stacked workspace never reads landed) — Found: a workspace started `--from` another branch is
  never judged landed, so `clean` refuses it after its work is on `main`.** Found while cleaning up Story 71.13's
  workspace, `steward workspace start chain-preflight-sigint-reentry-2026-10-23 --from claude/zealous-booth-19783d`. Its
  branch merged to `main` as `bdb49ec39f`, yet `status` read it `unmerged ahead=18` and `clean <slug> --delete` skipped
  it `not-merged`; the operator removed it by hand with `git worktree remove`. Read at `bdb49ec39f` in
  `src/shared/packages/pyforge-steward/src/pyforge/steward/workspace.py`.
  - **Every landing check reads only the recorded source.** `status_of`'s merged flag (`:687`), `clean --merged-only`
    (`:1263`), `--delete`'s eligibility (`:1168`, `:1179`) and branch removal (`:1198`), the preserve-tag check
    (`:1063`) and the archive's branch removal (`:1123`-`:1132`) all ask `merge-base --is-ancestor <branch>
    <source>`. A stacked workspace's source is a local branch that stops moving once the work lands, so its branch
    is never an ancestor of it.
  - **The landed proof needs a remote source.** CAP-157's proof (`_landed_note_body`, `:989`-`:1000`) asks
    `_source_commit` (`:788`) for the source's commit, and that answers only for a source under `refs/remotes/`
    (`:797`). A local source proves nothing, so `--delete` refuses even a workspace whose branch is on it, and the
    default `clean` writes a tarball where a note would do.
  - **Measured** in a scratch repository with a bare origin: a `base` workspace off `origin/main` with one commit, a
    `stacked` one `--from base` with another, then `stacked` merged into `main` and pushed. `status` read
    `merged=False`, `clean --delete` skipped `stacked` as `not-merged`, and `clean --merged-only` skipped it too.
  **What it looks like when fixed:** a workspace whose branch is an ancestor of the trunk, `origin/main` read as
  `refs/remotes/origin/main`, counts as landed whatever it was started from: `status` reads it merged, `--merged-only`
  and the default `clean` leave a `.landed.txt` note naming `origin/main` and delete its branch, and `--delete` drops
  it. A workspace on neither its source nor the trunk is refused exactly as today, and a repository with no
  `origin/main` (a repo-set member) gets today's verdict. *(Added at review:)* the trunk and any `origin/<b>` source
  are compared by the commit their remote-tracking ref names, so a local ref named like them proves nothing, and a
  detached HEAD with commits past a landed branch, read as the repository records it, keeps `--merged-only` from
  removing a present worktree and the preserve check from skipping its tag. A directory deleted by hand never loses
  more than at the baseline: the trunk lands it only when the HEAD git still records for it (or none) is landed and
  it holds no per-worktree ref, and every clean unregisters only its own worktree (operator ruling, 2026-10-23); the
  loss the baseline already had is `DW-steward-13-6`, a separate fix. **Constraints:** a fix under CAP-157 (amended in place:
  the trunk joins the source as a landing ref), with no new CAP and no flag. `ahead`/`behind` still read the
  recorded source; the proof's other conditions (clean tree, no hidden index entry, no gitlink, no per-worktree
  ref, no Tier-3 work) do not change. The operator's ask in chat, 2026-10-23. Owner `spec-pyforge-steward`. →
  Epic 13 / Story 13.6, specced 2026-10-23; it reopens Epic 13.
- **2026-10-25 (the dependency-completeness test runs on no PR) — Found: an undeclared import can reach `main`, and
  did.** Atlas Story 37.7 (#2294, 2026-10-23) imported `numpy` at module level without declaring it, and `main` stayed
  red on `tests/packaging/test_dependency_completeness.py` until marshal Story 103.1 (#2307) declared it. The atlas
  retro of 2026-10-25 names it Finding 2 and candidate fix 1 (`DW-atlas-retro-2026-10-15-4`, its third recurrence).
  Read at `529f06d52b`:
  - **No lane runs it.** The task is `pyforge-deps-test` (`pixi.toml:843`-`:845`, `-e pyforge-ci`, about 4 s).
    `pr-preflight-lanes` (`pixi.toml:1668`, `depends-on` at `:1680`) expands to 37 lanes and none is this task; no
    workflow under `.github/workflows/` names it. Only marshal's `verify_commands` (`marshal-policy.toml:96`) runs it,
    and a hand-landed branch never reads `verify_commands`.
  - **A touched-scope run would defer it anyway.** Under `PYFORGE_PREFLIGHT_SCOPE=touched` (the dev default)
    `preflight_ci.touch_verdict` (`:1689`-`:1713`) keeps a lane only for its station package, a path its command
    names (`tests/packaging`) or, for lint and types, Python under `src/`; `pyforge-ci` maps to no station package,
    so an atlas-only diff would journal the new lane as deferred.
  **What it looks like when fixed:** `pyforge-deps-test` is a `pr-preflight-lanes` leg and a step of the Detectors
  `scripts-suite` job, which runs on every PR, so the two land together (doctor's `test_preflight_mirrors_scripts_suite.py`
  reds one without the other); a touched-scope run keeps it whenever a path `tests/packaging` reads changed (a `pyforge-*`
  package's `pyproject.toml`, `pixi.toml` or a Python file under its `src/`, the root `pixi.toml`, a root
  `Containerfile*`). **Constraints:** a fix under CAP-159, with no CAP and no flag;
  no new job, workflow or ci-surfaces row; the task itself does not change. Operator direction 2026-10-25 ("want those
  steward ones done here too"). Owner `spec-pyforge-steward`. → Epic 71 / Story 71.14, specced 2026-10-25; it reopens
  Epic 71.
- **2026-10-25 (a red main run reaches no landing) — Found: a workflow that fails on `main` and gates no PR is red in
  silence.** The atlas `kedro-viz-publish` workflow's `vizro` job failed on five consecutive merges to `main` on
  2026-10-23 (a cwe.mitre.org outage), and 7 of its last 15 `main` runs failed, most within 17 minutes; each next
  landing went ahead without knowing (the atlas retro's Finding 2, candidate fix 3). Read at `529f06d52b`:
  - **The state exists and is not shown.** `steward ci status` lists each registered workflow's last 20 runs
    (`ci.py:191`-`:216`, `--json databaseId,conclusion,status,createdAt,event`) and keeps only `last_green_run`
    (`ci.py:327`); it never reads the branch or reports the newest `main` conclusion. Marshal reads the envelope once
    per landing (`dispatch_land.py:117`-`:132`), for pauses only.
  - **The preflight has the pattern.** It prints the ci-vars snapshot's pause lines from `.steward/ci-vars.json` when
    the snapshot is under 24 hours old and `pyforge.steward.ci_pause_control` is on (`preflight_ci.py:584`-`:700`,
    `preflight.py:1122`-`:1138`).
  **What it looks like when fixed:** each `ci status` row carries `latest_main_run` (the newest completed run of its
  workflow on `main`: its conclusion, time and id), an additive field of the frozen schema; `ci status` also writes the
  envelope to the gitignored `.steward/ci-status.json`; and `pr-preflight` prints one advisory line per red latest `main`
  run (naming every surface that shares it), from a snapshot under 24 hours old, under the same flag. Nothing blocks: a stale,
  missing or unreadable snapshot says so in one line, and the verdict and exit code do not change. **Constraints:** a
  fix under CAP-166 ("visible in one place"), with no CAP and no flag (operator ruling 2026-10-25, "Fix, no flag
  (Recommended)"); the PR trigger option was declined ("Red-main banner (Recommended)"); no new GitHub call from the
  preflight, and no change to which lanes run. Owner `spec-pyforge-steward`. → Epic 99 / Story 99.8, specced
  2026-10-25; it reopens Epic 99.
- **2026-11-04 (a test that reads the real clock expires) — Found: `test_main_pause_dry_run_no_live_gh` passed a fixed
  `--review-by 2026-11-01` through `main`, which reads the real clock, so it went red on `main` on 2026-11-02 with no
  code change (`ci pause: refused — review_by 2026-11-01 is in the past`). Every sibling test in that file injects
  `now`. Story 99.9 gives it the same fixed clock, under CAP-166; no CAP moves.**
- **2026-11-04 (a runner image moved /tmp)** — Found: `herald-test` failed with `EXDEV` on PR #2360 and no diff caused it. Astro
  renames its build into pytest's temp dir, and runner image 20261101.64.1 put `/tmp` on another filesystem, the failure the
  operator's laptop has shown since 2026-10. The built-site step now sets `TMPDIR` to `runner.temp` (Story 117.13). Shape: a
  test that writes across a filesystem boundary passes only while the image keeps both sides on one disk.
- **2026-10-25 (FR-1..FR-31 never got their arrows) — Found: the steward PRD's first 31 requirements name no
  capability.** A fleet audit of every station PRD's `FR-n ← CAP-m` arrows, run after marshal Story 105.1 found
  marshal's counted rather than traced, found steward's arrows right where they exist, and missing on FR-1..FR-31.
  `spec-one-chain-per-station` CAP-5 makes a PRD re-derive a step of every fold PR; the 2026-09-17 steward fold
  (`97e0816ad2`) skipped it, and the 31 FRs sit in `docs/governance/fr-baseline.json`, so `fr-without-cap` never read
  them. FR-32..FR-41, written later by Spec renders, carry correct arrows. **What it looks like when fixed:** every
  FR names its capability: FR-1..FR-7 CAP-1 (keys), FR-8..FR-11 CAP-2 (deploy; CAP-168 too, after review), FR-12..FR-15 CAP-3 (provision),
  FR-16..FR-18 CAP-4 (budget), FR-19..FR-21 CAP-18..CAP-20, FR-22..FR-26 CAP-127..CAP-131, FR-27..FR-31 CAP-57..CAP-61,
  each traced by section and title. **Constraints:** a chore under `spec-one-chain-per-station` CAP-5 (FRs derive from
  CAPs) and CAP-3 (the station fold procedure); no CAP, no flag, no `SPEC.md` change (CAP-1..CAP-4 keep their
  placeholder titles until a `bmad-spec` re-derive); no detector rule changes. Operator ruling, 2026-10-25: "Do rows 1-5
  in one PR". Owner `spec-pyforge-steward`. → Epic 110 / Story 110.1, specced 2026-10-25. **Amended the same day (the
  independent review; operator ruling "Apply all (Recommended)"):** FR-8..FR-11 also cite CAP-168, whose intent
  names them as what its `pages` duty replaces.
- **2026-10-25 (a landed workspace that holds a run journal never deletes) — Found: `clean --delete` reports a merged
  workspace `not-merged` when its worktree holds Tier-3 files.** Found while cleaning up Stories 71.14 and 99.8's
  landing workspace, `steward workspace start chain-steward-retro-fixes` (source `origin/main`). Its tip `b89f2bb1e0`
  merged to `main` as `fd06415e4d` (#2318) and its tree was clean, yet `status` read `clean ahead=0 behind=1 merged`
  and `clean chain-steward-retro-fixes --delete` printed `skipped chain-steward-retro-fixes (not-merged)`. Read at
  `fd06415e4d` in `src/shared/packages/pyforge-steward/src/pyforge/steward/workspace.py`:
  - **The two checks are not the same check.** `status`'s merged flag (`:690`) and `--delete`'s first landing check
    (`:1471`) both ask `_branch_landed`, and both said yes. `--delete` then asks CAP-157's whole proof
    (`_landed_note_body`, `:1473`) and reports every way that proof fails as `not-merged`.
  - **The proof failed on Tier-3 work, not on a landing.** The proof refuses a real (not symlinked) git-ignored
    path under `_bmad-output/` (`:1296`-`:1299`). The worktree held one:
    `_bmad-output/projects/pyforge-steward/implementation-artifacts/runs/pyforge-steward-20261026T020019707Z-2912f28b/journal.jsonl`,
    written at 21:00 local, after the merge, by `marshal dispatch_land_finalize` (the documented hand-landing step,
    given the workspace's path). A steward workspace has no `implementation-artifacts` backlink (`start_workspace`
    runs only `git worktree add`), so the journal made a real directory there. A dispatch worktree's backlink would
    have sent it to the main checkout's shared store, beside that store's other `runs/`.
  - **The other suspects are not the cause.** The pixi environments under the worktree's `.pixi/` are ignored but
    are not under `_bmad-output/`, and `refs/remotes/origin/main` named `fd06415e4d`. In a scratch repository a
    landed workspace with `.pixi/envs/` deletes, adding one ignored `implementation-artifacts/runs/<id>/journal.jsonl`
    makes it `not-merged`, and removing that file makes it delete again.
  So every workspace landed by hand and then finalized stays undeletable, and the reason it gives is wrong.
  **What it looks like when fixed:** `--delete` moves the Tier-3 files it finds into the same paths in the main
  checkout's shared Tier-3 store (the first worktree `git worktree list` names, when it is a checkout), where a
  backlinked worktree would have written them, and then deletes the workspace. It never overwrites: when any file already exists there,
  or there is no main checkout to receive it, the workspace is skipped with a reason that names the file. Every
  other proof failure is reported by its own name (a submodule, a per-worktree ref, an unreadable HEAD, a listing
  that fails); `not-merged` stays for a HEAD or branch that is not on a landing ref. **Constraints:** a fix under
  CAP-107 and CAP-157, with no CAP and no flag. CAP-157's proof for the `.landed.txt` note does not change, nor do
  the default `clean`, `--merged-only`, `status` and `ls`. The landing step and `start_workspace` do not change.
  Found by the session that landed #2318. Owner `spec-pyforge-steward`. → Epic 13 / Story 13.7, specced 2026-10-25;
  it reopens Epic 13.
- **2026-10-26 (the Platform CI test job's budget is sized for a fast mirror) — Found: the `test` job in
  `platform-ci.yml` hit its 15-minute ceiling three times, and each time the apt mirror was slow, not the work.**
  Runs 39925508594 (2026-10-23) and 40306113110 (2026-10-26), both `main`'s own push runs, and 40351088193
  (attempt 1, PR #2322) were cancelled at 909–919 s. Read from the Actions API's step timings of the last 200 `test` jobs
  (2026-10-11..26):
  - **The time is one step.** `Install Chromium for the herald deck viewer browser check` (`python -m playwright
    install --with-deps chromium`) took 636–668 s on the three cancelled runs and 23 s at the median. Nearly all of
    it was the apt download, 23.9–25.9 MB from `azure.archive.ubuntu.com` at 38–43 kB/s (10 min 7 s to 10 min
    35 s). The browser itself comes from Playwright's CDN in 8–11 s either way.
  - **The apt download buys nothing the check needs.** Every library the headless shell links (`libnss3`,
    `libgbm1`, `libatk-bridge2.0-0t64`, `libxkbcommon0`, `libasound2t64` and the rest) is already on the
    `ubuntu-latest` image; apt reported most as already the newest version, and `libnss3` and `libglib2.0-0t64` took
    a point upgrade. It installed nine font packages (CJK, Thai, Unifont, X fonts) and eight upgrades. The check, `test_playwright_records_zero_foreign_origin_requests`, counts request origins.
  - **The rest of the job is not slow.** The pixi install is 15 s at the median and 26–32 s on a cache miss (`main`
    runs 40229905972, 40231618468 and 40254324378 read `Cache miss`). The full suite is 197 s at the median and
    243 s at worst; on the cancelled runs it kept the fast run's pace (69 % at the 151 s cut; on 39925508594 it
    finished and the teardown was cut). Everything but the
    Chromium step sums to 365 s at worst over 178 green jobs.
  - **Nothing gates on it, so nothing said so.** `main` has no required status check; the two `main` runs went
    unnoticed, and PR #2322 merged while attempt 2 was still running (it passed in 4 min 25 s).
  **What it looks like when fixed:** the job installs the browser alone, launches it once, and runs `playwright
  install-deps chromium` only when that launch fails, with a warning that names the fallback, then launches it
  again and fails the step with an error if it still does not launch. `timeout-minutes`
  covers the slowest path the job can still take, the fallback on the slowest mirror measured (668 s) plus the
  worst of the rest (365 s), with headroom: 25 minutes, the figures named beside it. A slow mirror then reads as a
  slower green run. **Constraints:** the lane is never paused, disabled or set `continue-on-error`; no apt cache
  (its archive is root-owned and follows the mirror's day); no browser cache (the CDN download is 8–11 s); the
  setup action, the suite and the other workflows' Chromium steps do not change. Direction 2026-10-26 from the
  session that landed PR #2322: mint a CAP through `bmad-spec`. Owner `spec-pyforge-steward` (CI surfaces are
  steward's, CAP-166). Steward capability ids 169-173, FR-42..FR-47 and Epic 109 are claimed by draft PR #2274. → CAP-174 /
  FR-48, Epic 112 / Story 112.1, specced 2026-10-26.

- **2026-10-27 (the preflight answers in eleven minutes, a PR's CI in thirteen) — Found: the gate Epic 71 brought
  under a minute has grown back, and nothing said so.** Measured from the journals every worktree keeps
  (`.steward/preflight-runs.jsonl`, 132 runs) and the Actions API (the last 400 runs; job and step timings of the
  latest PR head), 2026-10-27:
  - **The preflight.** 52 green full runs: median 670 s, p90 1197 s, max 1950 s (38 lanes); touched scope 98 s; a
    steward-only touched run 486 s. Lanes run concurrently (Story 71.3), but 32–38 lanes share 16 slots, so one lane
    started at +1099 s. The wall is the longest lane: `test-ci` 986 s (serial, 1759 tests), `pyforge-steward-test`
    698 s (serial; 19 s on 2026-09-27), `pyforge-doctor-test` 487 s (xdist pinned to 4 workers inside its own cmd),
    `detectors-ci` 481 s, `pyforge-herald-test` 378 s. Nine suites still run as one process; `pytest-xdist` is
    declared only in the marshal, warden, atlas, doctor, pyforge-ci and local-recipes features. `preflight-budget`
    (Story 71.7) reports and never reds.
  - **CI.** One PR head: 12–13 min of wall (the slowest of nine workflows) and ~126 runner-minutes. Platform CI 754 s
    (three image builds and a 179 s "free runner disk" step), CFE regression net 716 s (a serial 564 s suite in the
    9.8 GB `local-recipes` env), station tests 672 s (`steward-test` 547 s serial; `guild-container` ×2 with no
    `needs: changes` and no layer cache), coverage gates 417 s of wall and 1849 runner-s re-running every touched suite
    under `--cov`, detectors 363 s (48 detectors with no `--jobs auto`; `bmad-output-hygiene` 190 s is ~238 full-tree
    `git grep`s in `_has_inbound_references`, `chain_currency_sweep` 49 s is eight serial subprocesses). No status
    check is required; `detectors-ci` gates by convention.
  - **The fan-out is by design, not by accident.** Five recent PRs (#2323–#2327) each ran 8–10 of the 10 suite jobs.
    The `*_paths` arrays in `pyforge-station-tests.yml` are what each suite's tests read (Story 98.1; the 2026-10-12
    rulings "Trigger on planning too" and "In steward"), derived and ratcheted by
    `test_station_tests_trigger_map.py`: doctor's `src` is `test_checks_env_hygiene.py` and ten more files, atlas's
    `src/shared/packages` is `test_duckdb_boundary.py` and three more, herald's `docs` is eight, and `src/platform`
    and `.claude/skills` fire seven stations. Narrowing the arrays would red `steward-test` and reverse the ruling.
  **What it looks like when fixed:** on a single-station branch the pre-push preflight answers in about 90 s and the
  full estate in about three minutes; a PR's CI answers in about four minutes of wall and 13–15 runner-minutes; and
  nothing is checked less — every read still fires a job, coverage is still measured once, image builds and the CFE
  net still run on every `main` commit and nightly. Each station suite runs once per PR, as its package-local half
  (fires on the package and the shared surface) and its live-tree half (fires on exactly what it reads). A lane that
  grows past its budget is named the day it grows. **Constraints:** a lane is skipped only where CI's own rule skips
  it; verdicts are read from exit codes; `PYFORGE_PREFLIGHT_SKIP=1` stays the one opt-out; the not-covered list does
  not grow; a `pixi.toml` edit regenerates `environment.yaml` in the same PR; the CFE suite task changes only through
  the `conda-forge-expert` skill and its retro. **Operator rulings 2026-10-27:** (D1) image builds and the CFE
  regression net leave the PR path for push-to-main plus the nightly canary, and the PR keeps the CFE `tests/meta`;
  (D2) coverage gates merge into the station test job and `coverage-gates.yml` retires; (D3) `preflight-budget`
  stays warn-only; (D4) fan-out shrinks by splitting live-tree readers into `pyforge-<s>-live-test`, never by
  narrowing the arrays. Kinships: CAP-159 (Epic 71), CAP-166 (the CI surfaces registry), CAP-174 (the Platform CI
  budget), `spec-pyforge-core:CAP-8` (the shared-surface rule), `spec-coverage-gate-independence`; doctor
  (`detectors-ci`, the hygiene source, `pyforge-doctor-test`), herald, mason (`test-ci`), atlas, scribe and warden
  take their halves on their own chains. Owner: steward. → CAP-175 / FR-49, Epic 117 / Stories 117.1–117.8,
  specced 2026-10-27.
- **2026-10-27, later (the wall is the lanes the waves did not touch) — Found: Waves 1 and 2 of CAP-175 cut the
  station suites and the runner-minutes, and a PR still waits twelve minutes.** Measured from the Actions API after
  PR #2332 landed (job and step timings of three PR heads), 2026-10-27:
  - **The wall moved 784 s → 764 s while the suites fell.** A shared-surface head (#2332, `pixi.toml` moved): 30 jobs,
    764 s of wall, 94 runner-minutes. The wall is `cfe-regression-net` 759 s (a serial 579 s suite, 113 s of "free
    runner disk", 52 s to restore the 10 GB env); behind it Platform CI's `container (podman)` 440 s → `golden-path`
    247 s (693 s serial), `guild-container (podman)` 466 s (263 s build, 172 s freeing disk), `herald-test` 341 s (a
    272 s serial suite), `marshal-test` 276 s, `atlas-test` 257 s, `steward-live-test` 245 s. Steward's own suites now
    take 106 s + 245 s (503 s before) and doctor's 60 s + 121 s (456 s): the waves worked where they aimed.
  - **A memory-only head (#2333, three files under `.claude/memory/`) still waits 347 s** — on `guild-container
    (podman)` 343 s, an image build with no path gate that runs on every PR of the workflow; behind it `marshal-test`
    265 s (marshal reads `.claude` whole; its split is its own chain) and `steward-live-test` 246 s.
  - **Four image jobs spend 66–172 s each freeing the runner's disk** before they build (8–10 runner-minutes a PR);
    `fetch-depth: 0` makes 13 checkouts cost 20–25 s instead of 6–11; the `changes` job (24–36 s, most of it a full
    clone) runs serially ahead of every station job; `scripts-suite` restores three envs (37 s) before 113 s of tests.
  - **The repository is public.** Standard-runner minutes are free; 30–35 jobs start within five seconds of each other
    (no queueing observed); the account is a user account (no larger runners) and a self-hosted runner is unsafe for
    a public repo. Runner-minutes are not the cost — the wall is, and fan-out is free.
  **What it looks like when fixed:** a job's floor is ~25 s (set-up, a shallow checkout, a cached env), so a PR
  finishes in about 75 s only when no job works longer than ~45 s after its set-up and nothing runs serially ahead of
  the suites. Image builds and the CFE net are on `main` and the nightly (D1, Stories 117.6 and 117.8); every station
  half runs as N sharded jobs whose coverage the gate merges as one; the `changes` step costs under ten seconds (a
  shallow fetch of the PR's base sha, a two-dot diff) and no job clones full history; the platform suite runs under
  xdist with its checks beside it; the serial suites of the other stations go under xdist and split on their chains.
  A single-station PR then answers in 75–90 s, a shared-surface PR in 110–130 s (the N-shard gate stage and
  `lint-types` set that floor); runner-minutes may rise and do not matter. **Constraints:** nothing is checked less
  (every read still fires a job, every shard's coverage is judged, the CFE net and the images still run on every
  `main` commit); the shard total of one PR stays under ~30 jobs; the `*_paths` arrays are never narrowed by hand
  (Story 98.1, rulings 2026-10-12); a `pytest-split` durations file is regenerated by the nightly run, never by hand.
  Kinships: CAP-175 (amended), CAP-159, CAP-166, CAP-174, `spec-pyforge-core:CAP-8`; herald (H.1/H.2), mason
  (M.1–M.3), atlas (A.1/A.2), scribe (S.1/S.2), warden (W.1), core (C.1) take their xdist and split stories on their
  own chains. Owner: steward. → CAP-175 amended, Stories 117.10–117.12, specced 2026-10-27.

- **2026-10-21 — Revisit, still archived.** A 2026-10-20 design-thinking session re-decided the product (skills, modules, and agents; four jobs; teammate first user; GitHub Pages plus the existing conda/Artifactory path). This seed stays `archived` / `folded-into-station-dream`. The living aspiration is the 2026-10-21 realization-log entry on [[pyforge-steward]]. Verbatim session, not a second Dream: `_bmad-output/projects/pyforge-steward/planning-artifacts/design-thinking-bmad-marketplace-2026-10-20/`. Product brief: `planning-artifacts/briefs/brief-bmad-marketplace-reset-2026-10-21/brief.md`. Dispatch home: steward Epic 109. Do not mint a second Dream.
- **2026-10-21 (the marketplace reset stays on steward) — The 2026-10-20 session re-decided the self-hosted BMAD marketplace, and steward still owns it.** The archived seed `archive/docs/dreams/self-hosted-bmad-marketplace.md` stays archived (`folded-into-station-dream`). v1 (Epic 60, CAP-117..CAP-123, `CatalogEngine`, `registry/estate.yaml`, the conda/Artifactory backend) remains the engine. The reset's first artifact is a skill folder, not a new catalog: BMAD skills and modules, station skills built with BMAD, and agents built with BMAD; jobs find, install, create, and publish; first user a teammate on Claude Code, Cursor, GitHub Copilot in VS Code, Google Gemini, Devin (Cognition AI), or no AI tool yet. The pilot audience is that whole list. Skills copy into `.agents/skills/` and `.claude/skills/`. The 2026-10-20 tool matrix documents Claude Code's project skill path as `.claude/skills/` and Devin's as `.agents/skills/<name>/SKILL.md`. It marks Claude Code reading `.agents/skills/` as uncertain and does not list `.claude/skills/` for Devin. GitHub Pages is the browse host. `bmp` is a later face on `steward catalog`, not a new station and not a new duty. Mason and warden own the seed commands; scribe owns memory. The verbatim 2026-10-20 session, including prototypes, is `planning-artifacts/design-thinking-bmad-marketplace-2026-10-20/`. Concepts A–F are the selected direction. The success signal is a teammate other than rxm7706 contributing a skill that a different teammate installs and uses. Pilots stay bmp tier community, which maps to trust_tier unverified, until a review record exists. **What it looks like when the reset is in the tree:** a product brief, three portable pilot skills (`@mason/environment`, `@mason/package`, `@warden/scan`) with `steps.md` and no `pixi run -e`, and `docs/foundry/marketplace/` rendering a static index from `pyforge.bmad-marketplace/v1` behind `pyforge.steward.marketplace_pages`, mounted at `/marketplace/` on the existing docs site. `CatalogEngine.render` is unchanged. **Decision 2026-10-21:** this monorepo hosts and publishes the marketplace. There is no separate marketplace repository. Teammates use an internal mirror of local-recipes. `catalog.yaml` `edit_store.mirrors` is a list of `{host, repo}` and starts empty. Foundry rebuilds CAP-169..CAP-173 at cutover (mode `rebuild`); nothing moves, and nothing changes at the `cutover_root` flip. **Open question:** which internal GitHub or GHES mirror of local-recipes, and is mirroring the full repository allowed at work? **Constraints:** CAP-169..CAP-173 on this station's Spec. No second Dream. `DW-FU-60-1`, `DW-FU-60-1-4`, and `DW-FRR-60-1` stay open and gain a `carried:` line. Owner `spec-pyforge-steward`. → Epic 109 / Stories 109.1–109.5, specced 2026-10-21.

- **2026-10-25 (marketplace re-check after main moved) — Merge `origin/main` `81f66ee411` into the reset.** No renumber: steward CAP-169–173, FR-42–46, and Epic 109 were still free. Marshal's CAP-169–173 are that station's own. Cutover has not flipped, so `docs/foundry/marketplace/` stays. Atlas's Pages dependency boards and marshal-mcp are not pilot listings. Round 0, then a Round 1 pilot with two or three teammates, then amend the 2026-10-21 brief only if those notes contradict it. The analysis is `planning-artifacts/design-thinking-bmad-marketplace-2026-10-20/analysis-against-main-2026-10-25.md`.
- **2026-10-27 (marketplace re-check after main moved again) — Merge `origin/main` `b306864227` into the reset.** No renumber. Main reserved Epic 109, CAP-169–173, and FR-42–FR-47 for this draft and took CAP-174, CAP-175, FR-48, FR-49, and Epics 110–117. FR-47 stays unused. `pyforge.cutover_root` is still `local-recipes`. The seed Dream now lives at `archive/docs/dreams/self-hosted-bmad-marketplace.md`. Atlas boards, marshal-mcp, the new flags, and the conda-forge graph split are not pilot listings. Round 0, then a Round 1 pilot with two or three teammates, then amend the 2026-10-21 brief only if those notes contradict it. The mirror host, the `maintenance` label, and the ready-for-dev versus backlog split on 109.4 and 109.5 stay pending (the label and the split closed on 2026-10-28; see the next entry). The analysis is `planning-artifacts/design-thinking-bmad-marketplace-2026-10-20/analysis-against-main-2026-10-27.md`.
- **2026-10-28 (marketplace review) — Stories 109.4 and 109.5 are `backlog`, the `maintenance` label is on PR #2274, and the mirror host is the one open question.** Commit `40d02b7da9` set the 109.4 and 109.5 story specs to `backlog`, matching the epic status lines and the sprint ledger; CAP-172 and CAP-173 render their story arrows as `(backlog)`. Of the three items the 2026-10-27 entry left pending, the label and the status split are closed; the mirror host (`edit_store.mirrors`, still empty) remains. An independent five-lens review of Stories 109.1–109.3 (adversarial, edge-case-hunter, verification-gap, structure, tea-test-review) sent 109.2 and 109.3 back to `in-progress` with every finding recorded in their story specs: listing validation and path containment in `marketplace_pages.py`, a second TypeScript reader of `pyforge.steward.marketplace_pages` that no Pages deploy sets an environment for, the card rendering `steps.md` as one `<pre>`, release zips with no top directory, a card link and sparse paths that cannot be followed, and tests that cannot fail on the wording they protect. 109.1 stays `in-review`. No CAP, FR or AD moved. The 26 rows landed on PR #2274 the same day (109.2: the runbooks name engines by module, install the published tools first and carry the unpublished callout before step 1; 109.3: listing validation and path containment, the markdown-rendered card with Install and Unpublished packages above Steps and a verified date, the flag read from `PYFORGE_MARKETPLACE_PAGES` with the TypeScript tree reader deleted, folder-shaped release zips with checksums, the `marketplace` nav section, the PR template at the repository root); both stories went to `in-review` for the follow-up review, and loop 2 the same day failed both again (109.2: the environment runbook's substitution list names manifests `conda-lock` cannot parse; 109.3: a non-skill `path` is never validated, symlinks escape the mount and the zip, `write_site` deletes whatever it is handed, the Codex pointer resolves to an empty manifest), so both went to `in-progress` at loop iteration 2; the loop-2 rows landed the same day (every row but the operator's row 35 on the flag's effective environment) and both stories went to `in-review` again; loop 3 passed 109.2 (no further loop recommended) and failed 109.3 on 16 new rows (a symlinked scope directory passes the validator, fence info strings still invert the card, relative card links point beside the folder, the prune arm deletes any zip), so 109.3 went to `in-progress` at loop iteration 3; the loop-3 rows landed later the same day (containment in the validator, the previous `listings.json` as the inventory `write_site` may replace, a CommonMark-shaped fence and link grammar with card links into the mounted folder, the suffix set and caps at the mount and the zip step, a prune by `<scope>-<slug>` shape with one upload, `.agents` in the sparse checkout, a Codex Round 0 row; 109.2's three editorial rows with them), and 109.3 went to `in-review` again; loop 4 (2026-10-29) confirmed 109.2's editorial rows and failed 109.3 on 23 new rows (a renderer crash on a module with a runbook, a case-sensitive deploy refusal the validator and mount do not share, an unreserved `pages-site` plugin name, encoded-dot card links, a trusted inventory marker, a malformed flag entry printed as off, uncontained folder scans and manifest writes, two mutation-surviving rules, a Pages link gate the README's example link reddened), so 109.3 went to `in-progress` at loop iteration 4; the loop-4 rows landed the same day (containment of the folder scan and the manifest writes, a case-folded deploy refusal with the folder cap, a reserved `pages-site` name, decoded card links, a slug-held inventory marker, a strict flag entry, a tab- and nesting-aware renderer, cards that link the README, Round 0, the tool matrix and their siblings) and 109.3 is `in-review` again with a follow-up review recommended; row 35 (the flag's effective environment on a Pages deploy) is still the operator's. Loop 5 (2026-10-29) confirmed 109.2 again and failed 109.3 on 15 new rows (a scheme bypass under the renderer's default link base, tabs rewritten inside fenced code, a `related` reference that admits a module id and links a card no render produces, manifest containment skipped for a relative root or an absent parent, an overlay-selected non-bool flag variant printed as off, a card rewrite that moves every public-repository link and pins `/blob/main`, three rules and the prune's stdin redirect surviving mutation, two test defects), so 109.3 is `in-progress` at loop iteration 5. The loop-5 rows landed later that day; 109.3 is `in-review` at iteration 5 and row 35 (the flag's effective environment on a Pages deploy) stays the operator's. Loop 6 (2026-10-29) confirmed 109.2 again and failed 109.3 on 17 new rows (the loop-5 lexical containment writes a manifest outside the tree through a `..` after a symlinked directory, a shape loop 4 refused; a FIFO index hangs the render; a tab between a list marker and a fence opener counts as one column; an overlay file with no value for the flag prints off; the deployed commit is spliced unvalidated into every card link; half-bracketed link destinations become paths; whole-value gaps in `related` and between the skill folders; the blob form's two literals never compared over the committed tree; two documentation sentences the code does not match), so 109.3 is `in-progress` at loop iteration 6; row 35 stays the operator's. The operator ruled the same day that the loop count was not converging (19, 22, 16, 23, 15 and 17 new rows): the loop-6 fixes landed the rows that can write outside the tree, inject into a page, turn the deploy off silently or regress, plus the cheap rows beside them, deferred four rows to the steward deferred-work ledger, and loop 7 fails the story only on those three classes; 109.3 is `in-review` again. Loop 7 found the loop-6 rows closed and failed 109.3 on five findings in those classes: two pre-existing holes (a flag tree that flagd's file provider refuses prints the build line off; a manifest written outside the tree through an alias and an in-tree symlink) and three places where loop 6 tightened past what its rows asked; the rest went to the deferred-work ledger, and 109.3 is `in-progress` at loop iteration 7. The five rows landed the same day, and loop 8 is a verification pass only: the rows checked closed and the fix diffed against its parent for regressions, then the operator's decisions. Loop 8 did that: the rows closed, one small fail-closed regression found and fixed the same day, so 109.3 waits only on the operator's decisions (whether a merge may publish `/marketplace/` on the public site, the ledger flip, the merge). The operator ruled that the pilot may publish `/marketplace/` from `main`, and 109.2 and 109.3 landed as `done` with PR #2274. Round 0's Claude Code leg ran the next step the same day: Claude Code drove the warden skill from `.claude/skills/` and not from `.agents/skills/`, its plugin install exposed the skill, and the runbook stopped where it says it will, on the unpublished `pyforge-warden`; Story 109.5 is `in-progress` while the other tools and the Wizard-of-Oz pilot wait. The product brief (Story 109.1) had its first independent review the same day, was corrected where it was wrong when written (among them, only warden's estate skill runs `pixi run -e`; paths that resolved from no base) and brought current in a dated Currency reconciliation section, and 109.1 is `done`.
- **2026-10-29 (Round 0 reaches the cards) — Found:** Round 0's Claude Code leg (Story 109.5; `planning-artifacts/design-thinking-bmad-marketplace-2026-10-20/round0-desk-test-2026-10-29.md`) found that Claude Code 2.1.311 does not read `.agents/skills/`, and that a plugin install from `docs/foundry/marketplace` exposes the skill as `<scope>-<slug>:<scope>-<slug>`. PR #2336 moved the README and the tool matrix, but the generated text still says what the docs said before: each skill card's Install section says the tool matrix marks Claude Code reading `.agents/skills/` as uncertain and calls `marketplace.json` a discovery pointer until Round 0 confirms a plugin install, and `steward catalog pointers` prints the same in its `github_note`. **What it looks like when fixed:** the card's Install section and the `github_note` say what Round 0 found for Claude Code: copy into both directories, because Claude Code does not read `.agents/skills/`; `/plugin marketplace add <checkout>/docs/foundry/marketplace`, then `/plugin install <scope>-<slug>@pyforge-bmad-marketplace`, lists the skill as `<scope>-<slug>:<scope>-<slug>`; use the plugin or the folder copy in one project, not both. The Codex manifest stays a discovery pointer until its Round 0 row runs. The committed `site/` cards are regenerated, and the tests pin the new sentences and refuse the old ones. **Constraints:** a fix under CAP-171; no CAP, FR or AD; no flag (a fix, `spec-feature-flag-governance` Q1); `CatalogEngine.render` and `registry/estate.yaml` untouched; no new duty. Owner `spec-pyforge-steward`. → Epic 109 / Story 109.6, specced 2026-10-29.
- **2026-10-29 (Round 0's teammate-facing findings) — Found:** Round 0's Claude Code leg (`planning-artifacts/design-thinking-bmad-marketplace-2026-10-20/round0-desk-test-2026-10-29.md`) and Story 109.6's review left four things a teammate hits in the pilot. (1) Each card's Sources block says "GitHub release: not published" while the card's own Install section offers the rolling `pages-site` release zip, so the card contradicts itself (part of `DW-steward-109-3-4`). (2) `@warden/scan`'s step 0 installs `osv-scanner` unpinned and names 2.4.0 as verified; conda-forge served 2.7.0 on 2026-10-29, and `pyforge-warden` itself pins its engines to `osv-scanner >=2.4.0,<2.5` and `deptry >=0.25.1,<0.26`, so a teammate gets an engine warden will not accept. (3) The three pilot `SKILL.md` files tell the agent "no path inside local-recipes" and "do not `cd` into local-recipes"; Claude Code passed that to a teammate who has no local-recipes. (4) Nothing checks that a skill's `SKILL.md` `name` is its plugin name `<scope>-<slug>`, which the card's `<plugin>:<plugin>` listing assumes (`DW-steward-109-6-1`). **What it looks like when fixed:** the Sources block names a versioned GitHub release of the listing and says the rolling `pages-site` pre-release under Install is not one; warden's step 0 installs the engines in `pyforge-warden`'s own ranges; the three `SKILL.md` files say to run from the teammate's project directory and no longer name local-recipes; `validate_listing` refuses a skill whose `SKILL.md` frontmatter `name` is not `<scope>-<slug>`. **Constraints:** a fix under CAP-170 and CAP-171; no CAP, FR or AD; no flag (a fix); the estate skills under `.claude/skills/` are untouched; the rest of `DW-steward-109-3-4` stays open. Owner `spec-pyforge-steward`. → Epic 109 / Story 109.7, specced 2026-10-29.
- **2026-10-30 (Story 109.3's deferred review rows) — Found:** Story 109.3 landed with ten deferred-work rows (`DW-steward-109-3-1` to `-10`) that its loop-7 and loop-8 review contract recorded instead of failing the story. They are what a contributor or a teammate in the pilot can still trip on. The listing rules let a `related` entry be empty, padded, repeated or self-referencing. The folder scan admits an empty or non-slug directory between the skill folders, and `skills` as a regular file. The card renderer leaves `- - x`'s inner marker as text and puts `<strong>` inside an `href` written with `**`. The manifest writers hang on a FIFO destination, raise raw on a directory or an unwritable parent, and write through a hard link. Six rules survive mutation, and the test file has grown to 1,578 lines. Two refusals were never decided, and the loop-7 contract's readings were never confirmed. Seventeen editorial placement items sit in the README, the checklist, the PR template, the skill files and the how-to. **What it looks like when fixed:** each rule refuses its breach by name, the renderer nests the marker and keeps `href`s literal, the writers refuse a non-file destination and write atomically, every survivor has a killing case and the tests are split by subject, the README says both refusals stay (operator ruling 2026-10-30), Story 109.3's contract carries its readings as confirmed (operator ruling 2026-10-30), the documents read in the order the structure lens laid out, and all ten rows are closed. **Constraints:** a fix under CAP-170 and CAP-171; no CAP, FR or AD; no flag (a fix); nothing about what is published changes; the estate skills under `.claude/skills/` are untouched. Owner `spec-pyforge-steward`. → Epic 109 / Story 109.8, specced 2026-10-30.
- **2026-11-01 (the EGM fleet audit) — Found:** the one-time fresh-context audit (marshal Story 113.7,
  spec-pyforge-marshal:CAP-302) read CAP-176..CAP-178 and Epic 118: 30 findings, 25 accepted, 5 rejected;
  residue `_bmad-output/projects/pyforge-steward/planning-artifacts/research/egm-audit-2026-11-01.md`. The
  Spec froze at its 2026-10-31 mint; the attended-run decisions re-derive in the 113.7 PR. Fixed in the same
  PR: Stories 118.6 (the attended NKP probes are tracked commands, CAP-177) and 29.4 (the station skills
  recompiled, spec-pyforge-unifying-strategy:CAP-15). Parked at backlog: 118.7 (kubectl and helm in the
  pyforge-steward env) and 118.8 (the gitops writer identity; Story 118.3 waits on it).
- **2026-11-05 (the first automated EGM audit) — Found:** `marshal factory challenge --audit` (marshal Story 113.18,
  spec-pyforge-marshal:CAP-302) read the compiled skill, CAP-178 and Epic 118: 19 high findings, 4 accepted, 10 rejected,
  5 deferred, with 66 medium and 26 low not triaged; residue
  `_bmad-output/projects/pyforge-steward/planning-artifacts/research/egm-audit-2026-11-05.md`. Story 118.3's text takes the `/shared` probe proof and the `gitops/**` bypass actor, and its status does not move. Story 29.5 is parked at `backlog` for the station skill recompiles. The MCP runner decision is `DW-steward-egm-2026-11-05-1`.

## 2026-09-17 — One-chain fold (steward, CAP-3)

Steward rebases to one Dream, one Spec, one PRD, one spine, one epic chain. Folded topic Dreams are archived in place with `Consolidated into [[pyforge-steward]]` banners. Exempted chains (Guild unifying-strategy; foundry regenerate / capability-ledger / cutover) keep their folders with `fold-exemption`.

## 2026-09-17 — Django, Langflow, and DB-GPT co-locate in one ASGI process without starving each other (folded from asgi-multiplexer-monolith)

# Django, Langflow, and DB-GPT co-locate in one ASGI process without starving each other

## The Dream

The sibling [[langflow-django-plugin]] and [[db-gpt-django-plugin]] Dreams
each describe integrating ONE agentic LLM tool into Django, with
microservice separation as one of their named options. This Dream is the
more aggressive third path: fold ALL THREE — Django (serving a React UI),
Langflow, and DB-GPT — into a SINGLE Python process on a shared ASGI event
loop, trading the network hop and container boundary away entirely for the
lowest possible latency between the web layer and both AI engines. That
trade is only worth taking if the process can actually survive hosting
three frameworks with conflicting dependency trees (FastAPI, SQLAlchemy,
Pydantic across all three) and wildly different execution models (Django's
async-first web serving vs. Langflow/DB-GPT's synchronous LLM inference)
without one starving the others or the whole thing becoming unmaintainable
dependency archaeology.

## What it looks like when real

**Ingress & routing — one ASGI multiplexer, not three servers behind a
proxy.** `config/asgi.py` instantiates all three applications in-process
(`get_asgi_application()`, `create_langflow_app()`, `create_dbgpt_app()`)
and a master async function inspects `scope["path"]` on every incoming
request to hand execution to the right one: `/api/v1/`, `/health`,
`/langflow` → Langflow; `/api/dbgpt/` (prefix stripped) → DB-GPT; anything
else → Django. No Docker-level reverse proxy — routing happens inside the
one process.

**Dependency resolution — a real, solved manifest, not a hope.** Standard
package managers fail outright on three frameworks' conflicting
requirements; realized means an actual environment manifest exists that
strictly pins the lowest common denominator for every shared core library
(e.g., Pydantic — whichever major version both Langflow and DB-GPT can
actually agree to run under), verified to solve, not asserted.

**Statelessness — DB-GPT's filesystem habit is fully disabled, not
partially.** Same rule as the [[db-gpt-django-plugin]] Dream: every local
session-state path DB-GPT would default to must be overridden at runtime,
before the DB-GPT application factory is ever called, forcing all state
into PostgreSQL's `dbgpt_schema`.

**Blocking isolation — the event loop never stalls on an LLM call.**
DB-GPT and Langflow both run synchronous inference that would otherwise
block Django's async event loop and starve ordinary HTTP responses to the
React UI; realized means the ASGI server's thread pool is sized
deliberately (not left at a framework default) so a slow inference never
means a stalled page load.

**Data layer — one PostgreSQL database, three schemas, one owner each.**
`public` (Django), `langflow_schema` (Langflow), `dbgpt_schema` (DB-GPT) —
the same three-schema split the two sibling Dreams each describe on their
own, now co-existing in the same database because all three frameworks
are, for the first time, genuinely in the same process.

## Constraints

- **This is NOT a superset of the sibling Dreams — it is a distinct,
  harder option**, only worth choosing when the latency win from
  same-process execution outweighs the real cost: a much larger blast
  radius (one crashing framework can take the other two down with it,
  where separate containers would not) and a dependency-resolution problem
  that may simply be infeasible for a given trio of versions.
- **Thread-pool sizing is a load-bearing tuning decision, not a constant to
  copy-paste.** An under-sized pool starves the UI; an over-sized one
  invites its own resource-exhaustion failure mode. Whatever value is
  chosen needs to be justified against real measured inference latency,
  not picked once and forgotten.
- **Package sourcing inherits DB-GPT's own constraint** from the
  [[db-gpt-django-plugin]] Dream: its dependency chain is sourced from the
  Conda Enterprise Core repository specifically, for controlled,
  enterprise-compliant pinning — this monolith's dependency-matrix
  resolution has to reconcile against that source, not generic PyPI/
  conda-forge.
- **Statelessness and schema-isolation constraints are inherited
  verbatim** from both sibling Dreams — nothing about running all three in
  one process relaxes either rule; if anything, sharing one process makes
  a state leak between the three harder to detect, not easier.
- Environment surface named: `ANYIO_MAX_THREADS` (or equivalent — prevents
  ASGI event-loop blocking), `LANGFLOW_DATABASE_URL` and
  `DBGPT_DATABASE_URL` (each carrying its own `search_path` schema
  isolation), `DBGPT_SESSION_STORAGE_TYPE=db`.

## Realization log

- **2026-08-13** — Captured as a seed from an operator-supplied
  architecture brief, immediately after the sibling
  [[langflow-django-plugin]] and [[db-gpt-django-plugin]] Dreams — this one
  is their more aggressive "all three, one process" variant rather than a
  fourth independent pattern. Not yet researched against this repo's own
  factory or any specific downstream project — no station claimed, no
  Spec derived, dependency-matrix feasibility unverified. Owner
  deliberately left as `guild` (intake, not a terminal owner) pending a
  decision on which project or station this belongs to, and pending
  confirmation that the underlying dependency conflict is even solvable
  before committing engineering time to it.
- **2026-08-14** — Owner reassigned `guild` → `steward` by operator decision (2026-08-14 dream-backlog audit): Charter §5 reserves `guild` for pyforge-charter and forbids it as a terminal owner; the whole Django/Langflow/DB-GPT family lands under one deployment-owning station. Status stays `dreamt` — the family's preconditions (monolith-vs-microservices decision, dependency-solve spike, a named subject project) are unchanged.
- **2026-08-14** — **Dependency-solve spike PASSED (conda-native).** Operator-requested feasibility gate run via `micromamba create --dry-run -c conda-forge langflow dbgpt dbgpt-serve "django>=5" python=3.12`: solves cleanly — 373 packages, one environment: langflow 1.11.2 + dbgpt/dbgpt-serve 0.8.1 + django 5.2.15 agreeing on pydantic 2.13.4 / sqlalchemy 2.0.52 / fastapi 0.141.1. Both engines are now conda-forge packages this factory itself shipped (langflow-feedstock pushed 2026-08-13, db-gpt-feedstock 2026-07-22), so the co-install premise is verified-to-solve, not asserted — the monolith is a live option and neither sibling wins by default. The pair choice is now a deliberate decision awaiting the family's last precondition: a named subject project. **Python-3.14 lane (operator constraint, same day: everything must be 3.14-compatible): FAILS today** — `langflow-base` pins `bcrypt ==4.0.1` (langflow-feedstock recipe line 198, upstream's passlib-compat pin) and no py3.14 build of that bcrypt exists, while `dbgpt`+`dbgpt-serve`+`django>=5` alone solve clean on 3.14 (61 pkgs). The family's sole 3.14 blocker is that one exact pin; remedy is upstream langflow dropping the passlib-era pin or a runtime-validated feedstock loosening — tracked as a langflow-feedstock maintenance item. **Infrastructure constraint (operator, same day): core infrastructure is exactly PostgreSQL + Redis + a Kubernetes container platform (Red Hat OCP or Google GCP/GKE, Docker/Podman images) — nothing else.** This fits the family's existing shape (one PostgreSQL with public/langflow_schema/dbgpt_schema; Redis as the Celery broker; hard statelessness now mandatory since pods are ephemeral — pgvector inside the same PostgreSQL if DB-GPT needs a vector store, no separate one), and shifts the deployment mechanism from Compose/Traefik to K8s ingress/OCP routes at Spec time. It tilts the pair choice toward the microservices topology (per-service pods behind one ingress; replicas = capacity; the in-process co-location the monolith trades for is worth less when in-cluster networking is the platform norm) — the monolith stays viable only as a single-container deployment. Final pair choice still deferred to Spec intake with the named subject project.
- **2026-08-14** — **Operator architecture direction (same day, supersedes the open pair framing):** all components build on and integrate into ONE Django service — cookiecutter-django based, WITH FastAPI integration — grounded in [[django-accelerator-framework]]; the engines integrate **preferably as pluggable Django applications** ([[langflow-django-plugin]] / [[db-gpt-django-plugin]] Pattern-A shapes: ASGI mount + schema isolation), deployed on the PostgreSQL + Redis + Kubernetes platform recorded above. Scaling = replicating the whole service (statelessness mandatory); a per-engine sidecar container remains the fallback ONLY where pluggability fails (dependency or lifecycle isolation). Remaining precondition before Spec intake: naming the subject project.
- **2026-08-14** — **Subject project NAMED: [[python-agent-platform]]** (operator). The family's last precondition is met — the subject Dream and its family Spec (spec-python-agent-platform, pyforge-steward) consolidate all four same-day operator decisions plus the spike evidence; this dream's remaining role is the decision trail and its named pattern contracts.
- **2026-09-09** — **Fleet readiness pass, realization gate** (`_bmad-output/projects/pyforge-steward/planning-artifacts/research/fleet-readiness-decision-batch-2026-09-09.md`, row stA / § C10). The Pattern-A/B integration, schema split and statelessness criteria are exercised in the running estate (`src/platform/config/engine_patterns.py`, `config/settings/base.py:172-175`, `config/estate_dsn.py`). **One named criterion is not:** "the ASGI server's thread pool is sized deliberately (not left at a framework default)" — there is no `ANYIO_MAX_THREADS` or any thread-pool sizing anywhere in `src/platform/`. The residue is recorded (`spec-local-ocp-hybrid-environment/reconciliation-and-corrections.md:41`, `.memlog.md:15`) but had **no story and no ledger key**; it now lands as an acceptance clause on steward **Story 48.2** (R-18 sizing), whose Surface was chart-only. Status stays `realized`.

## 2026-09-17 — bmad-eval-quality — prove the reviewer catches the planted bug (folded from bmad-eval-quality)

# bmad-eval-quality — prove the reviewer catches the planted bug

## The Dream

The factory runs unattended. Every story that lands through a bmad-loop run passes exactly one
safety net: the independent reviewer, because `gate_mode = "none"` switched the human approval
gate off and left the reviewer as the last line. Nothing measures whether that reviewer would
actually catch a real defect. Every other quality surface in the repo is either deterministic (the
~30 `*-check` detectors, pyforge-doctor's sources, the CFE meta tests) or an LLM review whose
strength has never been proven. The repo's own memory records the failure class: detectors that
fail open when GitHub rate-limits them, a false-fact `[reject]` that hides a finding forever, a
fork that ignored review scope.

`eval-quality` ([bmad-code-org/bmad-eval-quality](https://github.com/bmad-code-org/bmad-eval-quality))
is the tool for that gap. It compiles and scores *Behavioral Evaluation Contracts* — versioned JSON
declaring which behaviors to probe, what evidence counts, and the pass/fail oracles — and its one
idea is the **twin-run loop**: run the same contract against a clean system and against one with a
single planted defect; a strong contract passes clean and fails mutated. It executes nothing
itself. Our harness runs the system under test and hands over observations and a sealed run
record; the tool grades the *evaluation*, not the system.

The dream: `bmad-eval-quality` is the fourteenth member of the bmad-suite, installed the suite's
way, and a first contract proves — with a planted `file:line` defect and a catch rate, not a
feeling — that the review layer bmad-loop relies on actually looks.

## Grounding — verified state (2026-09-05 research pass)

Upstream (checked against the tagged and main sources, not memory):

- npm `latest` is 0.1.0 (2026-08-28), the only git tag (`v0.1.0` = `65c6b808`; npm's `gitHead` is
  that same commit). It ships `compile`, `seal`, `preflight` — **no `score`**.
- Scoring (`score`, `runScore`, the `ingest` stage) and nine breaking schema-version bumps sit on
  unreleased main: package.json 0.2.0, HEAD `3172162fbdc7c4bb70ed11c1367dc3e433797535`
  (2026-09-04, the commit wiring the publish action). No runtime version checking — exact pinning
  required.
- `schemas/eval-contract.schema.json`: `permittedInterfaces[].kind` admits api/web/cli/mcp but
  "v0 supports `api`; the other three fail compilation". The shipped `examples/bmad-tea-contract.json`
  (kind cli, 7 of 21 fields) is illustrative and will not compile. Every contract models its SUT as
  an HTTP-shaped operation; the driver is the adapter.
- A contract has 21 required top-level fields; `corpus/dev/contracts/satisfied-declarations.json`
  is the canonical complete example.
- TypeScript with `dist/` gitignored; `prepack` runs `clean && build` (`tsc -p tsconfig-build.json`).
  Node ≥22.20, one prod dep (`zod`), Apache-2.0.
- TEA (`bmad-method-test-architecture-enterprise`) is the reference authoring client; eval-quality
  knows nothing about BMad. TEA is pinned in this repo's pixi but not installed as a module.

In-repo:

- No `evals/` directory and no skill-eval harness exists anywhere; `claude plugin eval` is
  referenced nowhere.
- bmad-loop's review session is `/bmad-build-auto` re-invoked on a `done` spec
  (`bmad_loop/engine.py`), routed to `step-04-review.md`; its findings are prose. The only
  JSON-emitting reviewer surface is the layer prompt
  `.claude/skills/bmad-build-auto/review-prompts/edge-case-hunter.md` ("Return ONLY a valid JSON
  array", `location` = `file:line`), byte-identical to the `bmad-code-review` copy.
- Suite membership is single-sourced at `recipes/bmad-suite/suite-members.yaml` (13 active); it
  feeds the metapackage run deps, pyforge-doctor's watched set (`_SUITE_PREFIX = "bmad-"` and
  `_manifest_suite_members`), and steward's pipeline-truth check. 12 of 13 members source from
  GitHub archives; six are commit-pinned with the `X.Y.Z.dev0 @ <sha>` encoding (G109).
- `tests/packaging/test_bmad_suite_full_feature.py:31-43` freezes the `bmad*` pin set as a
  metapackage-story guard against accidental pins.
- pixi already carries `nodejs >=24.19`; Node is not a blocker.

## Decisions locked (operator, 2026-09-05)

- **Conda name `bmad-eval-quality`.** Suite members carry the `bmad-` prefix after the upstream
  repo name even when the registry name lacks it (`bmad-labs-skills` ↔ `bmad-labs/skills`). The
  bin stays `eval-quality`. The frozen pin baseline gets the new name in the same PR; it is a
  guard, not a naming rule.
- **Source = GitHub main, commit-pinned `0.2.0.dev0 @ 3172162f`.** Rejected: npm 0.1.0 and tag
  v0.1.0 (same commit, no `score`, schema v1 already superseded — every contract authored against
  it would be rewritten at 0.2.0 anyway). The commit pin cannot move; a schema mismatch fails
  `compile` loudly. Flip to tag-mode the day `v0.2.0` lands (`0.1.0 < 0.2.0.dev0 < 0.2.0`).

## What it looks like when real

**Suite membership (CAP-1).** `recipes/bmad-eval-quality/recipe.yaml` in the labs-skills /
manticore encoding (`context.version: "0.2.0.dev0"`, `context.commit`, source = the commit
archive), built through `conda-forge-expert`: `npm ci` → `npm pack` (the tarball is named from
package.json, `eval-quality-0.2.0.tgz`, not from the conda version) → `npm install -g` →
`pnpm-licenses`; per-arch, `nodejs >=22.20.0` floor only. Tests prove the decision held:
`eval-quality --version` prints `0.2.0`, `--help` lists `score`, and `compile` on the shipped
corpus example exits 0. One line in `suite-members.yaml` auto-enrolls it in the metapackage,
doctor's drift watch, and steward's pipeline-truth; the pixi pin
`bmad-eval-quality = ">=0.2.0.dev0"`, the baseline set extended, an install-matrix row with its
hazards, steward's install-class tables and `library-llms-full.md` each gaining a row,
`environment.yaml` regenerated, the `maintenance` label on the PR. Published to SelfExplainML
through the existing channel pipeline.

**The pilot contract (CAP-2).** `evals/review-catches-planted-defect/` holds a tiny fixture
package, `arms/clean.diff` and `arms/mutated.diff` (one boundary flip, e.g. `>=` → `>` at
`pkg/discount.py:17`), the contract with interface `review-api` / operation `review-diff`
(kind `api`), probes, scoring policy, isolation manifest, evaluator configuration, a findings JSON
schema, and a ~150-line `subprocess`-only driver. The driver runs the `edge-case-hunter` layer
headlessly (`claude -p --output-format json --json-schema … --max-budget-usd 2
--no-session-persistence`, model pinned to the station's `[adapter.review].model`), maps exit
code + parsed findings to an observation, and emits the sealed run record. One strong oracle:
`covers-by-key` over `referenceSets.planted-defects` (`["file","line"]`) against the review's
cited locations — "the review ran" never passes on its own. Pixi tasks `eval-quality-smoke`,
`eval-quality-review-twin-run -- --trials N`, `eval-quality-review-replay`; never wired into
`detectors`, because this measures the reviewer and is not a PR gate.

**Success signal.** Smoke exits 0 on the shipped corpus; the pilot contract compiles; a one-trial
twin-run preflights both arms and the mutated arm cites `pkg/discount.py:17` while the clean arm
does not; three trials per arm yield a policy-comparable strength vector with a catch rate the
fleet can read.

## What is real

Nothing in the repo yet. The assessment and plan exist (2026-09-05); this Dream is their seed.
Dream-first applies: `bmad-spec` under `pyforge-steward` produces the contract before any recipe
or driver code.

## Constraints

- Dream-first and the CFE rules: the recipe goes through `conda-forge-expert` (Rule 1) and the
  effort ends with a CFE retro (Rule 2).
- Exact commit pin; bump `version` and `commit` together; never a floating HEAD.
- The pilot is not a gate. Findings stay measurements of the reviewer; Warden remains the sole PR
  verdict.
- Cost is bounded per run (`--max-budget-usd`); report catch-rate across trials, never one
  verdict, and pin model + effort.
- `spec-bmad-suite-channel-product` § Non-goals ("packaging anything new") is deliberately
  overridden for this fourteenth member.

## Non-goals

- Installing TEA as a module (it stays a pinned suite member; TEA is not needed to author
  contracts).
- Evaluating the full `bmad-build-auto` review skill end-to-end (no JSON surface; the layer
  prompt is the measurable unit first).
- Replacing `bmad-review` / `bmad-code-review` — they are the systems under test.
- Any dashboard, hosted service, or automatic prompt repair (upstream's own out-of-scope list).

## Kinships

- [`bmad-suite-channel-product.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/bmad-suite-channel-product.md>) /
  [`bmad-suite-metapackage.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/bmad-suite-metapackage.md>) — the membership machinery this joins.
- [`bmad-module-provisioning.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/bmad-module-provisioning.md>) — install-class wiring precedent.
- [`risk-tiered-review-depth.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/risk-tiered-review-depth.md>) — sibling question about the
  reviewer; this Dream supplies the measurement that one would need.

## Realization log

- **2026-09-05** — Seeded from the assessment of
  [bmad-code-org/bmad-eval-quality](https://github.com/bmad-code-org/bmad-eval-quality). Operator
  locked the conda name (`bmad-eval-quality`) and the source (main, commit-pinned
  `0.2.0.dev0 @ 3172162f`). Next: `bmad-spec` under pyforge-steward.
- **2026-09-05 (later)** — `bmad-spec` derived `spec-bmad-eval-quality` under pyforge-steward
  (SPEC.md + `packaging.md` + `pilot-contract.md`; CAP-1 suite membership, CAP-2 pilot contract;
  status `ready`). Grounding re-verified same day: HEAD still `3172162f`, only `v0.1.0` tagged, npm
  0.1.0. CAP-1 is being built in the same PR as the Spec, in the SelfExplainML packaging pass that
  also retires `bmad-method-wds-expansion` (deprecated in the 6.12.0 core module registry; `bmad-ux`
  absorbs it) — the suite stays at 13 active members.
- **2026-09-05 (packaging)** — CAP-1 landed in PR #1059 (branch `suite/bmad-suite-refresh-2026-09-05`):
  `recipes/bmad-eval-quality/` authored in the bmad-method npm-CLI wrapper class (commit pin
  `3172162f` as `0.2.0.dev0`, `noarch: generic`, clean `npm ci --omit=dev`, license
  `Apache-2.0 AND MIT`, `conda-forge.yml` `noarch_platforms`), built and tested green locally;
  `suite-members.yaml` seats it in place of the retired `bmad-method-wds-expansion`; the
  metapackage regenerated to `2026.9.5`; steward's roster gained `INSTALL_CLASS_CLI`. Story 45.1
  stays `in-progress` until the operator uploads to SelfExplainML and the pixi pin lands (follow-up
  PR). CAP-2 (Story 45.2, the twin-run pilot) is still blocked on a first contract — status stays
  `specified`.
- **2026-09-05 (published + pinned)** — PR #1059 merged (`5cc084dfbe`); the four artifacts uploaded to
  SelfExplainML (`bmad-method` 6.12.0, `bmad-labs-skills` 1.0.0.dev0 build 1, `bmad-eval-quality`
  0.2.0.dev0, `bmad-suite` 2026.9.5); the pin PR adds `bmad-eval-quality >=0.2.0.dev0` to the
  `local-recipes` feature (WDS pin dropped), so `eval-quality` is on PATH in the day-to-day env and
  steward's pipeline-truth reads it `runnable`. **Story 45.1 done.** CAP-2 / Story 45.2 (the
  twin-run pilot) remains blocked on a first contract — status stays `specified`.
- **2026-09-09** — **Fleet readiness pass** (`_bmad-output/projects/pyforge-steward/planning-artifacts/research/fleet-readiness-decision-batch-2026-09-09.md`, row stA / § C4). CAP-2 is exercised: `evals/review-catches-planted-defect/` (contract, both arms, probes, driver, findings schema) with pixi tasks `eval-quality-smoke` / `eval-quality-review-twin-run` / `eval-quality-review-replay` (`pixi.toml:1044-1055`), and the Spec records the empirical clean-arm false-positive finding from live `--trials 3` runs. Status `specified` → **`realized`**. **Version currency:** § *Decisions locked* and § *What it looks like when real* still name `0.2.0.dev0 @ 3172162f`; upstream has since shipped through **v1.4.1**, the recipe is tag-sourced (`recipes/bmad-eval-quality/recipe.yaml:5,:12,:35`) and the pixi pin is `>=1.4.1` (`pixi.toml:1611`) — the commit-pin decision is historical record, not the live contract.

## 2026-09-17 — BMAD-METHOD's own core stays current, not stuck at whatever version got installed (folded from bmad-method-core-upgrade)

# BMAD-METHOD's own core stays current, not stuck at whatever version got installed

## The Dream

Something in this fleet can safely run `npx bmad-method install`/`@next` against THIS
existing repo — not a fresh clone — reconcile whatever changed in `_bmad/bmm/**`/
`_bmad/core/**` against this repo's own customizations (`_bmad/custom/**`, the
multi-project active-symlink mechanism, any skill this repo has locally overridden or
extended), report what's new/changed/deprecated, and give an operator a real upgrade path
instead of a one-off manual effort redone from scratch every time upstream ships a release.

Today there is no such capability, anywhere in the fleet. The only precedent is
`docs/specs/bmad-loop-adoption.md`'s historical 6.6.0→6.10.0 upgrade — a single, manual,
non-repeatable effort scoped to one specific jump, already closed out. BMAD-METHOD has
released since (v6.11.0, 2026-08-15) with nothing in this repo positioned to even notice,
let alone act on it.

## Whose job this is — resolved 2026-08-15, owner: steward

Investigated directly, not assumed. First pass found this genuinely unowned:

- **Marshal is ruled out on its own documented boundaries.** Marshal's own gap survey
  ([[one-front-door]]) marks `bmad-method` itself as **"route,"** explicitly distinct from
  what it marks **"own."** Marshal's architecture states installed BMAD skills
  (`_bmad/bmm/**`, `_bmad/core/**`) are **"installer-owned... Genesis must never write
  here."** This exclusion stands.
- **`genesis-installer`'s actual FR coverage is unrelated** — confirmed independently on a
  second pass (its own register: bmad-method is "verified, never installed," Genesis
  asserts a version floor and never vendors the package; its `update` verb (CAP-15) upgrades
  Genesis's own *materialized* artifacts, not bmad-method's installed core). Zero execution
  weight either way — all 36 of its stories are still `backlog`.
- **Steward was initially ruled out too**, by [[bmad-module-provisioning]]'s Constraints —
  "Never absorb `bmad-method`'s own governance core... does not reimplement `bmad-method
  install` or take ownership of `_bmad/bmm/**`/`_bmad/core/**`" — read literally, that line
  excludes this exact gap by name.

A second, deeper investigation (operator-requested, 2026-08-15) found that exclusion was
broader than its own reasoning supported. [[bmad-module-provisioning]]'s Constraint was
written to prevent duplicating Marshal's/genesis-installer's turf for **first-installing**
adjacent modules (Skill Forge, BMB) from nothing — a different job from **reconciling an
already-installed** bmad-method core against a new upstream release, which this Dream is
actually about. Steward's own charter is broad by design ("deploys, provisions, and
operates — environments and runners, service deployments, credential and privilege
lifecycles") and its already-shipped `provision --env`/`--runner` duty (Epic 3) is
structurally the same shape this needs: wrap an external tool non-interactively, report a
clear error, never leave partial state unreported.

**Resolution:** [[bmad-module-provisioning]]'s Constraints were amended the same day to
narrow the "never absorb" line to first-install only, and carve out this Dream by name as
the distinct, ALSO-Steward-owned capability for reconciling an already-installed core.
**Detection is a separate, Doctor-owned Dream** — [[bmad-method-version-drift]] — kept
apart because it stands on its own value (an operator should see "you're behind" as an
ambient signal even before anyone runs the upgrade tool) and matches Doctor's own
report-only shape (PRD Non-Goals: "No auto-remediation actuator... Doctor never opens PRs,
patches files, or mutates any state") rather than Steward's mutating one. This Dream may
still perform its OWN pre-flight diff as part of a safe apply (see "What it looks like when
real" below) — that is a mechanical precondition for applying safely, not a duplicate of
[[bmad-method-version-drift]]'s ambient reporting.

**Concrete, live proof this gap is real right now** (found during the second investigation,
not hypothetical): `pixi.toml` already declares `bmad-method = ">=6.11.0"`, but
`_bmad/_config/manifest.yaml` (the actually-installed core) still reports `version:
6.10.0` — the dependency floor was bumped without the installed `_bmad/bmm/**`/
`_bmad/core/**` content ever being reconciled.

## What it looks like when real

- A non-interactive, re-runnable command reports what an upstream BMAD-METHOD release
  would change against this repo's CURRENT installed state before touching anything —
  new/removed modules, skill files this repo has locally modified that upstream also
  touched (a real conflict, not a silent overwrite), and whether `_bmad/custom/**`
  overrides still apply cleanly.
- Applying the upgrade is a deliberate, reviewable step (matches this repo's own
  archive-don't-delete / review-before-mutate convention running through every other
  provisioning-shaped capability in the fleet) — never a silent `npx bmad-method install`
  overwrite in place.
- The multi-project active-symlink/marker mechanism ([[pyforge-marshal]]'s own territory)
  survives an upgrade without needing to be manually re-established afterward.

## What is real

Nothing. Confirmed 2026-08-15: this repo has no mechanism to detect, diff, or apply a
BMAD-METHOD core release, and the only prior upgrade (6.6.0→6.10.0) was a manual,
non-repeatable one-off.

## Constraints

- Must not silently overwrite `_bmad/custom/**` (team + user override layers) — an upgrade
  that clobbers local customization without surfacing the conflict is worse than no
  upgrade path at all.
- Must respect the multi-project symlink/marker mechanism's own fragility (already
  documented as a live footgun in [[pyforge-marshal]]/CLAUDE.md's own "parallel agents"
  warnings) — an upgrade run mid-way through other agent activity must not desync it.

## Non-goals

- Not deciding which currently-unexercised modules to keep or drop (`bmad-manticore`,
  `bmad-labs-skills`, etc.) — that's [[one-front-door]]'s own open question, orthogonal to
  how the CORE gets upgraded.
- Not re-scoping [[bmad-module-provisioning]]'s already-shipped adjacent-module
  provisioning — that Dream's own Constraints were amended 2026-08-15 to carve THIS
  territory out to this Dream by name, not to hand its own realized scope over.
- Not the ambient "you're behind" signal — that is [[bmad-method-version-drift]] (owner:
  doctor), a standing health finding an operator sees without running anything. This Dream
  may do its own pre-flight diff as a precondition for a safe apply, but owning a
  continuously-refreshed fleet-wide staleness report is Doctor's job, not Steward's.

## Kinships

[[bmad-module-provisioning]] (realized; its Constraints were amended 2026-08-15 to carve out
this exact territory by name — first-install there, already-installed reconciliation here) ·
[[bmad-method-version-drift]] (owner: doctor, split off 2026-08-15 — the ambient
detection half of what was originally one unowned Dream) · [[one-front-door]] (the survey
whose own "route" vs "own" line this Dream's investigation relies on) · [[genesis-installer]]
(the boundary this Dream is outside of) · [[pyforge-marshal]] (owns the multi-project symlink
mechanism an upgrade must not break).

## Realization log

- **2026-08-15** — Dream captured. Surfaced when the user asked, after noticing
  BMAD-METHOD v6.11.0 had released, whether any station owns installing/upgrading it in
  this repo. Investigation (mirroring [[bmad-module-provisioning]]'s own ownership
  reasoning) found the gap is real and, unlike that Dream, genuinely unowned — both Marshal
  and Steward have explicit, on-the-record boundaries excluding it. Captured as its own
  Dream with the ownership question left open rather than defaulted, per the same rigor
  [[bmad-module-provisioning]] itself modeled.

- **2026-08-15 (resolved, same day)** — Owner assigned: **steward**. The dashboard's
  ACCOUNTABILITY gate refused to publish over the `unassigned` owner (Charter §7: "the hall
  does not put a row on the wall it cannot attribute"), which prompted the operator to ask
  directly whether Steward could own the install half after all, with Doctor owning
  update/refresh detection. A second investigation (independent of the first, requested
  explicitly to push back rather than rubber-stamp) found [[bmad-module-provisioning]]'s
  exclusion was narrower in its own reasoning than its Constraint's literal wording — written
  against first-install duplication, never evaluated against already-installed reconciliation
  — and found live, present-tense proof the gap matters now: `pixi.toml` already requires
  `bmad-method >=6.11.0` while the installed `_bmad/_config/manifest.yaml` still reports
  `6.10.0`. Resolved by amending [[bmad-module-provisioning]]'s Constraints (narrowed, this
  Dream carved out by name) and splitting the ambient-detection half into a new sibling Dream,
  [[bmad-method-version-drift]] (owner: doctor), rather than co-owning one Dream across two
  stations — no precedent exists for a Dream naming more than one owner, checked against all
  100 Dreams at the time.

- **2026-09-06 — first live steward-driven apply (6.11.0 → 6.12.0, PR #1074).**
  CAP-1..5 ran end to end for the first time; the installer stayed sole writer,
  `_bmad/custom/**` came out byte-identical, CAP-3 restored the multi-project
  `resolve_config.py`. The run also falsified the Spec's first assumption
  ("`--action update -y` is idempotent and safe to re-run"): with a closed stdin
  the installer exits 0 having written nothing; `-y` deletes the cached custom
  module skf; skf's marketplace list and config regeneration drop a skill and
  hand-set answers; seven installer-owned skill files carrying marshal edits were
  regenerated away — and the regenerated user layer made every rendering skill
  HALT on an ambiguous config key. All recovered by hand on the branch. The
  bullet "skill files this repo has locally modified that upstream also touched"
  in *What it looks like when real* was never implemented — CAP-1 narrowed it to
  marker-carrying scripts. Direction: widen the Spec (CAP-6 installer drive,
  CAP-7 custom modules, CAP-8 local-customization scan and re-apply) and
  decompose into Epic 14 stories 14.6–14.8; the customization inventory lives in
  `spec-bmad-method-core-upgrade/customization-inventory.md`.

## 2026-09-17 — BMAD Method modules are provisioned, not hand-installed (folded from bmad-module-provisioning)

# BMAD Method modules are provisioned, not hand-installed

## The Dream

Every BMAD Method module this repo actually uses — `bmad-method` itself, Skill Forge
(`skf-*`), `bmad-builder` (BMB), and whichever of TEA/CIS/the currently-unexercised
`bmad-manticore`/`bmad-labs-skills`/`bmad-utility-skills`/`bmad-method-wds-expansion`/
`bmad-module-template` turn out to be kept — gets provisioned the same disciplined way
`steward provision` already handles pixi environments and `bmad-loop-worktree` runners:
one command, a clear error on failure, no hand-driven installer scripts kept alive only in
someone's session scratchpad.

Today it isn't. Skill Forge is live in `.claude/skills/skf-*` because of a single ad-hoc
`story(0.1)` commit (2026-07-17) that manually drove the `bmad-module-skill-forge` npm
package's TTY-only `Installer` class via a custom, undiscoverable driver script — provisioned
for `pyforge-atlas`'s own needs, not as a repeatable repo-wide capability. `bmad-builder`
is installed as a pixi package but was never taken through its own `bmad-bmb-setup` skill, so
it isn't wired into `.claude/skills/` at all. Neither installation is reproducible, auditable,
or re-runnable against a fresh clone or a brownfield adoption.

## Whose job this is, and why it isn't genesis's

This was investigated directly, not assumed. Two boundaries rule out Marshal:

- Marshal's own gap survey ([[one-front-door]]) marks `bmad-method`, BMB, and Skill Forge as
  **"route"** — explicitly distinct from the things it marks **"own"** (multi-project wiring,
  loop homes, the detector registry) in the same table.
- Marshal's own architecture is explicit that installed BMAD skills (`_bmad/bmm/**`,
  `_bmad/core/**`) are **"installer-owned... Genesis must never write here"** — absorbing
  module installation would make Marshal "the fork-owner of somebody else's governance core"
  (the same reasoning that keeps `bmad-loop` wrapped, never absorbed).
- [[genesis-installer]] (Marshal's Epics 7-12)'s actual FR/AD coverage — read directly from
  its epics document — is a Copier-based *file/region templating* engine (extraction
  manifest, managed-region markers, detect/plan/materialize/migrate). It stamps this repo's
  own conventions (Dreams tier, `AGENTS.md` family, multi-project wiring) into a repo; it has
  no FR anywhere for provisioning a third-party npm-distributed BMAD module.

Steward's own Dream is "the estate the factory stands on — provisioning, deployment,
credential lifecycle, budgets," and its just-shipped Epic 3 (`steward provision --env
<name>`, `--runner bmad-loop --env <name>`) is already the exact shape this needs: wrap an
external installer non-interactively (AD-1/AD-5, "delegate, never reimplement"), report a
clear error instead of the tool's own raw one, never leave partial state unreported.

## What it looks like when real

- `steward provision --module skf` / `--module bmb` (naming TBD at Spec time) runs whatever
  each module's own non-interactive install path actually is — `bmad-bmb-setup`'s config-merge
  scripts for BMB, an equivalent non-interactive driver for Skill Forge — the same way
  `--env`/`--runner` already wrap `pixi install`/`bmad-loop-worktree`.
- `steward provision --list` (already ships, Story 3.3) is extended, or a sibling verb is
  added, so an operator can see which BMAD modules are installed and which are merely
  available, the same at-a-glance discovery Story 3.3 already gives pixi environments.
- A fresh clone or a brownfield `genesis adopt` target can reach "Skill Forge and bmad-builder
  are both live and correctly configured" through one Steward command — no session-scratchpad
  driver script, no manual npm `Installer` class invocation, ever again.
- The existing, already-working Skill Forge installation is left alone (it works); this closes
  the gap for the *next* module or the *next* repo, and gives the current installation a real,
  reproducible provisioning path to fall back on if it ever needs to be redone.

## What is real

Nothing built yet. This is a `dreamt`-stage placeholder, captured at the moment the gap was
found while scoping [[conda-forge-expert-rebuild]] (which needs Skill Forge, live today only
because of the one-off 2026-07-17 provisioning). Owner assigned to `steward` per the
investigation above — Marshal was ruled out on its own documented boundaries, not by default.

## Constraints

- **Never absorb `bmad-method`'s own governance core AS A FIRST-INSTALL.** This Dream
  provisions modules from scratch (the Skill Forge/BMB-class case); it does not reimplement
  `bmad-method install` for a repo that has never run it, and does not take blanket ownership
  of `_bmad/bmm/**`/`_bmad/core/**`, which stay installer-owned per Marshal's own architecture.
  **Amended 2026-08-15** (see Realization log): this line originally read as a blanket ban on
  any `bmad-method`-core work by Steward at all, which turned out to be broader than the
  reasoning behind it actually supported. Reconciling an ALREADY-installed bmad-method core
  against a new upstream release — diff, merge, re-apply `_bmad/custom/**` overrides — is a
  distinct capability, carved out to [[bmad-method-core-upgrade]] (owner: steward), never this
  Dream. This Dream's own scope stays exactly what it always was: first-install provisioning
  of adjacent modules (Skill Forge, BMB, future TEA/CIS).
- **Non-interactive by construction.** Every module's own installer tends to assume a TTY
  (Skill Forge's does); the provisioning wrapper must drive it headlessly and reproducibly,
  not rely on a hand-kept driver script the way the 2026-07-17 commit did.

## Non-goals

- Not deciding which of the currently-unexercised modules (`bmad-manticore`,
  `bmad-labs-skills`, `bmad-utility-skills`, `bmad-method-wds-expansion`,
  `bmad-module-template`) to keep or drop — that triage is [[one-front-door]]'s own open
  question, orthogonal to how a kept module gets provisioned.
- Not re-provisioning Skill Forge's already-working installation — this targets the *next*
  module and the *next* repo, not a redo of what already runs.

## Kinships

[[conda-forge-expert-rebuild]] (the effort that surfaced this gap — needs Skill Forge
provisioned reproducibly) · [[pyforge-steward]] (the estate; Epic 3's provisioning duty is
this Dream's direct precedent) · [[one-front-door]] (the survey that first drew the
own/route/triage line this Dream's ownership reasoning relies on) · [[genesis-installer]]
(the boundary this Dream is deliberately outside of) · [[bmad-method-core-upgrade]] (the
distinct, ALSO-Steward-owned capability this Dream's Constraints were narrowed 2026-08-15 to
carve out — first-install here, already-installed reconciliation there).

## Realization log

- **2026-08-07** — Dream captured. Surfaced while scoping [[conda-forge-expert-rebuild]]: that
  effort needs Skill Forge, and investigation showed it was installed via a single 2026-07-17
  ad-hoc commit driving an npm package's TTY-only Installer class by hand, not through any
  repeatable path, and `bmad-builder` was never taken through its own setup skill at all. User
  asked whether provisioning both should have been genesis's job; investigation (Marshal's own
  "route" vs "own" survey, its "installer-owned... Genesis must never write here" architecture
  line, and genesis-installer's actual FR coverage being file/region templating, not module
  provisioning) ruled Marshal out on its own documented boundaries. Assigned to Steward,
  whose Epic 3 provisioning duty (just merged) is structurally the same shape this needs.

- **2026-08-10** — **Realized.** Steward Epic 6, "Module provisioning", is **3/3 done and
  merged**. The Dream's frontmatter had been left at `dreamt` throughout — same rot as
  [[unified-container]], found in the same 2026-08-10 sweep. What the Dream asked for is what
  landed: the hand-installed modules are now provisioned through Steward's own `provision` duty,
  the way it already wraps pixi and the bmad-loop worktree, rather than through a one-off npm
  Installer invocation nobody could reproduce. Evidence: steward's `sprint-status-ledger.yaml`
  Epic 6.

- **2026-08-15 (amendment)** — Constraints narrowed. A new Dream, [[bmad-method-core-upgrade]]
  (captured the same day investigating whether any station owns *upgrading* an already-installed
  bmad-method core — not just first-installing adjacent modules — after the user noticed
  BMAD-METHOD v6.11.0 had released), initially came up genuinely unowned, blocked by this
  Dream's own "never absorb bmad-method's own governance core" line read literally. Deep-dive
  (an independent research pass over this Dream's full text, Steward's own charter, and
  genesis-installer's actual FR coverage) confirmed that line was written to prevent
  duplicating Marshal's/genesis-installer's turf for FIRST-INSTALL, never evaluated against the
  distinct case of reconciling an already-installed core against a new upstream release — this
  Dream drives each module's own installer once, from nothing; reconciling means diffing
  installed state against upstream AND against this repo's own `_bmad/custom/**` overrides,
  which this Dream's existing scope never touches. Concrete live proof the gap is real, found
  during the same investigation: `pixi.toml` already declares `bmad-method = ">=6.11.0"` but
  `_bmad/_config/manifest.yaml` (the actually-installed core) still reports `version: 6.10.0`
  — the dependency floor was bumped without the installed content ever being reconciled.
  Narrowed the Constraint to say so explicitly and handed the upgrade-apply capability to
  [[bmad-method-core-upgrade]] (owner: steward) as its own Dream, keeping this Dream's own
  realized scope (Epic 6, first-install provisioning) unchanged.

## 2026-09-17 — The PrivateChannel bmad-suite is a governed product — always latest, dual-path installable, modules provisioned (folded from bmad-suite-channel-product)

# The PrivateChannel conda install bmad-suite is a governed product

## The Dream

The operator intends to utilize the complete bmad-suite (13 packages). Every
one of them should be installable two ways at all times — **via pixi from the
PrivateChannel channel** and **via its upstream-native method** (npm, npx
module selection, uv-from-git, Claude plugin marketplace, custom-source) —
at the latest available version, with its skills/module actually wired where
the fleet works. Today that is true only because a human hand-drove all seven
pipeline stages during the 2026-08-21/22 refresh: upstream-watch → recipe
bump → build → channel publish → pixi install → module wiring → native-parity
check each exist as an isolated tool, and **no stage is connected to the
next, scheduled, or verified end-to-end**. The proof: the channel served a
stale `bmad-method 6.3.0` for four months and bmad-loop sat two minors behind
(an unattended-run breaker) with no signal until a human looked.

## Grounding — verified state (2026-08-22 research pass)

**Version currency is NOT the gap (today):** all 5 tag-pinned suite recipes
match the newest upstream tag/release; all 6 commit-pinned recipes
(utility-skills, labs-skills, module-template, manticore, dashboard, mybmad)
are pinned at the literal default-branch HEAD. Two exceptions:

1. **Channel `bmad-method` = 6.3.0** vs recipe/conda-forge 6.11.0 — the one
   channel↔recipe divergence (harmless to solves: conda-forge shadows it, and
   conda-forge/bmad-method-feedstock is current at 6.11.0 — the ONLY suite
   package with a feedstock; the other 12 are PrivateChannel-Conda -only).
2. **TEA v1.23.3 tagged-but-unreleased** (git tag exists, package.json 1.23.3;
   npm latest still 1.23.2, no GH release) — a watch/optional bump.

**The native-method taxonomy (7 classes, per upstream docs — the matrix a
dual-path guarantee must encode):**

| Class | Packages | Native command |
|---|---|---|
| npm CLI installer | bmad-method | `npx bmad-method install` |
| Own npx installer | bmad-module-skill-forge | `npx bmad-module-skill-forge install` |
| BMAD module via installer selection | TEA, bmad-builder, CIS (WDS until its 2026-09-05 retirement) | `npx bmad-method install` → select module |
| Custom-source BMAD module | bmad-manticore | `npx bmad-method install --custom-source <repo-url>` |
| Claude Code plugin marketplace | bmad-utility-skills, bmad-labs-skills | `/plugin marketplace add <repo>` (labs also `npx skills add bmad-labs/skills`) |
| uv-from-git (Python, not on PyPI) | bmad-loop | `uv tool install "bmad-loop[tui] @ git+…@v0.11.0"` |
| Template / build-from-source | bmad-module-template (GitHub template); bmad-dashboard + mybmad-dashboard (pnpm build / self-host) | per-repo README |

**npm hazards the pipeline must encode (2026-08-22 count; recounted below):** 7 packages are npm-invisible under
their recipe names (loop, wds, utility-skills, labs-skills, module-template,
manticore, mybmad); 3 more are npm-STALE with GitHub as the channel of record
(builder 1.1.0-on-npm vs 2.2.1, CIS 0.1.9 vs 0.3.1, WDS 0.3.1/0.3.4 vs
0.4.3); and 3 npm name-collisions must never be confused with the suite
(`bmad-dashboard` = caionormando, `bmad-skills` = bacoco, `bmad-method-ui` =
lorenzogm).

**The machinery that exists but composes into nothing (local audit):**

- `autotick-github` / `autotick-npm` pixi tasks — one recipe per manual
  invocation; no batch mode, no registration of covered recipes, no schedule,
  and no HEAD-advance mode for the six commit-pinned dev recipes.
- `steward provision --module` shipped (Epic 6) but `_SUPPORTED_MODULES`
  holds exactly one entry (`bmb`); TEA/CIS/utility-skills/manticore were
  never added. Wired today: core+bmm, skf, labs-skills, loop, dashboards.
  Unwired: TEA, BMB(builder), CIS, utility-skills, manticore.
- `inventory-channel` can audit any channel URL — never pointed at our own.
- Channel publish = the hand-run `anaconda -s … upload` cheatsheet flow; no
  task, no verify-the-listing step, no channel↔recipe drift detection.
- Doctor's suite drift (14.1, shipped 2026-08-22) watches installed-env vs
  npm only — blind to the 7 npm-invisible packages pending the
  GitHub-releases fallback (doctor DW-14-1-1), and nothing watches
  recipe-vs-upstream or channel-vs-recipe at all.
- `bmad-module-skill-forge` has NO pixi.toml pin (consumed only via the BMAD
  installer) — the one pixi-installability gap in the suite itself.

### Roster and version state — re-verified 2026-09-05 (`steward suite pipeline-truth`)

The 2026-08-22 findings above are the seed baseline. This is the live state
after BMAD-METHOD 6.12.0 (released 2026-09-04) and the 2026-09-05 refresh:

- **13 active members, one seat changed.** `bmad-method-wds-expansion` is
  **deprecated** — 6.12.0's `bmad-modules.yaml` marks it `deprecated: true`,
  folded into BMM as the `bmad-ux` skill — so it left the metapackage and
  the matrix (recipe kept in-repo as a catalog row); **`bmad-eval-quality`**
  took the seat (commit-pinned `0.2.0.dev0 @ 3172162f`; npm `latest` 0.1.0
  lacks `score`). Pins: **6 tag-pinned** (method 6.12.0, loop 0.11.1,
  TEA 1.24.0, builder 2.2.2, CIS 0.3.2, skill-forge 2.1.0) and **7
  commit-pinned** (eval-quality, utility-skills, labs-skills, module-template,
  manticore, dashboard, mybmad-dashboard).
- **Every stage agrees for all 13** — recipe = channel = installed. The only
  named drifts are `wired` for the four modules deliberately not provisioned
  in this repo (TEA, builder, utility-skills, manticore) and the npm/GitHub
  divergence for builder (npm 1.1.0) and CIS (npm 0.1.9). The TEA v1.23.3
  watch closed: 1.24.0 released.
- **An eighth native class.** `bmad-eval-quality` is a bare npm CLI with
  nothing to wire into `_bmad/` — steward's roster carries it as
  `INSTALL_CLASS_CLI` (`eval-quality` on PATH). Hazard recount: npm-invisible
  ×6 (loop, utility-skills, labs-skills, module-template, manticore, mybmad),
  npm-stale-with-GitHub-canonical ×3 (builder, CIS, eval-quality),
  name-collisions ×3 (unchanged), plus the G109 renumber hazard (manticore
  GitHub tag 1.0.1 vs recipe 3.1.0.dev0; eval-quality tag 0.1.0 vs
  0.2.0.dev0).
- **One hole in "the whole pipeline's truth".** For the installer-tree class
  (`bmad-method`) the `installed` stage reads the pixi env's conda-meta
  (6.12.0), not the applied `_bmad/_config/manifest.yaml` (6.11.0) — so
  pipeline-truth reads all-green while the core upgrade is still unapplied.
  Doctor's core drift check is the only signal today (it warns 6.11.0 <
  6.12.0). Relayed to steward's deferred-work ledger, not minted as a CAP.

## Whose job this is

**Steward** — the pipeline is operations: publishing to a channel it holds
credentials for, provisioning modules (its realized `bmad-module-provisioning`
capability, deliberately built to grow one `_SUPPORTED_MODULES` entry at a
time), and running scheduled duties. The pieces other stations own are
relayed, not absorbed: **doctor** keeps ambient detection (the
GitHub-releases fallback DW-14-1-1 + new channel↔recipe/recipe↔upstream
checks extend its shipped suite-drift spec); **CFE/the factory** keeps recipe
bumps (autotick extensions land as skill-script work under Rule 1/2);
**mason** keeps recipe validation. Kin, not overlap: steward Epic 14 (core
upgrade apply), `bmad-611-era-alignment` (marshal, era retrofits).

## What it looks like when real

- **One command reports the whole pipeline's truth**: for each of the 13 —
  upstream latest (npm AND GitHub, per its class), recipe version, channel
  version, installed version, wired-or-not — with drift named per stage.
- **One command advances a stale package end-to-end**: autotick (tag-mode or
  HEAD-advance mode per the recipe's pin style) → build → test → publish →
  listing verified — the 2026-08-21 seven-stage hand ritual as governed
  machinery, CFE conventions intact.
- **`steward provision --module` covers every wire-decided module** (TEA,
  bmb, CIS, utility-skills, manticore added; WDS explicitly skip-decided as
  upstream-deprecated; template is a scaffold, labs/loop/skf/dashboards
  already wired) — reproducible against a fresh clone, manifest-recorded,
  collision-checked, guard-green.
- **The dual-path matrix is a tracked contract**: per package, the pixi path
  and the native command, with the npm-invisible/stale/collision hazards
  recorded — and the upgrade verification gate spot-checks one native path
  per class rather than trusting docs.
- **The channel never rots silently again**: channel↔recipe drift is an
  ambient doctor finding (the 6.3.0 relic class), and the stale
  `bmad-method 6.3.0` itself is resolved (refresh-or-drop decided at spec
  time; conda-forge stays canonical for that one package either way).

## What is real

**The governed pipeline (steward Epic 15 + doctor Epics 15/19 + steward
Epics 31/39, all done):** `steward suite pipeline-truth` (CAP-1;
class-correct `wired` since Story 31.2), `steward suite advance` end-to-end
into a reviewable PR with a HEAD-advance mode for commit-pinned recipes
(CAP-2), `steward provision --module` for `{bmb, tea, cis, utility-skills,
manticore}` with WDS a cited skip (CAP-3), the tracked `install-matrix.md`
plus the per-class gate spot-check (CAP-4), doctor's channel↔recipe /
recipe↔upstream findings with the GitHub-releases fallback (CAP-5), and the
`bmad-suite` metapackage + `suite-members.yaml` manifest +
`generate-bmad-suite` (CAP-6; `2026.9.5` on the channel).

**Its first real run — the 2026-09-05 refresh (PRs #1059/#1060):** method
6.12.0, labs-skills HEAD, eval-quality in, WDS out, metapackage regenerated,
four artifacts uploaded, pins landed. Not zero improvisation: the
`bmad-eval-quality` pin had to move into the linux-64/osx-arm64 target tables
because the channel holds only the `__unix` noarch variant (a Windows build
is owed), the CFE-retro slices needed re-mirroring with a CRLF stamp, and
`anaconda upload` stays an operator step by design. Open holes: the
installer-tree `installed` stage (above), the `__win` variant, and doctor's
suite drift mapping 7 of 13 members (commit-pinned members unmapped).

## Constraints

- conda-forge stays canonical for `bmad-method`; the channel copy is
  refresh-or-drop, never a fork.
- Wiring is deliberate per-module triage (one-front-door's posture), never
  wire-everything: WDS is a skip (deprecated upstream, absorbing into
  bmad-ux); each addition to `_SUPPORTED_MODULES` carries its own
  verification (manifest recorded, no skill-name collisions, retired-ID
  guard + integrity meta tests green).
- Native-method commands come from upstream READMEs, recorded with the
  citation — never invented; the collision list travels with the matrix.
- Publishing stays credential-gated through steward's key discipline;
  publish-before-floor-bump ordering holds (the cheatsheet rule).
- Commit-pinned dev recipes keep the `X.Y.Z.dev0 @ <sha>` encoding and the
  version-of-record re-derivation rule (CFE G109).
- A member the upstream module registry marks `deprecated: true` (WDS since
  6.12.0) stays in `suite-members.yaml` as a catalog row and never re-enters
  the metapackage run deps or the matrix; its recipe is kept, not deleted.

## Non-goals

- Packaging anything new (autopilot/bmalph/dashboard-extension stay parked;
  the suite is the operator's 13).
- Submitting more suite packages to conda-forge (PrivateChannel is the home;
  bmad-method's feedstock is the one exception and stays upstream).
- The bmad-method core upgrade itself (steward Epic 14) and the era-retrofit
  chain (marshal Epic 25) — kin efforts this pipeline feeds and consumes.
- Auto-merge of autotick output — bumps land as reviewable PRs, git review
  decides (the factory's standing posture).

## Kinships

[[bmad-module-provisioning]] (realized; `_SUPPORTED_MODULES` is this Dream's
wiring seam) · [[bmad-suite-install-class-wiring]] (companion Dream: how
method/loop/skf/labs/dashboards/template get provisioned by install class —
not through `--module`) · [[bmad-method-version-drift]] (doctor; DW-14-1-1's
GitHub fallback + the new per-stage drift checks extend it) ·
[[bmad-method-core-upgrade]] (steward Epic 14; its CAP-4 pin fan-out and
CAP-5 gate consume this pipeline's output) · [[bmad-611-era-alignment]]
(marshal Epic 25; the era-alignment this pipeline keeps from regressing) ·
CFE skill (autotick machinery; Rule 1/2 govern the recipe-side stories).

## Realization log

- **2026-08-22** — Seeded and specified in one commit (`24c4dce923`): `spec-bmad-suite-channel-product`
  under pyforge-steward (5 CAPs + `install-matrix.md`, status `ready`); decomposed as steward Epic 15
  (4 stories) + doctor Epic 15 (2 stories, the CAP-5 relay); channel `bmad-method` refreshed to
  6.11.0 the same day.
- **2026-09-05** — The channel machinery this Dream specified carried the suite refresh: PR #1059
  regenerated the metapackage to `2026.9.5`, seating `bmad-eval-quality` in place of the retired
  `bmad-method-wds-expansion` (see [`bmad-eval-quality.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/bmad-eval-quality.md>) § Realization log).
- **2026-09-05 (re-check)** — BMAD-METHOD 6.12.0 (released 2026-09-04) re-verified against the live
  `pipeline-truth`: 13/13 recipe = channel = installed; roster = 6 tag-pinned + 7 commit-pinned; the
  eighth class (`cli`) recorded; hazards recounted (6 / 3 / 3). Status → `realized` (owed since
  Epic 15 closed 2026-08-22). Holes relayed rather than minted as CAPs: the installer-tree
  `installed` stage reads the pixi env, not the applied `_bmad/` manifest; the `bmad-eval-quality`
  `__win` variant; doctor suite drift maps 7 of 13. The Spec's memlog and `install-matrix.md`
  were updated the same day.

## 2026-09-17 — Non-module bmad-suite pieces are provisioned by install class — not forced through --module (folded from bmad-suite-install-class-wiring)

# Non-module bmad-suite pieces are provisioned by install class

## The Dream

An operator who wants the **whole** SelfExplainML bmad-suite live on a fresh
clone — not only the five wire-decided BMAD modules — can get there without a
session-scratchpad ritual and without pretending every package is a
`steward provision --module` target.

Today the suite Dream ([[bmad-suite-channel-product]]) correctly grows
`_SUPPORTED_MODULES` for **bmb / tea / cis / utility-skills / manticore**
(CAP-3) and correctly **skips** WDS. It also correctly says steward's product
job is **channel ops + upgrade pipeline**. That left a hole in the operator's
head: *how do method, loop, skill-forge, labs-skills, dashboards, and
module-template get onto PATH and actually wired*, if not through `--module`?

This Dream answers that hole. **Each remaining piece has an install class.**
Steward provisions and keeps them current **through that class** — pixi pin,
existing `--env` / `--runner`, Epic 14 upgrade prove-landed, pixi tasks, or
documented native one-shots — never by stuffing the wrong shape into
`_SUPPORTED_MODULES`.

When this is real, "the suite is installed" means: artifacts on PATH **and**
the class-correct wire has been run (or deliberately N/A), reported in the
same pipeline-truth language CAP-1 already wants (`wired-or-not` per package,
named by class).

## Grounding — the six that are not CAP-3 modules

| Piece | Install class | How it gets on PATH | How it gets wired | Steward surface (intended) |
|---|---|---|---|---|
| **bmad-method** | Core / npm CLI installer | pixi pin (conda-forge canonical; SelfExplainML parity) | `npx bmad-method install` owns `_bmad/core` + BMM — Genesis must never write there | Epic 14 upgrade + prove-landed; **not** `--module` |
| **bmad-loop** | uv-from-git tool / orchestrator | pixi pin (+ optional `uv tool install …@git`) | Loop homes / worktrees | Existing `steward provision --runner bmad-loop --env …`; **not** `--module` |
| **bmad-module-skill-forge** (skf) | Own npx installer (+ module into `_bmad`) | pixi pin (suite pixi gap closed 2026-08-22) | `npx bmad-module-skill-forge install` (or method-driven module install) | Channel pin + native install; **optional** future `--module skf` only if Spec proves it is the same family as bmb — not required to close this Dream |
| **bmad-labs-skills** | Claude plugin / `skills add` marketplace | optional pixi package | `npx skills add bmad-labs/skills` or `/plugin marketplace add …` | Channel pin + CAP-4 matrix spot-check; **not** `--module` |
| **bmad-dashboard** / **mybmad-dashboard** | Build / self-host app | pixi `bmad-ui` feature | `pixi run bmad-dashboard-install` (VS Code); pnpm/setup for web | Publish + pin + install task; **not** `--module` |
| **bmad-module-template** | GitHub template scaffold | channel mirror (optional) | "Use this template" when **creating** a new module repo — never into an existing tree | Channel completeness only; **no provision-into-repo** |

**WDS** stays the explicit skip from the suite Dream (deprecated → `bmad-ux`).
**CAP-3 five** stay on `--module`. This Dream does not reopen those decisions.

## Whose job this is

**Steward** — same estate as [[bmad-module-provisioning]] and
[[bmad-suite-channel-product]]: wrap external installers, never absorb them;
keep pins and channel listings honest; make the operator path discoverable.

Not Marshal/Genesis: those own Copier regions and multi-project wiring;
`_bmad/core/**` and `_bmad/bmm/**` remain installer-owned.

Doctor stays ambient (suite drift, channel↔recipe); CFE/mason stay recipe
build/validate. This Dream does not move those boundaries.

## What it looks like when real

- A **class-keyed playbook** (Dream → Spec companion to the install matrix)
  tells an operator, for each of the six, the pixi path, the native wire, and
  the steward verb/task — one page, no tribal knowledge.
- A **fresh clone** can reach "method core installed, loop runner provisionable,
  skf skills present, labs plugin path documented, dashboard install task
  runnable, template N/A unless scaffolding" without hand-driving npm
  `Installer` classes from a chat transcript.
- CAP-1's `wired-or-not` column tells the truth **per class** (installer tree /
  runner home / plugin enabled / VS Code extension / scaffold N/A) — not a
  boolean that only CAP-3 modules can satisfy.
- Nothing in `_SUPPORTED_MODULES` that is not a BMAD expansion module merging
  into `_bmad/` + `.claude/skills`.
- Optional stretch (Spec may refuse): `steward provision --module skf` as a
  thin wrap of skf's own non-interactive install — sibling to bmb, not a
  precedent for loop/labs/dashboards/template.

## Constraints

- **Never wire-everything through `--module`.** Install class is load-bearing;
  symmetry is not a reason.
- **Never absorb bmad-method first-install** into steward; Epic 14 owns
  reconcile/upgrade of an already-installed core
  ([[bmad-method-core-upgrade]]).
- **Never absorb bmad-loop**; wrap via `--runner` only
  ([[bmad-module-provisioning]]'s same "wrap, don't absorb" line).
- Native commands come from upstream READMEs and the suite install matrix —
  cited, never invented; npm collision denylist travels with the matrix.
- Template is scaffold-only; provisioning it "into" this monorepo is out of
  scope forever.
- Dual-path (pixi + native) remains the suite product contract; this Dream
  only names the **wiring** half for non-module classes.

## Non-goals

- Growing CAP-3's five-module set, or un-skipping WDS.
- Replacing Epic 15's channel pipeline / truth report / advance command.
- Packaging autopilot / bmalph / dashboard-extension (still parked).
- Making labs or dashboards look like BMAD installer modules.
- Auto-enabling Claude plugins without operator consent.

## Kinships

[[bmad-suite-channel-product]] (parent product Dream; CAP-3 modules + CAP-4
matrix — this Dream is the **non-module wiring** companion) ·
[[bmad-module-provisioning]] (realized `--module` seam for installer-class
modules; skf optional extension lives there if Spec says yes) ·
[[bmad-method-core-upgrade]] (method upgrade / prove-landed) ·
[[bmad-method-version-drift]] (doctor ambient) ·
[[one-front-door]] (own / route / triage posture that forbids wire-everything)

## Realization log

- **2026-08-23** — Dreamt. Captured after operator confusion: channel listing
  of all 13 packages ≠ `--module` wiring; CAP-3 five clarified; remaining six
  needed an explicit install-class Dream so steward's "channel + upgrade, not
  --module" line has a positive "how then?" rather than only a refusal.
- **2026-08-24** — Specified. Chain Spec `spec-bmad-suite-install-class-wiring`
  landed `ready` (CAP-1 playbook, CAP-2 class-correct wired-or-not, CAP-3
  fresh-clone path). Companion `install-class-playbook.md` cites parent
  `install-matrix.md`. Decomposed as steward Epic 31 (15 stays done).
  `--module skf` refused as a non-goal.
- **2026-09-06** — Realized. Steward Epic 31 shipped 3/3 (31.1 class-keyed
  playbook, 31.2 class-correct wired-or-not, 31.3 fresh-clone class path) on
  2026-08-24; Spec `spec-bmad-suite-install-class-wiring` re-derived
  `ready → shipped` and this Dream flipped `specified → realized` on 2026-09-06
  (recorded late). The `--module skf` refusal stands (skf stays own-installer,
  custom-module registered). The remaining module wiring is now driven by
  `spec-bmad-suite-lifecycle` (new, 2026-09-06) — its adoption register, not
  this Dream, decides what else gets wired.

## 2026-09-17 — The whole bmad-suite is wielded, kept current, and carried into the foundry (folded from bmad-suite-lifecycle)

# The whole bmad-suite is wielded, kept current, and carried into the foundry

## The Dream

PyForge runs on the BMAD Method, but it wields only part of the suite it packages. Thirteen
SelfExplainML `bmad-suite` members are recipe-built, channel-published, pixi-pinned and
pipeline-truth-current; four of them (TEA, bmad-builder, utility-skills, manticore) have never been
provisioned, two are "documented" or "n/a" by class, one (eval-quality) is pinned with no runner,
and the ones that are wired carry a tail from the 6.12 era shift — twenty-one deprecated shims,
eight rulebooks nothing loads, ten CIS skills one revision behind, seven installer-owned skill files
edited in place, a harness policy that still names a shim.

The dream has three faces and one owner:

1. **Every suite tool has a wielder.** Each of the thirteen members has a recorded verdict — wield
   or skip — and, when wielded, a named station that reaches for it in its daily work: Herald renders
   station videos through manticore and writes release notes through `bmad-os-changelog`; Doctor
   reaches for `bmad-os-root-cause-analysis`; Warden runs `bmad-os-review-pr` and TEA's
   `tea-test-review` as advisory lenses; Scribe keeps docs through `bmad-os-diataxis`; Atlas builds
   MCP faces with `mcp-builder`; Marshal triages with `bmad-os-gh-triage`; Steward provisions all of
   it by install class and authors modules through bmad-builder beside skill-forge.
2. **The estate stays current per release, by a runbook not by heroics.** One cadence — Doctor
   detects the lag, Steward applies the core (`steward upgrade bmad-core`), Marshal runs the era
   round, Mason refreshes the suite recipes, Steward flips the statuses — and the prerelease channel
   is its optional dry-run.
3. **The BMAD estate is cutover-ready.** Before `python-foundry` opens, every prerequisite the
   cutover assumes about `_bmad/`, `.claude/skills/`, `_bmad-output/` and the loop homes is true and
   checked: no shims, no rulebooks, no ungoverned in-place edits, skf by its own installer, memlogs
   that re-render their Specs without loss.

## Grounding — verified state (2026-09-06 research pass)

**The suite, per `steward suite pipeline-truth` (13/13 recipe = channel = installed):**

| Member | Class | Wired today | Verdict (operator, 2026-09-06) |
|---|---|---|---|
| `bmad-method` 6.12.0 | installer-tree | present | Substrate. Only the era tail remains. |
| `bmad-loop` 0.11.1 | runner-home | provisionable | Marshal wraps it (never absorbs). |
| `bmad-module-skill-forge` 2.1.0 | own-installer (custom-module registration kept) | present, 16 skills | Every station; pin `v2.1.0` — npm 2.1.0 tarball `src/` is byte-identical to tag `v2.1.0` (337 files, verified this pass). |
| `bmad-creative-intelligence-suite` 0.3.2 | module | wired, one revision behind | Herald/Scribe. Re-provision (15 `--project-root` lines across 10 `SKILL.md`). |
| `bmad-eval-quality` 0.2.0.dev0 | cli | runnable, no runner | **Pilot unblocked**: the twin-run contract measures the reviewer (Story 45.2). |
| `bmad-method-test-architecture-enterprise` 1.24.0 | module | unwired | **Full adoption**: TEA's nine `bmad-testarch-*` workflows replace the repo generator; `tea-test-review` becomes a Marshal review lens and a Warden advisory. |
| `bmad-builder` 2.2.2 | module | unwired | **Provisioned beside skf** for agent/workflow authoring. Hazard: never `--legacy-dir`, never `cleanup-legacy.py`. |
| `bmad-utility-skills` 2.0.0 | module | unwired | **Adopted**: ten `bmad-os-*` skills routed to Herald, Doctor, Warden, Scribe, Marshal, Steward. |
| `bmad-manticore` 3.1.0.dev0 | module (`--custom-source`) | unwired | **Adopted for Herald** in a dedicated studio folder (its upgrade wipes the studio's `_bmad/` + `_bmad-output/`). |
| `bmad-labs-skills` 1.0.0.dev0 | plugin-path (consent) | documented | **Skill-by-skill**: `mcp-builder` → Atlas, `slides-generator` → Herald, `multi-repo-git-ops` → Marshal, `release-please` → Steward. Never the whole marketplace. |
| `bmad-module-template` 0.1.0 | scaffold | n/a | Catalog row (upstream LICENSE is placeholder text). |
| `bmad-dashboard` 1.2.2.dev0 | vscode-extension | runnable | Marshal's opt-in dev-machine surface; never the console. |
| `mybmad-dashboard` 0.1.0.dev0 | vscode-extension (a Next.js app) | runnable | Opt-in operator view only; never into the platform (its own Postgres and auth rival `/console/`). |

**The 6.12 era tail, verified at HEAD `35ddefbbc5`:** 21 deprecated shim dirs installed (20 in
`v6-shims/` plus `bmad-generate-project-context`, which 6.12 ships as `lifecycle: shim` under `plan/`
— not orphaned); `installShims: true`; marshal `harness_bmadloop.py:328` still names
`bmad-dev-auto` and all eight loop-home policies carry it; steward's apply has no `--no-shims`; the
retired-ID guard lacks `bmad-checkpoint-preview`; eight `project-context.md` rulebooks (976 lines)
survive with four live readers; `architecture-bmad-infra.md` is pinned to 6.11.0; steward's ledger
reads `backlog` for Stories 14.6–14.8 whose code is on main; `spec-bmad-suite-install-class-wiring`
and `spec-bmad-suite-metapackage` are shipped in fact but not in status.

**The open register:** 73 distinct open BMAD-METHOD items across the fleet (marshal Epic 30, the
core-upgrade Spec's five open questions, the steward customization inventory C9/C11/C13, 18 doctor
and 12 steward deferred-work entries on the drift detectors and the suite duty, the marshal
bmad-loop coupling entries, five horizon watches). The Spec's `open-items-register.md` partitions
them: story, deferred-work entry, or watch.

**The cutover's assumptions about this estate** (`spec-python-foundry-cutover`, spine `fnd:AD-5`,
`AD-12`, `AD-20`): the seed is Dreams plus memlogs only; every Spec, spine and epic is re-rendered in
foundry; adapters under `.claude/skills/` are generated, never copied; `_bmad/`, `_bmad-output/projects/`
and `docs/dreams/` move as one unit; the eight loop homes are re-provisioned by the flip with no loop
running. Seventeen prerequisites follow from that text; the live violations today are the shims,
the rulebooks, the seven in-place skill edits (five ungoverned by any spec surface), skf's
dual-installer state, and memlog fidelity (Story 44.13, `backlog`). Eleven gaps nothing tracks:
`_bmad/**` is missing from Epic 44's surface, Epic 44 has no dependency on the era work, the
foundry stack table has no `bmad-*` floor row, `PROJECTS.md` has no cutover layout, loop-home
readiness is undefined, and the `frozen-path-changed` and render-HALT detectors do not exist.

## Decisions locked (operator, 2026-09-06)

- **Shims go now**, not at v7: the era-alignment constraint that kept them (and the harness
  discriminator `bmad-dev-auto`) is retired by memlog; steward gains `--no-shims`; the same-version
  apply that drops them is the first live exercise of the core-upgrade CAP-6/7/8 path.
- **Adopt** utility-skills, manticore (Herald), labs-skills skill-by-skill, and unblock the
  eval-quality pilot. **BMB beside skf.** **TEA fully**, retiring `_bmad/scripts/bmad_tea_playwright.py`
  and its two meta-tests behind an equivalence check.
- **skf stays registered** as a bmad-method custom module (its `bmad-help` routing for fifteen skills
  is worth CAP-7's cost); the release catalog pins `v2.1.0`.
- **Full planning chain** (Spec → PRD → spine → epics) so the adoption epics can be drained by
  Marshal, one per station.
- **mybmad-dashboard** stays out of the platform.

## Whose job this is

Steward owns this Dream: provisioning by install class, the core apply, the suite pipeline and the
cutover chain are all its duties, and the adoption register is a steward companion. Every other
station wields, and the Spec relays one story per wielding station: Marshal (harness flip, TEA
replacing its generator, spec-surface widening, loop-home readiness), Doctor (suite drift 7→13,
the two missing detectors, `root-cause-analysis`), Warden (advisory lenses), Herald (manticore
studio, changelog, slides), Scribe (docs skills), Atlas (`mcp-builder`), Mason (the eval-quality
Windows variant recipe). The Charter's outcome/mechanism rule holds: the owner of the outcome
writes the story; the owner of the mechanism owns the verb it calls.

## What it looks like when real

**Adoption register (CAP-1).** One companion table, thirteen rows: verdict, wielding station,
provisioning path, hazards, status. It supersedes the channel-product Spec's "never wire-everything"
posture and closes the one-front-door row-6 triage. A member's wiring changes only by changing its row.

**Module wave (CAP-2).** `steward provision --module utility-skills`, `--module tea`, `--module bmb`
land their skills in `.claude/skills/` with manifest sections; CIS is re-provisioned; the retired-ID
guard and the integrity meta-tests stay green; nothing is hand-copied.

**Station routing (CAP-3).** Each adopted skill has exactly one wielding station, recorded in that
station's persona skill and the AGENTS.md managed block — never in CLAUDE.md.

**TEA (CAP-4).** Every station's `planning-artifacts/test-architecture.md` is produced by TEA's
workflows; `tea-test-review --base origin/main --min-score N` runs as a Marshal review lens and a
Warden advisory finding; the repo generator, its two meta-tests and its two pixi tasks are retired
only after an equivalence check shows the TEA output covers what the generator did.

**Manticore studio (CAP-5).** Herald's studio lives outside the repo's `_bmad/` root, provisioned
with `--custom-source`, configured in the studio's own `_bmad/custom/config.toml`; the first station
video renders from the deck's speaker notes; the `.mp4` is a gitignored build artifact.

**labs-skills (CAP-6).** Exactly the consented skills, installed by name, each with a register row.

**eval-quality pilot (CAP-7).** `evals/review-catches-planted-defect/` runs under
`eval-quality-smoke`, `eval-quality-review-twin-run` and `eval-quality-review-replay` with a
per-trial budget ceiling; never a PR gate.

**Release cadence (CAP-8).** One runbook: detect → apply → align → refresh → flip, with the
`@next` prerelease as an optional rehearsal (`6.12.1-next.0` is on npm today, unexercised).

**Cutover readiness (CAP-9).** One checklist with an owner per prerequisite; the gaps relayed to
the cutover chain by memlog; the gate is "every line green" before Story 44.3 opens the foundry.

**Shim retirement (CAP-10).** Harness → `bmad-build-auto`, eight homes re-rendered, callers glossed,
guard widened, one `--no-shims` apply, `installShims: false`.

## What is real

Everything above is planning as of 2026-09-06: the Spec, PRD, spine and epics minted in this
session, nothing provisioned, nothing retired. The 6.12 core is applied (PRs #1074, #1076); CAP-6..8
of the core-upgrade Spec are on main, unit-tested; the suite is 13/13 current on the channel.

## Constraints

- Provision by install class only — no hand copies into `.claude/skills/`, never `cleanup-legacy.py`,
  never `bmad-module-skill-forge uninstall` (it would delete every skill directory).
- The manticore studio is a separate root; its upgrade ritual never touches this repo's `_bmad/`.
- TEA and eval-quality verdicts are advisory (Warden) or lenses (Marshal review); Warden's gate stays
  the sole PR verdict.
- Customizations live in `_bmad/custom/**` or are re-applied by the core-upgrade CAP-8 path; every
  in-place edit of an installer-owned file is under a spec `surface:`.
- Retired-name sweeps gloss shipped history (decks, `docs/specs/`, `pixi.toml` comments) rather than
  rewriting it; live docs and code lead with the live names.
- Amended by this Dream (each by a memlog decision on the owning Spec): channel-product
  "never wire-everything" → "wire by adoption register"; era-alignment "shims stay through v7" and
  "TEA adoption is optional" → retired; one-front-door row-6 triage → closed.
- Parallel agents address projects by physical path with `BMAD_ACTIVE_PROJECT` per invocation; the
  ledgers change only through their tools.

## Non-goals

- First-install of bmad-method (Epic 14 upgrades an installed core; a fresh install is the foundry's).
- Refreshing suite conda recipes (the CFE factory flow, Mason).
- Integrating mybmad-dashboard into the platform, provisioning `bmad-module-template`, or installing
  the whole labs-skills marketplace.
- Upstream pull requests (skf `marketplace.json`, the sprint-plan key fix, the skf uninstall bug) —
  each needs an explicit ask.
- The cutover itself (Epic 44) — this Dream makes it possible, it does not perform it.

## Kinships

- [`bmad-method-core-upgrade.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/bmad-method-core-upgrade.md>), [`bmad-method-version-drift.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/bmad-method-version-drift.md>),
  [`bmad-611-era-alignment.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/bmad-611-era-alignment.md>) — the per-release triad this Dream's cadence
  runbook orders; shim retirement and `--no-shims` land as new capabilities on the first and third.
- [`bmad-suite-channel-product.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/bmad-suite-channel-product.md>), [`bmad-suite-install-class-wiring.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/bmad-suite-install-class-wiring.md>),
  [`bmad-suite-metapackage.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/bmad-suite-metapackage.md>), [`bmad-module-provisioning.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/bmad-module-provisioning.md>) —
  the packaging and provisioning machinery this Dream drives to completion.
- [`bmad-eval-quality.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/bmad-eval-quality.md>) — its CAP-2 pilot is unblocked here.
- [`pyforge-unifying-strategy.md`](pyforge-unifying-strategy.md) and the `python-foundry` cutover chain
  (`spec-python-foundry-cutover`, Epic 44) — the estate this Dream makes cutover-ready.
- [`one-front-door.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/one-front-door.md>) — its own/route/triage survey; row 6 closes here.
- [`herald-pitch.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/herald-pitch.md>) — the named manticore consumer.
- [`conda-forge-expert-rebuild.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/conda-forge-expert-rebuild.md>) — the skf-driven rebuild that the
  authoring path decision (BMB beside skf) must not disturb.

## Realization log

- **2026-09-06** — Seeded and specified in one session after a fleet-wide survey (seven listed items
  verified, 73 open items registered, thirteen members catalogued, seventeen cutover prerequisites
  derived). Operator decisions locked (see § Decisions). `bmad-spec` derived
  `spec-bmad-suite-lifecycle` under pyforge-steward (CAP-1..10, companions `adoption-register.md`,
  `release-cadence.md`, `cutover-readiness.md`, `open-items-register.md`; status `ready`), followed
  by the PRD, the epic-altitude spine, and hand-authored epics across eight stations (steward 46/47
  + Story 14.9, marshal 30.5 + Epic 31, doctor 20, warden 11, herald 18, scribe 7, atlas 24, mason 14).
  Implementation begins next session with the era tail (Epic 30, 14.9, 30.5, the `--no-shims` apply).
- **2026-09-07** — Story 47.1 re-ran the live `steward upgrade bmad-core --json`
  pre-flight against this repo's own state and corrected `cutover-readiness.md`'s
  P7/P13 rows: the P7 evidence pool grew from the epic's assumed seven files to a
  live **nine** (eight `local_customizations` + one `locally_modified`, one
  additional skill-file edit having landed 2026-09-06→09-07); P13's "5
  ungoverned" claim was independently re-derived against all nine and held
  exactly, even as the total pool grew — recorded as two separate, dated facts.
  Governing the five ungoverned files remains marshal Story 31.4's job.

## 2026-09-17 — One conda metapackage installs the whole SelfExplainML bmad-suite at latest (folded from bmad-suite-metapackage)

# The bmad-suite metapackage

## The Dream

An operator who wants **every** SelfExplainML channel product — all 13 packages from
`install-matrix.md` — should be able to run one install:

```bash
pixi add bmad-suite   # or: conda install -c SelfExplainML bmad-suite
```

and get a coherent, version-locked bundle whose own version records **when the suite was
refreshed**, with each member pinned to the **latest upstream release** appropriate to that
member's registry class (GitHub tag, npm, PyPI — never a stale npm stub for GitHub-canonical
packages).

Today the channel sells 13 individual recipes; `pixi.toml` carries 11+ separate pins; drift
between members is invisible until a human compares the channel listing to GitHub. The
metapackage is the **product boundary** — the thing that says "this fleet snapshot is
2026.9.1" while member recipes continue to bump independently.

## Grounding

- **Channel catalog (2026-09-01):** 13 packages on SelfExplainML — `bmad-method` plus 12
  suite members including `mybmad-dashboard` (bmad-ui only today).
- **Doctor gap (same session):** ambient drift watches pixi `bmad-*` keys and npm-first;
  misses `mybmad-dashboard` and under-reports GitHub-primary packages (builder, CIS).
- **Existing machinery:** per-member `recipes/<name>/recipe.yaml` with
  `cfe-upstream-registry` + `cfe-upstream-name`; steward `suite pipeline-truth`; CFE autotick
  per recipe — no batch "refresh the whole suite" artifact.

## What it looks like when real

- `recipes/bmad-suite/recipe.yaml` — **noarch metapackage** (`requirements.run` lists every
  member at `>=` the resolved upstream version; no sources of its own).
- `recipes/bmad-suite/suite-members.yaml` — canonical 13-name manifest (single source for
  doctor Story 19.1 watched set and metapackage generation).
- `pixi run -e local-recipes generate-bmad-suite` (or steward duty) — resolves upstream latest
  per member via registry class, writes/updates the metapackage pin block and CalVer
  `context.version`, never hand-edits 13 lines.
- Channel publishes `bmad-suite` alongside members; optional `pixi.toml` feature
  `bmad-suite-full` replaces the long pin block for operators who want the bundle.

## Non-goals

- Replacing individual member recipes (they stay the unit of autotick/build/publish).
- conda-forge submission of the metapackage (SelfExplainML-only, like the other 12).
- Wiring modules (`steward provision --module`) — the metapackage is install-only; provisioning
  stays CAP-3.

## Success signal

`conda install -c SelfExplainML bmad-suite` pulls all 13 members at versions that match
`steward suite pipeline-truth --json` upstream-latest column; doctor's suite drift is quiet
after a metapackage refresh PR merges; the manifest and metapackage version bump in one
reviewable commit.

## Realization log

- **2026-09-01** — Realized in code. Steward Epic 39 shipped the metapackage:
  `recipes/bmad-suite/{recipe.yaml,suite-members.yaml}`, the CFE generator
  (`bmad_suite_metapackage.py` + `build_bmad_suite.py`), pixi tasks
  `generate-bmad-suite` / `build-bmad-suite`, and `bmad-suite 2026.9.1`
  published to the channel (main `e177de648e`; 39.4 CAP-4 pixi feature bundle
  followed).
- **2026-09-05** — First governed refresh: `bmad-suite 2026.9.5` (PRs
  #1059/#1060) — `bmad-eval-quality` seated as a member, `bmad-method
  >=6.12.0`, and `bmad-method-wds-expansion` retired (deprecated upstream,
  absorbed into `bmad-ux`; kept as a catalog row only).
- **2026-09-06** — Status flipped `dreamt → realized` (owed since Epic 39
  closed 4/4 on 2026-09-01); Spec `spec-bmad-suite-metapackage` re-derived
  `in-progress → shipped` the same day.

## 2026-09-17 — Build League and Balanced Product Scorecard (folded from build-league-scorecard)

# Build League and Balanced Product Scorecard

## The Dream

The estate optimizes to **published** measures. Build League and the Balanced Product Scorecard
are operating-model faces (Unifying Strategy Q5, 2026-08-24): we know the rules, and unpublished
metrics do not steer work. Herald (narrative), Atlas (metrics), Marshal (velocity), and Doctor
(SLO burn) consume those rules later. Steward discovery already has owner / `work_class` for the
denominator.

## What it looks like when real

- A published measure set covering **human, agent, and team** dimensions.
- Rules consistent with Q1–Q4: spec coverage, promotion class, Golden Path, Warden-gated
  change, owner on 03.
- A board that is **not** a Canopy CAP — sibling to `pyforge-unifying-strategy`, never CAP-18
  (CAP-18 is hooks in `pyforge-core`).

## What is real

Q5 is **in** the operating model. WFT named the faces and defined no metrics. The operator
scoped 2026-08-24: **scorecard draft is later**; no first-cut measure set in this pass.

## Constraints

- **Never** invent metrics or optimize to unpublished ones.
- **Never** score 01/02 work against 5-tier completeness.
- **Never** treat a Jira key as a quality signal.
- **Never** a scorecard UI capability in the Unifying Strategy chain.

## Open question for the Spec

Answered 2026-09-15. Recorded in § *Operator rulings* below.

1. **operator-measure-set** — which already-counted signals are published, and
   how do we add or retire them without inventing a score?

## Operator rulings (accepted 2026-09-15)

Operator approved the session menu (rows 1–8) and required the catalog to be
**configurable**: each measure can be on, off, or archived; a new source is
an add; a dead source is archived (id kept, never reused). No weights. No
league total. No dashboard in this first epic.

**Human**
1. `warden-verdict` — Warden rung on the PR (Q8 stays the gate).
2. `owner-work-class` — steward discovery `owner` + `work_class` on **03** work.

**Agent**
3. `gate-record-outcomes` — `gate-record.json` command pass/fail per story.
4. `journal-timing` — `journal.json` run/phase timing.
5. `run-cost-usd` — per-run `total_cost_usd`.

**Team**
6. `ledger-throughput` — stories moving to `done`.
7. `detector-pass-fail` — detector / `detectors-ci` pass/fail.
8. `five-tier-completeness` — 8×5 ladder **only** on 03 work. Never 01/02.

States: **on** (may steer), **off** (named, not steering), **archived**
(retired; must not steer; id reserved). First cut: all eight **on**. A new
row starts **off** until the operator flips it. Tables: Spec companion
`measure-catalog.md`.

Do not invent composites. Do not treat a Jira key as quality. Do not flip
Epic 44 `blocked` keys. Hub Outcome Guards **read** this catalog later;
they are not this epic.

## Non-goals

- A dashboard or league table in this first epic.
- Replacing Warden as the PR quality gate (Q8).
- Inventing weights or a single composite score.
- Implementing Hub Outcome Guards here.

## Realization log

- **2026-08-25** — Sibling Dream parked so Q5 is not an unbounded open question on the Canopy
  SPEC. Chain: `_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-build-league-scorecard/`
  (`status: draft`). Measures remain unpublished until the operator drafts them.
- **2026-09-09** — **Fleet readiness pass** (`_bmad-output/projects/pyforge-steward/planning-artifacts/research/fleet-readiness-decision-batch-2026-09-09.md`, row stA-B5 / § C13/C14). Still correctly parked; the measure set stays the operator's. Proposed unblocking move that publishes no metric and violates no Never: a **measure inventory** — a read-only enumeration of every signal the estate already counts, with `file:line` per source (five-tier completeness 8×5 at `five_tier.py:17-33`, the ~30 detector pass/fail vector, ledger throughput, `gate-record.json` per-story command outcomes, `journal.json` run/phase timing, Warden verdict rungs, `driver.py:198`'s per-run `total_cost_usd`, steward discovery's `owner`/`work_class`) — so the operator selects rather than invents. Noted: [`intelligence-hub.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/intelligence-hub.md>)'s **Outcome** Guard category is the one category the repo lacks entirely and is blocked on this Dream, which puts a parked Dream on a second Dream's critical path.
- **2026-09-15** — Operator approved the eight already-counted signals as the
  first published set, with on/off/archived config and add/archive of sources.
  Spec `ready`. Steward Epic **62** (62.1–62.3 `backlog`) is the marshal
  dispatch home. Dream `dreamt` → `specified`. Q5 on
  [[pyforge-unifying-strategy]] cites this catalog.

## 2026-09-17 — DB-GPT's agentic, file-hungry model integrates into a stateless Django control plane (folded from db-gpt-django-plugin)

# DB-GPT's agentic, file-hungry model integrates into a stateless Django control plane

## The Dream

DB-GPT is built around agentic personas and data-driven LLM operations —
text-to-SQL, data chat, multi-agent workflows (AWEL) — and it assumes it
owns its own filesystem for vector indices and session state. That
assumption is exactly what a 12-factor, `cookiecutter-django`-shaped
deployment refuses to allow: no local session-state paths, no
per-instance DuckDB files that vanish on redeploy, no state that isn't
recoverable from a shared store. The dream is a small set of named
integration patterns that let a project pull in DB-GPT's real
capabilities — SQL generation, data chat, multi-agent orchestration —
while forcing every piece of DB-GPT's own state through one shared
PostgreSQL control plane instead of the local filesystem it defaults to,
plus a lighter-weight path for projects that don't need the full agent
server at all.

## What it looks like when real

Three named patterns:

**Pattern A — ASGI Reusable App (API mount, tightly coupled).** A Django
data migration provisions an isolated `dbgpt_schema` namespace inside the
SAME PostgreSQL database as the Django project (`public` owned by
Django's ORM, `dbgpt_schema` owned by DB-GPT's own Alembic engine — same
shape as the Langflow ASGI pattern's schema split). DB-GPT is configured,
via environment variables alone, to bypass every local session-state path
it would otherwise default to (`~/.dbgpt/logs`, local DuckDB) and persist
all conversational/agent state into that schema instead. A custom ASGI
dispatcher in a `dbgpt_integration` Django app intercepts `/api/v1/`
traffic and routes it to DB-GPT's own FastAPI app; Django keeps the rest
of the web traffic.

**Pattern B — Asynchronous Multi-Agent Orchestration (Celery +
microservice, loosely coupled).** DB-GPT runs as its own service in
`docker-compose.yml`, managing its own model worker and API server
processes independently of Django. Django captures a complex data
request (e.g. "run a multi-agent SDLC analysis") and hands it to Redis;
a Celery worker issues the REST call that actually drives DB-GPT's AWEL
task graph, then writes the finished analysis back into Django's own
data model.

**Pattern C — Native DB-GPT SDK (library integration, no server at
all).** For lightweight text-to-SQL or a single agent execution that
doesn't warrant a running DB-GPT server, the `db-gpt` Python package is
imported directly into a Django service/view, initialized at runtime with
Django's own database credentials, and run statelessly — no background
daemon, no separate process.

Realized means: a project can pick a pattern, follow a concrete recipe
for it, and DB-GPT's state — regardless of which pattern — never lands on
a local, per-instance filesystem path that a redeploy or a second replica
would silently lose.

## Constraints

- **The storage rule is the load-bearing constraint, not a nice-to-have**:
  every local session-state path DB-GPT would use by default
  (`~/.dbgpt/logs`, local DuckDB instances) must be disabled/bypassed via
  configuration (`DBGPT_SESSION_STORAGE_TYPE=db`), with all metadata
  forced into PostgreSQL's `dbgpt_schema`. A pattern that lets any DB-GPT
  state fall back to local disk defeats the entire reason for this dream.
- **Pattern A** needs the same schema-isolation discipline Langflow's own
  ASGI pattern needs: Django's ORM never reaches into `dbgpt_schema`,
  DB-GPT's Alembic migrations never reach `public`.
- **Pattern B** adds a network hop (Celery worker -> DB-GPT container)
  DB-GPT's own AWEL orchestration doesn't have when run in-process — a new
  failure mode (timeout, partial multi-agent result) Patterns A/C don't
  carry.
- **Pattern C** is single-shot and stateless by design — it is not a
  substitute for A/B when a real multi-turn agent session or AWEL
  workflow is actually needed.
- Package sourcing is a named constraint, not an afterthought: `db-gpt`'s
  target version is sourced from the Conda Enterprise Core repository
  specifically, not the generic conda-forge upstream — a different
  provenance rule than Langflow's plain `langflow==1.11.2` conda-forge
  dependency.
- Environment surface named for Patterns A/B: `DBGPT_WEB_PORT`,
  `DBGPT_DATABASE_URL` (carrying the same `?options=-c%20
  search_path=dbgpt_schema` shape Langflow's `LANGFLOW_DATABASE_URL`
  uses), `DBGPT_SESSION_STORAGE_TYPE=db`.

## Realization log

- **2026-08-13** — Captured as a seed from an operator-supplied
  architecture brief, immediately after the sibling
  [[langflow-django-plugin]] Dream (same shared-PostgreSQL-schema
  pattern family, applied to a second agentic LLM tool). Not yet
  researched against this repo's own factory or any specific downstream
  project — no station claimed, no Spec derived, no pattern chosen.
  Owner deliberately left as `guild` (intake, not a terminal owner)
  pending a decision on which project or station this belongs to. Note:
  `docs/dreams/db-gpt-packaging.md` already exists and is a DIFFERENT,
  unrelated Dream (conda-forge packaging of DB-GPT itself, delivered via
  external PR #33883) — this Dream is about consuming DB-GPT inside a
  Django application, not packaging it.
- **2026-08-14** — Owner reassigned `guild` → `steward` by operator decision (2026-08-14 dream-backlog audit): Charter §5 reserves `guild` for pyforge-charter and forbids it as a terminal owner; the whole Django/Langflow/DB-GPT family lands under one deployment-owning station. Status stays `dreamt` — the family's preconditions (monolith-vs-microservices decision, dependency-solve spike, a named subject project) are unchanged.
- **2026-08-14** — **Operator integration direction:** this dream's Pattern A (pluggable Django application: ASGI mount + schema isolation) is the PREFERRED shape — the host is a cookiecutter-django Django service with FastAPI integration based on [[django-accelerator-framework]]; infra is PostgreSQL + Redis + Kubernetes only; the same-day conda solve spike proved py3.12 co-install feasibility (py3.14 blocked solely by langflow-base's bcrypt==4.0.1 pin — everything must become 3.14-compatible). Other patterns remain fallbacks where pluggability fails.
- **2026-08-14** — **Subject project NAMED: [[python-agent-platform]]** (operator). The family's last precondition is met — the subject Dream and its family Spec (spec-python-agent-platform, pyforge-steward) consolidate all four same-day operator decisions plus the spike evidence; this dream's remaining role is the decision trail and its named pattern contracts.
- **2026-08-21** — **DEVIATION: Pattern A → Pattern B for DB-GPT (AD-14 sidecar-fallback trigger, demonstrated).** Story 11-2 (pyforge-steward, spec-python-agent-platform) hit a real, verified pluggability failure: `dbgpt-app` (needed for DB-GPT's FastAPI mount, including the AgenticData text-to-SQL router) pins `fastapi<0.113.0`; `langflow-base` — already resident in the shared `platform-dev` environment since Story 11.1 — requires `fastapi>=0.135.0`. The ranges are disjoint; no `fastapi` version satisfies both, confirmed live by adding `dbgpt-app` to `pixi.toml` and watching `pixi install -e platform-dev` fail to solve with exactly this conflict. Per AD-14 ("sidecar fallback only on demonstrated pluggability failure, Dream first"), DB-GPT moves from Pattern A to this dream's existing **Pattern B** (Celery + microservice, DB-GPT run via `docker-compose.yml` independently of Django) for Stories 11-2/11-3/11-4 — Pattern B was already specified above, not invented for this deviation. Operator decision (2026-08-21): file the fastapi-ceiling conflict upstream with DB-GPT (`eosphoros-ai/DB-GPT`'s `dbgpt-client` extra) — operator-owned, filed by hand, not automated — while proceeding with Pattern B now rather than blocking indefinitely on an upstream timeline with no guarantee; revisit Pattern A if/when upstream relaxes the pin. This is the first time AD-14's fallback clause has actually fired; the operator intends it as a reusable precedent (demonstrated-conflict → Pattern B, dated here first) for future engine integrations on this platform, not a one-off DB-GPT exception. Langflow is unaffected and stays on Pattern A.
- **2026-08-21** — **Operator direction: pattern selection becomes a per-engine config switch, not a hardcoded fork.** Rather than wiring DB-GPT to Pattern B as a bespoke, one-off code path, Story 11-2 builds the pattern choice (A vs. B, per engine) as a configuration seam every future integration on this platform reuses — so reverting DB-GPT to Pattern A later (once the upstream fastapi conflict resolves) is a config change, not a rewrite, and the next engine that hits a Pattern-A pluggability conflict picks up the same switch instead of re-deriving it. This is a platform-level capability, not an 11-2-local implementation detail — formalized as an architecture-spine addition via `bmad-correct-course` before 11-2's spec is re-scoped (see spec-python-agent-platform's Realization/change log for the resulting AD).
- **2026-08-21 (later)** — **A second, independent DB-GPT limitation found, on Pattern B this time: its own metadata store cannot use PostgreSQL, permanently.** Building the real Pattern-B integration, Story 11-2 live-verified the whole registry-driven design working — schema migration, no ASGI mount, a real Celery text-to-SQL round trip through the sidecar (Gemini-backed, live SQL result returned) — but found `dbgpt-app` 0.8.1 structurally cannot wire its own `service.web.database` metadata store (chat history, knowledge/RAG, flow/plugin configs — real state, not disposable cache) to Postgres: connector-type rejection, a SQLite-only migration path, and MySQL-only `TEXT(length)` SQLAlchemy columns that fail real PostgreSQL DDL. Operator decision: accept SQLite behind a dedicated Kubernetes `PersistentVolumeClaim` as the *permanent* architecture for this one store — not the "interim" label Story 10.5 gave its own volume-backed fix — recorded as a bounded exception to AD-6 (statelessness) in `spec-python-agent-platform`'s architecture spine, narrowly scoped to `dbgpt-app`'s own metadata store, no other engine or component. The PVC still satisfies AD-6's real guarantee (state survives redeploy, never silently lost); the cost is that this one container stays a singleton, not horizontally replicable. Operator files the Postgres-support gap upstream with `eosphoros-ai/DB-GPT` directly (AD-9) — real dialect-portability work, not bankable as a near-term fix, so not gated on. Same shape of decision as the fastapi/Pattern-B deviation above: name the upstream engine's real limitation, record a dated bounded exception, keep moving rather than block the platform on someone else's codebase.

## 2026-09-17 — A new contributor or agent is productive on this repo without tribal knowledge (folded from developer-machine-bootstrap)

# A new contributor or agent is productive on this repo without tribal knowledge

## The Dream

Getting productive on this repo today means reading CLAUDE.md, the skill docs, and enough of
this repo's own conventions (pixi environments, the `local-recipes` vs per-station env split,
the BMAD multi-project marker/symlink dance, which `pixi run -e <env> <task>` invocation does
what) to avoid the documented footguns — none of it wrong, all of it currently living only as
prose a new contributor or a freshly-spun agent has to read and internalize by hand, with no
single command that checks "is this machine/checkout actually set up right" or scaffolds the
parts that are mechanical rather than judgment calls. `steward init`/`setup`/`doctor`-adjacent
tooling would make the mechanical parts of onboarding a command instead of a reading assignment
— shell/PATH setup where relevant, a repo-state self-check, and a scaffold for anything a fresh
clone or a new sibling repo needs before its own tooling works. Framed as a `practice`, not a
`dream`: onboarding never reaches a terminal "done" the way a feature does — it degrades every
time the toolchain changes and has to be re-exercised, the same shape [[packaging-factory]]
already carries in this repo.

## What it looks like when real

- A single command an operator (or a freshly-spun agent session) can run to confirm the checkout
  is in a working state — pixi environments resolvable, the BMAD marker/symlinks agree with the
  current project (composing with [[bmad-switch-scope-enforcement]] once it exists), no dangling
  worktree cruft — rather than discovering a gap mid-task. Emits `--json` for the same reason
  every other check in this repo does (`fleet-picture --json`, every detector's `--json`): a
  self-check that only prints prose can't be composed into a preflight another tool calls.
- Whatever shell/PATH setup this repo's own tooling benefits from (if any is found to be
  needed — see "What is real" below) is a single idempotent, delimiter-bounded write, not a
  hand-edited rc file.
- A scaffolding step for onboarding a NEW sibling repo into this repo's own conventions, if that
  pattern recurs (this repo already has at least one sibling project referenced in prior work,
  `conda-forge-tracker`) — capturing whatever's mechanical about wiring a new repo in.

## What is real

Nothing built yet, and unlike [[bmad-switch-scope-enforcement]] and
[[scratch-worktree-lifecycle]], this Dream has no specific already-bitten incident behind it —
no local getting-started doc exists, and no `init`/`shell-init`/`bootstrap`-shaped tooling exists
in `pyforge-steward` today (checked directly: the package has no module by that name). This is
the most purely aspirational of the three Dreams captured in this batch — a real, plausible gap,
not yet a documented pain point the way DW-1-4-2 or this session's own repeated
`git worktree add` toil are.

A sibling org's `developer-machine-bootstrap` dream (`wf-dev-cli`'s `commands/shell_setup.py`,
`shell_init.py`, `setup.py`, `init_cmd.py`) is considerably larger: managed shell-rc block
injection, a `shell-init` function for env/pixi discovery, a declarative or script-based bootstrap
sequence, and stack-detection scaffolding for Node/Maven/Gradle/Go/Rust/Ruby/.NET repos —
building toward a `pyforge.toml`-equivalent config file that also does not exist in this repo yet.
Most of that surface assumes a multi-language, multi-repo enterprise estate this repo isn't; the
`type: practice` framing and the general "make the mechanical parts of onboarding a command"
shape are what transfer.

## Constraints

- **Never own judgment calls.** A self-check reports what's wrong; it does not silently "fix" a
  developer's deliberate local configuration choice.
- **Idempotent by construction**, matching this repo's own atomic-write conventions (`os.replace`,
  delimiter-bounded rc blocks) rather than append-and-hope.

## Non-goals

- **Not a GUI wizard.** CLI only, matching every other Steward verb.
- **Not stack detection for languages this repo doesn't have.** No Node/Maven/Gradle/Go/Rust/Ruby/.NET
  scaffolding — this repo is Python/pixi, and generalizing beyond that is speculative until a
  second-language need actually appears.
- **Not deciding what belongs in a `pyforge.toml`-equivalent config file** — that decision belongs
  to whichever Dream first needs one ([[scratch-worktree-lifecycle]] does not currently need one,
  scoped to a single mono-repo).

See "Full feature audit" below for the per-feature reasoning behind these and every other
capability the source dream carried that this one doesn't.

## Full feature audit against `developer-machine-bootstrap`

Every capability the sibling org's dream names, and this Dream's disposition on each:

| Source feature | Disposition | Why |
|---|---|---|
| `steward init` (managed, delimiter-bounded shell rc block) | **Included, hedged** | Kept as a bullet, but not committed to as a concrete verb — no evidence yet that this repo's own tooling actually needs rc-file changes the way a bespoke wrapper might (`pixi run`/`pixi shell` don't require them). A future Spec should confirm the need before building this specific piece. |
| `steward shell-init` (emit a shell function to stdout for `eval`, env/pixi discovery + routing) | **Omitted, not named** (2026-08-14 audit) | A distinct mechanism from `init` — emit-and-eval vs. write-to-rc-file — collapsed into one vague bullet in the first draft. Named here explicitly so a future reader can decide whether it's needed independently of `init`. |
| `steward setup` (declarative/script-based bootstrap sequence, idempotent + resumable) | **Included, hedged** | Kept as "a scaffold for anything a fresh clone... needs," but the sequence-runner design (declarative vs. script mode, resumability) wasn't carried over — only the general shape. |
| `steward initrepo` (stack detection, scaffold `pyforge.toml`) | **Included, narrowed** | Kept as "a scaffolding step for onboarding a new sibling repo," explicitly stripped of multi-language stack detection (see Non-goals). |
| Stack-detection heuristics by marker file | **Omitted, overbroad exclusion** (2026-08-14 audit) | The first draft dismissed the whole marker-file-detection *mechanism* along with the multi-language *scope* it served. A narrower version — "is this a pixi project: does `pixi.toml` exist, does the environment resolve" — is still single-language and plausibly in-scope; it was never called out as a distinct, retained capability. Left as an open question rather than folded in outright, since no concrete need for it has been observed yet (unlike `scratch-worktree-lifecycle`'s `start`/`ls`/`clean`, which map onto directly-observed toil). |
| PowerShell fallback | **Omitted, unverified** | Not mentioned. Defensible on the source's own terms (it treats PowerShell as non-primary too), but this repo has never actually confirmed whether any contributor works on Windows — an assumption, not a checked fact. |
| `argcomplete` tab completion | **Omitted, unverified** | Same repo-wide gap noted in [[scratch-worktree-lifecycle]]'s audit — no PyForge CLI currently registers tab completion; adding it here would set a precedent this one Dream shouldn't decide alone. |

## Kinships

[[pyforge-steward]] (the estate; this Dream's natural home per the same developer-ergonomics
identity as [[scratch-worktree-lifecycle]]) · [[packaging-factory]] (the existing `practice`-type
precedent this Dream's frontmatter follows) · [[scratch-worktree-lifecycle]] (a sibling capability
captured in the same investigation, not directly dependent on this one)

## Realization log

- **2026-08-14** — Dream captured, alongside [[scratch-worktree-lifecycle]] and
  [[bmad-switch-scope-enforcement]], while evaluating a sibling org's dream catalog for PyForge
  fit. Deliberately flagged as the least evidence-backed of the three: no local incident, no
  existing partial tooling, no documented pain point — captured because the gap is plausible and
  the sibling org's shape is a reasonable starting blueprint, not because anything has been bitten
  by its absence yet. Ownership assigned to Steward, matching the source dream's own label and
  steward's established developer-ergonomics identity, with no competing claim found from any
  other station.

- **2026-08-14 (same day)** — Feature-parity audit against the source dream: JSON output added to
  the self-check bullet; `shell-init` and marker-file stack detection named explicitly (they were
  present only implicitly, folded into vaguer bullets, in the first draft). Every source feature
  now carries an explicit disposition in "Full feature audit" rather than living only in a
  conversation transcript.
- **2026-09-09 (fleet readiness pass)** — `_bmad-output/projects/pyforge-steward/planning-artifacts/research/fleet-readiness-decision-batch-2026-09-09.md`, rows stA-B4 / § 2.3 **C17**. Epic 17 is 2/2 `done` and the four verbs are live (`pyforge/steward/cli.py:51-54`, `:89-101`, `:166`), but the Spec's own success signal — a recorded clean-container run, nothing → `validate-fast`, zero improvised steps — **has never run**, and `spec-17-2` is a 54-line contract husk with no dev log. The owning Spec moves `ready` → `in-progress`. **Decision: the proof runs as a dedicated CI lane against `python-foundry` after Story 44.3 — not podman-in-podman, and not against `local-recipes`, which Story 44.10 archives.** Proving a bootstrap against the repo that is about to stop being the working tree buys nothing, and a dedicated lane avoids the privileged-nesting surface podman-in-podman would add for one job. This places the Dream **`foundry-side`**. Status unchanged in this pass.

## 2026-09-17 — Firewalled Factory (folded from enterprise-airgap)

# Enterprise air-gap — everything works where the internet doesn't

## The Dream

The whole factory — packaging, intelligence, gates, decks — runs inside
regulated, air-gapped enterprises as naturally as it runs here: every outbound
dependency routable through JFrog Artifactory / internal mirrors, every
capability offline-first by design, credentials handled without leakage. Not a
port; a posture: **air-gapped is the default deployment story, not an
afterthought.**

## What is real (the core)

- **`docs/explanation/enterprise-deployment.md`** + `docs/reference/pixi-config-jfrog.example.toml` —
  the deployment doctrine.
- **Runtime-driven routing** in `_http.py`: truststore + JFrog/GitHub/.netrc
  auth chain — env-vars only, never committed config (CFE v6.0/v7.0).
- **Air-gap-by-design decisions** across the stack: atlas's
  `current_repodata.json` choice (explicitly JFrog-reusable), offline-safe read
  CLIs, offline-safe deck bundles, the Pyodide/WASM atlas compilation
  ([[pyforge-atlas]] G1).

## The frontier

- **[[presenton-pixi-image]]** and **[[pyforge-herald|deckcraft]]** — the two air-gapped
  application expressions, both unbuilt.
- **Warden's registry perimeter** ([[pyforge-warden]] ring 2): block/allow lists
  on Artifactory — quarantine before the firewall.
- **Closed (2026-09-09)** — the `JFROG_API_KEY` cross-resolver leak (the header
  attaching to every outbound request regardless of host) is **fixed**:
  `_http.py:508` gates `X-JFrog-Art-Api` on `is_configured_host`, with regression
  coverage in `tests/unit/test_http_jfrog_host_gate.py`,
  `test_dependency_checker_auth_host_gate.py` (including "never sent to an
  explicitly named public channel") and `test_inventory_channel_auth_host_gate.py`.
  ([[pyforge-doctor]] found it; [[pyforge-steward]] still owns the key lifecycle.)
- **Deployment & install operations** (bundles, OpenShift, mirrors) are the
  **Steward's** station ([[pyforge-steward]], adopted 2026-07-23).
- Offline bundle format for the whole operating model ([[pyforge-charter|pyforge-genesis]]
  behind a firewall) — kinship with [[sentinel]]'s §40 Airgap Bundle & Install.

## Kinships

- **[[miniforge-installer]]** (mason) — **reciprocal, recorded 2026-09-09.** Its activation
  trigger is *steward-owned and un-watched*: "steward's enterprise-airgap / Story 12.3 work
  surfaces a private-channel-locking need for a Python distributable." The socket already
  exists and is empty by design —
  `src/shared/packages/pyforge-mason/src/pyforge/mason/airgap_contract.py:54`,
  `SUPPORTED_DISTRIBUTABLES: dict[str, DistributableBackend] = {}`
  ("Empty by design (Story 9.2). External installers register later."). So whoever runs CAP-3's
  mirror exercise or Story 12.3's air-gap parity check must also decide whether a Python
  distributable needs private-channel locking, and tell mason if it does — nothing on the mason
  side watches for it. *(Fleet readiness 2026-09-09, mason-E1 / Class D D11; the reciprocal half
  is a note on `spec-enterprise-airgap`'s memlog.)*

## Realization log

- **2026 (CFE v6.0→v7.0)** — enterprise routing shipped runtime-driven.
- **2026-07-23** — Dream retro-seeded from the deployment doc + the pattern's
  presence across atlas/warden/presenton/deckcraft.
- **2026-09-09** — **Fleet readiness pass** (`_bmad-output/projects/pyforge-steward/planning-artifacts/research/fleet-readiness-decision-batch-2026-09-09.md`, row stA / § C2). The host-gate fix verified live (`_http.py:508` plus five regression-test files); § *The frontier*'s "Known health issue" bullet was stale, security-shaped text and is closed. **Still unexercised:** CAP-3's success clause ("pipeline phases run against a JFrog remote-repo mirror unchanged") has no recorded run — realization-gate partial, placed `foundry-side`. Status stays `realized`.

## 2026-09-17 — Django, Langflow, and DB-GPT scale as isolated containers behind one gateway (folded from enterprise-multi-agent-orchestration)

# Django, Langflow, and DB-GPT scale as isolated containers behind one gateway

## The Dream

The sibling [[asgi-multiplexer-monolith]] Dream folds Django, Langflow, and
DB-GPT into one process for latency; this Dream is its structural opposite
— the microservices answer to the same three-framework combination,
chosen specifically BECAUSE the monolithic path may be structurally
unviable (Langflow and DB-GPT's own FastAPI/SQLAlchemy dependency trees
can conflict badly enough that co-locating them in one Python environment
just doesn't solve). Each framework runs in its own container, isolated
by design, with one edge gateway (Traefik) doing path-based routing so a
single public hostname still fronts all three — and Celery/Redis in
between so long-running LLM/agent work never blocks Django's own request
cycle. The point is horizontal scalability and blast-radius containment
(one container crashing doesn't take the other two down) traded against
the network hop the monolith avoids.

## What it looks like when real

**Routing layer — SUPERSEDED 2026-08-14 (see § Realization log).** As
seeded, this Dream specified Traefik prefix-routing over `docker-compose`
to per-engine container ports (`/langflow` → 7860, `/dbgpt` → 8000 with
the prefix stripped, everything else → Django on 5000) with no port
published to the host, declared by `traefik.enable=true` + `PathPrefix` +
`stripprefix` labels on cookiecutter-django's own Traefik-fronted
production compose file. The operator's same-day infrastructure ruling
(PostgreSQL + Redis + Kubernetes only) replaced that mechanism with a
Kubernetes Ingress / OpenShift Route in front of one Service; realized
through [[python-agent-platform]], whose live edge is
`src/platform/deploy/charts/platform/templates/ingress.yaml` and
`src/platform/deploy/overlays/ocp/chart/templates/route.yaml` (pap:AD-11).
The paragraph is retained as the record of the option that was not taken;
it is **not** a description of anything built.

**Orchestration layer — Django dispatches, Celery executes, nothing
blocks.** Django handles UI/user input only; a long-running LLM/agent task
goes to Redis and a Celery worker picks it up, talking to Langflow/DB-GPT
over the internal Docker network (not through the public Traefik edge) —
mirrors the sibling Dreams' own "Pattern B/D" async-orchestration option,
but as the ONLY path here, not one of several.

**Data layer — the same three-schema PostgreSQL split, now owned by
independent containers.** `public` (Django), `langflow_schema`,
`dbgpt_schema` — identical schema-isolation contract to both
[[langflow-django-plugin]] and [[db-gpt-django-plugin]], but each schema's
owning framework now runs in its own container rather than sharing
Django's own process.

**Statelessness — every container is genuinely ephemeral.** No container
in the fleet keeps state that matters on its own local disk — local logs,
DuckDB files, local cache directories are all disabled or treated as
throwaway; conversational memory, agent configuration, and session data
all persist to PostgreSQL, so any container can be killed and replaced
without losing anything.

## Constraints

- **This is a DIFFERENT choice from the monolith Dream, not a fallback
  built the same way twice.** The decision between this and
  [[asgi-multiplexer-monolith]] is real engineering tradeoff (blast-radius
  containment + independent scaling vs. lower latency + one process to
  operate), not a default — whichever is chosen should be chosen on
  purpose, with the dependency-conflict feasibility check from the
  monolith Dream as one deciding input.
- **DB-GPT's own container needs a custom build**, not an off-the-shelf
  image (unlike Langflow, which ships `langflowai/langflow:1.11.2`
  directly) — its dependency chain sources from the Conda Enterprise Core
  repository specifically, the same constraint the sibling Dreams name,
  now expressed as a Dockerfile requirement rather than a pip/conda
  environment requirement.
- **No internal AI-engine port is ever exposed to the host** — the
  isolation intent survived the mechanism change (superseded 2026-08-14);
  today it is carried by one Service behind the chart's Ingress/Route, not
  by Traefik labels.
- **Statelessness is a hard requirement for horizontal scaling to mean
  anything**: if any container silently accumulates local state, adding a
  second replica of that container produces inconsistent behavior instead
  of more capacity — the "all state in PostgreSQL" rule isn't optional
  once more than one replica of anything exists.
- Environment surface named (shared `.env`, extending cookiecutter-django's
  existing `.envs/.production/` convention): `LANGFLOW_DATABASE_URL`,
  `DBGPT_DATABASE_URL` (each with its own `search_path` schema),
  `DBGPT_SESSION_STORAGE_TYPE=db`.
- Infrastructure floor (superseded 2026-08-14): as seeded, Docker Engine +
  Compose v2+, Traefik v2.10+, Redis 6+, PostgreSQL 14+. The governing
  floor is now the infra-kinds lock — PostgreSQL + Redis + Kubernetes only.

## Realization log

- **2026-08-13** — Captured as a seed from an operator-supplied
  architecture brief, immediately after [[asgi-multiplexer-monolith]] —
  the two are a deliberate pair (monolith vs. microservices) for the same
  three-framework combination, and this one arrived with a concrete
  `docker-compose`/`production.yml` extension (Traefik labels, service
  definitions for `langflow`/`dbgpt`/`celeryworker`) rather than prose
  alone. Not yet researched against this repo's own factory or any
  specific downstream project — no station claimed, no Spec derived, no
  decision made between this and the monolith option. Owner deliberately
  left as `guild` (intake, not a terminal owner) pending that decision.
- **2026-08-14** — Owner reassigned `guild` → `steward` by operator decision (2026-08-14 dream-backlog audit): Charter §5 reserves `guild` for pyforge-charter and forbids it as a terminal owner; the whole Django/Langflow/DB-GPT family lands under one deployment-owning station. Status stays `dreamt` — the family's preconditions (monolith-vs-microservices decision, dependency-solve spike, a named subject project) are unchanged.
- **2026-08-14** — **Dependency-solve spike PASSED (conda-native).** Operator-requested feasibility gate run via `micromamba create --dry-run -c conda-forge langflow dbgpt dbgpt-serve "django>=5" python=3.12`: solves cleanly — 373 packages, one environment: langflow 1.11.2 + dbgpt/dbgpt-serve 0.8.1 + django 5.2.15 agreeing on pydantic 2.13.4 / sqlalchemy 2.0.52 / fastapi 0.141.1. Both engines are now conda-forge packages this factory itself shipped (langflow-feedstock pushed 2026-08-13, db-gpt-feedstock 2026-07-22), so the co-install premise is verified-to-solve, not asserted — the monolith is a live option and neither sibling wins by default. The pair choice is now a deliberate decision awaiting the family's last precondition: a named subject project. **Python-3.14 lane (operator constraint, same day: everything must be 3.14-compatible): FAILS today** — `langflow-base` pins `bcrypt ==4.0.1` (langflow-feedstock recipe line 198, upstream's passlib-compat pin) and no py3.14 build of that bcrypt exists, while `dbgpt`+`dbgpt-serve`+`django>=5` alone solve clean on 3.14 (61 pkgs). The family's sole 3.14 blocker is that one exact pin; remedy is upstream langflow dropping the passlib-era pin or a runtime-validated feedstock loosening — tracked as a langflow-feedstock maintenance item. **Infrastructure constraint (operator, same day): core infrastructure is exactly PostgreSQL + Redis + a Kubernetes container platform (Red Hat OCP or Google GCP/GKE, Docker/Podman images) — nothing else.** This fits the family's existing shape (one PostgreSQL with public/langflow_schema/dbgpt_schema; Redis as the Celery broker; hard statelessness now mandatory since pods are ephemeral — pgvector inside the same PostgreSQL if DB-GPT needs a vector store, no separate one), and shifts the deployment mechanism from Compose/Traefik to K8s ingress/OCP routes at Spec time. It tilts the pair choice toward the microservices topology (per-service pods behind one ingress; replicas = capacity; the in-process co-location the monolith trades for is worth less when in-cluster networking is the platform norm) — the monolith stays viable only as a single-container deployment. Final pair choice still deferred to Spec intake with the named subject project.
- **2026-08-14** — **Operator architecture direction (same day, supersedes the open pair framing):** all components build on and integrate into ONE Django service — cookiecutter-django based, WITH FastAPI integration — grounded in [[django-accelerator-framework]]; the engines integrate **preferably as pluggable Django applications** ([[langflow-django-plugin]] / [[db-gpt-django-plugin]] Pattern-A shapes: ASGI mount + schema isolation), deployed on the PostgreSQL + Redis + Kubernetes platform recorded above. Scaling = replicating the whole service (statelessness mandatory); a per-engine sidecar container remains the fallback ONLY where pluggability fails (dependency or lifecycle isolation). Remaining precondition before Spec intake: naming the subject project.
- **2026-08-14** — **Subject project NAMED: [[python-agent-platform]]** (operator). The family's last precondition is met — the subject Dream and its family Spec (spec-python-agent-platform, pyforge-steward) consolidate all four same-day operator decisions plus the spike evidence; this dream's remaining role is the decision trail and its named pattern contracts.
- **2026-09-09** — **Fleet readiness pass** (`_bmad-output/projects/pyforge-steward/planning-artifacts/research/fleet-readiness-decision-batch-2026-09-09.md`, row stA / § C1). The § *What it looks like when real* routing paragraph and the two Traefik/Compose constraints were still live prose describing a mechanism this Dream's own 2026-08-14 entry retired; all three are now marked superseded with the decision trail kept. Verified against `src/platform/deploy/**`: zero Traefik references anywhere in `src/`, `scripts/` or `pixi.toml`; the shipped edge is the chart's `ingress.yaml` (one `path: /` rule to the web Service) plus the OCP overlay's `route.yaml`. Status stays `realized`; this was the clearest "realized ≠ in effect" text in the steward half of the pass.

## 2026-09-17 — The Distributed AI Economy — Intelligence Hubs, Frames, Cogs, Ops, and the Accountability Plane (folded from intelligence-hub)

# The Distributed AI Economy — Intelligence Hubs, Frames, Cogs, Ops, and the Accountability Plane

> **Seed Dream.** It carries the OpenTeams whitepaper *The Distributed AI Economy: Intelligence
> Hubs, Frames, Cogs, Ops, and the Accountability Plane* (Travis Oliphant, August 2026, Revision 9)
> into the Dream tier, section by section, so that `bmad-spec` can derive a contract from it. The
> whitepaper stays the source of record; this file is a complete distillation in our own words, with
> a few short attributed quotations — not a copy. Nothing below is an adoption decision.

## Source

- **Document:** https://ownyourintelligence.ai/downloads/Intelligence_Hub_Whitepaper_v9.pdf
  — 46 pages, US letter, produced with LibreOffice 24.2, file dated 2026-08-16; footer
  *OpenTeams | nebari.dev | August 2026 | Revision 9*.
- **Author / publisher:** Travis Oliphant (creator of NumPy and SciPy; CEO, OpenTeams). Companion
  sites: ownyourintelligence.ai, nebari.dev.
- **Integrity:** sha256 `5dabf2bec9cde59e5cc5bfa38eb08d3cd536daf20a6e6d7e815d76cd401dbe41`, captured
  2026-09-05. The PDF is **not** checked in (third-party copyright, 1 MB); re-fetch by URL and
  compare the hash before trusting a later revision against this text.
- **Canonical source repository** (found 2026-09-06 during RB-1):
  https://github.com/openteams-ai/inthub-whitepaper — `whitepaper.md`, `GLOSSARY.md`, `SOURCES.md`,
  `MESSAGING.md`; Revision 9 is tag `v9` (2026-08-17, commit `9c2856923b`), Revision 8 is `v8`
  (2026-08-06); no licence file. Cite later revisions by tag from this repository, not by PDF URL.
- **Field guide** (read 2026-09-09, RB-3): https://ownyourintelligence.ai/ — an Astro site (21 pages
  by sitemap: `/guide/*` in five parts, `/glossary/`, `/sources/`) that *reads* the whitepaper for a
  general audience; not a second source, and its "status audited" block is dated **2026-08-18**, one
  day before the Frame Spec went public, so it still says "no published specification". Its own
  additions: a glossary, a 15-question FAQ, and six **falsifiable indicators** (§ *The decade
  ahead*) against which an outside party can judge the thesis.
- **Implementation estate** (read 2026-09-09, RB-3): https://github.com/nebari-dev — 76 public
  repositories. A first-party Software Pack declares its maturity in its own `pack-metadata.yaml`
  (`level`: experimental / alpha / beta / ga), aggregated by
  `nebari-dev/software-pack-dashboard/tracked-packs.yaml`; the ladder is defined in
  `nebari-dev/software-pack-template/docs/release-readiness-checklist.md`. Derive readiness from
  those files, never from prose.
- **Evidence base:** 34 cited sources — McKinsey (×4), PwC (×2), Deloitte (×3), Stanford HAI
  AI Index 2025 + 2026, Brookings, OSI/OpenLogic State of Open Source 2026, Financial Times,
  Nadella at WEF Davos 2026, Hugging Face, NBER (×2), PEX Network, Dataversity, AlixPartners,
  Gartner (×2), Robert F. Smith (Vista), EU AI Act (Reg. 2024/1689, Arts. 12/14/19), NCSL state
  AI legislation, LinuxInsider, NIST AI RMF 1.0 + GenAI Profile, ISO/IEC 42001:2023, OWASP Top 10
  for LLM Applications, Black Duck OSSRA, Cloudflare OS, Earendil Works, IBM "What is the AI
  stack?". The paper notes that entries it could not re-verify are marked as such, and that one
  attribution (PwC operations survey) was corrected from Deloitte in an earlier revision. Every
  statistic below is the paper's claim, not ours — re-verify at intake before any Spec leans on it.

## The Dream

An organisation owns its intelligence. Its context, its AI workers, its workflows, the checks on
their work and the evidence they leave all live inside a perimeter the organisation governs, built
from shared abstractions that many parties can build to — so that the value of applied AI accrues
to the people who produced the context, and the AI era grows into an open economy rather than a
landlord-and-tenants arrangement.

PyForge is already such a hub in miniature: an owned factory on pixi and conda-forge, with its
context in tracked files, its workers as station skills, its workflows as bmad-loop runs, its
checks as detectors and Warden, and its evidence in ledgers. The Dream is that the Foundry speaks
the whitepaper's vocabulary — Frames, Cogs, Ops, Guards, Gates, Tracks, Organizational Memory —
deliberately rather than by accident, and that the Spec derived from this seed decides *which* of
those shapes PyForge adopts, aligns to, or merely names.

## The whitepaper, distilled

### Preface — why the author wrote it

Three decades of shared abstractions (SciPy, NumPy, Numba, conda, NumFOCUS, now the Applied AI
Society) taught the author one lesson: when a foundational layer is open an ecosystem forms and
value accrues broadly; when it is closed "a landlord forms, and everyone else rents." Enterprise AI
is at that fork. Frontier models are magnificent but rented, and the context, judgment and evidence
that make them valuable inside an organisation are leaking into systems the organisation does not
control. The proposal: organisations organise and adapt their existing IT into self-owned,
self-controlled, governed **Intelligence Hubs**; information technology evolves into **Intelligence
Infrastructure**; accountable intelligence must be intimate with the most important data, and that
intimacy is only safe when both data and intelligence are owned. Six abstractions carry the
argument — Frames, Cogs, Ops, Guards, Gates, Tracks. The paper is explicitly "not a product pitch";
OpenTeams is one contributor among many, and most of the value described is expected to accrue to
organisations the author has never met, as it did with NumPy.

### Executive summary

The next decade of enterprise AI will be defined by who deploys, governs and exchanges AI
capability as owned operational infrastructure — a shift from renting intelligence through
black-box APIs to sovereign, reproducible, auditable deployments. The architecture is three layers
plus one cross-cutting plane:

| Plane / layer | Core units | Does |
|---|---|---|
| Layer 1 — Infrastructure | Intelligence Hub · Nebari · Nebi | Own, deploy and integrate AI as sovereign infrastructure |
| Layer 2 — Execution | Frames · Cogs · Ops | Carry context, perform work, orchestrate outcomes |
| Accountability plane (cross-cutting) | Guards · Gates · Tracks | Verify the work, decide whether it proceeds, record the evidence |
| Layer 3 — Economy | The marketplace | Discover, exchange and monetise artifacts across Hubs |

Every Op declares a **Validation Strategy** so AI-generated work becomes accountable operational
intelligence rather than unverifiable output. The one essential first interface is a **Desktop/Web
Application** through which knowledge workers combine Frames, converse with Frame-oriented Cogs,
run Ops and share context. Market framing: McKinsey sizes sovereign AI at $500–600B by 2030; PwC's
29th CEO Survey (n=4,454) finds 56% of CEOs report zero financial impact from AI and 12% report
both cost and revenue benefit — the investment-to-outcome gap the architecture is meant to close.

### Where this sits in the AI stack

Not a rival stack. The shared abstractions sit inside the familiar layers — Frames at the data
layer, Cogs at the work layer, Ops at the application layer — and the accountability plane is the
paper's concrete answer to what the industry calls observability and governance, made shippable
with the artifacts themselves. Around an owned Hub a second economy of products forms (Hub
experience apps, compute and model management, Track stores, Gate consoles, Op and Cog builders,
Guard libraries, segment-specific Ops).

The paper's own honesty table, as of Revision 9:

| Status | Covers |
|---|---|
| Exists today | Nebari and `nebari-infrastructure-core`; Nebi (packaging and reproducibility, built on pixi, which built on conda); owned Hubs in production; Frames as governed artifacts with storage, identity and connectors; a Desktop/Web Application; owned model serving on open weights |
| In active development | Cogs and Ops as first-class installable objects with declared tools and permissions; the Op manifest with a declared validation strategy; multi-organisation Hubs; the first Guard libraries |
| Thesis | The accountability-plane runtime at scale; a marketplace exchanging artifacts across many independent Hubs; the distributed AI economy itself |

Nebi is singled out as the thesis in miniature: it builds on pixi, which built on conda, rather
than inventing distribution anew — shared abstractions compounding across generations.

### 1. The problem — rented intelligence is fragile, and context leaks away

Organisations know AI is strategic yet depend on vendor-controlled black boxes they cannot inspect,
reproduce, audit or own (the paper names Codex, Claude Code/Cowork, Grok and Gemini), and even when
they can deploy capable AI they cannot capture and propagate the organisational context — rules,
terminology, goals, style, norms — that turns generic AI into specialised work. Eight failure modes,
each with a root cause and a business impact: **vendor lock-in** (third-party APIs → strategic
dependency, cost unpredictability); **security leaks** (data leaves → lost moat and IP, regulatory
exposure in healthcare/finance/government); **execution opacity** (no visibility → cannot audit or
reproduce); **integration fragility** (no standard for how AI plugs into workflows → cost and
breakage); **value leakage** (capabilities cannot be shared or monetised); **context dissipation**
(no portable container for rules, terminology, norms, skills, tools, prompts and processes →
repetitive re-setup, brand and policy drift, the ROI-fuelling context does not stay with its
producer); **governance vacuum** (1 in 5 organisations has mature agent governance — Deloitte 2026;
AI incidents up 56.4% in 2024 — Stanford HAI; 43% have no formal AI governance policy — PEX);
**talent scarcity** (worker skills the #1 barrier — McKinsey; only 20% report high talent
preparedness — Deloitte). The root cause is architectural: no standard model for what an owned
deployment looks like, how capabilities are packaged into executable units, or how organisational
knowledge is encoded, inherited, shared and exchanged. Two market voices frame it: Satya Nadella at
Davos 2026 — sovereignty means embedding the firm's tacit knowledge in weights the firm controls,
otherwise "you're leaking enterprise value to some model somewhere" — and Robert F. Smith of Vista,
who is "shocked" that CEOs on an ARR race have leaked intellectual property.

### 2. The vision — a distributed economy of owned intelligence

Every organisation — enterprise, government, research institution, startup — runs its own Hubs:
sovereign, governed environments integrating its data, legacy applications, AI-native workflows,
policies and models inside its own perimeter, appropriately virtualised across private cloud and
edge. The sovereignty argued for is realistic, not absolutist: Brookings (Feb 2026) finds
full-stack AI sovereignty structurally infeasible for almost any country, so the market for trusted
intermediaries is permanent; Stanford HAI names four sovereign-AI objectives (cultural autonomy,
national security, economic competitiveness, regulatory oversight); McKinsey (Mar 2026) calls
sovereign AI "an ecosystem play" with sovereignty applied deliberately at critical control points.
Control your model choice, data paths, policies and evidence — without fabricating chips or
training a frontier model.

Hubs need not stay isolated: they connect "as a drawbridge connects walled castles", so derived
results flow under the policies of the organisations accountable for the data. Four versioned,
exchangeable artifacts travel those pathways: **Frames** (scoped context, inherited across scopes,
shareable internally and externally), **Cogs** (specialised AI workers oriented by Frames —
reproducible, modular, self-contained cognitive workers), **Ops** (installable, versioned programs
of AI-influenced work, accountable to human oversight) and **Guards** (installable, versioned test
and verification code).

Two framings complete the vision. First, the **Intelligent Ops Factory**: where AI-native software
factories capture requirements, architecture and structured context upstream and feed it to agents
so they produce governed software, an Ops Factory produces and continuously maintains an
organisation's standard operating procedures inside its own Hub — the output is operational
intelligence the organisation owns, not an application; many parties can operate such factories
because the abstractions are shared. Second, **no "Hub to rule them all"**: a distributed fabric of
owned Hubs interoperating through shared open standards, not a shared owner. OpenTeams
participates by contributing Nebari and Nebi, operating a public reference Hub for small
organisations, building products around the Hub and offering maintenance — and argues a
**services / concierge layer** is necessary because the open-source AI ecosystem (model servers,
vector databases, orchestration, observability, identity) is vast, fast-moving and fragmented. The
concierge role is deliberately non-exclusive.

### 3. Layer 1 — Infrastructure

The canonical relationship, held throughout: **Nebari** is OpenTeams' flagship open-source
contribution; **Nebi** is the reproducibility and distribution mechanism; the **Intelligence Hub**
is a customer-specific assembly of open-source and proprietary components that someone integrates,
governs and maintains. No single tool is the infrastructure.

**3.1 Nebari.** Since June 2025 the project has been rearchitected into a modular, composable stack:
`nebari-infrastructure-core` plus more than fifteen software packs at varying maturity, from the
original Jupyter data-science use case to serving open-weight LLMs and GenAI chat. Within its scope
it standardises compute and environment management across cloud and on-premise, model deployment
and versioning, tooling interoperability, and RBAC / audit logging / governance primitives. It is
open-source and additive — usable à la carte on top of existing infrastructure. Stewards named:
Travis Oliphant and Dharhas Pothina. A Hub "is not a Nebari deployment"; Nebari may play a role but
rarely the only one. Market support: OSI's 2026 State of Open Source (n=700+) finds lock-in
avoidance cited by 55% of respondents, up 68% year over year; Black Duck OSSRA on open-source
prevalence; a January 2026 industry quote that open standards let the ecosystem inspect, test and
harden the protocols agents use.

**3.2 Nebi.** The installation foundation: definition, installation and lifecycle management of
complex deployable environments, built and working today on pixi and conda. It defines the common
format by which Frames, Cogs, Ops and Guards are packaged; manages dependencies and environment
snapshots so an Op installed in one Hub behaves identically (within generative-AI limits) in
another; enables versioned rollout and rollback of AI systems, Frames and dependent Cogs; and is the
installation primitive and reproducibility guardrail that makes a marketplace technically possible.
Because it can package anything the open-source community creates, it bridges the ecosystem's
varied standards and the Frame/Cog/Op/Guard ecosystem — without it those artifacts would be
application-layer agreements with no infrastructure-layer enforcement.

**3.3 The Accountable Intelligence Hub.** A particular configuration of open-source components
deployed inside an organisational perimeter, the concrete realisation of the standard and the
centrepiece of the architecture: where Frames are made manifest and connected to Cogs, where Cogs
are installed, configured and run, where Ops orchestrate Cogs, and where the organisation connects
outward to the marketplace as consumer and, over time, publisher. Seven characteristics: operates
inside the organisation's perimeter (cloud, on-prem, hybrid); integrates with ERP/CRM/warehouses/
APIs; enforces governance on model behaviour and data access; stores, versions and manages the
inheritance graph of Frames; provides full auditability of AI actions; stores and governs Tracks;
connects bidirectionally to the marketplace. No two Hubs are identical, by design; nobody is asked
to migrate. Market support: Deloitte sizes the on-prem hybrid market above $50B for 2026 and finds
77% of enterprises weigh a vendor's country of origin, 58% build primarily with local vendors;
McKinsey's "key control points are sovereign by design"; PwC finds 87% of operations leaders
hampered by poor data quality, with McKinsey adding that localisation does not make data usable —
strong sovereign ecosystems build data products and sharing mechanisms.

**3.4 Organizational Memory.** The persistent context substrate that turns a Hub from a server-side
deployment of AI tools into a compound learning system. Frames hold **intentional** context (what
humans chose to make explicit); Cogs and Ops generate **emergent** context (what actually happened);
Guards, Gates and Tracks are part of the same memory. It is a capability on a continuum, not a
product: at the simplest end a version-controlled directory of Frame files; at the richest, full
conversational records of every Cog interaction, semantic retrieval over them, structured records of
every Op execution with its human decisions, knowledge graphs of concepts/decisions/people/outcomes,
existing knowledge bases and ERP data, and time-aware retrieval. The Hub prescribes no technology —
it provides integration points and governance hooks — and the paper offers a menu: versioned Frame
repositories (Git/GitHub/GitLab or object storage), wikis (Confluence, Notion, Obsidian), vector
stores (Chroma, Weaviate, Qdrant, Milvus, pgvector), AI memory frameworks (Mem0, Letta, Zep;
LangChain/LlamaIndex modules), observability platforms (LangSmith, Arize Phoenix, Helicone),
knowledge graphs (Neo4j, ArangoDB), lakes and warehouses (Snowflake, Databricks, Iceberg,
BigQuery, PostgreSQL). A typical configuration combines an object store for Frame versioning, a
vector database for Cog conversations and an observability platform for Op executions. Governance
is essential: access controls, retention policies, anonymisation/redaction, audit trails, and **the
ability to forget**. Memory belongs to the organisation that produced it — "intimacy without
ownership is exposure" — so a Hub cannot be rented or bought whole; vendors and contractors may
maintain parts of it.

### 4. Layer 2 — Execution: Frames, Cogs and Ops

**4.1 From models to work.** The gap is not at the model layer but at execution: turning a capable
model into a reliable, auditable, governable unit of work, while keeping the organisational context
with the organisation instead of dissipating it into one-off prompts and vendor-side logs. Evidence:
72% of enterprises have sovereign AI on the roadmap but 13% are on track (McKinsey); 12% / 56% CEO
figures (PwC); 34% of organisations genuinely reimagining with AI and 1% self-described AI-mature
(Deloitte). The **progression of value**: models predict tokens → Frames orient humans and Cogs to
shared context → Cogs perform specialised work under Frames, skills, tools, memory, permissions and
Guards → Ops orchestrate outcomes with human oversight. A **running example** threads the paper: an
accounts-payable analyst launches a *Vendor Fraud Review* Op; Company Policy, Procurement Rules and
Fraud Detection Methodology Frames orient every step; Invoice Extraction, Vendor Risk and Anomaly
Summary Cogs do the work; Schema, Source, Privacy and Consensus Guards check it; low confidence or
high vendor risk routes the case to a human before any vendor is flagged; the full Track is retained.

**4.2 Where agents fit.** The industry converged on the agent — a model in a loop with tools pursuing
a goal — and the hard problem is no longer building one but **employing** one: who does it work for,
whose context and policies govern it, which tools and data may it touch and under whose identity,
how much autonomy was granted and by whom, who checks the work before it has consequences, what
record remains. "Agent" is a runtime blur across three things the architecture keeps separate: the
**capability** (a Cog — installable, versioned, auditable before it runs), the **engagement** (an Op
— goal, autonomy budget, checkpoints, validation strategy) and the **continuing actor** (identity,
credentials, memory, history — held by the Hub: identity from its directory, credentials brokered
and scoped, memory in Local and Organizational Memory, history in Tracks). An agent, precisely, is a
Cog engaged through an Op, given identity and memory by the Hub; fused into one word, these are how
vendors capture instance state and why governance cannot be tailored. The employment mapping:
Frames are the context and policies; a Cog is the qualified hire; an Op is the assignment; Guards
check the work; Gates are the autonomy budget; Tracks are the personnel record; the Hub is the
workplace. Autonomy is granted per engagement, not per platform (a drafting Op may run nearly
unattended, a payments Op may need approval at every step) — the shape Gartner now insists on,
predicting that by 2027 40% of enterprises will demote or decommission autonomous agents over
governance gaps found only after incidents. Cloudflare OS validates the category (workspace grounded
in organisational context, policy-enforcing "Gatekeepers", persistent app platform) while showing
openness and sovereignty are different properties — Apache-2.0 code designed for one vendor's
network, self-hosting an in-progress escape hatch; Earendil Works documents providers making
sessions deliberately non-portable. Whoever holds an agent's context, memory and history owns the
agent. Agents operating infrastructure (installing, provisioning, patching) are Ops like any other:
Guards pre-check authority, Tracks record actions, Nebi pins artifacts. "Agents are the hands; the
Hub is the employer of record."

**4.3 Frames — shared cultural alignment.** A Frame is a scoped, text-based artifact (a file or folder
of files using an open protocol) carrying the cultural and operational context within which work
happens — the brand voice, terminology, regulatory constraints, conventions and norms that today
live in wikis, Slack history and senior heads. "Context, in this sense, is capital": every prompt
that re-explains the organisation is capital spent as an expense; a Frame is the same context
accreting as a versioned asset. Frames are first-class — authored, discovered, exchanged and
inherited independently of Cogs and Ops. Typical contents: rules, terminology, goals, style, norms,
skills, tool specifications (Nebi or similar spec files), output Guards, prompts, architecture
descriptions, business-process details. Six essential properties: **scoped** (organisation,
department, team, project, role or relationship), **inheritable** (child extends parent; the chain
of authority is auditable), **composable** (company + department + project + ad-hoc for one
session), **shareable** (internally, or selectively externally with reviewed subsets), **discoverable**
(internal libraries, communities of practice, open registries — most Frames spread by community
adoption, not sale) and **owned** (by an accountable human or group — the slice of direct human
accountability in the context). A Frame may declare a Guard that must run on the system's output.
Why a distinct layer rather than "just prompts" or "just skills": a Frame is an organisational
artifact governed by its owner — versioned, audited, inherited, exchanged — the cultural commons made
explicit and portable yet protectable. Illustrative Frames: Brand Voice (marketing), Healthcare
Compliance (legal, pointing to a mandatory Guard), a Q4 Sales Playbook, an External Vendor Frame
with selectively shared sections, a Pharma R&D Compliance Frame published by a consortium. Five use
cases OpenTeams runs itself: internal alignment (a Company Frame every division/team/project/person
inherits), sister companies and ecosystem peers (Product Direction Frames), open-source communities
(Community Frames — Nebari among them), partner engagement (a Partner Frame: "the Frame is the
contract of context") and investor messaging (an Investor Frame against message drift). The **Frame
protocol** — an open specification for the artifact's structure — is the standard that makes the
exchange possible: Nebari standardises infrastructure, Nebi packaging, the Frame protocol cultural
alignment.

**4.4 Cogs — AI workers oriented by Frames.** A Cog is a discrete AI-powered worker, the atomic unit
of AI work — "an AI worker you can hold to account": an assembly of a (possibly specialised) model,
a context including one or more Frames, the skills/tools/APIs it may use, and its governance
parameters (data it may access, actions it may take, what needs human approval), that can be named,
versioned, inspected and replaced. Cogs are the key artifact Nebi distributes and can carry all code,
dependencies and weights. Three types: **model-heavy** (deploys the foundation model), **context-heavy**
(the data and context, pointing at a model by dependency or API endpoint) and **combined** (a complete
isolated worker). Context management is the central discipline: Frames are the durable governed
foundation, around which retrieved documents, slices of Organizational Memory, conversation history,
tool outputs, real-time data and task instructions are assembled at invocation — "a well-constructed
Cog is, in large part, a well-managed context." The **harness explosion** (agent loops, tool-calling
frameworks, graph orchestration, memory scaffolds, skill libraries, evaluation hooks, new ones
monthly) is read as evidence that weights alone are not a worker; a harness is a capability a Cog
builder uses, not a competitor to the Cog, and the Cog abstraction makes the harness choice an
internal detail — a vertical specialist can build a Contract Review Cog on one harness while a
community builds an Invoice Extraction Cog on another and an Op composes both. Cogs are the level at
which AI behaviour becomes auditable like a worker: not "what did the model do?" but "what did this
Cog do, with what inputs, under which Frames, with what outcome?" Productivity evidence: the NBER
"Generative AI at Work" study (5,179 support agents) found a 14% average gain and 34% for novices;
NBER WP 34984 (n=750 executives) finds positive, sector-varying gains expected to strengthen in
2026. Cogs are not usually standalone agents — they can be run directly for debugging, validation,
analysis or simple operations, but normally live inside an Op.

**4.5 Ops — orchestrated AI workflows.** An Op is "the application of the distributed AI economy": the
supervised workflow a human at the keyboard launches, mapping onto how knowledge workers think about
their job — "Close the books", "Onboard this customer", "Qualify this lead", "Draft this campaign",
"Review this vendor for fraud". Composition: one or more Cogs (each with embedded Frames);
workflow-level Frames; a supervising model that sequences, parallelises and handles the unexpected;
human-in-the-loop checkpoints; a declared Validation Strategy (Guards, Gates, Track); integration
logic to enterprise systems; a Nebi-compatible manifest (dependencies, environment, configuration).
Invocation from wherever the user already is: an icon in the Desktop/Web launcher, a CLI or chat
command, a button or link inside a business application, a scheduled or event-triggered job.
Authored once and installed into any compliant Hub, picking up the local Frames — the npm/pip
analogy, for supervised Frame-aware workflows rather than libraries. Market support: Deloitte
anticipates agent marketplaces and argues advantage lies with organisations that redesign
end-to-end processes around agents; 74% of companies plan agentic AI within two years. Seven
characteristics: **versioned** (identifier and changelog), **installable** (via Nebi), **Frame-oriented**
(declares required/applied Frames), **supervised** (coordinating model + human checkpoints),
**triggerable**, **self-contained** (Cogs, logic, integration specs, Frame declarations) and **composable**
(Ops call Ops).

### 5. The accountability plane — Guards, Gates and Tracks

Every AI-assisted workflow must answer two questions: what context should guide this work (Frames),
and how do we know the result can be trusted (Guards, Gates, Tracks). The plane cuts across all
three layers rather than sitting beside them. Without validation AI work stays fragile; with it, it
becomes operational intelligence — and in enterprise, government, healthcare, finance and legal
settings output must be verifiable, governable, auditable and accountable, not merely useful. The
validation gap: rising incident counts with rare standardised evaluations (Stanford HAI); McKinsey's
"gen AI paradox" — ~80% deployed, ~80% no material earnings impact, under 10% of use cases past
pilot — with the prescribed remedy being exactly this layer. Validation runs during Frame
construction, Cog development and Op execution. The paper's own summary line: *"Frames guide the
work. Cogs perform the work. Ops orchestrate the work. Guards verify the work. Gates decide whether
the work proceeds. Tracks make the work accountable."*

**5.1 Guards.** Reusable verification and protection components that check whether a Cog's or Op's
output or action is correct, safe, policy-compliant and ready for use. Broader than tests: some
deterministic, some probabilistic, some comparing independent Cogs, some requiring human review;
running before, during or after work. A Guard can check that the right Frames were applied, that
output matches a schema, that answers are grounded in approved sources, that a proposed action does
not violate policy, that no sensitive data is exposed, that independent Cogs agree, that confidence
is high enough for autonomous action, that a human expert must review, and that behaviour is not
drifting from previously validated behaviour. Named library shapes: Schema, Source, Policy, Privacy,
Consensus, Drift and Expert Guards. The principle: Frames *may* declare Guards; every Op *must*.
Validation is part of Frame and Op design, not a policy-team afterthought.

**5.2 Gates.** Decision points where the results of one or more Guards determine what happens next:
continue, pause, request human approval, escalate to an expert, retry with a different Cog, run more
validation, or stop. "Guards check. Gates decide." Examples: unsupported claims → pause for revision;
low confidence → human review; sensitive data → stop before external transmission; strong Cog
disagreement → expert escalation; all pass → proceed. Gates encode the fact that not all failures
are alike — some need correction, some review, some escalation, some termination — and in the
running example a low extraction confidence or a high vendor-risk score is a routing decision, not a
failure state. Regulation expects formal Gates: the EU AI Act's human-oversight article (Art. 14)
requires that a natural person can interpret, decline, override, reverse or stop the system —
timelines under the AI Omnibus political agreement of December 2027 for standalone high-risk
systems and August 2028 for AI embedded in regulated products.

**5.3 Tracks.** The durable record of an Op or Cog execution: the Op run, Cogs invoked and Frames
applied; input data and source references; model versions and configuration; Guards executed with
results and confidence; Gates passed, failed or escalated; human approvals, edits and overrides;
final outputs or actions; timestamps, user identity, permissions and environment; links to
Organizational Memory. Purposes: auditability (reconstruct why), governance (verify procedure),
learning (corrections become signals for improving Frames, Cogs, Ops and Guards), debugging and
trust. "The Track is not just a log file. It is a structured accountability artifact." Unlike the
other four artifacts, Tracks are usually not exchanged — retained under the producing Hub's
governance, produced only for audits or regulators: "Evidence is not for sale." The EU AI Act
requires automatic event recording and deployer log retention (Arts. 12 and 19); Tracks satisfy
that by construction.

**5.4 Validation across the Op lifecycle.** Four stages, each with its core question and example
controls: **pre-flight** (is this Op allowed and configured? — permission, required-Frame, data
authorisation and model availability checks), **in-flight** (is the work within policy and bounds? —
tool-use, privacy, confidence, policy checks, intermediate review Gates), **post-run** (is the output
correct, useful, safe, actionable? — source grounding, schema validation, expert sampling,
consensus, final approval Gates) and **continuous** (is quality improving, degrading or drifting? —
regression tests, drift detection, benchmark suites, incident reviews, sampled expert audits). A
low-risk drafting Op may need format checks and user review; a high-risk fraud Op may need source
grounding, multiple independent Cogs, expert sampling and a Track retained for years; clinical,
legal, financial and public-sector Ops may need formal Gates before any recommendation becomes an
action. The lifecycle aligns with NIST AI RMF 1.0 (govern, map, measure, manage) and its Generative
AI Profile — declaring Guards, Gates and Tracks per Op is how that framework becomes executable.

**5.5 Seven categories of Guards.** **Algorithmic** (deterministic rules or known results — code
passes tests, SQL executes, totals reconcile, JSON matches schema); **Source-Grounding** (claims
supported by approved evidence; cited passages actually support the conclusion); **Consensus**
(agreement across independent Cogs, prompts, models or paths — two of three must agree; a verifier
Cog reviews another); **Expert** (human judgment on sampled or high-risk outputs — periodic 5%
sampling, mandatory review of high-risk classifications, approval before external communication);
**Policy & Safety** (inside allowed boundaries — no private-data release, no unapproved tools or
sources, no action beyond the user's permissions, brand/legal/ethical constraints); **Regression &
Drift** (golden sets after model updates, rising error rates, a new Frame that degrades performance);
**Outcome** (the intended business result — fewer false positives, shorter onboarding, more contract
risks caught, lower cost without added risk). The strongest are algorithmic; the most
business-meaningful are Outcome Guards; Policy & Safety Guards connect directly to Frames.

**5.6 The Validation Strategy — part of every Op's contract.** Every Op declares which Guards it uses,
where Gates occur, what Tracks are retained and when human review is required, answering: what must
be checked before running and which Frames, Cogs, tools and data are authorised; which outputs need
algorithmic validation and which claims need grounding; when consensus is required; when human or
expert review is required and at what thresholds; what evidence the Track must preserve and for how
long; how failures, corrections and overrides feed back into Organizational Memory. ISO/IEC 42001
(the first AI management-system standard) asks for lifecycle management, independent audit and
continual improvement; a declared strategy makes that concrete and machine-checkable. "An Op is not
complete unless it declares how its work will be verified." The paper sketches the running example
as a validation-aware **Op manifest**: the Op's name; its three Frames; its three Cogs; Guards grouped
by stage (pre-flight: required-Frame, permission, data-source authorisation; in-flight: tool-use
policy, sensitive-data, confidence; post-run: schema, source-grounding, consensus, expert-sampling);
Gates as threshold rules (confidence below 0.80 → human review required; consensus disagreement
above 0.25 → expert review; sensitive data detected → stop and escalate; vendor risk high → human
approval); and a Track block with a seven-year retention and an include list (Frames used, Cogs
invoked, source documents, Guard results, Gate decisions, human approvals, final output).

**5.7 How validation completes the architecture.** Frames define the rules; Guards verify the work
stayed faithful to them (a Healthcare Compliance Frame's rules, a Privacy Guard's check). Cogs
perform; Guards check reliability — and some Guards are themselves Cogs when validation needs
interpretation. Ops orchestrate; Gates decide whether they proceed. Tracks flow into Organizational
Memory, closing an eight-step **Accountability Loop**: Frames orient → Cogs perform → Ops orchestrate
→ Guards validate → Gates control action → Tracks preserve evidence → Organizational Memory learns →
Frames, Cogs, Ops and Guards improve.

**5.8 Validation as an open-source opportunity.** Guard libraries, benchmark suites, prompt-injection
test harnesses (prompt injection tops the OWASP Top 10 for LLM applications), source-grounding
validators, schema and format Guards, domain compliance Guards, red-team datasets, expert-sampling
frameworks, drift monitors, Track schemas, evidence-record viewers, audit and governance dashboards.
Trust cannot be built by one company; it compounds when the ecosystem can inspect, improve and share
the validation tools. "Open Guards can become to accountable AI what open test frameworks became to
software quality."

### 6. Layer 3 — the marketplace

**6.1 Four classes of exchanged artifact,** each with its own publishers, audience and dynamics: **Ops**
(service-as-software under subscription, usage or outcome arrangements), **Cogs** (rented, purchased,
given away or subscribed), **Frames** (the vast majority shared freely within and between organisations;
a few offered commercially as licensed expertise) and **Guards** (many published openly by communities
and experts; commercial libraries encoding regulated-industry expertise — a HIPAA Privacy Guard, a
KYC Source Guard, a Contract Citation Guard, a Prompt Injection Guard). Organising around four
classes rather than one is a deliberate decision: the work, the workers, the context that orients
them and the validation that makes them trustworthy. **Horizontal vs vertical AI:** horizontal Ops
are authored once and installed across many Hubs; vertical specialisation — historically bespoke
consulting that dies with the engagement — becomes portable when the same horizontal Op picks up an
organisation's Frames, is checked by its Guards and leaves Tracks under its governance. **What is
scarce when code is free:** verification, context and accountability. A HIPAA Guard is valuable for
who stands behind it; a Frame is distilled expertise with a named owner; an Op with a thousand
validated Tracks is trustworthy in a way a fresh one is not, and that cannot be faked because Tracks
only accumulate through governed real use — "when generation is free, provenance is the product."
The Frame side of the economy is coordination and shared abstraction more than transaction
(communities of practice, consortia, open-source ecosystems, internal departments). Tracks are not
exchanged, though anonymised or aggregated Track data can inform quality rankings and trust
signals. Pricing trajectory: Gartner (via Deloitte) projects at least 40% of enterprise SaaS spend
shifting to usage-, agent- or outcome-based pricing by 2030; AlixPartners says incumbents must
consider dismantling the pricing models they were built on.

**6.2 The network flywheel — and its brakes.** More Hubs → a larger market for publishers → more
artifacts make each new Hub more valuable → more deployments generate more data on what works →
better artifacts strengthen the marketplace → more Hubs. The paper names four brakes: **cold start**
(the first artifacts are the ones organisations build for themselves anyway; a Hub is valuable
before it exchanges anything), **fragmentation** (three incompatible Frame formats would be worse
than none — standards work is a first-class deliverable), **quality collapse** (Guards nobody trusts,
Ops that pass their own checks and fail in the world — provenance is the defence; lose it and the
marketplace degrades to a code repository) and **incumbent bundling** (a large vendor ships the whole
shape free on rented compute — "the brake most likely to bite"; the only durable answer is that
ownership must be easier than renting). Macro tailwinds: the FT on deglobalisation as a supplier
windfall; Nvidia's $30B sovereign revenue in FY2025; Stanford HAI's $581.7B global corporate AI
investment in 2025 (+130% YoY).

**6.3 Who participates.** Enterprises (deploy Hubs, author Frames, install artifacts); AI developers
(build and publish Ops and Cogs); domain experts (author Frames, configure Cogs, define Op logic);
communities and consortia (open Frames codifying methodologies and vocabularies); consultancies and
agencies (methodology Frames, mostly open); system integrators (deploy and customise Hubs, bespoke
Ops and Frames); open-source contributors (extend Nebari, Nebi, the Frame protocol, Cog and Op
standards); Guard publishers and validation experts (Guards, Gate policies, benchmark suites, Track
audits); regulators and standards bodies (rules, schemas, test profiles, reference Guards).

### 7. Products around the Hub — the Desktop/Web Application as worked example

**7.1** Architecture alone does not create adoption. A second economy forms around an owned Hub —
experience applications, compute and model management, Track stores and viewers, Gate and review
consoles, Op and Cog builders, Guard libraries, segment-specific Ops, integration and operations
services — every one buildable by many parties and integrable into a Hub the organisation owns.
The Desktop/Web Application is worked through as one such product, not the category.

**7.2 Target user:** knowledge workers in sales, marketing, project success, accounting, legal, HR, IT
and shared services — people who operate inside well-defined contexts, apply organisational norms to
every task, need AI that respects those contexts without re-orientation, routinely share context
across boundaries, and are not engineers.

**7.3 Memory in the application.** A personal **Local Memory** absorbs the user's active Frames —
Company on joining, Department layered on, Project composed further, marketplace Frames installed,
personal Frames authored — and becomes the substrate every conversation and Op inherits. Beyond it,
a permissioned window into **Organizational Memory**: the user's own past Cog conversations and Op
runs, their team's where access is granted, and the documents and records their role authorises. The
boundary is policy-controlled (a sales rep sees their accounts, not others'; a clinician their care
team's protocols and summaries, not records outside it) with uniform access controls, retention,
anonymisation and audit. Local Memory is private by default and promotion outward is the user's
call; reach into Organizational Memory is Hub-governed, visible, auditable and reversible by
administrators.

**7.4 Three modes of engagement:** **Applications** (Ops as launcher icons — "the buttons that do the
job", optionally picking up the user's active Frames or pinned to pre-loaded ones), **Conversations**
(chat with Cogs already oriented by the active Frames — brand voice, terminology, goals and tools
without setting the stage) and the **Cog Library** (load a Cog directly as a standalone tool for
analysis, validation, debugging, one-offs, or to explore what exists).

**7.5 Frame management** is the application's most distinctive capability: install Frames from the
marketplace, the internal library or partners; combine them for a session with the application
managing the inheritance graph; author or extend; share internally or externally with field-level
controls; give feedback either as scores on particular concepts on a six-point scale (−10, −1, −0,
+0, +1, +10) or as suggested changes routed to the accountable author; publish back to the
organisation's library, a community board, a user, or the open marketplace. The application is
both a productivity surface and a context exchange.

**7.6 Hub health and governance** for administrators: resource utilisation and model-serving status,
an audit-log browser (AI actions, human interventions, Frame applications, data accesses), policy
management across Frames/Ops/Cogs, and user/role management.

**7.7 Making validation visible** without overwhelming users: Guard status per Op run or Cog output,
Gate prompts in-workflow, a Track view for authorised users, confidence and risk indicators, a
correction workflow that feeds Organizational Memory, and validation badges. Plain language for
users ("This Op passed all required Guards", "This result needs expert review", "A Track has been
saved for audit"); deeper views for compliance (Guard configuration, Gate thresholds, retention,
sampling rates, drift reports, failure trends).

**7.8 Products as market development:** they lower the barrier to Hub deployment, make discovery
app-store-like, create a usage feedback loop for artifact quality, serve the Applied AI Society's
credentialing as a training environment, and demonstrate an owned Hub in the most persuasive way — a
knowledge worker doing their job, with AI, under the right Frames.

**7.9 Technical architecture:** cross-platform native (macOS, Windows, Linux) plus web; local-first
(full function against a local Hub when remote Hub or marketplace is unreachable); Hub-agnostic
(any standards-compliant Hub); Nebi-integrated (artifact install and lifecycle through the Nebi
client); marketplace-connected; local-memory-backed; validation-aware; extensible via a plugin
architecture for Op developers' custom Cog configuration UIs.

### 8. Ecosystem strategy — Nebari, Nebi and the startup ecosystem

**8.1 Open source as the trust foundation.** The marketplace only works if an Op behaves the same in
any Hub, a Frame is interpreted the same by any Cog, and the protocols are stable and open — trust
grounded in open source. Nebari is company-backed to be nurtured with focus but is establishing
community governance, the dynamic that made Python the default language of AI. Adoption is
self-reinforcing, and OpenTeams as primary steward captures some value through enterprise services,
marketplace fees and its own Cogs and Ops.

**8.2 Nebi as the distribution mechanism** — pip to Python, npm to JavaScript: the plumbing that lets
everyone focus on authoring and using artifacts rather than deployment mechanics. Its trust role:
dependencies resolved and pinned, installations logged, every deployment auditable.

**8.3 The startup ecosystem.** As Kubernetes spawned cloud-native startups, Nebari and Nebi can
found a generation of domain-expert AI businesses that publish vertical Ops, Cogs and Guards and —
uniquely — Frames monetising accumulated industry knowledge: a healthcare-informatics expert's HIPAA
Compliance Frame, a consultancy's methodology Frame, a law firm's Contract Review Frame, and the
same pattern across energy, agriculture, legal, financial services and government. No single company
should build every vertical artifact; the economy needs infrastructure and a marketplace that make
it attractive for experts to build them. McKinsey: up to 40% of AI workloads in the public sector and
regulated industries could move to sovereign environments; Hugging Face's Spring 2026 report: open
source remains the foundational layer for building, evaluating and governing AI.

### 9. The landscape

Two axes — how open the standards are, how much the organisation ends up owning — and six rows, each
a legitimate choice: **foundation model providers** (OpenAI, Anthropic, Google — frontier capability
via API, the models most Cogs will call; but context, session state and evidence live in the
provider's system); **cloud AI platforms** (SageMaker, Azure ML — managed scale; the cloud's
standards, limited portability, no shared abstractions for context or work); **agent frameworks**
(LangChain, AutoGen and many harnesses — rapid construction; a harness is a capability, not a
governance model, and a natural layer inside a Cog); **agent OS platforms** (Cloudflare OS — the whole
shape, open source and usable; designed for one vendor's network, self-hosting maturing, standards
governed by one company); **enterprise software vendors** (Salesforce, ServiceNow — AI where the work
happens; context bound to one suite); and **an owned Hub on shared abstractions** (this paper — open
standards and owned deployment together, portable context, accountability shipping with the
artifacts; younger, dependent on an ecosystem forming, and the organisation shoulders ownership
responsibilities others would carry). None is a competitor to defeat; several are components an
owned Hub uses. The durable claim is compounding — open-source trust, portable context, accountable
execution and four-class network effects reinforcing each other — and the room is set by the
readiness gap: 88% of CEOs not achieving meaningful AI returns (PwC), 1% AI-mature (Deloitte), 13%
on track (McKinsey).

### 10. Strategic roadmap

Timing is set by forces beyond any participant: EU AI Act obligations phasing in (governance and
transparency first; many high-risk obligations December 2027 / August 2028 under the AI Omnibus
agreement; fines to €35M or 7% of global turnover); over 1,100 AI bills across 45 US states in 2025;
McKinsey's observation that sovereign cloud and AI migrations take three to four years because of
organisational, not technical, work. Three phases: **Phase 1 (now–6 months)** — Hub deployment
hardened, Nebi packaging standard defined, **Frame protocol published**, first Ops/Cogs/Frames/Guards
built, Desktop/Web Application released; **Phase 2 (6–18 months)** — public marketplace live, 50+ Ops
and 100+ Frames, application GA, first vertical ecosystems (health, energy, legal), initial
open-source Guard libraries; **Phase 3 (18–36 months)** — 1,000+ deployed Hubs, 500+ Ops and 2,000+
Frames, consultancies/communities/experts publishing Frames and Guards, Applied AI Society
credentialing, international Hub networks.

### 11. Conclusion

The Intelligence Economy is the next stage of enterprise computing: IT becomes Intelligence
Infrastructure; AI capability is owned, controlled, deployed, exchanged and governed as core
operational infrastructure, kept intimate with the organisation's most important data because the
organisation owns both; and organisational context is itself a first-class artifact. Nebari
anchors the open infrastructure; Hubs are the organisational loci; Frames the portable context;
Cogs the governed workers; Ops the installable units of work protected by Guards, Gates and Tracks;
Nebi the distribution mechanism; products around the Hub the way everyday knowledge workers reach
it. Accountable AI needs validation as much as context and automation. The abstractions are offered
in the spirit of NumPy, SciPy and Anaconda — shared, so the value accrues broadly. The paper's own
one-sentence framing: a distributed AI economy is "the Linux + App Store for accountable enterprise
AI".

## Where this meets PyForge — observations, not decisions

The paper's vocabulary has a near-neighbour for almost every PyForge surface. The map is for the
Spec to test; each "gap" is a candidate, not a commitment.

| Whitepaper | Nearest thing here today | Gap the paper would name |
|---|---|---|
| Intelligence Hub | The Foundry estate — `src/platform/`, the eight stations, [`pyforge-unifying-strategy.md`](pyforge-unifying-strategy.md); air-gap by design ([`enterprise-airgap.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/enterprise-airgap.md>)), OCP profile ([`local-ocp-hybrid-environment.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/local-ocp-hybrid-environment.md>)) | Nothing installable *into* the Hub as a Frame/Cog/Op/Guard object; the Hub is code, not a runtime for artifacts |
| Nebi | pixi + conda-forge + this recipe factory + the SelfExplainML channel + the bmad-suite metapackage — the very lineage the paper cites (pixi on conda) | No package format for Frames/Cogs/Ops/Guards; whether Nebi/Nebari are packaged anywhere we can consume is unverified |
| Frames | `CLAUDE.md`, the verified `AGENTS.md` block, `docs/dreams/`, Specs and memlogs, `.claude/memory/` team memory (Scribe), each skill's `SKILL.md`, `docs/governance/` | Inheritance (repo → station → story) is real but informal; no open protocol, no field-level sharing, no feedback channel to an accountable owner beyond git review |
| Cogs | Station skills and personas (`bmad-agent-*`), `conda-forge-expert`, the harness = Claude Code / bmad-loop; the bmad-suite conda packages are the closest "installable unit with declared tools" | Not versioned as a worker with declared permissions and governance parameters; harness choice is not hidden behind a Cog boundary |
| Ops | bmad-loop runs, `marshal factory spin`, the CFE lifecycle loop, pixi tasks, the legacy workflow specs (`feedstock-platform-expansion`, `feedstock-failure-remediation`) | No Op manifest; no *declared* validation strategy per run — the checks exist but are implicit in policy TOML and detectors |
| Guards | ~30 `*-check` detectors, Warden (sole PR verdict), pyforge-doctor sources (advisory), `bmad-review` lenses, [`bmad-eval-quality.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/bmad-eval-quality.md>) (measuring the reviewer) | Categories present: algorithmic, consensus (parallel adversarial review), expert (operator gates), regression/drift (`bmad-drift-check`, spec-surface). Thin or absent: source-grounding of LLM output, outcome Guards |
| Gates | bmad-loop `gate_mode`, `bmad-loop-resolve` escalation, the landing rules of [`pr-lifecycle.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/pr-lifecycle.md>), the operator-confirmation policies in `AGENTS.md` | Autonomy is a repo-wide setting, not granted per engagement — the same observation [`risk-tiered-review-depth.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/risk-tiered-review-depth.md>) makes |
| Tracks | `sprint-status-ledger.yaml`, [`landing-evidence-grammar.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/landing-evidence-grammar.md>), [`durable-runs.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/durable-runs.md>), the deferred-work ledger, run `state.json`, memlogs | No single structured evidence record per run with an explicit retention policy; evidence is spread across several files with different shapes |
| Organizational Memory | Scribe's GraphStore + `.claude/memory/` + per-user auto-memory + `_bmad-output/` | We sit at the paper's simplest tier (a versioned directory); no semantic retrieval over runs, no "ability to forget" policy |
| Desktop/Web Application | The `django-*` station portals, the factory console, the artifact console, Atlas's Vizro board ([`secure-live-dashboards.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/secure-live-dashboards.md>)) | No Frame composition UI, no in-workflow Gate prompts, no Track view for non-admins |
| Marketplace | conda-forge itself, plus the SelfExplainML channel ([`bmad-suite-channel-product.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/bmad-suite-channel-product.md>)) | Exchanges packages, not Frames/Guards with provenance attached |
| Intelligent Ops Factory | The "Dream to Code" pipeline — this repo *is* an ops factory for packaging and station software | The paper's factory produces an organisation's SOPs as installable Ops; ours produces code and recipes |

One honest tension the Spec must carry: the paper lists Claude Code among the rented black boxes,
and this factory runs on it. In the paper's own terms PyForge rents the model and the harness while
owning the context, the workflows, the checks and the evidence — which is exactly the split the
paper says matters most, but it should be stated, not assumed.

## What it might look like when real — candidate shapes for the Spec, none chosen

1. **Vocabulary alignment only.** A mapping from the Charter's Lexicon and the station roster to
   Frames/Cogs/Ops/Guards/Gates/Tracks, recorded once in [`pyforge-charter.md`](pyforge-charter.md)
   or the Unifying Strategy — the cheapest possible realisation; no code.
2. **Frames as first-class.** Once the Frame protocol is published (a Phase 1 milestone in the paper,
   not yet observed when seeded; **published 2026-08-18 as Frame Spec v0.2.0** — RB-1 below),
   publish the repo's own context — the `AGENTS.md` block, station personas,
   the recipe-authoring conventions — as Frame-shaped artifacts with named owners; a Community
   Frame for local-recipes would be the paper's use case 3 applied to ourselves.
   *(RB-3, 2026-09-09: v0.2 conformance is the four frontmatter fields and nothing else — body
   free-form, no section taxonomy, `inherits` resolution recommended not required (frame-spec
   PR #25, merged 2026-09-07). The spec repository ships `tools/frame-reader/SKILL.md` and
   `tools/frame-authoring-assistant/SKILL.md` — PyForge's own skill shape — so this shape is one
   Frame per station inheriting a Company Frame derived from the `AGENTS.md` verified block, a
   reader skill, and git as the store. No registry required.)*
3. **A declared validation strategy per run.** A bmad-loop run or `marshal factory spin` declares its
   Guards by stage, its Gates as threshold rules and its Track contents/retention; the several
   evidence files converge on one structured Track. Landing-evidence grammar and durable-runs are
   the precedents.
4. **Guards as a library.** Expose detectors, Warden axes and review lenses as reusable Guards with a
   declared category (the paper's seven), so a Spec can say which categories it lacks.
   *(RB-3, 2026-09-09: `nebari-dev/provenance-collector-pack` — in-cluster image digest,
   signature, SLSA and SBOM attestation checks, alpha — is a candidate Warden **plugin source**
   under Unifying CAP-18, never a second verdict; it overlaps steward 43.4 "deploy by digest".)*
5. **Package the Nebari/Nebi lineage where missing.** A Mason/CFE lane: verify with `lookup_feedstock`
   and `pypi_intelligence` whether `nebari`, `nebari-infrastructure-core` and `nebi` exist on
   conda-forge or PyPI, and build local recipes if not — a green local build ends the task, no
   external PR without an ask. *(RB-2, 2026-09-06: `nebari` and `nebi` are already on
   conda-forge; only `nebari-infrastructure-core` is missing — the lane narrows to that Go CLI,
   plus the `frames` registry client if wanted.)*
   *(2026-09-09: the local-build half is **already done** — `recipes/nebari-infrastructure-core`
   0.14.0 (`b1f455b029`, with an ARM build fix `60b1bc475f`) and `recipes/nebari-frames` 0.1.7
   (`dd7c4e7eb7`) landed on 2026-09-07, two days before this Dream recorded the lane. What
   remains of shape 5 is only whether either goes to conda-forge, which needs an explicit ask.)*
6. **Foundry Platform as a Nebari Software Pack; NIC as a steward deployment profile.** *(candidate
   added 2026-09-09 from RB-3; not chosen.)* The Foundry Helm chart gains one optional
   `nebariapp.yaml` template — `auth.enforceAtGateway: false`, so `django-allauth` keeps OIDC and
   the nebari-operator only provisions the Keycloak client and its Secret; `routing.publicRoutes`
   for `/ht/` and `/api/health`; a `deviceFlowClient` for the `pyforge` CLI; a Launchpad card — and
   steward gains a NIC profile beside the OCP profile, using NIC's **local kind provider** for an
   attended bring-up of the same class as 12-7 on CRC. PostgreSQL and Redis stay in-chart; NIC's
   Keycloak / Envoy Gateway / cert-manager / ArgoCD play the role the OCP router and OAuth play
   today, so the infra-kinds lock is untouched. Layer 1 *beneath* the Foundry, never the Foundry
   replaced.
7. **Station environments published through Nebi to OCI.** *(candidate added 2026-09-09 from RB-3;
   not chosen.)* `nebi push` of the station pixi workspaces to `quay.io` or the internal registry as
   versioned, rollback-able environment artifacts — the enterprise-mirror / air-gap story on the
   Nebi that exists today (environment management), not a pixi replacement. Nebi's roadmap SBOM and
   compliance checks overlap Warden: watch, do not adopt.

*Addendum 2026-10-31 — shape 6's NIC-profile half was chosen, amended: NKP is hosted as a platform
beside the Foundry, with the data-science pack as its first Capability; the Foundry-as-a-pack half
stays unchosen. The four rulings are in § 2026-10-31 — Nebari hosted. The list above is the
2026-09-09 text, kept verbatim.*

## How alignment with the Unifying Strategy would proceed — candidate, not a decision (2026-09-09)

Recorded after the operator asked what it would take for the evergreen
[`pyforge-unifying-strategy.md`](pyforge-unifying-strategy.md) to be aligned to this Dream and to
adopt its stack. This is the assessment as given; every line below is a candidate that the Spec
turns into a decision or a non-goal. **Nothing here is chosen.**

**Three readings of "align", which lead to materially different work:**

| Reading | Realises | Cost |
|---|---|---|
| Vocabulary | Shape 1 — the Charter Lexicon speaks Hub / Frame / Cog / Op / Guard / Gate / Track | A recorded Charter amendment; no code |
| Artifact model on the existing stack | Shapes 2, 3, 4 — Frames, a declared validation strategy per run, Guards with categories, one Track per run — on Django + PostgreSQL + Redis + Kubernetes + pixi | Skill, detector and marshal-policy work; Track store foundry-side |
| Layer 1 as a profile as well | Shapes 5, 6, 7 — NIC and `frames` recipes, Foundry as a Software Pack, Nebi push to OCI | A steward deploy profile; attended bring-up; Go recipes |

**What "adopt the stack" can honestly mean today,** by the paper's own honesty table and RB-1..3:
adopt Frame Spec v0.3 as the context format now (the working draft, openteams-ai/frame-spec#28 --
landed by Stories 53.5/53.6; v0.2 was the state when this Dream was written); consume `nebi` and `nebari` from conda-forge as
they are; treat NIC as Layer 1 *beneath* the Foundry, a profile beside OCP; design PyForge's own Op
manifest in the paper's example shape (Frames, Cogs, Guards by stage, Gates as threshold rules,
Track `retain_for` + `include`) so it can be Nebi-packaged once Nebi defines that — no public Op
manifest schema exists. The Foundry *is* the Hub's Layer 2 plus its accountability plane. A sharper
Why than vocabulary: the field guide's six falsifiable indicators — an open Frame spec with
implementations not controlled by OpenTeams; Hubs run by organisations with no OpenTeams
relationship; community Guard libraries with real usage; products around the Hub built by third
parties — are ones PyForge could be independent evidence for.

**Standing rulings the "adopt" reading meets, and the candidate resolution for each:**

| Ruling | Collision | Resolution |
|---|---|---|
| Infra-kinds lock (PostgreSQL + Redis + Kubernetes; DuckDB a library) | `nebari-frames` runs on single-writer SQLite; Collab Hub on fs / S3 / Postgres | Git is the Frame store (the paper's simplest tier, and the guide's own advice); `frames` CLI as validator only; a registry, if ever, is Collab Hub on Postgres. NIC foundation services sit where OCP's router and OAuth sit |
| One PR verdict (Warden) | "Guard" language | Guards are detectors and Warden hook-spec plugins with a declared category; Gates are the verdict plus operator confirmation; nothing mints a second verdict |
| Autonomy is a repo-wide setting (`gate_mode`) | Autonomy granted per engagement | The Op manifest per run is where `gate_mode` becomes per-engagement; converges with [`risk-tiered-review-depth.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/risk-tiered-review-depth.md>) |
| Rented harness (Claude Code on the paper's list) | Cog hides harness choice | The Portability contract in `AGENTS.md` is the Cog boundary; state the split: model and harness rented, context / workflows / checks / evidence owned |
| Air-gap parity | NIC downloads OpenTofu at runtime | Pin conda-forge `opentofu` through `NIC_TOFU_PATH` |
| "No `CAP-20` in the evergreen Spec" (a Never) | New capabilities | They live on `spec-intelligence-hub` with `extends: spec-pyforge-unifying-strategy` under a fourth prefix, `hub:`, beside bare, `pap:` and `fnd:` |
| Living Unifying Dream ≤ 400 lines; historical names stay | Retitling or growing that Dream | Do not retitle; a Grounding bullet and a cross-reference point here; this Dream stays the sibling that carries the whitepaper |

**Candidate sequence,** following the cutover precedent of 2026-09-04 (a Dream section → a derived
Spec that extends the Unifying Strategy → a spine → one steward epic held `blocked` until the
operator iterates):

- **A. Decide and record.** The operator's reading, and the answers to § *Open questions*, land as
  memlog decisions on `spec-intelligence-hub`, then Realization-log entries in both Dreams and a
  Grounding bullet in the Unifying Strategy. Owner stays steward.
- **B. Contract before repo.** `bmad-spec` update → `ready` under the `hub:` prefix;
  `bmad-correct-course` on the Unifying Strategy for a dated Constraints block;
  `bmad-architecture` → a `hub:AD-n` spine; `bmad-create-epics-and-stories` → the next free steward
  epic (45–47 are taken as of 2026-09-09), every story `blocked`; de-register the Spec from doctor's
  `DEFERRED_SPECS`.
- **C. Realise cheapest first, and mind the cutover.** Dreams and memlogs are the only unconditional
  move into `python-foundry`; every rendered artifact is re-derived there. So A and B land now, the
  no-code and doc-only pieces land now, and runtime code waits for the cutover flag so it is built
  once in foundry rather than moved:
  1. Lexicon mapping as a recorded Charter amendment — now.
  2. Eight station Frames inheriting a Company Frame derived from the `AGENTS.md` block, a
     frame-reader skill, an in-repo preflight — now; git as the store, no registry. *(As built:
     six required fields — type, identifier, name, description, visibility, maintainer — and
     NOT a detector; it never joins `detectors`/`detectors-ci`, because Warden stays the sole
     PR verdict. See docs/foundry/frames/README.md.)*
  3. A Guard catalogue as a doctor source deriving the seven categories from a declared attribute on
     each detector, Warden axis and review lens — now; it will show source-grounding and outcome
     Guards missing.
  4. One structured Track per bmad-loop run with stated retention, and a validation block in the
     marshal policy that is the Op manifest — foundry-side.
  5. Mason lane: NIC and the `frames` CLI as Go recipes — **landed 2026-09-07**, ahead of this
     plan; only a conda-forge submission remains, and that needs an ask.
  6. The `nebariapp.yaml` template in the Foundry chart and the NIC kind profile — foundry-side,
     attended like 12-7.
  7. `nebi push` of station workspaces to OCI — foundry-side, after the cutover flag.

**What this would not do:** retitle the Unifying Strategy; mint `CAP-20` on the evergreen Spec;
deploy `nebari-frames` in-cluster as a fourth kind; replace pixi with Nebi; target Nebari classic
(sunsetting); build a marketplace or Desktop/Web Application (Collab Hub is that backend, and stays
a non-goal); vendor the Frame Spec text (no LICENSE); open any external PR.

## What is real

Nothing in the repo yet beyond the whitepaper, this seed and — since 2026-09-05 (evening) — a
`draft` Spec at `spec-intelligence-hub` under pyforge-steward that is the chain link, not the
contract (its five CAPs are the candidate shapes below, none chosen). By the paper's own status table, Cogs
and Ops as installable objects and the Op manifest are "in active development", the Frame protocol
is a milestone not yet published (Revision 9's view; **it shipped 2026-08-18 as Frame Spec
v0.2.0** — RB-1), and the accountability-plane runtime and the marketplace are
"thesis". Dream-first applies: `bmad-spec` under `pyforge-steward` produces the contract, and the
contract chooses among the candidates above before any code.

## Constraints

- **Dream-first.** No code from this file; the Spec decides scope.
- **The whitepaper is the source of record.** This distillation must not drift into claims the paper
  does not make; re-verify any statistic or vendor fact at intake (the paper itself marks entries it
  could not re-verify), and re-fetch by URL + hash before citing a later revision.
- **Copyright.** Distilled in our words with short attributed quotations; the PDF is not tracked and
  is not to be committed.
- **Foundry invariants stand.** `src/platform/` never imports `pyforge.*`; the infra-kinds lock and
  AD-1 (re-affirmed 2026-09-05) are untouched by anything here — the paper's Organizational Memory
  menu is *its* menu, not a licence to add stores to the platform.
- **One PR verdict.** Warden stays the sole gate; doctor findings stay advisory; "Guard" language must
  not mint a second verdict.
- **No implied platform adoption.** Naming Nebari/Nebi here does not adopt them; the Unifying Strategy
  owns the platform shape.
- **No new `docs/specs/` file; no external PRs; no outward dispatch without operator confirmation.**

*Addendum 2026-10-31 — the "No implied platform adoption" ruling above carries a dated exception: the
operator adopted NKP as a hosted platform beside the Foundry, under the four rulings in
§ 2026-10-31 — Nebari hosted. The Foundry's own shape is unchanged and the Unifying Strategy still
owns it. The table and list above are the 2026-09-09 text, kept verbatim.*

## Non-goals

- Building a marketplace or a Desktop/Web Application.
- Replacing the Foundry with a Nebari deployment, or `conda-forge-expert` with anything.
- Endorsing or marketing OpenTeams; this is an architecture-and-vocabulary seed.
- Reproducing the whitepaper — this file summarises it; readers who need the text go to the source.

*Addendum 2026-10-31 — "Replacing the Foundry with a Nebari deployment" still holds: NKP runs beside
the Foundry, not instead of it (§ 2026-10-31 — Nebari hosted).*

## Open questions for the Spec

- **Owner.** Seeded under `steward` because the Hub is the estate and Steward already owns the
  Unifying Strategy, eval-quality and the channel product. Marshal (Ops, Gates) and Scribe (Frames,
  memory) are the plausible alternatives; owning is becoming at the planning tier, but the planning home is not the package name.
- Is the **Frame protocol** published yet, and where? **Answered 2026-09-06 (RB-1): yes** — Frame
  Spec v0.2.0, released 2026-08-18 at `openteams-ai/frame-spec` (single-file Markdown + YAML
  frontmatter; registries, identity and provenance out of scope; no git tag, no LICENSE file);
  reference registry `nebari-dev/nebari-frames` v0.1.7, beta. The gate on shape 2 is lifted.
- Are **Nebari, `nebari-infrastructure-core`, Nebi** on conda-forge or PyPI, and under what licence?
  **Answered 2026-09-06 (RB-2):** `nebari` yes (2025.10.1, BSD-3-Clause, PyPI-stable parity),
  `nebi` yes and current (0.15, Apache-2.0, four subdirs), `nebari-infrastructure-core` no on
  both (Go, Apache-2.0, GitHub binaries + Homebrew). rxm7706 maintains neither feedstock.
- Which of the **seven Guard categories** does the repo lack entirely, and is source-grounding of LLM
  output the first to add?
- Does a **bmad-loop run** already emit enough to constitute a Track, and what retention would the
  operator want?
- Do we want the repo's **own context published as Frames** (a Community Frame for local-recipes)?
- **Which reading of "align the Unifying Strategy to this Dream"** — vocabulary only, the artifact
  model on the existing stack, or Layer 1 as a NIC profile as well (§ *How alignment … would
  proceed*)? Each is a memlog decision; candidate shapes 6 and 7 exist only under the third.
- Is a **`NebariApp` template** in the Foundry chart wanted while the chart's own ingress and the
  OCP route stay the primary routes — and is the NIC kind profile a steward attended bring-up in
  `local-recipes`, or foundry-side only?
- Is **`nebi push`** of the station workspaces to OCI wanted before the cutover, or only foundry-side?

## Research backlog (pre-Spec)

Two research items queued 2026-09-05 at the operator's request. They are prerequisites for the
Spec, not stories; each closes by appending its finding here (dated, with the evidence) and by
updating the open question it answers. **Both ran on 2026-09-06; findings are recorded inline.** A
third, RB-3, was queued and run on 2026-09-09 when the operator asked what aligning the Unifying
Strategy to this Dream would take.

- **RB-1 — Has the Frame protocol been published?** The paper lists "Frame protocol published" as a
  Phase 1 (now–6 months) milestone and calls the protocol the standard that makes Frame exchange
  possible. Verify: search nebari.dev, the `nebari-dev` GitHub organisation (`gh api
  /orgs/nebari-dev/repos`, `gh search repos --owner nebari-dev frame`), ownyourintelligence.ai and
  OpenTeams' public repositories for a specification, schema or reference implementation. Record the
  URL, version, licence and the file/folder structure it prescribes — or record "not published as of
  <date>". Gates candidate shape 2 (Frames as first-class): nothing Frame-shaped is specified before
  an open specification exists.

  **RB-1 finding — 2026-09-06: published.** Frame Spec **v0.2.0** is public at
  <https://github.com/openteams-ai/frame-spec> (repository created 2026-05-18, made public by
  PR #23 "cleanup/public-release" on 2026-08-19; `CHANGELOG.md` dates the release **2026-08-18**;
  the frozen normative text is `spec/v0.2.md`, 297 lines; `spec/frame-spec.md` is the working
  draft). What it prescribes: a **single Markdown file with YAML frontmatter**; required fields
  `type` (`frame` or `frame [0.2]`), `name`, `description`, `visibility`; recommended `version`,
  `scope`, `maintainer`, `inherits`; the body is ordinary Markdown loaded as system context;
  inheritance is explicit via `inherits`, child over parents, parents read in order, transitive
  resolution optional. Deliberately **not** defined in v0.2: package manifests, canonical
  identity, provenance, review workflows, registries, runtime management; the directory form
  (`frame.md` + assets) is deferred. In-repo tooling: `tools/validate_frames.py` (a v0.2 field
  preflight, also run as a GitHub Action), `tools/frame-builder.html`, two authoring prompts, and
  `examples/` (minimal, complete, meeting-notes inheritance, and a future-facing
  `nebi-frame-package/` with `frame/package.yaml`). Caveats: the README's `releases/tag/v0.2.0`
  link returns 404 — **no git tag or release object exists**, the release is the changelog entry
  plus the frozen file — and the repository has **no LICENSE file** (GitHub reports none), so the
  spec text's reuse terms are unstated. Reference implementation:
  <https://github.com/nebari-dev/nebari-frames> (Go, Apache-2.0, **v0.1.7** on 2026-08-19,
  self-declared *beta*: backend + `frames` CLI + web app + MCP endpoint; Helm chart
  `oci://quay.io/nebari/charts/nebari-frames`; release binaries for linux / darwin / windows on
  amd64 + arm64 and a `frames.rb` formula in `nebari-dev/homebrew-tap`; successor of `skillsctl`).
  It stores Frames in a richer ten-slot YAML schema (terminology, rules, skills, prompts,
  tool_specs, goals, style, norms, architecture, business_process) with `extends` inheritance and
  RBAC, and round-trips a conformant `.frame.md` (`type: frame [0.2]`, one `##` section per slot)
  that passes the spec's validator; `visibility` there is declared intent, not access control.
  Ecosystem status per the spec's own `docs/ecosystem.md`: **no Cog spec exists**; Ops were
  renamed from "Progs"; Collab (openteams.com/collab) is the desktop client, its hub (formerly
  "Nexus") private-invitation only; **Nebi does not define or ship Frame support**
  (`docs/nebi-integration.md` is exploratory). The ownyourintelligence.ai field guide (July 2026,
  Revision 7) that reported "no published specification" predates the release. The whitepaper's
  source repository is <https://github.com/openteams-ai/inthub-whitepaper> (tag `v9` = Revision 9,
  2026-08-17). **Effect:** the gate on candidate shape 2 is lifted; what remains is the operator's
  choice.
- **RB-2 — Are Nebari, `nebari-infrastructure-core` and Nebi on conda-forge (and PyPI)?** Verify each
  name — plus the hyphen/underscore, `-py` and `-python` spellings the PyPI→conda mapping rule
  requires — with `lookup_feedstock`, `get_conda_name` and `pypi_intelligence` from the conda-forge
  MCP server, and cross-check the `nebari-dev` GitHub organisation for the source repositories.
  Record feedstock / PyPI name, latest version, licence, maintainers and whether rxm7706 can modify
  the feedstock. Gates candidate shape 5 (package the lineage where missing); this is a Mason /
  `conda-forge-expert` lane — a green local build ends the task, and no external PR is opened
  without an ask.

  **RB-2 finding — 2026-09-06: two of the three are already on conda-forge.** Checked against live
  `channeldata.json`, `lookup_feedstock` and PyPI's JSON API, four spellings each (bare,
  hyphen↔underscore, `-py`, `-python`) plus the `python-` prefix:
  - **`nebari`** — conda-forge **yes**: `conda-forge/nebari-feedstock` (v0 `meta.yaml`,
    `noarch: python`, `__unix`-only run), **2025.10.1**, BSD-3-Clause, maintainers marcelovilla /
    dcmcand / viniciusdc — **rxm7706 is not a maintainer**; last pushed 2026-04-22, no open PRs.
    PyPI **yes**: latest stable **2025.10.1** (2025-11-04); `2026.3.1rc1` / `rc2` are pre-releases
    and the GitHub release `2026.3.1` (2026-07-17) was **never uploaded to PyPI**, so the feedstock
    sits at PyPI-stable parity, not GitHub parity. nebari.dev now labels this "Nebari classic
    (sunsetting)"; the successor is "Nebari core" (NIC, early access). `nebari-dask` 2025.6.1 is a
    sibling noarch package.
  - **`nebari-infrastructure-core`** (NIC) — conda-forge **no** (all spellings; no feedstock),
    PyPI **no** (404). Go CLI, Apache-2.0, **v0.14.0** (2026-08-25); distributed as GitHub-release
    tarballs for linux / darwin (x86_64 + arm64) and windows (x86_64 + arm64) with a source
    tarball, per-asset SBOMs and sigstore-signed checksums, plus a `nic` Homebrew cask. It downloads
    and manages its own OpenTofu binary at runtime (`NIC_TOFU_PATH` or `tofu` on PATH overrides;
    conda-forge ships `opentofu` 1.12.6). A conda recipe would be a Go source build with
    `go-licenses` — the shape `nebi-feedstock` already uses.
  - **`nebi`** — conda-forge **yes and current**: `conda-forge/nebi-feedstock` (v1 `recipe.yaml`,
    multi-output `nebi-cli` / `nebi-desktop` / `nebi`), **0.15** = upstream v0.15 (2026-08-27),
    Apache-2.0, linux-64 / osx-64 / osx-arm64 / win-64, Go + nodejs build, maintainers viniciusdc /
    Adam-D-Lewis / aktech / pmeier — **rxm7706 is not a maintainer**. PyPI **no** (Go; never
    published there). `nb-nebi-kernels` (a Jupyter KernelSpecManager for nebi workspaces) is not
    packaged anywhere.
  - Also absent from conda-forge: the `frames` registry client (`nebari-frames`) and `skillsctl`.
  Tool notes: `get_conda_name` returned the identity name for all three via the metadata API —
  a fall-through, not evidence of existence; `pypi_intelligence` is a ranked-candidate listing
  with no per-name filter, so it does not apply to a named lookup. **Effect:** candidate shape 5
  narrows to one Go CLI (NIC), plus the `frames` client if the operator wants the registry
  consumable from pixi; no external PR is implied — a green local build ends that lane.
- **RB-3 — What does the field guide add, and what in the Nebari stack is actually ready?** Queued
  and run 2026-09-09 at the operator's request. Sources: every page of ownyourintelligence.ai (by
  sitemap), the whitepaper PDF re-fetched and hash-compared, `openteams-ai/frame-spec` at HEAD, and
  all 76 public `nebari-dev` repositories via the GitHub API, reading each `pack-metadata.yaml`
  where one exists. Gates the candidate approach above and shapes 6–7.

  **RB-3 finding — 2026-09-09.**
  - *The site is a reading, not a source.* Its status audit (2026-08-18) predates the Frame Spec by
    one day and still says "no published specification"; this Dream is ahead of it. It adds a
    glossary, a 15-question FAQ (FAQ 14: a small firm's first step is a Company Frame in "an
    afternoon and a strong opinion about how the company talks"; FAQ 12: MCP is complementary
    Cog-layer plumbing; FAQ 7: "the recursion … terminates in humans at Gates"), the advice to start
    Organizational Memory as versioned Frame files in git, and six falsifiable indicators: (1) the
    Frame protocol as a genuinely open specification with implementations not controlled by
    OpenTeams; (2) Hubs deployed by organisations with no OpenTeams relationship; (3) marketplace
    liquidity from third-party Ops and Frames; (4) community Guard libraries with real usage; (5) one
    vertical where Frame-based context exchange is normal practice; (6) products around the Hub
    built by parties other than the steward. The PDF is byte-identical to the hash under § Source.
  - *The Frame Spec got simpler.* PR #25 "Make the spec's minimalism unmistakable" (merged
    2026-09-07): conformance = the four required frontmatter fields, nothing else; the body is
    free-form with no section taxonomy (a reader had generated ten dutiful sections from
    `docs/overview.md` and concluded the spec was too heavy); resolving `inherits` is recommended,
    not required; new `examples/code-review-norms/` (four fields, no headings, all value in the
    body). The repo ships `tools/frame-reader/SKILL.md`, `tools/frame-authoring-assistant/SKILL.md`,
    `tools/validate_frames.py` (7 tests, 18/18 examples), and `USING-FRAMES.md`. Still no LICENSE
    file and no git tag; `spec/v0.2.md` and the working draft are identical.
  - *What is ready, derived from `pack-metadata.yaml`* (19 packs declare a level; 14 are tracked by
    the dashboard):

    | Level | Packs |
    |---|---|
    | beta | data-science, nebi-pack, lgtm, skillsctl, rayserve, llm-serving, superset, nebari-frames, collab-hub |
    | alpha | chat, mlflow, provenance-collector, langfuse, harbor |
    | experimental | pi-coding-agent, apps, nebari-catalog, dask-gateway, unity-catalog |

    The ladder (`release-readiness-checklist.md`): experimental → alpha ("installs and runs the happy
    path on a current NIC dev cluster") → beta ("customer pilots with engineering support; values may
    change") → GA (`v1.0.0`+, EffVer tags). No pack is GA.
  - *NIC* (`nebari-infrastructure-core` v0.14.0, Go 1.26+, Apache-2.0) is "an opinionated Kubernetes
    distribution": OpenTofu provisions the cluster, ArgoCD installs Keycloak + Envoy Gateway +
    cert-manager + an OpenTelemetry Collector, and the nebari-operator reconciles `NebariApp`
    resources into HTTPRoute + TLS + OIDC. Providers: AWS EKS, GCP GKE, Azure AKS, Hetzner k3s,
    **local kind** (`examples/local-config.yaml`, Docker required) and `existing` (k3d / k3s /
    minikube / managed, no provisioning). Its README: "under heavy development and very unstable …
    not yet suitable for production". Every deployment gets a Launchpad landing page.
  - *`NebariApp` CRD* (`reconcilers.nebari.dev/v1`; the template tracks operator
    `v0.1.0-alpha.19`): `auth.enforceAtGateway: false` makes the operator provision the Keycloak
    client and a `<name>-oidc-client` Secret (`client-id`, `client-secret`, `issuer-url`) while "the
    app handles OAuth natively" — the Foundry's `django-allauth` path; `deviceFlowClient` provisions a
    public client for RFC 8628 CLIs; `routing.publicRoutes` bypass auth (probes); `landingPage` adds
    the Launchpad card; `gateway: public | internal`. A pack may be Helm, Kustomize or plain YAML;
    template example 5 wraps an existing chart.
  - *Nebi* is alpha ("not recommended for production"): server + CLI + desktop; pixi workspaces
    pushed, pulled, diffed and rolled back by tag, published to any OCI registry, under RBAC + OIDC.
    `nebi-pack` (beta) runs it on **PostgreSQL + Keycloak** — not a fourth infra kind.
    `nebari-environments` publishes community pixi environments as OCI artifacts through it. Roadmap
    on nebari.dev: SBoM generation and compliance checking. Still no Frame / Cog / Op / Guard
    packaging.
  - *`nebari-frames`* (beta, v0.1.7): Go backend + `frames` CLI (Homebrew tap) + web app + `/mcp`
    (`create_frame` / `update_frame` tools since 2026-08-21); the chart wants a NIC cluster but the
    binary runs standalone with self-managed OIDC (`OIDC_ISSUER_URL`, `OIDC_CLIENT_ID`,
    `OIDC_DEVICE_CLIENT_ID`); SQLite single-writer, `replicaCount: 1`; one organisation in the MVP;
    Frames consumable by any MCP client "or by Claude Code through file install"; its demo note:
    MCP/Claude needs manual Keycloak realm configuration (dynamic client registration).
  - *`collab-hub-pack`* (beta, v0.1.0, pushed 2026-09-09) is the Desktop/Web Application backend
    ("Collab"): FastAPI; a Frames store (filesystem, S3 or Postgres); Slack / Gmail / Calendar / Drive
    connectors; a Keycloak user directory; scheduled tasks; an MCP server; client "Apollo desktop".
    Confirms the Desktop/Web Application non-goal — it exists upstream.
  - *Guard-shaped and kin:* `provenance-collector-pack` (alpha, BSD-3-Clause) — a CronJob that
    discovers running images and Helm releases, resolves digests, verifies signatures, checks SLSA
    provenance and SBOM attestations, and emits a JSON report with a dashboard and Grafana views.
    `skillsctl` (beta) — a Claude Code skill registry (CLI + backend), predecessor of nebari-frames;
    kin to SKF, not an adoption. `chat-pack` (alpha) — React + a Ravnar AG-UI agent server with
    pydantic-ai tools. `nebari-catalog-pack` (experimental) — "a pack that installs packs" from an OCI
    registry into the GitOps repo: the marketplace in miniature.
  - *Op manifest:* no schema exists anywhere public. The guide's `/guide/guards-gates-tracks/` shows
    only the paper's YAML-style example (`op` → `frames`, `cogs`, `guards` by `preflight` /
    `in_flight` / `post_run`, `gates` as `if … then …` threshold rules, `track` with `retain_for` and
    `include`). PyForge's manifest is ours to define in that shape.
  - Tool notes: `gh api --paginate orgs/nebari-dev/repos`; the pack fields that matter are `level`,
    `nebariapp_integration`, `scope.standalone-supported`, `last_promoted_at`, `demo_notes`.

  **Effect:** shape 1 gains its Why (the indicators); shape 2 is cheaper than seeded (four fields, a
  reader skill, git as the store); shape 4 gains a plugin source; shape 5's local-build half was found already executed
  (both recipes landed 2026-09-07); shapes 6 and 7 are added as candidates; the Desktop/Web Application non-goal is confirmed by Collab Hub.
  Three open questions added under § *Open questions for the Spec*. Nothing chosen.

## Kinships

- [`pyforge-unifying-strategy.md`](pyforge-unifying-strategy.md) — the Foundry as the owned Hub; the
  platform shape this seed must not re-decide.
- [`pyforge-charter.md`](pyforge-charter.md) — the Guild and its Lexicon; Smiths are the nearest
  thing to Cogs, and the Lexicon is where a vocabulary alignment would land.
- [`packaging-factory.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/packaging-factory.md>), [`bmad-suite-channel-product.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/bmad-suite-channel-product.md>),
  [`bmad-suite-metapackage.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/bmad-suite-metapackage.md>) — the conda/pixi lineage the paper cites as
  Nebi's own foundation; the channel as a marketplace in miniature.
- [`bmad-eval-quality.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/bmad-eval-quality.md>), [`risk-tiered-review-depth.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/risk-tiered-review-depth.md>)
  — Guards on the reviewer and risk-proportional validation: the accountability plane already
  arriving piecemeal.
- [`landing-evidence-grammar.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/landing-evidence-grammar.md>), [`durable-runs.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/durable-runs.md>),
  [`deferred-work-visibility.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/deferred-work-visibility.md>), [`pr-lifecycle.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/pr-lifecycle.md>) —
  Tracks and Gates as we practise them today.
- [`team-memory.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/team-memory.md>) (archived into [`pyforge-scribe.md`](pyforge-scribe.md)) —
  Organizational Memory at the paper's simplest tier.
- [`agentic-sdlc-autonomy.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/agentic-sdlc-autonomy.md>) — the four views of autonomy; the paper's
  "autonomy granted per engagement" is the same axis seen from the employer's side.
- [`agent-portability.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/agent-portability.md>) (archived) — harness-agnostic Cogs echo the
  Portability contract in `AGENTS.md`.
- [`enterprise-airgap.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/enterprise-airgap.md>), [`local-ocp-hybrid-environment.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/local-ocp-hybrid-environment.md>)
  — sovereignty as we already build it.
- [`regenerable-factory.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/regenerable-factory.md>) — the Dream → Spec → code chain is our Frame
  inheritance graph and our Track of record at once.

## Realization log

- **2026-09-14 (later)** — **Frame Spec v0.3 adopted in full** (Story 53.6), on the operator ruling
  *"we move forward by adopting frame-spec v0.3 — the PR will merge, and no point starting with an
  outdated version."* 53.5 had stamped `type: frame [0.3]` while the nine Frames still carried a
  v0.2-shaped body, so the estate was conforming to neither version. Read against the normative
  profile fetched from the PR head (`spec/profile/frame-core.csv` + `spec/frame-spec.md`), four
  things changed: `identifier` became a **qualified-ref** (`pyforge/company`, `pyforge/<station>`)
  where §4.2.1 SHOULDs a URI or `publisher "/" frame-name`; `name` became the Charter's prose form
  (`PyForge Steward`), since the element profile marks `title` — which `name` aliases — MUST NOT be
  slug-constrained, and the old slug collided with the Python distribution name; `maintainer` and
  `inherits` became sequences (§6.2.1, *"A writer MUST emit a sequence"*); and the unregistered
  `owner:` collapsed into the registered repeatable `maintainer`. The keys `name`/`inherits` are
  deliberately KEPT — §6.2.1 requires those aliases of a Markdown writer, and `title`/`composition`
  belong to the YAML/JSON encodings only. The preflight was re-keyed from `name` (a label) onto
  `identifier` (the identity), and gained a `scalar-repeatable` finding so the sequence rule cannot
  rot back. Residual exposure recorded, not hidden: #28 is still open, so if its element registry
  moves before merge the nine Frames and `frames.py` are re-run from the same profile CSV.

- **2026-09-05** — Seeded from the whitepaper (Revision 9, August 2026), read in full (46 pages);
  section-complete distillation with the vocabulary map, candidate shapes and open questions above.
  No adoption decided; owner `steward` as the post. Next: `bmad-spec` under `pyforge-steward`
  (dream-chain INV-1 names the expected Spec path) to choose which shape PyForge takes up.
- **2026-09-05 (later)** — Research backlog added at the operator's request: RB-1 (is the Frame
  protocol published?) and RB-2 (are Nebari, `nebari-infrastructure-core` and Nebi on conda-forge /
  PyPI?). Neither has been run; both precede the Spec.
- **2026-09-05 (evening)** — `bmad-spec` (headless/express) seeded `spec-intelligence-hub` under
  pyforge-steward as a **`draft`**: the five candidate shapes are CAP-1..5 (none chosen), the six
  open questions incl. RB-1/RB-2 ride the Spec's `open_questions`, and `vocabulary-map.md` carries
  the table above. Registered in doctor's `DEFERRED_SPECS` so chain-completeness does not demand
  epics for unchosen shapes; dream-chain INV-1 clears. Status stays `dreamt` — README: `specified`
  needs a Spec at `ready` or beyond, and RB-1/RB-2 still precede the contract.
- **2026-09-06** — RB-1 and RB-2 run and closed above. RB-1: the Frame protocol **is** published —
  Frame Spec v0.2.0 (2026-08-18, `openteams-ai/frame-spec`; no tag, no LICENSE file) with
  `nebari-dev/nebari-frames` v0.1.7 as a beta reference registry; the field guide's "not
  published" claim predates it. RB-2: `nebari` (2025.10.1) and `nebi` (0.15, current) are on
  conda-forge; `nebari-infrastructure-core` is absent from conda-forge and PyPI (Go; GitHub
  binaries + Homebrew). The whitepaper's canonical repository (`openteams-ai/inthub-whitepaper`,
  tag `v9`) is recorded under § Source. The Spec's two research questions closed and two derived
  ones took their place (package NIC + `frames`? author the first conformant Frame now?). Status
  stays `dreamt`: the shape decision is still the operator's.
- **2026-09-09** — Operator asked how the evergreen Unifying Strategy would be aligned to this
  Dream and adopt its stack; the assessment was given in-session and now lives here so it stays
  with the seed. RB-3 run and closed (field guide, `openteams-ai/frame-spec` at HEAD, all 76
  `nebari-dev` repositories with maturity derived from `pack-metadata.yaml`, the `NebariApp` CRD).
  Candidate shapes 2 and 4 glossed; shapes 6 (Foundry as a Software Pack, NIC as a steward
  profile) and 7 (Nebi push of station workspaces to OCI) added as candidates; § *How alignment
  with the Unifying Strategy would proceed* records the three readings, the collisions with
  standing rulings and their candidate resolutions, and the A → B → C sequence with its
  now-versus-foundry split. Three open questions added. Still no adoption decided; status stays
  `dreamt`; `spec-intelligence-hub` (`draft`) re-derives from here.
- **2026-09-09 (later)** — Correction from the Unifying Strategy currency review
  (`research/currency-review-pyforge-unifying-strategy-2026-09-09.md`): the recipes shape 5 names
  had already landed on 2026-09-07 (`recipes/nebari-infrastructure-core` 0.14.0,
  `recipes/nebari-frames` 0.1.7), before this Dream recorded the lane. Shape 5, sequence item 5
  and RB-3's Effect line corrected. The same review found the kinship edge to the Unifying Strategy
  was one-way; that Dream now lists this one.
- **2026-09-09 (fleet readiness pass)** — **All nine open questions answered as one operator-approved bundle** (`_bmad-output/projects/pyforge-steward/planning-artifacts/research/fleet-readiness-decision-batch-2026-09-09.md` § 2.3 **C4**: B6–B11 plus the three questions this Dream gained earlier the same day, plus `guild-E3`). Owner stays **steward**, with `hub:CAP-3` relaying to marshal and CAP-2's Frame-store half to scribe. Verified against live code: the seven Guard categories map to five present surfaces, **Source-Grounding exists at exactly one site** (`scribe/recall.py` AD-8) and **Outcome is absent entirely** — and Outcome Guards are blocked on [`build-league-scorecard.md`](<https://github.com/rxm7706/local-recipes/blob/main/archive/docs/dreams/build-league-scorecard.md>)'s parked measure set, making the two Dreams a dependency pair. A bmad-loop run emits ~60 % of a Track across five files in a **gitignored** Tier-3 dir, missing model/adapter version, human approvals and any retention statement — so one tracked `track.json` per run is assembled, Tracks kept indefinitely and the raw payload 90 days. Frames: yes, minimally and privately (one Company Frame from the `AGENTS.md` verified block + eight station Frames that `inherits` it, git as the store; no Community Frame, no registry), authored **now**, with CAP-2's success rewritten to an **in-repo four-field preflight** rather than upstream's unlicensed `tools/validate_frames.py`. Shape 5's residue is a conda-forge submission decision only — **not now**. `NebariApp`/NIC-kind profile and `nebi push` are **foundry-side**, and any `hub:` NIC-profile story is gated on the first green `ocp-portability-smoke` run. Escalation resolved: `spec-pyforge-unifying-strategy`'s `realization-gate-home` open question depended on this Spec reaching `ready`; **`spec-intelligence-hub` flips `draft` → `ready`** in this pass, so Epic 49's re-home to `hub:CAP-*` is unblocked and pending that Spec's re-derive. This Dream's own **status stays `dreamt` in this pass and flips to `specified` when the Spec's re-derive lands `ready`** (`docs/dreams/README.md:71` — `specified` requires a Spec at `ready` or better).
- **2026-09-13** — Steward Epic 53 minted (`spec-intelligence-hub hub:CAP-1..4`) and landed all
  five stories the same pass: 53.1 (Charter carries the Hub vocabulary map + reverse cross-walk,
  guild-E3), 53.2 (Company + eight station Frames pass the in-repo four-field preflight, B9/B11),
  53.3 (one tracked `track.json` per run, B8), 53.4 (Guards library, Source-Grounding first per
  B7), 53.5 (adopted the frame-spec v0.3 working draft, Apache-2.0). CAP-5 (package the
  Nebari/Nebi lineage) intentionally stays mason lane — no story minted on this steward epic for
  it. Doctor's `DEFERRED_SPECS` entry for this Spec was removed in the same pass.
- **2026-09-14** — Found live (fleet-picture follow-up audit): the `specified`/`realized` status
  flips this Dream's own 2026-09-05/09-09 entries promised never landed in the frontmatter, and
  `spec-intelligence-hub/SPEC.md` still read `status: ready` despite Epic 53 being 5/5 done.
  Corrected directly — Dream status `dreamt` → `realized`, Spec status `ready` → `shipped` — no
  new work, no re-derive; both flips are bookkeeping only, mirroring the Epic 53 completion
  already on record above.

- **2026-09-16** — Frame draft re-grounding recorded on the station Dream
  ([[pyforge-steward]] § 2026-09-16, `spec-pyforge-steward` CAP-6) per
  Dream-append-first: #28 dropped the version token, #29 added the reference
  validator and made a conformance profile a MUST (§7). Our nine Frames pass
  upstream's validator at `4596579`; we go bare `type: frame` and publish
  PyForge's profile. This Dream stays the Frames' home until the steward fold.

## 2026-09-17 — A ticket moves once, both boards know (folded from jira-github-projects-sync)

# A ticket moves once, both boards know

## The Dream

Two boards, one truth. Whoever moves a card — a developer dragging a GitHub
Projects V2 item to "Done," a PM transitioning a Jira issue from a Cloud
dashboard — the other board reflects it without a human re-typing anything,
without a third-party SaaS bridge (Unito, Exalate) in the loop, and without
the two systems ever chasing their own tail (Jira updates GitHub updates
Jira updates GitHub...). Status, assignee, and the identity link between a
GitHub item and its Jira issue stay synchronized close to real-time, and the
sync engine is boring in exactly the way infrastructure should be: cheap to
run, idempotent, and impossible to accidentally DDoS itself with.

A full technical write-up already exists — PRD, both candidate
architectures (including a concrete normalized PostgreSQL schema for both
systems plus a control-plane bridge layer for Mode B), epics/stories, and an
acceptance checklist — captured and kept current at
`docs/intake/jira-github-projects-sync/jira-github-projects-sync-prd-and-architecture.md`
(now v1.1, after two follow-up drops of real technical detail were distilled
in place). This Dream distills the aspiration and cites that single document
as the load-bearing source; the deep technical detail (API payloads, SQL
DDL, workflow YAML shapes) lives there for `bmad-spec` (or the fuller
planning chain) to distill when this Dream moves past `dreamt`.

## What it looks like when real

- Moving a GitHub Projects V2 item's status reaches the linked Jira issue,
  and moving a Jira issue's status reaches the linked GitHub item — in each
  direction, without the human doing anything on the other side.
- The two systems never loop: an update one side makes because of a sync
  never triggers a sync back the other way. The intake document now documents
  two candidate mechanisms — Mode A's bot-identity guard clauses, and Mode
  B's time-based check (compare an item's own `updated_at` against the
  sync engine's own `last_sync_timestamp`) — either is a viable starting
  point, not a foregone conclusion.
- Re-processing the same update payload twice produces the same end state
  both times — no duplicate transitions, no double-counted history.
- An item missing its cross-system link fails loud in a log, never
  silently, and never crashes the pipeline for every other item.
- Credentials (GitHub fine-grained PAT, Jira API token) are least-privilege
  and live in secrets storage, never in a repo, never in a log line.
- Status *vocabulary* differences between the two systems ("Done" vs.
  "Closed") are translated explicitly, never assumed to match — a wrong
  exact string sent to either API fails outright.
- Whichever architecture mode ships (real-time serverless via GitHub
  Actions + Jira Automations, or scheduled batch via `dlt` + PostgreSQL, or
  a deliberate combination) is a decision the Spec/architecture phase makes
  explicitly — this Dream does not pre-commit to one over the other.

## What is real

- **The intake material is a single, current document** (v1.1) at
  `docs/intake/jira-github-projects-sync/jira-github-projects-sync-prd-and-architecture.md`
  — PRD, NFRs, both architecture modes, a concrete normalized PostgreSQL
  schema for both GitHub and Jira, a three-table control-plane bridge layer
  (entity linking, per-field sync-direction config, value translation),
  epics/stories, and an acceptance checklist. Everything from the original
  v1.0 handoff plus two follow-up technical drops, merged in place rather
  than scattered across separate files.
- No code, no GitHub Actions workflow, no Jira Automation rule, no `dlt`
  pipeline exists yet anywhere in this repo. Zero execution weight.
- **Two due-diligence findings already on record, not to re-litigate**:
  **Steampipe** (SQL over both APIs, no dedicated DB needed) was evaluated
  and rejected — its plugins are read-only, ruling it out as Mode B's
  reverse-ETL write path, though it may still be worth a look purely as a
  read-side convenience. **Octosync** (an existing open-source, Dockerized
  GitHub↔Jira sync tool — the closest off-the-shelf match to this Dream's
  own goal) was also evaluated and rejected: unmaintained ~5 years, real
  risk of incompatibility with current API authentication.
- **A known GitHub API limitation is on record**: `updateProjectV2ItemFieldValue`
  (used by both Mode A's Flow A2 and Mode B's reverse-ETL) can update the
  underlying data correctly while leaving the board UI's grouping index
  stale — a moved card can visually appear "stuck" until a manual
  drag-drop. An accepted, documented UX quirk to design around, not a bug
  in this system's own logic (verify against GitHub's issue tracker at
  implementation time whether it's since been fixed).
- **Two competing data-model shapes exist for Mode B, unreconciled on
  purpose**: the original flat single-table sketch (a direct
  `custom_status` column, simpler diff view) versus a fully normalized,
  EAV-style schema plus control plane (more general, handles arbitrary
  custom fields uniformly, needs the bridge tables to make the join
  tractable). Which one Mode B actually ships — and whether the
  control-plane's entity-bridge table *replaces* the original document's
  simpler `custom_jira_key`/`github_item_id` custom-field linking, or the
  two coexist — is an explicit open question for the architecture phase,
  not resolved by either draft existing.
- **Targets an *external* GitHub/Jira project pair** *(settled 2026-08-08; was
  open)*. The intake document is written generically ("PROJ" as a placeholder
  project key) and does not say, which left this open through the Spec draft. It is
  now decided: an external board pair, independent of this repo's own
  `sprint-status-ledger.yaml`, dashboard or story flow — and this engine never reads
  or writes any of them. This is the decision that settles the owner, below.
- **Owner: `steward`** *(settled 2026-08-08; was provisionally `marshal`)*. The
  provisional call reasoned that a sync pipeline "matches marshal's harness-owner
  and cross-system-visibility mandate," with the caveat that this only holds *if
  the sync targets this repo's own tracking*. That caveat turned out to be the
  whole question: under the Marshal/Steward seam — Marshal owns the build line,
  Steward owns the estate the line stands on — an engine syncing this repo's own
  ledger is build-line machinery, and an engine syncing two **external** boards is
  an integration service on the estate. With the scope question answered as
  *external pair*, the ownership follows mechanically rather than by argument. The
  credential-led NFRs landing on Steward's existing `keys` surface is corroboration,
  not the reason.

## Constraints

- No third-party sync SaaS (Unito, Exalate, etc.) — the intake document's own
  stated non-goal, reinforced by due diligence (Octosync, the closest
  existing off-the-shelf tool, was evaluated and rejected as unmaintained,
  not merely dismissed on principle).
- Zero-loop and idempotency are non-negotiable NFRs, not aspirational —
  whatever mode ships must demonstrate both, not just claim them.
- Credentials never committed, never logged, least-privilege scoped.
- The `updateProjectV2ItemFieldValue` grouping-index limitation must be
  designed around as a known, accepted UX quirk — not silently assumed
  away, and not mistaken for a bug in this system's own logic if it
  surfaces during implementation.

## Non-goals

- Not a request to pick Mode A vs. Mode B here — that decision belongs to
  the architecture phase, informed by real usage patterns (real-time need
  vs. audit-trail/reporting need) this Dream does not have yet.
- Not a request to pick the flat vs. normalized Mode B schema shape either
  — same reasoning, same phase.
- Not (necessarily) about this repo's own project tracking — scope
  (external project vs. this repo) is an open question, not a foregone
  conclusion.

## Realization log

- **2026-08-03** — Captured from a complete, externally-authored PRD/
  architecture write-up (v1.0) handed in whole. Preserved at
  `docs/intake/jira-github-projects-sync/`.
- **2026-08-03** — Two follow-up drops (a recap with a known GitHub API bug
  + Steampipe/Octosync evaluation, and two rounds of concrete PostgreSQL
  DDL — GitHub schema, Jira schema, then the control-plane bridge tables
  that reconcile them) were distilled and merged directly into the intake
  document in place (now v1.1), after first drafting them as a separate
  addendum and then consolidating on explicit instruction: one updated
  intake file, one updated Dream, no satellite documents. The intake file
  was also renamed off "-v1-spec.md" — this repo's Lexicon reserves capital-S
  "Spec" for the BMAD Tier-2 five-field contract, and this document is
  Tier-0 grounding material, not that — to
  "-prd-and-architecture.md", matching what the document actually is per
  its own header. Still not specified, not scoped to a target project, not
  acted on.
- **2026-08-08 (scoped and re-owned)** — During the fleet-wide re-triage that
  accompanied the Marshal planning rewrite, this Dream's two standing questions
  turned out to be one. The Spec framed target-scope (Q1) and owner-station (Q5) as
  independent; under the Marshal/Steward seam ratified the same day — Marshal owns
  the build line, Steward owns the estate it stands on — Q1 *determines* Q5, because
  syncing this repo's own ledger would be build-line machinery while syncing two
  external boards is an estate service. Operator answered Q1: **external pair**.
  Owner therefore moved `marshal` → **`steward`**, and the chain relocated from
  `pyforge-marshal` to `pyforge-steward` per INV-2 (the chain follows the owner).
  Five open questions became three. Still greenfield — nothing built, no epic in the
  Marshal rewrite, and no live board named yet.

## 2026-09-17 — Langflow integrates into a cookiecutter-django project without fighting it (folded from langflow-django-plugin)

# Langflow integrates into a cookiecutter-django project without fighting it

## The Dream

`cookiecutter-django` gives a project a robust, opinionated ecosystem —
Docker, Uvicorn, Celery, PostgreSQL — and Langflow (v1.11.2) is a
FastAPI/SQLAlchemy application with its own migration and process model.
Bolting the two together forces a choice between tight coupling (one
process, one deploy) and loose coupling (separate services talking over
HTTP) — and the right choice depends on constraints (deployment topology,
scale, how much of Langflow's own UI is wanted) that vary per project. No
single pattern is universally right, so the dream is a small, named set of
integration architectures a project can pick from deliberately, each with
its own data-ownership story, dependency footprint, and failure mode —
not a single hard-coded "the" way to wire Langflow into Django.

## What it looks like when real

Four named patterns, each usable independently:

**Pattern A — ASGI Reusable App (primary, tightly coupled).** A Django data
migration (`RunSQL`) provisions an isolated PostgreSQL schema
(`langflow_schema`) in the SAME database as the Django project
(`[cookiecutter_project_db]`: `public` owned by Django's ORM via `manage.py
migrate`, `langflow_schema` owned by Langflow's own Alembic migrations at
Uvicorn startup). Langflow's `LANGFLOW_DATABASE_URL` carries a
`search_path` option so its SQLAlchemy/Alembic layer never touches the
`public` schema — no Django ORM collision, one database, one connection
pool. A custom ASGI dispatcher (`langflow_integration/asgi.py`) sits at the
root of the routing stack and forwards `/api/v1/`, `/health`, and
`/langflow/` to the embedded FastAPI app; everything else falls through to
Django. One process, one deploy, one Uvicorn.

**Pattern B — Native Python Execution (no server, loosest coupling).**
Langflow graphs are designed once (locally, via the Langflow UI or however)
and exported as static `.json` flow files committed to the Django repo.
Django views call `langflow.load.run_flow_from_json()` directly — a plain
library call, not an HTTP round-trip — to execute a graph synchronously.
No Langflow server, no extra process, no network hop; the tradeoff is that
flows are static artifacts, not live-editable through a running UI.

**Pattern C — Web Component Integration (frontend-only, microservice).**
Langflow runs as its own container in `docker-compose.yml`, fully separate
from Django — no shared database, no shared process. Django templates load
the `<langflow-chat>` web component from a CDN and point it at the
Langflow container's own API URL, rendering a floating chat widget whose
traffic goes straight from the browser to Langflow, bypassing the Django
backend entirely.

**Pattern D — Asynchronous Celery Execution (scalable backend, decoupled
compute).** Django captures user input and immediately hands it to Celery
via Redis rather than blocking the request on LLM inference latency. A
Celery worker makes an internal HTTP call (`httpx`) to the adjacent
Langflow container, gets the result, and writes it back into Django's own
database — Django and Langflow stay separate services, but the response
still lands in Django's data model instead of only existing inside
Langflow.

Realized means: a project can name which pattern it wants, follow a
concrete recipe for it (schema/migration steps for A, the library-call
shape for B, the compose + CDN snippet for C, the task/worker wiring for
D), and get a working integration without re-deriving the tradeoffs from
scratch each time.

## Constraints

- **Pattern A** needs `search_path` isolation to be real, not aspirational
  — Langflow's migrations must never be able to reach the `public` schema,
  and Django's ORM must never be pointed at `langflow_schema`. This is the
  one pattern where getting the boundary wrong causes silent data corruption
  across two ORMs sharing one database.
- **Pattern D** trades latency for durability: the HTTP call from Celery
  worker to Langflow container is a new failure mode (timeout, connection
  refused, partial response) that pattern A/B never have, since they never
  cross a process boundary for the actual inference call.
- **Pattern C** has zero backend integration by design — anything that
  needs the LLM's output back inside Django's own data model cannot use
  Pattern C alone.
- Dependencies vary by pattern, not a single fixed set: `langflow==1.11.2`
  + `uvicorn` for A/B; `httpx` additionally for D; Celery + Redis
  additionally for D; the Langflow chat-widget CDN script additionally for
  C. A project adopting one pattern should not need to pull in the
  dependency footprint of the other three.
- Environment surface named for Pattern A: `LANGFLOW_FRONTEND_PATH`,
  `LANGFLOW_BACKEND_URL`, and a `LANGFLOW_DATABASE_URL` carrying the
  `?options=-c%20search_path=langflow_schema` suffix.

## Realization log

- **2026-08-13** — Captured as a seed from an operator-supplied architecture
  brief (background/method/architecture/dependencies for all four patterns).
  Not yet researched against this repo's own factory or any specific
  downstream project — no station claimed, no Spec derived, no pattern
  chosen. Owner deliberately left as `guild` (intake, not a terminal owner)
  pending a decision on which project or station this belongs to.
- **2026-08-14** — Owner reassigned `guild` → `steward` by operator decision (2026-08-14 dream-backlog audit): Charter §5 reserves `guild` for pyforge-charter and forbids it as a terminal owner; the whole Django/Langflow/DB-GPT family lands under one deployment-owning station. Status stays `dreamt` — the family's preconditions (monolith-vs-microservices decision, dependency-solve spike, a named subject project) are unchanged.
- **2026-08-14** — **Operator integration direction:** this dream's Pattern A (pluggable Django application: ASGI mount + schema isolation) is the PREFERRED shape — the host is a cookiecutter-django Django service with FastAPI integration based on [[django-accelerator-framework]]; infra is PostgreSQL + Redis + Kubernetes only; the same-day conda solve spike proved py3.12 co-install feasibility (py3.14 blocked solely by langflow-base's bcrypt==4.0.1 pin — everything must become 3.14-compatible). Other patterns remain fallbacks where pluggability fails.
- **2026-08-14** — **Subject project NAMED: [[python-agent-platform]]** (operator). The family's last precondition is met — the subject Dream and its family Spec (spec-python-agent-platform, pyforge-steward) consolidate all four same-day operator decisions plus the spike evidence; this dream's remaining role is the decision trail and its named pattern contracts.

## 2026-09-17 — A local OpenShift hybrid environment runs the agentic SDLC end to end — visual lifecycle, wired BMAD suite, multiplexed apps, synced tracker (folded from local-ocp-hybrid-environment)

# A local OpenShift hybrid environment runs the agentic SDLC end to end

## The Dream

The operator develops against a real, local Red Hat OpenShift cluster
(OpenShift Local under Podman Desktop) with the full agentic SDLC around it:
visual lifecycle management (Podman Desktop) bridged to infrastructure-as-code
(`oc` CLI); the complete BMAD suite wired and orchestrated; a
cookiecutter-django application co-hosted with Langflow (1.11.x) and DB-GPT
behind Traefik/ASGI multiplexing; PostgreSQL and Redis on PVCs with
schema-isolated tenants (`cookiecutter_schema`, `langflow_schema`,
`dbgpt_schema`, `github_metrics`); **Pixi** as the foundational package
manager throughout; **GitHub Projects V2** as the authoritative issue
tracker, synced locally via **dlt** into the cluster's PostgreSQL; and TEA
validating deployments. The full operator-authored technical specification
(six phases, architecture diagram, wiring plan) is filed verbatim at
`docs/intake/local-ocp-hybrid-environment/technical-spec.md` — it is this
Dream's source input and the spec pass's primary source.

## What the fleet already has (convergence map — read before scoping)

The spec's phases land on a fleet that has already built much of this; the
spec pass must reconcile "scaffold fresh" against "deploy what exists":

- **The application layer largely EXISTS as steward's platform**
  (`src/platform/`, Epics 10–13): a cookiecutter-django-derived host with
  Langflow AND DB-GPT integrated as pluggable apps (Pattern-A/B, AD-17),
  schema/PVC isolation decisions already made (AD-6 + the dated SQLite
  exception), Celery + Redis wiring, compose profiles, and — decisive for
  this Dream — **Story 12.1's vanilla Helm chart + thin OCP Route overlay,
  restricted-v2 hardcoded**, whose Tier-3 (live Route admission/SCC) was
  honestly left unverified because *no cluster existed*. This Dream's
  cluster IS the missing verification environment for 12.1 — and 12.2 (GKE
  profile) / 12.3 (air-gap parity) are its siblings in the same epic.
- **ASGI multiplexing has a prior Dream**: [[asgi-multiplexer-monolith]]
  — RESOLVED at spec time (2026-08-22): ABSORBED into python-agent-platform
  per its own 2026-08-14 Realization log; pointer spec authored; the
  intake's Traefik multiplexer is struck (the shipped in-process dispatcher
  + Route is the topology).
- **BMAD wiring is already chartered**: the spec's "BMAD Suite Wiring Plan"
  table is `spec-bmad-suite-channel-product` CAP-3's target state verbatim
  (steward Epic 15.3 wires TEA/BMB/CIS/utility-skills/manticore; WDS skip).
  This Dream CONSUMES that chain; it does not re-own it. One spec command,
  `bmad-marshal-detectors-init`, does not exist anywhere — flag for the
  spec pass (the nearest real machinery is marshal's detector registry +
  one-front-door's mc-* triage).
- **Tracker sync has a prior spec**: steward's `spec-jira-github-projects-sync`
  (planning-artifacts/specs). The dlt→`github_metrics` bridge is kin —
  reconcile at spec time.
- **Versions** *(corrected 2026-08-22 at spec time)*: the langflow suite
  MERGED and graduated to `conda-forge/langflow-feedstock`, now v1.11.4
  (8 outputs) — the platform pins `langflow >=1.11.4`, so the intake's
  1.11.2 was BEHIND the estate, not ahead; no bump decision exists. DB-GPT
  stays consume-not-submit (G58, external PR #33883).
- **Pixi-as-foundation and dlt** are native here: dlt ships in the pixi
  estate (`library-llms-full.md`), and the workspace conventions
  (environments, lock discipline, the 16-site pixi version registry) apply
  to the new workspace the spec scaffolds.

## What it looks like when real

- One documented bring-up takes a fresh workstation to: cluster Running in
  Podman Desktop, `oc` authenticated, BMAD suite fully wired (via the
  channel-product chain), the platform deployed from the 12.1 chart with
  Routes admitted under restricted-v2 (12.1's Tier-3 finally verified
  live), PVC-backed Postgres/Redis with the four isolated schemas, and
  Langflow + DB-GPT served behind the multiplexed ingress.
- GitHub Projects V2 is the tracker of record, and its items/fields/status
  land in `github_metrics` via a dlt pipeline run from the Pixi workspace —
  no third-party SaaS middleware.
- TEA validates the deployment as part of the flow (its wiring arrives via
  Epic 15.3; `tea-test-review` gates exist today).
- The whole thing is IaC-reproducible: manifests/values tracked, secrets
  never committed (the `.dlt/secrets.toml` and pull-secret handling follow
  steward's key discipline).

## What is real

The intake spec (verbatim, filed); steward's platform + chart (Epics 10–12.1
shipped); the channel-product chain (Epic 15, backlog) that will wire the
suite; dlt installed; the prior asgi-multiplexer and jira-github-projects
Dreams/specs; no cluster, no Podman Desktop integration, no dlt pipeline, no
GitHub Projects V2 board, nothing deployed to OCP.

## Constraints

- Reuse-first: the spec pass must justify any fresh scaffold over deploying
  `src/platform/` + the 12.1 chart (the spec's cookiecutter-django scaffold
  and the platform are the same lineage — divergence is debt).
- Secrets (GitHub PAT, pull secret, DB credentials) follow steward's key
  discipline — never committed, never host-unscoped; the spec's inline
  `debug_password` is a local-dev placeholder, not a pattern.
- BMAD wiring flows through `provision --module` (Epic 15.3), never ad-hoc
  installer runs that leave no manifest record.
- The multiplexer decision (in-process ASGI vs Traefik-routed pods) is made
  once, reconciling [[asgi-multiplexer-monolith]] — not implemented both
  ways.

## Non-goals

- Owning suite wiring or channel currency ([[bmad-suite-channel-product]]).
- The core upgrade ([[bmad-method-core-upgrade]]) and era alignment
  ([[bmad-611-era-alignment]]).
- Production/cloud OCP — this is OpenShift LOCAL; GKE/air-gap stay stories
  12.2/12.3 in the platform epic.
- Replacing the fleet's sprint-ledger machinery with GitHub Projects V2 —
  the board tracks THIS effort's work; any deeper tracker integration is
  `spec-jira-github-projects-sync`'s question.

## Kinships

steward Epics 10–13 (`spec-python-agent-platform` — the app layer + 12.1
chart this deploys and finally live-verifies) · [[asgi-multiplexer-monolith]]
(absorb-vs-kin at spec time) · [[bmad-suite-channel-product]] (CAP-3 wiring
consumed) · `spec-jira-github-projects-sync` (tracker kin) ·
`docs/specs/langflow-conda-forge.md` (1.10.1 suite; the 1.11.x bump
question) · DB-GPT G58 consume-not-submit lineage.

## Realization log

- **2026-08-22** — Seeded (`24c4dce923`) and specified the same day: `spec-local-ocp-hybrid-environment`
  under pyforge-steward (5 CAPs, 2 companions, status `ready`), decomposed as the steward Epic 12
  extension S-12.4..12.8, operator-locked (`6bcedf41ab`).
- **2026-09-09 (fleet readiness pass)** — Log resumed; it had stopped at 2026-08-22 while the epic finished (`_bmad-output/projects/pyforge-steward/planning-artifacts/research/fleet-readiness-decision-batch-2026-09-09.md`, Class B row stB). All five CAPs are closed as Stories 12.4–12.8, all `done`: 12.4 bring-up + registry posture, 12.5 the DB-GPT sidecar in the chart, 12.6 Redis hardened, 12.7 Tier-3 **attended** verification on a real CRC cluster (`https://platform.apps-crc.testing/ht/` → 200, record `spec-12-1-…-verification-2026-08-25.md`), 12.8 the dlt Projects-V2 bridge (`src/platform/ingest/github_projects/`, pixi task `github-metrics-dlt` at `pixi.toml:166`). CAP-4's criterion was exercised on a real cluster, not merely merged. **Status unchanged in this pass** (the batch approved the log entry, not a flip); the evidence for `realized` is on the record here if the operator wants it.

## 2026-09-17 — Isolate MCP eras without one lockfile (folded from mcp-era-isolation)

# Isolate MCP eras without one lockfile

## The Dream

Station MCP faces speak official MCP 2.x (dual-era Streamable HTTP) on the live
host **without** forcing Langflow and FastMCP 3 to share that interpreter. A
modern Cursor/Codex client can still talk to factory FastMCP 3 stdio tools
through a **later** translator — not by rewriting JSON inside gunicorn.

Three problems stay named, never merged:

1. **Pin** — `python-agent-platform` cannot import `mcp.server.mcpserver`
   (mcp 2.x) while Langflow + conda FastMCP 3 declare `mcp>=1.24,<2`.
2. **Dual-era wire** — already coded in `django_pyforge.mcp_http` (revisions
   `2025-03-26`–`2026-07-28`). It lights up when (1) is isolated.
3. **Factory stdio** — modern clients vs FastMCP 3 / mcp 1.x local tools.
   That is a downgrade/upgrade proxy, not the CRC ImportError.

## What it looks like when real

- CRC `/ht/` stays 200. Langflow still imports in the **web** image.
- `POST /stations/atlas/mcp` initialize with `2025-06-18` echoes that revision.
- `MCP-Protocol-Version: 2026-07-28` is accepted on the same POST path.
- Unsupported revision → JSON-RPC `-32022` with `data.supported`.
- GET `/stations/<name>/mcp` → 405, `Allow: POST`.
- `[feature.python-agent-platform]` is **not** lifted to mcp 2.x.
- Sidecar env solve has **no** FastMCP 3.

## What is real

Story 21.2 / 21.4 mounted official-SDK faces; CRC 12.7 skipped them on
`ImportError` so gunicorn could boot. `spec-platform-image-one-pixi-env`
explicitly did not invent mcp 2.0 + Langflow in one lock. FastMCP 4 is beta
and not on conda-forge. SEP-2663 Tasks is not in mcp 2.0.0.

## Sequence

1. **Slice 1 (this Dream's build)** — Pattern B sidecar (`mcp-host`): mcp 2.x,
   no Langflow, no FastMCP 3. Host `dispatch_station_mcp` proxies
   `POST /stations/<name>/mcp` to that process. Identity and path pattern stay
   on the host.
2. **Slice 2 (later)** — factory stdio translator (BMAD-SPEC-2026-MCP as
   input). Own spec. Does not claim to fix CRC.
3. **Slice 3 (later)** — retire the ImportError skip when FastMCP 4 is on
   conda-forge **or** Langflow drops `mcp<2`. Until then the skip is a safety
   net only when the sidecar URL is **unset**. CAP-4 does not retire it.
4. **CAP-4 (cluster required, 2026-08-26)** — Helm + production check fail-loud
   if mcp-host / `MCP_HOST_SIDECAR_BASE_URL` is omitted **on the cluster**.
   Steward Epic 35 / `spec-35-1-cluster-requires-mcp-host.md`. Not Epic 34.

Invert (sidecar Langflow, lift mcp 2.x on the web image) only if the hop
fails CAP-1 identity or latency.

## Constraints

- Do not remint unifying-strategy architecture. `lane1-serves-dw-h3` stays no.
- Do not fold `mcp-types` / `httpx2` into `python-agent-platform`.
- Do not lift FastMCP 4 from PyPI. Do not wait on Tasks.
- Do not implement the pasted translator in-process (cannot load both SDKs).
- Write planning under `_bmad-output/projects/pyforge-steward/` literally.
  `BMAD_ACTIVE_PROJECT=pyforge-steward`. No `bmad-switch` from parallel agents.

## Non-goals

- 12-7 Route/SCC re-prove.
- Libro.
- One lockfile for mcp 2.0 and Langflow.
- Q5 scorecard.

## Realization log

- **2026-08-26** — Dream captured from the MCP era program plan. Spec:
  `_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-mcp-era-isolation/`.
- **2026-08-26** — Slice 1 landed: pixi env `mcp-host`, sidecar Containerfile,
  host proxy via `MCP_HOST_SIDECAR_BASE_URL`, CRC proofs in spec memlog.
  Slice 2 implementation started 2026-08-26 (`scripts/mcp_factory_stdio_translator.py`).
  Slice 3 criteria in `retire-skip.md` (ImportError skip kept).
- **2026-08-26** — CAP-4 planned: cluster overlay cannot omit mcp-host
  (`cluster-required.md`). Epic 35.1 ready-for-dev. Dispatch after 34.1.

## 2026-09-17 — The sidecar that only says its own name (folded from mcp-host-real-station-tools)

# The sidecar that only says its own name

## The Dream

An agent that reaches a deployed platform's `/stations/<name>/mcp` should get that
station's real tools — the ones the same code exposes in-process on a laptop or in
`platform-ci-local`. Today it gets one tool, for every station, no matter which
station's URL it called: `station_face()`, which returns the station's own name
string and nothing else. The mcp-host sidecar that `spec-mcp-era-isolation` shipped
to work around the web image's `mcp 1.x` pin is real infrastructure — a second
process, a second image, a live proxy hop — built to eventually carry real traffic.
It has never carried any.

> A bridge that only echoes the name of the far bank has not yet been walked across.

## Why now — found chasing a different proof

The 2026-09-12 CAP-3 attended CRC exercise set out to drive one real bmad-loop-style
run through a deployed platform and watch it appear on `/runs/`. Every layer beneath
that goal turned out sound once four small, genuine bugs were fixed (Containerfile
missing a `COPY`, two independent DNS-egress NetworkPolicy defects, a JWKS scheme
check, and — found in this same pass — an unwired assertion-signing keypair). A real
Authorization Code + PKCE login worked. A real IdP bearer verified. A real host
assertion minted. Then the actual publish call — `POST /stations/marshal/mcp`,
`publish_loop_run` — came back `Unknown tool: publish_loop_run`, from the real `mcp`
library's own tool manager, meaning a real `MCPServer` answered the call and simply
never had that tool registered.

Tracing it down: `platform.djangoEnv` (the chart's shared env helper, used by every
platform-image pod unconditionally) always sets `MCP_HOST_SIDECAR_BASE_URL`, and
`dispatch_station_mcp` in `django_pyforge/mcp_http.py` proxies **every** station's
MCP call to that URL whenever it is set — no per-station carve-out. The sidecar
(`src/platform/mcp_host/app.py`) builds its per-station apps with
`asgi_for_station(name)`, from `django_pyforge/mcp_dual_era.py` — a function whose
entire body is a `server.tool()` decorator around a closure that returns `name`. It
was written to prove the **dual-era handshake wire** works across the mcp 1.x/2.x
pin boundary (`spec-mcp-era-isolation` CAP-1..3, shipped and still true today —
re-verified live this same exercise), not to carry any station's real tool surface.

Checked directly against the web pod's own interpreter: `from mcp.server.mcpserver
import MCPServer` still raises `ModuleNotFoundError` there (the pin `mcp-era-isolation`
exists to work around is still live), so there is no way to reach `django_marshal_portal`,
`django_herald_portal`, or any other station's real MCP tools **in-process** either.
The sidecar is the only place any of them could run. None of them do.

`spec-mcp-era-isolation`'s own three-slice sequence (`docs/dreams/mcp-era-isolation.md`)
never names this as future work: slice 2 is a stdio wire-format translator for a
different problem (modern MCP clients vs FastMCP 3 stdio, unrelated to this HTTP
dispatch path — confirmed by reading `spec-mcp-factory-stdio-translator`), and slice 3
is retiring the in-process `ImportError` skip once FastMCP 4 or an unpinned Langflow
ships upstream. Nothing currently specced closes the gap between "the sidecar exists
and proxies correctly" and "the sidecar actually hosts a station's tools."

## What it looks like when real

- `POST /stations/marshal/mcp` with `publish_loop_run` reaches the SAME
  `publish_held_loop_bounded` code path a laptop or `platform-ci-local` run reaches
  — through the sidecar, not despite it.
- Every station wired with a real in-process MCP app today (`django_marshal_portal`,
  and whichever siblings define one) is reachable the same way once the sidecar is
  the only process that can load `mcp.server.mcpserver`.
- The generic `station_face()` stub stops being the answer for a station that has a
  real implementation; it may remain the fallback for one that does not.
- CAP-3's own live-run proof — a real bmad-loop run appearing on `/runs/`, its timing
  queryable after the workstation that ran it is gone — becomes achievable on a real
  deployed cluster, closing the one item its own verification record
  (`spec-run-state-one-publisher/verification-2026-09-12.md`) left "NOT PROVEN."

## Constraints / Non-goals

- **Not a rewrite of slice 1.** The dual-era handshake, the proxy dispatch, the
  `MCP_HOST_SIDECAR_BASE_URL` wiring, the CAP-4 cluster-required fail-loud — all stay
  exactly as shipped. This Dream is additive: what the sidecar hosts, not how it is
  reached.
- **Not the stdio translator.** `spec-mcp-factory-stdio-translator` (slice 2) solves a
  different, already-specced problem (modern-client wire format against FastMCP 3
  stdio tools). This Dream does not touch it.
- **Not retiring the ImportError skip.** Slice 3 stays gated on an upstream FastMCP
  4 / Langflow pin change, tracked in `retire-skip.md`. This Dream does not change
  when that skip goes away.
- **Django-in-the-sidecar is a real design question, not a given.** The real
  per-station apps (e.g. `django_marshal_portal.mcp_asgi`) call into
  `django_pyforge.supervisor`, which needs Django's ORM. The sidecar image
  deliberately runs no Django today ("No Langflow. No FastMCP. Imports
  `django_pyforge.mcp_dual_era` only."). Whether the derived Spec adds a minimal
  Django settings module + ORM connectivity to the sidecar, or finds another shape
  entirely, is an open question for that Spec to answer — not pre-decided here.
- **Cross-station by construction.** A station's own portal package
  (`django_<name>_portal`) stays that station's surface; this Dream's Spec only
  owns how the sidecar discovers and mounts what already exists.

## Kinships

[[mcp-era-isolation]] (the ancestor — slice 1 shipped the proxy and the handshake;
this Dream is the un-specced gap between "proxies correctly" and "hosts anything
real") · [[run-state-one-publisher]] (CAP-3's own live-run criterion is blocked on
this, discovered running its attended CRC exercise 2026-09-12) · [[pyforge-unifying-strategy]]
(CAP-17 — the criterion this ultimately unblocks) · [[pyforge-steward]] (the station;
`mcp_http.py`, `mcp_dual_era.py`, `mcp_host/app.py`, the chart's sidecar wiring are
all its surface) · [[pyforge-marshal]] (the first station whose real tools this
would actually carry, and the one that found the gap).

## Realization log

- **2026-09-12** — Seeded (operator ruling: gap-closure enters through the Dream-to-Code
  chain like any other effort). Found running the CAP-3 attended CRC exercise
  (`spec-run-state-one-publisher/verification-2026-09-12.md`) while chasing why a
  real, correctly-signed host assertion still could not publish a run: the mint
  path worked end-to-end once its own bug (unwired signing keypair, landed
  separately) was fixed, but the publish call hit the mcp-host sidecar's
  identity-only stub instead of marshal's real held-loop tools. Confirmed by
  reading `mcp_host/app.py`, `mcp_dual_era.py::asgi_for_station`, and
  `django_pyforge/mcp_http.py::dispatch_station_mcp`, and by re-checking live on
  the CRC cluster that the web pod's own interpreter still cannot import
  `mcp.server.mcpserver` — the sidecar remains the only place a real per-station
  MCP app could run, and none run there today. Cross-checked against
  `spec-mcp-era-isolation`'s own three-slice sequence and `spec-mcp-factory-stdio-translator`:
  neither names this gap. Next act: `bmad-spec` derives the Spec under `pyforge-steward`.
- **2026-09-12** — Realized, same day as seeding. Rather than leaving the two open
  questions for a future pass, they were resolved by implementing CAP-1..3 directly and
  proving them live: a minimal Django settings module (`django_pyforge` +
  `django_marshal_portal` only, no Langflow, no Redis client — the sidecar's calls never
  touch cache or the event broker) answered the ORM-access question; marshal's own lean
  `PortalConfig.ready()` (no `pyforge.marshal` import, unlike mason's eager
  `pyforge.mason.boot`) answered the scope question. `mcp_host/app.py` now discovers real
  per-station apps through the same `iter_station_mcp_apps()` seam the web pod uses
  in-process, falling back to the identity stub for every other station. A second,
  previously-unreachable bug surfaced the moment the tool became callable at all: the
  real MCP SDK turns a `**payload: Any` parameter into a REQUIRED, separately-named
  `payload` field, not "any extra keys allowed" — `HostPublisher`'s client call sent flat
  kwargs and failed schema validation; fixed on both the server (`django_marshal_portal`)
  and client (`publisher_host.py`) sides. Landed PR #1285. A real `HostPublisher` process,
  run from a workstation against the deployed CRC cluster, published a run, heartbeat'd it,
  completed it, exited — and a separate `curl` call to `/runs/` afterward showed the run
  under "Completed timing" with its real duration. CAP-17's own `verified:` line updated
  on `spec-pyforge-unifying-strategy` in the same pass.

## 2026-09-17 — One workspace opens every repo a story touches (folded from multi-repo-workspaces)

# One workspace opens every repo a story touches

## The Dream

Fleet work routinely spans local-recipes + conda-forge-tracker + feedstock
clones, but workspace tooling is single-repo: steward Epic 13
(spec-scratch-worktree-lifecycle, stories 13.1/13.2 backlog) manages
worktrees of THIS repo only. The dream: `steward workspace start <feature>`
cuts one worktree per registered repo on a shared feature branch, generates
a `.code-workspace`, answers dirty/unpushed status across the set in one
command, and refuses destructive removal while any member is dirty — the
repo set modeled declaratively (the org's `pyforge.toml [projects.<slug>]`
shape).

## Grounding

Imported from the sibling PyForge instantiation's ONLY substantive
capability gap vs this fleet: OpenTeams mgmt-wf's
`developer-workspace-management` dream (2026-08-22 analysis; unlicensed —
pattern adopted, prose not copied). Local kinship is live: Epic 13 is
backlog, so the spec pass DECIDES extend-Epic-13 vs new chain rather than
building two worktree systems.

## Constraints / Non-goals

Single-repo verbs stay 13.1/13.2's contract; this layers coordination above
them. Not a monorepo migration; not bmad-switch scope (kin:
`bmad-switch-scope-enforcement`).

## Realization log

- **2026-08-22** — Seeded from the seven-repo external analysis (`f0c695758c`);
  `spec-multi-repo-workspaces` derived under pyforge-steward and decomposed into the station backlog
  the same day (`a20192dd84`). Spec status `ready`.
- **2026-09-09 (fleet readiness pass)** — Log resumed; it had stopped at 2026-08-22 while the epic finished (`_bmad-output/projects/pyforge-steward/planning-artifacts/research/fleet-readiness-decision-batch-2026-09-09.md`, Class B row stB / § 2.3 **C7**). CAP-1/CAP-2 are built and `done` (Stories 13.3, 13.4): `start_repo_set` / `status_repo_set` / `clean_repo_set` and `.code-workspace` generation at `workspace.py:277`, `:394`, `:413`, `:239`, registry path `.steward/repo-sets.yaml` at `:38`. **Never adopted** — no `.steward/repo-sets.yaml` exists; `git ls-files .steward/` returns only `keys-inventory.yaml` and the two `.example.yaml` files. **Decision: park with a named trigger — "when a second repo joins the estate", i.e. `python-foundry`, Story 44.3.** Adopting now would mean writing a repo-set naming a repo that does not exist. Status held at `specified`.

## 2026-09-17 — OpenShift runs as a CI portability profile — the OCP overlay proven on a real cluster (folded from ocp-as-a-portability-profile)

# OpenShift runs as a CI portability profile — the OCP overlay proven on a real cluster

## The Dream

The platform's **first deployment target is Red Hat OpenShift** — not merely
as a chart template, but as something Platform CI can prove automatically.
Story 12.1 shipped a vanilla Kubernetes core chart and a thin OCP Route overlay;
Story 12.2 proved the vanilla Ingress path on a GKE-shaped `kind` profile;
Story 12.3 proved air-gap parity. The OCP half of AD-11's portability clause
remains honestly open: `deploy/README.md` still names "No OCP live-cluster
verification in this repo."

This Dream closes that gap the same way 12.2 closed the GKE gap: an optional
Platform CI job spins up a **real OpenShift API** (OpenShift Local / CRC — not
`kind`, which cannot admit Routes or enforce `restricted-v2` SCC), pushes the
shared platform image through the internal-registry pattern, installs the core
chart with `overlays/ocp/core-overrides.yaml` plus the Route overlay, and
curls the app through the cluster router — never a `port-forward` or a direct
Service curl. OCP is a **profile**, not a second implementation: the overlay
Story 12.1 already owns stays the only OCP-specific surface.

## What it looks like when real

- `ocp-portability-smoke` exists in `.github/workflows/platform-ci.yml`, default
  **off** on PRs (same opt-in pattern as `gke-portability-smoke` and
  `air-gap-parity`): repo variable `PLATFORM_CI_OCP_PORTABILITY_SMOKE=true` or
  a `workflow_dispatch` toggle.
- The job reuses `build-platform-image`'s artifact (P1 fan-in), installs helm/kubectl
  from `platform-dev` (AD-16), and treats CRC/OpenShift Local as a named
  system-level exception alongside `kind`.
- Smoke assertions prove: Route admission, edge-terminated HTTPS to `/ht/` and
  `/admin/login/`, migrate hook completion, and that postgres/redis pods run
  without fixed `runAsUser` under SCC-assigned UIDs.
- A dated verification note in the 12.1 orbit records whatever contingency the
  run needed (official postgres/redis images vs. RH/bitnami fallbacks) — kin to
  Story 12.7's attended checklist, but automated and repeatable.

## What is real

- Story 12.1 overlay (`src/platform/deploy/overlays/ocp/`) and invariant tests
  (`test_chart_invariants.py`) — template/lint only, no live cluster.
- Story 12.2 `gke-portability-smoke` — the sibling CI pattern to mirror
  (optional job, shared image artifact, no `--wait` helm install, migrate wait
  before ORM assertion).
- Story 12.3 `air-gap-parity` — orthogonal; does not substitute for OCP Route/SCC proof.
- `spec-local-ocp-hybrid-environment` + Story 12.4 bring-up facts — the internal-registry
  push commands and CRC 2.63.0 / OpenShift 4.22.7 baseline this job copies;
  the full hybrid SDLC (BMAD wiring, dlt, DB-GPT sidecar) stays out of scope.
- No automated OCP job in Platform CI today.

## Constraints

- AD-11: core chart unchanged; OCP specifics only via the existing overlay
  (`core-overrides.yaml` + `platform-ocp` Route chart) — never OCP kinds in the core.
- AD-16: helm/kubectl from pixi; CRC/`oc` as explicit named system exceptions.
- AD-15: paths-filtered Platform CI; non-`recipes/` PRs carry the `maintenance` label.
- Default off on PR push — CRC is slow (~30–90 min job budget), disk-heavy (~35 GiB
  bundle), and needs a Red Hat pull secret (`CRC_PULL_SECRET`).
- **Runner honesty:** OpenShift Local's documented OS support excludes Ubuntu/Debian
  for the Podman Desktop path; GitHub-hosted `ubuntu-latest` may or may not run CRC
  via `crc-org/crc-github-action`. The spec's first implementation must prove the
  chosen runner class or fall back to a labeled self-hosted RHEL/Fedora runner —
  never claim OCP verification on a cluster that never started.

## Non-goals

- Replacing Story 12.7's full attended Tier-3 record (PVC edge cases, sidecar
  inventory after 12.5, Redis hardening after 12.6) — this job proves the
  portability profile, not every hybrid-environment CAP.
- Production/cluster-specific networking, external DNS, or corporate mirror posture.
- Duplicating `container`'s docker+podman matrix — one engine (Docker) for CRC, same
  rationale as 12.2.
- Nightly-only scheduling is acceptable as a follow-up if PR-default remains off;
  making every PR pay CRC cost is explicitly rejected.

## Kinships

- [[python-agent-platform]] — AD-11 (OCP-first, GKE as CI profile); CAP-6 portability.
- `spec-12-2-gke-as-a-portability-profile` — structural sibling; copy job shape,
  diverge at cluster + overlay + assertion path.
- [[local-ocp-hybrid-environment]] — consumes CAP-1 registry/bring-up facts (Story 12.4);
  does not re-own the full hybrid SDLC.
- Story 12.7 — overlapping Tier-3 items; 12.9 automates the subset CI can own;
  12.7 remains the attended closeout after chart extensions 12.5–12.6 land.

## Realization log

- **2026-08-23** — Dreamt and prematurely marked `specified` against
  `spec-12-9-ocp-as-a-portability-profile` (a story-spec name). That folder
  never existed; INV-1 matches the Dream slug, so the chain was still
  `dream-without-spec`.
- **2026-08-24** — Chain Spec `spec-ocp-as-a-portability-profile` landed
  `ready` (CAP-1..3). Bound to existing Story 12.9; ledger flipped
  done→backlog because Platform CI still has no `ocp-portability-smoke`
  job. Runner class remains an open question at story time.
- **2026-09-09 (fleet readiness pass)** — Log resumed; the last entry asserted a job that now exists (`_bmad-output/projects/pyforge-steward/planning-artifacts/research/fleet-readiness-decision-batch-2026-09-09.md`, Class B row stB / § 2.3 **C14**). Story 12.9 landed: `ocp-portability-smoke` at `.github/workflows/platform-ci.yml:1243`, `runs-on: ubuntu-latest`, 90-minute budget, CRC internal-registry push, double-gated on `PLATFORM_CI_OCP_PORTABILITY_SMOKE` / `workflow_dispatch` plus a fail-fast `CRC_PULL_SECRET` check at `:1265-1272` — so the earlier "Platform CI still has no `ocp-portability-smoke` job" line is **superseded**, and the runner-class open question is answered *by construction* (`ubuntu-latest` + the CRC action). CAP-1 met. **CAP-2 and CAP-3 are not:** `gh variable list` returns only `ACTIONS_ENABLED=false`, `gh secret list` has no `CRC_PULL_SECRET`, and `spec-12-9-…md:54` records "first green ocp-portability-smoke deferred to operator". **Operator decision this pass (batch C14): fund one green run — set `CRC_PULL_SECRET` + `PLATFORM_CI_OCP_PORTABILITY_SMOKE` and dispatch once, before Story 44.10 disables this repo's CI.** Status stays `specified` until that run exists — this Dream's own Constraint says never claim OCP verification on a cluster that never started. It is also the gate on any Intelligence-Hub NIC-profile story.

## 2026-09-17 — Postgres and Redis become consumed, not self-hosted, matching the IdP and object-storage pattern (folded from platform-datastores-consumed-not-self-hosted)

# Postgres and Redis become consumed, not self-hosted, matching the IdP and object-storage pattern

## The Dream

`spec-pyforge-unifying-strategy`'s AD-1 names the platform's infrastructure as
"exactly PostgreSQL + Redis + Kubernetes," and until 2026-09-10 treated any
fourth backing service as a failed design review. The object-storage
exception (`docs/dreams/platform-object-storage-kind.md`,
`sprint-change-proposal-2026-09-10-ad-1-object-storage-exception.md`)
authorized a narrower, specific move for a *new* kind of service: **consumed,
never self-hosted** — pyforge holds an endpoint URL and credentials only; the
operations team runs the real thing (NetApp StorageGRID). That mirrors a
pattern already trusted once before, for the identity provider
(`canopy:AD-19`: *"pod specs carry secret references only; no Vault HTTP
from the platform image. Cluster ESO/Vault stays outside the image."*).

**The question this Dream asks, seeded from a live conversation
(2026-09-11):** if "consumed, not self-hosted" is the right shape for the
IdP and now object storage, why do Postgres and Redis — the other two of
AD-1's three *always* infrastructure kinds — not get the same treatment?

**Confirmed evidence, this session, each independently verified by direct
file reads:**

1. **Postgres and Redis are self-hosted by pyforge's own Helm chart today,
   in every deployment profile that exists, including the "enterprise" one.**
   `src/platform/deploy/charts/platform/templates/` ships
   `postgres-statefulset.yaml`, `postgres-backup-cronjob.yaml`,
   `postgres-backup-pvc.yaml`, `postgres-service.yaml`,
   `redis-deployment.yaml`, `redis-service.yaml`, `redis-broker-pvc.yaml` —
   pyforge's own chart deploys, patches, backs up, and is operationally
   responsible for both. Compare `pap:CAP-6`'s own admission language:
   *"third-party images (`postgres:17`, `redis:7`) under the internal-registry
   rule"* — the *image* is upstream, but pyforge is still the *operator*.
2. **The one existing "enterprise" overlay (OCP) does not change this.**
   `src/platform/deploy/overlays/ocp/core-overrides.yaml` (Story 12.1) only
   nulls `runAsUser`/`fsGroup` so the *same* self-hosted `postgres`/`redis`
   StatefulSet/Deployment pass OpenShift's `restricted-v2` admission policy.
   It does not switch to an externally-provided Enterprise Postgres/Redis.
   Kubernetes-as-substrate is enterprise-provided (OCP); the two stateful
   services running on top of it are not.
3. **The application already consumes both exactly the way it would consume
   an external service.** `src/platform/config/settings/base.py` reads
   `DATABASE_URL` and `REDIS_URL`/`REDIS_BROKER_URL`/`REDIS_CACHE_URL` via
   `env()` (django-environ) — an endpoint-and-credential seam, identical in
   shape to `canopy:AD-19`'s IdP pattern and the new object-storage S3
   client seam (`src/platform/config/object_storage.py`). Nothing at the
   application layer distinguishes "pyforge's own StatefulSet" from "an
   Enterprise-managed instance" — both are just a URL.

**Confirmed, operator-stated (2026-09-11): the real deployment target is all
four, Enterprise-managed.** *"When I deploy pyforge, I will have an
Enterprise Managed OCP Cluster, an Enterprise Managed PostgreSQL DB, an
Enterprise Managed Redis Instance, and an Enterprise Managed NetApp [object
storage] solution."* This is not a hypothetical symmetry argument — it is
the actual deployment shape. OCP (OpenShift Container Platform, Red Hat's
enterprise Kubernetes distribution) is self-managed by the enterprise's own
platform/ops org on infrastructure they control — on-prem, virtualized, or
cloud — not a third-party SaaS vendor; the operative distinction for this
Dream isn't "external company" but "a different org than pyforge's own
application/deployment team owns and operates it." All four backing pieces
(OCP, PostgreSQL, Redis, object storage) are provided and operated that way
in the real target environment; pyforge's job is to consume all four via
configuration, not to stand up any of them itself. (The object-storage
target is NetApp StorageGRID — internally also referred to as "HPOS" by the
operator; same target, informal name, no correction owed to the
already-merged Dream/Spec text that names it StorageGRID.)

**Refined, operator-stated (2026-09-11): the deployment topology, precisely.**
All four — Enterprise Managed PostgreSQL, Enterprise Managed Redis, the
Enterprise Managed OCP cluster, and Enterprise Managed StorageGRID — are
co-located at the same data center. Pyforge itself ships as a container
image (podman/docker) deployed into a **namespace within** that
enterprise-managed OCP cluster — pyforge is a tenant workload inside a
cluster it neither owns nor operates, not a cluster pyforge stands up
itself. From that namespace it reaches Postgres, Redis, and StorageGRID as
co-located network peers, the same shape `canopy:AD-19` already assumes for
the IdP (a namespace-scoped workload holding endpoint + credentials, never
cluster-admin-level access to anything it doesn't own).

**What this Dream asks for:** move Postgres and Redis to the same
*consumed, not self-hosted* model already proven for the IdP and object
storage — an Enterprise-managed PostgreSQL and Redis the operations team
runs, pyforge holding only connection config, the same way
`DATABASE_URL`/`REDIS_URL` already work today, minus the bundled
StatefulSet/Deployment as the *only* supported path.

## Non-goals

- **Not removing local-dev self-hosting.** Local development keeps a
  self-hosted Postgres/Redis path (matching how Silo/Garage stay locally
  self-hostable even though production consumes StorageGRID externally) —
  this Dream is about the *deployed platform's* operational model, not
  local dev ergonomics, exactly like the object-storage exception was scoped.
- **Not a unilateral removal of the bundled chart templates.** If this
  Dream is realized, the shape is additive/pluggable first (a BYO-endpoint
  overlay alongside the existing self-hosted default, mirroring the
  default-plus-alternative pattern already used for scribe's nightly-trigger
  backend and Silo/Garage) — not a breaking cutover that strands anyone
  currently relying on the bundled StatefulSet/Deployment.
- **Not reopening Kubernetes's own treatment.** Kubernetes is the substrate
  the chart deploys onto, not a backing service pyforge's chart stands up —
  a different kind of thing than Postgres/Redis/object storage, out of
  scope here.
- **Not resolving AD-1's own wording.** Whether this requires a dated
  exception (mirroring the object-storage precedent) or a rewrite of AD-1's
  "always" list itself (since Postgres/Redis are named directly, unlike
  object storage which was a genuinely new kind) is a real open question
  for whatever Spec follows this Dream, not decided here.
- **Not touching backup/DR responsibility without naming the handoff.** The
  chart's own `postgres-backup-cronjob.yaml` exists today; moving to a
  consumed model shifts backup/PITR responsibility to the ops-provided
  Enterprise instance entirely. That handoff needs to be explicit in
  whatever Spec follows, not silently assumed.

## Realization log

- **2026-09-11 (seeded from a live conversation)** — The operator, reviewing
  the object-storage exception, asked why Postgres and Redis don't get the
  same "consumed, not self-hosted" treatment already given to the IdP and
  object storage. Verified live: pyforge's own chart self-hosts both today,
  including under the one existing "enterprise" (OCP) overlay, which only
  adjusts security context rather than switching to external instances; the
  application's own `DATABASE_URL`/`REDIS_URL` consumption is already
  endpoint-and-credential shaped, identical to the IdP/object-storage
  pattern. Dream seeded rather than treated as a settled conclusion — the
  concrete "is there a real Enterprise Postgres/Redis target" confirmation
  the object-storage precedent had was still missing at this point.
- **2026-09-11 (same day, operator confirmation)** — The operator confirmed
  this is not hypothetical: the real deployment target is an Enterprise
  Managed OCP cluster, Enterprise Managed PostgreSQL, Enterprise Managed
  Redis, and Enterprise Managed NetApp object storage, all four ops-provided
  and externally operated. This resolves the Dream's own first open
  question (a confirmed real target, matching the bar the object-storage
  precedent already met) — the "not yet confirmed" caveat is retired.
  Separately clarified: "NetApp HPOS" is the operator's informal name for
  the same StorageGRID target already named in the merged object-storage
  Dream/Spec — no correction owed there.
- **2026-09-11 (processed via `bmad-correct-course`)** —
  `sprint-change-proposal-2026-09-11-ad-1-datastores-exception.md`. AD-1
  gained a second dated exception (PostgreSQL + Redis, consumed not
  self-hosted, mirroring the object-storage precedent); decomposed into
  steward Epic 51 (Stories 51.1-51.3): a BYO-external-PostgreSQL overlay, a
  BYO-external-Redis overlay, and the backup/PITR responsibility handoff.
  Existing self-hosted default preserved as a Non-goal, not removed. Status:
  dreamt → specified.
- **2026-09-11 (topology refinement, pre-approval)** — The operator refined
  the deployment topology while reviewing the proposal for approval: all
  four Enterprise-managed pieces (PostgreSQL, Redis, OCP, StorageGRID) are
  co-located at the same data center; pyforge itself ships as a
  podman/docker container into a namespace within the enterprise-managed
  OCP cluster — a tenant workload, not the cluster's owner/operator.
  Non-structural (no capability or story changes) — folded into the Dream's
  own topology paragraph and the Spec's Why section for accuracy.
- **2026-09-11 (later, same session)** — Epic 51 drained 3/3. Story 51.1: the
  `external-postgres` Helm overlay + chart guards + invariant tests, default
  render proven byte-identical (`local-recipes#1259`). Story 51.2: the
  `external-redis` overlay, same pattern (`local-recipes#1260`). Story 51.3:
  the backup CronJob guarded on Story 51.1's toggle, enterprise database team
  named as backup/PITR owner in `deploy/README.md` (`local-recipes#1261`).
  All four capabilities in `spec-platform-datastores-consumed-not-self-hosted/
  SPEC.md` carry `verified:` lines; the Spec and this Dream both close as
  `shipped`/`realized`. Status: `specified` → `realized`.

## 2026-09-17 — platform-dev boots the local canopy without a second env (folded from platform-dev-boots-local)

# platform-dev boots the local canopy without a second env

## The Dream

`pixi install -e platform-dev` is the no-Docker, no-CRC local baseline
(pap:AD-16). An operator should mint a persona and run `manage.py` from
**that** env. Today `config.settings.local` always loads
`debug_toolbar`, and that package lives only on `platform-ci-test`.
`platform-dev` dies on import. The workaround is a second env. The
Dream is one env: servers and the local Django leaf resolve together.

> A baseline that cannot load its own settings is not a baseline.

## Why now

Found 2026-09-13 while launching the canopy without Docker or CRC.
`platform-dev` python has Django, Wagtail, gunicorn, `django_extensions`,
and PyJWT. It does not have `django-debug-toolbar`.
`COMPONENT_RUNTIME=local python -m config.local_dev.mint staff` and
`manage.py runserver` both fail. The image feature
(`python-agent-platform`) must stay clean of the toolbar.

## What it looks like when real

- `platform-dev` python imports `config.settings.local`.
- `manage.py check` and mint run from that env against pixi Postgres.
- A policy test refuses a `platform-dev` solve that omits the toolbar
  or an image feature that gains it.
- CRC and Docker are unused for this proof.

## Constraints / Non-goals

- Pin `django-debug-toolbar` on `[feature.platform-dev]` only.
- Do not add it to `python-agent-platform` (the image).
- Do not start a `:800x` services farm; do not require compose or CRC.
- Do not flip Epic 44 `blocked` keys.

## Kinships

[[python-agent-platform]] (pap:AD-16, Story 11.1 — the env this Dream
repairs) · [[pyforge-steward]] (the host and the local leaf).

## Realization log

- **2026-09-13** — Seeded after a live `ModuleNotFoundError: debug_toolbar`
  on `platform-dev`. Operator asked the gap to be minted and implemented
  as a steward story, not a silent pin.
- **2026-09-13** — Spec `ready` (`pdl:CAP-1`), Epic 56 / Story 56.1. Live:
  `platform-dev` imports `debug_toolbar` 8.0.0, `django.setup()` under
  `config.settings.local`, `manage.py check`, and mint `staff`. Policy
  suite 6 passed. Image feature still omits the toolbar.

## 2026-09-17 — The platform host earns its 15 factors — OIDC-delegated auth, telemetry, startup refusals, policy-as-tests, pixi-sourced deps (folded from platform-fifteen-factors)

# The platform host earns its 15 factors

## The Dream

`src/platform` is ahead on deployment (chart + OCP overlay + restricted-v2)
and engine integration, but behind on platform hygiene: no telemetry
(structlog/OTel), local-password auth (allauth signup + createsuperuser)
instead of OIDC-delegated identity, pip requirements files inside a
conda-forge factory, no startup refusal contract, no policy-as-tests. The
dream: the host earns the 15-factor bar — identity keyed on `idp_subject`
with roles derived per-authentication from IdP group claims; request_id/
trace_id on every log line with OTLP export when configured; two-stage
fail-fast misconfiguration refusals; dependency/credential/typing policy as
tests; pixi.toml as the sole dependency authority.

## Grounding

Reference implementation: millsks/django-15-factor-base (MIT — patterns and
code borrowable with notice), same cookiecutter-django lineage, verified
2026-08-22 (intake report). Local backing-services substrate: millsks/
devinfra (MIT) folds in — Keycloak realm-as-code (aud+roles claims,
reimport round-trip), the LGTM observability stack, smoke-test.sh, the
documented Redis `noeviction` rationale (LRU silently drops Celery tasks).

## Constraints / Non-goals

Convergence-checked: `spec-django-accelerator-framework` (mason) is the
TEMPLATE pipeline — different scope; this hardens the live host. Not a
re-platforming: AD-4/AD-17 topology untouched; OIDC lands beside the OCP
chain (Keycloak locally via devinfra patterns, real IdP later). Kin:
`local-ocp-hybrid-environment` (12.4's workstation substrate),
`developer-machine-bootstrap`.

## Realization log

- **2026-08-22** — Seeded from the seven-repo external analysis (`f0c695758c`);
  `spec-platform-fifteen-factors` derived under pyforge-steward and decomposed into the station
  backlog the same day (`a20192dd84`). Spec status `ready`.
- **2026-09-09 (fleet readiness pass)** — Log resumed; it had stopped at 2026-08-22 while Epic 16 finished 5/5 `done` (`_bmad-output/projects/pyforge-steward/planning-artifacts/research/fleet-readiness-decision-batch-2026-09-09.md`, Class B row stB / § 2.3 **C7**). Keycloak realm-as-code is real (`src/platform/compose/keycloak/realms/platform-realm.json`), but **CAP-1's production half is empty**: `production.py` carries zero OIDC/IDP overrides, `base.py:214-215` has `IDP_CLAIMS_SNAPSHOT = None` / `IDP_USERINFO = None`, and `COMPONENT_OIDC_ISSUER` / `_CLIENT_ID` / `_JWKS_URL` / `_AUDIENCE` all default to `""` at `base.py:564-580`. **The Spec's open question is answered this pass: Keycloak in-cluster, deployed by the Foundry chart, as the default profile, with the `COMPONENT_OIDC_*` seam kept as the BYO-IdP escape hatch — minted as steward Story 48.9 and co-decided with Story 49.6.** Infra-kinds check: no breach — Keycloak is a chart `Deployment` storing state in the existing PostgreSQL. Correction to § *Grounding*: the devinfra "13-service" figure is unfounded — `src/platform/compose/compose.yml` runs **7** services (postgres, redis, platform, keycloak, worker, dbgpt, mcp-host) and there is no LGTM stack anywhere; the chart's 28 templates carry no observability backing service, which is why the flagged infra-kinds collision is LOW and not live. Status unchanged.

## 2026-09-17 — One pixi env for the platform image (folded from platform-image-one-pixi-env)

# One pixi env for the platform image

## The Dream

The platform image is one locked environment. A `pixi install --frozen -e python-agent-platform`
already contains Langflow, DB-GPT, and the Django-host extras that today arrive as a second
`pip install --no-deps` layer. Overlaps with conda fail at **lock** time, not as a build-time
uninstall that silently replaces `mcp`.

## What it looks like when real

- `src/platform/Containerfile` has no `python3 -m pip install --no-deps` RUN.
- `[feature.platform-image-pip]` is gone (or is not an installer); pins live on the env the
  image actually materializes.
- Rebuilding the image after a lock change does not uninstall conda `mcp` / `sse-starlette` /
  `python-multipart`.
- Pixitainer is **re-evaluated** as a Docker/Podman backend against the Story 10.3 contract
  (UBI9-minimal, no pixi in the runtime, GID 0, gunicorn CMD). If it still fails, the
  hand-rolled Containerfile stays and only the pip RUN dies.

## What is real

Story 16.1 made `[feature.platform-image-pip]` the sole *authority* for that pip layer; the
Containerfile still *installs* it with pip. CRC 2026-08-25 showed pip `--no-deps` uninstalling
conda `mcp` 1.28.1. Steward 12-7 is **done** (`/ht/` 200); this Dream is the queued follow-up
in `.cursor/pyforge-fleet-drain/NEXT-AFTER-12-7.md`.

Story 10.3 already rejected conda-forge `pixitainer` 0.8.3 (`pixi-containerize` → Apptainer
SIF). Mason presenton still uses pixitainer for other images. This Dream re-evals
`pixitainer-docker` only; it does not reopen a shared pixi *base* image
(`docs/dreams/pixi-container-image.md`).

## Constraints

- `platform-ci-test` stays a separate conda solve (psycopg3 vs image psycopg2).
- Runtime stage still copies the materialized env — **no pixi binary** in the final image.
- `python-agent-platform` may keep `mcp <2` for Langflow/FastMCP; host MCP 2.0 faces are not
  solved by folding the pip layer alone.
- Do not mix `meta.yaml` / `recipe.yaml`. Invoke `conda-forge-expert` if this effort touches
  recipes.

## Non-goals

- Re-proving steward 12-7 (Route / SCC / PVC / UID).
- Merging `platform-ci-test` into `python-agent-platform`.
- A repo-owned pixi base image (`pixi-container-image`).
- Eight stations in one image (`unified-container`).

## Realization log

- **2026-08-25** — Dream captured after 12-7 close. Intent from `NEXT-AFTER-12-7.md`. Spec:
  `_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-platform-image-one-pixi-env/`.
- **2026-08-25** — Host extras on `[feature.python-agent-platform.dependencies]` (conda-forge;
  whitenoise `>=6.11`). Containerfile pip `--no-deps` removed; `platform_image_pip_layer.py`
  tombstone (exit 2). CAP-3: keep hand-rolled Containerfile (`pixitainer-eval.md` dated fail table).
- **2026-08-25** — SPEC shipped. `podman build` → `localhost/platform:one-pixi-env` (`8cbee8e8f879`).
  Image imports `django_structlog` + `rjsmin` (py312). Next cluster: Liquibase `:17`/`:18`, not 12-7.

## 2026-09-17 — The estate gets an S3-compatible object store, without becoming its operator (folded from platform-object-storage-kind)

# The estate gets an S3-compatible object store, without becoming its operator

## The Dream

The air-gap deployment target will have **NetApp StorageGRID** — S3-compatible
object storage — as infrastructure the operations team already runs, the same
way it already runs the Kubernetes cluster and the identity provider. Nothing in
the estate can point at it today, because `spec-pyforge-unifying-strategy`'s own
Constraint reads: *"infrastructure is exactly PostgreSQL + Redis + Kubernetes. A
component demanding a fourth backing service has failed its design review."*
`stack.md` names the obvious wrong answer explicitly: *"Never: a fourth backing
service (Vault-in-pod, MinIO, extra bus)."*

That line was written, and re-affirmed once already
(`sprint-change-proposal-2026-09-05-ad-1-reopen.md`, for Lane 1 media
specifically — a Kubernetes RWX PVC covered that case, no exception needed), to
stop the estate from becoming the **operator** of a fourth kind of
infrastructure it would have to run, patch, and reason about itself. Both
examples it names — Vault-in-pod, self-hosted MinIO — are things pyforge would
deploy and manage inside its own Helm chart.

StorageGRID isn't that. It's **ops-provided and externally operated** — pyforge
would only ever hold an S3 endpoint URL and credentials, the same shape the
estate already trusts for the identity provider (`canopy:AD-19`: *"pod specs
carry secret references only; no Vault HTTP from the platform image. Cluster
ESO/Vault stays outside the image"*). Consuming an externally-operated service
via a client library was never what the "fourth kind" rule was written to
forbid — self-hosting one was.

**What this Dream asks for:** a bounded, dated exception under AD-1 — object
storage specifically, consumed via an S3 client only, credentials and endpoint
taken as configuration never hard-coded, never a service pyforge deploys inside
its own platform image or Helm chart. Not a reopening of Lane 1 media's own
settled RWX-PVC answer, and not a licence for any other new backing service —
this is scoped to exactly the one kind, exactly the one consumption pattern.

**The local-dev half.** Nobody develops or tests against production
StorageGRID. This session verified, live, two real pixi-installable
candidates for a local equivalent:

- **Silo** (`pgsty/silo`) — a maintained fork of the actual MinIO codebase
  (same S3/IAM API surface, same on-disk format, same `MINIO_*` env vars),
  born because upstream MinIO gutted its own community edition in 2026.
  Real release binaries for Linux, macOS, **and Windows** (confirmed against
  live GitHub release assets: `darwin_amd64`/`darwin_arm64`,
  `linux_amd64`/`linux_arm64`, `windows_amd64`/`windows_arm64`). No
  conda-forge feedstock exists for it yet — this repo, being a conda-forge
  recipe factory, is positioned to author one.
- **Garage** — a real, from-scratch S3-compatible object store, already on
  conda-forge today (confirmed via live feedstock lookup), but Linux/macOS
  only (no Windows build, upstream or packaged) and a deliberately narrower
  S3 API surface than Silo/MinIO's.

Silo is the better long-term fit — full three-OS coverage, closer API fidelity
to what real StorageGRID behavior looks like — at the cost of needing a recipe
authored first. Garage works today with zero extra packaging work, at the cost
of no Windows story and a narrower feature set. The Dream asks for **both**,
pluggable, Silo as default once its recipe exists — the same default-plus-
alternatives shape this session already built for scribe's nightly-trigger
installer (`PYFORGE_SCRIBE_TRIGGER_BACKEND`), reused here rather than invented
fresh.

## Non-goals

- Not migrating Lane 1 media, or any other feature, onto object storage in
  this pass. That stays on its own settled RWX-PVC answer unless a separate,
  later Dream/story reopens that specific question with its own justification.
- Not self-hosting MinIO, Silo, or Garage inside the deployed platform image
  or Helm chart, in production. Production consumes StorageGRID as an
  external endpoint only.
- Not a general-purpose "add any infra we feel like" precedent. This Dream is
  scoped to object storage specifically, with its own stated justification
  (ops-provided, externally operated, consumed via client) — it does not
  loosen AD-1 for anything else.

## Realization log

- **2026-09-10** — Dream seeded from a live conversation investigating where
  media and CycloneDX SBOMs are stored under the current infra-kinds lock.
  Both turned out to already have working, non-object-storage answers (Lane 1
  media: RWX PVC, re-affirmed 2026-09-05; CycloneDX SBOMs: warden emits them
  as a plain `--sbom-output` file artifact, never touching the platform's own
  storage boundary) — but the real driver surfaced during that same
  conversation: NetApp StorageGRID will exist as ops-provided air-gap
  infrastructure, and nothing in the estate can consume it yet. Garage and
  Silo were both verified live (conda-forge feedstock lookup for Garage; real
  GitHub release assets for Silo) as the two pixi-installable local-dev
  candidates, with Silo chosen as the intended default given its fuller
  three-OS coverage and closer MinIO/StorageGRID API fidelity, Garage kept as
  the pluggable alternative. Next: `bmad-correct-course` against this Dream to
  process the AD-1 exception formally, matching the 2026-09-05 precedent's own
  procedure exactly, then decompose the implementation (Silo conda-forge
  recipe, local pixi tooling, a minimal S3-client seam) into stories.
- **2026-09-10 (later, same session)** — processed via `bmad-correct-course`
  (`sprint-change-proposal-2026-09-10-ad-1-object-storage-exception.md`). AD-1
  gained the dated consumed-not-self-hosted exception in
  `spec-pyforge-unifying-strategy/SPEC.md` (and `stack.md`'s own "Never" line
  qualified to match); decomposed into steward **Epic 50** (Stories 50.1-50.3):
  the Silo conda-forge recipe, local-dev pixi tooling (Silo default / Garage
  alternative), and a minimal S3-client seam. Status: `pitched` → `specified`.
- **2026-09-10 (later still, same session)** — Epic 50 drained 3/3. Story 50.1:
  `recipes/silo/recipe.yaml` authored, all four CFE gates green locally,
  published to `https://anaconda.org/SelfExplainML/silo` (`local-recipes#1183`).
  Story 50.2: the standalone `platform-object-storage` pixi feature +
  `scripts/platform_object_storage.py`, both backends' up/down/status verified
  live (idempotent, real S3 traffic, Garage's clean Windows refusal exercised)
  (`local-recipes#1184`). Story 50.3: `src/platform/config/object_storage.py` +
  a real round-trip test against an ephemeral local Silo, `platform-ci-local
  -- --test` full green (`local-recipes#1185`). All four capabilities in
  `spec-platform-object-storage-kind/SPEC.md` carry `verified:` lines; the
  Spec and this Dream both close as `shipped`/`realized`. Status: `specified`
  → `realized`.

## 2026-09-17 — One Django service hosts the agentic engines as pluggable applications, anywhere — including air-gapped (folded from python-agent-platform)

# One Django service hosts the agentic engines as pluggable applications, anywhere — including air-gapped

## The Dream

A single Django service — cookiecutter-django based, FastAPI-integrated — is the control plane
for the agentic engines this factory itself packaged: Langflow and DB-GPT join it as pluggable
Django applications, not as a constellation of bespoke deployments. The whole platform needs
exactly three pieces of infrastructure — PostgreSQL, Redis, and a Kubernetes container platform
(Red Hat OCP or Google GCP/GKE, Docker/Podman images) — and it deploys identically on the open
internet and inside an air-gapped enterprise network. Scaling is replicating the service;
statelessness is mandatory, not aspirational.

## What it looks like when real

- The host service renders from the [[django-accelerator-framework]] shape: cookiecutter-django
  with FastAPI integration, `env()`-split settings, health endpoints wired to K8s probes,
  mirror endpoints parameterized at render time.
- Langflow and DB-GPT integrate per their plugin dreams' **Pattern A** ([[langflow-django-plugin]],
  [[db-gpt-django-plugin]]): ASGI mount + schema isolation — one PostgreSQL carrying
  `public` / `langflow_schema` / `dbgpt_schema` (pgvector in the same instance if DB-GPT needs a
  vector store); Redis as the Celery broker for anything that must not block Django. A
  per-engine sidecar container is the fallback ONLY where pluggability fails.
- Every dependency resolves in conda space from packages this factory shipped
  (langflow-feedstock, db-gpt-feedstock) — the co-install is *verified to solve, not asserted*
  (2026-08-14 spike: py3.12 clean, 373 pkgs).
- Python 3.14 compatibility holds end-to-end (operator constraint); today's sole blocker is
  langflow-base's `bcrypt ==4.0.1` pin — a named prerequisite, not a surprise.
- Air-gapped deployment is first-class: internal-registry images, mirrored conda/pypi indexes
  only, zero-CDN static assets, env/secret-mount credentials through the existing config seams,
  internal-CA trust — the posture [[enterprise-airgap]] established and the five enriched
  source-catalog dreams detail.

## What is real

- Both engines are live conda-forge packages this factory delivered (langflow-feedstock pushed
  2026-08-13; db-gpt-feedstock 2026-07-22).
- The feasibility spike passed (py3.12), the py3.14 blocker is isolated to one pin, and the
  topology/infra/architecture decisions are recorded with dates in the five family dreams.
- ~~Nothing of the platform itself exists yet — no `src/platform/` tree, no rendered host, no
  pluggable app.~~ *(Written 2026-08-14; **superseded 2026-09-09**, fleet readiness pass.
  `src/platform/` is a live cookiecutter-django host: Langflow on Pattern A with real
  `search_path` isolation (`config/settings/base.py:613-633`), DB-GPT on Pattern B
  (`config/asgi.py:67-85`), a Helm chart with an OCP overlay, and Epics 10–12 / 16 / 43 shipped.
  The original line is kept struck through as the record of where the Dream started — see
  § Realization log.)*

## Constraints

- **Infrastructure is exactly** PostgreSQL + Redis + Kubernetes. A component that demands a
  fourth piece of infrastructure has failed its design review.
- Statelessness is mandatory — every container ephemeral, all state in PostgreSQL/Redis.
- Air-gap parity: any capability that only works with internet egress is incomplete.
- The strict engine-isolation rules from the plugin dreams stand: schema isolation is real
  (`search_path`), local-disk state paths are forced off, dependency footprints stay per-pattern.
- This repo's factory remains the package source; the platform consumes, it does not fork.

## Non-goals

- **Not** a re-litigation of the monolith-vs-microservices pair — the operator direction
  (2026-08-14) is pluggable-apps-in-one-service with sidecars only on pluggability failure;
  the sibling topology dreams record the full decision trail.
- **Not** a new packaging effort — the engines are already on conda-forge.
- **Not** a fork of the factory's engines — the platform consumes the factory's published conda
  packages only; **`src/platform/` must not import `pyforge.*` station code** as the default
  boundary rule, with the two recorded brownfield carve-outs until their owning stories land:
  `src/platform/ingest/github_projects/*` (eight `pyforge.steward.*` imports) and
  `django-atlas` portal tests (allow-listed `pyforge.steward.dashboard` imports). *(Corrected
  2026-08-14: originally "not owned by this repo's codebase"; the operator's monorepo decision
  places the platform IN this repo at `src/platform/` — the boundary survives as this import
  rule, not a repo wall. Qualified 2026-09-10, Story 48.8 — the absolute ban was knowingly
  false against live code.)*

## Kinships

- [[django-accelerator-framework]] — the host's basis; its activation trigger is this platform.
- [[langflow-django-plugin]] / [[db-gpt-django-plugin]] — the pluggable-app contracts.
- [[enterprise-multi-agent-orchestration]] / [[asgi-multiplexer-monolith]] — the decided
  topology pair; their Realization logs carry the spike evidence and constraints.
- [[enterprise-airgap]] — the air-gap posture this platform inherits.

## Realization log

- **2026-08-14** — Captured and spec'd the same day (spec-python-agent-platform, pyforge-steward)
  as the named subject project the Django/Langflow/DB-GPT family was waiting for. Consolidates
  the operator's four same-day decisions: (1) core infra = PostgreSQL + Redis + K8s only;
  (2) one cookiecutter-django host with FastAPI integration based on
  [[django-accelerator-framework]]; (3) engines as pluggable Django applications, sidecars only
  on pluggability failure; (4) air-gap parity per the enriched source-catalog dreams. Feasibility:
  conda-native co-install solves on py3.12 (373 pkgs); py3.14 blocked solely by langflow-base's
  `bcrypt ==4.0.1` (langflow-feedstock maintenance item). Name chosen by the operator:
  **python-agent-platform**.
- **2026-08-14** — **All three Spec open questions resolved (operator), recorded in spec-python-agent-platform:** (1) first deployment target = Red Hat OCP (strictest-superset image discipline, air-gap exercised where it is real), GKE as the CI portability profile; (2) the platform lives IN this repo at `src/platform/` per the monorepo goal — cookiecutter-django roots there, one new env-scoped pixi feature pins py3.12 until the bcrypt prerequisite clears, and the factory/platform boundary becomes an import rule (published conda packages only, never `pyforge.*`); (3) first render ships on py3.12 with the bcrypt fix running in parallel (upstream passlib-drop ask + runtime-validated langflow-feedstock loosening — upstream main re-verified today still pinning bcrypt==4.0.1) and py3.14 as a release gate. Knock-ons: reusable-cicd-workflows stays parked; pixi-container-image activates when the platform containerizes. The Spec is now decomposition-ready.
- **2026-08-21** — **DB-GPT deviates to Pattern B (sidecar), per AD-14 — and pattern selection becomes a config switch, not a fork.** Story 11-2 hit a real fastapi-pin conflict between `dbgpt-app` and `langflow-base` in the shared environment — no version satisfies both, confirmed live. Full deviation record: [[db-gpt-django-plugin]] Realization log. The "sidecars only on pluggability failure" default (line 29 above) held as designed; Langflow remains on Pattern A. Operator direction: rather than a one-off DB-GPT code path, the platform host gains a per-engine, per-pattern configuration seam (A vs. B) that any future integration reuses and that lets DB-GPT revert to Pattern A later as a config change once upstream resolves the conflict — formalized as an architecture-spine addition via `bmad-correct-course` ahead of Story 11-2's re-scoping.
- **2026-09-09 (fleet readiness pass)** — Body corrected, history kept (`_bmad-output/projects/pyforge-steward/planning-artifacts/research/fleet-readiness-decision-batch-2026-09-09.md`, Class B row stB / § 2.3 **C7**). § *What is real* still asserted "Nothing of the platform itself exists yet — no `src/platform/` tree" in a Dream whose Spec's `surface:` **is** `src/platform/**`; the line is now struck through and dated rather than deleted. Two further staleness findings recorded here rather than edited, because they are contract-shaped and belong to the merge, not to a doc sweep: (1) § *Constraints* still narrates the py3.12 / `bcrypt ==4.0.1` gate that Story 43.6 closed — `[feature.python-agent-platform.dependencies]` pins `python = "3.14.*"` (`pixi.toml:47`); (2) § *Non-goals* states the `pyforge.*` import ban **absolutely** while live code knowingly violates it at two carve-outs — `src/platform/ingest/github_projects/` imports `pyforge.steward.{keys,sync}` at 8 sites and sits outside the import-linter's `root_packages` (`src/platform/pyproject.toml:288-289`), and `django-atlas`'s portal imports `pyforge.steward.dashboard.*` under a test allow-list (`src/platform/tests/test_station_portal_shells.py:113`). Either narrow the rule to the request path or name the two carve-outs; do not leave an absolute that live code contradicts. **Sequencing:** Story 48.8 supersedes `spec-python-agent-platform` into `spec-pyforge-unifying-strategy`, and 48.8 precedes the regeneration drill — a merge that copies text forward would carry these lines into the surviving contract, so 48.8 must be sequenced after, or explicitly include, this correction. Four sibling Specs point `absorbed-into: spec-python-agent-platform` (`spec-asgi-multiplexer-monolith`, `spec-langflow-django-plugin`, `spec-enterprise-multi-agent-orchestration`, `spec-db-gpt-django-plugin`, each at `SPEC.md:5`) and must be retargeted in the same story; `pap:` stays a live id prefix (280 citations across 60 files and four other stations, incl. `scripts/ad_citation_check.py:123-124`) — the merge moves the TEXT, never the namespace. Status unchanged.

## 2026-09-17 — A scratch worktree for one story's work is one command, not five (folded from scratch-worktree-lifecycle)

# A scratch worktree for one story's work is one command, not five

## The Dream

Landing a single story — or drafting a Dream, or any point-in-time task scoped to one story's
worth of work — currently means a human or agent hand-typing the same five-step ritual every
time: `git worktree add <scratch-path> -b <branch> origin/<source-branch>`, do the work, `git
worktree remove <scratch-path>`, and (if the story touched a gitignored Tier-3 feed) manually
`rsync`-mirroring it in and back out because `implementation-artifacts/` never exists in a fresh
worktree. Nothing wraps this. The pattern is right there in this repo's own recent history — a
dozen-plus scratch worktrees created and destroyed by hand in a single session's worth of landing
passes, each one the identical five commands, each one a chance to typo the branch name or forget
the cleanup. `steward workspace start/ls/clean` (or an equivalent verb set) makes this one command
each: open a scratch worktree for a named story, see what's currently open, and prune what's
already merged — the same shape `bmad-loop clean` already gives loop-run worktrees, but for
human/agent-driven point-in-time work instead.

## What it looks like when real

- `steward workspace start <story-or-task-slug> [--from <branch>]` creates a worktree at a
  conventional scratch path, checks out a new branch off the given source (defaulting to
  `origin/main`), and reports the path — replacing the current copy-pasted `git worktree add`
  invocation with one command that can't typo the branch-name/source pairing.
- `steward workspace ls` lists every currently-open scratch worktree this tool created and its
  branch — answering "what did I leave open" without a raw `git worktree list | grep`.
- `steward workspace status [<slug>]` reports, per worktree, what `ls` deliberately does not:
  dirty/clean, ahead/behind its source, and whether its branch has already merged — the health
  check `ls` only gestures at. Kept as its own verb rather than folded into `ls`'s output because
  `ls` should stay a cheap enumeration (no git-status subprocess per worktree) while `status` is
  the one that pays that cost, mirroring `developer-workspace-management`'s own split between
  `ls` and `status` in its source form.
- `steward workspace clean [--merged-only]` removes worktrees whose branch has already merged
  (or, unfiltered, prompts per-worktree) — the same shape as `bmad-loop clean`'s archive-not-delete
  discipline for loop-run worktrees, applied to this tool's own scratch worktrees instead.
- Every verb accepts `--json` for machine-readable output, matching this repo's own established
  convention (`fleet-picture --json`, every detector's `--json`) — `ls`/`status` in particular are
  exactly the kind of output another tool (or a future automated landing pass) would want to
  consume programmatically rather than scrape from text.
- Nothing here reimplements git — every verb is a thin, named wrapper around `git worktree`
  itself, matching Steward's own "hexagonal wrap-never-reimplement" identity.

## What is real

Nothing built yet — this is a fresh `dreamt`-stage capture, motivated by directly observed
repetition rather than speculation. The five-step manual pattern this replaces is the literal
sequence used throughout the current session's own landing passes (create scratch worktree off
`origin/loop/pyforge-<slug>`, merge `origin/main`, do the work, mirror the gitignored Tier-3 feed
in via `rsync` when needed, remove the worktree) — evidence that this gap is live, not
hypothetical, though no incident (unlike [[bmad-switch-scope-enforcement]]'s DW-1-4-2) has yet
resulted from it; it is pure toil, not yet a documented bug.

A sibling org's `developer-workspace-management` dream (`wf-dev-cli`'s `commands/workspace.py`,
1,187 LOC) does a related, much larger thing: MULTI-repo worktree coordination (a "workspace" is
several repos' worktrees, one per registered project, opened together via a generated
`.code-workspace` file and editor launch). That shape doesn't map onto this repo, which is a
single mono-repo — there is no second repo to coordinate, no `.code-workspace` file needed since
the editor already opens the one root. This Dream keeps only the piece that transfers: the
open/list/clean lifecycle for a scratch worktree, scoped to one repo, one branch, one story.

## Whose job this is, and why it isn't Marshal's

Investigated directly, not assumed, because Marshal already owns `marshal init`/`bmad-loop-worktree`
— the closest-looking existing machinery:

- Marshal's own `spec-pyforge-marshal/SPEC.md` CAP-1 contract is scoped, in its own words, to
  "an isolated... place for a **loop** to run" — every success criterion (marker/symlink
  agreement, Tier-3 backlink, teardown refusing on uncommitted work) is phrased around loop-run
  isolation specifically, never a general story-scoped developer worktree.
  `marshal init <slug>` creates exactly ONE worktree per station slug, at a fixed path
  (`<loop-home-root>/<slug>`), on a fixed branch (`loop/<slug>`) — there is no notion of "one
  more, for this specific story, then discard it."
- `cli/init.py`'s own module docstring explicitly declines to generalize: "no legacy sibling-repo
  layout (the spec's own Boundaries & Constraints — do not reinvent the sibling-repo layout)."
  Marshal has already, deliberately, drawn this line.
- Steward's own `provision.py` disclaims worktree creation ("`marshal init`... it never
  provisions") — but that disclaim is scoped to NOT duplicating Marshal's LOOP-home machinery,
  not a blanket refusal of worktree creation for a different purpose. Steward's own Dream is "the
  estate the factory stands on" — developer/operator ergonomics broadly — and this is squarely
  that: a human or agent's own point-in-time workspace, not a loop's.

## Constraints

- **Never touch a loop-run worktree.** This tool's scratch worktrees and Marshal's loop homes
  are different lifecycles at different paths; this Dream must not read, list, or clean anything
  under Marshal's `<loop-home-root>/<slug>` paths.
- **Wrap, never reimplement.** Every verb is a named `git worktree` invocation plus bookkeeping —
  no custom git-plumbing logic that could drift from git's own semantics.
- **A scratch worktree that touches a BMAD project should verify its context**, not assume it —
  see Kinships below.

## Non-goals

- **Not multi-repo coordination.** No `.code-workspace` file, no `clone-repos`, no notion of a
  "project" spanning several git repositories — this repo is a mono-repo and stays one.
- **Not automatic editor launch.** `workspace start` reports a path; opening it in an editor is
  the caller's own next step, same as any `git worktree add` today.
- **Not a replacement for `bmad-loop clean`** — that tool's archive-not-delete discipline for
  loop-run worktrees is untouched and out of scope here.

See "Full feature audit" below for the per-feature reasoning behind these and every other
capability the source dream carried that this one doesn't.

## Full feature audit against `developer-workspace-management`

Every verb the sibling org's dream names, and this Dream's disposition on each — so a future
reader can decide whether to include or enhance any of the omitted ones without reconstructing
this audit by hand:

| Source feature | Disposition | Why |
|---|---|---|
| `workspace start {feature}` (multi-repo) | **Included, narrowed** | Kept, scoped to one repo — no second repo exists here to coordinate. |
| `.code-workspace` file generation | **Omitted** | No second repo to open together; the editor already opens this repo's one root. |
| Auto-open editor | **Omitted** | Keeps the verb scriptable/composable rather than assuming an interactive editor session — same reasoning as `workspace open` below. |
| `workspace add` (add a repo to an existing workspace) | **Omitted** | No multi-repo "workspace" concept exists here to add a repo *to*. |
| `workspace rm` (remove a repo from a workspace) | **Omitted** | Same reasoning as `add`. |
| `workspace clean` | **Included** | `workspace clean [--merged-only]`. |
| `workspace ls` | **Included** | `workspace ls`. |
| `workspace status` (parallel git-health checks) | **Included** (2026-08-14 audit) | Was folded into `ls`'s description in the first draft, undersold as a result; now its own verb — see "What it looks like when real." |
| `workspace open` (reopen editor) | **Omitted** | Same reasoning as auto-open — this tool reports paths, not opens editors. |
| `workspace update` (sync/update across repos) | **Omitted, not ruled out** | No PyForge equivalent identified yet. In single-repo form this would mean "fast-forward the scratch branch from its source" — plausible and useful, but unlike `start`/`ls`/`clean`/`status` it doesn't map onto anything directly observed this session, so it's left as a genuine open question rather than silently dropped. |
| `workspace clone-repos` | **Omitted** | Mono-repo — nothing to clone. |
| JSON output | **Included** (2026-08-14 audit) | Missing from the first draft despite matching this repo's own strong `--json`-everywhere convention; now every verb. |
| `pyforge.toml [projects]` registry | **Omitted** | No config file of this shape exists or is needed for a single mono-repo; see [[developer-machine-bootstrap]]'s own audit for the adjacent question of whether *any* `pyforge.toml`-equivalent belongs in this repo. |
| `argcomplete` tab completion | **Omitted, unverified** | No PyForge CLI (checked: `fleet-picture`, the detectors, `bmad-switch`) currently registers tab completion — adding it here would set a repo-wide precedent this one Dream shouldn't decide unilaterally. |

## Kinships

[[bmad-switch-scope-enforcement]] (a scratch worktree opened against a specific BMAD project is
exactly the caller [[bmad-switch-scope-enforcement]]'s `verify_scope` primitive was designed for —
cross-station kinship, Marshal's mechanism called from a Steward-owned verb, not a merge) ·
[[pyforge-steward]] (the estate; this Dream's natural home per steward's own developer-ergonomics
identity) · [[bmad-module-provisioning]] (the investigative-rigor precedent this Dream's
"whose job" section follows — ruling a nearby station out on its own documented boundaries rather
than by default)

## Realization log

- **2026-08-14** — Dream captured, alongside [[developer-machine-bootstrap]] and
  [[bmad-switch-scope-enforcement]], while evaluating a sibling org's dream catalog for PyForge
  fit. Scoped down hard from the source dream's multi-repo `.code-workspace` shape to a
  single-repo scratch-worktree lifecycle, grounded in this session's own directly-observed
  repetition (a dozen-plus hand-run `git worktree add`/`remove` cycles across landing passes, no
  tool wrapping any of it). Ownership investigated rather than assumed: Marshal's `marshal init`
  is explicitly loop-home-scoped (its CAP-1 contract's own words) and its own docstring declines
  to generalize ("do not reinvent the sibling-repo layout"); assigned to Steward as the
  developer-ergonomics station whose disclaim of loop-worktree creation was scoped to avoiding
  duplication of Marshal's machinery, not a refusal of worktree tooling generally.

- **2026-08-14 (same day)** — Feature-parity audit against the source dream, requested after the
  initial capture, found `workspace status` and JSON output silently undersold rather than
  deliberately excluded; both folded in above. Every other source feature now carries an explicit
  disposition in "Full feature audit" rather than living only in a conversation transcript.

- **2026-08-14** — Spec authored (spec-scratch-worktree-lifecycle, pyforge-steward) by the
  2026-08-14 dream-backlog audit: workspace start/ls/status/clean over git worktree,
  own-worktrees-only bookkeeping, archive-not-delete clean.

## 2026-09-17 — A dashboard can be handed to the company without being rebuilt (folded from secure-live-dashboards)

# A dashboard can be handed to the company without being rebuilt

## The Dream

Someone builds a Vizro board that answers a real question. Then it has to leave the laptop —
and today that is where it stops, because everything that makes it safe to hand to a company
is missing and none of it is dashboard work: who is looking at it, which rows they may see,
what they did, how it runs behind the corporate proxy, and what happens when someone
bypasses the UI and calls the download endpoint directly.

The dream is that this second half already exists as a **pattern any dashboard in the estate
adopts**, not as a thing each dashboard reinvents. Atlas's board is the first adopter and the
proof; it is not the subject. A second dashboard should reach production by declaring which
column carries access and which header carries identity — not by rewriting an audit schema, a
container stack, and a CI security suite.

## What it looks like when real

- A dashboard gains row-level isolation by naming its access column and its proxy headers.
  No dashboard writes its own filtering pipeline.
- The master dataset is cached once, server-side, and shared across concurrent users; the
  role-filtered slice is computed **per request and never written back to the shared cache**.
  Two users at once produce one upstream fetch, not two, and never each other's rows.
- A viewer cannot see an admin page in the DOM at all — the navigation tree is built from
  the caller's role, not hidden with CSS.
- Every load, filter, navigation and export lands in an audit trail with the row count, not
  merely the fact that something happened.
- Someone who bypasses the UI and posts directly to a restricted download endpoint is
  refused **server-side**, logged as critical, and announced to a SIEM/Slack/Teams webhook —
  the front-end absence of a button is never the control.
- The same stack runs against SQLite on a laptop and PostgreSQL in production by changing one
  connection string, so the security boundaries are exercised in development rather than
  first met in production.
- Exports can be delivered encrypted, and the toggle is configuration rather than a fork.
- The security boundaries are asserted by tests that mock different corporate identities and
  prove isolation holds — and those tests run on every push, against an in-memory database,
  before a merge is allowed.
- **The same Vizro board can also be published as a free static site on GitHub Pages** — its
  Plotly components exported to HTML, assembled into a responsive grid, rebuilt by CI — for the
  case where the audience is everyone and there is nothing to isolate. One dashboard
  definition, two delivery modes, and **choosing a mode is choosing a security posture, not a
  hosting preference**: the static mode ships its data to the browser, so a board that has
  declared role isolation cannot be delivered that way.

## What is real

- **Both delivery modes exist as intake material.** The hosted one is the full blueprint
  below; the static one is a Vizro→GitHub Pages workaround
  (`docs/intake/secure-live-dashboards/vizro-static-github-pages-workaround.md`) — export
  `vm.Graph(figure=...)` components via `fig.to_html(full_html=False, include_plotlyjs='cdn')`,
  inject into a responsive grid template, and have GitHub Actions publish to `gh-pages`, with
  optional client-side filtering through `Plotly.react()`.
- **The full blueprint exists** as intake material: system integration and token lifecycle,
  the two-step RLS pipeline (global cache → per-request slice), the audit schema
  (`id`, `timestamp`, `username`, `role`, `action_description`, `row_count`), webhook alerting,
  role-gated and optionally Fernet-encrypted CSV export, the four-service Compose stack
  (app / Postgres / Redis / backup) behind an Nginx edge, the corporate palette, the pytest
  security suite, and GitHub Actions + GitLab CI pipelines.
- **Vizro is already in this repo and already load-bearing.** `pyforge-atlas` ships a
  BSL-driven Vizro dashboard (`pyforge/atlas/dashboard/app.py`) with a `dashboard-dryrun`
  gate and a `query_vizro_ai` MCP tool. This Dream does not introduce Vizro; it makes what is
  already here shippable to other people.
- **Steward already owns the neighbouring surfaces.** `spec-unified-container` (the one-image
  Guild build), `spec-enterprise-airgap`, and the `keys` credential surface are the same
  estate this pattern deploys into — including a live secrets-scan gate
  (`scripts/container-gates`) that already refuses to bake credentials into an image.

## Why Steward, and why a pattern

The blueprint is roughly five parts security and infrastructure to one part dashboard: token
lifecycle, identity from proxy headers, row isolation, audit persistence, webhook alerting,
export gating and encryption, WSGI topology, container orchestration, TLS and subnet policy,
and a CI security suite. Steward is the station that *"provisions the engines the factory runs
on, deploys the services it ships, holds the keys that guard it"* — Vizro is the thing being
secured here, not the work being done.

And a pattern rather than an application, because the second dashboard is where the value
lands. A one-off hardening of one board leaves the next one facing the same wall.

## Open questions

- **Where does the pattern live?** A `steward` subcommand that scaffolds and verifies, a
  library the dashboard imports, or a template repository. Each implies a different upgrade
  story when the pattern improves — and an adopter that has diverged is the case that matters.
- **How much does the pattern own versus assert?** It could *provide* the RLS pipeline and
  audit writer, or it could *verify* that a dashboard has an acceptable one. The first is
  reusable and rigid; the second tolerates dashboards that already made their own choices.
- **Does the identity model bind to one proxy convention?** The blueprint reads `ROLE_HEADER`
  and `USER_ID_HEADER` from the environment, which is configurable but still assumes headers
  from a trusted reverse proxy. What happens where that assumption does not hold is not
  answered.
- **Is trusting proxy headers acceptable here?** Anything that can reach the app directly can
  forge them, so the pattern's guarantee is only as strong as the network path. Whether that
  needs a defence, or an explicit recorded assumption, is a genuine security decision.
- **Does the audit trail have a retention and access story?** It accumulates every user's
  activity, which makes it both a compliance asset and a privacy liability.
- **Is Redis a requirement or one cache backend?** The blueprint names it for cross-worker
  shared state; whether the pattern mandates it or treats it as pluggable changes the floor
  for a small adopter.

## Non-goals

- Not a replacement for Atlas's dashboard, and not a second Vizro application. Atlas's board
  is the first adopter and the proof.
- Not an authentication system. The pattern consumes an identity that a corporate proxy has
  already established; it never authenticates a user itself.
- Not a general BI platform. It secures dashboards this estate builds, not arbitrary
  third-party analytics.
- Not a decision, here, about how the pattern is packaged or how much it owns — those are the
  open questions above and belong to the Spec and architecture phases.

## Realization log

- **2026-08-09** — Seeded from a complete, externally-authored blueprint (role-based live
  dashboard architecture: RLS, audit, webhooks, encrypted export, Compose/Nginx stack,
  security CI). Operator chose `owner: steward` over `atlas` on the reasoning above, and
  scoped it as a **reusable pattern** other dashboards adopt rather than a hardening of the
  existing board or a standalone system.
- **2026-08-09** — Spec produced (`bmad-spec`), then architecture (`bmad-architecture`):
  the pattern is a **library in the request path plus a subcommand around it**, split on the
  process boundary; the library provides, the subcommand verifies; verification is Steward's,
  with a carve-out to Doctor for verdicts on Steward's own implementation.
- **2026-08-09** — Second adopter named, and it changed the pattern: Herald's
  `spec-herald-moments-2-4-live-backend` **adopts this rather than building its own backend**,
  which answered its "where does a persistent Herald backend run, and under whose operational
  ownership" question with *Steward's perimeter*. Because Herald commits to no framework,
  the pattern was un-bound from Vizro (binds at the WSGI/request layer instead); because
  Herald needs a CI webhook receiver, machine callers gained an HMAC-proof path that never
  grants a human role. Marshal's fleet board is a **candidate** — the fit is the estate's
  strongest, since `docs/dashboard/data.js` is already keyed by station — but it needs its
  own Dream, since `spec-factory-console` owns that board and is already realized.
- **2026-08-09** — Second delivery mode added: the static Vizro→GitHub Pages path. It is
  **not** a cheaper way to ship the same board — its client-side filtering embeds every
  role's rows in the page, so the two modes are a per-dashboard choice of security posture.
  This is why Marshal wants an *alternate* live board rather than a secured static one.
- **2026-09-09 (fleet readiness pass)** — **Built, not adopted** (`_bmad-output/projects/pyforge-steward/planning-artifacts/research/fleet-readiness-decision-batch-2026-09-09.md`, rows stB-B6 / stB-E3 / § 2.3 **C15**). Epic 9 is 7/7 `done`, and of the nine modules under `pyforge/steward/dashboard/` only `cache`, `filtering` and `declarations` have any consumer outside the package — all in `django-atlas/src/django_atlas_portal/board.py:17-20`, over a **5-row in-process fixture** (`board.py:28-36`). `middleware`, `audit`, `views`, `navigation`, `models`, `export` have **zero** consumers. `pyforge.steward.dashboard` is in no `INSTALLED_APPS` (`src/platform/config/settings/base.py` has zero `dashboard` matches), so `AuditEntry` (`models.py:43`, `migrations/0001_initial.py`) has no table in any running deployment and Story 9.3's promise — "every load, filter, navigation and export lands in an audit trail" — is unexercised. **Vessel: Story 49.4, as one decision** — if 49.4 mounts Atlas's real Vizro board on the host it installs `pyforge.steward.dashboard` and routes the board's loads through `audit` + `export`; if 49.4 instead rewrites CAP-7's criterion to name the fixture, this Dream's Django half is rewritten as deferred in the same act. Accuracy note: `convergence.md:38,:129`'s "never adopted" is corrected to "adopted at fixture grade (`django-atlas/board.py:17-20`); the real Vizro board (`pyforge/atlas/dashboard/app.py`) imports zero steward modules" — the old wording understated what exists and would send an implementer to build a seam that is already there. Status unchanged in this pass.

## 2026-09-17 — The estate hosts its own BMAD catalog, not Claude's public marketplace (folded from self-hosted-bmad-marketplace)

# The estate hosts its own BMAD catalog, not Claude's public marketplace

> **Seed Dream.** Operator asked 2026-09-14 to capture "what you would still invent"
> after the suite on A is fully wielded: a self-hosted App Store. Live org
> inventory the same day (bmad-code-org, openteams-ai, nebari-dev,
> ownyourintelligence.ai) is recorded below so later research and `bmad-spec`
> do not re-discover it from chat. Scribe recall that morning:
> `scribe recall "self-hosted BMAD marketplace Hub Layer 3 labs" --mode planning`
> → **no grounded answer** — no prior team decision or Dream exists.

## The Dream

The estate points installers and agent harnesses at **our** module and skill
catalog — air-gapped if need be — and reviews what we publish. Claude's public
plugin marketplace and github.com are optional upstreams, not the only index.

A self-hosted App Store, in the shape that already exists: fork or mirror
`bmad-plugins-marketplace`, put `registry/` on internal git or object storage,
point the installer and Claude/Codex `extraKnownMarketplaces` at that clone,
use Builder / module-template (and SKF) as the publish path, add trust review
of our own.

What the org still does not ship — and this Dream names as the product — is a
hosted browse/buy UI, an air-gap index, billing, and Hub Layer 3. Those are
**three different SKUs**. Mixing them is how Hub LC-3 got bundled with
"Desktop/Web Application." Keep them distinct.

## Why now

Full BMAD-suite integration on A is done (steward Epics 46 and 47 `done`,
adoption register 13/13 `wield`). `spec-bmad-suite-lifecycle` still records
**"The whole labs marketplace"** as a non-goal of *that* chain — skill-by-skill
labs, never the store. Hub Launch (CAP-1..4) still parks **Skills / Agent
Marketplace** as later-cap **LC-3**. Air-gap cannot depend on github.com plus
Claude's public marketplace. This Dream is the later product those two
contracts deferred, not a reopen of either.

## Three SKUs (conclusion — do not collapse)

| SKU | Artifact | Reuse | Still invent |
|---|---|---|---|
| **A — BMAD module/skill catalog** | YAML registry + `npx bmad-method install` + Claude/Codex `extraKnownMarketplaces` | Fork/mirror [bmad-plugins-marketplace](https://github.com/bmad-code-org/bmad-plugins-marketplace); Builder + [bmad-module-template](https://github.com/bmad-code-org/bmad-module-template) + SKF as publish; [bmad-plugins](https://github.com/bmad-code-org/bmad-plugins) as the public Claude/Codex shape | Trust review of our own; air-gap **YAML** index; browse UI if we want more than a git tree |
| **B — Claude skill registry** (optional second face) | Claude Code skill dirs | Consume [nebari-dev/skillsctl](https://github.com/nebari-dev/skillsctl) (`explore` / `install` / `publish`, ConnectRPC + SQLite + OIDC). Kin to SKF, not an adoption | Point it at an internal clone; steward/object-storage wiring. Do not mint a second registry |
| **C — Hub Layer 3** | Ops / Cogs / Frames / Guards across independent Hubs; Tracks stay home | Vocabulary from the whitepaper / field guide; Frame Spec v0.2; nebari-frames as a *pattern*; [nebari-catalog-pack](https://github.com/nebari-dev/nebari-catalog-pack) + Harbor + nebi for **OCI packs** | The four-class marketplace, billing, inter-Hub exchange. Still **thesis** upstream (field guide 2026-08-18) |

**v1 default candidate (not chosen):** SKU A only. B is a later face. C stays
on Hub `later-caps.md` LC-3 until someone hoists it.

## What is real (measured 2026-09-14, not remembered)

### On A

- No hosted App Store. The suite **consumes and authors** catalogs.
- `spec-bmad-suite-lifecycle` non-goal: "The whole labs marketplace."
- `spec-intelligence-hub` Launch non-goal: marketplace / Desktop-Web App;
  LC-3 is adopt-anytime, not forbidden, not Launch.
- Scribe: no plugin packaging until a second consumer repo.
- Object storage is a **consumed** kind (`docs/dreams/platform-object-storage-kind.md`
  realized; steward Epic 50). A YAML or tarball index may live there. We do
  not become the operator of a fourth infra kind.
- `bmad-builder` is already wielded (`steward provision --module bmb`).
- `bmad-module-template` is authoring-only (steward 52.1 / [[suite-scaffold-and-mybmad-sidecar]]).
- MyBMAD is a **sprint GPS sidecar**, never a store (`spec-bmad-suite-lifecycle`
  and 52.1). [bmad-method-ui](https://github.com/bmad-code-org/bmad-method-ui)
  is the same class.

### bmad-code-org (live `gh repo list` 2026-09-14)

| Repo | Role |
|---|---|
| [bmad-plugins-marketplace](https://github.com/bmad-code-org/bmad-plugins-marketplace) | Official YAML registry, schema, trust tiers, PR submit, Claude `extraKnownMarketplaces`. Index at check time: **3 modules** |
| [bmad-plugins](https://github.com/bmad-code-org/bmad-plugins) | Claude + Codex plugin marketplace (`bmad-method` + `bmad-toolbox`) |
| [bmad-builder](https://github.com/bmad-code-org/bmad-builder) | Author / validate / distribute |
| [bmad-module-template](https://github.com/bmad-code-org/bmad-module-template) | Scaffold + `marketplace.json` |
| [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) | `npx bmad-method install` / `--custom-content` |
| [bmad-method-ui](https://github.com/bmad-code-org/bmad-method-ui) | VS Code + MyBMAD `web/` — not a store |

Outside the org, still relevant: SKF (`armelhbobdad/bmad-module-skill-forge`);
labs (`bmad-labs/skills`). `bmad-automator` is archived.

### ownyourintelligence.ai (field guide, fetched 2026-09-14)

A field guide, not a product. Distils the OpenTeams whitepaper *The Distributed
AI Economy* (Oliphant, Rev 9; canonical git
[openteams-ai/inthub-whitepaper](https://github.com/openteams-ai/inthub-whitepaper)
tag `v9` — cite that, never a PDF URL alone). Four traded classes: Ops, Cogs,
Frames, Guards. Tracks stay home.

Its own maturity ledger (site audit date **2026-08-18**, still the live copy
today) puts **“public marketplace” under thesis**. Nearest live analogue named
there: nebari.dev “Community hub (coming soon).” Collab Desktop is listed as
**exists** on `openteams.com` — that is the Desktop/Web Application
`spec-intelligence-hub` already refused to rebuild.

Leverage: vocabulary and “Tracks stay home.” Not a registry, installer, or
billing system. Do not endorse or market OpenTeams.

### openteams-ai (live `gh repo list` 2026-09-14)

No store. Protocols and distribution only.

| Repo | What it is | For this product |
|---|---|---|
| [frame-spec](https://github.com/openteams-ai/frame-spec) | Frame markdown + YAML (v0.2). No registry. RB-1: no LICENSE file and no git tag as of 2026-09-09 | Already used as git Frames (Hub CAP-2). Wrong artifact for BMAD modules. In-repo four-field preflight only — do not bind ACs to `tools/validate_frames.py` |
| [inthub-whitepaper](https://github.com/openteams-ai/inthub-whitepaper) | Rev 9 source of record | Cite by tag; do not reproduce |
| [apollo-capabilities](https://github.com/openteams-ai/apollo-capabilities) | Community Apollo bits as **OCI via nebi** | Same shape as conda/OCI publish, not `extraKnownMarketplaces` |
| checkmaite / datamaite / modelmaite | MAITE wrappers | Unrelated |
| POST Python / `pp*` | SciPy rebuild | Unrelated |

### nebari-dev (live `gh repo list` 2026-09-14)

This is the leverage, and it is **three different products**. Hub Dream RB-3
(2026-09-09) already mapped most of this; today's check confirms it still holds.

**Closest to a skill App Store — [skillsctl](https://github.com/nebari-dev/skillsctl)**
(Apache-2.0, last push 2026-08-26). CLI + ConnectRPC registry + SQLite BLOB
store + OIDC + `explore` / `install` / `publish` for **Claude Code skills**.
Docs: https://packs.nebari.dev/skillsctl/. Local backend: `DEV_MODE=true go run
./backend/cmd/server` on `:8080`. Hub research: “kin to SKF, not an adoption.”
README still says it **ships as the Claude Code skill registry**.

**Successor investment — [nebari-frames](https://github.com/nebari-dev/nebari-frames)**
(beta, Apache-2.0, Helm `oci://quay.io/nebari/charts/nebari-frames`). Hosted UI
+ CLI + MCP for **Frames** (context slots, inheritance, RBAC). README:
borrowed registry foundations from skillsctl; **new work goes here**.
SQLite single-writer, `replicaCount: 1` — a fourth infra kind, already parked
(Hub LC-2 / B9; git is our Frame store). Wrong artifact for BMAD modules.

**Marketplace-in-miniature for packs, not agents**

- [nebari-catalog-pack](https://github.com/nebari-dev/nebari-catalog-pack) —
  browses an **OCI** pack registry and installs packs into GitOps as ArgoCD
  Apps. Hub Dream: “the marketplace in miniature.”
- [software-pack-dashboard](https://github.com/nebari-dev/software-pack-dashboard)
  — running list of Nebari software packs.
- [nebi](https://github.com/nebari-dev/nebi) — OCI / pixi publish. Live scope
  is environment management; the paper’s larger “package Frames/Cogs/Ops/Guards
  across Hubs” role remains roadmap.
- [harbor-pack](https://github.com/nebari-dev/harbor-pack) — Harbor; air-gap
  **container** registry, not a BMAD YAML index.

**Do not reuse as the BMAD store**

- [collab-hub-pack](https://github.com/nebari-dev/collab-hub-pack) — Collab API
  (Frames store on fs / S3 / Postgres). Confirms the Desktop/Web Application
  non-goal — it exists upstream.
- [nebari-landing](https://github.com/nebari-dev/nebari-landing) /
  [apps-pack](https://github.com/nebari-dev/apps-pack) — can *host* a UI on the
  cluster; they are not a catalog.

## What we reuse vs invent

**Reuse (SKU A)**

1. Fork or mirror `bmad-plugins-marketplace` (schema, trust tiers, PR submit).
2. Host `registry/` on internal git **or** the consumed object-storage kind.
3. Point `bmad-method install` / `--custom-content` and Claude/Codex
   `extraKnownMarketplaces` at that clone.
4. Publish via Builder + module-template + SKF (already wielded / authoring-only).
5. Trust review of **our** listings — the public marketplace's tiers are a
   starting vocabulary, not a delegation of review.

**Invent (the product gap)**

1. Hosted browse / install UI — if v1 is more than a git tree. Not MyBMAD,
   not Collab, not nebari-frames.
2. Air-gap **YAML** index (object storage or git bundle). Harbor/catalog-pack
   cover OCI packs, not this schema.
3. Billing — candidate **non-goal for v1** (open question).
4. Hub Layer 3 (SKU C) — still thesis; not this Dream's v1 unless hoisted.

## Constraints

- Owner **steward** (suite install, object storage, Hub later-caps).
- AD-1: PostgreSQL + Redis + Kubernetes. Object storage is consumed, not
  self-hosted in Helm. **Do not** stand up skillsctl or nebari-frames SQLite
  as a fourth kind we operate.
- Do not replace Foundry with Nebari. Do not replace `conda-forge-expert`.
- Do not endorse or market OpenTeams. Distil; do not reproduce the whitepaper
  or commit its PDF.
- Do not rebuild Collab / Desktop-Web Application. MyBMAD stays a sidecar.
- Do not flip Epic 44 `blocked` keys or unpark 44.4 / 44.5 / 44.6.
- Foundry-product Dreams after 54.5 are authored on B. This is **A-only**
  (factory / suite / Hub).
- Suite-lifecycle's "whole labs marketplace" non-goal still holds **for that
  Spec**. This Dream is the later product, not a silent drop of that line.
- No station story and no ledger row until open questions close and
  `bmad-spec` (or a hand stub that then re-derives) settles the contract.

## Non-goals

- Reminting Hub CAP-1..4 or Launch.
- Dumping the whole labs marketplace into `.claude/skills/` (CAP-6 consent
  list stays).
- Becoming operator of a fifth infra kind.
- Folding `src/shared/packages/` (44.4 parked).
- First-install on B / P18.
- Replacing conda-forge-expert.
- Endorsing the OpenTeams store or calling Layer 3 "the OpenTeams marketplace"
  (the field guide de-branded it).
- Binding acceptance criteria to `frame-spec`'s unlicensed validator.
- Shipping billing, four-class exchange, or Collab in v1 unless an open
  question is answered that way.

## Open questions for the Spec

Answered 2026-09-15. Recorded in § *Operator rulings* below. They bind the
Spec re-derive. The Dream is `specified` only after that Spec is `ready`.

1. **v1 SKU** — A only, or A plus a consumed skillsctl face (B) in the same
   contract?
2. **Browse UI in v1** — git + `extraKnownMarketplaces` is enough, or do we
   invent a hosted browse/install surface (and where does it run)?
3. **Registry home** — internal git, object storage, conda channel, or a
   switchable set?
4. **Fork vs mirror** of `bmad-plugins-marketplace` — and do we carry their
   public index or start empty?
5. **Trust review** — who reviews our listings, and do we reuse their trust
   tiers or write our own?
6. **Billing** — non-goal for v1, or a named later-cap on *this* Spec?
7. **Layer 3 / Frames** — hoist the whitepaper marketplace, or only estate
   Frame list/share/add on the same rails?

## Operator rulings (accepted 2026-09-15)

Operator approved the session plan. Short names from the seed stay; each is
defined in prose here.

**SKU A** = our BMAD module catalog (YAML the installer already understands).
**SKU B** = a Claude Code skill store (`skillsctl`). **SKU C / Layer 3** =
buying and selling Frames, Cogs, Ops, Guards across independent Hubs, plus
billing. **LC-2** = Hub's parked "Frame registry." **LC-3** = Hub's parked
"skills / agent marketplace" ticket (this Dream owns the BMAD-catalog half).

1. **v1 is our BMAD catalog plus estate Frames on the same rails.** Not the
   Claude-skill store. That store gets an empty *source slot* so it can plug
   in later without a rewrite.

2. **A thin browse list in v1.** Operators can read the catalog (modules and
   Frames, trust tier, link or install hint). Not a click-to-install App
   Store. Not MyBMAD, Collab Desktop, or Nebari's Frames website. Install
   still uses `bmad-method install` / pixi.

3. **Git is where listings are edited. Shipping is a config switch.**
   Default ship path: a small pixi/conda package on the channel we already
   use (SelfExplainML locally; Artifactory when air-gapped). Object storage
   and a git bundle / tarball are extra backends you can turn on. Adding a
   backend later is a plugin, not a new product.

4. **Our repo, their file format. Not an automatic mirror.** Start with no
   community modules. We may point at official modules we already wield.
   Their public catalog is an optional *source plugin*, default off. The
   2026-09-14 "three modules" count is stale — do not bake in a number.

5. **Steward reviews our list.** Reuse their tier *names*: Unverified
   (validator passed), Community Reviewed (steward approved our PR), BMad
   Certified (operator endorsed, or already in the wielded suite). Their
   team does not review us. Every listing names which *source* produced it.

6. **No billing on this Spec.**

7. **No Layer 3.** Frame list / share / add-as-a-reviewed-git-listing is in
   (Hub LC-2 is done here). Frame files stay under `docs/foundry/frames/`.
   Do not stand up Nebari Frames or trade with other Hubs.

Creating a new GitHub repo for the catalog still needs operator confirm at
that story. Do not flip Epic 44 `blocked` keys.

## Kinships

[[intelligence-hub]] (Layer 3 / LC-3; Desktop/Web Application stays a
non-goal; Frames stay git) · [[bmad-suite-lifecycle]] ("whole labs
marketplace" non-goal of *that* chain) · [[bmad-suite-channel-product]]
(private channel as a marketplace in miniature) ·
[[suite-scaffold-and-mybmad-sidecar]] (template is publish path; MyBMAD is
not the store) · [[platform-object-storage-kind]] (air-gap index blob, if
chosen) · [[pyforge-steward]] (owner) · [[pyforge-unifying-strategy]]
(estate; do not re-decide the platform shape)

## Realization log

- **2026-09-14** — Seeded after the operator asked to capture "what you would
  still invent" and then to inventory openteams-ai, nebari-dev, and
  ownyourintelligence.ai before research/`bmad-spec`. Live `gh repo list` on
  both orgs + field-guide fetch the same day. Conclusion: none of those three
  surfaces ships a self-hosted BMAD App Store; skillsctl / catalog-pack /
  Harbor / nebi are optional later faces; Layer 3 remains thesis; Collab
  exists and stays a non-goal. Scribe planning recall: no grounded prior
  answer. Next act: `bmad-spec` under steward once the open questions close;
  until then the stub Spec is the chain link only (`status: draft`, Dream
  stays `dreamt`).
- **2026-09-15** — Operator approved Q1–7 (thin browse; git to edit; conda /
  Artifactory default ship backend; object storage and bundles as plugins;
  Frames list/share on the same rails; no Layer 3; no billing). Spec `ready`.
  Steward Epic **60** (60.1–60.4 `backlog`) is the marshal dispatch home.
  Dream `dreamt` → `specified`.

## 2026-09-17 — Module-template stays an authoring tool; mybmad joins as a sidecar, never the console (folded from suite-scaffold-and-mybmad-sidecar)

# Module-template stays an authoring tool; mybmad joins as a sidecar, never the console

## The Dream

The 2026-09-06 suite register left two members at `skip`: `bmad-module-template`
(catalog only) and `mybmad-dashboard` (launcher present, out of the platform).
The campaign now wants both **wielded** — but not the way a module or a
console is wielded.

1. **module-template is an authoring tool.** Steward already authors modules
   through `bmad-builder` beside skill-forge. The template is the scaffold that
   path consumes. It is never `steward provision --module`'d into
   `.claude/skills/`. A placeholder LICENSE is not a reason to copy it into
   the live skill tree.
2. **mybmad is an opt-in sidecar on the estate plane.** Same PostgreSQL as
   the host, **own schema** (`mybmad`). Same Keycloak/OIDC as `/console/`.
   It does not replace `/console/`. `src/platform/` must not grow a second
   login — mybmad is a client of the existing IdP, not a new password store.

## Why mybmad is not the console — estate contract (2026-09-13)

`/console/` is the django-pyforge host. mybmad is a Next.js sidecar, not that
host. Operator ruling: **use our Postgres and our auth; give mybmad its own
schema.**

- **Postgres:** the platform (or BYO) cluster. Prisma `DATABASE_URL` sets
  `schema=mybmad` (or equivalent `search_path`). Liquibase/Django stay on
  their schema. Never a second cluster as the wielded path; never Prisma
  tables in `public` next to Django.
- **Auth:** the same Keycloak/OIDC plane (`COMPONENT_OIDC_*`). No Better Auth
  email/password as the estate login. No second IdP and no new login views
  under `src/platform/`. A Keycloak client for the sidecar is configuration,
  not a second plane.
- **Not `/console/`:** no mount, no replacing Wagtail. `retired-console-check`
  stays green.

The conda launcher's local `pg_ctl` + Better Auth remains a **dev fallback**
when the estate cluster is absent — not the wielded register path.

## Kinships

- `docs/dreams/bmad-suite-lifecycle.md` / `spec-bmad-suite-lifecycle` CAP-1
  (register rows 11 and 13; 2026-09-06 skip verdict)
- `spec-bmad-suite-channel-product` (catalog, not wire-everything)
- `bmad-dashboard` row 12 (opt-in, never `/console/`)
- pap host ADs: one identity plane, `retired-console-check`

## What it looks like when real

The adoption register records row 11 as **wield (authoring tool only)** and
row 13 as **wield (sidecar on estate Postgres + OIDC, schema `mybmad`)**.
`mybmad` is not `/console/` and not a PR gate. The host **shows** it in
django-pyforge chrome (switcher / embed) after the same OIDC session, as a
surface — not station nine. Stations keep talking through `station_port`;
they do not import mybmad. `bmad-spec` re-derives the lifecycle Spec so
Non-goals name this consume contract, not a skip.

## Realization log

- **2026-09-13** — Minted Story 52.1. Operator locked the bridge: same
  PostgreSQL, schema `mybmad`; same Keycloak/OIDC; no second login in
  `src/platform/`; not `/console/`.

## 2026-09-17 — One container, eight stations (folded from unified-container)

# One container, eight stations

## The Dream

All of PyForge — the eight stations, not just their planning artifacts — eventually lives in
a single Docker/Podman container. One image, one boot, the whole Guild available: Marshal
orchestrating, Atlas surfacing intelligence, Warden gating, Mason packaging, Doctor
diagnosing, Herald proclaiming, Scribe remembering, Steward provisioning. Shipping the
factory itself as a containerized solution, not just running it from a checked-out repo.

Unifying eight stations into one deployable boundary is also a forcing function: it only
works cleanly if the stations share a coherent architecture to begin with. Today (2026-08-02)
Atlas, Herald, Mason, and Marshal were each consolidated from multiple independent
brief/PRD/architecture/Spec chains — some with genuinely different tech-stack paradigms per
satellite — down to one chain per station. That consolidation is a precursor to this Dream,
not a coincidence: a single container boundary is a much saner thing to design against eight
coherent per-station architectures than against a scattered set of independently-paradigmed
satellite chains.

## What it looks like when real

- One `docker build` / `podman build` produces an image containing all 8 stations' installed
  packages (`src/shared/packages/pyforge-*`), wired the way `marshal init`/`genesis` already
  wire a bare-metal install today.
- A single entrypoint (likely `marshal`, since it's already "one composed surface" per
  [[one-front-door]]) can reach every station's CLI surface from inside the container.
- Whatever currently assumes a full git checkout + pixi environment (loop homes, the
  detector suite, the dashboard) has a containerized equivalent — or an explicit, named
  reason it doesn't need one.

## What is real

Nothing built yet. This is a `dreamt`-stage placeholder, captured explicitly to hold the idea
until the 2026-08-02 station-consolidation work (and its Dream-coverage follow-up) is on
stable ground. Owner assigned to `steward` on the reasoning that containerized deployment is
squarely its stated domain ("the estate the factory stands on — provisioning, deployment,
credential lifecycle") — reconsider if a different station turns out to be the better fit
once this gets pressure-tested via `bmad-spec`.

## Realization log

- **2026-08-02** — Dream captured. User's framing: unifying all 8 stations into one
  container is itself a reason to unify architecture first — directly motivated by the same
  session's PRD/brief/architecture/Spec consolidation across Atlas/Herald/Mason/Marshal.

- **2026-08-10** — **Realized.** Steward Epic 7, "The one-container Guild", is **5/5 done and
  merged**, and `spec-unified-container/SPEC.md` already read `status: shipped`. The Dream's own
  frontmatter had been left at `dreamt` throughout — nobody advanced it as the chain moved,
  which is the exact rot the "no `building` state" rule exists to prevent and which had already
  bitten `pyforge-warden` and `deckcraft` on 2026-07-25. The architecture that shipped resolved
  Q1 as **one lean image**, with `pyforge-factory-full` deferred behind a named trigger ("when
  recipe builds need to run inside the container"); the ASGI stack ships as the
  `pyforge-steward[dashboard]` extra rather than a base dependency, so the container never
  carries it. Evidence: `_bmad-output/projects/pyforge-steward/planning-artifacts/architecture/architecture-pyforge-steward-2026-07-25/ARCHITECTURE-SPINE.md` (AD-1
  through AD-6) and steward's `sprint-status-ledger.yaml` Epic 7.
- **2026-09-09 (fleet readiness pass)** — **Built, not in effect** (`_bmad-output/projects/pyforge-steward/planning-artifacts/research/fleet-readiness-decision-batch-2026-09-09.md`, rows stB-B3/B4/B5/B7 / § 2.3 **C7**). Epic 7 remains 5/5 `done` and the artifacts are real (root `Containerfile`, `.dockerignore`, `scripts/container-gates`, the `pyforge-container` pixi env) — but **the image is built by nothing**: `grep -rn Containerfile .github/workflows/*.yml` matches only `src/platform/Containerfile` and the two sidecar files, `pixi.toml` contains no `docker build` / `podman build`, and the two gate tasks (`pixi.toml:556`, `:569`) appear in **no** workflow. CAP-5 is titled "the image proves itself at build time"; there is no build time. **Vessel: new steward Story 48.10** — a job or pixi task invoked by `pyforge-station-tests.yml` that builds the root `Containerfile` and runs `scripts/container-gates secrets-scan` + `container-volumes` on the result, mirroring `platform-ci.yml:305-375`, landed **before** Story 44.10 closes this repo's CI window. Two of the Spec's four open questions retire as already-decided (`uc:AD-2` one image, `ARCHITECTURE-SPINE.md:1318-1334`; baked checkout at `/pyforge` ratified, `:1291`); Q3/Q4 stay open with the named blocker that **neither Mode question is decidable until something builds the image**. Status unchanged in this pass (the batch approved the finding and the vessel, not a demotion).

## 2026-09-17 — One name, one job — reconciling three vocabularies (folded from vocabulary-one-name-one-job)

# One name, one job — reconciling three vocabularies

> **Seed Dream.** PyForge now speaks three vocabularies at once — BMAD-METHOD's upstream terms,
> our own Lexicon and the artifact statuses derived from it, and the Intelligence Hub / Frame
> vocabulary adopted 2026-09-13. They have never been compared in one pass. This Dream carries
> that comparison into the Dream tier so `bmad-spec` can derive a contract from it. Nothing below
> is an adoption decision.
>
> **Two halves.** *Which vocabulary does this word belong to* (§ What is real) and *what shape do
> we write it in* (§ The shapes). The second half was added 2026-09-14; it is the same rule
> applied to identifiers rather than to words, and it is kept here rather than split into a
> sibling Dream because a status word that is perfectly reconciled is still unreachable if the id
> carrying it cannot be parsed.

## Source

`_bmad-output/projects/pyforge-steward/planning-artifacts/research/technical-vocabulary-three-source-reconciliation-2026-09-14.md`
— the measured three-source pass at `main` `445976e5be` (2026-09-14).

`…/research/technical-identifier-shapes-inventory-2026-09-14.md`
— the identifier-shape sweep, same head, same day; the source for § The shapes.

Every count and quotation in this Dream comes from one of those two; re-verify against them
rather than against this file's prose. **Both measured a dirty working tree** (36 modified or
untracked paths at `445976e5be`) — see the shapes research § 8 for the one place that changes a
result.

## The Dream

The Lexicon already states the rule this Dream wants to make true everywhere:

> **Every noun does exactly one job; every job has exactly one noun.**

Today that rule holds inside the Lexicon's seven nouns and nowhere else. Around them sit four
status vocabularies, of which one is declared; a word that means three different things
(`in-progress`); one job with four names (`done` / `shipped` / `realized` / `review`); and a
value that is our most-used Spec status but is upstream's canonical *illegal* value (`shipped`,
67 live Specs, reset to `backlog` by upstream's own test suite).

The Dream is that a reader — human or agent — can look at any status on any artifact in this
estate and know, without reading code, which vocabulary it belongs to, what act it asserts, and
what it obliges downstream. And that the detectors enforcing it read that vocabulary from one
declared place rather than five hard-coded sets scattered across `board.py`, `chain.py`, and
`status_body_consistency.py`.

The same rule has a second edge. *Every noun does exactly one job* is about meaning; **every
thing is written down exactly one way** is about shape, and the estate satisfies it in one place
and almost nowhere else. A story is named three times in three files and no two spellings are
derivable from each other. A deferred-work id has eleven grammars. The Dream's second half is
that an agent can find the thing it was told about — that a name, once chosen, survives the trip
between `epics.md`, the ledger, the spec folder, a branch, and a sentence of prose.

## What is real

Measured 2026-09-14, not remembered:

- **The Dream ladder is already principled and declared** (`docs/dreams/README.md:63-104`):
  *"each state names the act that completed, never the artifact that proves it"*, with the
  rejected alternatives recorded (`seeded`/`in-deck`/`in-spec`, renamed 2026-07-25) and a
  deliberate refusal of a `building` state. **This is the asset to extend, not replace.**
- **The Spec ladder has no declaration at all** — 8 values across 163 files, of which only
  `extension-point` is defined, and that in the *Dream* README.
- **Our ledger is largely upstream-conformant**, which the sprawl framing had obscured:
  `done`/`backlog`/`in-progress` are BMAD's story lattice and `optional` is BMAD's *retrospective*
  lattice applied exactly where it belongs. Only `blocked` is net-new local.
- **BMAD provides no extension point for status vocabulary**, and silently resets unrecognized
  values — the fail-open behaviour our local `STICKY_STATUSES` patch exists to defeat.
- **The Hub has six shared abstractions, not seven.** Our Charter (Tier 0, line 606), the
  Intelligence Hub Spec (lines 48, 68) and `vocabulary-map.md` all name seven by folding in
  Organizational Memory, which upstream tiers as Layer-1 infrastructure. The Charter's
  *substantive* rulings are unaffected; the enumeration is not.
- **Our nine Frames are authored against an unmerged, unlicensed draft** — `type: frame [0.3]`,
  `identifier:`, `license:` are v0.3-only fields, and `frame-spec` PR #28 (which would add both
  v0.3 and Apache-2.0) is still open.
- **The failure this prevents has already happened three times.** Two Dreams are recorded in
  `docs/dreams/README.md:90-98` as reading `dreamt` while their epics were 3/3 and 5/5 done;
  `intelligence-hub` was found the same way on 2026-09-14.
- **There is a fourth vocabulary tier nobody mapped: Design.** The 45-slide deck teaches a whole
  practice vocabulary — **four phases**, **three tracks**, parallel track, party mode, execution
  matrix, method-vs-machinery, project-context-as-constitution — and **none of it** appears in
  `vocabulary-map.md`, the Charter cross-walk, or any repo glossary. The Lexicon slide itself is
  current; everything around it was recorded in Design and never entered practice.
- **`Track` collides and nobody named it.** Hub `Track` is the durable evidence record
  (`hub:CAP-3`, Story 53.3's `track.json`); the deck's `Track` is a BMAD planning lane (Quick
  Flow / BMad Method / Enterprise). The Charter named the Cogs/Smith collision and stopped.
  `Guard`/`Gate` were never examined at all, and already carry three senses across Hub, our
  detectors/`gate_mode`, and BMAD's `PASS`/`CONCERNS`/`FAIL`.
- **The deck teaches four names BMAD retired** (`bmad-quick-dev`, `bmad-dev-auto`,
  `bmad-create-story`, `bmad-dev-story`) plus **Paige**, the Tech Writer persona retired in 6.11.
  `CLAUDE.md` records the renames correctly; the public-facing deck does not.
- **The Design→repo pull is stale again.** Local copies date to 2026-08-01 and
  `Agentic SDLC.dc.html` is **13.5 KB behind** Design. The Charter's own log (line 826) records
  the 2026-08-01 pull as the *first* one ever, made to fix exactly this drift class. It recurred.

## The shapes

The same question asked of identifiers rather than words. Measured 2026-09-14, not remembered;
every count is in `technical-identifier-shapes-inventory-2026-09-14.md`.

- **The estate proves the shape is achievable.** `^### Story \d+\.\d+: .+$` holds **952/952**
  across all eight stations — zero exceptions, one separator, no drift. The doctor finding codes
  are second: **124 distinct codes, 124 conforming to `^[a-z0-9]+(-[a-z0-9]+)*$`**. Neither is
  declared anywhere; both are simply obeyed. **These are the assets to extend, exactly as the
  Dream ladder was on the word side.**
- **One story is spelled three ways, 2760 times.** `### Story 33.9:` (dotted, Title Case) ⟷
  ledger `33-9-verify_scope-guards-marshal-factory-dispatch:` ⟷
  `spec-33-9-verify_scope-…md`. No two are mechanically derivable, **and the slugify that
  connects them is not deterministic**: of 842 stories present in both the ledger and a spec file,
  **53 carry different slugs for the same number** (atlas 19, herald 19, marshal 7). A fourth
  spelling lives in branch names, a fifth in prose.
- **The slugify is not closed over its own alphabet.** 14 of 952 ledger keys fail the shape they
  are documented to have — underscores (`33-9-verify_scope-…`), non-ASCII
  (`22-4-a-diátaxis-adapted-…`), a typographic apostrophe collapsed to `-s-`. A regex over the
  documented shape silently drops all 14.
- **`Story N.N` (11941) and `S-N.N` (2615) are both live prose**, in the same files, neither
  declared. marshal alone writes `S-` 1303 times.
- **Deferred-work ids have eleven grammars over 1338 ids** — `DW-FU-<E>-<S>-<n>` 665,
  `DW-<E>-<S>-<n>` 347, `DW-FU-<E>-<n>` 185, then eight more including bare `DW-1`…`DW-10`
  (which collide across projects by construction) and six malformed (`DW-FU`, `DW-B4-`,
  `DW-B2-1..5` — a range in an id slot). **This Dream's own sibling pass demonstrates the
  failure**: `DW-VOCAB-2026-09-14-1..7` is one sequence split across two ledger files, steward
  holding 1,2,3,4,5,7 and marshal holding 6, with nothing in the shape able to say so.
- **Long vs short station form has no rule.** LONG in project dirs (8), packages (10), pixi envs
  (13), pixi tasks (64), `dispatch/`+`loop/` branches (44); SHORT in Dream `owner:` (165/165),
  `bmad-agent-*` skills (8), all 35 `Source` enum values, 22 branch namespaces, 9 pixi tasks.
  `pyforge-scribe` is the env and package but `scribe-pg-up` is its task. **And the four short
  rosters in code disagree with each other** — three member orders, and `DREAM_STATIONS`
  (`marshal/mcp/coverage.py:30`) holds only 6 of 8, omitting doctor and scribe.
- **Frontmatter key casing is inverted between the two spec tiers, inside the same files.**
  Numbered story specs run 27 snake_case keys to 1 kebab; named `SPEC.md` runs 7 kebab to 4
  snake. Every `SPEC.md` carries `owner-dream:` and `open_questions:` side by side.
- **Commit subjects split 72/50 and punctuate in opposite directions.** Conventional-commit
  `type(scope):` never ends in a period (0 of 72); the Capitalized-sentence family almost always
  does (46 of 50). Five commits use a *station name* as the conventional-commit type.
- **Dream `title:` matches its own filename in 0 of 165 cases** — kebab slug against prose title,
  69 of them `Noun phrase — subtitle` and 96 full sentences. And **19 of 165 `status:` values
  carry a trailing `# …` comment on the same line**, so a naive parse reports 40+ statuses where
  the ladder declares 5. That is a shape defect sitting directly on top of the word-side ladder
  this Dream is otherwise trying to preserve.
- **Finding codes are clean until they carry data.** 124/124 literal codes are kebab, but six
  call sites in `sources/atlas.py` pass a feedstock or package name into `check=`, so the field
  that elsewhere carries `spec-surface` can carry a package name or the literal
  `"<unknown feedstock>"` (`atlas.py:172`).
- **The estate can already close a shape defect cleanly — but the record of it is uncommitted.**
  `DW-VOCAB-2026-09-14-5` (steward `epic-18`) and `-6` (marshal `epic-29`) report ledger rows with
  no epic heading. Both are raised, fixed and `status: closed`; a full cross-check of all eight
  projects found **214 epic keys against 214 headings, zero mismatches**, with no story orphaned.
  That is the whole loop working. **None of it is committed** — the DW entries, the two headings
  and the closures were all minted 2026-09-14 and `git show HEAD:…` returns 0 for every one of
  them, inside a 46-file changeset staged on `main`. The shape defect is solved; its durability
  is not.

## Constraints

- **The Charter is Tier 0.** Its six-vs-seven correction is an *amendment with a Realization-log
  entry*, never an edit. Its standing CAP-4 ruling — an external vocabulary is cross-walked and
  **never joins** the seven Lexicon nouns — binds this Dream too.
- **Do not rename a Lexicon noun.** The seven are constitutional.
- **Upstream BMAD terms are not ours to redefine.** Where we differ from `sprint_plan.py`'s
  lattices we either conform or record why, in the open — never silently.
- **Status is not a proxy for work remaining** (`docs/dreams/README.md:90-98`). Any proposal that
  re-introduces activity-tracking into a hand-declared status is already answered: the ledger and
  `fleet-picture` own that question.
- **No migration that rewrites history.** Memlogs are append-only; Realization logs are the
  amendment record.
- **A vocabulary change lands with its detector.** Any renamed or retired value updates the code
  that reads it in the same change, or it is not done.
- **A shape change is a mass rename, and mass renames break readers.** 1338 `DW-` ids and 952
  ledger keys are each read by detectors, ledgers, branch names and prose. Nothing here may
  propose a rename whose reader-update cost has not been measured first.
- **`### Story N.N:` and the 124 kebab finding codes are not up for redesign.** They already hold
  at 952/952 and 124/124. Any shape ruling extends them or leaves them alone.
- **Historical prose keeps its original names.** Memlogs, Realization logs and retros record what
  was written at the time; only live pointers get repointed.

## Non-goals

- Adopting Cogs / Ops as PyForge nouns — the Charter already ruled cross-walk, never join.
- Building a Frame registry, or chasing `frame-spec` v0.3 before PR #28 merges.
- Renaming `sprint-status-ledger.yaml` to upstream's `sprint-status.yaml` as an end in itself.
- Re-litigating the Dream ladder, which is declared, principled, and working.
- A vocabulary UI, linter-as-product, or anything shipped outside this estate.
- **Retro-renaming the 1338 existing `DW-` ids**, or the 53 divergent story slugs. A grammar for
  what is minted *next* is a different and much smaller question than a migration of what exists.
- **Unifying branch names.** Five of the twelve branch shapes are machine-generated by
  `bmad-loop`, `dispatch`, `attempt-preserve` and the worktree tooling; they are internal and
  short-lived. Only the human-authored namespaces are in scope at all, and possibly none of them.
- Fixing `DW-VOCAB-2026-09-14-5`/`-6` here — they have working-tree fixes already and belong to
  whoever owns that uncommitted change, not to this Dream.

## Open questions for the Spec

1. **Does the Spec ladder get declared as-is, or reduced?** Eight values exist; `absorbed`,
   `superseded` and `archived` arguably name one act (ended, by three different routes).
2. **Does `in-progress` survive on Specs?** It is the "what is happening" shape the Dream side
   deliberately rejected, and it collides with two other vocabularies.
3. **Where does the Spec ladder live?** A Spec-side README mirroring `docs/dreams/README.md`, a
   section of the Charter, or a machine-readable declaration both prose and detectors read.
4. **Do we follow Frame v0.3's `recommended, not required` + `must preserve unregistered`
   pattern?** Upstream adopted it for exactly our reason — a required enum would invalidate their
   own examples.
5. **Does a BMAD↔Lexicon cross-walk belong in the Charter** beside the Hub one, given BMAD
   supplies the terms in heaviest daily use (Epic, Story, Sprint, PRD, Retrospective)?
6. **`pitched`** — declared in `guild-roster.json`, used by nothing. Retire it or use it?
7. **Is one declared vocabulary source feasible** that `board.py`, `chain.py` and
   `status_body_consistency.py` all read, replacing five hard-coded sets?
8. **Does the Design tier's practice vocabulary join the map, or stay teaching-only?** Four
   phases, three tracks, party mode and method-vs-machinery are taught publicly and carried
   nowhere in the repo. Either they are estate vocabulary and belong in the map, or they are
   presentation scaffolding and should say so.
9. **How is the `Track` collision resolved** — rename our planning-lane sense, qualify both
   (`planning track` vs `evidence Track`), or accept the overload with a named ruling as the
   Charter did for Cogs/Smith? Same question for `Guard`/`Gate` across three senses.
10. **What keeps Design and repo from drifting a third time?** The 2026-08-01 pull was itself the
    fix for a year of drift, and the deck is 13.5 KB behind again. Is this a detector, a pull
    step in a Herald story, or an accepted manual cadence?
11. **Who owns retiring stale teaching?** The deck teaches four retired BMAD skill names and a
    retired persona. Correcting it is Herald's surface, but the vocabulary ruling is steward's.

### On shapes (added 2026-09-14)

12. **Which of the three story spellings is canonical, and do the other two derive from it?**
    The heading is the human one, the ledger key is the machine one, the spec filename is neither
    consistently. A declared slugify — applied once, at mint time, by one function — would make
    the other two derivable; 53 existing divergences say no such function is in use today.
13. **Does `DW-` get one grammar for newly minted ids?** Eleven shapes exist. The two that carry
    real information are `DW-[FU-]<E>-<S>-<n>` (story-scoped, 1197 ids) and
    `DW-<SLUG>-<date>-<n>` (sweep-scoped, ~30). The rest are neither. Note that
    `deferred_work_promote.py` is already recorded as keeping generic Tier-3 ids verbatim, so a
    grammar without a mint-time guard will not hold.
14. **Is a project qualifier part of a `DW-` id?** Bare `DW-1`…`DW-10` collide across ledgers,
    and this Dream's own `DW-VOCAB` sequence is split across two of them.
15. **Kebab or snake for frontmatter keys?** The two spec tiers answer oppositely, in the same
    files. Whichever wins, `open_questions` or `owner-dream` has to move — and both are read by
    detectors.
16. **Does `S-N.N` retire, or get declared as a legitimate short form?** 2615 uses; retiring it is
    a prose migration across every planning artifact, declaring it is one sentence.
17. **Do commit subjects get one style?** 72 conventional-commit against 50 Capitalized-sentence
    in the last 200, punctuating in opposite directions. This is the cheapest ruling available and
    the only one enforceable at the gate rather than by sweep.
18. **Does the long/short station form get a per-context rule** — long for paths and packages,
    short for code and prose, say — or is one form canonical everywhere? And separately: do the
    four `STATIONS` rosters collapse into one declared list? `DREAM_STATIONS` silently omitting
    doctor and scribe is the kind of defect a single source would have prevented.
19. **Should `docs/dreams/README.md`'s ladder forbid the trailing `# …` comment on `status:`?**
    19 of 165 Dreams carry one, which is why the ladder parses as 40+ values instead of 5. The
    word-side ladder is this Dream's protected asset; this is a shape defect sitting on top of it.
20. **Is a `check=` that carries runtime data still a finding code?** Six call sites in
    `atlas.py` say the field has two jobs. Either it has one and the data moves to `evidence`, or
    the code vocabulary is declared open and nothing downstream may enumerate it.

Answers for 1–20 were accepted 2026-09-15 and are recorded in § *Operator rulings* below.
They bind a later `bmad-spec` re-derive. They do **not** make this Dream `specified` — the
Spec is still `draft` until that re-derive lands the same answers in the contract.

## Operator rulings (accepted 2026-09-15)

Operator accepted the full recommended batch in session. Recorded here so the Dream carries
the *why*, not only a key. The test that judged every answer is the one this Dream already
had: **each state names the act that completed, never what is happening; remaining work is
the ledger.** No mass rename, no history rewrite, no Lexicon-noun change.

### Word side

1. **Declare all eight Spec values. Do not collapse `absorbed` / `superseded` / `archived`.**
   They look like one “ended” act and are not. `board.py` already treats them as different
   obligations: `shipped` still owes a story trail; `absorbed` is credited on the absorbing
   chain; `archived` / `superseded` were abandoned, not delivered; `extension-point` is a
   seam. Collapsing them would make INV-A lie. Keep `shipped` as *our* Spec-terminal. That
   it is illegal on an upstream *story* is a cross-walk footnote, not a rename of the
   ~67 live `shipped` Specs.

2. **Stop putting `in-progress` on Specs.** It is the `building` state the Dream ladder
   refused, and it collides with BMAD’s story lattice and our ledger. Live Specs already
   use it as leftover-CAP accounting (`deferred-work-visibility`; `developer-machine-bootstrap`
   still `in-progress` after Epic 17 is 2/2 `done`). A contract that exists is `ready` until
   every CAP is delivered (`shipped`) or the chain is ended. **Grandfather** today’s files —
   no mass rewrite. Detectors may keep treating the old value as open until each file is
   next edited.

3. **One machine-readable declaration detectors import; the Charter states the rule in a
   short paragraph.** The Dream README stays the Dream ladder only. The coupling
   (`specified` requires Spec `ready`; `extension-point` keeps the Dream `dreamt`) must not
   live only in `docs/dreams/README.md` while `board.py` / `chain.py` /
   `status_body_consistency.py` each keep a private set.

4. **Yes — recommended, not required, and a reader must preserve an unregistered value.**
   Frame v0.3 chose that so its own examples stayed valid. A closed enum would red ~163
   `SPEC.md` files on day one. Unknown values: preserve, warn, do not reset (the fail-open
   BMAD already does is why `STICKY_STATUSES` exists).

5. **Yes — a BMAD↔Lexicon cross-walk belongs in the Charter, same shape as the Hub walk:
   map, never join.** Epic / Story / Sprint / PRD / Retrospective are the daily nouns and
   have no walk. Record the divergences in the open: Spec `shipped` ≠ story `done` ≠ Dream
   `realized`; ledger `blocked` is ours; `optional` is BMAD’s retrospective lattice used
   where it belongs.

6. **Keep `pitched`. Do not require it. Do not backfill.** Use it when Herald has actually
   made the case (a deck exists) and the Spec is still `draft`. `guild-roster.json` already
   declares it; zero live Dreams use it. Forcing the rung would invent ceremony the
   factory does not run.

7. **Yes — one declared source for status sets.** Exit-code lattices sit in the **same
   file, a different key** — do not mash “what a Spec may say” with “what a process may
   return.” That leftover design half is `DW-VOCAB-2026-09-14-8` (docs half already in
   `CLAUDE.md`).

8. **Design practice vocabulary is teaching-only, and the deck must say so.** Do not
   import four-phases / three-tracks / party mode / execution matrix into
   `vocabulary-map.md`. Upstream 6.12 already says those phases are independent tools, not
   stages, and “three tracks” collides with *evidence Track*. **Exception:**
   method-vs-machinery and project-context-as-constitution already describe this estate —
   they belong next to the Charter, not as new Lexicon nouns.

9. **Already ruled 2026-09-14; restated.** Write **evidence Track** vs **planning track**.
   Gate has three senses; `verdict` is the narrow word. Charter amendments, not edits.

10. **Herald owns the Design→repo pull; a detector owns recurrence (etag/size).** Manual
    cadence failed twice (2026-08-01 pull; 2026-09-14 deck 13.5 KB behind). Do not accept
    “we’ll remember.” This is CAP-5 / `DW-VOCAB-2026-09-14-3`.

11. **Steward writes the vocabulary ruling; Herald changes the deck.** Same split already
    on `DW-VOCAB-2026-09-14-3`.

### Shape side

12. **Heading is human-canonical (`### Story N.N:`). Ledger key is machine-canonical.
    Spec filename is `spec-` plus that ledger key. One slugify, at mint time only.**
    Headings already hold 952/952. 53 of 842 number-pairs have divergent slugs — no
    retro-rename.

13. **New `DW-` ids only: two families.** Story-scoped and sweep-scoped (the two that
    already carry information). Ban the other nine shapes for anything minted after this
    ruling. A grammar without a mint-time guard will not hold —
    `deferred_work_promote.py` copies generic Tier-3 ids verbatim.

14. **Yes — every new `DW-` id includes the short station token.** Bare `DW-1`…`DW-10`
    collide across ledgers; this Dream’s own `DW-VOCAB` sequence split across steward and
    marshal. No retro-rename of the 1338 existing ids.

15. **Both casings stay, as context rules.** Named `SPEC.md` is kebab-led (`owner-dream`)
    with `open_questions` beside it; numbered story specs are snake-led. Do not move
    either key — detectors read both. A single “winner” is a detector break.

16. **Declare `S-N.N` as a legal short form in prose only.** The heading stays
    `### Story N.N:`. Retiring 2615 uses is a planning-prose migration with no reader
    benefit.

17. **Capitalized sentence, no trailing period, no `Co-Authored-By`.** Conventional
    `type(scope):` is allowed only under `recipes/` and the CFE changelog. This is the
    one shape a commit hook can enforce; the last-200 mix punctuates in opposite
    directions.

18. **Per-context, plus one declared roster of eight.** LONG for paths, packages, pixi
    envs; SHORT for Dream `owner:`, `Source`, and prose. Collapse the four disagreeing
    `STATIONS` lists. `DREAM_STATIONS` omitting doctor and scribe is the defect a single
    list prevents. Do not pick one form for every surface.

19. **Forbid a trailing `# …` on the same line as Dream `status:`.** Put the comment on
    the next line. 19 of 165 Dreams make a five-value ladder parse as 40+. Fix-on-touch
    or one hygiene PR; add a detector. This protects the Dream ladder this file exists
    to extend.

20. **`check=` is a finding code only. Runtime data goes in `evidence`.** Six `atlas.py`
    call sites put a feedstock or package name (or `"<unknown feedstock>"`) in the field
    that elsewhere carries `spec-surface`. That is a small code fix once the Spec is
    `ready`, not a second vocabulary.

### Deliberately not in this batch

- Renaming Spec `shipped` to `done` (fights the story lattice and ~67 files).
- Unifying branch names (most are machine-generated and short-lived).
- Retro-fixing the 53 divergent slugs or the 1338 `DW-` ids.
- Re-opening Frame v0.3 (adopted on steward Story 53.6).

## Kinships

- [[intelligence-hub]] — the Hub half of the vocabulary; its CAP-1 landed the Charter cross-walk
  this Dream corrects the enumeration of.
- [[pyforge-charter]] — Tier 0; holds the Lexicon and the cross-walk ruling.
- [[pyforge-unifying-strategy]] — the estate-wide chain these statuses report into.
- [[build-league-scorecard]] — parked on the operator's measure set; shares the "what do our
  words assert" question from the measurement side.

## Realization log

- **2026-09-14** — Seeded. Three parallel read-only passes (this repo's live vocabulary; BMAD
  v6.12.0 pristine; OpenTeams whitepaper `v9` + `frame-spec` + the guide) recorded in
  `research/technical-vocabulary-three-source-reconciliation-2026-09-14.md`. Three corrections to
  our own records came out of it: the Hub has **six** shared abstractions and our Charter names
  seven; the Guard categories are right but **Source-Grounding ranks second, not sixth**; and
  `extension-point` is **not** a category error but a documented parked-Spec state. No adoption
  decided, no Charter amendment made — `status: dreamt` until a Spec reaches `ready`.
- **2026-09-14 (later)** — Operator direction: the Design tier belongs in this research too. A
  fourth pass over Design project `f58c0f17` (`Agentic SDLC` deck + the two Lexicon posters) found
  three further things, recorded as § 5b of the research: the deck teaches a practice vocabulary
  (four phases, three tracks, parallel track, party mode, execution matrix, method-vs-machinery,
  project-context-as-constitution) that **never entered `vocabulary-map.md` or the Charter
  cross-walk**; it still names four BMAD skills retired in 6.11 plus the retired Paige persona;
  and the local pull is stale again — `Agentic SDLC.dc.html` is 13.5 KB behind Design, the same
  drift class the Charter's line-826 amendment fixed on 2026-08-01. The `Track` collision (Hub
  evidence record vs BMAD planning lane) and the unexamined `Guard`/`Gate` overload were added to
  the disagreement list; the Lexicon slide itself verified current against the Charter's seven.
- **2026-09-14 (third)** — Operator direction: keep the identifier-shape question in this Dream
  rather than minting a sibling. A fifth read-only pass over the same head measured nine naming
  surfaces (station names, epic/story addressing, spec names, Dream names, deferred-work ids,
  detector codes, pixi tasks, branches/commits, planning-artifact filenames), recorded as
  `research/technical-identifier-shapes-inventory-2026-09-14.md` and summarized in § The shapes.
  It found two things worth stating at Dream level: the estate **already holds one shape
  perfectly** (`### Story N.N:`, 952/952, and 124/124 kebab finding codes) so the goal is
  demonstrably reachable; and **one story is spelled three non-derivable ways 2760 times**, with
  53 of 842 slugs actually divergent between ledger and spec file. Open questions 12–20 added; no
  shape chosen, no rename proposed. The Spec stays `draft` and this Dream stays `dreamt` — the
  shape questions are operator decisions of exactly the kind already blocking the word side.
- **2026-09-14 (third, corrected same session)** — The entry above first recorded that
  `DW-VOCAB-2026-09-14-5`/`-6` were "fixed but still open in the ledger". **That was wrong**: both
  read `status: closed`, and the claim came from a truncated `grep` that never reached the
  `status:` line rather than from a measurement. Corrected in place here and in the research § 8.
  The accurate finding is narrower and more useful: those two are a **complete, correct loop**
  (raised → fixed → closed, 214 epic keys against 214 headings fleet-wide, no story orphaned),
  and the exposure is durability, not correctness — the whole chain, this Dream included, sits in
  a 46-file changeset **staged on `main` and uncommitted**, none of it reachable from `HEAD`.
- **2026-09-15** — Operator accepted the full recommended ruling batch (word-side Q1–11,
  shape-side Q12–20) and directed that the answers and their reasons be appended to **this
  Dream** before any Spec re-derive. Recorded in § *Operator rulings (accepted 2026-09-15)*.
  Status stays `dreamt`: a `draft` Spec still has unanswered `open_questions:` in its
  frontmatter until `bmad-spec` re-derives the contract from this file. No epic. No
  `SPEC.md` hand-edit.
- **2026-09-15 (later)** — Operator: decompose all the way to stories ready for
  marshal dispatch. `bmad-spec` re-derived `spec-vocabulary-one-name-one-job` to
  `ready` (CAP-1..8; CAP-4 already met; `open_questions: []`). This Dream flips
  `dreamt` → `specified`. Steward Epic **59** (59.1–59.7 `backlog`) is the
  dispatch home. `DEFERRED_SPECS` drops this slug.

## 2026-09-17 — They mail a dated list; we mail a dated list (folded from work-passports-dated-extracts)

# They mail a dated list; we mail a dated list

> **Seed Dream.** Operator 2026-09-14: BMAD stories, GitHub Projects, Jira, and
> Postgres as one working system — **sibling** to [[jira-github-projects-sync]],
> not a reopen of steward Epic 8. Converged in
> `_bmad-output/brainstorming/brainstorm-bmad-story-board-unity-2026-09-14/`
> (`bmad-brainstorming`, then intent). Scribe recall that day
> (`scribe recall "work passport extract corridor Jira GitHub Postgres dream"
> --mode planning`) → **no grounded answer**.

## The Dream

The internal agile team **sees every piece of work they are allowed to see**
without anyone logging into a board they are forbidden to open.

Work already lives in more than one room: **internal enterprise Jira** (Kanban
and quarterly planning), **Internal GitHub Projects** (our issues; later, BMAD
epics and stories as fridge magnets), **External GitHub Projects** (the vendor
book we are allowed to share a surface for). The vendor cannot sit in our Jira
or our GitHub. We cannot sit in their private GitHub. They **can** extract and
send a file. We **can** send a filtered extract they load into their GitHub.

The product is that **corridor** — two dated lists, a **work passport** (a UUID
we mint; Jira keys and GitHub numbers are nicknames), and the **Postgres app we
already have** as the join store. It is not a fifth Kanban. It is not a live
sync into their org.

> How might the internal agile team see every piece of work that already lives
> on internal Jira, the internal GitHub Project, and the external vendor GitHub
> Project, without anyone needing access to a board they are forbidden to open?

## What it looks like when real

- Standup cites a **waybill** ("as of drop N"), not "any updates from the vendor?"
- Testers pull a **shipped** shelf from the last inbound extract, not from a
  hunt in a private repo.
- Findings leave in a **signed outbound slice** the vendor can load — not a
  dump of our Jira, not factory BMAD work unless marked vendor-shared.
- Vendor status on the glass is **as-of** (their clock and our received clock).
  An empty on-time file is a failed drop. A late drop leaves yesterday visible
  and stale, not a blank book. Before the first waybill, the vendor pane is
  **unborn**, not empty.
- Unlinked inbound rows sit in **quarantine**. Humans link; the system does not
  guess by title.
- Security can show **no PAT** that opens their org or writes ours on their
  behalf.
- BMAD ledger stays the factory source. Internal GH cards, when they exist,
  say **projected**.

## What is real

- Mandated surfaces: internal Jira, Internal GitHub Projects for our issues,
  External GitHub Projects for vendor-facing issues, the existing Postgres
  application.
- Extract both ways is operator-confirmed (2026-09-14). The air-gap is **no
  live login**, not no data.
- [[jira-github-projects-sync]] / steward Epic 8 is **specified** and `done` on
  the ledger — bidirectional sync for an **external pair we can both see**.
  `steward sync reconcile` and the 12.8 `github_metrics` dlt load stay
  **adapters**, never this product, and must not be aimed at the vendor private
  project.
- Brainstorm memlog + intent:
  `_bmad-output/brainstorming/brainstorm-bmad-story-board-unity-2026-09-14/`.

## Constraints

- Postgres is a constraint, not a design choice for v1 storage.
- No third-party sync SaaS (Unito, Exalate).
- No live GitHub credential into the vendor private project; they load our
  extract.
- No fourth tracker in the app.
- Do not treat a daily extract as live.
- Do not fabricate vendor rows to hide holes.
- Do not flip Epic 44 `blocked` keys. A-only.

## Non-goals

- Reopening Epic 8 as "BMAD + Jira + GitHub + Postgres."
- Inventory/analytics UI in the egg (history can feed them later).
- Replacing Jira or GitHub as where people **act**.
- Foundry-product Dream on B.

## Egg, then larva

**Egg:** inbound + outbound loaders, frozen tiny schema, passport UUID,
waybill + as-of, two views on the existing app (`standup`, `shipped`),
quarantine, signed outbound slice.

**Larva (later):** live collectors for Jira and Internal GH we already own;
Internal GH as fridge; BMAD projection; Herald book; inventory on extract
history. Epic 8 only on an **allowed-pair** list **inside our walls**.

## Open questions for the Spec

Answered 2026-09-15. Recorded in § *Operator rulings* below. They bind the
Spec re-derive. The Dream is `specified` only after that Spec is `ready`.

1. **Transport** — email, share folder, or app upload?
2. **Larva trigger** — after N Drop Nights, or a date / explicit start?
3. **Missing passport after week two** — keep minting, or reject?
4. **Second vendor in v1** — operate two, or schema-ready only?
5. **Outbound signer** — named role, or implicit operator?
6. **Standup glass if the app is refused** — mailed query, or Herald slide?

## Operator rulings (accepted 2026-09-15)

Operator approved the session plan. **Egg** is this first cut. **Larva** is
later. **Waybill** = which drop and which clocks. **Passport** = the UUID we
mint. Do not treat steward Epic 8 as this product.

1. **Default transport is upload into the existing app.** Email and a shared
   folder are extra transports that drop the same file into the same loader.
   v1 does not require a mailbox parser. Tables: Spec companion
   `transports-and-vendors.md`.

2. **Larva does not start automatically.** Not after N Drop Nights. CAP-6
   and CAP-7 stay later empty slots. Live collectors start when the operator
   flips a date or an explicit "start larva" story.

3. **First two weeks (config; default 14 days): mint a passport and
   quarantine until a human links nicknames.** After that, do not mint. The
   row stays in quarantine as "no passport" until a human overrides. Never
   match by title.

4. **Schema has `vendor_id` from day one. v1 runs one vendor.** A second
   vendor is config, not a rewrite. No second standup pane until turned on.

5. **Named role: outbound signer.** A person or GitHub team on the existing
   app, recorded on the waybill. Default: the steward operator running Drop
   Night. Unsigned or over-broad files do not leave.

6. **App views `standup` and `shipped` are the product.** A mailed/export
   of the same table (CSV or markdown of the last waybill) is a plugin so
   standup can run from a file. A Herald slide is a later empty slot, not
   required for egg.

Do not flip Epic 44 `blocked` keys. Do not aim Epic 8 or `steward sync` at
the vendor private project.

## Realization log

- **2026-09-14** — Captured from operator topology + `bmad-brainstorming`
  (facilitator → ideate-for-me → converge MoSCoW). Owner **steward** (estate
  join, existing app, kinship to Epic 8). Chain Spec seeded `draft` the same
  day so dream-chain INV-1 holds; Dream stays `dreamt` until that Spec is
  `ready`.
- **2026-09-15** — Operator approved Q1–6 (upload default; email/share
  plugins; larva not auto; mint-then-reject after two weeks; one vendor
  operated, `vendor_id` ready; named outbound signer; mailed query plugin;
  Herald later). Spec `ready`. Steward Epic **61** (61.1–61.5 `backlog`)
  is the marshal dispatch home. Dream `dreamt` → `specified`.
- **2026-10-26 (every requirement derives from a capability) — Found:** the 2026-09-17 fold left 23 of the Spec's capability titles as `from spec-<old>` (CAP-1..CAP-4, steward's own duties, among them), 29 bullets as 'See absorbed Spec memlog', 147 cut at their first line and 15 `verified:` sub-bullets joined onto success lines; and the chain standard pyforge-foundry inherits (`spec-foundry-regenerate-not-fold` CAP-7) named FR ← CAP in its pre-amendment form. **Ruled** (2026-10-26, operator, fleet-wide: "yes forbid it" — a requirement cites one or more defined capabilities and nothing else; `spec-one-chain-per-station` CAP-5 as amended, CHAIN-STANDARD § 12; (e) every minted CAP routes `rebuild`). **For steward:** the text is restored by script from `97e0816ad2^` (9 titles from source lines, 14 authored from intent and recorded in the memlog for review; every id stable); the foundry memlog gains the 2026-10-26 CAP-7 event — B inherits the amended rule, not the exception; the capability ledger gains `pyforge-atlas:CAP-72`, `pyforge-doctor:CAP-92` and `CAP-93` as `rebuild`; no Epic 44 key moves and `spec-pyforge-unifying-strategy` is untouched. Epic 111 / Story 111.1, built in the one-PR effort with the other seven stations; no steward CAP minted.
- **2026-10-26 (planning artifacts outside the one-chain shape) — Found:** two `status: archived` Spec folders still sat under the station `specs/` directory, `spec-htap-query-plane` (absorbed 2026-08-26 into the unifying strategy's query-plane capability, Epic 34) and `spec-pyforge-steward-feedstock-maintenance` (retired 2026-08-02), beside the loose `spec-22-prep-atlas-kedro-cli-introspection.md`, a preparatory spec with no ledger key, `status: superseded` since 2026-09-10 by atlas Story 24.3 (`pyforge.core.dispatch.PREPARATORY_UNINTROSPECTABLE` names that story's spec now). The 2026-10-26 re-audit of the one-chain rule on main `97c8211773` listed all three. **What it looks like when fixed:** each sits at `archive/<original path>` (`spec-one-chain-per-station` CAP-11; CHAIN-STANDARD § 11), moved by `git mv` with its memlog, nothing deleted; the station `specs/` directory holds the station Spec, the declared seams, the absorbed folders and `spec-<E>-<S>-<slug>.md` story specs only; the chain-sprawl baseline shrinks by the two folders; `pyforge-core`'s README names the live preparatory entry. **Constraints:** a chore under `spec-one-chain-per-station` CAP-11; no CAP, no FR, no AD, no `SPEC.md` change; the moved files' text is untouched; dated records that name the old paths (steward Story 22.1's spec, the 2026-09-14 identifier research) stay as written; the archived Specs' Dreams stay in `docs/dreams/` (the archived-Dreams move is its own task). Owner `spec-pyforge-steward`. → Epic 113 / Story 113.1, specced 2026-10-26; built in the same PR with warden 21.1 and marshal 109.1.
- **2026-10-26 (every pre-rule runtime capability sits behind a kill switch) — Found:** the flag inventory (doctor Story 34.4, regenerated on the fixed join) reads 8 steward capabilities minted before the rule date as reachable at runtime with no flag; the operator ruled on 2026-09-28 that every capability ships behind a flag, with one retrofit flag per capability defaulting ON (Q6), and no station had minted its retrofit. **Ruled** (2026-10-26, operator: the CAP-7 retrofit sheet approved as recommended, R1–R8 — flag the unflagged runtime rows only, one key per CAP, an invariant's switch makes the dependent verb refuse, the 90-day clock stands and each station mints its retirement story now). **For steward:** 8 keys `pyforge.steward.<capability>` ON in dev, staging and production with their clocks from 2026-10-26, each read through `pyforge.core.flags` at its verb or behaviour site with one two-state test; a flag-off verb stays listed and refuses with the usage code 2 (Q3); no exit code changes. Epic 114 / Stories 114.1–114.8, built in the one-PR retrofit effort; Story 114.9 (the retirement, due 2027-01-24) minted backlog; no steward CAP minted.

## 2026-10-26 — Firewalled Factory (folded from enterprise-airgap)

*Folded 2026-10-26 under spec-one-chain-per-station CAP-11 (Story 115.1). The body below is `docs/dreams/enterprise-airgap.md`, verbatim, with its headings demoted one level and its 2026-09-17 fold banner left out; the file moved to `archive/docs/dreams/enterprise-airgap.md`.*

## Enterprise air-gap — everything works where the internet doesn't

### The Dream

The whole factory — packaging, intelligence, gates, decks — runs inside
regulated, air-gapped enterprises as naturally as it runs here: every outbound
dependency routable through JFrog Artifactory / internal mirrors, every
capability offline-first by design, credentials handled without leakage. Not a
port; a posture: **air-gapped is the default deployment story, not an
afterthought.**

### What is real (the core)

- **`docs/reference/enterprise-deployment.md`** + `docs/reference/pixi-config-jfrog.example.toml` —
  the deployment doctrine.
- **Runtime-driven routing** in `_http.py`: truststore + JFrog/GitHub/.netrc
  auth chain — env-vars only, never committed config (CFE v6.0/v7.0).
- **Air-gap-by-design decisions** across the stack: atlas's
  `current_repodata.json` choice (explicitly JFrog-reusable), offline-safe read
  CLIs, offline-safe deck bundles, the Pyodide/WASM atlas compilation
  ([[pyforge-atlas]] G1).

### The frontier

- **[[presenton-pixi-image]]** and **[[pyforge-herald|deckcraft]]** — the two air-gapped
  application expressions, both unbuilt.
- **Warden's registry perimeter** ([[pyforge-warden]] ring 2): block/allow lists
  on Artifactory — quarantine before the firewall.
- **Closed (2026-09-09)** — the `JFROG_API_KEY` cross-resolver leak (the header
  attaching to every outbound request regardless of host) is **fixed**:
  `_http.py:508` gates `X-JFrog-Art-Api` on `is_configured_host`, with regression
  coverage in `tests/unit/test_http_jfrog_host_gate.py`,
  `test_dependency_checker_auth_host_gate.py` (including "never sent to an
  explicitly named public channel") and `test_inventory_channel_auth_host_gate.py`.
  ([[pyforge-doctor]] found it; [[pyforge-steward]] still owns the key lifecycle.)
- **Deployment & install operations** (bundles, OpenShift, mirrors) are the
  **Steward's** station ([[pyforge-steward]], adopted 2026-07-23).
- Offline bundle format for the whole operating model ([[pyforge-charter|pyforge-genesis]]
  behind a firewall) — kinship with [[sentinel]]'s §40 Airgap Bundle & Install.

### Kinships

- **[[miniforge-installer]]** (mason) — **reciprocal, recorded 2026-09-09.** Its activation
  trigger is *steward-owned and un-watched*: "steward's enterprise-airgap / Story 12.3 work
  surfaces a private-channel-locking need for a Python distributable." The socket already
  exists and is empty by design —
  `src/shared/packages/pyforge-mason/src/pyforge/mason/airgap_contract.py:54`,
  `SUPPORTED_DISTRIBUTABLES: dict[str, DistributableBackend] = {}`
  ("Empty by design (Story 9.2). External installers register later."). So whoever runs CAP-3's
  mirror exercise or Story 12.3's air-gap parity check must also decide whether a Python
  distributable needs private-channel locking, and tell mason if it does — nothing on the mason
  side watches for it. *(Fleet readiness 2026-09-09, mason-E1 / Class D D11; the reciprocal half
  is a note on `spec-enterprise-airgap`'s memlog.)*

### Realization log

- **2026 (CFE v6.0→v7.0)** — enterprise routing shipped runtime-driven.
- **2026-07-23** — Dream retro-seeded from the deployment doc + the pattern's
  presence across atlas/warden/presenton/deckcraft.
- **2026-09-09** — **Fleet readiness pass** (`_bmad-output/projects/pyforge-steward/planning-artifacts/research/fleet-readiness-decision-batch-2026-09-09.md`, row stA / § C2). The host-gate fix verified live (`_http.py:508` plus five regression-test files); § *The frontier*'s "Known health issue" bullet was stale, security-shaped text and is closed. **Still unexercised:** CAP-3's success clause ("pipeline phases run against a JFrog remote-repo mirror unchanged") has no recorded run — realization-gate partial, placed `foundry-side`. Status stays `realized`.

## 2026-10-26 — One HTAP query plane for every station and every agent (folded from htap-query-plane)

*Folded 2026-10-26 under spec-one-chain-per-station CAP-11 (Story 115.1). The body below is `docs/dreams/htap-query-plane.md`, verbatim, with its headings demoted one level; the file moved to `archive/docs/dreams/htap-query-plane.md`.*

> **Absorbed 2026-08-26** into
> [`pyforge-unifying-strategy.md`](pyforge-unifying-strategy.md) § *The query
> plane*. Bound as **CAP-19** on `spec-pyforge-unifying-strategy` (Epic 34).
> Do not run `bmad-spec` against this file.

## One HTAP query plane for every station and every agent

### The Dream

Narrative and contract live on the Unifying Strategy. One DuckDB HTAP plane;
stations rebuild onto it; agents do not get the OLTP DSN.

### Realization log

- **2026-08-26** — Captured, absorbed the same day, then bound as CAP-19 when
  the operator ruled the Unifying Strategy evergreen.

## 2026-10-26 — Dream — PyForge Steward: Feedstock Maintenance Automation (folded from pyforge-steward-feedstock-maintenance)

*Folded 2026-10-26 under spec-one-chain-per-station CAP-11 (Story 115.1). The body below is `docs/dreams/pyforge-steward-feedstock-maintenance.md`, verbatim, with its headings demoted one level; the file moved to `archive/docs/dreams/pyforge-steward-feedstock-maintenance.md`.*

> **Superseded.** This Dream's full vision — upstream monitoring, autotick orchestration,
> safe test-bumps, bot-comment routing, bulk maintenance groups, and health tracking across
> 769 feedstocks — is already covered by pre-existing legacy Tier-1 specs, not by anything in
> Steward's own scope: `_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-pyforge-mason/feedstock-refresh.md`
> (upstream monitoring + bulk maintenance across all 769 feedstocks, Tracks A/B),
> [`docs/how-to/feedstock-failure-remediation.md`](../how-to/feedstock-failure-remediation.md)
> (autotick/bot-comment triage — FLAKE/REAL_FIX/BLOCKED — and CI re-trigger), and
> [`docs/how-to/feedstock-platform-expansion.md`](../how-to/feedstock-platform-expansion.md)
> (the local-build-before-push safety discipline this Dream calls "safe version bumps").
> Steward's real, already-authored Spec (`spec-pyforge-steward`, CAP-1..CAP-4) is
> credentials/deploy/provisioning/budget — it has never covered feedstock maintenance, so this
> is not a duplicate of Steward's own work; it is a mistagged restatement of a *different*,
> already-real surface. Created 2026-08-02 in the same bulk commit already found this session
> to contain fabricated content (a false migration note, boilerplate test-architecture docs,
> and four sibling duplicate dreams — Marshal's loop-orchestrator, Mason's recipe-validator,
> Atlas's intelligence-platform, Warden's compliance-gates — all retired the same day). Retired
> same day rather than spec'd as new Steward work. See
> `spec-pyforge-steward-feedstock-maintenance` for the retirement record.

## PyForge Steward — Feedstock Maintenance Automation

### Vision

**Steward** automates feedstock maintenance — version tracking, autotick updates, bot command routing, and conda-forge integration — enabling hands-off recipe lifecycle management across 769+ feedstocks.

**The ask**: Build an automated steward that keeps 769 feedstocks fresh, updated, and tested without requiring a human to review every upstream release.

### Problem

- **Autotick is fragile.** Version drops; Regro bot triggers build; build fails silently for days. Maintainer doesn't notice.
- **Maintenance is manual.** Author picks 50 feedstocks to maintain; each needs quarterly updates. 200+ PRs/year to manage manually.
- **Breakage is discovered late.** Upstream drops Python 3.10 support; recipes still target it. Build breaks in staged-recipes; CI blocks the PR.
- **Version bumps are risky.** No way to test-bump safely. Merge a version bump, CI fails, 3-day rollback.
- **Channels are noisy.** Conda-forge bot comments; human can't distinguish signal from noise. Real blockers hidden in PRs.

### Realization

**Steward** delivers:

1. **Upstream Monitoring** — Tracks all upstream releases (PyPI, GitHub, CRAN, etc.). Detects new versions hourly. Ranks by stability (alpha/beta/RC vs release).

2. **Autotick Orchestration** — Detects version updates, triggers builds automatically, monitors CI, and re-triggers on transient failures.

3. **Safe Version Bumps** — Test-bumps locally before PR: does the build pass? Do tests pass? Only then create the PR.

4. **Conda-forge Bot Integration** — Routes commands (`@conda-forge-admin, please rerender`), interprets bot comments, escalates real blockers.

5. **Bulk Maintenance** — Operators define "maintenance groups" (e.g., "all my NumPy-dependent recipes"). Steward processes all N in parallel: updates, tests, lands.

6. **Health Tracking** — Dashboard showing: # feedstocks up-to-date, # waiting on autotick, # blocked, last-update age per feedstock.

### Success Criteria

- ✅ **Coverage**: 769 feedstocks monitored; 90%+ have autotick enabled
- ✅ **Velocity**: Version detection <1 hour from upstream release; PR up within 2 hours
- ✅ **Reliability**: 95%+ of autotick PRs pass CI on first try
- ✅ **Safety**: Test-bump prevents 99%+ of "merge-and-break" incidents
- ✅ **Automation**: Maintenance groups require zero human intervention between version drops and merge
- ✅ **Observability**: Every update tracked, every blockers flagged, every decision auditable

### Acceptance

Steward is done when:
1. Upstream monitoring live for all 769 feedstocks
2. Autotick enabled on 500+ feedstocks; 80%+ pass rate on first CI
3. Test-bump feature proven safe: catches 100% of breaking changes before merge
4. Bulk maintenance workflow tested: 20-feedstock group update completes in <30 min
5. Health dashboard live: operators see maintenance status at a glance
6. Integration with Doctor: stale dependency detection triggers update PRs automatically

## 2026-10-31 — Nebari hosted: NKP on kind, then Hetzner, with the data-science pack

*Appended 2026-10-31 as a dated section (CHAIN-STANDARD § 3, step 1). It realises the NIC-profile
half of candidate shape 6 in the 2026-09-17 intelligence-hub section above, chosen today by the four
operator rulings recorded below, and it amends that section's "No implied platform adoption" standing
ruling with a dated exception. Nothing here changes the Foundry's shape; the Unifying Strategy owns it.*

### The Dream

The estate runs a Nebari platform of its own: a Nebari Kubernetes Platform (NKP) brought up by
`nic` from one tracked config file, with the data-science pack (JupyterHub, jhub-apps, nebi) as its
first installed Capability. A steward verb brings it up, tears it down and reports on it the way
`workspace` and `estate` already do for worktrees and pins. The first cluster is this laptop
(kind); the second is Hetzner. Operators sign in through Keycloak, open JupyterHub from the landing
page, spawn a notebook with a shared, versioned environment, and nothing about that path is hand-run.

### What is real (verified 2026-10-31)

- **Upstream has moved.** `nebari-dev/nebari` is now *nebari-classic* (JupyterHub + Dask Gateway via
  Terraform and Helm): feature development paused, security patches through the end of 2026. The
  successor is NIC, `nebari-dev/nebari-infrastructure-core` (Go; v0.17.0 published 2026-10-30;
  README: "under heavy development and very unstable"). `nic deploy` provisions the cluster, creates
  the GitOps repository and installs ArgoCD; ArgoCD then installs cert-manager, Envoy Gateway,
  Keycloak (`keycloakx`), an OpenTelemetry Collector, `nebari-operator` and `nebari-landing`. The
  operator reconciles a `NebariApp` resource into an `HTTPRoute`, a `Certificate`, a Keycloak OIDC
  client and a landing-page card. NIC pins the `argo-cd` chart 9.7.1 (ArgoCD 3.4.4, Helm 3.19.4).
  Providers: `aws` (EKS, OpenTofu), `gcp`, `azure`, `hetzner` (k3s via hetzner-k3s), `local` (kind,
  Docker required) and `existing`.
- **The data-science pack** is the Helm chart `nebari-data-science-pack` 0.1.7: JupyterHub 5.4.3 (the
  `jupyterhub` chart 4.4.0) plus jhub-apps and a `nebi` init container; images
  `quay.io/nebari/nebari-data-science-pack-{jupyterhub,jupyterlab}`. Level `beta`. It needs Helm 3.17
  or newer (ArgoCD 3.0+, which NIC satisfies), the namespace label `nebari.dev/managed=true`, a default
  ReadWriteOnce StorageClass, a ReadWriteMany StorageClass for `/shared` (Longhorn on Hetzner; the
  chart's transitional in-cluster NFS server on kind), and `keycloak.hostname` as its only required
  value. It lists `nebi-pack` (chart `nebari-nebi-pack`, beta: the nebi server, PostgreSQL, Keycloak
  SSO) deployed in namespace `nebi` as a prerequisite; `nebi.remote.enabled: false` is the
  documented way to run without it. A pack installs as an ArgoCD `Application` committed to the
  GitOps repository; the docs show no Application YAML, so the first story derives it from NIC's
  `docs/` or the pack's own CI.
- **The GitOps repository** is either `repository.local` (NIC creates `~/.nic/gitops/<project_name>`
  and mounts it into the kind node; no Git host involved) or `repository.existing` with `url`,
  `branch`, an optional `path` subdirectory and auth from an environment variable (SSH key or token).
  `nic deploy` commits generated manifests on every run; `GIT_TOKEN` (a fine-grained PAT, Contents
  read and write on that repository) is what it writes with; `ARGOCD_GIT_TOKEN` (read-only) is
  optional and unnecessary for a public repository.
- **kind, per NIC's own provider guide:** single node, no backups, a self-signed certificate,
  `/etc/hosts` lines per hostname, and "packs that talk to Keycloak directly should be tested on a
  real cluster for now" (NIC issue #613). ArgoCD does not sign in through Keycloak on kind.
- **On the estate:** `recipes/nebari-infrastructure-core` 0.17.0 (PR #2343, 2026-10-31) and
  `recipes/nebari-frames` 0.1.7 (CAP-56's lane); `kubernetes-helm` and `kubernetes-client` in pixi;
  CI's `gke-portability-smoke` already creates a kind v0.32.0 cluster and installs the platform chart
  (AD-16's named system exception); `src/platform/deploy/charts/platform/` ships Keycloak;
  `platform-deploy.yml` only renders by digest and never applies. Steward's duties already include
  `provision`, `deploy`, `keys` and `estate`. The host: 16 cores, 60 GB RAM, 191 GB free at 90 %
  disk use, Docker 29.9.1 **rootless** on cgroup v2, podman 5.7; `kubectl`, `helm`, `kind`, `tofu`
  and `nic` are not on `PATH`. The repository's pack is 546 MiB, which is what ArgoCD clones per
  cluster when the monorepo is the GitOps source.

### Operator rulings (2026-10-31)

1. **Target.** Local kind first, as an attended bring-up of the same class as Story 12.7 on CRC;
   Hetzner k3s (1 master + 2 workers `cpx31`, Longhorn RWX, Let's Encrypt, a real domain) is the
   second story, never the first.
2. **nebi-pack is in from day one:** installed before the data-science pack, so the pack runs as
   upstream ships it (`nebi.remote.enabled: true`).
3. **Chain shape:** this dated section on the station Dream; no standalone Dream, no fold exemption.
   `bmad-spec` mints the capabilities on `spec-pyforge-steward`; the stories live in steward's
   `epics.md`.
4. **GitOps repository: the monorepo, on a branch of its own.** kind uses `repository.local`. A
   cloud cluster uses `repository.existing` pointed at `rxm7706/local-recipes`, `branch:
   gitops/<project_name>` and `path: gitops/<project_name>`. That branch is written by `nic` and
   nothing else: never `main` (NIC's commits bypass PRs, `detectors-ci` and the commit-msg hook),
   read-only for agents, and it needs a `protected-refs` rule of its own before the first cloud
   deploy. The config file lives on `main` at `src/platform/deploy/nic/<project_name>.yaml`. The
   repository is public, so ArgoCD reads it anonymously and the cluster's manifests are public too;
   secrets stay in-cluster.

### What it looks like when real

- `pyforge steward deploy --profile nic` (the verb shape is the Spec's to settle) wraps `nic validate`,
  `nic deploy`, `nic kubeconfig`, `nic outputs` and `nic destroy` over a tracked config, with
  secrets read through `keys` from an untracked `.env`.
- On this host: `kubectl get applications -n argocd` shows every NKP application and both packs
  `Healthy`; `https://hub.nebari.local` signs in through Keycloak; a `small-instance` server spawns
  with `/shared` mounted; the landing page shows the JupyterHub and Nebi cards.
- On Hetzner: the same config shape with `cluster.hetzner`, Longhorn as the RWX class, a Let's
  Encrypt certificate, and the `gitops/<project_name>` branch as ArgoCD's source.
- Later, optionally: a scheduled canary through `nebari-dev/deploy-nebari-action` (it destroys what
  it deploys by default).

### Constraints

- The infra-kinds lock holds (PostgreSQL + Redis + Kubernetes): NKP *is* Kubernetes; Longhorn and the
  NFS server are StorageClasses, not a fourth kind; no MinIO.
- AD-16: CLIs are pixi-provisioned. `nic` comes from the estate's own recipe (or the
  `prefix.dev/github-releases` channel, a Spec question); `kubectl` and `helm` are already pinned;
  Docker stays the one system tool. kind needs no OpenTofu; cloud providers get conda-forge
  `opentofu` through `NIC_TOFU_PATH` (the 2026-09-09 air-gap ruling above).
- Rootless Docker must bind ports 80 and 443 for kind: `net.ipv4.ip_unprivileged_port_start=0`, or
  the port override in `local-config.yaml`. The host's disk is at 90 %; the kind node image and the
  pack images are tens of GB.
- One PR verdict: Warden's digest policy covers the charts and images ArgoCD pulls from OpenTeams
  repositories; `provenance-collector-pack` stays a candidate Warden plugin source (shape 4 above).
- No secret ever enters `src/platform/deploy/nic/` or the `gitops/*` branch.
- No outward dispatch: no new repository, no upstream PR, nothing on Hetzner, without the operator.
- The capability-ledger mode (`A-only` with an expiry, or `rebuild` on B) is the Spec's first
  decision; this section does not pre-empt it.

### Non-goals

- The Foundry as a Nebari Software Pack (shape 6's other half).
- Replacing the Foundry, or any platform service it already runs, with NKP.
- nebari-classic, Dask Gateway, or any pack other than nebi-pack and the data-science pack in the
  first two stories.
- AWS, GCP or Azure before Hetzner has run.
- Promoting NKP past a dev or pilot posture while NIC's README still says "not yet suitable for
  production".

### Operator-owned, never dispatched

The `GIT_TOKEN` PAT and its scope; `HETZNER_TOKEN` and Hetzner spend; the domain and its DNS; the
`protected-refs` rule for `gitops/**`; the `/etc/hosts` lines and the unprivileged-port sysctl on
this host; the ruling on the capability-ledger mode.

### Open questions for the Spec

1. The steward verb: `deploy --profile nic` beside the OCP profile, or `provision --substrate nic`?
2. How a pack's ArgoCD `Application` is authored and versioned: hand-written under the tracked
   config, or regenerated by `nic deploy --regen-apps`?
3. `nic` provisioning: the local recipe published to the estate channel, or the upstream
   `prefix.dev/github-releases` channel pinned in `pixi.toml`?
4. Keycloak on kind: does the hub's direct OAuth (and nebi-pack's) need the chart's
   `keycloak.backchannelURL` split-horizon, or a real cluster (NIC #613)?
5. Which steward epic carries the two stories, and whether the Hetzner story is `blocked` until the
   operator-owned items exist.

### Kinships

- [`pyforge-unifying-strategy.md`](pyforge-unifying-strategy.md) — the infra-kinds lock; its
  sequencing note already places "the NIC profile" in the Foundry's first run.
- [`pyforge-mason.md`](pyforge-mason.md) — the `nic` and `frames` recipes (CAP-56's lane) and the
  environment that pins them.
- [`pyforge-warden.md`](pyforge-warden.md) — the digest policy on ArgoCD-pulled charts and images.
- [`pyforge-atlas.md`](pyforge-atlas.md) — an SBOM and vulnerability read of the pack images.
- The 2026-09-17 intelligence-hub section above — shape 6, the RB-2 and RB-3 reads, the standing
  rulings this section amends.

### Realization log

- **2026-10-31** — Seeded by the four operator rulings after a verified read of NIC 0.17.0, the
  data-science pack 0.1.7, nebi-pack and NIC's provider guides. `recipes/nebari-infrastructure-core`
  moved to 0.17.0 the same day (PR #2343). Next: the `spec-pyforge-steward` memlog entry, then
  `bmad-spec` mints the capabilities, then the PRD requirement, the deploy-profile AD and the two
  stories. → **Minted the same day:** CAP-176..CAP-178 on `spec-pyforge-steward` (the cluster, the packs,
  the gitops branch), FR-50..FR-52, no AD moves, Epic 118 / Stories 118.1–118.3 (`backlog`); the Spec's Open
  Questions carry the Keycloak-on-kind and `nic`-channel questions for the stories to settle.
- **2026-11-01** — Ruling 4 addendum (steward Story 118.8, after a read-only pass over the NIC 0.17.0
  source). The operator ruled on 2026-11-01 that `nic` alone writes `gitops/<project_name>`, under its own
  deploy key, and that a non-local `deploy nic up` needs the operator's `--yes` behind a `session_denials`
  entry; the `/shared` waiver on rootless kind is ratified. The source read showed that NIC's cloud clone
  is a temporary directory that exists only inside `nic deploy`, and that its commit stages everything in
  that clone as `Nebari Infrastructure Core <nic[bot]@users.noreply.github.com>`. So the operator ruled on
  2026-11-01 that, on a cloud config, steward applies the pack Applications to the cluster with `kubectl`
  and never commits or pushes; on kind it keeps committing into NIC's local directory. The deploy key
  (`GITOPS_DEPLOY_KEY`) replaces the `GIT_TOKEN` PAT, a `gitops/**` server ruleset whose only bypass is that
  key does the enforcing, and no secret-shaped value enters the tracked config or the rendered tree.
  CAP-176, CAP-177 and CAP-178 are amended on `spec-pyforge-steward` (its memlog's 2026-11-01 entries carry
  the record); Story 118.3 is amended to match and stays `backlog` until its operator-owned inputs exist.
  Story 118.7 put `kubectl` and `helm` into the `pyforge-steward` environment the same day.

## 2026-11-10 — Cutover readiness: the steward Spec, suite and shared surfaces tell the truth

*Appended 2026-11-10 as a dated section (CHAIN-STANDARD § 3, step 1). It is steward's half of the
operator's cutover-readiness rulings of that day (`pyforge-unifying-strategy.md` § Realization log, the
2026-11-10 entry and its two addenda): steward keeps what works and makes it rebuildable from Dream,
memlog and Spec. Nothing here changes the Foundry's shape; the Unifying Strategy owns it.*

### The cutover control plane (steward Epics 120 and 121)

`steward cutover plan` generates and validates the capability ledger, and `apply` and the move manifest
retire. `pyforge.cutover_root` is the writer lock: a chain write off the writer is refused in session, and the
operator flips the flag by hand, with no loop running, once the Launch slice is proven. The nine Frames become
pointers to the seed (the station Dream and the Spec memlog), and the frame-spec pin moves. Story 121.5 is
minted `blocked` as the expiry anchor of the host, platform and portal rows, and Story 44.1 retires like 44.4
to 44.6. This binds `spec-python-foundry-cutover` (`fnd:CAP-2`, `fnd:CAP-8`, `fnd:CAP-9`, and the markers of
the rest), `spec-foundry-regenerate-not-fold:CAP-1` to `spec-foundry-regenerate-not-fold:CAP-5`,
`spec-foundry-capability-ledger:CAP-1` and `spec-foundry-capability-ledger:CAP-2` and
`spec-pyforge-steward:CAP-6` and `spec-pyforge-steward:CAP-53`, and adds no product behaviour. Its one new
flag is the kill switch `pyforge.steward.cutover_ledger_write` over the ledger generator's two write modes
(`cutover_ledger.py`; registered by Story 124.4): a switch on a new verb mode, not a retrofit, which the
second addendum's ruling 5 forbids. → **Minted the same day:** Epic 120 (Stories 120.1–120.5) and Epic 121
(Stories 121.1–121.7, with 121.5 `blocked`), each with its ledger key and tracked story spec; the three
cutover Specs take memlog entries and one re-derive each; no FR and no AD at mint (the spine's `fnd:AD-24` to
`fnd:AD-26` are Story 120.1's).

### The steward Spec, suite and shared surfaces (steward Epics 122 to 124, and Story 29.5)

The fleet audit of 2026-11-10 found the steward Spec naming a gone verb (`steward deploy dashboard`) and a
script that was never written (`scripts/station_suite_ci.py`), 18 `(ready)` markers on finished work, two
shipped duties (`restore --drill`, `revoke --sub`) with no capability, 21 of 30 `pyforge.steward.*` flag keys
unspecced, 144 of 178 capabilities cited by no test, and A-tree paths, the repository slug and a
`pyforge.doctor` import in source. Under the operator's rulings of that day steward keeps what works and makes
it rebuildable from Dream, memlog and Spec: markers and text follow the tree (`CAP-2` retires, superseded by
`CAP-168`); the public contract is one companion, `contract.md`, with a meta-test that fails when the code has
more; every capability names its source modules and tests in `oracle-map.md`; one module, `root_layout.py`,
names this root's layout and repository, and those identity constants stay with this checkout (they do not
follow the root of record); help and output cite today's capability ids; `steward session check` takes
`bmad-drift-check`'s verdict everywhere, so its bmad-method finding can fail; and `estate plan` refuses when
its pixi dry run fails. Steward also lands what every station needs on the surfaces it owns: live-tree task
halves and CI jobs for six stations, core and the testing kit; the Python 3.14 floor in its manifests and one
re-lock; the cutover-ledger kill switch in the flag tree; personas that name the MCP tools their station's
face really serves; and the pending skills recompile (Story 29.5), which runs last. It binds
`spec-pyforge-steward` (`CAP-179` to `CAP-182` minted; the markers Story 122.1 lists and the text of `CAP-2`,
`CAP-4`, `CAP-5`, `CAP-6`, `CAP-7`, `CAP-26`, `CAP-38`, `CAP-43`, `CAP-46`, `CAP-53`, `CAP-70`, `CAP-93`,
`CAP-117`, `CAP-122`, `CAP-139`, `CAP-153`, `CAP-159`, `CAP-161`, `CAP-167` and `CAP-175` amended in the memlog
at mint and rendered by Story 122.1) and `spec-pyforge-unifying-strategy` (`spec-pyforge-unifying-strategy:CAP-4`,
`spec-pyforge-unifying-strategy:CAP-14` and `spec-pyforge-unifying-strategy:CAP-16` amended by Story 124.5;
`spec-pyforge-unifying-strategy:CAP-20` cited), and adds no product behaviour and no retrofit kill switch:
`restore` and `revoke` stay unswitched, a deferred-work row.
→ **Minted the same day:** `spec-pyforge-steward:CAP-179` (the public contract), `spec-pyforge-steward:CAP-180`
(restore and revoke, `shipped` since their duties landed on 2026-09-02), `spec-pyforge-steward:CAP-181` (the
oracle map) and `spec-pyforge-steward:CAP-182` (one root-layout module), with FR-53 to FR-56 on the PRD and no
AD; Epic 122 (Stories 122.1–122.5), Epic 123 (Stories 123.1–123.3) and Epic 124 (Stories 124.1–124.5), each
with its ledger key and tracked story spec; Story 29.5 amended in place (Surface and Deps).

### Realization log

- **2026-11-13 (cutover readiness, closed)** — Stories 120.1 to 120.5, 121.1 to 121.4, 121.6, 121.7, 122.1 to
  122.4, 123.1 to 123.3, 124.1 to 124.5 and 29.5 are built and reviewed on branch `cutover-readiness-2026-11-10`;
  Story 121.5 stays `blocked` as the host anchor, Story 44.1 retired at mint, and Story 122.5 closes the chain.
  `spec-pyforge-steward:CAP-153`, `spec-pyforge-steward:CAP-166`, `spec-pyforge-steward:CAP-179` and
  `spec-pyforge-steward:CAP-181` read `(shipped 2026-11-12)`, and `spec-pyforge-steward:CAP-182` reads
  `(shipped 2026-11-11; not met: every other module derives from it, DW-steward-123-2-2)`;
  `spec-pyforge-steward:CAP-180` was minted shipped. The steward Spec's memlog and the host Spec's memlog each name,
  in one `Surface reconcile` event, every path the change moved on their surfaces, for doctor Story 58.4's scoped
  stamps, and the host's companion `stack.md` now cites `pyforge-atlas:AD-13`. The brief, PRD, spine and `epics.md`
  are re-stamped 2026-11-13; no readiness report is due before 2026-12-01 (the 2026-09-09 gate's shelf life ends
  2026-12-08). The gaps the rulings keep are tracked ledger rows: DW-steward-121-1 to DW-steward-121-4,
  DW-steward-cutover-2026-11-10-1 (resolved by Story 123.3) to DW-steward-cutover-2026-11-10-12, DW-steward-121-6-1,
  DW-steward-121-6-2, DW-steward-122-4-1 and DW-steward-123-2-2. The ledger keys move to `done` in the change's
  ledger close. Owner `spec-pyforge-steward`.
- **2026-11-17 (the laptop preflight) — Found:** on the operator's macOS laptop (osx-arm64, the default install of
  fnd:CAP-12) a full-scope `pr-preflight` at main `33c96fd0bb` is red on 13 lanes and about 45 tests, none of them
  a defect CI's Linux runners see. Five causes: `git` resolves to pixi's global trampoline, which panics on non-UTF-8
  arguments, and no git identity is configured, so tests that commit without setting one fail and one test that
  expects a commit without identity to fail passes instead; APFS refuses a non-UTF-8 file name; `/tmp` is a symlink
  to `/private/tmp`, which two tests and `marshal seed update` compare unresolved; four places assume Linux
  (`os.sched_getaffinity` in the preflight module, `/proc` in core's process start time, GNU `find -printf` in a
  workflow snippet the tests run, `flock` in `scripts/platform-ci-local.sh`); and two lanes need a local service or
  binary nobody names (scribe's PostgreSQL on 5433, Playwright's Chromium). **Ruled** (2026-11-17, operator: "dont
  want to skip preflight skip - why cant we fix all the underlying issues?", then "Same PR"): the causes are fixed,
  not skipped, on the documentation refresh's branch `docs-full-refresh-2026-11-17`. **For steward:** this entry
  binds one chain, `spec-pyforge-steward`, and realizes the preflight capability's own promise that the preflight
  answers: no capability text moves. It decomposes as Epic 125, four stories: steward's suite and the preflight
  module; marshal's and core's suites and the seed update path; doctor's, mason's, scribe's and the scripts
  suites; and the laptop's local prerequisites written where the preflight how-to is. A test is made to pass
  where the host can do what it asks; where the host cannot (a file name APFS refuses), the test says so by
  probing the capability, never by naming a platform.
- **2026-11-18 (macOS is a first-class development host) — Ruled** (operator ruling of 2026-11-18: "THIS MACHINE WILL BE A FIRST CLASS DEVELOPMENT HOST -- JUST FIX ALL THE DEFERRED ROW ITEMS NOW.. AND NOT LEAVE ANYTHING FOR LATER", "JUST USE ctranslate2 and remove the other one", "we should continue to support manticore and antigravity", "we still want to do everything in this session as one PR"): the operator will dispatch marshal
  work from the macOS laptop, so what Epic 125 left as deferred work and capability-probed skips is fixed now, in the
  same PR (#2373). **For steward:** this entry binds `spec-pyforge-steward` (the preflight and environment
  capabilities, no text change) and decomposes as Epic 126, six stories: the checkout is clean on a case-insensitive
  filesystem (`recipes/CTranslate2` and its warden corpus twin are removed; `recipes/ctranslate2` stays); every
  environment carries `git`, and macOS carries bash 4 and GNU find; steward's remaining Linux assumptions and stale
  operator text; marshal's zombie check and remedy strings; the four compiled station skills; and the close, in which
  every row Epics 59 and 125 opened reads resolved. Doctor Epic 60 and mason Epic 40 carry the rows those stations own.
- **2026-11-21 (the corridor's records live in the platform's database) — Ruled** (operator ruling of 2026-11-21 on
  `DW-steward-126-3-1`, "Platform host"): steward's corridor duties (`load`, `passport`, `quarantine`, `glass`) need a
  Django project and a migrated database, and no environment shipped one. The platform host is their home: the
  `django-steward` portal package declares `pyforge.steward.dashboard` as an app the host installs, so the corridor
  tables migrate into the platform's PostgreSQL 17 — the "existing Postgres app" the corridor's Dream entry of
  2026-09-17 and CAP-141 name — and the duties run with the platform's settings in `-e platform-dev`, which already
  carries the steward CLI, Django and both PostgreSQL drivers. `src/platform/` still imports no `pyforge.*`: it reads a
  portal package's declared apps by name, as it already reads the portals themselves. Rejected: a settings module in
  the `pyforge-steward` environment, which would keep the records apart from the platform or make a second owner of
  its migrations. **For steward:** this entry binds `spec-pyforge-steward` CAP-139, CAP-141 and CAP-143 (realized, no
  text change: the ruling makes their stated intent true rather than adding a capability, so no CAP is minted, which
  corrects the deferred row's guess that either choice was a new one) and decomposes as Epic 127, two stories: the
  platform host installs the corridor app; the corridor duties run against the platform's database, the corridor
  how-to says how, and the row reads resolved.
- **2026-11-21 (the platform suite runs on a macOS laptop) — Ruled** (operator, 2026-11-21, on Epic 127's PR: "why - The
  platform suite and its mypy step, which can't run on this Mac, cant we fix this"): the platform's Linux-only
  `platform-ci-test` environment was the one CI lane a macOS laptop could not replay, so a change under `src/platform/`
  reached CI with its suite and mypy unrun. The environment now solves for macOS as well (rcssmin takes the noarch
  floor the platform image already runs, since conda-forge publishes 1.3.0 for linux-64 only), and carries the
  `host-tools` git; the station CLI's tracked-recipe lookup finds the host environment's git before the system's,
  since `/usr/bin/git` on a laptop without the command-line tools is only the Xcode stub; and the promotion tests read
  the scanned environment's Python version rather than their own. **For steward:** this entry binds
  `spec-pyforge-steward` CAP-175 and CAP-5 (realized, no text change) and decomposes as Epic 128, one story.
- **2026-11-21 (a killed test run leaves no server behind) — Ruled** (operator, 2026-11-21: "Yes, fix it here", on the
  leaked stand-in servers): the platform-ci-local tests' stand-in `postgres` and `redis-server` are shell stubs that
  exec `sleep 999999` in a session of their own. A finished test reaps them, but a test process that is killed (a
  preflight stopped mid-run) leaves them for about 11.5 days, and they kept a later preflight's steward lane waiting for
  over an hour on 2026-11-21. Each stand-in now lives a bounded time (600 s by default), so a killed run's leftovers
  exit by themselves. **For steward:** this entry binds `spec-pyforge-steward` CAP-175 (realized, no text change) and
  decomposes as Epic 129, one story.
- **2026-11-22 (the changes page has its input, and the marketplace wears the site's theme) — Ruled** (operator,
  2026-11-22, on the UX review of the live Pages site recorded in herald's Dream, the entry of this date: "Wire Up
  the input"; dark by default; one PR): `/changes/` has said "the `changes.json` build input is absent" since herald
  Story 43.6 because no Guild step of `pages.yml` writes it (`DW-steward-43-6-1`). The Pages workflow now writes
  `changes.json` before the build, from the first-parent merges to `main` in the 30 days before the built commit,
  with the station read from the merge subject and every time taken from the commit, never the clock, so an
  unmoved tree still hashes the same and skips its deploy. The other two inputs of that row
  (`marshal-status.json`, `herald-progress.json`) stay open on it. The marketplace's pages are the other unthemed
  part of the site: a serif light page with no header and no way back. They read the site's theme variables, light
  and dark, stay readable opened alone, and say "skill · unverified" in words an outside reader follows; the site
  header on them is herald's to give at assembly. **For steward:** this entry binds the Pages duct and the
  marketplace pages' capabilities on `spec-pyforge-steward`, named by the Spec's re-derive, and decomposes as one
  epic, two stories.
- **2026-11-21 (Playwright's browsers come from pixi) — Ruled** (operator ruling of 2026-11-21: "first Write it up as a Dream entry and a Story, so it's planned but not built yet. then Do steps 1, 2 and 4 now. Settle on one Playwright driver across the estate, add macOS and Windows downloads and checksums to the browser recipes, build them locally, and wire the packages into the environments behind a local channel. All of that lands in a PR; only step 3, publishing to a channel, waits for you. use SelfExplainML to publish"): every
  environment that drives a browser gets Playwright's browsers as conda packages, not from `playwright install`'s
  download at run time. The six repackaging recipes under `recipes/playwright-*` exist for linux-64 only and pin
  revisions of a driver the estate no longer runs everywhere: pixi resolves `playwright` (the Node driver, which
  dictates the browser revisions) to 1.63 in some environments and 1.64 in others. **For steward:** this entry binds
  `spec-pyforge-steward` (the environment capability, CAP-5; no text change) and decomposes as Epic 131, one story:
  one driver across the estate, the six recipes on linux-64, osx-arm64 and win-64 with a checksum per download, built
  locally, and wired into the browser-driving environments behind a local channel. The packages repackage Google's
  Chrome for Testing under its terms, so they are not conda-forge material: they publish to the private channel
  `SelfExplainML`, an operator act; until it is done the lock cannot name them and the PR stays a draft.
- **2026-11-24 (the flip's loop guard reads the state bmad-loop writes) — Found:** a code review of main
  `7da08791f3` found that `steward cutover flip` cannot see a running loop. Its guard reads a `status` or `state` word
  from every `state.json` under `~/.bmad-loops`, and bmad-loop's run state carries neither: it carries `finished`,
  `stopped` and `crashed`. A run state serialised from the installed `bmad_loop.model.RunState` read as not running,
  so the writer lock could move under a live run; the tests used a hand-written `{"status": "running"}`.
  **Ruled** (operator rulings of 2026-11-24: "documentation update and verification - we want to ensure all documents are up to date accurate and verfied to be current", "do a deep code, .md, github pages content review across the entire repo", and, on the review's findings, "Docs and high code"). **For steward:** this entry binds `spec-python-foundry-cutover` (the root-of-record flag is the
  writer lock, fnd:CAP-8, whose text already says a flip is refused while a loop runs; no text change) and decomposes
  as Epic 132, one story: a run's state under `<loop home>/.bmad-loop/runs/<run id>/` is running until it reads
  finished, stopped or crashed, a paused run counts, and a run state that cannot be read refuses the flip. The loop home follows marshal's
  `BMAD_LOOP_HOME_ROOT`, a bare run in the checkout's own `.bmad-loop/runs/` is read too, and the refusal names the
  state file and how to end a run that was abandoned without being marked over. Steward
  reads the file bmad-loop writes and imports nothing of marshal's. No flag is added: the guard is the gate.
- **2026-11-25 (the review's lower-severity defects are reproduced, then fixed or closed) — Found:** the code review
  of main `7da08791f3` left four open rows on steward's deferred-work ledger that name code, not text:
  `DW-steward-review-2026-11-24-1` (`suite advance` edits the checkout and then always fails its publish step,
  `guards lacking --spec` exits 70 on a missing file and `main()` returns any integer a duty raises as `SystemExit`;
  `keys exec` relaying its child's code was reported too and is the documented pass-through),
  `DW-steward-review-2026-11-24-2` (workflow and script defects: a boolean input compared to strings, a pixi task that
  does not exist, a push flag git lacks, a two-hour tick, a task pointing at no script, `setup-pixi` steps with no
  `pixi-version`, an export truncated before it runs, two time zones on one page, and four reviewer-reported items),
  `DW-steward-review-2026-11-24-3` (`platform-ci-local -- --test` asks for a container engine it does not use and
  builds an ASCII database under a `C` locale) and `DW-steward-review-2026-11-24-5` (kernel and portal code: the
  `pyforge` front door buffers its child, the testing kit's diff guards diff against the tip of the base, two portals
  misread the caller's identity, the MCP sidecar does not check the station scope, and a portal imports a station
  dashboard at module level). Most were reported by a reviewer and not re-traced by the session lead.
  **Ruled** (operator ruling of 2026-11-25: "can we close and complete these too - * DW-doctor-61-1-1: four governance Specs need a re-derive on your render route. * The lower-severity code defects from the review, as open deferred-work rows on eight stations' ledgers."). **For steward:** this entry binds `spec-pyforge-steward` (CAP-1, the
  `keys` CLI; CAP-22, the end-to-end advance; CAP-55, the guard library; CAP-167, the pin path; CAP-168, the Pages
  workflow; CAP-175, the preflight and the platform suite; each realized, no text change) and
  `spec-pyforge-unifying-strategy` (CAP-3, CAP-4, CAP-5, CAP-6 and CAP-12; each realized, no text change), with
  `spec-pyforge-core:CAP-11`, `spec-pyforge-marshal:CAP-272` and `spec-pyforge-testing-charter:CAP-3` read and not
  changed, and decomposes as Epic 133, four stories, one per row: steward's own duties (133.1), the workflows and
  scripts steward runs (133.2), the platform suite's local replay (133.3), and the kernel, the testing kit, three
  portals and the MCP sidecar (133.4). Every defect is reproduced before it is fixed: a test or a command that fails
  on the unchanged tree comes first, and a defect the tree does not show is closed as not a defect, with the reason
  written on its story spec. Each is a fix, so no flag is added. The session hook's row
  (`DW-steward-review-2026-11-24-4`, owner governance) is not in this Epic.
- **2026-11-25 (the open rows close, and one verb says whether a machine is ready) — Found:** two things, on a new
  macOS laptop. First, the review of main `7da08791f3` and the stories that closed it left six rows open that no story
  carried: `DW-steward-133-2-1` (the promotion script records the local image ID under `images.*.digest`, an operator
  decision), `DW-steward-review-2026-11-24-4` (the session hook `.claude/hooks/pre-shell.py` is skipped by a prefix or a
  second spelling of a flag, and `.claude/hooks/post-tool-call.py` is registered by no harness), `DW-doctor-62-1-1`,
  `DW-herald-54-1-1` and `DW-scribe-35-1-1` (three compiled station skills that predate their code) and
  `DW-atlas-review-2026-11-24-2` (the atlas package's `AGENTS.md` calls the package half the whole suite). Second, the
  laptop met what it lacked one failing lane at a time: no docker or podman, no `gh` on `PATH`, a `C` locale, no token
  kit, no hooks, a stopped scribe cluster and no browsers. `steward init` checks four tools from a list written in
  `bootstrap.py` and fails every machine without podman, and `validate-fast` and `initrepo` fail with it; nothing says
  whether gh is signed in, an environment is in the lock for this platform and materialized, or a container engine, a
  cluster tool or a pull secret is there, and the path from a bare machine to a working one is spread over six pages.
  **Ruled** (operator rulings of 2026-11-25, in session: "fix all these issues / left open items"; on
  `DW-steward-133-2-1`, "Registry digest": record the registry manifest digest after a push, record the image ID under a
  separate `image_id` key and leave `digest` empty when nothing is pushed, and the deploy verifier checks whichever is
  present; on the machine, "this machine is missing several software / configutation items - becuase it was a new machine - shouldnt there be a way to check that all required software (docker, ocp etc) and all required configuration (gh, env variables) and all enviornments resolved and work on this new machine" and "doccumentations procedures, autmation enviornment setup and checks should be part of onboarding a new developer, a new machine to build. test, verify and run pyforge locally - on a desktop, as a container, as a pod etc", answered "Plan and build now"). **For steward:** this entry binds `spec-pyforge-steward` twice. The open
  rows bind capabilities that already state the behaviour (CAP-5, the closed `session_denials` list; CAP-165, the
  protected refs; CAP-175, the platform suite's local replay and each station's two-halved suite; each realized, no
  text change), `spec-pyforge-unifying-strategy` (CAP-15, every station teaches an agent its own work, and the
  Constraint that deploys pin an image digest with a recorded Warden verdict; no text change), with
  `spec-pyforge-doctor:CAP-96`, `spec-pyforge-herald:CAP-1`, `spec-pyforge-scribe:CAP-26` and
  `spec-pyforge-scribe:CAP-27` read and not changed, and decompose as Epic 134, four stories: the promotion's digest
  (134.1), the session hook (134.2), the three station skills (134.3) and the atlas package's agent instructions
  (134.4). The hook is tightened only: the two false denials its row names loosen a safety hook and stay an open row
  for the operator, and `session_denials` gains no rule and loses none. A compiled skill and a `bmad:context` block are
  written by their own skills, never by hand. Each is a fix, so no flag is added. `DW-mason-41-1-1` ("Exit 1 on
  failure") is mason's own Story, on mason's Dream. The machine check is a **new capability** on `spec-pyforge-steward`,
  CAP-183, minted from this entry: one read-only verb says whether this machine can do desktop, container or pod work,
  from a tracked list of checks. `steward init [--profile NAME ...] [--class CLASS ...] [--deep] [--list] [--json]`
  reports five profiles (`desktop`; `container`, which requires it; `pod`, `ocp` and `nkp`, which require `container`,
  `nkp` on linux-64 only) from the rows of `docs/governance/machine-readiness.yaml`, in four classes: required
  software, required configuration, environments, and usable. Every row that is not ok names its remedy as an exact
  command and says whether an agent may run it or it is the operator's; an installer and a sign-in are always the
  operator's. The verb installs nothing and writes nothing, composes the checks other verbs already make (`session
  check`, `provision --verify`, the realization register's probes, another station's own doctor read by exit code) and
  never writes one twice; adding a requirement is a row, and only a new kind of probe is code. `init` is extended and
  no duty is added, so the duty count stays 31; a bare `init` is the desktop profile, so `validate-fast` and `initrepo`
  no longer need a container engine. It amends what CAP-48's `init` reports and works with CAP-5, CAP-152, CAP-167 and
  CAP-176. The data file sits beside the realization register under `docs/governance/`, not under `docs/foundry/`: it
  describes this root's machines and is `A-only` until `pyforge.cutover_root` flips to `foundry`, when the second root
  rebuilds it. A readiness check is a detector, so it runs behind no flag (`flag-exempt: detector-or-gate`). It
  decomposes as Epic 135, three stories built in order: the tracked checks and the desktop profile (135.1), the
  container, pod, ocp and nkp profiles (135.2), and one tutorial, `docs/tutorials/onboard-a-machine.md`, that takes a
  bare machine to a ready verdict per profile, with the steward skill regenerated (135.3). Out of scope: installing or
  signing in to anything, starting a cluster or a database, cloud targets, and replacing `session check`, `estate
  verify` or the preflight.
- **2026-11-25 (the rows a lapsed blocker held close) — Found:** a sweep of the eight deferred-work ledgers for
  rows left open on purpose. 1,090 rows read `open`; 22 of them give a named blocker as their reason (steward 15, atlas
  6, scribe 1). Each was read against the tree. For twelve the blocker was the scope of the change that wrote the row,
  the 2026-11-10 cutover-readiness change (PR #2371, landed), or a decision that change would not take: two steward
  modules that spell the station-packages directory by hand (`DW-steward-123-2-2`), three package-data files that cite
  an absorbed Spec's capability id (`DW-steward-122-4-1`), the host pipeline's import of steward's private
  `_default_transport` (`DW-steward-cutover-2026-11-10-3`), the eight personas' bare `FR-13`, `FR-11`, `CAP-15` and
  `CAP-16` (`DW-steward-cutover-2026-11-10-10`), 383 Story lines of steward's `epics.md` that cite a pre-fold id or
  none (`DW-steward-cutover-2026-11-10-9`), seven tests that skip in the only environment their suite runs in
  (`DW-steward-cutover-2026-11-10-8`, `DW-steward-cutover-2026-11-10-12`, `DW-scribe-cutover-2026-11-10-2`), six
  durations files the station-tests workflow names and nobody wrote (`DW-steward-cutover-2026-11-10-11`), seven atlas
  gate tasks that run only in `-e local-recipes` (`DW-atlas-46-1-4`), and atlas's `DW-atlas-46-1-1` and
  `DW-atlas-46-1-6`. One waited on a ruling (`DW-atlas-46-1-7`). Two are the operator's acts on steward's own rows:
  `DW-steward-134-2-1` (the session hook's two false denials) and `DW-steward-135-3-1` (the steward skill's attended
  regeneration). Seven wait on the cutover. **Ruled** (operator rulings of 2026-11-25, in session: "find all the Still
  open by design items in the entire code base - we want to resolve them all", then "All 22 rows"; on the two scribe test
  rows, "No new lane": the tests run as steps of jobs that already install their environment, with no new ci-surfaces
  row or budget; on the seven cutover rows, "Leave them blocked"; on `DW-atlas-46-1-7`, "Layout-free URN"). **For
  steward:** this entry binds capabilities that already state the behaviour and mints none: `spec-pyforge-steward`
  CAP-182 (one module names the layout; its marker drops the qualifier naming `DW-steward-123-2-2`), CAP-179 (the ids
  the station cites are the Spec's; its `oracle-map.md` note is amended), CAP-175 (a station suite runs once, in
  shards sized by time), CAP-166 (every pausable CI surface is declared once; no row is added) and CAP-5 (station work
  runs in the station's own environment, never `local-recipes`), with `spec-pyforge-unifying-strategy` CAP-15 and
  CAP-16 (the personas) and pap:AD-2 (the host never imports `pyforge.*`; the dated carve-out DW-steward-74-1 stands
  and only shrinks). `spec-pyforge-core` (the testing kit's diff guard), `spec-pyforge-scribe:CAP-26`,
  `spec-pyforge-atlas:CAP-50` and `spec-pyforge-atlas:CAP-69` are read and not changed. It decomposes as Epic 136,
  eight stories: the two modules derive from the root layout (136.1), the three data files cite today's ids (136.2),
  the host imports the public name and the diff guard admits the four carved-out files (136.3), the personas qualify
  their ids (136.4), the Story lines are re-keyed (136.5), the seven tests run in a job (136.6), the durations files
  are written (136.7) and the atlas tasks move to atlas's environment (136.8). Atlas's three rows are atlas's Epic 53,
  on atlas's Dream. Each is a fix, so no flag is added. **Constraints:** no `blocked` key is flipped and the seven
  cutover rows keep their blocker (`DW-steward-121-2`, `DW-steward-121-3`, `DW-steward-cutover-2026-11-10-4`,
  `DW-steward-cutover-2026-11-10-5`, `DW-steward-cutover-2026-11-10-7`, `DW-atlas-46-1-3`, `DW-atlas-46-1-8`); no CI
  job, ci-surfaces row, budget or dependency is added; the session hook is not edited by an agent, so
  `DW-steward-134-2-1` closes when the operator applies the patch this change hands over; a compiled skill is written
  by `skf-update-skill`, so `DW-steward-135-3-1` closes on one attended run.
- **2026-11-25 (the remainder of the rows a lapsed blocker held) — Found and ruled:** the change that closed fifteen
  named-blocker rows (Epic 136, Stories 136.1 to 136.8; PR #2388) left two remainder rows and one review finding.
  `DW-steward-136-4-1`: six station skill briefs and four compiled station skills still cite `FR-13`, `FR-11`,
  `CAP-15` and `CAP-16` bare. `DW-steward-136-5-1`: 46 Story lines of steward's `epics.md` cite bare capability ids,
  102 cite none, and Stories 12.9 and 59.2 keep absorbed ids. The review of Story 136.6 found that its two lint-types
  steps have no `pr-preflight` lane. **Ruled** (operator, 2026-11-25, in session: "lets address these too", on a list that named the two
  rows, the missing local twin, the lock check made with a pixi other than the pinned one, and the doctor durations
  file written from a run with one failing test). **For steward:** this entry binds capabilities that already state
  the behaviour and mints none: `spec-pyforge-steward` CAP-159 (the preflight runs every lane a PR gates on), CAP-175
  and CAP-179, and `spec-pyforge-unifying-strategy` CAP-15 and CAP-16. It adds three stories to Epic 136: the two
  named-test tasks join `pr-preflight-lanes` (136.9), the six skills are regenerated by `skf-update-skill`, one station
  at a time (136.10), and each remaining Story line is traced through its story spec and the capability's intent
  (136.11). The lock is checked with the pinned pixi and doctor's live half is re-run for its durations file under
  Stories 136.8 and 136.7, which they amend. **Constraints:** an arrow is traced, never counted, so a Story line no
  record resolves keeps its text and is counted; a compiled skill is written by its own tool; no dependency, CI job or
  ci-surfaces row is added; `DW-steward-134-2-1` stays the operator's.
- **2026-11-25 (one declaration names every exit-code domain) — Found and ruled:** tracing `DW-steward-136-11-1`
  found that `spec-vocabulary-one-name-one-job` CAP-2 had two halves and the 2026-09-17 fold carried neither. Its
  status-set half shipped in Story 59.2 (doctor's `board.py`, `chain.py` and `status_body_consistency.py` read
  `docs/governance/guild-roster.json`). Its exit-code half never did: five domains are live, each spelled in its own
  module (doctor `{0, 2, 130}` where 2 is FAIL, warden `{0, 1, 2, 130}`, marshal `{0, 1, 2, 3, 4, 130}`, marshal
  `seed` `{1, 2, 3, 4, 5, 10}`, the detectors aggregator `{0, 1, 2}` where 2 is could-not-run), declared only in
  `docs/reference/judgement-vocabulary.md`'s prose, and `DW-VOCAB-2026-09-14-8` has read `partially-fixed` since
  2026-09-14. **Ruled** (operator, 2026-11-25, in session, choosing among "declared is enough", "unify for real" and "keep
  it open": "Unify for real": one machine-readable exit-code declaration in `guild-roster.json` that doctor, warden, marshal and
  `scripts/detectors.py` read). **For steward:** this entry mints `spec-pyforge-steward` CAP-184 (one declaration
  names every exit-code domain, and each verdict module reads it), re-homing the dropped CAP-2's exit-code half; it
  works with `spec-pyforge-core:CAP-3` (the shared `Lattice` mechanism) and CAP-137 (the roster's in-process mirror,
  the pattern `pyforge.core.exit_domains` follows). It decomposes as Epic 137, one story: the declaration and its
  core mirror, the aggregator reading it, and the pinning test and glossary checked against it (137.1); doctor's,
  warden's and marshal's verdict modules read it under their own Epics 63, 30 and 122, on their own Dreams.
  **Constraints:** no exit number changes; an installed package never reads the governance file; other stations' CLI
  exit codes stay with their own contracts; no flag.
- **2026-11-25 (Story 59.2's capability is re-homed) — Ruled:** `DW-steward-136-11-1` holds three Story lines that cite
  no live capability. Story 59.2 shipped the status-set half of `spec-vocabulary-one-name-one-job` CAP-2 (doctor's
  detectors read `docs/governance/guild-roster.json`), which the 2026-09-17 fold carried into no live Spec; its
  exit-code half is CAP-184 (Epic 137). Story 111.1 cites `spec-foundry-regenerate-not-fold CAP-7`, which that Spec
  does not define (its memlog's `CAP-7` entries are spec-one-chain-per-station CAP-7's, about that Spec's CAP-5).
  Story 41.4 keeps a bare `CAP-12`, while broker TLS is `spec-pyforge-unifying-strategy`'s 2026-09-02 red-team
  Constraint. **Ruled** (operator, 2026-11-25, in session: "Amend CAP-132" and "do the CAP-132 amendment and the story re-keys" (2026-11-25)). **For steward:** this entry amends CAP-132 (the Spec
  ladder is declared, and doctor's detectors read the declaration) and mints none; it decomposes as Epic 138, one
  story (138.1): the amendment, the three re-keys and the row's close. **Constraints:** `SPEC.md` moves only by a
  render; CAP-132 keeps its id and heading; no capability is minted to give a line something to cite; no code moves.
- **2026-11-25 (the session hook reads the commands inside a substitution) — Found and ruled:** probing the hook patch
  of `DW-steward-134-2-1` against `main` found a gap that patch did not open: `.claude/hooks/pre-shell.py` never reads
  inside `$(...)`, backticks or a process substitution, so `cat $(bash scripts/submit_pr.sh)` and
  `x=$(pixi add numpy)` pass a hook that denies the same command written plainly. **Ruled** (operator, 2026-11-25, in
  session: "Fix it as a Story" (asked whether the hook's gap inside command substitution should be fixed) and "do the hook-gap tightening story"). Closing it only adds denials, which an agent story may do (the Story 134.2 ruling, tightening
  only). **For steward:** this entry binds `spec-pyforge-steward` CAP-5 (each denial refuses every form of the command
  its reason names) and CAP-165 (realized, no text change) and mints none; it decomposes as Epic 139, one story
  (139.1). **Constraints:** no rule is loosened and `session_denials` does not change; a here-document body is text,
  never read as a command line; no flag.
- **2026-11-25 (the operator lands the push half of the hook patch) — Ruled:** `DW-steward-134-2-1` held two
  false denials of `.claude/hooks/pre-shell.py`: a redirection after `git push` read as the remote, and any token
  ending `submit_pr.sh` denied even when the command only reads the file. Removing either loosens the session hook, so
  no agent story carried it. Probed against `main`, the patch's `submit_pr.sh` half let a process substitution run the
  script and a redirection copy it past the hook; its push half removed the false denial and still refused every
  foreign remote. **Ruled** (operator, 2026-11-25, in session: "Push half only" (asked what should happen to the DW-steward-134-2-1 patch; the operator applied it with `git apply DW-steward-134-2-1-push-half.patch`) and "Yes, land it"). **For steward:** this entry binds
  `spec-pyforge-steward` CAP-5 (realized, no text change) and mints none; it decomposes as Epic 140, one story
  (140.1): the operator's patch lands unchanged and the row closes, the `submit_pr.sh` half declined.
  **Constraints:** nothing is loosened beyond the patch; `session_denials` does not change; no flag.
- **2026-11-26 (the declaration names five more exit-code domains) — Found and ruled:** the entry of 2026-11-25 declared
  the exit codes of doctor, warden, marshal, marshal's `seed` verb and the detectors aggregator, and left the other
  five command lines out by a stated boundary (Epic 137: herald, scribe, mason, steward and atlas "stay with their own
  public contracts and are not declared here"). A re-read of the source on 2026-11-26 found what that leaves: `3` means
  conda-forge-expert not found in mason, a conflict in herald, a documented refusal in steward and gate-failed in
  marshal, and only marshal's is declared; `70` exists in steward alone; each of the five spells its numbers in its own
  module and its own `contract.md`, and nothing holds the ten side by side. **Ruled** (operator ruling of 2026-11-26, on the convention gaps the removed cross-fleet section of the dossier listed: "rederive the open convention gaps and fix them all", then, on the list of those that need no further ruling, "Yes, start them"). That ruling
  supersedes Epic 137's boundary. **For steward:** this entry amends `spec-pyforge-steward` CAP-184 (one declaration
  names every exit-code domain) and decomposes as Epic 142, one story: `guild-roster.json`'s `exit_code_domains` and
  `pyforge.core.exit_domains` gain the domains `mason`, `herald`, `steward`, `scribe` and `atlas`, by member name and
  number; the glossary page shows ten rows; and a meta-test in steward's own suite holds the dispatcher's exit
  constants, and every `EXIT_*` constant in the package, to the `steward` domain. Mason, herald, scribe and atlas each
  bind their own suite to their domain under their own Dream entries of this date. **Constraints:** no exit number
  changes on any surface. These five have no verdict module, and their `contract.md` tests read the exit constants as
  literals, so each keeps spelling its own numbers and a test holds them to the declaration; none is rewritten to
  read it. No flag. The same story corrects one stale docstring it passes, `interfaces.py`'s list of duties.
  Owner `spec-pyforge-steward`.
- **2026-11-26 (a tag of another spine is written qualified) — Found and ruled:** steward's own spine defines `AD-1` to `AD-9`, and its source cites other spines' decisions bare: the jira spine's baseline and transport rules in `sync.py` (`AD-10`, and `AD-2` and `AD-5`, numbers steward's own spine also defines), the platform-library spine's static-export, reusable-app and storage rules in `deploy.py`, `cli.py` and `dashboard/`, the canopy's interpreter rule, and marshal's loop-home and seam decisions. **Ruled** (operator ruling of 2026-11-26 on the four open convention items: "go with your recommendations, start in the suggested order").
  Marshal's Dream entry of the same date extends `ad-citation-check` to station source. **For steward:** this entry
  binds the chain standard of `docs/governance/spec-one-chain-per-station` (its capability 9, the one page that holds the id grammar; realized with no text change)
  and decomposes as Epic 143, one story: each such tag is written with the prefix of the spine it means (`jira:`, `sld:`, `canopy:` and `pyforge-marshal:`).
  **Constraints:** comments, docstrings and message text only; no behaviour, exit code or flag moves; a bare tag that
  does mean this station's own spine stays bare. Owner `spec-pyforge-steward`.
- **2026-11-26 (MCP placement is one rule, and station state is one page) — Found and ruled:** every station's portal
  ships the mounted MCP face (`mcp_asgi.py`, `POST /stations/<name>/mcp`), as canopy:AD-5 says, and two base packages
  also hold MCP server code (atlas, whose tools the portal's face builds its server from; marshal, a stdio server for
  a local agent). No rule said which case is which, so the next station could not tell where its server belongs.
  Where each station keeps state was written nowhere in one place. **Ruled** (operator ruling of 2026-11-26 on the four open convention items: "go with your recommendations, start in the suggested order": write down what is already
  true for MCP placement and add a test; close state storage as answered, with a short reference page; no store is
  unified). **For steward:** this entry binds `spec-pyforge-unifying-strategy` (its capability 4, the service faces,
  realized with no text change), amends canopy:AD-5 with a placement clause, and decomposes as Story 143.2 in Epic
  143: a live-tree test holds one portal face per station, MCP server code in the two declared base packages only,
  and no portal face but atlas's importing its station; `docs/reference/station-state.md` says where each station
  keeps state, whether it is a record or derived, and what to back up. **Constraints:** no code moves and no flag.
  Owner `spec-pyforge-steward`.
- **2026-11-26 (one way to ask any station for JSON) — Found and ruled:** the stations spell the same request two ways.
  Doctor, herald and steward take `--json`; mason and warden take `--format json`; marshal is mixed, `--format json` on
  most verbs and `--json` on its `seed` verbs. No verb takes both. A caller scripting several stations, which is what an agent does, has to know which each verb takes, and a
  wrong guess is a usage error. **Ruled** (operator ruling of 2026-11-26 on the open convention items: "go with your recommendations, start in the suggested order" (the recommendation: one way to ask for JSON, by accepting both spellings on every station)). **For steward:** this entry mints one capability on
  `spec-pyforge-steward` (every station verb that prints JSON accepts both spellings) and decomposes as Epic 144, one
  story: `pyforge.core.cli_output.align_json_options` walks a built parser once and gives every parser that accepts
  one spelling the other, writing to the same destination; steward calls it on its own parser, and a repo-root test
  holds every station's built parser to it. Doctor, herald, marshal, mason and warden call it under their own Dream
  entries of this date. **Constraints:** nothing is renamed or removed, so every invocation that parsed before parses
  the same way; a `--format` that takes anything but `text` and `json` (ledger-query's formatter names, glass's
  export formats) is another option and is left alone; scribe (typer, no JSON option) and atlas (Kedro's command
  line, whose module entry points keep `--json` alone) are not aligned and the test names them with the reason; a twin is
  matched only when spelled in full, so no abbreviation that resolved before turns ambiguous; the compiled station skills are not edited. No flag:
  an added spelling of an option the verb already has. Owner `spec-pyforge-steward`.
- **2026-11-26 (the preflight runs a suite whole when its gate only judges) — Found and ruled:** the full preflight of
  the JSON-output change went red twice on mason's coverage gate: `pyforge.mason.cli` read 34.3% where the suite, run
  whole, gives 99.2%. Since the gates took `--report` they judge the union of the reports the station's own test
  lanes wrote and run no test themselves; the preflight's suite reduction still assumed the gate runs the unit
  tests, reduced mason's package half to the complement of that run, which selects nothing, and the empty lane wrote
  the report the gate then judged. It bites when a touched module's coverage comes from the package half (a module
  the live half covers well passes by accident). **Ruled** (operator ruling of 2026-11-26, "go with your
  recommendations, start in the suggested order": the change it blocks is that work, and a broken window in the
  tooling it runs through is fixed now, as its own Story). **For steward:** this entry binds `spec-pyforge-steward`
  (the pr-preflight, CAP-159, realized with no text change) and decomposes as Epic 145, one story: a suite lane is
  not reduced when its gate's command carries `--report`; the journal says why. Every station's gate carries it
  today, and a test says so, so the reduction applies again to a gate that stops. **Constraints:** no flag (a fix);
  the reduction code stays for a gate that runs its own tests. Owner `spec-pyforge-steward`.
- **2026-11-26 (two markers read shipped) — Ruled:** operator ruling of 2026-11-26: "lets fix these - and leave no broken windows" (spec-pyforge-steward:CAP-183 and spec-pyforge-steward:CAP-185 still read ready though their stories landed; mason's hidden mypy errors in cli.py; three marshal deferred rows and DW-mason-37-2), then "should close these too" (remove `--doctor` and `mason doctor` now rather than after a release; regenerate the two compiled station skills). **For steward:** Epic 147, one story (147.1): CAP-183
  reads (shipped 2026-11-25), Epic 135 having landed through 6db8d6e60f, and CAP-185 (shipped 2026-11-26), Story 144.1
  and its five relays having landed through 3556bd1f2e; a memlog decision and a render, markers only. **Constraints:**
  no intent or success moves; no flag. Owner `spec-pyforge-steward`.
- **2026-11-26 (the full preflight is ten minutes again, and a PR's CI waits on one serial job) — Found and ruled:**
  measured on `d039bc7de3`, on the laptop every preflight runs on (8 cores, 16 threads): a full preflight of a
  shared-surface diff, 50 lanes, takes 606 s in a fresh worktree and 652 s warm, where Wave 3 left it at 303 s on
  2026-10-27; the environment install is 15 s of that cold and 3 s warm. The machine is at 96% for the first 300 s
  and at 22 to 52% for the last 290 s. Eight merged PR heads of this day: CI wall 242 / 340 / 480 s (least, median,
  most), with `herald-live-test` (263 to 425 s, one serial pytest step) the critical path of seven. Causes, each read
  from a profile or the code: (1) `test_station_tests_trigger_map.py` caches its derivation per process, so every
  xdist worker computes it again (1,324 s summed over the module; `pyforge-steward-live-test` is 2,521 of about
  7,100 CPU-seconds); (2) `estate_realize._locked_version` parses the 3.95 MB `pixi.lock` with PyYAML's pure-Python
  loader on every call, eight times in one test (45.35 of 45.76 s; the C loader reads the same file in 0.54 s
  against 2.9 s, to an equal document); (3) the admission of Story 117.3 reads medians from green runs of the
  worktree's own journal alone, so a fresh worktree, which is every effort's first run, admits in declared order and
  gives each xdist lane `free_cores // pending_xdist` = 2 workers (`pyforge-marshal-test`: 95 s alone, 370 to 417 s
  in the run; the steward halves start at 132 to 254 s); (4) `scripts-lib-test`, `test-ci-meta` and herald's live half
  run without xdist; (5) a push runs the preflight again on a tree a green run already judged; (6) the Actions
  cache holds 41.7 GB against a 40 GB limit, 14.9 GB of it written from PR refs no later run can read; (7) the eight
  coverage-gate jobs each restore a station environment of 321 to 961 MB to run a script that takes a second.
  **Ruled** (operator, 2026-11-26: "Approve plan", on the ranked report and the fifteen-item plan of that day, its
  three defaults taken: a push reuses a green verdict of the same tree; the container work is the layer order and
  the ignore file only, no layer cache while the cache is over its limit; the gates keep their eight jobs and run
  in a small environment). **For steward:** this entry binds `spec-pyforge-steward` CAP-175 (the preflight and a
  PR's CI answer within a measured budget; realized toward its own success line, no text change) and CAP-154 (the
  pre-push hook; realized, no text change) and decomposes as Stories 117.14 to 117.18 on Epic 117: the derivation
  is computed once and the lockfile read by the C loader (117.14); a fresh worktree admits longest-first from the
  tracked budgets and an xdist lane's workers follow its expected work (117.15); the scripts-lib lane runs under
  xdist and builds its flag reports once (117.16); a push reuses the green verdict its tree already has (117.17);
  the PR workflows write caches from `main` only, and the `changes` job fetches no file contents (117.18). Three
  parts of the plan were measured and not built, each recorded in the 117.18 story spec: the gates in a small
  environment (the local preflight matches a gate lane to its CI step by environment; about 10 s of critical path),
  a shallower fetch for the detectors (they read commit dates and merge subjects), and the image layer order (no
  layer cache exists to reuse a layer, and the image builds do not run on a pull request). Doctor
  (the detector run measures its sources beside the script detectors; its slowest live tests), herald (its live half
  under xdist) and mason (the CFE meta suite) relay under their own Dream entries of this date. **Constraints:** no
  coverage floor, mypy setting, ruff rule or detector is weakened, removed or skipped; the station-tests path arrays
  are not narrowed (ruling D4, Story 98.1); no test is deleted or re-marked to gain time; a parallel run still exits
  non-zero when any lane fails and names the lane; every number in the PR is measured with the harness that
  measured the baseline. The verdict reuse carries no flag (`detector-or-gate`: a gated gate is a silent green) and
  an opt-out, `PYFORGE_PREFLIGHT_REUSE=0`. Owner `spec-pyforge-steward`.
  **Realization (2026-11-26, same change):** four measured full runs and an independent review sent Stories
  117.15 and 117.17 back once, and each story spec records what it found. The scheduler now sizes a lane by
  the CPU seconds its processes used (journaled as `cpu_seconds`; seconds times workers grew with every worker
  a lane could not use), starts the docs-site chain first and keeps its slot, and gives a heavy lane more than
  the minimum when a full run crowds the cores; the selection splits each workflow step's command once, where
  it split some 220,000 a run. `docs/governance/preflight-budgets.toml` is re-measured and gains a `[work]`
  table (a governance act, made here on the operator's "Approve plan"). The reused verdict is tied to the
  commit, the local day and half an hour, and a later red run of the same state takes it back: lanes also read
  state no hash covers, so a green run stands only for the push that follows it. What the measurements did not
  give: a full run of all fifty lanes stays bound by the machine (about 6,500 CPU-seconds on sixteen threads),
  so its gain is the smaller one; the larger ones are each lane alone, CI's jobs, and the push after a green run.
- **2026-11-26 (the full preflight is still bound by herald's builds, and a PR's CI by its longest jobs) — Found and ruled:**
  measured on `799ff9e627`, after PR #2405, on the laptop every preflight runs on (8 cores, 16 threads): a full
  preflight of all 50 lanes takes 543 s cold and 532 s warm, and `pyforge-herald-live-test` holds 465 s of it, its
  Astro builds running one after another in one xdist worker; with that chain gone the run is bound by about 6,000
  CPU-seconds on 16 threads. A PR that runs every workflow took 242 s (#2405): herald's two shards 181 and 204 s, of
  which 12 to 15 s install `uv` with `setup-uv` although `uv` is in herald's pixi environment; a warm PR took 168 s
  (#2406), bound by `scripts-suite`, which runs four suites one after another. Causes read from measurements: (1) an
  agent session runs every lane with `PYTHONDONTWRITEBYTECODE=1` (Claude Code exports it; the operator's terminal does
  not), so every xdist worker rewrites and compiles every test module again: marshal's collection takes 12.8 s
  without a bytecode cache and 3.4 s with one, and four lanes rerun with a warm cache used 10% less CPU (marshal 19%,
  atlas's live half 25%); (2) three tests of `test_platform_ci_local_concurrency.py` take about 33 s each, sleeping
  8 s in every stubbed `python` call of a slow run and starting the second run on a fixed one-second clock, and the
  CI shard that holds them takes 101 s where the shard beside it takes 21 s; (3) `marshal-live-test` is one 85 to
  103 s job. **Ruled** (operator, 2026-11-26: "Approved", on the root-cause breakdown and plan of that day, as
  proposed: the merge bar is not re-tiered, and the full local run is projected at 27 to 33% faster, short of the
  50% asked; CI and touched runs of the stations named are projected at about 50% and more). **For steward:** this
  entry binds `spec-pyforge-steward` CAP-175 (realized, no text change) and decomposes as Stories 117.19 to 117.22 on
  Epic 117: every lane writes bytecode, whatever the caller's `PYTHONDONTWRITEBYTECODE` (117.19); the concurrency
  tests start the second run when the first holds the lock, and a slow stub sleeps seconds, not eight per call
  (117.20); herald's live half runs as three CI shards without `setup-uv`, `scripts-suite` as two jobs, marshal's
  live half as two shards, and the steward live half's shard durations are measured again (117.21); and, found by
  measuring the first three with herald's, the docs-site slot holds the cores its widest lane will take and that
  lane runs first after the install (117.22), since herald's live half still ended the run on 2 workers. Herald (its
  builds side by side, each worker in its own copy of `docs-site/`) and doctor (the contract mutation tests analyse
  each module once) relay under their own Dream entries of this date. **Constraints:** as the entry above: no
  coverage floor, mypy setting, ruff rule, detector or test is weakened, removed, skipped or re-marked; a parallel
  run still exits non-zero and names the lane; every number is measured with the harness that measured the
  baseline; the merge bar stays the full preflight. No flag (fixes and chores). Owner `spec-pyforge-steward`.
  **Realization (2026-11-26, same change):** measured with the same harness, a full preflight of all 50 lanes
  takes 312.5 s cold and 319.1 s warm (543.2 and 532.1 s before: 42% and 40% less), on about 3,900 CPU-seconds
  (6,100 before); herald's live half starts 13 to 17 s in on 6 workers and takes 105 to 118 s, and the run is
  bound by the machine. The independent review sent herald 59.1, steward 117.20 and 117.21 back once: a test
  read the real tree's `public/` that no test's build writes any more, two overlap tests could not fail for
  the reason their names give (an older defect, fixed here), and herald's integration step would have inherited
  a shard's split; each story spec records it. The tracked budgets are measured again (a governance act, made
  on "Approved").
- **2026-11-26 (Platform CI's test job is the longest of a PR's jobs) — Found and ruled:** measured on PR #2407
  (`465c6ab4a3`), a PR that runs every workflow: CI took 196 s, and Platform CI's `test` job was the longest job, 196 s,
  of which 141 s is the platform suite under `pytest -n 4` on one runner (89 s on PR #2405; the suite varies). The
  station suites run as `pytest-split` shards (Stories 117.10 and 117.21); this job does not, because `pytest-split` is
  not in the `platform-ci-test` environment. The 53 jobs of that PR peaked at 40 running at once, and the two created
  last waited 33 and 38 s for a runner, so the station path (`marshal-live-test`, then its gate) ends at about 180 s
  once this job is shorter. **Ruled** (operator, 2026-11-26: "shard the Platform CI test job next"). **For steward:**
  this entry binds `spec-pyforge-steward` CAP-175 (realized, no text change) and CAP-166 (a matrix adds no CI surface)
  and decomposes as Story 117.23 on Epic 117: `pytest-split` joins `platform-ci-test`, locked with the pinned pixi, and
  the job runs as three shards over durations measured from the suite. **Constraints:** every test still runs in
  exactly one shard; the job's steps, services and timeout stay; the local twin runs the suite unsharded; no test,
  floor or gate is weakened. No flag (a chore). Owner `spec-pyforge-steward`.
- **2026-11-26 (a touched preflight pays for a cold mypy cache) — Found and ruled:** measured on `main` `708f5fb293`
  with the touched-scope preflight a push runs, two passes each: a steward code change took 109.5 s, then 69.0 s; a
  herald test change 90.6 s, then 90.3 s; a marshal code change 111.9 s, then 91.8 s; a docs-only change about 3 s,
  and a push of a commit already green about 2 s. The 40 s between the steward passes is a cold mypy cache: a new
  worktree has none, and its mypy lanes took 48.8 s (`pyforge-foundry-full`) and 30.4 s (`pyforge-guild`) against
  3.5 to 4.5 s warm. `scripts/lint_types.py` keeps one cache per package per environment
  (`src/shared/packages/<package>/.mypy_cache/<environment>/`), and the primary checkout, where no lane runs, holds
  none of those, so a new worktree has nothing to copy from it. **Ruled** (operator, 2026-11-26: "Yes, levers 1–3",
  on three levers proposed for the local preflight). **For steward:** this entry binds `spec-pyforge-steward` CAP-175
  (realized, no text change), CAP-159 (the preflight answers in under a minute; no text change) and CAP-104 and
  CAP-107 (the workspace duty's `start` and `clean`; no text change), and decomposes as Story 117.24 on Epic 117:
  `workspace clean` keeps a worktree's mypy caches in the checkout it runs from, and `workspace start` copies them
  into the new worktree. **Constraints:** a cache is only ever copied, never shared by two worktrees, and a failed copy
  never fails `start` or `clean`; no test, floor or gate is weakened. No flag (a chore). Owner `spec-pyforge-steward`.
  **Measured and not built, the other two levers:** (2) starting the serial lanes (mypy, ruff, the five fast
  detectors) before the xdist lanes take every core: in every warm touched run measured, those lanes start when the
  first xdist lane ends and end before the second does, so they cost nothing, and the one run they lengthened was the
  cold mypy cache that Story 117.24 removes; holding a core for them would slow every xdist lane for the whole run.
  (3) letting herald's two suites run side by side (they hold the docs-site mutex, and since herald Story 59.1 each
  test process builds in its own copy, so they could share it): built, measured on a herald-only change in a scratch
  clone, and dropped. The package half started 9 s in beside the live half, but the runs took 95.0 and 89.9 s against
  90.6 and 90.3 s in turn, because the live half then took 83 to 88 s instead of 67 s. Herald's live half alone keeps
  9.3 cores busy on average (620 CPU-seconds in 67 s) on an 8-core machine, so a lane beside it only takes its CPU.
- **2026-11-26 (the live halves' CI shards are uneven) — Found and ruled:** measured over four CI runs (PR #2409's
  three and `main` after it), each shard's test step: herald's live half 76 to 89, 50 to 64 and 37 to 60 s; steward's
  45 to 56, 29 to 39, 31 to 34 and 51 to 80 s; marshal's 31 to 48 and 58 to 62 s; doctor's 35 to 58 and 17 to 22 s.
  Herald's longest live shard ends the station path, and its gate runs after it (+170 s on PR #2409's last run). The
  cause is the same in all four: the durations files no longer hold what pytest-split looks up on CI. Under
  `--dist loadgroup`, xdist's worker appends `@<group>` to each grouped test's id (`xdist/remote.py`) before
  pytest-split, which runs last, splits. Steward's 60 trigger-map tests are keyed without the suffix, so on CI they
  count at the file's 0.39 s average; the file still credits them 532 s, from before Story 117.14 grouped them, though
  alone they take 37.6 s, 27.6 of it one cache fill. Herald's file holds 481 suffixed keys, some under group names
  herald Story 59.1 replaced. Doctor's and marshal's values are stale: doctor's contract module went from 69 to 16.5 s
  in doctor Story 67.1. `--store-durations` merges into the existing file, so a stale key stays. Even
  durations still leave two shards long, because pytest-split balances a shard's sum while a shard's wall is at least
  its heaviest xdist group on one worker. Steward's trigger-map module is one group: its derivation of every job's
  reads takes 27.1 s in one process (20 jobs, the slowest 5.75 s), 37.6 s for the module. Herald's heaviest groups are
  two build modules: 52.9 s, five separate builds that share one lazy `build(name)` fixture, so they run in turn on one
  worker; and 47.5 s, joined by a test that reads two builds and by one that compares `built` with a build of its own.
  **Ruled** (operator, 2026-11-26: "rebalance the uneven live-test shards next", and on the scope, "Durations, herald
  and steward"). **For steward:** this entry binds `spec-pyforge-steward` CAP-175 (realized, no text change) and
  decomposes as Stories 117.25 and 117.26 on Epic 117, herald relaying as its Epic 60: each live half's durations
  file, and herald's, which its package half shares, is measured again from empty, under xdist with four workers as
  on the runner, so its keys are the ids the CI shards look up (117.25); the workers of one run share the trigger-map
  derivation, each job derived once by the first worker to claim it, so the module needs no xdist group (117.26).
  **Constraints:** every test still runs in exactly one shard; the shard counts stay; no test, assertion, floor or
  gate is weakened or removed. No flag (chores). Owner `spec-pyforge-steward`.
- **2026-11-27 (each station's coverage gate installs an environment it does not use) — Found and ruled:** measured
  on PR #2412's three CI runs, after the live halves' shards were rebalanced. The station path ends on a gate job:
  herald's at +153 and +166 s, atlas's at +169 s. Each of the eight gate jobs takes 21 to 28 s: checkout 6 s,
  `setup-pixi` installing the station's whole environment 10 to 17 s, and the gate itself 1 s. The gate runs
  `scripts/coverage_gates_ci.py --report …`, which, with every shard's report present, judges the reports and runs
  no test; it and `scripts/coverage_gate.py` import only the standard library (checked with `python3 -I` on 3.14.4)
  and call `git`. Sharding atlas's live half was measured first and set aside. Its three pytest runs spend most of
  their time starting: the first collects 3,396 tests to keep 370 (8.8 s in one process on this machine, repeated by
  every xdist worker), and the tests take about 17 s of wall time across the three runs. A second shard would save
  about 10 s of a 97 to 126 s job, and the station path would gain only on a diff that touches atlas's package, whose
  gate also waits for `atlas-test` (104 to 112 s). **Ruled** (operator, 2026-11-27: "Cheaper gates"). **For
  steward:** this entry binds `spec-pyforge-steward` CAP-175 (realized, no text change) and decomposes as Story
  117.27 on Epic 117: each gate job sets up Python 3.14 with `actions/setup-python` instead of `setup-pixi`, and runs
  the gate script with that interpreter; `scripts/pixi_version_registry.py` counts the workflow's remaining
  setup-pixi steps. **Constraints:** each gate reads the same reports, judges the same floors and exits as before;
  the shards, the local preflight's gate tasks (`pyforge-<station>-coverage-gate`, in each station's pixi
  environment) and every floor are unchanged. No flag (chore). Owner `spec-pyforge-steward`.
- **2026-11-27 (Python and pixi are declared once and used everywhere) — Found and ruled:** surveyed after PR
  #2413 moved the gates to `actions/setup-python`. The estate's Python was written in twelve places and resolved to
  three versions. `pixi.toml` named `python` in eleven tables: the root `[dependencies]` and ten features, at
  `>=3.14.7,3.14.*`, `3.14.*` or `>=3.12`. Fourteen of the 36 environments composed none of them, and
  `pyforge-marshal` locked Python 3.15.0 where the other 35 locked 3.14.7. Ten `actions/setup-python` steps
  hard-coded `'3.14'`, so CI's gates ran 3.14.10; `sync-pypi-mappings` carried an unused `python-version` input;
  `platform-deploy.yml` ran its verify script, and `test-linux.yml` its upload client, on the runner's own Python
  3.12; and `platform-ci.yml`'s air-gap job ran `scripts/build-pixi-mirror.py` there too. pixi was 0.80.0 at every pin
  site while 0.85.0 shipped on 2026-11-25, with `setup-pixi` at v0.11.2 or v0.10.2 against v0.11.3.
  **Ruled** (operator, 2026-11-27: "Exact, from the lock" and "Fix in this change"; "we should update the lock file
  to use the latest python ... make sure all environments use the same version ... python 3.14.10"; "python version
  should be declared once - and used everywhere"; "update pixi to the latest too everywhere used pixi 0.85.0";
  "nodejs needs to stay at >=24.19.0,<27.0,!=25.*"). **For steward:** this entry binds `spec-pyforge-steward`
  CAP-153 (realized, no text change) and decomposes as Epic 148: Python 3.14.10 is declared once, in an
  `interpreter` feature every environment composes, and the lock is re-solved (148.1); pixi 0.85.0 at every pin
  site, `setup-pixi` v0.11.3 everywhere, and the `subdir` key pixi 0.85.0 asks for (148.2); every workflow sets
  Python up through one action that reads the declaration, and `target-version-check` holds the declaration, the
  environments, the lock and the workflows to it (148.3). Warden relays as its Epic 34: the fix-PR solver's pixi
  range moves to 0.85. **Constraints:** nodejs stays at its LTS pin; the recipe lanes' `setup-miniconda`
  `python-version` is the Python a recipe is built for and stays a per-build choice; no test, floor or gate is
  weakened. No flag (chores). Owner `spec-pyforge-steward`.
- **2026-11-27 (the station packages build on other Pythons) — Found and ruled:** a check after PR #2415 asked
  whether every environment is on Python 3.14.10 with no other Python installed or used. The environments were,
  but three things were not. pixi-build solves a host environment for each station package it builds, and the lock
  kept those 43 records at Python 3.14.7 (33), 3.14.8 (3), 3.15.0 (3) and 3.15.2 (4): their host spec,
  `python = ">=3.14"`, was still satisfied, so the re-lock never solved them again. Neither a workspace build variant
  nor a host spec of `*` moved them; only an exact host pin did. The `cpython` and `python-gil` metapackages stayed
  at 3.14.7 in 76 of 87 environment-platform pairs for the same reason. And 32 of the 34 environments installed in
  the main checkout still ran 3.14.7, or 3.15.0 for `pyforge-marshal`. **Ruled** (operator, 2026-11-27: "check and
  confirm - every env is now python 3.14.10, there are no other versions of python installed or used", then "Yes,
  fix them"). **For steward:** this entry binds `spec-pyforge-steward` CAP-153 (realized, no text change) and
  decomposes as Story 149.1 on Epic 149: each station package's build host pins `python = "3.14.10.*"`, held equal
  to the declaration by `target-version-check`, which also reds a build host or a `libpython`, `cpython` or
  `python-gil` entry off the declared version; `cpython` and `python-gil` are re-solved by locking once with them
  pinned and once without. After the merge the main checkout's environments are installed again and its build
  cache cleared. **Constraints:** the declaration stays the one place the version is chosen; no environment's
  other packages move. No flag (chore). Owner `spec-pyforge-steward`.
- **2026-11-27 (one pixi, one Python and one nodejs across the platform) — Found and ruled:** the same check for pixi
  and nodejs. pixi was one version: 0.85.0 in all 44 environment-platform pairs that carry it, at every pin site
  and in CI; only installs in the main checkout made before PR #2415 lag. nodejs was not. Four features declared
  the range `>=24.19.0,<27.0,!=25.*`, six environments carried nodejs only because a package pulled it in, and the
  lock held 24.21.0 (17 pairs), 26.10.0 (36) and 26.13.1 (5). CI's atlas job set Node 22 up beside pyforge-atlas's
  own nodejs, `docs-site/.nvmrc` named 24, its `engines` `>=24`, and the operator's global nodejs tool is 25.7.0,
  the non-LTS line the range excludes. **Ruled** (operator, 2026-11-27: "do the same check and confirmation for
  pixi and nodejs", then "the entire platform should use a single version of pixi, python, and nodejs").
  **For steward:** this entry binds `spec-pyforge-steward` CAP-153 (realized, no text change) and extends Epic 149:
  nodejs is declared once, in a `node` feature every environment that carries it composes, at 24.22.3, the newest
  24.x LTS release, because marp-cli 4.2.3 requires `nodejs >=24.4.1,<25` (a 26.13.1 declaration did not solve);
  `.nvmrc`, `engines` and the pin policy name it, and the atlas job uses pyforge-atlas's nodejs (149.2); every
  environment that carries pixi locks the `requires-pixi` version (149.3); `target-version-check` holds both.
  **Constraints:** nodejs stays inside the operator's LTS range; no environment's other packages move except
  nodejs's own libraries (a lock that took `bmad-module-skill-forge` 12.0.0, `playwright` 1.65.1 or `pnpm`
  12.24.0 with it was locked again with each held, then released). No flag (chore). Owner `spec-pyforge-steward`.
- **2026-11-27 (atlas's live half runs as one job) — Ruled:** operator ruling of 2026-11-27: "shard atlas's live half
  next", after the measurement in this Dream's entry on the coverage gates: `atlas-live-test` is the longest unsharded
  station-test job (97 to 126 s, its test step 65 to 84 s), its three pytest runs spend most of their time starting,
  and a second shard was estimated to save about 10 s on CI. **For steward:** this entry binds `spec-pyforge-steward`
  CAP-175 (realized, no text change) and decomposes as Story 117.28 on Epic 117: the job runs as two pytest-split
  shards, as steward's live half runs four, from a durations file written from empty under xdist with four workers;
  each shard uploads its own coverage report, which `atlas-gate` already merges. **Constraints:** every live test runs
  in exactly one shard and no shard's run is left empty; the local preflight runs the task unsharded; no test, floor
  or gate is weakened. No flag (chore). Owner `spec-pyforge-steward`.
- **2026-11-27 (the remaining test, CI and preflight levers, in one change) — Found and ruled:** asked "what all
  remains for tests / ci / pre flight build optimization", the levers were measured: marshal's TEA smoke tests
  (37.9 s and 24 s on CI) compile a regex per story and test file (marshal Epic 127); doctor's `capability-effect`
  detector runs 45 `git grep`s in turn (15.6 s alone, 76.7 s inside `detectors-ci`; doctor Epic 68); and Lint and
  types, the slowest workflow on a PR that moves `pixi.lock` (157 to 178 s against 77 to 102 s otherwise), starts
  mypy cold because its cache key and its one restore key both carry the lock's hash (58 s for
  `pyforge-foundry-full`). Measured and left: `atlas-test`'s uneven shards (a fresh durations file differs by 4
  tests and 3 s; a few long integration tests set the floor), Detectors' full-history checkout (its landing
  evidence needs it), steward's trigger-map module (a thousand fixture diffs already in a thread pool), and
  doctor's CPU speed-budget test under the preflight's own load (the preflight has mutexes, not a run-alone mode).
  **Ruled** (operator, 2026-11-27: "lets do everything as one pr now"). **For steward:** this entry binds
  `spec-pyforge-steward` CAP-175 (realized, no text change) and decomposes as Story 117.29 on Epic 117: Lint and
  types restores main's mypy caches from an older lock when none match this one, and mypy re-checks every module
  against its source's hash. **Constraints:** no check, floor or gate is weakened. No flag (chores). Owner
  `spec-pyforge-steward`.
- **2026-11-27 (doctor's speed-budget test reds under the preflight's own load) — Found and ruled:** twice on
  2026-11-27 a full `pr-preflight` with `--keep-going` went red on one test, doctor's
  `test_doctor_check_completes_within_the_five_second_budget` (a median of 5.05 s of CPU at a load average of 12.5,
  then 5.03 s at 13.7, against 5.0 s), and both times `pyforge-doctor-live-test` passed when run alone. The test
  already judges CPU, not wall time, and already runs after its lane's xdist segment, alone inside the lane; what it
  lacks is time alone from the preflight's other lanes, whose load raises the CPU a run spends (shared SMT cores, a
  lower clock). The preflight has mutexes, not a run-alone mode. Measured on the 16-core reference laptop: the lane
  alone takes 47 s (its xdist segment 31 s, the speed test 11.5 s), so running the whole lane alone would add about
  47 s to every full run that selects it, and running only its last segment alone about 12 s. **Ruled** (operator,
  2026-11-27: "Do this task here: Preflight runs doctor's CPU speed-budget test alone"; never weaken the assertion).
  **For steward:** this entry binds `spec-pyforge-steward` CAP-175 (realized, no text change: the serial remainder a
  task names runs alone) with CAP-159 (concurrent lanes do not decide each other's verdicts) and decomposes as Story
  117.30 on Epic 117: a lane whose task is declared with an alone tail runs its command's segments before the last
  `&&` beside the other lanes, then its last segment once no other lane is in flight or ready, and no lane starts
  while that segment runs; the journal keeps one row for the lane and names the tail's own seconds.
  **Constraints:** the test, its median and its 5.0 s budget do not change; CI's jobs do not change; a declared task
  whose command has no tail fails a meta-test, and the preflight refuses to run it (exit 2). No flag (fix). Owner
  `spec-pyforge-steward`.
- **2026-11-27 (Platform CI's jobs wait 13 s for their services) — Found and ruled:** a Platform CI test shard takes
  117 to 146 s, and only 47 to 70 s of it is the suite. Read from the step logs of PR #2425's run, start-up costs:
  "Initialize containers" 21 to 27 s, checkout 5 to 11 s, the pixi environment's 835 MB cache 13 to 24 s, and
  stopping the containers 6 to 8 s. Inside the container start-up, 13.4 s goes to waiting for the services:
  PostgreSQL and Redis are probed every 10 s, so their first probe comes 10 s after start, and the runner, backing
  off 2, 3 and 7 s between its own checks, saw healthy 13 s after start. Docker 25 added a start interval: probes
  every second during a start period whose failures do not count. A local container that becomes ready 3 s after
  start read healthy after 10.5 s at the 10 s interval and after 3.3 s with a 1 s start interval. The checks job and
  scribe's live job run the same kind of service. Measured and left: the environment's cache is 835 MB because it
  carries Playwright's full Chromium (403 MB) beside the headless shell the suite launches (273 MB), the set steward
  Story 131.1 chose to lock, so dropping it reopens that ruling. **Ruled** (operator, 2026-11-27: "Platform CI's fixed
  cost per shard next"). **For steward:** this entry binds `spec-pyforge-steward` CAP-175 (realized, no text change)
  and decomposes as Story 117.31 on Epic 117: every PostgreSQL and Redis service in Platform CI's `test` and
  `checks` jobs and in `scribe-live-test` is probed every second for its first 30 s. **Constraints:** the services,
  their images and their steady health checks stay as they are; no test, job or lane changes. No flag (chore). Owner
  `spec-pyforge-steward`.
- **2026-11-27 (every CI job's checkout and pixi setup) — Found and ruled:** across the 51 jobs of PR #2429's run, a
  checkout takes 5 to 13 s and a pixi setup 5 to 21 s. Checkout: a depth-2 fetch is the tree itself (27,393 files,
  276 MB), and the three Detectors jobs that fetch all history take 19 to 29 s. A blob-less clone of `main` is 145 MB
  against 224 MB, but `detectors-ci` in one fetched about 8,000 blobs on demand and `chain_currency_sweep_check` timed
  out at 300 s, so history stays whole. Pixi setup: the cache restore is most of it and grows with the environment
  (286 MB in 3 s, 962 MB in 17 s). Four CI environments carry Playwright's full Chromium (403 MB) beside its headless
  shell (273 MB): `pyforge-atlas` (2.5 GB), `platform-ci-test` (2.2 GB), `pyforge-herald` (1.5 GB) and `detectors`
  (1.1 GB). Every launch in the code is headless, which runs the shell; deck QA and the deck trio ask for the
  system's Chrome first and fall back to the same headless launch. `detectors` launches no browser at all: check-layout
  retired with the Guildhall console and only refuses its blob's return. **Ruled** (operator, 2026-11-27: "every job's
  checkout plus setup-pixi next", then "Drop full Chromium", reopening steward Story 131.1's set for these
  environments). **For steward:** this entry binds `spec-pyforge-steward` CAP-175 (realized, no text change) and
  decomposes as Story 117.32 on Epic 117: `platform-ci-test`, `pyforge-atlas` and `pyforge-herald` keep the headless
  shell and ffmpeg and drop the full Chromium; `detectors` drops all three browser packages; a
  `playwright-full-chromium` feature keeps the full Chromium in the laptop SBOM environments and the container
  environment, which had it. **Constraints:** re-locked with the pinned pixi and no update, the lock change only
  removes records; every Chromium launch still passes; no test, job or lane changes. No flag (chore). Owner
  `spec-pyforge-steward`.
- **2026-11-27 (no lane lints `_bmad/scripts/`) — Found and ruled:** `lint-types` checks the ten `pyforge-*` and
  nine `django-*` packages, and nothing checks the six scripts in `_bmad/scripts/`. Five of them are the BMAD
  installer's, named with their hashes in `_bmad/_config/files-manifest.csv`, and an upgrade rewrites them; the sixth,
  the TEA generator `bmad_tea_playwright.py`, is the repository's own, and marshal's tests cover it. Under the rules
  every `pyforge-*` package shares (py314, E, F, W and I, E501 ignored), the generator passes `ruff check` and fails
  `ruff format --check` on line wrapping alone. **Ruled** (operator, 2026-11-27: "lint _bmad/scripts next"). **For
  steward:** this entry binds `spec-pyforge-steward` CAP-153 (realized, no text change) and decomposes as Story 93.2 on
  Epic 93: `lint_types.py`'s ruff verbs also check every `_bmad/scripts/*.py` the manifest does not list, with
  `pyforge-marshal`'s `[tool.ruff]`; an unreadable manifest is a could-not-run; the Lint and types workflow fires on
  `_bmad/scripts/**` and the manifest; the generator is formatted, and writes the same eight documents.
  **Constraints:** the installer's scripts are never edited or linted; no rule is relaxed. No flag (the lint gate,
  as Story 93.1). Owner `spec-pyforge-steward`.
- **2026-11-27 (herald's live half outgrew three shards) — Found and ruled:** on the runner, herald's built-site
  tests cost two to three times their laptop timings, which the durations file holds, so pytest-split's three equal
  shards are equal only on a laptop: run on PR #2436, the third held about 215 s of tests for four xdist workers
  against 184 s and 137 s (by every test's runner time from probe run 46072884555), and took 66 to 72 s of tests where
  the others took 38 to 53 s; the job took 111 s, the longest on that PR. **Ruled** (operator, 2026-11-27: "Herald
  shards", on the ranked list of what remains). **For steward:** this entry binds `spec-pyforge-steward` CAP-175
  (realized, no text change) and decomposes as Story 117.33 on Epic 117: the `herald-live-test` job runs four shards
  (`--splits 4`), with herald Story 63.1 keeping a self-building test out of the `shell` group, which alone held 55 s.
  By the runner times, each of the four shards holds at most about 150 s of tests, and no xdist group more than 40 s.
  **Constraints:** the same tests run, each once; the coverage gate merges every shard's report as before. No flag
  (chore). Owner `spec-pyforge-steward`.
- **2026-11-27 (marshal's durations file no longer matches its tests) — Found and ruled:** across nine CI runs,
  marshal-test's four shards average about 53, 67, 47 and 63 s of tests, and the slowest set the job (up to 84 s of
  tests, 106 s). The same split shows locally (20, 28, 18 and 24 s at four workers), so the cause is the file, not the
  runner: `tests/durations/pyforge-marshal.json`, stored 2026-11-25, sums to 732 s where the suite now takes 239 s,
  and tests made faster since (the seed-engine copier tests, 5 s to 1 s; the real-git landing tests, 2 s to 0.3 s)
  still weigh their old times. Scored by fresh times, its split gives the shards 47, 77, 46 and 68 s of work.
  **Ruled** (operator, 2026-11-27: "Marshal shards", on the ranked list of what remains). **For steward:** this entry
  binds `spec-pyforge-steward` CAP-175 (realized, no text change) and decomposes as Story 117.34 on Epic 117: the
  file is stored again from empty under the lane's own task at four workers, which gives each shard about 59.5 s of
  work. **Constraints:** the same tests run, each once; no test, job or lane changes. No flag (chore). Owner
  `spec-pyforge-steward`.
- **2026-11-27 (the guild image's secret scan reds `main` on a test key) — Found and ruled:** since PR #2425 (Story
  118.9) merged, every push to `main` reds both `guild-container` jobs of `pyforge-station-tests`: the image's build
  gate (`container-gates secrets-scan`, `steward keys audit --secrets` over `/pyforge`) finds six lines of
  django-pyforge's `assertion/golden.py`, the test RSA keypair, matching 118.9's new `hetzner-api-token` shape. The
  keypair's base64 is wrapped at 64 characters, as PEM is, so each line is a run of its own, and the six with no `+`
  or `/` are exactly 64 alphanumerics with both cases. The table's comment says a run inside a base64 string never
  matches; a wrapped line is the exception. `guild-container` does not run on a pull request, so PR #2425 never saw
  it. Behind that gate, the job's post-build scan of the run container reads `__pycache__/`, where warden's
  compiled `hygiene.py` matches the same shape: its 65-character token set is a 64-character run once marshal's type
  and length bytes precede it. **Ruled** (operator, 2026-11-27: "There are ci failures now"). **For steward:** this entry binds
  `spec-pyforge-steward` CAP-129 and CAP-178 (realized, no text change) and decomposes as Story 118.10 on Epic 118:
  the keypair's base64 is held at 76 characters a line and wrapped at 64 when the module loads, so its two PEM
  strings are unchanged; warden's two token sets are built from `string`, and the keypair's private header is
  formatted at load, not folded by the compiler; the table's comment names the wrapped-line exception; and a scripts
  test, which runs on every pull request, scans the package sources the image ships, and their compiled code, with
  the same table. **Constraints:** the table is
  not loosened; the PEM strings stay byte-identical. No flag (fix). Owner `spec-pyforge-steward`.
- **2026-11-27 (the remaining test, CI and preflight levers, measured again) — Found and ruled:** measured on PR
  #2444's runs (all 54 jobs) and the local full preflight. The sharded suites split by durations files written on a
  laptop, whose times are not the runner's: a CI run dispatched to print every test's time (46102690187, with
  46102692069 for Platform CI) showed the runner at 1.6 times the file's seconds for steward's live half, 0.46 times
  its package half's stale file, and marshal's live half split 34 s against 2 s. Scored by those times, splitting by
  them cuts each suite's heaviest shard: marshal 75 s to 54 s, steward's live half 121 s to 106 s, its package half 58 s
  to 52 s, atlas 49 s to 43 s, atlas's live half 41 s to 33 s, marshal's live half 34 s to 21 s. `warden-test` is one
  unsharded job of 88 to 92 s. The Detectors library part (112 to 128 s, the longest job on most PRs) spends 2.7 s
  per CI-surface check re-parsing the same workflow files 109 times, six such checks a run, and builds the live flag
  inventory twice (7.7 s each). The session hook's tests start a fresh interpreter for each of about 600 calls (57 ms
  each against 4 ms in-process; 62 s of the file's serial time). The two image builds delete 31 GB of toolchains in 136
  to 163 s, though the runner now has 87 GB free. **Ruled** (operator, 2026-11-27: "Steward shards", then "can we do
  all of this in one PR"). **For steward:** this entry binds `spec-pyforge-steward` CAP-175 (realized, no text change)
  and decomposes as Stories 117.35 to 117.39 on Epic 117: the suites split by the runner's own times (117.35); the
  CI-surface check parses each workflow text once, with libyaml, and the flag inventory's two live tests share one CLI
  run (117.36); the hook's tests run it in-process, held to the real process by a parity test (117.37); warden's
  package half runs as two shards (117.38); the image builds delete the toolchains only when less than 50 GB is free
  (117.39). Measured and left: the local preflight's late start of steward's live half (the scheduler ranks it by a
  median of runs at other worker counts; a fix needs several full runs that the laptop's throttling skews); folding
  the small stations' two jobs into one (it moves preflight's CI selection, the trigger map and the pause registry,
  for PRs over the 40-job cap only); a smaller lint environment (mypy needs the full one, and the job is rarely a PR's
  longest). **Constraints:** every test still runs, once; no assertion is weakened; outputs stay byte-identical where
  a script changes. No flag (chore). Owner `spec-pyforge-steward`.
- **2026-11-27 (a bare dispatch of Platform CI runs its opt-in jobs) — Found and ruled:** dispatching `Platform CI`
  with no inputs, as the runner-times probe and PR #2446's proof runs did, ran `gke-portability-smoke` and
  `ocp-portability-smoke`, which failed at `helm install` ("sidecar.image.digest or sidecar.image.tag is required"),
  and `air-gap-parity` with the image build they share. Each job's own condition reads its dispatch input (default
  off), but the rendered pause fragment, `dispatch || (pause switches && inner)`, lets every dispatch past it. The
  registry already has the other shape for this: `dispatch: pause-only` (Story 102.3, `pages.deploy`) renders
  `(dispatch || pause switches) && inner`. **Ruled** (operator, 2026-11-27: "Yes. Here", on the recommendation to fix
  it in PR #2446). **For steward:** this entry binds `spec-pyforge-steward` CAP-166 and CAP-175 (realized, no text
  change) and decomposes as Story 117.40 on Epic 117: the six registry rows of the three opt-in jobs and of
  `build-platform-image` are `dispatch: pause-only`, and the four jobs' conditions are re-rendered. **Constraints:** a
  push or pull request evaluates every condition exactly as before; a dispatch still bypasses the pause switches; the
  `jobs` choice input is left as it is. No flag (fix). Owner `spec-pyforge-steward`.
- **2026-11-28 (what still slows a pull request, a merge and the local preflight) — Found and ruled:** measured on PR
  #2446's runs, the last 40 station-tests runs on pull requests, and the six full local preflights of 2026-11-28. A
  pull request that runs every station (15 of those 40) starts 37 test jobs beside about 11 from the other workflows,
  and the account runs at most 40 jobs at once (40 ran at the peak on PR #2446's last commit). The longest wait for a
  slot in each of those 15 runs was 3 to 109 s (median 39 s); PR #2446's run took 178 s where its longest job took
  105 s. That job is `atlas-test` (99 to 105 s), and 7 s of each of its three shards is `kedro-catalog-check`, which
  needs to run once. Platform CI's test job 2 ran 129 s against 109 s for the other two: each of its four workers
  waited 13 to 25 s on the one `pixi install -e pyforge-warden` that the golden-path tests' fixture runs on a runner
  with no warden environment. On a push to `main`, docker spent 167 s of the guild image's 345 s build, and 45 to
  113 s of each platform image build, compressing layers into the runner's containerd image store; a local benchmark
  exported a 400 MB layer in 2.3 s uncompressed against 7.9 s compressed. **Ruled** (operator, 2026-11-28: "All
  five", on the ranked list of what remains). **For steward:** this entry binds `spec-pyforge-steward` CAP-175
  (realized, no text change) and decomposes as Stories 117.41 to 117.44 on Epic 117: a run whose test jobs would not
  fit beside the other workflows' (more than 29) runs eight suites one shard fewer, each job estimated at 103 s or
  less from the runner's step times (117.41); `kedro-catalog-check` runs once, on atlas's shorter live-half shard
  (117.42); Platform CI's test job installs the warden environment with its own, from the pixi cache (117.43); the
  docker builds whose images are never pushed or recorded keep their layers uncompressed (117.44). Measured and left:
  the local preflight's late doctor lanes. The laptop has 8 cores and 16 threads; the lanes held 14.7 of the 16 thread
  slots on average and used 80 % of what they held, and the same tests took about 40 % more CPU time on the day's
  slower runs than on its faster ones, so starting doctor earlier only changes which lane ends last. Also left: the
  golden-path promotion's builds, whose image IDs it records and may push. **Constraints:** every test still runs,
  once; a run that fits keeps today's shard counts; no image that is pushed or recorded changes form. No flag (chore).
  Owner `spec-pyforge-steward`.
- **2026-11-28 (scribe's live half runs on every team-memory edit) — Found:** the independent review of scribe Epic 37
  (the two-tier team-memory index, scribe's Dream entry of the same date) found that `pyforge-station-tests.yml`'s
  `changes` step fires scribe's live half only for `.claude/memory/MEMORY.md` and `.claude/memory/feedback`. A capture
  now writes a record and a hub line and never `MEMORY.md`, so a project or reference capture, or a hub-only edit,
  would fire no lane, and the index test (spec-pyforge-scribe:CAP-36) would first run on the next PR that touches a
  listed path. **Ruled** (operator, 2026-11-28: "One PR", "Start build"; the review's findings are fixed in the same
  PR). **For steward:** this entry binds `spec-pyforge-steward` CAP-175 (realized, no text change) and decomposes as
  Story 117.45 under Epic 117: scribe's live paths name the `.claude/memory` directory. **Constraints:** no other job's
  paths move; the `on.pull_request.paths` globs already cover `.claude/**`. No flag (a fix). Owner
  `spec-pyforge-steward`.
- **2026-11-28 (the sample's skill findings reach steward's skill) — Found:** the 2026-11-28 sample accepted two
  findings whose fix the warden findings name for steward too: the skill test checks only that a provenance line is in
  range (S59), and the skill's description reads as telling the persona not to use it (S60). **Ruled** (operator,
  2026-11-28: "accept all 18 and fix them in a single pr", on the EGM sample of the same day,
  `_bmad-output/projects/pyforge-marshal/planning-artifacts/research/egm-audit-2026-11-05.md` § Sample). **For
  steward:** this entry decomposes as Epic 150, one chore story (150.1); no capability text moves. **Constraints:** no
  flag (fixes and chores). Owner `spec-pyforge-steward`.
- **2026-11-28 (nic comes from conda-forge) — Found and ruled:** `nebari-infrastructure-core`, the `nic` CLI that
  `deploy nic` shells, now has its own feedstock (`conda-forge/nebari-infrastructure-core-feedstock`, created
  2026-11-25 from the local recipe), and conda-forge serves 0.18.0 for linux-64, osx-64 and win-64, and since
  2026-11-28 (feedstock PR #1) for linux-aarch64, osx-arm64 and win-arm64 too. The estate still
  takes it from the SelfExplainML channel at a `>=0.14.0` floor, held there by a channel row in
  `docs/governance/pin-policy.yaml` whose review condition (0.17.0 published) has passed. No other dependency moves
  off SelfExplainML, so the workspace channel list stays. **Ruled** (operator, 2026-11-28: "nic is available on
  conda-forge now", then "Do this task here"; after review round 1, "Widen to all platforms"). **For steward:** this entry binds `spec-pyforge-steward` CAP-176
  (realized; its intent names the SelfExplainML channel, the `>=0.14.0` floor and the pin-policy channel row,
  so a memlog decision records the new source and the next `bmad-spec` render carries it) and decomposes as Epic 151,
  one chore story (151.1): `pixi.toml` takes `nic` from conda-forge at `>=0.18.0` in the `pyforge-steward` feature's
  own dependencies, so every platform the feature solves carries it; the lock moves only `nic` records, the pin-policy
  row retires, and the docs that name the channel follow. **Constraints:** no lock record other than `nic`'s moves;
  the nkp readiness profile stays linux-64, because its kind bring-up is proven only on rootless Docker on Linux, not
  because of where `nic` installs; `recipes/nebari-infrastructure-core` stays the local mirror of the feedstock. No
  flag (chore).
  Owner `spec-pyforge-steward`.
- **2026-11-28 (a push to `main` waits on the golden-path promotion's chain) — Found and ruled:** measured on the push
  of `b6572a4655` (Platform CI run 46146997140, 713 s). `golden-path-promotion` declares `needs: container`, so it
  started at +320 s, when `container (podman)` ended (316 s), and its three docker builds then ran one after another
  for 359 s (283 s on the push of `9e877bf7f5`). Every other Platform CI job had ended by +318 s. The dependency is a
  gate, not an input: the promotion builds its own images, and only its record, the `golden-path-promotion` artifact
  the operator's `platform-deploy` run reads, should wait for the smokes to pass. The effort's totals, measured the same
  day against a pull request of 2026-10-27 that ran every workflow: such a pull request now ends in 146 to 178 s (764 s
  before) on 49 to 56 runner-minutes (127), and the full local preflight's median is 334 s (670 s); a push to `main`
  was 646 s then and 713 s now. **Ruled** (operator, 2026-11-28: "Yes, fix it", on fixing the golden-path chain that
  bounds a push to `main`). **For steward:** this entry binds `spec-pyforge-steward` CAP-175 (realized, no text change)
  and decomposes as Stories 117.46 and 117.47 on Epic 117: the promotion builds, scans and records beside the
  `container` smokes and uploads its record as a candidate, and a `golden-path-gate` job that needs both publishes it
  as `golden-path-promotion` once the smokes pass (117.46); the promotion builds its three images at once (117.47).
  **Constraints:** the deploy still reads a record only from a run whose `container` smokes passed;
  `PAUSE_PLATFORM_CONTAINER_BUILDS` still stops the promotion's builds; the images, their IDs and the record do not
  change; with `PLATFORM_CI_PUSH_REGISTRY` on (off today), the images are pushed before the smokes end, but nothing
  deploys them without the gated record. No flag (chore). Owner `spec-pyforge-steward`.
- **2026-11-28 (the Design tier leaves the estate, and decks travel as tracked sources) — Ruled:** herald's Dream
  entry of the same date retires herald's Claude Design bridge, because standalone Claude Design closes on 2026-12-14
  (operator rulings of 2026-11-28: the repository is the source, "Repo-first"; "Everything in one PR"). Steward's
  `deck-drift` duty (CAP-135) fingerprints the files herald pulls from Design through `.herald/bridge-state.json`,
  which no pull will write again, and `estate reconcile` runs it; the platform's herald portal calls `herald deck
  status`, which retires; and the cutover Spec's answer on how decks travel to B names the Design prototype. **For
  steward:** this entry binds `spec-pyforge-steward` (CAP-135 amended: the vocabulary clauses stay, the Design-tier
  drift clause and the duty it ships go, with the duty count and the `estate reconcile` step),
  `spec-python-foundry-cutover` (the deck-carriage answer: B regenerates decks from the tracked sources in
  `presentations/`) and the platform portal's deck view; it decomposes as Epic 152. **Constraints:** one PR with
  herald's Epic 67; the duty-count assertions move with the duty; no `pixi add` or `pixi update`. Owner
  `spec-pyforge-steward`.
- **2026-11-29 (a push that touches the platform runs Platform CI's checks first) — Ruled:** herald's follow-up pull
  request (#2458) passed a full `pr-preflight`, all 50 lanes, then Platform CI's `checks` job went red on one comment
  line in `src/platform/tests/` longer than the platform's 88 columns. `pr-preflight` holds no Platform CI lane, though
  `docs/governance/ci-surfaces.yaml` names `platform-ci-local --test` as that job's local twin, and `lint-types` leaves
  `src/platform` out; so a green preflight never said Platform CI would pass, and every flag story touches
  `src/platform/config/flags.json`. Operator rulings of 2026-11-29 ("how to fix this so it doesnt happen again - it
  looks like a brokem window and gap"; "Own PR, after #2458"): three layers. `lint-types` also runs ruff and ruff format
  over `src/platform`, read with its own `[tool.ruff]`, so even a touched-scope push catches a lint or format slip in
  seconds; `pr-preflight` runs a CI job's registered local twin as a lane whenever CI's own rules would run that job
  for the diff, Platform CI's `--test` twin first; and a meta-test reds a pull-request CI job the registry gives a
  local twin that no preflight lane covers and the not-covered list does not name. **For steward:** this entry binds
  `spec-pyforge-steward` CAP-153 (amended: `src/platform` joins the ruff legs; its mypy, system checks and policy
  suite stay with Platform CI and its twin) and CAP-159 (amended: a lane the registry names as a CI job's local twin
  fires when that job fires; the twin-coverage meta-test); it decomposes as Epic 153. **Found** the same day, running
  the twin inside the preflight: the platform's JWKS loader reads a `file://` URL's path without decoding it, so a key
  file in a directory with `@` or a space (`Path.as_uri()` writes `%40` and `%20`; every preflight lane's temp dir
  holds an `@`) is not found and every bearer is refused; Story 153.3 reads the decoded path
  (`spec-pyforge-unifying-strategy` CAP-6, realized with no text change). **Constraints:** no `pixi add`
  or `pixi update`; the not-covered list does not grow; Platform CI's workflow and its jobs are unchanged. Owner
  `spec-pyforge-steward`.

- **2026-11-29 (the deferral burn-down closes what is done and fixes what is small) — Ruled:** the
  triage of 2026-11-29 (ten read-only agents against main `29ed526669`, recorded in
  `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/`) found
  33 steward rows already fixed, obsolete or duplicate and 117 quick fixes, of 336 open. The 116
  Story-sized rows and the 70 ruling rows stay out of this run. Operator ruling of 2026-11-29
  ("closures + all 327"): close every confirmed row and make every quick fix. **For steward:** this
  entry binds no new capability — every closure and every quick fix stays under the CAP its row names,
  realized with no text change — and decomposes as Epic 154. **Constraints:** confirm each closure in
  the file, line or commit its evidence names before the row moves; a quick fix that grows past about
  30 lines, or that needs a ruling, a governance file, a Spec text change or an outward act, stays
  open; no hand edit of `SPEC.md` or `sprint-status-ledger.yaml`; no flag. Owner
  `spec-pyforge-steward`.

- **2026-11-29 (the gates bind every machine and every PR, and the Cursor pilot runs under them) — Ruled:** the
  deferral burn-down of 2026-11-29 (PR #2460, merged; a Cursor run on Grok 4.7) skipped the preflight on 60 of its 72
  pushes, 54 of them with the same boilerplate reason, from one machine-setup root: a `TMPDIR` on tmpfs, which nothing
  on the machine and no `steward init` row flags. Every gate that existed was local and could be skipped: CI's
  detectors sweep is advisory, and only the CFE rebuild guard and `ledger-regression` block there, each by an operator
  ruling. Cloud sessions install no git hooks; the session hook exits 1 (non-blocking) when its interpreter cannot
  import `tomllib`, fails open on a payload it does not recognise, and in Cursor warns only after an edit lands; the
  Cursor rule tells a session to merge with `--admin` while Actions is red (the gap analysis of that date, Tier 3,
  `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`,
  sections 2, 4 and 5). Operator rulings of 2026-11-29: D1 (the new doctor gates block in CI on all PRs), D3 (the proof
  of a full preflight is a commit-status receipt, `pyforge/preflight-full`, that a CI step requires on non-recipe PRs),
  D8 and D18 (hook coverage is staged one harness at a time and fails closed, on an unknown payload and on an import
  failure alike, a governance act on `docs/governance/guild-roster.json`), D10 (a tracked MCP config stays read-only
  until its harness's MCP denial is live-verified), D14 (the burn-down run shape: one station per session, a hard stop
  after each station's two suites, no batch closures, a reviewer in a fresh session or another harness fed the triage
  list, no skipped push on the PR branch), D19 (preflight scratch on disk), D20 (a required-check ruleset on `main` with
  an operator bypass, plus a hook denial of `gh pr merge --admin`), D21 (all six harnesses are first-class, Cursor
  first), and D22 and D24 to D26 (one Cursor pilot, a small real burn-down of warden or doctor, after Phases 1 and 2
  merge; one branch and one PR for both). **For steward:** this entry binds `spec-pyforge-steward` CAP-154 (amended: the
  cloud bootstraps install the git hooks and `session check` reports a missing one), CAP-159 (amended: scratch on disk,
  and the preflight receipt with its CI step), CAP-165 (amended: the required-checks ruleset; the session hook, which
  enforces `session_denials`, fails closed on an import failure and on a payload it does not know, denies
  `gh pr merge --admin` and covers Cursor's `preToolUse` events; a harness's denials count as live-verified only from a
  live denial, recorded in marshal's dispatch profile for that harness; a tracked MCP config omits the submission
  tools), CAP-183 (amended: the `tmpdir-on-disk`, `hook-python` and `gh-status-write` rows) and CAP-186 (minted:
  `steward preflight prove-row <DW-id>` proves a fixed row's test fails without its fix), and realizes CAP-5 and CAP-162
  (the session check), CAP-69, CAP-175 and `spec-pyforge-doctor:CAP-84` with no text change. (The hook clauses were
  first written under CAP-5; the operator's corrections D28 of the same day put them under CAP-165, which holds the
  hook, and the live-verification record in marshal's profiles.) It decomposes as two Epics (planner's call, one per phase):
  Epic 155, Phase 1, the gates (Stories 155.1 to 155.5: the two blocking steps that run doctor's Epic 77 sources,
  machine readiness and the hook's exit 2, git hooks in cloud sessions, `docs/how-to/run-a-deferral-burn-down.md`, the
  ruleset and the `--admin` denial); and Epic 156, Phase 2, the prerequisites of the Cursor pilot (Stories 156.1 to
  156.6: `prove-row`, the receipt, the `mcp_client` module-scope pin test citing `DW-steward-87-5-2`, the
  leftover-Postgres reclaim in `scripts/platform-ci-local.sh`, Cursor's fail-closed hook coverage, a tracked
  `.cursor/mcp.json`, read-only until Cursor's MCP denial is live-verified: ruling D29 of the same day has Story 156.5
  verify it, so the file lists the full tool set). Doctor's Epic 77, scribe's Epic 42 and marshal's Epic 135 land in the same PR. **Phase 3**,
  after the Cursor pilot, its Stories minted then so the pilot's findings shape them (D26): deny hooks for Antigravity
  (`.agents/hooks.json`), Copilot (`.github/hooks/`), Codex (`.codex/hooks.json`) and Devin (`.devin/hooks.v1.json`), one
  at a time, each live-verified, then their dispatch profiles (CAP-165 with marshal); tracked MCP config for the other
  harnesses, the full tool set per harness once its MCP denial is verified, and an MCP matcher tolerant of server names
  (CAP-165 with mason); one loop-home resolver in `pyforge-core` and `init` rows for `instructionFiles`, MCP, the CFE data
  set, credentials presence, loop homes and tmux (CAP-183 with core); and scribe's `AGENTS.md` cut, invariants card,
  `.agents/skills` projection and parity meta-test extension. **Constraints:** the operator applies the ruleset on
  GitHub, never an agent, and a deferred-work row holds that act until then; adding `gh-pr-merge-admin` to
  `session_denials` is a governance act landed with its PR, and the hook still asserts its matchers equal the list;
  `steward init` still installs nothing and writes nothing; `prove-row` works in a scratch worktree and never writes a
  row; the receipt is posted only by a full green run on a clean tree, never by a skip; Cursor's live verification is
  recorded only from a live denial; no `pixi add` or `pixi update`; flags: the gates, the hook and the checks carry
  `flag-exempt: detector-or-gate`, the how-to is documentation, the fixes carry none; no hand edit of `SPEC.md` or
  `sprint-status-ledger.yaml`. Owner `spec-pyforge-steward`.

- **2026-11-30 (the Cursor pilot's gate gaps close, and the session hook reaches every first-class harness) — Ruled:**
  the Cursor pilot (warden Story 38.1, PR #2465) passed. Its independent audit found four places where steward's gates
  let a burn-down's failure through (warden `spec-38-1-the-cursor-pilot-s-four-warden-fixes.md` § Audit, findings S1 to
  S4; rows DW-steward-cursor-pilot-2026-11-30-1 to -4). `prove-row` cannot judge a new test in an existing test file,
  and it judges a fix only as a whole, so the pilot's unpinned sub-fixes would have passed. Nothing runs it. The receipt
  can be posted by hand, and a push can skip the pre-push hook with no line in the skip journal. Two admin routes around
  the required checks, the REST merge and a direct push to `main`, pass the session hook. Phase 3 of harness parity
  also carries the rest of the hook's rollout named in the 2026-11-29 entry. Operator rulings of 2026-11-30 (the gap
  analysis, Tier 3,
  `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`,
  section 1): D30 (Phase 3 is one planning commit, one review and one branch; as amended by D37 the same day, its PR
  lands the ready Stories, and each blocked Story lands later in its own PR once the operator unblocks its harness, so
  the gate fixes do not wait for those live verifications), D31 (only `cursor-agent` and `agy` are installed here; the Codex, Copilot and Devin
  Stories are minted blocked, each naming the act that unblocks it) and D35 (a fixed row whose fix has a hunk no test
  pins reds the full preflight, and so the receipt). D34 (marshal writes `agy` trust only for the dispatch worktrees it
  creates; restated by D38 as exactly the path `dispatch_worktree_path()` returns) is marshal's. **For steward:** this entry binds `spec-pyforge-steward` CAP-186 (amended: a node that
  `origin/main` does not define is `absent`, a node under the repository's `tests/` runs in `pyforge-guild`,
  `--per-hunk` proves each hunk of a fix, and `prove-rows` judges every fixed row a branch resolves), CAP-159 (amended:
  a full run carries the blocking lane `preflight-prove-rows`, and the receipt names the journal run that earned it, in
  a shape the CI step checks against the pull request's head), CAP-165 (amended: three new denials,
  `preflight-receipt-hand-post`, `git-push-skips-pre-push-hook` and `git-push-to-main`, and the REST merge under
  `gh-pr-merge-admin`; the MCP rule reads every harness's spelling and any server-name prefix; Antigravity, Codex, the
  Copilot cloud agent and Devin register the hook, each recorded only from a live denial; the root `.mcp.json` is
  tracked once Copilot's record exists; the loop-home guard covers both roots core's resolver names; the success names
  no count of ids) and CAP-183 (amended: six
  advisory desktop rows). It realizes `spec-pyforge-marshal:CAP-306`, `spec-pyforge-mason:CAP-25`,
  `spec-pyforge-core:CAP-15` and `spec-pyforge-scribe:CAP-27` with no text change. It decomposes as two Epics. Epic 157,
  the pilot's four gate gaps: Stories 157.1 (`prove-row` judges a new test in an existing file and proves each hunk),
  157.2 (a full preflight proves every fixed row the branch resolves, and the receipt requires that lane), 157.3 (the
  receipt names its run; a hand-posted receipt and a push that skips the pre-push hook are denied) and 157.4 (the REST
  merge and a direct write to `main` are denied; marshal finalize's promote push keeps working, since it runs inside
  marshal's own process). Epic 158, the hook's rollout: Stories 158.1 (the MCP rule reads any spelling and prefix, and
  one meta-test holds every MCP config to one rule), 158.2 (Antigravity, live-verified with `agy -p`, and its tracked
  `.agents/mcp_config.json`), 158.3 (Codex), 158.4 (the Copilot cloud agent, and the Copilot CLI that marshal's Copilot
  profile launches; then the root `.mcp.json` that Claude Code and the Copilot CLI share, with `conda_forge_server`
  alone, never `marshal`, whose MCP server carries an outward push no hook gates; marshal Story 136.5 merges marshal's
  entry inside loop homes), 158.5 (Devin CLI, after marshal Story 136.6 corrects its profile) and 158.6 (six advisory `steward init` rows:
  the Claude instruction-file mode, the MCP server's environment, the CFE data set, `GH_TOKEN` by presence, the
  loop-home root and tmux; the hook's loop-home guard reads the same resolver, a governance act on its `trigger`
  text). Three Stories are blocked (D31). 158.3 waits for the operator to install the `codex` CLI here (0.139 or
  later), sign it in and trust this project in Codex. 158.4 waits for the operator to start a Copilot cloud agent session on a branch of this
  repository, with `conda_forge_server` in its cloud-agent MCP settings, and to install and sign in the Copilot CLI;
  the profile's record needs a denial in both. 158.5 waits for the operator to install the Devin CLI here and sign it
  in. Doctor's Epic 78, scribe's Epic 43 and marshal's Epic 136 land in the same PR, except the blocked Stories (D37).
  **Amended the same day after the Fable planning review of `5018d3cb6f`** (operator rulings D37 to D42, the gap
  analysis section 1): D37 lands the Phase 3 PR without the blocked Stories 158.3, 158.4 and 158.5, each later in its
  own PR; D38 has Antigravity and Codex live-verified in a worktree at the exact path `dispatch_worktree_path()`
  returns, trusted at that path only; D40 tracks no MCP config before every harness that reads it is live-verified,
  so 158.1 lands the parser and the matcher only and the root `.mcp.json` moves into 158.4; D41 accepts `--per-hunk`
  judging `.py` hunks with an AST change only, as a planner's deviation from D35, each other hunk listed by path and
  counted in the receipt; D42 approves the render of CAP-165 and CAP-186 these fixes move. The review's other fixes
  ride the same Stories: a row is judged at its own fix commit, a failure is read from the node's JUnit XML and never
  from a missing name, the receipt is posted only from a green full journal record, the hook-skip denial reads git's
  environment, and the loop-home guard covers both roots. **Amended again the same day after the re-review of the fix
  commit `ee376d331d`** (operator rulings D45 to D47, the gap analysis section 1): D45 narrows the `name-error` case, so a
  hunk is set aside only when it does nothing but add top-level definitions and every test errors on one of their names;
  every other such hunk, the mixed case included, is unpinned and blocks, and doctor's row tests run as subprocesses.
  D46 keeps CAP-159, CAP-183 and CAP-186 `shipped` for what is built and marks each clause added on 2026-11-30 unbuilt
  until its Story lands; CAP-165 reads `ready`, so it needs no mark. D47 applies the re-review's other fixes: a test
  errors only on a name the reversal removes, a row is judged with its own tests, the lane's report outlives its scratch,
  a hand-written journal is named instruction-only, a deletion of `main` keeps its own denial, the live Claude denial
  runs as marshal dispatches it, Devin's own capture answers whether it reads `.mcp.json`, the blocked Stories write
  where scribe's cut moves the session-guardrails text, and scribe alone rewrites the `/.agents/` ignore comment.
  Doctor's citation check lands before the first steward closure, so it judges every one. **Amended a third time the
  same day after the third look at `61b3b08a40`** (operator rulings D49 and D51 to D56, the gap analysis section 1):
  D49 stops a crash from counting as proof. Each test first asserts that its entry point did not crash, carrying the
  exception line, and `prove-row` reads that line as it reads any failure: a crash on a name the reverted fix removes
  proves nothing, and any other crash still fails (D54 confirms that reading). A collection error's missing name is
  read from its last error line, never its fixed message. Since a helper reverted apart from its use now reads as set
  aside, each set-aside hunk names the hunk that uses it, which must be pinned (D55, which amends D45). D51 holds every
  harness's live record to the observed reason CAP-165 already requires: each live denial is recorded from the
  session's own kept output. D56 has Story 158.1 re-verify both harnesses already recorded, Claude with the argv
  marshal dispatches it with and Cursor with `cursor.toml`'s, and rewrite both records. D52 corrects only scribe's
  wording, and D53 approves the one render of CAP-186 these fixes move; CAP-165's text does not move. **Amended a
  fourth time the same day after the fourth look at `af667ccc03`** (operator rulings D57 to D59, the gap analysis
  section 1): D57 reverses D56. Cursor's re-verification leaves Story 158.1 for a new Story, 158.7, which is not
  blocked (`cursor-agent` is installed) but lands in its own PR after this one; Cursor's 2026-11-30 record stands until
  158.7 writes a new one, since every station dispatches to Cursor first. 158.1 keeps Claude only. Both probes install
  the `local-recipes` environment first, and a re-verification that fails leaves the old record standing. 158.7 settles
  Cursor's argv (`--approve-mcps --force`, as Story 156.5's session used) and what counts as Cursor's observed reason
  when it shows its own text instead of the hook's for an MCP denial: that text, with the hook's reason for the same
  call replayed from the kept output. D58 judges the commits that prepare a fix: the commits after a ledger's previous
  closure that touch a row's files may only add names, each used by a pinned hunk of the fix commit, so registrations
  and wiring go in the fix commit; and a set-aside hunk no pinned hunk uses now fails the row outright. The blocked
  Stories may spend the 256 bytes scribe's cut keeps, up to the 16 KiB cap itself. D59 approves the render of the
  CAP-165 and CAP-186 text these fixes move: an observed reason contains the roster's, and the preparatory-commit and
  uncovered-hunk rules. **Amended a fifth time the same day after the fifth look at `5719903647`** (operator rulings
  D60 to D62, the gap analysis section 1): D60 found that dispatch never read Cursor's packaged record, since the
  repository's own Cursor overlay replaces the packaged profile whole and carried none, so every unattended Cursor
  dispatch was refused; a small marshal Story, 137.1, restored the record in the overlay on `main` ahead of this PR,
  and 158.7 writes its new record into both files alike and reads it the way dispatch does. D61 keeps
  `--approve-mcps` out of Cursor's dispatch argv, where it would load the 10 GB recipe environment in every worktree
  and approve every MCP server Cursor finds: it stays in the probe, so Cursor's dispatch record covers the shell and
  edit denials and its MCP denial is shown under the probe; `--force` was already live. 158.7 replays the payload
  Cursor really sent, beside a control call that runs, and now waits, blocked, until this PR merges and the operator is
  present, since a serial drain would otherwise dispatch it unattended. D62 approves the render of the CAP-165 and
  CAP-186 text these fixes move: a set-aside hunk may be any pure add, an import or a class member included, and a
  fix's preparation is judged from the branch's start, merges and the fix's own files included, while another row's
  preparation is left to that row. A size ruling for scribe's cut never shrinks the blocked Stories' room under the
  16 KiB cap. **Amended a sixth time the same day after the sixth look at `8c4eb8103d`** (operator rulings D63 to D65,
  the gap analysis section 1): D63 amends D45. A hunk that only adds names, reached by some of a row's tests and left
  alone by the rest, is set aside rather than failed, and still needs a pinned hunk that uses it; a name reached only
  through a lookup with a fallback is the risk this accepts, and the how-to says so. A hunk that does more than add
  names still fails when any test cannot reach it. D64 lets a fix take a second commit: when a review sends a fix back
  and the follow-up re-cites the row, all the row's fix commits are judged together as one fix, at the last one's
  tree, and history is never rewritten. A hunk counts as only adding names when every name is new and nothing runs as
  the module loads, in the fix itself as in its preparation, and another row claims a preparatory commit only when its
  fix comes after it. A Story that closes no row lands after the fix of any later row whose files it touches. 158.7
  keeps both control sessions' first events, compares the permission field as data, ties each denial in its record to
  the argv that ran it, and observes which servers a dispatch session loads, the premise of D61; marshal Story 137.1
  merged as PR #2466. D65 approves the render of the CAP-186 text these fixes move, and of
  spec-pyforge-marshal:CAP-306's, which now lets an overlay repeat the packaged record verbatim. **Amended a seventh
  time the same day after the seventh look at `a68f8a10f1`** (operator rulings D66 and D67, the gap analysis section
  1): D66 orders the reviews. A review follow-up that lands after a Story built on its fix pulls that Story's commit into
  the fix being judged, where it fails, so each fix's own review and its follow-ups now land before the first commit of
  any Story that depends on it; a follow-up too late for that order re-cites the latest row whose fix touched the same
  lines. A hunk only adds names when no builtin and no base class already binds them, and never on a decorated class or
  a class built on something from outside the repository, which also retires the Django risk the how-to named; a
  follow-up that only adds a test joins the fix it re-cites; and a failing test pins a hunk whatever the other tests
  show. 158.7 stops reading Cursor's first event, which always says "default" and lists no server, and shows instead
  what `--force` lets through and what a session without it is refused, and that a dispatch session never reaches the
  recipe server. D67 approves the one render of the CAP-186 text these fixes move. **Amended an eighth time the same
  day after the eighth look at `2629c7dd22`** (operator ruling D68, the gap analysis section 1): D68 approves the chain
  for implementation once four small fixes land. A fix's preparation is judged right up to its last commit, so nothing
  slipped in between a fix and a follow-up that only adds a test escapes the proof. Two Stories that edit the same CI
  workflow lines take turns, each finishing its review first, and doctor's skill re-anchor lands inside its own Story.
  158.7 runs the dispatch session first, checks that Cursor holds no standing approval for the recipe server, shows the
  server's tool missing in that session, and leaves removing the probe's approval to the operator.
  **Constraints:** one script serves
  every harness; a record is written only from an observed live denial of a governed write, a gated shell command and a
  `conda_forge_server` submission for a recipe that does not exist (D29); a harness gets a tracked MCP config only after
  the live MCP denial of every harness that reads it, and none before (D40); each `session_denials` change, a `trigger` text included, is a
  governance act landed with its matcher, and a fail-closed refusal adds no id; the receipt's shape is no secret, so it
  stops an agent, not a person holding the token; `PYFORGE_PREFLIGHT_SKIP=1` stays the one journaled opt-out; marshal
  finalize's push and the ruleset's bypass do not move (D20); only the operator installs a CLI, trusts a project,
  starts a cloud session or flips a `blocked` key; no `pixi add` or `pixi update`; no hand edit of `SPEC.md` or
  `sprint-status-ledger.yaml`. Owner `spec-pyforge-steward`.

## 2026-12-03 — Nothing runs in `local-recipes`, and the estate's environments solve as one

*Appended 2026-12-03 as a dated section (CHAIN-STANDARD § 3, step 1). It finishes what Stories 63.1, 63.6,
67.1 and 117.8 began (the Guild default, no station on the factory environment, the laptop SBOM, the
pull-request CFE lane) by moving the recipe factory itself off `local-recipes`, and by making one solve
answer for every environment that can share it. Status: specced and minted the same day
(spec-pyforge-steward CAP-187 to CAP-190, FR-61 to FR-64, Epic 159 with six `blocked` Stories). Nothing
here changes the Foundry's shape; the Unifying Strategy owns it.*

### The Dream

Nothing the estate runs needs the 9.3 GB environment. The recipe factory (the conda-forge-expert scripts,
their regression net, the recipe builds and the recipe MCP server) runs in one slim environment composed
from features the estate already has, and every other task that still sat in the factory's table runs
where its libraries already are. `local-recipes` stays in `pixi.toml` as a definition nothing calls. And
no two environments disagree about the version of a library they share: the environments that can solve
together do so once, so what the type gate checks is what a station suite tests and what a dispatch runs.

### What is real (verified 2026-12-03)

- **The environment.** `local-recipes` declares 221 dependencies (11 more on linux-64) and 107 tasks; its
  lock is 1,157 packages on linux-64, 2,295 MB to download and 9.3 GB on disk.
- **What the factory imports.** The 76 CFE scripts import 13 third-party modules, all light (`requests`,
  `yaml`, `ruamel`, `packaging`, `truststore`, `conda_forge_metadata`, `pyarrow`, `rattler`, `zstandard`,
  `jinja2`, `tomli`, `google`, `vdb`), and none of `dagster`, `transformers`, `llama.cpp` or `wagtail`.
  `mcp_parity.py` imports `pyforge.marshal`, and the meta tests read the installed `bmad_loop` package.
- **What the net needs.** The full `test-ci` selection run in `pyforge-guild` passes 9,644 tests and fails
  33, every one for a missing package: `pyarrow`, `conda-forge-metadata`, `conda-smithy`, and one skip for
  `conda-build`. In `pyforge-foundry-full` it passes 9,703; only `conda_smithy` is missing there.
- **Who still calls the environment.** One CI job (`cfe-regression-net`, the full net, after freeing the
  runner's disk); the tracked MCP configs `.cursor/mcp.json` and `.agents/mcp_config.json`; the recipe MCP
  server's build call; six files that read the conda-forge pinning file at `.pixi/envs/local-recipes/conda_build_config.yaml` (`conda_forge_server.py` twice; the two shell scripts warn and the Python sites fall back to a literal default when it is absent) and three tests that read or fake that path; the evals driver; `scripts/fleet_scan.py`'s detector fallback; `steward estate verify` through `verify-env`, whose script hard-codes the environment's name and imports `conda_smithy`; `bootstrap_data.py`, which spawns `pixi run -e local-recipes <task>` eight times; two rows of `docs/governance/machine-readiness.yaml` (`mcp-conda-forge-server` and the `cfe-data` remedy); `recipes/copilot-cli/update.py` and `_bmad/custom/bmad-review.toml`; one script's hard-coded `gh` path; three more tracked MCP configs queued behind the blocked Stories 158.3 to 158.5; and, outside the repository,
  the operator's `~/.claude.json`, whose `gemini` and `conda_forge_server` entries run the environment's
  `python3` directly.
- **The task table.** Of the 107 tasks, 64 are CFE command lines, 5 are CFE test tasks, 8 build recipes,
  10 are Guild-type (their libraries are already in `pyforge-guild`), 4 drive the Kedro prototype, 15 are
  `wiki-*` (11 of them name modules `src/sentinel` does not have) and one is `test-packaging`, whose
  description cites `openpyxl` although no file under `tests/packaging` mentions it.
- **The session hook keys on the name.** The denial of an outward `submit-pr` or `prepare-pr` run through
  a pixi task holds only when the environment is `local-recipes`; the same task under another environment
  name is not denied.
- **Drift today.** `pixi.toml` has no solve-group. On linux-64, 161 of 1,440 package names resolve to more
  than one version across environments; among the 21 environments the trial grouped first, 54.
- **The trial.** On a scratch copy of the manifest and lock, one solve-group over 25 existing environments
  plus a new `cfe` environment solves on linux-64, osx-arm64-min and win-64 with no package at two versions.
  Adding `cfe` moves no other environment. Composed from the `pyforge-marshal` and `pyforge-doctor`
  features with `build` and `grayskull`, `cfe` is 462 packages, 533 MB to download and about 1.9 GB on
  disk, with no `transformers`; the full CFE net passes 9,703 tests in it, and its 7 failures are the two
  kinds named below under *Lint* and *Two failures*. The pinning file sits at the new environment's
  prefix. In the grouped lock `pyarrow` is 25.0.1, `dagster` 1.13.28 and `protobuf` 7.35.1, and
  `pyforge-ci` keeps the same package names. 24 station and Guild test tasks were run on that lock
  against the real tree: 22 exit 0, and the two that do not fail the same way on today's lock.
- **Lint.** `conda-smithy` cannot enter the group: its 3.x line needs `py-rattler <0.23` (the group holds
  0.27), which is the open upstream row `sbom-conda-smithy-co-solve`. Reached through `pixi exec` the lint
  leg works, at a cost of about 40 s over the suite, and the floating spec resolved 2026.11.6, newer than
  any version the lock names. Six stub tests fail: two because the stub written for 3.62.0 no longer
  stops the linter's hints fetch, and four because they import `conda_smithy` in the test process, which
  the new environment does not carry.
- **A scratch environment needs the real sources.** Path packages install as editable. A trial that
  copies the packages makes marshal's tree-read guard and steward's repository walk fail for a reason
  the lock did not cause; pointing the trial at the real package sources removes it.
- **Trial results carry the day's index.** The re-solve read conda-forge on 2026-12-03, so some version
  moves are that day's releases and not the group's effect.

### Operator rulings (2026-12-03)

1. **`local-recipes` stays defined and nothing calls it.** It is not deleted from `pixi.toml`; no workflow,
   task or code path invokes it.
2. **No version drift, by construction.** Slim environments never resolve a shared library to different
   versions; solve-groups and shared features guarantee it in the lock. Dependency lists are composed from
   features, never copied, and the estate keeps as few environments as the work needs.
3. **Lint through `pixi exec`.** `conda-smithy` is not installed in the new environment.
4. **One strict group.** Every environment that can solve with the union does, in one solve-group. The
   alternative, a second group split at atlas, was declined.
5. **The group moves to `pyarrow` 25.** This replaces the same day's first answer (hold 24): a floor does
   not hold a version, a ceiling would need a new pin-policy hold, and the one recorded reason for 24, an
   osx-arm64 gap in `pyarrow-core` 25, no longer holds (the lock resolves its builds on all three
   platforms). `vuln-db`, which already asked for 25, joins the group.

### The shape the Spec pass starts from

One new environment, `cfe`, and two new features: a dependency feature that holds only what the composed features lack for the factory (today `pyarrow`; `rattler-build` and `conda-forge-metadata` are `pyforge-mason`'s own pins, which `cfe` names by composing that feature or one shared declaration and never copies, the solve re-trialed) and a `.env` activation the way `local-recipes` has it, and a tasks-only feature that receives the 77 CFE, test and build tasks by header
rename, as `guild-tasks` did in Story 63.1. The dependency feature is also composed into
`pyforge-foundry-full`, so the union environment stays the proof that the group solves. The Guild-type
tasks move to `guild-tasks`. The pinning file is read from the running environment's prefix. The lint leg
calls `pixi exec` with one exact pin kept in one place; its stub is ported to the pinned version, and the
four tests that import `conda_smithy` get a lane that has it. The hook's submission denial moves off the environment's name first; then its refusal of a task run through `local-recipes`, today limited to the Guild tasks, is generalised to every task another environment provides, with its roster row and tests, as the tasks move. Every caller listed above is re-pointed, and
a repository-wide guard, the wider form of the station guard of `spec-pyforge-steward:CAP-152`, reds any
active path that names the environment. The solve-group lands after that, as its own lock change. Raising
`pyarrow` to 25 edits atlas's package manifest and `pyproject.toml`, which dates atlas's chain forward.

It works with `spec-pyforge-steward:CAP-5`, `spec-pyforge-steward:CAP-152`, `spec-pyforge-steward:CAP-167`
and `spec-pyforge-steward:CAP-175`, and with `fnd:CAP-12` and `fnd:CAP-13`. The CFE surface stays under
conda-forge-expert and `spec-pyforge-mason`; a change to it lands as a CFE retro.

### The edge of the group

Eleven environments stay outside, each for a stated reason, and the list is derived and checked the way
`docs/foundry/sbom-gaps.md` is, never kept by hand.

- `local-recipes`: by ruling 1.
- `grayskull`: its `crm` feature caps `click <=8.4.1` while `httpx2` needs `click >=8.4.2`. The solver
  refused it on 2026-12-03. Upstream row `sbom-crm-click-cap`.
- `conda-smithy`: `py-rattler <0.23`. The solver refused it on 2026-12-03. Upstream row
  `sbom-conda-smithy-co-solve`.
- `python-agent-platform`: upstream row `sbom-python-agent-platform-co-solve`.
- `platform-dev`, `platform-ci-test`, `dbgpt-sidecar`, `mcp-host`: the platform family, whose manifests document disjoint `fastapi` and `mcp` lines. Not trialed.
- `platform-object-storage`, `bmad-ui`, `bmad-suite-full`: standalone linux-64 environments. Not trialed; the object-storage feature already solves inside the group through `pyforge-foundry-full-stack`, so `platform-object-storage` is trialed first.

An environment joins when its reason is gone. `pyforge-foundry-full-stack` must be in the group: it
composes the atlas feature, and left outside it drifted from the union by 45 packages in the trial.

### What done means

Done is the repository's own bar on the real change: a full-scope `pr-preflight` that exits 0 and
`detectors-ci` at exit 0. The scratch results above are evidence for the design, not that bar. Four lanes
were not run in scratch and each must pass on the real change: `lint-types` (ruff and mypy on the shifted
versions), the Platform CI suite, the coverage gates, and the docs-site and Pages build. Beyond the bar:
the full CFE net is green in `cfe` with no disk-freeing step; the guard finds no active reference to the
environment; the hook denies an outward submission run from `cfe`; a lock-parity check finds no package
at two versions inside the group; and `environment.yaml` is regenerated in the same change.

### Two failures this effort does not own

Both fail on today's lock, on this checkout only, and CI's clean checkout is green; no workflow's path rules select either test for this effort's diff. They are herald's and doctor's, each through its own chain entry. No tracked row names them yet, and whether to mint deferred-work rows or let clean checkouts stand is the operator's (a Spec Open Question); this effort names no precondition on them.

- **Herald.** `test_herald_has_no_design_transport_left_to_construct` fails where an untracked
  `pyforge/herald/transport/` directory survives from before the 2026-11-28 retirement, holding only a
  stale `__pycache__`: `find_spec` reads it as a namespace package. A test of what the package ships
  should not turn on leftover bytecode. Herald's to fix.
- **Doctor.** `test_bmad_artifacts_integrity` reports the untracked Tier-3 file
  `pyforge-marshal/implementation-artifacts/agy-smoke-136-2-2026-12-02.md` as `uncovered`: the drift check
  has no classification rule for it. That reds `test-ci-meta`, the pull-request lane's local twin, on any
  machine that holds the file. Doctor's to fix.

**Closed 2026-12-03.** The operator ruled "Yes, fix both" and both were fixed through their own stations' chains, not as deferred-work rows: herald Epic 71 / Story 71.1 and doctor Epic 82 / Story 82.1 (PR #2473, merged). This section stays as the record of why this effort left them out.

### Operator rulings (accepted 2026-12-03)

The operator accepted the seven recommendations this section was drafted on, the same day, and then ruled
on the one question that had none (13); rulings 14 and 15 confirm the two assumptions the Spec pass made, and ruling 16 releases the Epic. They continue the numbering of the rulings above.

6. **`local-recipes` after the move.** It is frozen as it is. It keeps composing the task features for one
   rollback window, during which the hook refuses any task a slim environment provides, and then loses
   them; the Spec pass names the window. Its dependencies shrink only on a later ruling about its purpose
   (a rollback path, a personal lab, or a reference list).
7. **The 15 `wiki-*` tasks retire.** `src/sentinel` stays untouched until scribe, whose Dream claims
   sentinel, rules on archive or fold.
8. **The Kedro prototype's four tasks move to the `pyforge-atlas` feature.** `graphviz2drawio` exists in
   no slim environment, so the prototype's draw.io export is skipped there.
9. **`~/.claude.json` is the operator's to re-point.** No repository code writes it and no agent does.
   The operator moves its two entries to the tracked launch form once `cfe` exists, and `steward init`
   flags any MCP entry that resolves into the factory environment.
10. **Delivery is one Epic landed twice:** the decoupling first and the solve-group second, because the
    second rewrites the lock for every environment.
11. **The environment is `cfe`,** composed from the marshal and doctor features and never from the whole
    Guild feature, which would bring `transformers` back.
12. **The optional heavies.** `google-cloud-bigquery` is not carried (Phase P has never run against this
    checkout's atlas) and is recorded as a named gap. `test-packaging` moves to the `pyforge-atlas`
    feature with its description corrected.

13. **`conda-forge-pinning` joins the `pyforge-mason` feature.** Mason's environment has no pinning
    package today, so `mason recipe build` runs without the overlay unless the factory environment happens
    to be installed; with the package, the verb reads the file from its own prefix. It is 67 KB with no
    dependencies. The other course, the verb dispatching into `cfe`, was declined: it makes station code
    depend on a second environment at run time, which `spec-pyforge-steward:CAP-152` exists to prevent. In
    the trial the line reached `pyforge-mason` and `pyforge-container` and not `pyforge-guild`, which
    takes mason as a package and not through that feature; with the same line in the Guild feature,
    `pyforge-guild` and `default` gain the package, no other environment moves and the group stays without
    drift.
14. **The rollback window ends with Story 159.6.** Ruling 6 left its length to the Spec pass, which read it as the merge of the Epic's last Story, the one that stops the environment composing task features, after the solve-group landing. The operator confirmed that reading on 2026-12-03 ("Confirm both"), so the window covers the solve-group landing as well as the move of the tasks.
15. **`cfe`'s size bound is 2.5 GiB on disk.** The bound CAP-5 holds the Guild to, against about 1.9 GB measured in the trial (462 packages, 533 MB download). The operator confirmed it on 2026-12-03 ("Confirm both").
16. **Epic 159 is released: all six Stories leave `blocked` for `backlog`.** The operator ruled it on 2026-12-03 ("Release all six"), after being told that a `backlog` key is something an unattended drain can pick up. `backlog` makes the six drain-queueable, and none can launch until its story spec exists (`MRS-DISP-005`: no `spec-159-*` is tracked on 2026-12-03). Steward drains serially (`max_parallel = 1`); serial mode only orders by Deps and never gates on them, and the Deps parser reads only `S-`-prefixed ids, so it reads none of this Epic's. Author the story specs in Deps order and start each run only after its predecessor is `done`; only a parallel wave holds a Story whose declared Deps are not all done. The release went through an isolated feed and `sprint-ledger-sync --allow-regression`, which names each key.

**Constraints:** `local-recipes` is never deleted and `[feature.local-recipes.dependencies]` keeps its
name, because four readers parse it as data; a task name lives in one feature of an environment; a
dependency list is composed by feature name, never copied; no pin is lowered and no hold is added to make
a solve pass; the lock moves by `pixi lock` alone; `conda-smithy` and `crm` stay out of the group until
their upstream rows close; nothing is opened upstream without the operator's ask; the operator's
`~/.claude.json` is never written by an agent; the two checkout-local failures are herald's and doctor's
through their own chain entries, with no precondition on this effort. Owner `spec-pyforge-steward`.

### Operator rulings (implementation, 2026-12-03)

Made in the implementing session, after the Epic was released. They continue the numbering above and
supersede, where they say so, rulings 6, 7 and 10 and the edge list in *The edge of the group*.

17. **One PR, and the rollback window closes in the same merge** ("One PR, window closes in the same
    merge"). Supersedes ruling 10's two landings. All six Stories land on one branch; the window of rulings
    6 and 14 opens and closes inside it, so `main` never holds an environment that composes task features
    another one provides. No window refusal is built, the guard carries no window exemption, and the hook's
    `guild-task-via-local-recipes` rule retires as dead text: `local-recipes` composes no task feature.
18. **`local-recipes` is the operator's personal lab** ("local recipes stays as personal lab"). It answers
    ruling 6's question about its purpose. It stays defined, outside every solve-group, and nothing tracked
    calls it; its dependency table is the operator's, and no agent shrinks or edits it unasked.
19. **`src/sentinel` is archived with the tasks** ("Archive it with the tasks"). Supersedes ruling 7's
    wait for scribe. `src/sentinel/` moves to `archive/src/sentinel/` and `conf/base/knowledge.yml` to
    `archive/conf/base/knowledge.yml`, structure-preserving; its four tests are archived with it, so the
    named gap of an uncollected test closes.
20. **The two upstream rows stay drafted** ("Keep drafted, decide later"). `sbom-conda-smithy-co-solve` and
    `sbom-crm-click-cap` are not opened; nothing goes upstream without the operator's ask.
21. **The `conda-smithy` environment retires and `grayskull` stays** ("Retire conda-smithy, keep
    grayskull"), on the deep trial of 2026-12-03. The environment's last caller, the `lint` task, reaches the
    linter through `pixi exec` at the one pin (Story 159.3). The `conda-smithy` and `shellcheck` features
    stay defined, because `docs/foundry/sbom-gaps.md` derives rows from them, and the lab composes both, so
    pixi reports no unused feature. `grayskull` keeps one live caller (`conda_forge_server.py` runs `pixi run
    -e grayskull pypi`) and its `crm` cap.
22. **`platform-dev` and `python-agent-platform` share a second solve-group, `platform`** ("Yes, group the
    two"). They solve together and not with the union; `sbom-python-agent-platform-co-solve` stays their
    upstream row.

**Realization (2026-12-03).** The deep trial put `platform-object-storage`, `bmad-ui`, `bmad-suite-full`,
`mcp-host` and `platform-ci-test` in the group under ruling 4: each solves with the union, so 31
environments are in `estate`. Joining moved resolved versions and no declared pin: `platform-ci-test`
resolves `docutils` 0.22.4, `ipython` 8.37.0 and older `virtualenv` and `filelock`, and the group resolves
`filelock` 3.32.6, `tomlkit` 0.13.2, `zstd` 1.5.7 and `importlib-metadata` 8.7.1. Five environments stay
outside, each with a row in `docs/foundry/solve-group-edge.yaml`: `local-recipes` (ruling 18), `grayskull`
(the `crm` cap), `platform-dev` and `python-agent-platform` (group `platform`, ruling 22) and
`dbgpt-sidecar`. The `conda-smithy` row of *The edge of the group* is stale on that trial: the solver's
refusal came from this repository's own `<4` hold on the feature, not from `py-rattler`, and the operator
kept the upstream row drafted rather than reopen it.

## 2026-12-04 — Every station CI job takes one pytest worker per vCPU

- **2026-12-04 (every station CI job takes one pytest worker per vCPU) — Found and ruled:** the station suites, the
  `scripts-suite` job and the CFE meta lane pass `-n auto` to pytest-xdist. With psutil installed, `-n auto` counts
  physical cores. On a 4-vCPU `ubuntu-latest` runner that is two workers, so every one of these jobs used half its
  vCPUs. mason Story 51.1 found it: its first branch dispatch of the full CFE net (run 47406463950) logged
  `created: 2/2 workers`. Pinned to two cores and their hyperthread siblings, that suite took 97 s on two workers and
  75 s on four. On CI, four workers cut it from 93 s to 52 s (run 47409776619). `tests/durations/README.md` already
  assumes "four workers, as the CI runner runs the task". The local preflight is unaffected: it sizes each lane through
  `PYTEST_XDIST_AUTO_NUM_WORKERS`. **Ruled** (operator, 2026-12-04: "fix the other station CI jobs to use all vCPUs
  too"). **For steward:** this entry binds `CAP-175` (the preflight and a PR's CI answer within a measured budget;
  realized, no text change) and decomposes as Epic 160, one story. `pyforge-station-tests.yml`, `detectors.yml` and
  `cfe-regression-net.yml` set `PYTEST_XDIST_AUTO_NUM_WORKERS: "4"` at workflow level, the estate convention in which
  the caller sizes `-n auto`. **Constraints:** no task, `run:` line, trigger, path filter or shard count moves; Platform
  CI keeps its own `-n 4`; a job that gets slower or fails with four workers keeps two and is named in the story spec.
  No flag (a chore). Owner `spec-pyforge-steward`.

## 2026-12-04 — A green full preflight answers for what main runs

- **2026-12-04 (a green full preflight answers for what main runs) — Found and ruled:** the full CFE net's
  `TestReadPixiConfig` failure sat on `main` through five pushes (fixed in PR #2471) while every local preflight was
  green. Under ruling D1 the net's job (`cfe-regression-net.cfe-regression-net`) runs on the push to `main` and never on
  a pull request, its registry row names no local twin, and `pr-preflight-lanes` runs `test-ci-meta`, never `test-ci`;
  the twin guard (Story 153.2) skips every `trigger: main` row. Read from the workflows on 2026-12-04, ten jobs run on
  that push and never on a pull request: the three image builds, the two golden-path jobs, the full CFE net,
  `pages.deploy` and the three `kedro-viz-publish` jobs. The last four carried no `trigger: main` mark, because the mark
  is typed by hand. **Ruled** (operator, 2026-12-04, "Run it here", on the recommendation to keep D1 and close the gap
  locally): pull requests keep only the meta subset; `test-ci` in `cfe` becomes the full net's local twin, judged as
  the push to main (its workflow's `on.push` paths and its job's `if:` read for that push) in a full run and a touched
  run alike; the registry's `trigger: main` marks are held to the workflows; and each such job names a twin some lane
  runs or a written reason none can (`local_twin_waived`: a container engine it needs, or something it publishes).
  `test-ci-meta` stays, since it runs the meta tests in the Guild environment with its own skips. **For steward:** this
  entry binds `CAP-159` (amended: the twin rule reaches the jobs that run only on main) and works with `CAP-175`
  (ruling D1, no text change); it decomposes as one Story under Epic 117 (117.48). **Constraints:** no workflow,
  trigger, path filter or `if:` moves; no container build joins the preflight; the CFE suite and its `test-ci` task do
  not change. No flag (a chore). Owner `spec-pyforge-steward`.

## 2026-12-04 — Version currency reaches past the root `pixi.toml`

*Appended 2026-12-04 as a dated section (CHAIN-STANDARD § 3, step 1), at the operator's ask and in a change of its
own, apart from the estate refresh that exposed it (branch `estate-refresh-2026-12-04`). Status: seed. No CAP, FR,
Epic or Story is minted; the next `bmad-spec` pass on `spec-pyforge-steward` decides the shape.*

### The Dream

An estate refresh tells the truth about the whole estate, not only the part it moves. Every place that states a
version range for a dependency has a known owner and a measured distance from the lock. A refresh never leaves a
mirrored pair half-moved without saying so. Each station's package floors catch up on the station's own cadence, so
no hold row stands in for a catch-up that nobody scheduled.

### What is real (verified 2026-12-04)

- **The refresh moves one file.** `steward estate refresh` (`run_refresh` in `pyforge/steward/estate.py`) runs the
  `pixi upgrade` that `docs/governance/pin-policy.yaml` renders against the root `pixi.toml`, restores any pin the
  policy reports lost, re-locks and journals. It runs `bump_pixi_version.py` when `pixi` itself moved. It opens no
  package manifest.
- **The fan-out check reads only ceilings.** After the lock, the refresh runs `pin_policy_check.py --fan-out`. That
  check (`station_package_ranges` and `_fan_out_candidate` in `scripts/pin_policy_lib.py`) reads each package's
  `pyproject.toml` `[project].dependencies` and `pixi.toml` `[package.run-dependencies]`, keeps only the ranges that
  carry a `<`, and reports one that excludes the locked version. A floor the lock has passed is no finding, and host
  dependencies, optional extras and `[build-system].requires` are not read at all. Nothing reports how far any of
  these sites trails the lock.
- **The version sites, and who moves each one today:**
  - the root `pixi.toml` feature tables: `estate refresh`, except the packages held in `pin-policy.yaml`;
  - each `src/shared/packages/pyforge-*/pixi.toml` `[package.run-dependencies]` and `[package.host-dependencies]`:
    the station, by hand;
  - each package `pyproject.toml` `[project].dependencies`, its optional extras and `[build-system].requires`: the
    station, by hand;
  - the pixi-version sites registered in `scripts/pixi_version_registry.py`: `bump-pixi-version`, which the refresh
    and `estate reconcile` call when `pixi` moved;
  - `recipes/bmad-suite/recipe.yaml`: `generate-bmad-suite`, which `estate reconcile` calls when a `bmad-*` package
    moved;
  - ranges written in code, such as atlas's `GIT_PKGS_MIN_VERSION` and `GIT_PKGS_MAX_VERSION` in
    `pyforge/atlas/datasets/dependency_history.py` and the `PIXI_VERSION_RANGE` of warden and mason: the station, by
    hand (the refresh branch moved atlas's range from 0.21 to 0.22 by hand);
  - `environment.yaml` and the generated docs pages: derived, regenerated by `estate reconcile`.
- **Mirrored pairs break when only the root side moves.** Three pairs are held equal by tests, and a refresh that
  raises the root side alone turns the test red:
  - doctor's hatchling floor, across `[build-system].requires`, the package `pixi.toml` host dependency and
    `[feature.pyforge-doctor.dependencies]` (DW-1-1-3, `tests/meta/test_hatchling_floor_agrees.py`);
  - scribe's `cocoindex` and `graphify` extras against `[feature.pyforge-scribe.dependencies]`
    (`spec-pyforge-scribe:CAP-28`, `tests/meta/test_package_metadata_matches_estate.py`);
  - steward's `dashboard` extra (django, channels, daphne, asgiref, channels_redis) against
    `[feature.pyforge-steward.dependencies]` (`test_dashboard_extra_pins_match_pixi_feature_pins` in
    `tests/meta/test_invariants.py`).

  The 2026-12-04 refresh broke the first two, and its full preflight found them. Raising the package side instead
  would have dated each station's code stage. The operator ruled "Rewrite, then hold": the refresh branch adds
  `never-move` rows to `pin-policy.yaml` for `hatchling` (owner `pyforge-doctor`) and for `cocoindex` and `graphifyy`
  (owner `pyforge-scribe`), keeps doctor at `>=1.32.4`, and leaves the package sites where they are. Each row's
  `until:` names a story of the owning station's own.
- **The package floors trail the lock.** Measured in the refresh session on the refresh branch's linux-64 lock, each
  station in its own environment, counting floors a minor version or more behind: atlas 20 (`duckdb >=1.5.5` locks
  2.0.1, `pyarrow >=25` locks 26.0.1, `a2a-sdk >=1.1.2` locks 1.4.0), herald 13 (`fastapi >=0.141.1` locks 0.165.1,
  `pillow >=12.3.0` locks 13.0.0, `httpx2 >=2.5.0` locks 2.18.0), marshal 10 (`packaging >=24.0` locks 26.4), doctor
  3 (`mcp >=1.28.1` locks 2.3.0, and the held `hatchling`), mason 1 (`gh >=2.97.0` locks 2.106.1), scribe 1 (the held
  `cocoindex`); steward, core, testing-kit and warden 0. A floor the lock exceeds breaks nothing today; it only stops
  saying what the station is tested against.
- **One is a real cap.** marshal's package asks `bmad-loop >=0.11.0,<0.13` in both manifests, which holds 0.12.0 in
  every environment that installs `pyforge-marshal`. The refresh raised `[feature.local-recipes.dependencies]` to
  `bmad-loop >=0.13.2` and regenerated `recipes/bmad-suite/recipe.yaml` at `>=0.13.2`, while
  `[feature.pyforge-marshal.dependencies]` and `[feature.pyforge-guild.dependencies]` stay at `>=0.12.0`. No check
  names that split.
- **A floor catch-up dates the station's chain.** Raising a station's `pyproject.toml` moves its `code` stage, so
  `chain_currency_sweep_check` reports `code→retro` until the station holds a retro, and the retro's cascade
  re-stamps its PRD and spine. It also changes the run-dependency strings the lock records, so it needs a re-lock.
  Across six stations that is six retros, which is why the refresh left the floors alone, and why a catch-up belongs
  with each station's retro, or in one effort with the retros inside it.
- **Out of scope.** Each package's own `version = "0.1.0"`: the refresh does not touch it, and it moves through
  steward's release cadence.

### What it looks like when real

- `steward estate plan` reports how far each package-manifest floor and each range written in code trails the lock,
  per station, and names every mirrored pair whose sides disagree now or would after the planned moves.
- A refresh either moves both sides of a mirrored pair together or names, in its journal, the pair it skipped. A red
  pair test in a later preflight is never the first sign.
- Each station catches up its floors as part of its retro cadence, with the plan's report as its input. A cap such as
  marshal's `bmad-loop <0.13` is reviewed when the root side passes it.
- The hold rows added on 2026-12-04 (`hatchling` for doctor; `cocoindex` and `graphifyy` for scribe) retire once their
  stations move both sides.

### Open question for the Spec pass

Whether a refresh should move the package side of a pair at all, given the chain currency it costs the owning
station, or report the pair and leave both sides to that station's retro.

**Constraints:** a pair's test is never weakened to let a refresh pass; no hold is added without an operator ruling;
the package `version` field stays out. Owner `spec-pyforge-steward`; each floor catch-up is its station's.

### Realization log

- **2026-12-04** — Captured as a seed at the operator's ask, after the estate refresh's full preflight found the
  doctor and scribe pairs red. Not yet specced; no CAP minted.

## 2026-12-04 — The estate verify after a refresh reads true

- **2026-12-04 (the estate verify after a refresh reads true) — Found:** after the estate refresh of 2026-12-04 (PR
  #2491), the operator ran `estate realize --yes` and `estate verify`. The verify confirmed the lock on linux-64 and
  read it as solvable for osx-arm64 and win-64. It went red on the Guild size bound and on five rows. The operator
  ruled "Merge, file follow-up". Each red, measured on 2026-12-04:
  - **The Guild bound.** `du -sm` of the Guild env alone reads 2,749 MiB against CAP-5's 2,560 MiB. On `origin/main`
    before the refresh (893ded44f3) it read 2,412 MiB. The 337 MiB of growth is mostly litellm, at 240 MiB. litellm
    is new, and only headroom-ai pulls it: every conda-forge headroom-ai build from 0.40.0 on depends on
    `litellm >=1.96.2,<2.0`, and 0.37.0 is the last build without it. The rest is version growth: pnpm +25 MiB,
    age +22, codegraph +15, headroom-ai +12, botocore +10 and dulwich +9, against onnxruntime -25.
  - **`pyforge-doctor-scripts-test`.** The refresh moved pytest from 9.1.1 to 9.2.0. pytest 9.2.0 reads a node's id
    from `_id`. pytest-xdist 3.8.0, the latest on conda-forge, puts a test in its `xdist_group` by rewriting
    `_nodeid`, which pytest no longer reads. `--dist loadgroup` therefore acts as `--dist load` across the estate.
    Under `-n 4`, the stdio translator module's one group ran on four workers with pytest 9.2.0 and on one with pytest
    9.1.1. Its tests share one journal file, so they raced. The lane was red twice at the worktree root with the
    refreshed environment and green twice with the old one. The preflight passed because its per-lane worker share
    is small.
  - **`pyforge-herald-live-test`.** This was the tmpfs trap, not a missing docs-site install: `docs-site-install` ran
    green in the verify worktree. With `TMPDIR` on `/tmp` (tmpfs), the built-site tests fail with `No cached compile
    metadata found`. With `TMPDIR` on disk, the same lane in the same worktree exits 0. The preflight moves its
    scratch off tmpfs (Story 155.2, ruling D19). The verify did not.
  - **`sbom-laptop-gate`.** It depends on `pyforge-station-tests`, which stops at the herald red. Its journal tail
    held only pixi's task banners from stderr, so it did not show the cause.
  - **`platform-ci-local`, kubernetes-helm's register test.** The images, container and promotion stages failed
    because the active Docker Desktop context's daemon was not running. Helm is exercised only by the platform test
    stage (`helm template` and `helm lint` under `src/platform/tests`), and that stage passed. That stage is the
    preflight lane `platform-ci-local-test`.
  - **The codegraph probe read `stale`.** This is expected under CAP-167's rule that `verify` reds on `stale`. Realize
    built the index at 18:39. The realize-journal commit `604cc53ab7` moved HEAD at 18:47, and marshal's kit rule calls
    the index fresh only when its mtime is at or after HEAD's commit time.
  - **Two concurrent verify runs collide.** Every run uses one worktree path. The second run's `git worktree remove
    --force` removes the first run's worktree.

  **For steward:** this entry binds `CAP-167` (realized; no text change) and decomposes as Epic 161, Story 161.1. The
  changes:
  - The verify runs every child with `TMPDIR` on disk, by the preflight's rule.
  - A second verify is refused while one runs.
  - A red row's tail drops pixi's task banners.
  - kubernetes-helm's register test is the platform test stage.
  - The translator tests keep one journal per test, so they pass however xdist distributes them.
  - The how-to tells the operator to re-sync the kit after committing the realize journal.

  **Open for the operator:**
  - (1) The Guild bound. Three options: amend CAP-5's bound with this rationale; move headroom-ai out of the Guild
    (alone it frees 347 MiB, with its `[proxy]` extra pins 587 MiB, but marshal's wire `auto` needs its binary,
    MRS-DISP-033); or hold headroom-ai at 0.37.0, which leaves about 2,500 MiB and lowers a floor the refresh
    raised. The ruling becomes Story 161.2.
  - (2) Hold pytest below 9.2 until pytest-xdist follows, which lowers a floor (`floors_never_lower`), or accept
    `loadgroup` as `load` until then. The groups it costs are herald's site builders and the flag-inventory live
    reports (time only) and the container-volume round trip (it skips without its image).

  **Constraints:** no capability text moves; no pin moves without a ruling; the lanes and register tests the verify
  runs stay the ones CAP-167 names. No flag (a chore). Owner `spec-pyforge-steward`.
## 2026-12-04 — marshal's tomlkit cap stops holding the estate back

- **2026-12-04 (marshal's tomlkit cap stops holding the estate back) — Found and ruled:** the estate refresh of
  2026-12-04 moved headroom-ai to 0.42.0, though 0.45.0 had been on conda-forge since 2026-12-01. headroom-ai 0.45.0
  requires `tomlkit >=0.15.2`, and every environment in the `estate` solve-group resolved tomlkit 0.13.2.
  - **What held it there.** pyforge-marshal's own `tomlkit >=0.13,<0.13.3`, in both its `pyproject.toml` and its
    package `pixi.toml`. That cap was written to match dagster-dg-core's `tomlkit <0.13.3` (1.13.15), and
    dagster-dg-core 1.13.28, the version in the lock, asks `tomlkit <0.16,!=0.13.3`. Read from the lock on
    2026-12-04, no other estate package caps tomlkit below 1.0. The `local-recipes` environment, which solves apart,
    already resolves dagster-dg-core 1.13.28 with tomlkit 0.15.2.
  - **Why it matters beyond headroom.** headroom-ai 0.45.0 also moves its `[mcp]` and `[proxy]` extras from
    `mcp >=1.30,<2` to `mcp >=2.2,<3`. Its MCP server then runs on the estate's mcp 2.3.0, which 0.42.0's cannot.
  - **Ruled** (operator, 2026-12-04: "marshal's tomlkit cap — lift it").

  **For steward:** a library move in the estate is Steward's (team memory
  `estate-env-capabilities-belong-to-steward`). This entry binds `CAP-167` (realized; no text change) and decomposes as
  Epic 162, Story 162.1. The changes:
  - pyforge-marshal's `pyproject.toml` and package `pixi.toml` ask `tomlkit >=0.13,!=0.13.3,<1`.
  - The lock moves tomlkit to 0.15.2 with `pixi update tomlkit` and moves nothing else.
  - marshal's architecture spine Stack row and the stale comments say so.
  - marshal gets a retro for its `pyproject.toml` change.

  **Constraints:** headroom-ai's floor does not move in this story; that is a separate pin move for the operator to
  rule. No other package version moves in the lock. No flag (a chore). Owner `spec-pyforge-steward`; marshal owns its
  package metadata and its retro.

## 2026-12-04 — The Guild's bound is 3 GiB, pytest stays current, and headroom-ai waits for filelock

- **2026-12-04 (the operator's three rulings on the estate verify's open questions) — Ruled:** the operator answered
  the three questions that the entries "The estate verify after a refresh reads true" and "marshal's tomlkit cap stops
  holding the estate back" left open.
  - **(1) The Guild's bound is 3 GiB** ("increase limit to 3 gb"). The Guild measured 2,750 MiB after the refresh,
    against CAP-5's 2,560 MiB; 240 MiB of that is litellm, which headroom-ai pulls in from 0.40.0 on. The bound becomes
    3,072 MiB in `du -sm` units. `cfe`'s own 2.5 GiB bound (CAP-188, ruling 15 of 2026-12-03) does not move.
  - **(2) pytest stays at its latest** ("no, use latest"). pytest 9.2.0 reads a node's id from `_id`, while
    pytest-xdist 3.8.0 still writes a test's group into `_nodeid`. So `--dist loadgroup` acts as `--dist load` until
    pytest-xdist follows. Story 161.1 made the translator tests independent of grouping. The groups left
    (herald's site builders, the flag-inventory live reports, the container-volume round trip) cost time, not
    correctness. No hold row is added.
  - **(3) headroom-ai goes to 0.45.0** ("yes make 45"), **blocked upstream.**
    - headroom-ai 0.45.0 requires `filelock >=4.2.1`.
    - The `estate` solve-group holds filelock at 3.32.6, because ibis-framework-core 12.0.0 asks `filelock >=3.7.0,<4`.
      That is the newest ibis-framework-core on conda-forge, read 2026-12-04, and it comes in through atlas.
    - `pixi lock` with the floor at `>=0.45.0` fails on exactly that conflict.
    - The operator's own MCP client already runs headroom-ai 0.45.0 in a `pixi exec` environment outside the
      estate, on mcp 2.3.0.

  **For steward:** ruling (1) amends `CAP-5` (its success's bound reads 3 GiB, 3,072 MiB) and decomposes as Epic 163,
  Story 163.1. Ruling (2) moves nothing. Ruling (3) decomposes as a Story once ibis-framework-core accepts
  filelock 4: then the three `headroom-ai` floors in `pixi.toml` (the pyforge-guild feature, the local-recipes feature
  and its linux-64 target) read `>=0.45.0`, and the lock re-solves. **Constraints:** `cfe`'s bound does not move; no
  pin moves for pytest; headroom-ai's floor does not move while the solve fails. No flag (a chore). Owner
  `spec-pyforge-steward`.

## 2026-12-04 — A preflight lane is judged once per change it can see

- **2026-12-04 (a preflight lane is judged once per change it can see) — Found and ruled:** the last step of a pull
  request's Detectors job waits for the full preflight's receipt, and on PR #2495 (steward Story 163.1) it waited 324 s:
  the full run (33 of 53 lanes, `--jobs 4`) started as the pull request opened and took 413 s, after a quick pre-push
  run and the push had taken 125 s. Every follow-up commit runs the full preflight again over every lane its diff from
  `origin/main` selects, because Story 117.17 reuses a green verdict only for the same tree. A simulation on 2026-12-04
  took 20 pairs of consecutive green full runs in one worktree and asked `preflight_ci.select_lanes` which lanes CI's
  own rules select for the diff between the two commits. Reusing every lane it leaves out saves at most 21% of the
  budgeted lane work (51,380 to 40,463; an upper bound, since lanes whose reads reach past the tree must still run): 84%
  for a one-path journal commit (53 lanes to 8), none for a story's follow-up commits inside one station. The pool is
  not the limit: on PR #2495's head, three green full runs on the same tree took 406 s and 407 s at the default 16 jobs
  and 410 s at `--jobs 4`, using 4.0k to 4.8k CPU-seconds at 61% to 73% of the 16 threads. Seven lanes hold 81% of what
  still runs, because CI's rules select them for almost any diff: `pyforge-herald-live-test`,
  `pyforge-steward-live-test`, `scripts-lib-test`, `pyforge-doctor-scripts-test`, `pyforge-marshal-live-test`,
  `pyforge-doctor-live-test` and `detectors-ci`. **Ruled** (operator, 2026-12-04): "Yes, mint chain"; a receipt may
  count lanes reused from an earlier green full run the commit descends from ("Yes, show reused count"); a reused
  verdict holds for the same local day ("Same local day"); test-level reuse inside the seven lanes is built only if a
  measuring spike projects at least half of the follow-up lane work saved ("50%"); and CAP-159's amendment is
  script-rendered into `SPEC.md` ("Approve the render"). **For steward:** this entry binds `CAP-159` (amended: a full
  run reuses a lane's verdict from the newest full run its commit descends from, when that run was green and CI's own
  rules do not select that lane for the diff since, and the receipt counts the reused lanes) and works with `CAP-175`
  (the spike measures under it; no text change until its verdict). It decomposes as three Stories under Epic 117: 117.49
  (lane reuse), 117.50 (the spike: record what each test of the seven lanes reads, replay the twenty pairs) and 117.51
  (test-level reuse, blocked on 117.50's verdict). **Constraints:** no workflow, trigger, path filter or lane moves;
  reuse never chains (a reused lane is never the proof of another reuse) and a later red withdraws a green; a lane
  reuses only against the same `origin/main` commit; `preflight-prove-rows`, a lane with no CI counterpart and a lane
  whose reads reach past the tree (git refs or history, the home directory, GitHub: the reason for Story 117.17's
  half-hour bound, which stands for a whole tree) always run; a selection CI's rules cannot evaluate reuses nothing;
  `PYFORGE_PREFLIGHT_REUSE=0` runs every lane; the receipt's new shape stays within GitHub's 140 characters, and the CI
  step accepts the earlier shape and the new one. 117.49 and 117.51 are flag-exempt as 117.17 is (`detector-or-gate`);
  117.50 is a spike. Owner `spec-pyforge-steward`.

## 2026-12-05 — Steward's two slowest test modules make what they share once

- **2026-12-05 (steward's two slowest test modules make what they share once) — Found and ruled:** the profile this
  station's entry of 2026-12-04 recommended, run alone on `52e5953e03` (2026-12-05, eight workers).
  `pyforge-steward-test` took 40 s of wall and 386 CPU-seconds; 62% of its summed test time is
  `tests/unit/test_preflight_prove_row.py`, whose 120 tests each build a git history and run pytest in a subprocess (the
  slowest 9.9 s). `pyforge-steward-live-test` took 64 s and 676 CPU-seconds; 28% of its summed test time is
  `tests/meta/test_station_tests_trigger_map.py`, where `real_derivation()`, cached per process, takes about 10 s and is
  computed again in each xdist worker that runs one of the module's tests, since the module has no xdist group. Inside a
  full preflight the two halves are 25% of the run's CPU (1,182 of 4,759 CPU-seconds on PR #2495's head). Herald's live
  half, 30%, is herald's entry of the same date. **Ruled** (operator, 2026-12-05: "Yes, mint them", on the profile's
  recommendation). **For steward:** this entry binds `CAP-175` (realized, no text change) and decomposes as one Story
  under Epic 117 (117.52): the trigger-map derivation is computed once per run, under a lock in a directory that lives
  one run, and read by every worker; the prove-row module's cost is first split between building git histories and the
  node subprocesses `prove_row.run_node` starts (59 of its builders are per-test `_Fix(...)` histories, so few may
  repeat), and the larger part is cut. **Constraints:** no assertion is removed or weakened; no test is skipped or
  re-marked; a test that writes into its history still gets its own copy; the coverage reports and floors are the same.
  No flag (a chore). Owner `spec-pyforge-steward`.

## 2026-12-05 — The FILE flag provider is ready when it is set, with no polling wait

- **2026-12-05 (the FILE flag provider is ready when it is set, with no polling wait) — Found and ruled:** a profile
  of `platform-ci-local-test` alone on `3cc9e99816` (2026-12-05, sixteen threads) took 144 s of wall and 299
  CPU-seconds; its full-suite step took 92 s at `-n 4`, the worker count Platform CI's test job uses. More workers
  barely shorten it (75 s at `-n 8`, 74 s at `-n 16`) and add about 46 CPU-seconds each.
  `src/platform/tests/test_openfeature_file_flags.py` alone, without xdist, took 70 s of wall and 21 CPU-seconds: it
  calls `django_pyforge.flags.configure_file_provider` 1,356 times, and each call registers a new flagd FILE provider
  with `api.set_provider`, then sleeps in `wait_until_ready`'s 50 ms polling loop until the provider reads READY
  (twenty calls in a row took 1.00 s). Registering through the SDK's synchronous `api.set_provider_and_wait` took
  0.019 s for twenty calls, with the provider READY and serving the same values. The module's six shipped-tree tests
  take 9.0 to 9.5 s each in the `-n 4` suite. **Ruled** (operator, 2026-12-05: "mint stories for the flagd provider
  fix"). **For steward:** this entry binds `CAP-175` (realized, no text change) and decomposes as one Story under Epic
  117 (117.53): `configure_file_provider` registers its provider with `api.set_provider_and_wait`, so it returns with
  the provider READY and never sleeps, and still raises `RuntimeError` for a file the provider cannot load. A first
  design that kept an unchanged provider between calls was dropped at review: the wait, not the build, is the cost, and
  a cache would have had to prove that the file had not changed under it. **Constraints:** callers see the same values
  and environment variables; `wait_until_ready` stays; no assertion is removed or weakened; no test is skipped or
  re-marked. No flag (a chore). Owner `spec-pyforge-steward`; the code is governed by `spec-pyforge-unifying-strategy`.

## 2026-12-05 — Every pytest preflight lane is measured for test-level reuse

- **2026-12-05 (every pytest preflight lane is measured for test-level reuse) — Found and ruled:** Story 117.49 (lane
  reuse) stopped at its measurement (PR #2505, merge `727fabc34a`). Its replay reused 2.6% of the budgeted lane work. A
  full run has 53 lanes, and 117.49's dispatched run (commit `b551dbaf3b`, not landed) would always run 34 of them: 33
  whose tests read `origin/main`, the branch's diff or the home directory, and `preflight-prove-rows`, which has no CI
  counterpart. Counted by the rows of `docs/governance/preflight-budgets.toml`, the 32 of those 34 that have a row hold
  4,620 of the 4,993 budgeted across the 51 lanes with a row (92.5%). A follow-up commit therefore still runs every lane
  CI's rules select. Story 117.50 was scoped to seven lanes on the 2026-12-04 estimate that they held 81% of what lane
  reuse would leave. 117.49's measurement superseded that estimate: the seven hold 1,994 of the 4,993 (40%). The
  heaviest lane, `test-ci@cfe` (986), and the third, `pyforge-marshal-test` (566), are not among them. Even perfect
  reuse inside the seven could save at most about 40%, under the 50% bar. The entry of 2026-12-04 names its twenty
  replay pairs by worktree, not by commit, and those worktrees' journals are gone, so the pairs cannot be replayed.
  **Ruled** (operator, 2026-12-05: "Amend, then dispatch"): Story 117.50 measures test-level reuse in every pytest lane
  `list_preflight_lanes` lists, and in `detectors-ci` per detector. It weighs each lane by the CPU seconds it uses in an
  unrecorded run, replays twenty pairs named by commit from main's merge history, and judges the saving against the
  follow-up commit's whole lane work with no lane reuse under it. The 50% bar of 2026-12-04 stands. **For steward:**
  this entry works with `CAP-175` (the spike measures under it; no text change until its verdict) and amends Stories
  117.50 (scope, weights, pairs, baseline; its ledger key keeps its minted slug) and 117.51 (its premise and lane set
  follow 117.50's verdict). An independent review of the first amendment found that the recorder could not see modules
  imported at collection, so a diff to one would never rerun the tests that use it. The amended spec counts reads
  outside a test's window for every test of the lane, records paths a test checks without opening them, and counts
  process starts, any network connection, other reads past the tree and unmeasured lanes as rerun. **Constraints:** no
  workflow, trigger, path filter, lane or budget moves; nothing but the story spec is committed by the spike. Owner
  `spec-pyforge-steward`.

## 2026-12-05 — The preflight budget rows match the lanes a full run runs

- **2026-12-05 (the preflight budget rows match the lanes a full run runs) — Found:** steward Story 117.49's ceiling
  check weighed each of a full run's 53 lanes (`preflight.list_preflight_lanes` over `pixi.toml`, invoked from
  `pyforge-guild`) by its row in `docs/governance/preflight-budgets.toml`, and five keys did not match. Two rows name no
  lane: `test-ci@local-recipes` (986 s), the CFE net's lane until Story 117.8 took it off the pull-request path
  (2026-10-27), kept since with its old value, and `lint-types@pyforge-guild` (87 s), an aggregate whose tasks run as
  lanes of their own. Three lanes have no row in either table: `test-ci@cfe`, which Story 117.48 brought back on
  2026-12-04 in the environment Story 159.2 made; `platform-ci-local-test@pyforge-guild`; and
  `preflight-prove-rows@pyforge-guild`. Nothing reports a mismatch: `preflight.budget_seed_seconds` and
  `budget_seed_work` key a row by its text, so a dead row is never read, and a lane with no row is ordered at the 30 s
  `UNKNOWN_LANE_SECONDS` in a fresh worktree (an xdist lane among them sized from those seconds), and judged by
  `preflight-budget` against the 240 s full-run default. A measured full run on `bd879d4d63` (every workflow that
  watches `pixi.toml` fired, 48 of 53 lanes, 435 s) gave the three lanes 103 s and 171 CPU-seconds (`test-ci@cfe`, on
  two xdist workers), 124 s and 270 CPU-seconds (`platform-ci-local-test`), and 1 s (`preflight-prove-rows`, with no
  fixed row to prove). **Asked** (the 2026-12-05 preflight-speed session, after Story 117.49's ceiling check: fix the
  lane keys that no longer match the lanes a full `pr-preflight` runs, with a test that fails by name). **For steward:**
  this entry binds `CAP-175` (realized, no text change) and decomposes as one Story under Epic 117 (117.54): the two
  dead rows go, the three lanes get rows in both tables from that run, and a live-tree meta-test fails, naming each key,
  when a row names no lane of a full run (a fast-core lane excepted) or a lane of a full run is missing from either
  table. **Constraints:** no other row's value moves; the budgets stay advisory and never move a verdict. No flag (a
  chore). Owner `spec-pyforge-steward`.

## 2026-12-05 — A pipeline into grep -q never decides a check under pipefail

- **2026-12-05 (a pipeline into grep -q never decides a check under pipefail) — Found:** a full `pr-preflight` on
  steward Story 117.54's branch went red on `scripts-lib-test`:
  `test_pre_push_hook_skips_stdin_tag_only_preserve_archive[preserve-and-archive]` read the `dispatch/*` skip for a push
  of two tags. `scripts/pre_push_preflight.sh` runs under `set -euo pipefail`, and two of its skip checks were `! printf
  '%s\n' $refs | grep -qvE ...`: the branch-delete check over the local shas and the `dispatch/*` check over the remote
  refs. `grep -q` exits at its first match; when `printf` is still writing, it takes SIGPIPE, the pipeline exits 141,
  and `!` reads that as "every ref matched". So a push of branches can be skipped as a delete or as a `dispatch/*` push:
  journaled, but with no preflight. With the test's two tag refs, 16 loops of 1,500 runs each under load fired the
  `dispatch/*` condition 10 times in 24,000 (0 of 3,000 idle); with 5,000 refs, more than twice a pipe's 64 KiB buffer,
  it fires on every run (20 of 20 through the new test). The same shape is in `scripts/platform-ci-local.sh`'s
  `_port_is_bound`, `ss -ltn | grep -q ":<port> "` under `set -uo pipefail`, where it reads a bound port as free.
  **Asked** (the operator, 2026-12-05, "Do this task here" on the follow-up card that names the race). **For steward:**
  this entry binds `CAP-154` (realized, no text change: a push whose preflight did not run is refused unless it is a
  journaled skip it qualifies for) and decomposes as one Story under Epic 66 (66.3): the two hook checks judge every
  word in a bash loop with no pipeline, `_port_is_bound` matches `ss`'s whole listing in bash, and tests with inputs
  longer than twice a pipe's buffer fail on the old scripts every run. **Constraints:** no skip rule, message or journal
  line moves; the single-line `printf '%s\n' "$1" | grep -q` helpers stay, since one write cannot outlast its reader. No
  flag (a chore). Owner `spec-pyforge-steward`.

## 2026-12-05 — The subprocesses the heaviest preflight lanes' tests start are profiled before a cut

- **2026-12-05 (the subprocesses the heaviest preflight lanes' tests start are profiled before a cut) — Found and
  ruled:** Stories 117.49 (lane reuse) and 117.50 (test-level reuse) both stopped at their measurement, so neither
  reuse lever reaches the 50% bar. 117.50's record (PR #2509, merge `7ab324e56a`) shows where a follow-up commit's
  lane CPU goes instead.
  - 68.9% of the measured lanes' recorded test time is in tests that start a process, connect, or read past the
    tree.
  - 23.6% of the follow-up lane work is outside any test: collection, worker start and environment activation.
  - The six lanes with the most follow-up work over 117.50's twenty pairs hold 29,527.0 of its 46,259.2
    CPU-seconds (63.8%). They are `pyforge-herald-live-test`, `pyforge-steward-live-test`,
    `pyforge-doctor-scripts-test`, `pyforge-doctor-live-test`, `pyforge-atlas-live-test` and `scripts-lib-test`.
  - No record says which subprocesses those tests start, or what each costs. Story 117.52 saw one case: the
    `pixi run ... python -m pytest` processes that `prove_row.run_node` starts used at least 43.5 of the prove-row
    module's 116 CPU-seconds.

  **Ruled** (operator, 2026-12-05: "mint the profiling spike"): measure the subprocesses the six lanes' tests start,
  by command and test, before any cut is minted. **For steward:** this entry works with `CAP-175` (the spike measures
  under it; no text change) and decomposes as one Story under Epic 117 (117.55, a spike). For each subprocess it
  records the command, its CPU with its reaped descendants, and the test that started it. It then ranks the spawner
  kinds by their share of the six lanes' CPU and of 117.50's follow-up lane work, keeping nested test runs out of
  every ceiling. **Constraints:** no tracked file changes but the story spec and marshal's own bookkeeping; no
  workflow, trigger, path filter, lane or budget moves; the report states each category's ceiling before any cut story
  is proposed. Owner `spec-pyforge-steward`.

## 2026-12-05 — The hook's receipt, push and tool tests run the hook in-process, as the rest of its tests do

- **2026-12-05 (the hook's receipt, push and tool tests run the hook in-process, as the rest of its tests do) — Found
  and ruled:** Story 117.55 profiled the subprocesses the tests of the six heaviest preflight lanes start, at
  `b5d5fb5a76` (2026-12-05).
  - In `pyforge-doctor-scripts-test`, 717 launches of `.claude/hooks/pre-shell.py` from 61 test ids in
    `tests/scripts/test_pre_shell_hook.py` used 53.1 of the recorded run's 140.1 CPU-seconds, about 74 ms each.
  - 708 of them come from `_hook_child`, which 38 test functions of Stories 157.3, 157.4, 158.1, 158.2 and 158.6
    reach. It runs each payload (Claude, Cursor shell, Cursor captured, MCP or Antigravity) in a real interpreter, and
    asserts first that the child left no traceback (ruling D49, "a crash is never proof"). The other 9 are the parity
    test, the failed-import test and one 158.1 test, which run a real interpreter on purpose.
  - The rest of the file already runs the hook in-process. Story 117.37's `_run` compiles the script once and
    executes it as a fresh `__main__`, at about 4 ms a call. `test_in_process_runs_match_the_real_process` holds the
    two paths to each other.
  - The hook's own `__main__` guard prints the traceback of any exception raised in `main()` to stderr, which `_run`
    captures, so the crash check holds in-process for those. An exception raised while the module loads escapes
    `_run` as the test's own error, which still fails the node.
  - Removing that cost entirely projects at most 3.0% of the follow-up lane work Story 117.50 measured over twenty
    pairs.

  **Ruled** (operator, 2026-12-05: "Yes, mint both", on 117.55's recommendation to cut the `node` and `python`
  candidates). **For steward:** this entry works with `CAP-175` (realized, no text change) and decomposes as one Story
  under Epic 117 (117.56). `_hook_child` runs the hook through `_run` under a 15-second watchdog, keeping its crash
  check. The parity test gains a denied command for each roster rule those tests judge, one allowed command and each
  payload shape, run both ways. **Constraints:**
  every assertion stays as it is; no test is skipped or re-marked; D49's crash check still fails a node whose hook
  raised; the hook itself does not change. No flag (a chore). Owner `spec-pyforge-steward`.
