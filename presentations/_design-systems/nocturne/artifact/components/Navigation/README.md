A `.nav` is the header bar: the brand at the left, the links, then an outlined primary action, over a left-aligned page opening.

- Markup: `<nav class="nav">` holding `.nav-brand` (18px, heading face; its `margin-right: auto` pushes everything after it to the right), plain `<a>` links (14px, inherit the text color) and an optional `.btn-primary`.
- Hover and `aria-current="page"` turn a link `color-accent`. The bar pads `space-3` by `space-4`, gaps `space-4`, and has no bottom border — separate it from the page with whitespace, not a rule.
- Below it the page opens left-aligned: an `h1`, a paragraph and a row of buttons, hugging the left edge with air on the right.
- You provide the brand text and the links; set `aria-current="page"` on the current one.
