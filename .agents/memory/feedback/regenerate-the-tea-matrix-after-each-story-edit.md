---
name: "regenerate-the-tea-matrix-after-each-story-edit"
description: "After minting a Story or editing a story spec, run scripts/bmad_tea_playwright.py --project pyforge-<station>"
metadata:
  type: feedback
---

Every Story id must appear in its station's generated Story Coverage Matrix (test-architecture.md), and a ticket's declared surface (its story file's, else its plan's) feeds the matrix fingerprint and links the test files it names (marshal Story 139.16). After minting a Story, and again after the last edit to any story spec, run `pixi run --frozen -e pyforge-guild python scripts/bmad_tea_playwright.py --project pyforge-<station>`; otherwise `tests/scripts/test_tea_playwright_check.py` reds the scripts lane (pyforge-doctor-scripts-test). Regenerating also refreshes other stations whose fingerprints had gone stale; take those files in the same change.

**Why:** Four changes between 2026-11-24 and 2026-11-27 found the stale matrix only on a full preflight (docfix, blockers15, PR #2434, PR #2436).

**How to apply:** Run the generator as the last step before committing the story specs; commit every matrix it rewrites.

**Source:** archive/.claude/memory/feedback/traps-met-closing-fifteen-named-blocker-rows-in-one-change-2.md item (5), archive/.claude/memory/feedback/traps-met-landing-a-documentation-fix-with-two-code-stories.md item (2), archive/.claude/memory/feedback/traps-met-making-the-chain-currency-sweep-scan-the-fleet-onc.md item (10), archive/.claude/memory/feedback/traps-met-bringing-bmad-scripts-under-the-lint-gate-2026-11.md item (4)
