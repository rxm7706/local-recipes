---
title: "67.4: Upstream to-dos are tracked in the repo, and only the operator files, tracks or retires them"
type: feature
ticket: 4
created: '2026-09-25'
status: done
baseline_revision: '6f25ecd03ed5e0b244a0203770d741b2301e2d0a'
flag-exempt: detector-or-gate   # the only behaviour is a repo-scope check; a gated check would read a silent green
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-consolidates-one-laptop-sbom-one-cont/tickets/story-every-gap-and-every-fat-only-pin-has-a-dispositi-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-protected-refs-are-declared-once-and-no-sess/tickets/story-an-agent-session-never-writes-outside-this-repos-plan.md
  - docs/foundry/sbom-gaps.md
  - scripts/sbom_gap_derive.py
  - tests/scripts/test_sbom_gap_derive.py
  - .github/workflows/detectors.yml
  - scripts/detectors.py
  - docs/dreams/pyforge-steward.md
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** the estate finds defects it cannot fix itself, and has nowhere to keep them. The fix belongs upstream, in
a feedstock, a tool or a staged-recipes PR. Each finding lives in one place only: a row of `docs/foundry/sbom-gaps.md`,
a CFE gotcha, or a story's deferred row. Nothing says who files it, whether anyone did, or what happened next.

- **The story as minted could not run.** On 2026-09-25 Story 67.4 was minted to open one upstream issue per `upstream`
  row of `docs/foundry/sbom-gaps.md` and was held `blocked` as outward work. Story 85.8 (2026-10-09) made outward
  writes the operator's alone: the session hook's `outward-github-write` and `outward-git-push` denials refuse an
  agent's `gh issue create|comment|close` and `gh pr …` writes on another repository, and its `gh api` writes there.
- **The ruling.** On 2026-10-10 the operator ruled in chat: "lets record it here - that there are issues we need to
  open and resolve upstream - and maintain a list of upstream to-do's but leave it to the operator to decide to file,
  decide to track (once and issue has been opened), and decide to retire - but make the story self contained to this
  repo". The operator chose three options: "Registry + drafts", "SBOM rows + session finds", and "Re-scope 67.4,
  unblock it". The ruling flipped this story's ledger key `blocked` → `backlog`.
- **What exists on `6d5e84cb6b`:**
  - `docs/foundry/sbom-gaps.md` (Story 67.3) lists 181 rows. Three are `upstream`: `feature:conda-smithy` (`:11`),
    `feature:crm` (`:12`) and `feature:python-agent-platform` (`:23`).
  - `scripts/sbom_gap_derive.py` parses the file (`parse_gaps_document`, `ROW_RE` at `:35`) and backs the
    `sbom-gaps-check` task (`pixi.toml`, `[feature.guild-tasks.tasks.sbom-gaps-check]`). That task is not a detector,
    since its name does not match `scripts/*_check.py`, and no lane runs the task by name. Its check still gates every
    PR: `tests/scripts/test_sbom_gap_derive.py::test_live_document_matches_derivation` calls the same
    `check_gaps_document()` in the Detectors workflow's `scripts-suite` job and in `pr-preflight`'s
    `pyforge-doctor-scripts-test` leg.
  - `scripts/detectors.py` discovers a `scripts/*_check.py` that declares `DETECTOR = {"scope": "repo"}` and has a pixi
    task naming it, and `detectors-ci` runs it.
  - No registry of upstream to-dos exists.

**Approach:** a registry, its drafts, one repo-scope check and a how-to. The story files nothing.

