---
title: '24.5: The BMAD v7 snapshot takes its first dated addendum'
type: chore
ticket: 5
created: '2026-12-06'
status: done
story: 24-5-the-bmad-v7-snapshot-takes-its-first-dated-addendum
spec: spec-pyforge-scribe
difficulty: 'low'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: true
surface:
  - '.claude/docs/bmad-v7-knowledge-base.md'
  - '.claude/memory/reference/bmad-v7-is-not-installed-here-before-any-work-that-names-v7.md'
  - 'docs/dreams/pyforge-steward.md'
  - '_bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-24-5-the-bmad-v7-snapshot-takes-its-first-dated-addendum.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-session-reads-one-derived-picture-of-the-b/tickets/story-every-harness-is-pointed-at-the-bmad-v7-research-plan.md
  - docs/dreams/pyforge-scribe.md
  - .claude/docs/bmad-v7-knowledge-base.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** The BMAD v7 snapshot of 2026-12-05 (Story 24.4) is the one file every harness is pointed at before it acts on a v7 name. On 2026-12-06 the operator ordered the estate to v7, and the session rehearsed a v7.2.0 install, setup and v6 cleanup on a disposable clone and read upstream again. That found one wrong fact in the snapshot: it places bmad-loop's ticket-tree mode in release 0.13.2, and upstream holds that mode unreleased. It also settled what the snapshot marked as not read, and it produced facts the snapshot lacks: each module's v7 state, how a v7 install names its sources on a private host, and what the estate's own catalog already offers. Those facts exist only in one session's conversation. The team-memory record of 2026-12-05 says neither that the move is ordered nor that a rehearsal ran.

**Approach:** Add one section, dated 2026-12-06, below the snapshot's last line, as the snapshot's own closing paragraph prescribes. Add two pointer lines to it, one in the header and one in the card for agents, so a reader meets the correction before the body. Reword the record's *How to apply* to the order to move and to the operator's ruling that the cap on the pin comes first. Record the operator's rulings on the move, and the decisions still open, on steward's Dream as a seed: they are steward's, not scribe's. No governed page changes, so no Spec surface moves.

Ledger key: `24-5-the-bmad-v7-snapshot-takes-its-first-dated-addendum`. Type / Effort / Deps: docs / S / 24.4. Flag: none (`spec-feature-flag-governance` Q1: documentation).

### Living CAP citations

- spec-pyforge-scribe SCRIBE-CAP-27 (the pitfall on the on-trigger page names this file), realized with no text change; no page changes.
- spec-pyforge-scribe SCRIBE-CAP-1 and SCRIBE-CAP-36 (the record keeps its name, its description and its one hub line), realized with no text change; no AD moves.
- spec-pyforge-scribe SCRIBE-CAP-32 bounds the Story and is not realized by it: no instruction file types an estate fact the catalog derives.

## Boundaries & Constraints

**Always:**
- Keep the snapshot's body as it was verified on 2026-12-05: delete and reword no line of it. The only lines added outside the addendum are the two pointers.
- In the addendum, mark what the session ran and saw apart from what a subagent reported and the session did not re-check, the way the body's section 8 does.
- Name each body section the addendum corrects, and give the evidence a reader can re-run.
- Record the session's recommendations as proposed, and its readings of the operator's words as readings. Only the operator's own words are a ruling; a question the operator asked is not one.
- Keep the record's `name`, `description` and hub line: only its body changes.
- Run both suites of the station before the last commit; read every verdict from its exit code, never through a pipe.

**Never:**
- Never run a BMAD install, `bmad setup` or a migration in this tree, a worktree or a loop home. The rehearsal ran on a disposable clone outside the tree.
- Never write a home-directory path in the snapshot or the record.
- Never change the root `AGENTS.md`, `docs/reference/agents-md-on-trigger.md` or `docs/reference/agent-instruction-notes.md` in this Story.
- Never change the `bmad-method` pin here, and never mint a steward capability, Story or ledger row here: this Story only seeds steward's Dream.

## Acceptance Criteria

