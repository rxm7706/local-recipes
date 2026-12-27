---
name: 'PyForge Pipeline Workbench console'
status: draft
updated: "2026-12-25"
sources:
  - ../prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md
  - ../arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md
  - ../../../../../../docs/dreams/pyforge-pipeline-workbench.md
  - ../../../../../../docs/dreams/pyforge-unifying-strategy.md
  - ../../../../../../docs/reference/library-llms-full.md
---

# PyForge Pipeline Workbench console: how it behaves

For the person who builds the first release. Tokens and looks are in [DESIGN.md](DESIGN.md); names in braces, such as
`{components.fixed-four}`, are defined there. This file and DESIGN.md win over any sketch.

**Contents:** [Foundation](#foundation) · [Information architecture](#information-architecture) ·
[Voice and tone](#voice-and-tone) · [Component patterns](#component-patterns) · [State patterns](#state-patterns) ·
[Live updates](#live-updates) · [Optional parts](#optional-parts) · [What a team may change](#what-a-team-may-change) ·
[Timers](#timers) · [Runs that keep no data](#runs-that-keep-no-data) · [People and agents](#people-and-agents) ·
[Exports, lineage and meaning](#exports-lineage-and-meaning) ·
[Interaction primitives](#interaction-primitives) · [Accessibility floor](#accessibility-floor) ·
[Key screens](#key-screens) · [How it is built](#how-it-is-built) · [Key flows](#key-flows) ·
[Testing with outside people](#testing-with-outside-people) ·
[What a requirement should hold the build to](#what-a-requirement-should-hold-the-build-to)

## Foundation

A web console, made of server-rendered Django pages that htmx updates in place, as the estate's rule asks. It is used
mostly at a desk, on a wide screen, beside a terminal. On a phone a person watches, cancels, reads a receipt and,
later, approves. Browsers are those of the PRD's
[Supported versions](../prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md#supported-versions).

**The first person at the screen** is a platform-minded engineer on the operator's own estate (ruling 14 of the
Dream), who already has a Dagster screen and a Vizro dashboard for the same pipelines. The console earns its place
there with what those two do not hold: the four fixed things, the receipt and the comparison. It links to both and
repeats neither.

**The idea that carries the design.** A run is four things, fixed before it starts: the commit, the package lock, the
parameters, the inputs. The same strip of four stands on the form, the live page, the receipt and the approval, and
the comparison lists them in the same order. A person learns it once.

**Three promises of the interface.**

1. It never claims more than it knows. What the service fixed or saw has a solid edge. What it was told has a dashed
   edge and a word that says so.
2. Every refusal names its reason and the next thing to do.
3. Nothing that matters disappears by itself.

## Information Architecture

```mermaid
flowchart TD
    IN[Sign in] --> P[Projects]
    SETUP[Set-up, once after install] --> P
    P --> REG[Register a project]
    P --> ONE[One project]
    ONE --> PIPE[Pipeline and its run form]
    ONE --> DS[Datasets]
    ONE --> ACC[Access]
    ONE --> SET[Project settings]
    ONE -. part .-> DB[Dashboards]
    PIPE --> RUN[Run: live, then its receipt]
    PIPE --> TIM[Timer]
    R[Runs, all projects] --> RUN
    RUN --> CMP[Two runs compared]
    RUN --> REP[Before a replay]
    RUN --> EXP[Export]
    RUN --> VER[A dataset version]
    DS --> VER
    VER --> RUN
    DB -. source line .-> VER
    F[Find, on every page] --> RUN
    F --> VER
    ADM[Administration] -. later .-> PARTS[Parts]
    W[Waiting for you] -. later .-> RUN
```

**Every place.** "When" gives the PRD's epic, or the Dream's ruling where the PRD as read has no epic for it.

| Place | Address | Reached from | What it is for | When |
|---|---|---|---|---|
| Set-up | `/setup/` | The link the installer prints | Make the first account with its second factor. No Story of release Run builds a sample run into set-up: it ends at the empty list of projects. From `E05` on, connect an identity provider if there is one | E01, E05, E22 |
| Sign in | `/sign-in/` | Any address, signed out | Sign in, then return to that address | E05, E22 |
| Projects | `/` | The top bar | Every project this person may see, with its last run and what is going now. In release Run: each project's name, repository address, directory and the day it was registered (ruling 89) | E22; the full list E03 |
| Register a project | `/projects/new/` | Projects | Give a repository address and a directory. The project's name is the last part of the directory, or of the address where none is given, with a number where it is taken; it is the `churn` of every address and never changes [proposed] | E22 |
| One project | `/p/churn/` | Projects | Its pipelines, and the tabs below. In release Run a small page: only the tabs that work (*Chrome*, below) | E16 and E01 as a small page; the full page E03 |
| Run form | `/p/churn/pipelines/scoring/` | Project, or a past run | Fill in and start | E01, E03 |
| Timer, and all timers of a project | `/p/churn/pipelines/scoring/timer/`, `/p/churn/timers/` | Run form, project | See and set when a pipeline runs by itself | E18 |
| Runs | `/runs/`, `/p/churn/runs/` | Top bar, project tab | Find a run by project, pipeline, person, state and where it ran | E16 as a plain list; E03 |
| A run | `/p/churn/runs/418/` | Runs, form, dataset version | Watch it; afterwards, read its receipt | E01, E02 |
| Before a replay | `/p/churn/runs/418/replay/` | A receipt | See what can be repeated, then start | E07 |
| Two runs compared | `/p/churn/compare/412...418/` | A receipt, Runs | See what changed | E07 |
| Export | `/p/churn/runs/418/export/` | A receipt | Make the evidence bundle | E08 |
| Datasets | `/p/churn/datasets/` | Project tab | Every dataset that the catalog of the newest commit read keeps as a file or outside the store, and every dataset that holds a version | E19 |
| A dataset | `/p/churn/datasets/scores/` | Datasets, a receipt | Its versions, and which one was in use on a day | E19 |
| A dataset version | `/p/churn/datasets/scores/v31/` | Dataset, receipt, dashboard | Which run wrote it, what it holds, who reads it | E04, E19 |
| Access | `/p/churn/access/` | Project tab | The project's reporting tokens; from `E05` on, who may see, run and manage, and which projects may read | E05, E16 |
| Project settings | `/p/churn/settings/` | Project tab | The repository address; branches whose commits may run and, from `E05` on, blocked commits; packages that may be built from source; the hosts that runs may reach and the folders of the host, both set by an administrator (`E01`, lines 9 and 14); limits of this project, set by an administrator; secrets, places, own links, first page; Kedro's usage reporting, off by default (ruling 95) | E01, E05, E20, ruling 15 |
| Dashboards | `/p/churn/dashboards/` | Project tab | Dashboards of the project, with the versions each shows | Part, ruling 15 |
| Kedro-Viz hand-off | `/p/churn/pipelines/scoring/explore/` | "Open in" | Leave for a page the project controls | E02, part |
| Administration | `/administration/` | A link on Your page, for an administrator | In release Run one list: the kept environments, each with its project, lock digest, the day it was built and "Remove", which a dialog confirms; a run that used a removed one says "Its environment was removed on 4 Nov 2027. The code is still kept." Health, people and sign-in, limits, record and audit, and appearance come later | E01, E21, E22 |
| Your page | `/me/` | The top bar | API tokens, second factor, theme, density, time zone | E22 |
| Find | `/find/?q=` | The top bar | One box for a run, a commit, a dataset, a digest | E03, E19 |
| Not here | any | A wrong or closed address | One page for "does not exist" and "not yours" | E01 |

**Room kept for later.** All but the template button have a sketch. None adds a second way to do something that exists.

| Place | Where it will stand | When |
|---|---|---|
| Waiting for you | In the top bar, between Runs and the find box, with a count | E09 |
| Agents | No place of their own. They appear in Runs, on receipts and in Waiting for you | E10 |
| Parts, and What is on here | A tab of Administration; `/parts/`, readable by everyone and reached from the foot of every page, which then names the parts that are on | With the first part that a team chooses (`E17`; ruling 28) |
| Start from a template | A second button beside "Register a project" | E12 |
| More forms of Export | The same Export button, also on a comparison and on a dataset version | Ruling 16 |
| About, the page nobody wrote | A project tab before Access | Ruling 16 |
| Lineage | "Where it came from" on a dataset version and on a receipt | Ruling 16 |
| Meaning, and the glossary | "What it means" on a dataset; the glossary at `/glossary/`, one for each install | Ruling 16 |
| A pipeline that keeps no data | A property of a pipeline, a session page in place of the receipt until it ends | Ruling 17 |

**Chrome.** One top bar: the brand slot, Projects, Runs, the find box, Help, the person. In release Run it holds only
what works: the name, Projects and the person's page, and Runs from the first page of runs on. The find box and Help are
absent until they lead somewhere (ruling 89). A breadcrumb under it. Inside a project, one row of tabs: Pipelines, Runs,
Datasets, Dashboards (part), About (later), Access, Settings. A tab that a person may not use is absent. Until `E03`
brings the full page of a project, release Run has a small one at `/p/churn/`, reached from the project's name in the list
of projects. It holds only the tabs that work, always in the order above. Runs comes first, with the runs of that project;
Access, Settings, Pipelines and Datasets follow as their Stories come. Pipelines lists the pipelines of the newest commit read,
each a link to its run form, and the page opens there once that tab works. [Proposed: the designer confirms it when
the sketch is redrawn (ruling 46).] The foot of
every page names the version and the licence, and the parts that are on once the Parts page has come (ruling 28).

**Rules of address.**

- A run has one address for life. The live page becomes the receipt at the same address.
- WHEN a run ends while a person watches it, the console shall keep the page as it is and offer "Show the receipt".
  WHEN a person opens an ended run, the console shall show the receipt first.
- A comparison, a filtered list, a log line and a graph node each have an address that a person can send.
- IF a person holds no grant on a thing, THEN the console shall answer with the same page and status as for a thing that
  does not exist (Refuse by default, INV-7).

**Depth.** One dialog at a time, and only to confirm an act. Replay, export, turning a part on and approving are pages.

**Widths.**

| Width | What changes |
|---|---|
| 1200px and up | Graph and log side by side; form and strip of four side by side |
| 760 to 1199px | Graph above log; the strip after the fields |
| Under 760px | The node list opens in place of the graph; tables become blocks; the strip is two by two |

Sketches of the places that are not one of the five moments: [first sign-in](wireframes/the-rest-of-the-map.html#state=setup),
[first run](wireframes/the-rest-of-the-map.html#state=first), [sign in](wireframes/the-rest-of-the-map.html#state=signin),
[projects](wireframes/the-rest-of-the-map.html#state=projects), [no projects yet](wireframes/the-rest-of-the-map.html#state=noprojects),
[register](wireframes/the-rest-of-the-map.html#state=register), [a project](wireframes/the-rest-of-the-map.html#state=project),
[before a replay](wireframes/the-rest-of-the-map.html#state=replay), [export](wireframes/the-rest-of-the-map.html#state=evidence),
[access](wireframes/the-rest-of-the-map.html#state=access), [health](wireframes/the-rest-of-the-map.html#state=admin). The
rest are linked where they are described.

## Voice and Tone

Plain, exact, unhurried. The product says what happened, why, and what to do next. It does not praise, apologise or
joke. A sentence names who did a thing: Ana, the timer, Dagster, PyForge Pipeline Workbench.

| Write | Not |
|---|---|
| This commit cannot run. It holds no package lock, so nobody could repeat the run. | Error: missing lockfile! |
| The run passed its memory limit of 4 GB. PyForge Pipeline Workbench stopped it. | Oops, something went wrong |
| Succeeded, as Dagster reports | Success |
| No rows were kept. | Unfortunately, data is unavailable |
| 1 thing changed before the run, and 3 of 4 outputs differ. | Changes detected |
| Nobody was asked: churn does not require approval. | N/A |

- A button is a verb and its object: "Run scoring", "Cancel run". "Stop" is never a button, because `stopped` is what a
  limit does.
- A time is a clock time with its day. A list may say "Yesterday"; a receipt never does. A receipt gives the time zone.
- A number carries its unit. Thousands are set apart with a narrow no-break space.
- The console never says "proof" or "guaranteed". It says what it fixed, saw or was told.

**Words that differ from the PRD.** One does.

| PRD noun | On the screen | Why |
|---|---|---|
| `observed`, on a reported run | Checked | It names what the service did with a fact that it was told |
| `pruned`, `unpinned`, and every run state | The same word, capitalised | |

## Component Patterns

Behaviour only. Looks are in [DESIGN.md](DESIGN.md#components); all sixteen are drawn in
[mockups/components.html](mockups/components.html).

| Component | Behaviour |
|---|---|
| Button | A press that starts something takes effect once. The request carries a key made with the page, so a second press, or a press after a lost answer, returns the same run |
| State mark | Always shape and word. Where the state is old, the word says "as of" and a time. Where another tool said it, the word says "as Dagster reports" |
| Tag | Qualifies; never replaces a state |
| Strip of four | Cells in the order commit, package lock, parameters, inputs. Its heading says when they were fixed and by whom. A missing one says "Missing" |
| Field | Built from the parameter's type. Its help holds the project's description and the type in words. A type that was guessed carries "Type inferred". A nested type becomes a titled group |
| Notice | In the page, above what it is about. `role="alert"` for a failure or a lost connection, `role="status"` for the rest |
| Table | Sort and filter are links and a form, so they work without scripts and have an address. Fifty rows, then "Older" |
| Graph and list | One switch, remembered for each person. Both hold the same facts |
| Log | Follows the newest line until the reader scrolls up; "Follow" returns. See [Live updates](#live-updates) |
| Facts | A question that has no answer says so in words; the row is never dropped |
| Copyable id | Copies the whole id and says "Copied" |
| Open in | Links to other tools. A link to a tool that does not answer stays, and says since when |
| Source line | Names versions and runs, each a link, and leads back to the project. The product makes it, never the page it stands on |
| Tabs | Links to pages, not panels |
| Dialog | Focus starts on the button that changes nothing. `Esc` closes it |
| Top bar | "Find" takes a run number, a commit, a dataset name or a digest, and goes straight to a single match |

## State Patterns

**A run.** The words are fixed; nobody can change them.

| State | The page says | What a person can do |
|---|---|---|
| `requested` | Requested, and the step that goes on: reading the commit, installing packages (131 of 214) or checking | Cancel |
| `refused` | Refused, before anything ran, and which of the four is missing, or why else (see *A refusal*) | Change and run |
| `refused`, after a failed install | Refused, before anything ran: its packages could not be installed | Read the install output |
| `waiting` | Waiting for an approver, since when (E09) | Cancel; an approver decides |
| `waiting`, after a change | This request changed at 10:51, so its approval no longer counts (E09) | An approver decides again |
| `rejected` | Rejected by whom, with the reason (E09) | Change and run |
| `queued` | Queued, 2nd in line, and why: the limits of the runs that are going fill the memory that runs have on this machine (`E01`, line 13) | Cancel |
| `running` | Running, 4 of 8 nodes done, 1 min 12 s of 1 hour | Cancel, pause updates |
| `running`, after a cancel | Cancelling. Its processes have up to 30 s to stop | Nothing |
| `succeeded` | Succeeded, and how many versions it wrote | Replay, change and run, compare, export |
| `failed` in a node | Failed, in which node, with the error and its line | Go to the error, change and run |
| `failed` before a node | Failed before it started: its container could not be started | Change and run |
| `stopped` | Stopped, and which limit it passed | See who can raise it |
| `cancelled` | Cancelled, by whom | Change and run |
| `cancelled`, by a block | Cancelled before it started, because Mirela blocked commit 8e35b31 at 10:02 | Choose another commit |
| `lost` | Lost, its processes are gone, and when they were last seen | See which versions were finished |
| `lost`, a reported run | Lost, last heard at 10:11:19. Nobody told PyForge Pipeline Workbench how it ended | See what it reported until then |
| `lost`, then a late report | Lost, last heard at 10:11:19. At 10:21:40 it reported that it had succeeded | Read both. The state stays Lost |

IF the service or its machine was down, THEN the receipt of a lost run shall give two times: when the run was last seen, and
when it was declared lost.

**Who may cancel.** From `E05` on a runner cancels their own runs, and an owner any run (`E05`, line 4). For anyone
else the button is absent.

**A node.** Not started, running, done, failed, stopped here, not reached, not reported, last seen running. IF a runner
reports no nodes, THEN the console shall mark every node "Not reported" and shall show no progress figure.

**A refusal.** Each names its reason and one next act (INV-30), at the field, on the receipt or in the API's answer.
Eight that no sketch shows:

| What is refused | The page says | The next act |
|---|---|---|
| A disk limit above the ceiling (`E01`, line 6) | 60 GB is above the ceiling of 50 GB that was set at install. A higher ceiling needs the root step of the install again | Enter 50 GB or less |
| A run whose memory limit is above the machine's budget (`E01`, line 21) | A run of churn may use 16 GB of memory. All runs together have 12 GB on this machine | An administrator lowers the limit of churn |
| A run whose lock names a package only as source, a local package by path excepted (`E01`, line 22) | The package lock names pyfoo 2.1.0 only as source, so it does not fix what a build of it makes | An owner allows it in the project's settings |
| A value for a sensitive parameter (`E03`, line 10) | churn names `api_key` as sensitive, so a request cannot set it. The value was not kept | An owner sets it in the project's secrets |
| A run of a commit on no listed branch (`E01`, line 16) | Commit c4a1f53 is on no branch that churn lists | Choose a commit on a listed branch |
| A run of a blocked commit, from `E05` on (`E05`, line 14) | Mirela blocked commit 8e35b31 on 4 Nov 2027 at 10:02 | Choose another commit |
| A replay (`E07`, line 2) | Run 418 cannot be replayed, and which cause it is: an input was pruned; its branch left the project's list; no listed branch at the new repository address holds its commit; an owner blocked its commit | Change and run |
| A new repository address from somebody who may see churn and is no owner of it, from `E05` on (`E01`, line 23) | Only an owner of churn can change its repository address. Nothing was changed | An owner changes it in the project's settings |

**A fault that nobody foresaw** is no refusal: something may have been done. Its words name no blame but the service's
own, and show no text of the error (*proposed*).

| What went wrong | The page or the command says | The next act |
|---|---|---|
| A page could not be made | PyForge Pipeline Workbench has failed, and it was not your doing. Fault 7f3a91 stands in the service's log. What you asked for may have been done or not | Look at the list of runs before you ask again. If it comes back, give the machine's administrator that number |
| The same, through the API | Status 500, `internal_error`, the same number and the same next act | The same |
| An install was broken off | The install stopped at step 4 of 7, starting the database, because the disk is full. The service is not running | Make room, then run the same command again. It goes on from step 4 and keeps what it finds |
| A command failed by its own fault | `pyforge-pipeline-workbench` has failed. Fault 7f3a92 stands in the service's log. It ends with exit code 70 | Give the machine's administrator that number |

A command ends with 0 when it did what it was asked or had nothing to do, 1 when it refused and changed nothing, 2 when
it was written wrongly, 3 when it was broken off, and 70 on a fault of its own (pyforge-pipeline-workbench:AD-54).

**A command that did not run to its end** (*proposed*):

| What went wrong | The command says | The next act |
|---|---|---|
| It was written wrongly | `pyforge-pipeline-workbench` does not know the option `--pipline`. Nothing was done. It ends with exit code 2 | Run the same command with `--help` |
| It was interrupted | The command was stopped before it was done. What you asked for may have been done or not. It ends with exit code 3 | Look at the list of runs before you ask again |
| The reader of its output closed the pipe | Nothing more is printed, and no text of an error. It ends with exit code 3 | None |
| It could not write its output or a file | `pyforge-pipeline-workbench` could not write `receipt.json`: no space is left on the device. It ends with exit code 3 | Make room, then run the same command again |

**A dataset version.** Held: the store has the data, as rows or as a file. Pruned: the data was removed on a day, by an
owner's order (`E19`, line 12) or, from `E04` on, by a rule that the project sets; the record
stays. Unpinned: the store was only told where it is, and it may have changed since.

**Who vouches for a run.** Three kinds, told apart by a tag beside the state.

| Kind | Tag | The strip says | What is missing |
|---|---|---|---|
| Started and run here | none | Fixed at 09:41:07, before anything ran | Nothing |
| Handed to an orchestrator | On Dagster | Fixed at 09:41:07, then handed to Dagster | Limits, the log and the end are Dagster's; the page links there |
| Started elsewhere, reported by the hook | Reported | Reported by the run, not fixed by PyForge Pipeline Workbench | No cancel, no log, no isolation (`E16`, line 7); outputs are unpinned. From `E07` on, no exact replay |

On every page of a run, made here or reported, each cell of the strip and each line of the receipt carries "Checked" or
"Reported" (INV-24, pyforge-pipeline-workbench:AD-18). Checked means that the service fixed it, received it or compared it with
something it holds: the commit is in the repository, the store served the input. Reported means that code inside the
run, a hook or an orchestrator said it: on a run made here, the node that failed and the type of its error. WHILE a reported run is going, the
console shall say "Running, last heard 14 s ago" and shall offer no cancel.
IF it has been silent for 3 minutes, counted while the service is up, THEN the console shall show it as Lost, with the
time it was last heard (`E16`, line 5), and shall not say that it failed. A Dagster job that holds no step for its end
always ends so, even when it went well (ruling 39).

**Words that release Run also needs.** A project that could not be fetched: "Not read yet:" and the reason, with "Read it
again" (`E01`, line 1; ruling 92). A reported run without a run key: "One part of a run. This process gave no run key."
(`E16`, line 6). A gap: "Reports are missing between 10:04 and 10:09." (`E16`, line 3). An input that the commit holds:
"In the commit", and not Unpinned (ruling 97). A dataset that the catalog names twice or more: its page lists every
name (ruling 98). A run page names each host it could not reach: "Could not reach api.example.org." (`E01`, line 9).

**A kept file.** A version may be a file and not rows. Its page gives the name, size and digest in place of columns. A
comparison counts the changed rows and columns of Parquet, CSV and JSON lines files. Any other file that changed is
"Different, as bytes" (`E07`, line 4; pyforge-pipeline-workbench:AD-63).

**A trial install** (ruling 22). IF the service was installed with no root, THEN the foot of every page shall say "Trial
install: runs are less separated from the service", every receipt shall say so beside "Ran in its own container", and
Health shall list it among the settings that are weaker.

**An untested host.** IF the host runs SELinux, and until the containment trial has passed on such a host, THEN the
installer and Health shall say "Untested: this machine runs SELinux, and nobody has tried yet whether a run stays
contained there" ([what must be proved
first](../arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md#what-must-be-proved-first)).

**A replay.** The button is "Replay run". Beside it, before a replay and after one, stands "A replay repeats the
ingredients, not the result" (`E07`, line 9). Its title line carries "Replay of 418". Its versions are never "Latest",
and the dataset page says so.
IF a pipeline writes outside the store, THEN the console shall name each target and ask before a replay writes it.

**A blocked commit** (ruling 42). *Project settings* list the branches whose commits may run; an owner adds one or
takes one off, which until `E05` is the only way to stop a commit (`E01`, line 16). From `E05` on an owner also blocks
one commit there, by its id (`E05`, line 14). A dialog first says what follows: every new run of it is refused, a
replay and a timer's run included; one that is queued or waiting ends as Cancelled; one that is going on is not
stopped. It also says what the block does not reach: the commits built on this one, and the versions that it wrote,
which an owner prunes on the page of each dataset. The row then reads "8e35b31, blocked by Mirela on 4 Nov 2027 at
10:02", with "Lift the block". A form at a blocked commit says so in place of its Run button.

**A comparison.** Equal, Different with the rows and columns that changed, or Not comparable with the reason. The first
sentence of the page counts them.

**A new repository address** (ruling 44). An owner changes the address in *Project settings* (`E01`, line 23). Until
`E05` that is the one account. For anyone else the button "Change the address" is absent. The change needs a sign-in
confirmed in the last 10 minutes (ruling 93). A dialog first says what follows. A run that is queued ends as Cancelled,
and one that is going on is not stopped (ruling 94). An earlier commit runs again, in a replay too, only if a listed branch at the new address holds it (`E05`, line
11). From release Watch on, each secret that was entered for the old address counts as not set until an owner enters it
again (`E20`, line 8). The address then carries "Changed by Mirela on 4 Nov 2027 at 10:02", and the change is an audit
event.

**A secret to enter again.** WHEN the repository address of a project has changed, *Project settings* shall show each
secret that was entered for the old address as "Not set, since the address changed on 4 Nov 2027", and ask an owner to
enter it again, first the credential that fetches a private repository (`E20`, line 8). Until that one is entered no
run starts here. Until each other one is, a run starts with an empty entry for it (`E01`, line 19), and its receipt
names it (`E20`, line 4).

**A page.**

| State | Treatment |
|---|---|
| Loading | Pages arrive whole. Only three pieces of work take longer: reading a new commit, counting changed rows, making an export. Each shows what it is doing and how long it took before, and goes on if the person leaves |
| The check of groups, from `E05` on | On a person's first request after 5 minutes the service asks the identity provider for their groups again, and the page waits for the answer, 5 seconds at most (`E05`, line 5; pyforge-pipeline-workbench:AD-43). It arrives late and whole; no other page stands in between |
| The identity provider does not confirm | "Your identity provider did not confirm you, so this page stays closed. Runs go on." One button: "Try again" (`E05`, line 7) |
| Empty | One sentence that says why it is empty, one that says what fills it, at most one button |
| Nothing found | What was searched, and where to look instead |
| No access | "Either no such page exists, or it belongs to a project you have no access to" |
| Access ended while looking | The stream closes; the page says "Your access to churn ended at 10:02" and shows no newer data |
| The service does not answer a form | "It may have started the run, or not. Press Run again: the same request never starts a second run" |
| Signed out while typing | Sign in, then back to the form with every value kept |

## Live Updates

One stream feeds a run page with four kinds of message: the run's state, a node's state, numbered log lines, and a beat.
Server-sent events carry them well, because nothing goes back up the stream; the Architect chooses.

- WHILE the stream is open, the console shall show the time of the service's last word.
- WHEN lines arrive, the console shall add them at the end, in at most ten batches a second. [ASSUMPTION: ten]
- IF no beat has arrived for 12 seconds, THEN the console shall say "This page lost its connection", change "Running" to
  "Running, as of 09:42:19", stop the clock, and say "That does not stop the run". It shall not say that the run is still
  going, because the page cannot know. [ASSUMPTION: a beat every 5 seconds, 12 seconds of silence]
- WHILE the connection is lost, the console shall try again after 1, 2, 4 and 8 seconds and then every 30, each with a
  random spread, and shall show the wait and a "Try now" button.
- WHEN the connection returns, the console shall ask for the lines after the last one it holds, put a marker row where
  the gap was, and say how many lines arrived.
- WHILE a browser tab is hidden for more than 60 seconds, the console shall close its stream, and shall reopen it when the
  tab is seen. A browser gives one host about six connections under HTTP/1.1, and each stream holds one.
- WHEN a person presses "Pause updates", the console shall hold the page still and say how many lines wait.
- IF the log passed its size limit, THEN the log shall show one row in place of the cut, with the number of lines cut.

**Ten thousand lines.** The page holds at most 2,000 lines; 500 earlier ones come at a press, and the newest are one
press away. "Find in log" asks the service, because the browser's own search sees only the lines on the page. The whole
log is one link away as text. Measured on 2026-12-23 in headless Chromium with the processor slowed four times, with
one row for each line:

| Lines on the page | First drawing | Adding 20 lines, mean |
|---|---|---|
| 2,000 | 307 ms | 9 ms |
| 10,000 | 1,560 ms | 35 ms |
| 100,000 | 10,846 ms | 389 ms |

## Optional Parts

The core works with every part off. A part adds to a slot; it never changes a page's order, a state's word or the record.

| Slot | With no part on | A part adds |
|---|---|---|
| Where a run executes | The receipt says "Ran in its own container". The form asks nothing | Dagster, Airflow: a choice on the form or in project settings, the tag, "as Dagster reports" |
| Where rows live | "Held in PostgreSQL", or "Held as a file" for a file the store keeps (ruling 19) | DuckLake (ruling 20): the same line with another name |
| Open in | The line is absent | Kedro-Viz, Dagster, Airflow, a dashboard, a project's own links |
| Dashboards | No tab, no "Shown in". See "With no dashboards" below | Vizro: the tab, "Shown in" on a version, the source line |
| Asked by | A person, a token or a timer | The agent door: "Ana's agent, for Ana" |

The PRD counts six [extension points](../prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md#extension-points).
What starts a run and what an agent can reach share the slot "Asked by". What a person looks at has two, "Open in" and
"Dashboards". What leaves the product is no slot: it is the Export button.

**Rules.**

- A slot with one possible value shows a fact, not a control.
- IF a part is off, THEN the console shall show nothing of it, except to an administrator on the Parts page, once that
  page has come. No page advertises a part.
- IF a part is on and does not answer, THEN its links shall stay and say since when, and the page around them shall work.
- IF a project depends on a part that is off, THEN the service shall refuse its new runs and name the part. It shall never
  fall back in silence: not to another place, and not past an approval.
- The live graph, the log and the receipt belong to the core. Kedro-Viz is for exploring, not for watching.

**Which parts are on.** Held (ruling 28): the Parts page, "What is on here" and the names at the foot of every page
come together, with the first part that a team chooses (`E17`). Until then no page lists the parts, and an
administrator lists them and turns one on or off on the command line. This is what waits: the foot of every page names
the parts that are on and links to "What is on here", which says in one line what each changes for the reader. An
administrator turns one on at *Administration, Parts*: read what it changes, give its address, check the connection,
turn it on. The page holds a table of what PyForge Pipeline Workbench can promise in each place a run can execute.
Turning one off first names the projects that depend on it.
Sketches, held with the page: [Parts](wireframes/the-rest-of-the-map.html#state=parts),
[turn one on](wireframes/the-rest-of-the-map.html#state=turnon),
[turn one off](wireframes/the-rest-of-the-map.html#state=turnoff),
[what is on](wireframes/the-rest-of-the-map.html#state=whatson).
Not held: [a receipt with every part off](mockups/receipt.html#state=partsoff).

**Pages the project controls.** Kedro-Viz and Vizro pages come from project code, which is untrusted (ruling 10).

- The console shall open them in a new tab, at an address that shares neither origin nor cookies with the console, and
  shall say so first.
- Another port on the same host is not enough: a browser sends cookies to every port of a host.
- For Kedro-Viz, prefer the static build, made in a container for each commit and served with a policy that sandboxes it.
  Its page asks for fonts from Google; the same policy must block that (No silent calls, INV-17).
- The console promises its accessibility level for its own pages. The hand-off page says that these are not its own.

**Dashboards, there and back.** A Vizro dashboard is a running program. It cannot be put inside another page and it has no
sign-in of its own, so it is a place the product takes a person to.

- **There.** From a version: "Shown in: Churn overview. It now shows v31, not this version. Open it at v14." From a run:
  "Open in". From the project: the Dashboards tab, which names the version each dashboard shows.
- **Signing in.** The service signs the person in to that one dashboard with a pass that lasts 15 minutes and is renewed
  only WHILE the person may see the project. IF that right ends, THEN the dashboard shall close with the page's words for
  "access ended". [ASSUMPTION: 15 minutes]
- **Back.** The source line heads every dashboard: the versions, the run, and "Back to churn".
- **Files.** A dashboard's own button saves a table as CSV or a workbook with no word of where it came from. The page says
  so, and points to the version.
- IF a dashboard runs elsewhere, THEN the console shall list it and say that it does not know what it shows.

**With no dashboards.** The product must read well with none: Vizro's maintainers said in October 2026 that its public
development is slowing. The page never leaves a hole where a chart might be. In its place a person has:

| They want to | They use |
|---|---|
| See what a run made | The receipt: each version with its rows, columns and digest |
| See whether a figure moved | The comparison, with the rows and columns that changed |
| Look at a chart | A PNG picture that a node saved, shown on the version's page (`E19`, line 7) |
| Open the tool the team already has | A link of the team's own under "Open in" |
| Take the rows away | Export |

The console says "dashboard" wherever it can, and names Vizro only on the Parts page and in "What is on here", so another
tool could take the slot.
Sketches: [dashboards](wireframes/the-rest-of-the-map.html#state=dashboards), [the way back](wireframes/the-rest-of-the-map.html#state=board),
[the hand-off](wireframes/the-rest-of-the-map.html#state=explore).

## What a Team May Change

| Who | May change | Where |
|---|---|---|
| A person | Theme, density, time zone; saved views with their columns, sort and filter | Your page; "Save this view" |
| A project owner | The first page of the project, from blocks in an order: a note, saved views, dashboards, pipelines. Links of the team's own under "Open in". Where runs execute and rows live, among the parts that are on | Project settings |
| An administrator | The name, the mark and its one hue; limits; parts | Appearance; a project's settings for its limits, hosts and folders; the command line for parts, until the Parts page has come (ruling 28) |

**Nobody may change** the words, shapes and hues of states; the four and their order; the questions of a receipt, their
order and its last sentence; what the record holds; the columns Run and State in any list of runs. A receipt from one
install must read the same in another. A note is plain text with links, shown as the team's own words. No setting takes
HTML, a style sheet or a script.
Sketches: [a saved view](wireframes/the-rest-of-the-map.html#state=saveview), [a team's first page](wireframes/the-rest-of-the-map.html#state=landing),
[project settings](wireframes/the-rest-of-the-map.html#state=psettings), [appearance](wireframes/the-rest-of-the-map.html#state=appearance).

## Timers

A pipeline has at most one timer (ruling 18), and an owner sets it (`E05`, line 4). It starts that pipeline and does
nothing else: no waiting for another pipeline, no past dates filled in.

- **In words.** "Every weekday at 07:00 in Europe/Berlin", chosen from lists, with the next three times written out.
  "Write it as cron" is there for who asks; a line that the lists cannot express is shown as cron, with its next three
  times.
- **Whose rights.** Those that the owner who saved it holds at each start. Runs say "Mirela, by the timer". IF three
  starts in a row are refused for a cause that only a person can remove, THEN the timer shall pause, and the project's
  page shall say why (`E18`, line 3): Mirela can no longer run churn; the commit is on no listed branch (`E01`, line
  16); an owner blocked it (`E05`, line 14); it now names one of the timer's parameters as sensitive
  (pyforge-pipeline-workbench:AD-15). An owner takes the timer over or changes it.
- **Which commit.** Always this one, until someone changes it; or the newest commit of a branch at that moment.
  [ASSUMPTION: the first is the default]
- **When it cannot start.** IF the last run is still going, or a git host or the identity provider does not answer,
  THEN the service shall skip that time and list it with the reason and a "Run it now" button (`E18`, lines 3 and 4).
- **After downtime.** WHEN the service returns after downtime, it shall start a timer once at most, and only for a time
  that it missed less than 1 hour ago. That run says "Mirela, by the timer, 25 min late". Every other missed time joins
  the list (`E18`, line 5).
- **Where to see them.** A Timer column on the project's pipelines, and one page with every timer of the project: when,
  next, whose rights, how the last one ended, the tray, and the times that did not start. Two failures in a row put a notice on
  that page and on the project.
- **When an orchestrator takes over.** The row says "Every weekday at 02:00, kept by Dagster", gives the next time as
  Dagster tells it, and links there. PyForge Pipeline Workbench's own timer is off, so nothing runs twice. When the
  project comes back, its timer returns paused.

Sketches: [set a timer](wireframes/the-rest-of-the-map.html#state=timer), [all timers](wireframes/the-rest-of-the-map.html#state=timers).

## Runs That Keep No Data

Later than the first release (ruling 17). The tag is "Keeps no data". An owner sets it on the pipeline, in project
settings, for every run of it, so that nobody looks for rows that were never kept. It stands on the pipeline, the form,
the run, the receipt and the timer.

1. **The form** asks for the conditions, when to run, and what is wanted at the end: a dashboard to look at, a workbook, a
   slide deck, a Markdown deck. On a timer only a file is offered, because nobody is there to look at a dashboard.
   With dashboards off, that choice is absent.
2. **The session.** When the run ends, its page is the session: the dashboard, the files to take, what goes and what
   stays, who else is looking, and "Open until 11:45 at the latest. It closes sooner after 15 minutes without use"
   (`E31`, line 1). A notice comes 2 minutes before 15 unused minutes are over, and "Keep it open", one press, counts
   as use. A notice also comes 10 and 2 minutes before the latest end, 2 hours after the run, which no press moves.
   "End session now" asks once.
3. **The end.** The working data and its container are removed. A dashboard tab still open keeps the picture it last drew
   and answers nothing. IF the working data cannot be removed, THEN the page shall say what is still there and that the
   service keeps trying.
4. **The receipt** says "No rows were kept", lists each source with its row count and fingerprint, and what came out. "Can
   it be repeated" answers: the code, packages and parameters can; the sources are read as they are on that day. Rows
   cannot be compared; settings and fingerprints can. [ASSUMPTION: the receipt may hold the shape and the fingerprint of a
   source, which the Dream still asks in its question 14]
5. **A timed run nobody watched** leaves its file in the tray for up to 72 hours (ruling 21). The tray is a list on the
   timers page: the file, the run, "Waits until Thu 11 Nov, 06:02, then deleted", and "Fetch it". The project's pipelines
   say "1 file waits". Afterwards the row and the receipt say who fetched it, or "Deleted on Thu 4 Nov, 06:02. Nobody
   fetched it". The tray says that a file in it holds data.

Sketches: [form](wireframes/the-rest-of-the-map.html#state=nform), [session](wireframes/the-rest-of-the-map.html#state=session),
[receipt](wireframes/the-rest-of-the-map.html#state=nreceipt).

## People and Agents

One list, one record, one set of rules (INV-8). An agent has no page, no icon and no lane of its own.

**One account until `E05`** (ruling 29). Until then only the first administrator has an account (`E22`, lines 5 and 6),
and it owns every project. Four places show what that one account needs:

| Place | Until `E05` | From `E05` on |
|---|---|---|
| The last step of set-up | "How you sign in": with the password and the second factor of the first step, and the command on this machine that gives a new set-up code when that factor is lost (`E22`, line 13) | "How people sign in": connect an identity provider, or go on with the one account. Beside a provider that account stays as the recovery administrator (`E05`, line 1) |
| Sign in | A password and the second factor | The same, until a provider is connected; then "Continue with your organisation", and a link for the recovery administrator |
| *Access* | "You own churn. Nobody else has an account here", and the project's reporting tokens | Those tokens, and which projects may read; with a provider also who may see, run and manage |
| *People and sign-in* | One account and its second factor. "Nobody else can sign in" | The same, until a provider is connected; then the provider, its groups, and who may register projects (`E05`, line 10) |

**Signing in, until `E05`** [proposed: the architect and the operator settle the kind of second factor, the password's length and whether there are recovery codes]. The second
factor is a six-digit code from an authenticator app (TOTP, which django-allauth gives). Set-up asks for the set-up code,
a name and a password of at least 15 characters; then it shows the key as text to copy and as a picture, asks for one
code, and only then makes the account. Sign-in asks for name, password and code. A refusal says "That name, password or
code is not right. Try again, or get a new set-up code on the machine." and never which of them. There are no recovery
codes: the command on the machine is the way back (`E22`, line 13). With a new set-up code, set-up asks for a new password
and a new second factor, and makes no account. A fresh sign-in (a new repository address, an import) asks for password
and code again, then returns to the act. "Sign out" stands on Your page.

- **Who asked** always has two halves: on whose behalf, and by which way in. "Ana, in the console." "Mirela, by the API
  with the token nightly." "Mirela, by the timer." "Ana's agent, for Ana, through the agent door." The first release
  already records both halves.
- **Tokens.** A person makes, lists and ends API tokens on *Your page* (`E22`, line 14); an owner does so with a
  project's reporting tokens on *Access* (`E16`, line 10). A row gives the name, what the token may do, which is never
  more than its holder may, and the day it expires, one year ahead at most, with "End it". A new token is shown once,
  as a copyable id under "Copy it now. PyForge Pipeline Workbench cannot show it again". A reporting token adds "Keep it
  out of the repository. It can report runs of churn, and nothing else" (`E16`, line 2).
- **Seeing agent work.** Runs can be filtered by "Asked by: agents". The state word an agent receives is the word on the
  page.
- **Approving (E09).** "Waiting for you" lists requests. One request is one page: who asks, in whose name; the strip of
  four with "Exactly this will run"; and, in each cell, what differs from the last good run. The four are fixed when the
  request is made, inputs included, so that nothing moves between the decision and the start.
- The approver confirms who they are again before the decision counts. There is no way to approve several at once.
- An agent's own explanation is shown as a quotation, "In its own words, not checked", and never inside the strip.
- IF any of the four changes after an approval, THEN the console shall say "This request changed at 10:51, so its approval
  no longer counts", show what changed, and ask again.
- **Suggestions (ruling 16).** An agent may suggest a description or a term. It stands in a dashed frame as "Suggested by
  Ana's agent. Not accepted", with Accept, Edit then accept, and Refuse. It has no effect, and appears in no export, until
  a person accepts it. Both names go in the audit record. A refused text is not suggested again.

Sketches: [approve](wireframes/the-rest-of-the-map.html#state=approve), [a void approval](wireframes/the-rest-of-the-map.html#state=void),
[runs in one list](wireframes/the-rest-of-the-map.html#state=runs).

## Exports, Lineage and Meaning

Later than the first release (ruling 16).

- **Export.** One button, always last in the row of actions, on a run, a comparison and a dataset version. It offers the
  evidence bundle, a workbook, a slide deck, a Markdown deck. Every sheet and slide carries the source line. A column
  classed as personal is left out unless the person asks. [Sketch](wireframes/the-rest-of-the-map.html#state=export).
- **About.** Rebuilt after every run. Each text carries its origin: from the code, with file and line; from the runs;
  written by a person, with the day; suggested by an agent. A person corrects code text in the code, or writes their
  own beside it, which then comes first. [Sketch](wireframes/the-rest-of-the-map.html#state=about).
- **Lineage.** The same graph and list pair, from a source to a dashboard or a file. A step in a project the reader may not
  see stands as "Not yours to see", so that the path has no silent gap. [Sketch](wireframes/the-rest-of-the-map.html#state=lineage).
- **Meaning.** Owner, description and classification of a dataset and its columns, and terms from the glossary. It is
  never part of a run record. [Sketch](wireframes/the-rest-of-the-map.html#state=meaning).

## Interaction Primitives

- **Keyboard.** Everything a mouse reaches, a keyboard reaches. No single-key shortcuts, so none can clash with a screen
  reader or be pressed by accident.
- **In the graph.** One Tab stop. Down goes to the first node that reads what this one wrote; Up goes back the same way.
  Right and Left step through all nodes in running order. Home and End go to the first and last. Enter moves the log to
  where the node began. In a lineage graph, Right and Left follow the path, Down and Up step through all.
- **In the log.** Arrow keys, Page Up and Page Down scroll. End returns to following.
- **Mouse.** Click acts. Nothing needs a drag, a double click or a hover. Zoom has buttons.
- **Forms.** Enter submits only from the button. A value is checked when the person leaves the field and again on submit.
- **Never:** toasts, endless scrolling, a page that moves by itself, a dialog on a dialog, a greyed button, a colour as the
  only sign, confetti, a countdown in seconds.

## Accessibility Floor

WCAG 2.2 level AA on every page of the console (Usable by keyboard and screen reader, INV-19). Contrast figures are in
[DESIGN.md](DESIGN.md#colors).

**Focus order.** Skip link, top bar, breadcrumb, then the page in reading order.

| Moment | Order in the page | Steps that matter by keyboard |
|---|---|---|
| Fill in a form | Commit, Kedro configuration, parameters in the project's order, tags, the strip, Run | On an invalid value, focus goes to the notice, whose link goes to the field |
| Watch | Pause, Cancel, the strip, "Open in", Graph or List, zoom, the graph (one stop), log tools, the log | "Skip to log" is the second link on the page |
| Read a receipt | Replay, Change and run, Compare, Export, the strip, the answers | Each question is a term in a list, so a screen reader can step through them |
| Compare | Change a run, the count, before the run, outputs | The head cell of each column names its run |
| Find the run behind a version | Day, Find the version, Open run, the versions | Focus goes to the answer after a search |

**The graph in words.** The list view is the text alternative, and holds every fact of the graph: name, state, time, what
a node reads, what it writes. The graph itself has a name with a summary: "Pipeline scoring as a graph. 4 of 8 nodes
done, 1 running, 3 not started." Each node's name is its label, state, time and place: "score_customers, running, since
09:42:10, node 5 of 8".

**What is announced.**

- Politely: a node that starts or ends, the end of a run that went well, a copied id, a connection that returned. At most
  one message every 5 seconds; several become one: "3 more nodes done, 12 of 40". [ASSUMPTION: 5 seconds]
- At once: a run that is refused, fails, is stopped or is lost; a lost connection; a form that was not accepted; a
  session that ends in 2 minutes.
- Never: log lines as they arrive. A count of new warnings and errors joins the polite message.

**Motion and colour.** Nothing loops. A changed node, row or line fades once in 600 ms, or not at all when the reader asks
for reduced motion. "Pause updates" stops everything that changes by itself. State never rests on hue.

**Time.** A session or sign-in that is about to end says so at least 2 minutes before, and one press extends it. In
release Run a sign-in lasts 24 hours, more than the 20 hours from which WCAG 2.2 (2.2.1) asks for no
warning, so no page warns [proposed: the
architect confirms the length]. One
end cannot be moved: 2 hours after a run that keeps no data (`E31`, line 1).

**Checks, each release.** An automated scan of every page in both themes. A keyboard walk through the five moments. A
screen-reader walk through the same five, with NVDA in Firefox and VoiceOver in Safari, that ends with the listener
saying which node failed and why. [ASSUMPTION: these two pairs] The scan is `axe-core` (ruling 102). The first walk is
made in Windows in a virtual machine and the second on a borrowed Mac, or has a written waiver that ends before anyone
outside the estate is offered the product (ruling 80).
 Release Run
makes neither screen-reader walk: the operator waived both, and they are due at release Watch (ruling 109).

## Key Screens

The five moments of the first release. Detail beyond this belongs to each epic's own document.

### Fill in a typed form

**For:** E01, E03. **Sketch:** [run-form.html](mockups/run-form.html). **Order:** what it does and when it last went well;
code; parameters; tags; the strip "This run will use"; Run.

In release Run (`E01`) the form takes no values. It has no parameter field, no tag box and no choice of Kedro
configuration: those come with `E03` (lines 1, 5 and 7), and until then a request that carries values is refused
(pyforge-pipeline-workbench:AD-15). Its order is: what it does; code; the name of the configuration it will use, as text; the strip
"This run will use", whose Parameters cell lists the values of the commit; "This version runs the values of the commit.";
Run. Its states say: "This pipeline takes no parameters. The commit and the inputs decide the result." "Reading the
project at 15bb15d." "main has moved. This form still uses 8e35b31, the commit you were reading.", with "Use the new
commit" and "Keep this one". "PyForge Pipeline Workbench could not read this project at 15bb15d. Its own code stopped
with an error while it was being read:", then the error.

- The form opens at the newest commit the service has already read, so it opens at once. "Check main for new commits" is an
  act of the person. WHEN a new commit is read, the console shall carry the changed values over and name any that no
  longer fits.
- The form sends the commit id it shows, never the branch name. What a person saw is what runs.
- The strip fills in as the form changes, inputs included, so nothing in the run is a surprise.
- A parameter that the project names as sensitive stands in the form by name, with no field: "Sensitive. An owner sets
  it in the project's secrets" (`E03`, line 10). The strip and the receipt show its name too, and never a value
  (pyforge-pipeline-workbench:AD-14).
- States: [ready](mockups/run-form.html#state=ready), [no parameters](mockups/run-form.html#state=empty),
  [reading a commit](mockups/run-form.html#state=reading), [a value breaks the rule](mockups/run-form.html#state=bad),
  [no package lock](mockups/run-form.html#state=nolock), [the project cannot be read](mockups/run-form.html#state=unreadable),
  [the branch moved](mockups/run-form.html#state=moved), [no answer from the service](mockups/run-form.html#state=lost),
  [no right to run](mockups/run-form.html#state=viewer), [with Dagster on](mockups/run-form.html#state=place).
- A value that breaks a rule makes no run, and neither does a value for a sensitive parameter. A request that the
  service refuses because one of the four is missing, a step before the run failed, or its commit is on no listed
  branch or blocked makes a run in state `refused` with a receipt of its own.

### Watch the graph and the log

**For:** E01, E02. **Sketch:** [watch.html](mockups/watch.html); "Play the run" plays it. **Order:** state and progress;
notice; the strip; graph beside log.

- Choosing a node moves the log to where that node began. It does not filter, because two nodes may write at once.
- When the log lives elsewhere, the node list takes its place.
- States: [running](mockups/watch.html#state=running), [queued](mockups/watch.html#state=queued),
  [preparing](mockups/watch.html#state=preparing), [ten thousand lines](mockups/watch.html#state=many),
  [lost connection](mockups/watch.html#state=lost), [connection back](mockups/watch.html#state=back),
  [cancelling](mockups/watch.html#state=cancelling), [ended well](mockups/watch.html#state=ended),
  [failed in a node](mockups/watch.html#state=failed), [packages would not install](mockups/watch.html#state=envfail),
  [stopped at a limit](mockups/watch.html#state=stopped), [nodes not reported](mockups/watch.html#state=nonodes),
  [reported from a terminal](mockups/watch.html#state=reported), [on Dagster](mockups/watch.html#state=handed),
  [Dagster does not answer](mockups/watch.html#state=handeddown).

### Read a finished run as a receipt

**For:** E01, E04, E07, E08. **Sketch:** [receipt.html](mockups/receipt.html). **Order:** state; actions; the strip; then
seven questions, the first five as in Reviewer's answers (OKR-6): who asked, who approved, what code, what data, what
changed, can it be repeated, what happened.

- Until `E07` (release Repeat) no run is compared or replayed. Both rows stay. "What changed" reads "Not worked out:
  this version does not compare runs." "Can it be repeated" reads "Not worked out: this version cannot replay a run."
  Neither says Yes or No.
- From `E07` on, "Can it be repeated" is worked out when the page is opened, because the answer can change. It says No, with the
  cause, when an input was pruned, the commit's branch left the project's list, no listed branch at a new repository
  address holds the commit or, from `E05` on, an owner blocked it (`E07`, line 2).
- Results that passed between nodes in memory and were not kept are named, so nobody looks for them.
- It prints as a document, with whole ids.
- States: [ended well](mockups/receipt.html#state=succeeded), [failed](mockups/receipt.html#state=failed),
  [refused](mockups/receipt.html#state=refused), [lost](mockups/receipt.html#state=lost),
  [a replay that differs](mockups/receipt.html#state=replay), [an input was pruned](mockups/receipt.html#state=pruned),
  [reported](mockups/receipt.html#state=reported), [ran on Dagster](mockups/receipt.html#state=handed),
  [every part off](mockups/receipt.html#state=partsoff), [no access](mockups/receipt.html#state=noaccess).

### Lay two runs side by side

**For:** E07. **Sketch:** [compare.html](mockups/compare.html). **Order:** one sentence that counts; before the run;
outputs. The older run, or the original, stands at the left.

- Only what differs is open. "Show the 9 facts that are the same" opens the rest.
- The page never says that one change caused another.
- A replay that differs gets the sentence "A replay repeats the ingredients, not the result", and the usual reasons.
- States: [two that differ](mockups/compare.html#state=differ), [a replay that matches](mockups/compare.html#state=equal),
  [a replay that differs](mockups/compare.html#state=replaydiff), [not comparable](mockups/compare.html#state=notcomp),
  [still counting](mockups/compare.html#state=loading), [pick the other run](mockups/compare.html#state=empty),
  [no access to one](mockups/compare.html#state=half).

### Find the run behind a version

**For:** E04, E19. **Sketch:** [dataset.html](mockups/dataset.html). **Order:** "Which version was in use on a given
day?"; the answer, with the run that wrote it; the versions.

- A reviewer has a figure and a date, seldom a version id. The day question answers with what "latest" meant then: the
  newest version from an import or from a run here that succeeded, replays left out (`E04`, line 19).
- "Written by run churn 287" is the first and largest line on a version.
- A dataset with no version says "No version yet" and names the pipelines that read it. Its page offers an owner
  "Import a file", so that an input that no run writes gets its first version.
- IF an owner imported a version while a run was adding to the one before it, THEN the newest version does not hold the
  import. The dataset page opens with a notice: "v32 does not hold what Ana imported as v31. Run churn 431 built it on
  v30. To keep both, take v32, put the change into it and import the result" (pyforge-pipeline-workbench:AD-64).
- Under the versions an owner has two buttons, each with a page of its own. "Import a file" makes a version by that
  person (`E19`, line 1). "Prune versions" asks for a count, an age or one version, shows what will go, and says that
  the record of each stays (`E19`, line 12). Each names what stands in its way and the next act (INV-30): a version
  that a waiting or live run has fixed is not pruned until that run has ended (`E19`, line 8); an import needs a
  sign-in confirmed in the last 10 minutes, and asks for it (pyforge-pipeline-workbench:AD-64); with less than 10 GB free on the
  service's disk an import is refused until an administrator has freed space (`E01`, line 15).
- Beside "Import a file" stands: "Do not put personal data in. This version cannot yet remove it from a run's record."
  The command that imports a file says the same before it takes one (ruling 112; the words are proposed).
- States: [found by day](mockups/dataset.html#state=day), [all versions](mockups/dataset.html#state=all),
  [held](mockups/dataset.html#state=one), [pruned](mockups/dataset.html#state=pruned),
  [unpinned](mockups/dataset.html#state=unpinned), [written by a replay](mockups/dataset.html#state=replayed),
  [nothing written yet](mockups/dataset.html#state=empty), [nothing found](mockups/dataset.html#state=nothing).

## How It Is Built

| Layer | What it holds | With scripts off |
|---|---|---|
| Plain pages | Everything: every form, table, receipt, comparison and setting is a page or a form post | All of it works |
| Updated in place by htmx | Field checks, filters, reading a commit, counting rows, state, nodes and log lines | Pages load whole. A live page shows the state at that moment and a "Refresh" link; it does not reload itself |
| Small scripts, no framework, no build step | Graph: arrow keys, zoom. Log: follow, hold 2,000 lines. Copy | The graph is drawn and each node is a link into the list. The log is pages of 500 lines |

**The graph needs no script component.** The service lays it out once for each commit and pipeline, when it reads the
commit, and keeps the drawing. A run's page adds states to it. Node names come from the project, so they are written as
text, never as markup. Graphviz is in the estate's catalog; the sketches were laid out with it.

**What the other way would cost.** Kedro-Viz publishes a React component that accepts run states. Its npm notes ask for
React 18 and offer no server rendering, so the page would hold nothing until its script ran. The installed Kedro-Viz
12.5.0 application was measured on 2026-12-23: its main script is 7.2 MB, 2.4 MB compressed, against 17 KB for the htmx
2.0.9 that the estate's host serves. The component alone may be smaller; nobody has measured it. Whether it meets
level AA is not known either.

**Budget.** At most 40 KB of compressed script on any page, htmx included. [ASSUMPTION: 40]

**Large graphs.** Above 60 nodes the graph opens with its Kedro namespaces folded, each with a count of nodes done. Above
300 the list opens first. [ASSUMPTION: 60 and 300]

## Key Flows

Four are the PRD's [journeys](../prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md#journeys), by name. Two follow the
Dream's later rulings. Names beyond the PRD's four people are invented.

### Flow 1: Ana runs a pipeline and gets the same result again

1. Ana signs in. Projects lists the four she may see (`E05`).
2. She opens churn, then scoring, and changes `threshold` to 0.45. A bar marks the field, and the strip shows 0.42 struck
   out (`E03`).
3. She presses "Run scoring". The strip's upper rule turns solid: "Fixed at 09:41:07" (`E01`).
4. Nodes turn to Done beside the log. She chooses `build_features`; the log moves to where it began (`E02`).
5. The run ends. A notice says that 4 versions were written. She opens the receipt (`E04`).
6. In spring she opens run 418 from a colleague's link and presses "Replay run".
7. **Climax:** "The replay matches: all 4 outputs are equal" (`E07`). She sends that address as her answer.

**When it goes wrong:** one output differs. The comparison names it, says that one input was only pointed at, and says
that a replay repeats the ingredients, not the result.

### Flow 2: Jonas installs the service on a machine with no internet

1. Jonas runs one command. It prints a set-up link and a code that works once (`E22`).
2. He makes the recovery account and runs the sample, which needs no internet (`E22`, `E01`, `E06`).
3. **Climax:** eleven minutes after the command he watches the sample's nodes turn to Done on his own machine.
4. He connects the identity provider, maps a group to runner, and signs in as himself (`E05`).
5. He lowers churn's memory to 2 GB and starts a run. It ends as "Stopped. It passed its memory limit of 2 GB" (`E01`).

**When it goes wrong:** no container runtime. The installer names it and changes nothing.

### Flow 3: Ruth reconstructs a run she never saw

1. Ruth has a figure from a report dated 30 June. She opens `scores` and asks which version was in use that day.
2. **Climax:** "On 30 June 2027 the latest version was v14. Run churn 287 wrote it" (`E19`).
3. The receipt answers in her order: who asked, who approved, what code, what data. One input is unpinned (`E01`).
4. She compares it with the run before. One parameter changed (`E07`).
5. She exports the bundle and checks its digests on her own computer (`E08`). From `E09` it also names the approver.

**When it goes wrong:** v14 was pruned. The page says when and by which rule; the receipt still opens; replay says no and
names the input.

### Flow 4: Ana's agent asks, and a person decides

1. The agent lists pipelines and asks for a run for Ana with `threshold` at 0.50 (`E10`).
2. Jonas sees "Waiting for you (1)". The page says who asks, for whom, and shows the four (`E09`).
3. Two cells say what differs from run 418. The other two say "The same as 418".
4. **Climax:** he approves this exact run, after confirming who he is. An hour later the agent reads "Succeeded".
5. Ana finds the run in the list everyone uses: "Ana's agent, for Ana", approved by Jonas.

**When it goes wrong:** the value changes to 0.55 after the approval. The page says that the approval no longer counts,
and the run waits.

### Flow 5: Jonas plugs in Dagster and follows a chart back

1. Jonas opens Administration, Parts, reads what Dagster changes, gives its address and checks the connection.
2. As owner of churn he picks Dagster. The timer's row now says "kept by Dagster".
3. The night's run appears in Runs with "On Dagster" and "Succeeded, as Dagster reports".
4. In the morning a colleague asks about a bar on the Churn overview. He follows its source line: `scores` v31.
5. **Climax:** two links from a chart, he reads the commit and the one parameter that changed.

**When it goes wrong:** Dagster stops answering during a run. The page says "Running, as of 09:42:17" and that nobody knows
the rest.

### Flow 6: Ana makes the board pack and leaves nothing behind

1. Ana opens `board_pack`, tagged "Keeps no data", sets the month and asks for a dashboard.
2. The run ends and its page says "Open until 11:45 at the latest. It closes sooner after 15 minutes without use".
3. She shows the dashboard in a meeting, takes the workbook, and presses "Keep it open" when the page warns her.
4. **Climax:** she ends the session. The page says "No rows were kept", and the receipt is there with two fingerprints.

**When it goes wrong:** she closes her laptop. The session ends after 15 minutes without use; the receipt says so.

## Testing with Outside People

For Unaided run (OKR-3): ten Kedro users who have not seen the console, before each release that changes it. The first
rounds use people of the operator's own estate, because they are the first customer; their results do not count for
OKR-3. Each works alone, thinks aloud and gets no help. At least two use a keyboard only and at least one a screen reader.

| Task | It passes when | It fails when |
|---|---|---|
| Change a parameter, run, find the result | Done in 5 minutes, less the run's own time | They ask where to start, or change a file |
| Say what a run is doing, in three states: preparing, stopped, lost connection | All three told right | They say that a stopped run failed because of the code, or that a lost connection stopped the run |
| Given a figure and a date, name the run behind it | In 3 minutes, without the person who made it | They open runs one by one |
| Say what changed between two runs | They name the parameter and the outputs | They name a cause the page did not give |
| Explain a replay that differs | "The ingredients were the same, the result was not" | "The product is broken", or "someone changed the data" as a fact |
| Fix a refused run | They make the lock with the command shown | They look for a way to skip it |
| Tell a run made here from a reported one | They say what was not checked | They would sign for the reported one |
| Held until the Parts page has shipped: turn a part on, and say what it changed (administrators) | They find Parts, and name one thing that is different now | They expect old runs to change |

A task counts once its epic has shipped, and the eighth once the Parts page has (OKR-13; ruling 28). Until then a round
asks seven at most.

**Read the numbers with care.** The PRD's bands of 60, 80 and 90 per cent are 6, 8 and 9 people of ten. Eight of ten is a 95
per cent interval of 49 to 94 per cent, so one round finds problems; it does not prove a share. A task that three people
fail for the same reason goes back to design, whatever the share.

## What a Requirement Should Hold the Build To

These lines were proposals for the Product Manager, without ids. The PRD has taken most of them over, and
[its bar for the interface](../prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md#the-bar-for-the-interface)
holds where the two differ. Each can fail.

- The console shall let 8 of 10 new Kedro users finish the first task above unaided, and 8 of 10 the third.
- The console shall show every state as a mark and a word, and every state it did not see itself with its source or its
  time.
- WHEN the service refuses or ends something, the console shall name the reason and one next act on the same page.
- The console shall give every run, comparison, filtered list and log line an address that opens the same view for
  anyone with the right to see it.
- The console shall stay usable with scripts turned off, except for live updates.
- The console shall carry at most 40 KB of compressed script on a page.
- The console shall take every colour, size and font from the tokens in DESIGN.md. A build check shall reject any other.
- Each release shall pass a visual comparison of the five moments, in both themes, at 1440, 820 and 375px.
- With every optional part off, no page shall show a gap, a greyed control or a mention of the part.
