---
type: review
producing-skill: "bmad-review (lenses: adversarial, edge-case-hunter, structure, prose; run sequentially, headless)"
date: 2026-12-28
read: [docs/dreams/pyforge-governed-analytics.md, the brief, the press release, the PRD, the design system, the spine, the threat model, the package inventory, the test design and its framework, NFR assessment, trace and test review, the 14 epic files and 39 Story files, the ready-to-build file, the three Marp sources]. Review-fix pass later updated live counts to 42 Story files; this file stays the closing-review record.
---

# Closing review of the governed-analytics plan

**Who reviewed.** The session that wrote the plan ran these lenses on it, one after another. It is not the independent review that the
repository's rule asks for (implementation and review in different sessions) or that line 9 of the shared page's Level 1 asks for (a
reader who wrote none of it). That independent review now stands in `reviews/review-independent-2026-12-28.md` (findings GA-01 to GA-19). The ready-to-build file records the operator's choices of 2026-12-28.

**What changed because of it.** Findings A-03, A-04, E-01, E-02, D-05, D-06 and D-07 were fixed in this change; their outcome says so. Every other finding has
an outcome: carried to the operator's approval, or to the refinement of the named Story before it is approved.

## Adversarial

| # | Location | Problem | Fix or improvement | If it ships as is | Outcome |
|---|---|---|---|---|---|
| A-01 | ready-to-build, Level 1 line 3 | No Story holds the rehearsal by hand or the publication of release v1 | Add a rehearsal Story to Epic 227 and a release Story (tag, images promoted, deploy runbook) to Epic 236, or name the exception | The release cannot meet the shared bar; building would start on a release that has no end | **Addressed** 2026-12-28: Stories 227.6 and 236.2 minted, each `refined: false` until the operator approves its wording |
| A-02 | ready-to-build, Level 1 line 8 | No security report address and no Story for a licence rule, vulnerability scan and static scan | Name the report address before the first code Story; give Epic 226 a scan Story, or fold it into 226.5's `make verify` | A first release without the scans that every product carries | **Addressed** 2026-12-28: report address GitHub private vulnerability reporting on `rxm7706/local-recipes`; Story 226.6 minted `refined: false` |
| A-03 | Story 226.1, Verify | It said "`pixi run -e cfe` recipe tooling", which names no task, while its command block used `build-linux` | Name the one command, `pixi run -e linux build-linux`, in both | Two readings of how 226.1 passes | **Fixed** in this change; entry and Story file changed together |
| A-04 | PRD E01 line 2, check | It named `@offline`, a tag the framework does not register | Cite `@integration`, which SUP-03 carries | The trace could never find the line's evidence | **Fixed**; the trace now reads it FULL |
| A-05 | All Stories, frontmatter | `refined: false` on every Story while its epic reads `refined: true`, as in the products before | Keep, and say it in the ready-to-build file | A reader may think the epics are approved | Carried: the same form as the three products before; the approval line is Level 1 line 6 |
| A-06 | Trace, gate | A planning run shows "Planned gate: PASS", which reads like a release verdict | Write NOT EVALUATED as the decision and keep the planned figure beside it | Someone cites PASS before any test exists | Done in the trace and its JSON; kept as a lesson in the ready-to-build file |
| A-07 | Package inventory | One row (`pyarrow`) is still `verify`; six packages are absent from conda-forge | The companion PR settles each row | A Wave 0 Story meets an unbuildable package | **Superseded** (GA-11): inventory row 45 is `cf`; PR #61 measured the rest |
| A-08 | Spine and PRD, versions | Pins (cncf-kubernetes 11.0.0, zot 2.1.24, Superset 6.1.0, oauthenticator 17.4.0) date from the research of one day | Reread each pin at the first Story of its wave | A floor is out of date when the wave starts | Carried: course-correction table of the ready-to-build file |
| A-09 | Spec unit placement | The product sits under steward, not in an initiative of its own | Ask the operator | Moving it later rewrites 13 epic ids | Carried to the operator (question 1) |
| A-10 | Version form | The brief's `2026.12.28.0` against the repository's unpadded `YYYY.M.D` | Ask the operator; the plan writes the tag without `.0` | A tag that the release rules refuse | Carried to the operator (question 3) |
| A-11 | Decks | No React deck, no poster to the infographic standard, no pptx | The first refresh run after approval makes them | The deck family is thinner than the stations' | **Superseded** (GA-11): the deck README lists the React deck, the poster and the pptx |
| A-12 | `bmad-tea-evaluate` | Not run: it scores an AI agent through `eval-quality` with live trials and the adopter's confirmation, and the plan has no such target | Run it when frames (Wave 3A) give an agent-facing surface | No behavioural evaluation of an agent surface | Carried to Epic 237's revisit |

