---
name: "pytest-find-dir-name-file-with-no-match-runs-pytest-with-no"
description: "Never give pytest a path from a command substitution that can be empty; with none it collects the whole repo"
metadata:
  type: feedback
---

pytest $(find <dir> -name <file>) with no match runs pytest with no path. From the repository root it then collects every test tree: 239 collection errors in 46 seconds, and the import of recipes/mypy/test_mypyc.py wrote fib.py at the root.
**Why:** 2026-12-24, atlas Story 59.2: the file looked for had another name, and the stray fib.py showed up as an untracked file at the next commit.
**How to apply:** resolve the path first and check it exists, or pass a literal path; after any run that collected more than you meant, read git status for files a collected module wrote.

Enforcement: prose — this record
