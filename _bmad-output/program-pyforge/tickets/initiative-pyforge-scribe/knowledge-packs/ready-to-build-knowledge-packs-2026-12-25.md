---
title: "pyforge-knowledge-packs: where the plan stands and how building starts"
date: "2026-12-25"
---

# Where the plan stands and how building starts

The bar is on the shared page, [How to plan and build a pyforge product](../../../../../docs/how-to/plan-and-build-a-pyforge-product.md),
in its section *When building may start*. This file holds what a session needs to carry release Keep from here: the
first Story, the acts owed, the open questions, and what waits for a later release.

## Release Keep

Release Keep is nine epics and 35 Stories, listed in scribe's `tickets.toml` in the order 69, 56, 57, 58, 59, 60, 61,
62, 70. Epic 69 holds the trials that could sink the product. Story 70.1 builds the gates, 70.2 is the rehearsal by
hand, 70.4 writes the folder's README and 70.3 is the publication. Something new goes to a later release unless the
operator says otherwise.

The operator approved all 35 Stories at commit `66d30d4f` (ruling 46 in the product's Dream). They read
`refined: true`. Nothing of release Keep is dispatched yet: the building session first takes the one yes of ruling 44.
Releases Show, Prove and Share are not approved: each is revisited first. Before a session dispatches, it reads every
line of the page's level 1 again. A Story whose wording has moved since its approval needs a new one.

## The first Story

Story 69.1 lays the product's folder. Its one act is done: the operator turned on GitHub private vulnerability
reporting on 2026-12-25 (ruling 36). The Story's `unknown` is cleared and it is no longer `hitl`. The command, from
`marshal factory dispatch --help`, not yet run:

```bash
pixi run -e pyforge-guild marshal factory dispatch pyforge-scribe 69.1 --hold-landing
```

The dispatched session commits and does not push. `--hold-landing` opens a draft pull request, on which the product's
own workflow runs. Stories 56.4 and 70.1 are built the same way. Whoever merges a Story's pull request reads with
`gh pr checks` that the product's own jobs ran, since a dispatched landing waits only for the check runs that exist. The
command starts from `origin/main`.

The building session takes one yes for each release and then dispatches that release's Stories itself (ruling 44:
"One yes per release; it dispatches that release's Stories itself").

## What a Story needs before it can be dispatched

Marshal refuses a Story whose file declares no `surface` (`MRS-DISP-070`; operator ruling 2026-12-07 (ag)). It then
narrows the epic's entry in scribe's `marshal-policy.toml` to the strings that both lists hold, letter for letter. All
53 Stories of the four releases declare one, and epics 56 to 70 have their entries. A new Story needs a `surface`
line, and a new path goes in both places. This was checked with marshal's own parsers on 2026-12-26, not by a dispatch.

Two of those strings name paths that do not exist yet, `src/domains/pyforge-knowledge-packs/**` and
`.github/workflows/pyforge-knowledge-packs*`. Marshal's test of policy globs
(`test_policy_globs_follow_the_store.py`) lists both in `NOT_YET_MATCHING`. Story 69.1 makes them, and then the two lines
red as stale: whoever dispatched it removes them on its branch before the merge, if the run did not. The test and marshal's memlog are in 69.1's surface: removing the lines needs a `Surface reconcile` line there and a scoped stamp of marshal's Spec.

A Story that adds a workflow or a job also adds its rows to `docs/governance/ci-surfaces.yaml` with each job's pause
condition, regenerates `docs/reference/github-workflows.md`, registers each `setup-pixi` step in
`scripts/pixi_version_registry.py` and adds a reconcile line to steward's memlog. The surfaces hold those paths.

## Acts owed during release Keep

Each act is owed before its Story closes.

| Story | Act | Who |
|---|---|---|
| 70.3 | `.github/actions-policy.toml` allows the product's workflows. It reads `enabled = false` while GitHub reads Actions on (read 2026-12-25), so no run waits on it | The operator |
| 61.3 | A person who has not seen the product takes the task; the record is committed | The operator asks and commits |
| 62.3 | One watched session each on Claude Code, Cursor and Antigravity; each record is committed | The operator asks for each and commits |
| 70.2 | An agent session runs the rehearsal; the six comparisons are read and the record signed and committed (ruling 39) | The operator |
| 70.3 | In GitHub, the environment `pypi-pyforge-knowledge-packs` is made with the operator as required reviewer | The operator |
| 70.3 | In GitHub, a tag ruleset over `refs/tags/pyforge-knowledge-packs-*` refuses moving and deleting | The operator |
| 70.3 | On PyPI, the project's publisher is registered with this repository, `pyforge-knowledge-packs-release.yml` and that environment; the name is searched; the tag is made | The operator |
| 70.3 | Each signed record that the release gate calls stale is made again, or waived in a commit of the operator's | The operator |
| Any release | A bad release is yanked on PyPI | The operator |

