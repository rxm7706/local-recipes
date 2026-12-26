---
sources:
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/retirement.py
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
  - scripts/deck_facts.py
verified: 2026-12-26
---

# Driving a PyForge station backlog forward

Use this workflow to move a PyForge Guild station's BMAD backlog forward: checking what's ready, dispatching the right stories through the right mechanism, and landing the result without trusting a green check you haven't looked behind.

## When to use this

- You're asking "what's next" for a station (herald, doctor, marshal, mason, scribe, steward, warden, atlas) and want to know what's actually ready to dispatch.
- You're about to hand a story or a batch of stories to a background agent.
- A background agent just reported success and you need to decide whether to believe it.
- A PR you're merging touches the same planning files (a story's plan, an initiative's `deferred-work-ledger.md` or `.memlog.md`) as other open PRs.

:::note[Prerequisites]
`BMAD_ACTIVE_PROJECT=pyforge-<station>` set for the station you drive, and familiarity with this repo's Dream → Spec → Story chain (see `AGENTS.md` § *Dream-first workflow*). This guide assumes stories already exist in the station's ticket tree (`_bmad-output/program-pyforge/tickets/initiative-pyforge-<station>/`); it doesn't cover minting them.
:::

A repository that does not have this operating model yet gets it first: see [How to adopt the operating model in another repository with `marshal seed`](adopt-the-operating-model-with-marshal-seed.md), with [Marshal seed findings and their remedies](../reference/marshal-seed-findings.md) and [Marshal seed managed regions](../reference/marshal-seed-managed-regions.md).

## How do I check status without spending anything?

Run `pixi run -e pyforge-guild fleet-picture`. It's read-only and never gates anything, so there's no cost to checking before you decide whether a task is even worth dispatching. Cross-reference against the station's own initiative in the ticket tree for exact story keys and current status. A story's status is the `status` of its plan, or of its result file (`story-<slug>-result.md`) where it has no plan (`draft`, `ready-for-dev`, `in-progress`, `in-review`, `built`, `done`, `blocked` or `dropped`); with neither, it is its story file's `status`, else `backlog`, or `planned` when it has no story file. `built` is not `done`: a build ends at `built` and marshal marks `done` (`AGENTS.md` § *Behavioural guidelines* item 6).

Don't assume a story marked `backlog` still needs full work, and don't assume one marked `done` is trustworthy without checking what actually landed. Both directions bite: content can be further along than its status admits (local work merged but never pushed to an external system), or a "done" can be a false self-report from an abandoned session that never produced a merged PR.

## How do I choose a dispatch mechanism?

Three options, picked by story size and blast radius. The measured way to launch one story is `marshal factory dispatch`, and several are launched with `marshal factory drain`: each runs one `bmad-agent-dev` session per story. `marshal factory loop <station>` runs the `bmad-loop` engine over a station's stories in its loop home, and is parked: it refuses with `MRS-LOOP-019` until a released `bmad-loop` passes marshal's check. Invoking a skill bare is allowed but leaves no journal entry or benchmark (`AGENTS.md` § *Dream-first workflow* item 3).

| Mechanism | Use when |
|---|---|
| `bmad-agent-dev` | One hand-picked story. Interactive mode for a low-risk change; auto mode (`--set workflow.interactive=false`) when the story writes outside the repo or needs the review pass. |
| `marshal factory drain` | Several stories from the ticket tree, unattended. Each cycle launches one story per station by default, detached, and a campaign supervisor chains the next once a landing marks the last one `done`. `--mode` is required (`drain_to_zero`, `leave_one` or `skip_on_blocked`), `--station <slug>` keeps it to one station, and `--plan` reports what it would launch and launches nothing. |
| `marshal factory loop` | A genuine unattended multi-story run of the `bmad-loop` engine, when you want a whole epic drained without checking in after each story. Parked. |

Defaulting to `bmad-agent-dev` in auto mode for anything that writes outside the repo isn't overcaution. A single-line code fix that also proves itself against a live external service, for instance, still deserves the review pass, because the risk lives in the external write, not the line count.

## How do I dispatch a story safely?

One story per agent, even when several stories in a wave are independent and could theoretically run under one supervisor. A background agent that owns an entire backlog has no reliable way to signal when a nested review subagent is still working, and a stalled top-level agent can get killed by a watchdog while its work is still landing underneath it, which leaves you unsure whether to redispatch or wait.

