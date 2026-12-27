# T3 private files: encryption, stores and safe restore — digest

Marks: **H** primary page, record or source read as text; **M** secondary page or tool summary; **L** title only; **I** my inference (a URL beside it backs the premise only). Checked 2026-12-27. Nothing installed or run.

## 1. Encryption

conda column: linux-64 / osx-arm64 / win-64. Conda records: `https://api.anaconda.org/package/conda-forge/<name>`. All rows H.

| Tool | Licence | Latest | conda | Releases |
|---|---|---|---|---|
| age | BSD-3 | 1.4.0, 2026-12-01 | y/y/y | https://github.com/FiloSottile/age/releases |
| rage | MIT/Apache-2.0 | 0.13.0, 2026-12-01 | y/y/y | https://github.com/str4d/rage/releases |
| sops (`go-sops`) | MPL-2.0 | 3.13.3, 2026-07-23 | y/y/y | https://github.com/getsops/sops/releases |
| GnuPG | GPL-3 | 2.5.24 (conda 2026-09-23) | y/y/n | https://gnupg.org/download/index.html |
| age-plugin-yubikey | Apache-2.0 | 0.6.0, 2026-12-03 | n/n/n | https://github.com/str4d/age-plugin-yubikey/releases |
| minisign | ISC | 2.0.1, 2026-12-08 | n/n/n | https://github.com/jedisct1/minisign/releases |
| `openssh` (`ssh-keygen -Y`) | OpenSSH | not checked | y/y/n | https://api.anaconda.org/package/conda-forge/openssh |

For Windows, conda-forge has only MSYS2 repackages `m2-openssh` and `m2-gnupg` (2.2). Its `age` recipe also builds `age-plugin-batchpass` and the post-quantum and tag plugins on all platforms. GnuPG licence: https://github.com/gpg/gnupg/blob/master/COPYING H

**Passphrase mode**
- scrypt work factor 2^18; decryption refuses above 2^22; no `age` flag to set it. https://github.com/FiloSottile/age/blob/main/scrypt.go H
- A scrypt stanza must be alone, so **a passphrase file cannot also carry a recovery key**. https://c2sp.org/age H
- `age -p` can generate a ten-word passphrase. A passphrase-encrypted identity file works with `-i`, which gives "passphrase plus recovery key". https://github.com/FiloSottile/age#passphrases H

**Passphrase from a script**
- `age` reads it from `/dev/tty` or Windows `CONIN$`, not a pipe. https://github.com/FiloSottile/age/blob/main/internal/term/term.go H
- `-j batchpass` takes `AGE_PASSPHRASE` or `AGE_PASSPHRASE_FD`; maintainers advise native keys instead. https://github.com/FiloSottile/age/blob/main/doc/age-plugin-batchpass.1.ronn H
- `rage` uses `pinentry` when present (`PINENTRY_PROGRAM` chooses it). https://github.com/str4d/rage#passphrases H
- GnuPG: `--batch --pinentry-mode loopback --passphrase-fd 0`. https://www.gnupg.org/documentation/manuals/gnupg/GPG-Esoteric-Options.html H

**Post-quantum and plugins**
- age 1.3.0 added hybrid ML-KEM-768 recipients (`age1pq1…`). 1.4.0 and rage 0.13.0 generate them by default. age 1.4.0 warns on non-post-quantum keys and plans to stop encrypting to them. https://github.com/FiloSottile/age/releases H
- Post-quantum and classic recipients cannot share a file. https://github.com/FiloSottile/age/blob/main/doc/age.1.ronn H
- YubiKey plugin 0.6.0 defaults to a hybrid type whose ML-KEM seed can be extracted from the token. https://github.com/str4d/age-plugin-yubikey#hybrid-key-storage H

