---
name: "deck-export-format-all-failed-with-a-marp-targetcloseerror-t"
description: "On a host whose kernel refuses Chrome's userns sandbox, run deck-export --format all with CHROME_NO_SANDBOX=1"
metadata:
  type: feedback
---

deck-export --format all failed with a marp TargetCloseError (Target.setDiscoverTargets: Target closed) on every pptx render, even for a one-line Marp file, on a 7.0 kernel that restricts unprivileged user namespaces. The pinned Playwright headless shell itself runs with --no-sandbox. marp-cli's puppeteerArgsEnableSandbox honours CHROME_NO_SANDBOX, so CHROME_NO_SANDBOX=1 pixi run -e pyforge-guild deck-export <slug> --format all derives both pptx while the browser stays the pinned shell (herald Story 67.5's rule). Caught 2026-12-28 on the governed-analytics deck family (PR #62).

Enforcement: prose — deck-export exits 1 with marp TargetCloseError
