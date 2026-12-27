---
sources:
  - docs/governance/machine-readiness.yaml
  - docs/tutorials/onboard-a-machine.md
  - .gitattributes
  - scripts/pre_push_preflight.sh
verified: 2026-12-27
---

# Set up a Mac, Windows or Linux machine

Use this page to take a machine from bare to a working clone, the same way on each system. At the end:

- bash is your shell, version 5.3 on each system;
- `bash`, `git`, `gh` and Python come from conda-forge through pixi, at one version, and not from the system;
- a program's shell finds the same tools as your own;
- the clone is at `~/UserLocal/Projects/Github/rxm7706/local-recipes`.

Ubuntu, macOS and Windows each ship their own copies of these tools, in their own versions. Leave them installed, because Ubuntu
and macOS need them to run. This page puts pixi's copies before them.

**How far this is tested (2026-12-27).** The Ubuntu steps ran on Ubuntu. The macOS steps ran on Linux, with an older bash in place
of Apple's. The Windows steps have not run on Windows. Tell steward what breaks.

Run the steps in order. Each step names the systems it is for.

## 1. Windows only: two switches

Open PowerShell **as administrator**, run both lines, then restart Windows:

```powershell
reg add "HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\AppModelUnlock" /t REG_DWORD /f /v AllowDevelopmentWithoutDevLicense /d 1
reg add "HKLM\SYSTEM\CurrentControlSet\Control\FileSystem" /t REG_DWORD /f /v LongPathsEnabled /d 1
```

The first turns Developer Mode on, so that git can make links without administrator rights. It also lets Windows install apps
that are not from its store. The second allows long paths.

## 2. Install pixi

pixi is the only program you install by hand. On Ubuntu and macOS:

```bash
curl -fsSL https://pixi.sh/install.sh | sh
```

On Windows, in PowerShell as yourself:

```powershell
powershell -ExecutionPolicy Bypass -c "irm -useb https://pixi.sh/install.ps1 | iex"
```

Then open a new terminal window.

## 3. Install bash, git, gh and Python

These are the versions in `pixi.lock` on 2026-12-27. On each system:

```bash
pixi global install git==2.56.1 gh==2.108.0
pixi global install python==3.14.10 --expose python=python --expose python3=python
```

On Ubuntu and macOS also:

```bash
pixi global install bash==5.3
```

On Windows bash 5.3 is inside pixi's `git`. Give it a name of its own, then start it:

```powershell
pixi global expose add --environment git pbash=bash
pbash -l
```

From here on, type every Windows command in that bash window.

On Windows, do not install Git, GitHub CLI or Python "for all users". Windows puts the machine's path before yours, so
PowerShell and programs started from the desktop would find that copy first.

## 4. Put pixi's tools first in every shell

A person's shell and a program's shell read different start-up files, so one small file does the work and each start-up file loads
it. On each system:

```bash
mkdir -p ~/.config/pyforge
cat > ~/.config/pyforge/path.sh <<'EOF'
# pixi's programs first, in every shell. Plain sh. Holds no key.
if [ -z "${PIXI_ENVIRONMENT_NAME:-}" ] || [ "${OS:-}" != Windows_NT ]; then
  PATH="$HOME/.pixi/bin:$PATH"
  # inside `pixi run`, that environment's own programs stay first
  _env="${PIXI_PROJECT_ROOT:-}/.pixi/envs/${PIXI_ENVIRONMENT_NAME:-default}/bin"
  if [ -n "${PIXI_PROJECT_ROOT:-}" ] && [ -d "$_env" ]; then PATH="$_env:$PATH"; fi
  if [ -n "${VIRTUAL_ENV:-}" ]; then PATH="$VIRTUAL_ENV/bin:$PATH"; fi
  unset _env
  export PATH
fi
EOF
```

Now the start-up files. Run the block for your system **once**. It keeps the old file beside the new one, as
`<name>.before-pixi`.

### Ubuntu

The line goes at the top of `~/.bashrc`, because Ubuntu's file stops a program's shell near its start. It goes at the end too,
because later lines can change the path.

```bash
load='[ -f "$HOME/.config/pyforge/path.sh" ] && . "$HOME/.config/pyforge/path.sh"'
touch ~/.bashrc ~/.profile
cp -p ~/.bashrc ~/.bashrc.before-pixi
cp -p ~/.profile ~/.profile.before-pixi
{ echo "$load"; cat ~/.bashrc.before-pixi; echo; echo "$load"; } > ~/.bashrc
{ cat ~/.profile.before-pixi; echo; echo "$load"; } > ~/.profile
```

### macOS

