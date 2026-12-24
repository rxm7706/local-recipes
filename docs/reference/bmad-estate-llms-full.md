# local-recipes — the BMAD estate, derived (bmad-estate-llms-full.md)

> Purpose: one current picture of the BMAD Method this repository runs on — the installed
> modules and locked skill sources, every skill under the module or source that owns it, the
> bmad-suite roster with its wielding station and provisioning path, the pins, the
> marshal↔bmad-loop harness range and the release cadence — so a session never acts on a
> retired skill name or a hand-carried version.
>
> **Generated, never hand-written** (SCRIBE-CAP-32). Every fact below is
> read from the source named beside it; a verdict, wielder or hazard is only ever quoted
> from steward's adoption register (AD-2), and a version the sources disagree on is shown
> as a disagreement, never resolved here.
>
> Generated: 2026-12-24. Regenerate: `pixi run -e pyforge-guild scribe catalog bmad-estate --write`.
> Drift detector: `pixi run -e pyforge-guild bmad-estate-check` (structured: a section reds when
> its derived facts move, prose is exempt).

<!-- bmad-estate-digest: installed=2637bc5a0bb2 -->
<!-- bmad-estate-digest: skills=aa44e3f4497f -->
<!-- bmad-estate-digest: phases=1d21fa04d974 -->
<!-- bmad-estate-digest: suite=4531ffbc8807 -->
<!-- bmad-estate-digest: pins=93c97b4b8e3a -->
<!-- bmad-estate-digest: harness=4fb25d48b90d -->
<!-- bmad-estate-digest: cadence=29ef1a5cd229 -->

## 1. Installed modules and locked sources

