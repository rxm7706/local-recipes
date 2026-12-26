# T1 the field: tools for agent skills and context files — digest

Confidence: high = primary page fetched by the researcher (the fetch tool returns an extract, not always the full
text); medium = secondary page or search summary; low = title only or hearsay. Every page was accessed on 2026-12-25.

**How this was made.** One researcher, a fresh session with a neutral brief that named no repository, read the web
on 2026-12-25 (27 page fetches, 20 searches) and wrote this digest. The author of the PRD read the digest, not the
pages behind it. The last section holds what the author added from this repository's own tree.

Columns: a scaffold, b validate form, c install across harnesses, d tie to the repo's dependency versions and fail when it moves past, e watch upstream releases, f refresh when the library changes, g pages or catalog, h measure with vs without, i pin or hash.

Marks: Y = documented. Y* = partly (read the cell). N = not among the features on the pages I read (absence, not a stated "no"). ? = not checked, or pages too thin.

## The field

| Tool | Who, licence | What it does / does not | a | b | c | d | e | f | g | h | i | Sources [confidence] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `skills` CLI, skills.sh | Vercel Labs, MIT | add, find, init, sync (from npm deps), check, update, lock file; 78 agents. Not: no skill validation, no dependency-version check. | Y | N | Y | N | N | Y* | Y* | N | Y | https://raw.githubusercontent.com/vercel-labs/skills/HEAD/README.md [high]; skills.sh catalog seen in search only [medium] |
| `skills-ref` | agentskills repo, Apache-2.0 | validate, read-properties, to-prompt. README says demonstration only, not for production. | N | Y | N | N | N | N | N | N | N | https://github.com/agentskills/agentskills/tree/main/skills-ref [high] |
| skill-creator | Anthropic; licence not checked | Authoring guide, quick_validate.py, evals with and without, eval review page, .skill packaging. Not: no init script, no library tracking. | N | Y* | N | N | N | N | N | Y | N | https://raw.githubusercontent.com/anthropics/skills/main/skills/skill-creator/SKILL.md ; https://github.com/anthropics/skills/tree/main/skills/skill-creator/scripts [high] |
| skills-check | voodootikigod, MIT | check, lint, audit, verify, policy, test, fingerprint, refresh. Compares to npm latest. Not: npm only; lockfile reading not documented. | N | Y* | N | N | Y | Y | N | N | Y | https://github.com/voodootikigod/skills-check ; https://www.skillscheck.ai/faq [high] |
| skill-versions | voodootikigod; licence not shown | "npm outdated" for skill knowledge; LLM refresh. npm registry only. | N | N | N | N | Y | Y | N | N | N | https://www.skill-versions.com/ [high] |
| TanStack Intent | TanStack, MIT | Library maintainers generate, validate and ship skills inside npm packages; consumers list and load. `stale --check` fails on version drift. Not: no upstream content compare. | Y* | Y* | Y | Y* | Y* | Y | N | ? | N | https://github.com/TanStack/intent ; https://tanstack.com/intent/latest/docs/overview ; https://tanstack.com/intent/latest/docs/cli/intent-stale [high] |
| library-skills | Sebastián Ramírez, MIT | Symlinks skills shipped inside installed Python and JS packages into .agents and .claude. Not: no check, authoring or validation shown. | N | N | Y* | N | N | Y* | N | N | N | https://pypi.org/project/library-skills/ (0.0.23, 2026-12-24) [high] |
| `vlt skills` | vlt; licence not stated | Links skills from installed packages at the locked version; malware filter. Not: no stale check, no skill generation. | N | N | Y* | N | N | Y* | N | N | ? | https://socket.dev/blog/vlt-skills (2026-10-21) [medium] |
| skills-npm | antfu; licence not checked | Symlinks skills from npm deps on install. | ? | ? | Y* | N | N | Y* | ? | ? | ? | https://github.com/antfu/skills-npm (search summary) [medium] |
| Context7 (`ctx7`) | Upstash; MCP server MIT, backend private | Serves docs by library and version. You name the version; lockfile reading not documented. Skill generate/install: see Open questions. | Y* | ? | Y* | N | ? | ? | ? | ? | ? | https://github.com/upstash/context7 ; https://context7.com/docs/clients/cli [high] |
| Tessl | Tessl; licence not stated | skill new, lint, review (incl. Snyk security), publish, install, outdated, update, eval, registry. Not: dependency matching was removed. | Y | Y* | Y | N | N | Y* | Y* | Y | ? | https://docs.tessl.io/reference/cli-commands ; https://docs.tessl.io/changelog-cli [high] |
| Skill Seekers | yusufkaraaslan, MIT | Builds skills from docs, repos, PDFs; copies to many agent folders. Not: no spec validation or evals shown. | Y | N | Y | N | ? | ? | ? | N | N | https://github.com/yusufkaraaslan/Skill_Seekers [high] |
| BMAD Skill Forge (SKF) | armelhbobdad, MIT | Compiles skills from code and docs, scores them, installs via `skills` CLI, records upstream commit, per-version folders. Drift audit not explained in README. | Y | Y* | Y* | ? | ? | Y* | N | N | N | https://github.com/armelhbobdad/bmad-module-skill-forge [high] |
| OpenSkills | numman-ali, Apache-2.0 | install, sync to AGENTS.md, read, update from git. Not: no validate, lock or evals. | N | N | Y | N | N | Y* | N | N | N | https://github.com/numman-ali/openskills [high] |
| Ruler | intellectronica, MIT, beta | Copies rules, MCP config, skills (experimental) to 19 agent folders; CI example catches drift from its own source. | N | Y* | Y | N | N | N | N | N | N | https://github.com/intellectronica/ruler [high] |
| rulesync | dyoshikawa, MIT | Generates, imports and converts rules, skills, MCP files for dozens of tools. | ? | N | Y | N | N | N | N | N | ? | https://github.com/dyoshikawa/rulesync [high] |
| ClawHub | OpenClaw; licence not checked | Skill registry: publish, semver history, search, security scan summaries. | ? | ? | ? | N | N | ? | Y | ? | ? | https://docs.openclaw.ai/clawhub ; https://github.com/openclaw/clawhub (search summary) [medium] |
| Lock and drift tools: skill-lock, skillcask, agent-skill-lock, skill-drift | small community projects | Hash or lock skill files, fail CI on change, report upstream skill moves. Not: not tied to library versions. skillcask also validates. | ? | Y* | ? | N | N | ? | N | N | Y | https://github.com/techdevfun/skill-lock ; https://github.com/puniserv/skillcask ; https://github.com/harshmathurx/agent-skill-lock ; https://github.com/zhiganov/skill-drift (search summaries) [medium] |
| Validators: skill-validator, skillcheck, skillscheck (PyPI), skillzy, agent-skills-validator | community | Check SKILL.md against the spec; some score it. skillzy also scaffolds. | Y* | Y | N | N | N | N | N | ? | ? | https://raw.githubusercontent.com/agent-ecosystem/skill-validator/main/README.md ; https://pypi.org/project/skillcheck/ ; https://github.com/AstraBert/skillzy (search summaries) [medium] |
| Context-file checkers: agentdrift, context-drift, agents-lint, ctxlint, agents-doctor, mirage | small community projects | Lint AGENTS.md / CLAUDE.md for dead paths, scripts, wrong runtime versions. Not skills tools. | N | N | N | Y* | N | N | N | N | N | https://github.com/LoicRU/agentdrift [high]; others search summaries [medium] |
| Ref, GitMCP, DeepWiki | ref.tools; idosal (GitMCP); DeepWiki owner not verified; licences not checked | MCP servers that fetch or search docs. They serve knowledge; they were not seen to manage skills. | ? | ? | ? | ? | ? | ? | ? | ? | ? | https://docs.ref.tools/llms.txt ; https://cdn.jsdelivr.net/gh/idosal/git-mcp@main/README.md (search summaries) [medium] |
| llms.txt generators: Firecrawl llmstxt-generator, aircodelabs, llmstxt-gen | various | Generate llms.txt from a site or codebase. Not skills tools. | N | N | N | ? | ? | ? | ? | N | ? | https://github.com/firecrawl/llmstxt-generator ; https://pypi.org/project/llmstxt-gen/ (search summaries) [medium] |

