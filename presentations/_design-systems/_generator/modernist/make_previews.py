import sys, re, os
M, S = sys.argv[1], sys.argv[2]
BLOB = "/_blob/363d2b2a33ebc831b0da90d5af0572d4"
FONT = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;800&display=swap" />'
jobs = [
 ("components/buttons.html","Buttons","Components",460),
 ("components/cards.html","Cards","Components",420),
 ("components/dialog.html","Dialog","Components",460),
 ("components/forms.html","Forms","Components",520),
 ("components/navigation.html","Navigation","Components",420),
 ("components/table.html","Table","Components",420),
 ("foundations/icons.html","Icons","Foundations",420),
 ("foundations/image.html","Imagery","Foundations",480),
]
for src, comp, group, h in jobs:
    txt = open(os.path.join(M, src)).read()
    first, rest = txt.split("\n", 1)
    m = re.search(r'subtitle="([^"]*)"', first); sub = m.group(1)
    sub = sub.replace('"','').replace('<','').replace('>','').replace('--','–')
    marker = f'<!-- @dsCard group="{group}" height={h} subtitle="{sub}" -->'
    link = '<link rel="stylesheet" href="../styles.css" />'
    assert rest.count(link) == 1, src
    rest = rest.replace(link, FONT)
    old = "/* Demo scaffolding only — everything visual comes from ../styles.css. */"
    assert rest.count(old) == 1, src
    rest = rest.replace(old, "/* Demo scaffolding only — everything visual comes from the tokens and components/bundle.css. */")
    if comp == "Imagery":
        assert rest.count('src="../assets/photo.jpg"') == 1
        rest = rest.replace('src="../assets/photo.jpg"', f'src="{BLOB}"')
    if comp == "Navigation":
        o = "ordinary HTML styled only by styles.css"
        assert rest.count(o) == 1
        rest = rest.replace(o, "ordinary HTML styled only by components/bundle.css")
    assert "styles.css" not in rest, (src, "styles.css left")
    for bad in ("<iframe","<object","<embed","<noscript","<frame"):
        assert bad not in rest.lower()
    d = os.path.join(S, "project/components", comp); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "preview.html"), "w").write(marker + "\n" + rest)
    print(comp, len(marker + rest))
