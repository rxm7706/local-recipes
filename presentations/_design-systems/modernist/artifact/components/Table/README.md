# Table

Row rules from the divider token; status cells reuse the tags.

Header cells are small caps of the body face; rows take a faint hover tint. Keep numeric columns right-aligned with a local rule when you need one.

## Classes

- `.table` — on a native `<table>`: full width, collapsed borders, 14px.
- `th` — 11px uppercase, tracked 0.08em, at 60% ink, over a strong 2px `color-divider` rule.
- `td` — `space-2` padding over a 1px `color-divider` rule.
- Status cells hold a `.tag` (`.tag-accent`, `.tag-outline`, `.tag-neutral`); quiet cells take `.text-muted`.

## What you supply

A `<table class="table">` with a `<thead>` and a `<tbody>`.

## Notes

- The header ink (60%) measures 4.23:1 and `.text-muted` (55%) 3.66:1 on `color-bg`, under 4.5:1 — kept exact from the source.