## What nobody was found to do

- **No published tool was found whose main job is (d).** That means: tie a skill to the versions in a consumer repo's lock or manifest, and fail when the repo moves past them. Confidence: medium. I ran 20 searches, not a full registry or code search.
- Searches that returned no tool doing (d):
  - `agent skills "stale" drift detection tool SKILL.md dependency versions lockfile check CI` (got hash locks and npm freshness checks)
  - `version-aware documentation for coding agents tool reads lockfile generates agent skills per installed dependency version` (got vlt and one project PR)
  - `tool checks AGENTS.md or agent context files are stale against code and package.json versions CI lint` (got path and script linters)
  - `"skill" verified against version fail CI when lockfile dependency upgraded past agent knowledge uv.lock pnpm-lock` (nothing)
  - `AGENTS.md CLAUDE.md checker version claims mismatch package.json dependency versions fail build tool` (runtime versions)
  - `documentation snapshot for coding agents matched to installed dependency version check command fails when outdated CLI` (nothing)
  - `"agent skills" outdated command compares skill target version with installed version in node_modules or lockfile mismatch warning` (nothing)
- The halves of (d) exist apart. vlt and library-skills follow the installed version but check nothing. TanStack Intent and skills-check check versions but not a consumer's lock.
- Every version-staleness check found uses npm package versions. None was found for PyPI, conda, pixi, Cargo or Go. Confidence: medium.
- The Agent Skills spec has no field for a target library version. Tools invent their own: `compatibility: pkg@semver` (skills-check) and `library_version` (Intent). `compatibility` is free text in the spec. https://agentskills.io/specification [high]
- No tool read here both tracks library staleness and measures with-skill against without-skill. Confidence: medium.
- A hand-rolled version of (d) appears in one project: a script confirms eight skills record the expected package version. https://github.com/finos/FDC3/pull/2381 (merge state unknown) [medium]

