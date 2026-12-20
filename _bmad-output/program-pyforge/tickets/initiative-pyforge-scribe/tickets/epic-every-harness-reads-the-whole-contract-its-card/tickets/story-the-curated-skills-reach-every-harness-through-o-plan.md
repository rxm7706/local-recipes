---
title: '43.3: the curated skills reach every harness through one generator'
type: feature
ticket: 3
created: '2026-11-30'
status: done
story: 43-3-the-curated-skills-reach-every-harness-through-one-generator
spec: spec-pyforge-scribe
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a generator and the meta-test that judges its output; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - '.agents/skills/'
  - 'scripts/harness_projection.py'
  - 'src/shared/packages/pyforge-scribe/tests/meta/test_harness_projection.py'
  - '.gitignore'
  - 'src/shared/packages/pyforge-marshal/tests/meta/test_skill_projection_manifest_untracked.py'
  - '.claude/skills/pyforge-atlas/SKILL.md'
  - '.claude/skills/pyforge-doctor/SKILL.md'
  - '.claude/skills/pyforge-herald/SKILL.md'
  - '.claude/skills/pyforge-marshal/SKILL.md'
  - '.claude/skills/pyforge-mason/SKILL.md'
  - '.claude/skills/pyforge-scribe/SKILL.md'
  - '.claude/skills/pyforge-steward/SKILL.md'
  - '.claude/skills/pyforge-warden/SKILL.md'
  - '.github/workflows/pyforge-station-tests.yml'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py'
  - 'docs/reference/bmad-estate-llms-full.md'
  - 'docs/reference/skills-catalog.md'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_skf_domain_skills.py'
  - '_bmad-output/projects/pyforge-scribe/planning-artifacts/deferred-work-ledger.md'
  - '.claude/memory/project/'
  - '.claude/memory/hubs/project.md'
  - '_bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-43-3-the-curated-skills-reach-every-harness-through-one-generator.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/archive-v6/epics.md
  - docs/dreams/pyforge-scribe.md
  - AGENTS.md
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/skill_projection.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/adapters.py
  - src/shared/packages/pyforge-marshal/tests/meta/test_skill_projection_manifest_untracked.py
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-loop-homes-resolve-in-one-place-antigravity-and/tickets/story-marshal-completes-the-tracked-skill-links-in-a-l-plan.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Antigravity and Codex read skills only from `.agents/skills/<name>/SKILL.md` (`harness-parity-research/01-harness-capability-matrix.md:301`, `:443`; table at `:548-560`). Nothing is tracked there: `.gitignore:957` ignores `/.agents/` as the derived tree `marshal adapters sync` projects into loop homes. The eight station skills sit at depth 3 (`.claude/skills/pyforge-<s>/<ver>/pyforge-<s>/SKILL.md`), which no harness discovers. Ruling D11 asks for a curated set of about 15, written by a generator and checked by a meta-test, never by hand copies. Ruling D33 (2026-11-30) adds `bmad-build-auto`, `bmad-loop-resolve` and `bmad-loop-sweep`, so an Antigravity or Codex dispatch finds the skill its prompt names: eighteen in all. The scribe Dream's 2026-11-29 entry (`docs/dreams/pyforge-scribe.md:440-445`) and ruling D28(3) forbid un-ignoring `/.agents/` whole. Two reasons, both verified 2026-11-30:

- marshal's meta-test asserts the literal `/.agents/` line and that `git check-ignore -q .agents/skills` exits 0 (`src/shared/packages/pyforge-marshal/tests/meta/test_skill_projection_manifest_untracked.py:72-88`).
- `run_adapters_sync` makes `<home>/.agents/skills` a directory symlink to `../.claude/skills` (`cli/adapters.py:836-866`, plan in `core/skill_projection.py:3-40`).

**Claude Code cannot find the station skills either (review A3, ruling D39).** Claude Code reads skills only at `.claude/skills/<name>/SKILL.md` (`01:548-560`, § 9). `ls .claude/skills/pyforge-*/SKILL.md` finds nothing on 2026-11-30: each station skill sits at `.claude/skills/pyforge-<s>/<ver>/pyforge-<s>/SKILL.md`, behind the tracked `active` link. Ruling D39 (2026-11-30): the same generator projects the eight station skills to depth 1 under `.claude/skills/`, held by the same meta-test. Cursor, Copilot and Devin scan both trees, so they see each curated skill twice; both paths are links to one `SKILL.md`. SCRIBE-CAP-27's "one source in each harness" becomes "one source file, reached by every harness".

**Approach:** Tracked per-skill links, force-added under the unchanged ignore rule. The design is chosen over generated pointer directories for five reasons:

1. A link cannot drift in content, only in target, which the check reads. That is the property marshal chose for its own projection (`skill_projection.py:30-36`).
2. A skill's relative references (`references/`, `scripts/`) resolve through the link. A pointer directory would carry a `SKILL.md` only.
3. A station skill links through its tracked `active` link, so a version bump needs no regeneration.
4. The repository already tracks ten symlinks: the nine `active` links and `docs-site/src/content/docs` (`git ls-files -s`, mode `120000`).
5. Codex follows symlinks (`01:589-590`).

