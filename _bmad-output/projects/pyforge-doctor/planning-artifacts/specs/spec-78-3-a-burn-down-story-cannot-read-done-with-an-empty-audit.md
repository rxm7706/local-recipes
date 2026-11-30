---
title: '78.3: a burn-down story cannot read done with an empty audit'
type: 'feature'
created: '2026-11-30'
status: 'draft'
story: 78-3-a-burn-down-story-cannot-read-done-with-an-empty-audit
spec: spec-pyforge-doctor
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/burn_down_audit.py'
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/models.py'
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__init__.py'
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__main__.py'
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/data/report-schema.json'
  - 'src/shared/packages/pyforge-doctor/tests/unit/'
  - 'src/shared/packages/pyforge-doctor/tests/meta/'
  - '.claude/skills/pyforge-doctor/'
  - '.claude/skills/.export-manifest.json'
  - 'AGENTS.md'
  - 'scripts/detectors.py'
  - 'tests/scripts/test_detectors_doctor_sources.py'
  - 'tests/scripts/test_detectors_blocking_steps.py'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_detectors_blocking_steps.py'
  - '.github/workflows/detectors.yml'
  - 'pixi.toml'
  - 'environment.yaml'
  - 'docs/reference/detectors.md'
  - 'docs/how-to/pixi-tasks.md'
  - 'docs/how-to/run-a-deferral-burn-down.md'
  - 'docs/how-to/run-and-understand-detectors.md'
  - 'docs/how-to/pause-ci.md'
  - 'docs/map.yaml'
  - '_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/contract.md'
  - '_bmad-output/projects/pyforge-doctor/planning-artifacts/deferred-work-ledger.md'
  - '_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-78-3-a-burn-down-story-cannot-read-done-with-an-empty-audit.md'
context:
  - _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/SPEC.md
  - _bmad-output/projects/pyforge-doctor/planning-artifacts/epics.md
  - _bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-38-1-the-cursor-pilot-s-four-warden-fixes.md
  - docs/dreams/pyforge-doctor.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Nothing stops a burn-down story from reaching `done` with an empty `## Audit` section
(`DW-doctor-cursor-pilot-2026-11-30-4`; warden Story 38.1, § Audit, finding D4). Same-session review is one of the
failure classes of PR #2460 (gap analysis § 2). The audit marked it "Missed (no gate)". The rule lives only in
`AGENTS.md` behavioural guideline 8 and in the how-to's step 7 (`docs/how-to/run-a-deferral-burn-down.md:149-151`).
Story 38.1 carries an Audit table only because its own AC7 asked for one, and no source reads it.