**Given** the snapshot of 2026-12-05 places bmad-loop's ticket-tree mode in release 0.13.2 while upstream holds it unreleased, a rehearsal of 2026-12-06 on a disposable clone settled what the snapshot marked as not read, the operator ordered the estate to v7 that day and ruled that the cap on the `bmad-method` pin comes first, and the team-memory record says neither that the move is ordered nor that a rehearsal ran
**When** the snapshot gains one section dated 2026-12-06 below its last line, two pointer lines to that section (its header and its card for agents), and the record's *How to apply* is reworded to the order to move and the ruling on the cap
**Then** a session that opens the snapshot reads, before the body, that a dated addendum corrects it; the addendum names each body section it corrects, the rehearsal's commands and results, each module's v7 state on that day, which statements a subagent reported and the session did not re-check, and which are the session's reading that the operator has not confirmed; and the record states the order to move and that the cap comes first, in the operator's words
**And** no line of the snapshot's body is deleted or reworded, neither the snapshot nor the record carries a home-directory path, the root `AGENTS.md` and the on-trigger page are byte-identical and the notes page moves only its `verified:` date, the record is still linked from exactly one hub, and `governance-currency`, `spec-surface-check`, `detectors-ci` and both scribe suites pass

- **AC1 — The addendum exists once, the body lost no line, and both pointers name it.** Expected: exit 0; and exit 1 before the addendum is written (shown red in the Spec Change Log).

  ```bash
  python3 -c "import subprocess,sys,pathlib; base=subprocess.run(['git','merge-base','refs/remotes/origin/main','HEAD'],capture_output=True,text=True).stdout.strip(); f='.claude/docs/bmad-v7-knowledge-base.md'; ns=subprocess.run(['git','diff','--numstat',base,'--',f],capture_output=True,text=True).stdout.split(); t=pathlib.Path(f).read_text(encoding='utf-8'); head=t.split('\n## 0. ')[0]; card=t.split('\n### 12.1 ')[1].split('\n### 12.2 ')[0]; ok=len(ns)>=2 and ns[1]=='0' and int(ns[0])>0 and t.count('\n## 14. Addendum of 2026-12-06')==1 and 'section 14' in head and 'Section 14' in card; sys.exit(0 if ok else 1)"
  ```

- **AC2 — The addendum carries its parts, and names the body sections it corrects.** Expected: exit 0.

  ```bash
  python3 -c "import sys,pathlib; t=pathlib.Path('.claude/docs/bmad-v7-knowledge-base.md').read_text(encoding='utf-8'); a=t.split('\n## 14. Addendum of 2026-12-06')[1]; need=['### 14.1 ','### 14.2 Corrections to the body','### 14.3 ','### 14.4 ','### 14.5 ','### 14.6 ','### 14.7 ','### 14.8 ','### 14.9 ','Section 2.3','Section 7.4','Section 8.2','not re-checked','[Unreleased]']; miss=[n for n in need if n not in a]; print(miss); sys.exit(1 if miss else 0)"
  ```

- **AC3 — Neither the snapshot nor the record names a home-directory path.** Expected: exit 0.

  ```bash
  python3 -c "import pathlib,re,sys; r='.claude/docs/bmad-v7-knowledge-base.md'; files=[pathlib.Path(r)]+[p for p in pathlib.Path('.claude/memory/reference').glob('*.md') if r in p.read_text(encoding='utf-8')]; bad=[str(p) for p in files if re.search(r'/(home|Users)/[A-Za-z0-9_]', p.read_text(encoding='utf-8'))]; sys.exit(1 if bad or len(files)!=2 else 0)"
  ```

- **AC4 — The record states the order to move and the ruling on the cap, and names the addendum.** Expected: exit 0.

  ```bash
  python3 -c "import sys,pathlib; t=pathlib.Path('.claude/memory/reference/bmad-v7-is-not-installed-here-before-any-work-that-names-v7.md').read_text(encoding='utf-8'); sys.exit(0 if 'ordered the move to v7 on 2026-12-06' in t and 'Cap first: <7 now, lifted by upgrade PR' in t and 'addendum of 2026-12-06' in t and 'name: \"bmad-v7-is-not-installed-here-before-any-work-that-names-v7\"' in t else 1)"
  ```

- **AC5 — The root file and the on-trigger page did not move, and the notes page moved only its `verified:` date.** Expected: exit 0.

  ```bash
  python3 -c "import subprocess,sys; base=subprocess.run(['git','merge-base','refs/remotes/origin/main','HEAD'],capture_output=True,text=True).stdout.strip(); same=subprocess.run(['git','diff','--quiet',base,'--','AGENTS.md','docs/reference/agents-md-on-trigger.md']).returncode==0; d=[l for l in subprocess.run(['git','diff','-U0',base,'--','docs/reference/agent-instruction-notes.md'],capture_output=True,text=True).stdout.splitlines() if l[:1] in '+-' and l[:3] not in ('+++','---')]; sys.exit(0 if same and all(l[1:].startswith('verified: ') for l in d) else 1)"
  ```

