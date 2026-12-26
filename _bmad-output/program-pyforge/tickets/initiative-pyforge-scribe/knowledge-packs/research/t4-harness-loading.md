# T4 how each harness loads a skill — digest

Confidence: high = vendor page or changelog fetched by the researcher (most pages came back condensed by the fetch
tool); medium = vendor page seen only as a search summary, or a secondary page; low = third party or hearsay. Every
page was accessed on 2026-12-25. "ND" = not documented on the pages read.

**How this was made.** One researcher, a fresh session with a neutral brief that named no repository, read each
vendor's documentation on 2026-12-25 (36 page fetches, 20 searches) and wrote this digest. The author of the PRD read
the digest, and had three pages fetched a second time by another session; the section "Checked a second time" says
what that found. No harness was started: every line below is what a vendor's page says, not what a harness was seen
to do.

Headline facts
- `.agents/skills/` is documented for most harnesses, but not for Claude Code, and not at project level for Cursor's terminal product (now "Grok Build TUI").
- Codex CLI 0.176.0 and later hides skill descriptions from the model by default. The model then picks skills by name.
- Cursor docs URLs now redirect (308) to docs.grok.com. Gemini CLI stopped serving individual plans on 2026-06-18.

## The specification today
- Required: `name` (1-64; `a-z`, `0-9`, hyphen; no leading, trailing or double hyphen; must match folder name). Required: `description` (1-1024). https://agentskills.io/specification (high)
- Optional: `license`; `compatibility` (1-500); `metadata` (string-to-string map); `allowed-tools` (space-separated, "Experimental"). Same URL (high)
- Body: no format rules. Under 5000 tokens recommended; keep `SKILL.md` under 500 lines. Same URL (high)
- File references: relative to the skill root, "one level deep"; avoid nested chains. Folders `scripts/`, `references/`, `assets/` are conventions. Same URL (high)
- Loading: name and description at start (~100 tokens), body on activation, resources as needed. Same URL (high)
- Directories: the spec page names none. No version number or last-changed date shown. Same URL (high)
- Client guide: the spec "does not mandate" a location. It advises `.<client>/skills/` plus `.agents/skills/`, project and user. Project beats user. Some clients also read `.claude/skills/`. https://agentskills.io/client-implementation/adding-skills-support (high)
- Client guide: warn but load on a name mismatch or long name; skip on missing description or unparseable YAML; bound the scan (depth 4-6, 2000 folders); consider a trust gate. Same URL (high)
- Adopters: 46 clients listed, including Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot, VS Code, OpenCode, Amp, goose, Kiro, Junie. Antigravity, Devin, Windsurf and Zed are not in the list. https://raw.githubusercontent.com/agentskills/agentskills/main/docs/snippets/clients.jsx (high). The page https://agentskills.io/clients needs JavaScript.
- Governance: Anthropic says it donated the standard to the Agentic AI Foundation (dated 2026-10-22). https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation (medium)

## Harness by harness

### Claude Code
Main source S = https://code.claude.com/docs/en/skills (no page date).
1. Listed: enterprise (managed settings `.claude/skills/`), personal `~/.claude/skills/`, project `.claude/skills/`, nested `<subdir>/.claude/skills/`, `--add-dir`, plugins. Name clash: enterprise > personal > project. `.agents/skills/` is not listed. S (high)
2. Symlinks: followed for enterprise, personal and project skill folders; one target loads once. Plugin skills differ. S (high)
3. Start: names and descriptions. Body on invocation. Project skills load from the start folder and parents up to repo root; deeper folders load when Claude reads or edits a file there. S (high)
4. Listing budget 1% of context window (`skillListingBudgetFraction`). Each entry capped at 1,536 chars (`description` + `when_to_use`). On overflow, descriptions of least-used skills drop; names stay. After compaction: 5,000 tokens per skill, 25,000 total. S (high)
5. All optional. Fields: `name`, `description`, `when_to_use`, `argument-hint`, `arguments`, `disable-model-invocation`, `user-invocable`, `allowed-tools`, `disallowed-tools`, `model`, `effort`, `context`, `agent`, `background`, `hooks`, `paths`, `shell`, `metadata`, `license`, `compatibility` (last two accepted, not acted on). Unknown fields ignored silently. Bad YAML: body loads with no fields. But claude.ai upload and the Skills API reject non-spec fields. S (high)
6. Model-chosen, or `/skill-name`. List: `/skills`, or ask "What skills are available?". Also `/context`, `/reload-skills`, `/skill-doctor`. S (high)
7. Launched 2025-10-16. https://www.anthropic.com/news/skills (medium). No preview label on S (high).
8. `claude -p "question" --allowedTools "Read"`. `/skill-name` works in `-p`. Do not use `--bare`: it skips skill discovery, and the docs say it will become the `-p` default in a future release. From v2.1.302, `-p` starts in Manual mode if nothing sets a mode. https://code.claude.com/docs/en/headless (high)
9. Plugins, e.g. `/plugin install skill-creator@claude-plugins-official`. S (high)

