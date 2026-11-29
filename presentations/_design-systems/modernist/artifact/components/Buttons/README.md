# Buttons

Solid primary actions; tags tint from the ramps.

The primary action is a solid accent fill, and labels in wide buttons sit flush left. Hover and pressed states come from the accent ramp; keyboard focus is the accent `:focus-visible` ring.

## Classes

- `.btn` with `.btn-primary`, `.btn-secondary`, `.btn-ghost`, `.btn-icon`, `.btn-block` — actions; the primary is a solid accent fill (`color-accent`, hover `color-accent-600`, pressed `color-accent-700`), the secondary a `color-divider` outline, the ghost accent text with tight inline padding.
- `.tag` with `.tag-accent`, `.tag-accent-2`, `.tag-neutral`, `.tag-outline` — small labels tinted from the ramps (mono palette: accent-2 reads the same as accent).

## What you supply

- A native `<button type="button">` with a short label; an optional trailing Lucide SVG (14px, `stroke="currentColor"`) follows the label.
- `.btn-icon` is a 36px square holding a 16px Lucide SVG and no text: give it an `aria-label`.
- `.btn-block` fills its container and keeps the label flush left, trailing icon and all.
- `disabled` drops a button to 45% opacity; don't restyle it per page.
- A `.tag` is a `<span>` with a word or two.

## Notes

- Use the accent sparingly, for the primary action and small emphasis; the system is mostly ink on ground.
- Do not center button labels.
- The primary label (`color-bg` on `color-accent`) measures 3.76:1, and `.btn-ghost` / `.tag-outline` accent text 3.76:1 on `color-bg` — under 4.5:1 for their 11–14px text. The source keeps these pairs; keep such labels short.
