# Feedstock Maintenance Guide

Complete guide for maintaining conda-forge feedstocks after initial package submission.

## Maintenance Git Workflow

*From `git-workflow-and-versioning` + `ci-cd-and-automation`. Apply these disciplines to all maintenance PRs.*

### Branch Discipline

Every maintenance change gets its own branch — never commit directly to `main`:

| Change Type | Branch Name Pattern | PR Size Rule |
|-------------|-------------------|--------------|
| Version bump | `update-v1.2.3` | One package per PR |
| Dependency pin | `pin-numpy-2.0` | One dependency group per PR |
| Recipe migration | `migrate-to-v1` | One feedstock per PR — never bundle |
| Bug fix | `fix-build-linux` | Smallest possible change |
| Rerender | `rerender-ci-update` | CI files only — no recipe changes |

### Commit Message Convention

```
<type>: <one-line summary>

# Types:
# update  — new upstream version
# fix     — build/test fix
# pin     — dependency version change
# maint   — infrastructure / rerender
# migrate — format migration (meta.yaml → recipe.yaml)
```

Example: `update: bump numpy to 2.1.0, reset build number`

### Understanding the conda-forge CI/CD System

The bot and CI form an automated pipeline. Understand what each component checks:

| Stage | Tool | Triggers | What it checks |
|-------|------|---------|----------------|
| Lint | conda-smithy | PR open/push | Recipe policy, required fields |
| Solve | conda-build/rattler-build | Every build | Dependency availability across platforms |
| Build | GitHub Actions; Azure Pipelines for `osx_64` (conda-smithy defaults) | Every push | Compilation, packaging |
| Test | conda test / rattler-build test | Post-build | Import, CLI, file presence |
| Automerge | cf-autotick-bot via GitHub Actions | After CI green | Version updates only |

**Shift-left principle**: run `pixi run lint` and `python build-locally.py` before pushing — catching failures locally is faster than waiting for CI.

### When to Rerender vs. Edit

- **Rerender** (`conda-smithy rerender`): when CI YAML files are out of date, after adding a new platform, or when the bot requests it. Never edit `.azure-pipelines/` or `.github/workflows/` by hand.
- **Edit recipe**: when changing package content, version, or requirements.
- **Never mix**: a rerender PR and a recipe change PR should be separate.

### Merging Rerender PRs — gh CLI Needs `workflow` OAuth Scope

Any feedstock PR that touches `.github/workflows/conda-build.yml` (and every rerender does — the bot regenerates that file) cannot be merged via `gh pr merge` unless the active gh OAuth token carries the `workflow` scope. The error signature is unambiguous:

```
GraphQL: refusing to allow an OAuth App to create or update workflow
`.github/workflows/conda-build.yml` without `workflow` scope (mergePullRequest)
```

The web-UI merge button works without this scope (browser session uses a different auth path). For `gh pr merge` to work:

1. **Inspect current scopes**:
   ```bash
   gh auth status
   # ✓ Logged in to github.com account <user> (GH_TOKEN)
   #   Token scopes: 'gist', 'read:org', 'repo'    ← workflow missing
   ```

2. **Two ways to fix**:
   - **Refresh interactively** (browser flow): `gh auth refresh -s workflow`
   - **Generate a new PAT** with `workflow` scope at https://github.com/settings/tokens and update wherever `GH_TOKEN` / `GITHUB_TOKEN` env vars are sourced from (typically a project `.env`, `~/.bashrc`, or `~/.config/gh/`).

3. **`GH_TOKEN` env var silently overrides the keyring token** — even if `gh auth login` stored a scope-rich token in the keyring, the env var (often loaded from a project `.env`) takes precedence and may lack the needed scope. `gh auth status` shows both: the active one is marked `Active account: true`. If the keyring token has `workflow` and the env-var one doesn't, the simplest fix is to comment the `GH_TOKEN=...` (and `GITHUB_TOKEN=...`) line in the `.env` so gh falls back to the keyring.

4. **The PR may also be in draft state** even after rerender — the bot sometimes leaves PRs draft after a recipe push that contained the original recipe changes plus an automatic rerender follow-up. Mark ready before merging:
   ```bash
   gh pr ready <PR#> --repo conda-forge/<feedstock>
   gh pr merge <PR#> --repo conda-forge/<feedstock> --merge --admin
   ```

5. **Token-rotation hygiene**: if a token value was exposed in any session log (chat, terminal recording, shared SSH session), rotate it at https://github.com/settings/tokens regardless of whether it had elevated scope. The fingerprint `gho_...` (24+ chars) identifies it in transcripts.

