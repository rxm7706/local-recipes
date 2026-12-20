---
title: '79.1: The skills catalog reads only the skill directories git keeps'
type: bugfix
ticket: 1
created: '2026-11-30'
status: done
story: 79-1-the-skills-catalog-reads-only-the-skill-directories-git-keeps
spec: spec-pyforge-doctor
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'scripts/docs_skills_catalog.py'
  - 'tests/scripts/test_docs_skills_catalog.py'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-documentation-is-right-and-refreshing-it-is/tickets/story-the-reference-pages-are-generated-pixi-tasks-sta-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-phase-2-of-the-deferral-burn-down-doctor-s-high/tickets/story-docs-currency-runs-doctor-s-own-generator-agains-plan.md
  - scripts/_docs_gen_common.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py
  - docs/dreams/pyforge-doctor.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** `scripts/docs_skills_catalog.py` (Story 30.3, DOCTOR-CAP-84) builds `docs/reference/skills-catalog.md` from every directory under `.claude/skills/`. The caveman SessionStart hook deploys `.claude/skills/caveman/` into each checkout, and `.gitignore` ignores it (`**/.claude/skills/caveman/`). So in any checkout that holds it, the generator renders 134 skills where the page on `main` lists 133. `docs-currency` then reds `docs-currency-generated-stale` on the page. CI's checkout has no such directory, so CI stays green: a local-merge-bar false red. It happened in a full `pr-preflight` on 2026-11-30 while landing marshal Story 137.1 (PR #2466). With the directory set aside, `docs-currency` read green and the diff moved no skill.

**Approach:** the generator counts a skill directory only when git lists a file under it that git does not ignore. One call, `git ls-files -z --cached --others --exclude-standard -- .claude/skills`, run in the generator's root, gives that set:

