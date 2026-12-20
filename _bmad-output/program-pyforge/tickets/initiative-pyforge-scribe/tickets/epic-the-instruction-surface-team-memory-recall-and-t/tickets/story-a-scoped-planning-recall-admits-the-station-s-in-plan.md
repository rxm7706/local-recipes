---
title: "44.2: a scoped planning recall admits the station's initiative"
type: chore
ticket: 2
created: '2026-12-12'
status: done
story: 44-2-a-scoped-planning-recall-admits-the-station-s-initiative
spec: spec-pyforge-scribe
difficulty: 'easy'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-scribe/src/pyforge/scribe/recall.py", "src/shared/packages/pyforge-scribe/tests/unit/test_recall.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/archive-v6/epics.md
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/planning_graph.py
  - src/shared/packages/pyforge-scribe/tests/unit/scribe_ticket_tree_fixture.py
  - src/shared/packages/pyforge-scribe/tests/meta/test_no_store_path_literals.py
warnings: []
deferred:
  - summary: >-
      `_scope_prefix` (`recall.py` line 134) is called for each node by `_citation_in_scope` (line 156), which
      costs about 4.2 s per 100,000 nodes, and no test pins the prefix's trailing `/`.
    evidence: |-
      2026-12-12, the separate review of Story 44.2. No owner Story is named by the review or by the lead session.
    location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/recall.py:156
    severity: low
---

<intent-contract>

## Intent

**Problem:** `recall.py` admits a scoped citation when it starts `_bmad-output/projects/<scope>/`, a prefix it builds itself. After the conversion a station's planning tree is its initiative folder in the program store, so a scoped planning recall (marshal's retrieve passes `--mode planning --scope pyforge-<station>`) admits no planning node of the store and answers only from the station's fact ledger, or not at all.

**Approach:** `_scope_prefix` asks `pyforge.core.planning_store.initiative_dir` for the folder of the slug, relative to the checkout as a compile citation is, and admits a citation under it; a slug the resolver does not know yields no prefix and raises nothing. `recall.py` types no store name, no station and no guild name. The fact-ledger clause (`presentations/<scope>/facts.yaml`, Story 9.1) does not change. A unit test reds, naming the line, a string constant in `recall.py` that names `_bmad-output/projects`.

Ledger key: `44-2-a-scoped-planning-recall-admits-the-station-s-initiative`. Type / Effort / Deps: chore / S / S-44.1 (built on this branch; its six fixture clauses wait on marshal Story 139.23, none of which this Story reads). Flag: none (`type: chore`).

### Readings this Story makes

1. **The prefix.** A compile citation is the path relative to the checkout, in POSIX form (`compile.py` `_citation_for`), so the prefix is `planning_store.initiative_dir(Path(), scope)` in POSIX form plus `/`. The resolver takes a station in its short or its `pyforge-` form; marshal passes the long form.
2. **A slug the resolver does not know.** `initiative_dir` raises `PlanningStoreError`; the scope then admits no citation of the store, and `answer` raises nothing. The Then's "admits nothing" is read as nothing of the store: SCRIBE-CAP-16's fact-ledger clause is stated for any project slug `S`, and two decks (`pyforge-genesis`, `pyforge-unifying-strategy`) carry a ledger under a slug that names no station, so such a scope keeps admitting its own ledger and nothing else. The lead decides; the test that pins it is `test_a_slug_the_resolver_does_not_know_keeps_only_its_own_fact_ledger`.
3. **The guild.** The resolver names the ninth initiative `guild` (`planning_store.initiatives()`), and `initiative_dir` takes that name, so `--scope guild` admits the guild's initiative; `pyforge-guild` is no name the resolver takes, so it admits nothing. Tests take the guild's name from `initiatives()`; `recall.py` types none.
4. **The v6 prefix.** `_bmad-output/projects/<scope>/` is no longer admitted; no shim keeps it.
5. **The fixture.** The scope tests that cited v6 files now cite plan files of the kit-built fixture of Story 44.1 (`scribe_ticket_tree_fixture.build_fixture_store`: scribe's, marshal's and the guild's initiatives), and the CLI test compiles that fixture into a scratch store.

### Living CAP citations

- spec-pyforge-scribe SCRIBE-CAP-16 (amended 2026-12-06); SCRIBE-CAP-22, SCRIBE-CAP-24 and SCRIBE-CAP-25 hold with no text change; FR-58.

## Boundaries & Constraints

**Always:**
- Reach the initiative folder only through `pyforge.core.planning_store`; build each fixture ticket tree with the kit.
- Write each new test red first, its log in the lane's scratch folder; read every verdict from its exit code.

**Never:**
- Never change `pyforge-core`, the kit or marshal's files; never edit `cli.py` here (outside this Story's Surface).
- Never type a store name, a station or the guild's name in `recall.py`.

