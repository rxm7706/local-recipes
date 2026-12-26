# BMAD Method v7 knowledge base (v7.3.0, as installed)

The detail behind the harness-neutral card, `docs/reference/bmad-v7-agent-card.md`. It describes BMAD Method v7.3.0,
the version installed here, from the installed skills and scripts and from upstream's documentation, read last on
2026-12-26. A line marked **[upstream]** comes from upstream's documentation or source, not from a run in this
repository.

Agents: open the card first, then section 1 here. The versions, refs and skills of the day are
`docs/reference/bmad-estate-llms-full.md`, generated; where a number here differs from it, that page is right.

## 0. Sources and their ranking

An installed skill folder beats the official docs (https://docs.bmad-method.org/). The docs beat the field guides
indexed at `docs/reference/bmad-v7-field-guides.md`, and the field guides beat bmadcode.com.

| Source | What it settles |
|---|---|
| `.agents/skills/bmad-*/`, `.agents/skills/bmod-*/` | What a skill does, its override keys, its module record |
| `_bmad/method/scripts/tickets.py --help`, and each command's `--help` | The ticket tree: layout, commands, output, exit codes |
| `docs/governance/bmad-module-set.toml`, `skills-lock.json` | Which source, ref and commit each skill comes from |
| `bmad-code-org/BMAD-METHOD` (releases, `docs/`) | A later version. Check with `gh release list --repo bmad-code-org/BMAD-METHOD --limit 5` |

## 1. Working card

### 1.1 What to use for what

| You want to | Do this |
|---|---|
| Know what to do next, or anything about the install | Ask `bmad`. It answers from the installed modules |
| Make one clear change | `bmad-agent-dev` with the request, an issue link or a ticket |
| Plan work with several parts | Sofia (`bmad-agent-po`): she writes the initiative and epic tickets and slices stories |
| Write a PRD, a UX or an architecture document | John (`bmad-agent-pm`), Sally (`bmad-agent-ux-designer`), Winston (`bmad-agent-architect`). Each runs `bmad-facilitate` |
| Research, brief, business case | Mary (`bmad-agent-analyst`), `bmad-deep-recon`, `bmad-brainstorming`, `bmad-forge-idea` |
| Condense whole sources into cited notes | `bmad-distill`. `bmad-shard-pro` makes one long document easy to load in parts |
| Find the next ready story | `uv run _bmad/method/scripts/tickets.py next [dir]`, or ask Sofia "what's next?" |
| Build one story unattended | `bmad-agent-dev` in auto mode, through `marshal factory dispatch`; `marshal factory loop` is parked (section 4.4). Run bare, the words `Halt after planning.` in the prompt stop it at `ready-for-dev`; a dispatch has no such switch |
| Read a build's result | The frontmatter of the Story's plan, or of the result file beside its ticket (`<stem>-result.md`): `status`, `blocked_reason`, `review`, `baseline_revision` |
| Accept a built story | `tickets.py mark <ref> done`, or tell Sofia. The build skill never writes `done` |
| Review code | `bmad-code-review` (default level `medium`). It never changes a status |
| Review a document | `bmad-review`, one or more lenses |
| Close an epic | `bmad-retrospective` on the epic, then Sofia closes it |
| Check requirement coverage | `tickets.py trace [dir]`; doctor's linter for EARS and wording, `pixi run -e pyforge-guild python -m pyforge.doctor.bmad_spec_lint.spec_lint <paths>` |
| Change how a skill behaves | `bmad-customize`. It writes sparse files under `_bmad/custom/` and validates them |
| Author or test a skill or a module | `bmad-toolsmith` (Smithy), `bmad-eval` |

### 1.2 Rules that hold

- Never edit an installed skill folder (an update overwrites it, and `skill-lock-check` reds the edit) or
  `_bmad/config.toml` (setup owns it). Team changes go in `_bmad/custom/config.toml`, `_bmad/custom/<skill>.toml` or
  `_bmad/custom/rules.toml`.
- Keep overrides sparse. A key the skill does not declare halts rendering.
- Personal files (`*.user.toml`) are gitignored, and `core.active_initiative` lives there. Automation passes the folder
  to `tickets.py` explicitly.
- Quote a frontmatter value that contains a colon: `title: Fix: login` halts.
- Write requirements in an EARS pattern and carry ids (`CAP-N`, `E0X-REQ-xx`, `INV-N`, `OKR-N`) verbatim.
- A fresh chat per build, and a clean git tree on a branch that fits the epic.
- Statuses in order: `draft`, `ready-for-dev`, `in-progress`, `in-review`, `built`, `done`; plus `blocked` and
  `dropped`. `built` is the last status a build writes, so anything that waits for `done` from the build skill waits
  forever.
- An install, an update or a module change goes only through steward (section 2.2).

### 1.3 Retrieval beside BMAD

`bmad` first. `scribe recall --mode planning` for Dreams, Specs and decisions. Marshal's `codegraph` for symbols.
CocoIndex and graphifyy stay compile extras of `-e pyforge-scribe`.

## 2. Architecture and distribution

### 2.1 The repository is the installation

BMAD ships plain Agent Skills folders. The npm package `bmad-method` is a wrapper over the Skills CLI, which places the
folders from git. `_bmad/` is a small runtime: configuration, shared scripts and your overrides. The `bmad` skill
builds it with `uv`.

| Need | Detail |
|---|---|
| Node.js 22 or newer | For the Skills CLI |
| `uv` | Runs `bmad setup` and every helper script (`uv run <script>`). Scripts declare `requires-python >= 3.11` and their dependencies inline |
| Git | Used by the Skills CLI and by the build workflows |
| A coding tool that loads skills | Claude Code, Codex, Cursor and others |

### 2.2 How this estate installs it

- `docs/governance/bmad-module-set.toml` names each source, its ref, the commit that ref resolves to and the skills
  taken from it. `skills-lock.json` is what the Skills CLI wrote. `pixi run -e pyforge-guild skill-lock-check` holds the
  set, the lock and the folders to each other.
- The Skills CLI is the copy the locked `bmad-method` conda package carries, never `npx`.
- Setup runs from tracked answers: `pixi run -e pyforge-guild bmad-setup`, never a bare `bmad setup`. A question
  `docs/governance/bmad-setup-answers.toml` does not answer stops it.
- A move to a new ref is `pyforge steward upgrade bmad-core --target <ref>`, with `--apply`
  (`docs/how-to/upgrade-bmad-core.md`). A module's missing skills are laid by `pyforge steward provision --module <row>`.
- Every skill is a real folder under `.agents/skills/`; `.claude/skills/` and `.devin/skills/` hold only links to it
  (operator ruling 2026-12-07 (bd)).

### 2.3 The modules

| Module | Source | Skills |
|---|---|---|
| `core-tools` | `bmad-code-org/BMAD-METHOD/skills/core-tools` | `bmad`, `bmad-advanced-elicitation`, `bmad-brainstorming`, `bmad-customize`, `bmad-deep-recon`, `bmad-distill`, `bmad-facilitate`, `bmad-forge-idea`, `bmad-party-mode`, `bmad-review`, `bmad-shard-pro` |
| `method` | `bmad-code-org/BMAD-METHOD/skills/method` | `bmad-agent-analyst`, `bmad-agent-architect`, `bmad-agent-dev`, `bmad-agent-pm`, `bmad-agent-po`, `bmad-agent-ux-designer`, `bmad-code-review`, `bmad-project-context`, `bmad-retrospective`, `bmad-walkthrough` |
| `toolsmith` | `bmad-code-org/BMAD-METHOD/skills/toolsmith` | `bmad-toolsmith`, `bmad-eval` |
| `creative` | `bmad-code-org/BMAD-METHOD/skills/creative` | `bmad-creative-agent-director` (Clio) |
| `founder` | `bmad-code-org/BMAD-METHOD/skills/founder` | `bmad-founder-agent-advisor` (Nadia) |
| `tea` | `bmad-code-org/bmad-method-test-architecture-enterprise/skills` | `bmad-tea` (Murat) and the `bmad-tea-*` workflows |
| `bmad-loop` | `bmad-code-org/bmad-loop` | `bmad-loop-setup`, `bmad-loop-resolve`, `bmad-loop-sweep` |
| `skf` | `armelhbobdad/bmad-module-skill-forge/skills` | The `skf-*` skills (Ferris) |

Skill Forge and Toolsmith do different work. Toolsmith builds, reviews and packages skills, agents and modules. Skill
Forge compiles a skill from source code, records where each fact came from and pins the source version; the eight
`pyforge-<station>` skills are its output.

### 2.4 Module files

| File | Where | Holds |
|---|---|---|
| `bmod.toml` with `[bmod]` | `bmod-<code>/`, or the skill folder of a single-skill module | `code`, `version`, `update_source`, `skills`, `required_skills`, `scripts`, `[[bmod.config_questions]]` (`key`, `prompt`, `default`, `scope`), `[bmod.config_defaults]`, `[[bmod.knowledge]]` |
| `bmod.toml` with `[skill]` | Each member skill | `bmod` (record folder), `source`, dependencies, `scripts`, and `[skill.help]`: `phase`, `summary`, `when`, `not_when`, `writes`, `after`, `persona` |
| `help/routing.toml` | Record folder | The routes `bmad` answers from (`kind`, `when`, `recommend`, `alt`, `why`, `topic`) |
| `help/<topic>.md` | Record or skill folder | Help topics. A team adds its own under `_bmad/custom/knowledge/` |
| `roster.toml` | Record folder | The module's agents and groups |
| `retired.toml` | Record folder | Skill names a release renames or removes. The upgrade reads it from the target |
| `migration-<n>.toml` | Record folder | Prose rules an agent follows to move artifacts; not a script |

`[bmod] scripts` are installed by setup into `_bmad/<code>/scripts/`: for method, `tickets.py` and `frontmatter.py`. The
shared scripts are in `_bmad/scripts/`. Setup owns both folders: a local edit there is overwritten.

### 2.5 The `_bmad/` folder

```text
_bmad/
  config.toml              setup-owned team defaults, committed
  custom/
    config.toml            team overrides, committed
    config.user.toml       personal, gitignored; holds core.active_initiative
    rules.toml             cross-skill team rules
    <skill>.toml           per-skill team override; <skill>.user.toml is the personal one
    knowledge/             team help topics
    facilitate-templates/  template extensions
  scripts/                 the shared core scripts
  method/scripts/          tickets.py, frontmatter.py
  render/                  generated, gitignored
```

### 2.6 Update sources on a private or air-gapped estate

A module's `update_source` is one of four kinds **[upstream]**:

| Kind | Read from |
|---|---|
| `github:<owner>/<repo>[/<path>]` | `raw.githubusercontent.com`, the `main` branch only |
| `https://<base>` | `<base>/<folder>/bmod.toml` on any host |
| `file:<path>` | A local path, absolute or relative to the project |
| `plugin:<name>` | Nothing: the plugin manager owns updates |

- An internal module declares `https://` or `file:`. A mirror of an upstream module rewrites `github:` or accepts a
  failed update check.
- The Skills CLI takes a GitHub `owner/repo`, any git host over HTTPS or SSH with the credentials git has, a local path,
  a direct download, and a site that publishes `/.well-known/agent-skills/index.json`. A `#ref` selects a branch, a tag
  or a commit, and the lock records the commit.
- The Skills CLI sends telemetry and an audit request to `skills.sh`. `DO_NOT_TRACK=1` or `DISABLE_TELEMETRY=1` turns
  both off; set one on every run.
- Every helper script runs through `uv run` with inline dependencies (`pyyaml` in most), so an air-gapped host needs a
  Python package mirror or a warm `uv` cache.

## 3. Configuration

### 3.1 Precedence

One repository, highest first:

```text
1. _bmad/custom/config.user.toml             personal, gitignored
2. _bmad/custom/config.toml                  team overrides, committed
3. _bmad/config.toml                         setup-owned team defaults, committed
4. <module>/bmod.toml [bmod.config_defaults] shipped defaults
```

With an outer workspace (a parent folder's `_bmad/`, or `git config bmad.workspace <path>`) the workspace's files join
the chain. `core.standalone = true` ignores any outer workspace.

This repository adds two project layers through `scripts/bmad_resolve_config.py`:
`docs/reference/agent-instruction-notes.md` § *Multi-Project Pattern* lists all six.

Per-skill overrides, highest first: `_bmad/custom/<skill>.user.toml`, `rules.user.toml`, `<skill>.toml`, `rules.toml`,
then the skill's own `customize.toml`.

Merge rules: scalars replace; tables merge key by key; arrays of tables keyed by `code` or `id` replace in place and
append new keys; any other list appends (defaults, then team, then personal). An override cannot delete a base list
item. An agent's name and title cannot be overridden. No override patches the step prose of an installed skill: a
different step is a new skill.

### 3.2 Keys

| Key | Scope | Controls |
|---|---|---|
| `core.output_folder`, `core.project_name` | Team | Store root; project name |
| `core.active_initiative` | Personal | The active initiative, standalone epic, or child initiative of a program |
| `core.standalone` | Team or personal | `true` ignores any outer workspace |
| `core.models`, `core.models.<harness>` | Personal | Ordered model lists per tier |
| `core.knowledge_sources.<id>` | Team or personal | Read-in sources: `kind` = `mcp`, `cli`, `path`, `url` |
| `core.artifact_destinations.<id>` | Team or personal | One-way write-out: `kind` = `mcp`, `cli`, `path`, `host`; `mode` = `ask`, `manual`, `auto`, `disabled` |
| `modules.method.repo_topology` | Team | `monorepo` or `polyrepo` |
| `modules.core-tools.design_system` | Team | Path to a design system |
| `modules.founder.record_folder`, `modules.creative.record_folder` | Team | Record folders |

### 3.3 Worktrees

Read-only scripts find `_bmad/` in three steps: up from the working directory; through a linked worktree's `.git` to the
main checkout; then `git config bmad.workspace`. A worktree that has its own `_bmad/` uses it. A setup command that
writes refuses to cross a worktree or workspace boundary unless `--project-root` is passed.

## 4. Agents, documents and builds

### 4.1 The agents

| Agent | Skill | Role |
|---|---|---|
| The BMad Agent | `bmad` | Install, help, routing, the active initiative |
| Mary | `bmad-agent-analyst` | Research, briefs, business case |
| John | `bmad-agent-pm` | PRD, launch, pitch |
| Sofia | `bmad-agent-po` | The ticket tree: spec, slice, refine, board, validate, replan, the ticket store |
| Sally | `bmad-agent-ux-designer` | UX documents, design systems, brand identity |
| Winston | `bmad-agent-architect` | Architecture, decision records, security and readiness reviews |
| Amelia | `bmad-agent-dev` | Build, orchestrate, refactor, simplify, debug, test |
| Clio, Nadia, Smithy, Murat, Ferris | Creative, Founder, Toolsmith, TEA, Skill Forge | Optional modules |

The document agents coach the templates of `.agents/skills/bmod-method/doc-templates/` through `bmad-facilitate`. The
eight station personas (`bmad-agent-<station>`) are this repository's own skills.

### 4.2 The ticket tree

```text
program-<slug>/                       optional
  program-<slug>.md
  tickets/tickets.toml                [[initiative]] entries
  tickets/initiative-<slug>/
    initiative-<slug>.md              the spec at this level
    .memlog.md                        its decisions
    tickets/tickets.toml              [[epic]] entries, in build order
    tickets/epic-<slug>/
      epic-<slug>.md
      epic-<slug>-retrospective.md
      tickets/tickets.toml            [[entry]] items
      tickets/story-<slug>.md         the refined story
      tickets/story-<slug>-plan.md    the build plan; owns the status where it exists
      tickets/story-<slug>-result.md  the result a build writes; owns the status where there is no plan
backlog/                              loose story, bug and spike files
```

- A container ticket (`program`, `initiative`, `epic`) is the spec at its level. An `[[entry]]` has `id`, `type`
  (`story`, `spike`, `bug`), `title`, `description`, `verify`, `covers`, `after`, `hitl` and `risk`, and is referenced as
  `<epic id>.<entry id>`.
- With no plan and no result file the board shows `planned` (a bare entry) or `backlog` (a story file alone).
- A story whose prerequisite reads `built`, `in-review` or `done` can start.

`tickets.py` (at `_bmad/method/scripts/tickets.py`) prints one JSON object per call. Exit 0 is success, 1 a malformed
tree, 2 an operation the store forbids.

| Command | Purpose |
|---|---|
| `next [dir] [--synced]` | `ready_to_refine`, `ready_to_start`, `in_progress`, `blocked` |
| `status [dir]` | Every ticket in build order, counts, `next_id`, drift and dependency flags |
| `trace [dir]` | Coverage of requirements, invariants, OKRs, context paths and plans |
| `find [dir] <ref>` | One ticket with its entry, epic, story file, prerequisites and plan path |
| `body [dir] <ref>` | The clean body for an external tracker |
| `pull <dir> <id>` | Write an entry's story file |
| `mark [dir] <ref> <status> [--assignee] [--baseline] [--blocked <reason>]` | Write a status (repository store only) |
| `mirror [dir]` | Write tracker ids and statuses into story files (tracker stores only) |
| `note [dir] <ref> <text>` | A one-line note on a ticket no build has started |
| `add <dir>`, `move <from> <ref> <to>` | Append an entry, or move one with its files |

The store is the git-backed repository store by default; starters ship for GitHub Issues, Jira, Linear, Notion and
Trello **[upstream]**. This repository uses the repository store.

### 4.3 Builds (`bmad-agent-dev`)

`bmad-agent-dev` renders its workflow with the settings of `_bmad/custom/bmad-agent-dev.toml`, and one run can set a key
with `--set workflow.<key>=<value>`:

| Key | Values |
|---|---|
| `workflow.interactive` | `true` (a person in the chat) or `false` (unattended) |
| `workflow.orchestrator` | `false` (build in this session) or `true` (delegate to fresh subagents) |
| `workflow.review` | `none`, `low`, `medium` (default), `high`, or a level the team adds |
| `workflow.commit` | `local` (commit, never push) or `none` |
| `workflow.verify_commands` | Commands that replace the automatic check discovery |
| `workflow.extra_review_lenses` | Team review checks, added to the built-in ones |

The unattended contract (`.agents/skills/bmad-agent-dev/references/factory-contract.md`):

- One ticket per invocation. The orchestrator picks the ticket, reads the frontmatter, not the chat, and marks `done`.
- `Halt after planning.` in the prompt, or `plan_checkpoint = true` on an unrefined ticket, stops the run at
  `ready-for-dev` before it edits code or tests. `done_checkpoint = true` stops it at `built` with a note for a sign-off.
- The terminal statuses are `ready-for-dev`, `built` and `blocked` (with `blocked_reason`), written to the result file
  or to the plan that exists.
- Every checkpoint, blocked stop and completion ends with one fenced `json` summary.

### 4.4 How marshal runs these builds

| Verb | What runs | State |
|---|---|---|
| `marshal factory dispatch` | One Story, one `bmad-agent-dev` session in auto mode, in a fresh worktree. `marshal factory drain` launches several, one after another | The measured front door |
| `marshal factory loop <station>` | The bmad-loop engine over a station's Stories, in its loop home `~/.bmad-loops/<station>`. `marshal factory attach` follows a run and `marshal factory resume` continues one | Parked: all three refuse before any launch, with one `MRS-LOOP-019` line and exit 2 |

- The park ends after a released bmad-loop passes marshal's check: its ticket mode is verified against marshal's harness
  range, and it drives `bmad-agent-dev`. The installed bmad-loop, 0.13.2, takes its Stories from two sources only, a
  sprint status feed or a typed story list in a spec folder (`[stories] source` in `.bmad-loop/policy.toml`). The ticket
  tree is neither.
- A ticket mode is upstream work that no release carries. It reads the tree through the project's `tickets.py`, needs the
  repository store, and refuses a workspace of several repositories **[upstream]**.
- Each loop home is a git worktree. One that has its own `_bmad/` uses it (section 3.3).
- The loop homes also sit behind the flag `pyforge.marshal.loop_homes`, which is on.

### 4.5 Review and retrospective

- `bmad-code-review` takes a branch, a pull request, a diff, files or a result file, at level `low`, `medium` or `high`.
  It appends a dated `## Code Review` block and never changes a status. `workflow.fixes` says whether it applies its
  fixes or hands them over.
- `bmad-review` runs one or more lenses over a diff or a document: adversarial critique, edge cases, verification gaps,
  structure, prose.
- `bmad-retrospective` turns the friction of finished work into checks, rules and context, or records an epic's verdict.
- `bmad-deep-recon` cites a file line, a commit or a source for each claim.
- Implementation and review stay separate sessions here (`AGENTS.md` § *Behavioural guidelines (every harness)*).

## 5. Writing requirements

EARS applies to requirement and invariant documents and to tickets. Six patterns:

| Pattern | Form |
|---|---|
| Ubiquitous | `The <system> shall <response>.` |
| Event-driven | `WHEN <trigger>, the <system> shall <response>.` |
| State-driven | `WHILE <precondition>, the <system> shall <response>.` |
| Unwanted behaviour | `IF <condition>, THEN the <system> shall <response>.` |
| Optional feature | `WHERE <feature is included>, the <system> shall <response>.` |
| Complex | Combine the keywords before `the <system> shall <response>.` |

Wording: one word, one meaning; active voice with a named actor; one requirement per sentence; at most 25 words per
specification clause and 20 per procedural step; direct verbs; measurable bounds (no `fast`, `robust`, `gracefully`,
`etc.`); explicit noun references. Narrative templates keep a natural voice, and the linter skips them.

| Id | Where | Meaning |
|---|---|---|
| `INIT-NN` | Program PRD | One bounded initiative of a program |
| `CAP-N` | Initiative PRD and ticket | A durable capability. Here it carries the prefix of its Spec, `<PREFIX>-CAP-<n>` (`docs/foundry/capability-id-map.yaml`) |
| `E0X-REQ-xx`, `REQ-NN` | Epic, story | One atomic requirement |
| `INV-N` | Any container | A pass or fail invariant all child work obeys |
| `OKR-N` | Any container | A measurable key result |

Sofia carries ids verbatim down the tree. A build copies them into its plan or result file, and code review and
retrospective verdicts cite them.

## 6. Watch-outs

1. **Unknown override keys halt rendering.** Validate a change with `pixi run -e pyforge-guild bmad-override-check`.
2. **`built` is not `done`.** The orchestrator writes `done`.
3. **Setup owns `_bmad/scripts/` and `_bmad/<module>/scripts/`.** This repository's own tools live in `scripts/`,
   `scripts/memlog.py` among them.
4. **`active_initiative` is personal and gitignored.** CI, a fresh clone and a worktree have none; pass the folder.
5. **Update checks read a source's `main` branch, not the pinned ref.** A pinned install reports `pinned`.
6. **Skills CLI telemetry** names the repository and the skills unless `DO_NOT_TRACK=1` is set.
7. **Plugin installs change the slash commands** and are never updated by setup. Do not mix plugin, project and global
   installs.
8. **A script without inline dependencies starts a stray `.venv`** when `uv run` runs from a package directory. Run it
   from the repository root.
9. **The released bmad-loop cannot read this ticket tree**, so marshal's loop homes are parked (section 4.4). Report a
   parked home as parked, never as broken or idle.

## 7. Refreshing this page

When `docs/governance/bmad-module-set.toml` moves to a new ref, read what the release changes against sections 2 to 6,
correct the page in place, and set the version in its title. The upgrade pre-flight
(`docs/how-to/upgrade-bmad-core.md`) lists the skills, override keys and setup questions a target changes.
