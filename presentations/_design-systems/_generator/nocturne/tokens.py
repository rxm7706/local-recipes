import json, re, sys
SRC = sys.argv[1]; OUT = sys.argv[2]
css = open(SRC, encoding='utf-8').read()
root = re.search(r':root \{(.*?)\n\}', css, re.S).group(1)
vals = dict(re.findall(r'--([a-z0-9-]+):\s*([^;]+);', root))
# exact source values; divider is a color-mix of text at 16% over transparent == rgba(233,233,237,0.16)
assert vals['color-divider'].startswith('color-mix(in srgb, #e9e9ed 16%')
vals['color-divider'] = 'rgba(233, 233, 237, 0.16)'

def v(n): return vals[n].strip()

color = []
def c(name, usage): color.append({"name": name, "value": {"dark": v(name)}, "usage": usage})

c('color-bg', "Page ground: the near-neutral blue-grey every page and surface sits on (the body background). color-text reads on it at 14.5:1 and color-accent at 5.5:1.")
c('color-surface', "Fill for cards, inputs and the dialog, one step above color-bg. color-text reads on it at 12.6:1, color-accent at 4.7:1.")
c('color-text', "Body and heading text on color-bg and color-surface (14.5:1 and 12.6:1). Muted copy is this colour at reduced opacity in the component layer (55% for .text-muted, 70% for field labels), never a separate grey.")
c('color-accent', "The one accent, a blurple: outline and text of the primary button, links, card kickers, the 2px focus ring and the selection tint — a line and a glow, never a flood. Measures 5.5:1 on color-bg and 4.7:1 on color-surface: for icons, large text and interface chrome; for paragraph-size text in the accent use color-accent-300.")
c('color-accent-2', "Machine-derived stand-in for a second accent. This is a mono scheme, so treat it as the same role as color-accent; it is kept only so the color-accent-2 ramp and .tag-accent-2 resolve.")
c('color-divider', "Hairlines, control outlines and the fading rule (.hr): the text colour at 16% opacity. A decorative rule, not a control boundary — it measures about 1.5:1 on color-bg and color-surface, below the 3:1 floor for an input or radio outline; kept exact, and inputs strengthen their border on hover (text at 45%) and focus (color-accent).")

neutral_use = {
 100: "Lightest neutral: text on color-neutral-800 fills (the .tag-neutral label, 9.2:1).",
 200: "Light neutral step: text on dark tinted fills and pressed states.",
 300: "Light neutral step: text on dark tinted fills and pressed states.",
 400: "Neutral for muted text on color-bg (8.7:1).",
 500: "The neutral role's base; the edge colour of --shadow-lg. Muted text on color-bg (6.1:1) and color-surface (5.3:1).",
 600: "Quiet neutral for subtle marks; 4.1:1 on color-bg, so large text and chrome only.",
 700: "Dark neutral step: subtle borders and hover fills; the edge colour of --shadow-md.",
 800: "Dark neutral for tinted fills: the .tag-neutral background; the edge colour of --shadow-sm.",
 900: "Darkest neutral: the dialog scrim (.dialog-backdrop paints it at 50%).",
}
for n in range(100, 1000, 100): c(f'color-neutral-{n}', neutral_use[n])

accent_use = {
 100: "Lightest accent: text on color-accent-800 fills (the .tag-accent label, 9.4:1).",
 200: "Light accent step: text on dark accent tints and pressed states.",
 300: "Paragraph-size text in the accent on color-bg (11.7:1) and color-surface (10.1:1), where color-accent itself is not meant for body copy.",
 400: "Pressed state for accent controls on a dark ground — one step past the base (8.6:1 on color-bg).",
 500: "The accent ramp's base step (the pinned color-accent #9184d9 is the system's accent; this step is the generated ramp's own 500).",
 600: "Pressed state for accent controls on a light ground; not used on this dark ground.",
 700: "Dark accent step: tinted fills, hovers and subtle borders.",
 800: "Tinted fills: the .tag-accent background.",
 900: "Deepest accent tint; the faint lit bloom on the deck and landing grounds (at 75% over color-bg).",
}
for n in range(100, 1000, 100): c(f'color-accent-{n}', accent_use[n])

