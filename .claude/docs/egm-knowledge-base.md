# EGM knowledge base (the Elephant-Goldfish Model plugin, as installed)

Captured 2026-12-24 from the installed plugin's own files, on the operator's request that agents here become expert
users of EGM, as they are for BMAD and conda-forge.
It describes one copy of the code: the plugin `egm@egm`, version string `0.2.0`, commit `b60338c` of
`google/elephant-goldfish-model` (2026-12-22). On 2026-12-24 that was also the newest commit on upstream's `main`.
Research was read-only: no EGM skill or reviewer ran for this page, and nothing was installed or switched on.
Agents: read section 1 before any review, then section 4 for the stage you are in. Read section 11 once.
Planning sets (Dream, PRD, spine, tickets): section 10. The station command: section 9.
If you learned EGM from an older copy, read section 12. When the installed commit changes, section 13 says what to do.

How to read the sources beside each fact:

- `I:` is a path in the installed plugin, relative to `<plugin root>`. `I: docs/claude.md § Reviewer isolation` is one.
- `R:` is a path in this repository.
- **[reading]** marks this repository's advice or inference, not upstream's text. "Unverified" means nobody checked it.

## 0. Sources and coverage

| Source | What | Extent |
|---|---|---|
| `I: skills/` | All nine `SKILL.md`, the `references/` files, `TEST.md` of review, loop, resolve and router | whole; `test_scenarios.yaml` not read |
| `I: resources/` | `execution_instructions.md`, `formats/` (resolver, classic, openspec), five document standards | whole |
| `I: agents/`, `I: .claude-plugin/` | Ten personas, ten Claude adapters, both manifests | whole |
| `I: docs/` | `claude.md`, `harnesses.md`, `faq.md`, `getting_started.md`, `index.md`, `privacy.md`, `directory.md` | whole; `releases.md` in part |
| `I: docs/designs/` | `review.md`, `lite.md` whole; `architecture.md`, `synthesizer.md`, `brainstorm.md`, `draft.md`, `drift_report.md`, `openspec.md`, `egm_router.md`, `egm_resolve_walkthrough.md` in part | the other 18 not read |
| `I: docs/` for other hosts | `codex.md`, `copilot.md`, `cursor.md`, `muse.md`, `opencode.md`, `opencode_v2.md` | not read for this page |
| `I: docs/site/` | Pages on the router, review loop, drift, workflow, skills, one guide | those pages |
| `I: README.md`, `AGENTS.md`, `TESTING.md` | Overview, contributor rules, test record | whole |
| Release notes of `v0.1.0`, `v0.1.1`, `v0.2.0` | `gh release view` | whole |
| `R:` the challenge command | `cli/challenge.py`, `adapters/challenge_harness.py` whole; `core/challenge.py` lines 1 to 745 of 1,326 | as listed |
| `R:` policy, flags, glossary, station skill, Dream entry of 2026-11-01, EGM audits | Section 9 names each file | the EGM parts |
| This machine | `claude --version`, `claude plugin list`, `installed_plugins.json` | the `egm` entries |

Not covered: `egm.dev`, the launch blog post and the founding essay were not opened. Every statement about what a stage
does is what the text says, not an observation.

## 1. Operating card for agents

### 1.1 When EGM fits

| Use it | Do not use it |
|---|---|
| An uncertain or consequential design, where rework would cost more than the review (`I: docs/faq.md`) | A small, well-understood change: use the normal workflow, or `egm-lite` (`I: docs/faq.md`; section 5) |
| An existing design document, README or plan saved as Markdown, to check against the code (`I: README.md`) | A session that cannot start fresh subagents: stop and say so (`I: resources/execution_instructions.md § Subagent Delegation`) |
| A document whose author and reviewer would otherwise share one conversation | A code diff: use this repository's `bmad-code-review` [reading]. Only `egm-lite` reviews diffs in EGM |
| Another kind of document, with reviewers and standards you choose: `egm-review-loop` (`I: README.md`) | A merge gate. EGM is advisory here (`R:` marshal `glossary.md § Challenger vocabulary`) and replaces neither tests nor human judgment (`I: README.md`) |

### 1.2 Who may know and do what (`I: README.md § How it works`; `I: docs/claude.md § Reviewer isolation`)

| Role | Knows | Does | Never does |
|---|---|---|---|
| Elephant: the main session | The project, the requirements, the earlier decisions | Drafts, starts the reviewers, writes the report files, classifies findings, applies approved edits | Reviews in place of a Goldfish. A review in the lead's own context is not a Goldfish review |
| Goldfish: a fresh subagent | Only its task: persona, standard, scope, named context files | Reads, searches the code, returns findings | Edits, runs shell commands, opens URLs, sees the conversation |
| The human | The goals and the constraints that matter | Chooses the preset, decides each finding, approves the design | Is not bypassed. "Auto accept" is the human's reply, not the agent's choice |

### 1.3 How to run a review in Claude Code, step by step

Follow the installed `egm-review/SKILL.md`. These steps are its order, with what an agent here must add.

1. **Check the host.** Claude Code must be 2.1.271 or later (`I: docs/claude.md`). The agent list must show
   `egm:egm-inventive-catalyst`. If it does not, the session loaded an older copy: stop and tell the operator [reading].
2. **Find `<plugin root>`.** In Claude Code's `installed_plugins.json`, take the `installPath` of the `egm@egm` entry
   whose `gitCommitSha` starts with `b60338c`. There are several entries, and most point at an older copy (section 12).
   Never guess a cache version or search for another copy (`I: docs/claude.md § Invocation and resources`).
3. **Read five files, in this order**, and stop if one of the last two cannot be read:
   `docs/claude.md`; `skills/egm-review/SKILL.md`; `resources/execution_instructions.md`, except its drafting-only
   section; `resources/formats/resolver.md`; and the Format Module it selects, here `resources/formats/classic.md`.
   Read them as files: the `Skill` tool refuses every EGM skill. A person can type `/egm:egm-review <path>` instead.
4. **Take one target.** Ask for the path if it is missing. It must be one `.md` file. A folder or a `.toml` file is not
   a valid design target (`I: resources/formats/resolver.md § Target Path Classification`, priority 7).
5. **Ask for `GoldfishContext`** in plain chat if the operator said nothing about it. "No additional context" is an
   answer. Say that files the target links to are added by themselves (step 9). Ask one question, then end the turn.
6. **Check the inputs.** List every input with its type (`text`, `image`, `attachment`), confirm that each can be read,
   and record the counts. If one is missing or unreadable, stop before any reviewer starts.
7. **Settle the preset.** If the operator gave a `Step`, use it. If not, show the four options of section 4.3 as one
   single-select question and wait.
8. **Bind the scope** as the Format Module says (section 4.4), and fix the report folder (section 1.5). Tell the
   operator both.
9. **Add linked files once**, just before the first stage that takes `GoldfishContext`. Files the target links to join
   it by themselves if their real path lies inside the working directory. List links that leave it, and URLs, and ask
   which to include. Save an approved URL as a file and pass the path.
10. **Run Stages 5, 6, 7, 8 and 9 in that order**, by the table below. For each stage: start its reviewers together in
    one message, wait for every one, write the stage's report file, give its path, show the checkpoint, and only then
    start the next stage. Skip Stage 9 when the target has no implementation plan, and say so.
