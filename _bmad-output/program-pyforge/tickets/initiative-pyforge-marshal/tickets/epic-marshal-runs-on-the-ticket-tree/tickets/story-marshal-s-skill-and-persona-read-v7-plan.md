---
title: "139.20: marshal's skill and persona read v7"
type: chore
ticket: 20
created: '2026-12-16'
status: done
story: 139-20-marshal-s-skill-and-persona-read-v7
spec: spec-pyforge-marshal
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: [".agents/skills/pyforge-marshal/0.1.5/pyforge-marshal/SKILL.md", ".agents/skills/pyforge-marshal/0.1.5/pyforge-marshal/references/full-cli-contracts.md", ".agents/skills/pyforge-marshal/0.1.5/pyforge-marshal/references/full-api-reference.md", ".agents/skills/pyforge-marshal/0.1.5/pyforge-marshal/metadata.json", ".agents/skills/pyforge-marshal/0.1.5/pyforge-marshal/provenance-map.json", ".agents/skills/pyforge-marshal/0.1.5/pyforge-marshal/context-snippet.md", ".agents/skills/pyforge-marshal/active", ".agents/skills/pyforge-marshal/skill-brief.yaml", ".agents/skills/.export-manifest.json", ".agents/skills/bmad-agent-marshal/SKILL.md", ".agents/skills/bmad-agent-marshal/customize.toml", ".agents/skills/bmad-agent-marshal/transcripts/marshal-status-e2e.json", ".agents/skills/bmad-agent-marshal/transcripts/marshal-watch-e2e.json", ".agents/skills/marshal-run-watch/SKILL.md", "AGENTS.md", "scripts/v6_planning_path_baseline.toml", "src/shared/packages/pyforge-marshal/README.md", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/verdict.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/findings.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/context_bundle.py", "src/shared/packages/pyforge-marshal/tests/meta/test_station_persona.py", "src/shared/packages/pyforge-marshal/tests/meta/test_skf_domain_skill.py", "src/shared/packages/pyforge-marshal/tests/meta/test_skill_follows_the_v7_store.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/contract.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-scribe-skill-and-persona-are-rebuilt-on-the-plan.md
  - docs/dreams/pyforge-marshal.md
warnings: []
deferred:
  - summary: >-
      Marshal's group of the `v6_planning_path_baseline.toml` is not empty after this Story: 130 rows carry no reason,
      each a code or test file of another Story of Epic 139, so the Then's "no baseline entry in marshal's lane, or each
      one left carrying its reason" holds for the skill, the brief, the persona, the run-watch skill and their tests only.
    evidence: |-
      2026-12-18. Before this Story the group held 160 rows, 2 with a reason; after it holds 154 rows, 24 with a reason
      and 130 without (the lane's five rows the first build pruned, the README row and the skill test's row removed, the
      0.1.5 snippet's row added). The 130 rows are 50 files that name a v6 store path only, 13 that name a skill path under
      a harness folder only (the adapter projection's own domain, among them), and 67 that name the story feed, `epics.md`,
      a removed `_bmad/` file or a store `SPEC.md` besides: 804 references. The per-file kinds are in the build session's
      scratch (`marshal-guard-kinds.json`). A reason for each needs the file read; this Story's And ("the last Story to touch a
      v6 path") cannot be met by it. 2026-12-18, the separate review of this Story measured the same 130 files and none of
      them in this Story's Surface or diff; a decision of the lead session the same day (under the operator's standing word
      'Pre-approve, keep final gate (Recommended)'; not the operator's words) amends the Then to the rows of this Story's
      own files and makes this deferral the v6-path sweep's, its owner.
    location: scripts/v6_planning_path_baseline.toml:196
    severity: medium
  - summary: >-
      Skill Forge's config makes the managed section of `AGENTS.md` name every station skill's root through the harness
      link, so marshal's `root:` line reads `.claude/skills/pyforge-marshal/` after the export, not the real folder.
    evidence: |-
      2026-12-18. `_bmad/skf/config.yaml` sets `snippet_skill_root_override: .claude/skills/`; the export of
      pyforge-marshal 0.1.5 wrote `|[pyforge-marshal v0.1.5]|root: .claude/skills/pyforge-marshal/` into the managed section and
      into `0.1.5/pyforge-marshal/context-snippet.md`, as the scribe, herald, steward, atlas, mason and warden rebuilds did. The
      config is steward's file. Closes when steward changes the override to `.agents/skills/` and each station's skill is exported
      again.
    location: _bmad/skf/config.yaml:21
    severity: low
  - summary: >-
      `adapters/scribe_cli.py` still words the derived-context degradation as "today's compile-on-hunch behavior", in its module
      docstring and in four runtime reason strings, one of them pinned by a unit test.
    evidence: |-
      2026-12-18. DW-marshal-139-13-7 named `adapters/scribe_cli.py:22` and `:194` among the prose the lead session gave to this
      Story. The comments and docstrings of `core/verdict.py`, `core/findings.py` and `core/context_bundle.py` are corrected
      here (comment-only, no line count moves). `scribe_cli.py:194, :207, :221` and `:233` are the REASON text a degraded
      `ScribeRefreshOutcome` carries, and `tests/unit/test_scribe_cli.py:127` asserts the phrase; a change is a behavior and
      a test change, and since Story 139.13 `marshal context refresh` starts no scribe refresh, so the seam has no caller left.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/scribe_cli.py:194
    severity: low
  - summary: >-
      The source's own help names a v6 place: `marshal watch --fleet` says it takes a snapshot of every project under
      `_bmad-output/projects/*/`.
    evidence: |-
      2026-12-18. `marshal watch --help` prints "Compact snapshot of every project under _bmad-output/projects/*/" for `--fleet`;
      the code is `cli/watch.py`, outside the compiled skill's scope and outside this Story's surface. The run-watch skill
      this verb ports names the station initiatives of the ticket tree.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/watch.py
    severity: low
  - summary: >-
      The generated snippet names no gotcha for the park, and the Full API Reference does not mark `run_spin`, `run_resume`
      and `run_attach` as parked.
    evidence: |-
      2026-12-18. `context-snippet.md` carries "run from repo root under -e pyforge-guild; challenge is a paid session behind
      egm_* switches" (the gotchas the export resolved from the skill): an agent that reads only AGENTS.md's Skill Forge row
      is not told that `factory spin`, `attach` and `resume` refuse with MRS-SPIN-019. The listing's first sentences are the
      source docstrings, which do not say it. Both are generated: the next export or a docstring change closes them.
    location: .agents/skills/pyforge-marshal/0.1.5/pyforge-marshal/context-snippet.md:3
    severity: low
  - summary: >-
      The skill test's `[SRC]` citation check holds only that a cited file exists and the cited lines are in range,
      not that the lines say what the sentence cites.
    evidence: |-
      2026-12-18, the separate review of Story 139.20; the owner is marshal's next skill Story, the same gap scribe
      Story 44.11's review named. `src_citation_problems` checks file and line bounds; the reviewer read about 45 of the
      50 `[SRC]` ranges by eye, and each lands on what its sentence cites.
    location: src/shared/packages/pyforge-marshal/tests/meta/test_skill_follows_the_v7_store.py:109
    severity: low
  - summary: >-
      No test holds the verbs and flags of the skill's Quick Start table and of `references/full-cli-contracts.md`
      against the live `marshal` CLI, so a renamed flag in the skill's text goes unseen.
    evidence: |-
      2026-12-18, the separate review of Story 139.20; the owner is marshal's next skill Story. The reviewer checked the
      39 verb paths the skill and its references name against `--help` (each exits 0) and the flags of 72 command
      strings against each verb's live help: 0 misses.
    location: src/shared/packages/pyforge-marshal/tests/meta/test_skill_follows_the_v7_store.py:1
    severity: low
  - summary: >-
      `test_marshal_skills_are_linked_from_the_harness_folder` reads only `.claude/skills`; the link under
      `.devin/skills/pyforge-marshal` is held by `scripts/skill_lock_check.py`, not by marshal's suite.
    evidence: |-
      2026-12-18, the separate review of Story 139.20; the owner is marshal's next skill Story. `skill_lock_check.py`
      exits 0, its links resolve, and `ls -L` reads SKILL.md through the Devin link.
    location: src/shared/packages/pyforge-marshal/tests/meta/test_station_persona.py:385
    severity: low
---

<intent-contract>

## Intent

**Problem:** the compiled skill 0.1.4 cited the station contract at its v6 path, described `factory spin` as a detached
bmad-loop launch, `marshal status --reconcile-ledger` against the v6 ledger twin, the active-project marker as the seed's
fallback, challenge slices of a `SPEC.md` or `epics.md`, and `resolve` writing memlog lines, listed six signatures without
`idmap` and cited lines that moved; its brief named the same contract path; the persona `bmad-agent-marshal` loaded the
removed `_bmad/bmm/config.yaml`, called `resolve_customization.py` without `--project-root`, consulted the skill through the
harness folder and forbade a hand edit of "sprint ledgers"; the run-watch skill read a station's queue from `epics.md` and a
sprint-status ledger and did not say the loop homes are parked.

**Approach:** copy scribe Story 44.11's method. The persona and the run-watch skill read v7 (the first build's commits, from the
lane `v7-w2-marshal-q`, cherry-picked); the brief is re-pointed (contract and glossary at their ticket-tree place, spin parked in
the description, version 0.1.5, a Carry note and the body's layout); the skill is rebuilt from it with `skf-update-skill` and
exported with `skf-export-skill` (headless, by a Sonnet helper session on the lane; no hand edit of the skill's generated text but
the one Overview sentence named below); its body is reshaped, then sharded with `skf-shard-body.py`, to fit skill-check's limits; the
tests move to the real skill tree and three checks hold the result.

Ledger key: `139-20-marshal-s-skill-and-persona-read-v7`. Type / Effort / Deps: chore / M / the other Stories of Epic 139 and steward
Stories 164.2, 164.7, 164.9 and 165.4 (done). Flag: none (a chore).

### Readings this Story makes

1. **What a rebuild writes by hand.** None of the skill's generated text. After the helper: the tracked `provenance-map.json` is the
   forge map with `source_repo` prefixed to each `source_file` (team memory, the rule on running `skf-update-skill`, item 5; the helper
   derived it, and a check shows its 167 entries equal the forge map's with the prefix); `metadata.json` names the contract and the
   glossary at their v7 place in `doc_sources` (the update refreshes `doc_sources` for a docs-only skill only), drops `append_memlog`
   and `epic_drift_paths` from `exports[]` (Story 139.12 removed both from the source; 0.1.4 listed them with no provenance entry, and
   the update workflow leaves such a name to a person) and lists the `mcp` dependency the package's `pyproject.toml` declares; the
   Overview sentence that said the two names "still stand" says they are dropped. The stats stay as the tool wrote them (documented
   167, public API 164, the coverage above 1 as 0.1.4's was).
2. **The harness folder in tests.** Marshal's package names `.claude/skills/` in 171 places because the adapter projection writes the
   harness folders (its own domain), so the package-wide "names no harness skill path" check scribe added has no meaning here; this
   Story holds the persona's files, the run-watch skill, the compiled skill, its brief and the Skill Forge compile path instead.
3. **The deferred rows this Story closes** (the ledger is the lead's): DW-marshal-139-7-5 (the `cli/spin.py` citation and the spin
   sentences), DW-marshal-139-12 (the `resolve` prose and the six `idmap` signatures), DW-marshal-139-13-4 (`retrieve` and `refresh`),
   DW-marshal-139-17-3 (the marker fallback) and, for the comments and docstrings it names, DW-marshal-139-13-7 (the last entry of
   deferral 3 above stays open).
4. **The SKF block's root line.** It keeps `.claude/skills/pyforge-marshal/` because Skill Forge's config sets
   `snippet_skill_root_override`; the export is not hand-edited (a deferral above).

## Boundaries & Constraints

**Always:**
- Write each test first and show it red: on the untouched tree or on a planted input.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never write a link or a real folder into `.claude/skills/` or `.devin/skills/`.
- Never edit a `SPEC.md`, a memlog, a ledger, a Dream, a `tickets.toml` or a generated page; never hand-edit the compiled skill's
  generated text, its anchors or the SKF block.
- Never run a tool from the package runner's cache (`skill-check` is the operator's step).

## Acceptance Criteria

**Given** the skill 0.1.4, its brief, the persona, the run-watch skill and two test files described above
**When** the brief is re-pointed, the skill rebuilt and exported, the persona and the run-watch skill re-pointed and the tests
moved to the real tree
**Then** every `[SRC]` and `[AST]` citation of 0.1.5 resolves at its line; neither skill names a path under `planning-artifacts/`, a
sprint-status file or `epics.md` except as dated history, and both describe `factory spin`, `attach` and `resume` as parked, with the
condition that ends it (MARSHL-CAP-309), and neither names `planning chain-regenerate`; `test_station_persona.py` and `test_skf_domain_skill.py`
exit 0; `.claude/skills/pyforge-marshal` and `.devin/skills/pyforge-marshal` are links that resolve to the real folder, and `steward:S-164.9`'s
check passes on marshal's three skills; the persona's activation steps name no `_bmad/bmm/config.yaml`; `steward:S-165.4`'s guard exits 0
(with the lane's rows as the deferral above says); `bmad-estate-check` exits 0 after the catalog is re-rendered (the lead's)
**And** the SKF block of `AGENTS.md` moved only through `skf-export-skill` (its marshal row, v0.1.4 to v0.1.5); the version folders already
tracked are not edited; no link or folder was written into `.claude/skills/` or `.devin/skills/`

**Commands (each verdict read from its exit code):**

- `pytest .../tests/meta/test_skill_follows_the_v7_store.py .../tests/meta/test_skf_domain_skill.py .../tests/meta/test_station_persona.py`
  in `-e pyforge-marshal` exits 0.
- `python scripts/v6_planning_path_check.py` exits 0; `python scripts/skill_lock_check.py` exits 0.
- `pyforge-marshal-test` and `pyforge-marshal-live-test` exit 0.

</intent-contract>

## Binding

- Capability: MARSHL-CAP-157, MARSHL-CAP-159, MARSHL-CAP-229, MARSHL-CAP-307, MARSHL-CAP-309, MARSHL-CAP-312; UNIFY-CAP-15, UNIFY-CAP-16
  (realized, the station's content skill and persona; no text change); no AD moves.
- Dream: `docs/dreams/pyforge-marshal.md`, "Marshal runs on the ticket tree" (2026-12-06) and the lead's 2026-12-12 amendment of this Story;
  `docs/dreams/pyforge-steward.md`, rulings (bd), (cb), (cs), (cw).
- Epic: Epic 139, wave 3 of the execution branch; lane `v7-w3-marshal-139-20`, cut at `9eadfee0cd` (the integrated wave-3 tip).
- Method: scribe Story 44.11 (`v7-w3-scribe-44-11`) and herald Story 74.7, merged in the tip.
- Spec surface, ledger key, `epics.md` Status line and `done`: the lead session's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result (2026-12-18, build session; review is another session's)

Commits on `v7-w3-marshal-139-20` (cut at `9eadfee0cd`): the three of the first build, cherry-picked (the persona and the run-watch skill
with their tests, the guard's five pruned rows, the link test's harness-folder fix), `ea2538589c` (comments and docstrings of
MRS-CTX-001 and -002), `4dbf613e20` (the brief), `4b59e848d1` (the tests and the run-watch queue), `fa0cebdf06` (the rebuild),
`78dab4fd1d` (the baseline's reasons), `f8e12ccdca` (the reshape), `97a10089de` (the README), and the commit that records this plan.
Logs are in the build session's scratch folder `w3-marshal-139-20/`.

- **Start bar** (`nopath/` is a first run without the marshal env's `bin` on PATH, five env-only failures; `start-pkg.log`,
  `start-live.log`): package half 14012 passed, 17 skipped, exit 0; live half 675 passed, 2 failed, the two named in the brief:
  `test_skf_domain_skill.py::test_compiled_skill_exists_with_provenance` and `::test_ast_anchors_land_on_a_def_or_class` (42 anchors of
  `cli/dispatch.py` moved in wave 3).
- **Each Then, red first.**
  - Persona (activation v7, forbidden list names a plan's status, the content skill read in the real tree, no harness skill path) and
    run-watch (no v6 planning path, queue file, ledger or removed verb except on a dated line; the park and the condition that ends it;
    no harness skill path): `red-persona-runwatch.log` (first build's three; 3 failed on the v6 persona and run-watch) and
    `red-persona-runwatch-2.log` (4 failed with the harness-path check, 17 passed); green after.
  - The skill follows the v7 store (contract and glossary at the initiative's place, no v6 path or harness path, the park said in the
    body, the brief's version, the body's size, every reference linked): `red-skill-follows-v7-store.log`, 6 failed on 0.1.4 with the
    old brief, 10 passed; 16 passed on 0.1.5. The citation, contract, stale-line, park, version, size and link checks each have a
    planted case.
  - `[AST]` anchors of the body and of each reference land on a def or class, `[SRC]` ranges resolve: the two start-bar reds
    (anchors) are green on 0.1.5; the reference-reading and the planted anchor are new (`test_an_anchor_off_a_def_or_in_a_missing_file_is_named`).
  - The v6 guard: `python scripts/v6_planning_path_check.py` exits 0 at the start and the end (`guard-start.log`, `guard-end.log`).
- **The rebuild.** `skf-update-skill` then `skf-export-skill`, headless, by a Sonnet helper session on the lane (tier Forge,
  `SKF_UPDATE_RESULT_JSON` status `success`, 0.1.4 to 0.1.5; `SKF_EXPORT_RESULT_JSON` status `success`; run folders in
  `skf-run-folders/`). 167 exports documented (148 entries before): 19 added, 7 modified (`audit_plan`, `build_context`,
  `default_standards`, `glossary_path`, `run_challenge`, `run_one`, `run_resolve`), 41 moved, none removed; the three [MANUAL]
  blocks carried, the challenge paragraph of `additional-notes` with the glossary at its v7 place and the resolve rule (a headless
  decision logged `merge.manual-conflict` E). I checked the CLI block of the skill (33 lines) against live `marshal <verb> --help`:
  every verb path and flag is there (`checked-cli.py` inline, no problem but the root `--version`), and the table's choices
  (`--stage`, `--mode`, the three deploy verbs, the eight seed verbs) against the help. No `planning-artifacts`, `sprint-status`,
  `epics.md`, `chain-regenerate`, `.claude/skills` or `.devin/skills` string in `SKILL.md` or the references. `skill-check` was not
  run. The export rewrote only marshal's row of the managed section of `AGENTS.md` (v0.1.4 to v0.1.5, the `[CARRIED]` marker lifted).
- **Body fits skill-check.** The rebuilt body measured 697 lines and 9088 whitespace-split words. `restructure.py` (scratch) moved Quick
  Start's verb-by-verb prose, verbatim, into a Tier-2 `## Full CLI Contracts` and put one table line per verb, with its gotcha and the
  citations the prose carried, in Quick Start; `skf-shard-body.py ... --budget 400 --word-budget 4500 --skip-manual` then moved Full CLI
  Contracts and Full API Reference to `references/full-cli-contracts.md` and `references/full-api-reference.md` (146 and 187
  lines), each replaced by a linked `> See` pointer; Full Type Definitions stayed inline. **Body: 384 lines and 3818 whitespace-split
  words** (388 and 3926 with the frontmatter). The three [MANUAL] blocks stay in the body; the frontmatter is byte-identical; every
  non-blank line of the old body is in the body or a reference (0 missing). `skf-verify-provenance-completeness.py verify
  --check-node-kinds --skill-dir`: `pass`, 0 missing, 0 stale, 0 citation findings, 0 node-kind findings, references read;
  `skf-validate-output.py`: PASS, 0 issues; `skf-validate-frontmatter.py`: pass. The brief carries the layout so the next rebuild
  reproduces it.
- **After the helper.** The metadata and Overview corrections of Reading 1; the version pointers: `active`, the brief's `version`,
  `metadata.json`, `.export-manifest.json` (0.1.4 archived, 0.1.5 active) and the SKF row of `AGENTS.md` moved to 0.1.5. `0.1.4`
  survives in `marshal-policy.toml:166` (it names the 0.1.3 SKILL.md, a frozen surface list of Epic 28) and in scribe's
  `test_instruction_surface_parity.py:272` (the same 0.1.3 file): neither is marshal's, neither moved with 0.1.4, and neither is
  read as the active version.
- **Persona and run-watch.** Step 1 passes `--project-root`, step 5 loads the core config through `resolve_config.py`, the consult
  path is `.agents/skills/pyforge-marshal/active/pyforge-marshal/SKILL.md`, the forbidden list names a plan's status, and the two
  transcripts and `customize.toml` name the real tree. The run-watch skill discovers stations from the planning store's initiatives,
  reads a station's queue from the status verb's `data.tickets` board (the verb Story 139.18 moved) cross-checked with `tickets.py next`
  and `status`, and says the loop homes are parked and what ends the park.
- **End bar** (`end-pkg.log`, `end-live.log`, run after the last code change): package half 14012 passed, 17 skipped, exit 0 (the same
  as the start: the new checks are live-tree ones); live half 702 passed, exit 0 (675 before and the two named reds, plus 25 new cases:
  16 of `test_skill_follows_the_v7_store.py`, 8 of the persona test, 1 of the anchor test); no failing id, none new. Core's ratchet
  (`end-ratchet-core.log`): 18 passed. Steward's trigger-map ratchet (`end-ratchet-steward.log`): 66 passed, 3 failed, one cause:
  `test_skill_follows_the_v7_store.py` hands the repository root to `initiative_dir` and is not in `ROOT_HANDOFF_INPUTS` (the other two
  failing ids restate it); the entry is the lead's, in the hand-back.
- **Guards.** `python scripts/v6_planning_path_check.py` exit 0 (marshal's lane: 160 rows before, 2 with a reason; 154 after, 24 with a
  reason: the six version folders' rows and the brief's and the persona test's carry theirs; deferral 1); `python scripts/skill_lock_check.py` exit 0
  (marshal's three skills real under `.agents/skills/`, linked from both harness folders); `python scripts/bmad_estate_check.py` exit 1,
  the `skills` section drifted, as it must: the marshal row's description moved ("factory spin (parked: ...)") and the date; a dry
  render of the catalog differs from the page by nine lines (the marshal description, the date, the digest and the page's own
  SCRIBE-CAP-32 wording the scribe lane left); the lead re-renders (`scribe catalog bmad-estate --write`). `ruff check` and `ruff format --check`
  on the six changed Python files, exit 0; `mypy -p pyforge.marshal` in the package, exit 0 (217 files).
- **Review.** Separate session; a failed review sends the Story back.

### Reviews and `done`, 2026-12-18 (the lead session)

- One full review, by a separate session (operator ruling (bx)): PASS, no send-back, three low deferrals (above) and
  four nits. As the reviewer measured: 50 `[SRC]` and 217 `[AST]` citations of the body and both references, 0
  failures (no range out of its file, no anchor off a def or class, none outside the provenance map's 167 entries);
  12 mutants on a scratch clone, 12 killed, each by the named test alone; live probes in a scratch clone (`factory
  spin`, `attach` and `resume` exit 2 with `MRS-SPIN-019`, `config --write-harness-policy` exits 2 and writes nothing,
  `context refresh --epic 139` exits 0 with `none-declared`; the persona's two activation commands exit 0); 39 verb
  paths and the flags of 72 command strings against live `--help`, 0 misses; every non-blank line of the pre-shard
  body (607) is in the body or a reference but the two Overview lines the builder hand-edited (Reading 1); marshal's
  package half 14012 passed, 17 skipped, and live half 702 passed; core's ratchet 18 passed; steward's trigger-map
  ratchet 66 passed and 3 failed, one cause (the root handoff, the lead's). The nits: `provenance-map.json`'s
  `grounding.commit_short` is hand-set to a true value Reading 1 does not name; SKILL.md line 6 names the last commit
  that touched the package, and a later one edited its README in place; `core/findings.py` is one line shorter, with
  no cited line moved; and `mypy -p pyforge.marshal --no-site-packages` reports two errors in files this Story did not
  touch, where the `lint-types` form exits 0 (217 files), an environment difference and no deferral.
- Decisions of the lead session (2026-12-18, under the operator's standing word 'Pre-approve, keep final gate
  (Recommended)', ruling (cd); not the operator's words): the Then's guard clause is met for this Story's own files,
  whose 24 baseline rows each carry a true reason; the 130 rows without a reason belong to files of other Stories (the
  reviewer measured none of them in this Story's Surface or diff) and go to the medium deferral the builder filed
  (above), owned by the v6-path sweep. The entry's Then is amended by an anchored edit (`d164e41bc3`) and the decision
  is recorded in the landing line of marshal's memlog. The builder's decisions stand.
- Integration edits: steward's `ROOT_HANDOFF_INPUTS` declares the new skill test's root handoff, and the trigger-map
  ratchet reads 69 passed (`4d5c99eaef`); `docs/foundry/tier3-readers.toml` lists the 0.1.5 SKILL.md and Full API
  Reference as inert readers, which the reviewer found and the builder had not listed, so `fresh_clone_proof.py
  --check-list` exits 0 (`9086501e8e`); the BMAD estate catalog is re-rendered and `bmad-estate-check` exits 0
  (`3305e2c6d7`, after the generator writes its own citation in the v7.2 form, `c99b059b03`); and marshal's surface
  claims the run-watch skill (`86c4f63cb4`).
- Landed on the wave-3 integration branch `bmad-v7-wave-3-2026-12-17` by the merge `73962c32aa` (lane commits
  `bbdbef6d9d` to `6b6944b72a`), then the integration commits above. Epic 139 stays `in-progress`: Story 139.24 stays
  blocked on the bmad-loop release.
- Open: the v6-path sweep deferral (medium) and seven low deferrals (the builder's four and the review's three, above);
  DW-marshal-139-13-7 stays open for `adapters/scribe_cli.py`'s runtime reason strings; the operator's skill-check of
  marshal 0.1.5 after the merge (operator ruling (cw), 'After the merge, non-blocking (Recommended)').