## Acceptance Criteria

**Given** `_citation_in_scope` admits a citation under `_bmad-output/projects/<scope>/` or at `presentations/<scope>/facts.yaml`, and a station's planning tree is now its initiative folder
**When** the scope prefix is the folder `planning_store.initiative_dir` names for the slug
**Then** `answer(..., scope="pyforge-scribe")` returns a node cited under scribe's initiative folder or at `presentations/pyforge-scribe/facts.yaml` and never one under another station's initiative; a slug the resolver does not know admits no citation of the store and raises nothing; the guild's initiative is admitted only under the name the resolver gives it; an unscoped recall answers as before; `scribe recall <query> --mode planning --scope pyforge-scribe` over a compiled kit fixture prints a `[source: …]` under scribe's initiative folder
**And** marshal's `test_planning_graph.py` exits 0 and is byte-identical to `main`'s; a unit test reds a string constant in `recall.py` that names `_bmad-output/projects`, naming the line; marshal's guard finds no store literal in `recall.py`; `tests/meta/test_no_store_path_literals.py` finds none in `test_recall.py`, shown red first on a literal planted in it; `pyforge-scribe-test` exits 0

**Commands (each verdict read from its exit code):**

- `PYTHONPATH=src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/unit/test_recall.py src/shared/packages/pyforge-scribe/tests/meta/test_no_store_path_literals.py -rs` exits 0.
- `pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/unit/test_planning_graph.py` exits 0; `git diff --quiet main -- src/shared/packages/pyforge-marshal/tests/unit/test_planning_graph.py` exits 0.
- `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` exits 0; `pyforge-scribe-live-test`: no failing id beyond the start's.
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_planning_store_has_one_resolver.py -q` and `pixi run --frozen -e pyforge-guild lint-types` exit 0.

</intent-contract>

## Binding

- Capability: spec-pyforge-scribe SCRIBE-CAP-16; FR-58; no AD moves.
- Dream: `docs/dreams/pyforge-scribe.md`, the entries of 2026-12-06 and 2026-12-07 on the move; `docs/dreams/pyforge-steward.md`, rulings (e), (ah), (ai) and (bf).
- Epic: Epic 44, wave 2 of the execution branch; branch `v7-w2-scribe-c`, cut from the provisional base `b04c01cc82`, built in one session with Story 44.1 (operator ruling of 2026-12-12, 'Group by station (Recommended)').
- Spec surface, ledger, `done`: the lead session's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

**Built and committed; ready for review.** The build commit is `d190456783`; the commit that writes this section
moves the status to `in-review`. Logs are in the lane's scratch folder, `lane-scribe-c/`.

- **Red first.** The rewritten and new tests of `test_recall.py` on the untouched `recall.py`: exit 1, 22 failed and
  51 passed (`red/test_recall_red.log`): the two scope tests that now cite the kit-built plans, each of the nine
  initiatives the resolver names (`[] == ['herald']` and so on), the guild's name, the six unknown slugs (the v6
  prefix admitted their v6 citation), the v6 prefix, the compiled-fixture answer and the CLI, and the v6-constant
  check, which named `recall.py`'s f-string and docstring. Scribe's meta-test on a copy of the package with a
  literal planted in `test_recall.py`: exit 1, "tests/unit/test_recall.py:729 names the planning store's path"
  (`red/meta_planted_test_recall_red.log`).
- **Green on `d190456783`.** The Acceptance Criteria's first command: exit 0, 86 passed, JUnit `skipped="0"`.
  Marshal's `test_planning_graph.py`: exit 0, 18 passed; `git diff --quiet main` on it exits 0. Marshal's guard:
  exit 0, 15 passed. `lint-types`: exit 0. `test_skf_skill_ownership.py` passes with no re-anchor: `recall.py` keeps
  330 lines and the lines the compiled skill cites (1 to 32, 119, 162, 179, 196, 199, 235, 295 to 302) hold the
  same statements, the resolver imported inside `_scope_prefix` and the docstring of `_citation_in_scope` one line
  shorter to keep them there.
- **Scribe's suite on `d190456783`.** `pyforge-scribe-test`: exit 0, 521 passed and 5 skipped (start: 468 and 5), no
  failing id. `pyforge-scribe-live-test`: exit 1, 1 failed, 342 passed, 1 skipped and 7 errors, the start's eight
  ids exactly (`test_public_contract`, seven errors;
  `test_spec_not_behind_memlog::test_scribe_spec_is_judged_with_no_known_row`, failed). No new id; none repaired.
- **Reading 2, confirmed by the lead session (2026-12-12).** A slug the resolver does not know admits nothing of the
  store and raises nothing, and keeps SCRIBE-CAP-16's ledger clause
  (`test_a_slug_the_resolver_does_not_know_keeps_only_its_own_fact_ledger`).
- **An edit outside the Surface the lead session allowed: `edd7aec13d`.** The `--scope` help text of `scribe recall`
  (`cli.py`, lines 362 to 366) named the v6 projects tree; it now names the station's initiative in the program
  store, as `pyforge.core.planning_store` names it for `pyforge-<station>`, plus the slug's fact ledger, in the same
  five lines. `test_skf_skill_ownership.py` passes after it (exit 0), and `test_cli.py` with the store-literal
  meta-test passes (95 passed). The compiled skill's `provenance-map.json` (0.1.3) quotes `recall_cmd`'s signature
  with the old help text; Story 44.11 rebuilds the skill. `docs/how-to/station-cli-operations.md`, which lists
  `cli.py`, was re-verified under Story 44.1 (`330950dc07`) after this edit.
- **On the lane's code-final commit `330950dc07`** (both Stories, the kit merged): this Story's first command exits
  0 with 86 passed and JUnit `skipped="0"`; marshal's `test_planning_graph.py` exits 0 (18 passed) and is
  byte-identical to `main`'s; the suites match Story 44.1's Result (527 passed and 5 skipped; the live half's eight
  start ids exactly).
- **Reviews and `done`, 2026-12-12 (the lead session).** One separate review, shared with Story 44.1 (one session,
  the lane's head `856b5debae`), passed this Story with no send-back: one round, so `review_loop_iteration` is 1.
  Measures, as the reviewer took them: this Story's command 86 passed with `skipped` 0; `pyforge-scribe-test` exit 0
  (527 passed, 5 skipped); the live half exit 1 with the builder's eight ids (Story 44.1's Result names them);
  marshal's `test_planning_graph.py` 18 passed and byte-identical to `main`'s; the store guard 15 passed;
  `lint-types` exit 0; the skill-ownership test 5 passed. The reviewer's mutants of the recall: 10 killed and 2
  survive (R1 and R11).
  Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final
  gate (Recommended)' (they are not the operator's words): Reading 2 stands, so a slug the resolver does not know
  admits nothing of the store, raises nothing and keeps its own facts ledger; the `--scope` help text of `cli.py`
  may be edited in place, with `docs/how-to/station-cli-operations.md` re-verified. The compiled skill's
  `provenance-map.json` at 0.1.3 still quotes `recall_cmd`'s signature with the help text from before this Story;
  scribe Story 44.11 rebuilds the skill.
  Landed on the wave's branch as `ce2dddf9a9` (the plan, `ready-for-dev`) to `98814ed9c4` (the plan records the help
  text edit), among Story 44.1's commits.
  Stays open: one deferral in this plan, low (the scope prefix is worked out for each node, and its trailing `/` is
  not pinned by a test), with no owner Story named. No operator-run proof is open.

## Spec Change Log

- 2026-12-12: minted on branch `v7-w2-scribe-c` from the Story's text in `archive-v6/epics.md`, released by ruling (cb), 'Release all 75 (Recommended)'. Status `draft`, then `ready-for-dev` with the readings above.
- 2026-12-12: built on `v7-w2-scribe-c` (`d190456783`), `in-progress` during the build; status `in-review`; one
  `deferred:` entry.
- 2026-12-12: the `--scope` help text edited (`edd7aec13d`), an out-of-Surface edit the lead session allowed; the
  `deferred:` entry closes; Reading 2 confirmed by the lead session.
- 2026-12-12: `done`, closed by the lead session after one separate review (PASS, no send-back; `review_loop_iteration`
  is 1). The Result's last part holds the review, the lead session's decisions and what stays open; one low deferral
  from the review is added (the scope prefix worked out for each node).

## Criteria from v6 epics.md (Story 44.2)

See `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/archive-v6/epics.md`, `### Story 44.2: a scoped planning recall admits the station's initiative`.

## Covers (v7 ids)

Added 2026-12-18 by scribe Story 45.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `SCRIBE-REQ-25` (FR-58). Restored on the evidence of `archive-v6/epics.md` line 1992, the archived Story's `**FR/AD:**` field: spec-pyforge-scribe CAP-16 (amended 2026-12-06; it holds as written after the rulings of 2026-12-07); CAP-22, CAP-24 and CAP-25 hold with no text change; FR-58; no AD moves.
