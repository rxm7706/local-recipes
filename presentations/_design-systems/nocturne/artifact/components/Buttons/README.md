Actions are outlined, not filled: the primary button is a 1px `color-accent` border on a transparent ground with its label in `color-accent`, and tags are small labels tinted from the ramps.

## Buttons

- Put `.btn` on a native `<button type="button">` or `<a>`, with one of `.btn-primary` (accent outline), `.btn-secondary` (a `color-divider` outline, label in `color-text`) or `.btn-ghost` (accent label, no outline).
- `.btn-icon` makes a 36 × 36 square for one inline Phosphor icon (16px, `fill="currentColor"`); give it an `aria-label`. `.btn-block` makes the button full width.
- You provide the label and any trailing icon (14px inside a label). The label is set in the heading face at weight 500, 14px.
- Hover and pressed states come from the accent ramp as translucent tints (primary 12% then 22%, ghost 10% then 18%, secondary 7% then 14% of `color-text`); keyboard focus is the 2px `color-accent` `:focus-visible` ring; disabled drops to 45% opacity. Don't restyle them.
- One primary per view. Never fill a button with the accent.

## Tags

- `.tag` with `.tag-accent` (`color-accent-800` fill, `color-accent-100` text), `.tag-accent-2` (same read in this mono palette), `.tag-neutral` (`color-neutral-800` fill, `color-neutral-100` text) or `.tag-outline` (1px `color-accent` outline).
- A tag is a short status word — Live, In review, Draft — in a table cell or beside a title. Tags are 11px with three quarters of `radius-md`.
