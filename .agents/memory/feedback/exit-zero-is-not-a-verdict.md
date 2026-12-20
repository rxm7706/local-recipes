---
name: "exit-zero-is-not-a-verdict"
description: "Read the verb's own verdict field, not its exit code; some CLIs exit 0 on failure and some exit 2 on ERROR"
metadata:
  type: feedback
---

`mason recipe build` exits 0 whatever the build did: `data.returncode` is the verdict (a failed build is data). Warden's exit 2 is ERROR, an audit that did not finish, while Doctor's 2 is a FAIL verdict.

**Why:** in Epic 119 (2026-11-06) a live test asserting exit 0 passed while the build had failed, and the false claim reached a run record; only a second review caught it.

**How to apply:** before trusting a CLI's exit code, read its verdict module or the command's return path. A proof asserts the verb's verdict field. When a skip count stays the same, list the tests by name. See `docs/reference/judgement-vocabulary.md` § Severity and exit codes.
