---
sources:
  - AGENTS.md
  - docs/governance/guild-roster.json
  - .agents/memory/hubs/orchestration.md
  - src/shared/packages/pyforge-steward/tests/meta/test_agent_brief_template.py
verified: 2027-01-01
---

# Agent brief template

Every brief that starts a session or a subagent follows this page (steward Story 168.3, STEWRD-CAP-204; operator
rulings (ek), principle P5, (er) and (ep) of 2026-12-19). It is a checklist for the lead and a source to paste from: under
each clause heading, the quotation is the plain words the brief says, and the citations name the record that holds the rule
and the reason for it. The coordination rules live in the team-memory hub
`orchestration` (`.agents/memory/hubs/orchestration.md`); before briefing, run
`scribe hub orchestration` for the listing derived from the records. The hub file keeps
the title and `Read when:`. The page points at the hub without restating it.

Copy each quotation into the brief, in this order, and fill each field in angle brackets. Three clauses say when they
apply (outward submission, deferral resolution lines, tests); leave one out of a brief it does not apply to, a read-only
review's for one. A brief also names its task, its worktree and branch and the plan or ticket that specifies it; those differ per
brief and are not clauses. `test_agent_brief_template.py` fails when a heading, a word a clause must say, a cited
record or a link here goes missing, and when a link leaves `docs/`.

## Ids you may mint

> You may mint exactly these ids and no other: <the CAP, REQ, Epic and Story numbers and DW rows, each an exact range;
> "none" when none>. If you need an id this brief did not give you, stop and ask the lead.

Before it fills the field, the lead reads the highest id of each kind on the live tree and on
every open branch, local and remote, never on `main` alone (a branch nobody has pushed counts); the first record
below gives the command, and doctor Story 86.1 adds a check that fails an id two branches mint with different text.

Rules: `.agents/memory/feedback/a-brief-pre-assigns-every-id-the-session-it-starts-may-mint.md`
and `.agents/memory/feedback/parallel-mint-agents-brief.md`.

## No further sessions

> Start no session and no subagent that writes to the tree. Only the lead fans work out; if you need parallel help, ask
> the lead.

Rule: `.agents/memory/feedback/a-session-or-subagent-that-another-session-started-starts-no.md`.

## No MCP tools

> Subagent: use the shell and the file tools only, never an `mcp__*` tool. Nobody answers an MCP tool's permission
> prompt, and you would stall on it.

A session's brief states which MCP tools, if any, it may call.

Rule: `.agents/memory/feedback/a-subagent-brief-allows-shell-and-file-tools-only-and-bars-e.md`.

## Your own questions

> Session: put your own blocking questions to the operator, in your own session, and record the answer there in the
> operator's words; the lead does not relay questions or answers. Subagent: you have nobody to ask; stop at the question
> and name it in your hand-back.

Rule: `.agents/memory/feedback/a-session-asks-the-operator-its-own-blocking-questions-in-it.md`.

## What the lead does across sessions

These are the lead's rules, not a brief's. The lead never re-asks the operator a question a session has put
(`.agents/memory/feedback/the-lead-never-puts-to-the-operator-a-question-that-a-sessio.md`), never relays one
session's answer to another as a ruling
(`.agents/memory/feedback/an-answer-one-session-got-from-the-operator-is-never-relayed.md`), and checks the
linked sessions and their branches before it acts on a blocker one reports
(`.agents/memory/feedback/before-acting-on-a-blocker-a-session-reports-check-the-other.md`).

## Scratch folder

> Your scratch folder is <an absolute path on disk, unique to you>. Write temporary files only there: never under /tmp,
> and never in another agent's folder. Your hand-back names the files you wrote in it.

Rule: `.agents/memory/feedback/parallel-audit-agents-need-own-scratch-folders.md`.

## Outside services and other harnesses

> Send nothing about the repository to an outside service, and start no other AI harness or model session, unless the
> operator's explicit ask is quoted here: <the ask, or "none">.

`AGENTS.md` Policy states it; the record holds the reason:
`.agents/memory/feedback/nothing-about-this-repository-goes-to-an-outside-service-and.md`.

## Outward submission

*When it applies: the agent can reach a package or feedstock submission tool.*

> Never run an outward submission tool for real, a red run included: a run meant to fail still submits. Use the tool's
> sanctioned dry form where it has one, and hand the operator the call for the real run.

The session hook's roster rows `outward-package-submission` and `outward-mcp-submission` in
[guild-roster.json](../governance/guild-roster.json) name each tool and its sanctioned dry form. Rule:
`.agents/memory/feedback/never-run-an-outward-submission-tool-for-real-a-run-meant-to.md`.

## Deferral resolution lines

*When it applies: the lane closes a deferral row.*

> A deferral row's resolution line cites path:line, never a commit SHA.

Operator ruling (ep); the steps are in [the burn-down how-to](../how-to/run-a-deferral-burn-down.md).

## Tests

*When it applies: the lane adds a test.*

> A lane that adds a test runs its station's two suites, each in its own environment, and steward's trigger-map test,
> which reads every test file. Your station: <station>. Run these, each read from its exit code:

```
pixi run --frozen -e pyforge-<station> pyforge-<station>-test
pixi run --frozen -e pyforge-<station> pyforge-<station>-live-test
pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q
```

Rule: `.agents/memory/feedback/steward-s-test-station-tests-trigger-map-py-statically-reads.md`.

## Hand-back

> End with a hand-back that holds, in this order: your commits, in order; the red-then-green evidence of each new test
> (the command, its output and its exit code); each gate you ran, with its verdict read from its exit code and never
> through a pipe; each patch you left for the operator, with its path; and each call you judged the lead's or the
> operator's, with the reason.

The lead acts on the final hand-back, not on a stop notice:
`.agents/memory/feedback/a-background-agent-s-stop-notice-is-not-its-final-report-the.md`.
