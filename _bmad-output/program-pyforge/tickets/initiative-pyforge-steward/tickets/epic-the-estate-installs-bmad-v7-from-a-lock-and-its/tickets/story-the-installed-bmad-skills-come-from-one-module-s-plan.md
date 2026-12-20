---
title: '164.1: The installed BMAD skills come from one module set, and a committed lock records them'
type: chore
ticket: 1
created: '2026-12-11'
status: done
story: 164-1-the-installed-bmad-skills-come-from-one-module-set-and-a-committed-lock-records-them
spec: spec-pyforge-steward
difficulty: 'high'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["skills-lock.json", "docs/governance/bmad-module-set.toml", "docs/governance/estate-skills.toml", ".agents/skills/", ".claude/skills/", ".devin/skills/", ".gitignore", "scripts/skill_lock_check.py", "tests/scripts/test_skill_lock_check.py", "pixi.toml", "docs/how-to/pixi-tasks.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - .claude/docs/bmad-v7-knowledge-base.md
  - docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md
warnings: []
deferred:
  - summary: >-
      Doctor's Tier-3 writer-shape test cites the v6 token in bmad-build's review step, which v7.2.1 replaced.
    evidence: |-
      2026-12-11, steward Story 164.1 build. test_bmad_drift_tier3_marshal_shapes.py::test_writer_tokens_still_present_in_cited_sources
      fails at head and passes at the base (14 passed). The test reads .claude/skills/bmad-build/step-04-review.md for
      `{{.implementation_artifacts}}/deferred-work.md`; the v7.2.1 file writes `{{ initiative_folder }}/deferred-work.md`
      (.agents/skills/bmad-build/step-04-review.md:98). This Story's And does not name the lane. Doctor's Story 83.8
      lists the test file on its Surface (doctor epics, the Story's Surface line), so the repair is that Story's.
    location: src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py:39
    severity: medium
  - summary: >-
      AGENTS.md and marshal's chain regeneration still name bmad-spec, which bmod-method's retired.toml removes and this
      Story removed from the tree.
    evidence: |-
      2026-12-11, steward Story 164.1 build. AGENTS.md:7, :10 and :26 tell every agent to distil and re-derive with
      `bmad-spec`; marshal's chain_regen.py:53 and :562 map "spec" to "bmad-spec", and skill_invoke.py:5 drives it. On
      this branch `.claude/skills/bmad-spec` and `.agents/skills/bmad-spec` are gone (ruling (b) of the second
      2026-12-06 entry; CAP-191: no skill a retired.toml names is installed). bmad-sprint-planning,
      bmad-create-epics-and-stories, bmad-correct-course and bmad-prd went the same way. `governance-currency` exits 1
      on 25 dead references in four documents, and its live-tree test in tests/scripts fails with it. Owners, read by
      the lead session on 2026-12-11: the instruction files (`AGENTS.md`, `docs/reference/agents-md-on-trigger.md`,
      `.cursor/rules/specs.mdc`, `docs/reference/agent-instruction-notes.md`) are scribe's Stories 44.5 and 44.6;
      `marshal planning chain-regenerate`, `core/chain_regen.py` and `ports/skill_invoke.py` are removed by marshal's
      Story 139.22, which depends on this Story; marshal's Story 139.19 holds `governance-currency` and says it may
      stay red on the branch until scribe's Story 44.6.
    location: AGENTS.md:26
    severity: high
  - summary: >-
      Four documents that name a retired skill are on no Story of the move: the exemplar standard and three docs pages.
    evidence: |-
      2026-12-11, found by the lead session's mapping of the lanes Story 164.1 leaves red. `_bmad-output/EXEMPLAR-STANDARD.md`
      lines 170, 171 and 390 name `bmad-prd` and `bmad-architecture` (three of the 25 references `governance-currency`
      reports); `docs/how-to/one-chain-station-ops.md:47`, `docs/explanation/one-chain-lock-and-mop.md:17` and
      `docs/explanation/the-tier-model-and-data-flow.md:26` name `bmad-spec` (`docs-currency`). A grep of the steward,
      marshal, doctor, scribe and herald epics finds no Story of Epics 44, 74, 83, 139, 164 or 165 that lists any of the
      four. Candidates: marshal's Story 139.19 for the exemplar standard (it holds `governance-currency`, which goes
      green only when all four of its documents are repaired), doctor's Story 83.14 for the two pages doctor owns in
      `docs/map.yaml`, and steward's Story 165.11 for the third. Closes when each file is on a Story's Surface, or
      repaired.
    location: _bmad-output/EXEMPLAR-STANDARD.md:170
    severity: medium
  - summary: >-
      The lock holds bmad-loop's three skills at v0.13.2 while the cfe and Guild environments install bmad-loop 0.12.0,
      so the conda-forge-expert test that compares the repository's bmad-loop skills with the installed package fails.
    evidence: |-
      2026-12-11, found by the lead session's mapping of the lanes Story 164.1 leaves red.
      `.claude/skills/conda-forge-expert/tests/meta/test_bmad_loop_skills_match_installed.py`
      (`test_repo_bmad_loop_skills_match_installed_package`) fails in
      `pixi run -e cfe test-ci` and in `pixi run -e pyforge-guild test-ci-meta` with six file differences under
      `bmad-loop-setup`, `bmad-loop-sweep` and `bmad-loop-resolve`. The lock's ref is the operator's ruling (z), 'Lock
      at released tag (Recommended)'. The floors at `pixi.toml:759` and `pixi.toml:967` stay at `>=0.12.0` on purpose: the comment at
      :759 says conda-forge's 0.13.2 drops textual and pyte, and that the floor moves with the suite's next upload
      (DW-steward-100-15-2 and DW-steward-100-15-3). No Story of the move names the test or the difference. Closes when
      the two floors reach 0.13.2, with those rows.
    location: pixi.toml:759
    severity: medium
  - summary: >-
      The skill-lock check does not report a link under `.agents/skills/` whose target is missing when the entry is one
      of the estate's own.
    evidence: |-
      2026-12-11, found by the review of Story 164.1 (one full review, operator ruling (bx)). On a scratch clone the
      reviewer deleted `.claude/skills/conda-forge-expert`; `find .agents/skills .claude/skills .devin/skills -xtype l`
      then listed `.agents/skills/conda-forge-expert`, and the check still exited 0 (`_entries` and `_check_entries`).
      The Story's Then holds "no link points at a missing folder" on the tree by that `find`, and its list of planted
      failures does not ask the check for it. Story 164.9's layout check extends this check, and its Then lists "a
      planted link that does not resolve". Closes with that Story.
    location: scripts/skill_lock_check.py:483
    severity: low
  - summary: >-
      Some rules of the skill-lock check have no test case that fails when the rule is loosened or removed.
    evidence: |-
      2026-12-11, found by the review and the re-review of Story 164.1 (operator ruling (bx)); none is a rule the
      Story's Then lists. Mutants that survive the committed test: the commit pattern loosened to 7 to 40 hex digits
      (`_COMMIT`), the tag pattern loosened, the module-set row's commit-shape rule off, a harness list with a
      duplicate id, a skill named by two rows, a row with a missing key, a row that names no skill, a locked folder
      with no `SKILL.md`, the hash following a link out of the folder, and the link finding's rule label. The mutant
      logs are the reviews' evidence. Story 164.9 extends the check and its test; closes there.
    location: scripts/skill_lock_check.py:74
    severity: low
---

<intent-contract>

## Intent

**Problem:** the estate's BMAD skills were written by the 6.x installer into `.claude/skills/` (135 folders, 77 of them `bmad-*`) and recorded in `_bmad/_config/skill-manifest.csv`. No `skills-lock.json` exists, so nothing tracked says which upstream source and ref each installed skill came from. The operator ruled that tracked Skills CLI installs and a committed `skills-lock.json` are the record (2026-12-06 (c): 'Tracked Skills CLI (Recommended)'), for seven harnesses ((x): 'Several harnesses', (aa): 'All seven'), by the Story's own agent in its worktree ((w): 'Story's agent, in its worktree (Recommended)'), with every BMAD 6 skill and module replaced by the latest (the second 2026-12-06 entry's (b)).

**Approach:** a tracked module set names each source, its ref, its commit and its skills, the seven harness ids, the Skills CLI version and the `bmad-method` record it comes from. A tracked estate list names every entry the estate writes or lays itself. A check reads the lock, the module set, the estate list and the three skill folders; it runs no installer and needs no network. The check and its test come first, red. `.gitignore` then tracks `.agents/skills/`, and on that committed tree the Skills CLI that the locked `bmad-method` 7.2.1 package carries (npm `skills` 1.9.1) installs the set source by source, core tools first, telemetry off, each run committed before the next. The retired skills go. Nothing under `_bmad/` moves: setup, its fix and the v6 cleanup are Story 164.2's.

Ledger key: `164-1-the-installed-bmad-skills-come-from-one-module-set-and-a-committed-lock-records-them`. Type / Effort / Deps: chore / L / S-164.5 (done). Flag: none (a chore).

### Readings this Story makes

- **Where the module set and the estate list live, and their format.** `docs/governance/bmad-module-set.toml` and `docs/governance/estate-skills.toml`. `docs/governance/` is where the estate keeps the registries it writes by hand and a check holds (`pin-policy.yaml` declares every held package; the module set declares every installed skill source), and TOML is what `coverage-thresholds.toml` and `preflight-budgets.toml` there already use: `tomllib` reads it, so the check and its test run in the stdlib-only `pyforge-ci` environment that runs `tests/scripts`. Two files, because later Stories change them apart: Story 165.3 adds a module row to the set, while Stories 164.7 and 164.9 change the estate's list. The lock stays at the root, where the Skills CLI writes it.
- **Where the check lives.** `scripts/skill_lock_check.py`, its test `tests/scripts/test_skill_lock_check.py` and the pixi task `skill-lock-check` in `guild-tasks`, the shape `scripts/pin_policy_check.py` (steward's STEWRD-CAP-167) and `scripts/planning_freeze_check.py` (Story 164.8) have. No steward verb gains a flag, so `test_public_contract.py` does not move. The check declares `DETECTOR = None`: it is not added to `detectors-ci` here (Stories 164.9 and 165.2 extend it and run it in the upgrade gate), which keeps `docs/reference/detectors.md` and the detector registry's tests out of this Story.
- **Which Skills CLI, and which route.** The copy inside the locked `bmad-method` 7.2.1 package, `lib/node_modules/bmad-method/node_modules/skills/` 1.9.1 (the station Dream's 2026-12-11 entry "The Skills CLI that writes the lock is the copy inside the bmad-method package", a decision of the lead session under operator ruling (cd)). The installer (`bmad-method install -m <code>#<ref> -t <the seven> -y --no-telemetry`) runs it for every source it can name at its pinned ref; the Story's agent runs the same argv the installer builds (`node <cli.mjs> add <source> -s <skills> -a <the seven> -y --json`) where the installer cannot. `npx skills add` is not run.
- **Telemetry off.** `DO_NOT_TRACK=1` is in every run's environment, and the installer's `--no-telemetry` sets it for its child. Read from the 1.9.1 source before the first run: `isEnabled()` returns false when `DISABLE_TELEMETRY` or `DO_NOT_TRACK` is set, and both senders, `track()` and `fetchAuditData()`, return before any request when it is false (`dist/_chunks/remove.mjs`, the block after `const TELEMETRY_URL`).
- **What "a ref that is a branch name" is, offline.** A ref is a release tag (`v` and three dot-separated numbers, with an optional suffix) or a full 40-hex commit; anything else (`main`, `dev`, `next`, a short sha, no ref) is refused. The module set also records the commit each ref resolved to, and the check holds each lock entry's `commit` to it, so a tag moved upstream shows.
- **What "removed" means for the dashboard and the module template.** Neither has a folder under `.claude/skills/`, `.agents/skills/` or `.devin/skills/` before this Story (their conda packages lay none here); the check refuses any entry that is neither locked nor on the estate's list, so neither can come back unseen. Their suite membership is Story 164.6's.
- **The retired skills.** Every name an installed module's `retired.toml` lists (its `renamed` `from` names and its `removed` names) is removed from the three folders by `git rm`, not by setup's `--remove-retired`, which is Story 164.2's cleanup. The check reads the same `retired.toml` files from the locked folders.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-191 (the installed BMAD skills are what a tracked lock says): this Story builds the module set, the lock, the estate's list and the check's first rules; the one-tree move, the layout rules and the filters are Stories 164.9, 164.11 and 164.13's. Works with STEWRD-CAP-117, STEWRD-CAP-165 and STEWRD-CAP-167. No AD moves.

## Boundaries & Constraints

**Always:**
- Write the check's test first and show each case red before the rule exists.
- Run the Skills CLI only on a committed tree, with `DO_NOT_TRACK=1`, core tools first, and commit each source's run before the next.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never run `npx skills add` or any versioned `npx` form, `pixi lock`, `pixi add` or `pixi update`.
- Never run setup's fix or cleanup, `steward estate realize`, `pr-preflight` or `detectors-ci`; never change `_bmad/`.
- Never change `scripts/harness_projection.py`, marshal's projection, the estate's own skills' location (Story 164.9), `recipes/`, the BMAD member pins, `pixi.lock`, `environment.yaml` or `suite.py` (Story 164.6).
- Never edit a ledger, `epics.md`, a `SPEC.md`, a memlog, the spec-surface baseline, the roadmap, the docs map or a Dream: the lead session reconciles those for the wave.
- Never weaken a test of another lane that fails because the tree moved; name the lane and the Story that repairs it.

## Acceptance Criteria

**Given** `.claude/skills/` holds 135 folders, 77 of them named `bmad-*`, written by the 6.x installer; no `skills-lock.json` exists; three of the 18 links under `.agents/skills/` point at skills v7 retires; and a rehearsal of 2026-12-07 laid 41 skills for seven harnesses with the Skills CLI 1.10.1
**When** the module set names each source, its ref and its skills and the seven harness ids; `.gitignore`'s `/.agents/` rule becomes `/.agents/*` with `!/.agents/skills/`; the Skills CLI 1.9.1 inside the locked `bmad-method` installs the set on a committed tree with telemetry off; the retired skills are removed; and a check reads the lock, the module set and the folders without running an installer
**Then** the check exits 0 on the tree and exits 1, naming the skill, on each planted failure the Story's Then lists; each lock entry's `source` and `ref` equal its row; the lock's skills against the rehearsal's 41 are named with each difference's cause; `git status --porcelain` is empty after the install is committed and a fresh clone of that commit passes the check; the v7 `bmad` skill's `setup.py` status report names zero retired skills; no link under the three folders points at a missing folder
**And** both halves of steward's suite pass in `pyforge-steward` and the lock check passes; the evidence names each other lane still red and the Story named to repair it

The base of each comparison is the commit this branch was cut from on the wave's branch:

```bash
BASE="$(git merge-base HEAD bmad-v7-wave-1-2026-12-11)"
```

- **AC1 — The check's test passes, and each case failed before its rule existed.** Expected: exit 0; each failure case red on the stub check (shown in the Result).

  ```bash
  pixi run --frozen -e pyforge-ci python -m pytest -q -p no:cacheprovider tests/scripts/test_skill_lock_check.py
  ```

- **AC2 — The check exits 0 on the tree.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild skill-lock-check
  ```

- **AC3 — The tree is clean after the install is committed, and `.agents/skills/` is tracked.** Expected: the first prints nothing; the second exits 1 (not ignored); the third exits 0 (still ignored).

  ```bash
  git status --porcelain
  git check-ignore -q .agents/skills/bmad/SKILL.md
  git check-ignore -q .agents/anything-else
  ```

- **AC4 — A fresh clone of the commit passes the check.** Expected: exit 0.

  ```bash
  CLONE="$(mktemp -d)/clone" && git clone -q --no-local . "$CLONE" && (cd "$CLONE" && "$OLDPWD/.pixi/envs/pyforge-guild/bin/python" scripts/skill_lock_check.py)
  ```

- **AC5 — The v7 `bmad` skill's status report names zero retired skills.** Expected: exit 0 and an empty retired list (read-only `--status`; no fix, no cleanup).

  ```bash
  pixi run --frozen -e pyforge-guild uv run --no-cache .agents/skills/bmad/scripts/setup.py --project-root . --skill .agents/skills/bmad --status
  ```

- **AC6 — No link points at a missing folder.** Expected: prints nothing.

  ```bash
  find .agents/skills .claude/skills .devin/skills -maxdepth 1 -xtype l
  ```

- **AC7 — Steward's suite passes.** Expected: each exits 0.

  ```bash
  pixi run --frozen -e pyforge-steward pyforge-steward-test
  pixi run --frozen -e pyforge-steward pyforge-steward-live-test
  ```

- **AC8 — Nothing under `_bmad/` and no recipe changed.** Expected: exit 0.

  ```bash
  git diff --quiet "$BASE" -- _bmad recipes pixi.lock environment.yaml
  ```

</intent-contract>

## Binding

- Capability: spec-pyforge-steward STEWRD-CAP-191; FR-65; works with STEWRD-CAP-117, STEWRD-CAP-165 and STEWRD-CAP-167; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the entries of 2026-12-06 and 2026-12-07 that record rulings (b), (c), (h), (w), (x), (y), (z), (aa) and (ab), and the 2026-12-11 entries "The move targets 7.2.1, lands in waves, and its Stories before the cutover are released" (ruling (by)) and "The Skills CLI that writes the lock is the copy inside the bmad-method package".
- Epic: Epic 164, wave 1 of the execution branch (`bmad-v7-wave-1-2026-12-11`); this Story's branch is `v7-w1-s164-1`, cut from the wave's branch at `de74abb034`.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)': both halves of steward's suite and the lock check, with each other lane left red named beside the Story that repairs it.
- Spec surface, ledger key, `epics.md` Status line and `done`: the lead session's, for the wave.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

**Blocked on the bar when first built; met on the wave's tree, with Story 164.6 (see *Reviews and `done`* at the end).** Steward's live half is red on three tests that removing the retired skills turns red and
that this Story's Surface cannot repair (Story 164.6 owns the suite roster and the
adoption register, and repaired the three; the lead session then removed the `deferred:` entry that recorded them). Built and committed up to that point; no further lane was run after the live half came back red.

- **The check's test, red first.** On a rule-less stub that exits 0, 54 of the 59 cases failed and 5 passed (the
  fixture's own pass, the three hash cases and the live-tree case before a lock existed). A mutation pass on scratch
  copies removed each rule in turn: 19 of 19 mutants turned the test red, after two cases were tightened so that
  only the row rule can name them. `pytest tests/scripts/test_skill_lock_check.py` in `pyforge-ci`: 59 passed.
- **The install.** Eight installer runs and one direct run of the Skills CLI 1.9.1 the locked `bmad-method` 7.2.1
  carries, each on a committed tree with `DO_NOT_TRACK=1` and `--no-telemetry`, each committed before the next:
  core tools, method, toolsmith, creative, founder (BMAD-METHOD `v7.2.1`, commit `5b9138e6`), TEA (`v4.10.3`,
  `c54253c3`), bmad-loop (`v0.13.2`, `4a5c4539`, as the source path `src/bmad_loop/data/skills`), utility (commit
  `904e6945`, as a source path) and labs (commit `81fe19ed`, the direct run with the four skills named). Every run
  changed only `.agents/skills/`, `.claude/skills/`, `.devin/skills/` and `skills-lock.json`. Then 34 folders and
  three `.agents/skills/` links whose names a locked `retired.toml` lists were removed with `git rm`.
- **The tree.** `skill-lock-check` exits 0; `git status --porcelain` is empty; a `--depth 1` clone of the branch
  head passes the check (exit 0); setup's read-only `--status` names zero retired skills (and zero through
  `--root .claude/skills` and `--root .devin/skills`); `find .agents/skills .claude/skills .devin/skills -xtype l`
  prints nothing; `git diff --quiet de74abb034 -- _bmad recipes pixi.lock environment.yaml` exits 0. The check's
  hash equals the CLI's `computedHash` for all 58 locked skills.
- **Against the rehearsal's 41.** The lock holds 58: the rehearsal's 41 by name and path, plus bmad-loop's 3, ten
  utility skills and four labs skills, which the rehearsal did not install. The 31 BMAD-METHOD entries read `v7.2.1`
  where the rehearsal read `v7.2.0` (ruling (by)); six of them hash differently (`bmad`, the three `bmod-*` records
  of core tools, method and toolsmith, and the creative and founder skills, which carry the module version). The ten
  TEA entries are identical. The Story's "eleven utility skills" are ten locked and `bmad-os-docs-audit`, the
  estate's own (doctor Story 30.1), on the estate's list.
- **The bar.** `pyforge-steward-test` exit 0 (2735 passed, 4 skipped; 33 passed). `pyforge-steward-live-test` exit 1
  (3 failed, 2121 passed, 4 skipped).
- **Other lanes run.** `scripts/harness_projection.py` exits 2 (head) against 0 (base): scribe Story 44.7, named by
  the And. Scribe's `test_harness_projection.py` (3) and `test_instruction_surface_parity.py` (1) turn red: the same
  lane. Herald's and warden's skill readers pass. Doctor's Tier-3 writer-shape test turns red (a `deferred:` entry). Not run: marshal, mason and atlas readers, `tests/scripts` as a whole, `scripts-lib-test`,
  `lint-types`.

**Round 2 (2026-12-11).** The separate review sent the build back on one finding, in the test file. `_assert_names`
took exit code 1 and a subject substring anywhere in the output as a finding, so a Python traceback that printed the path
passed it. With the guard `if not link.is_symlink():` in `_check_links` replaced by `if False:`, the check dies on a
planted absent link with `FileNotFoundError` from `os.readlink`, and on a planted real folder with `OSError` (Errno 22)
from the same call; each traceback holds the path and the exit code is 1, so `pytest tests/scripts/test_skill_lock_check.py
-k link` still reported `14 passed, 45 deselected`. The rule "a locked skill with no resolving relative link in
`.claude/skills/` or `.devin/skills/`" could lose its absent-link and real-folder detection with the test green. The first
build's "19 of 19 mutants" were rule-suppression mutants, each removing or inverting a rule's test; none removed a guard
whose absence crashes the check instead of silencing it, so that pass could not see this.

- **The change, in `tests/scripts/test_skill_lock_check.py` only.** `_assert_names` now asserts exit code 1, no `Traceback`
  in the output, at least one finding line, and each subject on a line that starts `skill-lock-check: [` (the prefix
  `Finding.line` prints; the count line and the could-not-judge line do not carry it).
  `test_a_module_set_row_whose_ref_is_a_branch_name_is_named` asserts `[ref] mod:` (the row; `mod` alone is also inside
  `bmod-mod`), `[ref] alpha:` and `[ref] bmod-mod:` (the two lock entries) and `main`. `scripts/skill_lock_check.py` is
  unchanged: with the stricter helper the whole file passes on the real check, so it prints no traceback and names each
  subject on a finding line on every case.
- **Red, then green.** On a scratch copy of the check and the old test with the guard replaced by `if False:`:
  `pytest tests/scripts/test_skill_lock_check.py -k link -q -p no:cacheprovider` exit 0, `14 passed, 45 deselected`; every
  case but the live-tree one exit 0, `58 passed, 1 deselected`. With the new helper on the same mutant: `-k link` exit 1,
  `4 failed, 10 passed, 45 deselected`, the four being `test_a_locked_skill_with_no_link_is_named` and
  `test_a_locked_skill_whose_link_is_a_real_folder_is_named`, each for `.claude/skills` and `.devin/skills`, each on the
  `Traceback` assertion. On the real check with the new helper, `pixi run --frozen -e pyforge-ci python -m pytest -q
  -p no:cacheprovider tests/scripts/test_skill_lock_check.py` exit 0, `59 passed`.
- **A second mutant pass, on scratch copies.** 30 mutants (13 on the link rules, 14 on the ref and row rules, 3 on the
  folder rule's guards), each run against the whole file but the live-tree case (58 cases) under the old helper and under
  the new. The old helper let 11 survive; the new lets 6. The five it now kills: the guard removal above; the link
  rule's `continue` after its absent-or-real-folder finding dropped (a traceback on `os.readlink`); the folder rule's
  `continue` after its absent-or-link finding dropped (a traceback on the absent folder); the module-set row's ref rule
  off (`mod` was also inside `bmod-mod`, so the lock entries' findings satisfied it); and the lock entry's ref rule off,
  now killed through `[ref] alpha:`. The six that survive: the real-folder wording of the link finding changed (message
  only); the link finding's rule label changed (no case asserts the label); the row's required-key list without `ref`
  (equivalent in the exit code, since `_is_pinned(None)` names the row anyway); `_COMMIT` loosened to 7 to 40 hex and
  `_TAG` loosened to any leading digits (the lock cases with `1234567` are still named through the lock-against-row
  mismatch, so no case isolates the shape rule when the lock and the row hold the same short sha); and the row's
  commit-shape rule off (no case). The last three are coverage the Story's cases did not reach; they were left, since
  this round answers the one finding.

**Each run's folder changes, from git.** One row per run and folder; names only. "Added": the name was absent before the
run (a real folder under `.agents/skills/`, a link under `.claude/skills/` and `.devin/skills/`). "Replaced": the name was
there and its kind changed (under `.agents/skills/` a link became a real folder; under `.claude/skills/` a real folder
became a link; `.devin/skills/` replaced none). No run changed a real folder in place. Read from `git show --name-status`
of each commit and cross-checked against `git ls-tree` of the commit and its parent. The nine install runs add 52 real
folders under `.agents/skills/` and replace six links there with real folders: the 58 real folders of the head, the
lock's 58.

| Run | Folder | Added (new name) | Replaced | Deleted |
| --- | --- | --- | --- | --- |
| core tools (`7d0ff7883f`) | `.agents/skills/` | 12: `bmad`, `bmad-advanced-elicitation`, `bmad-brainstorming`, `bmad-customize`, `bmad-deep-recon`, `bmad-facilitate`, `bmad-forge-idea`, `bmad-ingest`, `bmad-party-mode`, `bmad-review`, `bmad-shard-pro`, `bmod-core-tools` | none | none |
|  | `.claude/skills/` | 5: `bmad`, `bmad-facilitate`, `bmad-ingest`, `bmad-shard-pro`, `bmod-core-tools` | 7 (folder to link): `bmad-advanced-elicitation`, `bmad-brainstorming`, `bmad-customize`, `bmad-deep-recon`, `bmad-forge-idea`, `bmad-party-mode`, `bmad-review` | none |
|  | `.devin/skills/` | 12: `bmad`, `bmad-advanced-elicitation`, `bmad-brainstorming`, `bmad-customize`, `bmad-deep-recon`, `bmad-facilitate`, `bmad-forge-idea`, `bmad-ingest`, `bmad-party-mode`, `bmad-review`, `bmad-shard-pro`, `bmod-core-tools` | none | none |
| method (`dea57b4b16`) | `.agents/skills/` | 10: `bmad-agent-analyst`, `bmad-agent-architect`, `bmad-agent-dev`, `bmad-agent-pm`, `bmad-agent-po`, `bmad-agent-ux-designer`, `bmad-project-context`, `bmad-qa-generate-e2e-tests`, `bmad-walkthrough`, `bmod-method` | 4 (link to folder): `bmad-build`, `bmad-build-auto`, `bmad-code-review`, `bmad-retrospective` | none |
|  | `.claude/skills/` | 2: `bmad-agent-po`, `bmod-method` | 12 (folder to link): `bmad-agent-analyst`, `bmad-agent-architect`, `bmad-agent-dev`, `bmad-agent-pm`, `bmad-agent-ux-designer`, `bmad-build`, `bmad-build-auto`, `bmad-code-review`, `bmad-project-context`, `bmad-qa-generate-e2e-tests`, `bmad-retrospective`, `bmad-walkthrough` | none |
|  | `.devin/skills/` | 14: `bmad-agent-analyst`, `bmad-agent-architect`, `bmad-agent-dev`, `bmad-agent-pm`, `bmad-agent-po`, `bmad-agent-ux-designer`, `bmad-build`, `bmad-build-auto`, `bmad-code-review`, `bmad-project-context`, `bmad-qa-generate-e2e-tests`, `bmad-retrospective`, `bmad-walkthrough`, `bmod-method` | none | none |
| toolsmith (`3fd7360748`) | `.agents/skills/` | 3: `bmad-eval`, `bmad-toolsmith`, `bmod-toolsmith` | none | none |
|  | `.claude/skills/` | the same 3 names | none | none |
|  | `.devin/skills/` | the same 3 names | none | none |
| creative (`05d6027be0`) | `.agents/skills/` | 1: `bmad-creative-agent-director` | none | none |
|  | `.claude/skills/` | the same name | none | none |
|  | `.devin/skills/` | the same name | none | none |
| founder (`6504e06479`) | `.agents/skills/` | 1: `bmad-founder-agent-advisor` | none | none |
|  | `.claude/skills/` | the same name | none | none |
|  | `.devin/skills/` | the same name | none | none |
| TEA (`7de15efc17`) | `.agents/skills/` | 10: `bmad-tea`, `bmad-tea-automate`, `bmad-tea-evaluate`, `bmad-tea-framework`, `bmad-tea-nfr`, `bmad-tea-teach-me-testing`, `bmad-tea-test-design`, `bmad-tea-test-review`, `bmad-tea-trace`, `bmod-tea` | none | none |
|  | `.claude/skills/` | 9: `bmad-tea-automate`, `bmad-tea-evaluate`, `bmad-tea-framework`, `bmad-tea-nfr`, `bmad-tea-teach-me-testing`, `bmad-tea-test-design`, `bmad-tea-test-review`, `bmad-tea-trace`, `bmod-tea` | 1 (folder to link): `bmad-tea` | none |
|  | `.devin/skills/` | 10: `bmad-tea`, `bmad-tea-automate`, `bmad-tea-evaluate`, `bmad-tea-framework`, `bmad-tea-nfr`, `bmad-tea-teach-me-testing`, `bmad-tea-test-design`, `bmad-tea-test-review`, `bmad-tea-trace`, `bmod-tea` | none | none |
| bmad-loop (`46f27f0307`) | `.agents/skills/` | 1: `bmad-loop-setup` | 2 (link to folder): `bmad-loop-resolve`, `bmad-loop-sweep` | none |
|  | `.claude/skills/` | none | 3 (folder to link): `bmad-loop-resolve`, `bmad-loop-setup`, `bmad-loop-sweep` | none |
|  | `.devin/skills/` | 3: `bmad-loop-resolve`, `bmad-loop-setup`, `bmad-loop-sweep` | none | none |
| utility (`0b8481e78f`) | `.agents/skills/` | 10: `bmad-os-audit-file-refs`, `bmad-os-changelog`, `bmad-os-changelog-social`, `bmad-os-diataxis`, `bmad-os-editorial-review-translation`, `bmad-os-findings-triage`, `bmad-os-gh-triage`, `bmad-os-review-pr`, `bmad-os-root-cause-analysis`, `bmad-os-skill-to-bundle` | none | none |
|  | `.claude/skills/` | none | 10 (folder to link): `bmad-os-audit-file-refs`, `bmad-os-changelog`, `bmad-os-changelog-social`, `bmad-os-diataxis`, `bmad-os-editorial-review-translation`, `bmad-os-findings-triage`, `bmad-os-gh-triage`, `bmad-os-review-pr`, `bmad-os-root-cause-analysis`, `bmad-os-skill-to-bundle` | none |
|  | `.devin/skills/` | the same 10 names | none | none |
| labs (`1f5313f202`) | `.agents/skills/` | 4: `mcp-builder`, `multi-repo-git-ops`, `release-please`, `slides-generator` | none | none |
|  | `.claude/skills/` | none | 4 (folder to link): `mcp-builder`, `multi-repo-git-ops`, `release-please`, `slides-generator` | none |
|  | `.devin/skills/` | the same 4 names | none | none |
| removal (`ed35353937`) | `.agents/skills/` | none | none | 3: `bmad-create-epics-and-stories`, `bmad-spec`, `bmad-sprint-planning` |
|  | `.claude/skills/` | none | none | 34: `bmad-agent-builder`, `bmad-architecture`, `bmad-bmb-setup`, `bmad-cis-agent-brainstorming-coach`, `bmad-cis-agent-creative-problem-solver`, `bmad-cis-agent-design-thinking-coach`, `bmad-cis-agent-innovation-strategist`, `bmad-cis-agent-presentation-master`, `bmad-cis-agent-storyteller`, `bmad-cis-design-thinking`, `bmad-cis-innovation-strategy`, `bmad-cis-problem-solving`, `bmad-cis-storytelling`, `bmad-correct-course`, `bmad-create-epics-and-stories`, `bmad-eval-runner`, `bmad-help`, `bmad-module-builder`, `bmad-prd`, `bmad-prfaq`, `bmad-product-brief`, `bmad-spec`, `bmad-sprint-planning`, `bmad-teach-me-testing`, `bmad-testarch-atdd`, `bmad-testarch-automate`, `bmad-testarch-ci`, `bmad-testarch-framework`, `bmad-testarch-nfr`, `bmad-testarch-test-design`, `bmad-testarch-test-review`, `bmad-testarch-trace`, `bmad-ux`, `bmad-workflow-builder` |

The labs run's command line is recorded in the message of commit `1f5313f202`, which names the installer's `-s *` against
the labs repository's 22 skills and gives the direct run of the Skills CLI with the four skills named, under
`DO_NOT_TRACK=1`; no log holds it.

## Spec Change Log

- 2026-12-11: minted on branch `v7-w1-s164-1` from the Story's text in `epics.md`, released by ruling (ca), 'Release all three (Recommended)'. Status `draft`.
- 2026-12-11: `ready-for-dev`. The module set's and the check's homes, the CLI route and the readings above were settled against the tree and the 1.9.1 source.
- 2026-12-11: `in-progress`. The check's test first and red, then the check, the module set, the estate's list and `.gitignore`, then the install source by source.
- 2026-12-11: still `in-progress`. Installed, the retired skills removed and the check green on the tree; blocked on steward's live half (three tests repaired by Story 164.6's Surface), reported to the lead before running the remaining lanes.
- 2026-12-11: `in-review`. Round 2: the review's one finding, that `_assert_names` accepted a traceback as a finding, is answered in the test file (the helper and one case); the check is unchanged; the Result's Round 2 holds the red and green runs, the mutant pass and each run's folder changes.
- **Reviews and `done`.** The one full review, on Sonnet and in a separate session (operator ruling (bx)), measured the check, the lock, the module set, the layout and the removals correct: all 58 hashes recomputed with the bundled CLI's own function match, every planted failure of the Then exits 1 and names its subject, and the check opens no network connection. It sent the build back on one finding, the test helper that accepted a traceback as a finding. The second build answered it in the test file alone, and its separate re-review, the budget's one, passed it with nothing that sends the Story back. Steward's bar is taken on the wave's tree, which holds Story 164.6 too (steward's Dream, the fifth 2026-12-11 entry, a decision of the lead session under operator ruling (cd)): `pyforge-steward-test` exits 0 (2736 passed, 4 skipped; 33 passed) and `pyforge-steward-live-test` exits 0 (2126 passed, 4 skipped; 74 passed) on the wave's merge `316136cf5e`; `steward-share-tree-test` (4 passed), `skill-lock-check` and `lint-types` exit 0 there too. The lanes merged into the wave's branch as `5dcb27bdb7` (this Story) and `316136cf5e` (Story 164.6). Lanes this Story leaves red, each with the Story that repairs it, from the lead session's mapping of the builders' logs: `governance-currency` and its live-tree test in `tests/scripts` (scribe's Stories 44.5 and 44.6; marshal's Story 139.19); `docs-currency` on the skills catalog (doctor's Story 83.14), the loop troubleshooting page (Story 165.11), the instruction pages (scribe's Story 44.6) and the estate overview (marshal's Story 139.22); spec-surface and the conda-forge-expert test that runs it, on the links under `.devin/skills/`, `skills-lock.json` and the check script (Story 164.11); doctor's writer-token test (doctor's Story 83.8); scribe's three harness-projection tests, its parity test and `scripts/harness_projection.py` (scribe's Story 44.7); eighteen of marshal's live tests: the fifteen skill-contract tests (marshal's Story 139.9), the two projection tests on the `.gitignore` rule (marshal's Story 139.21) and the test of the paths its Spec names (marshal's Stories 139.12 and 139.9). Reds no Story names are this spec's `deferred:` entries: four documents that name a retired skill, and the bmad-loop skills at v0.13.2 against the installed 0.12.0. The Story's text said eleven utility skills; the upstream repository holds ten at the pinned commit, and the lead session amended the Story and STEWRD-CAP-191 to ten. The lead session wrote `done` in the wave's pull request, before it merged, through the worktree's own feed on 2026-12-11.
- 2026-12-12: a detector the wave's full preflight found red that this Result did not name, repaired in the wave (the lead session, after `done`). `bmad_cursor_mdc_check`, a member of `detectors-ci`, reported `.cursor/rules/bmad-build.mdc` and `.cursor/rules/bmad-build-auto.mdc` stale against their skills' `SKILL.md`, which this Story's install moved to bmad-method 7.2.1 (`dea57b4b16`). The two rules are generated: `pixi run -e pyforge-guild bmad-cursor-mdc-generate` rewrote them, the check exits 0, and marshal's memlog takes the reconcile line (`6e9d3093f3`).

## Criteria from v6 epics.md (Story 164.1)

As an operator who must be able to say exactly which BMAD skills this repository runs,
I want every BMAD skill installed by the Skills CLI from one tracked module set at pinned refs, with `skills-lock.json` committed and a check that needs no installer,
So that the lock is the record of what is installed, here and in every worktree and loop home that checks the tree out.

**Type:** chore • **Effort:** L • **Deps:** S-164.5 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-191; FR-65; works with spec-pyforge-steward STEWRD-CAP-117, STEWRD-CAP-165 and STEWRD-CAP-167; no AD moves
**Flag:** none (`type: chore`; the flag rule binds `type: feature` only)
**Surface:** `skills-lock.json` (new), the module set, which also names the seven harnesses, and the list of estate-written skills (new; their paths are this Story's to name), `.agents/skills/` (the v7 module skills as real, tracked folders; four of its old links become real folders and the three links to retired skills go), `.claude/skills/` (one relative link for each installed skill, laid over the 6.x folder of the same name; the retired folders removed), `.devin/skills/` (new; one relative link for each installed skill), `.gitignore` (the `/.agents/` rule), the new skill-lock check and its test, `src/shared/packages/pyforge-steward/tests/meta/test_public_contract.py` (if a verb gains a flag)
**Given** `.claude/skills/` holds 135 folders, 77 of them named `bmad-*`, written by the 6.x installer and recorded in `_bmad/_config/skill-manifest.csv`; no `skills-lock.json` exists; the rehearsal's v7 status report named 34 retired skills still installed (9 renamed, 25 removed); three of the 18 links under `.agents/skills/` point at skills v7 retires; the session hook allows `npx skills add` and no other `npx` form; and a rehearsal of 2026-12-07 on a fresh clone installed the set for seven harnesses with the Skills CLI 1.10.1 (the layout report beside the clone; its counts are taken again at build): the CLI knows the seven ids `claude-code`, `cursor`, `antigravity`, `codex`, `github-copilot`, `devin` and `gemini-cli`; it laid 41 skills, four `bmod-*` record folders among them, as real folders under `.agents/skills/`, which Cursor, Antigravity, Codex, Copilot and Gemini CLI read, and 41 relative links in each of `.claude/skills/` and a new `.devin/skills/`; `.gitignore`'s rule `/.agents/` ignored all 879 installed files; the install replaced 20 6.x folders with links without a prompt (205 tracked deletions) and left 57 6.x `bmad-*` folders (34 that v7 retires, 23 that are local or bmad-loop's); four tracked links under `.agents/skills/` (`bmad-build`, `bmad-build-auto`, `bmad-code-review` and `bmad-retrospective`) became real folders, so `scripts/harness_projection.py` exits 2; the lock records no harness list; and `rglob`, a `**` glob and `os.walk` do not enter a linked folder, so a reader that walks `.claude/skills/` finds none of the 41
**When** the module set names each source, its ref and its skills (the `core-tools`, `method`, `toolsmith`, `creative` and `founder` modules of BMAD-METHOD at `v7.2.1` (operator ruling 2026-12-11 (by); minted at `v7.2.0`), TEA at `v4.10.3`, the ten utility skills (minted as eleven; the upstream repository holds ten at the pinned commit, and `bmad-os-docs-audit` is the estate's own) and the four labs skills at pinned commits, and bmad-loop's three skills at `v0.13.2`, by operator ruling 2026-12-07 (z): 'Lock at released tag (Recommended)') and the seven harness ids (operator rulings 2026-12-07 (x): 'Several harnesses' and (aa): 'All seven'; the set holds the list because the lock records none); `.gitignore`'s `/.agents/` rule becomes `/.agents/*` with `!/.agents/skills/`, so that what the CLI lays under `.agents/skills/` is tracked; the Story's own agent runs the Skills CLI in its worktree, on a committed tree and with telemetry off (operator ruling 2026-12-07 (w): 'Story's agent, in its worktree (Recommended)'); the retired skills, the dashboard and the module template (the second 2026-12-06 entry's ruling (b)) are removed; and a check reads the lock, the module set and the folders without running an installer
**Then** the check exits 0 on the tree and exits 1, naming the skill, on a planted byte change in a locked skill, a locked skill whose folder under `.agents/skills/` is absent or untracked, a locked skill with no resolving relative link in `.claude/skills/` or in `.devin/skills/`, a planted folder under a retired name, a planted folder in neither the lock nor the estate's list, a lock entry whose `ref` is a branch name, and a module set whose harness list is not the seven ids; each lock entry's `source` and `ref` equal its row in the module set; the lock holds the 41 skills the rehearsal laid, or the Story's evidence names each difference and its cause; `git status --porcelain` is empty after the install is committed, and a fresh clone of that commit passes the check; the status report of the v7 `bmad` skill's `setup.py` names zero retired skills; no link under `.agents/skills/`, `.claude/skills/` or `.devin/skills/` points at a missing folder
**And** the Skills CLI that writes the lock is the copy the locked `bmad-method` conda package carries inside it (Story 164.5): the npm package `skills` 1.9.1, which `pixi.lock` fixes through the sha256 of the `bmad-method` record and names nowhere; the installer runs it where the installer can name each source at its pinned ref, and the Story's agent runs it directly with the environment's `node` where the installer cannot; the module set names that version and that record (the third 2026-12-11 Dream entry, a decision of the lead session under operator ruling (cd), 'Pre-approve, keep final gate (Recommended)'); `npx skills add` does not write the lock, since `pixi.lock` does not hold the version it runs (the rehearsal's 1.10.1), and what the rehearsal measured is taken again on 1.9.1; no versioned `npx skills@<ver>` form is run, since the session hook denies every `npx` form but `npx skills add` (`.claude/hooks/pre-shell.py`, the `adhoc-package-install` row) until Story 165.8 adds the frozen restore and the update of ruling (ab); core tools are installed before any other module; `skills add` replaces a folder under `.agents/skills/` by its name alone, so the CLI runs only on a committed tree, where git shows what it changed, and the evidence lists each path it replaced; the four `bmod-*` record folders are locked skills to the check; Skill Forge's folders are in the estate's list, not the lock (operator ruling 2026-12-07 (y): 'Outside, from conda package (Recommended)'; Story 164.7); the estate's own skills are still real folders under `.claude/skills/` after this Story, and Story 164.9 moves them; the ignore rule this Story changes is one marshal's loop-home projection relies on (the comment above it in `.gitignore`), and marshal's lane re-points that projection; `.gitignore` is on `spec-pyforge-herald`'s surface, so its change is recorded there as a surface reconcile; doctor's Story 83.9 reads this lock, so its name and place do not move after this Story; by ruling (p) the Story is done when both halves of steward's suite pass in `pyforge-steward` and the lock check passes, and its evidence names each other lane still red and the Story named to repair it; three of steward's own live tests (`test_live_repo_wired_predicates_ad9_and_five_name_and_studio`, `test_wired_column_agrees_with_live_pipeline_truth_for_every_row` and `test_skill_routing_matches_ad2_for_every_currently_provisioned_row`) go red when the retired `bmb` and `cis` skills leave, Story 164.6 repairs them on a lane that holds this Story's, and this Story's bar for steward's suite is taken on the tree that holds both (the fifth 2026-12-11 Dream entry, a decision of the lead session under operator ruling (cd), 'Pre-approve, keep final gate (Recommended)'); the ones known now are the persona and station meta-tests that call `resolve_customization` (until Stories 164.2, 165.6 and 165.10 and the other lanes' skill Stories), doctor's version-drift check (doctor's Story 83.9), scribe's estate catalog (scribe's Story 44.3), `scripts/harness_projection.py`, which exits 2 on the four links that became real folders (scribe's Story 44.7), marshal's skill projection, which names `.claude/skills` the canonical tree (marshal's lane), the readers that walk `.claude/skills/` and do not enter a link (Stories 164.9 to 164.13 and each lane's own), and spec-surface, which no surface tells about `skills-lock.json` or `.devin/skills/` (Story 164.11)
**Status:** done (released by the operator on 2026-12-11)

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-64` (FR-65). Restored on the evidence of `archive-v6/epics.md` line 11722, the archived Story 164.1's `**FR/AD:**` field: spec-pyforge-steward CAP-191; FR-65; works with spec-pyforge-steward CAP-117, CAP-165 and CAP-167; no AD moves
