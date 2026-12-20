---
name: "2026-12-16-open-operator-ask-decide-later-the-session-hook-d"
description: "Retired launcher's hook denial row: left for the operator; recommend 165.8's hook patch; manual steps here"
metadata:
  type: project
---

2026-12-16, open operator ask (decide later): the session-hook denial row for the retired active-project launcher. The operator removed the launcher itself from the BMAD v7 execution wave branch on 2026-12-16 (commit f4cb6e4ff6); its denial row in docs/governance/guild-roster.json session_denials stays. The row now only blocks shell commands that name a file that no longer exists, so leaving it costs nothing.

Recommendation (the lead session's, not a ruling): leave the row until the operator applies steward Story 165.8's hook patch, which removes the row, its matcher and its tests together and adds the v7 store's denials. No session edits the hook, the roster's denial rows or their tests; this is the operator's act.

Steps to remove it by hand, if the operator decides to before then:
1. In docs/governance/guild-roster.json, delete the session_denials entry whose id names the launcher (entry 6 of 23 on 2026-12-16). Edit by hand: the file has its own formatting, so do not rewrite it with a JSON dumper.
2. In .claude/hooks/pre-shell.py, delete that row's matcher (the hook names the row id).
3. In tests/scripts/test_pre_shell_hook.py, delete that row's test case(s).
4. Run: pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_pre_shell_hook.py -q (exit 0), then commit with a plain subject.
