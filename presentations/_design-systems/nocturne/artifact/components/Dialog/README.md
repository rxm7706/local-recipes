A `.dialog` is a modal surface at the top elevation: a title, a body and right-aligned actions on `color-surface`, at `shadow-lg` and `radius-lg`.

- Wrap it in `.dialog-backdrop` — fixed over the viewport, centered, a `color-neutral-900` scrim at 50%. The dialog is `min(440px, 100%)` wide, padded `space-4`.
- Markup: `.dialog` with `role="dialog"`, `aria-modal="true"` and `aria-labelledby` pointing at `.dialog-title` (20px, heading face); then `.dialog-body` (14px at 85%) and `.dialog-actions`.
- Actions: a `.btn-secondary` to cancel, then the `.btn-primary` to confirm. You provide the copy, opening, closing, focus trapping and Escape handling — the styles carry no script.
- The preview pins the backdrop inside a frame so the card can show it; in a real page the backdrop covers the viewport.
