# Buttons

Actions — the primary is a solid accent fill — and small labels tinted from the ramps. Plain CSS on native elements: no script, no wrapper component.

**Buttons.** Put `.btn` on a `<button type="button">` (or an `<a>`) and add one variant: `.btn-primary` (solid `--color-accent` fill, label in `--color-bg`), `.btn-secondary` (a `--color-divider` outline), `.btn-ghost` (accent text, no fill) or `.btn-icon` (36 × 36, for a single Phosphor duotone SVG — always give it an `aria-label`). `.btn-block` makes a button full width. Labels are set in the heading face at the heading weight, 14px, matching `.input`; an optional Phosphor SVG on `currentColor` goes after the label.

**Tags.** `.tag` with `.tag-accent`, `.tag-accent-2`, `.tag-neutral` (tinted fills from the 100 step with 800-step text) or `.tag-outline` (an accent outline). Status cells in a table reuse them.

You supply the label text and, for an icon button, the SVG and its `aria-label`. States are built in — hover and pressed come from the accent ramp, keyboard focus is the 2px accent `:focus-visible` ring, disabled drops to 45% opacity — so don't restyle them per page.

- Use cyan for interactive elements and magenta as the rarer second spot color.
- Do not use both accents in the same small component.
- Do not introduce a sans-serif for UI chrome; the serif is the chrome.
