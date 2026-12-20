---
name: "regenerate-environment-yaml-with-the-exporter-s-stderr-dropp"
description: "Regenerate environment.yaml with the exporter's stderr dropped, then check its first line reads name:"
metadata:
  type: feedback
---

Regenerate environment.yaml with the exporter's stderr dropped (pixi project export conda-environment -e build 2>/dev/null > environment.yaml), then check that its first line reads name: before committing it.

**Why:** dispatch sessions captured pixi's coloured "WARN Using local manifest" line into environment.yaml (marshal 87.3 and atlas 25.1, 2026-10-10, and a checkpoint before that). pixi-version-check reads only the file's pixi pin line, so a corrupt header passes every check and lands.

**How to apply:** after any pixi.toml change, regenerate it as above (AGENTS.md's Policy has the change regenerate it in the same PR) and read head -c 40 environment.yaml.

Enforcement: prose — this record
