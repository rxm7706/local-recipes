# EGM knowledge base (the Elephant-Goldfish Model plugin, 0.1.0 to 0.2.0)

Captured 2026-12-24 from upstream's primary sources (section 0 lists each), on the operator's request that agents here
become expert users of EGM, as they are for BMAD and conda-forge.
Verified against: the installed plugin, version string `0.1.0`, and upstream `google/elephant-goldfish-model` at tag
`v0.2.0` (2026-12-04), the newest release on 2026-12-24. Upstream's `main` was also read, because it had moved past it.
Research was read-only: no EGM skill or reviewer ran, no plugin was installed or updated, no switch was changed.
Agents: read section 1 before any review, then section 4 for the stage you are in. Read section 11 once.
Planning sets (Dream, PRD, spine, tickets): section 10. The station command: section 9.
This is a dated snapshot. It is not revised in place: section 13 says how a later release is recorded.

How to read the sources beside each fact:

- `I:` is a path in the installed plugin, relative to `<plugin root>`. `I: docs/claude.md § Reviewer isolation` is one.
- `U@0.1.0:`, `U@0.1.1:` and `U@0.2.0:` are paths in the upstream repository at that tag. `U@main:` is commit `b60338c`
  (2026-12-22), which is not a release.
- `R:` is a path in this repository.
- **[reading]** marks this repository's advice or inference, not upstream's text. "Unverified" means nobody checked it.

## 0. Sources and coverage

| Source | What | Extent |
|---|---|---|
| `I:` `README.md`, `AGENTS.md`, `TESTING.md` | Overview, contributor rules, test record | whole |
| `I:` `docs/` `claude.md`, `codex.md`, `directory.md`, `faq.md`, `getting_started.md`, `harnesses.md`, `index.md`, `privacy.md`, `releases.md` | User and host guides | whole |
| `I:` `docs/designs/` `architecture.md`, `review.md`, `synthesizer.md`, `brainstorm.md`, `draft.md`, `drift_report.md`, `runtime_packaging.md`, `multi_harness_support.md`, `README.md` | Design rationale | whole |
| `I:` `docs/designs/bootstrap.md` | Bootstrap design | first 120 of 791 lines; `releases.md` and `skill_icons.md` beside it not read |
| `I:` all seven `skills/*/SKILL.md`, their `references/` and `TEST.md` | The workflows | whole; `test_scenarios.yaml` for `egm-review` only |
| `I:` all nine `agents/*.md`, all nine `.claude-plugin/agents/*.md`, `.claude-plugin/plugin.json`, `marketplace.json` | Personas, adapters, manifests | whole |
| `I:` `resources/` | Five document standards, execution instructions | whole |
| Release notes of `v0.1.0`, `v0.1.1`, `v0.2.0` | `gh release view` | whole |
| `U@0.1.0:`, `U@0.1.1:`, `U@0.2.0:` | Skills, personas, adapters, standards, host guides | read, or compared with the installed copy (at `v0.1.0` only the review, loop and resolve skills, `docs/claude.md` and two personas) |
| `U@0.2.0:` new files | `egm-lite`, `egm-in-chat`, `egm-inventive-catalyst`; `docs/site/` pages on review, workflow, skills, install | whole; other `docs/site/` pages not read; new design documents in part |
| `U@main:` | Changed runtime files, `docs/faq.md`, `resources/formats/` | read or compared; `openspec.md` in part |
| `R:` the challenge command | `cli/challenge.py`, `adapters/challenge_harness.py` whole; `core/challenge.py` lines 1 to 700 of 1,326 | as listed |
| `R:` policy, flags, glossary, station skill, Dream entry 2026-11-01, EGM audits | Section 9 names each file | the EGM parts |
| `claude --version`, `claude plugin list`, `claude plugin --help` | The state of this machine | whole output |

Not covered: `egm.dev`, the launch blog post and the founding essay were not opened, the website's source was not read,
and no reviewer was run. Every statement about what a stage does is what the text says, not an observation.

Corrections to the research brief this page was written from:

