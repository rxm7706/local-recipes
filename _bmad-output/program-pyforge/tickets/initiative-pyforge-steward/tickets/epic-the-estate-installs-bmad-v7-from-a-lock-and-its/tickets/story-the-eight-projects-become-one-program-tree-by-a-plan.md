---
title: '164.3: The eight projects become one program tree, by a tracked script and a verifier per station'
type: chore
ticket: 3
created: '2026-12-12'
status: done
story: 164-3-the-eight-projects-become-one-program-tree-by-a-tracked-script-and-a-verifier-per-station
spec: spec-pyforge-steward
difficulty: 'high'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-steward/tests/unit/test_bmad_v7_conversion.py", ".github/workflows/pyforge-station-tests.yml", "_bmad-output/projects/", "_bmad-output/program-pyforge/", "_bmad/custom/config.toml", "_bmad-output/PROJECTS.md"]
context:
  - docs/dreams/pyforge-steward.md
  - docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md
  - .agents/skills/bmod-method/migration-1.toml
  - _bmad/method/scripts/tickets.py
  - _bmad/method/scripts/frontmatter.py
warnings: []
deferred:
  - summary: no station-tests job fires on a change under the v7 program tree
    evidence: |-
      `.github/workflows/pyforge-station-tests.yml` gates every station job on `on.pull_request.paths` and `on.push.paths`, which name `_bmad-output/projects/**` but not `_bmad-output/program-pyforge/**`; after the conversion every story spec, plan and Spec folder lives under the program tree, so a change there runs no suite that reads it. Steward's trigger-map meta-test reds three rows on the converted tree for the same reason.
    location: .github/workflows/pyforge-station-tests.yml:74
    severity: medium
---

<intent-contract>

## Intent

Upstream's guide (`migration-1.toml` at `v7.2.1`) is written for an agent to follow by hand on one project, and it makes no program. The operator ruled that everything is converted, by a script, into one program with eight station initiatives and a ninth for the four governance Specs.

The program container and its `tickets.toml` are written by hand. The conversion itself is one commit holding only what the script writes.

Ledger key: `164-3-the-eight-projects-become-one-program-tree-by-a-tracked-script-and-a-verifier-per-station`. Type / Effort / Deps: chore / L / S-164.2 (done). Flag: none (a chore).

### Readings this Story makes

Eight are marked `operator = true`, assumed here and the operator's to confirm: J04 (a dependency on another station's
story is a `needs:` note), J07 (a Spec folder moves whole to the initiative's top level and keeps the initiative
ticket until Story 164.4), J10 (the tracked ledger is read for the sprint status), J13 (an epic covers its own Spec's
`CAP-n`, which Story 164.4 maps), J15 (the ledger row wins over a story spec's own status), J17 (an unstarted story
spec becomes a story file, ruling (ag)), J18 (a baseline is trustworthy only as 7 to 40 hex digits) and J22 (TEA's
`test_artifacts` names the program folder).

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-194: this Story builds the conversion, its verifier and the program tree. Works with STEWRD-CAP-146, with `spec-pyforge-marshal` and with `spec-pyforge-doctor`. No AD moves.

## Boundaries & Constraints

**Always:**
- Write each test first and show it red (on a stub, with the rule removed, or on a planted input); tests run on fixtures, never on the live store.
- The live store moves only as the output of the script, in one commit that holds nothing else, the exact command in its message.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never flip a ticket into or out of `blocked`; never relabel a story `built` or `done`.
- Never hand-edit an initiative ticket, a memlog, a ledger, `tickets.toml` or a Dream; never write `done`.
- Never change a file of the 164.12, 164.13 or scribe lanes; in `_bmad/custom/config.toml` change only `modules.tea.test_artifacts`.

## Acceptance Criteria

The Given / When / Then / And of Story 164.3 in `tickets.toml`.

**Commands (each verdict read from its exit code):**

