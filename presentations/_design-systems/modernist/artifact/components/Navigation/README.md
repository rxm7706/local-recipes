# Navigation

A header bar over a grid page opening.

## Classes

- `.nav` — a flex row, `space-4` apart with `space-3` × `space-4` padding, closed by a strong 2px `color-divider` rule.
- `.nav-brand` — the name in the heading face at 18px; it pushes the links to the right.
- Links in `.nav` — 14px ink, no underline; hover and `aria-current="page"` turn them `color-accent`.

## What you supply

A `<nav class="nav">` holding the brand, a few links (the current one marked `aria-current="page"`) and, optionally, a `.btn-primary` action at the end. The page opening beneath stays flush left: a heading, a short paragraph and a row of buttons.
