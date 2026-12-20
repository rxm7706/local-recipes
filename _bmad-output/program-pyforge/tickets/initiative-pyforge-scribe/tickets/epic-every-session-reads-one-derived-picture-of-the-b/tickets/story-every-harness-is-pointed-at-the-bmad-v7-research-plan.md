---
title: '24.4: Every harness is pointed at the BMAD v7 research once'
type: chore
ticket: 4
created: '2026-12-05'
status: done
story: 24-4-every-harness-is-pointed-at-the-bmad-v7-research-once
spec: spec-pyforge-scribe
difficulty: 'low'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: true
surface:
  - '.claude/docs/bmad-v7-knowledge-base.md'
  - 'docs/reference/agents-md-on-trigger.md'
  - 'docs/reference/agent-instruction-notes.md'
  - '.claude/memory/reference/'
  - '.claude/memory/hubs/skills-tooling.md'
  - '.claude/memory/MEMORY.md'
  - 'docs/dreams/pyforge-steward.md'
  - '_bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-pyforge-scribe/.memlog.md'
  - 'scripts/.spec-surface-baseline.json'
  - '_bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-24-4-every-harness-is-pointed-at-the-bmad-v7-research-once.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/archive-v6/epics.md
  - docs/dreams/pyforge-scribe.md
  - docs/reference/agents-md-on-trigger.md
  - docs/reference/agent-instruction-notes.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** BMAD-METHOD shipped v7.0.0 on 2026-11-29 and v7.2.0 on 2026-12-04. v7 replaces the v6 installer, the YAML configuration, `epics.md`, `sprint-status.yaml` and `bmad-spec`; the estate runs the 6.12 line. The live docs site describes v7, and `docs/reference/agent-instruction-notes.md` still calls it the place to read 6.12 behaviour. No instruction file, on-trigger row or team-memory record names v7 or says it is not installed here. A session asked to "upgrade to v7", or one that meets a v7 name, has no pointer and can run a v7 command against a v6 tree.

