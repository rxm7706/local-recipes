# BMAD Method v7 knowledge base (v7.0.0 to v7.3.0)

Captured 2026-12-05 from upstream's primary sources (section 0.1 lists each), on the operator's request for a
read-only v7 knowledge base before any migration (scribe Story 24.4).
Verified against: BMAD-METHOD `v7.2.0` (2026-12-04), the newest release on 2026-12-05.
Research was read-only: nothing was installed, no `bmad setup` ran, no file in the repository changed.
Everything below comes from primary sources fetched that day unless a line says otherwise.
Agents: start at section 17, then section 12; where the two differ, section 17 holds. Operators planning the move: sections 8 to 11.
Agents on any harness: open `docs/reference/bmad-v7-agent-card.md`. Section 17 is the 7.3.0 session path.
This is a dated snapshot. It is not revised in place: section 13 says how a later release is recorded.
Read section 14 with the body: an addendum of 2026-12-06 that corrects or updates sections 2.2, 2.3, 7.4, 8.1,
8.2, 8.4, 9, 10 and 11.
Section 18 (2027-01-01) is the conda route: BMAD v7.3 in any project with pixi alone, and how to test it.
Section 19 (2027-01-01) is the configuration of a repository, new or existing: what was run, and which lines above it corrects.

## 0. Sources, coverage and corrections to the brief

### 0.1 What was read

| Source | What was read | Result |
|---|---|---|
| GitHub releases, `bmad-code-org/BMAD-METHOD` | Full bodies of v7.0.0 (2026-11-29), v7.0.1 (2026-11-30), v7.1.0 (2026-11-30), v7.2.0 (2026-12-04) | Read whole |
| Repository at tag `v7.2.0` | File tree (1,072 files) and 53 files: docs, module records, migrations, script headers | `main` was 0 commits ahead of `v7.2.0` at fetch time, so v7.2.0 is the newest code |
| `docs/` at `v7.2.0` (the docs-site source) | `start/install-bmad`, `start/the-bmad-agent`, `reference/configuration`, `reference/module-files`, `reference/skills-and-agents`, `reference/ticket-tree`, `reference/autonomous-loop-contract`, `toolsmith/migrate-an-old-module`, `agents/agents`, `agents/sofia-po`, `build/autonomous-development-loops`; parts of `build/build-a-change`, `customize/adopt-bmad-across-a-team`, `customize/add-modules` | Read |
| Module files at `v7.2.0` | Every `retired.toml`; `bmod.toml` of core-tools, method, toolsmith; `modules.toml` catalog; `config.template.toml`; `migration-1.toml`, `migration-2.toml`; `help/v6-to-v7.md`; `guidance-method.md`; `bmad` skill `SKILL.md`, `references/setup.md`, `references/migrate.md` | Read whole |
| Scripts at `v7.2.0` | `migrate_v6.py` (constants and docstring), `setup.py` (CLI flags, shared-script allowlist), `spec_lint.py` (CLI), `tickets.py` (subcommand list) | Read in part, not line by line |
| `bmad-code-org/bmad-installer` (`main`) | README | Read whole; installer source code not read |
| `bmad-code-org/bmad-plugins` (`main`) | README | Read whole |
| `bmad-code-org/bmad-loop` (`main`, 0.13.2) | README (scanned), `docs/setup-guide.md` v7 section, `docs/tickets-guide.md` first part, `bmod.toml` | Read |
| `bmad-method-test-architecture-enterprise` (TEA, 4.10.3) | README (scanned), `bmod.toml`, `retired.toml` | Read |
| `armelhbobdad/bmad-module-skill-forge` (SKF, v12.0.0) | File tree, README scan | Read |
| docs.bmad-method.org (live) | Home page and install page | Matches the `v7.2.0` docs source |
| bmadcode.com and bmadcode.com/method (live) | Both pages | Home page carries no version detail. `/method` still describes v6.12.0 |
| npm registry | `bmad-method` dist-tags | `latest` 7.2.0, `next` 7.2.0, `rollback` 4.39.0 |
| conda-forge | `pixi search` for the package | 7.2.0 and 7.1.0 published beside the 6.12.x builds |

Not covered: the remaining ~60 docs pages (agent pages for Mary, John, Sally, Winston, Amelia; Founder, Creative and
Toolsmith guides; template references), `CHANGELOG.md` as a separate check against the release bodies, and any
behaviour that only running the tools would show. No v7 command was executed, so every statement about what a
command does is what the documentation and source say, not an observation.

### 0.2 Corrections to the research brief

| Brief said | Primary sources say |
|---|---|
| Config precedence starts at `~/.bmad/config.toml` | True for v7.0.0 and v7.0.1 only. v7.1.0 removed the machine-wide `~/.bmad/` config folder. From v7.1.0 the chain is four in-repo layers, or seven with a workspace (section 4.1) |
| Optional add-ons include `gds` | Game Dev Studio is not a v7 module. Docs: "currently v6.12, v7 coming soon". The installer's codes are `method`, `toolsmith`, `tea`, `bmad-loop`, `creative`, `founder` |
| Module code `loop` | The code is `bmad-loop`; `loop` is an alias. Also `bmm` aliases `method` and `cis` aliases `creative` |
| `bmad-quick-dev` to `bmad-build` and `bmad-dev-auto` to `bmad-build-auto` are v7 renames | They are listed in v7 `retired.toml`, but the rename already shipped during v6 (bmad-loop's README calls `bmad-dev-auto` the "pre-rename" name). A 6.12 project already has the new names. What changes in v7 is their contract (section 5.4) |
| `bmad-ticket` is a v6 skill | It is a 6.13 pre-release name, never in 6.12. Same for `bmad-preview-ticketing` |
| `bmad setup` detects `_bmad/_config/manifest.yaml` | The npm installer (`npx bmad-method`) does that check and warns. `bmad setup` then finds v6 traces through `migrate_v6.py`, and `bmad migrate method` moves the artifacts. Three separate actors (section 7.1) |
| `.venv` conflicts are a known caveat | No v7 source read mentions `.venv`. Not confirmed. See the local note in section 8 |
| bmadcode.com/method is a v7 source | It is stale: shows "V6.12.0", `npx bmad-method install`, Node 20.12+, `SPEC.md`/`.memlog.md` and three override layers. Do not use it for v7 facts |

### 0.3 Version-sensitive facts

| Fact | v7.0.0 / v7.0.1 | v7.1.0 | v7.2.0 |
|---|---|---|---|
| `~/.bmad/config.toml`, `~/.bmad/facilitate-templates/`, `~/.bmad/voice-bible.md` | Read | Removed; all config, templates and knowledge are under `{project-root}/_bmad/` | Removed. The npm installer still writes `~/.bmad/last-agents.json` (its last agent pick) |
| Git worktree resolution of `_bmad/` | `{project-root}` resolves upward from the working directory | Follows `.git` to `gitdir` to `commondir` when `_bmad/` is absent locally; inherits `*.user.toml` read-only | Fix: a worktree nested in its own main checkout (`.claude/worktrees/`) no longer stacks that checkout as an outer workspace |
| Workspace sharing | None | `git config bmad.workspace <path>`, up to 7 layers, `core.standalone`, `--no-workspace` | Same |
| Cross-skill rules | None | `_bmad/custom/rules.toml`, `rules.user.toml` | Same |
| `[bmod.config_defaults]` | None | Added | Same |
| `--check` on `resolve_config.py`, `resolve_customization.py` | None | Added | Same |
| Requirement ids Sofia writes | `R<n>` wrappers, `FR`, Given/When/Then | Same | Verbatim `INIT`, `CAP`, `E0X-REQ`, `INV`, `OKR`; legacy ids still read |
| Sofia's ticket template | One `ticket_template` | Same | Five: `initiative`, `epic`, `story`, `bug`, `spike`; a set `ticket_template` still overrides all |
| `spec_lint.py`, `tickets.py trace` | None | None | Added |
| Setup prompts for models, tooling, sources, destinations | Asked | Asked | Removed from `bmad setup`; schemas stay, set them through `bmad-customize` |
| `detect_env.py` in `_bmad/scripts/` | No | No | Installed |
| Render snapshot folder names | Long | Long | Shortened to a 12-character hash |
| Pre-commitment runs with no `active_initiative` | Prompt | Prompt | Write under `{output_folder}/` silently; folded into a container later ("fold-on-commit") |

Release cadence: four BMAD-METHOD releases in six days, and ten TEA releases between 2026-11-30 and 2026-12-04.
Expect more point releases.

## 1. Executive summary: the five shifts

1. **The repository is the installation.** v6 was an npm installer that copied modules into `_bmad/` and compiled
   skills per IDE. v7 ships plain Agent Skills folders. `npx bmad-method` is now a thin wrapper over the Skills CLI
   (`npx skills add`), and `_bmad/` is a small runtime (config, shared scripts, your overrides) that the `bmad` skill
   builds with `uv`. Node.js 22+ and `uv` (Python 3.11+) become hard requirements.
2. **One front door and one record per module.** `bmad` replaces `bmad-help` and every installer menu: setup, status,
   update, repair, migrate, module add and remove, active initiative, help. Each module carries a `bmod.toml` record
   with `retired.toml`, `roster.toml`, `help/routing.toml` and `migration-<n>.toml` beside it. Per-skill
   `module-manifest.toml`, `module.yaml`, `module-help.csv` and `_bmad/_config/*` are gone.
3. **A ticket tree replaces `epics.md`, `sprint-status.yaml`, `stories.yaml` and spec folders.** Programs,
   initiatives, epics and stories are markdown tickets with `tickets.toml` breakdowns. Each ticket is the spec at its
   level. Sofia (`bmad-agent-po`) owns the tree; `bmad-spec`, `bmad-sprint-planning`, `bmad-create-epics-and-stories`
   and `bmad-correct-course` are removed. Status lives in per-ticket plan files and is read through `tickets.py`.
4. **One facilitation engine behind four specialist agents.** `bmad-prd`, `bmad-product-brief`, `bmad-prfaq`,
   `bmad-ux` and `bmad-architecture` are removed. Mary, John, Sally and Winston coach 35 document templates through
   `bmad-facilitate`. Creative (Clio) replaces CIS, Toolsmith (Smithy) replaces BMad Builder.
5. **Stricter contracts everywhere.** Config is layered TOML with no YAML fallback. The renderer halts on any
   override key a skill does not declare. Frontmatter must be valid YAML. Builds stop at `built` and never write
   `done`. v7.2 adds EARS requirements, verbatim id traceability and two deterministic checkers.

## 2. Architecture and distribution

### 2.1 Prerequisites

| Need | Detail |
|---|---|
| Node.js | 22 or newer, with npm (required by the Skills CLI). v6.12 needed 20.12+ |
| uv | Required for `bmad setup` and every helper script (`uv run <script>`); it provisions Python itself. Scripts declare `requires-python >= 3.11` and inline dependencies such as `pyyaml>=6.0.2,<7`. Without `uv`, the npm installer warns and still installs skills, but `bmad setup` stops |
| Git | Used by the installer, the Skills CLI and build workflows |
| A coding tool that loads skills | Claude Code, Codex, Cursor and others |

### 2.2 Three install routes

| Route | Commands | Notes |
|---|---|---|
| Installer (recommended) | `npx bmad-method` (interactive), `npx bmad-method install -m method,creative -t claude-code,codex -y` (headless), `npx bmad-method update`, `npx bmad-method status` | Always installs `core-tools`. Installs whole modules. Warns on a v6 project. The interactive form refuses to start inside a coding agent; add `--yes` there |
| Skills CLI | `npx skills add bmad-code-org/BMAD-METHOD/skills/core-tools --skill '*'` then `npx skills add bmad-code-org/BMAD-METHOD/skills/method --skill '*'` | Core tools first: they hold `bmad`. A record without its skills, or skills without their record, is a partial install the BMad Agent cannot run |
| Plugin marketplace | Claude Code: `/plugin marketplace add bmad-code-org/bmad-plugins`, `/plugin install bmad-core-tools@bmad`, `/plugin install bmad-method@bmad`. Terminal: `claude plugin install bmad-core-tools --marketplace bmad-code-org/bmad-plugins` | No Node.js needed. Seven modular plugins plus a self-contained `bmad` bundle (core-tools, method, toolsmith). Slash commands gain the plugin prefix: `/bmad-core-tools:bmad setup`, or `/bmad:bmad setup` for the bundle. `bmad setup` never overwrites plugin-managed copies; update through the plugin manager |

After any route: open the coding tool in the project and run `/bmad setup`.

Installer flags (`bmad-installer` README):

| Flag | Meaning |
|---|---|
| `-d, --directory <path>` | Project directory (default: current) |
| `-m, --modules <codes>` | Codes or module folders. A `#ref` pins a branch or tag: `-m method#v7.0.0`. Anything with `/` is a custom source |
| `-t, --tools <ids>` | Coding agent ids; `--list-tools` prints them |
| `-y, --yes` | No prompts. Without `-m` it installs `method` and `toolsmith` |
| `--action <name>` | `install`, `update` or `quick-update`; kept so 6.12-era scripts still parse |
| `--no-telemetry` | Sets `DO_NOT_TRACK=1` for the Skills CLI |
| `--copy` | Copy instead of symlink |
| `--debug` | Print every child command |

A 6.12 flag the v7 installer dropped prints one line and exits without installing. `update` and `status` stop on a
v6-only project.

Telemetry: the installer sends nothing. The Skills CLI sends two GET requests to `www.skills.sh` per install (repo
`owner/repo`, skill names, `SKILL.md` paths, agent ids, CLI version), only for sources GitHub confirms are public.
`--no-telemetry`, `DO_NOT_TRACK` or `DISABLE_TELEMETRY` turns it off.

Where skills land: the Skills CLI decides. One agent: that agent's folder (`.claude/skills/`). Several agents: written
once to `.agents/skills/` and each agent's folder is linked to it. The CLI writes `skills-lock.json` (content hash and
commit per skill); commit it. `npx skills install --frozen-lockfile` restores exactly.

### 2.3 Modules at v7.2.0

| Code (alias) | Source | Record | Version | Skills |
|---|---|---|---|---|
| `core-tools` | `BMAD-METHOD/skills/core-tools` | `bmod-core-tools` | 7.2.0 | `bmad`, `bmad-advanced-elicitation`, `bmad-brainstorming`, `bmad-customize`, `bmad-deep-recon`, `bmad-facilitate`, `bmad-forge-idea`, `bmad-ingest`, `bmad-party-mode`, `bmad-review`, `bmad-shard-pro` |
| `method` (`bmm`) | `BMAD-METHOD/skills/method` | `bmod-method` | 7.2.0 | `bmad-agent-analyst`, `bmad-agent-architect`, `bmad-agent-dev`, `bmad-agent-pm`, `bmad-agent-po`, `bmad-agent-ux-designer`, `bmad-build`, `bmad-build-auto`, `bmad-code-review`, `bmad-project-context`, `bmad-qa-generate-e2e-tests`, `bmad-retrospective`, `bmad-walkthrough` |
| `toolsmith` | `BMAD-METHOD/skills/toolsmith` | `bmod-toolsmith` | 7.2.0 | `bmad-toolsmith`, `bmad-eval` |
| `founder` | `BMAD-METHOD/skills/founder` | the skill itself | 7.2.0 | `bmad-founder-agent-advisor` (Nadia) |
| `creative` (`cis`) | `BMAD-METHOD/skills/creative` | the skill itself | 7.2.0 | `bmad-creative-agent-director` (Clio) |
| `tea` | `bmad-method-test-architecture-enterprise/skills` | `bmod-tea` | 4.10.3 | `bmad-tea` (Murat) and eight `bmad-tea-*` workflows. Requires `bmad` 7.0.2 or newer |
| `bmad-loop` (`loop`) | `bmad-loop/skills` | `bmod-bmad-loop` | 0.13.2, tier "experimental" | `bmad-loop-setup`, `bmad-loop-resolve`, `bmad-loop-sweep`. Requires `bmad` and `bmad-build-auto` at 6.13.0 or newer. The orchestrator itself is a `uv tool` |

