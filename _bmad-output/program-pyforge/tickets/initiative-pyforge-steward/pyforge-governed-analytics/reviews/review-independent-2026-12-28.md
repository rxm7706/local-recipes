Citations of architecture decisions in this copy are qualified as `pyforge-governed-analytics:AD-n` so `ad-citation-check` can resolve them. The source review used bare `AD-n`.

# Independent review of draft PR #62 — governed-analytics planning package

- **Repository:** `rxm7706/local-recipes`
- **PR:** https://github.com/rxm7706/local-recipes/pull/62 (draft; label `maintenance`)
- **Head:** `5722db13c2501fbe41138c310fa77f999c082487` (`plan/governed-analytics-bmad-73`)
- **Base:** `60a244c2fbf1e7240df15e67404359f6f882520e` (`main`)
- **Reviewer:** independent reader who wrote none of the package
- **Date:** 2026-12-28
- **Review worktree:** detached at the head SHA under the scratch folder (removed after this file was written)
- **Scope:** planning package under `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/` (`pyforge-governed-analytics/` and `tickets/epic-pyforge-governed-analytics-*`), `docs/dreams`, capability-id-map and ledger rows, `presentations/pyforge-governed-analytics`, `docs-site` `site.yml`, tests/features added by the PR

This review changed nothing in the PR worktree, the primary checkout, GitHub, tickets, or team memory.

## Verdict

**Not ready** to build, and **ready with fixes** only as a planning draft whose own readiness file already marks the release unlocked.

The mechanical chain is in good shape: 14 epics, 39 Stories, 79 requirements, FR tags at `FR-(n+98)`, story covers inside epic covers, detectors green, companion-PR corrections folded, seed BRD preserved verbatim. The release bar on `docs/how-to/plan-and-build-a-pyforge-product.md` is not met. Level 1 lines 3, 6, 8 and 9 stay open. Line 2 reads as Written while the shared page requires a review file for each named document and names a naming study. A Wave 0 builder who follows Story 227.1 and `GOVANL-REQ-9` would ship a harness with three targets, while the spine, the test design, the framework and Story 239.7 require `local`. Companion PR #61 is still an open draft, so 226.1 is not delivered.

No finding is a **blocker** of the planning PR itself (the PR is planning-only, CI green, and correctly refuses a merge until Stories are approved). Several **majors** would mislead a builder or leave Level 1 closed in words while the bar is open.

| Severity | Count |
|---|---|
| blocker | 0 |
| major | 9 |
| minor | 10 |

## Checks run (scratch worktree only)

| Check | Command | Exit |
|---|---|---|
| spec-lint | `pixi run -e pyforge-guild spec-lint-check` | 0 |
| story covers | `pixi run -e pyforge-guild story-covers-check` | 0 |
| AD citations | `pixi run -e pyforge-guild ad-citation-check` | 0 (baselined issues unchanged; no new) |
| flag gate | `pixi run -e pyforge-guild flag-gate-check` | 0 |
| ticket trace | `pixi run -e pyforge-guild ticket-trace-check` | 0 (steward: 510 requirement ids, no gap) |
| spec surface | `pixi run -e pyforge-guild python -m pyforge.doctor.sources spec-surface` | 0 (`every tracked file governed or allowlisted; no drift`; pre-existing atlas/marshal/scribe warnings) |
| deck facts | `pixi run -e pyforge-guild deck-facts -- pyforge-governed-analytics --check` | 0 (advisory; 0 unmarked, 0 mismatch, 9 drifted volatile fleet/recipe counts, 124/124 facts) |
| deck currency | `pixi run -e pyforge-guild deck-currency -- --deck pyforge-governed-analytics` | 0 (`current: 0 finding(s)`; 8 volatile counts reported, never a verdict) |
| seed BRD copy | `diff` of Downloads seed vs `research/seed-brd-nebari-ocp-path-a-zero-helm.md` | 0 (verbatim) |