Source: `skills-lock.json` (each locked skill's source, ref and content hash),
`.agents/skills/*/bmod.toml` (each module's record: `[bmod]` `code`, `version` and `skills`).

A record with no `skills` key is a module whose one skill is the folder that holds the record, and a
record folder that is not one of its module's skills is the module's record, never a skill (as
bmad-method 7.3.0 reads a record).

| Module | Version | Record | Lock ref | Update source | Skills |
|---|---|---|---|---|---|
| `core-tools` | 7.3.0 | `bmod-core-tools` | `v7.3.0` | github:bmad-code-org/BMAD-METHOD/skills/core-tools | 11 |
| `creative` | 7.3.0 | `bmad-creative-agent-director` | `v7.3.0` | github:bmad-code-org/BMAD-METHOD/skills/creative | 1 (the record's own folder) |
| `founder` | 7.3.0 | `bmad-founder-agent-advisor` | `v7.3.0` | github:bmad-code-org/BMAD-METHOD/skills/founder | 1 (the record's own folder) |
| `method` | 7.3.0 | `bmod-method` | `v7.3.0` | github:bmad-code-org/BMAD-METHOD/skills/method | 10 |
| `skf` | 14.2.0 | `bmod-skf` | `v14.2.0` | github:armelhbobdad/bmad-module-skill-forge/skills | 16 |
| `tea` | 4.10.3 | `bmod-tea` | `v4.10.3` | github:bmad-code-org/bmad-method-test-architecture-enterprise/skills | 9 |
| `toolsmith` | 7.3.0 | `bmod-toolsmith` | `v7.3.0` | github:bmad-code-org/BMAD-METHOD/skills/toolsmith | 2 |

| Locked source, with no module record | Ref | Skills |
|---|---|---|
| `bmad-code-org/bmad-loop` | `v0.13.2` | 3 |
| `bmad-code-org/bmad-utility-skills` | `904e694573afcb76d554277f5137e94d578e5136` | 10 |
| `bmad-labs/skills` | `81fe19ede7ad5c40191267fe455248eed0a06f97` | 4 |

In the lock, not in the tree: none.

## 2. Skills by owner

Source: every git-listed, not-ignored `.agents/skills/*/SKILL.md` (frontmatter `description`), the one
real tree; each skill's own `bmod.toml` names its module; `skills-lock.json` gives a
locked skill its ref and content hash.
113 skills, each listed once.

A skill `skills-lock.json` does not hold has no ref: the estate's own are
tracked in no lock.

### Module `core-tools` 7.3.0 (11)

| Skill | From | Ref | Hash | Description |
|---|---|---|---|---|
| `bmad` | the `skills` list | `v7.3.0` | `cd84d5cb7409` | Advises on BMad skills and manages installations. Use when the user addresses BMad directly ("hey bmad", "/bmad", "bmad, ...", "ask bmad", "use bmad help") — use this skill alone for advice, even when comparing named ski |
| `bmad-advanced-elicitation` | the `skills` list | `v7.3.0` | `e3613f3370fa` | Reconsiders an answer, decision or draft. Use when the user or a calling skill explicitly requests "advanced elicitation", "bmad-advanced-elicitation" or the command "AE" (including "AE direct", "AE show me" and "AE 3"), |
| `bmad-brainstorming` | the `skills` list | `v7.3.0` | `6261fd580648` | Facilitates human-led brainstorming sessions using creative prompts and techniques. Use when the user says "help me brainstorm", "help me ideate", "brainstorm with me", or asks to generate and explore ideas on a topic. N |
| `bmad-customize` | the `skills` list | `v7.3.0` | `c7b2e0adc201` | Authors and edits customization overrides, cross-skill rules, central and module settings, and facilitation templates under _bmad/custom/. Use when the user asks to customize bmad, override a skill, migrate overrides fro |
| `bmad-deep-recon` | the `skills` list | `v7.3.0` | `1cffd4cf8a5d` | Investigates factual questions and cites the evidence. Use when the user says "deep recon", "research this codebase", "trace the Git history", "what touches this code", "investigate a book or PDF", "analyze data across C |
| `bmad-distill` | the `skills` list | `v7.3.0` | `e100c4ae82d5` | Condenses whole sources and collections into cited notes. Use when the user says "distill this", "ingest this transcript", "what came out of this meeting", "make notes from this thread or memo", "summarize this report en |
| `bmad-facilitate` | the `skills` list | `v7.3.0` | `8a2a64aed24c` | Adaptive coaching engine for creating, updating, or validating structured deliverables and visual artifacts from facilitation templates. Use when invoked by skill name only |
| `bmad-forge-idea` | the `skills` list | `v7.3.0` | `3901fb3ae8d9` | Test a half-formed idea in a questioning conversation, with different personas probing its weak points, until the user can act on it or drop it with confidence. Leaves a short record of what survived, which planning skil |
| `bmad-party-mode` | the `skills` list | `v7.3.0` | `6598afd893c1` | Orchestrates lively group discussions between installed BMAD agents or custom personas, and helps author custom parties. Use when the user requests party mode, a roundtable, or multiple agent perspectives — or wants to c |
| `bmad-review` | the `skills` list | `v7.3.0` | `72f384c54d6a` | Runs one or more installed review lenses — adversarial critique, edge cases, verification gaps, structure, prose — and reports triaged findings. Use when, and only when, the user asks you to review a diff, a pull request |
| `bmad-shard-pro` | the `skills` list | `v7.3.0` | `ef2883e88865` | Makes long documents easy for agents to navigate. Use when the user says "shard this document", "this file is too long for agents", "turn this document into a wiki", "add a table of contents so agents can find things", o |

### Module `creative` 7.3.0 (1)

| Skill | From | Ref | Hash | Description |
|---|---|---|---|---|
| `bmad-creative-agent-director` | the record's own folder | `v7.3.0` | `ee28196ce399` | Clio, the Creative Director. Use when the user asks for Clio or the creative director, or wants help with creative work and thinking: turn a braindump, raw notes, or a life story into a talk, essay, or script in their ow |

### Module `founder` 7.3.0 (1)

| Skill | From | Ref | Hash | Description |
|---|---|---|---|---|
| `bmad-founder-agent-advisor` | the record's own folder | `v7.3.0` | `56979894f824` | Nadia, the Founder Advisor. Use when the user asks for Nadia, the founder advisor, the startup advisor or the advisor, or wants help with the business side of a startup: runway, pricing, unit economics or a cap table; a |

### Module `method` 7.3.0 (10)

| Skill | From | Ref | Hash | Description |
|---|---|---|---|---|
| `bmad-agent-analyst` | the `skills` list | `v7.3.0` | `d5dbc58cabb4` | Mary, the Business Analyst. Use when the user asks for Mary, the analyst or the business analyst, wants market or competitive research, needs help analyzing or working through an analysis, wants a business or strategy do |
| `bmad-agent-architect` | the `skills` list | `v7.3.0` | `ace7ce6ac358` | Winston, the System Architect. Use when the user asks for Winston or the architect, or wants architecture coaching or a technical architecture, architecture spine, enterprise architecture, epic tech design, solution desi |
| `bmad-agent-dev` | the `skills` list | `v7.3.0` | `c36b3aebc5b1` | Amelia (developer agent): builds, debugs, refactors, simplifies, tests, and orchestrates code changes. Use when implementing a ticket, story, spec, or feature, drafting a build-scoped quick spec, orchestrating multiple s |
| `bmad-agent-pm` | the `skills` list | `v7.3.0` | `4a4e844ea2f2` | John, the Product Manager. Use when the user asks for John, the PM or the product manager, or wants product coaching, a PRD, requirements, a pitch, a prototype plan, or a launch plan created, updated, or reviewed. |
| `bmad-agent-po` | the `skills` list | `v7.3.0` | `3a166cb97f08` | Sofia, the Product Owner: turns any input (an idea, brief, PRD, transcript, notes) into a program, initiative, or epic ticket, slices programs into initiatives, initiatives into epics, and epics into stories, writes and |
| `bmad-agent-ux-designer` | the `skills` list | `v7.3.0` | `2482a1bb10c9` | Sally, the UX Designer. Use when the user asks for Sally or the UX designer, wants to start UX-first with user psychology trigger mapping, build a corporate brand identity, logo kit, or DESIGN.md/EXPERIENCE.md system, ex |
| `bmad-code-review` | the `skills` list | `v7.3.0` | `22cb735b7db2` | Review changes or existing code at low, medium, or high depth for defects, quality and duplication, doc/contract drift, security risks, and test gaps with live-code verification. Use when the user says "run code review", |
| `bmad-project-context` | the `skills` list | `v7.3.0` | `7e67e6a64ade` | Set up, adopt, refresh, record pitfalls in, or audit a repository's AGENTS.md so AI agents follow verified commands, policies, conventions, and repo-native standards. Use when the user says "set up AGENTS.md", "audit AGE |
| `bmad-retrospective` | the `skills` list | `v7.3.0` | `0efe9c614f7f` | Improves the coding agent environment from completed work across a session, story, branch, PR, epic, or project. Use when the user says 'run a retrospective', 'retro this session', 'retro this branch', 'retro the epic', |
| `bmad-walkthrough` | the `skills` list | `v7.3.0` | `3f24c2116c4f` | Guide a human review of a commit, PR, file, or directory. Use when invoked by name |

### Module `skf` 14.2.0 (16)

| Skill | From | Ref | Hash | Description |
|---|---|---|---|---|
| `skf-analyze-source` | the `skills` list | `v14.2.0` | `6c92230cc97b` | Discover what to skill in a large repo and produce recommended skill briefs. Use when the user requests to "analyze source for skills" or "discover skill opportunities." |
| `skf-audit-skill` | the `skills` list | `v14.2.0` | `bc69bd9134be` | Drift detection between skill and current source code. Use when the user requests to "audit a skill" or "audit skill" for drift. |
| `skf-brief-skill` | the `skills` list | `v14.2.0` | `e65c0ee5bcfa` | Design a skill scope through guided discovery. Use when the user requests to "create a skill brief" or "brief a skill". |
| `skf-campaign` | the `skills` list | `v14.2.0` | `27b1397b9e69` | Campaign orchestration for multi-library skill production with dependency tracking, file-based state, and resume. Use when the user asks to "run a campaign" or "orchestrate skills." |
| `skf-create-skill` | the `skills` list | `v14.2.0` | `aa8c46d678a8` | Compile a skill from a brief. Supports --batch for multiple briefs. Use when the user requests to "create a skill" or "compile a skill." |
| `skf-create-stack-skill` | the `skills` list | `v14.2.0` | `734b5ece93d9` | Consolidated project stack skill with integration patterns, in code-mode (analyzes manifests) or compose-mode (synthesizes from existing skills + architecture doc). Use when the user requests to "create a stack skill", " |
| `skf-drop-skill` | the `skills` list | `v14.2.0` | `5ee3ea7ba92f` | Deprecates or purges a skill version or a whole skill, then rebuilds the platform context files. Use when the user requests to "drop a skill" or "remove a skill". |
| `skf-export-skill` | the `skills` list | `v14.2.0` | `9a18d3ba9ada` | Exports an SKF skill, validating its package, writing its context snippet and updating the managed section in CLAUDE.md, AGENTS.md or .cursorrules. Use when the user requests to "export a skill" or "package a skill." |
| `skf-forger` | the `skills` list | `v14.2.0` | `1b46131931c6` | Skill compilation specialist, the forge master. Use when the user asks to "talk to Ferris" or requests the "Skill Forge agent." |
| `skf-init-forge` | the `skills` list | `v14.2.0` | `e1e5cdcdafa2` | Initialize forge environment, detect tools, and set capability tier (Quick/Forge/Forge+/Deep). Use when the user requests to "set up the forge" or "initialize the forge". |
| `skf-quick-skill` | the `skills` list | `v14.2.0` | `7132bbd967d2` | Fast skill from a package name or GitHub URL, no brief needed. Use when the user requests a "quick skill" or "skill from URL" or "skill from package." |
| `skf-refine-architecture` | the `skills` list | `v14.2.0` | `148f82f48ba9` | Refines an architecture document against generated skills and a Verify Stack report. Use when the user requests to "refine the architecture against generated skills" or "refine an architecture doc with a VS report." |
| `skf-rename-skill` | the `skills` list | `v14.2.0` | `feb7eb352c63` | Rename a skill across all its versions, as a transactional copy-verify-delete with platform context rebuild. Use when the user requests to "rename a skill." |
| `skf-test-skill` | the `skills` list | `v14.2.0` | `c1f5f63a6e95` | Cognitive completeness verification, the quality gate before export. Use when the user requests to "test a skill" or "verify skill completeness." |
| `skf-update-skill` | the `skills` list | `v14.2.0` | `4ebd4f9f2186` | Smart regeneration preserving [MANUAL] sections after source changes. Use when the user requests to "update a skill" or "regenerate a skill." |
| `skf-verify-stack` | the `skills` list | `v14.2.0` | `75a3a927f7b0` | Pre-code stack feasibility verification against architecture and PRD documents. Use when the user requests to "verify a tech stack" or "verify stack." |

### Module `tea` 4.10.3 (9)

| Skill | From | Ref | Hash | Description |
|---|---|---|---|---|
| `bmad-tea` | the `skills` list | `v4.10.3` | `d3177d74b9bc` | Master Test Architect and Quality Advisor. Use when the user asks to talk to Murat or requests the Test Architect. |
| `bmad-tea-automate` | the `skills` list | `v4.10.3` | `3ad12a2b2180` | Generate tests in red or expand mode and run-and-heal new tests. Use when the user says "lets expand test coverage", "I want to automate tests", "lets write acceptance tests", or "I want to do ATDD" |
| `bmad-tea-evaluate` | the `skills` list | `v4.10.3` | `41cf4f042619` | Run scored behavioral evaluations and repair gaps. Use when the user says "evaluate this agent" or "I want proof this behaves correctly" |
| `bmad-tea-framework` | the `skills` list | `v4.10.3` | `e61edea2414e` | Initialize test framework and CI/CD setup for browser, backend or mobile stacks. Use when the user says "lets setup test framework" or "I want to initialize testing framework" |
| `bmad-tea-nfr` | the `skills` list | `v4.10.3` | `332c9b92692c` | Audit NFR evidence for performance, security, reliability, and maintainability. Use when implementation evidence exists and the user says "audit NFR evidence", "audit NFRs", or "evaluate non-functional requirements" |
| `bmad-tea-teach-me-testing` | the `skills` list | `v4.10.3` | `aa53b62c6958` | Teach testing progressively through structured sessions. Use when user says "lets learn testing" or "I want to study test practices" |
| `bmad-tea-test-design` | the `skills` list | `v4.10.3` | `358bd3507388` | Create system-level or epic-level test plans. Use when the user says "lets design test plan" or "I want to create test strategy" |
| `bmad-tea-test-review` | the `skills` list | `v4.10.3` | `8d9c51f33325` | Review test quality using best practices validation. Use when user says "lets review tests" or "I want to evaluate test quality" |
| `bmad-tea-trace` | the `skills` list | `v4.10.3` | `3fd268674d61` | Trace requirements to tests and decide coverage gates. Use for "create a traceability matrix", mapping existing specs to acceptance criteria, finding unverified requirements, or deciding release readiness from requiremen |

### Module `toolsmith` 7.3.0 (2)

| Skill | From | Ref | Hash | Description |
|---|---|---|---|---|
| `bmad-eval` | the `skills` list | `v7.3.0` | `1df306d23b2d` | Designs and runs skill evals, grades evidence and compares behavior. Use when asked to test a skill, benchmark a revision, check trigger accuracy or routing collisions, test customizations made with bmad-customize, compa |
| `bmad-toolsmith` | the `skills` list | `v7.3.0` | `f0fe4a4ea943` | Smithy builds, reviews and maintains BMad skills, agents, document templates and modules. Use when asked for Smithy, to turn a prompt or logs into a skill, build or scaffold an agent, design a new coached template, edit, |

### Locked, with no module record: `bmad-code-org/bmad-loop` (3)

| Skill | Ref | Hash | Description |
|---|---|---|---|
| `bmad-loop-resolve` | `v0.13.2` | `a5b4113dca61` | Interactive escalation-resolution workflow for the bmad-loop orchestrator. A bmad-loop run paused on a CRITICAL escalation (a contradiction or gap a dev/review session could not safely resolve alone); you and the human d |
| `bmad-loop-setup` | `v0.13.2` | `7f3ef193242e` | Sets up BMAD Loop Skills module in a project. Use when the user requests to 'install bmad-loop module', 'configure BMAD Loop Skills', or 'setup BMAD Loop Skills'. |
| `bmad-loop-sweep` | `v0.13.2` | `bbc58e0eb586` | Triage the deferred-work ledger for the bmad-loop orchestrator: verify every selected open entry against the actual codebase and return a machine-readable partition (bundles, already-resolved, blocked, skip, human decisi |

### Locked, with no module record: `bmad-code-org/bmad-utility-skills` (10)

| Skill | Ref | Hash | Description |
|---|---|---|---|
| `bmad-os-audit-file-refs` | `904e694573afcb76d554277f5137e94d578e5136` | `26af64880317` | Audit BMAD source files for file-reference convention violations using parallel Haiku subagents. Use when users requests an "audit file references" for a skill, workflow or task. |
| `bmad-os-changelog` | `904e694573afcb76d554277f5137e94d578e5136` | `e768b1507a47` | Analyzes changes since last release and drafts them directly into the project's CHANGELOG.md. Use when users requests 'update the changelog' or 'prepare changelog release notes' |
| `bmad-os-changelog-social` | `904e694573afcb76d554277f5137e94d578e5136` | `1e4818e9d4ef` | Generate social media announcements for Discord, Twitter/X, Facebook, and LinkedIn from the latest changelog entry. Use when user asks to 'create release announcement' or 'create social posts' or share changelog updates. |
| `bmad-os-diataxis` | `904e694573afcb76d554277f5137e94d578e5136` | `dd2a02bcb0a0` | Create, update, fix, or refine documentation using Diataxis framework and BMad Method style guide. Use when user asks to 'create a doc', 'update docs', 'fix docs style', 'refine docs', or 'improve docs writing'. |
| `bmad-os-editorial-review-translation` | `904e694573afcb76d554277f5137e94d578e5136` | `a17d98c08a3a` | Review translated documentation for content fidelity — detect injected, off-topic, or unauthorized content by comparing against the English source. Use when reviewing translation PRs or translated docs. |
| `bmad-os-findings-triage` | `904e694573afcb76d554277f5137e94d578e5136` | `c43cff64df0a` | Orchestrate HITL triage of review findings using parallel agents. Use when the user says 'triage these findings' or 'run findings triage' or has a batch of review findings to process. |
| `bmad-os-gh-triage` | `904e694573afcb76d554277f5137e94d578e5136` | `69991a0ed3e4` | Analyze all github issues. Use when the user says 'triage the github issues' or 'analyze open github issues'. |
| `bmad-os-review-pr` | `904e694573afcb76d554277f5137e94d578e5136` | `d2d927f415c7` | Dual-layer PR review tool (Raven's Verdict). Runs adversarial cynical review and edge case hunter in parallel, merges and deduplicates findings into professional engineering output. Use when user asks to 'review a PR' an |
| `bmad-os-root-cause-analysis` | `904e694573afcb76d554277f5137e94d578e5136` | `ee3d41d36351` | Perform root cause analysis on a bug fix. Use when the user says 'run RCA on [commit/PR]', 'root cause analysis', or 'analyze what caused this bug'. Accepts a commit SHA, PR number, issue, or description of a fix. |
| `bmad-os-skill-to-bundle` | `904e694573afcb76d554277f5137e94d578e5136` | `a8a89f2c0c67` | Convert a BMad skill into a downloadable web bundle (Gemini Gem + ChatGPT Custom GPT) with a persona, install instructions, and knowledge files. Use when a user wants to publish a skill to consumer LLM platforms (Gemini, |

### Locked, with no module record: `bmad-labs/skills` (4)

| Skill | Ref | Hash | Description |
|---|---|---|---|
| `mcp-builder` | `81fe19ede7ad5c40191267fe455248eed0a06f97` | `120223cb85b2` | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services through well-designed tools. Use when building MCP servers to integrate external APIs or services, |
| `multi-repo-git-ops` | `81fe19ede7ad5c40191267fe455248eed0a06f97` | `d099047350bc` | Manages git operations (branching, committing, pushing) across multi-repo systems with git submodules. Use this skill whenever the user wants to create a feature branch, commit changes, push code, sync submodules, or man |
| `release-please` | `81fe19ede7ad5c40191267fe455248eed0a06f97` | `d4a961d91459` | Set up and configure Google's release-please for automated versioning, changelog generation, and publishing via GitHub Actions. Covers pipeline creation, Conventional Commits formatting, pre-release workflows, monorepo c |
| `slides-generator` | `81fe19ede7ad5c40191267fe455248eed0a06f97` | `6d01d2dc5cfa` | Generate interactive presentation slides using React + Tailwind, and export to standalone single-file HTML. Triggers on keywords like "slides", "presentation", "PPT", "demo", "benchmark", or when user requests export. Us |

### The estate's own, tracked in no lock (46)

| Skill | Description |
|---|---|
| `api-and-interface-design` | Principles for creating stable, usable interfaces across REST APIs, GraphQL schemas, module boundaries, and component contracts. |
| `bmad-agent-atlas` | Atlas station persona. Acts only through pyforge atlas grammar and POST /stations/atlas/mcp. Use when the operator addresses the atlas station as a persona. |
| `bmad-agent-doctor` | Doctor station persona. Acts only through pyforge doctor grammar and POST /stations/doctor/mcp. Findings stay advisory — not a second PR gate. Use when the operator addresses the doctor station as a persona. |
| `bmad-agent-herald` | Herald station persona. Acts only through pyforge herald grammar and POST /stations/herald/mcp. Use when the operator addresses the herald station as a persona. |
| `bmad-agent-marshal` | Marshal station persona. Acts only through pyforge marshal grammar and POST /stations/marshal/mcp. Use when the operator addresses the marshal station as a persona. |
| `bmad-agent-mason` | Mason station persona. Consults pyforge-mason (grammar/MCP) and conda-forge-expert (recipe). Acts only through pyforge mason grammar and POST /stations/mason/mcp. Use when the operator addresses the mason station as a pe |
| `bmad-agent-scribe` | Scribe station persona. Acts only through pyforge scribe grammar and POST /stations/scribe/mcp. Use when the operator addresses the scribe station as a persona. |
| `bmad-agent-steward` | Steward station persona. Acts only through pyforge steward grammar and POST /stations/steward/mcp. Use when the operator addresses the steward station as a persona. |
| `bmad-agent-warden` | Warden station persona. Acts only through pyforge warden grammar and POST /stations/warden/mcp. Does not publish a second PR-gate verdict. Use when the operator addresses the warden station as a persona. |
| `bmad-os-docs-audit` | Orchestrates a repository-wide documentation audit. Discovers unmapped Markdown files, identifies persona gaps, and delegates writing tasks to bmad-os-diataxis. Use when user asks to 'audit docs', 'find missing documenta |
| `bmad-sprint-ledger-query` | Pluggable, extensible, hookable, feature-flagged Sprint Ledger Query & Telemetry Reporting engine across all eight PyForge stations. |
| `browser-testing-with-devtools` | Use Chrome DevTools MCP to verify browser-based code through live inspection rather than static analysis. |
| `cf-atlas-legacy` | Hallucination-free legacy provenance oracle for the cf_atlas-to-Kedro migration (BMAD project pyforge-atlas). Models the legacy conda_forge_atlas.py orchestrator (8,902 LOC, 23 cataloged phases, schema v29) plus bootstra |
| `ci-cd-and-automation` | Automate CI/CD pipelines to enforce quality standards. Shift-left philosophy — catch problems early, not in production. |
| `code-review-and-quality` | Multi-dimensional code review framework. Evaluate across correctness, readability, architecture, security, and performance before merging. |
| `code-simplification` | Simplify code to enhance readability without altering functionality. Preserve behavior, follow conventions, prefer clarity. |
| `conda-forge-expert` | Autonomous conda-forge packaging agent. Manages the entire recipe lifecycle, from generation, security scanning, and building to debugging, maintenance, and PR submission. USE THIS SKILL WHEN: creating or updating conda |
| `context-engineering` | Feed agents the right information at the right time. Context is the single biggest lever for agent output quality. |
| `debugging-and-error-recovery` | Systematic root-cause diagnosis. Six-step triage checklist. Stop-the-Line Rule when unexpected behavior occurs. |
| `deprecation-and-migration` | Systematic approach to removing outdated code and safely transitioning to replacement systems. Code is a liability. |
| `documentation-and-adrs` | Capture WHY decisions were made, not just what code does. ADRs are the highest-value documentation. |
| `frontend-ui-engineering` | Standards for production-quality UIs. Component architecture, state management, accessibility, avoiding AI aesthetics. |
| `git-workflow-and-versioning` | Disciplined version control. Trunk-based development, atomic commits, descriptive messages, right-sized changes. |
| `idea-refine` | Transform raw concepts into actionable plans via three phases: divergent thinking, convergence, and sharpening. |
| `incremental-implementation` | Build in thin vertical slices. One piece at a time, test it, verify it, then expand. Each increment leaves the system working. |
| `marshal-run-watch` | Reusable ops-manager status check for marshal-supervised BMAD work — one pinned run, a whole station (project), or the entire fleet (all projects). Covers both the multi-story bmad-loop orchestrator pattern and the one-s |
| `mason-environment` | Hand-authored operating procedure for Mason's native environment craft: resolve mixed conda and pip manifests into one lockfile, then verify the lockfile has not gone stale. Use when driving pyforge mason environment loc |
| `mason-feedstock-failure-remediation` | Mason campaign: drive failing conda-forge feedstock PRs to green, fix-pushed, or deferred-as-blocked. Invoke conda-forge-expert first; procedural detail stays in CFE. Use when triaging autotick or maintainer PR failures. |
| `mason-feedstock-platform-expansion` | Mason campaign: refresh a feedstock to the latest CFE shape and widen its build matrix in one PR. Invoke conda-forge-expert first; procedural detail stays in CFE guides. Use for platform expansion on a named feedstock an |
| `mason-package` | Hand-authored operating procedure for Mason's native package craft: build wheel, sdist, and conda artifacts from one manifest, then ship to PyPI, TestPyPI, a conda channel, or conda-forge. Use when driving pyforge mason |
| `performance-optimization` | Measure before optimizing. Five-step workflow: Measure → Identify → Fix → Verify → Guard. No guessing. |
| `planning-and-task-breakdown` | Decompose work into manageable, verifiable tasks. Read-only mode first. Vertical slicing, not horizontal. Checkpoints every 2–3 tasks. |
| `pyforge-atlas` | Kedro/Dagster/DuckDB factory intelligence for conda-forge (pyforge.atlas). Use when running atlas pipelines, listing catalog datasets, or reading the station MCP surface. Invoke via `pyforge atlas …` (canopy:FR-13) — do |
| `pyforge-doctor` | Pre-flight and fleet-watch diagnostics via the doctor CLI (check, monitor, diagnose, backlog-intake). Use when running pyforge doctor grammar, POST /stations/doctor/mcp, or working in src/shared/packages/pyforge-doctor/. |
| `pyforge-herald` | Derives, checks, publishes and exports the decks tracked under presentations/ via the herald CLI. Use when running herald deck sync-all, qa or publish, or working in src/shared/packages/pyforge-herald/. Do not import pyf |
| `pyforge-marshal` | Deterministic BMAD-loop supervisor via the marshal CLI: factory dispatch (one story), factory spin (parked: it refuses while the loop homes are parked), factory challenge (an EGM chain review), the context layer (advisor |
| `pyforge-mason` | Mason station CLI grammar for the recipe, package and environment crafts plus self-check, reached as pyforge mason or POST /stations/mason/mcp. Use when running pyforge mason recipe, package, environment or self-check co |
| `pyforge-scribe` | Captures team-memory decisions into .agents/memory, compiles the scribe knowledge graph, and recalls cited answers via the scribe CLI. Use when writing or retrieving team memory, running scribe capture / graph compile / |
| `pyforge-steward` | Provisioner's station CLI — keys, deploy, provision, budget, sync, workspace, upgrade, suite, and machine bootstrap. Use when running steward duties, pyforge steward grammar, or working in src/shared/packages/pyforge-ste |
| `pyforge-warden` | Runs the warden dependency-hygiene and vulnerability gate via the warden CLI (scan / scan --self-check). Use when scanning Python/Conda/Pixi manifests, checking the scanner environment, or working in src/shared/packages/ |
| `security-and-hardening` | Security-first development. Three-tier boundary system: Always Do / Ask First / Never Do. Prevents OWASP Top 10 vulnerabilities. |
| `shipping-and-launch` | Production deployment best practices. Pre-launch checklist, staged rollouts, feature flags, monitoring, rollback plan. |
| `source-driven-development` | Ground code decisions in official documentation, not memory or training data. Detect → Fetch → Implement → Cite. |
| `spec-driven-development` | Create detailed specifications before implementing. Four gated phases: Specify → Plan → Tasks → Implement. Human review between phases. |
| `test-driven-development` | Write failing tests before writing the code that makes them pass. RED-GREEN-REFACTOR cycle. Tests are proof, not afterthoughts. |
| `using-agent-skills` | Meta-skill for discovering and applying the right engineering skill for any task. Decision tree by development phase. |

## 3. BMAD phases and sequence

Source: each module skill's own `.agents/skills/<skill>/bmod.toml`
(`[skill.help]` `phase`, and `after` for the sequence).

| Skill | Module | Phase | After |
|---|---|---|---|
| `bmad` | `core-tools` | anytime | — |
| `bmad-advanced-elicitation` | `core-tools` | anytime | — |
| `bmad-brainstorming` | `core-tools` | anytime | — |
| `bmad-customize` | `core-tools` | anytime | — |
| `bmad-deep-recon` | `core-tools` | anytime | — |
| `bmad-distill` | `core-tools` | anytime | — |
| `bmad-facilitate` | `core-tools` | anytime | — |
| `bmad-forge-idea` | `core-tools` | anytime | — |
| `bmad-party-mode` | `core-tools` | anytime | — |
| `bmad-review` | `core-tools` | anytime | — |
| `bmad-shard-pro` | `core-tools` | anytime | — |
| `bmad-creative-agent-director` | `creative` | anytime | — |
| `bmad-founder-agent-advisor` | `founder` | anytime | — |
| `bmad-agent-analyst` | `method` | analyze | `bmad-agent-pm`, `bmad-agent-po` |
| `bmad-agent-architect` | `method` | plan | `bmad-agent-po` |
| `bmad-agent-dev` | `method` | implement | `bmad-code-review`, `bmad-walkthrough`, `bmad-retrospective` |
| `bmad-agent-pm` | `method` | plan | `bmad-agent-po`, `bmad-agent-ux-designer`, `bmad-agent-architect` |
| `bmad-agent-po` | `method` | plan | `bmad-agent-dev` |
| `bmad-agent-ux-designer` | `method` | plan | `bmad-agent-po`, `bmad-agent-architect` |
| `bmad-code-review` | `method` | validate | `bmad-agent-dev` |
| `bmad-project-context` | `method` | anytime | — |
| `bmad-retrospective` | `method` | validate | `bmad-agent-po` |
| `bmad-walkthrough` | `method` | validate | — |
| `skf-analyze-source` | `skf` | analyze | `skf-brief-skill` |
| `skf-audit-skill` | `skf` | validate | — |
| `skf-brief-skill` | `skf` | analyze | `skf-create-skill` |
| `skf-campaign` | `skf` | anytime | — |
| `skf-create-skill` | `skf` | implement | `skf-test-skill`, `skf-create-stack-skill` |
| `skf-create-stack-skill` | `skf` | implement | `skf-test-skill` |
| `skf-drop-skill` | `skf` | anytime | — |
| `skf-export-skill` | `skf` | anytime | `skf-update-skill`, `skf-audit-skill`, `skf-rename-skill`, `skf-drop-skill` |
| `skf-forger` | `skf` | anytime | — |
| `skf-init-forge` | `skf` | anytime | `skf-analyze-source`, `skf-brief-skill`, `skf-quick-skill`, `skf-verify-stack`, `skf-campaign` |
| `skf-quick-skill` | `skf` | implement | `skf-test-skill` |
| `skf-refine-architecture` | `skf` | plan | — |
| `skf-rename-skill` | `skf` | anytime | — |
| `skf-test-skill` | `skf` | validate | `skf-export-skill` |
| `skf-update-skill` | `skf` | implement | — |
| `skf-verify-stack` | `skf` | plan | `skf-refine-architecture` |
| `bmad-tea` | `tea` | — | — |
| `bmad-tea-automate` | `tea` | — | — |
| `bmad-tea-evaluate` | `tea` | — | — |
| `bmad-tea-framework` | `tea` | — | — |
| `bmad-tea-nfr` | `tea` | — | — |
| `bmad-tea-teach-me-testing` | `tea` | — | — |
| `bmad-tea-test-design` | `tea` | — | — |
| `bmad-tea-test-review` | `tea` | — | — |
| `bmad-tea-trace` | `tea` | — | — |
| `bmad-eval` | `toolsmith` | validate | — |
| `bmad-toolsmith` | `toolsmith` | anytime | `bmad-eval`, `bmad` |

## 4. The bmad-suite roster

Source: `recipes/bmad-suite/suite-members.yaml` (the population) joined with
`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/adoption-register.md` § 1 (verdict, wielder, provisioning path, hazards — quoted,
never re-decided) and each member's `recipes/<member>/recipe.yaml`. 6 active members.

| Member | Register version | Install class | Verdict | Wielder | Provisioning path | Hazards | Local recipe |
|---|---|---|---|---|---|---|---|
| `bmad-method` | 7.3.0 | installer-tree | wield (substrate) | all stations | `pyforge steward provision --module <row>` installs a row's missing skills at the row's ref; `pyforge steward upgrade bmad-core --target <ref> --apply` moves the BMAD-METHOD rows to `<ref>` on a review branch, and without `--apply` it prints the pre-flight report and moves nothing | `bmad-method install` is for another project (`install-matrix.md` gives its form): it lays whole modules, so here `method` would bring back `bmad-build` and `bmad-build-auto`, which this tree leaves out; a module code without `#<ref>`, and `bmad-install-all`, install branch heads: neither is run against this tree (STEWRD-CAP-196); `bmad-method install` refuses `--custom-source` (exit 2, run 2026-12-24) | 7.3.0 |
| `bmad-loop` | 0.13.2 | runner-home | wield | marshal (wrap, never absorb) | skills: `pyforge steward provision --module bmad-loop`; a loop home: `marshal init <slug>` | not on npm (read 2026-09-06), so its native path is `uv` from git (`install-matrix.md`); the loop homes are parked (`LOOP_HOMES_PARKED`, marshal Story 139.7), and `marshal factory spin` with them (`MRS-SPIN-019`) | 0.13.2 |
| `bmad-method-test-architecture-enterprise` | 4.10.3 | module-set row `tea` | **wield — full adoption** | marshal (workflows, review lens), warden (advisory) | `pyforge steward provision --module tea`; `pyforge steward upgrade bmad-core --source tea --target <ref> --apply` moves the row | no environment holds its command-line tools (`tea-test-review` and the rest), so marshal's lens runs the skill `bmad-tea-test-review`, and warden's advisory runs it through the runner the operator names; `scripts/bmad_tea_playwright.py` stays in use beside it, since the equivalence report of 2026-09-07 passed for none of the eight stations (MARSHL-CAP-45) | 4.10.3 |
| `bmad-module-skill-forge` | 14.2.0 | module-set row `skf` (`own-installer` is the class the probe reads) | wield | all stations (domain skills) | `pyforge steward provision --module skf` | **never run the `uninstall` of its npm installer**: at 2.1.0, on the 6.x layout, its manifest listed each file under the skills folder, so it would remove every skill folder and not only its own (found 2026-09-06; `docs/reference/agents-md-on-trigger.md`). The code of 14.2.0's `uninstall` (`tools/cli/commands/uninstall.js` in the conda package, read 2026-12-24, not run) removes a version 12 install and its `skf-*` folders, and removes nothing in a project that holds the `bmod-skf` record, as this one does. `marketplace.json` omitted `skf-campaign` (read 2026-09-06 at 2.1.0; the 14.2.0 package carries no such file). Setup copies its scripts to `_bmad/skf/scripts/`, which the row's `scripts_digest` holds; no environment installs its conda package | 14.2.0 |
| `bmad-eval-quality` | 10.3.0 | cli | wield (pilot) | warden, marshal (reviewer measurement) | `pyforge steward provision --env pyforge-steward` (`pyforge-guild` holds it too); tasks `eval-quality-smoke` / `-review-twin-run` / `-review-replay` in `pyforge-guild` | `eval-quality-review-twin-run` starts `claude -p` sessions | 10.3.0 |
| `bmad-manticore` | — | studio module (its skills come by the Skills CLI, into a root outside this repository) | **wield — Herald studio** | herald | for the studio, which is another project: `bmad-method install --directory <studio root> --modules core-tools#<ref> --yes --tools <ids>`, where `<ref>` is the `ref` of the module set's row `core-tools` (without it the module comes from its default branch), then the Skills CLI's `add` run in the studio root, then `bmad setup`; the full commands are in `docs/how-to/manticore-studio.md` (this cell cites, never restates), and the studio root is `$PYFORGE_STUDIO_ROOT`, by default `~/pyforge-studio` | **an upgrade can cost the studio its `_bmad/` and `_bmad-output/`**: the upgrade to 3.0 is a reinstall, and the README tells the reader to remove both folders first (recorded 2026-09-06; read again 2026-12-24 in the README of 3.1.0.dev0, commit `c9bcf759`), so copy both out of the studio before a move to another Manticore. The skills come from the `main` branch of its repository at no pinned ref, so a later run can install another Manticore (review finding, 46.6). A studio set up by the route of `docs/how-to/manticore-studio.md` records each skill's commit in its `skills-lock.json`; a studio set up by the 6.x installer records the branch only (`_bmad/_config/manifest.yaml`, `version: main`), and nothing checks the version. Its version numbers are not its tags: the newest tag was 1.0.1 beside 3.1.0.dev0 (read 2026-09-06), and v4.0.0 came on 2026-10-17. It needs `uv`, `node` and `git`, and the render needs `ffmpeg`, which `pixi.toml` does not declare. The operating agent approved the four gates of the first render (2026-09-07), so a production render needs a person at the cutplan gate and the final gate. Its conda package left the lock (steward Story 173.2), so no environment installs it | 4.0.0 |

Deprecated catalog rows (kept for drift completeness, never a metapackage run-dep): `bmad-builder`, `bmad-creative-intelligence-suite`, `bmad-utility-skills`, `bmad-labs-skills`, `bmad-module-template`, `bmad-dashboard`, `mybmad-dashboard`, `bmad-method-wds-expansion`, `bmad-autopilot`, `bmad-dashboard-extension`, `bmalph`.

### Sources disagree

The register version, the `pixi.toml` floor, the local recipe and the ref `skills-lock.json` pins for the member's repository (a release tag read as its version).

None: every active member's register version, `pixi.toml` floor, local recipe and lock ref agree.

### Skill routing (register § 2 — one wielding station per adopted skill)

| Skill(s) | Source member | Wielding station | Story |
|---|---|---|---|
| `bmad-os-changelog`, `bmad-os-changelog-social` | utility-skills | herald | herald 18.2 |
| `bmad-os-root-cause-analysis` | utility-skills | doctor | doctor 20.4 |
| `bmad-os-review-pr`, `bmad-os-findings-triage` | utility-skills | warden (advisory lens) | warden 11.1 |
| `bmad-os-diataxis`, `bmad-os-audit-file-refs`, `bmad-os-editorial-review-translation` | utility-skills | scribe | scribe 7.1 |
| `bmad-os-gh-triage` | utility-skills | marshal | marshal 31.6 |
| `bmad-os-skill-to-bundle` | utility-skills | steward | 46.2 |
| `bmad-tea`, `bmad-tea-*` (8 workflows), `bmod-tea` | TEA | marshal (workflows, review lens); warden (advisory) | marshal 31.1–31.3, warden 11.2, 164.1, 173.2 |
| `bmad-toolsmith`, `bmad-eval` | bmad-method (the module-set row `toolsmith`) | steward | 46.4, 164.1, 173.3 |
| `mc-*` (15) | manticore | herald (studio only) | herald 18.1 |
| `mcp-builder` | labs | atlas | atlas 24.1 |
| `slides-generator` | labs | herald | herald 18.3 |
| `multi-repo-git-ops` | labs | marshal | marshal 31.6 |
| `release-please` | labs | steward | 46.5 |
| `eval-quality` CLI | eval-quality | warden / marshal | 45.2 |
| `bmad-cis-*` (10) | CIS | herald, scribe | 46.8, 164.1 |
| `skf-*` (16) | skf | all stations | — |

## 5. Pins (`bmad-*` in `pixi.toml`)

Source: `pixi.toml` — every dependency table that names a `bmad-*` / `mybmad-*` key.

| Package | Table | Spec |
|---|---|---|
| `bmad-eval-quality` | `feature.local-recipes.dependencies` | `>=10.3.0` |
| `bmad-eval-quality` | `feature.pyforge-guild.dependencies` | `>=10.3.0` |
| `bmad-eval-quality` | `feature.pyforge-steward.dependencies` | `>=10.3.0` |
| `bmad-loop` | `feature.local-recipes.dependencies` | `>=0.13.2` |
| `bmad-loop` | `feature.pyforge-guild.dependencies` | `>=0.13.2` |
| `bmad-loop` | `feature.pyforge-marshal.dependencies` | `>=0.13.2` |
| `bmad-method` | `feature.local-recipes.dependencies` | `>=7.3.0,<8` |
| `bmad-method` | `feature.python.dependencies` | `>=7.3.0,<8` |

## 6. Marshal ↔ bmad-loop harness

Source: `src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/harness_bmadloop.py` (`HARNESS_VERSION_RANGE_TEXT`, read as text).

- Supported bmad-loop range: `>=0.11.0,<0.14`.
- Marshal wraps bmad-loop through that one module (import-linter enforced); `.bmad-loop/policy.toml`
  is a derived, gitignored artifact rendered from Marshal's policy fold, never hand-edited.

## 7. The release cadence

Source: `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/release-cadence.md` (the numbered step titles; owner → verb).

- 1. Doctor — detect.
- 2. Steward — target and pin sites.
- 3. Steward — pre-flight (report-only).
- 4. Steward — apply.
- 5. Steward — prove-landed.
- 6. Marshal — era round.
- 7. Mason — suite refresh.
- 8. Steward — flips.
- 9. Steward — record.

## 8. Pipeline truth (optional input)

Not rendered: pass `--pipeline-truth <file>` (the output of `steward suite pipeline-truth --json`)
to add the six-stage columns. The generator itself makes no network call.