### GitHub Copilot: facts shared across surfaces
- Surfaces with skills: Copilot app, CLI, cloud agent, code review, agent mode in VS Code, Visual Studio, JetBrains. "Supported locations depend on the surface." https://docs.github.com/en/copilot/concepts/agents/about-agent-skills (high)
- Project `.github/skills`, `.claude/skills`, `.agents/skills`; personal `~/.copilot/skills`, `~/.agents/skills`. Yes, `.agents/skills/` is documented. Same URL (high)
- Install: `gh skill install OWNER/REPOSITORY SKILL` (public preview, gh 2.90.0+; `--agent`, `--scope`, `--pin`). https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills (high)

### Copilot cloud agent (and code review)
Source C = the cloud-agent "add-skills" URL just above (no page date).
1. Project folders as above. No separate cloud list. Cloud sandbox personal skills come from `.copilot/skills` in a dotfiles repo (not Actions-based sessions). Code review uses `.github/skills` automatically. C and the concept page (high)
2. Symlinks: ND. 3. Loaded "when relevant"; start-up detail ND. 4. Limits: ND. C (high)
5. `name`, `description`, `license`, `allowed-tools`. Unknown fields: ND. Pre-approving `shell`/`bash` removes the confirmation. C (high)
6. Model-chosen. Listing command for cloud: ND. C (high)
7. Code review skills GA, late July 2026 (URL says 07-31, search summary says 07-29). https://github.blog/changelog/2026-07-31-copilot-code-review-agent-skills-and-mcp-now-generally-available/ (medium). Cloud agent start date: not established.
8. No headless command checked. 9. `gh skill` as above.

### Copilot CLI
Sources R = https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference ; H = https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills
1. Order, first found wins: `.github/skills/`, `.agents/skills/`, `.claude/skills/`, parent `.github/skills/`, `~/.copilot/skills/`, `~/.agents/skills/`, plugins, `COPILOT_SKILLS_DIRS`, `--add-dir` folders, bundled, organization or enterprise (remote). R (high)
2. Symlinks: ND. R, H (high)
3. Model decides from prompt and description; on invocation it finds all files in the skill folder. Start-up load and nesting: ND. H (high)
4. `name` max 64 (also allows `_ . :` and spaces, wider than the spec); `description` max 1024. Catalog budget: ND. R (high)
5. `name`, `description`, `argument-hint`, `allowed-tools`, `user-invocable`, `disable-model-invocation` (R); `license` (H). Unknown fields: ND. (high)
6. Model-chosen or `/name`. `/skills list`, `/skills info NAME`, `/skills add`, `/skills reload`, `copilot skill list`. R, H (high)
7. Version and date: not established.
8. `copilot -p "question" -s`, with `--allow-tool=...`; no approval prompts are possible. https://docs.github.com/en/copilot/how-tos/copilot-cli/automate-copilot-cli/run-cli-programmatically (medium)
9. `copilot skill add <FILE|URL|DIRECTORY>`; `gh skill`. H (high)

