---
title: '43.2: a compact invariants card is re-injected after compaction'
type: feature
ticket: 2
created: '2026-11-30'
status: done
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
  - '.github/workflows/pyforge-station-tests.yml'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py'
  - 'src/shared/packages/pyforge-scribe/tests/fixtures/claude-compact-observed-43-2.jsonl'
  - '_bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-43-2-a-compact-invariants-card-is-re-injected-after-compaction.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/archive-v6/epics.md
  - docs/dreams/pyforge-scribe.md
  - AGENTS.md
  - .claude/settings.json
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** The burn-down of PR #2460 re-injected the same 137,721-character block in each of seven compaction segments. Even so, "the test fails before the change" was gone from the last summary (`docs/dreams/pyforge-scribe.md:412-416`). Ruling D6 and Phase 3 item 14 ask for an always-on invariants card of 2 KB or less that every harness re-injects after compaction. What each harness keeps after compaction differs (`harness-parity-research/01-harness-capability-matrix.md:43`). Only Claude Code documents a re-injection this Story can use; the review of 2026-11-30 (B12) found the planning text claimed more than the evidence shows, so the last column says what is proven:

| Harness | Mechanism this Story uses | Evidence | After compaction |
|---|---|---|---|
| Claude Code | a `SessionStart` hook with matcher `compact`, whose stdout enters the context | doc: "`SessionStart` matcher `compact` runs" after compaction (`01:523-525`) | documented; observed once before `done` (AC11) |
| Cursor | an `alwaysApply: true` rule | docs silent on rule re-injection (`01:43`, `:154`); forum only: always-apply rules sit in a Rules section that summarization does not rewrite (`01:154-156`); a forum caveat says alwaysApply is sometimes not applied at conversation start (`01:163-165`) | unverified: a deferred-work row |
| Antigravity | an `.agents/rules/*.md` rule with `trigger: always_on` | doc: after `/compact` "loaded rules, skills, tools, and MCP servers remain active"; explicit re-injection is not described (`01:296-297`, `:355-357`) | unverified: a deferred-work row |
| Devin CLI | the same `.mdc` rule, which Devin honours with `alwaysApply` semantics; at session start only | doc (`01:377-378`); its `PostCompaction` hook "could re-inject context", unverified (`01:392`, `:426`) | unverified: the same deferred-work row |

**No re-injection mechanism is documented for three first-class harnesses:**

- Copilot (cloud agent and CLI): whether custom instructions are re-injected is "docs silent", and `preCompact` is observational (`01:266-270`). `sessionStart` takes `additionalContext` at session start only (`01:220`).
- Codex: `PostCompact` hooks exist, but whether AGENTS.md or hook output is re-injected is "docs silent", and third-party sources disagree (`01:491-494`).
- Devin cloud: "Docs silent for cloud" (`01:425-426`).

Those three Stories are blocked (D31: 158.3, 158.4, 158.5); under ruling D37 each lands later in its own PR. Their gap is a deferred-work row, re-checked when each unblocks.

**The card and scribe's Constraint (review C15).** Scribe's Constraint *Managed block and per-tool files (SCRIBE-CAP-27)* (`SPEC.md:358`) says no instruction content that belongs in `AGENTS.md` is authored into a per-tool file. The card restates twelve rules in a per-tool file, and three of them (items 3, 5 and 7 below: the test fails before the fix; evidence read in this session; `TMPDIR` on disk) have no line in `AGENTS.md` today. The memlog decision of 2026-11-30 under ruling D42 records the carve-out: the card is the one per-tool restatement, it adds no rule `AGENTS.md` does not state, and each line maps to the `AGENTS.md` section that states it. So this Story adds the three missing clauses to `AGENTS.md` (step 5), outside the `bmad:context` block, and a parity test maps every card clause.

**Every clause, not every item (re-review M2).** The re-review found three more card clauses `AGENTS.md` lacks. A one-phrase-per-item check passed each of them, because the item's other clause was anchored:

- item 4's "read the report a tool prints";
- item 6's opt-out wording ("never `PYFORGE_PREFLIGHT_SKIP=1` past a red lane"). `AGENTS.md` states no such rule, and the opt-out line it does carry moves off the root in Story 43.1;
- item 10's general no-secret rule. `AGENTS.md` states "no secrets" only as capture hygiene.

