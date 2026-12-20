---
name: "the-gitignored-files-env-env-github-secrets-private-and-reci"
description: "Name a secret file (.env, .env.github, .secrets, .private, recipes/.webui_secret_key); never print or send its values"
metadata:
  type: feedback
---

The gitignored files .env, .env.github, .secrets, .private and recipes/.webui_secret_key hold secrets: name them when you must, never print, copy, log or send their values, and share their contents only with an audience the operator names.

**Why:** only .gitignore keeps them out of the tree; a cat, a grep without -l, or a debug print puts a value into a transcript, a log or a pull request of a public repository.

**How to apply:** check a key's presence with grep -c or a test that prints no value; read a value only inside the command that uses it.

Enforcement: prose — this record
