---
title: "live BMAD surfaces read only 7.3.0"
ticket: 3
status: done
---

## Result

The build session left this file with its frontmatter only. These rows were read on 2026-12-23, after an independent review's findings were fixed.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| SCRIBE-CAP-44 — live how-tos and notes | no how-to or instruction note sends a reader to `bmad-build`, `bmad-build-auto` or `bmad-spec` as the path to take; the two dated mentions in `docs/how-to/cut-over-to-bmad-v7.md` are fenced with their reason | `governance-currency`; `docs-currency` | ok; exit 0 |
| SCRIBE-REQ-27 — the snapshot's session path | `.claude/docs/bmad-v7-knowledge-base.md:8`; `:1391` the build skill, with `spin` parked; `:1399` the rows of section 12.2 it replaces | read | pass |
| the local recipe | `recipes/bmad-method/recipe.yaml:6` `version: "7.3.0"` | read (the reviewer matched its sha256 to the cached conda package) | pass |
| the aliases | steward Story 170.5 removed `bmad-build` and `bmad-build-auto` after this Story was built; the entry's description says so | `skill-lock-check` | exit 0 |

## Review

Reviewed on 2026-12-23 by an independent session: two major findings (the snapshot's first line sent agents to section 12, whose rows named the two Build skills; `agents-md-on-trigger.md` never named section 17) and they are fixed above. This build did not mark `done`. Marked `done` through `tickets.py mark` on 2026-12-23, after the landing (merge `506a2822a9`).
