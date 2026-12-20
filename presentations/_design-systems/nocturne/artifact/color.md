# Color

Color roles and the tonal ramps (mono scheme — one accent voice).

## Roles

| Role | Token | Value |
| --- | --- | --- |
| bg | `color-bg` | #161826 |
| surface | `color-surface` | #232532 |
| text | `color-text` | #e9e9ed |
| accent | `color-accent` | #9184d9 |

`color-divider` is the text colour at 16% opacity — the hairline for control outlines and the fading rule. `color-section`, `color-section-glow` and `color-section-ghost` (#262a60, #353b80, #4c5397) are the deck and landing presence grounds, not interface colors.

## Tonal ramps — 100 (light) to 900 (dark)

Two ramps are shown: Neutral (`color-neutral-100` … `color-neutral-900`) and Accent (`color-accent-100` … `color-accent-900`). The `color-accent-2-*` ramp is the machine-derived stand-in of the mono scheme and stays unshown.

## Usage

On this dark ground the ground-side of each ramp is the dark end: dark steps (700–900) make tinted fills, hovers and subtle borders; 500 is each role's base; light steps (100–300) carry text on those tints. In your own pages reach for a ramp step before reaching for `color-mix()` (the component layer uses `color-mix()` internally for its hover tints).

## Pairs that carry text

Measured contrast, WCAG 2:

| Text | Ground | Ratio |
| --- | --- | --- |
| `color-text` | `color-bg` | 14.5:1 |
| `color-text` | `color-surface` | 12.6:1 |
| `color-accent` | `color-bg` | 5.5:1 |
| `color-accent` | `color-surface` | 4.7:1 |
| `color-accent-300` | `color-bg` | 11.7:1 |
| `color-accent-100` | `color-accent-800` (.tag-accent) | 9.4:1 |
| `color-neutral-100` | `color-neutral-800` (.tag-neutral) | 9.2:1 |
| `color-text` | `color-section` | 11.0:1 |

Two source pairs sit under their floors and are kept exact: `color-divider` as a control outline measures about 1.5:1 on `color-bg` and `color-surface` (below 3:1), and `.card-meta` text, at 50% of `color-text` on `color-surface`, measures 4.3:1 (below 4.5:1).
