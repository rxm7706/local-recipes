# T2 shells, start-up files and system switches — digest

Marks: **H** = primary page, manual or source, or measured here; **M** = secondary or inference; **L** = title or search snippet only. The fetch tool paraphrases pages; re-read before quoting. **Measured** = Ubuntu 26.04.1, system bash 5.3.9 against a conda-forge bash **5.2.37** (not 5.3), throwaway home folder. Nothing ran on macOS or Windows. Date: 2026-12-27.

## 1. Ubuntu 24.04 / 26.04

Which files bash reads:

- Login shell: `/etc/profile`, then only the **first** of `~/.bash_profile`, `~/.bash_login`, `~/.profile`. `man bash`, INVOCATION. H, measured
- Interactive non-login: `/etc/bash.bashrc`, `~/.bashrc`. The first is a Debian compile option (`/usr/share/doc/bash/README.Debian.gz`). conda-forge bash does not read it. H, measured
- `bash -c`: only `$BASH_ENV`. `bash -lc`: the login files, and `~/.bashrc` only if they source it. H, measured
- If stdin is a network socket and the inherited `SHLVL` is unset or 0, `bash -c` sources `~/.bashrc`. Both did. `man bash`. H, measured
- ssh with a command: sshd runs the login shell with `-c` [sshd]. With `SSH_CLIENT` set, Ubuntu bash then sources `~/.bashrc`; conda-forge bash does not. H, measured
- OpenSSH on Linux uses socket pairs [ossh-conf], so the socket rule likely covers conda-forge bash over ssh anyway. M
- Started as `-bash` with `-c`: Ubuntu bash reads `~/.profile`; conda-forge bash reads nothing. H, measured

Ubuntu's stock files:

- `~/.bashrc` returns at once in a non-interactive shell (`/etc/skel/.bashrc`, lines 5-9). H
- `~/.profile` sources `.bashrc` first, **then** prepends `~/bin` and `~/.local/bin`. Those two end up ahead of anything `.bashrc` put first (`/etc/skel/.profile`). H
- `/etc/profile` sets no PATH; it runs `/etc/profile.d/*.sh`. The base PATH is in `/etc/environment`. H
- pixi's installer appends an `export PATH` line to the end of `~/.bashrc` when `$SHELL` is bash [pixi-sh] (H), which is behind the early return. M

Desktop, services, cron:

- 26.04 (GNOME 50), Wayland: `gnome-session` re-runs itself through `$SHELL` as a login shell (name starting `-`, then `-c`). Only if not the greeter and `$SHELL` is exactly listed in `/etc/shells`; otherwise it skips silently [gs50]. H
- 24.04 (GNOME 46): a script runs `$SHELL -l -c` under the same conditions [gs46]. H upstream, M for Ubuntu's build
- systemd user services read `~/.config/environment.d/*.conf`, the `/etc` and `/usr/lib` equivalents, and `/etc/environment`. Lines are `KEY=VALUE` with `${VAR}` expansion, no shell syntax. `man environment.d`. H
- GNOME's terminal shells inherit that; ssh sessions do not. `man environment.d`. H
- cron runs `/usr/bin/sh` (no bash files) unless `SHELL` is set, and expands no `$VAR` or `~` in `PATH=` lines. `man 5 crontab`. H
- Ubuntu cron no longer forces `/usr/bin:/bin`: since 21.04 jobs inherit PATH [lp]. On 26.04 `cron.service` passes `-P` (package changelog). H. It is never the user's shell PATH. M

## 2. macOS (current: 27, "Golden Gate")

