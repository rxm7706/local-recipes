---
name: "before-you-make-a-reader-show-a-state-that-a-store-keeps-bes"
description: "Before a reader shows a stored state, find what clears that state; a hidden one can be long out of date"
metadata:
  type: feedback
---

Before you make a reader show a state that a store keeps beside its data (a stale marker, an error note, a flag), list every place that writes it and every place that removes it. A state nobody could see can be out of date without anyone noticing. Atlas Story 10.8 showed the stale markers of 42 catalog entries. Many are written by a read that finds no file, and nothing removed them when the file came back, so the first version would have said store absent beside the store's own rows. The test that holds it walks the whole catalog: read, put the file there, read again, and expect no marker; then set a marker the way a refresh does and expect it to stay.

Enforcement: prose — the reviewer of the change
