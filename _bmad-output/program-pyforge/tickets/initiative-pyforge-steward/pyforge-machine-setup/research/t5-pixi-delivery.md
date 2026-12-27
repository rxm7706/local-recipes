# T5 pixi as the one prerequisite — digest

Confidence: **high** = primary page or source read, or command run for this digest; **medium** = secondary source or inference; **low** = title only; **unverified** = background knowledge, not checked here. Dated 2026-12-27.

Trials used pixi 0.87.0 on Ubuntu x86_64, with `HOME`, `PIXI_HOME` and `PIXI_CACHE_DIR` in a scratch folder and a `file://` channel of demo packages built by rattler-build 0.82.0. "win-64 env" means an environment created with `-p win-64` on Linux: it shows file layout only. **Nothing was run on Windows or macOS.** Reproducers: `recipes/`, `env.sh`, `hostenv.py` beside this file.

## Short answer

- Deliver one `noarch: python` conda package on a public channel, with the bash scripts inside it. Start it with `pixi exec`, always pinned (`--spec 'NAME==X.Y.Z'`). (medium, judgement)
- Give it two noarch builds, `__unix` (depends on `bash`) and `__win` (depends on `m2-bash` or `git`). conda-forge has no `bash` for win-64. (high)
- Use a name that conda-forge does not have. A version pin can otherwise fall through to another channel (section 5). (high)
- Treat withdrawal as weak: an already-cached `pixi exec` environment keeps running the old build. (high)

## 1. Installing pixi

- Official ways: `curl -fsSL https://pixi.sh/install.sh | sh` (or `wget -qO-`), `powershell -ExecutionPolicy Bypass -c "irm -useb https://pixi.sh/install.ps1 | iex"`, MSI, `brew install pixi`, `winget install prefix-dev.pixi`, `scoop install main/pixi`, release archive, cargo from git. https://pixi.prefix.dev/latest/installation/ (high)
- conda-forge also ships `pixi` 0.87.0 for all three platforms, but that needs a conda tool first. https://api.anaconda.org/package/conda-forge/pixi (high)
- Pinning: `PIXI_VERSION=v0.87.0`. Other variables: `PIXI_HOME`, `PIXI_BIN_DIR` (sh only), `PIXI_NO_PATH_UPDATE`, `PIXI_DOWNLOAD_URL`, `PIXI_REPOURL`, `NETRC`, `PIXI_NO_TELEMETRY` / `DO_NOT_TRACK`. Same page and the scripts. (high)
- The sh script appends one `PATH` line to the file chosen by `$SHELL`: `~/.bashrc`, `~/.zshrc`, `config.fish` or `.tcshrc`. It never writes `.bash_profile`, and it does not save a custom `PIXI_HOME`. https://pixi.sh/install.sh (high)
- The PowerShell script prepends `%USERPROFILE%\.pixi\bin` to the user `PATH` in the registry and edits no profile. The documented `powershell -c` form runs a child process, so the calling window needs a restart. https://pixi.sh/install.ps1 (high; restart need medium)
- winget 0.87.0 installs the MSI per user into `%LocalAppData%\pixi\bin`, a **different folder** from the script's, and records an installer SHA-256. https://raw.githubusercontent.com/microsoft/winget-pkgs/master/manifests/p/prefix-dev/pixi/0.87.0/prefix-dev.pixi.installer.yaml (high)
- brew's stable formula is 0.87.0 with arm64 bottles. https://formulae.brew.sh/api/formula/pixi.json (high)
- Integrity: releases carry `.sha256` files, `sha256.sum` and a GitHub release attestation (in-toto `release/v0.2`, 31 subjects, including both install scripts, archives and MSIs). `curl https://api.github.com/repos/prefix-dev/pixi/attestations/sha256:<digest>` (high). The install scripts verify no checksum or signature (high, read). The install and security docs do not mention release verification (high).
- To verify by hand: download from the release, then `gh release verify-asset v0.87.0 FILE -R prefix-dev/pixi`. Command not run here, and it needs `gh`, which a bare computer lacks. https://cli.github.com/manual/gh_release_verify-asset (high for syntax)
- **The script at `pixi.sh/install.sh` was not the released one**: SHA-256 `d971b563…` served, `1e9b121b…` in the v0.87.0 release, with real differences in curl and wget handling. `install.ps1` matched. To pin the installer, fetch `.../releases/download/v0.87.0/install.sh`. (high, `sha256sum` and `diff`)
- Update: `pixi self-update [--version X] [--from-url URL] [--dry-run]`; package-manager installs update through the manager. `pixi self-update --help`; install page. (high)
- Uninstall: `pixi clean cache`, delete `~/.pixi`, remove the `PATH` line. The cache is outside `~/.pixi`. Install page. (high)
- Proxy: `https_proxy` wins over `[proxy-config]`. Mirrors: `[mirrors]` maps a channel URL to replacements. https://pixi.prefix.dev/latest/reference/pixi_configuration/ (high)
- TLS: standalone (rustls) binaries default to bundled Mozilla roots. Behind a TLS-inspecting proxy set `PIXI_TLS_ROOT_CERTS=system` or `tls-root-certs = "system"`. Same page. (high)

