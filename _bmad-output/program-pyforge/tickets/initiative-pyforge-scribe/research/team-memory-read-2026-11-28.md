---
chain: pyforge-scribe
created: 2026-11-28
updated: 2026-11-28
status: final
type: audit
title: "Team memory read 2026-11-28: every record, its rule and its home"
companion: "docs/dreams/pyforge-scribe.md (Realization log, the 2026-11-28 entry); _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-session-loads-the-hubs-not-every-record/tickets/story-team-memory-moves-into-hubs-and-what-a-check-or-plan.md"
---

# Team memory read, 2026-11-28

The evidence Story 37.1 applies. On 2026-11-28 `.claude/memory/MEMORY.md` held 171 lines and about 36 KB for 147
records (64 feedback, 78 project, 5 reference) at main `b6572a4655`. Two read-only passes classified every record:
one split the feedback files into their numbered items and grouped them by topic and duplicate cluster; the other
classified every project and reference record by kind, checked whether it still holds, and found its durable home.
A claim marked enforced or documented names a path that a grep confirmed. The tables are the passes' own output,
kept whole so the moves can be traced; Story 37.1's commits record which records moved and where.

Growth of the index (lines, from `git show <commit>:.claude/memory/MEMORY.md`): 59 on 2026-10-02, 206 on 2026-10-12,
pruned to 79 (commit `af2d5799d7`); 141 on 2026-11-05, pruned to 108 on 2026-11-13 (Story 32.2); 119 on 2026-11-23,
171 on 2026-11-28. Every landing PR of the week of 2026-11-23 captured a "Traps met …" record and a "… LANDED" record.

What Claude Code loads: auto memory's own `MEMORY.md` is cut at 200 lines or 25 KB, whichever comes first; a file
pulled in by an `@` import in `CLAUDE.md` is loaded whole, and Claude Code warns when an instruction file passes 200
lines (code.claude.com/docs/en/memory). The cost of this index is the tokens every session pays.

## Feedback: topics, classes and duplicate clusters

### Method and deviations

