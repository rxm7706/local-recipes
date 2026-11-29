# Dialog

A modal surface at the top elevation.

The backdrop is `.dialog-backdrop` (fixed, a neutral-900 scrim) and the surface is `.dialog` at `--shadow-lg`. The preview pins it inside a frame so the card can show it; in a real page the backdrop covers the viewport.

## Classes

- `.dialog-backdrop` — fixed over the viewport, centring its child on a 50% `color-neutral-900` scrim with `space-4` padding.
- `.dialog` — up to 440px wide on `color-surface` at `--shadow-lg`, `space-4` padding, `space-3` between parts, square corners (`radius-lg`).
- `.dialog-title` (heading face, 20px), `.dialog-body` (14px at 85% opacity), `.dialog-actions` (buttons right-aligned, `space-2` apart).

## What you supply

An element with `role="dialog"`, `aria-modal="true"` and `aria-labelledby` naming its title; a title, a sentence or two of body, and the actions — a `.btn-secondary` cancel before the `.btn-primary` confirm. Opening, closing and focus handling are yours: the class layer has no script.
