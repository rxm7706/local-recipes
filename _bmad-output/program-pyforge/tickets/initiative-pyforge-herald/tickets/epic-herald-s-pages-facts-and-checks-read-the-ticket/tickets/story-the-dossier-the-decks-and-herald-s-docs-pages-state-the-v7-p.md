---
id: 6
type: story
title: "the dossier, the decks and herald's docs pages state the v7 present"
parent: epic-herald-s-pages-facts-and-checks-read-the-ticket
covers: [HERALD-CAP-64, HERALD-CAP-65, HERALD-CAP-66]
okrs: []
invariants: []
created: '2026-12-18'
story: 74-6-the-dossier-the-decks-and-herald-s-docs-pages-state-the-v7-present
spec: spec-pyforge-herald
difficulty: 'high'
surface: ["docs-site/src/content/dossier/dossier.yml", "presentations/", "docs/how-to/presentation-deck.md", "docs/how-to/troubleshoot-herald-moments.md", "docs/reference/herald-web-dashboard.md", "docs/reference/herald-webhook-endpoint.md", "docs/explanation/herald-four-moments.md", "docs/how-to/run-herald-live-backend-locally.md", "docs/how-to/record-progress-claims-and-notices-with-herald.md", "docs/how-to/deploy-the-docs-site-to-github-enterprise-pages.md", "src/shared/packages/pyforge-herald/tests/meta/test_v7_present_wording.py", "src/shared/packages/pyforge-herald/tests/meta/data/", "scripts/v6_planning_path_baseline.toml", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/prd-pyforge-herald-2026-08-01/prd-pyforge-herald-2026-08-01.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/architecture-pyforge-herald-2026-08-01/architecture-pyforge-herald-2026-08-01.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-herald-s-pages-facts-and-checks-read-the-ticket/epic-herald-s-pages-facts-and-checks-read-the-ticket.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - scripts/deck_currency.py
  - scripts/v6_planning_path_baseline.toml
  - docs/how-to/presentation-deck.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/projects/pyforge-doctor/CHAIN-CURRENCY-RUNBOOK.md
after: [1, 2, 3, 4, 5]
refined: true
hitl: false
risk: low
---

# the dossier, the decks and herald's docs pages state the v7 present

## Description

The refresh run after the move: the dossier, the ten station decks, the agentic-SDLC deck and herald's docs pages describe the chain the estate runs on. No page teaches a sprint ledger, an `epics.md` or a `SPEC.md` that no longer exists.

## Requirements

- **HERALD-CAP-65 — Decks current:** WHEN the refresh run ends, `scripts/deck_currency.py --root . --json` shall print the verdict `current`.
- **HERALD-CAP-66 — Facts re-derived:** WHEN the refresh run re-derives the decks, `herald deck sync-all` shall rewrite each derived file whose inputs moved.
- **HERALD-CAP-66 — Sync settles:** WHEN `herald deck sync-all` runs again on unchanged inputs, `herald deck sync-all` shall write no file.
- **HERALD-CAP-64 — Dossier present:** WHEN the refresh run ends, the dossier shall describe the v7 chain that the estate runs on.
- **HERALD-CAP-64 — Seed:** The dossier shall name the foundry seed as the Dream, the initiative ticket and that ticket's memlog.
- **HERALD-CAP-64 — Program:** The dossier shall state that the program holds nine initiatives and eighteen Specs.
- **HERALD-CAP-65 — Skill paths:** Each refreshed page and deck shall name a skill at its path under `.agents/skills/`.
- **HERALD-CAP-65 — Prefixed ids:** Each refreshed page and deck shall cite a capability by its prefixed id.
- **HERALD-CAP-65 — No ids:** The refreshed pages and decks shall name no Story, Epic or pull-request id.
- **HERALD-CAP-65 — No narrative:** The refreshed pages and decks shall describe the present, never the move as a dated story.
- **HERALD-CAP-65 — Test scope:** The wording test shall read the dossier, each `presentations/pyforge-*/` deck's `facts.yaml`, `README.md` and `src/` files, and the listed docs pages.
- **HERALD-CAP-65 — No derived files:** The wording test shall read no file under a deck's `project/` or `public/` folder.
- **HERALD-CAP-65 — Wording test:** IF a listed page holds a retired name on a line outside the kept list, THEN `test_v7_present_wording.py` shall fail naming the file and line.
- **HERALD-CAP-65 — Kept list shrinks:** IF a kept row names a line that holds no retired name, THEN `test_v7_present_wording.py` shall fail.
- **HERALD-CAP-65 — Kept reasons:** WHEN the build session adds a kept row, the build session shall give the row a reason that the line states history.
- **HERALD-CAP-65 — Red first:** WHEN the build session writes the wording test, the build session shall show it red on a planted line in a fixture page first.
- **HERALD-CAP-65 — No archive read:** The wording test shall read no file under `archive/`.
- **HERALD-CAP-65 — CAP-2 decision:** WHEN the build session rewords HERALD-CAP-2's phrase on the sprint ledgers, `bmad-agent-po` shall record that decision in herald's `.memlog.md` before the line changes.
- **HERALD-CAP-65 — CAP-2 present:** WHEN the refresh run ends, the requirement line HERALD-CAP-2 shall name no sprint ledger.
- **HERALD-CAP-66 — Chain current:** WHEN new memlog decisions date herald's Spec stage after its PRD, the build session shall reconcile the PRD and architecture by the chain-currency runbook.
- **HERALD-CAP-66 — Dates move:** WHEN the build session rewrites a docs page, the build session shall move that page's `verified:` date.
- **HERALD-CAP-66 — Baseline rows:** WHEN the refresh run ends, herald's group of the guard's baseline shall hold no row whose reason names Story 74.6.
- **HERALD-CAP-66 — Archive untouched:** WHILE the refresh run runs, the build session shall leave each deck under `archive/presentations/` unchanged.
- **HERALD-CAP-66 — No publish:** WHILE the refresh run runs, the build session shall republish no poster or artifact.
- **HERALD-CAP-66 — Docs currency:** WHEN the refresh run ends, doctor's documentation currency check shall pass on each rewritten docs page.
- **HERALD-CAP-66 — Human review:** WHEN the refresh run ends, a person shall review the run once before it lands.
- **HERALD-CAP-66 — Suites pass:** WHEN the refresh run ends, `pyforge-herald-live-test` shall exit 0 in the `pyforge-herald` environment.
- **HERALD-CAP-66 — Pages build:** WHEN the refresh run ends, `pages-check` shall exit 0 in the `site` environment.
- **HERALD-CAP-66 — Other stations:** IF another station's check fails on an unrefreshed page, THEN the build session shall stop with a question naming the check and page.

## Invariants & Boundaries

- Must not change: a deck under `archive/presentations/`, the published posters (the operator republishes them), or a file another station's Spec governs, except the listed docs pages doctor governs and doctor's memlog lines that reconcile them.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| Decks current | the repo decks after the run | `"verdict": "current"` | `python scripts/deck_currency.py --root . --json` |
| Sync settles | a second `herald deck sync-all` on unchanged inputs | no file written | `git status --short` empty after the second run |
| Wording test | a planted line `SPEC.md` in a fixture page | exit 1 naming the file and line | `pixi run --frozen -e pyforge-herald python -m pytest src/shared/packages/pyforge-herald/tests/meta/test_v7_present_wording.py` |
| Wording test, tree | the refreshed tree | exit 0 | the same command |
| Herald suites | herald's suite and its live half | exit 0 | `pixi run -e pyforge-herald pyforge-herald-live-test` (with `tests/unit/test_dossier_structure.py` and `tests/unit/test_deck_history.py`) |
| Pages | the docs site | exit 0 | `pixi run -e site pages-check` |
| Docs currency | the rewritten docs pages | pass | `pixi run -e pyforge-guild docs-currency-check` exits 0 |
| CAP-2 | `initiative-pyforge-herald.md`, HERALD-CAP-2 | names no sprint ledger; a decision on the memlog first | `git log -p` on the ticket and the memlog |
| Chain current | herald's spine | current | `pixi run -e pyforge-guild chain-currency-sweep-check` exits 0 |
| Baseline rows | herald's lane of `scripts/v6_planning_path_baseline.toml` | no row names Story 74.6 | `pixi run -e pyforge-guild v6-planning-path-check` exits 0 |

Verify: `python scripts/deck_currency.py --root . --json` prints `"verdict": "current"`, and `pixi run -e pyforge-guild detectors-ci` exits 0.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-herald-s-pages-facts-and-checks-read-the-ticket/epic-herald-s-pages-facts-and-checks-read-the-ticket.md, section Description (HARD boundaries)
- history — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/archive-v6/epics.md, section Story 74.6
- rulings — docs/dreams/pyforge-steward.md, entry "2026-12-18 — The operator releases the 21 Stories held until the merge, and rules on the move's follow-ups"

## Notes

- needs: marshal:139.1
- needs: marshal:139.2
- needs: marshal:139.3
- needs: marshal:139.4
- needs: marshal:139.5
- needs: marshal:139.6
- needs: marshal:139.7
- needs: marshal:139.8
- needs: marshal:139.9
- needs: marshal:139.10
- needs: marshal:139.11
- needs: marshal:139.12
- needs: marshal:139.13
- needs: marshal:139.14
- needs: marshal:139.15
- needs: marshal:139.16
- needs: marshal:139.17
- needs: marshal:139.18
- needs: marshal:139.19
- needs: marshal:139.20
- needs: marshal:139.21
- needs: marshal:139.22
- needs: marshal:139.23
- needs: marshal:139.25
- needs: marshal:139.26
- needs: marshal:139.27
- needs: marshal:139.28
- needs: marshal:139.29
- needs: marshal:139.30
- needs: doctor:83.*
- needs: scribe:44.*
- needs: steward:164.*
- needs: steward:165.*
- v6 Deps names 165.9, which is no story of this station
- Decision: 2026-12-18 — operator ruling (df), 'Drop the wait on 139.24 (Recommended)'. The lead reads it as: this ticket waits on the 29 done tickets of marshal Epic 139, not on 139.24, which waits on a bmad-loop release; when 139.24 retires the sprint feed, the pages get a small follow-up refresh.
- Decision: 2026-12-10 — operator ruling (bi), 'You republish all ten after 74.6 (Recommended)': the operator republishes the ten posters from the repo decks once this ticket's pull request has merged and `deck_currency.py` reports current.
- Docs pages the wording test reads: `docs/how-to/presentation-deck.md`, `docs/how-to/troubleshoot-herald-moments.md`, `docs/reference/herald-web-dashboard.md`, `docs/reference/herald-webhook-endpoint.md`, `docs/explanation/herald-four-moments.md`, `docs/how-to/run-herald-live-backend-locally.md`, `docs/how-to/record-progress-claims-and-notices-with-herald.md` and `docs/how-to/deploy-the-docs-site-to-github-enterprise-pages.md`. It never reads a deck's derived `project/` or `public/` files.
- Counted 2026-12-18 at `572b6fed50`: `deck_currency.py` reports 66 findings and the verdict `drifted`; one sits outside the station decks, in `presentations/llm-knowledge-bases/`.
- HERALD-CAP-2's phrase "the sprint ledgers and run journals" is the one herald's memlog says this ticket rewords; the v6 text names it in its FR/AD line.
- Herald's Spec governs the files under `presentations/` and the dossier. Doctor's Spec governs six of the listed pages: `presentation-deck.md`, `troubleshoot-herald-moments.md`, `herald-four-moments.md`, `run-herald-live-backend-locally.md`, `record-progress-claims-and-notices-with-herald.md` and `deploy-the-docs-site-to-github-enterprise-pages.md`. Drift on any of them takes a `Surface reconcile` line on the governing memlog, naming each path, and a scoped stamp.
- Retired names the wording test lists: `sprint-status-ledger.yaml`, `epics.md`, `SPEC.md`, `bmad-spec`, `sprint-ledger-sync`, `.claude/skills/` and `docs/governance/spec-`.
- Assumption: herald's group of the guard's baseline held 87 rows on 2026-12-18 at `572b6fed50`: 41 name Story 74.6 and go; 42 compiled skill version folders and 4 files that must name the v6 store keep their reasons. The Epic's "empty" reads as empty of this Story's rows.
