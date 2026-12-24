---
doc_type: deferred-work-ledger
project: pyforge-doctor
date: 2026-07-29
status: promoted-verbatim
---

# pyforge-doctor — deferred-work ledger (TRACKED)

**Promoted verbatim from Tier-3 on 2026-07-29 to make it durable.**

`implementation-artifacts/deferred-work.md` is **gitignored**: it does not survive a
clone or a bmad-loop worktree teardown, and this repo has already lost data that way
(pyforge-atlas's live ledger is still truncated to 11 of 64 entries, collateral of the
2026-07-19 copy failure). Until today this project had **no tracked ledger at all**, so
its entire deferred-work record — 6 KB — existed only in
scratch space. Found by `scripts/deferred_work_check.py`.

**This is a COPY, not a curation.** Bodies are unedited; nothing has been given a
resolution, re-severitied, or reconciled against what has since shipped. Treat entry
*status* fields as of their authoring date, not as current. The one intentional edit is
id renaming, below.

Durability first; curation is owned follow-up work.

---

# Deferred Work

## DW-1-1-1 — The loop's exact `[verify]` command (`pixi run -e pyforge-doctor pyforge-doctor-test`, unfrozen)…

- source_spec: `_bmad-output/implementation-artifacts/spec-1-1-package-scaffold-frozen-finding-doctorreport-contract-exit-code-module.md`
  summary: The loop's exact `[verify]` command (`pixi run -e pyforge-doctor pyforge-doctor-test`, unfrozen) fails environmentally in every bmad-loop worktree — pixi-build-python 0.8.3 panics (`tools.rs:461` byte-index out-of-bounds) when the build `workDirectory` exceeds ~250 chars (this run's worktree root is 204 chars, over the threshold once nested build-metadata paths are appended). This is the same failure signature already recorded for `pyforge-warden`'s Story 1.1 (`_bmad-output/projects/pyforge-warden/implementation-artifacts/deferred-work.md`), with one added wrinkle: `pyforge-doctor` is a brand-new environment with zero existing `pixi.lock` entries, so `pixi run --frozen -e pyforge-doctor …` (the fix that worked for warden, which already had a solved lock) cannot bootstrap it either — `--frozen` refuses to add missing entries. The environment needs one successful *unfrozen* solve from a short-path checkout (e.g. the main `local-recipes` checkout, not a `.bmad-loop/runs/**/worktrees/**` path) to populate `pixi.lock` with `pyforge-doctor`'s entries; once committed, `--frozen` will work in future worktrees the same way it does for `pyforge-warden`/`pyforge-atlas` today. Recommend: (1) run `pixi install -e pyforge-doctor` (or any `pixi run -e pyforge-doctor …`) once from the main checkout to solve + commit the lock, then (2) switch `.bmad-loop/policy.toml` `[verify]` to `pixi run --frozen -e pyforge-doctor pyforge-doctor-test`.
  evidence: Reproduced on the untouched sibling `pyforge-warden` environment in this same worktree (`pixi run -e pyforge-warden pyforge-warden-test` → identical "the build backend (pixi-build-python) exited prematurely" panic), proving the failure is pre-existing/environmental, not caused by this story's changes — confirmed via `git status`/`git diff --stat` showing only `pixi.toml` (39 lines, no `pixi.lock` churn) and the new untracked `src/shared/packages/pyforge-doctor/` package. Story verification instead used three independent substitutes, all passing: `PYTHONPATH=src python3 -m pytest tests -q` → 35/35 passed; `python -m build --no-isolation --wheel` → clean wheel containing `data/report-schema.json`, empty `__init__.py`, and an `entry_points.txt` with `doctor = pyforge.doctor.__main__:main`; installing that wheel into a fresh venv and running the real console script (`doctor --version`/`--help`/no-args all exit 0 with correct output, `doctor --bogus` exits 2, no tracebacks).

  status: done 2026-07-30

  verified: 2026-07-30 — ALREADY RESOLVED — both halves of this entry's own two-step prescription have since landed. (1) The lock is bootstrapped: `pixi.lock:8279` carries a `pyforge-doctor:` environment block and three `conda_source: pyforge-doctor[…] @ src/shared/packages/pyforge-doctor` entries (`:8330`, `:8371`, `:8413`), so `--frozen` no longer has missing entries to refuse. (2) The verify command is frozen: `planning-artifacts/marshal-policy.toml:35` declares `"pixi run --frozen -e pyforge-doctor pyforge-doctor-test"`, and the live loop home's `policy.toml:32` carries the identical command. Resolved as a side effect of the Story 1.10 policy-rendering work (PR #139) plus the lock solve, which is why nobody marked it — the same pattern as warden's DW-1-1-1.

  verified: 2026-09-02 — done — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/3 present (absent: _bmad-output/implementation-artifacts/spec-1-1-package-scaffold-frozen-finding-doctorreport-contract-exit-code-module.md, _bmad-output/projects/pyforge-warden/implementation-artifacts/deferred-work.md); ledger status mapped to done; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-1-1-2 — The team's own auto-memory (`project_bmad_loop_worktree_path_length_limit.md`, updated 2026-07-2…

- source_spec: `_bmad-output/implementation-artifacts/spec-1-1-package-scaffold-frozen-finding-doctorreport-contract-exit-code-module.md`
  summary: The team's own auto-memory (`project_bmad_loop_worktree_path_length_limit.md`, updated 2026-07-25 by a concurrent pyforge-herald session) confirms bmad-loop's orchestrator classifies the above pixi-build-python panic as a *code* failure (not `env_fault`, since its return code isn't 126/127) and, with `scm.rollback_on_failure = true`, resets the story branch to `baseline_commit` — discarding a finished, reviewed, green story. This worktree's root path is 239 bytes, well over the ~173-byte panic threshold, so this story's own post-session `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` re-check is expected to hit the identical panic and may trigger the same rollback a third time (attempts 1 and 2 of this exact story were already lost this way — see the Spec Change Log above). Recommend fixing `bmad_loop.verify.ENV_FAULT_RCS`/`verify_commands_outcome` (or the panic's root cause upstream in pixi-build-backends) so this whole panic signature is treated as `env_fault` rather than a per-story code failure.
  evidence: This story's own two prior attempts are direct evidence (dev pass 1 fully implemented + verified 35/35, per the note above, yet the worktree was clean-at-baseline with `sprint-status.yaml` still `backlog` when attempt 3 started — no commit, no `final_revision`, nothing to recover). Cross-confirmed independently by pyforge-herald story 1.2 hitting the same panic class the same day (per the cited memory). If this session's commit is likewise rolled back, recovery is cheap and already on record: `git merge --ff-only <final_revision>` (this commit's parent is the baseline) — see this spec's frontmatter `final_revision` once step 4 commits.

  status: resolved
  severity: medium
  resolution: 2026-10-01 — Mitigated. All 8 loop homes now live at ~/.bmad-loops/pyforge-<station>/ (ls ~/.bmad-loops), keeping story-worktree paths under the ~173-byte pixi-build-backend panic threshold (auto-memory project_bmad_loop_worktree_path_length_limit.md: 'MITIGATED fleet-wide 2026-07-26'). The loop-home policies use isolation = "worktree" (policy.toml:113), and bmad-loop 0.12 records recovery/preserve refs before any reset (recovery_flow.py:703-791, 1181). Story 1.1 itself landed long ago.
  verified: 2026-10-01 — RESOLVED — evidence in resolution. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-07-30 — CONFIRMED STILL OPEN, and now locatable to the line. bmad-loop has moved 0.8.1 → **0.9.0** since this entry was written, and the classification is unchanged: `bmad_loop/verify.py:1474` still reads `ENV_FAULT_RCS = frozenset({126, 127})`, and `:1508` still gates solely on `if result.returncode in ENV_FAULT_RCS`. The pixi-build-python panic returns neither, so it is still scored a *code* failure and still triggers the rollback. Worth recording as intent rather than oversight: the comment at `:1469-1471` deliberately scopes the set to the sh-launcher convention (126 = found-but-not-executable, 127 = not-found), so widening it is a design change upstream, not a bug fix. Note the TRIGGER is now largely mitigated while the CLASSIFICATION is not — the fleet's homes moved to `~/.bmad-loops/` (worst-case story worktree 157–159 chars, under the ~173 panic threshold), so the panic rarely fires; any future long-path home would still lose a finished story.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-1-1-package-scaffold-frozen-finding-doctorreport-contract-exit-code-module.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-1-1-3 — Three uncoordinated version constraints exist for the same `hatchling` build backend across the…

- source_spec: `_bmad-output/implementation-artifacts/spec-1-1-package-scaffold-frozen-finding-doctorreport-contract-exit-code-module.md`
  summary: Three uncoordinated version constraints exist for the same `hatchling` build backend across the whole `pyforge-*` package family (unconstrained in each package's `pyproject.toml [build-system] requires`, `>=1.31.0` in the root `pixi.toml`'s `[feature.pyforge-<pkg>.dependencies]`, and `"*"` in each package's own `pixi.toml [package.host-dependencies]`) — nothing ties these together, so the conda build and the wheel/sdist build can silently resolve to different hatchling versions.
  evidence: Pre-existing in `pyforge-warden`'s own three files (identical shape), faithfully mirrored — not introduced by this story. Cross-cutting across `pyforge-warden`/`pyforge-atlas`/`pyforge-doctor`; a fix belongs in a shared follow-up touching all three, not a one-off deviation in this story's scaffold (which is explicitly mandated to mirror warden's shape exactly).

  status: resolved
  severity: low
  verified: 2026-10-01 — STANDS — Every pyforge-*/pyproject.toml:3 has `requires = ["hatchling"]` (unpinned). Every package pixi.toml has `hatchling = "*"` (e.g. pyforge-doctor/pixi.toml:25). The root pixi.toml pins `hatchling = ">=1.32.4"` (:524, :575, :686, :793, :2041). Nothing ties the three together. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-07-30 — CONFIRMED STILL OPEN, and WIDER than recorded — the entry described three packages (warden/atlas/doctor); the family is now **eight**. All three uncoordinated constraints are intact and measured: (a) unconstrained in every package's `pyproject.toml:3` — `requires = ["hatchling"]` in all 8 of atlas, doctor, herald, marshal, mason, scribe, steward, warden; (b) `hatchling = ">=1.31.0"` at 6 sites in the root `pixi.toml` (`:135`, `:164`, `:199`, `:267`, `:878`, `:1323`); (c) `hatchling = "*"` in all 8 packages' own `pixi.toml` `[package.host-dependencies]` (atlas `:23`, steward `:21`, warden `:24`, doctor `:25`, mason `:23`, herald `:25`, marshal `:26`, scribe `:25`). Nothing ties the three together, so the conda build and the wheel/sdist build can still resolve different hatchling versions.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-1-1-package-scaffold-frozen-finding-doctorreport-contract-exit-code-module.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  resolution: 2026-10-04 — story 41.4 — Doctor's three hatchling constraints agree at `>=1.32.4`: `pyproject.toml [build-system] requires`, the package `pixi.toml` host dependency, and the root `pixi.toml` `[feature.pyforge-doctor.dependencies]` (already `>=1.32.4`, unchanged, so `environment.yaml` needs no regeneration; `pixi lock --check` exit 0). The other stations' copies are their own rows' scope.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/pyproject.toml:3` and `src/shared/packages/pyforge-doctor/pixi.toml:25`; pinned by `src/shared/packages/pyforge-doctor/tests/meta/test_hatchling_floor_agrees.py:36` and `src/shared/packages/pyforge-doctor/tests/meta/test_hatchling_floor_agrees.py:43`.

## DW-1-1-4 — The AD-2 sole-ownership meta-test's AST exit-literal detector (mirroring `pyforge-warden/tests/m…

- source_spec: `_bmad-output/implementation-artifacts/spec-1-1-package-scaffold-frozen-finding-doctorreport-contract-exit-code-module.md`
  summary: The AD-2 sole-ownership meta-test's AST exit-literal detector (mirroring `pyforge-warden/tests/meta/test_verdict_sole_ownership.py`'s technique) only matches `ast.Call` nodes, so a bare `raise SystemExit` (or `raise SystemExit(2)` is caught, but a bare `raise SystemExit` with no parens/args is an `ast.Raise` wrapping a plain `Name`, never a `Call`) would evade the guard.
  evidence: Confirmed by direct inspection of the detector's `_is_exit_callable`/`_exit_literal_violations` logic (both here and in the exemplar `pyforge-warden` file it mirrors) — this is an inherited limitation of the exemplar technique itself, not something introduced by this story's implementation; the exemplar's own docstring already states "this is a best-effort STATIC check," so fixing it is a shared cross-package hardening task, not this story's problem.
  status: resolved
  severity: low
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/tests/meta/test_verdict_sole_ownership.py:141-162 — _exit_literal_violations inspects only ast.Call nodes and only their literal arguments. GUARDED_EXIT_LITERALS (:56) is {0, 2, 130}, so a bare `raise SystemExit`, an argless `raise SystemExit()` or an argless `sys.exit()` (all implicit exit 0) evade it. The warden exemplar (pyforge-warden/tests/meta/test_verdict_sole_ownership.py:46) guards {1, 2, 130}, where the argless form is less relevant. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-07-30 — CONFIRMED STILL OPEN — and the entry's parenthetical is exactly right, proven by execution rather than reading. `tests/meta/test_verdict_sole_ownership.py:151` still opens with `if not isinstance(node, ast.Call)`, so any non-`Call` node never reaches `_is_exit_callable`. Ran the detector directly against four synthetic sources: `raise SystemExit(2)` → `[2]` (caught), `sys.exit(2)` → `[3]` (caught), `e = SystemExit(2); raise e` → `[2]` (caught), and bare `raise SystemExit` → **`[]` — evades**. This is not a harmless gap: a bare `raise SystemExit` exits with code 0, and `GUARDED_EXIT_LITERALS` is `frozenset({0, 2, 130})`, so it slips a genuinely guarded literal past the gate. Still an inherited exemplar limitation shared with warden, whose copy carries the identical `ast.Call` gate at `pyforge-warden/tests/meta/test_verdict_sole_ownership.py:154` — so a fix belongs in both.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/implementation-artifacts/spec-1-1-package-scaffold-frozen-finding-doctorreport-contract-exit-code-module.md, tests/meta/test_verdict_sole_ownership.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  resolution: 2026-10-04 — story 41.4 — The sole-ownership exit detector also flags a bare `raise SystemExit` / `raise x.SystemExit` (an `ast.Raise` with no Call) and an argless exit call (`sys.exit()`, `SystemExit()`), all implicit exit 0, a guarded literal. Warden's copy of the detector is warden's own scope.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/tests/meta/test_verdict_sole_ownership.py:155` (Raise) and `src/shared/packages/pyforge-doctor/tests/meta/test_verdict_sole_ownership.py:161` (argless); pinned by `src/shared/packages/pyforge-doctor/tests/meta/test_verdict_sole_ownership.py:258` (`test_exit_detector_sees_argless_and_bare_system_exit`).

### DW-FU-6-4: Follow-up review still recommended for 6-4-the-ledger-verdicts-come-home after the damping cap was spent

- source_spec: `spec-6-4-the-ledger-verdicts-come-home.md`
  origin: review-budget-followup
  summary: Follow-up review still recommended for 6-4-the-ledger-verdicts-come-home after the damping cap was spent
  evidence: The follow-up-review damping cap (limits.max_followup_reviews = 2) was spent with the story finalized (status: done, verify green) while the review pass still recommended an independent follow-up. The work was committed by bmad-loop run 20260808-210255-c88b; this entry preserves the lingering recommendation for a deliberate later review.
  promoted: 2026-08-09 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (id `DW-1` there) under the ledger's `DW-FU-<story>` convention, so the next damped story cannot collide with a generic `DW-1`. This promotion is the manual act Marshal FR-175 / Story 4.13 exists to make an obligation of the story itself.
  severity: low
  status: closed
  resolution: Operator ruling 2026-10-03 (deferral burn-down Phase 3): close -- Story 6.4 landed in a bmad-loop run, and Story 66.2's Spec rules that every loop-era follow-up recommendation is closed because the loop's own follow-up budget governed it. Nothing will ever run this one: the 73.2 drain schedules only open DW-FRR rows. A review of the 2026-08-08 diff would now look at code that has changed a lot since, after the story already went through three or more review passes.
  verified: 2026-10-03 — Doctor ledger on main has no DW-FRR-6-4. The 66.2 backfill skipped 6.4 because DW-FU-6-4 already counts as its carrier (origin: review-budget-followup, ledger :84-92; marshal core/deferred_work.py:414-432 parse_followup_review_carried_source_specs). spec-66-2 :24 and :64-66 say a loop-era landing gets a closed row ('the loop's own follow-up budget governed the recommendation'), and the backfill minted closed rows for other loop-era doctor stories (DW-FRR-1-4, 8-1..8-5, 20-3, 20-4). spec-6-6 :248-249 records that 6.4 needed three-plus review passes. sources/ledger.py has had 21 commits on origin/main since 2026-08-11. Closing the row does not red test_followup_review_carried.py: its carrier check never reads status (tests/meta/test_followup_review_carried.py:36-41; deferred_work.py:420-432).
  verified: 2026-10-01 — NEEDS-DECISION — No location/evidence in the ledger entry beyond the damping-cap bookkeeping note; no code claim to verify. (2026-09-30 deferral burn-down triage)
  decision: Is it worth spending a dedicated follow-up review pass on spec-6-4 now, long after the story shipped, or should this debt marker be closed as accepted risk?

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-5: Follow-up review still recommended for 6-5-the-board-verdicts-come-home after the damping cap was spent

- source_spec: `spec-6-5-the-board-verdicts-come-home.md`
  origin: review-budget-followup
  summary: Follow-up review still recommended for 6-5-the-board-verdicts-come-home after the damping cap was spent
  evidence: The follow-up-review damping cap (limits.max_followup_reviews = 2) was spent with the story finalized (status: done, verify green) while the review pass still recommended an independent follow-up. The work was committed by bmad-loop run 20260808-210255-c88b; this entry preserves the lingering recommendation for a deliberate later review.
  promoted: 2026-08-09 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (id `DW-2` there) under the ledger's `DW-FU-<story>` convention, so the next damped story cannot collide with a generic `DW-2`. This promotion is the manual act Marshal FR-175 / Story 4.13 exists to make an obligation of the story itself.
  severity: low
  status: closed
  resolution: Operator ruling 2026-10-03 (deferral burn-down Phase 3): close -- Same case as 6.4: a bmad-loop landing whose follow-up budget was spent, which Story 66.2 rules closed for every loop-era story, and no drain will ever schedule it. The story already went through four adversarial review passes. The code it touched (sources/board.py) has been reworked by dozens of later, separately reviewed stories.
  verified: 2026-10-03 — Doctor ledger has no DW-FRR-6-5. DW-FU-6-5 (_bmad-output/projects/pyforge-doctor/planning-artifacts/deferred-work-ledger.md:100-108, origin: review-budget-followup) is the carrier that made 66.2 skip it. spec-6-5-the-board-verdicts-come-home.md:257 records a fourth adversarial review pass, and frontmatter :5/:7 reads done plus flagged. sources/board.py has had 37 commits on origin/main since 2026-08-11. The rule is in spec-66-2 :24/:65. Closing keeps the meta test green because the carrier check ignores status.
  verified: 2026-10-01 — NEEDS-DECISION — No location/evidence in the ledger entry beyond the damping-cap bookkeeping note; no code claim to verify. (2026-09-30 deferral burn-down triage)
  decision: Is it worth spending a dedicated follow-up review pass on spec-6-5 now, long after the story shipped, or should this debt marker be closed as accepted risk?

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-6: Follow-up review still recommended for 6-6-the-chain-verdicts-come-home after the damping cap was spent

- source_spec: `spec-6-6-the-chain-verdicts-come-home.md`
  origin: review-budget-followup
  summary: Follow-up review still recommended for 6-6-the-chain-verdicts-come-home after the damping cap was spent
  evidence: The follow-up-review damping cap (limits.max_followup_reviews = 2) was spent with the story finalized (status: done, verify green) while the review pass still recommended an independent follow-up. The work was committed by bmad-loop run 20260808-210255-c88b; this entry preserves the lingering recommendation for a deliberate later review.
  promoted: 2026-08-09 — promoted from Tier-3 (id `DW-3` there) under the ledger's
    `DW-FU-<story>` convention, at the wind-down landing of this run. Marshal FR-175 /
    Story 4.13 exists to make this promotion an obligation of the story rather than
    archaeology someone performs later.
  severity: low
  status: closed
  resolution: Operator ruling 2026-10-03 (deferral burn-down Phase 3): close -- This is a loop-era landing that Story 66.2's rule closes, and nothing will schedule it. The story already had four full review passes (the first plus three follow-ups) that patched 33 findings. sources/chain.py has had about 50 commits since, so a review of the August diff no longer reviews live code.
  verified: 2026-10-03 — Doctor ledger has no DW-FRR-6-6. DW-FU-6-6 (_bmad-output/projects/pyforge-doctor/planning-artifacts/deferred-work-ledger.md:116-127, origin: review-budget-followup) is the carrier. In spec-6-6-the-chain-verdicts-come-home.md the Review Triage Log :147-236 shows four passes on 2026-08-09 with 5+8+7+13 patches, and the Auto Run Result :264 says 'follow-up review pass 3'. sources/chain.py has had 50 commits on origin/main since 2026-08-11. The loop-era rule is in spec-66-2 :24/:65.
  verified: 2026-10-01 — NEEDS-DECISION — No location/evidence in the ledger entry beyond the damping-cap bookkeeping note; no code claim to verify. (2026-09-30 deferral burn-down triage)
  decision: Is it worth spending a dedicated follow-up review pass on spec-6-6 now, long after the story shipped, or should this debt marker be closed as accepted risk?

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-8: Follow-up review still recommended for 6-8-bmad_drift-comes-home-without-breaking-the-board after the damping cap was spent

- source_spec: `spec-6-8-bmad-drift-comes-home-without-breaking-the-board.md`
  origin: review-budget-followup
  summary: Follow-up review still recommended for 6-8-bmad_drift-comes-home-without-breaking-the-board after the damping cap was spent
  evidence: The follow-up-review damping cap (limits.max_followup_reviews = 2) was spent with the
    story finalized (status: done, verify green) while the review pass still recommended an
    independent follow-up. The work was committed by bmad-loop run 20260809-195207-7471; this
    entry preserves the lingering recommendation for a deliberate later review.
  context: this story ran to every ceiling at once — dev attempt 2/2, review cycle 3/3,
    follow-ups 2/2 — and cleared its LAST review rather than escalating. It is also the
    largest single deliverable in Epic 6 (`sources/factory.py`, 1,197 lines, porting
    `scripts/bmad_drift_check.py`'s judgements), which is why an independent follow-up is
    worth more here than on a routine story.
  promoted: 2026-08-09 — promoted from Tier-3 `implementation-artifacts/deferred-work.md`
    (id `DW-4` there) under the ledger's `DW-FU-<story>` convention, so the next damped story
    cannot collide with a generic `DW-4`. Same act as DW-FU-6-5 / DW-FU-6-6; Marshal FR-175 /
    Story 4.13 exists to make this promotion an obligation of the story rather than
    archaeology someone performs later.
  severity: low
  status: closed
  resolution: Operator ruling 2026-10-03 (deferral burn-down Phase 3): close -- Story 66.2's rule closes this loop-era landing too, and no drain will schedule it. The tracked spec now records 'Follow-up review recommendation: false' and has no flag in its frontmatter, so this row is the only place the recommendation survives. sources/factory.py has since grown from 1,197 to 1,599 lines over 21 separately reviewed commits, so reviewing the 2026-08-09 diff is obsolete; a fresh review of factory.py would need a named defect, and none is cited.
  verified: 2026-10-03 — _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-6-8-bmad_drift-comes-home-without-breaking-the-board.md:1-13 has no followup_review_recommended key. Doctor ledger has no DW-FRR-6-8. spec-6-8-bmad_drift-comes-home-without-breaking-the-board.md frontmatter :1-13 has no followup_review_recommended key, and its reconstructed Auto Run Result (:130-135, 2026-09-20) reads 'Follow-up review recommendation: false', so the 66.2 meta test does not cover it. The row's source_spec spells the file with a hyphen (`bmad-drift`), but the real file uses an underscore (`bmad_drift`). sources/factory.py is 1,599 lines today with 21 commits on origin/main since 2026-08-11. The loop-era rule is in spec-66-2 :24/:65.
  verified: 2026-10-01 — NEEDS-DECISION — No location/evidence beyond the damping-cap bookkeeping note (evidence text is truncated in the ledger itself, cut off mid-sentence at 'the'); no code claim to verify. (2026-09-30 deferral burn-down triage)
  decision: Is it worth spending a dedicated follow-up review pass on spec-6-8 now, long after the story shipped, or should this debt marker be closed as accepted risk?

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 1/1 present; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-7-1: The Review Triage Log's `addressed_findings` never itemizes `defer` entries by the id they were just minted
- source_spec: `_bmad-output/implementation-artifacts/spec-7-1-the-emitter-mints-identity-at-defer-time.md`
  summary: The Review Triage Log's `addressed_findings` never itemizes `defer` entries by the id they were just minted, unlike `patch`/`bad_spec`, so a review pass and the DW id(s) it produced aren't linked anywhere in the spec file itself.
  evidence: Found by review pass 1 (Blind Hunter, independent adversarial pass on this story's own diff). Confirmed by inspection of `step-04-review.md`'s Classify section (step 4): the triage-log template records only `intent_gap`/`bad_spec`/`patch`/`defer`/`reject` counts plus a free-text `addressed_findings` list, and only the `patch`/`bad_spec` triage branches (step 5) actually instruct listing specifics under `addressed_findings` — the `defer` branch never did, before or after this story's edit. Pre-existing (not introduced by this story's change to the `defer` bullet itself), but now more valuable to close since `defer` entries carry real, citable ids going forward. Deferred rather than patched in this pass: fixing it means extending the Classify section's shared triage-log format and step 5's `defer` branch — a change to a different part of the file than this story's own scoped edit — and deserves its own focused pass.
  severity: medium
  status: closed
  resolution: 2026-10-01 — obsolete: .claude/skills/bmad-build-auto/step-04-review.md (BMAD 6.12, re-applied 0ee58ca58c 2026-09-06) has no `addressed_findings` list and no defer-time id minting. The triage log records one row per finding with its verdict and route (:62-67), and a defer goes only to the spec's frontmatter `deferred:` list (:84-95). Ids are now minted later, at intake, by scripts/deferred_work_intake.py via chain.mint_id_for_entry, and each ledger entry carries `source_spec` plus an `origin: spec-deferred <fingerprint>` linking it back to the review.
  verified: 2026-10-01 — OBSOLETE — evidence in resolution. (2026-09-30 deferral burn-down triage)
  promoted: 2026-08-11 (landing pass for doctor 7-1)

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-7-1-the-emitter-mints-identity-at-defer-time.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-7-1-2: The `DW-FU-{story}` shape this story mints for non-mason stations already has an established, different meaning
- source_spec: `_bmad-output/implementation-artifacts/spec-7-1-the-emitter-mints-identity-at-defer-time.md`
  summary: The `DW-FU-{story}` id shape this story mints for every non-mason station's generic `defer` findings is the exact same shape the pre-existing "follow-up review still recommended" promotion mechanism already uses exclusively, under a different field schema (`origin`/`severity`/`reason`/`status` there vs. `source_spec`/`summary`/`evidence` here) — collision-safe by suffix, but no longer distinguishable by id prefix alone.
  evidence: Found by review pass 1 (Blind Hunter). Confirmed by inspection of all four `### DW-FU-*` entries currently in `_bmad-output/planning-artifacts/deferred-work-ledger.md` (`DW-FU-6-4`, `DW-FU-6-5`, `DW-FU-6-6`, `DW-FU-6-8`) — every one carries `summary: Follow-up review still recommended for ...` and a `promoted:` annotation; none is a generic defer. This story's own convention (`DW-FU-{story}` for doctor/atlas/marshal/warden) is taken literally from the epic/SPEC text (`_bmad-output/planning-artifacts/specs/spec-deferred-work-visibility/SPEC.md`'s Constraints section), which does not address this overlap. Not patched in this pass: the epic's convention is explicit and was operator-confirmed the same day as this story, so resolving the overlap (e.g. giving generic defers a distinct discriminator) is a deliberate planning-level decision above this story's remit, not something an unattended pass should silently override.
  severity: medium
  status: resolved
  resolution: 2026-10-01 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:3187-3243 — mint_id_for_entry now mints `DW-{station}-{story}[-n]` for every station ('both are pre-ruling shapes and are never minted again'). Landed as steward Story 59.5 (merge bd984d9101, 2026-09-25; spec-59-5-one-mint-time-slugify-and-two-dw-families, `done`). New intake ids therefore never use the `DW-FU-` prefix, which now belongs only to marshal's follow-up promoter (pyforge-marshal core/deferred_work.py:197-201).
  verified: 2026-10-01 — RESOLVED — evidence in resolution. (2026-09-30 deferral burn-down triage)
  promoted: 2026-08-11 (landing pass for doctor 7-1)

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/3 present (absent: _bmad-output/implementation-artifacts/spec-7-1-the-emitter-mints-identity-at-defer-time.md, _bmad-output/planning-artifacts/deferred-work-ledger.md, _bmad-output/planning-artifacts/specs/spec-deferred-work-visibility/SPEC.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-7-1-3: `bmad-loop-sweep`'s canonical deferred-work format mandates a different id scheme and a dedupe check for the very file this emitter now mints station-convention ids into
- source_spec: `_bmad-output/implementation-artifacts/spec-7-1-the-emitter-mints-identity-at-defer-time.md`
  summary: `.claude/skills/bmad-loop-sweep/deferred-work-format.md` declares itself the "Canonical entry format for `{implementation_artifacts}/deferred-work.md`" and mandates two rules the `step-04-review.md` defer bullet now contradicts: ids "numbered sequentially (`DW-1`, `DW-2`, …) by scanning the file for the highest existing number", and a mandatory "Before appending: dedupe check" that adds a `seen-again:` line to an existing entry rather than appending a duplicate. The defer bullet mints `DW-FU-<story>` / `DW-<story>-<n>` instead, and explicitly instructs the opposite on dedup ("Do not modify existing entries or look for duplicate content"). The two mechanisms need reconciling at planning level.
  evidence: Found by review pass 2 (Blind Hunter, independent adversarial pass). Confirmed by direct inspection of `deferred-work-format.md` lines 1-35: it names this exact file, explicitly covers "the inner dev path the bmad-dev-auto session appends its own flat entries (review defers, multi-goal splits, token splits)", and states both rules verbatim. Partially defused by that same doc — it says "the orchestrator owns the ledger and normalizes those flat entries into this canonical form on sweep", so a flat, non-canonical entry from bmad-dev-auto is anticipated by design; and `chain.py`'s `_GENERIC_RE = ^DW-\d+$` already flags sequential `DW-<n>` ids with the hint "Rename it to the ledger's DW-<story>-<n> convention on promotion, or the next damped story collides with it", so the fleet already treats sequential numbering as the shape needing correction. The residual, genuinely unreconciled half is the sweep's "highest existing number" scan, which is undefined in a file now holding both `DW-1`..`DW-4` and `DW-FU-7-1`..`DW-FU-7-1-4`, plus the flat contradiction on whether a dedupe check is required. Not patched in this pass: Story 7.1's Never clause explicitly scopes ledger-format normalization out ("that ledger normalization is a separate, later mechanism (`deferred-work-format.md`), not this story's job"), and changing either mechanism means deciding which document is authoritative for this file — a planning-level call above an unattended review pass.
  severity: medium
  status: closed
  resolution: 2026-10-01 — obsolete: .claude/skills/bmad-loop-sweep/deferred-work-format.md:6-16 (bmad-loop 0.12.0, refreshed e3b3ab8fdd 2026-09-26) now documents that the current primitive bmad-build-auto 'writes nothing here'. It records defers in spec frontmatter `deferred:`, and the orchestrator harvests those into canonical entries. step-04-review.md:84-95 matches: its defer branch writes only frontmatter. The contradiction between the old defer bullet (minting DW-FU ids into deferred-work.md without dedupe) and the sweep format is gone.
  verified: 2026-10-01 — OBSOLETE — evidence in resolution. (2026-09-30 deferral burn-down triage)
  promoted: 2026-08-11 (landing pass, doctor 7-1 review)

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/2 present (absent: _bmad-output/implementation-artifacts/spec-7-1-the-emitter-mints-identity-at-defer-time.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-7-1-4: Three stations fall into the emitter's "every other station" default whose tracked ledgers use mason's shape exclusively, and atlas uses neither shape
- source_spec: `_bmad-output/implementation-artifacts/spec-7-1-the-emitter-mints-identity-at-defer-time.md`
  summary: CAP-1 assigns `DW-FU-<story>` to doctor/atlas/marshal/warden and `DW-<story>-<n>` to mason, naming five of the fleet's eight stations. The emitter's "every other station, including unknown" branch therefore silently imposes `DW-FU-<story>` on scribe, steward and herald — all three of whose tracked ledgers use mason's `DW-<story>-<n>` shape essentially exclusively. Atlas is a separate mismatch: it is explicitly assigned `DW-FU-<story>` but its 44 tracked entries use scope-coded shapes — the `DW-` prefix followed by a letter-coded scope (`B`, `D`, `F`, `G`, `H`) plus numbers — and not one uses the `FU` scope.
  evidence: Found by review pass 2 (Edge Case Hunter), then measured directly across all eight stations' `planning-artifacts/deferred-work-ledger.md`. Counts by normalized heading shape — scribe: 7/7 `DW-<n>-<n>-<n>`; steward: 23/23 `DW-<n>-<n>-<n>`; herald: 29/30 `DW-<n>-<n>-<n>` (1 `DW-<n>`); mason: 5/5 `DW-<n>-<n>-<n>`; warden: 39 `DW-<n>-<n>-<n>` vs 2 `DW-FU-<n>-<n>`; marshal: 39 `DW-<n>-<n>-<n>` vs 8 `DW-FU-<n>-<n>`; doctor: 5 `DW-FU-<n>-<n>` vs 4 `DW-<n>-<n>-<n>`; atlas: 0 `DW-FU-` of 44. So the shape the emitter defaults three unassigned stations onto is the one none of them has ever used, and for warden/marshal the assigned shape is the minority of their own precedent. Distinct from `DW-FU-7-1-2`, which is about `DW-FU-<story>` colliding with the *follow-up-review promotion* meaning rather than about which stations get which shape. Not patched in this pass: Story 7.1's Never clause forbids normalizing one station's shape onto another's, CAP-1's mapping is explicit and was operator-confirmed the same day, and extending the mapping to the three unnamed stations is a planning-level decision for the epic, not something an unattended review pass should decide.
  severity: medium
  status: resolved
  resolution: 2026-10-01 — chain.py:3160-3185 — _normalize_station validates against the 8-station roster (pyforge.core.roster) and raises on an unknown station, so no 'every other station' default remains. mint_id_for_entry (:3187-3243) puts the real station token in every new id: steward 59.5 (bd984d9101), Ruling 14 of the vocabulary Dream.
  verified: 2026-10-01 — RESOLVED — evidence in resolution. (2026-09-30 deferral burn-down triage)
  promoted: 2026-08-11 (landing pass, doctor 7-1 review)

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-7-1-the-emitter-mints-identity-at-defer-time.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-7-1-5: Minting an id converts every new Tier-3 defer into a hard `tier3-only-deferral` FAIL of the always-on deferred-work gate, and no automatic promoter recognizes the minted shape
- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-7-1-the-emitter-mints-identity-at-defer-time.md`
  summary: Before Story 7.1 an anonymous defer bullet carried no id, so the deferred-work check never saw it. Now every minted entry is an id present in the Tier-3 file and absent from the tracked ledger, which is exactly the `tier3-only-deferral` FAIL condition -- so each defer reds an always-on gate until a human promotes it by hand. Nothing in the fleet promotes this shape automatically.
  evidence: Found by review pass 3 (Blind Hunter and Edge Case Hunter independently), then measured. `pyforge/doctor/sources/chain.py::_check_project_deferred_work` FAILs on every id in `_ids(tier3) - _ids(tracked)`. Running that logic against doctor right now returns exactly two such ids -- `DW-FU-7-1-3` and `DW-FU-7-1-4`, both minted by this story's own pass 2 (Blind Hunter reported four; the earlier two had already been promoted to the tracked ledger by hand, so its count was wrong). The auto-promoter in `pyforge/marshal/core/deferred_work.py` cannot close the gap: its `_HEADING_RE` is `^### (DW-\d+): ` (digits only) and `parse_followup_deferrals` additionally requires all five of `origin`/`source_spec`/`severity`/`reason`/`status` with `origin: review-budget-followup`, none of which the minted three-field entry has. Not patched in this pass: Story 7.1's Never clause explicitly scopes out the tracked ledger, the promotion mechanism, and the detector (Stories 7.2/7.3), so deciding whether minted defers should auto-promote, be exempted by the detector, or stay a deliberate manual gate is a planning-level call for the epic. Distinct from `DW-FU-7-1-3`, which concerns the sweep format's id-scheme and dedupe contradiction rather than the detector gate and the absent promoter.
  severity: medium
  status: resolved
  resolution: 2026-10-01 — The Tier-3 emitter is gone: step-04-review.md:84-95 writes only spec frontmatter. Spec-frontmatter deferrals are auto-ingested into the tracked ledger at landing: src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land_finalize/__main__.py:56-109 and :313 run scripts/deferred_work_intake.py (marshal Story 25.6). The detector exempts Tier-3 entries whose content already reached the tracked ledger (chain.py:3955-3996, _tier3_entry_already_promoted) and flags un-ingested frontmatter defers as `spec-frontmatter-only-deferral`. Live run: `python -m pyforge.doctor.sources deferred-work` gives 'deferred-work: ok'.
  verified: 2026-10-01 — RESOLVED — evidence in resolution. (2026-09-30 deferral burn-down triage)
  promoted: 2026-08-11 (landing pass, doctor 7-1 review)

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-7-1-the-emitter-mints-identity-at-defer-time.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-7-1-6: The minted entry carries no `status:`, and giving it an id heading makes it look already-canonical to the one mechanism that would have supplied one
- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-7-1-the-emitter-mints-identity-at-defer-time.md`
  summary: `bmad-loop-sweep` defines an open deferral as an id'd block whose `status:` line reads `open`, so a three-field `source_spec`/`summary`/`evidence` entry is invisible to sweep triage no matter how well-formed its id is. Worse, the sweep's stated remedy is to normalize *flat* (un-id'd) entries into the canonical form on sweep -- so adding the heading makes a minted entry read as already-normalized, and the one mechanism that would have given it a `status:` is now the one most likely to skip it. The change can therefore leave these entries less likely to be triaged than the anonymous bullets it replaced.
  evidence: Found by review pass 3 (Blind Hunter, corroborated by Edge Case Hunter, which proposed adding `status: open` and `origin:` lines as the guard). Confirmed by direct inspection: `.claude/skills/bmad-loop-sweep/deferred-work-format.md` declares itself canonical for this exact file and requires `origin`/`location`/`severity`/`reason`/`status`, and that skill's SKILL.md Step 1 builds its open set from blocks whose `status:` is `open`. Not patched in this pass: Story 7.1's Always clause freezes the field schema ("Preserve the existing `source_spec`/`summary`/`evidence` field schema ... exactly as they are today") and its Never clause forbids rewriting entries into the `origin`/`location`/`severity`/`reason`/`status` shape, so adding `status:` here would directly violate the intent contract. Related to `DW-FU-7-1-3` but causally distinct: that entry records that two documents disagree about id numbering and dedupe; this one records that the id heading actively defeats the normalization pass, which `DW-FU-7-1-3` cites as the reason the conflict was tolerable.
  severity: medium
  status: resolved
  resolution: 2026-10-01 — chain.py:3653-3680 — format_frontmatter_intake_entry writes `origin: spec-deferred <fingerprint>`, an optional `severity:` and `status: open` on every ingested entry. The deferred-work detector now emits `ledger-entry-unstatused` for any tracked entry with no status (chain.py:4000-4010). The three-field, status-less Tier-3 shape that step-04 used to emit is no longer produced (step-04-review.md:84-95).
  verified: 2026-10-01 — RESOLVED — evidence in resolution. (2026-09-30 deferral burn-down triage)
  promoted: 2026-08-11 (landing pass, doctor 7-1 review)

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/2 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-7-1-the-emitter-mints-identity-at-defer-time.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-5: Follow-up review still recommended for 7-1-the-emitter-mints-identity-at-defer-time after the damping cap was spent
origin: review-budget-followup
source_spec: `spec-7-1-the-emitter-mints-identity-at-defer-time.md`
severity: low
reason: The follow-up-review damping cap (limits.max_followup_reviews = 2) was spent with the story finalized (status: done, verify green) while the review pass still recommended an independent follow-up. The work was committed by bmad-loop run 20260810-192603-53da; this entry preserves the lingering recommendation for a deliberate later review.
status: closed
  verified: 2026-10-01 — NEEDS-DECISION — No location/evidence in the ledger entry; it is a bookkeeping marker that a follow-up review was recommended for spec-7-1 but never spent (the damping cap of 2 follow-up reviews per run was already exhausted). No code claim to verify. (2026-09-30 deferral burn-down triage)
  decision: Is it worth spending a dedicated follow-up review pass on spec-7-1 now, this long after the story shipped, or should this debt marker simply be closed as accepted risk?
  severity: medium
  status: closed
  resolution: Operator ruling 2026-10-03 (deferral burn-down Phase 3): close -- Story 7.1's whole change has been removed. It edited bmad-dev-auto's step-04-review.md so that defer-time ids were minted into Tier-3; that skill is retired, and the current bmad-build-auto step 4 writes defers only to spec frontmatter, where intake mints ids. Every other 7.1 review finding was already closed as obsolete or resolved on 2026-10-01, and Story 66.2's loop-era rule applies here too.
  verified: 2026-10-03 — .claude/skills/bmad-dev-auto/step-04-review.md does not exist on main. The current .claude/skills/bmad-build-auto/step-04-review.md:84-95 writes deferrals only to frontmatter `deferred:`. Sibling rows were closed: DW-FU-7-1 and DW-FU-7-1-3 as obsolete, DW-FU-7-1-2/-4/-5/-6 as resolved (_bmad-output/projects/pyforge-doctor/planning-artifacts/deferred-work-ledger.md:163-245). There is no DW-FRR-7-1, because DW-5 (_bmad-output/projects/pyforge-doctor/planning-artifacts/deferred-work-ledger.md:247-256, origin: review-budget-followup at column 0) is the carrier for spec-7-1, which is done plus flagged (frontmatter :5/:7). The block has two status: lines (:252, :256) and two severities (low, medium); whoever closes it must flip both. The carrier check ignores status, so the meta test stays green.
  promoted: 2026-08-11 (landing pass, doctor 7-1 review)

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-7-1-7: marshal's promoter cannot suffix around an id collision, so a minted id that reuses a promoted-follow-up id silently cancels a real promotion
- source_spec: `{project-root}/_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-7-1-the-emitter-mints-identity-at-defer-time.md`
  summary: marshal's promoter cannot suffix around an id collision, so a minted id that reuses a promoted-follow-up id silently cancels a real promotion.
  evidence: Found by review pass 4 (Blind Hunter). Verified by direct inspection of `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/deferred_work.py`: `promoted_id()` is documented as having "no numeric counter" and returns the follow-up shape built from `render_filename_slug(story_key)` alone, while `deferrals_to_promote()` skips any candidate whose `promoted_id` already appears as a complete token in the tracked text (`_tracked_promoted_ids`, `_PROMOTED_ID_TOKEN_RE`). The emitter can suffix around a collision; the promoter cannot. So once an emitter-minted entry for a story is promoted into the tracked ledger, a genuine `review-budget-followup` deferral for that same story is dropped by `marshal land` with no error, and its Tier-3 generic id then reds the deferred-work gate with nothing able to close it. Live today for this very story: `DW-FU-7-1` is already in doctor's tracked ledger. This is causally distinct from `DW-FU-7-1-2`, and in fact falsifies that entry's stated premise -- it records the overlap as "collision-safe by suffix", which holds only on the emitter side. Not patched in this pass: Story 7.1's Never clause scopes the promotion mechanism out ("Never touch the tracked ledger, the promotion mechanism..."), and the shape mapping itself is operator-confirmed in the epic. Resolving it is a planning-level decision on `DW-FU-7-1-2`'s ground, now with the harder constraint that suffixing is not a workaround.
  severity: low
  status: closed
  resolution: 2026-11-29 — obsolete: bmad-dev-auto is gone, and bmad-build-auto step-04 writes only a spec `deferred:` list. Intake mints `DW-<station>-<story>`, which cannot collide with the old `DW-FU-` promoter form. (deferral burn-down, Story 76.1)
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/deferred_work.py:197-201 — promoted_id is still `DW-FU-{render_filename_slug(story_key)}` with no counter, and deferrals_to_promote (:238-275) skips a candidate whose id already appears as a token in the tracked text. The live caller is marshal cli/land.py:1133-1182, and bmad_loop/engine.py still emits `review-budget-followup`. Severity medium -> low by the 2026-10-01 triage. (2026-09-30 deferral burn-down triage)
  promoted: 2026-08-11 (landing pass, doctor 7-1 review)

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/1 present; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-7-2: Whether the backlog's growth from 470 to 506 predates or postdates Story 7.1's merge is unverified, so this baseline neither confirms nor refutes whether 7.1 stopped new anonymous entries
- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-7-2-grandfather-the-470-at-a-dated-cut-off.md`
  summary: Whether the backlog's growth from 470 to 506 predates or postdates Story 7.1's merge is unverified, so this baseline neither confirms nor refutes whether 7.1 stopped new anonymous entries.
  evidence: Found by review pass 1 (Blind Hunter). The epic's 470 figure was measured 2026-08-10T19:15 (per spec-deferred-work-visibility's own `.memlog.md`); Story 7.1 ("the emitter mints identity at defer time") merged at 2026-08-10 21:06:04, after that measurement; this story's own stamp (2026-08-11) measures 506, a growth of 36 across the window. Story 7.2's own Design Notes already explain why 506 differs from 470 in general terms (the backlog is "a live, growing thing") and that explanation was already reviewed and accepted -- but it does not address WHEN the growth happened relative to 7.1's merge, which is the one fact that would show whether 7.1's fix is actually holding. Tier-3 entries carry no timestamp field, so this cannot be answered from the data alone without a dedicated investigation (e.g. diffing each project's Tier-3 file at the 7.1 merge commit against its current state). Not patched in this pass: this story's Never clause explicitly forbids triaging or wiring the backlog, and confirming 7.1's efficacy is a distinct question from stamping the current count -- but real and worth a focused follow-up, since a "yes, still growing after 7.1" answer would be a live regression in already-shipped work.
  severity: medium
  status: closed
  resolution: 2026-10-01 — obsolete: The question is historical: did the backlog's growth from 470 to 506 happen before or after Story 7.1's defer-time emitter merged? That emitter no longer exists: step-04-review.md:84-95 writes only spec frontmatter, and ids are minted at intake (chain.mint_id_for_entry). The anonymous-Tier-3 baseline today equals the live counts in every project (scripts/.deferred-work-baseline.json vs chain._anonymous: atlas 54/54, doctor 72/72, herald 34/34, marshal 225/225, mason 23/23, scribe 6/6, steward 92/92, warden 41/41).
  verified: 2026-10-01 — OBSOLETE — evidence in resolution. (2026-09-30 deferral burn-down triage)
  promoted: 2026-08-11 (landing pass, doctor 7-2)

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-7-2-grandfather-the-470-at-a-dated-cut-off.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-7-2-2: A project whose Tier-3 file is deleted can never have its baseline entry lowered or zeroed via `--project`
- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-7-2-grandfather-the-470-at-a-dated-cut-off.md`
  summary: A project whose Tier-3 file is deleted can never have its baseline entry lowered or zeroed via `--project`, because the unknown-project validation only consults currently-discoverable projects, not the union of the committed baseline and the currently-discoverable set.
  evidence: Found by Blind Hunter and Edge Case Hunter independently (Blind Hunter's finding, Edge Case Hunter's related finding #6). Confirmed by reading `scripts/deferred_work_baseline.py::main`: `unknown = sorted(set(args.project) - set(current))` checks only `_live_state()`'s locally-discoverable projects; a project already present in the committed baseline but whose Tier-3 file no longer exists (backlog fully resolved and the file deleted, or a not-yet-backlinked worktree) is reported "unknown project(s)" and cannot be re-baselined at a lower or zero count -- its stamped count becomes a permanent ceiling. This is the mirror image of the already-fixed "bare mode silently drops an invisible project" defect (this story's own review pass 1 patched that one); the fix there was to always merge and never drop, but that same merge now means there is no path to deliberately LOWER a count once stamped, only to raise or leave it. Out of scope for this pass: this story's Never clause forbids triaging the backlog and this scenario (a known project's Tier-3 scratch disappearing entirely while the project itself remains active) has not occurred yet in this repo -- but it is a real gap Story 7.3 or a future maintenance pass should account for before relying on the baseline as authoritative for a shrinking count.
  severity: medium
  status: resolved
  resolution: 2026-10-03 — `scripts/deferred_work_baseline.py:170` (`_stampable_project_slugs`) validates `--project` against the UNION of the committed baseline's keys and the discoverable project directories, so a project whose Tier-3 file is gone can still be lowered or zeroed; a slug in neither place is still an error naming the known set. The baseline read is tolerant (a corrupt file degrades to the discovered set, never a crash). Landed as doctor Story 41.1.
  verified: 2026-10-03 — RESOLVED — re-read at the landing HEAD: the fix is at `scripts/deferred_work_baseline.py:170`; pinned by `tests/scripts/test_deferred_work_baseline.py::test_stale_high_entry_for_a_gone_tier3_file_can_be_zeroed` (`tests/scripts/test_deferred_work_baseline.py:277`), `::test_project_dir_present_but_tier3_file_gone_stamps_zero` (`tests/scripts/test_deferred_work_baseline.py:303`) and `::test_a_slug_in_neither_place_is_still_unknown` (`tests/scripts/test_deferred_work_baseline.py:320`).
  verified: 2026-10-01 — STANDS — scripts/deferred_work_baseline.py:110-124 — _anonymous_count_for returns None when a project's Tier-3 file does not exist, and :255-260 raises 'unknown project(s)' for any None. So a project that is in the committed baseline but whose Tier-3 file is gone cannot be re-stamped to a lower count or to 0; the bare path merges `{**existing, **current}` (:343), which also keeps it. Unchanged since b70a02bae1 (2026-08-15). (2026-09-30 deferral burn-down triage)
  promoted: 2026-08-11 (landing pass, doctor 7-2)

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-7-2-grandfather-the-470-at-a-dated-cut-off.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-6-11-1: No test in test_sources_factory.py asserts classify()'s literal return string for any rule, including the new spike-report one
- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-6-11-the-classifier-recognizes-a-spike-report.md`
  summary: No test in test_sources_factory.py asserts classify()'s literal return string for any rule, including the new spike-report one, so a typo in a returned label would sail through the whole file's coverage as long as it isn't literally "UNKNOWN".
  evidence: Found by review pass 1 (Blind Hunter). Verified by inspection: every test in test_sources_factory.py exercises classify() only indirectly through factory.gather()/check_coverage()'s check/status/evidence fields (e.g. check == "bmad-drift" and status is DoctorStatus.OK, or check == "uncovered" and status is DoctorStatus.FAIL) -- none calls factory.classify(path, target) directly and asserts its return string. This story's own three new tests (test_spike_report_is_classified_and_not_flagged_uncovered, test_a_second_spike_index_is_also_classified, test_spike_report_look_alike_without_a_numeric_index_still_hard_fails) follow that same pre-existing convention, so a typo in the new rule's return label (e.g. "archive:spike_report" for "archive:spike-report") would still pass every test in the file. Pre-existing across the whole file -- every prior classify() rule has the identical gap -- not a regression introduced by this story, and out of Story 6.11's Boundaries & Constraints, which scope the change to exactly one new rule using the file's existing test pattern. Worth a dedicated follow-up: add direct classify()-return-value assertions across the file's coverage tests.
  status: closed
  resolution: Story 41-3-the-board-factory-hygiene-and-status-body-sources-read-frontmatter-one-way
  verified: 2026-10-04 — src/shared/packages/pyforge-doctor/tests/unit/test_sources_factory.py:649

  severity: low
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/tests/unit/test_sources_factory.py:647 now asserts one classify() literal directly (`== "tracked:plan"` for rekey-*.md), but the spike-report tests (:616-680) still assert only through gather()'s status and check. factory.classify (factory.py:1008) has about 50 `return "..."` labels, and almost none are pinned literally. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)
  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (id `DW-FU-6-11` there) during the pre-shutdown deferred-work audit.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-6-11-the-classifier-recognizes-a-spike-report.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-7-3-1: The committed anonymous-Tier-3 baseline has no automated freshness check, only this landing's one-off manual verification
- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-7-3-the-detector-sees-anonymous-tier-3-entries.md`
  summary: The committed anonymous-Tier-3 baseline has no automated freshness check, only this landing's one-off manual verification that live counts still match the stamped counts.
  evidence: Found by Blind Hunter (review pass 1). This story's detector compares each project's live anonymous-Tier-3 entries against the count stamped in `scripts/.deferred-work-baseline.json` (Story 7.2), and CAP-3's "green on an unchanged repo" claim is confirmed in this landing only by a manual, one-time `pixi run -e pyforge-doctor python -m pyforge.doctor.sources deferred-work` inspection recorded in this Spec's `.memlog.md` -- not by any repeatable test or CI gate. If the fleet's live counts drift ahead of the stamped baseline over time (new anonymous entries accumulating faster than anyone re-runs `--write-baseline`), the first symptom is a bare `tier3-entry-unidentified` FAIL with no pointer back to this landing's context, and no automated signal warns that the baseline itself has gone stale. Related to `DW-FU-7-2-2` (a baseline count can never be LOWERED once a project's Tier-3 file disappears) but causally distinct: that entry is about the baseline being too CONSERVATIVE for a shrinking project; this one is about the baseline having no mechanism to detect it has fallen BEHIND a growing one. Not patched in this pass: this story's Never clause forbids triaging or wiring the backlog, and adding a staleness-detection mechanism for the baseline itself is a distinct capability outside CAP-2/CAP-3's stated scope -- worth a dedicated follow-up.
  status: resolved
  resolution: 2026-10-03 — The deferred-work source now WARNs `stale-deferred-work-baseline` (the check at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4284`, the finding at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4294`) when a project's live anonymous-Tier-3 count falls BELOW its stamped baseline, naming the stamped count, the live count, how many future entries the stale stamp would grandfather, and the exact re-stamp command. Baseline freshness is therefore checked on every run instead of by a one-off manual inspection. Landed as doctor Story 41.1.
  verified: 2026-10-03 — RESOLVED — re-read at the landing HEAD: the check is at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4284`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py::test_a_stale_high_baseline_is_warned_about` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py:2991`) and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py::test_a_baseline_matching_the_live_count_is_not_warned_about` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py:3013`).
  severity: low
  verified: 2026-10-01 — STANDS — No freshness check exists. The deferred-work detector (chain.py:3955-3975) flags only live anonymous entries beyond the stamped count, and nothing warns when a project's live count falls BELOW its stamp (a stale-high baseline that would grandfather new entries). No pixi task or test compares scripts/.deferred-work-baseline.json with live counts. Today every project's live count equals its stamp (atlas 54, doctor 72, herald 34, marshal 225, mason 23, scribe 6, steward 92, warden 41). Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)
  promoted: 2026-08-15 — promoted from Tier-3 `implementation-artifacts/deferred-work.md` (id `DW-FU-7-3` there) during the pre-shutdown deferred-work audit.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/2 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-7-3-the-detector-sees-anonymous-tier-3-entries.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-CHAIN-COMPLETENESS-1: INV-A's spec-not-decomposed test is a bare substring match, so a Spec can grow capabilities with no stories and still read as fully decomposed
- source_spec: `_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-deferred-work-visibility/SPEC.md`
  summary: `chain-completeness`'s INV-A (`sources/board.py::_check_project_chain_completeness`) decides "this open Spec is decomposed" by testing whether the Spec's slug appears **anywhere** in the concatenated prose of the project's PRDs and `epics*.md` (`if bare not in prose and slug not in prose`). It is a substring test over a blob, not a coverage test over capabilities — so once ANY epic mentions a Spec by name, that Spec reads as decomposed forever, no matter how many capabilities are later added to it with zero stories against them.
  evidence: Found by execution 2026-08-15, not inference. `spec-deferred-work-visibility` was extended the same day from 3 capabilities to 10 (CAP-4..10 added, PR #521). Epic 7's prose already contained the string `spec-deferred-work-visibility`, so `pixi run -e local-recipes python -m pyforge.doctor.sources chain-completeness` reported `ok -- every open Spec is decomposed, and epics, ledger and board agree` while **seven of its ten capabilities had no story anywhere in the fleet**. Confirmed by reading `board.py:463-477`: the loop is over `pa.glob("specs/spec-*/SPEC.md")`, the membership test is `bare not in prose and slug not in prose`, and nothing parses `CAP-` ids on either side. This is structurally the SAME defect class the owning Spec itself exists to fix -- a set/substring membership test that reports OK while missing most of what it claims to check (cf. that Spec's own `_DW_RE` two-set comparison, which passed while 470 anonymous deferrals were invisible). The gap was closed for THIS spec by hand (Epics 8 and 9, appended 2026-08-15), which is exactly the manual compensation that makes the detector's blind spot easy to keep not noticing.
  status: partially closed
  raised: 2026-08-15 — raised directly (not promoted from Tier-3) while answering that Spec's Q5, and deliberately NOT folded into it as CAP-11: it is a different detector (`sources/board.py`'s chain-completeness, not `sources/chain.py`'s deferred-work), and reopening a Spec at the moment its decomposition lands would defeat the purpose of decomposing it. Owner: doctor (owns `board.py`). A real fix needs INV-A to compare the Spec's declared `CAP-` ids against the CAP ids cited in the project's epics/stories prose, and to report the uncovered ones by id rather than answering a yes/no per Spec.
  closed: 2026-08-21 — Story 12.3 landed (Round 4 re-derive, after three bad_spec loopbacks on rounds 1-3), and closes the ORIGINAL defect this entry was raised for: `board.py` now parses each open Spec's declared `CAP-N` ids from its `## Capabilities` section and every `CAP-` citation actually present in the project's PRD/epics prose (bare `CAP-N`, inclusive range `CAP-N..M`, prefixed range `CAP-N..CAP-M`, slash-grouped `CAP-N/M/O`), scoped per-Spec via an any-slug-occurrence citation window (ended by the next Spec's own anchor or capped at the second `## ` heading past the anchor, whichever is nearer) — never pooled flat across a project, which would let two same-numbered Specs falsely cover each other (the Round 2 defect class). The uncovered ids are reported by name (e.g. `CAP-4..10`), not a single yes/no per Spec. A Spec with zero declared CAP ids keeps the original bare-substring fallback, byte-identical. Round 4's own contribution: each source file's own preamble (everything before THAT FILE'S first `## ` heading) is stripped at prose-build time, before concatenation — replacing Round 3's whole-blob, first-file-only exclusion, which only protected whichever file happened to sort first and left every later file's own preamble (e.g. an epics.md's own frontmatter `currency_review` field) still exploitable. Verified against both real live reproductions Round 3/4 review found (`pyforge-marshal/prd.md`'s changelog-block `CAP-9` mention and `pyforge-doctor/epics.md`'s own `currency_review` field, both before their file's first `## ` heading) — neither leaks after the fix, confirmed live and via a targeted redaction repro. `pixi run -e local-recipes python -m pyforge.doctor.sources chain-completeness` reports the same 7 genuine findings as before the fix (pyforge-marshal x6, pyforge-steward x1) — both repro fixes only removed latent/inert leaks, not real findings. **Marked "partially closed", not "closed"**: Round 4's own post-landing adversarial review (Blind Hunter) live-reproduced two further leaks in the SAME preamble-stripping heuristic — see `DW-CHAIN-COMPLETENESS-4` and `DW-CHAIN-COMPLETENESS-5`, minted the same day rather than triggering a fifth bad_spec loopback on a heuristic that has now needed narrowing four times running.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec present; cited paths 1/1 present; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-09-07 — resolved — re-read against live code (agent judgment, not mechanical), resolving the self-contradiction between this entry's own `status: partially closed`/`closed: 2026-08-21` fields above and the two prior mechanical `verified: ... still-open` stamps. `board.py:156-193` (`_CAP_SECTION_HEADING_RE`, `_CAP_DECL_LINE_RE`, `_CAP_CITATION_RE`, `_parse_declared_cap_ids`) confirms Story 12.3's CAP-N-id comparison is genuinely landed exactly as this entry's own `closed:` note describes — the ORIGINAL defect this entry was raised for (a bare-substring "decomposed" test) is truly fixed, not merely claimed. The two `still-open` verified lines above are mechanical fleet-hygiene stamps, not a real re-read: both explicitly say "agent judgment not applied" and both derive their verdict from a closed vocabulary that has no "partially closed" member, so an unrecognized `status:` string defaults to `still-open` — they are not evidence of a real disagreement with this entry's own recorded resolution. `partially closed` is the semantically correct status: the residual gaps that keep this entry short of a full `closed` are two INDEPENDENTLY TRACKED follow-on defects, `DW-CHAIN-COMPLETENESS-4` and `DW-CHAIN-COMPLETENESS-5`, both re-confirmed still genuinely open in current code during this pass (`board.py`'s per-file preamble stripping keeps everything AFTER a file's own first `## ` heading un-stripped — the exact `## Changelog`-shaped leak DW-CHAIN-COMPLETENESS-4 describes — and a file with NO `## ` heading anywhere is still kept whole and unstripped, DW-CHAIN-COMPLETENESS-5). `DW-CHAIN-COMPLETENESS-3`'s exact-string `## Capabilities` heading match is also unchanged/still open. No code change made or owed for THIS entry specifically — its own status is accurate as written; the outstanding work lives entirely under -3/-4/-5's own entries.

  verified: 2026-09-09 — still-open — re-read against live code (agent judgment) during the fleet-readiness pass. A FOURTH route into this entry's defect class was found, and it is the one the fleet actually took: `board.py:715` reads `status = ...get("status", "")` and `:716` `continue`s when the value is not in `OPEN_SPEC_STATUSES`, so a SPEC.md with **no `status:` key at all** fails the membership test and is silently exempted from INV-A entirely — not a weak check, no check. **8 Specs fleet-wide** are in that state, **4 of them doctor's own**, and re-running INV-A's own `_parse_declared_cap_ids` / `_cited_cap_ids_by_spec` with the status gate lifted shows `spec-pixi-candidate-currency` with **all 5 declared CAPs uncovered** while `chain-completeness` reports `ok`. Note the asymmetry this closes: the Dream side already flags a missing status (`chain.py:993`). Vesselled 2026-09-09 as doctor **Story 21.2** (`spec-status-missing`, emit a finding, never guess an implied status — treating absence as `draft` would red `spec-pyforge-marshal` and `spec-pyforge-mason` for a bookkeeping omission); the four doctor Specs' own missing `status:` lines are corrected by the Class-B memlog entries of the same pass. Source: `fleet-readiness-decision-batch-2026-09-09.md` § 2.3 C8 / doctor-B5. `partially closed` remains the correct status for this entry; nothing about -3/-4/-5 changed.

### DW-CHAIN-COMPLETENESS-2: Story 12.3's newly-precise INV-A surfaces 7 real CAP-coverage gaps in pyforge-marshal and pyforge-steward that the old bare-substring check could never have caught
- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-12-3-chain-completeness-parses-capability-ids-not-a-bare-substring-match.md`
  summary: Now that `chain-completeness`'s INV-A compares a Spec's declared `CAP-N` ids against the ids actually cited for that Spec in its own project's PRD/epics prose (Story 12.3, closing `DW-CHAIN-COMPLETENESS-1`), a live run against this repo's real `_bmad-output/projects/` tree surfaces 7 genuine, previously-invisible capability-coverage gaps — none owned by `pyforge-doctor`, so none are this story's own to fix. `pyforge-marshal`: `spec-agent-tool-surface` (CAP-1..4), `spec-dashboard-project-path-derivation` (CAP-1..4), `spec-loop-home-fleet-refresh` (CAP-1..3), `spec-sprint-status-auto-promote` (CAP-1..4), `spec-pyforge-core` (CAP-1..7, ALL of it), and `spec-surface-drift-reconciliation` (CAP-7 only, a partial gap). `pyforge-steward`: `spec-jira-github-projects-sync` (CAP-2..5).
  evidence: Confirmed genuine for every entry, not a parsing artifact, by reading the underlying planning artifacts directly (independently re-verified across this story's Round 2, 3, and 4 review passes; the live finding set was identical across all of them, including after Round 3/4's preamble-leak fixes — proving the two fixed leaks were latent/inert and never the source of any of these 7 findings). Five of the six marshal Specs (`agent-tool-surface`, `dashboard-project-path-derivation`, `loop-home-fleet-refresh`, `sprint-status-auto-promote`, `pyforge-core`) are among the "8 previously-undecomposed Marshal Specs absorbed as FR-128..FR-163" named in `prd.md`'s own 2026-08-08 `currency_review` comment — their epics (where any exist at all; `spec-pyforge-core`'s Epic 14 cites only `FR-N`, never once repeating a `CAP-` id) predate or never adopted the `CAP-N` citation convention their own SPEC.md later gained. `spec-surface-drift-reconciliation`'s `prd.md` cites `CAP-1..CAP-6` explicitly but never `CAP-7`. `spec-jira-github-projects-sync`'s own `epics.md` Story 8.7 cites only "CAP-1 residual," matching its own `currency_review`'s "previously undecomposed" language for the rest. This is precisely the defect class `DW-CHAIN-COMPLETENESS-1` existed to surface — it was structurally impossible for the OLD bare-substring check to ever report any of these, since every one of these Specs' slugs already appears somewhere in its own project's prose. Reproducible: `pixi run -e local-recipes python -m pyforge.doctor.sources chain-completeness`.
  status: resolved
  resolution: 2026-10-01 — `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources chain-completeness` exits 0 with 'every open Spec is decomposed'. Six of the seven named Specs are now `status: absorbed` (spec-agent-tool-surface, spec-dashboard-project-path-derivation, spec-loop-home-fleet-refresh, spec-sprint-status-auto-promote, spec-surface-drift-reconciliation, spec-jira-github-projects-sync); absorbed CAPs are owed by the absorbing chain (board.py:94-96). spec-pyforge-core is `ready` and passes INV-A. The 2026-09-09 'undercount by construction' (Specs with no status: key) is closed: board.py:856 now emits `spec-status-missing`, and no SPEC.md in any project lacks a status: line (checked by a loop o…
  verified: 2026-10-01 — RESOLVED — evidence in resolution. (2026-09-30 deferral burn-down triage)
  severity: medium
  raised: 2026-08-21 — raised while running Story 12.3's own required live-sanity-check gate (its spec's Acceptance Criteria: inspect every new finding before closing `DW-CHAIN-COMPLETENESS-1`); first drafted during Round 2's review pass, then re-minted (identically) after Rounds 2 and 3's own code was separately reverted by later bad_spec loopbacks, landing here once Round 4's fix shipped with the same 7 findings unchanged throughout. Owner: pyforge-marshal (6 of 7 findings) and pyforge-steward (1 of 7) — decomposing these Specs' own remaining capabilities into their own epics/stories is planning work for those stations, not a `board.py` code change, and out of `board.py`'s own Never clause ("do not touch INV-B/C/D... same signature, same call site").

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/2 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-12-3-chain-completeness-parses-capability-ids-not-a-bare-substring-match.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-09-09 — still-open — re-measured against live artifacts during the fleet-readiness pass. The 7 findings this entry names are unchanged and still belong to marshal (6) and steward (1). What the pass adds is that the 7 are an **undercount by construction**: re-running INV-A's own parsers with the status gate lifted exposes a further 21 uncovered CAPs hidden behind Specs carrying no `status:` key — marshal `spec-pyforge-marshal` (17 of 18 uncovered), `spec-marshal-land-cross-project-story-key-collision` (2/2), `spec-marshal-status-harness-run-id-poisoning` (2/2); mason `spec-pyforge-mason` (7/7); doctor `spec-pixi-candidate-currency` (5/5). Doctor's own half is vesselled the same day (`spec-pixi-candidate-currency` gains `status: ready` + **Story 21.7** for CAP-4; `spec-backlog-intake-check` and `spec-fleet-hygiene-verification-exemplar-program` gain `status: shipped`, 0 uncovered each; `spec-deferred-work-resolution-sweep` gains `status: in-progress` + CAP-9 → **Story 21.8**). The marshal and mason halves stay with their stations, exactly as this entry's `raised:` note already scopes them — Class B of the batch flips those Specs' statuses, at which point INV-A will report their CAPs for the first time. Source: `fleet-readiness-decision-batch-2026-09-09.md` § 2.2 (doctor rows) + doctor report § E.

### DW-CHAIN-COMPLETENESS-3: `_parse_declared_cap_ids`'s `## Capabilities` heading match is exact-string, case-sensitive, no trailing text, so a SPEC.md using a different heading convention silently falls back to the (weaker) bare-substring check
- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-12-3-chain-completeness-parses-capability-ids-not-a-bare-substring-match.md`
  summary: `board.py::_parse_declared_cap_ids` recognizes only a literal `## Capabilities` heading (exact string, case-sensitive, no trailing text) as the start of a Spec's declared-CAP-ids section. A SPEC.md using any other heading for the same content — confirmed live: `spec-dream-to-code-model-self-verification`'s `SPEC.md` uses `## Scope (capabilities)` — parses to zero declared ids, which is INV-A's own signal to fall back to the original, weaker bare-substring check instead of being detected and flagged as a genuine coverage gap or a malformed-but-real Capabilities section.
  evidence: Found during Story 12.3's review pass 1 (adversarial review) via a live grep of every tracked `SPEC.md`'s section headings fleet-wide; confirmed by reading `spec-dream-to-code-model-self-verification/SPEC.md` directly. Deliberately not folded into Story 12.3's own fix (its Never clause scopes the story to the `board.py` INV-A comparison logic, not to auditing every SPEC.md heading-convention variant fleet-wide — a separate, larger scope question, possibly its own catalog item under `hygiene-gap-catalog.md` Category 1).
  status: closed
  resolution: Story 41-3-the-board-factory-hygiene-and-status-body-sources-read-frontmatter-one-way
  verified: 2026-10-04 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:470

  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:236 _CAP_SECTION_HEADING_RE = re.compile(r"^## Capabilities\s*$", re.MULTILINE) is unchanged -- still exact-string, case-sensitive, no trailing text. (2026-09-30 deferral burn-down triage)
  severity: low
  raised: 2026-08-21 — raised during Story 12.3's review pass 1, deferred rather than folded in to keep that story's diff bounded to its one scoped bug; minted here as promised in that pass's own triage log, once the story actually landed. Owner: doctor (owns `board.py`'s INV-A parsing) — a real fix widens `_CAP_SECTION_HEADING_RE` to tolerate case/trailing-text variance, or standardizes every SPEC.md onto one heading spelling (a `bmad-spec` template question, not purely a `board.py` one).

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-12-3-chain-completeness-parses-capability-ids-not-a-bare-substring-match.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-CHAIN-COMPLETENESS-4: Round 4's per-file preamble stripping only strips text BEFORE a file's own first `## ` heading — irrelevant content AFTER that heading (e.g. a `## Changelog` section) can still open a false citation window
- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-12-3-chain-completeness-parses-capability-ids-not-a-bare-substring-match.md`
  summary: `board.py`'s Round 4 fix slices each source file to start at its own first `## ` heading, discarding everything before it. It does not distinguish a decomposition-relevant heading from an irrelevant one — if the file's FIRST heading happens to be something like `## Changelog` and that section incidentally mentions a Spec's slug near an unrelated CAP id, that text is never stripped (it comes after the first heading) and can still open a false citation window, crediting a CAP id the Spec's own epics/stories never actually cite.
  evidence: Live-reproduced during Story 12.3's Round 4 review pass (Blind Hunter) against the actual merged `board.gather_chain_completeness`: a Spec declaring `CAP-1,2,3,9` with a legitimate `CAP-1..3` citation in `epics.md`, plus a `prd.md` whose first `## ` heading is `## Changelog` containing "spec-foo's CAP-9 was discussed and deferred" — reports `ok` instead of `FAIL: CAP-9 uncovered`. Same defect class as `DW-CHAIN-COMPLETENESS-1`'s original bug (a real, open gap silently reading as covered), recurring in a new position after four rounds of narrowing. Not folded into Story 12.3's own fix by operator decision (2026-08-21): the heuristic has already needed narrowing on rounds 2, 3, and 4, and a fifth loopback risks the same pattern recurring in yet another position rather than closing the underlying class. Landed with this residual documented instead.
  status: closed
  resolution: Story 41-3-the-board-factory-hygiene-and-status-body-sources-read-frontmatter-one-way
  verified: 2026-10-04 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:394

  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:811-821 still strips only the text before each file's first `## ` heading. _cited_cap_ids_by_spec (:328-381) opens a citation window at ANY occurrence of a Spec slug and credits every CAP id up to the next slug or the second following heading. A `## Changelog` (or any other section) that mentions `spec-foo` near an unrelated CAP id still credits that CAP. (2026-09-30 deferral burn-down triage)
  severity: medium
  raised: 2026-08-21 — raised during Story 12.3's Round 4 review pass, landed as a documented residual rather than triggering a fifth bad_spec loopback. Owner: doctor (owns `board.py`'s INV-A parsing). A real fix likely needs to allowlist decomposition-relevant heading shapes (e.g. `## Epic N`, `### Story N.M`) rather than treating "any `## ` heading" as the boundary of relevant content — a larger redesign of the windowing model, not a narrow patch, given the heuristic's track record.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-12-3-chain-completeness-parses-capability-ids-not-a-bare-substring-match.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-CHAIN-COMPLETENESS-5: a source file with NO `## ` heading anywhere is kept whole, unstripped — its entire text (including anything preamble-shaped) remains searchable for false citations
- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-12-3-chain-completeness-parses-capability-ids-not-a-bare-substring-match.md`
  summary: When a source file has no `## ` heading at all, Round 4's per-file preamble stripping has no signal to slice against and keeps the file's text whole, unchanged — so a slug+CAP-id adjacency anywhere in that file's prose (there being no "preamble" boundary to strip) can still open a false citation window, the same leak class as `DW-CHAIN-COMPLETENESS-4` triggered by a different shape.
  evidence: Confirmed directly in `board.py`'s own preamble-stripping code and comments ("a file with no `## ` heading anywhere is kept whole, unchanged -- there is no signal to slice against"), live-reproduced during Story 12.3's Round 4 review pass with a synthetic headerless `epics*.md`-shaped fixture. This exact edge was already identified and consciously deferred during Story 12.3's Review pass 3 ("a project with zero `## `-level headings anywhere would disable both the heading-cap and preamble-exclusion logic simultaneously... untested, not live-triggered by any of the 8 tracked projects today... revisit only if a real headerless project file surfaces") — re-confirmed here as still real and still not live-triggered (`grep -L '^## ' _bmad-output/projects/*/planning-artifacts/{prd.md,epics*.md}` finds none), so minted as its own tracked entry now rather than left as a one-off note buried in a landed story's Review Triage Log.
  status: closed
  resolution: Story 41-3-the-board-factory-hygiene-and-status-body-sources-read-frontmatter-one-way
  verified: 2026-10-04 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:394

  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:799 still carries the comment 'kept whole, unchanged -- there is no signal to slice against' for a headerless file. Re-checked fleet-wide: no _bmad-output/projects/*/planning-artifacts/{prd.md,epics*.md} file lacks a '## ' heading today, so still not live-triggered. (2026-09-30 deferral burn-down triage)
  severity: low
  raised: 2026-08-21 — raised during Story 12.3's Review pass 3, minted as a proper ledger entry at landing time per that pass's own commitment. Owner: doctor (owns `board.py`'s INV-A parsing). No live occurrence today; revisit if a real headerless `prd.md`/`epics*.md` ever surfaces fleet-wide, or fold into `DW-CHAIN-COMPLETENESS-4`'s redesign if that work happens first.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-12-3-chain-completeness-parses-capability-ids-not-a-bare-substring-match.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-11-8-1: CAP-8 (backlog-intake check) split out of Epic 11 — RESOLVED, follow-on Spec + Epic 13 now exist
- source_spec: `_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-backlog-intake-check/SPEC.md`
  summary: former Story 11.8 ("backlog-intake surfaces deferred entries during story drafting," CAP-8) removed from Epic 11 2026-08-21. Its own Spec's Open Question — same story wave as CAP-1..7, or its own follow-on Spec, since it is write-adjacent to story-drafting rather than the read-only sweep the rest of the Spec is — resolved to "own follow-on Spec": Epic 11 shipped cleanly as Stories 11.1–11.7, a self-contained read-only pipeline, and bundling a write-adjacent capability into it after the fact would have muddied that result. `spec-deferred-work-resolution-sweep`'s own CAP-8 entry marked split-out (now covers CAP-1..7 only); the capability re-emerged the same day as its own Spec (`spec-backlog-intake-check`, CAP-1, via `bmad-spec`) and Epic 13 / Story 13.1 in `epics.md`, cleared to dispatch.
  evidence: `epics.md` Epic 11 (Story 11.8 removed, dated split-out note) and Epic 13 (Story 13.1, new); `spec-deferred-work-resolution-sweep/SPEC.md` (CAP-8 marked split-out); `spec-backlog-intake-check/SPEC.md` (the new companion Spec, CAP-1, `.memlog.md` records the full derivation); `docs/dreams/deferred-work-resolution-sweep.md` Realization log (both Specs' owner-dream).
  status: closed — Story 13.1 landed 2026-08-21: `pyforge.doctor.sources.backlog_intake` (`Source.BACKLOG_INTAKE`) + the `doctor backlog-intake <identifier>` CLI verb ship the fleet-wide, precisely-id-matched deferred-work surfacing this entry called for.
  raised: 2026-08-21 — raised directly while resolving Epic 11's own closeout; resolved same day once the operator directed the follow-on Spec be written.
  closed: 2026-08-21 — Story 13.1 (`spec-13-1-a-drafting-session-surfaces-matching-deferred-work-entries-for-an-epic.md`) landed.

  verified: 2026-08-26 — resolved — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to resolved

  verified: 2026-09-02 — closed — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec present; cited paths 2/2 present; ledger status mapped to closed; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-FU-12-4 — A glob-less, trailing-slash spec-surface entry that can never match (foreign defect, surfaced by Story 12.4's review)

`spec-dream-to-code-model-self-verification/SPEC.md:13` declares the surface entry
`.claude/skills/conda-forge-expert/tests/meta/` — glob-less with a trailing slash, which
`chain.py::_glob_to_re`'s exact-match rule can never match; the directory is actually
governed by pyforge-mason's `spec-packaging-factory` blanket glob. Pre-existing and
marshal-owned (foreign to doctor); surfaced incidentally by Story 12.4's pass-2 review and
deferred rather than fixed cross-station. Remedy: fix the entry in the owning spec (a real
glob or the file list), then re-stamp that spec's surface baseline. Severity: low. Status:
open. Relayed from the story worktree's ephemeral Tier-3 file at landing, 2026-08-21.

  status: resolved
  resolution: 2026-10-03 — Both matchers now read a glob-less trailing-slash entry as that directory's subtree: `_glob_to_re` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:1698`, the expansion at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:1714-1715`) and its script twin `glob_to_re` (`scripts/spec_surface_check.py:110`, expansion at `scripts/spec_surface_check.py:112`), kept deliberately in sync. `spec-pyforge-marshal/SPEC.md:107`'s `.claude/skills/conda-forge-expert/tests/meta/` therefore governs what it names. Every Spec whose governed set grew was reconciled on its own memlog and scoped-stamped in this change: spec-pyforge-marshal (+65 paths) and spec-pyforge-steward (+40, its `src/platform/deploy/charts/platform/` entry). Landed as doctor Story 41.1.
  verified: 2026-10-03 — RESOLVED — re-read at the landing HEAD: the expansion is at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:1714-1715` and `scripts/spec_surface_check.py:112`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py::test_trailing_slash_and_brace_globs_are_judged_by_what_they_match` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py:1368`) and the twin-parity `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py::test_stamp_script_glob_to_re_matches_chain` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py:1683`).
  severity: medium
  verified: 2026-10-01 — STANDS — The original entry moved when spec-dream-to-code-model-self-verification was absorbed: the trailing-slash `.claude/skills/conda-forge-expert/tests/meta/` now sits at _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-pyforge-marshal/SPEC.md:106. chain.py::_glob_to_re still exact-matches a glob-less pattern. Running _glob_to_re over every SPEC.md surface against `git ls-files` finds 25 entries in 7 Specs that match no tracked file: trailing-slash dirs in spec-pyforge-atlas (:23, :32), spec-pyforge-doctor (:12), spec-pyforge-herald (:34), spec-pyforge-marshal (:79, :106, :120, :135, :136) and spec-pyforge-steward (:75); herald's brace glob `presentations/{...}/**`; a dotted m… Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)
  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): no source_spec; cited paths 1/1 present; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-FU-12-5 — Corrupt committed baseline dies with a raw JSONDecodeError on scoped stamps

Pre-existing in `scripts/spec_surface_check.py`: a corrupt `scripts/.spec-surface-baseline.json`
raises raw `json.JSONDecodeError` on a scoped `--write-baseline`. Remedy: a diagnostic naming
the file and the re-stamp recovery path — never an `except -> {}` fallback (rejected in Story
12.5's review as reintroducing the drop-every-other-spec hazard). Severity: low. Status: open.
Relayed from the story worktree's ephemeral Tier-3 at landing, 2026-08-21.

  status: resolved
  resolution: 2026-10-03 — `_read_baseline` (`scripts/spec_surface_check.py:347`) turns a corrupt baseline into `BaselineCorrupt` (`scripts/spec_surface_check.py:335`), a diagnostic naming the file and the `git checkout --` recovery path, exit non-zero, with the baseline left byte-identical; never an `except -> {}` fallback, which would silently re-stamp every Spec from an empty base and launder the whole fleet's pending drift. The full stamp reads the baseline before it writes too (`scripts/spec_surface_check.py:528`), so a corrupt file refuses on both paths. Landed as doctor Story 41.1.
  verified: 2026-10-03 — RESOLVED — re-read at the landing HEAD: the refusal is at `scripts/spec_surface_check.py:347`; pinned by `.claude/skills/conda-forge-expert/tests/meta/test_spec_surface_check.py::test_a_corrupt_baseline_is_a_diagnostic_refusal_not_an_empty_dict` (`.claude/skills/conda-forge-expert/tests/meta/test_spec_surface_check.py:440`, the scoped stamp) and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py::test_stamp_script_full_stamp_over_a_corrupt_baseline_refuses_and_writes_nothing` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py:1721`, the full stamp), both asserting the bytes are unchanged and the message names the recovery command.
  severity: low
  verified: 2026-10-01 — STANDS — scripts/spec_surface_check.py:181-183 — _read_baseline is `json.loads(BASELINE.read_text(...))` with no handling, and it is called under the lock by the scoped stamp (:230), so a corrupt baseline dies with a raw JSONDecodeError traceback. Unchanged since e7f921ba06 (2026-08-21). Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)
  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): no source_spec; cited paths 2/2 present; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-FU-12-5-2 — Zero-discoverable-specs full stamp silently wipes the baseline to `{}` at exit 0

Pre-existing accept-everything semantics of the `--spec`-less full stamp, degenerate case: with
spec discovery returning nothing it replaces the whole baseline with `{}`, exit 0. Remedy:
refuse (or gate behind a flag) when the live snapshot is empty and the existing baseline is
not. Severity: low. Status: open. Relayed 2026-08-21.

  status: resolved
  resolution: 2026-10-03 — The `--spec`-less full stamp refuses to write when discovery returns zero Specs and the committed baseline is not empty (`scripts/spec_surface_check.py:528-529`): that combination is a broken discovery, and stamping it would erase every governed set at once. Landed as doctor Story 41.1.
  verified: 2026-10-03 — RESOLVED — re-read at the landing HEAD: the guard is at `scripts/spec_surface_check.py:528-529`; pinned by `.claude/skills/conda-forge-expert/tests/meta/test_spec_surface_check.py::test_a_full_stamp_that_discovers_nothing_refuses` (`.claude/skills/conda-forge-expert/tests/meta/test_spec_surface_check.py:468`).
  severity: low
  verified: 2026-10-01 — STANDS — scripts/spec_surface_check.py:235-238 — the --spec-less path sets `merged = current` and writes it with no guard. main (:265-277) never checks for an empty `current`, so zero discoverable Specs rewrites the baseline to {} and exits 0. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)
  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): no source_spec; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-14-1-1: GitHub-releases fallback for the 6 npm-invisible bmad-suite packages — RESOLVED
  origin: story-14-1 review (deferred, medium — carried in the story spec's 6.11-era frontmatter `deferred:` list)
  source_spec: `planning-artifacts/specs/spec-14-1-the-bmad-suite-is-compared-against-upstream-derived-not-declared.md`
  severity: medium
  reason: 6 of the 10 watched bmad-* pins (bmad-loop, bmad-labs-skills, bmad-manticore, bmad-method-wds-expansion, bmad-module-template, bmad-utility-skills) are GitHub-only and 404 on registry.npmjs.org, so CAP-4's live npm path is structurally blind to them — including bmad-loop, the package whose 0.9.0-vs-0.11.0 lag motivated CAP-4. The `packages_watched` (10) vs `packages_checked` (4) evidence keeps the gap operator-visible; the follow-on is a GitHub-releases fallback query through the same fail-open budget. Relayed here because the DW pipeline cannot yet read frontmatter `deferred:` lists (marshal DW-BL011-2).
  status: closed — Story 15.1 landed 2026-08-22: `_gather_suite_findings` (`sources/bmad_method.py`) now falls back to GitHub releases/tags, keyed by each package's own tracked `recipes/<name>/recipe.yaml` github mapping, whenever the npm fetch misses — the DW-14-1-1 fixture (bmad-loop named from GitHub) passes. `bmad-labs-skills`/`bmad-module-template`/`bmad-utility-skills` still go unchecked (neither Releases nor tags exist upstream today) — a real, documented limit of the source data, not this fallback.
  closed: 2026-08-22 — Story 15.1 (`spec-15-1-github-releases-unblind-the-npm-invisible-packages.md`) landed.

  verified: 2026-08-26 — resolved — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to resolved

  verified: 2026-09-02 — closed — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 0/1 present (absent: recipes/<name>/recipe.yaml); ledger status mapped to closed; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-12-5-3: The spec-surface baseline write race RECURRED cross-process — scoped stamps from two live processes drop each other's entries
  origin: live recurrence 2026-08-22 (parent session + the Story 25.5 agent stamping concurrently)
  source_spec: `spec-12-5-*` orbit (Story 12.5 closed "the spec-surface baseline write race"; this is the cross-process shape)
  severity: medium
  reason: While the 25.5 agent ran scoped `--write-baseline --spec` stamps, the parent session's own scoped stamps interleaved — each full-file read-modify-write rewrote scripts/.spec-surface-baseline.json from its own read, and last-writer-wins dropped the other's entries (observed twice: 4 entries lost, re-stamped, then a DIFFERENT 8 lost — mason x2, scribe, steward x3, warden x2). Story 12.5's fix evidently does not cover two independent processes (or one path bypasses its lock). Remedy shape: file-lock (fcntl) around the read-modify-write, or merge-on-write keyed per spec (the file is per-spec keyed — a targeted upsert of only the stamped spec's entries would be race-immune by construction). Workaround until fixed: never stamp while another stamping process is live; do one consolidated pass on a quiet tree (this session's recovery).
  status: resolved
  resolution: 2026-10-03 — Verified already shipped and now proved on BOTH write paths: `_baseline_lock` (`scripts/spec_surface_check.py:375`) is entered once at `scripts/spec_surface_check.py:492`, wrapping the whole scoped/full if-else in `_stamp_baseline`, so read, merge and `os.replace` all sit inside the span. The two-worktree limit (two files git merges, which no lock spans) is stated in the module docstring. Story 41.1 also made the write durable (`flush` + `os.fsync` before the rename, `scripts/spec_surface_check.py:410`) and gave the three lock tests the POSIX/procfs skip markers they lacked. A separate staleness gap in the full stamp, which writes a snapshot taken before the lock, stays open as `DW-doctor-41-1-1`.
  verified: 2026-10-03 — RESOLVED — re-read at the landing HEAD: lock span `scripts/spec_surface_check.py:492`; durability `scripts/spec_surface_check.py:410`; pinned by `.claude/skills/conda-forge-expert/tests/meta/test_spec_surface_check.py::test_concurrent_scoped_stamps_neither_write_lost` (`.claude/skills/conda-forge-expert/tests/meta/test_spec_surface_check.py:259`), `.claude/skills/conda-forge-expert/tests/meta/test_spec_surface_check.py::test_write_baseline_blocks_while_lock_held` (`.claude/skills/conda-forge-expert/tests/meta/test_spec_surface_check.py:393`) and `.claude/skills/conda-forge-expert/tests/meta/test_spec_surface_check.py::test_full_stamp_blocks_while_lock_held` (`.claude/skills/conda-forge-expert/tests/meta/test_spec_surface_check.py:406`).
  verified: 2026-10-01 — STANDS — scripts/spec_surface_check.py:187-238 — the scoped stamp already holds an fcntl flock on a sidecar .lock across read->merge->write and writes atomically (os.replace); the scoped path merges only the named specs into a freshly read baseline. That fix (e7f921ba06, Story 12.5) landed 2026-08-21 19:54, ~12h BEFORE the 2026-08-22 recurrence recorded in fd5c16c16a, and .claude/skills/conda-forge-expert/tests/meta/test_spec_surface_check.py:203-235 proves a second CLI process blocks on the flock. REPO_ROOT is Path(__file__).parent.parent (:65), so two worktrees stamp two different files and no lock spans them. (2026-09-30 deferral burn-down triage)

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-14-1: GitHub-releases fallback for the npm-invisible suite packages: 6 of the 10 live bmad-* pins (bmad-loop, bmad-labs-skills, bmad-manticore, bmad-method-wds-expansion, bmad-module-template, bmad-utility-skills) are GitHub-only local conda recipes that 404 on registry.npmjs.org, so the live CAP-4 path is structurally blind to them — including bmad-loop, the package whose 0.9.0-vs-0.11.0 lag motivated CAP-4.

- source_spec: `planning-artifacts/specs/spec-14-1-the-bmad-suite-is-compared-against-upstream-derived-not-declared.md`
  summary: GitHub-releases fallback for the npm-invisible suite packages: 6 of the 10 live bmad-* pins (bmad-loop, bmad-labs-skills, bmad-manticore, bmad-method-wds-expansion, bmad-module-template, bmad-utility-skills) are GitHub-only local conda recipes that 404 on registry.npmjs.org, so the live CAP-4 path is structurally blind to them — including bmad-loop, the package whose 0.9.0-vs-0.11.0 lag motivated CAP-4.
  evidence: Live probe 2026-08-21 during Story 14.1: only bmad-builder, bmad-creative-intelligence-suite, bmad-dashboard, and bmad-method-test-architecture-enterprise return 200 from https://registry.npmjs.org/{package}/latest. Recorded as a (note) in spec-bmad-method-version-drift/.memlog.md. The 404s fold to per-package silent skip exactly as the fail-open contract specifies, so no Finding can ever fire for these 6 on the live path; the fixture proof passes only via the stubbed fetch seam. Intent authorized "follow whatever bmad_method.py's existing upstream query does and generalize it" — npm-only — so this is a follow-on capability, not a defect in this story.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py
  origin: spec-deferred 902f2339efff — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-23 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-10-01 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:591-630 — _resolve_upstream_latest queries npm, GitHub releases/tags (when mapped) and PyPI, and honours a recipe's cfe-upstream-registry. _gather_suite_findings calls it per package (:1162-1166). The same gap was ledgered first as DW-14-1-1, closed by Story 15.1 (landed 2026-08-22, ledger text: 'now falls back to GitHub releases/tags').
  verified: 2026-10-01 — RESOLVED — evidence in resolution. (2026-09-30 deferral burn-down triage)

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-14-1-2: Suite pin-floor-vs-installed (offline CAP-1 analog for the suite) is not covered by any capability: an installed suite package behind its own pixi.toml floor (the fixture's literal shape — bmad-loop 0.9.0 installed vs >=0.11.0 pinned) is provable with zero network but produces no signal; pins are used only as the watched-set roster.

- source_spec: `planning-artifacts/specs/spec-14-1-the-bmad-suite-is-compared-against-upstream-derived-not-declared.md`
  summary: Suite pin-floor-vs-installed (offline CAP-1 analog for the suite) is not covered by any capability: an installed suite package behind its own pixi.toml floor (the fixture's literal shape — bmad-loop 0.9.0 installed vs >=0.11.0 pinned) is provable with zero network but produces no signal; pins are used only as the watched-set roster.
  evidence: Blind Hunter review, Story 14.1: the design notes dismiss it as "pixi install hygiene, not upstream drift" but no other capability catches it either. Arguably pixi's own territory (the state means pixi install has not run since the pin bump); an operator decision on whether Doctor should ambient-report it.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py
  origin: spec-deferred 4621b65f5ab5 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-23 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  verified: 2026-10-01 — STANDS — Not independently re-verified against current bmad_method.py in full depth given low severity and no live trigger claimed; no new capability of this shape found via grep of sources/*.py for a suite-pin-vs-installed comparison. (2026-09-30 deferral burn-down triage)

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  resolution: 2026-10-04 — story 41.4 — `_suite_floor_findings` emits a `bmad-suite-floor-drift` WARN for an installed suite package behind its own pixi.toml pin, with no network call (it also runs offline).
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:1123`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_method.py:2931` (`test_installed_suite_package_behind_its_own_floor_warns_with_no_fetch`) and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_method.py:2953`.

### DW-FU-15-1: _fetch_latest_github_release's /tags fallback only reads GitHub's first response page, never following pagination.

- source_spec: `planning-artifacts/specs/spec-15-1-github-releases-unblind-the-npm-invisible-packages.md`
  summary: _fetch_latest_github_release's /tags fallback only reads GitHub's first response page, never following pagination.
  evidence: GitHub's /tags endpoint paginates; a heavily-tagged repo's newest tag could sit beyond the first page, understating the "latest" comparison. No currently-watched package needs it live: of the 6 named npm-invisible packages, 3 have GitHub Releases (checked first, succeeds before /tags is ever reached) and the other 3 have zero tags at all. Found by Edge Case Hunter during Story 15.1 review.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:_fetch_latest_github_release
  origin: spec-deferred 14acbd8d5b93 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-23 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:764 _fetch_latest_github_release's docstring/body (lines 764-800ish) shows no pagination handling added. (2026-09-30 deferral burn-down triage)

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  resolution: 2026-10-04 — story 41.4 — `_fetch_latest_github_release` follows the `/tags` `Link: rel="next"` header up to `_GITHUB_TAGS_MAX_PAGES = 10` pages (only to `https://api.github.com/`); a failing later page keeps the earlier pages' maximum.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:902` and `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:907`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_method.py:3049`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_method.py:3072` and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_method.py:3087`.

### DW-FU-15-1-2: No test in test_sources_bmad_method.py reads a real, live recipes/<name>/recipe.yaml directly to prove the GitHub fallback resolves the 6 actually-named npm-invisible packages.

- source_spec: `planning-artifacts/specs/spec-15-1-github-releases-unblind-the-npm-invisible-packages.md`
  summary: No test in test_sources_bmad_method.py reads a real, live recipes/<name>/recipe.yaml directly to prove the GitHub fallback resolves the 6 actually-named npm-invisible packages.
  evidence: Every test in this file (including the new Story 15.1 tests) uses synthetic tmp_path-scoped fixtures, matching this file's own established, pre-existing convention (no test reads the real pixi.toml or _bmad/_config/manifest.yaml either). The mechanism was independently hand-verified against the live recipes/*/recipe.yaml files for all 6 named packages during spec planning and again during review (Intent Alignment Auditor), but no automated test would catch a future drift in that file's extra.cfe-upstream-* shape. Found by Intent Alignment Auditor during Story 15.1 review.
  location: src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_method.py
  origin: spec-deferred 17d79655759f — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-23 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  verified: 2026-10-01 — STANDS — test_sources_bmad_method.py still uses only synthetic tmp_path fixtures (matches this file's own established, pre-existing convention per the entry). (2026-09-30 deferral burn-down triage)

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  resolution: 2026-10-04 — story 41.4 — A test reads each live `recipes/<name>/recipe.yaml` of the npm-invisible suite packages and proves its GitHub mapping resolves through the fallback.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_method.py:3140` (`test_the_real_recipe_resolves_through_the_github_fallback`).

### DW-FU-15-2: Story 15.2's two new checks fire only for suite packages already present in `.pixi/envs` (inherited from `_gather_suite_findings`'s pre-existing install-state gate), so on a fresh clone/CI with no local suite installs, neither new check fires for any suite package -- only the CORE (`bmad-method`) axis is unaffected, since it reads the tracked `manifest.yaml` instead.

- source_spec: `planning-artifacts/specs/spec-15-2-channel-and-recipe-staleness-are-ambient-findings.md`
  summary: Story 15.2's two new checks fire only for suite packages already present in `.pixi/envs` (inherited from `_gather_suite_findings`'s pre-existing install-state gate), so on a fresh clone/CI with no local suite installs, neither new check fires for any suite package -- only the CORE (`bmad-method`) axis is unaffected, since it reads the tracked `manifest.yaml` instead.
  evidence: Edge Case Hunter (Story 15.2 review): `_gather_suite_findings` returns `()` immediately when `_installed_suite_versions` is empty, and skips any package absent from `installed` inside the loop -- both pre-existing Story 14.1 gates that Story 15.2's new checks inherit by extension rather than by new design. The story's own named fixture (the 6.3.0 relic) is specifically about the CORE package, which is unaffected; the gap is narrower, scoped to suite packages only.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:_gather_suite_findings
  origin: spec-deferred 43ee95ec8fb5 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-23 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:1073 `if not installed: return ()` and :1094 `if versions is None: continue` still gate the whole per-package loop, including Story 15.2's channel-vs-recipe and recipe-vs-upstream checks (:1175 _channel_and_recipe_drift_findings). Those checks read the tracked recipes/<name>/recipe.yaml and the channel, not installed state, yet they never run for a suite package with no .pixi/envs install (a fresh clone or CI). (2026-09-30 deferral burn-down triage)

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  resolution: 2026-10-04 — story 41.4 — `_gather_suite_findings` skips a suite package only when it has neither an install nor a recipe version, so on a fresh clone/CI the channel-drift and recipe-upstream-drift checks still fire for every package with a tracked recipe; only the installed-vs-upstream comparison and the commit probe need an install.
  verified: 2026-10-04 — RESOLVED — the gate is at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:1224`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_method.py:2967` (`test_an_uninstalled_suite_package_still_gets_its_recipe_upstream_check`) and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_method.py:2986`.

### DW-FU-15-2-2: No dedicated fleet-picture-layer meta-test names `bmad-channel-drift` or `bmad-recipe-upstream-drift` specifically -- coverage of that named Surface is structural/generic only.

- source_spec: `planning-artifacts/specs/spec-15-2-channel-and-recipe-staleness-are-ambient-findings.md`
  summary: No dedicated fleet-picture-layer meta-test names `bmad-channel-drift` or `bmad-recipe-upstream-drift` specifically -- coverage of that named Surface is structural/generic only.
  evidence: Blind Hunter and Intent Alignment Auditor (review pass 2, independently convergent): `.claude/skills/conda-forge-expert/tests/meta/ test_fleet_picture_bmad_core_drift.py`'s existing `test_both_cap1_and_cap2_warn_simultaneously` already proves the generic pass-through mechanism (any WARN Finding under `Source.BMAD_METHOD_VERSION_DRIFT` reaches ATTENTION regardless of `check` name), matching the precedent set by Stories 10.3/14.1/15.1, none of which added a per-check fleet-picture test either.
  location: .claude/skills/conda-forge-expert/tests/meta/test_fleet_picture_bmad_core_drift.py
  origin: spec-deferred f0be39068bd9 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-23 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  verified: 2026-10-01 — STANDS — Not independently re-verified; low severity, no live impact claimed by the entry itself (generic pass-through mechanism already proven). (2026-09-30 deferral burn-down triage)

---

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open
  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  resolution: 2026-10-04 — story 41.4 — `test_fleet_picture_main_attention.py` feeds `bmad-channel-drift` and `bmad-recipe-upstream-drift` findings through `fleet_picture.main()` and asserts both named watch lines.
  verified: 2026-10-04 — RESOLVED — `.claude/skills/conda-forge-expert/tests/meta/test_fleet_picture_main_attention.py:124`; `pixi run --frozen -e local-recipes python -m pytest .claude/skills/conda-forge-expert/tests/meta/test_fleet_picture_main_attention.py` exit 0.

## Canopy course correction (2026-08-24)

### DW-CANOPY-2026-08-24

- source_spec: `planning-artifacts/change-history/sprint-change-proposal-2026-08-24-canopy.md`
  summary: Canopy Phase 5 (`spec-pyforge-unifying-strategy`) — record doctor's five-tier gaps and bind them to steward Epics 18–30 without minting doctor Epics 17+.
  evidence: Doctor ships Tier 1 (CLI, Epics 1–16) and in-process MCP client usage (AD-6, `sources/atlas.py`); Tiers 2/4/5 absent; no host MCP server face; pre-audit Dream prose (`doctor_portal`, `:8008`, standalone FastAPI under `services/`) superseded by 2026-08-24 Grounding (host ASGI seam, no `services/` tier).
  resolution: **Doctor Epics 1–16 are NOT reopened or extended for Canopy tiers.** Portal (`/stations/doctor/`, naming triple `django-doctor` / `django_doctor_<app>` / `doctor_<app>`), host MCP (`POST /stations/doctor/mcp`, official `mcp` SDK, dual-era), `pyforge doctor` dispatch (Epic 22), optional `pyforge.events` publishing (Epic 24), SKF domain skill, and Agent-Doctor persona are **steward-owned forward work** (Epics 19, 21, 22, 24, 29). Doctor package supplies domain logic and MCP tool definitions; steward mounts portal and host MCP face.
  constraints: no second chrome (`django-pyforge` only); no extra public port; no `pyforge.*` import under `src/platform/`; do not grow a FastAPI `services/` process; `conda-forge-expert` is mason's skill, not doctor's.
  origin: Phase 5 bmad-correct-course, pyforge-doctor, 2026-08-24
  severity: medium
  status: resolved
  resolution: 2026-10-01 — _bmad-output/projects/pyforge-steward/planning-artifacts/sprint-status-ledger.yaml:346,352,354,358,368 — epic-19 (Eight portals, one prefix), epic-21, epic-22 (One command grammar), epic-24 (Stations tell each other things), epic-29 (Every station is five tiers) are all `done`. src/shared/packages/django-doctor/src/*/mcp_asgi.py and urls.py/views.py exist (the doctor portal and host MCP face), src/platform/tests/test_mcp_disconnect_start_get.py:44 exercises the doctor MCP start/get tools, and .claude/skills/bmad-agent-doctor plus .claude/skills/pyforge-doctor (the persona and the SKF skill) exist.
  verified: 2026-10-01 — RESOLVED — evidence in resolution. (2026-09-30 deferral burn-down triage)

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; cited paths 1/1 present; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-OM-2026-08-24 — Operating-model obligations (all eight stations)

- source_spec: cross-cutting (pyforge-unifying-strategy Grounding Q1–Q8; steward SCP operating-model, §6 revisited)
  summary: Estate OM + CAP-18: shared hook-spec in pyforge-core; Warden Epic 9 is the PR-gate retrofit; this station extracts one process hook spec (today's backend = default plugin).
  owner: station planning (this file) + steward (Canopy FRs) + warden (PR-gate hook specs)
  status: closed
  resolution: Operator ruling 2026-10-03 (deferral burn-down Phase 3): close -- The open question actually belongs to the following `## DW-OM-2026-08-24` operating-model row; DW-CANOPY itself is already resolved. Doctor already extracted its own process hook specs in Story 17.1, and both conditions in the row's close_when are now met: steward S-32.1 is done and doctor S-17.1 is done, with findings kept out of any PR verdict. Close DW-OM in doctor's ledger as resolved.
  verified: 2026-10-03 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/hooks.py:1-26 defines GATHER_HOOK_SPEC `pyforge.doctor.gather` and PRESCRIBE_HOOK_SPEC `pyforge.doctor.prescribe` (owner doctor) on pyforge.core.hooks, and its docstring states the plugins never call publish_verdict. spec-17-1-extract-gather-prescribe-source-plugins.md has status done, and DW-FRR-17-1 records it landed on origin/main. The steward sprint-status-ledger.yaml:116 reads `32-1-shared-hook-spec-and-plugin-registration-in-pyforge-core: done` and :384 reads epic-32 done. DW-OM's close_when (in the input ledger_block) names exactly steward S-32.1 and doctor S-17.1.
  severity: low
  verified: 2026-10-01 — NEEDS-DECISION — No location/evidence recorded in the ledger entry itself; source_spec is a cross-cutting Grounding doc reference, not a code path. Could not find any doctor-owned 'process hook spec' artifact distinct from the existing sources/ modules to compare against. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)
  decision: Should pyforge-doctor extract its own shared process-hook spec (aligned with pyforge-core's shared hook-spec and Warden Epic 9's PR-gate retrofit), and if so, on what timeline? This is a station-scoping/roadmap call, not a code defect.
  recorded: 2026-08-24
  close_when: steward S-32.1 done; doctor S-17.1 done (gather/prescribe plugins; findings not a second PR gate); no competing CI verdict

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-17-1: Live hygiene true-positive test fails because the cited herald fixture is now referenced by spec-9-2; not caused by 17.1.

- source_spec: `planning-artifacts/specs/spec-17-1-extract-gather-prescribe-source-plugins.md`
  summary: Live hygiene true-positive test fails because the cited herald fixture is now referenced by spec-9-2; not caused by 17.1.
  evidence: pyforge-doctor-test: test_live_repo_gather_surfaces_at_least_one_true_positive_naming_a_non_warden_station asserts the fixture is unreferenced; spec-9-2 now names it. Unrelated to hooks.py / diagnose plugin wiring.
  location: src/shared/packages/pyforge-doctor/tests/unit/test_sources_hygiene.py
  origin: spec-deferred e13fc6bf3d85 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-28 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-10-01 — Ran `pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_hygiene.py::test_live_repo_gather_surfaces_at_least_one_true_positive_naming_a_non_warden_station -q` -- 1 passed. Also `git grep -l --fixed-strings on the herald fixture's basename (deckcraft-board-epics-displaced-2026-08-08, JSON; spelled out in full only in the test, which this line must not become a second reference to)` finds no reference outside the test file itself, so the fixture is unreferenced again and the test's own pre-check (test_sources_hygiene.py:407-431) no longer trips.
  verified: 2026-10-01 — RESOLVED — evidence in resolution. (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-18-2: Existing doctor check 5s budget test flakes on cold worktree starts and is not caused by this portal slice.

- source_spec: `planning-artifacts/specs/spec-18-2-first-portal-slice-fleet-pulse.md`
  summary: Existing doctor check 5s budget test flakes on cold worktree starts and is not caused by this portal slice.
  evidence: Full suite 1287 passed + 1 skipped + 1 failed on test_doctor_check_completes_within_the_five_second_budget (7.8s / 15.9s). Story 18.1 recorded the same flake. New 18.2 tests 7/7 passed.
  location: src/shared/packages/pyforge-doctor/tests/unit/test_check_speed_budget.py
  origin: spec-deferred 2bb5888a6493 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-28 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/tests/unit/test_check_speed_budget.py:38-48 still measures 3 real, unmocked iterations of `doctor check` against this monorepo's own root with a hard 5.0s budget and no retry -- inherently timing-sensitive on a cold/loaded machine. (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  resolution: 2026-10-04 — story 41.4 — Same fix as DW-FU-6-6-8: an untimed warm-up absorbs the cold-worktree start, and five timed runs are judged by their median; budget unchanged at 5.0s (measured 2026-10-04: about 1.8s a run).
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/tests/unit/test_check_speed_budget.py:49` and `src/shared/packages/pyforge-doctor/tests/unit/test_check_speed_budget.py:85`; `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` exit 0.

### DW-FU-8-5: The normalized-summary exemption could in principle mask two genuinely distinct findings that happen to share byte-identical normalized `summary:` text.

- source_spec: `planning-artifacts/specs/spec-8-5-the-detector-recognizes-content-that-already-reached-the-ledger-by-another-path.md`
  summary: The normalized-summary exemption could in principle mask two genuinely distinct findings that happen to share byte-identical normalized `summary:` text.
  evidence: Review-pass finding (2026-08-28): acknowledged as the same accepted tradeoff the write- side `deferred_work_promote.py` guard it mirrors already makes -- confirmed byte-identical `_normalize_summary` logic between the two files. Not a new defect this story introduces; full fuzzy/near-duplicate matching is explicitly out of scope, same rationale as the original write-side guard.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py (_tier3_entry_already_promoted)
  origin: spec-deferred c7670f9c0848 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-28 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  resolution: 2026-10-01 — by design: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:3745 (_normalize_summary) and :3805 (_tier3_entry_already_promoted, using it at :3857) confirmed byte-identical in approach to scripts/deferred_work_promote.py:155/380's own _normalize_summary -- both are normalized (casefold + whitespace-collapse), not fuzzy, duplicate detectors.
  verified: 2026-10-01 — BY-DESIGN — evidence in resolution. (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-1-2: `doctor.sources.warden`'s `_INSTALL_HINT` message tells the operator to `` `pip install pyforge-doctor[gate]` `` even though this whole monorepo is conda/pixi-distributed and `pyforge-warden` is not published to PyPI — the pip instruction is not directly actionable here.

- source_spec: `_bmad-output/implementation-artifacts/spec-1-2-wrap-wardens-engine-availability-self-check.md`
  summary: `doctor.sources.warden`'s `_INSTALL_HINT` message tells the operator to `` `pip install pyforge-doctor[gate]` `` even though this whole monorepo is conda/pixi-distributed and `pyforge-warden` is not published to PyPI — the pip instruction is not directly actionable here.
  evidence: Deliberately mirrors `pyforge.atlas.pipelines.universal_sbom.gate`'s own identical `INSTALL_HINT` phrasing (`"pip install pyforge-atlas[gate]" (or add pyforge-warden to the environment)`) verbatim, per this story's own Design Notes — a pre-existing convention this story faithfully carried forward, not something introduced fresh here. A fix (e.g. naming the actual `pixi install -e pyforge-doctor` / conda-appropriate remediation) belongs in a shared cross-package pass touching both `pyforge-atlas` and `pyforge-doctor`'s hint text together, not a unilateral deviation in this story alone.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  severity: low
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/warden.py:44-48 still says '(`pip install pyforge-doctor[gate]`) or add pyforge-warden to the environment', and src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/universal_sbom/gate.py:73-76 has the same pip wording. The live `doctor check` under -e pyforge-guild prints exactly this hint. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-1-2-wrap-wardens-engine-availability-self-check.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  resolution: 2026-10-04 — story 41.4 — `_INSTALL_HINT` names the pixi environments that carry warden (`pixi run -e pyforge-doctor doctor check`, or `-e pyforge-guild`) instead of `pip install pyforge-doctor[gate]`.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/warden.py:44`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_warden.py:144` (asserts the pixi hint at `src/shared/packages/pyforge-doctor/tests/unit/test_sources_warden.py:166` and no pip).

### DW-FU-1-2-2: `test_no_warden_import.py`'s and `test_sources_warden_no_subprocess.py`'s AST guards are best-effort static scans (matching the explicitly-stated bounds of their sibling `test_read_only_guard.py`) — after this pass's fix for the `from pyforge import warden` bypass, a more convoluted bypass remains theoretically open: a bare `import pyforge.warden` (not currently flagged, since nothing is usable from it without a further attribute-access) followed later by a deep attribute chain (e.g. `pyforge.warden.models.SomeClass`) reaching a non-`engines` submodule would evade both the no-warden-import exemption boundary and the non-engines-submodule check, since neither guard tracks name bindings across subsequent `ast.Attribute` chains.

- source_spec: `_bmad-output/implementation-artifacts/spec-1-2-wrap-wardens-engine-availability-self-check.md`
  summary: `test_no_warden_import.py`'s and `test_sources_warden_no_subprocess.py`'s AST guards are best-effort static scans (matching the explicitly-stated bounds of their sibling `test_read_only_guard.py`) — after this pass's fix for the `from pyforge import warden` bypass, a more convoluted bypass remains theoretically open: a bare `import pyforge.warden` (not currently flagged, since nothing is usable from it without a further attribute-access) followed later by a deep attribute chain (e.g. `pyforge.warden.models.SomeClass`) reaching a non-`engines` submodule would evade both the no-warden-import exemption boundary and the non-engines-submodule check, since neither guard tracks name bindings across subsequent `ast.Attribute` chains.
  evidence: Confirmed by inspection of both guards' current logic — the `ast.Import` branch for a bare `pyforge.warden` deliberately treats it as a non-violation (see the comment in `_non_engines_warden_submodule_violations`), and there is no follow-on attribute-chain tracker in either file. Consistent with this codebase's own accepted, explicitly-documented convention that these meta-tests are "best-effort STATIC" checks where "dynamic dispatch (`getattr`) or an indirection through a helper function is out of scope" (`test_read_only_guard.py`'s own stated bounds) — closing it fully would require a data-flow analysis beyond what any sibling guard in this package attempts, so it is deferred rather than patched unilaterally in this story.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  severity: low
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/tests/meta/test_no_warden_import.py:69-93 flags `import pyforge.warden` in every module except sources/warden.py. In sources/warden.py, test_sources_warden_no_subprocess.py:215-224 (an exact import-surface allowlist, :168-175) rejects a bare `import pyforge.warden`. But `import pyforge.warden.engines` is sanctioned (:173, and :124-127 skip it), and neither guard tracks ast.Attribute chains, so `import pyforge.warden.engines` followed by `pyforge.warden.models.X` would evade both. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-1-2-wrap-wardens-engine-availability-self-check.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  resolution: 2026-10-04 — story 41.4 — Both guards resolve `ast.Attribute` chains rooted at `pyforge`: outside `sources/warden.py` any `pyforge.warden...` chain is a violation (it needs no warden import, since `pyforge` is a shared namespace), and in `sources/warden.py` a chain past `engines`, or past `engines.run_doctor_checks`, is a violation.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/tests/meta/test_no_warden_import.py:107` and `src/shared/packages/pyforge-doctor/tests/meta/test_sources_warden_no_subprocess.py:172`; pinned by `src/shared/packages/pyforge-doctor/tests/meta/test_no_warden_import.py:154` and `src/shared/packages/pyforge-doctor/tests/meta/test_sources_warden_no_subprocess.py:379`.

### DW-FU-1-2-3: Warden's ok-with-caveat self-check states (e.g. "EPSS feed present but stale", "operating air-gapped") flatten to plain `DoctorStatus.OK` through `gather()`'s spec-mandated binary `ok`→OK/FAIL mapping, so `DoctorStatus.WARN` is unreachable from `Source.WARDEN_DOCTOR` and a JSON consumer filtering `status != "ok"` never sees those caveats — Story 1.3's tri-state/WARN work should decide whether specific warden check shapes deserve WARN promotion before the report contract hardens further.

- source_spec: `_bmad-output/implementation-artifacts/spec-1-2-wrap-wardens-engine-availability-self-check.md`
  summary: Warden's ok-with-caveat self-check states (e.g. "EPSS feed present but stale", "operating air-gapped") flatten to plain `DoctorStatus.OK` through `gather()`'s spec-mandated binary `ok`→OK/FAIL mapping, so `DoctorStatus.WARN` is unreachable from `Source.WARDEN_DOCTOR` and a JSON consumer filtering `status != "ok"` never sees those caveats — Story 1.3's tri-state/WARN work should decide whether specific warden check shapes deserve WARN promotion before the report contract hardens further.
  evidence: `pyforge.warden.engines._doctor_check_feed` (engines.py ~lines 687–695) encodes stale-optional-feed and air-gapped conditions as `ok=True` with the consequence only in message text — a pre-existing coarseness of warden's own `DoctorCheck.ok: bool`, faithfully mirrored (not introduced) by this story's spec-mandated 1:1 binary mapping (epics AC4 and the spec's I/O matrix both mandate OK-or-FAIL). Doctor loses no information a warden CLI user would have had (message text is preserved verbatim), so this is a cross-story design decision for the WARN tier, not a defect in this story's code.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: closed
  resolution: Operator ruling 2026-10-03 (deferral burn-down Phase 3): close -- This is by design, and warden owns the contract. Warden's DoctorCheck deliberately treats an absent optional feed (air-gapped) as the expected default, and it already promoted the one stale case that matters, the KEV feed whose gate is on by default, to ok=False. Stale EPSS and endoflife feeds stay informational because no default gate reads them; mapping them to WARN in doctor would mean matching message strings against the 1:1 AD-1 mapping, and doctor loses no information today.
  verified: 2026-10-03 — pyforge-warden src/shared/packages/pyforge-warden/src/pyforge/warden/engines.py:487-504 (DoctorCheck docstring: ok=True covers a healthy check and an absent optional feed, the 'expected default posture, never a failure'; ok=False is reserved for genuine operability problems, including stale KEV). :590-613 and :655-659 show stale_is_problem makes a stale KEV feed ok=False while EPSS and endoflife keep the informational ok=True. Doctor's sources/warden.py:95 still maps `check.ok is True` to OK and everything else to FAIL, carrying the message verbatim. DoctorStatus.WARN exists (models.py:38-43), but nothing on warden's side marks a caveat as warn-worthy.
  severity: low
  verified: 2026-10-01 — NEEDS-DECISION — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/warden.py:88-102 (:95) still maps `check.ok is True` to OK and everything else to FAIL. pyforge-warden engines.py:488-500 (DoctorCheck) is still `ok: bool`, with the caveats only in the message (air-gapped :618, present-but-stale :659). The live `doctor check` shows kev-feed, epss-feed and endoflife-feed as `ok -- operating air-gapped ...`. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)
  decision: Should warden's ok-with-caveat self-check states (stale optional feed, operating air-gapped) surface as WARN in doctor, which needs a tri-state field on warden's DoctorCheck contract, or is OK-with-message the intended contract?

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-1-2-wrap-wardens-engine-availability-self-check.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-1-3: `checks.registry.gather_one("engines", name, target)` returns `None` when `sources.warden.gather()` degrades to its single "pyforge-warden" sentinel `Finding` (warden absent/unimportable/`run_doctor_checks` raising) instead of surfacing that sentinel's own failure reason — an operator running one named check in isolation while the whole category is broken gets nothing telling them why, even though running the full `--engines` suite unfiltered would show it. Story 1.5's CLI wiring should decide whether a single-check request should surface the category-level failure instead of a bare "not found."

- source_spec: `_bmad-output/implementation-artifacts/spec-1-3-tri-state-individually-addressable-checks.md`
  summary: `checks.registry.gather_one("engines", name, target)` returns `None` when `sources.warden.gather()` degrades to its single "pyforge-warden" sentinel `Finding` (warden absent/unimportable/`run_doctor_checks` raising) instead of surfacing that sentinel's own failure reason — an operator running one named check in isolation while the whole category is broken gets nothing telling them why, even though running the full `--engines` suite unfiltered would show it. Story 1.5's CLI wiring should decide whether a single-check request should surface the category-level failure instead of a bare "not found."
  evidence: `gather_one` is spec-mandated (AC3, this spec's Always clause: "never a separate/duplicated lookup path") to be a literal filter over `sources.warden.gather(target)`'s full result — when that result degrades to one `Finding(check="pyforge-warden", ...)`, filtering by any other name legitimately finds nothing, so `None` is the behaviorally-correct output of the documented filter semantics, not a bug in this story's code. `test_gather_one_returns_none_when_gather_degrades_to_sentinel_finding` pins this exact behavior. Whether "not found" should be distinguishable from "category failed to run" is a CLI-facing UX decision that belongs to whichever story actually renders `gather_one`'s result to an operator (Story 1.5), not a retroactive change to this story's filter semantics.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  severity: low
  resolution: 2026-10-01 — Story 1.5 decided and implemented it: src/shared/packages/pyforge-doctor/src/pyforge/doctor/__main__.py:598-623 (_gather_engines) turns gather_one's None for a validated engines name into one synthetic FAIL Finding naming the degradation, never a bare 'not found'. Pinned by tests/unit/test_cli_check.py::test_degraded_engines_category_named_check_renders_one_synthetic_fail (as cited in DW-FU-1-5).
  verified: 2026-10-01 — RESOLVED — evidence in resolution. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-1-3-tri-state-individually-addressable-checks.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-1-3-2: The complement of the previous spec-1-3 entry — `checks.registry`'s addressable-name set and listed-name set disagree in the OTHER direction too: `gather_one("engines", "pyforge-warden", target)` returns the degradation-sentinel `Finding`, a check name `list_checks()` never advertises, so Story 1.5's CLI wiring must decide whether `--engines <name>` validates names against the catalog (making the one name that explains a broken category unreachable) or passes any name through (making `pyforge-warden` an undocumented magic name that only "works" when the environment is broken).

- source_spec: `_bmad-output/implementation-artifacts/spec-1-3-tri-state-individually-addressable-checks.md`
  summary: The complement of the previous spec-1-3 entry — `checks.registry`'s addressable-name set and listed-name set disagree in the OTHER direction too: `gather_one("engines", "pyforge-warden", target)` returns the degradation-sentinel `Finding`, a check name `list_checks()` never advertises, so Story 1.5's CLI wiring must decide whether `--engines <name>` validates names against the catalog (making the one name that explains a broken category unreachable) or passes any name through (making `pyforge-warden` an undocumented magic name that only "works" when the environment is broken).
  evidence: Pinned by `test_gather_one_can_address_the_degradation_sentinel_by_name` (added this pass) and independently confirmed by both review subagents against the live worktree. Both halves of the asymmetry are behaviorally correct today: the sentinel `Finding(check="pyforge-warden")` is `sources.warden.gather()`'s spec-mandated degradation shape (Story 1.2), and `gather_one` is spec-mandated (AC3 filter semantics; the Always clause's "never a separate/duplicated lookup path") to return it verbatim when asked for by name. The open question is CLI exposure/validation policy, owned by whichever story renders these results to an operator (Story 1.5) — not a change to this story's filter semantics.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  severity: low
  resolution: 2026-10-01 — Story 1.5: src/shared/packages/pyforge-doctor/src/pyforge/doctor/__main__.py:345-390 validates `--engines NAME`/`--env NAME` against registry.list_checks(category=...) at parse time (check_parser.error, exit 2), so the uncataloged sentinel names ('pyforge-warden', 'env-hygiene') cannot be requested.
  verified: 2026-10-01 — RESOLVED — evidence in resolution. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-1-3-tri-state-individually-addressable-checks.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-1-4: Three v1 scope limits remain in `checks.env_hygiene` after the review pass's patches (branch-blindness, substring-token, ternary-false-positive, import-aliasing, AugAssign, chained-assignment, and onerror/entry-cap-signal gaps were all fixed in this same pass — this entry covers what's still deliberately out of scope, not what shipped broken): (a) detection is DIRECT-EXPRESSION ONLY — no intermediate-variable tracking (`token = os.environ.get(...); headers["X"] = token`) and no dict-literal-construction tracking (`headers = {"k": os.environ.get(...)}`, `return {"k": token}`), so real repo shapes like `dependency-checker.py`'s `return {"X-JFrog-Art-Api": api_key}` and `gemini_server.py`'s `headers = {"x-goog-api-key": ...}` are invisible to this scanner; (b) guard recognition is `if`/`elif` STATEMENTS ONLY — a host check expressed as a ternary (`ast.IfExp`) condition or a `match`/`case` dispatch is not recognized as suppressing, so e.g. `headers["X"] = os.environ.get("Y") if host == "safe" else None` still produces a WARN despite being host-scoped; (c) `checks.registry.gather_one`'s `next(...)`-based filter (Story 1.3's established contract, mirrored exactly for the new "env" dispatch branch) silently returns only the FIRST matching `Finding` for a given `check` name — CONFIRMED live today (not merely a future risk): a target directory with two or more separately-matching files each produces a `Finding` under the same `check="unconditional-credential-injection"` name, and `gather_one("env", ..., target)` only ever surfaces the first.

- source_spec: `_bmad-output/implementation-artifacts/spec-1-4-credential-environment-hygiene-check.md`
  summary: Three v1 scope limits remain in `checks.env_hygiene` after the review pass's patches (branch-blindness, substring-token, ternary-false-positive, import-aliasing, AugAssign, chained-assignment, and onerror/entry-cap-signal gaps were all fixed in this same pass — this entry covers what's still deliberately out of scope, not what shipped broken): (a) detection is DIRECT-EXPRESSION ONLY — no intermediate-variable tracking (`token = os.environ.get(...); headers["X"] = token`) and no dict-literal-construction tracking (`headers = {"k": os.environ.get(...)}`, `return {"k": token}`), so real repo shapes like `dependency-checker.py`'s `return {"X-JFrog-Art-Api": api_key}` and `gemini_server.py`'s `headers = {"x-goog-api-key": ...}` are invisible to this scanner; (b) guard recognition is `if`/`elif` STATEMENTS ONLY — a host check expressed as a ternary (`ast.IfExp`) condition or a `match`/`case` dispatch is not recognized as suppressing, so e.g. `headers["X"] = os.environ.get("Y") if host == "safe" else None` still produces a WARN despite being host-scoped; (c) `checks.registry.gather_one`'s `next(...)`-based filter (Story 1.3's established contract, mirrored exactly for the new "env" dispatch branch) silently returns only the FIRST matching `Finding` for a given `check` name — CONFIRMED live today (not merely a future risk): a target directory with two or more separately-matching files each produces a `Finding` under the same `check="unconditional-credential-injection"` name, and `gather_one("env", ..., target)` only ever surfaces the first.
  evidence: (a) and (b) are named explicitly in the story spec's Design Notes/Design Decisions and the module's own docstring (the generalization-boundary decision cites the two real-repo dict-literal shapes by name and states they are "NOT required by any AC ... deliberately out of v1 scope, not chased speculatively"; the if/elif-only guard boundary is stated directly in `env_hygiene.py`'s module docstring after the review pass). (c) is inherited, unmodified `gather_one` filter semantics from Story 1.3 (see that story's own two deferred-work entries above on the same `next(...)` filter), now also governing the "env" category via the mirrored dispatch branch — confirmed reproducible by construction (two files, each with one direct-injection match, same target) during this pass's adversarial review. Noted here for Story 1.5's CLI-wiring pass to weigh, per the spec's own Task 6 instruction — not a defect in this story's implementation.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  severity: low
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/checks/env_hygiene.py:53-64 (module docstring) still states that guard recognition covers if/elif statements only (no ternary IfExp condition, no match/case) and that statement-flow guards are not recognized. Item (a) was partly closed on 2026-09-07 (1f5dc39767: intermediate-variable tracking, plus a dict literal assigned to a header-named variable), but the bare `return {...}` dict literal stays deliberately undetected. Item (c), gather_one's first-match `next(...)` filter at checks/registry.py:138-147, is unchanged. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-1-4-credential-environment-hygiene-check.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-09-07 — partially resolved — pyforge-doctor CI/hygiene sweep. Item (a)'s intermediate-variable gap is fully closed: `checks/env_hygiene.py`'s `_CredentialInjectionVisitor` now tracks a function-scoped `name = <credential-bearing-expr>` map (`_track_credential_var`/`_credential_vars`) and `_direct_env_read` resolves a later bare-`Name` reference against it, transitively. Item (a)'s dict-literal gap is PARTIALLY closed: a dict literal assigned to a bare header-shaped `Name` target (`headers = {"k": os.environ.get(...)}`, `_header_dict_literal_name`) is now caught -- confirmed live against `gemini_server.py`'s exact shape. A bare `return {...}` dict literal with no header-named variable at all (`dependency-checker.py`'s `return {"X-JFrog-Art-Api": api_key}`) is DELIBERATELY still not caught: implementing it and scoping detection to a header-named enclosing function was tried and reverted during this pass after it live-reproduced 5 NEW false positives against this repo's own already-safe, early-return-guarded real scripts (`dependency-checker.py`, `github_version_checker.py`, `scan_project.py`), breaking `test_gather_golden_fixture_finds_no_injection_in_the_real_cfe_scripts` — that shape is entangled with DW-FU-1-4-2's own still-open item (a) (statement-flow guard recognition) and cannot be closed correctly without it. Items (b) (ternary/match-case guard recognition) and (c) (`gather_one`'s first-match-only filter, a frozen Story 1.3 contract) are UNTOUCHED, still open. Closing this fix also newly surfaced two PRE-EXISTING, previously-invisible real host-scoping gaps in `github_version_checker.py:68` (`GITHUB_TOKEN`) and `scan_project.py:1898` (`OCI_REGISTRY_TOKEN`) -- genuine findings the intermediate-variable fix correctly reveals, not caused by it; fixing those two conda-forge-expert scripts is out of pyforge-doctor's own scope, so the golden-fixture test now pins them by exact (file, line, var) as known-pre-existing rather than asserting the whole scripts directory is clean. 7 new regression tests added (`test_gather_intermediate_variable_*`, `test_gather_dict_literal_*`); full env_hygiene suite green (51 passed); full doctor suite still green (see closeout entries below). Evidence: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/checks/env_hygiene.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_checks_env_hygiene.py`.
  resolution: 2026-10-04 — story 41.4 — `checks.env_hygiene` flags a `return {...}` dict literal with a header-like key (`visit_Return`), walks only the unguarded branch of a host-scoped ternary, and treats `match` on a host value as a guard for refutable cases (`visit_Match`).
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/checks/env_hygiene.py:786`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/checks/env_hygiene.py:403` and `src/shared/packages/pyforge-doctor/src/pyforge/doctor/checks/env_hygiene.py:680`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_checks_env_hygiene.py:1396`, `src/shared/packages/pyforge-doctor/tests/unit/test_checks_env_hygiene.py:1348` and `src/shared/packages/pyforge-doctor/tests/unit/test_checks_env_hygiene.py:1366`.

### DW-FU-1-4-2: Residual guard-recognition scope limits in `checks.env_hygiene` after the follow-up review pass (2026-07-31), which fixed the negated-guard polarity gap for pure-negation tests and split the incomplete-scan sentinel onto its own check name: (a) STATEMENT-FLOW guards are not recognized — the early-return idiom (`if host != safe: return` followed by an unguarded `headers[...] = os.environ.get(...)`), the dominant Python guard-clause style and the most plausible shape of any *remediated* `_http.py`, still produces a WARN false positive; suppressing it requires tracking which preceding sibling `if` bodies unconditionally return/raise, a statement-flow analysis beyond v1's enclosing-guard model. (b) Polarity resolution covers ONLY a pure-negation `ast.Compare` (every op `!=`/`not in`/`is not`) — negation expressed as `not host_ok(h)` or a `BoolOp` over negated compares conservatively suppresses its TRUE branch, so an inverse-condition leak written through those forms remains invisible; deciding those requires knowing whether the compared set is an allowlist or denylist, which is statically undecidable. (c) The incomplete-scan sentinel now carries its own never-cataloged check name (`env_hygiene.SCAN_INCOMPLETE_CHECK_NAME == "env-hygiene"`, mirroring engines' `"pyforge-warden"` sentinel), so the existing spec-1-3 ledger question — should a CLI validate check names against the catalog or pass unknown names through — now applies to a second category and should be answered once for both in Story 1.5.

- source_spec: `_bmad-output/implementation-artifacts/spec-1-4-credential-environment-hygiene-check.md`
  summary: Residual guard-recognition scope limits in `checks.env_hygiene` after the follow-up review pass (2026-07-31), which fixed the negated-guard polarity gap for pure-negation tests and split the incomplete-scan sentinel onto its own check name: (a) STATEMENT-FLOW guards are not recognized — the early-return idiom (`if host != safe: return` followed by an unguarded `headers[...] = os.environ.get(...)`), the dominant Python guard-clause style and the most plausible shape of any *remediated* `_http.py`, still produces a WARN false positive; suppressing it requires tracking which preceding sibling `if` bodies unconditionally return/raise, a statement-flow analysis beyond v1's enclosing-guard model. (b) Polarity resolution covers ONLY a pure-negation `ast.Compare` (every op `!=`/`not in`/`is not`) — negation expressed as `not host_ok(h)` or a `BoolOp` over negated compares conservatively suppresses its TRUE branch, so an inverse-condition leak written through those forms remains invisible; deciding those requires knowing whether the compared set is an allowlist or denylist, which is statically undecidable. (c) The incomplete-scan sentinel now carries its own never-cataloged check name (`env_hygiene.SCAN_INCOMPLETE_CHECK_NAME == "env-hygiene"`, mirroring engines' `"pyforge-warden"` sentinel), so the existing spec-1-3 ledger question — should a CLI validate check names against the catalog or pass unknown names through — now applies to a second category and should be answered once for both in Story 1.5.
  evidence: (a) and (b) were independently confirmed live by both review subagents in this pass (the early-return shape is flagged today; `if host != x: headers[...] = env` was silently suppressed until this pass's patch narrowed suppression to non-negated tests — the narrowing deliberately stops at pure-negation Compares, boundary stated in the module docstring). (c) is this pass's own sentinel-split patch, pinned by `test_gather_one_env_can_address_the_incomplete_sentinel_by_name`; the engines-side half of the same CLI question is already ledgered under spec-1-3 above. All three are deliberate, documented v1 boundaries of this story's new detector — recorded for the v2-detector / Story 1.5 passes to weigh, not shipped defects.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  severity: low
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/checks/env_hygiene.py:58-64 (docstring) and :559-607 (visit_If/_guards): there is still no early-return statement-flow guard tracking, and polarity is resolved only for a pure-negation ast.Compare (:497-503). `not host_ok(h)`/BoolOp negation still suppresses conservatively. Item (c), sentinel-name validation, was settled by Story 1.5 (__main__.py:345-390 validates names; the sentinel cannot be requested). Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-1-4-credential-environment-hygiene-check.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-09-07 — still-open — re-read against live code during the same pyforge-doctor CI/hygiene sweep that resolved DW-FU-1-4's intermediate-variable/dict-literal items (a different sub-gap of the same story). Items (a), (b), (c) here are all UNTOUCHED by that fix and remain genuinely open: `checks/env_hygiene.py` still has no statement-flow (early-return) guard tracking, still resolves polarity only for a pure-negation `ast.Compare`, and the sentinel-name-validation question (c) is unaddressed. Confirmed still-live: attempting to add `return`-statement dict-literal detection during this pass required exactly the statement-flow analysis item (a) describes, and its absence live-reproduced 5 new false positives against this repo's own early-return-guarded scripts (`dependency-checker.py`, `github_version_checker.py`, `scan_project.py`) — direct, current-code confirmation that item (a)'s gap is real and load-bearing, not stale. No code change made for this entry.
  resolution: 2026-10-04 — story 41.4 — `checks.env_hygiene` recognises an early-exit guard clause (an `if` on a host predicate whose taken branch always returns, raises, continues or breaks) as guarding the rest of its block, and resolves `not f(h)` and `BoolOp` polarity (`_host_test_is_positive`).
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/checks/env_hygiene.py:575`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/checks/env_hygiene.py:696` and `src/shared/packages/pyforge-doctor/src/pyforge/doctor/checks/env_hygiene.py:542`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_checks_env_hygiene.py:1207`, `src/shared/packages/pyforge-doctor/tests/unit/test_checks_env_hygiene.py:1295` and `src/shared/packages/pyforge-doctor/tests/unit/test_checks_env_hygiene.py:1323`.

### DW-FU-1-5: This story closes both "Story 1.5 CLI-wiring decision" items the spec-1-3/spec-1-4 ledger entries above deferred: (1) `--engines NAME`/`--env NAME` VALIDATE the name against `registry.list_checks(category=...)` at parse time (`check_parser.error(...)`, exit 2) rather than passing it through to `gather_one` — a degradation-sentinel name (`"pyforge-warden"`, `env_hygiene.SCAN_INCOMPLETE_CHECK_NAME == "env-hygiene"`) is therefore never directly requestable, since neither is ever cataloged; (2) `gather_one`'s `None` result for an (already-validated) name is handled CATEGORY-AWARE, not uniformly: for "engines" it renders one synthetic FAIL `Finding` naming the degradation (warden's `gather` is all-or-nothing, so `None` there can only mean total degradation) — never a bare "not found"; for "env" it renders zero Findings (its `gather` is additive, so `None` there is the ordinary "clean, no match" outcome, not a degradation). Two residual boundaries were weighed and deliberately left unresolved, carried forward rather than fixed: (a) `checks.registry.gather_one`'s `next(...)`-based first-match-only filter (flagged by the spec-1-4 entry above) still surfaces only the FIRST `Finding` for a given check name when multiple files under "env" match the same check — fixing it means redesigning `gather_one`'s frozen filter semantics (a Story 1.3 contract this story is expressly forbidden from touching), so it is carried forward unfixed, not a regression introduced here; (b) single-name `--env NAME` filtering structurally CANNOT surface `env_hygiene`'s incomplete-scan sentinel (`SCAN_INCOMPLETE_CHECK_NAME`, a different, non-requested check name) — even when a scan is genuinely incomplete (entry cap hit, unreadable subdirectory) alongside a real match on the requested name, `gather_one`'s filter only ever returns the one `Finding` whose `check` equals the requested NAME, silently dropping the incompleteness signal that an unfiltered `--env` (no name) run would show. This is a structural consequence of the filter contract Story 1.3 already froze, not a new defect — documented here as a v1 CLI-exposure boundary, not fixed.

- source_spec: `_bmad-output/implementation-artifacts/spec-1-5-doctor-check-cli-wiring-json-and-the-speed-budget.md`
  summary: This story closes both "Story 1.5 CLI-wiring decision" items the spec-1-3/spec-1-4 ledger entries above deferred: (1) `--engines NAME`/`--env NAME` VALIDATE the name against `registry.list_checks(category=...)` at parse time (`check_parser.error(...)`, exit 2) rather than passing it through to `gather_one` — a degradation-sentinel name (`"pyforge-warden"`, `env_hygiene.SCAN_INCOMPLETE_CHECK_NAME == "env-hygiene"`) is therefore never directly requestable, since neither is ever cataloged; (2) `gather_one`'s `None` result for an (already-validated) name is handled CATEGORY-AWARE, not uniformly: for "engines" it renders one synthetic FAIL `Finding` naming the degradation (warden's `gather` is all-or-nothing, so `None` there can only mean total degradation) — never a bare "not found"; for "env" it renders zero Findings (its `gather` is additive, so `None` there is the ordinary "clean, no match" outcome, not a degradation). Two residual boundaries were weighed and deliberately left unresolved, carried forward rather than fixed: (a) `checks.registry.gather_one`'s `next(...)`-based first-match-only filter (flagged by the spec-1-4 entry above) still surfaces only the FIRST `Finding` for a given check name when multiple files under "env" match the same check — fixing it means redesigning `gather_one`'s frozen filter semantics (a Story 1.3 contract this story is expressly forbidden from touching), so it is carried forward unfixed, not a regression introduced here; (b) single-name `--env NAME` filtering structurally CANNOT surface `env_hygiene`'s incomplete-scan sentinel (`SCAN_INCOMPLETE_CHECK_NAME`, a different, non-requested check name) — even when a scan is genuinely incomplete (entry cap hit, unreadable subdirectory) alongside a real match on the requested name, `gather_one`'s filter only ever returns the one `Finding` whose `check` equals the requested NAME, silently dropping the incompleteness signal that an unfiltered `--env` (no name) run would show. This is a structural consequence of the filter contract Story 1.3 already froze, not a new defect — documented here as a v1 CLI-exposure boundary, not fixed.
  evidence: (1)/(2) are pinned by `tests/unit/test_cli_check.py`'s `test_unknown_engines_check_name_is_usage_error_never_reaches_gather`, `test_unknown_env_check_name_is_usage_error`, `test_degraded_engines_category_named_check_renders_one_synthetic_fail`, and `test_clean_env_named_check_reports_zero_findings_and_exits_zero` — all four green, plus the full 182-test suite (`pixi run --frozen -e pyforge-doctor pyforge-doctor-test`) passing, including the untouched meta-tests (`test_verdict_sole_ownership.py`, `test_no_warden_import.py`, `test_read_only_guard.py`). (a) is unchanged, inherited `gather_one` behavior; no test in this story exercises the multi-file case further, per the spec-1-4 entry's own "logged, not chased" disposition, now doubly confirmed unfixable from the CLI side without a Story 1.3 contract change. (b) was confirmed by direct reasoning over `_gather_env`'s filter call (`registry.gather_one("env", name, target)` — a `next((f for f in env_hygiene.gather(target) if f.check == name), None)` filter, per `registry.py`'s own docstring) plus the fact that `SCAN_INCOMPLETE_CHECK_NAME` is never in `registry.list_checks(category="env")`'s catalog, so it can never even be the requested NAME in the first place — an unfiltered `--env` (no name) run remains the only path that surfaces it, unchanged from Story 1.4.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  severity: medium
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/checks/registry.py:138-147 — gather_one is still `next((f for f in <gather>(target) if f.check == name), None)`: (a) it returns only the FIRST env Finding for a check name when several files match, and (b) `--env NAME` never surfaces env_hygiene's incomplete-scan sentinel (a different check name). __main__.py:626-638 (_gather_env) returns only that one Finding. Points (1) and (2) of the entry are implemented (__main__.py:345-390, 598-623). Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/implementation-artifacts/spec-1-5-doctor-check-cli-wiring-json-and-the-speed-budget.md, tests/unit/test_cli_check.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  resolution: 2026-10-04 — story 41.4 — `checks.registry.gather_one` returns a tuple of every Finding named NAME, plus its category's degradation sentinel (`SENTINEL_CHECK_NAMES`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/checks/registry.py:108`), so a multi-file `--env NAME` run reports each matching file and an incomplete scan can no longer read as clean.
  verified: 2026-10-04 — RESOLVED — the filter is at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/checks/registry.py:154`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_checks_env_hygiene.py:361` (`test_gather_one_env_returns_every_matching_file`), `src/shared/packages/pyforge-doctor/tests/unit/test_checks_registry.py:179` and `src/shared/packages/pyforge-doctor/tests/unit/test_cli_check.py:864` (`test_named_env_check_carries_the_incomplete_scan_sentinel`).

### DW-FU-1-5-2: The new NFR-4 benchmark (`tests/unit/test_check_speed_budget.py`) pins a 5-second budget (PRD SM-C1's own stated number, adopted verbatim) against a REAL, unmocked `doctor check` run over the whole monorepo — measured today at ~2.6-2.7s per iteration (dominated by `env_hygiene`'s AST walk over ~900 `.py` files), leaving roughly 2x headroom. That headroom is a function of the repo's current size, which this same repo's own conventions describe as actively, continuously growing (new recipes, new pyforge packages, new skill scripts) — the review pass's adversarial check confirmed the number is real but flagged the headroom as something to actively monitor, not a one-time calibration.

- source_spec: `_bmad-output/implementation-artifacts/spec-1-5-doctor-check-cli-wiring-json-and-the-speed-budget.md`
  summary: The new NFR-4 benchmark (`tests/unit/test_check_speed_budget.py`) pins a 5-second budget (PRD SM-C1's own stated number, adopted verbatim) against a REAL, unmocked `doctor check` run over the whole monorepo — measured today at ~2.6-2.7s per iteration (dominated by `env_hygiene`'s AST walk over ~900 `.py` files), leaving roughly 2x headroom. That headroom is a function of the repo's current size, which this same repo's own conventions describe as actively, continuously growing (new recipes, new pyforge packages, new skill scripts) — the review pass's adversarial check confirmed the number is real but flagged the headroom as something to actively monitor, not a one-time calibration.
  evidence: Live-measured during this review pass on the same worktree used for the spec's original Design Notes measurement (2.14s/2.37s/2.45s at spec-writing time; 2.6s-2.7s during this review pass, consistent with organic repo growth in the intervening commits). This is not a defect in the current implementation — the budget is real, documented, and traceable to the PRD rather than invented — but a future story (or a recurring housekeeping pass) should re-measure this benchmark's margin periodically and decide whether the 5s figure itself needs revisiting, or whether `env_hygiene`'s walk needs a performance pass (e.g. parallelizing file scans), well before the benchmark starts failing for real users.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: closed
  severity: low
  resolution: 2026-10-01 — by design: Re-measured 2026-09-30: `doctor check <repo-root>` under -e pyforge-doctor (full engines suite, 12 findings) takes 1.47s per iteration against the 5.0s budget (tests/unit/test_check_speed_budget.py:44-45, 48-82), about 3.4x headroom, better than the 2.6-2.7s at filing. env_hygiene's walk is bounded by _DISCOVERY_ENTRY_CAP = 50_000 (checks/env_hygiene.py:202), so scan time cannot grow without bound with repo size.
  verified: 2026-10-01 — BY-DESIGN — evidence in resolution. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/implementation-artifacts/spec-1-5-doctor-check-cli-wiring-json-and-the-speed-budget.md, tests/unit/test_check_speed_budget.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-1-5-3: An env-only run against a nonexistent/typo'd target false-greens — `doctor check /no/such/dir --env` prints `0 finding(s)` and exits 0, because `checks.env_hygiene._discover_python_files` treats a non-directory target as its documented EMPTY case (`if not target.is_dir(): return ...`, explicitly NOT the incomplete-scan sentinel), and Story 1.5's intent contract mandates forwarding `path` verbatim with no CLI pre-validation ("the gather functions already degrade safely on a bad path"). The default combined run does NOT false-green (warden's engines checks FAIL on the bad path, exit 2), so this needs the `--env`-only flow plus a typo'd path — but for a pre-flight tool whose one job is to never false-green, "safe degradation" and "reports clean" are not the same thing on that flow. Root cause is Story 1.4's deliberate documented-empty decision, not this story's wiring; candidate fixes are (a) env_hygiene emitting its `SCAN_INCOMPLETE_CHECK_NAME` sentinel (or a new not-a-directory WARN) for a non-dir target, or (b) revisiting the no-pre-validation contract clause with a warden-style `_resolve_scan_target` — both are frozen-surface or contract changes outside this story's authority.

- source_spec: `_bmad-output/implementation-artifacts/spec-1-5-doctor-check-cli-wiring-json-and-the-speed-budget.md`
  summary: An env-only run against a nonexistent/typo'd target false-greens — `doctor check /no/such/dir --env` prints `0 finding(s)` and exits 0, because `checks.env_hygiene._discover_python_files` treats a non-directory target as its documented EMPTY case (`if not target.is_dir(): return ...`, explicitly NOT the incomplete-scan sentinel), and Story 1.5's intent contract mandates forwarding `path` verbatim with no CLI pre-validation ("the gather functions already degrade safely on a bad path"). The default combined run does NOT false-green (warden's engines checks FAIL on the bad path, exit 2), so this needs the `--env`-only flow plus a typo'd path — but for a pre-flight tool whose one job is to never false-green, "safe degradation" and "reports clean" are not the same thing on that flow. Root cause is Story 1.4's deliberate documented-empty decision, not this story's wiring; candidate fixes are (a) env_hygiene emitting its `SCAN_INCOMPLETE_CHECK_NAME` sentinel (or a new not-a-directory WARN) for a non-dir target, or (b) revisiting the no-pre-validation contract clause with a warden-style `_resolve_scan_target` — both are frozen-surface or contract changes outside this story's authority.
  evidence: Live-reproduced by this pass's adversarial reviewer in the worktree env: `doctor check /definitely/not/a/real/path-xyz --env` → stdout `doctor check: 0 finding(s) -- 0 ok, 0 warn, 0 fail`, exit 0; `doctor check "" --env` additionally Path-normalizes `""` to `.` and silently scans the CWD (the exact empty-path hazard warden's `_resolve_scan_target` docstring names as its reason to exist). `env_hygiene.py`'s non-dir guard carries an explicit "documented empty case, not an incomplete scan" comment, confirming this is a deliberate pre-existing Story 1.4 boundary surfaced (not introduced) by the new CLI; the spec's Design Notes verified only "no exception", not "no false green".
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  severity: medium
  verified: 2026-10-01 — STANDS — Reproduced 2026-09-30: `pixi run --frozen -e pyforge-doctor python -m pyforge.doctor check /definitely/not/a/real/path-xyz --env` prints 'doctor check: 0 finding(s) -- 0 ok, 0 warn, 0 fail' and exits 0. src/shared/packages/pyforge-doctor/src/pyforge/doctor/checks/env_hygiene.py:225 `if not target.is_dir(): return [], False` (the documented empty case). The combined run on the same path exits 2 (warden FAILs). Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-1-5-doctor-check-cli-wiring-json-and-the-speed-budget.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  resolution: 2026-10-04 — story 41.4 — `env_hygiene.gather` on a target that is not a directory (a file, a typo, a missing path) returns one WARN under `SCAN_INCOMPLETE_CHECK_NAME` with `reason: not-a-directory`, so `doctor check <non-dir> --env` no longer prints `0 finding(s)` and exits 0.
  verified: 2026-10-04 — RESOLVED — the WARN is built at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/checks/env_hygiene.py:889`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_checks_env_hygiene.py:765`, `src/shared/packages/pyforge-doctor/tests/unit/test_checks_env_hygiene.py:506` and `src/shared/packages/pyforge-doctor/tests/unit/test_cli_check.py:879` (`test_env_check_on_a_non_directory_target_is_not_a_silent_green`).

### DW-FU-1-5-4: When a named `--engines NAME` check hits a degraded category, the specific degradation reason is computed and then discarded inside `registry.gather_one` — `sources.warden.gather` produces one of three deliberately distinct sentinel messages (warden absent vs. installed-but-unimportable vs. self-check crashed, per warden.py's module docstring), `gather_one` filters that sentinel out because its `check` name (`"pyforge-warden"`) never equals the requested NAME, and the CLI's synthetic FAIL Finding can therefore only say generically "absent, unimportable, or its self-check crashed; re-run `doctor check --engines` (no name)" — forcing the operator into a second multi-second gather to recover information the first call already had in hand. Fixing this requires `gather_one` (or a variant) to expose the sentinel alongside the `None`/filtered result, i.e. extending Story 1.3's frozen filter contract — the same contract two existing spec-1-3 ledger entries above already flag from other directions; a future registry-API story could resolve all three at once.

- source_spec: `_bmad-output/implementation-artifacts/spec-1-5-doctor-check-cli-wiring-json-and-the-speed-budget.md`
  summary: When a named `--engines NAME` check hits a degraded category, the specific degradation reason is computed and then discarded inside `registry.gather_one` — `sources.warden.gather` produces one of three deliberately distinct sentinel messages (warden absent vs. installed-but-unimportable vs. self-check crashed, per warden.py's module docstring), `gather_one` filters that sentinel out because its `check` name (`"pyforge-warden"`) never equals the requested NAME, and the CLI's synthetic FAIL Finding can therefore only say generically "absent, unimportable, or its self-check crashed; re-run `doctor check --engines` (no name)" — forcing the operator into a second multi-second gather to recover information the first call already had in hand. Fixing this requires `gather_one` (or a variant) to expose the sentinel alongside the `None`/filtered result, i.e. extending Story 1.3's frozen filter contract — the same contract two existing spec-1-3 ledger entries above already flag from other directions; a future registry-API story could resolve all three at once.
  evidence: Confirmed by inspection during this pass: `_gather_engines`'s `None` branch (spec-mandated: "never a second `gather` call") constructs its synthetic Finding from nothing but the requested name, while `warden_source.gather`'s three distinct sentinel messages (warden.py's ModuleNotFoundError / ImportError / `except Exception` branches) are demonstrably distinct and demonstrably unavailable at that point in the CLI. Behaviorally correct per the current spec (the intent contract explicitly mandates the generic synthetic-Finding + re-run-hint shape), so this is a UX-quality boundary of the frozen filter semantics, not a defect in this story's code.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  severity: low
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/__main__.py:607-623 — on a None from gather_one, _gather_engines builds its FAIL message from the requested name alone ('absent, unimportable, or its self-check crashed; re-run `doctor check --engines` (no name)'). sources/warden.py:81-85 and :102 compute three distinct sentinel messages, and registry.gather_one (:138-142) filters them away. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-1-5-doctor-check-cli-wiring-json-and-the-speed-budget.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  resolution: 2026-10-04 — story 41.4 — `gather_one` keeps warden's degradation sentinel (`sources.warden.SENTINEL_CHECK_NAME`), and `_gather_engines` quotes its message in the synthetic FAIL: "check NAME did not run -- the 'engines' category degraded: <warden's reason>".
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/__main__.py:607` and `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/warden.py:53`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_cli_check.py:439` (`test_degraded_engines_category_named_check_renders_one_synthetic_fail`).

### DW-FU-6-2: `Source.BEHIND_UPSTREAM` has no backing `gather()` implementation anywhere in `pyforge.doctor` — no code path ever produces a `Finding` tagged with it — so this story's new registry entry for it is metadata about a Source no instrument actually emits.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-2-a-source-registry-doctor-owns.md`
  summary: `Source.BEHIND_UPSTREAM` has no backing `gather()` implementation anywhere in `pyforge.doctor` — no code path ever produces a `Finding` tagged with it — so this story's new registry entry for it is metadata about a Source no instrument actually emits.
  evidence: `sources/atlas.py`'s `_VALID_AXES` is `{"staleness", "cve", "abandonment", "adoption"}` (4 axes only); the axis-to-Source map (`atlas.py:111-114`) sends `"abandonment"` to `{Source.FEEDSTOCK_HEALTH, Source.RELEASE_CADENCE}`, and no axis or any other module maps to `Source.BEHIND_UPSTREAM` — confirmed by a repo-wide grep for the string, which matches only the enum's own definition in `models.py` and this story's new `REGISTRY` entry in `sources/__init__.py`. Pre-existing since whichever Epic 2 story introduced the enum member (`AD-6 the five atlas Watch axes` per `models.py`'s own docstring names five, but only four axes were ever wired); surfaced incidentally by Story 6.2's `Source` <-> `REGISTRY` coherence test, which is the first code in the repo to make a concrete, testable claim about this Source. Not fixed here — `sources/atlas.py`'s `gather()` dispatch is outside this story's surface (`sources/__init__.py`, `models.py` (`Source`), `scripts/detectors.py` only). A future story should either wire a real `behind-upstream` axis/dispatch, fold it into `abandonment`'s composite (mirroring `FEEDSTOCK_HEALTH`/`RELEASE_CADENCE`), or retire the enum member — any of the three keeps the closed taxonomy honest; leaving it as an unreachable member does not.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  resolution: 2026-10-04 — Fixed. `sources/atlas.py` gains the `behind-upstream` watch axis (MCP tool `behind_upstream`, CLI fallback `behind_upstream.py`) emitting `Source.BEHIND_UPSTREAM`; the report schema already carried the member (additive-only). Landed as doctor Story 41.2.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/atlas.py:99`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/atlas.py:120`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/atlas.py:666`; pinned by the `behind-upstream` tests in `src/shared/packages/pyforge-doctor/tests/unit/test_sources_atlas_watch_axes.py` (from `test_behind_upstream_mcp_success_one_warn_finding_per_row`).
  severity: low
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/models.py:58 `BEHIND_UPSTREAM = "behind-upstream"` is registered in sources/__init__.py:161-166 and listed in the frozen data/report-schema.json:60, but no gather emits it: sources/atlas.py:94 `_VALID_AXES = {staleness, cve, abandonment, adoption}` and AXIS_SOURCES (:110-115) never map to it. A repo-wide grep finds only the enum, the registry entry, the schema and prescribe.py's behind_upstream.py-mirroring comments. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/2 present (absent: _bmad-output/implementation-artifacts/spec-6-2-a-source-registry-doctor-owns.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-3: `pyforge.doctor.sources.__init__`'s `__all__` tuple is not alphabetically sorted (ruff `RUF022`), and this story's own addition of `scope_for`/`degrade_on_exception` extended the same already-unsorted tuple rather than fixing it.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-3-the-repo-runtime-split-survives-the-move.md`
  summary: `pyforge.doctor.sources.__init__`'s `__all__` tuple is not alphabetically sorted (ruff `RUF022`), and this story's own addition of `scope_for`/`degrade_on_exception` extended the same already-unsorted tuple rather than fixing it.
  evidence: Confirmed via `git show <pre-story-HEAD>:.../sources/__init__.py | ruff check - --select RUF022`, which already flags `__all__ = ("SourceRegistration", "REGISTRY", "list_sources")` before this story's changes — pre-existing, not introduced here. Trivial one-line auto-fix (`ruff check --fix`) whenever a future story next touches this file's `__all__`.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  severity: low
  resolution: 2026-10-01 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__init__.py:69-75 — __all__ is now ("REGISTRY", "SourceRegistration", "degrade_on_exception", "list_sources", "scope_for"), in isort-style order. `.pixi/envs/pyforge-guild/bin/ruff check --isolated --select RUF022` on the file: 'All checks passed!'.
  verified: 2026-10-01 — RESOLVED — evidence in resolution. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-6-3-the-repo-runtime-split-survives-the-move.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-4-2: `sources/marshal.py`'s `gather_story_status`, Route 3 ("landed by hand") hardcodes the branch name `"main"` (`_git(target, "log", "--format=%s", "main", ...)`) — a repo whose default branch isn't literally `main` gets zero Route-3 evidence, and the git call failing outright (no such ref) is indistinguishable from "checked `main`, found nothing," so a hand-landed story on a differently-named default branch can misclassify as a false-green FAIL.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md`
  summary: `sources/marshal.py`'s `gather_story_status`, Route 3 ("landed by hand") hardcodes the branch name `"main"` (`_git(target, "log", "--format=%s", "main", ...)`) — a repo whose default branch isn't literally `main` gets zero Route-3 evidence, and the git call failing outright (no such ref) is indistinguishable from "checked `main`, found nothing," so a hand-landed story on a differently-named default branch can misclassify as a false-green FAIL.
  evidence: Byte-for-byte inherited from `scripts/story_status_check.py:169-176`'s own `re.match(r"^(\d+)-(\d+)-", key)` + `sh("git", "log", "--format=%s", "main")` — the source script this story ports verbatim in behavior (spec Design Notes: "preserve, don't redesign"). Not introduced by this port; this repo's own default branch is `main`, so it is a non-issue in practice here. A future story wanting a real fix would need to resolve the actual default branch (`git symbolic-ref refs/remotes/origin/HEAD` or similar) rather than hardcoding it, in both the original script and this port simultaneously.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  severity: medium
  resolution: 2026-10-01 — sources/marshal.py gather_story_status's 'Route 3' (main-branch commits, lines ~830-859) now uses `MAIN` from doctor/refs.py and explicitly tracks `main_commits_unavailable` when the git call fails, incrementing `inconclusive` rather than silently treating the failure as 'no evidence found' -> false-green FAIL. The specific misclassification risk the entry described no longer occurs.
  verified: 2026-10-01 — RESOLVED — evidence in resolution. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md, scripts/story_status_check.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-4-3: `sources/ledger.py`'s `gather()` verifies `base`'s resolvability (`rev-parse --verify --quiet`) before comparing, but never verifies `head`'s — an unresolvable `head` makes every `git show head:path` call in `_check()` fail, which is interpreted identically to "the ledger doesn't exist at head," producing spurious `ledger-deleted` FAIL findings for every `done` key the base ledger held, rather than a WARN "cannot evaluate."

- source_spec: `_bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md`
  summary: `sources/ledger.py`'s `gather()` verifies `base`'s resolvability (`rev-parse --verify --quiet`) before comparing, but never verifies `head`'s — an unresolvable `head` makes every `git show head:path` call in `_check()` fail, which is interpreted identically to "the ledger doesn't exist at head," producing spurious `ledger-deleted` FAIL findings for every `done` key the base ledger held, rather than a WARN "cannot evaluate."
  evidence: Traced against `scripts/ledger_regression_check.py:169-192`'s own `main()`: it likewise only `rev-parse --verify --quiet`s `args.base`, computes `head_sha` via a plain (non-verifying) `rev-parse`, and — since an unresolvable `head_sha` is `""` while `base_sha` is real — the `base_sha == head_sha` same-commit check evaluates False, so the original script also falls straight through to `check(args.base, args.head)` with a broken `head`, hitting the identical `after_text is None` -> "ledger-deleted" misclassification. Faithfully preserved by the port (spec Design Notes: "preserve, don't redesign"), not introduced by it.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  severity: high
  resolution: 2026-10-02 — Story 40.1: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py` `gather()` now probes `head` with `rev-parse --verify --quiet` (ledger.py:439) right after the base probe; an unresolvable `head` returns exactly one `ledger-regression` WARN naming it (evidence `base`, `head`, `target`), never the `ledger-deleted` FAILs. Both-refs-resolve behaviour is untouched. Pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_ledger.py::test_unresolvable_head_ref_reports_one_warn_naming_it_and_no_fail` (mutation-checked: removing the probe fails it) and `test_resolvable_head_is_still_judged_after_the_head_probe`.
  verified: 2026-10-02 — RESOLVED — evidence in resolution; sources/ledger.py:439 is the new head probe, and the unresolvable-head fixture returns one WARN and no FAIL. (Story 40.1)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md, scripts/ledger_regression_check.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-4-4: `sources/ledger.py`'s `_ledger_paths` degrades a transient `git ls-tree` failure (not just "no ledgers exist at this ref") to an empty path list identically to the ref genuinely holding zero ledgers — `_check()` then iterates zero paths and `gather()` reports a false-clean OK Finding rather than a WARN, on what could be a real evaluation failure (e.g. git briefly unavailable, a corrupt pack).

- source_spec: `_bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md`
  summary: `sources/ledger.py`'s `_ledger_paths` degrades a transient `git ls-tree` failure (not just "no ledgers exist at this ref") to an empty path list identically to the ref genuinely holding zero ledgers — `_check()` then iterates zero paths and `gather()` reports a false-clean OK Finding rather than a WARN, on what could be a real evaluation failure (e.g. git briefly unavailable, a corrupt pack).
  evidence: `_git` returning `None` on ANY failure and `_ledger_paths` treating `None` the same as "empty listing" (`listing = _git(...) or ""`) mirrors `scripts/ledger_regression_check.py:90-98`'s own `ledger_paths(rev)` exactly (`listing = _git(...) or ""`), which has the identical ambiguity. Pre-existing in the source script, faithfully carried over.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  resolution: 2026-10-04 — Fixed. `_ledger_paths` returns `None` for a failed `git ls-tree` (distinct from `[]`), and both `_check` and `gather` turn that into one `ledger-inventory` WARN naming the failure. Landed as doctor Story 41.2.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py:242` (None vs []), consumed at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py:297` and `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py:630`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_honest_reads_41_2.py::test_a_failed_ls_tree_is_one_inventory_warn_not_an_ok` and `::test_ledger_paths_distinguishes_a_failed_listing_from_an_empty_one` (both fail at the pre-41.2 base).
  severity: medium
  verified: 2026-10-01 — STANDS — sources/ledger.py `_ledger_paths` (line ~232) is unchanged: `listing = _git(target, "ls-tree", "-r", "--name-only", rev) or ""` still collapses a git failure to the same empty-list shape as 'genuinely zero ledgers'. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md, scripts/ledger_regression_check.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-4-5: `sources/ledger.py`'s rename-continuity matching (`_tail`/`surviving_tails`) only checks whether SOME `done` key at head shares the missing key's kebab tail — an unrelated NEW key added at head with a coincidentally-matching tail can mask the genuine deletion of a different, unrelated old key as "continuity, not regression."

- source_spec: `_bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md`
  summary: `sources/ledger.py`'s rename-continuity matching (`_tail`/`surviving_tails`) only checks whether SOME `done` key at head shares the missing key's kebab tail — an unrelated NEW key added at head with a coincidentally-matching tail can mask the genuine deletion of a different, unrelated old key as "continuity, not regression."
  evidence: The `surviving_tails = {_tail(k) for k, v in after.items() if v in TERMINAL}` set-membership check (no identity/provenance tracking beyond the tail string) is copied verbatim from `scripts/ledger_regression_check.py:136-145`'s own `check()`, including its own docstring's acknowledged scope ("the difference is decidable... only the numeric/alias id prefix may differ" — the algorithm was designed for the id-migration case, not adversarial tail collisions). Pre-existing algorithmic scope, faithfully ported.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  resolution: 2026-10-04 — Fixed. A missing key is matched to a surviving `done` key of the same tail only when that survivor already existed at base or it is the one-key-each-side rename; a coincidentally new key can no longer mask a deletion. Landed as doctor Story 41.2.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py:451` (the guard follows); pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_honest_reads_41_2.py::test_an_unrelated_new_key_with_the_same_tail_does_not_mask_a_deletion` (fails at the base) and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_ledger.py::test_renamed_but_still_done_key_is_not_a_regression`.
  severity: low
  verified: 2026-10-01 — STANDS — sources/ledger.py `_check` (lines ~349-360): `surviving_tails = {_tail(k) for k, v in after.items() if v in TERMINAL}` is unchanged -- still a bare tail-string membership test with no identity/provenance check. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md, scripts/ledger_regression_check.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-4-6: `sources/ledger.py`'s regression check is scoped PER LEDGER PATH — a `done` key that moves from one project's ledger to a different project's ledger between `base` and `head` (a cross-path move, as opposed to a same-path key rename) is reported as `ledger-deleted` in the old project, with no recognition that the story continues to live (and stay `done`) in the new project's ledger.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md`
  summary: `sources/ledger.py`'s regression check is scoped PER LEDGER PATH — a `done` key that moves from one project's ledger to a different project's ledger between `base` and `head` (a cross-path move, as opposed to a same-path key rename) is reported as `ledger-deleted` in the old project, with no recognition that the story continues to live (and stay `done`) in the new project's ledger.
  evidence: `scripts/ledger_regression_check.py:101-155`'s own `check(base, head)` iterates `sorted(set(ledger_paths(base)) | set(ledger_paths(head)))` and compares before/after PER PATH, with the same-path rename-tail matching scoped to that one path's own before/after dicts — a key appearing in a DIFFERENT path's after-dict is never consulted. Pre-existing algorithmic scope (ledgers moving between projects was never a case the original script's design considered), faithfully ported.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  resolution: 2026-10-04 — Fixed. A `done` key absent from a ledger but `done` in another project's ledger at head (and not `done` there at base) is reported as `ledger-key-moved` (OK, an info line), not `ledger-deleted`/`done-key-regressed`. Landed as doctor Story 41.2.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py:433` and the finding at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py:439`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_honest_reads_41_2.py::test_a_done_key_moved_to_another_projects_ledger_is_info_not_a_regression` (fails at the base) and `::test_a_key_deleted_while_a_sibling_ledger_already_held_it_is_still_a_regression`.
  severity: low
  verified: 2026-10-01 — STANDS — sources/ledger.py `_check` (lines ~260-373) is still scoped strictly per ledger `path` (`for path in sorted(base_paths | head_paths):`). Story 25.3's rekey-map handling (`_new_rekey_maps`, `rekey_maps.get(project)`) only remaps keys WITHIN one project's own ledger, confirmed by its per-project keying -- it does not address a key moving to a DIFFERENT project's ledger. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md, scripts/ledger_regression_check.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-4-7: `sources/ledger.py`'s and `sources/marshal.py`'s `_git` wrappers only catch `cli_bridge.CliBridgeError`; `cli_bridge.run_git`'s `subprocess.run(..., text=True)` can raise an uncaught `UnicodeDecodeError` on non-UTF-8 git output, which would escape both modules' documented "never raises" contract.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md`
  summary: `sources/ledger.py`'s and `sources/marshal.py`'s `_git` wrappers only catch `cli_bridge.CliBridgeError`; `cli_bridge.run_git`'s `subprocess.run(..., text=True)` can raise an uncaught `UnicodeDecodeError` on non-UTF-8 git output, which would escape both modules' documented "never raises" contract.
  evidence: `cli_bridge.py` itself is unmodified by this story — this is a pre-existing characteristic of `run_git` (Story 2.1) shared identically by every existing caller, including `sources/marshal.py`'s own already-shipped, unmodified `gather()`/`MARSHAL_DURABILITY` (Story 5.1/5.2). Surfaced incidentally by review of this story's two NEW call sites, not introduced or worsened by them. A real fix belongs in `cli_bridge.run_git` itself (catching/wrapping `UnicodeDecodeError` there once, for every caller), which is outside this story's Code Map.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  resolution: 2026-10-04 — Fixed. Both `_git` wrappers catch `UnicodeDecodeError` beside `CliBridgeError` and return `None`, which each gather reports as a WARN. Landed as doctor Story 41.2.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py:166` and `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/marshal.py:397`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_honest_reads_41_2.py::test_both_git_wrappers_degrade_a_decode_error_to_none` and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_ledger.py::test_non_utf8_ledger_blob_at_head_warns_and_never_accuses`.
  severity: medium
  verified: 2026-10-01 — STANDS — cli_bridge.py::run_git (lines 71-126) still only catches subprocess.TimeoutExpired and OSError; a non-UTF-8 byte in git's stdout (text=True) still raises UnicodeDecodeError uncaught by run_git itself. Most call sites now defensively catch it locally (ledger.py, marshal.py, factory.py, frozen_path.py, pixi_currency.py, chain.py, capability_effect.py, capability_ledger.py, live_proof_surfaces.py all use `except CliBridgeError, UnicodeDecodeError:`), but sources/docs_currency.py's two run_git call sites (lines 287, 338) still catch only `CliBridgeError`, leaving a live, uncentralized gap. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-4-8: `sources/marshal.py`'s `gather_story_status`, Route 1 ("merge commit exists"): a `git log --grep` failure (git unavailable, timeout, corrupt repo) is indistinguishable from "no merge commit found" — both make `_git(...)` return a falsy value — so a transient git failure can misclassify an actually-landed story as a false-green FAIL rather than reporting "cannot evaluate."

- source_spec: `_bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md`
  summary: `sources/marshal.py`'s `gather_story_status`, Route 1 ("merge commit exists"): a `git log --grep` failure (git unavailable, timeout, corrupt repo) is indistinguishable from "no merge commit found" — both make `_git(...)` return a falsy value — so a transient git failure can misclassify an actually-landed story as a false-green FAIL rather than reporting "cannot evaluate."
  evidence: Inherited from `scripts/story_status_check.py:89-94,138`'s own `sh()` helper, whose broad `except Exception: return ""` makes a subprocess failure indistinguishable from empty/no-match output in the original script too — the same ambiguity, faithfully carried into the port's `_git` wrapper (`sources/marshal.py`/`sources/ledger.py`, both catching only `CliBridgeError` and treating `None` uniformly as "no evidence").
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  severity: high
  resolution: 2026-10-01 — sources/marshal.py gather_story_status now explicitly distinguishes 'git query failed' from 'query succeeded, no match' via `all_ref_subjects_unavailable`/`main_commits_unavailable` flags, each routed to an `inconclusive` counter rather than silently falling through to the false-green FAIL branch.
  verified: 2026-10-01 — RESOLVED — evidence in resolution. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-4-9: `sources/marshal.py`'s `gather_story_status`, Route 3 regex (`^(\d+)-(\d+)-`) only recognizes canonical numeric story keys, unlike `sources/ledger.py`'s own alias-aware `_ID_PREFIX_RE` (`^(?:\d+-\d+[a-z]?|[a-z]+\d+)-`) — a legacy alias-form key (e.g. `a1-scaffold-the-kedro`) never gets Route 3 evaluated, even when a genuine hand-landed commit subject exists for it.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md`
  summary: `sources/marshal.py`'s `gather_story_status`, Route 3 regex (`^(\d+)-(\d+)-`) only recognizes canonical numeric story keys, unlike `sources/ledger.py`'s own alias-aware `_ID_PREFIX_RE` (`^(?:\d+-\d+[a-z]?|[a-z]+\d+)-`) — a legacy alias-form key (e.g. `a1-scaffold-the-kedro`) never gets Route 3 evaluated, even when a genuine hand-landed commit subject exists for it.
  evidence: `re.match(r"^(\d+)-(\d+)-", key)` is copied verbatim from `scripts/story_status_check.py:169`. The inconsistency with `ledger_regression_check.py`'s own alias-aware `_ID_PREFIX_RE` PRE-DATES this story — the two original scripts were never reconciled with each other before either was touched. Not introduced by the port; both new Doctor modules faithfully preserve their respective source script's own regex.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  resolution: 2026-10-04 — Fixed. `gather_story_status` gives a legacy alias-form key (`a1-…`, the prefix rule of `ledger.py`'s `_ID_PREFIX_RE`) its Route 3/4 evaluation by the alias token, and gates Route 3 on any spelling (`key_refs`) rather than the key's own numeric form. Landed as doctor Story 41.2.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/marshal.py:157`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/marshal.py:167`, the Route 3 gate at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/marshal.py:862` and the Route 4 alias arm at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/marshal.py:913`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_honest_reads_41_2.py::test_an_alias_key_with_a_hand_landed_commit_is_not_a_false_green` (fails at the base) and `::test_an_alias_key_with_no_landing_commit_is_still_a_false_green`.
  severity: medium
  verified: 2026-10-01 — STANDS — sources/marshal.py:99 `_FEED_KEY_RE` is unchanged and still only recognizes canonical numeric keys; `_feed_key_to_ref` (line 139) returns None for an alias-form key like `a1-scaffold-the-kedro`. Since the Story 27.x rewrite, this regex now gates not just the old 'Route 3' but the merge-subject route (Route 2, via `key_refs`) and the loose co-occurrence route (Route 4) as well -- the blast radius widened, since all three now depend on `_feed_key_to_ref`. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md, scripts/story_status_check.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-4-10: `sources/marshal.py`'s `gather_story_status` uses `DONE_RE.findall(text)` without de-duplicating — a Tier-3 feed with a duplicate `key: done` line under `development_status:` (malformed input; the feed's own generator should never produce this) inflates the `audited` count and can produce duplicate FAIL findings for the same key.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md`
  summary: `sources/marshal.py`'s `gather_story_status` uses `DONE_RE.findall(text)` without de-duplicating — a Tier-3 feed with a duplicate `key: done` line under `development_status:` (malformed input; the feed's own generator should never produce this) inflates the `audited` count and can produce duplicate FAIL findings for the same key.
  evidence: `scripts/story_status_check.py:126`'s own `for key in DONE_RE.findall(feed.read_text()):` has the identical non-deduping behavior. Pre-existing, faithfully ported; the trigger condition (a malformed, self-contradictory feed file) is outside the scope of what this detector is designed to validate.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  resolution: 2026-10-04 — Fixed. `_done_story_keys_from_feed` de-duplicates (`seen`), so a duplicate feed line neither inflates `audited` nor doubles a FAIL. Landed as doctor Story 41.2.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/marshal.py:183` (the `seen` set); pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_honest_reads_41_2.py::test_a_duplicate_done_line_is_audited_once` (fails at the base).
  severity: low
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/marshal.py:88 DONE_RE and :780 `for key in DONE_RE.findall(text):` still do not dedupe, so a duplicate `key: done` line counts twice in `audited` and can yield duplicate findings. scripts/story_status_check.py (the original) no longer exists. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md, scripts/story_status_check.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-4-11: The port silently drops the source script's defining "never green on can't-evaluate" guarantee. `scripts/ledger_regression_check.py` returns exit 2 for both cannot-evaluate branches (unresolvable base; base==head with no parent); `sources/ledger.py` maps both to a WARN `Finding`, and `verdict.exit_code_for` documents that "a `warn` finding never changes this" — so both branches now project to exit 0. This is invisible today (no production caller), but becomes live the moment Story 6.9 retires the script and CI consumes Doctor's verdict: an unresolvable `origin/main` (a normal `actions/checkout` shallow/detached shape) would flip a hard CI failure into a green run. The spec's own I/O matrix explicitly prescribes WARN for both rows, so this is a deliberate, spec-sanctioned mapping whose downstream consequence lands outside this story — recorded here so 6.9 decides consciously (either a third status, a FAIL for cannot-evaluate, or an explicit accepted-risk note) rather than inheriting it silently.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md`
  summary: The port silently drops the source script's defining "never green on can't-evaluate" guarantee. `scripts/ledger_regression_check.py` returns exit 2 for both cannot-evaluate branches (unresolvable base; base==head with no parent); `sources/ledger.py` maps both to a WARN `Finding`, and `verdict.exit_code_for` documents that "a `warn` finding never changes this" — so both branches now project to exit 0. This is invisible today (no production caller), but becomes live the moment Story 6.9 retires the script and CI consumes Doctor's verdict: an unresolvable `origin/main` (a normal `actions/checkout` shallow/detached shape) would flip a hard CI failure into a green run. The spec's own I/O matrix explicitly prescribes WARN for both rows, so this is a deliberate, spec-sanctioned mapping whose downstream consequence lands outside this story — recorded here so 6.9 decides consciously (either a third status, a FAIL for cannot-evaluate, or an explicit accepted-risk note) rather than inheriting it silently.
  evidence: `verdict.py:32-44` — `exit_code_for` returns `_EXIT_FAIL` only on a FAIL finding, `_EXIT_OK` otherwise. `scripts/ledger_regression_check.py:172` — `return 2  # never green on can't-evaluate`, with the matching `UNDETERMINED:` print at :171 and :186. Both new WARN branches verified live: a non-repo target returns exactly one WARN and no FAIL.
  resolution: Decided consciously by Story 6.9 (2026-08-09), not inherited silently — the two cannot-evaluate branches keep Story 6.4's own spec-sanctioned WARN mapping as-is: it is that story's already-shipped, deliberate choice (its own I/O matrix prescribes WARN for both rows), and 6.9's Boundaries explicitly accept it rather than reopen it. Recorded here as the accepted-risk note this entry asked for. See spec-6-9's Design Notes ("Ledger's cannot-evaluate WARN").
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: closed
  severity: medium
  resolution: 2026-10-01 — by design: verdict.py:45-57 exit_code_for still never fails on a WARN Finding; sources/ledger.py's gather() (lines ~408-471) still maps every cannot-evaluate branch (unresolvable base/head, same-commit-no-parent) to a WARN, never a FAIL. The shim scripts.ledger_regression_check.py this replaced is deleted (commit c698d4b1ad1, 2026-08-10) and sources/ledger.py's gather is now live in CI (pixi task ledger-regression-check -> `python -m pyforge.doctor.sources ledger-regression`, part of detectors-ci/the merge gate) -- so the condition the entry worried about ('becomes live the moment Story 6.9 retires the script') has now happened.
  verified: 2026-10-01 — BY-DESIGN — evidence in resolution. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md, scripts/ledger_regression_check.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-09-07 — resolved — re-read against live code (agent judgment, not mechanical), during the pyforge-doctor CI/hygiene sweep. Do NOT flip the cannot-evaluate WARN to FAIL — this entry's own `resolution:` line above already records that Story 6.9 (2026-08-09) consciously decided to keep the WARN mapping, and that decision is still correct and still current: (1) `sources/ledger.py`'s own module docstring states outright, as current documented design: "Degrades, never crashes -- the house rule for every Doctor source. An unresolvable `base` ref, or `base`/`head` naming the same commit with no parent to fall back to, yields a WARN Finding rather than the original script's `exit 2`/raised error." (2) `tests/unit/test_sources_ledger.py` pins WARN for exactly these two branches (`test_unresolvable_base_ref_reports_warn` line ~226, `test_base_equals_head_with_no_parent_reports_warn` line ~245), plus a third cannot-evaluate test carrying an explicit spec-boundary comment (line ~383-394): "The spec's Always boundary is 'degrade to a WARN/OK Finding on any unreadable/missing input, never raise' ... FAIL is not an acceptable verdict; a cannot-evaluate WARN is." Changing WARN to FAIL would violate this documented spec boundary and break these pinned tests. (3) The entry's OWN "becomes live" precondition is still only half true: `scripts/ledger_regression_check.py` HAS been retired (confirmed absent from the repo, consistent with Story 6.9's own scope), but "CI consumes Doctor's verdict" has NOT happened — grepped every `.github/workflows/*.yml` (2026-09-07): none invoke `doctor check`/`doctor monitor` against `ledger-regression` as a gate; `pyforge-station-tests.yml` only runs `pyforge-doctor-test` (the unit-test suite). So the entry's own "invisible today" framing still holds. No code change made. This entry's `status: open` is stale ledger bookkeeping, not an unresolved bug — the question this entry raised WAS already decided (see `resolution:` above); it should read resolved/accepted-risk. If a future story ever wires a real CI gate onto Doctor's ledger-regression verdict, this WARN-vs-FAIL choice should be revisited consciously at that time, exactly as this entry's own resolution note anticipates — not reversed silently now.

### DW-FU-6-4-12: `gather_story_status` has no partial-failure signal: an individual feed that cannot be read (`except (OSError, UnicodeDecodeError): continue`) silently drops that ENTIRE station from the audit, while the returned OK Finding still asserts "every `done` story is backed by a merge commit or a recorded commit sha (N audited)" — a confident green produced by measuring less than it claims, in the detector whose sole purpose is catching confident greens. The `audited` total gives no hint that a station was skipped. (This story's review DID add a git-availability probe covering the all-or-nothing case — git absent / target not a repository now WARNs — so only the per-feed partial-read case remains.) A fix wants an `unreadable_feeds` count in evidence and a WARN when it is non-zero; that changes the OK Finding's evidence shape, which several tests assert by exact equality and the spec's I/O matrix pins for the zero-feed row.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md`
  summary: `gather_story_status` has no partial-failure signal: an individual feed that cannot be read (`except (OSError, UnicodeDecodeError): continue`) silently drops that ENTIRE station from the audit, while the returned OK Finding still asserts "every `done` story is backed by a merge commit or a recorded commit sha (N audited)" — a confident green produced by measuring less than it claims, in the detector whose sole purpose is catching confident greens. The `audited` total gives no hint that a station was skipped. (This story's review DID add a git-availability probe covering the all-or-nothing case — git absent / target not a repository now WARNs — so only the per-feed partial-read case remains.) A fix wants an `unreadable_feeds` count in evidence and a WARN when it is non-zero; that changes the OK Finding's evidence shape, which several tests assert by exact equality and the spec's I/O matrix pins for the zero-feed row.
  evidence: `sources/marshal.py` — the per-feed `read_text` guard `continue`s without recording anything, and the terminal OK Finding's evidence is `{"audited": audited}` with no failure counter. Contrast the sibling `gather()` in the same module, which WARNs (`check="ledger-inventory"`) rather than returning OK when it cannot see the artifacts it judges.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  severity: high
  resolution: 2026-10-01 — sources/marshal.py gather_story_status now tracks `unreadable_feeds` (incremented at line ~777 in the `except OSError, UnicodeDecodeError:` branch around the per-feed read) and surfaces it in the OK Finding's message ('... N sprint feed(s) unreadable', around line 988-989). A dropped station is no longer silent.
  verified: 2026-10-01 — RESOLVED — evidence in resolution. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-4-13: Adding `LEDGER_REGRESSION`/`STORY_STATUS` to the `Source` enum silently widened the CLI's `--source` filter to accept two values nothing can emit. `_validate_monitor_args` validates `--source` against `sorted(source.value for source in Source)`, so `doctor monitor --watch <axis> --source ledger-regression` now passes validation, filters the gathered findings to zero, and exits 0 — indistinguishable from "ran the check and it passed." Every other `--source` value names a source some gather actually produces; these two will not until a later story wires them in.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md`
  summary: Adding `LEDGER_REGRESSION`/`STORY_STATUS` to the `Source` enum silently widened the CLI's `--source` filter to accept two values nothing can emit. `_validate_monitor_args` validates `--source` against `sorted(source.value for source in Source)`, so `doctor monitor --watch <axis> --source ledger-regression` now passes validation, filters the gathered findings to zero, and exits 0 — indistinguishable from "ran the check and it passed." Every other `--source` value names a source some gather actually produces; these two will not until a later story wires them in.
  evidence: `__main__.py:407-412` validates against the full `Source` enum rather than the set of sources reachable from the requested axes. Caused by this story (the enum members are new here), but the fix belongs in `__main__.py`, which this story's spec explicitly lists under **Never** ("Wire either new source into `__main__.py`/`doctor check`") and which is absent from its Code Map — so it is deliberately left for the story that does own that surface (6.5/6.6/6.9).
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  severity: medium
  verified: 2026-10-01 — STANDS — __main__.py:479-484 _validate_monitor_args still validates args.source against `sorted(source.value for source in Source)` (every Source member); _run_monitor (lines 780-804) only ever gathers atlas.gather(axis, ...) findings. `doctor monitor --watch <axis> --source ledger-regression` still passes validation, filters to zero findings, and exits 0. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  resolution: 2026-10-04 — story 41.4 — `_validate_monitor_args` rejects (exit 2) a `--source` that no axis named in `--watch` can emit -- the union of `atlas.AXIS_SOURCES[axis]` over the requested axes -- so `--source ledger-regression` on a watch axis is a usage error, not a silent zero.
  verified: 2026-10-04 — RESOLVED — the check is at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/__main__.py:491`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_cli_monitor.py:204` and `src/shared/packages/pyforge-doctor/tests/unit/test_cli_monitor.py:216` (a composite axis still accepted).

### DW-FU-6-4-14: `sources/ledger.py`'s `_check()` treats a `git show {head}:{path}` failure as proof of deliberate deletion: `after_text is None` unconditionally yields a `ledger-deleted` FAIL naming every `done` key the base ledger held. But the path being compared came from the union of `ls-tree` listings, so a path that IS present at head can still fail to read (transient git failure, timeout, corrupt pack, ENOMEM) and be reported as a destructive deletion. The information to distinguish them is already in hand — `_ledger_paths(target, head)` is computed — so a fix is cheap: treat "absent from head's listing" as deletion and "listed but unreadable" as a WARN.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md`
  summary: `sources/ledger.py`'s `_check()` treats a `git show {head}:{path}` failure as proof of deliberate deletion: `after_text is None` unconditionally yields a `ledger-deleted` FAIL naming every `done` key the base ledger held. But the path being compared came from the union of `ls-tree` listings, so a path that IS present at head can still fail to read (transient git failure, timeout, corrupt pack, ENOMEM) and be reported as a destructive deletion. The information to distinguish them is already in hand — `_ledger_paths(target, head)` is computed — so a fix is cheap: treat "absent from head's listing" as deletion and "listed but unreadable" as a WARN.
  evidence: `sources/ledger.py` `_check()` — the `if after_text is None:` branch does not consult head's own path listing. Faithfully ported: `scripts/ledger_regression_check.py`'s own `check()` has the identical unconditional mapping. Distinct from the already-recorded `_ledger_paths`/`ls-tree` entry, which concerns the LISTING failing rather than an individual `git show` failing on a listed path.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  severity: high
  resolution: 2026-10-01 — sources/ledger.py `_check()` (lines ~287-315) now checks `if path in head_paths` before deciding: a path present at head's ls-tree listing but whose `git show` fails yields a WARN `ledger-unreadable`; only a path genuinely absent from head's listing yields the `ledger-deleted` FAIL. This is exactly the fix the entry asked for.
  verified: 2026-10-01 — RESOLVED — evidence in resolution. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md, scripts/ledger_regression_check.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-4-15: `sources/ledger.py`'s `gather()` returns an OK Finding ("no tracked ledger un-finishes a story between X and Y") when there are zero tracked ledgers at BOTH revisions — a green verdict over an empty measurement. The sibling `gather()` in `sources/marshal.py` treats the analogous condition as WARN (`check="ledger-inventory"`, "Marshal's durability guarantee cannot be evaluated here"), so the package now answers the same question two different ways depending on which guard is asked.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md`
  summary: `sources/ledger.py`'s `gather()` returns an OK Finding ("no tracked ledger un-finishes a story between X and Y") when there are zero tracked ledgers at BOTH revisions — a green verdict over an empty measurement. The sibling `gather()` in `sources/marshal.py` treats the analogous condition as WARN (`check="ledger-inventory"`, "Marshal's durability guarantee cannot be evaluated here"), so the package now answers the same question two different ways depending on which guard is asked.
  evidence: `sources/marshal.py` — `if not ledgers: return (Finding(..., status=DoctorStatus.WARN, check="ledger-inventory", ...),)`. `sources/ledger.py` — `if not raw_findings:` returns OK without ever checking whether any ledger path existed. Compounds with the `ls-tree`-transient-failure entry already recorded: that failure mode lands in exactly this branch and is reported as a clean pass.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  resolution: 2026-10-04 — Fixed. Zero tracked ledgers at both revisions is a `ledger-inventory` WARN carrying `ledgers: 0`, as `marshal.py` does. Landed as doctor Story 41.2.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py:640`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_ledger.py::test_ok_finding_reports_how_many_ledgers_were_compared` and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_honest_reads_41_2.py::test_zero_ledgers_at_both_revisions_is_an_inventory_warn`.
  severity: medium
  verified: 2026-10-01 — STANDS — sources/ledger.py gather() (lines ~497-506): `if not raw_findings:` still returns an OK Finding regardless of whether any ledger was actually compared. `_check`'s own docstring (lines ~242-249) explicitly still defers this OK-vs-WARN decision to deferred-work.md. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-4-16: `_parse_statuses` (present in both `sources/ledger.py` and `sources/marshal.py`) ends the `development_status:` block on the FIRST line that does not start with a space or tab, and that dedent test runs BEFORE the comment test — so a column-0 comment inside the block (or any unindented line) silently truncates the parsed key set. Every story key after it is invisible: at `base` that hides real regressions, at `head` it fabricates them (surviving keys read as absent).

- source_spec: `_bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md`
  summary: `_parse_statuses` (present in both `sources/ledger.py` and `sources/marshal.py`) ends the `development_status:` block on the FIRST line that does not start with a space or tab, and that dedent test runs BEFORE the comment test — so a column-0 comment inside the block (or any unindented line) silently truncates the parsed key set. Every story key after it is invisible: at `base` that hides real regressions, at `head` it fabricates them (surviving keys read as absent).
  evidence: The parser is verbatim from `scripts/ledger_regression_check.py:65-88` (`if raw and not raw.startswith((" ", "\t")): break  # dedent ends the block`, with `line.startswith("#")` tested only afterwards, on the already-stripped line). Pre-existing in the source script, faithfully ported; the ledger's own generator does not currently emit column-0 comments, so there is no live impact today.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  resolution: 2026-10-04 — Fixed. Both modules' `_parse_statuses` are one alias of `feed_status.parse_development_statuses`, which skips comment and blank lines before its dedent test. Landed as doctor Story 41.2.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/feed_status.py:45` shared by `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py:190` and `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/marshal.py:418`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_feed_status.py::test_parse_skips_column_zero_comment_inside_development_status` and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_honest_reads_41_2.py::test_the_parser_ignores_column_zero_comments_and_strips_quotes_and_inline_comments`.
  severity: medium
  verified: 2026-10-01 — STANDS — sources/ledger.py:170-171 and sources/marshal.py:387-388: `if raw and not raw.startswith((" ", "\t")): break` still runs on the unstripped `raw` before the comment test on the stripped `line`, in both files, unchanged. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md, scripts/ledger_regression_check.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-4-17: `_parse_statuses` stores the raw remainder after the first `:` without stripping YAML quoting or trailing inline comments, and membership is tested against the exact-match set `TERMINAL = frozenset({"done"})` — so `1-1-foo: done  # landed 2026-08-09` or `1-1-foo: 'done'` parses as a non-terminal value. At `base` such a key is skipped entirely; at `head` a previously-`done` key reads as regressed, producing a `done-key-regressed` FAIL for a story nobody touched (a purely cosmetic ledger edit becomes a CI failure).

- source_spec: `_bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md`
  summary: `_parse_statuses` stores the raw remainder after the first `:` without stripping YAML quoting or trailing inline comments, and membership is tested against the exact-match set `TERMINAL = frozenset({"done"})` — so `1-1-foo: done  # landed 2026-08-09` or `1-1-foo: 'done'` parses as a non-terminal value. At `base` such a key is skipped entirely; at `head` a previously-`done` key reads as regressed, producing a `done-key-regressed` FAIL for a story nobody touched (a purely cosmetic ledger edit becomes a CI failure).
  evidence: `key, sep, value = line.partition(":")` then `out[key.strip()] = value.strip()`, verbatim from `scripts/ledger_regression_check.py:84-86`. Pre-existing, faithfully ported. Both YAML forms are legal in a file the ledger's schema permits a human to hand-edit.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  resolution: 2026-10-04 — Fixed. `normalize_status_value` strips YAML quoting and a trailing inline comment, so `done  # note` and `'done'` read as `done` in both modules. Landed as doctor Story 41.2.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/feed_status.py:28`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_feed_status.py::test_parse_strips_quotes_and_inline_comments_for_terminal` and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_honest_reads_41_2.py::test_the_parser_ignores_column_zero_comments_and_strips_quotes_and_inline_comments`.
  severity: medium
  verified: 2026-10-01 — STANDS — sources/ledger.py:175-177 and sources/marshal.py: `key, sep, value = line.partition(":")`; `out[key.strip()] = value.strip()` -- no comment/quote stripping, unchanged. TERMINAL is still the exact-match `frozenset({"done"})`. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md, scripts/ledger_regression_check.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-4-18: `_ledger_paths` parses `git ls-tree -r --name-only` output as plain newline-delimited paths, but git C-quotes any path containing non-ASCII bytes, a double-quote, or a backslash (`core.quotePath` defaults to true) — such a path arrives wrapped in quotes with escapes, so the `startswith(PROJECTS_PREFIX)` test fails, the ledger is never compared, and its lost `done` keys are reported clean. Fixable with `-c core.quotePath=false` or `-z` + NUL splitting.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md`
  summary: `_ledger_paths` parses `git ls-tree -r --name-only` output as plain newline-delimited paths, but git C-quotes any path containing non-ASCII bytes, a double-quote, or a backslash (`core.quotePath` defaults to true) — such a path arrives wrapped in quotes with escapes, so the `startswith(PROJECTS_PREFIX)` test fails, the ledger is never compared, and its lost `done` keys are reported clean. Fixable with `-c core.quotePath=false` or `-z` + NUL splitting.
  evidence: `listing = _git(target, "ls-tree", "-r", "--name-only", rev) or ""` then `p.startswith(PROJECTS_PREFIX)`, verbatim from `scripts/ledger_regression_check.py:93`. Pre-existing, faithfully ported. No live impact: every project directory is an ASCII `pyforge-*` slug.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  resolution: 2026-10-04 — Fixed. `_ledger_paths` (and `_rekey_paths`) read `git -c core.quotePath=false ls-tree -r -z --name-only` and split on NUL, so a quoted path is still compared. Landed as doctor Story 41.2.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py:242` and `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py:193`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_honest_reads_41_2.py::test_a_non_ascii_project_ledger_is_listed_and_its_regression_is_found` (fails at the base).
  severity: low
  verified: 2026-10-01 — STANDS — sources/ledger.py `_ledger_paths` (line ~232) still calls plain `_git(target, "ls-tree", "-r", "--name-only", rev)`; cli_bridge.run_git sets no quotePath override. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md, scripts/ledger_regression_check.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-4-19: `gather_story_status` finds `done` stories with `DONE_RE = ^  ([a-z0-9][a-z0-9-]*): done$`, which demands exactly two spaces of indent, an unquoted lowercase key, and an unquoted lowercase `done` — while the same package's `_parse_statuses` accepts all of those variations. A feed entry outside that narrow shape is never audited at all, yet the returned OK Finding still claims every `done` story is backed, and the `audited` count silently under-reports. Reusing `_parse_statuses` + `TERMINAL` would make the two agree.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md`
  summary: `gather_story_status` finds `done` stories with `DONE_RE = ^  ([a-z0-9][a-z0-9-]*): done$`, which demands exactly two spaces of indent, an unquoted lowercase key, and an unquoted lowercase `done` — while the same package's `_parse_statuses` accepts all of those variations. A feed entry outside that narrow shape is never audited at all, yet the returned OK Finding still claims every `done` story is backed, and the `audited` count silently under-reports. Reusing `_parse_statuses` + `TERMINAL` would make the two agree.
  evidence: `DONE_RE` is verbatim from `scripts/story_status_check.py:85`. Pre-existing, faithfully ported. Related to but distinct from the already-recorded Route-3 alias-regex entry (that one concerns which keys reach Route 3; this one concerns which keys are audited at all).
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  resolution: 2026-10-04 — Fixed. `gather_story_status` finds `done` keys through `_done_story_keys_from_feed` (`parse_development_statuses` + `TERMINAL`), so every feed shape the parser accepts is audited and counted. Landed as doctor Story 41.2.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/marshal.py:183`, called at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/marshal.py:807`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_honest_reads_41_2.py::test_every_feed_shape_the_parser_accepts_is_audited` (fails at the base).
  severity: medium
  verified: 2026-10-01 — STANDS — sources/marshal.py:88 `DONE_RE = re.compile(r"^ ([a-z0-9][a-z0-9-]*): done$", re.MULTILINE)` is unchanged; gather_story_status still does `for key in DONE_RE.findall(text):` (line ~780). Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md, scripts/story_status_check.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-4-20: Two live implementations of the same two judgements now coexist — `scripts/ledger_regression_check.py`/`scripts/story_status_check.py` (what `pixi.toml` and `.github/workflows/detectors.yml` actually run today) and their Doctor ports — with nothing keeping them in step until Story 6.9 retires the originals. There is no parity test and no cross-reference in either script pointing at its port, so a fix applied to either original between now and 6.9 rots the copy silently, and the two could disagree on a live CI verdict without anything noticing.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md`
  summary: Two live implementations of the same two judgements now coexist — `scripts/ledger_regression_check.py`/`scripts/story_status_check.py` (what `pixi.toml` and `.github/workflows/detectors.yml` actually run today) and their Doctor ports — with nothing keeping them in step until Story 6.9 retires the originals. There is no parity test and no cross-reference in either script pointing at its port, so a fix applied to either original between now and 6.9 rots the copy silently, and the two could disagree on a live CI verdict without anything noticing.
  evidence: The spec's **Never** list explicitly forbids touching either script or the CI workflow (6.9's job), so the duplication window is intentional and correctly scoped — but it is a window with no tripwire. A cheap mitigation available before 6.9: a comment in each script naming its Doctor port, and/or a test asserting the two produce identical verdicts over a shared fixture.
  resolution: Resolved by deletion (Story 6.9, 2026-08-09) — `scripts/ledger_regression_check.py`/`scripts/story_status_check.py` are deleted; the "two live copies could disagree" premise no longer holds because only one copy exists. Live parity was verified BEFORE deletion (identical finding kinds/subjects/messages for both) as this story's own Verification step.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: closed
  severity: low
  resolution: 2026-10-01 — obsolete: All 8 scripts/*_check.py shims plus docs/dashboard/check_layout.py named by this entry's premise (ledger_regression_check.py, story_status_check.py, chain_completeness_check.py, dashboard_drift_check.py, dream_chain_check.py, spec_surface_check.py [original], forward_dependency_check.py, bmad_drift_check.py [original verdict logic]) were deleted/gutted in commit c698d4b1ad1 'doctor: retire 8 scripts/ shims fully superseded by Doctor sources' (2026-08-10). Confirmed via `git log --diff-filter=D` and current filesystem: none of these files exist any more except spec_surface_check.py and bmad_drift_check.py, both reduced to 'mutation-only residuals' with their verdict/classify() logic removed …
  verified: 2026-10-01 — OBSOLETE — evidence in resolution. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/4 present (absent: _bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md, scripts/ledger_regression_check.py, scripts/story_status_check.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-4-21: `check="ledger-regression"` is now emitted by two different sources — `Source.MARSHAL_DURABILITY`'s working-tree-vs-HEAD guard (pre-existing) and `Source.LEDGER_REGRESSION`'s revision-range guard (new here) — so the text render produces `[marshal-durability] ledger-regression:` and `[ledger-regression] ledger-regression:` for two structurally different checks. The `source` tag disambiguates them in both the text and JSON renders, so nothing is actually ambiguous to a machine, but the naming collision is exactly the confusion this story added a module-docstring paragraph to prevent in prose.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md`
  summary: `check="ledger-regression"` is now emitted by two different sources — `Source.MARSHAL_DURABILITY`'s working-tree-vs-HEAD guard (pre-existing) and `Source.LEDGER_REGRESSION`'s revision-range guard (new here) — so the text render produces `[marshal-durability] ledger-regression:` and `[ledger-regression] ledger-regression:` for two structurally different checks. The `source` tag disambiguates them in both the text and JSON renders, so nothing is actually ambiguous to a machine, but the naming collision is exactly the confusion this story added a module-docstring paragraph to prevent in prose.
  evidence: `sources/marshal.py` emits `check="ledger-regression"` for `MARSHAL_DURABILITY`'s findings; `sources/ledger.py` emits the same string for `LEDGER_REGRESSION`'s OK/WARN findings. The spec's I/O matrix pins the two FAIL check names (`done-key-regressed`, `ledger-deleted`) but leaves the OK/WARN check name unspecified, so renaming it is unconstrained by the contract — deferred rather than patched because several existing tests assert the current string and check-name taxonomy is not this story's surface.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  resolution: 2026-10-04 — Fixed. The working-tree-vs-HEAD guard emits only `marshal-durability-*` check names (`-regression`, `-total`, `-git`), so `ledger-regression` names one check, `ledger.gather`'s. Landed as doctor Story 41.2.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/marshal.py:543`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/marshal.py:575`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/marshal.py:465`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_honest_reads_41_2.py::test_the_durability_guard_never_borrows_the_ledger_regression_check_name` and `::test_the_durability_guard_outside_a_repository_names_its_own_check` (both fail at the base).
  severity: low
  verified: 2026-10-01 — STANDS — grep confirms both sources/ledger.py (LEDGER_REGRESSION, 4 sites) and sources/marshal.py (MARSHAL_DURABILITY, 3 sites) still emit check="ledger-regression"; disambiguated only by the `source` field. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-4-22: `sources/marshal.py`'s `gather_story_status` Route 1 (`git log --oneline --all -F --grep=/<key> into`) spawns one full all-refs history walk PER candidate key, and unlike Route 3 it was never hoisted — so the more expensive of the two routes is the one that still scales O(keys x history), in the package carrying an explicit NFR-4 wall-clock budget test.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md`
  summary: `sources/marshal.py`'s `gather_story_status` Route 1 (`git log --oneline --all -F --grep=/<key> into`) spawns one full all-refs history walk PER candidate key, and unlike Route 3 it was never hoisted — so the more expensive of the two routes is the one that still scales O(keys x history), in the package carrying an explicit NFR-4 wall-clock budget test.
  evidence: Measured by instrumenting `run_git` over a 20-candidate-key fixture: 22 git calls total, of which 20 were Route 1 and exactly 1 was Route 3 (Route 3 was hoisted to one call per gather during this story's second review pass). Route 1 is strictly more expensive per call than Route 3 (`--all` walks every ref; Route 3 walks `main` only). NOT patched here because the hoist is not behavior-preserving the way Route 3's was: Route 3's query is literally loop-invariant, whereas Route 1's `--grep` is key-specific AND matches the FULL commit message, so collapsing it to one call requires fetching messages (`--format=%B` with a record separator, not `--oneline`, which prints subjects only) and re-implementing the fixed-string match in Python — a semantics-carrying restructure of the matching rule, outside a surgical review patch. Live cost is masked today because most real keys short-circuit on `commit_sha` before reaching Route 1 (measured on this repo: 27 audited, only 3 reach the git routes at all).
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  severity: high
  resolution: 2026-10-01 — sources/marshal.py gather_story_status's all-refs commit history walk is now computed once, lazily, guarded by `if all_ref_commits is None and not all_ref_subjects_unavailable:` (line ~804), and reused for every candidate key via `_keys_from_merge_subjects`. This is exactly the O(keys) -> O(1) hoist the entry said was needed but out of scope for a surgical patch; a later story (part of the 27.x/33.x rewrite of this function) did it.
  verified: 2026-10-01 — RESOLVED — evidence in resolution. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-4-23: `sources/ledger.py`'s `gather()` silently requires `target` to be the repository ROOT — `git ls-tree`/`git show` run with `cwd=target`, so a `target` pointing at any SUBDIRECTORY of the repo makes ls-tree list only that subtree with subtree-relative paths, no path matches the `_bmad-output/projects/` prefix, and a real regression is reported as a clean OK. The original script could not hit this (it hardcoded `REPO_ROOT`); the `cwd=target` port introduced the exposure.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md`
  summary: `sources/ledger.py`'s `gather()` silently requires `target` to be the repository ROOT — `git ls-tree`/`git show` run with `cwd=target`, so a `target` pointing at any SUBDIRECTORY of the repo makes ls-tree list only that subtree with subtree-relative paths, no path matches the `_bmad-output/projects/` prefix, and a real regression is reported as a clean OK. The original script could not hit this (it hardcoded `REPO_ROOT`); the `cwd=target` port introduced the exposure.
  evidence: Reproduced by the review: `git ls-tree -r --name-only HEAD` run from `<repo>/sub` returned only that subtree's entries, and `ledger.gather(repo/"sub", ...)` returned OK with a genuine `done -> in-progress` regression present at the repo root. Distinct from — but compounding — the already-recorded "zero tracked ledgers reports OK rather than WARN" entry: that entry is the reporting decision, this one is a path-scoping bug that manufactures the zero-ledger state from a healthy repo. Two independent fixes are possible (normalize via `git rev-parse --show-toplevel` before listing, or reject/warn on a non-root target); both change what `target` MEANS for this source, and the same repo-root assumption is shared by the sibling `sources/marshal.py::gather` (which globs `target / "_bmad-output/projects"` directly), so the choice belongs to whichever story owns the target-resolution contract rather than to this review pass. No live impact today: no production caller exists, and `__main__.py`'s `--target` is not yet wired to either source.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  resolution: 2026-10-04 — Fixed. `ledger.gather` WARNs naming both the target and the repository top level when `target` is a subdirectory, never reporting a subtree as clean. Landed as doctor Story 41.2.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py:263` and the guard at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py:621`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_honest_reads_41_2.py::test_a_subdirectory_target_warns_naming_both_paths` (fails at the base).
  severity: medium
  verified: 2026-10-01 — STANDS — sources/ledger.py's `_git` (line ~131) still routes through cli_bridge.run_git with `cwd=target`; no `--show-toplevel` normalization exists anywhere in gather() or `_check`. A `target` pointing at a subdirectory would still make `git ls-tree` list only that subtree with subtree-relative paths, matching no `_bmad-output/projects/` prefix. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/2 present (absent: _bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-4-24: `sources/marshal.py`'s already-shipped `MARSHAL_DURABILITY` `gather()` reads each ledger's WORKING-TREE copy with `ledger.read_text(encoding="utf-8")` guarded by `except OSError` only — so a ledger holding a non-UTF-8 byte on disk raises `UnicodeDecodeError` straight out of the gather, contradicting the module docstring's own "Degrades, never crashes … A repo with no ledgers, no git, or an unreadable tree yields a WARN Finding, never a traceback." Every git-side read in the module is now guarded (`_git` catches `UnicodeDecodeError`); this one working-tree read is the last hazard treated differently, one line from a `ledger-unreadable` WARN the function already emits for the `OSError` case.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md`
  summary: `sources/marshal.py`'s already-shipped `MARSHAL_DURABILITY` `gather()` reads each ledger's WORKING-TREE copy with `ledger.read_text(encoding="utf-8")` guarded by `except OSError` only — so a ledger holding a non-UTF-8 byte on disk raises `UnicodeDecodeError` straight out of the gather, contradicting the module docstring's own "Degrades, never crashes … A repo with no ledgers, no git, or an unreadable tree yields a WARN Finding, never a traceback." Every git-side read in the module is now guarded (`_git` catches `UnicodeDecodeError`); this one working-tree read is the last hazard treated differently, one line from a `ledger-unreadable` WARN the function already emits for the `OSError` case.
  evidence: Reproduced live — a `\xe9` byte written into a tracked ledger's working-tree copy raised `UnicodeDecodeError` out of `marshal.gather(repo)`. The line pre-dates Story 6.4 (Story 5.1/5.2) and is unmodified by it; the spec's **Never** list explicitly forbids changing `MARSHAL_DURABILITY`'s existing `gather()` behavior, and turning a raise into a WARN is a behavior change, so it is recorded rather than taken here. The gap is now named in the module docstring so the "never crashes" claim is not read as unqualified. Distinct from the already-recorded `cli_bridge.run_git` entry, which concerns git's *stdout* decoding rather than a direct filesystem read.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  resolution: 2026-10-04 — Fixed. The `MARSHAL_DURABILITY` working-tree read catches `UnicodeDecodeError` beside `OSError` and emits the existing `ledger-unreadable` WARN. Landed as doctor Story 41.2.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/marshal.py:520`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_honest_reads_41_2.py::test_durability_warns_on_a_non_utf8_working_tree_ledger` (fails at the base).
  severity: medium
  verified: 2026-10-01 — STANDS — sources/marshal.py's own module docstring (lines ~39-44) explicitly still names this exact gap as open and deferred: 'gather's WORKING-TREE read (ledger.read_text) catches OSError only, so a ledger holding a non-UTF-8 byte on disk still raises UnicodeDecodeError... the fix is recorded in deferred-work.md rather than taken here.' Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-4-25: `gather_story_status`'s `audited` / `no run record` counts treat every `  <key>: done` row in a Tier-3 feed as a STORY, but each station's feed also carries `epic-N: done` / `epic-N-retrospective: done` aggregate rows — which by construction can never have a harness run record, so they inflate both the denominator and the "no run record (unchecked)" caveat of the OK Finding's own breakdown.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md`
  summary: `gather_story_status`'s `audited` / `no run record` counts treat every `  <key>: done` row in a Tier-3 feed as a STORY, but each station's feed also carries `epic-N: done` / `epic-N-retrospective: done` aggregate rows — which by construction can never have a harness run record, so they inflate both the denominator and the "no run record (unchecked)" caveat of the OK Finding's own breakdown.
  evidence: Measured live against this repo's feeds: 27 audited, of which 5–6 are `epic-N` rows, all of which land in the no-record bucket — roughly 20% of the population the message describes as stories. `DONE_RE = ^  ([a-z0-9][a-z0-9-]*): done$` is verbatim from `scripts/story_status_check.py:85` (the source script counted nothing, so the inflation only became visible once this story's review added the breakdown to the message). Filtering to story-shaped keys means deciding the key grammar, which is the same decision the already-recorded Route-3-alias-regex and `DONE_RE`-narrow-shape entries turn on — all three want resolving together, by whichever story owns the key grammar, rather than three separate narrowings here. Directionally opposite to the `DONE_RE`-narrow-shape entry (that one under-counts real stories; this one over-counts non-stories).
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  resolution: 2026-10-04 — Fixed. `_done_story_keys_from_feed` drops `epic-N` and `epic-N-retrospective` rows (`is_epic_aggregate_key`) before the `audited` and `no run record` counts. Landed as doctor Story 41.2.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/feed_status.py:23` consumed at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/marshal.py:188`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_honest_reads_41_2.py::test_epic_rows_are_not_audited_or_counted_as_missing_records` (fails at the base).
  severity: medium
  verified: 2026-10-01 — STANDS — sources/marshal.py:780 `for key in DONE_RE.findall(text): audited += 1` is unchanged -- still counts every ` <key>: done` row including epic aggregate rows. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md, scripts/story_status_check.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-5-2: `sources/board.py`'s independence claim ("never imports `pyforge.marshal` or any other station package") stops at the Python-package boundary, not the file boundary — `gather_dashboard_drift`/`gather_check_layout` dynamically `exec_module()` two other Marshal-owned files (`docs/dashboard/generate.py`, `docs/dashboard/check_layout.py`) directly into Doctor's own process, so a broken or subtly-wrong `generate.py`/`check_layout.py` still executes as trusted code inside the judge that is supposed to be independent of Marshal.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-5-the-board-verdicts-come-home.md`
  summary: `sources/board.py`'s independence claim ("never imports `pyforge.marshal` or any other station package") stops at the Python-package boundary, not the file boundary — `gather_dashboard_drift`/`gather_check_layout` dynamically `exec_module()` two other Marshal-owned files (`docs/dashboard/generate.py`, `docs/dashboard/check_layout.py`) directly into Doctor's own process, so a broken or subtly-wrong `generate.py`/`check_layout.py` still executes as trusted code inside the judge that is supposed to be independent of Marshal.
  evidence: Identified by adversarial review. This is the SAME dynamic-load technique `scripts/dashboard_drift_check.py`'s own `_load_generate` already uses (and the story spec explicitly authorized reusing it, "never reimplemented, to avoid drift"), so it is an inherited, deliberate design tradeoff of the whole "reuse the original script's parsers" family, not a defect introduced by this port. Worth a future decision (parse the reused attributes without executing the whole module, or accept the tradeoff explicitly in the independence meta-test Story 6.10 builds) rather than a unilateral redesign here.
  resolution: HALF resolved by Story 6.9 (2026-08-09, coordinator-requested follow-up) — `gather_check_layout` no longer dynamically execs anything at all: `check_layout.py`'s own `check()`/`_rows()`/`_serve()`/module constants moved into `board.py` as permanent code (forced by 6.9 deleting the origin file; a dynamic load of a deleted file cannot merely be "a tradeoff", it is a permanent failure). `gather_dashboard_drift`'s dynamic exec of `docs/dashboard/generate.py` is UNCHANGED and unaffected — that file is not retired, is explicitly outside this story's Surface, and the independence-boundary concern this entry names remains fully live for it.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: closed
  severity: low
  resolution: 2026-10-01 — obsolete: board.py's current gather_dashboard_drift/_gather_dashboard_drift (lines ~1575-1625) and gather_check_layout (lines ~1710-1755) no longer dynamically exec_module anything at all -- both were reduced to pure file-existence/pixi.toml-text checks once the Guildhall console was retired (2026-09-14, per board.py's own section-header comments at lines ~1628-1658). Neither named function still executes Marshal-owned code.
  verified: 2026-10-01 — OBSOLETE — evidence in resolution. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/4 present (absent: _bmad-output/implementation-artifacts/spec-6-5-the-board-verdicts-come-home.md, docs/dashboard/check_layout.py, docs/dashboard/generate.py…); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-5-3: `gather_check_layout`'s browser orchestration (`_run_check_layout`) loses already-collected FAIL findings if `playwright` raises partway through the width/font-pressure sweep (e.g. a page crash on width N after widths 1..N-1 already produced real chip-overlap FAILs) — the whole result is discarded and replaced by one generic WARN via the `degrade_on_exception` wrap, rather than the partial results being preserved.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-5-the-board-verdicts-come-home.md`
  summary: `gather_check_layout`'s browser orchestration (`_run_check_layout`) loses already-collected FAIL findings if `playwright` raises partway through the width/font-pressure sweep (e.g. a page crash on width N after widths 1..N-1 already produced real chip-overlap FAILs) — the whole result is discarded and replaced by one generic WARN via the `degrade_on_exception` wrap, rather than the partial results being preserved.
  evidence: Identified by adversarial review; not reproduced live (no `playwright` in this package's own pixi env — see the story spec's Boundaries). Confirmed by code inspection: `_run_check_layout` accumulates `raw_findings`/`measured` in local variables with no incremental persistence, so a mid-loop exception unwinds past all of it into `degrade_on_exception`'s catch-all. Slightly BETTER than the original `docs/dashboard/check_layout.py::main()`, which has no top-level exception guard around the per-width loop at all and would let the same failure escape as an uncaught traceback — so this is a lower-priority refinement (preserve partial results), not a regression from the original's own behavior. No production caller exists yet for `gather_check_layout`.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: closed
  severity: low
  resolution: 2026-10-01 — obsolete: `_run_check_layout` no longer exists in board.py. Its own removal is documented in-file (lines ~1639-1651): deleted 2026-09-14 as dead code with 'NO live caller at all', verified by an AST call-graph pass and a byte-identical --json findings comparison before/after.
  verified: 2026-10-01 — OBSOLETE — evidence in resolution. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-6-5-the-board-verdicts-come-home.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-5-4: `sources/board.py` reads the SAME `sprint-status-ledger.yaml` with two different parsers in one module — `_ledger_rows` (a hand-rolled `line.partition(":")`, feeding INV-C) and `generate.py`'s real `parse_sprint_status` (a regex that strips inline comments and rejects quoted values, feeding `gather_dashboard_drift`) — so a single ledger row can be read two ways and the two gathers can contradict each other about the same file in one Doctor run.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-5-the-board-verdicts-come-home.md`
  summary: `sources/board.py` reads the SAME `sprint-status-ledger.yaml` with two different parsers in one module — `_ledger_rows` (a hand-rolled `line.partition(":")`, feeding INV-C) and `generate.py`'s real `parse_sprint_status` (a regex that strips inline comments and rejects quoted values, feeding `gather_dashboard_drift`) — so a single ledger row can be read two ways and the two gathers can contradict each other about the same file in one Doctor run.
  evidence: Identified by adversarial review; confirmed by inspection, latent today. A row `1-1-foo: done  # landed in PR #331` yields `"done  # landed in PR #331"` from `_ledger_rows`, so INV-C's `l_done` under-counts by one and fires a spurious `board-diverges-from-ledger` FAIL, while the sibling `gather_dashboard_drift` reads `done` correctly and reports clean. No live ledger carries an inline comment today (verified: 0 hits across all 8 project ledgers), so nothing is wrong now. The two parsers exist because each was preserved verbatim from its OWN source script, which this story's Boundaries explicitly required ("preserve, don't redesign") and whose rationale the module docstring already records under "Two independent `data.js` readers, deliberately not unified" — the same tradeoff, one level down. Unifying them means deciding which parser is canonical for the ledger, which is the same key/value-grammar decision the already-recorded `DONE_RE`/Route-3-alias entries turn on and belongs with them, not to this review pass. Related to this repo's own standing principle "measure with the real parser, never an ad-hoc regex" — `parse_sprint_status` is already imported in this module and would be the natural winner.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: closed
  severity: low
  resolution: 2026-10-01 — obsolete: The second parser this entry names (docs/dashboard/generate.py's `parse_sprint_status`, feeding gather_dashboard_drift) no longer exists -- generate.py is deleted and the current `_gather_dashboard_drift` (board.py lines 1586-1625) does not read the sprint ledger at all any more (it only checks retired-file/retired-pixi-task presence). Only `_ledger_rows` (line 563) remains, feeding INV-C's chain-completeness check alone -- there is no second gather left to contradict it.
  verified: 2026-10-01 — OBSOLETE — evidence in resolution. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-6-5-the-board-verdicts-come-home.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-5-5: `_run_check_layout` — the only genuinely NEW code in this port (the browser/HTTP orchestration; everything else reuses the original scripts' own functions) — has no effective automated coverage: no test names it, and the single end-to-end test that would exercise it is `playwright`-gated (always skipped in this package's pixi env) and asserts only tautologies.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-5-the-board-verdicts-come-home.md`
  summary: `_run_check_layout` — the only genuinely NEW code in this port (the browser/HTTP orchestration; everything else reuses the original scripts' own functions) — has no effective automated coverage: no test names it, and the single end-to-end test that would exercise it is `playwright`-gated (always skipped in this package's pixi env) and asserts only tautologies.
  evidence: Identified by adversarial review. `grep -rn "_run_check_layout"` returns hits only inside `board.py` itself. The gated test's three assertions are `assert findings`, `all(f.source is Source.CHECK_LAYOUT)` (guaranteed by construction) and `all(f.status in (OK, FAIL, WARN))` (tautological — `DoctorStatus` has exactly those three members), so it would pass whether the layout is clean, catastrophically broken, or unmeasurable. Two real defects in this exact uncovered region survived to the follow-up review and were fixed there (a narrow `except ImportError` around the playwright import letting an installed-but-broken playwright escape the gather; a `shutdown()` without `server_close()` leaking one listening socket per call), which is direct evidence the gap hides regressions. Not closable within this story: the Boundaries forbid adding `playwright` as a `pyforge-doctor` dependency, so real coverage needs either a fake-browser seam (inject the `sync_playwright` factory, which `_run_check_layout` already takes as a parameter — the cheap option) or an opt-in CI lane that installs playwright. The assertions were left as-is rather than tightened blind, since they cannot be executed in this environment to confirm a tightened form still passes.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: closed
  severity: low
  resolution: 2026-10-01 — obsolete: Same removal as DW-FU-6-5-3: `_run_check_layout` (the only genuinely new, untested orchestration code the entry is about) was deleted 2026-09-14 as a dead-code island with no live caller.
  verified: 2026-10-01 — OBSOLETE — evidence in resolution. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-6-5-the-board-verdicts-come-home.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-5-6: `_load_foreign_module` cleans up only its OWN `sys.modules` key, so the TRANSITIVE imports the exec'd file performs stay cached under their own names — `docs/dashboard/generate.py` does `from bmad_drift_check import GUILD_DREAMS, STATIONS`, so calling `gather_dashboard_drift` for two DIFFERENT targets in one process silently gives the second target the FIRST target's `bmad_drift_check`, and therefore a verdict computed from the wrong tree.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-5-the-board-verdicts-come-home.md`
  summary: `_load_foreign_module` cleans up only its OWN `sys.modules` key, so the TRANSITIVE imports the exec'd file performs stay cached under their own names — `docs/dashboard/generate.py` does `from bmad_drift_check import GUILD_DREAMS, STATIONS`, so calling `gather_dashboard_drift` for two DIFFERENT targets in one process silently gives the second target the FIRST target's `bmad_drift_check`, and therefore a verdict computed from the wrong tree.
  evidence: Reproduced live by adversarial review with two tmp targets carrying different `scripts/probe_mod.py` contents: `target A -> TARGET-A`, then `target B -> TARGET-A`. A previous review pass rejected the adjacent fixed-`sys.modules`-key finding on the (correct) grounds that each call's RETURN VALUE is the freshly-`exec_module`'d object and is never re-fetched from the cache — that reasoning holds for the loader's own key but does not cover transitive modules, which is where the contamination actually lives. Not fixed here because the honest fix is a design decision, not a patch: snapshotting and restoring the whole of `sys.modules` around an `exec_module` strands module objects and can break legitimately-shared stdlib/third-party caching, so the alternative (accept single-target-per-process, and say so) may well be the right answer. No production caller exists yet (this story wires nothing into `__main__.py`), and Doctor's CLI runs against one target per process, so nothing is wrong today. Belongs with the already-recorded "Doctor `exec_module`s two Marshal-owned files as trusted code" entry — the same "reuse the original script's parsers by executing them" tradeoff, one level deeper — and wants resolving together with it.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: closed
  resolution: Story 41-3-the-board-factory-hygiene-and-status-body-sources-read-frontmatter-one-way
  verified: 2026-10-04 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:520

  severity: medium
  verified: 2026-10-01 — STANDS — board.py's `_load_foreign_module` (lines 1437-1494) is unchanged in the relevant respect: it only pops its OWN `mod_name` key from sys.modules on failure, never on success, and never touches any transitive import the loaded file performs. The live caller has changed: `gather_dashboard_drift`/`gather_check_layout` no longer use it (see DW-FU-6-5-2), but `_gather_chain_layers_audit` -> `_load_dashboard_generate` now loads `target/scripts/fleet_scan.py` through the same helper, so the identical cross-target contamination risk (a second `target` in the same process inheriting the first target's cached transitive imports) still exists, just via a different file. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/3 present (absent: _bmad-output/implementation-artifacts/spec-6-5-the-board-verdicts-come-home.md, docs/dashboard/generate.py, scripts/probe_mod.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-5-7: `Source.CHECK_LAYOUT` is registered `scope="repo"`, but `gather_check_layout` binds a loopback TCP listener and drives Chromium across every width x font-pressure combination — which is not what that field's own documented gloss ("reads only tracked files/git history, runs anywhere") describes, and cannot meet the 5-second NFR-4 budget `doctor check` holds.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-5-the-board-verdicts-come-home.md`
  summary: `Source.CHECK_LAYOUT` is registered `scope="repo"`, but `gather_check_layout` binds a loopback TCP listener and drives Chromium across every width x font-pressure combination — which is not what that field's own documented gloss ("reads only tracked files/git history, runs anywhere") describes, and cannot meet the 5-second NFR-4 budget `doctor check` holds.
  evidence: Identified by adversarial review; confirmed by inspection. The registration is faithful to this story's spec, which mandates "the scope each script's own current `DETECTOR` dict already declares (preserve, don't redesign)" and names `scope="repo"` for `CHECK_LAYOUT` in its Code Map, so changing it here would be an unauthorized redesign — it is recorded rather than corrected. Nothing dispatches the gather yet, so there is no live consequence today; the decision becomes load-bearing in Story 6.9, which wires these three sources into `__main__.py`, because `_category_in_scope` (`__main__.py:312`) reads `sources.scope_for` live and `tests/unit/test_check_speed_budget.py:42` enforces the 5s budget a browser sweep cannot meet. The three plausible resolutions (re-scope to `"runtime"`; add a third scope for "needs a browser"; keep `"repo"` and gate the gather behind an explicit opt-in flag) all belong to 6.9's own design, not to this port. A comment naming the tension was added to the registry row so 6.9 does not have to rediscover it.
  resolution: Decided consciously by Story 6.9 (2026-08-09), not inherited silently — kept `scope="repo"`, matching the existing `DETECTOR`/registry declaration and matching `.github/workflows/detectors.yml`'s own existing browser provisioning ("for the layout gate" under `--scope repo`), which is already built assuming this. No scope taxonomy change. This story's own dispatcher (`python -m pyforge.doctor.sources <name>`) is target-less and does NOT wire these sources into `__main__.py`'s `--engines`/`--env`/`--durability` categories at all (Never clause), so `_category_in_scope`/the NFR-4 budget test never actually reach `check-layout` — the load-bearing concern this entry named does not materialize under this story's design. See spec-6-9's Design Notes ("CHECK_LAYOUT's scope").
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  severity: medium
  resolution: 2026-10-01 — board.py's current gather_check_layout (lines 1710-1755) no longer binds any TCP listener or launches Chromium -- it is now two Path.is_file() checks against retired console files. The scope='repo' declaration for Source.CHECK_LAYOUT (sources/__init__.py) is now honest: the gather reads only tracked-file presence and completes in microseconds, well inside the NFR-4 5s budget.
  verified: 2026-10-01 — RESOLVED — evidence in resolution. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/3 present (absent: _bmad-output/implementation-artifacts/spec-6-5-the-board-verdicts-come-home.md, tests/unit/test_check_speed_budget.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-5-8: INV-A decides whether an open Spec has been decomposed with a bare SUBSTRING test (`if bare not in prose and slug not in prose`), so a Spec whose slug is a prefix of another slug mentioned anywhere in the PRD/epics prose is silently treated as decomposed — a false negative in the one check whose stated purpose is making "we chose not to" distinguishable from "nobody noticed".

- source_spec: `_bmad-output/implementation-artifacts/spec-6-5-the-board-verdicts-come-home.md`
  summary: INV-A decides whether an open Spec has been decomposed with a bare SUBSTRING test (`if bare not in prose and slug not in prose`), so a Spec whose slug is a prefix of another slug mentioned anywhere in the PRD/epics prose is silently treated as decomposed — a false negative in the one check whose stated purpose is making "we chose not to" distinguishable from "nobody noticed".
  evidence: Identified by adversarial review (edge-case walk); not reproduced against live data — no current slug pair in this repo collides. The test is verbatim from `scripts/chain_completeness_check.py`, unchanged by this port, so it is a pre-existing detector weakness surfaced incidentally rather than anything this story introduced, and the story's Boundaries require the invariants port with identical behavior. The fix is a word-boundary match (`re.search(rf"\b{re.escape(bare)}\b", prose)`), but it must land in the ORIGINAL script and the port together or the two detectors disagree — which makes it Story 6.9's business (that story owns reconciling the scripts with their Doctor ports), not this review pass's. Reachable in practice as soon as a station names a Spec `spec-foo` alongside a `spec-foo-bar`, a shape this repo already uses elsewhere.
  resolution: Resolved by deletion (Story 6.9, 2026-08-09) — `scripts/chain_completeness_check.py` is deleted; the "must land in both or they disagree" premise no longer holds. The inherited word-boundary gap itself is not patched (this story's Boundaries don't ask for it), only its two-copies blocking reason.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: closed
  resolution: Story 41-3-the-board-factory-hygiene-and-status-body-sources-read-frontmatter-one-way
  verified: 2026-10-04 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:612

  severity: medium
  verified: 2026-10-01 — STANDS — board.py line 921: `if bare not in raw_prose and slug not in raw_prose:` is unchanged, still a bare substring test with no word-boundary guard. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/implementation-artifacts/spec-6-5-the-board-verdicts-come-home.md, scripts/chain_completeness_check.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-5-9: The port MOVED the dynamic-import trust boundary: both original scripts resolve the file they `exec_module` from their OWN `__file__` (`REPO_ROOT = Path(__file__).resolve().parent.parent`, `HERE = Path(__file__).resolve().parent`), so they can only ever execute their own repo's `generate.py`/`check_layout.py`. `sources/board.py` resolves both from the caller-supplied `target`, so once Story 6.9 wires these gathers into `__main__.py` (whose `--target`/`path` argument becomes `Path(args.path)` from argv), `doctor check /some/untrusted/checkout` executes that checkout's two Python files with the Doctor process's full privileges before any read-only judgement runs.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-5-the-board-verdicts-come-home.md`
  summary: The port MOVED the dynamic-import trust boundary: both original scripts resolve the file they `exec_module` from their OWN `__file__` (`REPO_ROOT = Path(__file__).resolve().parent.parent`, `HERE = Path(__file__).resolve().parent`), so they can only ever execute their own repo's `generate.py`/`check_layout.py`. `sources/board.py` resolves both from the caller-supplied `target`, so once Story 6.9 wires these gathers into `__main__.py` (whose `--target`/`path` argument becomes `Path(args.path)` from argv), `doctor check /some/untrusted/checkout` executes that checkout's two Python files with the Doctor process's full privileges before any read-only judgement runs.
  evidence: Identified by adversarial review; the execution itself is demonstrated by the branch's own test `test_a_failed_generate_py_import_leaves_no_module_and_no_path_entry`, which writes `sys.path.insert(0, '/tmp/EVIL-GENERATE-PROBE')` into a tmp target's `generate.py` and observes it run. `_load_foreign_module`'s docstring frames its three hardenings (sys.path snapshot, sys.modules cleanup, SystemExit conversion) as "guarding the Doctor PROCESS from a file it does not own" — the right threat model, applied to everything except whether the file should be executed at all. DISTINCT from the already-recorded "Doctor `exec_module`s two Marshal-owned files as trusted code" entry: that one is about trusting Marshal's files inside the judge that grades Marshal, within one repo; this one is about the target becoming an arbitrary path. Not patchable here — the story's Boundaries mandate the dynamic-load technique ("preserve, don't redesign") and forbid touching `__main__.py`, and the resolutions (refuse a non-self target, parse the reused attributes without executing, or document `target` as trusted input) are all Story 6.9's design calls. No live exposure today: nothing dispatches these gathers. status_note: Story 6.9 (2026-08-09) did NOT trigger this — its own dispatcher (`python -m pyforge.doctor.sources <name>`) takes no `--target`/path argument at all (Boundaries: "always judges the repo it runs in"), and `__main__.py`'s verb dispatch is untouched (Never clause). The predicted trigger ("once Story 6.9 wires these gathers into `__main__.py`") did not happen. STILL OPEN for whichever future story adds a `doctor check --target <path>` wiring — recorded here, not closed, so that story inherits the risk consciously rather than rediscovering it.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  severity: high
  resolution: 2026-10-02 — Story 40.1: `locate_checkout_script` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__init__.py:625`) resolves `scripts/<name>` from the checkout Doctor itself lives in (walk up from its own `__file__`), never from `target`. `board._load_dashboard_generate` (board.py:1524, the live `scripts/fleet_scan.py` load behind `chain-completeness --layers --project <slug>`) and `factory._load_pixi_env_matrix_module` (factory.py:1480) both load through it; outside any checkout it raises `FileNotFoundError`, which the existing `chain-layers-audit-unevaluable` and `bmad-drift-unevaluable` paths report. The factory loader also gained the `sys.path` / `sys.modules` cleanup `_load_foreign_module` has. `target` still supplies the data (REPO_ROOT / DREAMS_DIR re-point; the Dream and lock arguments). Pinned by `test_the_judged_trees_fleet_scan_is_data_never_executed` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_layers_audit.py`) and `test_the_judged_trees_pixi_env_matrix_script_is_data_never_executed` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_factory.py`), each mutation-checked and each with a sensitivity twin that re-points the locator at `target` and sees the probe run.
  verified: 2026-10-02 — RESOLVED — evidence in resolution; board.py:1524 and factory.py:1480 load through locate_checkout_script (sources/__init__.py:625), and the planted probe script in a judged tree is never executed. (Story 40.1)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-6-5-the-board-verdicts-come-home.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-5-10: All three originals (`scripts/chain_completeness_check.py`, `scripts/dashboard_drift_check.py`, `docs/dashboard/check_layout.py`) still run as live fleet detectors alongside their Doctor ports, with nothing keeping the two copies in step — and `chain_completeness`'s `DEFERRED_SPECS` makes this sharper than the Story 6.4 case, because it is an operator-edited constant that a station updates when it records a Spec exemption.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-5-the-board-verdicts-come-home.md`
  summary: All three originals (`scripts/chain_completeness_check.py`, `scripts/dashboard_drift_check.py`, `docs/dashboard/check_layout.py`) still run as live fleet detectors alongside their Doctor ports, with nothing keeping the two copies in step — and `chain_completeness`'s `DEFERRED_SPECS` makes this sharper than the Story 6.4 case, because it is an operator-edited constant that a station updates when it records a Spec exemption.
  evidence: `scripts/detectors.py:63-66` globs `scripts/*_check.py` AND `docs/dashboard/check_*.py`, so all three originals still execute; `grep -rn "DEFERRED_SPECS\|OPEN_SPEC_STATUSES" tests/ src/` returns only comments and a docstring — no test compares the two implementations. Concrete failure: an operator adds a fourth entry to `DEFERRED_SPECS` in `scripts/chain_completeness_check.py` (the file the runbook names) and not in `board.py`; the repo-root detector reports clean while `doctor check` reports a `spec-not-decomposed` FAIL for a Spec whose exemption is on record — two Doctor-blessed detectors contradicting each other on the same tree. Behavioral parity was verified by hand during this review (both gathers reproduce their scripts' output exactly: 1 and 5 findings, identical text), which is precisely the check nothing automates. Same class as the already-recorded Story 6.4 entry for `ledger_regression_check.py`/`story_status_check.py`, and it wants the same resolution (Story 6.9 retires the originals); recorded separately because it covers three different scripts plus the hand-edited-constant hazard the 6.4 entry does not have. Cheap mitigations available before 6.9: a shared-fixture parity test, or a comment in each script naming its Doctor port.
  resolution: Resolved by deletion (Story 6.9, 2026-08-09) — this exact hazard had ALREADY happened, not merely predicted: `scripts/chain_completeness_check.py`'s `DEFERRED_SPECS` gained a fourth entry (`spec-secure-live-dashboards`, added the same day) that `board.py`'s copy lacked, reproduced live during this story's own pre-deletion parity verification (`chain-completeness` reported a false `spec-not-decomposed` FAIL for pyforge-steward that the origin script did not). Fixed by syncing `board.py`'s `DEFERRED_SPECS` before deletion, then deleting `scripts/chain_completeness_check.py`/`scripts/dashboard_drift_check.py`/`docs/dashboard/check_layout.py` — the "two live copies" premise no longer holds because only one copy exists.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: closed
  severity: low
  resolution: 2026-10-01 — obsolete: scripts/chain_completeness_check.py, scripts/dashboard_drift_check.py, and docs/dashboard/check_layout.py are all deleted (commit c698d4b1ad1, 2026-08-10). No second live implementation remains to drift out of parity with board.py's ports.
  verified: 2026-10-01 — OBSOLETE — evidence in resolution. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/7 present (absent: _bmad-output/implementation-artifacts/spec-6-5-the-board-verdicts-come-home.md, docs/dashboard/check_*.py, docs/dashboard/check_layout.py…); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-6-2: `spec-pyforge-doctor`'s own `spec-surface` baseline (`scripts/.spec-surface-baseline.json`) has been drifting, unreconciled, since Story 6.2 — every file the ledger/board/chain ports have added (`sources/board.py`, `sources/ledger.py`, `sources/chain.py`, all their test files, this story's `pyproject.toml`/`__main__.py`/`models.py`/schema/`sources/__init__.py` edits) reports `[drift]` because `.memlog.md` never moved and `--write-baseline` was never re-run, and the epic's own Story 6.9 AC never actually schedules reconciling THIS spec's baseline (it only retires the `scripts/` shims and the two OTHER specs, `spec-regenerable-factory`/`spec-surface-drift-reconciliation`, that govern those retired files).

- source_spec: `_bmad-output/implementation-artifacts/spec-6-6-the-chain-verdicts-come-home.md`
  summary: `spec-pyforge-doctor`'s own `spec-surface` baseline (`scripts/.spec-surface-baseline.json`) has been drifting, unreconciled, since Story 6.2 — every file the ledger/board/chain ports have added (`sources/board.py`, `sources/ledger.py`, `sources/chain.py`, all their test files, this story's `pyproject.toml`/`__main__.py`/`models.py`/schema/`sources/__init__.py` edits) reports `[drift]` because `.memlog.md` never moved and `--write-baseline` was never re-run, and the epic's own Story 6.9 AC never actually schedules reconciling THIS spec's baseline (it only retires the `scripts/` shims and the two OTHER specs, `spec-regenerable-factory`/`spec-surface-drift-reconciliation`, that govern those retired files).
  evidence: Running `python scripts/spec_surface_check.py --json` against the live repo (post-6.6) reports 23 `[drift]` findings against `pyforge-doctor/spec-pyforge-doctor`, including files added by 6.4 and 6.5 (`sources/board.py`, `sources/ledger.py`, `test_sources_board_*.py`, `test_sources_ledger*.py`) — confirming this predates 6.6 and is not caused by it; adopted by the review pass rather than reject-as-noise because the spec's own `.memlog.md` explicitly anticipated it ("Expect this baseline to lag again the moment that lands, and reconcile it as part of that epic") without naming which story actually owns running `--write-baseline --spec pyforge-doctor/spec-pyforge-doctor`.
  resolution: Resolved by Story 6.9 (2026-08-09), which took ownership despite its narrow AC text not scheduling it: named this story's own changed paths (`sources/factory.py`, `sources/board.py`, `sources/__main__.py`, `tests/unit/test_sources_dispatch.py`) in `spec-pyforge-doctor`'s memlog, then ran `--write-baseline --spec pyforge-doctor/spec-pyforge-doctor` (via the origin script, temporarily restored for this one operation since `--write-baseline` was deliberately never ported into the read-only Doctor library) in the same change. `python -m pyforge.doctor.sources spec-surface` now reports clean for this spec.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  severity: low
  resolution: 2026-10-01 — Running the live spec-surface detector against this repo today (`python -m pyforge.doctor.sources spec-surface --json`) returns zero drift findings for spec-pyforge-doctor or any other project (single OK Finding, 25,324 files governed/allowlisted). The baseline has since been reconciled via --write-baseline at some point after 2026-09-02.
  verified: 2026-10-01 — RESOLVED — evidence in resolution. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/3 present (absent: _bmad-output/implementation-artifacts/spec-6-6-the-chain-verdicts-come-home.md, tests/unit/test_sources_dispatch.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-6-3: `mcp` is declared in `pyproject.toml`'s `dependencies` and annotated in the root `pixi.toml` as "also a package run-dep", but was never added to `src/shared/packages/pyforge-doctor/pixi.toml`'s `[package.run-dependencies]` — so the built `.conda` does not depend on it and `import pyforge.doctor.sources.atlas` raises `ModuleNotFoundError` on a standalone conda install.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-6-the-chain-verdicts-come-home.md`
  summary: `mcp` is declared in `pyproject.toml`'s `dependencies` and annotated in the root `pixi.toml` as "also a package run-dep", but was never added to `src/shared/packages/pyforge-doctor/pixi.toml`'s `[package.run-dependencies]` — so the built `.conda` does not depend on it and `import pyforge.doctor.sources.atlas` raises `ModuleNotFoundError` on a standalone conda install.
  evidence: Confirmed by inspection: `[package.run-dependencies]` carries only `python >=3.14` and `jsonschema` (plus `pyyaml`, added by this review pass), while `pyproject.toml` lists `jsonschema`, `mcp>=1.28.1`, `PyYAML>=6.0`. The root `pixi.toml` comment on the `mcp = ">=2.0.0"` line says "also a package run-dep", so the omission is an oversight rather than a deliberate exclusion — and the two pins disagree besides (`>=2.0.0` in the feature table vs `mcp>=1.28.1` in `pyproject.toml`). Pre-existing since Story 2.1 (`sources/atlas.py`), not introduced here; this pass fixed only the identical `pyyaml` defect it did introduce. Same failure class as pyforge-warden's own recorded `AUD-WARDEN-010`. The fix is one line plus a pin reconciliation, but choosing WHICH pin is authoritative is a decision this review pass should not make unilaterally.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  severity: low
  resolution: 2026-10-01 — src/shared/packages/pyforge-doctor/pixi.toml's `[package.run-dependencies]` (line 31) now declares `mcp = ">=1.28.1"`, matching pyproject.toml's own floor. The omission this entry described is fixed.
  verified: 2026-10-01 — RESOLVED — evidence in resolution. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/2 present (absent: _bmad-output/implementation-artifacts/spec-6-6-the-chain-verdicts-come-home.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-6-4: `_tracked_files` calls `git ls-files` without `-c core.quotePath=false`, so git C-quotes any tracked path containing a non-ASCII byte (e.g. `"docs/caf\303\251.md"`) — the quoted string matches no `surface:` glob and no allowlist pattern, producing a spurious `ungoverned` FAIL while the real file's drift goes unmeasured.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-6-the-chain-verdicts-come-home.md`
  summary: `_tracked_files` calls `git ls-files` without `-c core.quotePath=false`, so git C-quotes any tracked path containing a non-ASCII byte (e.g. `"docs/caf\303\251.md"`) — the quoted string matches no `surface:` glob and no allowlist pattern, producing a spurious `ungoverned` FAIL while the real file's drift goes unmeasured.
  evidence: Identified by adversarial edge-case review; confirmed by inspection of both implementations. `scripts/spec_surface_check.py:127` runs `subprocess.run(["git", "-C", str(REPO_ROOT), "ls-files"])` with the same default quoting, so the port is FAITHFUL here and the defect is inherited, not introduced — which is why it is recorded rather than patched (this story's Boundaries mandate porting the comparison logic verbatim, and diverging in only one of the two live copies would make the repo-root detector and the Doctor port disagree on the same tree). Not reproduced against live data: no tracked path in this repo currently carries a non-ASCII byte. Wants fixing in the original and the port together — Story 6.9's business, which owns reconciling the scripts with their ports. Distinct from the already-fixed `UnicodeDecodeError` guard on the same function: that one covers git's output being undecodable, this one covers git deliberately escaping it into valid ASCII.
  resolution: Resolved by deletion (Story 6.9, 2026-08-09) — `scripts/spec_surface_check.py` is deleted; the "fixing in the original and the port together" premise no longer holds because only the port remains. The inherited `core.quotePath` gap itself is not patched (this story's Boundaries don't ask for it), only its two-copies blocking reason.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  resolution: 2026-10-03 — The script twin of DW-doctor-38-2: `tracked_files` (`scripts/spec_surface_check.py:257`) reads `git -c core.quotePath=false ls-files -z` (`scripts/spec_surface_check.py:264`) and splits on NUL, exactly as `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:2017` does, so the stamp and the detector agree on what is tracked. Landed as doctor Story 41.1.
  verified: 2026-10-03 — RESOLVED — re-read at the landing HEAD: the read is at `scripts/spec_surface_check.py:264`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py::test_stamp_script_tracked_files_reads_non_ascii_paths_literally` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py:1692`), which asserts the script's and chain's tracked sets are equal on a non-ASCII path.
  severity: low
  verified: 2026-10-01 — STANDS — chain.py's `_tracked_files` (lines ~1822-1836) still calls plain `run_git(target, ["ls-files"])` with no quotePath override. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/2 present (absent: _bmad-output/implementation-artifacts/spec-6-6-the-chain-verdicts-come-home.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-6-5: All three source-independence tests (`test_sources_chain_independence.py`, `test_sources_ledger_independence.py`, `test_sources_board_independence.py`) skip every relative import (`if node.level: continue`) on the premise that a relative import is "never a station" — but these modules live at `pyforge.doctor.sources.*`, so a level-3 relative import resolves straight into the `pyforge` namespace and `from ...marshal import x` would pass all three tests.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-6-the-chain-verdicts-come-home.md`
  summary: All three source-independence tests (`test_sources_chain_independence.py`, `test_sources_ledger_independence.py`, `test_sources_board_independence.py`) skip every relative import (`if node.level: continue`) on the premise that a relative import is "never a station" — but these modules live at `pyforge.doctor.sources.*`, so a level-3 relative import resolves straight into the `pyforge` namespace and `from ...marshal import x` would pass all three tests.
  evidence: Identified independently by adversarial review; confirmed by reading `test_sources_chain_independence.py:37` and its two siblings, which carry the identical line and the identical premise. The Charter §6 guard these files exist to enforce — "the Doctor holds the verdict on the Marshal's own conformance", which is only meaningful if Doctor's judgement never routes through Marshal's code — therefore has a real hole: the AST scan skips the import form, and the companion textual test only inspects string constants. Not exploited today (no relative import in any of the three modules reaches past `..`), and not caused by this story, which copied the established sibling pattern verbatim as its Boundaries require. Fixing it in chain's test alone would leave two of three guards holed, so it wants one change across all three files.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  severity: high
  resolution: 2026-10-01 — Same consolidation as DW-FU-6-6-12: tests/meta/test_source_independence.py (lines ~198-242) now uses `_resolve_relative(node.level, node.module)` for every module under test instead of the buggy `if node.level: continue` skip, closing the guard hole this entry describes for all modules at once, not just chain.py's own.
  verified: 2026-10-01 — RESOLVED — evidence in resolution. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-6-6-the-chain-verdicts-come-home.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-6-6: `_spec_entry` iterates `covers-dreams:` with `for c in (fm.get("covers-dreams") or [])`, so a value written as a scalar string instead of a YAML block sequence is iterated CHARACTER BY CHARACTER — the consolidated Dream is still reported FAIL `dream-without-spec` (a false gating failure) while any one-character Dream slug would be silently marked covered.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-6-the-chain-verdicts-come-home.md`
  summary: `_spec_entry` iterates `covers-dreams:` with `for c in (fm.get("covers-dreams") or [])`, so a value written as a scalar string instead of a YAML block sequence is iterated CHARACTER BY CHARACTER — the consolidated Dream is still reported FAIL `dream-without-spec` (a false gating failure) while any one-character Dream slug would be silently marked covered.
  evidence: Identified independently by both review lenses; confirmed by inspection. `covers-dreams: docs/dreams/foo.md` is a plausible authoring slip (the adjacent `owner-dream:` IS a scalar), and it parses CLEANLY through `yaml.safe_load`, so neither `_frontmatter`'s shape guard nor `_append_spec_entry`'s per-spec isolation fires — there is no WARN, only a wrong verdict. `scripts/dream_chain_check.py:137-140` and `:150-153` carry the identical expression, so the port is faithful and the defect is inherited; recorded rather than patched for the same reason as the `core.quotePath` entry — diverging in one of two live copies makes the two detectors disagree, so it belongs to Story 6.9's reconciliation. Fix is a two-line coercion (`raw = fm.get("covers-dreams") or []; raw = [raw] if isinstance(raw, str) else raw`) in both files.
  resolution: Resolved by deletion (Story 6.9, 2026-08-09) — `scripts/dream_chain_check.py` is deleted; the "diverging in one of two live copies" premise no longer holds because only the port remains. The inherited scalar-vs-list parsing gap itself is not patched (this story's Boundaries don't ask for it), only its two-copies blocking reason.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  resolution: 2026-10-03 — `_spec_entry` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:488`) reads `covers-dreams:` through `_covers_dreams_values` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:465`): a scalar is the one-item list it means (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:481`), and any other non-list shape raises (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:485`), which `_append_spec_entry`'s per-spec isolation turns into one named WARN, so a string is never iterated character by character into one finding per letter. Landed as doctor Story 41.1.
  verified: 2026-10-03 — RESOLVED — re-read at the landing HEAD: the coercion is at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:465` and is called at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:500`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_dream_chain.py::test_a_bare_covers_dreams_scalar_covers_that_one_dream` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_dream_chain.py:869`) and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_dream_chain.py::test_a_covers_dreams_shape_nobody_writes_is_one_warn_not_a_crash` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_dream_chain.py:894`).
  severity: medium
  verified: 2026-10-01 — STANDS — chain.py:477 `"covers": [(c or "").split("/")[-1].removesuffix(".md") for c in (fm.get("covers-dreams") or [])]` is unchanged -- a scalar string value still iterates character-by-character. Confirmed this specific malformation does NOT raise (so it is not caught by the newer per-spec isolation added around `_spec_entry` in `_append_spec_entry`, lines 613-629, which only catches actual exceptions like the sibling owner-dream-as-list AttributeError case). Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/implementation-artifacts/spec-6-6-the-chain-verdicts-come-home.md, scripts/dream_chain_check.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-6-7: `gather_spec_surface` gives no honest answer when `target` is a SUBDIRECTORY of a repo rather than its root — `git ls-files` succeeds and returns subdirectory-relative paths, `target.glob(SPEC_GLOB)` finds no specs, and the result is a storm of false `ungoverned` FAILs plus `no-baseline`, with nothing saying "this is not a monorepo root".

- source_spec: `_bmad-output/implementation-artifacts/spec-6-6-the-chain-verdicts-come-home.md`
  summary: `gather_spec_surface` gives no honest answer when `target` is a SUBDIRECTORY of a repo rather than its root — `git ls-files` succeeds and returns subdirectory-relative paths, `target.glob(SPEC_GLOB)` finds no specs, and the result is a storm of false `ungoverned` FAILs plus `no-baseline`, with nothing saying "this is not a monorepo root".
  evidence: Identified by adversarial review; the mechanism is confirmed by inspection (`_tracked_files` runs `run_git(target, ...)` with `cwd=target`, and both `SPEC_GLOB` and `ALLOWLIST_REL`/`BASELINE_REL` are resolved relative to `target`). This review pass FIXED the two sibling cases where the same root cause produced a SILENT false-clean verdict — `gather_dream_chain` and `gather_deferred_work` now WARN when their input trees are absent instead of reporting a confident OK — and deliberately left this one, because its failure mode is loud rather than silent: an operator sees dozens of FAILs, not a clean bill of health. It still deserves the same honest "not a monorepo root" WARN, but choosing the probe (`git rev-parse --show-toplevel` comparison vs. a marker-file check) is a design call shared with whatever Story 6.9 does when it wires these gathers behind `doctor check`'s own `path` argument. status_note: Story 6.9 (2026-08-09) did NOT wire these gathers behind `doctor check`'s `path` argument — its own dispatcher (`python -m pyforge.doctor.sources <name>`) takes no target argument at all and always judges the repo it runs in (Boundaries), and `__main__.py`'s verb dispatch is untouched (Never clause). STILL OPEN for whichever future story adds that wiring — recorded here, not closed.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  resolution: 2026-10-03 — `gather_spec_surface` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:2565`) resolves the repository top level (`_repo_top_level`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:2023`) and, when `target` is a subdirectory of it, emits ONE `spec-surface-unevaluable` WARN naming both paths (the guard at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:2610-2615`) instead of a storm of `ungoverned` FAILs for every file the subdirectory cannot see. Landed as doctor Story 41.1.
  verified: 2026-10-03 — RESOLVED — re-read at the landing HEAD: the guard is at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:2615`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py::test_a_subdirectory_target_is_one_warn_not_an_ungoverned_storm` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py:1591`).
  severity: medium
  verified: 2026-10-01 — STANDS — chain.py's gather_spec_surface (line 2302) and its helpers still resolve SPEC_GLOB/ALLOWLIST_REL/BASELINE_REL relative to the caller-supplied `target`, with no `git rev-parse --show-toplevel` normalization found anywhere in the file. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-6-6-the-chain-verdicts-come-home.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-6-8: `tests/unit/test_check_speed_budget.py` is a load-sensitive gate that now fails far more often than it passes on this machine — identical, unmodified code measured 4.21s, 4.25s, 4.38s, 4.53s, 4.61s, 4.70s, 5.25s, 5.28s, 5.29s, 5.71s, 6.88s, 7.07s, 7.71s, 7.72s, 9.13s, 9.51s and 10.46s against a hard 5.0s budget.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-6-the-chain-verdicts-come-home.md`
  summary: `tests/unit/test_check_speed_budget.py` is a load-sensitive gate that now fails far more often than it passes on this machine — identical, unmodified code measured 4.21s, 4.25s, 4.38s, 4.53s, 4.61s, 4.70s, 5.25s, 5.28s, 5.29s, 5.71s, 6.88s, 7.07s, 7.71s, 7.72s, 9.13s, 9.51s and 10.46s against a hard 5.0s budget.
  evidence: Observed while verifying this story: one full-suite run passed (672 passed) and the next six runs of the same test failed, with no code change between them. Not caused by this story — proven structurally, not just by timing: `doctor check` dispatches only the checks registered in `__main__.py`, `sources/__init__.py` has no `from . import chain`, and `grep chain src/.../doctor/__main__.py` is empty, so `sources/chain.py` is never imported during the measured run (this story deliberately wires nothing into `__main__.py`, per its own Boundaries). The spec's own Design Notes record the budget being set against a live measurement of "~2.1-2.5s combined ... ~2x headroom", so the environment is now running roughly 2-4x slower than when 5.0s was chosen. Left open rather than papered over with a raised constant: the honest options (re-measure and re-baseline the budget, switch from max to a median/percentile, or mark it as a benchmark excluded from the default gate) are a PRD SM-C1 decision, and silently loosening an NFR-4 gate is exactly the kind of change that should be deliberate.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  severity: medium
  verified: 2026-10-01 — STANDS — tests/unit/test_check_speed_budget.py still hardcodes `_BUDGET_SECONDS = 5.0` (unchanged) against a real, unmocked `doctor check` run over the whole monorepo, which now dispatches substantially more registered sources than at Story 6.6's time (~40 REGISTRY entries vs ~9 then, per sources/__init__.py). A single live run today (`pixi run --frozen -e pyforge-doctor python -m pytest .../test_check_speed_budget.py`) passed in 4.60s total across 3 iterations -- not reproduced as currently failing, but the same hardcoded, load-sensitive budget the entry described is unchanged, and default-check scope has grown. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/implementation-artifacts/spec-6-6-the-chain-verdicts-come-home.md, tests/unit/test_check_speed_budget.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  resolution: 2026-10-04 — story 41.4 — `test_check_speed_budget.py` runs one untimed warm-up and judges five timed runs by their median instead of the max of three. The 5.0s budget is unchanged; measured 2026-10-04: warm-up plus five runs in 10.9s, about 1.8s a run.
  verified: 2026-10-04 — RESOLVED — warm-up at `src/shared/packages/pyforge-doctor/tests/unit/test_check_speed_budget.py:49`, median at `src/shared/packages/pyforge-doctor/tests/unit/test_check_speed_budget.py:85`; `pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_check_speed_budget.py` exit 0.

### DW-FU-6-6-9: `_parse_surface`'s hand-rolled frontmatter reader recognises exactly one `surface:` spelling (a block sequence indented `  - `), so three other spellings that are perfectly valid YAML — a quoted glob (`  - "src/**"`), a flow sequence (`surface: [a, b]`), and any other indentation — parse "successfully" to an EMPTY surface, silently un-governing every file the spec owns with no `spec-surface-unevaluable` WARN to say anything went wrong.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-6-the-chain-verdicts-come-home.md`
  summary: `_parse_surface`'s hand-rolled frontmatter reader recognises exactly one `surface:` spelling (a block sequence indented `  - `), so three other spellings that are perfectly valid YAML — a quoted glob (`  - "src/**"`), a flow sequence (`surface: [a, b]`), and any other indentation — parse "successfully" to an EMPTY surface, silently un-governing every file the spec owns with no `spec-surface-unevaluable` WARN to say anything went wrong.
  evidence: Reproduced by adversarial edge-case review against live fixtures: a quoted glob yields the literal glob string `'"src/**"'` (matching nothing), and a flow sequence is skipped entirely, both leaving `globs == []`. The consequence is the same confidently-wrong pair the module's own `_parse_surface` docstring says it exists to prevent — every owned file reported FAIL `ungoverned` and every baselined one FAIL `drift ... removed` — except this path produces NO warning at all, because the parse did not raise. `scripts/spec_surface_check.py` carries the identical reader, so the port is faithful and the defect is inherited, not introduced; recorded rather than patched for the same reason as the `core.quotePath` and `covers-dreams` entries above (diverging in one of two live copies makes the repo-root detector and the Doctor port disagree on the same tree). No live SPEC.md currently uses any of the three unrecognised spellings, so nothing is mis-reported today. Belongs with Story 6.9's reconciliation; the fix is either a tolerant strip of surrounding quotes plus flow-sequence support, or a validation pass that raises (and therefore WARNs) on a `surface:` key that yields zero globs.
  resolution: Resolved by deletion (Story 6.9, 2026-08-09) — `scripts/spec_surface_check.py` is deleted; the "diverging in one of two live copies" premise no longer holds because only the port remains. The inherited quoted-glob/flow-sequence parsing gap itself is not patched (this story's Boundaries don't ask for it), only its two-copies blocking reason.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  resolution: 2026-10-03 — Both readers are now real YAML-frontmatter readers for `surface:` (quoted globs, flow sequences, any indent): `_parse_surface` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:1817`) and its script twin `parse_surface` (`scripts/spec_surface_check.py:197`). A `surface:` key that yields no globs emits `spec-surface-unevaluable` rather than reading as an empty governed set, which is the silent-governance-loss shape. An EXPLICITLY empty surface stays empty. Landed as doctor Story 41.1.
  verified: 2026-10-03 — RESOLVED — re-read at the landing HEAD: the readers are at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:1817` and `scripts/spec_surface_check.py:197`; pinned by the seven-shape `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py::test_parse_surface_reads_every_shape_a_human_writes` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py:1540`), `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py::test_a_declared_but_valueless_surface_is_unevaluable_not_empty` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py:1553`), `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py::test_an_explicitly_empty_surface_stays_empty_not_unevaluable` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py:1575`) and the twin-parity `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py::test_stamp_script_parse_surface_matches_chain` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py:1665`).
  severity: medium
  verified: 2026-10-01 — STANDS — chain.py's `_parse_surface` (lines 1685-1730) is unchanged: `if section and line.startswith(" - "):` still recognizes exactly one spelling. A quoted glob (` - "src/**"`) stores the literal quoted string (matching nothing); a flow sequence (`surface: [a, b]`) is skipped entirely (no following ` - ` lines), leaving `globs == []` with no error raised. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/2 present (absent: _bmad-output/implementation-artifacts/spec-6-6-the-chain-verdicts-come-home.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-6-10: Correction to the earlier `spec-pyforge-doctor` baseline-drift entry in this ledger (left unmodified, per the orchestrator's ownership of existing entries): its evidence line concludes the drift is "confirming this predates 6.6 and is not caused by it", which is true of the inherited findings but NOT of all of them — 9 of the live `[drift]` findings are Story 6.6's own files, so reconciling that baseline is partly this story's debt, not purely 6.2-6.5's.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-6-the-chain-verdicts-come-home.md`
  summary: Correction to the earlier `spec-pyforge-doctor` baseline-drift entry in this ledger (left unmodified, per the orchestrator's ownership of existing entries): its evidence line concludes the drift is "confirming this predates 6.6 and is not caused by it", which is true of the inherited findings but NOT of all of them — 9 of the live `[drift]` findings are Story 6.6's own files, so reconciling that baseline is partly this story's debt, not purely 6.2-6.5's.
  evidence: Verified against the live repo after this review pass: `scripts/spec_surface_check.py` reports 26 `[drift]` findings against `pyforge-doctor/spec-pyforge-doctor`, and cross-referencing them with `git diff --name-only 5dcb6429..HEAD` shows 9 are introduced by this story — `sources/chain.py` and its four new test files (`added`), plus `pixi.toml`, `pyproject.toml`, `data/report-schema.json`, `models.py` and `sources/__init__.py` (`changed`). Neither commit on this branch touches `.memlog.md` or `.spec-surface-baseline.json`. This does not change the deferral decision (reconciling a baseline that spans four already-merged stories is repo-hygiene work outside this story's Surface, and the drift gates `spec-pyforge-doctor`'s own separate spec-surface check rather than anything this story's ACs or tests assert) — it corrects the RATIONALE, so whoever picks the entry up does not act on the premise that Story 6.6 contributed nothing to it.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  severity: low
  resolution: 2026-10-01 — This entry is itself a correction note to DW-FU-6-6-2 (spec-surface baseline drift for spec-pyforge-doctor). Running `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources spec-surface --json` today returns a single OK finding, 'every tracked file governed or allowlisted; no drift', across 25,324 tracked files -- the baseline has since been reconciled.
  verified: 2026-10-01 — RESOLVED — evidence in resolution. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/2 present (absent: _bmad-output/implementation-artifacts/spec-6-6-the-chain-verdicts-come-home.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-6-11: `score._is_gather_failure` is hardcoded to `finding.check == "doctor.sources.atlas" and not finding.evidence`, so a chain gather that fails WHOLESALE — the `degrade_on_exception` WARN, which carries `check="dream-chain"`/`"spec-surface"`/`"deferred-work"` and a non-empty `evidence={"exception": ...}` — is scored as an ordinary WARN rather than an unevaluable axis, grading the axis **C** instead of `INCOMPLETE`.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-6-the-chain-verdicts-come-home.md`
  summary: `score._is_gather_failure` is hardcoded to `finding.check == "doctor.sources.atlas" and not finding.evidence`, so a chain gather that fails WHOLESALE — the `degrade_on_exception` WARN, which carries `check="dream-chain"`/`"spec-surface"`/`"deferred-work"` and a non-empty `evidence={"exception": ...}` — is scored as an ordinary WARN rather than an unevaluable axis, grading the axis **C** instead of `INCOMPLETE`.
  evidence: Reproduced directly: `score.grade((Finding(source=Source.DREAM_CHAIN, check="dream-chain", status=WARN, evidence={"exception": "OSError"}),))` returns overall grade `C` with `axis dream-chain ok/warn/fail 0 1 0 -> C`; `score._is_gather_failure` on that same finding returns `False`, failing BOTH halves of its condition (`_GATHER_FAILURE_CHECK` at `score.py:52` names only atlas, and the chain WARN's evidence is non-empty). Latent today rather than live: Story 6.6 deliberately wires none of the three gathers into `__main__.py`/`doctor check` (its own Boundaries), so nothing feeds these findings to `score.grade()` yet — which is exactly why it is recorded rather than patched here. It matters because the whole justification for this module degrading to WARN is that a WARN is the honest alternative to a confident OK; downstream, an axis that could not be evaluated AT ALL should poison the composite to `incomplete`, not contribute a middling letter. The same gap applies to `sources/board.py`'s and `sources/ledger.py`'s own `degrade_on_exception` labels, so the fix is one generalisation of the predicate (e.g. keying on a shared `*-unevaluable` convention or on `evidence["exception"]`), not a per-module patch — and it belongs with whichever story wires these gathers behind a CLI.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  severity: high
  resolution: 2026-10-02 — Story 40.1: `score._is_gather_failure` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/score.py:125-143`) is also true for a WARN whose evidence carries `exception` (the `degrade_on_exception` shape); the atlas sentinel shape (`check == "doctor.sources.atlas"`, empty evidence) still matches. `Finding(source=Source.DREAM_CHAIN, check="dream-chain", status=WARN, evidence={"exception": "OSError"})` now grades its axis and the composite `incomplete`; an ordinary WARN still takes a letter. Pinned by `test_a_degrade_on_exception_warn_grades_its_axis_incomplete` and `test_an_ordinary_warn_with_no_exception_evidence_still_takes_a_letter_grade` (`src/shared/packages/pyforge-doctor/tests/unit/test_score.py`), plus `test_a_real_degrade_on_exception_warn_grades_its_axis_incomplete` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_registry.py`), which ties the literal to the key `degrade_on_exception` really writes.
  verified: 2026-10-02 — RESOLVED — evidence in resolution; score.py:143 matches the `exception` evidence shape and the reproduced dream-chain WARN now grades `incomplete`. (Story 40.1)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-6-6-the-chain-verdicts-come-home.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-6-12: Status update to the earlier relative-import independence-guard entry in this ledger (left unmodified, per the orchestrator's ownership of existing entries): its premise "fixing it in chain's test alone would leave two of three guards holed" has been overtaken — this review pass FIXED `test_sources_chain_independence.py`, so the remaining work is `test_sources_ledger_independence.py` and `test_sources_board_independence.py` only.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-6-the-chain-verdicts-come-home.md`
  summary: Status update to the earlier relative-import independence-guard entry in this ledger (left unmodified, per the orchestrator's ownership of existing entries): its premise "fixing it in chain's test alone would leave two of three guards holed" has been overtaken — this review pass FIXED `test_sources_chain_independence.py`, so the remaining work is `test_sources_ledger_independence.py` and `test_sources_board_independence.py` only.
  evidence: `test_sources_chain_independence.py` now resolves relative imports against the module's own package (`_resolve_relative`) instead of skipping them, and carries a live regression test (`test_a_relative_import_of_a_station_is_resolved_not_waived`) plus an explicit `stations` tuple that excludes `doctor` itself; mutation-confirmed — restoring `if node.level: continue` fails the suite. It was patched rather than left because the hole is a real defect in the guard this story's OWN module depends on for its entire Charter §6 rationale, and it was verified exploitable first: inserting `from ...marshal import policy` into `sources/chain.py` passed all five of that file's tests beforehand. The two sibling files still carry the original `if node.level: continue` line verbatim and are outside this story's Surface.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  severity: medium
  resolution: 2026-10-01 — The three separate independence test files this entry names (test_sources_chain_independence.py, test_sources_ledger_independence.py, test_sources_board_independence.py) no longer exist; they were consolidated into tests/meta/test_source_independence.py, which uses `_resolve_relative` for every module's relative imports -- its own comments explicitly say this is 'NOT the buggy `if node.level: continue` skip four of the [old] files' carried, and a regression test (test_guard_fires_on_synthetic_relative_import_resolving_to_a_station) pins it.
  verified: 2026-10-01 — RESOLVED — evidence in resolution. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-6-6-the-chain-verdicts-come-home.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-8-2: `sources/factory.py`'s `gather()` recomputes `_ground_truth()`/`_live_version()` independently up to four times per call (`check_pins`, `check_deferred_work`, `check_counts`, and again inside `check_baseline`'s `_fingerprint`), where the original script's `run_checks()` computed it once and threaded it into each check.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-8-bmad-drift-comes-home-without-breaking-the-board.md`
  summary: `sources/factory.py`'s `gather()` recomputes `_ground_truth()`/`_live_version()` independently up to four times per call (`check_pins`, `check_deferred_work`, `check_counts`, and again inside `check_baseline`'s `_fingerprint`), where the original script's `run_checks()` computed it once and threaded it into each check.
  evidence: Confirmed by inspection — each of the four call sites calls `_ground_truth(target)`/`_live_version(target)` independently rather than receiving a shared value. No live consequence today: `Source.BMAD_DRIFT` is not wired into `__main__.py`/`doctor check` dispatch (this story's own Boundaries), and after this same review pass removed the dead `recipes_churny` computation, the remaining per-call cost is a handful of small-file reads (`CHANGELOG.md`, `conda_forge_atlas.py` x2, `SKILL.md`, `pixi.toml`), not a directory scan — so it is a real but currently minor inefficiency, not a budget threat (SM-C1). Worth threading through (matching the original's own data flow) when a future story wires this gather behind `doctor check`'s dispatch, at which point Story 6.1's per-gather cost attribution would surface it precisely.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: closed
  resolution: Story 41-3-the-board-factory-hygiene-and-status-body-sources-read-frontmatter-one-way
  verified: 2026-10-04 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:1697

  severity: low
  verified: 2026-10-01 — STANDS — factory.py::_gather (lines 1537-1577) still dispatches each check via `fn = globals()[name]; findings.extend(fn(target))` with the uniform `(target) -> list[Finding]` signature; check_counts (line ~869) and check_deferred_work (line ~838) each independently call `_ground_truth(target)`/`_live_version(target)`. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-6-8-bmad-drift-comes-home-without-breaking-the-board.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-8-3: `check_coverage` and `check_stale_rules` walk the whole `pyforge-marshal` project tree via `Path.rglob`, which swallows `OSError` mid-traversal and silently yields nothing for an unreadable NESTED subdirectory (as opposed to the top-level project directory, which this review pass hardened via a raising `_is_dir` mirroring `sources/chain.py`'s own `_probe`/`_is_dir`) — so a permission-denied subtree several levels deep can still silently drop files from `check_coverage`'s `uncovered` HARD findings with no WARN naming the gap.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-8-bmad-drift-comes-home-without-breaking-the-board.md`
  summary: `check_coverage` and `check_stale_rules` walk the whole `pyforge-marshal` project tree via `Path.rglob`, which swallows `OSError` mid-traversal and silently yields nothing for an unreadable NESTED subdirectory (as opposed to the top-level project directory, which this review pass hardened via a raising `_is_dir` mirroring `sources/chain.py`'s own `_probe`/`_is_dir`) — so a permission-denied subtree several levels deep can still silently drop files from `check_coverage`'s `uncovered` HARD findings with no WARN naming the gap.
  evidence: Reproduced structurally by inspection (same `Path.rglob`/`Path.glob` swallowing class `sources/chain.py`'s own Design Notes and review history document at length, closed there via `_listdir`/`_probe`/`_is_dir`/`_is_file` after three review passes). This story's own spec (Design Notes, "Inherited risk knowingly left to the review pass, not pre-solved") explicitly anticipated this exact question and left the file-walk-granularity decision to review; this pass closed the TOP-LEVEL form (the `_is_dir` gate checks, six call sites plus `_gather`'s own project-dir guard) but left the deeper mid-`rglob` case, since closing it fully would need a custom raising recursive walker (chain.py's own precedent took three passes to converge on its equivalent). Not reproduced against live data — no unreadable subdirectory exists in this repo's own `pyforge-marshal` tree today.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  severity: high
  resolution: 2026-10-01 — factory.py now has a custom raising `_walk(d)` helper (lines 331-346, built on `_listdir` which raises OSError rather than swallowing it) and both check_stale_rules (line 906) and check_coverage (line 1283) now walk via `_walk(proj)` instead of `Path.rglob`. This is exactly the 'custom raising recursive walker' the entry said would be needed to close the mid-tree OSError-swallowing gap.
  verified: 2026-10-01 — RESOLVED — evidence in resolution. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-6-8-bmad-drift-comes-home-without-breaking-the-board.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-8-4: `_read()` in `sources/factory.py` catches only `OSError`, not `UnicodeDecodeError`, so a tracked doc containing invalid UTF-8 raises past it into whichever `check_*` function called it — inherited verbatim from `scripts/bmad_drift_check.py`'s own identical `_read()`.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-8-bmad-drift-comes-home-without-breaking-the-board.md`
  summary: `_read()` in `sources/factory.py` catches only `OSError`, not `UnicodeDecodeError`, so a tracked doc containing invalid UTF-8 raises past it into whichever `check_*` function called it — inherited verbatim from `scripts/bmad_drift_check.py`'s own identical `_read()`.
  evidence: Confirmed by direct comparison of both `_read()` implementations (both `except OSError: return ""`, and `UnicodeDecodeError` is a `ValueError` subclass, not an `OSError` subclass, so neither catches it). The port's own per-check isolation (this story's core AC) means the practical effect differs slightly from the original: in the port, the one check calling `_read` on the bad file degrades to a `bmad-drift-unevaluable` WARN naming that check (losing that check's OTHER findings for the same run) rather than the original's silent `""` treatment (which risks a different failure — e.g. a real pin silently reading as "missing" because the regex matched empty text). Not reproduced against live data — no tracked doc in this repo currently contains invalid UTF-8. Preserving the original's exact behavior here (rather than improving it unilaterally) matches this story's own Boundaries ("preserve every finding kind/message from the origin script verbatim in behavior"); fixing it well would need per-file rather than per-check granularity.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  severity: high
  resolution: 2026-10-01 — factory.py::_read (lines 350-394) was reworked: `except UnicodeDecodeError: return path.read_bytes().decode("utf-8", errors="replace")` now handles the non-UTF-8-byte case the entry describes (decoding with U+FFFD replacement instead of raising), and only `FileNotFoundError`/`IsADirectoryError`/`NotADirectoryError` still degrade to `""` -- a genuine OSError (e.g. permission denied) now correctly RAISES instead of silently reading as clean, per the function's own docstring rationale (two further defects the origin/first port had are recorded as fixed: chmod-000 no longer either erases a real finding or fabricates 14 false ones).
  verified: 2026-10-01 — RESOLVED — evidence in resolution. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/2 present (absent: _bmad-output/implementation-artifacts/spec-6-8-bmad-drift-comes-home-without-breaking-the-board.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-8-5: `check_spec_status` treats any spec status matching neither `TERMINAL_STATUS` nor `NONTERMINAL_STATUS` (e.g. `"blocked"`, `"on-hold"`) as not-yet-terminal and skips the stale-status check entirely, even when a matching retro exists proving the spec actually shipped — inherited verbatim from the original's identical regex-driven skip condition.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-8-bmad-drift-comes-home-without-breaking-the-board.md`
  summary: `check_spec_status` treats any spec status matching neither `TERMINAL_STATUS` nor `NONTERMINAL_STATUS` (e.g. `"blocked"`, `"on-hold"`) as not-yet-terminal and skips the stale-status check entirely, even when a matching retro exists proving the spec actually shipped — inherited verbatim from the original's identical regex-driven skip condition.
  evidence: Confirmed by direct comparison — both implementations share the identical `if not status or TERMINAL_STATUS.search(status) or not NONTERMINAL_STATUS.search(status): continue` line. A spec whose frontmatter status is a word outside both regexes' vocabularies silently escapes the `spec-status-stale` check regardless of retro evidence. Not reproduced against live data (no live spec currently carries such a status). Faithful port of a pre-existing origin-script gap; belongs with Story 6.9's reconciliation of the origin scripts themselves, per the same reasoning already recorded for `spec_surface_check.py`'s inherited gaps in the Story 6.6 entries above.
  resolution: Resolved by deletion (Story 6.9, 2026-08-09) — `scripts/bmad_drift_check.py` is deleted; there is no longer an "origin script" left to reconcile against. The inherited vocabulary gap itself is not patched (this story's Boundaries don't ask for it), only its two-copies blocking reason.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: closed
  resolution: Story 41-3-the-board-factory-hygiene-and-status-body-sources-read-frontmatter-one-way
  verified: 2026-10-04 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:829

  severity: medium
  verified: 2026-10-01 — STANDS — factory.py:817 `if not status or TERMINAL_STATUS.search(status) or not NONTERMINAL_STATUS.search(status): continue` is unchanged -- a status word outside both regexes' vocabularies (e.g. 'blocked', 'on-hold') still silently escapes the check regardless of retro evidence. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/2 present (absent: _bmad-output/implementation-artifacts/spec-6-8-bmad-drift-comes-home-without-breaking-the-board.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-8-6: A stray throwaway file (`.patch`/`.diff`/`.bak`/`.orig`/`.tmp`/`.rej`) nested in a subdirectory, or filed under `planning-artifacts/` instead of `implementation-artifacts/`, is invisible to the whole detector — `check_archive_hygiene` only scans `implementation-artifacts/`'s top level (`impl.iterdir()`, non-recursive), and `check_coverage` deliberately exempts any `STRAY_SUFFIXES` file from its `uncovered` HARD finding — inherited verbatim from the original.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-8-bmad-drift-comes-home-without-breaking-the-board.md`
  summary: A stray throwaway file (`.patch`/`.diff`/`.bak`/`.orig`/`.tmp`/`.rej`) nested in a subdirectory, or filed under `planning-artifacts/` instead of `implementation-artifacts/`, is invisible to the whole detector — `check_archive_hygiene` only scans `implementation-artifacts/`'s top level (`impl.iterdir()`, non-recursive), and `check_coverage` deliberately exempts any `STRAY_SUFFIXES` file from its `uncovered` HARD finding — inherited verbatim from the original.
  evidence: Confirmed by direct comparison — both implementations share the identical non-recursive `impl.iterdir()` scan and the identical `path.suffix not in STRAY_SUFFIXES` coverage exemption (commented `# strays handled elsewhere` in both). Not reproduced against live data. Faithful port of a pre-existing origin-script gap.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: closed
  resolution: Story 41-3-the-board-factory-hygiene-and-status-body-sources-read-frontmatter-one-way
  verified: 2026-10-04 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:835

  severity: low
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:788-789 uses _listdir(impl) which is sorted(d.iterdir()) (factory.py:309-319, explicitly non-recursive) so a nested stray file is invisible; factory.py:1289 check_coverage exempts any STRAY_SUFFIXES file from the UNKNOWN/HARD 'uncovered' finding. Both confirmed present verbatim as described. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-6-8-bmad-drift-comes-home-without-breaking-the-board.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-8-7: `check_dream_owners`'s `dream-unowned` finding message hardcodes the literal text "the eight Smiths" rather than deriving the station count from the `docs/governance/guild-roster.json` roster it now reads — inherited verbatim from the original, but notable because Part 1 of this same story (merged ahead of this branch) consolidated the roster specifically to stop this class of hand-mirrored-vocabulary drift, and the count is exactly the kind of fact that consolidation was meant to keep honest.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-8-bmad-drift-comes-home-without-breaking-the-board.md`
  summary: `check_dream_owners`'s `dream-unowned` finding message hardcodes the literal text "the eight Smiths" rather than deriving the station count from the `docs/governance/guild-roster.json` roster it now reads — inherited verbatim from the original, but notable because Part 1 of this same story (merged ahead of this branch) consolidated the roster specifically to stop this class of hand-mirrored-vocabulary drift, and the count is exactly the kind of fact that consolidation was meant to keep honest.
  evidence: Confirmed present verbatim in both `scripts/bmad_drift_check.py` (`f"owner {owner!r} is not one of the eight Smiths"`) and the port. Not a live inconsistency today (the roster currently does hold eight stations), but if a station is ever added or removed, the message becomes self-contradictory without either script's own tests catching it (the port's own `test_dream_owned_by_an_unknown_station_reports_warn` intentionally uses a 2-station fixture roster and still asserts the literal "eight Smiths" substring, since the message is meant to be verbatim-identical to the origin regardless of the real roster — a deliberate parity choice, not an oversight, but one that means no test would notice the count drifting from reality either). status: open
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: closed
  resolution: Story 41-3-the-board-factory-hygiene-and-status-body-sources-read-frontmatter-one-way
  verified: 2026-10-04 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:1562

  severity: low
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:1459 still emits f"owner {owner!r} is not one of the eight Smiths"; docs/governance/guild-roster.json still lists exactly 8 stations today, so not live-wrong, but hardcoded. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 2/3 present (absent: _bmad-output/implementation-artifacts/spec-6-8-bmad-drift-comes-home-without-breaking-the-board.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-8-8: `check_counts`'s four ground-truth probes still degrade silently when their source file cannot be read: `_mcp_tool_count`/`_env_count` return `0` for an absent or unreadable `.claude/tools/conda_forge_server.py`/`pixi.toml` (so `int(stated) < 0` is never true and the MCP-tools and pixi-envs probes can never fire), while `_schema_version`/`_gotcha_max` return `None` and are skipped by the check's own `if live_val is None: continue` — in all four cases a doc stating a stale count reads as clean with no WARN naming the gap.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-8-bmad-drift-comes-home-without-breaking-the-board.md`
  summary: `check_counts`'s four ground-truth probes still degrade silently when their source file cannot be read: `_mcp_tool_count`/`_env_count` return `0` for an absent or unreadable `.claude/tools/conda_forge_server.py`/`pixi.toml` (so `int(stated) < 0` is never true and the MCP-tools and pixi-envs probes can never fire), while `_schema_version`/`_gotcha_max` return `None` and are skipped by the check's own `if live_val is None: continue` — in all four cases a doc stating a stale count reads as clean with no WARN naming the gap.
  evidence: Confirmed by inspection of all four helpers plus `check_counts`'s probe loop. This is the same "ground truth that could not be read must not read as clean" class the follow-up review pass DID close for `_live_version` (a missing `CHANGELOG.md` silently erased all 17 `pin-behind` findings) and `_max_single_phase` (a missing atlas registry fabricated `omits phases through N`), both reproduced live and fixed in that pass. It is deferred rather than fixed with them for a real structural reason: `0` is a LEGITIMATE value for a count in a way `(0,0,0)` never is for a live version, so distinguishing "0 tools" from "file unreadable" requires changing the helpers' return contracts (`int` -> `int | None`) and then deciding, per probe, whether an unreadable source deserves a WARN even when no tracked doc states that count at all — the same lazy-evaluation judgement `check_phase_lists` needed. Inherited verbatim from `scripts/bmad_drift_check.py`, which had the same hole but printed all four values in its report header (`schema v29 | 46 MCP tools | 22 phases | 20 pixi envs | G1-G107`) where an operator would see a zero; this library module has no header. Not reproduced against live data — all four source files are present and readable in this repo.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: closed
  resolution: Story 41-3-the-board-factory-hygiene-and-status-body-sources-read-frontmatter-one-way
  verified: 2026-10-04 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:948

  severity: low
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:454-455 (_mcp_tool_count) and :498-509 (_env_count) both return 0 on an absent/unreadable source; check_counts's probe loop (factory.py:868-898) does `if int(mm.group(1)) < live_val` which can never fire when live_val==0, and only `if live_val is None: continue` guards the other two probes -- exactly as claimed. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 2/3 present (absent: _bmad-output/implementation-artifacts/spec-6-8-bmad-drift-comes-home-without-breaking-the-board.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-8-9: The origin's `check_coverage()` returned `(findings, summary)` and its CLI printed `coverage: 195 files classified — tracked:spec=110 archive:research=14 …` on EVERY run including clean ones; the port drops `summary` entirely and emits no "how much did you measure?" signal, so an operator cannot tell a project whose files were all classified from one whose tree was mostly unwalkable.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-8-bmad-drift-comes-home-without-breaking-the-board.md`
  summary: The origin's `check_coverage()` returned `(findings, summary)` and its CLI printed `coverage: 195 files classified — tracked:spec=110 archive:research=14 …` on EVERY run including clean ones; the port drops `summary` entirely and emits no "how much did you measure?" signal, so an operator cannot tell a project whose files were all classified from one whose tree was mostly unwalkable.
  evidence: Confirmed by direct comparison (`scripts/bmad_drift_check.py:590` returns the tuple, `:806` prints it unconditionally; `sources/factory.py`'s `check_coverage` returns findings only). This contradicts a convention Story 6.7 stated explicitly for the immediately-preceding port, recorded in this spec dir's own `.memlog.md`: "The coverage summary is likewise emitted unconditionally, including on a red run — 'how much did you measure?' matters most precisely when something failed" — and `sources/board.py` implements the same idea (`evidence={"measured": measured}`, plus an explicit refusal to "claim a clean grid that was not measured"). Deferred rather than patched because closing it means adding a NINETEENTH finding kind to a module whose own Boundaries mandate preserving the origin's 18 kinds verbatim, and because that new OK finding would make `_gather`'s `if not findings` aggregate-OK branch unreachable, changing this gather's whole return contract — a surface change that belongs with the CLI/dispatch-wiring story where a renderer for it exists, not in a review pass. Note the same reasoning already recorded in this module for dropping the origin's `recipes_churny` value ("this module has no printer to feed") applies, but is weaker here: `recipes_churny` fed only the header, whereas the coverage summary is a measurement-completeness signal the fleet convention says should survive.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: closed
  resolution: Story 41-3-the-board-factory-hygiene-and-status-body-sources-read-frontmatter-one-way
  verified: 2026-10-04 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:1395

  severity: low
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:1272-1295 check_coverage returns list[Finding] only, no summary/measured count. scripts/bmad_drift_check.py's own module docstring (lines 1-14) confirms it is now 'NOT a detector any more' -- a 'mutation-only residual' -- and the read-only verdict (including check_coverage) lives solely in factory.gather. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/2 present (absent: _bmad-output/implementation-artifacts/spec-6-8-bmad-drift-comes-home-without-breaking-the-board.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-8-10: Nothing pins `sources/factory.py`'s ported `classify()` (143 lines, byte-identical to `scripts/bmad_drift_check.py`'s modulo the `_rel(path)` -> `_rel(path, target)` signature change) and its six copied constants (`TRACKED`, `CONFIG_FILES`, `STALE_RULE_PATTERNS`, `STRAY_SUFFIXES`, `_PIN_RE`, `FINGERPRINT_KEYS`) to their origin, so the next filing-convention change lands in the script — where `pixi run bmad-drift-check` and `test_bmad_artifacts_in_sync.py` red — and silently diverges the port, which no test would notice.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-8-bmad-drift-comes-home-without-breaking-the-board.md`
  summary: Nothing pins `sources/factory.py`'s ported `classify()` (143 lines, byte-identical to `scripts/bmad_drift_check.py`'s modulo the `_rel(path)` -> `_rel(path, target)` signature change) and its six copied constants (`TRACKED`, `CONFIG_FILES`, `STALE_RULE_PATTERNS`, `STRAY_SUFFIXES`, `_PIN_RE`, `FINGERPRINT_KEYS`) to their origin, so the next filing-convention change lands in the script — where `pixi run bmad-drift-check` and `test_bmad_artifacts_in_sync.py` red — and silently diverges the port, which no test would notice.
  evidence: Confirmed by mechanical diff of both `classify()` bodies during the second follow-up review pass. Divergence is not hypothetical: `git log -- scripts/bmad_drift_check.py` shows the classification rules changed TWICE in the two weeks before this story (`9d3ea9e229` "11 unclassified files", `5648a8b8ff` "a drift-check coverage fix"), each adding rules for a new artifact shape. A silent divergence would make `check_coverage` emit `uncovered` HARD/FAIL findings against correctly-filed files. Verified deferrable rather than patchable in this pass on scope grounds: NO sibling port in Epic 6 has an origin-parity test either (`test_sources_chain_spec_surface.py`, `test_sources_board_dashboard_drift.py`, `test_sources_ledger.py` all test their module against tmp fixtures only), and this story's own Verification section prescribes a MANUAL parity diff — so adding one here would set an epic-wide convention from inside a single story's review. The cheap form is a meta-test that `importlib`-loads the origin script, retargets its module globals at a shared tmp fixture, and asserts `run_checks()`'s `(severity, kind, target, detail)` set equals `gather()`'s minus the aggregate/unevaluable rows; the reviewer built exactly that harness ad hoc (14 targeted scenarios + 80 randomized fuzz repos, ~1s, ZERO divergences today — the port is faithful as of this pass). Belongs with Story 6.9's reconciliation of the origin scripts, or Epic 6's closeout meta-test, where it can cover all ten ports at once.
  resolution: Resolved by deletion (Story 6.9, 2026-08-09) — `scripts/bmad_drift_check.py` is deleted; `classify()` can no longer silently diverge from an origin that no longer exists. `sources/factory.py::classify` is now the sole implementation. An origin-parity test was never built (still no sibling Epic 6 port has one, per this entry's own evidence) — that gap, if it matters, is a separate concern from the one this entry recorded.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: closed
  severity: low
  resolution: 2026-10-01 — obsolete: scripts/bmad_drift_check.py's own current module docstring states outright: 'this file is NOT a detector any more (no DETECTOR = {...} marker, and scripts/detectors.py's AST scan correctly no longer discovers it)' -- its 18-finding-kind classify()/verdict logic was ported wholesale into pyforge.doctor.sources.factory::gather (Story 6.9), and only --fix/--write-baseline/--json (mutation, not verdict, operations) remain in the script. There is no second live verdict implementation left to drift out of parity.
  verified: 2026-10-01 — OBSOLETE — evidence in resolution. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/2 present (absent: _bmad-output/implementation-artifacts/spec-6-8-bmad-drift-comes-home-without-breaking-the-board.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-8-11: `check_spec_indexed` fabricates a `spec-unindexed` WARN for EVERY file in `docs/specs/` when `CLAUDE.md` is simply absent from the target — `_read` correctly answers `""` for a genuinely-absent file, but the check's membership test is `p.name not in claude`, and every name is "not in" the empty string.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-8-bmad-drift-comes-home-without-breaking-the-board.md`
  summary: `check_spec_indexed` fabricates a `spec-unindexed` WARN for EVERY file in `docs/specs/` when `CLAUDE.md` is simply absent from the target — `_read` correctly answers `""` for a genuinely-absent file, but the check's membership test is `p.name not in claude`, and every name is "not in" the empty string.
  evidence: Confirmed by inspection and reproduced against a tmp fixture: a target with `docs/specs/alpha.md` + `beta.md` and no `CLAUDE.md` yields two `spec-unindexed` findings, each naming a spec that is not in fact unindexed — there is simply no index to check against. Inherited verbatim from `scripts/bmad_drift_check.py`, which reads `CLAUDE.md` through the identical `_read` and has the identical membership test; the origin was unreachable in practice because its module-level `REPO_ROOT` always named the repo it lives in, where `CLAUDE.md` exists by construction. The port generalizes to an arbitrary `gather(target)`, which is exactly what makes the case reachable. Distinct from the absent-vs-unreadable class the third review pass closed: `_read` is behaving correctly here (the file really is absent); the defect is the check treating "no index exists" as "the index omits everything" rather than as its own honest cannot-evaluate. Not reproduced against this repo (`CLAUDE.md` is present); the fix is a `_is_file` gate before the loop, which belongs with the same pass that decides whether an absent index is a WARN or a silent skip.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: closed
  resolution: Story 41-3-the-board-factory-hygiene-and-status-body-sources-read-frontmatter-one-way
  verified: 2026-10-04 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:1368

  severity: medium
  verified: 2026-10-01 — STANDS — factory.py:1350-1365 `check_spec_indexed` is unchanged: `claude = _read(target / "CLAUDE.md")` (now returning `""` cleanly for a genuinely-absent file per the reworked `_read`) still feeds `if p.name not in claude`, so every docs/specs/*.md is flagged `spec-unindexed` when CLAUDE.md simply doesn't exist at `target`. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 2/4 present (absent: _bmad-output/implementation-artifacts/spec-6-8-bmad-drift-comes-home-without-breaking-the-board.md, docs/specs/alpha.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-8-12: `check_spec_status`'s shipped-detection guards the SPEC slug against emptiness but not the RETRO slug — `any(sslug and (sslug in rs or rs in sslug) for rs in retro_slugs)` — so a single retro file whose `_slug` reduces to the empty string (e.g. `retro-.md`) makes `rs in sslug` true for every spec, flagging every in-flight spec in the project as `spec-status-stale` ("a matching retro exists — it shipped").

- source_spec: `_bmad-output/implementation-artifacts/spec-6-8-bmad-drift-comes-home-without-breaking-the-board.md`
  summary: `check_spec_status`'s shipped-detection guards the SPEC slug against emptiness but not the RETRO slug — `any(sslug and (sslug in rs or rs in sslug) for rs in retro_slugs)` — so a single retro file whose `_slug` reduces to the empty string (e.g. `retro-.md`) makes `rs in sslug` true for every spec, flagging every in-flight spec in the project as `spec-status-stale` ("a matching retro exists — it shipped").
  evidence: Confirmed by direct comparison — `scripts/bmad_drift_check.py:365` carries the identical expression with the identical one-sided guard, so this is a faithful port of a pre-existing origin gap, not a porting error. `_slug` strips a leading `spec-`/`retro-` prefix and the extension, so `retro-.md` reduces to `""`; Python's `"" in anything` is unconditionally true. The blast radius is the whole check rather than one file: every non-terminal spec in `implementation-artifacts/` acquires a false DRIFT finding, and the finding's message actively asserts the spec shipped. Reproduced against a tmp fixture: one `retros/retro-.md` plus one wholly unrelated `spec-totally-unrelated.md` marked `status: in-progress` yields `status 'in-progress' but a matching retro exists — it shipped`. Not reproduced against live data (no such file exists in any project today), and the trigger requires a degenerate filename, which is why it is deferred rather than patched — but it is a one-token fix (`rs and`) whenever the origin scripts are next reconciled, and belongs with the other inherited-verbatim `check_spec_status` gap already recorded above.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: closed
  resolution: Story 41-3-the-board-factory-hygiene-and-status-body-sources-read-frontmatter-one-way
  verified: 2026-10-04 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:821

  severity: medium
  verified: 2026-10-01 — STANDS — factory.py:820 `shipped = any(sslug and (sslug in rs or rs in sslug) for rs in retro_slugs)` is unchanged -- still guards only `sslug`, not `rs`, so a degenerate `retro-.md` (whose `_slug` reduces to `""`) makes `rs in sslug` vacuously true for every spec. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/2 present (absent: _bmad-output/implementation-artifacts/spec-6-8-bmad-drift-comes-home-without-breaking-the-board.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-9: `docs/dashboard/generate.py`'s `_task_cmd()` classifies any pixi task whose `cmd` starts with the literal token `python` as directly runnable on the bare GitHub Pages build (no pixi, no `local-recipes` env, no `pyforge-doctor`). Before this story that was safe: `bmad_drift_check.py`/`spec_surface_check.py`/`llms_full_check.py` were genuinely stdlib-only. After this story, `bmad-drift-check`/`bmad-groundtruth`/`spec-surface-check`'s new `cmd`s (`python -m pyforge.doctor.sources ...`) still start with `python` but now need `pyforge-doctor` (and its `jsonschema`/`PyYAML`/`mcp` deps) — unavailable on the Pages runner. `subprocess.run` doesn't raise on a nonzero exit, so `_run_detector`'s pixi-fallback (which *would* correctly degrade to `state="unknown"`) never triggers; the traceback's exit code instead reads as `state="drift"` for those 2-3 dashboard rows.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-9-the-scripts-shims-retire.md`
  summary: `docs/dashboard/generate.py`'s `_task_cmd()` classifies any pixi task whose `cmd` starts with the literal token `python` as directly runnable on the bare GitHub Pages build (no pixi, no `local-recipes` env, no `pyforge-doctor`). Before this story that was safe: `bmad_drift_check.py`/`spec_surface_check.py`/`llms_full_check.py` were genuinely stdlib-only. After this story, `bmad-drift-check`/`bmad-groundtruth`/`spec-surface-check`'s new `cmd`s (`python -m pyforge.doctor.sources ...`) still start with `python` but now need `pyforge-doctor` (and its `jsonschema`/`PyYAML`/`mcp` deps) — unavailable on the Pages runner. `subprocess.run` doesn't raise on a nonzero exit, so `_run_detector`'s pixi-fallback (which *would* correctly degrade to `state="unknown"`) never triggers; the traceback's exit code instead reads as `state="drift"` for those 2-3 dashboard rows.
  evidence: Traced by inspection of `docs/dashboard/generate.py:_task_cmd`/`_run_detector` (unmodified by this story — `docs/dashboard/generate.py` is explicitly outside this story's Surface, epics.md does not name it). `_task_cmd` returns `[sys.executable, "-m", "pyforge.doctor.sources", "bmad-drift", "--groundtruth"]` for the new `bmad-groundtruth` cmd, which `_run_detector` then runs directly with the bare Pages interpreter — `ModuleNotFoundError`, non-zero exit, caught only by the generic `except Exception: continue` that also catches the intended pixi-fallback path, so the fallback (`pixi run --frozen -e local-recipes bmad-groundtruth`) is never reached either (no pixi on Pages). This is a **mislabel, not a false green** (`state="drift"` never satisfies `state == "green"`) — recorded per this story's own Design Notes ("Known, accepted consequence — not fixed here"), not patched here, since fixing it correctly belongs with whoever owns `generate.py`'s classifier contract.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: closed
  resolution: Story 41-3-the-board-factory-hygiene-and-status-body-sources-read-frontmatter-one-way
  verified: 2026-10-04 — scripts/fleet_scan.py:1354

  severity: medium
  verified: 2026-10-01 — STANDS — docs/dashboard/generate.py is gone entirely (steward Story 30.2 moved this logic); scripts/fleet_scan.py:1476-1493 (_task_cmd) and :1496-1518 (_run_detector) now carry the identical logic and bug. pixi.toml:1155-1161 shows bmad-drift-check's and bmad-groundtruth's cmd = "python -m pyforge.doctor.sources bmad-drift[...]", both starting with the literal token 'python', so _task_cmd (line 1491: `cmd.split()[0] == "python"`) returns a direct sys.executable invocation that needs pyforge-doctor's own deps (jsonschema/PyYAML/mcp). _run_detector's `except Exception: continue` (line 1516) only catches a launch failure, not a ModuleNotFoundError inside a successfully-launched subprocess (subprocess.r… Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/implementation-artifacts/spec-6-9-the-scripts-shims-retire.md, docs/dashboard/generate.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-9-2: `sources/board.py::gather_check_layout`'s geometry assertions (chip edges, no overlap, no clipping) become PERMANENTLY UNREACHABLE once `docs/dashboard/check_layout.py` is deleted — not merely degraded in one environment, but for every future invocation of the `check-layout` source, in every environment, forever. `_load_check_layout` dynamically `exec_module`s `target / "docs" / "dashboard" / "check_layout.py"` to REUSE (never reimplement) that script's own pure `check()`/`_rows()` functions — a Story 6.5 design choice ("preserve, don't redesign") made without anticipating that Story 6.9 would delete the very file this port depends on at every call. With the file gone, `gather_check_layout` always returns exactly one WARN ("console-bar layout could not be evaluated here — FileNotFoundError"), which is `check_layout.py`'s own documented, TESTED degrade path (`test_missing_check_layout_module_degrades_to_warn`, an existing pinned test written for a `tmp_path` fixture that happens to also describe the real repo's post-retirement state) — so this is a designed degradation, not a crash, but it is a silent, total loss of real coverage: the `dashboard-layout-check` pixi task and the `check-layout` Doctor source will never again report a real chip-overlap/clipping FAIL, only ever this one WARN.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-9-the-scripts-shims-retire.md`
  summary: `sources/board.py::gather_check_layout`'s geometry assertions (chip edges, no overlap, no clipping) become PERMANENTLY UNREACHABLE once `docs/dashboard/check_layout.py` is deleted — not merely degraded in one environment, but for every future invocation of the `check-layout` source, in every environment, forever. `_load_check_layout` dynamically `exec_module`s `target / "docs" / "dashboard" / "check_layout.py"` to REUSE (never reimplement) that script's own pure `check()`/`_rows()` functions — a Story 6.5 design choice ("preserve, don't redesign") made without anticipating that Story 6.9 would delete the very file this port depends on at every call. With the file gone, `gather_check_layout` always returns exactly one WARN ("console-bar layout could not be evaluated here — FileNotFoundError"), which is `check_layout.py`'s own documented, TESTED degrade path (`test_missing_check_layout_module_degrades_to_warn`, an existing pinned test written for a `tmp_path` fixture that happens to also describe the real repo's post-retirement state) — so this is a designed degradation, not a crash, but it is a silent, total loss of real coverage: the `dashboard-layout-check` pixi task and the `check-layout` Doctor source will never again report a real chip-overlap/clipping FAIL, only ever this one WARN.
  evidence: Reproduced live during this story's own AFTER-deletion verification: BEFORE deleting `docs/dashboard/check_layout.py`, `pixi run -e local-recipes dashboard-layout-check` (with `playwright` installed) reported `OK: console bar edges held, no overlap — 30 measurement(s): 6 width(s) x 5 font-pressure step(s)` — a real, working browser-driven geometry check. AFTER deletion, the identical command reports `console-bar-layout: warn -- console-bar layout could not be evaluated here — FileNotFoundError: docs/dashboard/check_layout.py not found`, unconditionally, regardless of `playwright`'s availability. `sources/board.py`'s own module docstring already names the tradeoff in the abstract ("the reuse the original script's parsers by executing them family") but nothing in Story 6.5's spec, Story 6.9's spec, or `sources/__init__.py`'s `CHECK_LAYOUT` registration comment anticipated the SPECIFIC consequence that Story 6.9 itself would delete the reused file. Not fixed here: Story 6.9's Boundaries mandate deleting `docs/dashboard/check_layout.py` as one of the ten origin files, and porting `check()`/`_rows()`'s actual geometry-assertion LOGIC directly into `board.py` (rather than dynamically loading it) would be a real redesign of a Story 6.5 artifact, outside this story's Surface. The fix belongs to whichever future story owns `sources/board.py`'s contract: inline `check()`/`_rows()` (and their probe constants) directly into `board.py`, closing the dependency on the file this story deletes.
  resolution: FIXED (2026-08-09, coordinator-requested follow-up, same session) — the initial pass's "not fixed here, outside this story's Surface" judgment was overridden: a verdict that can never again report anything but "could not evaluate" is a verdict that died, not one that came home, which is severe enough to belong to this story after all. `sources/board.py` gained `_check_layout_geometry`/`_layout_chip_rows`/`_serve_layout_dir`/`_LayoutQuietHandler` plus the `_LAYOUT_WIDE`/`_LAYOUT_NARROW`/`_LAYOUT_BREAKPOINT`/`_LAYOUT_CENTRE_TOL`/`_LAYOUT_CHIPS`/`_LAYOUT_EDGE_TOL`/`_LAYOUT_PRESSURES`/`_LAYOUT_DESIGN_SIZE`/`_LAYOUT_APPLY`/`_LAYOUT_PROBE` constants, ported verbatim in behavior from the origin's own `check()`/`_rows()`/`_serve()`/`_QuietHandler`/module constants (git history: `git show HEAD~1:docs/dashboard/check_layout.py` from this story's own deletion commit); `_load_check_layout` and its dynamic `exec_module` of `check_layout.py` are deleted entirely. Re-verified live post-fix: `python -m pyforge.doctor.sources check-layout` against this repo (the origin file genuinely absent from disk) now reports `console-bar-layout: ok -- console bar edges held, no overlap — 30 measurement(s): 6 width(s) x 5 font-pressure step(s)` — byte-identical to the pre-deletion output, confirmed via the dispatcher, the `dashboard-layout-check` pixi task, and `scripts/detectors.py`'s own registry. `pyforge-doctor-test` went from 817 passed/12 skipped to 824 passed/1 skipped (the 11 recovered skips were exactly this defect's own test-suite symptom: `test_sources_board_check_layout.py`'s `_HAVE_REAL_DASHBOARD` guard, which checked for `check_layout.py`'s presence). No narrower residual gap: the ported functions are now the SOLE implementation (no origin file survives to diverge from), and the orchestration (`_run_check_layout`) is unchanged in shape, only in where it reads its constants/assertion function from. This entry is kept rather than deleted per this story's own Boundaries ("Never delete a deferred-work.md entry outright... append, never erase").
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: closed
  severity: low
  resolution: 2026-10-01 — obsolete: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:1628-1659 (section header, 'DELETED 2026-09-14 (DW-DASHBOARD-DEAD-CODE-1)') and :1710-1755 (gather_check_layout). The whole orchestration island this entry describes (_load_check_layout dynamically exec'ing docs/dashboard/check_layout.py, plus _run_check_layout/_serve_layout_dir/_check_layout_geometry/etc.) was deleted as dead code once the Guildhall console itself retired. gather_check_layout is now a pure retirement assertion: FAIL if docs/dashboard/data.js or generate.py reappear, OK otherwise -- it no longer loads check_layout.py at all, so there is nothing left to become 'permanently unreachable'.
  verified: 2026-10-01 — OBSOLETE — evidence in resolution. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/3 present (absent: _bmad-output/implementation-artifacts/spec-6-9-the-scripts-shims-retire.md, docs/dashboard/check_layout.py); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-9-3: `scripts/detectors.py`'s `_DOCTOR_SOURCE_TASKS` is a second, hand-maintained, unvalidated name→pixi-task mapping for the ten ported Doctor sources. Unlike scanned `*_check.py` detectors — which get a free "declares scope but has no pixi task" check via `discover()`'s `_pixi_tasks()` cross-reference — nothing verifies these ten hardcoded task names actually exist in `pixi.toml`, or that the task's `cmd` really invokes `python -m pyforge.doctor.sources <name>`. This reintroduces, for the ported half of the registry, exactly the "hand-typed list silently drifts" failure mode `detectors.py`'s own opening docstring was written to eliminate (the 2026-07-31 incident it names: three disagreeing registries, `dream_chain_check` missing from two, `check_layout` from all three).

- source_spec: `_bmad-output/implementation-artifacts/spec-6-9-the-scripts-shims-retire.md`
  summary: `scripts/detectors.py`'s `_DOCTOR_SOURCE_TASKS` is a second, hand-maintained, unvalidated name→pixi-task mapping for the ten ported Doctor sources. Unlike scanned `*_check.py` detectors — which get a free "declares scope but has no pixi task" check via `discover()`'s `_pixi_tasks()` cross-reference — nothing verifies these ten hardcoded task names actually exist in `pixi.toml`, or that the task's `cmd` really invokes `python -m pyforge.doctor.sources <name>`. This reintroduces, for the ported half of the registry, exactly the "hand-typed list silently drifts" failure mode `detectors.py`'s own opening docstring was written to eliminate (the 2026-07-31 incident it names: three disagreeing registries, `dream_chain_check` missing from two, `check_layout` from all three).
  evidence: Found by review pass 2 (Blind Hunter, independent adversarial pass on the story's full diff). Confirmed by inspection: `_DOCTOR_SOURCE_TASKS` is a literal `dict[str, str]` in `detectors.py`, cross-referenced nowhere against `_pixi_tasks()`'s live `pixi.toml` parse the way scanned detectors are. Not reproduced as a live divergence today (all ten names currently match real tasks) — the risk is a FUTURE pixi task rename silently going unnoticed, the same shape of bug the module exists to prevent for the scanned half of the registry. Deferred rather than patched in this pass: closing it means either generalizing `_pixi_tasks()`'s cross-check to cover both scanned and ported entries, or adding a dedicated assertion, either of which touches `detectors.py`'s core discovery contract and deserves its own focused pass rather than a review-pass patch.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  resolution: 2026-10-04 — Fixed. Every `detectors._DOCTOR_SOURCE_TASKS` entry is asserted to be a `pixi.toml` task whose cmd is `python -m pyforge.doctor.sources <name>`; the one real mismatch (`dreams-hygiene-check` ran `dream-chain --dreams`) is corrected, and the one task outside `guild-tasks` (`dashboard-layout-check`, declared under `feature.local-recipes`) is pinned as a documented exception. Landed as doctor Story 41.2.
  verified: 2026-10-04 — RESOLVED — `tests/scripts/test_detectors_doctor_sources.py:236` (`test_every_doctor_source_task_is_a_pixi_task_running_its_own_source`) and the exception pin `::test_a_task_outside_guild_tasks_is_pinned_and_not_also_in_guild_tasks`; `pixi.toml:1385`.
  severity: low
  verified: 2026-10-01 — STANDS — scripts/detectors.py:204-230 _DOCTOR_SOURCE_TASKS is now a 26-entry hand-maintained tuple (widened from the 10 originally described); its 'task' value is used only as a display label (line ~320-331: `findings = DISPATCH[name](ROOT)` does the real work, bypassing the task string entirely), so a stale/wrong task name would mislabel a row's suggested pixi command, not break the detector. No test cross-checks it against pixi.toml (tests/scripts/test_detectors_doctor_sources.py only checks structural shape/counts). Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/2 present (absent: _bmad-output/implementation-artifacts/spec-6-9-the-scripts-shims-retire.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-6-9-4: Three of the eleven retired pixi tasks silently lost CLI-level scoping flags in the retarget to the dispatcher. `ledger-regression-check` used to expose `--base <rev>`/`--head <rev>`; `dream-chain-check` and `chain-completeness-check` used to expose `-- --inv INV-2`/`-- --inv INV-A` filtering. The underlying library gathers (`sources/ledger.py::gather(target, *, base=..., head=...)`, etc.) still accept these as keyword arguments, but `sources/__main__.py`'s `DISPATCH` only ever calls `DISPATCH[name](target)` with no passthrough, so the capability is unreachable from any CLI entrypoint — no flag exists anywhere to restore it — and neither `pixi.toml`'s new task descriptions nor any doc notes this is a deliberate capability trim rather than an oversight.

- source_spec: `_bmad-output/implementation-artifacts/spec-6-9-the-scripts-shims-retire.md`
  summary: Three of the eleven retired pixi tasks silently lost CLI-level scoping flags in the retarget to the dispatcher. `ledger-regression-check` used to expose `--base <rev>`/`--head <rev>`; `dream-chain-check` and `chain-completeness-check` used to expose `-- --inv INV-2`/`-- --inv INV-A` filtering. The underlying library gathers (`sources/ledger.py::gather(target, *, base=..., head=...)`, etc.) still accept these as keyword arguments, but `sources/__main__.py`'s `DISPATCH` only ever calls `DISPATCH[name](target)` with no passthrough, so the capability is unreachable from any CLI entrypoint — no flag exists anywhere to restore it — and neither `pixi.toml`'s new task descriptions nor any doc notes this is a deliberate capability trim rather than an oversight.
  evidence: Found by review pass 2 (Blind Hunter). Confirmed by inspection: `sources/__main__.py`'s `_build_parser()` defines only `source`, `--json`, `--groundtruth` — no scoping flags for any of the ten dispatch entries. Cross-referenced against the pre-baseline `pixi.toml` (`git show 181db8e0ae:pixi.toml`), which did carry `--base`/`--head`/`-- --inv` on these three tasks' `cmd`s. No confirmed live caller uses these flags today (grepped this repo, `_bmad-output/`, and CI workflows for `ledger-regression-check -- --base`/`chain-completeness-check -- --inv`/`dream-chain-check -- --inv`: no hits). Deferred rather than patched: restoring the capability means extending `_build_parser()`/`main()` with per-source optional arguments the dispatcher's own "one thin, target-less CLI" design (see its module docstring) did not anticipate, which is a real design decision belonging with whoever next needs the scoping, not a review-pass patch.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (legacy legacy-flat entry, no prior id)
  status: resolved
  resolution: 2026-10-04 — Fixed. `sources/__main__.py` passes `--base`/`--head` through to `ledger.gather` (and `--base` to `gather_direction`) and filters the dream-chain and chain-completeness findings by `--inv`, refusing the flags on any other source. Landed as doctor Story 41.2.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__main__.py:282` (scoping), `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__main__.py:321` (pass-through), `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__main__.py:334` (filter); pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_honest_reads_41_2.py::test_base_and_head_reach_ledger_gather`, `::test_inv_filters_the_findings_of_the_two_chain_sources` and the two usage-error tests (all but the usage errors fail at the base).
  severity: low
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__main__.py:166-221 (_build_parser) has grown --dreams/--layers/--project since this entry was written, but still no --base/--head/--inv; main():269 calls DISPATCH[args.source](target) with no kwargs passthrough. ledger.py:376 gather(target, *, base=ORIGIN_MAIN, head="HEAD") still accepts the kwargs at the library level; chain.py's gather_dream_chain(target) and board.py's gather_chain_completeness(target) still take no inv-filter parameter at all. No CLI path reaches any of them. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-6-9-the-scripts-shims-retire.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-8-1: `_anonymous()`'s state machine still swallows the next unrelated headerless bullet after an `IDENTIFIED_PLAIN`-shaped `### DW-<n>:` header, silently dropping it from the Tier-3-anonymous count -- this story's Never clause explicitly leaves `_anonymous()` itself unfixed, so the bug stays live in `gather_deferred_work`'s `tier3-entry-unidentified` check after this landing.

- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-8-1-the-parser-reads-every-legacy-tier-3-shape.md`
  summary: `_anonymous()`'s state machine still swallows the next unrelated headerless bullet after an `IDENTIFIED_PLAIN`-shaped `### DW-<n>:` header, silently dropping it from the Tier-3-anonymous count -- this story's Never clause explicitly leaves `_anonymous()` itself unfixed, so the bug stays live in `gather_deferred_work`'s `tier3-entry-unidentified` check after this landing.
  evidence: `_anonymous()` (chain.py) only sets `field_taken = True` on a bulleted `- source_spec:` line matching `_ANON_RE`; a header whose own body uses plain, non-bulleted `origin:`/`source_spec:`/`severity:`/`reason:`/`status:` keys (or has no recognizable field at all) never satisfies that regex, so `in_entry` stays `True` and `field_taken` stays `False` all the way to the FIRST later headerless `- source_spec:` bullet -- which then gets wrongly claimed (not counted anonymous), no matter how topically unrelated it is. This story's own `classify_tier3_entries` (added here) does not repeat the bug -- an `IDENTIFIED_PLAIN` header's claim ends the moment its own field block ends (a blank line, a heading, or a sibling bulleted line), never later in the file -- and a live diff of `classify_tier3_entries(path)` against `_anonymous(path)` over each project's real Tier-3 `deferred-work.md` proves the live defect at fleet scale: 38 `IDENTIFIED_PLAIN` headers exist across the 8 projects' Tier-3 files, 25 of which swallow a real, unrelated orphan this way (atlas 4/9, doctor 4/5, herald 5/6, marshal 9/9, mason 2/3, steward 1/4, warden 0/2, scribe 0/0) -- pinned permanently for marshal's 9/9 by this story's own `test_identified_plain_shape_and_marshal_swallow_regression_real_excerpt` and `test_live_marshal_file_all_nine_identified_plain_headers_do_not_swallow` in `test_sources_chain_deferred_work.py`. This measured 25/38 count supersedes this story's own Intent section's earlier "29 headers, 21 swallow" estimate (gathered before `classify_tier3_entries` existed): the gap is entirely headers whose body is prose with no plain `key: value` line at all (e.g. three of herald's identified-plain headers, each a follow-up-review recommendation for spec-13-4 and its two later review passes), which still trigger the identical mechanism but were missed by whatever narrower pattern the earlier pass matched on -- `classify_tier3_entries` is the more complete, re-runnable measurement and should be trusted over the earlier one. Not patched in this pass: this story's Never clause is explicit ("`_anonymous()`'s own `IDENTIFIED_PLAIN` swallow-bug stays live in the detector after this story ... do not fix `_anonymous()` itself") -- fixing it means either rewriting `_anonymous()`'s positional state machine (touching a function this story is forbidden to touch) or re-deriving the Tier-3-anonymous count from `classify_tier3_entries` itself (a `gather_deferred_work` behavior change this story's Boundaries also forbid, since it would move existing `tier3-entry-unidentified` finding counts). A future story can now do either safely, re-using `classify_tier3_entries` as its source of truth rather than re-deriving the swallow detection from scratch.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: resolved
  resolution: 2026-10-03 — `_anonymous()` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:2742`) no longer swallows the headerless bullet that follows an `IDENTIFIED_PLAIN` `### DW-<n>:` header: a header's claim window now closes at the first blank line after its own field block (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:2779`), so `tier3-entry-unidentified` counts that bullet. Measured across all eight tracked ledgers: zero live diff (the bug hid orphans in files that happen not to have any today), so this closes the hole without moving a single project's count. Landed as doctor Story 41.1.
  verified: 2026-10-03 — RESOLVED — re-read at the landing HEAD: the window close is at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:2779`; pinned by the flipped cross-check at `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py:1223` in `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py::test_identified_plain_shape_and_marshal_swallow_regression_real_excerpt` (`_anonymous(path)` now returns BOTH the swallow victim's and the truncated tail's start lines).
  severity: medium
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:2454-2474 _anonymous() unchanged: an _ENTRY_RE header sets field_taken=False,in_entry=True, and only a following '#{1,6}' heading line resets it -- the FIRST later _ANON_RE-matching bulleted line (regardless of topical relation) is wrongly claimed. chain.py:2500's own comment confirms this deliberately: "`_anonymous()`'s own swallow bug is NOT fixed here (Never clause)". Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-8-1-the-parser-reads-every-legacy-tier-3-shape.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-8-4: A project promoted once via `--fix` can never promote a genuinely new orphan added later, because the whole-batch-abort collision guard aborts on the OLD, already-promoted orphan's now-expected collision against its own tracked twin -- there is currently no way to promote just the new entries while skipping an old, already-handled one that still collides.

- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-8-4-the-baseline-re-stamps-so-a-second-run-is-a-no-op.md`
  summary: A project promoted once via `--fix` can never promote a genuinely new orphan added later, because the whole-batch-abort collision guard aborts on the OLD, already-promoted orphan's now-expected collision against its own tracked twin -- there is currently no way to promote just the new entries while skipping an old, already-handled one that still collides.
  evidence: Live-verified by Edge Case Hunter during Story 8.4's own review (Review Triage Log 2026-08-15, `[high]` `[defer]` finding), and independently re-confirmed live against the real fleet while landing this story: `deferred_work_promote.py::_promote_project` re-classifies EVERY orphan in a project's Tier-3 file on each `--fix` run (Tier-3 is append-only and never mutated by this script, so an already-promoted orphan's Tier-3 bullet is unchanged and still classified as an orphan with `entry.id is None`), then `_validate_batch` correctly refuses to re-promote it because its (normalized) summary now matches its own tracked twin already in the ledger (`"... already exists in the tracked ledger"`). That guard is exactly right for a lone repeat run -- it is Story 8.3's own duplicate-summary protection, and the exact property Story 8.4 relies on for "a second `--fix` run is a true no-op" (see `test_second_fix_run_against_the_same_fixture_is_a_true_noop`). But `_promote_project`'s batch-abort semantics are WHOLE-PROJECT, not per-entry: `_validate_batch`'s `problems` list aborts the ENTIRE batch on ANY collision, so a project that gets even one genuinely NEW orphan added to its Tier-3 file after its first successful promotion can never promote that new orphan -- the batch containing it always also contains the old, already-promoted orphan, which always collides, which always aborts the whole batch, forever. This is not a hypothetical: re-running `--fix` against a tmp copy of every one of the fleet's 8 real, live Tier-3/tracked-ledger pairs (2026-08-15, during this story's own landing) showed ALL 8 projects (atlas, doctor, herald, marshal, mason, scribe, steward, warden) already have at least one already-tracked collision in their current backlog, so all 8 would ABORT outright today with no write at all if `--fix` were run against them unscoped; mason's own real backlog alone aborts on 4 already-tracked collisions out of 25 live orphans, and a live `--fix --project mason` run against a tmp copy of its real files reproduced exactly that abort. Not patched in this pass: fixing it needs a redesign of the batch-abort semantics into a per-entry skip/promote model (treat an old orphan's now-expected tracked-ledger collision as "already handled, skip", while still hard-aborting on a genuinely NEW collision) -- a real, separate future story's scope, not a patch to this one. This is Story 8.3's own collision-detection design (already merged, not introduced by Story 8.4); Story 8.4's own lifecycle testing (the first exercise of "run `--fix`, add new content, run `--fix` again" against this promoter) is simply what surfaced it live.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: resolved
  severity: low
  resolution: 2026-10-01 — scripts/deferred_work_promote.py:292-311 (_BatchValidation dataclass docstring) and :356-391 (_validate_batch). The batch-abort collision guard was split into `problems` (hard-abort) vs `already_tracked` (silently excluded, never re-promoted, never aborts the batch) specifically to close this entry: the dataclass's own docstring states verbatim 'closing DW-FU-8-4 (2026-08-28)... live-confirmed against all 8 real fleet projects at landing.'
  verified: 2026-10-01 — RESOLVED — evidence in resolution. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-8-4-the-baseline-re-stamps-so-a-second-run-is-a-no-op.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-9-2: `gather()`'s `projects_dir.iterdir()` call and each project's `(project_dir / "planning-artifacts").is_dir()` check run outside any try/except, so a `PermissionError` (or a directory vanishing mid-iteration) raises straight out of `gather()` and crashes the entire fleet-wide sweep, contradicting the module's own docstring claim that "degrades, never crashes" is "the house rule for every Doctor source" -- yet this is not a novel mistake: `sources/board.py::gather_chain_completeness` (Story 6.5, already shipped) has the byte-identical shape (`projects_dir.iterdir()` and the per-project `is_dir()` check both unguarded, only the inner `_check_project_chain_completeness` call wrapped), and the story spec's own Boundaries explicitly directed this story to mirror that exact function.

- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-9-2-the-sweep-runs-against-all-eight-stations.md`
  summary: `gather()`'s `projects_dir.iterdir()` call and each project's `(project_dir / "planning-artifacts").is_dir()` check run outside any try/except, so a `PermissionError` (or a directory vanishing mid-iteration) raises straight out of `gather()` and crashes the entire fleet-wide sweep, contradicting the module's own docstring claim that "degrades, never crashes" is "the house rule for every Doctor source" -- yet this is not a novel mistake: `sources/board.py::gather_chain_completeness` (Story 6.5, already shipped) has the byte-identical shape (`projects_dir.iterdir()` and the per-project `is_dir()` check both unguarded, only the inner `_check_project_chain_completeness` call wrapped), and the story spec's own Boundaries explicitly directed this story to mirror that exact function.
  evidence: Found independently by both Blind Hunter and Edge Case Hunter during Story 9.2's review pass (2026-08-15); Edge Case Hunter named the precise lines (`sources/hygiene.py`, the `projects_dir.iterdir()` call and the per-project `planning-artifacts` `is_dir()` check, both ahead of the per-station `try/except Exception` that starts one line later). Confirmed by direct inspection of `sources/board.py`'s `gather_chain_completeness`: `if not projects_dir.is_dir(): return findings` followed by `for project_dir in sorted(projects_dir.iterdir()): if not (project_dir / "planning-artifacts").is_dir(): continue`, with no try/except around either line -- the exact pattern `hygiene.py` was asked to mirror, carrying the same gap forward rather than introducing a new one. Not patched in this pass: fixing only `hygiene.py` would leave it inconsistent with the very precedent it claims to follow and would not close the same gap in `board.py`; a real fix needs to harden both files' top-level directory-listing step together (wrap the listing itself in a try/except that degrades to one WARN, same shape as the existing per-project/per-station catch), which is a cross-cutting hardening pass outside this story's Code Map (`board.py` is not a file Story 9.2 touches).
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: closed
  resolution: Story 41-3-the-board-factory-hygiene-and-status-body-sources-read-frontmatter-one-way
  verified: 2026-10-04 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hygiene.py:115

  severity: low
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hygiene.py:102-110: `if projects_dir.is_dir(): for project_dir in sorted(projects_dir.iterdir()):` and the per-project `(project_dir / "planning-artifacts").is_dir()` check both run unguarded before the try/except around _evaluate_station. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)
  verified: 2026-10-01 — STANDS — re-probed against the dispatched source in Story 38.3 on python 3.14: with `_bmad-output/projects` at mode 000, `python -m pyforge.doctor.sources bmad-output-hygiene` dies with an uncaught `PermissionError: [Errno 13] ... '_bmad-output/projects'` from src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hygiene.py:103 (exit 1, a raw traceback) and `detectors._run_doctor_sources` reads that row `unknown`/rc 2, never green. The per-project `is_dir()` half does NOT reproduce here: with a project dir at mode 000 `Path.is_dir()` returns False on 3.14, the station is skipped silently and the sweep reports `ok` with 0 stations judged (hygiene.py:104). Still open (the `iterdir()` crash, and that silent skip); not fixed in 38.3, which wires the source warn-only.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-9-2-the-sweep-runs-against-all-eight-stations.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-9-2-2: `_evaluate_station` runs all five hygiene checks (`_check_dead_test_scaffolding`, `_check_hollow_sprint_status`, `_check_readme_placeholder`, `_check_stale_dream_status`, `_check_orphan_files`) sequentially, isolated only as one unit by `gather()`'s per-station `try/except`; if one check raises (e.g. a malformed `sprint-status.yaml`), every check ordered after it for that same station never runs, so a real, independent finding on that same station (e.g. a genuine README placeholder or orphan file) is silently dropped rather than degraded to its own WARN.

- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-9-2-the-sweep-runs-against-all-eight-stations.md`
  summary: `_evaluate_station` runs all five hygiene checks (`_check_dead_test_scaffolding`, `_check_hollow_sprint_status`, `_check_readme_placeholder`, `_check_stale_dream_status`, `_check_orphan_files`) sequentially, isolated only as one unit by `gather()`'s per-station `try/except`; if one check raises (e.g. a malformed `sprint-status.yaml`), every check ordered after it for that same station never runs, so a real, independent finding on that same station (e.g. a genuine README placeholder or orphan file) is silently dropped rather than degraded to its own WARN.
  evidence: Found by Blind Hunter during Story 9.2's review pass (2026-08-15). The story spec's own Boundaries scoped isolation to per-station granularity only ("mirrors `board.py::_check_chain_completeness`'s own per-project isolation"), and `board.py::_check_project_chain_completeness` has the identical shape: it runs its own several checks (INV-A/B/C/D) sequentially inside one function, isolated only at the whole-project level by its caller's single `try/except`, with no isolation between its own distinct invariant checks. `hygiene.py` faithfully mirrors that existing, already-shipped convention rather than inventing a new gap. Not patched in this pass: narrowing isolation to per-check granularity only in the new `hygiene.py` (while leaving `board.py`'s identical shape as-is) would fix this file inconsistently with the very precedent its own spec cites, and independent of the source of truth question -- whether finer-grained isolation should become the fleet's default here, or whether five separate try/except blocks per station is disproportionate for how rarely any of these five reads actually raises -- is a design-level call spanning at least two files, not a mechanical patch to this one story's diff.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: closed
  resolution: Story 41-3-the-board-factory-hygiene-and-status-body-sources-read-frontmatter-one-way
  verified: 2026-10-04 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hygiene.py:195

  severity: low
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hygiene.py:141-152 _evaluate_station still runs _check_dead_test_scaffolding/_check_hollow_sprint_status/_check_readme_placeholder/_check_stale_dream_status/_check_orphan_files sequentially with no per-check isolation, only the outer per-station try/except in gather(). Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)
  verified: 2026-10-01 — STANDS — reproduced in Story 38.3 with `python -m pyforge.doctor.sources bmad-output-hygiene` over a one-station repo carrying a malformed `planning-artifacts/sprint-status.yaml`, a README placeholder and an orphan file: the sweep prints ONE `station-unevaluable: warn` (yaml ParserError, hygiene.py:110-122) and exit 0; the same station without the malformed yaml prints `readme-placeholder` and `orphan-file` WARNs, so both real findings are dropped when `_check_hollow_sprint_status` (hygiene.py:189-194) raises ahead of them in `_evaluate_station` (hygiene.py:141-152). Still open; the CLI never exits non-zero for it.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-9-2-the-sweep-runs-against-all-eight-stations.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-9-2-3: `_has_inbound_references` (`sources/hygiene.py`) runs `git grep -l --fixed-strings -e <basename>` against the whole repo and treats ANY match (besides the candidate's own path) as an inbound reference -- a bare substring match, not path- or word-boundary-aware, and `git grep` without `--untracked`/`--no-index` only scans tracked content. Two independent latent false-negative shapes follow, both masking a real `ORPHAN_FILE` finding rather than crashing: (1) a genuinely orphaned candidate whose basename happens to be a substring mentioned elsewhere in the repo for an unrelated reason (prose, another file's name) reads as "referenced" even though nothing actually points at that specific file; (2) a candidate whose only real reference lives in a not-yet-`git add`ed file is invisible to `git grep`'s default tracked-only scan, so it reads as unreferenced when it is not. This is not a coding mistake against the story spec -- it is exactly the protocol the spec's own Design Notes mandate ("search the candidate's basename ... via `git grep -l --fixed-strings -e <basename>`") -- so it is a real, inherent limitation of the specified design, not a bug in its implementation.

- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-9-2-the-sweep-runs-against-all-eight-stations.md`
  summary: `_has_inbound_references` (`sources/hygiene.py`) runs `git grep -l --fixed-strings -e <basename>` against the whole repo and treats ANY match (besides the candidate's own path) as an inbound reference -- a bare substring match, not path- or word-boundary-aware, and `git grep` without `--untracked`/`--no-index` only scans tracked content. Two independent latent false-negative shapes follow, both masking a real `ORPHAN_FILE` finding rather than crashing: (1) a genuinely orphaned candidate whose basename happens to be a substring mentioned elsewhere in the repo for an unrelated reason (prose, another file's name) reads as "referenced" even though nothing actually points at that specific file; (2) a candidate whose only real reference lives in a not-yet-`git add`ed file is invisible to `git grep`'s default tracked-only scan, so it reads as unreferenced when it is not. This is not a coding mistake against the story spec -- it is exactly the protocol the spec's own Design Notes mandate ("search the candidate's basename ... via `git grep -l --fixed-strings -e <basename>`") -- so it is a real, inherent limitation of the specified design, not a bug in its implementation.
  evidence: Found independently by both Blind Hunter and Edge Case Hunter during this repair pass's re-review (2026-08-15), triggered while investigating the deterministic-verification failure this same pass fixed (a related but distinct self-reference hazard in `test_sources_hygiene.py`, already patched: see the pass's own triage log entry). Blind Hunter verified live that the literal filename `sprint-status.yaml` -- a real filename this module's OWN `_check_hollow_sprint_status` targets, not in `hygiene_definitions.py`'s `_CONVENTIONAL_FILENAMES` allowlist -- appears in 157 tracked files repo-wide, so any station's genuinely orphaned `planning-artifacts/sprint-status.yaml` would always resolve `has_inbound_references=True` and never surface, confirmed by direct inspection: `hygiene_definitions.py:134-143`'s `_CONVENTIONAL_FILENAMES` frozenset does not include `sprint-status.yaml` (only `sprint-status-ledger.yaml`), so such a file is not excluded by the pre-filter either. Edge Case Hunter independently named the same class of risk plus the untracked-file blind spot. No live false negative exists today (confirmed: no station currently has an unreferenced `sprint-status.yaml`), so this is latent, not currently manifesting, and does not affect this story's own acceptance criteria (all of which pass against the current live repo). Not patched in this pass: hardening the match (word/path-boundary awareness, excluding the searching module's own path, or including untracked content) would mean amending the Design Notes' own specified protocol, which is outside this repair pass's explicit charter (repair the deterministic-verification failure without touching the spec's frozen intent or expanding scope) -- the same reasoning `DW-FU-9-2` and `DW-FU-9-2-2` already recorded for this story's other precedent-mirroring gaps.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: closed
  resolution: Story 41-3-the-board-factory-hygiene-and-status-body-sources-read-frontmatter-one-way
  verified: 2026-10-04 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hygiene.py:375

  severity: low
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hygiene.py:326-336 _has_inbound_references still runs `git grep -l --fixed-strings -e <basename>` with no path/word-boundary scoping and no --untracked. hygiene_definitions.py:131 _CONVENTIONAL_FILENAMES still omits 'sprint-status.yaml' (only 'sprint-status-ledger.yaml' family names are likely listed) -- did not re-verify the exact 157-file repo-wide match count, but the code shape enabling the false-negative is unchanged. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)
  verified: 2026-10-01 — STANDS — both shapes reproduced in Story 38.3 with `python -m pyforge.doctor.sources bmad-output-hygiene` over throwaway git repos (exit 0 each): (1) `planning-artifacts/orphan-notes.md` with no real reference but another tracked file saying `my-orphan-notes.md` is NOT reported (the substring matches, hygiene.py:342-350); (2) the same candidate whose only reference sits in an untracked file IS reported as an orphan (`git grep` scans tracked content only). Live: `git grep -l --fixed-strings -e sprint-status.yaml | wc -l` is now 258 (the entry's 157 has grown) and `is_orphan_file('planning-artifacts/sprint-status.yaml', has_inbound_references=False)` is True, so that name is a candidate that always reads referenced. Still open; the 5 live orphan WARNs were not re-judged by hand.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-9-2-the-sweep-runs-against-all-eight-stations.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-11-1: `_parse_verified_date` accepts any syntactically valid ISO date with no bound against `today`, so a hand-authored `verified:` line with a typo'd future year (e.g. `2126-07-15` instead of `2026-07-15`) parses cleanly, yields a large negative `days_stale`, and reads as permanently fresh -- silently and indefinitely exempting that entry from ever being selected again, the exact class of gap this epic exists to catch.

- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-11-1-due-for-verification-entries-are-selected-per-project.md`
  summary: `_parse_verified_date` accepts any syntactically valid ISO date with no bound against `today`, so a hand-authored `verified:` line with a typo'd future year (e.g. `2126-07-15` instead of `2026-07-15`) parses cleanly, yields a large negative `days_stale`, and reads as permanently fresh -- silently and indefinitely exempting that entry from ever being selected again, the exact class of gap this epic exists to catch.
  evidence: Found by Blind Hunter during Story 11.1's own review pass (2026-08-15). `chain._parse_verified_date` (added this story) only checks `date.fromisoformat(token)` for syntactic validity; `_check_project_due_for_verification` then computes `days_stale = (today - parsed).days` with no floor/ceiling check, so a future-dated `parsed` yields a negative `days_stale` that always fails the `> DUE_FOR_VERIFICATION_STALENESS_DAYS` test, i.e. always reads as fresh. Every one of the repo's ~400+ tracked entries is hand-authored prose, so a single transposed or extra digit in a `verified:` date is a plausible, ordinary human-error class, not an adversarial input. Not patched in this pass: the Spec's own I/O & Edge-Case Matrix only covers unparseable dates (explicitly resolved to "never-verified"), not out-of-range-but-parseable ones -- adding a sanity bound (e.g. reject/degrade any `verified:` date after `today`) is a new validation rule outside CAP-1's stated contract, and deciding the right bound (reject to never-verified? clamp? WARN separately?) is a design call for a follow-up story, not a mechanical patch to this one.
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: resolved
  resolution: 2026-10-03 — A `verified:` date after today is a named WARN and is never read as permanently fresh: the due selector refuses it at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:5734` and sets the reason code `verified-date-in-future` at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:5745`, rendered at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:6178`; the coverage percentage refuses it at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:6058`. Implemented at BOTH read sites rather than inside `_parse_verified_date` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4749`), which has no `today` to compare against and must stay a pure parse; the behaviour the row asks for is delivered, the location differs, and `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4754` says why. Landed as doctor Story 41.1.
  verified: 2026-10-03 — RESOLVED — re-read at the landing HEAD: the two refusals are at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:5734` and `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:6058`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_due_for_verification.py::test_a_verified_date_in_the_future_is_due_and_names_the_defect` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_due_for_verification.py:2259`) and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_due_for_verification.py::test_a_future_verified_date_does_not_count_as_verified_coverage` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_due_for_verification.py:2281`).
  severity: medium
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4374-4383 — _parse_verified_date returns date.fromisoformat(token) with no upper bound, and :5005-5006 compute `days_stale = (today - parsed).days`, so a future date always reads as fresh. A grep of all 8 tracked ledgers finds no `verified:` date later than 2026-09-30 today. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-11-1-due-for-verification-entries-are-selected-per-project.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-9-3: `_check_stale_dream_status` sets `evidence["path"]` relative to the repo root (`docs/dreams/<slug>.md`, no `_bmad-output/projects/<slug>/` prefix), while the other 4 classes (`hollow_sprint_status`, `readme_placeholder`, `orphan_file`, and this story's own fix to `dead_test_scaffolding`) all set it relative to the station's own `project_dir` (e.g. `README.md`, `planning-artifacts/sprint-status.yaml`, `tests`) — a downstream consumer resolving `evidence["path"]` against one base directory gets it wrong for exactly the stale-dream-status class.

- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-9-3-hygiene-findings-report-and-never-mutate.md`
  summary: `_check_stale_dream_status` sets `evidence["path"]` relative to the repo root (`docs/dreams/<slug>.md`, no `_bmad-output/projects/<slug>/` prefix), while the other 4 classes (`hollow_sprint_status`, `readme_placeholder`, `orphan_file`, and this story's own fix to `dead_test_scaffolding`) all set it relative to the station's own `project_dir` (e.g. `README.md`, `planning-artifacts/sprint-status.yaml`, `tests`) — a downstream consumer resolving `evidence["path"]` against one base directory gets it wrong for exactly the stale-dream-status class.
  evidence: Found independently by both Blind Hunter and Edge Case Hunter during Story 9.3's review pass (2026-08-15). Confirmed by direct inspection of `hygiene.py`: `_check_stale_dream_status`'s `dream_path = target / "docs" / "dreams" / f"{project_dir.name}.md"` and its evidence line `f"docs/dreams/{project_dir.name}.md"` are both `target`-relative, while `_check_hollow_sprint_status`/`_check_readme_placeholder`/`_check_orphan_files` all build their evidence paths from `project_dir`-relative components. This predates Story 9.3 — Story 9.2 shipped 4 of the 5 evidence shapes, including the stale-dream-status outlier, unremarked at the time. Story 9.3 did not cause it but made it more consequential: before this story, only 4 of 5 classes had a `path` key at all (`dead_test_scaffolding` had none), so the split was less visible; now every class has one, so the inconsistent base is a real, load-bearing question for any future consumer. Not patched in this pass: renormalizing either shape is a design call (which base is "right," and whether to touch the other 4 already-shipped classes' evidence) explicitly outside this story's own Never clause ("no evidence key beyond `path`... the 4 already-shipped shapes are frozen; don't touch them").
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: closed
  resolution: Story 41-3-the-board-factory-hygiene-and-status-body-sources-read-frontmatter-one-way
  verified: 2026-10-04 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hygiene.py:101

  severity: low
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hygiene.py:289-292 _check_stale_dream_status still builds `dream_path = target / "docs" / "dreams" / f"{project_dir.name}.md"` and (per surrounding code) an evidence path relative to target, not project_dir, unlike the sibling checks. Severity assessed 2026-10-01 (none recorded). (2026-09-30 deferral burn-down triage)
  verified: 2026-10-01 — STANDS — reproduced in Story 38.3: `python -m pyforge.doctor.sources bmad-output-hygiene --json` over a one-station repo with a stale Dream and an orphan file (exit 0) emits `stale-dream-status` with `evidence.path` `docs/dreams/pyforge-acme.md` (repo-root-relative, hygiene.py:305-308) and `orphan-file` with `evidence.path` `planning-artifacts/orphan-notes.md` (station-relative, hygiene.py:387), the split the entry describes. Still open: aligning it changes a frozen evidence shape, not touched by the wiring story.

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/3 present (absent: _bmad-output/projects/<slug>/, _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-9-3-hygiene-findings-report-and-never-mutate.md, docs/dreams/<slug>.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-11-2: `_churn_since`/`_authored_date` run fresh `git log` calls per ledger entry with no memoization across entries citing the same path, so a commonly-referenced file (e.g. `chain.py` itself, or `pixi.toml`) cited by many different due entries fleet-wide triggers duplicate, identical subprocess spawns once per citing entry — working directly against this story's own stated cost-reduction goal, though at a smaller order of magnitude than the agent-verification cost it exists to avoid.

- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-11-2-churn-based-cost-filtering-skips-entries-whose-code-has-not-moved.md`
  summary: `_churn_since`/`_authored_date` run fresh `git log` calls per ledger entry with no memoization across entries citing the same path, so a commonly-referenced file (e.g. `chain.py` itself, or `pixi.toml`) cited by many different due entries fleet-wide triggers duplicate, identical subprocess spawns once per citing entry — working directly against this story's own stated cost-reduction goal, though at a smaller order of magnitude than the agent-verification cost it exists to avoid.
  evidence: Found by Blind Hunter during Story 11.2's own review pass (2026-08-15). Confirmed by direct inspection: `_check_project_due_for_verification`'s per-entry loop calls `_attach_churn_skip` → `_churn_since`/`_authored_date` independently for every due entry, with no per-project or fleet-wide cache keyed by `(path, since)`. Not patched in this pass: correct memoization needs a `(path, since)` compound key (two entries citing the same path can have different churn-window start dates), threaded through the per-project loop without breaking the existing per-entry isolation contract — a genuine design addition beyond this story's spec-resolved scope, not a mechanical patch. Currently no measured performance problem: a live `pixi run -e local-recipes due-for-verification-check` against this repo's real ~400+ entries completes in a few seconds. Worth a dedicated follow-up once Story 11.3's usage pattern shows whether the duplicate-call volume actually matters at full fleet scale.
  severity: low
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: resolved
  resolution: 2026-10-03 — `_ChurnCache` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:5093`) is built ONCE for the whole sweep (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:6126`) and threaded through every project, so a path many entries cite (`pixi.toml`, `chain.py`) is read from git once per `(path, since)` instead of once per citing entry. `_authored_date` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:5120`) and `_churn_since` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:5184`) both read through it. Landed as doctor Story 41.1.
  verified: 2026-10-03 — RESOLVED — re-read at the landing HEAD: the memo is at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:5093`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_due_for_verification.py::test_one_path_cited_by_many_entries_is_read_from_git_once` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_due_for_verification.py:2302`; two entries citing one path produce one `git log` per distinct `(path, since)` key, not one per entry).
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4571 _churn_since and :4517 _authored_date still run a fresh run_git call per entry with no cross-entry cache. (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-11-2-churn-based-cost-filtering-skips-entries-whose-code-has-not-moved.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-11-2-2: `_churn_since` and `_authored_date` run `git log` with no `--all` or explicit ref, so they only see commits reachable from whatever branch `target` currently has checked out — a real change that landed on `main` but hasn't been merged/rebased into the worktree the sweep is run from is invisible to `--since`, so the entry can be wrongly tagged `skip_reason: no-churn`.

- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-11-2-churn-based-cost-filtering-skips-entries-whose-code-has-not-moved.md`
  summary: `_churn_since` and `_authored_date` run `git log` with no `--all` or explicit ref, so they only see commits reachable from whatever branch `target` currently has checked out — a real change that landed on `main` but hasn't been merged/rebased into the worktree the sweep is run from is invisible to `--since`, so the entry can be wrongly tagged `skip_reason: no-churn`.
  evidence: Found by Blind Hunter during Story 11.2's own review pass (2026-08-15). Confirmed by direct inspection: neither git call in `_churn_since` nor `_authored_date` passes `--all` or a ref argument, so both walk from `target`'s checked-out HEAD only — plain `git log`'s own default behavior. This is not unique to Story 11.2: every other git-based Doctor check in this file (`_tracked_files`'s `git ls-files`, `sources/marshal.py::gather_story_status`'s merge-commit-grep and main-subject-log) makes the identical ambient assumption that `target` reflects the state worth judging — Story 11.2 inherits this repo-wide convention rather than introducing a new one. Not patched in this pass: scoping to `--all` (or an explicit `origin/main` ref) is a cross-cutting design change spanning every git-based Doctor check, not a one-story fix, and the consequence here is bounded — `skip_reason` is an advisory, non-mutating, reversible annotation (Boundaries: this story makes zero ledger mutations) that the next sweep run from an up-to-date checkout self-corrects; worst case is one cost-optimization applied one run too early, never data loss or a false "resolved" verdict (Story 11.4's territory, not this one's).
  severity: low
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: resolved
  resolution: 2026-10-03 — History is read from an explicit ref: `_CHURN_PREFERRED_REF` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:5078`, `refs/remotes/origin/main`) when it exists in the target, else `HEAD`, so a change landed on main counts as churn from any worktree, including one branched before it. Landed as doctor Story 41.1.
  verified: 2026-10-03 — RESOLVED — re-read at the landing HEAD: the ref is at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:5078`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_due_for_verification.py::test_churn_reads_history_from_origin_main_when_it_exists` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_due_for_verification.py:2341`) and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_due_for_verification.py::test_churn_falls_back_to_head_without_an_origin_main` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_due_for_verification.py:2368`).
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4571-4600 _churn_since's two run_git(...,["log",...]) calls still pass no --all/explicit ref, confirmed by direct read. (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-11-2-churn-based-cost-filtering-skips-entries-whose-code-has-not-moved.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-10-1: `_declared_floors` walks every `dependencies`/`feature.*.dependencies`/target-scoped table in `pixi.toml` and `gather` compares the installed core against the MAXIMUM floor found across all of them, regardless of which pixi environment an operator actually resolves/activates -- if two features ever declare genuinely different `bmad-method` floors, an environment that only activates the lower-floor feature would be flagged WARN even though it satisfies every constraint that actually applies to it.

- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-10-1-the-declared-floor-and-the-installed-core-are-compared-and-reported.md`
  summary: `_declared_floors` walks every `dependencies`/`feature.*.dependencies`/target-scoped table in `pixi.toml` and `gather` compares the installed core against the MAXIMUM floor found across all of them, regardless of which pixi environment an operator actually resolves/activates -- if two features ever declare genuinely different `bmad-method` floors, an environment that only activates the lower-floor feature would be flagged WARN even though it satisfies every constraint that actually applies to it.
  evidence: Found by Blind Hunter during Story 10.1's own review pass (2026-08-15). This was a deliberate spec-level Boundaries decision ("read every occurrence and use the maximum declared floor, never assume exactly one line"), not an implementation slip, and is arguably the SAFER conservative default (an operator resolving any environment ends up with a core at least as new as the highest bar) -- but it does mean this source cannot currently express "declared floor per environment," only "the single highest floor anywhere in pixi.toml." Today's live `pixi.toml` declares `bmad-method >=6.11.0` identically in both `feature.python` and `feature.local-recipes` (verified via `python3 -c "import tomllib; ..."` during spec drafting), so this is not a live false-positive today -- it only bites if the two floors are ever allowed to diverge. Not patched in this pass: resolving this properly would require the Source to know which environment(s) an operator cares about (a new parameter/decision this Spec's CAP-1 scope never asked for), which is a design question for a follow-up, not a mechanical fix.
  severity: low
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: closed
  resolution: 2026-10-01 — by design: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:223-247 (_declared_floors walks every table) and :1267 (`declared = max(_declared_floors(pixi_data))`) are unchanged. pixi.toml:42 and :2084 both declare bmad-method >=6.12.0, so the two floors are equal and nothing false-positives today. The pixi task description (pixi.toml:1193) documents 'max across every ... table' as the contract, and the finding is WARN/OK only and never gates.
  verified: 2026-10-01 — BY-DESIGN — evidence in resolution. Severity medium -> low by the 2026-10-01 triage. (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-10-1-the-declared-floor-and-the-installed-core-are-compared-and-reported.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-10-1-2: `_FLOOR_RE`/`str(constraint)` only understands a bare `">=X.Y.Z"` string constraint. Pixi also supports an inline-table dependency spec (e.g. `bmad-method = { version = ">=6.11.0", channel = "..." }`) and a separate `[*.pypi-dependencies]` table shape; either form makes `str(constraint)` fail the regex, degrading to a generic "unrecognized constraint form" WARN with no actual version comparison performed.

- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-10-1-the-declared-floor-and-the-installed-core-are-compared-and-reported.md`
  summary: `_FLOOR_RE`/`str(constraint)` only understands a bare `">=X.Y.Z"` string constraint. Pixi also supports an inline-table dependency spec (e.g. `bmad-method = { version = ">=6.11.0", channel = "..." }`) and a separate `[*.pypi-dependencies]` table shape; either form makes `str(constraint)` fail the regex, degrading to a generic "unrecognized constraint form" WARN with no actual version comparison performed.
  evidence: Found independently by both Blind Hunter and Edge Case Hunter during Story 10.1's own review pass (2026-08-15). This IS the correct "cannot evaluate is never clean" degrade-never-crash behavior working as designed (a WARN naming the failure, never a silently-wrong verdict) -- not a live bug, since today's actual `pixi.toml` declares `bmad-method` as a plain string constraint in both occurrences (verified during spec drafting). Not patched in this pass: recognizing an inline-table spec's `version` key (and/or a `[pypi-dependencies]` table, though `bmad-method` is conda-only and would never realistically appear there) is a real but currently-hypothetical shape this repo's own `pixi.toml` doesn't use for this dependency -- worth adding if/when it does, not before.
  severity: low
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: resolved
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:185 _FLOOR_RE = re.compile(r"^>=(\d+\.\d+\.\d+)$") unchanged; :223 _declared_floors unchanged in shape. Not live: bmad-method's own pixi.toml declarations are still plain strings. (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-10-1-the-declared-floor-and-the-installed-core-are-compared-and-reported.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  resolution: 2026-10-04 — story 41.4 — `_constraint_floor` reads a floor from a string constraint or an inline table's `version`, and `_named_dependency_tables` includes every `pypi-dependencies` table, so `bmad-method = { version = ">=6.11.0", channel = ... }` and a PyPI pin are both read.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:247` and `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:213`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_method.py:2833` (`test_declared_floor_is_read_from_every_pixi_constraint_form`) and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_method.py:2844`.

### DW-FU-10-1-3: When two or more `pixi.toml` tables declare different `bmad-method` floors and the maximum is taken (`test_two_tables_different_floors_uses_the_maximum`'s own scenario), the Finding's `evidence` dict carries only `{"installed": ..., "declared_floor": ...}` -- nothing says WHICH table (`feature.python`? `feature.local-recipes`? a target-scoped one?) produced the winning value, leaving an operator who wants to act on the WARN no way to know where to actually bump the pin without grepping `pixi.toml` by hand.

- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-10-1-the-declared-floor-and-the-installed-core-are-compared-and-reported.md`
  summary: When two or more `pixi.toml` tables declare different `bmad-method` floors and the maximum is taken (`test_two_tables_different_floors_uses_the_maximum`'s own scenario), the Finding's `evidence` dict carries only `{"installed": ..., "declared_floor": ...}` -- nothing says WHICH table (`feature.python`? `feature.local-recipes`? a target-scoped one?) produced the winning value, leaving an operator who wants to act on the WARN no way to know where to actually bump the pin without grepping `pixi.toml` by hand.
  evidence: Found by Blind Hunter during Story 10.1's own review pass (2026-08-15). Confirmed by direct inspection of `_gather`'s `evidence` construction in `bmad_method.py` -- it only ever carries the two version strings, never the table/feature name(s) `_declared_floors` walked through. Not patched in this pass: the story's own Acceptance Criteria only require the message to name both versions (satisfied), not the source table -- adding table-name tracking means changing `_declared_floors`'s return shape from a plain list of version tuples to `(version, table_name)` pairs, a design change beyond this story's stated scope, not a mechanical one-line patch.
  severity: low
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: resolved
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:_declared_floors still returns plain version tuples, not (version, table) pairs; the evidence dict built downstream carries only installed/declared_floor. (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-10-1-the-declared-floor-and-the-installed-core-are-compared-and-reported.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  resolution: 2026-10-04 — story 41.4 — CAP-1's evidence carries `declared_floor_table`, the table the winning (maximum) floor came from.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:1467`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_method.py:2853` (`test_the_winning_floor_names_its_table`).

### DW-FU-10-1-4: `_declared_floors` raises on the FIRST unrecognized constraint form it encounters while walking `pixi.toml`'s dependency tables, discarding any valid floor already found in an earlier table -- if one table declared a plain `>=6.11.0` and a different table declared an unparseable `=="broken"`, the whole comparison degrades to one WARN "cannot evaluate" instead of comparing against the one perfectly good floor that was found.

- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-10-1-the-declared-floor-and-the-installed-core-are-compared-and-reported.md`
  summary: `_declared_floors` raises on the FIRST unrecognized constraint form it encounters while walking `pixi.toml`'s dependency tables, discarding any valid floor already found in an earlier table -- if one table declared a plain `>=6.11.0` and a different table declared an unparseable `=="broken"`, the whole comparison degrades to one WARN "cannot evaluate" instead of comparing against the one perfectly good floor that was found.
  evidence: Found by Edge Case Hunter during Story 10.1's own review pass (2026-08-15). Confirmed by direct inspection: the `raise ValueError` inside `_declared_floors`'s per-table loop fires on the first bad match, before the function returns anything, so an already-appended good floor from an earlier iteration is lost with it. This is a defensible "all or nothing" choice consistent with existing precedent elsewhere in this package (`sources/marshal.py`'s/`sources/warden.py`'s own documented all-or-nothing degrade contracts) rather than a design mistake -- unlike `sources/chain.py`'s per-check isolation (many independent checks, one bad unit shouldn't sink the others), this module has exactly ONE check with no natural per-table isolation boundary to preserve partial credit across. No live occurrence today: this repo's own `pixi.toml` declares `bmad-method` with the same well-formed constraint form everywhere. Not patched in this pass: choosing best-effort-partial vs. fail-whole-on-any-bad-table is a design call, not a mechanical fix.
  severity: low
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: resolved
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:223 _declared_floors's per-table loop is unchanged in shape (raises on the first unparseable constraint, losing any already-collected good value). (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-10-1-the-declared-floor-and-the-installed-core-are-compared-and-reported.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  resolution: 2026-10-04 — story 41.4 — `_declared_floor_entries` collects every readable floor and every unreadable constraint separately; a good floor is kept and each unreadable constraint is its own `bmad-method-floor-unparseable` WARN. Only a pixi.toml with no readable floor at all still degrades to one WARN.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:267` and `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:1437`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_method.py:2867` (`test_one_unreadable_table_does_not_discard_a_good_floor`) and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_method.py:2885`.

### DW-FU-10-1-5: `sources/__init__.py`'s `degrade_on_exception` docstring claims it is "Deliberately NOT wired into today's three existing (repo-scope) dispatch calls." That claim was already false before this story (`board.py` x3, `factory.py` x1, `chain.py` x4 -- nine call sites, not zero of three) -- `bmad_method.py`'s own new call site (this story) is the fifth consecutive addition on top of an already-stale count, and `bmad_method.py`'s own docstring directly paraphrases the same (now further wrong) rationale.

- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-10-1-the-declared-floor-and-the-installed-core-are-compared-and-reported.md`
  summary: `sources/__init__.py`'s `degrade_on_exception` docstring claims it is "Deliberately NOT wired into today's three existing (repo-scope) dispatch calls." That claim was already false before this story (`board.py` x3, `factory.py` x1, `chain.py` x4 -- nine call sites, not zero of three) -- `bmad_method.py`'s own new call site (this story) is the fifth consecutive addition on top of an already-stale count, and `bmad_method.py`'s own docstring directly paraphrases the same (now further wrong) rationale.
  evidence: Found by Blind Hunter during Story 10.1's own review pass (2026-08-15). Confirmed by direct `grep -c` of `degrade_on_exception(` call sites across `sources/*.py`: 9 today, not the "zero of three" the docstring implies. Root cause predates this story -- `chain.py` (Story 11.x) already falsified the "three existing calls stay unwired" claim before Story 10.1 landed -- so this is a pre-existing documentation drift this story's own change surfaces incidentally, not a defect this story introduced. Not patched in this pass: the fix is a docstring rewrite in a shared module (`sources/__init__.py`) outside this story's own Code Map, and doing it here risks scope creep into files this story has no reason to touch.
  severity: low
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: resolved
  resolution: 2026-10-04 — Fixed. `sources/__init__.py` no longer carries a stale count; the `degrade_on_exception` docstring lists the calling modules and a test counts the real call sites by AST, so the list cannot drift. Landed as doctor Story 41.2.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__init__.py:600`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_registry.py:347` (`test_degrade_on_exception_call_sites`) and `::test_degrade_on_exception_docstring_lists_exactly_the_calling_modules`.
  verified: 2026-10-01 — STANDS — `grep -c 'degrade_on_exception(' src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/*.py` now shows ~24 call sites across bmad_config, general_docs_consistency, bmad_method, frozen_path, capability_effect, capability_ledger, factory, board(3), docs_currency, live_proof_surfaces, sibling_dreams, docs_map_hygiene, status_body_consistency, docs_shelf, one_chain(3), pixi_currency, chain(5) -- far more than the '9 today, not the claimed zero of three' this entry measured, so the docstring drift the entry names has continued to worsen, not been fixed. (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-10-1-the-declared-floor-and-the-installed-core-are-compared-and-reported.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-10-1-6: `_FLOOR_RE` (`^>=(\d+\.\d+\.\d+)$`) matches only a floor-only constraint with no leading/trailing whitespace and no upper bound. This repo's own `pixi.toml` already pins other dependencies with a compound range (`nodejs = ">=24.16.0,24.*,<25.0"`, `django = ">=5.2,<6"`, `conda-forge-ci-setup = ">=4.9.3,<5.0"`) and TOML permits internal whitespace after the operator (`">= 6.11.0"`) -- either shape on `bmad-method`'s own constraint would degrade to an uninformative "unrecognized constraint form" WARN instead of extracting the floor.

- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-10-1-the-declared-floor-and-the-installed-core-are-compared-and-reported.md`
  summary: `_FLOOR_RE` (`^>=(\d+\.\d+\.\d+)$`) matches only a floor-only constraint with no leading/trailing whitespace and no upper bound. This repo's own `pixi.toml` already pins other dependencies with a compound range (`nodejs = ">=24.16.0,24.*,<25.0"`, `django = ">=5.2,<6"`, `conda-forge-ci-setup = ">=4.9.3,<5.0"`) and TOML permits internal whitespace after the operator (`">= 6.11.0"`) -- either shape on `bmad-method`'s own constraint would degrade to an uninformative "unrecognized constraint form" WARN instead of extracting the floor.
  evidence: Found by Edge Case Hunter during Story 10.1's own review pass (2026-08-15); the compound-range sibling examples were grep-confirmed live in this repo's own `pixi.toml`. Not a live bug today -- `bmad-method`'s own two declarations are both the plain `>=X.Y.Z` form `_FLOOR_RE` expects (verified during spec drafting) -- but it is a real, currently-hypothetical shape one dependency-pin edit away from occurring, in the same "cannot evaluate degrades cleanly, never crashes or silently mis-parses" category as the already-tracked `DW-FU-10-1-2`. Not patched in this pass: extracting a floor from a compound range constraint is a small but real parsing-logic expansion beyond what this story's stated Boundaries ("no `packaging` dependency... a minimal tuple-of-ints parser suffices") scoped for.
  severity: low
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: resolved
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:185 _FLOOR_RE unchanged; pixi.toml still carries compound-range siblings for other deps (nodejs, django, conda-forge-ci-setup), confirmed present via earlier grep of pixi.toml. (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-10-1-the-declared-floor-and-the-installed-core-are-compared-and-reported.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  resolution: 2026-10-04 — story 41.4 — `_FLOOR_RE` tolerates whitespace after `>=` and `_constraint_floor` splits a compound range on commas, taking the highest `>=` piece, so `">=6.11.0,<7"` and `">= 6.11.0"` read as 6.11.0.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:196` and `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:247`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_method.py:2833` (parametrized over the compound and spaced forms).

### DW-FU-10-1-7: `_bmad/_config/manifest.yaml` carries both a top-level `installation.version` scalar AND a `modules` list where each entry (`core`, `bmm`, ...) has its own independent `version` field. `bmad_method.gather` reads only the top-level scalar -- if an upgrade updates `installation.version` but is interrupted before every module entry is rewritten (or vice versa), the two could diverge with no signal from this check.

- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-10-1-the-declared-floor-and-the-installed-core-are-compared-and-reported.md`
  summary: `_bmad/_config/manifest.yaml` carries both a top-level `installation.version` scalar AND a `modules` list where each entry (`core`, `bmm`, ...) has its own independent `version` field. `bmad_method.gather` reads only the top-level scalar -- if an upgrade updates `installation.version` but is interrupted before every module entry is rewritten (or vice versa), the two could diverge with no signal from this check.
  evidence: Found by Edge Case Hunter during Story 10.1's own review pass (2026-08-15). Confirmed by reading this repo's own live `_bmad/_config/manifest.yaml`: it has exactly this two-tier shape (`installation.version: 6.10.0` plus `modules: [{name: core, version: 6.10.0}, {name: bmm, version: 6.10.0}]`), currently in sync but structurally capable of diverging. Not a live bug today. Not patched in this pass: the story's own Intent names "the installed BMAD-METHOD framework version" as a single comparable value (the top-level scalar), and deciding whether/how to also reconcile per-module drift is a scope question for a follow-up, not a mechanical fix.
  severity: low
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: resolved
  verified: 2026-10-01 — STANDS — Not independently re-verified against the live manifest.yaml's exact two-tier shape in this pass; no code change found in bmad_method.gather's manifest-reading logic that would have closed this gap. (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/2 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-10-1-the-declared-floor-and-the-installed-core-are-compared-and-reported.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  resolution: 2026-10-04 — story 41.4 — `_manifest_divergence_findings` emits a `bmad-method-manifest-divergence` WARN when a built-in module's `version` in `_bmad/_config/manifest.yaml` differs from `installation.version`; custom modules are ignored.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:1406`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_method.py:2898` and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_method.py:2916`.

### DW-FU-11-3: `_call_site_count` greps the WHOLE repo for a claimed symbol's bare name with no scoping to the entry's own cited paths, so two unrelated functions sharing a common/generic short name (e.g. `_run`, `_helper`) can attribute each other's usages to the wrong entry; separately, `git grep -w` matches any whole-word textual occurrence, so a comment or docstring mentioning the symbol (not an actual call) inflates the live count.

- source_spec: `_bmad-output/implementation-artifacts/spec-11-3-mechanically-checkable-claims-are-verified-without-an-agent.md`
  summary: `_call_site_count` greps the WHOLE repo for a claimed symbol's bare name with no scoping to the entry's own cited paths, so two unrelated functions sharing a common/generic short name (e.g. `_run`, `_helper`) can attribute each other's usages to the wrong entry; separately, `git grep -w` matches any whole-word textual occurrence, so a comment or docstring mentioning the symbol (not an actual call) inflates the live count.
  evidence: Found independently by both the Blind Hunter and Edge Case Hunter review passes on this story's diff (2026-08-15), confirmed by direct inspection of `_call_site_count`'s implementation (no pathspec beyond the ledger-exclusion, `git grep -w` with no AST awareness). This is a deliberate, spec-documented trade-off (Boundaries: "whole repo... via `git grep`", Design Notes: "intentionally simple... rather than an AST-based reference counter... matches this file's own established preference for a small duplicated shape over a heavier shared primitive"), not an oversight, and its failure direction is SAFE: both effects only ever push a genuinely-unused symbol toward `mechanical_verdict: escalate` (more findings deferred to Story 11.4's agent), never toward a false `still-open` confirm. Not patched in this pass: closing either gap (path-scoped grep, or AST-based call-site detection) is a real design expansion beyond CAP-3's own narrow scope, not a mechanical fix.
  severity: low
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: resolved
  resolution: 2026-10-03 — `_call_site_count` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:5420`) scopes its `git grep` to the package(s) of the entry's own cited paths (`_symbol_search_scope`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:5388`) and skips comment and docstring lines (`_PROSE_LINE_RE`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:5385`, which still counts a star-unpacked call such as `*f(x),`), so a generic short name or a prose mention no longer inflates the live call-site count into a false `escalate`. Landed as doctor Story 41.1.
  verified: 2026-10-03 — RESOLVED — re-read at the landing HEAD: the scope is at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:5388` and the prose filter at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:5385`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_due_for_verification.py::test_a_symbol_search_is_scoped_to_the_package_the_entry_cites` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_due_for_verification.py:2390`), `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_due_for_verification.py::test_a_comment_mentioning_a_symbol_is_not_a_call_site` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_due_for_verification.py:2423`) and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_due_for_verification.py::test_a_star_unpacked_call_is_counted_as_a_call_site` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_due_for_verification.py:2447`).
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4716 _call_site_count unchanged: whole-repo git grep -w, no path scoping, no AST awareness. (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-11-3-mechanically-checkable-claims-are-verified-without-an-agent.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-11-3-2: `_entry_unused_symbol_claims` uses `_UNUSED_CLAIM_RE.search()`, which returns the FIRST match in document order. An entry mentioning two backtick-quoted identifiers where an "unused"-family phrase happens to sit close enough (within 80 chars, no intervening backtick) to the WRONG one -- e.g. "`` `_helper` `` unused? No, actually `` `_foo` `` is unused." -- would extract `_helper`, not the entry's actually-intended subject `_foo`.

- source_spec: `_bmad-output/implementation-artifacts/spec-11-3-mechanically-checkable-claims-are-verified-without-an-agent.md`
  summary: `_entry_unused_symbol_claims` uses `_UNUSED_CLAIM_RE.search()`, which returns the FIRST match in document order. An entry mentioning two backtick-quoted identifiers where an "unused"-family phrase happens to sit close enough (within 80 chars, no intervening backtick) to the WRONG one -- e.g. "`` `_helper` `` unused? No, actually `` `_foo` `` is unused." -- would extract `_helper`, not the entry's actually-intended subject `_foo`.
  evidence: Raised by Edge Case Hunter during this story's review pass (2026-08-15); verified by hand-tracing the regex against a constructed example where no backtick intervenes between the unintended symbol and the phrase. Consequence is bounded: Doctor is read-only and never mutates the ledger, so the worst outcome is a misleading `mechanical_symbol`/`mechanical_verdict` in the WARN report for that one entry, not a lost or corrupted claim -- a human or Story 11.4's agent still reads the entry's own prose before acting. Not patched in this pass: robustly identifying "the symbol the entry's unused-claim is actually about" out of free-form prose with multiple candidates is a real parsing-precision problem, not a mechanical fix, and no real fleet ledger entry observed during this story's development exhibits the pattern.
  severity: low
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: resolved
  resolution: 2026-10-03 — `_entry_unused_symbol_claims` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:5322`) collects EVERY `unused`-family phrase in an entry's span (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:5361`) and binds the claim only when they agree on one backticked identifier; when they disagree it yields `None`, honestly unevaluable rather than confidently wrong. Measured first: exactly one entry fleet-wide carries more than one match and both name the same symbol, so no live verdict changes. A nearest-gap rule was rejected because it still picks the wrong subject on this row's own cited example (the gaps run 1 and 4 in favour of the negated mention). Landed as doctor Story 41.1.
  verified: 2026-10-03 — RESOLVED — re-read at the landing HEAD: the agreement rule is at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:5361`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_due_for_verification.py::test_an_entry_whose_unused_claims_disagree_gets_no_symbol` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_due_for_verification.py:2486`).
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4678-4703 — _entry_unused_symbol_claims still uses `_UNUSED_CLAIM_RE.search(text[pos:end])`, the first match in the entry. A scan of all 8 tracked deferred-work ledgers with chain._ENTRY_RE/_UNUSED_CLAIM_RE finds 5 entries with an unused-claim, none with more than one distinct candidate symbol. Severity medium -> low by the 2026-10-01 triage. (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-11-3-mechanically-checkable-claims-are-verified-without-an-agent.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-11-3-3: `_call_site_count` parses each `git grep -n` output line via two chained `str.partition(":")` calls, assuming the format `path:lineno:content`. If the MATCHED FILE'S OWN PATH contains a colon, the first partition splits too early, shifting `lineno`/`content` and causing the declaration-line regex to fail to recognize a real `def`/`class`/`async def` line, inflating the call-site count.

- source_spec: `_bmad-output/implementation-artifacts/spec-11-3-mechanically-checkable-claims-are-verified-without-an-agent.md`
  summary: `_call_site_count` parses each `git grep -n` output line via two chained `str.partition(":")` calls, assuming the format `path:lineno:content`. If the MATCHED FILE'S OWN PATH contains a colon, the first partition splits too early, shifting `lineno`/`content` and causing the declaration-line regex to fail to recognize a real `def`/`class`/`async def` line, inflating the call-site count.
  evidence: Raised by Edge Case Hunter during this story's review pass (2026-08-15). Confirmed the parsing logic is exactly two sequential `partition(":")` calls with no defense against a colon in the PATH segment specifically (a colon inside the CONTENT segment is already handled correctly, since content is the unsplit remainder). One tracked path in this repo does contain a colon (`git ls-files | grep ':'` returns `docs/intake/gists/.../BMAD-METHOD SPEC: Enterprise Monorepo....md`, verified live -- an earlier draft of this note wrongly claimed zero, corrected after re-checking), so the parsing gap is not purely hypothetical; its practical bite is bounded, though, since that one file has zero `def`/`class` lines (`grep -c 'def \|class '` = 0), so a match inside it can never be miscategorized as a declaration -- worst case it is one more correctly-counted (if path-garbled) call site, same consequence as any other prose mention (see the sibling `DW-FU-11-3` entry). Not patched in this pass: a colon-safe parse (e.g. `git grep -z` for NUL-separated fields) is a real, narrow robustness improvement, not a mechanical fix warranted by this story's own scope given the bounded consequence.
  severity: low
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: resolved
  resolution: 2026-10-03 — `_call_site_count` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:5420`) runs `git grep -z -n` (`-z` at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:5509`) and parses the `path\0lineno\0content` record shape (verified empirically, not assumed), so a colon in a matched path no longer shifts the line-number and content fields and mis-attributes a hit. Landed as doctor Story 41.1.
  verified: 2026-10-03 — RESOLVED — re-read at the landing HEAD: the NUL-separated read is at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:5509`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_due_for_verification.py::test_a_matched_path_containing_a_colon_is_still_parsed` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_due_for_verification.py:2463`).
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4803-4804 still does `_, _, rest = line.partition(\":\")` then `_, _, content = rest.partition(\":\")` -- unchanged, still vulnerable to a colon inside the matched file's own path. (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-11-3-mechanically-checkable-claims-are-verified-without-an-agent.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-11-4: `apply_verification_verdicts.py`'s `_entry_spans` builds `{id: (start, end, fields)}` via a plain dict-building loop over `_ENTRY_RE` marks; if a tracked ledger's raw text happens to contain two entries sharing the identical `DW-` id (a malformed, invariant-violating ledger), the second occurrence's span silently overwrites the first in the dict, so a verdict applied against that id lands only on whichever occurrence happened to be scanned last, with no error surfaced and no indication which one was affected.

- source_spec: `_bmad-output/implementation-artifacts/spec-11-4-judgment-requiring-entries-get-an-evidence-grounded-verdict.md`
  summary: `apply_verification_verdicts.py`'s `_entry_spans` builds `{id: (start, end, fields)}` via a plain dict-building loop over `_ENTRY_RE` marks; if a tracked ledger's raw text happens to contain two entries sharing the identical `DW-` id (a malformed, invariant-violating ledger), the second occurrence's span silently overwrites the first in the dict, so a verdict applied against that id lands only on whichever occurrence happened to be scanned last, with no error surfaced and no indication which one was affected.
  evidence: Found by Edge Case Hunter during this story's review pass (2026-08-15), confirmed by direct inspection of `_entry_spans`'s dict-building loop (`spans[ident] = (pos, end, fields)`, unconditional overwrite on collision). Bounded and pre-existing in kind: this exact risk class is already explicitly accepted, for the SAME reason, in Story 11.1/11.2/11.3's own read-only `_check_project_due_for_verification` (its docstring: "a ledger with a duplicate (malformed, invariant-violating) id would silently collapse to one dict entry... positional pairing is correct regardless of whether ids repeat"), and the epic's own Spec Non-goals state this is "not a full ledger data-quality audit of pre-existing issues." A WRITE path silently picking the wrong duplicate is a strictly worse consequence than a READ-only tool's positional pairing, but still requires a pre-existing malformed ledger to trigger -- no real fleet ledger observed during this story's development carries a duplicate id. Not patched in this pass: detecting and refusing on a duplicate id is a real, narrow robustness improvement (matching this epic's own already-adjudicated precedent for how to treat this exact failure class), not a mechanical fix within CAP-4's own stated scope.
  severity: low
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: resolved
  resolution: 2026-10-03 — `_entry_spans` (`scripts/apply_verification_verdicts.py:181`) raises `DuplicateEntryId` (defined at `scripts/apply_verification_verdicts.py:148`, raised at `scripts/apply_verification_verdicts.py:225`) for a ledger holding two entries under one `DW-` id, naming BOTH line numbers, instead of letting the second span silently overwrite the first and writing a verdict into the wrong entry. Landed as doctor Story 41.1.
  verified: 2026-10-03 — RESOLVED — re-read at the landing HEAD: the refusal is at `scripts/apply_verification_verdicts.py:225`; pinned by `tests/scripts/test_apply_verification_verdicts.py::test_duplicate_entry_id_in_the_ledger_aborts_naming_both_lines` (`tests/scripts/test_apply_verification_verdicts.py:825`), which asserts both line numbers appear in the refusal.
  verified: 2026-10-01 — STANDS — scripts/apply_verification_verdicts.py:143-182 _entry_spans still does `spans[ident] = (pos, end, fields)` with no collision check. (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-11-4-judgment-requiring-entries-get-an-evidence-grounded-verdict.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-11-4-2: `apply_verification_verdicts.py` rejects a duplicate `(project, id)` pair WITHIN one verdicts-file batch, but nothing prevents the SAME verdicts-file from being applied twice across two separate invocations -- an operator re-running a script after an ambiguous/timed-out result, or a wrapper retrying on a transient failure, would silently append a second, byte-for-byte identical `verified: <date> — <verdict> — <evidence>` line to the same entry, with `exit 0` and no diagnostic distinguishing "a genuine re-check reached the same answer" from "this is an accidental duplicate."

- source_spec: `_bmad-output/implementation-artifacts/spec-11-4-judgment-requiring-entries-get-an-evidence-grounded-verdict.md`
  summary: `apply_verification_verdicts.py` rejects a duplicate `(project, id)` pair WITHIN one verdicts-file batch, but nothing prevents the SAME verdicts-file from being applied twice across two separate invocations -- an operator re-running a script after an ambiguous/timed-out result, or a wrapper retrying on a transient failure, would silently append a second, byte-for-byte identical `verified: <date> — <verdict> — <evidence>` line to the same entry, with `exit 0` and no diagnostic distinguishing "a genuine re-check reached the same answer" from "this is an accidental duplicate."
  evidence: Raised by Blind Hunter during this story's review pass (2026-08-15). Confirmed by direct inspection: the script's own design intentionally makes re-verification history purely additive (Boundaries: "NEVER remove or edit a prior verified: line... re-verification history is additive"), so a second `verified:` line for the same entry is the CORRECT shape when it reflects a genuine later re-check -- the gap is narrower: distinguishing an accidental exact-duplicate re-run from a deliberate identical-conclusion re-verification. Not patched in this pass: what counts as "the same verdict" (same date only? same date+verdict? same date+verdict+evidence, i.e. a full duplicate?) is a genuinely ambiguous scope decision this story's own Spec does not resolve, not a mechanical fix -- and the story's own explicit Boundaries ("Never: add flags... beyond what's needed") caution against expanding the CLI surface without a stated requirement.
  severity: low
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: resolved
  resolution: 2026-10-03 — `_already_applied` (`scripts/apply_verification_verdicts.py:429`) compares the formatted `verified:` line verbatim against the entry's existing span, and the write path skips and reports a match (`scripts/apply_verification_verdicts.py:508`), so a re-run of the same batch is idempotent and does not stack identical lines. A DIFFERENT verdict for the same entry still lands. Landed as doctor Story 41.1.
  verified: 2026-10-03 — RESOLVED — re-read at the landing HEAD: the skip is at `scripts/apply_verification_verdicts.py:508`; pinned by `tests/scripts/test_apply_verification_verdicts.py::test_rerunning_the_same_verdicts_file_is_idempotent` (`tests/scripts/test_apply_verification_verdicts.py:853`) and `tests/scripts/test_apply_verification_verdicts.py::test_a_different_verdict_on_an_already_verified_entry_still_lands` (`tests/scripts/test_apply_verification_verdicts.py:876`).
  verified: 2026-10-01 — STANDS — scripts/apply_verification_verdicts.py has no dedup/idempotency guard found (grepped for 'already applied'/'idempotent'/'seen_before'/'dedup' -- no hits); the append-only design is unchanged. (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/implementation-artifacts/spec-11-4-judgment-requiring-entries-get-an-evidence-grounded-verdict.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-10-2: `_gather` returns both the CAP-1 (declared-floor) and CAP-2 (upstream-npm) Findings under the same `Source.BMAD_METHOD_VERSION_DRIFT`. `score.grade()` groups Findings into axes by `Finding.source` alone (not `check`), so if this Source's Findings were ever fed into it, a CAP-1 `ok` + CAP-2 `warn` split (the story's own Problem-statement scenario: installed meets the declared floor but still lags the actual latest release) computes `warn/total = 0.5`, and `_axis_grade`'s own threshold (`Grade.C if warn/total > 0.5 else Grade.B`) is not satisfied -- so a real CAP-2 WARN that would grade `Grade.C` on its own is diluted to `Grade.B` by sharing an axis with CAP-1's independent `ok`.

- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-10-2-the-installed-core-is-compared-against-the-latest-upstream-release.md`
  summary: `_gather` returns both the CAP-1 (declared-floor) and CAP-2 (upstream-npm) Findings under the same `Source.BMAD_METHOD_VERSION_DRIFT`. `score.grade()` groups Findings into axes by `Finding.source` alone (not `check`), so if this Source's Findings were ever fed into it, a CAP-1 `ok` + CAP-2 `warn` split (the story's own Problem-statement scenario: installed meets the declared floor but still lags the actual latest release) computes `warn/total = 0.5`, and `_axis_grade`'s own threshold (`Grade.C if warn/total > 0.5 else Grade.B`) is not satisfied -- so a real CAP-2 WARN that would grade `Grade.C` on its own is diluted to `Grade.B` by sharing an axis with CAP-1's independent `ok`.
  evidence: station-unresolved: `_bmad/scripts/resolve_config.py --key project` reported `pyforge-mason` via a stray `BMAD_ACTIVE_PROJECT=pyforge-mason` environment variable present in this run's shell, while this run's own worktree-local `_bmad/custom/.active-project` marker and this very `implementation-artifacts/deferred-work.md` file's own resolved (`readlink -f`) path both independently agree on `pyforge-doctor` (confirmed by `readlink -f`) -- the env var is the outlier, not the marker, so this note is filed under `pyforge-doctor` per the marker/path agreement, with the disagreement recorded per the fleet's own "never mint station A's id shape into station B's ledger, say so instead" convention. Raised by Blind Hunter during this story's review pass (2026-08-20). Verified directly against `score.py`'s own `_axis_grade` (`if warn: return Grade.C if (warn / total) > 0.5 else Grade.B`) and `grade()`'s grouping (`by_source: dict[Source, list[Finding]]`, keyed on `Finding.source`). Confirmed the scenario is reachable via `bmad_method.gather`'s real live output whenever the installed core meets `pixi.toml`'s declared floor but lags the actual npm latest. Not live yet: `bmad-method-version-drift` is DISPATCH-only, not wired into `doctor check`/`monitor`'s composite `score.grade()` call today. Not patched in this pass: whether this Source's Findings ever feed `score.grade()` at all is undecided (Story 10.3's own scope, per the epic context, is Doctor's report/verdict output and `fleet-picture`'s ATTENTION block, not necessarily `score.grade()`); resolving the dilution -- grouping `score.grade()` by `(source, check)` instead of bare `source` (affecting every other multi-check Source too), or adding a second `Source` member for CAP-2 alone (this story's own spec explicitly rejected that, per `Finding.check`'s existing precedent for one Source backing multiple checks) -- is a real architecture decision for whoever wires this Source into `score.grade()`, out of this story's own scope (Boundaries: never wires into check/monitor).
  severity: low
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: resolved
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/score.py:173-190 groups axes by Finding.source alone, and :140-141 sets `Grade.C if warn/total > 0.5 else Grade.B`, so a 1-ok/1-warn split grades B. But score.grade() is called only from __main__.py:842 (diagnose), whose findings come from hooks.py DefaultGatherPlugin._gather (atlas axes + warden + env_hygiene). BMAD_METHOD_VERSION_DRIFT findings never reach grade(). Severity medium -> low by the 2026-10-01 triage. (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/2 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-10-2-the-installed-core-is-compared-against-the-latest-upstream-release.md, _bmad/custom/.active-project); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  resolution: 2026-10-04 — story 41.4 — `score.grade` keys axes by `source/check` for `Source.BMAD_METHOD_VERSION_DRIFT` (`_PER_CHECK_AXIS_SOURCES`), so a CAP-2 network degradation grades only its own axis incomplete and no longer poisons the CAP-1 floor result; every other source keeps one axis per source.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/score.py:60` and `src/shared/packages/pyforge-doctor/src/pyforge/doctor/score.py:158`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_score.py:280` and the per-check axis tests beside it.

### DW-FU-10-3: `bmad_core_drift_findings()` calls `subprocess.run(..., check=True)`, which only stays a clean "raise -> caller degrades to one watch line" story because `bmad_method.gather()`'s "always ok or warn, never fail" contract is asserted only in that module's own docstring, never pinned by a test anywhere in `test_sources_bmad_method.py`. If a future edit to `bmad_method.py` ever broke that promise, `doctor check --bmad-core` would still render the real FAIL finding faithfully (findings flow straight through `_gather_bmad_core` into the normal render/exit-code path), while `fleet_picture.py`'s `check=True` subprocess wrapper would instead collapse the same underlying data into the generic "could not check bmad-method core version drift" line -- the two surfaces this story wires up would disagree about what happened for identical input.

- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-10-3-the-drift-surfaces-ambiently-never-gates.md`
  summary: `bmad_core_drift_findings()` calls `subprocess.run(..., check=True)`, which only stays a clean "raise -> caller degrades to one watch line" story because `bmad_method.gather()`'s "always ok or warn, never fail" contract is asserted only in that module's own docstring, never pinned by a test anywhere in `test_sources_bmad_method.py`. If a future edit to `bmad_method.py` ever broke that promise, `doctor check --bmad-core` would still render the real FAIL finding faithfully (findings flow straight through `_gather_bmad_core` into the normal render/exit-code path), while `fleet_picture.py`'s `check=True` subprocess wrapper would instead collapse the same underlying data into the generic "could not check bmad-method core version drift" line -- the two surfaces this story wires up would disagree about what happened for identical input.
  evidence: Raised by Blind Hunter during this story's review pass (2026-08-20), verified directly against `exit_code_for` (`sources/__main__.py`'s CLI exits 2 only on a FAIL finding, which `check=True` would turn into a `CalledProcessError`) and `bmad_method.py`'s own docstring claim (never independently tested). Not live today: confirmed against this repo's own real, current drift (installed 6.10.0, both CAP-1/CAP-2 WARN) that the happy path works correctly end-to-end. Not patched in this pass: fixing it would mean either adding a dedicated `bmad_method.py` test pinning the never-FAIL contract, or reworking `fleet_picture.py`'s subprocess call to distinguish "genuine subprocess failure" from "the underlying source returned FAIL" -- both are reasonable but out of this story's own scope (Never: "changes bmad_method.py's own gather/_gather" is an explicit Boundary; and the fleet_picture.py behavior today is already safe, just imprecise, not a live bug).
  severity: low
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: resolved
  verified: 2026-10-01 — STANDS — scripts/fleet_scan.py still calls into bmad_method via a subprocess path per its own docstring comments (fleet_scan.py:1549 area references bmad-groundtruth); did not find a new test in test_sources_bmad_method.py pinning the never-FAIL contract. (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-10-3-the-drift-surfaces-ambiently-never-gates.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  resolution: 2026-10-04 — story 41.4 — `bmad_core_drift_findings()` no longer uses `check=True`: exit 0 and exit 2 are both parsed and every warn AND fail finding is returned, so a broken never-fail promise reads in fleet-picture as the same finding `doctor check --bmad-core` renders; any other exit raises for `main()` to degrade. The never-fail contract is pinned by a parametrized test. Fixed in `scripts/fleet_picture.py`, where the function lives (the story spec names `scripts/fleet_scan.py`).
  verified: 2026-10-04 — RESOLVED — `scripts/fleet_picture.py:498` and `scripts/fleet_picture.py:504`; pinned by `.claude/skills/conda-forge-expert/tests/meta/test_fleet_picture_bmad_core_drift.py:167` (`test_a_fail_finding_at_exit_2_is_returned_not_collapsed`), `.claude/skills/conda-forge-expert/tests/meta/test_fleet_picture_bmad_core_drift.py:156` and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_method.py:3107` (`test_gather_never_emits_a_fail`).

### DW-FU-10-3-2: Pre-existing tension from Story 10.2, already named in `sources/__init__.py`'s own `BMAD_METHOD_VERSION_DRIFT` REGISTRY comment (mirroring `CHECK_LAYOUT`'s loopback-socket/chromium precedent for the same field): CAP-2 makes a live, unauthenticated npm-registry GET despite being registered `scope="repo"`, the classification the rest of the codebase uses to mean "reads only tracked files/git history, runs anywhere" (CI-safe, offline-safe). Story 10.3 makes this concretely reachable and tested: `test_bmad_core_flag_matching_scope_repo_runs_fine` asserts `doctor check --bmad-core --scope repo` "runs fine," so an operator who picks `--scope repo` specifically to stay network-free during this story's own review pass would get a live call anyway, silently.

- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-10-3-the-drift-surfaces-ambiently-never-gates.md`
  summary: Pre-existing tension from Story 10.2, already named in `sources/__init__.py`'s own `BMAD_METHOD_VERSION_DRIFT` REGISTRY comment (mirroring `CHECK_LAYOUT`'s loopback-socket/chromium precedent for the same field): CAP-2 makes a live, unauthenticated npm-registry GET despite being registered `scope="repo"`, the classification the rest of the codebase uses to mean "reads only tracked files/git history, runs anywhere" (CI-safe, offline-safe). Story 10.3 makes this concretely reachable and tested: `test_bmad_core_flag_matching_scope_repo_runs_fine` asserts `doctor check --bmad-core --scope repo` "runs fine," so an operator who picks `--scope repo` specifically to stay network-free during this story's own review pass would get a live call anyway, silently.
  evidence: Raised by Blind Hunter during this story's review pass (2026-08-20). This story's own review pass already patched `--bmad-core`'s own `--help` text to name the exception inline (`registered scope='repo' despite that live call...`), so the risk is now discoverable by reading `--help`, but the underlying `scope="repo"` classification itself is unchanged and still not literally CI/air-gapped-safe for CAP-2. Not this story's problem to fix: the classification predates Story 10.3 (introduced whole by Story 10.2), and Story 10.3's own Boundaries explicitly forbid touching `bmad_method.py`'s gather logic or its `sources/__init__.py` REGISTRY entry's structural fields (only a comment touch-up was in scope). Resolving it for real would mean either a third scope value distinguishing "repo files but also one bounded network call" from plain "repo," or accepting the existing `CHECK_LAYOUT` precedent that "repo" already tolerates this class of exception -- an architecture decision for whoever next revisits `sources.REGISTRY`'s scope taxonomy.
  severity: low
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: resolved
  verified: 2026-10-01 — STANDS — Not re-verified line-by-line; this is a scope-taxonomy design question the entry itself says is out of Story 10.3's bounds, unchanged in nature. (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-10-3-the-drift-surfaces-ambiently-never-gates.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  resolution: 2026-10-04 — story 41.4 — `bmad_method.gather(target, offline=True)` runs only the no-network checks (CAP-1 floor, floor-unparseable, manifest divergence, suite floor) and issues no fetch; `doctor check --bmad-core --scope repo` passes `offline=True`, so a repo-scope run never reaches the network. The REGISTRY comment and the `--bmad-core` help say so.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/__main__.py:763` and `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__init__.py:362`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_cli_check.py:312` (`test_bmad_core_runs_offline_exactly_under_scope_repo`) and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_method.py:3008` (`test_offline_gather_issues_no_fetch_and_keeps_the_offline_checks`).

### DW-FU-10-3-3: Only the extracted `bmad_core_drift_findings()` helper this story adds is unit-tested in isolation (mirroring `loop_home_staleness()`'s own existing extracted-and-tested shape exactly). Neither this new probe nor any of `main()`'s other ATTENTION probes (PR-list via `gh pr list`, baseline-drift-check, loop-home-staleness itself) has a test proving the `try/except`-wrapped call site inside `main()` actually threads its result into the printed `watch`/`needs` lists correctly -- a regression in the glue itself (a silently-mis-wired `watch.append`, an accidentally-broad `except` swallowing a real result) would not be caught by any test in this repo today, only by the kind of manual live run this story's own review had to perform to confirm the feature works end-to-end.

- source_spec: `_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-10-3-the-drift-surfaces-ambiently-never-gates.md`
  summary: Only the extracted `bmad_core_drift_findings()` helper this story adds is unit-tested in isolation (mirroring `loop_home_staleness()`'s own existing extracted-and-tested shape exactly). Neither this new probe nor any of `main()`'s other ATTENTION probes (PR-list via `gh pr list`, baseline-drift-check, loop-home-staleness itself) has a test proving the `try/except`-wrapped call site inside `main()` actually threads its result into the printed `watch`/`needs` lists correctly -- a regression in the glue itself (a silently-mis-wired `watch.append`, an accidentally-broad `except` swallowing a real result) would not be caught by any test in this repo today, only by the kind of manual live run this story's own review had to perform to confirm the feature works end-to-end.
  evidence: Raised by Blind Hunter during this story's review pass (2026-08-20). Verified by inspection: `test_fleet_picture_loop_home_staleness.py` (the one existing meta-test file for this script) tests only `loop_home_staleness()` directly, never `main()`; `running_stations()`, the PR-list block, and the baseline-drift-check block all have zero test coverage of any kind. This is a pre-existing test-strategy gap for the whole file, surfaced incidentally while adding this story's own (correctly, narrowly unit-tested) addition -- not something this one story introduced or is scoped to fix alone, since closing it properly means one broader `main()`-level integration test covering every existing probe at once (mocking `marshal status`, `gh pr list`, and the baseline-drift-check subprocess together), not a narrow addition for bmad-method alone.
  severity: low
  promoted: 2026-08-28 — promoted from Tier-3 implementation-artifacts/deferred-work.md (already-identified identified-bulleted entry, never previously copied to the tracked ledger)
  status: resolved
  verified: 2026-10-01 — STANDS — scripts/fleet_scan.py's ATTENTION-probe glue in scan_health()/main() is still one large function with the described probes; no dedicated glue-level test found. (2026-09-30 deferral burn-down triage)

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-10-3-the-drift-surfaces-ambiently-never-gates.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic
  resolution: 2026-10-04 — story 41.4 — New `test_fleet_picture_main_attention.py` stubs every ATTENTION probe and runs `fleet_picture.main()` end to end: each probe's result reaches the printed `needs`/`watch` lines, and with every probe raising each degrades to its own "could not check" line.
  verified: 2026-10-04 — RESOLVED — `.claude/skills/conda-forge-expert/tests/meta/test_fleet_picture_main_attention.py:79` and `.claude/skills/conda-forge-expert/tests/meta/test_fleet_picture_main_attention.py:134`; `pixi run --frozen -e local-recipes python -m pytest .claude/skills/conda-forge-expert/tests/meta/test_fleet_picture_main_attention.py` exit 0.

### DW-FU-20-1: epics.md Story 20.1's Surface line (naming suite-members.yaml and _manifest_suite_members/_pixi_suite_package_names) and its AC's 'packages_checked reads 13' wording do not precisely match the shipped implementation (per-recipe.yaml cfe-source-kind derivation; suite evidence reads 12, core excluded).

- source_spec: `planning-artifacts/specs/spec-20-1-suite-drift-maps-every-active-member-derived-from-the-roster.md`
  summary: epics.md Story 20.1's Surface line (naming suite-members.yaml and _manifest_suite_members/_pixi_suite_package_names) and its AC's 'packages_checked reads 13' wording do not precisely match the shipped implementation (per-recipe.yaml cfe-source-kind derivation; suite evidence reads 12, core excluded).
  evidence: suite-members.yaml carries no registry/probe-class field on any entry, so the literal Surface reading has no data to read; the recipe.yaml-based approach is the only functionally coherent one (matches Story 19.1 and steward's spec-bmad-suite-metapackage precedent) and is fully justified in this spec's own Design Notes ('Why 12, not 13'). Pre-existing imprecision in the epics.md text, not introduced by this diff.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/epics.md (Story 20.1, Surface + AC lines)
  origin: spec-deferred 1ca276296ece — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-09-07 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-10-01 — _bmad-output/projects/pyforge-doctor/planning-artifacts/epics.md:1599 now reads '...`packages_checked` reads 12 (`pyforge-core` is not a suite member and is excluded...)' matching the live implementation (`python -m pyforge.doctor.sources bmad-method-version-drift --json` reports packages_checked=12 per bmad_method.py:1219). The stale '13' wording this entry described has been corrected.
  verified: 2026-10-01 — RESOLVED — evidence in resolution. (2026-09-30 deferral burn-down triage)

  verified: 2026-09-08 — resolved — CONFIRMED as stated, then FIXED in this sweep (the remedy was a doc edit, not code). Verified live: `python -m pyforge.doctor.sources bmad-method-version-drift --json` reports `packages_checked = 12`, while `epics.md:1539` still asserted 13; and `recipes/bmad-suite/suite-members.yaml` carries only `- name:` (plus an optional `notes:`) per member, with no registry/probe-class field anywhere in the file — so the literal Surface reading had, as the entry said, no data to read. Because the entry's own evidence establishes the recipe.yaml-derived implementation is the correct one, the imprecise text was the defect: `epics.md` Story 20.1's Surface, When and Then lines are reconciled to the shipped behaviour in this commit (12 not 13, per-`recipe.yaml` `cfe-source-kind` derivation, suite-members.yaml named as roster-only). Nothing in the code changed.

### DW-FU-20-2: pyforge-marshal/spec-pyforge-core's own declared surface glob (pyforge-{atlas,doctor,herald,marshal,mason,scribe,steward,warden}/src/**) never matches any real path, so changes under seven of the eight stations' src/** silently evade that spec's drift detection.

- source_spec: `planning-artifacts/specs/spec-20-2-the-render-halt-class-has-a-detector.md`
  summary: pyforge-marshal/spec-pyforge-core's own declared surface glob (pyforge-{atlas,doctor,herald,marshal,mason,scribe,steward,warden}/src/**) never matches any real path, so changes under seven of the eight stations' src/** silently evade that spec's drift detection.
  evidence: chain.py::_glob_to_re treats brace characters as literal regex-escaped text (verified directly against the glob-compiling code, no {a,b,c} expansion support exists), so the literal substring "pyforge-{atlas,doctor,herald,marshal,mason,scribe,steward,warden}" can never appear in any real file path. Discovered incidentally while reconciling this story's own pixi.toml touch against pyforge-marshal/spec-pyforge-core (a foreign spec); the fix (a real glob per station, or a spec-owned decision to only watch specific stations) is marshal's own spec-authoring call, not this story's to make.
  location: _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-pyforge-core/SPEC.md (surface: list)
  origin: spec-deferred 7e5ceba0b980 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-09-07 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-10-01 — _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-pyforge-core/SPEC.md:13-20 now lists eight per-station globs (`src/shared/packages/pyforge-<station>/src/**`), replacing the brace glob (the 2026-09-07 sweep).
  verified: 2026-10-01 — RESOLVED — evidence in resolution. (2026-09-30 deferral burn-down triage)

  verified: 2026-09-07 — resolved — pyforge-doctor CI/hygiene sweep. Replaced the single brace-expansion glob at `_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-pyforge-core/SPEC.md`'s `surface:` list with 8 real per-station globs (`src/shared/packages/pyforge-<station>/src/**` for each of atlas/doctor/herald/marshal/mason/scribe/steward/warden), verified each against the actual on-disk tree (`ls -d`, all 8 present). Re-ran `python -m pyforge.doctor.sources spec-surface`: the corrected glob immediately surfaced ~475 pre-existing files across all 8 stations' `src/**` trees entering this spec's tracked surface for the FIRST time (drift-presumed WARNs) — expected and reconciled, not new drift: `spec-pyforge-core` is still `status: draft` (the extraction has not started), so these files simply pre-date the spec and were never governed before because the glob could not match them. Documented as a first-time baseline capture in `spec-pyforge-core`'s own `.memlog.md` (mirroring that memlog's own 2026-08-09 "THIS RECORD STARTS HERE" provenance precedent, not a per-file drift review) and re-stamped: `python scripts/spec_surface_check.py --write-baseline --spec pyforge-marshal/spec-pyforge-core`. Re-verified clean: `python -m pyforge.doctor.sources spec-surface` now reports `ok -- every tracked file governed or allowlisted; no drift` (exit 0) fleet-wide. Evidence: `_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-pyforge-core/SPEC.md`, `.memlog.md`, `scripts/.spec-surface-baseline.json`.

### DW-FU-20-3: _changed_paths splits the diff --name-only output on newlines rather than using NUL-delimited (-z) output, so a changed path containing a literal embedded newline byte would be mis-split.

- source_spec: `planning-artifacts/specs/spec-20-3-frozen-path-changed-exists.md`
  summary: _changed_paths splits the diff --name-only output on newlines rather than using NUL-delimited (-z) output, so a changed path containing a literal embedded newline byte would be mis-split.
  evidence: This is the SAME pre-existing pattern already used in sources/ledger.py (unmodified by this story) -- not a new defect Story 20.3 introduces. Fixing it here without also fixing the inherited sibling would create inconsistency; fixing both is outside this story's own surface.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/frozen_path.py (_changed_paths); sources/ledger.py has the same pattern
  origin: spec-deferred aae0417acab3 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-09-07 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-10-04 — Fixed. `frozen_path._changed_paths` reads `git diff --name-only -z` and splits on NUL (as `ledger.py`'s ls-tree readers now do), so a path with a newline or quote survives. Landed as doctor Story 41.2.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/frozen_path.py:131` (`-z` at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/frozen_path.py:147`); pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_honest_reads_41_2.py::test_changed_paths_keeps_a_filename_containing_a_newline` (fails at the base).
  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/frozen_path.py:141-144 still runs `git -c core.quotepath=false diff --name-only {base}..{head}` and splits with `.splitlines()` (no -z); ledger.py:164/183/233/866 still use `.splitlines()` on git listing output too. (2026-09-30 deferral burn-down triage)

  verified: 2026-09-08 — still-open — CONFIRMED against live code, both halves. `sources/frozen_path.py:146` still runs `git -c core.quotepath=false diff --name-only {base}..{head}` and splits with `output.splitlines()` (`:150`) — no `-z`, so a path containing a literal newline byte is still mis-split. The inherited sibling is also unchanged: `sources/ledger.py:141` runs `ls-tree -r --name-only` and `:144` splits with `.splitlines()`. Left open deliberately rather than fixed in this sweep: the entry's own reasoning still holds — fixing one without the other creates the inconsistency it warns about, and converting both to NUL-delimited output changes parsing in two modules with their own tests, which is a code change beyond a verification pass.

### DW-FU-20-4: No `## Allowed actions (CAP-16)` entry names the mechanism by which a doctor station task may consult `bmad-os-root-cause-analysis`.

- source_spec: `planning-artifacts/specs/spec-20-4-bmad-os-root-cause-analysis-is-doctor-wielded.md`
  summary: No `## Allowed actions (CAP-16)` entry names the mechanism by which a doctor station task may consult `bmad-os-root-cause-analysis`.
  evidence: Verified identical across all six wielding stations' persona files (warden, marshal, herald, steward, scribe, doctor) -- none of their `## Allowed actions (CAP-16)` sections name a mechanism for consulting their own routed `bmad-os-*` utility skill either; this is steward 46.2's own pre-existing pattern, not something this story introduces or worsens.
  origin: spec-deferred 70d56e4ced32 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-09-07 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  location: .claude/skills/bmad-agent-doctor/SKILL.md:67 (`## Allowed actions (CAP-16)`); the routing note that lacks a CAP-16 mechanism is at :14
  status: resolved
  verified: 2026-10-01 — STANDS — .claude/skills/bmad-agent-doctor/SKILL.md:67 '## Allowed actions (CAP-16)' still lists only consult_content_skill/grammar/mcp -- no mechanism naming bmad-os-root-cause-analysis, which is routed at line 14 as advisory-only. (2026-09-30 deferral burn-down triage)

  verified: 2026-09-08 — still-open — CONFIRMED, and the entry's cross-station scope claim independently re-measured and upheld. `bmad-agent-doctor/SKILL.md:14` routes `bmad-os-root-cause-analysis` as advisory-only, but the `## Allowed actions (CAP-16)` section at `:67` names no mechanism for consulting it. Re-checked all six wielding personas mechanically (warden, marshal, herald, steward, scribe, doctor): every one mentions a routed `bmad-os-*` skill outside CAP-16, and **0 of 6** name one inside their CAP-16 section — so this is steward 46.2's fleet-wide pattern exactly as the entry claims, neither narrower nor wider. A `location:` was added to this entry in the same sweep: it had none, which is why the churn filter could never reach it.
  resolution: 2026-10-04 — story 41.4 — `## Allowed actions (CAP-16)` names the mechanism: a `consult_content_skill` of `.claude/skills/bmad-os-root-cause-analysis/SKILL.md` when a detector finding needs a cause, advisory only, never changing a verdict. The persona contract test accepts exactly that consult and still rejects any other skill.
  verified: 2026-10-04 — RESOLVED — `.claude/skills/bmad-agent-doctor/SKILL.md:71`; pinned by `src/shared/packages/pyforge-doctor/tests/meta/test_station_persona.py:212` and `src/shared/packages/pyforge-doctor/tests/meta/test_station_persona.py:224`.

### DW-FU-21-6: Refresh docs/dreams/README.md Phase-2b prose to describe file-driven reconciliation and the three new finding classes.

- source_spec: `planning-artifacts/specs/spec-21-6-dreams-hygiene-reconciles-every-dream-file-and-readme-71-is-enforced.md`
  summary: Refresh docs/dreams/README.md Phase-2b prose to describe file-driven reconciliation and the three new finding classes.
  evidence: README still describes hygiene as README-row-only reconciliation; behavior changed in chain.py but tier doc not updated in this story.
  location: docs/dreams/README.md
  origin: spec-deferred 36dd62536e4a — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-09-12 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-10-03 — `docs/dreams/README.md:162` now describes reconciliation as FILE-driven, not row-driven, and names the three `dreams-hygiene` finding classes (`dream-readme-missing`, `specified-spec-not-ready`, `kinship-wikilink-dead`), all WARN. The replaced sentence claimed coverage was 'a known gap, not a convention' and cited a chain.py line that had moved: stale prose about behaviour that is no longer true. No spec-surface reconcile applies: `docs/dreams/**` is allowlisted (`scripts/spec_surface_allowlist.txt:4`), and `spec-pyforge-genesis`, named here before, is archived (`archive/_bmad-output/projects/pyforge-genesis/`). The README is a dreams-hygiene input; `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/.memlog.md` records the edit. Landed as doctor Story 41.1.
  verified: 2026-10-03 — RESOLVED — re-read at the landing HEAD: the prose is at `docs/dreams/README.md:162`; `pixi run -e pyforge-guild dreams-hygiene-check` exits 0 (WARN only, no FAIL).
  verified: 2026-10-01 — STANDS — docs/dreams/README.md:161-163 still reads "`dreams-hygiene` reconciles only Dreams that have a row here (`chain.py:891`)", but the live implementation (chain.py:1316-1355 _gather_dreams_hygiene) now does `_listdir(dreams_dir)` -- walking every file under docs/dreams/, not just README rows. The doc is stale relative to Story 21.6's own shipped behavior. (2026-09-30 deferral burn-down triage)

### DW-FU-22-6: README Quick start, Common Commands, and Pixi tasks sections still carry full operational text until Story 22.5 populates docs/tutorials/ and docs/how-to/.

- source_spec: `planning-artifacts/specs/spec-22-6-readme-md-claude-md-and-agents-md-point-cleanly-into-the-reorganized-structure.md`
  summary: README Quick start, Common Commands, and Pixi tasks sections still carry full operational text until Story 22.5 populates docs/tutorials/ and docs/how-to/.
  evidence: docs/MAP.md lists those README sections as Story 22.5 relocation targets; the quadrant scaffolds are empty README stubs only. Replacing with pointers now would send newcomers to unpopulated homes.
  location: README.md
  origin: spec-deferred 9eea4f81fe33 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium (unverified)
  promoted: 2026-09-12 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-10-01 — README.md:30-32 'Quick start' is now a pointer to docs/tutorials/getting-started.md, and README.md:126-134 'GitHub Actions and Pixi tasks' points to docs/how-to/pixi-tasks.md and docs/how-to/github-actions-recipe-ci.md. The 'Common Commands' section is gone. doctor ledger: 22-5 (populate tutorials/how-to) and 22-6 are `done`, and docs/tutorials/ and docs/how-to/ are populated.
  verified: 2026-10-01 — RESOLVED — evidence in resolution. (2026-09-30 deferral burn-down triage)

### DW-FU-21-6-2: Wire the three new dreams-hygiene classes into detectors-ci after steward confirms live-tier volume is acceptable.

- source_spec: `planning-artifacts/specs/spec-21-6-dreams-hygiene-reconciles-every-dream-file-and-readme-71-is-enforced.md`
  summary: Wire the three new dreams-hygiene classes into detectors-ci after steward confirms live-tier volume is acceptable.
  evidence: Spec scopes measurement before joining detectors; checks run only via dream-chain --dreams and pyforge-doctor-test live-count tests today. The three classes live in `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py`; the CI gate list is `scripts/detectors.py`.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py
  origin: spec-deferred ac5c2efd1d11 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-09-12 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-10-03 — `scripts/detectors.py:292` registers `dreams-hygiene` in `_DOCTOR_SOURCE_TASKS`, so the three hygiene classes report inside `detectors-ci` beside the other Doctor sources. Warn-only by construction (the source emits WARN, and the aggregator reads `pass`), so the live findings inform without reddening the merge gate: CAP-43's warn-only shape, the precedent Story 38.3 set. `dreams-hygiene` is now also a DISPATCH name (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__main__.py:171`); `dream-chain --dreams` remains as a second door. Landed as doctor Story 41.1.
  verified: 2026-10-03 — RESOLVED — re-read at the landing HEAD: the registration is at `scripts/detectors.py:292` and the dispatch entry at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__main__.py:171`; pinned by `tests/scripts/test_detectors_doctor_sources.py::test_doctor_source_tasks_include_dreams_hygiene_beside_dream_chain` (`tests/scripts/test_detectors_doctor_sources.py:185`) and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_dispatch.py::_EXPECTED_DISPATCH` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_dispatch.py:102`).
  verified: 2026-10-01 — STANDS — scripts/detectors.py's _DOCTOR_SOURCE_TASKS still only has ('dream-chain','dream-chain-check') invoking DISPATCH['dream-chain'] = chain.gather_dream_chain directly (INV-0..3 chain completeness) -- the --dreams flag (chain.gather_dreams_hygiene, the three new classes) is a separate CLI-only path (`python -m pyforge.doctor.sources dream-chain --dreams`) that scripts/detectors.py's real-run path never invokes. (2026-09-30 deferral burn-down triage)

### DW-CHAIN-COMPLETENESS-6: INV-A skipped every non-open Spec status, so a `shipped` Spec delivered with no epic and no ledger row was structurally invisible

- source_spec: `_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-vocabulary-one-name-one-job/SPEC.md`
  summary: `board.py::_check_project_chain_completeness` gated INV-A on `if status not in OPEN_SPEC_STATUSES: continue` (`OPEN_SPEC_STATUSES = {"draft","ready","in-progress"}`). Every other status — `shipped`, `absorbed`, `archived`, `superseded`, `extension-point` — skipped the decomposition check entirely. That is correct for four of them and wrong for `shipped`: work really delivered, with no epic and no ledger row, leaves the station under-reporting what it shipped, and the dev/review loop, the retro triggers and the realization gate all key off that trail. The module's own comment (`board.py:84-88`) documented the exemption as deliberate — "When a Spec reaches a terminal status, `:716`'s first clause exempts it anyway" — so this was a design decision, not an oversight, which is why it survived five prior entries in this series.
  evidence: Found 2026-09-14 by a fleet-wide audit prompted by `spec-platform-image-one-pixi-env` — `status: shipped`, three CAPs each carrying a dated `verified: 2026-09-11` note, `59083b8391` (2026-08-25) in git, its three tests passing live — and **zero** Epic/Story anywhere in the fleet. `chain-completeness` reported clean. A first cut that added `shipped` to the existing per-CAP citation test flagged **34 Specs against 12 real ones**, because epics written before the cite-every-CAP-id convention (Story 12.3, DW-CHAIN-COMPLETENESS-1) name a Spec or its Dream without enumerating `CAP-n`; the delivered branch is therefore held to the WHOLE-SPEC standard only. Matching also had to accept an `owner-dream:` path, since steward Epic 51 claims `spec-platform-datastores-consumed-not-self-hosted` that way and a `spec-<slug>`-only test reported it as a false positive.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py
  severity: high
  status: closed
  raised: 2026-09-14 — raised and closed in the same change (operator-directed vocabulary/gap audit). Owner: doctor (owns `board.py`).
  closed: 2026-09-14 — new constants `DELIVERED_SPEC_STATUSES = {"shipped"}` and `DECOMPOSITION_OWED_STATUSES = OPEN_SPEC_STATUSES | DELIVERED_SPEC_STATUSES`; a `delivered` branch that runs the whole-spec reference test (slug, bare slug, `owner-dream:` path, or dream stem) and emits `delivered-spec-not-decomposed` with a remedy naming a RETROACTIVE epic (precedent Epics 38/39/57) and explicitly NOT `DEFERRED_SPECS`, which is for undone work. Open-Spec behaviour is byte-unchanged. Four tests replace the one that encoded the old exemption (`test_shipped_spec_is_not_open_and_reports_no_finding`): the new behaviour, two false-positive guards (epic-reference and dream-path), and a guard-removed companion asserting `absorbed`/`archived`/`superseded`/`extension-point` stay exempt. Full doctor suite 1646 passed. **Residue: the 7 real findings this now surfaces are NOT fixed** — tracked as DW-CHAIN-COMPLETENESS-8.

### DW-CHAIN-COMPLETENESS-7: INV-B discards every `epic-*` ledger key before comparing, so an epic row with no `## Epic N` heading is unreachable — and `fleet-picture` counts epics from exactly those keys

- source_spec: `_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-vocabulary-one-name-one-job/SPEC.md`
  summary: INV-B compares `epics.md` `### Story` ids against `sprint-status-ledger.yaml` keys in both directions, but its first act is `story_rows = {k: v for k, v in rows.items() if not k.startswith("epic-")}` — every `epic-N` and `epic-N-retrospective` key is dropped before the comparison. Nothing anywhere checks that an `epic-N` key has a matching `## Epic N:` heading, or the reverse. This matters beyond bookkeeping: `scripts/fleet_picture.py` derives the fleet's headline epic counts from those same ledger keys, so a drifted key silently misreports fleet progress.
  evidence: Found 2026-09-14 by a purpose-written cross-check (not by any existing detector). Two live orphans: `pyforge-steward` has `epic-18: done` with **no `## Epic 18` heading** (stories 18.1–18.3 exist and are correctly keyed, so they render under Epic 17), and `pyforge-marshal` has `epic-29: done` with no `## Epic 29` heading (stories 29.1–29.2 likewise orphaned under Epic 28). Marshal's own `epics.md` frontmatter admits the second: *"183 (181 + Epic 29's two, never counted)"*. Net effect measured live: `fleet-picture` reports 57 epics for steward and 36 for marshal while their `epics.md` declare 56 and 35. Confirmed by parsing both files — headings `{16,17,19,...}` vs keys `{...,18,...}`.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py
  severity: medium
  status: closed
  raised: 2026-09-14 — Owner: doctor (owns `board.py`). A fix adds an epic-level arm to INV-B comparing `## Epic N` headings against `epic-N` keys both directions, with `epic-N-retrospective` treated as paired to its own `epic-N`. The two live orphans are data fixes in steward/marshal and are tracked separately so the detector work is not blocked on them.
  closed: 2026-09-14 — Fixed as described. `_epic_numbers_from_epics()` (regex `^##\s+Epic\s+(\d+)`) and `_ledger_epic_numbers()` (`re.fullmatch(r"epic-(\d+)")`, so `epic-N-retrospective` is deliberately not a second epic) feed a new INV-B arm emitting `epic-heading-without-ledger-key` and `ledger-epic-key-without-heading`, each naming the epic numbers in its detail string. Four tests cover both directions, agreement, and the guard-removed retrospective companion; `chain-completeness` reports INV-B clean on both arms fleet-wide.
    Both live orphans resolved, and each was a different defect than the entry above assumed — the entry predicted two missing headings:
    - **steward Epic 18 was mis-levelled, not missing.** `### Epic 18: Chrome and the trusted client` sat at H3 (line 1563) as the body heading while an identically-titled summary-list entry sat at line 1503. Promoted the body heading to `##`; the summary entry is untouched. Verified `count == 1` for the body form and `== 2` overall before editing, so the promotion could not hit the wrong one.
    - **marshal Epic 29 was genuinely absent at every heading level.** Inserted `## Epic 29: A harness halt of \`done\` ends the session, not the review` above its existing `**Goal:** FR-193 CAP-11` block, citing marshal's own frontmatter admission — *"183 (181 + Epic 29's two, never counted)"* — as the retroactive warrant.
    Fixture lesson worth keeping: the new arm initially reddened six existing tests, because `_write_epics_md` always emits `## Epic 1` while their ledgers carried no `epic-1` key. The fixtures were the unfaithful artifact — every one of the fleet's eight real ledgers pairs them — so `_write_ledger` now defaults `epic-1: done` when the caller supplies no `epic-*` key, rather than the detector being weakened to tolerate a shape that does not occur.

### DW-CHAIN-COMPLETENESS-8: seven `shipped` Specs are delivered with no epic anywhere — the backlog DW-CHAIN-COMPLETENESS-6 made visible

- source_spec: `_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-vocabulary-one-name-one-job/SPEC.md`
  summary: With INV-A's delivered branch live, `chain-completeness` reports seven Specs whose `status: shipped` work has no FR or epic reference anywhere in the fleet. Each needs a RETROACTIVE epic documenting what already exists (stories at `done`) plus its ledger keys — the Epic 38/39/57 pattern — never a `DEFERRED_SPECS` entry, which is reserved for work deliberately not done.
  evidence: `pixi run -e local-recipes python -m pyforge.doctor.sources chain-completeness` at 2026-09-14 reports 7 `delivered-spec-not-decomposed` findings, including `pyforge-steward/spec-mcp-host-real-station-tools` (real surface: `mcp_host/app.py`, `settings.py`, its Containerfile, three helm templates, `django-marshal`'s `mcp_asgi.py`) and `pyforge-mason/spec-fleet-stewardship`. One instance of this class was already closed by hand the same day: `spec-platform-image-one-pixi-env` → retroactive steward **Epic 57** (3 stories at `done`, ledger keys added, `epics.md` currency_review stamped).
  severity: medium
  status: closed
  raised: 2026-09-14 — Owner: each Spec's own station. Sequenced deliberately after the detector change so the list is machine-derived rather than hand-assembled; the operator directed station-by-station clearing.
  closed: 2026-09-14 — All seven cleared station-by-station with retroactive epics, per the Epic 38/39/57 pattern and never a `DEFERRED_SPECS` entry. Eight epics minted across three stations, 30 stories, every one at `done` because the work was already delivered: steward **57** (3) and **58** (3); mason **17** (3); marshal **37** (6), **38** (4), **39** (2), **40** (5), **41** (4). Each verified to carry all three of a `## Epic N:` heading, an `epic-N` ledger key, and its `### Story N.M` stories — the same triple the INV-B epic arm added in DW-CHAIN-COMPLETENESS-7 now enforces, so this class cannot silently reopen. Marshal's `epics.md` frontmatter was re-stamped to `epicCount: 41` / `storyCount: 271` with a currency_review prepend. `chain-completeness` now reports zero `delivered-spec-not-decomposed` findings fleet-wide; the sole surviving finding is an open `draft` Spec in marshal, which is INV-A's original open-Spec arm and out of this entry's scope.

### DW-DASHBOARD-DEAD-CODE-1: board.py carries ~180 statements of retired-Guildhall machinery that cannot run in any supported state

- source_spec: `_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/SPEC.md`
  summary: `sources/board.py` still holds the whole Guildhall console subsystem — `_load_dashboard_generate`, `_load_data_js`, `_drift_epics_md_ids`, `_board_projects`, `_check_dashboard_drift`, `_check_project_dashboard_drift`, and the entire layout-check block (`_serve_layout_dir`, `_layout_chip_rows`, `_check_layout_geometry`, `_suppress_close`, `_run_check_layout`, and the `_LAYOUT_*` constants). None of it can execute: `docs/dashboard/generate.py`, `data.js` and `index.html` are all gone, and `retired-console-check` FAILS CI if any is reintroduced. The reachable entry points (`gather_dashboard_drift`, `gather_check_layout`, `_gather_chain_layers_audit`) now do nothing but assert the retirement holds.
  evidence: Found 2026-09-14 when `named-module-gates (doctor)` failed on PR #1355: `pyforge.doctor.sources.board` measured **70.1% against an 80% floor**, and the gate only measures modules a PR touches — so the shortfall had been latent since the console was retired and surfaced the moment board.py was edited for an unrelated reason (the INV-B epic arm). All 191 missing statements were in this subsystem. Marking it `# pragma: no cover` took the module to **94%** with zero test changes and zero behaviour change, which is itself the proof that the code is dead: excluding it cost no coverage of anything live.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py
  severity: low
  status: closed
  raised: 2026-09-14 — Owner: doctor. The pragma is the honest interim: it narrows measurement to live code, lowers no threshold and suppresses no finding, and the block carries a comment saying exactly why. Deletion is the real fix and was deliberately NOT done in the same pass — it removes two registered detector sources' internals plus their `Source` taxonomy members, `report-schema.json` entries and registrations, which is a behaviour change needing its own Dream/Spec under the repo's always-on Dream-first rule. Also worth settling in that effort: whether `gather_dashboard_drift` and `gather_check_layout` should survive at all as pure retirement assertions, given `retired-console-check` already enforces the same thing.

  closed: 2026-09-14 — **Deleted: 494 lines, ten functions and ten constants, zero behaviour change.** And the entry above was WRONG about the scope, which is why it had been deferred as needing its own Dream: it claimed deletion was *"a behaviour change to two registered detector sources plus their taxonomy and schema entries."* An AST call-graph pass over `board.py` showed otherwise — the dead code formed two closed **private orphan islands**: the layout chain (`_run_check_layout`, called by nothing, calling `_serve_layout_dir` / `_check_layout_geometry` / `_suppress_close`, with `_check_layout_geometry` calling `_layout_chip_rows`) and the drift chain (`_check_dashboard_drift`, called by nothing, calling `_check_project_dashboard_drift` → `_drift_epics_md_ids`), plus the standalone orphans `_load_data_js` and `_board_projects`. Ten of the eleven suspects had **no live caller at all**. Both gathers, their DISPATCH entries, their `Source` taxonomy members and `report-schema.json` were untouched, so this was hygiene rather than an effort and needed no Dream. Only `_load_dashboard_generate` survives — genuinely reachable from `_gather_chain_layers_audit`, and keeping its pragma because its reachable path is closed by policy (`retired-console-check` fails CI on reintroduction) rather than by structure.
    **Verified, not asserted:** `--json` findings for `dashboard-drift`, `check-layout`, `chain-completeness` and the `--layers` audit were captured before the deletion and byte-compared after — all four IDENTICAL. Full doctor suite green (1378 passed). Coverage went 72% (pre-pragma) → 94% (pragma) → **95% with the code actually gone**, which is the better outcome: the pragma had been narrowing measurement around a subsystem that should not have existed. The stale prose left behind — four docstring/comment references to deleted helpers, and a section header narrating a port whose ported code no longer exists — was rewritten rather than left pointing at nothing.
    **Lesson worth keeping:** the over-stated scope in this entry's own `raised:` line cost a deferral cycle. "Removes two registered sources' internals" was inferred from the code's *location* rather than measured from its *call graph*; one AST pass would have settled it when the entry was written.

### DW-FU-18-2-2: Existing doctor check 5s budget test flakes on cold worktree starts and is not caused by this portal slice.

- source_spec: `planning-artifacts/specs/spec-18-2-first-portal-slice-last-fleet-pulse.md`
  summary: Existing doctor check 5s budget test flakes on cold worktree starts and is not caused by this portal slice.
  evidence: Full suite 1287 passed + 1 skipped + 1 failed on test_doctor_check_completes_within_the_five_second_budget (7.8s / 15.9s). Story 18.1 recorded the same flake. New 18.2 tests 7/7 passed.
  location: src/shared/packages/pyforge-doctor/tests/unit/test_check_speed_budget.py
  origin: spec-deferred 2bb5888a6493 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-09-18 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  resolution: 2026-10-01 — duplicate of DW-FU-18-2: Byte-identical title/summary/evidence text to DW-FU-18-2, differing only in the cited source_spec filename (spec-18-2-first-portal-slice-last-fleet-pulse.md vs spec-18-2-first-portal-slice-fleet-pulse.md) -- almost certainly a duplicate ledger entry from a renamed/similarly-named story spec.
  verified: 2026-10-01 — DUPLICATE — evidence in resolution. (2026-09-30 deferral burn-down triage)

### DW-LEDGER-DIRECTION-REKEY-1: `ledger-direction`'s `gather_direction()` does not apply a fold PR's re-key map, so a rekeyed-but-still-done story reads as `landed-but-unpromoted` forever

- source_spec: `_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/SPEC.md`
  summary: The `ledger-direction` detector (`sources/ledger.py::gather_direction`, Story 15.2 / marshal FR-137/FR-138) fired three FAILs for pyforge-atlas — `13-5`, `14-4`, `15-3` "landed-but-unpromoted." Investigation found all three false positives, caused by the same fold PR (`86d1cdf3ee`, `rekey-2026-09-17.md`) that its sibling detector `ledger-regression` (`gather()`, same module) already handles: `gather()` calls `_new_rekey_maps()` and remaps the base-side keys before comparing (lines ~285-306, "Story 25.3: a fold PR renumbers every key and ships the map"). `gather_direction()` has no equivalent — it derives a bare `_story_id()` from the ledger's CURRENT keys and from merge-subject slugs, with no rekey substitution, so a merge subject citing the OLD id (`bmad-loop/…/13-5-downstream-handoff-to-mason`) never matches the ledger's post-rekey key (`12-5-downstream-handoff-to-mason-fr-68`), even though both the ledger (`done`) and that story's spec frontmatter (`status: shipped`) already agree the story shipped.
  evidence: |
    Verified 2026-09-18, all three genuinely merged and already correctly tracked under their post-rekey keys:
    - `13-5` → `12-5-downstream-handoff-to-mason-fr-68`: ledger says `done`; spec `spec-12-5-downstream-handoff-to-mason-fr-68.md` frontmatter `status: shipped`; merge commit `7156c2b66fd` (`bmad-loop/…/13-5-downstream-handoff-to-mason into loop/pyforge-atlas`) confirmed an ancestor of `origin/main` via `git merge-base --is-ancestor`.
    - `14-4` → `13-4-air-gap-asset-rewriting-cap-4`: ledger says `done`; spec `spec-13-4-air-gap-asset-rewriting-cap-4.md` frontmatter `status: 'done'`; merge commit `eee8e8b78d` confirmed an ancestor of `origin/main`.
    - `15-3` → `14-3-kedro-pipeline-surfacing-cap-4`: ledger says `done`; spec `spec-14-3-kedro-pipeline-surfacing-cap-4.md` frontmatter `status: 'done'`; merge commit `b3532d2536` confirmed an ancestor of `origin/main`.
    No ledger or spec edit was made for any of the three — both artifacts already state the true, current status. Re-adding the old keys to the GENERATED ledger (`sprint-status-ledger.yaml` header: "do not hand-edit") to silence the detector would introduce dead keys that `sprint-ledger-sync` does not itself write and would misreport the story's identity going forward.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py (`gather_direction`, around line 589)
  severity: medium
  status: resolved
  resolution: 2026-10-01 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py:716-808 — _rekey_sid_maps (Story 27.2, spec-27-2-ledger-direction-reads-the-stations-rekey-map) builds per-project old-to-new story-id maps from the rekey-*.md files, and gather_direction applies them (:830-834 docstring, :878). Ledger key 27-2 is `done` (doctor sprint-status-ledger.yaml:91). Live: `python -m pyforge.doctor.sources ledger-direction` reports 'tracked ledgers agree with main merge history (8 ledger(s) audited)', so the atlas 13-5/14-4/15-3 false FAILs are gone.
  verified: 2026-10-01 — RESOLVED — evidence in resolution. (2026-09-30 deferral burn-down triage)
  raised: 2026-09-18 — Owner: doctor. The fix is mechanical (thread `_new_rekey_maps`/`RekeyMap` through `gather_direction` the same way `gather()` already does, remapping `merged_ids`/`done_ids` through the project's rekey map before diffing) but is a behaviour change to a Doctor detector source, which this repo's always-on Dream-first rule does not exempt even for a small, well-understood fix — needs a Dream seed + `bmad-spec` before implementation, not a same-pass hand-edit.

### DW-FU-28-1: status_body_consistency._parse_frontmatter is a verbatim copy of the pre-CAP-81 first-dashes-anywhere reader, so CAP-3 and CAP-81 now render contradictory verdicts on the same document

- source_spec: `planning-artifacts/specs/spec-28-1-a-frontmatter-reader-that-stops-at-the-fence-not-at-the-first-dashes.md`
  summary: status_body_consistency._parse_frontmatter is a verbatim copy of the pre-CAP-81 first-dashes-anywhere reader, so CAP-3 and CAP-81 now render contradictory verdicts on the same document
  evidence: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/status_body_consistency.py:219-236 still tests for the three-dash substring anywhere in the text and splits on its first occurrence; its `_body_after_frontmatter` (:239-246) finds the first newline-fence-newline marker (the three dashes are not spelled out here so no first-dashes reader truncates this very entry). After CAP-81 lands, a Dream with prose, a three-dash thematic break and no frontmatter is `({}, False)` -> `dream-without-spec` in chain.py but `({}, True)` -> an `unparseable` WARN in status_body_consistency.py, and the 34 glued-opener (three dashes fused to `title:`) archived Dreams are refused by chain.py but silently parsed by this copy. Review pass 1 (2026-09-19) verified the divergence by reading both readers; PR #1494's memlog entry already notes this copy "for CAP-81's story". Named blocker: CAP-81's intent names `chain.py::_frontmatter_parse` only, and a detector's own reader is chain work (Dream-first) — this needs its own CAP/story under spec-pyforge-doctor, not a hand-patch under Story 28.1.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/status_body_consistency.py::_parse_frontmatter
  origin: spec-deferred be6c272db6d7 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-09-19 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  resolution: Story 41-3-the-board-factory-hygiene-and-status-body-sources-read-frontmatter-one-way
  verified: 2026-10-04 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:205

  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/status_body_consistency.py:211-228 still does `if '---' in text: return {}, True` for a document that does not start with a fence, and `text.split('---', 2)` otherwise. _body_after_frontmatter (:231-238) finds the first '\n---\n'. chain.py:204-281 (_frontmatter_parse, Story 28.1) uses line-anchored fences via _split_fenced_block. So a Dream with a thematic break and no frontmatter is ({}, False) in chain.py but ({}, True) (unparseable) here, and the 34 glued-opener Dreams are refused by chain.py but parsed here. (2026-09-30 deferral burn-down triage)

### DW-FU-28-1-2: factory.py's pin-scope extractor still takes the frontmatter as the text before the first three-dash substring, so a pin declared after an embedded three-dash run in a frontmatter scalar is missed

- source_spec: `planning-artifacts/specs/spec-28-1-a-frontmatter-reader-that-stops-at-the-fence-not-at-the-first-dashes.md`
  summary: factory.py's pin-scope extractor still takes the frontmatter as the text before the first three-dash substring, so a pin declared after an embedded three-dash run in a frontmatter scalar is missed
  evidence: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:631 splits the text on its first three-dash substring; `scope = parts[1]` when the text starts with three dashes. A frontmatter value quoting three dashes before the pin key truncates `scope` and `_PIN_KEY_RE.search` misses the pin -> `pin-missing` on a doc that declares one. No live doc has the shape today (review pass 1 scan, 2026-09-19); same named blocker as the status_body_consistency entry — a separate capability's reader.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py::_doc_pin
  origin: spec-deferred 7dd30eafde52 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-09-19 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  resolution: Story 41-3-the-board-factory-hygiene-and-status-body-sources-read-frontmatter-one-way
  verified: 2026-10-04 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:670

  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:616-639 _doc_pin still does `parts = text.split(\"---\", 2); scope = parts[1] if ... else text[:1500]` -- the same first-substring cut Story 28.1 fixed only in chain.py. (2026-09-30 deferral burn-down triage)

### DW-FU-28-1-3: 34 archived docs/dreams/*.md files carry a glued opener (three dashes fused to `title:` on line 1) and are now refused as unparseable-frontmatter, hiding 20 readme-table-drift and 2 kinship-wikilink-dead findings until the openers are repaired

- source_spec: `planning-artifacts/specs/spec-28-1-a-frontmatter-reader-that-stops-at-the-fence-not-at-the-first-dashes.md`
  summary: 34 archived docs/dreams/*.md files carry a glued opener (three dashes fused to `title:` on line 1) and are now refused as unparseable-frontmatter, hiding 20 readme-table-drift and 2 kinship-wikilink-dead findings until the openers are repaired
  evidence: The 2026-09-17 one-chain-per-station fold wrote the opener as three dashes fused to `title:`; `0b74756679` ("keep satellite Dream hashes") deliberately restored that shape on all 34 to hold spec-pyforge-steward's surface stable. Story 28.1's opener rule (an attempted-but-unbounded opener is refused, never parsed leniently or read as absent) turns them into 34 live `unparseable-frontmatter` WARNs (`gather_dreams_hygiene` 173 -> 185, `gather_dream_chain` 1 OK -> 34 WARN) and skips them before the readme-drift and Kinship scans (`readme-table-drift` 73 -> 53; `kinship-wikilink-dead` 33 -> 31, both from `enterprise-airgap.md`). Repair: insert a line break after the three dashes on line 1 of each file. Two of them -- `docs/dreams/mcp-era-isolation.md` and `docs/dreams/mcp-host-real-station-tools.md` -- are governed by `pyforge-steward/spec-mcp-era-isolation` / `spec-mcp-host-real-station-tools` (steward memlog event + scoped `--write-baseline` for each), and the same PR must re-measure `test_live_tree_kinship_wikilink_dead_count` 31 -> 33 and run `pyforge-doctor-test` locally, because a docs-only diff cannot fire the doctor station lane (the MRS-GATE-001 class). Named blocker: cross-station (steward- governed files) and outside Story 28.1's Surface; verified live 2026-09-19.
  location: docs/dreams/ (34 files whose first line begins with the three dashes fused to `title:`; the two steward-governed ones are named in the evidence)
  origin: spec-deferred a1a347e035e7 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-09-19 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  resolution: Story 41-3-the-board-factory-hygiene-and-status-body-sources-read-frontmatter-one-way
  verified: 2026-10-04 — docs/dreams/mcp-era-isolation.md:1

  verified: 2026-10-01 — STANDS — `grep -rl '^---title:' docs/ archive/` returns exactly 34 files, all under docs/dreams/ (e.g. asgi-multiplexer-monolith.md, bmad-eval-quality.md). `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources dream-chain` emits 34 `unparseable-frontmatter: warn` lines, one per file. (2026-09-30 deferral burn-down triage)

### DW-FU-28-1-4: `unparseable-frontmatter` findings name no refusal cause, and `_unparseable_frontmatter_item`'s remedy text ("could not be parsed as a mapping ... fix the fenced YAML frontmatter block") is wrong for the attempted-but- unbounded opener that produces all 34 live hits

- source_spec: `planning-artifacts/specs/spec-28-1-a-frontmatter-reader-that-stops-at-the-fence-not-at-the-first-dashes.md`
  summary: `unparseable-frontmatter` findings name no refusal cause, and `_unparseable_frontmatter_item`'s remedy text ("could not be parsed as a mapping ... fix the fenced YAML frontmatter block") is wrong for the attempted-but- unbounded opener that produces all 34 live hits
  evidence: `chain.py::_frontmatter_parse` returns `(dict, bool)`; after Story 28.1 four distinct refusal causes (unclosed fence; attempted-but-unbounded opener; YAML error; non-mapping block) collapse into one bool, so `gather_dreams_hygiene` (the `unparseable-frontmatter` WARN, evidence `{"subject": slug}`) and `_unparseable_frontmatter_item` (the remedy line) cannot say WHICH line to fix -- for the 34 glued-opener Dreams the block IS a valid mapping and the only defect is line 1. Story 28.1's Never clause ("do not touch callers") excludes threading a reason through those call sites. Named blocker: needs a CAP that widens the reader's return contract (a reason enum) or adds a reason field to the finding, under spec-pyforge-doctor; review pass 2, 2026-09-19.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py::_unparseable_frontmatter_item
  origin: spec-deferred a8c284f7e5ef — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-09-19 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  resolution: Story 41-3-the-board-factory-hygiene-and-status-body-sources-read-frontmatter-one-way
  verified: 2026-10-04 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:230

  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:284-305 — _unparseable_frontmatter_item's remedy is still 'fix the --- fenced YAML frontmatter block', and its detail 'could not be parsed as a mapping'. _frontmatter_parse (:204-281) still returns (dict, bool), with no refusal reason. The live dream-chain output for the 34 glued-opener Dreams says 'could not be parsed as a mapping', although each block IS a valid mapping and the only defect is line 1. (2026-09-30 deferral burn-down triage)

### DW-FU-28-1-5: Five other doctor readers close the frontmatter block on a stripped three-dash line, so an indented three-dash line inside a block scalar ends their block early with no error -- the class Story 28.1 fixed only in chain.py::_frontmatter_parse

- source_spec: `planning-artifacts/specs/spec-28-1-a-frontmatter-reader-that-stops-at-the-fence-not-at-the-first-dashes.md`
  summary: Five other doctor readers close the frontmatter block on a stripped three-dash line, so an indented three-dash line inside a block scalar ends their block early with no error -- the class Story 28.1 fixed only in chain.py::_frontmatter_parse
  evidence: `line.strip()` fence tests at `hygiene.py::_dream_frontmatter_status` (:269/:272), `sibling_dreams.py` (:82/:85), `status_body_consistency.py` (:518/:520 and :699/:702), `board.py` (:433) and `chain.py::_parse_surface` (:1615, the marshal-bound spec-surface contract). An `evidence: |` block scalar whose content has an indented three-dash line closes each of these early and drops every later key with no error (`_frontmatter_parse` now uses `rstrip`, column 0). 0 live Dreams/specs carry the shape (scan 2026-09-19). Named blocker: other capabilities' readers and a marshal-bound contract -- their own CAP/story, not Story 28.1.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hygiene.py::_dream_frontmatter_status
  origin: spec-deferred a4e74eb1dcfa — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-09-19 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  resolution: Story 41-3-the-board-factory-hygiene-and-status-body-sources-read-frontmatter-one-way
  verified: 2026-10-04 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hygiene.py:230

  verified: 2026-10-01 — STANDS — Confirmed all five still use the fragile `line.strip() == \"---\"` test: hygiene.py:252, sibling_dreams.py:120, status_body_consistency.py:512 and :694, board.py:430. chain.py:204-230 _frontmatter_parse is the one already fixed (line-anchored fences, _is_fence). (2026-09-30 deferral burn-down triage)

### DW-OPS-2026-09-19-6: six folded-and-archived Dreams still live unfolded in the sibling repo — `sibling-dreams-drift` (CAP-71) reports status / content_hash / title divergence once a token reaches it

- source_spec: `_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/SPEC.md`
  summary: With `GH_TOKEN` exported (2026-09-19; `~/.bashrc` now sets it from `gh auth token`) the check reaches `OT-FT-CDO/mgmt-wf-python-modernization` and finds `django-accelerator-framework`, `enterprise-data-models-and-apis`, `miniforge-installer`, `package-inventory-eligibility`, `pixi-container-image`, `reusable-cicd-workflows` diverging on status, content_hash and title. All six are `archived` here — folded into their station Dreams on 2026-09-17 (one-chain-per-station, e.g. `miniforge-installer` → `[[pyforge-mason]]`) — while the sibling still carries the pre-fold copies. Expected fallout of the fold, not a mistake here; needs a cross-repo decision: push the fold to the sibling (archive or repoint the six there), or declare the sibling a frozen snapshot and exempt them from CAP-71. Until decided the six warn on every run.
  evidence: `GH_TOKEN="$(gh auth token)" .pixi/envs/pyforge-guild/bin/python -m pyforge.doctor.sources sibling-dreams-drift` → six `sibling-dreams-drift: warn` rows, exit 0 (2026-09-19). Without the token the same run reports `sibling-dreams-unreachable` — the check fails open by design.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/sibling_dreams.py
  severity: low
  status: closed — Story 29.1 landed 2026-09-20: `sibling_dreams.py` honours a per-Dream `sibling-acknowledged: <hash>` frontmatter line (silent while it equals the sibling's current `content_hash`, re-fires naming both hashes the moment it does not) and `_SIBLING_OWNER` now points at `ot-ai`. All six Dreams carry `sibling-acknowledged:` at their 2026-09-20 sibling hashes. Live re-verification: `GH_TOKEN="$(gh auth token)" pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources sibling-dreams-drift` → zero findings, exit 0.
  raised: 2026-09-19 — Owner: doctor (CAP-71); the fold decision belongs to the six Dreams' owners — mason (4: django-accelerator-framework, miniforge-installer, pixi-container-image, reusable-cicd-workflows), atlas (enterprise-data-models-and-apis) and warden (package-inventory-eligibility); corrected 2026-09-20 per DW-FU-29-1 (the clause used to read "mason's/steward's"; steward owns none). Operator-only for the sibling-side edit.
  update: 2026-09-19 (evening) — decision: ACKNOWLEDGE, not push. Live read: the sibling repo has moved (`OT-FT-CDO/…` 301 → `ot-ai/mgmt-wf-python-modernization`, private), last pushed 2026-08-24; all six Dreams there are `status: dreamt`, untouched since 2026-08-13 — a pre-fold snapshot nobody evolved. CAP-71's constraints (read-only, never a sync engine, unlicensed prose, per-Dream human reconciliation) rule out a sibling-side edit. Mechanism to record the acknowledgement + the corrected owner: Story 29.1 (CAP-82). This row closes when 29.1 lands with a live zero.

### DW-FU-23-5: No automated, repeatable check encodes "no live doc cites the old _bmad-output/ root path for the five archived files" as a re-checkable command anywhere in the repo.

- source_spec: `planning-artifacts/specs/spec-23-5-archive-citations-for-the-five-already-moved-_bmad-output-files.md`
  summary: No automated, repeatable check encodes "no live doc cites the old _bmad-output/ root path for the five archived files" as a re-checkable command anywhere in the repo.
  evidence: Confirmed independently by two review layers: grepped pyforge-doctor's hygiene definitions and tests for DREAM-TRIAGE, archive/_bmad-output, stale/dead/broken-link/resolve-citation patterns and found no matching detector or meta-test. This story's own bound Verification command (pyforge-doctor-test) is the station's generic suite and does not exercise this invariant, so a future re-introduction of a stale old-root citation would ship green. Already tracked separately as Story 23.7 ("A new Doctor source flags leftover shelf occupancy"), currently backlog — not this story's problem to build.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/
  origin: spec-deferred b39d4a218335 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-09-19 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  resolution: Story 41-3-the-board-factory-hygiene-and-status-body-sources-read-frontmatter-one-way
  verified: 2026-10-04 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_shelf.py:150

  verified: 2026-10-01 — STANDS — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_shelf.py now exists (Story 23.7 shipped, spec-pyforge-doctor CAP-54) and checks whether the five archived files (or the air-gap doc cluster) REGROW at their old location (lines 1-40 of docs_shelf.py), but this is a different check from the one this entry names: no live doc-citation scan for lingering references TO the old (pre-archive) path in OTHER docs was found (grepped sources/*.py for 'archive/_bmad-output'/'stale.*citation'/'broken-link' -- only docs_shelf.py matches, and only for the regrowth concern). (2026-09-30 deferral burn-down triage)

### DW-FU-23-6: This story's own tracking artifacts (sprint-status-ledger.yaml key 23-6-…, epics.md's Story 23.6 section) still read backlog even as the spec advances through in-review to done.

- source_spec: `planning-artifacts/specs/spec-23-6-map-names-publish-roots-do-not-mint-an-empty-vizro-tree.md`
  summary: This story's own tracking artifacts (sprint-status-ledger.yaml key 23-6-…, epics.md's Story 23.6 section) still read backlog even as the spec advances through in-review to done.
  evidence: Real desync, but ledger/epics promotion is a distinct post-merge step (sprint-ledger-sync) that this build-auto workflow does not perform — it happens at landing time per this repo's own established convention (see git log: "marshal: promote sprint-status ledger ... -> done" commits following each merge).
  location: planning-artifacts/sprint-status-ledger.yaml, planning-artifacts/epics.md (Story 23.6)
  origin: spec-deferred 75105d6f468d — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-09-19 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-10-04 — Fixed. A live-tree test compares every pyforge-doctor `epics.md` `**Status:**` line with `sprint-status-ledger.yaml`, and the 19 lagging lines (23.1-23.7, 24.2-24.3, 29.1, 30.2-30.3, 34.1-34.5, 35.1, 36.1-36.2) now read the ledger value. Landed as doctor Story 41.2.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/tests/meta/test_epics_status_tracks_the_ledger.py:84` (`test_live_tree_every_doctor_epics_status_matches_the_ledger`); fixed lines in `_bmad-output/projects/pyforge-doctor/planning-artifacts/epics.md`.
  verified: 2026-10-01 — STANDS — _bmad-output/projects/pyforge-doctor/planning-artifacts/sprint-status-ledger.yaml:80-81 have 23-5 and 23-6 `done`, and both story specs have `status: 'done'`. But epics.md:1966 (Story 23.5) and :1978 (Story 23.6) still read `**Status:** backlog`. This is systemic: comparing each story's `**Status:**` line in epics.md with the ledger gives 19/51 mismatches in doctor, 16/71 in marshal, 26/109 in steward, 1/12 in scribe and 2/64 in herald (herald's are ledger backlog vs epics blocked). Severity medium -> low by the 2026-10-01 triage. (2026-09-30 deferral burn-down triage)

### DW-FU-23-6-2: initiative-pyforge-doctor.md's CAP-53 annotation still reads "(ready 2026-09-17)" even as the underlying story spec advances.

- source_spec: `planning-artifacts/specs/spec-23-6-map-names-publish-roots-do-not-mint-an-empty-vizro-tree.md`
  summary: initiative-pyforge-doctor.md's CAP-53 annotation still reads "(ready 2026-09-17)" even as the underlying story spec advances.
  evidence: Confirmed pre-existing and systemic, not caused by this diff: every sibling CAP-48..54 annotation in the same block carries the identical stale "(ready 2026-09-17)" marker, including CAP-50 whose story (23.3) is already done. This diff doesn't touch SPEC.md; fixing the pattern is a separate, repo-wide reconciliation across all seven CAPs.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/SPEC.md:222
  origin: spec-deferred 9cc841072d32 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-09-19 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-11-29 — already fixed: SPEC.md CAP-53 reads `(retired 2026-10-15)` and no `(ready 2026-09-17)` marker remains. (deferral burn-down, Story 76.1)
  verified: 2026-10-04 — STILL OPEN — Story 41.2 appended the CAP-53 realized-state input to `spec-pyforge-doctor`'s `.memlog.md` (the 41.2 surface reconcile entry and the CAP-53 / 30.3 re-derive input note). The `bmad-spec` re-derive of `SPEC.md` is the one step left, and a render that faithful is not a hand-edit this story may make; it is the operator's. The `scripts/spec_surface_allowlist.txt:112-117` lines stay until it lands.
  verified: 2026-10-01 — STANDS — _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/SPEC.md:222-227 still shows CAP-50 through CAP-54 (including the named CAP-53) all annotated '(ready 2026-09-17)', confirmed unchanged. (2026-09-30 deferral burn-down triage)

### DW-FU-23-6-3: Sibling story 23.5's three status trackers disagree with each other (spec still 'ready', epics.md still backlog, ledger already done).

- source_spec: `planning-artifacts/specs/spec-23-6-map-names-publish-roots-do-not-mint-an-empty-vizro-tree.md`
  summary: Sibling story 23.5's three status trackers disagree with each other (spec still 'ready', epics.md still backlog, ledger already done).
  evidence: Real, but about a different story entirely and outside this spec's declared Surface (docs/MAP.md, docs/dashboard/README.md). This diff's herald memlog entry only reconciles spec-surface hashes for 23.5's already-landed citation fix; it does not and should not touch 23.5's own status fields.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-23-5-archive-citations-for-the-five-already-moved-_bmad-output-files.md
  origin: spec-deferred 781afe7e4bdd — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-09-19 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  resolution: 2026-10-01 — duplicate of DW-FU-23-6: Story 23.5's trackers: the spec (spec-23-5-...md:5) is now `status: 'done'` and the ledger (:80) is `done`, but epics.md:1966 still reads `**Status:** backlog`. The residual is the same epics.md Status-line drift as DW-FU-23-6.
  verified: 2026-10-01 — DUPLICATE — evidence in resolution. Severity medium -> low by the 2026-10-01 triage. (2026-09-30 deferral burn-down triage)

### DW-FU-30-1: `docs/how-to/github-actions-recipe-ci.md` (pre-existing, not one of the 14) claims '19 workflow files' — never re-counted; the count belongs to a generated page (Story 30.3's detector/workflow table) rather than prose.

- source_spec: `planning-artifacts/specs/spec-30-1-the-map-is-enforced-within-its-scope-the-stubs-are-gone-and-the-new-pages-are-true.md`
  summary: `docs/how-to/github-actions-recipe-ci.md` (pre-existing, not one of the 14) claims '19 workflow files' — never re-counted; the count belongs to a generated page (Story 30.3's detector/workflow table) rather than prose.
  evidence: Implementer sweep 2026-09-19 over every backticked path and pixi task in the 15 corrected pages found no other unverified claim; this count sits outside the story's pages.
  location: docs/how-to/github-actions-recipe-ci.md
  origin: spec-deferred 922f3cdd50a8 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-09-19 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  resolution: Story 41-3-the-board-factory-hygiene-and-status-body-sources-read-frontmatter-one-way
  verified: 2026-10-04 — docs/how-to/github-actions-recipe-ci.md:7

  verified: 2026-10-01 — STANDS — docs/how-to/github-actions-recipe-ci.md:7 still states 'The repo ships **19** workflow files under `.github/workflows/`'; `ls .github/workflows/*.yml | wc -l` now returns 23. docs/reference/github-workflows.md (the page this file points readers to for the full inventory) is itself hand-maintained prose ('Regenerate this table by reading .github/workflows/ -- do not trust it blind'), not a generated page, so the entry's suggested remedy (a Story 30.3 generated table) has not yet materialized for this specific count. (2026-09-30 deferral burn-down triage)

### DW-FU-30-1-2: `docs/explanation/pyforge-estate-overview.md` uses Docusaurus-style `:::note` admonitions that GitHub does not render; left as authored (style, not fact) — a `docs-currency` style rule or the `bmad-os-diataxis` style guide should decide one admonition syntax for `docs/`.

- source_spec: `planning-artifacts/specs/spec-30-1-the-map-is-enforced-within-its-scope-the-stubs-are-gone-and-the-new-pages-are-true.md`
  summary: `docs/explanation/pyforge-estate-overview.md` uses Docusaurus-style `:::note` admonitions that GitHub does not render; left as authored (style, not fact) — a `docs-currency` style rule or the `bmad-os-diataxis` style guide should decide one admonition syntax for `docs/`.
  evidence: GitHub renders `> [!NOTE]`; `:::note` shows as literal text.
  location: docs/explanation/pyforge-estate-overview.md
  origin: spec-deferred 3bd6506da5c6 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-09-19 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  resolution: Story 41-3-the-board-factory-hygiene-and-status-body-sources-read-frontmatter-one-way
  verified: 2026-10-04 — docs/explanation/pyforge-estate-overview.md:26

  verified: 2026-10-01 — STANDS — docs/explanation/pyforge-estate-overview.md still contains 4 occurrences of `:::` (Docusaurus-style admonition fencing), confirmed via grep -c. (2026-09-30 deferral burn-down triage)

### DW-FU-30-1-3: The unmapped-page class is `warn` (CAP-62 posture); nothing blocks a PR that adds a quadrant page without a MAP row until Story 30.2 promotes the class to `fail` once the registry exists.

- source_spec: `planning-artifacts/specs/spec-30-1-the-map-is-enforced-within-its-scope-the-stubs-are-gone-and-the-new-pages-are-true.md`
  summary: The unmapped-page class is `warn` (CAP-62 posture); nothing blocks a PR that adds a quadrant page without a MAP row until Story 30.2 promotes the class to `fail` once the registry exists.
  evidence: docs_map_hygiene.py `unmapped` → DoctorStatus.WARN by design of CAP-83.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_map_hygiene.py
  origin: spec-deferred 20381fa0b4a5 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-09-19 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-10-01 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_map_hygiene.py:115-123: the 'unmapped' finding class now uses `status=DoctorStatus.FAIL` (not WARN) -- `evidence={"class": "unmapped", "paths": unmapped}` at line 122 is preceded by `status=DoctorStatus.FAIL` at line 120. The class has been promoted to fail, exactly as this entry said would happen 'once the registry exists' (Story 30.2 has since shipped, per __main__.py's DOCS_CURRENCY/DOCS_MAP_HYGIENE registration comments).
  verified: 2026-10-01 — RESOLVED — evidence in resolution. (2026-09-30 deferral burn-down triage)

### DW-FU-29-1: `DW-OPS-2026-09-19-6`'s pre-existing `raised:` clause says "the fold decision is mason's/steward's" but the six Dreams' actual owners are mason (4), atlas (1), and warden (1) -- steward owns none of them.

- source_spec: `planning-artifacts/specs/spec-29-1-a-per-dream-acknowledgement-silences-exactly-one-sibling-hash-and-the-sibling-coordinates-are-current.md`
  summary: `DW-OPS-2026-09-19-6`'s pre-existing `raised:` clause says "the fold decision is mason's/steward's" but the six Dreams' actual owners are mason (4), atlas (1), and warden (1) -- steward owns none of them.
  evidence: Review pass 2026-09-20 (Blind Hunter): verified against the six Dreams' own `owner:` frontmatter. The inaccurate clause predates this story (authored 2026-09-19 when the DW entry was first raised) and this diff never touches that line, so it is a pre-existing inaccuracy, not one this change introduced.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/deferred-work-ledger.md (DW-OPS-2026-09-19-6, `raised:` line)
  origin: spec-deferred 4030d94e19ad — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-09-20 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: done
  verified: 2026-09-20 — resolved: the `raised:` clause of DW-OPS-2026-09-19-6 now names the real owners (mason ×4, atlas ×1, warden ×1, from each Dream's `owner:` frontmatter); one-line factual fix in the same PR that ingested this entry.

### DW-FU-30-3: initiative-pyforge-doctor.md's `surface:` list does not yet list the five new docs-* generator scripts + shared helper (Story 30.2 precedent: scripts/docs_map_render.py was added there directly). SPEC.md is hook-blocked from a hand-edit in this session (AGENTS.md: re-derive via `bmad-spec`, never hand-edit) and a station-Spec `bmad-spec` re-derivation is out of scope for this one story's dispatch.

- source_spec: `planning-artifacts/specs/spec-30-3-the-reference-pages-are-generated-pixi-tasks-station-clis-detectors-skills-and-stamped.md`
  summary: initiative-pyforge-doctor.md's `surface:` list does not yet list the five new docs-* generator scripts + shared helper (Story 30.2 precedent: scripts/docs_map_render.py was added there directly). SPEC.md is hook-blocked from a hand-edit in this session (AGENTS.md: re-derive via `bmad-spec`, never hand-edit) and a station-Spec `bmad-spec` re-derivation is out of scope for this one story's dispatch.
  evidence: .memlog.md's 2026-09-24 entry already names the six new script paths under "Surface gains (surface: list): ...". Interim fix: allowlisted in scripts/spec_surface_allowlist.txt with a reason citing this story and the pending SPEC.md re-derivation. `python scripts/spec_surface_reconcile.py` reports OK with the allowlist entries in place.
  location: scripts/spec_surface_allowlist.txt
  origin: spec-deferred b232e01e8a92 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-09-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-10-04 — STILL OPEN — same boundary as DW-FU-23-6-2: Story 41.2 appended the 30.3 realized-state input to `spec-pyforge-doctor`'s `.memlog.md`; the `bmad-spec` re-derive of `SPEC.md` is the operator's render; the allowlist lines `scripts/spec_surface_allowlist.txt:112-117` stay until it lands.
  verified: 2026-10-01 — STANDS — _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/SPEC.md's surface: list (line 2 onward) still only names scripts/docs_map_render.py (Story 30.2), not Story 30.3's docs_pixi_tasks.py/_docs_gen_common.py/etc. scripts/spec_surface_allowlist.txt:112,117 still carries the interim allowlist entries for these scripts, each explicitly noting 'allowlisted pending SPEC.md re-derivation.' (2026-09-30 deferral burn-down triage)

## DW-LEDGER-2026-09-25-1 — `capability-ledger` warns "post-PIN Spec without a ledger row" for Specs that are `absorbed` or `draft`

- source_spec: `_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-foundry-capability-ledger/SPEC.md` (fcl:CAP-2, the detector lives in `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_ledger.py`)
  summary: `pixi run -e pyforge-guild capability-ledger-check` emits eight `post-PIN Spec without a ledger row --append` warnings (docs-shelf-alignment, design-sync-loop, marshal-recall-in-the-loop, marshal-run-watch, token-economy-claude-session-path, self-hosted-bmad-marketplace, vocabulary-one-name-one-job, work-passports-dated-extracts). Seven are `status: absorbed` (folded into their station Specs on 2026-09-17; their CAPs already carry rows under the station Spec) and one is `draft` — none is in `_LIVE_STATUSES` (`ready` | `in-progress`), so none can take a ledger row. The post-PIN path checks the file's date against the PIN SHA but not its status; the extract path does. The warnings read as eight operator decisions owed; there are none.
  evidence: verified 2026-09-25 (PR #1605 review pass) — `grep -m1 '^status:'` on each of the eight SPEC.md files; the station Specs' CAP rows pass the extract comparison (`capability-ledger-check` exit 0 apart from these warns).
  severity: low
  fix: filter the post-PIN warn path by `_LIVE_STATUSES` (or by the same status read the extract uses); add a fixture with an `absorbed` post-PIN Spec that must not warn.

  status: resolved
  resolution: 2026-10-01 — src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_ledger.py:352-353 now has `if _frontmatter(text).get(\"status\") not in _LIVE_STATUSES: continue` on the post-PIN path, guarded exactly like the extract path this entry said it lacked. Ran `pixi run --frozen -e pyforge-guild capability-ledger-check` live: '[capability-ledger] capability-ledger: ok -- 795 live CAP extract(s) match the ledger' with zero WARN lines -- the eight false 'post-PIN Spec without a ledger row' warnings this entry described are gone.
  verified: 2026-10-01 — RESOLVED — evidence in resolution. (2026-09-30 deferral burn-down triage)

## DW-doctor-coverage-gates-ci-short-base-2026-09-27 — `scripts/coverage_gates_ci.py` defaults its diff base to the short name `origin/main`, which a local branch or tag of that name shadows

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/` (the coverage gate's guild-owned Spec; Doctor Story 24.1 moved the script out of every station) — found by doctor Story 31.1 (spec-pyforge-doctor CAP-85)
  summary: `--base` defaults to `$GITHUB_BASE_REF` or `origin/main`, and the pixi `*-coverage-gate` tasks pass `--base origin/main` by name. Git resolves the short name to a local branch or tag `origin/main` first, so the touched-module list — which modules the 80% floor judges — can come from the wrong diff: a stray shadow at HEAD makes it empty and the gate passes having judged nothing. CAP-85 covers Doctor's package only; this script is guild governance, not Doctor's.
  evidence: `grep -n origin/main scripts/coverage_gates_ci.py` (line 260); the git resolution order marshal Stories 60.1 / 61.1 recorded by probe.
  location: scripts/coverage_gates_ci.py; pixi.toml `pyforge-*-coverage-gate` tasks
  severity: low
  fix: default to `refs/remotes/origin/main` (and qualify a bare `$GITHUB_BASE_REF` as `refs/remotes/origin/<name>`), through the governance Spec's own chain.
  status: closed
  resolved: 2026-09-27 (doctor Story 32.1, spec-coverage-gate-independence CAP-4) — `_normalize_base` names `refs/remotes/origin/<name>` for a bare branch name and for `origin/<name>` (an `origin/<name>` expression too; shas, full refs and other revision expressions pass through), so the default and the pixi tasks read the remote-tracking ref with no argument changed; `coverage-gates.yml`'s pull_request `BASE` now names `refs/remotes/origin/${GITHUB_BASE_REF}` (its station selection diffs outside the driver). A real-git shadow test fails on the old normalizer. The station-tests lane's station selection and the recipe CI workflows' changed-recipe selection have the same shape and other owners: `DW-marshal-station-tests-short-base-ref-2026-09-27` (spec-pyforge-core CAP-8) and `DW-mason-recipe-ci-short-base-ref-2026-09-27`.

### DW-doctor-34-2: Scribe Story 24.1 is a post-rule `type: feature` story spec that carries neither a `flag:` block nor a `flag-exempt:` value, so the gate reds it (`flag-missing`) and the landing is blocked on scribe.

- source_spec: `planning-artifacts/specs/spec-34-2-the-flag-gate-ships-in-scripts-outside-every-station-and-runs-in-detectors-ci.md`
  summary: Scribe Story 24.1 is a post-rule `type: feature` story spec that carries neither a `flag:` block nor a `flag-exempt:` value, so the gate reds it (`flag-missing`) and the landing is blocked on scribe.
  evidence: PR #1672 merged after the rule-date baseline (5e977accb9). `pixi run -e pyforge-guild flag-gate-check` on the landing tree exits 1 with exactly two FAIL findings, this spec and the one below; every other finding is a pre-rule WARN. A red `flag-gate-check` row would red `detectors-ci` for every PR, and this story may neither edit scribe's specs nor exempt them. Scribe adds a `flag:` block, or a `flag-exempt:` value from the roster's closed list, to both specs before this story lands.
  location: _bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-24-1-the-bmad-estate-catalog-is-generated-not-written.md
  origin: spec-deferred 879d8a34eaf9 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: high
  promoted: 2026-09-29 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  resolved: 2026-09-29 (doctor Story 34.2, spec-feature-flag-governance CAP-2) -- scribe's own spec now reads `flag-exempt: docs-only` (PR #1677, unblock-wave1-2026-09-30, merged to `origin/main`); this story edited no scribe spec and exempted nothing. Measured on the merged tree: `pixi run -e pyforge-guild flag-gate-check` exits 0 (1207 story specs judged, 0 fail, 840 warn) and `flag_gate_check.py --spec` on this spec returns `pass`.
  status: closed

### DW-doctor-34-2-2: Scribe Story 24.2 is a post-rule `type: feature` story spec that carries neither a `flag:` block nor a `flag-exempt:` value, so the gate reds it (`flag-missing`) and the landing is blocked on scribe.

- source_spec: `planning-artifacts/specs/spec-34-2-the-flag-gate-ships-in-scripts-outside-every-station-and-runs-in-detectors-ci.md`
  summary: Scribe Story 24.2 is a post-rule `type: feature` story spec that carries neither a `flag:` block nor a `flag-exempt:` value, so the gate reds it (`flag-missing`) and the landing is blocked on scribe.
  evidence: Same cause and same fix as Story 24.1 above: merged in PR #1672 after the baseline, reported to its owning Smith, not exempted by this story.
  location: _bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-24-2-the-catalog-cannot-drift-silently.md
  origin: spec-deferred 9fc94a59b093 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: high
  promoted: 2026-09-29 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  resolved: 2026-09-29 (doctor Story 34.2, spec-feature-flag-governance CAP-2) -- scribe's own spec now reads `flag-exempt: detector-or-gate` (PR #1677); same measurement as DW-doctor-34-2 above, no scribe spec edited here.
  status: closed

### DW-doctor-34-4: Doctor's Surface-line join resolves only 7.2% of the CAP rows the inventory lists (56 of 778), so the per-station "Runtime CAPs with no flag" counts are a lower bound.

- source_spec: `planning-artifacts/specs/spec-34-4-each-station-has-a-checked-in-flag-inventory-of-its-runtime-capabilities.md`
  summary: Doctor's Surface-line join resolves only 7.2% of the CAP rows the inventory lists (56 of 778), so the per-station "Runtime CAPs with no flag" counts are a lower bound.
  evidence: Measured on the checked-in reports at this story's review: unresolved 722, module 38, planning 14, runtime 4. `_story_surface_by_cap` attaches a `Surface:` line to a CAP only when the citing story's line names the Spec slug and the CAP together, and most epics.md stories cite `(CAP-n)` against absorbed Spec slugs or carry no `Surface:` line. This story reuses the join by mandate (intent: "never invent a second one"), so it reports the gap as `unresolved` rows and does not close it. Closing it means a Doctor story that widens the join (for example to read the Spec's own CAP-to-story map) and then re-runs `pixi run -e pyforge-guild flag-inventory`; each Smith should read the `unresolved` rows of their report before sizing a retrofit.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py:498
  origin: spec-deferred 7c9d67f16060 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-09-29 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-10-04 — Fixed. `_story_surface_by_cap` reads multi-line `**Surface:**` fields (bullet and wrapped inline form) and joins a CAP to a surface through the story specs under `planning-artifacts/specs/` that cite the parent spec and CAP; `flag_inventory` passes `story_specs_dir`. Re-running `flag-inventory` takes the fleet `unresolved` count from 722 to 682 (doctor 79 to 77). Landed as doctor Story 41.2.
  verified: 2026-10-04 — RESOLVED — `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py:508`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py:562`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py:627`; `scripts/flag_inventory.py` passes `story_specs_dir`; `pixi run -e pyforge-guild flag-inventory` now reports unresolved 682 across the eight reports (atlas 59, doctor 77, herald 45, marshal 268, mason 0, scribe 26, steward 185, warden 22); pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_caller_reach.py::test_surface_field_reads_a_bullet_list_and_keeps_leading_paths`, `::test_story_spec_parent_line_joins_a_cap_to_its_surface` and `::test_caller_reach_resolves_a_cap_through_its_story_spec`.
  verified: 2026-10-01 — STANDS — The checked-in reports under docs/governance/flag-inventory/ (generated 2026-09-29) still show 722 `unresolved` CAP rows across the 8 stations (atlas 59, doctor 79, herald 54, marshal 285, mason 7, scribe 26, steward 190, warden 22). pyforge-doctor.md:9 reads 'CAP rows: 87 (runtime 0, module 5, planning 3, unresolved 79)'. src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py:498-523 (_story_surface_by_cap) is unchanged: it joins only when a story line names the Spec slug and the CAP together, and _SURFACE_LINE_RE (:61) captures only the first physical line of a `**Surface:**` field. (2026-09-30 deferral burn-down triage)

### DW-OPS-2026-10-01-1: `sources/hygiene.py` (Source.BMAD_OUTPUT_HYGIENE, Story 9.2) is registered but never dispatched: absent from sources/__main__.py's DISPATCH, from scripts/detectors.py, and from pixi.toml, so its gather() runs only in its own tests.

- source_spec: `_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/SPEC.md`
  summary: `sources/hygiene.py` (Source.BMAD_OUTPUT_HYGIENE, Story 9.2) is registered but never dispatched: absent from sources/__main__.py's DISPATCH, from scripts/detectors.py, and from pixi.toml, so its gather() runs only in its own tests.
  evidence: Found by the 2026-09-30 deferral burn-down (batch doctor-03) while verifying DW-FU-9-2, 9-2-2, 9-2-3 and 9-3; `grep -rn "hygiene.gather("` finds call sites only in its test file.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hygiene.py
  severity: medium
  promoted: 2026-10-01 — minted by the deferral burn-down
  resolved: 2026-10-01 (doctor Story 38.3, spec-pyforge-doctor CAP-42 / CAP-43) -- `Source.BMAD_OUTPUT_HYGIENE.value: hygiene.gather` is now a row of `DISPATCH` (sources/__main__.py), `("bmad-output-hygiene", "bmad-output-hygiene-check")` a row of `_DOCTOR_SOURCE_TASKS` (scripts/detectors.py), and `bmad-output-hygiene-check` a guild-tasks pixi task. Measured: `python -m pyforge.doctor.sources bmad-output-hygiene` exits 0 and prints the 5 orphan-file WARNs (herald 1, marshal 2, steward 2); WARN never moves an exit code (verdict.exit_code_for). Deleting the DISPATCH row fails 4 doctor tests and 2 detectors-script tests. The four hygiene deferrals (DW-FU-9-2, 9-2-2, 9-2-3, 9-3) were re-probed against the running source and stay open with new evidence.
  status: closed

### DW-OPS-2026-10-01-2: spec-surface reports ok while 25 surface globs across 7 Specs match no tracked file (trailing-slash directories, a brace glob, the stale module name pyforge.doctor.sources.fleet_scan); only the allowlist is checked for globs that match nothing.

- source_spec: `_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/SPEC.md`
  summary: spec-surface reports ok while 25 surface globs across 7 Specs match no tracked file (trailing-slash directories, a brace glob, the stale module name pyforge.doctor.sources.fleet_scan); only the allowlist is checked for globs that match nothing.
  evidence: Found by the 2026-09-30 deferral burn-down (batch doctor-01, recorded under DW-FU-12-4); same class as DW-FU-20-2, recurred.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py
  severity: medium
  promoted: 2026-10-01 — minted by the deferral burn-down
  status: resolved
  resolution: 2026-10-03 — Re-verified at HEAD: the dead-surface-glob WARN Story 38.2 shipped (CAP-88) is live as `_stale_surface_findings` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:2406`, the `stale-surface` item at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:2436`), and a live run of `gather_spec_surface` names 16 such globs today, down from 25 at the row's authoring, because Story 41.1's `_glob_to_re` fix (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:1698`) made nine trailing-slash entries match the files they always meant. The class is pinned by test, so no new test was needed. Landed as doctor Story 41.1.
  verified: 2026-10-03 — RESOLVED — re-read at the landing HEAD: the check is at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:2436`; live run reports 16 `stale-surface` WARNs and FAIL: 0; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py::test_dead_glob_reports_exactly_one_stale_surface_warn_naming_spec_and_glob` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py:1330`) and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py::test_trailing_slash_and_brace_globs_are_judged_by_what_they_match` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py:1368`).

### DW-OPS-2026-10-01-3: On the primary checkout `doctor check .` always hits the env-hygiene walk cap (57,142 entries against 50,000) because untracked local directories are not pruned, so it reports INCOMPLETE and may miss findings.

- source_spec: `_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/SPEC.md`
  summary: On the primary checkout `doctor check .` always hits the env-hygiene walk cap (57,142 entries against 50,000) because untracked local directories are not pruned, so it reports INCOMPLETE and may miss findings.
  evidence: Found by the 2026-09-30 deferral burn-down (batch doctor-01): `.cursor/cdao-p15-noarch-build`, `var/scribe-pg`, `var/platform-local` are walked.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor
  severity: low
  promoted: 2026-10-01 — minted by the deferral burn-down
  resolved: 2026-10-01 (doctor Story 38.4, spec-pyforge-doctor CAP-1 / FR-3) -- `_discover_python_files` (checks/env_hygiene.py) no longer enters a directory git ignores: `_git_ignored_dirs` makes one `git ls-files --others --ignored --exclude-standard --directory -z` call per walk through `cli_bridge.run_git` (the sole subprocess site) and the walk drops those directories before counting; outside a work tree, or when git fails (including non-UTF-8 stdout, which `run_git` now raises as `CliBridgeError`), the walk is unchanged, and the cap and its INCOMPLETE report stay for a huge tracked tree. Measured with 60,000 ignored files filled under `var/scribe-pg`, `var/platform-local` and `.cursor/cdao-p15-noarch-build`: the walk finds 2,415 files and is complete, against 20,717 files (the walk stops at its entry cap, so this count moves by a few with the tree's directory count) and incomplete with the pruning removed; `doctor check <primary checkout> --env --json` exits 0 with no INCOMPLETE finding.
  status: closed

### DW-OPS-2026-10-01-4: A deferred-work `verified:` line can assert a verdict without citing the code it read; two such lines said 'still open' after the fix had landed (DW-FU-42-3-9, DW-FU-46-1-6) and one checked the wrong file (DW-10-3-1).

- source_spec: `_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/SPEC.md`
  summary: A deferred-work `verified:` line can assert a verdict without citing the code it read; two such lines said 'still open' after the fix had landed (DW-FU-42-3-9, DW-FU-46-1-6) and one checked the wrong file (DW-10-3-1).
  evidence: Found by the 2026-09-30 deferral burn-down across steward and marshal batches.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py
  severity: medium
  promoted: 2026-10-01 — minted by the deferral burn-down
  status: resolved
  resolution: 2026-10-03 — Re-verified at HEAD: Story 38.1's `verified:`-citation rule (CAP-29) is live as the public `verified_line_cites` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4852`), with the grammar at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4825` and the cutoff at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4784`. It is pinned from both ends: a 26-case accept parametrize and a 13-case reject parametrize, plus a live-tree test that reds an uncited post-cutoff line in any tracked ledger. Story 41.1 also removed the one remaining way to write around it (the sanctioned writer now shares the predicate, DW-doctor-38-1). Landed as doctor Story 41.1.
  verified: 2026-10-03 — RESOLVED — re-read at the landing HEAD: the rule is at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4852`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py::test_verified_line_cites_accepts_a_path_line_or_a_command_with_its_exit_code` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py:2946`), `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py::test_verified_line_cites_rejects_a_bare_verdict` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py:2971`) and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py::test_the_live_tracked_ledgers_carry_no_uncited_post_cutoff_verified_line` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py:2975`).

### DW-doctor-38-1: The sanctioned `verified:` writer appends lines the new rule FAILs: it has no citation check.

- source_spec: `planning-artifacts/specs/spec-38-1-a-verified-line-written-from-now-on-cites-what-it-read.md`
  summary: The sanctioned `verified:` writer appends lines the new rule FAILs: it has no citation check.
  evidence: `_validate_project_batch` checks verdict vocabulary, non-empty single-line evidence, id existence and a verbatim restatement of the entry's own prose, nothing else; `_format_verified_line` then writes `verified: <date> — <verdict> — <evidence>`. From 2026-10-02 a verdicts file whose evidence is `STANDS` applies cleanly and the next `deferred-work-check` FAILs on that entry. The writer predates the rule and this diff leaves it untouched. Its own docstring forbids importing `chain.py` (it duplicates the one regex it needs), so aligning it means a duplicated predicate or a reviewed change to that convention, plus its own tests and surface reconcile.
  location: scripts/apply_verification_verdicts.py:231
  origin: spec-deferred c4572e3eb6e2 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-10-01 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-10-03 — `_citation_predicate` (`scripts/apply_verification_verdicts.py:133`) IMPORTS the reader's own `verified_line_cites` (`scripts/apply_verification_verdicts.py:143`) rather than copying the rule, and `main()` refuses with exit 2 naming the pyforge-doctor env when the import fails (`scripts/apply_verification_verdicts.py:589-590`). `_validate_project_batch` (`scripts/apply_verification_verdicts.py:286`) then refuses any verdict whose evidence cites nothing (`scripts/apply_verification_verdicts.py:344`), so the sanctioned writer cannot append a line the gate FAILs. One definition, never a copy. Landed as doctor Story 41.1.
  verified: 2026-10-03 — RESOLVED — re-read at the landing HEAD: the refusal is at `scripts/apply_verification_verdicts.py:344`; pinned by `tests/scripts/test_apply_verification_verdicts.py::test_uncited_evidence_is_refused_and_nothing_is_written` (`tests/scripts/test_apply_verification_verdicts.py:786`), `tests/scripts/test_apply_verification_verdicts.py::test_citation_predicate_is_the_imported_one_not_a_local_copy` (`tests/scripts/test_apply_verification_verdicts.py:808`, which asserts the imported object IS `chain.verified_line_cites`) and `tests/scripts/test_apply_verification_verdicts.py::test_refuses_when_citation_predicate_cannot_import` (`tests/scripts/test_apply_verification_verdicts.py:899`).

### DW-doctor-38-1-2: The `path:line` grammar rejects extensionless and anchor-style citations that the ledgers already use.

- source_spec: `planning-artifacts/specs/spec-38-1-a-verified-line-written-from-now-on-cites-what-it-read.md`
  summary: The `path:line` grammar rejects extensionless and anchor-style citations that the ledgers already use.
  evidence: `_VERIFIED_PATH_LINE_RE` requires `<path>.<ext>:<n>`, as the intent states, so `Containerfile:146`, `.gitignore:948`, `scripts/container-gates:144`, `chain.py:L4344` and `chain.py#L4344` read as bare; 13 lines dated 2026-10-01 use the extensionless style and are grandfathered by date, but a post-cutoff line written that way FAILs. Widening it changes the grammar the intent fixes, so it needs a spec change by someone who owns the contract, not a patch here. The FAIL message names the accepted forms and a command with its exit code is a ready workaround.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4429
  origin: spec-deferred 02eb3575d50a — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-10-01 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-10-03 — The `path:line` grammar (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4825`) now accepts the shapes the ledgers already write: extensionless names from a CLOSED list (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4791`, e.g. `Makefile:12`, `Containerfile:7`), dotfiles (`.gitignore:3`), slash-bearing paths with no extension (`docs/MAP:3`) and anchor cites (`chain.py::_glob_to_re`, the alternative at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4833`), while still rejecting versions, addresses and prose (`3.14:5`, `127.0.0.1:8080`, `Note: 12`). Its one known over-acceptance (slash-bearing prose) is documented at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4818`, pinned by an accept case, and tracked as the open row `DW-doctor-41-1-2`. Landed as doctor Story 41.1.
  verified: 2026-10-03 — RESOLVED — re-read at the landing HEAD: the grammar is at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4825`; pinned by the accept/reject parametrize pair `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py::test_verified_line_cites_accepts_a_path_line_or_a_command_with_its_exit_code` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py:2946`) and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py::test_verified_line_cites_rejects_a_bare_verdict` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py:2971`).

### DW-doctor-38-1-3: The `deferred-work-check` and `due-for-verification-check` task descriptions do not say a `verified:` line must cite what it read.

- source_spec: `planning-artifacts/specs/spec-38-1-a-verified-line-written-from-now-on-cites-what-it-read.md`
  summary: The `deferred-work-check` and `due-for-verification-check` task descriptions do not say a `verified:` line must cite what it read.
  evidence: The `due-for-verification-check` description tells an agent to append a fresh `verified: <date> — ...` line with no citation requirement, and the `deferred-work-check` description does not mention the new FAIL, so an agent that follows either verbatim writes a line the gate rejects from 2026-10-02. A `pixi.toml` edit regenerates `environment.yaml` and fires every station suite, so it is not folded into a `fix` of this size.
  location: pixi.toml:1184
  origin: spec-deferred 6898f6209546 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-10-01 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-10-03 — `pixi.toml:1187` (`deferred-work-check`) and `pixi.toml:1191` (`due-for-verification-check`) now state the rule in the text an agent actually reads: a `verified:` line must CITE what it read (a path:line, a path::symbol, or a backtick-quoted command with its exit code), a bare verdict is reported as `verified-line-uncited`, and `scripts/apply_verification_verdicts.py` refuses to write one. A task-text-only change; `environment.yaml` is unchanged (no dependency moved). Landed as doctor Story 41.1.
  verified: 2026-10-03 — RESOLVED — re-read at the landing HEAD: the task descriptions are at `pixi.toml:1187` and `pixi.toml:1191`; `git diff --stat origin/main -- environment.yaml` is empty.

### DW-doctor-38-2: `_tracked_files` reads `git ls-files` with git's default path quoting, so a tracked path with non-ASCII bytes arrives quoted and octal-escaped and no literal glob can match it.

- source_spec: `planning-artifacts/specs/spec-38-2-spec-surface-names-a-spec-surface-glob-that-matches-nothing.md`
  summary: `_tracked_files` reads `git ls-files` with git's default path quoting, so a tracked path with non-ASCII bytes arrives quoted and octal-escaped and no literal glob can match it.
  evidence: Reproduced 2026-10-01 in a tmp repo: `git ls-files` printed `"docs/caf\303\251.md"`, and a Spec surface listing `docs/café.md` got a `stale-surface` WARN although the file is tracked. The cause predates this story: the same quoted string reaches `ungoverned` and drift matching, so such a file is not governed by that glob today either. One tracked path in this tree has non-ASCII bytes (the Story 22.4 spec file) and none of the 25 live `stale-surface` rows names a non-ASCII path. Fixing it means reading the listing with `core.quotepath=off` or `-z`, which changes how existing coverage and drift findings read paths; the intent's Never list forbids changing those here.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:1822
  origin: spec-deferred e48d734d8578 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-10-01 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-10-03 — `_tracked_files` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:1993`) runs `git -c core.quotePath=false ls-files -z` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:2017`) and splits on NUL, so a non-ASCII path arrives literal instead of C-quoted/octal-escaped and matches its own glob. Without it such a file reads as ungoverned no matter what its Spec declares. Landed as doctor Story 41.1.
  verified: 2026-10-03 — RESOLVED — re-read at the landing HEAD: the read is at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:2017`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py::test_a_path_needing_quoting_is_read_literally` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py:1616`).

### DW-doctor-40-1: A cannot-evaluate WARN that carries no `exception` evidence (the new unresolvable-head ledger WARN, `chain-layers-audit-unevaluable`, `bmad-drift-unevaluable`) still grades its axis as a letter (C), not `incomplete`.

- source_spec: `planning-artifacts/specs/spec-40-1-doctor-executes-no-code-from-the-judged-tree-and-an-unresolved-head-or-a-failed-gather-reads-as-unevaluable.md`
  summary: A cannot-evaluate WARN that carries no `exception` evidence (the new unresolvable-head ledger WARN, `chain-layers-audit-unevaluable`, `bmad-drift-unevaluable`) still grades its axis as a letter (C), not `incomplete`.
  evidence: Verified live by the intent-alignment review layer: each of those three shapes grades C, while a real `degrade_on_exception` WARN grades `incomplete`. Not caused by this story (they graded C before) and this story's Approach and ACs pin the predicate to the `exception` evidence shape. The head WARN's evidence keys are pinned to `base`/`head`/`target`, and `ledger-regression` is also the check name of the ordinary verdicts, so a shared marker needs a contract decision across sources. Latent today: `score.grade` is fed only atlas and warden findings in production. Settle it with a decision on one evidence marker (or check-name convention) for "this axis could not be evaluated" that every cannot-evaluate WARN carries, then generalise `_is_gather_failure`.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/score.py:125
  origin: spec-deferred b13d6cabebf7 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-10-02 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-10-04 — story 41.4 — A cannot-evaluate WARN now carries `evidence["unevaluable"] = True` (`UNEVALUABLE_EVIDENCE_KEY`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/models.py:382`) -- the four ledger unresolvable-head WARNs, the three `chain-layers-audit-unevaluable` WARNs and both `bmad-drift-unevaluable` paths -- and `score._is_gather_failure` treats that marker like `exception`, so the axis grades `incomplete`, not C.
  verified: 2026-10-04 — RESOLVED — the score check is at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/score.py:155`; the marker is set at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py:527`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:1231` and `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:747`; pinned by `src/shared/packages/pyforge-doctor/tests/unit/test_score.py:231` and `src/shared/packages/pyforge-doctor/tests/unit/test_score.py:246`.

### DW-doctor-40-1-2: `docs_currency` runs the judged tree's own declared generator script (`target / <generator from the target's docs/map.yaml> --check`, `cwd=target`) at Doctor's privileges, by subprocess rather than `exec_module`.

- source_spec: `planning-artifacts/specs/spec-40-1-doctor-executes-no-code-from-the-judged-tree-and-an-unresolved-head-or-a-failed-gather-reads-as-unevaluable.md`
  summary: `docs_currency` runs the judged tree's own declared generator script (`target / <generator from the target's docs/map.yaml> --check`, `cwd=target`) at Doctor's privileges, by subprocess rather than `exec_module`.
  evidence: `sources/docs_currency.py:452-468` builds `generator_path = target / generator` and runs it through `cli_bridge.run_check_script`. Pre-existing and outside the two loader sites this story's intent names. Unverified whether it is a defect: the module's own design note says it deliberately treats each generator as "an opaque, already-decided verdict" because a generator's source of truth lives in `scripts/`, and `tests/meta/test_source_independence.py` governs textual import/exec references, not this subprocess. What would settle it: an operator ruling on whether Doctor may run the judged tree's declared generators, or a conformance test that names the trust model either way.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py:452
  origin: spec-deferred dcfc6784e513 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: high (unverified)
  promoted: 2026-10-02 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-10-05 — story 40.2 — Doctor runs its own checkout copy of each declared ``scripts/docs_*.py`` generator via ``locate_checkout_script`` with ``--check --root <target>``; declared paths outside that shape or carrying ``..`` are WARN-only and never executed; no fallback to the judged tree's copy.
  verified: 2026-10-05 — RESOLVED — ``src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py:463`` passes ``locate_checkout_script``'s path to ``run_check_script`` with ``--root``; pinned by ``src/shared/packages/pyforge-doctor/tests/meta/test_docs_currency_generator_trust.py:58`` and ``src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_currency.py:575``.

### DW-doctor-41-1-1: A `--spec`-less full stamp writes a snapshot taken before the lock, so it can revert a scoped stamp that landed in between

- source_spec: `planning-artifacts/specs/spec-41-1-the-chain-sources-measure-what-they-claim.md`
  summary: `scripts/spec_surface_check.py`'s full stamp writes `merged = current`, where `current` is the `_live_state()` snapshot `main()` took BEFORE `_baseline_lock()` was entered. Serialization holds (two stamps never interleave) but staleness does not: a full stamp started before a scoped stamp lands publishes its older view and silently reverts the scoped stamp, including a Story 82.3 `--accept` reconcile.
  evidence: Found 2026-10-03 while implementing doctor Story 41.1 (re-reading the stamp script's full-stamp branch for DW-12-5-3). The snapshot is taken at `scripts/spec_surface_check.py:580` in `main()`, outside the lock; the lock is entered at `scripts/spec_surface_check.py:492`; the full branch writes the stale snapshot whole at `scripts/spec_surface_check.py:538`. Not patched: moving `_live_state()` inside the lock contradicts Story 12.5's KEEP section ("`_live_state()` and arg validation outside the lock"), and the full stamp's accept-everything semantics (the module docstring's carve-out predates `--accept`) are a governance decision, not a code one. Needs an operator ruling: re-read under the lock, refuse while a scoped stamp is newer than the snapshot, or keep the documented accept-everything behaviour.
  location: scripts/spec_surface_check.py:538
  origin: story-41-1 implementation (re-keyed from a row the implementing session first filed as DW-FRR-12-5-1; that id named a follow-up review that did not independently run)
  severity: medium
  status: open
  reason: Closing it contradicts Story 12.5's KEEP section; the full stamp's accept-everything semantics need an operator ruling.
  verified: 2026-10-03 — STANDS — `scripts/spec_surface_check.py:538` writes `merged = current`, the snapshot `main()` took at `scripts/spec_surface_check.py:580` before the lock at `scripts/spec_surface_check.py:492`.

### DW-doctor-41-1-2: The `verified:` citation grammar accepts slash-bearing prose and a loose command-exit proximity window

- source_spec: `planning-artifacts/specs/spec-41-1-the-chain-sources-measure-what-they-claim.md`
  summary: Two documented over-acceptances in `verified_line_cites`, with one root cause: the grammar has no clause boundary. (1) The `/` alternative reads slash-bearing PROSE followed by `:<n>` as a citation (`Phase 2/3:1`, `and/or:1`, `N/A:1`), indistinguishable by grammar from `docs/MAP:3`, which is a real live citation style. (2) The command-exit half matches any `exit <n>` within 24 characters after any backtick span, so `` `cmd` exited with 3 retries `` and `` `helper()` never reaches exit 1 `` count.
  evidence: Found 2026-10-03 while implementing DW-doctor-38-1-2 in doctor Story 41.1 (widening the grammar to extensionless and slash-bearing paths); (2) was also rejected once in Story 38.1's own pass 1 on the same reasoning. Measured at HEAD: zero `verified:` lines in any tracked `deferred-work-ledger.md` match any of these shapes, so nothing live is laundered today. Not patched blind: tightening either half needs a clause-boundary decision about what a citation's span is, and a narrower character class would reject `docs/MAP:3`. Both over-acceptances are documented in the regex comment (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4818`) and PINNED by accept-case tests, so a future narrowing is a deliberate act with a failing test to flip.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4825
  origin: story-41-1 implementation (re-keyed from a row the implementing session first filed as DW-FRR-38-1-1; that id named a follow-up review that did not independently run)
  severity: low
  status: open
  reason: Needs a clause-boundary grammar decision; the loose shapes are documented and pinned, and no live ledger line matches them.
  verified: 2026-10-03 — STANDS — the `/` alternative is at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4825`; `STANDS Phase 2/3:1` is an accept case at `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py:2942`.

### DW-FRR-1-4: Follow-up review still recommended for story 1.4

- source_spec: `planning-artifacts/specs/spec-1-4-credential-environment-hygiene-check-fr-3.md`
  summary: Story 1.4 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-1-4-credential-environment-hygiene-check-fr-3.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  reason: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  status: closed

### DW-FRR-11-4: Follow-up review still recommended for story 11.4

- source_spec: `planning-artifacts/specs/spec-11-4-judgment-requiring-entries-get-an-evidence-grounded-verdict.md`
  summary: Story 11.4 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-11-4-judgment-requiring-entries-get-an-evidence-grounded-verdict.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  reason: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  status: closed

### DW-FRR-12-3: Follow-up review still recommended for story 12.3

- source_spec: `planning-artifacts/specs/spec-12-3-chain-completeness-parses-capability-ids-not-a-bare-substring-match.md`
  summary: Story 12.3 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 12.3 landed on origin/main (Merge <slug>/<key> into main); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-12-3-chain-completeness-parses-capability-ids-not-a-bare-substring-match.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  status: open

### DW-FRR-12-5: Follow-up review still recommended for story 12.5

- source_spec: `planning-artifacts/specs/spec-12-5-the-spec-surface-baseline-write-race-is-closed.md`
  summary: Story 12.5 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 12.5 landed on origin/main (Merge <slug>/<key> into main); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-12-5-the-spec-surface-baseline-write-race-is-closed.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  status: open

### DW-FRR-14-1: Follow-up review still recommended for story 14.1

- source_spec: `planning-artifacts/specs/spec-14-1-the-bmad-suite-is-compared-against-upstream-derived-not-declared.md`
  summary: Story 14.1 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 14.1 landed on origin/main (Merge <slug>/<key> into main); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-14-1-the-bmad-suite-is-compared-against-upstream-derived-not-declared.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  status: open

### DW-FRR-15-1: Follow-up review still recommended for story 15.1

- source_spec: `planning-artifacts/specs/spec-15-1-github-releases-unblind-the-npm-invisible-packages.md`
  summary: Story 15.1 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 15.1 landed on origin/main (Merge <slug>/<key> into main); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-15-1-github-releases-unblind-the-npm-invisible-packages.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  status: open

### DW-FRR-15-2: Follow-up review still recommended for story 15.2

- source_spec: `planning-artifacts/specs/spec-15-2-channel-and-recipe-staleness-are-ambient-findings.md`
  summary: Story 15.2 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 15.2 landed on origin/main (Merge <slug>/<key> into main); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-15-2-channel-and-recipe-staleness-are-ambient-findings.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  status: open

### DW-FRR-17-1: Follow-up review still recommended for story 17.1

- source_spec: `planning-artifacts/specs/spec-17-1-extract-gather-prescribe-source-plugins.md`
  summary: Story 17.1 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 17.1 landed on origin/main (Merge <slug>/<key> into main); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-17-1-extract-gather-prescribe-source-plugins.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  status: open

### DW-FRR-20-3: Follow-up review still recommended for story 20.3

- source_spec: `planning-artifacts/specs/spec-20-3-frozen-path-changed-exists.md`
  summary: Story 20.3 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-20-3-frozen-path-changed-exists.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  reason: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  status: closed

### DW-FRR-20-4: Follow-up review still recommended for story 20.4

- source_spec: `planning-artifacts/specs/spec-20-4-bmad-os-root-cause-analysis-is-doctor-wielded.md`
  summary: Story 20.4 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-20-4-bmad-os-root-cause-analysis-is-doctor-wielded.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  reason: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  status: closed

### DW-FRR-21-10: Follow-up review still recommended for story 21.10

- source_spec: `planning-artifacts/specs/spec-21-10-a-verified-line-on-a-capability-is-read-and-rendered.md`
  summary: Story 21.10 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 21.10 landed on origin/main (Merge <slug>/<key> into main); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-21-10-a-verified-line-on-a-capability-is-read-and-rendered.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  status: open

### DW-FRR-21-11: Follow-up review still recommended for story 21.11

- source_spec: `planning-artifacts/specs/spec-21-11-the-effect-check-renders-beside-story-status-check.md`
  summary: Story 21.11 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 21.11 landed on origin/main (Merge <slug>/<key> into main); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-21-11-the-effect-check-renders-beside-story-status-check.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  status: open

### DW-FRR-23-3: Follow-up review still recommended for story 23.3

- source_spec: `planning-artifacts/specs/spec-23-3-sunset-docs-specs-by-frontmatter-status.md`
  summary: Story 23.3 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 23.3 landed on origin/main (Merge <slug>/<key> into main); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-23-3-sunset-docs-specs-by-frontmatter-status.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  status: closed
  resolution: 2026-11-29 — obsolete: `docs/specs/` is gone and CAP-50 is retired, so a follow-up review of that tier has nothing to review. (deferral burn-down, Story 76.1)

### DW-FRR-26-1: Follow-up review still recommended for story 26.1

- source_spec: `planning-artifacts/specs/spec-26-1-a-touched-live-proof-only-surface-gets-an-advisory-doctor-finding-naming-it.md`
  summary: Story 26.1 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 26.1 landed on origin/main (Merge pyforge-doctor/26-1 into main); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-26-1-a-touched-live-proof-only-surface-gets-an-advisory-doctor-finding-naming-it.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  status: open

### DW-FRR-30-2: Follow-up review still recommended for story 30.2

- source_spec: `planning-artifacts/specs/spec-30-2-docs-map-yaml-is-the-registry-map-md-is-its-render-and-docs-currency-reds-a-stale-page.md`
  summary: Story 30.2 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 30.2 landed on origin/main (Merge pyforge-doctor/30-2 into main); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-30-2-docs-map-yaml-is-the-registry-map-md-is-its-render-and-docs-currency-reds-a-stale-page.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  status: open

### DW-FRR-30-3: Follow-up review still recommended for story 30.3

- source_spec: `planning-artifacts/specs/spec-30-3-the-reference-pages-are-generated-pixi-tasks-station-clis-detectors-skills-and-stamped.md`
  summary: Story 30.3 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 30.3 landed on origin/main (Merge <slug>/<key> into main); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-30-3-the-reference-pages-are-generated-pixi-tasks-station-clis-detectors-skills-and-stamped.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  status: open

### DW-FRR-34-1: Follow-up review still recommended for story 34.1

- source_spec: `planning-artifacts/specs/spec-34-1-the-flag-rule-has-a-closed-exemption-list-a-rule-date-baseline-and-one-block-shape.md`
  summary: Story 34.1 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 34.1 landed on origin/main (Merge pyforge-doctor/34-1 into main); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-34-1-the-flag-rule-has-a-closed-exemption-list-a-rule-date-baseline-and-one-block-shape.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  status: open

### DW-FRR-38-1: Follow-up review still recommended for story 38.1

- source_spec: `planning-artifacts/specs/spec-38-1-a-verified-line-written-from-now-on-cites-what-it-read.md`
  summary: Story 38.1 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 38.1 landed on origin/main (Merge pyforge-doctor/38-1 into main); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-38-1-a-verified-line-written-from-now-on-cites-what-it-read.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  resolved: 2026-10-08 (dispatch-land finalize: Merge pyforge-doctor/38-1 into main)
  status: closed

### DW-FRR-38-4: Follow-up review still recommended for story 38.4

- source_spec: `planning-artifacts/specs/spec-38-4-doctor-check-completes-on-the-primary-checkout.md`
  summary: Story 38.4 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 38.4 landed on origin/main (Merge pyforge-doctor/38-4 into main); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-38-4-doctor-check-completes-on-the-primary-checkout.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  status: open

### DW-FRR-38-5: Follow-up review still recommended for story 38.5

- source_spec: `planning-artifacts/specs/spec-38-5-the-detector-aggregate-tests-run-where-doctor-s-run-deps-are-installed.md`
  summary: Story 38.5 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 38.5 landed on origin/main (Merge pyforge-doctor/38-5 into main); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-38-5-the-detector-aggregate-tests-run-where-doctor-s-run-deps-are-installed.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  resolved: 2026-10-08 (dispatch-land finalize: Merge pyforge-doctor/38-5 into main)
  status: closed

### DW-FRR-8-1: Follow-up review still recommended for story 8.1

- source_spec: `planning-artifacts/specs/spec-8-1-the-parser-reads-every-legacy-tier-3-shape.md`
  summary: Story 8.1 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-8-1-the-parser-reads-every-legacy-tier-3-shape.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  reason: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  status: closed

### DW-FRR-8-2: Follow-up review still recommended for story 8.2

- source_spec: `planning-artifacts/specs/spec-8-2-minting-picks-the-next-free-suffix-per-station-convention.md`
  summary: Story 8.2 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-8-2-minting-picks-the-next-free-suffix-per-station-convention.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  reason: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  status: closed

### DW-FRR-8-3: Follow-up review still recommended for story 8.3

- source_spec: `planning-artifacts/specs/spec-8-3-the-fix-mode-promotes-the-backlog-and-refuses-on-collision.md`
  summary: Story 8.3 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-8-3-the-fix-mode-promotes-the-backlog-and-refuses-on-collision.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  reason: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  status: closed

### DW-FRR-8-4: Follow-up review still recommended for story 8.4

- source_spec: `planning-artifacts/specs/spec-8-4-the-baseline-re-stamps-so-a-second-run-is-a-no-op.md`
  summary: Story 8.4 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-8-4-the-baseline-re-stamps-so-a-second-run-is-a-no-op.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  reason: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  status: closed

### DW-FRR-8-5: Follow-up review still recommended for story 8.5

- source_spec: `planning-artifacts/specs/spec-8-5-the-detector-recognizes-content-that-already-reached-the-ledger-by-another-path.md`
  summary: Story 8.5 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-8-5-the-detector-recognizes-content-that-already-reached-the-ledger-by-another-path.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  reason: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  status: closed

### DW-doctor-27-6: ledger-direction dates a merge by committer time, so a merge committed in the same second as a map, or an old-numbered merge on a branch forked before the fold but merged after it, still reads through or past the map wrongly.

- source_spec: `planning-artifacts/specs/spec-27-6-a-rekey-map-translates-only-the-merges-that-came-before-it.md`
  summary: ledger-direction dates a merge by committer time, so a merge committed in the same second as a map, or an old-numbered merge on a branch forked before the fold but merged after it, still reads through or past the map wrongly.
  evidence: Story 27.6 review (2026-10-06) reproduced both as false landed-but-unpromoted FAILs in throwaway repos. The spec mandates committer time (strict <); an ancestry rule (git merge-base --is-ancestor <arrival_sha> <naming_sha>) would cover both. No live merge is affected today.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py
  origin: spec-deferred 3a36af55769f — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-10-06 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-doctor-43-1-1: Two `TIER3_RUN_ARTIFACTS` patterns are wider than their writers: the plain benchmark row also matches the per-layer name, and the quarantine row accepts any depth

- source_spec: `planning-artifacts/specs/spec-43-1-bmad-drift-knows-every-file-marshal-dispatch-writes-into-tier-3.md`
  summary: `token-economy-benchmark-[A-Za-z0-9._-]+\.json` also matches every `token-economy-benchmark-per-layer-<stamp>.json`, so the per-layer row is shadowed (same class, so nothing misclassifies) and the plain row accepts any suffix rather than the writer's `%Y-%m-%dT%H%M%SZ` stamp. `dispatch-runs-quarantine/.*` accepts any depth and any file name rather than `<run>/…` plus the `README.md` marshal's stale-run remedy names. Neither hides a stray-suffix file: `check_archive_hygiene` still reports a root `.patch`/`.bak` and `check_coverage` judges only `UNKNOWN`.
  evidence: Independent review of Story 43.1, iteration 1 (R10, 2026-10-12), triaged `defer`. The writer's stamp format is `cli/benchmark.py::default_artifact_path` (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/benchmark.py:197`); the quarantine location is `core/dispatch_stale.py::_dispatch_stale_quarantine_remedy` (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_stale.py:24`). Tightening means anchoring the plain row to the stamp (or excluding `per-layer-`) and the quarantine row to `<run>/…` or `README*`, mirrored in `scripts/bmad_drift_check.py` with look-alike tests.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:437
  origin: story-43-1 independent review, iteration 1 (R10)
  severity: low
  status: resolved
  resolution: 2026-11-29 — fixed: the plain benchmark row excludes `per-layer-`, and the quarantine row accepts a README or one run directory, in factory.py and bmad_drift_check.py. (deferral burn-down, Story 76.2)
  reason: Optional tightening; both rows classify their writers' files correctly and neither can hide a stray-suffix file.
  verified: 2026-10-12 — STANDS — the plain benchmark row is at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:402`, the per-layer row at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:407`, the quarantine row at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:396`; the script mirror at `scripts/bmad_drift_check.py:142`.
  verified: 2026-10-12 — STANDS — re-read after the Story 43.1 iteration-2 fix pass moved the rows: the plain benchmark row is at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:424`, the per-layer row at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:429`, the quarantine row at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:418`; the script mirror at `scripts/bmad_drift_check.py:151`.
  verified: 2026-10-12 — STANDS — re-read after the Story 43.1 iteration-3 fix pass moved the rows again: the plain benchmark row is at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:437`, the per-layer row at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:442`, the quarantine row at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:431`; the script mirror at `scripts/bmad_drift_check.py:153`.

### DW-doctor-43-1-2: Writer tokens that are fragile, cite a reader, are masked by a docstring, or are too generic to pin their symbol

- source_spec: `planning-artifacts/specs/spec-43-1-bmad-drift-knows-every-file-marshal-dispatch-writes-into-tier-3.md`
  summary: In `src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py`'s shape table, the `runs` row's token is the literal fragment `'implementation-artifacts" / "runs"'` in `cli/status.py`, which a reformat (a wrapped `/` chain) breaks without any change of writer; and the `dispatch-runs` row cites `core/layer_savings_sources.py`, a reader of `dispatch-runs/`, not its writer `core/dispatch.py::dispatch_runs_dir` (whose token would be `_DISPATCH_RUNS_DIRNAME = "dispatch-runs"`). A renamed writer can then leave the row green while the reader keeps the old name. And (review iteration 2, N4) the attempted-change row's token `*attempted-change*.patch` is searched across the whole of `dispatch_supervisor/__main__.py`, where the docstring at `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_supervisor/__main__.py:892` also carries it, so renaming the real glob at `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_supervisor/__main__.py:903` leaves the row green. And (review iteration 3, F2) in `_WRITER_TOKENS`, the factory-side table, two tokens are generic enough that pointing the row at a wrong marshal symbol carrying the same literal still passes: `'"runs"'` (the `runs/` row; in 30 top-level marshal symbols) and `'"sprint-status.yaml"'` (the sprint-feed row; in 6).
  evidence: Independent review of Story 43.1, iteration 1 (R11, 2026-10-12), triaged `defer`. The scan itself still collects both segments from their real writers (`runs` at 38 sites, `dispatch-runs` at 12), so coverage does not depend on these two tokens; only the rename guard is weaker. The `TIER3_RUN_ARTIFACTS` writer column already names the real writers (`core/dispatch.py::dispatch_runs_dir`, `cli/init.py::_journal_abandonments`). N4 was triaged `defer` by the iteration-2 review (2026-10-12). Since the iteration-2 fix pass the factory-side check, `test_every_tier3_rule_names_a_real_writer`, requires `rglob("*attempted-change*.patch")` inside `_attempted_change_patch_paths` itself, so a code-only rename of that glob already reds that test (its mutation N3-e); the masking left is the meta table's file-wide token check only. The fix is to scope each `_SHAPE_TABLE` token to a symbol, as the factory-side check now does. F2 was triaged `defer` by the iteration-3 review (2026-10-12); counts measured with an `ast` walk of every top-level marshal symbol's source. The iteration-3 fix pass made the cheap ones row-specific: the `sessions/` token is now `/ "sessions" / session_id` (1 symbol, was `"sessions"` in 2), and the failed-attempt row needs both `"changes.patch"` (2 symbols, one being the loop-home writer the iteration-2 record mis-cited) and `return run_dir / "failed"` (1 symbol, `core/dispatch_preserve.py::failed_patch_path`). No single literal pins `cli/init.py::_journal_abandonments` (`"implementation-artifacts" / "runs" / run_id` is in 5 symbols) or `dispatch_land_finalize/__main__.py::_promote_tier3_feed_row` (its path expression is shared with `cli/deploy.py::_repair_tier3_feed`); those want a second, symbol-specific literal, which `_WRITER_TOKENS` now accepts as a tuple.
  location: src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py:87
  origin: story-43-1 independent review, iteration 1 (R11); appended from iteration 2 (N4) and iteration 3 (F2)
  severity: low
  status: open
  reason: Optional hardening of the rename guard; the scan (and, for the attempted-change row, the factory-side symbol-scoped token) is what keeps these shapes covered.
  verified: 2026-10-12 — STANDS — the reader cite is at `src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py:84` and the literal fragment at `src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py:134`; the writer is `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch.py:175`.
  verified: 2026-10-12 — STANDS — re-read after the Story 43.1 iteration-2 fix pass: the reader cite is at `src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py:87`, the literal fragment at `src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py:137`, the attempted-change token at `src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py:195`; the docstring copy at `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_supervisor/__main__.py:892` and the real glob at `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_supervisor/__main__.py:903`.
  verified: 2026-10-12 — STANDS — re-read after the Story 43.1 iteration-3 fix pass: the generic `runs/` token is at `src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py:237` and the generic sprint-feed token at `src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py:248`; the row-specific `sessions/` token is at `src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py:254` and the failed-attempt pair ends at `src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py:242`.

### DW-doctor-44-1: The `env_hygiene` scan's cost grows with the repository's Python files, eating the five-second budget's margin

- source_spec: `planning-artifacts/specs/spec-44-1-the-doctor-check-speed-budget-is-judged-on-the-cpu-the-check-spends.md`
  summary: One `doctor check` on the repo root spends 2.75 s of CPU at `c447946b3f` against the five-second budget (NFR-4), and about 95% of it is `env_hygiene`: discovery 0.33 s over 2720 `.py` files, then 2.24 s reading them, parsing the 178 that mention `environ` or `getenv`, and walking their ASTs. The same code spends 2.31 s on the 2026-10-04 tree (`26a298ed12`, 2562 tracked `.py` files) and 2.75 s on today's (2801). Story 44.1 stops the test failing under load; it does not slow the growth.
  evidence: Measured 2026-10-12 with `os.times()` over five runs after a warm-up, cProfile of one run, and per-file `_scan_file` timing (spread across files; the largest, `.claude/skills/conda-forge-expert/scripts/conda_forge_atlas.py`, 0.15 s). Under cProfile `_resolve_os_aliases` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/checks/env_hygiene.py:298`) is about a third of the scan, a full `ast.walk` per parsed file beside the visitor's own walk.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/checks/env_hygiene.py:866
  origin: story-44-1 mint (2026-10-12); margin corrected by its independent review, iteration 1
  severity: medium
  status: resolved
  reason: Closed by Story 46.1 (operator ruling 2026-10-12 "Single pass + skip tests"): `_CredentialInjectionVisitor` records `os`/`environ`/`getenv` aliases during its walk (no second `ast.walk`), and discovery skips test-code paths relative to the scan target. Median CPU of five `doctor check` runs on the repo root at `7b6caaae2434c529ab2cf49e0e2749713c30ab81` (before) was 2.21 s; after the story's implementation on the same machine it was 1.44 s (35% lower). The budget is about 1.8x the idle cost (2.75 s) but only about 1.25x the cost under heavy load: CPU time also rises when cores are shared, to 3.6-4.0 s with 16-32 busy loops beside the run (measured 2026-10-12). Credential injection in test-only paths is no longer flagged (named residual risk in spec-46-1).

### DW-doctor-47-1-1: `pyforge-ci` is described as stdlib-only, but it resolves `jsonschema` and `pyyaml`, so Doctor's dispatch tests run in the scripts lane's first step

- source_spec: `planning-artifacts/specs/spec-47-1-the-aggregate-scripts-test-checks-scope-filtering-without-gathering.md`
  summary: Six places in `pixi.toml` describe `pyforge-ci` as stdlib-only or free of runtime libraries (`grep -n "carries no runtime\|unavailable in \`pyforge-ci\`\|stdlib-only\|pure stdlib" pixi.toml`): `:651-652`, the `pyforge-steward-container-gates-test` comment ("`pyforge-ci` (deliberately zero runtime deps, mirrors why `pyforge-doctor-scripts-test` lives there for its stdlib-only target)"); `:830-832`, the `pyforge-deps-test` comment ("the leanest env in the repo — which carries no runtime libraries at all"); `:837`, the `pyforge-deps-test` description ("pure stdlib; no runtime deps required", which describes the check and stays true, as does `:830`'s "the check is pure stdlib"); `:840-847`, the comment above `pyforge-doctor-scripts-test` ("both it and `pyforge.doctor.models` are pure stdlib, so this fits the same lean env") and its description ("pure stdlib, no runtime deps required"); `:1638`, the `pr-preflight` description ("jsonschema (unavailable in `pyforge-ci`, which `pyforge-doctor-scripts-test` already covers for the stdlib-only subset)"); and `:3078`, the `pyforge-doctor-aggregate-scripts-test` description ("skip under pyforge-doctor-scripts-test (pyforge-ci, stdlib-only by design)"). The claims about the env are untrue today. In fact `pyforge-ci` composes the `python` feature (gh, gitpython, nodejs, pnpm, bmad-method, spec-kit, truststore) beside its own build, test and upload tools, and `spec-kit` pulls in `jsonschema` (through `mcp`) and `pyyaml`. With `tests/scripts/conftest.py` putting `pyforge-core` on `sys.path`, Doctor's dispatch table imports there, and the dispatch tests in `tests/scripts/test_detectors_doctor_sources.py` run in the first `scripts-suite` step as well as the second. The verdict-writer file (`tests/scripts/test_apply_verification_verdicts.py:31`) still skips there, but only because pytest collects it before the dispatch-test file puts Doctor's source on `sys.path`. Two things are owed: the descriptions must say what is true, and the env's owner must rule whether `pyforge-ci` should stay stdlib-only (then `spec-kit` leaves the feature that env uses) or whether the descriptions should change to match the env.
  evidence: `pixi tree --frozen -e pyforge-ci -i jsonschema` shows `jsonschema 4.26.0 <- mcp 2.3.0 <- spec-kit 1.2.0`, and `pixi tree --frozen -e pyforge-ci -i pyyaml` shows `pyyaml 6.0.3 <- spec-kit 1.2.0`. `pixi.toml:1051` builds `pyforge-ci` from the `python` and `pyforge-ci` features, and `pixi.toml:43` puts `spec-kit` in `python`. Measured 2026-10-14 on Story 47.1's branch: under `pyforge-ci`, the pre-47.1 scope test ran its real gathers for 519.90 s; with Story 47.1's stubs, `pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test` exits 0 (1547 passed, 28 skipped in 35.44 s). `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_apply_verification_verdicts.py tests/scripts/test_detectors_doctor_sources.py -q -rs` exits 0 with 23 passed, 1 skipped (`test_apply_verification_verdicts.py:31`, "No module named 'pyforge.doctor'"). Found by Story 47.1's implementation and its independent review (finding 2).
  location: pixi.toml:840
  owner: pyforge-steward (the env and task registry)
  origin: story-47-1 independent review, 2026-10-14 (finding 2); amended in place by its re-review, iteration 2 (finding B: six places, not two), as the row was minted on the same unmerged branch
  severity: low
  status: closed
  closed: 2026-10-17 — steward Story 103.3 landed as `56d0a1e050` ("Merge pyforge-steward/103-3 into main", an ancestor of `ab38be642f`; ledger key `103-3-pyforge-ci-is-stdlib-only-as-its-tasks-say` is `done`), which took the row's first option: `pyforge-ci` is stdlib-only again. `spec-kit` has its own feature (`pixi.toml:46`-`:51`, `[feature.spec-kit.dependencies]`), every environment that composes `python` composes it except `pyforge-ci` (`pixi.toml:1072`, `features = ["python", "pyforge-ci"]`), and the definition above `pyforge-ci = …` says what the env carries. Measured 2026-10-17 on doctor Story 49.1's branch: `pixi tree --frozen -e pyforge-ci -i jsonschema` exits 1 ("Nothing depends on the given regular expression"), and `tests/scripts/test_pyforge_ci_is_stdlib_only.py::test_no_runtime_library_is_importable_in_pyforge_ci` passes under `pyforge-ci` (1 passed). The row's own grep (`grep -n "carries no runtime\|unavailable in \`pyforge-ci\`\|stdlib-only\|pure stdlib" pixi.toml`) now finds 14 lines, each of which holds: the env is stdlib-only by the definition at `pixi.toml:1040` that the test file pins, and `:835`'s "the check is pure stdlib" describes the check. Closed by doctor Story 49.1 (its independent review, finding 2), because steward Story 103.3's landing did not close it although its reconcile entry in `.memlog.md` said it would.
  story: promoted to steward Story 103.3 (spec-pyforge-steward CAP-5, steward Epic 103, minted 2026-10-14 on the operator's ruling "yes stdlib only"; spec `_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-103-3-pyforge-ci-is-stdlib-only-as-its-tasks-say.md`); close when 103.3 lands, citing its merge.
  reason: Not fixed in Story 47.1. A `pixi.toml` change fires every station suite and the `environment.yaml` rule, which is out of scale for a description fix, and the env's composition is steward's ruling. Story 47.1 corrected the same claim in `.github/workflows/detectors.yml` and in `tests/scripts/test_detectors_doctor_sources.py`, which it touches.

### DW-doctor-48-2-1: `pages-liveness` judges the commit against the header and never the clock, so a deploy that stalls within a day of its last good one is not named

- source_spec: `planning-artifacts/specs/spec-48-2-a-pages-deploy-more-than-a-day-behind-its-inputs-is-named-in-fleet-picture.md`
  summary: CAP-91 (Story 48.2's AC1/AC2) calls the site stale when the latest published-input commit on `refs/remotes/origin/main` is more than 24 hours newer than the root's `last-modified`; the wall clock never enters the rule. (i) A deploy that stalls within 24 hours of the last good deploy, the usual shape since every input push deploys and herald's build stamp forces a daily deploy, reads clean until some later input commit is dated more than 24 hours after that deploy; in a quiet period it never fires, against CAP-91's own title ("a stalled Pages deploy is named within a day"). (ii) When the last deploy is more than 24 hours old, every new input landing reads `pages-liveness-stale` for its normal build-and-deploy window (about 15-20 minutes). Proposed rule: stale when `last-modified` is before the landing of the latest input commit C and `now` minus that landing is more than `STALE_AFTER`, with `now` injectable for the fixtures; or, reading the live `build.json` too, C is not an ancestor of `built_from` and the oldest undeployed first-parent input landing is more than 24 hours old. Either needs a `bmad-spec` change to CAP-91 (its AC1/AC2 are written in commit-against-header terms) before a story.
  evidence: Story 48.2 independent review, iteration 1 (finding 3, 2026-10-15), classified accept-with-DW: the story implements its Spec faithfully, so this is a Spec change, not a story defect. The rule is `if lag > STALE_AFTER:` at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/pages_liveness.py:109`, with `lag = commit_date - last_modified` at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/pages_liveness.py:95`.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/pages_liveness.py:109
  origin: story-48-2 independent review, iteration 1 (finding 3)
  severity: medium
  status: closed
  reason: Needs a `bmad-spec` change to CAP-91 first; Story 48.2's AC1/AC2 define the rule it ships. The identical-build false positive the review also ruled is not this row: it is a "Named, not fixed here" line on the story spec, closed in the duct by steward 102.3's daily refresh.
  closed: 2026-11-01 — doctor Story 48.3 (spec `planning-artifacts/specs/spec-48-3-pages-liveness-reads-its-published-inputs-from-pages-yml.md`, Epic 48, a fix under CAP-91; folded in by the operator's EGM-audit ruling of 2026-11-01): the rule reads an injectable module clock and reports stale only when `last-modified` is before the latest first-parent input commit and `now` is more than `STALE_AFTER` (24 h) past that commit; exactly 24 h is OK, 24 h + 1 s is stale, a commit at or before `last-modified` is OK whatever the clock says (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/pages_liveness.py`; fixtures `input_waited_23`, `exactly_24`, `24h+1s`, `25`, `fresh_input_on_a_two_day_old_deploy`). CAP-91 re-derives in the same PR.

### DW-doctor-34-7: A flag key that no story spec's `flag:` block names can leave the tree with no `retires-flag:` declaration, so neither `flag-key-not-in-tree` nor the retired-read walk ever judges its removal.

- source_spec: `planning-artifacts/specs/spec-34-7-a-retired-flag-leaves-the-tree-only-by-its-owner-and-never-while-read.md`
  summary: A flag key that no story spec's `flag:` block names can leave the tree with no `retires-flag:` declaration, so neither `flag-key-not-in-tree` nor the retired-read walk ever judges its removal.
  evidence: Seven live keys have no flag block in any story spec: the cutover string flag, steward's glass export and the five steward ledger-query keys (independent review of 34.7, should-fix 2; measured 2026-10-15 at the lane-C tree). The gate never reads git history, so `scripts/flag_gate_check.py` cannot tell that a key left the tree; it judges a removal only through a `done` spec's block or a declaration. A retrofit block does not close it: a story can edit a landed spec's block away (to a closed-list `flag-exempt:` value on a post-rule spec, or by deleting it on a pre-rule one, which only warns), then remove the key and leave a reader, and the gate exits 0 (the re-review's proofs B2 and B3). Only a base-ref comparison, which the gate does not make, closes every path. The block page tells a removal story to declare `retires-flag:` anyway, so the reader check runs.
  location: scripts/flag_gate_check.py:judge_retired_reads
  origin: spec-deferred 986e570c7af7 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-10-15 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-doctor-34-7-2: The retired-read walk cannot see an environment stand-in for a flag, such as the `PYFORGE_PAGES_DUTY` variable a workflow reads in place of steward's pages-duty flag.

- source_spec: `planning-artifacts/specs/spec-34-7-a-retired-flag-leaves-the-tree-only-by-its-owner-and-never-while-read.md`
  summary: The retired-read walk cannot see an environment stand-in for a flag, such as the `PYFORGE_PAGES_DUTY` variable a workflow reads in place of steward's pages-duty flag.
  evidence: `.github/workflows/pages.yml:122` gates two steps on `env.PYFORGE_PAGES_DUTY`, which `scripts/pages_artifact_download.py` (`FLAG_ENV`) exports from the flag. The variable's name does not contain the key, so with the key retired and the exporter removed, the workflow would keep reading the stand-in's default (`0`) with no finding. The walk does red the exporter while it still names the key. The block page now makes removing every stand-in and its exporter the retiring story's own duty; nothing enforces it. A fix would register each stand-in beside its key in the tree's metadata, or derive it by a naming rule the gate can check.
  location: .github/workflows/pages.yml:122
  origin: spec-deferred df1f65abceff — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-10-15 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-doctor-34-7-3: A reader that builds a flag key from parts (an f-string or `+`) is invisible to the retired-read walk and to the orphan check.

- source_spec: `planning-artifacts/specs/spec-34-7-a-retired-flag-leaves-the-tree-only-by-its-owner-and-never-while-read.md`
  summary: A reader that builds a flag key from parts (an f-string or `+`) is invisible to the retired-read walk and to the orphan check.
  evidence: `key_pattern` in `scripts/flag_gate_check.py` matches only a literally spelled key. No live reader builds one (independent review of 34.7, nit 3). The block page now says to spell a flag key literally at its read site; no check enforces it.
  location: scripts/flag_gate_check.py:key_pattern
  origin: spec-deferred 38a5552d474e — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-10-15 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-doctor-34-7-4: A `pyforge.core.*` or `pyforge.platform.*` flag key names an owning station with no project folder, so no story spec can ever retire it.

- source_spec: `planning-artifacts/specs/spec-34-7-a-retired-flag-leaves-the-tree-only-by-its-owner-and-never-while-read.md`
  summary: A `pyforge.core.*` or `pyforge.platform.*` flag key names an owning station with no project folder, so no story spec can ever retire it.
  evidence: `owning_station` in `scripts/flag_gate_check.py` takes the key's prefix, and only a story spec under `_bmad-output/projects/pyforge-<station>/` can match it; there is no `pyforge-core` or `pyforge-platform` project. No live key has such a prefix (independent review of 34.7, nit 1). A fix maps these prefixes to their owning project (core's Spec lives under pyforge-marshal) or refuses them in the tree.
  location: scripts/flag_gate_check.py:owning_station
  origin: spec-deferred 567212ceca09 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-10-15 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-doctor-34-7-5: The checked-in flag inventory reports are stale: a fresh `flag-inventory` run rewrites the marshal and steward reports.

- source_spec: `planning-artifacts/specs/spec-34-7-a-retired-flag-leaves-the-tree-only-by-its-owner-and-never-while-read.md`
  summary: The checked-in flag inventory reports are stale: a fresh `flag-inventory` run rewrites the marshal and steward reports.
  evidence: Run to a scratch `--out-dir` on 2026-10-15 at the lane-C tree: every report but marshal's (14 changed lines) and steward's (30) matches apart from its SHA line. Marshal's "Runtime CAPs with no flag" drops from 26 to 24 and five CAP rows turn `unresolved`, because the CAP join reads prose in a Surface line changed outside this story (marshal Story 102.1, `_bmad-output/projects/pyforge-marshal/planning-artifacts/epics.md:10010`) as code paths (the join's coverage gap is DW-doctor-34-4). This story regenerates nothing.
  location: docs/governance/flag-inventory/pyforge-marshal.md
  origin: spec-deferred 06670e938457 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-10-15 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-11-29 — already fixed: commit 3abe2957ae regenerated the flag inventories, and the stale marshal runtime-CAP counts are gone. (deferral burn-down, Story 76.1)

### DW-doctor-34-7-6: A runtime reader inside a class the retired-read walk never reads hides from `flag-retired-still-read`.

- source_spec: `planning-artifacts/specs/spec-34-7-a-retired-flag-leaves-the-tree-only-by-its-owner-and-never-while-read.md`
  summary: A runtime reader inside a class the retired-read walk never reads hides from `flag-retired-still-read`.
  evidence: The re-review of 34.7 (finding 1, attacks A1 to A7, each exit 0) hid a reader in: build code under `presentations/` (`*.mjs`, `*.js`); config held in `*.md` frontmatter; a runtime module inside a `test`-named folder; a workflow running a script under `tests/`; UTF-16 text, which the NUL probe takes for binary; and runtime config elsewhere in the planning tree. None is live (its `probe_excluded.py`). Two classes are now read: the values of each station's `planning-artifacts/marshal-policy.toml`, and `*.spec.*`/`*.test.*` files that are not JS/TS code (`_is_retired_reader_candidate` in `scripts/flag_gate_check.py`). The block page lists the rest in the retiring story's own checklist.
  location: scripts/flag_gate_check.py:_is_retired_reader_candidate
  origin: spec-deferred 0b21e88f56a3 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-10-15 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-doctor-103-3-1: `scripts/detectors.py` maps a detector to the first task whose `cmd` contains its file name, so any task that names `tests/scripts/test_<detector>.py` inline captures that detector

- source_spec: `_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-103-3-pyforge-ci-is-stdlib-only-as-its-tasks-say.md`
  summary: `discover()` picks a detector's pixi task with `next((t for t, c in tasks.items() if path.name in c and "--json" not in c), None)`, a substring test. `test_flag_gate_check.py` contains `flag_gate_check.py`, so a task earlier in feature order whose `cmd` lists `tests/scripts/test_flag_gate_check.py` becomes `flag_gate_check`'s task, and `detectors-ci` runs that task (a pytest run) as the detector's verdict. With steward Story 103.3's `scripts-lib-test` files written inline, six detectors were captured: `bmad_loop_baseline_drift_check`, `cfe_rebuild_guard_check`, `ci_surface_gates`, `failure_catalog_check`, `flag_gate_check`, `upstream_todos_check`. Story 103.3 moved its list into a pytest argument file and pinned only its own library tasks (`tests/scripts/test_pyforge_ci_is_stdlib_only.py::test_no_detector_maps_to_a_library_task`); any other task can still capture a detector. In the live tree at `b1270318ed` all 28 detectors map to their own tasks. Follow-up: match on a path boundary (`(?<![\w])<name>`, or the `scripts/<name>` relative path) and add a `discover()` test with a task that names `tests/scripts/test_<detector>.py`.
  evidence: Story 103.3 independent review of `b1270318ed`, out-of-surface defect (b), confirmed latent: with the 32 files inline in `scripts-lib-test`'s `cmd` (a mutated copy), `discover()` maps the six detectors above to `scripts-lib-test`; the builder saw the same six, and `test_flag_gate_check.py::test_the_registry_discovers_the_gate_as_a_repo_detector_with_its_pixi_task` failed (`assert 'scripts-lib-test' == 'flag-gate-check'`). `scripts/detectors.py:166`-`:167`. `spec-surface-check` names no governor for the file (`scripts/spec_surface_allowlist.txt`: "the detector REGISTRY itself — governs the others, governed by none"); Doctor's ledger already owns the registry's task mapping (`DW-FU-6-9-3`).
  location: scripts/detectors.py:166 (`discover`)
  owner: doctor (the detector registry; no Spec surface governs the file)
  origin: steward Story 103.3 independent review, 2026-10-17 (out-of-surface defect b; no implementation)
  severity: low
  promoted: 2026-10-17 — recorded with steward Story 103.3's review fixes
  status: closed
  closed: 2026-10-17 — doctor Story 49.1 (spec `planning-artifacts/specs/spec-49-1-a-detector-s-task-is-the-one-that-runs-its-script.md`, Epic 49, a fix under FR-15): `discover()` gives a detector the first task whose `cmd` holds its repo-relative path, optionally `./`-prefixed, as one shell word (`scripts/detectors.py` `_runs_detector`; the `--json` skip and first-match order kept). The path rather than the row's `(?<![\w])<name>`, which would still take a same-named file in another directory (`tests/scripts/flag_gate_check.py`). Measured at `ab38be642f`: the 36 files of `tests/scripts/scripts-lib-test.txt` inline in a task placed first took nine of the 28 detectors (the review's six plus `bmad_estate_check`, `pin_policy_check`, `realization_register_check`); after the fix they take none, and the live mapping of all 28 is unchanged. Pinned by `tests/scripts/test_detectors_task_match.py` (`::test_a_task_listing_the_library_tests_inline_takes_no_detector`, `::test_a_detector_whose_own_task_is_gone_reads_as_a_registry_gap`, the boundary cases, a fixture tree with its own `pixi.toml`, and `::test_every_live_detector_keeps_its_task_and_that_task_runs_its_path`); six mutations on a scratch copy (the substring matcher restored, either boundary dropped, the row's bare-name option, the `--json` skip dropped, the `./` prefix dropped) each fail a named test. Steward's `tests/scripts/test_pyforge_ci_is_stdlib_only.py` asserted the capture, so its inline-listing test is renamed `test_a_library_task_is_named_when_it_runs_a_detector_not_when_it_lists_its_test` and checks both halves. Correction to the summary above: `detectors-ci` never runs a detector's task (`run_one` runs the script); the wrong task was what `--list`, `--json` and `docs/reference/detectors.md` named, and it hid the registry's "has no pixi task" gap.

### DW-doctor-30-4-1: `docs-currency` reads a generator that could not run as a stale page.

- source_spec: `planning-artifacts/specs/spec-30-4-the-docs-dreams-and-planning-warn-backlog-is-cleared.md`
  summary: `_check_generated_page` maps every non-zero exit of a page's `--check` run to "stale against its generator -- a hand edit, or a source it derives from moved". A generator that exits 2 (could not run) is reported the same way. Story 30.4 added `scripts/docs_bmad_estate.py`, whose `--check` exits 2 where `pyforge.scribe` is not importable (the `pyforge-doctor` env, the pip fallback of the Detectors workflow), so there `bmad-estate-llms-full.md` reads stale when nothing is stale.
  evidence: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py:500`-`:512` (only `returncode == 0` is current; everything else is the stale message); `scripts/docs_bmad_estate.py` returns `bmad_estate_check.run_check`'s 2 for could-not-run. Story 30.4 review 1, should-fix 2.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py:_check_generated_page
  owner: doctor (spec-pyforge-doctor CAP-84)
  fix: read exit 2 from a generator's `--check` as could-not-run (its own WARN text, as the "could not run generator" branch already words it), and keep 1 as stale. A detector change, so a Story under CAP-84; Story 30.4's boundaries keep detector code out.
  origin: doctor Story 30.4 independent review 1, 2026-10-24
  severity: low
  promoted: 2026-10-24 — recorded with Story 30.4's review fixes
  resolution: doctor Story 30.5 (spec-pyforge-doctor CAP-84, Epic 30): `_check_generated_page` reads a generator's `--check` exit 1 as stale, and any other non-zero exit or an exit 1 whose output carries a Python traceback (a crash) as could-not-run, with its own message and the exit code in evidence, on the same `docs-currency-generated-stale` check. Only `scripts/docs_bmad_estate.py` exits 2 by design (where `pyforge.scribe` is not importable); argparse exits 2 on a usage error, and the five `_docs_gen_common` generators crash with exit 1 when their `head_stamp` cannot run.
  verified: 2026-10-24 doctor Story 30.5 (branch docs-currency-detector-gaps-2026-10-25; landing PR to follow) -- `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py:518` (`if returncode != 1 or crashed`); `src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_currency.py::test_a_generator_that_cannot_run_reads_could_not_run_not_stale` (exits 2 and 3), `::test_a_generator_that_crashes_reads_could_not_run_not_stale` and `::test_a_generator_exit_1_still_reads_stale`; undoing either half of the condition fails its test.
  status: closed

### DW-doctor-30-4-2: `docs-currency` flags true references to gitignored or runtime paths, and `bmad-*` words that are not skills, as dead.

- source_spec: `planning-artifacts/specs/spec-30-4-the-docs-dreams-and-planning-warn-backlog-is-cleared.md`
  summary: The authored-page dead-reference scan treats a backticked path under a real top-level directory as dead when it does not exist in the checkout, and any backticked `bmad-*` token as a skill name. Story 30.4 reworded three true references only to pass it: `.claude/worktrees` (exists only where an agent made a worktree), the kedro-viz export path (a gitignored workflow artifact) and `bmad-output-hygiene` (a doctor source, not a skill).
  evidence: `docs/how-to/manage-worktrees-with-bmad.md`, `docs/reference/github-workflows.md`, `docs/explanation/the-detector-framework.md` at Story 30.4; the regexes mirror `scripts/governance_currency_check.py`. Story 30.4 review 1, nit 2.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py (the body scan) and scripts/governance_currency_check.py (the regexes it mirrors)
  owner: doctor (spec-pyforge-doctor CAP-84)
  fix: skip paths the repo's `.gitignore` or a declared runtime-path list names, and match `bmad-*` only against the installed skill directories; or document the ignore-marker convention as the sanctioned answer for these cases.
  origin: doctor Story 30.4 independent review 1, 2026-10-24
  severity: low
  promoted: 2026-10-24 — recorded with Story 30.4's review fixes
  resolution: doctor Story 30.5 (spec-pyforge-doctor CAP-84, Epic 30): in `docs-currency` and in `scripts/governance_currency_check.py`, which it mirrors, the ignore probe for a path the page writes with a trailing slash is retried in that slashed form (a directory-only rule matches an absent directory only that way; written without the slash, the path still reads as a file), and a `bmad-*`/`skf-*` token resolves when `<token>-check` is a pixi task (a detector named by its source). `docs/reference/github-workflows.md` names `docs/dashboard/kedro-viz/` again and `docs/explanation/the-detector-framework.md` names the sources `dreams-hygiene` and `bmad-output-hygiene`. `.claude/worktrees/` stays a placeholder: only a local `.git/info/exclude` ignores it, so a fresh clone rightly reads it as absent.
  verified: 2026-10-24 doctor Story 30.5 (branch docs-currency-detector-gaps-2026-10-25; landing PR to follow) -- `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py:351` (`_is_git_ignored`) and `:365` (`_resolves_as_identifier`); `scripts/governance_currency_check.py:144` and `:169`; four new tests, two per detector, each failing when its rule is undone or the slash retry is made unconditional; `docs-currency` and `governance-currency` report no warning on the tree.
  status: closed

### DW-doctor-51-1-1: 62 capabilities of the doctor flag inventory stay `unresolved`: the join cannot reach their code, so the CAP-7 retrofit cannot judge whether they are reachable at runtime.

- source_spec: `planning-artifacts/specs/spec-51-1-the-flag-inventory-and-the-gate-measure-the-retrofit-as-ruled.md`
  summary: 62 rows of `docs/governance/flag-inventory/pyforge-doctor.md` read `unresolved` after the join fix (doctor Story 51.1): 35 CAPs no story cites on a line naming the Spec, 24 citing stories with no Surface line, 3 whose Surface paths no longer exist. They are not the retrofit's debt (operator ruling R7 of 2026-10-26): a row the join cannot classify is a planning gap, not a capability known to be reachable.
  evidence: Regenerated 2026-10-26 on the fixed join (landed stories only, best class across citing stories). The residue is the inventory's blind spot by construction: a CAP joins only through a citing story's `Surface:` line in `epics.md` or a story spec's `Parent:` line. The follow-up shape is Doctor's: let the join also read each capability's own `verified:` sub-bullet citations (they name `file:line`), then re-measure; a station backfills `Surface:` lines only where a capability turns out runtime.
  location: docs/governance/flag-inventory/pyforge-doctor.md
  origin: spec-deferred — recorded by hand in the CAP-7 retrofit PR (operator ruling R7, 2026-10-26)
  severity: low
  promoted: 2026-10-26 — the retrofit chain commit
  status: open

### DW-doctor-egm-2026-11-05-1: CAP-93's title and intent say every detector while its success pins ten (DOC-M-F4)

- source_spec: `planning-artifacts/specs/spec-pyforge-doctor/SPEC.md`; EGM audit 2026-11-05 (marshal Story 113.18)
  summary: CAP-93's title and intent say every detector while its success pins ten (DOC-M-F4)
  evidence: CAP-93's title says 'every conformance detector'; its success names the ten FR-15 sources; later Sources are neither included nor excluded.
  location: planning-artifacts/specs/spec-pyforge-doctor/SPEC.md
  origin: EGM audit 2026-11-05 (marshal Story 113.18)
  fix: at CAP-93's next re-derive, add one clause: 'every' means the ten FR-15 names, and later Sources are owned by their own capabilities.
  owner: doctor
  severity: low
  promoted: 2026-11-05 — EGM audit landing (marshal Story 113.18)
  reason: deferred by triage, so it is not among the 53 the operator accepted, and the re-derive of 2026-11-05 left it: no reader acts wrongly on it today.
  status: closed
  resolution: closed by doctor Story 57.1 (spec-pyforge-doctor, Epic 57) as its own fix says: the mint of 2026-11-10 amended CAP-93's intent to read "`Every` means the ten FR-15 names (DW-doctor-egm-2026-11-05-1's fix); each later Source is governed by the capability contract.md names for it", and Story 57.1's re-derive kept that clause and its success's ten named sources.
  verified: 2026-11-11 doctor Story 57.1 -- `_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/SPEC.md:346` (CAP-93's intent names the ten FR-15 names); `grep -c 'ten FR-15 names' _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/SPEC.md` exits 0 and prints 1; the clause's memlog entry is the mint's `(capability) CAP-93 (amended 2026-11-10 ...)` line in `specs/spec-pyforge-doctor/.memlog.md`.

### DW-doctor-egm-2026-11-05-2: No detector checks the (ready) and (shipped) date markers CHAIN-STANDARD requires (RUL-C-F5)

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md`; EGM audit 2026-11-05 (marshal Story 113.18)
  summary: No detector checks the (ready) and (shipped) date markers CHAIN-STANDARD requires (RUL-C-F5)
  evidence: CHAIN-STANDARD section 4 asks for the markers; no detector reads them; qualified cites are checked only where an FR arrow resolves them.
  2026-11-12 (doctor Story 57.3): steward-station asks for this check (its Story 122.1 found steward capabilities whose `(ready <date>)` marker outlived their done stories), as an optional detector of a stale ready marker or a missing one; the marker grammar was ruled 2026-11-10 (CHAIN-STANDARD section 4 as steward Story 120.3 amends it: `(ready <date>)`, `(shipped <date>)`, `(retired <date>[: <reason>])` and the `; ` qualifiers, no `(unbuilt)` token), so such a detector has one grammar to read. It stays new behaviour, outside this change (ruling R4).
  location: scripts/
  origin: EGM audit 2026-11-05 (marshal Story 113.18)
  fix: add the marker check to a doctor source if the operator wants it enforced.
  owner: doctor
  severity: low
  promoted: 2026-11-05 — EGM audit landing (marshal Story 113.18)
  reason: deferred by triage: a new check is a Dream-sized choice.
  status: open

### DW-doctor-egm-2026-11-05-3: The fr-baseline forced-record guard admits any well-formed record (RUL-C-F6)

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md`; EGM audit 2026-11-05 (marshal Story 113.18)
  summary: The fr-baseline forced-record guard admits any well-formed record (RUL-C-F6)
  evidence: `one_chain.py`'s guard admits any well-formed `forced` record, so a hand-added key plus a hand-added record passes, and no check proves the named review happened (verifier and review, 2026-11-05).
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/one_chain.py
  origin: EGM audit 2026-11-05 (marshal Story 113.18)
  fix: if the operator wants it closed, have the guard require the forced record's HEAD to be an ancestor and the key absent at that HEAD; otherwise record it as an accepted limit.
  owner: doctor
  severity: low
  promoted: 2026-11-05 — EGM audit landing (marshal Story 113.18)
  reason: deferred by triage: a code change with no running failure.
  status: open

### DW-doctor-cutover-2026-11-10-1: Doctor's sources name A's tree layout in string literals, so they measure nothing on a tree laid out as B

- source_spec: `planning-artifacts/specs/spec-pyforge-doctor/SPEC.md`; cutover readiness audit 2026-11-10
  summary: Doctor's sources name A's tree layout in string literals, so they measure nothing on a tree laid out as B
  evidence: the audit counted 269 path literals (62 `_bmad-output`, 41 `docs/dreams`, 20 governance, 19 `pyforge-<station>`, 10 `recipes`, 8 package root); contract.md lists the roots each source reads.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/
  origin: cutover readiness audit 2026-11-10 (doctor Epic 57)
  fix: read the packages root and the recipe root from one pyforge-core layout seam once the fleet has one.
  owner: doctor
  severity: medium
  promoted: 2026-11-12 — doctor Story 57.3 (cutover readiness, branch `cutover-readiness-2026-11-10`)
  reason: Dream-sized: a cross-station kernel seam no ruling decided.
  status: open

### DW-doctor-cutover-2026-11-10-2: `pages-liveness` holds the Pages root URL as a constant derived from A's repository slug

- source_spec: `planning-artifacts/specs/spec-pyforge-doctor/SPEC.md`; cutover readiness audit 2026-11-10
  summary: `pages-liveness` holds the Pages root URL as a constant derived from A's repository slug
  evidence: `PAGES_ROOT_URL = "https://rxm7706.github.io/local-recipes/"` and `_SIBLING_OWNER = "ot-ai"` are module constants; the Spec's open question 1 keeps the URL a constant until the operator decides the host.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/pages_liveness.py
  origin: cutover readiness audit 2026-11-10 (doctor Epic 57)
  fix: derive the URL from pyforge.core.cutover_root's forge slug once that function exists and the operator has answered open question 1.
  owner: doctor
  severity: low
  promoted: 2026-11-12 — doctor Story 57.3 (cutover readiness, branch `cutover-readiness-2026-11-10`)
  reason: blocked on the operator's answer to CAP-91 open question 1 and on core-kit's root-of-record function.
  status: open

### DW-doctor-cutover-2026-11-10-3: About 300 source comments cite a bare `CAP-n`, some in pre-fold numbering

- source_spec: `planning-artifacts/specs/spec-pyforge-doctor/SPEC.md`; cutover readiness audit 2026-11-10
  summary: About 300 source comments cite a bare `CAP-n`, some in pre-fold numbering
  evidence: `git grep -c 'CAP-[0-9]' -- src/shared/packages/pyforge-doctor/src` sums to 303; the audit also counted 12 FR ids outside FR-1..24 and 30 story ids of other stations.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/
  origin: cutover readiness audit 2026-11-10 (doctor Epic 57)
  fix: qualify each citation (`spec-<x>:CAP-n`) when its module is next touched, with a memlog line (CHAIN-STANDARD section 6).
  owner: doctor
  severity: low
  promoted: 2026-11-12 — doctor Story 57.3 (cutover readiness, branch `cutover-readiness-2026-11-10`)
  reason: eventual consistency is the standing rule for code-cited ids; one sweep is Dream-sized.
  status: open

### DW-doctor-cutover-2026-11-10-4: Most folded capabilities prove themselves by a dated observation of A's tree, not by a command and an exit code

- source_spec: `planning-artifacts/specs/spec-pyforge-doctor/SPEC.md`; cutover readiness audit 2026-11-10
  summary: Most folded capabilities prove themselves by a dated observation of A's tree, not by a command and an exit code
  evidence: CAP-1..CAP-76 date from the 2026-09-17 fold; CHAIN-STANDARD section 2 asks a success clause to name the command or test and the exit code that prove it.
  location: planning-artifacts/specs/spec-pyforge-doctor/SPEC.md
  origin: cutover readiness audit 2026-11-10 (doctor Epic 57)
  fix: at each capability's next re-derive, replace the dated observation with the package-local test contract.md names for its source.
  owner: doctor
  severity: medium
  promoted: 2026-11-12 — doctor Story 57.3 (cutover readiness, branch `cutover-readiness-2026-11-10`)
  reason: Dream-sized: a rewrite of about 76 capability texts.
  status: open

### DW-doctor-cutover-2026-11-10-5: Doctor has no conformance lane that runs its package-local suite against a second root

- source_spec: `planning-artifacts/specs/spec-pyforge-doctor/SPEC.md`; cutover readiness audit 2026-11-10
  summary: Doctor has no conformance lane that runs its package-local suite against a second root
  evidence: `tests/` holds fixtures, meta and unit; the package-local half is the oracle (CAP-97) but nothing runs it on B.
  location: src/shared/packages/pyforge-doctor/tests/
  origin: cutover readiness audit 2026-11-10 (doctor Epic 58)
  fix: when steward Story 44.14's rebuild harness exists, add doctor's package-local modules to the case list it runs.
  owner: doctor
  severity: low
  promoted: 2026-11-12 — doctor Story 57.3 (cutover readiness, branch `cutover-readiness-2026-11-10`)
  reason: blocked on steward Story 44.14 (operator-held).
  status: open

### DW-doctor-cutover-2026-11-10-6: `scripts/bmad_drift_check.py` and `sources/factory.py` each define `classify`, `_classify_tier`, `ground_truth` and `_is_kept_tier`

- source_spec: `planning-artifacts/specs/spec-pyforge-doctor/SPEC.md`; cutover readiness audit 2026-11-10
  summary: `scripts/bmad_drift_check.py` and `sources/factory.py` each define `classify`, `_classify_tier`, `ground_truth` and `_is_kept_tier`
  evidence: the script is kept as a mutation-only residual (scripts/spec_surface_allowlist.txt); the audit did not diff the bodies.
  location: scripts/bmad_drift_check.py
  origin: cutover readiness audit 2026-11-10 (doctor Epic 57)
  fix: diff the four bodies; if equal, have the script import Doctor's, with marshal's SYNC-RUNBOOK reconciled.
  owner: doctor
  severity: low
  promoted: 2026-11-12 — doctor Story 57.3 (cutover readiness, branch `cutover-readiness-2026-11-10`)
  reason: blocked on marshal's reconcile of the runbook that runs the script.
  status: open

### DW-doctor-cutover-2026-11-10-7: Doctor's epics skip the number 52

- source_spec: `planning-artifacts/epics.md`; cutover readiness audit 2026-11-10
  summary: Doctor's epics skip the number 52
  evidence: `## Epic` headings run 1..55 without 52 and the ledger has no `epic-52` key; CHAIN-STANDARD section 1 asks for no gaps.
  location: planning-artifacts/epics.md
  origin: cutover readiness audit 2026-11-10 (doctor Epic 57)
  fix: record the number as never used; do not renumber done epics.
  owner: doctor
  severity: low
  promoted: 2026-11-12 — doctor Story 57.3 (cutover readiness, branch `cutover-readiness-2026-11-10`)
  reason: a done epic key never moves.
  status: resolved
  resolution: 2026-11-29 — fixed: a note between Epic 51 and Epic 53 records that Epic 52 was never used and done epic keys never move. (deferral burn-down, Story 76.2)

### DW-doctor-cutover-2026-11-10-8: On a tree laid out as B, four repo-scope sources judge inputs that tree does not carry

- source_spec: `planning-artifacts/specs/spec-pyforge-doctor/SPEC.md`; cutover readiness audit 2026-11-10
  summary: On a tree laid out as B, four repo-scope sources judge inputs that tree does not carry
  evidence: the audit's doctor-only tree read spec-surface 473 FAIL (the Spec `surface:` names src/shared/packages/), deferred-work FAIL (no scripts/.deferred-work-baseline.json), docs-map-hygiene FAIL (no docs/MAP.md), bmad-drift unevaluable (no pyforge-marshal project); contract.md § Inputs each source reads lists them.
  location: planning-artifacts/specs/spec-pyforge-doctor/contract.md
  origin: cutover readiness audit 2026-11-10 (doctor Epic 57)
  fix: B's own Spec declares B's surface and B stamps its own baselines when it rebuilds Doctor; nothing changes on A.
  owner: doctor
  severity: low
  promoted: 2026-11-12 — doctor Story 57.3 (cutover readiness, branch `cutover-readiness-2026-11-10`)
  reason: the writer lock: B's Spec is B's to write.
  status: open

### DW-doctor-cutover-2026-11-10-9: No detector fails a Spec that defines one CAP id twice

- source_spec: `planning-artifacts/specs/spec-pyforge-doctor/SPEC.md`; cutover readiness audit 2026-11-10 (mason unit's suggestion)
  summary: No detector fails a Spec that defines one CAP id twice
  evidence: spec-pyforge-mason carried 14 duplicate CAP definitions for eight weeks; INV-A, the ledger extract and ad-citation each read a different definition form.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/one_chain.py
  origin: cutover readiness audit 2026-11-10 (doctor Epic 57)
  fix: one `cap-duplicate-id` finding over one shared definition regex, entered as a Dream seed and a CAP.
  owner: doctor
  severity: low
  promoted: 2026-11-12 — doctor Story 57.3 (cutover readiness, branch `cutover-readiness-2026-11-10`)
  reason: new behaviour; this change builds none.
  status: open

### DW-doctor-56-4-1: Four whole-source cannot-evaluate WARNs carry no `unevaluable` evidence, so each reads `pass` when it fires alone

- source_spec: `planning-artifacts/specs/spec-56-4-a-source-that-finds-no-subject-says-so-in-one-cannot-evaluate-warning.md`
  summary: Four whole-source cannot-evaluate WARNs that an empty tree never reaches still lack `evidence["unevaluable"]`, so `scripts/detectors.py` reads each `pass` rather than `unmeasured` when it fires alone.
  evidence: story-status with feeds present but git unavailable (`sources/marshal.py` `gather_story_status`); pixi-currency-ledger's unreadable `pixi.toml` (`pixi-currency-pixi-toml-unreadable`, `sources/pixi_currency.py` `_gather`); dreams-hygiene's unreadable guild roster (its `roster_err` WARN, `sources/chain.py` `_gather_dreams_hygiene`); chain-sprawl with no declared `fold_exemptions` (`sources/one_chain.py` `_gather_chain_sprawl`). Story 56.4's per-source decisions were fixed from the empty-tree probe, which none of the four reaches, and the build added nothing beyond them (operator ruling of 2026-11-10: each gap is a deferred-work row).
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/marshal.py; src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/pixi_currency.py; src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py; src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/one_chain.py
  origin: doctor Story 56.4's planned deferral (cutover readiness, 2026-11-11), written by the station closer, Story 57.3
  fix: one evidence key per WARN (`unevaluable: true`) plus an in-place assertion each, under spec-pyforge-doctor:CAP-93 and spec-pyforge-doctor:AD-15.
  owner: doctor
  severity: low
  promoted: 2026-11-12 — doctor Story 57.3 (cutover readiness, branch `cutover-readiness-2026-11-10`)
  reason: new behaviour for four sources, outside this change (operator ruling R4 of 2026-11-10).
  verified: 2026-12-06 — narrowed to three — the pixi-currency-ledger WARN of this row left with its source: doctor Story 21.17 retired spec-pyforge-doctor:CAP-69 and deleted `sources/pixi_currency.py` (`git grep -n pixi_currency -- src scripts pixi.toml` exited 1). The location line still names that file as the row was written; the three WARNs that remain are story-status's, dreams-hygiene's and chain-sprawl's.
  status: open

### DW-doctor-56-5-1: The NFR-1 read-only guard cannot see `writer_lock.py`'s tempfile-scoped write

- source_spec: `planning-artifacts/specs/spec-56-5-a-chain-write-on-a-checkout-that-is-not-the-writer-is-a-named-finding.md`
  summary: `tests/meta/test_read_only_guard.py` does not match the `os.open`/`os.fdopen` form `sources/writer_lock.py` `_copy_out` uses, so a later write placed beside it would pass the guard silently.
  evidence: `_copy_out` writes the two merge-base flag files (`flags.json`, `flag-overlays.json`) into a `tempfile.TemporaryDirectory` that is removed when the read returns; spec-pyforge-doctor:CAP-100's intent names that copy, and `pyforge.core.cutover_root.root_of_record` accepts only a path, so the copy cannot be dropped. The guard scans `open(..., "w")`, `Path.write_text` and similar calls only. Recorded by Story 56.5's review, round 1, finding 2 (no code change).
  location: src/shared/packages/pyforge-doctor/tests/meta/test_read_only_guard.py
  origin: doctor Story 56.5's planned deferral (cutover readiness, 2026-11-11), written by the station closer, Story 57.3
  fix: in the guard's own file, either accept a write only under a `tempfile.TemporaryDirectory` it can see, or add `sources/writer_lock.py` to `_EXEMPT_RELATIVE_PATHS` as a named, bounded exemption (as `fleet_surface.py` and `actuators/flag_kill_switch.py` are) with a test that the module writes only under a temporary directory; the guard also learns the `os.open` write form. Owner spec-pyforge-doctor (NFR-1, spec-pyforge-doctor:CAP-96's two sanctioned writes).
  owner: doctor
  severity: low
  promoted: 2026-11-12 — doctor Story 57.3 (cutover readiness, branch `cutover-readiness-2026-11-10`)
  reason: the guard's file was outside Story 56.5's files, and this change adds no behaviour beyond its stories (ruling R4).
  status: resolved
  resolution: 2026-11-29 — fixed: the read-only guard treats `os.open`/`os.fdopen` writes as writes, and `sources/writer_lock.py` is a named exemption whose copies stay inside `TemporaryDirectory`. (deferral burn-down, Story 76.2)

### DW-doctor-58-1-1: The no-swallow proof on marshal's Tier-3 `deferred-work.md` skips on every clone, CI included

- source_spec: `planning-artifacts/specs/spec-58-1-the-chain-ledger-board-and-one-chain-tests-that-build-their-own-tree-run-in-the-package-half.md`
  summary: `test_live_marshal_file_all_nine_identified_plain_headers_do_not_swallow` proves Story 8.1's no-swallow property on marshal's gitignored `implementation-artifacts/deferred-work.md`, so it runs only where a primary checkout holds that local store.
  evidence: the test sits in `tests/unit/test_live_sources_chain_deferred_work.py` (Story 58.1 kept its skip, the one skip left in the live modules, because the file is local state absent from every clone and an assert would turn the live half red on every CI run).
  location: src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_deferred_work.py
  origin: doctor Story 58.1's planned deferral (cutover readiness, 2026-11-11), written by the station closer, Story 57.3
  fix: move the property to a tracked excerpt as a package-local fixture test, or retire the test.
  owner: doctor
  severity: low
  promoted: 2026-11-12 — doctor Story 57.3 (cutover readiness, branch `cutover-readiness-2026-11-10`)
  reason: a test redesign outside Story 58.1's split; no story of this change carries it.
  status: resolved
  resolution: 2026-11-29 — fixed: the skipping live test is gone; `tests/fixtures/chain/nine-plain-headers.md` proves the nine plain headers do not swallow the following bullet. (deferral burn-down, Story 76.2)

### DW-doctor-59-1-1: A generated page's stamp reads `-dirty` on a case-insensitive checkout, and five generators fail ruff

- source_spec: `planning-artifacts/specs/spec-59-1-every-generated-page-is-regenerated-from-a-clean-tree-and-the-workflow-inventory-is-the-sixth.md`
  summary: every `tree` stamp in `docs/map.yaml` ends in `-dirty` when written on macOS, and the five older `scripts/docs_*.py` generators fail `ruff check` and `ruff format --check` where the sixth passes.
  evidence: `recipes/ctranslate2/` and `recipes/CTranslate2/` are both tracked, so a case-insensitive filesystem always shows one modified and the tree is never clean; the stamp is cosmetic (`docs-currency` judges a generated page by its generator's `--check`, not by the stamp). The siblings carry a shebang (EXE001) and unused `# noqa: E402` (RUF100).
  location: scripts/_docs_gen_common.py; scripts/docs_pixi_tasks.py; scripts/docs_environments.py; scripts/docs_detectors.py; scripts/docs_skills_catalog.py; scripts/docs_station_cli.py
  origin: doctor Epic 59 (the full documentation refresh, 2026-11-17), found while pages were verified against the tree; written by Story 59.8
  fix: stamp from `git rev-parse HEAD` with the dirty flag computed over the generator's own sources only, or drop the suffix; bring the five generators to the sixth's lint state. The recipe case collision is mason's (one of the two directories retires).
  owner: doctor
  severity: low
  promoted: 2026-11-17 — doctor Story 59.8 (the full documentation refresh, branch `docs-full-refresh-2026-11-17`)
  reason: a code, tooling or compiled-skill change outside a documentation story's surface; each needs its own Story under the owning Spec (operator ruling 2026-09-29).
  resolution: 2026-11-18, PR #2373 — `recipes/CTranslate2` and its warden corpus twin are removed (steward Story 126.1, commit 73fe665ba3's parent series), so a macOS checkout is clean; a generated stamp's dirty flag now covers the generator's own sources and the page body, and all generators pass ruff (doctor Story 60.2, commit f25cf73ed2). No stamp in `docs/map.yaml` carries `-dirty`.
  status: resolved

### DW-doctor-59-3-1: Code and tooling text that the verified pages contradict

- source_spec: `planning-artifacts/specs/spec-59-3-every-unstamped-authored-page-is-verified-and-stamped.md`
  summary: eight places outside the documentation still state what the verification pass found to be false.
  evidence: (1) `.claude/skills/conda-forge-expert/scripts/_http.py` `read_pixi_config` reads only the first config file that exists, which here is the tracked `.pixi/config.toml`, so mirrors in `~/.pixi/config.toml` never reach the CFE scripts although pixi itself merges the layers (pixi 0.84.2); (2) `.claude/skills/conda-forge-expert/reference/mcp-tools.md:3` says FastMCP, the server is the SDK's `MCPServer`; (3) `scripts/mirror-channels.py:8-9` docstring shows `--verify`/`--cleanup` flags its subcommand parser rejects; (4) steward `cli.py:188` and `restore.py:43` name `deploy/restore.md`, the runbook is `docs/how-to/restore-operations.md`; (5) the `bmad-preflight` task (`pixi.toml:1287`) runs `scripts/ensure-bmad-preflight.sh`, which does not exist; (6) both `docs/reference/sync-jira-github-workflow-templates/*.template` install steward on Python 3.12 while `pyforge-steward` requires `>=3.14`; (7) `pixi.toml:10` says FIFTEEN places carry the pixi version at 0.77.0 wording while the tree is at 0.80.0 with four Containerfiles, and the `governance-currency` description names an exit 2 the script never returns; (8) `adoption-register.md:21` cites `docs/reference/manticore-studio.md`, a redirect stub.
  location: .claude/skills/conda-forge-expert/scripts/_http.py; scripts/mirror-channels.py; src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py; pixi.toml; docs/reference/sync-jira-github-workflow-templates/
  origin: doctor Epic 59 (the full documentation refresh, 2026-11-17), found while pages were verified against the tree; written by Story 59.8
  fix: one Story per owning Spec: conda-forge-expert (1, 2, with its retro and CHANGELOG), steward (4, 6, 8), the unowned scripts and `pixi.toml` comments under the Spec that governs each (3, 5, 7).
  owner: doctor
  severity: medium
  promoted: 2026-11-17 — doctor Story 59.8 (the full documentation refresh, branch `docs-full-refresh-2026-11-17`)
  reason: a code, tooling or compiled-skill change outside a documentation story's surface; each needs its own Story under the owning Spec (operator ruling 2026-09-29).
  resolution: 2026-11-18, PR #2373 — (1) and (2) conda-forge-expert v8.105.2 merges the pixi config layers and its reference names `MCPServer` (mason Story 40.1, commit ded8971009); (3) the `mirror-channels.py` docstring matches its parser (doctor Story 60.3, commit 2a9b3f160c); (4) steward's `restore` text names the runbook where it is, (6) the sync templates install on Python 3.14 from a checkout, (8) the adoption register names the manticore page where it is (steward Story 126.3, commit b798f289b6); (5) `bmad-preflight` calls `pyforge steward session check`, (7) the pixi floor comment points at the registry and `pixi-version-check` says four Containerfiles; the `governance-currency` description was correct as written (steward Story 126.2, commit 3abad607ba).
  status: resolved

### DW-doctor-59-3-2: Documentation follow-ups the correctness pass left alone

- source_spec: `planning-artifacts/specs/spec-59-3-every-unstamped-authored-page-is-verified-and-stamped.md`
  summary: the refresh checked claims and did not restructure pages; five structural items remain.
  evidence: (1) several pages use GitHub `> [!NOTE]` callouts where `docs/_STYLE_GUIDE.md` asks for admonitions; (2) `docs/tutorials/getting-started.md` does not follow the style guide's tutorial skeleton; (3) `docs/how-to/antigravity-developer-startup.md` is one operator's dated vendor-tool notes and `docs/how-to/manticore-studio.md` is a dated story record, both candidates to archive; (4) the two `docs/how-to/feedstock-*.md` pages are ten-line pointers to Mason skills, candidates for `kind: pointer`; (5) the cross-links from existing pages to the 20 new pages are not all written.
  location: docs/how-to/; docs/tutorials/getting-started.md
  origin: doctor Epic 59 (the full documentation refresh, 2026-11-17), found while pages were verified against the tree; written by Story 59.8
  fix: a `bmad-os-docs-audit` pass scoped to structure; the two archive candidates need the operator's ruling first.
  owner: doctor
  severity: low
  promoted: 2026-11-17 — doctor Story 59.8 (the full documentation refresh, branch `docs-full-refresh-2026-11-17`)
  reason: a code, tooling or compiled-skill change outside a documentation story's surface; each needs its own Story under the owning Spec (operator ruling 2026-09-29).
  resolution: 2026-11-18, PR #2373 (doctor Story 60.3, commits 2a9b3f160c and f9967c0415) — (1) GitHub callouts are admonitions on every quadrant page; (2) `getting-started.md` follows the tutorial skeleton; (3) operator ruling 2026-11-18, 'we should continue to support manticore and antigravity': both stay registered authored pages, the manticore page rewritten as a how-to around the lock's installer and the antigravity page around what the repository wires; (4) the two feedstock pages are registered `kind: pointer`; (5) the cross-links to the twenty new pages are written.
  status: resolved

### DW-doctor-59-4-1: Marshal's remedy table names two commands that do not exist, and one Spec path keeps the incident log in its package

- source_spec: `planning-artifacts/specs/spec-59-4-the-package-level-pages-fold-into-the-four-quadrants.md`
  summary: `REMEDIES` in marshal's seed findings prints `marshal seed adopt --reinstate …` and `marshal doctor check`, neither of which the CLI has; herald's `cli.py` scheduler docstring describes `--repo-root` as the package checkout while every caller uses the repository root; and doctor's detector incident log could not fold into `docs/`.
  evidence: `src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/detect/findings.py:148,159` (the reference page prints them verbatim because a test pins the table); `spec-pyforge-marshal` SPEC.md:1116 names `src/shared/packages/pyforge-doctor/docs/detector-incident-log.md` inside a capability and `tests/unit/test_detector_incident_log.py` reads it from the package half, so the fold of that one page was reverted.
  location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/detect/findings.py; src/shared/packages/pyforge-herald/src/pyforge/herald/cli.py; src/shared/packages/pyforge-doctor/docs/detector-incident-log.md
  origin: doctor Epic 59 (the full documentation refresh, 2026-11-17), found while pages were verified against the tree; written by Story 59.8
  fix: marshal Story: correct the two remedy strings (or ship the verbs); herald Story: the docstring; the incident log folds only when marshal's capability text is re-derived to the new path and the doctor test moves to the live half.
  owner: doctor
  severity: low
  promoted: 2026-11-17 — doctor Story 59.8 (the full documentation refresh, branch `docs-full-refresh-2026-11-17`)
  reason: a code, tooling or compiled-skill change outside a documentation story's surface; each needs its own Story under the owning Spec (operator ruling 2026-09-29).
  resolution: 2026-11-18, PR #2373 — every marshal remedy names a command the parser accepts, in the form that applies the plan, and a test walks each through argparse; herald's scheduler docstring names the repository root (steward Story 126.4, commit bfa5fe8db8). The incident log's home is settled as its package: `spec-pyforge-marshal` names that path in a capability and a doctor package-half test reads it, so it is package data, not a shelf page; the documentation currency capability's as-built text records the exception.
  status: resolved

### DW-doctor-59-5-1: Four CLI defects met while the new how-tos were written

- source_spec: `planning-artifacts/specs/spec-59-5-atlas-doctor-warden-and-the-steward-operator-duties-each-have-a-how-to.md`
  summary: running each documented command surfaced four defects in station code.
  evidence: (1) `sources/warden.py:45` tells the reader to run doctor from `-e pyforge-guild`, which does not carry warden; (2) `sources/atlas.py:490` reads `result.isError`, the SDK attribute is `is_error`, so `doctor monitor` and `diagnose` print an MCP AttributeError before falling back to the CLI bridge; (3) `pyforge steward shell-init` completes 13 duties (`keys` … `validate-fast`) of the 31 the parser has; (4) the `pr-preflight` task description says lanes run serially and stop on the first red, the runner is concurrent with `--jobs` and `--keep-going`. Also not established: which environment gives the corridor duties (`glass`, `quarantine shelf`) a configured Django project.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/warden.py; src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/atlas.py; src/shared/packages/pyforge-steward/src/pyforge/steward/; pixi.toml
  origin: doctor Epic 59 (the full documentation refresh, 2026-11-17), found while pages were verified against the tree; written by Story 59.8
  fix: doctor Story for (1) and (2); steward Story for (3), (4) and the corridor environment.
  owner: doctor
  severity: medium
  promoted: 2026-11-17 — doctor Story 59.8 (the full documentation refresh, branch `docs-full-refresh-2026-11-17`)
  reason: a code, tooling or compiled-skill change outside a documentation story's surface; each needs its own Story under the owning Spec (operator ruling 2026-09-29).
  resolution: 2026-11-18, PR #2373 — (1) the warden hint names only environments that carry warden and (2) `sources/atlas.py` reads `is_error`, pinned against the SDK's result type (doctor Story 60.1, commit f25cf73ed2); (3) `shell-init` completes every duty the parser has and (4) the `pr-preflight` description says the runner is concurrent (steward Stories 126.3 and 126.2, commits b798f289b6 and 3abad607ba). The corridor duties: `quarantine admit` and `shelf` now accept a configured Django project and the how-to gives a setup that works; that no environment ships one is `DW-steward-126-3-1`.
  status: resolved

### DW-doctor-59-6-1: Four compiled station skills differ from their CLIs

- source_spec: `planning-artifacts/specs/spec-59-6-the-front-doors-describe-the-tree-as-it-is.md`
  summary: the report-only audit of the eight station skills found doctor, herald, marshal and steward state flags as required that are optional, or omit verbs and flags; atlas, warden, mason and scribe match.
  evidence: doctor SKILL.md:101-102 (`--head` is for `ledger-regression` only); herald :218-219 (`--template` and, on `pptx-spec`, `-o` are optional); marshal :301 (`--slug` optional), :309 (`--project` optional), and omitted flags at :297, :304, :310-311; steward :321 (`--drill` optional), :232 (the `verify` verb missing), :322 (`--python`), :324 (`ci pause` needs `--reason`, `--review-by` and a target).
  location: .claude/skills/pyforge-doctor/; .claude/skills/pyforge-herald/; .claude/skills/pyforge-marshal/; .claude/skills/pyforge-steward/
  origin: doctor Epic 59 (the full documentation refresh, 2026-11-17), found while pages were verified against the tree; written by Story 59.8
  fix: `skf-update-skill` per station; a compiled skill is never hand-edited.
  owner: doctor
  severity: low
  promoted: 2026-11-17 — doctor Story 59.8 (the full documentation refresh, branch `docs-full-refresh-2026-11-17`)
  reason: a code, tooling or compiled-skill change outside a documentation story's surface; each needs its own Story under the owning Spec (operator ruling 2026-09-29).
  resolution: 2026-11-18, commit 4e0e7da035 (steward Story 126.5) — one operator-attended `skf-update-skill` run per station rebuilt the four skills at 0.1.1 (full re-extraction, Forge tier, ast-grep 0.45.3, source at 424ce69fc2), so `metadata.json` and `provenance-map.json` describe a real tool run; every [MANUAL] block is byte-identical to 0.1.0; an independent verifier checked each skill against live `--help` and the source and its findings are applied; `skf-export-skill` moved the `AGENTS.md` block and the export manifest to 0.1.1. The hand corrections of PR #2373 (commit 35b270d358) are carried in the rebuilt text.
  status: resolved

### DW-doctor-59-7-1: docs-currency trusts git history it may not have

- source_spec: `planning-artifacts/specs/spec-59-7-docs-currency-fails-a-page-that-is-unstamped-stale-or-dead-referenced.md`
  summary: three edges of the promoted source are stated, not guarded.
  evidence: (1) on a shallow clone `git log -1 -- <source>` is empty for most sources and every stamped page fails `source not found in git history` (the Detectors workflow checks out with `fetch-depth: 0`, so CI is unaffected); (2) when git cannot answer at all the whole gather degrades to one WARN, which also hides unstamped pages; (3) a generated page with no `generator:` or a generator outside `scripts/docs_*.py` stays WARN.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py
  origin: doctor Epic 59 (the full documentation refresh, 2026-11-17), found while pages were verified against the tree; written by Story 59.8
  fix: detect a shallow repository and degrade to the could-not-measure WARN; report unstamped pages before the git-dependent checks; decide whether a generated row without a generator is a registry defect (FAIL).
  owner: doctor
  severity: low
  promoted: 2026-11-17 — doctor Story 59.8 (the full documentation refresh, branch `docs-full-refresh-2026-11-17`)
  reason: a code, tooling or compiled-skill change outside a documentation story's surface; each needs its own Story under the owning Spec (operator ruling 2026-09-29).
  resolution: 2026-11-18, PR #2373 (doctor Story 60.2, commit f25cf73ed2) — a shallow repository reads as one could-not-measure WARN; unstamped pages, missing sources and dead references are reported before any git-dated check and still fail when git cannot answer; a generated row with no usable generator fails. Each has a unit test (the shallow one on a real depth-1 clone).
  status: resolved

### DW-doctor-61-1-1: Four governance Specs describe files and states that are gone

- source_spec: `_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-61-1-the-shelf-the-front-doors-and-the-dossier-say-what-the-tree-does.md` (found by the review that story carries)
  summary: four Guild Specs carry present-tense text the tree contradicts; a `SPEC.md` moves only by a memlog entry and a re-derive in the same change, and scribe's `test_spec_not_behind_memlog` reds a memlog entry without the render, so the corrections wait for the operator's re-derive route.
  evidence: (1) `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md` Why and CAP-1/CAP-4 success name `pyforge/marshal/coverage_gate.py` and `.github/workflows/coverage-gates.yml`; the evaluator is `scripts/coverage_gate.py` and the workflow is retired, the gate being a step of each station job in `pyforge-station-tests.yml`. (2) `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md` CAP-3 calls the `chain.py` mirror outstanding though doctor Story 21.4 closed it; the body says "the one `guild` Dream" while `guild-roster.json` `guild_dreams` holds four; the realization marker reads `(Met <date>)` where the chain standard closes at `(ready|shipped|retired <date>)`. (3) `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md` Why says the tree holds two flags and cites `.steward/flags.json`; `src/platform/config/flags.json` holds 105 and the second file does not exist. (4) `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md`: the `surface: []` comment says the two doctor sources "will be" built (they exist in `sources/one_chain.py`); CAP-3(d) names `Consolidated into` banners that CAP-11 removes; a Non-goal forbids renumbering epics that CAP-3(g) requires.
  location: docs/governance/spec-coverage-gate-independence/SPEC.md
  origin: the repository review of 2026-11-24 at main `7da08791f3` (nine read-only reviewers; findings marked reviewer-reported were not re-traced by the session lead); written by doctor Story 61.1
  fix: for each Spec, append the correction to its memlog and re-derive `SPEC.md` with `bmad-spec` in one change; date the historical Why paragraphs instead of rewriting them.
  owner: governance
  severity: low
  promoted: 2026-11-24 — doctor Story 61.1 (the documentation review, branch `docs-verify-2026-11-24`)
  reason: named blocker: a `SPEC.md` re-derive runs on the operator-approved render route, which this session cannot write (the Edit hook and the permission classifier refuse it, as on 2026-11-18).
  resolution: 2026-11-25, branch `review-defects-2026-11-25` (the change that carries doctor Story 62.1; operator rulings of 2026-11-25 "can we close and complete these too" and, in session, "DW-doctor-61-1-1 stays open; it needs you to run or allow that render - allowed") — each of the four Specs took a memlog correction entry and an anchor-asserting re-derive of `SPEC.md` in the same change, every finding re-verified at main `3551065c0c` and confirmed, none ruled not a defect and none left open; no capability is added, removed or renumbered. (1) `spec-coverage-gate-independence`: corrected - the Why is dated to its seed day with a dated paragraph that names `scripts/coverage_gate.py`, `docs/governance/coverage-thresholds.toml` and the retired `coverage-gates.yml`, and CAP-1 and CAP-4 success name each station's `<station>-gate` job in `pyforge-station-tests.yml` (a job of its own, where this row's evidence said a step of each station job). (2) `spec-pyforge-charter`: corrected - CAP-3's success says doctor Story 21.4 closed the `chain.py` mirror; the "one `guild` Dream" claim is corrected in three places (CAP-3 intent, CAP-7 success, a Non-goal) to what §5 as amended admits and `guild_dreams` names; the realization paragraph names the three chain-standard markers. (3) `spec-feature-flag-governance`: corrected - the Why's paragraph is dated to its rule date and put in the past tense, and one dated sentence says the tree holds 105 flags and no `.steward/flags.json` exists. (4) `spec-one-chain-per-station`: corrected - the `surface: []` comment names where the two doctor sources live, CAP-3(d) states the CAP-11 archive form, and the Non-goal forbids rewriting what a shipped story delivered, not renumbering.
  status: resolved

### DW-doctor-61-1-2: `doctor flags kill-switch` writes the flag tree non-atomically and its recorded metric is lost

- source_spec: `_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-61-1-the-shelf-the-front-doors-and-the-dossier-say-what-the-tree-does.md` (found by the review that story carries)
  summary: reviewer-reported: the kill-switch actuator writes `flags.json` with `write_text`, so a concurrent reader can see a truncated tree and fall back to the default (ON for a kill switch) during the write meant to turn one off; its "recorded" metric is an in-process Prometheus counter in a one-shot CLI.
  evidence: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/actuators/flag_kill_switch.py:32,41-57`; help text at `__main__.py:321`.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/actuators/flag_kill_switch.py
  origin: the repository review of 2026-11-24 at main `7da08791f3` (nine read-only reviewers; findings marked reviewer-reported were not re-traced by the session lead); written by doctor Story 61.1
  fix: write through `pyforge.core.atomic_write`; journal the reason to a file or push the metric.
  owner: doctor
  severity: low
  promoted: 2026-11-24 — doctor Story 61.1 (the documentation review, branch `docs-verify-2026-11-24`)
  reason: a code, tooling or Spec change outside a documentation story's surface; each needs its own Story under the owning Spec (operator ruling 2026-09-29).
  resolution: 2026-11-25, branch `review-defects-2026-11-25` (doctor Story 62.1) — both defects reproduced against the tree before any fix, none ruled not a defect and none left open. (1) The non-atomic write: reproduced and fixed - `test_disable_flag_replaces_the_tree_in_one_step` exited 1 on the unchanged tree (a write failing part-way left `flags.json` truncated); `disable_flag` now replaces the tree in one step through `pyforge.core.atomic_write` at its resolved path with the file's own mode kept, so a symlinked tree is written through, and a directory that cannot take the replacement is the named refusal `doctor flags kill-switch: cannot replace <path>: <error>` at exit 2 with the file byte-identical. (2) The lost reason: reproduced and fixed - `test_kill_switch_result_line_names_the_reason` exited 1 on the unchanged tree (the result line carried no reason); the result line now ends `; reason: <reason>` on one line, and the `--reason` help and `contract.md` say so. Not taken from this row's fix line: the reason is not journaled to a file and the metric is not pushed (the flag tree stays the actuator's one write under CAP-96 and NFR-1); the counter is unchanged.
  status: resolved

### DW-doctor-62-1-1: The compiled doctor skill does not describe the kill switch's result line or its refusal

- source_spec: `planning-artifacts/specs/spec-62-1-the-kill-switch-writes-the-flag-tree-whole-and-reports-its-reason.md` (found while the story closed)
  summary: the compiled station skill's `flags kill-switch` passage predates doctor Story 62.1: it does not say the reason is printed on the result line or that a tree whose directory cannot take the replacement is a named refusal at exit 2, and its source anchor for `_run_flags` has shifted.
  evidence: `.claude/skills/pyforge-doctor/active/pyforge-doctor/SKILL.md` lines 88-93 against `src/shared/packages/pyforge-doctor/src/pyforge/doctor/__main__.py` (`_run_flags`) and `actuators/flag_kill_switch.py`.
  location: .claude/skills/pyforge-doctor/active/pyforge-doctor/SKILL.md
  origin: doctor Story 62.1 (the deferred defects of the 2026-11-24 review, branch `review-defects-2026-11-25`)
  fix: one operator-attended `skf-update-skill` run for pyforge-doctor.
  owner: doctor
  severity: low
  promoted: 2026-11-25 — doctor Story 62.1 (branch `review-defects-2026-11-25`)
  reason: named blocker: an SKF-compiled skill is regenerated by its own tool, operator-attended.
  resolution: 2026-11-25, steward Story 134.3 (branch `open-rows-and-onboarding-2026-11-25`) - the compiled station skill was regenerated with skf-update-skill and exported (pyforge-doctor 0.1.2); [MANUAL] blocks are unchanged.
  status: resolved

### DW-doctor-74-2-1: operator: should an authored page's currency see a source that is changed but not yet committed

- source_spec: `planning-artifacts/retros/retro-pyforge-doctor-2026-11-28.md`
  summary: operator: should an authored page's currency see a source that is changed but not yet committed.
  evidence: docs-currency dates a named source by its last commit; on 2026-11-28 four pages read current while their sources were edited and uncommitted, and red only after the commit (doctor Epic 74 retrospective).
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/
  origin: doctor Epic 74 retrospective, 2026-11-28 (branch `herald-currency-2026-11-28`)
  fix: an operator ruling: keep commit-dating (a page is judged against what landed), or also date by the working tree when it is dirty; then a doctor story implements it.
  owner: doctor
  severity: low
  promoted: 2026-11-28 — doctor Epic 74 retrospective (branch `herald-currency-2026-11-28`)
  reason: operator decision
  resolution: 2026-11-29, operator ruling "Keep commit dating" - docs-currency keeps dating an authored page's sources by their last commit, so a page is judged against what landed and a source edited but not yet committed leaves the page current until the commit; no code changes and CAP-84 does not move (recorded on spec-pyforge-doctor's memlog, the 2026-11-29 decision, and the station Dream's 2026-11-29 entry; branch herald-followups-2026-11-29).
  status: resolved

### DW-doctor-74-1-1: operator: should the deck-currency source warn once per drifted deck or once per run

- source_spec: `planning-artifacts/retros/retro-pyforge-doctor-2026-11-28.md`
  summary: operator: should the deck-currency source warn once per drifted deck or once per run.
  evidence: CAP-101's source reports one `deck-currency-drift` warning per run naming the findings; a per-deck warning would let fleet-picture name each drifted deck (doctor Epic 74 retrospective, 2026-11-28).
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/deck_currency.py
  origin: doctor Epic 74 retrospective, 2026-11-28 (branch `herald-currency-2026-11-28`)
  fix: an operator ruling on the granularity; then a doctor story amends CAP-101 and the source.
  owner: doctor
  severity: low
  promoted: 2026-11-28 — doctor Epic 74 retrospective (branch `herald-currency-2026-11-28`)
  reason: operator decision
  resolution: 2026-11-29, doctor Story 75.1 (branch herald-followups-2026-11-29) - on the operator's ruling of 2026-11-29, "One per drifted deck", CAP-101 is amended and the source groups a drifted report's findings by deck: one `deck-currency-drift` WARN per drifted deck, its message led by the deck, its finding count and its first finding by surface and line, its evidence carrying that deck's findings (the first 20); fleet-picture prints one line per drifted deck. The current OK row and every could-not-run WARN are unchanged; unit tests cover one deck, three decks, interleaved decks, a finding with no deck and a non-object finding.
  status: resolved

### DW-doctor-34-4-1: The flag inventory lists gitignored __pycache__ directories when it is generated in a working tree that holds them

- source_spec: `planning-artifacts/retros/retro-pyforge-herald-2026-11-29.md`
  summary: The flag inventory lists gitignored __pycache__ directories when it is generated in a working tree that holds them.
  evidence: `docs/governance/flag-inventory/pyforge-herald.md` regenerated on 2026-11-29 lists `src/shared/packages/pyforge-herald/tests/__pycache__` among CAP-8's code paths (herald 4, atlas 4, steward 20 such paths); a Spec's surface glob is expanded on the filesystem, not over `git ls-files`, so the output depends on the working tree, against the task's claim that a second run on the same tree is byte-identical (herald retrospective of 2026-11-29, finding 10, action 7).
  location: scripts/flag_inventory.py
  origin: herald Epics 68 and 69 retrospective, 2026-11-29 (branch `herald-followups-2026-11-29`)
  fix: expand surface globs over tracked files only (`git ls-files`), so a generated inventory depends on the commit alone.
  owner: doctor
  severity: low
  promoted: 2026-11-29 — herald Epics 68 and 69 retrospective (branch `herald-followups-2026-11-29`)
  status: resolved
  resolution: 2026-11-29 — fixed: `_resolve_surface_paths` drops any path with `__pycache__` in its parts. (deferral burn-down, Story 76.2)

### DW-doctor-77-2-1: hunk-survival reads a refined one-line addition as undone

- source_spec: `_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-77-2-a-resolved-row-s-fix-survives-the-branch-and-a-test-only-row-touches-only-tests.md`
  summary: A fix hunk that only adds lines is judged undone when none of its added lines is left in the file, so a later commit that edits the one added line in place (an annotation, a default) reads as a revert.
  evidence: Replaying `python -m pyforge.doctor.sources hunk-survival --base 29ed526669 --head 3bc0160e1d --json` (exit 2) fails marshal DW-5-9-1 and DW-FU-4-10 on `ffa622265c`'s `cli/retire.py`: its added `worktree_path: str | None = None` reads `worktree_path: Path | None = None` at `3bc0160e1d` (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/retire.py:424`). Exact line matching cannot tell that edit from a revert; fuzzy matching made real reverts (the atlas `core_sources.py` one) pass in the measurement of doctor Story 77.2.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py
  origin: doctor Story 77.2 (branch `harness-parity-gates`), the replay its AC3 names
  fix: a remedy the source can prove on both cases: an edited added line that keeps its left-hand name, or the row re-cited by a line naming the commit that edited it (the documented remedy today).
  owner: doctor
  severity: low
  status: open

### DW-doctor-77-2-2: hunk-survival reads a re-derived generated stamp as undone

- source_spec: `_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-77-2-a-resolved-row-s-fix-survives-the-branch-and-a-test-only-row-touches-only-tests.md`
  summary: A row resolved by regenerating a generated file whose stamp lines (`derived_at`, `tree`) a later regeneration rewrites reads as undone.
  evidence: The same replay fails DW-FU-42-1-6 on `d4f1acc9f4`'s `docs/map.yaml`, whose `derived_at` and `tree` stamp lines `8cec5ab552` re-derived; the generator is `scripts/docs_pixi_tasks.py` (and its siblings that stamp `docs/map.yaml`).
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py
  origin: doctor Story 77.2 (branch `harness-parity-gates`), the replay its AC3 names
  fix: treat a generator's stamp lines as inert, read from the generators' own stamp keys, or re-cite such a row with the commit that re-derived it (the documented remedy today).
  owner: doctor
  severity: low
  status: open

### DW-doctor-cursor-pilot-2026-11-30-1: a fabricated resolution citation passes both CI gates

- source_spec: `_bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-38-1-the-cursor-pilot-s-four-warden-fixes.md`
  summary: `deferred-work` accepts a `fixed:` or `already fixed:` line whose cited path does not exist or whose SHA names no commit, and `hunk-survival` counts such a `fixed:` line written by a planning-only commit as a planning-only closure, so a closure with invented evidence passes every CI gate.
  evidence: Probes on a scratch worktree of `39eade43aa` (2026-11-30): a `fixed:` line dated 2026-11-30 citing `warden/nonexistent.py:9999` and a fake test node, and an `already fixed:` line citing `deadbeef12`, each give `deferred-work` exit 0; each committed alone gives `hunk-survival` exit 0 ("1 planning-only closure").
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py; src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py
  origin: warden Story 38.1's independent audit of the Cursor pilot, PR #2465 (2026-11-30), finding D1; report in the story spec's § Audit
  fix: resolve each cited path at HEAD and check the line exists, `git cat-file -e` each cited SHA, and fail a `fixed:` line (as distinct from `already fixed:`) whose writing commit is planning-only and which names no SHA that changed a non-planning file.
  owner: doctor
  severity: medium
  status: resolved
  resolution: 2026-12-01 — fixed: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py:758` resolves each citation of each resolution line the range writes at its head (path, line, symbol, test node, SHA as an ancestor), and a `fixed:` line a planning-only commit writes must name a commit that changed code; proved by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py::test_row_citation_pass_fails_each_line_whose_citation_does_not_exist`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py::test_row_unbacked_fix_fails_a_planning_only_fixed_line_that_names_no_code_commit` and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py::test_row_citation_pass_reports_its_counts_and_leaves_urls_run_ids_hosts_and_modules_alone` (doctor Story 78.1)
  resolution: 2026-12-01 — fixed: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py:561` judges the resolution lines that stand on the row at head (operator ruling D69), a file that is not text answers no line, symbol or test of its citation instead of turning the source into one WARN, a fixed: line naming its landing merge is backed by the merge's first-parent change, and a tail path under a host-shaped directory head tracks is judged (doctor 78.1's independent review, H2, M1, M2, L3 and L4); the fix is this commit with 5484c30326, proved by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py::test_row_citation_pass_fails_each_line_whose_citation_does_not_exist`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py::test_row_unbacked_fix_fails_a_planning_only_fixed_line_that_names_no_code_commit`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py::test_row_citation_pass_reports_its_counts_and_leaves_urls_run_ids_hosts_and_modules_alone`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py::test_row_a_line_the_branch_corrected_is_judged_as_corrected`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py::test_row_a_citation_of_a_file_that_is_not_text_fails_only_its_line`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py::test_row_a_planning_only_fixed_line_that_names_its_landing_merge_is_backed`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py::test_row_a_tail_path_under_a_host_shaped_directory_is_judged`
  resolution: 2026-12-01 — fixed: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py:564` judges each standing text once, inside one commit too, and the corrected-line node now proves a corrected row clears every FAIL (doctor 78.1's re-review, H1 and L1); the fix is this commit with 5484c30326 and 62c8cd4a0b, proved by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py::test_row_citation_pass_fails_each_line_whose_citation_does_not_exist`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py::test_row_unbacked_fix_fails_a_planning_only_fixed_line_that_names_no_code_commit`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py::test_row_citation_pass_reports_its_counts_and_leaves_urls_run_ids_hosts_and_modules_alone`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py::test_row_a_line_the_branch_corrected_is_judged_as_corrected`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py::test_row_a_citation_of_a_file_that_is_not_text_fails_only_its_line`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py::test_row_a_planning_only_fixed_line_that_names_its_landing_merge_is_backed`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py::test_row_a_tail_path_under_a_host_shaped_directory_is_judged`

### DW-doctor-cursor-pilot-2026-11-30-2: hunk-survival misses a revert whose fix line repeats elsewhere in the file

- source_spec: `_bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-38-1-the-cursor-pilot-s-four-warden-fixes.md`
  summary: The undone rule looks for each telling `+` line anywhere in the file, so when a fix's added line also appears elsewhere in that file, a later commit that removes it reads as "stands".
  evidence: Probes on a scratch worktree of `39eade43aa`: a later commit reverting only the `OsvEngine` pre-flight argv site (`engines.py:1781`, its line repeats in `run_doctor_checks`) or only the `cli.py:1857` `warn_as_error=config.warn_as_error,` line (it repeats at `cli.py:1780`) gives `hunk-survival` exit 0; reverting the `waiver.py` or `config.py` fix gives exit 2.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py
  origin: warden Story 38.1's independent audit of the Cursor pilot, PR #2465 (2026-11-30), finding D2; report in the story spec's § Audit
  fix: count occurrences base against head instead of testing membership, or anchor each `+` line to its hunk's context window.
  owner: doctor
  severity: medium
  status: resolved
  resolution: 2026-12-02 — fixed: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py::_undone` counts each telling line of a hunk at head against the fix commit's own post-image (read in `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py::reverted`), so a revert of one site of a line the file repeats reads as undone, while a pure addition also needs its own pre-image back at head, so a refactor that folds two added copies into one helper stands; the 2026-11-29 membership rule stays the floor (doctor Story 78.2; the fix is commit 0215d609c7). Proved by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_counts.py::test_row_a_revert_of_one_site_of_a_repeated_line_is_undone`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_counts.py::test_row_a_repeated_line_deleted_at_its_own_site_is_undone`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_counts.py::test_row_a_test_removed_at_its_site_and_rebuilt_elsewhere_is_undone`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_counts.py::test_row_two_added_copies_folded_into_one_helper_stand` and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_counts.py::test_row_an_unreverted_fix_of_a_repeated_line_stands`

### DW-doctor-cursor-pilot-2026-11-30-3: hunk-survival exits 0 when it cannot evaluate

- source_spec: `_bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-38-1-the-cursor-pilot-s-four-warden-fixes.md`
  summary: An unresolvable base gives `hunk-survival-unevaluable: warn` with exit 0, so in the blocking Detectors step a checkout that loses its base passes silently.
  evidence: `pixi run --as-is -e pyforge-guild python -m pyforge.doctor.sources hunk-survival --base refs/heads/no-such-ref --head HEAD` exit 0 (re-run 2026-11-30); today `fetch-depth: 0` in `.github/workflows/detectors.yml` keeps the base resolvable.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py; .github/workflows/detectors.yml
  origin: warden Story 38.1's independent audit of the Cursor pilot, PR #2465 (2026-11-30), finding D3; report in the story spec's § Audit
  fix: make the blocking CI step fail on `hunk-survival-unevaluable` (a flag on the source, or the step reading the finding), keeping the advisory sweep's WARN.
  owner: doctor
  severity: low
  status: resolved
  resolution: 2026-12-02 — fixed: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py:968` turns the cannot-evaluate WARN, and the outer net's WARN for a gather that raised, into one FAIL `hunk-survival-unevaluable` with `unevaluable: true` under `--fail-unevaluable`, which `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__main__.py:333` accepts for `hunk-survival` only, and the blocking Detectors step (`.github/workflows/detectors.yml`) now passes it, while the advisory sweep and `hunk-survival-check` keep the WARN (doctor Story 78.2). Proved by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_counts.py::test_row_fail_unevaluable_fails_an_unresolvable_base`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_counts.py::test_row_fail_unevaluable_fails_the_blocking_steps_command_without_origin_main`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_counts.py::test_row_fail_unevaluable_fails_a_gather_that_raises` and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_counts.py::test_row_fail_unevaluable_is_refused_for_another_source`

### DW-doctor-cursor-pilot-2026-11-30-4: no gate holds a burn-down story to an independent audit before done

- source_spec: `_bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-38-1-the-cursor-pilot-s-four-warden-fixes.md`
  summary: Nothing stops a burn-down story from reaching `done` with an empty `## Audit` section, so the same-session-review failure class of PR #2460 stays a rule with no check.
  evidence: The gap analysis § 2 table lists same-session review as needing enforcement; Story 38.1's story spec carries an Audit table only because its own AC7 asks for one, and no source reads it.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/
  origin: warden Story 38.1's independent audit of the Cursor pilot, PR #2465 (2026-11-30), finding D4; report in the story spec's § Audit
  fix: a `story-status` or chain check that fails a story spec citing `docs/how-to/run-a-deferral-burn-down.md` when it reads `done` with an empty Audit table.
  owner: doctor
  severity: medium
  status: resolved
  resolution: 2026-12-02 — fixed: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/burn_down_audit.py::_gather` FAILs a tracked story spec whose frontmatter `context:` lists `docs/how-to/run-a-deferral-burn-down.md` when it reads `done` without an `## Audit` table holding a complete row, and a spec whose frontmatter cannot be read but whose text names that page; the new source `burn-down-audit` is registered (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/models.py::BURN_DOWN_AUDIT`), dispatched, in `detectors-ci` as `burn-down-audit-check` (`scripts/detectors.py::_DOCTOR_SOURCE_TASKS`), and its own blocking Detectors step re-runs it (doctor Story 78.3). Proved by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_burn_down_audit.py::test_row_a_done_burn_down_story_with_no_audit_section_fails`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_burn_down_audit.py::test_row_a_done_burn_down_story_whose_audit_table_has_no_complete_row_fails`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_burn_down_audit.py::test_row_a_burn_down_spec_whose_frontmatter_cannot_be_read_fails`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_burn_down_audit.py::test_row_a_complete_audit_and_the_stories_it_does_not_judge_pass`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_burn_down_audit.py::test_row_a_tree_with_no_tracked_story_spec_is_unevaluable` and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_burn_down_audit_detectors_row.py::test_row_detectors_ci_runs_burn_down_audit_as_its_own_row`
  resolution: 2026-12-02 — fixed: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/burn_down_audit.py::_audit_missing` counts a table row complete only when it fills every one of its header's cells and is not one more separator row, and `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/burn_down_audit.py::_gather` fails closed on a spec it cannot read, or cannot decode while it names the burn-down how-to, and reads past a byte-order mark or blank lines before the frontmatter; the status is read case-folded and a `context:` entry without its `./` or `#fragment` (doctor 78.3's independent review, M1, M2 and L1); the fix is this commit with 71ba0282ec, proved by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_burn_down_audit.py::test_row_a_done_burn_down_story_with_no_audit_section_fails`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_burn_down_audit.py::test_row_a_done_burn_down_story_whose_audit_table_has_no_complete_row_fails`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_burn_down_audit.py::test_row_a_burn_down_spec_whose_frontmatter_cannot_be_read_fails`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_burn_down_audit.py::test_row_a_complete_audit_and_the_stories_it_does_not_judge_pass`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_burn_down_audit.py::test_row_a_tree_with_no_tracked_story_spec_is_unevaluable` and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_burn_down_audit_detectors_row.py::test_row_detectors_ci_runs_burn_down_audit_as_its_own_row`

### DW-doctor-80-1-1: two more doctor greps can load a large ignored file whole

- source_spec: `_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-80-1-capability-effect-greps-only-the-python-files-it-counts.md`
  summary: Story 80.1 narrowed capability-effect's grep to Python files; two other greps keep the reach that loaded a gitignored 10 GB data file whole, about 9.3 GB per process.
  evidence: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:5921` (`_call_site_count`) runs `git grep -z -n -w -I --untracked --no-exclude-standard` over the whole repository when a ledger entry cites no path, and counts non-Python lines too, so the `.py` pathspec is not a drop-in fix there; `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hygiene.py:401` (`_grep_lines`) uses `-a` with an `--untracked --no-exclude-standard` fallback scope. `hygiene.py`'s `_grep_lines` is in `detectors-ci`: `bmad-output-hygiene` (`scripts/detectors.py:351`) reaches it through `_evaluate_station`, `_check_orphan_files` and `_inbound_reference_index`, and it opens ignored files only on its fallback scope, after the tracked-only grep raises `CliBridgeError` (`hygiene.py:401-410`). `chain.py`'s `_call_site_count` is not in `detectors-ci`, but fleet-picture runs `due-for-verification` hourly (`scripts/fleet_picture.py:691`) on the primary checkout, which holds the real 10 GB vdb (corrected by doctor Story 81.1, review finding L1); `python -m pyforge.doctor.sources due-for-verification --json` with `.claude/data/conda-forge-expert/vdb/data.vdb6` (10 GB) present peaked at 264 MB on 2026-11-30, because no live entry reached the whole-repository grep. `_grep_other_paths` (`hygiene.py:378`) has no caller.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py; src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hygiene.py
  origin: doctor Story 80.1's independent review (branch `claude/silly-lehmann-bba2a7`, 2026-11-30)
  fix: bound what each grep may open, for example an exclusion for `.claude/data/**` or the pathspec of the file kinds its count keeps, proved on a fixture holding a large ignored file; remove `_grep_other_paths` if it stays unused.
  owner: doctor
  severity: medium
  status: open

### DW-doctor-78-2: `ledger-regression` has the lost-base hole this story closes for `hunk-survival`: an unresolvable base or head is a cannot-evaluate WARN, which exits 0 in its blocking Detectors step.

- source_spec: `planning-artifacts/specs/spec-78-2-hunk-survival-counts-a-repeated-line-and-fails-closed-in-ci.md`
  summary: `ledger-regression` has the lost-base hole this story closes for `hunk-survival`: an unresolvable base or head is a cannot-evaluate WARN, which exits 0 in its blocking Detectors step.
  evidence: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py:513-532` returns one WARN for an unresolvable base (`:534-549` for head), and `.github/workflows/detectors.yml:297-298` runs the source bare in its blocking step (ruling 2026-09-14). This story makes `--fail-unevaluable` valid for `hunk-survival` only. The planner's call of 2026-11-30 (section 1 of the gap analysis, listed after ruling D35) keeps the hole out of this story. This deferral is its record, for a later Story to close.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py
  origin: spec-deferred a494a19f3cbc — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  owner: doctor
  severity: medium
  promoted: 2026-11-30 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-doctor-78-1: `hunk-survival-unbacked-fix` passes a planning-only `fixed:` line that names any commit that changed code, even one that never touched the row's `location:` paths.

- source_spec: `planning-artifacts/specs/spec-78-1-a-resolution-line-a-branch-writes-cites-only-what-exists.md`
  summary: `hunk-survival-unbacked-fix` passes a planning-only `fixed:` line that names any commit that changed code, even one that never touched the row's `location:` paths.
  evidence: CAP-102 (amended 2026-11-30) fails such a line only when it "names no commit that changed a file outside" the ledgers and planning files, and Story 78.1 builds exactly that rule (`hunk_survival.py`, `_judged_rows` and the new unbacked-fix check). Tying the named commit to the row's `location:` paths would amend CAP-102's text, which the Phase 3 review fixes of 2026-11-30 do not render (finding "Unbacked-fix accepts any code SHA" of the Fable review of `5018d3cb6f`). This deferral is its record, for a later Story to close.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py
  origin: spec-deferred 716c22509c9a — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  owner: doctor
  severity: low
  promoted: 2026-11-30 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-doctor-78-3: `burn-down-audit`'s blocking Detectors step fails open: with no tracked story spec, or a file list it cannot read, the source gives one `burn-down-audit-unevaluable` WARN, and a gather that raises gives `degrade_on_exception`'s WARN; each exits 0 in that step.

- source_spec: `planning-artifacts/specs/spec-78-3-a-burn-down-story-cannot-read-done-with-an-empty-audit.md`
  summary: `burn-down-audit`'s blocking Detectors step fails open: with no tracked story spec, or a file list it cannot read, the source gives one `burn-down-audit-unevaluable` WARN, and a gather that raises gives `degrade_on_exception`'s WARN; each exits 0 in that step.
  evidence: CAP-103 makes an absent subject the source's unevaluable WARN (AD-15), and Story 78.2 makes `--fail-unevaluable` valid for `hunk-survival` only (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__main__.py` validates the source-scoped flags). A gather that raises is the second path: `degrade_on_exception` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__init__.py:646`), which this source's gather calls as `hunk_survival`'s does, leaves one WARN with check `burn-down-audit` and evidence `{"exception": <class name>}`, read as a gather failure by `models.is_gather_failure`; Story 78.2 turns that WARN into a FAIL under `--fail-unevaluable` for `hunk-survival` only. The hole is latent: every Detectors checkout holds about 2,100 tracked story specs, and the source reads tracked files only. Widening the flag to this source would amend CAP-103's text and AD-15's clause, which the Phase 3 review fixes of 2026-11-30 do not render (the doctor section of the Fable review of `5018d3cb6f`, and M18 of its re-review of `ee376d331d`). This deferral is its record, for a later Story to close, beside `DW-doctor-78-2` (the same hole in `ledger-regression`).
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__main__.py
  origin: spec-deferred 2870d78d077f — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  owner: doctor
  severity: medium
  promoted: 2026-11-30 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-doctor-78-2-1: hunk-survival never reads a re-indented fix as undone

- source_spec: `_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-78-2-hunk-survival-counts-a-repeated-line-and-fails-closed-in-ci.md`
  summary: A hunk whose telling line, stripped, is both removed and added (a re-indent: a fix that wraps a call in `try:`/`except` or under an `if`, or the `\ No newline at end of file` pair) can never read undone, under the 2026-11-29 membership rule or Story 78.2's count rule, so a full revert of such a fix reads as "stands".
  evidence: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py::_undone`: rule (a) needs every telling added line gone, and rule (b) needs each added line's count to drop and each removed line's count to rise, which cannot both hold for one stripped text; the reviewer's in-process probe of a full revert of a try/except-wrapping fix gave `_undone(...) == False`. The class predates Story 78.2 (Story 77.2's floor).
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py
  origin: doctor Story 78.2's independent review (`review-78-2`, branch `claude/phase3-lane-doctor-456e8f`, 2026-12-02), finding L2; deferred under operator ruling D72
  fix: drop the stripped lines common to a hunk's removed and added lines from both telling sets before either rule runs, then replay `29ed526669..870b8c6437` and `29ed526669..3bc0160e1d` by id; the change amends CAP-102's survival clause.
  owner: doctor
  severity: low
  status: open

### DW-doctor-78-2-2: a worktree cannot run skf-update-skill headless

- source_spec: `_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-78-2-hunk-survival-counts-a-repeated-line-and-fails-closed-in-ci.md`
  summary: `skf-update-skill` halts at its init in a worktree, because the gitignored forger sidecar `_bmad/_memory/forger-sidecar/forge-tier.yaml` (and the forge-data provenance map of the active export) exist only in the primary checkout, so Story 78.2's 0.1.8 re-anchor was finished through the workflow's helpers instead of the workflow end to end.
  evidence: Story 78.2's Spec Change Log (the 0.1.8 re-anchor entry) records the halt (`init:forge-tier`, "no forge-tier.yaml; run setup first") and the helpers run in stage order; `.claude/skills/pyforge-doctor/0.1.8/pyforge-doctor/provenance-map.json` is the result, and doctor's `tests/meta/test_skf_domain_skill.py` passes on it.
  location: .claude/skills/pyforge-doctor/
  origin: doctor Story 78.2's independent review (`review-78-2`, branch `claude/phase3-lane-doctor-456e8f`, 2026-12-02), finding L3; deferred under operator ruling D72
  fix: document the trap where the skill re-anchor steps live (copy or link the forger sidecar into a worktree before a headless `skf-update-skill`), record it in team memory, and optionally re-run the workflow with the sidecar present to confirm the 0.1.8 output is byte-identical.
  owner: doctor
  severity: low
  status: open

### DW-doctor-78-2-3: hunk-survival reads each fix commit's post-image even when no hunk needs it

- source_spec: `_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-78-2-hunk-survival-counts-a-repeated-line-and-fails-closed-in-ci.md`
  summary: `_Repo.reverted` reads the fix commit's post-image with `git show` for every changed text file it judges, even when every hunk's lines still stand, and `_undone` rebuilds the stripped head and post-image lists for each hunk that reaches the count rule, so each such hunk costs O(n) plus O(k·n) for its counts.
  evidence: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py::reverted` reads the post-image before any hunk is judged; the reviewer measured the audited replay `29ed526669..3bc0160e1d` at about 16.2 s against 14.2 s before Story 78.2 (+14%, noisy).
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py
  origin: doctor Story 78.2's independent review (`review-78-2`, branch `claude/phase3-lane-doctor-456e8f`, 2026-12-02), finding L4; deferred under operator ruling D72
  fix: read the post-image lazily, only when a hunk's `left` lines no longer read contiguous, and build one stripped `Counter` per file for head and for the post-image.
  owner: doctor
  severity: low
  status: open

### DW-doctor-78-3-1: burn-down-audit reads a table or heading inside Markdown code, and counts N/A or an en dash as filled

- source_spec: `_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-78-3-a-burn-down-story-cannot-read-done-with-an-empty-audit.md`
  summary: `burn-down-audit`'s Audit reader does not model Markdown code: an `## Audit` heading and a complete example table inside a fenced code block pass a `done` spec with no real audit, a fenced `## Audit` placed before the real section fails a spec whose audit is complete, and a table in a four-space indented code block counts. Only `-`, `—`, `TBD` and `TODO` read as empty, so `N/A`, `?` and an en dash read as filled.
  evidence: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/burn_down_audit.py::_audit_section` matches the first `## Audit` line and `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/burn_down_audit.py::_audit_missing` reads every pipe-led line of the section, neither skipping fenced or indented code; the reviewer's probes at `71ba0282ec` show each effect. No tracked burn-down spec has such a section today (warden Story 38.1 is the one burn-down story).
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/burn_down_audit.py
  origin: doctor Story 78.3's independent review (`review-78-3`, branch `claude/phase3-lane-doctor-456e8f`, 2026-12-02), finding L2 (the separator-row part landed as a review follow-up); deferred under operator ruling D72
  fix: skip fenced and indented code in both readers, and decide (a CAP-103 reading, recorded in the Spec's memlog) whether `N/A`, `?` and an en dash are placeholders.
  owner: doctor
  severity: low
  status: open

### DW-doctor-78-3-2: the 78.x per-hunk AC predicates print uncovered: [] for an unpinned name-error hunk

- source_spec: `_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-78-3-a-burn-down-story-cannot-read-done-with-an-empty-audit.md`
  summary: The AC predicate of doctor Stories 78.2 (AC10) and 78.3 (AC9) collects uncovered hunks by `why == 'name-error'`, but prove-row writes `why: 'name-error, uncovered'` on the hunk it unpins, so the predicate prints `uncovered: []` while it exits 1; the exit code is right and the printed list misleads.
  evidence: Story 78.3's AC9 run at `71ba0282ec` printed `uncovered: []` and exited 1 on `sources/__main__.py @@ -54` (`name-error, uncovered`); `src/shared/packages/pyforge-steward/src/pyforge/steward/prove_row.py::_judge_hunks` sets that `why`.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/
  origin: doctor Story 78.3's independent review (`review-78-3`, branch `claude/phase3-lane-doctor-456e8f`, 2026-12-02), finding L5; deferred under operator ruling D72
  fix: match `why` by prefix (`startswith('name-error')`) in the story specs' predicates at their next re-derive, or print the unpinned hunks' `why` beside the list.
  owner: doctor
  severity: low
  status: open

### DW-doctor-phase3b-review-2026-12-02-1: fleet_scan dates a memlog's contract lines by UTC blame but every other artifact by the author's local date

- source_spec: `_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/SPEC.md` (CAP-20, the sweep detector)
  summary: `scripts/fleet_scan.py`'s `_build_git_index` reads `%ad --date=short` (the author's local date), while `_git_blame_line_dates` reads committer time as UTC. Once a memlog's last entry is bookkeeping (a Surface reconcile), its spec stage is dated by the UTC clock, so an evening commit in a timezone behind UTC dates the spec a day later than its PRD's frontmatter, and appending one bookkeeping line switches which clock is used.
  evidence: the Phase 3b full preflight at `e9fff83fc2` (2026-12-02 CST) red `chain_currency_sweep_check` for steward and scribe: spec `at 2026-12-03` (blame of `2c5da71573` and `a58a92e233`, committed 21:10 and 21:38 CST) against PRDs dated 2026-11-30; `scripts/fleet_scan.py:1620` and `:1730`.
  location: scripts/fleet_scan.py
  origin: the Phase 3b final integration review (`final-review-3b.md` in the Phase 3 side-session notes, 2026-12-02), finding L2; deferred under operator ruling D72
  fix: read both clocks the same way (UTC for both, or `%cs`/the author's local date for both) and add a test with a commit time that crosses UTC midnight.
  owner: doctor
  severity: low
  status: open

### DW-doctor-83-1: The adapter joins an entry to its story file and plan itself, repeating the rule `pyforge.core.ticket_tree` applies (a story file by its frontmatter `id`; a plan by its `ticket`, the id or the story file's name), because core's `TicketRow` carries no path. Core's `TicketRow` gains `story` and `plan` path fields in marshal's fix lane; Story 83.2 switches the adapter to them and drops this join.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-a-fixture-ticket-tree-the-store-adapter-and-a-gu-plan.md`
  summary: The adapter joins an entry to its story file and plan itself, repeating the rule `pyforge.core.ticket_tree` applies (a story file by its frontmatter `id`; a plan by its `ticket`, the id or the story file's name), because core's `TicketRow` carries no path. Core's `TicketRow` gains `story` and `plan` path fields in marshal's fix lane; Story 83.2 switches the adapter to them and drops this join.
  evidence: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py` `_leaf_files` repeats the join of `src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py` `_read_folder`.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:325
  origin: spec-deferred f57c2767eecb — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: the adapter no longer joins a story file or plan itself; it hands the row core's reader joins, `row.story` and `row.plan` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:515-516`, doctor Story 83.2; read 2026-12-18)

### DW-doctor-83-1-2: Steward's trigger-map meta-test fails four tests on this lane's last tree, none naming a Doctor file: a herald declaration of a v6 case-list path that no longer exists, two `_bmad/method/scripts` reads (core's ticket-tree test and the testing kit's script test) that fire no job, a core declaration of a v6 measure-catalog path with no tracked representative, and the marshal mutation premise on `_bmad-output/projects/*/planning-artifacts`. Not run on the start commit; the four belong to the lanes... [truncated, 523 chars total]

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-a-fixture-ticket-tree-the-store-adapter-and-a-gu-plan.md`
  summary: Steward's trigger-map meta-test fails four tests on this lane's last tree, none naming a Doctor file: a herald declaration of a v6 case-list path that no longer exists, two `_bmad/method/scripts` reads (core's ticket-tree test and the testing kit's script test) that fire no job, a core declaration of a v6 measure-catalog path with no tracked representative, and the marshal mutation premise on `_bmad-output/projects/*/planning-artifacts`. Not run on the start commit; the four belong to the lanes... [truncated, 523 chars total]
  evidence: `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py` run in `-e pyforge-steward` on `a0462c2adf`'s tree: exit 1, 4 failed and 63 passed; the herald row names `_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-foundry-regenerate-not-fold/case-list.md`.
  location: src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py:2460
  origin: spec-deferred 0e1cc1561c0e — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: steward's trigger-map meta-test is green on the merged tree: `pixi run --frozen -e pyforge-guild python -m pytest -q src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py` exits 0, 69 passed, on 2026-12-18 (read on this lane)

### DW-doctor-83-1-3: `status=statuses.get(ref, "planned")` (`sources/store.py` line 390) hides an entry the core reader did not list: an entry in a folder not named `epic-*`, or in a `tickets.toml` with no `[[epic]]` table (`_breakdown` returns no table at line 289), reads `planned` and is not reported.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-a-fixture-ticket-tree-the-store-adapter-and-a-gu-plan.md`
  summary: `status=statuses.get(ref, "planned")` (`sources/store.py` line 390) hides an entry the core reader did not list: an entry in a folder not named `epic-*`, or in a `tickets.toml` with no `[[epic]]` table (`_breakdown` returns no table at line 289), reads `planned` and is not reported.
  evidence: 2026-12-12, the separate review of Story 83.1. Owner: doctor Story 83.2.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:390
  origin: spec-deferred bcefe293ee95 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: an entry core's reader gives no row now raises `StoreUnavailable` instead of reading `planned` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:511-514`, doctor Story 83.2), held by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py::test_an_entry_core_s_reader_does_not_read_is_unavailable_not_planned` (read 2026-12-18)

### DW-doctor-83-1-4: `initiatives()` (`sources/store.py` line 173) silently drops an initiative whose folder is missing or is a file.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-a-fixture-ticket-tree-the-store-adapter-and-a-gu-plan.md`
  summary: `initiatives()` (`sources/store.py` line 173) silently drops an initiative whose folder is missing or is a file.
  evidence: 2026-12-12, the separate review of Story 83.1. Owner: doctor Story 83.2.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:173
  origin: spec-deferred 966d2a771038 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: `initiatives()` raises `StoreUnavailable` when the program's `tickets.toml` lists an initiative whose folder is missing or is no folder (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:260`, doctor Story 83.2), held by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py::test_an_initiative_the_program_lists_whose_folder_is_missing_is_unavailable` (read 2026-12-18)

### DW-doctor-83-1-5: `entries()` (`sources/store.py` lines 366 to 369) catches only `TicketTreeError`, so invalid UTF-8 or a file with no read permission escapes as a raw exception and not as `StoreUnavailable`.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-a-fixture-ticket-tree-the-store-adapter-and-a-gu-plan.md`
  summary: `entries()` (`sources/store.py` lines 366 to 369) catches only `TicketTreeError`, so invalid UTF-8 or a file with no read permission escapes as a raw exception and not as `StoreUnavailable`.
  evidence: 2026-12-12, the separate review of Story 83.1. Owner: doctor Story 83.2.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:366
  origin: spec-deferred 74e538aedf7e — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: `_rows` now catches `OSError` and `ValueError` (a `UnicodeDecodeError` is one) beside `TicketTreeError` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:466-467`), and `_read_text` does the same (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:283-284`), held by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py::test_an_epic_breakdown_that_is_not_utf8_is_unavailable_to_entries` (read 2026-12-18)

### DW-doctor-83-1-6: `tests/meta/test_source_independence.py` (lines 398 to 404) sees only `ticket_tree.<name>` attribute use, so an aliased import of a call that runs the ticket script passes.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-a-fixture-ticket-tree-the-store-adapter-and-a-gu-plan.md`
  summary: `tests/meta/test_source_independence.py` (lines 398 to 404) sees only `ticket_tree.<name>` attribute use, so an aliased import of a call that runs the ticket script passes.
  evidence: 2026-12-12, the separate review of Story 83.1. Owner: doctor Story 83.2.
  location: src/shared/packages/pyforge-doctor/tests/meta/test_source_independence.py:398
  origin: spec-deferred f9fc765a8f71 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: `_ticket_tree_names` reads a name imported from the module, an aliased binding and the dotted path (`src/shared/packages/pyforge-doctor/tests/meta/test_source_independence.py:417`, doctor Story 83.2), held by `src/shared/packages/pyforge-doctor/tests/meta/test_source_independence.py::test_the_adapter_check_sees_every_binding_of_the_ticket_tree` (read 2026-12-18)

### DW-doctor-83-1-7: The adapter's requirement grammar (`sources/store.py` lines 58 to 61, and its reader at lines 225 to 253) differs from `tickets.py` on numbered items, table rows, the dash separator, lower-case ids and ids in HTML comments.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-a-fixture-ticket-tree-the-store-adapter-and-a-gu-plan.md`
  summary: The adapter's requirement grammar (`sources/store.py` lines 58 to 61, and its reader at lines 225 to 253) differs from `tickets.py` on numbered items, table rows, the dash separator, lower-case ids and ids in HTML comments.
  evidence: 2026-12-12, the separate review of Story 83.1. Owner: doctor Story 83.3, which decides whether the adapter's requirement grammar follows `tickets.py` (the lead session's decision of 2026-12-12).
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:58
  origin: spec-deferred cc758831541c — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: the adapter follows `tickets.py` on every shape the row names, a numbered item, a table row, the dash separator, a lower-case id and an id in an HTML comment (doctor Story 83.3, held by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py::test_a_requirement_line_is_read_by_the_grammar_tickets_py_declares`), its id and separator patterns equal the script's (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:122` and `_bmad/method/scripts/tickets.py:91`), and the two shapes left are fixed here as DW-doctor-83-3-5 and DW-doctor-83-3-6

### DW-doctor-83-1-8: The fixture program holds one epic (`tests/fixtures/ticket_tree/program.py` from line 75), so the order of epics is not pinned (`sources/store.py` lines 306 and 365), and no test covers the stem join at line 350 or the "capabilities matrix" section name at line 55.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-a-fixture-ticket-tree-the-store-adapter-and-a-gu-plan.md`
  summary: The fixture program holds one epic (`tests/fixtures/ticket_tree/program.py` from line 75), so the order of epics is not pinned (`sources/store.py` lines 306 and 365), and no test covers the stem join at line 350 or the "capabilities matrix" section name at line 55.
  evidence: 2026-12-12, the separate review of Story 83.1. Owner: doctor Story 83.2.
  location: src/shared/packages/pyforge-doctor/tests/fixtures/ticket_tree/program.py:75
  origin: spec-deferred 9940c75f9539 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — test-only fix: the three gaps are held: the epic order by the fixture's second epic, listed after the first and sorting before it (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py::test_the_epics_and_their_entries_come_in_the_order_tickets_toml_lists_them`), the stem join by core's reader (`row.plan`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:515-516`, held by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py::test_the_plan_is_the_one_core_s_reader_joins`), and the `capabilities matrix` section name (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:115`) by the test this Story adds, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py::test_a_capabilities_matrix_section_is_a_requirement_section`, red with the name removed

### DW-doctor-83-1-9: A baseline row that counts more constants than its file holds (a row of 2 against a file with 1: partial staleness) has no test (`tests/meta/test_no_source_reads_a_retired_planning_path.py` line 165).

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-a-fixture-ticket-tree-the-store-adapter-and-a-gu-plan.md`
  summary: A baseline row that counts more constants than its file holds (a row of 2 against a file with 1: partial staleness) has no test (`tests/meta/test_no_source_reads_a_retired_planning_path.py` line 165).
  evidence: 2026-12-12, the separate review of Story 83.1. Owner: doctor Story 83.2.
  location: src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py:165
  origin: spec-deferred fec5670c806c — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: a row that counts more constants than its file holds fails as stale, held by `src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py::test_a_row_that_counts_more_than_its_file_holds_fails` (`src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py:439`, doctor Story 83.2; read 2026-12-18)

### DW-doctor-83-1-10: The guard misses glob and split spellings of a retired literal: `pa.glob("epics*.md")` at `sources/board.py` line 651 and at `sources/deps.py` line 174.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-a-fixture-ticket-tree-the-store-adapter-and-a-gu-plan.md`
  summary: The guard misses glob and split spellings of a retired literal: `pa.glob("epics*.md")` at `sources/board.py` line 651 and at `sources/deps.py` line 174.
  evidence: 2026-12-12, the separate review of Story 83.1. Owner: doctor Story 83.12, which decides whether the guard also reads glob and split spellings (the lead session's decision of 2026-12-12).
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:651
  origin: spec-deferred 39ce160fc21d — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: the guard reads glob and split spellings (`src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py:201`, `_split_spellings`, and the glob rule at line 115, doctor Story 83.12), held by `src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py::test_a_glob_or_split_spelling_fails_naming_file_and_line` (read 2026-12-18)

### DW-doctor-83-1-11: `_CONTRACT` in `tests/meta/test_public_contract.py` (line 83) names the v6 contract path, so the three rows this Story added to `contract.md` (landed as `7169539bb8`) are held by no test until Story 83.12 points the test at the converted contract.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-a-fixture-ticket-tree-the-store-adapter-and-a-gu-plan.md`
  summary: `_CONTRACT` in `tests/meta/test_public_contract.py` (line 83) names the v6 contract path, so the three rows this Story added to `contract.md` (landed as `7169539bb8`) are held by no test until Story 83.12 points the test at the converted contract.
  evidence: 2026-12-12, the separate review of Story 83.1. Owner: doctor Story 83.12, which makes the public-contract test read the contract at its v7 place (the lead session's decision of 2026-12-12).
  location: src/shared/packages/pyforge-doctor/tests/meta/test_public_contract.py:83
  origin: spec-deferred b15c0f798275 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: `_CONTRACT` names the converted contract, `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md` (`src/shared/packages/pyforge-doctor/tests/meta/test_public_contract.py:83`, doctor Story 83.12), and the public-contract test passes on it (read 2026-12-18; `pixi run --frozen -e pyforge-doctor python -m pytest -q src/shared/packages/pyforge-doctor/tests/meta/test_public_contract.py` exits 0)

### DW-doctor-83-13: 124 of the 125 `(question)` and `(open)` entries in the nine initiative memlogs have no decision that names them, so each of the nine initiatives now carries one `status-body-open-questions` WARN (none of the nine tickets declares `open_questions`). Each question is closed by a decision that names it, or declared in its ticket's `open_questions`, through `bmad-agent-po` (ruling (n)), by the station that owns the Spec; the Story closes none.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-a-memlog-question-closes-only-on-a-decision-that-plan.md`
  summary: 124 of the 125 `(question)` and `(open)` entries in the nine initiative memlogs have no decision that names them, so each of the nine initiatives now carries one `status-body-open-questions` WARN (none of the nine tickets declares `open_questions`). Each question is closed by a decision that names it, or declared in its ticket's `open_questions`, through `bmad-agent-po` (ruling (n)), by the station that owns the Spec; the Story closes none.
  evidence: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/status_body_consistency.py` as built here, run on the real tree: atlas 6, doctor 8 entries (14 questions counting items), guild 13, herald 11, marshal 33, mason 17 (19), scribe 11 (12), steward 22, warden 3. The lines are listed under Result; the opening words that name each one are in the lane's scratch folder, `t83-13/reopened.md`. The check exits 0 (a WARN moves no exit code).
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md:59
  origin: spec-deferred ab7eb865e60f — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-doctor-83-13-2: The how-to page for the detectors does not tell an operator how a decision closes a memlog question: by quoting the question's opening words (its first six, lengthened while another question opens with them), and item by item for a numbered entry.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-a-memlog-question-closes-only-on-a-decision-that-plan.md`
  summary: The how-to page for the detectors does not tell an operator how a decision closes a memlog question: by quoting the question's opening words (its first six, lengthened while another question opens with them), and item by item for a numbered entry.
  evidence: `docs/how-to/run-and-understand-detectors.md` is on Story 83.12's Surface and says nothing of the rule; without it a decision written as before (`KEEP guild`) leaves its question open and the WARN stands.
  location: docs/how-to/run-and-understand-detectors.md:1
  origin: spec-deferred 663b3082462f — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: the page now tells an operator how a decision closes a memlog question, by quoting its first six opening words (lengthened while another open question opens with them) and, for a numbered entry, naming the item's marker outside the quote (`docs/how-to/run-and-understand-detectors.md:115`, its § Open questions on a memlog); this lane added one clause for DW-doctor-83-13-3's case, a marker the question opens with (`docs/how-to/run-and-understand-detectors.md:121`)

### DW-doctor-83-13-3: A decision that quotes the opening of an entry which itself starts with an item marker can close that item: the marker is searched outside the quoted name, and an entry that starts with its own marker has none outside it

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-a-memlog-question-closes-only-on-a-decision-that-plan.md`
  summary: A decision that quotes the opening of an entry which itself starts with an item marker can close that item: the marker is searched outside the quoted name, and an entry that starts with its own marker has none outside it
  evidence: 2026-12-12, the narrow re-review of the three fixes of Story 83.13. `_outside_name` in `status_body_consistency.py` (line 501) strips the quoted name before the marker is searched; the re-review found no such entry among the 133 unclosed questions of the nine real memlogs (0 of 133). The builder of the fixes named the same case as unhandled. No owner is named.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/status_body_consistency.py:501
  origin: spec-deferred b30a3b9bb55c — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — fixed: when an entry opens with its own item marker, `_outside_name` blanks that marker written just before a quote of the entry's opening, so a decision that quotes the opening with it no longer closes that item, while a marker the decision names itself still does (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/status_body_consistency.py:503`); proved by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_open_questions.py::test_the_marker_an_entry_opens_with_is_its_own_when_a_decision_quotes_it`

### DW-doctor-83-2: board.py keeps `_canonical_epics`, and with it two retired planning literals, for its two readers outside the chain-completeness gather; the guard's baseline keeps board.py's `planning-artifacts` and `epics.md` rows at 1

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-chain-completeness-and-forward-dependency-judge-plan.md`
  summary: board.py keeps `_canonical_epics`, and with it two retired planning literals, for its two readers outside the chain-completeness gather; the guard's baseline keeps board.py's `planning-artifacts` and `epics.md` rows at 1
  evidence: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py` imports `_canonical_epics` (Story 83.3 moves that module) and `scripts/flag_inventory.py` binds it in `JOIN_NAMES`; no INV of `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py` reads it after Story 83.2
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:382
  origin: spec-deferred 971ed8c1541e — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: `_canonical_epics` is gone from `sources/board.py` (`git grep -n _canonical_epics -- src scripts` names only a docstring, `src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py:26`), and the guard's baseline holds no `board.py` row (`src/shared/packages/pyforge-doctor/tests/meta/retired_planning_path_baseline.json:4`; read 2026-12-18)

### DW-doctor-83-2-2: conda-forge-expert's forward-dependency meta-test still reads the v6 Deps grammar and the live tree's forward-dependency verdict: two tests call the removed `find_epics_files`, and one asserts no FAIL on the live tree, which the converted tree's four same-epic forward waits red

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-chain-completeness-and-forward-dependency-judge-plan.md`
  summary: conda-forge-expert's forward-dependency meta-test still reads the v6 Deps grammar and the live tree's forward-dependency verdict: two tests call the removed `find_epics_files`, and one asserts no FAIL on the live tree, which the converted tree's four same-epic forward waits red
  evidence: `.agents/skills/conda-forge-expert/tests/meta/test_forward_dependency_check.py` calls `fdc.find_epics_files` at lines 131 and 143 (both red at the start on the v6 path, `AttributeError` now) and asserts no FAIL at line 101; `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/deps.py` keeps the v6 grammar it pins until it moves
  location: .agents/skills/conda-forge-expert/tests/meta/test_forward_dependency_check.py:101
  origin: spec-deferred 7f290d3c6673 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: conda-forge-expert's forward-dependency meta-test no longer calls `find_epics_files` (its docstring says it went, `.agents/skills/conda-forge-expert/tests/meta/test_forward_dependency_check.py:26`) and `pixi run --frozen -e pyforge-guild python -m pytest -q .agents/skills/conda-forge-expert/tests/meta/test_forward_dependency_check.py` exits 0, 32 passed (read 2026-12-18)

### DW-doctor-83-2-3: forward-dependency does not read the three tree flags of `tickets.py status` (`unpinned_after`, `undeclared_after`, `order_conflict`) that the Story's When names; it judges the entries' waits itself

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-chain-completeness-and-forward-dependency-judge-plan.md`
  summary: forward-dependency does not read the three tree flags of `tickets.py status` (`unpinned_after`, `undeclared_after`, `order_conflict`) that the Story's When names; it judges the entries' waits itself
  evidence: `_bmad/method/scripts/tickets.py` `status` took 5.4 s (doctor), 7.9 s (steward) and 8.6 s (marshal) per initiative through `uv run` on 2026-12-16, against the five-second pre-flight budget, and `src/shared/packages/pyforge-doctor/src/pyforge/doctor/cli_bridge.py` is Doctor's one subprocess site (AD-5); `undeclared_after` is non-empty on every station of the converted tree (no epic declares an `after`). Proposed home: Story 83.11's `ticket-trace`, which runs the script through `cli_bridge`
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/deps.py:319
  origin: spec-deferred a677022d1845 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: the three tree flags are read in the row's proposed home, doctor Story 83.11's `ticket-trace`, which runs the script through `cli_bridge` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py:373` to line 379), and forward-dependency's docstring records the split and its five-second reason (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/deps.py:33`; read 2026-12-18)

### DW-doctor-83-2-4: Doctor's public-contract meta-test reads the v6 contract path, and pointed at the moved contract it finds two rows no Story 83.2 code adds

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-chain-completeness-and-forward-dependency-judge-plan.md`
  summary: Doctor's public-contract meta-test reads the v6 contract path, and pointed at the moved contract it finds two rows no Story 83.2 code adds
  evidence: `src/shared/packages/pyforge-doctor/tests/meta/test_public_contract.py` line 83 names `_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/contract.md` (its 88 live ids error at the start and at the end); a scratch copy pointed at the initiative's `contract.md` passes 98 of 100, missing `pyforge.core.planning_store` in § Bridges and import closure and `sources/chain.py | unevaluable | finding.check` in § Computed check sites, both from earlier Stories; this Story's check-code and Reads rows pass
  location: src/shared/packages/pyforge-doctor/tests/meta/test_public_contract.py:83
  origin: spec-deferred 02b9cbfb781a — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: the public-contract test reads the moved contract (`src/shared/packages/pyforge-doctor/tests/meta/test_public_contract.py:83`) and the two missing rows are in it: `pyforge.core` with `planning_store` in § Bridges (`_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md:401`) and `sources/chain.py | unevaluable | finding.check` (`_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md:356`); the test exits 0 (read 2026-12-18)

### DW-doctor-83-2-5: `_cited_cap_ids_by_spec` stays live in board.py for `capability_effect`, though the tests that pinned it went with the INV-A code they judged, so the helper that scopes a `CAP-<n>` citation to the Spec it belongs to has no test

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-chain-completeness-and-forward-dependency-judge-plan.md`
  summary: `_cited_cap_ids_by_spec` stays live in board.py for `capability_effect`, though the tests that pinned it went with the INV-A code they judged, so the helper that scopes a `CAP-<n>` citation to the Spec it belongs to has no test
  evidence: 2026-12-12, the separate review of Story 83.2. `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py` line 888 calls it, and no test file names it now. Owner: doctor Story 83.3, which moves `capability_effect`: restate about six of the retired tests or delete the helper with the move.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:206
  origin: spec-deferred ad5fa33559cd — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — fixed: `_cited_cap_ids_by_spec` had no caller left (`capability_effect` reads prefixed covers verbatim since doctor Story 83.15), so it is deleted with the v6 parsers only it reached, `_spec_slug_anchor_pattern`, `_expand_cap_token` and `_CAP_CITATION_RE`, and the `bisect` import only they used (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:115`), rather than restating tests for dead code; proved by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_completeness.py::test_board_keeps_no_v6_citation_parser`

### DW-doctor-83-2-6: The branch of `gather_chain_completeness` for a store that holds no initiative (`held == 0`, one cannot-evaluate WARN) is reached by no test

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-chain-completeness-and-forward-dependency-judge-plan.md`
  summary: The branch of `gather_chain_completeness` for a store that holds no initiative (`held == 0`, one cannot-evaluate WARN) is reached by no test
  evidence: 2026-12-12, the separate review of Story 83.2. `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py` `gather_chain_completeness` returns the `store.unevaluable` WARN there; no test builds a tree with no initiative. No owner is named.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:1141
  origin: spec-deferred 5f4532db5f90 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — test-only fix: the `held == 0` branch of `gather_chain_completeness` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:866`) is reached by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_completeness.py::test_a_store_that_holds_no_initiative_is_one_unevaluable_warn_never_an_ok`, a program `tickets/` folder with no initiative in it; red with the branch disabled

### DW-doctor-83-2-7: `test_live_tree_reports_zero_spec_status_missing` can no longer fail: chain-completeness stopped emitting `spec-status-missing` when the ticket tree kept no Spec status

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-chain-completeness-and-forward-dependency-judge-plan.md`
  summary: `test_live_tree_reports_zero_spec_status_missing` can no longer fail: chain-completeness stopped emitting `spec-status-missing` when the ticket tree kept no Spec status
  evidence: 2026-12-12, the separate review of Story 83.2. `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_board.py` filters the findings for a check code the source no longer emits. The review's remedy: delete it, or assert that the three retired codes are never emitted. No owner is named.
  location: src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_board.py:64
  origin: spec-deferred 2aa1cbe928de — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — test-only fix: the live test that could no longer fail is restated, as the review proposed, to assert that chain-completeness emits none of the three retired Spec-status codes (`src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_board.py:65`): `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_board.py::test_live_tree_reports_none_of_the_retired_spec_status_codes`; red with a retired code planted

### DW-doctor-83-2-8: The store adapter reads each initiative's tickets twice per chain-completeness run, once in `entries()` and once in `unjoined_plans()`, each through `_rows`, which runs core's `read_statuses`; the run takes about 14 s against 1 s for the v6 source

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-chain-completeness-and-forward-dependency-judge-plan.md`
  summary: The store adapter reads each initiative's tickets twice per chain-completeness run, once in `entries()` and once in `unjoined_plans()`, each through `_rows`, which runs core's `read_statuses`; the run takes about 14 s against 1 s for the v6 source
  evidence: 2026-12-12, the separate review of Story 83.2. `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py` `_rows` is called at lines 394 and 432; the review's remedy is to cache the rows per initiative and run. No owner is named.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:366
  origin: spec-deferred 372cebb8d597 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — fixed: chain-completeness reads each initiative's tickets once: `ticket_rows` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:471`) hands core's rows to both `entries` and `unjoined_plans` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:234`), so `read_statuses` runs once per initiative, not twice, and every initiative still reads (no `chain-completeness-unevaluable`); the run measured 5.2 s against 5.6 to 5.9 s before on 2026-12-18 (the review's 14 s fell with later Stories); proved by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_completeness.py::test_each_initiative_s_tickets_are_read_once_per_run`

### DW-doctor-83-2-9: The independence meta-test misses a use of the ticket reader bound as `from pyforge import core` and read as `core.ticket_tree.<name>`

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-chain-completeness-and-forward-dependency-judge-plan.md`
  summary: The independence meta-test misses a use of the ticket reader bound as `from pyforge import core` and read as `core.ticket_tree.<name>`
  evidence: 2026-12-12, the separate review of Story 83.2. `src/shared/packages/pyforge-doctor/tests/meta/test_source_independence.py` `_ticket_tree_names` binds `from pyforge.core import ticket_tree` (line 427) and the dotted path `pyforge.core.ticket_tree` (line 445), and nothing binds `core` itself. No owner is named.
  location: src/shared/packages/pyforge-doctor/tests/meta/test_source_independence.py:427
  origin: spec-deferred 97e0234c8c33 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — test-only fix: the independence meta-test's `_ticket_tree_names` also reads a name the `pyforge.core` package is bound to (`from pyforge import core`, `... as c`, `import pyforge.core as pc`) and `<name>.ticket_tree.<attr>` through it (`src/shared/packages/pyforge-doctor/tests/meta/test_source_independence.py:457`), held by three new cases of `src/shared/packages/pyforge-doctor/tests/meta/test_source_independence.py::test_the_adapter_check_sees_every_binding_of_the_ticket_tree`, red before the helper changed

### DW-doctor-83-2-10: The descriptions of the `forward-dependency-check` and `chain-completeness-check` tasks, their rows in the pixi tasks page and a sentence of the initiative ticket still describe the v6 readers: a story's `**Deps:**` prose, a Spec registered in `DEFERRED_SPECS`, `epics.md` story ids against the tracked ledger's keys

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-chain-completeness-and-forward-dependency-judge-plan.md`
  summary: The descriptions of the `forward-dependency-check` and `chain-completeness-check` tasks, their rows in the pixi tasks page and a sentence of the initiative ticket still describe the v6 readers: a story's `**Deps:**` prose, a Spec registered in `DEFERRED_SPECS`, `epics.md` story ids against the tracked ledger's keys
  evidence: 2026-12-12, the separate review of Story 83.2. `pixi.toml` lines 1644 (forward-dependency-check) and 1724 (chain-completeness-check), `docs/how-to/pixi-tasks.md` lines 165 and 205 (the generated rows) and `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md` line 233 (an Assumption that names `DEFERRED_SPECS`); the review gave the lines as 1640, 1720, 165, 205 and 233 before the wave's later landings moved the first two. No owner is named.
  location: pixi.toml:1724
  origin: spec-deferred 8c19fc48d744 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — shared files: `chain-completeness-check` now reads the ticket tree (`pixi.toml:1734`), but `forward-dependency-check` still describes the v6 `**Deps:**` prose and the sprint ledger (`pixi.toml:1646`), `docs/how-to/pixi-tasks.md` is generated from it, and the initiative's Assumption still names `DEFERRED_SPECS` (`_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md:233`, the rewrite lane's file); the description is proposed to the lead

### DW-doctor-83-7: On the converted tree `deferred-work-check` exits 2 with 213 `spec-frontmatter-only-deferral` FAILs: 206 deferrals of plans the wave builds wrote after the conversion, which no intake run has carried yet; 4 of converted plans never carried (marshal 139.1, 3; marshal 139.3, 1); and 3 whose summary the fold's repair rewrote in the plan and the row alike, so the plan's fingerprint no longer matches the row's `origin: spec-deferred` line (doctor DW-FU-23-6-2 and DW-FU-30-3, steward DW-FU-62-1-2). Th... [truncated, 581 chars total]

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-deferred-work-is-read-from-a-plan-s-deferred-lis-plan.md`
  summary: On the converted tree `deferred-work-check` exits 2 with 213 `spec-frontmatter-only-deferral` FAILs: 206 deferrals of plans the wave builds wrote after the conversion, which no intake run has carried yet; 4 of converted plans never carried (marshal 139.1, 3; marshal 139.3, 1); and 3 whose summary the fold's repair rewrote in the plan and the row alike, so the plan's fingerprint no longer matches the row's `origin: spec-deferred` line (doctor DW-FU-23-6-2 and DW-FU-30-3, steward DW-FU-62-1-2). Th... [truncated, 581 chars total]
  evidence: `python -m pyforge.doctor.sources deferred-work` in `-e pyforge-guild` at `6b0a8c7d73`: exit 2, 213 lines, every one `spec-frontmatter-only-deferral`; every other deferred-work check passes.
  location: scripts/deferred_work_intake.py:68
  origin: spec-deferred ec06b5ebed06 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: high
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: the 213 `spec-frontmatter-only-deferral` FAILs are gone; the intake runs of 2026-12-17 carried the plans' deferrals into the ledgers (the rows' `promoted: 2026-12-17` lines), and `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources deferred-work` exits 0 on 2026-12-18 (read on this lane; the intake's per-project loop is `scripts/deferred_work_intake.py:68`)

### DW-doctor-83-7-2: The fold (1030de6cba) and its repair (99f034b36b) rewrote the summary of 8 ledger rows (doctor DW-FU-23-6-2 and DW-FU-30-3, herald DW-herald-59-6 and DW-herald-50-3-2, marshal DW-AUD-2026-07-31-1, steward DW-FU-8-1-7, DW-VOCAB-2026-09-14-14 and DW-FU-62-1-2), so their fingerprints moved, against the Story's premise that none does; ids and open counts are unchanged.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-deferred-work-is-read-from-a-plan-s-deferred-lis-plan.md`
  summary: The fold (1030de6cba) and its repair (99f034b36b) rewrote the summary of 8 ledger rows (doctor DW-FU-23-6-2 and DW-FU-30-3, herald DW-herald-59-6 and DW-herald-50-3-2, marshal DW-AUD-2026-07-31-1, steward DW-FU-8-1-7, DW-VOCAB-2026-09-14-14 and DW-FU-62-1-2), so their fingerprints moved, against the Story's premise that none does; ids and open counts are unchanged.
  evidence: Each row's `summary:` lines at `fa49527c64^` (the v6 path) differ from the lane head (the initiative path); the eight ledgers hold 2486 ids, 930 open, at both.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:3929
  origin: spec-deferred 6083b8e66549 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: the moved fingerprints no longer leave a deferral untwinned: every plan deferral of doctor (153), steward (494), herald (31) and marshal (365) has its tracked twin by `frontmatter_deferral_in_tracked` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4041`), and `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources deferred-work` exits 0 on 2026-12-18 (read on this lane)

### DW-doctor-83-7-3: `chain.resolve_source_spec` still holds the literal `implementation-artifacts`: it classifies a recorded `source_spec:` value that names Tier 3 and reads no path, so the retired-path guard keeps its row (count 1) for Story 83.12, which empties the guard's baseline, to settle.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-deferred-work-is-read-from-a-plan-s-deferred-lis-plan.md`
  summary: `chain.resolve_source_spec` still holds the literal `implementation-artifacts`: it classifies a recorded `source_spec:` value that names Tier 3 and reads no path, so the retired-path guard keeps its row (count 1) for Story 83.12, which empties the guard's baseline, to settle.
  evidence: `src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py --root .` exits 0 with the row `chain.py` / `implementation-artifacts` / 1; the literal is in `resolve_source_spec`.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4926
  origin: spec-deferred 7a39d16bca1c — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: the guard's baseline holds no `chain.py` / `implementation-artifacts` row any more, only the two Tier-3 `sprint-status` rows (`src/shared/packages/pyforge-doctor/tests/meta/retired_planning_path_baseline.json:4`), and `src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py::test_doctors_code_reads_no_retired_planning_path_outside_the_baseline` passes (read 2026-12-18)

### DW-doctor-83-7-4: `followup-review-uncarried` names its project `initiative-pyforge-<station>` (Story 83.6) while every other `deferred-work` finding names it `pyforge-<station>`, the grandfather baseline's key: one source, two spellings.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-deferred-work-is-read-from-a-plan-s-deferred-lis-plan.md`
  summary: `followup-review-uncarried` names its project `initiative-pyforge-<station>` (Story 83.6) while every other `deferred-work` finding names it `pyforge-<station>`, the grandfather baseline's key: one source, two spellings.
  evidence: `_followup_review_findings` against `_check_project_deferred_work` in `sources/chain.py`.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4612
  origin: spec-deferred c69a10697181 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — fixed: `followup-review-uncarried` names its project by `store.project_slug`, `pyforge-<station>` as every other `deferred-work` finding and the grandfather baseline's key do, not the initiative's folder (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4574`); proved by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py::test_followup_review_uncarried_names_its_project_as_every_deferred_work_finding_does`, beside the orphan test's helper, which now asserts the same
  verified: 2026-12-19 — resolved — the fix stands at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4584` (`"project": store.project_slug(name)`, read 2026-12-19); the resolution line's `chain.py:4574` predates a later edit to the same file in this lane and is kept as written so the fixed value stays the one prove-rows judged.

### DW-doctor-83-7-5: `deferred_work_promote.py` names the tracked ledger as a Tier-3 file for the guild: `_tier3_rel` falls back to the home's tracked path when the home has no Tier-3 file, so `promote --project guild` says `no Tier-3 file at initiative-pyforge-guild/deferred-work-ledger.md -- nothing to promote`, naming the ledger as the missing Tier-3 file. The guild has no Tier 3 and nothing to promote; the message should say that.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-deferred-work-is-read-from-a-plan-s-deferred-lis-plan.md`
  summary: `deferred_work_promote.py` names the tracked ledger as a Tier-3 file for the guild: `_tier3_rel` falls back to the home's tracked path when the home has no Tier-3 file, so `promote --project guild` says `no Tier-3 file at initiative-pyforge-guild/deferred-work-ledger.md -- nothing to promote`, naming the ledger as the missing Tier-3 file. The guild has no Tier 3 and nothing to promote; the message should say that.
  evidence: `scripts/deferred_work_promote.py` `_tier3_rel` (the fallback) and the `tier3_path is None` branch that prints it. Raised by the review of this Story (its DEFER 3, low).
  location: scripts/deferred_work_promote.py:207
  origin: spec-deferred a9a7d5ffd1ec — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — fixed: `promote` says an initiative with no Tier 3 has none, `guild: no Tier 3 (the guild holds no station) -- nothing to promote`, and keeps `no Tier-3 file at ...` for a station whose file is missing (`scripts/deferred_work_promote.py:435`); proved by `tests/scripts/test_deferred_work_promote.py::test_the_guild_has_no_tier3_and_says_so_without_naming_its_ledger_as_one`

### DW-doctor-83-7-6: Intake refuses a deferral whose `location:` is a bare file name with a line number: `_is_path_token("pixi.toml:1248")` is False (no slash, and the extension reads `toml:1248`), so marshal 139.9's `location: pixi.toml:1248` is refused as no path while `pixi.toml` alone is accepted, and `src/x.py:12` passes only because of its slash. A rule older than this Story.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-deferred-work-is-read-from-a-plan-s-deferred-lis-plan.md`
  summary: Intake refuses a deferral whose `location:` is a bare file name with a line number: `_is_path_token("pixi.toml:1248")` is False (no slash, and the extension reads `toml:1248`), so marshal 139.9's `location: pixi.toml:1248` is refused as no path while `pixi.toml` alone is accepted, and `src/x.py:12` passes only because of its slash. A rule older than this Story.
  evidence: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py` `finding_has_resolvable_location` passes the whole `location:` value to `_is_path_token`, which has no line-suffix case. Raised by the review of this Story (its DEFER 4, low).
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4167
  origin: spec-deferred 6f7c91e6410d — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — fixed: intake strips a `location:`'s trailing `:<line>` or `:<line>-<line>` before it asks whether the value names a file, so `pixi.toml:1248` is accepted as `pixi.toml` is, and a dotted symbol with a line is still refused (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4079`); proved by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py::test_intake_location_that_is_a_bare_file_name_with_a_line_is_resolvable`

### DW-doctor-83-7-7: No test covers the fallback's rule that a project folder holding several `deferred-work-ledger.md` files yields none: `_Repo.v6_ledger` returns the one home only when exactly one is found

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-deferred-work-is-read-from-a-plan-s-deferred-lis-plan.md`
  summary: No test covers the fallback's rule that a project folder holding several `deferred-work-ledger.md` files yields none: `_Repo.v6_ledger` returns the one home only when exactly one is found
  evidence: 2026-12-12, the narrow re-review of Story 83.7's fix. `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py` `v6_ledger` ends `return homes[0] if len(homes) == 1 else None`; the re-review planted two ledgers and a decoy and saw the fallback decline them, and found no test that does. No owner is named.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py:448
  origin: spec-deferred f97bf0175bed — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — test-only fix: the fallback's rule that a project folder holding several `deferred-work-ledger.md` files yields no v6 home (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py:446`) is held by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py::test_a_project_folder_holding_several_ledgers_yields_no_v6_home`, which plants a second ledger sorted after the real one; red with the rule loosened to take the first

### DW-doctor-83-14: Eleven `sources:` entries of seven pages read a skill file under `.agents/skills/` that changed after the page's `verified:` date: each page's owner re-reads it against the file and re-stamps it. Before this Story each such entry read "not found in git history", because git matches no path below a link.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-doctor-s-readers-of-the-skill-tree-read-agents-s-plan.md`
  summary: Eleven `sources:` entries of seven pages read a skill file under `.agents/skills/` that changed after the page's `verified:` date: each page's owner re-reads it against the file and re-stamps it. Before this Story each such entry read "not found in git history", because git matches no path below a link.
  evidence: `docs/tutorials/getting-started.md` (`health_check.py`, touched 2026-12-16, verified 2026-12-12), `docs/how-to/monitor-the-fleet.md`, `docs/how-to/troubleshoot-bmad-agent-loops.md`, `docs/explanation/enterprise-deployment.md` (four entries) and `docs/explanation/mcp-server-architecture.md` (four entries), read with `pyforge.doctor.sources.docs_currency.gather` on the last commit; the list is `t83-14/skill-sources-after.txt` in the lane's scratch folder. `docs-currency-check` exits 2 before and after. The separate review read the same: `docs/tutorials/getting-started.md` and `docs/how-to/air-gapped-mirror-setup.md` go from 1 to 2 stale sources, and `docs/how-to/run-and-understand-detectors.md` is newly stale (its sources `pixi.toml`, `health_check.py`, `enterprise-deployment.md`, `.scripts/build_steps.sh` and `docs_currency.py`); the lead session re-verifies them at the wave close.
  location: docs/tutorials/getting-started.md:1
  origin: spec-deferred 464d0a5dc105 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: the pages' owners re-read and re-stamped them after the skill files moved (read 2026-12-19: `docs/tutorials/getting-started.md:12`, `docs/how-to/monitor-the-fleet.md:11` and `docs/explanation/enterprise-deployment.md:15` read `verified: 2026-12-19`; `docs/how-to/troubleshoot-bmad-agent-loops.md:13` reads `2026-12-18`; `docs/explanation/mcp-server-architecture.md:13` reads `2026-12-17`), and `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources docs-currency` exits 0 with `docs-currency-ok` and reports no `docs-currency-authored-stale` finding on any of them on 2026-12-19

### DW-doctor-83-14-2: Doctor's identifier check (`_resolves_as_identifier`) mirrors `scripts/governance_currency_check.py` and resolves a skill under `.agents/skills/` (this Story, closing the deferral of marshal Story 139.19's review), but not the rule the script also holds: a name `skills-lock.json` lists resolves even when its folder is absent.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-doctor-s-readers-of-the-skill-tree-read-agents-s-plan.md`
  summary: Doctor's identifier check (`_resolves_as_identifier`) mirrors `scripts/governance_currency_check.py` and resolves a skill under `.agents/skills/` (this Story, closing the deferral of marshal Story 139.19's review), but not the rule the script also holds: a name `skills-lock.json` lists resolves even when its folder is absent.
  evidence: `scripts/governance_currency_check.py` `_resolves_as_identifier` reads `_locked_skills(ROOT / SKILLS_LOCK)`; `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py` does not. Every locked skill has its folder on this tree, so no finding differs today.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py:505
  origin: spec-deferred 47a86b015f94 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — fixed: doctor's identifier check reads `skills-lock.json` as `scripts/governance_currency_check.py` does, so a skill the lock installs resolves though its folder is absent (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py:502`, `_locked_skills`, passed to `_resolves_as_identifier`); proved by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_currency.py::test_a_skill_the_lock_installs_is_not_dead_though_its_folder_is_absent`

### DW-doctor-83-14-3: Four test modules of Doctor's still read or name a skill through `.claude/skills/`, each in another Story's Surface: the persona and skill tests are Story 83.12's, the Tier-3 shapes test is Story 83.8's, the root locator of the portal test names the harness folder to find the checkout.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-doctor-s-readers-of-the-skill-tree-read-agents-s-plan.md`
  summary: Four test modules of Doctor's still read or name a skill through `.claude/skills/`, each in another Story's Surface: the persona and skill tests are Story 83.12's, the Tier-3 shapes test is Story 83.8's, the root locator of the portal test names the harness folder to find the checkout.
  evidence: `src/shared/packages/pyforge-doctor/tests/meta/test_skf_domain_skill.py` (line 31, and twelve more), `src/shared/packages/pyforge-doctor/tests/meta/test_station_persona.py` (line 19, and eight more), `src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py` (line 38) and `src/shared/packages/pyforge-doctor/tests/meta/test_portal_fleet_pulse.py` (line 25); each is a baseline entry of the repository guard of Story 165.4, which Story 83.12 and Story 83.8 prune. Read at the close, 2026-12-12: Story 83.8 landed and left the Tier-3 shapes test with no such line, so three modules remain (13, 9 and 2 lines).
  location: src/shared/packages/pyforge-doctor/tests/meta/test_skf_domain_skill.py:31
  origin: spec-deferred 55ce0e832e10 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: the three modules read the real tree under `.agents/skills/` now (doctor Story 83.12): `src/shared/packages/pyforge-doctor/tests/meta/test_skf_domain_skill.py:21` and `src/shared/packages/pyforge-doctor/tests/meta/test_station_persona.py:20` say so, `test_portal_fleet_pulse.py` names no harness folder, and the persona test's two remaining `.claude/skills` strings are the planted negative case it fails on (`src/shared/packages/pyforge-doctor/tests/meta/test_station_persona.py:355`; read 2026-12-18)

### DW-doctor-83-14-4: The skills catalog page says 133 skills and the generator lists 120, so `docs-skills-catalog --check` exits 1

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-doctor-s-readers-of-the-skill-tree-read-agents-s-plan.md`
  summary: The skills catalog page says 133 skills and the generator lists 120, so `docs-skills-catalog --check` exits 1
  evidence: 2026-12-12, the separate review of Story 83.14. The page's line 18 reads "133 skills ... as of this render" (rendered 2026-12-06); the catalog lists 120 before and after this Story, and `--check` exits 1 before and after. The lead session regenerates the page, `docs/how-to/pixi-tasks.md` and the catalog's stamp in `docs/map.yaml` once, at the wave close.
  location: docs/reference/skills-catalog.md:18
  origin: spec-deferred 5eed11aaf0ec — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: the page now says 120 skills (`docs/reference/skills-catalog.md:18`) and `pixi run --frozen -e pyforge-guild python scripts/docs_skills_catalog.py --check` exits 0, `current` (read 2026-12-18)

### DW-doctor-83-4: The fold kept thirteen v6 planning paths in surface globs: marshal's `_bmad-output/projects/*/planning-artifacts/ marshal-policy.toml` and its eight per-station copies (marshal's own and seven twins) and `upstream-register.json`, atlas's `deferred-work-ledger.md`, steward's `adoption-register.md` and `install-class-playbook.md`. Each now matches nothing (a stale-surface WARN), and each file's home in the initiative folder is governed by no Spec, only allowlisted by `_bmad-output/**`, so its drif... [truncated, 699 chars total]

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-spec-surface-reads-the-surface-from-the-initiati-plan.md`
  summary: The fold kept thirteen v6 planning paths in surface globs: marshal's `_bmad-output/projects/*/planning-artifacts/ marshal-policy.toml` and its eight per-station copies (marshal's own and seven twins) and `upstream-register.json`, atlas's `deferred-work-ledger.md`, steward's `adoption-register.md` and `install-class-playbook.md`. Each now matches nothing (a stale-surface WARN), and each file's home in the initiative folder is governed by no Spec, only allowlisted by `_bmad-output/**`, so its drif... [truncated, 699 chars total]
  evidence: `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md` line 10 names `_bmad-output/projects/*/planning-artifacts/marshal-policy.toml`; `spec-surface` on this lane reports 35 stale-surface WARNs, thirteen of them these (the review's count); the homes are in `_bmad-output/program-pyforge/migration-v6-v7/homes-pyforge-marshal.tsv`.
  location: scripts/bmad_v7_fold.py:28
  origin: spec-deferred a56c98af808f — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-19 — obsolete: no v6 planning path is left in a surface glob. `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources spec-surface` exits 0 on 2026-12-19 and its 12 `stale-surface` warnings name none of the thirteen globs (marshal's `marshal-policy.toml` copies, `upstream-register.json`, atlas's ledger, steward's `adoption-register.md` and `install-class-playbook.md`): marshal's surface now holds the initiative-folder copies (`_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md:11`) and atlas's holds `initiative-pyforge-atlas/deferred-work-ledger.md` (`_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md:11`, read 2026-12-19), and the memlog stamps of 2026-12-19 list `upstream-register.json` and atlas's `deferred-work-ledger.md` as accepted paths (`_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md:4652`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/.memlog.md:1410`); the fold itself runs no more (`scripts/bmad_v7_fold.py:28`)

### DW-doctor-83-4-2: The TEA generator moved from `_bmad/scripts/bmad_tea_playwright.py` to `scripts/bmad_tea_playwright.py` after the cutover (commit 0229e76680), but the testing charter's surface still names the old path: the glob is a stale-surface WARN and the new file is an `ungoverned` FAIL. Re-point the testing charter's surface to the new path (or allowlist it), with a Surface reconcile line.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-spec-surface-reads-the-surface-from-the-initiati-plan.md`
  summary: The TEA generator moved from `_bmad/scripts/bmad_tea_playwright.py` to `scripts/bmad_tea_playwright.py` after the cutover (commit 0229e76680), but the testing charter's surface still names the old path: the glob is a stale-surface WARN and the new file is an `ungoverned` FAIL. Re-point the testing charter's surface to the new path (or allowlist it), with a Surface reconcile line.
  evidence: `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md` line 12 opens `pyforge-testing-charter: [_bmad/scripts/bmad_tea_playwright.py, ...`; `scripts/bmad_tea_playwright.py` is in the ungoverned list of `spec-surface` on this lane.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md:12
  origin: spec-deferred 1fcffd211741 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-doctor-83-4-3: `spec-surface-check` still exits 2 after the one stamp, on 128 `ungoverned` FAILs that other Stories of the move left: the 119 `.devin/skills/*` links and `skills-lock.json` of the skills move, `scripts/skill_lock_check.py` and `scripts/skill_tree_move.py`, the conversion's `scripts/bmad_v7_convert.py` and `scripts/bmad_v7_verify.py`, the fold's `scripts/bmad_v7_fold.py`, `scripts/bmad_v7_fold_check.py` and `scripts/bmad_v7_fold_guild.py`, and `scripts/bmad_tea_playwright.py`. 124 of them were u... [truncated, 630 chars total]

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-spec-surface-reads-the-surface-from-the-initiati-plan.md`
  summary: `spec-surface-check` still exits 2 after the one stamp, on 128 `ungoverned` FAILs that other Stories of the move left: the 119 `.devin/skills/*` links and `skills-lock.json` of the skills move, `scripts/skill_lock_check.py` and `scripts/skill_tree_move.py`, the conversion's `scripts/bmad_v7_convert.py` and `scripts/bmad_v7_verify.py`, the fold's `scripts/bmad_v7_fold.py`, `scripts/bmad_v7_fold_check.py` and `scripts/bmad_v7_fold_guild.py`, and `scripts/bmad_tea_playwright.py`. 124 of them were u... [truncated, 630 chars total]
  evidence: On a scratch clone of this lane, after `scripts/spec_surface_check.py --prune` and the scoped stamp of all 18 keys, `python -m pyforge.doctor.sources spec-surface` reports 128 ungoverned FAILs and 35 stale-surface WARNs, nothing else; `scripts/spec_surface_allowlist.txt` names none of the 128.
  location: scripts/spec_surface_allowlist.txt:1
  origin: spec-deferred 48d5e4c4ae60 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: the 128 `ungoverned` FAILs are gone: `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources spec-surface` exits 0 with `spec-surface: ok` and stale-surface WARNs only (read 2026-12-18; the allowlist is `scripts/spec_surface_allowlist.txt:1`)

### DW-doctor-83-4-4: Surface globs that name `.claude/skills/...` (mason's `.claude/skills/conda-forge-expert/**` and `.claude/skills/mason-*/**`, scribe's `.claude/skills/pyforge-*/SKILL.md`, the unifying strategy's `.claude/skills/pyforge-*/**` and eight `.claude/skills/bmad-agent-*/**`, steward's two conda-forge-expert scripts, marshal's six bmad-sprint-planning and bmad-retrospective paths and one conda-forge-expert meta folder) match nothing since every skill became a real folder under `.agents/skills/` (git ma... [truncated, 787 chars total]

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-spec-surface-reads-the-surface-from-the-initiati-plan.md`
  summary: Surface globs that name `.claude/skills/...` (mason's `.claude/skills/conda-forge-expert/**` and `.claude/skills/mason-*/**`, scribe's `.claude/skills/pyforge-*/SKILL.md`, the unifying strategy's `.claude/skills/pyforge-*/**` and eight `.claude/skills/bmad-agent-*/**`, steward's two conda-forge-expert scripts, marshal's six bmad-sprint-planning and bmad-retrospective paths and one conda-forge-expert meta folder) match nothing since every skill became a real folder under `.agents/skills/` (git ma... [truncated, 787 chars total]
  evidence: `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md` line 10 names `.claude/skills/conda-forge-expert/**`; `spec-surface` on this lane reports it as a stale-surface WARN. Read at the close: steward Story 164.11's store patch (landed after this lane was cut) re-pointed mason's, steward's and the unifying strategy's globs; eight remain, marshal's seven (line 11 of `initiative-pyforge-marshal.md`) and scribe's one.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md:11
  origin: spec-deferred 92d9e18ede32 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-doctor-83-4-5: The stamp script's comment on its lock says the lock is written inline "since this script must stay stdlib-only", which no longer holds: the script imports the source's reader and needs PyYAML

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-spec-surface-reads-the-surface-from-the-initiati-plan.md`
  summary: The stamp script's comment on its lock says the lock is written inline "since this script must stay stdlib-only", which no longer holds: the script imports the source's reader and needs PyYAML
  evidence: 2026-12-12, the separate review of Story 83.4. `scripts/spec_surface_check.py` line 209 ends that sentence; the script imports `chain.spec_surface_state` and runs under `pyforge-guild`, and the plan's own Result says the prune test moved to `scripts-lib-test.txt` because the file needs PyYAML. No owner is named.
  location: scripts/spec_surface_check.py:209
  origin: spec-deferred 934816749ba0 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — corrected: the lock's comment no longer says the script must stay stdlib-only; it says the lock is written inline and that the script now imports the source's reader and needs PyYAML (`scripts/spec_surface_check.py:209`); a comment, so no test holds it

### DW-doctor-83-4-6: A first stamp given `--reason` names no governed-file count in its Surface reconcile line, because the reason replaces the text that carries the count; the lead's planned stamp is a first stamp

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-spec-surface-reads-the-surface-from-the-initiati-plan.md`
  summary: A first stamp given `--reason` names no governed-file count in its Surface reconcile line, because the reason replaces the text that carries the count; the lead's planned stamp is a first stamp
  evidence: 2026-12-12, the separate review of Story 83.4. `scripts/spec_surface_check.py` line 405 builds `reason or f"{_FIRST_REASON}: {n} governed file(s)"`, so with `--reason` the count is gone. No owner is named.
  location: scripts/spec_surface_check.py:405
  origin: spec-deferred dfda7ede9e07 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — fixed: a first stamp given `--reason` writes the reason beside the governed-file count, `<reason> (<n> governed file(s))`, never instead of it (`scripts/spec_surface_check.py:408`); proved by `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_spec_surface.py::test_a_first_stamp_given_a_reason_still_names_the_count`

### DW-doctor-83-4-7: The cutover parity test records its converted side once, at `48424758c1`, and the review asks that its docstring say so plainly: the converted report is a recording and not a read of today's tree

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-spec-surface-reads-the-surface-from-the-initiati-plan.md`
  summary: The cutover parity test records its converted side once, at `48424758c1`, and the review asks that its docstring say so plainly: the converted report is a recording and not a read of today's tree
  evidence: 2026-12-12, the separate review of Story 83.4. The docstring of `src/shared/packages/pyforge-doctor/tests/unit/test_cutover_parity_spec_surface.py` (lines 5 to 7) names `v7-governed.json.gz` as the files each key governs "as this Story's reader collects them ... at `48424758c1`" without saying that a later change to a surface does not move it. No owner is named.
  location: src/shared/packages/pyforge-doctor/tests/unit/test_cutover_parity_spec_surface.py:5
  origin: spec-deferred 2bfe8edb8492 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — corrected: the parity test's docstring says plainly that both reports are recordings, not reads of today's tree, so a later change to a surface moves neither (`src/shared/packages/pyforge-doctor/tests/unit/test_cutover_parity_spec_surface.py:7`); a docstring, so no test holds it

### DW-doctor-83-4-8: MARSHL-CAP-235 speaks of the scoped stamp's `--spec NAME`, where the script now takes `<initiative>/<spec slug>`

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-spec-surface-reads-the-surface-from-the-initiati-plan.md`
  summary: MARSHL-CAP-235 speaks of the scoped stamp's `--spec NAME`, where the script now takes `<initiative>/<spec slug>`
  evidence: 2026-12-12, the separate review of Story 83.4 named the capability as still speaking of a `--spec` in the form of before the move; `initiative-pyforge-marshal.md` line 539 reads "`--write-baseline --spec NAME` merges only that spec's entry" at this close. The line is capability text, left for the lead session.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md:539
  origin: spec-deferred 008cccba0031 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-doctor-83-3: The fold derived eight PRD-derived requirement lines from prose that only mentions an FR id, not from its definition: HERALD-REQ-49 (FR-14.2), MARSHL-REQ-229 (FR-229), MARSHL-REQ-232 (FR-232), WARDEN-REQ-44 (FR-44), MASON-REQ-1 (FR-1), MASON-REQ-58 (FR-58), STEWRD-REQ-60 (FR-61) and STEWRD-REQ-74 (FR-75) carry text such as "is the next free id)." and no arrow. `fr-without-cap` reads a derived line for its arrows only, so they raise nothing; their text is still wrong and the fold's repair should... [truncated, 542 chars total]

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-capability-and-requirement-readers-read-pref-plan.md`
  summary: The fold derived eight PRD-derived requirement lines from prose that only mentions an FR id, not from its definition: HERALD-REQ-49 (FR-14.2), MARSHL-REQ-229 (FR-229), MARSHL-REQ-232 (FR-232), WARDEN-REQ-44 (FR-44), MASON-REQ-1 (FR-1), MASON-REQ-58 (FR-58), STEWRD-REQ-60 (FR-61) and STEWRD-REQ-74 (FR-75) carry text such as "is the next free id)." and no arrow. `fr-without-cap` reads a derived line for its arrows only, so they raise nothing; their text is still wrong and the fold's repair should... [truncated, 542 chars total]
  evidence: `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md` line 80 reads `- HERALD-REQ-49 (FR-14.2): is the next free id).`; the herald PRD defines no FR-14.2, it mentions it at its lines 1603 and 1715. Read as definitions, the eight lines were eight `fr-without-cap` FAILs on this lane.
  location: scripts/bmad_v7_fold.py:24
  origin: spec-deferred 998c941a4a52 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-19 — obsolete: the eight damaged lines now read one clause each, every one rewritten under a `(decision by claude)` entry on its own initiative's memlog (under `_bmad-output/program-pyforge/tickets/`: `initiative-pyforge-herald/initiative-pyforge-herald.md:80`, `initiative-pyforge-marshal/initiative-pyforge-marshal.md:268` and `:271`, `initiative-pyforge-warden/initiative-pyforge-warden.md:75`, `initiative-pyforge-mason/initiative-pyforge-mason.md:30` and `:87`, `initiative-pyforge-steward/initiative-pyforge-steward.md:104` and `:118`, all read 2026-12-19), and `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources ticket-trace --fail-unevaluable` exits 0 on all nine initiatives on 2026-12-19; the fold itself runs no more (`scripts/bmad_v7_fold.py:24`)

### DW-doctor-83-3-2: `capability-effect`'s caller reach reads the store for the first time since the conversion and WARNs 470 times (225 `capability-effect-absent-surface-path`, most of them v6 paths in the `**Surface:**` field an entry's description carries; 202 `capability-effect-no-surface-line`; 40 document surfaces; 3 no-caller). Advisory; the rewrite of converted history (Epic 84) clears the carried paths.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-capability-and-requirement-readers-read-pref-plan.md`
  summary: `capability-effect`'s caller reach reads the store for the first time since the conversion and WARNs 470 times (225 `capability-effect-absent-surface-path`, most of them v6 paths in the `**Surface:**` field an entry's description carries; 202 `capability-effect-no-surface-line`; 40 document surfaces; 3 no-caller). Advisory; the rewrite of converted history (Epic 84) clears the carried paths.
  evidence: `python -m pyforge.doctor.sources capability-effect` in `-e pyforge-guild` on the lane: exit 0, 470 WARN lines; at `3b011e5972` it printed nothing. The reader is `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py`.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py:1055
  origin: spec-deferred e5e82eb24cc1 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-19 — still-open — the rewrite lanes restored covers but did not clear the carried surface text: `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources capability-effect` exits 0 with 764 WARNs (121 `absent-surface-path`, 502 `no-surface-line`, 141 `document-surface`), the `no-surface-line` ones on covered ids whose citing story carries no `Surface:` line (marshal 202, steward 164, atlas 30, doctor 27, guild 22) and the absent paths files the entries' carried `**Surface:**` text names that the tree no longer holds (90 under `src/shared/packages/`, 13 under `tests/scripts/`, 8 `scripts/bmad-switch`, the rest `_bmad/` and `.claude/` paths); advisory, no gate; the reader is `gather_caller_reach` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py:815`)

### DW-doctor-83-3-3: `chain-completeness --layers --project pyforge-<s>` exits 0 for all eight stations now that `dream-chain`'s orphan index reads the store, but each run still carries one `chain-layers-audit-unevaluable` WARN: the layer audit reads a `planning-artifacts` tree no station has any more.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-capability-and-requirement-readers-read-pref-plan.md`
  summary: `chain-completeness --layers --project pyforge-<s>` exits 0 for all eight stations now that `dream-chain`'s orphan index reads the store, but each run still carries one `chain-layers-audit-unevaluable` WARN: the layer audit reads a `planning-artifacts` tree no station has any more.
  evidence: On the lane each of the eight runs prints `chain-layers-audit-unevaluable: warn -- project 'pyforge-doctor' has no planning-artifacts tree`; no `dream-without-spec` line remains (it did at `3b011e5972`, per the review of 83.10). The reader is in `sources/board.py`, outside this Story's Surface. Read at the close of the Story: the message quoted is no longer in `board.py` (Story 83.10, landed on the wave after this lane was cut, moved the audit to the initiative through the adapter); whether a run still prints a warning is not measured here.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:922
  origin: spec-deferred e0f672d4b675 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: the layer audit reads the initiative now; `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources chain-completeness --layers --project pyforge-doctor` exits 0 with every `chain-audit-checkpoint-*` row ok and no `chain-layers-audit-unevaluable` WARN (read 2026-12-18; the reader is `_gather_chain_layers_audit` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:649`))

### DW-doctor-83-3-4: `scripts/flag_inventory.py` still joins capabilities over the v6 tree (`epics.md`, SPEC.md) through `capability_effect`'s text joins and `_resolve_surface_paths`, so that function keeps the v6 planning root as a candidate for a caller that names no initiative folder: one `planning-artifacts` constant stays in `capability_effect.py` (the guard's row lowered 3 to 1). The Story that moves the flag inventory drops it.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-capability-and-requirement-readers-read-pref-plan.md`
  summary: `scripts/flag_inventory.py` still joins capabilities over the v6 tree (`epics.md`, SPEC.md) through `capability_effect`'s text joins and `_resolve_surface_paths`, so that function keeps the v6 planning root as a candidate for a caller that names no initiative folder: one `planning-artifacts` constant stays in `capability_effect.py` (the guard's row lowered 3 to 1). The Story that moves the flag inventory drops it.
  evidence: With the candidate removed, `tests/scripts/test_flag_inventory.py::test_a_document_reference_with_a_line_suffix_is_still_a_document` failed in the first final bar (`lane-doctor-f/b2/final-83-3-first/scripts-lib.log`); the guard's baseline row for `capability_effect.py` / `planning-artifacts` is 1.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py:398
  origin: spec-deferred 7a27ec118479 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: the flag inventory moved to the ticket tree's join (doctor Story 83.15, `scripts/flag_inventory.py:115`, `JOIN_NAMES`), and `_resolve_surface_paths` keeps no v6 planning root among its candidates (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py:300`); the guard's baseline holds no `capability_effect.py` row (`src/shared/packages/pyforge-doctor/tests/meta/retired_planning_path_baseline.json:4`; read 2026-12-18)

### DW-doctor-83-3-5: The store adapter reads two shapes differently from `tickets.py`: a list item indented by one space and an indented table row are taken as the detail of the line above, where `tickets.py` declares each a requirement line (it skips only a line indented by two spaces or a tab, and trims a table row before it reads it). No requirement line of the converted tree has either shape (1,630 lines read equal before and after), so no finding differs today.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-capability-and-requirement-readers-read-pref-plan.md`
  summary: The store adapter reads two shapes differently from `tickets.py`: a list item indented by one space and an indented table row are taken as the detail of the line above, where `tickets.py` declares each a requirement line (it skips only a line indented by two spaces or a tab, and trims a table row before it reads it). No requirement line of the converted tree has either shape (1,630 lines read equal before and after), so no finding differs today.
  evidence: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py` `_requirements` takes every line that starts with a space or a tab as detail before it tries the item or table grammar (line 318), and `_bmad/method/scripts/tickets.py` `_section_declared_items` skips an indented line only at two spaces or a tab; the review of 83.3 named the shapes. Story 83.11 and Story 83.12 settle the grammar.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:318
  origin: spec-deferred a24fd769759f — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — fixed: the adapter takes a line as detail only at two spaces or a tab, and reads a table row whatever its indent, as `tickets.py`'s `_section_declared_items` does, so a list item indented by one space and an indented table row are requirement lines (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:365`); the 1,630 requirement lines of the nine initiatives read the same before and after; proved by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py::test_an_item_indented_by_one_space_and_an_indented_table_row_are_requirements`

### DW-doctor-83-3-6: The adapter declares a list item only when a list marker precedes the id, but `tickets.py` strips a marker when there is one and declares a marker-less `ID: text` line in a requirement section too, so the adapter reads none of those lines. No requirement line of the converted tree is marker-less, so no finding differs today.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-capability-and-requirement-readers-read-pref-plan.md`
  summary: The adapter declares a list item only when a list marker precedes the id, but `tickets.py` strips a marker when there is one and declares a marker-less `ID: text` line in a requirement section too, so the adapter reads none of those lines. No requirement line of the converted tree is marker-less, so no finding differs today.
  evidence: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py` takes `declared` only `if marker` (line 334), and `_bmad/method/scripts/tickets.py` `_section_declared_items` removes the marker with an optional substitution before it matches the id; the review of 83.3 named the shape. Story 83.11 (trace and lint) and Story 83.12 count what `tickets.py` declares, so the grammar is settled there.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:334
  origin: spec-deferred f1bcdce2bd4a — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — fixed: the adapter strips a list marker when there is one and reads a marker-less `ID: text` line of a requirement section as a requirement, as `tickets.py`'s `_section_declared_items` does (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:382`); the 1,630 requirement lines of the nine initiatives read the same before and after; proved by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py::test_a_line_with_no_list_marker_is_a_requirement_as_tickets_py_declares_it`

### DW-doctor-83-3-7: Story 83.1's retired-path guard reads string constants only (an `ast.Constant` that is not a bare string statement), so a retired path assembled at run time from fragments, none of which holds a retired literal, is not seen. The sources 83.3 rewrote spell no retired path either way.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-capability-and-requirement-readers-read-pref-plan.md`
  summary: Story 83.1's retired-path guard reads string constants only (an `ast.Constant` that is not a bare string statement), so a retired path assembled at run time from fragments, none of which holds a retired literal, is not seen. The sources 83.3 rewrote spell no retired path either way.
  evidence: `src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py` collects only `ast.Constant` string nodes (lines 105 to 117); the review of 83.3 named the gap, which the plan of the version-drift Story (83.9) records at the same line. Story 83.12 widens the guard.
  location: src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py:115
  origin: spec-deferred 34c032533a96 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: the guard now reads a path a chain of string constants spells (`+`, `/`, `Path(...)`, `os.path.join`, `.joinpath`) as well as each constant (`src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py:201`, `_split_spellings`, doctor Story 83.12), held by `src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py::test_a_glob_or_split_spelling_fails_naming_file_and_line` (read 2026-12-18)

### DW-doctor-83-3-8: `capability_ledger._LIVE_STATUSES` is read by nothing now that a capability is live when an initiative ticket holds it, and `extract_caps` and `CapHeading` (the v6 `SPEC.md` heading extract) are called by tests alone. They are dead on the converted store; a later Story drops them with their tests.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-capability-and-requirement-readers-read-pref-plan.md`
  summary: `capability_ledger._LIVE_STATUSES` is read by nothing now that a capability is live when an initiative ticket holds it, and `extract_caps` and `CapHeading` (the v6 `SPEC.md` heading extract) are called by tests alone. They are dead on the converted store; a later Story drops them with their tests.
  evidence: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_ledger.py` defines `_LIVE_STATUSES` at line 77, `CapHeading` at line 131 and `extract_caps` at line 182, none called by the source's gather path; the review of 83.3 listed the three.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_ledger.py:77
  origin: spec-deferred 0a636c530d69 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — half fixed, half a requirement change: this lane removed `_LIVE_STATUSES`, which nothing read; `CapHeading` and `extract_caps` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_ledger.py:130` and line 181) stay, since the live parity test holds doctor's extractor and steward's to one fixture, the heading-forms table (`src/shared/packages/pyforge-doctor/tests/unit/test_live_cutover_ledger.py:100`), and dropping them drops that proof

### DW-doctor-83-3-9: `capability-effect`'s verified half judges nothing on today's tree: it WARNs a capability line with no `verified:` line only in an initiative whose status is terminal (`shipped`, `realized` or `done`), and all nine initiative tickets are `in-progress`. Its tests plant a terminal initiative, so the rule is held, but a real finding appears only when an initiative closes.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-capability-and-requirement-readers-read-pref-plan.md`
  summary: `capability-effect`'s verified half judges nothing on today's tree: it WARNs a capability line with no `verified:` line only in an initiative whose status is terminal (`shipped`, `realized` or `done`), and all nine initiative tickets are `in-progress`. Its tests plant a terminal initiative, so the rule is held, but a real finding appears only when an initiative closes.
  evidence: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py` `missing_verified_findings` skips every row whose initiative status is not terminal; `status: in-progress` is line 8 of each `_bmad-output/program-pyforge/tickets/initiative-pyforge-<station>/initiative-pyforge-<station>.md`.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py:257
  origin: spec-deferred efa9cbf323a9 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — needs a requirement change: the verified half judges a terminal initiative only, by its own rule (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py:69`, `TERMINAL_SPEC_STATUSES_FOR_VERIFIED`), and all nine initiative tickets read `status: in-progress` (`_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md:8`); a finding appears when an initiative closes, unless the capability is amended to judge open ones

### DW-doctor-83-3-10: The live caller-reach test of `capability-effect` fails on the wave: the amended line of DOCTOR-CAP-22 yields no no-caller finding on the real tree

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-capability-and-requirement-readers-read-pref-plan.md`
  summary: The live caller-reach test of `capability-effect` fails on the wave: the amended line of DOCTOR-CAP-22 yields no no-caller finding on the real tree
  evidence: 2026-12-16, the landing session of Stories 83.3 and 83.4 (`landing-doctor-83-3-4.md` in the lead's kept notes): of the 48 landed test files, 1479 passed and 2 failed; one is `test_live_fleet_proves_capability_effect_no_caller_finding`, which the landing session read failing on the base too. No owner is named.
  location: src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_capability_effect_caller_reach.py:37
  origin: spec-deferred ca94a5cbc0a2 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: the live caller-reach test was restated by the review fix of doctor Story 83.12 to hold what the v7 tree yields (`src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_capability_effect_caller_reach.py:48`), and `pixi run --frozen -e pyforge-doctor python -m pytest -q src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_capability_effect_caller_reach.py` exits 0 (read 2026-12-18)

### DW-doctor-83-10: The fleet scan blames the whole line range of a memlog in one `git blame` call, from its first contract or fold line to its last, though only those lines are read; the cost rose from 6.75 s to 13.9 s of CPU on the real tree

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-chain-currency-sweep-and-its-runbook-follow-plan.md`
  summary: The fleet scan blames the whole line range of a memlog in one `git blame` call, from its first contract or fold line to its last, though only those lines are read; the cost rose from 6.75 s to 13.9 s of CPU on the real tree
  evidence: 2026-12-12, the separate review of Story 83.10. `scripts/fleet_scan.py` `_memlog_contract_updated` passes `line_nums + fold_lines` to `_git_blame_lines`, which blames `-L <lowest>,<highest>`; the review measured CPU 6.75 s to 13.9 s and wall 33 s to 65 to 82 s under load. Owner: marshal (Story 139.14's file); the review and the lead session name no Story.
  location: scripts/fleet_scan.py:1722
  origin: spec-deferred 3be61c957114 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — marshal's file: `scripts/fleet_scan.py` is on marshal's and the testing charter's surface, not doctor's, so this lane does not edit it: `_memlog_contract_updated` still blames the whole range `line_nums + fold_lines` in one call (`scripts/fleet_scan.py:1765`, through `_git_blame_lines` at line 1693); the owner is marshal (Story 139.14's file)

### DW-doctor-83-10-2: `_is_citation_rewrite` reads each cited id and each cited `.md` path as one token, so a change of a number only, a swap of one path for another, or a reorder of lines reads as the fold's mechanical rewrite and not as an edit

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-chain-currency-sweep-and-its-runbook-follow-plan.md`
  summary: `_is_citation_rewrite` reads each cited id and each cited `.md` path as one token, so a change of a number only, a swap of one path for another, or a reorder of lines reads as the fold's mechanical rewrite and not as an edit
  evidence: 2026-12-12, the separate review of Story 83.10. `scripts/fleet_scan.py` `_is_citation_rewrite` compares `masked(removed) == masked(added)`, where `masked` replaces every `_CITED_ID` with `ID` and every `_CITED_PATH` with `PATH` and sorts the lines. Owner: marshal (Story 139.14's file); the review and the lead session name no Story.
  location: scripts/fleet_scan.py:1454
  origin: spec-deferred 0124ef07240d — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — already fixed for two of its three cases by doctor Story 83.16 (done): a changed number reads as an edit (scripts/fleet_scan.py:1484) and a reordered or moved line reads as code, the commit being judged hunk by hunk (scripts/fleet_scan.py:1489), held by `tests/scripts/test_fleet_scan_fold_dating.py::test_a_reorder_a_renumbering_and_a_changed_qualifier_are_edits` and `tests/scripts/test_fleet_scan_fold_dating.py::test_a_commit_is_a_citation_rewrite_only_when_every_hunk_is`. The third case, one cited path swapped for another, is not fixed: it stays open as DW-doctor-83-16 (scripts/fleet_scan.py:1440).

### DW-doctor-83-10-3: A memlog line is read as the fold's by its shape alone, so a later hand-written `(note)` or `(event)` line of the same shape reads as bookkeeping; the review proposes that the line's blame commit must also be a fold commit

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-chain-currency-sweep-and-its-runbook-follow-plan.md`
  summary: A memlog line is read as the fold's by its shape alone, so a later hand-written `(note)` or `(event)` line of the same shape reads as bookkeeping; the review proposes that the line's blame commit must also be a fold commit
  evidence: 2026-12-12, the separate review of Story 83.10. `scripts/fleet_scan.py` `_memlog_line_is_the_folds` tests the tag and `_FOLD_NOTE` or `_FOLD_EVENT` against the text and nothing else. Owner: marshal (Story 139.14's file); the review and the lead session name no Story.
  location: scripts/fleet_scan.py:1606
  origin: spec-deferred eba5457b4d0b — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — marshal's file: `scripts/fleet_scan.py` is on marshal's and the testing charter's surface, not doctor's, so this lane does not edit it: `_memlog_line_is_the_folds` still judges a line by its tag and shape alone (`scripts/fleet_scan.py:1649`); the review's remedy, a fold blame commit too, is marshal's (Story 139.14's file)

### DW-doctor-83-10-4: An entry the fold carried in from a Spec's memlog is skipped even when its own date, before the fold, is later than the PRD's, so a real contract change the fold carried in is not judged

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-chain-currency-sweep-and-its-runbook-follow-plan.md`
  summary: An entry the fold carried in from a Spec's memlog is skipped even when its own date, before the fold, is later than the PRD's, so a real contract change the fold carried in is not judged
  evidence: 2026-12-12, the separate review of Story 83.10. `scripts/fleet_scan.py` `_memlog_contract_updated` sets `carried = True` and continues for a line whose blame commit is a fold commit; the entry's own date is lost with the move. Owner: marshal (Story 139.14's file); the review and the lead session name no Story.
  location: scripts/fleet_scan.py:1734
  origin: spec-deferred e55f52c2674a — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — marshal's file: `scripts/fleet_scan.py` is on marshal's and the testing charter's surface, not doctor's, so this lane does not edit it: a line whose blame commit is a fold commit is still skipped with `carried = True` whatever its own date (`scripts/fleet_scan.py:1778`); the owner is marshal (Story 139.14's file)

### DW-doctor-83-10-5: The widening of the `git log --follow` window in `_content_touched_uncached` (`limit *= 8`, taken when the first eight commits are all moves or rewrites) is reached by no test

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-chain-currency-sweep-and-its-runbook-follow-plan.md`
  summary: The widening of the `git log --follow` window in `_content_touched_uncached` (`limit *= 8`, taken when the first eight commits are all moves or rewrites) is reached by no test
  evidence: 2026-12-12, the separate review of Story 83.10. A mutant that removes the widening survived `tests/scripts/test_fleet_scan_fold_dating.py`; one of the review's two surviving mutants of 18. Owner: marshal (Story 139.14's file); the review and the lead session name no Story.
  location: scripts/fleet_scan.py:1519
  origin: spec-deferred e26dd040494b — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — marshal's file: `scripts/fleet_scan.py` is on marshal's and the testing charter's surface, not doctor's, so this lane does not edit it: the widening `limit *= 8` (`scripts/fleet_scan.py:1562`) is still reached by no test of `tests/scripts/test_fleet_scan_fold_dating.py`; the owner is marshal (Story 139.14's file)

### DW-doctor-83-8: The guard's retired literal `sprint-status` still matches three constants this Story kept on purpose: the check code `hollow-sprint-status`, which other readers parse, and the Tier-3 sprint feed row in factory and in its reference copy, a file marshal still writes and reads in Tier 3 (ruling (ae)). Each keeps a guard row at count 1, so the baseline cannot reach empty at Story 83.12 unless the guard learns that a check code and a Tier-3 row are no retired planning path, or the feed retires.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-drift-check-and-the-hygiene-sweep-know-the-t-plan.md`
  summary: The guard's retired literal `sprint-status` still matches three constants this Story kept on purpose: the check code `hollow-sprint-status`, which other readers parse, and the Tier-3 sprint feed row in factory and in its reference copy, a file marshal still writes and reads in Tier 3 (ruling (ae)). Each keeps a guard row at count 1, so the baseline cannot reach empty at Story 83.12 unless the guard learns that a check code and a Tier-3 row are no retired planning path, or the feed retires.
  evidence: `src/shared/packages/pyforge-doctor/tests/meta/retired_planning_path_baseline.json` holds `hygiene_definitions.py`, `sources/factory.py` and `scripts/bmad_drift_check.py` at `sprint-status` 1; marshal's `cli/adapters.py` `_materialize_smoke_scaffold` writes the feed and `cli/init.py` reads it. The lead session's decision (2026-12-16): these rows go to Story 83.12, since the guard exempts check codes and Tier-3 rows.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/hygiene_definitions.py:38
  origin: spec-deferred 248dd1b7452a — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — half cleared, half waits on marshal: the check code no longer counts (the guard skips a literal glued to a name, `src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py:113`; the baseline holds no `hygiene_definitions.py` row), and the two Tier-3 sprint-feed rows stay until marshal Story 139.24 retires the feed (`src/shared/packages/pyforge-doctor/tests/meta/retired_planning_path_baseline.json:5`), the same remainder as DW-doctor-83-12-2

### DW-doctor-83-8-2: The hygiene sweep takes about 19 s on the converted tree: the orphan class sends 134 candidates, 268 fixed strings, to one `git grep` over the whole repository. Advisory and correct, but slow for a detector lane.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-drift-check-and-the-hygiene-sweep-know-the-t-plan.md`
  summary: The hygiene sweep takes about 19 s on the converted tree: the orphan class sends 134 candidates, 268 fixed strings, to one `git grep` over the whole repository. Advisory and correct, but slow for a detector lane.
  evidence: `python -m pyforge.doctor.sources bmad-output-hygiene` on `ad7be7e056` ran 18.9 s wall; the candidate count is the files of the nine initiative folders that `hygiene_definitions.py` gives no convention. The separate review of the Story measured 10 to 19 s, and the sweep is not on `doctor check`'s path.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hygiene.py:382
  origin: spec-deferred 60926afce7c8 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — more than about an hour (perf work): `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources bmad-output-hygiene` took 11.6 s wall on 2026-12-18 (18.9 s when raised), still one `git grep` of every orphan candidate over the whole repository (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hygiene.py:382`); advisory and correct, and not on `doctor check`'s path

### DW-doctor-83-8-3: `classify()` reaches every initiative, but the drift check's coverage walks marshal's alone (its documented scope). Over the other eight, 81 files match no rule: the root companions of single-Spec initiatives (`contract.md`, `glossary.md` and the rest), atlas's PRD run files and steward's design-thinking prototypes.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-drift-check-and-the-hygiene-sweep-know-the-t-plan.md`
  summary: `classify()` reaches every initiative, but the drift check's coverage walks marshal's alone (its documented scope). Over the other eight, 81 files match no rule: the root companions of single-Spec initiatives (`contract.md`, `glossary.md` and the rest), atlas's PRD run files and steward's design-thinking prototypes.
  evidence: `sources/factory.py` `check_coverage` walks `_roots`, marshal's project and initiative folders; a scratch walk of all nine initiative folders through `classify` on `ad7be7e056` gave 76 `UNKNOWN` paths, none in marshal's. The separate review counted 81 at the final commit (herald 13, atlas 22, warden 13, mason 6, doctor 3, scribe 4, steward 20), and the count in this entry's summary is corrected to it. The lead session's decision (2026-12-16): the drift check's coverage stays marshal-only.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:1553
  origin: spec-deferred a8e51ca6a655 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — needs a requirement change: the drift check's coverage still walks marshal's folders only, its documented scope (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:1554`, `check_coverage`), and the lead session's decision of 2026-12-16 kept it marshal-only; widening it to the nine initiatives (81 files match no rule) is a scope change for the owner of the drift check's capability

### DW-doctor-83-8-4: The token table the Tier-3 meta-test uses to find a row's writer is too generic, so a mutant that loosens it survives

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-drift-check-and-the-hygiene-sweep-know-the-t-plan.md`
  summary: The token table the Tier-3 meta-test uses to find a row's writer is too generic, so a mutant that loosens it survives
  evidence: 2026-12-12, the separate review of Story 83.8 (mutant M12b, the one survivor of 20). `_TREE_WRITER_TOKENS` in `test_bmad_drift_tier3_marshal_shapes.py` maps each ticket-tree row to a token that marshal's sources may carry for other reasons. The lead session's note of 2026-12-16 gives the tightening to Story 83.12.
  location: src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py:750
  origin: spec-deferred 1b675f4988f8 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: the token table was tightened after the review, by the commit of 2026-12-17 titled "each ticket-tree shape row's writer token is its writer's own, so a row naming a wrong writer that exists fails": each token is now an exact excerpt of its writer's source (`src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py:750`), checked against that writer at line 787 (read 2026-12-18)

### DW-doctor-83-8-5: `docs/reference/station-verify-commands.md` is not regenerated, so its intro and the `docs-station-verify` task's description in `pixi.toml` still name the v6 policy path

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-drift-check-and-the-hygiene-sweep-know-the-t-plan.md`
  summary: `docs/reference/station-verify-commands.md` is not regenerated, so its intro and the `docs-station-verify` task's description in `pixi.toml` still name the v6 policy path
  evidence: 2026-12-12, the separate review of Story 83.8. The page's line 13 names `_bmad-output/projects/pyforge-<station>/planning-artifacts/marshal-policy.toml`, and the task description at `pixi.toml` line 1508 names the same path; the generator reads the policy beside each initiative ticket now. The lead session's note of 2026-12-16 puts the regeneration, and the description, at the wave close.
  location: docs/reference/station-verify-commands.md:13
  origin: spec-deferred 2de8dc451493 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: the page is regenerated and names the `marshal-policy.toml` beside each initiative ticket (`docs/reference/station-verify-commands.md:13`), the task's description names the same (`pixi.toml:1510`), and `pixi run --frozen -e pyforge-guild python scripts/docs_station_verify.py --check` exits 0 (read 2026-12-18)

### DW-doctor-83-8-6: Marshal's `init` still provisions the `planning-artifacts` and `implementation-artifacts` links in a loop home, which the shelf check names as strays

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-drift-check-and-the-hygiene-sweep-know-the-t-plan.md`
  summary: Marshal's `init` still provisions the `planning-artifacts` and `implementation-artifacts` links in a loop home, which the shelf check names as strays
  evidence: 2026-12-12, the separate review of Story 83.8 (the review's severity is 'low-medium'). `cli/init.py` line 847 builds the `planning-artifacts` link path and line 2908 loops over both names to create the links. The lead session's note of 2026-12-16 gives it to marshal.
  location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/init.py:847
  origin: spec-deferred 2e8ba1f442ae — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — marshal's code: `init` still builds the `planning-artifacts` link in a loop home (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/init.py:847`) and the `implementation-artifacts` pair at lines 983 and 984; marshal owns the change (its Story 139.24 retires the v6 feed)

### DW-doctor-83-8-7: The speed-budget test of `doctor check` is sensitive to the load of the host

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-drift-check-and-the-hygiene-sweep-know-the-t-plan.md`
  summary: The speed-budget test of `doctor check` is sensitive to the load of the host
  evidence: 2026-12-12, the separate review of Story 83.8. `test_check_speed_budget.py` documents its own margin as about 1.8x idle and 1.25x loaded (line 73); the review counted the test among the failing ids at the start and the end alike. No owner is named.
  location: src/shared/packages/pyforge-doctor/tests/unit/test_check_speed_budget.py:73
  origin: spec-deferred fd82fff367e2 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — the same measurement as DW-doctor-83-5-5: the test judges the median CPU of five runs (`src/shared/packages/pyforge-doctor/tests/unit/test_check_speed_budget.py:73`), and on a host at load 10 it exits 1 (median 5.73 s, runs from 5.07 to 6.25 s); whether a loaded host may red it is the budget's own question (PRD SM-C1), not this lane's to change

### DW-doctor-83-5: The core ticket reader lets a tickets.toml it cannot decode escape as a bare UnicodeDecodeError (an OSError too), where every other unreadable breakdown is a TicketTreeError; doctor's adapter now wraps both, but another reader of read_statuses is not covered

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-ledger-and-status-detectors-read-a-plan-s-st-plan.md`
  summary: The core ticket reader lets a tickets.toml it cannot decode escape as a bare UnicodeDecodeError (an OSError too), where every other unreadable breakdown is a TicketTreeError; doctor's adapter now wraps both, but another reader of read_statuses is not covered
  evidence: `src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py` _breakdown catches only tomllib.TOMLDecodeError around path.read_text; found by test_sources_marshal_story_status.py::test_an_unreadable_feed_is_named_rather_than_silently_dropped restated over an undecodable breakdown
  location: src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py:146
  origin: spec-deferred 4950f54826d8 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — another package's code: core's `_breakdown` still catches only `tomllib.TOMLDecodeError` around `path.read_text` (`src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py:159`), so an undecodable or unreadable `tickets.toml` escapes as `UnicodeDecodeError` or `OSError`; the fix is in pyforge-core (marshal Story 139.1's reader), proposed to the lead

### DW-doctor-83-5-2: No detector watches an epic ticket's status leaving done: a plan carries a story's status and never an epic's, so ledger-regression and marshal-durability compare story keys only and a re-key map's epic lines are left out

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-ledger-and-status-detectors-read-a-plan-s-st-plan.md`
  summary: No detector watches an epic ticket's status leaving done: a plan carries a story's status and never an epic's, so ledger-regression and marshal-durability compare story keys only and a re-key map's epic lines are left out
  evidence: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py` _check filters is_epic_aggregate_key lines out of the map; the v6 epic roll-up tests of test_sources_ledger.py were removed (Result)
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py:359
  origin: spec-deferred 43da2d811e8a — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — needs a new capability: no detector watches an epic ticket's status leave `done`; `ledger-regression` filters a re-key map's epic lines out (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py:359`) and compares story keys only, since a plan carries a story's status and never an epic's

### DW-doctor-83-5-3: ledger-direction spends about 8 s dating the re-key maps (git log --follow per map), most of its run on the converted tree; the start commit spent the same at main's maps

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-ledger-and-status-detectors-read-a-plan-s-st-plan.md`
  summary: ledger-direction spends about 8 s dating the re-key maps (git log --follow per map), most of its run on the converted tree; the start commit spent the same at main's maps
  evidence: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py` _map_arrival; cProfile of gather_direction on the converted tree: 7.7 s of 12.4 s in 9 calls
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py:892
  origin: spec-deferred 55c4b73e4d93 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — more than about an hour (perf work): `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources ledger-direction` took 6.4 s wall on 2026-12-18; `_map_arrival` still runs one `git log --follow` per re-key map (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py:892`), and batching it must keep `--follow`'s rename tracking, since the conversion moved every map

### DW-doctor-83-5-4: Two pixi task descriptions and a comment in the detector registry still describe ledger-direction and story-status as reading the sprint ledger and its feed, the v6 record; the checks read plans now (a doc-currency Story's to restate)

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-ledger-and-status-detectors-read-a-plan-s-st-plan.md`
  summary: Two pixi task descriptions and a comment in the detector registry still describe ledger-direction and story-status as reading the sprint ledger and its feed, the v6 record; the checks read plans now (a doc-currency Story's to restate)
  evidence: `pixi.toml` line 1756 (the ledger-direction task) and line 1438 (the story-status task) read 'the tracked sprint ledger' and 'a sprint feed'; `scripts/detectors.py` line 277 comments `_base_done_ids` as consulting the ledger at the base ref; found by the review of this Story, left alone because pixi.toml and the registry are outside its Surface
  location: pixi.toml:1756
  origin: spec-deferred a2d971180db9 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — shared file: `ledger-direction-check`'s description now reads plans (`pixi.toml:1770`) and this lane corrected the registry comment (`scripts/detectors.py:284`), but `story-status-check` still says a sprint feed (`pixi.toml:1444`) while the source judges plans (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/marshal.py:663`); the description is proposed to the lead

### DW-doctor-83-5-5: The doctor check's CPU time on the converted tree is 7.02 s against the speed test's 5 s budget (5.21 s at the start commit): the speed test was red at both ends

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-ledger-and-status-detectors-read-a-plan-s-st-plan.md`
  summary: The doctor check's CPU time on the converted tree is 7.02 s against the speed test's 5 s budget (5.21 s at the start commit): the speed test was red at both ends
  evidence: `src/shared/packages/pyforge-doctor/tests/unit/test_check_speed_budget.py` test_doctor_check_completes_within_the_five_second_budget fails at c811f4e934 and at the build's last commit; found by the review of this Story (CPU 5.21 s then 7.02 s, under load)
  location: src/shared/packages/pyforge-doctor/tests/unit/test_check_speed_budget.py:121
  origin: spec-deferred f6f6547f8c09 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — more than about an hour, and the budget is a requirement: `pixi run --frozen -e pyforge-doctor python -m pytest -q src/shared/packages/pyforge-doctor/tests/unit/test_check_speed_budget.py` exits 1 at a median 5.73 s of CPU against the 5.0 s budget (PRD SM-C1, `src/shared/packages/pyforge-doctor/tests/unit/test_check_speed_budget.py:74`) under a load average of 10; a profile gives 4.6 of 5.2 s to the env-hygiene scan (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/checks/env_hygiene.py:866`), whose text prefilter already skips all but 199 of 1,587 files, so the next cut is perf work on that scan

### DW-doctor-83-6: The flag inventory reads every CAP as unresolved on the converted tree: Doctor's capability join still reads epics.md and story specs from each station's v6 planning folder, which the conversion removed

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-story-spec-readers-read-build-plans-and-stor-plan.md`
  summary: The flag inventory reads every CAP as unresolved on the converted tree: Doctor's capability join still reads epics.md and story specs from each station's v6 planning folder, which the conversion removed
  evidence: `scripts/flag_inventory.py` calls the join's `canonical_epics` with the v6 project folder and passes the v6 specs folder as `story_specs_dir`; `_canonical_epics` lives in `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py` (doctor Story 83.2) and the citation join in `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py` (doctor Story 83.3). A run on the converted tree exits 0 with every station's CAP rows unresolved and 0 runtime CAPs with no flag. Repair: doctor Stories 83.2 and 83.3 move the join to entries, plans and story files; this inventory then passes the initiative instead of the v6 folders. 2026-12-12, the separate review of Story 83.6. The generated pages under `docs/governance/flag-inventory/` are the pre-move generation and are regenerated after doctor Stories 83.2 and 83.3 move the join. The builder's note on the wave's amendments (item 67) names the owner as doctor Story 83.12 or 83.2; that note is not applied on the wave's branch, so the owner stays as written here.
  location: scripts/flag_inventory.py:680
  origin: spec-deferred eeacb303c1df — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — already fixed by doctor Story 83.15 (done), as its entry's note says: the inventory reads the ticket tree, not each station's v6 planning folder, and every report reads Open Specs above 0 (docs/governance/flag-inventory/pyforge-marshal.md:9, 337 rows); the separate review ran `python scripts/flag_inventory.py` twice, exit 0 both times, the second run byte-identical.

### DW-doctor-83-6-2: frontmatter-duplicate-keys FAILs 24 keys in 17 plans of the first conversion's output (16 doctor, 1 mason): that run appended type, ticket and status after a multi-line flow-style context list that already held type and status

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-story-spec-readers-read-build-plans-and-stor-plan.md`
  summary: frontmatter-duplicate-keys FAILs 24 keys in 17 plans of the first conversion's output (16 doctor, 1 mason): that run appended type, ticket and status after a multi-line flow-style context list that already held type and status
  evidence: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-frontier-decomposed/tickets/story-health-scoring-plan.md` holds `type:` at lines 3 and 16 and `status:` at lines 5 and 18 on this lane's tree, the provisional base's run of `scripts/bmad_v7_convert.py` (steward Story 164.3); the plan's Result lists all 17. No doctor or mason Story wrote them. The lead measured on 2026-12-12 that the corrected conversion on the wave's branch (`fa49527c64`) writes no repeated key (the lead's own scan of 2,209 story files and plans found none). Owner: the lead, who runs the check at this lane's landing; the first run's defect in the conversion script is a low steward deferral. Closed on the wave's branch, 2026-12-12: line 16 of this plan now reads `warnings: []`, and the lead session's scan of 2,209 story files and plans on `fa49527c64` found no repeated key. The first conversion run's defect in the conversion script was corrected there, so no steward deferral is added for it.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-frontier-decomposed/tickets/story-health-scoring-plan.md:16
  origin: spec-deferred c7e04998b264 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-doctor-83-6-3: The flag gate FAILs flag-missing on the converted plans of doctor Stories 84.3 and 84.4: each reads type feature with neither a flag block nor the Story's flag-exempt value, which the conversion's placeholder drops

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-story-spec-readers-read-build-plans-and-stor-plan.md`
  summary: The flag gate FAILs flag-missing on the converted plans of doctor Stories 84.3 and 84.4: each reads type feature with neither a flag block nor the Story's flag-exempt value, which the conversion's placeholder drops
  evidence: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-converted-history-passes-v7-s-rules-and/tickets/story-ticket-trace-fails-a-pull-request-once-its-count-plan.md` and the spec-lint plan beside it, line 3 `type: feature`, status blocked, minted after the rule date so no v6 row covers them and none is added (ruling (an)). Each Story's text in `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md` carries `**Flag:** flag-exempt: detector-or-gate`; the conversion writes a placeholder plan with title, type, ticket and status only (`scripts/bmad_v7_convert.py:783-787` at the wave tip `fa49527c64`, as the lead read it), and the corrected conversion still writes them so. Owner: the lead, who adds `flag-exempt: detector-or-gate` to both plans in its own commit when this lane lands and checks it with the gate (the lead's decision, 2026-12-12); the conversion's dropped Flag line is a low steward deferral. 2026-12-12, the separate review of Story 83.6. Closed on the wave's branch, 2026-12-12: the lead session's commit `a69f09df19` adds `flag-exempt: detector-or-gate` at line 4 of this plan and of the spec-lint plan beside it, and the gate judged both. The conversion's placeholder still drops the Flag line; it has its own entry at `scripts/bmad_v7_convert.py:783`.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-converted-history-passes-v7-s-rules-and/tickets/story-ticket-trace-fails-a-pull-request-once-its-count-plan.md:3
  origin: spec-deferred 53aed04e8c79 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-doctor-83-6-4: The pixi task descriptions of burn-down-audit-check, frontmatter-duplicate-keys-check, flag-gate-check and flag-inventory still describe story specs under planning-artifacts/specs

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-story-spec-readers-read-build-plans-and-stor-plan.md`
  summary: The pixi task descriptions of burn-down-audit-check, frontmatter-duplicate-keys-check, flag-gate-check and flag-inventory still describe story specs under planning-artifacts/specs
  evidence: `pixi.toml` tasks at lines 1599, 1603, 1679 and 1691; `pixi.toml` is not on this Story's Surface, and `docs/how-to/pixi-tasks.md` is generated from it. 2026-12-12, the separate review of Story 83.6. The builder's note names steward Story 164.16's `pixi.toml` change as the place to repair the four task descriptions.
  location: pixi.toml:1679
  origin: spec-deferred 5106752a8f91 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: none of the four descriptions names `planning-artifacts/specs` any more: `burn-down-audit-check` and `frontmatter-duplicate-keys-check` read the plans and story files through the store adapter's `ticket_files` (`pixi.toml:1686` and `pixi.toml:1706`), and `flag-gate-check` and `flag-inventory` name no planning path (`pixi.toml:1607`; read 2026-12-18)

### DW-doctor-83-6-5: The flag gate passes a store whose initiatives hold no epic: it judges 0 stories and exits 0, a pass over nothing; it should exit 2 (unknown) when the store lists no story at all, as it does for a store it cannot read

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-story-spec-readers-read-build-plans-and-stor-plan.md`
  summary: The flag gate passes a store whose initiatives hold no epic: it judges 0 stories and exits 0, a pass over nothing; it should exit 2 (unknown) when the store lists no story at all, as it does for a store it cannot read
  evidence: `scripts/flag_gate_check.py` `subjects` (line 320) lists nothing for initiatives with no epic, and `run_tree` (line 1237) reports `ok` with `specs_judged: 0`; a kit-built store of `doctor` and `guild` with no epic exits 0 (the fix session's probe, 2026-12-12). One station with no epic is normal (the guild's has none); a whole store with no story is not. The code is left alone (the fix brief). Owner: doctor's next Story on the flag gate (none is minted). 2026-12-12, the separate review of Story 83.6. The review gave this low; it stays medium here, the higher of the two. The lead session's decision of 2026-12-12 gives the owner as the wave 2 integration change, not a doctor Story: exit 2 (unknown) when `subjects` lists no story at all, a test red first. No doctor Story is minted.
  location: scripts/flag_gate_check.py:320
  origin: spec-deferred 8782d07056b6 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — more than about an hour: `subjects` still lists nothing for a store with no epic and `run_tree` still reports ok (`scripts/flag_gate_check.py:320` and line 1237); this lane tried the remedy, a raise of `StoreUnreadable` when `subjects` finds no story, and `pixi run --frozen -e pyforge-guild python -m pytest -q tests/scripts/test_flag_gate_check.py tests/scripts/test_flag_inventory.py` exited 1 with 45 failed (28 gate and 17 inventory tests build their fixture on a store with no story), so the fix needs those fixtures restated first

### DW-doctor-83-6-6: The baseline's --convert keeps nowhere a v6 row that names a story another v6 row already names: it is neither in converted_from nor listed as dropped, and the report counts stories, not rows

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-story-spec-readers-read-build-plans-and-stor-plan.md`
  summary: The baseline's --convert keeps nowhere a v6 row that names a story another v6 row already names: it is neither in converted_from nor listed as dropped, and the report counts stories, not rows
  evidence: `scripts/flag_rule_baseline.py:85` keeps the first row for a story (`converted.setdefault`), and `main` prints the stamped stories as "N of M v6 rows name a story". Moot on the live baseline: 1,142 rows stamped and 6 dropped make all 1,148 (`docs/governance/flag-rule-baseline.json`), and the stamp refuses a second run. No test pins which row is kept; one is not written, since it would pin a row lost silently. Owner: doctor's next Story on the flag gate.
  location: scripts/flag_rule_baseline.py:85
  origin: spec-deferred e0d9aac3ca2f — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — retired: the conversion the row judges ran once and ended: the live baseline is stamped (`docs/governance/flag-rule-baseline.json:1160`, its `converted_from` map), and `--convert` refuses a baseline already converted (`scripts/flag_rule_baseline.py:129`), so the first-row rule at `scripts/flag_rule_baseline.py:85` never runs on a real baseline again; the one run lost no row (1,142 stamped and 6 dropped make all 1,148, read in the row's evidence)

### DW-doctor-83-6-7: Marshal's dispatch consults the flag gate with a v6 story spec path; the gate now judges only a story of the planning store and answers any other path with exit 2 (unknown), which dispatch reports as MRS-DISP-052

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-story-spec-readers-read-build-plans-and-stor-plan.md`
  summary: Marshal's dispatch consults the flag gate with a v6 story spec path; the gate now judges only a story of the planning store and answers any other path with exit 2 (unknown), which dispatch reports as MRS-DISP-052
  evidence: `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py:848` runs `flag_gate_check.py --spec` on the path `core/dispatch.py` `resolve_story_spec_path` (line 209) finds under the v6 specs folder; `scripts/flag_gate_check.py:1191` refuses a path that is not a subject. Owner: marshal Story 139.2 (factory dispatch runs one ticket on the v7 build contract), which passes the plan's path. 2026-12-12, the separate review of Story 83.6. Closed on the wave's branch, 2026-12-12: marshal Story 139.2 hands the gate the ticket's declared plan path, `spec_path=ticket.declared` at `cli/dispatch.py:3267-3269`, and `_consult_flag_gate` is at line 834. The location is moved to the call.
  location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py:3267
  origin: spec-deferred c1d3499b6998 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: marshal's dispatch hands the flag gate the ticket's declared plan path, `spec_path=ticket.declared` (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py:3206` and `:3795`), marshal Story 139.2 (read 2026-12-18)

### DW-doctor-83-6-8: The allowlist row of the baseline stamper still names --snapshot, which this Story replaced with --convert, and the flag-block page still describes the baseline as v6 story specs

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-story-spec-readers-read-build-plans-and-stor-plan.md`
  summary: The allowlist row of the baseline stamper still names --snapshot, which this Story replaced with --convert, and the flag-block page still describes the baseline as v6 story specs
  evidence: `scripts/spec_surface_allowlist.txt:43` reads "--snapshot once at the PR #1654 merge SHA"; `scripts/flag_rule_baseline.py` has `--convert` and `--prune` only. `docs/reference/story-spec-flag-block.md` lines 30-37 describe the baseline as story specs at the ruling SHA (the page is the docs-currency red this Story adds). Owner: the docs-currency work that repairs the page.
  location: scripts/spec_surface_allowlist.txt:43
  origin: spec-deferred 6ee4df4f67a5 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — corrected: the allowlist row of the baseline stamper names `--convert` and `--prune`, the two modes `scripts/flag_rule_baseline.py:119` has, not `--snapshot` (`scripts/spec_surface_allowlist.txt:44`); the flag-block page already describes the baseline as the plan or story file of each story (`docs/reference/story-spec-flag-block.md:39`, read 2026-12-18); text, so no test holds it

### DW-doctor-83-6-9: The deferred-work follow-up-review check catches a read error of the ledger together with a store that cannot be reached, and reports one unevaluable finding for both.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-story-spec-readers-read-build-plans-and-stor-plan.md`
  summary: The deferred-work follow-up-review check catches a read error of the ledger together with a store that cannot be reached, and reports one unevaluable finding for both.
  evidence: 2026-12-12, the separate re-review of Story 83.6. `_followup_review_findings` catches `(store.StoreUnavailable, OSError, UnicodeDecodeError)` around the read of an initiative's `deferred-work-ledger.md`, reports one unevaluable finding carrying the error text and goes on to the next initiative. The re-review raised a low finding on this catch (it numbered it L6); its wording is in no note kept after the review, so only the code fact is recorded here. No owner Story is named.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4575
  origin: spec-deferred 089943beebd1 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — fixed: the follow-up-review check reads an initiative's tickets and its ledger in two steps, and each WARN names which read failed and whose (`<project>'s tickets cannot be read` or `<project>'s deferred-work ledger cannot be read`), one cause per message (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4550`); proved by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py::test_followup_review_names_which_read_failed_and_whose`
  verified: 2026-12-19 — resolved — the two read steps stand at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4556-4566` (tickets, then the ledger, each with its own unevaluable WARN; read 2026-12-19); the resolution line's `chain.py:4550` predates a later edit to the same file in this lane and is kept as written so the fixed value stays the one prove-rows judged.

### DW-doctor-83-6-10: The conversion script's placeholder plan for a Story with no v6 build record drops the Story's Flag line.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-story-spec-readers-read-build-plans-and-stor-plan.md`
  summary: The conversion script's placeholder plan for a Story with no v6 build record drops the Story's Flag line.
  evidence: 2026-12-12, the separate review of Story 83.6. The placeholder at `scripts/bmad_v7_convert.py:783-787` writes title, type, ticket and status only, so a converted placeholder of type feature carries neither a flag block nor the Story's `flag-exempt` value and the gate fails it as `flag-missing`. The conversion ran once; the lead session's commit `a69f09df19` adds the line to the two doctor placeholders that needed it (Stories 84.3 and 84.4). Owner: steward, whose Story 164.3 wrote the script (no Story is named for the repair).
  location: scripts/bmad_v7_convert.py:783
  origin: spec-deferred 39228203a43a — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — retired: the conversion ran once and ended with the move's merge of 2026-12-18 (pull request #2560); the placeholder writer is history (`scripts/bmad_v7_convert.py:785`), and the two placeholders it left without a flag line got it in the commit of 2026-12-12 titled "Carry the flag-exempt line of doctor's two count-gate placeholders into their plans" (read 2026-12-18)

### DW-doctor-83-9: The retired-path guard reads only string constants, so a source that joins a retired path from parts escapes it: the version-drift check read `_bmad/_config/manifest.yaml` as `target / "_bmad" / "_config" / "manifest.yaml"` and carried no baseline row. This Story removes that read; the guard's blind spot stays.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-version-drift-check-reads-the-skills-lock-an-plan.md`
  summary: The retired-path guard reads only string constants, so a source that joins a retired path from parts escapes it: the version-drift check read `_bmad/_config/manifest.yaml` as `target / "_bmad" / "_config" / "manifest.yaml"` and carried no baseline row. This Story removes that read; the guard's blind spot stays.
  evidence: `src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py` matches `RETIRED` literals inside one `ast.Constant`; the start commit's `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py` line 1458 joined the path from four parts and `retired_planning_path_baseline.json` holds no row for it.
  location: src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py:115
  origin: spec-deferred 32d91ffe277d — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: the guard reads a path joined from parts; the row's own spelling, `root / "_bmad" / "_config" / "manifest.yaml"`, is the `slash` case of `src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py::test_a_glob_or_split_spelling_fails_naming_file_and_line` (`src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py:499`, doctor Story 83.12; read 2026-12-18)

### DW-doctor-83-9-2: Doctor's contract has no `Computed check sites` row for the `unevaluable` helper Story 83.6 added to `sources/chain.py` (`"kind": finding.check`), so `test_computed_sites_check_rows_equal_the_ast` reds once the public-contract test reads the converted contract (Story 83.12 moves its path).

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-version-drift-check-reads-the-skills-lock-an-plan.md`
  summary: Doctor's contract has no `Computed check sites` row for the `unevaluable` helper Story 83.6 added to `sources/chain.py` (`"kind": finding.check`), so `test_computed_sites_check_rows_equal_the_ast` reds once the public-contract test reads the converted contract (Story 83.12 moves its path).
  evidence: `src/shared/packages/pyforge-doctor/tests/meta/test_public_contract.py`, pointed at the converted `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md`, reports "missing from contract.md § Computed check sites: sources/chain.py | unevaluable | finding.check" before and after this Story's change; neither `sources/chain.py` nor the contract's site rows differ from the start commit. 2026-12-12, the separate review of Story 83.9. The review's run of the doctor contract test through a plugin showed this one failure and no other. At the close, on the wave's branch with Story 83.6 landed, the contract's `Computed check sites` section still holds no row for `sources/chain.py | unevaluable | finding.check`. Not this Story's; no owner Story is named.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4557
  origin: spec-deferred e508d93830cf — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: doctor's contract holds the `sources/chain.py` / `unevaluable` / `finding.check` row in § Computed check sites (`_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md:356`), and `src/shared/packages/pyforge-doctor/tests/meta/test_public_contract.py::test_computed_sites_check_rows_equal_the_ast` passes on the converted contract (read 2026-12-18)

### DW-doctor-83-9-3: A lock edit does not run doctor's live test of the version check in CI: steward's trigger map does not declare `skills-lock.json` for it.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-version-drift-check-reads-the-skills-lock-an-plan.md`
  summary: A lock edit does not run doctor's live test of the version check in CI: steward's trigger map does not declare `skills-lock.json` for it.
  evidence: 2026-12-12, the separate review of Story 83.9. `test_live_sources_bmad_method.py` reads `skills-lock.json`. Steward's `test_station_tests_trigger_map.py` maps that test at line 1793 (line 1795 in the review) to `_H["BMAD_SUITE_PINS"]` (line 1612), which lists `recipes/bmad-suite/suite-members.yaml`, `pixi.toml` and `_bmad/**` and not `skills-lock.json`. Remedy: declare `skills-lock.json` for the test and add it to the `doctor_live` path filter of `.github/workflows/pyforge-station-tests.yml`. Owner: the wave 2 integration change (the lead session's decision of 2026-12-12).
  location: src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py:1793
  origin: spec-deferred e52c9f01f193 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — steward's code: steward's trigger map declares `test_live_sources_bmad_method.py` as `_H["BMAD_SUITE_PINS"]` (`src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py:1831`), whose paths (`src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py:1615`) omit `skills-lock.json`, a declaration gap in another station's test file; the workflow half of the row no longer holds, since the `doctor_live` filter of `.github/workflows/pyforge-station-tests.yml` already lists `skills-lock.json` (`.github/workflows/pyforge-station-tests.yml:357`, read 2026-12-18), so a lock edit does fire doctor's live job; the one-line steward change is proposed to the lead (the plan's Result, Shared-file proposals)

### DW-doctor-83-9-4: Ten mutants of the version check's lock and record readers survive the Story's tests.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-version-drift-check-reads-the-skills-lock-an-plan.md`
  summary: Ten mutants of the version check's lock and record readers survive the Story's tests.
  evidence: 2026-12-12, the separate review of Story 83.9. The survivors are M03 in `_read_skills_lock`, M06 in `_core_installed`, M25 in `_module_records`, M33 and M34 in `_lock_source_versions`, M41 and M46 in `_suite_packages`, and M11, M12 and M18, whose sites no kept note names. The functions start at lines 617 (`_suite_packages`), 849 (`_lock_source_versions`), 1630 (`_read_skills_lock`), 1666 (`_core_installed`) and 1688 (`_module_records`) on the wave's branch; the review gave each one line less. Owner: a doctor follow-up (no Story is named).
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:1630
  origin: spec-deferred 22164019a2d6 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — more than about an hour: the ten survivors are mutants of five readers, `_read_skills_lock` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:1631`), `_core_installed` (line 1667), `_module_records` (line 1689), `_lock_source_versions` (line 850) and `_suite_packages` (line 618), and three of them (M11, M12, M18) have no recorded site; killing them means re-running the review's mutation set on a scratch copy to see each survivor, then a test per mutant

### DW-doctor-83-9-5: The installed-core reading compares only the oldest ref the lock holds, so core skills locked at mixed refs above the floor give a silent OK.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-version-drift-check-reads-the-skills-lock-an-plan.md`
  summary: The installed-core reading compares only the oldest ref the lock holds, so core skills locked at mixed refs above the floor give a silent OK.
  evidence: 2026-12-12, the separate review of Story 83.9. `_core_installed` returns one version for the BMAD-METHOD module skills, the oldest ref; a lock that holds one skill at an older release than the others, both at or above the floor, reports nothing about the older one. Owner: a doctor follow-up (no Story is named).
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:1666
  origin: spec-deferred 0a6b3f342dca — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — fixed: the floor is still judged at a module's oldest ref, and a module whose skills are locked at more than one ref is now named in the `bmad-method-manifest-divergence` WARN (`<code> (skills locked at A, B)`, evidence `mixed_refs`) instead of reading a silent OK (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:1748`); no check code is added; proved by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_method.py::test_one_modules_skills_locked_at_two_refs_above_the_floor_is_the_divergence_warn`

### DW-doctor-83-11: The joined reading sees only the covers the script reports as dangling: an entry's cover in an epic that declares no id is never checked by the script, so a cover of another initiative's id there is neither a cover there nor dangling

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-ticket-trace-and-spec-lint-are-doctor-sources-ad-plan.md`
  summary: The joined reading sees only the covers the script reports as dangling: an entry's cover in an epic that declares no id is never checked by the script, so a cover of another initiative's id there is neither a cover there nor dangling
  evidence: `_bmad/method/scripts/tickets.py:2331` checks an entry's covers only `if declared_set:` (its epic declares an id); `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py` joins the dangling covers the reports carry and reads no cover the reports leave out (Doctor keeps no coverage rule of its own)
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py:233
  origin: spec-deferred 668cf067add9 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — doctor Stories 84.3 and 84.4 change `sources/ticket_trace.py` later in this effort, so this lane does not edit it: the joined reading still takes only the covers the script reports dangling (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py:233`), and the script checks an entry's covers only when its epic declares an id (`_bmad/method/scripts/tickets.py:2331`)

### DW-doctor-83-11-2: ticket-trace-undeclared compares two readers of one grammar: the store adapter reads requirement lines by the id grammar of tickets.py, so an id form the script cannot parse (the rehearsal's colon forms) reads zero on both sides and raises nothing; only a repeated id or a divergence of the two readers raises it

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-ticket-trace-and-spec-lint-are-doctor-sources-ad-plan.md`
  summary: ticket-trace-undeclared compares two readers of one grammar: the store adapter reads requirement lines by the id grammar of tickets.py, so an id form the script cannot parse (the rehearsal's colon forms) reads zero on both sides and raises nothing; only a repeated id or a divergence of the two readers raises it
  evidence: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py` `_DECLARED_ID` follows `tickets.py`'s `DECLARED_ID_RE` (doctor Story 83.3); on the tree at `0dfdd0234d` every initiative's declared count equals its requirement lines (no undeclared finding)
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py:399
  origin: spec-deferred d7708dfd6dc4 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — doctor Stories 84.3 and 84.4 change `sources/ticket_trace.py` later in this effort, so this lane does not edit it: `ticket-trace-undeclared` still compares the adapter's reading with the script's under one grammar (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py:399`; `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:122` equals `_bmad/method/scripts/tickets.py:91`)

### DW-doctor-83-11-3: A mutant that turns the undeclared test into `declared < lines` survives, since the tests plant only a report that declares fewer ids than the ticket holds

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-ticket-trace-and-spec-lint-are-doctor-sources-ad-plan.md`
  summary: A mutant that turns the undeclared test into `declared < lines` survives, since the tests plant only a report that declares fewer ids than the ticket holds
  evidence: 2026-12-12, the separate review of Story 83.11 (28 mutants, 26 killed). `ticket_trace.py` line 399 compares `trace.declared != trace.requirement_lines`; no test plants a report that declares more ids than the ticket holds. The lead session gives it to Story 83.12 as fix-now work.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py:399
  origin: spec-deferred 7821e26ff0c6 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: a report that declares more ids than the ticket holds is planted, so the mutant `declared < lines` is killed: `src/shared/packages/pyforge-doctor/tests/unit/test_sources_ticket_trace.py::test_a_report_that_declares_more_ids_than_the_ticket_has_lines_is_undeclared_with_no_ok_row` (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_ticket_trace.py:198`, doctor Story 83.12; read 2026-12-18)

### DW-doctor-83-11-4: The non-zero exit of the script is pinned by no test that gives a valid JSON report with an exit of 1

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-ticket-trace-and-spec-lint-are-doctor-sources-ad-plan.md`
  summary: The non-zero exit of the script is pinned by no test that gives a valid JSON report with an exit of 1
  evidence: 2026-12-12, the separate review of Story 83.11. `ticket_trace.py` line 277 and `spec_lint.py` line 107 test `returncode != 0`; the unavailable tests plant an exit of 1 with output that is no JSON, so a mutant that drops the exit test survives. The lead session gives it to Story 83.12 as fix-now work.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py:277
  origin: spec-deferred c351469ecc32 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — obsolete: a run that exits 1 with a valid JSON report is planted in both sources' unavailable tests, the `exit-1-with-a-report` cases (`src/shared/packages/pyforge-doctor/tests/unit/test_sources_ticket_trace.py:303` and `src/shared/packages/pyforge-doctor/tests/unit/test_sources_spec_lint.py:177`, doctor Story 83.12; read 2026-12-18)

### DW-doctor-83-11-5: No test pins that neither source is in `detectors-ci`, in `doctor check`'s default set or in `monitor --fleet`'s axes

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-ticket-trace-and-spec-lint-are-doctor-sources-ad-plan.md`
  summary: No test pins that neither source is in `detectors-ci`, in `doctor check`'s default set or in `monitor --fleet`'s axes
  evidence: 2026-12-12, the separate review of Story 83.11. The review found the two sources in none of them (`scripts/detectors.py` `_DOCTOR_SOURCE_TASKS` holds neither, and no workflow runs them), but nothing holds that absence. The lead session gives it to Story 83.12, whose contract meta-tests can hold it, as fix-now work.
  location: scripts/detectors.py:271
  origin: spec-deferred 371b63a2da76 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-19 — obsolete: the absence the row asked a test to pin ended when doctor Stories 84.3 and 84.4 made both sources gates; `src/shared/packages/pyforge-doctor/tests/meta/test_public_contract.py::test_ticket_trace_and_spec_lint_are_detectors_ci_rows_and_neither_a_check_category_nor_a_monitor_axis` now holds that each is a `detectors-ci` row and neither is in `doctor check`'s default set or `monitor --fleet`'s axes, with its mutation tests beside it (`src/shared/packages/pyforge-doctor/tests/meta/test_public_contract.py:1520`, `scripts/detectors.py:388`; read 2026-12-19)

### DW-doctor-23-6: initiative-pyforge-doctor.md's CAP-53 annotation still reads "(ready 2026-09-17)" even as the underlying story spec advances.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-leftover-docs-fold-into-diataxis/tickets/story-map-names-publish-roots-do-not-mint-an-empty-viz-plan.md`
  summary: initiative-pyforge-doctor.md's CAP-53 annotation still reads "(ready 2026-09-17)" even as the underlying story spec advances.
  evidence: Confirmed pre-existing and systemic, not caused by this diff: every sibling CAP-48..54 annotation in the same block carries the identical stale "(ready 2026-09-17)" marker, including CAP-50 whose story (23.3) is already done. This diff doesn't touch SPEC.md; fixing the pattern is a separate, repo-wide reconciliation across all seven CAPs.
  location: _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/SPEC.md:222
  origin: spec-deferred 94ec64114609 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-doctor-30-3: initiative-pyforge-doctor.md's `surface:` list does not yet list the five new docs-* generator scripts + shared helper (Story 30.2 precedent: scripts/docs_map_render.py was added there directly). SPEC.md is hook-blocked from a hand-edit in this session (AGENTS.md: re-derive via `bmad-spec`, never hand-edit) and a station-Spec `bmad-spec` re-derivation is out of scope for this one story's dispatch.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-documentation-is-right-and-refreshing-it-is/tickets/story-the-reference-pages-are-generated-pixi-tasks-sta-plan.md`
  summary: initiative-pyforge-doctor.md's `surface:` list does not yet list the five new docs-* generator scripts + shared helper (Story 30.2 precedent: scripts/docs_map_render.py was added there directly). SPEC.md is hook-blocked from a hand-edit in this session (AGENTS.md: re-derive via `bmad-spec`, never hand-edit) and a station-Spec `bmad-spec` re-derivation is out of scope for this one story's dispatch.
  evidence: .memlog.md's 2026-09-24 entry already names the six new script paths under "Surface gains (surface: list): ...". Interim fix: allowlisted in scripts/spec_surface_allowlist.txt with a reason citing this story and the pending SPEC.md re-derivation. `python scripts/spec_surface_reconcile.py` reports OK with the allowlist entries in place.
  location: scripts/spec_surface_allowlist.txt
  origin: spec-deferred 523aab3190e9 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-doctor-83-12: The retired-path guard's baseline keeps six rows for the flag inventory's v6 capability join, which no Story owns: `scripts/flag_inventory.py` joins capabilities over each station's v6 `epics.md` and Spec folders, through `board._canonical_epics` and `capability_effect`'s v6 planning root, which only it reaches. On the folded tree it finds no Spec folder and reports no capability row at all.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-doctor-s-contract-skill-and-pages-say-what-the-s-plan.md`
  summary: The retired-path guard's baseline keeps six rows for the flag inventory's v6 capability join, which no Story owns: `scripts/flag_inventory.py` joins capabilities over each station's v6 `epics.md` and Spec folders, through `board._canonical_epics` and `capability_effect`'s v6 planning root, which only it reaches. On the folded tree it finds no Spec folder and reports no capability row at all.
  evidence: `src/shared/packages/pyforge-doctor/tests/meta/retired_planning_path_baseline.json` rows for `scripts/flag_inventory.py` (SPEC.md 2, epics.md 4, planning-artifacts 1), `sources/board.py` (epics.md 2, planning-artifacts 1) and `sources/capability_effect.py` (planning-artifacts 1). Moving the join to the initiative ticket's requirement lines and each entry's `covers` and plan `surface` (as `capability_effect`'s caller-reach check already reads them) is an L-sized change to a script of `spec-feature-flag-governance`.
  location: scripts/flag_inventory.py:666
  origin: spec-deferred 7e08c0ea5fd8 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — already fixed by doctor Story 83.15 (done): the flag inventory joins capabilities through the entries' `covers` on the ticket tree (scripts/flag_inventory.py:18), held by `tests/scripts/test_flag_inventory.py::test_a_cap_a_done_entry_covers_with_a_plan_surface_naming_a_verb_module_is_runtime`, and the retired-path guard's baseline keeps no row for `scripts/flag_inventory.py`, `sources/board.py` or `sources/capability_effect.py`: its two rows are the smoke-feed ones marshal Story 139.24 retires (src/shared/packages/pyforge-doctor/tests/meta/retired_planning_path_baseline.json:5).

### DW-doctor-83-12-2: The retired-path guard keeps the Tier-3 sprint-feed rows of the drift check and its reference copy while marshal's adapter-smoke scaffold still writes the feed (ruling (ae)); each goes when marshal retires the feed.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-doctor-s-contract-skill-and-pages-say-what-the-s-plan.md`
  summary: The retired-path guard keeps the Tier-3 sprint-feed rows of the drift check and its reference copy while marshal's adapter-smoke scaffold still writes the feed (ruling (ae)); each goes when marshal retires the feed.
  evidence: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py` line 385 and `scripts/bmad_drift_check.py` line 175 classify `sprint-status*.yaml`; marshal's `cli/adapters.py` `_materialize_smoke_scaffold` writes it.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:385
  origin: spec-deferred 13841aa99f57 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — waits on marshal: the guard's baseline still holds the two Tier-3 sprint-feed rows (`src/shared/packages/pyforge-doctor/tests/meta/retired_planning_path_baseline.json:5` and `:10`), and each goes only when marshal Story 139.24 stops marshal writing the feed (ruling (ae)); `sources/factory.py` classifies the feed at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:385`

### DW-doctor-83-12-3: The `sprint-ledger-sync` and `story-status-check` tasks still describe and read the v6 Tier-3 feed and tracked sprint ledger; the operator how-to `docs/how-to/one-chain-station-ops.md` no longer names them (a Story's status is its plan's `status:` since the conversion), and they go with marshal's sprint feed (ruling (ae)).

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-doctor-s-contract-skill-and-pages-say-what-the-s-plan.md`
  summary: The `sprint-ledger-sync` and `story-status-check` tasks still describe and read the v6 Tier-3 feed and tracked sprint ledger; the operator how-to `docs/how-to/one-chain-station-ops.md` no longer names them (a Story's status is its plan's `status:` since the conversion), and they go with marshal's sprint feed (ruling (ae)).
  evidence: `pixi.toml:1912` (`sprint-ledger-sync`, its description promotes each project's Tier-3 story-status map to the tracked `sprint-status-ledger.yaml`) and `pixi.toml:1441` (`story-status-check`, reads a sprint feed).
  location: pixi.toml:1912
  origin: spec-deferred 42f7d00c082f — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — shared file, and waits on marshal: `sprint-ledger-sync` still promotes the Tier-3 feed to a tracked ledger (`pixi.toml:1915`) and `story-status-check` still names a sprint feed (`pixi.toml:1444`); the task and its description go with marshal's sprint feed, marshal Story 139.24 (ruling (ae))

### DW-doctor-83-16: One cited `.md` path swapped for another still reads as the fold's rewrite of a path, so a commit that only repoints a citation from `docs/a.md` to `docs/b.md` in a file with no date of its own is read as bookkeeping

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-a-moved-or-reordered-line-is-code-not-a-citation-plan.md`
  summary: One cited `.md` path swapped for another still reads as the fold's rewrite of a path, so a commit that only repoints a citation from `docs/a.md` to `docs/b.md` in a file with no date of its own is read as bookkeeping
  evidence: 2026-12-17, planning this Story. `scripts/fleet_scan.py` `_CITED_PATH` masks every cited `.md` path to one token, and the fold's own rewrites of a path are of many shapes: a v6 `spec-<station>/SPEC.md` to the initiative ticket, a recomputed `../` path, a path below `_bmad-output/projects/` to one below the initiative (`rewrite_reference` in `scripts/bmad_v7_fold.py` and `rebase_moving`). No rule on the two paths alone tells a swap from a rewrite; only the commit can (a fold commit, as DW-doctor-83-10-3 proposes for a memlog line). Left open for that reason; the Story's other two cases, a changed number and a reordered line, are closed.
  location: scripts/fleet_scan.py:1440
  origin: spec-deferred 29484a29370d — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — marshal's file: `scripts/fleet_scan.py` is on marshal's and the testing charter's surface, not doctor's, so this lane does not edit it, and the row's own reading is that no rule on the two paths alone tells a swap from a rewrite: `_CITED_PATH` still masks every cited `.md` path to one token (`scripts/fleet_scan.py:1440`); a fold-commit test, as DW-doctor-83-10-3 proposes, is marshal's

### DW-doctor-83-16-2: `_CITED_ID` does not see the fold's backtick-quoted Spec name dropped with its id, a two-qualifier form or a lettered id, so 68 of the 1023 files of the citation rewrite `edef7ec09d` still read as edits, as they did before.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-a-moved-or-reordered-line-is-code-not-a-citation-plan.md`
  summary: `_CITED_ID` does not see the fold's backtick-quoted Spec name dropped with its id, a two-qualifier form or a lettered id, so 68 of the 1023 files of the citation rewrite `edef7ec09d` still read as edits, as they did before.
  evidence: 2026-12-17, the separate review of Story 83.16; the owner is a doctor Story of Epic 83. Of the 68, 51 drop a backtick-quoted Spec name with its id and 17 are a two-qualifier form, a lettered id or a qualified id in backticks; none is a code-stage file, so no board effect today.
  location: scripts/fleet_scan.py:1445
  origin: spec-deferred 1d36332d5431 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — marshal's file: `scripts/fleet_scan.py` is on marshal's and the testing charter's surface, not doctor's, so this lane does not edit it: `_CITED_ID` (`scripts/fleet_scan.py:1445`) still reads none of the three shapes the review named, so 68 files of the citation rewrite of 2026-12-17 (`scripts/cap_citation_rewrite.py --write` on the wave tip) read as edits; no board effect today

### DW-doctor-83-16-3: A literal `ID` or `PATH` word in a line masks the same as a cited id or path, and only the cited-count compare stops it; no test holds that compare, and the call site of `_is_citation_rewrite_commit` has no multi-hunk test.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-a-moved-or-reordered-line-is-code-not-a-citation-plan.md`
  summary: A literal `ID` or `PATH` word in a line masks the same as a cited id or path, and only the cited-count compare stops it; no test holds that compare, and the call site of `_is_citation_rewrite_commit` has no multi-hunk test.
  evidence: 2026-12-17, the separate review of Story 83.16; the owner is a doctor Story of Epic 83. Mutant M4 (drop the cited-count compare in `_is_citation_rewrite`) and a mutant that judges only the first hunk at the call site (`fleet_scan.py:1557`) both survived.
  location: scripts/fleet_scan.py:1481
  origin: spec-deferred ae54cb55baa3 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — marshal's file: `scripts/fleet_scan.py` is on marshal's and the testing charter's surface, not doctor's, so this lane does not edit it: `_is_citation_rewrite` (`scripts/fleet_scan.py:1465`) still has no test of the cited-count compare; the helper `_is_citation_rewrite_commit` (`scripts/fleet_scan.py:1489`) is tested with multi-hunk inputs (`tests/scripts/test_fleet_scan_fold_dating.py:396`), but its call site in `_content_touched_uncached` (`scripts/fleet_scan.py:1557`) has no test, so a mutant that judges only the first hunk there is untested

### DW-doctor-83-16-4: The number rule reads the first fold's map-driven renumber (`R1` written as `ATLAS-REQ-5`, commit `1030de6cba`) as an edit; harmless today, a note for a future run of the fold.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-a-moved-or-reordered-line-is-code-not-a-citation-plan.md`
  summary: The number rule reads the first fold's map-driven renumber (`R1` written as `ATLAS-REQ-5`, commit `1030de6cba`) as an edit; harmless today, a note for a future run of the fold.
  evidence: 2026-12-17, the separate review of Story 83.16; the owner is a doctor Story of Epic 83. On the fold commit 581 files flip from bookkeeping to edit, all `tickets.toml`, story plans and epic tickets, stages that are not content-dated, so no board effect.
  location: scripts/fleet_scan.py:1484
  origin: spec-deferred a93229f325ee — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — marshal's file: `scripts/fleet_scan.py` is on marshal's and the testing charter's surface, not doctor's, so this lane does not edit it: the number rule of `_is_citation_rewrite` (`scripts/fleet_scan.py:1465`) still reads the first fold's map-driven renumber of 2026-12-12 as an edit; harmless today (no content-dated stage), a note for a later fold

### DW-doctor-83-12-4: The public-contract test's Inputs check rejects only a row that names a retired literal, so an Inputs row naming a file its source no longer reads, but no retired literal, still passes.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-doctor-s-contract-skill-and-pages-say-what-the-s-plan.md`
  summary: The public-contract test's Inputs check rejects only a row that names a retired literal, so an Inputs row naming a file its source no longer reads, but no retired literal, still passes.
  evidence: 2026-12-17, the separate review of Story 83.12 (round 1); the owner is doctor. `_retired_reads` in `test_public_contract.py` tests each Inputs token against `_RETIRED_READS` only.
  location: src/shared/packages/pyforge-doctor/tests/meta/test_public_contract.py:1446
  origin: spec-deferred 4852e17e706c — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-18 — still-open — needs a rule decision: `_retired_reads` judges an Inputs token by the retired literals alone (`src/shared/packages/pyforge-doctor/tests/meta/test_public_contract.py:1435`); telling that a source no longer reads a file needs a definition of a read the AST can check (a path constant, a store-adapter call, a glob), and a stricter rule could red rows of `contract.md`, which is doctor's planning file and not this lane's to edit

### DW-doctor-83-12-5: `doctor check --durability`'s help still says the category reads "Marshal's tracked sprint ledgers", which the conversion archived.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-doctor-s-contract-skill-and-pages-say-what-the-s-plan.md`
  summary: `doctor check --durability`'s help still says the category reads "Marshal's tracked sprint ledgers", which the conversion archived.
  evidence: 2026-12-17, the narrow re-review of Story 83.12's fixes; the owner is doctor. The help text is in `pyforge/doctor/__main__.py`.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/__main__.py:146
  origin: spec-deferred 17ad9236385d — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — fixed: `doctor check --durability`'s help says the category judges the committed plans (doctor Story 83.5), not Marshal's archived sprint ledgers (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/__main__.py:146`); proved by `src/shared/packages/pyforge-doctor/tests/unit/test_cli_check.py::test_check_help_says_durability_reads_the_committed_plans`

### DW-doctor-83-12-6: The herald `DW-FU-15-1` live regression of the chain source's spec resolution builds its row from a constant and never reads herald's live ledger row, so a change of that row goes unseen.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-doctor-s-contract-skill-and-pages-say-what-the-s-plan.md`
  summary: The herald `DW-FU-15-1` live regression of the chain source's spec resolution builds its row from a constant and never reads herald's live ledger row, so a change of that row goes unseen.
  evidence: 2026-12-17, the narrow re-review of Story 83.12's fixes; the owner is doctor. The test pins the v6 `source_spec` as `ABSENT` from its own spelling.
  location: src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_source_spec_resolution.py:36
  origin: spec-deferred ae7b85e5edf3 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — test-only fix: the live regression now reads herald's `DW-FU-15-1` row from herald's ledger through the store adapter and holds its `source_spec` equal to the fixture's constant, so a change of that row reds (`src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_source_spec_resolution.py::test_the_regression_reads_heralds_live_row`); red with the constant changed

### DW-doctor-83-15: board keeps two v6 citation parsers no caller reaches: `_cited_cap_ids_by_spec` and `_spec_slug_anchor_pattern` (with `_expand_cap_token` and `_CAP_CITATION_RE`, which only they and one test reach). They had no caller before this Story; they are not this join's.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-flag-inventory-joins-capabilities-through-th-plan.md`
  summary: board keeps two v6 citation parsers no caller reaches: `_cited_cap_ids_by_spec` and `_spec_slug_anchor_pattern` (with `_expand_cap_token` and `_CAP_CITATION_RE`, which only they and one test reach). They had no caller before this Story; they are not this join's.
  evidence: `git grep -n _cited_cap_ids_by_spec` over `src/` and `scripts/` names only its definition in `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py`.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:183
  origin: spec-deferred 7279eacee032 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — fixed: board's two v6 citation parsers no caller reaches, `_cited_cap_ids_by_spec` and `_spec_slug_anchor_pattern`, are deleted with `_expand_cap_token` and `_CAP_CITATION_RE`, their only users, and the `bisect` import only they used (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:115`); the constants `capability_effect` imports stay; proved by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_completeness.py::test_board_keeps_no_v6_citation_parser`

### DW-doctor-83-15-2: capability_effect keeps a `SPEC.md` reader no source reaches: `parse_spec_capability_verified_rows` with `_parse_spec_frontmatter_status`, `_capabilities_section_body` and `_parse_cap_blocks`; only its own tests call it since doctor Story 83.3 moved the verified-line read to the initiative ticket.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-flag-inventory-joins-capabilities-through-th-plan.md`
  summary: capability_effect keeps a `SPEC.md` reader no source reaches: `parse_spec_capability_verified_rows` with `_parse_spec_frontmatter_status`, `_capabilities_section_body` and `_parse_cap_blocks`; only its own tests call it since doctor Story 83.3 moved the verified-line read to the initiative ticket.
  evidence: `git grep -n parse_spec_capability_verified_rows` names its definition in `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py` and five calls in `src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_verified.py`.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py:191
  origin: spec-deferred 7516c61ee4f4 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — fixed: the v6 `SPEC.md` reader no source reached is deleted, `parse_spec_capability_verified_rows` with `_parse_spec_frontmatter_status`, `_capabilities_section_body`, `_parse_cap_blocks` and `_SPEC_STATUS_RE` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py:132`), with the three heading patterns only it used from `sources/board.py`; its eight tests are restated over the ticket tree's `iter_capability_verified_rows`, the one quoted-status case of the v6 frontmatter parser dropped with it; proved by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_verified.py::test_the_v6_spec_md_reader_is_gone`

### DW-doctor-83-15-3: The prefixes of the unifying-strategy Spec's `pap` and `daf` id spaces (PLTFRM, ACCEL) read under their prefix, not under a Spec slug, in the steward report and in caller reach's findings: `_prefix_specs` keeps the prefix table's `CAP`-space rows only.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-flag-inventory-joins-capabilities-through-th-plan.md`
  summary: The prefixes of the unifying-strategy Spec's `pap` and `daf` id spaces (PLTFRM, ACCEL) read under their prefix, not under a Spec slug, in the steward report and in caller reach's findings: `_prefix_specs` keeps the prefix table's `CAP`-space rows only.
  evidence: `docs/governance/flag-inventory/pyforge-steward.md` holds `### ACCEL (in-progress)` and `### PLTFRM (in-progress)`; `docs/foundry/capability-id-map.yaml` gives both to `pyforge-unifying-strategy` with `space: "daf"` and `"pap"`.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py:216
  origin: spec-deferred 48f5e953390a — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — fixed: `_prefix_specs` keeps every id space's rows of the prefix table, so the unifying strategy's `PLTFRM` and `ACCEL` prefixes read under `pyforge-unifying-strategy` in caller reach's findings and the verified rows, as `CAP` prefixes do (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py:142`); the flag inventory's checked-in steward report is regenerated by its owner (lane proposal); proved by `src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_verified.py::test_a_prefix_of_another_id_space_reads_under_its_spec_slug`

### DW-doctor-30-6: Steward's estate reconcile watches `docs/map.yaml` under the comment "the docs generators restamp the map entry of each page they write", which no generator does after this Story

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-documentation-is-right-and-refreshing-it-is/tickets/story-the-docs-generators-stop-writing-a-stamp-into-do-plan.md`
  summary: Steward's estate reconcile watches `docs/map.yaml` under the comment "the docs generators restamp the map entry of each page they write", which no generator does after this Story
  evidence: `src/shared/packages/pyforge-steward/src/pyforge/steward/estate_reconcile.py` `WATCH_PATHS` lists `docs/map.yaml` so the reconcile fingerprints it; a page's row can still change (a new page), so the path may stay, the comment is false. Steward's file, not this Story's.
  location: src/shared/packages/pyforge-steward/src/pyforge/steward/estate_reconcile.py:43
  origin: spec-deferred b79e18141fd0 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — already fixed at the integration of doctor Story 30.6 (done): the comment beside `docs/map.yaml` in steward's estate reconcile says no docs generator writes it (src/shared/packages/pyforge-steward/src/pyforge/steward/estate_reconcile.py:43).

### DW-doctor-ep-2026-12-19-1: deferred-work-check and hunk-survival still accept a commit SHA as a resolution citation, which operator ruling (ep) of 2026-12-19 rules out

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-rule-an-agent-learns-reaches-every-harness/tickets/story-the-private-only-rules-reach-their-topic-hubs-with-plan.md`; the review of scribe Story 46.1, finding L1
  summary: deferred-work-check and hunk-survival still accept a commit SHA as a resolution citation, which operator ruling (ep) of 2026-12-19 rules out
  evidence: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:5199` (`_MISSING_WHERE = "a path:line or a commit SHA"`), `:5208` (`_cites_where` takes `_RESOLUTION_SHA_RE`) and `:5214` (`_cites_fact` too); `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py:871` (a planning-only `fixed:` line passes when a SHA it names changed code) and `:955` (the unbacked-fix FAIL asks the agent to name the fix's commit). Since scribe Story 46.1, `docs/how-to/run-a-deferral-burn-down.md` § 3 asks for path:line only and says a `fixed:` line goes in the fix commit itself.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:5199
  origin: the review of scribe Story 46.1 (2026-12-19), finding L1, under operator ruling (ep) of 2026-12-19, 'path:line only (Recommended)'
  fix: for lines dated on or after a new cutoff, stop counting a SHA alone as the fix's location in `_cites_where` and `_cites_fact`, make the unbacked-fix FAIL say to write the line in the fix commit, and restate the tests that pin the SHA form; lines before the cutoff stay counted, not judged.
  owner: doctor
  severity: low
  promoted: 2026-12-19 — the review follow-up of scribe Story 46.1 (lane sr-46-1-promote)
  status: open

### DW-doctor-2026-12-23-1: spec-surface hashes raw worktree bytes, so a CRLF worktree can green local preflight and red CI

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-harness-finds-current-bmad-v7-knowledge/tickets/story-live-bmad-surfaces-read-only-7-3-0.md`
  summary: spec-surface hashes raw worktree bytes, so a CRLF worktree can green local preflight and red CI
  evidence: PR #10 (2026-12-23): local `test-ci-meta` passed 8358; CI `cfe-meta` failed `test_spec_surface_check_green` on `.agents/skills/bmad-brainstorming/assets/brain-methods.csv`. `git ls-files --eol` showed `i/lf w/crlf attr/text=auto`. Stamp hash `ae60d3c11ec9c9d531ad505ec075fb47b5b312fd` (CRLF); CI hash `6c95f4b34ec98edfd1ecdbdfedf658c169de0338` (LF). Hasher: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:1916`.
  location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:1916
  origin: PR #10 CI fail on cfe-meta, 2026-12-23; operator asked to record the later fix
  fix: hash the bytes a fresh checkout writes, or the git-cleaned blob (`git hash-object --path`); add a test that plants `i/lf` + `w/crlf` on a governed text file; restamp every Spec baseline in the same change; widen the `.bat` stamp rule to any worktree/checkout eol mismatch
  owner: doctor
  severity: medium
  status: open

### DW-doctor-89-3: The chain standard's companion promises no deferred-work family named by a topic word after the last fold, and the ledgers hold 33 families named by a word or a lane letter instead of a station

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-three-guild-rules-hold-for-work-built-under-bmad-v7/tickets/story-the-chain-standard-draws-the-v7-tree-result.md`
  summary: The chain standard's companion promises no deferred-work family named by a topic word after the last fold, and the ledgers hold 33 families named by a word or a lane letter instead of a station
  evidence: Counted on 2026-12-24 on branch `w46-guild` over the eight tracked ledgers. A row is a heading of level two to four that starts with `DW-`; its family is the run of letters its id opens with, station names left out; its status is the last status line of its block. That gives 33 families with 1,307 rows, 377 of them open. `FU` holds 946 rows and `FRR` 206. The others are AD, AUD, BL, BMAD, BOARD, CANOPY, CC, CHAIN, COVERAGE, CROSS, DASHBOARD, HYGIENE, LEDGER, OM, OPS, PRESENTON, RT, SPRINTPLAN, STATUS, SURFACE, SYNC, VOCAB and the lane letters A to I. A further 448 rows have an id that opens with a number and are not among the 33. The promise is the success clause of CHNSTN-CAP-9 at `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/capabilities-pyforge-guild/capabilities-pyforge-guild.md:133`, and section 6 of the chain standard says the families were to re-key through the fold map. Fix: either re-key the families to station ids through a re-key map for each initiative, or change the clause through `bmad-agent-po` with a memlog decision.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/capabilities-pyforge-guild/capabilities-pyforge-guild.md:133
  origin: spec-deferred ee80e34b0f59 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-doctor-89-3-2: Three persona overrides and one how-to page still teach the v6 arrow form `← CAP-m`, which doctor's resolver reads as unprefixed

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-three-guild-rules-hold-for-work-built-under-bmad-v7/tickets/story-the-chain-standard-draws-the-v7-tree-result.md`
  summary: Three persona overrides and one how-to page still teach the v6 arrow form `← CAP-m`, which doctor's resolver reads as unprefixed
  evidence: Read on 2026-12-24. `_bmad/custom/bmad-agent-pm.toml:19` tells a PRD author to write `← CAP-m` or `← spec-<x> CAP-m`; `_bmad/custom/bmad-agent-po.toml:14` writes `FR-n ← CAP-m`; `_bmad/custom/bmad-agent-dev.toml:55` asks a reviewer about an added `← CAP-m` arrow; `docs/how-to/one-chain-station-ops.md:52` writes `FR-n ← CAP-m`. Section 12 of the chain standard says the v6 forms no longer resolve, reason `unprefixed`. Run on this tree: `_SpecIndex.resolve` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/one_chain.py:705`) returns `unprefixed` for the cites of `← CAP-1` and `← spec-pyforge-doctor CAP-1`, and resolves `← DOCTOR-CAP-1`. Line 19 of the pm override also names the skill `bmad-spec` and the file `spec-pyforge-<s>/SPEC.md`: `.agents/skills/bmad-spec` does not exist, and a `find` for folders named `spec-pyforge-*` lists none outside `archive-v6/` and `archive/`. DW-steward-165-9-5 holds the same arrow form for `_bmad/custom/bmad-build.toml`, a file that `ls _bmad/custom/` does not list. Fix: write `← <PREFIX>-CAP-m` in the four places.
  location: _bmad/custom/bmad-agent-pm.toml:19
  origin: spec-deferred 741b78aaa825 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-doctor-89-3-3: Three rules of the chain standard are not met on the tree and each needs a ruling: station Dreams that read `realized`, a roster comment that calls `in-progress` grandfathered, and memlog types outside the closed thirteen

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-three-guild-rules-hold-for-work-built-under-bmad-v7/tickets/story-the-chain-standard-draws-the-v7-tree-result.md`
  summary: Three rules of the chain standard are not met on the tree and each needs a ruling: station Dreams that read `realized`, a roster comment that calls `in-progress` grandfathered, and memlog types outside the closed thirteen
  evidence: Read on 2026-12-24. (1) Section 4 of the chain standard says a station Dream never reads `realized`; `docs/dreams/pyforge-doctor.md:5`, `docs/dreams/pyforge-herald.md:5` and `docs/dreams/pyforge-warden.md:5` read `status: realized`. (2) Section 4 says the rebase ended the grandfathering of `in-progress` and that it is the station ticket's word now; `docs/governance/guild-roster.json:205` and `:230` to `:233` call it grandfathered and say no new Spec may be minted at it, and `:252` to `:254` list it in `spec_statuses_grandfathered`. (3) Section 5 gives the memlog entry type as a live enum of 13. A scan of the nine initiative memlogs finds 12,420 entry lines. 17 of them open with a word outside the thirteen: gap (`initiative-pyforge-marshal/.memlog.md:179`), finding (`initiative-pyforge-scribe/.memlog.md:116`), requirement (`initiative-pyforge-doctor/.memlog.md:1658`), amendment-proposed and open (`initiative-pyforge-guild/.memlog.md:6` and `:10`), input and fix (`initiative-pyforge-marshal/.memlog.md:116` and `:1286`), shipped (`initiative-pyforge-steward/.memlog.md:2541`). One more opens `(event,` followed by a date (`initiative-pyforge-doctor/.memlog.md:434`). The memlogs of PRDs, briefs, spines and epics were not scanned. Fix: a ruling for each, then change the standard or the tree to match.
  location: docs/governance/guild-roster.json:230
  origin: spec-deferred 49ba2c2379ad — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-doctor-89-3-4: The Dreams README still sends a reader to each station's `sprint-status-ledger.yaml` for live status, and the tree keeps those files as `archive-v6/` copies

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-three-guild-rules-hold-for-work-built-under-bmad-v7/tickets/story-the-chain-standard-draws-the-v7-tree-result.md`
  summary: The Dreams README still sends a reader to each station's `sprint-status-ledger.yaml` for live status, and the tree keeps those files as `archive-v6/` copies
  evidence: Read on 2026-12-24. `docs/dreams/README.md:37`, `:105` and `:109` name `sprint-status-ledger.yaml` as where epic and story progress is read, and line 109 says `fleet-picture` derives its report from it. A `find` for `sprint-status-ledger.yaml` outside `.pixi` lists eight files, each under an initiative's `archive-v6/`, and `scripts/fleet_picture.py:10` to `:12` says the report is measured from the ticket tree. Fix: name the ticket tree and `fleet-picture` in the three places.
  location: docs/dreams/README.md:37
  origin: spec-deferred 09bd94febd59 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-doctor-89-3-5: Since the move to BMAD v7 no tool and no step moves a capability's marker from `ready` to `shipped`

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-three-guild-rules-hold-for-work-built-under-bmad-v7/tickets/story-the-chain-standard-draws-the-v7-tree-result.md`
  summary: Since the move to BMAD v7 no tool and no step moves a capability's marker from `ready` to `shipped`
  evidence: Measured on 2026-12-24 on branch `w46-guild`. The marker is the `marker` field of `docs/foundry/capability-id-map.yaml` (1,000 rows: 789 shipped, 79 ready, 75 retired, 57 empty). The newest `(shipped <date>)` in it is 2026-12-03, and the move's rulings are dated 2026-12-06. Across the 13 commits that changed the map since this history begins (`ca9c1759`, 2026-12-20) no marker moved from ready to shipped. STEWRD-CAP-211 (steward Story 170.5), STEWRD-CAP-212 (171.1), STEWRD-CAP-213 (172.2), DOCTOR-CAP-113 (doctor 59.9), DOCTOR-CAP-114 (87.1) and SCRIBE-CAP-43 (scribe 46.5) each read `(ready <date>)` while every entry whose `covers` names it reads `done`. In all, 55 ready rows have covering entries that all read `done`; a done Story is not by itself proof that a success clause is met. The assignments of a row's `marker` in `scripts/bmad_v7_fold.py` (lines 373, 1204, 1254 and 1676) and `scripts/bmad_v7_fold_guild.py` (line 186) each take it from a Spec's text or a ticket line; `appended_row` writes `(ready <today>)` when the line holds none. `--repair` writes a station row's marker back from its archived v6 Spec: that step (`repair_markers`, called alone) run on a scratch copy of the map and those Specs turned MARSHL-CAP-47's `(retired 2026-12-23: ...)` back into `(shipped 2026-09-16)`. `grep -rn capability-id-map` over `_bmad/custom` and `.agents/skills/bmad*` prints nothing. The rule left unmet is at `AGENTS.md:8`, item 2 of `docs/reference/agents-md-on-trigger.md`, and sections 2, 3 (step 7) and 4 of the chain standard. Whether a tool moves the marker or the status is derived from Stories was the operator's to rule; on 2026-12-24 the operator chose the option Tool plus check, and steward Story 179.1 carries it.
  location: scripts/bmad_v7_fold.py:1652
  origin: spec-deferred a8d6795207a5 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-doctor-89-3-6: Capability markers do not meet section 4 of the chain standard: 57 capabilities carry none, and 186 carry text outside the three closed qualifiers

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-three-guild-rules-hold-for-work-built-under-bmad-v7/tickets/story-the-chain-standard-draws-the-v7-tree-result.md`
  summary: Capability markers do not meet section 4 of the chain standard: 57 capabilities carry none, and 186 carry text outside the three closed qualifiers
  evidence: Measured on 2026-12-24 on `docs/foundry/capability-id-map.yaml`. 57 rows have an empty marker: GLDCHR 8 of 8, GATCOV 3 of 4, FTFLAG 7 of 7, CHNSTN 11 of 11, UNIFY 21 of 21, PLTFRM 6 of 6 and ACCEL 1 of 1; the first is at line 2144. Section 4 says a capability carries exactly one marker. Of the 868 `ready` and `shipped` markers, 186 hold text after the date that is none of `not met`, `operator act open` and `superseded by CAP-n` (for example an `amended` note, `extends CAP-5` or a Story number), while section 4 names those three qualifiers and says no other marker exists. Fix: a ruling on each, then give the 57 a marker and either allow the remarks or move them out of the markers.
  location: docs/foundry/capability-id-map.yaml:2144
  origin: spec-deferred de025d361d2d — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-doctor-89-3-7: Names and identifiers the tree writes do not meet sections 5 and 6 of the chain standard: deferred-work ids, station finding ids, open questions, one detector task and marshal's commit subjects

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-three-guild-rules-hold-for-work-built-under-bmad-v7/tickets/story-the-chain-standard-draws-the-v7-tree-result.md`
  summary: Names and identifiers the tree writes do not meet sections 5 and 6 of the chain standard: deferred-work ids, station finding ids, open questions, one detector task and marshal's commit subjects
  evidence: Measured on 2026-12-24. Deferred work: of the 2,995 `DW-` headings the ledgers held before this Story's six further rows, none had the form `DW-<STATION>-<n>`; 1,236 open with the station in lower case (as `DW-doctor-89-3`, which `scripts/deferred_work_intake.py` minted), 4 are upper case with more parts and 1,755 do not open with a station name. Finding ids: section 6 gives `<STATION>-<n>` such as `MARSHAL-033`; marshal's source holds 348 distinct `MRS-` ids (among them `MRS-STATUS-019`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/ticket_status.py:67`) and no `MARSHAL-<n>` one. Open questions: section 6 gives `OQ-n`, closed in frontmatter; the initiative tickets of doctor, herald, marshal, steward and warden hold `Open question:` lines in their bodies, and `grep -cE 'OQ-[0-9]+'` reads 0 on each of the nine tickets. Detector task: section 5 gives `<noun>-check`, and `scripts/detectors.py --list` names one task without the suffix, `governance-currency`. Commit subjects: section 5 allows `type(scope):` under `recipes/` and the CFE changelog; marshal writes `marshal: ...` subjects (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land.py:1331`). Fix: a ruling for each form, then change the standard or the tree to match.
  location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land.py:1331
  origin: spec-deferred 212ed3d717ee — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-doctor-89-3-8: Capabilities minted since 2026-12-19 are recorded as `decision` memlog entries, not `capability` ones, and some recent success clauses name no exit code

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-three-guild-rules-hold-for-work-built-under-bmad-v7/tickets/story-the-chain-standard-draws-the-v7-tree-result.md`
  summary: Capabilities minted since 2026-12-19 are recorded as `decision` memlog entries, not `capability` ones, and some recent success clauses name no exit code
  evidence: Section 2 of the chain standard says a capability cites its Dream section in a `capability` entry of the initiative's memlog, and that its success names the command or test and the exit code. Measured on 2026-12-24: of the 31 id-map rows marked `(ready <date>)` with a date of 2026-12-19 or later, none has a `(capability ...)` memlog entry that names its id, and each is named by a `decision` entry (for example STEWRD-CAP-211 in steward's memlog, line 3359). Of the 158 capabilities whose ready or shipped marker is dated 2026-11-02 or later, 51 have a success text in the companion without the word `exit`. That counts a word, so a clause that states its result another way is in the 51 too. Fix: write a `capability` entry at the mint and name the exit code in the clause, or rule that the standard changes.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md:3359
  origin: spec-deferred edae63a75c8a — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-doctor-89-3-9: Section 11 of the chain standard says no other archive location is used, and each of the nine initiatives keeps its v6 records in `archive-v6/`

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-three-guild-rules-hold-for-work-built-under-bmad-v7/tickets/story-the-chain-standard-draws-the-v7-tree-result.md`
  summary: Section 11 of the chain standard says no other archive location is used, and each of the nine initiatives keeps its v6 records in `archive-v6/`
  evidence: Read on 2026-12-24. `ls` lists `archive-v6/` under all nine initiative folders: the v6 epic list, sprint ledger and Specs for the eight stations, and the Specs for the guild (marshal and warden hold `retros` too). Section 1 of the standard draws the folder, and section 11 says everything the fleet retires goes to `archive/<original path>` and no other archive location is used. Fix: a ruling, either to except `archive-v6/` in the rule or to move the copies.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md:388
  origin: spec-deferred 93b39b539193 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-doctor-89-3-10: The architect override still says a Constraint is minted as a capability through `bmad-spec`, a skill that is not installed

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-three-guild-rules-hold-for-work-built-under-bmad-v7/tickets/story-the-chain-standard-draws-the-v7-tree-result.md`
  summary: The architect override still says a Constraint is minted as a capability through `bmad-spec`, a skill that is not installed
  evidence: Read on 2026-12-24. `_bmad/custom/bmad-agent-architect.toml:13` says a Constraint that promises a visible guarantee is minted as a CAP through `bmad-spec`, and `ls -d .agents/skills/bmad-spec` finds no such folder. Section 12 of the chain standard says the same rule travels in that file, and requirement lines are written through `bmad-agent-po`. `DW-doctor-89-3-2` holds the same name in the pm override. Fix: name `bmad-agent-po` there.
  location: _bmad/custom/bmad-agent-architect.toml:13
  origin: spec-deferred ae80ad756e58 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
