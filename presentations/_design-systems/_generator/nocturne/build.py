import re, sys, os
MIR = sys.argv[1]; P = sys.argv[2]
PHOTO = '/_blob/68800d3ee1c9c46829cd2bc79a63ac4e'

# ---- bundle.css: styles.css without its :root token block (those values live in tokens.json) ----
css = open(f'{MIR}/styles.css', encoding='utf-8').read()
imp = re.search(r"@import url\('[^']+'\);", css).group(0)
body = css[css.index('body {'):]          # everything after the :root block
head = "/* Nocturne — component classes. Every value comes from tokens.css (generated from tokens.json): var(--color-*), var(--font-*), var(--space-*), var(--radius-*), var(--shadow-*). */\n"
open(f'{P}/components/bundle.css', 'w', encoding='utf-8').write(head + imp + "\n\n" + body)

# ---- previews: the mirror pages' own markup, in the preview contract ----
GF = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" />'
cards = {
 'Buttons':    ('components/buttons.html',    'Components', 460, 'Outlined primary actions; tags tint from the ramps'),
 'Cards':      ('components/cards.html',      'Components', 420, 'Surface-filled cards with a kicker, title, body and meta row'),
 'Dialog':     ('components/dialog.html',     'Components', 460, 'A modal surface at the top elevation, shown here inside a static frame'),
 'Forms':      ('components/forms.html',      'Components', 520, 'Text inputs, a segmented control and radios — native elements, themed states'),
 'Navigation': ('components/navigation.html', 'Components', 420, 'A header bar over a left page opening'),
 'Table':      ('components/table.html',      'Components', 420, 'Rows separated by a whisper of the text color; status cells reuse the tags'),
 'Imagery':    ('foundations/image.html',     'Foundations', 480, 'Lighten — photographs blend into the page: dark values fall away, light ones print.'),
}
for comp, (path, group, h, sub) in cards.items():
    s = open(f'{MIR}/{path}', encoding='utf-8').read()
    s = re.sub(r'^<!-- @dsCard[^\n]*-->\n', '', s)
    s = s.replace('<link rel="stylesheet" href="../styles.css" />', GF)
    s = s.replace('src="../assets/photo.jpg"', f'src="{PHOTO}"')
    s = s.replace('everything visual comes from ../styles.css.', 'everything visual comes from tokens.css and bundle.css.')
    s = s.replace('styled only by styles.css', 'styled only by the system stylesheets')
    marker = f'<!-- @dsCard group="{group}" height={h} subtitle="{sub}" -->\n'
    os.makedirs(f'{P}/components/{comp}', exist_ok=True)
    open(f'{P}/components/{comp}/preview.html', 'w', encoding='utf-8').write(marker + s)
    print(comp, len(s))
