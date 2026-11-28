# Deck-stage tokens

Three JSON shapes, one contract for the deck.

| File                 | Source of truth        | Shape matches                    | Written by                        |
|----------------------|------------------------|----------------------------------|-----------------------------------|
| `tokens.pptx.json`   | A `.potx` file         | OOXML `a:theme` (12 colors + 2 fonts) | `scripts/potx-to-tokens.py`       |
| `tokens.figma.json`  | A Figma UI kit         | Figma Variables v1 (collections + modes) | `scripts/figma-variables-to-tokens.mjs` |
| `tokens.json`        | Merged, deck-consumable | Flat `{ "--css-var-name": "value" }`     | `scripts/merge-tokens.mjs` OR hand-written |

The deck reads only **`tokens.json`**. The PPTX/Figma shapes stay separate on disk — they're inputs to the merge step, not things `deck-stage` parses directly. That keeps concerns clean: PowerPoint-idiomatic keys (`accent1`, `bg1`, `majorFont`) in one file, Figma-idiomatic collections in another, CSS-idiomatic custom-property names in the third.

## How the deck consumes tokens

```html
<!-- External file: -->
<deck-stage tokens="tokens/tokens.json" width="1920" height="1080">
  <section>...</section>
</deck-stage>

<!-- Inline overrides (stacks on top of `tokens`): -->
<deck-stage tokens="tokens/tokens.json"
            tokens-inline='{"--accent":"#D97757"}'>

<!-- Per-token attributes (highest priority, quick hacks): -->
<deck-stage tokens="tokens/tokens.json"
            data-token-accent="#D97757"
            data-token-bg="#0E1116">
```

Precedence: per-token attrs > `tokens-inline` > `tokens` file > existing CSS in the deck (unchanged defaults).

## Workflows

### "I have a .potx, I want the deck themed from it"
```sh
python scripts/potx-to-tokens.py  brand.potx  > tokens/tokens.pptx.json
node   scripts/merge-tokens.mjs   tokens/tokens.pptx.json  > tokens/tokens.json
```

### "I have a Figma kit with Variables exported as JSON"
```sh
node scripts/figma-variables-to-tokens.mjs  variables-export.json  > tokens/tokens.figma.json
node scripts/merge-tokens.mjs               tokens/tokens.figma.json  > tokens/tokens.json
```

### "I have both — PPT wins for colors, Figma wins for extras"
```sh
node scripts/merge-tokens.mjs  tokens/tokens.pptx.json  tokens/tokens.figma.json  > tokens/tokens.json
# Later sources override earlier ones per key. Keep PPT first if you want Figma to win.
```

### "Round-trip: tokens → .potx / → Figma"
```sh
python scripts/tokens-to-potx.py             tokens/tokens.json  brand-out.potx
node   scripts/tokens-to-figma-variables.mjs tokens/tokens.json  > figma-import.json
```

## Token contract (what `tokens.json` keys mean)

Flat map of CSS custom properties. The deck CSS already uses these names, so no CSS changes are needed to consume a new theme.

| Key              | Role                            | Default (current Sentinel)              |
|------------------|---------------------------------|-----------------------------------------|
| `--ink`          | Primary foreground text         | `#0E1116`                               |
| `--ink2`         | Secondary foreground text       | `#2A2F3A`                               |
| `--muted`        | Tertiary / meta text            | `#6B7380`                               |
| `--line`         | Primary divider / border        | `#D9DDE3`                               |
| `--line2`        | Soft divider                    | `#EAEDF1`                               |
| `--bg`           | Slide canvas background         | `#FAFAF7`                               |
| `--paper`        | Card / surface background       | `#FFFFFF`                               |
| `--accent`       | Brand accent                    | `#D97757`                               |
| `--accent-soft`  | Accent wash / tag fill          | `#F4E3D9`                               |
| `--green`        | Positive / healthy              | `#3F7D5B`                               |
| `--red`          | Negative / danger               | `#B14A3C`                               |
| `--amber`        | Warning                         | `#C88A2C`                               |
| `--font-sans`    | Body type stack                 | `"Inter", -apple-system, ...`           |
| `--font-serif`   | Display type stack              | `"Fraunces", Georgia, serif`            |
| `--mono`         | Code / tabular type stack       | `ui-monospace, "SF Mono", Menlo, ...`   |

Keys your deck doesn't recognize are still applied as CSS custom properties on the `<deck-stage>` host — safe to ship extras.