| The brief said | The sources say |
|---|---|
| `egm-inventive-catalyst` is new in 0.2.0 | It shipped in 0.1.1 (release notes of `v0.1.1`; the file is in the `v0.1.1` tree) |
| 0.2.0 adds `egm-in-chat` for users in general | It ships only in the OpenAI archive. A Claude Code install has eight skills, and `egm-lite` is the one new one (release notes of `v0.2.0`) |
| There is a citation rule for blockers and majors | Not in 0.1.0, 0.1.1 or 0.2.0. It reached `main` on 2026-12-08 (#637). See section 7 |
| The installed plugin is version 0.1.0 | The version string is `0.1.0`, but the copy is `main` at commit `403d888` (2026-10-30), three days past the `v0.1.0` tag, and it differs from it. See section 12 |

## 1. Operating card for agents

### 1.1 When EGM fits

| Use it | Do not use it |
|---|---|
| A feature that needs design decisions before anyone writes code (`I: README.md`) | A small, clear bug fix: use the normal workflow (`I: README.md`) |
| A written design document that a stranger must be able to follow | A session that cannot start fresh subagents: stop and say so (`I: skills/egm-review/SKILL.md § Delegation`) |
| An uncertain or consequential change, where rework would cost more than the review (`I: docs/faq.md`) | A code diff. The installed plugin has no diff review; use this repository's `bmad-code-review` [reading] |
| A document whose author and reviewer would otherwise share one conversation | A merge gate. EGM is advisory here (`R:` marshal `glossary.md § Challenger vocabulary`) and replaces neither tests nor human judgment (`I: README.md`) |

### 1.2 Who may know and do what (`I: README.md § How it works`; `I: docs/claude.md § Reviewer isolation`)

| Role | Knows | Does | Never does |
|---|---|---|---|
| Elephant: the main session | The project, the requirements, the earlier decisions | Drafts, starts the reviewers, writes the report files, classifies findings, applies approved edits | Reviews in place of a Goldfish. A review in the lead's own context is not a Goldfish review |
| Goldfish: a fresh subagent | Only its task: persona, standard, target, named context files | Reads, searches the code, returns findings | Edits, runs shell commands, opens URLs, sees the conversation |
| The human | The goals and the constraints that matter | Chooses the preset, decides each finding, approves the design | Is not bypassed. "Auto accept" is the human's reply, not the agent's choice |

### 1.3 How to run a review in Claude Code, step by step

1. **Check the host.** Claude Code must be 2.1.271 or later, and `egm@egm` must be enabled
   (`claude --version`, `claude plugin list`; `I: docs/claude.md`).
2. **Find `<plugin root>`.** Take the `installPath` that Claude Code's `installed_plugins.json` records for `egm@egm`.
   Never guess a cache version and never search for another copy (`I: docs/claude.md § Invocation and resources`).
3. **Read the skill as a file.** The `Skill` tool refuses every EGM skill, because each sets
   `disable-model-invocation: true`. Read `<plugin root>/docs/claude.md`, then
   `<plugin root>/skills/egm-review/SKILL.md`, and follow the skill in the main thread. A person can also type
   `/egm:egm-review <path>` (`I: docs/claude.md § Invocation and resources`).
4. **Fix the inputs.** One `TargetFile`. An optional `GoldfishContext` reading list. A `Step`: `interactive`,
   `uninterrupted`, `feature_spec`, `implementation`, or one stage `5` to `9`. Ask the operator for what is missing,
   one question at a time (`I: skills/egm-review/SKILL.md § Inputs`).
5. **Choose the report folder** and tell the operator where it is. Section 1.4 has the rule for this repository.
6. **Find the semantic split** (section 4.3), unless the preset is `feature_spec`.
7. **Run Stages 5, 6, 7, 8 and 9 in that order.** For each stage: start its reviewers together in one message, wait for
   every one of them, write the stage's report file, show the checkpoint, and only then start the next stage.
8. **Hand Stage 7 and Stage 9 findings to resolve.** Read `<plugin root>/skills/egm-resolve/SKILL.md` and follow it in
   the same thread. The operator approves before any edit.
9. **Re-audit a stage at most once.** Record what stays open as an accepted trade-off.
10. **Report** the file paths, the count by severity and the status of each reviewer. Do not paste findings in chat.

The stage table an agent needs open while it works (`I: skills/egm-review/SKILL.md § Subflows`):

| Stage | Reviewers (agent types) | Reads | Standard | Report file |
|---|---|---|---|---|
| 5 Initial zoom out | `egm:egm-zoom-out` | Full file | `zoom-out-standard.md` | `zoom_out_report.md` |
| 6 Comprehension | `egm:egm-comprehension`, started directly | Both ranges | None, on purpose | `comprehension_report.md` |
| 7 Critic | `egm:egm-design`, `egm:egm-structural`, `egm:egm-style` | `FeatureRange` | `feature-spec-standard.md` for design and structural; none for style | `critic_report.md` |
| 8 Intermediate zoom out | `egm:egm-zoom-out`, a new one | Full file, plus `zoom_out_report.md` | `zoom-out-standard.md` | `intermediate_zoom_out_report.md` |
| 9 Implementation readiness | `egm:egm-implementation-readiness`, `egm:egm-codebase-details`, `egm:egm-style` | `DetailedRange` | `implementation-readiness-standard.md` for the first two; none for style | `implementation_readiness_report.md` |

Standards live in `<plugin root>/resources/document_standards/`. From 0.1.1, Stage 5 also starts
`egm:egm-inventive-catalyst`.

### 1.4 What each reviewer is given

A reviewer's task holds these fields and nothing else. The labels are this repository's; the fields are upstream's
(`I: skills/egm-review-loop/SKILL.md § 2.2`, *Direct Dispatch*; `I: docs/claude.md § Reviewer isolation`).

```text
Mode: REVIEW
Persona: <plugin root>/agents/design_critic.md
Standard: <plugin root>/resources/document_standards/feature-spec-standard.md
Target: <absolute path>, lines 1-412
GoldfishContext:
- <absolute path of each file the operator named>
Read the persona first, then the target and the standard. Return findings in the persona's REVIEW format.
```

- Every persona inspects `Mode` (`I: agents/*.md § Instructions`). The installed review skill does not mention it.
- Leave the `Standard` line out for comprehension and style. Leave `GoldfishContext` out for comprehension too: 0.1.1
  makes that a rule, and the test is whether the document stands alone.
- Pass absolute paths. Resource paths come from the plugin, target paths from the workspace (`I: docs/claude.md`).
- Give each reviewer of a stage the same shape of task. Only persona and standard differ [reading].
- State a needed constraint openly as a constraint: "Pass any required review constraints explicitly"
  (`I: docs/claude.md § Reviewer isolation`).

Never give a reviewer:

- the conversation, or a summary of it;
- the author's reasoning, or the reasons a decision was taken, unless the document itself says them;
- the lead's own suspicions, hypotheses or leading questions. Upstream's words are "do not copy parent deliberation";
- the findings of earlier reviews. The one exception is Stage 8, which receives `zoom_out_report.md`;
- a URL. Reviewers cannot open one: save the page as a file and pass the path;
- memory, logs or unrelated history;
- a further document the operator did not name. What the reviewer needs goes in `GoldfishContext`.

**The report folder in this repository [reading].** Upstream's default is the working directory, so a review started
here leaves untracked files at the repository root. No tracked instruction file sets an `EGM artifact directory:` line
(checked 2026-12-24). Use a new folder under
`_bmad-output/projects/<station slug>/implementation-artifacts/egm/`, the Tier-3 place the station command uses, and
never track it. In a worktree that folder is a symlink out of the tree and the file tools refuse it, so write through
the shell (`R: AGENTS.md § Known pitfalls`). The synthesizer holds `Write` and no shell, so start the reviewers
directly and write the reports from the main session.

### 1.5 Do and do not

Do:

- Give a new reviewer to each stage and each re-audit. Never fork the conversation, never resume a reviewer.
- Write the comprehension report with the reviewer's two paraphrase sections first, word for word, then the findings.
- Retry a failed or silent reviewer once. If it fails again, record it as `not run`, never as "zero findings".
- Say which stages and which reviewers did not run, and why.
- Check a finding against the text or the code before you propose a fix. Severity runs loud: of the 139 high findings
  of this repository's 2026-11-05 audit, none stayed high after triage
  (`R:` marshal `research/egm-audit-2026-11-05.md § Fleet totals`).
- Tell the operator before a large run. Section 8 has the reviewer counts.

Do not:

- Start reviewers of two stages together. Uninterrupted mode skips the human checkpoints, not the order.
- Pass a standard to the comprehension reviewer.
- Change a severity on your own. Contest the finding and give the reason.
- Contest a comprehension gap. If a fresh reader could not follow it, the document lacks context.
- Upgrade the plugin, or turn on a switch, in the middle of a review (section 12).
- Run `egm-bootstrap` on this repository (section 5).

## 2. The model

EGM is an implementation of spec-driven development, based on an essay by Dave Rensin
(`I: docs/designs/architecture.md § Overview`). Three roles carry it (`I: docs/index.md`):

- **The Elephant** remembers everything. It is a session loaded with the system's history, user journeys and structure,
  used to explore a problem and draft the specification.
- **The Goldfish** has no memory of how the draft came about. It reviews the output without the conversation that
  produced it.
- **The human** owns the outcome. AI is a tool for exploring and reviewing, not a decision-maker.

The failure it answers (`I: docs/designs/review.md § The Problem`): a session that both writes and reviews a plan
confirms its own assumptions. It takes what it holds in memory to be obvious from the text, it leaves invented facts
unchecked, and it approves plans that lack file paths or tests.

Two consequences decide most practical questions [reading]. The value is in what the reviewer does *not* know: each
sentence of background a lead adds removes a chance to see that the document lacks it. And the document is under test,
not the idea in the lead's head: if the answer is only in chat, the finding is right.

## 3. Inventory by version

### 3.1 Skills

| Skill | Purpose | First version | Installed |
|---|---|---|---|
| `egm-brainstorm` | Test an idea with fresh reviewers and write a concept brief | 0.1.0 | yes |
| `egm-draft` | Turn a brief or notes into a design document, section by section | 0.1.0 | yes |
| `egm-review` | Review one design document in five stages | 0.1.0 | yes |
| `egm-review-loop` | Run chosen reviewers with chosen standards, in rounds | 0.1.0 | yes |
| `egm-resolve` | Classify findings, get decisions, apply approved edits | 0.1.0 | yes |
| `egm-bootstrap` | Write or correct `README.md` contracts over a source tree | 0.1.0 | yes |
| `egm-drift-report` | Compare documents with the current source code | 0.1.0 | yes |
| `egm-lite` | Checklist, execution and review for a small change | 0.2.0 | no |
| `egm-in-chat` | Document critique in the same chat, with no independent reviewer | 0.2.0, OpenAI archive only | no |
| `egm` | A router: picks one of the skills above from the task | `main` only, 2026-12-11 (#475) | no |

"Installed" is the copy on this machine. The command form is `/egm:<skill>`, for example `/egm:egm-review`
(`I: README.md`). At the `v0.1.0` tag the skill folders have underscores (`skills/egm_review/`); the installed copy has
hyphens. The skill name in the frontmatter is `egm-review` in both.

### 3.2 Reviewers and helper agents

In Claude Code the registered type is `egm:` plus the name. The persona file often has another name, so build its path
from this table. Seven are Goldfish reviewers in 0.1.0, eight from 0.1.1.

| Agent | Persona file in `agents/` | One line | First version |
|---|---|---|---|
| `egm-zoom-out` | `zoom_out.md` | Is it needed, is it simple, does something already do it | 0.1.0 |
| `egm-comprehension` | `comprehension.md` | A naive reader: paraphrase first, then undefined project terms | 0.1.0 |
| `egm-design` | `design_critic.md` | Unproven claims, failure modes, limits, gaps against the standard | 0.1.0 |
| `egm-structural` | `structural.md` | Headings, layout, tables and links against the standard | 0.1.0 |
| `egm-style` | `style.md` | Fluff, jargon, subjective or unmeasured claims | 0.1.0 |
| `egm-implementation-readiness` | `implementation_readiness.md` | Could someone code this now without making a design choice | 0.1.0 |
| `egm-codebase-details` | `codebase_details.md` | Does the text match the code; do cited files and functions exist | 0.1.0 |
| `egm-inventive-catalyst` | `inventive_catalyst.md` | Trade-offs accepted too early, with patterns that avoid them. Advisory: Major or Nit only in review | 0.1.1 |
| `egm-synthesizer` | `synthesizer.md` | Starts reviewers, removes duplicates, writes the report. Not a reviewer | 0.1.0 |
| `egm-bootstrap-orchestrator` | `bootstrap_orchestrator.md` | Splits a tree and coordinates README workers. Not a reviewer | 0.1.0 |

### 3.3 Document standards

| Standard | The bar | Used by |
|---|---|---|
| `zoom-out-standard.md` | Solves the root problem in the simplest way, reuses what exists, stays at design altitude. A document that does not say what and why fails at once | Stages 5 and 8 |
| `feature-spec-standard.md` | A stranger can follow the feature, the reason and the trade-offs. Alternatives are mandatory. Risks and limits are named | Stage 7 |
| `implementation-readiness-standard.md` | The zero-decision rule: no design choice is left to the implementer. Files listed, steps precise, tests named, each phase buildable | Stage 9 |
| `re-implementation-standard.md` | A reader could write identical code from the document alone | No stage of `egm-review`. Stage 6 must not use it |
| `heilmeier-standard.md` | Eight questions for a project proposal, objectives without jargon to final exams | No stage of `egm-review`; available to `egm-review-loop` |

The installed design document `docs/designs/review.md` names the last two for Stages 9 and 7. The skill text does not,
and upstream corrected the design document by 0.2.0. Follow the skill.

## 4. The review protocol in full

Source for this section: `I: skills/egm-review/SKILL.md`, `I: skills/egm-review-loop/SKILL.md` and
`I: skills/egm-resolve/SKILL.md`, except where another is named.

### 4.1 Inputs

`TargetFile` is required: the path of the design document, one file. `GoldfishContext` is an optional reading list that
gives reviewers the system baseline. `Step` is an optional preset or single stage; without it the human chooses. Ask for
missing paths in plain chat, not with a multiple-choice tool. In 0.1.0 the skill says reviewers always read files the
target links or mentions. From 0.1.1 the lead resolves the links itself: files inside the working directory are added,
others and URLs need approval, and Stage 6 receives none of them.

### 4.2 Presets

| `Step` value | Option shown to the human | Runs |
|---|---|---|
| `interactive` | Interactive review with all review rubrics | Split, then 5, 6, 7, 8, 9, with a checkpoint after each |
| `uninterrupted` | Consolidated report with all review rubrics | Split, then 5 to 9 without pauses, then one consolidated report |
| `feature_spec` | Feature spec only | No split. 5, 6, 7, 8 over the whole file, with checkpoints, then stop before 9 |
| `implementation` | Implementation plan only | Split, confirm `DetailedRange`, then 9 only |
| `5`, `6`, `7`, `8` or `9` | (none) | That stage alone |

Without a `Step`, the agent must show the four options as one single-select question and stop. The question is the only
tool call of that turn. No option carries a "(Recommended)" label.

### 4.3 The semantic split

The lead reads the target and looks for the heading `## Detailed Implementation Plan`, or `## Implementation Plan`,
`## Work Breakdown` or `## Implementation Steps`. Before it: problem, goals, architecture, alternatives. After it: file
targets, schemas and test plans (`I: docs/designs/draft.md § Semantic Boundary Discovery`).

| What it finds | What it does |
|---|---|
| One clear heading at line L | `FeatureRange` is 1 to L-1, `DetailedRange` is L to the end. Says so in chat and goes on |
| Several candidates or an unusual layout | Proposes the likeliest line, with custom ranges as the other option |
| No plan | Says so. `FeatureRange` is the whole file, `DetailedRange` is N/A. Offers Stages 5 to 8 |

### 4.4 The stages

| Stage | Purpose | Points that are easy to miss |
|---|---|---|
| 5 | Is the approach right and simple, before anyone spends time on detail | Runs on the full file |
| 6 | Can a stranger follow the document on its own | The reviewer is started directly, never through the synthesizer, whose report would drop the paraphrase. No standard: `re-implementation-standard.md` asks for code detail that the zoom-out standard forbids here |
| 7 | Attack the design, its structure and its wording | Runs through `egm-review-loop` in the main thread |
| 8 | Remove what the fixes of Stages 6 and 7 added without need | Receives the Stage 5 report and looks at additions, so that accepted decisions are not raised again (`I: docs/designs/review.md`) |
| 9 | Could the implementer start now | Runs on `DetailedRange` only. A file the plan will create is not a finding (`I: agents/codebase_details.md`) |

Reviewers inside one stage run in parallel. Stages never overlap (`I: docs/claude.md § Invocation and resources`). Two
ways to start a stage's reviewers are allowed:

- **Through `egm:egm-synthesizer`**, which starts them, removes duplicates and writes the report. In the installed copy
  the persona writes the fixed name `goldfish_review_report.md`, not the stage's file name, so two stages would share
  one file. Name the file in its task, or rename the result before the next stage [reading]. From 0.1.1 it writes the
  name the caller gives.
- **Directly**, from the main session, which then writes the report. This suits this repository (section 1.4).

### 4.5 Checkpoints

After each stage the agent gives the report path and asks one question.

- Stages 5, 6 and 8: go to the next stage; the author edits first, then the stage runs again; or pause.
- Stages 7 and 9: go on (after 9, conclude); resolve findings with the agent; the author edits by hand, then the stage
  runs again; or pause.

"Pause" stops at once and keeps every report. When the author says the edits are done, read the target again, compute
the line ranges again, and repeat the current stage.

### 4.6 The uninterrupted flow

Run the five stages in order without checkpoints and write each stage's own report. Merge the findings of the five
reports into actions sorted by severity, add a traceability matrix from raw findings to actions, write
`consolidated_review_report.md` and give its path. Each stage's reviewers run once: no loop and no edit in this flow.

### 4.7 The review loop

`egm-review-loop` drives Stages 7 and 9, and also works alone on any document. Alone, it takes `TargetFile`,
`SemanticTarget` (a description of the section, or `full file`), `Reviewers`, `Standards` (a map from reviewer to
standard) and `GoldfishContext`. A name with a slash in it is read as a path, so a standard can be a file of your own.

One round: read the target again and compute the line range again; start the reviewers; give each finding an id,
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

### 4.8 Resolve

`egm-resolve` runs in the session that wrote the document, because that session knows the reasons. It takes the target,
the line range and the list of findings. Each finding gets exactly one category:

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
changes), "interactive breakdown" (one item at a time, edits at the end), or an instruction of their own. After the
edits, check that the file still reads well and add `Status: resolved` at the top of the report.

### 4.9 Two caps, and which one counts

`egm-review` allows one re-audit of each stage; what is left becomes an accepted trade-off. `egm-review-loop` allows
five rounds and needs two clean ones. Interactive Stages 7 and 9 use the loop *and* have the stage cap, and up to 0.2.0
the text does not say how the two combine. Upstream's later FAQ says "Stages 7 and 9 can run their whole loop once more"
(`U@main: docs/faq.md`). Here: run each stage once and re-audit once, unless the operator asks for more [reading].

## 5. The other skills

| Skill | Use it for | Writes | Notes |
|---|---|---|---|
| `egm-brainstorm` | An idea that is not yet a design | `concepts_brief.md` | Asks open questions over several turns, states a hypothesis, waits for the human, then runs six lenses at once: design, codebase-details, zoom-out, comprehension, implementation-readiness, structural, each with `Mode: BRAINSTORM`. Seven from 0.1.1 |
| `egm-draft` | A brief or notes to turn into a design document | `design_draft.md`, then `docs/designs/<feature>.md` | One section at a time, each approved. Never picks between defensible architectures: it shows up to three and asks. Writes no code. At the end it lists contradictions between brief and draft for the human |
| `egm-review-loop` | Chosen reviewers and standards, or a document that is not a software design | `goldfish_review_report.md` | Section 4.7 |
| `egm-resolve` | Findings from any review | `goldfish_review_report.md`, and approved edits to the target | Section 4.8 |
| `egm-drift-report` | Documents that may no longer match the code | `<YYYY-MM-DD>_DRIFT_REPORT.md` | Takes a folder. Reads documents one after another in the main session; the skill starts no reviewer. Reports differences only. A person decides whether code or document changes |
| `egm-bootstrap` | A source tree without documentation | A `README.md`, or another `target_filename`, in each code directory | More than 15 directories needs approval. Never commits |
| `egm-lite` (0.2.0) | A small change, refactor or bug fix | `egm_lite_checklist.md`, sometimes `egm_lite_alternatives.md`, and the code change itself | Five phases, each started by a word from the human: critique, `checklist`, optional `goldfish` or `review`, `exec`, then review of the diff. Severity is P0 to P3. It edits code, which no 0.1.0 skill does |
| `egm-in-chat` (0.2.0) | Document help in ChatGPT | Nothing by itself | Same-context critique, labelled "Same-context review, not independent". Not in the Claude package |

Sources: the `SKILL.md` of each skill (`I:` for the first six, `U@0.2.0:` for the last two). In this repository:

- The Dream entry that brought EGM here says `egm-bootstrap` is never run on this repository, because a README sweep
  reds `governance-currency` and the docs map (`R: docs/dreams/pyforge-marshal.md`, entry of 2026-11-01, *Constraints*).
- The same entry leaves `egm-brainstorm` and `egm-draft` unwired: BMAD skills own ideation and drafting here.

## 6. Claude Code specifics

| Topic | Fact | Source |
|---|---|---|
| Minimum version | Claude Code 2.1.271, for `omitClaudeMd`. Older versions are not a verified Goldfish environment | `I: docs/claude.md` |
| Reviewer adapters | `.claude-plugin/agents/*.md` declare `tools: [Read, Grep, Glob]`, `model: inherit`, `omitClaudeMd: true`. Each reads its persona from `agents/` first | the adapter files |
| Synthesizer adapter | `tools: [Agent, Read, Grep, Glob, Write]`, `model: inherit`. It does **not** set `omitClaudeMd`, so the instruction files reach it; the reviewers it starts keep their own setting | the adapter file |
| What isolation covers | No parent conversation. No user, project or local instruction files. Managed policies still apply | `I: docs/claude.md § Reviewer isolation` |
| What isolation does not cover | The file system. A reviewer can read any accessible file, `AGENTS.md` included | the same |
| Missing files | A reviewer that cannot read its persona or standard must report an incomplete review and stop. It has not reviewed | the adapter files |
| `${CLAUDE_PLUGIN_ROOT}` | Claude Code fills it in inside plugin skill and agent bodies. In a file you open yourself it stays a placeholder: use the root from section 1.3 | `I: docs/claude.md` |
| Nesting | Up to three levels by default, so the synthesizer can start reviewers. The main session can start them itself | `I: docs/claude.md`; `I: docs/harnesses.md § Delegation` |
| Session scratch folder | Not the artifact folder: the reports must outlive the session | the same |
| Expected warning | `claude plugin list` notes that the default `agents/` folder is ignored. The manifest lists the adapters, which carry the read-only tools. Look into any other plugin error | the same |

**Permissions.** Personas and standards lie outside the project. EGM installs no approval hook, so the host may ask
before it reads them. A headless run needs `Read(...)` rules on the plugin's `agents/`, `docs/`, `resources/` and
`skills/` folders, with only the version segment as a wildcard. Never turn permission checks off and never allow every
plugin. `--add-dir` also extends edit access, so it is no read-only substitute (`I: docs/claude.md`). This repository's
tracked `.claude/settings.json` holds no such rule; the station command makes its own (section 9).

**The artifact line.** A line `EGM artifact directory: <path>` in the user's prompt, `CLAUDE.md` or `AGENTS.md` moves
briefs, drafts and reports to that folder. A relative path starts at the working directory. Design documents do not move
(`I: docs/harnesses.md § Artifact Directory`). From 0.1.1, a path in an instruction file that ends outside the working
directory, after symlinks, needs the user's confirmation, and a headless run falls back to the working directory.

**Claude Cowork.** The package is the same. Subagents there cannot start subagents, so start reviewers from the main
session. Upstream's own test stopped at a usage limit in Stage 8, and reviewer isolation is unverified on that surface
(`I: docs/claude.md`; `I: TESTING.md § Harness Test Record`).

## 7. Output format

### 7.1 Files

The five stage files are in the table of section 1.3. `comprehension_report.md` opens with the headings **What this
proposes** and **How the existing system works, per this document**, copied word for word from the reviewer, and keeps
them when there are no findings. Two more files: `consolidated_review_report.md` (uninterrupted flow) and
`goldfish_review_report.md` (written by `egm-resolve`, and by the synthesizer unless told otherwise).

### 7.2 A finding

Reviewers answer in plain language. Every persona asks for a severity, the affected scope (a section heading or lines)
and a rationale. For a stage report use the synthesizer's layout (`I: agents/synthesizer.md`, *Format Review Report*),
also when the lead writes it [reading]: a **Target:** line with file and line range; a **Reviewer Status** table
(reviewer, `completed` or `not run`); then the findings, Blockers first. Each finding has a heading with the issue and
its severity, and the fields **Reviewer Lens**, **Affected Scope**, **Discrepancy Description** and **Rationale &
Recommendation**.

### 7.3 Severity

| Marker | Meaning (`I: docs/designs/synthesizer.md`) |
|---|---|
| 🔴 Blocker | Architectural flaw, unaddressed single point of failure, missing file target, dependency that cannot be met |
| 🟡 Major | Incomplete error handling, unstated scaling assumption, missing verification plan |
| 🟢 Nit | Small clarity, wording or format issue |

Three fixed gradings (`I: agents/comprehension.md`, `I: agents/codebase_details.md`): a section the comprehension
reviewer cannot paraphrase is a Blocker; a statement about current behaviour that the code contradicts is a Blocker; a
plan that lists files without marking each `Create`, `Modify` or `Delete` is one Major. The installed `egm-resolve`
layout prints "High | Medium | Low"; upstream changed it to the three names above in 0.1.1. Use the three names.

### 7.4 Citations and the traceability matrix

- In 0.1.0, 0.1.1 and 0.2.0 no rule makes a Blocker or a Major carry a citation. The affected scope may be only a
  heading. The one evidence rule binds the lead: a `CONTEST` must cite something the reviewer could read.
- `main` added the rule on 2026-12-08 (#637). In the consolidated report each Blocker and each Major carries a checkable
  citation, the target path plus a section heading or a short quote, or else the word `unverified`. Line numbers alone
  are not enough. A Nit may go without (`U@main: skills/egm-review/SKILL.md § Uninterrupted Full Flow`).
- Apply it here already [reading]: evidence read in the session is this repository's rule too
  (`R: AGENTS.md § Behavioural guidelines`, item 4).
- Upstream asks for a matrix from raw findings to merged actions, in the consolidated report, and gives no columns. A
  workable set [reading]: raw finding id, stage, reviewer, severity, merged action, citation.

## 8. Cost and limits

### 8.1 How many reviewers

Counted from the skill text for one pass, reviewers started directly, no retries:

| Run | Installed copy | From 0.1.1 |
|---|---:|---:|
| Full review, uninterrupted | 9 | 10 |
| `feature_spec` (Stages 5 to 8) | 6 | 7 |
| `implementation` (Stage 9) | 3 | 3 |
| Brainstorm, one pass | 6 | 7 |

Each further round of Stage 7 or 9 starts three more. The synthesizer adds one agent for each stage that uses it, and
may start two copies of each reviewer (`I: agents/synthesizer.md`).

### 8.2 Tokens, time and model

- **The FAQ of 0.1.0 to 0.2.0 gives no token, time or money figure.** It says that review takes time and may not pay
  off for a small change (`I: docs/faq.md`). The 0.2.0 website text says only that reviews use several agents and more
  model tokens (`U@0.2.0: docs/site/workflow.md`).
- **The testing notes give reviewer counts and suite times, not review costs** (`I: TESTING.md`). A brainstorm, draft
  and review fixture ran 15 reviewers on Codex and 16 on Antigravity. The two live Codex tests took 573 seconds.
- **`main` has two measured runs** (`U@main: docs/faq.md`, #412). Claude Code 2.1.325 on a 169-line design without a
  plan: 6 reviewers, 20,196 to 38,044 tokens each, 176,520 in total, 27 to 44 seconds each. Antigravity, brainstorm
  through review on a small test design: 309,915 tokens and 1,398.7 seconds. Each is one run, not an average. No run
  measures an interactive review, and no record gives a price.
- **Model choice: upstream gives no guidance.** The adapters say `model: inherit`, so a reviewer runs on the session's
  model. In the measured Claude Code run the reviewers "were set to Sonnet by hand" under an Opus session, so another
  model is possible. No text recommends or forbids it.
- **This repository's own figures** come from the station command. The 2026-11-05 sweep took 26 runs, 2 h 44 min and
  $45.11 at catalog rates, for 1,057 findings. Checking its 139 high ones cost $36.29 more
  (`R:` marshal `research/egm-audit-2026-11-05.md`). Plan for triage to cost about as much as the review [reading].
- **What drives the cost** (`U@main: docs/faq.md`): the number of reviewers, the length of the target, and the size of
  `GoldfishContext`. If a usage limit stops a review, run the remaining stages later, one at a time, with `Step`.

### 8.3 Limits

- Test evidence is for small fixtures: Claude Code 2.1.308 on 2026-10-22, "Pass after fix", because the first attempt
  broke the stage order (`I: TESTING.md`). No release archive was tested on a live host before release (release notes).
- Antigravity CLI, Claude Code and Codex pass upstream's fixtures. Cowork and ChatGPT Work have open gaps. Standalone
  Antigravity IDE has no fresh-subagent tool and is unsupported (`I: docs/harnesses.md`).

## 9. This repository's wrapper: `marshal factory challenge`

Sources: `R: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/challenge.py`, `core/challenge.py`,
`adapters/challenge_harness.py`; `R:` the `pyforge-marshal` skill's `SKILL.md`, *Before `marshal factory challenge`*;
the capabilities are MARSHL-CAP-298 to MARSHL-CAP-303. Where the glossary and the code differ, the code is given here.

### 9.1 What it is, compared with the plugin's protocol

| Point | The plugin's `egm-review` | The station command |
|---|---|---|
| Who leads | Your main session | A separate, paid Claude Code session that marshal starts from a temporary folder outside the repository |
| Reviewers | All seven, stage by stage | Five. `structural`, `style` and the synthesizer are never used: the first two would fault every ticket for not being an EGM design document |
| Order | 5, 6, 7, 8, 9 | One stage per run. Its reviewers run in parallel. The stages are different reviews, not a sequence |
| Standards | EGM's own | This repository's. A path under EGM's `document_standards` is refused |
| Context | What the operator names | Target, station glossary, Dream (whole, or one dated entry), standard. Instruction files, memlogs and team memory are blocked from reading, the target excepted |
| Range | `FeatureRange`, `DetailedRange` | Slices cut by `--section` and `--dream-section` |
| Model | Inherited from your session | `[challenge].model`, which must differ from every model the station's sessions write with |
| Report | Markdown files | `report.json`: id, reviewer, severity, claim, evidence |
| Severity | Blocker, Major, Nit | `high`, `medium`, `low`, mapped in that order |
| Paraphrase | Kept in the report | Lost: the report holds findings only |
| Failed reviewer | Retry once, then `not run` | A report that leaves out a reviewer is unevaluable, exit 1. The prompt asks for no retry |
| Fixes | `egm-resolve` edits the target | `resolve` never edits it. Accepted findings go to `bmad-agent-po` |

Two smaller gaps, read from the prompt the code builds: it names no `Mode`, and it asks every reviewer the same three
general questions (what makes no sense, what is assumed but unwritten, what is promised but untested). A run is a
Goldfish review in EGM's sense, with fresh and isolated reviewers, but not EGM's five-stage protocol. Do not report one
as the other.

### 9.2 Stages

| `--stage` | Target | Reviewers | Default standard | Ceiling |
|---|---|---|---|---:|
| `mint` | The station's initiative ticket, or a slice of its capability lines | zoom-out, design, comprehension | The initiative template of `bmad-agent-po`, and `CHAIN-STANDARD.md` | 3600 s |
| `decompose` | The initiative's `tickets.toml`, or an epic range of it with its files | implementation-readiness, codebase-details | `CHAIN-STANDARD.md` and the initiative ticket | 3600 s |
| `readiness` | One Story's plan | implementation-readiness | `.agents/skills/bmad-agent-dev/references/factory-contract.md` | 600 s |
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
`[challenge]` block of a station's `marshal-policy.toml` takes these keys:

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

An unknown key or a malformed value drops the whole layer. Before any session starts, the command refuses with exit 2
unless: the switches are on, the block is enabled, the model is allowed, **every** install entry of `egm@egm` is at the
pinned version, the cached manifest agrees, the five reviewer adapters still hold `omitClaudeMd: true` and read-only
tools, and Claude Code is 2.1.271 or later.

### 9.4 Results

Reports land in `_bmad-output/projects/<slug>/implementation-artifacts/egm/<run>/report.json`, untracked. Exit 0: a
report was written, and findings never change the code. Exit 1: unevaluable. Exit 2: refused. A session that changes the
working tree makes its report untrusted. `marshal factory challenge resolve --project <slug> --report <path>
--accept ID[:NOTE] --reject ID[:REASON]` records the decisions in the report, prints each accepted finding, and writes
nothing else.

### 9.5 The measured state on 2026-12-24

| Item | State |
|---|---|
| Stations with a `[challenge]` block | None of the eight. `_bmad-output/policy-defaults.toml` has none either. Marshal's file holds a commented example |
| Switches | All six off in all three environments |
| EGM plugin | `0.1.0`, enabled, 26 install entries (1 user, 25 project), all at commit `403d888` |
| Claude Code | 2.1.353, above the floor |
| What the command does today | Refuses with exit 2 at the first switch |

Turning it on is the operator's decision: two switches and one policy block, never inside a review. Each run is a paid
session: run it only when asked. One drift between texts: the glossary says `readiness` reads a plan against "v7's plan
template"; the code reads `factory-contract.md`.

## 10. Reviewing a BMAD planning set with EGM

**This section is this repository's reading, not upstream's.**

### 10.1 The problem

EGM reviews one design document: problem, architecture, alternatives and implementation plan in one file. A BMAD set
spreads that over several: the Dream, a PRD, an architecture spine, an initiative ticket with capability lines, epics,
and a plan for each Story. The PRD, spine, epic and Story plan looked at for this page use none of the headings EGM
looks for to split a document.

Releases up to 0.2.0 take one file per review. `main` can take several files as one target through "Format Modules", but
only two exist, `classic` (one file) and `openspec`, and it refuses modules supplied by a repository
(`U@main: resources/formats/resolver.md`). A BMAD set is not a supported bundle in any version read here.

### 10.2 The mapping

Run one review for each document, in the order the documents depend on each other. Finish resolving one before the next
starts, so that the next reviewer's context is the corrected text.

| Order | `TargetFile` | `GoldfishContext` | Preset or stage | Why |
|---|---|---|---|---|
| 1 | The PRD | The Dream entry it realizes; the station or product glossary | `feature_spec` (5, 6, 7, 8) | It holds the problem, goals, scope and requirements. It has no implementation plan |
| 2 | The architecture spine | The PRD; the glossary; source files it cites as existing | `feature_spec` (5, 6, 7, 8) | The closest match to EGM's design document: decisions, boundaries, threats, alternatives |
| 3 | The initiative ticket, one Spec's capability lines at a time | The PRD and spine sections those lines come from | `egm-review-loop` with zoom-out, design and comprehension, and this repository's standards by path | A ticket is a list of requirements, not a design. EGM's structure and style reviewers would fault its form. An initiative ticket can be too large for one reviewer (one measured 169,706 bytes on 2026-12-24): name the section in `SemanticTarget` |
| 4 | One epic file, or an epic range | The ticket lines the epic covers; the spine decisions it is bound by | `egm-review-loop` with implementation-readiness and codebase-details, standard `CHAIN-STANDARD.md` | Asks whether the split covers the requirements, before plans exist |
| 5 | One Story's plan | The Story's ticket, its epic, the decisions it names | Stage 9 | The only document in the set that is an implementation plan |

The Dream is context for the PRD review, not a target. Review it as a target only if the operator asks, and then with
Stage 6 alone: can a stranger say what is wanted and why.

### 10.3 When Stage 9 applies, and when there is no plan yet

- Stage 9 applies to a Story plan that names the files to change, the steps and the tests. It has no heading the split
  can find, so start with `Step` 9 and tell the operator that `DetailedRange` is the whole plan. Upstream does not
  describe this case.
- With no plan, use `feature_spec`. The whole file is `FeatureRange`, and the review ends after Stage 8.
- Do not start implementation-readiness or codebase-details on a PRD or a spine to "cover" Stage 9. The standard asks
  for file lists, exact steps and test cases. Those documents rightly have none, so most findings would be noise.
- Write in the report: "Stage 9: not run, no implementation plan".
- Existing code named in the spine still needs a check. Pass those source files in `GoldfishContext`: the zoom-out
  reviewer must search the code for things to reuse (`I: agents/zoom_out.md`).

### 10.4 Findings to expect, and what they mean

| Finding | Likely meaning | Category |
|---|---|---|
| The PRD has no architecture | It is in the spine | `CONTEST` if the PRD links the spine; otherwise fix the missing link |
| The spine does not motivate the feature | It is in the PRD | The same |
| A term is undefined | The glossary is not linked from the document | `PROPOSE FIX`: comprehension gaps are never contested |
| Headings differ from the feature-spec standard | BMAD templates have their own layout | `CONTEST`, citing the BMAD template as a file |
| Two documents disagree | Often the most useful finding of the set | `PROPOSE FIX` in the document that is wrong |

EGM up to 0.2.0 has no stage that checks a set for consistency. A reviewer sees a conflict only when the other document
is in its context. State that limit in the report.

### 10.5 Applying accepted findings here

- Never let `egm-resolve` edit a ticket's requirement or invariant lines. They change only through `bmad-agent-po`,
  which records the decision first (`R: AGENTS.md § Policy`).
- "Auto accept" is therefore for a PRD, a spine or a plan, not for a ticket.
- The PRD, the spine and the plans are tracked: their edits go through a branch and a pull request. Reports stay
  untracked under Tier 3.

### 10.6 What the station command covers of this

| Row of 10.2 | Station command |
|---|---|
| 1, 2 (PRD, spine) | No stage is meant for them. The code would accept either under `mint`, since it checks only the folder, but the default standards do not fit. Unverified: nobody ran it for this page |
| 3 (ticket) | `mint`, with `--section` |
| 4 (epics) | `decompose`, with `--section epic:<n>` |
| 5 (plan) | `readiness`, implementation-readiness only: no codebase-details, no style |
| After the code | `drift`, for an epic. Upstream's own tool for this is `egm-drift-report` |

## 11. A mistake to learn from (2026-12-24)

On 2026-12-24 a lead session in this repository ran EGM's reviewers over a planning set and did not follow the protocol.
The result was seven opinions, not an EGM review. That day's record says so itself: all seven at once, briefs by the
lead, no document standards, a set instead of one target (`R:` steward
`django-kedro/reviews/review-egm-lenses-2026-12-24.md`, not yet committed when this page was written). The other facts
in the first column come from the brief for this page.

| What the lead did | What the protocol requires | Source |
|---|---|---|
| Started seven reviewers at once: zoom-out, comprehension, design, structural, style, implementation-readiness and codebase-details | Stages run in sequence. Only the reviewers of one stage run together. Wait for all of them, write the report and finish the fixes before the next stage starts | `I: docs/claude.md § Invocation and resources` |
| Ran one zoom-out and one style pass, so Stage 8 did not run and Stages 7 and 9 did not see corrected text | Stage 8 is a second, new zoom-out that receives the Stage 5 report and checks what the fixes added. Style runs in Stage 7 and again in Stage 9 | `I: skills/egm-review/SKILL.md § Subflow: Zoom Out Review`, `§ Subflow: Implementation Readiness Test` |
| Wrote its own long briefs | Provide only the task, the target, the persona and standard paths, and the named context. Pass the prompt verbatim | `I: docs/claude.md § Reviewer isolation`; `I: skills/egm-review/SKILL.md § Delegation` |
| Put leading questions in them | Do not copy parent deliberation. A leading question hands the reviewer the lead's suspicion, and removes the independence the method exists for | `I: docs/claude.md § Reviewer isolation`; `I: docs/designs/review.md § The Problem` |
| Pointed reviewers at earlier reviews | Keep unrelated history, logs and memory out of the task. Only Stage 8 receives an earlier report | the same; `I: skills/egm-review/SKILL.md § Subflow: Zoom Out Review` |
| Passed no document standard | Zoom-out, design, structural, implementation-readiness and codebase-details each have one, and each of those five personas is told to audit against it. Without it, "compliance with the standard" has no meaning. For comprehension and style, passing none was right | `I: skills/egm-review/SKILL.md § Subflows`; `I: agents/*.md § Instructions` |
| Forced the reviewers' model | The adapters declare `model: inherit`, and no skill sets a model. Upstream states no ban, and its own measured run did the same by hand and said so. A changed default needs its reason in the record | `I: .claude-plugin/agents/*.md`; `U@main: docs/faq.md` |
| Pointed several lenses at a set of documents | `TargetFile` is one design document. Design, structural and style read its `FeatureRange`; implementation-readiness, codebase-details and style read its `DetailedRange` | `I: skills/egm-review/SKILL.md § Inputs`, `§ Step 3` |
| Ran implementation-readiness on a set in planning | Without an implementation plan there is no `DetailedRange`, and Stages 5 to 8 are what is offered | `I: skills/egm-review/SKILL.md § Step 3` |
| Took the reports as chat hand-backs, and recorded them afterwards in one file | Reviewers are read-only and do answer in text; that part is normal. The lead must then write each stage's report file before the next stage, give its path, and keep the findings out of chat | `I: skills/egm-review/SKILL.md § Execution Constraints`, item 1; `§ Subflows` |

What it cost: no finding can be traced to a stage, a standard or a range, so none can be re-audited. The leading
questions make it impossible to say whether a reviewer found something or agreed with something. With no checkpoint, the
operator decided nothing between stages. The findings were not worthless: the record's check confirmed 45 of 76 in full
and 30 in part. They are leads to follow, and the staged reviews of the PRD and the spine are still owed.

The guard [reading]: the reviewer types are listed in every session, so starting them looks like using EGM. It is not.
The protocol is in `SKILL.md`, which the `Skill` tool will not load. If you have not read
`<plugin root>/skills/egm-review/SKILL.md` in this session, you are not running an EGM review.

## 12. Versions and upgrading

### 12.1 What each version is

| Version | Date | What a Claude Code user gets |
|---|---|---|
| Tag `v0.1.0` | 2026-10-27 | Seven skills, seven reviewers, two helper agents, five standards |
| Installed copy, version string `0.1.0`, commit `403d888` | 2026-10-30 | As the tag, plus: Stage 6 starts its reviewer directly, without a standard, and keeps the paraphrase; failed reviewers are `not run`; the clean-round, cap and churn rules; hyphenated skill folders |
| Tag `v0.1.1` | 2026-11-06 | `egm-inventive-catalyst` in Stage 5 and brainstorm; links and URLs in the target handled by the lead; context passed to every stage but 6; the synthesizer writes the file name you give; severity names fixed in resolve; the style persona checks uncalibrated claims; two standards sharpened |
| Tag `v0.2.0` | 2026-12-04 | `egm-lite`; a shorter `egm-review` text with the same stages; shared rules moved to `resources/execution_instructions.md` |
| `main` at `b60338c`, version string still `0.2.0` | 2026-12-22 | 76 commits past the tag: the `/egm` router, Format Modules, attachments, an input check, the citation rule, cost figures |

**The version string does not identify the code.** The marketplace entry points at the repository itself
(`"source": "./"`), and this repository's settings name the marketplace without a tag or commit
(`R: .claude/settings.json`). The installed `0.1.0` is already an example. It is likely, but unverified, that an install
or update today brings `main` under the name `0.2.0`. Read `gitCommitSha` in `installed_plugins.json` to be sure.

### 12.2 What would change for someone used to 0.1.0

- Existing skill names stay (release notes of `v0.2.0`). The stages, their order, report names and gates stay.
  A full review starts one more reviewer.
- The lead must ask before it follows links outside the working directory. A headless run leaves them out.
- An artifact folder outside the working directory, set in an instruction file, needs confirmation. In a worktree here
  the Tier-3 folder is a symlink out of the tree, so that rule would apply.
- `implementation-readiness-standard.md` asks for exact repository-relative paths, fit for a write allowlist.
- Before 1.0, minor versions may change the workflow (`I: docs/releases.md`).
- The five adapters the station command checks are byte-identical in the installed copy, `v0.2.0` and `main`.

### 12.3 How an upgrade would be done

Upstream documents install commands, not an upgrade for Claude Code. `claude plugin --help` lists
`update [options] <plugin>`, "Update a plugin to the latest version (restart required to apply)", and a `marketplace`
group. Their options were not read for this page. Nothing here was run, and nothing here is an instruction to run it.

In this repository an upgrade is an estate change, never a step inside a review. The station command pins the version
(`EGM_PLUGIN_VERSION` in `core/challenge.py`, or `[challenge].plugin_version`) and refuses if any install entry differs,
so a partial upgrade of the 26 entries disables it. The marshal initiative ticket records that the adapters' isolation
is not confirmed beyond `v0.1.0` and that a check before a bump is owed. Checking the version string is not enough. An
upgrade therefore needs a Dream entry, a Spec line and a Story, a decision on the exact commit, a new read of what
changed, and an addendum to this page.

## 13. How to refresh this snapshot

1. List releases: `gh release list --repo google/elephant-goldfish-model`. Read each new note with
   `gh release view <tag> --repo google/elephant-goldfish-model`.
2. Compare `main` with the newest tag, since installs may follow `main`:
   `gh api repos/google/elephant-goldfish-model/compare/<tag>...main`.
3. Read the changed runtime files at the tag: `skills/`, `agents/`, `.claude-plugin/`, `resources/`, `docs/claude.md`,
   `docs/harnesses.md`, `docs/faq.md`, `TESTING.md`.
4. Check the machine: `claude --version`, `claude plugin list`, and the `gitCommitSha` of the install.
5. Check the repository: the six switches in `src/platform/config/flag-overlays.json`, any `[challenge]` block,
   `EGM_PLUGIN_VERSION`, and `DEFAULT_REVIEWERS` in `core/challenge.py`.
6. Add a dated addendum below this section. Name each fact of sections 1 to 12 that it replaces. Do not rewrite the
   body. If section 1 changes, say so in the header line that tells agents where to start.

Open points: how the stage cap and the loop's rounds combine (4.9); whether `claude plugin update` installs the tag or
`main` (12.1); whether the on-trigger index and a team-memory hub should point here, as they do for the BMAD and
conda-forge snapshots. On 2026-12-24 nothing pointed to this page.
