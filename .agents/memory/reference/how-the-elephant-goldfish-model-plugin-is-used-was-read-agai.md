---
name: "how-the-elephant-goldfish-model-plugin-is-used-was-read-agai"
description: "Before an EGM review, open .claude/docs/egm-knowledge-base.md section 1 and run the stages in order"
metadata:
  type: reference
---

How the Elephant-Goldfish Model plugin is used was read against the installed plugin and upstream's tags on 2026-12-24: .claude/docs/egm-knowledge-base.md. Before any review with an egm reviewer agent, read its section 1. The points an agent gets wrong: the Skill tool refuses EGM skills, so the lead reads the skill's SKILL.md and follows it in the main thread; a review has one target file; Stages 5 to 9 run in order and only the reviewers of one stage run at once; each stage's report is written to a file before the next stage starts; a reviewer is given its persona, its standard, the target range and named context files, and nothing of the conversation. Section 9 covers this repository's wrapper, marshal factory challenge, which is switched off unless its flags are on; section 10 maps a BMAD planning set onto EGM's single target.
