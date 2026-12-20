import json, sys
out = sys.argv[1]
c = []
def t(name, value, usage): c.append({"name": name, "value": value, "usage": usage})
t("color-bg", "#f3f2f2", "The light ground: page background (`body`), the inner ring of a checked `.radio` dot, and the label on a `color-accent` fill (`.btn-primary`, a checked `.seg-opt`).")
t("color-surface", "#eae9e9", "Filled surfaces on the ground: `.card`, `.dialog` and `.input` fields.")
t("color-text", "#201e1d", "Ink: all text and icons, on `color-bg` (14.86:1) and `color-surface` (13.70:1). Muted text is this ink at 55-70% via `color-mix()` in the component layer.")
t("color-accent", "#ec3013", "The single accent: the primary action fill, links, the `:focus-visible` ring, checked radios and segments, `.card-kicker` and `.tag-outline`. It measures 3.76:1 on `color-bg` and 3.47:1 on `color-surface` — enough for icons, large text and interface chrome, not for body copy; set paragraph-size accent text in `color-accent-700`. The `color-bg` label on this fill (`.btn-primary`, 14px) is also 3.76:1, under 4.5:1 — kept exact from the source.")
t("color-accent-2", "#e15b47", "Machine-derived stand-in for a second accent — this is a mono scheme, so no second accent was chosen. Kept only so both sets resolve; treat it as the same role as `color-accent`.")
t("color-divider", "#201e1d66", "Strong 2px rules between major sections (`.hr`, the `.nav` bottom edge, table headers), 1px table row rules, and the borders of `.input`, `.seg`, `.radio` dots and `.btn-secondary`. `color-text` at 40% alpha (the source writes it `color-mix(in srgb, #201e1d 40%, transparent)`). As a control border it measures 2.4:1 on `color-bg` and `color-surface`, under 3:1 — kept exact from the source.")
neutral = {
 100: ("#f8f4f4", "Lightest neutral tint: the `.tag-neutral` fill."),
 200: ("#eae7e7", "Light neutral tint for tinted fills and hovers."),
 300: ("#d7d3d3", "Light neutral for subtle borders and tinted fills."),
 400: ("#bab6b6", "Mid-light neutral step."),
 500: ("#9b9797", "The neutral role's base step."),
 600: ("#7d7979", "Mid-dark neutral step."),
 700: ("#605d5d", "Dark neutral: secondary text on `color-bg` (5.83:1) and `color-surface` (5.38:1)."),
 800: ("#444141", "Text on neutral tints: the `.tag-neutral` label (9.26:1 on `color-neutral-100`)."),
 900: ("#2d2b2b", "Darkest neutral: the ink the shadows are tinted with and the 50% `.dialog-backdrop` scrim."),
}
for k,(v,u) in neutral.items(): t(f"color-neutral-{k}", v, u)
accent = {
 100: ("#fff2ef", "Lightest accent tint: the `.tag-accent` fill."),
 200: ("#ffe0d9", "Light accent tint for tinted fills and hovers."),
 300: ("#ffc4b8", "Light accent for subtle borders and tinted fills."),
 400: ("#ff9783", "The pressed step on a dark ground (one step past the base)."),
 500: ("#ff563c", "The accent ramp's base step."),
 600: ("#dd2b0f", "Hover on a light ground: `.btn-primary:hover`."),
 700: ("#ae1800", "Pressed on a light ground (`.btn-primary:active`), and paragraph-size accent text on `color-bg` (6.41:1) and `color-surface` (5.91:1)."),
 800: ("#7c1405", "Text on accent tints: the `.tag-accent` label (9.80:1 on `color-accent-100`)."),
 900: ("#4d170e", "Darkest accent step, for text on tinted fills."),
}
for k,(v,u) in accent.items(): t(f"color-accent-{k}", v, u)
acc2 = {
 100: ("#fff2ef", "Stand-in second-accent tint: the `.tag-accent-2` fill (reads the same as `color-accent-100`)."),
 200: ("#ffe0da", "Stand-in second-accent ramp step; treat as the accent role."),
 300: ("#ffc4b9", "Stand-in second-accent ramp step; treat as the accent role."),
 400: ("#ff9784", "Stand-in second-accent ramp step; treat as the accent role."),
 500: ("#ef6853", "Stand-in second-accent base step; treat as the accent role."),
 600: ("#c94b39", "Stand-in second-accent ramp step; treat as the accent role."),
 700: ("#9e3526", "Stand-in second-accent ramp step; treat as the accent role."),
 800: ("#71261b", "Stand-in second-accent text step: the `.tag-accent-2` label (9.62:1 on `color-accent-2-100`)."),
 900: ("#471d16", "Stand-in second-accent ramp step; treat as the accent role."),
}
for k,(v,u) in acc2.items(): t(f"color-accent-2-{k}", v, u)