Note: TEA requires `bmad` 7.0.2, and no BMAD-METHOD tag `v7.0.2` exists. v7.1.0 and later satisfy it; v7.0.0 and
v7.0.1 do not.

### 2.4 Module files (replace per-skill manifests)

| File | Where | Holds |
|---|---|---|
| `bmod.toml` with `[bmod]` | `bmod-<code>/` folder, or the skill folder of a single-skill module | `code`, `version` (SemVer; `-dev` and `+build` rejected), `update_source` (`github:`, `https://`, `file:` or `plugin:`), `skills`, `required_skills`, `recommended_skills`, `scripts`, `changelog_url`, `tour_highlights`, `pre_install_message`, `post_install_message`, `[[bmod.config_questions]]` (`key`, `prompt`, `default`, `scope` = `team` or `user`), `[bmod.config_defaults]` (v7.1+), `[[bmod.knowledge]]` |
| `bmod.toml` with `[skill]` | Each member skill | `bmod` (record folder), `source` (must equal the record's `update_source`), optional dependencies and `scripts`, and `[skill.help]`: `phase` (`analyze`, `plan`, `implement`, `validate`, `anytime`), `summary`, `when`, `not_when`, `writes`, `after`, `persona` |
| `help/routing.toml` | Record folder | `role`, `not_for`, `rules`, optional `status_script` and `docs_url`, `[[routes]]` (`kind`, `when`, `recommend`, `alt`, `why`, `topic`), cross-module `[[slots]]`, `[[sources]]`. Replaces `help/help.md` and `module-help.csv`; a module with only `help/help.md` still works |
| `help/<topic>.md` | Record or skill folder | Frontmatter `title`, `when`, `tags`, `related`. Teams add their own under `_bmad/custom/knowledge/` |
| `roster.toml` | Record folder | `[[members]]` (`code`, `skill`, `name`, `icon`, `title`, `intro`, `persona`) and `[[groups]]`. Required when a module has an agent. Replaces `[agents.*]` tables in config |
| `retired.toml` | Record folder | `renamed = [{ from, to }]`, `removed = [...]`. A retired name is never reused |
| `migration-<n>.toml` | Record folder | `[migration]` with `module`, `from`, `to`, `title`, `summary`, `detect`, `guide`, `checklist`. A file missing any of these is skipped. The file is prose rules an agent follows, not a script |

`[bmod] scripts` are installed by setup into `_bmad/<code>/scripts/`: for method, `_bmad/method/scripts/tickets.py`,
`spec_lint.py` and `frontmatter.py`. Core scripts on the allowlist go to `_bmad/scripts/`: `bmod_utils.py`,
`config_utils.py`, `detect_env.py`, `frontmatter.py`, `knowledge.py`, `list_templates.py`, `render_skill.py`,
`resolve_config.py`, `resolve_customization.py`, `roster.py`, `setup_check.py`. `memlog.py` is not on it.

### 2.5 The `_bmad/` folder, v6.12 versus v7

```text
v6.12                                   v7.2
_bmad/                                  _bmad/
  _config/manifest.yaml        (gone)     config.toml              setup-owned team defaults, committed
  _config/files-manifest.csv   (gone)     custom/
  _config/skill-manifest.csv   (gone)       config.toml            team overrides, committed
  _config/bmad-help.csv        (gone)       config.user.toml       personal, gitignored; holds core.active_initiative
  core/config.yaml             (gone)       rules.toml             cross-skill team rules (v7.1+)
  core/module-help.csv         (gone)       rules.user.toml        personal rules, gitignored
  bmm/config.yaml              (gone)       <skill>.toml           per-skill team override
  bmm/module-help.csv          (gone)       <skill>.user.toml      per-skill personal override
  core/v6-shims, bmm/v6-shims  (gone)       facilitate-templates/  template extensions
  config.user.toml             (not read)   ingest-templates/      ingest template extensions
  <module>/ (full module trees)(gone)       knowledge/             team help topics
  scripts/memlog.py            (gone)       .gitignore             "*.user.toml"
  custom/                      (kept)     scripts/                 the 11 allowlisted core scripts
  config.toml                  (kept,     method/scripts/          tickets.py, spec_lint.py, frontmatter.py
                                rewritten) render/                 generated, gitignored
skills: compiled per IDE by installer   skills: plain folders placed by the Skills CLI, tracked by skills-lock.json
```

Module code lives only in the skills folders now. `_bmad/<code>/` holds nothing but that module's declared scripts.

### 2.6 Pinning and channels

- Pin a tag: `npx skills add bmad-code-org/BMAD-METHOD/skills/core-tools#v7.2.0 --skill '*'`, or `-m method#v7.2.0`
  through the installer. `npx skills update` keeps a pinned install on its tag; `bmad status` reports `pinned` and
  prints the upgrade command.
- `#dev` tracks the `dev` branch. `bmad setup` compares against released versions on `main`, so it never pulls newer
  `dev` commits; run `npx skills update` and then `/bmad setup`.
- Update checks read each module's `bmod.toml` from the source's `main` branch, cached 24 hours.

## 3. Breaking changes, renames and removals

### 3.1 Renamed skills (complete, from every `retired.toml`)

| Module | From | To | Notes |
|---|---|---|---|
| core-tools | `bmad-help` | `bmad` | |
| method | `bmad-ticket` | `bmad-agent-po` | Setup also moves `persistent_facts` and `activation_steps_*` from `[workflow]` to `[agent]` |
| method | `bmad-quick-dev` | `bmad-build` | Already renamed during v6 |
| method | `bmad-dev-auto` | `bmad-build-auto` | Already renamed during v6 |
| method | `bmad-checkpoint-preview` | `bmad-walkthrough` | |
| toolsmith | `bmad-eval-runner` | `bmad-eval` | |
| tea | `bmad-testarch-automate`, `-evaluate`, `-framework`, `-nfr`, `-test-design`, `-test-review`, `-trace` | `bmad-tea-<same suffix>` | |
| tea | `bmad-teach-me-testing` | `bmad-tea-teach-me-testing` | |

### 3.2 Removed skills (complete)

| Module | Removed | Replacement |
|---|---|---|
| core-tools | `bmad-distillator`, `bmad-index-docs`, `bmad-init`, `bmad-shard-doc` | `bmad-shard-pro`, `bmad-ingest`, `bmad setup` |
| core-tools | `bmad-market-research`, `bmad-domain-research`, `bmad-technical-research` | `bmad-deep-recon` |
| core-tools | `bmad-review-adversarial-general`, `bmad-review-edge-case-hunter`, `bmad-review-verification-gap`, `bmad-editorial-review`, `bmad-editorial-review-prose`, `bmad-editorial-review-structure` | Lenses inside `bmad-review` |
| method (planning) | `bmad-spec`, `bmad-sprint-planning`, `bmad-create-epics-and-stories`, `bmad-correct-course`, `bmad-sprint-status`, `bmad-preview-ticketing`, `bmad-check-implementation-readiness`, `bmad-create-story`, `bmad-dev-story`, `bmad-quick-spec`, `bmad-quick-flow`, `bmad-quick-dev-new-preview` | Sofia (`bmad-agent-po`), `bmad-build` |
| method (documents) | `bmad-prd`, `bmad-create-prd`, `bmad-edit-prd`, `bmad-validate-prd`, `bmad-product-brief`, `bmad-create-product-brief`, `bmad-product-brief-preview`, `bmad-prfaq`, `bmad-ux`, `bmad-create-ux-design`, `bmad-architecture`, `bmad-create-architecture` | Mary, John, Sally, Winston on `bmad-facilitate` |
| method (agents) | `bmad-agent-sm`, `bmad-agent-qa`, `bmad-agent-quick-flow-solo-dev`, `bmad-agent-tech-writer` | Sofia, Amelia |
| method (other) | `bmad-investigate`, `bmad-document-project`, `bmad-generate-project-context` | `bmad-deep-recon`, `bmad-project-context` |
| method (legacy names) | All `bmad-agent-bmm-*` (9) and `bmad-bmm-*` (23), and every v6 forwarding shim | None |
| toolsmith | `bmad-agent-builder`, `bmad-workflow-builder`, `bmad-module-builder`, `bmad-bmb-setup` | `bmad-toolsmith` |
| creative | `bmod-cis`, six `bmad-cis-agent-*`, `bmad-cis-design-thinking`, `bmad-cis-innovation-strategy`, `bmad-cis-problem-solving`, `bmad-cis-storytelling` | Clio; the CIS cast lives on as party-mode rooms |
| founder | `bmod-founder` (superseded record folder) | The single-skill record |
| tea | `bmad-testarch-atdd`, `bmad-testarch-ci` | `bmad-tea-automate` red mode; `bmad-tea-framework` CI setup |

`bmad setup` offers to delete a retired skill that is still installed in any project or global skills folder. It
asks first. The deletion offers read cover retired names (`--remove-retired`) and duplicate copies
(`--remove-copies`); nothing read shows setup deleting a skill that no installed module's `retired.toml` names.

### 3.3 Effect on `_bmad/custom/`

| Situation | What setup does |
|---|---|
| Override for a renamed skill, no file at the new name | Moves it (`custom_renames`) |
| Override for a renamed skill, both names exist | Leaves both, reports `custom_not_renamed`; you merge |
| Override for a removed or uninstalled skill | Reports `custom_unused`; "Clean up v6" offers removal after a backup |
| `_bmad/custom/bmad-agent-po.toml` keys of retired spec and ticket skills | `--clean` drops `initiative_template`, `epic_template`, `story_template`, `spec_template`, `spec_output_path`, `run_folder_pattern`, `on_complete`. Replacements: `initiative_ticket_template`, `epic_ticket_template`, `story_ticket_template` (or `ticket_template` for all), and `<capability>_after` (`spec_after`, `tickets_after`) |
| Any key the skill's `customize.toml` does not declare | The renderer halts. This is new: v6 ignored unknown keys |
| `review_layers`, `oneshot_review_layers` | Rendering halts. Use `workflow.review` (`none`, `quick`, `thorough`, `auto`) with `quick_lenses` and `thorough_lenses` |
| Overrides that replace an agent menu item by two-letter code | No longer match; the codes are gone |
| `bmad-walkthrough` `prepend`, `append` | Replaced by `on_activation`, `on_block_activation`, `on_block_complete`, `on_complete`, `persistent_facts`, `[[workflow.moves]]` |
| `bmad-advanced-elicitation` `preferences` | Renamed `persistent_facts`; the old key is not read |
| Ticketing `publication.on_pull`, `spec_checkpoint` | Now `on_start`, `plan_checkpoint` |
| Templates using `{{.key}}` | Jinja2 now: `{{ config.key }}`, `{% if %}` |

### 3.4 Other breaking changes

- `_bmad/scripts/memlog.py` is removed. Most skills keep no `.memlog.md`. Sofia keeps a per-ticket `.memlog.md`;
  `bmad-brainstorming` writes `ideas.md`, `bmad-deep-recon` `claims.md`, `bmad-party-mode` `memory.md`. A custom
  skill that calls `_bmad/scripts/memlog.py` needs its own copy.
- Strict YAML frontmatter: an unquoted value such as `title: Fix: login` halts with file and line.
- Plans: `baseline_revision` replaces `baseline_commit`; `{plan_file}` replaces `{spec_file}`; a ticket's plan is
  `<type>-<slug>-plan.md`.
- The Acceptance Auditor review layer is removed. Estimation is removed.
- `bmad-retrospective` takes an epic, writes `epic-<slug>-retrospective.md`, and has no sprint mode.
- `bmad-qa-generate-e2e-tests` no longer writes `test-summary-<slug>`; the report goes to chat.
- `bmad-party-mode` drops `auto` mode and defaults to `session`.
- Translated docs (`/fr/`, `/cs/`, `/ko-kr/`, `/vi-vn/`, `/zh-cn/`) and `web-bundles/` are removed.

## 4. Configuration

### 4.1 Precedence

Single repository, v7.1.0 and later (highest first):

```text
1. _bmad/custom/config.user.toml             personal, gitignored
2. _bmad/custom/config.toml                  team overrides, committed
3. _bmad/config.toml                         setup-owned team defaults, committed
4. <module>/bmod.toml [bmod.config_defaults] shipped defaults
```

v7.0.x had `~/.bmad/config.toml` as the lowest layer and no `[bmod.config_defaults]`.

With an outer workspace (a parent folder's `_bmad/`, or `git config bmad.workspace <path>`), seven layers:

```text
1. <repo>/_bmad/custom/config.user.toml
2. <workspace>/_bmad/custom/config.user.toml
3. <repo>/_bmad/custom/config.toml
4. <repo>/_bmad/config.toml
5. <workspace>/_bmad/custom/config.toml
6. <workspace>/_bmad/config.toml
7. [bmod.config_defaults]
```

Per-skill overrides, five layers: `_bmad/custom/<skill>.user.toml`, `rules.user.toml`, `<skill>.toml`, `rules.toml`,
then the skill's own `customize.toml`.

Merge rules: scalars replace; tables merge key by key; arrays of tables keyed by `code` or `id` replace in place and
append new keys; any other list appends (defaults, then team, then personal). An override cannot delete a base list
item. An agent's name and title cannot be overridden. Exception: `core.models` tier lists replace, not append.

### 4.2 What v6 config becomes

| v6 | v7 |
|---|---|
| `_bmad/core/config.yaml`, `_bmad/bmm/config.yaml` | Not read. Listed as legacy leftovers and removed by "Clean up v6" |
| Hand-written `_bmad/config.user.toml` | Not read. Personal values go in `_bmad/custom/config.user.toml` |
| `core.user_name`, `core.communication_language`, `core.document_output_language` | No key. Removed from the central config files |
| `modules.bmm.user_skill_level`, `modules.bmm.project_knowledge` | No key. Removed |
| `modules.bmm.planning_artifacts`, `modules.bmm.implementation_artifacts` | No key. Removed by cleanup. The migration reads them first, and falls back to the backup copy if setup already removed them. Documents now go to `{output_folder}/{active_initiative}/<type>-<slug>/<type>-<slug>.md` |
| `output_folder` | `core.output_folder`, default `{project-root}/_bmad-output` |
| `[agents.*]` tables | Gone; identity comes from `roster.toml` and `_bmad/custom/` |
| Saved answers of a third-party v6 module in `_bmad/config.yaml` | Not carried over; `bmad setup <code>` asks again after the module is migrated |
| No concept | `core.active_initiative` under `[core]` in `_bmad/custom/config.user.toml` |

Only the seven v6 keys above are removed, "so a key added later is never touched". `config.template.toml` is two
keys: `project_name = "{directory_name}"` and `output_folder = "{project-root}/_bmad-output"`.

### 4.3 Current keys

| Key | Scope | Controls |
|---|---|---|
| `core.output_folder`, `core.project_name` | Team | Store root; project name |
| `core.active_initiative` | Personal | Active initiative, standalone epic, or child initiative of a program |
| `core.standalone` | Team or personal | `true` ignores any outer workspace |
| `core.models`, `core.models.<harness>` | Personal | Ordered model lists per tier: `quick`, `standard`, `deep`, optional `router` |
| `core.capabilities`, `core.tooling` | Personal | Harness flags; detected CLIs, MCPs, services |
| `core.knowledge_sources.<id>` | Team or personal | Read-in sources: `kind` = `mcp`, `cli`, `path`, `url` |
| `core.artifact_destinations.<id>` | Team or personal | One-way write-out: `kind` = `mcp`, `cli`, `path`, `host`; `mode` = `ask` (default), `manual`, `auto`, `disabled` |
| `modules.method.repo_topology` | Team | `monorepo` (default) or `polyrepo` |
| `modules.core-tools.design_system` | Team | Path to a design system |
| `modules.founder.record_folder`, `modules.creative.record_folder`, `modules.creative.voice_guide` | Team, team, personal | Record folders; voice guide |

The `core.models`, `capabilities`, `tooling`, `knowledge_sources` and `artifact_destinations` schemas exist but
bundled skills are still adopting them.

### 4.4 Worktrees and multiple repositories (v7.1+)

Read-only scripts find `_bmad/` in three phases: walk up from the working directory; follow a linked worktree's
`.git` to the main checkout; follow `[bmad] workspace` in the common git config. A fresh worktree with no `_bmad/`
uses the main checkout's, and reads its gitignored `*.user.toml` read-only until a worktree-local file exists.
Mutating setup commands refuse to write across a worktree or workspace boundary unless `--project-root` is passed.
Skills are separate from `_bmad/`: a worktree still needs the skill folders its harness loads.

## 5. Agents, facilitation and workflows

### 5.1 The BMad Agent (`bmad`)

| Request | What runs |
|---|---|
| `bmad setup` (also update, repair, doctor) | `uv run --no-cache "{skill-root}/scripts/setup.py" --project-root … --skill … [--root <skills folder>]…`. One flow: Check (`--status`, writes nothing), then Fix in order: Update (`npx skills update -p -y` or `-g -y`), Config and `_bmad` (`--list-config-questions`, then a run with `--module-answers <file>`), Remove and install (`--remove-retired`, `--remove-copies`), Clean up v6 (`migrate_v6.py`, then `--clean`), Migrations, Answers |
| `bmad status` | `setup.py --status`. Reports each module's version, scope and update state, plus missing, stale, duplicated, retired, `plugin-managed`, `pinned`, `unknown-version`, `scope_warning`, `workspace_link`, `custom_gitignore` |
| `bmad setup <code>` | Same, limited to one module (`--module`) |
| `bmad migrate [module]` | `knowledge.py` lists migrations; the agent checks each `detect`, shows a plan, and follows the file after approval |
| Add or remove a module | `modules.py catalog`; `modules.py remove <code> --dry-run`, then `--confirm`. `_bmad/custom/` files are never deleted; plugin-managed copies are refused |
| Active initiative | Show, switch, create or clear `core.active_initiative` |
| Help, "what next" | `knowledge.py --digest` over every installed module's routing and help topics |

On turn 1 it runs `startup_check.py` (cached 24 hours) and offers setup or updates. It asks before deleting anything
or running a migration. `setup.py` prints one JSON value per call and exits 1 with `error: <message>` on failure.

### 5.2 Roster

| Agent | Skill | Role |
|---|---|---|
| BMad Agent | `bmad` | Chief of Staff: install, help, routing |
| Mary | `bmad-agent-analyst` | Analyst: research, briefs, PRFAQ, business case |
| John | `bmad-agent-pm` | Product manager: `prd-program`, `prd`, `prd-epic`, `srs`, launch, pitch |
| Sofia | `bmad-agent-po` | Product owner: the ticket tree, slicing, epic inception, board, replan, tracker sync |
| Sally | `bmad-agent-ux-designer` | UX: 8 templates, `DESIGN.md`, `EXPERIENCE.md`, `BRAND.md` |
| Winston | `bmad-agent-architect` | Architect: 12 templates including `arch-spine`, `arch-epic`, `decision-record`, `security-review` |
| Amelia | `bmad-agent-dev` | Developer: coordinates `bmad-build`, `bmad-build-auto`, `bmad-code-review`, `bmad-walkthrough`, `bmad-qa-generate-e2e-tests`, `bmad-retrospective` |
| Nadia, Clio, Smithy, Murat | Founder, Creative, Toolsmith, TEA modules | Optional |

Agents no longer print menus. Some optional menu codes remain (Sofia `SPEC`, `BOARD`; Amelia `TESTS`).

### 5.3 Two tracks

```text
Fast lane:   one clear change -> bmad-build -> built
Full depth:  Clarify (Mary) -> Plan and design (John, Sally, Winston) -> Slice (Sofia)
             -> Build and verify (Amelia, bmad-build) -> Learn and adjust (bmad-retrospective)
```

The docs name four activities: Clarify, Plan, Build and verify, Learn and adjust. Work enters at the lowest
altitude that holds it.

Inside `bmad-build`, a second choice is made after planning (`workflow.route` = `oneshot`, `full` or `auto`):

| Route | Chosen when | Behaviour |
|---|---|---|
| `oneshot` | About 100 changed lines or fewer, up to 5 simple files | Compact plan, implement in the same session, review after |
| `full` | Larger | Written plan with code map and acceptance criteria; implementation in a clean subagent |

Review depth: `workflow.review` = `none`, `quick`, `thorough` or `auto`. Builds default to `quick`; `bmad-code-review`
defaults to `thorough`. Per-run overrides: `--set key=value` and `--overrides <file.toml>`.

### 5.4 The ticket tree

Layout under `{output_folder}`:

```text
program-<slug>/                       optional
  program-<slug>.md
  tickets/tickets.toml                [[initiative]] entries
  tickets/initiative-<slug>/
    initiative-<slug>.md              the spec at this level
    prd-<slug>/  arch-spine-<slug>/   companion run folders
    tickets/tickets.toml              [[epic]] entries, in build order
    tickets/epic-<slug>/
      epic-<slug>.md
      epic-<slug>-retrospective.md
      .memlog.md
      tickets/tickets.toml            [[entry]] items
      tickets/story-<slug>.md         Refined Story (leaf file)
      tickets/story-<slug>-plan.md    build plan; owns status
backlog/                              loose story-, bug-, spike- files and their plans
```

| v6 | v7 |
|---|---|
| `epics.md` | `tickets/tickets.toml` `[[epic]]` tables plus one `epic-<slug>.md` per epic |
| `### Story N.M` | `[[entry]]` with `id`, `type`, `title`, `description`, `verify`, `covers`, `after`, `hitl`, `risk`; referenced as `<epic id>.<entry id>` |
| Story spec file with `status:` | `story-<slug>.md` (requirements) and `story-<slug>-plan.md` (status, baseline, review history) |
| `sprint-status.yaml` | No file. Status is each plan's frontmatter, read with `tickets.py status` and `next` |
| `stories.yaml` beside `SPEC.md` | `[[entry]]` tables |
| `SPEC.md` and `.memlog.md` | The container file itself is the spec; a per-ticket `.memlog.md` remains |

Plan statuses: `draft`, `ready-for-dev`, `in-progress`, `blocked`, `in-review`, `built`, `done`, `dropped`. Before a
plan exists the board shows `planned` (a bare entry) or `backlog` (a leaf file with no plan). `built` is the last
status any build writes. `done` is written only by Sofia on request or by an
orchestrator through `tickets.py mark`. A story at `built` already satisfies a downstream `after`.

`tickets.py` (at `_bmad/method/scripts/tickets.py`, one JSON object per call):

| Subcommand | Purpose |
|---|---|
| `next [dir] [--synced]` | `ready_to_refine`, `ready_to_start`, `in_progress`, `blocked` |
| `status [dir]` | Every ticket, container metadata, drift, dependency flags (`unpinned_after`, `undeclared_after`, `order_conflict`) |
| `trace [dir]` | Coverage of requirements, invariants, OKRs, `context:` paths, plans (v7.2) |
| `find [dir] <ref>` | One ticket with its entry, epic file, leaf file, prerequisites, plan path |
| `body [dir] <ref>` | Clean body for an external tracker |
| `pull <dir> <id>` | Write an entry's leaf file |
| `mark [dir] <ref> <status> [--assignee] [--blocked <reason>]` | Write status to the plan (repo store only) |
| `mirror [dir]` | Tracker ids and statuses into leaf files (tracker stores only) |
| `note [dir] <ref> <text>` | One-line handoff note on an unstarted ticket |
| `add <dir>`, `move <from> <ref> <to>` | Append or move an entry |

Exit codes: 0 success; 2 the store forbids the operation; 1 any other error. `tickets.py` refuses a layout without
`tickets/` folders. Stores: the git-backed repo store (default), or GitHub Issues, Jira, Linear, Notion, Trello,
Shortcut.

Sofia's templates (v7.2): `initiative`, `epic`, `story`, `bug` (adds Reproduction, Cause Hypothesis, `severity` P0 to
P3), `spike` (adds Approach, defaults to `hitl: true`). Container sections: Description, Outcome, OKRs, Capabilities or
Requirements, Invariants or Constraints, Done when, Boundaries, References, Notes. Frontmatter: `sources:`,
`companions:`, `refined:`.

### 5.5 The unattended build contract (`bmad-build-auto`)

- One iteration per invocation. It never picks the next ticket and never loops.
- Blocking subagents are mandatory; without them the run halts `blocked` with `no subagents`.
- With git: the tree must be clean and the branch must fit the epic. It commits locally and never pushes.
- Inputs: `ticket <ref>`, an existing plan path, an intent file, or free text. A bare ref not labelled as a ticket
  is treated as free text.
- Terminal statuses: `ready-for-dev` (only with `Halt after planning.`), `built`, `done` (a follow-up review of a
  `done` plan), `blocked`. Seventeen named blocking conditions, among them `intent gap`, `unclear intent`,
  `ticket not resolved`, `implementation verification failed`, `finalization left repository dirty`.
- The orchestrator reads plan frontmatter (`status`, `blocked_reason`, `followup_review_recommended`, `deferred`,
  `warnings`), not chat prose; enforces `plan_checkpoint` and `done_checkpoint` itself; and calls
  `tickets.py mark <ref> done` after accepting a `built` ticket.
- Deferred findings are a `deferred:` YAML list in the plan (`summary`, `evidence`, `location`, `severity`), "a
  machine-readable output, not a backlog".
- `intent gap` saves the attempt as `<plan-stem>.patch`, reverts to `baseline_revision`, and blocks.

## 6. Specification, linting and quality tooling (v7.2)

### 6.1 Standards

EARS applies to requirement and invariant documents: `prd-program`, `prd`, `prd-epic`, `srs`, `ux-epic`, `arch-epic`,
`decision-record`, and tickets. Six patterns:

| Pattern | Form |
|---|---|
| Ubiquitous | `The <system> shall <response>.` |
| Event-driven | `WHEN <trigger>, the <system> shall <response>.` |
| State-driven | `WHILE <precondition>, the <system> shall <response>.` |
| Unwanted behaviour | `IF <condition>, THEN the <system> shall <response>.` |
| Optional feature | `WHERE <feature is included>, the <system> shall <response>.` |
| Complex | Combine the keywords before `the <system> shall <response>.` |

Pragmatic ASD-STE100 rules: one word, one meaning; active voice with a named actor; one requirement per sentence; at
most 25 words per specification clause and 20 per procedural step; direct verbs; measurable bounds (no `fast`,
`robust`, `gracefully`, `etc.`); explicit noun references. Narrative templates (`brief`, `prfaq`, `pitch`,
`narrative`, `brand-identity`) keep a natural voice and are skipped by the linter.

### 6.2 Identifiers

| Id | Where | Meaning |
|---|---|---|
| `INIT-NN` | Program PRD (`prd-program`) "Initiative map" | One bounded initiative of a program (`INIT-01`, `INIT-02`); a child's `covers` cites it |
| `CAP-N` | Initiative PRD "Capabilities Matrix", initiative ticket | Durable capability mapped to epics and OKRs |
| `E0X-REQ-xx`, `REQ-NN` | Epic, story | Atomic EARS requirement |
| `INV-N` (also `RULE-N`) | Any container | Pass or fail invariant all child work obeys |
| `OKR-N` | Any container | Measurable key result; requirements cite `(OKR-N)` |
| `R<n>`, `C<n>`, `E0X-FR-xx`, `FR` | Legacy v7.0 and v7.1 | Still read; Given/When/Then stories still supported |

From v7.2 Sofia carries ids verbatim down the tree rather than minting `R<n>` wrappers. Build plans copy them into an
immutable `<intent-contract>` block (`Traces`), and code review, QA and retrospective verdicts cite them.

Caution: `migration-1.toml` at v7.2.0 still converts a v6 `SPEC.md`'s `CAP-N` into `R<n> (CAP-N)` requirement lines.
Its checklist requires that "no `CAP-` id remains outside `archive-v6/`, `archive/`, a Requirements line's parentheses
or `.memlog.md`". So migrated capabilities are renumbered, with the old id kept in parentheses.

### 6.3 Checkers

| Tool | Call | Behaviour |
|---|---|---|
| `spec_lint.py` | `uv run _bmad/method/scripts/spec_lint.py <paths…> [--max-words 25] [--fail-on-findings]` | Advisory. Checks EARS clauses, passive `shall`, vague qualifiers, sentence length. Prints JSON. Exits 0 unless `--fail-on-findings` is set and findings exist, or a read error occurs (1). Skips `.memlog.md`, `*-plan.md`, `*-retrospective.md`, `plan-*`, `review-*` |
| `tickets.py trace` | `uv run _bmad/method/scripts/tickets.py trace [dir]` | Deterministic coverage audit across declared requirements, invariants, OKRs, story `context:` paths and build plans, for an epic, initiative, program or `backlog/`. Does not mutate the tree |
| `bmad-review` | STE100 calibration | Gains an ASD-STE100 style-guide calibration; the release note says default prose reviews are not altered. How it is switched on was not read |

### 6.4 Review, QA and retrospective

- `bmad-code-review`: diffs from the branch merge base; appends dated `## Code Review` blocks to the plan and never
  changes `status`; `workflow.fixes = "handoff"` emits a fix block without editing; `workflow.interactive = false`
  for CI.
- Review lenses inspect only; they do not edit code or run builds.
- `bmad-retrospective`: one epic, evidence-based acceptance verdict, proposes ADRs.
- `bmad-deep-recon`: cites a file line or commit for every claim in `claims.md`; builds re-check cited claims.

### 6.5 Other v7.1 and v7.2 changes

- v7.1: project-local `_bmad/` only; worktree and polyrepo support; `rules.toml`; `bmad-customize` covers all four
  customization surfaces; `[bmod.config_defaults]`; compact setup summary.
- v7.2: organic facilitation (optional sections settle silently); HTML projections described by reading-flow goals,
  not fixed widgets; fold-on-commit; Windows and cross-platform I/O hardening (CRLF and BOM preserved, unique temp
  files); `--remove-retired` protects skills another module record still ships; `migrate_v6.py` reserves unique
  backup folders and writes `.gitignore` before copying; `tickets.py` avoids plan-name collisions.

## 7. Migration mechanics and rollback

### 7.1 Three actors, in order

| Step | Actor | Behaviour |
|---|---|---|
| 1 | `npx bmad-method` (v7 installer) | Finds `_bmad/_config/manifest.yaml` with no v7 skills: warns, points to `npx bmad-method@6 install`, and in interactive mode asks for confirmation. Then installs v7 skills. It copies nothing into `_bmad/` and removes nothing |
| 2 | `/bmad setup` | Updates modules; asks config questions; refreshes `_bmad/scripts` and module scripts; moves renamed `_bmad/custom/` files; offers to delete retired skills; runs "Clean up v6"; offers migrations |
| 3 | `/bmad migrate method` | Follows `migration-1.toml` (v6 to v7), then `migration-2.toml` if a pre-release flat tree exists |

### 7.2 "Clean up v6" (`migrate_v6.py`)

Without a flag it only lists. With `--clean` it first copies `_bmad/` to `.v6-v7-migration-backup-<YYYYMMDD-HHMM>/`
(with a `.gitignore` holding `*`), then removes:

- Legacy leftovers under `_bmad/`: `_config/manifest.yaml`, `_config/files-manifest.csv`,
  `_config/skill-manifest.csv`, `_config/bmad-help.csv`, `config.user.toml`, `core/config.yaml`,
  `core/module-help.csv`, `core/v6-shims`, `bmm/config.yaml`, `bmm/module-help.csv`, `bmm/v6-shims`.
- The seven stale v6 keys (section 4.2) from `_bmad/config.toml`, `_bmad/custom/config.toml`,
  `_bmad/custom/config.user.toml`.
- Retired customization keys, and customizations of skills that are not installed in any tool root.

A path that resolves outside `_bmad/` through a link is not cleaned. If something cannot be removed, `--clean` exits
1 and reports `not_removed`. The `LEGACY_LEFTOVERS` constant holds exactly these 11 paths; a third-party v6 module's
tree under `_bmad/` is not among them. The rest of the script was not read line by line, so treat "nothing else is
removed" as unverified until the list-only run is seen.

### 7.3 `bmad migrate method`: `migration-1.toml` (from "6" to "7")

Detect signals (any one): `epics.md` under `modules.bmm.planning_artifacts`; `sprint-status.yaml` under
`modules.bmm.implementation_artifacts`; story files named `<epic>-<story>-<slug>.md` or `spec-<epic>-<story>-<slug>.md`
with `route:` and `status:` frontmatter; dated document folders; `specs/spec-<slug>/SPEC.md`; a `spec-<slug>/` folder
holding `spec-<slug>.md` and `.memlog.md` (a 6.13 pre-release spec). It applies only while there is no
`active_initiative` and no `initiative-*/` folder.

Sequence (16 steps): find source folders; back up; inventory; ask two questions; write the plan at
`<root>/migration-v6-v7/migration-v6-v7.md` and wait for approval; optional repository changes; create the initiative
and move documents; write the ticket tree and plans; convert spec folders with `stories.yaml`; fold pre-release spec
folders (`migrate_v6.py --fold-specs <root>`); place loose files; list what stays; rewrite paths; update config; run
every checklist item (14); report.

Key rules:

- Nothing changes before the plan is approved, except the backup and the plan file. Nothing is deleted unless chosen.
- Under git every move is `git mv`. It commits before and after each of steps 6 to 14 and never pushes.
- The planning folder is renamed to `initiative-<slug>/`, named after `core.project_name`. One planning folder
  becomes one initiative; it asks when the inventory suggests several.
- `epics.md`: each `## Epic N:` becomes an `[[epic]]`; each `### Story N.M:` an `[[entry]]` with `id = M` and
  `v6_key = "N-M-<slug>"`.
- A started story's file becomes `story-<slug>-plan.md`. An unstarted story's file (`backlog`, `ready-for-dev`,
  `drafted`, `contexted`) is folded into its entry by default and the file goes to `archive-v6/`.
- Status map: `backlog` (entry only), `ready-for-dev`, `in-progress`, `review` or `in-review` to `in-review`,
  `done` to `done`, `drafted` or `contexted` to `ready-for-dev`, `blocked`. Nothing is relabelled `built`.
- `baseline_revision` is kept only when the record holds a trustworthy one; missing ones are listed, never inferred.
- `sprint-status.yaml` and `epics.md` move to `archive-v6/` unchanged, as do `stories.yaml` and the `SPEC.md` of a
  spec folder that has one. A spec folder without `stories.yaml` moves whole as a document (section 8.2 D).
- Left in place: `party-mode/`, `project-context.md`, unowned `brainstorming/`, `specs/` and `forge/`, anything
  another module claims (TEA's `test-artifacts/`), and anything not recognised.
- References outside the store and `_bmad/` are never edited; they are listed for you to update.
- It sets `core.active_initiative` and leaves the rest of `_bmad/` to setup.

The migration is a prose guide executed by an agent with one helper script. It is not a deterministic tool, so its
result on a large or unusual store should be rehearsed and diffed.

### 7.4 Third-party and companion modules

| Module | v7 state | Path |
|---|---|---|
| TEA | 4.x is v7-only, needs `bmad` 7.0.2+ | Install, `bmad setup tea`, `bmad migrate tea`; or `npx --package=bmad-method-test-architecture-enterprise@4 tea-migrate-customizations --project-root . --check`. Run it before accepting a cleanup that lists `bmad-tea-ci` or `bmad-tea-atdd` customizations as unused |
| bmad-loop | 0.13.2. Sprint and stories modes are v6. Ticket-tree mode is "experimental", tested against a `6.13.0-next` commit | `npx skills add bmad-code-org/bmad-loop`, `/bmad setup bmad-loop`, `/bmad-loop-setup`, then `[stories] source = "tickets"` in `.bmad-loop/policy.toml`. Repo store only |
| BMad Builder | Removed | Toolsmith. Smithy's migrate mode converts a `module.yaml` module to `bmod` in place |
| CIS | Removed | Creative |
| Game Dev Studio | Still v6.12 | Stay on v6 if you need it |
| Any external `module.yaml` module | Does not work with `bmad setup` | Upstream guidance: "Keep projects that rely on unmigrated external v6 modules on v6 until those modules ship v7 updates" |

### 7.5 Staying on or returning to v6

- `npx bmad-method@6 install` stays on the v6 line; `npx bmad-method@6.12.4 install` pins it. The `V6.12` branch is
  at `v6.12.4` (2026-10-14) with no later commits. npm has no `v6` dist-tag; `@6` resolves by SemVer range.
- A bare `npx bmad-method` now resolves to 7.2.0. Any script or habit that omits the version gets v7.
- Rollback after a v7 attempt is not documented upstream beyond "back up first". Inferred procedure: restore
  `_bmad/`, the skills folders and the output folder from git or from `.v6-v7-migration-backup-<datetime>/`, remove
  `skills-lock.json`, then run `npx bmad-method@6 install`. No v7 tool performs a downgrade.

## 8. Workspace cross-reference: `rxm7706/local-recipes`

Read-only inspection. "V" means checked directly in this session; "A" means reported by the inventory subagent and
not re-checked.

### 8.1 Installed state

| Item | Value | Check |
|---|---|---|
| BMAD core and bmm | 6.12.2, `installShims: false`, IDE `claude-code` (`_bmad/_config/manifest.yaml`) | V |
| Delivery | conda package `bmad-method 6.12.2` in the pixi envs; `pixi.toml:57` and `:2389` pin `>=6.12.2` with no upper bound | V |
| conda-forge today | `bmad-method` 7.2.0 and 7.1.0 are published (`pixi search`, 2026-12-05) | V |
| Prerequisites | nodejs 24.22.3, uv 0.13.10, Python 3.14.10 in `pyforge-guild`: all meet the v7 minimums | V |
| Other modules | skf 3.0.0 (custom, `module.yaml` format), bmad-builder 2.2.2, CIS 0.3.2, TEA 1.27.2, utility-skills 2.0.0, labs, manticore, bmad-loop 0.12.0 | V (conda-meta) |
| Skills | 77 `bmad-*` folders in `.claude/skills/`, 29 of them installer-owned; 18 symlinks in `.agents/skills/` pointing into `.claude/skills/` | A |
| Planning store | 8 projects under `_bmad-output/projects/`; 640 numbered epics and 2,152 stories in the `epics.md` files; 2,161 story spec files under `planning-artifacts/specs/`; 14 `SPEC.md` | V |
| Multi-project mechanism | marker `_bmad/custom/.active-project` (reads `pyforge-steward`), `BMAD_ACTIVE_PROJECT`, root symlinks `_bmad-output/{planning,implementation}-artifacts`, and a locally modified `_bmad/scripts/resolve_config.py` | V, except the script diff (A) |
| Loop homes | 8 git worktrees in `~/.bmad-loops/`, each with its own `_bmad/` at 6.12.2 | A |
| Upgrade tool | `pyforge steward upgrade bmad-core`; release catalogs exist for 6.11.0, 6.12.0 and 6.12.2 only | A, team memory |
| Session hook | Denies `npx <x>` other than `npx skills add` (`docs/governance/guild-roster.json:447`). It also judges text inside a shell heredoc | V |

### 8.2 What v7 touches, by area

**A. Distribution and the upgrade path**

| Local fact | v7 effect |
|---|---|
| `pixi.toml` floors `bmad-method` at `>=6.12.2`; `pixi.lock` holds 6.12.2 | conda-forge already has 7.2.0. A frozen install stays on 6.12.2, but a re-solve that updates this package would pull the v7 installer, a different program. This risk exists today, before any planned migration |
| `steward upgrade bmad-core` runs `bmad-method install --action update -y --directory <repo> --modules <core first, every module> [--no-shims] [--pin …]` (A) | The v7 installer keeps `--action` but knows only the v7 module codes; a dropped 6.12 flag makes it print one line and exit without installing. Behaviour with `core`, `skf`, `--no-shims`, `--pin` is untested |
| Steward re-applies local skill edits by three-way merge against the packaged v6 source tree | The v7 npm and conda package is a thin wrapper with no skill sources; skills come from git through the Skills CLI. The merge base is gone |
| Team rule: upgrade BMAD only through the steward path | A v7 move needs steward work first: a 7.x release catalog at minimum, more likely a new upgrade path |
| The session hook denies the v7 installer command | In-session, only `npx skills add …` is allowed. The installer route needs an operator terminal or a hook change |
| The installer command appears unpinned in 49 files, 11 of them code (A) | Unpinned, it now resolves to 7.2.0 |
| `bmad-method-version-drift-check` compares the pixi floor with npm `latest` (A) | npm `latest` is 7.2.0; expect this check to report drift. Not run here |

**B. `_bmad/` contents**

| Path | v7 effect |
|---|---|
| `_bmad/_config/manifest.yaml`, `files-manifest.csv`, `skill-manifest.csv`, `bmad-help.csv` | On the cleanup list; removed by `--clean`. Steward `upgrade.py` and `suite.py`, doctor `bmad_method.py`, scribe `catalog.py` and the generated `docs/reference/bmad-estate-llms-full.md` read them (A) |
| `_bmad/_config/skf-manifest.yaml` | Not on the cleanup list |
| `_bmad/core/config.yaml`, `_bmad/bmm/config.yaml`, both `v6-shims/`, both `module-help.csv` | Removed by `--clean`. `_bmad/custom/bmad-cis-design-thinking.toml` reads `_bmad/core/config.yaml` |
| `_bmad/config.user.toml` | No longer read; removed by `--clean` |
| `_bmad/config.toml` | Rewritten by setup; the seven v6 keys go; `[agents.*]` tables have no v7 meaning |
| `_bmad/config.yaml` (cis and bmb blocks, steward-provisioned) | Not on the cleanup list; nothing in v7 reads it |
| `_bmad/scripts/resolve_config.py` (multi-project logic added locally) | Setup refreshes `_bmad/scripts`; the local `--project`, `BMAD_ACTIVE_PROJECT` and marker logic is overwritten |
| `_bmad/scripts/memlog.py` | Not on the v7 script allowlist. `pixi.toml:1008` says "every Spec write goes through it"; `scripts/memlog_fidelity_check.py` depends on the memlog format |
| `_bmad/scripts/bmad_tea_playwright.py` (local) | Not on the allowlist. Whether setup deletes unknown files there was not read |
| `_bmad/skf/**` (about 400 files) | A v6 `module.yaml` module. v7 neither reads nor cleans it. Upstream SKF v12.0.0 still ships `module.yaml`, no `bmod.toml` |
| `_bmad/render/` | Same purpose in v7; regenerated |
| `.cursor/rules/bmad-build*.mdc` (generated; call `_bmad/scripts/render_skill.py`) | The renderer is rebuilt (Jinja2, strict validation); regenerate and re-test |

**C. `_bmad/custom/` overrides (17 files)**

| File | v7 effect | Severity |
|---|---|---|
| `bmad-build.toml` | Holds two `[[workflow.review_layers]]` tables (lines 15 and 31). v7 rendering halts on `review_layers`. Convert to `quick_lenses` or `thorough_lenses` before the first v7 render | Blocks `bmad-build` |
| `bmad-build-auto.toml` | `persistent_facts` only. Key name survives; confirm against the v7 `customize.toml` | Check |
| `bmad-spec.toml`, `bmad-prd.toml`, `bmad-architecture.toml`, `bmad-cis-design-thinking.toml` | Target removed skills. Reported as unused and offered for removal. Their rules ("requirements come from CAPs", `FR-n ← CAP-m` arrows, "constraints become ADs", the flag-block mandate) need a new home: `bmad-agent-po.toml`, `bmad-agent-pm.toml`, `bmad-agent-architect.toml`, `rules.toml`, or a `facilitate-templates/` extension | Rules silently stop applying |
| `bmad-agent-dev.toml`, `bmad-agent-pm.toml` | `[agent] principles`. Both agents are rebuilt; an undeclared key halts rendering | Check |
| `bmad-retrospective.toml` | `activation_steps_append` for the marshal EGM drift stage; the skill is rebuilt and has no sprint mode | Check |
| `bmad-review.toml` | A `[[workflow.lenses]]` entry (`tea-test-review`); lens customization still exists | Check |
| `bmad-tea.toml` | TEA 4.x; run `bmad migrate tea` | Migrate |
| `config.toml` | `[modules.bmm]` pins exist to work around a v6 render halt; the module code is `method` in v7 and `communication_language` has no key. Rosters for utility-skills, tea and labs are not a v7 concept | Rewrite |
| `.active-project` | No v7 meaning | See D |
| `skf-export-skill.toml`, `skf-snippet-format.md` | Kept while the skf skills stay installed | None |

**D. The planning chain (largest impact)**

| Local convention | v7 position |
|---|---|
| Eight projects selected by marker or `BMAD_ACTIVE_PROJECT` | v7 has one store with `core.active_initiative`, stored in the gitignored personal file. The closest shape is one program with eight initiatives, or eight top-level initiatives. No environment-variable selector was found in the sources read; `tickets.py` takes the folder as an argument |
| `epics.md` with 640 numbered epics and 2,152 stories; "a numbered Story in `epics.md` and its ledger row come first" | Replaced by `tickets.toml` files and one folder per epic. `epics.md` moves to `archive-v6/` |
| Tracked `sprint-status-ledger.yaml`, generated by `sprint-ledger-sync` from the Tier-3 `sprint-status.yaml` | No status file exists. Status is each plan's frontmatter. The migration knows `sprint-status.yaml`; the tracked ledger twin is a local invention it will list as "not recognised" |
| Story specs `specs/spec-<N>-<M>-<slug>.md` under `planning-artifacts/` (tracked, Tier 2) | The migration looks for story files in the implementation folder. Here they sit in the planning folder, so they travel with the folder rename and may not be matched as build records. Their frontmatter (`baseline_revision`, `<intent-contract>`, `deferred`) already has the v7 plan shape |
| Status ladder `draft → ready-for-dev → in-progress → in-review → done` (AGENTS.md guideline 6) | v7 inserts `built`. A build never writes `done`; the orchestrator does, with `tickets.py mark` |
| `specs/spec-<slug>/SPEC.md` plus `.memlog.md`; "never hand-edit a `SPEC.md`; append to its memlog and re-derive with `bmad-spec`" | `bmad-spec` and the shared `memlog.py` are removed. The container ticket is the spec. A spec folder without `stories.yaml` moves as a document with its main file renamed to match the folder. That renamed shape (`spec-<slug>/spec-<slug>.md` plus `.memlog.md`) is what step 10 folds into tickets; whether the two steps interact this way is untested |
| CAP ids as the spine: `docs/foundry/capability-ledger.yaml`, `spec-x:CAP-n` citations, `FR-n ← CAP-m` arrows | v7.2 keeps `CAP-N` as a first-class id for new work. The v6 migration renumbers folded capabilities to `R<n> (CAP-N)` |
| Detectors and tools: chain-completeness, spec-surface (`surface:`), `sprint-ledger-sync`, `story-status-check`, `bmad-drift-check`, the tea matrix, `fleet_scan.py`, marshal `land` and `dispatch` | All parse the v6 artifacts. Code references outside docs (A): `epics.md` 330, `sprint-status` 490, `bmad-build-auto` 129, `_bmad/custom` 129, `resolve_config` 69, `bmad-spec` 56 |
| `implementation-artifacts/` is a symlink to the primary checkout; Tier 3 is gitignored | Cleanup skips paths that resolve through a link; the migration uses `git mv`. A clone has no Tier-3 files at all |

**E. Skills**

| Group | v7 effect |
|---|---|
| Installer-owned (29) | 10 are retired or renamed: `bmad-help`, `bmad-architecture`, `bmad-correct-course`, `bmad-create-epics-and-stories`, `bmad-prd`, `bmad-prfaq`, `bmad-product-brief`, `bmad-spec`, `bmad-sprint-planning`, `bmad-ux`. The other 19 are rebuilt under the same names |
| Ten installer-owned files with local edits (A): four in `bmad-build-auto` (`step-01`, `step-04`, `spec-template.md`, `compile-epic-context.md`), three in `bmad-sprint-planning`, one each in `bmad-retrospective`, `bmad-spec`, `bmad-brainstorming` | Replaced wholesale. The marshal changes to `bmad-build-auto` have no v7 file to merge into; they must be re-expressed as overrides or dropped |
| Builder (5), CIS (10), TEA (10) | Retired by Toolsmith, Creative and TEA 4.x. Offered for deletion only once the replacing module is installed |
| Local skills: `bmad-agent-{atlas,doctor,herald,marshal,mason,scribe,steward,warden}`, `bmad-sprint-ledger-query` | In no `retired.toml`; no name collision with v7. Their persona meta-tests call `resolve_customization` (A), whose CLI changes |
| `bmad-os-*` (11), labs, manticore, `skf-*` (16) | External v6 modules; no v7 record found for skf, the others were not checked upstream |
| `.agents/skills/` symlinks into `.claude/skills/` | The Skills CLI does the reverse for several agents: real folders in `.agents/skills/`, links from each agent folder. Three of the nine `bmad-*` links name retired skills |
| New tracked file | `skills-lock.json` |

**F. Marshal and bmad-loop**

| Local fact | v7 effect |
|---|---|
| Marshal supports bmad-loop `>=0.11.0,<0.13` (`harness_bmadloop.py:1142`); 0.12.0 is installed | Ticket-tree mode exists only in 0.13.2 and is labelled experimental, tested against a `6.13.0-next` commit. Marshal's range excludes every v7-capable bmad-loop |
| The policy template renders `[stories] source = "sprint-status"` and `[dev] skill = "bmad-dev-auto"` (`harness_bmadloop.py:356`) | v7 needs `source = "tickets"`. `[dev] skill = "bmad-dev-auto"` is a permanent adapter discriminator, not the invoked skill name (`docs/reference/agents-md-on-trigger.md` § Known pitfalls), so it does not change |
| `marshal factory dispatch` and `loop` read story spec frontmatter | The v7 contract is section 5.5: plan frontmatter, `built`, `tickets.py find` and `mark`, a clean tree on a branch that fits the epic |
| Eight loop-home worktrees with their own `_bmad/` | A worktree that has its own `_bmad/` uses it. Each needs its own setup, or its `_bmad/` removed so it resolves to the main checkout |

**G. Instruction surface.** `AGENTS.md`, `CLAUDE.md`, the hubs and the Dreams name `bmad-spec`, `bmad-build-auto`,
`bmad-prd`, `bmad-create-epics-and-stories`, `epics.md` and the ledger. `governance-currency` reds a name that no
longer resolves. `.claude/docs/bmad-method-llms-full.txt` is a 6.11-era snapshot (A).

### 8.3 What already fits

- Node, uv and Python meet the v7 minimums.
- `bmad-build`, `bmad-build-auto`, `bmad-walkthrough`, `bmad-review`, `bmad-deep-recon`, `bmad-forge-idea`,
  `bmad-customize` and `bmad-project-context` already carry their v7 names.
- Story specs already use `baseline_revision`, `<intent-contract>`, `followup_review_recommended` and `deferred`.
- Marshal already plays the orchestrator role the v7 contract expects: it picks the story and lands it.
- The repo's CAP-first chain matches the direction of v7.2 (verbatim `CAP`, `REQ`, `INV`, `OKR` ids).

### 8.4 Assessment

For this repository v7 is a re-platforming of the control plane, not a version bump. The planning chain, the
multi-project mechanism, the steward upgrade path, marshal's dispatch contract and several detectors are built on
artifacts v7 retires. Three external dependencies are not ready: SKF has no v7 record, bmad-loop's ticket mode is
experimental and outside marshal's supported range, and the v7 line is six days old with four releases.

## 9. Gotchas and watch-outs

1. **The conda pin has no ceiling.** `bmad-method >=6.12.2` plus a published 7.2.0 means an unintended jump on the
   next re-solve of that package. Cap it before anything else.
2. **The bare installer command is now v7.** Add `@6` to stay on the v6 line.
3. **`~/.bmad/config.toml` is a v7.0.x-only fact.** Guides written in the first two days mention it; v7.1 removed it.
4. **Unknown override keys halt rendering.** v6 ignored them. `review_layers` is the known local case.
5. **Removed-skill overrides fail quietly.** A `_bmad/custom/bmad-spec.toml` rule simply stops applying.
6. **`built` is not `done`.** Anything that waits for `done` from the build skill waits forever.
7. **The migration is prose executed by an agent.** Two runs can differ. Rehearse and diff.
8. **One planning folder becomes one initiative.** Eight projects need eight passes or a program, decided up front.
9. **Capabilities get renumbered on fold.** `CAP-N` becomes `R<n> (CAP-N)`; external citations keep working only
   through the parenthesised id.
10. **`active_initiative` is personal and gitignored.** CI, fresh clones and worktrees without a local file inherit
    nothing unless the main checkout has it. Pass the folder to `tickets.py` explicitly in automation.
11. **Setup owns `_bmad/scripts/`.** Local edits there are overwritten; local additions are at risk.
12. **Cleanup does not follow links** and does not know third-party module trees.
13. **Strict YAML frontmatter.** `title: Fix: login` halts. Scan all 2,161 story specs for unquoted colons first.
14. **Plugin installs change slash commands** to `/bmad-core-tools:bmad …` and are never updated by `bmad setup`.
    Do not mix plugin, project and global installs; setup reports `scope_warning` and duplicates.
15. **`bmad setup` update checks read `main`,** not your pinned tag; a pinned install reports `pinned`.
16. **The interactive installer refuses to run inside a coding agent.** Use `-y`, or a terminal.
17. **Skills CLI telemetry** sends repo and skill names to skills.sh for public sources unless `DO_NOT_TRACK=1`.
18. **TEA 4.x needs core 7.0.2 or newer** and renames every workflow; `bmad migrate tea` must run before cleanup
    drops its old customizations.
19. **bmad-loop reads the tree only through the project's `tickets.py`** and requires the repo store.
20. **bmadcode.com/method is stale** and describes v6.12.
21. **`.venv` conflicts:** not in any v7 source read. Local note: v7 runs every script with `uv run`; the repo's
    known pitfall (a stray `.venv` when `uv run` starts from a package directory) applies to any script without
    inline dependency metadata. Run from the repo root.

## 10. Pre-upgrade readiness checklist

Hold the line on v6:

- [ ] `pixi.toml:57` and `:2389` read `bmad-method = ">=6.12.2,<7"`; `environment.yaml` regenerated in the same PR.
- [ ] No unpinned installer command in code paths that run (`upgrade.py`, doctor `bmad_method.py`, tests).
- [ ] `bmad-method-version-drift-check` result read and understood.

Governance:

- [ ] Dream seed and Spec for the v7 move exist (steward owns estate upgrades), distilled while `bmad-spec` still works.
- [ ] Operator decisions recorded: target topology (program of eight initiatives, or other); fate of the
      SPEC-plus-memlog rule; fate of `epics.md` and the ledger as tracked artifacts; whether CAP ids survive verbatim.

Dependencies:

- [ ] SKF: a v7 `bmod` release exists, or a local Smithy migration is planned, or SKF is dropped.
- [ ] bmad-loop: a release that marshal supports and that drives a v7 ticket tree; marshal's `<0.13` ceiling lifted.
- [ ] TEA: a move from 1.27.2 to 4.x is planned, with `bmad migrate tea`.
- [ ] Builder to Toolsmith and CIS to Creative: wanted or dropped.

Local readiness:

- [ ] Every `_bmad/custom/*.toml` key checked against the v7 `customize.toml` of its target; `review_layers` converted.
- [ ] Rules in the four orphaned overrides re-homed.
- [ ] The ten locally edited installer-owned files listed, each with a decision: override, upstream, or drop.
- [ ] `resolve_config.py` multi-project logic replaced or retired.
- [ ] Marshal changes specified: `built` handling, `tickets.py` calls, policy template, loop homes.
- [ ] Detector changes specified for each parser of `epics.md`, the ledger and story specs.
- [ ] Frontmatter of every story spec parses as strict YAML.
- [ ] A rehearsal ran on a disposable clone and its diff, `tickets.py status` and `trace` output were reviewed.
- [ ] Backups: a tag on `main`, plus a copy of the gitignored Tier-3 folders (a clone does not carry them).

## 11. Recommended execution plan (not executed)

Every v7 command below is taken from the documentation; none was run. Steps that write to this repository go
through a steward worktree and a PR, per `AGENTS.md`.

### Phase 0. Cap the pin (small, do first)

```bash
pyforge steward workspace start cap-bmad-method-below-7
```

Edit both pin sites to `>=6.12.2,<7`, regenerate `environment.yaml`, run the gate, open the PR with the
`maintenance` label.

```bash
PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight
```

### Phase 1. Rehearse on a disposable clone (operator terminal)

Run these in one operator terminal, in order, after the `cd`. Never run them from an agent session: a session's
working directory does not follow a `cd` out of its own folders, so the two `npx skills add` lines would install
into the real checkout, and the session hook allows that command.

```bash
git clone --depth 1 "file://<path-to-the-primary-checkout>" ~/bmad-v7-rehearsal
```

```bash
cd ~/bmad-v7-rehearsal && git switch -c rehearsal/bmad-v7
```

```bash
DO_NOT_TRACK=1 npx skills add bmad-code-org/BMAD-METHOD/skills/core-tools#v7.2.0 --skill '*'
```

```bash
DO_NOT_TRACK=1 npx skills add bmad-code-org/BMAD-METHOD/skills/method#v7.2.0 --skill '*'
```

Choose Claude Code and project scope at the prompts. Then list, without changing anything:

```bash
uv run --no-cache .claude/skills/bmad/scripts/setup.py --project-root . --skill .claude/skills/bmad --root .claude/skills --status
```

```bash
uv run --no-cache .claude/skills/bmad/scripts/migrate_v6.py --project-root . --skill .claude/skills/bmad --root .claude/skills
```

Open Claude Code in the clone and run, reading each plan before approving:

```text
/bmad status
/bmad setup
/bmad migrate method
```

Point the migration at one small project first (`_bmad-output/projects/pyforge-warden/planning-artifacts`: 37 epics,
101 stories). Then inspect:

```bash
uv run _bmad/method/scripts/tickets.py --project-root . status _bmad-output/initiative-pyforge-warden
```

```bash
uv run _bmad/method/scripts/tickets.py --project-root . trace _bmad-output/initiative-pyforge-warden
```

```bash
uv run _bmad/method/scripts/spec_lint.py _bmad-output/initiative-pyforge-warden
```

```bash
git status --short | wc -l && git diff --stat HEAD
```

The initiative folder name is whatever the migration plan states; substitute it. Record: which overrides halted,
what cleanup listed, where story specs landed, what happened to `SPEC.md` folders and CAP ids, and every path the
report lists as "a reference the user updates". Delete the clone afterwards.

### Phase 2. Decide and specify

Use the rehearsal record to settle the open decisions in section 10, then write the Dream entry, Spec and Stories
for: the steward upgrade path, the override conversions, marshal's contract, the detectors, and the instruction
files.

### Phase 3. The real move (after phase 2 lands; sequence only)

1. Tag `main`; copy Tier-3 folders aside.
2. In a steward worktree: convert `_bmad/custom/` overrides; land marshal and detector changes behind a flag.
3. Install pinned v7 skills (`#v7.2.0` or the then-current tag); commit `skills-lock.json`.
4. `/bmad setup`: answer config, accept retired-skill removal, review the cleanup list, then accept `--clean`.
5. `bmad setup tea` and `bmad migrate tea`; handle SKF, Builder and CIS per the decisions.
6. `/bmad migrate method`, one project at a time, verifying `tickets.py status` and `trace` after each.
7. Update every reference the migration report lists; regenerate generated docs; run `bmad-project-context`.
8. Refresh the eight loop homes.
9. Full local gate, then PR.

Rollback at any point before merge: abandon the worktree branch. The pixi envs are untouched because v7 skills do
not come through pixi. Side effects outside the repo: `~/.bmad/last-agents.json` (installer route only) and the npx
cache.

## 12. Operating card for agents

Read this section first if you are an agent that met a BMAD v7 name in this repository.

### 12.1 State of this repository (2026-12-05)

- **BMAD v7 is installed here since the move; section 15, the addendum of 2026-12-16, says what, by which route and at which refs. Section 16, the addendum of 2026-12-22, points at `docs/reference/bmad-v7-agent-card.md`. The bullets below are the state of 2026-12-05.**
- BMAD here is **6.12.2**. v7 is **not installed**. Use the v6 skill names the repo's instructions name:
  `bmad-spec`, `bmad-create-epics-and-stories`, `bmad-sprint-planning`, `bmad-build`, `bmad-build-auto`.
- Do not run a v7 install, `bmad setup`, or `bmad migrate` in this repository or its loop homes. No `bmad` skill
  exists here; `bmad-help` is the v6 front door.
- An upgrade goes only through the steward path, after a Dream entry, a Spec and a Story. v7 is a re-platforming of
  the planning chain (section 8.4), not a version bump.
- This document is a snapshot verified against `v7.2.0`. v7 changes weekly. Before acting on a detail, check the
  current release: `gh release list --repo bmad-code-org/BMAD-METHOD --limit 5`.
- Section 14 is an addendum of 2026-12-06. The operator ordered the move to v7 that day; the rules above hold until
  a steward Story lands it. The addendum corrects what this file says about bmad-loop: no released bmad-loop drives
  a v7 ticket tree. Since that day the estate runs BMAD core 6.12.4, the last 6.x release, and Skill Forge 12.0.0
  (section 14.1).

### 12.2 How BMAD v7 is used, once it is installed

| You want to | Do this |
|---|---|
| Know what to do next, or anything about the install | Ask `bmad` (`/bmad …`). It answers from the installed modules |
| Install, update, repair, check | `/bmad setup`, `/bmad status`. Never write `_bmad/` by hand |
| Make one clear change | `bmad-build` with the request, an issue link or a ticket |
| Plan work with several parts | Sofia (`bmad-agent-po`): she writes the initiative and epic tickets and slices stories |
| Write a PRD, UX or architecture document | John (`bmad-agent-pm`), Sally (`bmad-agent-ux-designer`), Winston (`bmad-agent-architect`). Each runs `bmad-facilitate` |
| Research, brief, business case | Mary (`bmad-agent-analyst`), `bmad-deep-recon`, `bmad-brainstorming`, `bmad-forge-idea` |
| Find the next ready story | `uv run _bmad/method/scripts/tickets.py next [dir]`, or ask Sofia "what's next?" |
| Build one story unattended | `bmad-build-auto ticket <epic id>.<entry id>`; add `Halt after planning.` to stop at `ready-for-dev` |
| Read a build's result | The plan file's frontmatter: `status`, `blocked_reason`, `followup_review_recommended`, `deferred` |
| Accept a built story | `tickets.py mark <ref> done`, or tell Sofia. The build skill never writes `done` |
| Review code | `bmad-code-review` (default depth `thorough`); it appends to the plan and never changes status |
| Close an epic | `bmad-retrospective` on the epic, then Sofia closes it |
| Check requirement coverage | `tickets.py trace [dir]`; `spec_lint.py <paths>` for EARS and wording |
| Change how a skill behaves | `bmad-customize`. It writes sparse files under `_bmad/custom/` and validates them |
| Add or remove a module | Ask `bmad`; it previews with `modules.py remove <code> --dry-run` first |

### 12.3 Rules that hold in v7

- Never edit an installed skill folder (updates overwrite it) or `_bmad/config.toml` (setup owns it). Team changes go in
  `_bmad/custom/config.toml`, `_bmad/custom/<skill>.toml` or `_bmad/custom/rules.toml`.
- Keep overrides sparse. A key the skill does not declare halts rendering.
- Personal files (`*.user.toml`) are gitignored; `core.active_initiative` lives there. Automation passes the folder
  to `tickets.py` explicitly.
- Quote frontmatter values that contain a colon.
- Write requirements in an EARS pattern and carry ids (`CAP-N`, `E0X-REQ-xx`, `INV-N`, `OKR-N`) verbatim.
- A fresh chat per build. A clean git tree on a branch that fits the epic.
- Statuses in order: `draft`, `ready-for-dev`, `in-progress`, `in-review`, `built`, `done`; plus `blocked`, `dropped`.

### 12.4 Name lookup, v6 to v7

| v6 name you know | v7 |
|---|---|
| `bmad-help` | `bmad` |
| `bmad-spec`, `bmad-create-epics-and-stories`, `bmad-sprint-planning`, `bmad-correct-course` | `bmad-agent-po` (Sofia) |
| `bmad-prd`, `bmad-product-brief`, `bmad-prfaq` | `bmad-agent-pm`, `bmad-agent-analyst` |
| `bmad-architecture`, `bmad-ux` | `bmad-agent-architect`, `bmad-agent-ux-designer` |
| `epics.md`, `sprint-status.yaml` | `tickets/tickets.toml`, plan frontmatter, `tickets.py status` |
| `SPEC.md` plus `.memlog.md` | The container ticket (`initiative-<slug>.md`, `epic-<slug>.md`) plus a per-ticket `.memlog.md` |
| Story spec file | `story-<slug>.md` (requirements) and `story-<slug>-plan.md` (status) |
| `bmad-agent-builder`, `bmad-workflow-builder`, `bmad-module-builder` | `bmad-toolsmith` |
| `bmad-eval-runner` | `bmad-eval` |
| `bmad-cis-*` | `bmad-creative-agent-director` |
| `bmad-testarch-*`, `bmad-teach-me-testing` | `bmad-tea-*` (`-atdd` and `-ci` are removed, not renamed) |
| `_bmad/core/config.yaml`, `_bmad/bmm/config.yaml` | `_bmad/config.toml` and `_bmad/custom/config*.toml` |

## 13. Where this snapshot is wired

The operator asked on 2026-12-05 that Claude, the other agents, `AGENTS.md` and future sessions know this material
(scribe Story 24.4).

| Route | Reaches | Where |
|---|---|---|
| The on-trigger index | Every harness that loads `AGENTS.md`, whose Read-on-trigger table points once at that index | `docs/reference/agents-md-on-trigger.md` § Known pitfalls, *BMAD v7 is not installed here* |
| Team memory | Every session: the index each one imports names "a BMAD upgrade or a BMAD v7 name" as the `skills-tooling` hub's trigger | `.agents/memory/MEMORY.md`, `.agents/memory/hubs/skills-tooling.md` |
| The BMAD documentation note | A reader looking for BMAD background | `docs/reference/agent-instruction-notes.md` § *BMAD Method Documentation* |

The root `AGENTS.md` gains no row. Its Read-on-trigger table is held at nine rows and one pointer row (operator
rulings D48 and D52, scribe Story 43.1), so a new trigger is an index row on the on-trigger page.

This file is a snapshot. When upstream ships a release that changes a fact here, add a dated addendum below this
line or write a new snapshot; do not rewrite the body. Check with
`gh release list --repo bmad-code-org/BMAD-METHOD --limit 5`.

## 14. Addendum of 2026-12-06: a rehearsal, corrections and the order to move

Added by scribe Story 24.5. The body above stands as it was verified on 2026-12-05. This section corrects and
extends it. Two pointer lines, in the header and in section 12.1, are the only other lines added.

Three things happened on 2026-12-06. The operator ordered the estate to v7 (14.1). A session rehearsed a v7.2.0
install, setup and v6 cleanup on a disposable clone (14.3). And upstream was read again (14.4 to 14.6): `v7.2.0`
was still the newest BMAD-METHOD release, and npm's `latest` and `next` tags both read 7.2.0.

Marks, as in section 8: "V" means the session ran or read it on 2026-12-06. "A" means a subagent reported it and
the session did not re-check it. "R" means it is the session's reading or inference, which no command proved and
the operator has not confirmed.

### 14.1 The operator's rulings of 2026-12-06

The operator's words are recorded in full, in order, on `docs/dreams/pyforge-steward.md`, the entry of 2026-12-06,
which is a seed. In short:

- **Ruled.** The estate moves to v7: "upgrade the repository to use bmad conda-forge 7.2.0". Every module moves
  with it: "we want all bmad 6 and older skills / modules removed and replaced by the latest modules - taking the
  entire ecosystem to v7 +". Skill Forge goes from 3 to 12 in the same move.
- **Asked for.** An analysis of the install route against five needs: customization for internal skills, monorepo
  and multi-repository layouts, an air-gapped skills marketplace, an internal Jira, and an enterprise GitHub. The
  operator also asked that hosting on Nebari, the unifying strategy's Frames, `frame-spec` and `skillsctl` be kept
  in mind. Sections 14.6 and 14.7 hold the facts; 14.9 holds what the session proposed.
- **Ruled: the cap comes first.** The order to upgrade came as the reply to "Start the bmad-method pin cap now?",
  and began "yes". The session first read it as the move replacing the cap (section 11, phase 0, and the first line
  of section 10). Asked which was meant, the operator answered: "Cap first: <7 now, lifted by upgrade PR". So both
  body lines hold. The cap landed with this addendum, as steward Story 100.8: both declarations in `pixi.toml` carry
  a ceiling below 7, and the pin policy's row for the package is a `cap` hold. The change that moves the estate to
  v7 lifts the cap.
- **Ruled: the last 6.x release first.** "we should upgrade now to use latest v6 ... so that path to 7 is easier".
  The session found that 6.12.3 and 6.12.4 are two installer fixes (the channel picker for a module the registry
  pins), that the two packages' `src/` trees are byte-identical, and that v7's migration names no v6 patch level,
  and proposed skipping the step; the operator ruled to include it. Steward Story 100.9: the core reads 6.12.4, the
  floor is `>=6.12.4,<7`, and the upgrade duty has a release catalog for that target.
- **Ruled: Skill Forge 12 now.** The operator's apply of 6.12.4 wrote Skill Forge 12.0.0 into every
  `.claude/skills/skf-*` folder while the module and its pin still read 3.0.0. The 6.12 core installer clones a
  custom module's repository and takes the ref from the module's cache record alone
  (`tools/installer/modules/custom-module-manager.js:388` and `:794-797` in the 6.12.4 package); `--pin CODE=TAG`
  reaches only the code that plans registry modules. The cache record reads `version: null`, so the clone was
  upstream's default branch, at sha `ddc9e148415adfb5efda78c8e53617f6b7e4040e`: the tag `v12.0.0` plus two commits to
  workflow files. The installed manifest's `version: main`, `channel: next` is the trace of that, not its cause. So
  the pin on the installer's command line never held: **any core apply moves these skills to upstream's default
  branch.** Told this, the operator ruled "Finish Skill Forge 12". Steward Story 100.10: the pin reads
  `>=12.0.0,<13` and its policy row is a `cap` hold (the operator ruled the release, and later that day the
  ceiling: "Keep <13 (Recommended)"); a second apply left the module and fifteen of the sixteen skill folders at 12.0.0;
  and the sixteenth, `skf-campaign`, which no installer writes, was replaced by hand from the packaged 12.0.0
  folder, as were the `shared` and `knowledge` folders beside the skills, which still held Skill Forge 2.x files that
  fifteen 12.0.0 skill scripts load helpers from. Steward Story 100.12 then made the result independent of what the
  installer fetches: after both installers the apply lays each `skf-*` folder, and `shared` and `knowledge`, from the
  package the lock pins, and its verification reads them (rows `DW-steward-100-10` and `DW-steward-100-10-2`,
  resolved). That step has run in unit tests only; the next apply is its first run beside the real installer. The
  lock gained one package besides the two BMAD moves: `uv` in `pyforge-ci`, which the 6.12.4 conda build
  of `bmad-method` requires at run time.

Until a steward Story lands the move, section 12.1 holds: v7 is not installed here, and no v7 install, setup or
migration runs in this tree.

### 14.2 Corrections to the body

| Body | It says | Found on 2026-12-06 | Mark |
|---|---|---|---|
| Section 2.3 (the bmad-loop row), Section 7.4 (the bmad-loop row), Section 8.2 F (first row), Section 8.4, Section 9 (gotcha 19) | Ticket-tree mode exists in bmad-loop 0.13.2, labelled experimental | The mode is unreleased. bmad-loop's `CHANGELOG.md` lists "Add the experimental `tickets` work source for BMAD v7 initiative ticket trees" under `[Unreleased]`, tested against a `6.13.0-next` commit. The release tag `v0.13.2` has a v6 `module.yaml`, no `bmod` record, and no path with "ticket" in its name; `main` has 16. `main` still declares version 0.13.2 in `pyproject.toml` and in its module record, so the version number does not tell the two apart. Its README calls v7 support "the v7 preview" | V |
| Section 2.3, section 7.4 | bmad-loop's skills install from `bmad-code-org/bmad-loop/skills` | At `#v0.13.2` that source answers "No skills found". The repository root at the tag installs the three skills with no module record. The record exists only on `main` and in `bmad-code-org/bmad-plugins` | V |
| Section 7.4, BMad Builder | Removed | And archived: the upstream repository is read-only | V |
| Section 7.4, CIS | Removed; Creative replaces it | Holds. The CIS repository's `main` also carries an unreleased v7 record (`bmod-cis`, version `0.4.0-next`); the v7 installer's module map still names Creative as its replacement | V |
| Section 8.2 B, the `bmad_tea_playwright.py` row | "Whether setup deletes unknown files there was not read" | Setup deletes it, and `memlog.py` with it (14.3) | V |
| Section 8.1 and Section 8.2 E | "no v7 record found for skf, the others were not checked upstream" | Checked: 14.4 | V |
| Section 2.2, the plugin marketplace | Seven modular plugins | Their versions that day: the five BMAD-METHOD plugins 7.2.0, the TEA plugin 4.10.2 (the TEA tag is 4.10.3), and a bmad-loop plugin built from `main`. The marketplace is not ahead of the tags, except that it alone carries bmad-loop's v7 record | V |
| Section 10 (first line) and Section 11, phase 0 | Cap the pin first | Done on 2026-12-06, on the operator's ruling "Cap first: <7 now, lifted by upgrade PR" (14.1; steward Story 100.8) | V |
| Section 8.1, Section 8.2 A (first row) and Section 9 (gotcha 1) | The pin has a floor and no ceiling, so a re-solve that updates the package would pull the v7 installer | True of any solve outside the refresh path until the cap landed. The body missed that `docs/governance/pin-policy.yaml` had held the package as `never-move` since the operator's ruling of 2026-12-04, which keeps the policy-driven refresh from moving it. The same file held Skill Forge at 3.0.0 until the operator's ruling of 2026-12-06 moved it to 12 (14.1) | V |
| Section 11, phase 1 | "Never run them from an agent session" | The rehearsal ran from an agent session. 14.3 gives the guard that closed the hazard | V |

### 14.3 The rehearsal

**Where.** A shallow clone of `main` at `f932bb775b`, in a folder beside the checkout, with its `origin` remote
removed. Every command began with `cd <clone>` and a test that `git rev-parse --show-toplevel` printed the clone's
path, so a failed `cd` stopped the command before anything installed. The primary checkout's
`git status --porcelain` was empty after each step. The session hook refused `git commit` in the clone, because it
reads a checkout that is not a linked worktree as the primary; before and after states were compared with a copy
of `_bmad/` and `diff -rq`.

**Install.** The Skills CLI needs no terminal: `-a claude-code -y` answers both prompts.

```bash
DO_NOT_TRACK=1 npx skills add 'bmad-code-org/BMAD-METHOD/skills/core-tools#v7.2.0' --skill '*' -a claude-code -y
```

The same form installed `method`, `toolsmith`, `creative` and `founder` at `#v7.2.0`, and
`bmad-code-org/bmad-method-test-architecture-enterprise/skills#v4.10.3`. Each skill was copied into
`.claude/skills/`, over the v6 folder of the same name where one existed, and `skills-lock.json` was written.

**Status.** The body's command ran as written and exited 0:

```bash
uv run --no-cache .claude/skills/bmad/scripts/setup.py --project-root . --skill .claude/skills/bmad --root .claude/skills --status
```

| It reported | Value |
|---|---|
| Modules | core-tools, method, toolsmith, creative and founder at 7.2.0; tea at 4.10.3 |
| Retired skills still installed | 34: 9 renamed, 25 removed |
| Renamed | `bmad-help` to `bmad`; `bmad-eval-runner` to `bmad-eval`; `bmad-teach-me-testing` and six `bmad-testarch-*` skills to their `bmad-tea-*` names |
| Removed | `bmad-spec`, `bmad-prd`, `bmad-architecture`, `bmad-ux`, `bmad-prfaq`, `bmad-product-brief`, `bmad-create-epics-and-stories`, `bmad-sprint-planning`, `bmad-correct-course`; `bmad-testarch-atdd` and `bmad-testarch-ci`; the ten `bmad-cis-*` skills; `bmad-agent-builder`, `bmad-workflow-builder`, `bmad-module-builder`, `bmad-bmb-setup` |
| Overrides of removed skills | Four: `bmad-spec.toml`, `bmad-prd.toml`, `bmad-architecture.toml`, `bmad-cis-design-thinking.toml` |
| Questions with no answer | Five (14.9) |

**Setup.** Without answers setup exits 1 ("pending question modules.core-tools.design_system has no answer; pass
--module-answers"). With an answers file holding the defaults it exited 0 and reported `status: repaired`. Under
`_bmad/` it:

- rewrote `config.toml` and created `custom/config.user.toml`, `method/scripts/` (`tickets.py`, `spec_lint.py`,
  `frontmatter.py`) and `render/`;
- **deleted `scripts/memlog.py` and `scripts/bmad_tea_playwright.py`**;
- overwrote `scripts/resolve_config.py` (the local multi-project logic), `resolve_customization.py`,
  `render_skill.py` and `config_utils.py`, and added seven scripts.

**Cleanup.** `migrate_v6.py` without a flag listed 10 legacy paths and 9 stale keys. With `--clean` it copied
`_bmad/` to a `.v6-v7-migration-backup-<datetime>/` folder and removed them: the four files under `_config/` and
the `config.yaml`, `module-help.csv` and `v6-shims` of `core/` and `bmm/`, which left neither folder; seven keys
in `_bmad/config.toml` and two in `_bmad/custom/config.toml`. It left `_bmad/_config/skf-manifest.yaml`,
`_bmad/skf/` (408 files), `_bmad/config.yaml` and `_bmad/module-help.csv`. It removed no override: the four above
stay until their skills are removed.

**Renders.** `bmad-build` halts: "sets keys bmad-build does not declare: workflow.review_layers".
`bmad-build-auto`, `bmad-agent-dev` and `bmad-retrospective` render with their overrides here; `bmad-agent-po`
and `bmad-code-review`, which have none, render too. The other customized skills have no render entry, so the
probe says nothing about them.

**The pin and the tree (R).** Doctor's `bmad-method-version-drift-check` compares the pin's floor with the
version in `_bmad/_config/manifest.yaml`, a file cleanup deletes; steward's `estate_realize.py` takes the locked
version as its target. Read from the task's description and the code, a pin at 7.2.0 over a v6 tree would read as
drift. That fits the operator's ruling (14.1): the change that lifts the cap is the change that moves the
installed tree. Neither check was run against the clone.

**Not rehearsed.** Removing the retired skills (`--remove-retired`); `bmad migrate method`, which an agent runs
from prose; the TEA migration; Skill Forge 12's own installer; anything of marshal's.

### 14.4 Each module's v7 state on 2026-12-06

| Module | Here | Upstream that day | For a move | Mark |
|---|---|---|---|---|
| `bmad-method` (conda-forge) | 6.12.4 since 2026-12-06 (6.12.2 before) | 7.2.0 | The package is the installer only (its feedstock builds `bmad-installer`); skills come from git. It depends on the npm package `skills` 1.9.1 and on `uv` | V |
| core and bmm | 6.12.4 since 2026-12-06 (6.12.2 before) | `core-tools` and `method` 7.2.0 | Ready | V |
| BMad Builder | 2.2.2 | Archived | Toolsmith 7.2.0 replaces it | V |
| CIS | 0.3.2 | 0.3.2 released | Creative 7.2.0 replaces it: six agents and four workflows become one agent | V |
| TEA | 1.27.2 | 4.10.3 | Ready; needs core 7.0.2 or newer | V |
| bmad-loop | 0.12.0, and 0.13.2 in one environment | 0.13.2 released | **Not ready**: 14.2. Its unreleased ticket mode also refuses a tracker store and a workspace of several repositories (`docs/tickets-guide.md`, refused layouts). Marshal supports `>=0.11.0,<0.13` | V |
| Skill Forge | 12.0.0 since 2026-12-06 (3.0.0 before) | 12.0.0, on conda-forge | Not a v7 module: it ships `src/module.yaml` and its own installer. v7 setup neither reads nor removes it. The Skills CLI lists its 16 skills at `#v12.0.0`. Untested beside v7 | V |
| eval-quality | 4.3.0 | 10.3.0 | A command-line tool with no module record; not checked against v7 | V |
| utility skills (`bmad-os-*`) | 2.0.0 | No release; `main` last changed 2026-06-28 | Plain skills, no v7 record, nothing newer | V |
| labs skills | 1.0.0.dev0 | No release; `main` last changed 2026-11-27 | Plain third-party skills | V |
| Manticore | 3.1.0.dev0 | 4.0.0 | Still `module.yaml`; its README still installs through the v6 installer's custom-source flag | V |
| module template | 0.1.0 | Unchanged since 2026-04 | A v6 scaffold; Toolsmith replaces it | V |
| BMAD dashboard | 1.2.2.dev0 | Unchanged since 2026-05 | Its README says "BMAD V6 projects"; it watches `sprint-status.yaml` | V |

Only `bmad-method`, `bmad-loop` and `bmad-module-skill-forge` are on conda-forge. The other packages come from
the estate's own channel, built from `recipes/`.

### 14.5 Local skills that read v6 artifacts

Counted in `.claude/skills/` on `main` at `f932bb775b`, before the moves of 14.1 (the Skill Forge row describes the
3.0.0 skills): files that match any term of one pattern, with
`grep -rlE '<pattern>' <folders> | wc -l`. The pattern is the union of `_bmad/(core|bmm|_config)/`, `bmad-help`,
`sprint-status`, `epics\.md`, `module-help\.csv`, `_bmad/[a-z]+/config\.yaml`, `resolve_customization`,
`memlog\.py` and seven removed skill names (`bmad-spec`, `bmad-prd`, `bmad-architecture`,
`bmad-create-epics-and-stories`, `bmad-sprint-planning`, `bmad-correct-course`, `bmad-product-brief`). The last
column names the commonest terms, not all of them.

| Family | Folders | Files with a v6 reference | What they name |
|---|---|---|---|
| Station personas (`bmad-agent-<station>`) | 8 | 8 | `_bmad/bmm/config.yaml`, `resolve_customization` |
| Station skills (`pyforge-<station>`) | 8 | 10 | `epics.md`, `memlog.py`, `bmad-spec`, `sprint-status` |
| Skill Forge (`skf-*`) | 16 | 31 | `_bmad/skf/config.yaml`, `resolve_customization`, `module-help.csv` |
| bmad-loop skills | 3 | 7 | `sprint-status`, `bmad-help`, `bmad-sprint-planning` |
| `conda-forge-expert` | 1 | 4 | `epics.md`, `sprint-status` |
| utility skills (`bmad-os-*`) | 11 | 1 | `_bmad/core/` |
| labs skills | 4 | 1 | `sprint-status` |
| `bmad-sprint-ledger-query` | 1 | 1 | `sprint-status`, `epics.md` |

Story specs: of the 2,162 files under `planning-artifacts/specs/spec-*.md`, two have no frontmatter and the
other 2,160 parse with PyYAML, which answers gotcha 13 for that parser; v7's own `frontmatter.py` was not run over
them. Their statuses: 2,116 `done`, 26 `blocked`, 11 `backlog`, 3 `superseded`, one each `in-progress` and
`in-review`, and two with no `status`. `superseded` is not a v7 status.

### 14.6 Install sources on a private or air-gapped estate

**A module's update source** (`bmod_utils.py`, `setup.py` at v7.2.0). `update_source` is one of four kinds:

| Kind | Read from | Mark |
|---|---|---|
| `github:<owner>/<repo>[/<path>]` | `raw.githubusercontent.com/<owner>/<repo>/main/…/bmod.toml`: the public host and the `main` branch only | V |
| `https://<base>` | `<base>/<folder>/bmod.toml` on any host | V |
| `file:<path>` | A local path, absolute or relative to the project | V |
| `plugin:<name>` | Nothing: the plugin manager owns updates, and setup never overwrites the copy | V |

`bmad status` reads the records in parallel with a 3-second timeout (`PARALLEL_UPDATE_TIMEOUT`); the startup
check uses 2.5 seconds and caches its answer for 24 hours. `startup_check.py` takes `--no-network` ("skip remote
update checks"); no environment variable or config key that does the same was found in `setup.py`, `modules.py` or
`startup_check.py`. So an internal module declares `https://` or `file:`, and a mirror of an upstream module must
rewrite `github:` or accept a failed check.

**The Skills CLI** (its `docs/commands.md`, `docs/creating-skills.md` and `docs/troubleshooting.md`). V.

- Sources: a GitHub `owner/repo`, any git host over HTTPS or SSH with the credentials git already has, a local
  path, a direct download of a `SKILL.md` or an archive, and a site that publishes
  `/.well-known/agent-skills/index.json`. A `#ref` selects a branch, tag or commit; the lock records the commit.
- It also reads a Claude Code plugin marketplace: skills named in `.claude-plugin/marketplace.json` or
  `plugin.json` are discovered. Checked: `--list` on `bmad-code-org/bmad-plugins` found 45 skills. One repository
  can therefore serve both routes.
- Telemetry and the security audit go to `skills.sh`. For a GitHub source they are sent only when GitHub confirms
  the repository is public. For any other remote host the documentation says install telemetry "may include source
  and skill identifiers". `DO_NOT_TRACK=1` or `DISABLE_TELEMETRY=1` turns both off.

**The installer.** Its module map names GitHub sources; `--modules` also takes any source the Skills CLI takes.
Whether an install reaches the npm registry at run time, with the Skills CLI already in the conda package, was not
tested. V.

**Scripts.** Every v7 helper script runs through `uv run` and declares its dependencies inline. Across the 44
skills the rehearsal installed, 36 scripts declare some: `pyyaml` in 34, `tiktoken` in three of Toolsmith's,
`jinja2` in one. An air-gapped host needs a Python package mirror or a warm `uv` cache. V.

**The plugin marketplace generator.** `release.py` in `bmad-code-org/bmad-plugins` builds every plugin from the
module sources, takes `--source <slug>=<url or path>` to read a mirror, validates offline with `--validate`, and
rewrites each `update_source` to `plugin:<name>`. V.

**Claude Code plugins** (the Claude Code documentation, read by a subagent; not re-checked). A.

- A marketplace source is a GitHub `owner/repo`, a git URL ending in `.git` on any host, a local path, or a URL
  of a `marketplace.json`. A plugin source can pin a `ref` or a commit.
- A repository declares marketplaces and plugins in `.claude/settings.json` (`extraKnownMarketplaces`,
  `enabledPlugins`); managed settings can restrict marketplaces (`strictKnownMarketplaces`).
- Plugin files live under the user's home, not in the repository. Nothing installs on clone. A headless run needs
  the plugin installed first or a seed directory.
- A plugin's skill is called by `/<plugin>:<skill>`.

**Ticket stores and workspaces** (the `method` module's help and Sofia's store files). V. These do not depend on
the install route.

- The store is chosen in `_bmad/custom/ticketing-store-config.toml`. Starters ship for the repository store,
  GitHub Issues (the `gh` CLI), Jira, Linear, Notion and Trello. The Jira starter is written for Jira Cloud through
  Atlassian's `acli`; its verbs are prose a project file replaces key by key, so an internal Jira needs its own.
  Upstream calls the repository store "the default and best tested". bmad-loop's ticket mode needs it.
- `_bmad/` can sit in one repository, in the parent of several, or be named per repository with
  `git config bmad.workspace <path>`. A linked worktree resolves its main checkout's `_bmad/`.
  `core.standalone = true` opts a repository out. Where skills are installed is independent of where `_bmad/` is.

### 14.7 What the estate already has that a v7 install meets

Read in this tree on 2026-12-06. V.

- **A catalog with several faces.** Steward's `catalog` duty (STEWRD-CAP-117 to STEWRD-CAP-123) keeps an
  estate catalog in git, `src/shared/packages/pyforge-steward/catalog/`, and renders a Claude Code and a Codex
  marketplace manifest from it. Its ship backends are a conda channel package (on), a git bundle (available) and
  object storage (off). CAP-119's intent is that an air-gapped machine gets a snapshot without the public hosts.
  `docs/foundry/marketplace/` (CAP-171) is the marketplace tree in this repository, with its own manifests and
  three pilot skills. The catalog names this repository as the host and takes a list of internal mirrors.
- **Frames.** Nine Frames under `docs/foundry/frames/`, pinned to a draft of the Frame specification
  (`upstream-pin.yaml` names `ot-ai/frame-spec`, which now redirects to `nebari-dev/frame-spec`, the
  repository the operator named), and listed by the catalog's `estate-frames` source. A Frame is context, not a skill: v7
  reads such a file through `persistent_facts` or a knowledge source. Each station Frame names its seed, a Dream
  and a memlog; a move that retires `SPEC.md` and the memlog rule must re-point those lines.
- **A slot for skillsctl.** The catalog's `claude-skill-registry` source is declared and off (CAP-121).
  `nebari-dev/skillsctl` v0.2.4 is a registry server and a command-line client: OIDC sign-in, a Helm chart with a
  `NebariApp` resource, installs by name and version with a digest check into a skills folder. It has no lockfile
  or manifest yet, and its last change was on 2026-08-26.

### 14.8 Skill Forge, Toolsmith and two companion files

- **Skill Forge is not replaced by Toolsmith.** Toolsmith builds, reviews and packages skills, agents and modules,
  with an evaluation skill beside it. A search of its three folders at v7.2.0 found nothing that extracts from
  source code, records provenance or pins a source version. The eight `pyforge-<station>` skills here are Skill
  Forge output (version folders, `skill-brief.yaml`), the `[SKF Skills]` block in `AGENTS.md` is its export, and
  station meta-tests named `test_skf_*` check them. Toolsmith replaces BMad Builder. V.
- **Two files beside this one describe the 6.x line:** `.claude/docs/bmad-method-llms-full.txt` (a frozen
  6.11-era file; the `v7.2.0` tree holds no `llms` file to replace it) and
  `.claude/docs/bmad-skill-customization-mechanics.md` (v6 customization, captured 2026-09-10). V. The operator
  asked whether both need upgrading for v7. The session's answer, a proposal: they stay as they are while the 6.x
  line is installed, and the move retires or rewrites both at the cutover. R.

### 14.9 Decisions still open, and what was not verified

The operator decides these. The session's proposals are on steward's Dream entry of 2026-12-06 and are proposals,
not rulings. The cap on the pin is not among them: it is ruled (14.1).

| Decision | Proposed |
|---|---|
| Install route | One catalog with several faces: tracked Skills CLI installs with `skills-lock.json` as the record for a repository and its headless runs; plugin manifests and a registry generated from the same source |
| `core-tools` `design_system` | `presentations/_design-systems/modernist` |
| `creative` `record_folder` | A folder under `docs/foundry/`, not the default `creative/` at the root |
| `creative` `voice_guide` | Empty |
| `founder` `record_folder` | None: do not install `founder` |
| `method` `repo_topology` | `monorepo` |
| Shape of the store | One program with eight initiatives |
| Capability ids | Kept verbatim; the upstream fold that rewrites them (section 6.2) is not run |
| The 2,116 done stories | Archived; only live work is converted |

Not verified on 2026-12-06: every "A" and "R" line above; an internal Jira or an enterprise GitHub against any v7 store;
Skill Forge 12 beside v7; the v7 installer's custom-source behaviour for Manticore; eval-quality against v7; the
agent-run migration on any of the eight projects.

## 15. Addendum of 2026-12-16: v7 is installed, and the two 6.x files retire

Written by scribe Story 44.10 on the BMAD v7 execution branch. The body above is not rewritten; section 12.1 gains one
pointer line to this addendum.

### 15.1 What is installed, by which route and at which refs

The estate runs BMAD v7. `skills-lock.json`, the record of what is installed (operator ruling 2026-12-06 (c)), holds one
entry a skill, each with its source repository, its ref and the commit the ref resolved to; on the day of this
addendum its sources and refs are:

| Source | Ref, as the lock records it | Skills |
|---|---|---|
| `bmad-code-org/BMAD-METHOD` | `v7.2.1` | 31 |
| `bmad-code-org/bmad-method-test-architecture-enterprise` | `v4.10.3` | 10 |
| `bmad-code-org/bmad-utility-skills` | commit `904e694573afcb76d554277f5137e94d578e5136` | 10 |
| `bmad-labs/skills` | commit `81fe19ede7ad5c40191267fe455248eed0a06f97` | 4 |
| `bmad-code-org/bmad-loop` | `v0.13.2` | 3 |

The route, each step a steward Story's: the Skills CLI copy that the locked `bmad-method` conda package carries,
never `npx`, installs the set `docs/governance/bmad-module-set.toml` names (steward Story 164.1); the setup step runs
from tracked answers, `pixi run -e pyforge-guild bmad-setup` (steward Story 164.2), never a bare `bmad setup`; every
skill is a real folder under `.agents/skills/`, and `.claude/skills/` and `.devin/skills/` hold only links to it
(steward Story 164.9; operator ruling 2026-12-07 (bd)); Skill Forge is laid from its conda package and is in no lock
(ruling (y)). The planning store was converted to one program, `_bmad-output/program-pyforge/`, one initiative a
station and the guild's (steward Stories 164.3, 164.4 and 164.10). The lock and `docs/governance/bmad-module-set.toml`
are read again for a later fact; this table is the state on 2026-12-16.

### 15.2 Which body sections the cutover makes history

- Section 8 (the workspace cross-reference), section 10 (the readiness checklist) and section 11 (the execution plan,
  "not executed") describe the estate before the move. They stand as the record of how it was planned.
- Section 12.1 is the state of 2026-12-05: v7 was not installed then, and the v6 skill names it lists are retired.
  Sections 12.2 to 12.4 still describe how v7 is used; section 12.4's lookup is the map from the v6 names.
- Section 13's first route names the on-trigger pitfall by its old title; the pitfall is now *BMAD v7 is installed;
  an upgrade goes through steward*.
- Section 14 records a rehearsal on bmad-method 7.1.x; the estate installed 7.2.1, so each number there is a
  rehearsal's, read again by the Story that relies on it.

### 15.3 What the two 6.x files said that still holds for v7

Operator ruling 2026-12-07 (ax), 'Retire both (Recommended)', retires `bmad-method-llms-full.txt` (the 6.11-era
documentation snapshot of 2026-08-17) and `bmad-skill-customization-mechanics.md` (a note verified live on
2026-09-10), both beside this file. Carried here, as this plan reads the text under (ax), before both leave the tree:

- Still holds: an installed skill folder is read-only, and an update overwrites it (section 12.3). A team change of a
  skill's behaviour is a sparse override, `_bmad/custom/<skill>.toml`, committed, or a personal `*.user.toml`,
  gitignored; an override deep-merges tables and arrays keyed for merge and cannot delete a base item; `bmad-customize`
  writes and validates such files. No sanctioned mechanism patches an installed skill's step prose: a different step
  is a new skill.
- Still holds, under the names section 12.4 gives: the persona agents (analyst, product manager, architect, UX
  designer, developer), party mode, brainstorming, deep recon, project context and the unattended build skill.
- True of 6.x only, left with the files: the 6.x install route (`bmad-method install` and its update flags), the v6
  planning chain and `bmad-help`, the `_bmad/_config` manifests, the single-file `llms-full.txt` documentation
  (discontinued upstream at 6.12.0), and the estate's in-place edit of an installer-owned step file with its three-way
  reapply after an update (steward Story 14.8); v7 setup overwrites what that reapply restored (section 14.3).

## 16. Addendum of 2026-12-22: harness-neutral card, field-guide index, 7.2.1

The body above is not rewritten. Section 15 still records the 2026-12-16 install. This addendum records what a session needs on 2026-12-22.

### 16.1 Installed line

The estate catalog `docs/reference/bmad-estate-llms-full.md` is the version source. BMAD-METHOD modules remain at `v7.2.1`. TEA remains at `v4.10.3`. Do not type a version into a session from this paragraph when the catalog disagrees.

### 16.2 Source ranking

Installed skill folders beat https://docs.bmad-method.org/. Those docs beat the field guides indexed at `docs/reference/bmad-v7-field-guides.md`. Field guides beat bmadcode.com. `bmadcode.com/method` may still describe v6.

### 16.3 Harness-neutral card

Agents on Cursor, Copilot and Devin open `docs/reference/bmad-v7-agent-card.md`. The snapshot under `.claude/docs/` remains the dated research record. The card carries the task table, the v7 rules and the v6-to-v7 name map, so a harness that does not load `.claude/docs/` still has how v7 is used.

### 16.4 Retrieval

`bmad` first. `scribe recall --mode planning` for Dreams, Specs and decisions. Marshal `codegraph` for symbols. CocoIndex and graphifyy stay compile extras. Do not install cocoindex-code, `graphify install`, or a plugin-marketplace BMAD on this tree.

## 17. Addendum of 2026-12-23: v7.3.0, `bmad-agent-dev`, `bmad-distill`

The body above is not rewritten. Section 16 still records the 2026-12-22 card at 7.2.1. This addendum records what a session needs on 2026-12-23.

### 17.1 Installed line

The estate catalog `docs/reference/bmad-estate-llms-full.md` is the version source. BMAD-METHOD modules are at `v7.3.0`. TEA remains at `v4.10.3`. Do not type a version into a session from this paragraph when the catalog disagrees.

### 17.2 Build skill

Unattended and interactive builds go through `bmad-agent-dev`. This repo's measured front door is `marshal factory dispatch`; `marshal factory loop` is parked and refuses with `MRS-LOOP-019`. Team build settings live in `_bmad/custom/bmad-agent-dev.toml`. The estate carries neither `bmad-build` nor `bmad-build-auto` (steward Story 170.5).

### 17.3 Distill

`bmad-distill` is installed with core-tools at v7.3.0. It replaces `bmad-ingest` for condensing sources into cited notes.

### 17.4 Rows of section 12.2 this addendum replaces

Section 12.2 is the 7.2.0 text and is not rewritten. Five of its rows read as follows on 2026-12-23:

| You want to | Do this |
|---|---|
| Make one clear change | `bmad-agent-dev` with the request, an issue link or a ticket |
| Build one story unattended | `bmad-agent-dev` in auto mode, through `marshal factory dispatch`. Run bare, the words `Halt after planning.` in the prompt stop it at `ready-for-dev`; a dispatch has no such switch |
| Read a build's result | The frontmatter of the Story's plan, or of the result file beside its ticket (`<stem>-result.md`): `status`, `blocked_reason`, `review`, `baseline_revision` |
| Check requirement coverage | `tickets.py trace [dir]`; Doctor's linter for EARS and wording, `pixi run -e pyforge-guild python -m pyforge.doctor.bmad_spec_lint.spec_lint <paths>` |
| Review code | `bmad-code-review` (default level `medium`; the 7.2 names `quick` and `thorough` map to `medium` and `high`) |

## 18. Addendum of 2027-01-01: the conda route, and how an install is tested

The body above is not rewritten. Section 2.2 lists three install routes. This addendum records a fourth, conda packages through pixi, which was run that day on linux-64, linux-aarch64, osx-64, osx-arm64 and win-64. The commands are in `docs/how-to/install-bmad-from-conda-packages.md`.

It serves other projects. This repository's own BMAD still moves only through `pyforge steward upgrade bmad-core`.

### 18.1 The packages

| Package | Channel | Skills | Programs |
|---|---|---|---|
| `bmad-method` 7.3.0 | conda-forge | none in the package: `bmad-install-all` fetches them | `bmad-method`, `bmad-install-all` |
| `bmad-loop` 0.13.2 | conda-forge | 3, laid by `bmad-install-all` | `bmad-loop`, `bmad-loop-install` |
| `bmad-method-test-architecture-enterprise` 5.0.0 | conda-forge | 9, laid by `bmad-install-all` | 20 `tea-*` |
| `bmad-eval-quality` 10.3.0 | conda-forge | none | `eval-quality`, `eval-quality-gates` |
| `bmad-module-skill-forge` 14.7.0 | conda-forge | 16, by `bmad-skill-forge-install` | its helper program |
| `bmad-manticore`, `bmad-animotion`, `bmad-holodeck-simulator`, `bmad-blender-cinematographer` | SelfExplainML | 15, 1, 1 and 1, each by `<package>-install` | none |
| `bmad-method-sample-data` | SelfExplainML | none | `bmad-sample-data` |

`bmad-install-all` installs the official modules alone, and the five SelfExplainML packages stay out of conda-forge. Both are operator rulings of 2027-01-01, in the notes and the memlog of mason's Epic 56.

### 18.2 What was measured

- The result equals upstream's `npx bmad-method install` and `uv tool install` file for file: 61 skills and the 152 files of the `bmad-loop` program. Shown on the five platforms with the packages that conda-forge serves (run 53223882158).
- The conda packages of Test Architect 5.0.0 and eval-quality 10.3.0 hold every file of the npm packages `bmad-method-test-architecture-enterprise` and `eval-quality`, byte for byte (compared on 2027-01-01 with the registry's archives).
- All ten packages work in one project: 79 skills, and the loop plans 3 of the 5 tickets of BMad's sample initiative. Shown on the five platforms with the builds of this repository (run 53229778462).

### 18.3 Facts to know

- **Two halves of Test Architect.** The module `tea` is skills. The `tea-*` programs are a package of their own, and `tea-evaluate` scores with `eval-quality`.
- **Newest or released.** Without `--pinned`, `bmad-install-all` takes the default branch of each module, and `bmad-loop-install` puts the newest loop program beside the packaged release. With `--pinned` every skill comes from a release tag. Release 0.13.2 of `bmad-loop` reads no v7 ticket tree; the newest does. `bmad-loop-install --status` says which one runs.
- **A module's record lists its skills.** The skill whose `bmod.toml` has a `[bmod]` table is the record: `bmod-core-tools` (11 skills), `bmod-method` (12), `bmod-toolsmith` (2) and `bmod-tea` (9) at 7.3.0 and 5.0.0. The one-skill modules creative and founder carry the table in the skill itself. Each other skill names its record in its own `bmod.toml`, as `bmod = "bmod-tea"`. A test that counts names by prefix misses a skill that is gone; the record shows it. `bmad-loop` at 0.13.2, Manticore, Holodeck and Blender have no record.
- **Skills with no start script.** `bmad-loop-resolve` and `bmad-loop-sweep` read what a running loop hands them. `blender-cinematographer` and `holodeck-simulator` name none either. The `bmod-` records are metadata.
- **`bmad-tea-evaluate` makes its own npm install** in `evals/`. `package.json` can link to the conda packages instead, and `_bmad/custom/bmad-tea-evaluate.toml` can tell the skill to keep that. Tried on linux-64 without an agent.
- **conda-forge serves a new build late.** The anaconda.org API shows an upload at once; the CDN that pixi reads follows later. On 2027-01-01 `bmad-method` build 3 was uploaded by 21:48Z and on the CDN by 22:49Z.

### 18.4 How an install is tested

`recipes/bmad-method/test_skills.mjs` takes a finished project: each skill is the same in `.agents/skills` and `.claude/skills`, `bmad setup` runs with its default answers, and each skill's start script runs from both folders. It also looks for a skill that a record lists and the install did not bring, for a file that a `SKILL.md` names and its folder lacks, and for a skill with no start. Those three fail the test for a skill at a fixed release, and are a note for one from a default branch. `bmad-method status` runs last and fails on a missing module record in both cases. `recipes/bmad-suite/documented_install.py` runs the documented commands and compares the result with upstream's route. No agent runs, so a skill's conversation is not tested.

## 19. Addendum of 2027-01-01: how a repository is configured

The body above is not rewritten. It tells how this repository moved to v7. This addendum is for any other repository, after the install of section 18. The steps and the settings are on three pages, and are not repeated here:

- `docs/how-to/set-up-bmad-in-a-new-repository.md`: from the install to a loop that builds tickets.
- `docs/how-to/add-bmad-to-an-existing-repository.md`: the same with code, tests, a pipeline and rules in place, and from BMad v6.
- `docs/reference/bmad-repository-configuration.md`: each file and setting, and what goes wrong. It carries the head of a knowledge guide, so a copy in `_bmad/custom/knowledge/` of any repository is found by the `bmad` skill.

### 19.1 What was read, and what was run

Read on 2027-01-01, at the default branches of that day: the documents and the code of BMAD-METHOD, its installer, `bmad-loop` (commit `1bb0c431b`), Test Architect 5.0.0, eval-quality 10.3.0, Skill Forge and Manticore. Run that day on linux-64, in trial repositories and without a coding agent: a new repository, one with code and rules of its own, a second person's clone, a linked worktree, and a project of BMad 6.12.4 that moved to 7.3.0.

### 19.2 What the runs settled

- **`bmad setup` deletes files of yours in `_bmad/scripts/` and `_bmad/method/scripts/`** when it renews the scripts. Team files go in `_bmad/custom/`.
- **The loop and the default builder share no settings.** `bmad-loop` drives `bmad-build-auto`. With `review = "high"` and `verify_commands` in the file of `bmad-agent-dev`, `bmad-build-auto` still resolves `quick` and no commands.
- **A misspelled key or table in `.bmad-loop/policy.toml` is ignored,** and `bmad-loop validate` exits 0. A wrong value is refused.
- **A policy needs only what differs from the defaults,** and `bmad-loop init` leaves an existing one alone.
- **The loop's hooks can be personal.** A copy of the loop's own profile in `.bmad-loop/profiles/claude.toml`, with `config_path` at `.claude/settings.local.json`, keeps them out of the shared settings. Without it, `init` in a second clone changes the tracked file, and leaves the `StopFailure` hook at the first person's path while `validate` passes.
- **A clone has the skills and not the newest loop program.** That program is in `.pixi/`, so `bmad-loop-install` runs once for each clone.
- **An environment that holds Node.js 20 gives Test Architect 4.11.0** in place of 5.0.0, without an error. BMAD gets an environment of its own in an existing repository.
- **The skills need `uv` on the path of the agent's shell, and the build and review skills need a network.** Those start with `uv run --no-cache`; offline they stop, because they cannot fetch `jinja2`.
- **The `bmad` skill reads team guides.** `knowledge.py --search` puts a file of `_bmad/custom/knowledge/` beside the modules' own help.

### 19.3 Lines above that no longer hold

- Sections that name `spec_lint.py`: v7.3.0 ships none. This repository's own linter is Doctor's.
- Sections 8 and 10, marshal's range `<0.13` for `bmad-loop`: it is `<0.14`.
- Section 2.2 and every line that calls a v6 installer: section 18 holds.

### 19.4 Not run

A conversation with an agent, a build, a run of the loop, and a verdict of Test Architect. What the pages say of these comes from the skills and the documents. Upstream differs with itself in places; the reference page follows the skill or the code.
