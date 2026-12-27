# T4 what each harness keeps on a computer — digest

Read 2026-12-27. Marks: **H** vendor page or source code read by me; **M** secondary (third party, snippet); **L** title only (none used). "Not documented" = not found in pages read. `~` on Windows is `%USERPROFILE%`. A citation `prefix:page` is defined under Sources. Nothing was tested on a real machine.

Know first:

- Cursor is now "Grok Build"; `grok` succeeds `cursor-agent`, whose docs redirect (gb:whats-new, [cur-log], H).
- Gemini CLI dropped consumer plans on June 18, 2026; enterprise licences and some API keys remain (gm:README.md, H).
- VS Code favours its "Copilot harness" (`~/.copilot`); the Local harness goes in February 2027 (vs:agents/run/agent-harnesses, H).

A path that starts with `.gemini/` is in the person’s home folder.

## Harness by system

| Harness | Ubuntu: settings; sign-in | macOS | Windows 11 | Trust keys (never travel) | User skills |
|---|---|---|---|---|---|
| Claude Code | `~/.claude/settings.json`; `.claude/.credentials.json` | same; Keychain | same; file | `hasTrustDialogAccepted`, `permissions.*` | `~/.claude/skills` |
| Claude Desktop | `~/.config/Claude/`; keyring | `~/Library/Application Support/Claude/`; not documented | `%APPDATA%\Claude\`; not documented | bypass toggle | account; `~/.claude/skills` (Code tab) |
| Cursor editor | `~/.config/Cursor/User/` (M); not documented | `~/Library/Application Support/Cursor/User/` (M) | `%APPDATA%\Cursor\User\` (M) | `permissions.json`, `sandbox.json` | `~/.cursor/skills`, `~/.agents/skills` |
| `cursor-agent` (legacy) | `~/.cursor/cli-config.json`; `auth.json` (M) | same; Keychain (M) | same; not documented | `approvalMode` (M) | as editor |
| `grok` | `~/.grok/config.toml`; not documented | same | same | `permission_mode` | `~/.grok/skills`, `~/.agents/skills` |
| Antigravity, `agy` | `.gemini/antigravity-cli/settings.json`; Secret Service | same; Keychain | same; Credential Manager | `trustedWorkspaces`, `toolPermission` | `~/.gemini/config/skills`, `~/.agents/skills` |
| Gemini CLI | `.gemini/settings.json`; keychain or encrypted file | same | same | `trustedFolders.json` | `~/.gemini/skills`, `~/.agents/skills` |
| VS Code + Copilot | `~/.config/Code/User/`, `~/.copilot/`; keyring | `~/Library/Application Support/Code/User/`; Keychain | `%APPDATA%\Code\User\`; Credential Manager | `chat.tools.*`, `trustedFolders` | `~/.copilot/skills`, `~/.agents/skills` |
| Codex CLI | `~/.codex/config.toml`; `auth.json` or OS store | same | same | `trust_level`, `approval_policy` | `~/.agents/skills` |

## 1. User-level files and the folder variable

- **Claude Code**, in `~/.claude/`: `settings.json` (settings, permissions, hooks, `env`), `CLAUDE.md`, `rules/`, `keybindings.json`, `skills/`, `agents/`, `commands/`, `plugins/`. `~/.claude.json`: user MCP servers, account, trust, UI state. `CLAUDE_CONFIG_DIR` moves them (cc:claude-directory, cc:env-vars, H).
- **Claude Desktop**: `claude_desktop_config.json` for MCP ([mcp-org], H); the Code tab shares Claude Code's files (cc:desktop, H).
- **Cursor editor**, in `~/.cursor/`: `mcp.json`, `hooks.json`, `hooks/`, `skills/`, `agents/`, `commands/`, `plugins/local/`, `permissions.json`, `sandbox.json` (gbw:customize-cursor, gbw:reference/permissions, H). User Rules live in the app (gbw:rules, H). `settings.json` and `keybindings.json` paths are not vendor documented ([cur-paths], M).
- **`cursor-agent`**: `cli-config.json`; `CURSOR_CONFIG_DIR`, or `XDG_CONFIG_HOME` on Linux ([cli-3p], M).
- **`grok`**: `config.toml`, `hooks/`; `GROK_HOME` (gb:settings, gb:cli/reference, H).
- **Antigravity**: shared `~/.gemini/config/` (`rules/`, `skills/`, `agents/`, `plugins/`, `mcp_config.json`, `hooks.json`) plus `~/.gemini/AGENTS.md` and `GEMINI.md` (ag:customization-discovery, ag:mcp, ag:hooks, H). CLI: `.gemini/antigravity-cli/settings.json`, `keybindings.json` (ag:cli/reference, H). App/IDE paths, folder variable: not documented.
- **Gemini CLI**, in `~/.gemini/`: `settings.json` (also MCP, hooks), `GEMINI.md`, `keybindings.json`, `policies/*.toml`, `.env`. `GEMINI_CLI_HOME` names the parent of `.gemini` (gm:docs/reference/configuration.md, H).
- **VS Code**: `User/` holds `settings.json`, `keybindings.json`, `profiles/` (vs:configure/settings, vs:configure/keybindings, H). `--user-data-dir` or portable mode moves them (vs:configure/command-line, H).
- **Copilot**, in `~/.copilot/`: `settings.json`, `config.json` (state), `mcp-config.json`, `permissions-config.json`, `copilot-instructions.md`, `instructions/`, `skills/`, `agents/`, `hooks/`. `COPILOT_HOME` moves it ([gh-dir], H).
- **Codex**, in `~/.codex/`: `config.toml` (settings, `mcp_servers`, hooks, trust, `tui.keymap`), `AGENTS.md`, `hooks.json`, `rules/`, `memories/`. `CODEX_HOME` (must exist), `CODEX_SQLITE_HOME` (cx:config-file/environment-variables, cx:config-file/config-reference, H).

## 2. Sign-ins, tokens, keys

- **Claude Code**: macOS Keychain, falling back to `.credentials.json` (0600) if refused, as over SSH; Linux and Windows use that file. Also `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, `apiKeyHelper`, `env`. No browser: paste-the-code login, or `claude setup-token` then `CLAUDE_CODE_OAUTH_TOKEN` (cc:authentication, H). `~/.claude.json` can hold MCP keys (cc:sandboxing, H).
- **Claude Desktop**: Linux uses GNOME Keyring or KDE Wallet; without one, sign-in is not saved (cc:desktop-linux, H). macOS/Windows: not documented. Sensitive extension fields: OS secure storage ([cd-ext], H). `env` in the MCP file is plain text ([mcp-org], H).
- **Cursor**: `CURSOR_API_KEY`, `--api-key`, `NO_OPEN_BROWSER=1`; Keychain or `auth.json` ([cur-pr], M). `mcp.json` can hold secrets in `env`, `envFile`, `auth.CLIENT_SECRET`, headers (gbw:mcp, H).
- **`grok`**: `grok login --device-auth`, `XAI_API_KEY`, or `model.api_key` in `config.toml` (gb:cli/reference, gb:settings, H).
- **Antigravity**: OS keyring, shared across surfaces. `agy login --no-browser`; `GEMINI_API_KEY` needs `modelProvider: "gemini"` (ag:install, H). `agy mcp add` writes `-e` keys and `-H` headers into `mcp_config.json` (ag:mcp, H).
- **Gemini CLI**: `GEMINI_API_KEY` or Vertex headless; OAuth in keychain (`gemini-cli-oauth`) or encrypted file; `google_accounts.json`, `mcp-oauth-tokens.json`, `.env` (gm:packages/core/src/config/storage.ts, H). `NO_BROWSER=true`: manual code flow (gm:packages/core/src/code_assist/oauth2.ts, H).
- **Copilot**: keychain service `copilot-cli`, else plain text in `~/.copilot/config.json`. `COPILOT_GITHUB_TOKEN`, `GH_TOKEN`, `GITHUB_TOKEN`, then `gh`. `copilot login --device-code` ([gh-auth], H).
- **Codex**: `auth.json` or OS store (`cli_auth_credentials_store`, `mcp_oauth_credentials_store`). No browser: `codex login --device-auth` (beta, must be enabled), `--with-api-key` on stdin, SSH port forward, or copying `auth.json` (cx:auth, H).

## 3. Keys that grant trust or remove prompts (must not travel)

- **Claude Code**: in `~/.claude.json`, `projects["<path>"].hasTrustDialogAccepted` (cc:permissions, H). Settings: `permissions.allow`, `permissions.additionalDirectories`, `permissions.defaultMode` (`acceptEdits`, `auto`, `bypassPermissions`, `dontAsk`), `skipDangerousModePermissionPrompt`, `enableAllProjectMcpServers`, `enabledMcpjsonServers`, `autoMode`, `sandbox.autoAllowBashIfSandboxed`, `sandbox.excludedCommands`, `sandbox.allowUnsandboxedCommands`, `sandbox.filesystem.*`, `sandbox.network.allowedDomains` (cc:settings-reference, cc:sandbox-reference, H).
- Run commands: `hooks`, `apiKeyHelper`, `statusLine`, `fileSuggestion`, `awsAuthRefresh`, `awsCredentialExport`, `gcpAuthRefresh`, `otelHeadersHelper` (cc:settings-reference, H).
- A skill's `allowed-tools` pre-approves tools (cc:skills, H); the shipped skill should omit it.
- **Claude Desktop**: "Allow bypass permissions mode" toggle (Settings > Code); mode remembered per folder (cc:desktop, H).
- **Cursor**: `permissions.json` `mcpAllowlist`, `terminalAllowlist`, `autoRun.*` (gbw:reference/permissions, H). `sandbox.json` `type` (incl. `insecure_none`), extra paths, `networkPolicy` (gbw:reference/sandbox, H). `security.workspace.trust.enabled` (off by default), `.cursor/.workspace-trusted` (gbw:agent/security, H). Legacy CLI `approvalMode` (`unrestricted`), `permissions.allow`, `sandbox.*` ([cli-3p], M).
- **`grok`**: `[ui] permission_mode = "always-approve"`, legacy `yolo = true`, `approval_mode` (gb:features/permissions, H).
- **Antigravity**: `trustedWorkspaces`, `permissions`, `toolPermission` (`always-proceed`), `agentMode`, `allowNonWorkspaceAccess`, `artifactReviewPolicy`, `enableTerminalSandbox`; App preset "Turbo". The App keeps its own rules, file not documented (ag:cli/reference, ag:permissions, H).
- **Gemini CLI**: `trustedFolders.json`, `security.folderTrust.enabled`, `GEMINI_CLI_TRUST_WORKSPACE`, `tools.allowed`, `mcpServers.<name>.trust`, `general.defaultApprovalMode`, `security.enablePermanentToolApproval`, `security.autoAddToPolicyByDefault`, `policyPaths`, `tools.sandbox*`, `policies/*.toml` (gm:docs/reference/configuration.md, gm:docs/reference/policy-engine.md, H).
- **VS Code / Copilot**: `chat.tools.terminal.autoApprove`, `chat.tools.terminal.enableAutoApprove`, `chat.tools.terminal.ignoreDefaultAutoApproveRules`, `chat.tools.edits.autoApprove`, `chat.tools.global.autoApprove`, `chat.tools.urls.autoApprove`, `chat.tools.eligibleForAutoApproval`, `chat.defaultConfiguration`, `chat.permissions.default` (vs:agents/reference/ai-settings, H); `security.workspace.trust.*` (vs:editing/workspaces/workspace-trust, H). In `~/.copilot`: `trustedFolders`, `permissions-config.json`, `allowedUrls`, `sandbox.*`; flags `--allow-all`, `--yolo` ([gh-dir], H).
- **Codex**: `projects.<path>.trust_level`, `approval_policy` (`never`), `sandbox_mode` (`danger-full-access`), `default_permissions`, `permissions.<name>`, `approvals_reviewer`, `sandbox_workspace_write.*`, `mcp_servers.<id>.default_tools_approval_mode` (cx:config-file/config-reference, H); `rules/*.rules`, recorded hook trust (cx:agent-configuration/rules, cx:hooks, H).

## 4. Absolute paths and machine state

- Claude: `~/.claude.json`, `projects/<encoded path>/`, `history.jsonl`, `plugins/` (cc:claude-directory, H). Desktop MCP paths are absolute ([mcp-org], H).
- Cursor: MCP and hook commands; `${userHome}`, `${env:NAME}` make `mcp.json` portable (gbw:mcp, H).
- Antigravity: `trustedWorkspaces`; `skills.json`, `plugins.json`, `rules.json` may list absolute paths (ag:customization-discovery, H).
- Gemini: `trustedFolders.json`, `tmp/<project hash>/`, `installation_id` (section 2 source, H).
- Copilot: `session-state/`, per-path `permissions-config.json` ([gh-dir], H).
- Codex: `projects.<path>` in `config.toml`, `history.jsonl`, SQLite (cx:config-file/config-advanced, H).

## 5. Vendor sync

- **Claude**: account skills and plugins only download, into `skills/synced/`, `plugins/synced/`. No `settings.json` sync documented (cc:skills, H).
- **Cursor**: skill sync for cloud agents moves `~/.cursor/skills` to synced storage, not `~/.agents/skills` (gbw:skills, H). Profiles export/import settings and keybindings (gbw:configuration/migrations/vscode, H).
- **VS Code Settings Sync**: settings (not `machine` scope), keybindings, snippets, tasks, MCP servers, extensions, prompts, UI state. `~/.copilot` not listed; whether it carries `chat.tools.*` is unchecked (vs:configure/settings-sync, H).
- Antigravity, Gemini CLI, Codex: none found.

## 6. Agent Skills (agentskills.io)

Folders: first table. The format is read by Claude Code (cc:skills), Cursor and `grok` (gbw:skills), Antigravity (ag:skills), Gemini CLI (gm:docs/cli/skills.md), Copilot ([gh-skills]) and Codex (cx:build-skills), all H. Desktop Chat: not checked.

- Claude Code docs name no `~/.agents/skills` (cc:skills, H). Cursor also reads `~/.claude/skills`, `~/.codex/skills` (gbw:skills, H). Clashes: Antigravity's `config/skills` wins (ag:skills, H); Gemini's `.agents` wins (gm:docs/cli/skills.md, H).
- **All at once** (inference): `~/.agents/skills/<name>/` plus `~/.claude/skills/<name>/` covers every local agent here; Desktop Chat needs an account skill. `.agents/skills` is convention, not spec ([as-impl], H).
- Format: `SKILL.md`; `name` of up to 64 lowercase letters, digits, hyphens, equal to the folder name ([as-spec], H).
- Installer: `npx skills add <source> -g` (Node 22.20+), `--copy` for copies; telemetry unless `DO_NOT_TRACK=1` ([sk-cli], H).

## 7. Shell for agent commands

- **Claude Code**: Windows: Git Bash if Git for Windows is present, plus a PowerShell tool; else PowerShell. `CLAUDE_CODE_GIT_BASH_PATH` (other bash builds: undocumented), `CLAUDE_CODE_USE_POWERSHELL_TOOL`. macOS/Linux: `CLAUDE_CODE_SHELL`, else `$SHELL` if bash or zsh. Non-interactive, sources `~/.zshrc` or `~/.bashrc`; no login shell described (cc:tools-reference, cc:env-vars, H). Hooks: `sh`, Git Bash or PowerShell (cc:hooks, H).
- Desktop Code tab skips PowerShell profiles; `!` uses a login shell on macOS/Linux, PowerShell on Windows (cc:desktop, H).
- **Cursor**: your terminal; `CURSOR_AGENT` marks agent shells; shell and login mode not documented (gbw:agent/tools/terminal, H). Windows hooks: PowerShell (gbw:hooks, H).
- **Antigravity**: Windows CLI uses `pwsh`, else PowerShell 5.1 (ag:changelog, H). macOS and override: not documented. Hooks: `sh`; `cmd.exe` on Windows (ag:hooks, H).
- **Gemini CLI**: `powershell.exe -NoProfile -Command` on Windows, else `bash -c`; non-login (gm:docs/tools/shell.md, H).
- **Copilot**: `bash`/`powershell` tools; prefers `pwsh`, `-NoProfile -NoLogo`; `bashEnv` off ([gh-dir], vs:agents/run/tools, H). `chat.tools.terminal.terminalProfile.<platform>` sets the chat profile (vs:agents/reference/ai-settings, H).
- **Codex**: PowerShell on native Windows (cx:windows/windows-sandbox, H); `allow_login_shell` defaults true; `shell_environment_policy.experimental_use_profile` (cx:config-file/config-reference, H). macOS: not documented.

## 8. Stopping file reads, and admitted limits

- **Claude Code**: `Read(...)` deny rules; `permissions.blockReadsOutsideWorkingDirectories`. A program opening files itself escapes; `.claudeignore` does nothing (cc:permissions, H). The sandbox (not native Windows) reads most files by default and is not "a security boundary"; hooks and local MCP servers run outside (cc:sandboxing, H).
- Desktop Chat: MCP servers run as you ([mcp-org], H).
- **Cursor**: `.cursorignore` is editor-only; terminal and MCP are not blocked, protection not guaranteed (gbw:reference/ignore-file, H). Run modes are not a security boundary (gbw:agent/security/run-modes, H).
- **Antigravity**: `read_file(/abs/path)` deny; sandbox (Windows needs 11 24H2+) blocks `~/.ssh`, `.env`; a command can ask to run outside (ag:permissions, ag:sandbox, H).
- **Gemini CLI**: `.geminiignore` covers only tools honouring it (gm:docs/cli/gemini-ignore.md, H). Default macOS sandbox allows broad reads; `strict-*` restricts (gm:docs/cli/sandbox.md, H).
- **Copilot**: sandbox off by default, experimental on Windows; `deniedPaths` (vs:agents/run/agent-sandboxing, H). Content exclusion (business plans) is no filesystem boundary (gh:concepts/context/content-exclusion, H).
- **Codex**: permission profiles (beta) deny globs (cx:permissions, H), not on the `unelevated` Windows sandbox (cx:windows/windows-sandbox, H). Default modes read accessible files (cx:agent-approvals-security, H).

## May travel, must not travel

My advice. "Filter" = copy named keys only. Keychain entries never travel.

| File | May travel | Must not travel |
|---|---|---|
| `~/.claude/CLAUDE.md`, `rules/`, `skills/`, `agents/`, `commands/`, `output-styles/`, `keybindings.json` | yes, after path and `allowed-tools` review | `skills/synced/`, `plugins/` |
| `~/.claude/settings.json` | filter: `model`, `outputStyle`, display keys | section 3 keys, command-running keys, `env`, `autoMemoryDirectory` |
| `~/.claude.json`, `.credentials.json`, `projects/`, `history.jsonl` | no | whole |
| `claude_desktop_config.json` | rebuild `mcpServers` per machine | `env` values, paths |
| Cursor `User/settings.json`, `keybindings.json` | filter | `security.workspace.trust.*`, paths |
| `~/.cursor/mcp.json` | filter, using `${env:…}` | literal secrets |
| `~/.cursor/permissions.json`, `sandbox.json`, `cli-config.json`, `auth.json`, `hooks.json` | no | whole |
| `~/.grok/config.toml` | filter | `model.api_key`, `permission_mode`, `yolo` |
| `~/.gemini/AGENTS.md`, `GEMINI.md`, `config/rules/`, `config/skills/` | yes | — |
| `.gemini/config/mcp_config.json` | filter | headers, `env` |
| `.gemini/antigravity-cli/settings.json`, `.gemini/settings.json` | filter | section 3 keys, `mcpServers.*.env`, `hooks` |
| `.gemini/config/hooks.json`, `trustedFolders.json`, `policies/`, `.env`, `oauth_creds.json`, `*-tokens.json` | no | whole |
| VS Code `User/settings.json` | filter; Settings Sync only with those in `settingsSync.ignoredSettings` | `chat.tools.*`, `chat.permissions.default`, `chat.defaultConfiguration`, `security.workspace.trust.*`, paths |
| `~/.copilot/copilot-instructions.md`, `instructions/`, `skills/`, `agents/` | yes | — |
| `~/.copilot/settings.json`, `mcp-config.json` | filter | `allowedUrls`, `sandbox.*`, keys, headers |
| `~/.copilot/config.json`, `permissions-config.json`, `session-state/` | no | whole |
| `~/.codex/AGENTS.md`, `memories/` | yes, review for paths | — |
| `~/.codex/config.toml` | filter | `projects.*`, `approval_policy`, `sandbox_mode`, permissions, `mcp_servers.*.env` |
| `~/.codex/auth.json`, `rules/`, `hooks.json`, `history.jsonl`, SQLite | no | whole |

## Traps

- Claude Desktop (Windows MSIX) may read a redirected file under `%LOCALAPPDATA%\Packages\Claude_pzs8sxrjxfjjc\` while "Edit Config" opens the `%APPDATA%` one ([cd-msix], M). Test which. Third-party mode's sealed secrets cannot move ([cd-3p], H).
- Cursor skill sync empties local `~/.cursor/skills`. Install to `~/.agents/skills`.
- Token variables override stored sign-ins (`ANTHROPIC_API_KEY`, `GH_TOKEN`).
- `~/.claude.json`, `config.toml`, `~/.copilot/config.json` mix preferences and trust.
- The login shell is not the agent's shell. Inference, untested: with macOS login shell `/bin/bash` (3.2), Claude Code picks 3.2, and a `.bash_profile` hand-off to newer bash does not run in non-login shells. Set `CLAUDE_CODE_SHELL`; check `$BASH_VERSION` inside each agent.
- Antigravity docs disagree on the sandbox default (ag:cli/reference, ag:sandbox, H).

## Open questions

- Cursor: editor settings paths, sign-in store, shell, login mode; legacy CLI facts are M only; `grok` token store.
- Antigravity: App/IDE settings and permission files, macOS agent shell, folder variable.
- Claude Desktop: macOS/Windows sign-in store; current MSIX behaviour; Chat skill format.
- Codex macOS shell; scope of `terminalProfile`.
- Windows symlinked skills: untested; copy.
- Cursor rename: Nov 30 or Dec 7, 2026?

Effort: 8 searches, 6 WebFetch, ~300 curl requests.

## Sources

| Prefix | URL (page replaces `*`) |
|---|---|
| `cc` | https://code.claude.com/docs/en/*.md |
| `gbw` | https://docs.grok.com/build/agents-window/*.md |
| `gb` | https://docs.grok.com/build/*.md |
| `ag` | https://antigravity.google/docs/*.md |
| `gm` | https://github.com/google-gemini/gemini-cli/blob/main/* |
| `vs` | https://code.visualstudio.com/docs/*.md |
| `gh` | https://docs.github.com/en/copilot/* |
| `cx` | https://learn.chatgpt.com/docs/*.md |

[mcp-org]: https://modelcontextprotocol.io/docs/develop/connect-local-servers
[cd-3p]: https://claude.com/docs/third-party/claude-desktop/data-storage.md
[cd-ext]: https://support.claude.com/en/articles/10949351-getting-started-with-local-mcp-servers-on-claude-desktop
[cd-msix]: https://github.com/anthropics/claude-code/issues/26073
[cur-log]: https://cursor.com/changelog
[cur-pr]: https://github.com/goondocks-co/myco/pull/1425
[cur-paths]: https://github.com/netlevc/cursor-settings-sync
[cli-3p]: https://continuumcode.ai/guides/cursor-cli/
[gh-dir]: https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-config-dir-reference
[gh-auth]: https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/authenticate-copilot-cli
[gh-skills]: https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills
[as-spec]: https://agentskills.io/specification.md
[as-impl]: https://agentskills.io/client-implementation/adding-skills-support.md
[sk-cli]: https://github.com/vercel-labs/skills
