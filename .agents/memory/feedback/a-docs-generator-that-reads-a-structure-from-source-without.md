---
name: "a-docs-generator-that-reads-a-structure-from-source-without"
description: "A page read statically from source notes each form it cannot read; its live test fails on any note"
metadata:
  type: feedback
---

A docs generator that reads a structure from source without running it (an AST walk of MCP tool registrations, a verb table) must not drop what it cannot read: write a note in the page for each such form (an unresolved builder, a tool named at run time, an add_tool call), and make the generator's live-tree test fail on any note and pin names, not only totals. Otherwise a new registration in an unread form leaves the page short and every count green.
**Why:** doctor Story 30.7 review 1 (pull request 60, 2026-12-28): the cheat sheet's MCP reader silently skipped those forms, and its live test pinned a 92-tool total that a rename or an unread tool would not change.
**How to apply:** in a static reader, collect an unread list beside the results and render it; in the live test assert the list is empty and the names exact.

Enforcement: prose — reviewer