## Nearest neighbours in detail

### 1. TanStack Intent
- Each skill carries `library_version`. `stale` compares it with the local package version, else npm latest. Any drift counts, even a patch. https://tanstack.com/intent/latest/docs/cli/intent-stale (2026-12-25, high)
- `--check` exits 1 when anything needs review. It stays failing until `maintainer validate --set-version` records the new version. Same URL. (2026-12-25, high)
- It does not compare remote source content. It only flags missing source SHAs. Same URL. (2026-12-25, high)
- `stale` is listed under maintainer commands. It serves the library's own repo, not an app that uses the library. https://tanstack.com/intent/latest/docs/overview (2026-12-25, high for the listing; the conclusion is my reading)

### 2. skills-check
- `check` reads a product-to-package map in `skills-check.json` and asks npm for latest versions. The README does not say it reads a lockfile. https://github.com/voodootikigod/skills-check (2026-12-25, high)
- Exit code 1 means findings at or above threshold. A GitHub Action can open an issue for a stale product. Same URL. (2026-12-25, high)
- `refresh` uses an LLM and changelogs to propose edits. https://www.skillscheck.ai/faq (2026-12-25, high)
- `test` runs trigger, outcome, style and regression suites. No no-skill control run is described. https://github.com/voodootikigod/skills-check (2026-12-25, high)

