Form fields and choices on native elements — `.input`, `.radio` and the `.seg` segmented control — with themed states and no script.

- A field is `.field` with a `<label>` above the control (12px at 70%). `.input` goes on the native `<input>` or `<textarea>`; it is 36px tall at minimum, 14px, on `color-surface` with a `color-divider` outline and `radius-md`. Hover raises the outline to 45% of `color-text`; keyboard focus turns it `color-accent`; the caret is `color-accent`.
- Radios: `<label class="radio"><input type="radio" name="…"><span class="dot"></span>Text</label>`. The segmented control: `.seg` holding `.seg-opt` labels, each wrapping a native radio input, an optional 13px icon and its text. Both are native radio inputs, so focus, arrow keys and checked state need no script. Give the group `role="radiogroup"` and an `aria-labelledby`.
- Checked is the accent: a filled `color-accent` dot for a radio, an accent label and inset outline for a segment.
- You provide the names, values, labels and ids. Primary submit is a `.btn-primary.btn-block`.
- Known gap, kept as the source has it: control outlines use `color-divider`, about 1.5:1 on the grounds, under the 3:1 floor for a control boundary; hover and checked states are stronger.