- 29 `traps-met-*` files split on their numbered items: **233 items** (not ~250).
- 35 single-rule files: 30 kept as one item. Deviation: 5 of them are numbered episode lists of the same shape as the trap files (`dispatch-landing-traps-learned-2026-10-07` 7, `landing-traps-learned-2026-10-11-12` 5, `attended-nkp-bring-up` 5, `attended-nkp-pack-install` 10, `running-skf-update-skill` 17) and were split too; 10 more carry a second, separate lesson ('Also:', 'Related trap:') and were split in two. Non-trap items: **83** (35 if counted one per file).
- Total: **316 items** across 64 files; ids are `<tag>#<n>` (tag-to-file map is the `source_file` column).
- `enforced-by`: set only where grep confirmed the named check exists in the tree (test, detector script, hook, or code that refuses). `documented-in`: only where grep confirmed the rule text in AGENTS.md, CLAUDE.md, agent-instruction-notes.md, docs/how-to/*.md or a SKILL.md.
- A 'distinct rule' = one duplicate cluster, or one unclustered item; episodes and the three FALSE NOW items are excluded.

### Taxonomy (14 topics)

| topic | items | rule / fact / episode | enforced | documented | distinct rules | distinct with a verified home |
|---|---:|---|---:|---:|---:|---:|
| chain-planning | 30 | 28 / 1 / 1 | 21 | 5 | 16 | 10 |
| skills-tooling | 29 | 27 / 2 / 0 | 6 | 6 | 28 | 9 |
| ci-sharding-durations | 27 | 25 / 2 / 0 | 2 | 0 | 15 | 2 |
| preflight-gates | 25 | 19 / 2 / 4 | 6 | 12 | 16 | 10 |
| test-design | 24 | 24 / 0 / 0 | 3 | 0 | 20 | 3 |
| pixi-envs | 23 | 19 / 4 / 0 | 5 | 2 | 17 | 6 |
| ci-workflows | 23 | 18 / 5 / 0 | 5 | 1 | 19 | 6 |
| landing-ledger | 23 | 22 / 1 / 0 | 0 | 6 | 13 | 5 |
| deploy-platform-security | 23 | 19 / 3 / 1 | 4 | 13 | 20 | 14 |
| perf-measurement | 23 | 23 / 0 / 0 | 0 | 2 | 14 | 2 |
| docs-pages | 19 | 19 / 0 / 0 | 14 | 0 | 10 | 5 |
| station-contracts | 17 | 17 / 0 / 0 | 14 | 0 | 12 | 9 |
| spec-surface | 16 | 16 / 0 / 0 | 12 | 7 | 5 | 2 |
| git-worktree-hooks | 14 | 14 / 0 / 0 | 7 | 0 | 10 | 4 |
| **total** | **316** | 290 / 20 / 6 | 99 | 54 | 215 | 87 |

### Counts by class

- rule: 290  
- fact: 20 (3 of them marked FALSE NOW)  
- episode: 6

Trap files are almost all rules (213 rule, 16 fact, 4 episode): the episodic shape is in the file framing, not the items.

### Enforcement and documentation

- Items with a verified enforcer: **99** of 316.
- Items with a verified doc home: **54** of 316 (16 have both).
- Distinct rules: **215**; with a verified home of either kind: **87**; with none: **128**.
- Docs outside the named set that already hold many rules (not counted above): `tests/durations/README.md` (about 10 of the 27 ci-sharding items: runner-time method, from-empty under 4 xdist workers, herald after docs-site-install, offline scoring, wall >= heaviest group); `_bmad-output/projects/pyforge-doctor/CHAIN-CURRENCY-RUNBOOK.md` (cited by capmint#1); `docs/how-to/host-nebari.md` holds 13 of the 15 NKP items and is counted.
- Enforced items are mostly 'X reds when you forget Y' (station-contracts, chain-planning, docs-pages, spec-surface): the test already names the remedy, so memory adds only the advance warning. Candidates for one-line pointers rather than prose.

### Duplicate clusters

38 clusters cover 137 items. Largest first.

- **C2 spec-surface co-governors** (12; spec-surface): nextgov#1, fullpath#1, defects11#6, plugin#5, gitops#6, speedbud#6, exitdom#7, checkout#5, bmadlint#6, pfci1#7, onepixi#11, skf#14  
  Merged: Name every changed path in full on the memlog of every Spec governing it (check baseline hashes), then scoped-stamp each, one at a time, re-reading each stamp's diff.
- **C1 docs-currency re-verify** (10; docs-pages): levers1#3, defects11#5, blockers15#7, docfix#5, gitops#7, exitdom#1, pfci1#9, python1#8, liveshard#7, platshard#8  
  Merged: After committing any file a page lists under sources: (pixi files, workflows, generators, cited modules), re-verify each page, move verified:, memlog doctor, scoped stamp; repeat for second-hop pages.
- **C14 Tier-3 feed copies** (8; landing-ledger): levers1#5, cleanup#1, cleanup#2, liveshard#10, plugin#4, python1#11, heraldshard#10, platshard#7  
  Merged: Worktree Tier-3 feeds are missing or stale: seed from the last writer, a bare hand sync, diff exact keys, copy back, delete the copy, then workspace clean --delete.
- **C23 durations from runner** (6; ci-sharding-durations): levers2#1, heraldshard#2, platshard#3, bench#5, liveshard#1, liveshard#4  
  Merged: Write durations files from runner times (never-merged dispatch probe); the laptop fallback stores from empty under 4 xdist workers; score offline first.
- **C28 measure job anatomy on the runner** (6; ci-sharding-durations, ci-workflows): liveshard#8, atlasshard#3, svcwait#4, levers2#10, checkout#2, heraldshard#1  
  Merged: Measure a job's setup, collection and start-up against its tests on the runner, and read the gain from the PR's own CI run.
- **C3 chain-currency cascade** (5; chain-planning, spec-surface): memlogcur#1, capmint#1, defects11#2, blockers15#6, flagspeed#6  
  Merged: A memlog append, research/ file, CAP mint or Spec amendment trips chain-currency's 2-day gate: re-stamp brief, PRD, spine, epics same commit with a Currency reconciliation note.
- **C6 pre-run before full preflight / keep-going** (5; preflight-gates): python1#9, heraldshard#11, sweep#7, herald55#1, platshard#5  
  Merged: Full preflight stops at the first red: pre-run station halves, scripts lanes, cutover plan --append, TEA matrix and scribe-pg-up, or pass `-- --keep-going`.
- **C7 steward test registration** (5; station-contracts): pfci1#5, exitdom#2, speedbud#4, docfix#3, pfci2#2  
  Merged: A new steward test module needs an oracle-map.md row and qualified CAP docstrings; new env vars need contract.md rows; repo-root reads need ROOT_HANDOFF_INPUTS.
- **C27 benchmark noise** (5; ci-sharding-durations, perf-measurement): bench#2, bench#3, bench#7, liveshard#5, astro#6  
  Merged: Alternate settings, run each at least twice, read CPU beside wall time, never compare a first run with later ones.
- **C29 profile first** (5; perf-measurement): levers1#1, sweep#1, flagspeed#1, pfci1#3, speedbud#1  
  Merged: Profile (confirm with wall time) and find the floor before sharding, tuning or caching.
- **C5 TEA story matrix** (4; chain-planning): blockers15#5, docfix#2, sweep#10, bmadlint#4  
  Merged: After minting a Story or editing a story spec, run `_bmad/scripts/bmad_tea_playwright.py --project pyforge-<s>` and keep other stations' refreshed fingerprints.
- **C9 qualified citations** (4; chain-planning): memlogcur#2, onepixi#10, cliren#7, docfix#4  
  Merged: Qualify every cross-spine CAP/AD citation with a colon (spec-pyforge-steward:STEWRD-CAP-153) and never cite unminted CAPs in research/ or memlogs.
- **C21 pinned pixi + clean clone** (4; pixi-envs): lockstr#1, pinnedpixi#1, python1#4, checkout#4  
  Merged: Lock only with the pinned pixi via pixi exec and prove `pixi install --locked` in a `git clone --shared` clone.
- **C22 diff lock, hold movers** (4; pixi-envs): pinnedpixi#2, onepixi#2, onepixi#5, python1#3  
  Merged: After every solve diff the lock per env/platform; hold unrelated movers by locking pinned, then unpinned.
- **C4 spec-not-behind-memlog** (3; chain-planning): exitdom#3, gitops#5, docfix#1  
  Merged: Word bookkeeping memlog entries 'Surface reconcile ...'; any other entry is a decision that reds test_spec_not_behind_memlog until the initiative ticket re-renders.
- **C18 hook refuses branch deletion** (3; git-worktree-hooks): hookdelete#1, cleanup#5, bench#4  
  Merged: The hook refuses branch deletion (even merged ones): list proven-landed branches for the operator; never route around it.
- **C24 simulate splits offline** (3; ci-sharding-durations): levers2#2, liveshard#2, heraldshard#4  
  Merged: Simulate pytest-split's duration_based_chunks offline with @<group> ids per && segment before pushing a durations file.
- **C30 equivalence proofs** (3; perf-measurement): bmadlint#3, sweep#2, flagspeed#5  
  Merged: Prove a rewrite against origin/main's file, comparing every output or finding, in place.
- **C32 speed-budget under load (superseded)** (3; preflight-gates): levers1#6, atlasshard#6, platshard#4  
  Merged: Doctor's speed-budget segment now runs alone at the end of the preflight; no workaround needed.
- **C33 flakes** (3; test-design): copierflake#1, heraldshard#7, checkout#10  
  Merged: Re-run a suspected flake alone once, then root-cause it with a diff-reporting assertion; never retry or swallow errors.
- **C8 trigger-map path literals** (2; station-contracts): defects11#4, blockers15#4  
  Merged: Never write out-of-package repo paths as whole literals in package-half tests; build them from segments.
- **C10 YAML apostrophe** (2; chain-planning): pfci1#8, cliren#6  
  Merged: Double apostrophes in single-quoted story-spec YAML titles; flag-gate reports the invalid YAML.
- **C11 the initiative ticket render consent** (2; chain-planning): aos#5, defects11#1  
  Merged: Agents prepare an anchor-asserting the initiative ticket render with --check; the lead writes once, after the operator approves in session.
- **C12 .coverage collisions** (2; test-design): defects11#7, blockers15#9  
  Merged: Give each concurrent coverage run a private COVERAGE_FILE or worktree.
- **C13 coverage per station env** (2; preflight-gates): covenv#1, defects11#3  
  Merged: Coverage floors judge whole touched modules in each station's own env; run coverage_gates_ci.py per station.
- **C15 serial landing** (2; landing-ledger): land1007#2, land1011#1  
  Merged: Land one PR at a time through a serial lane; regenerate generated docs on conflict.
- **C16 merge subject + finalize** (2; landing-ledger): mergesubj#1, land1007#4  
  Merged: Merge with `--merge --subject 'Merge <station>/<key> into main'`; after a hand-land run dispatch_land_finalize.
- **C17 union merges** (2; landing-ledger): memlogupd#1, unionall#1  
  Merged: Union conflicts theirs-then-ours, no de-dup; keep one memlog updated: key; parse every resolved TOML/YAML.
- **C19 hook and git -C** (2; git-worktree-hooks): blockers15#1, herald55#2  
  Merged: From a primary-cwd session commit with `git -C <worktree> commit`, push with `cd <worktree> && git push origin <branch>`.
- **C20 rm with variables** (2; git-worktree-hooks): cleanup#3, checkout#8  
  Merged: Claude Code refuses rm on unquoted variable paths; use literal paths or ${VAR:?}.
- **C25 --durations-path=** (2; ci-sharding-durations): atlasshard#2, platshard#2  
  Merged: Write `--durations-path=<path>` with '='; the space form moves pytest's rootdir.
- **C26 empty shards exit 5** (2; ci-sharding-durations): pfci2#6, atlasshard#1  
  Merged: PYTEST_ADDOPTS splits every pytest segment; check no shard of any segment is empty (exit 5).
- **C31 parse caches** (2; perf-measurement): levers2#7, flagspeed#4  
  Merged: Cache pure parses by text, return deep copies, diff outputs against the old code.
- **C34 preflight lane context** (2; test-design): lanecontext#1, blockers15#3  
  Merged: Tests red only under pr-preflight read its basetemp/PYTEST_ADDOPTS/PATH: reproduce that context and scrub it from child pytest.
- **C35 lock PRs run cold** (2; ci-workflows): checkout#6, pfci1#10  
  Merged: A pixi.lock-changing PR misses every CI cache; never read its timings as warm.
- **C36 Argo stuck Running** (2; deploy-platform-security): nkpup#2, nkppack#9  
  Merged: Unstick Argo syncs by patching status.operationState.phase=Terminating, then operation.sync.
- **C37 secret-shape false positives** (2; deploy-platform-security): gitops#2, guildimg#2  
  Merged: Secret-shape patterns match PEM base64 lines and hashes; add negative tests from the tree before widening.
- **C38 platform suite outside preflight** (2; preflight-gates, station-contracts): flag3#1, docfix#6  
  Merged: pr-preflight never runs the platform suite; run platform-ci-local -- --test when touching platform code or flags.

### Now false, superseded, or contradicting

Verified against main b6572a4655.

**False on main**
- `docfix#4` says ad_citation_check rejects `canopy AD-n`. It accepts it: `_SPACE_QUALIFIER = "canopy"` in scripts/ad_citation_check.py, added in 042f638189 (2026-11-26), two days after the trap was written; AGENTS.md also says cite `canopy AD-n`.
- `levers1#7` says no lane lints `_bmad/scripts/`. PR #2434 put the repo's own scripts under lint-types (scripts/lint_types.py `bmad_scripts()`).
- `svcwait#5` says platform-ci-test carries full Chromium (835 MB cache) by Story 131.1's ruling. Story 117.32 (PR #2431) dropped it; the feature now lists only `playwright-chromium-headless-shell`.
- `replicate#1` and `covenv#1` name bare `pixi run -e pyforge-guild pr-preflight` as the full local twin. A bare run now follows the flag `pyforge.steward.preflight_ci_arbitrates` (on in dev) and runs the touched scope; the full twin needs `PYFORGE_PREFLIGHT_SCOPE=full` (docs/how-to/run-and-read-pr-preflight.md, AGENTS.md).
- `pinnedpixi#1` says the pinned pixi is 0.80.0; pixi.toml `requires-pixi = ">=0.85.0"`, workflows pin v0.85.0. (pixi.toml line 10's own comment still says 'all at 0.80.0' - a stale comment on main, outside memory.)
- `decomp#2` (and the file's tail) say to use marshal internals 'until marshal factory drain --plan (Story 65.1) exists'. It exists (src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/drain_plan.py).

**Superseded (kept as episode)**
- `levers1#6`, `atlasshard#6`, `platshard#4`: doctor's speed-budget red under preflight load. Since PR #2423 the segment runs alone at the end of the run (`alone_tail`, test_preflight_alone_tail.py); the how-to documents it.
- `aos#2` (suite reduction vs coverage gate, fixed by steward 145.1), `nkpup#4` (deploy_nic.py passes `--auto-approve`), `land1007#7` (historical epics Status bug).

**Contradictions and tensions**
- Durations method: `liveshard#4` kept laptop files because CI-measured ones did not help; `levers2#1`, `heraldshard#2`, `platshard#3` say write them from runner times. tests/durations/README.md settles it: runner method first (Story 117.35), laptop method as fallback.
- `docfix#1` says record an owed Spec correction as a deferred-work row; `preexist#1` says a DW row for something fixable now is never closure, and `exitdom#3`/`gitops#5` give the in-change fixes (Surface-reconcile wording or a re-render).
- `mutckpt#2` says run `deferred_work_intake.py --fix` to mint a DW twin; docs/how-to/one-chain-station-ops.md says never re-ingest with `--fix` (duplicate rows per fingerprint). Different contexts (new item vs fold re-point) but neither text scopes itself.
- `sweep#9`: bare `python` is not on PATH, run the stamp through `pixi run --frozen -e pyforge-guild python ...`; AGENTS.md Pre-PR item 5 and docs/how-to/reconcile-spec-surface.md both print bare `python scripts/spec_surface_check.py`.
- One-file ruff: `docfix#7` (run from the package directory), `bmadlint#2` (repo root with `--config`), `speedbud#7` (`.pixi/envs/pyforge-guild/bin/ruff check <file>`) - three answers; lint-types is the only consistent one.
- Tier-3 store: AGENTS.md Known pitfalls says `implementation-artifacts/` is a backlinked symlink to the primary; `liveshard#10`, `plugin#4`, `platshard#7`, `levers1#5`, `cleanup#1` say steward-workspace worktrees have no feed or their own copy that must be copied back. Probably both true by worktree creator (bmad-loop vs `steward workspace start`), but AGENTS.md states it unconditionally.

### Proposed topical files

Counts are distinct rules after merging clusters, without episodes or FALSE NOW items. 'pointer-able' = distinct rules that already have a verified enforcer or doc home and could shrink to a one-line pointer.

| file | index hook (<= 100 chars) | distinct rules | pointer-able | source items |
|---|---|---:|---:|---:|
| `feedback/skills-tooling.md` | SKF skill rebuilds, BMAD upgrade, CFE retro commits, lint/mypy/ruff scope, marshal seed accept | 28 | 9 | 29 |
| `feedback/test-design.md` | Writing tests: lane context, .coverage clashes, fixture marks, import mismatch, flakes, can it fail | 20 | 3 | 24 |
| `feedback/deploy-platform-security.md` | NKP on rootless kind, Argo sync, secret-scan shapes, gitops guard, Langflow/compose tests | 20 | 14 | 23 |
| `feedback/ci-workflows.md` | CI workflows: caches, setup-pixi weight, service health, dispatch fragments, image scans, fetch | 19 | 6 | 23 |
| `feedback/pixi-envs.md` | pixi: lock with the pinned pixi, prove in a clean clone, diff per env, declare runtimes once | 17 | 6 | 23 |
| `feedback/chain-planning.md` | Chain detectors: chain-currency cascade, Surface-reconcile wording, TEA matrix, qualified CAPs | 16 | 10 | 30 |
| `feedback/preflight-gates.md` | pr-preflight: full scope, --keep-going, journal cpu_seconds, TMPDIR, skip reasons, fix pre-existing | 16 | 10 | 25 |
| `feedback/ci-sharding-durations.md` | CI shards: durations from runner times, simulate splits offline, --durations-path=, empty shards | 15 | 2 | 27 |
| `feedback/perf-measurement.md` | Speeding code: profile first, equivalence proofs vs origin/main, parse caches, benchmark noise | 14 | 2 | 23 |
| `feedback/landing-ledger.md` | Landing: serial lane, marshal merge subject, finalize, Tier-3 feed copies, union merges, consent | 13 | 5 | 23 |
| `feedback/station-contracts.md` | Meta-tests a new name needs: oracle-map, contract.md, trigger-map literals, flag tables, CLI twins | 12 | 9 | 17 |
| `feedback/docs-pages.md` | docs-currency re-verify cascade, generated pages and --help env, herald/Astro site builds | 10 | 5 | 19 |
| `feedback/git-worktree-hooks.md` | Session hook and git: git -C commits, branch deletes go to operator, rm paths, heredocs | 10 | 4 | 14 |
| `feedback/spec-surface.md` | Spec-surface stamps: git add, name full paths on every co-governor memlog, stamp scoped one by one | 5 | 2 | 16 |
| **total** | | **215** | **87** | **316** |

Index effect: the Feedback section of MEMORY.md is 64 lines / 16,900 bytes today (MEMORY.md is 171 lines / 39,788 bytes); 14 lines at about 150 bytes each is about 2.1 KB, saving about 50 lines and 14.8 KB (roughly 3.7k tokens per session).

Notes for the move:
- skills-tooling's 17 SKF items have no doc home; they read like a how-to (`docs/how-to/rebuild-a-station-skill.md` or the SKF skill), not memory.
- deploy-platform-security: 13 NKP items are already in docs/how-to/host-nebari.md; the topical file can point there and keep the rest.
- docs-pages: 19 items collapse to 10 distinct rules; the C1 re-verify cluster alone is 10 items.
- spec-surface: 16 items collapse to 5 distinct rules (C2 cluster is 12 of them).

## Feedback: every item

Columns: id, source file, topic, class, duplicate of, enforced by, documented in, distilled rule.

```tsv
id	source_file	topic	class	dup_of	enforced_by	documented_in	distilled_rule
lockstr#1	a-cached-local-pixi-false-greens-a-lock-whose-path-dependenc.md	pixi-envs	rule	pinnedpixi#1,python1#4,checkout#4		docs/how-to/run-and-read-pr-preflight.md	After editing path-package dependencies, prove the lock via `pixi install -e <env> --locked -v` in a `git clone --shared` clone; match its exact string.
pwpath#1	a-ci-job-that-sets-playwright-browsers-path-overrides-the-pl.md	ci-workflows	rule				Never set PLAYWRIGHT_BROWSERS_PATH or run `playwright install chromium` in a workflow or test environment; browsers come from the lock (Story 131.1).
paused#1	a-ci-lane-paused-while-a-pr-touches-its-paths-runs-again-onl.md	ci-workflows	rule			docs/how-to/pause-ci.md	Before merging a PR that touches a CI-paused lane's paths, run its local twin (`pr-preflight -- --ignore-ci-pauses`; cfe-regression-net: pytest .claude/skills/conda-forge-expert/tests/meta).
helpenv#1	a-generated-page-that-captures-a-cli-s-help-is-not-determini.md	docs-pages	rule		tests/scripts/test_docs_station_cli.py		A generator capturing --help builds its child env: scrub FORCE_COLOR, PY_COLORS, PYTHON_COLORS, GITHUB_ACTIONS, TYPER_USE_RICH and kin; pin COLUMNS and NO_COLOR.
memlogcur#1	the record on a memlog append or a new research file	chain-planning	rule	capmint#1,defects11#2,blockers15#6,flagspeed#6	scripts/chain_currency_sweep_check.py		A memlog append or new research/ file trips chain-currency's 2-day gate: re-stamp brief, PRD, spine, epics in that commit with a Currency reconciliation note.
memlogcur#2	the record on a memlog append or a new research file	chain-planning	rule	onepixi#10,cliren#7,docfix#4	scripts/ad_citation_check.py	AGENTS.md	Never cite an unminted or bare CAP-n in research/ or a .memlog.md; ad-citation-check scans both.
mutckpt#1	a-mutation-check-run-in-a-dispatch-worktree-is-not-private-t.md	test-design	rule				In a dispatch worktree mutate a copy, not the source: auto-checkpoint commits the tree; prove restoration with `git diff <good> HEAD --stat -- src`.
mutckpt#2	a-mutation-check-run-in-a-dispatch-worktree-is-not-private-t.md	chain-planning	rule		scripts/deferred_work_intake.py		Give a story spec's frontmatter deferred: item its ledger twin with `deferred_work_intake.py --fix --project <short>`, never a hand-written DW row.
flag3#1	a-new-feature-flag-in-src-platform-config-flags-json-must-jo.md	station-contracts	rule	docfix#6	src/shared/packages/pyforge-core/tests/unit/test_flags.py;src/platform/tests/test_openfeature_file_flags.py		Add a new flags.json key to core test_flags.py (_SHIPPED_CLOCKS, per_environment, _LATER_KILL_SWITCHES) and platform _SHIPPED_BOOLEANS; only Platform CI checks the latter.
flag3#2	a-new-feature-flag-in-src-platform-config-flags-json-must-jo.md	test-design	rule				Never let a test assume the machine's core count; inject logical_cores and derive the expectation from the same input.
fullchain#1	a-pr-from-a-parallel-agent-that-adds-a-station-capability-mu.md	chain-planning	rule			AGENTS.md	A capability PR carries the whole chain: Dream entry, CAP via bmad-agent-po, Story and ledger row, story spec, capability-ledger rows, memlogs, scoped stamps.
fullchain#2	a-pr-from-a-parallel-agent-that-adds-a-station-capability-mu.md	chain-planning	rule				Fold a post-ruling standalone Dream/Spec pair into the station memlog and remove it; it cannot be archived in place (chain-sprawl reads no status).
nextgov#1	a-scoped-spec-surface-stamp-on-one-governor-of-a-shared-path.md	spec-surface	rule	fullpath#1,defects11#6,plugin#5,gitops#6,speedbud#6,exitdom#7,checkout#5,bmadlint#6,pfci1#7,onepixi#11,skf#14	scripts/spec_surface_check.py	AGENTS.md	Before stamping, find every baseline entry hashing the changed path differently (sha1 of bytes); name the path on each such Spec's memlog at once.
fullpath#1	a-scoped-spec-surface-stamp-scripts-spec-surface-check-py-wr.md	spec-surface	rule	nextgov#1,defects11#6,plugin#5,gitops#6,speedbud#6,exitdom#7,checkout#5,bmadlint#6,pfci1#7,onepixi#11,skf#14	scripts/spec_surface_check.py	docs/how-to/reconcile-spec-surface.md	Name every drifted path in full, repo-relative, in the memlog event; directory groupings or basenames reconcile nothing and the scoped stamp refuses.
memlogupd#1	a-union-merge-of-a-memlog-keeps-both-sides-frontmatter-updat.md	landing-ledger	rule	unionall#1			After a union merge of a memlog keep one updated: key, the later stamp; check every *.memlog.md frontmatter holds exactly one.
decomp#1	a-what-still-needs-decomposing-sweep-cannot-trust-the-planni.md	chain-planning	rule				Don't trust planning detectors to find undecomposed work: grep docs/dreams for 'not yet specced', 'No CAP minted', '(seed)' and Proposed entries lacking '-> CAP-n'.
decomp#2	a-what-still-needs-decomposing-sweep-cannot-trust-the-planni.md	landing-ledger	rule			.claude/skills/pyforge-marshal/0.1.2/pyforge-marshal/SKILL.md	Check dispatchability with `marshal factory drain --plan`; park a story with skip_policies, since prose like 'do not dispatch' is read by no code.
nkpup#1	attended-nkp-bring-up-on-rootless-docker-kind-steward-story.md	deploy-platform-security	rule			docs/how-to/host-nebari.md	On rootless kind raise host fs.inotify.max_user_instances; reach the MetalLB gateway via `kubectl port-forward` on 127.0.0.1:443 plus `curl --resolve`.
nkpup#2	attended-nkp-bring-up-on-rootless-docker-kind-steward-story.md	deploy-platform-security	rule	nkppack#9		docs/how-to/host-nebari.md	Argo CD never retries a failed sync revision: patch operation.sync on the Application, setting status.operationState.phase=Terminating first if it is stuck Running.
nkpup#3	attended-nkp-bring-up-on-rootless-docker-kind-steward-story.md	deploy-platform-security	rule			docs/how-to/host-nebari.md	On rootless kind set Keycloak JAVA_OPTS_KC_HEAP=-Xms256m -Xmx1280m in ~/.nic/gitops/<project>/values/keycloak/base.yaml; the JDK sizes heap from host RAM.
nkpup#4	attended-nkp-bring-up-on-rootless-docker-kind-steward-story.md	deploy-platform-security	episode		src/shared/packages/pyforge-steward/src/pyforge/steward/deploy_nic.py	docs/how-to/host-nebari.md	Tear down with `steward deploy nic down` (passes --auto-approve since Story 118.4); raw `nic destroy` under a subprocess exits 1 at its prompt.
nkpup#5	attended-nkp-bring-up-on-rootless-docker-kind-steward-story.md	deploy-platform-security	fact			docs/how-to/host-nebari.md	Envoy lowercases response headers (read Location case-insensitively); landing client is nebari-system-nebari-landing-spa in realm nebari; SSA drift leaves routes OutOfSync-but-Healthy.
nkppack#1	attended-nkp-pack-install-on-rootless-docker-kind-steward-st.md	deploy-platform-security	rule			docs/how-to/host-nebari.md	Pack Argo CD Applications must name NIC's nebari-apps AppProject; foundational admits only NIC's namespaces and chart repos.
nkppack#2	attended-nkp-pack-install-on-rootless-docker-kind-steward-st.md	deploy-platform-security	rule				Before `kubectl wait` on an Argo Application, refresh nebari-root and poll until the Application exists; waiting earlier fails NotFound at once.
nkppack#3	attended-nkp-pack-install-on-rootless-docker-kind-steward-st.md	deploy-platform-security	rule			docs/how-to/host-nebari.md	Judge a pack sync by a Succeeded operation whose syncResult.source equals what you rendered, never by Healthy or Synced status.
nkppack#4	attended-nkp-pack-install-on-rootless-docker-kind-steward-st.md	deploy-platform-security	rule			docs/how-to/host-nebari.md	To delete a chart default render helm.values as a YAML string; a `key: null` in valuesObject is dropped by the apiserver.
nkppack#5	attended-nkp-pack-install-on-rootless-docker-kind-steward-st.md	deploy-platform-security	fact			docs/how-to/host-nebari.md	Null landingPage.iconLight/iconDark for chart 0.1.7 on NIC 0.14.0; its operator CRD lacks them and SSA refuses the NebariApp.
nkppack#6	attended-nkp-pack-install-on-rootless-docker-kind-steward-st.md	deploy-platform-security	rule			docs/how-to/host-nebari.md	On kind set keycloak.backchannelURL and KC_REALM_API_URL for the hub and auth.oidc.discoveryURL for nebi; pods cannot resolve *.nebari.local.
nkppack#7	attended-nkp-pack-install-on-rootless-docker-kind-steward-st.md	deploy-platform-security	rule			docs/how-to/host-nebari.md	Set z2jh blockWithIptables: false on rootless kind; the block-cloud-metadata init container dies without the iptables filter table.
nkppack#8	attended-nkp-pack-install-on-rootless-docker-kind-steward-st.md	deploy-platform-security	fact			docs/how-to/host-nebari.md	The chart's NFS /shared cannot run in a rootless kind user namespace; it needs rootful Docker or an RWX storage class.
nkppack#9	attended-nkp-pack-install-on-rootless-docker-kind-steward-st.md	deploy-platform-security	rule	nkpup#2		docs/how-to/host-nebari.md	A pack sync waiting on a crash-looping hub stays Running and blocks auto-sync; patch status.operationState.phase=Terminating.
nkppack#10	attended-nkp-pack-install-on-rootless-docker-kind-steward-st.md	git-worktree-hooks	rule				Never run `pixi run --manifest-path <primary>/pixi.toml` from a worktree session; it runs from the primary root and writes the primary's tracked files.
replicate#1	before-pushing-a-non-recipe-branch-replicate-every-ci-lane-t.md	preflight-gates	rule		scripts/pre_push_preflight.sh	AGENTS.md	Before pushing, run `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight`, read exit codes not pipes, and hand-run container, browser and Postgres lanes.
cferetro#1	bmad-runs-cfe-retro.md	skills-tooling	rule			AGENTS.md	Close every conda-forge effort with a CFE retro editing conda-forge-expert SKILL.md and CHANGELOG.md with a semver bump, even with no findings.
epicnum#1	check-origin-main-s-highest-epic-number-on-the-owning-statio.md	chain-planning	rule				Check origin/main's highest epic number on the station before minting and before every merge of main; renumber only lines your branch added.
epicnum#2	check-origin-main-s-highest-epic-number-on-the-owning-statio.md	skills-tooling	rule		src/shared/packages/pyforge-mason/tests/meta/test_persona_consults_cfe.py		Put conda-forge-expert edits in a `retro(cfe)` commit that also moves its CHANGELOG; mason's test_persona_consults_cfe rejects any other commit touching CFE.
covenv#1	coverage-gates-run-per-station-in-that-station-s-own-pixi-en.md	preflight-gates	rule	defects11#3		AGENTS.md	Run coverage gates per station in its own env: `COVERAGE_GATES_STATIONS=<s> pixi run --frozen -e pyforge-<s> python scripts/coverage_gates_ci.py --base origin/main --head HEAD`.
land1007#1	dispatch-landing-traps-learned-2026-10-07-nine-landings-in-o.md	landing-ledger	rule			.claude/skills/pyforge-marshal/0.1.2/pyforge-marshal/SKILL.md	Launch dispatches as `pixi run -e pyforge-guild marshal ...`; a bare env binary leaves python, codegraph and caveman off PATH (MRS-GATE-002).
land1007#2	dispatch-landing-traps-learned-2026-10-07-nine-landings-in-o.md	landing-ledger	rule	land1011#1			Land one story at a time on busy days; concurrent landings collide on the spec-surface baseline, the flag registry and platform-ci-local's ports.
land1007#3	dispatch-landing-traps-learned-2026-10-07-nine-landings-in-o.md	landing-ledger	rule				Recover a refused branch: merge origin/main, union memlogs and MEMORY.md main-first, union flags key by key, take main's baseline, re-run land-only.
land1007#4	dispatch-landing-traps-learned-2026-10-07-nine-landings-in-o.md	landing-ledger	rule	mergesubj#1		AGENTS.md	After hand-landing with 'Merge <slug>/<key> into main', run `python -m pyforge.marshal.dispatch_land_finalize`; add a station retro if its pyproject.toml moved.
land1007#5	dispatch-landing-traps-learned-2026-10-07-nine-landings-in-o.md	landing-ledger	rule				Keep a chain's new keys out of the Tier-3 feed until the chain PR merges, or promotion lands ledger rows with no epics story.
land1007#6	dispatch-landing-traps-learned-2026-10-07-nine-landings-in-o.md	pixi-envs	rule				Declare a package dependency in pyproject.toml, root pixi.toml and the package pixi.toml [package.run-dependencies]; pyforge-deps-test checks.
land1007#7	dispatch-landing-traps-learned-2026-10-07-nine-landings-in-o.md	chain-planning	episode				Historical: before doctor 6.13 and marshal 22.15, landing an already-done spec left its tickets.toml Status at backlog and reddened main.
land1011#1	landing-traps-learned-2026-10-11-12-1-land-through-one-seria.md	landing-ledger	rule	land1007#2			Land through one serial lane: merge main, push, wait green, land, await ledger promotion, then the next; regenerate generated docs on conflict, never hand-merge.
land1011#2	landing-traps-learned-2026-10-11-12-1-land-through-one-seria.md	landing-ledger	rule				When MRS-DISP-034 deadlocks, hand-build the unblocking fix outside dispatch, land it with the marshal subject and run dispatch_land_finalize.
land1011#3	landing-traps-learned-2026-10-11-12-1-land-through-one-seria.md	test-design	rule				Reproduce CI-only failures with ruff stripped from PATH and in a `git clone --no-local`; dispatch worktrees hide PATH tools and per-checkout symlinks.
land1011#4	landing-traps-learned-2026-10-11-12-1-land-through-one-seria.md	test-design	rule				A test that pins a ratchet asserts subset, not equality.
land1011#5	landing-traps-learned-2026-10-11-12-1-land-through-one-seria.md	skills-tooling	rule		src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/seed.py	.claude/skills/pyforge-marshal/0.1.2/pyforge-marshal/SKILL.md;docs/how-to/adopt-the-operating-model-with-marshal-seed.md	Record a legitimate edit to a seed-guarded artifact with `marshal seed accept <id>`; never hand-edit .marshal/seed-state.yml.
copierflake#1	marshal-s-copier-update-test-can-flake-once-in-a-long-while.md	test-design	rule	heraldshard#7,checkout#10			Re-run marshal's copier-update test alone before reading a red; if it recurs, list old_copy/.git at failure; never retry or swallow the cleanup error.
mergesubj#1	merge-a-story-pr-with-the-marshal-subject-gh-pr-merge-merge.md	landing-ledger	rule	land1007#4		AGENTS.md	Merge story PRs with `gh pr merge --merge --subject 'Merge <station>/<E-S> into main'`; a UI default subject leaves tickets.toml Status behind silently.
capmint#1	minting-a-cap-on-a-station-whose-prd-or-architecture-spine-i.md	chain-planning	rule	memlogcur#1,defects11#2,blockers15#6,flagspeed#6	scripts/chain_currency_sweep_check.py		Minting a CAP where PRD or spine is over 2 days older: add a dated Currency reconciliation note and bump their updated: in that PR.
treefilter#1	never-fetch-history-in-a-pages-or-docs-site-workflow-with-gi.md	ci-workflows	rule		src/shared/packages/pyforge-steward/tests/meta/test_pages_workflow.py		Never fetch with --filter=tree:0 in Pages/docs-site workflows; use `git fetch --no-tags --filter=blob:none --unshallow origin <sha>`.
hooksinstall#1	never-run-a-realize-step-that-installs-git-hooks-pre-commit.md	git-worktree-hooks	rule		src/shared/packages/pyforge-steward/src/pyforge/steward/estate_realize.py		Never run `pre-commit install` from a linked worktree; repair from the primary with `.pixi/envs/pyforge-guild/bin/pre-commit install` for all three hook types.
langflow#1	no-pixi-env-carries-both-langflow-and-pytest-django-platform.md	deploy-platform-security	rule				Test Langflow changes by hand under platform-dev (Postgres, Redis, migrate, --import-mode=importlib, config.settings.test); no env carries langflow and pytest-django.
langflow#2	no-pixi-env-carries-both-langflow-and-pytest-django-platform.md	deploy-platform-security	rule				A compose ${VAR:?} fails every command on that file; supply it to tests that drive the file or they silently pytest.skip.
preexist#1	pre-existing-findings-fix-now-is-the-default.md	preflight-gates	rule			AGENTS.md	Fix pre-existing findings now; leave one only if Dream-sized (seed it) or blocked on a named thing; a DW row is never closure.
skf#1	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	skills-tooling	rule				Define sidecar_path (_bmad/_memory/forger-sidecar) in _bmad/skf/config.yaml before skf-update-skill; run skf-setup once per machine.
skf#2	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	skills-tooling	rule				Run skf-update-skill from the module copy _bmad/skf/skf-update-skill, not .claude/skills/skf-update-skill, whose helper call is missing.
skf#3	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	skills-tooling	rule				Seed forge-data/<skill>/<version>/provenance-map.json from the tracked copy with source_file relative to source_repo and `file_entries: []`.
skf#4	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	skills-tooling	rule				Keep scripts_intent/assets_intent none and pass `--scripts-intent none --assets-intent none` to skf-detect-scripts-assets.py, or source dirs get copied.
skf#5	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	skills-tooling	rule				Write the tracked package provenance-map.json as the forge map with source_repo prefixed to each source_file.
skf#6	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	skills-tooling	rule				After write.md, set metadata.json confidence_tier, tool_versions and source_commit to the run's actual facts.
skf#7	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	skills-tooling	rule			.claude/skills/skf-export-skill/SKILL.md	Follow skf-update-skill with skf-export-skill (AGENTS.md block, .export-manifest.json, `emit --result-dir .claude/skills`).
skf#8	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	skills-tooling	rule				Have an independent agent verify a rebuilt SKILL.md against live --help and source; the tool checks citations, not CLI truth.
skf#9	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	skills-tooling	rule				When the marshal skill version moves, update scribe's parity test, the pyforge-station-tests.yml trigger map and marshal-policy.toml together.
skf#10	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	skills-tooling	rule				Put .pixi/envs/pyforge-guild/bin first on PATH before any SKF helper; uv and ast-grep are otherwise missing.
skf#11	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	skills-tooling	rule				In a fresh worktree run skf-setup's detect and write steps but skip its ccc step, which edits .gitignore.
skf#12	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	skills-tooling	rule				Delete _bmad-output/.skf-run/ run folders before committing; the path is not gitignored.
skf#13	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	skills-tooling	rule				Remap skill citations against the tree the skill was built from; metadata.json source_commit can be older.
skf#14	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	spec-surface	rule	nextgov#1,fullpath#1,defects11#6,plugin#5,gitops#6,speedbud#6,exitdom#7,checkout#5,bmadlint#6,pfci1#7,onepixi#11	scripts/spec_surface_check.py		Each skill regeneration adds versioned files spec-pyforge-unifying-strategy governs; memlog and scoped-stamp them.
skf#15	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	skills-tooling	rule				Document build-time parser options (cli_output --json) in the preserved [MANUAL:additional-notes] block; the extractor cannot see them.
skf#16	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	skills-tooling	fact				Provenance maps pin API exports only; prose citations are never re-checked, so hand fixes survive regeneration but can silently go stale.
skf#17	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	skills-tooling	rule				Verify a skill check's line-number finding before writing a DW row (DW-warden-33-3-1 was a false positive).
gitadd#1	spec-surface-check-py-s-write-baseline-reads-git-ls-files-so.md	spec-surface	rule			AGENTS.md;docs/how-to/reconcile-spec-surface.md	`git add` new files before `spec_surface_check.py --write-baseline --spec`; the stamp reads git ls-files and silently omits unstaged files.
lanecontext#1	the-local-pr-preflight-marshal-lane-pyforge-marshal-test-can.md	test-design	rule	blockers15#3			A test red only under pr-preflight reads lane context: reproduce with `--basetemp=<dir>/<lane-task>/bt` and Guild bin on PATH; match argv tokens exactly; stub unmeasured probes.
lanecontext#2	the-local-pr-preflight-marshal-lane-pyforge-marshal-test-can.md	preflight-gates	rule			docs/how-to/run-and-read-pr-preflight.md	Push past a proven lane-context red only with PYFORGE_PREFLIGHT_SKIP=1 and a SKIP_REASON naming tests and proof, after running every cancelled lane.
hookdelete#1	the-session-hook-refuses-git-push-origin-delete-branch-for-a.md	git-worktree-hooks	rule	cleanup#5,bench#4	.claude/hooks/pre-shell.py		When the hook refuses `git push origin --delete` on a merged branch, never route around it; hand the operator the one-line delete.
frtrace#1	trace-never-count-a-prd-requirement-arrow-fr-n-cap-m-is-deri.md	chain-planning	rule		src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/one_chain.py	AGENTS.md	Derive each FR-n <- CAP-m arrow from the CAP's intent and success, never by counting; cite defined CAPs only, never Constraints or ADs.
bmadupg#1	upgrade-bmad-core-and-the-skf-custom-module-only-through-pix.md	skills-tooling	rule			docs/how-to/upgrade-bmad-core.md	Upgrade BMAD core and skf only via `pyforge steward upgrade bmad-core --target <v> --apply`, after adding bmad_core_releases/<v>.yaml.
unionall#1	when-resolving-a-merge-conflict-as-a-union-keep-theirs-then.md	landing-ledger	rule	memlogupd#1			Resolve union conflicts as theirs-then-ours with no de-duplication; then diff your blocks against the pre-merge commit and parse each resolved TOML/YAML.
pinnedpixi#1	write-pixi-lock-only-with-the-pixi-version-the-workspace-pin.md	pixi-envs	rule	lockstr#1,python1#4,checkout#4		docs/how-to/run-and-read-pr-preflight.md	Write pixi.lock only with the pinned pixi (`pixi exec --spec pixi=<pinned> pixi lock`); prove `pixi install --locked` in a `git clone --shared` clone.
pinnedpixi#2	write-pixi-lock-only-with-the-pixi-version-the-workspace-pin.md	pixi-envs	rule	onepixi#2,onepixi#5,python1#3			When adding a tool an older lock carries elsewhere, solve once capped to the locked version, then uncapped, so unrelated pins stay.
aos#1	traps-met-adding-one-option-spelling-across-six-station-clis.md	station-contracts	rule		tests/scripts/test_json_output_spellings.py		Adding an argparse option beside another can make old prefixes ambiguous; register twins full-match-only (pyforge.core.cli_output) and check abbreviations before and after.
aos#2	traps-met-adding-one-option-spelling-across-six-station-clis.md	preflight-gates	episode				Historical: a coverage gate red only under pr-preflight was suite reduction; steward 145.1 now runs a suite whole when its gate passes --report.
aos#3	traps-met-adding-one-option-spelling-across-six-station-clis.md	station-contracts	rule		src/shared/packages/pyforge-core/tests/meta/test_public_contract.py		Add every new public pyforge-core name to the Public names list in spec-pyforge-core contract.md.
aos#4	traps-met-adding-one-option-spelling-across-six-station-clis.md	test-design	rule				Never importorskip a station module in repo-root scripts tests (pyforge-guild lacks atlas/warden); hold that case in the station's own suite.
aos#5	traps-met-adding-one-option-spelling-across-six-station-clis.md	chain-planning	rule	defects11#1			the initiative ticket renders need operator approval in session: write the memlog, prepare an anchor-asserting render with --check, ask once for every Spec.
bench#1	traps-met-benchmarking-the-preflight-s-core-planning-and-ref.md	preflight-gates	rule				Read the preflight journal before assuming oversubscription: utilisation = sum(cpu_seconds) / (total_seconds x cores) from .steward/preflight-runs.jsonl.
bench#2	traps-met-benchmarking-the-preflight-s-core-planning-and-ref.md	perf-measurement	rule	bench#3,bench#7,liveshard#5,astro#6		docs/how-to/run-and-read-pr-preflight.md	Benchmark the full preflight with PYFORGE_PREFLIGHT_REUSE=0 on a comments-only scratch commit, alternating settings, at least two runs each.
bench#3	traps-met-benchmarking-the-preflight-s-core-planning-and-ref.md	perf-measurement	rule	bench#2,bench#7,liveshard#5,astro#6			Never compare a first full run with a later one: back-to-back runs throttle; planning more cores than exist only burns CPU.
bench#4	traps-met-benchmarking-the-preflight-s-core-planning-and-ref.md	git-worktree-hooks	rule	hookdelete#1,cleanup#5	.claude/hooks/pre-shell.py		Leave benchmark scratch branches for the operator's `git branch -D`; the hook will not delete a branch whose tip would orphan commits.
bench#5	traps-met-benchmarking-the-preflight-s-core-planning-and-ref.md	ci-sharding-durations	rule	levers2#1,heraldshard#2,platshard#3,liveshard#1,liveshard#4			Durations go stale in weights, not just keys: store a fresh file from empty, simulate both splits, score them by fresh times before trusting.
bench#6	traps-met-benchmarking-the-preflight-s-core-planning-and-ref.md	ci-sharding-durations	rule				If a local four-worker split already shows CI's imbalance, blame the durations file; probe the runner only when the local split is even.
bench#7	traps-met-benchmarking-the-preflight-s-core-planning-and-ref.md	ci-sharding-durations	rule	bench#2,bench#3,liveshard#5,astro#6			Read shard times over several runs before calling a shard slow; the slowest shard moves run to run.
bench#8	traps-met-benchmarking-the-preflight-s-core-planning-and-ref.md	ci-sharding-durations	rule				A PR that changes only a durations file runs none of the jobs it rebalances; read its effect on the next PR touching that station.
bmadlint#1	traps-met-bringing-bmad-scripts-under-the-lint-gate-2026-11.md	skills-tooling	rule		scripts/lint_types.py;src/shared/packages/pyforge-steward/tests/meta/test_lint_types_bmad_scripts.py	AGENTS.md	Never lint, format or edit installer-owned _bmad/scripts/ files; derive the repo's own set from the installer's file manifest (lint_types.bmad_scripts()).
bmadlint#2	traps-met-bringing-bmad-scripts-under-the-lint-gate-2026-11.md	skills-tooling	rule				Lint files outside packages with the packages' shared ruff rules via --config, not ruff defaults; the ten package tables differ slightly.
bmadlint#3	traps-met-bringing-bmad-scripts-under-the-lint-gate-2026-11.md	perf-measurement	rule	sweep#2,flagspeed#5			Prove a generator rewrite: `git show origin/main:<path>` to a temp file, render with old and new, confirm no document moved.
bmadlint#4	traps-met-bringing-bmad-scripts-under-the-lint-gate-2026-11.md	chain-planning	rule	blockers15#5,docfix#2,sweep#10	tests/scripts/test_tea_playwright_check.py		Regenerating TEA matrices also refreshes other stations' stale fingerprints; take them in the change.
bmadlint#5	traps-met-bringing-bmad-scripts-under-the-lint-gate-2026-11.md	docs-pages	rule		src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py		After changing a workflow's path triggers, run `pixi run -e pyforge-guild docs-github-workflows` in the same change.
bmadlint#6	traps-met-bringing-bmad-scripts-under-the-lint-gate-2026-11.md	spec-surface	rule	nextgov#1,fullpath#1,defects11#6,plugin#5,gitops#6,speedbud#6,exitdom#7,checkout#5,pfci1#7,onepixi#11,skf#14	scripts/spec_surface_check.py	AGENTS.md	A pixi.toml task-description edit is shared surface: estate reconcile, docs-pixi-tasks, memlog lines and scoped stamps on every Spec spec-surface names.
bmadlint#7	traps-met-bringing-bmad-scripts-under-the-lint-gate-2026-11.md	git-worktree-hooks	rule				Never background with `&` inside a foreground Bash call; use run_in_background, or wait with `while kill -0 <pid>; do sleep 10; done`.
levers2#1	traps-met-building-the-remaining-test-and-ci-levers-in-one-c.md	ci-sharding-durations	rule	heraldshard#2,platshard#3,bench#5,liveshard#1,liveshard#4	tests/scripts/test_durations_files.py		Write durations files from runner times: scratch branch adds `--durations=0 --durations-min=0`, dispatch, sum setup/call/teardown, dump sort_keys indent=4.
levers2#2	traps-met-building-the-remaining-test-and-ci-levers-in-one-c.md	ci-sharding-durations	rule	liveshard#2,heraldshard#4			Score a durations file offline: pytest-split duration_based_chunks cuts contiguously per && segment; runner wall is about 0.71 s per summed second.
levers2#3	traps-met-building-the-remaining-test-and-ci-levers-in-one-c.md	ci-sharding-durations	rule		src/shared/packages/pyforge-steward/tests/unit/test_preflight_ci.py;src/shared/packages/pyforge-steward/tests/unit/test_preflight_selection.py;src/shared/packages/pyforge-herald/tests/meta/test_preflight_pages_lane.py		When sharding renames coverage reports, make the gate's pixi task glob match the CI gate job's command, or preflight selection tests fail.
levers2#4	traps-met-building-the-remaining-test-and-ci-levers-in-one-c.md	ci-sharding-durations	rule				Add pytest-split to a newly sharded station's pixi feature; local preflight runs unsharded, so only CI hits 'unrecognized arguments: --splits'.
levers2#5	traps-met-building-the-remaining-test-and-ci-levers-in-one-c.md	test-design	rule				pytest refuses marks on fixtures; put the skipif on each test that uses a module-scoped CLI fixture.
levers2#6	traps-met-building-the-remaining-test-and-ci-levers-in-one-c.md	perf-measurement	rule				Run a script in-process (exec in a fresh __main__ with swapped cwd/env/argv/stdin/sys.path, map SystemExit); keep a subprocess parity test.
levers2#7	traps-met-building-the-remaining-test-and-ci-levers-in-one-c.md	perf-measurement	rule	flagspeed#4			Cache YAML parses per distinct text with CSafeLoader under lru_cache and return deepcopy; diff every output against the old code first.
levers2#8	traps-met-building-the-remaining-test-and-ci-levers-in-one-c.md	ci-workflows	rule				In image jobs read free disk (`df --output=avail -BG /`) and delete toolchains only below 50 GB.
levers2#9	traps-met-building-the-remaining-test-and-ci-levers-in-one-c.md	ci-workflows	rule				Mark every ci-surfaces.yaml row of an opt-in job `dispatch: pause-only`; the default fragment lets manual runs bypass its input check.
levers2#10	traps-met-building-the-remaining-test-and-ci-levers-in-one-c.md	ci-sharding-durations	rule	liveshard#8,atlasshard#3,svcwait#4,checkout#2,heraldshard#1			Measure on the runner before claiming a CI saving; laptop numbers hid the imbalance only a runner probe showed.
levers1#1	traps-met-building-the-remaining-test-ci-and-preflight-lever.md	perf-measurement	rule	sweep#1,flagspeed#1,pfci1#3,speedbud#1			Profile a slow test before sharding it; prove a generator rewrite by rendering every station before and after (`diff -r` empty).
levers1#2	traps-met-building-the-remaining-test-ci-and-preflight-lever.md	perf-measurement	rule				Measure a detector's gain inside detectors-ci, not alone; parallelise uncached git greps (ThreadPoolExecutor, at most 8, per-thread caches merged).
levers1#3	traps-met-building-the-remaining-test-ci-and-preflight-lever.md	docs-pages	rule	defects11#5,blockers15#7,docfix#5,gitops#7,exitdom#1,pfci1#9,python1#8,liveshard#7,platshard#8	src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py		Changing a generator or module a page cites stales it: re-verify the page, move verified:, add a memlog line, stamp that Spec scoped.
levers1#4	traps-met-building-the-remaining-test-ci-and-preflight-lever.md	ci-workflows	fact				lint-types' mypy cache has a lock-hash-free last restore key so lock-moving PRs start from main's cache.
levers1#5	traps-met-building-the-remaining-test-ci-and-preflight-lever.md	landing-ledger	rule	cleanup#1,cleanup#2,liveshard#10,plugin#4,python1#11,heraldshard#10,platshard#7			Diff each worktree feed against the primary's before copying it back; expect feed-behind-twin repairs beside your own keys.
levers1#6	traps-met-building-the-remaining-test-ci-and-preflight-lever.md	preflight-gates	episode	atlasshard#6,platshard#4		docs/how-to/run-and-read-pr-preflight.md	Superseded: doctor's CPU speed-budget test redding under full-preflight load was fixed by a run-alone slot (PR #2423), never a weaker assertion.
levers1#7	traps-met-building-the-remaining-test-ci-and-preflight-lever.md	skills-tooling	fact				FALSE NOW: 'no lane lints _bmad/scripts/' - PR #2434 put the repo's own _bmad/scripts under lint-types.
cleanup#1	traps-met-cleaning-up-landed-worktrees-and-branches-2026-11.md	landing-ledger	rule	levers1#5,cleanup#2,liveshard#10,plugin#4,python1#11,heraldshard#10,platshard#7			Before `steward workspace clean <slug> --delete`, check worktree feeds against ledger and primary, copy newer ones in, delete worktree copies, then clean.
cleanup#2	traps-met-cleaning-up-landed-worktrees-and-branches-2026-11.md	landing-ledger	fact	levers1#5,cleanup#1,liveshard#10,plugin#4,python1#11,heraldshard#10,platshard#7			The primary's Tier-3 feeds drift behind tracked ledgers as work lands from worktrees; the tracked ledger is the record.
cleanup#3	traps-met-cleaning-up-landed-worktrees-and-branches-2026-11.md	git-worktree-hooks	rule	checkout#8			Claude Code refuses `rm -rf $A/$B` with unquoted variables; use literal absolute paths, `${VAR:?}`, or `find <literal> -type f -delete`.
cleanup#4	traps-met-cleaning-up-landed-worktrees-and-branches-2026-11.md	landing-ledger	rule			AGENTS.md	Prove landing with `git merge-base --is-ancestor <tip> refs/remotes/origin/main`; for rebased backups use `git cherry -v main <branch>` then diff content.
cleanup#5	traps-met-cleaning-up-landed-worktrees-and-branches-2026-11.md	git-worktree-hooks	rule	hookdelete#1,bench#4	.claude/hooks/pre-shell.py		The hook refuses branch deletion: list branches proven landed for the operator's `git push origin --delete` and `git branch -D`.
defects11#1	traps-met-closing-eleven-defect-stories-across-eight-station.md	chain-planning	rule	aos#5			A subagent cannot write the initiative ticket: have it prepare the render and run --check; the lead writes once the operator allows it.
defects11#2	traps-met-closing-eleven-defect-stories-across-eight-station.md	chain-planning	rule	memlogcur#1,capmint#1,blockers15#6,flagspeed#6	scripts/chain_currency_sweep_check.py		Amending a station Spec reds chain-currency until brief, PRD, spine and epics are re-read and re-stamped the same day.
defects11#3	traps-met-closing-eleven-defect-stories-across-eight-station.md	preflight-gates	rule	covenv#1			One touched line puts the whole module under the 80% floor in that station's env; give code that skips there in-memory stand-in tests.
defects11#4	traps-met-closing-eleven-defect-stories-across-eight-station.md	station-contracts	rule	blockers15#4	src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py		Package-half test data must not look like out-of-package repo paths; steward's trigger map reads such literals as file reads.
defects11#5	traps-met-closing-eleven-defect-stories-across-eight-station.md	docs-pages	rule	levers1#3,blockers15#7,docfix#5,gitops#7,exitdom#1,pfci1#9,python1#8,liveshard#7,platshard#8	src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py		A fix to code pages cite makes each page stale after commit; re-read every one against the diff.
defects11#6	traps-met-closing-eleven-defect-stories-across-eight-station.md	spec-surface	rule	nextgov#1,fullpath#1,plugin#5,gitops#6,speedbud#6,exitdom#7,checkout#5,bmadlint#6,pfci1#7,onepixi#11,skf#14	scripts/spec_surface_check.py	AGENTS.md	A scoped stamp on a co-governor (spec-pyforge-core, unifying-strategy) refuses until its own memlog names each path; the --accept list names them.
defects11#7	traps-met-closing-eleven-defect-stories-across-eight-station.md	test-design	rule	blockers15#9			Give concurrent pyforge-<station>-test runs in one worktree a private COVERAGE_FILE; they share .coverage.
blockers15#1	traps-met-closing-fifteen-named-blocker-rows-in-one-change-2.md	git-worktree-hooks	rule	herald55#2	.claude/hooks/pre-shell.py		From a primary-cwd session commit with `git -C <worktree> commit`; the hook refuses `cd <worktree> && git commit`.
blockers15#2	traps-met-closing-fifteen-named-blocker-rows-in-one-change-2.md	chain-planning	rule				Record memlog entries as the agent's own and quote the operator's ruling; an agent's `--by user` append is refused.
blockers15#3	traps-met-closing-fifteen-named-blocker-rows-in-one-change-2.md	test-design	rule	lanecontext#1			A test spawning child pytest in tmp_path must drop PYTEST_ADDOPTS from the child env; preflight's --basetemp makes it exit 4.
blockers15#4	traps-met-closing-fifteen-named-blocker-rows-in-one-change-2.md	station-contracts	rule	defects11#4	src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py		Build out-of-tree paths from segments in package-half tests; a whole literal path reads as a file read to the trigger map.
blockers15#5	traps-met-closing-fifteen-named-blocker-rows-in-one-change-2.md	chain-planning	rule	docfix#2,sweep#10,bmadlint#4	tests/scripts/test_tea_playwright_check.py		After minting a Story run `_bmad/scripts/bmad_tea_playwright.py --project <slug>`; every Story id must be in the coverage matrix.
blockers15#6	traps-met-closing-fifteen-named-blocker-rows-in-one-change-2.md	chain-planning	rule	memlogcur#1,capmint#1,defects11#2,flagspeed#6	scripts/chain_currency_sweep_check.py		An initiative ticket render on a station whose PRD, architecture and epics are older trips chain-currency; cascade all three with a dated note.
blockers15#7	traps-met-closing-fifteen-named-blocker-rows-in-one-change-2.md	docs-pages	rule	levers1#3,defects11#5,docfix#5,gitops#7,exitdom#1,pfci1#9,python1#8,liveshard#7,platshard#8	src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py		Editing a file a how-to lists under sources: stales it until re-read and its verified: date moved (doctor's Spec governs the page).
blockers15#8	traps-met-closing-fifteen-named-blocker-rows-in-one-change-2.md	git-worktree-hooks	rule				Commit staged renames before `git merge origin/main`; they block the merge even when main changed none of the files.
blockers15#9	traps-met-closing-fifteen-named-blocker-rows-in-one-change-2.md	test-design	rule	defects11#7			Several agents running `pytest --cov` in one worktree clash on .coverage; use separate worktrees or run coverage one at a time.
checkout#1	traps-met-cutting-ci-s-checkout-and-pixi-setup-and-a-herald.md	ci-workflows	rule				Before proposing a blob-less CI clone, run detectors-ci in a local partial clone and count on-demand fetches; Detectors jobs keep full history.
checkout#2	traps-met-cutting-ci-s-checkout-and-pixi-setup-and-a-herald.md	ci-workflows	rule	liveshard#8,atlasshard#3,svcwait#4,levers2#10,heraldshard#1			setup-pixi time is cache restore, scaling with env size; size it with du over .pixi/envs/<env> before trimming; grep headless=False before dropping Chromium.
checkout#3	traps-met-cutting-ci-s-checkout-and-pixi-setup-and-a-herald.md	pixi-envs	rule				When dropping a package from a shared feature, give environments that keep it their own feature (playwright-full-chromium) so their sets don't move.
checkout#4	traps-met-cutting-ci-s-checkout-and-pixi-setup-and-a-herald.md	pixi-envs	rule	lockstr#1,pinnedpixi#1,python1#4			After removing dependencies, lock with the pinned pixi; `git diff pixi.lock | grep '^+' | grep -v '^+++'` must print nothing.
checkout#5	traps-met-cutting-ci-s-checkout-and-pixi-setup-and-a-herald.md	spec-surface	rule	nextgov#1,fullpath#1,defects11#6,plugin#5,gitops#6,speedbud#6,exitdom#7,bmadlint#6,pfci1#7,onepixi#11,skf#14	scripts/spec_surface_check.py		estate reconcile regenerates docs and stamps doctor, exiting 3 while others drift; stamp each next governor one at a time.
checkout#6	traps-met-cutting-ci-s-checkout-and-pixi-setup-and-a-herald.md	ci-workflows	fact	pfci1#10			A PR that changes pixi.lock misses every pixi cache (key carries the lock hash); a smaller env's faster restore shows only after main writes cache.
checkout#7	traps-met-cutting-ci-s-checkout-and-pixi-setup-and-a-herald.md	test-design	rule				Run src/shared/packages/pyforge-atlas/wasm/build.py before atlas's WASM smoke test; it skips until the build exists.
checkout#8	traps-met-cutting-ci-s-checkout-and-pixi-setup-and-a-herald.md	git-worktree-hooks	rule	cleanup#3			The rm safety check refuses targets built from shell variables; write "${VAR:?}" or a literal path.
checkout#9	traps-met-cutting-ci-s-checkout-and-pixi-setup-and-a-herald.md	ci-workflows	rule				`gh run list --commit` needs the full SHA; `gh run rerun <run> --failed` re-runs only the failed jobs.
checkout#10	traps-met-cutting-ci-s-checkout-and-pixi-setup-and-a-herald.md	test-design	rule	copierflake#1,heraldshard#7			Make byte-comparison tests report what differs (pages_astro.differences_report), not only the path, so a one-off failure can be traced.
svcwait#1	traps-met-cutting-platform-ci-s-service-wait-2026-11-27-pr-2.md	ci-workflows	rule				Read the job's own log (`gh api repos/<repo>/actions/jobs/<id>/logs`) to split 'Initialize containers' into pulls, creates and health wait.
svcwait#2	traps-met-cutting-platform-ci-s-service-wait-2026-11-27-pr-2.md	ci-workflows	rule				For CI service containers use `--health-start-period 30s --health-start-interval 1s`; lowering --health-interval alone lets slow initdb exhaust retries.
svcwait#3	traps-met-cutting-platform-ci-s-service-wait-2026-11-27-pr-2.md	ci-workflows	rule				Test a service health option with any local image whose health turns true after 3 s; pulling postgres or redis needs the operator's yes.
svcwait#4	traps-met-cutting-platform-ci-s-service-wait-2026-11-27-pr-2.md	ci-workflows	rule	liveshard#8,atlasshard#3,levers2#10,checkout#2,heraldshard#1			Prove a workflow-only change on the PR's own CI run.
svcwait#5	traps-met-cutting-platform-ci-s-service-wait-2026-11-27-pr-2.md	ci-workflows	fact				FALSE NOW: platform-ci-test no longer carries full Chromium; Story 117.32 (PR #2431) kept only the headless shell.
svcwait#6	traps-met-cutting-platform-ci-s-service-wait-2026-11-27-pr-2.md	spec-surface	rule				A file in no Spec's surface needs no memlog line or stamp; check spec-surface-check before writing either.
pfci1#1	traps-met-cutting-the-preflight-and-ci-time-2026-11-26-branc.md	preflight-gates	rule				Measure a lane's work as cpu_seconds in .steward/preflight-runs.jsonl, never seconds times workers.
pfci1#2	traps-met-cutting-the-preflight-and-ci-time-2026-11-26-branc.md	preflight-gates	fact		src/shared/packages/pyforge-steward/tests/unit/test_preflight_docs_site_mutex.py		The docs-site lanes share one mutex and end the run; their chain needs the first turn and a slot as wide as its widest lane.
pfci1#3	traps-met-cutting-the-preflight-and-ci-time-2026-11-26-branc.md	perf-measurement	rule	levers1#1,sweep#1,flagspeed#1,speedbud#1			Profile before tuning the scheduler; cProfile overstates call-heavy code, so confirm the gain with wall time.
pfci1#4	traps-met-cutting-the-preflight-and-ci-time-2026-11-26-branc.md	preflight-gates	rule			docs/how-to/run-and-read-pr-preflight.md	Key any cached gate verdict on commit, tree, base, local day and gate variables; expire it; let a later red run revoke it.
pfci1#5	traps-met-cutting-the-preflight-and-ci-time-2026-11-26-branc.md	station-contracts	rule	exitdom#2,speedbud#4,docfix#3,pfci2#2	src/shared/packages/pyforge-steward/tests/meta/test_oracle_map.py;src/shared/packages/pyforge-steward/tests/meta/test_public_contract.py;src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py		A new steward test module needs an oracle-map.md row, contract.md rows for new env vars, and ROOT_HANDOFF_INPUTS for live-tree root handoff.
pfci1#6	traps-met-cutting-the-preflight-and-ci-time-2026-11-26-branc.md	test-design	rule		tests/scripts/test_pyforge_ci_is_stdlib_only.py		A new tests/scripts test must skip through the file's existing guard helper; pyforge-ci has no yaml and the stdlib test pins guarded libraries.
pfci1#7	traps-met-cutting-the-preflight-and-ci-time-2026-11-26-branc.md	spec-surface	rule	nextgov#1,fullpath#1,defects11#6,plugin#5,gitops#6,speedbud#6,exitdom#7,checkout#5,bmadlint#6,onepixi#11,skf#14	scripts/spec_surface_check.py		estate reconcile's doctor stamp can baseline files its memlog line never named (scripts/detectors.py); add a line naming them.
pfci1#8	traps-met-cutting-the-preflight-and-ci-time-2026-11-26-branc.md	chain-planning	rule	cliren#6	scripts/flag_gate_check.py		Double an apostrophe inside a single-quoted story-spec YAML title; flag-gate-check reports the invalid YAML as flag-missing.
pfci1#9	traps-met-cutting-the-preflight-and-ci-time-2026-11-26-branc.md	docs-pages	rule	levers1#3,defects11#5,blockers15#7,docfix#5,gitops#7,exitdom#1,python1#8,liveshard#7,platshard#8	src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py		Touching pixi.toml, pixi.lock, a workflow or a cited module stales every page with an earlier verified: date; re-verify, memlog on doctor, scoped stamp.
pfci1#10	traps-met-cutting-the-preflight-and-ci-time-2026-11-26-branc.md	ci-workflows	fact	checkout#6			A lock-changing PR's CI time is cold (Lint and types 171 s against 88 s); never read it as a warm timing.
python1#1	traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md	pixi-envs	rule		scripts/target_version_check.py		Declare Python once in [feature.interpreter.dependencies]; set sys.modules[spec.name] before exec_module when loading dataclass modules via spec_from_file_location.
python1#2	traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md	pixi-envs	rule		scripts/pin_policy_lib.py		When moving python out of a feature, move its docs/governance/pin-policy.yaml hold to the declaring feature in the same change.
python1#3	traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md	pixi-envs	rule	pinnedpixi#2,onepixi#2,onepixi#5			Diff the lock per environment and platform after a re-solve; give unpinned nodejs pullers the LTS pin >=24.19.0,<27.0,!=25.*.
python1#4	traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md	pixi-envs	rule	lockstr#1,pinnedpixi#1,checkout#4			Move pixi via `pixi exec --spec pixi=<new> ... scripts/bump_pixi_version.py <new>`, lock, and run tasks and pushes under pixi exec until updated.
python1#5	traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md	pixi-envs	rule		scripts/pixi_version_registry.py		bump-pixi-version rewrites registered sites only; find unregistered pins (warden PIXI_VERSION_RANGE, fixtures, pilot skill) with the full preflight.
python1#6	traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md	pixi-envs	fact				pixi 0.85.0 deprecates a named platform entry's platform key; write subdir.
python1#7	traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md	ci-workflows	rule		scripts/target_version_check.py		Get Python in workflows only through .github/actions/setup-estate-python; target-version-check reds other setup-python steps and premature python calls.
python1#8	traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md	docs-pages	rule	levers1#3,defects11#5,blockers15#7,docfix#5,gitops#7,exitdom#1,pfci1#9,liveshard#7,platshard#8	src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py		docs-currency cascades through pages that list re-verified pages; run detectors-ci after each commit until clean.
python1#9	traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md	preflight-gates	rule	heraldshard#11,sweep#7,herald55#1,platshard#5		docs/how-to/run-and-read-pr-preflight.md	Run the full preflight with `-- --keep-going` when many lanes may red; stop-on-red hides later reds.
python1#10	traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md	pixi-envs	rule				Before moving mason's pixi floor, run `pixi run -e pyforge-mason pyforge-mason-test-slow` for fresh self-hosting evidence.
python1#11	traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md	landing-ledger	rule	levers1#5,cleanup#1,cleanup#2,liveshard#10,plugin#4,heraldshard#10,platshard#7		AGENTS.md	Run a bare hand sync in the worktree to repair feed-behind-twin keys; copy the repaired feed back to the primary after merge.
python1#12	traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md	git-worktree-hooks	rule		.claude/hooks/pre-shell.py		The hook reads heredoc text; write messages that mention outward pushes with the file tool and pass them by path.
exitdom#1	traps-met-extending-one-declaration-across-five-stations-in.md	docs-pages	rule	levers1#3,defects11#5,blockers15#7,docfix#5,gitops#7,pfci1#9,python1#8,liveshard#7,platshard#8	src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py		docs-currency judges commit dates: after committing a source, re-verify every listing page, commit, rerun; second-hop pages go stale too.
exitdom#2	traps-met-extending-one-declaration-across-five-stations-in.md	station-contracts	rule	pfci1#5,speedbud#4,docfix#3,pfci2#2	src/shared/packages/pyforge-steward/tests/meta/test_oracle_map.py		Name every new module under steward's tests/ in a spec-pyforge-steward/oracle-map.md row, or test_oracle_map reds.
exitdom#3	traps-met-extending-one-declaration-across-five-stations-in.md	chain-planning	rule	gitops#5,docfix#1	src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py		Word bookkeeping memlog entries 'Surface reconcile ...'; any other entry is a decision that reds test_spec_not_behind_memlog until the initiative ticket re-renders.
exitdom#4	traps-met-extending-one-declaration-across-five-stations-in.md	station-contracts	rule				Station contract tests read exit constants as integer literals; bind them to pyforge.core with a meta-test, never by calling into core.
exitdom#5	traps-met-extending-one-declaration-across-five-stations-in.md	chain-planning	rule		scripts/flag_gate_check.py		A story spec of type feature needs a flag: block or a flag-exempt: value.
exitdom#6	traps-met-extending-one-declaration-across-five-stations-in.md	test-design	rule				Before rewording a user-facing message, grep the tests for the old wording (atlas test_admission pins 'FastMCP').
exitdom#7	traps-met-extending-one-declaration-across-five-stations-in.md	spec-surface	rule	nextgov#1,fullpath#1,defects11#6,plugin#5,gitops#6,speedbud#6,checkout#5,bmadlint#6,pfci1#7,onepixi#11,skf#14	scripts/spec_surface_check.py	AGENTS.md	A cross-station source edit is co-governed (spec-pyforge-core governs every station src/); add a Surface reconcile on each Spec spec-surface names.
exitdom#8	traps-met-extending-one-declaration-across-five-stations-in.md	test-design	rule				Run each station's same-named test module in its own pytest call; one call fails collection with 'import file mismatch'.
gitops#1	traps-met-guarding-the-gitops-branch-before-any-cloud-run-20.md	deploy-platform-security	rule				Give fixes to security code their own independent review; strip user[:password]@ from remotes and print host/owner/repo only.
gitops#2	traps-met-guarding-the-gitops-branch-before-any-cloud-run-20.md	deploy-platform-security	rule	guildimg#2			Widen a secret pattern only with negative tests from the tree (SRI hashes, Django dev keys, PEM base64); run `keys audit --secrets` first.
gitops#3	traps-met-guarding-the-gitops-branch-before-any-cloud-run-20.md	deploy-platform-security	rule				In redaction, mask a PEM-header match to end of line before any literal mask of a resolved value.
gitops#4	traps-met-guarding-the-gitops-branch-before-any-cloud-run-20.md	deploy-platform-security	rule				Scan the gitops branch after nic whatever nic exited with; keep nic's code only when the range cannot be read.
gitops#5	traps-met-guarding-the-gitops-branch-before-any-cloud-run-20.md	chain-planning	rule	exitdom#3,docfix#1	src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py		A memlog event not starting 'Surface reconcile' (or story-landed) reds test_spec_not_behind_memlog until the initiative ticket is re-rendered.
gitops#6	traps-met-guarding-the-gitops-branch-before-any-cloud-run-20.md	spec-surface	rule	nextgov#1,fullpath#1,defects11#6,plugin#5,speedbud#6,exitdom#7,checkout#5,bmadlint#6,pfci1#7,onepixi#11,skf#14	scripts/spec_surface_check.py	AGENTS.md	Read each scoped stamp's baseline diff; name every path on every governing memlog before the next stamp (pixi.toml has four governors).
gitops#7	traps-met-guarding-the-gitops-branch-before-any-cloud-run-20.md	docs-pages	rule	levers1#3,defects11#5,blockers15#7,docfix#5,exitdom#1,pfci1#9,python1#8,liveshard#7,platshard#8	src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py		Changing a source a docs page lists under sources: reds docs-currency until each page is re-read and its verified: date moves.
gitops#8	traps-met-guarding-the-gitops-branch-before-any-cloud-run-20.md	station-contracts	rule		src/shared/packages/pyforge-steward/tests/meta/test_machine_readiness_data.py		A hook type added to REQUIRED_HOOK_TYPES also joins machine-readiness.yaml's git-hooks row and the readiness test fixture in the same change.
gitops#9	traps-met-guarding-the-gitops-branch-before-any-cloud-run-20.md	git-worktree-hooks	rule				`steward workspace clean --delete` refuses --merged-only; pass the slug and --delete alone.
onepixi#1	traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md	pixi-envs	rule				pixi-build host records keep old Python until an exact host pin (python = "3.14.10.*") sits in each [package.host-dependencies].
onepixi#2	traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md	pixi-envs	rule	pinnedpixi#2,onepixi#5,python1#3	scripts/target_version_check.py		Move a lagging package without pixi update: lock once with it pinned in a feature, then once unpinned; pixi keeps what it locked.
onepixi#3	traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md	pixi-envs	rule				Read the lock's conda_source build records (host_packages), not only environments; they install and run their own Python.
onepixi#4	traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md	pixi-envs	fact				marp-cli 4.2.3 caps nodejs below 25, so the estate's single nodejs stays on the 24 line.
onepixi#5	traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md	pixi-envs	rule	pinnedpixi#2,onepixi#2,python1#3			Diff the lock per env and platform after every solve; hold unrelated movers at their locked versions for one lock, then release.
onepixi#6	traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md	pixi-envs	rule		scripts/target_version_check.py		When declaring a runtime once, give every environment that locks it the declaring feature, found from the lock, not the manifest.
onepixi#7	traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md	pixi-envs	fact				The pixi-build cache is .pixi/bld, .pixi/artifacts-v0 and .pixi/meta-v0; old conda-bld/<recipe>_<timestamp> dirs are deletable, keep noarch/ and linux-64/.
onepixi#8	traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md	pixi-envs	fact				conda-forge's gcloud runs the env's python via CLOUDSDK_PYTHON; check with `gcloud info --format='value(basic.python_location)'`.
onepixi#9	traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md	test-design	rule				Adding a runtime feature reds tests comparing whole feature lists (bmad-suite-full, pyforge-marshal); update them in the change.
onepixi#10	traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md	chain-planning	rule	memlogcur#2,cliren#7,docfix#4	scripts/ad_citation_check.py	AGENTS.md	Cite another station's CAP with the colon form (spec-pyforge-steward:STEWRD-CAP-153); the space form reds as a bare CAP.
onepixi#11	traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md	spec-surface	rule	nextgov#1,fullpath#1,defects11#6,plugin#5,gitops#6,speedbud#6,exitdom#7,checkout#5,bmadlint#6,pfci1#7,skf#14	scripts/spec_surface_check.py		Regenerating docs/reference/environments.md rewrites docs/map.yaml's stamp; give it its own memlog line and scoped stamp on spec-pyforge-doctor.
pfci2#1	traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md	docs-pages	rule		src/shared/packages/pyforge-herald/tests/meta/test_site_builders_share_a_worker.py		Herald tests read their build via build_site_dir() / "public", never DOCS_SITE / "public", "build" or ".astro".
pfci2#2	traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md	station-contracts	rule	pfci1#5,exitdom#2,speedbud#4,docfix#3	src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py		Keep a test module that imports pages_astro in the live-tree half; the trigger map derives repo reads through imports.
pfci2#3	traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md	perf-measurement	rule			docs/how-to/run-and-read-pr-preflight.md	Claude Code sets PYTHONDONTWRITEBYTECODE=1 and the operator's terminal does not; state which shell produced a timing.
pfci2#4	traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md	preflight-gates	fact				A full 50-lane run is CPU-bound (about 3,900 CPU-s, 245 s floor on 16 threads); late-admitted xdist lanes get only free cores.
pfci2#5	traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md	preflight-gates	rule		src/shared/packages/pyforge-steward/tests/unit/test_preflight_docs_site_mutex.py		In _next_lane keep 'needed by a pending dependent' ahead of expected seconds; let seconds only break ties.
pfci2#6	traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md	ci-sharding-durations	rule	atlasshard#1			PYTEST_ADDOPTS reaches every pytest segment; pass `--splits 1 --group 1` on a small second segment, or an empty group exits 5.
pfci2#7	traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md	ci-workflows	rule		src/shared/packages/pyforge-doctor/tests/meta/test_preflight_mirrors_scripts_suite.py		When a CI job becomes a matrix with step-level if:, every if: must name a declared part that installs the step's environment.
pfci2#8	traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md	test-design	rule				Start a concurrency test's second run on the first run's state, not a fixed clock; confirm a test can fail before trusting it.
pfci2#9	traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md	perf-measurement	rule				Cache per-module analysis by (module, text) in whole-package mutation tests, with a test that the cache changes no fact.
pfci2#10	traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md	perf-measurement	rule				Forcing all lanes with uncommitted probe lines reds detectors-ci and test-ci-meta and disables reuse; expected during measurement, not a regression.
pfci2#11	traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md	preflight-gates	rule				Regenerating preflight-budgets.toml: keep a red lane's old [lanes]/[work] rows and carry only header comments, or [defaults] duplicates.
pfci2#12	traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md	landing-ledger	rule				The auto-mode check refuses gh pr merge on 'is green'; merge only after the operator says 'Merge it'.
docfix#1	traps-met-landing-a-documentation-fix-with-two-code-stories.md	chain-planning	rule	exitdom#3,gitops#5	src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py		A memlog decision without an initiative ticket re-derive reds test_spec_not_behind_memlog; record an owed Spec correction as a deferred-work row instead.
docfix#2	traps-met-landing-a-documentation-fix-with-two-code-stories.md	chain-planning	rule	blockers15#5,sweep#10,bmadlint#4	tests/scripts/test_tea_playwright_check.py		Add each new story to its station's generated matrix with `_bmad/scripts/bmad_tea_playwright.py --project pyforge-<station>`.
docfix#3	traps-met-landing-a-documentation-fix-with-two-code-stories.md	station-contracts	rule	pfci1#5,exitdom#2,speedbud#4,pfci2#2	src/shared/packages/pyforge-steward/tests/meta/test_public_contract.py;src/shared/packages/pyforge-warden/tests/meta/test_public_contract.py		A new environment variable or Django setting read in steward or warden code needs a row in that station's contract.md.
docfix#4	traps-met-landing-a-documentation-fix-with-two-code-stories.md	chain-planning	fact	memlogcur#2,onepixi#10,cliren#7	scripts/ad_citation_check.py		FALSE NOW: ad_citation_check accepts both canopy:AD-n and 'canopy AD-n' (space form allowed since 2026-11-26).
docfix#5	traps-met-landing-a-documentation-fix-with-two-code-stories.md	docs-pages	rule	levers1#3,defects11#5,blockers15#7,gitops#7,exitdom#1,pfci1#9,python1#8,liveshard#7,platshard#8	src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py		Editing a file another page lists in sources: stales that page after commit; re-read each and move its verified: date.
docfix#6	traps-met-landing-a-documentation-fix-with-two-code-stories.md	preflight-gates	rule	flag3#1			pr-preflight never runs the platform suite: run `platform-ci-local -- --test` yourself (macOS needs a UTF-8 locale and docker present).
docfix#7	traps-met-landing-a-documentation-fix-with-two-code-stories.md	skills-tooling	rule		scripts/lint_types.py	AGENTS.md	Run ruff on package code from the package directory (or lint-types); repo-root --config sorts first-party imports differently.
astro#1	traps-met-making-herald-s-test-builds-keep-the-docs-pages-th.md	docs-pages	rule				Read Astro's phase timings in the build log before choosing a fix; content sync was 4.3 of 7 s.
astro#2	traps-met-making-herald-s-test-builds-keep-the-docs-pages-th.md	docs-pages	rule				A custom Astro loader must digest entries to skip work and delete ids it no longer sees, or deleted pages keep publishing.
astro#3	traps-met-making-herald-s-test-builds-keep-the-docs-pages-th.md	docs-pages	rule				Astro empties its content store on any config change except vite/integrations/adapter; key cacheDir by a hash of build-input-dependent config.
astro#4	traps-met-making-herald-s-test-builds-keep-the-docs-pages-th.md	docs-pages	rule				Reuse rendered pages only when rendering reads nothing but the page; PAGES_REUSE_RENDERED_DOCS stays opt-in for test builds.
astro#5	traps-met-making-herald-s-test-builds-keep-the-docs-pages-th.md	docs-pages	rule				Write herald env reads as literals (envFlagOn('X')); envFlagOn(CONST) escapes the contract test.
astro#6	traps-met-making-herald-s-test-builds-keep-the-docs-pages-th.md	perf-measurement	rule	bench#2,bench#3,bench#7,liveshard#5			Under another session's load alternate off/on runs and read CPU time (/usr/bin/time) beside wall time.
astro#7	traps-met-making-herald-s-test-builds-keep-the-docs-pages-th.md	perf-measurement	rule				Keep measurement instrumentation cheap; copy a file before instrumenting and restore from that copy before any commit.
astro#8	traps-met-making-herald-s-test-builds-keep-the-docs-pages-th.md	pixi-envs	rule				In a fresh worktree create the TMPDIR folder first; `pixi run -e site docs-site-install` fails activation when TMPDIR is missing.
astro#9	traps-met-making-herald-s-test-builds-keep-the-docs-pages-th.md	landing-ledger	rule				If a PR merged before Auto-fix was set, set_monitor refuses; read the merge and checks, then still run the post-merge steps.
sweep#1	traps-met-making-the-chain-currency-sweep-scan-the-fleet-onc.md	perf-measurement	rule	levers1#1,flagspeed#1,pfci1#3,speedbud#1			Profile a slow detector before guessing; memoise tree-only results once (board._FleetScan), keeping per-project failure retries.
sweep#2	traps-met-making-the-chain-currency-sweep-scan-the-fleet-onc.md	perf-measurement	rule	bmadlint#3,flagspeed#5			Prove equivalence finding by finding: load origin/main's module under a dotted package name via spec_from_file_location and compare to_json_dict() per project.
sweep#3	traps-met-making-the-chain-currency-sweep-scan-the-fleet-onc.md	station-contracts	rule		tests/scripts/test_fleet_scan_consumers.py		Call fleet_scan.py through a variable named gen; test_fleet_scan_consumers.py reads gen.<name> by AST.
sweep#4	traps-met-making-the-chain-currency-sweep-scan-the-fleet-onc.md	station-contracts	rule		src/shared/packages/pyforge-doctor/tests/meta/test_package_half_is_the_oracle.py		A package-half test that names a check code must remove it from _UNNAMED_CHECK_CODES.
sweep#5	traps-met-making-the-chain-currency-sweep-scan-the-fleet-onc.md	station-contracts	rule		src/shared/packages/pyforge-doctor/tests/unit/test_sources_registry.py		Each new degrade_on_exception call moves _DEGRADE_CALL_SITES in test_sources_registry.py.
sweep#6	traps-met-making-the-chain-currency-sweep-scan-the-fleet-onc.md	skills-tooling	rule		scripts/lint_types.py		Use functools.partial, not a default-argument lambda; mypy reports 'Cannot infer type of lambda'.
sweep#7	traps-met-making-the-chain-currency-sweep-scan-the-fleet-onc.md	preflight-gates	rule	python1#9,heraldshard#11,herald55#1,platshard#5			Before the first full preflight run the touched station's package and live halves and every scripts lane that reads its source.
sweep#8	traps-met-making-the-chain-currency-sweep-scan-the-fleet-onc.md	test-design	rule				When reading a batch result keyed by name, a missing key reads could-not-run, never pass by omission.
sweep#9	traps-met-making-the-chain-currency-sweep-scan-the-fleet-onc.md	spec-surface	rule				Run the scoped stamp as `pixi run --frozen -e pyforge-guild python scripts/spec_surface_check.py ...`; a green check does not prove the stamp ran.
sweep#10	traps-met-making-the-chain-currency-sweep-scan-the-fleet-onc.md	chain-planning	rule	blockers15#5,docfix#2,bmadlint#4	tests/scripts/test_tea_playwright_check.py		Regenerate the TEA matrix after the last edit to a story spec; its surface list feeds the fingerprint.
guildimg#1	traps-met-making-the-guild-image-s-secret-scans-pass-and-run.md	ci-workflows	rule		tests/scripts/test_guild_image_package_sources_scan_clean.py		guild-container runs only on main and dispatch: after a new secret pattern, run the scan test and `gh workflow run pyforge-station-tests.yml --ref <branch>`.
guildimg#2	traps-met-making-the-guild-image-s-secret-scans-pass-and-run.md	deploy-platform-security	rule	gitops#2	tests/scripts/test_guild_image_package_sources_scan_clean.py		Hold a test key's PEM base64 at 76 chars per line and wrap at 64 on load; 64-char lines match token shapes.
guildimg#3	traps-met-making-the-guild-image-s-secret-scans-pass-and-run.md	deploy-platform-security	rule		tests/scripts/test_guild_image_package_sources_scan_clean.py		Build token character sets at run time (string.ascii_letters + string.digits + "._-"); marshalled .pyc bytes can form a 64-char run.
guildimg#4	traps-met-making-the-guild-image-s-secret-scans-pass-and-run.md	deploy-platform-security	rule		tests/scripts/test_guild_image_package_sources_scan_clean.py		Joined string literals fold into one .pyc constant; format secret-like strings at load from a name, not split literals.
guildimg#5	traps-met-making-the-guild-image-s-secret-scans-pass-and-run.md	ci-workflows	rule				In a workflow_dispatch checkout fetch main with --depth=1 and deepen (25, 100, 400) until git merge-base resolves.
herald55#1	traps-met-minting-one-herald-capability-with-a-docs-only-sto.md	preflight-gates	rule	python1#9,heraldshard#11,sweep#7,platshard#5	src/shared/packages/pyforge-doctor/tests/unit/test_live_cutover_ledger.py	AGENTS.md	Before the first full run: `pyforge steward cutover plan --append` for a new CAP, bmad_tea_playwright.py for a new story, and scribe-pg-up.
herald55#2	traps-met-minting-one-herald-capability-with-a-docs-only-sto.md	git-worktree-hooks	rule	blockers15#1	.claude/hooks/pre-shell.py		The hook reads session cwd: use `git -C <worktree> commit` and `cd <worktree> && git push origin <branch>`.
herald55#3	traps-met-minting-one-herald-capability-with-a-docs-only-sto.md	pixi-envs	rule				A fresh worktree's first `pixi run -e pyforge-guild` builds every path package (over 10 min); start it early and run nothing else in that env.
herald55#4	traps-met-minting-one-herald-capability-with-a-docs-only-sto.md	docs-pages	rule		src/shared/packages/pyforge-herald/tests/meta/test_one_generator.py		Removing a dossier section or stat reds herald's test_one_generator.py live-dossier tests; update them in the same change.
heraldshard#1	traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md	ci-workflows	rule	liveshard#8,atlasshard#3,svcwait#4,levers2#10,checkout#2			Measure setup-pixi (download vs untar) before trimming an env; envs hardlinked inside pyforge-foundry-full save nothing when split.
heraldshard#2	traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md	ci-sharding-durations	rule	levers2#1,platshard#3,bench#5,liveshard#1,liveshard#4			Get runner durations from a never-merged scratch branch adding --durations to PYTEST_ADDOPTS, run via `gh workflow run pyforge-station-tests.yml --ref <branch>`.
heraldshard#3	traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md	test-design	rule		src/shared/packages/pyforge-herald/tests/meta/test_site_builders_share_a_worker.py		A test using a builder module's fixture joins its xdist group; never start a second build inside that test.
heraldshard#4	traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md	ci-sharding-durations	rule	levers2#2,liveshard#2			Estimate splits offline: collect items and xdist_group marks with a trylast plugin, suffix @<group>, run duration_based_chunks, sum runner times.
heraldshard#5	traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md	ci-sharding-durations	fact				Each herald live job pays about 40 s before tests; four shards gained less than the sums predicted.
heraldshard#6	traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md	ci-sharding-durations	rule				Renaming a test moves its durations key: store its module into an empty temp path, move only those keys, fix done specs naming it.
heraldshard#7	traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md	test-design	rule	copierflake#1,checkout#10			Root-cause a recurring flake, never retry it (Pagefind 1.5.2 race fixed by 1.6.0); `npm update <pkg>` moves only that package.
heraldshard#8	traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md	perf-measurement	rule				Generate CPU load on Python 3.14 with subprocess.Popen of `python -c 'while 1: pass'`, not multiprocessing; avoid pkill -f matching your own shell.
heraldshard#9	traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md	git-worktree-hooks	rule				Use absolute paths and subshells `(cd x && ...)`; a broken && chain can run a later `cd ..` from the worktree root.
heraldshard#10	traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md	landing-ledger	rule	levers1#5,cleanup#1,cleanup#2,liveshard#10,plugin#4,python1#11,platshard#7			Filter copied feeds on the exact new keys; a pattern like `grep -v '63-1'` also drops other stations' keys.
heraldshard#11	traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md	preflight-gates	rule	python1#9,sweep#7,herald55#1,platshard#5		docs/how-to/run-and-read-pr-preflight.md	Use `pr-preflight -- --keep-going` to see every red lane in one run.
liveshard#1	traps-met-rebalancing-the-live-halves-ci-shards-and-cutting.md	ci-sharding-durations	rule	levers2#1,heraldshard#2,platshard#3,bench#5,liveshard#4			Store durations from empty under the lane's task with PYTEST_XDIST_AUTO_NUM_WORKERS=4 (@group ids); herald only after docs-site-install with HERALD_DOCS_SITE_REQUIRED=1.
liveshard#2	traps-met-rebalancing-the-live-halves-ci-shards-and-cutting.md	ci-sharding-durations	rule	levers2#2,heraldshard#4			Reproduce CI's split offline before pushing: collect once, suffix grouped ids @<group>, run pytest_split duration_based_chunks.
liveshard#3	traps-met-rebalancing-the-live-halves-ci-shards-and-cutting.md	ci-sharding-durations	rule				A shard's wall time is at least its heaviest xdist group, longest test and start-up; pytest-split balances sums only.
liveshard#4	traps-met-rebalancing-the-live-halves-ci-shards-and-cutting.md	ci-sharding-durations	rule	levers2#1,heraldshard#2,platshard#3,bench#5,liveshard#1			Probe runner times with a --durations=0 commit and simulate before committing CI-measured files; keep laptop files when the probe does not help.
liveshard#5	traps-met-rebalancing-the-live-halves-ci-shards-and-cutting.md	ci-sharding-durations	rule	bench#2,bench#3,bench#7,astro#6			Runner noise is large; read at least two runs before calling a change better or worse.
liveshard#6	traps-met-rebalancing-the-live-halves-ci-shards-and-cutting.md	preflight-gates	rule				Push with TMPDIR off tmpfs (`TMPDIR=$HOME/.cache/pyforge-preflight-tmp/push`); herald built-site tests fail EXDEV on tmpfs, on main too.
liveshard#7	traps-met-rebalancing-the-live-halves-ci-shards-and-cutting.md	docs-pages	rule	levers1#3,defects11#5,blockers15#7,docfix#5,gitops#7,exitdom#1,pfci1#9,python1#8,platshard#8	src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py		Adding then removing a workflow flag still stales docs-currency (commit dates, not content); re-verify with a memlog line and scoped stamp.
liveshard#8	traps-met-rebalancing-the-live-halves-ci-shards-and-cutting.md	ci-sharding-durations	rule	atlasshard#3,svcwait#4,levers2#10,checkout#2,heraldshard#1			Measure a job's anatomy (collection, start-up, tests) before sharding; atlas's gate jobs were the better lever.
liveshard#9	traps-met-rebalancing-the-live-halves-ci-shards-and-cutting.md	ci-workflows	rule		tests/scripts/test_coverage_gates_ci_driver.py;tests/scripts/test_workflows_and_scripts_do_what_they_name.py		Report-only gate jobs need no pixi; removing a setup-pixi step means lowering hits= in scripts/pixi_version_registry.py.
liveshard#10	traps-met-rebalancing-the-live-halves-ci-shards-and-cutting.md	landing-ledger	rule	levers1#5,cleanup#1,cleanup#2,plugin#4,python1#11,heraldshard#10,platshard#7			`workspace start` makes no implementation-artifacts/: copy the primary's tickets.toml in, add keys, copy back after merge, check, then clean --delete.
cliren#1	traps-met-renaming-and-then-removing-a-cli-spelling-2026-11.md	station-contracts	rule				Renaming a station command updates machine-readiness.yaml argv/notes, READMEs, marketplace skills, Frames, personas, golden transcripts and steward's contract.
cliren#2	traps-met-renaming-and-then-removing-a-cli-spelling-2026-11.md	station-contracts	rule				Guard sys.stderr is None and swallow OSError/ValueError (warden _stderr); print(file=sys.stderr) writes stdout when fd 2 is closed.
cliren#3	traps-met-renaming-and-then-removing-a-cli-spelling-2026-11.md	skills-tooling	rule				When a compiled skill cites source lines, reword comments and docstrings keeping line counts so citations stay true.
cliren#4	traps-met-renaming-and-then-removing-a-cli-spelling-2026-11.md	skills-tooling	rule		src/shared/packages/pyforge-mason/tests/meta/test_portal_last_diagnose.py		Commit skf-export-skill's AGENTS.md rewrite alone; mason refuses a commit touching mason source that also edits AGENTS.md.
cliren#5	traps-met-renaming-and-then-removing-a-cli-spelling-2026-11.md	skills-tooling	rule				Remove all of a package's mypy overrides together to see its real debt; one removal shows only that module.
cliren#6	traps-met-renaming-and-then-removing-a-cli-spelling-2026-11.md	chain-planning	rule	pfci1#8	scripts/flag_gate_check.py		A single-quoted YAML title with an apostrophe is invalid frontmatter (flag-gate: 'not valid YAML'); double the quote.
cliren#7	traps-met-renaming-and-then-removing-a-cli-spelling-2026-11.md	chain-planning	rule	memlogcur#2,onepixi#10,docfix#4	scripts/ad_citation_check.py	AGENTS.md	Qualify bare CAP tags in a quoted operator ruling (spec-pyforge-steward:STEWRD-CAP-183) before pasting it into station pages.
plugin#1	traps-met-renaming-registration-names-across-four-packages-2.md	chain-planning	rule		scripts/chain_currency_sweep_check.py		Any package pyproject.toml edit dates the station's code stage past its retro; budget a real retro per station whose pyproject moves.
plugin#2	traps-met-renaming-registration-names-across-four-packages-2.md	test-design	rule				Grep tests for renamed entry-point keys as literals; station tests read pyproject.toml through tomllib.
plugin#3	traps-met-renaming-registration-names-across-four-packages-2.md	chain-planning	rule				Before claiming no capability text moves, grep the initiative ticket, the PRD and the spine for every renamed literal.
plugin#4	traps-met-renaming-registration-names-across-four-packages-2.md	landing-ledger	rule	levers1#5,cleanup#1,cleanup#2,liveshard#10,python1#11,heraldshard#10,platshard#7			Seed a new worktree's Tier-3 feed from the worktree that last wrote it, or the hand sync skips with 'no Tier-3 feed'.
plugin#5	traps-met-renaming-registration-names-across-four-packages-2.md	spec-surface	rule	nextgov#1,fullpath#1,defects11#6,gitops#6,speedbud#6,exitdom#7,checkout#5,bmadlint#6,pfci1#7,onepixi#11,skf#14	scripts/spec_surface_check.py		Expect each stamp to expose the next co-governor's unnamed paths; budget five or six Specs on a busy day.
speedbud#1	traps-met-running-doctor-s-speed-budget-test-alone-in-the-pr.md	perf-measurement	rule	levers1#1,sweep#1,flagspeed#1,pfci1#3			Find what a failing test lacks and time a lane's parts alone before deciding what to change or run alone.
speedbud#2	traps-met-running-doctor-s-speed-budget-test-alone-in-the-pr.md	preflight-gates	rule		src/shared/packages/pyforge-steward/tests/unit/test_preflight_alone_tail.py		Run one task segment alone by splitting at && into `pixi run --frozen -e <env> -- <argv>`; refuse shell syntax; prove quoting by collect counts.
speedbud#3	traps-met-running-doctor-s-speed-budget-test-alone-in-the-pr.md	test-design	rule				Mutate each scheduler line you add and keep only lines a test catches.
speedbud#4	traps-met-running-doctor-s-speed-budget-test-alone-in-the-pr.md	station-contracts	rule	pfci1#5,exitdom#2,docfix#3,pfci2#2	src/shared/packages/pyforge-steward/tests/meta/test_oracle_map.py;src/shared/packages/pyforge-steward/tests/meta/test_cap_citations.py		Name a new steward test module in oracle-map.md and write 'spec-pyforge-steward CAP-n' in its docstring; only the live half catches both.
speedbud#5	traps-met-running-doctor-s-speed-budget-test-alone-in-the-pr.md	preflight-gates	rule		src/shared/packages/pyforge-steward/tests/unit/test_preflight_selection.py		A scheduler change must define what injected run_lane runners see and where dependents move; test_preflight_selection pins the --jobs 1 order.
speedbud#6	traps-met-running-doctor-s-speed-budget-test-alone-in-the-pr.md	spec-surface	rule	nextgov#1,fullpath#1,defects11#6,plugin#5,gitops#6,exitdom#7,checkout#5,bmadlint#6,pfci1#7,onepixi#11,skf#14	scripts/spec_surface_check.py		An earlier stamp can leave unnamed paths that warn drift-presumed later; name them in your memlog line and stamp again.
speedbud#7	traps-met-running-doctor-s-speed-budget-test-alone-in-the-pr.md	skills-tooling	rule				In a fresh worktree lint a file with `.pixi/envs/pyforge-guild/bin/ruff check <file>`; the pixi ruff task rejects file arguments.
atlasshard#1	traps-met-sharding-atlas-s-live-half-2026-11-27-pr-2419-stew.md	ci-sharding-durations	rule	pfci2#6			Multi-run tasks shard run by run with one durations file; run every shard as CI does and sum counts so none is empty (exit 5).
atlasshard#2	traps-met-sharding-atlas-s-live-half-2026-11-27-pr-2419-stew.md	ci-sharding-durations	rule	platshard#2			Write `--durations-path=<path>` in PYTEST_ADDOPTS; the space form can move pytest's rootdir.
atlasshard#3	traps-met-sharding-atlas-s-live-half-2026-11-27-pr-2419-stew.md	ci-sharding-durations	rule	liveshard#8,svcwait#4,levers2#10,checkout#2,heraldshard#1			Measure a job's start-up against its test time before sharding; read the gain from the PR's own CI run.
atlasshard#4	traps-met-sharding-atlas-s-live-half-2026-11-27-pr-2419-stew.md	ci-sharding-durations	fact				Sharding one half moves the gate's critical path to the other half (atlas-gate needs both).
atlasshard#5	traps-met-sharding-atlas-s-live-half-2026-11-27-pr-2419-stew.md	ci-sharding-durations	rule				Matrix jobs upload one artifact per shard (<half>-<group>.json); check the gate globs every shard.
atlasshard#6	traps-met-sharding-atlas-s-live-half-2026-11-27-pr-2419-stew.md	preflight-gates	episode	levers1#6,platshard#4		docs/how-to/run-and-read-pr-preflight.md	Superseded: doctor's speed-budget test redding under full-preflight load now runs alone at the end of the run.
platshard#1	traps-met-sharding-platform-ci-s-test-job-and-building-the-l.md	test-design	rule		src/platform/tests/test_pixi_environment_first_use.py		Tests that run `pixi run -e <env>` install it once under a file lock (pyforge_warden_env fixture), or sharded workers race.
platshard#2	traps-met-sharding-platform-ci-s-test-job-and-building-the-l.md	ci-sharding-durations	rule	atlasshard#2			Write --durations-path=<path>; a bare path value moved the rootdir and dropped src/platform's addopts (AppRegistryNotReady).
platshard#3	traps-met-sharding-platform-ci-s-test-job-and-building-the-l.md	ci-sharding-durations	rule	levers2#1,heraldshard#2,bench#5,liveshard#1,liveshard#4			Measure Platform CI shard times from CI -v logs (per-worker gaps, skip each first); each shard pays about 76 s sharding cannot split.
platshard#4	traps-met-sharding-platform-ci-s-test-job-and-building-the-l.md	preflight-gates	episode	levers1#6,atlasshard#6		docs/how-to/run-and-read-pr-preflight.md	Superseded: read a lone speed-budget red as load; the preflight now runs that segment alone.
platshard#5	traps-met-sharding-platform-ci-s-test-job-and-building-the-l.md	preflight-gates	rule	python1#9,heraldshard#11,sweep#7,herald55#1		docs/how-to/run-and-read-pr-preflight.md	Measure a touched run in a scratch clone with origin/main set to HEAD, passing `-- --keep-going`.
platshard#6	traps-met-sharding-platform-ci-s-test-job-and-building-the-l.md	perf-measurement	rule				Read the journal's lane timeline and measure scheduler changes in a clone before keeping them; hyperthreads are not free cores.
platshard#7	traps-met-sharding-platform-ci-s-test-job-and-building-the-l.md	landing-ledger	rule	levers1#5,cleanup#1,cleanup#2,liveshard#10,plugin#4,python1#11,heraldshard#10			`workspace clean --delete` refuses a worktree holding its own Tier-3 feed copy; confirm the primary has every key, delete the copy, clean again.
platshard#8	traps-met-sharding-platform-ci-s-test-job-and-building-the-l.md	docs-pages	rule	levers1#3,defects11#5,blockers15#7,docfix#5,gitops#7,exitdom#1,pfci1#9,python1#8,liveshard#7	src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py		The touched preflight defers detectors-ci; run detectors-ci or the full scope to catch stale pages, then re-verify them.
platshard#9	traps-met-sharding-platform-ci-s-test-job-and-building-the-l.md	landing-ledger	rule				A branch stacked on another PR needs no rebase; once the base merges with --merge, the stacked PR shows only its own commits.
flagspeed#1	traps-met-speeding-the-flag-scripts-2026-11-27-pr-2440-docto.md	perf-measurement	rule	levers1#1,sweep#1,pfci1#3,speedbud#1			Profile a suite's floor before sharding; one 17.5 s call set it, so faster code beat more shards.
flagspeed#2	traps-met-speeding-the-flag-scripts-2026-11-27-pr-2440-docto.md	perf-measurement	rule				On Python 3.14 avoid PurePath.relative_to/is_relative_to in hot loops; compare a with_segments prefix and reject absolute/relative mixes first.
flagspeed#3	traps-met-speeding-the-flag-scripts-2026-11-27-pr-2440-docto.md	perf-measurement	rule				A tuple of candidates evaluates every element eagerly; never put an expensive fallback like resolve() in it.
flagspeed#4	traps-met-speeding-the-flag-scripts-2026-11-27-pr-2440-docto.md	perf-measurement	rule	levers2#7			Cache pure parses by input text, not path or mtime; cache refusals too; hand each caller a deep copy.
flagspeed#5	traps-met-speeding-the-flag-scripts-2026-11-27-pr-2440-docto.md	perf-measurement	rule	bmadlint#3,sweep#2			Prove equivalence in place: PYTHONHASHSEED=0, `git show origin/main:<path> > <path>`, run, restore; check which version loaded with hasattr.
flagspeed#6	traps-met-speeding-the-flag-scripts-2026-11-27-pr-2440-docto.md	spec-surface	rule	memlogcur#1,capmint#1,defects11#2,blockers15#6			Run spec-surface-check before writing memlog lines; if it is clean skip them, since a memlog append alone trips chain-currency.
flagspeed#7	traps-met-speeding-the-flag-scripts-2026-11-27-pr-2440-docto.md	ci-workflows	fact				The Detectors workflow's longest job is scripts-suite (94 s: 24 s checkout, 51 s pyforge-doctor-scripts-test).
```

## Project and reference: every record

```tsv
file	kind	date	still-true	evidence	durable-home	superseded-by	recommend	reason
project/2026-09-25-operator-stopped-both-fleet-drains-by-explicit-de.md	session-close	2026-09-25	no	steward 60-2/60-3/60-4/61-5/62-2/62-3 and marshal 46-9/46-10/47-1/54-1 read done in ledgers; PRs #1563/#1564/#1576 CLOSED (gh pr view); fold done by #1605 (merge 7429aea69a)	docs/dreams/pyforge-unifying-strategy.md § Consolidation — 2026-09-25 (l.735)	project/2026-09-25-pr-1605-folds-prs-1563-1564-1576-the-bmad-method.md; project/2026-09-26-pr-1607-merged-f69e0d4d8a-10-commits-the-bmad-sui.md	archive	Next-focus handoff fully executed; no open ask left
project/2026-09-25-pr-1605-folds-prs-1563-1564-1576-the-bmad-method.md	landed	2026-09-25	partly	#1605 merge 7429aea69a on main; #1563/#1564/#1576 CLOSED (gh); ask (5) fixed: scripts/scribe_pg.py puts the socket in a short per-user dir; asks (3)/(4) not re-verified	docs/dreams/pyforge-unifying-strategy.md § Consolidation — 2026-09-25; AGENTS.md § Policy (PG17) and § Running (pyforge-foundry-full default)	project/2026-09-26-pr-1607-merged-f69e0d4d8a-10-commits-the-bmad-sui.md	archive	Landed; its rulings are in AGENTS.md and the Dream; asks 1, 2 and 5 closed
project/2026-09-26-operator-direction-not-started-mason-should-have.md	open-item	2026-09-26	no	Realized: AGENTS.md § Policy carve-out (operator ruling 2026-09-28) for .claude/skills/pyforge-mason/; that dir exists (0.1.0-0.1.2, active/); Dream entry docs/dreams/pyforge-mason.md:191 (2026-09-27)	docs/dreams/pyforge-mason.md 2026-09-27 entry; AGENTS.md § Policy		archive	Direction done; body now contradicts AGENTS.md (says Policy forbids the skill dir)
project/2026-09-26-pr-1607-merged-f69e0d4d8a-10-commits-the-bmad-sui.md	landed	2026-09-26	partly	f69e0d4d8a is ancestor; fact (1) is now FALSE: pixi.toml:770 says the feedstock ships a __win variant so no SelfExplainML channel pin is needed; queued stories steward 67-1, herald 26-1, scribe 21-1/22-1, marshal 46-9/46-10/47-1/54-1 all done; DW-steward-suite-advance-gaps-2026-09-25 open, DW-marshal-baseline-drift-supersession-2026-09-25 open, DW-marshal-disp020-stale-refusal-2026-09-25 closed	DW rows in steward/marshal deferred-work ledgers; retros/retro-pyforge-marshal-2026-09-26.md; pixi.toml:770 comment		archive	Stale and misleading (channel-pin rule reversed); open debts live in DW rows
project/2026-09-27-close-the-short-name-base-ref-hardening-is-comple.md	landed	2026-09-27	yes	#1633 merge 2e18296b6a on main; tests/scripts/test_workflow_diff_bases_name_full_refs.py tracked	story specs marshal 60.1-63.1, doctor 31.1-32.1, mason 18.1, warden 13.1, steward 70.1; the guard test		archive	Landing record; the class is held by a test
project/2026-09-29-operator-ruling-a-test-only-cfe-fix-that-was-alre.md	ruling	2026-09-29	yes	Rule restated in AGENTS.md § Behavioural guidelines 3 and Dream-first item 5; mason SCRIBE-CAP-34/Story 24.1	AGENTS.md; spec-pyforge-mason .memlog.md (SCRIBE-CAP-34)		keep	HARD CITE: AGENTS.md:95 names this path (governance-currency + scribe test_every_team_memory_path_agents_md_cites_exists); also doctor spec-45-3:61
project/2026-09-29-operator-ruling-OT-FT-CDO-auto-recipe-is.md	ruling	2026-09-29	yes	mason 23-1/23-2/23-3 done; spec-pyforge-mason/.memlog.md:752 '(decision by operator) 2026-09-29: auto-recipe is not needed'	spec-pyforge-mason .memlog.md:751-753; the initiative ticket SCRIBE-CAP-33; docs/dreams/pyforge-mason.md realization log		archive	Ruling in force but held by the Spec memlog; work done
project/2026-09-29-operator-rulings-one-archive-strategy-spec-one-ch.md	ruling	2026-09-29	yes	CHAIN-STANDARD § 11 (l.326-333) states it ('Nothing is deleted; every move is a git mv'); docs/specs gone, docs/intake README-only	_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md § 11; the initiative ticket SCRIBE-CAP-11	project/2026-10-26-one-chain-archive-mop-spec-one-chain-per-station.md	archive	Rule lives in CHAIN-STANDARD; its 2026-09-29 counts are stale
project/2026-10-01-marshal-story-79-1-dispatch-land-finalize-s-scan.md	trap	2026-10-01	yes	marshal 79-1 done; spec-79-1 holds the pre-fetch analysis (9 hits for _scan_promotions/pre-fetch); deliberately kept by archive commit af2d5799d7	_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-a-landing-leaves-nothing-for-the-operator-to-fin/tickets/story-a-landing-promotes-the-story-s-tier-3-feed-row-a-plan.md		fold-into:feedback/ (one test-fidelity entry merged with mason-story-26-1)	Reusable test lesson misfiled under project; merging two receipts into one feedback entry frees a line
project/2026-10-01-operator-rulings-deferral-burn-down-before-phase.md	ruling	2026-10-01	no	Executed: marshal 66-1/72-1/73-1/73-2 done; doctor sources/hygiene.py present (wired warn-only); doctor specs 38.1-38.3 carry 'stop the inflow'	doctor tickets.toml + spec-38-1..38-3; marshal specs 66.1/72.1/73.x		archive	Wave executed; constraints realized in code
project/2026-10-04-operator-ruling-preserved-work-refs-adopt-the-arc.md	ruling	2026-10-04	yes	preserve_keep = 0 in marshal ARCHITECTURE-SPINE/PRD/epics; preserve_refs grammar shipped; 4 protected-refs rulesets live (gh api)	marshal research/preserved-work-refs-2026-10-04-review.md § Open questions; marshal ARCHITECTURE-SPINE; PRD		archive	In force but durable in the review record and spine. Soft cite: review.md:9 names this path (ungated; per Story 32.2 not rewritten)
project/2026-10-05-operator-ruling-marshal-story-86-2-local-recipes.md	ruling	2026-10-05	no	marshal 86-2 now reads done; DW-FU-12-2 (marshal) closed; PR #1872 CLOSED (gh)	marshal spec-86-2; DW-FU-12-2 resolution		archive	The park and its open decision are resolved
project/2026-10-06-session-close-main-a16ab7f7e2-re-verified-2026-10.md	session-close	2026-10-06	partly	scripts/worktree_sweep.py exists; DW-doctor-27-6 open; free-threading rulings made 2026-10-07; the pre-push TRAP (the reason Story 32.2 kept this) is now mechanized: docs/governance/machine-readiness.yaml:110-116 git-hooks row probes pre-commit/commit-msg/pre-push (steward machine.py _probe_git_hooks); precommit_config_check REQUIRED_HOOK_TYPES includes pre-push	DW-doctor-27-6; docs/governance/machine-readiness.yaml git-hooks row; docs/dreams/pyforge-steward.md	project/2026-10-17-session-close-main-ff13960509-landed-since-the-20.md; project/2026-11-10-session-close-main-e694e9911a-zero-open-prs-the-e.md	archive	Its one unique rule is now a steward init check
project/2026-10-07-independent-review-of-the-steward-free-threading.md	ruling	2026-10-07	yes	Rulings stand, CAP not minted: no free-threading code under pyforge-steward src, no python-gil pin in pixi.toml; Dream records 'ruled 2026-10-07' (l.602-702)	docs/dreams/pyforge-steward.md 2026-10-06 entry § Open rulings; steward research/free-threading-readiness-dream-review-2026-10-07.md		archive	Every ruling and next step is in the Dream entry
project/2026-10-10-operator-owned-actions-agents-never-do-these-outw.md	open-item	2026-10-10	partly	(1) atlas 25-1 and warden 15-1 done, so the publish happened; (2) warden 16-1 done; (3) staged-recipes #33977/#33978 still OPEN (gh) = DW-mason-25-15-2 open; (4) docs/foundry/upstream-todos.yaml exists	DW-mason-25-15-2 (mason ledger l.1933); docs/foundry/upstream-todos.yaml		archive	The one open ask is carried by a DW row
project/2026-10-12-later-doctor-43-1-landed-2167-bmad-drift-now-know.md	landed	2026-10-12	partly	doctor 43-1 done; atlas 24-2, marshal 33-11, mason 22-3/22-4, steward 87-2 still blocked; warden 16-1/16-5 done (fleet-target ask closed)	doctor spec-43-1; ledgers	project/2026-11-10-session-close-main-e694e9911a-zero-open-prs-the-e.md	archive	Receipt; blocked list restated by the 2026-11-10 close and the ledgers
project/2026-10-13-estate-refresh-chain-steward-cap-167-fr-40-epic-1.md	landed	2026-10-13	yes	steward 100-1..100-7 all done; Q3/Q10 (--transitive, realize --yes operator-only) are hook-enforced session denials in AGENTS.md	docs/dreams/pyforge-steward.md 2026-10-13 entry ('hand batch is superseded'); the archived estate-refresh plan PLAN-2026-10-13.md; docs/how-to/refresh-the-estate.md		archive	Epic done; rulings enforced by the hook and the how-to
project/2026-10-14-atlas-story-31-1-dispatch-pyforge-atlas-31-1-pyfo.md	landed	2026-10-14	yes	atlas 31-1 done; DW-atlas-steward-100-7-1 closed	atlas spec-31-1		archive	Landing receipt
project/2026-10-16-pages-redesign-landed-pr-2240-merged-as-38ec9a2d2.md	landed	2026-10-16	partly	38ec9a2d25 ancestor; DW-herald-42-1-1, DW-steward-43-6-1, DW-steward-43-7-1, DW-herald-102-3-1 open; DW-steward-102-4-1/102-5-1 closed	story specs herald 42.x/43.x, steward 102.x, doctor 48.2/34.7; DW rows	project/2026-10-17-session-close-main-ff13960509-landed-since-the-20.md	archive	Open items are all DW rows
project/2026-10-17-kedro-viz-is-back-on-pages-2247-resumed-every-ci.md	landed	2026-10-17	yes	6fa7150e2b ancestor; local conf/local/credentials.yml now carries the six keys; atlas the initiative ticket no longer has 'stub-credentials step unchanged'	atlas spec-32-1; steward memlog:1119	project/2026-10-17-session-close-main-ff13960509-landed-since-the-20.md	archive	Both operator asks closed. Soft cite: steward .memlog.md:1119
project/2026-10-17-session-close-main-ff13960509-landed-since-the-20.md	session-close	2026-10-17	partly	Landed list all on main; named worktrees gone (git worktree list); ~/.local/share/pyforge/stray-patches-2026-10-16/ still present (holds pyforge-marshal/) = the ask Story 32.2 kept it for; DWs open in ledgers	DW rows (steward-49-1-1, scribe/warden/steward-103-3-1, mason DW-12-2-1, herald DW-21-7-1)	project/2026-10-18-addendum-to-the-2026-10-17-session-close-main-488.md; project/2026-11-10-session-close-main-e694e9911a-zero-open-prs-the-e.md	fold-into:project/operator-inbox-as-of-2026-09-19-the-asks-a-session-cannot-cl.md, then archive	Only unique content is the stray-patches delete ask
project/2026-10-17-the-protected-refs-rulesets-are-live-on-rxm7706-l.md	reference	2026-10-17	yes	gh api repos/.../rulesets lists exactly the 4 named rulesets, no protected-refs-no-deletion	docs/governance/rulesets/protected-refs.json; protected_refs_ruleset_check.py; DW-steward-102-5-1 resolution ('no bypass actors'); AGENTS.md § Session guardrails	project/2026-10-17-session-close-main-ff13960509-landed-since-the-20.md	archive	State fact held by the declaration file, its check and the DW resolution
project/2026-10-18-addendum-to-the-2026-10-17-session-close-main-488.md	session-close	2026-10-18	partly	Guard landed as doctor 45-3 (done, spec-45-3); worktree gone; the six merged branches are STILL on origin (git ls-remote 2026-11-28): cfe-net-paths-2026-10-14, dispatch/pyforge-steward/102.2, docs-bodies-and-fleet-test-2026-10-14, pages-redesign-complete-2026-10-15, pages-redesign-dreams-2026-10-13, pages-redesign-lane-b-2026-10-15	none for the branch-delete ask		fold-into:project/operator-inbox-as-of-2026-09-19-the-asks-a-session-cannot-cl.md, then archive	Open operator ask with no other home (Story 32.2 kept it for this)
project/2026-10-18-operator-rulings-atlas-fills-its-own-data-spec-py.md	ruling	2026-10-18	partly	atlas 36-1 done, 36-3 blocked; PYFORGE_ATLAS_CREDENTIALED in atlas spine/PRD/epics; cf-graph split in spec-34-3	atlas .memlog.md; PRD; ARCHITECTURE-SPINE; epics; spec-34-3	project/2026-10-19-operator-rulings-atlas-vizro-boards-spec-pyforge.md	archive	Rulings live in the atlas chain
project/2026-10-19-operator-rulings-atlas-vizro-boards-spec-pyforge.md	ruling	2026-10-19	partly	'Data-first + 10 rewires' and 'Weekly + on push' in atlas memlog/PRD/epics; 37-5..37-10 done; identity-board clause amended 2026-10-21	atlas .memlog.md; PRD; epics; spec-37-2	project/2026-10-21-operator-ruling-atlas-story-37-2-spec-pyforge-atl.md	archive	In chain; partly superseded
project/2026-10-21-operator-ruling-atlas-story-37-2-spec-pyforge-atl.md	ruling	2026-10-21	yes	atlas 37-2 done; '871 rows' in atlas memlog/PRD/spec-37-4	atlas .memlog.md; spec-37-2; PRD		archive	Durable in chain. Soft cites: atlas .memlog.md:945, core .memlog.md:740, unifying-strategy .memlog.md:531 (ungated; readable at archive path)
project/2026-10-23-operator-ruling-atlas-story-37-6-spec-pyforge-atl.md	ruling	2026-10-23	yes	atlas 37-6 done; repodata.json.zst in atlas epics/PRD/DW/retro	atlas spec-37-6; PRD; epics		archive	In chain
project/2026-10-23-steward-story-13-6-workspace-started-from-another.md	landed	2026-10-23	yes	steward 13-6 done; DW-steward-13-6 and DW-steward-13-6-2 open	steward spec-13-6; DW rows		archive	Open gaps are DW rows
project/2026-10-23-the-8-legacy-refs-marshal-story-87-18-newly-lists.md	open-item	2026-10-23	yes	29 preserve/archive tags are local-only (git tag -l vs git ls-remote --tags); archive/heads/archive/crewai-toolkit-wip-2026, archive/tags/recover-scribe-1-3, preserve/unbound/hand-6069fa46, preserve/pyforge-marshal/47.1/hand-80e85c57 not on origin; spec-87-18 still says --execute waits on the operator (stale)	none (spec-87-18 is out of date on this)		keep (or fold-into:project/operator-inbox-as-of-2026-09-19-the-asks-a-session-cannot-cl.md)	Only record that the twins exist locally and await an operator push
project/2026-10-26-cap-7-retrofit-spec-feature-flag-governance-cap-7.md	landed	2026-10-26	yes	PR #2327 = merge 839955810d (110-1); retirement stories marshal 110-38, steward 114-9, atlas 42-4, scribe 29-2 backlog (cleanup 2027-01-24)	ledgers; spec-feature-flag-governance; flag cleanup dates		archive	Due-later items are ledger rows
project/2026-10-26-one-chain-archive-mop-spec-one-chain-per-station.md	landed	2026-10-27	yes	7a167ba6b6 ancestor; docs/specs gone, docs/intake README-only; trigger-map and union-merge lessons exist in feedback/	stories atlas 44.1, doctor 53.1, herald 48.1, marshal 111.1 …; CHAIN-STANDARD § 11; spec-44-1/53-1 (docs-site-validate-links)		archive	Landed; lessons held by specs and feedback
project/2026-10-26-operator-ruling-on-the-fr-arrow-re-audit-yes-forb.md	ruling	2026-10-26	yes	CHAIN-STANDARD § 12 quotes the amendment (AGENTS.md cites § 12); 'yes forbid it' in atlas spec-41-1/41-2 and PRD	CHAIN-STANDARD § 12; story specs atlas 41.1, doctor 50.1, …		archive	Rule lives in CHAIN-STANDARD
project/2026-10-26-operator-rulings-on-the-one-chain-residue-re-audi.md	ruling	2026-10-26	yes	Marshal factory-doc set declared in CHAIN-STANDARD § 1 ('rebuild contract' in marshal PRD/README/memlog); steward 113-1 done	CHAIN-STANDARD § 1; spec-pyforge-marshal .memlog.md; Guild memlog		archive	In governance and memlogs
project/2026-10-26-platform-ci-test-job-timeouts-runs-39925508594-40.md	landed	2026-10-26	partly	PR #2325 merge 97c8211773; steward 112-1 done; open question moot (pyforge-station-tests.yml has no --with-deps; browsers come from the lock since 131.1); 'next free ids' line stale	steward spec-112-1; spec-pyforge-steward:STEWRD-CAP-174	project/2026-11-23-landed-steward-story-131-1-epic-131-spec-pyforge.md	archive	Resolved or stale
project/2026-10-27-operator-rulings-preflight-and-ci-speed-plan-appr.md	ruling	2026-10-27	yes	D2 done (coverage-gates.yml removed); D4 'never by narrowing' in steward memlog/PRD/epics; 'ruling D4' in doctor spec-55-4	spec-pyforge-steward .memlog.md; steward PRD; epics; doctor memlog		archive	Standing rulings held by the steward chain
project/2026-10-27-wave-2-of-spec-pyforge-steward-cap-175-landed-pr.md	landed	2026-10-27	yes	0101b8a553 and 3b4c04d058 ancestors; PAUSE_COVERAGE_GATES gone (gh api actions/variables returns none)	specs steward 117.3/117.4, doctor 55.4	project/2026-11-26-landed-the-preflight-and-ci-budget-pr-2405-merged.md	archive	Receipt; operator step done
project/2026-10-31-session-close-main-b9cc03bcc2-nebari-hosting-stew.md	session-close	2026-10-31	partly	118-3 backlog, inputs listed in spec-118-3; nic 0.17.0 still unpublished (pixi.lock resolves nebari-infrastructure-core 0.14.0; pixi.toml:654 'floor tracks publish until 0.17.0'); upstream findings restated in feedback/attended-nkp-*	spec-118-3; feedback/attended-nkp-bring-up-on-rootless-docker-kind-steward-story.md; feedback/attended-nkp-pack-install-...; docs/how-to/host-nebari.md	project/2026-11-27-landed-the-gitops-branch-is-guarded-before-any-cl.md (118.3 inputs)	fold-into:project/operator-inbox-as-of-2026-09-19-the-asks-a-session-cannot-cl.md, then archive	Story 32.2 review kept it only for the nic 0.17.0 publish ask
project/2026-11-05-operator-ruling-mason-story-25-19-spec-pyforge-ma.md	ruling	2026-11-05	yes	mason 25-19 done; 'Exempt it by name' in spec-25-19 and mason memlog	mason spec-25-19; spec-pyforge-mason .memlog.md		archive	In force; held by spec and memlog
project/2026-11-05-operator-ruling-mason-story-25-23-dw-mason-25-22.md	ruling	2026-11-05	yes	mason 25-23 done; DW-mason-25-22-3 closed; DW-mason-25-23 (reactpy-router) open	mason spec-25-23; DW-mason-25-23		archive	Held by spec and DW row
project/2026-11-05-operator-ruling-on-n1-dw-steward-egm-2026-11-05-1.md	ruling	2026-11-05	no	Executed: steward 21-6 done (merge a1a2c2a3aa); DW-steward-egm-2026-11-05-1 and DW-steward-21-6-2 closed; steward 29-5 done	steward spec-21-6; unifying-strategy .memlog.md/SPEC ('honest runner first')	project/2026-11-06-operator-rulings-on-wiring-the-seven-start-tools.md	archive	Both halves done
project/2026-11-06-operator-rulings-on-wiring-the-seven-start-tools.md	ruling	2026-11-06	yes	'Dispatch, gated'/'Accept list' in steward spec-119-1..119-4 and unifying-strategy memlog; DW-steward-119-1 and DW-steward-119-4 open	steward spec-119-1..119-4; unifying-strategy .memlog.md; DW-steward-119-1/119-4		keep	In force; CITED in mason spec-42-1 frontmatter surface: (l.26) and a negative git-grep AC (l.104) — move only after checking story-surface readers
project/2026-11-10-operator-ruling-addendum-to-the-same-day-s-four-c.md	ruling	2026-11-10	yes	'Retire both' in atlas spine/epics/DW/readiness report	docs/dreams/pyforge-unifying-strategy.md Realization log 2026-11-10 (addendum); capability-ledger rows	project/2026-11-10-operator-rulings-second-addendum-cutover-readines.md	archive	Recorded in the Dream realization log
project/2026-11-10-operator-rulings-on-the-cutover-after-a-nine-audi.md	ruling	2026-11-10	yes	steward 44-4/44-5/44-6 blocked (retired); writer-lock rule restated in AGENTS.md § Policy	docs/dreams/pyforge-unifying-strategy.md Realization log 2026-11-10; AGENTS.md § Policy; cutover-readiness audits		archive	In Dream and AGENTS.md. Soft cite: steward _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/research/cutover-readiness-audit-2026-11-10.md:213
project/2026-11-10-operator-rulings-second-addendum-cutover-readines.md	ruling	2026-11-10	yes	'Accept all, run mint' in atlas specs 41-2/46-1/46-2; flip still an attended operator act	docs/dreams/pyforge-unifying-strategy.md Realization log 2026-11-10 (second addendum); CHAIN-STANDARD § 4		archive	In the Dream
project/2026-11-10-session-close-main-e694e9911a-zero-open-prs-the-e.md	session-close	2026-11-10	partly	Stray Postgres pid 2606934 gone (ps); steward 29-5 done; DW-scribe-egm-2026-11-05-3 done; DW-steward-119-2 resolved; DW-steward-119-4/119-1/119-1-2/119-1-3/119-1-4/119-2-2/21-6-4, DW-mason-25-17/25-18/25-22-2/egm-2026-11-1, DW-warden-egm-2026-11-1, DW-herald-egm-2026-11-01-1, DW-steward-egm-2026-11-1 open; test_slice1_equivalence.py untracked (DW-12-2-1 stale); asks (3) EGM 60-of-918 sampling and (4) STW-D-F1 appear in no other record (egm-audit-2026-11-05.md marks STW-D-F1 reject)	DW rows; _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/research/egm-audit-2026-11-05.md	project/2026-11-13-session-close-main-dca04bd9e9-pr-2371-merged-remo.md	fold-into:project/operator-inbox-as-of-2026-09-19-the-asks-a-session-cannot-cl.md (EGM-sampling ask; STW-D-F1 if still wanted), then archive	Everything else is held by DW rows and ledgers
project/2026-11-11-operator-consent-start-build-the-cutover-readines.md	ruling	2026-11-11	no	Consent spent: PR #2371 merged dca04bd9e9; 121-5/39-2/41-3 still blocked as stated	spec-pyforge-core .memlog.md:876; spec-pyforge-testing-charter .memlog.md:92	project/2026-11-13-session-close-main-dca04bd9e9-pr-2371-merged-remo.md	archive	One-PR consent, used. Soft cites: two memlogs (ungated)
project/2026-11-13-scribe-close-of-the-cutover-readiness-change-bran.md	session-close	2026-11-13	no	steward 122-5 done; doctor 58-4 done; follow-ups closed	scribe spec-31-4; scribe memlog	project/2026-11-13-session-close-main-dca04bd9e9-pr-2371-merged-remo.md	archive	Every named follow-up closed
project/2026-11-13-session-close-main-dca04bd9e9-pr-2371-merged-remo.md	session-close	2026-11-13	partly	dca04bd9e9 ancestor; CI trap fixed in 1fac4d638e; memlog trap restated in feedback/traps-met-* (test_spec_not_behind_memlog); 121-5/39-2/41-3 blocked; DW-21-7-1 open	feedback/traps-met-landing-a-documentation-fix-...; DW-21-7-1 (herald); ledgers		archive	Traps already in feedback
project/2026-11-18-addendum-to-the-same-day-s-session-close-pr-2373.md	session-close	2026-11-18	partly	Rulings in doctor specs 60.1-60.3 ('FIRST CLASS DEVELOPMENT HOST', ctranslate2, manticore/antigravity supported); DW-doctor-59-6-1 and DW-steward-126-3-1 resolved; doctor 59-8/60-4 done; pixi upstream report handed to operator (2026-11-21 record)	doctor epics + specs 60.1-60.3; DW resolutions; doctor spec-59-1 (case collision); memlogs (undeclared hold)	project/2026-11-21-operator-ruling-on-dw-steward-126-3-1-steward-s-c.md	archive	Asks closed; traps held elsewhere
project/2026-11-18-session-close-pr-2373-branch-docs-full-refresh-20.md	session-close	2026-11-18	no	#2373 merged as 424ce69fc2 (Merge pyforge-doctor/59-8); purge-preserved-refs.md:21 now settles the scribe-capture step; antigravity/manticore pages kept (spec-60-3); hooks now probed by machine-readiness git-hooks row	doctor specs 59.x/60.x; docs/governance/machine-readiness.yaml	project/2026-11-18-addendum-to-the-same-day-s-session-close-pr-2373.md	archive	All four asks closed
project/2026-11-21-operator-ruling-on-dw-steward-126-3-1-steward-s-c.md	ruling	2026-11-21	yes	DW-steward-126-3-1 resolved (steward Epic 127); docs/dreams/pyforge-steward.md:8153-8164 records 'Platform host'	docs/dreams/pyforge-steward.md; DW resolution l.7374		archive	Durable in Dream and DW; upstream pixi report is the operator's own (not verified)
project/2026-11-23-landed-steward-story-131-1-epic-131-spec-pyforge.md	landed	2026-11-23	partly	20f5977014 ancestor; full Chromium narrowed by 117.32; pin-policy.yaml playwright row carries reason/until	steward spec-131-1; docs/governance/pin-policy.yaml; CFE G131	project/2026-11-27-landed-ci-environments-carry-the-headless-chromiu.md	archive (optionally fold the driver-move steps into docs/how-to/refresh-the-estate.md)	Receipt; procedure in spec and pin-policy
project/2026-11-25-operator-rulings-on-dw-steward-134-2-1-and-dw-ste.md	ruling	2026-11-25	yes	Executed: DW-steward-134-2-1, DW-steward-136-11-1, DW-VOCAB-2026-09-14-8 resolved (Story 140.1 'Push half only'); exit-code declaration in docs/governance/guild-roster.json	steward DW resolutions l.7481/7525; docs/dreams/pyforge-steward.md l.8300-8367; doctor spec-63-1; marshal spec-122-1		archive	Executed; durable in Dream and DW
project/2026-11-25-operator-rulings-on-the-rows-held-open-by-a-named.md	ruling	2026-11-25	yes	7 cutover rows still open with their blocker (DW-steward-121-2/121-3/cutover-2026-11-10-4/-5/-7, DW-atlas-46-1-3/-8); DW-steward-136-4-1/136-5-1 and DW-atlas-46-1-7 resolved	atlas/steward epics; docs/dreams/pyforge-atlas.md + pyforge-steward.md ('Leave them blocked'); atlas spec-53-2		archive	Held by DW rows and Dreams
project/2026-11-26-landed-platform-ci-s-test-job-in-shards-and-the-f.md	landed	2026-11-26	yes	4331dcd78c and a622408d52 ancestors; 117-23/117-24 done	steward spec-117-23/117-24; steward Dream		archive	Receipt
project/2026-11-26-landed-the-preflight-and-ci-budget-pr-2405-merged.md	landed	2026-11-26	yes	10690439b9 ancestor; branch preflight-ci-speed-2026-11-26 gone from origin (ls-remote); DW-doctor-44-1 resolved	specs steward 117.14-117.18, doctor 66.1, herald 58.1, mason 48.1; docs/governance/preflight-budgets.toml; steward Dream	project/2026-11-26-landed-the-preflight-and-ci-budget-s-second-pass.md	archive	Receipt; the branch ask is closed
project/2026-11-26-landed-the-preflight-and-ci-budget-s-second-pass.md	landed	2026-11-26	yes	465c6ab4a3 ancestor	specs steward 117.19-117.22, herald 59.1, doctor 67.1; steward Dream		archive	Receipt
project/2026-11-27-landed-atlas-s-live-half-runs-as-two-shards-pr-24.md	landed	2026-11-27	yes	735010abbf ancestor; 117-28 done	steward spec-117-28; steward Dream	project/2026-11-27-landed-the-remaining-test-and-ci-levers-pr-2446-m.md (117.35 re-derives durations)	archive	Receipt
project/2026-11-27-landed-ci-environments-carry-the-headless-chromiu.md	landed	2026-11-27	yes	729cbcb20b and 296b7b0cbf ancestors; ruling 'Drop full Chromium' realized	steward spec-117-32; herald spec-62-1; steward Dream		archive	Receipt
project/2026-11-27-landed-herald-s-live-half-runs-as-four-shards-and.md	landed	2026-11-27	yes	f1a1baa064 ancestor	herald specs 63.1/64.1; steward spec-117-33		archive	Receipt
project/2026-11-27-landed-herald-s-test-builds-keep-the-docs-pages-t.md	landed	2026-11-27	yes	a3aacf4c72 ancestor	herald spec-61-1		archive	Receipt
project/2026-11-27-landed-marshal-s-suite-splits-by-the-durations-it.md	landed	2026-11-27	yes	c8d08f77e5 ancestor	steward spec-117-34	project/2026-11-27-landed-the-remaining-test-and-ci-levers-pr-2446-m.md	archive	Receipt; durations re-written by 117.35
project/2026-11-27-landed-platform-ci-s-services-read-healthy-within.md	landed	2026-11-27	yes	1df8345d16 ancestor	steward spec-117-31		archive	Receipt
project/2026-11-27-landed-the-chain-currency-sweep-scans-the-fleet-o.md	landed	2026-11-27	yes	5d53f6fdad ancestor	doctor spec-69-1		archive	Receipt
project/2026-11-27-landed-the-estate-s-python-and-pixi-are-declared.md	landed	2026-11-27	yes	e30f4cfa38 ancestor; pixi.toml [feature.interpreter]; pin-policy python row	steward specs 148.1-148.3, warden 34.1; feedback/traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md; docs/how-to/refresh-the-estate.md (bump-pixi-version)	project/2026-11-27-landed-the-platform-runs-one-pixi-one-python-and.md	fold-into:docs/how-to/refresh-the-estate.md (the 'to move Python / pixi' steps incl. warden PIXI_VERSION_RANGE by hand), then archive	Only the move procedure is reference-grade; no docs page states it
project/2026-11-27-landed-the-flag-scripts-read-each-story-spec-once.md	landed	2026-11-27	yes	29745b439d ancestor	doctor spec-70-1		archive	Receipt
project/2026-11-27-landed-the-gitops-branch-is-guarded-before-any-cl.md	landed	2026-11-27	partly	53ed0c42a3 ancestor; branch gitops-guard-2026-11-27 gone from origin; protected-refs-gitops-branches NOT live (gh api lists 4 rulesets); 118-3 backlog	steward spec-118-9; spec-118-3 (operator inputs, ruleset apply, attended up --yes)		archive	Open operator items are listed in spec-118-3
project/2026-11-27-landed-the-guild-image-s-secret-scans-pass-and-do.md	landed	2026-11-27	yes	17fa5148e3 ancestor	steward spec-118-10; doctor spec-71-1		archive	Receipt
project/2026-11-27-landed-the-lint-gate-covers-the-repository-s-own.md	landed	2026-11-27	yes	d8cfc954cf ancestor; AGENTS.md lint line names _bmad/scripts/	steward spec-93-2; AGENTS.md § Running and verifying		archive	Receipt
project/2026-11-27-landed-the-live-halves-ci-shards-and-cheaper-cove.md	landed	2026-11-27	yes	647c678e49 and bb40cff7d6 ancestors	steward specs 117.25-117.27; herald spec-60-1		archive	Receipt
project/2026-11-27-landed-the-platform-runs-one-pixi-one-python-and.md	landed	2026-11-27	yes	84c67e47de ancestor	steward specs 149.1-149.3; feedback/traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md		fold-into:docs/how-to/refresh-the-estate.md (the 'to move nodejs' steps), then archive	Only the move procedure is reference-grade
project/2026-11-27-landed-the-preflight-runs-doctor-s-cpu-speed-budg.md	landed	2026-11-27	yes	43e89b275a ancestor	steward spec-117-30; feedback/traps-met-running-doctor-s-speed-budget-test-alone-in-the-pr.md		archive	Receipt
project/2026-11-27-landed-the-remaining-test-and-ci-levers-pr-2446-m.md	landed	2026-11-27	yes	9e877bf7f5 ancestor; main has moved on to 117-41..117-44 (b6572a4655)	steward specs 117.35-117.40; docs/dreams/pyforge-steward.md l.8804-8838		archive	Receipt
project/2026-11-27-landed-the-remaining-test-ci-and-preflight-levers.md	landed	2026-11-27	yes	a4be14494f ancestor	marshal spec-127-1; doctor spec-68-1; steward spec-117-29		archive	Receipt
project/fleet-inbox-is-not-a-second-decompose-wave.md	ruling	2026-09-16	no	Disposition executed: steward 59-x dispatched/done, doctor 23-4 done; record file exists	steward research/fleet-inbox-disposition-2026-09-16.md		archive	Stale disposition with its own research record
project/mason-story-26-1-done-cfe-tests-stub-conda-smithy-maintainer.md	trap	2026-10-02	yes	mason 26-1 done; spec-26-1 review finding l.115 states the child-path lesson; CFE tests/_smithy_maintainer_stub.py	mason spec-26-1; CFE tests/conftest.py		fold-into:feedback/ (one test-fidelity entry merged with 2026-10-01-marshal-story-79-1)	Lasting test lesson; soft cite scribe spec-26-1:93 (it was restored once — read before moving)
project/operator-inbox-as-of-2026-09-19-the-asks-a-session-cannot-cl.md	open-item	2026-09-19	partly	DW-OPS-2026-09-19-1..3 done, -4/-5 resolved, DW-FU-23-6 done; DW-FU-19-1-3 open; items (5) drain concurrency and (6) GH_TOKEN close only by editing this record	DW rows; docs/dreams/pyforge-scribe.md item (11)		keep	Designed carrier for operator asks; cited by marshal .memlog.md:1422, scribe .memlog.md:98-99, docs/dreams/pyforge-scribe.md:271; proposed receiver of the folds; ask operator to close stale (5)/(6)
project/the-stuck-orchestrator-baseline-bug-bmad-loop-s-task-baselin.md	trap	2026-08-14	partly	'no Spec yet, no upstream report filed' is false: folded into docs/dreams/pyforge-marshal.md § 2026-09-16 (l.2465), spec authored, bmad-loop issue #701 filed; recovery path (attempt-preserve/*, failed/*.patch) restated there; transcript tip unique	docs/dreams/pyforge-marshal.md l.2465-2600; the archived copy of docs/dreams/bmad-loop-baseline-drift.md		archive	Stale status claims; durable in marshal Dream. Soft cite: herald spec-14-3:310 (truncated)
reference/bmad-loop-escalation-and-landing-traps.md	reference	2026-08-09	partly	Trap (2) superseded for worktree-isolation runs (troubleshoot how-to l.42, bmad-loop-resolve SKILL.md); traps 1,3,4,5 stand	docs/how-to/troubleshoot-bmad-agent-loops.md (partial)		keep	HARD CITE: docs-currency sources: of docs/how-to/troubleshoot-bmad-agent-loops.md (move = 'source does not exist'; edit = page stale); also marshal research ×3, spec-87-11
reference/bmad-loop-escalation-on-worktree-isolation-runs-restore-supp.md	reference	2026-10-09	yes	Same text in docs/how-to/troubleshoot-bmad-agent-loops.md:42 and bmad-loop-resolve SKILL.md; no citation anywhere	docs/how-to/troubleshoot-bmad-agent-loops.md:42; .claude/skills/bmad-loop-resolve/SKILL.md		archive	Fully duplicated by the how-to; uncited
reference/bmad-skill-customization-mechanics-verified-live-2026-09-10.md	reference	2026-09-10	yes	.claude/docs/bmad-skill-customization-mechanics.md exists (full detail); BMAD docs not re-fetched	.claude/docs/bmad-skill-customization-mechanics.md		keep	Decision-grade constraint for anyone editing installer-owned skills; cited by marshal spec-74-3 (l.18, l.111)
reference/fleet-landing-pass-liveness.md	reference	2026-08-23	yes	Live contract of SCRIBE-CAP-2/SCRIBE-CAP-3 (marshal 24.2/24.3 done)			keep	HARD CITE: CFE test_operator_liveness_instructions.py asserts the file and its index line; docs-currency sources: of 3 how-tos; runtime strings in scripts/fleet_picture.py:72 and marshal cli/status.py:492
reference/pyforge-scribe-story-7-1-cap-3-bmad-os-audit-file-refs-adapt.md	landed	2026-09-07	no	Cited bad paths gone: 0 hits in developer-guide.md, mcp-server-architecture.md, github-workflows.md; test-charter.md:257 mention is now deliberate history	scribe spec-7-1		archive	Story receipt filed as reference; findings fixed. Soft cite: scribe spec-7-1:44
```

## Citations of team-memory paths from outside .claude/memory/

```tsv
citing_file:line	cited_path	in_scope_record	status	gate
.claude/skills/conda-forge-expert/tests/meta/test_operator_liveness_instructions.py:23	.claude/memory/reference/fleet-landing-pass-liveness.md (built from MEMORY_ROOT; also asserts the index line)	reference/fleet-landing-pass-liveness.md	live, recommend keep	CFE tests/meta (hard)
AGENTS.md:95	.claude/memory/project/2026-09-29-operator-ruling-a-test-only-cfe-fix-that-was-alre.md	project/2026-09-29-operator-ruling-a-test-only-cfe-fix-that-was-alre.md	live, recommend keep	governance-currency + scribe test_instruction_surface_parity
_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/.memlog.md:945	.claude/memory/project/2026-10-21-operator-ruling-atlas-story-37-2-spec-pyforge-atl.md	project/2026-10-21-operator-ruling-atlas-story-37-2-spec-pyforge-atl.md	live, recommend archive	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-tracked-deferred-work-entries-get-periodically-r/tickets/story-churn-based-cost-filtering-skips-entries-whose-c-plan.md:221	slug only: the-stuck-orchestrator-baseline-bug	project/the-stuck-orchestrator-baseline-bug-bmad-loop-s-task-baselin.md	live, recommend archive	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-names-the-ci-surfaces-that-drifted-stuck/tickets/story-the-fleet-picture-meta-test-names-every-probe-ma-plan.md:61	.claude/memory/project/2026-09-29-operator-ruling-a-test-only-cfe-fix-that-was-alre.md	project/2026-09-29-operator-ruling-a-test-only-cfe-fix-that-was-alre.md	live, recommend keep	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-a-deck-is-proven-to-look-right/tickets/story-image-slot-scan-plan.md:310	.claude/memory/project/the-stuck-orchestrator-	project/the-stuck-orchestrator-baseline-bug-bmad-loop-s-task-baselin.md	live, recommend archive	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-a-deck-is-proven-to-look-right/tickets/story-image-slot-scan-plan.md:310	.claude/memory/project/the-stuck-orchestrator-(…line-wrapped)	project/the-stuck-orchestrator-baseline-bug-bmad-loop-s-task-baselin.md	live, recommend archive	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md:445	.claude/memory/project/2026-10-13-session-close-main-6b9d33263f-2182-pending-landed.md		already archived (cite already points at a moved file)	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/preserved-work-refs-2026-10-04-drafts.md:571	.claude/memory/reference/bmad-loop-escalation-and-landing-traps.md	reference/bmad-loop-escalation-and-landing-traps.md	live, recommend keep	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/preserved-work-refs-2026-10-04-review.md:393	.claude/memory/reference/bmad-loop-escalation-and-landing-traps.md	reference/bmad-loop-escalation-and-landing-traps.md	live, recommend keep	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/preserved-work-refs-2026-10-04-review.md:9	.claude/memory/project/2026-10-04-operator-ruling-preserved-work-refs-adopt-the-arc.md	project/2026-10-04-operator-ruling-preserved-work-refs-adopt-the-arc.md	live, recommend archive	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/preserved-work-refs-2026-10-04.md:689	.claude/memory/reference/bmad-loop-escalation-and-landing-traps.md	reference/bmad-loop-escalation-and-landing-traps.md	live, recommend keep	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-s-own-mcp-server-starts-and-preflight-pr/tickets/story-the-marshal-mcp-server-starts-on-the-official-sd-plan.md:410	.claude/memory/project/story-103-1-build-auto-round-4-closed-round-3-probe-blockers.md		already dangling (file gone, no red today)	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-s-own-mcp-server-starts-and-preflight-pr/tickets/story-the-marshal-mcp-server-starts-on-the-official-sd-plan.md:496	.claude/memory/project/story-103-1-build-auto-round-4-closed-round-3-probe-blockers.md		already dangling (file gone, no red today)	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-s-own-mcp-server-starts-and-preflight-pr/tickets/story-the-marshal-mcp-server-starts-on-the-official-sd-plan.md:706	.claude/memory/project/story-103-1-build-auto-round-4-closed-round-3-probe-blockers.md		already dangling (file gone, no red today)	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-s-own-mcp-server-starts-and-preflight-pr/tickets/story-the-marshal-mcp-server-starts-on-the-official-sd-plan.md:707	.claude/memory/project/story-103-1-build-auto-fix-pass-2026-10-25-mcp-stdio-probe-n.md		already dangling (file gone, no red today)	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-liveness-is-one-command/tickets/story-the-operator-answer-is-one-documented-command-plan.md:51	.claude/memory/reference/fleet-landing-pass-liveness.md	reference/fleet-landing-pass-liveness.md	live, recommend keep	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-liveness-is-one-command/tickets/story-an-unsupervised-row-has-a-cheap-documented-doubl-plan.md:18	.claude/memory/reference/fleet-landing-pass-liveness.md	reference/fleet-landing-pass-liveness.md	live, recommend keep	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-liveness-is-one-command/tickets/story-an-unsupervised-row-has-a-cheap-documented-doubl-plan.md:37	.claude/memory/reference/fleet-landing-pass-liveness.md	reference/fleet-landing-pass-liveness.md	live, recommend keep	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-the-review-bot-remembers-the-correction-you-gave/tickets/story-a-bmad-loop-dev-pass-automatically-receives-rele-plan.md:94	.claude/memory/project/2026-10-08-marshal-story-47-2-cap-2-implemented-in-dispatch.md		already archived (cite already points at a moved file)	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-every-capability-ships-behind-a-flag-the-fixture/tickets/story-bmad-spec-bmad-build-and-bmad-tea-carry-the-flag-plan.md:111	.claude/memory/reference/bmad-skill-customization-mechanics-verified-live-2026-09-10.md	reference/bmad-skill-customization-mechanics-verified-live-2026-09-10.md	live, recommend keep	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-every-capability-ships-behind-a-flag-the-fixture/tickets/story-bmad-spec-bmad-build-and-bmad-tea-carry-the-flag-plan.md:18	.claude/memory/reference/bmad-skill-customization-mechanics-verified-live-2026-09-10.md	reference/bmad-skill-customization-mechanics-verified-live-2026-09-10.md	live, recommend keep	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-every-harness-s-model-list-refreshes-from-its-ow/tickets/story-an-operator-run-refresh-reads-every-harness-s-li-plan.md:110	.claude/memory/project/story-84-1-bmad-build-auto-closed-landing-review-gaps-for-ma.md		already dangling (file gone, no red today)	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-preserved-work-is-a-protected-tag-and-no-cleanup/tickets/story-the-build-skills-and-recovery-recipes-preserve-b-plan.md:29	.claude/memory/reference/bmad-loop-escalation-and-landing-traps.md	reference/bmad-loop-escalation-and-landing-traps.md	live, recommend keep	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md:740	.claude/memory/project/2026-10-21-operator-ruling-atlas-story-37-2-spec-pyforge-atl.md	project/2026-10-21-operator-ruling-atlas-story-37-2-spec-pyforge-atl.md	live, recommend archive	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md:876	.claude/memory/project/2026-11-11-operator-consent-start-build-the-cutover-readines.md	project/2026-11-11-operator-consent-start-build-the-cutover-readines.md	live, recommend archive	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md:1422	.claude/memory/project/operator-inbox-as-of-2026-09-19-the-asks-a-session-cannot-cl.md	project/operator-inbox-as-of-2026-09-19-the-asks-a-session-cannot-cl.md	live, recommend keep	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md:92	.claude/memory/project/2026-11-11-operator-consent-start-build-the-cutover-readines.md	project/2026-11-11-operator-consent-start-build-the-cutover-readines.md	live, recommend archive	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-phase-4-5-of-the-deferral-burn-down-mason-s-open/tickets/story-mason-s-package-and-the-repo-tooling-it-owns-clo-plan.md:168	.claude/memory/project/story-27-1-bmad-build-auto-landing-review-pass-closed-21-def.md		already dangling (file gone, no red today)	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-a-failed-wrapped-tool-makes-mason-exit-1/tickets/story-a-failed-wrapped-tool-makes-mason-exit-1-plan.md:104	.claude/memory/project/2026-11-06-operator-rulings-on-wiring-the-seven-start-tools.md	project/2026-11-06-operator-rulings-on-wiring-the-seven-start-tools.md	live, recommend keep	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-a-failed-wrapped-tool-makes-mason-exit-1/tickets/story-a-failed-wrapped-tool-makes-mason-exit-1-plan.md:26	.claude/memory/project/2026-11-06-operator-rulings-on-wiring-the-seven-start-tools.md	project/2026-11-06-operator-rulings-on-wiring-the-seven-start-tools.md	live, recommend keep	story-spec frontmatter surface: (read by marshal/flag tooling; verify before moving)
_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-phase-4-5-of-the-deferral-burn-down-scribe-s-ope/tickets/story-recall-breaks-ties-by-recency-and-scribe-s-other-plan.md:105	.claude/memory/project/story-26-1-		already dangling (file gone, no red today)	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-phase-4-5-of-the-deferral-burn-down-scribe-s-ope/tickets/story-recall-breaks-ties-by-recency-and-scribe-s-other-plan.md:93	.claude/memory/project/mason-story-26-1-done-cfe-tests-stub-conda-smithy-maintainer.md	project/mason-story-26-1-done-cfe-tests-stub-conda-smithy-maintainer.md	live, recommend fold-into:feedback/	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-and-the-seed/tickets/story-a-test-holds-the-team-memory-index-plan.md:115	.claude/memory/project/2026-10-13-session-close-main-6b9d33263f-2182-pending-landed.md		already archived (cite already points at a moved file)	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-keeps-the-docs-with-three-utility-skills/tickets/story-three-docs-skills-are-scribe-wielded-plan.md:44	.claude/memory/reference/pyforge-scribe-story-7-1-cap-3-bmad-os-audit-file-refs-adapt.md	reference/pyforge-scribe-story-7-1-cap-3-bmad-os-audit-file-refs-adapt.md	live, recommend archive	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md:98	.claude/memory/project/operator-inbox-as-of-2026-09-19-the-asks-a-session-cannot-cl.md	project/operator-inbox-as-of-2026-09-19-the-asks-a-session-cannot-cl.md	live, recommend keep	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md:99	.claude/memory/project/operator-inbox-as-of-2026-09-19-	project/operator-inbox-as-of-2026-09-19-the-asks-a-session-cannot-cl.md	live, recommend keep	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/research/cutover-readiness-audit-2026-11-10.md:213	.claude/memory/project/2026-11-10-operator-rulings-on-the-cutover-after-a-nine-audi.md	project/2026-11-10-operator-rulings-on-the-cutover-after-a-nine-audi.md	live, recommend archive	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-phase-3-of-the-deferral-burn-down-steward-s-rule/tickets/story-the-github-only-marker-tests-can-fail-and-config-plan.md:70	.claude/memory/project/story-84-5-		already dangling (file gone, no red today)	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md:1119	.claude/memory/project/2026-10-17-kedro-viz-is-back-on-pages-2247-resumed-every-ci.md	project/2026-10-17-kedro-viz-is-back-on-pages-2247-resumed-every-ci.md	live, recommend archive	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md:433	.claude/memory/project/story-84-5-pyforge-steward-github-only-marker-tests-now-carr.md		already dangling (file gone, no red today)	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md:531	.claude/memory/project/2026-10-21-operator-ruling-atlas-story-37-2-spec-pyforge-atl.md	project/2026-10-21-operator-ruling-atlas-story-37-2-spec-pyforge-atl.md	live, recommend archive	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/deferred-work-ledger.md:998	.claude/memory/project/story-9-3-follow-up-bmad-build-auto-dispatch-worktree-implem.md		already archived (cite already points at a moved file)	none (prose; ungated)
_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-the-leak-guard-keeps-the-fleet-target-private-no/tickets/story-the-leak-guard-forbids-the-listed-terms-everywhe-plan.md:135	.claude/memory/project/old-note.md		already dangling (file gone, no red today)	none (prose; ungated)
the archived copy of docs/dreams/bmad-loop-liveness-footgun.md:117	.claude/memory/reference/fleet-landing-pass-liveness.md	reference/fleet-landing-pass-liveness.md	live, recommend keep	none (prose; ungated)
docs/dreams/pyforge-marshal.md:2833	.claude/memory/reference/fleet-landing-pass-li	reference/fleet-landing-pass-liveness.md	live, recommend keep	none (prose; ungated)
docs/dreams/pyforge-marshal.md:2833	.claude/memory/reference/fleet-landing-pass-li(…line-wrapped)	reference/fleet-landing-pass-liveness.md	live, recommend keep	none (prose; ungated)
docs/dreams/pyforge-marshal.md:4745	.claude/memory/reference/fleet-landing-pass-liveness.md	reference/fleet-landing-pass-liveness.md	live, recommend keep	none (prose; ungated)
docs/dreams/pyforge-mason.md:193	slug only: 2026-09-26-operator-direction-not-started-mason-should-have	project/2026-09-26-operator-direction-not-started-mason-should-have.md	live, recommend archive	none (prose; ungated)
docs/dreams/pyforge-scribe.md:271	.claude/memory/project/operator-inbox-	project/operator-inbox-as-of-2026-09-19-the-asks-a-session-cannot-cl.md	live, recommend keep	none (prose; ungated)
docs/dreams/pyforge-scribe.md:271	.claude/memory/project/operator-inbox-(…line-wrapped)	project/operator-inbox-as-of-2026-09-19-the-asks-a-session-cannot-cl.md	live, recommend keep	none (prose; ungated)
docs/how-to/detect-concurrent-agent-activity.md:6	.claude/memory/reference/fleet-landing-pass-liveness.md	reference/fleet-landing-pass-liveness.md	live, recommend keep	doctor docs-currency sources:
docs/how-to/monitor-the-fleet.md:42	.claude/memory/reference/fleet-landing-pass-liveness.md	reference/fleet-landing-pass-liveness.md	live, recommend keep	doctor docs-currency sources:
docs/how-to/monitor-the-fleet.md:8	.claude/memory/reference/fleet-landing-pass-liveness.md	reference/fleet-landing-pass-liveness.md	live, recommend keep	doctor docs-currency sources:
docs/how-to/troubleshoot-bmad-agent-loops.md:11	.claude/memory/reference/bmad-loop-escalation-and-landing-traps.md	reference/bmad-loop-escalation-and-landing-traps.md	live, recommend keep	doctor docs-currency sources:
docs/how-to/troubleshoot-bmad-agent-loops.md:12	.claude/memory/reference/fleet-landing-pass-liveness.md	reference/fleet-landing-pass-liveness.md	live, recommend keep	doctor docs-currency sources:
docs/how-to/troubleshoot-bmad-agent-loops.md:42	.claude/memory/reference/bmad-loop-escalation-and-landing-traps.md	reference/bmad-loop-escalation-and-landing-traps.md	live, recommend keep	doctor docs-currency sources:
scripts/fleet_picture.py:72	.claude/memory/reference/fleet-landing-pass-liveness.md	reference/fleet-landing-pass-liveness.md	live, recommend keep	runtime string + CFE test_operator_liveness_instructions
src/platform/tests/test_warden_fleet_inventory.py:1309	.claude/memory/project/old-note.md		test fixture string, no real file	none (prose; ungated)
src/platform/tests/test_warden_fleet_inventory.py:1357	.claude/memory/project/warden-note.md		test fixture string, no real file	none (prose; ungated)
src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/status.py:492	.claude/memory/reference/fleet-landing-pass-liveness.md	reference/fleet-landing-pass-liveness.md	live, recommend keep	runtime string + CFE test_operator_liveness_instructions
src/shared/packages/pyforge-scribe/tests/unit/test_cli.py:682	.claude/memory/project/kuzu-drop.md		test fixture string, no real file	none (prose; ungated)
src/shared/packages/pyforge-scribe/tests/unit/test_supersession.py:80	.claude/memory/project/plan-x.md		test fixture string, no real file	none (prose; ungated)
src/shared/packages/pyforge-scribe/tests/unit/test_supersession.py:85	.claude/memory/project/plan-y.md		test fixture string, no real file	none (prose; ungated)
tests/scripts/test_flag_gate_check.py:662	.claude/memory/project/a.md		test fixture string, no real file	none (prose; ungated)
```

## Feedback: what Story 37.1 did with each item

Each item's disposition: a new record (its slug), seen again in a kept record, held by a check or a doc, kept in place, or dropped (an episode, or false on main).

```tsv
id	source_file	disposition
lockstr#1	a-cached-local-pixi-false-greens-a-lock-whose-path-dependenc.md	kept-in-place
pwpath#1	a-ci-job-that-sets-playwright-browsers-path-overrides-the-pl.md	kept-in-place
paused#1	a-ci-lane-paused-while-a-pr-touches-its-paths-runs-again-onl.md	kept-in-place
helpenv#1	a-generated-page-that-captures-a-cli-s-help-is-not-determini.md	kept-in-place
memlogcur#1	the record on a memlog append or a new research file	new:word-bookkeeping-memlog-lines-as-surface-reconcile
memlogcur#2	the record on a memlog append or a new research file	held:scripts/ad_citation_check.py
mutckpt#1	a-mutation-check-run-in-a-dispatch-worktree-is-not-private-t.md	kept-in-place
mutckpt#2	a-mutation-check-run-in-a-dispatch-worktree-is-not-private-t.md	kept-in-place
flag3#1	a-new-feature-flag-in-src-platform-config-flags-json-must-jo.md	kept-in-place
flag3#2	a-new-feature-flag-in-src-platform-config-flags-json-must-jo.md	kept-in-place
fullchain#1	a-pr-from-a-parallel-agent-that-adds-a-station-capability-mu.md	kept-in-place
fullchain#2	a-pr-from-a-parallel-agent-that-adds-a-station-capability-mu.md	kept-in-place
nextgov#1	a-scoped-spec-surface-stamp-on-one-governor-of-a-shared-path.md	kept-in-place
fullpath#1	a-scoped-spec-surface-stamp-scripts-spec-surface-check-py-wr.md	kept-in-place
memlogupd#1	a-union-merge-of-a-memlog-keeps-both-sides-frontmatter-updat.md	kept-in-place
decomp#1	a-what-still-needs-decomposing-sweep-cannot-trust-the-planni.md	kept-in-place
decomp#2	a-what-still-needs-decomposing-sweep-cannot-trust-the-planni.md	kept-in-place
nkpup#1	attended-nkp-bring-up-on-rootless-docker-kind-steward-story.md	held:docs/how-to/host-nebari.md
nkpup#2	attended-nkp-bring-up-on-rootless-docker-kind-steward-story.md	held:docs/how-to/host-nebari.md
nkpup#3	attended-nkp-bring-up-on-rootless-docker-kind-steward-story.md	held:docs/how-to/host-nebari.md
nkpup#4	attended-nkp-bring-up-on-rootless-docker-kind-steward-story.md	held:src/shared/packages/pyforge-steward/src/pyforge/steward/deploy_nic.py
nkpup#5	attended-nkp-bring-up-on-rootless-docker-kind-steward-story.md	held:docs/how-to/host-nebari.md
nkppack#1	attended-nkp-pack-install-on-rootless-docker-kind-steward-st.md	held:docs/how-to/host-nebari.md
nkppack#2	attended-nkp-pack-install-on-rootless-docker-kind-steward-st.md	new:poll-for-an-argo-application-before-kubectl-wait
nkppack#3	attended-nkp-pack-install-on-rootless-docker-kind-steward-st.md	held:docs/how-to/host-nebari.md
nkppack#4	attended-nkp-pack-install-on-rootless-docker-kind-steward-st.md	held:docs/how-to/host-nebari.md
nkppack#5	attended-nkp-pack-install-on-rootless-docker-kind-steward-st.md	held:docs/how-to/host-nebari.md
nkppack#6	attended-nkp-pack-install-on-rootless-docker-kind-steward-st.md	held:docs/how-to/host-nebari.md
nkppack#7	attended-nkp-pack-install-on-rootless-docker-kind-steward-st.md	held:docs/how-to/host-nebari.md
nkppack#8	attended-nkp-pack-install-on-rootless-docker-kind-steward-st.md	held:docs/how-to/host-nebari.md
nkppack#9	attended-nkp-pack-install-on-rootless-docker-kind-steward-st.md	held:docs/how-to/host-nebari.md
nkppack#10	attended-nkp-pack-install-on-rootless-docker-kind-steward-st.md	new:never-run-pixi-manifest-path-of-the-primary-from-a-worktree
replicate#1	before-pushing-a-non-recipe-branch-replicate-every-ci-lane-t.md	kept-in-place
cferetro#1	bmad-runs-cfe-retro.md	kept-in-place
epicnum#1	check-origin-main-s-highest-epic-number-on-the-owning-statio.md	kept-in-place
epicnum#2	check-origin-main-s-highest-epic-number-on-the-owning-statio.md	kept-in-place
covenv#1	coverage-gates-run-per-station-in-that-station-s-own-pixi-en.md	kept-in-place
land1007#1	dispatch-landing-traps-learned-2026-10-07-nine-landings-in-o.md	held:.claude/skills/pyforge-marshal/0.1.2/pyforge-marshal/SKILL.md
land1007#2	dispatch-landing-traps-learned-2026-10-07-nine-landings-in-o.md	new:land-one-story-pr-at-a-time
land1007#3	dispatch-landing-traps-learned-2026-10-07-nine-landings-in-o.md	new:recover-a-refused-landing-branch
land1007#4	dispatch-landing-traps-learned-2026-10-07-nine-landings-in-o.md	new:a-pyproject-edit-needs-a-station-retro;seen-again:merge-a-story-pr-with-the-marshal-subject-gh-pr-merge-merge
land1007#5	dispatch-landing-traps-learned-2026-10-07-nine-landings-in-o.md	new:keep-chain-keys-out-of-the-feed-until-the-chain-merges
land1007#6	dispatch-landing-traps-learned-2026-10-07-nine-landings-in-o.md	held:tests/packaging/test_dependency_completeness.py
land1007#7	dispatch-landing-traps-learned-2026-10-07-nine-landings-in-o.md	dropped:episode
land1011#1	landing-traps-learned-2026-10-11-12-1-land-through-one-seria.md	new:land-one-story-pr-at-a-time
land1011#2	landing-traps-learned-2026-10-11-12-1-land-through-one-seria.md	new:hand-build-a-fix-when-mrs-disp-034-deadlocks
land1011#3	landing-traps-learned-2026-10-11-12-1-land-through-one-seria.md	new:reproduce-ci-only-failures-in-a-fresh-clone
land1011#4	landing-traps-learned-2026-10-11-12-1-land-through-one-seria.md	new:a-ratchet-test-asserts-subset-not-equality
land1011#5	landing-traps-learned-2026-10-11-12-1-land-through-one-seria.md	held:src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/seed.py
copierflake#1	marshal-s-copier-update-test-can-flake-once-in-a-long-while.md	kept-in-place
mergesubj#1	merge-a-story-pr-with-the-marshal-subject-gh-pr-merge-merge.md	kept-in-place
capmint#1	minting-a-cap-on-a-station-whose-prd-or-architecture-spine-i.md	new:word-bookkeeping-memlog-lines-as-surface-reconcile
treefilter#1	never-fetch-history-in-a-pages-or-docs-site-workflow-with-gi.md	held:src/shared/packages/pyforge-steward/tests/meta/test_pages_workflow.py
hooksinstall#1	never-run-a-realize-step-that-installs-git-hooks-pre-commit.md	held:src/shared/packages/pyforge-steward/src/pyforge/steward/estate_realize.py
langflow#1	no-pixi-env-carries-both-langflow-and-pytest-django-platform.md	kept-in-place
langflow#2	no-pixi-env-carries-both-langflow-and-pytest-django-platform.md	kept-in-place
preexist#1	pre-existing-findings-fix-now-is-the-default.md	kept-in-place
skf#1	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	kept-in-place
skf#2	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	kept-in-place
skf#3	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	kept-in-place
skf#4	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	kept-in-place
skf#5	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	kept-in-place
skf#6	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	kept-in-place
skf#7	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	kept-in-place
skf#8	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	kept-in-place
skf#9	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	kept-in-place
skf#10	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	kept-in-place
skf#11	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	kept-in-place
skf#12	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	kept-in-place
skf#13	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	kept-in-place
skf#14	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	kept-in-place
skf#15	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	kept-in-place
skf#16	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	kept-in-place
skf#17	running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md	kept-in-place
gitadd#1	spec-surface-check-py-s-write-baseline-reads-git-ls-files-so.md	kept-in-place
lanecontext#1	the-local-pr-preflight-marshal-lane-pyforge-marshal-test-can.md	kept-in-place
lanecontext#2	the-local-pr-preflight-marshal-lane-pyforge-marshal-test-can.md	kept-in-place
hookdelete#1	the-session-hook-refuses-git-push-origin-delete-branch-for-a.md	kept-in-place
frtrace#1	trace-never-count-a-prd-requirement-arrow-fr-n-cap-m-is-deri.md	held:src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/one_chain.py
bmadupg#1	upgrade-bmad-core-and-the-skf-custom-module-only-through-pix.md	kept-in-place
unionall#1	when-resolving-a-merge-conflict-as-a-union-keep-theirs-then.md	kept-in-place
pinnedpixi#1	write-pixi-lock-only-with-the-pixi-version-the-workspace-pin.md	kept-in-place
pinnedpixi#2	write-pixi-lock-only-with-the-pixi-version-the-workspace-pin.md	kept-in-place
aos#1	traps-met-adding-one-option-spelling-across-six-station-clis.md	held:tests/scripts/test_json_output_spellings.py
aos#2	traps-met-adding-one-option-spelling-across-six-station-clis.md	dropped:episode
aos#3	traps-met-adding-one-option-spelling-across-six-station-clis.md	held:src/shared/packages/pyforge-core/tests/meta/test_public_contract.py
aos#4	traps-met-adding-one-option-spelling-across-six-station-clis.md	new:never-importorskip-a-station-module-in-repo-scripts-tests
aos#5	traps-met-adding-one-option-spelling-across-six-station-clis.md	new:spec-md-renders-need-operator-approval-in-session
bench#1	traps-met-benchmarking-the-preflight-s-core-planning-and-ref.md	new:judge-preflight-load-by-summed-cpu-seconds
bench#2	traps-met-benchmarking-the-preflight-s-core-planning-and-ref.md	new:benchmark-by-alternating-runs-and-reading-cpu-time
bench#3	traps-met-benchmarking-the-preflight-s-core-planning-and-ref.md	new:benchmark-by-alternating-runs-and-reading-cpu-time
bench#4	traps-met-benchmarking-the-preflight-s-core-planning-and-ref.md	seen-again:the-session-hook-refuses-git-push-origin-delete-branch-for-a
bench#5	traps-met-benchmarking-the-preflight-s-core-planning-and-ref.md	new:write-durations-files-from-runner-times
bench#6	traps-met-benchmarking-the-preflight-s-core-planning-and-ref.md	new:write-durations-files-from-runner-times
bench#7	traps-met-benchmarking-the-preflight-s-core-planning-and-ref.md	new:read-shard-times-over-several-runs
bench#8	traps-met-benchmarking-the-preflight-s-core-planning-and-ref.md	new:a-durations-only-pr-runs-none-of-its-jobs
bmadlint#1	traps-met-bringing-bmad-scripts-under-the-lint-gate-2026-11.md	held:scripts/lint_types.py
bmadlint#2	traps-met-bringing-bmad-scripts-under-the-lint-gate-2026-11.md	new:lint-one-file-the-way-lint-types-does
bmadlint#3	traps-met-bringing-bmad-scripts-under-the-lint-gate-2026-11.md	new:prove-a-rewrite-against-origin-main-in-place
bmadlint#4	traps-met-bringing-bmad-scripts-under-the-lint-gate-2026-11.md	new:regenerate-the-tea-matrix-after-each-story-edit
bmadlint#5	traps-met-bringing-bmad-scripts-under-the-lint-gate-2026-11.md	new:regenerate-github-workflows-doc-only-for-trigger-changes
bmadlint#6	traps-met-bringing-bmad-scripts-under-the-lint-gate-2026-11.md	new:estate-reconcile-stamps-doctor-then-stamp-each-next-governor
bmadlint#7	traps-met-bringing-bmad-scripts-under-the-lint-gate-2026-11.md	new:background-long-runs-with-run-in-background
levers2#1	traps-met-building-the-remaining-test-and-ci-levers-in-one-c.md	new:write-durations-files-from-runner-times
levers2#2	traps-met-building-the-remaining-test-and-ci-levers-in-one-c.md	new:simulate-a-split-offline-before-pushing-durations
levers2#3	traps-met-building-the-remaining-test-and-ci-levers-in-one-c.md	held:src/shared/packages/pyforge-steward/tests/unit/test_preflight_ci.py
levers2#4	traps-met-building-the-remaining-test-and-ci-levers-in-one-c.md	new:add-pytest-split-to-a-newly-sharded-feature
levers2#5	traps-met-building-the-remaining-test-and-ci-levers-in-one-c.md	held:pytest's own 'Marks cannot be applied to fixtures' error
levers2#6	traps-met-building-the-remaining-test-and-ci-levers-in-one-c.md	new:run-a-script-in-process-in-call-heavy-tests
levers2#7	traps-met-building-the-remaining-test-and-ci-levers-in-one-c.md	new:cache-pure-parses-by-text-and-hand-out-copies
levers2#8	traps-met-building-the-remaining-test-and-ci-levers-in-one-c.md	held:.github/workflows (df --output=avail check implemented)
levers2#9	traps-met-building-the-remaining-test-and-ci-levers-in-one-c.md	new:mark-opt-in-ci-jobs-dispatch-pause-only
levers2#10	traps-met-building-the-remaining-test-and-ci-levers-in-one-c.md	new:measure-a-jobs-anatomy-on-the-runner-first
levers1#1	traps-met-building-the-remaining-test-ci-and-preflight-lever.md	new:profile-before-sharding-or-tuning;new:prove-a-rewrite-against-origin-main-in-place
levers1#2	traps-met-building-the-remaining-test-ci-and-preflight-lever.md	new:measure-a-detectors-gain-inside-detectors-ci
levers1#3	traps-met-building-the-remaining-test-ci-and-preflight-lever.md	new:re-verify-every-page-that-lists-a-changed-source
levers1#4	traps-met-building-the-remaining-test-ci-and-preflight-lever.md	dropped:fact
levers1#5	traps-met-building-the-remaining-test-ci-and-preflight-lever.md	new:copy-tier-3-feeds-between-worktree-and-primary-by-exact-key
levers1#6	traps-met-building-the-remaining-test-ci-and-preflight-lever.md	held:docs/how-to/run-and-read-pr-preflight.md
levers1#7	traps-met-building-the-remaining-test-ci-and-preflight-lever.md	dropped:fact
cleanup#1	traps-met-cleaning-up-landed-worktrees-and-branches-2026-11.md	new:copy-tier-3-feeds-between-worktree-and-primary-by-exact-key
cleanup#2	traps-met-cleaning-up-landed-worktrees-and-branches-2026-11.md	new:copy-tier-3-feeds-between-worktree-and-primary-by-exact-key
cleanup#3	traps-met-cleaning-up-landed-worktrees-and-branches-2026-11.md	new:never-rm-a-path-built-from-shell-variables
cleanup#4	traps-met-cleaning-up-landed-worktrees-and-branches-2026-11.md	new:prove-a-rebased-backup-landed-with-git-cherry
cleanup#5	traps-met-cleaning-up-landed-worktrees-and-branches-2026-11.md	seen-again:the-session-hook-refuses-git-push-origin-delete-branch-for-a
defects11#1	traps-met-closing-eleven-defect-stories-across-eight-station.md	new:spec-md-renders-need-operator-approval-in-session
defects11#2	traps-met-closing-eleven-defect-stories-across-eight-station.md	new:word-bookkeeping-memlog-lines-as-surface-reconcile
defects11#3	traps-met-closing-eleven-defect-stories-across-eight-station.md	seen-again:coverage-gates-run-per-station-in-that-station-s-own-pixi-en
defects11#4	traps-met-closing-eleven-defect-stories-across-eight-station.md	held:src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py
defects11#5	traps-met-closing-eleven-defect-stories-across-eight-station.md	new:re-verify-every-page-that-lists-a-changed-source
defects11#6	traps-met-closing-eleven-defect-stories-across-eight-station.md	seen-again:a-scoped-spec-surface-stamp-scripts-spec-surface-check-py-wr
defects11#7	traps-met-closing-eleven-defect-stories-across-eight-station.md	new:give-each-coverage-run-its-own-coverage-file
blockers15#1	traps-met-closing-fifteen-named-blocker-rows-in-one-change-2.md	new:commit-in-a-worktree-with-git-dash-c
blockers15#2	traps-met-closing-fifteen-named-blocker-rows-in-one-change-2.md	new:agents-record-memlog-entries-as-their-own
blockers15#3	traps-met-closing-fifteen-named-blocker-rows-in-one-change-2.md	seen-again:the-local-pr-preflight-marshal-lane-pyforge-marshal-test-can
blockers15#4	traps-met-closing-fifteen-named-blocker-rows-in-one-change-2.md	held:src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py
blockers15#5	traps-met-closing-fifteen-named-blocker-rows-in-one-change-2.md	new:regenerate-the-tea-matrix-after-each-story-edit
blockers15#6	traps-met-closing-fifteen-named-blocker-rows-in-one-change-2.md	new:word-bookkeeping-memlog-lines-as-surface-reconcile
blockers15#7	traps-met-closing-fifteen-named-blocker-rows-in-one-change-2.md	new:re-verify-every-page-that-lists-a-changed-source
blockers15#8	traps-met-closing-fifteen-named-blocker-rows-in-one-change-2.md	new:commit-staged-renames-before-merging-main
blockers15#9	traps-met-closing-fifteen-named-blocker-rows-in-one-change-2.md	new:give-each-coverage-run-its-own-coverage-file
checkout#1	traps-met-cutting-ci-s-checkout-and-pixi-setup-and-a-herald.md	new:test-a-partial-clone-locally-before-proposing-one
checkout#2	traps-met-cutting-ci-s-checkout-and-pixi-setup-and-a-herald.md	new:measure-a-jobs-anatomy-on-the-runner-first
checkout#3	traps-met-cutting-ci-s-checkout-and-pixi-setup-and-a-herald.md	new:split-a-feature-instead-of-dropping-a-shared-package
checkout#4	traps-met-cutting-ci-s-checkout-and-pixi-setup-and-a-herald.md	new:a-dependency-removal-lock-only-removes-records
checkout#5	traps-met-cutting-ci-s-checkout-and-pixi-setup-and-a-herald.md	new:estate-reconcile-stamps-doctor-then-stamp-each-next-governor
checkout#6	traps-met-cutting-ci-s-checkout-and-pixi-setup-and-a-herald.md	new:a-lock-changing-pr-runs-ci-cold
checkout#7	traps-met-cutting-ci-s-checkout-and-pixi-setup-and-a-herald.md	new:build-atlas-wasm-before-its-smoke-test
checkout#8	traps-met-cutting-ci-s-checkout-and-pixi-setup-and-a-herald.md	new:never-rm-a-path-built-from-shell-variables
checkout#9	traps-met-cutting-ci-s-checkout-and-pixi-setup-and-a-herald.md	new:gh-run-commands-need-the-full-sha
checkout#10	traps-met-cutting-ci-s-checkout-and-pixi-setup-and-a-herald.md	new:make-byte-comparison-tests-report-the-difference
svcwait#1	traps-met-cutting-platform-ci-s-service-wait-2026-11-27-pr-2.md	new:measure-a-jobs-anatomy-on-the-runner-first
svcwait#2	traps-met-cutting-platform-ci-s-service-wait-2026-11-27-pr-2.md	new:use-docker-health-start-period-for-ci-services
svcwait#3	traps-met-cutting-platform-ci-s-service-wait-2026-11-27-pr-2.md	new:use-docker-health-start-period-for-ci-services
svcwait#4	traps-met-cutting-platform-ci-s-service-wait-2026-11-27-pr-2.md	new:measure-a-jobs-anatomy-on-the-runner-first
svcwait#5	traps-met-cutting-platform-ci-s-service-wait-2026-11-27-pr-2.md	dropped:fact
svcwait#6	traps-met-cutting-platform-ci-s-service-wait-2026-11-27-pr-2.md	new:check-spec-surface-before-writing-memlog-lines
pfci1#1	traps-met-cutting-the-preflight-and-ci-time-2026-11-26-branc.md	new:judge-preflight-load-by-summed-cpu-seconds
pfci1#2	traps-met-cutting-the-preflight-and-ci-time-2026-11-26-branc.md	held:src/shared/packages/pyforge-steward/tests/unit/test_preflight_docs_site_mutex.py
pfci1#3	traps-met-cutting-the-preflight-and-ci-time-2026-11-26-branc.md	new:profile-before-sharding-or-tuning
pfci1#4	traps-met-cutting-the-preflight-and-ci-time-2026-11-26-branc.md	held:docs/how-to/run-and-read-pr-preflight.md
pfci1#5	traps-met-cutting-the-preflight-and-ci-time-2026-11-26-branc.md	new:pre-run-slow-to-find-lanes-before-a-full-preflight
pfci1#6	traps-met-cutting-the-preflight-and-ci-time-2026-11-26-branc.md	held:tests/scripts/test_pyforge_ci_is_stdlib_only.py
pfci1#7	traps-met-cutting-the-preflight-and-ci-time-2026-11-26-branc.md	new:estate-reconcile-stamps-doctor-then-stamp-each-next-governor
pfci1#8	traps-met-cutting-the-preflight-and-ci-time-2026-11-26-branc.md	new:double-apostrophes-in-single-quoted-yaml-titles
pfci1#9	traps-met-cutting-the-preflight-and-ci-time-2026-11-26-branc.md	new:re-verify-every-page-that-lists-a-changed-source
pfci1#10	traps-met-cutting-the-preflight-and-ci-time-2026-11-26-branc.md	new:a-lock-changing-pr-runs-ci-cold
python1#1	traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md	new:register-a-spec-module-in-sys-modules-before-exec
python1#2	traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md	held:scripts/pin_policy_lib.py
python1#3	traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md	new:diff-the-lock-per-environment-after-every-solve;new:declare-each-runtime-once-in-every-env-that-locks-it
python1#4	traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md	new:move-pixi-with-bump-pixi-version-under-pixi-exec;seen-again:write-pixi-lock-only-with-the-pixi-version-the-workspace-pin
python1#5	traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md	new:move-pixi-with-bump-pixi-version-under-pixi-exec
python1#6	traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md	dropped:fact
python1#7	traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md	held:scripts/target_version_check.py
python1#8	traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md	new:re-verify-every-page-that-lists-a-changed-source
python1#9	traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md	new:pre-run-slow-to-find-lanes-before-a-full-preflight
python1#10	traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md	new:move-pixi-with-bump-pixi-version-under-pixi-exec
python1#11	traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md	new:copy-tier-3-feeds-between-worktree-and-primary-by-exact-key
python1#12	traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md	new:pass-outward-push-text-by-file-not-heredoc
exitdom#1	traps-met-extending-one-declaration-across-five-stations-in.md	new:re-verify-every-page-that-lists-a-changed-source
exitdom#2	traps-met-extending-one-declaration-across-five-stations-in.md	held:src/shared/packages/pyforge-steward/tests/meta/test_oracle_map.py
exitdom#3	traps-met-extending-one-declaration-across-five-stations-in.md	new:word-bookkeeping-memlog-lines-as-surface-reconcile
exitdom#4	traps-met-extending-one-declaration-across-five-stations-in.md	new:bind-station-exit-constants-with-a-meta-test
exitdom#5	traps-met-extending-one-declaration-across-five-stations-in.md	held:scripts/flag_gate_check.py
exitdom#6	traps-met-extending-one-declaration-across-five-stations-in.md	new:grep-tests-for-a-literal-before-renaming-it
exitdom#7	traps-met-extending-one-declaration-across-five-stations-in.md	seen-again:a-scoped-spec-surface-stamp-on-one-governor-of-a-shared-path
exitdom#8	traps-met-extending-one-declaration-across-five-stations-in.md	new:run-same-named-test-modules-in-separate-pytest-calls
gitops#1	traps-met-guarding-the-gitops-branch-before-any-cloud-run-20.md	new:security-fixes-get-their-own-independent-review
gitops#2	traps-met-guarding-the-gitops-branch-before-any-cloud-run-20.md	new:widen-a-secret-pattern-only-with-negative-tests
gitops#3	traps-met-guarding-the-gitops-branch-before-any-cloud-run-20.md	new:mask-pem-headers-before-literal-values-in-redaction
gitops#4	traps-met-guarding-the-gitops-branch-before-any-cloud-run-20.md	held:src/shared/packages/pyforge-steward/src/pyforge/steward/deploy_nic.py (scan_gitops_range)
gitops#5	traps-met-guarding-the-gitops-branch-before-any-cloud-run-20.md	new:word-bookkeeping-memlog-lines-as-surface-reconcile
gitops#6	traps-met-guarding-the-gitops-branch-before-any-cloud-run-20.md	seen-again:a-scoped-spec-surface-stamp-on-one-governor-of-a-shared-path
gitops#7	traps-met-guarding-the-gitops-branch-before-any-cloud-run-20.md	new:re-verify-every-page-that-lists-a-changed-source
gitops#8	traps-met-guarding-the-gitops-branch-before-any-cloud-run-20.md	held:src/shared/packages/pyforge-steward/tests/meta/test_machine_readiness_data.py
gitops#9	traps-met-guarding-the-gitops-branch-before-any-cloud-run-20.md	held:steward workspace clean refuses the flag pair itself
onepixi#1	traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md	new:pin-the-host-python-exactly-in-path-packages
onepixi#2	traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md	seen-again:write-pixi-lock-only-with-the-pixi-version-the-workspace-pin
onepixi#3	traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md	new:pin-the-host-python-exactly-in-path-packages
onepixi#4	traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md	new:declare-each-runtime-once-in-every-env-that-locks-it
onepixi#5	traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md	new:diff-the-lock-per-environment-after-every-solve
onepixi#6	traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md	new:declare-each-runtime-once-in-every-env-that-locks-it
onepixi#7	traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md	new:pixi-build-caches-live-in-pixi-bld
onepixi#8	traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md	dropped:fact
onepixi#9	traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md	new:declare-each-runtime-once-in-every-env-that-locks-it
onepixi#10	traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md	held:scripts/ad_citation_check.py
onepixi#11	traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md	new:estate-reconcile-stamps-doctor-then-stamp-each-next-governor
pfci2#1	traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md	held:src/shared/packages/pyforge-herald/tests/meta/test_site_builders_share_a_worker.py
pfci2#2	traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md	held:src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py
pfci2#3	traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md	new:benchmark-by-alternating-runs-and-reading-cpu-time
pfci2#4	traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md	new:judge-preflight-load-by-summed-cpu-seconds
pfci2#5	traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md	held:src/shared/packages/pyforge-steward/tests/unit/test_preflight_docs_site_mutex.py
pfci2#6	traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md	new:pass-pytest-split-options-only-with-more-than-one-shard
pfci2#7	traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md	held:src/shared/packages/pyforge-doctor/tests/meta/test_preflight_mirrors_scripts_suite.py
pfci2#8	traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md	new:prove-a-test-can-fail-before-trusting-it
pfci2#9	traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md	new:cache-pure-parses-by-text-and-hand-out-copies
pfci2#10	traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md	new:benchmark-by-alternating-runs-and-reading-cpu-time
pfci2#11	traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md	new:regenerate-preflight-budgets-keeping-red-lane-rows
pfci2#12	traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md	new:merge-only-after-the-operator-says-merge-it
docfix#1	traps-met-landing-a-documentation-fix-with-two-code-stories.md	new:word-bookkeeping-memlog-lines-as-surface-reconcile
docfix#2	traps-met-landing-a-documentation-fix-with-two-code-stories.md	new:regenerate-the-tea-matrix-after-each-story-edit
docfix#3	traps-met-landing-a-documentation-fix-with-two-code-stories.md	held:src/shared/packages/pyforge-steward/tests/meta/test_public_contract.py
docfix#4	traps-met-landing-a-documentation-fix-with-two-code-stories.md	held:scripts/ad_citation_check.py
docfix#5	traps-met-landing-a-documentation-fix-with-two-code-stories.md	new:re-verify-every-page-that-lists-a-changed-source
docfix#6	traps-met-landing-a-documentation-fix-with-two-code-stories.md	seen-again:a-new-feature-flag-in-src-platform-config-flags-json-must-jo
docfix#7	traps-met-landing-a-documentation-fix-with-two-code-stories.md	new:lint-one-file-the-way-lint-types-does
astro#1	traps-met-making-herald-s-test-builds-keep-the-docs-pages-th.md	new:profile-before-sharding-or-tuning
astro#2	traps-met-making-herald-s-test-builds-keep-the-docs-pages-th.md	new:custom-astro-loaders-digest-entries-and-delete-gone-ids
astro#3	traps-met-making-herald-s-test-builds-keep-the-docs-pages-th.md	new:key-astro-cachedir-by-build-input-config
astro#4	traps-met-making-herald-s-test-builds-keep-the-docs-pages-th.md	new:reuse-rendered-pages-only-when-render-reads-only-the-page
astro#5	traps-met-making-herald-s-test-builds-keep-the-docs-pages-th.md	new:write-herald-env-reads-as-literal-names
astro#6	traps-met-making-herald-s-test-builds-keep-the-docs-pages-th.md	new:benchmark-by-alternating-runs-and-reading-cpu-time
astro#7	traps-met-making-herald-s-test-builds-keep-the-docs-pages-th.md	new:keep-measurement-instrumentation-cheap-and-restorable
astro#8	traps-met-making-herald-s-test-builds-keep-the-docs-pages-th.md	new:create-tmpdir-before-pixi-run-in-a-fresh-worktree
astro#9	traps-met-making-herald-s-test-builds-keep-the-docs-pages-th.md	new:run-post-merge-steps-even-if-already-merged
sweep#1	traps-met-making-the-chain-currency-sweep-scan-the-fleet-onc.md	new:profile-before-sharding-or-tuning
sweep#2	traps-met-making-the-chain-currency-sweep-scan-the-fleet-onc.md	new:register-a-spec-module-in-sys-modules-before-exec;new:prove-a-rewrite-against-origin-main-in-place
sweep#3	traps-met-making-the-chain-currency-sweep-scan-the-fleet-onc.md	held:tests/scripts/test_fleet_scan_consumers.py
sweep#4	traps-met-making-the-chain-currency-sweep-scan-the-fleet-onc.md	held:src/shared/packages/pyforge-doctor/tests/meta/test_package_half_is_the_oracle.py
sweep#5	traps-met-making-the-chain-currency-sweep-scan-the-fleet-onc.md	held:src/shared/packages/pyforge-doctor/tests/unit/test_sources_registry.py
sweep#6	traps-met-making-the-chain-currency-sweep-scan-the-fleet-onc.md	held:scripts/lint_types.py
sweep#7	traps-met-making-the-chain-currency-sweep-scan-the-fleet-onc.md	new:pre-run-slow-to-find-lanes-before-a-full-preflight
sweep#8	traps-met-making-the-chain-currency-sweep-scan-the-fleet-onc.md	new:a-missing-batch-key-reads-could-not-run
sweep#9	traps-met-making-the-chain-currency-sweep-scan-the-fleet-onc.md	new:run-the-scoped-stamp-through-pixi-and-read-its-diff
sweep#10	traps-met-making-the-chain-currency-sweep-scan-the-fleet-onc.md	new:regenerate-the-tea-matrix-after-each-story-edit
guildimg#1	traps-met-making-the-guild-image-s-secret-scans-pass-and-run.md	new:dispatch-guild-container-before-merging-image-changes
guildimg#2	traps-met-making-the-guild-image-s-secret-scans-pass-and-run.md	new:widen-a-secret-pattern-only-with-negative-tests
guildimg#3	traps-met-making-the-guild-image-s-secret-scans-pass-and-run.md	new:build-secret-like-strings-at-run-time
guildimg#4	traps-met-making-the-guild-image-s-secret-scans-pass-and-run.md	new:build-secret-like-strings-at-run-time
guildimg#5	traps-met-making-the-guild-image-s-secret-scans-pass-and-run.md	new:deepen-history-in-dispatch-checkouts-for-merge-base
herald55#1	traps-met-minting-one-herald-capability-with-a-docs-only-sto.md	new:pre-run-slow-to-find-lanes-before-a-full-preflight
herald55#2	traps-met-minting-one-herald-capability-with-a-docs-only-sto.md	new:commit-in-a-worktree-with-git-dash-c
herald55#3	traps-met-minting-one-herald-capability-with-a-docs-only-sto.md	new:start-a-fresh-worktrees-first-pixi-run-early
herald55#4	traps-met-minting-one-herald-capability-with-a-docs-only-sto.md	held:src/shared/packages/pyforge-herald/tests/meta/test_one_generator.py
heraldshard#1	traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md	new:measure-a-jobs-anatomy-on-the-runner-first
heraldshard#2	traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md	new:write-durations-files-from-runner-times
heraldshard#3	traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md	held:src/shared/packages/pyforge-herald/tests/meta/test_site_builders_share_a_worker.py
heraldshard#4	traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md	new:simulate-a-split-offline-before-pushing-durations
heraldshard#5	traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md	dropped:fact
heraldshard#6	traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md	new:move-a-renamed-tests-durations-key
heraldshard#7	traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md	seen-again:marshal-s-copier-update-test-can-flake-once-in-a-long-while
heraldshard#8	traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md	new:generate-cpu-load-with-subprocess-on-python-314
heraldshard#9	traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md	new:use-absolute-paths-and-subshells-for-cd
heraldshard#10	traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md	new:copy-tier-3-feeds-between-worktree-and-primary-by-exact-key
heraldshard#11	traps-met-rebalancing-herald-s-live-shards-and-fixing-its-pa.md	new:pre-run-slow-to-find-lanes-before-a-full-preflight
liveshard#1	traps-met-rebalancing-the-live-halves-ci-shards-and-cutting.md	new:write-durations-files-from-runner-times
liveshard#2	traps-met-rebalancing-the-live-halves-ci-shards-and-cutting.md	new:simulate-a-split-offline-before-pushing-durations
liveshard#3	traps-met-rebalancing-the-live-halves-ci-shards-and-cutting.md	new:simulate-a-split-offline-before-pushing-durations
liveshard#4	traps-met-rebalancing-the-live-halves-ci-shards-and-cutting.md	new:write-durations-files-from-runner-times
liveshard#5	traps-met-rebalancing-the-live-halves-ci-shards-and-cutting.md	new:read-shard-times-over-several-runs
liveshard#6	traps-met-rebalancing-the-live-halves-ci-shards-and-cutting.md	new:push-with-tmpdir-off-tmpfs
liveshard#7	traps-met-rebalancing-the-live-halves-ci-shards-and-cutting.md	new:re-verify-every-page-that-lists-a-changed-source
liveshard#8	traps-met-rebalancing-the-live-halves-ci-shards-and-cutting.md	new:measure-a-jobs-anatomy-on-the-runner-first
liveshard#9	traps-met-rebalancing-the-live-halves-ci-shards-and-cutting.md	held:tests/scripts/test_coverage_gates_ci_driver.py
liveshard#10	traps-met-rebalancing-the-live-halves-ci-shards-and-cutting.md	new:copy-tier-3-feeds-between-worktree-and-primary-by-exact-key
cliren#1	traps-met-renaming-and-then-removing-a-cli-spelling-2026-11.md	new:renaming-a-station-command-sweeps-readiness-and-docs
cliren#2	traps-met-renaming-and-then-removing-a-cli-spelling-2026-11.md	new:guard-a-missing-stderr-in-cli-output
cliren#3	traps-met-renaming-and-then-removing-a-cli-spelling-2026-11.md	new:keep-line-counts-when-rewording-cited-source
cliren#4	traps-met-renaming-and-then-removing-a-cli-spelling-2026-11.md	held:src/shared/packages/pyforge-mason/tests/meta/test_portal_last_diagnose.py
cliren#5	traps-met-renaming-and-then-removing-a-cli-spelling-2026-11.md	new:remove-a-packages-mypy-overrides-together
cliren#6	traps-met-renaming-and-then-removing-a-cli-spelling-2026-11.md	new:double-apostrophes-in-single-quoted-yaml-titles
cliren#7	traps-met-renaming-and-then-removing-a-cli-spelling-2026-11.md	held:scripts/ad_citation_check.py
plugin#1	traps-met-renaming-registration-names-across-four-packages-2.md	new:a-pyproject-edit-needs-a-station-retro
plugin#2	traps-met-renaming-registration-names-across-four-packages-2.md	new:grep-tests-for-a-literal-before-renaming-it
plugin#3	traps-met-renaming-registration-names-across-four-packages-2.md	new:grep-the-chain-for-every-renamed-literal
plugin#4	traps-met-renaming-registration-names-across-four-packages-2.md	new:copy-tier-3-feeds-between-worktree-and-primary-by-exact-key
plugin#5	traps-met-renaming-registration-names-across-four-packages-2.md	seen-again:a-scoped-spec-surface-stamp-on-one-governor-of-a-shared-path
speedbud#1	traps-met-running-doctor-s-speed-budget-test-alone-in-the-pr.md	new:profile-before-sharding-or-tuning
speedbud#2	traps-met-running-doctor-s-speed-budget-test-alone-in-the-pr.md	held:src/shared/packages/pyforge-steward/tests/unit/test_preflight_alone_tail.py
speedbud#3	traps-met-running-doctor-s-speed-budget-test-alone-in-the-pr.md	new:prove-a-test-can-fail-before-trusting-it
speedbud#4	traps-met-running-doctor-s-speed-budget-test-alone-in-the-pr.md	new:pre-run-slow-to-find-lanes-before-a-full-preflight
speedbud#5	traps-met-running-doctor-s-speed-budget-test-alone-in-the-pr.md	held:src/shared/packages/pyforge-steward/tests/unit/test_preflight_selection.py
speedbud#6	traps-met-running-doctor-s-speed-budget-test-alone-in-the-pr.md	seen-again:a-scoped-spec-surface-stamp-on-one-governor-of-a-shared-path
speedbud#7	traps-met-running-doctor-s-speed-budget-test-alone-in-the-pr.md	new:lint-one-file-the-way-lint-types-does
atlasshard#1	traps-met-sharding-atlas-s-live-half-2026-11-27-pr-2419-stew.md	new:pass-pytest-split-options-only-with-more-than-one-shard
atlasshard#2	traps-met-sharding-atlas-s-live-half-2026-11-27-pr-2419-stew.md	new:write-durations-path-with-an-equals-sign
atlasshard#3	traps-met-sharding-atlas-s-live-half-2026-11-27-pr-2419-stew.md	new:measure-a-jobs-anatomy-on-the-runner-first
atlasshard#4	traps-met-sharding-atlas-s-live-half-2026-11-27-pr-2419-stew.md	dropped:fact
atlasshard#5	traps-met-sharding-atlas-s-live-half-2026-11-27-pr-2419-stew.md	new:name-shard-artifacts-per-group
atlasshard#6	traps-met-sharding-atlas-s-live-half-2026-11-27-pr-2419-stew.md	held:docs/how-to/run-and-read-pr-preflight.md
platshard#1	traps-met-sharding-platform-ci-s-test-job-and-building-the-l.md	held:src/platform/tests/test_pixi_environment_first_use.py
platshard#2	traps-met-sharding-platform-ci-s-test-job-and-building-the-l.md	new:write-durations-path-with-an-equals-sign
platshard#3	traps-met-sharding-platform-ci-s-test-job-and-building-the-l.md	new:write-durations-files-from-runner-times
platshard#4	traps-met-sharding-platform-ci-s-test-job-and-building-the-l.md	held:docs/how-to/run-and-read-pr-preflight.md
platshard#5	traps-met-sharding-platform-ci-s-test-job-and-building-the-l.md	new:pre-run-slow-to-find-lanes-before-a-full-preflight
platshard#6	traps-met-sharding-platform-ci-s-test-job-and-building-the-l.md	new:benchmark-by-alternating-runs-and-reading-cpu-time
platshard#7	traps-met-sharding-platform-ci-s-test-job-and-building-the-l.md	new:copy-tier-3-feeds-between-worktree-and-primary-by-exact-key
platshard#8	traps-met-sharding-platform-ci-s-test-job-and-building-the-l.md	new:re-verify-every-page-that-lists-a-changed-source
platshard#9	traps-met-sharding-platform-ci-s-test-job-and-building-the-l.md	new:a-stacked-pr-needs-no-rebase
flagspeed#1	traps-met-speeding-the-flag-scripts-2026-11-27-pr-2440-docto.md	new:profile-before-sharding-or-tuning
flagspeed#2	traps-met-speeding-the-flag-scripts-2026-11-27-pr-2440-docto.md	new:compare-path-prefixes-directly-in-python-314-hot-loops
flagspeed#3	traps-met-speeding-the-flag-scripts-2026-11-27-pr-2440-docto.md	new:never-put-an-expensive-fallback-in-a-candidate-tuple
flagspeed#4	traps-met-speeding-the-flag-scripts-2026-11-27-pr-2440-docto.md	new:cache-pure-parses-by-text-and-hand-out-copies
flagspeed#5	traps-met-speeding-the-flag-scripts-2026-11-27-pr-2440-docto.md	new:prove-a-rewrite-against-origin-main-in-place
flagspeed#6	traps-met-speeding-the-flag-scripts-2026-11-27-pr-2440-docto.md	new:check-spec-surface-before-writing-memlog-lines
flagspeed#7	traps-met-speeding-the-flag-scripts-2026-11-27-pr-2440-docto.md	dropped:fact
fitting#1	traps-met-fitting-the-station-tests-under-the-account-s-job.md	new:pass-pytest-split-options-only-with-more-than-one-shard
fitting#2	traps-met-fitting-the-station-tests-under-the-account-s-job.md	new:the-account-runs-at-most-40-ci-jobs-at-once
fitting#3	traps-met-fitting-the-station-tests-under-the-account-s-job.md	new:keep-the-changes-job-free-of-step-conditions
fitting#4	traps-met-fitting-the-station-tests-under-the-account-s-job.md	new:preflight-reads-only-matrix-equality-step-conditions
fitting#5	traps-met-fitting-the-station-tests-under-the-account-s-job.md	new:re-verify-every-page-that-lists-a-changed-source;new:regenerate-github-workflows-doc-only-for-trigger-changes
fitting#6	traps-met-fitting-the-station-tests-under-the-account-s-job.md	new:install-test-environments-at-job-setup
fitting#7	traps-met-fitting-the-station-tests-under-the-account-s-job.md	new:build-run-only-ci-images-uncompressed
fitting#8	traps-met-fitting-the-station-tests-under-the-account-s-job.md	new:the-account-runs-at-most-40-ci-jobs-at-once
fitting#9	traps-met-fitting-the-station-tests-under-the-account-s-job.md	new:flip-the-story-to-done-before-asking-to-merge
fitting#10	traps-met-fitting-the-station-tests-under-the-account-s-job.md	new:read-the-checks-then-merge-auto-merge-is-off
fitting#11	traps-met-fitting-the-station-tests-under-the-account-s-job.md	new:judge-preflight-load-by-summed-cpu-seconds
```
