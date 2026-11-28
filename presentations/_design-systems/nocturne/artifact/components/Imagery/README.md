`.lighten` is the image wrapper: it sets `mix-blend-mode: lighten` on a transparent background so a photograph blends into whatever the page paints behind it.

- Every content photograph goes through it — wrap the `<img>` (hero and inline images alike) and never place a raw, untreated image. Anything darker than the backdrop falls away, so on a dark page a black photo background disappears entirely; prefer photographs shot on dark or black backgrounds.
- You provide the image and its alt text. Set a caption in `<figcaption>` (11px at 55% of `color-text`); round the image with `radius-md` if it sits in a frame.
- The reference photograph is `assets/Imagery/photo.jpg`.
