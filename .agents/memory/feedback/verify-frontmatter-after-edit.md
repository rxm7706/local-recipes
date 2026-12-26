---
name: "verify-frontmatter-after-edit"
description: "After editing a file with YAML frontmatter, check the block survived; a formatter can collapse it to one token"
metadata:
  type: feedback
---

After editing any file with a YAML frontmatter block (a story spec, a deck, a memory record, a Dream), confirm the block between the `---` lines still holds its keys before committing. A formatter can replace the whole block with one stray token while the body stays byte-identical, and a large diff hides a one-line collapse.

**Why:** on 2026-06-27 a commit replaced the whole frontmatter of a spec with the token `br`, and it went unnoticed for four commits. On 2026-07-15 a Marp deck's 22-line frontmatter, which holds a `style: |` CSS block, collapsed to `span` while the file was only open in an editor, so agent edits are not the only cause. `.prettierignore` now keeps `presentations/**/*.md` out of prettier for that reason.

**How to apply:** run `head -8 <file>` or read the first lines of `git diff` after the edit. Recover a collapsed block from history with `git show <good-commit>:<path> | sed -n '1,/^---$/p'` and reapply only the intended field changes. Before editing a file someone has open, run `git status` on it first: a format-on-save may already have changed it.

Enforcement: prose — this record