**Approach:** Track the read-only research pass of 2026-12-05 as one dated snapshot, `.claude/docs/bmad-v7-knowledge-base.md`, beside the 6.11-era upstream snapshot the same folder holds. Point every harness at it once by three routes that already reach every session: one Known-pitfalls entry with its index row on `docs/reference/agents-md-on-trigger.md` (the root's Read-on-trigger table points once at that index), one corrected line in the BMAD documentation note, and one team-memory record under the `skills-tooling` hub. That hub's trigger, in the index every session imports, gains "a BMAD v7 name" beside "a BMAD upgrade". The root `AGENTS.md` does not change.

Ledger key: `24-4-every-harness-is-pointed-at-the-bmad-v7-research-once`. Type / Effort / Deps: docs / S / —. Flag: none (`spec-feature-flag-governance` Q1: documentation).

### Living CAP citations

- spec-pyforge-scribe SCRIBE-CAP-27 (the on-trigger page and the documentation note), realized with no text change.
- spec-pyforge-scribe SCRIBE-CAP-1 and SCRIBE-CAP-36 (one record, linked from one hub), realized with no text change; no AD moves.
- spec-pyforge-scribe SCRIBE-CAP-32 bounds the Story and is not realized by it: no instruction file types an estate fact the catalog derives.

## Boundaries & Constraints

**Always:**
- Keep the root `AGENTS.md` byte-identical: rulings D48 and D52 hold its Read-on-trigger table at nine rows and one pointer row.
- Word the pitfall as a dated finding. The installed BMAD version is the estate catalog's to state (SCRIBE-CAP-32), so no instruction file types it.
- Name a v7 skill in an instruction file in plain text, never as a backticked `bmad-*` token: `governance-currency` reads a backticked one as a name that must resolve here.
- Keep the snapshot dated: a later upstream release is a dated addendum or a new snapshot.
- Keep the snapshot out of `planning-artifacts/research/`: it is upstream knowledge for agents, not research that feeds this chain's brief.
- Capture the team-memory record with `scribe capture --type reference --hub skills-tooling --description`, one rule, no home-directory path.
- Run both suites of the station before the last commit; read every verdict from its exit code, never through a pipe.

**Never:**
- Never run a BMAD install, `bmad setup` or a migration in this Story.
- Never add a row to the root `AGENTS.md` Read-on-trigger table, and never reword one of its `When` cells.
- Never hand-edit `SPEC.md`, `sprint-status-ledger.yaml` or `docs/reference/bmad-estate-llms-full.md`.
- Never do the move to v7 here, and never cap the `bmad-method` pin here: both are steward's. This Story only seeds them on steward's Dream.

## Acceptance Criteria

**Given** BMAD-METHOD v7 shipped on 2026-11-29, the estate runs the 6.12 line, the live docs site describes v7, and no instruction file, on-trigger row or team-memory record names v7
**When** the research snapshot of 2026-12-05 is tracked beside the 6.11-era one, the on-trigger page gains one Known-pitfalls entry with its index row, the BMAD documentation note says which line the live docs describe and names the snapshot, and one team-memory record is captured under the `skills-tooling` hub, whose trigger gains a v7 name
**Then** an agent that opens the on-trigger index on a v7 name, the `skills-tooling` hub on a BMAD upgrade or a v7 name, or the BMAD documentation note reads that v7 is not installed here and where the research is; scribe's parity meta-test fails when the pitfall has no index row; and the team-memory index meta-test passes with the record linked from exactly one hub
**And** the root `AGENTS.md` is byte-identical, no instruction file types the installed BMAD version, neither the snapshot nor the record carries a home-directory path, and `governance-currency`, `spec-surface-check`, `detectors-ci` and both scribe suites pass

- **AC1 — The parity module holds the pitfall to its index row.** Expected: exit 0; and exit 1 naming the pitfall when its index row is removed (shown red in the Spec Change Log).

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q
  ```

- **AC2 — The routes name a snapshot that exists, and the imported index names the trigger.** Expected: exit 0.

  ```bash
  python3 -c "import pathlib,sys; r='.claude/docs/bmad-v7-knowledge-base.md'; rd=lambda p: pathlib.Path(p).read_text(encoding='utf-8'); page=rd('docs/reference/agents-md-on-trigger.md'); index=page.split('\n## Index\n')[1].split('\n## ')[0]; notes=rd('docs/reference/agent-instruction-notes.md'); hub=rd('.claude/memory/hubs/skills-tooling.md'); mem=[l for l in rd('.claude/memory/MEMORY.md').splitlines() if 'hubs/skills-tooling.md' in l]; recs=[p for p in pathlib.Path('.claude/memory/reference').glob('*.md') if r in p.read_text(encoding='utf-8')]; ok=pathlib.Path(r).is_file() and 'BMAD v7 is not installed here' in index and '### BMAD v7 is not installed here' in page and r in page and r in notes and len(recs)==1 and recs[0].name in hub and len(mem)==1 and 'BMAD v7 name' in mem[0]; sys.exit(0 if ok else 1)"
  ```

- **AC3 — The root file did not move.** Expected: exit 0.

  ```bash
  git diff --quiet "$(git merge-base refs/remotes/origin/main HEAD)" -- AGENTS.md
  ```

- **AC4 — Neither the snapshot nor the record names a home-directory path.** Expected: exit 0.

  ```bash
  python3 -c "import pathlib,re,sys; r='.claude/docs/bmad-v7-knowledge-base.md'; files=[pathlib.Path(r)]+[p for p in pathlib.Path('.claude/memory/reference').glob('*.md') if r in p.read_text(encoding='utf-8')]; bad=[str(p) for p in files if re.search(r'/(home|Users)/[A-Za-z0-9_]', p.read_text(encoding='utf-8'))]; sys.exit(1 if bad or len(files)!=2 else 0)"
  ```

- **AC5 — The record is linked from exactly one hub.** Expected: exit 0.

  ```bash
  PYTHONPATH=src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py -q
  ```

- **AC6 — Every named path resolves.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild governance-currency
  ```

- **AC7 — No governed path is left unreconciled.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild spec-surface-check
  ```

- **AC8 — Scribe's package suite passes.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-scribe pyforge-scribe-test
  ```

- **AC9 — Scribe's live-tree suite passes.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-scribe pyforge-scribe-live-test
  ```

- **AC10 — The repo-scope detectors pass, chain currency and docs currency among them.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild detectors-ci
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-scribe SCRIBE-CAP-27, SCRIBE-CAP-1 and SCRIBE-CAP-36, each realized with no text change; SCRIBE-CAP-32 bounds the Story; no AD moves.
- Dream: `docs/dreams/pyforge-scribe.md`, § Realization log, the 2026-12-05 entry "every harness can reach what the estate knows about BMAD v7"; it extends § 2026-09-29 *Every session knows the BMAD estate it stands on*.
- Rulings: the operator's words of 2026-12-05, "we want claude, other agents, agents.md and future sessions to be aware and know the knowledge, documents and how to use bmad 7", and "Yes, land it" when asked whether to land it through a Dream, Spec and Story. Rulings D48 and D52 (scribe Story 43.1) bound where the trigger may sit.
- Epic: Epic 24, done since 2026-09-29; this Story joins it (operator ruling of 2026-10-04: a Story goes into the epic it belongs to), and the ledger roll-up reopens and closes the epic key.
- Ledger key: `24-4-every-harness-is-pointed-at-the-bmad-v7-research-once`.
- Landing: branch `bmad-v7-knowledge-2026-12-05`, one PR, label `maintenance`.
- Spec surface: the two pages this Story edits are in `spec-pyforge-scribe`'s surface, so its memlog gains one `Surface reconcile` line for each, named by its full path, and the Spec takes a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-12-05: minted in the planning commit of branch `bmad-v7-knowledge-2026-12-05` from the station Dream's entry of that date. The operator approved the route in the session ("Yes, land it", asked whether to land the knowledge base through a Dream, Spec and Story); status `ready-for-dev`. The ledger key reads `backlog`: the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4). The session first proposed a row in the root `AGENTS.md`; reading `test_agents_md_points_once_at_the_on_trigger_index` showed rulings D48 and D52 hold that table at nine rows and one pointer row, so the trigger is planned on the on-trigger page instead, and the record under `planning-artifacts/research/` rather than `docs/reference/`, whose README admits descriptions of what exists and no plans.
- 2026-12-05: implemented on branch `bmad-v7-knowledge-2026-12-05`, after the planning commit `772990af9e`.
  - **The record.** `research/technical-bmad-v7-knowledge-base-2026-12-05.md` (999 lines) is the research pass's document with three changes for a tracked, public file: research frontmatter, the clone command's home-directory path replaced by a placeholder, and its last section rewritten to name the three routes below. One finding was corrected against this tree: `[dev] skill = "bmad-dev-auto"` in the loop policy is an adapter discriminator (the on-trigger page's own pitfall), not a name a move would change.
  - **The routes.** `docs/reference/agents-md-on-trigger.md` gains the pitfall *BMAD v7 is not installed here* and its index row. `docs/reference/agent-instruction-notes.md` § *BMAD Method Documentation* no longer says the live docs describe the installed line; a second bullet names the record. `scribe capture --type reference --hub skills-tooling` wrote `.claude/memory/reference/bmad-v7-is-not-installed-here-before-any-work-that-names-v7.md` and its hub line.
  - **Red first.** With the pitfall heading on the page and no index row, AC1's `test_agents_md_points_once_at_the_on_trigger_index` exits 1: "index has no row for the pitfall BMAD v7 is not installed here". The check is the one Story 43.1 wrote; this Story adds no test.
  - **Green.** AC1 exit 0 (126 passed), AC2 exit 0, AC3 exit 0 (the root `AGENTS.md` is byte-identical to the merge-base), AC4 exit 0, AC5 exit 0 (18 passed), AC6 `governance-currency` exit 0 (13 governed documents). Status `in-review` until the independent review, which a session that neither planned nor wrote this runs.
- 2026-12-06: the independent review of commit `b2a7a83b16` failed the Story on one blocker and sent it back to `in-progress`. It checked more than thirty of the snapshot's upstream claims against the release bodies and the files at tag `v7.2.0` and found no substantive mismatch. Its findings, and what each became:
  - **Blocker: the record dated the research stage past the brief.** A file under `research/` dated 2026-12-05 against a brief of 2026-11-28 fires chain-currency's `research→brief` edge, and a local `detectors-ci` confirmed it (exit 1). The file is upstream knowledge for agents and feeds no brief, so it moves to `.claude/docs/bmad-v7-knowledge-base.md`, beside `.claude/docs/bmad-method-llms-full.txt`, and loses its research frontmatter. No brief, PRD or spine is re-stamped, since none was reconciled against anything.
  - **The memlog and the stamp.** `spec-surface-check` read clean only because scribe's baseline was already behind its memlog. The memlog gains a `Surface reconcile` line for each of the two governed pages, and `spec-pyforge-scribe` takes a scoped stamp.
  - **An unsupported date.** "The live docs describe v7 since 2026-11-29" was not established; the notes and the Dream entry now say "describes v7, not the installed line (checked 2026-12-05)".
  - **A trigger nothing always-loaded fired on.** The index row is read only once the on-trigger page is open. `.claude/memory/MEMORY.md`, which every session imports, now names "a BMAD v7 name" on the `skills-tooling` line, and the hub's own `Read when:` line says the same.
  - **SCRIBE-CAP-32.** It bounds the Story and is not realized by it; the Dream entry, the Story block and this spec say so.
  - **Seven corrections in the snapshot.** 640 numbered epics, not 651, and warden's 37, not 38 (the first count took every `## Epic ` heading); 1,072 files at the tag, not 1,073; `planned` and `backlog` are board states before a plan exists, not plan statuses; setup owns `_bmad/config.toml` and does not overwrite its keys; only a spec folder with `stories.yaml` sends its `SPEC.md` to the archive; `bmad-testarch-atdd` and `-ci` are removed, not renamed; and the rehearsal's use of the Skills CLI no longer cites a hook that does not run in an operator terminal.
  - **Epic 24's intro** gains a dated note for its fourth story; **AC4** now reads the team-memory record as well; **AC10** names `detectors-ci`.
  - **The unbounded `bmad-method` pin** (`pixi.toml` floors it with no ceiling while conda-forge publishes 7.x) is not this Story's to change. Disposition: fixing next, as its own steward Story and PR. The session's next-step box of 2026-12-05 offered "Cap pin first" beside landing this knowledge, and the operator answered "Yes, land it".
- 2026-12-06: the same reviewer re-checked the fix commit `cfc1299c87` and passed it with no blocker. It compared each of the 21 baseline entries the scoped stamp moved with `origin/main`: all are main's content or this branch's own two pages and memlog. It read the two memlog lines as bookkeeping lines, and the move to `.claude/docs/` as a sound home that the folder's own precedent supports. Its follow-ups, each applied:
  - The rehearsal steps in the snapshot again say "operator terminal", and now say why: a session's working directory does not follow a `cd` out of its folders, so the two `npx skills add` lines would install into the real checkout.
  - The Story block's Then and And clauses match this spec; the snapshot's route table names the widened hub trigger; the documentation note says "the 6.11-era snapshot".
  - The pin has a live owner record: a dated seed on `docs/dreams/pyforge-steward.md`, in two parts (the cap, then the move), not yet distilled.
  - The documentation note's last wording fix landed after the first stamp, and `spec-surface-check` exited 2 on it. A third `Surface reconcile` line names the page, and the Spec was stamped again.
  - **Green on the final content.** AC1 exit 0 (126 passed), AC2, AC3 and AC4 exit 0, AC5 exit 0 (18 passed), AC6 exit 0, AC7 exit 0, AC8 exit 0 (468 passed, 5 skipped), AC9 exit 0 (293 passed, 1 skipped). AC10 is read from the full local preflight this branch runs before its PR, after `docs/reference/roadmap.md` is regenerated for the new story.
- 2026-12-06: status `done`, the last change before the PR (the team record `flip-the-story-to-done-before-asking-to-merge`): the ledger key is promoted through the worktree's own Tier-3 feed and `sprint-ledger-sync`, the roll-up closes the epic key again, the epics.md Status line reads done, and the station's TEA matrix lists the story.

## Criteria from v6 epics.md (Story 24.4)

As a session on any harness that meets a BMAD v7 name, or is asked to move the estate to v7,
I want one index row, one pitfall and one team-memory record that name the tracked v7 research,
So that I learn what v7 is, and that it is not installed here, before I run a v7 command.

**Type:** docs • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-scribe SCRIBE-CAP-27 (the on-trigger page and the documentation note, realized, no text change); SCRIBE-CAP-1 and SCRIBE-CAP-36 (the record and its hub line, realized); SCRIBE-CAP-32 bounds it (no estate fact is typed); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: documentation)
**Surface:** `.claude/docs/bmad-v7-knowledge-base.md`, `docs/reference/agents-md-on-trigger.md`, `docs/reference/agent-instruction-notes.md`, `.claude/memory/reference/`, `.claude/memory/hubs/skills-tooling.md`, `.claude/memory/MEMORY.md`, `docs/dreams/pyforge-steward.md` (a seed for the pin cap and the move)
**Spec:** `planning-artifacts/specs/spec-24-4-every-harness-is-pointed-at-the-bmad-v7-research-once.md`
**Given** BMAD-METHOD v7 shipped on 2026-11-29, the estate runs the 6.12 line, the live docs site now describes v7, and no instruction file, on-trigger row or team-memory record names v7 (the station Dream's entry of 2026-12-05; operator ruling "Yes, land it")
**When** the research snapshot of 2026-12-05 is tracked beside the 6.11-era one, the on-trigger page gains one Known-pitfalls entry with its index row, the BMAD documentation note says which line the live docs describe and names the snapshot, and one team-memory record is captured under the `skills-tooling` hub, whose trigger gains a v7 name
**Then** an agent that opens the on-trigger index on a v7 name, the `skills-tooling` hub on a BMAD upgrade or a v7 name, or the BMAD documentation note reads that v7 is not installed here and where the research is; scribe's parity meta-test fails when the pitfall has no index row; and the team-memory index meta-test passes with the record linked from exactly one hub
**And** the root `AGENTS.md` is byte-identical (rulings D48 and D52 hold its trigger table at nine rows and one pointer row), no instruction file types the installed BMAD version, neither the snapshot nor the record carries a home-directory path, and `governance-currency`, `spec-surface-check`, `detectors-ci` and both scribe suites pass
**Status:** done