11. **Stages 7 and 9, unless `uninterrupted`:** read `skills/egm-review-loop/SKILL.md` and
    `skills/egm-resolve/SKILL.md` and follow them in the main thread. The operator approves before any edit.
12. **Re-audit a stage at most once.** Record what stays open as an accepted trade-off.
13. **Report** the file paths, the count by severity and the status of each reviewer. Do not paste findings in chat.

| Stage | Reviewers (agent types) | Reads | Standard | Report file |
|---|---|---|---|---|
| 5 Initial zoom out | `egm:egm-zoom-out` and `egm:egm-inventive-catalyst` | Whole file, `GoldfishContext` | `zoom-out-standard.md` for zoom-out; the catalyst carries its own pattern list | `zoom_out_report.md`, both reviewers in it |
| 6 Comprehension | `egm:egm-comprehension`, started directly | Whole file. No `GoldfishContext` | None, on purpose | `comprehension_report.md` |
| 7 Critic | `egm:egm-design`, `egm:egm-structural`, `egm:egm-style` | `FeatureRange`, `GoldfishContext` | `feature-spec-standard.md` for design and structural; none for style | `critic_report.md` |
| 8 Intermediate zoom out | `egm:egm-zoom-out`, a new one | Whole file, `GoldfishContext`, and the path of `zoom_out_report.md` | `zoom-out-standard.md` | `intermediate_zoom_out_report.md` |
| 9 Implementation readiness | `egm:egm-implementation-readiness`, `egm:egm-codebase-details`, `egm:egm-style` | `DetailedRange`, with `FeatureRange` read-only; `GoldfishContext` | `implementation-readiness-standard.md` for the first two; none for style | `implementation_readiness_report.md` |

Sources: `I: skills/egm-review/SKILL.md § Stage Specifications`; `I: resources/formats/classic.md § Review Scope
Mapping`. Standards live in `<plugin root>/resources/document_standards/`.

### 1.4 What each reviewer is given