## Edge cases

| # | Location | Path without handling | Guard | Consequence | Outcome |
|---|---|---|---|---|---|
| E-01 | Story 226.1 | It is delivered by another PR, so no dispatched landing moves its status | Say how it moves: a result file with the PR's URL and merge commit, then `tickets.py mark` | 226.1 stays open and blocks Wave 0 forever | **Fixed** in the ready-to-build file |
| E-02 | ready-to-build, surfaces | It named two Stories as the creator of the product folder | Name the first Story to land (227.1 in the dispatch order) | Two branches add the same policy entries | **Fixed** |
| E-03 | Epic 234, lineage | No scenario says what a task does when its OpenLineage write to S3 fails | Decide: the task goes on and a counter rises, or the task fails; add the scenario | Lineage gaps nobody sees, or pipelines that fail on a lineage outage | Carried to the refinement of Story 234.2 |
| E-04 | Epics 229 and 231, sign-in | No scenario covers the IdP being unreachable while `enable_nebari_oidc_sso` is on | A status banner and a 503 with a retry, and a scenario | A blank page or a stack trace at an IdP outage | Carried to the refinement of Story 231.1 |
| E-05 | Epic 231, Redis | Superset has a Redis-loss scenario (SST-02) but Django, whose sessions and Celery use Redis, has none | Add a chaos scenario for Django with Redis gone | Sessions lost without a message; Celery jobs dropped | Carried to the refinement of Story 231.1 |
| E-06 | Story 233.4 | `ENABLE_NEBI_DYNAMIC_ENVS` is an environment variable, so flipping it needs a restart, which the ON/OFF fixture must do | The fixture restarts the spawner between states | ON and OFF scenarios run in one state | Carried to the refinement of Story 233.4 |

## Desktop profile (operator steer 5)

The same lenses, run again on what steer 5 added: Epic 239, its Stories, `desktop_profile.feature`, INV-13, pyforge-governed-analytics:AD-25 to pyforge-governed-analytics:AD-28 and the
amendments to the other documents.

| # | Location | Problem | Fix or improvement | If it ships as is | Outcome |
|---|---|---|---|---|---|
| D-01 | Every feature file | A desktop run could be read as proof of what only the estate proves | `@estate_only` on 38 scenarios; the `local` run deselects and lists each (DSK-23); INV-13 | A green desktop taken as estate evidence | Done in this change; risk R-18 |
| D-02 | Story 239.4 | SQLite locks when scenarios run in parallel | `local` runs without xdist, Airflow parallelism 2, WAL (risk R-21) | Flaky local runs | Carried to the refinement of Story 239.4 |
| D-03 | Story 239.5 | Whether skillsctl and nebi run without an OIDC issuer is not known | Story 239.5 records it; option B is the fallback | A service with no local sign-in | Carried to Story 239.5 (spine, open questions) |
| D-04 | Ready-to-build, acts owed | The desktop job needs a macOS runner beside Linux (NFR-14, OKR-8) | Name the act and its owner | The macOS half of NFR-14 is never measured | Carried to the operator (acts owed) |
| D-05 | Epic 239 Stories, Feature Flag Pre-Build Gate | The gate read "build-time: no runtime code path", though each Story runs code on the desktop | A profile exemption: `GA_PROFILE` chooses the profile at start, never a runtime flag; its OFF is the base or estate profile | A gate that misstates what a Story does | **Fixed** in this change |
| D-06 | Every product document | Unqualified decision citations: numbers 1 to 10 resolved, wrongly, to steward's own spine, and 11 and above to none (`ad_citation_check`) | Cite `pyforge-governed-analytics:AD-n` everywhere | A reader follows a citation to the wrong decision | **Fixed** in this change |
| D-07 | GOVANL-CAP-1 and GOVANL-CAP-2 | Two `shall` clauses and over 25 words (spec-lint) | Reworded through `bmad-agent-po`, memlog first; meaning unchanged | The specification linter fails the gate | **Fixed** in this change |