Give each agent full context in the prompt: what's already done and verified (don't make it re-derive facts you already know), the exact mechanism for anything non-obvious (how to push through a transport the CLI doesn't fully cover, known gotchas from a prior attempt), and what "done" means for that specific story. A fresh agent has no memory of your investigation; a terse prompt produces shallow work.

## How do I verify a background agent's report before trusting it?

A green check proves what it checks, nothing more. `deck-facts --check` validates that the facts marked in a deck match the deck's fact ledger, which is derived from the ticket tree; it says nothing about whether the surrounding prose is real content or a corrupted repeat of one boilerplate sentence. A byte-identical read-back proves the push was faithful, not that what got pushed was correct. Verify every self-reported "0 mismatch" or "verified" claim yourself instead of recording it as fact.

Three checks catch most of what a summary hides:

- Re-read the actual file yourself. Grep for a suspicious repeated pattern, check the byte count against the floor the story specifies, spot-check a paragraph for real prose.
- Check the live external state independently: pull the file back from the third-party system yourself rather than trusting the agent's own read-back claim.
- Diff what actually landed (`gh pr diff`) against what the report claims landed. File scope should match exactly; nothing stray.

This discipline mirrors what you'd apply to your own work before calling it done, and it catches real defects: this pattern found corrupted content that had already been pushed to two live external projects, sitting behind a fully green `deck-facts --check`.

## How do I read a `ledger-regression-check` failure?

The detector compares two points: each initiative's plans at the merge-base of `origin/main` and your branch, and the same plans at your branch's head. It reads each plan's `status` with one `git grep` per point. A result file, `story-<slug>-result.md`, which a build writes in a plan's place, is read and judged as a plan is. It fails when a plan that read `done` at the merge-base does not read `done` at the head, `built` included, since `built` is not `done`; it fails too when an initiative's plans are all deleted while one read `done`. It does not walk the commits in between, so a regression that a later commit on the same branch repairs does not trip it, and a story a sibling PR finished on `main` after you branched is not counted against you.

A failure therefore means the head itself un-finishes a plan. Each failing finding names the plans that left `done`, and its `remedy` restores them as the merge-base held them:

```bash
git checkout <merge-base ref> -- <the plans the finding names>
pixi run -e pyforge-guild ledger-regression-check
```

If you meant to reopen the story, do it as its own commit and mark it through `_bmad/method/scripts/tickets.py`, never by writing a status on the plan by hand. A finding that names no plan, such as a bad re-key map or a bad retirement map, hands out no remedy. A key that only changed its name needs a re-key map, `rekey-<date>.md` beside the initiative's ticket in the same range, not a drop and an add.

A `done` Story leaves the tree in one way only: by a retirement map. When what the Story built is gone and the pull request removes the Story, add `retired-<YYYY-MM-DD>.md` beside the initiative's ticket in the same range and list the Story's key in it, one key a line, as the failing finding names it (a ledger key such as `67-2-five-decks` or `36-2`, or the plan's path where the finding names a path). Blank lines and lines that start with `#` are skipped; anything else on a line fails as `retire-map-malformed`, and a map git cannot read retires nothing and warns as `retire-map-unreadable`. The check then passes and names each retired key and its map in a `done-key-retired` warning. Only a map that is new in the range counts, so a merged map does nothing more. A line that retires nothing fails as `retire-map-dangling`: its key did not read `done` at the merge-base, or is still at the head, or its plan's file is, or the Story lives on under another key, or a re-key map of the same range names the key. A Story that lives on is moved by a re-key map, never retired.

A plan with no key of its own is judged under its path. When its epic's folder takes a new name, git records the plan's file under the new path, and the check reads that record: where the file still reads `done` it reports `ledger-key-moved` and passes, and where it does not, the plan is a regression to the status it reads.

## How do I land several PRs that touch the same planning files?

Each story's status sits in a file of its own, its plan or its result file, so two sibling PRs collide only when they move the same story. They usually collide on the files an initiative's stories share, an initiative's `deferred-work-ledger.md` or `.memlog.md`, on adjacent lines, once the first sibling PR lands. Resolve additively: both sides' changes are almost always real and both belong, so keep both rather than picking one. Watch for `main` having moved further than you expect between checks; another concurrent session (a different agent, a teammate, an automated fold) can land a change to the exact plan you're touching, and the right move is usually to accept it and rebase rather than fight it.

`gh pr merge` can report "not mergeable" for a few seconds right after a sibling PR merges, even when the branch is genuinely conflict-free, because GitHub's mergeable-status computation lags the merge itself. Wait a few seconds and retry before assuming there's a real conflict to resolve.

## What you get

A station backlog driven forward with verified, not assumed, results: stories dispatched through the mechanism their risk profile actually calls for, self-reports checked against live state before anything gets merged, and planning-file conflicts resolved without losing real progress on either side.