Not run: full `pr-preflight` (one per machine; CI already green). Pixi created `.pixi` only inside the scratch worktree.

Mechanical recount on the head tree:

- 14 epic folders, 39 Story files, all with `## Feature Flag Pre-Build Gate`, Given/When/Then, a red-first note, a Verify line that names exit 0 (`exits 0` or `exit 0`), `surface:`, and `flag-exempt: standalone-product`.
- 79 `GOVANL-REQ` lines, each with a `GOVANL-CAP`; FR offset exact on the initiative ticket, the PRD epic map, the FR register, and every epic/Story file.
- No `E0x-Lnn` in ticket files or feature files. Trace keeps `E0x-Lnn` as a PRD-line column beside `GOVANL-REQ`.
- 21 feature files, 140 unique scenarios: P0 65 / P1 55 / P2 20. Levels: integration 45, contract 24, e2e 26, security 22, chaos 5, unit 5, perf 3, a11y 3, admission 7.
- `@estate_only`: 38. Local-run simulation deselecting `estate_only`, `admission`, `chaos`, `deployed_only`, `ci_only`: 54 run, 86 deselected. Matches the test design.
- Dual-state `@flag_on` / `@flag_off` present on the flagged feature files (portal, inventory, git remote, AutoSys proxy, lineage, nebi, desktop option B).
- Diff vs base: 240 files, +21809 / −44. No `recipes/`, no knowledge-packs, pipeline-workbench, or machine-setup paths.
- Memlogs compared with base `60a244c2f`: doctor, guild, herald, steward gained lines; none of the nine initiative memlogs dropped a base line.
- Secrets grep of the diff: no credential material. `SUPERSET_SECRET_KEY` appears as requirement text.
- Companion PR #61: still **OPEN**, draft, unmerged (`headRefOid` `b5be1ad5c`).
- PR #62 CI: detectors, lint-types, station live tests and related checks **SUCCESS**; draft.

## Scope answers

### 1. Fidelity to the seed BRD

The seed is preserved verbatim. The six BRD mandates survive as INV-1 to INV-11 (INV-12 and INV-13 are later additions). The eight managed services, Redis usage map, two-namespace split, `workload-runner`, NetworkPolicy, `Containerfile.pixi-ubi9`, zero Helm, pristine upstream, and the dual git paths are in the PRD. Wave letters are remapped with a BRD-wave crosswalk (operator 1A merges BRD 1A+1B). Documented refinements, not silent drops: `S3ArchiveDagBundle` instead of `S3DagBundle`; Marquez out of Wave 2; Keycloak as optional overlay.

Operator locked defaults **OQ-01..OQ-09** (brief numbering) map on the spine to pyforge-governed-analytics:AD-1..pyforge-governed-analytics:AD-12 and pyforge-governed-analytics:AD-8, with BRD OQ-01..OQ-07 kept under the `BRD OQ-*` names. pyforge-governed-analytics:AD-25..pyforge-governed-analytics:AD-28 record operator steer 5.

PR #61 corrections are folded in the inventory: nebi `linux-64`, waffle and frames feedstocks, zot 2.1.24, skillsctl PyPI name risk, CVE-2026-49298 as airflow-core, pyarrow-feedstock, Superset’s own lock. Closing-review A-07 (“pyarrow still verify”) is stale against inventory row 45 (`cf`).

Nothing required by the BRD is missing from the planning set. Several **shared first-release** items that the BRD does not name are missing (F-01, F-02, CSRF, session lifetime, estate operator guide). Those are bar gaps, not BRD drops.

### 2. ID regeneration (Wave 2)

`E0x-Lnn` → `GOVANL-REQ-1..79` (`FR-99..FR-177`) holds on tickets, PRD, Stories and features. Every requirement traces to a CAP. Every Story cover sits in its epic covers (`story-covers-check` 0, `ticket-trace-check` 0). FR offset `FR-(n+98)` is consistent. Historical memlog mint lines still say `FR-1..FR-79`; later uniqueness lines move the tags. That is historical prose, not a live ticket id.

