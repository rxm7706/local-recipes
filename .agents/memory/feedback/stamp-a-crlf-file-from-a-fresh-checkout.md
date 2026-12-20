---
name: "stamp-a-crlf-file-from-a-fresh-checkout"
description: "Before stamping a Spec that governs a .bat file, re-check the file out so its working copy has the CRLF endings CI sees"
metadata:
  type: feedback
---

`scripts/spec_surface_check.py` hashes each governed file's raw working-copy bytes (`hashlib.sha1(path.read_bytes())`, no git filter), and `.gitattributes` sets `*.bat text eol=crlf`. A fresh checkout, as in CI, writes the `.bat` with CRLF, while one authored locally with LF stays LF until it is checked out again, so a stamp taken from the LF copy hashes bytes CI never sees.

**Why:** PR #1059 (2026-09-05): spec-surface-check in CI reported a newly added `.bat` as changed without a memlog move, while the local run was clean.

**How to apply:** `git ls-files --eol <file>` shows the trap as `w/lf` against `attr/text eol=crlf`. After `git add`, run `rm <file> && git checkout -- <file>` (the index blob is unchanged; the working copy becomes CRLF), then the scoped `--write-baseline --spec`. The same holds for any file whose `.gitattributes` `eol` differs from the line endings it was written with.