accent2_use = {
 100: "Lightest accent-2 step: text on color-accent-2-800 fills (the .tag-accent-2 label, 9.3:1).",
 200: "Light accent-2 step; mirrors color-accent-200 in this mono scheme.",
 300: "Light accent-2 step; mirrors color-accent-300 in this mono scheme.",
 400: "Accent-2 step 400; a machine-derived stand-in for the accent ramp.",
 500: "Accent-2 base step; a machine-derived stand-in for the accent ramp.",
 600: "Accent-2 step 600; a machine-derived stand-in for the accent ramp.",
 700: "Dark accent-2 step; a machine-derived stand-in for the accent ramp.",
 800: "Tinted fills: the .tag-accent-2 background.",
 900: "Deepest accent-2 tint; a machine-derived stand-in for the accent ramp.",
}
for n in range(100, 1000, 100): c(f'color-accent-2-{n}', accent2_use[n])

c('color-section', "Saturated deep-indigo ground for deck section dividers and the landing template's stat band — saturation as presence at slide and page scale. Not an interface colour; never a flood elsewhere. color-text reads on it at 11.0:1; color-accent only 4.1:1, so large text and marks.")
c('color-section-glow', "Lighter bloom of the section hue, laid over color-section.")
c('color-section-ghost', "Ghost tint of the section hue, for oversized marks and numerals over color-section (color-text reads on it at 5.8:1).")

spacing = [
 ("space-1", "Tightest gap: the ghost button's side padding and the figcaption offset."),
 ("space-2", "Button vertical padding, gaps inside cards and between dialog actions, table cell padding, the margin under a heading."),
 ("space-3", "Card padding, the gap inside a dialog, paragraph margins; button side padding is this step times 1.2."),
 ("space-4", "Header bar padding and gap, dialog padding, the vertical margin of a rule (.hr)."),
 ("space-6", "A larger step for gaps between groups; no component class uses it, the component specimens take it as their top padding."),
 ("space-8", "The largest step; no component class uses it, the component specimens take it as their bottom padding."),
]
spacing_t = [{"name": n, "value": v(n), "usage": u} for n, u in spacing]
radius = [
 ("radius-sm", "Smallest step: small bars and swatches. No component class uses it directly; the specimens set swatches, spacing bars and code blocks in it."),
 ("radius-md", "Buttons, inputs, the segmented control and cards; tags use three quarters of it."),
 ("radius-lg", "The dialog surface."),
]
radius_t = [{"name": n, "value": v(n), "usage": u} for n, u in radius]
shadow = [
 ("shadow-sm", ".elev-sm — a quiet lift: list rows and inputs. A 1px edge in color-neutral-800 and no blur."),
 ("shadow-md", ".elev-md — cards and popovers: a 1px edge in color-neutral-700 plus ambient darkness."),
 ("shadow-lg", ".elev-lg and the dialog — anything that floats above the page: a 1px edge in color-neutral-500 plus deeper ambient darkness."),
]
shadow_t = [{"name": n, "value": v(n), "usage": u} for n, u in shadow]

fontWeight = [{"name": "font-heading-weight", "value": v('font-heading-weight'),
  "usage": "Weight of every heading and heading-face label (.btn, .card-title, .nav-brand, .dialog-title). Never bolden headings past it: hierarchy here is size and space."}]