A reviewer's task holds these fields and nothing else. The names are upstream's
(`I: skills/egm-review-loop/SKILL.md § 2.2`, *Direct Dispatch*; the personas' `REVIEW` section).

```text
Mode: REVIEW
Persona: <plugin root>/agents/design_critic.md
Standard: <plugin root>/resources/document_standards/feature-spec-standard.md
ActiveScopeFiles: <absolute path> (lines 1-412)
ReadOnlyContextFiles: none
RelativeRoot: <absolute path of the repository root>
GoldfishContext:
- <absolute path of each context file>
Read the persona first, then the target and the standard. Return findings in the persona's REVIEW format.
```

- `ActiveScopeFiles` is what the reviewer judges. `ReadOnlyContextFiles` belongs to the format: a reviewer may read it
  and never reports against it. In a single-file review it is used in Stage 9 only, for the `FeatureRange` lines.
- `GoldfishContext` is the reading list the operator approved, plus the linked files. It is a separate field
  (`I: docs/designs/synthesizer.md § Inter-Agent Communication Contract`).
- `RelativeRoot` lets the reviewer cite repository-relative paths. In a worktree, use the worktree's root [reading].
- Leave `Standard` out for comprehension, style and the catalyst. Leave `GoldfishContext` out for comprehension.
- Pass absolute paths. A reviewer that cannot read its persona, target or standard must report an incomplete review.
- A constraint the reviewer must respect, or an assumption it must challenge, is stated openly as a review criterion
  (`I: docs/claude.md § Reviewer isolation`; `I: docs/harnesses.md § Delegation`).

Never give a reviewer:

- the conversation, or a summary of it;
- the author's reasoning, unless the document itself holds it. Upstream's words are "do not copy parent deliberation";
- the lead's own suspicions or a leading question. "Is the retry limit stated?" is a criterion. "I think the retry
  limit is wrong, do you agree?" is not [reading];
- the findings of earlier reviews. The one exception is Stage 8, which receives `zoom_out_report.md`;
- a URL, memory, logs or unrelated history;
- a document the operator did not name and the target does not link.

### 1.5 The report folder

Upstream's default is the working directory. A line `EGM artifact directory: <path>` in the operator's prompt, or in
`CLAUDE.md` or `AGENTS.md`, moves the reports. A path in an instruction file that ends outside the working directory,
after symlinks, needs the operator's confirmation, and the answer is not remembered. A path in the prompt needs none
(`I: docs/harnesses.md § Artifact Directory`).

**In this repository [reading].** No tracked instruction file sets that line (checked 2026-12-24), and a review in the
working directory leaves untracked files at the repository root. Propose a new folder under
`_bmad-output/projects/<station slug>/implementation-artifacts/egm/`, the Tier-3 place the station command uses, and get
the operator's yes. Never track it. In a worktree that folder is a symlink out of the tree and the file tools refuse it,
so write through the shell (`R: AGENTS.md § Known pitfalls`). The synthesizer has `Write` and no shell, so start the
reviewers directly and write the reports from the main session.

### 1.6 Do and do not

Do:

- Start a new reviewer for each stage and each re-audit. Never fork the conversation, never resume a reviewer.
- Write the comprehension report with the reviewer's two paraphrase sections first, word for word, then the findings.
- Retry a failed or silent reviewer once. If it fails again, record it as `not run`, never as "zero findings".
- Check each Blocker and Major for a citation: target path plus a heading or a short quote. If it has only line
  numbers, find the text. If you cannot, mark the finding `unverified` (section 7.3).
- Check a finding against the text or the code before you propose a fix. Severity runs loud: of the 139 high findings
  of this repository's 2026-11-05 audit, none stayed high after triage
  (`R:` marshal `research/egm-audit-2026-11-05.md § Fleet totals`).
- Tell the operator the number of reviewers, and of linked files, before a large run (section 8).

Do not:

- Start reviewers of two stages together. Uninterrupted mode skips the human checkpoints, not the order.
- Change a severity on your own. Contest the finding and give the reason.
- Contest a comprehension gap. If a fresh reader could not follow it, the document lacks context.
- Edit any file but the target when you resolve findings.
- Praise or apologise in chat. The skill bans flattering adjectives and apologies.
- Upgrade the plugin, or turn on a switch, in the middle of a review.
- Run `egm-bootstrap` on this repository, or create a `docs/designs/` or `openspec/` folder in it (section 5).

## 2. The model

EGM is an implementation of spec-driven development, based on an essay by Dave Rensin
(`I: docs/designs/architecture.md § Overview`). Three roles carry it (`I: docs/index.md`):

- **The Elephant** remembers everything. It is a session loaded with the system's history, user journeys and structure,
  used to explore a problem and draft the specification.
- **The Goldfish** starts with a fresh conversation. It reviews the output without access to how it was made. "Fresh"
  is about the conversation, not about evidence: a Goldfish may read the code (`I: docs/site/workflow.md`).
- **The human** owns the outcome. AI is a tool for exploring and reviewing, not a decision-maker.

The failure it answers (`I: docs/designs/review.md § The Problem`): a session that both writes and reviews a plan
confirms its own assumptions. It takes what it holds in memory to be obvious from the text, leaves invented facts
unchecked, and approves plans that lack file paths or tests.

Two consequences decide most practical questions [reading]. The value is in what the reviewer does *not* know: each
sentence of background a lead adds removes a chance to see that the document lacks it. And the document is under test,
not the idea in the lead's head: if the answer is only in chat, the finding is right.

## 3. What is in the plugin

### 3.1 Skills

The command form in Claude Code is `/egm:<skill>`, for example `/egm:egm-review` (`I: README.md`). A person types it. An
agent reads the skill's `SKILL.md` and follows it.

| Skill | Purpose |
|---|---|
| `egm` | The router: picks or resumes one of the skills below from the task and the files at hand |
| `egm-brainstorm` | Tests an idea with fresh reviewers and writes a concept brief |
| `egm-draft` | Turns a brief or notes into a specification, stage by stage |
| `egm-review` | Reviews one design in five stages |
| `egm-review-loop` | Runs chosen reviewers with chosen standards, in rounds |
| `egm-resolve` | Classifies findings, gets decisions, applies approved edits |
| `egm-lite` | Checklist, execution and review for a small change |
| `egm-drift-report` | Compares documents with the current source code |
| `egm-bootstrap` | Writes or corrects `README.md` contracts over a source tree |

A tenth skill, `egm-in-chat`, lies in `I: openai/skills/` for ChatGPT. It is not a skill of the Claude package.

### 3.2 Reviewers and helper agents

The registered type is `egm:` plus the agent's name. The persona file often has another name, so build its path from
this table.

| Agent | Persona file in `agents/` | One line |
|---|---|---|
| `egm-zoom-out` | `zoom_out.md` | Is it needed, is it simple, does something already do it. Must search the code for reuse |
| `egm-inventive-catalyst` | `inventive_catalyst.md` | Trade-offs accepted too early, with one of ten patterns that avoid them and the pattern's price. Advisory: Major or Nit only, or "No false compromise detected" |
| `egm-comprehension` | `comprehension.md` | A naive reader: paraphrases first, then finds undefined project terms. Takes no codebase context |
| `egm-design` | `design_critic.md` | Unproven claims, failure modes, limits, gaps against the standard |
| `egm-structural` | `structural.md` | Headings, layout, tables and links against the standard |
| `egm-style` | `style.md` | Fluff, jargon, unmeasured claims, caveats no reader can act on. Leaves requirement keywords, scenario steps, identifiers and task boxes alone |
| `egm-implementation-readiness` | `implementation_readiness.md` | Could someone code this now without making a design choice |
| `egm-codebase-details` | `codebase_details.md` | Does the text match the code; do cited files and functions exist |
| `egm-synthesizer` | `synthesizer.md` | Starts reviewers, removes duplicates, writes the report. Not a reviewer |
| `egm-bootstrap-orchestrator` | `bootstrap_orchestrator.md` | Splits a tree and coordinates README workers. Not a reviewer |

### 3.3 Document standards

| Standard, in `resources/document_standards/` | The bar | Used by |
|---|---|---|
| `zoom-out-standard.md` | Solves the root problem in the simplest way, reuses what exists, stays at design altitude. A document that does not say what and why fails at once | Stages 5 and 8 |
| `feature-spec-standard.md` | A stranger can follow the feature, the reason and the trade-offs. Alternatives are mandatory, each rejected for a stated reason. Risks and limits are named | Stage 7 |
| `implementation-readiness-standard.md` | No design choice is left to the implementer. Exact repository-relative paths, fit for a write allowlist; precise steps; named tests; each phase buildable | Stage 9 |
| `re-implementation-standard.md` | A reader could write identical code from the document alone | No stage. Stage 6 must not use it |
| `heilmeier-standard.md` | Eight questions for a project proposal | No stage; available to `egm-review-loop` |

### 3.4 Format Modules

A Format Module says which files a stage reads, what may be edited, and which checks the lead runs. The resolver picks
one, and only the two built-in modules may load (`I: resources/formats/resolver.md`).

| Module | Target | Scope | Structural reviewer | Outside tool |
|---|---|---|---|---|
| `classic` | One `.md` file outside `openspec/` | Line ranges of that file | Runs | None |
| `openspec` | A change folder `openspec/changes/<slug>/` | Several files: proposal, design and delta specs together; `tasks.md` for Stage 9; the base specs read-only | Skipped; the lead runs `openspec validate` and header checks instead | The `openspec` command, 1.2.0 or later and below 2.0.0 |

This repository has neither `docs/designs/` nor `openspec/`, so every review here names its target and is `classic`. The
rest of this page describes `classic`, unless it says otherwise.

The resolver never loads a module supplied by a repository, nor one named in `CLAUDE.md` or `AGENTS.md`. So nobody can
teach EGM the BMAD layout by adding a file here (section 10).

## 4. The review protocol in full

Source for this section: `I: skills/egm-review/SKILL.md`, `I: skills/egm-review-loop/SKILL.md`,
`I: skills/egm-resolve/SKILL.md` and `I: resources/formats/classic.md`, except where another is named.

### 4.1 Inputs

| Input | Required | Meaning |
|---|---|---|
| `TargetFile` | yes | The path of the design document |
| `GoldfishContext` | no | The reviewers' reading list. An empty list, or "no additional context", counts as given |
| `Attachments` | no | Diagrams, screenshots or data files |
| `Step` | no | A preset or a single stage. If absent, the human chooses |

### 4.2 The input check and the linked files

Before the preset question, the lead lists every input with its type and identity, confirms that each can be read, and
records the result. One absent or unreadable input stops the run
(`I: resources/execution_instructions.md § Input Preflight & Verification`).

Linked files are handled later: once, right before the first stage that takes `GoldfishContext`, and again when the
scope grows. The lead reads the target's links, skips anchors, and resolves relative links from the target's folder.
Files that exist and whose real path lies inside the working directory join `GoldfishContext`. Links that lead outside,
and URLs, are listed for the human to choose. In a run with nobody to ask, they stay out, and the report says which.

Planning documents here link a great deal: one PRD measured on 2026-12-24 holds 48 links to other pages. Count them
first and tell the operator what the rule would add [reading].

### 4.3 Presets

| `Step` value | Option shown to the human | Runs |
|---|---|---|
| `interactive` | Interactive review with all review rubrics | Split, then 5, 6, 7, 8, 9, with a checkpoint after each |
| `uninterrupted` | Consolidated report with all review rubrics | Split, then 5 to 9 without pauses, then one consolidated report |
| `feature_spec` | Feature spec only | 5, 6, 7, 8 over the whole file, with checkpoints, then stop |
| `implementation` | Implementation plan only | Split, confirm `DetailedRange`, then 9 only |
| `5`, `6`, `7`, `8` or `9` | (none) | That stage alone |

The question is a single-select with one question. No option carries a "(Recommended)" label. Finish file reads and
writes in an earlier step, then ask alone: some hosts run a question beside other tool calls without waiting
(`I: docs/harnesses.md § Question Gates`).

### 4.4 The semantic split

The lead looks for the heading `## Detailed Implementation Plan`, or `## Implementation Plan`, `## Work Breakdown` or
`## Implementation Steps`.

| What it finds | What it does |
|---|---|
| One clear heading at line L | `FeatureRange` is 1 to L-1, `DetailedRange` is L to the end. Says so in chat and goes on |
| Several candidates | Asks one question: the likeliest line, or custom ranges |
| No plan | Says so. `FeatureRange` is the whole file, `DetailedRange` is N/A. Stage 9 is skipped |

### 4.5 The stages

| Stage | Purpose | Points that are easy to miss |
|---|---|---|
| 5 | Is the approach right and simple, before anyone spends time on detail | Two reviewers in parallel, one report. Keep "No false compromise detected" when the catalyst says it |
| 6 | Can a stranger follow the document on its own | Never through the synthesizer, whose report would drop the paraphrase. No standard and no context files |
| 7 | Attack the design, its structure and its wording | Interactive: through `egm-review-loop` in the main thread. Uninterrupted: one pass, no loop |
| 8 | Remove what the fixes of Stages 6 and 7 added without need | Receives the Stage 5 report and looks at additions, so that accepted decisions are not raised again (`I: docs/designs/review.md`) |
| 9 | Could the implementer start now | A file the plan will create is not a finding. The `FeatureRange` lines may be read, not judged |

Reviewers inside one stage run in parallel. Stages never overlap. Uninterrupted mode does not change that
(`I: docs/claude.md § Invocation and resources`). A stage's reviewers can be started in two ways:

- **Directly**, from the main session, which then writes the report. This suits this repository (section 1.5).
- **Through `egm:egm-synthesizer`.** Name the scope, the reviewers, their standards, `GoldfishContext`, the report
  folder and the stage's report file name in its task. Without a name it writes `goldfish_review_report.md`. Its
  summary must give `completed` or `not run` for each reviewer; one with no status counts as `not run`.

### 4.6 Checkpoints

After each stage the agent gives the report path and asks one question.

- Stages 5, 6 and 8: go to the next stage; the author edits first, then the stage runs again; or pause.
- Stages 7 and 9: go on (after 9, conclude); resolve findings with the agent; the author edits by hand, then the stage
  runs again; or pause.
- After Stage 8 with no plan in the document, the first option is to conclude and begin implementation planning.

"Pause" stops at once and keeps every report. When the author says the edits are done, read the target again, compute
the line ranges again, treat new links by section 4.2, and repeat the stage.

### 4.7 The uninterrupted flow

Run the stages in order without checkpoints and write each stage's own report. Then write
`consolidated_review_report.md`, in this order: an **Intent Check** that carries the two paraphrases of Stage 6 word
for word; a table of severity by file; the merged findings by priority; and a traceability matrix from raw findings to
merged actions. Section 7.3 has the citation rule for this file. Each stage's reviewers run once: no loop and no edit.

### 4.8 The review loop

`egm-review-loop` drives Stages 7 and 9, and also works alone on any document. Alone, it takes the target,
`SemanticTarget` (a description of the section, or `full file`), `Reviewers`, `Standards` (a map from reviewer to
standard) and `GoldfishContext`. It shows the plan and asks for a yes before it starts. A name with a slash in it is
read as a path, so a standard can be a file of your own.

One round: read the target again and compute the lines again; start the reviewers; give each finding an id,
`<reviewer>-<round>-<n>`; retry a failed reviewer once, then record it as `not run`; hand the list to `egm-resolve`;
stop and wait. Another round starts only when the human asks for it.

| Term | Rule |
|---|---|
| Settled | A contested finding, or one recorded without a fix. A later reviewer who raises it again does not reopen it |
| Fixed | Not settled. If a later reviewer raises it at the same place, reopen it |
| Clean round | No unsettled Blocker or Major, and no reviewer `not run`. Judged before the round's fixes |
| Converged | Two clean rounds in a row |
| Cap | Five rounds. Here, and on churn, list what is open and ask one question: accept, continue, or go back to drafting |
| Churn | A new finding sits on an applied fix, and undoing the fix would resolve it |

**Two caps.** Inside `egm-review`, a stage may be re-audited once. For Stages 7 and 9 that means the whole loop can run
once more (`I: docs/faq.md`). To keep a review affordable here, run each stage once and re-audit once, and start a
further round only when the operator asks [reading].

### 4.9 Resolve

`egm-resolve` runs in the session that wrote the document, because that session knows the reasons. Each finding gets
exactly one category:

| Category | When | What follows |
|---|---|---|
| `PROPOSE FIX` | The finding is valid | An exact replacement text or structural change |
| `CONTEST` | The finding is wrong, and the proof is something the reviewer could read | Cite the file and symbol, or the decision in the document |
| `ESCALATE` | The finding is wrong, but the proof lies outside every file the reviewer could read | State the fact and give it to the human. No fix |
| `DECLINE` | A Nit | Recorded, not fixed, unless the fix is worth it |

Rules that bind the lead: "This was intentional" is not evidence. A wish to contest is not evidence that the reviewer is
wrong. Do not add text only to satisfy a reviewer; add it when a human reader needs it.

The lead writes `goldfish_review_report.md`, lists escalated items first in chat, and stops with no tool call. The human
answers in one of five ways: comment on the file, "auto accept" (applies `PROPOSE FIX` items only), "continue" (no
changes), "interactive breakdown" (one item at a time, edits at the end), or an instruction of their own.

Edits stay inside the target, and inside the active line range. A fix that belongs in another document is outside this
boundary: hand it to that document's owner. After the edits, check that the file still reads well and put
`Status: resolved` at the top of the report.

## 5. The other skills

| Skill | Use it for | Writes | Notes |
|---|---|---|---|
| `egm` | Not knowing which skill fits | Nothing by itself | Honours a skill the user names in full. Then an active workflow's own trigger, then an action word (`/egm:egm review`). Asks one question if the next step is unclear. Grants no approval |
| `egm-brainstorm` | An idea that is not yet a design | `concepts_brief.md` in the report folder | Open questions over several turns, a stated hypothesis, a yes from the human, then seven lenses at once with `Mode: BRAINSTORM` (every reviewer but style) |
| `egm-draft` | A brief or notes to turn into a design | `design_draft.md`, then `docs/designs/<feature>.md` | One stage at a time, each approved. Never picks between defensible architectures: shows up to three and asks. Writes no code. Ends by listing contradictions between brief and draft |
| `egm-lite` | A small change, refactor, bug fix or spec revision; a diff or pull request to review | `egm_lite_checklist.md`, sometimes `egm_lite_alternatives.md`, and the change itself | Phases started by the human's words: critique, `checklist`, optional `goldfish` or `review`, `exec`, then a diff review by a fresh subagent. Severity is P0 to P3. It edits code |
| `egm-drift-report` | Documents that may no longer match the code | `<YYYY-MM-DD>_DRIFT_REPORT.md` | Reads documents one after another in the main session; starts no reviewer. Each difference cites the design line and the code evidence, gets a priority and a class (missing, intentional, unexplained) and one proposed action. Edits nothing |
| `egm-bootstrap` | A source tree without documentation | A `README.md`, or another `target_filename`, in each code directory | More than 15 directories needs approval. At most five workers. Runs no repository code. Never commits. Lists what it could not cover |

Sources: the `SKILL.md` of each skill. In this repository:

- The Dream entry that brought EGM here says `egm-bootstrap` is never run on this repository, because a README sweep
  reds `governance-currency` and the docs map (`R: docs/dreams/pyforge-marshal.md`, entry of 2026-11-01, *Constraints*).
- The same entry leaves `egm-brainstorm` and `egm-draft` unwired: BMAD skills own ideation and drafting here. Both would
  also write into `docs/designs/`, which does not exist here. Creating it, or `openspec/`, would change how the resolver
  classifies this repository.
- `egm-lite` goes from a chat request to code. Work here starts from a Dream, a Spec and a Story
  (`R: AGENTS.md § Dream-first workflow`), so use it only if the operator asks for it by name [reading].

## 6. Claude Code specifics

| Topic | Fact | Source |
|---|---|---|
| Minimum version | Claude Code 2.1.271, for `omitClaudeMd`. Older versions are not a verified Goldfish environment | `I: docs/claude.md` |
| Reviewer adapters | All eight declare `tools: [Read, Grep, Glob]`, `model: inherit`, `omitClaudeMd: true`. Each reads its persona from `agents/` first | `I: .claude-plugin/agents/` |
| Synthesizer adapter | `tools: [Agent, Read, Grep, Glob, Write]`, `model: inherit`. It does **not** set `omitClaudeMd`; the reviewers it starts keep their own setting | the adapter file |
| Synthesizer and folders | Name the report folder in its task: it never sees a line from the user's prompt. That it writes only the report is an instruction, not a limit the host enforces | `I: docs/claude.md § Reviewer isolation` |
| What isolation covers | No parent conversation. No user, project or local instruction files. Managed policies still apply | the same |
| What isolation does not cover | The file system. A reviewer can read any accessible file, `AGENTS.md` included | the same |
| `${CLAUDE_PLUGIN_ROOT}` | Claude Code fills it in inside plugin skill and agent bodies. In a file you open yourself it stays a placeholder: use the root from section 1.3. Never resolve `../../` against the working directory | `I: docs/claude.md`; `I: resources/execution_instructions.md § Plugin-Root Resource Paths` |
| Nesting | Up to three levels by default, so the synthesizer can start reviewers | `I: docs/harnesses.md § Delegation` |
| Same-named files | Never use a workspace file in place of a bundled persona, standard or Format Module | `I: resources/execution_instructions.md` |
| Annotations | Claude Code has no artifact comments. The human edits the file, adds `<!-- -->` notes in it, or answers in chat | `I: docs/claude.md` |
| Expected warning | `claude plugin list` notes that the default `agents/` folder is ignored. The manifest lists the adapters, which carry the read-only tools. Look into any other plugin error | the same |

**Permissions.** Personas and standards lie outside the project. EGM installs no approval hook, so the host may ask
before it reads them. A headless run needs `Read(...)` rules on the plugin's `agents/`, `docs/`, `resources/` and
`skills/` folders, with only the version segment as a wildcard. Never turn permission checks off and never allow every
plugin. `--add-dir` also extends edit access, so it is no read-only substitute (`I: docs/claude.md`). This repository's
tracked `.claude/settings.json` holds no such rule; the station command makes its own (section 9).

**Claude Cowork.** The package is the same. Subagents there cannot start subagents, so start reviewers from the main
session. Reviewer isolation is unverified on that surface (`I: TESTING.md § Harness Test Record`).

## 7. Output format

### 7.1 Files

The five stage files are in the table of section 1.3. `comprehension_report.md` opens with the headings **What this
proposes** and **How the existing system works, per this document**, copied word for word from the reviewer, and keeps
them when there are no findings. Two more files: `consolidated_review_report.md` (uninterrupted flow) and
`goldfish_review_report.md` (written by `egm-resolve`, and by a synthesizer that was given no name).

A file shows that a step started, not that it finished. Before anyone implements, confirm that no step is pending and
that a human approved the design (`I: docs/getting_started.md § What to Run Next`).

### 7.2 A finding

Reviewers answer in plain language. Every persona asks for a severity, the affected scope as
`<repo-relative-path> (lines X-Y, <section>)`, and a rationale. For a stage report use the synthesizer's layout
(`I: agents/synthesizer.md`, *Format Review Report*), also when the lead writes it [reading]:

1. a **Target** line with file and line range;
2. a **Summary** table: severity, count, affected files;
3. a **Reviewer Status** table: `completed` or `not run`;
4. the findings, Blockers first: a heading with issue and severity, then **Reviewer Lens**, **Affected Scope**,
   **Discrepancy Description** and **Rationale & Recommendation**.

| Marker | Meaning (`I: docs/designs/synthesizer.md`) |
|---|---|
| 🔴 Blocker | Architectural flaw, unaddressed single point of failure, missing file target, dependency that cannot be met |
| 🟡 Major | Incomplete error handling, unstated scaling assumption, missing verification plan |
| 🟢 Nit | Small clarity, wording or format issue |

Three fixed gradings (`I: agents/comprehension.md`, `I: agents/codebase_details.md`): a section the comprehension
reviewer cannot paraphrase is a Blocker; a statement about current behaviour that the code contradicts is a Blocker; a
plan that lists files without marking each `Create`, `Modify` or `Delete` is one Major.

### 7.3 Citations and the traceability matrix

- In `consolidated_review_report.md`, every Blocker and every Major carries a checkable citation or the word
  `unverified`. A citation is the target's path plus a section heading or a short quote. Line numbers alone are not
  enough: find the heading or the quote first. A Nit may go without
  (`I: skills/egm-review/SKILL.md § Subflow: Uninterrupted Full Flow`).
- The rule is written for that one file. Apply it to every stage report here [reading]: evidence read in the session is
  this repository's rule too (`R: AGENTS.md § Behavioural guidelines`, item 4).
- The lead has an evidence rule of its own: a `CONTEST` must cite something the reviewer could read.
- Upstream asks for a matrix from raw findings to merged actions and gives no columns. A workable set [reading]: raw
  finding id, stage, reviewer, severity, merged action, citation.

## 8. Cost and limits

### 8.1 How many reviewers (`I: docs/faq.md`, `I: docs/getting_started.md`)

| Run | Reviewers, at least |
|---|---:|
| Uninterrupted review of a document with an implementation plan | 10 |
| The same without a plan, or `feature_spec` | 7 |
| `implementation` (Stage 9 alone) | 3 |
| Each further round of Stage 7 or 9 | 3 more |
| Brainstorm, one pass | 7 |

The synthesizer adds one agent for each stage that uses it, and may start two copies of each reviewer. A failed reviewer
is started once more. An interactive review can start many more than 10.

### 8.2 Tokens, time and model

- **Two measured runs** (`I: docs/faq.md`), each a single run and each made before Stage 5 had two reviewers. Claude
  Code 2.1.325 on a 169-line design without a plan: 6 reviewers, 20,196 to 38,044 tokens each, 176,520 in total, 27 to
  44 seconds each. Antigravity CLI, brainstorm through review on a small test design: 309,915 tokens, 1,398.7 seconds.
- **What nobody measured:** an interactive review, the review loop, and any price in money.
- **What drives the cost:** the number of reviewers, the length of the target, which every reviewer reads, and the size
  of `GoldfishContext`, which every reviewer but comprehension reads.
- **Usage limits:** a review can stop halfway on a plan with a limit. Run the remaining stages later, one at a time,
  with `Step`.
- **Model choice: upstream gives no guidance.** The adapters say `model: inherit`, so a reviewer runs on the session's
  model. In the measured Claude Code run the reviewers "were set to Sonnet by hand" under an Opus session, so another
  model is possible. No text recommends or forbids it.
- **This repository's own figures** come from the station command on the older plugin copy. The 2026-11-05 sweep took 26
  runs, 2 h 44 min and $45.11 at catalog rates, for 1,057 findings. Checking its 139 high ones cost $36.29 more
  (`R:` marshal `research/egm-audit-2026-11-05.md`). Plan for triage to cost about as much as the review [reading].

### 8.3 Limits

- **No recorded run covers this commit on Claude Code.** The test record's Claude Code row is version 2.1.308 on
  2026-10-22, "Pass after fix": the first attempt broke the stage order, and a rerun with nine reviewers held it. That
  is older than the catalyst and the Format Modules (`I: TESTING.md § Harness Test Record`).
- That row does record a pass for both kinds of isolation: no parent conversation, and no project `CLAUDE.md`. For Codex
  and Antigravity, leaks of instruction files into reviewers are reported upstream (`I: docs/harnesses.md`).
- Cowork and ChatGPT Work have open gaps. Standalone Antigravity IDE has no fresh-subagent tool and is unsupported.
- EGM's write limits are instructions. Whether a write outside them is refused depends on the host's permissions
  (`I: docs/designs/architecture.md § Phase 5`).

## 9. This repository's wrapper: `marshal factory challenge`

Sources: `R: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/challenge.py`, `core/challenge.py`,
`adapters/challenge_harness.py`; `R:` the `pyforge-marshal` skill's `SKILL.md`, *Before `marshal factory challenge`*;
the capabilities are MARSHL-CAP-298 to MARSHL-CAP-303. Where the glossary and the code differ, the code is given here.

### 9.1 What it is, compared with the plugin's protocol

| Point | The plugin's `egm-review` | The station command |
|---|---|---|
| Who leads | Your main session | A separate, paid Claude Code session that marshal starts from a temporary folder outside the repository |
| Reviewers | All eight, stage by stage | Five. `structural` and `style` are refused, because they would fault every ticket for not being an EGM design document. The synthesizer is never used. The catalyst is unknown to the code |
| Order | 5, 6, 7, 8, 9 | One stage per run. Its reviewers run in parallel. The stages are different reviews, not a sequence |
| Standards | EGM's own | This repository's. A path under EGM's `document_standards` is refused |
| Context | Approved files and linked files | Target, station glossary, Dream (whole, or one dated entry), standard. Instruction files, memlogs and team memory are blocked from reading, the target excepted |
| Scope | A Format Module's | Slices cut by `--section` and `--dream-section` |
| Model | Inherited from your session | `[challenge].model`, which must differ from every model the station's sessions write with |
| Report | Markdown files | `report.json`: id, reviewer, severity, claim, evidence |
| Severity | Blocker, Major, Nit | `high`, `medium`, `low`, mapped in that order |
| Paraphrase | Kept in the report | Lost: the report holds findings only |
| Failed reviewer | Retry once, then `not run` | A report that leaves out a reviewer is unevaluable, exit 1. The prompt asks for no retry |
| Fixes | `egm-resolve` edits the target | `resolve` never edits it. Accepted findings go to `bmad-agent-po` |

A run is a Goldfish review in EGM's sense, with fresh and isolated reviewers, but not EGM's five-stage protocol. Do not
report one as the other.

### 9.2 Stages

| `--stage` | Target | Reviewers | Default standard | Ceiling |
|---|---|---|---|---:|
| `mint` | The station's initiative ticket, or a slice of its capability lines | zoom-out, design, comprehension | The initiative template of `bmad-agent-po`, and `CHAIN-STANDARD.md` | 3600 s |
| `decompose` | The initiative's `tickets.toml`, or an epic range of it with its files | implementation-readiness, codebase-details | `CHAIN-STANDARD.md` and the initiative ticket | 3600 s |
| `readiness` | One Story's plan, or its `<slug>-result.md` when the Story has no plan | implementation-readiness | `.agents/skills/bmad-agent-dev/references/factory-contract.md` | 600 s |
| `drift` | An epic (`--epic <n>`): its tickets and the source paths they name | codebase-details, zoom-out | The initiative ticket | 3600 s |
| `rules` | A rules file: `AGENTS.md`, the chain standard or a station skill | zoom-out, design, comprehension | `CHAIN-STANDARD.md` | 3600 s |

`mint`, `decompose` and `readiness` accept only a target inside the `--project` station's initiative folder. `--audit`
sweeps the repository's rules and every station's newest slice; it starts one paid session for each review. The chain
standard is `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md`.

### 9.3 Switches and policy

| Switch | Needed for | State in `dev`, `staging`, `production` on 2026-12-24 |
|---|---|---|
| `pyforge.marshal.egm_challenge` | Every use, `resolve` included | off, off, off |
| `pyforge.marshal.egm_policy_block` | Every review | off, off, off |
| `pyforge.marshal.egm_dispatch_readiness` | The readiness check before a dispatch | off, off, off |
| `pyforge.marshal.egm_retro_drift` | `--stage drift` | off, off, off |
| `pyforge.marshal.egm_audit` | `--audit` | off, off, off |
| `pyforge.marshal.egm_resolve_bridge` | `resolve` | off, off, off |

Source: `R: src/platform/config/flag-overlays.json`; the defaults in `flags.json` beside it are also `off`. The
`[challenge]` block of a station's `marshal-policy.toml` takes these keys. An unknown key or a malformed value drops the
whole layer.

| Key | Meaning | Default |
|---|---|---|
| `enabled` | Turns the block on | `false`. No block means off |
| `stages` | Stages the block allows. Only the dispatch hook reads it; a run by hand does not check it | none |
| `reviewers.<stage>` | Replaces a stage's reviewers | the table above |
| `model` | An Anthropic entry of marshal's `model_cost_catalog`, not a model the station's sessions use | required |
| `standards.<stage>` | Replaces a stage's standards with repository paths | the table above |
| `artifact_dir` | Report folder, relative, without `..` | `implementation-artifacts/egm` |
| `plugin_version` | The pinned EGM version | `0.1.0` |
| `timeout_s.<stage>` | Ceiling in seconds | 600 for readiness, 3600 for the rest |

### 9.4 What it would do against the installed copy

Read from the code, not run. Each row assumes that the rows above it are solved.

| Check | Result on 2026-12-24 |
|---|---|
| The switches | All off: refuses with exit 2 and writes nothing |
| An enabled `[challenge]` block | None of the eight stations has one, nor has `_bmad-output/policy-defaults.toml`: refuses |
| The version pin | Refuses. The pin is `0.1.0`, and the install entries hold two versions. The check wants every entry at the pin, so raising the pin alone does not help: the 25 older entries must go too |
| The cached manifest | Would pass with the pin at `0.2.0`. It compares the version string, not the commit |
| Reviewer adapters | Would pass: the five it uses still hold the name, `omitClaudeMd: true` and read-only tools it looks for |
| Claude Code floor | Passes: 2.1.353 is installed, 2.1.271 is needed |
| The prompt | Unverified. The installed personas inspect `Mode` and expect a scope (`ActiveScopeFiles`, `ReadOnlyContextFiles`, `RelativeRoot`). The prompt gives neither: it passes bare paths and asks three general questions |
| The catalyst | Cannot be used. The code knows five personas and refuses a policy block that names another |

A plugin refusal leaves a journal entry under Tier 3. Turning the command on is the operator's decision, never a step
inside a review, and each run is a paid session: run it only when asked.

### 9.5 Results

Reports land in `_bmad-output/projects/<slug>/implementation-artifacts/egm/<run>/report.json`, untracked. Exit 0: a
report was written, and findings never change the code. Exit 1: unevaluable. Exit 2: refused. A session that changes the
working tree makes its report untrusted. `marshal factory challenge resolve --project <slug> --report <path>
--accept ID[:NOTE] --reject ID[:REASON]` records the decisions in the report, prints each accepted finding, and writes
nothing else. One drift between texts: the glossary says `readiness` reads a plan against "v7's plan template"; the code
reads `factory-contract.md`.

## 10. Reviewing a BMAD planning set with EGM

**This section is this repository's reading, not upstream's.**

### 10.1 What the Format Modules allow

A BMAD set spreads one design over several files: the Dream, a PRD, an architecture spine, an initiative ticket with
capability lines, epics, and Stories. Under BMAD 7.3 a Story may carry a plan, a result file, or both over its life; a
planning set does not require a plan for every Story.

- **EGM will not take the set as one target.** Only an OpenSpec change folder is a multi-file target. Any `.md` file
  outside `openspec/` is `classic`: one file. A folder, or `tickets.toml`, is not a valid target.
- **The set cannot be taught to EGM from here.** The resolver refuses modules that a repository supplies.
- **The headings do not match.** The PRD, spine, epic, Story ticket and Story result file looked at for this page hold
  none of the four headings of section 4.4. So `classic` gives each of them a `FeatureRange` and no `DetailedRange`,
  and the plugin's own `egm-review` skips Stage 9 on each of them when run as a single-file `classic` target. This
  repository's planning-set reading in section 10 is separate: it still runs Stage 9 on a Story's result file when that
  Story has no plan (row 5c below).
- **Neighbour documents go in `GoldfishContext`.** `ReadOnlyContextFiles` is bound by the Format Module, not by the
  lead.

The `openspec` module shows how upstream treats a set when it knows the layout: proposal, design and requirements are
judged together, tasks are judged separately in Stage 9, and the base documents are read and never judged. The mapping
below copies that order, one file at a time.

### 10.2 The mapping

Finish resolving one document before the next starts, so that the next reviewer's context is the corrected text.

**Planning-set review** (rows 1 to 4 and the Story ticket in row 5a) names one of: the initiative ticket, an epic file,
or a Story's ticket file (`.md` beside `tickets/`, not its plan or result file). **Story-level readiness** (rows 5b and 5c) names
the Story's plan when one exists, otherwise that Story's `<slug>-result.md`. When a Story has no plan, treat its result
file as the status file as well as the readiness and Story-level review target.

| Order | `TargetFile` | Run | `GoldfishContext` | Why |
|---|---|---|---|---|
| 1 | The PRD | `egm-review`, `Step: feature_spec` | The Dream entry it realizes; the product or station glossary | Problem, goals, scope and requirements. No implementation plan |
| 2 | The architecture spine | `egm-review`, `Step: feature_spec` | The PRD; the glossary; source files it cites as existing | The closest match to EGM's design document: decisions, boundaries, threats, alternatives |
| 3 | The initiative ticket, one Spec's capability lines at a time | `egm-review-loop`: `zoom_out`, `design_critic`, `comprehension`; `SemanticTarget` names the section | The PRD and spine sections those lines come from | Planning-set review on the Spec: a list of requirements, not a design. One ticket measured 169,818 bytes on 2026-12-24, too much for one reviewer |
| 4 | One epic's `.md` file | `egm-review-loop`: `implementation_readiness`, `codebase_details` | The ticket lines it covers; the spine decisions it is bound by | Planning-set review on the epic: whether the split covers the requirements |
| 5a | One Story's ticket file (optional) | `egm-review-loop`: `zoom_out`, `design_critic`, `comprehension`; `SemanticTarget` names the requirement block | The epic; capability lines the Story covers | Planning-set review on the Story contract before build artifacts exist |
| 5b | One Story's plan, when the Story has a plan | `egm-review-loop`: `implementation_readiness`, `codebase_details`, and `style` if wanted; `full file` | The Story's ticket, its epic, the decisions it names | Story-level review and readiness on the plan |
| 5c | One Story's `<slug>-result.md`, when the Story has no plan | `egm-review-loop`: `implementation_readiness`, `codebase_details`, and `style` if wanted; `full file` | The Story's ticket, its epic, the decisions it names | Story-level review and readiness on the result file; Stage 9 runs here because this reading targets build evidence, not the plugin's semantic split |

Standards for the loop runs: `zoom-out-standard` for `zoom_out`; `CHAIN-STANDARD.md`, by its path, for rows 3, 4 and 5a;
`implementation-readiness-standard` for rows 5b and 5c; none for `comprehension` or `style`. Give `comprehension` no
context files.

The Dream is context for the PRD review, not a target. Review it as a target only if the operator asks, and then with
`Step: 6` alone: can a stranger say what is wanted and why.

### 10.3 When there is no plan yet

- When no Story in the set has a plan or a result file yet, rows 1 to 4 (and 5a when used) are the whole review.
  Write in the report: "Stage 9: not run, no Story build artifact".
- When a Story has a result file and no plan, run row 5c: Stage 9 runs on that result file in this repository's
  planning-set reading even though a bare `egm-review` on the same file would skip Stage 9 for lack of implementation-plan
  headings (section 4.4).
- Do not start implementation-readiness or codebase-details on a PRD or a spine to "cover" Stage 9. The standard asks
  for file lists, exact steps and test cases. Those documents rightly have none, so most findings would be noise.
- Existing code named in the spine still needs a check. Pass those source files in `GoldfishContext`: the zoom-out
  reviewer must search the code for things to reuse (`I: agents/zoom_out.md`).

### 10.4 Findings to expect, and what they mean

| Finding | Likely meaning | Category |
|---|---|---|
| The PRD has no architecture | It is in the spine | `CONTEST` if the PRD links the spine; otherwise fix the missing link |
| The spine does not motivate the feature | It is in the PRD | The same |
| A term is undefined | The glossary is not linked from the document | `PROPOSE FIX`: comprehension gaps are never contested |
| Headings differ from the feature-spec standard | BMAD templates have their own layout, and `classic` runs the structural reviewer | `CONTEST`, citing the BMAD template as a file |
| Two documents disagree | Often the most useful finding of the set | `PROPOSE FIX` if the target is wrong; otherwise `ESCALATE`, since the other file is outside the edit boundary |

No stage checks a set for consistency. A reviewer sees a conflict only when the other document is in its context. State
that limit in the report.

### 10.5 Applying accepted findings here

- Never let `egm-resolve` edit a ticket's requirement or invariant lines. They change only through `bmad-agent-po`,
  which records the decision first (`R: AGENTS.md § Policy`). "Auto accept" is therefore not for a ticket.
- The PRD, the spine and the plans are tracked: their edits go through a branch and a pull request. Reports stay
  untracked under Tier 3.

### 10.6 What the station command covers of this

| Row of 10.2 | Station command |
|---|---|
| 1, 2 (PRD, spine) | No stage is meant for them. The code would accept either under `mint`, since it checks only the folder, but the default standards do not fit. Unverified |
| 3 (ticket) | `mint`, with `--section` |
| 4 (epics) | `decompose`, with `--section epic:<n>`. It cuts `tickets.toml` into a Markdown slice, which the plugin itself would not accept as a target |
| 5b (plan) | `readiness`, implementation-readiness only |
| 5c (result file, no plan) | `readiness`, implementation-readiness only, with the result file as the target |
| After the code | `drift`, for an epic. Upstream's own tool for this is `egm-drift-report` |

## 11. A mistake to learn from (2026-12-24)

On 2026-12-24 a lead session in this repository ran EGM's reviewers over a planning set and did not follow the
protocol. The result was seven opinions, not an EGM review. That day's record says so itself (`R:` steward
`pyforge-pipeline-workbench/reviews/review-egm-lenses-2026-12-24.md`). It holds every fact of the first column but the last, which
comes from the lead. The run used the older plugin copy; each point is judged here against the installed text.

