---
title: '43.2: a compact invariants card is re-injected after compaction'
type: 'feature'
created: '2026-11-30'
status: 'draft'
story: 43-2-a-compact-invariants-card-is-re-injected-after-compaction
spec: spec-pyforge-scribe
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a session hook, a generator and the meta-test that judges them; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - '.agents/rules/invariants-card.md'
  - '.cursor/rules/invariants-card.mdc'
  - '.claude/settings.json'
  - 'scripts/harness_projection.py'
  - 'src/shared/packages/pyforge-scribe/tests/meta/test_harness_projection.py'
  - 'src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py'
  - 'AGENTS.md'
  - '_bmad-output/projects/pyforge-scribe/planning-artifacts/deferred-work-ledger.md'
  - '_bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-43-2-a-compact-invariants-card-is-re-injected-after-compaction.md'
context:
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-pyforge-scribe/SPEC.md
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/epics.md
  - docs/dreams/pyforge-scribe.md
  - AGENTS.md
  - .claude/settings.json
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** The burn-down of PR #2460 re-injected the same 137,721-character block in each of seven compaction segments. Even so, "the test fails before the change" was gone from the last summary (`docs/dreams/pyforge-scribe.md:412-416`). Ruling D6 and Phase 3 item 14 ask for an always-on invariants card of 2 KB or less that every harness re-injects after compaction. What each harness keeps after compaction differs (`harness-parity-research/01-harness-capability-matrix.md:43`):

| Harness | Mechanism this Story uses | Evidence |
|---|---|---|
| Claude Code | a `SessionStart` hook with matcher `compact`, whose stdout enters the context | doc: "`SessionStart` matcher `compact` runs" after compaction (`01:523-525`) |
| Cursor | an `alwaysApply: true` rule | forum only: always-apply rules sit in a Rules section that summarization does not rewrite (`01:154-156`); a forum caveat says alwaysApply is sometimes not applied at conversation start (`01:163-165`) |
| Antigravity | an `.agents/rules/*.md` rule with `trigger: always_on` | doc: after `/compact` "loaded rules, skills, tools, and MCP servers remain active"; explicit re-injection is not described (`01:296-297`, `:355-357`) |
| Devin CLI | the same `.mdc` rule, which Devin honours with `alwaysApply` semantics; at session start only | doc (`01:377-378`); its `PostCompaction` hook "could re-inject context", unverified (`01:392`, `:426`) |

**No re-injection mechanism is documented for three first-class harnesses:**

- Copilot (cloud agent and CLI): whether custom instructions are re-injected is "docs silent", and `preCompact` is observational (`01:266-270`). `sessionStart` takes `additionalContext` at session start only (`01:220`).
- Codex: `PostCompact` hooks exist, but whether AGENTS.md or hook output is re-injected is "docs silent", and third-party sources disagree (`01:491-494`).
- Devin cloud: "Docs silent for cloud" (`01:425-426`).

Those three Stories are blocked (D31: 158.3, 158.4, 158.5). Their gap is a deferred-work row, re-checked when each unblocks.

**Approach:** One source, `.agents/rules/invariants-card.md`. It is Antigravity's native always-on rule: frontmatter `trigger: always_on` and a `description`, since a rule with missing frontmatter is silently discarded (`01:296-297`). Its whole file is at most 2,048 bytes. The steps:

1. Red first: parity tests assert each of the following, with a mutation case each, and fail before the change:
   - the card exists and is at most 2,048 bytes;
   - its frontmatter is valid;
   - `.cursor/rules/invariants-card.mdc` has `alwaysApply: true` and the same body byte for byte;
   - `.claude/settings.json` `hooks.SessionStart` holds an entry with `"matcher": "compact"` whose command, run with `CLAUDE_PROJECT_DIR` set to the root, prints the card and exits 0;
   - the card carries no `## ` heading that `AGENTS.md` also carries (the duplicate guard already reads every `.mdc`, `test_instruction_surface_parity.py:199-211`).
2. Extend `scripts/harness_projection.py` (Story 43.3) to render the Cursor rule from the card. Its check reds drift, and `--write` regenerates it.
3. Register the Claude hook: `cat "$CLAUDE_PROJECT_DIR"/.agents/rules/invariants-card.md`, beside the two `SessionStart` entries that exist (`.claude/settings.json`, today unmatched: `session-start.sh` and the bmad-loop hook).
4. Force-add both rule files (`/.agents/` and `.cursor/` stay ignored).
5. Add one line under `AGENTS.md` § *How each harness loads this file* naming the card and its three mechanisms.
6. Add one scribe deferred-work row for Copilot, Codex and Devin cloud (no documented mechanism), re-checked when 158.3, 158.4 and 158.5 unblock.
7. Live observations, recorded in the Spec Change Log, never as a gate:
   - Claude Code `/compact` shows the card in the next turn's context;
   - `agy` `/compact` (`01:355`), then the agent quotes card item 3;
   - Cursor: if `cursor-agent` has no on-demand compaction, record that.

The card's proposed text, which the implementer finalizes (about 1,500 bytes):