- a tracked skill renders, as before;
- an untracked skill that is not ignored renders too, so a new skill shows before its first commit, as `_docs_gen_common._is_dirty` already assumes ("an untracked file under a declared source is read by the generator too");
- an ignored directory (the hook's `caveman/`) never renders, nor does a directory whose only files are ignored (a `__pycache__`-only skeleton).

The filter applies only when the root is the top of a git work tree (`git rev-parse --show-toplevel` resolves to the root). Any other root (no git, or a directory inside another repository, as a test's `tmp_path` can be) reads every directory, exactly as before. Doctor's `docs_currency` runs the generator with `--root <target>` (Story 40.2), and the target is a checkout, so the filter applies there.

Ledger key: `79-1-the-skills-catalog-reads-only-the-skill-directories-git-keeps`.

Interpretation, stated: the task asked for "only tracked skill directories". This story reads that as "not ignored": tracked, or untracked and not ignored. A strictly tracked-only filter would drop a skill that is being written and not yet `git add`ed, and the page would then disagree with the dirty-stamp rule above. Both readings exclude the hook's directory, which is the defect.

### Living CAP citations

- spec-pyforge-doctor DOCTOR-CAP-84 (documentation currency; the skills catalog from `SKILL.md` frontmatter; realized, no text change).
- Story 30.3 (the generator), Story 40.2 (`--root`; Doctor runs its own copy against the judged tree).
- No AD moves.

## Boundaries & Constraints

**Always:**
- The page's columns, rows, row order and categories stay as they are; only its intro gains one clause naming the rule, regenerated, never hand-edited.
- `--check` keeps its exit codes (0 current, 1 stale), and `--root` keeps its meaning.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never change another generator or `_docs_gen_common.py`.
- Never add a flag, a capability or an architecture decision.
- Never hand-edit `docs/reference/skills-catalog.md`; the page on `main` already lists the 133 tracked skills, so its rows should not change.

## Acceptance Criteria

**Given** a checkout that holds the gitignored `.claude/skills/caveman/`
**When** the generator counts only the skill directories that git lists without ignoring
**Then** a git fixture with a tracked skill, an untracked new skill and an ignored skill renders the first two and not the third, and the same test fails against the generator as it stood
**And** `docs-skills-catalog -- --check` exits 0 with `.claude/skills/caveman/` present, the page's 133 rows do not change, and `docs-gen-test` and the doctor package and live-tree suites exit 0

- **AC1 — The fixture test fails first, then passes.** Expected: the new tests fail on the generator before the fix (an ignored skill is rendered) and pass after it.

  ```bash
  pixi run -e pyforge-guild python -m pytest tests/scripts/test_docs_skills_catalog.py -q
  ```

- **AC2 — The page is current in a checkout that holds the hook's directory.** Expected: `.claude/skills/caveman/SKILL.md` exists, and the check exits 0.

  ```bash
  test -f .claude/skills/caveman/SKILL.md && pixi run -e pyforge-guild docs-skills-catalog -- --check
  ```

- **AC3 — Doctor judges the page current.** Expected: exit 0, and no `docs-currency-generated-stale` finding names `reference/skills-catalog.md`.

  ```bash
  pixi run -e pyforge-guild python -m pyforge.doctor.sources docs-currency
  ```

- **AC4 — The generator suite and doctor's suites pass.** Expected: each exits 0.

  ```bash
  pixi run -e pyforge-guild docs-gen-test
  pixi run -e pyforge-doctor pyforge-doctor-test
  pixi run -e pyforge-doctor pyforge-doctor-live-test
  ```

- **AC5 — The local merge bar is green with the hook's directory present.** Expected: exit 0.

  ```bash
  TMPDIR=$HOME/.cache/pyforge-preflight-tmp PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight -- --jobs 4
  ```

</intent-contract>

## Result (2026-11-30)

- The generator keeps a `.claude/skills/` directory only when `git ls-files -z --cached --others --exclude-standard -- .claude/skills` lists a path under it, read as UTF-8; a tracked symlinked skill directory (one three-part path) counts. A root that is not the top of a git work tree reads every directory.
- Tests (`tests/scripts/test_docs_skills_catalog.py`): an ignored skill and a skill whose only file is ignored are skipped while a tracked and an untracked skill render; the render with the hook's directory equals the render without it; a root inside another repository reads every directory; a tracked symlinked skill renders. The fixture clears `GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE` and `GIT_COMMON_DIR`. Mutation: the filter disabled fails the first two; `len(parts) > 3` fails the symlink case.
- With `.claude/skills/caveman/SKILL.md` present, `docs-skills-catalog -- --check` exits 0. The page's 133 rows are unchanged; its intro gains one clause naming the rule.
- `docs-gen-test` 85 passed; `pyforge-doctor-test` 2879 passed; `pyforge-doctor-live-test` 1552 and 4 passed.
- Independent review (a separate agent, read against this spec): no blocking code finding. Fixed from it: the roadmap page left stale by Epic 79's ledger rows (regenerated); the scoped stamp's absorption of two pages commit `39eade43aa` moved without a doctor reconcile (now named in the memlog); the symlinked-skill drop; a fixture case that tested nothing; the git environment in the fixture; UTF-8 decoding; a note that Epic 78 is minted on `harness-parity-phase3`.
- Known gap, not fixed: `pixi.toml`'s `docs-skills-catalog` description still says "every .claude/skills/*/ directory". Editing `pixi.toml` fires every station suite and the environment export, which this one-word fix does not justify on a host that crashed under a full preflight; it is named here so the next `pixi.toml` change carries it.

## Criteria from v6 epics.md (Story 79.1)

As an operator whose checkout holds a skill directory a SessionStart hook deployed and `.gitignore` ignores,
I want `docs/reference/skills-catalog.md` to render the same as it does in CI's checkout,
So that a full local `pr-preflight` reds `docs-currency` only for a real stale page.

**Type:** fix • **Effort:** S • **Deps:** 30.3 • **FR/AD:** spec-pyforge-doctor DOCTOR-CAP-84 (realized, no text change); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1, a fix)
**Surface:** `scripts/docs_skills_catalog.py`, `tests/scripts/test_docs_skills_catalog.py`
**Spec:** `planning-artifacts/specs/spec-79-1-the-skills-catalog-reads-only-the-skill-directories-git-keeps.md`
**Given** `scripts/docs_skills_catalog.py` lists every directory under `.claude/skills/`, so a checkout holding the gitignored `.claude/skills/caveman/` renders 134 skills where `main`'s page lists 133, and `docs-currency` reds `docs-currency-generated-stale` there while CI stays green
**When** the generator counts a skill directory only when `git ls-files --cached --others --exclude-standard` lists a file under it (tracked, or untracked and not ignored), and reads every directory, as before, when its root is not the top of a git work tree
**Then** a git fixture with a tracked skill, an untracked new skill and an ignored skill renders the first two and not the third, and the same test fails against the generator as it stood
**And** `pixi run -e pyforge-guild docs-skills-catalog -- --check` exits 0 in a checkout holding `.claude/skills/caveman/`, the page's 133 rows do not change and its intro names the rule, and `docs-gen-test` and the doctor package and live-tree suites exit 0
**Status:** done
