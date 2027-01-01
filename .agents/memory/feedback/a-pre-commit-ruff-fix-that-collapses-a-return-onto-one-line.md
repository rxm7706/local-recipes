---
name: "a-pre-commit-ruff-fix-that-collapses-a-return-onto-one-line"
description: "After a ruff-fix reflow, re-anchor SKF AST and provenance lines before the live suite"
metadata:
  type: feedback
hub: "skills-tooling"
---

A pre-commit ruff-fix that collapses a return onto one line moves later class and function lines in the same module. SKF AST anchors and provenance source_line values that still name the old line red the live skill-ownership tests. Re-anchor those citations to the landed line, then re-run the live suite.

Enforcement: detector — src/shared/packages/pyforge-scribe/tests/meta/test_skf_skill_ownership.py