Apple's bash is version 3.2. The first lines of `~/.bash_profile` hand a terminal window over to pixi's bash 5.3. If pixi's is
missing or broken, you stay in Apple's and can still work. The zsh files are for programs that still start zsh.

```bash
load='[ -f "$HOME/.config/pyforge/path.sh" ] && . "$HOME/.config/pyforge/path.sh"'
touch ~/.bash_profile ~/.bashrc ~/.zshenv ~/.zprofile
cp -p ~/.bash_profile ~/.bash_profile.before-pixi
cp -p ~/.bashrc ~/.bashrc.before-pixi
cp -p ~/.zshenv ~/.zshenv.before-pixi
cp -p ~/.zprofile ~/.zprofile.before-pixi
cat > ~/.config/pyforge/hand-over.sh <<'EOF'
export BASH_SILENCE_DEPRECATION_WARNING=1
case $- in *i*)
  if [ "${BASH_VERSINFO[0]}" -lt 5 ] && [ -z "${BASH_EXECUTION_STRING:-}" ] &&
     "$HOME/.pixi/envs/bash/bin/bash" -c : 2>/dev/null; then
    exec "$HOME/.pixi/envs/bash/bin/bash" -l
  fi ;;
esac
EOF
{ echo '. "$HOME/.config/pyforge/hand-over.sh"'; cat ~/.bash_profile.before-pixi; echo; echo '[ -f "$HOME/.bashrc" ] && . "$HOME/.bashrc"'; } > ~/.bash_profile
{ echo "$load"; cat ~/.bashrc.before-pixi; echo; echo "$load"; } > ~/.bashrc
{ echo "$load"; cat ~/.zshenv.before-pixi; } > ~/.zshenv
{ cat ~/.zprofile.before-pixi; echo; echo "$load"; } > ~/.zprofile
```

If you have a `~/.profile`, bash no longer reads it, because `~/.bash_profile` comes first. Move its lines to `~/.bashrc`.

### Windows

```bash
load='[ -f "$HOME/.config/pyforge/path.sh" ] && . "$HOME/.config/pyforge/path.sh"'
touch ~/.bash_profile ~/.bashrc
cp -p ~/.bash_profile ~/.bash_profile.before-pixi
cp -p ~/.bashrc ~/.bashrc.before-pixi
{ cat ~/.bash_profile.before-pixi; echo; echo '[ -f "$HOME/.bashrc" ] && . "$HOME/.bashrc"'; } > ~/.bash_profile
{ echo "$load"; cat ~/.bashrc.before-pixi; echo; echo "$load"; } > ~/.bashrc
```

## 5. Make bash the default

### Ubuntu

bash is the default already. Sign out of the desktop and in again, so that programs started from it get the new path.

### macOS

```bash
chsh -s /bin/bash
```

It asks for your password. `/bin/bash` is Apple's; the hand-over of step 4 takes each window on to pixi's. Open a new Terminal
window.

The other way is System Settings > Users & Groups > Control-click your name > Advanced Options > Login shell. To go back:

```bash
chsh -s /bin/zsh
```

### Windows

Windows has no login shell. Each terminal starts the program that its settings name, so add a profile to Windows Terminal:

```bash
folder="$LOCALAPPDATA/Microsoft/Windows Terminal/Fragments/pyforge"
mkdir -p "$folder"
cat > "$folder/bash.json" <<'EOF'
{
  "profiles": [
    {
      "guid": "{c0361f6c-a9bf-5eda-bd19-e7dc326d7cf4}",
      "name": "Bash (pixi)",
      "commandline": "%USERPROFILE%\\.pixi\\envs\\git\\Library\\bin\\bash.exe --login -i",
      "startingDirectory": "%USERPROFILE%"
    }
  ]
}
EOF
```

1. Close and open Windows Terminal. In Settings > Startup, set **Default profile** to "Bash (pixi)".
2. On the same page, set **Default terminal application** to Windows Terminal.
3. Tell Claude Code which bash to use:

   ```bash
   setx CLAUDE_CODE_GIT_BASH_PATH "$(cygpath -w "$HOME/.pixi/envs/git/Library/bin/bash.exe")"
   ```

From PowerShell, `cmd` or Win+R, type `pbash -l` and not `bash`. When Windows' Linux subsystem is on, `bash` starts that one. Keep
PowerShell installed: pixi's installer and several vendors' installers need it. To go back, choose another default profile.

### The terminal inside Cursor, Antigravity or VS Code

Add these keys to the editor's `settings.json`. Each system reads its own:

