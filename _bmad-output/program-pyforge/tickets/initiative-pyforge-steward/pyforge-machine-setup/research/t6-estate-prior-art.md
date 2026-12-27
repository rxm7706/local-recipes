# T6 estate prior art — digest

Marks: **[read]** the author opened the line or ran the command. **[reading]** the author's interpretation.

HEAD `4388f169a`. Paths are from the repository root. `ST/` = `src/shared/packages/pyforge-steward/src/pyforge/steward/`; `TK/` = `_bmad-output/program-pyforge/tickets/`; `E211/` = `TK/initiative-pyforge-steward/tickets/epic-one-checkout-works-on-windows-macos-and-linux/`; `KP/` = `TK/initiative-pyforge-scribe/pyforge-knowledge-packs/`; `PW/` = `TK/initiative-pyforge-steward/pyforge-pipeline-workbench/`.

## 1. `steward init`

**Data** [read]

- `docs/governance/machine-readiness.yaml:1-26` defines a row: `id, profile, class (software|configuration|environment|usable), severity (required|advisory), cost (cheap|deep), platforms, needs, what, probe, remedy {command, who: agent|operator, where: any|primary-checkout, note, doc}, declared_in`. Status is ok, fail, blocked, skipped or na. Init installs and writes nothing.
- `machine-readiness.schema.json` is closed, version 1. Platforms: linux-64, linux-aarch64, osx-64, osx-arm64, win-64.
- Profiles (:36): desktop, container (needs desktop), pod, ocp, nkp (linux-64 only).
- 47 rows: desktop 31, container 6, pod 4, ocp 4, nkp 2. Configuration 17, usable 16, software 11, environment 3. Required 34, advisory 13. Operator remedies 28, agent 19. One row runs only in the primary checkout (`git-hooks`, :124-135).
- Probe kinds are closed (`ST/machine.py:87-106`): command 27, tool 9, session-finding 4, environments 4, register-probe 4, file 3, env-or-file 2, and one each of git-config, git-hooks, locale-utf8, tmpdir-on-disk, env-sync, tool-entries, sysctl.
- Rows can name this repository (`gh-status-write`, :100-110).

**Behaviour** [read]

- Flags `--json`, `--profile` (repeatable), `--class`, `--deep`, `--list`, `--repo` (`ST/cli.py:413-451`).
- Exit 0 ready; 1 not ready (`machine.py:1441-1448`, `cli.py:27-31`); 2 unknown profile; 3 cannot judge (`machine.py:52-54`).
- Text report (`machine.py:1313`), listing (:1347-1392) or JSON (:1288-1310) with `ok, platform, root, data, profiles, checks, prereqs`; each check has status, detail and remedy.
- File and env probes test presence only (:894-928); `tool-entries` reports names only (:964-1008). A gate is `na` where the lock lacks the platform, `blocked` where the environment is not built (:684).

**Windows** [read]. With `fcntl` blocked, `steward.cli`, `machine` and `bootstrap` import and the parser builds; `keys` and `workspace` fail. `sysctl` and temporary-folder probes read `na` off Linux (`machine.py:929, 947`). `tests/unit/test_machine.py:1204, 1726` parametrise win-64. No workflow runs `steward init`. The lock has `pyforge-guild`, `-atlas`, `-warden`, `-steward`, `cfe` on win-64, not `pyforge-scribe-pg`, `platform-dev`, `platform-ci-test`. `host_platform` (:143-156) can return `win-arm64`, absent from the schema. Not run on Windows.

**What a second repository wants** [reading]: everything above (schema, profiles, remedies, verdicts, reports, exit codes) and the estate-neutral probe kinds (tool, command, git-*, locale, env-or-file, file, sysctl, tmpdir, tool-entries, environments). What binds the engine here: the fixed data path (`machine.py:48-49`), `repo_root()` looking for `scripts/bmad-loop-worktree` (`ST/bootstrap.py:37, 92-102`), composed estate duties (`machine.py:205-259`) and `pyforge.core` imports (:43-46). A product imports nothing of the estate, so it re-implements.

## 2. Harness settings baseline

`docs/governance/machine-baseline.toml` [read]

