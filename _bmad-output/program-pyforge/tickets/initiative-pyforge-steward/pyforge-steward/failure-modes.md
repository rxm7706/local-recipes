# Failure modes — the three live BMAD core upgrades

Trap catalog from the three upgrades performed so far: 6.6.0→6.10.0
(bmad-loop-adoption W1, 2026-07-12) and 6.10.0→6.11.0 (2026-08-21, branch
`bmad-method-v6.11.0-update`) and 6.11.0→6.12.0 (2026-09-06, the first
steward-driven apply, branch `steward/bmad-core-upgrade-6.12.0`). Every row was hit live. STEWRD-CAP-1 must detect the
detectable ones; STEWRD-CAP-3/STEWRD-CAP-5 must catch the rest.

## Traps

| # | Trap | Hit in | What happened live | Owning CAP |
|---|---|---|---|---|
| 4 | New hard prerequisite appears (uv ≥ 6.11 for build/build-auto; Python ≥ 3.11) | 6.11 | Satisfied via pixi env (`uv 0.12.5`); anything invoking skills outside the env PATH halts | STEWRD-CAP-1 |
| 5 | Downstream pin fan-out: one tool's floor lives in MANY sites that don't auto-propagate | 6.11 | bmad-loop's floor lived in **4 code sites**: root `pixi.toml`, marshal `pyproject.toml`, marshal package `pixi.toml` (the one that actually feeds the conda build), `HARNESS_VERSION_RANGE_TEXT` in `harness_bmadloop.py` — plus the seed template manifest (8 pins) and its drift-test expected map, plus 10 test fixtures with version literals | STEWRD-CAP-4 |
| 6 | pixi does not re-solve when a path-dep's own metadata changes | 6.11 | After editing marshal's pyproject/pixi.toml pins, `pixi update -e pyforge-marshal` reported "already up-to-date" three times; fix was evicting the env blocks from `pixi.lock` and re-solving (`pyforge-container` too) | STEWRD-CAP-4 (report), operator applies |
| 7 | Loop-home hook relays go stale on a bmad-loop upgrade | 6.11 | All 8 homes warned `hooks.relay-stale`; `bmad-loop init` per home refreshed them; validate then 8/8 clean, zero warnings | STEWRD-CAP-5 |
| 8 | Old git-add shield lines linger in `.git/info/exclude` after a bmad-loop ≤0.9.1 → 0.10+ upgrade | 6.11 | 7 lines removed by hand — every one first verified redundant with `.gitignore` (they were interleaved with load-bearing comment history; a grep-delete would have been wrong) | STEWRD-CAP-5 |
| 10 | Per-module `--set` keys not declared in `module.yaml` are dropped on the next install | 6.11 (latent) | "The manifest writer's schema-strict partition" — undeclared keys land once in config.toml, then vanish on the next install | STEWRD-CAP-3 |
| 12 | `-y` does not skip the installer's **directory prompt**; with stdin closed (any non-TTY driver, incl. steward's `subprocess.run`) clack cancels and the installer exits **0 having written nothing** — a silent no-op apply | 6.12 | First steward `--apply` reported exit 0 / "installer produced no working-tree changes"; the truncated stdout hid the `Installation directory:` prompt. Fix: pass `--directory <repo>` (on 2026-09-06 via the `--installer` wrapper; **closed by STEWRD-CAP-6 / Story 14.6** — `apply_bmad_core_upgrade` now passes it natively with stdin closed and reports an exit-0 zero-diff run as `zero_diff` / `ok=False`) | STEWRD-CAP-2 (apply must refuse a zero-diff exit 0) / STEWRD-CAP-6 |
| 14 | A custom module's **`marketplace.json` skill list is now authoritative**: skill dirs it does not declare are not installed to the IDE, and the module's `config.yaml` is regenerated from `module.yaml` defaults (hand-set keys dropped; `prompt: false` keys render a literal `{project-root}/{value}`) | 6.12 | `skf-campaign` (shipped in `src/`, undeclared) dropped; `_bmad/skf/config.yaml` lost `ides` / `skills_output_folder: .claude/skills` / `snippet_skill_root_override` and gained `sidecar_path: "{project-root}/{value}"`; `_bmad/config.toml` grew a `[modules.skf]` block of defaults. Recovery: the module's OWN installer (`bmad-module-skill-forge update`) rebuilds a coherent tree with all 16 skills and preserves config.yaml verbatim — restore config.yaml first (done by hand on 2026-09-06; **closed by STEWRD-CAP-7 / Story 14.7** — `apply_bmad_core_upgrade` snapshots each catalog `config_paths` entry's bytes before the core installer, restores them verbatim after it, runs the module's own installer from the repo root (skipped on a non-zero or zero-diff core run), verifies `.claude/skills/<name>-*` against the catalog `packaged_source` as a finding, and reports the regenerated `[modules.<name>]` block of `_bmad/config.toml` as a diff, never edited; `custom_modules_ok` gates the duty on own-installer exit 0 + every config path restored. The live re-run of the 6.12 apply with this in place is still a pending operator action) | STEWRD-CAP-3 (extend "clobbered custom surfaces" beyond resolve_config.py) / STEWRD-CAP-7 |
| 15 | STEWRD-CAP-5 runs in the `pyforge-steward` env, which has **no `pyforge.doctor`** — the bmad-drift-integrity gate FAILs on import even when `bmad-drift-check` (local-recipes env) is all-ok; the uv-from-git spot-check hardcodes `uv tool install --dry-run` (no such flag in uv 0.12.10) and cites `@v0.11.0` while the matrix says `@v0.11.1` | 6.12 | prove-landed verdict FAIL for env reasons only; 8/8 relays refreshed, 7/8 homes clean (marshal home dirty from a pre-existing untracked `marshal-model-cost-catalog.json`, 2026-09-02) | STEWRD-CAP-5 |
| 16 | **In-repo customizations of installer-owned skill files are regenerated away.** Marshal Stories 28.8/29.1 and the sprint-plan N.M-key fix edited `.claude/skills/bmad-agent-dev/{step-01,step-04,spec-template,compile-epic-context}.md` and `.claude/skills/bmad-agent-po/{references/generate-tracking.md,scripts/sprint_plan.py,scripts/tests/test_sprint_plan.py}` in place; the installer rewrites every skill file it ships, and only two of the seven are even in a spec `surface:` | 6.12 | Detected only because the spec-surface gate flagged the two governed files; the other five were found by diffing HEAD~1 against the cached 6.11 package tree. Re-applied by 3-way merge (`git merge-file` ours=6.11-installed, base=6.11-upstream, theirs=6.12-upstream): 6 clean, step-01 needed a hand-resolved `done` routing (keep the STEWRD-CAP-11 `followup_review_recommended` gate, adopt 6.12's `followup_pass` only on the allowed follow-up). Pre-flight recipe: `git diff` the installed tree against the cached *installed* package (`~/.cache/rattler/cache/pkgs/bmad-method-<v>/…/src`) before applying. **CLOSED by Story 14.8 / STEWRD-CAP-8** (2026-09-06): `build_preflight_report` now runs a marker-free byte-diff scan of every installed manifest skill dir plus `_bmad/scripts/*.py` against `--installed-package-root` (or a best-effort `~/.cache/rattler/cache/pkgs` glob), report-only, appending a `LocalCustomizationFinding` + trap 16 per drifted file; `apply_bmad_core_upgrade` snapshots every flagged file before the core installer runs and, after, three-way-merges each (`git merge-file`) against its old-package (`--installed-package-root`) and new-package (`--package-root`) copies — clean lands the merge, a real conflict leaves the installer's bytes untouched and writes a `<path>.customization-conflict` sibling with the raw markers. Live re-run against this repo's own 6.12.0 install found 9 findings total: the 7 real customizations above, plus 2 `__pycache__/*.pyc` byte-diff noise entries — compiled artifacts, not genuine edits (harmless since the scan is report-only; the scan now skips any `__pycache__` path segment and `.pyc`/`.pyo` suffix so these no longer surface) | STEWRD-CAP-1 (detect: installed vs package diff) / STEWRD-CAP-3 (re-apply; no marker to key on today) — **now STEWRD-CAP-8** |

## On v7 (steward Story 165.1, 2026-12-12)

The table above is the 6.x history and stays as it was hit. `steward upgrade bmad-core` now moves the module set's
rows to pinned refs through the Skills CLI the locked `bmad-method` package carries; no 6.x installer runs, so
`upgrade.py` reports only three of these traps: 5 (pin fan-out, whose sites now include the module set's
BMAD-METHOD ref), 7 (loop-home relays) and 12, restated: an apply whose installs change nothing is a refusal
(`zero_diff`), never a green. Where v7 meets the others:

- 1: setup rebuilds `_bmad/scripts/`, and the apply holds each script `docs/governance/bmad-estate-scripts.toml`
  lists to its bytes, failing by name when one changes.
- 2, 10: the pre-flight judges each `_bmad/custom/<skill>.toml` by v7's own override rule against the target
  skill's `customize.toml`, and the apply stops when the override check reports a render that halts.
- 3: the pre-flight reads each rename and removal from the target's `retired.toml`; the apply removes a retired
  name through the CLI and lets `_bmad/custom/**` change only by a rename the pre-flight named.
- 9, 11, 16: v7 ships no shims, no manifest and no installer that regenerates a skill file; the lock check names a
  skill folder whose bytes differ from the lock's `computedHash` (STEWRD-CAP-191).
- 13, 14: Skill Forge is a row of the module set, installed at its ref as every other row is (Story 173.1); its
  settings are `[modules.skf]` in `_bmad/custom/config.toml`, which setup does not write.
- 4, 6, 8, 15: outside the duty, as before.

## The 2026-08-21 verification worked example (STEWRD-CAP-5's target)

1. `pixi run -e local-recipes bmad-method-version-drift-check` → ok/ok
2. `bmad-drift-check` integrity findings only pre-existing (uncovered rule added)
3. CFE skill meta-tests: `test_bmad_artifacts_in_sync` green
4. Marshal full suite after pin fan-out: 5152 passed; smoke `marshal --version` → `bmad-loop 0.11.0`
5. Per loop home: `bmad-loop init` (relay refresh) → `bmad-loop validate` → 8/8 clean, zero warnings; strict `limits.*` typing passed on every rendered policy
6. `environment.yaml` regenerated after the pixi.toml floor bumps (ungated sync check)

## Suite orbit (non-goal here, recorded for the boundary)

The bmad-suite conda recipes (SelfExplainML channel: bmad-loop, TEA, builder,
CIS, skill-forge, manticore) were bumped the same day through the CFE factory
flow — recipes → local green builds → `anaconda upload` → pixi floor bumps.
That flow already exists and is owned by the packaging factory, not steward.
The gap worth relaying: nothing ambient reported the suite lag (bmad-loop sat
two minors behind); see SPEC open question on extending doctor's drift.
