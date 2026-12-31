---
name: "pages-astro-node-env-copies-the-parent-process-environment-i"
description: "Unset leaked PYFORGE_* Pages flags before herald live tests; astro_build copies the parent environment"
metadata:
  type: feedback
---

pages_astro.node_env copies the parent process environment into Astro builds. A session that exported PYFORGE_SITE_SHELL=1 or the other Pages flags makes shell-off built-site tests fail. Unset those variables before pyforge-herald-live-test.

Enforcement: prose — this record