## Structure

| # | Location | Finding | Outcome |
|---|---|---|---|
| S-01 | Story files | Each carries six sections beyond the template (Acceptance criteria, Feature Flag Pre-Build Gate, Dual-state TEA spec, Verification commands); the operator asked for all four, and they sit between Requirements and References | Kept |
| S-02 | Test design folder | Seven artifacts in one folder; a reader needs an index | The artifact index at the product folder's top lists each with its producing skill |
| S-03 | PRD, Runtime flags table | Its Story column cites Story ids, which the epics restate | Kept: the table is the one place that joins a flag to its Story |

## Prose

| # | Location | Finding | Outcome |
|---|---|---|---|
| P-01 | Story descriptions | Plain and short; no change | — |
| P-02 | Architecture deck | "Twenty-four decisions" on two slides; consistent with the spine | **Superseded** (GA-11): the Marp deck and the spine say twenty-eight |
| P-03 | Ready-to-build file | Level 1 lines read "Open" in bold where they are open, as in the products before | — |

## Findings, as JSON

```json
[
  {"lens": "adversarial", "location": "ready-to-build, Level 1 line 3", "trigger_condition": "No Story holds the rehearsal by hand or the publication", "guard_snippet": "Add a rehearsal Story and a release Story, or name the exception", "potential_consequence": "The release cannot meet the shared bar"},
  {"lens": "adversarial", "location": "ready-to-build, Level 1 line 8", "trigger_condition": "No security report address; no licence, vulnerability and static scan Story", "guard_snippet": "Name the address; add or fold a scan Story", "potential_consequence": "A first release without the scans every product carries"},
  {"lens": "adversarial", "location": "Story 226.1, Verify", "trigger_condition": "Verify named no task while its command block used build-linux", "guard_snippet": "pixi run -e linux build-linux in both", "potential_consequence": "Two readings of how 226.1 passes"},
  {"lens": "adversarial", "location": "PRD E01 line 2", "trigger_condition": "The check named @offline, which no scenario carries", "guard_snippet": "Cite @integration", "potential_consequence": "The trace never finds the evidence"},
  {"lens": "adversarial", "location": "Story frontmatter", "trigger_condition": "refined: false under epics that read refined: true", "guard_snippet": "Say it in the ready-to-build file", "potential_consequence": "Epics read as approved"},
  {"lens": "adversarial", "location": "Trace gate", "trigger_condition": "A planned PASS reads like a release verdict", "guard_snippet": "Decision NOT EVALUATED, planned figure beside it", "potential_consequence": "PASS cited before any test exists"},
  {"lens": "adversarial", "location": "Package inventory", "trigger_condition": "pyarrow still verify; six packages absent from conda-forge", "guard_snippet": "The companion PR settles each row", "potential_consequence": "A Wave 0 Story meets an unbuildable package"},
  {"lens": "adversarial", "location": "Spine and PRD versions", "trigger_condition": "Pins date from one day's research", "guard_snippet": "Reread at each wave's first Story", "potential_consequence": "A stale floor"},
  {"lens": "adversarial", "location": "Spec unit placement", "trigger_condition": "Under steward, not its own initiative", "guard_snippet": "Ask the operator", "potential_consequence": "A later move rewrites 13 epic ids"},
  {"lens": "adversarial", "location": "Version form", "trigger_condition": "2026.12.28.0 against unpadded YYYY.M.D", "guard_snippet": "Ask the operator; tag without .0", "potential_consequence": "A tag the release rules refuse"},
  {"lens": "adversarial", "location": "Decks", "trigger_condition": "No React deck, poster or pptx", "guard_snippet": "First refresh run after approval", "potential_consequence": "A thinner deck family"},
  {"lens": "adversarial", "location": "bmad-tea-evaluate", "trigger_condition": "Not run: no agent target, needs live trials and confirmation", "guard_snippet": "Run at Epic 237's revisit", "potential_consequence": "No behavioural evaluation of an agent surface"},
  {"lens": "edge-case-hunter", "location": "Story 226.1", "trigger_condition": "Delivered by another PR, so no landing moves it", "guard_snippet": "Result file with the PR URL, then tickets.py mark", "potential_consequence": "Wave 0 blocked"},
  {"lens": "edge-case-hunter", "location": "ready-to-build, surfaces", "trigger_condition": "Two Stories named as creator of the folder", "guard_snippet": "The first Story to land", "potential_consequence": "Duplicate policy entries"},
  {"lens": "edge-case-hunter", "location": "Epic 234", "trigger_condition": "A failed lineage write to S3 has no defined outcome", "guard_snippet": "Decide and add the scenario", "potential_consequence": "Silent lineage gaps or failing pipelines"},
  {"lens": "edge-case-hunter", "location": "Epics 229 and 231", "trigger_condition": "IdP unreachable with SSO on", "guard_snippet": "Status banner, 503 and retry, with a scenario", "potential_consequence": "Blank page or stack trace"},
  {"lens": "edge-case-hunter", "location": "Epic 231", "trigger_condition": "Django has no Redis-loss scenario", "guard_snippet": "A chaos scenario", "potential_consequence": "Lost sessions and dropped jobs"},
  {"lens": "edge-case-hunter", "location": "Story 233.4", "trigger_condition": "An environment-variable flag needs a restart between states", "guard_snippet": "The fixture restarts the spawner", "potential_consequence": "Both states run in one"},
  {"lens": "adversarial", "location": "Every feature file", "trigger_condition": "A desktop run read as estate proof", "guard_snippet": "@estate_only, deselected and listed on local (DSK-23)", "potential_consequence": "A green desktop taken as estate evidence"},
  {"lens": "edge-case-hunter", "location": "Story 239.4", "trigger_condition": "SQLite locks under parallel scenarios", "guard_snippet": "No xdist on local; parallelism 2; WAL", "potential_consequence": "Flaky local runs"},
  {"lens": "edge-case-hunter", "location": "Story 239.5", "trigger_condition": "skillsctl and nebi without an OIDC issuer", "guard_snippet": "Record it; option B as fallback", "potential_consequence": "A service with no local sign-in"},
  {"lens": "adversarial", "location": "Ready-to-build, acts owed", "trigger_condition": "No macOS runner for the desktop job", "guard_snippet": "Name the act and its owner", "potential_consequence": "NFR-14 half measured"},
  {"lens": "adversarial", "location": "Epic 239 gates", "trigger_condition": "Gate read build-time for Stories that run code", "guard_snippet": "Profile exemption via GA_PROFILE", "potential_consequence": "A misstated gate"},
  {"lens": "adversarial", "location": "Product documents", "trigger_condition": "Unqualified decision citations resolved to steward's spine", "guard_snippet": "pyforge-governed-analytics:AD-n", "potential_consequence": "Citations to the wrong decision"},
  {"lens": "structure", "location": "GOVANL-CAP-1 and GOVANL-CAP-2", "trigger_condition": "Two shall clauses, over 25 words", "guard_snippet": "Reword through bmad-agent-po, memlog first", "potential_consequence": "spec-lint fails"}
]
```
