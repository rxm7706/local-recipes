# Landing and the sprint ledger

Read when: merging a story PR, landing a dispatch, resolving a merge, or moving Tier-3 sprint feeds.

## Entries

- [a-union-merge-of-a-memlog-keeps-both-sides-frontmatter-updat](../feedback/a-union-merge-of-a-memlog-keeps-both-sides-frontmatter-updat.md) — After a union merge of a memlog keep one updated: key, the later stamp
- [merge-a-story-pr-with-the-marshal-subject-gh-pr-merge-merge](../feedback/merge-a-story-pr-with-the-marshal-subject-gh-pr-merge-merge.md) — Merge story PRs with the marshal subject 'Merge <station>/<key> into main'; a UI default leaves epics.md behind
- [when-resolving-a-merge-conflict-as-a-union-keep-theirs-then](../feedback/when-resolving-a-merge-conflict-as-a-union-keep-theirs-then.md) — Resolve union conflicts theirs-then-ours without de-duplication, then parse every resolved TOML/YAML
- [copy-tier-3-feeds-between-worktree-and-primary-by-exact-key](../feedback/copy-tier-3-feeds-between-worktree-and-primary-by-exact-key.md) — A steward workspace worktree has no Tier-3 feed: seed it, sync, diff exact keys, copy back, delete the copy, clean
- [land-one-story-pr-at-a-time](../feedback/land-one-story-pr-at-a-time.md) — Land through one serial lane: merge main, push, wait green, land, wait for the ledger promotion, then the next
- [recover-a-refused-landing-branch](../feedback/recover-a-refused-landing-branch.md) — Recover a refused landing by merging main, unioning memlogs and flags, taking main's baseline, then land-only again
- [hand-build-a-fix-when-mrs-disp-034-deadlocks](../feedback/hand-build-a-fix-when-mrs-disp-034-deadlocks.md) — When MRS-DISP-034 blocks the fix main needs, hand-build that story outside dispatch and finalize it
- [read-the-checks-then-merge-auto-merge-is-off](../feedback/read-the-checks-then-merge-auto-merge-is-off.md) — Auto-merge is off and main has no required checks: read the checks once, then merge with the marshal subject
- [run-post-merge-steps-even-if-already-merged](../feedback/run-post-merge-steps-even-if-already-merged.md) — If a PR was merged before monitoring was set, read the merge and its checks, then still run the post-merge steps
- [flip-the-story-to-done-before-asking-to-merge](../feedback/flip-the-story-to-done-before-asking-to-merge.md) — Flip a story to done in the last commit before asking to merge: epics Status, spec, feed, ledger sync, TEA
- [a-stacked-pr-needs-no-rebase](../feedback/a-stacked-pr-needs-no-rebase.md) — Leave a branch stacked on another PR unrebased; after the base merges with --merge it shows only its own commits
- [prove-a-rebased-backup-landed-with-git-cherry](../feedback/prove-a-rebased-backup-landed-with-git-cherry.md) — Prove a rebased backup branch landed with git cherry -v main <branch>, then diff its content against the landed tip
- [pf-a-loop-story-deferred-with-no-commit-may-still-hold-its-work](../feedback/pf-a-loop-story-deferred-with-no-commit-may-still-hold-its-work.md) — A loop story deferred with commit_sha null may still hold its work: check its preserve branch, patch and transcript
- [a-pr-that-edits-removes-or-reorders-a-line-of-claude-memory](../feedback/a-pr-that-edits-removes-or-reorders-a-line-of-claude-memory.md) — Land a PR that edits or removes MEMORY.md or hub lines right after merging main, with no other memory PR open
- [check-open-prs-every-event](../feedback/check-open-prs-every-event.md) — After each background event, re-check every open PR you own and merge a green one at once (ruling D2)
- [merge-own-prs-when-green](../feedback/merge-own-prs-when-green.md) — Ruling D2 — an agent merges its own PR once the independent review passed and CI is green; no merge hand-off
- [open-landing-prs-proactively](../feedback/open-landing-prs-proactively.md) — Open the landing PR for finished, pushed loop-home work at once; do not ask each time (ruling D2)
