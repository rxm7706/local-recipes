---
sources:
  - recipes/bmad-method/recipe.yaml
  - recipes/bmad-suite/documented_install.py
  - .github/workflows/bmad-recipes.yml
verified: 2027-01-02
---

# Set up BMAD in a new repository

Use this page after the install to make BMAD v7.3 work in a new repository: agents that know your rules, planned tickets, builds that your tests gate, Test Architect for your stack, and, if you want it, a loop that builds tickets without you.

## When to Use This

- You ran steps 1 to 3 of [Install BMAD from conda packages](install-bmad-from-conda-packages.md) in a new project, and not its tests.
- You ask what to commit, what to ignore, and which settings matter.

The repository has code already? Start with [Add BMAD to an existing repository](add-bmad-to-an-existing-repository.md). It sends you to the steps of this page that hold there as well.

Do not use this page on this repository. BMAD in here moves only through `pyforge steward upgrade bmad-core`; see [Upgrade BMAD core](upgrade-bmad-core.md).

Every file and key is in the reference, [BMAD repository configuration](../reference/bmad-repository-configuration.md).

> [!NOTE]
> **Prerequisites:** the install of the official packages, and a coding agent such as Claude Code. Each command block runs in the project's folder. On Windows, use Git Bash.

## Decide what you need

Each part works without the ones below it. Start with the first two rows and add a part when its reason holds.