Each is cut from the card, not added to `AGENTS.md`: the root has no bytes to spare (Story 43.1, re-review M1). The no-secret rule stays where `AGENTS.md` states it, so it moves to item 12, the capture line. Two items also change their words to match `AGENTS.md`: item 2 says "the shared checkout", and item 11 splits into its two clauses. `CARD_ANCHORS` now holds one row per clause. A clause is the text between `; ` separators of a card item. Each row names one or more `(H2, phrase)` pairs, and each phrase must occur in that H2's section of `AGENTS.md`, matched after runs of whitespace collapse to one space. The rows the implementer starts from, each phrase checked against `AGENTS.md` on 2026-11-30 or added by step 5:

| Card clause | `AGENTS.md` H2 | Phrase(s) |
|---|---|---|
| 1a no code without Dream, Spec and Story | Dream-first workflow | "No work without a Dream + Spec"; "Spec → Story before code" |
| 1b the `recipes/` carve-out | Behavioural guidelines | "a standalone `recipes/` change is the one carve-out" |
| 2a own worktree, land through a PR | Trunk, worktrees, PRs | "works in its own worktree and lands through a PR" |
| 2b never commit on the shared checkout | Trunk, worktrees, PRs | "Never commit on the shared checkout" |
| 3a test first, red before the fix | Behavioural guidelines (step 5) | "shown red first" |
| 3b a test that passes with the fix reverted proves nothing | Behavioural guidelines (step 5) | "fails with its fix reverted" |
| 4a verdict from the exit code, never a pipe | Pre-PR Pre-flight Checklist | "every verdict from the exit code"; "never through a pipe" |
| 5a file:line evidence read in this session | Behavioural guidelines (step 5) | "file:line evidence read in this session" |
| 5b an earlier claim is not evidence | Behavioural guidelines (step 5) | "your own earlier claim is not evidence" |
| 6a full local preflight before any push | Pre-PR Pre-flight Checklist | "before any push"; "PYFORGE_PREFLIGHT_SCOPE=full" |
| 7a a station's two suites in its own env | Pre-PR Pre-flight Checklist | "Run both halves of the station's suite"; "-e pyforge-<station>" |
| 7b `TMPDIR` on disk | Pre-PR Pre-flight Checklist (step 5) | "~/.cache/pyforge-preflight-tmp" |
| 8a no hand edit of `SPEC.md`, the ledger or the block | Policy; Pre-PR Pre-flight Checklist | "Never hand-edit a `SPEC.md`"; "Never hand-edit `sprint-status-ledger.yaml`"; "refresh it with the skill, never by hand" |
| 8b memlog, then re-derive | Policy | "re-derive with `bmad-spec`" |
| 9a review in another session | Behavioural guidelines | "never run as one persona in one session" |
| 9b a failed review sends the story back | Behavioural guidelines | "a failed review sends the story back" |
| 10a no `Co-Authored-By`, no AI attribution | Policy | "no `Co-Authored-By` line and no AI attribution" |
| 11a no outward PR without an explicit ask | Policy | "feedstock, staged-recipes or upstream PR without an explicit ask" |
| 11b no `blocked` key flip | Policy | "Never flip a ledger `blocked` key" |
| 12a `scribe capture` before the session ends | Team memory | "The session-close ritual, in every harness, is `scribe capture`" |
| 12b decision-grade facts only, no secrets | Team memory | "no secrets, decision-grade facts only" |

**Approach:** One source, `.agents/rules/invariants-card.md`. It is Antigravity's native always-on rule: frontmatter `trigger: always_on` and a `description`, since a rule with missing frontmatter is silently discarded (`01:296-297`). Its whole file is at most 2,048 bytes. The steps:

1. Red first: parity tests assert each of the following, with a mutation case each, and fail before the change. Each failure message names its clause, and a missing card reads `the invariants card .agents/rules/invariants-card.md is missing`:
   - `test_invariants_card_fits_with_always_on_frontmatter`: the card exists, is at most 2,048 bytes, and its frontmatter is valid;
   - `test_cursor_invariants_rule_is_the_card_with_always_apply`: `.cursor/rules/invariants-card.mdc` has `alwaysApply: true` and the same body byte for byte;
   - `test_claude_compact_hook_prints_the_invariants_card`: `.claude/settings.json` `hooks.SessionStart` holds an entry with `"matcher": "compact"` whose command, run with `CLAUDE_PROJECT_DIR` set to the root, prints the card and exits 0;
   - `test_invariants_card_repeats_no_agents_md_heading`: the card carries no `## ` heading that `AGENTS.md` also carries (the duplicate guard already reads every `.mdc`, `test_instruction_surface_parity.py:199-211`);
   - `test_every_invariants_card_clause_maps_to_an_agents_md_anchor` (review C15, re-review M2): one table in the test, `CARD_ANCHORS`, maps each card clause (the text between `; ` separators of an item) to one or more `(H2, phrase)` pairs, each phrase carried by that `AGENTS.md` section after whitespace collapses. It names a card clause with no row, and a row whose phrase is not in its section. Its two mutation cases add an unanchored clause to an item, and remove a pinned phrase from its section;
   - `test_agents_md_names_the_invariants_card` (review C14): `AGENTS.md`, outside the managed block, names `.agents/rules/invariants-card.md`, so Story 43.1's cut cannot drop the line.
2. Extend `scripts/harness_projection.py` (Story 43.3) to render the Cursor rule from the card. Its check reds drift, and `--write` regenerates it.
3. Register the Claude hook: `cat "$CLAUDE_PROJECT_DIR"/.agents/rules/invariants-card.md`, beside the two `SessionStart` entries that exist (`.claude/settings.json`, today unmatched: `session-start.sh` and the bmad-loop hook).
4. Force-add both rule files (`/.agents/` and `.cursor/` stay ignored).
5. Edit `AGENTS.md`, outside the `bmad:context` block (one edit, in the hand order of the Binding):
   - one line under § *How each harness loads this file* naming the card and its mechanisms: Claude Code's `compact` hook, the documented one; Cursor's and Antigravity's always-on rules, unverified after compaction;
   - the three clauses the card needs and `AGENTS.md` lacks: items 3 and 5 under § *Behavioural guidelines* item 4 (a new test fails with its fix reverted, shown red first; a row closes only on file:line evidence read in this session, and your own earlier claim is not evidence), and item 7's second clause under § *Pre-PR Pre-flight Checklist* item 2 (`TMPDIR` on disk, `~/.cache/pyforge-preflight-tmp`, before a full preflight). Story 43.1's table keeps all four at the root, and every phrase `CARD_ANCHORS` pins.