### 3. Cross-artifact consistency

Counts 14 / 39 / 37 v1 / 140 scenarios / 54 local agree in the ready-to-build file, the test design, the artifact index, and the PR body. They do **not** agree in `docs/dreams/README.md` (still 31 Stories, Epics 226 to 238) or in the test review (“31 Story files”). The target-count story is split: REQ-9 and Story 227.1 still say three targets; pyforge-governed-analytics:AD-14’s body, the test design, the framework and 239.7 add `local`; the framework also names `deployed-test`. Deck facts carry herald structural facts, not the product counts 14/39/37/140/54; `facts.yaml` `tree` is `2e2121900`, not head `5722db13c`. `deck-facts --check` still exits 0.

### 4. Every Story

All 39 Stories carry the Feature Flag Pre-Build Gate, Given/When/Then acceptance, a verification command with exit 0, a red-first note, and `flag-exempt: standalone-product`. Product runtime flags live in the gate body, as the ready-to-build exceptions describe. Story 226.1’s check is the companion PR, not a red test in this tree; the ready-to-build file names that exception. `flag-gate-check` exit 0.

### 5. TEA

Trace claims FULL planned coverage of all 79 REQs; gate JSON `decision: NOT_EVALUATED`. Dual-state ON/OFF is specified. `@estate_only` vs `local` is specified (38 / 54). Playwright/BDD framework spec exists (`pytest` + `pytest-bdd` + `pytest-playwright`). Stale numbers remain: framework layout “20 .feature files”; test review “31 Story files”.

### 6. Desktop profile (Epic 239)

ADR-25..28 exist. Epic 239 boundaries list what the desktop does not prove. `@estate_only` is on 38 scenarios of E01–E13; `desktop_profile.feature` itself has none, which is correct. DSK-23 checks deselection. Story 239.7 and the framework disagree with 227.1 about whether `local` is a harness target from Wave 0.

### 7. Ready-to-build / closing review

**F-01 is accurate.** No Story in the governed-analytics epic trees holds a hand rehearsal or a publication. Level 1 line 3 is Open.

**F-02 is accurate as far as it goes, and incomplete.** No security report address, and no Story for a licence rule, a vulnerability scan, or a static scan (INV-11 and the threat model mention warden/image scans; 226.5’s `make verify` is boundary, lint and render). Line 8 is Open in part. The same shared list also requires, for a web service, a CSRF rule, its test, and a sign-in lifetime; none of those is in the PRD, UX, Stories or features. CSRF appears only in the preserved BRD scaffold (`csrf_exempt` on the AutoSys proxy). Session lifetime appears only in elicitation notes. F-02 should name those as well.

Lines 6 and 9 are correctly Open. Line 4’s Yes holds: every Story names a command and exit 0. Line 5’s Yes is fair for Stories; open questions have answerers. Line 2 is **wrongly soft-closed**: the shared check is “review files exist” for the PRD, press release, naming study, spine, design system, test design and Stories. The package has one same-session closing review and a named naming-study exception, not a review file per document. Line 2 should stay open until those reviews exist or the operator names the exception in the approval.

Closing-review A-07 (pyarrow `verify`) and A-11 (no React deck / poster) are stale against the current inventory and deck README. P-02 (“twenty-four decisions”) is stale against the Marp deck’s “Twenty-eight”.

### 8. Repo hygiene

No `recipes/`, knowledge-packs, pipeline-workbench, or machine-setup changes. No secrets. Memory records added by the PR have descriptions, hub lines, and Enforcement. Memlog unions dropped no base lines. `site.yml` includes the governed-analytics poster. Capability map and ledger carry `GOVANL-CAP-1..14` with `(ready 2026-12-28)`. Steward test pins prefix `GOVANL`.

### 9. Wave 0 builder traps

