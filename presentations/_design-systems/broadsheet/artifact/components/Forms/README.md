# Forms

Text fields and choices on native elements — no script. Labels sit above their fields.

Wrap each control in `.field` with its `<label>` first. Text inputs and textareas take `.input` (36px minimum height, `--color-surface` fill, a `--color-divider` border that darkens on hover and turns accent on focus). Choices are native radio inputs: `.radio` with a hidden `<input>` and a `.dot` span for a single choice, and `.seg` holding `.seg-opt` labels for the segmented control, where the checked option fills with the accent. Because they are native radios, focus, arrow keys and checked state need no script; give each group a `role="radiogroup"` and an `aria-labelledby` label.

You supply the labels, ids, names and values. Placeholder text is set explicitly at 65% ink to hold 4.5:1 on the surface fill. The preview closes the form with one full-width `.btn-primary.btn-block`.