- Files (:52-92): Claude user, project and local settings, Antigravity, Cursor, Codex.
- `[[forbidden_allow]]` (:96-179): no allow for pushes to main, forced or unverified pushes, `pkill`, `killall`, the retired switch script, `gh api -X DELETE`, destructive `kubectl`, `pixi add/update`, `pip install`.
- `[[guard]]` (:183-221): git hooks installed; folder trust for Claude and Antigravity, with the step "steward never writes the harness's trust state"; attribution off for Claude (installable) and Cursor (report only).

Read by `ST/machine_baseline.py` through `ST/session.py:513-551` and `ST/bootstrap.py:756-778` [read]. Flag `pyforge.steward.machine_baseline` (`machine_baseline.py:42`): on in dev and staging, off in production and by default. It reads only permission and attribution keys, never prints file text, and its one write (Claude attribution) is atomic and keeps mode, indent and symlink. The flag tree resolves from the working directory, so elsewhere it reads off [reading].

It says what settings must **not** hold: a filter for carried settings, not their source [reading].

## 3. Keys, `age`, secrets

- [read] `steward keys` encrypt, decrypt, rotate, list, audit, revoke, exec (`ST/cli.py:514-600`). `age --encrypt --recipient` and `--identity`, one file per call through a temporary file (`ST/keys.py:481-544`). No archive verb; `age` gets no stdin, so no passphrase mode [reading].
- [read] `keys.py:68` imports `fcntl` (no Windows). Its inventory root comes from the conda-forge-expert `_http.py` (:753-762), so it is bound to this repository.
- [read] Encrypted today: files named by an untracked root `.env` of `NAME=relative/path.age` lines (`ST/deploy_nic.py:1-10, 116-147`); identity from `SOPS_AGE_KEY_FILE` or the inventory. Custody: `docs/how-to/rotate-platform-secrets.md`. `.steward/keys-inventory.yaml` is tracked metadata.
- [read] `age` 1.3.2: linux-64, osx-arm64, win-64 (`pixi.toml:2614`).
- [read] Secret patterns: `keys.py:582-604`; scan :616-665; redaction :668-693. A second table: `pyforge/core/preserve_refs.py:77-81`. The only commit-time scan covers `src/platform/deploy/nic/` (`scripts/nic_config_secret_scan.py`).
- [read] `.gitignore` drops `.env` (:198), `.env.github` (:202), `.secrets` (:203), `.cursor/` (:745), `.claude/settings.local.json` (:777), `/.mcp.json` (:43). Story 211.1 adds wider patterns, including `machine_setup-*`; not there yet.

## 4. Writers to home and ignored files

- [read] `scripts/worktree_env_link.py` **does not exist**, in the tree or in any commit. Nearest: `_link_tier3` (`ST/workspace.py:692`) links ignored `implementation-artifacts/` into new worktrees.
- [read] `.claude/hooks/session-start.sh` runs only when `CLAUDE_CODE_REMOTE=true` (:19-21): installs pixi, builds `pyforge-guild`, runs `steward setup`, appends to `$CLAUDE_ENV_FILE` (:35-74).
- [read] `steward setup` (`ST/bootstrap.py:366-454`): clone, environment, git hooks, ignored `.mcp.json` (`scripts/mcp_manifest.py:409-460`); behind the flag, attribution in the user's Claude settings. `shell-init` prints a PATH script marked `# pyforge-steward shell-init` (:49, 245-267).
- [read] `steward workspace` writes `.steward/` registry files and worktrees (`ST/workspace.py:59-63`).
- [read] `caveman-install --only claude --with-hooks` installs user-level skill and hooks; `headroom wrap` runs a proxy and leaves an ignored marker (`docs/how-to/launch-a-cost-saving-interactive-session.md`). caveman is linux-64 only here (`pixi.toml:1025`).
- [read] **Marshal adds folder trust**: `pyforge-marshal/.../adapters/workspace_trust.py` appends a dispatch worktree to Antigravity's `trustedWorkspaces` (`data/harness_profiles/antigravity.toml:36-38`). `core/cursor_launch_config.py:17-31` copies Cursor configuration per run.
- [read] Other home paths: `~/.herald/config` (herald `auth.py:29`), `~/.pyforge/idp-bearer` (marshal `cli/login.py:16`), `~/.local/state/pyforge-marshal` (`cli/init.py:1211`), `~/.claude/projects/` (scribe `promote.py:233`), `~/.nic/gitops/` (steward `deploy_nic_packs.py:202`), `~/pyforge-studio` (`suite.py:98`).
- [read] `pixi.toml:1116-1117`: the `cfe` feature sources `scripts/load-env.sh` (reads `.env`) on activation.
- [read] The new how-to writes by hand (`docs/how-to/set-up-macos-windows-or-linux.md`): `~/.config/pyforge/path.sh` (:82-104), start-up files with `.before-pixi` copies (:106-158), `hand-over.sh` (:132-141), `chsh` (:169), a Windows Terminal fragment (:181-200), `setx CLAUDE_CODE_GIT_BASH_PATH` (:207), editor settings (:213-229), git settings (:248-280).
- [reading] Its blocks copy `file` over `file.before-pixi` unguarded, so a second run loses the original. The page only says to run once (:103-104).

