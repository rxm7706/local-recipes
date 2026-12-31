---
name: "prefix-dev-setup-pixi-splits-the-environments-input-on-space"
description: "Write setup-pixi environments as space-separated names; a comma becomes part of the first environment"
metadata:
  type: feedback
---

prefix-dev/setup-pixi splits the environments input on spaces. A YAML list written with commas, such as site, pyforge-guild, makes pixi install -e site, and the job fails because site, is not a valid environment name. Write environments: site pyforge-guild pyforge-herald, matching the other workflows.

Enforcement: prose — Pages and herald-live-test setup-pixi
