---
name: "in-an-initiative-s-capabilities-companion-keep-each-capabili"
description: "In a capabilities companion keep each CAP's text under its own ## heading with no deeper heading inside"
metadata:
  type: feedback
---

In an initiative's capabilities companion, keep each capability's text under its own level-two heading (## <PREFIX>-CAP-<n>) with no deeper heading inside it, and start its text with the paragraph that states it: the reader closes a section at the next heading of any level and keeps only the section's first paragraph as the capability's text (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py`, `capability_sections`).

**Why:** a ### sub-heading inside a ## section cuts the rest of that section off, and a list run on to the first paragraph changes the text the checks compare; neither warns.

**How to apply:** after editing a companion, read the capability's text back through doctor's reader, not by eye.

Enforcement: prose — this record