## 5. What an agent may not run

- [read] `docs/governance/guild-roster.json:461` `session_denials`: `outside-model-session` (:615; no other harness session without an explicit ask; version, help, status pass), `session-guard-write` (:634; guard, denial rows and registering settings "change only by a patch the operator applies"), `outward-package-submission` (:588), `steward-estate-realize-yes` (:481), ad-hoc installs, `pixi add/update`, and ways of skipping git hooks.
- [read] Guarded files: `.agents/hooks.json`, `.agents/hooks/pre-shell.py`, `.claude/hooks/session-start.sh`, `.claude/settings.json`, `.claude/settings.local.json`, `.cursor/hooks.json`, only inside a checkout sharing this repository's git directory (`pre-shell.py:2302-2318, 3514-3606`).
- [reading] The hook does not stop writes to user-level settings, `.bashrc`, `.zshrc` or `.gitconfig`, and names no `chsh` or `setx`. So "a person runs each command that writes" (Dream :146-147) is enforced by nothing today; the product must do it. Deny surfaces exist only for Claude Code, Cursor, Antigravity. An agent could not restore `.claude/settings.local.json` here, and tests that start a harness CLI would be denied.

## 6. Epic 211 and the line

[read] STEWRD-CAP-217, REQ-90 to 97 (`E211/epic-one-checkout-works-on-windows-macos-and-linux.md:39-47`):

| Story | Builds |
|---|---|
| 211.1 | line endings, three case clashes, ignore patterns, three-system checkout workflow |
| 211.2 | `scripts/checkout_portability_check.py`, `docs/governance/checkout-portability.toml` |
| 211.3 | the pillow recipe's missing files |
| 211.4 | one bash 5.3 and GNU tools in `interpreter`; `PYTHONUTF8=1` |
| 211.5 | station code imports on Windows or says where it runs |
| 211.6 | no machine-specific paths |
| 211.7 | push and session from Windows (hook change is an operator patch) |
| 211.8 | `steward init` rows (long paths, links, standard place); `docs/governance/machine-programs.yaml` plus schema: each program, its source, install per system |
| 211.9 | listed versions equal the lock; default-shell and each-start rows; guide in the onboarding tutorial |

None of the new files exists yet. Operator questions a-f are open except e (bash default on macOS and Windows; :74-78).

**The line** [read]: "Non-goal: the private files, their archive, the one setup command and its skill. They are the product `pyforge-machine-setup` (...), and this epic does not wait for it." (:59). "This Story checks and explains. Writing the start-up files is the work of the product (...); until then the operator's first archive writes them." (`E211/tickets/story-every-shell-finds-the-same-tools-on-each-system.md:43`). Dream :157: "Epic 211 stays steward's and does not wait for this product." The steward Dream (:13643) calls the split "the lead's reading".

[reading] 211 makes this checkout work, checks a machine and tracks programs. The product writes: start-up files, private files, archive, command, skill. It reads no fixed estate path; the repository hands it the list.

## 7. The two products before it

**Folder** [read]. `src/domains/` does not exist yet. Rule (`docs/dreams/pyforge-steward.md:13425-13451`): one folder `src/domains/<slug>/` with its own manifest, lock, tests, licence; imports and reads nothing outside; a six-capital id prefix registered before its first line; tag `<slug>-YYYY.M.D`; others install the built package; it moves to foundry as is. Planned layout (`KP/arch-spine-*/*.md:849`): `pyproject.toml pixi.lock LICENSE README.md .gitignore`, `src/<import_name>/`, `tests/{unit,fixtures,isolation,built}/`, `gates/`, `contracts/`. It needs its own `.gitignore` (the root one drops `pixi.lock`, `lib`, `build`, `dist`, `env`, `logs`).