- **The registry.** `docs/foundry/upstream-todos.yaml` holds `schema_version: 1` and a list `items`. Each item has:

  | Field | Type | Rule |
  |---|---|---|
  | `id` | kebab-case string | unique; the draft file is `docs/foundry/upstream-drafts/<id>.md` |
  | `title` | string | one line |
  | `source` | string | `sbom-gaps:<row id>` (for example `sbom-gaps:feature:crm`) or `finding:<where>` (for example `finding:cfe-G121`) |
  | `evidence` | list of strings | repo paths with line numbers, story keys, or URLs read live; at least one |
  | `target` | mapping | `tracker` (`github`), `repo` (`owner/name`), `kind` (`issue`, `pr-close`, `comment`), `verified` (date of the read-only check that the repo exists and accepts issues, or `null`) |
  | `state` | string | one of `proposed`, `drafted`, `filed`, `tracking`, `resolved`, `retired` |
  | `draft` | string or `null` | the draft path; required from `drafted` on |
  | `issue_url` | string or `null` | `https://…`; required for `filed` and `tracking` |
  | `observed` | mapping or `null` | `{at: <date>, state: open|closed|merged, via: <the read-only command>}`; only while `tracking` |
  | `decided_by` | `agent` or `operator` | who set the current state |
  | `date` | `YYYY-MM-DD` | when the current state was set |
  | `reason` | string | required for `retired` |
  | `local_follow_up` | string | required for `resolved`: `done: <evidence>` or a story key |
  | `history` | list | prior `{state, decided_by, date, note}`, append-only |

- **The lifecycle.** An agent sets `proposed` (an item found, with evidence) and `drafted` (its issue text written
  in-repo). Only the operator sets `filed` (URL recorded), `tracking` (an issue is open and followed), `resolved` (fixed
  upstream, with the local follow-up done or storied) and `retired` (reason recorded). An agent writes an
  operator-only state only when the operator says so in chat, for example "mark crm-click-cap filed at <url>", and
  records it as `decided_by: operator` with that date. While an item is `tracking`, an agent may refresh `observed`
  with a read-only GET (`gh issue view <url> --json state`, `gh pr view`, or a `gh api` GET), all of which Story 85.8
  leaves open. The previous state moves into `history`.
- **The drafts.** Each `docs/foundry/upstream-drafts/<id>.md` is paste-ready. It has these sections: `## Title` (one
  line), `## Body` (what is wrong, for the upstream reader), `## Reproduce or evidence` (commands, versions, the
  failing output), `## Local workaround` (what this repo does meanwhile, with paths), and `## What resolution unblocks
  here` (the row, story or environment that moves). A `pr-close` draft's body is the closing comment.
- **The check.** `scripts/upstream_todos_check.py`, task `upstream-todos-check` in `guild-tasks`, declares `DETECTOR =
  {"scope": "repo"}`, so `detectors-ci` runs it. It reads `docs/foundry/sbom-gaps.md` through
  `sbom_gap_derive.parse_gaps_document`, the one parser, and never through a second regex. Exit codes follow
  `docs/reference/judgement-vocabulary.md`: 0 clean, 1 findings, 2 could not run. Findings, one line each and naming
  the item:
  - an operator-only state without `decided_by: operator` or without a `date`;
  - `filed` or `tracking` without an `https://` `issue_url`;
  - `retired` without `reason`, or `resolved` without `local_follow_up`;
  - `observed` set outside `tracking`;
  - a `drafted` (or later) entry whose draft file is missing or lacks one of the five sections;
  - an `upstream` row of `sbom-gaps.md` with no entry whose `source` names it. The finding prints a `proposed` stub
    to paste, so a new `upstream` row joins the list in the change that adds it;
  - an entry with an `sbom-gaps:` source whose row is gone or no longer `upstream`, unless it is `resolved` or
    `retired`;
  - a duplicate `id`, an unknown `state`, `decided_by` or `target.kind`, or a missing required field.
