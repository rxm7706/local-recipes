---
name: "a-test-that-runs-git-in-a-repository-of-its-own-passes-git-a"
description: "A test that runs git in its own repository passes no GIT_* variable and writes a reserved-domain identity"
metadata:
  type: feedback
---

A test that runs git in a repository of its own passes git an environment without git's own variables (GIT_DIR, GIT_WORK_TREE, GIT_INDEX_FILE, GIT_COMMON_DIR), and gives its fixture an identity in a reserved domain (@example.com, .invalid, .test).

**Why:** git hands a hook those variables, and from a linked worktree GIT_DIR names the clone. With it set, git -C <fixture> config user.email writes the clone's shared config and leaves the fixture's alone. The pre-push hook's first live run (2026-09-20) ran the suites that way; a fixture's pair, t and t@example.com, then authored more than ten thousand commits until the operator saw the name on a pull request on 2026-12-23. scripts/pre_push_preflight.sh has unset the variables since that first run, and the commit-msg hook now refuses a fixture's address (steward Story 171.1, STEWRD-CAP-212).

**How to apply:** build the environment a fixture's git calls get from os.environ without the names that start with GIT_. Hand git a real-looking address only through a constant defined away from the identity key: tests/scripts/test_commit_msg_hook.py scans the lines where a tracked test names an identity key and fails on an address the hook would pass. At the start of work that will commit, read git var GIT_AUTHOR_IDENT once.

Enforcement: detector — tests/scripts/test_commit_msg_hook.py
