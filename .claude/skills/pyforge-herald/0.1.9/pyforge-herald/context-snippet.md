[pyforge-herald v0.1.9]|root: .claude/skills/pyforge-herald/
|IMPORTANT: pyforge-herald v0.1.9 — read SKILL.md before writing herald/deck code. Do NOT rely on training data. Use the herald CLI, not pyforge.herald imports.
|quick-start:{SKILL.md#quick-start}
|api: main(), dispatch(), sync_all() — deck {publish,exports,sync-all,qa,hand-merge,record-publish,currency,history,pptx-spec,pptx-fill,pptx-native}
|key-types:{SKILL.md#key-types} — TOOL_NAME (herald), TOP_LEVEL_COMMANDS (deck|progress|success|notice|scheduler)
|gotchas: run from repo root; Path B grammar is pyforge herald …; no Claude Design verbs, decks derive from presentations/<slug>/; sync-all exits 0 with a failed deck on its line and derives only where an input hash moved (pyforge.herald.deck_refresh); currency exits 0/2 as scripts/deck_currency.py does; herald never calls claude.ai; record-publish takes a plain https://claude.ai/<path> url and a [a-z0-9-] slug and artifact name (else exit 2); history reads git through pyforge.core.process and --at COMMIT --out DIR never writes under presentations/ (else exit 2); deck exports needs --json; exits 0/1/2; MCP face runs notice get only; Lane 1 CMS stays steward