Force-adding is the `.cursor/` precedent (`.cursor/hooks.json` `$comment`). Keeping the `/.agents/` line keeps marshal's literal-line test (`:72-75`) green, and anything untracked under `.agents/` stays ignored. It does not keep `:78-88` green: in a scratch repository (git 2.53.0, 2026-11-30), `git check-ignore -q .agents/skills` exits 0 with nothing tracked below it and 1 once one link is force-added, while an untracked `.agents/skills/bar` still exits 0 and `--no-index` exits 0. So that assertion moves to an untracked path below the tree, which states the guarantee it was written for: a projected, untracked entry never rides a loop home's push. Un-ignoring would red both assertions.

**The depth-1 projection for Claude Code (D39).** For each station skill the generator writes one tracked relative file link, `.claude/skills/pyforge-<s>/SKILL.md` → `active/pyforge-<s>/SKILL.md`, inside the SKF group directory that already holds the `active` link. It is a file link, not a copy: a version bump moves `active` and the link follows it, so no regeneration is needed. No station `SKILL.md` names a relative file (`grep` for markdown links in the eight, 2026-11-30: none), so nothing breaks when it is read from depth 1. `.claude/skills` is not ignored (`git check-ignore` exits 1 on the path), so a plain `git add` tracks it. The generator never touches the SKF-managed files beside it (`active`, the version directories, `skill-brief.yaml`). Scribe's AD-2 bounds what Scribe writes: `.claude/memory/`, its own package and graph-store paths, and, after explicit confirmation, the pointer-stub rewrite of a promoted user-local entry (spine § AD-2, *Rule*). AD-2 says nothing about `.claude/skills/` (re-review, Low). `scripts/harness_projection.py` is a repository script outside `pyforge.scribe`: it imports nothing from it, writes only links, and runs by hand with `--write`. So it is not Scribe's write path, and AD-2 does not move (the spine's currency section of 2026-11-30 records this).

The steps:

1. Red first: `src/shared/packages/pyforge-scribe/tests/meta/test_harness_projection.py` (`live_tree`) imports the generator lazily, inside each test, so a missing name reds the test instead of erroring at collection. Write the test and the generator's tuple (step 3), then run the test before `--write` (AC1):
   - `test_tracked_agents_skills_equal_the_curated_set`: the tracked `.agents/skills/` entries equal the curated set. Each entry is a mode-`120000` link that resolves to a `SKILL.md` whose frontmatter `name` equals the link name. Its failure reads `tracked .agents/skills entries differ from the curated set`, then the missing and extra names.
   - `test_station_skills_reach_claude_code_at_depth_one` (D39): each of the eight `.claude/skills/pyforge-<s>/SKILL.md` is a tracked mode-`120000` link that resolves to `active/pyforge-<s>/SKILL.md`, whose `name` is `pyforge-<s>`. Its failure reads `station skill links missing at depth 1`, then the names.
   - `test_each_curated_skill_is_one_source_file` (D39): for each curated name, `.agents/skills/<name>/SKILL.md` and `.claude/skills/<name>/SKILL.md` resolve (`os.path.realpath`) to the same file.
   - `test_generator_check_is_clean`: the generator's check exits 0.
2. Write `scripts/harness_projection.py`: stdlib only, not a registered detector (no `DETECTOR`). Modes:
   - check (default): exit 0 clean; 1 drift, naming each path and the fix (`--write`, then `git add -f` for `.agents/`, `git add` for `.claude/skills/`); 2 could-not-run, for a curated source with no `SKILL.md` or a real file or directory at a link path.
   - `--write`: creates or repoints each link, relative and atomic; removes a link whose name left the curated set; never touches a non-link.
   - `--root`: for tests.
3. The one curated tuple is D11's list plus D33's three: the eight `pyforge-<station>` skills (each linked to `../../.claude/skills/pyforge-<s>/active/pyforge-<s>`), `conda-forge-expert`, `bmad-spec`, `bmad-create-epics-and-stories`, `bmad-sprint-planning`, `bmad-build`, `bmad-code-review`, `bmad-retrospective`, `bmad-build-auto`, `bmad-loop-resolve` and `bmad-loop-sweep` (each linked to `../../.claude/skills/<name>`). The eight depth-1 links of D39 derive from the same tuple's station names; no second list.
4. Run `--write`, then `git add -f .agents/skills` and `git add .claude/skills/pyforge-*/SKILL.md`.
5. Rewrite the `/.agents/` comment in `.gitignore:953-956`, keeping the rule line at `:957`. The comment's claims "never tracked" and "does not otherwise exist" stop being true. This Story alone owns that comment (re-review R1): steward Story 158.2 names it and leaves it to this Story, which lands after 158.2 in the hand order. This Story force-adds; it never un-ignores `/.agents/`. The new comment names no file list, so a later force-added file cannot make it stale: the projected tree is still a derived artifact; every tracked entry under `.agents/` is force-added (`git ls-files .agents` lists them); untracked content stays ignored, which marshal's loop-home projection relies on. This is herald's surface: a co-governor memlog line.
6. Change marshal's `test_git_check_ignore_covers_projected_agents_tree` (`test_skill_projection_manifest_untracked.py:78-88`) to check an untracked path under the tree (`.agents/skills/` plus a name the generator's tuple does not hold). Red first: it exits 1 once the links are tracked, its failure reading `git check-ignore says .agents/skills is NOT effectively ignored` (AC6). This is marshal's surface: a co-governor memlog line on `spec-pyforge-marshal`, as Story 42.4 carried marshal's `ALLOW` list entry.
7. Live checks, once each, recorded in the Spec Change Log:
   - in an `agy` session in this repository, the agent names `pyforge-marshal` and `bmad-spec` among the skills it can load. If `agy` does not follow the links, stop and ask; the fallback is generated pointer directories.
   - in a Claude Code session in this repository, the skill list names the eight `pyforge-<station>` skills (D39). If Claude Code does not follow the file links, stop and ask.
