Broadsheet is newsprint set for the web: near-black Source Serif 4 on paper white, with the process accents — cyan and magenta, completed by a print yellow in the press treatments — used small and deliberately, like spot color. Page structure uses no boxes and no dividers between sections; hierarchy comes from the serif scale and from negative space alone. The one place rules print is as front-page furniture — the landing's thick-thin head pair around its dateline rail, in full-strength ink. Images print as their own misregistered process plates (interface imagery can take the simpler halftone dot screen).

## How to use this

- Load the system's two stylesheets from every page — the generated `tokens.css` (every variable) and `components/bundle.css` (the base type, the print treatments and the component classes below) — and take every color, font, spacing, radius and shadow from the variables (`var(--color-*)`, `var(--font-*)`, `var(--space-*)`, `var(--radius-*)`, `var(--shadow-*)`). Never hard-code a hex, a font name or a px value the tokens already carry. Source Serif 4 is a hosted Google face: `bundle.css` imports it, so no font file is needed.
- Build with the classes below rather than inventing parallel ones; each component's `preview.html` is plain HTML, so view source and copy the markup.
- The whole system was derived from `theme.json`. To change the look, edit the tokens in `tokens.json` — every page, the cover and this guide read from them — and keep `theme.json` and the written guidance in step so they don't drift from what the CSS actually does.

## Direction

Left-aligned, asymmetric layouts. Flush-left headings; content hugs the left edge with whitespace on the right. Photographs take the print treatments: `.cmyk` prints an image as its four misregistered process plates (the showcase treatment — decks use it throughout), and `.halftone` is the simpler newsprint dot-screen for interface imagery. In decks, section dividers are the press sheet's proof margin — the page stays paper (this system shows no dark surfaces) and the break is carried by press furniture: a field of misregistered process halftone screens off the right of the sheet, the `.cmyk-num` plate numeral, the ten-step black-and-white wedge, the eight-patch color scale and a star target. Most slides anchor their first ink to one shared top-left spot, and true registration targets sit at the sheet edges.

## Color

A light ground (`--color-bg` #f3f2f2) with `--color-text` #201e1d and two accents — `--color-accent` #0088b0 and `--color-accent-2` #d6006c. Each role carries a 100–900 tonal ramp (`--color-neutral-100` … `--color-accent-2-900`) generated in OKLCH on a shared perceptual lightness scale, so the same step of any ramp has the same visual weight. Use the light steps (100–300) for tinted fills, hovers and subtle borders, 500 as the role's base, and the dark steps (700–900) for text on tinted fills and for pressed states; prefer ramp steps over ad-hoc `color-mix()`. For elevation use `--shadow-sm/md/lg` (already tuned to the ground) rather than ad-hoc box-shadows.

## Type

Source Serif 4 for headings over Source Serif 4 for body text, loaded as `--font-heading` / `--font-body`, with the true italic loaded at the body weight — pull quotes and emphasis take the serif's italic voice, never a synthesized oblique. Density 1.25× and radius 2px are already baked into the `--space-*` / `--radius-*` scales — use the variables, not raw numbers.

## Icons

Use Phosphor icons (https://phosphoricons.com), in the duotone weight throughout. The twelve in the Icons asset group are the set the system's own pages use.

## Interaction states

Interactive states are themed, never browser defaults: give every interactive element a `:hover` tint and a pressed state from the accent ramp (one step past the base — `--color-accent-600` on a light ground, `--color-accent-400` on a dark one, or a `color-mix()` tint for outlined/ghost variants), and style keyboard focus with `:focus-visible { outline: 2px solid var(--color-accent); outline-offset: 2px; }` — never leave the default blue focus ring.

## Components

| Class | What it is | Shown in |
| --- | --- | --- |
| `.btn` with `.btn-primary`, `.btn-secondary`, `.btn-ghost`, `.btn-icon`, `.btn-block` | Actions — the primary is a solid accent fill | components/Buttons |
| `.tag` with `.tag-accent`, `.tag-accent-2`, `.tag-neutral`, `.tag-outline` | Small labels tinted from the ramps | components/Buttons |
| `.field` + `label`, `.input`, `.radio` + `.dot`, `.seg` + `.seg-opt` | Form fields and choices on native elements — no script | components/Forms |
| `.card` with `.card-kicker`, `.card-title`, `.card-body`, `.card-meta`; `.elev-sm/md/lg` | Surface-filled content cards; elevation utilities | components/Cards |
| `.nav` + `.nav-brand` | The header bar | components/Navigation |
| `.table` | Data tables with themed header and row rules | components/Table |
| `.dialog-backdrop` + `.dialog` (+ `.dialog-title/-body/-actions`) | A modal at the top elevation | components/Dialog |
| `.hr` | A horizontal rule — present, but this system prefers whitespace; avoid it | — |
| `.cmyk` | The showcase image treatment — a photograph printed as its four misregistered process plates (decks use it throughout; the filter defs ship in `components/bundle.js`, the system's `print-plates.js` inlined — a page that links the stylesheets directly adds that one script tag beside them) | foundations/image.md |
| `.cmyk-num` | Display figures as misregistered process plates over the white of the sheet | — |
| `.halftone` | The simpler newsprint dot-screen, for interface imagery | foundations/image.md |

States are built in: hovers and pressed states come from the accent ramp, keyboard focus is the 2px accent `:focus-visible` ring, `::selection` is an accent tint, and disabled controls drop to 45% opacity. Don't restyle them per page. The accent-to-ground pair is tuned to at least 3:1 — enough for icons, large text and interface chrome, not for body copy — so for paragraph-size text in the accent use a deep ramp step (`--color-accent-700` on this ground) rather than the accent itself.

## Do

- Separate sections with whitespace, not dividers or cards.
- Set everything in the serif; let size, weight and measure do the organising.
- Use cyan for interactive elements and magenta as the rarer second spot color.
- Print photographs as their process plates with `.cmyk` (interface imagery can take the simpler `.halftone` dot screen).

## Don't

- Do not structure the page with rules, borders or boxes — the page is an open broadsheet. Reserve `.card` (the one boxed component) for genuinely discrete items such as listings, never for layout.
- Do not use both accents in the same small component.
- Do not tighten the airy spacing scale (density 1.25×).
- Do not introduce a sans-serif for UI chrome; the serif is the chrome.

## Files

- `tokens.json` — every token: the role colors and the three ramps, the type scale, the `--space-*`, `--radius-*` and `--shadow-*` scales.
- `components/bundle.css` — the base type plus the component layer. Link it after the generated `tokens.css`.
- `components/bundle.js` — the separation filter defs (`#sep-c/m/y/k` and the compound `#sep-all`) that `.cmyk` prints with, and the press driver that eases the plates into register.
- `foundations/color.md`, `type.md`, `layout.md`, `icons.md`, `image.md` — the foundations pages as sections.
- `components/Buttons`, `Forms`, `Cards`, `Navigation`, `Table`, `Dialog` — a live preview and a guide each.
- `theme.json` and `theme.md` — the parameters the system was derived from.

## Not carried

The Deck and Landing starter templates and their vendored scripts (`deck-stage.js`, `image-slot.js`, `support.js`, `ds-base.js`) were not carried into this system: they depend on the retired Claude Design runtime. The standalone `thumbnail.html` is replaced by the cover. Where this guide still mentions decks, slides or the landing, it is describing the system's direction, not files that ship here.
