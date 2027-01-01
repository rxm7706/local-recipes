---
sources:
  - docs/dreams/pyforge-steward.md
  - docs/dreams/pyforge-knowledge-packs.md
  - docs/dreams/pyforge-pipeline-workbench.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/research/t3-publishing-channels.md
verified: 2027-01-01
---

# How to plan and build a pyforge product

A **pyforge product** is built in this repository, stands alone, and is installed by other repositories. There are two:
`pyforge-knowledge-packs` and `pyforge-pipeline-workbench`. This page holds what a third one should do the same way:
the order of planning, and the design, test and release rules that both keep.

**What this page does not hold.** Where a product's code sits, its id prefix, its release tag, its public source and
how it reaches the next repository are steward's record of the pattern (`docs/dreams/pyforge-steward.md`, entries of
2026-12-25, and the Constraints of steward's ticket). Read it first. This page copies none of it.

## Plan in this order

Each step ends in one document under the owning station's initiative, in a folder named for the product. A station
persona writes it. A fresh session reviews it before the operator is asked to approve it.

| Step | Document | Ask it to settle |
|---|---|---|
| 1 | Dream (`docs/dreams/<slug>.md`) | The operator's words, rulings word for word, open questions |
| 2 | Research digests | Who else does this, the formats and channels, what each harness or host does today |
| 3 | PRD | Problem, users, measures, invariants with checks, epic map, what never happens |
| 4 | Press release with hard questions | Whether the promise survives a stranger; stop rules |
| 5 | Naming study | A name checked in the package registries |
| 6 | Architecture spine | What two builders could get wrong, and the decision that stops each |
| 7 | Design system | Commands or screens, every message, what each state says |
| 8 | Test design | Risks, levels, coverage by line and invariant, gates |
| 9 | Tickets | Capability lines, epics, Stories; then a fresh review; then the operator approves the wording |

