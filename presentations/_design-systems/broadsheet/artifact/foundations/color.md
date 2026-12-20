# Color

Role colors and the three tonal ramps, all as CSS variables.

## Roles

`--color-bg` (the paper ground), `--color-surface`, `--color-text`, `--color-accent` (cyan) and `--color-accent-2` (magenta). `--color-divider` is the text color at 16%, for control borders and table rules.

## Tonal ramps — 100 (light) to 900 (dark)

Neutral (`--color-neutral-100` … `-900`), Accent (`--color-accent-100` … `-900`) and Accent 2 (`--color-accent-2-100` … `-900`). `--color-process-yellow` is the third process ink, for the print treatments only.

## Usage

Light steps (100–300) make tinted fills, hovers and subtle borders; 500 is each role's base; dark steps (700–900) are for text on tints and for pressed states. In your own pages reach for a ramp step before reaching for `color-mix()` (the component layer uses `color-mix()` internally for its hover tints).
