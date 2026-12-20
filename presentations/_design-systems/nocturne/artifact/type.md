# Typography

Inter over Inter — a fixed scale; density moves spacing, not sizes.

Inter is a hosted Google face (weights 400, 500, 600, 700): `components/bundle.css` imports it and no font file ships. The families are `--font-heading` and `--font-body`; the heading weight is `--font-heading-weight` (500).

## Headings — Inter

| Style | Size |
| --- | --- |
| H1 | 42 |
| H2 | 32 |
| H3 | 25 |
| H4 | 20 |
| H5 | 16 |
| H6 | 13 |

All at weight 500, 1.12 leading and −0.015em tracking; H6 is set in capitals at 0.08em.

## Body — Inter

| Style | Size |
| --- | --- |
| P1 | 17 |
| P2 | 15 |
| P3 | 13 (muted) |

Body copy sits at 1.55 leading and weight 400.

## Usage

Headings take `var(--font-heading)` at `var(--font-heading-weight)` automatically; body copy inherits `var(--font-body)`. Never name a font family directly.