## 2. Running a package once

- `pixi exec -c CHANNEL -c conda-forge --spec 'NAME==X' COMMAND ARGS`. Without `--spec` the package name is guessed from the command. Any `-c` replaces the conda-forge default. `--with` adds packages. `pixi exec --help` (high)
- Environments are cached in `$PIXI_CACHE_DIR/cached-envs-v0/` and **reused without looking for newer releases**. After publishing 2.0.0, an unpinned run still ran 1.0.0. A cached environment also ran with the channel removed. `--force-reinstall` or `pixi clean cache --exec` refreshes. (high, run)
- `--offline` works for a cached environment, and could also build a new one from cached packages and repodata. (high, run)
- Exit code: the child's code passes through (7 gave 7; SIGTERM gave 143). pixi's own failures, such as no solution or command not found, exit 1. (high, run)
- Terminal: piped stdin arrives; under a pseudo-terminal all three streams stay TTYs; first-run progress does not touch stdout. (high, run)
- Entry point: the environment's folders are prepended to `PATH` and the command is looked up there. **If the package lacks it, a same-named program on the system runs instead**, with no warning. A script that existed only on `PATH` ran this way. (high, run on Linux)
- Child variables added: `CONDA_PREFIX`, `CONDA_SHLVL`, `PIXI_ENVIRONMENT_NAME=temp:…`, longer `PATH`. Package `activate.d` scripts run. (high, run)
- `pixi global install` persists an environment and puts launchers on `PATH` (section 3). Better for repeated use; `exec` better for a one-shot bootstrap. (medium, judgement)
- Personal channels: prefix.dev public channels need no authentication (https://pixi.prefix.dev/latest/deployment/prefix/, high); anaconda.org public packages need no account (https://www.anaconda.com/docs/tools/anaconda-org/faq, high). `pixi search` with a fresh home read an organisation channel on each host with no token (high, run). No user channel was tried.
- PyPI: `pixi exec` and `pixi global install` have no PyPI option (`--help`, high). This works with no system Python used: `pixi exec --spec uv uvx --from 'PKG==X' CMD`, with uv downloading its own CPython (high, run with `UV_PYTHON_PREFERENCE=only-managed`). That download comes from outside conda channels and needs its own proxy or mirror setting (unverified).
- `uvx` also reuses its cached version until asked for `@latest` or the cache is pruned. https://docs.astral.sh/uv/concepts/tools/ (high)
- `pipx run` can be reached the same way through conda-forge `pipx`; not tried. (unverified)

## 3. `pixi global`

- Manifest: first found of `$PIXI_HOME/manifests/pixi-global.toml`, `~/.pixi/manifests/…`, then `$XDG_CONFIG_HOME/pixi/manifests/…` and `~/.config/pixi/manifests/…` (Linux), `~/Library/Application Support/pixi/…` (macOS) or `%APPDATA%\pixi\…` (Windows). https://pixi.prefix.dev/latest/global_tools/manifest/ (high)
- Schema: `version = 1`; `[envs.NAME]` with `channels`, `dependencies`, `exposed`, optional `platform`, `shortcuts`; top-level `exclude-newer`. Same page. (high)
- **`pixi global sync` removes pixi-installed environments that the manifest does not list**, with their launchers. It left a hand-made folder under `envs/` and an unrelated script in `bin/`. The docs page does not say this. (high, run: `(removed)   jq`)
- To add without taking over: run `pixi global install PKG` (or `add -e ENV`). It appended a table and kept the existing environment and a hand-written comment. Never ship or overwrite the manifest file. (high, run)
- `sync` does not upgrade; `pixi global update` does. (high, run)
- **`install` silently replaced a hand-written file of the same name in `$PIXI_HOME/bin`.** Two environments exposing one name is an error. (high, run)
- Exposing: `--expose alias=executable`; a nested path such as `dotnet\dotnet` is allowed. Manifest docs. (high)
- Launchers ("trampolines") are one small binary, hard-linked per name, plus a JSON file with the executable, `PATH` addition and `CONDA_PREFIX`/`CONDA_SHLVL`. They run without activation. https://pixi.prefix.dev/latest/global_tools/trampolines/ ; JSON read (high)
- `PATH`: the global commands wrote no shell file; only the pixi installer's `bin` entry is needed (high, run). `PIXI_BASE_PATH` controls the base `PATH` (trampoline page, high).
- Completions are installed on Linux and macOS under `$PIXI_HOME/completions` and must be sourced by the user. GUI packages may add shortcuts. https://pixi.prefix.dev/latest/global_tools/introduction/ (high)
- Pins: unpinned installs record `"*"`. An exact `==` pin survived `global update`. No lock file appeared, so transitive dependencies are not frozen; `exclude-newer` gives a date cutoff. (high, run and `--help`)
- Windows: conda-forge `git` (win-64) has no dependencies and carries `Library\bin\{git,bash,sh}.exe`, `Library\usr\bin\{bash,sh,ssh,ssh-keygen,gpg}.exe` and `Library\git-bash.exe`. (high, win-64 env)
- `m2-bash` is a noarch MSYS2 repack with `Library\usr\bin\bash.exe`. **Installed beside `git`, its `bash.exe` and `sh.exe` were moved to `__clobbers__/`.** Depend on one of the two, not both. (high, win-64 env)
- Installing `git` for win-64 warned that its shortcut file could not be parsed. Which names Windows exposes by default was not observable from Linux. (high for the warning)

## 4. conda-forge today

Read from `https://api.anaconda.org/package/conda-forge/<name>` and `pixi search <name> --platform <p>` (high).

| name | newest | linux-64 | osx-arm64 | win-64 | note |
|---|---|---|---|---|---|
| bash | 5.3 | yes | yes | **no** | Windows: `m2-bash` |
| m2-bash | 5.3.20.2 | — | — | yes (noarch) | |
| git | 2.56.1 | yes | yes | yes | |
| gh | 2.108.0 | yes | yes | yes | |
| python | 3.15.3 | yes | yes | yes | |
| age | 1.4.0 | yes | yes | yes | |
| rage | 0.13.0 | yes | yes | yes | |
| go-sops | 3.13.3 | yes | yes | yes | package `sops` does not exist |
| chezmoi | 2.75.0 | yes | yes | yes | |
| mise | 2026.12.19 | yes | yes | 2026.12.18 | |
| coreutils | 9.13 | yes | yes | **no** | `m2-coreutils` 8.32.5 |
| gnupg | 2.5.24 | yes | yes | **no** | `m2-gnupg` 2.2.41.1 |
| jq | 1.8.2 | yes | yes | **no** | no `m2-jq` either |

## 5. Publishing

- Entry points: a `noarch: python` package became `bin/NAME` with the env's Python on Linux, and `Scripts\NAME.exe` plus `NAME-script.py` in a win-64 env. Declare them in `python.entry_points`. https://conda-forge.org/docs/how-to/advanced/noarch/ (high run; medium page)
- Executable bit: kept (0755) on a script inside `site-packages`, built on Linux. Build noarch on Linux. (high; Windows-build caveat unverified)
- **CRLF breaks the shebang** (`env: 'bash\r'`, exit 127). Force LF for `*.sh` in `.gitattributes`. (high, run)
- `noarch: generic` puts `bin/` scripts in `bin\` on Windows too, with no `.exe` or `.bat` wrapper. Start them as `bash <path>`. (high layout; Windows execution unverified)
- Per-OS dependencies in noarch: two builds whose run requirements include `__unix` or `__win`. The win-64 solve picked the `__win` one. (high, run)
- Bound Python: `python >=3.12` resolved to 3.15.3 at once. (high, run)
- Upload: `pixi upload anaconda --owner O [-c LABEL] pkg.conda`; `pixi upload prefix -c CHANNEL pkg.conda`; or `pixi publish --target-channel URL`. Both upload forms have `--force`, so a filename can be replaced. `--help` (high)
- prefix.dev trusted publishing: GitHub Actions, GitLab, Google Cloud; register owner, repository and workflow; grant `id-token: write`. https://pixi.prefix.dev/latest/deployment/prefix/ (high)
- anaconda.org: uploads use an API token. A search found no OIDC or attestation support. https://www.anaconda.com/blog/automate-conda-publishing-anaconda-github-actions (medium-low). Free accounts have 3 GB (FAQ above, high).
- Attestations: **CEP 27** (accepted) defines a Sigstore publish attestation but no way to distribute it. https://conda.org/learn/ceps/cep-0027 (high)
- `--generate-attestation` needs prefix.dev and trusted publishing (https://rattler-build.prefix.dev/dev/sigstore/, search summary, medium). Serving attestations from prefix.dev is still a proposal (conda/ceps PR 142). Verify with `gh attestation verify` or `cosign verify-blob`. pixi's security page describes checksum checks, not attestation checks, at install. https://pixi.prefix.dev/latest/security/ (high; "not at install" medium)
- Other CEPs: 36 (repodata, accepted per search, medium) and 16 (sharded repodata, low). No CEP for yanking was found (medium).
- Withdraw on prefix.dev: **yank** removes a build from fresh solves, even exact pins, and is reversible; **hide** only affects the web table; **delete** is permanent. Caches, lockfiles and direct URLs are not recalled. https://prefix.dev/docs/prefix/channels/lifecycle (high)
- Withdraw on anaconda.org: only `main` is searched by default, so `ana org move --from-label main --to-label broken OWNER/PKG/VERSION` hides a release (`broken` is only a naming habit). `ana org remove OWNER/PKG/VERSION` deletes. https://www.anaconda.com/docs/tools/anaconda-org/maintainer-guide/labels and …/hosted-packages (high)
- **Channel priority is not strict in `exec` and `global`.** With your channel first, an unpinned spec took your `jq` 0.0.1; `jq>=1` or `jq==1.8.2` silently took conda-forge's. Workspaces default to strict (https://pixi.prefix.dev/latest/advanced/channel_logic/). (high, run)
- Fixes: `--spec 'file://…::NAME==X'` stayed on the named channel in `exec`; in the global manifest use `{ version = "==X", channel = "URL" }`. `global install` rejected the `file://…::NAME` form. An HTTPS URL form was not tried. (high, run)
- User pin: `--spec 'NAME==X.Y.Z'` or manifest `NAME = "==X.Y.Z"`. It pins only that package; dependencies are solved when the environment is first made. (high; second part medium)

## 6. Python inside

- The child keeps the person's `PATH` behind the environment's. With only Python in the environment, `shutil.which("git")` found the system git. Add `git` or `bash` as dependencies and theirs shadow the person's. (high, run)
- On Windows the prepended folders are the prefix, `Library\mingw-w64\bin`, `Library\usr\bin`, `Library\bin`, `Scripts`, `bin`, so MSYS `find` and `sort` can shadow the Windows ones. https://raw.githubusercontent.com/conda/rattler/main/crates/rattler_shell/src/activation.rs (high; shadowing medium)
- `PYTHONPATH` is inherited and **shadowed the package's own module**. Unset it or guard the entry point; `python -I` also ignores user site-packages. `GIT_EXEC_PATH` is inherited too. (high run; `-I` unverified)
- Windows: a bare `"bash"` in `subprocess` searches System32 before `PATH`, so it can start the WSL launcher. Resolve with `shutil.which()` and pass the full path. https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-createprocessw ; https://docs.python.org/3/library/subprocess.html (high; WSL outcome medium)
- `pixi run` also sets `PIXI_WORKSPACE_*`, `PIXI_PROJECT_*`, `INIT_CWD`, `CONDA_DEFAULT_ENV`. https://pixi.prefix.dev/latest/reference/environment_variables/ (high). `pixi run --clean-env` does the opposite of what is wanted and does not work on Windows. https://pixi.prefix.dev/latest/reference/cli/pixi/run/ (high)
- Restore the system environment (tested on Linux, plain and nested; it cannot undo variables set by `activate.d`):

```python
import os, shutil, sys

def host_env():
    env = dict(os.environ)
    root = os.path.normcase(sys.prefix) + os.sep
    env["PATH"] = os.pathsep.join(
        p for p in env["PATH"].split(os.pathsep)
        if not (os.path.normcase(os.path.normpath(p)) + os.sep).startswith(root))
    level = env.get("CONDA_SHLVL", "0")
    outer = env.pop(f"CONDA_ENV_SHLVL_{level}_CONDA_PREFIX", None)
    for k in ("CONDA_PREFIX", "CONDA_SHLVL", "CONDA_DEFAULT_ENV",
              "CONDA_PROMPT_MODIFIER", "PIXI_ENVIRONMENT_NAME"):
        env.pop(k, None)
    if outer:
        env["CONDA_PREFIX"], env["CONDA_SHLVL"] = outer, str(int(level) - 1)
    return env
# git = shutil.which("git", path=host_env()["PATH"]) or shutil.which("git")
```

## Ways to deliver, compared

Bare-system contents (which of git, curl, bash ship with each OS) are unverified.

| | pixi exec, conda channel | pixi global install | PyPI via `pixi exec … uvx` | bash script via curl | git clone |
|---|---|---|---|---|---|
| Bare Ubuntu | yes | yes | yes | yes (curl or wget) | needs `pixi exec git` |
| Bare macOS | yes | yes | yes | yes (Apple bash 3.2) | needs `pixi exec git` |
| Bare Windows 11 | yes, with `__win` build | yes, with `__win` build | Python yes; bash must be added | no, needs PowerShell twin or `m2-bash` | needs `pixi exec git` |
| Sign-in | none if public | none if public | none if public | none if public URL | none if public repo |
| Version pin | `--spec 'N==X'` | `"==X"` in manifest | `--from 'N==X'` | tag or commit URL | tag or commit SHA |
| Integrity | channel SHA-256 over TLS; manual attestation | same | index hashes over TLS | none unless you check a hash | commit SHA; signed tag |
| Withdraw bad release | yank or relabel; cached envs keep it | yank; installed stays until update | PyPI yank; exact pin may still install; cache stays | replace or delete file | delete tag or revert; clones stay |
| Works offline | after first run | after install | after first run, `--offline` | only if saved | after clone |

Integrity cells for conda and PyPI are medium (inferred). PyPI yank: https://packaging.python.org/en/latest/specifications/file-yanking/ (high).

## Traps

1. Unpinned `pixi exec` never notices a new release once cached. (high)
2. A pin your channel cannot satisfy is taken from conda-forge. Deleting every build of a shared name would do the same. (high; second part medium)
3. A missing entry point runs a same-named system program. (high)
4. `global sync` with someone else's manifest deletes a person's tools. (high)
5. `global install` overwrites a same-named file in `$PIXI_HOME/bin`. (high)
6. CRLF scripts exit 127. (high)
7. Bare `bash` on Windows may be WSL; `git` plus `m2-bash` clobber each other. (medium; high)
8. `PYTHONPATH` can replace your modules. (high)
9. macOS: with `$SHELL` as bash the installer writes `~/.bashrc`, which a login shell does not read by itself. https://www.gnu.org/software/bash/manual/html_node/Bash-Startup-Files.html (page returned 429; local `man bash` read, high). That macOS Terminal opens login shells is unverified.
10. Right after install the current shell may not find `pixi`; a one-line bootstrap should call `~/.pixi/bin/pixi`. (high for the script's message)
11. A person's pixi `config.toml` (mirrors, default channels) changes what you get. `PIXI_NO_CONFIG=1` skips it, but also drops their proxy settings. (medium)
12. Script, MSI and winget installs live in different folders; two copies can coexist. (high folders; coexistence medium)

## Open questions

- Real Windows 11 and macOS runs: `.exe` launchers, Ctrl-C, how `pixi exec` resolves `.cmd`/`.bat`, default exposed names for `git` and `m2-bash`, long paths.
- Is non-strict priority in `exec`/`global` intended? Does an HTTPS `channel::name` work in `global install`?
- Does a yanked build disappear on `pixi global update` (downgrade) as expected? Not tried on a real channel.
- Upload, yank and trusted publishing were not exercised; no account was used.
- anaconda.org: repodata patching, OIDC and attestations for user channels.
- `pixi global install --git/--path` (source builds) and `pixi-pack` for offline bundles were not evaluated.
- Counts: 24 WebFetch calls (one redirect, one HTTP 429), 12 WebSearch calls, about 35 direct `curl` reads, plus pixi's own channel downloads.