- `pixi run --frozen -e pyforge-steward python -m pytest -q -p no:cacheprovider src/shared/packages/pyforge-steward/tests/unit/test_bmad_v7_conversion.py` exits 0; each case red first.
- `pixi run --frozen -e pyforge-steward python _bmad/method/scripts/tickets.py --project-root . status _bmad-output/program-pyforge` exits 0 with no problem.
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` and `pyforge-steward-live-test`, `pixi run --frozen -e pyforge-guild steward-share-tree-test`, `skill-lock-check` and `lint-types` exit 0.

</intent-contract>

## Binding

- Capability: spec-pyforge-steward STEWRD-CAP-194; FR-68; works with STEWRD-CAP-146, `spec-pyforge-marshal` and `spec-pyforge-doctor`; no AD moves.
- Epic: Epic 164, wave 2 of the execution branch; this Story's branch is `v7-w2-store`, cut from the wave's branch at `57b8643cb3`.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)'.
- Spec surface, ledger key, `tickets.toml` Status line and `done`: the lead session's, for the wave.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

Built on `v7-w2-store`. The conversion was measured on scratch clones and on this worktree, uncommitted; the
conversion commit is the script's output on the tree that holds this text.

- Warden, the rehearsal's station: 38 epics and 103 entries (rehearsal 37 and 101).
- **Verifier** (`--before` the commit before the conversion): exit 0 for every station, no finding. Each ledger
  key is one `ledger_key`; 93 entries have no story spec (atlas 2, doctor 18, herald 8, marshal 25, mason 2,
  scribe 13, steward 23, warden 2); 287 `needs:` notes equal the archived Deps (atlas 8, doctor 70, herald 44,
  marshal 41, mason 8, scribe 52, steward 58, warden 6); 1,025 plans listed with no trustworthy baseline; longest
  path 200 characters (bound 200). Superseded: steward 87.2 is `dropped`, listed with its ledger row `blocked`;
  atlas 10.5 and mason 5.4 are each one `done` ticket whose plan is the successor, both files named.
- **`tickets.py status`** on `_bmad-output/program-pyforge`: exit 0, no problem; the guild initiative is present
  and holds no epic.
- Every `location:` line of the eight deferral ledgers and of story `deferred:` entries is byte-identical.
- **Two runs differ in no byte**: three conversions of one input (two scratch clones, this worktree) wrote the
  same 4,216 files under `_bmad-output/` and `_bmad/custom/`, checksum for checksum.
- **Fixture tests**: `tests/unit/test_bmad_v7_conversion.py`, 32 cases in steward's live half; each was red
  first (30 failed against stub scripts; the cycle and path-bound cases against the converter before their fix).
- **Bar on the converted tree**: `steward-share-tree-test`, `skill-lock-check` and `lint-types` exit 0. No reader
  was repaired here. Each red file's owner, read from the Surface line and text of every Story of Epics 164 and 165
  (the fix session's reading; it replaces an earlier grouping under Stories 165.5 and 165.7):
  - unit half, `test_upgrade_native_path_spot_checks.py`: no Story names the file; Story 165.1's Surface takes its
    module, `upgrade.py`, whole with the upgrade tests (Stories 164.7, 164.13 and 165.2 name parts of it), and the
    failing case reads `install-matrix.md`, which Stories 164.6 and 165.3 name. Owner: Story 165.1.
  - `test_adoption_register.py`: Story 164.6's Surface names the file.
  - `test_cap_citations.py`: Story 165.5's Surface names the file (Story 165.13's too).
  - `test_capability_ledger_live.py`: no Story names the file; its modules `cutover_ledger.py` and
    `cutover_ledger_check.py` are on the Surfaces of Stories 165.5 and 165.7. Owner: Story 165.7, whose Surface
    also names `capability-ledger.yaml`.
  - `test_cutover_case_list.py`: no Story names the file, `case-list.md` or `launch-slice.md` (Stories 164.4 and
    165.7 name only the Spec folders). Owner: Story 165.11; no Story names it.
  - `test_fresh_clone_class_path.py`: no Story names the file or its module, `fresh_clone.py` (the two documents it
    reads, `install-class-playbook.md` and `install-matrix.md`, are on Story 165.3's Surface). Owner: Story 165.11;
    no Story names it.
  - `test_oracle_map.py`: Story 165.5's Surface names the file.
  - `test_provision_install_class_playbook.py`: no Story names the file; its module `provision.py` and the playbook
    are on Story 165.3's Surface. Owner: Story 165.3.
  - `test_public_contract.py`: the Surfaces of Stories 165.5 and 164.1 (the latter only if a verb gains a flag)
    name the file. Owner: Story 165.5.
  - `test_release_cadence_runbook.py`: no Story names the file or `release-cadence.md`. Owner: Story 165.11; no
    Story names it.
  - `test_sprint_ledger_query.py`: Story 165.5's Surface names the file.
  - `test_station_tests_trigger_map.py`: the Surfaces of Stories 164.9, 164.11 and 165.5 name the file; Story
    165.5's also names the workflow. Owner: Story 165.5 (see `deferred`).
  - `test_story_52_1_consume_sidecar.py`: no Story names the file; it reads `adoption-register.md` (Story 164.6) and
    imports `provision.py` (Story 165.3). Owner: Story 165.3.
  By the file's own name, six files are named and seven are not; by the file, its module or the document it
  checks, three are named by no Story.

### Fix session (lane `v7-w2-store-fix`, after the review sent the Story back)

Eight findings, one commit each, every new case shown red first; measured on a scratch clone of this branch, the
conversion run there and never on this worktree.

- **Frontmatter keys** (judgment J28): where upstream's `set_fields` loses a key, each multi-line entry is set aside
  as one line and its lines spliced back; a rewrite that still loses one refuses, naming file and keys, before
  anything moves. The verifier compares every story spec key (the ones changed on purpose listed in `ON_PURPOSE`).
  Marshal's 33.14 plan now keeps all its keys (`warnings` byte for byte); no plan or story file loses a key.
- **Path tokens** (J29): a token starts a word, never at a `/` nor right after `:` or `/`. Every rewrite logged on
  two conversions: the old token rewrote 8,963 tokens, the new 8,860; all 8,860 are rewritten identically by both,
  none by the new alone; the 103 the old alone rewrote are 101 tokens that began at a `/` inside a word (globs,
  URLs, template variables, `…/`, `<x>/`) and two revision paths (`origin/main:` and `97e0816ad2^:`). Wrong-shaped
  tokens after the fix: 0.
- On warden's real converted tree, five of the review's six plants now exit 1 (the byte flip, the cut PRD, the cut
  memlog, the dropped edge, the removed criteria); the changed deferral `status:` is not held, since a carry
  rewrites rows on purpose (J23) and records none.
- **Five uncaught mutants** (untrusted baseline kept, body `location:` rewritten, J15 inverted, kept keys shrunk,
  `fix` as `chore`): a steward fixture Story 2.4 holds each, and each mutant alone turns its case red.
- **`baseline_commit`** (J32): the guide's "recorded equivalent"; ten steward plans now carry it as
  `baseline_revision`, so 1,015 plans are listed with no trustworthy baseline (was 1,025).
- **Fixture tests**: 64 cases (was 32), exit 0.
- **Reviews and `done`, 2026-12-12 (the lead session).** One full review and one re-review, each on Sonnet and in a
  session separate from the two build sessions (operator rulings (bx) and (ce)). The full review, on `8621869194`,
  sent the Story back on eight findings; the fix session's commits answer them one by one (`0d4a66ab77` keys,
  `f375e54632` path tokens, `dd8878990c` a context that is no list, `40a024471d` Stories under another epic's heading,
  `7e8c8d4dc9` the baseline, `990c54c748` five mutants, `03fdc1916f` the verifier's content and `after` checks). The
  re-review, on `bcc3bfff2b`, passed with no finding that sends the Story back. Its findings are `deferred:` entries
  seven and eight. The lead session accepts judgments J28 to J32 as written, commits the conversion's output alone in
  the next commit after running the verifier itself, and records both on the Dream as its own decisions under operator
  ruling (cd). Merged into the wave's branch as `85f893cf19`.

## Spec Change Log

- 2026-12-12: `done`: the re-review passed on `bcc3bfff2b`; two `deferred:` entries added from it; written `done` by the lead session after the merge into the wave's branch (`85f893cf19`).

## Criteria (Story 164.3)

As an operator who ruled that everything is converted and that the conversion is scripted,
I want one tracked, tested script that applies upstream's guide to all eight projects, its judgments listed once, and a verifier that judges each station,
So that the store is one program, with eight station initiatives and a ninth for the four governance Specs, and a rerun gives the same tree.


## Covers

The entry covers `STEWRD-REQ-67` (FR-68).