| What the lead did | What the installed text requires | Verdict |
|---|---|---|
| Started seven reviewers at once, across stages: zoom-out, comprehension, design, structural, style, implementation-readiness, codebase-details | Stages 5 to 9 in sequence; only one stage's reviewers in parallel; wait for each, write its report and finish the fixes before the next (`I: docs/claude.md § Invocation and resources`) | Breach |
| Ran one zoom-out and one style pass | Zoom-out runs in Stages 5 and 8, each time new; style in Stages 7 and 9. Stage 8 reads the Stage 5 report and checks what the fixes added (`I: skills/egm-review/SKILL.md § Stage Specifications`) | Breach: Stage 8 did not run |
| Wrote its own briefs | Provide only the task, the target, persona and standard paths, and the named context (`I: docs/claude.md § Reviewer isolation`). Pass prompts verbatim (`I: resources/execution_instructions.md § Subagent Delegation`) | Breach |
| Put leading questions in them | "Do not copy parent deliberation". Assumptions to challenge may be given, but as explicit review criteria (`I: docs/harnesses.md § Delegation`) | Breach. A leading question hands over the lead's suspicion and removes the independence the method exists for |
| Pointed reviewers at two earlier reviews | Keep unrelated history out of the task. Only Stage 8 receives an earlier report | Breach |
| Passed no document standard | Zoom-out and design, structural, implementation-readiness and codebase-details each audit against one | Breach for those five. For comprehension and style, passing none was right |
| Chose the reviewers' model | The adapters say `model: inherit`. Nothing forbids another model, and upstream's own measured run set one by hand and said so (`I: docs/faq.md`) | No breach. The change needs its reason in the record |
| Pointed several lenses at a set of documents | One `.md` file for each review. Only an OpenSpec change folder is a multi-file target (`I: resources/formats/resolver.md`) | Breach |
| Ran the Stage 9 reviewers on a set without Story plans | Stage 9 is skipped when there is no `DetailedRange` (`I: resources/formats/classic.md § Review Scope Mapping`) | Breach |
| Took the reports as chat hand-backs and recorded them afterwards in one file | Reviewers do answer in text; that part is normal. The lead writes each stage's report file before the next stage and keeps findings out of chat (`I: skills/egm-review/SKILL.md § Execution Constraints & Delegation`, item 2) | Breach by the lead, not by the reviewers |

