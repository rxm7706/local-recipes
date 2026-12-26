---
sources:
  - docs/dreams/pyforge-steward.md
  - docs/dreams/knowledge-packs.md
  - docs/dreams/django-kedro.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/research/t3-publishing-channels.md
verified: 2026-12-25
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

Plan all releases before the first is built, and **revisit a release's plan before its first Story is built**, against
what the earlier releases taught (operator, 2026-12-25).

Ask the operator's choices as short multiple-choice questions that stand alone. Record an answer word for word, with
the line of the option chosen; label your own reading as yours.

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
  date, steps and result.
- A waiver has a reason, an owner and an expiry. No open risk of score 9.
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

Learned on the knowledge-packs product's review.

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

From research of 2026-12-25 (`research/t3-publishing-channels.md` in the knowledge-packs folder), not yet exercised by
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
