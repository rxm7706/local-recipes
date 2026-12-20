# Foundations

Color, type, spacing, radius and shadow values live in `tokens.json` and show in this system's Colors, Typography and Spacing views; the guidance for each follows. Icons and imagery have their own previews (`components/Icons/preview.html`, `components/Imagery/preview.html`).

## Color

Role colors and the tonal ramps (mono scheme — one accent voice): `--color-bg`, `--color-surface`, `--color-text` and `--color-accent`, then the Neutral and Accent ramps from 100 (light) to 900 (dark).

Light steps (100–300) make tinted fills, hovers and subtle borders; 500 is each role's base; dark steps (700–900) are for text on tints and for pressed states. In your own pages reach for a ramp step before reaching for `color-mix()` (the component layer uses `color-mix()` internally for its hover tints).

## Typography

Archivo over Archivo — a fixed scale; density moves spacing, not sizes.

| Step | Size | Style |
| --- | --- | --- |
| H1 | 42 | `h1` |
| H2 | 32 | `h2` |
| H3 | 25 | `h3` |
| H4 | 20 | `h4` |
| H5 | 16 | `h5` |
| H6 | 13 | `h6` |
| P1 | 17 | `p-1` |
| P2 | 15 | `p-2` |
| P3 | 13 | `p-3` |

Headings take `var(--font-heading)` at `var(--font-heading-weight)` automatically; body copy inherits `var(--font-body)`. Never name a font family directly.

## Spacing & elevation

A 1.00× spacing scale, 0px radius, and three shadow levels tuned to the light ground.

- Spacing — 4px × 1.00 density: `--space-1` 4px, `--space-2` 8px, `--space-3` 12px, `--space-4` 16px, `--space-6` 24px, `--space-8` 32px.
- Radius: `--radius-sm`, `--radius-md` and `--radius-lg` are all 0px.
- Elevation: `.elev-sm`, `.elev-md`, `.elev-lg` on `--shadow-sm/md/lg`.
- Rules: strong 2px rules (`.hr`, `var(--color-divider)`) separate major sections.
