import re, sys
M=sys.argv[1].rstrip("/")+"/components/"
P=sys.argv[2].rstrip("/")+"/components/"
items=[("buttons","Buttons",460,"Solid primary actions; tags tint from the ramps"),
("cards","Cards",420,"Surface-filled cards with a kicker, title, body and meta row"),
("dialog","Dialog",520,"A modal surface at the top elevation, shown here inside a static frame"),
("forms","Forms",520,"Text inputs, a segmented control and radios — native elements, themed states"),
("navigation","Navigation",420,"A header bar over a left page opening"),
("table","Table",420,"Rows separated by a whisper of the text color; status cells reuse the tags")]
FONT='<link rel="preconnect" href="https://fonts.googleapis.com" />\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,wght@0,400;0,600;1,400&display=swap" />'
for src,comp,h,sub in items:
    t=open(M+src+".html").read()
    lines=t.split("\n")
    assert lines[0].startswith("<!-- @dsCard")
    lines[0]=f'<!-- @dsCard group="Components" width=640 height={h} subtitle="{sub}" -->'
    t="\n".join(lines)
    assert '<link rel="stylesheet" href="../styles.css" />' in t
    t=t.replace('<link rel="stylesheet" href="../styles.css" />',FONT)
    t=t.replace('everything visual comes from ../styles.css.','everything visual comes from the system stylesheets (tokens.css, bundle.css).')
    t=t.replace('styled only by styles.css','styled only by the system stylesheets')
    open(P+comp+"/preview.html","w").write(t)
    print(comp,len(t), '--' in sub)
