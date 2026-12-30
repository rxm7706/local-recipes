---
name: "when-pyforge-herald-gate-roadmap-is-on-a-story-status-change"
description: "With pyforge.herald.gate.roadmap on, a status change leaves docs/reference/roadmap.md untouched; Pages renders it"
metadata:
  type: feedback
---

When pyforge.herald.gate.roadmap is on, a Story status change commits no docs/reference/roadmap.md. scripts/docs_roadmap.py --check exits 0 without comparing the tracked page, --render - prints the current page, and the docs-site shelf renders that page at build. pages.yml push to main has no path filter so a status-only merge still rebuilds Pages. A pages.yml trigger change still regenerates docs/reference/github-workflows.md.

Enforcement: detector — docs-currency runs docs_roadmap.py --check, which exits 0 while the gate is on
