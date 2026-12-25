---
name: "the-review-of-atlas-story-2-4-2026-12-24-found-a-test-named"
description: "Remove a branch on a copy of the source and see its test fail before saying the test holds it"
metadata:
  type: feedback
---

The review of atlas Story 2.4 (2026-12-24) found a test named for an except branch of ProjectHooks.after_catalog_created that had never reached it: the test's broken entry was a key the hook's loop never looked up. Replacing the try with a bare access on a copy of the source left every test green. Once the hook really ran, the branch had an effect nobody had seen: Kedro takes an entry out of the catalog before it builds it, so a swallowed build error left a catalog without the entry, and a later read raised DatasetNotFoundError in place of the real error. So before saying a test holds a branch, remove or invert the branch on a copy of the source, never in the worktree under test, and run the test: it must fail. The row proof, pyforge steward preflight prove-row --per-hunk, does this for each hunk of a fix; do it by hand for a branch the fix does not touch.

Enforcement: prose — this record