### VS Code agent mode
Sources V = https://code.visualstudio.com/docs/agents/reference/agent-skills-reference ; U = https://code.visualstudio.com/docs/copilot/customization/agent-skills (both dated 2026-12-15)
1. Per agent harness. Copilot: `.github/skills/`, `~/.copilot/skills/`. Claude: `.claude/skills/`. Codex: `.agents/skills/` (also finds `.github/skills/`). "Local" (deprecated, removal February 2027): `.github/skills/`, `.claude/skills/`, `.agents/skills/` and home equivalents. So `.agents/skills/` is not listed for the Copilot harness here. V (high)
2. Symlinks: ND. V, U (high)
3. Three levels: metadata, then body, then referenced files. Nesting rules: ND. U, V (high)
4. `name` 64 (must match folder); `description` 1024. V (high)
5. `name`, `description`, `argument-hint`, `user-invocable`, `disable-model-invocation`, `context` (experimental). Unknown fields: ND. V (high)
6. Model-chosen or `/`. List: type `/`, or "Chat: Open Customizations" then Skills. U (high)
7. Skills appear in the VS Code 1.109 (January 2026) release notes. https://github.blog/changelog/2026-02-04-github-copilot-in-visual-studio-code-v1-109-january-release/ (medium)
8. Headless: ND. 9. Customization Marketplace install (Preview); extensions can contribute skills. U (high)

### Cursor editor agent ("Grok Build Agents Window") and cloud agents
Source A = https://docs.grok.com/build/agents-window/skills (no page date; https://cursor.com/docs/context/skills redirects there). Rename announced 2026-11-30: https://forum.cursor.com/t/cursor-is-now-grok-build/179623 (medium)
1. Project `.agents/skills/`, `.cursor/skills/`; user, same names under home. Also `.claude/skills/`, `.codex/skills/` (and home) "for compatibility". Yes, `.agents/skills/`. A (high)
2. Symlinks: ND. A (high)
3. Discovered at start; resources load progressively. Searches the skills root recursively, so category folders work. Nested project skill folders are found and scoped to their folder. A (high)
4. No numeric limits. A (high)
5. `name` and `description` required; `paths` (legacy `globs`), `disable-model-invocation`, `icon`, `color`, `metadata`. Unknown fields: ND. A (high)
6. Model-chosen; `/` attaches a skill; Custom Mode keeps it on. List: Customize > Skills, or `/` menu. A (high)
7. Added in Cursor 2.4 (date not shown; about January 2026). https://cursor.com/changelog/2-4 (medium). No preview label on A.
8. Editor: none documented. Cloud-agent API: not checked.
9. No single-skill install. Plugin via marketplace, or "From GitHub Repository" with `.cursor-plugin/marketplace.json`. A (high)
- Cloud agents: use synced `~/.cursor/skills/` copies; `~/.agents/skills/` is not synced. Self-hosted workers show their `~/.cursor/skills/` but not `~/.agents/skills/`. A (high)

### Cursor CLI ("Grok Build Terminal UI")
Source T = https://docs.grok.com/build/features/skills-plugins-marketplaces.md (no page date)
1. Project `./.grok/skills/` (walked up to repo root); user `~/.grok/skills/`, plugins, `[skills] paths`, `~/.agents/skills/`. Project `.agents/skills/` is NOT listed. T, and A's surface table (high)
2. Symlinks: ND. 3. Path-scoped skills stay hidden until a matching file is touched; other load timing ND. 4. Limits: ND. T (high)
5. `name`, `description`, `when-to-use`, `paths`, `allowed-tools` (informational only), `argument-hint`, `user-invocable` (only literal `true` counts), `disable-model-invocation`, `metadata`. `model`, `effort`, `license`, `compatibility` accepted, not applied. Extra keys ignored. T (high)
6. `/name` or model-chosen; `/skills` opens the list. T (high)
7. Date: see editor entry. 9. Marketplace tab installs plugins; no skill install command. T (high)
8. `grok -p "question"` (`--output-format`, `--always-approve`). https://docs.grok.com/build/cli/headless-scripting (medium). The forum says scripts calling the old `agent` command keep working.

### Devin cloud
Source D = https://docs.devin.ai/product-guides/skills (no page date)
1. Ten folders in every connected repo: `.agents/skills/` (recommended), then `.devin/`, `.github/`, `.claude/`, `.cognition/`, `.windsurf/`, `.cursor/`, `.codex/`, `.codeium/`, `.kiro/` (each `skills/`). Precedence: ND. Org and enterprise skills arrive through plugins. D (high)
2. Symlinks: ND. Nesting: ND. D (high)
3. Name and description at session start; body on invocation, kept in context. Repos cloned mid-session are scanned. D (high)
4. Limits: ND. D (high)
5. `name` (falls back to folder), `description`, `allowed-tools`, `argument-hint`, `triggers`, `permissions`, `disable-model-invocation`. Unknown fields: ND. D (high)
6. Model-chosen, or `@skills:name`. Web app has a searchable list. D (high)
7. No preview label. New accounts get Skills, not Playbooks, from 2026-10-24. First date: not established. D (high)
8. No CLI for the cloud product on D; API route not checked. 9. Plugins; no skill install command. D (high)

