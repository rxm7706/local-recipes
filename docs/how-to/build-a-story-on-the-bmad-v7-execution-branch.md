---
sources:
  - AGENTS.md
  - .pre-commit-config.yaml
  - scripts/pre_push_preflight.sh
  - scripts/promote_sprint_status.py
  - src/platform/config/flag-overlays.json
  - src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_ci.py
verified: 2026-12-31
---

# Build a Story on the BMAD v7 execution branch

How a Story of the move to BMAD v7 is built, reviewed, released, landed in a wave and judged. This is the procedure Epic 164 of `spec-pyforge-steward` names; STEWRD-CAP-199 is its capability. Every Story of the move is built this way. The order around the move's merge into `main`, and the way back from it, is [Cut over to BMAD v7, and the way back](cut-over-to-bmad-v7.md).

## The branch

The move is built on one integration branch, `refs/heads/bmad-v7-execution-2026-12-11`, and reaches `main` as one execution pull request. The branch was cut on 2026-12-11 at `fa1314b136`, the merge of pull request #2539, the planning change that answered the move's open items.

The move's target is bmad-method 7.2.1 (operator ruling (by)), where the plan first named 7.2.0.

Every Story of the move lands on this branch, not on `main`, and it reaches the branch in a wave, as the next section says. `marshal factory dispatch` cuts every Story from `origin/main` and lands it there, so it builds no Story of the move. Epic 139's v7 dispatch (marshal's Story 139.2) does the same, so it builds none either, unless a later ruling adds a dispatch that cuts from the integration branch. Until then every Story is built attended, and unmeasured.

## A wave of Stories

Stories reach the execution branch in waves, by operator ruling (bz). A wave is one branch, cut from `origin/bmad-v7-execution-2026-12-11`, that holds several Stories. A Story of the wave is built alone or in a group, as the next paragraph says, and a separate session reviews it under operator ruling (bx); the next section gives the steps. A Story whose **Deps** are not met does not start, so a wave builds its Stories in the order their **Deps** give.

A group is one station's related Stories of a wave (operator ruling (ce)). A group shares one worktree, cut from the wave's branch, one build session and one separate review session: its Stories are built in sequence, in the order their **Deps** give, in that worktree by that build session, and that review session reviews them. The session that builds a group never reviews it. Each Story of a group keeps its own plan (`story-<slug>-plan.md` or `story-<slug>-result.md`), its own commits, its own evidence and its own `done`. A Story may still be built alone, in its own worktree, by one session.

The wave's one pull request into the execution branch carries the releases, the builds and `done` for each Story whose review passed. No Story of the wave opens a pull request of its own. A Story whose review has not passed leaves the wave and joins a later one. A Story of a group whose review has not passed leaves the wave, and the group's other Stories join it.

## Build one Story

1. **The operator releases the Story.** Every Story of the move is minted `blocked`, and only the operator releases one; an agent never flips a `blocked` key. On 2026-12-11 the operator released the 77 Stories before the cutover (operator rulings (ca) and (cb)). Herald's Story 74.6 and the 20 Stories that follow the cutover stayed `blocked` until the operator released all 21 to `draft` on 2026-12-18, after the merge (operator ruling (da)). The question under (cb) counted 75; ruling (av) holds Story 74.6 for its own run after the merge, so 74 moved beyond wave 1's three. On the operator's release the lead session moves the key on the branch, as below, and the Story can start once its **Deps** are met.
2. **Cut its worktree.** A Story built alone is built in its own worktree, cut from the wave's branch, never from `main`, by one session; a group is built in one worktree, cut from the wave's branch, by one build session. The wave's branch is itself cut from `origin/bmad-v7-execution-2026-12-11`:

   ```bash
   git fetch origin <wave-branch>
   pixi run -e pyforge-guild pyforge steward workspace start <story-slug> --from origin/<wave-branch>
   ```

   Set `BMAD_ACTIVE_PROJECT=pyforge-<station>` in that worktree. A Story's branch never merges `main`: `main` reaches the execution branch only through the lead's merge.

   Since Story 164.9 every skill is a real folder under `.agents/skills/`, and `.claude/skills/` and `.devin/skills/` hold only links to it. Run the Skills CLI only in a worktree whose tree is committed, so that what it writes shows as a diff against that commit. A checkout without symbolic links is out of scope.
