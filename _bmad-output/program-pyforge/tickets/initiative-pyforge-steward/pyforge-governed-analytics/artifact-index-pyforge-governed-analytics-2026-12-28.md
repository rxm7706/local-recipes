---
title: "pyforge-governed-analytics: the artifacts of the plan and the skill that produced each"
date: "2026-12-28"
---

# Artifact index

Every artifact of the planning package, the installed BMAD 7.3 skill that produced it, and how it ran. Paths in this folder are
relative to it; others are relative to the repository root. Every skill ran headless in the planning session, which started no
other session and no subagent; where a skill has no headless path, the row says so. Operator steer 5 (the desktop developer profile, 2026-12-28) amended the
artifacts below through the same skills, in the same order; the rows marked *steer 5* name what it added.

## Seed and research

Copy of the operator's prompt; two Downloads paths rewritten to the checked-in BRD; original sha256 c1b64942bad64a9f3f9a20493bcb03be5e9d5100fe9a5bbed790f6f356f7075a.

| Artifact | Producing skill | How it ran |
|---|---|---|
| `research/seed-prompt-bmad-7-3-single-shot-governed-analytics-2026-12-28.md` | none: the operator's seed prompt | research copy; two Downloads paths rewritten to the checked-in BRD |
| `research/seed-brd-nebari-ocp-path-a-zero-helm.md` | none: the operator's BRD, copied verbatim | — |
| `docs/dreams/pyforge-governed-analytics.md` (Dream) | `bmad-agent-analyst` (Mary) | headless; the operator's rulings word for word |
| `research/research-governed-analytics-stack/research-governed-analytics-stack.md`, `claims.md` | `bmad-deep-recon`, for `bmad-agent-analyst` | headless; public web research with URL and access date; no researcher isolation (one session); an addendum records the companion recipes PR #61 corrections |
| the same report, § 9 (*steer 5*: SQLite, LocalExecutor, local spawner, process-compose and WSL2, each with its source) | `bmad-deep-recon` | headless addendum; public docs and package indexes read by shell |

## Ideation

| Artifact | Producing skill | How it ran |
|---|---|---|
| `ideation/brainstorm-governed-analytics/ideas.md` | `bmad-brainstorming` | autonomous mode in-session; its ideas folder is written by one mind, not a panel of subagents |
| `ideation/advanced-elicitation-locked-defaults/` (4 files) | `bmad-advanced-elicitation`, for `bmad-agent-analyst` | headless full review; no fresh readers (one session) |
| `ideation/party-mode-roundtable-governed-analytics.md` | `bmad-party-mode` | `--non-interactive`, session mode: one mind voicing seven agents |
| — | `bmad-forge-idea` | **not run**: it has no headless path |

## Product

| Artifact | Producing skill | How it ran |
|---|---|---|
| `brief-pyforge-governed-analytics-2026-12-28/brief-pyforge-governed-analytics.md` | `bmad-agent-analyst` (Mary) through `bmad-facilitate` | headless |
| `prfaq-pyforge-governed-analytics-2026-12-28/prfaq-pyforge-governed-analytics.md` | `bmad-agent-analyst` (Mary) through `bmad-facilitate` | headless |
| `prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md` | `bmad-agent-pm` (John) through `bmad-facilitate` | headless |
| `ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md` | `bmad-agent-ux-designer` (Sally) through `bmad-facilitate` | headless |
| *steer 5* amendments: brief (persona Desi), press release (a FAQ), PRD (Objective 4, OKR-8 and OKR-9, INV-13, NFR-13 and NFR-14, UJ-12, `E14`), design system (the developer experience) | the same skills as each document | headless; each document's Amendments section names the change |

## Architecture

| Artifact | Producing skill | How it ran |
|---|---|---|
| `arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md` | `bmad-agent-architect` (Winston) through `bmad-facilitate` | headless |
| `arch-spine-pyforge-governed-analytics-2026-12-28/package-inventory.md` | `bmad-agent-architect` (Winston) | headless; 48 rows with CEP-13 specs; amended with the companion recipes PR's measured results ([#61](https://github.com/rxm7706/local-recipes/pull/61): 40 consume, 3 local higher-pin, 5 new, 3 supporting), which also amended the spine (pyforge-governed-analytics:AD-8, pyforge-governed-analytics:AD-17 and pyforge-governed-analytics:AD-22), the threat model (T-6, T-6b), the PRD's packaging decision and amendments, the ready-to-build file and the research report's addendum |
| `arch-spine-pyforge-governed-analytics-2026-12-28/threat-model.md` | `bmad-agent-architect` (Winston), on the security-review template | headless |
| *steer 5* amendments: spine (`pyforge-governed-analytics:AD-25` to `pyforge-governed-analytics:AD-28`, the `deploy/desktop/` profile), threat model, package inventory (desktop tooling) | `bmad-agent-architect` (Winston) | headless |