### Devin CLI
Sources O = https://docs.devin.ai/cli/extensibility/skills/overview ; K = https://docs.devin.ai/cli/reference/commands ; N = https://docs.devin.ai/cli/extensibility/skills/creating-skills
1. Project `.agents/skills/`, `.devin/skills/`, `.windsurf/skills/`, `.kiro/skills/`; global `~/.agents/skills/`, `~/.config/devin/skills/`, `~/.codeium/<channel>/skills/`, `~/.kiro/skills/`. Also imports `.claude/`, `.github/`, `.codex/` skills. Precedence: ND. O (high)
2. Symlinks: ND. Nesting: ND. 4. Limits: ND. O, N (high)
3. Skill prompt injected on invocation; start-up load ND. O (high)
5. `name`, `description`, `argument-hint`, `model`, `subagent` and `agent` (experimental), `allowed-tools`, `permissions`, `triggers`. Unknown fields: ND. N (high)
6. Model or `/name` (both on by default). List: `devin skills list`, `show`, `paths`. O, K (high)
7. Version and date: ND.
8. `devin -p "question"`. It fails in an untrusted folder; add `--respect-workspace-trust false`. K (high)
9. `devin plugins install <source>`; no skill-only install. K (high)

### OpenAI Codex (CLI, IDE extension, cloud)
Source X = https://learn.chatgpt.com/docs/build-skills (from developers.openai.com/codex/skills; no page date)
1. Repo `.agents/skills` in the working folder and parents to repo root; user `$HOME/.agents/skills`; admin `/etc/codex/skills`; bundled system skills. Yes, `.agents/skills/`. No `.codex/skills` listed. Same-name skills are not merged. X (high)
2. Symlinks: followed. X (high)
3. Start: names and locations; body read after selection. Nesting inside a skills folder: ND. X (high)
4. List capped at 2% of context window (8,000 chars if unknown); `skills.max_context_tokens` up to 10,000. Descriptions shorten first, then skills drop with a warning. X (high)
- From 0.176.0, CLI omits descriptions by default. Restore with `omit_skill_descriptions = false` under `[features]`. X (high). Release https://github.com/openai/codex/releases/tag/rust-v0.176.0 dated "10 Dec" (year not shown) (high)
5. `name`, `description` required. Extras go in `agents/openai.yaml` (UI, `policy.allow_implicit_invocation`, tool dependencies). Other frontmatter: ND. X (high)
6. `/skills` or `$name` (CLI, IDE); `@` in ChatGPT; implicit by name. Disable with `[[skills.config]]`. X (high)
7. First date: not established. No preview label. X (high)
- Surfaces: desktop app, CLI, IDE extension; plugin skills also web and mobile. Cloud: ND. X (high)
8. `codex exec "question"`; read-only sandbox by default. https://developers.openai.com/codex/noninteractive (medium)
9. `$skill-installer linear` (also other repositories). X (high)

### Gemini CLI
Source G = https://geminicli.com/docs/cli/skills/ (last updated 2026-04-30)
1. Workspace `.gemini/skills/` or alias `.agents/skills/`; user `~/.gemini/skills/` or `~/.agents/skills/`. Workspace beats user; within a tier `.agents` beats `.gemini`. G (high)
2. Symlinks: ND (`/skills link <path>` exists). Nesting: ND. 4. Limits: ND. G (high)
3. Name and description in the system prompt; `activate_skill` adds body and folder structure after a user confirmation. G (high)
5. Only `name` and `description` mentioned. Unknown fields: ND. G (high)
6. Model-chosen. `/skills list`, `gemini skills list --all`, enable, disable, reload. G (high)
7. No experimental label; first version not established. G (high)
- Served only to Code Assist Standard/Enterprise and paid API keys since 2026-06-18; replaced for others by Antigravity CLI. https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/ (2026-05-19) (high)
8. `gemini -p "question"`. https://geminicli.com/docs/cli/headless/ (medium). How activation consent behaves headless: ND.
9. `gemini skills install <git-url-or-path>` (`--consent` skips the prompt). G (high)

