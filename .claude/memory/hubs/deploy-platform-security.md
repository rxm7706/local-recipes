# Deploy, platform and secret scans

Read when: running NKP on kind, changing secret patterns or redaction, or testing Langflow on the platform.

## Entries

- [no-pixi-env-carries-both-langflow-and-pytest-django-platform](../feedback/no-pixi-env-carries-both-langflow-and-pytest-django-platform.md) — Test Langflow changes by hand under platform-dev; no pixi env carries both langflow and pytest-django
- [poll-for-an-argo-application-before-kubectl-wait](../feedback/poll-for-an-argo-application-before-kubectl-wait.md) — Refresh nebari-root and poll until an Argo Application exists before kubectl wait; waiting earlier fails NotFound
- [security-fixes-get-their-own-independent-review](../feedback/security-fixes-get-their-own-independent-review.md) — Give each fix to security code its own independent review; strip user:password@ before printing a remote
- [widen-a-secret-pattern-only-with-negative-tests](../feedback/widen-a-secret-pattern-only-with-negative-tests.md) — Widen a secret pattern only with negative tests from the tree (hashes, PEM base64), then run keys audit --secrets
- [mask-pem-headers-before-literal-values-in-redaction](../feedback/mask-pem-headers-before-literal-values-in-redaction.md) — In redaction mask a PEM-header match to end of line before any literal mask of a resolved value
- [build-secret-like-strings-at-run-time](../feedback/build-secret-like-strings-at-run-time.md) — Build secret-like strings and token alphabets at run time; joined literals and .pyc bytes still match scans
