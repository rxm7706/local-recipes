---
name: "parallel-mint-agents-brief"
description: "A parallel chain-mint brief pre-assigns CAP and Epic numbers, an owner per shared file and each shared helper's home"
metadata:
  type: feedback
---

When several agents mint station chains in parallel, the brief decides up front everything two of them could both create: the CAP and Epic numbers per station, one owning agent for each shared file, and the single home of any cross-station helper the new stories need. Split the agents by station, never by chain, so no two agents edit one station's memlog, `epics.md` or ledger.

**Why:** on 2026-09-28 five parallel agents each minted one station's chain. No `pyforge.core` boolean flag reader existed yet; steward put one in its Story 75.1, warden and atlas wrote "the first story to land adds it", and herald said nothing, so three PRs needed amendment commits to name one home. Agents cannot see each other's working files, so anything shared needs one pre-decided owner.

**How to apply:** before launching, ask "what does every new or flagged story need that does not exist yet?" and name its home in the brief. Read `origin/main`'s highest Epic number per station for the numbering. Each agent checks its live PR body with `gh pr view --json body` before asking for review.