What it cost: no finding can be traced to a stage, a standard or a range, so none can be re-audited. The leading
questions make it impossible to say whether a reviewer found something or agreed with something. With no checkpoint, the
operator decided nothing between stages. The findings were not worthless: the record's check confirmed 45 of 76 in full
and 30 in part. They are leads to follow. The staged reviews of the PRD and the spine ran later the same day (`R:` steward
`pyforge-pipeline-workbench/reviews/review-egm-staged-2026-12-24.md`).

The guard [reading]: the reviewer types are listed in every session, so starting them looks like using EGM. It is not.
The protocol is in `SKILL.md`, which the `Skill` tool will not load. If you have not read
`<plugin root>/skills/egm-review/SKILL.md` in this session, you are not running an EGM review.

## 12. Coming from older copies

**If you knew the copy with version string `0.1.0`:** the stages, their order, the report names and the checkpoints are
the same. New: the skills `egm` and `egm-lite`; the catalyst in Stage 5; Format Modules, which decide what a valid
target is; the scope fields of section 1.4; the lead, not the reviewers, follows the target's links; comprehension gets
no context files; the input check; attachments; the citation rule and the Intent Check; severity is Blocker, Major or
Nit in every report; the synthesizer writes the file name you give it; drift reports cite evidence and give a priority.