8. Add each path scribe's live-tree tests now read (`.agents/skills`, `scripts/harness_projection.py`, the eight `.claude/skills/pyforge-<s>/SKILL.md` links and each curated `.claude/skills/<name>`) to `scribe_live_paths` and the `on.pull_request.paths` and `on.push.paths` lists in `.github/workflows/pyforge-station-tests.yml`, and, where a test hands the repository root to the generator (`--root`), its `ROOT_HANDOFF_INPUTS` row in steward's `test_station_tests_trigger_map.py` (review B11). That test must exit 0 (AC11). This is steward's surface: a co-governor memlog line on `spec-pyforge-steward`.
9. The depth-1 links put a `SKILL.md` at the top of each station's skill directory, which scribe's catalog (`catalog.py:422-427`) and the docs skills catalog (`scripts/docs_skills_catalog.py:85`) read before `active/`. Run `bmad-estate-check` and `docs-skills-catalog -- --check` (AC13, AC14); regenerate a page only if its check reds (`scribe catalog bmad-estate --write`, `docs-skills-catalog`), never by hand.
10. Steward's SKF test meets the atlas link (re-review R3).
    - `test_proof_station_had_no_skill_is_scribe_not_atlas` asserts `not (root / ".claude" / "skills" / "pyforge-atlas" / "SKILL.md").exists()` (`src/shared/packages/pyforge-steward/tests/meta/test_skf_domain_skills.py:58`). Step 4's depth-1 link creates exactly that path, so the test reds.
    - The assertion's purpose is FR-37's proof: there is no SKF flat package for atlas, and the proof station is scribe.
    - Red first: after step 4, the named test exits 1 (AC16).
    - Then reword the assertion to "no SKF flat package at that path". It passes when the path is absent, or when it is a link (`is_symlink()`) whose `os.path.realpath` equals that of `.claude/skills/pyforge-atlas/active/pyforge-atlas/SKILL.md`. A regular file there, or a link that resolves elsewhere, fails with a message naming the path.
    - Then `pyforge-steward-live-test` exits 0 (AC16).
    - This is steward's surface: a `spec-pyforge-steward` co-governor memlog line at implementation time.
