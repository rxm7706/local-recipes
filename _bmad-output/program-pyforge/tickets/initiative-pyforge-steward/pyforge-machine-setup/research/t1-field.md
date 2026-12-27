# T1 the field: tools that set up a computer — digest

Read on 2026-12-27. Nothing was installed or run, so every claim is about what the documentation says, not about observed behaviour.

**Confidence marks.** *high* = I fetched the primary page (or the project's own documentation source or package registry entry). *medium* = a secondary page, a search summary, or another project's comparison table. *low* = title only.

**Verdict in one line.** Do not build the product as described. `mise bootstrap` with `mise dotfiles` documents most of it on all three systems, and mise is on conda-forge, so `pixi` can install it. What is left is a configuration template, a small checker and an agent skill.

## The field

Marks: **Y** documented · **Y*** partly · **N** not among the features on the pages read · **?** not checked. In column a, N can mean that a tool installs programs on one or two of the three systems only.

Columns: **a** installs programs on the three systems natively · **b** writes settings files · **c** merges into an existing file · **d** merges JSON by key · **e** carries secrets encrypted · **f** check without writing, with an exit code · **g** preview · **h** per-system rules · **i** runs before any clone · **j** names missing sign-ins · **k** keeps security/trust settings out · **l** agent skill or agent limits.

| Tool | Licence, latest release | Does / does not | a | b | c | d | e | f | g | h | i | j | k | l | Sources |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **mise** (`bootstrap`, `dotfiles`) | MIT, 2026.12.19 (2026-12-26) | Packages, tools, dotfiles, git settings, shell files, services, repositories. Not one archive; no list of agent trust keys | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y* | Y* | Y* | 1–12 high |
| **chezmoi** | MIT, 2.75.0 (2026-12-09) | Best-documented file manager; packages only through scripts you write | Y* | Y | Y | Y | Y | Y | Y | Y | Y | N | Y* | N | 13–19 high |
| **yadm** | GPL-3.0, 3.5.0 (2025-03-03) | Git over the home folder; the one established tool with **a single encrypted archive**. Its install page names no Windows, though chezmoi's table says it runs there | Y* | Y | Y* | N | Y | ? | Y* | Y | N | N | ? | N | 20 high; 13 medium |
| **dotbot** | MIT, 1.24.0 (2025-11-29) | Links files; packages through plugins; needs Python | Y* | Y | N | N | N | N | Y | Y | N | N | N | N | 21 high |
| **GNU Stow** | GPL-3.0, 2.4.1 (2024-09-08) | Symbolic links only | N | Y* | N | N | N | N | Y | N | N | N | N | N | 22 high (manual page source) |
| **mackup** | GPL-3.0, 0.12.0 (2026-12-19) | Copies known applications' settings to a synced folder; macOS and Linux | N | Y | N | N | N | N | N | N | N | N | N | N | 23 high |
| **Home Manager**, **nix-darwin** | MIT, branch 26.11 | Strongest declarative model. Existing files stop the run. Modules for Claude Code and Codex exist. No native Windows; nix-darwin needs Apple silicon | N | Y | N | ? | ? | ? | ? | Y | N | N | ? | N | 24 high; Nix on Windows medium |
| **devbox** | Apache-2.0, 0.23.2 (2026-12-22) | Project shells on Nix; Windows only through WSL2 | N | N | N | N | ? | N | N | N | N | N | N | ? | 25 high |
| **Flox** | GPL-2.0, 1.21.1 (2026-12-16) | Nix environments; WSL2 marked experimental | N | N | N | N | ? | N | N | N | N | N | N | ? | 26 high |
| **`pixi global`** | BSD-3, 0.87.0 (2026-12-14) | A shareable manifest and `sync`; conda packages only; no status or dry-run listed | Y* | N | N | N | N | N | N | Y* | Y | N | N | N | 27 high |
| **Homebrew Bundle** | BSD-2, 7.0.22 (2026-12-21) | Packages and editor extensions; WinGet only from WSL | N | N | N | N | N | Y | Y* | Y | N | N | N | N | 28 high |
| **`winget configure`** | MIT, 1.30.320 (2026-12-08) | Packages and settings through DSC; `test`, `show`, `export`; Windows only | N | Y* | ? | ? | ? | Y* | Y* | Y* | Y | N | N | N | 29 high |
| **DSC v3** | MIT, 3.3.0 (2026-09-17) | get/test/set engine for the three systems; you supply the resources | ? | Y* | ? | ? | ? | Y* | ? | ? | Y | N | N | N | 30 high |
| **Ansible** | GPL (not re-checked), core 2.22.1 (2026-11-30) | Windows can be a target, not a control node; WSL is not a supported route | N | ? | ? | ? | ? | ? | ? | ? | N | N | N | N | 31 high (Windows page only) |
| **Boxstarter** / Chocolatey | Apache-2.0, 3.0.3 (2023-10-06) / 2.8.0 (2026-12-07) | Windows installs that survive reboots; no settings or secrets on the page | N | N | N | N | N | N | N | N | Y | N | N | N | 32 high |
| **Dev containers**, **Codespaces dotfiles** | open spec / GitHub service | Set up a container or a new codespace, not the host; dotfiles run a script | N | Y* | N | N | ? | N | N | N | N | N | ? | ? | 33 high |
| **VS Code Settings Sync** | Microsoft service | Settings, extensions, user MCP servers, prompts; leaves out machine-scoped and ignored settings; needs an account | N | Y* | Y* | Y* | ? | N | N | Y* | Y | N | Y* | N | 34 high |
| **bak** | MIT, 2.1.0 (2026-12-26); 3 stars | History and `age`-encrypted bundles for agent settings, three systems; sign-in files off by default; its MCP server redacts credentials | N | Y | ? | ? | Y | ? | Y | ? | Y | N | Y* | Y* | 35 high (README) |
| **agentsync** (spxrogers) | MIT, 0.17.2 (2026-11-16); 45 stars | One source for 32 agents; `status --exit-code` gives 2 on drift; `age` vault | N | Y | Y | Y | Y | Y | Y | ? | ? | N | ? | ? | 36 high |
| **clync**, **claude-cfg** | MIT, 0.6.0 (2026-11-18) / 0.3.0 (2026-12-02) | Encrypted sync of Claude Code settings; claude-cfg never syncs credentials | N | Y | ? | ? | Y | ? | Y* | ? | ? | Y* | Y* | Y* | 37 high (README) |
| **machineconfig** | Apache-2.0, 8.92 (2026-04-12); 9 stars | **The same idea, already built:** apt, brew or winget, settings, zipped and encrypted items through a cloud store, an agent skill | Y | Y | ? | ? | Y | ? | ? | Y | Y | N | ? | Y | 38 high (part of docs) |
| **Comtrya**, **dotter**, **dotling** | MIT / Unlicense / MIT or Apache; 0.13.0 (2026-11-30), 0.13.5 (2026-07-13), 0.9.0 (2026-06-06) | Small; Windows builds. Comtrya installs packages, dotter templates files, dotling has a password vault | Y* | Y | ? | ? | Y* | ? | Y* | Y | Y | N | ? | N | 39 high (READMEs) |
| **blueprint**, **dacha**, **zenops** | MIT / none stated / MIT or Apache | New declarative tools; macOS and Linux only | N | Y | ? | ? | Y* | ? | Y | Y | Y | N | ? | N | 40 high (READMEs) |
| **os-doctor** | Apache-2.0, no release; 1 star | `doctor`, `doctor --fix`, `install` on the three systems; lists an auth-status check | Y | Y* | N | N | N | ? | N | Y | N | Y* | N | N | 41 high (README) |

Two entries change the picture and are easy to miss, because older comparisons do not have them:

- **mise bootstrap** left its experimental state in v2026.7.4 (2026-07-09), and the built-in WinGet manager arrived in v2026.9.3 (2026-09-08) [2, high]. Tables written before the autumn of 2026 are out of date on Windows.
- **Agent settings are now a named case in mise's own documentation.** Its merge page uses `~/.claude/settings.json` and `~/.codex/config.toml` as examples of files an application also rewrites [4, high].

## Could one tool do it all?

### 1. mise, installed by pixi (the best candidate)

conda-forge carries mise for `linux-64`, `osx-arm64` (2026.12.19) and `win-64` (2026.12.18), and also `age`, `git` and `gh` for all three [12, high]. So the path would be `pixi global install mise`, then `mise bootstrap --adopt <repository>`; mise offers to install Git when it is absent [1]. I put these two steps together from the two projects' pages and did not run them.

**It covers**
- *Programs.* apt, Homebrew formulae (without Homebrew itself), WinGet, Scoop, Chocolatey and conda packages. One file lists all systems; an entry whose manager is absent is skipped [3, 11].
- *Settings.* Whole files, marked blocks, single lines, and key-level merges in JSON, JSONC, TOML, YAML and INI. Keys absent from the source are left alone and are not reported as drift. Arrays are replaced whole. A `missing` mode only fills gaps [4].
- *Private files.* `age` encryption per tracked file to several public keys, kept in a private Git repository. A push stops if earlier plaintext, or a line that looks like a token, is in the history [5].
- *Check.* `mise bootstrap status --missing` exits 1 on any difference. `plan --detailed-exitcode` gives 0, 2 or 1, but leaves out dotfiles and tools. `mise dot diff` shows the change; `--dry-run` previews a run [1, 6].
- *Missing secrets.* `mise bootstrap secrets status` names each declared secret as available or missing, never its value [7].
- *Agents.* A skill is compiled into the program, and each command declares whether it reads, writes or destroys [8, 9].

**It lacks**
- *One archive.* Files are encrypted one by one in Git, and file names stay readable [5].
- *A way to carry the first key.* A new computer needs both Git access and a matching private key, brought separately. mise does not prompt for an SSH key's passphrase [5].
- *Sign-ins.* It names missing secret inputs, not a missing `gh`, cloud or agent login. Its docs suggest putting `gh auth status` in your own task [1].
- *Trust settings.* The built-in filter works on credential-like file names; I found no list of agent permission keys [10].
- *A closed agent route.* Its MCP server can return environment values, secrets included; a safe mode blocks that [8].
- *A strictly passive check.* Status may render trusted templates, which can run commands [6].
- *Parts of Windows.* System files (`[bootstrap.files]`) are Linux and macOS only, `permissions` is ignored, WinGet packages cannot be removed, and PowerShell activation is a line you add yourself [3, 4, 11].

**A thin layer would add:** a starter `config.toml`; a checker for sign-ins and agent trust keys that runs from the `bootstrap` task; an agent skill plus deny rules on key paths; and, only if really wanted, export of the tracked private files to one `age` file.

### 2. chezmoi with `pixi global` and `age`

**It covers** templates per system, `modify_` scripts and templates that patch JSON, JSONC, TOML and YAML, whole-file encryption with `age` or gpg, more than a dozen password managers, `diff`, `status`, and `verify`, which returns 0 or 1. It warns, or can fail, when an added file holds a secret [14–19]. It is on conda-forge for all three systems. `pixi global sync` covers command-line programs from one manifest [27].

**It lacks** declarative packages: its own guide calls the script route a simulation of them, so `verify` tells you about files, not installed programs. Desktop programs need WinGet, Homebrew or apt lists you write. No sign-in check or official agent skill appeared in the pages or file list I read; several third-party chezmoi skills exist (medium).

**A thin layer would add** the package scripts, a combined check, the sign-in check and the skill. That is more than on top of mise, but chezmoi has the longer record.

### 3. machineconfig

It is close to the proposal in purpose: a cross-platform command that installs programs, places public or private settings, and backs up registered items zipped and encrypted [38]. It is also a warning. Its last release is from April 2026 and it has 9 stars. It needs `uv` first, and I found no drift check with an exit code in the pages I read.

## The strongest case against building

1. **The main tool already exists and moves faster than a small project can.** mise has 37,000 stars, a release dated 2026-12-26, and has covered most of this scope as a stable feature since July 2026. Anything built now would be compared with it from the first day.
2. **The `pixi`-only rule does not justify a product.** It is met by one command, because mise, chezmoi and `age` are conda-forge packages on all three systems.
3. **The hard parts are the parts others have already paid for:** merging JSONC without losing comments, WinGet and Homebrew differences, symbolic links on Windows, conflicts between two computers, key rotation, and cleaning a secret out of history. The mise pages on these run to well over 100 kilobytes.
4. **One encrypted archive is a weaker design than per-file encryption in Git** (my reasoning, not a source). It has no per-file history, no merge when two computers change, and every save replaces everything. Where one archive is wanted, yadm has it, and bak has it for agent settings.
5. **Carrying keys is the riskiest feature and the least needed.** Password-manager lookups (chezmoi) and fnox (mise's companion) avoid copying keys at all.
6. **"The agent may check but not read a key" cannot be promised by a skill.** A skill is an instruction. fnox's own documentation says its agent server is not isolation; it points to a proxy and a sandbox instead [42, high]. A product claim here would be overstated.
7. **Similar projects show little demand.** machineconfig, bak, dacha, blueprint and os-doctor have between 0 and 9 stars, and one encrypted agent-settings sync tool (chrisleekr/agentsync) is already archived (high, repository data). Stars are a weak measure, but nothing here points the other way.

**What speaks against this case.** mise's bootstrap has been stable for under six months and its Windows packages for under four. It releases on most days. One public repository that uses mise on the three systems still installs Homebrew, Git and mise by hand (high, README). A person who will not depend on one fast-moving project has a reason to choose chezmoi. That is still not a reason to write a new tool.

## What nobody does

On the pages I read, no tool:

- **names agent security and trust keys and refuses to carry them** (permission rules, default mode, hooks, approved MCP servers). The nearest are VS Code's machine-scoped and ignored settings, and mise's merge, where a key you do not list is never written. Claude Code keeps trust decisions in a separate file, `~/.claude.json`, so not carrying that file removes part of the problem [43, high];
- **joins a drift check with a list of missing sign-ins for general tools.** `chainctl develop doctor` does it for its own service: GitHub, Claude and Google logins, with a fix command and exit 1 when a required check fails [44, high]. os-doctor lists an auth-status check;
- **gives an agent the check and withholds the keys, for a whole computer.** bak redacts credentials and fnox limits secrets, each for its own part;
- **compares a computer with the `pixi global` manifest.** The command list has no status or check, and `sync` has no dry-run flag [27];
- **answers "is this computer ready to work on repository X"** across programs, settings, private files and sign-ins together.

These gaps are real but small. Each is a check, not an installer. The honest product, if there is one, is a read-only "ready for this repository?" checker that calls mise or chezmoi for everything else. The first and fourth gaps could also be offered to mise and pixi as feature requests.

## Open questions

- **Does the mise path work on a bare Windows 11 computer when mise comes from conda-forge?** Not tested: PATH, WinGet prompts, Git Bash and the scheduled-task watcher. This one trial decides more than further reading would.
- Does mise set a private access list on a decrypted key file on Windows? The pages say `permissions` is ignored there; I found nothing on tracked files.
- The exit codes of `winget configure test` and `yadm status`. The pages I read do not give them.
- mise documentation came from the main branch and may be slightly ahead of 2026.12.19.
- Ansible's merging, vault and check mode, and Home Manager's build preview and secrets, were not read. The missing native Windows support settled both for this question.
- Native Nix on Windows: search results show work in progress and no official release (medium).
- Cursor's and other editors' own account sync was not checked.
- Agent-tool claims come from their own READMEs. No independent review was found.
- **Counts:** 9 web searches; 20 page fetches (16 answered, one of them only a redirect page; 4 failed: one 404, one name that does not exist, two rate limits on the Stow manual); about 110 documentation files by direct download, of which about 40 from mise and 24 from chezmoi; about 70 registry and repository lookups for versions, dates and licences. Long mise pages (history, reference, sync, security) were searched by term, not read in full.

### Sources

mise: 1 `mise.jdx.dev/bootstrap.html`, `/bootstrap/from-repository.html` · 2 release notes v2026.7.4 and v2026.9.3 on GitHub · 3 `/bootstrap/packages/`, `/bootstrap/packages/winget.html`, `/bootstrap/files.html` · 4 `/dotfiles/edits.html` · 5 `/dotfiles/encryption.html` · 6 `/cli/bootstrap/status.html`, `/cli/bootstrap/plan.html`, `/cli/dotfiles/status.html` · 7 `/bootstrap/secrets.html` · 8 `/mcp.html` · 9 `/agents/skill.html` · 10 `/dotfiles/reference.html` · 11 `/bootstrap/packages/brew.html`, `/dev-tools/backends/conda.html`, `/bootstrap/shell.html` · 12 `api.anaconda.org/package/conda-forge/{mise,chezmoi,age,git,gh}`

chezmoi (`chezmoi.io`): 13 `/comparison-table/` · 14 `/user-guide/manage-different-types-of-file/` · 15 `/reference/commands/verify/` and `/status/` · 16 `/user-guide/encryption/age/` · 17 `/user-guide/advanced/install-packages-declaratively/` · 18 `/reference/commands/add/` · 19 `/user-guide/machines/windows/`

Others: 20 `yadm.io/docs/encryption`, `/overview`, `/install` · 21 `github.com/anishathalye/dotbot` · 22 `git.savannah.gnu.org/cgit/stow.git`, `ftp.gnu.org/gnu/stow/` · 23 `github.com/lra/mackup` · 24 `github.com/nix-community/home-manager`, `github.com/nix-darwin/nix-darwin` · 25 `jetify.com/docs/devbox/installing-devbox` · 26 `flox.dev/docs/install-flox/install/` · 27 pixi docs, `global_tools/manifest`, `reference/cli/pixi/global` · 28 `docs.brew.sh/Brew-Bundle-and-Brewfile` · 29 `learn.microsoft.com/windows/package-manager/winget/configure` · 30 `learn.microsoft.com/powershell/dsc/overview` (3.0) · 31 `docs.ansible.com/projects/ansible/latest/os_guide/intro_windows.html` · 32 `boxstarter.org`, `github.com/chocolatey-community/boxstarter` · 33 `containers.dev/implementors/spec/`, `docs.github.com/codespaces` (personalizing) · 34 `code.visualstudio.com/docs/configure/settings-sync` · 35 `github.com/danielxxomg/bak-cli` · 36 `github.com/spxrogers/agentsync` · 37 `github.com/Saturate/clync`, `pypi.org/project/claude-cfg` · 38 `github.com/thisismygitrepo/machineconfig` · 39 `github.com/comtrya/comtrya`, `github.com/SuperCuber/dotter`, `github.com/auricvex/dotling` · 40 `github.com/elpic/blueprint`, `github.com/eabrouwer3/dacha`, `github.com/bjorn-ove/zenops` · 41 `github.com/omarss/os-doctor` · 42 `github.com/jdx/fnox`, `docs/guide/mcp.md` · 43 `code.claude.com/docs/en/settings` · 44 `chainguard.dev/docs`, `chainctl develop doctor`
