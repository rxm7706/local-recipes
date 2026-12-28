---
name: "on-2026-12-27-canonical-follow-up-pr-60-a-spec-lint-fix-to-m"
description: "To change a derived line on an epic or story ticket, first append a decision to that ticket folder's own .memlog.md"
metadata:
  type: feedback
---

On 2026-12-27 (canonical follow-up, PR 60) a spec-lint fix to MARSHL-CAP-41/42 on epic-marshal-runs-on-the-ticket-tree was refused by the container-ticket guard. The guard allows a derived-line edit once a (decision) entry has been appended since HEAD to the .memlog.md in that ticket's own folder, the initiative memlog does not count. How to apply: run the bmad-agent-po memlog.py append --workspace <ticket folder> --type decision with the reason, then edit the line.

Enforcement: hook — .agents/hooks/pre-shell.py container-ticket hand-edit guard