```json
{
  "terminal.integrated.profiles.osx": {
    "bash (pixi)": {"path": "${env:HOME}/.pixi/envs/bash/bin/bash", "args": ["-l"]}
  },
  "terminal.integrated.defaultProfile.osx": "bash (pixi)",
  "terminal.integrated.profiles.windows": {
    "Bash (pixi)": {"path": "${env:USERPROFILE}\\.pixi\\envs\\git\\Library\\bin\\bash.exe", "args": ["--login", "-i"]}
  },
  "terminal.integrated.defaultProfile.windows": "Bash (pixi)"
}
```

## 6. Check the shell

In a new terminal window, this prints 5.3 on each system:

```bash
echo $BASH_VERSION
```

Each path that these print must hold `.pixi`. The first is your own shell, the second is a program's:

```bash
bash -ic 'command -v bash git gh python3'
bash -lc 'command -v bash git gh python3'
```

A cron line, a systemd user service and a git hook read no start-up file. They take the path of what started them, so write
`bash -lc '…'` in a cron line or a service.

## 7. Set git, then clone

On each system, with your own name and email:

```bash
git config --global user.name "<name>"
git config --global user.email "<email>"
git config --global core.symlinks true
```

On Windows also:

```bash
git config --global core.longpaths true
git config --global core.autocrlf input
```

The repository is public, so the clone needs no sign-in:

```bash
mkdir -p ~/UserLocal/Projects/Github/rxm7706
cd ~/UserLocal/Projects/Github/rxm7706
git clone https://github.com/rxm7706/local-recipes.git
cd local-recipes
```

Then sign in to GitHub, and let git use that sign-in:

```bash
gh auth login
gh auth setup-git
```

## 8. Install the environment and check the machine

```bash
pixi install --frozen -e pyforge-guild
pixi run -e pyforge-guild pyforge steward setup --env pyforge-guild
pixi run -e pyforge-guild pyforge steward init
```

The second line installs the git hooks. The third says what the machine still lacks, with the remedy for each;
[Onboard a machine](../tutorials/onboard-a-machine.md) explains its report from Step 1 on.

## Two limits on macOS and Windows today

- **The clone is not clean.** Three pairs of folders differ only by the case of their names, so `git status` shows changes that
  nobody made. Do not commit them. Steward Story 211.1 removes the pairs.
- **A push from Windows is refused,** because the full preflight does not run there. Push from Ubuntu or macOS. Steward Story
  211.7 changes that.

## Programs you may want

The repository needs none of these to build and test on a desktop. The commands were read on each vendor's page on 2026-12-27, and
not run on macOS or Windows. `winget` and `irm` lines run in PowerShell; `brew` lines need [Homebrew](https://brew.sh).

| Program | Ubuntu | macOS | Windows |
| --- | --- | --- | --- |
| [Claude Desktop](https://claude.com/download) | from the page | `brew install --cask claude` | `winget install --id Anthropic.Claude -e` |
| [Claude Code](https://code.claude.com/docs/en/setup) | `curl -fsSL https://claude.ai/install.sh \| bash` | the same | `irm https://claude.ai/install.ps1 \| iex` |
| [Cursor](https://cursor.com/download) | from the page | from the page | `winget install --id Anysphere.Cursor -e` |
| [Cursor CLI](https://cursor.com/download) | `curl https://cursor.com/install -fsS \| bash` | the same | `irm 'https://cursor.com/install?win32=true' \| iex` |
| [Antigravity](https://antigravity.google/download) | from the page | `brew install --cask antigravity` | `winget install --id Google.Antigravity -e` |
| [Antigravity CLI](https://antigravity.google/docs/install/?tab=cli) (`agy`) | `curl -fsSL https://antigravity.google/cli/install.sh \| bash` | the same | `irm https://antigravity.google/cli/install.ps1 \| iex` |
| [Docker Desktop](https://docs.docker.com/desktop/) | from the page | `brew install --cask docker-desktop` | `wsl --install`, then `winget install --id Docker.DockerDesktop -e` |
| [Podman](https://podman.io/docs/installation) | `sudo apt install podman` | `brew install podman`, then `podman machine init` | `winget install --id RedHat.Podman -e` |
| [Podman Desktop](https://podman-desktop.io/downloads) | from the page | `brew install --cask podman-desktop` | `winget install --id RedHat.Podman-Desktop -e` |
| [kind](https://kind.sigs.k8s.io/docs/user/quick-start/) | from the page | `brew install kind` | `winget install --id Kubernetes.kind -e` |
| [OpenShift Local](https://console.redhat.com/openshift/create/local) (`crc`) | from the page, with a Red Hat sign-in | the same | the same |

You need a container program only for the platform image, and `kind` or `crc` only for a cluster. `crc setup` downloads the OpenShift
image itself. `steward init --profile container`, `pod` or `ocp` says what each kind of work still lacks.
