# T5 estate prior art — digest

What this repository already holds that the product starts from, or must not copy. Every line was read in the tree on
2026-12-25 at `main` commit `b1a21b80` unless it carries another mark. Marks: **[read]** the author opened the line or
ran the command on that date; **[analysis]** taken from the planning session's working record of 2026-12-25 (its
sections 1 to 8 and 14 to 17), which the author read and did not re-open in the tree; **[reading]** the author's
reading, not a fact.

## Q1 What the estate holds today

- Seven knowledge bases sit under `.claude/docs/`, 9,233 lines: BMAD v7, conda-forge upstream, EGM, Kedro, the Kedro
  ecosystem, Kedro-Viz and Vizro. [read: `ls`, `wc -l`]
- No harness loads that folder by itself. Each one reaches a knowledge base through three pointers: the team-memory
  index, a hub, one record, then the file. [analysis, section 1.1]
- One of the seven has a currency check:
  `.agents/skills/conda-forge-expert/tests/meta/test_upstream_snapshot_currency.py`, 167 lines. It reads five pins from
  three kinds of file: the highest version of a package in `pixi.lock`, a specifier and the `requires-pixi` floor in
  `pixi.toml`, and the first `python_min` of `conda_build_config.yaml`. It compares them with the snapshot's
  `verified-against:` record, needs no network, and its failure message names the pin, both versions and the next
  step. [read: the file's docstring and lines 30 to 60]
- The other six have no frontmatter, so nothing a machine can read says what they were verified against.
  [analysis, section 1.3]
- Nothing watches upstream releases of the tools the knowledge bases describe. [analysis, section 1.3]
- Each page carries its own refresh section, in two conventions (a dated addendum, or a rewrite of the changed
  parts), and its own set of marks. [analysis, section 1.4]

## Q2 The first plan (on `main` since pull request 44, nothing built)

- Scribe's architecture spine holds the pack contract as decision AD-10: layout, record, questions, registry, the join,
  the check, marks, tests of the standard, pages, growth, scaffold, coverage, proof and the names other stations use.
  It is the lead session's design of 2026-12-25, revised after one validation and two reviews.
  [read: `architecture-pyforge-scribe-2026-07-25.md`, `### AD-10`]
- AD-10 names these places, all of this estate: `.agents/skills/<pack>/` with the suffix `-knowledge`; the registry
  `docs/governance/pyforge-knowledge-packs.toml`; six kinds of pin source (`lock`, `pixi-toml`, `skills-lock`, `module-set`,
  `plugin-commit`, `conda-build-config`); the check `scripts/knowledge_currency_check.py`; the page generator
  `scripts/docs_knowledge_pages.py`; the scaffold `scripts/knowledge_pack_new.py` with its template folder; the proof
  `scripts/knowledge_proof.py`; scribe's meta-test `test_knowledge_pack_standard.py`; the group `knowledge` of
  `docs/governance/estate-skills.toml`; the library catalog `docs/reference/library-llms-full.md`. [read: AD-10]
- Five capabilities carry tooling: SCRIBE-CAP-47 (registry, check, runbook), SCRIBE-CAP-49 (one command lays a pack),
  SCRIBE-CAP-50 (proof), DOCTOR-CAP-116 (upstream watch) and MARSHL-CAP-315 (the seed lays the pattern).
  [read: the three initiative tickets]
- Ten entries are held by a blocking `unknown` that asks whether the product's Spec keeps them as written: scribe
  50.1, 51.1, 51.2, 52.2, 52.3, 54.1, 54.2 and 55.1, doctor 90.1 and marshal 143.1.
  [read: each epic's `tickets.toml`]
- Entries of the first plan with no such `unknown`: scribe 50.2 (the other four packs; it waits behind 50.1), 52.1
  (recall), 53.1, 53.2 and spike 53.3; steward 181.1 and 181.2; mason 53.1; two bug entries and one spike.
  [read: `tickets.toml` of scribe Epics 50 and 52; analysis, section 14.3, for the rest]

## Q3 Where the estate holds a version

The product's first user holds versions in more than one lock, which is the Dream's question 9 seen from inside.

| Where | Shape | What a pin there means | Read |
|---|---|---|---|
| `pixi.lock` | YAML, `version: 7`, 78,672 lines, 34 environments, three platforms | One package can stand at different versions in different environments: on this date `pandas` stood at 2.3.3 in two environments, at 3.0.6 in five and at 3.1.2 in one | [read: head of the file, and a parse of every environment] |
| `pixi.toml` | TOML | A specifier or a floor, such as `requires-pixi = ">=0.85.0"` | [read: line 10] |
| `skills-lock.json` | JSON, `version: 2`, written by the Skills CLI: per skill `source`, `ref`, `commit`, `sourceType`, `skillPath`, `computedHash` | A tag and the commit it resolved to | [read: head of the file] |
| `docs/governance/bmad-module-set.toml` | TOML, `[[source]]` rows with `repo`, `ref`, `commit` | A release tag of a module, such as Skill Forge `v14.2.0` | [read: lines 186 to 190] |
| `conda_build_config.yaml` | YAML | The first value of a key, such as `python_min` | [read: the currency test's docstring] |
| `.claude/settings.json` | JSON; the `ref` of a plugin's source | A commit, which AD-10 names `plugin-commit` and compares with the commit that the newest matching tag points to | [read: AD-10; the file, lines 48 to 54] |

- [reading] Five of the six are a key in a TOML, JSON or YAML file. Only the first is a package lock;
  `skills-lock.json` is a lock of skills. A reader that follows a key path in a structured file covers the five
  without knowing this estate, if it can choose one row of a list, such as one `[[source]]` of the module set.

## Q4 Machinery the product can learn from, and must not import

- `scripts/skill_lock_check.py`: one real tree, `.agents/skills/`, and only links in `.claude/skills/` and
  `.devin/skills/`. The Skills CLI is given three ids: `claude-code`, `devin` and `universal`, which is
  the CLI's id for `.agents/skills/`; the docstring says that the other five harnesses read that folder. A skill is either locked in `skills-lock.json` or named in a
  group of `docs/governance/estate-skills.toml`. On this date `.agents/skills/` and `.claude/skills/` each held 118 entries and `.devin/skills/` 117.
  [read: the script's docstring; `ls | wc -l`]
- `scripts/harness_live_probe.py`: it never starts a harness by itself. `--run` refuses without `--operator-ask`, and
  the ask is recorded in the result. `--grade` reads a transcript that a person captured by hand, because "none of
  codex, gemini, copilot or devin has a structured-output reader recorded here". Its docstring also notes that
  "Cursor's and Antigravity's launches have no flag that disables their read tools". It probes four surfaces and no
  knowledge surface. [read: lines 28 to 46 and 79]
- On 2026-12-19 three harnesses had a binary on the operator's machine: Claude Code, Cursor (`cursor-agent`) and
  Antigravity (`agy`). Codex, Gemini CLI, GitHub Copilot and Devin were absent, and no live run of any harness was on
  record. [read: `docs/how-to/configure-your-coding-agent.md`, lines 157 to 165] The planning session's record adds
  that only Claude Code's import of the team-memory index has been seen working. [analysis, section 1.1]
- `marshal seed` has six classes of artifact. One is `referenced`: the seed verifies that a dependency is present and
  at or above a floor, and never installs it. The bundled manifest holds 31 entries, 8 of them referenced. The seed
  probes four tools as a command on the path (`copier`, `pixi`, `tmux`, `bmad-loop`) and every other such
  dependency as a conda package of the repository's environments.
  [read: `seed/templates/manifest.yaml` line 11; `seed/detect/referenced_deps.py`, docstring and lines 60 to 65]
- Marshal Story 143.1 carries an open question of its own: the seed's manifest has no kind for a folder of several
  files or for a whole file it does not render. [read: the entry's `unknown`]
- Skill Forge, a BMAD module, is installed at `v14.2.0`. Its skills make a skill from source code or a package name,
  audit a skill for drift against its source code, update it, test its completeness and export it into `AGENTS.md`.
  They are workflows that a model follows. Its audit compares a skill with the upstream source; none of its skills
  reads this repository's lock. [read: the module set, and the head of four `SKILL.md` files; the workflows were not
  read to their end]
- Scribe's package may name no harness folder (`test_no_harness_skill_path.py`), which is why AD-10 made the scaffold
  and the proof scripts and not scribe commands. [analysis, section 14.2; the test file exists, read]
- Size limits that bind the estate and would bind any repository with many skills: 118 skill folders, about 31,000
  characters of descriptions, shown cut short by Claude Code; `AGENTS.md` at 16,251 of 16,384 bytes.
  [analysis, section 1.6]

## Q5 What the product must leave behind

- [reading] Everything in Q2 that is a path, a group, a station or a catalog of this estate. The pattern for products
  says the folder "imports nothing of the estate and reads nothing outside itself"
  (`docs/dreams/pyforge-steward.md`, entry of 2026-12-25).
- [reading] The estate's own packs. The operator's ruling 12 of the product's Dream ends: "none of this estate's own
  packs".
- [reading] Recall. The first plan gives it to scribe (Story 52.1, not held), and the Dream's question 16 leaves a
  search of the product's own unruled.

## Not read

- The Skill Forge workflows beyond their first lines, and what its audit costs to run.
- The four lane reports under `~/.cache/pyforge-recon/kb-reach-2026-12-25/` beyond lane C's sections 3 and 4.