3. **Tests shown red, then the change.** Track the Story in `story-<slug>-plan.md` or `story-<slug>-result.md` beside its ticket, as `AGENTS.md` names.
4. **Review it in a separate review session.** The session that built the Story never reviews it. A failed review sends the Story back to its build session. Each Story built alone gets one full review and one re-review of the fixes, and a group's review is one full review and one re-review of the fixes, under operator ruling (bx). After the re-review, only a finding that shows a wrong verdict in real use sends the Story back; every other finding becomes a deferred-work row on the branch. The reviewer runs on Sonnet unless the Story is design-heavy (operator ruling (bx)).
5. **Join the wave.** A Story whose review passed joins the wave's branch and opens no pull request of its own. The wave's one pull request carries it, with the execution branch as its base and the `maintenance` label. The section on who merges a wave says who merges that pull request.

## Who writes `done`

The lead session, the one that holds the integration worktree, writes `done` for a Story in the wave's pull request, before the wave's pull request merges. It does so only after that Story's separate review passes.

Since Story 164.3 converted the planning store, a Story's status is the frontmatter `status` of its plan, `story-<slug>-plan.md`, or of its result file, `story-<slug>-result.md`, where it has no plan, which upstream v7's `tickets.py mark` writes: the lead runs `tickets.py mark <ref> done`, and never writes `done` by hand (`AGENTS.md` § Policy). A build ends at `built` and marshal marks `done` (`AGENTS.md` § Behavioural guidelines item 6); a Story of the move is built attended, so the lead's `done` is the mark that follows its passed review.

A `blocked` plan is released the same way: the lead session runs `tickets.py mark <ref> ready-for-dev` only on the operator's release, quoted in the plan's notes, never on its own reading.

Before that conversion the lead wrote the key through the integration worktree's own isolated Tier-3 feed and `sprint-ledger-sync`, into a tracked `sprint-status-ledger.yaml`. The conversion moved those ledgers under each initiative's `archive-v6/`, and the sync no longer moves a Story's status.

<!-- governance-currency:ignore-start (bmad-agent-po is a BMAD v7 skill, which Story 164.1 installs on this branch) -->
A container ticket's requirement and invariant lines change only through `bmad-agent-po`, which writes the decision to the ticket's `.memlog.md` first.
<!-- governance-currency:ignore-end -->

## Who merges a wave

The lead session merges a wave's pull request into the execution branch with `gh pr merge --merge`, once every Story's separate review passed, its station suites are green and CI has completed (operator ruling (cc)). The lead session reports each wave to the operator.

Ruling (cc) is a standing word for the execution branch alone: no pull request into `main` merges on it, and the one execution pull request into `main` stays the operator's.

Ruling (cd) is a wider standing word, and the lead session decides under it. Under operator ruling (cd) the lead session renders a `SPEC.md` of the move from its memlog and lists each render's diff in the wave's report. It decides each assumption the plan left to the operator, taking upstream v7.2's default first where there is one, and records the decision as the lead session's, made under (cd), never as the operator's words. It decides the wave's contents and order, decides deferrals, and merges a team-memory capture into `main` when its checks are green.

Ruling (cd) does not reach the execution pull request into `main`, a tag, a repository setting, a feedstock, staged-recipes or upstream pull request, an upload to a channel, a command the session hook denies, a secret, or the team-memory archives of scribe's Story 44.9. The operator sees each of these first.

## One bar

The move has one bar. Mid-branch, a Story is done when its own station suites pass, and it names which other lanes may still be red and why. A full-scope `pr-preflight` and `detectors-ci` at exit 0 on the branch's head are required of Story 165.9 alone, and are the bar for the one pull request to `main`:

```bash
PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight
pixi run -e pyforge-guild detectors-ci
```

## Pushing while the full preflight is red