```markdown
---
trigger: always_on
description: The invariants every session keeps after compaction; AGENTS.md is the full contract.
---

# Invariants card (re-read after every compaction; AGENTS.md is the full contract)

1. No code without a Dream entry, its Spec and a numbered Story; a standalone `recipes/` change is the one carve-out.
2. Work in your own worktree and land through a PR; never commit on `main` or the primary checkout.
3. Write the test first and run it red before the fix; a test that passes without the fix proves nothing.
4. Read every verdict from its exit code, never through a pipe, and read the report a tool prints.
5. Close a row only with file:line evidence read in this session; your own earlier claim is not evidence.
6. Before a push: a full local `pr-preflight` exit 0 (`PYFORGE_PREFLIGHT_SCOPE=full`); never `PYFORGE_PREFLIGHT_SKIP=1` past a red lane.
7. Run a station's two suites in its own env (`-e pyforge-<station>`), with `TMPDIR` on disk (`~/.cache/pyforge-preflight-tmp`).
8. Never hand-edit `SPEC.md`, `sprint-status-ledger.yaml` or the `bmad:context` block; append a memlog line and re-derive.
9. Review in a session other than the one that implemented; a failed review sends the story back.
10. No secret in any file, record or message; no AI attribution in a commit.
11. No feedstock, staged-recipes or upstream PR, and no `blocked` key flip, without the operator's explicit ask.
12. Before the session ends, `scribe capture` each decision made (decision-grade facts only).
```

Ledger key: `43-2-a-compact-invariants-card-is-re-injected-after-compaction`. Type / Effort / Deps: feature / M / 43.3 (the generator). Flag: `flag-exempt: detector-or-gate`.

### Living CAP citations

- spec-pyforge-scribe CAP-27, amended 2026-11-30 (one generated invariants card of at most 2,048 bytes, re-injected after compaction where a harness documents a mechanism; the harnesses with none are named); no AD moves.

## Boundaries & Constraints

**Always:**
- One source: the card. The Cursor rule is generated from it, and the Claude hook prints it.
- Each card line is a rule `AGENTS.md` states; the card adds no rule of its own.
- Record a live observation only as seen, with the harness and its version.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never let the card pass 2,048 bytes; cut a line instead.
- Never write a hook file for Codex, Copilot or Devin in this Story; those files are Stories 158.3, 158.4 and 158.5 (blocked, D31).
- Never change the existing `SessionStart` entries.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** compaction dropped "the test fails before the change" from the burn-down's last summary, and the harnesses differ in what they keep after compaction
**When** the card is written at `.agents/rules/invariants-card.md` (at most 2,048 bytes, `trigger: always_on`), the Cursor rule is generated from it with `alwaysApply: true`, and Claude Code prints it from a `SessionStart` hook matched on `compact`
**Then** the parity module reds a card past 2,048 bytes, a bad frontmatter, a Cursor rule that differs from the card, and a missing or failing `compact` hook, each with a mutation case
**And** `AGENTS.md` names the card and its mechanisms in one line, and a scribe deferred-work row names Copilot, Codex and Devin cloud as having no documented mechanism

- **AC1 — The parity module holds the card.** Red first: exit 1. Expected after: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q -k invariants_card
  ```

- **AC2 — The generator finds no drift.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild python scripts/harness_projection.py
  ```

- **AC3 — The card fits.** Expected: exit 0.

  ```bash
  test "$(wc -c < .agents/rules/invariants-card.md)" -le 2048
  ```

- **AC4 — Both rule files are tracked.** Expected: exit 0.

  ```bash
  git ls-files --error-unmatch .agents/rules/invariants-card.md .cursor/rules/invariants-card.mdc
  ```

- **AC5 — The Claude hook prints the card.** Expected: exit 0.

  ```bash
  python3 -c "import json,os,subprocess,sys; c=[e['hooks'][0]['command'] for e in json.load(open('.claude/settings.json'))['hooks']['SessionStart'] if e.get('matcher')=='compact']; r=subprocess.run(['sh','-c',c[0]],capture_output=True,text=True,env={**os.environ,'CLAUDE_PROJECT_DIR':os.getcwd()}); sys.exit(0 if r.returncode==0 and r.stdout==open('.agents/rules/invariants-card.md').read() else 1)"
  ```

- **AC6 — The gap is a ledger row.** Expected: exit 0.

  ```bash
  python3 -c "import sys; t=open('_bmad-output/projects/pyforge-scribe/planning-artifacts/deferred-work-ledger.md').read(); b=[x for x in t.split('\n### ') if 'invariants card' in x]; sys.exit(0 if b and all(h in b[0] for h in ('Copilot','Codex','Devin')) else 1)"
  ```

- **AC7 — Every named path resolves.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild governance-currency
  ```

- **AC8 — Scribe's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-scribe pyforge-scribe-test
  ```

- **AC9 — Scribe's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-scribe pyforge-scribe-live-test
  ```

- **AC10 — The ledger holds its rows.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild deferred-work-check
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-scribe CAP-27 (amended 2026-11-30); no AD moves.
- Dream: `docs/dreams/pyforge-scribe.md`, the 2026-11-29 entry (its Phase 3 clause on the card) and the 2026-11-30 entry.
- Rulings: D6, D21 and D31, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (section 6, Phase 3 item 14).
- Epic: Epic 43, minted with this story.
- Ledger key: `43-2-a-compact-invariants-card-is-re-injected-after-compaction`.
- Landing: one branch and one PR for all of Phase 3 (ruling D30). After 43.3; its one `AGENTS.md` line lands after 157.3, 157.4 and 158.x and before the 43.1 cut.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5); `spec-pyforge-unifying-strategy` co-governs the parity module.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the Phase 3 planning commit from the station Dream's entries of 2026-11-29 and 2026-11-30 and the operator's rulings they name. Status `draft` until the Fable review passes it, then `ready-for-dev`. The ledger key starts at `backlog`; the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4).
