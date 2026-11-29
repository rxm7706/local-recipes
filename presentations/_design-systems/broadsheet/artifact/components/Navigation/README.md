# Navigation

The header bar — a left-aligned brand, links, and one primary action over a left page opening.

Build it as `<nav class="nav">` holding `.nav-brand` (heading face, 18px, pushes the rest to the right), then plain `<a>` links, then an optional `.btn-primary`. The current page's link takes `aria-current="page"` and shows in the accent; hover does the same. The bar has no bottom border: separate it from the page with whitespace, as everywhere else in the system.

You supply the brand text, the links and the action. The header sits above a flush-left page opening — a heading, a paragraph and a row of buttons, with the whitespace on the right.