- Kickoff `marshal factory dispatch pyforge-steward 227.1 --hold-landing` and the Wave 0 chain omit 226.1. The ready-to-build file says the chain is refused while 226.1 is open. PR #61 is still an unmerged draft, so Wave 0 cannot start.
- Story order: harness first (227.1) then 226.2–226.5 and 227.2–227.5 is documented. 227.1 `after` is 226.1.
- A builder of 227.1 following the Story, the epic, the ticket and `GOVANL-REQ-9` implements `--target ci|microshift|deployed` and copies “20” feature files. The test design already requires 21 files and four targets including `local`. Story 239.7 later adds `local` deselection, so the split can work **if** 227.1 still scaffolds `desktop_profile.feature` and registers `--target local`. The Story and the REQ do not say that.
- Marshal policy for epics 226–239 omits `src/domains/pyforge-governed-analytics/**` until a tracked file exists; the ready-to-build file says 227.1 adds it. A landing that writes that folder before the policy glob is updated reports and proceeds under warn mode.

## Level 1 line 9 — comparison with the three earlier products

This review is the independent comparison line 9 asks for. The operator has not yet chosen what to fix, so line 9 stays Open after this file.

Shared shape, done the same way as the three products:

- Spec unit under a station initiative (steward, like pipeline-workbench and machine-setup; knowledge-packs sits under scribe).
- Dream, PRD, spine, test design, tickets, `flag-exempt: standalone-product`, `refined: false` until approval.
- Ready-to-build file that walks Level 1 line by line.
- Closing review by the planning session, with independent review still owed.

What the three earlier products already have, and this plan does not:

| Bar | knowledge-packs | pipeline-workbench | machine-setup | governed-analytics |
|---|---|---|---|---|
| Gates Story | 70.1 | 178.14 | 220.1 | 227.1 harness + 226.5 `make verify` (partial) |
| Rehearsal Story | 70.2 | 178.15 | 220.4 | **none** (F-01) |
| Publication / tag Story | 70.3 | 178.16 | 220.5 (tag; publication excepted) | **none** (F-01) |
| Security report address | named | named | Story 212.1 `SECURITY.md` | **none** (F-02) |
| Licence / vuln / static scan Story | present | present | present | **none** (F-02) |
| CSRF / session lifetime for a web UI | n/a or named | console is a web service | CLI product | **unnamed** |

What this product adds that the others did not:

- A companion recipes PR for the supply chain (226.1 lives outside this tree).
- Dual-state TEA for eight runtime flags, from the BRD.
- A desktop profile (Epic 239) with a fifth test target and `@estate_only`.
- An estate overlay contract and a second-estate journey.

The shared page still says “There are two” products (`docs/how-to/plan-and-build-a-pyforge-product.md:13`). That sentence is pre-existing and not in this PR’s diff; machine-setup and this plan are already the third and fourth.

**Line 9 judgement:** compared. The plan is not ready to build. The operator should choose, before approval: add rehearsal and publication Stories (or name the exception); name the security address and a scan Story; add CSRF, session lifetime, and an estate operator guide, or name those exceptions; fix the target-count and Story-count drift; keep line 2 open until per-document reviews exist or the exception is in the approval.

## Findings

