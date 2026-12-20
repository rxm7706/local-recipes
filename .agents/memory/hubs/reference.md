# Reference

Read when: you check a loop run's liveness, recover a bmad-loop escalation or edit an installed BMAD skill.

## Entries

- [fleet-landing-pass-liveness](../reference/fleet-landing-pass-liveness.md) — Fleet landing-pass STEP 2 — the one supported command to answer "is this run's engine alive?" (FR-195 CAP-2; Story 24.2).
- [bmad-loop-escalation-and-landing-traps](../reference/bmad-loop-escalation-and-landing-traps.md) — Before recovering or resuming a bmad-loop run, read its traps: the re-arm default, --no-interactive, patch base, resume
- [bmad-skill-customization-mechanics-verified-live-2026-09-10](../reference/bmad-skill-customization-mechanics-verified-live-2026-09-10.md) — No BMAD mechanism patches an installed skill's step prose; an update overwrites an edit; a changed step is a new skill
- [front-door-fact-lives-in-bmad-build-auto-toml](../reference/front-door-fact-lives-in-bmad-build-auto-toml.md) — The bmad-build-auto front-door fact lives in _bmad/custom/bmad-build-auto.toml persistent_facts, not in a SKILL.md
- [local-recipes-not-a-git-fork](../reference/local-recipes-not-a-git-fork.md) — local-recipes shares no git history with conda-forge/staged-recipes and has no upstream remote; it is not a fork
- [recover-a-loop-escalation-at-most-once-per-story](../feedback/recover-a-loop-escalation-at-most-once-per-story.md) — Recover a bmad-loop escalation once per story; a failed --check --3way or a second escalation goes to the operator
- [a-loop-home-needs-the-top-level-bmad-output-implementation-a](../reference/a-loop-home-needs-the-top-level-bmad-output-implementation-a.md) — Loop homes: marshal init writes both top-level links; prove-landed asks marshal homes and preflight --check