H = "A design system in Archivo"
heads = [("h1","42px","Page titles (`h1`, H1 · 42)."),("h2","32px","Section headings (`h2`, H2 · 32)."),("h3","25px","Sub-section headings (`h3`, H3 · 25)."),("h4","20px","Minor headings (`h4`, H4 · 20); the dialog title is set at this size."),("h5","16px","Small headings (`h5`, H5 · 16)."),("h6","13px","Overlines (`h6`, H6 · 13): tracked 0.08em and set uppercase.")]
hstyles = []
for n,s,u in heads:
    st = {"name": n, "fontSize": s, "lineHeight": 1.12, "fontWeight": 800, "letterSpacing": "0.08em" if n=="h6" else "-0.015em", "sample": H, "usage": u}
    hstyles.append(st)
body = [
 {"name":"p-1","fontSize":"17px","lineHeight":1.55,"fontWeight":400,"sample":"Design tokens describe a look once and let every page inherit it.","usage":"Lead paragraphs (P1 · 17)."},
 {"name":"p-2","fontSize":"15px","lineHeight":1.55,"fontWeight":400,"sample":"The quick brown fox jumps over the lazy dog — body copy at the reading size, where the pairing either sings or doesn't.","usage":"Body copy at the reading size (P2 · 15): the `body` default."},
 {"name":"p-3","fontSize":"13px","lineHeight":1.55,"fontWeight":400,"sample":"Captions, metadata and footnotes live down here, one notch quieter than the body.","usage":"Captions, metadata and footnotes (P3 · 13), one notch quieter than the body, usually in `.text-muted`."},
]
tokens = {
 "name": "Modernist",
 "version": 1,
 "color": {"themes": [{"id": "light", "name": "Light"}], "tokens": c},
 "type": {
  "fonts": [],
  "families": {"heading": "\"Archivo\", system-ui, sans-serif", "body": "\"Archivo\", system-ui, sans-serif"},
  "groups": [
   {"name": "Headings", "family": "heading", "note": "Archivo for headings at `--font-heading-weight` (800), line-height 1.12, tracked -0.015em; a fixed scale — density moves spacing, not sizes. Loaded from Google Fonts (Archivo 400, 600, 800).", "styles": hstyles},
   {"name": "Body", "family": "body", "note": "Archivo for body text at 400, line-height 1.55; 15px is the reading size.", "styles": body},
  ],
 },
 "spacing": {"note": "Spacing — 4px × 1.00 density.", "tokens": [
  {"name":"space-1","value":"4px","usage":"Hairline gaps: caption above-margin, the ghost button's inline padding, stacked radio rows."},
  {"name":"space-2","value":"8px","usage":"Inside controls and cells: button block padding, card gap, table cell padding, dialog action gap, heading bottom margin."},
  {"name":"space-3","value":"12px","usage":"Between related rows: paragraph spacing, card padding, nav block padding, dialog gap; button inline padding is `space-3` × 1.2."},
  {"name":"space-4","value":"16px","usage":"Section gutters: nav gap and inline padding, dialog padding, the margin around an `.hr` rule."},
  {"name":"space-6","value":"24px","usage":"Between sections and around page openings."},
  {"name":"space-8","value":"32px","usage":"The widest step: the foot of a page or section."},
 ]},
 "radius": {"note": "Do not round a corner anywhere — `--radius-md` is 0 on purpose.", "tokens": [
  {"name":"radius-sm","value":"0px","usage":"Small fills: swatches, code blocks. Zero by design."},
  {"name":"radius-md","value":"0px","usage":"Buttons, inputs, cards, the segmented control and (× 0.75) tags. Zero by design."},
  {"name":"radius-lg","value":"0px","usage":"The dialog surface. Zero by design."},
 ]},
 "shadow": {"note": "Elevation derived from the ground: soft ink-tinted shadows (`color-neutral-900`) on the light theme. The source writes each colour as `color-mix(in srgb, #2d2b2b N%, transparent)`; the values here are the same colours as rgba().", "tokens": [
  {"name":"shadow-sm","value":"0 1px 2px rgba(45, 43, 43, 0.14)","usage":"Quiet lift — list rows, inputs (`.elev-sm`)."},
  {"name":"shadow-md","value":"0 3px 10px rgba(45, 43, 43, 0.16)","usage":"Cards and popovers sit here (`.elev-md`)."},
  {"name":"shadow-lg","value":"0 12px 32px rgba(45, 43, 43, 0.22)","usage":"Dialogs float above everything (`.elev-lg`, `.dialog`)."},
 ]},
 "fontWeight": {"note": "The heading weight, read by every heading and display-grade label.", "tokens": [
  {"name":"font-heading-weight","value":"800","usage":"Weight of headings, button labels, card and dialog titles and the nav brand (`var(--font-heading-weight)`)."},
 ]},
}
json.dump(tokens, open(out, "w"), ensure_ascii=False, indent=2)
print(len(c), "colors;", sum(len(g["styles"]) for g in tokens["type"]["groups"]), "type styles")