6. Add two scribe deferred-work rows, each naming the invariants card: one for Copilot, Codex and Devin cloud (no documented mechanism), re-checked when 158.3, 158.4 and 158.5 unblock; one for Cursor, Antigravity and Devin CLI (an always-on rule whose survival of compaction no vendor document states; review B12), re-checked by a live observation.
7. Live observation that gates `done` (review B12): in a Claude Code session in this repository, run `/compact`, then confirm the card is in the context (the hook's output, or the agent quoting a card item). Keep the evidence, not only a line about it (third look, Low: a hand-written line passed AC11):
   - From that session's transcript (`~/.claude/projects/<encoded repository path>/<session id>.jsonl`), copy two entries into `src/shared/packages/pyforge-scribe/tests/fixtures/claude-compact-observed-43-2.jsonl`, one JSON object per line, and force-add nothing: the path is not ignored.
   - The first entry is the compaction boundary: `type` `system`, `subtype` `compact_boundary`. The second is the hook's result after it: `type` `attachment`, whose `attachment` has `type` `hook_success`, `hookName` `SessionStart:compact`, `exitCode` 0, the card hook's `command` and its `stdout`. Claude Code 2.1.321 writes both shapes (a transcript of this repository, read 2026-11-30).
   - Scrub each entry to the top-level keys `type`, `subtype` (the boundary's), `sessionId`, `version` and `timestamp`, and, for the attachment entry, an `attachment` object holding only the five fields above: `type`, `hookName`, `exitCode`, `command` and `stdout`. No home path, branch, prompt or other content stays. `command` keeps the repository-relative card path AC11 reads; an absolute project path in it is written back as `$CLAUDE_PROJECT_DIR`. `stdout` is the card. The repository is public, so AC13 checks the scrub (fourth look, Low; the scrub Medium of 158.1 and 158.4 holds for this fixture too).
   - Record it in the Spec Change Log as one line: `observed: Claude Code <version> /compact re-injected the card: "<card item, quoted verbatim>" (session <session id>, sha256 <the fixture's sha256>)` (AC11). AC11 parses the fixture: its hash, its session and version, the boundary, and the hook's stdout carrying the quoted item.
8. Live observations, recorded in the Spec Change Log, never as a gate:
   - `agy` `/compact` (`01:355`), then the agent quotes card item 3;
   - Cursor: if `cursor-agent` has no on-demand compaction, record that.
9. Add each path scribe's live-tree tests now read (`.agents/rules/invariants-card.md`, `scripts/harness_projection.py`) to `scribe_live_paths` and the `on.pull_request.paths` and `on.push.paths` lists in `.github/workflows/pyforge-station-tests.yml`, and, where a test hands the repository root to the generator, its `ROOT_HANDOFF_INPUTS` row in steward's `test_station_tests_trigger_map.py` (review B11). That test must exit 0 (AC12). This is steward's surface: a co-governor memlog line on `spec-pyforge-steward`.

The card's proposed text, which the implementer finalizes (about 1,460 bytes; each `; ` separates two clauses, and each clause has its `CARD_ANCHORS` row):

```markdown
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
6. Before any push, run the full local `pr-preflight` (`PYFORGE_PREFLIGHT_SCOPE=full`) to exit 0.
7. Run a station's two suites in its own env (`-e pyforge-<station>`); put `TMPDIR` on disk (`~/.cache/pyforge-preflight-tmp`) before a full preflight.
8. Never hand-edit `SPEC.md`, `sprint-status-ledger.yaml` or the `bmad:context` block; append a memlog line and re-derive.
9. Review in a session other than the one that implemented; a failed review sends the story back.
10. No `Co-Authored-By` line and no AI attribution in a commit.
11. No feedstock, staged-recipes or upstream PR without an explicit ask; no ledger `blocked` key flip without the operator.
12. Before the session ends, `scribe capture` each decision made; decision-grade facts only, no secrets.
```

Ledger key: `43-2-a-compact-invariants-card-is-re-injected-after-compaction`. Type / Effort / Deps: feature / M / 43.3 (the generator); in the `AGENTS.md` hand order it follows steward 157.3, 157.4, 158.1, 158.2 and 158.6 and precedes the 43.1 cut. Flag: `flag-exempt: detector-or-gate`.

### Living CAP citations

- spec-pyforge-scribe SCRIBE-CAP-27, amended 2026-11-30 and again the same day under ruling D42 (one invariants card of at most 2,048 bytes that restates only rules `AGENTS.md` states, each clause mapped to its section; Claude Code's `compact` hook re-injects it, documented and observed; Cursor and Antigravity carry it as always-on rules, unverified after compaction; the harnesses with no mechanism are named); no AD moves. Under ruling D46, SCRIBE-CAP-27 stays `shipped` for its built part, and each clause this Story builds is tagged `(unbuilt; Story 43.2)` until it lands. The re-review's M2 (each clause mapped, not each line) is in the same memlog decision.

## Boundaries & Constraints

**Always:**
- One source: the card. The Cursor rule is generated from it, and the Claude hook prints it.
- Each card clause is a rule `AGENTS.md` states, mapped in `CARD_ANCHORS` (one row per clause, re-review M2); the card adds no rule of its own. A card rule `AGENTS.md` lacks gets its clause in `AGENTS.md` first (step 5), or leaves the card.
- Claim re-injection only where it is documented or observed; say "unverified" otherwise.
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
**When** the card is written at `.agents/rules/invariants-card.md` (at most 2,048 bytes, `trigger: always_on`), each of its clauses maps to the `AGENTS.md` section that states it, the Cursor rule is generated from it with `alwaysApply: true`, and Claude Code prints it from a `SessionStart` hook matched on `compact`
**Then** the parity module reds a card past 2,048 bytes, a bad frontmatter, a Cursor rule that differs from the card, a missing or failing `compact` hook, a card clause with no `AGENTS.md` anchor, and an `AGENTS.md` that stops naming the card, each with a mutation case
**And** `AGENTS.md` names the card and its mechanisms in one line, the Change Log records one observed Claude Code `/compact` that re-injected the card, backed by a tracked transcript fixture whose hash, session and hook output the AC parses and whose scrub (named keys only, no home path, email or token) an AC checks, and two scribe deferred-work rows name Copilot, Codex and Devin cloud (no documented mechanism) and Cursor, Antigravity and Devin CLI (always-on, unverified after compaction)

- **AC1 — The parity module holds the card.** Red first, before the card exists: the six named tests exit 1, and the failure text names the missing card. Expected: exit 0 from the whole line.

  ```bash
  M=src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py; mkdir -p "$HOME/.cache/pyforge-preflight-tmp" && pixi run --frozen -e pyforge-scribe python -m pytest "$M::test_invariants_card_fits_with_always_on_frontmatter" "$M::test_cursor_invariants_rule_is_the_card_with_always_apply" "$M::test_claude_compact_hook_prints_the_invariants_card" "$M::test_invariants_card_repeats_no_agents_md_heading" "$M::test_every_invariants_card_clause_maps_to_an_agents_md_anchor" "$M::test_agents_md_names_the_invariants_card" -q -p no:cacheprovider > "$HOME/.cache/pyforge-preflight-tmp/43-2-ac1-red.txt" 2>&1; test $? -eq 1 && grep -q 'the invariants card .agents/rules/invariants-card.md is missing' "$HOME/.cache/pyforge-preflight-tmp/43-2-ac1-red.txt"
  ```

  Expected after: exit 0, the mutation cases included.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q
  ```

- **AC2 — The generator finds no drift.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild python scripts/harness_projection.py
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

- **AC6 — The gaps are two ledger rows.** One row names the harnesses with no mechanism; the other names the always-on rules that are unverified after compaction. Expected: exit 0.

  ```bash
  python3 -c "import sys; t=open('_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/deferred-work-ledger.md').read(); b=[x for x in t.split('\n### ') if 'invariants card' in x]; none=any(all(h in x for h in ('Copilot','Codex','Devin cloud')) for x in b); unv=any(all(h in x for h in ('Cursor','Antigravity','Devin CLI','unverified')) for x in b); sys.exit(0 if none and unv else 1)"
  ```

- **AC7 — Every named path resolves.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild governance-currency
  ```

- **AC8 — Scribe's package suite passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe pyforge-scribe-test
  ```

- **AC9 — Scribe's live-tree suite passes, PostgreSQL up first.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe-pg scribe-pg-up && pixi run --frozen -e pyforge-scribe pyforge-scribe-live-test
  ```

- **AC10 — The ledger holds its rows.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild deferred-work-check
  ```

- **AC11 — Claude Code's re-injection was observed before `done`, and the evidence is kept (review B12; third look, Low).** The Spec Change Log carries one line `observed: Claude Code <x.y.z> /compact re-injected the card: "<card item>" (session <id>, sha256 <hex>)`, and the tracked fixture of step 7 backs it:
  - the quoted text is a card item verbatim;
  - the fixture's sha256 equals the line's;
  - every entry of the fixture carries the line's session id and version;
  - after a `compact_boundary` system entry, a `hook_success` attachment named `SessionStart:compact`, exit code 0, whose command reads `invariants-card.md`, has a stdout that carries the quoted item.

  Expected: exit 0.

  ```bash
  S=_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-harness-reads-the-whole-contract-its-card/tickets/story-a-compact-invariants-card-is-re-injected-after-c-plan.md; F=src/shared/packages/pyforge-scribe/tests/fixtures/claude-compact-observed-43-2.jsonl; git ls-files --error-unmatch "$F" && python3 -c 'import hashlib,json,re,sys; S,F,C=sys.argv[1:4]; s=open(S).read(); items=[l.split(". ",1)[1] for l in open(C).read().splitlines() if re.match(r"^\d+\. ",l)]; raw=open(F,"rb").read(); e=[json.loads(x) for x in raw.decode().splitlines() if x.strip()]; b=[i for i,x in enumerate(e) if x.get("type")=="system" and x.get("subtype")=="compact_boundary"]; hk=lambda q: [x for x in e[b[0]+1:] if x.get("type")=="attachment" and x.get("attachment",{}).get("type")=="hook_success" and x["attachment"].get("hookName")=="SessionStart:compact" and x["attachment"].get("exitCode")==0 and "invariants-card.md" in x["attachment"].get("command","") and q in x["attachment"].get("stdout","")] if b else []; ok=lambda v,q,sid,h: q in items and h==hashlib.sha256(raw).hexdigest() and all(x.get("sessionId")==sid and x.get("version")==v for x in e) and bool(hk(q)); m=re.findall(r"^observed: Claude Code (\d+\.\d+\.\d+) /compact re-injected the card: \"([^\"]+)\" \(session ([0-9a-f-]{36}), sha256 ([0-9a-f]{64})\)$",s,re.M); sys.exit(0 if any(ok(*x) for x in m) else 1)' "$S" "$F" .agents/rules/invariants-card.md
  ```

- **AC12 — CI runs scribe's live tests when the card or the generator changes (review B11).** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q -p no:cacheprovider
  ```

- **AC13 — The kept transcript fixture is scrubbed (fourth look, Low).** Every entry holds only the top-level keys step 7 names, every `attachment` only its five fields, and the raw file carries no `/home/`, `/Users/`, email address, `sk-ant-`, `ghp_` or `github_pat_`. The command was run on 2026-11-30 against six scratch fixtures: a scrubbed one passes; one with a `cwd` key, a home path in `command`, an extra `stderr` field, a `ghp_` string, or no entries fails. Expected: exit 0.

  ```bash
  python3 -c 'import json,re,sys; raw=open(sys.argv[1]).read(); e=[json.loads(x) for x in raw.splitlines() if x.strip()]; top={"type","subtype","sessionId","version","timestamp","attachment"}; att={"type","hookName","exitCode","command","stdout"}; keys=all(set(x)<=top and set(x.get("attachment",{}))<=att for x in e); bad=re.search(r"/home/|/Users/|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}|sk-ant-|ghp_|github_pat_",raw); sys.exit(0 if e and keys and not bad else 1)' src/shared/packages/pyforge-scribe/tests/fixtures/claude-compact-observed-43-2.jsonl
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-scribe SCRIBE-CAP-27 (amended 2026-11-30, and again under ruling D42 the same day); no AD moves. The carve-out from scribe's Constraint *Managed block and per-tool files (SCRIBE-CAP-27)* is recorded in the same D42 memlog decision.
- Dream: `docs/dreams/pyforge-scribe.md`, the 2026-11-29 entry (its Phase 3 clause on the card) and the 2026-11-30 entry.
- Rulings: D6, D21, D31, D37 (the blocked 158.3 to 158.5 land later, each in its own PR), D42 (the SCRIBE-CAP-27 render of the review's fixes), D46 (SCRIBE-CAP-27 stays `shipped`, each 2026-11-30 clause tagged `(unbuilt; Story 43.n)`) and D47 (the re-review's fixes, M2 here), recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (section 6, Phase 3 item 14).
- Epic: Epic 43, minted with this story.
- Ledger key: `43-2-a-compact-invariants-card-is-re-injected-after-compaction`.
- Landing: one branch and one PR for the ready Phase 3 Stories (ruling D30 as amended by D37). After 43.3; its `AGENTS.md` edit (step 5) lands after steward 157.3, 157.4, 158.1, 158.2 and 158.6 and before the 43.1 cut.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5); `spec-pyforge-unifying-strategy` co-governs the parity module, and `spec-pyforge-steward` the workflow and its trigger-map test.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the Phase 3 planning commit from the station Dream's entries of 2026-11-29 and 2026-11-30 and the operator's rulings they name. Status `draft` until the Fable review passes it, then `ready-for-dev`. The ledger key starts at `backlog`; the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4).
- 2026-11-30: the Fable review of the Phase 3 chain (`5018d3cb6f`), fixes applied with the operator's rulings D37 and D42 of that day. B11: step 9 and AC12 put the card and the generator in CI's scribe trigger list. B12: the evidence table says what is proven after compaction; only Claude Code's `compact` hook is documented, and its observation now gates `done` (step 7, AC11); a second deferred-work row names Cursor, Antigravity and Devin CLI as unverified; SCRIBE-CAP-27's text follows in the D42 memlog decision. C14: a parity test pins `AGENTS.md`'s card line, so Story 43.1's cut keeps it. C15: the card is recorded as the one carve-out from the Constraint *Managed block and per-tool files*, each line mapped to its `AGENTS.md` section (`CARD_ANCHORS`), and the three rules `AGENTS.md` lacked gain their clauses there (step 5). C17: AC1 names its six tests and greps the failure text. D items: ACs run `--frozen`; the live suite starts PostgreSQL first. B1 and D37: the hand order and the landing line name the ready Stories only.
- 2026-11-30: the re-review of the fix commit (`ee376d331d`), fixes applied under the operator's rulings D46 and D47 of that day. M2: three card clauses had no `AGENTS.md` rule, and a one-phrase-per-item table passed them: item 4's "read the report a tool prints", item 6's opt-out wording (which Story 43.1 moves off the root) and item 10's general no-secret rule. Each is cut from the card, because the root has no bytes to spare (43.1, M1). "No secrets" moves to item 12, where `AGENTS.md` states it as capture hygiene. Items 2 and 11 take `AGENTS.md`'s words. `CARD_ANCHORS` now holds one row per clause (21 rows for the card's 21 clauses, each phrase checked against `AGENTS.md`). The test is renamed `test_every_invariants_card_clause_maps_to_an_agents_md_anchor`, with a mutation case for an unanchored clause. Step 5's evidence clause reads "file:line evidence", so item 5 anchors verbatim. D46: SCRIBE-CAP-27 stays `shipped`, and the clauses this Story builds read `(unbuilt; Story 43.2)` until it lands.
- 2026-11-30: the third look at `61b3b08a40`, under the operator's ruling D53 of that day. Two Lows:
  - AC11 passed on a hand-written line. Step 7 now keeps the two scrubbed transcript entries as a tracked fixture, `src/shared/packages/pyforge-scribe/tests/fixtures/claude-compact-observed-43-2.jsonl`, which joins the surface. The observed line carries the session id and the fixture's sha256, and AC11 parses the fixture.
  - The Constraint's cite reads `SPEC.md:358`.

  No CAP text moves: SCRIBE-CAP-27 already says "observed once".
- 2026-11-30: the fourth look at `af667ccc03`, under the operator's ruling D59 of that day. Low: step 7 said "those six fields" for the attachment but named five (`type`, `hookName`, `exitCode`, `command`, `stdout`), and its "no path stays" contradicted AC11, which reads the card path in `command`. Step 7 now names the five, keeps the repository-relative card path in `command`, and writes an absolute project path back as `$CLAUDE_PROJECT_DIR`. The fixture is published in a public repository, and the scrub Medium of 158.1 and 158.4 holds for it too, so a new AC13 checks it: named keys only, no home path, email address or token prefix. It was run on six scratch fixtures on 2026-11-30. The And line says so. No CAP text and no AD moves.
- 2026-12-02: built on the scribe lane after 43.3 (`8eaf103a24`). AC1 red before the card existed (the six named tests exit 1, the missing-card text present), then the parity and generator modules pass (102 tests, the mutation cases included). AC2 to AC7, AC10 and AC12 exit 0. All 21 `CARD_ANCHORS` phrases hold on the merged `AGENTS.md` (steward 158.x edits included) once step 5's three clauses and the card paragraph land. The two `win32` skip sites the hook tests carry join `tests/meta/test_live_tree_split.py`'s closed list (the command runs under `sh`). Station suites: every one passes except the base's four `pyforge-marshal-test` failures and its scribe live-tree `test_spec_not_behind_memlog` failure (memlog entries held for the end-of-PR render). AC11 (one observed Claude Code `/compact` and its scrubbed fixture) and AC13 wait on that live session, which goes through the coordinator (D73); step 8's `agy` and Cursor observations too.
- 2026-12-02: step 7's observation (AC11), run by the coordinator at the operator's request, in the scribe lane worktree at the lane tip (the compact hook registered). It ran as one Claude Code 2.1.332 session in print mode, resumed by its id across three calls: `claude -p "Say ok." --session-id <id>`, then `claude -p "/compact" --resume <id>`, then `claude -p "Quote item 3 of the invariants card verbatim." --resume <id>`. The transcript holds the `compact_boundary` system entry (manual trigger) and, after it, the `SessionStart:compact` hook's `hook_success` attachment, exit code 0, whose stdout is `.agents/rules/invariants-card.md` byte for byte. The reply quoted item 3 verbatim and named the hook as its source. Step 7 and AC11 ask for a Claude Code session in this repository that runs `/compact`, and not for an interactive one. A print-mode session resumed by one id is one session, with one id and one transcript, so AC11 holds as worded. The two entries are kept, scrubbed to the named keys, as `src/shared/packages/pyforge-scribe/tests/fixtures/claude-compact-observed-43-2.jsonl`; AC11 and AC13 exit 0. The optional `agy` `/compact` of step 8 was not run, and Cursor's on-demand compaction was not checked.
observed: Claude Code 2.1.332 /compact re-injected the card: "Write the test first and run it red before the fix; a test that passes with its fix reverted proves nothing." (session bc547e8b-ef5d-4bdc-9470-f07fc8efeadb, sha256 c010d154764898c1444dc582c31a9300a546e1a4d45aff87154f54959456f21d)

## Criteria from v6 epics.md (Story 43.2)

As an agent whose context was just compacted,
I want the dozen rules I must not break put back in front of me,
So that a long session keeps "the test fails before the change" to its end.

**Type:** feature • **Effort:** M • **Deps:** 43.3 (hand order: after steward 157.3, 157.4, 158.1, 158.2 and 158.6; before the 43.1 cut) • **FR/AD:** spec-pyforge-scribe SCRIBE-CAP-27 (amended 2026-11-30, and again under D42); FR-16 (amended with SCRIBE-CAP-27); no AD moves
**Flag:** `flag-exempt: detector-or-gate` (a session hook and the meta-test that judges it)
**Surface:** `.agents/rules/invariants-card.md`, `.cursor/rules/invariants-card.mdc`, `.claude/settings.json`, `scripts/harness_projection.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_harness_projection.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py`, `AGENTS.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/deferred-work-ledger.md`, `.github/workflows/pyforge-station-tests.yml`, `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`, `src/shared/packages/pyforge-scribe/tests/fixtures/claude-compact-observed-43-2.jsonl` (the scrubbed transcript of the observed `/compact`; third look)
**Spec:** `planning-artifacts/specs/spec-43-2-a-compact-invariants-card-is-re-injected-after-compaction.md`
**Given** compaction dropped "the test fails before the change" from the burn-down's last summary, and the harnesses differ in what they keep after compaction
**When** the card is written at `.agents/rules/invariants-card.md` (at most 2,048 bytes, `trigger: always_on`), each of its clauses maps to the `AGENTS.md` section that states it, the Cursor rule is generated from it with `alwaysApply: true`, and Claude Code prints it from a `SessionStart` hook matched on `compact`
**Then** the parity module reds a card past 2,048 bytes, a bad frontmatter, a Cursor rule that differs from the card, a missing or failing `compact` hook, a card clause with no `AGENTS.md` anchor, and an `AGENTS.md` that stops naming the card, each with a mutation case
**And** `AGENTS.md` names the card and its mechanisms in one line, the Change Log records one observed Claude Code `/compact` that re-injected the card, backed by a tracked transcript fixture whose hash, session and hook output the AC parses and whose scrub (named keys only, no home path, email or token) an AC checks, and two scribe deferred-work rows name Copilot, Codex and Devin cloud (no documented mechanism) and Cursor, Antigravity and Devin CLI (always-on, unverified after compaction)
**Status:** done

## Covers (v7 ids)

Added 2026-12-18 by scribe Story 45.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `SCRIBE-REQ-16` (FR-16). Restored on the evidence of `archive-v6/epics.md` line 1853, the archived Story's `**FR/AD:**` field: spec-pyforge-scribe CAP-27 (amended 2026-11-30, and again under D42); FR-16 (amended with CAP-27); no AD moves.
