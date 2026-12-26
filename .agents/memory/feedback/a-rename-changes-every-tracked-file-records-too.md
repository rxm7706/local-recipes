---
name: "a-rename-changes-every-tracked-file-records-too"
description: "On a rename or a removal, change every tracked file, records too; canonical-names-check holds the final names"
metadata:
  type: feedback
---

A rename or a removal reaches every tracked file in the same change, records included: Dreams, memlogs, tickets, plans, ledgers, docs, decks and team memory. Every file reads as the present state and holds the final name only, with no sentence on an earlier name or place. Git keeps earlier versions.

**Why:** operator ruling of 2026-12-26 on the scope of a sweep, 'Everything, records too'. A record that keeps an earlier name sends the next session to a file, a verb or a skill that is not there, and the reader cannot tell a record from a pointer.

**How to apply:** first have the operator name what leaves: a parked verb, skill or flag stays (`a-parked-verb-is-not-a-retired-verb-before-a-sweep-removes-a`). Then give a name that leaves the estate a `[[term]]` in `docs/governance/canonical-names.toml` with what a writer uses in its place, then run the pixi task `canonical-names-check` until it prints no match. Read what a script rewrites: a sentence cut from a paragraph can take the paragraph's meaning with it. A quotation of a person is that person's exact words or it is a paraphrase without quotation marks.

Enforcement: detector — scripts/canonical_names_check.py
