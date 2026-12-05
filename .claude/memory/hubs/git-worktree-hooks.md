# Git, worktrees and the session hook

Read when: committing, merging, deleting a branch or running shell in a worktree under the session hook.

## Entries

- [the-session-hook-refuses-git-push-origin-delete-branch-for-a](../feedback/the-session-hook-refuses-git-push-origin-delete-branch-for-a.md) — When the hook refuses deleting a merged branch, hand the operator the one-line delete; never route around it
- [commit-in-a-worktree-with-git-dash-c](../feedback/commit-in-a-worktree-with-git-dash-c.md) — From a primary-cwd session commit with git -C <worktree> commit; push with cd <worktree> && git push origin <branch>
- [never-rm-a-path-built-from-shell-variables](../feedback/never-rm-a-path-built-from-shell-variables.md) — Never rm a path built from unquoted shell variables; write literal absolute paths or "${VAR:?}"
- [pass-outward-push-text-by-file-not-heredoc](../feedback/pass-outward-push-text-by-file-not-heredoc.md) — Write commit or capture text that mentions an outward push to a file and pass it by path; the hook reads heredocs
- [background-long-runs-with-run-in-background](../feedback/background-long-runs-with-run-in-background.md) — Start long runs with run_in_background, never with & inside a foreground Bash call
- [commit-staged-renames-before-merging-main](../feedback/commit-staged-renames-before-merging-main.md) — Commit staged renames before git merge origin/main; they block the merge even when main changed none of the files
- [use-absolute-paths-and-subshells-for-cd](../feedback/use-absolute-paths-and-subshells-for-cd.md) — Use absolute paths and subshells (cd x && …); a broken && chain can run a later cd .. from the wrong root
- [never-run-pixi-manifest-path-of-the-primary-from-a-worktree](../feedback/never-run-pixi-manifest-path-of-the-primary-from-a-worktree.md) — Never run pixi run --manifest-path <primary>/pixi.toml from a worktree; the task runs from the primary root
- [pre-push-hook-stashes-dirty-tree](../feedback/pre-push-hook-stashes-dirty-tree.md) — A push from a dirty worktree stashes unstaged changes while the hook runs; push a committed tip from a clean tree
- [reviewer-in-a-shared-worktree-commit-first](../feedback/reviewer-in-a-shared-worktree-commit-first.md) — Commit everything before a reviewer runs in a worktree, and do not edit that tree while it runs
- [a-trailing-slash-gitignore-rule-skips-a-symlink](../feedback/a-trailing-slash-gitignore-rule-skips-a-symlink.md) — Ignore a path that may be a symlink with a .gitignore rule without a trailing slash; dir/ matches directories only
- [an-ancestor-branch-can-hold-files-main-lacks](../feedback/an-ancestor-branch-can-hold-files-main-lacks.md) — Before deleting a branch, check its files reached main's tree, not only that its commits are ancestors of main
- [check-deletions-against-origin-main-before-pushing](../feedback/check-deletions-against-origin-main-before-pushing.md) — Before pushing, fetch and list git diff --name-status origin/main deletions; every D must be one you intended
- [failed-git-worktree-remove-still-deregisters](../feedback/failed-git-worktree-remove-still-deregisters.md) — After a failed git worktree remove, run git worktree list: git drops the registration even when the delete fails
- [never-export-git-dir-to-a-test-run](../feedback/never-export-git-dir-to-a-test-run.md) — Never export GIT_DIR to a test run, and unset it in any hook that runs a suite; a git init re-inits the real repo
- [never-hand-roll-worktree-or-branch-cleanup](../feedback/never-hand-roll-worktree-or-branch-cleanup.md) — Never hand-roll worktree or branch cleanup; an empty git status --porcelain hides ignored state. Use worktree_sweep.py
- [never-inspect-state-with-a-discarding-git-command](../feedback/never-inspect-state-with-a-discarding-git-command.md) — Inspect git state with git status or git branch --show-current, never with checkout <ref> -- . or reset --hard
- [parallel-audit-agents-need-own-scratch-folders](../feedback/parallel-audit-agents-need-own-scratch-folders.md) — Give each parallel agent its own scratch subfolder in its brief; agents share one scratch directory and overwrite files
- [pgrep-f-matches-its-own-wait-loop](../feedback/pgrep-f-matches-its-own-wait-loop.md) — Never wait on or kill a job with pgrep -f or pkill -f on a pattern your own command line holds; use a PID or output file
- [prove-a-probe-commit-landed-before-reset-hard](../feedback/prove-a-probe-commit-landed-before-reset-hard.md) — Before git reset --hard HEAD~1 drops a probe commit, prove the probe is HEAD; a hook-refused commit never landed
- [prove-a-stacked-prs-commits-reached-main-before-deleting](../feedback/prove-a-stacked-prs-commits-reached-main-before-deleting.md) — A stacked PR merged into its base branch is not on main; check its base, and prove commits with --is-ancestor
- [quote-heredoc-delimiter-with-markdown](../feedback/quote-heredoc-delimiter-with-markdown.md) — Quote the heredoc delimiter (<<'EOF') whenever the body holds backticks or $(...); an unquoted one runs them
- [recover-a-deleted-branch-from-the-activity-api](../feedback/recover-a-deleted-branch-from-the-activity-api.md) — Recover a deleted origin branch from the repo activity API's before SHA and recreate it with gh api POST git/refs
- [restore-a-file-from-the-merge-base-not-from-main](../feedback/restore-a-file-from-the-merge-base-not-from-main.md) — Revert a file on a branch from git merge-base origin/main HEAD, never with git checkout main -- <path>
- [stage-a-tracked-file-under-an-ignored-dir-with-add-u](../feedback/stage-a-tracked-file-under-an-ignored-dir-with-add-u.md) — Stage a tracked file inside an ignored directory with git add -u --; plain git add -- refuses it
- [sweep-landed-dispatch-worktrees-before-they-fill-the-disk](../feedback/sweep-landed-dispatch-worktrees-before-they-fill-the-disk.md) — Remove landed dispatch worktrees every few landings; each grows its own .pixi/envs of 2-3 GB
- [delete-an-unmerged-branch-only-after-an-archive-tag-holds-it](../feedback/delete-an-unmerged-branch-only-after-an-archive-tag-holds-it.md) — Delete an unmerged branch only after an archive tag holds its tip, with plain git, never an ad-hoc script
- [worktree-sweep-execute-acts-on-worktrees-whatever-branch-fla](../feedback/worktree-sweep-execute-acts-on-worktrees-whatever-branch-fla.md) — worktree_sweep --execute removes every worktree row it acts on; read the whole dry run before adding a branch flag
- [pyforge-steward-workspace-start-names-the-new-worktree-root](../feedback/pyforge-steward-workspace-start-names-the-new-worktree-root.md) — Start a steward workspace from a short root, never from inside another workspace: pixi-build-python panics on long paths
