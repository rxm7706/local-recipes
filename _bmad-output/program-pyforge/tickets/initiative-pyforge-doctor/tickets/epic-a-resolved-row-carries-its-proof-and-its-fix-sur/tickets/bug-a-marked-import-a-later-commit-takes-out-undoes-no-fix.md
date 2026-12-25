---
id: 3
type: bug
title: "a marked import a later commit takes out undoes no fix"
parent: epic-a-resolved-row-carries-its-proof-and-its-fix-sur
covers: [DOCTOR-CAP-102]
after: []
refined: false
hitl: false
risk: low
---

# a marked import a later commit takes out undoes no fix

## Description

`hunk-survival` reads a hunk as undone when what it added is gone and what it replaced is back. When the hunk replaced only lines that say nothing (an import's name, a bracket), the second half was not asked. So a fix that marks an import it no longer uses with a `# noqa` comment reads as undone once a later commit takes the import out, though no other hunk of it in that file reads as undone. Seen on 2026-12-24 on `DW-marshal-142-1-2`.

## Requirements

Verify: a hunk that replaced nothing but untelling lines stands when old line and new line are both gone, and is undone when every replaced line that is not blank is back; the case of a marked import taken out later is red on the code before the change

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-a-resolved-row-carries-its-proof-and-its-fix-sur/epic-a-resolved-row-carries-its-proof-and-its-fix-sur.md
