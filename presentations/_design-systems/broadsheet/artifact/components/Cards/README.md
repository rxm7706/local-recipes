# Cards

Surface-filled content cards with a kicker, a title, body copy and a meta row; `.elev-sm/md/lg` add elevation. The one boxed component: reserve `.card` for genuinely discrete items such as listings, never for layout.

Build a card from `.card` holding, in order, `.card-kicker` (uppercase, accent), `.card-title`, `.card-body` and `.card-meta` (a row that takes a small Phosphor SVG and a line of text). The fill is `--color-surface`, the corner `--radius-md`, the padding `--space-3`. Add `.elev-sm`, `.elev-md` or `.elev-lg` for the three shadow steps: sm is a quiet lift for list rows and inputs, md is where cards and popovers sit, lg is for dialogs.

You supply the text of each part; leave out any part you don't need. Do not use a card to structure a page — the page is an open broadsheet, and sections are separated with whitespace, not boxes.