**If you knew the release tag `v0.2.0`:** it has `egm-lite`, the catalyst and the link rule. It lacks the `egm` router,
Format Modules, attachments, the input check, the scope fields, the citation rule, the Intent Check, the drift evidence
format and the cost figures. The installed commit is 76 commits past that tag. Release notes describe the tag, not what
is installed.

**How the update of 2026-12-24 went.** The operator made it, in a planning session.

1. `.claude/settings.json` pinned the marketplace to `"ref": "v0.2.0"`, and `claude plugin marketplace update egm` ran
   from that checkout. It fetched `main` all the same: the command followed the user-level marketplace entry, which has
   no `ref`. The project's pin did not govern it.
2. `claude plugin update egm@egm --scope user` reported `0.1.0` to `0.2.0`. After `/reload-plugins` the session listed
   the catalyst, so no restart was needed.
3. The operator chose to keep that code. The settings entry now names the commit, `b60338cd`. It records what is
   installed more than it controls it.

**The version string does not identify the code.** The tag and the installed commit both say `0.2.0`. Read
`gitCommitSha` in `installed_plugins.json`.

**What is owed:**

- The station command's pin (`EGM_PLUGIN_VERSION`, `[challenge].plugin_version`) is still `0.1.0`, and the marshal
  initiative ticket records that reviewer isolation is not confirmed beyond that version. Both need a marshal Story
  before the command is switched on, and so does the prompt gap of section 9.4.