| id | severity | file:line | problem | suggested fix |
|---|---|---|---|---|
| GA-01 | major | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md:493` | `GOVANL-REQ-9` / `FR-107` still says the harness runs every `.feature` against `ci`, `microshift` or `deployed`. pyforge-governed-analytics:AD-14’s body, the test design, the framework and `GOVANL-REQ-77` require `local`. | Restate REQ-9 (and FR-107) so the Wave 0 harness accepts `local` as well, or split a new REQ that 227.1 covers. Change the line through `bmad-agent-po`, memlog first. |
| GA-02 | major | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md:362` | Epic-map REQ-9 and the FR-107 clause at `:591-595` repeat the three-target wording. | Align the PRD clause with pyforge-governed-analytics:AD-14 and the test design. |
| GA-03 | major | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-prove-every-journey-and-every-manifest/tickets/story-the-acceptance-harness-runs-every-feature-against-a-target.md:21` | Story 227.1 description, requirements (`:25`), Dual-state targets (`:91`) and verification (`:103`) implement only `ci\|microshift\|deployed`. The same Story is cited to pyforge-governed-analytics:AD-14, whose body adds `local`. Epic 227 line 38 repeats the three-target REQ. `tickets.toml` entry description at `.../prove-every-journey-and-every-manifest/tickets/tickets.toml:7` matches the Story. | Make 227.1 register `--target local` (and `deployed-test` if that name stays), scaffold all 21 feature files, and keep 239.7 as the deselection and footprint proof. Pull the entry and the Story file together. |
| GA-04 | major | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md:204` | pyforge-governed-analytics:AD-14 title remains “Four test targets, one suite” while the rule adds `local` and the framework lists five names (`ci`, `microshift`, `deployed-test`, `deployed`, `local`). Test design `:27` says four and then lists four including `local`. Deck Marp `:149` titles “One suite, four targets” and the table has four rows including Desktop. | Pick one target list and use it in the AD title, REQ-9, Story 227.1, the framework options, and the deck. |
| GA-05 | major | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-framework.md:36` | Layout comment says “the 20 .feature files”; the test design and the tree hold 21, including `desktop_profile.feature`. A 227.1 builder who copies “verbatim” from this spec can drop the desktop file. | Change 20 to 21 and name `desktop_profile.feature`. |
| GA-06 | major | `docs/dreams/README.md:230` | Index row still says “Epics 226 to 238, 31 Stories”. The package is 14 epics, 39 Stories, v1 = 37. Dream log line 151 is the historical 31-Story mint; line 152 adds Epic 239; the README was not updated. | Rewrite the README row to Epics 226 to 239, 39 Stories, 37 in v1, none approved. |
| GA-07 | major | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ready-to-build-pyforge-governed-analytics-2026-12-28.md:47` | Level 1 line 3 is correctly Open (F-01). Confirming: no rehearsal or publication Story exists in the epic trees. Shared line 3 requires at least one Story each for gates, rehearsal and publication. | Add a rehearsal Story and a publication Story (closing review A-01), or obtain the operator’s named exception before approval. |
| GA-08 | major | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ready-to-build-pyforge-governed-analytics-2026-12-28.md:52` | F-02 is accurate (no report address; no licence/vulnerability/static-scan Story; 226.5 `make verify` is boundary, lint, render). Line 8 is also short of the shared web-service bar: no CSRF rule, no CSRF test, no sign-in lifetime in the PRD, UX, Stories or features. NFR-1 names TLS, group checks and a ZAP baseline, not CSRF or lifetime. | Extend F-02 / line 8 to CSRF, its test, and session lifetime. Add those to Story 231.1 or a security Story, or name the exception. Name the report address before the first code Story. |
| GA-09 | major | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ready-to-build-pyforge-governed-analytics-2026-12-28.md:46` | Level 1 line 2 is marked Written. The shared check requires a review file for the PRD, press release, naming study, spine, design system, test design and Stories. The package holds one same-session closing review. Naming study is a named exception; the other documents have no separate review file. | Leave line 2 open until those reviews exist, or put the one-review form in the operator’s approval as a named exception. |
| GA-10 | minor | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-review-pyforge-governed-analytics.md:10` | Test review still says “31 Story files” while it also says 21 feature files and 140 scenarios. | Say 39 Story files. |
| GA-11 | minor | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/reviews/review-closing-2026-12-28.md:27` | A-07 still says pyarrow is `verify`. Inventory row 45 is `cf`. A-11 says no React deck or poster; the deck README lists both. P-02 says twenty-four decisions; the Marp deck says twenty-eight. | Mark those closing-review rows superseded, or refresh them. |
| GA-12 | minor | `presentations/pyforge-governed-analytics/facts.yaml:7` | Ledger `tree` is `2e2121900`, not head `5722db13c`. `--check` reports drifted volatile fleet counts and still exits 0. Product counts 14/39/37/140/54 are not fact rows. | Refresh facts at the approval commit. Do not treat the current ledger SHA as the PR head. |
| GA-13 | minor | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/threat-model.md:69` | Threat tests still cite `E08-L03` and siblings beside `GOVANL-REQ-*`. Tickets, covers, trace ids and features are clean; this is allowed residue, but a builder grepping E-labels will hit the threat model and the PRD register. | Keep the REQ id as the live id; treat E-labels as historical PRD line names only. |
| GA-14 | minor | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-prove-every-journey-and-every-manifest/tickets/story-the-acceptance-harness-runs-every-feature-against-a-target.md:116` | Notes say “Nothing is open” while 226.1, PR #61, Story approval, and the local-target wording are open. | Say the Story waits on 226.1 / PR #61 and on wording approval. |
| GA-15 | minor | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-framework.md:84` | Local target IdP is only “the portal’s local OIDC provider (option B)”. Default desktop sign-in is option A (dummy), flag FALSE. Story 239.7 says the same. | Name both option A and option B for `local` identity helpers. |
| GA-16 | minor | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md:268` | NFR-9 check is “DR rehearsal per release” with no Story. Distinct from F-01’s install rehearsal, still unowned. | Give NFR-9 a Story or drop the check to a later release. |
| GA-17 | minor | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md:153` | INV-10 allows a local password exception only via Keycloak overlay. Desktop dummy / portal-oidc is a later profile; INV-13 covers it, INV-10 does not mention it. | Add “or the desktop profile’s dummy / portal-oidc modes” to INV-10. |
| GA-18 | minor | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md:3702` | Wave 2 mint lines still show `FR-77` and kin; uniqueness lines later move them to FR-99+. Live tickets are correct. | Leave historical memlog lines; do not treat them as live FR ids. |
| GA-19 | minor | `docs/how-to/plan-and-build-a-pyforge-product.md:13` | Shared page still says there are two products. Pre-existing; not in this PR’s diff. machine-setup and this plan make four. | Update the shared page in a later docs change; out of this planning PR unless the operator wants it here. |

