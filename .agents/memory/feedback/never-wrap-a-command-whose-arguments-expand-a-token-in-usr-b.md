---
name: "never-wrap-a-command-whose-arguments-expand-a-token-in-usr-b"
description: "Never wrap a command that expands a token in /usr/bin/time -v; it echoes the expanded argv into the log"
metadata:
  type: feedback
---

Never wrap a command whose arguments expand a token in /usr/bin/time -v: it prints the expanded command line into its report, and the token lands in the log. Export the token in a subshell first and pass nothing secret on the command line. A credentialed verification run keeps its config outside the package (kedro's --conf-source pointing at a scratch folder).

**Why:** in the atlas live-data effort (2026-10-19) a timed credentialed run wrote its token into a log; atlas's `src/shared/packages/pyforge-atlas/tests/unit/catalog/test_credential_scoping.py` fails any credential-named file under the package's conf/ outside conf/local, even a gitignored one.

**How to apply:** time with the shell's time keyword or by reading timestamps, and keep credentialed config in scratch.

Enforcement: prose — this record