### Google Antigravity
Sources Y = https://antigravity.google/docs/skills ; Z = https://antigravity.google/docs/customization-discovery/ (no page dates)
1. Workspace `.agents/skills/` in the folder and parents to repo root (`.agent/`, `_agents/`, `_agent/` also). Global `~/.gemini/config/skills/`, then `~/.agents/skills/`. CLI only: `~/.gemini/antigravity-cli/skills/`, `~/.gemini/skills/`, which outrank the rest. Plugins. `skills.json` manifests add or exclude folders. Z (high)
2. Symlinks: ND. Y, Z (high)
3. Names and descriptions, then full `SKILL.md`, then references. Scan is one level deep; a manifest can name nested skills. Y, Z (high)
4. 800 lines or 45 KiB per file read; inlined bodies cut at 24,000 bytes; 20,000-token budget shared by user skills, subagents, workflows, MCP tools. Advised: name 64, description 1024, body 500 lines. Y (high)
5. `name` (optional), `description` (required), `disable-slash-command`. Unknown fields: ND. Y (high)
6. Model-chosen or `/name`. IDE Customizations menu; CLI `/skills`, `/skills reload`. Y, Z (high)
7. Version, date, status: ND. Remote agents load committed `.agents/skills`. Y (high)
8. `agy -p "question"`. Needs prior sign-in. Unapproved tools are declined, exit 0. No default time limit (`--print-timeout`). https://antigravity.google/docs/cli/headless/ (medium)
9. Install command: ND. Y, Z (high)

### Optional harnesses (search summaries only, all medium)
- Windsurf (now Devin Desktop): `.devin/skills/` preferred, `.windsurf/skills/` legacy; `@name`. The Devin Local page lists `.agents/skills/`; the Cascade page does not. https://docs.devin.ai/desktop/cascade/skills ; https://docs.windsurf.com/windsurf/cascade/skills
- Amp: `.agents/skills/` default; user `~/.config/agents/skills/`; reads `.claude/skills/`; headless `amp -x`. https://ampcode.com/news/agent-skills ; https://ampcode.com/news/amp-x
- OpenCode: `.opencode/skills/`, `.claude/skills/`, `.agents/skills/` plus global forms; model sees id, name, description. `opencode run` flags not checked. https://opencode.ai/docs/skills/
- goose: `.agents/skills/` project and global; also `.goose/`, `.claude/`; `goose skills list`, `/skills`. https://goose-docs.ai/docs/guides/context-engineering/using-skills/
- Kiro: `.kiro/skills/`; CLI 3.7.1+ also `.agents/skills/`; custom agents must list skills with `skill://`. https://kiro.dev/docs/skills/
- JetBrains Junie: default folders not established; `--skill-location`, `/skills`, project trust, headless mode. https://junie.jetbrains.com/docs/parameters.html
- Zed: only `~/.agents/skills/` and `<worktree>/.agents/skills/`; no nesting; trusted worktrees only; advises symlinks for other places. https://zed.dev/docs/ai/skills

## One table
| Harness, surface | Project folders | `.agents/skills/` | Symlinks | Limits | Headless | Status | Source |
|---|---|---|---|---|---|---|---|
| Claude Code | `.claude` | not documented | followed | 1% budget; 1,536/entry | `claude -p` | no label | S |
| Copilot cloud agent | `.github`, `.claude`, `.agents` | yes | ND | ND | none checked | review GA | C |
| Copilot CLI | `.github`, `.agents`, `.claude` | yes | ND | 64 / 1024 | `copilot -p` | no label | R |
| VS Code, Copilot harness | `.github` | not listed | ND | 64 / 1024 | ND | no label | V |
| VS Code, Codex / Local | `.agents` / all three | yes | ND | 64 / 1024 | ND | Local deprecated | V |
| Cursor editor | `.agents`, `.cursor`, `.claude`, `.codex` | yes | ND | ND | ND | no label | A |
| Cursor CLI (Grok TUI) | `.grok` | no (user level only) | ND | ND | `grok -p` | no label | T |
| Devin cloud | ten, `.agents` first | yes | ND | ND | none checked | no label | D |
| Devin CLI | `.agents`, `.devin`, `.windsurf`, `.kiro` + imports | yes | ND | ND | `devin -p` | no label | O |
| Codex CLI / IDE | `.agents` | yes | followed | 2% or 8,000 chars | `codex exec` | no label | X |
| Gemini CLI | `.gemini`, `.agents` | yes | ND | ND | `gemini -p` | restricted plans | G |
| Antigravity | `.agents` | yes | ND | 20k tokens; 24,000 bytes | `agy -p` | ND | Z |