- zsh is the default since 10.15. `chsh -s <path>` needs a path in `/etc/shells`; System Settings > Users & Groups > Advanced Options also sets it [apl-shell]. H
- A non-root user cannot change **from or to** a shell not listed in `/etc/shells` [chpass]. H
- Terminal can run another shell without changing the login shell: Settings > General > "Command (complete path)" [apl-shell]. H
- zsh order: `zshenv`, `zprofile` (login), `zshrc` (interactive), `zlogin` (login); `ZDOTDIR` moves the user files [zsh]. H
- `path_helper` puts `/etc/paths` and `/etc/paths.d` first, then the old PATH, dropping duplicates [phsrc]. A folder prepended earlier falls behind `/usr/bin`. H
- `/etc/profile` calls `path_helper` [sox]; `/etc/zprofile` does too [zpro]. M. No Apple copy of either file was found.
- A conda-forge login bash also reads `/etc/profile`, so pixi's folder must be re-prepended in `~/.bash_profile`. M
- `/bin/bash` is 3.2.57 [apl-bash]. H. `BASH_SILENCE_DEPRECATION_WARNING=1` in `~/.bash_profile` or `~/.profile` hides its zsh notice [apl-shell]. H
- Apps opened from the Dock or Finder do not get the shell's PATH [dock]. M. The default often cited, `/usr/bin:/bin:/usr/sbin:/sbin`, has no Apple page I found. L
- `launchctl setenv` affects what launchd starts afterwards; no persistence is documented. `launchctl config user path` persists, sets PATH only, needs a reboot [lctl]. H
- A non-system bash can be the login shell once listed. If it goes missing, OpenSSH refuses the user because the shell does not exist [authc] (H upstream, M for Apple's build). Terminal shows "No such file or directory", then "[Process completed]" [pc]. M
- Full Disk Access is under System Settings > Privacy & Security; from 27.3 it can be limited to chosen folders [fda]. H
- On a fresh Mac, running `git` opens the Command Line Tools install dialog. Tools go to `/Library/Developer/CommandLineTools` [clt]. H

## 3. Windows 11

Where bash comes from:

- conda-forge `bash` has **no win-64 build** (Linux and macOS only, latest 5.3) [pkg-bash]. H
- conda-forge `git` on win-64 is PortableGit unpacked under `Library\`; its recipe test requires `Library\usr\bin\bash.exe` (conda-forge git feedstock, `recipe/meta.yaml`). H
- The other source is `m2-bash`, noarch, 5.3.x [pkg-m2]. H
- pixi's Windows order inside an environment: prefix, `Library\mingw-w64\bin`, `Library\usr\bin`, `Library\bin`, `Scripts`, `bin` [rattler]. H
- `pixi global` commands are trampolines that prepend the environment's folders to PATH [tramp]. H

PATH and name lookup:

- A process PATH is the machine PATH with the user PATH appended [chen]. M (Microsoft blog)
- Machine variables: `HKLM\System\CurrentControlSet\Control\Session Manager\Environment`; changes are announced with `WM_SETTINGCHANGE` [ms-env]. H
- pixi's installer prepends to the user PATH in `HKCU\Environment`, keeps `REG_EXPAND_SZ`, broadcasts the change; `-NoPathUpdate` skips it [pixi-ps1]. H
- `setx` crops at 1024 characters **and saves the cropped value**, expands `%VAR%` references, and affects only new windows [setx]. H
- `CreateProcess` with a bare name searches the program's folder, current folder, System32, System, the Windows folder, and only then PATH [cpw]. H
- So a program asking for `bash` can get `C:\Windows\System32\bash.exe` (the WSL launcher) whatever PATH says. `bash` is a deprecated WSL command [wsl] (H); the shadowing reports are forum-level [cyg] (M).
- `python`/`python3` app execution aliases live in `%LocalAppData%\Microsoft\WindowsApps`, on the user PATH by default; turn them off under "Manage app execution aliases" [pywin]. H

Switches:

- Developer Mode needs an administrator to enable. Value: `HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\AppModelUnlock`, DWORD `AllowDevelopmentWithoutDevLicense`=1 [devmode]. H
- With it, non-elevated processes may create symlinks. H
- `LongPathsEnabled` DWORD under `HKLM\SYSTEM\CurrentControlSet\Control\FileSystem` works only for programs whose manifest declares `longPathAware`; may need a reboot [maxpath]. H
- git `core.longpaths` is a separate switch, off by default. The bash and perl shipped with Git for Windows stay limited to 260 characters [gfw-long]. H
- Git for Windows leaves symlinks off by default; they need Developer Mode and NTFS or ReFS. Clone with `-c core.symlinks=true` [gfw-sym]. H

Windows Terminal:

- Fragments: `%LOCALAPPDATA%\Microsoft\Windows Terminal\Fragments\{app}\*.json` (one user), `%ProgramData%\...` (all). Must be UTF-8 [wt-frag]. H
- A fragment holds `profiles` and `schemes`. A new profile needs a `name`; `updates` takes the GUID of a built-in or generated profile, not a user's own [wt-frag]. H
- `defaultProfile` (GUID or name) is a root property of `settings.json` [wt-start] (H); a fragment has no place for it. M
- `settings.json`: Store `%LOCALAPPDATA%\Packages\Microsoft.WindowsTerminal_8wekyb3d8bbwe\LocalState\`; Preview `...WindowsTerminalPreview_8wekyb3d8bbwe\LocalState\`; unpackaged `%LOCALAPPDATA%\Microsoft\Windows Terminal\` [wt-inst]. H
- Default terminal application is an OS setting: `HKCU\Console\%%Startup`, strings `DelegationConsole` and `DelegationTerminal`. Windows Terminal is `{2EACA947-7F5F-4CFA-BA87-8F7FBEEFBE69}` and `{E12CFF52-A866-4C77-9A90-F570A7AA2C6B}`; all zeros is automatic [wt-gp]. H

Git Bash:

- A login shell reads `/etc/profile`, which loads `/etc/profile.d/*.sh` and `/etc/bash.bashrc` [msys-prof]; bash then reads the user's login file. H
- If `~/.bashrc` exists with no `.bash_profile`, `.bash_login` or `.profile`, Git for Windows writes a `~/.bash_profile` itself [gfw-bp]. H
- MSYS2's profile drops the Windows PATH by default (`MSYS2_PATH_TYPE` = `minimal`) [msys-prof]. Git for Windows rewrites the default to `inherit` [gfw-extra]. H
- With `m2-bash`, expect the MSYS2 default: a login shell could lose pixi's folder. M
- Unix-looking arguments and variables are converted for native programs; `MSYS2_ARG_CONV_EXCL` and `MSYS2_ENV_CONV_EXCL` switch it off [msys-path] (H). Git for Windows also has `MSYS_NO_PATHCONV` (L, search snippet).
- If `HOME` is unset, git uses `%HOMEDRIVE%%HOMEPATH%` when both exist, else `%USERPROFILE%`. `man git`. H

## 4. git settings for one checkout

Manual entries are `man git-config` and `man gitattributes` (H).

- `core.autocrlf`: `true` gives CRLF in the work tree, LF in the repository; `input` converts on commit only.
- `.gitattributes` `eol=lf|crlf` fixes a path's work-tree ending and implies `text`; `core.autocrlf`/`core.eol` decide only where `eol` is unspecified. So commit `*.sh text eol=lf`, extensionless bash files included.
- `core.symlinks=false`: links check out as small text files. `core.symlinks`, `core.ignoreCase` and `core.fileMode` are probed at clone or init; the manual warns against changing `ignoreCase`.
- `core.precomposeUnicode`: macOS only; undoes its filename decomposition.
- `core.longpaths`: Git for Windows only [gfw-long].
- `safe.directory`: git refuses a repository owned by another user; the exception counts only in system, global or command-line config.
- Probed values sit in the repository's own config, so a folder shared by two systems keeps the first one's values (M).

## 5. Administrator rights

- **Never:** own start-up files; pixi in the home folder; `chsh` to a listed shell; Ubuntu `environment.d` and crontab under the home folder; macOS Terminal settings and `launchctl setenv`; Windows user PATH, `git config --global`, per-user fragment, `settings.json`, default terminal (HKCU).
- **Ubuntu needs root:** `/etc/shells`, `/etc/environment`, `/etc/environment.d`, `/etc/profile.d`, apt.
- **macOS needs admin:** `/etc/shells`, `/etc/paths.d`, `launchctl config`, removing the Command Line Tools.
- **Windows needs admin:** Developer Mode, `LongPathsEnabled`, machine PATH (`setx /m`), enabling or removing WSL.

`man chsh`, [chpass], [devmode], [maxpath] and [clt] back the main entries (H); the rest is M.

## 6. Writing a marked block safely

What existing tools do:

- conda init: `# >>> conda initialize >>>` / `# <<< conda initialize <<<`; replaces or appends; `--reverse` restores lines it commented out; accepts LF or CRLF; dry run; UTF-8 only [conda]. H
- Ansible `blockinfile`: `# {mark} ANSIBLE MANAGED BLOCK`; `state=absent` removes; optional timestamped backup; atomic by default; keeps the mode [ansible]. H
- No markers: rustup (substring check, uninstall removes the line) [rustup]; nvm (`PROFILE=/dev/null` writes nothing, no uninstall) [nvm]; pixi (exact-line check, no undo, `PIXI_NO_PATH_UPDATE` skips) [pixi-sh]. H

Measured here (H):

- GNU `sed -i` on a symlinked file replaces the link with a regular file.
- A temp file renamed onto the link path does the same, and leaves mode 0600.
- A strict UTF-8 read fails on a Latin-1 byte.
- A text-mode rewrite turns CRLF into LF. `newline=''` with `surrogateescape` round-trips byte for byte.
- A sourced CRLF file leaves `\r` on values; a CRLF script fails with `$'true\r': command not found`.

Recipe (M): resolve the real path; read bytes; accept zero or one marker pair, else stop; keep the line ending; write a temp file beside the target, copy the mode, rename over the **resolved** target; back up once; a re-run changes nothing; undo removes only the block; never add a `~/.bash_profile` that does not source an existing `~/.profile`.

## A table a check can use

Windows rows are PowerShell. Running a shell runs start-up files, which may write.

| System | What | How to read (no write, no administrator) | Who can fix |
|---|---|---|---|
| Ubuntu | login shell | `getent passwd "$(id -un)" \| cut -d: -f7` | user |
| Ubuntu, macOS | shell listed and runnable | `grep -Fx "$p" /etc/shells; test -x "$p"` | admin lists it |
| Ubuntu, macOS | which login file wins | `ls -l ~/.bash_profile ~/.bash_login ~/.profile` | user |
| Ubuntu | block above early return | `grep -n 'return\|>>>' ~/.bashrc` | user |
| all bash | terminal resolution | `bash -ic 'type -a bash git gh python python3' </dev/null` | user |
| all bash | program resolution | same with `-c`, and with `-lc` | user |
| Ubuntu | service and desktop PATH | `systemctl --user show-environment \| grep '^PATH='` | user |
| all | start-up file: link, mode, endings | `ls -l F; file F` | user |
| macOS | login shell | `dscl . -read /Users/"$(id -un)" UserShell` (M) | user |
| macOS | path_helper order | `zsh -lc 'print -l $path'`; `/usr/libexec/path_helper -s` only prints | user |
| macOS | Dock app PATH | `launchctl getenv PATH` (empty means unset, M) | user; admin for `config` |
| macOS | Command Line Tools | `xcode-select -p` (do not probe with `git`) | user dialog |
| macOS | Full Disk Access | no documented read; look in System Settings | user or admin (M) |
| Windows | user PATH, raw | `(Get-Item HKCU:\Environment).GetValue('Path','','DoNotExpandEnvironmentNames')` | user |
| Windows | machine PATH | same on `'HKLM:\SYSTEM\CurrentControlSet\Control\Session Manager\Environment'` | admin |
| Windows | resolution | `Get-Command bash,git,gh,python,python3 -All` | user or admin |
| Windows | WSL bash present | `Test-Path $env:SystemRoot\System32\bash.exe` | admin |
| Windows | python alias | `Test-Path $env:LOCALAPPDATA\Microsoft\WindowsApps\python.exe` | user |
| Windows | Developer Mode | `(Get-ItemProperty HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\AppModelUnlock -EA 0).AllowDevelopmentWithoutDevLicense` | admin |
| Windows | long paths | `(Get-ItemProperty HKLM:\SYSTEM\CurrentControlSet\Control\FileSystem).LongPathsEnabled` | admin |
| all | git switches | `git config --show-origin --get core.symlinks` (also `autocrlf`, `longpaths`, `ignorecase`) | user |
| all | endings in checkout | `git ls-files --eol`; `git check-attr eol -- F` | repository |
| Windows | default terminal | `Get-ItemProperty 'HKCU:\Console\%%Startup'` | user |

## Traps

1. A program starting `bash` on Windows may get WSL despite a correct PATH. Hand it the full path.
2. A line at the bottom of Ubuntu's `.bashrc` never reaches `bash -lc` or ssh commands, and `~/.local/bin` and `~/bin` jump ahead of it.
3. Creating `~/.bash_profile` silently disables `~/.profile`.
4. An unlisted login shell makes GNOME skip the login environment silently.
5. With no PATH set, conda-forge bash 5.2.37 uses a default PATH that **ends in `.`** (measured).
6. A `pixi global` trampoline does not pass on the program name [tramp]. As a Unix login shell the leading `-` is lost, so login files are probably skipped. M, test it.
7. A removed or broken login shell locks out ssh and Terminal. Keep the system shell and hand over from a guarded start-up file. M
8. libuv, which Node uses, connects children by socket pairs [libuv], so `bash -c` can source `~/.bashrc` and pollute a program's output. M. This research's own tool shell had a socket as stdin.
9. A fragment written in Windows PowerShell's default UTF-16 is unreadable to Terminal [wt-frag].

## Open questions

- Does the pixi trampoline break login detection in practice? Does conda-forge bash **5.3** behave like 5.2.37? Probably: its `recipe/build.sh` (conda-forge bash feedstock) adds no compile defines.
- Which `bash.exe` will the tool expose on Windows, and what does its `/etc/profile` do to PATH?
- macOS 27: exact `/etc/profile`, `/etc/zprofile`, `/etc/bashrc`; launchd's default PATH; privacy prompts for a new shell binary.
- Ubuntu 24.04's own `gnome-session`; merge order of `environment.d`, `.profile` and the desktop's uploaded environment.
- No ssh session into a conda-forge login shell was run.

Counts: 20 searches, 67 fetches, 7 of them failed (timeout, 404, 406, 429, 502).

[sshd]: https://man.openbsd.org/sshd.8
[ossh-conf]: https://raw.githubusercontent.com/openssh/openssh-portable/master/configure.ac
[authc]: https://raw.githubusercontent.com/openssh/openssh-portable/master/auth.c
[pixi-sh]: https://raw.githubusercontent.com/prefix-dev/pixi/main/install/install.sh
[pixi-ps1]: https://raw.githubusercontent.com/prefix-dev/pixi/main/install/install.ps1
[gs50]: https://raw.githubusercontent.com/GNOME/gnome-session/gnome-50/gnome-session/leader-main.c
[gs46]: https://raw.githubusercontent.com/GNOME/gnome-session/46.0/gnome-session/gnome-session.in
[lp]: https://bugs.launchpad.net/bugs/1779767
[apl-shell]: https://support.apple.com/en-us/102360
[chpass]: https://keith.github.io/xcode-man-pages/chpass.1.html
[zsh]: https://zsh.sourceforge.io/Doc/Release/Files.html
[phsrc]: https://raw.githubusercontent.com/apple-oss-distributions/shell_cmds/main/path_helper/path_helper.c
[sox]: https://scriptingosx.com/2017/05/where-paths-come-from/
[zpro]: https://spin.atomicobject.com/zprofile-on-macos
[apl-bash]: https://raw.githubusercontent.com/apple-oss-distributions/bash/main/bash-3.2/patchlevel.h
[dock]: https://flaviocopes.com/macos-app-command-line-tools-path.md
[lctl]: https://keith.github.io/xcode-man-pages/launchctl.1.html
[pc]: https://discussions.apple.com/thread/252640627
[fda]: https://support.apple.com/en-us/149699
[clt]: https://developer.apple.com/documentation/xcode/installing-the-command-line-tools.md
[pkg-bash]: https://api.anaconda.org/package/conda-forge/bash
[pkg-m2]: https://api.anaconda.org/package/conda-forge/m2-bash
[rattler]: https://raw.githubusercontent.com/conda/rattler/main/crates/rattler_shell/src/activation.rs
[tramp]: https://raw.githubusercontent.com/prefix-dev/pixi/main/trampoline/src/main.rs
[chen]: https://devblogs.microsoft.com/oldnewthing/20231212-00/?p=109137
[ms-env]: https://learn.microsoft.com/en-us/windows/win32/procthread/environment-variables
[setx]: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/setx
[cpw]: https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-createprocessw
[wsl]: https://learn.microsoft.com/en-us/windows/wsl/basic-commands
[cyg]: https://sourceware.org/pipermail/cygwin/2019-February/240101.html
[pywin]: https://docs.python.org/3/using/windows.html
[devmode]: https://learn.microsoft.com/en-us/windows/advanced-settings/developer-mode
[maxpath]: https://learn.microsoft.com/en-us/windows/win32/fileio/maximum-file-path-limitation
[gfw-long]: https://gitforwindows.org/git-cannot-create-a-file-or-directory-with-a-long-path.html
[gfw-sym]: https://gitforwindows.org/symbolic-links.html
[wt-frag]: https://learn.microsoft.com/en-us/windows/terminal/json-fragment-extensions
[wt-start]: https://learn.microsoft.com/en-us/windows/terminal/customize-settings/startup
[wt-inst]: https://learn.microsoft.com/en-us/windows/terminal/install
[wt-gp]: https://learn.microsoft.com/en-us/windows/terminal/group-policy
[msys-prof]: https://raw.githubusercontent.com/git-for-windows/MSYS2-packages/main/filesystem/profile
[gfw-bp]: https://raw.githubusercontent.com/git-for-windows/build-extra/main/git-extra/bash_profile.sh
[gfw-extra]: https://raw.githubusercontent.com/git-for-windows/build-extra/main/git-extra/git-extra.install.in
[msys-path]: https://www.msys2.org/docs/filesystem-paths/
[conda]: https://raw.githubusercontent.com/conda/conda/main/conda/core/initialize.py
[ansible]: https://docs.ansible.com/ansible/latest/collections/ansible/builtin/blockinfile_module.html
[rustup]: https://raw.githubusercontent.com/rust-lang/rustup/master/src/cli/self_update/unix.rs
[nvm]: https://raw.githubusercontent.com/nvm-sh/nvm/master/install.sh
[libuv]: https://raw.githubusercontent.com/libuv/libuv/v1.x/src/unix/process.c
