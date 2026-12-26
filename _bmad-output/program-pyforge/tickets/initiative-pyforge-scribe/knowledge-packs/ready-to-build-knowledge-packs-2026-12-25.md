---
title: "pyforge-knowledge-packs: where the plan stands and how building starts"
date: "2026-12-25"
---

# Where the plan stands and how building starts

The bar is on the shared page, [How to plan and build a pyforge product](../../../../../docs/how-to/plan-and-build-a-pyforge-product.md),
in its section *When building may start*. This file holds what a session needs to carry release Keep from here: the
first Story, the acts owed, the open questions, and what waits for a later release.

## Release Keep

Release Keep is nine epics and 34 Stories, listed in scribe's `tickets.toml` in the order 69, 56, 57, 58, 59, 60, 61,
62, 70. Epic 69 holds the trials that could sink the product. Story 70.1 builds the gates, 70.2 is the rehearsal by
hand and 70.3 is the publication. Something new goes to a later release unless the operator says otherwise.

Building starts when the seven lines of the page's level 1 hold. Its line 6 asks the operator to approve every Story
of the release, and the product's Dream records the commit approved. The questions below are answered first: an answer
can change a Story's wording, and one of them can add Stories. The approval the plan already has, ruling 30, names no
commit.

## The first Story

Story 69.1 lays the product's folder. From `marshal factory dispatch --help`, not yet run:

```bash
pixi run -e pyforge-guild marshal factory dispatch pyforge-scribe 69.1 --hold-landing
```

The dispatched session commits and does not push. `--hold-landing` opens a draft pull request, on which the product's
own workflow runs. Story 70.1 is built the same way. The command starts from `origin/main`, so the plan must be merged
first.

## Acts owed during release Keep

| Story | Act | Who |
|---|---|---|
| 61.3 | A person who has not seen the product takes the task | The operator asks |
| 62.3 | One watched session each on Claude Code, Cursor and Antigravity | The operator asks for each |
| 70.2 | The wheel is run by hand on a copy of this repository and the record signed | Open, below |
| 70.3 | The PyPI project and its publisher are registered, the name is searched, the tag is made | The operator |

## Open questions

| Question | Stops | Who answers |
|---|---|---|
| Where does someone report a security problem of the product? The repository tracks no security file and GitHub's private reporting was off on 2026-12-25 | 69.1 | The operator |
| Is `check` held to under 5 seconds on a lock of 5 MB? A runner without PyYAML's C loader is at risk | 70.1 | The operator |
| Who writes the config and packs of the rehearsal, compares the six kinds of source and signs? | 70.2 | The operator |
| Do lines 1 and 3 of `E12`, the harness evidence, move from release Prove into Keep? A yes adds Stories | 70.3, and the scope | The operator |
| Is there a second maintainer, or does the product's first page say that one person carries it? | 70.3 | The operator |
| Are five teams asked whether they want a red pull request, or is release Keep the first of them? | 70.3 | The operator |
| Is the PyPI project registered with its publisher, and the name cleared? | 70.3 | The operator |

No approval names the Dream, the research, the press release or the naming study. Ruling 30 approved the plan's
documents as they then stood.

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
| All later | Design references in Stories name no section | [Ticket reviews](reviews/review-tickets-2026-12-25.md), first review, N4 |

Outside the four releases: where the public source stands after the cutover (the operator, before the cutover); how the
estate's local gate learns of the product's test lanes (steward, blocks no Story); and the ten held entries of the
estate's first plan.

## Exceptions to the shared page

The page's level 1, line 7, asks each to be named.

- Each capability line of the unit states its outcome in one sentence and names the PRD's epic, in place of the
  words "as the PRD states it". The plan's approval covered them.
- Stories 61.3, 62.3, 70.2 and 70.3 are a person's acts. They show no failing test first.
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
- `--hold-landing` for a Story that a workflow run proves, since the dispatched session does not push.