---

## Maintainer Responsibilities

As a feedstock maintainer, you are responsible for:

1. **Version Updates** - Keep package current
2. **Bug Fixes** - Address build/test issues
3. **Dependency Updates** - Handle migrations
4. **User Support** - Respond to issues
5. **Security** - Address vulnerabilities promptly

## Version Updates

### Automatic Updates (Recommended)

The conda-forge bot automatically creates PRs for new versions.

**Enable automerge:**
```yaml
# conda-forge.yml
bot:
  automerge: true
  inspection: hint
  run_deps_from_wheel: true
```

**Inspection levels:**
| Level | Description |
|-------|-------------|
| `hint` | Generates hints; the recipe's requirements stay as written |
| `update` | Updates the recipe's requirements in the version PR |
| `disabled` | No hints and no updates |

### Special Cases

- Upstream with no usable version: `0.0.0.YYYY.MM.DD`, the date of the pinned commit.
- The bot stops opening version PRs when a feedstock has three or more open ones; merge or close them.
- LTS branch: on `main`, set `bot.abi_migration_branches: ["v3.10.x"]` in `conda-forge.yml` so the branch gets migrations.

### Manual Version Updates

```bash
# 1. Clone feedstock
git clone https://github.com/conda-forge/my-package-feedstock
cd my-package-feedstock

# 2. Create branch
git checkout -b update-version

# 3. Update recipe
# Edit recipe/recipe.yaml or recipe/meta.yaml:
# - Update version
# - Update sha256
# - Reset build number to 0

# 4. Get new hash
curl -sL "https://files.pythonhosted.org/packages/source/m/my-package/my-package-NEW_VERSION.tar.gz" | sha256sum

# 5. Commit and push
git add recipe/
git commit -m "Update to version X.Y.Z"
git push origin update-version

# 6. Create PR
gh pr create --title "Update to X.Y.Z"
```

### Version Update Checklist

- [ ] Update version number
- [ ] Update source hash
- [ ] Reset build number to 0
- [ ] Check if dependencies changed
- [ ] Check if build process changed
- [ ] Update patches if needed

## Build Number Management

### When to Increment