Until the move merged into `main` on 2026-12-18 (`abee5b826d`, pull request #2560), the pre-push hook in `.pre-commit-config.yaml` ran `pr-preflight` at the scope it chose for the branch pushed (`scripts/pre_push_preflight.sh`, Story 165.11). A push of the execution branch ran the `touched` scope, the lanes that the branch's diff from `origin/main` touched, plus the fast-core detectors. A push of any other branch, a Story's or a wave's among them, or of the execution branch together with another branch, ran the `full` scope, the local gate `AGENTS.md` names before any push. Since Story 71.15, a push of one branch bound for the execution branch (its `branch.<name>.pyforge-base` git setting, or its open pull request's base) read that full scope's diff against `origin/bmad-v7-execution-2026-12-11` instead of `origin/main`, so it ran the lanes CI runs for a pull request into the execution branch, and its receipt was `pyforge/preflight-full:bmad-v7-execution-2026-12-11`, which never satisfied a pull request into `main`. A scope the pusher set in `PYFORGE_PREFLIGHT_SCOPE` was kept, and one below the scope the push would have run was journaled in `.steward/preflight-skips.log` like a skip. On the execution branch the diff from `origin/main` held every Story of the move landed so far, so its push also ran the lanes earlier Stories touched, the lanes they may have left red. While the move was under way either run could be red by design: a Story that was done by its own suites could leave another lane red, and the full scope was green again only at Story 165.9. A push that met such a red used the hook's one opt-out, which is journaled in `.steward/preflight-skips.log`, never silent: `PYFORGE_PREFLIGHT_SKIP=1` with a `PYFORGE_PREFLIGHT_SKIP_REASON` that named the Story and the lanes it left red, the lanes the Story names under the one bar.

Since the merge the hook has no case for the execution branch (`DW-steward-165-9-2`). Since steward Story 241.4 the hook honors `PYFORGE_PREFLIGHT=off|touched|full`, `touched` by default, and the hook neither sets nor drops `PYFORGE_PREFLIGHT_BASE`. `PYFORGE_PREFLIGHT=off` is the journaled opt-out, and `PYFORGE_PREFLIGHT_SKIP=1` stays as its alias. [How to run and read the pre-push preflight](run-and-read-pr-preflight.md) states what the hook does now.

## The rulings behind this page

The operator's rulings, by their picked labels, and (by) by the operator's own words. Rulings (o), (q), (r), (br), (bs), (bt) and (bv) ruled the planning freeze on `main` and the check that judged it; both ended when the move merged into `main` on 2026-12-18, and the rulings stay here as the record:

- 2026-12-06 (m): 'Attended on the branch (Recommended)'. The Stories are built attended on the branch and reviewed by a separate session; a Story built alone has its own worktree and one session, and a group of one station's related Stories has one worktree and one build session.
- 2026-12-06 (n): 'Through bmad-agent-po (Recommended)'. A container ticket's requirement and invariant lines change through that skill.
- 2026-12-06 (o): 'Freeze planning on main (Recommended)'. Planning is frozen on `main` while the branch is open.
- 2026-12-06 (p): 'One bar (Recommended)'. The move has one bar.
- 2026-12-07 (q): 'Confirm (m), (o), (p) text (Recommended)'. The text of (m), (o) and (p) above is confirmed.
- 2026-12-07 (r): 'Notice PR at branch open (Recommended)'. `main` learns of the freeze from a notice.
- 2026-12-07 (s): 'One PR on main first (Recommended)' and (t): 'Ride the same PR (Recommended)'. The open items were answered in one planning pull request on `main` before the branch opened, and the notice rode it.
- 2026-12-07 (bf): 'Confirm all seven (Recommended)'. Among them, the branch's name.
- 2026-12-11 (br): 'Allow existing-key moves (Recommended)'. A Story's landing on `main` moves its ledger keys; a new or removed key, or a move into or out of `blocked`, stays frozen.
- 2026-12-11 (bs): 'Allowlist entry (Recommended)'. A code fix on `main` that adds a file no Spec's surface covers lists it in the allowlist.
- 2026-12-11 (bt): 'Merge on your word (Recommended)'. A frozen change the operator keeps is merged over the exit 1 on the operator's word.
- 2026-12-11 (bu): 'Correct both (Recommended)'. A push from a developer machine runs the touched scope. That was the hook's behaviour under the ruling, before Story 165.11 made the hook choose the scope by the branch pushed (*Pushing while the full preflight is red*, above).
- 2026-12-11 (bv): 'Name changed heading lines (Recommended)'. The check names every changed line that touches an Epic or Story heading, and every changed fence line in a file that holds one; no reader of headings is modelled.
- 2026-12-11 (bx): 'Review + one re-review (Recommended)'. Each Story of the move gets one full review and one re-review; later findings become deferred-work rows unless they show a wrong verdict in real use.
- 2026-12-11 (by): "bmad-method 7.2.1 is available now - we should just upgrade to that". The move's target is bmad-method 7.2.1.
- 2026-12-11 (bz): 'Wave PRs (Recommended)'. Stories reach the execution branch in waves, one pull request for each wave.
- 2026-12-11 (ca): 'Release all three (Recommended)' and (cb): 'Release all 75 (Recommended)'. The Stories before the cutover are released: wave 1's three, then the others.
- 2026-12-11 (cc): 'Claude merges waves (Recommended)'. The lead session merges a wave's pull request into the execution branch.
- 2026-12-11 (cd): 'Pre-approve, keep final gate (Recommended)'. The lead session decides under a standing word, and the execution pull request into `main` stays the operator's.
- 2026-12-12 (ce): 'Group by station (Recommended)'. Related Stories of one station may share a build session and a review session: a group has one worktree, one build session and one separate review session, and each Story of it keeps its own `done`.

Everything else on this page is this plan's reading of those rulings, recorded in STEWRD-CAP-199 and Epic 164's constraints.