**Registration** [read]

- Hand-written prefix rows, `docs/foundry/capability-id-map.yaml:122-128` (PPLWKB), `:129-135` (KNWPCK): spec, space CAP, initiative, companions, cited_by, ledger_prefix. Capability rows follow with `(ready <date>)` markers (about :9301).
- `capability-ledger.yaml:4653` on: per capability `spec, station, heading, path, mode: A-only, expiry: "flip"`, note.
- Initiative front matter `surface: <unit>: []`, `owner-dream`, `fold-exemption: different-lifecycle`. **Machine setup already has these** (steward ticket :17, :27, :36), a Constraints line (:593) and a Dream index row (`docs/dreams/README.md:229`). It lacks prefix, ledger rows and capability lines.
- Capability lines `- <PREFIX>-CAP-n:` stand in the ticket's Requirements (scribe :122-134; steward about :416-455). The workbench also adds documents to `sources` (3) and `companions` (8); knowledge packs adds none.
- Each Story carries `flag-exempt: standalone-product` (`guild-roster.json:128-142`).

**Numbering** [read]. Epics per station, Stories N.M. Knowledge packs: scribe 56-70 (69, trials, written first; 70 release gate). Workbench: steward 174-178 and 182-210 (174 trials, 33 Stories). Titles read "`<goal>` (`<product>` E05; <PREFIX>-CAP-n)", E from the PRD. Estate-side work gets station epics (scribe 50-52, 54, 55; steward 181). Highest steward epic in this worktree: 211.

**`marshal-policy.toml`** [read]. One `[epic_surfaces]` entry per epic (steward table :62, workbench block :2366-2411; scribe table :55, comment about :455-465). A product-folder glob waits until a tracked file exists; each Story declares a matching `surface`.

**Ready-to-build lessons** [read]: no `surface`, no dispatch; a new workflow also needs `ci-surfaces.yaml`, the regenerated workflow reference, a `pixi_version_registry.py` row and a memlog reconcile line; workflow-proved Stories use `--hold-landing`; gate inputs live in the product folder; order is `tickets.toml` order.

### Every planning file [read]

Knowledge packs, under `KP/` (23 files); `<d>` = `pyforge-knowledge-packs-2026-12-25`:

- `prd-<d>/prd-<d>.md`; `arch-spine-<d>/arch-spine-<d>.md`
- `prfaq-<d>/prfaq-pyforge-knowledge-packs.md`; `naming-<d>/naming-pyforge-knowledge-packs.md`
- `ux-system-<d>/ux-system-pyforge-knowledge-packs.md`; `test-design-<d>/test-design-pyforge-knowledge-packs.md`
- `ready-to-build-<d>.md`
- `research/`: `t1-field`, `t2-version-files`, `t3-publishing-channels`, `t4-harness-loading`, `t5-estate-prior-art`
- `reviews/review-<x>.md`: `design-test-`, `dream-seed-`, `naming-prfaq-`, `planning-`, `prd-`, `release-keep-`, `release-keep-last-`, `release-keep-wording-`, `spine-`, `tickets-` (all `2026-12-25`), `release-keep-gaps-2026-12-26`

Pipeline workbench, under `PW/` (44 files); `<p>` = `pyforge-pipeline-workbench`:

