# Deck Update Plan — BMAD v6.12

## Sources
- https://github.com/bmad-code-org/BMAD-METHOD (main branch, v6.12.0)
- https://docs.bmad-method.org/
- https://bmadcode.com/

## Key changes since deck was built (~v6.7)

### Rebrand
- "AI-SDLC" → "AiDD" (Ai Driven Development) — "the whole effort, not only the code"
- Delivery loop diagram is now official: Clarify → Plan → Build & verify → Learn & adjust

### Install flow completely changed
- `npx skills add bmad-code-org/BMAD-METHOD` (Skills CLI)
- `/plugin marketplace add bmad-code-org/bmad-plugins` (Claude Code)
- `codex plugin marketplace add bmad-code-org/bmad-plugins` (Codex)
- `uv` is now required for rendered skills (Python scripts)
- Then: `bmad setup` → `bmad-build`

### Core skills consolidated 14 → 8
- 3 research skills → `bmad-deep-recon` (market/domain/technical/competitive/user-voice/academic-lit)
- 3 review + 3 editorial skills → `bmad-review` with configurable lenses
- `bmad-quick-dev` → `bmad-build`; `bmad-dev-auto` → `bmad-build-auto`
- `bmad-create-story` / `bmad-dev-story` deprecated
- `bmad-document-project` + `bmad-generate-project-context` → `bmad-project-context`
- `bmad-check-implementation-readiness` folded into `bmad-sprint-planning`
- `bmad-agent-tech-writer` (Paige) retired

### Major new capabilities
- `bmad-loop` — unattended epic orchestration (builds, verifies, retros a whole epic)
- `bmad-spec` — distills any intent into SPEC.md with 5-field kernel
- `bmad-ux` — two-spine: DESIGN.md (visual identity) + EXPERIENCE.md (behavior/flow/IA)
- `bmad-forge-idea` — Socratic pressure-testing for ideas
- `bmad-architecture` rewritten — lean spine (ARCHITECTURE-SPINE.md), intent-based routing
- Web Bundles — planning workflows as Gemini Gems and ChatGPT Custom GPTs
- Party-mode reborn — custom parties, persistent memory, anti-consensus club
- Configurable review layers, verification-gap reviewer, intent-alignment auditor
- Evidence-based retrospectives (judges against actual artifacts)
- `stories.yaml` contract between planning and execution
- Inspectable workflow snapshots (content-addressed, immutable)

### Ecosystem grew to 6 modules
| Module | Purpose |
|---|---|
| BMad Method | Core — plan and deliver software |
| BMad Builder | Skill, workflow, and agent builder |
| BMad Creative Intelligence Suite | Creative thinking partners |
| BMad Test Architect | Enterprise testing add-on |
| BMad Loop | Unattended epic orchestration |
| BMad Game Dev Studio | Game dev in Unity/Unreal/Godot/Phaser |

### Platform support expanded
- Antigravity CLI, CodeWhale, OpenCode, GitHub Copilot, Hermes Agent
- Polytoken, Grok, ZCode added to installer
- 5 language translations (Chinese, Korean, Vietnamese, French, Czech)

## Slides to update (approximate)
1. Title slide — version, tagline
2. "What is AI-SDLC" → rebrand to AiDD
3. "Maturity spectrum" — update framing
4. Install/kickoff terminal mockup — new install commands
5. Agents slide — Paige removed, agent count/names
6. Skills/workflows slides — consolidated skill names
7. Phase slides (Analysis, Planning, Solutioning, Implementation) — new skill names throughout
8. "Method vs machinery" — bmad-loop is now real
9. Ecosystem slide — 6 modules now
10. Workflow matrix — completely new skill/artifact/track data
11. Review/testing slides — new review architecture
12. "In action" terminal mockups — update commands
13. Add new content: Web Bundles, bmad-spec, bmad-ux two-spine, bmad-loop
14. Lexicon slides may need minor updates
15. CTA/closing — update links, docs.bmad-method.org
