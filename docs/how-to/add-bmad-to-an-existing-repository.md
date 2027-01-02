---
sources:
  - recipes/bmad-method/recipe.yaml
  - recipes/bmad-suite/documented_install.py
verified: 2027-01-01
---

# Add BMAD to an existing repository

Use this page to put BMAD v7.3 into a repository that already has code, tests, a pipeline and rules, without a change to any of them that you did not choose. It covers a project that still runs BMad v6 as well.

## When to Use This

- The repository has years of code, its own environment and its own pipeline.
- It may have an `AGENTS.md`, a `CLAUDE.md`, hooks or skills of its own.
- It may hold a BMad v6 project: read [From BMad v6](#from-bmad-v6) before step 1.

For an empty repository, use [Set up BMAD in a new repository](set-up-bmad-in-a-new-repository.md). Do not use this page on this repository; see [Upgrade BMAD core](upgrade-bmad-core.md).

> [!NOTE]
> **Prerequisites:** pixi and git, and a clean working tree. Each command block runs in the repository's root folder. On Windows, use Git Bash.

## What BMAD adds, and what it changes

| Path | What happens |
|---|---|
| `_bmad/`, `_bmad-output/`, `skills-lock.json` | new. A `_bmad/` that is there already is a BMad project. With a folder `bmm` or `core` in it, it is v6: see [From BMad v6](#from-bmad-v6). With `method` in it, it is v7: ask `/bmad status`, and go on with step 3 |
| The skill folders of the agents | new skills beside yours. Your own skills stay as they are |
| `pixi.toml`, `pixi.lock` | new, or a new environment in the one you have |
| `AGENTS.md`, `CLAUDE.md` | nothing, until you ask for `bmad-project-context` and approve its diff |
| `.gitignore`, `.gitattributes` | `pixi init` and `bmad-loop init` add lines |
| `.claude/settings.json` | `bmad-loop init` adds hooks, keeps yours, and writes the file out again. Step 8 keeps it out |
| Your pipeline | nothing, until you ask for `bmad-tea-framework`. Choose its `update`, never `replace` |

## Steps

### 1. Work on a branch

```bash
git switch -c add-bmad
```

Commit after each step. Then the difference to your trunk shows all of it. To undo more than the files in git, see [Take BMAD out again](#take-bmad-out-again).

### 2. Give BMAD an environment of its own

Do not put BMAD into the environment of your product. A pin there changes what you get, without an error: beside Node.js 20, the solve takes Test Architect 4.11 in place of 5.0.

Without a `pixi.toml`, make one. `--format pixi` keeps pixi out of your `pyproject.toml`:

```bash
pixi init --format pixi
```

Then replace the whole text of the new `pixi.toml` with this. If the repository uses pixi already, keep your file: add the table `[feature.bmad.dependencies]`, and the line `bmad = …` to your `[environments]`:

```toml
[workspace]
name = "shop"
channels = ["conda-forge"]
platforms = ["linux-64", "osx-arm64", "win-64"]

[feature.bmad.dependencies]
bmad-method = ">=7.3"
bmad-loop = "*"
bmad-eval-quality = "*"
bmad-method-test-architecture-enterprise = ">=5"

[environments]
bmad = { features = ["bmad"], no-default-feature = true }
```

- Name each platform that somebody works on. `pixi init` writes only the one of this machine.
- This environment has no tools of your product, and its `python` and `node` come first. So a check has to bring its own environment: `./mvnw verify`, `uv run pytest -q`, or `pixi run -e default pytest -q`. Plain `pixi run` stays in the environment of BMAD.
- From here on, each BMAD command is `pixi run -e bmad …`, and each path `.pixi/envs/default/` in the other pages is `.pixi/envs/bmad/`.

```bash
pixi run -e bmad bmad-install-all -t claude-code,universal --no-telemetry
```

Add `--pinned` for released versions, and see the [note on the loop](install-bmad-from-conda-packages.md#2-install-the-official-packages).

### 3. Keep your tools off the new folders

The skills are some 10 MB of Markdown and Python that is not yours to fix. In a trial, `ruff check .` with its default rules went from 0 findings to 588. Exclude these folders from linters, formatters, type checks, spell checks, coverage, secret scans and licence scans, in the tools and in the pipeline:

```text
.agents/
.claude/
_bmad/
_bmad-output/
```

For ruff, in `pyproject.toml`:

```toml
[tool.ruff]
extend-exclude = [".agents", ".claude", "_bmad", "_bmad-output"]
```

pre-commit gives the names of changed files to its hooks, and some tools then pass over their own exclusion. Put this at the top of `.pre-commit-config.yaml`. If the file has an `exclude` there already, join the two patterns with `|`, because only one counts:

```yaml
exclude: '^(\.agents|\.claude|_bmad|_bmad-output)/'
```

It leaves out your own files in those folders as well. Look at your packaging and your container build too: none of the folders belongs in a release.

Add the three lines of [step 1 of the new-repository page](set-up-bmad-in-a-new-repository.md#1-ignore-what-belongs-to-one-person) to `.gitignore`.

### 4. Run the setup

Start the agent with `pixi run -e bmad claude`, and tell it `/bmad setup`. The five questions are in [step 3 of the new-repository page](set-up-bmad-in-a-new-repository.md#3-run-the-setup). Two of them have another answer here:

- **Design system:** give the path of the guide that you have.
- **Repository layout:** say so if the product lives in several repositories.

Then commit.

### 5. Bring your rules along

Ask for `bmad-project-context`. It reads your `AGENTS.md`, `CLAUDE.md` and editor rules, tries each command and path in them, and shows for each line whether it keeps, rewrites, moves or deletes it. Nothing changes before you approve the diff.

- Refuse a deletion that you do not understand. Ask for its reason.
- Keep a `CLAUDE.md` with the line `@AGENTS.md`, because Claude Code reads only that file.
- Your team maintains a good `AGENTS.md`? Then leave this step out.
- Do not ask for a description of the whole repository. The agents read the code, which is never out of date.

Write `TESTING.md` if there is none: how to run the fast tests, the slow ones, and what they need.

### 6. Make one small change first

1. Ask `bmad-walkthrough` for the area that you will change, or `bmad-deep-recon` for a cited answer from the code and its history.
2. Set the checks of a good build: [step 5 of the new-repository page](set-up-bmad-in-a-new-repository.md#5-say-what-a-good-build-is). Use the command that your pipeline runs. For a slow suite, name the fast part, and let the pipeline run the rest.
3. Ask `bmad-agent-dev` for a small change, such as a test that holds the present behaviour of that area.

The builder follows the patterns that it finds. Say so in the request when one of them has to end. It asks before it works on `main` or `master`; a trunk of another name has no such guard.

Ask Winston, `bmad-agent-architect`, for an agent-readiness assessment only when inconsistent patterns or missing tests slow the builds down.

### 7. Measure your tests, then add gates

Set Test Architect to your stack: [step 6 of the new-repository page](set-up-bmad-in-a-new-repository.md#6-fit-test-architect-to-your-stack). Then, in this order:

1. `bmad-tea-trace` on what exists. Give it requirements or an API description. Without them it guesses the journeys from the code, and decides `CONCERNS` at best unless it is very sure.
2. `bmad-tea-test-review`, one folder of tests at a time.
3. `bmad-tea-test-design` for the areas with the most regressions, then `bmad-tea-automate` for the gaps with the highest risk.
4. `bmad-tea-framework` for the pipeline. Ask for "CI only". Asked for a framework alone, it stops where it finds a browser test set-up or a full backend suite. It finds GitHub, GitLab, Jenkins, Azure DevOps, Harness and CircleCI by their files; `ci_platform` under `[workflow.ci]` in `_bmad/custom/bmad-tea-framework.toml` says it for the others.

Make no gate required before this baseline exists, or old findings block new work. For a check on pull requests, `tea-test-review` looks only at what the change brings:

```bash
pixi run -e bmad tea-test-review --github --pr "$PR_NUMBER" --agent claude --output test-review.md --json test-review.json
```

Jenkins and other servers give it the branch and the result file in place of GitHub, and post the comment themselves:

```bash
pixi run -e bmad tea-test-review --base origin/main --agent claude --output test-review.md --json test-review.json --comment-out comment.md
```

It calls a model for each pull request, and passes when no test changed, unless you add `--fail-on-skip`.

> [!WARNING]
> On Claude Code, `bmad-tea-framework` offers a hook that checks a test file when it is written. It reads the whole file, so old findings stop the agent, which then rewrites old tests. Exclude the old folders in `.tea/enforce-config.json`, or refuse the hook.

### 8. Plan, and add the loop, when the small changes work

- **Plans that you have:** give Sofia, `bmad-agent-po`, the PRD, brief or notes that exist. She makes tickets from them. She publishes to GitHub issues, Jira or Linear, but does not take over an existing tracker as a whole.
- **Tickets and the loop:** steps 7 and 8 of the [new-repository page](set-up-bmad-in-a-new-repository.md#7-plan-the-work-as-tickets), with the environment's name in the commands and in the path of the profile.
- **Your agents and your colleagues:** [step 9](set-up-bmad-in-a-new-repository.md#9-let-your-agents-know-this-setup) and [step 10](set-up-bmad-in-a-new-repository.md#10-what-a-colleague-does-after-a-clone) of that page. The first command of step 10 is `pixi install -e bmad` here.

The loop meets more in an old repository. Before the first run:

| You have | Do this |
|---|---|
| Hooks of your own | they run in the sessions of the loop too. One that asks a question, or that blocks the end of a session, stops a run |
| A protected `main` | work on a branch. The loop commits there and never pushes; you open the pull request |
| Files that a test run leaves behind | ignore them first. The loop refuses to start with an untracked file, and commits what a session leaves |
| A slow test suite | raise `command_timeout_min` under `[verify]` and `session_timeout_min` under `[limits]` |
| Tests that need a database or a service | name a health check in `probes` under `[environment]`, so that a service that is down is not counted against the ticket |
| An `.env`, a virtual environment or a `node_modules` that the tests need | name a file in `worktree_seed` under `[scm]`, and let the check install the rest, as in `npm ci && npm test`. A worktree has only what git tracks |
| Commits that must have a form | set `commit_message_template` under `[scm]` |

## From BMad v6

BMad v7 is not an update in place: other skills, other files, another way to plan.

| Your project | Do |
|---|---|
| v6.5 to v6.12, with plans to keep | go on below |
| v6.0 to v6.4 | start new at the end of an epic, and give the old documents to Sofia. Two migrations are not worth it |
| In the middle of an epic | finish it first |
| Game Dev Studio | stay on v6: it has no module for v7 |

1. **Save the old state.** On the branch of step 1, commit `_bmad/` and `_bmad-output/` as they are, before any install. That commit is the way back.
2. **Install.** Step 2 works over v6 and replaces its skills. Before it, `bmad-method install` and `bmad-method status` say that they found v6.
3. **Run the setup.** `/bmad setup` writes the new files. Then it lists what v6 left: old files, old settings, and overrides for skills that are gone. Do not agree to the clean-up yet.
4. **Move the settings of Test Architect, then clean up.** With a version before 5, run `/bmad migrate tea` first: the clean-up calls those settings unused. The clean-up asks before it deletes, and keeps a copy in a folder whose name starts with `.v6-v7-migration-backup`.
5. **Move the plans.** `/bmad migrate method` turns them into a ticket tree. It writes a plan first and waits for your yes. Check its report, then `tickets.py status`.
6. **Move the settings of the build skills by hand.** `bmad-agent-dev` does not read the files of the old ones, and words have changed: review is `low`, `medium` or `high` there.
7. **Look for the old paths** in your scripts and your pipeline. The migration lists them and changes none.
8. **Point the loop at the tickets:** `source = "tickets"` in its policy.

Then go on with step 3 of this page.

## Take BMAD out again

`_bmad-output/` stays: your plans and decisions are in it. The commands touch only the skills that `skills-lock.json` names, so your own stay. Look at that list first if you installed skills that are not BMAD's.

1. End the loop's runs. `list` names them. Stop each one that is live, and save the work that you want from its worktree. `clean` leaves paused and broken runs alone, so delete those by name. Put the name in place of `RUN`:

   ```bash
   pixi run -e bmad bmad-loop list
   pixi run -e bmad bmad-loop stop RUN
   pixi run -e bmad bmad-loop delete RUN
   pixi run -e bmad bmad-loop clean --hard --retain 0
   pixi run -e bmad bmad-loop cleanup
   ```

2. Remove the skills and the files:

   ```bash
   for skill in $(pixi run -e bmad python -c 'import json; print(*json.load(open("skills-lock.json"))["skills"])'); do
     git rm -rq --ignore-unmatch ".agents/skills/$skill"
   done
   git rm -rq --ignore-unmatch _bmad .bmad-loop skills-lock.json
   ```

   The skill folder of Claude Code holds the same names, as links or as copies. Run the same `git rm` for them there: a link that stays points to nothing.

3. Take the BMAD parts out of `pixi.toml`, `.gitignore`, your linters' exclusions and `AGENTS.md`, and run `pixi install`. Commit.
4. Each person deletes what git does not hold: the hooks whose command holds `bmad-loop relay` in `.claude/settings.local.json`, and the folders `_bmad/` and `.bmad-loop/`. The loop's state in the home folder, `~/.local/state/bmad-loop`, serves every project on the machine.

## Check the result

The checks are those of the [new-repository page](set-up-bmad-in-a-new-repository.md#check-the-result), with `-e bmad`. And two more:

- Your own tests, linters and pipeline give the same result as before.
- The difference to your trunk, without the folders of step 3, shows only what you chose.

## What was run, and what was not

| What | Where |
|---|---|
| Steps 1 to 3 and the loop's files of step 8 in a trial repository with a Python package, tests, `AGENTS.md`, `CLAUDE.md`, a skill and hooks of its own. Its skill, its two rule files and its shared settings did not change | linux-64, by hand |
| The setup of step 4 | its script, with the default answers, and not the conversation |
| Test Architect 4.11 beside Node.js 20, and 5.0 in an environment of its own | linux-64, by hand |
| From v6: a project made with 6.12.4, the install over it, the list of leftovers and the clean-up with its copy | linux-64, by hand |
| Step 2 of the removal, in a clone with a skill of its own, which stayed | linux-64, by hand |
| Every conversation with an agent: `bmad-project-context`, the builds, Test Architect, `bmad migrate` | not run; taken from the skills and the documents of each project |
| A real repository with years of code, and the loop in one | not run |