- `prd-<p>-2026-12-23/prd-<p>-2026-12-23.md`; `arch-spine-<p>-2026-12-23/arch-spine-<p>-2026-12-23.md`
- `prfaq-<p>-2026-12-23/prfaq-<p>.{md,html}`; `naming-<p>-2026-12-23/naming-<p>.md`
- `ux-system-<p>-2026-12-23/`: `DESIGN.md`, `EXPERIENCE.md`, `ux-system-<p>.{md,html}`, `mockups/{compare,components,dataset,index,receipt,run-form,watch}.html`, `wireframes/the-rest-of-the-map.html`
- `test-design-<p>-2026-12-24/`: `test-design-architecture.md`, `test-design-qa.md`, `<p>-handoff.md`
- `ready-to-build-<p>-2026-12-25.md`
- `research/`: `t4-kedro-ecosystem`, `t5-django-python-stack`, `t6-market`, `t7-agents-governance`, `t9-storage-backends`, `t10-library-catalog`, `t11-vizro-integration`, `t12-estate-prior-art`, `t13-data-product-features`
- `reviews/review-<x>.md`: `architecture-2026-12-24` and `-outcomes`, `egm-lenses-2026-12-24` and `-outcomes`, `egm-staged-2026-12-24`, `prd-2026-12-23` and `-outcomes`, `design-`, `naming-`, `prfaq-`, `test-design-`, `stories-run-`, `release-run-against-the-bar-` (all `2026-12-25`), `release-run-second-round-2026-12-26`

### Front matter and headings, knowledge-packs examples [read]

"Std" = `title, template, label, version, status: draft, created, updated, sources[]`.

- **PRD** (std; `template: prd`, "Initiative PRD"): Problem and users; OKRs; Scope and non-goals; Invariants; The pack contract; Journeys; Capabilities Matrix; Epic map; What the first plan becomes; Alternatives considered; Deferred decisions and risks; Assumptions.
- **Press release** (std; `prfaq`, "PRFAQ (Working Backwards)"): Press release; Customer FAQ; Internal FAQ; Verdict; Open questions; Assumptions.
- **Naming study** (`title, date, author, dream, status`): What the name has to carry; Eight territories; Shortlist, ranked; First choice; What I would not call it; Still to decide, and still to check; The operator's choice.
- **Spine** (std plus `category: delivery`; `arch-spine`): Context and inherited invariants; Coupling radar; Design paradigm and boundaries; AI and probabilistic boundaries; Decisions of the first release; Decisions for later releases; Alternatives considered; Consistency conventions; Stack; Structural seed and operations; Contract index; Capability map; Where this document and the PRD differ; Explicitly deferred decisions; Open questions; Assumptions.
- **Design system** (std plus `category: ux-product`; `ux-system`): Who reads what the product prints; Commands; Output; Messages; JSON; Pages; Later releases; Voice; Accessibility floor; Key flows; Testing with outside people; What a requirement should hold the build to; Open design calls; Assumptions.
- **Test design** (std; `test-design`): Summary; Testability of the design; Risk register; Test levels; Coverage plan; Fixtures; Quality gates; Execution; For the tickets; Open items.
- **Ready-to-build** (`title, date`): Release Keep; The first Story; What a Story needs before it can be dispatched; Acts owed during release Keep; Open questions; Waits for a later release; Exceptions to the shared page; Where this product waits on others; Lessons for the shared page.
- **Review** (`review-prd`, no front matter): What was reviewed, by whom, and what came of it; Blockers; Should-fix; Notes; Checked and found true; Not read or not run; What became of each finding; then one section per later check.
- **Epic file** (`type, title, parent, covers, invariants, sources, companions, after, refined, risk`): Description, Outcome, Invariants, Requirements, Done when, Boundaries, References.

## 8. Binding rulings and rules

**Operator's words, product Dream** (`docs/dreams/pyforge-machine-setup.md`) [read]:

- :54-56 "we should also have a list of all the machine only / non checked in files that need to be setup on each machine - e.g. the gitconfig, env variable, local claude, cursor, gemini settings etc. this should be part of setting up each machine and operating system to match the rest"
- :66-67 "so that we can settle on bash scripts for all automation"
- :73 "this needs to be designed as a Pyforge-Shared-Resuable-Product"
- :74-75 "we want to have pix install bash,git, gh & python from conda-forge to be able to make sure we have version consistency"
- :76-79 "for bash we want to make sure we configure bashrc and bashprofile so that both human and machine login have the same availability"
- :80-81 "we need to know how to change macos default to bash and how to setup / use a bash cmd for windows instead of poweshell -"
- :82-83 "if we dont want to share it - it should be in the tar.gz so that we always know what the target machines are -"
- :86-89 "we will build them later -- through cursor or duet or gemini -- right no just planning phase work on par with knowledge-pack and pipeline-workbench"

:126-157 (proposals, boundaries) quote no ruling, including "**It never carries** a browser sign-in, a folder trust or a switched-off safety prompt." (:144-145).

