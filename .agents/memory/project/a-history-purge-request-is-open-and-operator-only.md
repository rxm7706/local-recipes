---
name: "a-history-purge-request-is-open-and-operator-only"
description: "A GitHub Support history-purge request and a protected rescue-tag deletion are open, operator-only acts; ask first"
metadata:
  type: project
---

Two outward acts on this public repository's history are open and belong to the operator alone: a GitHub Support request to garbage-collect unreachable commits that GitHub still serves by SHA, and the deletion of one protected `rescue/*` tag. The request was drafted on 2026-11-14 and has not been sent. Their details stay out of this public repository until both are done.

**Why:** a ref rewrite removes a file from every branch, but GitHub keeps serving the old commits by SHA until Support collects them, and a `rescue/*` tag can republish third-party history. Re-verified open on 2026-12-02 through the GitHub API. Deleting a `rescue/*` tag needs the protected-refs tag ruleset lifted, which only the operator does.

**How to apply:** never delete a `rescue/*` tag, push a history rewrite or contact GitHub Support from a session; ask the operator for the details when a task touches repository history or secret scanning.
