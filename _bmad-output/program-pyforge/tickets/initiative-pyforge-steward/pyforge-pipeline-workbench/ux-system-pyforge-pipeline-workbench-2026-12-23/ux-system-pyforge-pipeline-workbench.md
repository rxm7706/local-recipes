---
title: "The console: user-experience system"
template: ux-system
label: "System UX Design"
version: 1.5.0
category: ux-product
status: draft
created: "2026-12-23"
updated: "2026-12-25"
companions: [DESIGN.md, EXPERIENCE.md]
sources:
  - docs/dreams/pyforge-pipeline-workbench.md
  - docs/dreams/pyforge-unifying-strategy.md
  - docs/reference/library-llms-full.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/naming-pyforge-pipeline-workbench-2026-12-23/naming-pyforge-pipeline-workbench.md
  - presentations/_design-systems/modernist/readme.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/research/t5-django-python-stack.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/research/t4-kedro-ecosystem.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/research/t11-vizro-integration.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/research/t10-library-catalog.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/research/t7-agents-governance.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/reviews/review-prd-2026-12-23.md
---

# The console: user-experience system

This page is the way in. The rules are in two companion files, and they win over every sketch:

- [DESIGN.md](DESIGN.md): how it looks. Tokens, sixteen components, contrast figures.
- [EXPERIENCE.md](EXPERIENCE.md): how it behaves. The map, the states, live updates, six flows, tests.

To see it, open [all sketches](mockups/index.html) from disk. The product is PyForge Pipeline Workbench (ruling 68). The
sketches still say `[NAME]`, because each one is redrawn when its epic is taken up (ruling 46).

## Table of Contents

