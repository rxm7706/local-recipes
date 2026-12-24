---
name: "before-recording-that-no-code-uses-a-file-or-folder-search-f"
description: "To claim nothing uses a folder, search for how code builds the path, not only for the literal path"
metadata:
  type: feedback
---

Before recording that no code uses a file or folder, search for the ways code reaches it, not only for its literal path: a join relative to `__file__`, a parent-of-parent walk, a name passed as a variable. **Why:** on 2026-12-06 a search for the literal path of the `shared` folder beside the skills found no user among the Skill Forge 12 skills, and a deferral recorded the folder as unused; fifteen skill scripts reached it as `Path(__file__).resolve().parent.parent.parent / 'shared' / 'scripts'`. An independent reviewer found it, and the deferral's proposed fix, removing the folder, would have broken them. **How to apply:** grep for the last path component next to a path join, and run the script's own lookup, before writing a negative claim or a removal.
