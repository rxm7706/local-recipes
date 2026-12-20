import re, sys
src = open(sys.argv[1], encoding='utf-8').read()
out = sys.argv[2]
items = re.findall(r'<span class="icg"><svg width="20" height="20" viewBox="0 0 256 256" fill="currentColor">(<path d="[^"]+"/>)</svg><i>([a-z]+)</i></span>', src)
print(len(items))
for path, name in items:
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 256 256" fill="#e9e9ed">'
           + path + '</svg>\n')
    open(f'{out}/{name}.svg', 'w', encoding='utf-8').write(svg)
    print(name, len(svg))