sampleH = "A design system in Inter"
type_ = {
 "fonts": [],
 "families": {"heading": v('font-heading'), "body": v('font-body')},
 "groups": [
  {"name": "Headings", "family": "heading",
   "note": "Inter for headings, at weight 500 (--font-heading-weight). Set automatically on h1–h6; never name a family directly.",
   "styles": [
    {"name": "h1", "fontSize": "42px", "lineHeight": "1.12", "fontWeight": 500, "letterSpacing": "-0.015em", "sample": sampleH, "usage": "Page opening, one per page."},
    {"name": "h2", "fontSize": "32px", "lineHeight": "1.12", "fontWeight": 500, "letterSpacing": "-0.015em", "sample": sampleH, "usage": "Section headings."},
    {"name": "h3", "fontSize": "25px", "lineHeight": "1.12", "fontWeight": 500, "letterSpacing": "-0.015em", "sample": sampleH, "usage": "Sub-section headings."},
    {"name": "h4", "fontSize": "20px", "lineHeight": "1.12", "fontWeight": 500, "letterSpacing": "-0.015em", "sample": sampleH, "usage": "Dialog titles and small headings."},
    {"name": "h5", "fontSize": "16px", "lineHeight": "1.12", "fontWeight": 500, "letterSpacing": "-0.015em", "sample": sampleH, "usage": "Run-in headings."},
    {"name": "h6", "fontSize": "13px", "lineHeight": "1.12", "fontWeight": 500, "letterSpacing": "0.08em", "sample": "A DESIGN SYSTEM IN INTER", "usage": "Overlines: set in capitals (text-transform: uppercase) with 0.08em tracking."},
   ]},
  {"name": "Body", "family": "body",
   "note": "Inter for body text at weight 400, 1.55 leading from the body rule. A fixed scale: density moves spacing, not sizes.",
   "styles": [
    {"name": "p-1", "fontSize": "17px", "lineHeight": "1.55", "fontWeight": 400, "sample": "Design tokens describe a look once and let every page inherit it.", "usage": "Lead paragraph."},
    {"name": "p-2", "fontSize": "15px", "lineHeight": "1.55", "fontWeight": 400, "sample": "The quick brown fox jumps over the lazy dog — body copy at the reading size.", "usage": "Body copy; the size the body rule sets."},
    {"name": "p-3", "fontSize": "13px", "lineHeight": "1.55", "fontWeight": 400, "sample": "Captions, metadata and footnotes live down here, one notch quieter than the body.", "usage": "Captions and metadata, in .text-muted."},
   ]},
  {"name": "Interface", "family": "body",
   "note": "Sizes the component layer sets on its own parts.",
   "styles": [
    {"name": "control", "fontSize": "14px", "lineHeight": "1.55", "fontWeight": 400, "sample": "Project name", "usage": "Inputs, table cells, nav links and radio labels; buttons set 14px in the heading face at weight 500."},
    {"name": "label", "fontSize": "12px", "lineHeight": "1.55", "fontWeight": 400, "sample": "Project name", "usage": "Field labels above an input (70% text)."},
    {"name": "caption", "fontSize": "11px", "lineHeight": "1.55", "fontWeight": 400, "sample": "Updated today", "usage": "Figure captions, card meta rows, tags and table header cells."},
    {"name": "kicker", "fontSize": "10px", "lineHeight": "1.55", "fontWeight": 400, "letterSpacing": "0.1em", "sample": "GETTING STARTED", "usage": "Card kickers, in capitals, in color-accent."},
   ]},
 ],
}

out = {
 "name": "Nocturne", "version": 1,
 "color": {"themes": [{"id": "dark", "name": "Dark"}],
   "note": "Nocturne is a dark system: one theme, ground #161826. Tonal ramps run 100 (light) to 900 (dark) in OKLCH on a shared lightness scale, so the same step of any ramp has the same visual weight.",
   "tokens": color},
 "type": type_,
 "spacing": {"note": "4px base × 0.70 density — dense on purpose. The scale has no space-5 or space-7. Use the variables, never raw numbers.", "tokens": spacing_t},
 "radius": {"note": "Soft 8px radii, baked into the scale.", "tokens": radius_t},
 "shadow": {"note": "On a dark ground elevation is an edge plus ambient darkness: a 1px hairline in a neutral step, then black shade at md and lg. Do not stack heavy shadows.", "tokens": shadow_t},
 "fontWeight": {"tokens": fontWeight},
}
# validations
names = [t['name'] for fam in ('color','spacing','radius','shadow','fontWeight') for t in out[fam]['tokens']]
assert len(names) == len(set(names)), 'duplicate token names'
nm = re.compile(r'^[A-Za-z0-9][A-Za-z0-9_.-]{0,63}$')
assert all(nm.match(n) for n in names)
for t in color: assert re.match(r'^(#[0-9a-f]{6}|rgba\([0-9., ]+\))$', t['value']['dark']), t
json.dump(out, open(OUT, 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
print({k: len(out[k]['tokens']) for k in ('color','spacing','radius','shadow','fontWeight')}, 'styles', sum(len(g['styles']) for g in type_['groups']))
