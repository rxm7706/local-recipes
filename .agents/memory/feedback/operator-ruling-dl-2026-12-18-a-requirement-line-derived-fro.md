---
name: "operator-ruling-dl-2026-12-18-a-requirement-line-derived-fro"
description: "Rewrite a PRD-derived requirement line as one EARS clause; the PRD's FR-n keeps the detail"
metadata:
  type: feedback
---

Operator ruling (dl), 2026-12-18: a requirement line derived from a PRD becomes one EARS clause that passes spec-lint. The PRD's FR-n entry keeps the full detail, so nothing is lost and nothing is copied twice. Why: v7's spec-lint fails multi-clause requirement lines, and the PRD is already the detailed record. How to apply: one memlog decision per changed line, committed with the line, through bmad-agent-po.
