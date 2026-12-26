# Design System artifact generator

These scripts regenerate the generated sources of the three Design System artifacts (Modernist, Broadsheet
and Nocturne) from the sources at `presentations/_design-systems/<name>/` (spec-pyforge-herald CAP-30). They use the
Python 3 standard library only.

Run them from the repository root. Below, `G` is `presentations/_design-systems/_generator`, `M` is
`presentations/_design-systems`, and `<project>` is the artifact's project directory; create it and the
directories named below before you run a script.

| System | Command | Writes |
|---|---|---|
| Modernist | `python $G/modernist/make_tokens.py <project>/tokens.json` | `tokens.json`; the values live in the script |
| Modernist | `python $G/modernist/make_previews.py $M/modernist <project>/..` | `<project>/components/<Card>/preview.html` for eight cards; `<project>` must be named `project` |
| Broadsheet | `python $G/broadsheet/gen_tokens.py <project>` | `tokens.json`; the values live in the script |
| Broadsheet | `python $G/broadsheet/gen_previews.py $M/broadsheet <project>` | six component previews; their `components/<Card>/` directories must exist |
| Nocturne | `python $G/nocturne/build.py $M/nocturne <project>` | `components/bundle.css` and seven previews; `components/` must exist |
| Nocturne | `python $G/nocturne/tokens.py $M/nocturne/styles.css <project>/tokens.json` | `tokens.json`, read from the design system's `:root` block |
| Nocturne | `python $G/nocturne/icons.py $M/nocturne/foundations/icons.html <project>/assets/Icons` | twelve icon SVGs |

`modernist/files.txt` lists the files of the Modernist artifact's project. The Imagery previews point at
the photo uploaded to each artifact (`/_blob/<id>`); the photo itself is the design system's `assets/photo.jpg`.

The scripts write 9 of the 33 files of Modernist's artifact, 7 of Broadsheet's 39 and 21 of Nocturne's 41. The
others are copied from the design system's sources or written by hand under `<name>/artifact/`: among them its
READMEs, `design-system.json`, the foundation and theme notes and the Cover preview.
