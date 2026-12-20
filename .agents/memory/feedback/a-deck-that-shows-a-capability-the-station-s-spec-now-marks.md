---
name: "a-deck-that-shows-a-capability-the-station-s-spec-now-marks"
description: "A deck showing a retired capability reds herald's deck-history test; fix its source and run herald deck sync-all"
metadata:
  type: feedback
---

A deck that shows a capability the station's Spec now marks retired reds herald's `test_deck_history.py::test_the_surface_group_states_the_present[<deck>]` in `pyforge-herald-live-test` (rule `retired-cap`), so the change that retires the capability must bring the deck to the present. Rewrite the flagged line in the deck's source (the poster `… Infographic standalone.html` or the slide prototype), then re-derive with `pixi run -e pyforge-herald herald deck sync-all --slug <deck>`; never hand-edit a derived file (the Infographic Deck `.dc.html`, the exports), whose input-hash stamp then breaks.

**Why:** doctor Story 21.17 (PR #2522, 2026-12-06) retired CAP-69 and left the doctor deck for herald's next refresh run; the full preflight failed on the deck. A hand edit of the derived deck had already been tried and reverted: it added an `input-hash` finding.

**How to apply:** Before pushing a change that retires or renames a capability, run `pixi run -e pyforge-guild python scripts/deck_currency.py --json --root . --deck <deck>` and expect `current`. `sync-all` also moves the deck's facts to the present; the hand merge of edits on a published artifact stays the operator's.