Outline all releases before the first is built, lock the first release, and **revisit a release's plan before its
first Story is built**, against what the earlier releases taught ([the two levels](#when-building-may-start)).

Ask the operator's choices as short multiple-choice questions that stand alone. Record an answer word for word, with
the line of the option chosen; label your own reading as yours.

A trademark search does not hold up building. The operator, 2026-12-25: "Lift the block - dont worry about trademark blocks, we can rename later if needed". As the lead session
reads it, no build Story waits on a name search, and a search may stay a condition of publishing. A ticket or Story
that still carries the wait is changed by the session that owns it.

## When building may start

The operator, 2026-12-25: "Fix all blockers, make the entire product buildable for both Knowledge-Packs and Pipeline-Workbench - constantly communicate up to the pattern and rules of the shared way to plan a PyForge product. Refine product epics, stories and roadmaps after every release." And then: "while the whole product needs to be planned, its more important to get to buildable first, and lock down the first release". Asked how
deep later releases must be planned before the first release starts building, of three offered the operator chose
"Outline only", whose line read "Later epics and shaping decisions now; their Stories at each revisit".

So a plan has two levels. The wording of lines 1 to 7 is the lead session's reading of those words, which the operator
approved on 2026-12-25 ("Approve and merge"). Lines 4 and 7 have since been tightened, lines 8 and 9 and the list
below added and the test rules edited. Asked on 2026-12-26 for their word on that wording, the operator answered
"merge pr 54". A rule added after that says when.

### Level 1: the first release is ready to build

Building starts when every line holds, and the first release is then locked.

| # | It holds when | Check |
|---|---|---|
| 1 | The release's scope is frozen: its epics and Stories are listed, and something new goes to a later release unless the operator says otherwise | Each of its epics names the release; the approval of line 6 names the commit, and a Story added after it cites the operator's word |
| 2 | The PRD, spine, design system, test design and Stories cover the release. The PRD, press release, naming study, spine, design system, test design and Stories each have a review file that names what it read, and every finding has an outcome | The review files exist; each finding has an outcome |
| 3 | At least one Story each covers the release's gates, its rehearsal by hand and its publication | Count them on the board |
| 4 | Every Story names its check and what passes it (a command and its exit value, or a signed record a command checks), says how a test is shown failing, and waits on the Stories it uses | Read each Story |
| 5 | No Story of the release is blocked, no open question of the Dream, PRD or tickets stops one from starting, and every `unknown` names who answers it | List every `unknown` and open question with its answerer; no result file of a release Story reads `status: blocked` or carries a `blocked_reason` |
| 6 | The operator has approved every Story of the release, and approves a Story again when its wording changes | The ruling in the product's Dream names the commit approved, and no Story's wording differs from it |
| 7 | It follows this page's rules and steward's pattern, and each exception is named, in the operator's approval | A review walks each rule |
| 8 | It carries [what every first release carries](#what-every-first-release-carries), or names the exception | A review walks the list |
| 9 | A reader who wrote none of it has compared it with this page and with each other product, and the operator has chosen what to fix | The ruling in the product's Dream names what was compared and what the operator chose to fix |

Building then starts on one yes of the operator's for each release. Asked how the session that builds may start Story
builds, the operator chose "Per release go-ahead", whose line read "One yes per release; it dispatches that release's
Stories itself". A publication, a tag or a repository setting still takes its own yes.

### Level 2: the whole product is planned

This runs beside building.

- Every later release has its epics, and the decisions that shape the first release, so that building it does not lead
  to a rebuild.
- A later release's Stories, its test design and its detail are finished at its revisit, before its first Story. Stories
  already written stay.
- A finding about a later release delays the first one only if the first would have to be rebuilt.

## What every first release carries

On 2026-12-25 a reader who wrote neither plan compared each product's first release with this page and with the other
product. Asked how much to fix before building, the operator chose "Everything listed" for each. What follows comes
from those lists and from lessons the products' sessions sent. **The wording is the lead session's reading of those lists,** merged on the operator's
word ("merge pr 54", 2026-12-26).

### Gates and signed records

- Every gate of a release is some Story's work, and one command runs them all and exits 0.
- What a gate reads is a file in the product's folder: the list of numbered lines with the PRD version it came from, the
  risk register, the waivers, the signed records. The gate's Story names them, and the gate fails when the list and
  that PRD version differ.
- A gate judges the risks of the release it gates. A later release's untested risk does not fail it.
- The list of ways to reach green without judging covers the gate itself: a sandbox that confines nothing, a lane
  nothing starts, an empty lane, a line or a risk left out of the list, a row not run, a job not yet run, a record an
  agent wrote. Each has a test that fails, except a record an agent commits under the operator's name, which is a stated
  limit.
- A signed record is a dated file committed by the operator, and the gate checks the commit's author. The limit is
  stated: an agent session on the operator's machine commits under the operator's name, so this check cannot tell the
  two apart.
- A record speaks for the code that is released: the gate fails unless the record's commit is an ancestor of the release
  with the product's source and lock unchanged, or a dated waiver says why.
- A check that one machine cannot run (several systems, a sandbox) names its jobs, and publication needs them.
- A trial leaves a record the gate reads, not only its builder's result file.
- A Story that writes a record a gate reads comes before the gate's Story, and the rehearsal before the publication.
- A Story that needs a machine or an account a dispatched session lacks says who provides it, how the session reaches
  it and who runs it.

### Stories

- A check is a command with its exit value, or a signed record. A test scenario's id alone names no check.
- A Story built before the command that would check it says how its tests assert the result until then.
- Nothing the release waits on is missing: a Story that another unit owes exists before the release is locked.
- Every trial belongs to a release, and every epic names the release it belongs to.
- The order of Stories is the order in their `tickets.toml`, not their numbers. A Story that a workflow run proves is
  dispatched with `--hold-landing`.
- Every Story file declares its `surface` on one line, and the station's `marshal-policy.toml` lists the same strings
  under `[epic_surfaces]` for its epic. Marshal refuses to dispatch a Story with no `surface` (`MRS-DISP-070`). A
  changed path outside the two lists is reported and does not refuse the landing while the station's scope mode is
  `warn`, the default. A clean `tickets.py next` does not show that a Story can be dispatched. (Added 2026-12-26; approved
  by the operator the same day.)
- A string that matches no tracked file yet is left out of the policy, since marshal's policy test refuses it, and is
  added once the path exists. Until then a landing that changes the path reports it and proceeds. (Added 2026-12-26; approved
  by the operator the same day.)
- A Story that adds or changes a workflow or a job also names, in both places, `docs/governance/ci-surfaces.yaml`,
  `docs/reference/github-workflows.md`, `scripts/pixi_version_registry.py` and steward's memlog. (Added 2026-12-26; approved
  by the operator the same day.)

### What a user meets

- The design gives the words and the exit or status for a usage error, an unexpected error, an interruption, a broken
  pipe and a failed write; a web service also for its server error page, its error body and an interrupted installer.
- Text from outside the product (a repository's files, another process's output) has its control characters escaped,
  NUL and invalid UTF-8 handled and the output encoding set, each with a fixture.
- A Story owes the first steps, the settings, what a green result does not mean, what the product does not protect
  against, and the release notes, before the first publication.

### Publication

- The release workflow runs once without publishing before the first real tag, and an attestation is checked where one
  is made.
- Only the publishing job can publish: actions pinned by commit and a tag ruleset that covers the product's tags
  (`pyforge-knowledge-packs` also names a required reviewer). The repository settings for these are the operator's act.
- There is a way to withdraw a bad release and to install the next one over it, and a re-run after an interrupted
  install recovers.

### Security and supply chain

- A security report address stands before the first code Story. Both products take GitHub private reports and answer
  within 14 days.
- Dependency floors are set and tested. A Story runs a dependency licence rule, a vulnerability scan and a static scan.
- A web service has a rule against cross-site requests, its test, and a lifetime for a sign-in.

### Landing and testing

- A Story's landing runs the product's own tests, not only the suite of the station that plans it. Whoever merges reads
  that the product's own job ran: a dispatched landing does not check this today, since it waits only for the check runs
  that exist. Checking it there needs a change in marshal, which no Story holds yet.
- The product's tests run in a job of their own when its folder changes, and the repository's actions policy allows
  its workflows (the operator's act).
- The marker that ties a test to a line, an invariant and a priority is fixed before the first code.
- A risk of score 6 or more names the test or the Story that closes it; a gate that passes falsely, a bad publication and
  hostile input each have a risk.

### The hand-off

- One file says how to start: the first Story and its command, what the operator owes and by when, the open questions,
  and what waits for a later release.
- Every ruling stands word for word in the product's Dream and is carried into its documents and Stories.

## After each release

Refine the product's epics, Stories and roadmap after every release (the operator's words above). Each later release
is revisited before it is built (`docs/dreams/pyforge-knowledge-packs.md`, ruling 30). The operator, 2026-12-25, of the running
of the products: "a new session that coordinates between the shared way to plan a PyForge product and the two products, products builds and release communicate up to the main session - constantly refining the shared methodology ; ebabling consistency and resuse".

The lead session's reading, not ruled: a lesson that binds more than one product comes to this page, and a lesson on
the pattern goes to steward's Dream. One session writes this page; a product session proposes a change and does not make
it. An operator's ruling applies at once; any other change here applies at a product's next revisit.

## Building side by side

The operator, 2026-12-25: "being able to build both products (and in the future additional products) in parallel - with this same pattern is our goal". And of the two:
"while being able to build and release and progress on  Knowledge-packs and Pipeline-workbench independently". By the pattern the products share no code.
On 2026-12-25 they still waited on each other, and this is not solved. The steward Dream entry of 2026-12-29 records the parallel-work plan for these blockers; until that work lands, the list still holds:

- One full local gate runs at a time on the development machine, so sessions queue.
- Every planning change of both products lands on one `main`, and a gate is run again when `main` has moved.
- Both edit the same files: `docs/reference/roadmap.md` (generated); `scripts/.spec-surface-baseline.json`;
  `scripts/.cap-citation-baseline.json`, which names a file and line in steward's ticket and memlog, so a line added above
  one moves it; and steward's ticket, memlog and Dream. A unit kept in another station's ticket, as `pyforge-knowledge-packs` is
  in scribe's, shares less.
- The estate's shared rules, such as the flag exemption a product's Stories carry, change for both at once.
- Heavy test runs in one worktree may fail another's gate: on 2026-12-25 two lanes of a full gate failed and passed
  alone, and load is the likely cause, not a proven one. Proposed, not ruled: treat such runs as a gate, one at a time.
- The repository's `.gitignore` drops every new `pixi.lock`, so a product's own lock needs an exception.

Proposed, and not ruled: keep a product's lines out of the ticket that holds the shared rules, and point a baseline at a
heading or an id and not at a line number.

## Review rules

- Review before asking for approval, with a session that wrote none of it and changes nothing.
- Ask it to try concrete cases, not to judge the prose: walk inputs through the rules, and count.
- Save the findings beside the document, with what became of each. A second round checks the answers, because a fix
  often opens a new hole.
- Say plainly what no review has read.

## Design rules

- Every refusal says what happened, why, and the next step.
- Claim nothing the product did not check. Say what a green result means and what it does not.
- No meaning by colour alone. Web pages meet WCAG 2.2 AA.
- A number carries its unit.
- Testing with people is a table of tasks, each with what passes and what fails it.

## Test rules

- **Every lane runs from the installed packages**: build, install into a clean environment, run there, and fail when a
  module of the product was loaded from the source folder.
- A test names the line it covers (`E05-L01`) or the invariant (`INV-7`). A gate finds a passing test or a signed record
  for every numbered line in scope and every invariant.
- Each gate is a command that exits 0, or a signed record a command checks: a person's walk or session with its commit,
  date, steps and result, committed by the operator ([gates and signed records](#gates-and-signed-records)).
- A waiver has a reason, an owner and an expiry. A person's walk may be waived for want of hardware, on the operator's
  word (ruled for the workbench's screen-reader walks, its ruling 109). No open risk of score 9 among the risks of the
  release being gated.
- **Every way to reach a green result without judging needs a test that fails.** List the ways and give each a row.
- Every refusal comes before the first write.
- No test sleeps for a fixed time. A new test is shown failing with its change reverted.

## Ticket rules

Learned on the workbench product, each at the price of a failed review or gate.

- A requirement line points at its source "as the PRD states it" and restates nothing.
- A ticket does not predict which test fails first; one fixed sentence says that it fails first.
- A Story that covers a line owes all that governs it. Shared lines are owed together. A count of line markers finds a
  missing line, not a missed condition.
- A product's own requirement ids do not look like `<PREFIX>-REQ-<n>`: the citation check reads that as a capability id.
- After writing a set of tickets, run the detector suite, not only the ticket store's tools.
- A decision's wording on a memlog is final once committed. Review it first.

Learned on the pyforge-knowledge-packs product's review.

- The trial that could sink the product is its own epic, listed first, and every other Story of the first release
  waits on it.
- Order by what each Story uses, not by its epic's number: a module, a config or a command a Story calls is built by a
  Story it waits on.
- The release's gates, the rehearsal by hand and the publication are Stories on the board, for every release.
- The first Story of each later release carries an `unknown`: has this release's plan been revisited?
- A verify names the exact exit and code, and says how the test is shown failing. A verify that a crash passes proves
  nothing.
- A Story that needs a person, an account or a model session is `hitl` and says in `unknown` what it waits for.
- A trial on the host repository is run by hand and written down; no test of a product reads a file outside its folder.
- Where the host repository adopts a product, its wiring takes the names the host's checks find, such as
  `scripts/*_check.py` and `scripts/docs_*.py`, and holds no logic of the product.

## Release rules

From research of 2026-12-25 (`research/t3-publishing-channels.md` in the pyforge-knowledge-packs folder), not yet exercised by
either product.

- One ordinary release workflow file for each product. PyPI's trusted publishing does not accept a reusable workflow.
- Give each new PyPI project its own publisher environment: a pending publisher is unique on owner, repository,
  workflow and environment.
- Start the workflow on exact tag patterns, and fail when the tag and the package version differ.
- Do not mark a product's GitHub release as the repository's latest.
- A conda-forge recipe, on the operator's ask, takes its source from PyPI, so that its version is not read from another
  product's tag (the researcher's inference).
- A pre-commit hook cannot be served from a product's folder: pre-commit reads the manifest at the repository root.

## What two products do not share

No code. Each product imports nothing of the estate and nothing of the other. Sharing is this page. A shared library
would be a third product with its own releases; nobody has asked for one.
