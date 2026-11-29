# Imagery

Lighten — photographs blend into the page: dark values fall away, light ones print.

## Image treatment

Every content photograph goes through the `.lighten` wrapper — never place a raw, untreated image. `.lighten` sets `mix-blend-mode: lighten` on a transparent background: anything darker than the backdrop falls away, so on a dark page a black photo background disappears entirely. Prefer photographs shot on dark or black backgrounds.

The reference photograph is `assets/Imagery/photo.jpg`; the Imagery preview sets it in a `.lighten` frame with a `figcaption`.