**Steward Dream** (`docs/dreams/pyforge-steward.md`) [read]:

- :13064-13065, ruling (eu): "`steward session check` reports a harness's missing folder-trust grant and prints the operator's step. `steward setup` never switches a security prompt off."
- :13062-13063, ruling (et): "The operator's own user-level configuration stays the operator's."
- :13563-13567 "i dont want name clashes / git issues because of casing utf etc across machines and operating systems"; "this repository should always be at ~/UserLocal/Projects/Github/rxm7706/local-recipes for all machines". Syncing Claude memory is out.
- :13607-13618 the words of 2026-12-27. The bash bullet (:13633) is partly a lead reading.
- :13425-13451 the product pattern (section 7).
- :8144, ruling 2026-11-18: macOS is a first-class development host.
- :3719-3720, folded onboarding Dream (not a ruling): steward tooling would cover "shell/PATH setup where relevant".

**Team memory** (`.agents/memory/`) [read]:

- `feedback/the-gitignored-files-env-env-github-secrets-private-and-reci.md:8`: "never print, copy, log or send their values, and share their contents only with an audience the operator names."
- `feedback/estate-env-capabilities-belong-to-steward.md`: environments and libraries are "judged per platform across `linux-64`, `win-64` and `osx-arm64-min`".
- `feedback/when-code-or-a-script-shells-out-to-a-tool-add-the-tool-to-e.md:8`: "add the tool to every pixi environment that runs that code".
- `project/operator-ruling-d15-...md:8`: Cursor's attribution is switched off by the operator.
- `feedback/widen-a-secret-pattern-only-with-negative-tests.md:8`, `build-secret-like-strings-at-run-time.md:8` bind secret tables and fixtures.
- A search finds no record on default shells, `zsh`, PowerShell or folder trust.

## Reuse, replace or leave

[reading]

| Prior art | Verdict | Why |
|---|---|---|
| Row schema, remedy model, reports, exit codes | Reuse the design | No estate import allowed |
| `machine.py` engine | Replace | Fixed paths, estate duties |
| This repository's readiness rows | Leave | Steward's |
| `machine-programs.yaml` (211.8) | Reuse, if its schema serves the product | Two lists drift |
| Baseline forbidden and guard rows | Reuse as a filter, handed in as data | Stops unsafe carry |
| `age` | Reuse | Locked on three systems |
| `steward keys` | Leave | POSIX only, one file, repository-bound |
| Secret pattern shapes | Copy, with negative tests | No import |
| How-to shell files | Replace with marked blocks; migrate old ones | Not idempotent |
| `steward shell-init`, `setup`, `workspace` | Leave | Estate duties |
| Marshal trust writer | Leave; never carry its entries | Dispatch concern |
| Knowledge-packs set and layout | Reuse as model | Closer: a command-line product |

## Collisions

[reading] unless cited.

1. **Program list.** 211.8's file and the Dream's "One list names the programs" (:128) need one schema.
2. **Shell start-up.** The how-to's blocks, `shell-init`'s marker and the product's marked block can meet.
3. **Guide.** 211.9 puts it in the onboarding tutorial; the how-to is a second page.
4. **Folder trust.** A saved Antigravity settings file holds marshal's `trustedWorkspaces` entries; strip them.
5. **Attribution.** `steward setup` writes the same user file a restore would.
6. **Guard files.** An agent cannot restore `.claude/settings.local.json` here.
7. **Outward use.** `AGENTS.md`: nothing about this repository goes to an outside service without an explicit ask. The archive store and publishing need one.
8. **Borrowed code.** `repo_root()` and the flag tree fail or go quiet in a second repository.
9. **Ids.** No prefix is registered; the rule wants one before the first capability line.

## Open questions

1. Does the product own the program-list schema, or read 211's?
2. Which page keeps the manual steps once the product writes them?
3. Does "never carries" (:144-145) become a ruling?
4. How is "a person runs each write" enforced?
5. For a settings file mixing choices and sign-in: whole file, or named keys?
6. How does `age` run: recipient with a hand-moved identity, or passphrase at a terminal?
7. Is the working name final? It fixes folder, tag, prefix and file names.
8. Does `steward init` run the product's command, or gain a probe kind?
