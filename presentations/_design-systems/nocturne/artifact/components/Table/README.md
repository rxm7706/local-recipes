A `.table` is a data table with a themed header and row rules that fade at their ends.

- Use a plain `<table class="table">` with `<thead>` and `<tbody>`; you provide the rows. Cells are 14px, padded `space-2`, left-aligned; keep numeric columns right-aligned with a local rule when you need one.
- Header cells are 11px capitals in the body face at 60% of `color-text`. Rows are separated by a whisper of the text color: a 1px rule at 8% (16% under the header) painted per row, fading to transparent over 48px at each end; hover adds a 4% tint.
- Status cells reuse the tags (`.tag-accent`, `.tag-outline`, `.tag-neutral`); secondary cells take `.text-muted` (55% of `color-text`).
