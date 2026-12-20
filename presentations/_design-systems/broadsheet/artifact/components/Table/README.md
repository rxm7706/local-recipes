# Table

Data tables with a themed header and row rules; status cells reuse the tags.

Use `<table class="table">` with a `<thead>` of `<th>` cells (small uppercase caps of the body face, in `--color-text` at 60%, over a `--color-divider` rule) and a `<tbody>`. Rows are separated by a whisper of the text color and take a faint hover tint. Put a `.tag` in a cell for status, and `.text-muted` on secondary columns such as dates.

You supply the rows and columns. Keep numeric columns right-aligned with a local rule when you need one. Use a table for data, not for layout.
