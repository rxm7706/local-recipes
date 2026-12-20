---
name: "check-spec-surface-before-writing-memlog-lines"
description: "Run spec-surface-check before writing memlog lines; a path in no Spec's surface needs no memlog line or stamp"
metadata:
  type: feedback
---

Run `pixi run -e pyforge-guild spec-surface-check` before appending any memlog line for a change. If it is clean for the files you touched (two workflow files on PR #2429, `scripts/flag_*.py` on PR #2440), no line and no stamp are due. A memlog line that is not bookkeeping (see `a-memlog-event-line-that-begins-surface-reconcile-or-story-n`) also moves the Spec's contract date and can trip chain-currency's 2-day gate.

**Why:** On 2026-11-27 two changes would have written memlog lines for files no Spec governs; the detector showed none were due.

**How to apply:** Read the check's findings first; write memlog lines only for the Specs it names, worded 'Surface reconcile …'.

**Source:** archive/.claude/memory/feedback/traps-met-cutting-platform-ci-s-service-wait-2026-11-27-pr-2.md item (6), archive/.claude/memory/feedback/traps-met-speeding-the-flag-scripts-2026-11-27-pr-2440-docto.md item (6)
