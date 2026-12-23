---
name: "spec-surface-hashes-raw-working-copy-bytes-hashlib-sha1-path"
description: "Before a spec-surface stamp, match worktree eol to the checkout CI sees"
metadata:
  type: feedback
---

spec-surface hashes raw working-copy bytes (`hashlib.sha1(path.read_bytes())` in `pyforge.doctor.sources.chain._sha1`), with no git clean/smudge filter. Git stores text files as LF. A worktree can hold CRLF while the index and a CI checkout hold LF.

**Why:** PR #10 (2026-12-23): local full preflight and `test-ci-meta` passed (`8358 passed`) while CI `cfe-meta` failed `test_spec_surface_check_green` on `.agents/skills/bmad-brainstorming/assets/brain-methods.csv`. `git ls-files --eol` showed `i/lf w/crlf attr/text=auto`. The 47.3 stamp recorded the CRLF hash `ae60d3c11ec9c9d531ad505ec075fb47b5b312fd`. CI hashed the LF blob `6c95f4b34ec98edfd1ecdbdfedf658c169de0338`. The existing `.bat` rule did not fire: that file is `text=auto`, not `eol=crlf`.

**How to apply:** before every scoped stamp and before trusting a local green `spec-surface-check`, run `git ls-files --eol -- <path>` for each governed path the stamp will hash. Stamp only when `w/` matches the bytes a fresh checkout writes. If `w/` differs, rewrite the working copy to the checkout form, then stamp. The lasting fix is DW-doctor-2026-12-23-1: hash checkout or git-cleaned bytes so local and CI cannot disagree.

Enforcement: prose — git ls-files --eol before stamp
