---
epic: epic-a-commit-under-a-fixture-identity-is-refused
date: '2026-12-23'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: steward Epic 171, a commit under a fixture identity is refused

## Epic summary

- Tickets: one Story, 171.1, `done` (`tickets.py status` on the epic folder: total 1, done 1). No `built` row and no pending ticket.
- Criteria: declared, the epic file's `## Requirements` (STEWRD-CAP-212, STEWRD-REQ-79) and `## Done when`.
- Sources checked: the epic file and its `.memlog.md`; the Story's plan, its Result table and its `## Review` section; `scripts/commit_msg_hook.py`, `tests/scripts/test_commit_msg_hook.py` and `.pre-commit-config.yaml`; `git log c1add5437b` for the Story's commits; the two team-memory records the Story wrote; `.agents/hooks/pre-shell.py`; `docs/reference/agent-brief-template.md`; the building session's transcript and its review briefs, and the closure check's report of 2026-12-23 (session files, not tracked); the report's three findings are restated under Verdict.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: a worktree runs its own copy of the hook.** `.pre-commit-config.yaml` runs `scripts/commit_msg_hook.py` from the worktree a commit is made in. On 2026-12-23, of the 16 worktrees of this clone that hold the script, 2 hold the identity check (`grep -l IDENTITY_RULE` on each worktree's copy: the primary checkout and the worktree this Story was built in); the 8 loop homes are among the 14 that do not. A worktree whose copy predates Story 171.1 has no identity check until it is refreshed. Proposed: `fleet-picture`, or the refresh that fast-forwards loop homes, reports a worktree whose hook script differs from `origin/main`'s.
2. **Automated check: an epic whose tickets have started carries no `status`.** `.claude/skills/bmad-agent-po/references/board.md` says a container's `status` is absent until its first ticket starts, then `in-progress`. The files of steward Epics 166 to 170 carry no `status` key, and Epic 171's carried none until it closed; every ticket of Epic 170 reads `done`. Proposed: `story-status-check` reports an epic file with a started ticket and no `status`.
3. **Automated check: the environment a test hands git.** The record `.agents/memory/feedback/a-test-that-runs-git-in-a-repository-of-its-own-passes-git-a.md` ends "nothing checks the environment a fixture passes". The cause of this epic was a fixture's `git config` reaching the clone through a hook's `GIT_DIR` (the Dream entry of 2026-12-23). Proposed: one shared helper in the test kit that returns git's scrubbed environment, and a meta-test that reds on a tracked test calling `git config user.` with no `env=`.
4. **Automated check: a requirement line added above a baselined citation.** The Story's first full gate exited 1 on `test_ad_citation_check.py`, because two new requirement lines moved a citation from line 585 to line 587 of the initiative ticket (the plan's `## Review`, the paragraph on `681fd153`). Proposed: `scripts/.cap-citation-baseline.json` matches a citation by its text and not by its line, or the product owner's flow reruns that one test after a ticket's lines change.
5. **Reviewer guidance: a text about several review passes points at each pass's own note or report, and restates nothing from memory.** The closing, ninth and tenth passes each returned FAIL on what a record said of earlier passes (the plan's `## Review`, its notes on those three passes). No `REVIEW.md` exists at the repository root. Proposed: the rule goes into `docs/reference/agent-brief-template.md`, the page a brief is built from.
6. **Reviewer guidance: the verdict rule is standing text, not the implementer's.** The plan records that the seventh round's verdict rule counted a claim false only under an input no tracked file and no ordinary use produces as minor; the implementer wrote that rule into the round's brief (the building session's transcript). `docs/reference/agent-brief-template.md` holds no verdict rule for a review. Proposed: the template carries one, so no implementer sets the bar for a review of their own work.
7. **Navigation: how an epic closes.** `docs/reference/bmad-v7-agent-card.md` says "`bmad-retrospective` on the epic, then Sofia closes it". The steps were found in three files of the product owner's skill (`customize.toml` `board_closure`, `references/board.md`, `references/validate-checks.md` § Closure). Proposed: the card's row names them: the retrospective file, a closure check by a fresh context, the operator's confirmation, then `status: done` in the epic file with a line on its memlog.
8. **Tool economy: the session hook's remedy for a ref it cannot read.** `git branch -d "$b"` in a loop was refused with "run `git fetch origin`", the remedy `.agents/hooks/pre-shell.py` returns when a `refs/heads/` name does not resolve (`match_unreachable_ref_deletion`); the same three deletions by literal name passed (the building session's transcript, 2026-12-23). Proposed: the message says that a branch named by a shell variable is not read, and to name it literally.

No line of `AGENTS.md` was found stale by this epic's work, and none is proposed for it.

## Optional code follow-ups

- The reserved names in `scripts/commit_msg_hook.py` leave out `internal`, `home.arpa`, `onion` and `alt`; an address under one of them passes the hook (the closure check's first finding). An address at an IPv4 literal passes too: measured on 2026-12-23, `t@127.0.0.1` and `t@[127.0.0.1]`.
- "A wrong identity" still stands in the hook's docstring (`scripts/commit_msg_hook.py:30`), in the capability's success text and in the Dream entry, where the epic's Outcome now says a fixture's identity.

## Verdict

`accepted-with-open-items`. Each `## Done when` clause holds on `c1add5437b`: Story 171.1 is `done`; a commit under a fixture's identity is refused through the installed hook in a scratch repository; the test file fails with the check reverted and passes as shipped; the scan finds no address the hook would pass.

The closure check returned CLOSE with three minor findings on wording: "reserved" in STEWRD-CAP-212 promises more than the hook's list holds; the epic's Outcome said "a wrong identity" where the hook refuses a fixture's (`test@test.com` passes); and the epic's memlog said the hook runs in every linked worktree and every loop home. The epic file answers the three at its closure (its memlog, the closure lines of 2026-12-23).

What stays open past the close: the two notes under Optional code follow-ups, and the worktrees of item 1.

## Assumptions

- The scope is the epic alone; the two team-memory records and the Dream entry were read as sources and not judged.
- "Fresh context" for the closure check was taken to mean a separate session that had not built the Story.
- The closure check ran before this retrospective was written; the product owner's rule puts the retrospective first.
- The closure check's report is a session file; its findings are restated here because the file will not outlive the session.
- The counts in item 1 were taken on the operator's machine on 2026-12-23 and describe that day only.