11. The loop homes' migration is an operator act, so it is recorded as one (re-review M7).
    - Once the PR merges, each loop home's first `marshal refresh` replaces its `.agents/skills` directory symlink with the tracked links. Its preflight then reds `MRS-CONFORM-001` until `marshal adapters sync <slug>` runs once for that home (marshal Story 136.4, Approach B). Only the operator runs it.
    - AGENTS.md § Team memory: an act only the operator can close is written as a `scribe capture --type project` record and, where a station owns it, a `deferred-work-ledger.md` row. This Story's merge causes the act, so the row is scribe's.
    - Write `DW-scribe-43-3-1` in scribe's `deferred-work-ledger.md`. It names the trigger (the first refresh past the merge), the command (`marshal adapters sync <slug>`, once for each loop home `marshal homes` lists), `MRS-CONFORM-001`, and the closing evidence: each home's preflight exits without `MRS-CONFORM-001`.
    - Write one team record: `pixi run --frozen -e pyforge-guild scribe capture --type project --hub project --text "…" --description "…"`. It states the same act, with no secret and no home-directory path.
    - `DW-scribe-43-3-1` is the one record of this act (the coordinator's dedupe of 2026-11-30): marshal Story 136.4 cites it rather than minting a row of its own, and the PR description points at it and at the team record (AC17).

Ledger key: `43-3-the-curated-skills-reach-every-harness-through-one-generator`. Type / Effort / Deps: feature / M / marshal Story 136.4's skills half (its Approach A), which lands first, in an earlier commit of the same PR; see the risk below. In the PR's hand order (re-review R1, kept as stated) this Story follows doctor 78.2's and 78.3's SKF-line edits (doctor's phrasing: before 43.3, and so before 43.1's cut) and steward 157.3, 157.4, 158.1, 158.2 and 158.6, and precedes 43.2, the 43.1 cut and 43.4. Marshal Story 136.2 needs this Story only before any live Antigravity dispatch; steward 158.2's live probe is not a dispatch, so 158.2 does not wait on this Story. Marshal Story 136.5 (blocked with steward 158.4 under ruling D40) now carries 136.4's former `.mcp.json` half, and this Story does not wait on it. Flag: `flag-exempt: detector-or-gate`.

**The risk marshal Story 136.4 closes:** every loop home is a git worktree of this repository (`~/.bmad-loops/pyforge-marshal/.git` names `.git/worktrees/pyforge-marshal`). Once the links land, `<home>/.agents/skills` is a real directory. `marshal adapters sync` then refuses to project over it (`MRS-ADP-007`, `cli/adapters.py:850-860`), and `adapters conform` reads it as a conflict (`core/conformance.py:143-149`). Sync plans a tree for every packaged profile, not only the active one (`ports/harness.py:591-605`), so this holds even though all eight loop homes run `[adapter] name = "claude"` today (`.bmad-loop/policy.toml` in each). Keeping the loop home working needs marshal to accept a tracked tree: gitignored per-skill links for every other canonical skill, beside the tracked ones. Marshal Story 136.4's skills half does that under marshal's Spec: sync completes a per-skill tree and conform checks each link, amending `pyforge-marshal:AD-36` ("never a per-skill link", `skill_projection.py:30`) and spec-pyforge-marshal:MARSHL-CAP-6. Its conform must accept the shape of this Story's eight station links (review B8): a tracked link `pyforge-<s>` → `../../.claude/skills/pyforge-<s>/active/pyforge-<s>` resolves inside the canonical tree, but not to `<canonical>/<same name>`. So 136.4 accepts a tracked link that resolves inside the canonical tree to a directory whose `SKILL.md` `name` equals the link name, with a `pyforge-x` → `.../active/pyforge-x` fixture in its tests; without it, conform reds `MRS-CONFORM-001` on every loop home once this Story lands. The depth-1 `SKILL.md` links of D39 change no entry name in the canonical tree, so 136.4's per-skill tree needs nothing more for them.

### Living CAP citations

- spec-pyforge-scribe SCRIBE-CAP-27, amended 2026-11-30 and again the same day under ruling D42 (the curated skills reach `.agents/skills/<name>` as tracked links one generator writes, and the eight station skills reach `.claude/skills/<name>` at depth 1: one source file, reached by every harness); no scribe AD moves (AD-2 bounds Scribe's own writes, and this script is not Scribe). Under ruling D46, SCRIBE-CAP-27 stays `shipped` for its built part, and each clause this Story builds is tagged `(unbuilt; Story 43.3)` until it lands. Cross-station: `pyforge-marshal:AD-12` and `pyforge-marshal:AD-36` (the projected tree), named in the marshal co-governor memlog line.

## Boundaries & Constraints

**Always:**
- Keep the `/.agents/` line in `.gitignore`; force-add the links.
- Relative link targets only; never a home-directory or absolute path.
- Keep the curated set in one tuple, in the generator; the meta-test imports it, never restates it.
- One source file per curated skill: every path a harness scans for it resolves to the same `SKILL.md` (D39).
- Run both suites of the station, and marshal's two suites, before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never un-ignore `/.agents/` whole, and never copy a skill's files. Force-add instead (re-review R1).
- Never weaken steward's SKF test past "no flat package": a regular file at `.claude/skills/pyforge-atlas/SKILL.md` still reds it (re-review R3).
- Never land the links before marshal Story 136.4's skills half: it lands first, in an earlier commit of the same PR.
- Never touch the SKF-managed files of a station skill (`active`, the version directories, `skill-brief.yaml`); the generator writes only the `SKILL.md` link beside them.
- Never run `marshal adapters sync` against a live loop home in this Story.
- Never add a skill to the curated set beyond D11's and D33's lists without the operator's ruling.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** Antigravity and Codex read skills only from `.agents/skills`, nothing is tracked there, Claude Code reads only depth 1 of `.claude/skills`, the station skills sit at depth 3, and `.gitignore` ignores `/.agents/` for marshal's loop-home projection
**When** `scripts/harness_projection.py --write` writes one relative link per curated skill (D11's fifteen and D33's three, eighteen) under `.agents/skills/`, which are force-added under the unchanged `/.agents/` rule, and one relative `SKILL.md` link per station skill at `.claude/skills/pyforge-<station>/SKILL.md` (D39), after marshal Story 136.4's skills half has landed
**Then** the meta-test reds a missing, extra, dangling or misnamed link, a tracked entry that is not a link, a missing depth-1 station link, and a curated name whose two trees resolve to different files, and the generator's check exits 1 naming each drifted path
**And** `.gitignore` keeps its `/.agents/` line, marshal's meta-test checks an untracked path under the tree and passes, the `.gitignore` comment (this Story's alone) says tracked entries there are force-added, steward's SKF test accepts the atlas depth-1 link but no flat package, every station suite and steward's trigger-map test pass, the estate and skills catalogs stay current, and a scribe deferred-work row and a team record name each loop home's `marshal adapters sync`

- **AC1 — The meta-test holds the set.** Red first, after the generator's tuple exists and before `--write`: the two named tests exit 1, and the failure text names the drift. Expected: exit 0 from the whole line.

  ```bash
  M=src/shared/packages/pyforge-scribe/tests/meta/test_harness_projection.py; mkdir -p "$HOME/.cache/pyforge-preflight-tmp" && pixi run --frozen -e pyforge-scribe python -m pytest "$M::test_tracked_agents_skills_equal_the_curated_set" "$M::test_station_skills_reach_claude_code_at_depth_one" -q -p no:cacheprovider > "$HOME/.cache/pyforge-preflight-tmp/43-3-ac1-red.txt" 2>&1; test $? -eq 1 && grep -q 'tracked .agents/skills entries differ from the curated set' "$HOME/.cache/pyforge-preflight-tmp/43-3-ac1-red.txt" && grep -q 'station skill links missing at depth 1' "$HOME/.cache/pyforge-preflight-tmp/43-3-ac1-red.txt"
  ```

  Expected after: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_harness_projection.py -q
  ```

- **AC2 — The generator finds no drift.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild python scripts/harness_projection.py
  ```

- **AC3 — Eighteen tracked entries, every one a link.** Expected: exit 0.

  ```bash
  test "$(git ls-files -s .agents/skills | awk '$1=="120000"' | wc -l)" -eq 18 && test "$(git ls-files .agents/skills | wc -l)" -eq 18
  ```

- **AC4 — Every link resolves to a skill of its own name.** Expected: exit 0.

  ```bash
  python3 -c "import pathlib,re,sys; bad=[p.name for p in pathlib.Path('.agents/skills').iterdir() if not (p/'SKILL.md').is_file() or not re.search(r'^name:\s*'+re.escape(p.name)+r'\s*$',(p/'SKILL.md').read_text(),re.M)]; print(bad); sys.exit(1 if bad else 0)"
  ```

- **AC5 — Untracked content under `.agents/` stays ignored.** Expected: exit 0.

  ```bash
  git check-ignore -q .agents/skills/not-a-curated-skill
  ```

- **AC6 — Marshal's projection guarantee holds.** Red first, once the links are tracked and before step 6: the named test exits 1 with its `check-ignore` message. Expected: exit 0 from the whole line.

  ```bash
  mkdir -p "$HOME/.cache/pyforge-preflight-tmp" && pixi run --frozen -e pyforge-marshal python -m pytest "src/shared/packages/pyforge-marshal/tests/meta/test_skill_projection_manifest_untracked.py::test_git_check_ignore_covers_projected_agents_tree" -q -p no:cacheprovider > "$HOME/.cache/pyforge-preflight-tmp/43-3-ac6-red.txt" 2>&1; test $? -eq 1 && grep -q 'git check-ignore says .agents/skills is NOT effectively ignored' "$HOME/.cache/pyforge-preflight-tmp/43-3-ac6-red.txt"
  ```

  Expected after step 6: exit 0.

  ```bash
  pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test
  ```

- **AC7 — Marshal's package suite passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-marshal pyforge-marshal-test
  ```

- **AC8 — Scribe's package suite passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe pyforge-scribe-test
  ```

- **AC9 — Scribe's live-tree suite passes, PostgreSQL up first.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe-pg scribe-pg-up && pixi run --frozen -e pyforge-scribe pyforge-scribe-live-test
  ```

- **AC10 — The surface is reconciled.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild spec-surface-check
  ```

- **AC11 — CI runs scribe's live tests when a link or the generator changes (review B11).** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q -p no:cacheprovider
  ```

- **AC12 — Eight depth-1 station links, each tracked, one source file per curated skill (D39).** Expected: exit 0.

  ```bash
  test "$(git ls-files -s -- '.claude/skills/pyforge-*/SKILL.md' | awk '$1=="120000"' | wc -l)" -eq 8 && python3 -c "import os,pathlib,sys; a=pathlib.Path('.agents/skills'); bad=[p.name for p in a.iterdir() if os.path.realpath(p/'SKILL.md')!=os.path.realpath(pathlib.Path('.claude/skills')/p.name/'SKILL.md')]; print(bad); sys.exit(1 if bad else 0)"
  ```

- **AC13 — The BMAD-estate catalog stays current.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild bmad-estate-check
  ```

- **AC14 — The docs skills catalog stays current.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild docs-skills-catalog -- --check
  ```

- **AC15 — Every station suite passes** (each station's tests read its own skill directory, which gains the depth-1 link), PostgreSQL up first for scribe's live leg (re-review, Low). Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe-pg scribe-pg-up && pixi run --frozen -e pyforge-guild pyforge-station-tests
  ```

- **AC16 — Steward's SKF test accepts the atlas link and still refuses a flat package (re-review R3).** Red first, after step 4 and before the reword: the named test exits 1, and pytest's summary names it. Expected: exit 0 from the whole line.

  ```bash
  T="$HOME/.cache/pyforge-preflight-tmp"; mkdir -p "$T" && pixi run --frozen -e pyforge-steward python -m pytest "src/shared/packages/pyforge-steward/tests/meta/test_skf_domain_skills.py::test_proof_station_had_no_skill_is_scribe_not_atlas" -q -p no:cacheprovider > "$T/43-3-ac16-red.txt" 2>&1; test $? -eq 1 && grep -q 'FAILED .*test_proof_station_had_no_skill_is_scribe_not_atlas' "$T/43-3-ac16-red.txt"
  ```

  Expected after the reword: exit 0 from steward's live-tree half, which holds the module (`pytestmark = pytest.mark.live_tree`).

  ```bash
  pixi run --frozen -e pyforge-steward pyforge-steward-live-test
  ```

- **AC17 — The loop homes' migration is recorded for the operator (re-review M7).** Scribe's ledger holds `DW-scribe-43-3-1`, naming `marshal adapters sync` and `MRS-CONFORM-001`. A team record this branch added under `.claude/memory/project/` names the same act. The ledger check passes. Expected: exit 0 from each.

  ```bash
  python3 -c "import sys; t=open('_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/deferred-work-ledger.md').read(); b=[x for x in t.split('\n### ') if x.startswith('DW-scribe-43-3-1:')]; sys.exit(0 if b and all(k in b[0] for k in ('marshal adapters sync','MRS-CONFORM-001','owner:')) else 1)" && test -n "$(git diff --name-only --diff-filter=A origin/main -- .claude/memory/project | xargs -r grep -l 'adapters sync')"
  ```

  ```bash
  pixi run --frozen -e pyforge-guild deferred-work-check
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-scribe SCRIBE-CAP-27 (amended 2026-11-30, and again under ruling D42 the same day); no scribe AD moves.
- Dream: `docs/dreams/pyforge-scribe.md`, the 2026-11-29 entry (its Phase 3 clause on `.agents/skills`) and the 2026-11-30 entry.
- Rulings: D11 (curated set, generator and meta-test), D33 (the three loop skills join it), D21, D28(3), D37 (the ready Stories land in the Phase 3 PR), D39 (the depth-1 projection under `.claude/skills/`; one source file, reached by every harness), D42 (the SCRIBE-CAP-27 render), D46 (SCRIBE-CAP-27 stays `shipped`, each 2026-11-30 clause tagged `(unbuilt; Story 43.n)`) and D47 (the re-review's fixes: R1, R3 and M7 here), recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (section 6, Phase 3 item 14a). The coordinator's correction of 2026-11-30: keep loop homes working; marshal Story 136.4's skills half does it, in the same PR, first.
- Epic: Epic 43, minted with this story.
- Ledger key: `43-3-the-curated-skills-reach-every-harness-through-one-generator`.
- Landing: one branch and one PR for the ready Phase 3 Stories (ruling D30 as amended by D37). Marshal 136.4's skills half, and doctor 78.2's and 78.3's SKF-line edits, land before this Story. The PR's hand order: steward 157.3, 157.4, 158.1, 158.2 and 158.6, then this Story, then 43.2, which adds the card to the same generator, then the 43.1 cut and 43.4 (re-review R1: the order stays as stated; marshal 136.2 needs this Story only before a live Antigravity dispatch).
- Co-governors: `spec-pyforge-herald` (`.gitignore`; this Story alone rewrites its `/.agents/` comment, re-review R1), `spec-pyforge-marshal` (its meta-test, and `pyforge-marshal:AD-12` and `pyforge-marshal:AD-36`: a tracked tree now sits where the projection goes; marshal Story 136.4 amends the latter), `spec-pyforge-steward` (`.github/workflows/pyforge-station-tests.yml`, its trigger-map test, and `tests/meta/test_skf_domain_skills.py`, re-review R3), and every Spec `spec-surface-check` names for the eight `.claude/skills/pyforge-<s>/SKILL.md` links and a regenerated catalog page; each gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the Phase 3 planning commit from the station Dream's entries of 2026-11-29 and 2026-11-30 and the operator's rulings they name. Status `draft` until the Fable review passes it, then `ready-for-dev`. The ledger key starts at `backlog`; the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4). The design choice (tracked per-skill links over generated pointer directories) is recorded in the Approach.
- 2026-11-30: the Fable review of the Phase 3 chain (`5018d3cb6f`), fixes applied with the operator's rulings D37, D39, D40 and D42 of that day. Finding 0: the marshal ADs are cited qualified (`pyforge-marshal:AD-12`, `pyforge-marshal:AD-36`). A3 and D39: the generator also writes the eight depth-1 `.claude/skills/pyforge-<s>/SKILL.md` links, held by two new tests (`test_station_skills_reach_claude_code_at_depth_one`, `test_each_curated_skill_is_one_source_file`) and AC12, with a Claude Code live check; the catalogs and every station suite are re-run (AC13 to AC15); scribe AD-2 does not move, since the generator is a repository script outside `pyforge.scribe`. B1 and B8: marshal 136.4's skills half lands first, and its conform accepts the station links' shape (a link resolving inside the canonical tree to a directory whose `SKILL.md` `name` is the link name); 136.4's `.mcp.json` half moved to marshal 136.5 under D40, which this Story does not wait on. B11: step 8 and AC11 put the links and the generator in CI's scribe trigger list. C17: AC1 and AC6 name their tests and grep the failure text; the test imports the generator lazily, so its red is exit 1, not a collection error. D items: ACs run `--frozen`; the live suite starts PostgreSQL first.
- 2026-11-30: the re-review of the fix commit (`ee376d331d`), fixes applied under the operator's rulings D46 and D47 of that day. R1: this Story alone owns the `/.agents/` comment at `.gitignore:953-956` (steward 158.2 names it and leaves it here). The Story force-adds and never un-ignores. The comment names no file list, so a later force-added file cannot make it stale. The hand order stays as stated. Marshal 136.2 needs this Story only before a live Antigravity dispatch. R3: steward's `test_skf_domain_skills.py` joins the surface, with a `spec-pyforge-steward` co-governor line (step 10). Its atlas assertion becomes "no SKF flat package", and AC16 shows it red first, then runs `pyforge-steward-live-test`. M7: the loop homes' `marshal adapters sync` is recorded as an operator act, as `DW-scribe-43-3-1` and a project record (step 11, AC17), so it no longer lives only in a PR body. Lows: the AD-2 sentence now cites what AD-2's rule says (Scribe's writes: `.claude/memory/`, its package and graph-store paths, the pointer stub); AC15 starts PostgreSQL first. D46: SCRIBE-CAP-27 stays `shipped`, and the clauses this Story builds read `(unbuilt; Story 43.3)` until it lands.
- 2026-11-30: after ruling D48, two coordination notes. M7 dedupe: `DW-scribe-43-3-1` is the one record of each loop home's `marshal adapters sync`; marshal Story 136.4 cites it instead of minting its own row (step 11). Hand order: doctor 78.2's and 78.3's SKF-line edits land before this Story, and so before 43.1's cut (doctor's phrasing). D48 itself changes nothing in this Story.
- 2026-11-30: the third look at `61b3b08a40`, under the operator's ruling D53 of that day. Low: AC17's row match `startswith('DW-scribe-43-3-1')` also matched `DW-scribe-43-3-10` and later ids, so it now matches the heading's id and colon, `DW-scribe-43-3-1:`. Rulings D49 to D52 change nothing in this Story, and no CAP text moves.
- 2026-12-02: built on the scribe lane (Phase 3b, base `06ca3efe7b`, after marshal 136.4's skills half and steward 158.2 and 158.6). AC1 red before `--write` (both named tests exit 1 with their failure text), then 15 passed. AC6 and AC16 red first, then fixed: marshal's test checks `.agents/skills/not-a-curated-skill` and asserts git tracks nothing there; steward's SKF test passes the absent path and a link to atlas's `active` `SKILL.md`, and reds a regular file and a link that resolves elsewhere (each case run). AC2 to AC5, AC11, AC12, AC14 and AC17 exit 0; the generator leaves steward's tracked `.agents/hooks.json` and `.agents/mcp_config.json` alone (it reads and writes only `.agents/skills/`). AC13: `bmad-estate-check` reds on the skills digest alone (the eight depth-1 links are new `SKILL.md` paths; the rendered table does not change); the page is generated output, regenerated at the merge, not on the lane. AC15: every station suite passes except four `pyforge-marshal-test` failures and one scribe live-tree failure (`test_spec_not_behind_memlog`, on marshal and steward memlog entries held for the end-of-PR render) that the base carries; this Story touches no marshal source. Step 7's two live checks (an `agy` session names `pyforge-marshal` and `bmad-spec`; a Claude Code session lists the eight station skills) go through the coordinator (D73) and are not yet run.
- 2026-12-02: step 7's two live checks, run once each from the scribe lane worktree at the lane tip (43.3's links tracked):
  - Claude Code 2.1.332, run by the coordinator at the operator's request: `claude -p "List the name of every skill available to you in this session, one per line, nothing else."` exited 0; its 260-line list names all eight station skills (`pyforge-atlas`, `pyforge-doctor`, `pyforge-herald`, `pyforge-marshal`, `pyforge-mason`, `pyforge-scribe`, `pyforge-steward`, `pyforge-warden`) and `bmad-spec` (output sha256 `4ba2387d08955ee04f00e69d8a8a486f0be3667c1798d3a8ecfc8154ca4e3075`). The same prompt from a worktree without these links listed none of the eight.
  - Antigravity, `agy` 1.5.22: `agy -p "List the name of every skill you can load in this workspace, one per line, nothing else."` ran twice and exited 0 both times, each run listing the same 25 skills: agy's own seven, the eight station skills, and `bmad-build`, `bmad-build-auto`, `bmad-code-review`, `bmad-create-epics-and-stories`, `bmad-loop-resolve`, `bmad-loop-sweep`, `bmad-retrospective`, `bmad-spec`, `bmad-sprint-planning` and `conda-forge-expert`. That is every one of the eighteen curated skills (trusted output sha256 `66b06f6c1c60246303275fb1239a47154f7f335d100e95ed85ad2f704a78c85c`). The operator ran the first with the worktree not in `trustedWorkspaces`. The coordinator ran the second at the operator's request (a one-off exception to ruling D80's hand edit): it added the worktree's exact path to `trustedWorkspaces` in the agy CLI settings, removed it after the run, and confirmed the file byte-identical to its pre-edit backup. From a worktree without these links, agy listed only its seven built-ins. Both harnesses follow the links, so no fallback to pointer directories is needed.

## Criteria from v6 epics.md (Story 43.3)

As an agent on Antigravity or Codex,
I want the station skills and the planning skills where my harness looks,
So that I can load the skill a task needs instead of guessing its rules.

**Type:** feature • **Effort:** M • **Deps:** marshal 136.4's skills half (same PR; it lands first, in an earlier commit; hand order: after doctor 78.2's and 78.3's SKF-line edits and steward 157.3, 157.4, 158.1, 158.2 and 158.6, before 43.2) • **FR/AD:** spec-pyforge-scribe SCRIBE-CAP-27 (amended 2026-11-30, and again under D42); FR-16 (amended with SCRIBE-CAP-27); no scribe AD moves (cross-station: `pyforge-marshal:AD-12`, and `pyforge-marshal:AD-36` as marshal Story 136.4 amends it)
**Flag:** `flag-exempt: detector-or-gate` (a generator and the meta-test that judges it)
**Surface:** `.agents/skills/`, `scripts/harness_projection.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_harness_projection.py`, `.gitignore`, `src/shared/packages/pyforge-marshal/tests/meta/test_skill_projection_manifest_untracked.py`, the eight `.claude/skills/pyforge-<station>/SKILL.md` links, `.github/workflows/pyforge-station-tests.yml`, `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`, `docs/reference/bmad-estate-llms-full.md`, `docs/reference/skills-catalog.md`, `src/shared/packages/pyforge-steward/tests/meta/test_skf_domain_skills.py`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/deferred-work-ledger.md`, `.claude/memory/project/`, `.claude/memory/hubs/project.md`
**Spec:** `planning-artifacts/specs/spec-43-3-the-curated-skills-reach-every-harness-through-one-generator.md`
**Given** Antigravity and Codex read skills only from `.agents/skills`, nothing is tracked there, Claude Code reads only depth 1 of `.claude/skills`, the station skills sit at depth 3, and `.gitignore` ignores `/.agents/` for marshal's loop-home projection
**When** `scripts/harness_projection.py --write` writes one relative link per curated skill (D11's fifteen and D33's three, eighteen) under `.agents/skills/`, which are force-added under the unchanged `/.agents/` rule, and one relative `SKILL.md` link per station skill at `.claude/skills/pyforge-<station>/SKILL.md` (D39), after marshal Story 136.4's skills half has landed
**Then** the meta-test reds a missing, extra, dangling or misnamed link, a tracked entry that is not a link, a missing depth-1 station link, and a curated name whose two trees resolve to different files, and the generator's check exits 1 naming each drifted path
**And** `.gitignore` keeps its `/.agents/` line, marshal's meta-test checks an untracked path under the tree and passes, the `.gitignore` comment (this Story's alone) says tracked entries there are force-added, steward's SKF test accepts the atlas depth-1 link but no flat package, every station suite and steward's trigger-map test pass, the estate and skills catalogs stay current, and a scribe deferred-work row and a team record name each loop home's `marshal adapters sync`
**Status:** done

## Covers (v7 ids)

Added 2026-12-18 by scribe Story 45.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `SCRIBE-REQ-16` (FR-16). Restored on the evidence of `archive-v6/epics.md` line 1869, the archived Story's `**FR/AD:**` field: spec-pyforge-scribe CAP-27 (amended 2026-11-30, and again under D42); FR-16 (amended with CAP-27); no scribe AD moves (cross-station: `pyforge-marshal:AD-12`, and `pyforge-marshal:AD-36` as marshal Story 136.4 amends it).
