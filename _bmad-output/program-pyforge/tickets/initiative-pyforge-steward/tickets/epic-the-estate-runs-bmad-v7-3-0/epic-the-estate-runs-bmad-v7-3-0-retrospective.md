---
epic: epic-the-estate-runs-bmad-v7-3-0
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: steward Epic 170, the estate runs BMAD v7.3.0

## Epic summary

- Tickets: five Stories, 170.1 to 170.5, all `done` (`tickets.py status` on the epic folder: total 5, done 5). No `built` row and no pending ticket. The epic file has no `status` key.
- Criteria: declared, the epic file's `## Requirements` and `## Done when` (lines 33 to 36).
- Sources checked: the epic file and its `.memlog.md`; `tickets.toml`; the Story files, the plans of 170.1, 170.2, 170.3 and 170.5, and the result file of 170.4; the module set, `skills-lock.json`, the skill folders, `upgrade.py`, `upstream-todos.yaml`; the commits of pull request 12 (merge `506a2822a9`). No review report of these five Stories was found.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: a skill is dropped only when no locked module asks for it.** The estate dropped `bmad-build-auto` (170.5), and bmad-loop's module record requires it (`docs/foundry/upstream-todos.yaml:345` to `:354`, read at upstream on 2026-12-23). The module set holds bmad-loop without that record, so no check reads the need. Proposed: before a row of the module set drops a skill, the apply reads the `required_skills` of each source's module record and names each one that asks for it.
2. **Automated check: a deprecated skill's overrides move with its work.** `bmad-agent-dev` reads neither Build override, so 170.3 moved the settings by hand. v7.3.0 still ships both skills, and the apply's retired-name rule skips a name the target still ships (`upgrade.py:739`). Proposed: the upgrade's pre-flight names each `_bmad/custom/<skill>.toml` whose skill the target deprecates.
3. **Automated check: a rule text does not name a parked verb as the launcher.** 170.3's review found, as a major finding, that the front-door fact said `factory spin` launches the skill while `spin` is parked. Proposed: `governance-currency` reads the parked verbs and reports a fact that names one.
4. **Automated check: a review on record says what it found.** 170.2, 170.4 and 170.5 each record that reviews ran in two passes and state no verdict and no finding. Proposed: `story-status-check` reports a `done` record whose review section states no verdict.
5. **Automated check: every requirement of a Story has a proof row.** 170.4's Story lists a "skills cli" requirement, and its result table has no row for it. A test added with Story 172.1 now holds the clause (`tests/meta/test_bmad_method_pin.py:219`). Proposed: the close of a Story reports a requirement id and clause with no row.
6. **Automated check: an epic whose Stories have started carries a `status`.** Already proposed in steward Epic 171's retrospective; this epic file is a case of it.

No line of `AGENTS.md` was judged stale here, and none is proposed for it.

## Optional code follow-ups

- The apply removes only a retired name the lock holds (`upgrade.py:1298`), so a retired skill with no lock row keeps its folder and links. 170.1's review left it; no ledger row holds it.
- No test holds "no live caller reads a file of either skill": `test_deprecated_build_skills_gone.py` covers the module set, the lock, the skill folders, the Cursor rules and `_bmad/custom`.
- The review eval now reads `bmad-review`'s edge-case lens, and no paid twin run has measured it (170.5's Result).

## Verdict

`accepted-with-open-items`. Both `## Done when` lines hold as far as this run read them. Every Story is `done`; STEWRD-CAP-196, CAP-209, CAP-210 and CAP-211 each read `shipped` in `docs/foundry/capability-id-map.yaml`. The five BMAD-METHOD rows of the module set read `ref = "v7.3.0"`. No folder, harness link, Cursor rule, `_bmad/custom` file or lock row of `bmad-build` or `bmad-build-auto` exists. All seven requirement copies equal the initiative ticket's lines. No row of steward's ledger names a Story of this epic.

A closure check will have to weigh:

- **"No live caller reads a file of either."** A search of the stations' sources, `scripts/`, the workflows, `pixi.toml` and `.claude/settings.json` showed only comments, docstrings, release data and a log marker. The installed `bmad-loop-setup/SKILL.md:58` still says the orchestrator invokes `bmad-build-auto`. Marshal's loop verbs are parked (`core/status.py:426`), and the upstream item that would clear it reads `proposed`.
- **Thin review records** (item 4 above): the records of 170.2, 170.4 and 170.5 give one line each, with no verdict and no finding.
- **170.4's evidence is from before build 1.** Its Result names the 7.3.0 build 0 records; `pixi.lock` now names build 1 only (Epic 172).

Left to the operator: whether to file the bmad-loop item upstream, and the paid run of the review eval.

## Assumptions

- The scope is the epic alone.
- No gate, suite or installer was run; the tree, the lock and the records were read.
- The search for live callers left out tests, dated records, presentations and recipes.
