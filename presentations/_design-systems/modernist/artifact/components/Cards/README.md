# Cards

Surface-filled cards with a kicker, title, body and meta row.

## Classes

- `.card` — a `color-surface` fill with `space-3` padding and square corners (`radius-md`), its parts stacked `space-2` apart.
- `.card-kicker` — a 10px uppercase overline in `color-accent`, tracked 0.1em.
- `.card-title` — the heading face at 17px.
- `.card-body` — 13px copy at 80% opacity; it takes the spare height, so meta rows line up across a row of cards.
- `.card-meta` — an 11px muted row: a 13px Lucide icon and a short note.
- `.elev-sm`, `.elev-md`, `.elev-lg` — elevation utilities on `--shadow-sm/md/lg`: quiet lift for list rows and inputs; cards and popovers; dialogs above everything.

## What you supply

A kicker, a title, a sentence or two of body and an optional meta line. Set cards in equal-width grid cells (the preview uses three columns `space-3` apart).

## Notes

- The 10px accent kicker measures 3.47:1 on `color-surface`, under 4.5:1 — kept exact from the source; keep kickers to a word or two.