## Open questions

No question of the operator's stops the building of release Keep. Story 70.3, the publication, waits on the name
search and the PyPI project, listed above among the acts. Rulings 36 to 46 answered
the rest on 2026-12-25 and 2026-12-26; ruling 42 approved the Dream, the research, the press release and the naming study
as they stood.

The product's Dream holds two questions about the estate's own first plan (its questions 7 and 8). Neither blocks a
Story of release Keep. The second is due before marshal Story 143.1.

## Waits for a later release

Each item is taken up at the revisit of its release, before that release's first Story.

| Release | Item | Where it was found |
|---|---|---|
| Show | Is a third rule for a pin needed, after three months of the estate's use? | PRD, decision table |
| Prove | Story 67.3's `watch` step can pass having read nothing, and does not say what its scratch repository holds | [Planning-set review](reviews/review-planning-2026-12-25.md), 7 |
| Prove | Nothing says what `watch` does with no config | the same, 9 |
| Prove | `prove` on a draft has no exit code and no sentence | the same, 11 |
| Prove | Story 67.1's claim test names no page and no form of a claim | the same, 12 |
| Prove | Story 65.1's "never averaged" names no output | the same, 4 |
| Prove | The design system gives no layout for `page harnesses` | the same, 19 |
| Prove | No research digest covers the release lists that `watch` reads | the same, 20 |
| Prove | Is there a measure for the upstream watch? | PRD, decision table |
| Share | Story 68.4 fails if the first repository's pack is a draft, and names no copy or `init` step | the same, 8 |
| Show | The design system's refusal for `pages` with no `pages-folder` says the next step and not what happened | [Release Keep review](reviews/review-release-keep-2026-12-25.md) |
| Prove | The same for `prove` with no `proofs-file` | the same |
| Show, Prove, Share | The rehearsal records of Stories 64.4, 67.3 and 68.4 name neither `by` nor `result`, so release Keep's gate fails them once they stand | [Release Keep wording review](reviews/review-release-keep-wording-2026-12-25.md) |
| All later | Design references in Stories name no section | [Ticket reviews](reviews/review-tickets-2026-12-25.md), first review, N4 |

Outside the four releases: where the public source stands after the cutover (the operator, before the cutover); how the
estate's local gate learns of the product's test lanes (steward, blocks no Story); and the ten held entries of the
estate's first plan.

## Exceptions to the shared page

The page's level 1, line 7, asks each to be named.

- Each capability line of the unit states its outcome in one sentence and names the PRD's epic, in place of the
  words "as the PRD states it". The plan's approval covered them.
- Stories 61.3, 62.3 and 70.3 are a person's acts, and 70.2 is a rehearsal an agent runs and the operator signs.
  None shows a failing test first.
- Story 70.2 writes the rehearsal record after the gate's Story: only `gate-release`, which runs at publication,
  reads it.
- A trial record is the builder's: the gate checks that it stands and passes, not who wrote it or when.
- A signed record is checked by the author of its commit. An agent session on the maintainer's machine commits under the
  same name, so the check cannot tell the two apart (test design, *Quality gates*).
- The gate holds release Keep's invariants alone: INV-3, INV-11 and the second half of INV-2 cannot hold before a
  later release or before a release exists.

## Where this product waits on others

The shared page lists the waits it knows under *Building side by side*. These are not on it:

- The repository's `.gitignore` drops `pixi.lock`, `lib/`, `build/`, `dist/`, `env/` and `logs/` at any depth, so each
  product's folder needs a `.gitignore` that takes its own files back.
- Each product's glob joins the `surface` of its unit's ticket in the pull request that first tracks a file there, and
  that stamps the shared spec-surface baseline.
- A workflow of the product's own, with a path filter on its folder, starts its test lanes without waiting for the
  estate's gate.
- A dispatched development session never pushes, so a Story that a workflow run proves is built with `--hold-landing`.

## Lessons for the shared page

For the session that writes it. None is on the page on 2026-12-25.

- A gate's inputs, the line list, the risk register, the waivers and the signed records, are files that the product's
  folder holds. The gate's Story names them.
- A gate judges the risks of the release it gates. A later release's risk with no test must not fail it.
- A Story built before the command that would check it says how its tests assert the result until then.
- The order of Stories is the order they are written in `tickets.toml`, not their numbers. A rehearsal is written
  before the publication that waits on it.
- A Story that writes a record a gate reads is ordered before the gate's Story.
- An approval names the commit it approved.
- `--hold-landing` for a Story that a workflow run proves, since the dispatched session does not push.
