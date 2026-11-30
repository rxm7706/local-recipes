# Git, worktrees and the session hook

Read when: committing, merging, deleting a branch or running shell in a worktree under the session hook.

## Entries

- [the-session-hook-refuses-git-push-origin-delete-branch-for-a](../feedback/the-session-hook-refuses-git-push-origin-delete-branch-for-a.md) — When the hook refuses a branch delete, hand the operator the one-line delete; never route around it
- [commit-in-a-worktree-with-git-dash-c](../feedback/commit-in-a-worktree-with-git-dash-c.md) — From a primary-cwd session commit with git -C <worktree> commit; push with cd <worktree> && git push origin <branch>
- [never-rm-a-path-built-from-shell-variables](../feedback/never-rm-a-path-built-from-shell-variables.md) — Never rm a path built from unquoted shell variables; write literal absolute paths or "${VAR:?}"
- [pass-outward-push-text-by-file-not-heredoc](../feedback/pass-outward-push-text-by-file-not-heredoc.md) — Write commit or capture text that mentions an outward push to a file and pass it by path; the hook reads heredocs
- [background-long-runs-with-run-in-background](../feedback/background-long-runs-with-run-in-background.md) — Start long runs with run_in_background, never with & inside a foreground Bash call
- [commit-staged-renames-before-merging-main](../feedback/commit-staged-renames-before-merging-main.md) — Commit staged renames before git merge origin/main; they block the merge even when main changed none of the files
- [use-absolute-paths-and-subshells-for-cd](../feedback/use-absolute-paths-and-subshells-for-cd.md) — Use absolute paths and subshells (cd x && …); a broken && chain can run a later cd .. from the wrong root
- [never-run-pixi-manifest-path-of-the-primary-from-a-worktree](../feedback/never-run-pixi-manifest-path-of-the-primary-from-a-worktree.md) — Never run pixi run --manifest-path <primary>/pixi.toml from a worktree; the task runs from the primary root
- [pre-push-hook-stashes-dirty-tree](../feedback/pre-push-hook-stashes-dirty-tree.md) — A push from a dirty worktree stashes unstaged changes while the hook runs; push a committed tip from a clean tree
- [reviewer-in-a-shared-worktree-commit-first](../feedback/reviewer-in-a-shared-worktree-commit-first.md) — Commit everything before a reviewer runs in a worktree, and do not edit that tree while it runs
