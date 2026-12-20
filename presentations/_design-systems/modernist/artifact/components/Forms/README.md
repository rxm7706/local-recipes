# Forms

Text inputs, a segmented control and radios — native elements, themed states.

Labels sit above their fields. Inputs are `.input` on the native element; the segmented control and radios are native radio inputs, so focus, arrow keys and checked state need no script.

## Classes

- `.field` — wraps a `<label>` (12px, 70% ink) and its control.
- `.input` — on `<input>` or `<textarea>` (90px tall at least, resizes vertically): `color-surface` fill, 1px `color-divider` border, accent caret; the border darkens on hover and turns `color-accent` on keyboard focus.
- `.radio` + `.dot` — a `<label>` holding a visually hidden `<input type="radio">`, then `<span class="dot"></span>`, then the text; checked fills the dot with the accent.
- `.seg` + `.seg-opt` — a segmented control: each `.seg-opt` is a `<label>` with a hidden radio, an optional 13px Lucide icon and a word; the checked option fills with `color-accent` and its label turns `color-bg`.

## What you supply

Native inputs with `id`/`for` pairs. Give a `.seg` or a group of `.radio` labels `role="radiogroup"` and `aria-labelledby` its label. Close the form with a `.btn-primary.btn-block`.

## Notes

- The `.input`, `.seg` and dot borders (`color-divider`) measure about 2.4:1 on `color-bg` and `color-surface`, under 3:1 — kept exact from the source.
