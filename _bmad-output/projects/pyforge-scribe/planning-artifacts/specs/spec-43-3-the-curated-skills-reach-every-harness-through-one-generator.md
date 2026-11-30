---
title: '43.3: the curated skills reach every harness through one generator'
type: 'feature'
created: '2026-11-30'
status: 'draft'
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
  - '_bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-43-3-the-curated-skills-reach-every-harness-through-one-generator.md'
context:
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-pyforge-scribe/SPEC.md
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/epics.md
  - docs/dreams/pyforge-scribe.md
  - AGENTS.md
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/skill_projection.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/adapters.py
  - src/shared/packages/pyforge-marshal/tests/meta/test_skill_projection_manifest_untracked.py
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-136-4-marshal-completes-the-tracked-skill-links-and-the-tracked-mcp-json-in-a-loop-home.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Antigravity and Codex read skills only from `.agents/skills/<name>/SKILL.md` (`harness-parity-research/01-harness-capability-matrix.md:301`, `:443`; table at `:548-560`). Nothing is tracked there: `.gitignore:957` ignores `/.agents/` as the derived tree `marshal adapters sync` projects into loop homes. The eight station skills sit at depth 3 (`.claude/skills/pyforge-<s>/<ver>/pyforge-<s>/SKILL.md`), which no harness discovers. Ruling D11 asks for a curated set of about 15, written by a generator and checked by a meta-test, never by hand copies. Ruling D33 (2026-11-30) adds `bmad-build-auto`, `bmad-loop-resolve` and `bmad-loop-sweep`, so an Antigravity or Codex dispatch finds the skill its prompt names: eighteen in all. The scribe Dream's 2026-11-29 entry (`docs/dreams/pyforge-scribe.md:440-445`) and ruling D28(3) forbid un-ignoring `/.agents/` whole. Two reasons, both verified 2026-11-30:

- marshal's meta-test asserts the literal `/.agents/` line and that `git check-ignore -q .agents/skills` exits 0 (`src/shared/packages/pyforge-marshal/tests/meta/test_skill_projection_manifest_untracked.py:72-88`).
- `run_adapters_sync` makes `<home>/.agents/skills` a directory symlink to `../.claude/skills` (`cli/adapters.py:836-866`, plan in `core/skill_projection.py:3-40`).

**Approach:** Tracked per-skill links, force-added under the unchanged ignore rule. The design is chosen over generated pointer directories for five reasons:

1. A link cannot drift in content, only in target, which the check reads. That is the property marshal chose for its own projection (`skill_projection.py:30-36`).
2. A skill's relative references (`references/`, `scripts/`) resolve through the link. A pointer directory would carry a `SKILL.md` only.
3. A station skill links through its tracked `active` link, so a version bump needs no regeneration.
4. The repository already tracks ten symlinks: the nine `active` links and `docs-site/src/content/docs` (`git ls-files -s`, mode `120000`).
5. Codex follows symlinks (`01:589-590`).

Force-adding is the `.cursor/` precedent (`.cursor/hooks.json` `$comment`). Keeping the `/.agents/` line keeps marshal's literal-line test (`:72-75`) green, and anything untracked under `.agents/` stays ignored. It does not keep `:78-88` green: in a scratch repository (git 2.53.0, 2026-11-30), `git check-ignore -q .agents/skills` exits 0 with nothing tracked below it and 1 once one link is force-added, while an untracked `.agents/skills/bar` still exits 0 and `--no-index` exits 0. So that assertion moves to an untracked path below the tree, which states the guarantee it was written for: a projected, untracked entry never rides a loop home's push. Un-ignoring would red both assertions.

The steps:

1. Red first: `src/shared/packages/pyforge-scribe/tests/meta/test_harness_projection.py` (`live_tree`) asserts the tracked `.agents/skills/` entries equal the curated set. Each entry is a mode-`120000` link that resolves to a `SKILL.md` whose frontmatter `name` equals the link name. The generator's check must exit 0. Show it fails.
2. Write `scripts/harness_projection.py`: stdlib only, not a registered detector (no `DETECTOR`). Modes:
   - check (default): exit 0 clean; 1 drift, naming each path and the fix (`--write`, then `git add -f`); 2 could-not-run, for a curated source with no `SKILL.md` or a real directory at a link path.
   - `--write`: creates or repoints each link, relative and atomic; removes a link whose name left the curated set; never touches a non-link.
   - `--root`: for tests.
3. The one curated tuple is D11's list plus D33's three: the eight `pyforge-<station>` skills (each linked to `../../.claude/skills/pyforge-<s>/active/pyforge-<s>`), `conda-forge-expert`, `bmad-spec`, `bmad-create-epics-and-stories`, `bmad-sprint-planning`, `bmad-build`, `bmad-code-review`, `bmad-retrospective`, `bmad-build-auto`, `bmad-loop-resolve` and `bmad-loop-sweep` (each linked to `../../.claude/skills/<name>`).
4. Run `--write`, then `git add -f .agents/skills`.
5. Rewrite the `/.agents/` comment in `.gitignore:953-956`, keeping the rule line at `:957`. The comment's claims "never tracked" and "does not otherwise exist" stop being true. This is herald's surface: a co-governor memlog line.
6. Change marshal's `test_git_check_ignore_covers_projected_agents_tree` (`test_skill_projection_manifest_untracked.py:78-88`) to check an untracked path under the tree (`.agents/skills/` plus a name the generator's tuple does not hold). Red first: it exits 1 once the links are tracked. This is marshal's surface: a co-governor memlog line on `spec-pyforge-marshal`, as Story 42.4 carried marshal's `ALLOW` list entry.
7. Live check, once, recorded in the Spec Change Log: in an `agy` session in this repository, the agent names `pyforge-marshal` and `bmad-spec` among the skills it can load. If `agy` does not follow the links, stop and ask; the fallback is generated pointer directories.

