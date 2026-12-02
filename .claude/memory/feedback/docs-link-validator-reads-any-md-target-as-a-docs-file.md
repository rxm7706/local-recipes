---
name: "docs-link-validator-reads-any-md-target-as-a-docs-file"
description: "Link a skill file from docs by its GitHub tree/main directory URL; the link check reads any .md target as a docs file"
metadata:
  type: feedback
---

The docs link check (`docs-site-validate-links`, which runs `docs-site/scripts/validate-doc-links.js`) treats every link target that ends in `.md` as a file under `docs/`, an `https://` URL included. Its `LINK_REGEX` matches any target of the form `[\w][^)\s]*\.md` and has no skip for a scheme, so a GitHub `blob/.../SKILL.md` link or a relative link into `.claude/skills/` fails as a dead link.

**Why:** on 2026-10-08 mason 19.4 failed the docs-site check with both a relative link and a `blob/main/.../SKILL.md` link to a skill file. Re-read 2026-12-02: the regex is unchanged at line 25 of the script.

**How to apply:** link a skill or any file outside `docs/` by its directory URL, `https://github.com/rxm7706/local-recipes/tree/main/<dir>`, with no `.md` at the end; `docs/how-to/feedstock-platform-expansion.md` shows the form. Run the docs link check after adding such a link.
