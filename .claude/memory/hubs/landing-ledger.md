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
- [read-the-checks-then-merge-auto-merge-is-off](../feedback/read-the-checks-then-merge-auto-merge-is-off.md) — Auto-merge is off; main requires only detectors and lint-types: read every check, then merge with the marshal subject
- [run-post-merge-steps-even-if-already-merged](../feedback/run-post-merge-steps-even-if-already-merged.md) — If a PR was merged before monitoring was set, read the merge and its checks, then still run the post-merge steps
- [flip-the-story-to-done-before-asking-to-merge](../feedback/flip-the-story-to-done-before-asking-to-merge.md) — Flip a story to done in the last commit before asking to merge: epics Status, spec, feed, ledger sync, TEA
- [a-stacked-pr-needs-no-rebase](../feedback/a-stacked-pr-needs-no-rebase.md) — Leave a branch stacked on another PR unrebased; after the base merges with --merge it shows only its own commits
- [prove-a-rebased-backup-landed-with-git-cherry](../feedback/prove-a-rebased-backup-landed-with-git-cherry.md) — Prove a rebased backup branch landed with git cherry -v main <branch>, then diff its content against the landed tip
- [pf-a-loop-story-deferred-with-no-commit-may-still-hold-its-work](../feedback/pf-a-loop-story-deferred-with-no-commit-may-still-hold-its-work.md) — A loop story deferred with commit_sha null may still hold its work: check its preserve branch, patch and transcript
- [a-pr-that-edits-removes-or-reorders-a-line-of-claude-memory](../feedback/a-pr-that-edits-removes-or-reorders-a-line-of-claude-memory.md) — Land a PR that edits or removes MEMORY.md or hub lines right after merging main, with no other memory PR open
- [check-open-prs-every-event](../feedback/check-open-prs-every-event.md) — After each background event, re-check every open PR you own and merge a green one at once (ruling D2)
- [merge-own-prs-when-green](../feedback/merge-own-prs-when-green.md) — Ruling D2 — an agent merges its own PR once the independent review passed and CI is green; no merge hand-off
- [open-landing-prs-proactively](../feedback/open-landing-prs-proactively.md) — Open the landing PR for finished, pushed loop-home work at once; do not ask each time (ruling D2)
- [a-cursor-dispatch-needs-cursor-agent-status-logged-in-as](../feedback/a-cursor-dispatch-needs-cursor-agent-status-logged-in-as.md) — On MRS-DISP-027 for cursor, run cursor-agent status; only 'Logged in as <account>' passes marshal's authcheck
- [a-dispatch-landing-can-red-a-suite-its-verification-skips](../feedback/a-dispatch-landing-can-red-a-suite-its-verification-skips.md) — After a dispatch lands, read main's CI: its verification never runs another station's suite
- [check-a-dispatch-branch-s-paths-before-landing](../feedback/check-a-dispatch-branch-s-paths-before-landing.md) — Before landing a dispatch branch, list every path it changes and restore each one outside the story's scope
- [check-main-with-the-detectors-after-each-landing](../feedback/check-main-with-the-detectors-after-each-landing.md) — After each landing, run detectors-ci on a fresh origin/main before pushing the next branch; a landing can red main
- [cursor-session-log-is-not-liveness](../feedback/cursor-session-log-is-not-liveness.md) — Judge a Cursor dispatch session's liveness by its worktree and process, never by a silent session.log
- [dispatch-a-security-sensitive-story-with-hold-landing](../feedback/dispatch-a-security-sensitive-story-with-hold-landing.md) — Dispatch a security-sensitive story with --hold-landing so an independent review gates its merge
- [dispatch-claude-with-the-print-bg-wait-ceiling-off](../feedback/dispatch-claude-with-the-print-bg-wait-ceiling-off.md) — Launch a Claude Code dispatch with CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0; the claude harness profile does not set it
- [dispatch-retry-after-failed-or-env-block](../feedback/dispatch-retry-after-failed-or-env-block.md) — Re-run a failed story with a single-story dispatch, after merging main into its kept worktree and restoring main's spec
- [fast-forward-primary-main-before-dispatch](../feedback/fast-forward-primary-main-before-dispatch.md) — Fast-forward the primary checkout's main after a chain PR merges and before dispatching its stories, or MRS-DISP-005
- [feed-reports-intent-run-reports-fact](../feedback/feed-reports-intent-run-reports-fact.md) — Answer 'is it happening now' from the run's state, never the sprint feed: bmad-loop advances the feed before review
- [gate-011-verify-commands-must-match-spec-strings](../feedback/gate-011-verify-commands-must-match-spec-strings.md) — Keep a station's verify_commands byte-identical to its specs' Verification commands, and never empty the list
- [hand-landing-skips-scoped-stamp](../feedback/hand-landing-skips-scoped-stamp.md) — Hand-merging a dispatch PR skips its spec-surface reconcile: do it by hand, or later landings refuse with MRS-DISP-048
- [ledger-direction-reads-local-main-not-origin-main](../feedback/ledger-direction-reads-local-main-not-origin-main.md) — Check local main against origin/main before acting on a done-but-unmerged WARN; ledger-direction reads local main
- [marshal-drain-preflight-three-blockers](../feedback/marshal-drain-preflight-three-blockers.md) — Run marshal factory drain --plan before launching a drain, and fix each held or refused story on main first
- [marshal-watch-finished-is-not-landed](../feedback/marshal-watch-finished-is-not-landed.md) — Read marshal watch's finished as run ended, not landed; report each story from its completion and landing verdicts
- [merge-check-rollup-in-progress](../feedback/merge-check-rollup-in-progress.md) — Before merging, count unfinished checks by .status; a (.conclusion // .state) summary hides an IN_PROGRESS check
- [never-pair-harness-claude-with-a-cursor-model-tier-map](../feedback/never-pair-harness-claude-with-a-cursor-model-tier-map.md) — Never pass --harness claude on a station whose model_tier_map pins Cursor models: the tier model still applies
- [promote-a-dispatch-twin-before-removing-its-worktree](../feedback/promote-a-dispatch-twin-before-removing-its-worktree.md) — After a dispatch lands, check the tracked spec has its Auto Run Result; if not, copy in the worktree's Tier-3 twin
- [prove-an-already-landed-claim-before-re-keying-a-story](../feedback/prove-an-already-landed-claim-before-re-keying-a-story.md) — Before re-minting a story called poisoned or already landed, check its tracked spec and main for its code
- [resolve-a-deferred-work-ledger-conflict-then-check-statuses](../feedback/resolve-a-deferred-work-ledger-conflict-then-check-statuses.md) — Resolve a deferred-work-ledger.md conflict as a three-way union, then run deferred-work-check for unstatused entries
- [run-marshal-through-pixi-run](../feedback/run-marshal-through-pixi-run.md) — Launch marshal dispatch, drain and seed kit through pixi run -e pyforge-guild, never the env's bare bin/marshal path
- [single-pr-per-effort-parallel-inside](../feedback/single-pr-per-effort-parallel-inside.md) — Plan an effort as one integration branch and one PR; run parallel lanes inside it, never a string of small PRs
- [after-marshal-factory-dispatch-a-verified-run-and-a-story-sp](../feedback/after-marshal-factory-dispatch-a-verified-run-and-a-story-sp.md) — Review a dispatched branch and run its measurement ACs before the land-only re-dispatch
- [a-dispatch-worktree-can-be-left-on-a-detached-head-on-stewar](../feedback/a-dispatch-worktree-can-be-left-on-a-detached-head-on-stewar.md) — Before pushing a fix-forward from a dispatch worktree, attach its branch and merge the origin branch
- [marshal-s-finalize-commit-writes-a-team-memory-record-that-d](../feedback/marshal-s-finalize-commit-writes-a-team-memory-record-that-d.md) — Drop the run-receipt memory record and memlog line a dispatch's finalize writes, before landing