- **AC6 — The parity module still holds the pitfall to its index row.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q
  ```

- **AC7 — The record is linked from exactly one hub.** Expected: exit 0.

  ```bash
  PYTHONPATH=src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py -q
  ```

- **AC8 — Every named path resolves.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild governance-currency
  ```

- **AC9 — No governed path is left unreconciled.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild spec-surface-check
  ```

- **AC10 — Scribe's package suite passes.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-scribe pyforge-scribe-test
  ```

- **AC11 — Scribe's live-tree suite passes.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-scribe pyforge-scribe-live-test
  ```

- **AC12 — The repo-scope detectors pass, chain currency and docs currency among them.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild detectors-ci
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-scribe SCRIBE-CAP-27, SCRIBE-CAP-1 and SCRIBE-CAP-36, each realized with no text change; SCRIBE-CAP-32 bounds the Story; no AD moves.
- Dream: `docs/dreams/pyforge-scribe.md`, § Realization log, the 2026-12-06 entry "the BMAD v7 snapshot takes its first dated addendum"; it follows the 2026-12-05 entry, whose constraints say the snapshot "is dated and amended only by a dated addendum".
- Rulings: the operator's words of 2026-12-06, "yes - upgrade the repository to use bmad conda-forge 7.2.0" and "we want all bmad 6 and older skills / modules removed and replaced by the latest modules - taking the entire ecosystem to v7 +"; asked "Start the addendum and Dream entry PR now?", "Yes, start"; and, asked whether the first of those meant no cap or the cap first, "Cap first: <7 now, lifted by upgrade PR".
- Epic: Epic 24, done; this Story joins it (operator ruling of 2026-10-04: a Story goes into the epic it belongs to), and the ledger roll-up reopens and closes the epic key.
- Ledger key: `24-5-the-bmad-v7-snapshot-takes-its-first-dated-addendum`.
- Landing: branch `bmad-v7-addendum-2026-12-06`, one PR, label `maintenance`.
- Spec surface: no governed page changes, so `spec-pyforge-scribe` takes no memlog line and no stamp. AC9 proves it.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-12-06: minted in the planning commit of branch `bmad-v7-addendum-2026-12-06` from the station Dream's entry of that date. The operator approved the step in the session ("Yes, start", asked whether to start the addendum and Dream entry PR); status `ready-for-dev`. The ledger key reads `backlog`.
- 2026-12-06: implemented on branch `bmad-v7-addendum-2026-12-06`, after the planning commit `5dab460b33`.
  - **The addendum.** `.claude/docs/bmad-v7-knowledge-base.md` gains section 14 (260 lines added, none deleted): the operator's rulings in short, a table of corrections that names each body section, the rehearsal's commands and results, each module's v7 state on 2026-12-06, the local skills that read v6 artifacts, how a v7 install names its sources on a private host, what the estate's catalog already offers, Skill Forge against Toolsmith, and the decisions still open. Each statement carries the body's "V" or "A" mark; the Claude Code plugin facts are "A", read by a subagent and not re-checked.
  - **The pointers.** One line in the header and one bullet in section 12.1 name section 14. No other body line changed.
  - **The record.** The *How to apply* of `.claude/memory/reference/bmad-v7-is-not-installed-here-before-any-work-that-names-v7.md` no longer says to cap the pin first; it states the ruling and names the addendum. Its name, description and hub line are unchanged.
  - **Steward's Dream.** `docs/dreams/pyforge-steward.md` gains a second entry dated 2026-12-06 with the operator's six statements in order, what the rehearsal found, the session's proposals marked as not ruled, and what is still the operator's. It is a seed: no capability, Story or ledger row.
  - **Red first.** Before the addendum was written, AC1 exited 1 on the planning commit: the snapshot had no diff against the merge-base and no section 14.
  - **Green.** AC1 exit 0 (260 added, 0 deleted), AC2 exit 0, AC3 exit 0, AC4 exit 0, AC5 exit 0, AC6 exit 0 (126 passed), AC7 exit 0 (18 passed), AC8 `governance-currency` exit 0 (13 governed documents), AC9 `spec-surface-check` exit 0 with no memlog line and no stamp, as the Binding says. Status `in-review` until the independent review, which a session that neither planned nor wrote this runs.
- 2026-12-06: the independent review of commit `9080711a67` failed the Story on two blockers and sent it back to `in-progress`. It verified the chain, the untouched body, the record, and the addendum's upstream facts and rehearsal numbers against the sources and the kept outputs. Its findings, and what each became:
  - **Blocker: a question recorded as a ruling.** Steward's Dream entry listed the operator's sixth statement under *Ruled* with its closing "is that correct" cut. It was a question, and "the 6.x companion files at the cutover" was the session's answer. The entry now quotes all six statements whole, under "The operator's words", and separates what was ruled (the move, every module with it) from what was asked for (an analysis of the route), from a statement the session checked and from a question it answered. The answer sits under *Proposed*.
  - **Blocker at that commit: the roadmap page.** The mint reopened `epic-24`, so `docs/reference/roadmap.md` was stale and `detectors-ci` exited 1 on `docs-currency` alone. It clears when the close-out returns the epic to `done`; AC12 is read on the final content.
  - **A reading recorded as a ruling.** "The cap on the pin is withdrawn" appeared in five places as the operator's. The operator's reply to "Start the bmad-method pin cap now?" began "yes" and then ordered the move. The session read that as the move replacing the cap. The addendum, the record, both Dream entries and this spec now call it the session's reading, mark it "R" in the addendum, and list it as open. "The pin and the tree move in one change" is likewise a proposal: neither check was run.
  - **Dropped words.** The fourth statement is quoted with its closing clause, "do deep analysis on what i should do". The addendum no longer says a route "must serve" Nebari: the operator asked that it be kept in mind.
  - **Seven facts corrected in the addendum.** `bmad status` reads the records with a 3-second timeout and the startup check with 2.5 seconds, and `startup_check.py` takes `--no-network`; the drift check is doctor's; the header pointer also names sections 8.4, 9 and 10; the utility skills' `main` last changed on 2026-06-28; 36 scripts across the 44 installed skills declare dependencies, `tiktoken` among them; the Frame specification's repository redirects to the one the operator named; CIS is six agents and four workflows. The addendum also gives the counting pattern of 14.5, the two specs with no `status`, the Skills CLI page that documents manifest discovery, and bmad-loop's refusal of a tracker store and of a workspace of several repositories.
  - **Not verified by the reviewer:** the Skills CLI's run-time results and the hook's refusal of a commit in the clone (no output was kept), and every "A" line.
- 2026-12-06: the same reviewer re-checked the fix commit `dc86202621` and passed it with no blocker. It compared the six quoted statements with the operator's messages (spelling only), found no sentence that still states the cap's withdrawal, or the pin moving with the tree, as the operator's or as verified, and confirmed each corrected fact against its source. It accepted that the roadmap page clears at the close-out, on the condition that `detectors-ci` is read on the close-out content before the push. Its follow-ups, each applied in the close-out commit:
  - Section 14.8 marked the fate of the two 6.x companion files "V". The files' state is "V"; that they stay until the cutover is the session's answer to the operator's question, now marked "R".
  - The TEA matrix is regenerated, since the fix commit edited the Story block.
  - This spec read `in-progress` on the commit handed to the re-check; the ladder's `in-review` was skipped there.
- 2026-12-06: status `done`, the last change before the PR (the team record `flip-the-story-to-done-before-asking-to-merge`): the ledger key is promoted through the worktree's own Tier-3 feed and `sprint-ledger-sync`, the roll-up closes the epic key again, the epics.md Status line reads done, and the station's TEA matrix lists the story.
- 2026-12-06: after the close-out commit `c8645af2b7`, and before the push, the operator settled the open reading: "Cap first: <7 now, lifted by upgrade PR". The session's first reading was wrong. The addendum (14.1, the 14.2 row, 14.3, 14.9 and the header pointer, which no longer names section 10), the record, both Dream entries, the Story block and this spec now state the ruling in the operator's words. AC4 changed with it: it had required that the record not say "cap first"; it now requires the order to move, the ruling on the cap and the addendum's name. Steward's entry gains the statement as (g). The cap itself is not this Story's: it is steward's next change. All twelve ACs are read again on this content, and the reviewer re-checks the delta, before the push.
- 2026-12-06: the reviewer's re-check of `4f50e6733c` failed it on one blocker: the addendum (14.1), the record and steward's entry each stated the pin as capped already (the addendum and steward's entry: "is capped below 7 now"; the record: "is capped below 7"), while `pixi.toml` still floors it with no ceiling and no steward Story exists. All three now say the pin "is to be capped below 7 first, by its own steward Story, not yet minted". The reviewer found the ruling quoted exactly in all eight places, AC4 sound (exit 0 on this content, exit 1 on the record as it was before), the header pointer accurate, and the three earlier follow-ups done. A full local `pr-preflight` had exited 0 on `4f50e6733c`; it is run again on this content before the push.
- 2026-12-06: the reviewer passed `11d07bd97f` with one nit, a misquote in the entry above, corrected in this commit, which changes no other file. A full local `pr-preflight` exited 0 on `11d07bd97f` and is run once more on this last commit before the push. Review history: failed on `9080711a67`, passed on `dc86202621`, failed on `4f50e6733c` after the operator's ruling on the cap, passed on `11d07bd97f`.
- 2026-12-06: the operator asked that the cap ride with this PR ("can we include the pin cap here - so that the next pr is all about execution / upgrading the fleet / repo ecosystem to v7"). The cap is steward Story 100.8, on the same branch; this Story still changes no pin. Its three files now say the cap landed, where they said it was not yet minted: the addendum's 14.1 and two rows of 14.2 (one new: the body missed that the pin policy had held the package as `never-move` since 2026-12-04), the record's *Why* and *How to apply*, and the header pointer, which names section 10 again. The reviewer re-checks this content with Story 100.8.
- 2026-12-06: two more Stories joined the branch on the operator's rulings (steward 100.9, core 6.12.4; steward 100.10, Skill Forge 12.0.0), and this Story's files follow the state they leave. The addendum's 14.1 gains the two rulings and the finding behind the second (any core apply moves the Skill Forge skills to upstream's default branch); its 14.4 rows for the installer, the core and Skill Forge say what is installed since that day; its card pointer and the record say the same. AC5 changed: `docs/reference/agent-instruction-notes.md` lists the library catalog under `sources:`, the catalog gained the new clauses, and the page's `verified:` date had to move (the notes page was re-read; no other line changed). AC5 now holds the root file and the on-trigger page to byte identity and the notes page to that one line. The reviewer re-checks this content with Stories 100.9 and 100.10.

## Criteria from v6 epics.md (Story 24.5)

As a session on any harness that reads the BMAD v7 snapshot before it acts on a v7 name,
I want the snapshot to carry what a rehearsal and a second read of upstream found, apart from its dated body,
So that I do not plan on a fact the snapshot has wrong, and I know the operator has ordered the move.

**Type:** docs • **Effort:** S • **Deps:** 24.4 • **FR/AD:** spec-pyforge-scribe SCRIBE-CAP-27 (the on-trigger pitfall names this file; no page changes), SCRIBE-CAP-1 and SCRIBE-CAP-36 (the record keeps its name, description and hub line), each realized with no text change; SCRIBE-CAP-32 bounds it (no estate fact is typed in an instruction file); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: documentation)
**Surface:** `.claude/docs/bmad-v7-knowledge-base.md`, `.claude/memory/reference/bmad-v7-is-not-installed-here-before-any-work-that-names-v7.md`, `docs/dreams/pyforge-steward.md` (the operator's rulings on the move, a seed)
**Spec:** `planning-artifacts/specs/spec-24-5-the-bmad-v7-snapshot-takes-its-first-dated-addendum.md`
**Given** the snapshot of 2026-12-05 places bmad-loop's ticket-tree mode in release 0.13.2 while upstream holds it unreleased, a rehearsal of 2026-12-06 on a disposable clone settled what the snapshot marked as not read, the operator ordered the estate to v7 that day and ruled that the cap on the `bmad-method` pin comes first, and the team-memory record says neither that the move is ordered nor that a rehearsal ran (the station Dream's entry of 2026-12-06; operator ruling "Yes, start")
**When** the snapshot gains one section dated 2026-12-06 below its last line, two pointer lines to that section (its header and its card for agents), and the record's *How to apply* is reworded to the order to move and the ruling on the cap
**Then** a session that opens the snapshot reads, before the body, that a dated addendum corrects it; the addendum names each body section it corrects, the rehearsal's commands and results, each module's v7 state on that day, which statements a subagent reported and the session did not re-check, and which are the session's reading that the operator has not confirmed; and the record states the order to move and that the cap comes first, in the operator's words
**And** no line of the snapshot's body is deleted or reworded, neither the snapshot nor the record carries a home-directory path, the root `AGENTS.md` and the on-trigger page are byte-identical and the notes page moves only its `verified:` date, the record is still linked from exactly one hub, and `governance-currency`, `spec-surface-check`, `detectors-ci` and both scribe suites pass
**Status:** done