### 3. Tessl
- Version 0.50.3 (2025-11-14) made `tessl init` detect dependencies and pull matching tiles. https://docs.tessl.io/changelog-cli (2026-12-25, high)
- Version 0.76.0 (2026-04-14) removed `--project-dependencies`: "Dependency scanning and automatic tile matching are no longer part of the install flow." Same URL. Newest entry seen: 0.131.0, 2026-12-22. (2026-12-25, high)
- `outdated` checks for newer plugin versions. No lockfile comparison is documented. https://docs.tessl.io/reference/cli-commands (2026-12-25, high)
- `eval run --context` runs a baseline and a with-context variant. Same URL. (2026-12-25, high)
- A registry skill page still shows the removed flag. Search summary only; page URL not captured. (2026-12-25, medium)

### 4. vlt skills
- vlt 1.5.0 finds skills in installed packages and links those you choose, default `.agents/skills`. https://socket.dev/blog/vlt-skills (published 2026-10-21; accessed 2026-12-25, medium)
- The content comes from the version in the lockfile, and later installs keep links current. Same URL. (2026-12-25, medium)
- No check or fail-on-stale mode is described. Same URL. (2026-12-25, medium)

### 5. library-skills
- It scans project dependencies and symlinks each library's own skills, so they update with the library. https://pypi.org/project/library-skills/ (0.0.23, 2026-12-24; accessed 2026-12-25, high)
- It touches only managed symlinks, never hand-written skills. Same URL. (2026-12-25, high)
- It covers only libraries that ship skills. No CI check is mentioned. Same URL. (2026-12-25, high for the absence on that page)
- Sources differ on version: PyPI shows 0.0.23; a Snyk listing for the npm package showed 0.0.19. https://security.snyk.io/package/npm/library-skills (search summary; 2026-12-25, medium)

### 6. agentdrift (closest fail-check for context files)
- AD004 compares Node, Python or Go versions cited in AGENTS.md or CLAUDE.md with the declared one. https://github.com/LoicRU/agentdrift (2026-12-25, high)
- AD003 uses the lockfile only to identify the package manager. Library dependency versions are not checked. Same URL. (2026-12-25, high)
- Exit 1 on problems; a GitHub Action annotates pull requests. Status 0.0.x, not on npm. Same URL. (2026-12-25, high)

## Open questions

- context-drift: a search summary says rule CD004 compares version claims with the nearest `package.json`. https://github.com/theluckystrike/context-drift returned HTTP 404 to me. This is the one possible counter-example to check. (medium, unverified)
- stalemap says it tells an agent which dependencies changed after its training cutoff. Title only; not read. https://raw.githubusercontent.com/Umair/stalemap/HEAD/README.md (low)
- Context7: third-party mirrors describe `ctx7 skills generate` and `ctx7 skills install` (https://www.mintlify.com/upstash/context7/cli/skills, medium). The official CLI page I read does not mention them. Both reported.
- Can Intent `stale` run against a consumer's installed packages? The docs do not settle it.
- SKF: the README names drift but does not explain an audit. Its docs site was not read.
- skills-check: which exit code `check` itself returns for a stale skill was not confirmed.
- Skill Seekers, rulesync: only READMEs read. Sync, watch or lock features may exist in deeper docs.
- A search title suggests an open `skills` CLI bug where check/update ignore the project lock file. State not checked. https://github.com/vercel-labs/skills/issues/542 (low)
- Not opened: GitHub Marketplace, npm and PyPI listings at large, other marketplaces.
- Budget: 27 page fetches and 20 searches. The two fetches over 25 verified the Tessl removal.

## Added from this repository's tree (read 2026-12-25)

- Skill Forge is installed here at `v14.2.0` (`docs/governance/bmad-module-set.toml`). Its audit skill describes
  itself as "Drift detection between skill and current source code", with findings from the upstream source and a
  report written by a model session. Nothing in the first lines of its skills reads a repository's lock. The open
  question on Skill Forge above is therefore answered in part: its drift is a skill against its source, not a skill
  against the versions a repository holds. Its workflows were not read to their end. (See `t5-estate-prior-art.md`.)
- The Skills CLI writes `skills-lock.json` here: per skill a source, a ref, a commit and a hash. That is column i
  (pin or hash), and it says nothing about the library a skill describes.
