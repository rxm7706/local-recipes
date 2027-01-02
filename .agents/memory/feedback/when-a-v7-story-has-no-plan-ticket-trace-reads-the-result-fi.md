---
name: "when-a-v7-story-has-no-plan-ticket-trace-reads-the-result-fi"
description: "A built Story result names each covered id and cites no home-folder path"
metadata:
  type: feedback
hub: "chain-planning"
---

When a v7 Story has no plan, ticket-trace reads the result file as the plan once status is built. The result names every id the ticket covers. A result that cites an absolute path under a home folder reds home-path-citations. Keep command, exit code and finding text in the result; keep scratch logs off the tracked record.

Enforcement: detector — ticket-trace, home-path-citations
