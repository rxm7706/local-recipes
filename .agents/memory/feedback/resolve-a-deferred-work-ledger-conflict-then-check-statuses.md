---
name: "resolve-a-deferred-work-ledger-conflict-then-check-statuses"
description: "Resolve a deferred-work-ledger.md conflict as a three-way union, then run deferred-work-check for unstatused entries"
metadata:
  type: feedback
---

A merge or cherry-pick conflict in a `deferred-work-ledger.md` loses `status:` lines two ways. A line-deduping union drops the `status:`, `severity:` and `origin:` lines that many entries share. A diff3 conflict hunk factors a shared trailing `status: open` out as common context, so keeping both sides' hunks leaves the last entry of one side with no status. Resolve it as a union of the three versions, then check every entry still has its status.

**Why:** on 2026-10-03, marshal 83.2's landing resolved the ledger with a deduping union that deleted those lines from 20 DW-FRR rows; `deferred-work-check` reported `ledger-entry-unstatused` for each. On 2026-09-05 a cherry-pick of five steward follow-up commits hit the diff3 case.

**How to apply:** during the conflict, write the three stages out (`git show :1:<path>`, `:2:` and `:3:`), run `git merge-file --union <ours> <base> <theirs>`, copy the result over the ledger and restore the blank line between entries. Then run `pixi run -e pyforge-guild deferred-work-check` and fix every `ledger-entry-unstatused` before committing.
