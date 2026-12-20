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
surface: ["scripts/bmad_v7_convert.py", "scripts/bmad_v7_verify.py", "docs/governance/bmad-v7-conversion-judgments.toml", "src/shared/packages/pyforge-steward/tests/unit/test_bmad_v7_conversion.py", ".github/workflows/pyforge-station-tests.yml", "_bmad-output/projects/", "_bmad-output/program-pyforge/", "_bmad/custom/config.toml", "_bmad-output/PROJECTS.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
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
  - summary: a Deps field that opens with a dash and names another station's story in prose gives no `needs:` note
    evidence: |-
      `scripts/bmad_v7_convert.py` reads a Deps field under marshal's grammar, and its `NO_DEP` pattern matches a field that opens with `—`, so `parse_deps` returns no dependency and the prose after the dash is never read; `scripts/bmad_v7_verify.py` mirrors the pattern, so it expects none either. Counted on this branch's v6 tree with the converter's own `parse_epics`, `DEP` and `FOREIGN_LEAD`: 33 Stories (atlas 3, doctor 4, herald 5, marshal 10, scribe 6, steward 1, warden 4) write a field such as `— (cross-station: steward:S-32.1)`, and their entries carry no `needs:` note. The review counted about 39.
    location: scripts/bmad_v7_convert.py:91
    severity: medium
  - summary: the rewriter rewrites a store path whose old target did not exist and whose new one does not either
    evidence: |-
      `scripts/bmad_v7_convert.py` rewrites a token that starts with `_bmad-output/projects/` through `map_store` alone, with no check that its old target existed. On a scratch clone, 809 of the 7,913 rewritten store-path tokens (298 distinct references; `.../specs/spec-conda-forge-expert-rebuild/campaign-state.yaml` 49 times) name a file absent before the conversion and absent after it, so each dead reference becomes another dead reference.
    location: scripts/bmad_v7_convert.py:1007
    severity: low
  - summary: five document folders are cut at the path bound, four of them mid-word
    evidence: |-
      `scripts/bmad_v7_convert.py` `fit` cuts a document folder's name, keeping a trailing date, so that its main file stays within `MAX_PATH` (200). On a scratch clone it cut atlas `domain-dependency-intelligence-ecosystem-observability-r-2026-07-25` and `technical-atlas-post-ship-debt-and-cross-station-integra-2026-08-08`, marshal `technical-agentic-sdlc-kedro-migration-execution-resear-2026-07-16`, mason `domain-regulated-enterprise-airgap-ai-deck-market-resear-2026-07-25`, and steward `technical-bmad-suite-lifecycle-agent-knowledge-surface-2026-09-12` (at a word boundary). The names stay as they are: lanes already built on a provisional conversion name them.
    location: scripts/bmad_v7_convert.py:338
    severity: low
  - summary: the conversion's output depends on files outside the store, so it must run on a full checkout
    evidence: |-
      `scripts/bmad_v7_convert.py` `existed` decides whether a relative path outside the v6 planning folders is rewritten by `(root / p).exists()`, and the script also rewrites `_bmad-output/PROJECTS.md` and `_bmad/custom/config.toml`; on a sparse or partial checkout the same store converts to a different tree.
    location: scripts/bmad_v7_convert.py:979
    severity: low
  - summary: a glob over a v6 folder whose files went to several homes is rewritten to one of them
    evidence: |-
      `scripts/bmad_v7_convert.py` `map_store` maps a folder prefix through `dir_map`, so the path part of a glob such as `_bmad-output/projects/pyforge-steward/planning-artifacts/specs/**` becomes `.../initiative-pyforge-steward/archive-v6/specs/**`, though the Spec folders went to the initiative's top level and the plans to `tickets/`. On a scratch clone 441 changed words carry such a glob (four stations' `specs/**` became `archive-v6/specs/**`, the other four's stayed `specs/**`). A glob over a folder the conversion split has no one new prefix.
    location: scripts/bmad_v7_convert.py:971
    severity: low
  - summary: >-
      A relative path that starts with `../` is kept as written when its file moves one folder deeper, so it no
      longer resolves.
    evidence: |-
      2026-12-12, the re-review of Story 164.3. The rewriter adds the project-root reading only for a path that
      does not start with `./` or `../` (line 1016), and a relative path is rewritten only when its old target is
      among the moved files. The re-review counted the tokens whose v6 target existed and whose kept text no
      longer resolves: 16 in 4 files that are no Spec's: 10 in marshal's `architecture.md`, whose home is one
      folder deeper (`architecture-pyforge-marshal/architecture-pyforge-marshal.md`), and 6 in three plans (the
      v6 story specs 27.4 and 33.2 and the dispatch-provisioning deferred-work spec). 61 more sit in 18 files of
      Spec folders, which move byte for byte by design. No gate reads these links. The ten in marshal's
      architecture document are relinked by the lead session when wave 2's lanes are integrated; the six in plans
      close with Story 165.4, whose guard names every reference to a planning path.
    location: scripts/bmad_v7_convert.py:1016
    severity: low
  - summary: >-
      The verifier does not catch a path swapped for another path in a plan's body or a repeated nested key in a
      document that is no plan, and it does not compare a plan's `type`, `ticket` and `status` with what the
      conversion should write.
    evidence: |-
      2026-12-12, the re-review of Story 164.3, by planted defects on a converted tree. Exit 0 on: the status of a
      deferral row changed (the ledger is exempt on purpose: a carry rewrites rows, J23); a path in a plan's body
      replaced by another path (the comparison lets any path stand for any path); a nested key line repeated in
      the frontmatter of a document that is no plan. The keys the conversion sets on purpose are listed in
      `ON_PURPOSE` (line 79) and their values are compared only by the fixture module. `add_missing`
      (`scripts/bmad_v7_convert.py` line 913) still writes through `FM.set_fields` directly; the re-review found
      no shape in which an add alone loses a key. Closes when the conversion has run for the last time (the
      cutover, Story 165.9) and the two scripts retire, or when a case holds each.
    location: scripts/bmad_v7_verify.py:79
    severity: low
---

<intent-contract>

## Intent

**Problem:** the estate's planning store is eight v6 projects under `_bmad-output/projects/<station>/planning-artifacts/`, and v7 reads a ticket tree. Upstream's guide (`migration-1.toml` at `v7.2.1`) is written for an agent to follow by hand on one project, and it makes no program. The operator ruled that everything is converted, by a script, into one program with eight station initiatives and a ninth for the four governance Specs.

**Approach:** a tracked script (`scripts/bmad_v7_convert.py`) converts each project straight to `_bmad-output/program-pyforge/tickets/initiative-pyforge-<station>/` under the guide's rules, each place it decides what the guide leaves open tagged `JUDGMENT J<nn>` and listed once in the judgments companion (`docs/governance/bmad-v7-conversion-judgments.toml`) with the line that fixes it. A verifier (`scripts/bmad_v7_verify.py`) judges each station against its archived `epics.md` and ledger and the tree before the conversion. The program container and its `tickets.toml` are written by hand. The conversion itself is one commit holding only what the script writes.

Ledger key: `164-3-the-eight-projects-become-one-program-tree-by-a-tracked-script-and-a-verifier-per-station`. Type / Effort / Deps: chore / L / S-164.2 (done). Flag: none (a chore).

### Readings this Story makes

Every place the script decides what upstream's guide leaves open carries `JUDGMENT J<nn>` and is listed once,
with its line, in `docs/governance/bmad-v7-conversion-judgments.toml` (32 judgments; a unit test holds tag and
line in step). Eight are marked `operator = true`, assumed here and the operator's to confirm: J04 (a dependency
on another station's story is a `needs:` note), J07 (a Spec folder moves whole to the initiative's top level and
keeps `SPEC.md` until Story 164.4), J10 (the tracked ledger is read for the sprint status), J13 (an epic covers
its own Spec's `CAP-n`, which Story 164.4 maps), J15 (the ledger row wins over a story spec's own status), J17
(an unstarted story spec becomes a story file, ruling (ag)), J18 (a baseline is trustworthy only as 7 to 40 hex
digits) and J22 (TEA's `test_artifacts` names the program folder).

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-194: this Story builds the conversion, its verifier and the program tree. Works with STEWRD-CAP-146, with `spec-pyforge-marshal` and with `spec-pyforge-doctor`. No AD moves.

## Boundaries & Constraints

**Always:**
- Write each test first and show it red (on a stub, with the rule removed, or on a planted input); tests run on fixtures, never on the live store.
- The live store moves only as the output of the script, in one commit that holds nothing else, the exact command in its message.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never flip a ticket into or out of `blocked`; never relabel a story `built` or `done`.
- Never hand-edit a `SPEC.md`, a memlog, a ledger, `epics.md` or a Dream; never write `done`.
- Never change a file of the 164.12, 164.13 or scribe lanes; in `_bmad/custom/config.toml` change only `modules.tea.test_artifacts`.

## Acceptance Criteria

The Given / When / Then / And of Story 164.3 in `epics.md`.

**Commands (each verdict read from its exit code):**

- `pixi run --frozen -e pyforge-steward python -m pytest -q -p no:cacheprovider src/shared/packages/pyforge-steward/tests/unit/test_bmad_v7_conversion.py` exits 0; each case red first.
- `pixi run --frozen -e pyforge-steward python scripts/bmad_v7_convert.py --root .` converts; a second run on a copy of the same input differs in no byte.
- `pixi run --frozen -e pyforge-steward python scripts/bmad_v7_verify.py --root . --before <the commit before the conversion>` exits 0 for each station.
- `pixi run --frozen -e pyforge-steward python _bmad/method/scripts/tickets.py --project-root . status _bmad-output/program-pyforge` exits 0 with no problem.
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` and `pyforge-steward-live-test`, `pixi run --frozen -e pyforge-guild steward-share-tree-test`, `skill-lock-check` and `lint-types` exit 0.

</intent-contract>

## Binding

- Capability: spec-pyforge-steward STEWRD-CAP-194; FR-68; works with STEWRD-CAP-146, `spec-pyforge-marshal` and `spec-pyforge-doctor`; no AD moves.
- Epic: Epic 164, wave 2 of the execution branch; this Story's branch is `v7-w2-store`, cut from the wave's branch at `57b8643cb3`.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)'.
- Spec surface, ledger key, `epics.md` Status line and `done`: the lead session's, for the wave.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

Built on `v7-w2-store`. The conversion was measured on scratch clones and on this worktree, uncommitted; the
conversion commit is the script's output on the tree that holds this text.

- **Counts read again at `57b8643cb3`** (the Given's were at `b346fe314a`): 655 epics and 2,272 stories (Given
  640 and 2,170); 2,272 ledger story keys; 2,801 tracked files under the eight `planning-artifacts/` folders.
  Warden, the rehearsal's station: 38 epics and 103 entries (rehearsal 37 and 101).
- **Verifier** (`--before` the commit before the conversion): exit 0 for every station, no finding. Each ledger
  key is one `v6_key`; 93 entries have no story spec (atlas 2, doctor 18, herald 8, marshal 25, mason 2,
  scribe 13, steward 23, warden 2); 287 `needs:` notes equal the archived Deps (atlas 8, doctor 70, herald 44,
  marshal 41, mason 8, scribe 52, steward 58, warden 6); 1,025 plans listed with no trustworthy baseline; longest
  path 200 characters (bound 200). Superseded: steward 87.2 is `dropped`, listed with its ledger row `blocked`;
  atlas 10.5 and mason 5.4 are each one `done` ticket whose plan is the successor, both files named.
- **`tickets.py status`** on `_bmad-output/program-pyforge`: exit 0, no problem; the guild initiative is present
  and holds no epic.
- **Planted failures on the real converted tree** (warden): a missing entry, a duplicate key, a changed status, a
  rewritten deferral `location:` and a line left under the v6 path each exit 1 naming station and key; restored,
  exit 0. Every `location:` line of the eight deferral ledgers and of story `deferred:` entries is byte-identical.
- **Two runs differ in no byte**: three conversions of one input (two scratch clones, this worktree) wrote the
  same 4,216 files under `_bmad-output/` and `_bmad/custom/`, checksum for checksum.
- **Carry**: on the real converted tree, a changed deferral `status:`, an added deferral row and two memlog lines
  (`Surface reconcile`, `Story N.M landed`) placed under the v6 path were carried into the initiative's ledger and
  Spec memlog, nothing was left under the v6 path, and the verifier exited 0.
- **Fixture tests**: `tests/unit/test_bmad_v7_conversion.py`, 32 cases in steward's live half; each was red
  first (30 failed against stub scripts; the cycle and path-bound cases against the converter before their fix).
- **Bar on the converted tree**: `steward-share-tree-test`, `skill-lock-check` and `lint-types` exit 0. Both halves
  of steward's suite are red where a reader names a v6 path, as the Story's *And* expects. No reader was repaired
  here. Each red file's owner, read from the Surface line and text of every Story of Epics 164 and 165 (the fix
  session's reading; it replaces an earlier grouping under Stories 165.5 and 165.7):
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
- **The verifier reads content**: byte for byte for what moves unchanged, a memlog's v6 bytes as its start, any
  other text file line by line but a rewritten path, a plan's body and criteria, and each entry's `after` against
  the archived own-station Deps. On warden's real converted tree, five of the review's six plants now exit 1 (the
  byte flip, the cut PRD, the cut memlog, the dropped edge, the removed criteria); the changed deferral `status:` is
  not held, since a carry rewrites rows on purpose (J23) and records none.
- **A context that is no list** (J30): kept as `v6_context` (the 8 steward specs 46.5, 46.6, 46.9 and 47.1 to
  47.5; no doctor spec reads one at this base, where the review counted one). `tickets.py trace` exits 0 on all
  eight initiatives.
- **Five uncaught mutants** (untrusted baseline kept, body `location:` rewritten, J15 inverted, kept keys shrunk,
  `fix` as `chore`): a steward fixture Story 2.4 holds each, and each mutant alone turns its case red.
- **Stories under another epic's heading** (J31): the six entries of steward's v6 Stories 12.4 to 12.9 under Epic
  15 carry `v6 Story 12.x sits under v6 Epic 15`.
- **`baseline_commit`** (J32): the guide's "recorded equivalent"; ten steward plans now carry it as
  `baseline_revision`, so 1,015 plans are listed with no trustworthy baseline (was 1,025).
- **Counts on the clone**: 655 epics, 2,272 entries (one per ledger story key), 2,801 v6 files, longest path 200
  (bound 200), 287 `needs:` notes, 93 entries with no story spec, as before the fixes; every station verifies with
  exit 0 and no finding; `tickets.py status` on the program exits 0 with no problem.
- **Fixture tests**: 64 cases (was 32), exit 0.
- **Reviews and `done`, 2026-12-12 (the lead session).** One full review and one re-review, each on Sonnet and
  in a session separate from the two build sessions (operator rulings (bx) and (ce)). The full review, on
  `8621869194`, sent the Story back on eight findings; the fix session's commits answer them one by one
  (`0d4a66ab77` keys, `f375e54632` path tokens, `dd8878990c` a context that is no list, `40a024471d` Stories under
  another epic's heading, `7e8c8d4dc9` the baseline, `990c54c748` five mutants, `03fdc1916f` the verifier's
  content and `after` checks). The re-review, on `bcc3bfff2b`, passed with no finding that sends the Story back.
  By its own measures: a parser that rejects a repeated key read 2,179 story specs against their plan or story
  files and found no key lost; a word diff of every converted file against its v6 source found 10,057 changed
  words and none shaped like damage; the verifier exits 0 for each of the eight stations and 1 on nine planted
  defects; `tickets.py trace` exits 0 on all eight initiatives and `tickets.py status` on the program exits 0;
  a second conversion under another hash seed writes the same tree; all twelve mutants die against the 64 cases;
  the unit half of steward's suite exits 0 and the live half fails one id, `test_every_steward_test_module_is_named`,
  which this close repairs with the oracle-map row for STEWRD-CAP-194; `lint-types` exits 0. Its findings are `deferred:`
  entries seven and eight. The lead session accepts judgments J28 to J32 as written, commits the conversion's
  output alone in the next commit after running the verifier itself, and records both on the Dream as its own
  decisions under operator ruling (cd). Merged into the wave's branch as `85f893cf19`.

## Spec Change Log

- 2026-12-12: the fix session took the review's eight findings (J28 to J32 added, the verifier's content and
  `after` checks, a context kept as `v6_context`, five mutant cases), recorded five deferrals and each red test's
  owner, and moved the status back to `in-review`.
- 2026-12-12: `done`: the re-review passed on `bcc3bfff2b`; two `deferred:` entries added from it; written `done` by the lead session after the merge into the wave's branch (`85f893cf19`).

## Criteria from v6 epics.md (Story 164.3)

As an operator who ruled that everything is converted and that the conversion is scripted,
I want one tracked, tested script that applies upstream's guide to all eight projects, its judgments listed once, and a verifier that judges each station,
So that the store is one program, with eight station initiatives and a ninth for the four governance Specs, and a rerun gives the same tree.

**Type:** chore • **Effort:** L • **Deps:** S-164.2 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-194; FR-68; works with spec-pyforge-steward STEWRD-CAP-146, with `spec-pyforge-marshal` and with `spec-pyforge-doctor`; no AD moves
**Flag:** none (`type: chore`; the flag rule binds `type: feature` only)
**Surface:** `_bmad-output/projects/` (the eight `planning-artifacts/` folders, moved), `_bmad-output/program-pyforge/` (new: `program-pyforge.md`, `tickets/tickets.toml`, eight `tickets/initiative-pyforge-<station>/` trees, each with its `archive-v6/`, and `tickets/initiative-pyforge-guild/` with its initiative ticket, which Story 164.10 fills), `_bmad/custom/config.toml` (`modules.tea.test_artifacts`), the conversion script, its verifier, their tests and the judgments companion (new; their homes are this Story's to name and fit the foundry target tree), `_bmad-output/PROJECTS.md` (where its text names a moved path)
**Given** the store holds eight projects under `_bmad-output/projects/`, 640 numbered epics and 2,170 numbered stories at `b346fe314a` (counted again at build); no step or script of upstream's makes a program, and moving an initiative under one after its migration took 766 path rewrites; followed by hand, the guide has an agent read about 39 MB; the rehearsal's script (about 1,000 lines, each judgment tagged) converted warden whole: 37 epics, 101 entries, 101 plans, every ledger key present once, 55 plans with no `baseline_revision`, 2 paths broken by the move; the story files sit in the planning folder's `specs/`, where the guide does not look; the gitignored Tier-3 feed is absent from a clone, so the tracked ledger is read in its place; and three story specs carry `status: superseded` (atlas 10.5, mason 5.4, steward 87.2), which is not a v7 status and not a ledger status either: their ledger rows read `done`, `done` and `blocked`; atlas's and mason's each name a successor under the same Story key (`superseded_by:`, a second story spec of that Story), and each successor reads `done`, while steward's names none (read on 2026-12-10; read again at build)
**When** a hand-written program container and its `tickets.toml` name nine initiatives, the eight stations' and `initiative-pyforge-guild` for the four governance Specs (operator rulings 2026-12-07 (ah): 'Move into the store now' and (ai): 'A ninth initiative (Recommended)'; the name confirmed by (bf): 'Confirm all seven (Recommended)'), the script converts each project straight to `program-pyforge/tickets/initiative-pyforge-<station>` under the guide's rules, each judgment is listed in the companion with the line that fixes it, a Story key whose only story spec reads `status: superseded` becomes a `dropped` ticket (operator ruling 2026-12-07 (af): 'To `dropped` (Recommended)', whose question names the story specs) whose entry names the Story that superseded it and the status its ledger row held, a key whose superseded story spec names a successor (`superseded_by:`) becomes one ticket that takes the successor's status and the successor's file as its plan, with the superseded file named on its entry and kept as history and not as a ticket of its own (operator ruling 2026-12-10 (bm): 'Successor's status (Recommended)', which narrows (af) to a superseded story spec with no successor; that the key is one ticket with the successor's plan, and the Story numbers and the count, are the choice's text, the session's, and the Story counts them again at build), the script reading `superseded` and `superseded_by` from the story spec's frontmatter and never from the ledger row, each dependency on another station's story becomes one note on its entry (`needs: <station>:<epic>.<entry>`, since v7 cannot write it as `after`; a listed judgment, assumed and the operator's to confirm), and a verifier judges each station against its archived `epics.md` and ledger
**Then** `tickets.py status` on the program exits 0 and reports no problem, with the guild initiative present and holding no epic; for each of the eight stations the verifier exits 0 when the `epic` tables in `tickets.toml` equal the `## Epic` headings of the archived `epics.md`, the entries equal its `### Story` headings, every ledger story key appears exactly once as a `v6_key`, each ticket's state equals its ledger status under the guide's status map (a `blocked` story stays `blocked`, and nothing is relabelled `built` or `done`; the one exception is a ticket whose only story spec read `superseded`, which is `dropped` whatever its ledger row held, and the verifier lists each with that row's status: one when read on 2026-12-10, steward 87.2, whose row reads `blocked`; a key whose superseded story spec named a successor is no exception, since its ticket takes the successor's status, and the verifier lists each with both files and fails when that status differs from the ledger row's: two on that day, atlas 10.5 and mason 5.4, both `done`), every plan parses under v7's frontmatter reader and every file of the v6 planning folder has a home; it exits 1, naming station and key, on a planted missing entry, a planted duplicate key and a planted changed status; a fixture key whose only story spec reads `superseded` converts to `dropped` and is listed with its ledger row's status; a fixture key with a superseded story spec and a successor that reads `done`, over a ledger row `done`, converts to one `done` ticket whose plan is the successor's and whose entry names the superseded file, and is listed; a planted `superseded_by:` that names no story spec of its Story fails; it counts one `needs:` note for each dependency on another station's story in the archived `epics.md`; every `location:` line of each deferral ledger and every `deferred:` location of each story reads byte for byte as before the conversion, since doctor fingerprints a deferral by its summary and its location (`harvest_fingerprint` in `pyforge.doctor.sources.chain`), and the verifier exits 1 on a planted rewritten `location:`; a fixture merge of `main` made after the conversion, bringing the lines Story 164.8's freeze check allows (an added deferred-work row, a changed deferred-work `status:`, a `Surface reconcile` line, a `Story N.M landed` line) under a v6 planning path, ends with each line in the converted tree at its initiative's deferred-work ledger or memlog and nothing left under the v6 path, and the verifier exits 1 on a planted line left behind; two runs of the script on one input differ in no byte
**And** the script and the verifier have tests in a station suite that run on fixtures, never on the live store; an unstarted ticket declares its `surface` and `difficulty` in its story file's frontmatter (operator ruling 2026-12-07 (ag): 'Story file frontmatter (Recommended)'), so for each story spec the guide counts as unstarted the script writes a story file with those keys and the flag block and does not fold that file into its entry, a listed deviation from the guide's default (this plan's reading of the text under (ag), which names the flag block); a story that has started or finished keeps the three in its plan's frontmatter (a listed judgment, assumed); a Story of `epics.md` that never had a story spec becomes an entry with no story file, takes one when it is specced, and is counted by the verifier; a planted story file or plan that has lost its `surface` fails; an entry's `v6_key` is written by the script, since upstream's `tickets.py` neither writes nor reads it; the script and the verifier hold the store's path constants themselves and are named exemptions of marshal's guard on those literals, because marshal's Story 139.1 depends on this Story and not the other way; a plan with no trustworthy `baseline_revision` is listed and given none, here or in any later Story: the field is kept only when the record holds a trustworthy one, and a missing one is listed, never inferred (v7's migration rule, the plan's reading of operator ruling 2026-12-07 (an): 'Rewrite until clean'; `spec-pyforge-steward` STEWRD-CAP-200 states it once); the companion states a bound on the longest path of the store, below what Windows allows, and the verifier fails above it; what the guide leaves in place (`PROJECTS.md`, each project's `README.md` and `.bmad-config.toml`, `brainstorming/`, `policy-defaults.toml`, `harness-profiles/`) is listed with an owner; the Spec folders move with their project and are folded by Story 164.4, and the four governance Spec folders stay under `docs/governance/` until Story 164.10 folds them; from this Story until the other Stories of the move land, every detector and generator that reads `epics.md`, the ledger or a story spec is red or cannot measure, and Stories 165.4 to 165.6, marshal's Stories 139.6, 139.14 and 139.19 and doctor's Epic 83 name them; by ruling (p) the Story is done when both halves of steward's suite pass in `pyforge-steward` and the verifier exits 0 for each station, and the lanes it leaves red are those just named, each in its evidence with the Story named to repair it
**Status:** done (released by the operator on 2026-12-11; built and reviewed in separate sessions on 2026-12-12, and written `done` by the lead session in wave 2's pull request)

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-67` (FR-68). Restored on the evidence of `archive-v6/epics.md` line 11752, the archived Story 164.3's `**FR/AD:**` field: spec-pyforge-steward CAP-194; FR-68; works with spec-pyforge-steward CAP-146, with `spec-pyforge-marshal` and with `spec-pyforge-doctor`; n
