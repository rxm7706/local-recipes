---
name: "before-testing-a-rebuilt-recipe-whose-version-and-build-stri"
description: "Delete a rebuilt package's old copy from the rattler cache before its recipe test"
metadata:
  type: feedback
hub: "skills-tooling"
---

Before testing a rebuilt recipe whose version and build string are unchanged, delete the package's folder from ~/.cache/rattler/cache/pkgs/. rattler-build warns 'hash mismatch ... trying next layer' and can still install the cached copy, so the test runs the old build's test files. Why: on 2027-01-01 three BMAD recipes failed on a check that their new recipe met, because the cached packages of the same morning were tested. How to apply: remove <name>-<version>-<build string>* from the cache, or raise the build number.

Enforcement: prose — this record