Ledger key: `43-3-the-curated-skills-reach-every-harness-through-one-generator`. Type / Effort / Deps: feature / M / marshal Story 136.4 (same PR; it lands first or in the same commit; see the risk below). Flag: `flag-exempt: detector-or-gate`.

**The risk marshal Story 136.4 closes:** every loop home is a git worktree of this repository (`~/.bmad-loops/pyforge-marshal/.git` names `.git/worktrees/pyforge-marshal`). Once the links land, `<home>/.agents/skills` is a real directory. `marshal adapters sync` then refuses to project over it (`MRS-ADP-007`, `cli/adapters.py:850-860`), and `adapters conform` reads it as a conflict (`core/conformance.py:143-149`). Sync plans a tree for every packaged profile, not only the active one (`ports/harness.py:591-605`), so this holds even though all eight loop homes run `[adapter] name = "claude"` today (`.bmad-loop/policy.toml` in each). Keeping the loop home working needs marshal to accept a tracked tree: gitignored per-skill links for every other canonical skill, beside the tracked ones. Marshal Story 136.4 does that under marshal's Spec: sync completes a per-skill tree and conform checks each link, amending marshal's AD-36 ("never a per-skill link", `skill_projection.py:30`) and CAP-6. It lands before this Story, or in the same commit.

### Living CAP citations

- spec-pyforge-scribe CAP-27, amended 2026-11-30 (the curated skills reach `.agents/skills/<name>` as tracked links one generator writes); no scribe AD moves. Cross-station: spec-pyforge-marshal AD-12 and AD-36 (the projected tree), named in the marshal co-governor memlog line.

## Boundaries & Constraints

**Always:**
- Keep the `/.agents/` line in `.gitignore`; force-add the links.
- Relative link targets only; never a home-directory or absolute path.
- Keep the curated set in one tuple, in the generator; the meta-test imports it, never restates it.
- Run both suites of the station, and marshal's two suites, before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never un-ignore `/.agents/` whole, and never copy a skill's files.
- Never land the links before marshal Story 136.4: it lands first, or in the same commit.
- Never run `marshal adapters sync` against a live loop home in this Story.
- Never add a skill to the curated set beyond D11's and D33's lists without the operator's ruling.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** Antigravity and Codex read skills only from `.agents/skills`, nothing is tracked there, the station skills sit at depth 3, and `.gitignore` ignores `/.agents/` for marshal's loop-home projection
**When** `scripts/harness_projection.py --write` writes one relative link per curated skill (D11's fifteen and D33's three, eighteen) under `.agents/skills/`, they are force-added, and the `/.agents/` rule stays
**Then** the meta-test reds a missing, extra, dangling or misnamed link and a tracked entry that is not a link, and the generator's check exits 1 naming each drifted path
**And** `.gitignore` keeps its `/.agents/` line, marshal's meta-test checks an untracked path under the tree and passes, and the `.gitignore` comment says what is tracked there

- **AC1 — The meta-test holds the set.** Red first: exit 1. Expected after: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_harness_projection.py -q
  ```

- **AC2 — The generator finds no drift.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild python scripts/harness_projection.py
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

- **AC6 — Marshal's projection guarantee holds.** Red first: `test_git_check_ignore_covers_projected_agents_tree` exits 1 once the links are tracked. Expected after: exit 0.

  ```bash
  pixi run -e pyforge-marshal pyforge-marshal-live-test
  ```

- **AC7 — Marshal's package suite passes.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-marshal pyforge-marshal-test
  ```

- **AC8 — Scribe's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-scribe pyforge-scribe-test
  ```

- **AC9 — Scribe's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-scribe pyforge-scribe-live-test
  ```

- **AC10 — The surface is reconciled.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild spec-surface-check
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-scribe CAP-27 (amended 2026-11-30); no scribe AD moves.
- Dream: `docs/dreams/pyforge-scribe.md`, the 2026-11-29 entry (its Phase 3 clause on `.agents/skills`) and the 2026-11-30 entry.
- Rulings: D11 (curated set, generator and meta-test), D33 (the three loop skills join it), D21 and D28(3), recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (section 6, Phase 3 item 14a). The coordinator's correction of 2026-11-30: keep loop homes working; marshal Story 136.4 does it, in the same PR.
- Epic: Epic 43, minted with this story.
- Ledger key: `43-3-the-curated-skills-reach-every-harness-through-one-generator`.
- Landing: one branch and one PR for all of Phase 3 (ruling D30). This Story lands before 43.2, which adds the card to the same generator.
- Co-governors: `spec-pyforge-herald` (`.gitignore`), `spec-pyforge-marshal` (its meta-test, and AD-12 and AD-36: a tracked tree now sits where the projection goes; AD-36 is amended by marshal Story 136.4); each gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the Phase 3 planning commit from the station Dream's entries of 2026-11-29 and 2026-11-30 and the operator's rulings they name. Status `draft` until the Fable review passes it, then `ready-for-dev`. The ledger key starts at `backlog`; the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4). The design choice (tracked per-skill links over generated pointer directories) is recorded in the Approach.
