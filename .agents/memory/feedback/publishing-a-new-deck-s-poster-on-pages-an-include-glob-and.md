---
name: "publishing-a-new-deck-s-poster-on-pages-an-include-glob-and"
description: "Adding a poster to site.yml's infographics moves herald's pinned counts: pages-model, one-generator and STATION_DECKS"
metadata:
  type: feedback
---

Publishing a new deck's poster on Pages (an include glob and an override in docs-site/src/content/site.yml) moves counts herald's tests pin to the tree: test_herald_pages_model.py (the gallery order list, the family slug list, the twin count = 3 x posters) and test_one_generator.py (len(FAMILIES), the llms.txt infographic count twice, the history reader count); a new presentations/pyforge-* deck also joins STATION_DECKS in test_deck_history.py. Update all in the same change and run both herald halves (pyforge-herald-test, pyforge-herald-live-test); the live half carries the one-generator tests. Also the home door blurb and the include comment in site.yml name the count. Caught 2026-12-28 (PR #62).

Enforcement: detector — src/shared/packages/pyforge-herald/tests/meta/test_herald_pages_model.py
