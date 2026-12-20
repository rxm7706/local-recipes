# Design System artifact generator

These scripts regenerate the generated sources of the three Design System artifacts (Modernist, Broadsheet
and Nocturne) from the mirror at `presentations/_design-systems/<name>/` (spec-pyforge-herald CAP-30). Herald
Story 67.1 landed them from the 2026-11-28 Design backup. They use the Python 3 standard library only.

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
| Nocturne | `python $G/nocturne/tokens.py $M/nocturne/styles.css <project>/tokens.json` | `tokens.json`, read from the mirror's `:root` block |
| Nocturne | `python $G/nocturne/icons.py $M/nocturne/foundations/icons.html <project>/assets/Icons` | twelve icon SVGs |

`modernist/files.txt` lists the files of the Modernist artifact's project. The Imagery previews point at
the photo uploaded to each artifact (`/_blob/<id>`); the photo itself is the mirror's `assets/photo.jpg`.

On 2026-11-28 the output was byte-identical to the artifact sources backed up that day: 9 of the 33 files
of Modernist, 7 of 39 of Broadsheet and 21 of 41 of Nocturne. These scripts do not produce the other
files of each artifact, which are copied from the mirror or written by hand on the artifact: among them
its READMEs, `design-system.json`, the foundation and theme notes and the Cover preview.
