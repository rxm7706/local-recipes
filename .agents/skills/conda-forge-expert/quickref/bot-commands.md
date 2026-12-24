# Conda-Forge Bot Commands

Commands for interacting with the conda-forge bot in GitHub pull requests and issues.

## @conda-forge-admin Commands

Use these commands by commenting on a PR or issue in a conda-forge feedstock or staged-recipes.

### CI Management

```
@conda-forge-admin, please rerender
```
Regenerates the CI configuration files (`.azure-pipelines/`, `.github/workflows/`, etc.) using conda-smithy. Use after changing `conda-forge.yml` or to pick up infrastructure updates.

```
@conda-forge-admin, please restart ci
```
Restarts all CI jobs. Useful when a transient failure occurs (network issues, timeouts, etc.).

```
@conda-forge-admin, please lint
```
Runs the recipe linter on the PR.

### Recipe Modifications

```
@conda-forge-admin, please add noarch: python
```
Adds `noarch: python` to the recipe.

```
@conda-forge-admin, please update version
```
Triggers an automatic version update check.

```
@conda-forge-admin, please convert to v1
```
In a feedstock issue title or a PR comment: converts the recipe to `recipe.yaml` with conda-recipe-manager. Review the result before merging (SKILL.md G87, G93).

### Team Management

```
@conda-forge-admin, please add user @username
```
Adds a user as a maintainer to the feedstock.

```
@conda-forge-admin, please remove user @username
```
Removes a user from the feedstock maintainers.

```
@conda-forge-admin, please update team
```
Syncs the team membership based on the recipe's `extra.recipe-maintainers` list.

```
@conda-forge-admin, please ping team
@conda-forge-admin, please ping conda-forge/<team>
```
Has the admin bot mention the repo's team, or the named team, when you cannot mention it yourself.

### Automerge

```
@conda-forge-admin, please add bot automerge
```
Enables automatic merging of bot-created PRs (version updates, migrations).

```
@conda-forge-admin, please remove bot automerge
```
Disables automatic merging.

### Archiving a Feedstock

No admin command archives a repository. Open an issue on the feedstock first (CC the maintainers and `@conda-forge/core`), then a PR to `conda-forge/admin-requests` adding `requests/<package>-archive.yml`:

```yaml
action: archive
feedstocks:
  - <name without -feedstock>
```

## Review Team Mentions

When a staged-recipes PR is ready, mention the team for its language in a new comment (`@conda-forge/help-python, ready for review!`):

| Language | Review team |
|----------|-------------|
| c/c++ | `@conda-forge/help-c-cpp` |
| go | `@conda-forge/help-go` |
| java | `@conda-forge/help-java` |
| Julia | `@conda-forge/help-julia` |
| nodejs | `@conda-forge/help-nodejs` |
| perl | `@conda-forge/help-perl` |
| python | `@conda-forge/help-python` |
| python/c hybrid | `@conda-forge/help-python-c` |
| python/rust hybrid | `@conda-forge/help-python-rust` |
| r | `@conda-forge/help-r` |
| ruby | `@conda-forge/help-ruby` |
| rust | `@conda-forge/help-rust` |
| other | `@conda-forge/staged-recipes` |

A first-time contributor cannot mention a team: use `@conda-forge-admin, please ping team`.

`@conda-forge/core` mentions the core team (use sparingly, for important issues).

## Bot Configuration in conda-forge.yml

Configure bot behavior in `conda-forge.yml`:

```yaml
bot:
  # Enable automerge for bot PRs
  automerge: true

  # Inspection level for version updates
  inspection: hint          # hint, update, disabled

  # Check if package is solvable
  check_solvable: true

  # Extract run dependencies from wheel metadata
  run_deps_from_wheel: true
```

### Inspection Levels

| Level | Description |
|-------|-------------|
| `hint` | Generates hints about the requirements; changes nothing (default) |
| `update` | Updates the recipe's requirements in the version PR |
| `disabled` | No hints and no updates |

### Selecting a CI Provider per Platform

The keys are build platforms. A platform that `build_platform` cross-builds needs no `provider` line.

```yaml
# conda-forge.yml
provider:
  linux_aarch64: default        # turn on a native ARM leg (GitHub Actions)
  # linux_64: github_actions    # default
  # osx_64: azure               # default
  # win_64: github_actions      # default
```

Rerender after editing (`conda-smithy rerender` or `@conda-forge-admin, please rerender`) so the generated CI files match.

### Excluding Erroneous Upstream Versions

```yaml
# conda-forge.yml — keep the bot from picking up bad upstream tags
bot:
  version_updates:
    exclude:
      - "1.0.0rc1"
      - "1.0.0+post"
```

## PR Checklist

Use the live template, never a hand-written list: fetch `.github/pull_request_template.md` from `conda-forge/staged-recipes` and tick its boxes ([G63](../SKILL.md)).

## Common Bot Issues

### "Rerender failed"

The bot couldn't regenerate CI files. Try:
1. Run `conda-smithy rerender` locally
2. Push the changes
3. Comment `@conda-forge-admin, please rerender` again

### "CI timed out"

```
@conda-forge-admin, please restart ci
```

### "Missing review"

```
@conda-forge/staged-recipes, ready for review!
```

### "Merge conflict with migrations"

```
@conda-forge-admin, please rerender
```

## Autotick Bot

The autotick bot automatically creates PRs for:
- Version updates
- Dependency migrations
- Infrastructure updates

### Closing Bot PRs

If a bot PR is incorrect, close it with the GitHub button; no admin command does it.

### Regenerating Bot PRs

If the bot PR needs updating:
```
@conda-forge-admin, please rerun bot
```
