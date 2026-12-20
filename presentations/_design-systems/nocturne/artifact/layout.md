# Spacing & elevation

A 0.70× spacing scale, 8px radius, and three shadow levels tuned to the dark ground.

## Spacing — 4px × 0.70 density

| Token | Value |
| --- | --- |
| `space-1` | 2.8px |
| `space-2` | 5.6px |
| `space-3` | 8.4px |
| `space-4` | 11.2px |
| `space-6` | 16.8px |
| `space-8` | 22.4px |

## Radius

`radius-sm` 4px, `radius-md` 8px, `radius-lg` 14px.

## Elevation

`shadow-sm` (`.elev-sm`), `shadow-md` (`.elev-md`) and `shadow-lg` (`.elev-lg`): quiet lift for list rows and inputs; cards and popovers; dialogs float above everything. On a dark ground elevation is an edge plus ambient darkness.

## Rules

This system has no dividers: separate sections with whitespace from the spacing scale, not with rules or boxes. Where a rule is unavoidable, `.hr` draws a 1px rule in `color-divider` that fades to transparent over the last 48px at each end, never stopping cleanly; short accent marks stay solid, and box outlines and in-control separators stay solid too.