- [Design brief and foundation](#design-brief-and-foundation): who it is for, what it builds on
- [Visual identity and tokens](#visual-identity-and-tokens): the look in one table
- [Information architecture](#information-architecture): the places, and room for later
- [Component and state patterns](#component-and-state-patterns): the strip of four, honest states, optional parts
- [Interaction and accessibility](#interaction-and-accessibility): keyboard, screen reader, live pages
- [Key system flows](#key-system-flows): six flows and what they prove
- [Artifacts and handoffs](#artifacts-and-handoffs): files, checks made, notes for the Architect
- [Open questions](#open-questions): conflicts with the PRD, and what someone must decide
- [Assumptions](#assumptions): what nobody has confirmed

## Design brief and foundation

**For** the person who builds the first release of the console, and for the owners of each epic's own design. It answers
the [PRD](../prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md) as read on 2026-12-23. Version 1.1.0 takes over
the points on which PRD 1.8.0 and the
[spine](../arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md) 1.1.0 differed from it, and the
Dream's [operator rulings](../../../../../../docs/dreams/pyforge-pipeline-workbench.md#operator-rulings-2026-12-23) up to number 42.
Version 1.2.0 adds who may change a project's repository address (ruling 44) and says when a sketch is redrawn (ruling
46). It says that the operator has taken the design's one direction as the look for the first pages, and looks again
(ruling 47). It follows the PRD on two points more: a queued run waits for memory (`E01`, line 13), and an import counts
as latest (`E04`, line 19). Version 1.3.0 writes the product's name, which ruling 68 gives, and says that the [brand
slot](DESIGN.md#brand--style) does not fit it as drawn. Version 1.4.0 says how the slot holds the name (ruling 90) and
what the top bar and the list of projects show in release Run (ruling 89). The design keeps two things of its own: the
word "Checked" for what the PRD calls observed, and five [slots](EXPERIENCE.md#optional-parts) for its six points.
Version 1.5.0 answers the review of release Run: what the run form, the small page of a project, sign-in, the receipt and
the administration page hold in that release, and the warning on personal data (ruling 112). No version since 1.0.0
redraws a [sketch](#artifacts-and-handoffs).

**The job.** The operator wants "a modern UI / intuitive User Experience" to be a selling point. The design takes that to
mean five moments: fill in a typed form, watch the graph and the log together, read a finished run as a receipt, lay two
runs side by side, find which run wrote a version.

**The first person at the screen** is a platform-minded engineer who already has Dagster and Vizro for the same pipelines.
The console shows what those two do not hold, and links to them for the rest.

**Form.** Web, desk first, usable on a phone. Server-rendered Django with htmx, as the estate's
[strategy](../../../../../../docs/dreams/pyforge-unifying-strategy.md#constraints--non-goals) asks. A new visual layer for a new product:
it takes its two type families from the estate's modernist system and leaves the red behind, because red here must mean
"failed".

**The standard.** WCAG 2.2 level AA is required, not optional: the PRD's Usable by keyboard and screen reader (INV-19).

## Visual identity and tokens

A well-kept logbook: ink on pale paper, ruled lines, figures in columns.

| Choice | Setting | Why |
|---|---|---|
| Colour | Greys and ink for the interface; five hues for state only | A hue always means a state |
| Edges | Solid for what the service fixed or saw, dashed for what it was told | Trust can be seen without reading |
| Type | Archivo for words, IBM Plex Mono for ids and figures; six roles, 13px the least | Ids are compared by eye |
| Space | A 4px scale; rows of 32 or 40px | Dense where a person scans |
| Corners, shadow | 3px on controls; a shadow only on what covers the page | Nothing decorates |
| Motion | Two short movements, no loop | A live page must stay calm |
| Light and dark | Same names, both checked against AA | The lowest text contrast is 5.6 in light and 6.7 in dark |

The brand slot takes a mark and a name of 5 to 11 letters. The product's name has 24, so it stands in one line from
760px up, and in a row of its own below that (ruling 90). The tokens are in [DESIGN.md](DESIGN.md#colors), and [the
component sheet](mockups/components.html) draws them.

## Information architecture

One top bar with two places, Projects and Runs, and a find box, which comes when it leads somewhere (ruling 89); inside
a project, a row of tabs. No side bar, because the graph and the log need the width. The
[map](EXPERIENCE.md#information-architecture) lists 23 places with an address, a purpose and the epic or ruling behind
each, and says where nine later things will stand.

Two rules shape it. A run has one address for life: the live page becomes the receipt. And a closed door looks like no
door: a page that a person may not see is answered like one that does not exist.

[The places that are not one of the five moments](wireframes/the-rest-of-the-map.html) have sketches too, apart from the
list of datasets, a person's own page, and three of the administration tabs: people and sign-in, limits, record and
audit. Their epics draw them, and with them the rows and states that versions 1.1.0 and 1.2.0 add.

## Component and state patterns

**The strip of four** is the design's one signature. Commit, package lock, parameters and inputs stand in the same order
on the form, the live page, the receipt and the approval.

**Three kinds of run** are told apart by a tag and by what the page claims: run here; [handed to Dagster or
Airflow](mockups/watch.html#state=handed); [started elsewhere and reported](mockups/receipt.html#state=reported). The
[state tables](EXPERIENCE.md#state-patterns) give the words for each state of a run, a node, a dataset version, a replay
and a page.

**Optional parts** plug into [five slots](EXPERIENCE.md#optional-parts). With every part off the pages are whole. The
Parts page, "What is on here" and the names of parts at the foot of every page wait for the first part that a team
chooses (ruling 28); until then an administrator switches parts on the command line. The live graph, the log and the
receipt never depend on a part, and the document says
[what a person uses where a dashboard might be](EXPERIENCE.md#optional-parts).

**What a team may change** is [listed](EXPERIENCE.md#what-a-team-may-change), and so is what nobody may: the words of
states, the four, the questions of a receipt, and the record.

## Interaction and accessibility

- A live page that has lost its connection says "Running, as of 09:42:19", never "Running".
  [Live updates](EXPERIENCE.md#live-updates) has the rules, and the measurements behind the limit of 2,000 log lines.
- The graph has a twin, a list with the same facts, one switch away. The graph itself can be walked with arrow keys.
- State changes are announced, gathered to at most one message every five seconds. Log lines are not.
- No toasts, no single-key shortcuts, no hover-only controls, no greyed buttons.
- [The floor](EXPERIENCE.md#accessibility-floor) gives the focus order and the keyboard path of each moment, and adds a walk
  with a screen reader to each release's checks; release Run makes none (ruling 109).

## Key system flows

| Flow | PRD journey or ruling | What it shows |
|---|---|---|
| [Flow 1](EXPERIENCE.md#flow-1-ana-runs-a-pipeline-and-gets-the-same-result-again) | Ana runs a pipeline and gets the same result again | Form, live page, receipt, replay |
| [Flow 2](EXPERIENCE.md#flow-2-jonas-installs-the-service-on-a-machine-with-no-internet) | Jonas installs the service on a machine with no internet | First sign-in, sample run, limits |
| [Flow 3](EXPERIENCE.md#flow-3-ruth-reconstructs-a-run-she-never-saw) | Ruth reconstructs a run she never saw | From a figure to a run to a file |
| [Flow 4](EXPERIENCE.md#flow-4-anas-agent-asks-and-a-person-decides) | Ana's agent asks, and a person decides | One set of rules; later than the first release |
| [Flow 5](EXPERIENCE.md#flow-5-jonas-plugs-in-dagster-and-follows-a-chart-back) | Rulings 14 and 15 | A part turned on; from a chart back to a run; later than the first release |
| [Flow 6](EXPERIENCE.md#flow-6-ana-makes-the-board-pack-and-leaves-nothing-behind) | Ruling 17 | A session that ends; later than the first release |

[The tests](EXPERIENCE.md#testing-with-outside-people) give eight tasks for ten people, and what counts as failing
each. The eighth waits with the Parts page.

## Artifacts and handoffs

| File | What it shows |
|---|---|
| [ux-system-pyforge-pipeline-workbench.html](ux-system-pyforge-pipeline-workbench.html) | This document and both companions as one page to explore, rendered from version 1.5.0 |
| [mockups/run-form.html](mockups/run-form.html) | Fill in a typed form, 10 states |
| [mockups/watch.html](mockups/watch.html) | Watch the graph and the log, 15 states; one of them plays |
| [mockups/receipt.html](mockups/receipt.html) | Read a finished run as a receipt, 10 states |
| [mockups/compare.html](mockups/compare.html) | Lay two runs side by side, 7 states |
| [mockups/dataset.html](mockups/dataset.html) | Find the run behind a version, 8 states |
| [mockups/components.html](mockups/components.html) | The sixteen components in their states |
| [wireframes/the-rest-of-the-map.html](wireframes/the-rest-of-the-map.html) | 34 screens for the other places, later ones marked |

**Sketches that are behind.** No version since 1.0.0 redraws a sketch. Each one is redrawn when its epic is
taken up (ruling 46). Until then these show the earlier design, and the text wins:

| Sketch | What it still shows | What holds |
|---|---|---|
| [Parts](wireframes/the-rest-of-the-map.html#state=parts), [turn one on](wireframes/the-rest-of-the-map.html#state=turnon), [turn one off](wireframes/the-rest-of-the-map.html#state=turnoff), [what is on](wireframes/the-rest-of-the-map.html#state=whatson); the tab "Parts", and the parts at the foot of nearly every sketch | Pages of the first release | Held until the first part that a team chooses (ruling 28) |
| [First sign-in](wireframes/the-rest-of-the-map.html#state=setup), [first run](wireframes/the-rest-of-the-map.html#state=first), [sign in](wireframes/the-rest-of-the-map.html#state=signin), [access](wireframes/the-rest-of-the-map.html#state=access) | An identity provider and several people; a runner who sets a timer | [One account until `E05`](EXPERIENCE.md#people-and-agents); an owner sets timers |
| [The receipt](mockups/receipt.html), in five states | "Replay exactly" | "Replay run" |
| [Preparing](mockups/watch.html#state=preparing), [packages would not install](mockups/watch.html#state=envfail) | Running, Failed | Requested, Refused |
| [The list of all sketches](mockups/index.html) | "Failed: packages would not install" | Refused |
| [The form](mockups/run-form.html#state=ready), in five states; [queued](mockups/watch.html#state=queued); [projects](wireframes/the-rest-of-the-map.html#state=projects) | "2 of 4 places are busy, so it starts at once"; "All 4 places on this machine are busy"; "1 waiting for a place" | The wait is counted [in memory](EXPERIENCE.md#state-patterns) (`E01`, line 13) |
| [Found by day](mockups/dataset.html#state=day) | "Latest" comes from a run only | [An import counts too](EXPERIENCE.md#find-the-run-behind-a-version) (`E04`, line 19) |
| [Set a timer](wireframes/the-rest-of-the-map.html#state=timer), [all timers](wireframes/the-rest-of-the-map.html#state=timers) | No late start; a pause as soon as a right has ended | [Timers](EXPERIENCE.md#timers) |
| [Form](wireframes/the-rest-of-the-map.html#state=nform) and [session](wireframes/the-rest-of-the-map.html#state=session) of a run that keeps no data | 1 hour, and 30 minutes more at a press | [Runs that keep no data](EXPERIENCE.md#runs-that-keep-no-data) |
| [The form](mockups/run-form.html), in release Run | Fields for values, a tag box and a choice of configuration | [No field for values](EXPERIENCE.md#fill-in-a-typed-form) until `E03` |
| [The receipt](mockups/receipt.html), in release Run | "Yes, from the same four", and what changed since another run | [Not worked out](EXPERIENCE.md#read-a-finished-run-as-a-receipt) until `E07`; each fact marked "Checked" or "Reported" |
| [First sign-in](wireframes/the-rest-of-the-map.html#state=setup) and [sign in](wireframes/the-rest-of-the-map.html#state=signin) | No step that sets up the second factor | The words on signing in under [state patterns](EXPERIENCE.md#state-patterns) (*proposed*) |

**Checked by script on 2026-12-24**, in headless Chromium: 85 states, at 1440, 820, 375 and 320px, in both themes. No
request left a file, no text fell under 4.5 to 1, no control was under 24px or without a name, and nothing ran off the
page. A walk with the Tab key went through the first part of each of the five moments, and arrow keys went through the
graph. No accessibility scanner and no screen reader was run, because none was found on this machine.

**For the Architect**

- [How it is built](EXPERIENCE.md#how-it-is-built) recommends no script component for the graph, and gives the cost of the
  other way.
- Kedro-Viz pages and dashboards need an address that shares neither origin nor cookies with the console. Another port is
  not enough. A dashboard also needs the service to sign the person in.
- One open stream for each tab uses up a browser's connections under HTTP/1.1.
- The form needs a key that makes a second press return the same run.
- The hook must send numbered events, so that a page can ask for what it missed.

**External design tools:** none was used.

## Open questions

**Where the design met a conflict in the PRD.** The design had to pick a side in each. PRD 1.8.0 has settled all
eleven, and the last column says what the design does now.

| PRD line | The conflict | What the design does |
|---|---|---|
| Facts come from the service (INV-9) | The reporting hook of ruling 11 sets states, times and results from outside | Marks each fact "Checked" or "Reported" |
| Fixed before start (INV-2), Isolated runs (INV-4), Limited runs (INV-5), True end states (INV-6), Time to a true state (OKR-5) | They cannot hold for a reported run, and only partly on Dagster or Airflow | Says who vouches. A reported run that has been silent for 3 minutes is Lost, with the time it was last heard |
| `E02` line 6, with INV-17 and INV-19 | Kedro-Viz's page asks Google for fonts, and nobody has shown that it meets level AA | Treats it as another tool, behind a hand-off page |
| Page time (OKR-7), with `E01` line 3 and `E03` line 1 | The form for a new commit needs a container and its packages, which can take longer than the 1 second band | Opens at the newest commit already read, and makes reading a visible act |
| Unaided run (OKR-3) | Five minutes include the pipeline's own time and its first install | Subtracts the run's time |
| Run states | No way from `queued` to `failed`, no state for preparing, none for an approval that is void | Follows the PRD: preparing belongs to Requested, a container that cannot start ends as Failed, and a changed request waits with no approval |
| Behind a flag (INV-20) | An administrator must read and change flags, and no epic delivers that page | Draws it as Parts, and holds it until the first part that a team chooses (`E17`; ruling 28) |
| "Not a scheduler", under "Never" | Ruling 18 gives each pipeline a timer | Draws the timer, and no more |
| One row for each version (INV-13), `E07` | A run that keeps no data (ruling 17) writes no version and cannot be replayed exactly | Gives it a receipt of its own |
| Shared nouns | `committed` stands beside a commit id; "environment" means two things on one form | Says "Held", "Package lock" and "Kedro configuration" |
| Refuse by default (INV-7) | The Parts page names projects to an administrator who may hold no grant on them | Shows names only |

**What someone must decide**

| Question | The design assumes | Who decides | When |
|---|---|---|---|
| The look, a second time: is the one direction right for more pages? The first pages are built in it (ruling 47) | It stands | Operator | When the first real page of `E16` exists, before more pages follow |
| Does a handed-over run also send its log? | No, the page links to it | Architect | When Dagster is plugged in |
| What does a timed run do in a project that asks for approval? | Each one waits | `E09` owner | `E09` |
| Is anyone told by mail when a timed run fails? | No. The timers page and the project page say so | Product Manager | After the first release |
| What may the receipt of a run that kept no data say about its sources? (Dream, question 14) | Row count and fingerprint | Operator | With ruling 17's epic |
| May a file in the tray be fetched more than once, and by whom? | Yes, by anyone who may see the project, until it is deleted | Operator | With ruling 17's epic |
| In which languages does the console speak? | English, with every string ready to translate | Operator | Before version 1.0 |
| Which second factor does the one account have? | A six-digit code from an authenticator app, which django-allauth gives | Architect, with the operator | Story 174.5, which can build it as assumed |
| How long does a sign-in last in release Run? | 24 hours, so no page has to warn before it ends | Architect | Story 175.3, which can build it as assumed |
| Where does a project's name come from? | The last part of its directory, or of its address, with a number where that is taken | Designer, with the architect | Story 174.6, which can build it as assumed |
| How does a person reach a project's pages before `E03`? | Through a small page at `/p/churn/` with the tabs that work | Designer, when the sketch is redrawn (ruling 46) | Story 177.5, which can build it as assumed |

**Answered since version 1.0.0.** The timer belongs to the first release (`E18`, release Watch). The Parts page does
not: it is held until the first part that a team chooses (`E17`; ruling 28). A runner starts runs and cancels their own;
an owner also cancels any run and sets timers; whoever may see a dataset may export it (`E05`, line 4). A fetch that
works with a project's own credential shows the right to read its repository (pyforge-pipeline-workbench:AD-46). An administrator who
lost the second factor gets a new set-up code from the machine (`E22`, line 13). An owner of a project changes its
repository address (`E01`, line 23; ruling 44). The design's one direction is the look for the first pages (ruling 47).
The product's name has no shorter form for now, and the brand slot gives it a row of its own on a narrow page (ruling 90).

## Assumptions

Nobody has confirmed these. Each stands until the person named changes it.

| Assumption | Where | Who can settle it |
|---|---|---|
| The look beyond the first pages, as one direction with no alternatives shown (ruling 47) | [DESIGN.md](DESIGN.md#brand--style) | Operator, at the first real page of `E16` |
| A beat every 5 seconds, 12 seconds of silence before "lost", ten updates of the log a second | [Live updates](EXPERIENCE.md#live-updates) | Architect, by measuring |
| One announcement in 5 seconds; NVDA with Firefox and VoiceOver with Safari as the walks | [Accessibility floor](EXPERIENCE.md#accessibility-floor) | First screen-reader session |
| At most 40 KB of script on a page; 60 and 300 nodes as the steps for a large graph | [How it is built](EXPERIENCE.md#how-it-is-built) | Architect, by measuring |
| A sign-in to a dashboard lasts 15 minutes and is renewed | [Optional parts](EXPERIENCE.md#optional-parts) | Architect |
| The hook reports nodes and datasets, and no log text | [State patterns](EXPERIENCE.md#state-patterns) | Architect |
| A timer keeps one commit until someone changes it | [Timers](EXPERIENCE.md#timers) | Operator |
| Notices come 2 minutes before a session closes unused, and 10 and 2 minutes before its latest end | [Runs that keep no data](EXPERIENCE.md#runs-that-keep-no-data) | `E31` owner |
| The receipt of a run that kept no data holds each source's row count and fingerprint | [Runs that keep no data](EXPERIENCE.md#runs-that-keep-no-data) | Operator, in question 14 of the Dream |
| Results that pass between nodes in memory get no ledger row; the receipt names them | [Read a finished run as a receipt](EXPERIENCE.md#read-a-finished-run-as-a-receipt) | `E19` owner |
| "Which version was in use on a given day?" is worth a place at the head of a dataset page | [Find the run behind a version](EXPERIENCE.md#find-the-run-behind-a-version) | First sessions with a reviewer |
| One glossary for each install, not one for each project | [Information architecture](EXPERIENCE.md#information-architecture) | Operator |
