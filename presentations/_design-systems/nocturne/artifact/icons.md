# Icons

Phosphor — inline SVG on currentColor.

Use Phosphor (https://phosphoricons.com) throughout. Inline the SVG and leave `stroke`/`fill` on `currentColor` so icons take their color from the text around them.

The specimen shows twelve at 20px: sparkle, layers, circle, arrow, search, settings, user, heart, bell, calendar, image, folder. Inline, they are 256 × 256 paths drawn with `fill="currentColor"`: 14px inside a button label, 16px in an icon button, 13px in a card meta row or a segmented option.

`assets/Icons/` holds the same twelve as single-ink files for use through `<img>`, which cannot inherit `currentColor`: each is filled `#e9e9ed` (`color-text`). Inline the path when the icon must follow the text color.