**Armor, authentication, signatures**
- `-a` writes PEM-style text for text-only stores. Tampering and truncation are detected, but a failing decryption may already have written the authentic part. https://github.com/FiloSottile/age/blob/main/doc/age.1.ronn H
- Recipient mode does not identify the sender: anyone holding the public recipient can make a valid file. https://words.filippo.io/dispatches/age-authentication/ M
- Passphrase mode implies the writer knew the passphrase (https://c2sp.org/age H). Neither mode stops replay of an older archive (I).
- minisign verifies a signature and trusted comment (https://github.com/jedisct1/minisign H). `ssh-keygen -Y` uses an allowed-signers file and namespace (https://man.openbsd.org/ssh-keygen.1 H).

**sops**
- `updatekeys` changes recipients; `rotate` makes a new data key; rotate after removing one. https://getsops.io/docs/usage/key-management/ H
- YAML, JSON, ENV and INI modes leave key names in clear; BINARY mode does not. https://getsops.io/docs/security/ H
- The age key file's default location differs per OS. https://getsops.io/docs/usage/identities/age/ H

**Add, drop, change, recover (I)**
- Add a computer: a working one adds its public recipient and re-encrypts.
- Drop one: remove its recipient, re-encrypt, **rotate every secret**; old copies still open.
- Change passphrase: protects new copies only.
- All computers lost: keep offline the recovery key or passphrase, the store sign-in with second factor or recovery codes, how to get the tool, and the signer's public key.

## 2. Stores

**GitHub secret gist**
- Not private: anyone with the URL reads it, without sign-in. A gist is a Git repository with visible history. Secret gists are scanned for partner secrets. https://docs.github.com/en/get-started/writing-on-github/editing-and-sharing-content-with-gists/creating-gists H
- So deleting a file in a new revision leaves the old one (I).
- `gh gist create` refuses binary files: use armor. https://github.com/cli/cli/blob/trunk/pkg/cmd/gist/create/create.go H
- API gives 1 MB per file; above 10 MB clone. https://docs.github.com/en/rest/gists/gists H
- All three systems: `gh gist clone <id>`. M

**Private repository**
- Readable by you, those you add, and certain organisation members. https://docs.github.com/en/repositories/creating-and-managing-repositories/about-repositories H
- GitHub staff may access it for security, support, integrity, legal or consented reasons. https://docs.github.com/en/site-policy/github-terms/github-terms-of-service H
- Warns above 50 MiB, blocks above 100 MiB. https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github H
- History rewrites miss clones, forks and cached views. https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository H
- Bare computer: `gh auth login`, `gh repo clone`. https://cli.github.com/manual/gh_auth_login H
- Losing all second factors and recovery methods loses the account for good. https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/recovering-your-account-if-you-lose-your-2fa-credentials H

**Release assets (private repository)**
- 1000 per release, each under 2 GiB, no total or bandwidth limit. https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases H
- `gh release upload --clobber` deletes first; a failed upload loses the asset. Upload under new names (I). https://cli.github.com/manual/gh_release_upload H
- Fetch: `gh release download <tag> -p <name> -D <dir>`. https://cli.github.com/manual/gh_release_download H

**Cloud drive**
- Drive old revisions are purgeable, typically after 30 days, unless kept. https://developers.google.com/workspace/drive/api/guides/manage-revisions H
- `rclone copy f remote:dir`; headless sign-in by `rclone authorize`. https://rclone.org/remote_setup/ H
- rclone's shared Google client ID is being retired during 2026. https://github.com/rclone/rclone/blob/master/docs/content/drive.md H

**S3-type**
- With versioning, delete adds a marker and old versions remain. https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html H
- `aws s3 cp` (`awscli`, all three). A bare computer needs an access key pair, one more secret to carry (I).

**USB stick**
- No provider, sign-in or history; one physical copy; do not rely on FAT/exFAT permissions (I).

**Password managers**
- 1Password: new device needs sign-in address, email, Secret Key, password; `op document create|get|edit`. https://developer.1password.com/docs/cli/sign-in-manually/ H
- It cannot recover the Secret Key (Emergency Kit). https://support.1password.com/secret-key-security/ H
- Individual accounts get 1 GB of files. https://support.1password.com/files/ H
- Bitwarden: `bw create attachment`, `bw get attachment` (https://bitwarden.com/help/cli/ H); paid plan needed, 500 MB per file (https://bitwarden.com/help/attachments/ H); no master-password reset (https://bitwarden.com/help/forgot-master-password/ H). CLI on conda-forge, all three.
- KeePassXC: your own encrypted database file, stored anywhere; `keepassxc-cli attachment-import|export`; GPL; not on conda-forge. https://github.com/keepassxreboot/keepassxc/blob/develop/docs/man/keepassxc-cli.1.adoc H

## 3. Archive safety

**Python `tarfile`**
- Since 3.14 the default filter is `data`: it refuses paths and links leading outside, and device files. It is still not enough for untrusted archives: no size limits, duplicate members overwrite, case-insensitive shadowing. The docs advise a fresh temporary directory and no symlinks. https://docs.python.org/3/library/tarfile.html H
- 2025 filter escapes: CVE-2025-4517, -4330, -4138, -4435, CVE-2024-12718; hang: CVE-2025-8194. https://cveawg.mitre.org/api/cve/CVE-2025-4517 H
- 2026: CVE-2026-4360, -7774, -11940, -82049, -87910, -114583, -115791. https://cveawg.mitre.org/api/cve/CVE-2026-11940 H
- CVE-2026-107784 (Windows): `C:foo`-style names passed the filters; fixed in 3.14.11 and 3.15.3. https://cveawg.mitre.org/api/cve/CVE-2026-107784 H
- conda-forge has both for all three; its newest 3.13 and 3.12 predate the fix. https://api.anaconda.org/package/conda-forge/python H
- Safest (I): no `extractall`; accept only regular members named in a fixed list and write them yourself.

**Permissions**
- Windows `chmod` sets only the read-only flag, but `os.mkdir(p, 0o700)` does limit a new directory to the user and administrators. https://docs.python.org/3/library/os.html H
- Existing paths: `icacls <p> /inheritance:r /grant:r "<user>:F"` (folders: `(OI)(CI)F`); line untested. https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/icacls H for switches
- `age -o` uses `os.Create`, so plain text takes the default mode, often world-readable. https://github.com/FiloSottile/age/blob/main/cmd/age/age.go H. rage 0.13.0 uses `0600` on Unix. https://github.com/str4d/rage/releases H

**Atomic writes and leftovers**
- `os.replace` is atomic on POSIX; put the temporary file in the target directory. https://docs.python.org/3/library/os.html#os.replace H
- `MoveFileExW` documentation does not promise atomicity. https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-movefileexw M
- tmpfs can swap to disk. https://github.com/torvalds/linux/blob/master/Documentation/filesystems/tmpfs.rst H
- Overwriting to erase is unreliable on journaled or copy-on-write file systems. https://www.gnu.org/software/coreutils/manual/html_node/shred-invocation.html H

**Arguments, history, clipboard**
- Linux default (`hidepid=0`) shows command lines to all users. https://github.com/torvalds/linux/blob/master/Documentation/filesystems/proc.rst H
- bash `HISTCONTROL=ignorespace` skips space-led lines. https://www.gnu.org/software/bash/manual/html_node/Bash-Variables.html H
- PSReadLine only keyword-filters secrets from history. https://learn.microsoft.com/en-us/powershell/module/psreadline/about/about_psreadline H
- Windows can keep and sync clipboard history (https://support.microsoft.com/en-us/windows/using-the-clipboard-30375039-ce71-9fe4-5b30-21b7aab6b13f H); Apple shares it with nearby devices (https://support.apple.com/en-us/102430 H).

## 4. What should not travel

- Browser cookies: Chrome on Windows binds their encryption to app and machine. https://security.googleblog.com/2024/07/improving-security-of-chrome-cookies-on.html H
- Keychain `ThisDeviceOnly` items do not migrate. https://developer.apple.com/documentation/security/ksecattraccessiblewhenunlockedthisdeviceonly H
- Windows DPAPI data usually opens only for the same user and computer. https://learn.microsoft.com/en-us/windows/win32/api/dpapi/nf-dpapi-cryptprotectdata H
- GNOME Keyring: any application reads it while unlocked. https://wiki.archlinux.org/title/GNOME/Keyring M
- Claude Code logins: Keychain on macOS, files on Linux and Windows. https://code.claude.com/docs/en/authentication H. `gh` uses the OS store, else plain text (https://cli.github.com/manual/gh_auth_login H). So a copied config folder may carry nothing, or a live session (I).
- SSH: a key per device limits the damage of a loss, GitLab says, while allowing copies. https://docs.gitlab.com/user/ssh_advanced/ H. No GitHub rule found. M
- GPG: `--export-secret-subkeys` keeps the primary key offline. https://www.gnupg.org/documentation/manuals/gnupg/Operational-GPG-Commands.html H
- Machine id: unique and confidential; never restore it. https://www.freedesktop.org/software/systemd/man/latest/machine-id.html H
- Registry pull secrets without a credential store are only base64; encrypt them. https://docs.docker.com/reference/cli/docker/login/ H

**Tokens on several computers, and revoking**
- GitHub: treat like passwords; removed after a year unused. https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens H
- Revoke in settings or by API; publishing one publicly revokes it. https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/token-expiration-and-revocation H
- Ten OAuth tokens per user, app and scope; past that one is revoked. https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/authorizing-oauth-apps H
- Google: separate keys per team member and application; delete unused; rotate. https://docs.cloud.google.com/docs/authentication/api-keys-best-practices H
- Google refresh tokens die on revocation or six months unused; 100 per account per client. https://developers.google.com/identity/protocols/oauth2 H
- Gemini: new keys since 2026-05-28 are service-account-bound "auth keys"; unrestricted standard keys are rejected. https://ai.google.dev/gemini-api/docs/api-key H
- Anthropic: don't share keys; delete suspect ones in the Console; keys found in public GitHub repositories are deactivated. https://support.claude.com/en/articles/9767949 H
- `claude setup-token` gives a one-year token (https://code.claude.com/docs/en/authentication H). "Log out of all devices" covers it, or remove just that entry; API keys are unaffected (https://support.claude.com/en/articles/10310342-how-do-i-log-out-of-all-active-sessions H).
- Anaconda: API keys last at most a year; the page says a new key invalidates the previous one. https://anaconda.com/docs/anaconda-platform/user/api-keys H
- `ana auth api-key` prints the saved key. https://anaconda.com/docs/cli-reference/anaconda-cli/commands/api-key H
- One credential per computer, where offered, makes revocation precise (I).

## 5. A coding agent on the same computer

- Claude Code `Read` deny rules do not stop a script that opens files itself. https://code.claude.com/docs/en/permissions H
- Its sandbox covers macOS, Linux and WSL2, not native Windows. https://code.claude.com/docs/en/sandboxing H
- Sandboxed commands can read unlisted credential files and exported secrets; list them in `sandbox.credentials`. https://code.claude.com/docs/en/sandbox-setup H
- Transcripts are plain text, kept 30 days by default, including secrets a tool read. https://code.claude.com/docs/en/claude-directory H
- `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB=1` strips credentials from child processes, not GitHub tokens. https://code.claude.com/docs/en/env-vars H
- Codex keeps `*KEY*`, `*SECRET*`, `*TOKEN*` variables by default. https://learn.chatgpt.com/docs/config-file/config-reference H
- Gemini CLI's redaction setting defaults to off. https://github.com/google-gemini/gemini-cli/blob/main/docs/reference/configuration.md H
- `op run` masks output by default; masking is not isolation (I). https://developer.1password.com/docs/cli/reference/commands/run/ H
- 1Password mounted `.env` pipes (Mac, Linux): once unlocked, any process reads them. https://developer.1password.com/docs/environments/local-env-file/ H

**Verify without seeing (I)**
1. A `verify` verb loads the value in its own process; prints name, accepted or rejected, status and a short hash.
2. Read-only calls: Anthropic `GET /v1/models` (https://platform.claude.com/docs/en/api/models-list H); `gh auth status` without `--show-token` (https://cli.github.com/manual/gh_auth_status H); Gemini model list with the `x-goog-api-key` header (https://ai.google.dev/gemini-api/docs/api-key H).
3. No key in argv or URLs; no raw error dumps; no retry loops, as GitHub locks out repeated failures (https://docs.github.com/en/rest/authentication/authenticating-to-the-rest-api H).
4. This prevents accidents only. A real boundary needs a separate OS user, a sandbox with denies, or a proxy that holds the key.

## Designs compared

All cells I.

| Design | Bare computer needs | Lose one computer | Forget passphrase | Store leaked | Agent on the computer |
|---|---|---|---|---|---|
| Passphrase only | tool, store sign-in, passphrase | rotate secrets | re-pack from a survivor, else lost | offline guessing; generated passphrase holds | reads restored files |
| One key per computer | a survivor must add it | drop recipient, rotate | none to forget; all lost = lost | not guessable | unwrapped identity opens old archives too |
| Passphrase plus recovery key | tool, sign-in, either secret | rotate; new identity if it was unwrapped | recovery key | as passphrase only if wrapped identity is stored there | as passphrase only, while wrapped |
| Password manager | CLI, account secrets | remove device, rotate | vendor cannot reset (team recovery not checked) | vendor ciphertext | unlocked session exposes vault |
| Private repo, no encryption | GitHub sign-in, second factor | revoke, rotate all: clone holds history | account recovery only | everything, all history | clone or token gives all |

Fit (I): **passphrase plus recovery key**: a long-lived post-quantum identity wrapped by a generated passphrase, the archive encrypted to it and to an offline recovery recipient, each archive signed, and signature and sequence number checked before writing. The signing key needs its own protected home on packing computers. Prefer per-computer keys if dropping a computer matters more than bare-computer restore.

## Traps

1. A recipient-mode archive can be forged, and restored shell or agent settings can run code.
2. Deleting or re-encrypting never recalls old copies.
3. `age -d | tar x` acts before failure is known: check the exit code first.
4. Create plain-text files yourself, `0600` in a `0700` directory; on Windows set the ACL.
5. `filter="data"` depends on the Python patch level.
6. The token that reaches the store must not be only inside the archive.
7. Restore can overwrite a newer token: show names and dates, back up, ask (I).
8. CRLF or a byte-order mark breaks env files in bash; case-only names collide on macOS and Windows (I).
9. Windows has no native conda-forge signer among those checked; use the OS OpenSSH client or a signing library (I).

## Open questions

- Is the OpenSSH client present on the target Windows 11, with working `ssh-keygen -Y`?
- Does the `age` prompt work in every Windows terminal (mintty)?
- Are Anthropic keys found in secret gists deactivated? Its article says public repositories.
- Gist total size limit, and fate of forks after deletion: not checked.
- Scope of Anaconda's "new key invalidates the old".
- macOS swap encryption specifically; upstream date of GnuPG 2.5.24; 1Password CLI licence and conda availability under other names.
- The advisory sweep searched NVD from 2026-09-01 and checked earlier IDs singly; it may miss some.
- No command was executed.

Counts: about 245 page and API requests from the shell, 1 WebFetch, 7 WebSearches.