Increment build number (don't reset to 0) when:
- Fixing recipe without version change
- Adding/removing dependencies
- Changing build configuration
- Applying patches
- Rebuilding for a migration (version unchanged)

```yaml
build:
  number: 1  # Was 0, incremented for fix
```

### When to Reset

Reset to 0 when:
- Updating package version

## Handling Migrations

### What are Migrations?

Migrations update packages for:
- Compiler updates (GCC 12 → 13)
- Python version additions (3.12 support)
- Dependency ABI changes (OpenSSL 3.0)
- Infrastructure changes

### Responding to Migration PRs

1. **Review the PR** - Check changes make sense
2. **Test locally** if unsure
3. **Merge** if CI passes
4. **Request help** if issues

```bash
# Comment to re-run bot
@conda-forge-admin, please rerun bot

# Request rerender
@conda-forge-admin, please rerender
```

### Common Migrations

| Migration | Impact | Action |
|-----------|--------|--------|
| Python version | New Python variant | Usually automatic |
| NumPy 2.0 | ABI change | May need code fixes |
| OpenSSL 3.0 | API changes | Review build |
| GCC update | Compiler change | Usually automatic |

## Patching Upstream

### Creating Patches

```bash
# 1. Clone upstream
git clone https://github.com/upstream/project
cd project
git checkout v1.2.3

# 2. Make changes
# Edit files to fix issue

# 3. Create patch
git diff > fix-issue.patch

# 4. Add to recipe
mv fix-issue.patch /path/to/feedstock/recipe/
```

### Using Patches

```yaml
# recipe.yaml
source:
  url: https://...
  sha256: ...
  patches:
    - fix-issue.patch
    - 0001-another-fix.patch

# meta.yaml
source:
  url: https://...
  sha256: ...
  patches:
    - fix-issue.patch
```

### Patch Best Practices

1. **Minimal changes** - Only fix the issue
2. **Document** - Add comment explaining why
3. **Upstream first** - Submit fix upstream
4. **Remove when fixed** - Delete patch after upstream release

## Adding/Removing Maintainers

### Add Maintainer

```bash
# Via PR - edit recipe
extra:
  recipe-maintainers:
    - existing-maintainer
    - new-maintainer      # Add here

# Via bot command
@conda-forge-admin, please add user @username
```

### Remove Maintainer

```bash
# Via bot command
@conda-forge-admin, please remove user @username

# Or edit recipe and create PR
```

### Sync Team

```bash
@conda-forge-admin, please update team
```

## Handling Issues

### Common Issue Types

| Issue Type | Response |
|------------|----------|
| Build failure | Check CI logs, fix recipe |
| Missing dependency | Add to requirements |
| Version request | Create update PR or wait for bot |
| Bug in package | Direct to upstream |
| Feature request | Direct to upstream |

### Issue Templates

**Build failure response:**
```markdown
Thanks for reporting! I see the build is failing because [reason].

I've created a fix in PR #XX. This should be resolved once merged.
```

**Upstream issue:**
```markdown
This looks like an issue in the upstream package, not the conda-forge recipe.

Please report this at: [upstream issue tracker URL]

Once fixed upstream and released, we'll get the update automatically.
```

## Deprecating Packages

### When to Deprecate

- Package abandoned upstream
- Replaced by another package
- Security issues unaddressed

### How to Deprecate

```yaml
# Add deprecation notice
about:
  summary: "[DEPRECATED] Use new-package instead. Original description..."

# Add a constraint for the replacement (recipe.yaml key; meta.yaml spells it run_constrained)
requirements:
  run_constraints:
    - new-package >=1.0  # Suggest replacement
```

### Archive Feedstock

No admin command archives a feedstock. Open an issue on the feedstock first (CC the maintainers and `@conda-forge/core`), then a PR to `conda-forge/admin-requests` that adds `requests/<package>-archive.yml`:

```yaml
action: archive
feedstocks:
  - <name without -feedstock>
```

## Multi-Output Maintenance

### Adding or Renaming an Output

On an existing feedstock a new or renamed output is not registered automatically, and upload validation fails. Before you merge, request it in `conda-forge/admin-requests` (its README, "Add a package output to a feedstock"). Outputs present at feedstock creation are registered already.

### Coordinating Outputs

All outputs share the same:
- Build number
- Source
- CI infrastructure

Update all outputs together:

```yaml
# Update version in context
context:
  version: "2.0.0"  # All outputs use this

# Each output automatically updated
outputs:
  - package:
      name: libfoo
      version: ${{ version }}
  - package:
      name: foo
      version: ${{ version }}
```

## CI Configuration

### conda-forge.yml Options

```yaml
# Bot settings
bot:
  automerge: true
  inspection: hint
  check_solvable: true
  run_deps_from_wheel: true

# A platform is skipped in the recipe (build.skip), not in conda-forge.yml.

# CI settings
workflow_settings:
  store_build_artifacts: true
```

### Rerendering

After changing conda-forge.yml:

```bash
# Local
conda-smithy rerender

# Via bot
@conda-forge-admin, please rerender
```

## Security

### Handling Vulnerabilities

1. **Check if affected** - Review CVE details
2. **Update immediately** - If fix available upstream
3. **Patch if needed** - If no upstream fix yet
4. **Notify users** - For critical issues

### Security Best Practices

```yaml
requirements:
  run:
    - openssl >=3.0.7          # Pin to the fixed version
  run_constraints:             # For conflicts (meta.yaml: run_constrained)
    - vulnerable-package <1.0  # Block vulnerable versions
```

## Monitoring

### Watch for Updates

```bash
# Watch feedstock
gh repo subscribe conda-forge/my-package-feedstock

# Check package status
mamba search -c conda-forge my-package
```

### Track Dependencies

```bash
# What depends on my package?
mamba repoquery whoneeds my-package -c conda-forge

# What does my package need?
mamba repoquery depends my-package -c conda-forge
```

## Best Practices Summary

1. **Respond promptly** - Check feedstock weekly
2. **Enable automerge** - For routine updates
3. **Test locally** - Before merging complex changes
4. **Document changes** - Clear commit messages
5. **Coordinate** - With co-maintainers on big changes
6. **Stay current** - Follow conda-forge announcements
7. **Ask for help** - When unsure

## Resources

- [Maintainer Documentation](https://conda-forge.org/docs/maintainer/)
- [Status Dashboard](https://conda-forge.org/status/) — active migrations
- [conda-forge News & Blog](https://conda-forge.org/news/) — infrastructure announcements
- [Zulip Chat](https://conda-forge.zulipchat.com/) — primary real-time channel (Gitter is decommissioned)