## Test architecture

| Artifact | Producing skill | How it ran |
|---|---|---|
| — | `bmad-tea` | routes to the workflows below |
| `test-design-pyforge-governed-analytics-2026-12-28/test-framework.md` | `bmad-tea-framework` (Murat) | headless; framework decision and layout, no code |
| `test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md` | `bmad-tea-test-design` (Murat) | headless |
| `test-design-pyforge-governed-analytics-2026-12-28/features/` (21 files, 155 scenarios; *steer 5* added `desktop_profile.feature` and tagged 38 scenarios `@estate_only`; review fixes added HAR-10 to HAR-13, SUP-16 to SUP-20, PRT-09 to PRT-12, SST-06 and SST-07) | `bmad-tea-automate` (Murat) | spec output only |
| `test-design-pyforge-governed-analytics-2026-12-28/playwright-specs/` (13 files; *steer 5* added `desktop_profile.spec.md` and the `local` target) | `bmad-tea-automate` (Murat) | spec output only |
| `test-design-pyforge-governed-analytics-2026-12-28/nfr-assessment.md` | `bmad-tea-nfr` (Murat) | headless; a planning-stage assessment, no evidence yet |
| `test-design-pyforge-governed-analytics-2026-12-28/traceability-matrix-pyforge-governed-analytics.md`, `gate-decision-pyforge-governed-analytics.json` | `bmad-tea-trace` | Create mode, planning run; gate NOT EVALUATED |
| `test-design-pyforge-governed-analytics-2026-12-28/test-review-pyforge-governed-analytics.md` | `bmad-tea-test-review` | headless, spec-level |
| — | `bmad-tea-evaluate` | **not run**: it scores an AI agent through `eval-quality` with live trials and the adopter's confirmation; the plan has no such target |

## Tickets and readiness

| Artifact | Producing skill | How it ran |
|---|---|---|
| steward's `.memlog.md` decisions, capability lines and Constraints line in `initiative-pyforge-steward.md`, `capabilities-pyforge-steward.md` | `bmad-agent-po` | headless; memlog first |
| `docs/foundry/capability-id-map.yaml`, `docs/foundry/capability-ledger.yaml` (14 rows each, prefix `GOVANL`; GOVANL-CAP-14 from steer 5) | `bmad-agent-po` | rows in the form of the products before; `steward cutover plan --check` exits 0 |
| Epics 226 to 239 in steward's `tickets/tickets.toml`, 14 epic folders, 42 Story files (Epic 239 and Stories 239.1 to 239.8 from steer 5; Stories 226.6, 227.6 and 236.2 from the 2026-12-28 review fixes) | `bmad-agent-po` with `_bmad/method/scripts/tickets.py add` and `pull` | headless |
| `[epic_surfaces]` 226 to 239 in steward's `marshal-policy.toml` | `bmad-agent-po` | — |
| `ready-to-build-pyforge-governed-analytics-2026-12-28.md` | `bmad-agent-po` | implementation readiness, wave and sprint plan, course correction |
| `reviews/review-closing-2026-12-28.md` | `bmad-review` | lenses run sequentially in the same session; not the independent review the rules ask for |
| `reviews/review-independent-2026-12-28.md` | independent reader | compared the plan with the shared page and the other products; findings GA-01 to GA-19 |
| `docs/reference/roadmap.md`, `docs/governance/flag-inventory/pyforge-steward.md`, steward's `test-architecture.md` | generators: `scripts/docs_roadmap.py`, `flag-inventory`, `scripts/bmad_tea_playwright.py` | derived |

## Decks

| Artifact | Producing skill | How it ran |
|---|---|---|
| `presentations/pyforge-governed-analytics/src/marp/` (executive summary, architecture deck, infographic, HTML render; the desktop profile folded in) | `bmad-agent-herald` with herald's deck tasks | repo-first; `deck-export`, `deck-facts`, `deck-currency` (current); not published |
| `presentations/pyforge-governed-analytics/project/` (the poster to the infographic standard, the slide prototype, the executive summary, the Infographic Deck), the React deck engine and its fragments, `src/pptx/` (two exports) | `bmad-agent-herald` with herald's deck tasks | repo-first, the station family's refresh run: `deck-facts`, `npm run extract` and `build`, `deck-trio --deck`, `deck-export --format all`, `deck-currency` (current), `deck-qa` (both gates ok); held in herald's deck roster and listed on the Pages site (operator choice, 2026-12-28); not published to claude.ai |