- **The seeds.** Six entries, each `drafted`, `decided_by: agent`, dated at dispatch, with its draft. The dispatch
  re-reads every evidence path, and checks each target with a read-only GET (the repo exists and has issues enabled;
  any open issue that already covers the item is named in the draft and in `evidence`).

  | id | source | evidence (read on `6d5e84cb6b`) | proposed target |
  |---|---|---|---|
  | `sbom-conda-smithy-co-solve` | `sbom-gaps:feature:conda-smithy` | `sbom-gaps.md:11`; `pixi.toml` `[feature.conda-smithy.dependencies]` (`:121`, the CalVer 2026.x line needs the `conda` package); the SBOM comment at `:1114`-`:1119` (conda-smithy caps py-rattler `<0.26` and conda `<26.3`); warden's py-rattler note at `:2642` | `conda-forge/conda-smithy-feedstock` (or `conda-forge/conda-smithy`, whichever owns the cap) |
  | `sbom-crm-click-cap` | `sbom-gaps:feature:crm` | `sbom-gaps.md:12`; `pixi.toml:1114`-`:1119` (crm 0.8+ caps click `<=8.4.1` while mcp's httpx2 needs click `>=8.4.2`; feedrattler needs a conda-smithy capping py-rattler/conda). Read 2026-10-10 by GET: `conda-forge/conda-recipe-manager-feedstock` PR #44 ("Modify click dependency to match source") was closed **unmerged** on 2026-09-01; PR #46 (merged 2026-09-03, "Widens range of click versions…") superseded it, and the feedstock now pins `click >=8.2.1,<=8.4.1` in its v0 recipe `recipe/meta.yaml:29` (version 0.10.6, feedstock `3c6421e854`; it has no `recipe/recipe.yaml`), and it has no open issue or PR. The latest click is 8.5.0 (`conda-forge/click-feedstock` `recipe/recipe.yaml`, `b31cd6c16d`). `pixi.lock` on `8046e1b83d` resolves click 8.4.1 only in `grayskull` and `local-recipes`, the two environments that carry conda-recipe-manager 0.10.6, and click 8.5.0 in every other environment that carries click except `dbgpt-sidecar` (8.1.8), so every environment that composes crm is held below the estate's click. Upstream `conda/conda-recipe-manager` caps click in its own `pyproject.toml` since #555 (2026-08-31): `click==8.4.1` at tag v0.10.6, `>=8.2.1,<=8.4.1` on `main` after #559. Stale in-repo wording, recorded as evidence: `pixi.toml:102` and `:2220`-`:2223` still call the pin `click==8.2.1` and #44 "the unpin PR" (the same wording at `:2120`, `:2152`, `:2203` and `:2446`) | `conda-forge/conda-recipe-manager-feedstock`, or `conda/conda-recipe-manager` if the dispatch finds the cap starts there (it has since #555). No open issue covers it, so the seed is `drafted` and never `tracking`. The draft names #44 (closed unmerged) and #46 (merged, cap `<=8.4.1`), and asks to lift the upper bound so click 8.5.x resolves: an unpinned `click`, or at least `<9` |
  | `sbom-python-agent-platform-co-solve` | `sbom-gaps:feature:python-agent-platform` | `sbom-gaps.md:23`; `docs/dreams/pyforge-unifying-strategy.md:806`-`:808` (langflow vs pandas / onnxruntime keeps the platform in its own environment); mason Story 13.1 (`langflow-base`'s onnxruntime pin, `done`) | `conda-forge/langflow-feedstock` (the dispatch re-solves to name the pin that still blocks) |
  | `staged-recipes-lfx-bundles-superseded` | `finding:mason-25.15` | mason Story 25.15's deferred row (`spec-25-15-five-duplicate-langflow-suite-directories-retire-into-recipes-langflow.md`, AC 9; minted on branch `chain-mason-retire-dups-2026-10-09`); `archive/docs/specs/langflow-conda-forge.md:155`-`:156` (#33977 `lfx-arxiv`, #33978 `lfx-docling`) | `conda-forge/staged-recipes`, kind `pr-close`: the operator closes their own PRs #33977 and #33978, since `langflow-feedstock` publishes both bundles |
  | `crm-sentinel-type-key-leak` | `finding:cfe-G121` | `.claude/skills/conda-forge-expert/SKILL.md` G121 (`:4384`); `CHANGELOG.md` v8.98.0; mason Stories 22.1 and 22.3 (12 `recipe.yaml` files carried `<conda_recipe_manager.types.SentinelType object at 0x…>` keys; crm 0.10.6 exits 100) | `conda/conda-recipe-manager` |
  | `crm-parse-crash-on-valid-indentation` | `finding:cfe-G93-addendum` | CFE `SKILL.md` G93 and its v8.99.1 addendum (`:3871`-`:3881`); `CHANGELOG.md` v8.99.1 (`recipes/mem0ai/recipe.yaml`: a comment deeper than its keys, crm 0.10.6 `IndexError` in `_construct_parse_tree`, surfaced as conda-smithy lint's ParsingException); mason Story 25.2 | `conda/conda-recipe-manager` (the parser; conda-smithy only surfaces it) |

- **The how-to.** `docs/how-to/track-upstream-todos.md`, a steward-owned how-to page. It tells the operator how to
  read the registry and file an item (paste the draft, then tell an agent "mark <id> filed at <url>"). It also covers
  tracking (and what an agent may refresh), resolving (naming the local follow-up), retiring (giving a reason), and
  what to do when the check names an uncovered `upstream` row. It also says, in one line, which gate keeps
  `docs/foundry/sbom-gaps.md` current with `pixi.toml` (AC 8). Add a row to `docs/map.yaml` (quadrant how-to, owner
  steward, kind authored) and regenerate `docs/MAP.md` with `docs-map-render`.

Ledger key: `67-4-upstream-tickets-for-the-gaps-that-need-one` (the mint slug; the title changed on 2026-10-10).
Type / Effort / Deps: feature / M / S-67.3 (done).

### Living CAP citations

- **Parent:** `spec-python-foundry-cutover` fnd:CUTOVR-CAP-13, "The SBOM is checkable". Its success reads "A tracked
  `docs/foundry/` gap list … gives every residual solve gap … a disposition — promote, won't-do or upstream — with an
  owner. Upstream filing is outward and operator-flipped". This registry is that filing record, with every outward step
  the operator's. fnd:CUTOVR-CAP-13 is also the CAP that owns `sbom-gaps.md`: Story 67.3 binds it, and `spec-pyforge-steward`
  only governs the files.
- **Guard, cited not extended:** `spec-pyforge-steward` STEWRD-CAP-5's closed `session_denials` list (Story 63.3). Story 85.8
  added `outward-git-push`, `outward-github-write`, `outward-package-submission` and `outward-mcp-submission`. This story
  adds no denial and no roster entry.
- **No new CAP.** The three non-SBOM seeds have the shape of an `upstream` row: a fix outside the estate that needs an
  owner outside it, which has been this story's "So that" since 2026-09-25. A second CAP would split one list across two
  contracts (spec memlog, 2026-10-10).
- **Flag.** Exempt as `detector-or-gate`. The registry and drafts are data and prose; the only behaviour is a check, and
  a gated check reads a silent green (fidelity-enforcement).

## Acceptance Criteria

- **(1) Schema.** Given the landed `docs/foundry/upstream-todos.yaml` When `pixi run -e pyforge-guild
  upstream-todos-check` runs Then it exits 0. Given a fixture registry with each of these defects When the check runs on
  it Then it exits 1 with one line naming the item and the rule:
  - a duplicate `id`;
  - an unknown `state`, `decided_by` or `target.kind`;
  - a missing `source`, `evidence`, `target`, `state`, `decided_by` or `date`;
  - `observed` on a `drafted` entry.
- **(2) Operator-only states.** Given fixtures with `filed`, `tracking`, `resolved` and `retired` entries When one carries
  `decided_by: agent`, or no `date`, Then the check exits 1 naming it. It also exits 1 when `filed` or `tracking` lacks
  an `https://` `issue_url`, `retired` lacks `reason`, or `resolved` lacks `local_follow_up`. The same entries with
  `decided_by: operator`, a date and their required field pass.
- **(3) Coverage of `sbom-gaps.md`.**
  - Given a fixture `sbom-gaps.md` whose fourth `upstream` row has no entry When the check runs Then it exits 1 naming
    the row and prints a `proposed` stub whose `source` is `sbom-gaps:<row id>`. Pasting the stub makes it exit 0.
  - Given an open entry whose source row is now `promote`, or gone, Then it exits 1. The same entry `retired` with a
    reason passes.
  - The check reads `sbom-gaps.md` only through `sbom_gap_derive.parse_gaps_document`. A test fails if the module
    defines its own row regex.
- **(4) Drafts.** Given a `drafted` entry whose draft file is missing, or lacks one of `## Title`, `## Body`, `##
  Reproduce or evidence`, `## Local workaround` and `## What resolution unblocks here`, When the check runs Then it
  exits 1 naming the file and the missing section.
- **(5) The seeds.** Given the landed registry Then it holds the six entries in the table above, each `drafted`,
  `decided_by: agent`, with at least one evidence path that exists in the tree (or a URL), a `target.repo`, and a draft
  passing (4). The two conda-recipe-manager entries name the crm version they were seen on (0.10.6). The `pr-close`
  draft names #33977 and #33978 and why they are superseded. `sbom-crm-click-cap` is `drafted`, never `tracking`: its
  `evidence` names feedstock PR #44 (closed unmerged), PR #46 (merged, `click >=8.2.1,<=8.4.1`), the feedstock's
  `recipe/meta.yaml`, click 8.5.0 as the latest, and the lock's 8.4.1 / 8.5.0 split; its draft asks to lift the
  `<=8.4.1` upper bound so click 8.5.x resolves. Each target's `verified` date records the read-only check made at
  dispatch.
- **(6) Could not run.** Given an unreadable or non-YAML registry, a missing `sbom-gaps.md`, or `yaml` not importable,
  When the check runs Then it exits 2 naming the cause: unknown, never green.
- **(7) Nothing leaves the repository.**
  - The check makes no network call: a test runs it with `socket.socket`, `subprocess.run`, `subprocess.Popen` and
    `urllib.request.urlopen` patched to raise, and it still exits 0 on the landed registry. An `ast` test asserts the
    module imports none of `subprocess`, `urllib`, `http`, `socket` or `requests`.
  - The story's run makes no `gh` write and no `git push` outside this repository, and opens, comments on or closes
    nothing upstream. The target checks are GETs only.
- **(8) Registered and documented.**
  - `python scripts/detectors.py --list` shows `upstream_todos_check` as `repo` scope with task
    `upstream-todos-check`.
  - `docs/reference/detectors.md` and `docs/how-to/pixi-tasks.md` are regenerated (`docs-detectors`,
    `docs-pixi-tasks`).
  - `docs/how-to/track-upstream-todos.md` exists with its `docs/map.yaml` row, and `docs/MAP.md` is regenerated.
  - The how-to states, in one line, that the gate keeping `docs/foundry/sbom-gaps.md` current with `pixi.toml` is
    `tests/scripts/test_sbom_gap_derive.py::test_live_document_matches_derivation`, run on every PR by the
    `scripts-suite` job of `.github/workflows/detectors.yml` and locally by `pr-preflight`'s
    `pyforge-doctor-scripts-test` leg, and that `sbom-gaps-check` is the pixi task that runs the same derivation by
    hand. The line names all four: the test node id, `scripts-suite`, `pyforge-doctor-scripts-test` and
    `sbom-gaps-check`.
  - `docs-map-hygiene-check`, `governance-currency` and `flag-gate-check --spec <this spec>` exit 0.
- **(9) Mutations fail the tests.** The tests for (2), (3) and (4) fail when the check stops enforcing the rule they
  test: return no finding for an operator-only state, skip the coverage loop, or skip the section check.

## Boundaries & Constraints

**Always:**
- Change only the Surface named in `epics.md` for this story. Use PyYAML (`pyforge-guild` carries it). The test file
  guards with `pytest.importorskip("yaml")`, as the `tests/scripts/test_docs_*` files do.
- Keep `scripts/sbom_gap_derive.py` and `docs/foundry/sbom-gaps.md` byte-identical. This story reads them and never
  edits them.
- Write evidence as paths with line numbers read at dispatch. Where a line moved since `6d5e84cb6b`, cite the new line.
- Reconcile co-governors before landing. Add the check and its test to `spec-pyforge-steward`'s `surface:` (a memlog
  decision, then the Spec's re-derive, as Story 67.3 did). Append a memlog entry on every Spec `spec-surface-check`
  names. Then `git add` and run one `python scripts/spec_surface_check.py --write-baseline --spec <project>/<spec>` per
  named Spec, re-run the check and read its exit code. Never a bare stamp.

**Never:**
- Never file, comment on, close or edit an issue or PR outside `rxm7706/local-recipes`, and never push outside it.
  Outward work is the operator's (AGENTS.md § Policy; Story 85.8).
- Never set `filed`, `tracking`, `resolved` or `retired` on a seed. Those are the operator's.
- Never add a `session_denials` entry or touch `.claude/hooks/pre-shell.py`.
- Never make `sbom-gaps-check` a detector or change its task in this story. Its gap is named below.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.
- Never flip any Epic 44 `blocked` key or `pyforge.cutover_root`, and never edit `rxm7706/python-foundry`.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|---|---|---|---|
| landed registry | six `drafted` seeds, three `upstream` rows covered | exit 0 | — |
| operator says "mark sbom-crm-click-cap filed at <url>" | agent edits the entry | `state: filed`, `decided_by: operator`, `date`, `issue_url`; old state in `history`; exit 0 | — |
| agent sets `filed` on its own | `decided_by: agent` | exit 1 naming the entry | fail loud |
| new `upstream` row in `sbom-gaps.md` | no entry | exit 1, `proposed` stub printed | paste the stub |
| source row turned `promote` | entry still `drafted` | exit 1 | retire with a reason, or re-point the source |
| `tracking` entry, upstream closed | agent refreshes by GET | `observed: {state: closed, …}`; state unchanged until the operator resolves it | — |
| draft missing a section | `drafted` entry | exit 1 naming file and section | fail loud |
| registry not YAML | parse error | exit 2 | unknown, never green |

</intent-contract>

## Binding

- Parent Spec capability: `spec-python-foundry-cutover` fnd:CUTOVR-CAP-13; cites `spec-pyforge-steward` STEWRD-CAP-5 (Story 85.8's
  outward denials).
- Dreams: `docs/dreams/pyforge-unifying-strategy.md` § *Where next* → *Consolidation — 2026-09-25* (the mint);
  `docs/dreams/pyforge-steward.md` § *Realization log*, the 2026-10-10 (upstream to-dos) entry (the re-scope).
- Ledger key: `67-4-upstream-tickets-for-the-gaps-that-need-one`.
- Ledger status: minted `blocked` 2026-09-25. Flipped `blocked` → `backlog` 2026-10-10 by the operator's ruling,
  through the Tier-3 feed and `sprint-ledger-sync --project steward --allow-regression`; the memlogs of both Specs
  record it.
- Spec: `../../../.memlog.md` and `../../../.memlog.md` record the ruling, the binding
  and the re-scope. No `SPEC.md` text changed, and no CAP was minted. The cutover Spec's Constraints sentence naming
  "STEWRD-CAP-13's upstream filing (Story 67.4)" among the outward items is corrected at its next `bmad-spec` pass, per that
  memlog.
- Surface: `docs/foundry/**`, `pixi.toml`, `environment.yaml` and the specs are already in Epic 67's `[epic_surfaces]`.
  The check, its test, the regenerated docs pages, the how-to, `docs/map.yaml` and `docs/MAP.md` are added to it with
  this re-scope.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` — expected: pass (the station's `verify_commands`).

**Manual checks (not a dispatch gate):**
- `pixi run -e pyforge-guild upstream-todos-check` — expected: exit 0 on the landed registry.
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_upstream_todos_check.py -q` — expected: pass.
- `pixi run -e pyforge-guild detectors-ci` — expected: no new finding against `main`, with `upstream_todos_check`
  among the scanned detectors.
- `pixi run -e pyforge-guild python scripts/flag_gate_check.py --spec
  _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-consolidates-one-laptop-sbom-one-cont/tickets/story-upstream-to-dos-are-tracked-in-the-repo-and-only-plan.md`
  — expected: `pass`.
- `grep -n 'test_sbom_gap_derive.py::test_live_document_matches_derivation' docs/how-to/track-upstream-todos.md` —
  expected: one line, which also names `scripts-suite`, `pyforge-doctor-scripts-test` and `sbom-gaps-check` (AC 8).

## Named, not fixed here

- `sbom-gaps-check` is not a registered detector: `scripts/detectors.py` does not discover it because its script is
  not named `*_check.py`, and no lane runs the task by name. The list is still gated. A `pixi.toml` change that adds a
  feature outside the SBOM, or a fat-only pin, reds `test_live_document_matches_derivation` in the Detectors
  `scripts-suite` job (every `pull_request`, no path filter) and in `pr-preflight`'s `pyforge-doctor-scripts-test`
  leg. PR #2008 went red that way on 2026-10-09 (`ca1c50d447` added the missing row). This story's check covers only
  the rows the file already has. A fix story was approved on 2026-10-10 on the premise that the list was ungated; the
  premise was disproved the same day and the story is not minted (spec-python-foundry-cutover memlog). The operator
  then ruled "Drop + note in 67.4": no registration story, and this story's how-to names the gate in one line (AC 8).
  The `detectors-ci` sweep only annotates (the Detectors workflow's repo-scope step exits 0 on findings), so the
  `scripts-suite` job is the stronger gate (both Specs' memlogs, 2026-10-10).

## Spec Change Log

- 2026-09-25: minted `blocked` as outward work (open one upstream issue per `upstream` row).
- 2026-10-10: re-scoped repo-only by the operator's ruling: type `chore` → `feature` (`flag-exempt:
  detector-or-gate`), effort S → M, title changed, Outward line removed; the ledger key moved `blocked` → `backlog`.
- 2026-10-10 (later): corrected the claim that `sbom-gaps-check` gates nothing. Its check runs on every PR through
  `test_live_document_matches_derivation`; no AC, status or ledger key changed.
- 2026-10-10 (latest): the operator ruled "Drop + note in 67.4". AC (8) gains one requirement: the how-to names, in
  one line, the test that gates `sbom-gaps.md`, the CI job and `pr-preflight` leg that run it, and `sbom-gaps-check`.
  No registration story is minted. Status, type, effort, Surface and ledger key are unchanged.
- 2026-10-10 (latest, operator correction): the `sbom-crm-click-cap` seed no longer suggests #44 could go straight to
  `tracking`. #44 is a feedstock PR closed unmerged on 2026-09-01; #46 replaced it and caps click `<=8.4.1`, which
  still excludes mcp's `>=8.4.2`. A refinement the same day: the latest click is 8.5.0, the feedstock's recipe is the
  v0 `recipe/meta.yaml`, and the lock holds the two crm environments at 8.4.1 while the rest are on 8.5.0, so the
  draft asks for a bound that lets click 8.5.x resolve. The seed's evidence and target cell and AC (5) say so. The
  stale `pixi.toml` wording is recorded as evidence, not edited.

## Review Triage Log

- No review has run yet.

## Criteria from v6 epics.md (Story 67.4)

As the operator,
I want every fix this estate needs from upstream listed in the repo with its evidence and a paste-ready draft, and to be the one who files, tracks and retires each,
So that a gap outside this estate has an owner outside it, and no agent writes outside this repository to get it one.

**Type:** feature • **Effort:** M • **Deps:** S-67.3 • **FR/AD:** fnd:CUTOVR-CAP-13 (the gap list, its `upstream` disposition and "upstream filing is outward and operator-flipped"); spec-pyforge-steward STEWRD-CAP-5 cited for the guard (Story 85.8's `outward-github-write` and `outward-git-push` denials) • Dream 2026-09-25 (campaign phase 3); steward Dream 2026-10-10 (upstream to-dos)
**Flag:** none — `flag-exempt: detector-or-gate` (the only behaviour is a repo-scope check; the registry and drafts are data and prose)
**Re-scoped 2026-10-10** (operator ruling, spec memlog): the story no longer opens issues. It keeps the list in the repo, and the ruling flipped its ledger key `blocked` → `backlog`; the key keeps its mint slug.
**Surface:** `docs/foundry/upstream-todos.yaml` (new), `docs/foundry/upstream-drafts/*.md` (new, one per drafted entry), `scripts/upstream_todos_check.py` (new; `DETECTOR = {"scope": "repo"}`, so `detectors-ci` runs it), `tests/scripts/test_upstream_todos_check.py` (new), `pixi.toml` (`[feature.guild-tasks.tasks.upstream-todos-check]`, read-only), `docs/reference/detectors.md` (regenerated by `docs-detectors`), `docs/how-to/pixi-tasks.md` (regenerated by `docs-pixi-tasks`), `docs/how-to/track-upstream-todos.md` (new) with its `docs/map.yaml` row (owner steward) and `docs/MAP.md` (regenerated by `docs-map-render`), `spec-pyforge-steward` `surface:` (the check and its test, as Story 67.3 added `scripts/sbom_gap_derive.py`, via a memlog decision and the Spec's re-derive), `environment.yaml` only if `pixi.toml`'s change moves it.
**Given** `docs/foundry/sbom-gaps.md` has three `upstream` rows (`feature:conda-smithy`, `feature:crm`, `feature:python-agent-platform`), and the 2026-10-10 ruling adds three items found in sessions: staged-recipes PRs #33977 and #33978, superseded by `langflow-feedstock` (mason Story 25.15's deferred row); conda-recipe-manager's leaked `SentinelType` key (CFE G121); and conda-recipe-manager's parse crash on a valid re-indented recipe, surfaced by conda-smithy's lint (CFE G93 addendum, v8.99.1, mason Story 25.2's `mem0ai`)
**When** this story lands
**Then** `docs/foundry/upstream-todos.yaml` holds one entry per item (`id`, `title`, `source`, `evidence`, `target` (the proposed tracker), `state`, `draft`, `issue_url`, `observed`, `decided_by`, `date`, and `reason` / `local_follow_up` where the state needs them), states from the closed set `proposed` → `drafted` → `filed` → `tracking` → `resolved` | `retired`. The six seeds are `drafted`, each with evidence paths and a paste-ready draft (title, body, repro or evidence, the local workaround, what resolution unblocks here). `upstream-todos-check` exits 1 naming the entry when an operator-only state (`filed`, `tracking`, `resolved`, `retired`) lacks `decided_by: operator` and a date, when `filed` or `tracking` lacks an `issue_url`, when `retired` lacks a `reason` or `resolved` a `local_follow_up`, when an `upstream` row of `sbom-gaps.md` has no entry (it prints a `proposed` stub to paste), when an open entry's `sbom-gaps` source row is gone or no longer `upstream`, or when a `drafted` entry's draft is missing or lacks a section; it exits 0 on the landed registry and 2 when a file cannot be read
**And** nothing leaves the repository: the check makes no network call (a test arms every outbound seam to raise), the story files, comments on and closes nothing, and an agent writes an operator-only state only when the operator says so in chat (Story 85.8's denials already refuse the outward forms); the how-to tells the operator how to file, track, resolve and retire an entry and what to say in chat for an agent to record it, and states in one line that the gate keeping `docs/foundry/sbom-gaps.md` current with `pixi.toml` is `tests/scripts/test_sbom_gap_derive.py::test_live_document_matches_derivation`, run on every PR by the `scripts-suite` job of `.github/workflows/detectors.yml` and locally by `pr-preflight`'s `pyforge-doctor-scripts-test` leg, and that `sbom-gaps-check` is the pixi task that runs the same derivation by hand (operator ruling 2026-10-10, "Drop + note in 67.4": no registration story); `governance-currency`, `docs-map-hygiene-check` and `flag-gate-check` stay green; `pixi run --frozen -e pyforge-steward pyforge-steward-test` and `pixi run --frozen -e pyforge-ci pytest tests/scripts/test_upstream_todos_check.py` green
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `CUTOVR-CAP-13`. Restored on the evidence of `archive-v6/epics.md` line 4656, the archived Story 67.4's `**FR/AD:**` field: fnd:CAP-13 (the gap list, its `upstream` disposition and "upstream filing is outward and operator-flipped"); spec-pyforge-steward CAP-5 cit
