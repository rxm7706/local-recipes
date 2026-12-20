# Imagery

Process plates — photographs print as misregistered separations; interface imagery is screened like newsprint.

## Image treatment

Wrap any interface image in `<div class="halftone"><img …></div>` and it takes the simpler dot screen.

```html
<div class="halftone">
  <img src="…" alt="…" />
</div>
```

The system's own reference photographs are in the Imagery asset group.

## Usage

Content photographs print as their four misregistered process plates with `.cmyk` — one swappable image in a `.print` wrapper; the filter defs ship in `components/bundle.js` (the system's `print-plates.js`, inlined — a page that links the stylesheets directly adds that one script tag beside them). Interface imagery can take the simpler `.halftone` dot screen. Never place a raw, untreated image.