## Where documentation is silent or contradicts itself
- Symlinks: documented only for Claude Code and Codex (Zed, medium, advises them). All others silent.
- Unknown frontmatter fields: only Claude Code and Grok TUI say "ignored".
- Codex: the docs ask for good descriptions, but the CLI no longer shows them to the model by default.
- Copilot CLI: order in R is `.github`, `.agents`, `.claude`; H lists the folders in another order and gives no priority. H says `/skills get`; R says `/skills info`.
- VS Code table omits `.agents/skills/` for the Copilot harness; GitHub's concept page lists it for Copilot generally.
- VS Code: V calls `chat.agentSkillsLocations` deprecated; a search summary says the how-to page still calls it supported (medium).
- Cursor: A says `.claude/` and `.codex/` skills are read but names no surface; T says Claude Code skills are read but gives no folder. Product is "Grok Build", file names still say Cursor.
- Devin CLI and cloud list different folder sets.
- "Nested" means different things: category folders (Cursor), per-directory skill roots (Claude Code), none (Zed; Antigravity one level).
- Some agentskills.io and code.claude.com pages carry a header telling agents to use a site search endpoint. It was not followed.

## Open questions
- Does Claude Code read `.agents/skills/` in practice? Its changelog was not checked. Plan on `.claude/skills/`, possibly as a symlink to `.agents/skills/`.
- Which undocumented harnesses follow symlinked skill folders? Only a live test can tell.
- Does `codex exec` also hide descriptions? A third party suggests checking with `codex debug prompt-input` (low).
- Does Gemini CLI's activation confirmation block a `-p` run?
- Does the legacy Cursor `agent` command read project `.agents/skills/`, unlike the Grok TUI docs?
- Which version or date first shipped skills in Copilot CLI and cloud agent, Devin, Codex, Gemini CLI, Antigravity?

## Checked a second time (2026-12-25)

- Claude Code's skills page, read again: its table lists `~/.claude/skills/` and `.claude/skills/` and no
  `.agents/skills/` in the part of the page that came back word for word (the first 79,898 of 109,715 characters). It
  says a skill folder "can be a symlink to a directory elsewhere on disk", and that the listing text of a skill "is
  truncated at 1,536 characters". The 1% budget was seen in a summary of the page's tail only.
- Codex's skills page, read again: "Codex scans `.agents/skills` in every directory from your current working
  directory"; "Starting in version 0.176.0, Codex CLI omits skill descriptions from the model's initial skill list by
  default."; it "follows the symlink target when scanning these locations".
- Cursor's skills page, read again: the address answered with a permanent redirect to `docs.grok.com`. The second
  session did not follow it. The renaming of the product rests on the researcher's reading of that host and of one
  forum post (medium).

## Against what this estate recorded earlier

- The planning session's record of 2026-12-25 (its section 2) said that `.agents/skills/` is loaded by Devin, GitHub
  Copilot, Codex, Cursor's Agents Window and Gemini CLI, and that Claude Code loads `.claude/skills/` only. This digest
  agrees, and adds three limits: VS Code's own table does not list `.agents/skills/` for its Copilot harness; Cursor's
  terminal product lists no project `.agents/skills/`; Antigravity and Devin's cloud product do list it.
- This repository's skill check gives the Skills CLI three ids, for `.claude/skills/`, `.devin/skills/` and
  `.agents/skills/` (`scripts/skill_lock_check.py`, read). Devin's two pages name `.agents/skills/` first and
  `.devin/skills/` as well.
