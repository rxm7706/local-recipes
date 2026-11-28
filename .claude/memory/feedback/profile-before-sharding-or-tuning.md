---
name: "profile-before-sharding-or-tuning"
description: "Profile and find the floor before sharding, tuning or caching; confirm a cProfile gain with wall time"
metadata:
  type: feedback
---

Profile before choosing a lever. Marshal's two slowest live tests spent 95 % of their time in the TEA generator's regex cache misses (12.49 s to 0.27 s once fixed); scripts-lib-test's floor was one 17.5 s call that more shards could not shorten; the chain-currency sweep re-ran `scan_fleet()` eight times (98 git subprocesses); preflight_ci made about 220,000 shlex.split calls. cProfile overstates call-heavy code (it showed 47 of 72 s for a 26 s saving), so confirm with wall time. Read a tool's own phase timings first (an Astro build log stamps content sync, vite, render, Pagefind). Time a lane's parts alone before deciding what runs alone, and find what a failing test lacks before choosing a fix.

**Why:** Six changes from 2026-11-26 to 2026-11-27 (PRs #2405, #2421, #2423, #2426, #2436, #2440).

**How to apply:** `python -m cProfile -s cumtime …` on the slow call, then fix the top frame and re-time.

**Source:** archive/.claude/memory/feedback/traps-met-building-the-remaining-test-ci-and-preflight-lever.md item (1), archive/.claude/memory/feedback/traps-met-making-the-chain-currency-sweep-scan-the-fleet-onc.md item (1), archive/.claude/memory/feedback/traps-met-speeding-the-flag-scripts-2026-11-27-pr-2440-docto.md item (1), archive/.claude/memory/feedback/traps-met-cutting-the-preflight-and-ci-time-2026-11-26-branc.md item (3), archive/.claude/memory/feedback/traps-met-running-doctor-s-speed-budget-test-alone-in-the-pr.md item (1), archive/.claude/memory/feedback/traps-met-making-herald-s-test-builds-keep-the-docs-pages-th.md item (1)