- 25 project-scope install entries of old worktrees still hold version `0.1.0`, commit `403d888`. Which copy a session
  in such a folder loads is unverified: use the check in section 1.3, step 1. Cleaning them is steward's.
- Whether Claude Code honours a commit under `ref` was not tested.
- The next `claude plugin marketplace update egm` will move the clone to whatever `main` then holds. With the version
  string unchanged, `plugin update` may then install nothing (unverified).

## 13. How to refresh this page

This page describes one commit. When the installed commit changes, rewrite the page for the new one: no version columns,
and no second page beside it. Section 12 is the one place for what changed.

1. See what is installed: `claude --version`, `claude plugin list`, and `gitCommitSha` in `installed_plugins.json`.
2. See what changed: `gh api repos/google/elephant-goldfish-model/compare/<old commit>...<new commit>`, and
   `gh release list --repo google/elephant-goldfish-model`.
3. Read the changed files from the installed copy, never from memory: `skills/`, `resources/`, `agents/`,
   `.claude-plugin/`, `docs/claude.md`, `docs/harnesses.md`, `docs/faq.md`, `TESTING.md`.
4. Check section 1 line by line first: agents follow it literally. Correct the commit in the header and in section 1.3.
5. Check the repository: the six switches in `src/platform/config/flag-overlays.json`, any `[challenge]` block,
   `EGM_PLUGIN_VERSION`, and `REVIEWER_PERSONAS` in `core/challenge.py`.

An update of the plugin is an estate change. Do not make one inside a review, and record the commit it brings.

Gaps a reader should know:

- Nothing here was observed. No recorded run of this commit on Claude Code exists, upstream or here.
- `egm-review` with a target in this repository's ticket tree was never tried. How many linked files the link rule adds
  to a real PRD, and what that costs, is unmeasured.
- Upstream does not say what a reviewer does with a problem it finds in a `GoldfishContext` file. The ban on reporting
  names `ReadOnlyContextFiles` only. Drop such findings, or hand them to that file's owner [reading].
- `classic.md` names `zoom-out-standard.md` beside both Stage 5 reviewers. The skill gives it to zoom-out only, and the
  catalyst's persona does not mention it. This page follows the skill.
- A redesign of `egm-resolve` with a walkthrough mode is a draft (`I: docs/designs/egm_resolve_walkthrough.md`). It is
  not in the installed skill.