The row suggests a `story-status` or chain check. `story-status` cannot hold it. Its gather reads the gitignored
Tier-3 sprint feeds (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/marshal.py:735-750`), so on every
CI checkout it returns `story-status-unevaluable` and judges nothing. A check there would never run where it must
block. The chain sources judge the planning chain's shape, not a story spec's body.

**Approach:** a new Doctor source, `burn-down-audit`, registered as `writer-lock` and `hunk-survival` were (Story 77.2's
list):

- the `Source.BURN_DOWN_AUDIT` member (`models.py`, after `HUNK_SURVIVAL` at `:409`);
- the `REGISTRY` row: scope `repo`, subject every tracked story spec, owner doctor;
- the `DISPATCH` entry;
- the report-schema source enum (additive);
- the `_DOCTOR_SOURCE_TASKS` pair in `scripts/detectors.py` (after `:373`);
- a `burn-down-audit-check` task;
- the regenerated `docs/reference/detectors.md` and `docs/how-to/pixi-tasks.md`;
- the contract rows;
- the source meta-tests.

The rule:

- **Subject.** Every tracked story spec: `git ls-files` matching
  `_bmad-output/projects/*/planning-artifacts/specs/spec-*.md`, read as `frontmatter-duplicate-keys` reads them
  (`sources/frontmatter_duplicate_keys.py:35` and `:176-180`), with the same path pattern (import it or move it to
  `chain`; never a copy that drifts). Frontmatter is parsed with `chain._frontmatter_parse_text` (`chain.py:204`).
- **A burn-down story** is a spec whose frontmatter `context:` lists `docs/how-to/run-a-deferral-burn-down.md`: it
  follows that page. A spec that names the page only in `surface:` (it edits the page) or only in its body is not one.
  Today that keeps steward Stories 155.4, 156.1 and 156.2 out, which build the page.
- **The rule.** When a burn-down story's `status:` reads `done`, its `## Audit` section (from that heading to the next
  `## ` heading) must hold a Markdown table with at least one data row whose every cell is filled. A cell holding only
  `-`, `—`, `TBD` or `TODO` is empty. Otherwise it is one FAIL `burn-down-audit` naming the spec, its status and what
  is missing: no section, no table, or no complete row.
- **Fail closed.** A spec whose frontmatter cannot be read but whose text names the page is a FAIL too, since its
  status cannot be read. No tracked story spec at all is one `burn-down-audit-unevaluable` WARN (AD-15).
- **The OK finding** counts the specs read, the burn-down stories found and those judged `done`.

**Today's tree** (read-only `size_78_3.py` in the planning scratch folder, HEAD `61a9c63eeb`): 2099 tracked story specs.
Four name the page. One lists it in `context:`: warden Story 38.1, `done`, with an Audit table of 13 complete rows, so
it passes. The check would fail no spec on `main`.

**It blocks in CI, in ruling D1's shape.** A dedicated step after the hunk-survival step re-runs
`${{ steps.py.outputs.cmd }} -m pyforge.doctor.sources burn-down-audit`, and its exit code stands. It has no `if:`, no
`continue-on-error`, no path filter and no ledger-diff gate: a spec that turns `done` in any pull request is judged.

Why it blocks as D1's two sources do:

- D1 ("Block on all PRs") made the burn-down failure classes that a check can see into blocking steps.
- Same-session review is one of those classes. An advisory finding is exactly the "rule with no check" the row names.
- The check is deterministic and offline. It reads tracked files only, so a laptop and the runner agree.
- It fails nothing on `main` today, and `detectors-ci` gives it a local twin in `pr-preflight`.

D1 named two sources. A third step in its shape is the planner's call recorded with rulings D30 to D35 in section 1 of
the gap analysis (2026-11-30): this story's `burn-down-audit` step blocks in CI under D1. The step name says "ruling
D1" so that steward's meta-test pins it beside the other two.

The how-to must say what the check holds, or a reader cannot meet it. Step 7 gains three things: a burn-down story
spec names the page in its `context:`; the reviewer writes the audit into the spec's `## Audit` section, one table row
per failure class of the gap analysis's § 2 (Story 38.1's table is the model); and `burn-down-audit` fails a `done`
spec without it. The "How to tell it worked" table and step 8 name the check, and the page's `sources:` gain the new
module.

Ledger key: `78-3-a-burn-down-story-cannot-read-done-with-an-empty-audit`. Type / Effort / Deps: feature / M / 78.2
(same PR; both edit the Detectors workflow, its two blocking-step tests and the compiled skill). Flag:
`flag-exempt: detector-or-gate`.

### Living CAP citations

- spec-pyforge-doctor CAP-103, minted 2026-11-30 (a burn-down story reads `done` only after its independent audit is
  written); CAP-93 (an absent subject is the source's unevaluable WARN), realized with no text change. No AD moves:
  a new `Source` member under the existing source and registry decisions (AD-3, AD-15).
- The blocking step, `tests/scripts/test_detectors_blocking_steps.py` and steward's meta-test are steward's surface
  (steward Story 155.1): a co-governor memlog line on spec-pyforge-steward, with no steward CAP text change. The how-to
  and `docs/how-to/pause-ci.md` are steward's pages (owner `steward` in `docs/map.yaml`).

## Boundaries & Constraints

**Always:**
- Write the fixture cases first in the new package-half module `tests/unit/test_sources_burn_down_audit.py`. Run it
  before the source exists. It must fail (exit 2 at collection, as Story 77.2 recorded for its module), and the exit
  code goes in the Spec Change Log. The cases:
  - a `done` burn-down spec with no `## Audit` section (FAIL);
  - one with a header-only table (FAIL);
  - one with a row of empty or placeholder cells (FAIL);
  - one with one complete row (OK);
  - an `in-review` burn-down spec with no Audit (OK, not judged);
  - a `done` spec that names the page only in `surface:` (not a burn-down story);
  - a burn-down spec with unreadable frontmatter (FAIL);
  - a tree with no tracked story spec (the unevaluable WARN).
- Register the source everywhere Story 77.2 registered `hunk-survival`:
  - `tests/unit/test_models.py`, `tests/unit/test_sources_dispatch.py`, `tests/unit/test_sources_registry.py` and
    `tests/meta/test_source_independence.py`;
  - `test_sources_unmeasured.py`'s `DETECTORS_CI_NAMES` and `BORN_UNEVALUABLE_NAMES`;
  - `tests/scripts/test_detectors_doctor_sources.py`.
- Add the blocking step after the hunk-survival step in `.github/workflows/detectors.yml`, and extend the header's (3)
  paragraph (`:38-45`) to name the third source.
  - In steward's `tests/meta/test_detectors_blocking_steps.py`, add the command to `_BLOCKING` (`:26-29`). The order
    test (`:63-67`) then expects the three steps right after `ledger-regression`.
  - In `tests/scripts/test_detectors_blocking_steps.py`, add a case: a `git init` fixture tree holding one tracked,
    `done` burn-down spec with an empty Audit table makes the step's own command exit 2 naming `burn-down-audit`. Add
    the source to the green-on-this-branch parametrize (`:92-96`).
- Re-anchor the compiled doctor skill through the SKF tools: the new `Source` member moves the anchors after
  `models.py:409`, and the new import moves `main` in `sources/__main__.py`. It stays at the 0.1.8 export Story 78.2
  made, re-anchored, with `AGENTS.md`'s SKF block and `.claude/skills/.export-manifest.json` following, before scribe
  Story 43.1's cut.
- Re-read and amend, each with `verified:` moved to the day of the change:
  - `docs/how-to/run-a-deferral-burn-down.md`: steps 7 and 8, the "How to tell it worked" table and `sources:`;
  - `docs/how-to/run-and-understand-detectors.md`, line 32: the blocking steps now include `burn-down-audit`;
  - `docs/how-to/pause-ci.md`, line 95: the blocking steps a pause skips include `burn-down-audit`.
- Run `docs-detectors`, `docs-pixi-tasks` and `pyforge steward estate reconcile` after the `pixi.toml` edit.
- Close `DW-doctor-cursor-pilot-2026-11-30-4` in the commit that carries the source and its tests, with a `fixed:` line
  that Story 78.1's rules pass.
- Run both doctor suites before each commit, and read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never judge whether the audit ran in a fresh session. No file records that mechanically; the table's presence is the
  checkable part.
- Never judge a spec that names the page only in `surface:` or in its body.
- Never extend `story-status`: it reads Tier-3 feeds that no CI checkout has.
- Never write to a story spec, and never import a station package.
- Never list `docs/how-to/run-a-deferral-burn-down.md` in this spec's `context:`. That would make it a burn-down story
  under its own check.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

</intent-contract>

## Acceptance Criteria

**Given** a burn-down story can reach `done` with an empty `## Audit` section, `story-status` reads only gitignored feeds,
and no source reads a story spec's Audit
**When** a new Doctor source `burn-down-audit` reads every tracked story spec, treats a spec whose `context:` lists
`docs/how-to/run-a-deferral-burn-down.md` as a burn-down story, and fails one that reads `done` without an Audit table
holding a complete row, and a blocking Detectors step re-runs it
**Then** the fixture cases each reach their verdict, the step's own command exits 2 on a fixture tree holding such a
spec, and today's tree passes (warden Story 38.1, the one burn-down story, has 13 complete rows)
**And** the source is registered, dispatched, in the report schema, in `detectors-ci` as `burn-down-audit-check` and in
the contract, the how-to says what the check holds, and the doctor and steward suites exit 0

- **AC1: the fixture cases fail before and pass after.** Expected: exit 0 (and exit 2 at collection before the source
  exists, recorded).

  ```bash
  pixi run -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_burn_down_audit.py -q
  ```

- **AC2: today's tree passes, and the one burn-down story is judged.** Expected: exit 0. The source exits 0, with no
  FAIL and an OK finding that counts at least one `done` burn-down story judged.

  ```bash
  pixi run -e pyforge-guild python -c "import json,subprocess,sys; p=subprocess.run([sys.executable,'-m','pyforge.doctor.sources','burn-down-audit','--json'],capture_output=True,text=True); f=json.loads(p.stdout or 'null'); ok=p.returncode==0 and isinstance(f,list) and not any(x['status']=='fail' for x in f) and any(x['status']=='ok' and x['evidence'].get('judged',0)>=1 for x in f); sys.exit(0 if ok else 1)"
  ```

- **AC3: the task runs on this branch.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild burn-down-audit-check
  ```

- **AC4: the blocking step reds an empty audit and is green here.** Expected: exit 0 for each.

  ```bash
  pixi run -e pyforge-guild python -m pytest tests/scripts/test_detectors_blocking_steps.py -q
  pixi run -e pyforge-guild scripts-lib-test
  ```

- **AC5: steward's pin of the blocking steps holds.** Expected: exit 0 for each.

  ```bash
  pixi run -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_detectors_blocking_steps.py -q
  pixi run -e pyforge-steward pyforge-steward-live-test
  ```

- **AC6: the detectors registry carries it.** Expected: exit 0, and no `SKIPPED` line. It runs under `pyforge-doctor`,
  where the Detectors job runs it (`pyforge-doctor-aggregate-scripts-test`).

  ```bash
  pixi run --frozen -e pyforge-doctor python -m pytest tests/scripts/test_detectors_doctor_sources.py -q -rs
  ```

- **AC7: the codes are in the contract.** Expected: exit 0.

  ```bash
  python3 -c "import sys; t=open('_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/contract.md').read(); sys.exit(0 if all(c in t for c in ('burn-down-audit-check','burn-down-audit-unevaluable','sources/burn_down_audit.py')) else 1)"
  ```

- **AC8: the how-to says what the check holds, and the docs are current.** Expected: exit 0 for each.

  ```bash
  python3 -c "import sys; t=open('docs/how-to/run-a-deferral-burn-down.md').read(); sys.exit(0 if all(n in t for n in ('burn-down-audit','## Audit','context:')) else 1)"
  pixi run -e pyforge-guild docs-currency-check
  ```

- **AC9: the row is proved.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild pyforge steward preflight prove-row DW-doctor-cursor-pilot-2026-11-30-4 --station doctor
  ```

- **AC10: doctor's package suite passes.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-doctor pyforge-doctor-test
  ```

- **AC11: doctor's live-tree suite passes, the re-anchored skill included.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-doctor pyforge-doctor-live-test
  ```

- **AC12: lint and types pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild lint-types
  ```

## Binding

- Capabilities: spec-pyforge-doctor CAP-103 (minted 2026-11-30; FR-36 registered with it); CAP-93 (realized); no AD
  moves.
- Row: `DW-doctor-cursor-pilot-2026-11-30-4` (doctor's `deferred-work-ledger.md`), from warden Story 38.1's § Audit,
  finding D4.
- Dream: `docs/dreams/pyforge-doctor.md`, the 2026-11-30 entry on the Cursor pilot's audit.
- Rulings: D30 and D31 of 2026-11-30; D1 of 2026-11-29 (the blocking step's shape); D14 of 2026-11-29 (the how-to's run
  shape, whose step 7 this check holds). All are recorded in section 1 of the Tier-3 gap analysis
  `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`.
- Co-governor: spec-pyforge-steward, for the workflow step, the two blocking-step tests and steward's two how-to pages
  (memlog line, scoped stamp; no CAP text change).
- Epic: Epic 78. Ledger key: `78-3-a-burn-down-story-cannot-read-done-with-an-empty-audit`.
- Capability ledger: `pyforge-doctor:CAP-103` needs a row in `docs/foundry/capability-ledger.yaml`
  (`pyforge steward cutover plan --append`, mode `rebuild`), added in the planning commit with the CAP.
- Landing: branch `harness-parity-phase3`, one PR (D30); last of Epic 78.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a
  scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the Phase 3 planning commit of branch `harness-parity-phase3` from the station Dream's entry of
  that date and the rulings it names. Status `draft`; the ledger key reads `backlog`. Nothing is implemented.
  Today's tree, read-only at `61a9c63eeb`: 2099 tracked story specs; four name the how-to; one (warden 38.1) lists it in
  `context:` and passes with 13 complete Audit rows; no spec fails.
