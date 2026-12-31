---
trigger: always_on
description: The invariants every session keeps after compaction; AGENTS.md is the full contract.
---

# Invariants card (re-read after every compaction; AGENTS.md is the full contract)

1. No code without a Dream entry, its Spec and a numbered Story; a standalone `recipes/` change is the one carve-out.
2. Work in your own worktree and land through a PR; never commit on the shared checkout.
3. Write the test first and run it red before the fix; a test that passes with its fix reverted proves nothing.
4. Read every verdict from its exit code, never through a pipe.
5. Close a row only on file:line evidence read in this session; your own earlier claim is not evidence.
6. The merge bar is green required CI checks; the local preflight switch is `PYFORGE_PREFLIGHT=off|touched|full`; each gate sits behind a binary on/off switch read from `main`.
7. Run a station's two suites in its own env (`-e pyforge-<station>`); put `TMPDIR` on disk (`~/.cache/pyforge-preflight-tmp`) before a full preflight.
8. Never hand-edit a container ticket's requirement or invariant lines or the `bmad:context` block; change a ticket's lines through `bmad-agent-po`, which records the decision in its `.memlog.md` first.
9. Review in a session other than the one that implemented; a failed review sends the story back.
10. No `Co-Authored-By` line and no AI attribution in a commit.
11. No feedstock, staged-recipes or upstream PR without an explicit ask; no ledger `blocked` key flip without the operator.
12. Before the session ends, `scribe capture` each decision made; decision-grade facts only, no secrets.