## What holds

- Seed BRD verbatim; OQ-01..09 on the spine; PR #61 corrections in the inventory.
- ID regeneration, CAP traces, covers, FR offset, no stale E-labels in tickets/covers/features.
- 14 / 39 / 37 / 140 / 54 agree in the ready-to-build file and the test design.
- Every Story has the gate, GWT, exit 0, red-first, and `flag-exempt`.
- TEA trace, dual-state, `@estate_only` / local split, Playwright/BDD spec.
- Epic 239 ADR, non-coverage list, tagging.
- F-01 and F-02 describe real gaps.
- Hygiene: no recipes or sibling-product paths, no secrets, memlogs intact, memory records valid.
- Detectors listed above exit 0.

## Hand-back (short)

- **Verdict:** not ready
- **Counts:** blocker 0, major 9, minor 10
- **Blockers:** none
- **Majors:** GA-01 `:493`; GA-02 PRD `:362` and `:591-595`; GA-03 Story 227.1 `:21` (also `:25`, `:91`, `:103`; epic `:38`; tickets.toml `:7`); GA-04 spine `:204`; GA-05 framework `:36`; GA-06 README `:230`; GA-07 ready-to-build `:47`; GA-08 ready-to-build `:52`; GA-09 ready-to-build `:46`
- **Line 9:** compared with knowledge-packs, pipeline-workbench and machine-setup; this plan matches their shape and lacks their rehearsal, publication, security-address and scan Stories; line 9 stays Open until the operator chooses what to fix
- **Outside scratch:** nothing written to the PR worktree or the primary checkout working trees; review worktree removed after this file
