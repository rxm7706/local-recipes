---
sources:
  - .claude/docs/bmad-v7-knowledge-base.md
  - docs/reference/bmad-estate-llms-full.md
  - docs/governance/bmad-module-set.toml
  - skills-lock.json
verified: 2027-01-01
---

# BMAD v7 operating card

Harness-neutral card for Claude, Cursor, Copilot and Devin. The dated snapshot stays at `.claude/docs/bmad-v7-knowledge-base.md`; this page is the card every harness can open.

## What is installed

Read versions from `docs/reference/bmad-estate-llms-full.md`, never from memory. As of this card: BMAD-METHOD modules at `v7.3.0`, TEA at `v4.10.3`, bmad-loop skills at `v0.13.2`. The lock is `skills-lock.json`. The module set is `docs/governance/bmad-module-set.toml`.

## Where skills load

- Real tree: `.agents/skills/` — Cursor, Copilot, Codex, Gemini, Antigravity
- Claude Code and Devin read harness link folders that point at that same real tree.

## First step in a session

1. Load `AGENTS.md` and `.agents/memory/MEMORY.md`.
2. Invoke the `bmad` skill. It answers from installed modules.
3. For a Dream, Spec or decision: `pixi run -e pyforge-guild scribe recall "…" --mode planning`.
4. For a team rule: `scribe recall "…" --mode memory`.
5. For a symbol: marshal `codegraph` (`.codegraph/codegraph.db`). Never `scribe recall --mode code` for symbols.
6. This repo: Dream, Spec, Story, then build. Implementation lives in a steward worktree.

## How BMAD v7 is used

| You want to | Do this |
|---|---|
| Know what to do next, or anything about the install | Ask `bmad`. It answers from the installed modules |
| Install, update, repair, check | Ask `bmad` for setup or status. Never write `_bmad/` by hand |
| Make one clear change | `bmad-agent-dev` with the request, an issue link or a ticket |
| Plan work with several parts | Sofia (`bmad-agent-po`): she writes the initiative and epic tickets and slices stories |
| Write a PRD, UX or architecture document | John (`bmad-agent-pm`), Sally (`bmad-agent-ux-designer`), Winston (`bmad-agent-architect`) |
| Research, brief, business case | Mary (`bmad-agent-analyst`), `bmad-deep-recon`, `bmad-brainstorming`, `bmad-forge-idea`, `bmad-distill` |
| Find the next ready story | `uv run _bmad/method/scripts/tickets.py next [dir]`, or ask Sofia "what's next?" |
| Build one story unattended | `bmad-agent-dev` in auto mode. This repo's measured front door is `marshal factory dispatch`; `marshal factory loop` is parked and refuses with `MRS-LOOP-019` |
| Read a build's result | The frontmatter of the Story's plan, or of the result file beside its ticket (`<stem>-result.md`) where it has no plan: `status`, `blocked_reason`, `review`, `baseline_revision` |
| Accept a built story | `tickets.py mark <ref> done`, or tell Sofia. The build skill never writes `done` |
| Review code | `bmad-code-review`. Implementation and review stay separate sessions |
| Close an epic | `bmad-retrospective` on the epic, then Sofia closes it |
| Check requirement coverage | `tickets.py trace [dir]`; Doctor's linter for EARS and wording, `pixi run -e pyforge-guild python -m pyforge.doctor.bmad_spec_lint.spec_lint <paths>` (v7.3.0 ships no `spec_lint.py`) |
| Change how a skill behaves | `bmad-customize`. It writes sparse files under `_bmad/custom/` |
| Add or remove a module | Ask `bmad`. An upgrade of the estate goes through steward |
| Put BMAD into another project with pixi, or test such an install | [Install BMAD from conda packages](../how-to/install-bmad-from-conda-packages.md) |
| Configure another repository for BMAD: new, or with code or BMad v6 in it | [Set up BMAD in a new repository](../how-to/set-up-bmad-in-a-new-repository.md), [Add BMAD to an existing repository](../how-to/add-bmad-to-an-existing-repository.md) |
| Know what a file or a setting of BMAD does, whether to commit it, or why the loop stops | [BMAD repository configuration](bmad-repository-configuration.md) |

## Rules that hold in v7

- Never edit an installed skill folder or `_bmad/config.toml`. Team changes go in `_bmad/custom/`.
- Keep overrides sparse. A key the skill does not declare halts rendering.
- Write requirements in an EARS pattern and carry ids (`CAP-N`, `E0X-REQ-xx`, `INV-N`, `OKR-N`) verbatim.
- Statuses in order: `draft`, `ready-for-dev`, `in-progress`, `in-review`, `built`, `done`; plus `blocked`, `dropped`.
- This repo: Dream, Spec, Story before code. Work in a steward worktree. Land through a PR.

## Name lookup, v6 to v7

| v6 name you know | v7 |
|---|---|
| bmad-help | `bmad` |
| planning, epics and sprint status | `bmad-agent-po` (Sofia) |
| product brief, PRD and PRFAQ | `bmad-agent-pm`, `bmad-agent-analyst` |
| architecture and UX | `bmad-agent-architect`, `bmad-agent-ux-designer` |
| v6 epic list and sprint status file | tickets.toml, plan or result-file frontmatter, `tickets.py status` |
| SPEC.md plus .memlog.md | The container ticket plus a per-ticket memlog |
| Story spec file | story ticket, then a story plan or a result file |
| bmad-agent-builder, bmad-workflow-builder, bmad-module-builder | `bmad-toolsmith` |
| bmad-eval-runner | `bmad-eval` |
| bmad-cis skills | `bmad-creative-agent-director` |
| bmad-testarch skills, bmad-teach-me-testing | `bmad-tea` skills |
| 6.x config.yaml files | `_bmad/config.toml` and `_bmad/custom/config.toml` |

## Source ranking

Installed skills beat official docs. Official docs at https://docs.bmad-method.org/ beat field guides. Field guides beat bmadcode.com. `bmadcode.com/method` may still describe v6.

## Upgrade

Move BMAD only through `pyforge steward upgrade bmad-core`. Never unpinned `npx bmad-method`, a bare `bmad setup`, or a plugin-marketplace install on top of this tree.

## Related

- Field guides: `docs/reference/bmad-v7-field-guides.md`
- Snapshot addendum of 2026-12-23: `.claude/docs/bmad-v7-knowledge-base.md` section 17
- Snapshot addenda of 2027-01-01: the same file, section 18 for the conda route and section 19 for the configuration of a repository
- Boot how-to: `docs/how-to/configure-your-coding-agent.md`