| Part | Add it when | Leave it out when | Step |
|---|---|---|---|
| Setup, `AGENTS.md` and a test command | always | never | 1 to 5 |
| Tickets | the work has more than one part, or more than one person | one clear change: ask `bmad-agent-dev` for it directly | 7 |
| Test Architect | a failure is expensive, or nobody decided how to test | a small tool whose own tests are enough | 6 |
| The loop | tickets are refined and your tests find a bad change | the tests are thin: a green loop then proves nothing | 8 |
| Evaluations with `bmad-tea-evaluate` | you ship an agent, a skill or an AI feature | the code is deterministic: write tests | [the install page](install-bmad-from-conda-packages.md#keep-test-architects-evaluations-on-these-programs) |
| Skill Forge | agents guess the API of a library that you depend on | the library is well known | [the reference](../reference/bmad-repository-configuration.md#the-optional-modules) |

## Steps

### 1. Ignore what belongs to one person

Add these lines to `.gitignore`:

```gitignore
.pixi/
.claude/settings.local.json
.bmad-loop/archive/
```

BMAD adds its other lines itself: `bmad setup` ignores `*.user.toml` in `_bmad/custom/`, and `bmad-loop init` ignores its runs, its cache and its policy.

### 2. Start the coding agent through pixi

```bash
pixi run claude
```

Any other agent works the same way, for example `pixi run codex`. The skills call `uv`, and the project's environment has it. An agent from a plain shell finds `uv` only when it is installed on the machine; without it, the first command of each skill fails with `uv: command not found`. For an agent in an editor or a desktop app, install it once:

```bash
pixi global install uv
```

### 3. Run the setup

Tell the agent: `/bmad setup`. It asks these questions of the official modules, and writes `_bmad/`:

| Question | Default | Change it when |
|---|---|---|
| Design system | none | you have a brand or component guide; give its path |
| Repository layout | `monorepo`, one repository | the product lives in several repositories |
| Record folder of the creative module | `creative/` | you want those files in another place |
| Record folder of the founder module | `company/` | the same |
| Your voice guide | none | you have a guide for your own writing; the answer is personal |

Test Architect's settings are written without a question. Step 6 changes them.

Commit the result, with the skill folders, so that a clone has the same skills:

```bash
git add -A
git commit -m "Set up BMAD"
```

### 4. Write down how to work here

Ask for `bmad-project-context`. It interviews you, shows a diff, and writes a short `AGENTS.md`: the commands to build and test, the rules that the code cannot show, and where to find things. In a new repository the interview is the whole content, so run it again when the tools have settled.

- Put the details of testing in `TESTING.md`. The build and the review read that file, and the settings of the next steps name it.
- Claude Code reads `CLAUDE.md`. Give it a `CLAUDE.md` whose only line is `@AGENTS.md`, and keep that file when a skill proposes to remove it.

### 5. Say what a good build is

`bmad-agent-dev` builds a story, runs your checks, has the change reviewed and commits it. Name the checks, so that it does not look for them. Put this in `_bmad/custom/bmad-agent-dev.toml`:

```toml
[agent]
persistent_facts = ["file:{project-root}/TESTING.md"]

[workflow]
verify_commands = ["pytest -q"]
review = "medium"
commit = "local"
```

- The project needs the program and one test first: `pixi add pytest`, and a test of the first thing that works. With no test at all, pytest exits 5, and the check fails.
- `verify_commands` replaces the builder's own search. Write every check that has to pass, such as the linter.
- `review` is `none`, `low`, `medium` or `high`. `high` uses more agents and costs more.
- `commit = "local"` commits and never pushes. `"none"` leaves the change for you.

A key that the skill does not know stops the skill. Check the file after each change:

```bash
pixi run uv run _bmad/scripts/resolve_customization.py --project-root . --skill .agents/skills/bmad-agent-dev --check
```

It also fails when `TESTING.md` is missing.

### 6. Fit Test Architect to your stack

The defaults fit a JavaScript product with a browser interface. For another stack, write the differences in a file of your own, never in `_bmad/config.toml`. Put this in `_bmad/custom/config.toml` for a Python service:

```toml
[modules.tea]
test_stack_type = "backend"
test_framework = "pytest"
tea_browser_automation = "none"
tea_use_playwright_utils = "false"
tea_use_pactjs_utils = "false"
tea_pact_mcp = "none"
```

The values are strings, `"false"` too. The reference has a line for [each stack](../reference/bmad-repository-configuration.md#test-architect).

Then connect it to the work. Nothing in `bmad-agent-dev` calls Test Architect, so these are requests that you make:

| When | Ask for | You get |
|---|---|---|
| once, when the architecture is written | `bmad-tea-test-design`, system level | the risks, and what the architecture needs for testing |
| once, when the stack is chosen | `bmad-tea-framework`, "framework and CI" | the test folders, a first test and a pipeline |
| each epic with risk | `bmad-tea-test-design` for the epic | which tests, at which level, in which order |
| before a risky story | `bmad-tea-automate` in red mode | tests that fail until the story is built. They are written as skipped ones: tell the builder to switch each one on, or the checks pass without them |
| after a story | `bmad-tea-automate` | the tests that the build left out |
| the end of an epic | `bmad-tea-trace` | which requirements have a test, and a gate decision |
| a release | `bmad-tea-test-review`, `bmad-tea-nfr`, then `bmad-tea-trace` | the quality of the tests, the evidence, the decision |

Add the test command of the framework to `verify_commands` of step 5. That is the connection that holds on every build.

> [!WARNING]
> A trace `PASS` means that enough requirements have a test: by default all of priority P0, 90 % of P1, and 80 % in all. It does not run the tests. Your pipeline does.

### 7. Plan the work as tickets

For a product, write the documents first, each in a chat of its own: the requirements with John, `bmad-agent-pm`, the screens with Sally, `bmad-agent-ux-designer`, and the architecture with Winston, `bmad-agent-architect`. One feature needs none of them.

Then ask Sofia, `bmad-agent-po`, to write an initiative or an epic from your idea, brief or PRD, and to slice it into stories. She writes the tickets under `_bmad-output/` and sets the active initiative in `_bmad/custom/config.user.toml`, which is yours alone. Commit the tickets; the files hold the status too.

```bash
pixi run uv run _bmad/method/scripts/tickets.py next
pixi run uv run _bmad/method/scripts/tickets.py status
pixi run uv run _bmad/method/scripts/tickets.py trace
```

`next` lists what can start, `status` the whole board, and `trace` the requirements without a story.

Then build one story in a fresh chat, on a branch: `bmad-agent-dev 1.1`. It stops at `built`. You check it, and tell Sofia to mark it `done`. At the end of an epic, run `bmad-retrospective`.

To see a tree before you have one, try BMad's sample in a throwaway project: step 6 of the install page, with the package bmad-method-sample-data.

### 8. Add the loop

The loop runs **bmad-build-auto** for each ready ticket, runs your checks, has the change reviewed and commits it. It needs the newest `bmad-loop`, which the install without `--pinned` gives.

On Windows it also needs psmux and PowerShell 7, which are not in the package, and upstream calls Windows experimental.

> [!WARNING]
> The loop starts your coding agent with all permission prompts off, as you, with your files, your network and your logins. Run it in a container, a virtual machine or an account that holds nothing else.

**Keep its hooks out of the shared settings.** `bmad-loop init` writes hooks that hold the path of this machine. By default they go to `.claude/settings.json`, which teams commit. This sends them to your personal file:

```bash
profile="$(find .pixi/envs/default/share/bmad-loop -path '*/profiles/claude.toml')"
mkdir -p .bmad-loop/profiles
sed 's#^config_path = ".claude/settings.json"#config_path = ".claude/settings.local.json"#' "$profile" > .bmad-loop/profiles/claude.toml
```

The file is a copy of the loop's own profile. Commit it, and make it again after an update of the loop.

**Write the team's policy.** The loop reads `.bmad-loop/policy.toml`, which git ignores. Keep the team's choices in a file beside it, and copy that. Only what differs from the defaults has to be there. Put this in `.bmad-loop/policy.team.toml`:

```toml
[stories]
source = "tickets"

[verify]
commands = ["pytest -q"]

[scm]
isolation = "worktree"
```

- `source = "tickets"` reads the ticket tree. The default reads the plans of BMad v6.
- `commands` is empty by default, and then the loop marks a ticket `done` without a check of its own. Nothing warns you.
- `isolation = "worktree"` builds each ticket in a worktree, not in your checkout.

Later, when the loop builds well, you can let it run Test Architect on each ticket as well. Each step is a session that you pay for, four for each ticket here. Add this to `.bmad-loop/policy.team.toml`:

```toml

[plugins]
enabled = ["tea"]

[plugins.tea]
td_enabled = false
atdd_enabled = false
```

The two that are off, test design and red tests, belong before the code, and the loop runs them after it.

After each change of the team's file, each person copies it again, or the loop goes on with the old one: `cp .bmad-loop/policy.team.toml .bmad-loop/policy.toml`.

A misspelled key is ignored, with no message. Compare each key with the [reference](../reference/bmad-repository-configuration.md#the-loop).

**Set up its builder.** The loop does not read `bmad-agent-dev.toml`. Put this in `_bmad/custom/bmad-build-auto.toml`:

```toml
[workflow]
review = "quick"
persistent_facts = ["file:{project-root}/TESTING.md"]
```

Here `review` is `none`, `quick`, `thorough` or `auto`. The words of `bmad-agent-dev` stop the skill.

**Register, commit and check:**

```bash
cp .bmad-loop/policy.team.toml .bmad-loop/policy.toml
pixi run bmad-loop init
git add -A
git commit -m "Set up the BMAD loop"
pixi run bmad-loop validate
pixi run bmad-loop run --dry-run
```

`validate` names each thing that is missing and exits 0 when nothing is. The dry run prints the order of the tickets and the command of each session, and starts none.

**Start the agent once by hand, the way the loop does.** Accept the trust question, the hooks and the warning about skipped permissions, and leave. A session of the loop cannot answer them, and waits until its time is over. An ordinary start does not show the warning.

```bash
pixi run claude --permission-mode bypassPermissions
```

**Then build one ticket,** on a branch that is not `main`:

```bash
pixi run bmad-loop run --max-stories 1
```

The loop never pushes, and it stops at the end of each epic for a person: `bmad-loop resolve`, with the run's name, goes on from there.

### 9. Let your agents know this setup

The `bmad` skill reads every guide in `_bmad/custom/knowledge/`. Put the reference page there, and it answers questions about this setup from it:

```bash
mkdir -p _bmad/custom/knowledge
curl -fsSL -o _bmad/custom/knowledge/bmad-repository-configuration.md \
  https://raw.githubusercontent.com/rxm7706/local-recipes/main/docs/reference/bmad-repository-configuration.md
git add _bmad/custom/knowledge
git commit -m "Tell the agents how BMAD is configured"
```

Add a guide of your own for what is special here. Give it a `title`, `when` and `tags` at its top; `when` says which question it answers.

### 10. What a colleague does after a clone

```bash
pixi install
pixi run bmad-loop-install
cp .bmad-loop/policy.team.toml .bmad-loop/policy.toml
pixi run bmad-loop init
```

- The skills came with the clone. The newest loop program did not: it lives in `.pixi/`, so the second command gets it again.
- Each colleague starts the agent once by hand, as in step 8.
- For colleagues on Windows, install the skills with `--copy` at the end of the install command, and commit them so. Otherwise the folder for Claude Code holds links, and git for Windows writes links as text files unless Developer Mode and `core.symlinks` are on before the clone.
- Then run `/bmad setup` in the agent, for the questions that are personal, and ask `bmad` to set your active initiative. The loop refuses to run without one.
- Without the loop, the first command and `/bmad setup` are enough.

## Check the result

| Command or question | Good |
|---|---|
| `/bmad status` | the installation is current, and nothing is next |
| `pixi run uv run _bmad/scripts/resolve_config.py --project-root . --check` | `"ok": true` |
| the check of step 5, for each file in `_bmad/custom/` that has a skill's name | `"ok": true` |
| `pixi run uv run _bmad/method/scripts/tickets.py status` | your tickets, no error |
| `pixi run bmad-loop validate` | exit 0 |
| `git status` after all of it | nothing to commit |

## What was run, and what was not

| What | Where |
|---|---|
| The settings of steps 5, 6 and 8, each in its file, with the checks above and the sample tickets | linux-64, linux-aarch64, osx-64, osx-arm64 and win-64: the workflow `bmad-recipes.yml` takes them from this page (run 53249097917). Nothing was missing but the coding agent, and psmux on Windows |
| Step 1, the commands of step 8 up to the dry run, and step 10 in a second clone | linux-64, by hand |
| Step 3 | its script, with the default answers, and not the conversation |
| Step 9 | with a copy of the file, and not with `curl` |
| A conversation with an agent: `bmad-project-context`, Sofia, a build, Test Architect; and the loop itself | not run; taken from the skills and the documents of each project |
| The loop with `permission_mode = "sandboxed"` | only its dry run. This mode denies the network, and the build skill fetches a Python package at its start, so a session may stop there |
